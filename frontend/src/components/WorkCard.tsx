import { usePrefs } from '../app/prefs';
import type { EvidenceRecord, RepresentativeWork } from '../data/contract';
import { roleTierLabel, workStats } from '../data/derive';
import { Link } from '../lib/hashRouter';
import { truncate } from '../lib/format';

export function WorkCard({
  work,
  evidence,
  runId,
}: {
  work: RepresentativeWork;
  evidence: EvidenceRecord[];
  runId: string;
}) {
  const { t } = usePrefs();
  const stats = workStats(evidence, work.paper_id);
  const role = work.teacher_role;
  const roleText = role?.author_position
    ? t(
        `第 ${role.author_position} / ${role.total_authors ?? '?'} 作者`,
        `Author ${role.author_position} of ${role.total_authors ?? '?'}`,
      )
    : t('署名位置未知', 'Author position unknown');

  return (
    <Link to={`/run/${runId}/paper/${work.paper_id}`} className="card paper-card">
      <div className="paper-head">
        <span className="paper-rank">#{work.paper_id.slice(0, 6)}</span>
        <span className="paper-venue">
          {work.venue || t('出处未记录', 'Venue not recorded')} · {work.year ?? t('年份未知', 'Year unknown')}
        </span>
        <span className="paper-cites">
          {t('被引', 'Cited by')} {work.citation_count ?? t('未获取', 'n/a')}
        </span>
      </div>

      <h3>{work.title}</h3>
      <p className="paper-reason">{truncate(work.abstract, 160) || t('未获取摘要', 'No abstract available')}</p>

      <div className="signal-row">
        <span className="chip">{roleText}</span>
        {role?.role_tier ? <span className="chip">{roleTierLabel(role.role_tier, t)}</span> : null}
        {role?.is_first_author ? <span className="chip">{t('第一作者', 'First author')}</span> : null}
        {role?.is_corresponding_author === true ? (
          <span className="chip">{t('通讯作者', 'Corresponding author')}</span>
        ) : null}
        {role?.is_corresponding_author === null || role?.is_corresponding_author === undefined ? (
          <span className="chip">{t('通讯作者未核实', 'Corresponding author unverified')}</span>
        ) : null}
        {work.selection_reasons.slice(0, 3).map((reason) => (
          <span className="chip" key={reason}>
            {reason}
          </span>
        ))}
      </div>

      <div className="paper-stats">
        <span className="stat counted">
          {t('正向', 'Positive')} {stats.positive}
        </span>
        <span className="stat filtered">
          {t('过滤', 'Filtered')} {stats.filtered}
        </span>
        <span className="stat unknown">
          {t('未计入', 'Not counted')} {stats.unknown}
        </span>
        <span className="stat">
          {t('已核查引用', 'Checked citations')} {stats.total}
        </span>
        <span className="stat">
          {t('候选', 'Candidates')} {work.candidate_count}
        </span>
      </div>

      <div className="paper-cta">{t('查看单篇影响力 →', 'View per-work impact →')}</div>
    </Link>
  );
}
