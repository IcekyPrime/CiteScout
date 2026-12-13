import { usePrefs } from '../app/prefs';
import { useSettingsModal } from '../app/settingsModal';
import type { RunBundle } from '../data/contract';
import { Link, useRoute } from '../lib/hashRouter';

interface NavItem {
  labelZh: string;
  labelEn: string;
  to: string;
  match: string;
}

export function Sidebar({ bundle }: { bundle?: RunBundle | null }) {
  const route = useRoute();
  const { t, lang, theme, toggleLang, toggleTheme } = usePrefs();
  const { openSettings } = useSettingsModal();
  const runId = route.params.runId;
  const base = runId ? `/run/${runId}` : '';

  const items: NavItem[] = [
    { labelZh: '调研总览', labelEn: 'Overview', to: base || '/', match: 'overview' },
    { labelZh: '关系图谱', labelEn: 'Citation graph', to: `${base}/graph`, match: 'graph' },
    { labelZh: '决策轨迹', labelEn: 'Decisions', to: `${base}/decisions`, match: 'decisions' },
  ];

  const disabled = !runId;

  return (
    <aside className="sidebar">
      <Link to="/" className="sidebar-brand">
        <span className="sidebar-brand-main">{t('学者引用', 'Scholar')}</span>
        <span className="sidebar-brand-sub">{t('证据看板', 'Citation Audit')}</span>
      </Link>

      <Link to="/new" className="sidebar-new" aria-current={route.name === 'new' ? 'page' : undefined}>
        {t('＋ 新建调研', '＋ New research')}
      </Link>

      <nav className="sidebar-nav" aria-label={t('主导航', 'Main navigation')}>
        {items.map((item) => {
          const active = route.name === item.match;
          if (disabled) {
            return (
              <span
                key={item.match}
                className="sidebar-link disabled"
                aria-disabled="true"
                title={t('请先打开一次调研', 'Open a run first')}
              >
                {t(item.labelZh, item.labelEn)}
              </span>
            );
          }
          return (
            <Link
              key={item.match}
              to={item.to}
              className={`sidebar-link ${active ? 'active' : ''}`}
              aria-current={active ? 'page' : undefined}
            >
              <i className="sidebar-dot" aria-hidden="true" />
              {t(item.labelZh, item.labelEn)}
            </Link>
          );
        })}
      </nav>

      {runId ? (
        <Link to={`/run/${runId}`} className="sidebar-run" title={runId}>
          <span className="sidebar-run-name">{bundle?.scholar.name ?? t('载入中…', 'Loading…')}</span>
          <span className="sidebar-run-meta">
            {bundle
              ? t(
                  `${bundle.works.length} 篇代表作 · ${bundle.evidence.length} 条证据`,
                  `${bundle.works.length} works · ${bundle.evidence.length} evidence`,
                )
              : runId}
          </span>
        </Link>
      ) : null}

      <div className="sidebar-foot">
        <button
          type="button"
          className="icon-btn"
          onClick={openSettings}
          aria-haspopup="dialog"
          aria-label={t('模型与 API 配置', 'Model and API settings')}
          title={t('模型与 API 配置', 'Model and API settings')}
        >
          <svg viewBox="0 0 20 20" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" aria-hidden="true">
            <path d="M3 6.5h14M3 13.5h14" />
            <circle cx="7.5" cy="6.5" r="2" fill="var(--surface)" />
            <circle cx="13" cy="13.5" r="2" fill="var(--surface)" />
          </svg>
        </button>
        <button
          type="button"
          className="icon-btn"
          onClick={toggleTheme}
          aria-label={theme === 'dark' ? t('切换到浅色', 'Switch to light theme') : t('切换到深色', 'Switch to dark theme')}
          title={theme === 'dark' ? t('切换到浅色', 'Switch to light theme') : t('切换到深色', 'Switch to dark theme')}
        >
          {theme === 'dark' ? (
            <svg viewBox="0 0 20 20" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" aria-hidden="true">
              <circle cx="10" cy="10" r="3.2" />
              <path d="M10 2.5v2M10 15.5v2M2.5 10h2M15.5 10h2M4.7 4.7l1.4 1.4M13.9 13.9l1.4 1.4M15.3 4.7l-1.4 1.4M6.1 13.9l-1.4 1.4" />
            </svg>
          ) : (
            <svg viewBox="0 0 20 20" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
              <path d="M16 12.3A6.5 6.5 0 0 1 7.7 4a6.5 6.5 0 1 0 8.3 8.3z" />
            </svg>
          )}
        </button>
        <button
          type="button"
          className="icon-btn"
          onClick={toggleLang}
          aria-label={t('切换到英文', 'Switch to English')}
          title={t('切换到英文', 'Switch to English')}
        >
          {lang === 'zh' ? '中' : 'EN'}
        </button>
      </div>
    </aside>
  );
}
