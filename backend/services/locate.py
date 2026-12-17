from __future__ import annotations

import bisect
import re
from typing import Any

from backend.utils import norm_key

SECTION_RE = re.compile(
    r"(?im)^\s*(?:\d+\.?\s*)?(abstract|introduction|related work|background|"
    r"preliminaries|method|approach|proposed|experiments?|results?|discussion|"
    r"conclusion|limitations)\s*$"
)

USE_CUES = (
    "we use", "we apply", "we adopt", "we employ", "we train", "we fine-tune",
    "we build", "we extend", "we initialize", "initialized from", "based on",
    "our experiments", "our model", "our method", "we compare", "as a baseline",
    "baseline", "backbone", "built upon", "follow", "adopt",
)

LIMIT_CUES = ("limitation", "struggles", "fails", "however", "cannot", "worse", "degrade")


def _occurrence_score(text: str, start: int, end: int) -> int:
    window = text[max(0, start - 350): end + 350].lower()
    score = 0
    for cue in USE_CUES:
        if cue in window:
            score += 2
    for cue in LIMIT_CUES:
        if cue in window:
            score -= 1
    if "(" in text[start:end] or "[" in text[start:end]:
        score += 1
    return score


RANGE_TWO_RE = re.compile(r"\[\s*(\d{1,3})\s*\]\s*[-–—~]\s*\[\s*(\d{1,3})\s*\]")
RANGE_ONE_RE = re.compile(r"\[\s*(\d{1,3})\s*[-–—~]\s*(\d{1,3})\s*\]")


def _numeric_matches(text: str, label: str) -> list[re.Match]:
    matches = list(_numeric_ref_pattern(label).finditer(text))
    try:
        target = int(label)
    except ValueError:
        return matches
    for pattern in (RANGE_TWO_RE, RANGE_ONE_RE):
        for m in pattern.finditer(text):
            start, end = int(m.group(1)), int(m.group(2))
            if min(start, end) <= target <= max(start, end):
                matches.append(m)
    return matches


def _best_numeric(text: str, label: str) -> re.Match | None:
    matches = _numeric_matches(text, label)
    if not matches:
        return None
    return max(matches, key=lambda m: (_occurrence_score(text, m.start(), m.end()), -m.start()))


REFERENCE_HEADING = re.compile(
    r"(?im)^[ \t]*(?:[■•][ \t]*)?(?:\d+(?:\.\d+)*\.?[ \t]+)?"
    r"(?:references|bibliography)[ \t]*:?[ \t\r]*$"
)
APPENDIX_HEADING = re.compile(
    r"(?im)^[ \t]*(?:appendix(?:[ \t]+(?:[a-z]|\d+))?|appendices|"
    r"supplement(?:ary|al)?[ \t]+materials?|supplement)"
    r"(?:[ \t]*[:–—-][ \t]+[^\n.!?]+)?[ \t\r]*$"
)


def _find_references_start(pages: list[str]) -> int | None:
    return next((i for i, page in enumerate(pages) if REFERENCE_HEADING.search(page)), None)


def _title_pattern(title: str) -> re.Pattern | None:
    words = re.findall(r"[A-Za-z0-9]+", title)
    words = [w for w in words if len(w) >= 1]
    if len(words) < 4:
        return None
    return re.compile(r"\W+".join(re.escape(w) for w in words), re.I)


def _find_title_span(text: str, title: str) -> int:
    pattern = _title_pattern(title)
    if not pattern:
        return -1
    m = pattern.search(text)
    return m.start() if m else -1


def _numeric_label_near(text: str, pos: int) -> str | None:
    window = text[max(0, pos - 500):pos]
    matches = list(re.finditer(r"^\s*\[(\d{1,3})\]\s*|^\s*(\d{1,3})\.\s+", window, re.MULTILINE))
    if not matches:
        return None
    m = matches[-1]
    return m.group(1) or m.group(2)


def _numeric_ref_pattern(label: str) -> re.Pattern:
    return re.compile(r"\[[^\]]{0,60}\b" + re.escape(label) + r"\b[^\]]{0,60}\]")


def _author_year_match(body: str, surname: str, year: str | None) -> re.Match | None:
    if not surname or not year:
        return None
    try:
        y = int(year)
        years = [str(y), str(y - 1), str(y + 1)]
    except ValueError:
        years = [str(year)]
    pattern = re.compile(
        r"(?<![A-Za-z])" + re.escape(surname) + r"(?![A-Za-z])" + r".{0,80}?(" + "|".join(map(re.escape, years)) + r")",
        re.I | re.S,
    )
    matches = list(pattern.finditer(body))
    if not matches:
        return None
    scored = []
    for m in matches:
        chunk = m.group(0).lower()
        score = _occurrence_score(body, m.start(), m.end())
        if "et al" in chunk:
            score += 4
        if "," in chunk:
            score += 1
        if m.group(1) == str(year):
            score += 2
        scored.append((score, -m.start(), m))
    scored.sort(reverse=True)
    return scored[0][2]


