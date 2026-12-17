from __future__ import annotations

from typing import Annotated, Literal, Self

from pydantic import BaseModel, Field, StringConstraints, model_validator

CitationType = Literal[
    "METHOD_ADOPTION",
    "METHOD_EXTENSION",
    "POSITIVE_ASSESSMENT",
    "DATASET_REUSE_ONLY",
    "BACKGROUND_MENTION",
    "NEGATIVE_OR_LIMITATION",
    "UNKNOWN",
]

VerificationStatus = Literal[
    "VERIFIED_FULLTEXT",
    "PARTIAL_ABSTRACT_ONLY",
    "FULLTEXT_UNAVAILABLE",
    "NOT_CHECKED",
]

Stance = Literal["POSITIVE", "NEUTRAL", "NEGATIVE", "UNCLEAR"]

RoleTier = Literal["core_first", "corresponding", "participant", "unverified"]

POSITIVE_CITATION_TYPES = {"METHOD_ADOPTION", "METHOD_EXTENSION", "POSITIVE_ASSESSMENT"}


class ScholarInput(BaseModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    institution: str = ""
    homepage: str = ""
    orcid: str = ""
    openalex_id: str = ""
    aliases: list[str] = Field(default_factory=list)


class Scope(BaseModel):
    year_from: int = 2015
    year_to: int = 2026
    max_representative_works: int = Field(default=5, ge=1)
    max_citing_per_work: int = Field(default=8, ge=0)
    max_fulltext_per_work: int = Field(default=8, ge=0)
    max_model_calls: int = Field(default=40, ge=0)
    investigate_github: bool = True
    github_min_stars: int = Field(default=100, ge=1)
    investigate_external: bool = True
    use_openalex_citations: bool = True

    @model_validator(mode="after")
    def check_year_order(self) -> Self:
        if self.year_from > self.year_to:
            raise ValueError("起始年份不能晚于结束年份")
        return self


class Focus(BaseModel):
    method_adoption: bool = True
    positive_assessment: bool = True
    research_extension: bool = True
    notable_scholar_citation: bool = True


class ResearchRequest(BaseModel):
    target: ScholarInput
    scope: Scope = Field(default_factory=Scope)
    focus: Focus = Field(default_factory=Focus)


class AuthorRole(BaseModel):
    author_position: int | None = None
    total_authors: int | None = None
    is_first_author: bool = False
    is_corresponding_author: bool | None = None
    is_co_first_author: bool | None = None
    role_tier: RoleTier = "unverified"
    author_role_evidence: str = ""


class Paper(BaseModel):
    paper_id: str
    title: str
    authors: list[str] = Field(default_factory=list)
    year: int | None = None
    venue: str = ""
    doi: str = ""
    arxiv_id: str = ""
    acl_id: str = ""
    citation_count: int | None = None
    abstract: str = ""
    open_access_pdf: str = ""
    source: str = ""


class RepresentativeWork(Paper):
    teacher_role: AuthorRole = Field(default_factory=AuthorRole)
    selection_reasons: list[str] = Field(default_factory=list)
    direction_relevance: float = 0.0
    candidate_count: int = 0
    github_impact: dict = Field(default_factory=dict)
    external_impact: dict = Field(default_factory=dict)


class CitationCandidate(Paper):
    author_identities: list[dict] = Field(default_factory=list)
    target_work_id: str
    citing_year: int | None = None
    notable_authors: list[str] = Field(default_factory=list)
    is_notable_author: bool = False


class Evidence(BaseModel):
    evidence_id: str
    target_paper_id: str
    target_title: str
    citing_paper_id: str
    citing_title: str
    citing_authors: list[str] = Field(default_factory=list)
    citing_year: int | None = None
    citation_context: str = ""
    context_position: str = ""
    source_url: str = ""
    paper_version: str = ""
    citation_type: CitationType = "UNKNOWN"
    citation_types: list[CitationType] = Field(default_factory=list)
    stance: Stance = "UNCLEAR"
    author_honor_evidence: list[str] = Field(default_factory=list)
    honor_checks: list[dict] = Field(default_factory=list)
    verified_quote: str = ""
    verification_status: VerificationStatus = "NOT_CHECKED"
    quote_verified: bool = False
    confidence: float = 0.0
    decision_note: str = ""
    llm_reasoning: str = ""


class Coverage(BaseModel):
    model_calls: int = 0
    works_selected: int = 0
    works_with_citations: int = 0
    candidates_found: int = 0
    candidates_deduped: int = 0
    candidates_selected: int = 0
    fulltext_attempted: int = 0
    fulltext_obtained: int = 0
    fulltext_parsed: int = 0
    context_located: int = 0
    classified: int = 0
    positive_evidence: int = 0
    filtered_negative_or_background: int = 0
    unknown_due_to_missing_fulltext: int = 0
    not_checked_due_to_budget: int = 0
    quote_verification_failed: int = 0
    failed_sources: dict[str, int] = Field(default_factory=dict)
    source_status: dict[str, dict] = Field(default_factory=dict)
    notes: list[str] = Field(default_factory=list)


class DecisionTraceEvent(BaseModel):
    ts: str
    run_id: str
    step: str
    target_id: str = ""
    action: str = ""
    trigger: str = ""
    tool: str = ""
    tool_args: dict = Field(default_factory=dict)
    result: str = ""
    rationale: str = ""
    state_before: str = ""
    state_after: str = ""


class RunResult(BaseModel):
    run_id: str
    status: Literal["running", "completed", "failed"]
    request: ResearchRequest
    scholar: dict = Field(default_factory=dict)
    representative_works: list[RepresentativeWork] = Field(default_factory=list)
    citation_candidates: list[CitationCandidate] = Field(default_factory=list)
    evidence: list[Evidence] = Field(default_factory=list)
    coverage: Coverage = Field(default_factory=Coverage)
    decision_trace: list[DecisionTraceEvent] = Field(default_factory=list)
    report_url: str = ""
    error: str = ""
