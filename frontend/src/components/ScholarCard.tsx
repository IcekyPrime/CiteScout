import { usePrefs } from '../app/prefs';
import type { ScholarInfo } from '../data/contract';
import { ExternalLink, KV } from './common';

export function ScholarCard({ scholar }: { scholar: ScholarInfo }) {
  const { t, lang } = usePrefs();
  const interests =
    lang === 'en'
      ? (scholar.research_interests?.length ? scholar.research_interests : scholar.research_interests_zh ?? [])
      : (scholar.research_interests_zh?.length ? scholar.research_interests_zh : scholar.research_interests ?? []);
  return (
    <section className="card">
      <div className="card-head">
        <h2>{t('目标学者', 'Target scholar')}</h2>
        {scholar.lab ? <span className="muted small">{scholar.lab}</span> : null}
      </div>
      <div className="scholar-name">{scholar.name}</div>
      <div className="muted">
        {scholar.english_name || t('英文名未记录', 'No English name')} ·{' '}
        {scholar.institution || t('机构未提供', 'Institution not provided')}
      </div>

      <dl className="kv-list">
        <KV label={t('主页', 'Homepage')}>
          <ExternalLink href={scholar.homepage} />
        </KV>
        <KV label="ORCID">
          <ExternalLink href={scholar.orcid} />
        </KV>
        <KV label={t('邮箱', 'Email')}>
          {scholar.email ? (
            <ExternalLink href={`mailto:${scholar.email}`}>{scholar.email}</ExternalLink>
          ) : (
            <span className="muted">{t('未提供', 'Not provided')}</span>
          )}
        </KV>
        <KV label="OpenAlex ID">
          {scholar.openalex_id || <span className="muted">{t('未提供', 'Not provided')}</span>}
        </KV>
        <KV label={t('别名', 'Aliases')}>
          {scholar.aliases?.length ? (
            scholar.aliases.join(' / ')
          ) : (
            <span className="muted">{t('未记录', 'Not recorded')}</span>
          )}
        </KV>
        <KV label={t('研究方向', 'Research areas')}>
          {interests.length ? (
            interests.join(lang === 'en' ? ', ' : '、')
          ) : (
            <span className="muted">{t('未记录', 'Not recorded')}</span>
          )}
        </KV>
        {scholar.institution_resolution &&
        (scholar.institution_resolution.input ||
          scholar.institution_resolution.canonical ||
          scholar.institution_resolution.method) ? (
          <KV label={t('机构消歧', 'Institution match')}>
            <span>
              {scholar.institution_resolution.input || t('未提供', 'Not provided')}
              {' → '}
              {scholar.institution_resolution.canonical || t('未识别', 'Unresolved')}
            </span>
            <span className="muted small">
              {' '}
              {scholar.institution_resolution.method || 'none'}
              {typeof scholar.institution_resolution.score === 'number'
                ? ` · ${scholar.institution_resolution.score.toFixed(2)}`
                : ''}
            </span>
            {scholar.institution_resolution.needs_review ? (
              <span className="pill pill-warn">{t('待人工复核', 'Needs review')}</span>
            ) : null}
          </KV>
        ) : null}
      </dl>
    </section>
  );
}
