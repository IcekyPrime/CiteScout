import { useEffect, useRef, useState, type KeyboardEvent } from 'react';
import { usePrefs } from '../app/prefs';
import { Banner, SectionTitle } from '../components/common';
import { API_BASE, api } from '../data/api';
import type { ResearchRequest, RunListItem } from '../data/contract';
import { PRESET_SCHOLARS, filterScholars, type PresetScholar } from '../data/scholars';
import { Link, navigate, useRoute } from '../lib/hashRouter';

const KNOWN_RUNS = [
  {
    id: 'run_example_20261217_yukai_oa',
    note: ['俞凯：Semantic Scholar + OpenAlex 双口径，含 GitHub、Hugging Face 与社区线索', 'Kai Yu: Semantic Scholar + OpenAlex with GitHub, Hugging Face and community clues'],
  },
  {
    id: 'run_example_20261217_luchen_oa',
    note: ['陈露：双口径引用核查与开源模型、产业界线索', 'Lu Chen: dual-source citations with open-asset and industry clues'],
  },
  {
    id: 'run_example_20261217_ruiwang_oa',
    note: ['王瑞：双口径引用核查与开源模型、产业界线索', 'Rui Wang: dual-source citations with open-asset and industry clues'],
  },
];

const RUN_STATUS_LABEL: Record<string, [string, string]> = {
  running: ['运行中', 'Running'],
  completed: ['已完成', 'Completed'],
  failed: ['失败', 'Failed'],
};

const RUN_STATUS_TONE: Record<string, string> = {
  running: 'pill-partial',
  completed: 'pill-ok',
  failed: 'pill-warn',
};

