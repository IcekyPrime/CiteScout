import { useEffect, useState } from 'react';
import { usePrefs } from '../app/prefs';
import type { RunStatusResponse, TraceEvent } from '../data/contract';
import { stepLabel } from '../data/derive';
import { ActivityStream, liveMetrics, type LiveMetrics } from './ActivityStream';
import { Banner } from './common';

export function RunningView({
  status,
  trace,
  requestedAt,
}: {
  status: RunStatusResponse | null;
  trace: TraceEvent[];
  requestedAt: number;
}) {
  const { t } = usePrefs();
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const timer = window.setInterval(() => setNow(Date.now()), 1000);
    return () => window.clearInterval(timer);
  }, []);

  const elapsed = Math.max(0, Math.floor((now - requestedAt) / 1000));
  const mm = String(Math.floor(elapsed / 60)).padStart(2, '0');
  const ss = String(elapsed % 60).padStart(2, '0');
  const m: LiveMetrics = liveMetrics(trace);

  return (
    <div className="view run-live">
      <section className="live-head card">
        <div className="live-head-main">
          <span className="live-badge">RUNNING</span>
          <h2 className="live-title">{m.scholar || t('正在核验目标学者', 'Resolving the target scholar')}</h2>
          <p className="muted small live-work">
            {m.work || t('尚未进入引用检索阶段', 'Citation tracking has not started yet')}
          </p>
        </div>
        <div className="live-clock">
          <span className="muted small">{t('已等待', 'Elapsed')}</span>
          <b>
            {mm}:{ss}
          </b>
          <span className="muted small">{t('每 2.5 秒刷新', 'Refresh every 2.5s')}</span>
        </div>
      </section>

      <div className="live-stats">
        <div className="live-stat">
          <span>{t('当前阶段', 'Stage')}</span>
          <b>{m.stage ? stepLabel(m.stage, t) : '—'}</b>
        </div>
        <div className="live-stat">
          <span>{t('当前工具', 'Tool')}</span>
          <b>{m.tool || '—'}</b>
        </div>
        <div className="live-stat">
          <span>{t('候选引用（原始→去重→选中）', 'Citations (raw → dedup → selected)')}</span>
          <b>{m.candidates || '—'}</b>
        </div>
        <div className="live-stat">
          <span>{t('自主决策次数', 'Decisions')}</span>
          <b>{m.decisions}</b>
        </div>
        <div className="live-stat">
          <span>{t('已写入事件', 'Events written')}</span>
          <b>
            {m.events} / {status?.summary?.works ?? 0} {t('篇代表作', 'works')}
          </b>
        </div>
      </div>

      <section className="card live-stream-card">
        <div className="card-head">
          <h2>{t('Agent 活动流', 'Agent activity stream')}</h2>
          <span className="muted small">{t('思考 → 调用工具 → 返回 → 决策', 'Think → call tool → observe → decide')}</span>
        </div>
        <ActivityStream events={trace} />
      </section>

      <Banner tone="info">
        {t(
          `仅展示已写入 trace.jsonl 的事件，每 2.5 秒追加；完成后自动切换到证据看板。`,
          'Only events already written to trace.jsonl are shown, appended every 2.5s; the page switches to the evidence board on completion.',
        )}
      </Banner>
    </div>
  );
}
