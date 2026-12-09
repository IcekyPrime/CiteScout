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


def _best_numeric(text: str, pattern: re.Pattern) -> re.Match | None:
    matches = list(pattern.finditer(text))
    if not matches:
        return None
    return max(matches, key=lambda m: (_occurrence_score(text, m.start(), m.end()), -m.start()))


def _find_references_start(pages: list[str]) -> int | None:
    for i in range(len(pages) - 1, -1, -1):
        if re.search(r"(?im)^\s*(references|bibliography)\s*$", pages[i]):
            return i
    for i in range(len(pages) - 1, max(int(len(pages) * 0.5) - 1, -1), -1):
        if re.search(r"(?i)\breferences\b", pages[i]):
            return i
    return None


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
        re.escape(surname) + r".{0,80}?(" + "|".join(map(re.escape, years)) + r")",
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
    return bisect.bisect_right(cumulative, offset) + 1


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

    ref_start = _find_references_start(pages)
    ref_text = "\n".join(pages[ref_start:]) if ref_start is not None else ""
    body_text = "\n".join(pages[:ref_start]) if ref_start is not None else full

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
    numeric_pat = None
    if title_pos >= 0:
        label = _numeric_label_near(ref_text, title_pos)
        if label:
            result["ref_label"] = f"[{label}]"
            numeric_pat = _numeric_ref_pattern(label)
    elif surname and year:
        result["ref_label"] = f"{surname} {year}"

    def try_match(text: str, allow_ngram: bool) -> tuple[re.Match | None, str]:
        if numeric_pat is not None:
            m = _best_numeric(text, numeric_pat)
            if m:
                return m, "numeric_label"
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
    if match is None and ref_start is not None:
        # 有些论文把附录放在参考文献之后；在去除参考文献条目后的全文里再找一次
        masked = full
        ref_offset = len(body_text) + 1
        if title_pos >= 0:
            start = max(0, ref_offset + title_pos - 400)
            end = min(len(masked), ref_offset + title_pos + 900)
            masked = masked[:start] + " " * (end - start) + masked[end:]
        match, method = try_match(masked, False)
        used_text = masked

    if match is None:
        return result

    context = _context_around(used_text, match.start(), match.end(), 1, 1)
    expanded = _context_around(used_text, match.start(), match.end(), 3, 3)
    page = _page_of(match.start(), cumulative) if cumulative else 1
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
