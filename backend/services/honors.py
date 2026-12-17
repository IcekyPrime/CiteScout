from __future__ import annotations

import re
import unicodedata
from collections import defaultdict
from html import unescape

from backend.config import settings
from backend.providers.http import HttpClient, ProviderError
from backend.utils import read_json


AAAI = 'https://aaai.org/about-aaai/aaai-awards/the-aaai-fellows-program/elected-aaai-fellows/'
S2 = 'https://api.semanticscholar.org/graph/v1/author/'


def _key(value: str) -> str:
    return ' '.join(re.findall(r'[^\W_]+', unicodedata.normalize('NFKC', value).casefold()))


def _text(html: str) -> str:
    return ' '.join(unescape(re.sub(r'<[^>]+>', '', html)).split())


def _aaai_roll(html: str) -> dict:
    roll = defaultdict(list)
    if not re.search(r'<h1\b[^>]*>\s*Elected AAAI Fellows\s*</h1>', html, re.I):
        return roll
    year = None
    for tag, body in re.findall(r'<(h2|p)\b[^>]*>(.*?)</\1>', html, re.S | re.I):
        if tag.lower() == 'h2':
            year = re.fullmatch(r'Elected in (\d{4})', _text(body))
            continue
        if not year:
            continue
        parts = re.split(r'<br\s*/?>', body, maxsplit=1, flags=re.I)
        if len(parts) != 2 or not _text(parts[1]).startswith('For '):
            continue
        header = parts[0]
        if ',' in _text(header):
            name, institution = _text(header).split(',', 1)
        else:
            fields = re.fullmatch(r'(.*?)<em>(.*?)</em>\s*', header, re.S)
            if not fields:
                continue
            name, institution = map(_text, fields.groups())
        if _key(name) and _key(institution):
            roll[_key(name)].append((institution.strip(), year[1]))
    return roll


class Honors:
    def __init__(self, http: HttpClient | None = None, profile_limit: int = 12) -> None:
        data = read_json(settings.data_dir / 'notable_scholars.json', {}) or {}
        self.registry = {_key(x['name']): x for x in data.get('scholars', [])}
        self.http = http or HttpClient()
        self.roll = None
        self.roll_error = ''
        self.profiles = {}
        self.profile_limit = profile_limit

    def _load(self):
        if self.roll is None:
            self.roll = {}
            try:
                self.roll = _aaai_roll(self.http.get_text(AAAI, source='aaai'))
                if not self.roll:
                    self.roll_error = 'AAAI 官方名录未返回可解析的当选记录'
            except ProviderError as exc:
                self.roll_error = f'AAAI 官方名录不可访问（{exc.status or "网络错误"}）'

    def _s2_institutions(self, author_id, name):
        if author_id not in self.profiles:
            if len(self.profiles) >= self.profile_limit:
                return [], '已达作者档案请求限额'
            try:
                profile = self.http.get_json(S2 + author_id, params={'fields': 'authorId,name,affiliations'}, source='semanticscholar')
                self.profiles[author_id] = (profile, '')
            except ProviderError as exc:
                self.profiles[author_id] = ({}, f'作者档案不可访问（{exc.status or "网络错误"}）')
        profile, error = self.profiles[author_id]
        if str(profile.get('authorId')) != author_id or _key(profile.get('name') or '') != _key(name):
            return [], error or '作者档案标识或姓名不一致'
        return profile.get('affiliations') or [], ''

    def evidence_metadata(self, authors: list[str], author_identities: list[dict] | None = None) -> dict:
        records = []
        for name in dict.fromkeys(authors):
            key = _key(name)
            ids = [a for a in author_identities or [] if _key(a['name']) == key]
            oa = [a for a in ids if re.fullmatch(r'A\d+', a.get('openalex_id', ''))]
            s2 = [a for a in ids if re.fullmatch(r'\d+', a.get('s2_id', ''))]
            url = ('https://openalex.org/' + oa[0]['openalex_id'] if oa else
                   'https://www.semanticscholar.org/author/' + s2[0]['s2_id'] if s2 else '')
            seed = self.registry.get(key, {})
            if url:
                self._load()
            entries = (self.roll or {}).get(key, [])
            if not (url or seed or entries):
                continue
            record = dict(name=name, status='candidate' if seed or entries else 'unverified',
                          title=seed.get('honor', ''), source_url=seed.get('evidence_url', ''), identity_url=url,
                          reason='本地名单仅作线索，未核实' if seed else '仅有论文作者标识，未找到匹配的当选记录')
            if self.roll_error:
                record['reason'] += '；' + self.roll_error
            if entries:
                record.update(title='AAAI Fellow', source_url=AAAI, reason='名录姓名相同，缺少一致的作者单位')
                if (len(entries) != 1 or len(oa) > 1 or len(s2) > 1
                        or sum(_key(author) == key for author in authors) > 1):
                    record.update(identity_url='', reason='同名或多个作者标识，无法唯一对应')
                elif url:
                    institution, year = entries[0]
                    affiliations = oa[0].get('institutions', []) if oa else []
                    if not affiliations and s2:
                        affiliations, reason = self._s2_institutions(s2[0]['s2_id'], name)
                        record['identity_url'] = 'https://www.semanticscholar.org/author/' + s2[0]['s2_id']
                        if reason:
                            record['reason'] += '；' + reason
                    if _key(institution) in {_key(i) for i in affiliations if i}:
                        record.update(status='verified', title=f'AAAI Fellow（{year}）',
                                      reason=f'引用论文作者标识与姓名对应，作者单位与 AAAI {year} 年当选条目一致：{institution}')
            records.append(record)
        return {'honor_records': records}

    def check(self, authors: list[str]) -> tuple[list[str], list[str]]:
        records = self.evidence_metadata(authors)['honor_records']
        return [], [f"{r['name']}：{r['title']}（未核实）" for r in records]