export default function NewResearch() {
  const { t } = usePrefs();
  const route = useRoute();
  const [name, setName] = useState('俞凯');
  const [institution, setInstitution] = useState('Shanghai Jiao Tong University');
  const [aliases, setAliases] = useState('Kai Yu');
  const [homepage, setHomepage] = useState('');
  const [orcid, setOrcid] = useState('');
  const [openalexId, setOpenalexId] = useState('');
  const [yearFrom, setYearFrom] = useState(2015);
  const [yearTo, setYearTo] = useState(2026);
  const [maxWorks, setMaxWorks] = useState(3);
  const [maxCiting, setMaxCiting] = useState(6);
  const [maxFulltext, setMaxFulltext] = useState(6);
  const [github, setGithub] = useState(true);
  const [external, setExternal] = useState(true);
  const [stars, setStars] = useState(100);
  const [openAlex, setOpenAlex] = useState(true);
  const [modelBudget, setModelBudget] = useState(40);
  const [focus, setFocus] = useState<ResearchRequest['focus']>({
    method_adoption: true,
    positive_assessment: true,
    research_extension: true,
    notable_scholar_citation: true,
  });
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [pickerOpen, setPickerOpen] = useState(false);
  const [keyword, setKeyword] = useState('');
  const [activeIdx, setActiveIdx] = useState(-1);
  const pickerRef = useRef<HTMLDivElement>(null);
  const searchRef = useRef<HTMLInputElement>(null);
  const nameRef = useRef<HTMLInputElement>(null);

  const [runs, setRuns] = useState<RunListItem[] | null>(null);
  const [listError, setListError] = useState<string | null>(null);
  const [openId, setOpenId] = useState('');
  const [openError, setOpenError] = useState('');

  useEffect(() => {
    let alive = true;
    api
      .listRuns()
      .then((r) => {
        if (alive) setRuns(r);
      })
      .catch((e: Error) => {
        if (alive) setListError(e.message);
      });
    return () => {
      alive = false;
    };
  }, []);

  const applyPreset = (s: PresetScholar) => {
    setName(s.name);
    setInstitution(s.institution);
    setAliases(s.aliases.join(', '));
    setOpenalexId('');
    setPickerOpen(false);
    setActiveIdx(-1);
  };

  // 从首页快速选择跳转而来时，带入对应预设学者
  useEffect(() => {
    const preset = route.query.get('preset');
    if (!preset) return;
    const found = PRESET_SCHOLARS.find((s) => s.name === preset || s.english_name === preset);
    if (found) {
      setName(found.name);
      setInstitution(found.institution);
      setAliases(found.aliases.join(', '));
      setOpenalexId('');
    }
    // 只在进入页面时读取一次查询参数
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    const onDocClick = (e: MouseEvent) => {
      if (pickerRef.current && !pickerRef.current.contains(e.target as Node)) setPickerOpen(false);
    };
    document.addEventListener('mousedown', onDocClick);
    return () => document.removeEventListener('mousedown', onDocClick);
  }, []);

  const submit = async () => {
    if (!name.trim()) {
      setError(t('请填写学者姓名。', 'Please enter a scholar name.'));
      nameRef.current?.focus();
      return;
    }
    if (yearFrom > yearTo) {
      setError(t('起始年份不能晚于结束年份。', 'The start year cannot be later than the end year.'));
      return;
    }
    setSubmitting(true);
    setError(null);
    const payload: ResearchRequest = {
      target: {
        name: name.trim(),
        institution: institution.trim(),
        homepage: homepage.trim(),
        orcid: orcid.trim(),
        openalex_id: openalexId.trim(),
        aliases: aliases
          .split(/[,，;；]/)
          .map((s) => s.trim())
          .filter(Boolean),
      },
      scope: {
        year_from: yearFrom,
        year_to: yearTo,
        max_representative_works: maxWorks,
        max_citing_per_work: maxCiting,
        max_fulltext_per_work: maxFulltext,
        investigate_github: github, github_min_stars: stars,
        investigate_external: external,
        max_model_calls: modelBudget, use_openalex_citations: openAlex,
      },
      focus,
    };
    try {
      const res = await api.startRun(payload);
      navigate(`/run/${res.run_id}`);
    } catch (e) {
      setError((e as Error).message);
      setSubmitting(false);
    }
  };

  const openRun = () => {
    const id = openId.trim();
    if (!id) {
      setOpenError(t('请先输入 run_id，例如 run_example_20261217_yukai_oa。', 'Enter a run_id first, e.g. run_example_20261217_yukai_oa.'));
      return;
    }
    setOpenError('');
    navigate(`/run/${id}`);
  };

  const filtered = filterScholars(keyword);

  const closePicker = () => {
    setPickerOpen(false);
    setActiveIdx(-1);
  };

  const onSearchKeyDown = (e: KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Escape') {
      closePicker();
      return;
    }
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      if (!pickerOpen) setPickerOpen(true);
      setActiveIdx((i) => Math.max(0, Math.min(filtered.length - 1, i + 1)));
      return;
    }
    if (e.key === 'Enter' && pickerOpen && activeIdx >= 0 && filtered[activeIdx]) {
      e.preventDefault();
      applyPreset(filtered[activeIdx]);
    }
  };

  const onPanelKeyDown = (e: KeyboardEvent<HTMLDivElement>) => {
    const items = Array.from(e.currentTarget.querySelectorAll<HTMLButtonElement>('.picker-item'));
    const current = items.indexOf(document.activeElement as HTMLButtonElement);
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      items[Math.min(items.length - 1, current + 1)]?.focus();
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      if (current <= 0) searchRef.current?.focus();
      else items[current - 1]?.focus();
    } else if (e.key === 'Escape') {
      e.preventDefault();
      closePicker();
      searchRef.current?.focus();
    }
  };

  useEffect(() => {
    if (!pickerOpen || activeIdx < 0) return;
    const items = pickerRef.current?.querySelectorAll<HTMLButtonElement>('.picker-item');
    items?.[activeIdx]?.focus();
  }, [pickerOpen, activeIdx]);

  return (
    <div className="view">
      <div className="home-grid">
        <form
          className="card research-form"
          noValidate
          onSubmit={(e) => {
            e.preventDefault();
            void submit();
          }}
        >
          <SectionTitle extra={<span className="muted small">POST /api/research/run</span>}>
            {t('新建调研', 'New research')}
          </SectionTitle>

          <div
            className="scholar-picker"
            ref={pickerRef}
            onKeyDown={(e) => {
              if (e.key === 'Escape' && pickerOpen) {
                e.stopPropagation();
                closePicker();
                searchRef.current?.focus();
              }
            }}
          >
            <div className="picker-row">
              <div className="picker-input">
                <input
                  ref={searchRef}
                  type="search"
                  name="preset-search"
                  aria-label={t('搜索预设学者', 'Search preset scholars')}
                  aria-expanded={pickerOpen}
                  aria-controls="scholar-picker-panel"
                  autoComplete="off"
                  spellCheck={false}
                  value={keyword}
                  onFocus={() => setPickerOpen(true)}
                  onKeyDown={onSearchKeyDown}
                  onChange={(e) => {
                    setKeyword(e.target.value);
                    setPickerOpen(true);
                    setActiveIdx(-1);
                  }}
                  placeholder={t(
                    '按姓名、英文名或研究方向搜索，如：语音识别…',
                    'Search by name, English name or research area…',
                  )}
                />
              </div>
              <button
                type="button"
                className="btn btn-ghost"
                aria-expanded={pickerOpen}
                aria-controls="scholar-picker-panel"
                onClick={() => {
                  setPickerOpen((v) => !v);
                  setActiveIdx(-1);
                }}
              >
                {t('预设学者', 'Presets')} ▾
              </button>
            </div>

            {pickerOpen ? (
              <div
                className="picker-panel"
                id="scholar-picker-panel"
                role="group"
                aria-label={t('预设学者列表', 'Preset scholars')}
                onKeyDown={onPanelKeyDown}
              >
                {filtered.length === 0 ? (
                  <div className="picker-empty">
                    {t(
                      '没有匹配的预设学者，将直接按上方「学者姓名」手动检索。',
                      'No preset matched. The typed name will be searched directly.',
                    )}
                  </div>
                ) : (
                  filtered.map((s) => (
                    <button type="button" key={s.name} className="picker-item" onClick={() => applyPreset(s)}>
                      <span className="picker-name">
                        {s.name}
                        <em>{s.english_name}</em>
                      </span>
                      <span className="picker-meta">
                        {s.lab} · {s.institution}
                      </span>
                      <span className="picker-tags">{s.interests.slice(0, 3).join(' / ')}</span>
                    </button>
                  ))
                )}
              </div>
            ) : (
              <div className="picker-hint muted small">
                {t(
                  `预设学者：${PRESET_SCHOLARS.map((s) => s.name).join(' / ')}；也可以手动输入任意学者。`,
                  `Presets: ${PRESET_SCHOLARS.map((s) => s.english_name).join(' / ')}; any scholar can be typed manually.`,
                )}
              </div>
            )}
          </div>

          <div className="form-grid">
            <label className="field">
              <span>{t('学者姓名 *', 'Scholar name *')}</span>
              <input
                ref={nameRef}
                name="scholar_name"
                autoComplete="name"
                aria-required="true"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder={t('如：俞凯', 'e.g. Kai Yu')}
              />
            </label>
            <label className="field">
              <span>{t('所属机构', 'Institution')}</span>
              <input
                name="institution"
                autoComplete="organization"
                value={institution}
                onChange={(e) => setInstitution(e.target.value)}
                placeholder="Shanghai Jiao Tong University"
              />
            </label>
            <label className="field">
              <span>{t('英文名 / 别名', 'English name / aliases')}</span>
              <input
                name="aliases"
                autoComplete="off"
                spellCheck={false}
                value={aliases}
                onChange={(e) => setAliases(e.target.value)}
                placeholder={t('多个用逗号分隔…', 'Comma separated…')}
              />
            </label>
            <label className="field">
              <span>OpenAlex ID</span>
              <input
                name="openalex_id"
                autoComplete="off"
                spellCheck={false}
                value={openalexId}
                onChange={(e) => setOpenalexId(e.target.value)}
                placeholder={t('可选，用于消歧…', 'Optional, for disambiguation…')}
              />
            </label>
          </div>

          <details className="rule">
            <summary>{t('高级消歧线索', 'Advanced disambiguation')}</summary>
            <div className="form-grid">
              <label className="field">
                <span>{t('个人主页', 'Homepage')}</span>
                <input
                  type="url"
                  name="homepage"
                  inputMode="url"
                  autoComplete="url"
                  spellCheck={false}
                  value={homepage}
                  onChange={(e) => setHomepage(e.target.value)}
                  placeholder="https://…"
                />
              </label>
              <label className="field">
                <span>ORCID</span>
                <input
                  name="orcid"
                  inputMode="numeric"
                  autoComplete="off"
                  spellCheck={false}
                  value={orcid}
                  onChange={(e) => setOrcid(e.target.value)}
                  placeholder="0000-0000-0000-0000"
                />
              </label>
            </div>
          </details>

          <div className="form-grid four">
            <label className="field">
              <span>{t('起始年份', 'Year from')}</span>
              <input
                type="number"
                name="year_from"
                inputMode="numeric"
                min={1900}
                max={2100}
                value={yearFrom}
                onChange={(e) => setYearFrom(Number(e.target.value))}
              />
            </label>
            <label className="field">
              <span>{t('结束年份', 'Year to')}</span>
              <input
                type="number"
                name="year_to"
                inputMode="numeric"
                min={1900}
                max={2100}
                value={yearTo}
                onChange={(e) => setYearTo(Number(e.target.value))}
              />
            </label>
            <label className="field">
              <span>{t('代表作数', 'Works')}</span>
              <input
                type="number"
                name="max_works"
                inputMode="numeric"
                min={1}
                max={20}
                value={maxWorks}
                onChange={(e) => setMaxWorks(Number(e.target.value))}
              />
            </label>
            <label className="field">
              <span>{t('单篇引用数', 'Citations per work')}</span>
              <input
                type="number"
                name="max_citing"
                inputMode="numeric"
                min={1}
                max={50}
                value={maxCiting}
                onChange={(e) => setMaxCiting(Number(e.target.value))}
              />
            </label>
          </div>

          <div className="form-grid four">
            <label className="field">
              <span>{t('单篇全文数', 'Full texts per work')}</span>
              <input
                type="number"
                name="max_fulltext"
                inputMode="numeric"
                min={1}
                max={50}
                value={maxFulltext}
                onChange={(e) => setMaxFulltext(Number(e.target.value))}
              />
            </label>
            <details className="span3">
              <summary>{t('调查来源与调用预算', 'Sources and call budget')}</summary>
              <div className="form-grid">
                <label className="field"><span>{t('模型调用上限（含重试，0 表示不用模型）', 'Model call limit (includes retries; 0 disables calls)')}</span><input type="number" min={0} value={modelBudget} onChange={e => setModelBudget(Number(e.target.value))} /></label>
                <label className="field"><span>{t('GitHub 最少星数', 'Minimum GitHub stars')}</span><input type="number" min={1} disabled={!github} value={stars} onChange={e => setStars(Number(e.target.value))} /></label>
                <div className="focus-row span3">
                  <label><input type="checkbox" checked={github} onChange={e => setGithub(e.target.checked)} /> {t('调查 GitHub 高星仓库', 'Investigate high-star GitHub repositories')}</label>
                  <label><input type="checkbox" checked={external} onChange={e => setExternal(e.target.checked)} /> {t('调查开源模型、技术社区与产业界引用线索', 'Investigate HF assets, community mentions and industry affiliations')}</label>
                  <label><input type="checkbox" checked={openAlex} onChange={e => setOpenAlex(e.target.checked)} /> {t('用 OpenAlex 补充引用候选（需密钥）', 'Supplement citation candidates with OpenAlex (key required)')}</label>
                </div>
              </div>
            </details>
            <div className="field span3">
              <span>{t('关注方向', 'Focus areas')}</span>
              <div className="focus-row">
                {(
                  [
                    ['method_adoption', '方法采纳', 'Method adoption'],
                    ['positive_assessment', '正面评价', 'Positive assessment'],
                    ['research_extension', '基于原文扩展', 'Method extension'],
                    ['notable_scholar_citation', '知名学者引用', 'Notable scholar citations'],
                  ] as const
                ).map(([key, labelZh, labelEn]) => (
                  <label className="check inline" key={key}>
                    <input
                      type="checkbox"
                      checked={focus[key]}
                      onChange={(e) => setFocus((prev) => ({ ...prev, [key]: e.target.checked }))}
                    />
                    {t(labelZh, labelEn)}
                  </label>
                ))}
              </div>
            </div>
          </div>

          {error ? <Banner tone="error">{error}</Banner> : null}

          <div className="form-actions">
            <button className="btn" type="submit" disabled={submitting} aria-busy={submitting}>
              {submitting ? t('提交中…', 'Submitting…') : t('开始调研', 'Start research')}
            </button>
          </div>
        </form>

        <aside className="home-side">
          <section className="card">
            <div className="card-head">
              <h2>{t('已有运行结果', 'Existing runs')}</h2>
              <span className="muted small">outputs/</span>
            </div>
            <ul className="run-list">
              {KNOWN_RUNS.map((r) => (
                <li key={r.id}>
                  <Link to={`/run/${r.id}`}>
                    <code>{r.id}</code>
                    <span>{t(r.note[0], r.note[1])}</span>
                  </Link>
                </li>
              ))}
            </ul>
          </section>

          <section className="card">
            <div className="card-head">
              <h2>{t('运行记录', 'Runs')}</h2>
              <span className="muted small">GET /api/research</span>
            </div>
            <p className="muted small">
              {t(
                '列表由后端合并内存运行与 outputs/ 磁盘历史，服务重启后历史结果仍在这里。',
                'The backend merges in-memory runs with outputs/ history, so past runs survive a restart.',
              )}
            </p>
            {listError ? (
              <Banner tone="warn">
                {t('无法读取运行列表：', 'Cannot read run list: ')}
                {listError}
                <div className="muted small">
                  {t('请确认后端已启动：', 'Make sure the backend is running: ')}
                  <code>python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000</code>
                </div>
              </Banner>
            ) : runs === null ? (
              <p className="muted">{t('读取中…', 'Loading…')}</p>
            ) : runs.length === 0 ? (
              <p className="muted">{t('后端暂无运行记录。', 'No runs recorded yet.')}</p>
            ) : (
              <ul className="run-list scroll">
                {runs.map((r) => {
                  const meta = RUN_STATUS_LABEL[r.status];
                  return (
                    <li key={r.run_id}>
                      <Link to={`/run/${r.run_id}`}>
                        <code>{r.run_id}</code>
                        <span className={`pill ${RUN_STATUS_TONE[r.status] ?? 'pill-none'}`}>
                          {meta ? t(meta[0], meta[1]) : r.status}
                        </span>
                      </Link>
                    </li>
                  );
                })}
              </ul>
            )}
          </section>

          <section className="card">
            <div className="card-head">
              <h2>{t('按 run_id 打开', 'Open by run_id')}</h2>
            </div>
            <form
              className="inline-form"
              onSubmit={(e) => {
                e.preventDefault();
                openRun();
              }}
            >
              <input
                name="run_id"
                aria-label={t('运行 ID', 'Run ID')}
                autoComplete="off"
                spellCheck={false}
                value={openId}
                onChange={(e) => {
                  setOpenId(e.target.value);
                  setOpenError('');
                }}
                placeholder="run_example_20261217_yukai_oa"
              />
              <button className="btn btn-ghost" type="submit">
                {t('打开', 'Open')}
              </button>
            </form>
            {openError ? <p className="error-msg small">{openError}</p> : null}
            <p className="muted small">
              {t(
                '用于在后端重启、内存运行列表清空后，凭 outputs/ 里的 run_id 直接打开历史结果。',
                'Opens a historical result from outputs/ by run_id, even after the backend restarts and clears its in-memory list.',
              )}
            </p>
            <p className="muted small">
              {t('示例：run_example_20261217_yukai_oa', 'Example: run_example_20261217_yukai_oa')}{' '}
              <button
                type="button"
                className="linklike"
                onClick={() => {
                  setOpenId('run_example_20261217_yukai_oa');
                  setOpenError('');
                }}
              >
                {t('填入示例', 'Use example')}
              </button>
            </p>
            <p className="muted small">
              {t('后端地址：', 'Backend: ')}
              {API_BASE}
            </p>
          </section>
        </aside>
      </div>
    </div>
  );
}
