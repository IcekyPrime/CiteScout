import { useEffect, useRef } from 'react';
import { usePrefs } from '../app/prefs';
import type { TraceEvent } from '../data/contract';

/** 与后端 trace.jsonl 中的 step 对齐的展示名 */
const STEP_LABEL: Record<string, [string, string]> = {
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

/** 后端约定的自主动作（计划文档 A5：EXPAND_CONTEXT / SEARCH_ALTERNATIVE_VERSION / VERIFY_AUTHOR / RECLASSIFY / STOP） */
const DECISION_ACTIONS = new Set([
  'EXPAND_CONTEXT',
  'SEARCH_ALTERNATIVE_VERSION',
  'VERIFY_AUTHOR',
  'RECLASSIFY',
  'STOP',
  'STOP_FOR_THIS_PAPER',
]);

type Kind = 'system' | 'step' | 'action' | 'decision';

function kindOf(ev: TraceEvent): Kind {
  if (ev.step === 'START') return 'system';
  if (DECISION_ACTIONS.has(ev.action)) return 'decision';
  if (ev.action) return 'action';
  return 'step';
}

export interface LiveMetrics {
  scholar: string;
  work: string;
  candidates: string;
  stage: string;
  tool: string;
  decisions: number;
  events: number;
}

/** 只从已写入的 trace 事件推导，不预测、不补全 */
export function liveMetrics(trace: TraceEvent[]): LiveMetrics {
  let scholar = '';
  let work = '';
  let candidates = '';
  let tool = '';
  let decisions = 0;
  let stage = '';

  for (const ev of trace) {
    if (ev.step) stage = ev.step;
    if (ev.tool) tool = ev.tool;
    if (DECISION_ACTIONS.has(ev.action)) decisions += 1;

    if (ev.step === 'RESOLVE_SCHOLAR' && ev.trigger?.startsWith('输入学者：')) {
      scholar = ev.trigger.replace('输入学者：', '').trim();
    }
    if (ev.step === 'TRACK_CITATIONS') {
      if (ev.trigger?.startsWith('目标论文：')) {
        work = ev.trigger.replace('目标论文：', '').trim();
      }
      const m = /原始\s*(\d+)\s*条.*?去重后\s*(\d+)\s*条.*?选中\s*(\d+)\s*条/.exec(ev.result || '');
      if (m) candidates = `${m[1]} → ${m[2]} → ${m[3]}`;
    }
  }

  return { scholar, work, candidates, stage, tool, decisions, events: trace.length };
}

export function ActivityStream({ events }: { events: TraceEvent[] }) {
  const { t } = usePrefs();
  const boxRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const box = boxRef.current;
    if (box) box.scrollTop = box.scrollHeight;
  }, [events.length]);

  if (events.length === 0) {
    return (
      <div className="act-empty">
        {t('等待后端写入第一条事件…', 'Waiting for the first event from the backend…')}
      </div>
    );
  }

  return (
    <div className="activity" ref={boxRef} role="log" aria-live="polite" aria-relevant="additions" aria-label={t('Agent 活动流', 'Agent activity stream')}>
      {events.map((ev, i) => {
        const kind = kindOf(ev);
        const step = STEP_LABEL[ev.step] ?? [ev.step, ev.step];
        const tag =
          kind === 'system'
            ? t('会话', 'Session')
            : kind === 'decision'
              ? t('自主决策', 'Decision')
              : kind === 'action'
                ? t('调用工具', 'Tool call')
                : t('过程', 'Step');

        return (
          <div className={`act act-${kind}`} key={`${ev.ts}-${i}`}>
            <div className="act-tag">{tag}</div>
            <div className="act-bubble">
              <div className="act-head">
                <span className="act-step">{t(step[0], step[1])}</span>
                {ev.tool ? <code className="act-tool">{ev.tool}</code> : null}
                {ev.action ? <span className="act-action">{ev.action}</span> : null}
              </div>
              {ev.trigger ? <div className="act-line">{ev.trigger}</div> : null}
              {ev.result ? <div className="act-result">{ev.result}</div> : null}
              {ev.rationale ? <div className="act-reason">{ev.rationale}</div> : null}
              {ev.state_before || ev.state_after ? (
                <div className="act-state">
                  {ev.state_before || '—'} → {ev.state_after || '—'}
                </div>
              ) : null}
            </div>
          </div>
        );
      })}
    </div>
  );
}
