import { lazy, Suspense, useMemo, useState } from 'react';
import { usePrefs } from '../app/prefs';
import type { GraphFilters, GraphSelection } from '../components/GraphCanvas';
import { CitationTags, EmptyState, ExternalLink, KV, SectionTitle } from '../components/common';
import type { CitationType, RunBundle } from '../data/contract';
import {
  CITATION_EN,
  CITATION_META,
  CITATION_ORDER,
  isCounted,
  verifiedHonors,
  VERIFICATION_EN,
  VERIFICATION_META,
  citationColor,
} from '../data/derive';
import { Link, updateQuery, useRoute } from '../lib/hashRouter';
import { truncate } from '../lib/format';
import { citationTypesParam, parseCitationTypes, parseNumber } from '../lib/query';

// 图表库体积较大，进入图谱页时才加载
const GraphCanvas = lazy(async () => {
  const module = await import('../components/GraphCanvas');
  return { default: module.GraphCanvas };
});

function SelectionDetail({ bundle, selected }: { bundle: RunBundle; selected: GraphSelection }) {
  const { t, lang } = usePrefs();

  if (!selected) {
    return (
      <p className="muted small">
        {t('单击图中节点查看详情；双击被引文献打开证据页。', 'Click a node for details; double-click a citing paper to open its evidence page.')}
      </p>
    );
  }

  if (selected.kind === 'scholar') {
    return (
      <dl className="kv-list">
        <KV label={t('姓名', 'Name')}>{bundle.scholar.name}</KV>
        <KV label={t('英文名', 'English name')}>{bundle.scholar.english_name || t('未记录', 'Not recorded')}</KV>
        <KV label={t('机构', 'Institution')}>{bundle.scholar.institution || t('未记录', 'Not recorded')}</KV>
        <KV label={t('代表作', 'Works')}>
          {bundle.works.length} {t('篇', 'papers')}
        </KV>
      </dl>
    );
  }

  if (selected.kind === 'work') {
    const w = bundle.works.find((x) => x.paper_id === selected.id);
    if (!w) return <p className="muted small">{t('该代表作不在结果中。', 'This work is not in the run.')}</p>;
    return (
      <div>
        <div className="sel-title">{w.title}</div>
        <div className="muted small">
          {w.venue} · {w.year ?? t('年份未知', 'Year unknown')} · {t('被引', 'Cited by')}{' '}
          {w.citation_count ?? t('未获取', 'n/a')}
        </div>
        <Link className="link-strong" to={`/run/${bundle.runId}/paper/${w.paper_id}`}>
          {t('打开代表作详情 →', 'Open work detail →')}
        </Link>
      </div>
    );
  }

  if (selected.kind === 'honor') {
    const entry = bundle.evidence.flatMap(verifiedHonors).find((x) => x.id === selected.id);
    if (!entry) return null;
    const { record, evidence } = entry;
    return <div><div className="sel-title">{record.name} · {record.title}</div>
      <dl className="kv-list"><KV label={t('头衔来源', 'Honor source')}><ExternalLink href={record.source_url} /></KV>
        {/^https?:\/\//i.test(record.identity_url ?? '') && <KV label={t('身份来源', 'Identity source')}><ExternalLink href={record.identity_url} /></KV>}
      </dl>
      <Link className="link-strong" to={`/run/${bundle.runId}/evidence/${evidence.evidence_id}`}>{evidence.citing_title}</Link>
    </div>;
  }

  const e = bundle.evidence.find((x) => x.evidence_id === selected.id);
  if (!e) return <p className="muted small">{t('该证据不在结果中。', 'This evidence is not in the run.')}</p>;
  const verification = lang === 'en' ? VERIFICATION_EN[e.verification_status] : VERIFICATION_META[e.verification_status]?.label;
  return (
    <div>
      <div className="sel-title">{e.citing_title}</div>
      <div className="ev-tags">
        <CitationTags types={e.citation_types.length ? e.citation_types : [e.citation_type]} />
      </div>
      <p className="muted small">
        {e.citing_year ?? t('年份未知', 'Year unknown')} · {verification ?? e.verification_status}
        {e.context_position ? ` · ${e.context_position}` : ''}
      </p>
      <Link className="link-strong" to={`/run/${bundle.runId}/evidence/${e.evidence_id}`}>
        {t('打开证据页并回查原文 →', 'Open evidence and re-check the source →')}
      </Link>
    </div>
  );
}

export default function GraphView({ bundle }: { bundle: RunBundle }) {
  const { t, lang, theme } = usePrefs();
  const { query } = useRoute();
  const [selected, setSelected] = useState<GraphSelection>(null);

  // 筛选状态保存在 URL 查询串中，刷新与分享都能还原
  const types = useMemo(() => parseCitationTypes(query.get('types')), [query]);
  const onlyPositive = query.get('positive') === '1';
  const yearFrom = parseNumber(query.get('from'));
  const yearTo = parseNumber(query.get('to'));

  const filters: GraphFilters = useMemo(
    () => ({ types, onlyPositive, yearFrom, yearTo }),
    [types, onlyPositive, yearFrom, yearTo],
  );

  const visible = bundle.evidence.filter(
    (e) =>
      types.has(e.citation_type) &&
      (!onlyPositive || isCounted(e)) &&
      (yearFrom == null || (e.citing_year != null && e.citing_year >= yearFrom)) &&
      (yearTo == null || (e.citing_year != null && e.citing_year <= yearTo)),
  );

  const toggleType = (type: CitationType) => {
    const next = new Set(types);
    if (next.has(type)) next.delete(type);
    else next.add(type);
    updateQuery({ types: citationTypesParam(next) });
  };

  const honors = visible.flatMap(verifiedHonors);
  const visibleSelection = selected?.kind === 'honor' && !honors.some((h) => h.id === selected.id) ? null : selected;
  const selectedValue = visibleSelection ? `${visibleSelection.kind}:${visibleSelection.id}` : '';

  const pickNode = (value: string) => {
    if (!value) {
      setSelected(null);
      return;
    }
    const index = value.indexOf(':');
    const kind = value.slice(0, index) as NonNullable<GraphSelection>['kind'];
    setSelected({ kind, id: value.slice(index + 1) });
  };

  return (
    <div className="view">
      <SectionTitle
        extra={
          <span className="muted small">
            {t(
              `${bundle.works.length} 篇代表作 · 当前显示 ${visible.length} / ${bundle.evidence.length} 条引用`,
              `${bundle.works.length} works · showing ${visible.length} of ${bundle.evidence.length} citations`,
            )}
          </span>
        }
      >
        {t('引用者关系图谱', 'Citation graph')}
      </SectionTitle>

      {bundle.evidence.length === 0 ? (
        <EmptyState
          title={t('本次运行没有生成证据', 'This run produced no evidence')}
          hint={t(
            '可查看覆盖统计与过程记录，确认是否因全文不可得而未生成证据。',
            'Check the coverage funnel and trace to see whether full text was unavailable.',
          )}
        />
      ) : (
        <div className="graph-layout">
          <div className="card graph-card">
            <Suspense
              fallback={
                <div className="graph-canvas graph-loading" role="status">
                  <span className="sr-only">{t('正在加载关系图谱…', 'Loading citation graph…')}</span>
                  <div className="skel graph-skeleton" />
                </div>
              }
            >
              <GraphCanvas bundle={bundle} filters={filters} onSelect={setSelected} />
            </Suspense>
            <div className="graph-hint muted small">
              {t(
                '节点颜色表示引用性质主分类；虚线边表示该文献未完成正文核查；实心描边表示计入正向证据。',
                'Node color shows the primary citation type; dashed edges mean the full text was not verified; solid outlines mark positive evidence.',
              )}
            </div>
          </div>

          <aside className="graph-panel">
            <section className="card">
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
                  {t('仅显示正向类型', 'Positive types only')}
                </label>
              </div>

              <div className="filter-group">
                <div className="filter-title">{t('引用年份', 'Citing year')}</div>
                <div className="year-range">
                  <input
                    type="number"
                    aria-label={t('起始引用年份', 'Citing year from')}
                    placeholder={t('起', 'From')}
                    value={yearFrom ?? ''}
                    onChange={(e) => updateQuery({ from: e.target.value === '' ? null : e.target.value })}
                  />
                  <span>—</span>
                  <input
                    type="number"
                    aria-label={t('结束引用年份', 'Citing year to')}
                    placeholder={t('止', 'To')}
                    value={yearTo ?? ''}
                    onChange={(e) => updateQuery({ to: e.target.value === '' ? null : e.target.value })}
                  />
                </div>
              </div>
            </section>

            <section className="card">
              <h3>{t('节点详情', 'Node details')}</h3>
              <label className="field">
                <span>{t('定位节点', 'Jump to node')}</span>
                <select value={selectedValue} onChange={(e) => pickNode(e.target.value)}>
                  <option value="">{t('未选择', 'Not selected')}</option>
                  <option value="scholar:scholar">
                    {t('目标学者', 'Target scholar')} · {bundle.scholar.name}
                  </option>
                  <optgroup label={t('代表作', 'Representative works')}>
                    {bundle.works.map((w) => (
                      <option key={w.paper_id} value={`work:${w.paper_id}`}>
                        {truncate(w.title, 60)}
                      </option>
                    ))}
                  </optgroup>
                  <optgroup label={t('被引文献', 'Citing papers')}>
                    {visible.map((e) => (
                      <option key={e.evidence_id} value={`evidence:${e.evidence_id}`}>
                        {e.evidence_id} · {truncate(e.citing_title, 50)}
                      </option>
                    ))}
                  </optgroup>
                  {honors.length > 0 && <optgroup label={t('已核验引用者', 'Verified citing authors')}>
                    {honors.map(({ id, record, evidence }) => <option key={id} value={`honor:${id}`}>{record.name} · {record.title} · {evidence.evidence_id}</option>)}
                  </optgroup>}
                </select>
              </label>
              <SelectionDetail bundle={bundle} selected={visibleSelection} />
            </section>
          </aside>
        </div>
      )}
    </div>
  );
}