def _ngram_match(body: str, title: str) -> re.Match | None:
    words = [w for w in re.findall(r"[A-Za-z0-9]+", title) if len(w) >= 4]
    if len(words) < 3:
        return None
    for n in (5, 4, 3):
        for i in range(0, max(1, len(words) - n + 1)):
            phrase = r"\W+".join(re.escape(w) for w in words[i:i + n])
            m = re.search(phrase, body, re.I)
            if m:
                return m
    return None


def _page_of(offset: int, cumulative: list[int]) -> int:
    return bisect.bisect_right(cumulative, offset)


def _section_at(text: str, offset: int) -> str:
    window = text[max(0, offset - 4000):offset]
    matches = list(SECTION_RE.finditer(window))
    return matches[-1].group(1).title() if matches else ""


def _context_around(text: str, start: int, end: int, before: int = 1, after: int = 1) -> str:
    left_bound = max(0, start - 900)
    right_bound = min(len(text), end + 900)
    left_hits = list(re.finditer(r"[.!?]\s", text[left_bound:start]))
    if len(left_hits) >= before:
        left = left_bound + left_hits[-before].end()
    else:
        left = left_bound
    right_hits = list(re.finditer(r"[.!?]\s", text[end:right_bound]))
    if len(right_hits) >= after:
        right = end + right_hits[after - 1].end()
    else:
        right = right_bound
    return re.sub(r"\s+", " ", text[left:right]).strip()


def locate_context(
    pages: list[str],
    target_title: str,
    target_authors: list[str],
    target_year: int | None,
) -> dict[str, Any]:
    full = "\n".join(pages)
    cumulative: list[int] = []
    total = 0
    for p in pages:
        cumulative.append(total)
        total += len(p) + 1

    references = REFERENCE_HEADING.search(full)
    appendix = APPENDIX_HEADING.search(full, references.end()) if references else None
    body_text = full[:references.start()] if references else full
    ref_text = full[references.end():appendix.start() if appendix else None] if references else ""

    result: dict[str, Any] = {
        "context": "",
        "context_expanded": "",
        "position": "",
        "method": "none",
        "confidence": 0.0,
        "ref_label": "",
        "ref_entry": "",
        "ref_similarity": 0.0,
    }

    title_pos = _find_title_span(ref_text, target_title) if ref_text else -1
    if title_pos >= 0:
        result["ref_similarity"] = 1.0
        result["ref_entry"] = ref_text[max(0, title_pos - 200): title_pos + 500]
    else:
        nk_title = norm_key(target_title)
        nk_refs = norm_key(ref_text)
        if nk_title and nk_title in nk_refs:
            result["ref_similarity"] = 0.9

    surname = target_authors[0].split()[-1] if target_authors else ""
    year = str(target_year) if target_year else ""

    if result["ref_similarity"] < 0.45 and not (surname and year):
        return result

    match = None
    method = "none"
    numeric_label = ""
    if title_pos >= 0:
        label = _numeric_label_near(ref_text, title_pos)
        if label:
            result["ref_label"] = f"[{label}]"
            numeric_label = label
    elif surname and year:
        result["ref_label"] = f"{surname} {year}"

    def try_match(text: str, allow_ngram: bool) -> tuple[re.Match | None, str]:
        if numeric_label:
            m = _best_numeric(text, numeric_label)
            if m:
                return m, "numeric_label"
        # 型号式题名前缀比常见姓氏和相邻年份更能区分同名引用。
        prefix = target_title.partition(":")[0].strip()
        if re.fullmatch(r"[A-Za-z0-9]+(?:-[A-Za-z0-9]+)+", prefix) and any(c.isdigit() for c in prefix):
            named = re.search(r"(?<!\w)" + re.escape(prefix) + r"(?!\w)", text, re.I)
            if named:
                return named, "title_ngram"
        if surname and year:
            m = _author_year_match(text, surname, year)
            if m:
                return m, "author_year"
        if allow_ngram:
            m = _ngram_match(text, target_title)
            if m:
                return m, "title_ngram"
        return None, "none"

    match, method = try_match(body_text, True)
    used_text = body_text
    body_offset = 0
    if match is None and appendix:
        body_offset = appendix.end()
        appendix_refs = REFERENCE_HEADING.search(full, body_offset)
        used_text = full[body_offset:appendix_refs.start() if appendix_refs else None]
        match, method = try_match(used_text, False)

    if match is None:
        return result

    context = _context_around(used_text, match.start(), match.end(), 1, 1)
    expanded = _context_around(used_text, match.start(), match.end(), 3, 3)
    page = _page_of(body_offset + match.start(), cumulative) if cumulative else 1
    section = _section_at(used_text, match.start())

    confidence = {
        "numeric_label": 0.9,
        "author_year": 0.78,
        "title_ngram": 0.5,
    }.get(method, 0.0)

    result.update(
        {
            "context": context,
            "context_expanded": expanded,
            "position": f"p.{page}" + (f", §{section}" if section else ""),
            "method": method,
            "confidence": confidence,
        }
    )
    return result
