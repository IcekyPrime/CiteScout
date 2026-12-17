from __future__ import annotations

from backend.schemas import CitationCandidate, Coverage, Evidence, RepresentativeWork

POSITIVE = {"METHOD_ADOPTION", "METHOD_EXTENSION", "POSITIVE_ASSESSMENT"}
FILTERED = {"DATASET_REUSE_ONLY", "BACKGROUND_MENTION", "NEGATIVE_OR_LIMITATION"}


def is_positive_evidence(e: Evidence) -> bool:
    """目标验收计数：主分类为正向、正文已核查且有语境位置、引文回查通过。

    citation_types 只用于展示，不参与计数，避免多标签重复计入正向与过滤。
    """
    return (
        e.verification_status == "VERIFIED_FULLTEXT"
        and bool(e.context_position)
        and bool(e.quote_verified)
        and e.citation_type in POSITIVE
    )


def is_filtered_evidence(e: Evidence) -> bool:
    """过滤计数：按主分类判定，正文已核查且有语境位置。"""
    return (
        e.verification_status == "VERIFIED_FULLTEXT"
        and bool(e.context_position)
        and e.citation_type in FILTERED
    )


def tally_group(e: Evidence) -> str:
    """把一条证据唯一归入 positive、filtered、missing_fulltext、not_checked 或 unknown。"""
    if is_positive_evidence(e):
        return "positive"
    if is_filtered_evidence(e):
        return "filtered"
    if e.verification_status == "FULLTEXT_UNAVAILABLE":
        return "missing_fulltext"
    if e.verification_status == "NOT_CHECKED":
        return "not_checked"
    return "unknown"


def build_coverage(
    works: list[RepresentativeWork],
    candidates: list[CitationCandidate],
    evidence: list[Evidence],
    citation_meta: list[dict],
    fulltext_stats: dict,
    failed_sources: dict[str, int],
) -> Coverage:
    cov = Coverage()
    cov.works_selected = len(works)
    cov.works_with_citations = sum(1 for w in works if w.candidate_count > 0)
    cov.candidates_found = sum(int(m.get("raw_count", 0)) for m in citation_meta)
    cov.candidates_deduped = sum(int(m.get("deduped", 0)) for m in citation_meta)
    cov.candidates_selected = len(candidates)
    cov.fulltext_attempted = fulltext_stats.get("attempted", 0)
    cov.fulltext_obtained = fulltext_stats.get("obtained", 0)
    cov.fulltext_parsed = fulltext_stats.get("parsed", 0)
    cov.context_located = sum(1 for e in evidence if e.context_position)
    cov.classified = sum(
        1 for e in evidence if e.verification_status == "VERIFIED_FULLTEXT" and e.context_position
    )
    cov.positive_evidence = sum(1 for e in evidence if is_positive_evidence(e))
    cov.filtered_negative_or_background = sum(1 for e in evidence if is_filtered_evidence(e))
    cov.unknown_due_to_missing_fulltext = sum(
        1 for e in evidence if e.verification_status == "FULLTEXT_UNAVAILABLE"
    )
    cov.not_checked_due_to_budget = sum(
        1 for e in evidence if e.verification_status == "NOT_CHECKED"
    )
    cov.quote_verification_failed = sum(
        1 for e in evidence if e.verification_status == "VERIFIED_FULLTEXT" and not e.quote_verified
    )
    cov.failed_sources = failed_sources
    return cov
