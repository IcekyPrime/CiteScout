import { usePrefs } from '../app/prefs';
import type { Coverage } from '../data/contract';
import { isSupportedSource, sourceLabel } from '../data/derive';
import { formatDate } from '../lib/format';

export function CoverageFunnel({ coverage }: { coverage: Coverage }) {
  const { t } = usePrefs();
  const sources = Object.entries(coverage.source_status ?? {}).filter(([id]) => isSupportedSource(id));
  const stages = [
    { label: t('代表作入选', 'Works selected'), value: coverage.works_selected },
    { label: t('候选引用检索', 'Candidates found'), value: coverage.candidates_found },
    { label: t('去重后候选', 'Deduplicated'), value: coverage.candidates_deduped },
    { label: t('选中核查', 'Selected for check'), value: coverage.candidates_selected },
    { label: t('取得全文', 'Full text obtained'), value: coverage.fulltext_obtained },
    { label: t('定位引用语境', 'Context located'), value: coverage.context_located },
    { label: t('完成分类', 'Classified'), value: coverage.classified },
    { label: t('计入正向证据', 'Positive evidence'), value: coverage.positive_evidence },
  ];
  const max = Math.max(...stages.map((s) => s.value ?? 0), 1);

  return (
    <section className="card">
      <div className="card-head">
        <h2>{t('核查覆盖', 'Coverage funnel')}</h2>
      </div>
      <div className="funnel">
        {stages.map((s, i) => (
          <div className="funnel-stage" key={s.label}>
            <div className="funnel-meta">
              <span>{s.label}</span>
              <b>{s.value == null ? t('未统计', 'n/a') : s.value}</b>
            </div>
            <div className="funnel-track">
              <div
                className={`funnel-bar stage-${Math.min(i, 3)}`}
                style={{ width: s.value == null ? '4%' : `${Math.max(4, (s.value / max) * 100)}%` }}
              />
            </div>
          </div>
        ))}
      </div>
      <div className="funnel-extra muted small">
        {t('全文尝试', 'Full-text attempts')} {coverage.fulltext_attempted} ·{' '}
        {t('解析成功', 'parsed')} {coverage.fulltext_parsed} ·{' '}
        {t('引文回查失败', 'quote check failed')} {coverage.quote_verification_failed} ·{' '}
        {t('缺全文', 'no full text')} {coverage.unknown_due_to_missing_fulltext} ·{' '}
        {t('过滤', 'filtered')} {coverage.filtered_negative_or_background}
      </div>
      {sources.length > 0 ? (
        <div className="source-status">
          <div className="scope-sources">
            <span className="scope-label">{t('数据源可用性', 'Source availability')}</span>
            {sources.map(([id, status]) => (
              <span key={id} className={`pill ${status.available ? 'pill-ok' : 'pill-warn'}`}>
                {sourceLabel(id)} · {status.available ? t('可用', 'available') : t('不可用', 'unavailable')}
              </span>
            ))}
          </div>
          {sources.map(([id, status]) => {
            const meta = [
              status.available ? '' : status.reason,
              status.checked_at
                ? `${t('探测时间', 'checked at')} ${formatDate(status.checked_at)}`
                : '',
            ]
              .filter(Boolean)
              .join(' · ');
            return meta ? (
              <p className="muted small" key={`${id}-meta`} title={status.detail || undefined}>
                {sourceLabel(id)}：{meta}
              </p>
            ) : null;
          })}
        </div>
      ) : null}
    </section>
  );
}
