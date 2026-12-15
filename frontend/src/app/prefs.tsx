import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';

export type Lang = 'zh' | 'en';
export type Theme = 'light' | 'dark';

interface PrefsValue {
  lang: Lang;
  theme: Theme;
  setLang: (lang: Lang) => void;
  setTheme: (theme: Theme) => void;
  toggleLang: () => void;
  toggleTheme: () => void;
  /** 中英文文案：t('中文', 'English') */
  t: (zh: string, en: string) => string;
}

const Ctx = createContext<PrefsValue | null>(null);

const LANG_KEY = 'sca_lang';
const THEME_KEY = 'sca_theme';

function readLang(): Lang {
  try {
    return localStorage.getItem(LANG_KEY) === 'en' ? 'en' : 'zh';
  } catch {
    return 'zh';
  }
}

function readTheme(): Theme {
  try {
    return localStorage.getItem(THEME_KEY) === 'dark' ? 'dark' : 'light';
  } catch {
    return 'light';
  }
}

export function PrefsProvider({ children }: { children: ReactNode }) {
  const [lang, setLangState] = useState<Lang>(readLang);
  const [theme, setThemeState] = useState<Theme>(readTheme);

  useEffect(() => {
    document.documentElement.lang = lang === 'en' ? 'en' : 'zh-CN';
    document.title =
      lang === 'en' ? 'Scholar Citation Audit · Evidence Board' : '著名学者引用调研 · 证据看板';
    try {
      localStorage.setItem(LANG_KEY, lang);
    } catch {
      // 忽略隐私模式下的存储失败
    }
  }, [lang]);

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', theme === 'dark' ? '#0f1318' : '#f7f8fa');
    try {
      localStorage.setItem(THEME_KEY, theme);
    } catch {
      // 忽略隐私模式下的存储失败
    }
  }, [theme]);

  const value = useMemo<PrefsValue>(
    () => ({
      lang,
      theme,
      setLang: setLangState,
      setTheme: setThemeState,
      toggleLang: () => setLangState((v) => (v === 'zh' ? 'en' : 'zh')),
      toggleTheme: () => setThemeState((v) => (v === 'light' ? 'dark' : 'light')),
      t: (zh, en) => (lang === 'en' ? en : zh),
    }),
    [lang, theme],
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function usePrefs(): PrefsValue {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error('usePrefs 必须在 PrefsProvider 内使用');
  return ctx;
}
