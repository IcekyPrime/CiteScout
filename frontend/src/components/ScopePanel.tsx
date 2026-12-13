import { usePrefs } from '../app/prefs';
import type { ResearchRequest } from '../data/contract';

const FOCUS_LABEL: Record<string, [string, string]> = {
  method_adoption: ['方法采纳', 'Method adoption'],
  positive_assessment: ['正面评价', 'Positive assessment'],
  research_extension: ['基于原文扩展', 'Method extension'],
  notable_scholar_citation: ['知名学者引用', 'Notable scholar citation'],
};

export function ScopePanel({ input }: { input: ResearchRequest | null }) {
  const { t } = usePrefs();

  if (!input) {
    return (
      <section className="card">
        <div className="card-head">
          <h2>{t('调查范围与预算', 'Scope and budget')}</h2>
        </div>
        <p className="muted">
          {t(
            '未读取到 input.json，无法展示本次运行的输入范围。',
            'input.json is unavailable, so the input scope cannot be shown.',
          )}
        </p>
      </section>
    );
  }

  const { scope, focus, target } = input;
  const focusOn = Object.entries(focus)
    .filter(([, value]) => value)
    .map(([key]) => {
      const label = FOCUS_LABEL[key];
      return label ? t(label[0], label[1]) : key;
    });

  return (
    <section className="card">
      <div className="card-head">
        <h2>{t('调查范围与预算', 'Scope and budget')}</h2>
        <span className="muted small">{t('来自 input.json', 'From input.json')}</span>
      </div>

      <div className="scope-top">
        <div>
          <div className="scope-label">{t('时间区间', 'Time range')}</div>
          <div className="scope-value">
            {scope.year_from} – {scope.year_to}
          </div>
        </div>
        <div>
          <div className="scope-label">{t('代表作上限', 'Max works')}</div>
          <div className="scope-value">
            {scope.max_representative_works} {t('篇', 'papers')}
          </div>
        </div>
        <div>
          <div className="scope-label">{t('单篇引用上限', 'Max citations per work')}</div>
          <div className="scope-value">
            {scope.max_citing_per_work} {t('篇', 'papers')}
          </div>
        </div>
        <div>
          <div className="scope-label">{t('单篇全文上限', 'Max full texts per work')}</div>
          <div className="scope-value">
            {scope.max_fulltext_per_work} {t('篇', 'papers')}
          </div>
        </div>
      </div>

      <div className="scope-sources">
        <span className="scope-label">{t('关注方向', 'Focus areas')}</span>
        {focusOn.length ? (
          focusOn.map((item) => (
            <span className="chip" key={item}>
              {item}
            </span>
          ))
        ) : (
          <span className="muted">{t('未勾选', 'None selected')}</span>
        )}
      </div>

      <div className="scope-sources">
        <span className="scope-label">{t('输入学者', 'Input scholar')}</span>
        <span className="chip">{target.name}</span>
        {target.institution ? <span className="chip">{target.institution}</span> : null}
        {target.aliases?.map((alias) => (
          <span className="chip" key={alias}>
            {alias}
          </span>
        ))}
      </div>
    </section>
  );
}
