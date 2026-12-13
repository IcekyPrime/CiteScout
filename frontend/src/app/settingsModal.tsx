import { createContext, useCallback, useContext, useMemo, useState, type ReactNode } from 'react';

interface SettingsModalValue {
  open: boolean;
  openSettings: () => void;
  closeSettings: () => void;
}

const Ctx = createContext<SettingsModalValue | null>(null);

export function SettingsModalProvider({ children }: { children: ReactNode }) {
  const [open, setOpen] = useState(false);
  const openSettings = useCallback(() => setOpen(true), []);
  const closeSettings = useCallback(() => setOpen(false), []);

  const value = useMemo<SettingsModalValue>(
    () => ({ open, openSettings, closeSettings }),
    [open, openSettings, closeSettings],
  );

  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function useSettingsModal(): SettingsModalValue {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error('useSettingsModal 必须在 SettingsModalProvider 内使用');
  return ctx;
}
