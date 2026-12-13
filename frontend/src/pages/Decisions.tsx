import { useMemo } from 'react';
import { usePrefs } from '../app/prefs';
import { EmptyState, SectionTitle } from '../components/common';
import { TraceTimeline } from '../components/TraceTimeline';
import type { RunBundle } from '../data/contract';
import { actionLabel, stepLabel } from '../data/derive';
import { updateQuery, useRoute } from '../lib/hashRouter';

export default function Decisions({ bundle }: { bundle: RunBundle }) {
  const { t } = usePrefs();
  const { query } = useRoute();

  // 筛选状态保存在 URL 中
  const step = query.get('step') ?? 'all';
  const onlyStateChange = query.get('changed') === '1';

  const actionable = useMemo(() => bundle.trace.filter((item) => item.action), [bundle.trace]);
  const steps = useMemo(() => [...new Set(actionable.map((item) => item.step))], [actionable]);

  const actionCounts = useMemo(() => {
    const map = new Map<string, number>();
    actionable.forEach((item) => map.set(item.action, (map.get(item.action) ?? 0) + 1));
    return [...map.entries()].sort((a, b) => b[1] - a[1]);
  }, [actionable]);

  const shown = actionable.filter((item) => {
    if (step !== 'all' && item.step !== step) return false;
    if (onlyStateChange && !(item.state_before && item.state_after && item.state_before !== item.state_after)) return false;
    return true;
  });

  return (
    <div className="view">
      <SectionTitle
        extra={
          <span className="muted small">
            {t(
              `trace 共 ${bundle.trace.length} 条事件 · 其中 ${actionable.length} 条携带自主动作`,
              `${bundle.trace.length} trace events · ${actionable.length} with an agent action`,
            )}
          </span>
        }
      >
        {t('自主决策与过程记录', 'Agent decisions and trace')}
      </SectionTitle>

      <p className="muted small decision-summary">
        {t(
          '仅展示 trace.jsonl 中 action 非空的事件；未完成核查的文献一律标记未知。',
          'Only events with a non-empty action are shown; unchecked papers are marked unknown.',
        )}
      </p>

      <div className="card">
        <div className="filter-row">
          <label className="check inline">
            {t('步骤', 'Step')}
            <select value={step} onChange={(e) => updateQuery({ step: e.target.value === 'all' ? null : e.target.value })}>
              <option value="all">
                {t('全部', 'All')}（{actionable.length}）
              </option>
              {steps.map((s) => (
                <option value={s} key={s} title={s}>
                  {stepLabel(s, t)}
                </option>
              ))}
            </select>
          </label>
          <label className="check inline">
            <input
              type="checkbox"
              checked={onlyStateChange}
              onChange={(e) => updateQuery({ changed: e.target.checked ? '1' : null })}
            />
            {t('仅看产生状态变化的事件', 'Only events that change state')}
          </label>
          <span className="muted small">
            {t(`当前显示 ${shown.length} 条`, `Showing ${shown.length}`)}
          </span>
        </div>

        <div className="action-chips">
          {actionCounts.map(([action, count]) => (
            <span className="chip" key={action} title={action}>
              {actionLabel(action, t)} × {count}
            </span>
          ))}
        </div>

        {bundle.trace.length === 0 ? (
          <EmptyState
            title={t('没有过程记录', 'No trace yet')}
            hint={t('trace.jsonl 为空，可能运行尚未开始写入。', 'trace.jsonl is empty; the run may not have started writing.')}
          />
        ) : (
          <TraceTimeline events={shown} />
        )}
      </div>
    </div>
  );
}
