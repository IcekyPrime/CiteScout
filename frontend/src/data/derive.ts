import type {
  CitationType,
  Coverage,
  EvidenceRecord,
  RoleTier,
  RunBundle,
  VerificationStatus,
} from './contract';

export function verifiedHonors(e: EvidenceRecord) {
  return (e.honor_checks ?? e.honor_records ?? []).flatMap((record, index) =>
    record.status === 'verified' && record.name?.trim() && /^https?:\/\//i.test(record.source_url)
      ? [{ id: JSON.stringify([e.evidence_id, index]), record, evidence: e }]
      : [],
  );
}

export function verifiedPageLink(e: EvidenceRecord) {
  if (!e.quote_verified || !e.verified_quote?.trim() || e.verification_status !== 'VERIFIED_FULLTEXT' || !e.paper_version?.trim()) return null;
  const match = /^p\.([1-9]\d*)(?:, §[^\r\n]+)?$/.exec(e.context_position);
  if (!match || !Number.isSafeInteger(Number(match[1]))) return null;
  try {
    const url = new URL(e.source_url);
    if (!['http:', 'https:'].includes(url.protocol)) return null;
    const arxiv = /^(?:www\.)?arxiv\.org$/i.test(url.hostname);
    if (arxiv && !/\/pdf\/.+v\d+(?:\.pdf)?$/i.test(url.pathname)) return null;
    if (!arxiv && !/\.pdf$/i.test(url.pathname) && !(url.hostname === 'openreview.net' && url.pathname === '/pdf' && url.searchParams.has('id'))) return null;
    url.hash = `page=${match[1]}`;
    return { page: match[1], url: url.href };
  } catch { return null; }
}

/** 与后端 coverage.py 完全一致的口径 */
export const POSITIVE_TYPES: CitationType[] = ['METHOD_ADOPTION', 'METHOD_EXTENSION', 'POSITIVE_ASSESSMENT'];
export const FILTERED_TYPES: CitationType[] = ['DATASET_REUSE_ONLY', 'BACKGROUND_MENTION', 'NEGATIVE_OR_LIMITATION'];

export interface CitationMeta {
  label: string;
  color: string;
  order: number;
}

export const CITATION_META: Record<CitationType, CitationMeta> = {
  METHOD_ADOPTION: { label: '方法采纳', color: '#2E7D32', order: 1 },
  METHOD_EXTENSION: { label: '方法扩展', color: '#1565C0', order: 2 },
  POSITIVE_ASSESSMENT: { label: '正面评价', color: '#00838F', order: 3 },
  DATASET_REUSE_ONLY: { label: '仅数据复用', color: '#B26A00', order: 4 },
  BACKGROUND_MENTION: { label: '背景提及', color: '#6B7280', order: 5 },
  NEGATIVE_OR_LIMITATION: { label: '负向/局限', color: '#C62828', order: 6 },
  UNKNOWN: { label: '用途未知', color: '#9CA3AF', order: 7 },
};

/** 深色主题下提高明度的同一组语义色，保证在深色画布上的可读性 */
export const CITATION_DARK: Record<CitationType, string> = {
  METHOD_ADOPTION: '#6fcf7d',
  METHOD_EXTENSION: '#7aa2ff',
  POSITIVE_ASSESSMENT: '#4fd1c5',
  DATASET_REUSE_ONLY: '#e0a24a',
  BACKGROUND_MENTION: '#9aa5b4',
  NEGATIVE_OR_LIMITATION: '#f08a8a',
  UNKNOWN: '#8b95a3',
};

export function citationColor(type: CitationType, dark: boolean): string {
  const meta = CITATION_META[type] ?? CITATION_META.UNKNOWN;
  if (!dark) return meta.color;
  return CITATION_DARK[type] ?? CITATION_DARK.UNKNOWN;
}

export const CITATION_ORDER: CitationType[] = (Object.keys(CITATION_META) as CitationType[]).sort(
  (a, b) => CITATION_META[a].order - CITATION_META[b].order,
);

export const VERIFICATION_META: Record<VerificationStatus, { label: string; tone: 'ok' | 'partial' | 'missing' | 'none' }> = {
  VERIFIED_FULLTEXT: { label: '正文已核查', tone: 'ok' },
  PARTIAL_ABSTRACT_ONLY: { label: '仅摘要', tone: 'partial' },
  FULLTEXT_UNAVAILABLE: { label: '缺全文', tone: 'missing' },
  NOT_CHECKED: { label: '未核查', tone: 'none' },
};

