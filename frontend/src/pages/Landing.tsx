import { useRef, type MouseEvent, type PointerEvent } from 'react';
import { usePrefs } from '../app/prefs';
import { PRESET_SCHOLARS, type PresetScholar } from '../data/scholars';
import { Link, navigate } from '../lib/hashRouter';

const SAMPLE_RUN = 'run_20261207_215412_776e6d';

export default function Landing() {
  const { t, lang } = usePrefs();
  const rafRef = useRef(0);
  const titleRafRef = useRef(0);

  const reduceMotion = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /** 鼠标跟随光斑：仅精细指针且未开启减弱动效时生效 */
  const onPointerMove = (e: PointerEvent<HTMLElement>) => {
    if (e.pointerType !== 'mouse') return;
    if (reduceMotion()) return;
    const el = e.currentTarget;
    const rect = el.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    if (rafRef.current) return;
    rafRef.current = window.requestAnimationFrame(() => {
      rafRef.current = 0;
      el.style.setProperty('--mx', `${x}px`);
      el.style.setProperty('--my', `${y}px`);
    });
  };

  /** 标题上的反色圆形聚光：圈内文字变为暗金色 */
  const onTitleMove = (e: MouseEvent<HTMLDivElement>) => {
    if (reduceMotion()) return;
    const el = e.currentTarget;
    const rect = el.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    if (titleRafRef.current) return;
    titleRafRef.current = window.requestAnimationFrame(() => {
      titleRafRef.current = 0;
      el.style.setProperty('--tx', `${x}px`);
      el.style.setProperty('--ty', `${y}px`);
    });
  };

  const onTitleLeave = (e: MouseEvent<HTMLDivElement>) => {
    e.currentTarget.style.setProperty('--tx', '-200px');
    e.currentTarget.style.setProperty('--ty', '-200px');
  };

  const choosePreset = (s: PresetScholar) => {
    navigate(`/new?preset=${encodeURIComponent(s.name)}`);
  };

  const titleMain = t('把引用影响力', 'Trace citation impact');
  const titleAccent = t('落到原文', 'back to the source');
  const titleGap = lang === 'en' ? ' ' : '';

  return (
    <div className="view landing-page">
      <section className="landing" onPointerMove={onPointerMove}>
        <div className="landing-inner">
          <span className="landing-eyebrow">{t('学者引用调研', 'Scholar citation audit')}</span>
          <div className="landing-title-wrap" onMouseMove={onTitleMove} onMouseLeave={onTitleLeave}>
            <h2 className="landing-title">
              <span className="landing-title-base">
                {titleMain}
                {titleGap}
                <em>{titleAccent}</em>
              </span>
            </h2>
            <span className="landing-title-spot" aria-hidden="true">
              {titleMain}
              {titleGap}
              <em>{titleAccent}</em>
            </span>
          </div>
          <p className="landing-sub">
            {t(
              '选择学者与调查范围，逐篇核查后续引用正文，输出可回查的证据、决策记录与报告。',
              'Pick a scholar and a scope; the agent verifies citing full texts and exports traceable evidence, decisions and a report.',
            )}
          </p>
          <div className="landing-actions">
            <Link className="btn landing-primary" to="/new">
              {t('开始一次调研', 'Start a review')}
            </Link>
            <Link className="btn btn-ghost" to={`/run/${SAMPLE_RUN}`}>
              {t('查看示例结果 →', 'See a sample run →')}
            </Link>
          </div>
          <div className="landing-presets">
            <span className="landing-presets-label">{t('快速选择', 'Quick pick')}</span>
            {PRESET_SCHOLARS.map((s) => (
              <button type="button" key={s.name} className="preset-chip" onClick={() => choosePreset(s)}>
                <span>{s.name}</span>
                <em>{s.english_name}</em>
              </button>
            ))}
          </div>

          <div className="landing-features" aria-label={t('核心能力', 'Core capabilities')}>
            <article className="landing-feature">
              <span className="landing-feature-icon" aria-hidden="true">
                <svg viewBox="0 0 20 20" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                  <path d="M3 4h14l-5.5 6.6V16l-3 1v-6.4z" />
                </svg>
              </span>
              <div>
                <h3>{t('代表作筛选', 'Work selection')}</h3>
                <p>{t('按被引与署名位置透明筛选。', 'Transparent selection by citations and authorship.')}</p>
              </div>
            </article>
            <article className="landing-feature">
              <span className="landing-feature-icon" aria-hidden="true">
                <svg viewBox="0 0 20 20" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                  <path d="M6 3h5l3 3v11H6z" />
                  <path d="M11 3v3h3" />
                  <path d="M8.5 10h3M8.5 13h3" />
                </svg>
              </span>
              <div>
                <h3>{t('正文核查', 'Full-text check')}</h3>
                <p>{t('定位引用语境，逐字回查短句。', 'Locate context and verify quotes verbatim.')}</p>
              </div>
            </article>
            <article className="landing-feature">
              <span className="landing-feature-icon" aria-hidden="true">
                <svg viewBox="0 0 20 20" width="17" height="17" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
                  <circle cx="9" cy="9" r="4.5" />
                  <path d="M12.4 12.4L16 16" />
                </svg>
              </span>
              <div>
                <h3>{t('证据回查', 'Evidence trace')}</h3>
                <p>{t('每条结论回到原文位置与版本。', 'Every claim links back to its position and version.')}</p>
              </div>
            </article>
          </div>
        </div>
      </section>
    </div>
  );
}
