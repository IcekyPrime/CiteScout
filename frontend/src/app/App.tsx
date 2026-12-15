import { useEffect, useRef, type ReactNode } from 'react';
import { usePrefs } from './prefs';
import { API_BASE } from '../data/api';
import type { RunBundle } from '../data/contract';
import { EmptyState } from '../components/common';
import { RunningView } from '../components/RunningView';
import { Sidebar } from '../components/Sidebar';
import { TopBar } from '../components/TopBar';
import { Link, navigate, useRoute, type Route } from '../lib/hashRouter';
import Decisions from '../pages/Decisions';
import EvidenceDetail from '../pages/EvidenceDetail';
import GraphView from '../pages/GraphView';
import Landing from '../pages/Landing';
import NewResearch from '../pages/NewResearch';
import Overview from '../pages/Overview';
import PaperDetail from '../pages/PaperDetail';
import { SettingsDialog } from '../components/SettingsDialog';
import { useSettingsModal } from './settingsModal';
import { useRun } from './useRun';

function Footer() {
  const { t } = usePrefs();
  return (
    <footer className="footer container">
      {t(
        '数据来自后端 outputs/ 导出文件，可在证据页回查原文语境与位置。',
        'Data comes from backend outputs/; every claim can be traced in the evidence pages.',
      )}
    </footer>
  );
}

function LoadingPage() {
  return (
    <div className="skeleton-page">
      <div className="skel skel-title" />
      <div className="skel skel-line w40" />
      <div className="grid-overview">
        <div className="skel skel-card" />
        <div className="skel skel-card" />
      </div>
      <div className="skel skel-card tall" />
    </div>
  );
}

function ErrorPage({ message, path, onRetry }: { message: string; path?: string; onRetry: () => void }) {
  const { t } = usePrefs();
  return (
    <div className="state-page">
      <h2>{t('未能加载运行结果', 'Failed to load the run')}</h2>
      <p className="muted">
        {t('后端地址：', 'Backend: ')}
        {API_BASE}
      </p>
      {path ? (
        <p className="muted small">
          {t('请求：', 'Request: ')}
          {path}
        </p>
      ) : null}
      <p className="error-msg">{message}</p>
      <p className="muted small">
        {t('请确认后端已启动，并存在该 run 的 outputs/ 目录。', 'Make sure the backend is running and the run folder exists under outputs/.')}
      </p>
      <pre className="cmd">python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000</pre>
      <div className="form-actions">
        <button className="btn" type="button" onClick={onRetry}>
          {t('重新加载', 'Reload')}
        </button>
        <Link to="/" className="btn btn-ghost">
          {t('返回首页', 'Back to home')}
        </Link>
      </div>
    </div>
  );
}

function FailedPage({ message, runId }: { message: string; runId: string }) {
  const { t } = usePrefs();
  return (
    <div className="state-page">
      <h2>{t('运行失败', 'Run failed')}</h2>
      <p className="muted">
        {t('运行：', 'Run: ')}
        {runId}
      </p>
      <p className="error-msg">{message || t('后端未返回失败原因', 'No failure reason returned')}</p>
      <p className="muted small">
        {t(
          `可查看 outputs/${runId}/trace.jsonl 中的最后一条事件定位失败步骤，或调整输入（如降低代表作数）后重试。`,
          `Check the last event in outputs/${runId}/trace.jsonl, or lower the number of works and retry.`,
        )}
      </p>
      <div className="form-actions">
        <Link to="/" className="btn">
          {t('返回首页重新提交', 'Back to home and retry')}
        </Link>
      </div>
    </div>
  );
}

function NotFound() {
  const { t } = usePrefs();
  return (
    <EmptyState
      title={t('页面不存在', 'Page not found')}
      hint={t('请从左侧导航进入总览、关系图谱或决策轨迹。', 'Use the sidebar to open overview, graph or decisions.')}
      cta={
        <Link to="/" className="btn">
          {t('返回首页', 'Back to home')}
        </Link>
      }
    />
  );
}

