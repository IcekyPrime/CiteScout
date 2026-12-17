"""Bounded, read-only GitHub README evidence for a single representative work."""
import os
import re
import time
from datetime import datetime, timezone

import requests

from backend.agent.trace import traced_request


MIN_STARS = 100
CANDIDATES_PER_QUERY = 2
TIME_BUDGET = 12
NOTE = "stars 仅表示仓库关注度，不是采用量；README 自述不等于独立验证，未命中不等于不存在。"


def _words(text):
    return re.findall(r"[^\W_]+", text, re.UNICODE)


def _phrase(text):
    return r"(?<!\w)" + r"[\W_]+".join(map(re.escape, _words(text))) + r"(?!\w)"


def _identifiers(work):
    patterns = [("arxiv", work.arxiv_id, r"(?:https?://arxiv\.org/(?:abs|pdf)/|arxiv:\s*)?(\d{4}\.\d{4,5}|[a-z.-]+/\d{7})(?:v\d+)?(?:\.pdf)?"),
                ("doi", work.doi, r"(?:https?://(?:dx\.)?doi\.org/|doi:\s*)?(10\.\d{4,9}/\S+)"),
                ("acl", work.acl_id, r"(?:https?://aclanthology\.org/)?([a-z]\d{2}-\d{4}|\d{4}\.[\w-]+\.\d+)/?")]
    ids = []
    for kind, value, pattern in patterns:
        m = re.fullmatch(pattern, (value or '').strip(), re.I)
        if m:
            ids.append((kind, m[1]))
    return ids


def _evidence(work, ids, text, fork):
    anchors = []
    for kind, identifier in ids:
        prefix = {"arxiv": r"(?:arxiv\.org/(?:abs|pdf)/|arxiv:\s*)", "acl": r"aclanthology\.org/", "doi": r"(?:https?://(?:dx\.)?doi\.org/|(?<![\w/]))"}[kind]
        suffix = (r"(?:v\d+)?(?:\.pdf)?" if kind == 'arxiv' else (r'/?' if kind == 'acl' else '')) + r"(?![\w/-]|\.[\w])"
        anchors.append((kind, re.compile(prefix + re.escape(identifier) + suffix, re.I)))
    if _words(work.title):
        anchors.append(('title_author', re.compile(_phrase(work.title), re.I)))
    best = None
    authors = [re.compile(_phrase(a), re.I) for a in work.authors if len(_words(a)) >= 2 or re.fullmatch(r'[\u3400-\u9fff]{2,}', a)]
    for kind, pattern in anchors:
        for m in pattern.finditer(text):
            start = max(text.rfind('\n', 0, m.start()) + 1, m.start() - 220)
            end = text.find('\n', m.end(), m.end() + 220)
            end = min(len(text), m.end()+220) if end < 0 else end
            if kind == 'title_author' and not any(a.search(text[start:end]) for a in authors):
                continue
            before = text[start:m.start()]
            # Match direct self-statements, not nearby keywords from a reading list or another paper.
            if kind != 'title_author' and _words(work.title):
                before = re.sub(r'\[' + _phrase(work.title) + r'\]\((?:https?://)?$', '', before, flags=re.I)
            link = r"\s*[\"\[(*_`]*(?:https?://(?:www\.)?)?$"
            official = r"^\s*(?:this (?:repository|repo) (?:contains|provides|is)|we (?:provide|release)) (?:the |our )?official (?:code|implementation) (?:for|of)\s+(?:our (?:paper|work)\s*)?"
            reuse = r"^\s*(?:we|this (?:project|repository|library|repo)) (?:use[s]?|adopt[s]?|implement[s]?|reimplement[s]?|integrate[s]?)\s+(?:(?:the (?:method|model|approach) (?:of|from)|the paper)\s+)?"
            implementation = r'^\s*this is (?:an? |the )?(?:(?:pytorch|tensorflow|jax) )?(?:re)?implementation of (?:the [\w-]+ model (?:in|from) )?'
            relation = 'mention'
            if re.search(official + link, before, re.I):
                relation = 'official_claim'
            elif re.search(reuse + link, before, re.I) or re.search(implementation + link, before, re.I):
                relation = 'reuse_claim'
            if fork:
                relation = 'fork'
            hit = {'relationship': relation, 'matched_by': kind, 'quote': text[start:end].strip()[:650]}
            if relation != 'mention':
                return hit
            if best is None:
                best = hit
    return best


