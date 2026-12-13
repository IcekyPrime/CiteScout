import type { EvidenceRecord } from '../data/contract';
import { CITATION_META } from '../data/derive';

const HEADERS = [
  'evidence_id',
  'target_paper_id',
  'target_title',
  'citing_paper_id',
  'citing_title',
  'citing_authors',
  'citing_year',
  'citation_type',
  'citation_types',
  'stance',
  'verification_status',
  'quote_verified',
  'confidence',
  'context_position',
  'paper_version',
  'source_url',
  'decision_note',
  'llm_reasoning',
  'author_honor_evidence',
  'citation_context',
];

function cell(v: unknown): string {
  const s = v == null ? '' : String(v);
  return `"${s.replace(/"/g, '""')}"`;
}

export function citationTypeLabel(e: EvidenceRecord): string {
  return CITATION_META[e.citation_type]?.label ?? e.citation_type;
}

export function evidenceToCsvRow(e: EvidenceRecord): string {
  return [
    e.evidence_id,
    e.target_paper_id,
    e.target_title,
    e.citing_paper_id,
    e.citing_title,
    e.citing_authors.join('; '),
    e.citing_year,
    e.citation_type,
    e.citation_types.join('|'),
    e.stance,
    e.verification_status,
    e.quote_verified ? 'true' : 'false',
    e.confidence,
    e.context_position,
    e.paper_version,
    e.source_url,
    e.decision_note,
    e.llm_reasoning,
    e.author_honor_evidence.join('; '),
    e.citation_context,
  ]
    .map(cell)
    .join(',');
}

export function evidencesToCsv(evidence: EvidenceRecord[]): string {
  return [HEADERS.map(cell).join(','), ...evidence.map(evidenceToCsvRow)].join('\r\n');
}

export function downloadCsv(filename: string, content: string) {
  const blob = new Blob([`\uFEFF${content}`], { type: 'text/csv;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}
