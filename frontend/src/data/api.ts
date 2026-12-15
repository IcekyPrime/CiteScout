import type {
  ApiConfig,
  ApiConfigInput,
  ApiTestResult,
  Coverage,
  EvidenceRecord,
  RepresentativeWork,
  ResearchRequest,
  RunBundle,
  RunListItem,
  RunStatusResponse,
  ScholarInfo,
  TraceEvent,
} from './contract';
import { isEnglish } from '../lib/format';

const RAW_BASE = (import.meta.env as Record<string, string | undefined>).VITE_API_BASE;

/** 由后端 /app/ 托管时同源调用；独立开发时回落到本地后端 */
function defaultBase(): string {
  if (typeof window !== 'undefined' && window.location.pathname.startsWith('/app')) {
    return window.location.origin;
  }
  return 'http://127.0.0.1:8000';
}

export const API_BASE = (RAW_BASE && RAW_BASE.trim() ? RAW_BASE : defaultBase()).replace(/\/+$/, '');

export class ApiError extends Error {
  path: string;
  status: number | null;
  constructor(message: string, path: string, status: number | null = null) {
    super(message);
    this.name = 'ApiError';
    this.path = path;
    this.status = status;
  }
}

/** 错误信息跟随界面语言（网络层拿不到 t，读 localStorage 偏好） */
async function request(path: string, init?: RequestInit): Promise<Response> {
  let res: Response;
  try {
    res = await fetch(path, { cache: 'no-store', ...init });
  } catch (err) {
    throw new ApiError(
      isEnglish() ? `Backend unreachable: ${(err as Error).message}` : `无法连接后端：${(err as Error).message}`,
      path,
    );
  }
  if (!res.ok) {
    const detail = await res.text().catch(() => '');
    const msg = detail ? `HTTP ${res.status}: ${detail.slice(0, 160)}` : `HTTP ${res.status}`;
    throw new ApiError(msg, path, res.status);
  }
  return res;
}

async function getJson<T>(path: string): Promise<T> {
  const res = await request(path);
  try {
    return (await res.json()) as T;
  } catch (err) {
    throw new ApiError(
      isEnglish() ? `Response is not valid JSON: ${(err as Error).message}` : `响应不是合法 JSON：${(err as Error).message}`,
      path,
      res.status,
    );
  }
}

async function postJson<T>(path: string, body: unknown): Promise<T> {
  const res = await request(path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify(body),
  });
  try {
    return (await res.json()) as T;
  } catch (err) {
    throw new ApiError(
      isEnglish() ? `Response is not valid JSON: ${(err as Error).message}` : `响应不是合法 JSON：${(err as Error).message}`,
      path,
      res.status,
    );
  }
}

export function outputsBase(runId: string): string {
  return `${API_BASE}/outputs/${encodeURIComponent(runId)}`;
}

function parseJsonl(text: string): TraceEvent[] {
  const events: TraceEvent[] = [];
  for (const line of text.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed) continue;
    try {
      events.push(JSON.parse(trimmed) as TraceEvent);
    } catch {
      // 跳过写入过程中的半行
    }
  }
  return events;
}

export const api = {
  base: API_BASE,

  listRuns(): Promise<RunListItem[]> {
    return getJson<RunListItem[]>(`${API_BASE}/api/research`);
  },

  startRun(payload: ResearchRequest): Promise<{ run_id: string; status: string }> {
    return postJson(`${API_BASE}/api/research/run`, payload);
  },

  getRun(runId: string): Promise<RunStatusResponse> {
    return getJson<RunStatusResponse>(`${API_BASE}/api/research/${encodeURIComponent(runId)}`);
  },

  getConfig(): Promise<ApiConfig> {
    return getJson<ApiConfig>(`${API_BASE}/api/config`);
  },

  saveConfig(payload: ApiConfigInput): Promise<{ ok: boolean }> {
    return postJson(`${API_BASE}/api/config`, payload);
  },

  testConfig(payload: ApiConfigInput): Promise<ApiTestResult> {
    return postJson(`${API_BASE}/api/config/test`, payload);
  },

  /** 运行中的过程记录（后端按事件追加写入 trace.jsonl） */
  async getTrace(runId: string): Promise<TraceEvent[]> {
    const res = await request(`${outputsBase(runId)}/trace.jsonl`);
    return parseJsonl(await res.text());
  },

  /** 从 outputs/ 静态文件拼装一次运行的完整数据；服务重启后依然可读 */
  async loadBundle(runId: string): Promise<RunBundle> {
    const base = outputsBase(runId);
    const [scholar, works, evidence, coverage, input, traceText] = await Promise.all([
      getJson<ScholarInfo>(`${base}/scholar.json`),
      getJson<RepresentativeWork[]>(`${base}/representative_works.json`),
      getJson<EvidenceRecord[]>(`${base}/evidence.json`),
      getJson<Coverage>(`${base}/coverage.json`),
      getJson<ResearchRequest>(`${base}/input.json`).catch(() => null),
      request(`${base}/trace.jsonl`)
        .then((r) => r.text())
        .catch(() => ''),
    ]);

    return {
      runId,
      scholar,
      works,
      evidence,
      coverage,
      input,
      trace: parseJsonl(traceText),
      reportUrl: `${base}/report.html`,
      loadedAt: new Date().toISOString(),
    };
  },
};
