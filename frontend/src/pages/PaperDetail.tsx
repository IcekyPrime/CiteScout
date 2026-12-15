import { useMemo } from 'react';
import { usePrefs } from '../app/prefs';
import { EvidenceCard } from '../components/EvidenceCard';
import { Banner, EmptyState, ExternalLink, KV, SectionTitle } from '../components/common';
import type { CitationType, RunBundle } from '../data/contract';
import {
  CITATION_EN,
  CITATION_META,
  CITATION_ORDER,
  POSITIVE_TYPES,
  citationColor,
  workStats,
} from '../data/derive';
import { Link, updateQuery, useRoute } from '../lib/hashRouter';
import { citationTypesParam, parseCitationTypes } from '../lib/query';

export default function PaperDetail({ bundle, paperId }: { bundle: RunBundle; paperId: string }) {
  const { t, lang, theme } = usePrefs();
  const { query } = useRoute();

  // 筛选状态写入 URL，刷新与分享后保持一致
  const types = useMemo(() => parseCitationTypes(query.get('types')), [query]);
  const onlyPositive = query.get('positive') === '1';

  const work = bundle.works.find((w) => w.paper_id === paperId);
  if (!work) {
    return (
      <EmptyState
        title={t('未找到该代表作', 'Work not found')}
        hint={t(`结果中没有 paper_id = ${paperId} 的记录。`, `No record with paper_id = ${paperId}.`)}
        cta={
          <Link to={`/run/${bundle.runId}`} className="btn">
            {t('返回总览', 'Back to overview')}
          </Link>
        }
      />
    );
  }

  const list = bundle.evidence.filter((e) => e.target_paper_id === paperId);
  const stats = workStats(bundle.evidence, paperId);
  const shown = list.filter(
    (e) => types.has(e.citation_type) && (!onlyPositive || e.citation_types.some((x) => POSITIVE_TYPES.includes(x))),
  );

  const toggleType = (type: CitationType) => {
    const next = new Set(types);
    if (next.has(type)) next.delete(type);
    else next.add(type);
    updateQuery({ types: citationTypesParam(next) });
  };

  const role = work.teacher_role;

  return (
    <div className="view">
      <div className="breadcrumb">
        <Link to={`/run/${bundle.runId}`}>{t('总览', 'Overview')}</Link>
        <span>/</span>
        <span>{t('代表作', 'Work')}</span>
        <span>/</span>
        <b>{work.paper_id.slice(0, 8)}</b>
      </div>

      <section className="card">
        <div className="paper-head">
          <span className="paper-venue">
            {work.venue || t('出处未记录', 'Venue not recorded')} · {work.year ?? t('年份未知', 'Year unknown')}
          </span>
          <span className="paper-cites">
            {t('被引', 'Cited by')} {work.citation_count ?? t('未获取', 'n/a')}
          </span>
        </div>
        <h2 className="detail-title">{work.title}</h2>
        <p className="muted">{work.authors.join(lang === 'en' ? ', ' : '、') || t('作者未记录', 'Authors not recorded')}</p>

        <div className="signal-row">
          {work.selection_reasons.map((r) => (
            <span className="chip" key={r}>
              {r}
            </span>
          ))}
        </div>

        <details className="rule" open>
          <summary>{t('摘要与署名核验', 'Abstract and authorship check')}</summary>
          <p>{work.abstract || t('未获取摘要。', 'No abstract available.')}</p>
          <dl className="kv-list">
            <KV label={t('署名位置', 'Author position')}>
              {role?.author_position
                ? t(
                    `第 ${role.author_position} / ${role.total_authors ?? '?'} 作者`,
                    `Author ${role.author_position} of ${role.total_authors ?? '?'}`,
                  )
                : t('未记录', 'Not recorded')}
            </KV>
            <KV label={t('第一作者', 'First author')}>
              {role?.is_first_author ? t('是', 'Yes') : t('否', 'No')}
            </KV>
            <KV label={t('通讯作者', 'Corresponding author')}>
              {role?.is_corresponding_author === true
                ? t('是', 'Yes')
                : role?.is_corresponding_author === false
                  ? t('否', 'No')
                  : t('未核验（元数据未标注）', 'Not verified (not in metadata)')}
            </KV>
            <KV label={t('核验说明', 'Verification note')}>{role?.author_role_evidence || t('未记录', 'Not recorded')}</KV>
            <KV label="DOI">
              <ExternalLink
                href={work.doi ? (work.doi.startsWith('10.') ? `https://doi.org/${work.doi}` : work.doi) : null}
              />
            </KV>
            <KV label="arXiv">
              {work.arxiv_id ? (
                <ExternalLink href={`https://arxiv.org/abs/${work.arxiv_id}`}>{work.arxiv_id}</ExternalLink>
              ) : (
                <span className="muted">{t('未提供', 'Not provided')}</span>
              )}
            </KV>
            <KV label={t('开放全文', 'Open full text')}>
              <ExternalLink href={work.open_access_pdf} />
            </KV>
            <KV label={t('论文 ID', 'Paper ID')}>
              <code>{work.paper_id}</code>
            </KV>
          </dl>
        </details>
      </section>

      <Banner tone="info">
        {t(
          `该代表作本次共处理 ${work.candidate_count} 条候选引用，其中 ${stats.total} 条进入证据表：正向 ${stats.positive} 条、过滤 ${stats.filtered} 条、未计入 ${stats.unknown} 条。`,
          `This work had ${work.candidate_count} candidate citations; ${stats.total} entered the evidence table: ${stats.positive} positive, ${stats.filtered} filtered, ${stats.unknown} not counted.`,
        )}
      </Banner>

      <div className="detail-grid">
        <section>
          <SectionTitle
            extra={
              <span className="muted small">
                {t(`显示 ${shown.length} / ${list.length} 条`, `Showing ${shown.length} of ${list.length}`)}
              </span>
            }
          >
            {t('引用证据', 'Citation evidence')}
          </SectionTitle>
          {shown.length === 0 ? (
            <EmptyState
              title={t('当前筛选条件下没有证据', 'No evidence under the current filters')}
              hint={t('可调整右侧筛选条件。', 'Adjust the filters on the right.')}
            />
          ) : (
            shown.map((e) => <EvidenceCard key={e.evidence_id} evidence={e} runId={bundle.runId} />)
          )}
        </section>

        <aside>
          <section className="card filter-panel">
            <h3>{t('筛选', 'Filters')}</h3>
            <div className="filter-group">
              <div className="filter-title">{t('引用性质（主分类）', 'Citation type (primary)')}</div>
              {CITATION_ORDER.map((type) => (
                <label className="check" key={type}>
                  <input type="checkbox" checked={types.has(type)} onChange={() => toggleType(type)} />
                  <i
                    className="dot"
                    style={{ background: citationColor(type, theme === 'dark') }}
                    aria-hidden="true"
                  />
                  {lang === 'en' ? CITATION_EN[type] : CITATION_META[type].label}
                </label>
              ))}
            </div>
            <div className="filter-group">
              <div className="filter-title">{t('核查状态', 'Verification')}</div>
              <label className="check">
                <input
                  type="checkbox"
                  checked={onlyPositive}
                  onChange={(e) => updateQuery({ positive: e.target.checked ? '1' : null })}
                />
                {t(`仅看正向类型（${stats.positive}）`, `Positive types only (${stats.positive})`)}
              </label>
            </div>
            <div className="filter-summary">
              {t(
                `正向 ${stats.positive} · 过滤 ${stats.filtered} · 未计入 ${stats.unknown}`,
                `Positive ${stats.positive} · Filtered ${stats.filtered} · Not counted ${stats.unknown}`,
              )}
            </div>
          </section>
        </aside>
      </div>
    </div>
  );
}
