import { usePrefs } from '../app/prefs';
import type { CitationType } from '../data/contract';
import { CITATION_EN, CITATION_META, CITATION_ORDER, citationColor } from '../data/derive';

export function CitationBar({ distribution }: { distribution: Record<CitationType, number> }) {
  const { t, lang, theme } = usePrefs();
  const max = Math.max(1, ...CITATION_ORDER.map((t) => distribution[t] ?? 0));
  const total = CITATION_ORDER.reduce((sum, t) => sum + (distribution[t] ?? 0), 0);

  return (
    <section className="card">
      <div className="card-head">
        <h2>{t('引用性质分布', 'Citation type distribution')}</h2>
        <span className="muted small">
          {t(`按主分类计，共 ${total} 条`, `${total} records by primary type`)}
        </span>
      </div>
      <div className="intent-list">
        {CITATION_ORDER.map((t) => {
          const v = distribution[t] ?? 0;
          const meta = CITATION_META[t];
          const color = citationColor(t, theme === 'dark');
          return (
            <div className="intent-row" key={t}>
              <span className="intent-label">
                <i className="dot" style={{ background: color }} aria-hidden="true" />
                {lang === 'en' ? CITATION_EN[t] : meta.label}
              </span>
              <div className="intent-track">
                <div
                  className="intent-fill"
                  style={{ width: v === 0 ? '0' : `${Math.max(4, (v / max) * 100)}%`, background: color }}
                />
              </div>
              <span className="intent-count">{v}</span>
            </div>
          );
        })}
      </div>
      <div className="funnel-extra muted small">
        {t(
          '正向类型计入正向证据；数据复用与背景提及不计入。',
          'Positive types count as positive evidence; dataset reuse and background mentions do not.',
        )}
      </div>
    </section>
  );
}
