import { createRoot } from 'react-dom/client';
import App from './app/App';
import { PrefsProvider } from './app/prefs';
import { SettingsModalProvider } from './app/settingsModal';
import { ToastProvider } from './app/toast';
import './styles/tokens.css';
import './styles/global.css';

createRoot(document.getElementById('root')!).render(
  <PrefsProvider>
    <ToastProvider>
      <SettingsModalProvider>
        <App />
      </SettingsModalProvider>
    </ToastProvider>
  </PrefsProvider>,
);
