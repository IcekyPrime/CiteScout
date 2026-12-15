import { useCallback, useEffect, useRef, useState } from 'react';
import { api } from '../data/api';
import type { RunBundle, RunStatusResponse, TraceEvent } from '../data/contract';
import { isEnglish } from '../lib/format';

export type RunPhase = 'loading' | 'running' | 'completed' | 'failed' | 'error';

export interface RunState {
  phase: RunPhase;
  bundle: RunBundle | null;
  status: RunStatusResponse | null;
  trace: TraceEvent[];
  error: { message: string; path?: string } | null;
  requestedAt: number;
}

const POLL_INTERVAL = 2500;

export function useRun(runId: string | undefined) {
  const [nonce, setNonce] = useState(0);
  const [state, setState] = useState<RunState>({
    phase: 'loading',
    bundle: null,
    status: null,
    trace: [],
    error: null,
    requestedAt: Date.now(),
  });
  const timer = useRef<number | null>(null);

  const loadStatic = useCallback(async (id: string): Promise<RunBundle> => api.loadBundle(id), []);

  useEffect(() => {
    let alive = true;
    if (timer.current) window.clearTimeout(timer.current);

    if (!runId) {
      setState({
        phase: 'error',
        bundle: null,
        status: null,
        trace: [],
        error: { message: isEnglish() ? 'Missing run_id' : '缺少 run_id' },
        requestedAt: Date.now(),
      });
      return;
    }

    setState({
      phase: 'loading',
      bundle: null,
      status: null,
      trace: [],
      error: null,
      requestedAt: Date.now(),
    });

    const tick = async () => {
      try {
        const status = await api.getRun(runId);
        if (!alive) return;

        if (status.status === 'completed') {
          const bundle = await loadStatic(runId);
          if (!alive) return;
          setState({ phase: 'completed', bundle, status, trace: bundle.trace, error: null, requestedAt: Date.now() });
          return;
        }

        if (status.status === 'failed') {
          setState({
            phase: 'failed',
            bundle: null,
            status,
            trace: [],
            error: {
              message:
                status.error ||
                (isEnglish() ? 'Run failed without a reason from the backend' : '运行失败，后端未给出原因'),
            },
            requestedAt: Date.now(),
          });
          return;
        }

        let trace: TraceEvent[] = [];
        try {
          trace = await api.getTrace(runId);
        } catch {
          // 运行刚开始时 trace.jsonl 可能尚未写入
        }
        if (!alive) return;
        setState({ phase: 'running', bundle: null, status, trace, error: null, requestedAt: Date.now() });
        timer.current = window.setTimeout(tick, POLL_INTERVAL);
      } catch {
        if (!alive) return;
        // 后端内存中没有该 run（如服务重启）：直接读取 outputs/ 静态结果
        try {
          const bundle = await loadStatic(runId);
          if (!alive) return;
          setState({ phase: 'completed', bundle, status: null, trace: bundle.trace, error: null, requestedAt: Date.now() });
        } catch (err) {
          if (!alive) return;
          const e = err as Error;
          setState({
            phase: 'error',
            bundle: null,
            status: null,
            trace: [],
            error: { message: e.message },
            requestedAt: Date.now(),
          });
        }
      }
    };

    void tick();
    return () => {
      alive = false;
      if (timer.current) window.clearTimeout(timer.current);
    };
  }, [runId, nonce, loadStatic]);

  const reload = useCallback(() => setNonce((n) => n + 1), []);

  return { ...state, reload };
}