/** 英文界面用的枚举名（中文界面继续用 CITATION_META / VERIFICATION_META 的 label） */
export const CITATION_EN: Record<CitationType, string> = {
  METHOD_ADOPTION: 'Method adoption',
  METHOD_EXTENSION: 'Method extension',
  POSITIVE_ASSESSMENT: 'Positive assessment',
  DATASET_REUSE_ONLY: 'Dataset reuse only',
  BACKGROUND_MENTION: 'Background mention',
  NEGATIVE_OR_LIMITATION: 'Negative / limitation',
  UNKNOWN: 'Unknown purpose',
};

export const VERIFICATION_EN: Record<VerificationStatus, string> = {
  VERIFIED_FULLTEXT: 'Full text verified',
  PARTIAL_ABSTRACT_ONLY: 'Abstract only',
  FULLTEXT_UNAVAILABLE: 'No full text',
  NOT_CHECKED: 'Not checked',
};

/** 后端 trace.jsonl 中的 step 展示名 */
export const STEP_LABEL: Record<string, [string, string]> = {
  START: ['启动', 'Start'],
  RESOLVE_SCHOLAR: ['学者身份核验', 'Resolve scholar'],
  SELECT_WORKS: ['代表作筛选', 'Select works'],
  TRACK_CITATIONS: ['引用检索', 'Track citations'],
  ACQUIRE_FULLTEXT: ['全文获取', 'Acquire full text'],
  LOCATE_CONTEXT: ['引用语境定位', 'Locate context'],
  CLASSIFY: ['引用性质分类', 'Classify citation'],
  REPORT: ['报告生成', 'Generate report'],
  STOP: ['结束', 'Stop'],
};

export function stepLabel(step: string, t: (zh: string, en: string) => string): string {
  const item = STEP_LABEL[step];
  return item ? t(item[0], item[1]) : step;
}

/** 后端 trace.jsonl 中的 action 展示名（新增动作在此登记） */
export const ACTION_LABEL: Record<string, [string, string]> = {
  USE_REGISTRY: ['命中课程学者库', 'Registry hit'],
  FALLBACK_SEARCH: ['回退检索学者', 'Fallback scholar search'],
  SELECT_TOP_N: ['筛选代表作', 'Select works'],
  QUERY_CITATIONS: ['检索后续引用', 'Query citations'],
  SEARCH_ALTERNATIVE_VERSION: ['寻找替代版本', 'Search alternative version'],
  EXPAND_CONTEXT: ['扩展引用上下文', 'Expand context'],
  RECLASSIFY: ['按规则改判', 'Reclassify'],
  VERIFY_AUTHOR: ['核验引用者身份', 'Verify author'],
  STOP_FOR_THIS_PAPER: ['停止核查该篇', 'Stop for this paper'],
  STOP_FOR_IDENTITY_REVIEW: ['身份待核，停止采集', 'Stop for identity review'],
  SKIP_DUE_TO_BUDGET: ['超出预算未核查', 'Skip due to budget'],
  STOP: ['结束本次调查', 'Stop'],
};

export function actionLabel(action: string, t: (zh: string, en: string) => string): string {
  const item = ACTION_LABEL[action];
  return item ? t(item[0], item[1]) : action;
}

/** coverage.source_status 中的数据源展示名 */
const SOURCE_LABEL: Record<string, string> = {
  openalex: 'OpenAlex',
  semanticscholar: 'Semantic Scholar',
  semantic_scholar: 'Semantic Scholar',
  arxiv: 'arXiv',
  acl: 'ACL Anthology',
  crossref: 'Crossref',
  unpaywall: 'Unpaywall',
  open_access: 'Open Access',
};

export function isSupportedSource(id: string): boolean {
  return Object.prototype.hasOwnProperty.call(SOURCE_LABEL, id);
}

export function sourceLabel(id: string): string {
  return SOURCE_LABEL[id] ?? id;
}

/** 作者角色分档展示名（与后端 works.py / 报告模板一致） */
export const ROLE_TIER_LABEL: Record<RoleTier, [string, string]> = {
  core_first: ['核心代表作（第一作者）', 'Core first-author work'],
  corresponding: ['通讯代表作', 'Corresponding-author work'],
  participant: ['参与论文', 'Participating work'],
  unverified: ['署名待核', 'Authorship unverified'],
};

export function roleTierLabel(tier: string | undefined, t: (zh: string, en: string) => string): string {
  const item = tier ? ROLE_TIER_LABEL[tier as RoleTier] : undefined;
  return item ? t(item[0], item[1]) : t('未核实（未记录分档）', 'Unverified (not recorded)');
}

export const STANCE_LABEL: Record<string, string> = {
  POSITIVE: '正面',
  NEUTRAL: '中性',
  NEGATIVE: '负面',
  UNCLEAR: '不明确',
};

export type EvidenceGroup = 'positive' | 'filtered' | 'unknown';

