import { usePrefs } from '../app/prefs';
import type { EvidenceRecord } from '../data/contract';
import { evidenceGroup } from '../data/derive';
import { truncate } from '../lib/format';
import { Link } from '../lib/hashRouter';
import { CitationTags, EvidencePills } from './common';

export function EvidenceCard({ evidence, runId }: { evidence: EvidenceRecord; runId: string }) {
  const { t, lang } = usePrefs();
  const e = evidence;
  const group = evidenceGroup(e);
  const authorSep = lang === 'en' ? ', ' : '、';

  return (
    <article className={`ev-card group-${group}`}>
      <header className="ev-head">
        <Link
          to={`/run/${runId}/evidence/${e.evidence_id}`}
          className="ev-id"
          title={t('查看原文片段与位置', 'Open the source snippet and position')}
        >
          {e.evidence_id}
        </Link>
        <Link to={`/run/${runId}/evidence/${e.evidence_id}`} className="ev-title">
          {e.citing_title}
        </Link>
        <span className="ev-meta">
          {[e.citing_year ?? t('年份未记录', 'Year not recorded'), e.paper_version || t('版本未记录', 'Version not recorded')].join(' · ')}
        </span>
      </header>

      <div className="ev-tags">
        <CitationTags types={e.citation_types.length ? e.citation_types : [e.citation_type]} />
        <EvidencePills evidence={e} />
        <span className={`pill ${e.quote_verified ? 'pill-ok' : 'pill-warn'}`}>
          {e.quote_verified ? t('引文可回查', 'Quote re-checkable') : t('引文未回查', 'Quote not re-checked')}
        </span>
        <span className="muted small">
          {t('置信度', 'Confidence')} {e.confidence.toFixed(2)}
        </span>
        {e.author_honor_evidence.map((honor) => (
          <span className="notable-badge" key={honor} title={honor}>
            ★ {truncate(honor, 24)}
          </span>
        ))}
      </div>

      {e.citation_context ? (
        <blockquote className="quote sm clamp4">{e.citation_context}</blockquote>
      ) : (
        <div className="quote-missing">{t('未取得引用上下文', 'No citation context available')}</div>
      )}

      {e.decision_note ? (
        <div className="override">
          {t('规则说明：', 'Rule note: ')}
          {e.decision_note}
        </div>
      ) : null}

      <p className="ev-note">{e.llm_reasoning || t('模型未给出判断依据。', 'The model gave no rationale.')}</p>

      <footer className="ev-foot">
        <span>
          {t('位置：', 'Position: ')}
          {e.context_position || t('未定位', 'Not located')}
        </span>
        <span>
          {t('所读版本：', 'Version read: ')}
          {e.paper_version || t('未记录', 'Not recorded')}
        </span>
        <span>
          {t('引用者：', 'Citing authors: ')}
          {e.citing_authors.slice(0, 3).join(authorSep) || t('未记录', 'Not recorded')}
          {e.citing_authors.length > 3 ? t(' 等', ' et al.') : ''}
        </span>
      </footer>
    </article>
  );
}
