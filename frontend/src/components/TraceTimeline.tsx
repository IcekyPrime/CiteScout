import type { ReactNode } from 'react';
import { usePrefs } from '../app/prefs';
import type { TraceEvent } from '../data/contract';
import { actionLabel, stepLabel } from '../data/derive';
import { formatDate } from '../lib/format';
import { EmptyState } from './common';

function Row({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="decision-row">
      <span className="row-label">{label}</span>
      <span>{children}</span>
    </div>
  );
}

export function TraceTimeline({ events }: { events: TraceEvent[] }) {
  const { t } = usePrefs();

  if (events.length === 0) {
    return (
      <EmptyState
        title={t('没有可展示的决策事件', 'No decision events to show')}
        hint={t(
          '后端 trace.jsonl 中 action 为空的事件（如 START）已按契约隐藏。',
          'Events without an action (such as START) are hidden per the contract.',
        )}
      />
    );
  }

  return (
    <ol className="timeline">
      {events.map((e, i) => {
        const changedState = e.state_before !== e.state_after && Boolean(e.state_before || e.state_after);
        const hasArgs = e.tool_args && Object.keys(e.tool_args).length > 0;
        return (
          <li className="timeline-item" key={`${e.ts}-${i}`}>
            <span className={`timeline-dot ${changedState ? 'changed' : ''}`} aria-hidden="true" />
            <div className="timeline-body">
              <div className="timeline-head">
                <span className="ev-id" title={e.action}>
                  {actionLabel(e.action, t)}
                </span>
                <span className="muted small" title={e.step}>
                  {stepLabel(e.step, t)}
                </span>
                <span className="muted small">{formatDate(e.ts)}</span>
                {e.tool ? <span className="chip">{e.tool}</span> : null}
              </div>

              {e.trigger ? <Row label={t('触发', 'Trigger')}>{e.trigger}</Row> : null}
              {e.result ? <Row label={t('结果', 'Result')}>{e.result}</Row> : null}
              {e.rationale ? <Row label={t('依据', 'Rationale')}>{e.rationale}</Row> : null}
              {changedState ? (
                <Row label={t('状态', 'State')}>
                  <span className="state-flow">
                    <code>{e.state_before || '—'}</code> → <code>{e.state_after || '—'}</code>
                  </span>
                </Row>
              ) : null}
              {e.target_id ? (
                <Row label={t('对象', 'Target')}>
                  <code>{e.target_id}</code>
                </Row>
              ) : null}

              {hasArgs ? (
                <details className="tool-args">
                  <summary>{t('工具参数', 'Tool arguments')}</summary>
                  <pre>{JSON.stringify(e.tool_args, null, 2)}</pre>
                </details>
              ) : null}
            </div>
          </li>
        );
      })}
    </ol>
  );
}
