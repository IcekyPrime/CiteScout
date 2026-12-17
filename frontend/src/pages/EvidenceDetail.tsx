import { usePrefs } from '../app/prefs';
import { ContextViewer } from '../components/ContextViewer';
import {
  Banner,
  CitationTags,
  CopyId,
  EmptyState,
  EvidencePills,
  ExternalLink,
  KV,
  SectionTitle,
} from '../components/common';
import type { RunBundle, Stance } from '../data/contract';
import { STANCE_LABEL, actionLabel, stepLabel } from '../data/derive';
import { Link } from '../lib/hashRouter';

const STANCE_EN: Record<Stance, string> = {
  POSITIVE: 'Positive',
  NEUTRAL: 'Neutral',
  NEGATIVE: 'Negative',
  UNCLEAR: 'Unclear',
};

export default function EvidenceDetail({ bundle, evidenceId }: { bundle: RunBundle; evidenceId: string }) {
  const { t, lang } = usePrefs();
  const e = bundle.evidence.find((x) => x.evidence_id === evidenceId);

  if (!e) {
    return (
      <EmptyState
        title={t('未找到该证据', 'Evidence not found')}
        hint={t(
          `结果中没有 evidence_id = ${evidenceId} 的记录。`,
          `No record with evidence_id = ${evidenceId}.`,
        )}
        cta={
          <Link to={`/run/${bundle.runId}`} className="btn">
            {t('返回总览', 'Back to overview')}
          </Link>
        }
      />
    );
  }

  const honors = e.honor_checks ?? e.honor_records ?? [];
  const work = bundle.works.find((w) => w.paper_id === e.target_paper_id);
  const siblings = bundle.evidence.filter(
    (x) => x.target_paper_id === e.target_paper_id && x.evidence_id !== e.evidence_id,
  );
  const relatedTrace = bundle.trace.filter((item) => item.action && item.target_id && item.target_id === e.citing_paper_id);

  const verificationText =
    e.verification_status === 'VERIFIED_FULLTEXT'
      ? t('正文已核查', 'Full text verified')
      : e.verification_status === 'PARTIAL_ABSTRACT_ONLY'
        ? t('仅摘要', 'Abstract only')
        : e.verification_status === 'FULLTEXT_UNAVAILABLE'
          ? t('全文不可得', 'Full text unavailable')
          : t('未核查', 'Not checked');

  const stanceText = lang === 'en' ? STANCE_EN[e.stance] : (STANCE_LABEL[e.stance] ?? e.stance);

  return (
    <div className="view">
      <div className="breadcrumb">
        <Link to={`/run/${bundle.runId}`}>{t('总览', 'Overview')}</Link>
        <span>/</span>
        <Link to={`/run/${bundle.runId}/paper/${e.target_paper_id}`}>
          {e.target_title?.slice(0, 40) || e.target_paper_id.slice(0, 8)}
        </Link>
        <span>/</span>
        <b>{e.evidence_id}</b>
      </div>

      <div className="detail-grid">
        <section>
          <div className="card">
            <div className="ev-head">
              <span className="ev-id">{e.evidence_id}</span>
              <h2 className="detail-title">{e.citing_title}</h2>
            </div>
            <div className="ev-meta">
              {[e.citing_year ?? t('年份未记录', 'Year not recorded'), e.paper_version || t('版本未记录', 'Version not recorded')].join(' · ')}
            </div>
            <div className="author-row">
              {e.citing_authors.length ? (
                e.citing_authors.map((author) => (
                  <span className="author" key={author}>
                    {author}
                  </span>
                ))
              ) : (
                <span className="muted">{t('引用者未记录', 'Citing authors not recorded')}</span>
              )}
            </div>
            <div className="ev-tags">
              <CitationTags types={e.citation_types.length ? e.citation_types : [e.citation_type]} />
              <EvidencePills evidence={e} />
              <span className={`pill ${e.quote_verified ? 'pill-ok' : 'pill-warn'}`}>
                {e.quote_verified ? t('引文可回查', 'Quote re-checkable') : t('引文未回查', 'Quote not re-checked')}
              </span>
              <span className="chip">
                {t('立场', 'Stance')}：{stanceText}
              </span>
              <span className="chip">
                {t('置信度', 'Confidence')} {e.confidence.toFixed(2)}
              </span>
            </div>
          </div>

          <SectionTitle>{t('原文证据', 'Source evidence')}</SectionTitle>
          <ContextViewer evidence={e} />

          <section className="card">
            <div className="filter-title">{t('判断依据', 'Rationale')}</div>
            <p className="conclusion">{e.llm_reasoning || t('模型未给出判断依据。', 'The model gave no rationale.')}</p>
            {e.decision_note ? (
              <div className="override">
                {t('规则说明（来自后端）', 'Rule note (from backend)')}：{e.decision_note}
              </div>
            ) : null}
            {honors.length ? (
              <div className="scope-sources">
                <span className="scope-label">{t('引用者头衔核验', 'Citing author honor checks')}</span>
                {honors.map((h, i) => <div key={i}>
                  <strong>{h.name}</strong> · {h.title} · {h.status === 'verified' ? t('已核验', 'Verified') : h.status === 'candidate' ? t('候选', 'Candidate') : t('未核验', 'Unverified')}
                  {h.reason && <p className="small muted">{h.reason}</p>}
                  {/^https?:\/\//i.test(h.source_url) && <ExternalLink href={h.source_url}>{t('头衔来源', 'Honor source')}</ExternalLink>}{' '}
                  {/^https?:\/\//i.test(h.identity_url ?? '') && <ExternalLink href={h.identity_url}>{t('身份来源', 'Identity source')}</ExternalLink>}
                </div>)}
              </div>
            ) : e.author_honor_evidence?.length ? (
              <div className="scope-sources">
                <span className="scope-label">{t('引用者头衔证据', 'Citing author affiliation evidence')}</span>
                {e.author_honor_evidence.map((honor) => (
                  <span className="chip" key={honor}>
                    {honor}
                  </span>
                ))}
              </div>
            ) : (
              <p className="muted small">
                {t(
                  '本次证据未记录引用者头衔核验结果。',
                  'No affiliation verification was recorded for this evidence.',
                )}
              </p>
            )}
          </section>
        </section>

        <aside>
          <section className="card">
            <h3>{t('可回查信息', 'Re-checkable details')}</h3>
            <dl className="kv-list">
              <KV label={t('位置', 'Position')}>{e.context_position || t('未定位', 'Not located')}</KV>
              <KV label={t('所读版本', 'Version read')}>{e.paper_version || t('未记录', 'Not recorded')}</KV>
              <KV label={t('引文回查', 'Quote check')}>
                {e.quote_verified ? t('通过（逐字可回查）', 'Passed (verbatim match)') : t('未通过', 'Failed')}
              </KV>
              <KV label={t('核查状态', 'Verification')}>{verificationText}</KV>
              <KV label={t('原文链接', 'Source link')}>
                <ExternalLink href={e.source_url} />
              </KV>
              <KV label={t('被引论文 ID', 'Citing paper ID')}>
                <CopyId value={e.citing_paper_id} />
              </KV>
            </dl>
          </section>

          {work ? (
            <section className="card">
              <h3>{t('所属代表作', 'Belongs to work')}</h3>
              <Link to={`/run/${bundle.runId}/paper/${work.paper_id}`} className="link-strong">
                {work.title}
              </Link>
              <p className="muted small">
                {work.venue} · {work.year ?? t('年份未知', 'Year unknown')}
              </p>
            </section>
          ) : null}

          <section className="card">
            <h3>{t('关联过程事件', 'Related trace events')}</h3>
            {relatedTrace.length === 0 ? (
              <p className="muted small">
                {t('trace 中没有以该论文为对象的决策事件。', 'No trace event targets this paper.')}
              </p>
            ) : (
              <ul className="link-list">
                {relatedTrace.map((item, i) => (
                  <li key={`${item.ts}-${i}`} title={`${item.step} · ${item.action}`}>
                    {actionLabel(item.action, t)} · {item.trigger || item.result || stepLabel(item.step, t)}
                  </li>
                ))}
              </ul>
            )}
          </section>

          <section className="card">
            <h3>{t('同篇其他证据', 'Other evidence for this work')}</h3>
            {siblings.length === 0 ? (
              <p className="muted small">{t('该代表作暂无其他证据。', 'No other evidence for this work.')}</p>
            ) : (
              <ul className="link-list">
                {siblings.map((sibling) => (
                  <li key={sibling.evidence_id}>
                    <Link to={`/run/${bundle.runId}/evidence/${sibling.evidence_id}`}>
                      {sibling.evidence_id} · {sibling.citing_title}
                    </Link>
                  </li>
                ))}
              </ul>
            )}
          </section>

          {e.citation_type === 'UNKNOWN' || e.verification_status !== 'VERIFIED_FULLTEXT' ? (
            <Banner tone="warn">
              {t(
                '该证据未完成正文核查，按“用途未知”展示，不计入正向影响力；这不等于该文献没有引用目标论文。',
                'Full text was not verified, so this evidence is shown as unknown and excluded from positive impact. This does not mean the paper never cites the work.',
              )}
            </Banner>
          ) : null}
        </aside>
      </div>
    </div>
  );
}
