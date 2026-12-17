/**
 * 与后端（A 模块）的数据契约，字段名与 `docs/interface_contract.md` 保持一致。
 * 前端只读这些字段，不推断、不补全。
 */

export type CitationType =
  | 'METHOD_ADOPTION'
  | 'METHOD_EXTENSION'
  | 'POSITIVE_ASSESSMENT'
  | 'DATASET_REUSE_ONLY'
  | 'BACKGROUND_MENTION'
  | 'NEGATIVE_OR_LIMITATION'
  | 'UNKNOWN';

export type VerificationStatus =
  | 'VERIFIED_FULLTEXT'
  | 'PARTIAL_ABSTRACT_ONLY'
  | 'FULLTEXT_UNAVAILABLE'
  | 'NOT_CHECKED';

export type Stance = 'POSITIVE' | 'NEUTRAL' | 'NEGATIVE' | 'UNCLEAR';
export type RunStatus = 'running' | 'completed' | 'failed';
export type RoleTier = 'core_first' | 'corresponding' | 'participant' | 'unverified';

export interface AuthorRole {
  author_position: number | null;
  total_authors: number | null;
  is_first_author: boolean;
  is_corresponding_author: boolean | null;
  is_co_first_author: boolean | null;
  /** 角色分档；旧运行结果没有该字段 */
  role_tier?: RoleTier;
  author_role_evidence: string;
}

export interface GitHubImpact {
  status: string;
  checked_at: string | null;
  min_stars: number;
  repositories: {
    full_name: string;
    url: string;
    readme_url: string;
    stars: number;
    relationship: string;
    quote: string;
  }[];
}

export interface HFAsset {
  kind: string;
  id: string;
  url: string;
  author: string;
  downloads: number | null;
  likes: number | null;
  relation: string;
  matched_by: string;
  base_models: string[];
  quote: string;
}

export interface HuggingFaceImpact {
  status: string;
  reason?: string;
  checked_at?: string | null;
  endpoint?: string;
  note?: string;
  queries?: string[];
  assets: HFAsset[];
  summary: {
    models: number;
    datasets: number;
    spaces: number;
    downloads: number;
    likes: number;
    derivatives: number;
  };
}

export interface CommunityImpact {
  status: string;
  reason?: string;
  checked_at?: string | null;
  note?: string;
  stories: {
    id: string;
    title: string;
    url: string;
    hn_url: string;
    points: number;
    num_comments: number;
    created_at: string;
    matched_by: string;
    quote: string;
  }[];
  comments: {
    id: string;
    story_title: string;
    story_id: string;
    hn_url: string;
    created_at: string;
    matched_by: string;
    quote: string;
  }[];
  summary: { stories: number; comments: number; points: number; story_comments: number };
}

export interface IndustryImpact {
  status: string;
  reason?: string;
  checked_at?: string | null;
  note?: string;
  citing_total: number;
  citing_checked: number;
  company_papers: number;
  company_share: number;
  companies: { name: string; papers: number }[];
  examples: { paper_id: string; title: string; year: number | null; companies: string[]; url: string }[];
}

export interface ExternalImpact {
  enabled: boolean;
  checked_at: string;
  huggingface: HuggingFaceImpact;
  community: CommunityImpact;
  industry: IndustryImpact;
}

export interface RepresentativeWork {
  github_impact?: GitHubImpact | null;
  external_impact?: ExternalImpact | null;
  paper_id: string;
  title: string;
  authors: string[];
  year: number | null;
  venue: string;
  doi: string;
  arxiv_id: string;
  acl_id: string;
  citation_count: number | null;
  abstract: string;
  open_access_pdf: string;
  source: string;
  teacher_role: AuthorRole;
  selection_reasons: string[];
  direction_relevance: number;
  candidate_count: number;
}

export interface HonorCheck {
  name: string;
  status: 'verified' | 'candidate' | 'unverified';
  title: string;
  source_url: string;
  identity_url?: string;
  reason?: string;
}

