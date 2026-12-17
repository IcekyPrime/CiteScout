import { usePrefs } from '../app/prefs';
import { CitationBar } from '../components/CitationBar';
import { CoverageFunnel } from '../components/CoverageFunnel';
import { ExternalImpactOverview } from '../components/ExternalImpactOverview';
import { ScholarCard } from '../components/ScholarCard';
import { ScopePanel } from '../components/ScopePanel';
import { WorkCard } from '../components/WorkCard';
import { Banner, SectionTitle } from '../components/common';
import type { RunBundle } from '../data/contract';
import { coverageCheck, isSupportedSource, typeDistribution } from '../data/derive';

export default function Overview({ bundle }: { bundle: RunBundle }) {
  const { t } = usePrefs();
  const distribution = typeDistribution(bundle.evidence);
  const check = coverageCheck(bundle, t);
  const failedSources = Object.entries(bundle.coverage.failed_sources ?? {}).filter(([id]) => isSupportedSource(id));
  const retiredSources = Object.keys(bundle.coverage.source_status ?? {})
    .filter((id) => !isSupportedSource(id))
    .map((id) => id.toLowerCase());
  const notes = bundle.coverage.notes.filter((note) => {
    const source = note.trim().split(/[\s:：]/, 1)[0].toLowerCase();
    if (retiredSources.includes(source)) return false;
    // 最早的归档没有 source_status，只能从当时生成的探测说明识别来源。
    return isSupportedSource(source) || !/^\S+\s+当前无稳定公开 REST API，本次未将其作为引用证据来源/.test(note.trim());
  });

  return (
    <div className="view">
      <section className="hero">
        <h2 className="hero-title">
          {bundle.scholar.name}
          {bundle.scholar.english_name ? ` (${bundle.scholar.english_name})` : ''}
          {t(' · 引用影响力核查', ' · Citation impact audit')}
        </h2>
        <div className="hero-actions">
          <a className="btn btn-ghost" href={bundle.reportUrl} target="_blank" rel="noopener noreferrer">
            {t('查看原始报告 ↗', 'View original report ↗')}
          </a>
        </div>
      </section>

      {check.issues.length > 0 ? (
        <Banner tone="warn">
          <b>{t('统计口径待核对：', 'Stats need review:')}</b>
          <ul className="limits">
            {check.issues.map((issue) => (
              <li key={issue}>{issue}</li>
            ))}
          </ul>
          {t(
            '界面按后端 coverage.json 展示原始数值，未自行修正。',
            'The UI shows raw coverage.json values and does not correct them.',
          )}
        </Banner>
      ) : null}

      <div className="grid-overview">
        <ScholarCard scholar={bundle.scholar} />
        <ScopePanel input={bundle.input} />
      </div>

      <div className="grid-two">
        <CoverageFunnel coverage={bundle.coverage} />
        <CitationBar distribution={distribution} />
      </div>

      <section>
        <SectionTitle
          extra={
            <span className="muted small">
              {t(`共 ${bundle.works.length} 篇`, `${bundle.works.length} works`)}
            </span>
          }
        >
          {t('代表作与核查概况', 'Representative works and checks')}
        </SectionTitle>
        {bundle.works.length === 0 ? (
          <Banner tone="info">
            {t(
              '后端未返回代表作；请检查输入中的年份范围与学者消歧信息。',
              'The backend returned no representative works; check the year range and scholar disambiguation.',
            )}
          </Banner>
        ) : (
          <div className="paper-grid">
            {bundle.works.map((work) => (
              <WorkCard key={work.paper_id} work={work} evidence={bundle.evidence} runId={bundle.runId} />
            ))}
          </div>
        )}
      </section>

      <ExternalImpactOverview bundle={bundle} />

      <section className="card">
        <SectionTitle>{t('覆盖说明与已知局限', 'Coverage notes and known limits')}</SectionTitle>
        {notes.length === 0 ? (
          <p className="muted">{t('后端未记录覆盖说明。', 'No coverage notes were recorded.')}</p>
        ) : (
          <ul className="limits">
            {notes.map((note, i) => (
              <li key={i}>{note}</li>
            ))}
          </ul>
        )}

        <div className="metric-row">
          <span className="metric">
            <b>{bundle.coverage.quote_verification_failed}</b>
            <span>{t('引文回查失败（已降级为未知）', 'Quote check failed (downgraded to unknown)')}</span>
          </span>
          <span className="metric">
            <b>{bundle.coverage.unknown_due_to_missing_fulltext}</b>
            <span>{t('全文不可得，用途未知', 'No full text, purpose unknown')}</span>
          </span>
          <span className="metric">
            <b>{bundle.coverage.filtered_negative_or_background}</b>
            <span>{t('负向或背景提及，已过滤', 'Negative or background mentions, filtered')}</span>
          </span>
        </div>

        {failedSources.length > 0 ? (
          <div className="scope-sources">
            <span className="scope-label">{t('失败来源', 'Failed sources')}</span>
            {failedSources.map(([name, count]) => (
              <span className="chip" key={name}>
                {name}: {count}
              </span>
            ))}
          </div>
        ) : null}

        <p className="muted small">
          {t(
            '未核查到的引用不计入结论，也不表述为“不存在”。',
            'Unverified citations never enter conclusions and are never described as non-existent.',
          )}
        </p>
      </section>
    </div>
  );
}