function SkipLink() {
  const { t } = usePrefs();
  return (
    <a
      className="skip-link"
      href="#main"
      onClick={(e) => {
        // hash 已被路由占用，改为把焦点移入主内容
        e.preventDefault();
        document.getElementById('main')?.focus();
      }}
    >
      {t('跳到主要内容', 'Skip to main content')}
    </a>
  );
}

function Shell({ sidebar, children }: { sidebar: ReactNode; children: ReactNode }) {
  return (
    <div className="app-shell">
      <SkipLink />
      {sidebar}
      <div className="app-main">{children}</div>
      <SettingsDialog />
    </div>
  );
}

function RunShell({ runId, route }: { runId: string; route: Route }) {
  const run = useRun(runId);
  const { t } = usePrefs();

  let body: JSX.Element;
  if (run.phase === 'loading') {
    body = <LoadingPage />;
  } else if (run.phase === 'running') {
    body = <RunningView status={run.status} trace={run.trace} requestedAt={run.requestedAt} />;
  } else if (run.phase === 'failed') {
    body = <FailedPage message={run.error?.message ?? ''} runId={runId} />;
  } else if (run.phase === 'error' || !run.bundle) {
    body = <ErrorPage message={run.error?.message ?? t('未知错误', 'Unknown error')} onRetry={run.reload} />;
  } else {
    body = renderRunRoute(route, run.bundle);
  }

  const bundle = run.phase === 'completed' ? run.bundle : null;
  return (
    <Shell sidebar={<Sidebar bundle={bundle} />}>
      <TopBar bundle={bundle} />
      <main className="container" id="main" tabIndex={-1}>
        {body}
      </main>
      <Footer />
    </Shell>
  );
}

function renderRunRoute(route: Route, bundle: RunBundle): JSX.Element {
  switch (route.name) {
    case 'overview':
      return <Overview bundle={bundle} />;
    case 'paper':
      return <PaperDetail bundle={bundle} paperId={route.params.paperId ?? ''} />;
    case 'evidence':
      return <EvidenceDetail bundle={bundle} evidenceId={route.params.evidenceId ?? ''} />;
    case 'graph':
      return <GraphView bundle={bundle} />;
    case 'decisions':
      return <Decisions bundle={bundle} />;
    default:
      return <NotFound />;
  }
}

export default function App() {
  const route = useRoute();
  const firstRender = useRef(true);
  const wasOpen = useRef(false);
  const { open, openSettings } = useSettingsModal();
  const pathKey = `${route.name}/${route.params.runId ?? ''}/${route.params.paperId ?? ''}/${route.params.evidenceId ?? ''}`;

  // 只在页面切换时移入焦点；查询串（筛选）变化不打断用户操作
  useEffect(() => {
    if (firstRender.current) {
      firstRender.current = false;
      return;
    }
    document.getElementById('main')?.focus({ preventScroll: true });
  }, [pathKey]);

  // 直接访问 /settings 时以弹窗形式打开
  useEffect(() => {
    if (route.name === 'settings') openSettings();
  }, [route.name, openSettings]);

  // 从 /settings 关闭弹窗时回到首页，避免停留在空页面
  useEffect(() => {
    if (open) {
      wasOpen.current = true;
      return;
    }
    if (wasOpen.current && route.name === 'settings') navigate('/');
    wasOpen.current = false;
  }, [open, route.name]);

  if (route.name === 'home' || route.name === 'runs' || route.name === 'new' || route.name === 'settings') {
    const body = route.name === 'new' ? <NewResearch /> : <Landing />;
    return (
      <Shell sidebar={<Sidebar />}>
        <TopBar />
        <main className="container" id="main" tabIndex={-1}>
          {body}
        </main>
        <Footer />
      </Shell>
    );
  }

  if (route.params.runId) {
    return <RunShell runId={route.params.runId} route={route} />;
  }

  return (
    <Shell sidebar={<Sidebar />}>
      <TopBar />
      <main className="container" id="main" tabIndex={-1}>
        <NotFound />
      </main>
      <Footer />
    </Shell>
  );
}
