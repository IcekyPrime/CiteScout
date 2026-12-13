import { useEffect, useRef, useState, type ReactNode } from 'react';

export type RouteName =
  | 'home'
  | 'new'
  | 'runs'
  | 'overview'
  | 'paper'
  | 'evidence'
  | 'graph'
  | 'decisions'
  | 'settings'
  | 'notfound';

export interface Route {
  name: RouteName;
  params: { runId?: string; paperId?: string; evidenceId?: string };
  /** 查询串用于保存可分享的界面状态（筛选、分页、展开项） */
  query: URLSearchParams;
}

export function parseRoute(hash: string): Route {
  const raw = (hash || '#/').replace(/^#/, '');
  const queryIndex = raw.indexOf('?');
  const path = queryIndex >= 0 ? raw.slice(0, queryIndex) : raw;
  const query = new URLSearchParams(queryIndex >= 0 ? raw.slice(queryIndex + 1) : '');

  const parts = path.split('/').filter(Boolean).map(decodeURIComponent);
  if (parts.length === 0) return { name: 'home', params: {}, query };
  if (parts[0] === 'new') return { name: 'new', params: {}, query };
  if (parts[0] === 'runs') return { name: 'runs', params: {}, query };
  if (parts[0] === 'settings') return { name: 'settings', params: {}, query };
  if (parts[0] === 'run' && parts[1]) {
    const runId = parts[1];
    if (parts.length === 2) return { name: 'overview', params: { runId }, query };
    if (parts[2] === 'paper' && parts[3]) return { name: 'paper', params: { runId, paperId: parts[3] }, query };
    if (parts[2] === 'evidence' && parts[3]) {
      return { name: 'evidence', params: { runId, evidenceId: parts[3] }, query };
    }
    if (parts[2] === 'graph') return { name: 'graph', params: { runId }, query };
    if (parts[2] === 'decisions') return { name: 'decisions', params: { runId }, query };
  }
  return { name: 'notfound', params: {}, query };
}

function samePath(a: Route, b: Route): boolean {
  return (
    a.name === b.name &&
    a.params.runId === b.params.runId &&
    a.params.paperId === b.params.paperId &&
    a.params.evidenceId === b.params.evidenceId
  );
}

export function useRoute(): Route {
  const [route, setRoute] = useState<Route>(() => parseRoute(window.location.hash));
  const prevRef = useRef(route);

  useEffect(() => {
    const onChange = () => {
      const next = parseRoute(window.location.hash);
      const prev = prevRef.current;
      prevRef.current = next;
      // 仅筛选条件变化时保留滚动位置，切换页面才回到顶部
      if (!samePath(prev, next)) window.scrollTo({ top: 0 });
      setRoute(next);
    };
    window.addEventListener('hashchange', onChange);
    return () => window.removeEventListener('hashchange', onChange);
  }, []);

  return route;
}

export function navigate(path: string) {
  window.location.hash = path;
}

/** 更新当前路由的查询串；传入 null 或空串表示删除该参数 */
export function updateQuery(patch: Record<string, string | null>) {
  const raw = (window.location.hash || '#/').replace(/^#/, '');
  const queryIndex = raw.indexOf('?');
  const path = queryIndex >= 0 ? raw.slice(0, queryIndex) : raw;
  const next = new URLSearchParams(queryIndex >= 0 ? raw.slice(queryIndex + 1) : '');

  for (const [key, value] of Object.entries(patch)) {
    if (value == null || value === '') next.delete(key);
    else next.set(key, value);
  }

  const search = next.toString();
  const base = path || '/';
  window.location.hash = search ? `${base}?${search}` : base;
}

export function Link({
  to,
  children,
  className,
  title,
  onClick,
}: {
  to: string;
  children: ReactNode;
  className?: string;
  title?: string;
  onClick?: () => void;
}) {
  return (
    <a href={`#${to}`} className={className} title={title} onClick={onClick}>
      {children}
    </a>
  );
}
