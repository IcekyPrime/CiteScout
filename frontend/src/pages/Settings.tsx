import { useEffect, useState } from 'react';
import { usePrefs } from '../app/prefs';
import { Banner, KV, SectionTitle } from '../components/common';
import { API_BASE, api } from '../data/api';
import type { ApiConfigInput, ApiTestResult } from '../data/contract';

const PROVIDERS = ['OpenAI-compatible', 'DeepSeek', 'SiliconFlow', 'Other'];

export default function Settings() {
  const { t } = usePrefs();

  const [form, setForm] = useState<ApiConfigInput>({
    provider: 'DeepSeek',
    base_url: 'https://api.deepseek.com',
    model: 'deepseek-chat',
    api_key: '',
    openalex_api_key: '',
  });
  const [keyConfigured, setKeyConfigured] = useState(false);
  const [keyHint, setKeyHint] = useState('');
  const [openalexSet, setOpenalexSet] = useState(false);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [testing, setTesting] = useState(false);
  const [notice, setNotice] = useState<{ tone: 'info' | 'warn' | 'error'; text: string } | null>(null);

  useEffect(() => {
    let alive = true;
    api
      .getConfig()
      .then((cfg) => {
        if (!alive) return;
        setForm((prev) => ({
          ...prev,
          provider: cfg.provider || prev.provider,
          base_url: cfg.base_url || prev.base_url,
          model: cfg.model || prev.model,
        }));
        setKeyConfigured(cfg.api_key_set);
        setKeyHint(cfg.api_key_hint);
        setOpenalexSet(cfg.openalex_api_key_set);
        setLoading(false);
      })
      .catch((e: Error) => {
        if (!alive) return;
        setNotice({ tone: 'error', text: e.message });
        setLoading(false);
      });
    return () => {
      alive = false;
    };
  }, []);

  const update = (patch: Partial<ApiConfigInput>) => setForm((prev) => ({ ...prev, ...patch }));

  const save = async () => {
    setSaving(true);
    setNotice(null);
    try {
      await api.saveConfig(form);
      const cfg = await api.getConfig();
      setKeyConfigured(cfg.api_key_set);
      setKeyHint(cfg.api_key_hint);
      setOpenalexSet(cfg.openalex_api_key_set);
      setForm((prev) => ({ ...prev, api_key: '', openalex_api_key: '' }));
      setNotice({
        tone: 'info',
        text: t('配置已保存到后端进程，仅对本次服务会话有效；密钥不会写入浏览器存储。', 'Saved to the backend process for this session only. The key is never stored in the browser.'),
      });
    } catch (e) {
      setNotice({ tone: 'error', text: (e as Error).message });
    } finally {
      setSaving(false);
    }
  };

  const test = async () => {
    setTesting(true);
    setNotice(null);
    try {
      const res: ApiTestResult = await api.testConfig(form);
      setNotice({
        tone: res.ok ? 'info' : 'warn',
        text: `${res.message}${res.latency_ms ? `（${res.latency_ms} ms）` : ''}`,
      });
    } catch (e) {
      setNotice({ tone: 'error', text: (e as Error).message });
    } finally {
      setTesting(false);
    }
  };

  return (
    <>
      {notice ? <Banner tone={notice.tone}>{notice.text}</Banner> : null}

      <div className="settings-grid">
        <section className="card">
          <SectionTitle extra={<span className="muted small">{API_BASE}/api/config</span>}>
            {t('LLM 调用配置', 'LLM settings')}
          </SectionTitle>

          <div className="form-grid">
            <label className="field">
              <span>{t('Provider', 'Provider')}</span>
              <select value={form.provider} onChange={(e) => update({ provider: e.target.value })}>
                {PROVIDERS.map((p) => (
                  <option key={p} value={p}>
                    {p}
                  </option>
                ))}
              </select>
            </label>

            <label className="field">
              <span>Base URL</span>
              <input
                value={form.base_url}
                onChange={(e) => update({ base_url: e.target.value })}
                placeholder="https://api.deepseek.com"
              />
            </label>

            <label className="field">
              <span>{t('模型名称', 'Model')}</span>
              <input value={form.model} onChange={(e) => update({ model: e.target.value })} placeholder="deepseek-chat" />
            </label>

            <label className="field">
              <span>API Key</span>
              <input
                type="password"
                autoComplete="off"
                value={form.api_key}
                onChange={(e) => update({ api_key: e.target.value })}
                placeholder={
                  loading
                    ? t('读取中…', 'Loading…')
                    : keyConfigured
                      ? t(`已配置（${keyHint}），留空表示不修改`, `Configured (${keyHint}); leave blank to keep it`)
                      : t('sk-...', 'sk-...')
                }
              />
            </label>
          </div>

          <div className="form-actions">
            <button type="button" className="btn" onClick={save} disabled={saving || loading}>
              {saving ? t('保存中…', 'Saving…') : t('保存配置', 'Save settings')}
            </button>
            <button type="button" className="btn btn-ghost" onClick={test} disabled={testing || loading}>
              {testing ? t('测试中…', 'Testing…') : t('测试连接', 'Test connection')}
            </button>
            <span className="muted small">
              {t('测试连接会真实调用一次模型接口，可能产生少量费用。', 'Testing performs a real model call and may incur a small cost.')}
            </span>
          </div>
        </section>

        <section className="card settings-card">
          <SectionTitle
            extra={
              <span
                className="info-tip"
                tabIndex={0}
                role="note"
                aria-label={t('保存范围说明', 'Storage scope note')}
                data-tip={t(
                  '密钥保存在后端进程内存，重启服务后需重新填写；只经 /api/config 提交，不进入 URL 或日志。',
                  'Keys live in backend process memory and must be re-entered after a restart. They are sent only via /api/config and never appear in URLs or logs.',
                )}
              >
                i
              </span>
            }
          >
            {t('学术数据源', 'Academic data sources')}
          </SectionTitle>
          <div className="form-grid">
            <label className="field">
              <span>OpenAlex API Key</span>
              <input
                type="password"
                autoComplete="off"
                value={form.openalex_api_key}
                onChange={(e) => update({ openalex_api_key: e.target.value })}
                placeholder={
                  openalexSet
                    ? t('已配置，留空表示不修改', 'Configured; leave blank to keep it')
                    : t('可选，用于提高配额', 'Optional, raises quota')
                }
              />
            </label>
          </div>

          <p className="muted small">
            {t(
              'arXiv 无需 API Key；Acemap 无稳定公开 REST API，后端每次运行只做可用性探测并把结果写入 coverage.json 与报告，不作为引用证据来源。',
              'arXiv needs no API key. Acemap exposes no stable public REST API: each run only probes its availability and records the result in coverage.json and the report; it is never used as citation evidence.',
            )}
          </p>
        </section>
      </div>

      <section className="card">
        <SectionTitle>{t('关于与运行信息', 'About and runtime info')}</SectionTitle>
        <dl className="kv-list">
          <KV label={t('后端地址', 'Backend')}>
            <code>{API_BASE}</code>
          </KV>
          <KV label={t('运行模式', 'Run mode')}>
            <span className="mode-badge api">{t('真实运行结果', 'Real run')}</span>
          </KV>
          <KV label={t('数据来源', 'Data source')}>outputs/</KV>
          <KV label={t('结论口径', 'Claim policy')}>
            {t(
              '所有结论取自后端导出文件，界面不做推断或补全。',
              'All claims come from backend exports; the UI never infers or fills gaps.',
            )}
          </KV>
        </dl>
      </section>
    </>
  );
}