export interface EvidenceRecord {
  honor_checks?: HonorCheck[];
  honor_records?: HonorCheck[];
  verified_quote?: string;
  evidence_id: string;
  target_paper_id: string;
  target_title: string;
  citing_paper_id: string;
  citing_title: string;
  citing_authors: string[];
  citing_year: number | null;
  citation_context: string;
  context_position: string;
  source_url: string;
  paper_version: string;
  citation_type: CitationType;
  citation_types: CitationType[];
  stance: Stance;
  author_honor_evidence: string[];
  verification_status: VerificationStatus;
  quote_verified: boolean;
  confidence: number;
  decision_note: string;
  llm_reasoning: string;
}

export interface Coverage {
  works_selected: number;
  works_with_citations: number;
  candidates_found: number;
  candidates_deduped: number;
  candidates_selected: number;
  fulltext_attempted: number;
  fulltext_obtained: number;
  fulltext_parsed: number;
  context_located: number;
  classified: number;
  positive_evidence: number;
  filtered_negative_or_background: number;
  unknown_due_to_missing_fulltext: number;
  /** 超出单篇全文预算未核查（旧运行结果没有该字段） */
  not_checked_due_to_budget?: number;
  quote_verification_failed: number;
  failed_sources: Record<string, number>;
  /** 数据源可用性探测结果（旧运行结果没有该字段） */
  source_status?: Record<string, SourceStatus>;
  notes: string[];
}

/** 后端 providers 的可用性探测记录，只用于说明数据源局限，不作为引用证据 */
export interface SourceStatus {
  available: boolean;
  url?: string;
  reason?: string;
  detail?: string;
  checked_at?: string;
  method?: string;
}

export interface TraceEvent {
  ts: string;
  run_id: string;
  step: string;
  target_id: string;
  action: string;
  trigger: string;
  tool: string;
  tool_args: Record<string, unknown>;
  result: string;
  rationale: string;
  state_before: string;
  state_after: string;
}

export interface InstitutionResolution {
  input?: string;
  canonical?: string;
  score?: number;
  method?: string;
  needs_review?: boolean;
}

export interface ScholarInfo {
  id?: string;
  name: string;
  english_name?: string;
  institution?: string;
  lab?: string;
  homepage?: string;
  orcid?: string;
  openalex_id?: string;
  email?: string;
  research_interests?: string[];
  research_interests_zh?: string[];
  aliases?: string[];
  /** 课程学者库中的种子论文来源（后端新增字段） */
  seed_papers?: string;
  /** 机构消歧结果（后端新增字段） */
  institution_resolution?: InstitutionResolution;
}

export interface ResearchRequest {
  target: {
    name: string;
    institution: string;
    homepage: string;
    orcid: string;
    openalex_id: string;
    aliases: string[];
  };
  scope: {
    year_from: number;
    year_to: number;
    max_representative_works: number;
    max_citing_per_work: number;
    max_fulltext_per_work: number;
    investigate_github?: boolean;
    github_min_stars?: number;
    investigate_external?: boolean;
    max_model_calls?: number;
    use_openalex_citations?: boolean;
  };
  focus: {
    method_adoption: boolean;
    positive_assessment: boolean;
    research_extension: boolean;
    notable_scholar_citation: boolean;
  };
}

export interface RunListItem {
  run_id: string;
  status: RunStatus;
}

export interface RunStatusResponse {
  run_id: string;
  status: RunStatus;
  error: string;
  summary: {
    works: number;
    evidence: number;
    coverage: Partial<Coverage>;
  };
  report_url: string;
}

/** 一次运行的完整前端数据（由 outputs/ 静态文件拼装） */export interface RunBundle {
  runId: string;
  scholar: ScholarInfo;
  works: RepresentativeWork[];
  evidence: EvidenceRecord[];
  coverage: Coverage;
  trace: TraceEvent[];
  input: ResearchRequest | null;
  reportUrl: string;
  loadedAt: string;
}

/** 后端模型与 API 配置（密钥永不回传明文） */
export interface ApiConfig {
  provider: string;
  base_url: string;
  model: string;
  api_key_set: boolean;
  api_key_hint: string;
  openalex_api_key_set: boolean;
}

export interface ApiConfigInput {
  provider: string;
  base_url: string;
  model: string;
  api_key?: string;
  openalex_api_key?: string;
}

export interface ApiTestResult {
  ok: boolean;
  message: string;
  latency_ms?: number;
}
