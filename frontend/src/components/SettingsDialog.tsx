import { useEffect, useRef } from 'react';
import { usePrefs } from '../app/prefs';
import { useSettingsModal } from '../app/settingsModal';
import Settings from '../views/Settings';

export function SettingsDialog() {
  const { t } = usePrefs();
  const { open, closeSettings } = useSettingsModal();
  const ref = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (open && !el.open) el.showModal();
    if (!open && el.open) el.close();
  }, [open]);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const onClose = () => closeSettings();
    el.addEventListener('close', onClose);
    return () => el.removeEventListener('close', onClose);
  }, [closeSettings]);

  useEffect(() => {
    if (!open) return;
    const previous = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    return () => {
      document.body.style.overflow = previous;
    };
  }, [open]);

  return (
    <dialog
      ref={ref}
      className="settings-dialog"
      aria-labelledby="settings-dialog-title"
      onClick={(e) => {
        if (e.target === ref.current) closeSettings();
      }}
    >
      <div className="settings-dialog-head">
        <h2 id="settings-dialog-title">{t('模型与 API 配置', 'Model & API settings')}</h2>
        <button
          type="button"
          className="dialog-close"
          onClick={closeSettings}
          aria-label={t('关闭', 'Close')}
          title={t('关闭', 'Close')}
        >
          <svg viewBox="0 0 20 20" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" aria-hidden="true">
            <path d="M5 5l10 10M15 5L5 15" />
          </svg>
        </button>
      </div>
      <div className="settings-dialog-body">{open ? <Settings /> : null}</div>
    </dialog>
  );
}
