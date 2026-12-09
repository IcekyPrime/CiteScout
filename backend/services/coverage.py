from __future__ import annotations

from backend.schemas import CitationCandidate, Coverage, Evidence, RepresentativeWork

POSITIVE = {"METHOD_ADOPTION", "METHOD_EXTENSION", "POSITIVE_ASSESSMENT"}
FILTERED = {"DATASET_REUSE_ONLY", "BACKGROUND_MENTION", "NEGATIVE_OR_LIMITATION"}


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
    cov.positive_evidence = sum(1 for e in evidence if set(e.citation_types) & POSITIVE)
    cov.filtered_negative_or_background = sum(
        1 for e in evidence if set(e.citation_types) & FILTERED and e.verification_status == "VERIFIED_FULLTEXT"
    )
    cov.unknown_due_to_missing_fulltext = sum(
        1 for e in evidence if e.verification_status == "FULLTEXT_UNAVAILABLE"
    )
    cov.quote_verification_failed = sum(
        1 for e in evidence if e.verification_status == "VERIFIED_FULLTEXT" and not e.quote_verified
    )
    cov.failed_sources = failed_sources
    return cov