class _Stop(Exception):
    def __init__(self, status, reason):
        self.status, self.reason = status, reason


def investigate_github_impact(work, *, min_stars=MIN_STARS, enabled=True):
    """Return a JSON-safe dict; never mutate work. Disable explicitly for offline workflows."""
    result = dict(status='not_checked', reason='', checked_at=None, min_stars=min_stars,
                  note=NOTE, queries=[], readmes_checked=0, repositories=[])
    if type(min_stars) is not int or min_stars < 0:
        result['reason'] = 'invalid_min_stars'
        return result
    ids = _identifiers(work)
    terms = [value for _, value in ids[:1]]
    title = ' '.join(_words(work.title))
    if title and (ids or work.authors):
        terms.append(title[:175])
    if not enabled or not terms:
        result['reason'] = 'disabled' if not enabled else 'insufficient_identity'
        return result
    result['checked_at'] = datetime.now(timezone.utc).isoformat()
    deadline = time.monotonic() + TIME_BUDGET
    seen = set()
    try:
        with requests.Session() as session:
            session.headers.update({'Accept': 'application/vnd.github+json', 'User-Agent': 'CS3602-research-impact'})
            if os.getenv('GITHUB_TOKEN'):
                session.headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']

            def get(path, **kwargs):
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise _Stop('partial', 'time_budget')
                operation = 'repository_readme' if path.endswith('/readme') else 'repository_search'
                response = traced_request(session.get, 'github', operation, 'GET', 1,
                                          'https://api.github.com' + path, timeout=min(4, remaining),
                                          allow_redirects=False, **kwargs)
                if response.status_code == 429 or (response.status_code == 403 and (response.headers.get('X-RateLimit-Remaining') == '0' or 'Retry-After' in response.headers or 'rate limit' in response.text.lower())):
                    raise _Stop('rate_limited', 'github_quota')
                if response.status_code == 404 and path.endswith('/readme'):
                    return None
                if response.status_code != 200:
                    raise _Stop('unavailable', f'http_{response.status_code}')
                return response

            incomplete = False
            for term in dict.fromkeys(terms):
                query = f'"{term}" in:readme stars:>={min_stars} fork:true'
                result['queries'].append(query)
                data = get('/search/repositories', params={'q': query, 'per_page': CANDIDATES_PER_QUERY}).json()
                incomplete |= bool(data.get('incomplete_results'))
                for repo in data['items'][:CANDIDATES_PER_QUERY]:
                    name = repo['full_name']
                    if name in seen or repo['stargazers_count'] < min_stars or not re.fullmatch(r'[\w.-]+/[\w.-]+', name):
                        continue
                    seen.add(name)
                    response = get(f'/repos/{name}/readme', headers={'Accept': 'application/vnd.github.raw+json'}, stream=True)
                    if response is None:
                        continue
                    with response:
                        body = bytearray()
                        for chunk in response.iter_content(16384):
                            body.extend(chunk)
                            if time.monotonic() >= deadline:
                                raise _Stop('partial', 'time_budget')
                            if len(body) > 262144:
                                incomplete = True
                                break
                    result['readmes_checked'] += 1
                    evidence = _evidence(work, ids, body[:262144].decode('utf-8', 'replace'), repo['fork'])
                    if evidence:
                        url = f'https://github.com/{name}'
                        result['repositories'].append(dict(full_name=name, url=url, readme_url=url+'#readme', stars=repo['stargazers_count'], fork=repo['fork'], **evidence))
            result['status'] = 'partial' if incomplete else ('matched' if result['repositories'] else 'no_match')
            result['reason'] = 'incomplete_search_or_readme' if incomplete else 'bounded_search'
    except _Stop as exc:
        result.update(status=exc.status, reason=exc.reason)
    except (requests.RequestException, ValueError, KeyError, TypeError, AttributeError) as exc:
        result.update(status='unavailable', reason=type(exc).__name__)
    return result