/** 计入正向证据：与后端 coverage.py 一致，按主分类判定并要求正文已核查、定位到语境、引文回查通过 */
export function isCounted(e: EvidenceRecord): boolean {
  return (
    e.verification_status === 'VERIFIED_FULLTEXT' &&
    Boolean(e.context_position) &&
    e.quote_verified &&
    POSITIVE_TYPES.includes(e.citation_type)
  );
}

/** 过滤证据：按主分类判定，正文已核查且有语境位置 */
export function isFiltered(e: EvidenceRecord): boolean {
  return (
    e.verification_status === 'VERIFIED_FULLTEXT' &&
    Boolean(e.context_position) &&
    FILTERED_TYPES.includes(e.citation_type)
  );
}

export function evidenceGroup(e: EvidenceRecord): EvidenceGroup {
  if (isCounted(e)) return 'positive';
  if (isFiltered(e)) return 'filtered';
  return 'unknown';
}

export function workStats(evidence: EvidenceRecord[], paperId: string) {
  const list = evidence.filter((e) => e.target_paper_id === paperId);
  return {
    total: list.length,
    positive: list.filter(isCounted).length,
    filtered: list.filter((e) => evidenceGroup(e) === 'filtered').length,
    unknown: list.filter((e) => evidenceGroup(e) === 'unknown').length,
  };
}

/** 引用性质分布：按主分类统计 */
export function typeDistribution(evidence: EvidenceRecord[]): Record<CitationType, number> {
  const out = {} as Record<CitationType, number>;
  for (const t of CITATION_ORDER) out[t] = 0;
  for (const e of evidence) out[e.citation_type] = (out[e.citation_type] ?? 0) + 1;
  return out;
}

export interface CoverageCheck {
  issues: string[];
}

/** 用证据表复算后端统计；不一致时提示，但不修改展示值 */
export function coverageCheck(bundle: RunBundle, t: (zh: string, en: string) => string): CoverageCheck {
  const { coverage: c, evidence, works } = bundle;
  const issues: string[] = [];
  const positive = evidence.filter(isCounted).length;
  const filtered = evidence.filter(isFiltered).length;
  const unknown = evidence.filter((e) => e.verification_status === 'FULLTEXT_UNAVAILABLE').length;
  const quoteFailed = evidence.filter((e) => e.verification_status === 'VERIFIED_FULLTEXT' && !e.quote_verified).length;

  if (works.length !== c.works_selected) {
    issues.push(
      t(
        `代表作：统计 ${c.works_selected} 篇，结果文件 ${works.length} 篇`,
        `Works: coverage says ${c.works_selected}, the result file has ${works.length}`,
      ),
    );
  }
  if (positive !== c.positive_evidence) {
    issues.push(
      t(
        `正向证据：统计 ${c.positive_evidence} 条，证据表复算 ${positive} 条`,
        `Positive evidence: coverage says ${c.positive_evidence}, recomputed ${positive}`,
      ),
    );
  }
  if (filtered !== c.filtered_negative_or_background) {
    issues.push(
      t(
        `过滤：统计 ${c.filtered_negative_or_background} 条，证据表复算 ${filtered} 条`,
        `Filtered: coverage says ${c.filtered_negative_or_background}, recomputed ${filtered}`,
      ),
    );
  }
  if (unknown !== c.unknown_due_to_missing_fulltext) {
    issues.push(
      t(
        `缺全文：统计 ${c.unknown_due_to_missing_fulltext} 条，证据表复算 ${unknown} 条`,
        `Missing full text: coverage says ${c.unknown_due_to_missing_fulltext}, recomputed ${unknown}`,
      ),
    );
  }
  if (quoteFailed !== c.quote_verification_failed) {
    issues.push(
      t(
        `引文回查失败：统计 ${c.quote_verification_failed} 条，证据表复算 ${quoteFailed} 条`,
        `Failed quote checks: coverage says ${c.quote_verification_failed}, recomputed ${quoteFailed}`,
      ),
    );
  }
  if (typeof c.not_checked_due_to_budget === 'number') {
    const notChecked = evidence.filter((e) => e.verification_status === 'NOT_CHECKED').length;
    if (notChecked !== c.not_checked_due_to_budget) {
      issues.push(
        t(
          `超出预算未核查：统计 ${c.not_checked_due_to_budget} 条，证据表复算 ${notChecked} 条`,
          `Not checked due to budget: coverage says ${c.not_checked_due_to_budget}, recomputed ${notChecked}`,
        ),
      );
    }
  }
  return { issues };
}

/** 覆盖率：已核查语境 / 选中核查 */
export function groundedRate(c: Coverage): string {
  if (!c.candidates_selected) return '—';
  return `${Math.round((c.context_located / c.candidates_selected) * 100)}%`;
}

export function traceSteps(trace: RunBundle['trace']): string[] {
  const seen: string[] = [];
  for (const e of trace) if (!seen.includes(e.step)) seen.push(e.step);
  return seen;
}
