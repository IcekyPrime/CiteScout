import { useMemo } from 'react';
import { usePrefs } from '../app/prefs';
import { EvidenceCard } from '../components/EvidenceCard';
import { Banner, EmptyState, ExternalLink, KV, SectionTitle } from '../components/common';
import type { CitationType, ExternalImpact, GitHubImpact, RunBundle } from '../data/contract';
import {
  CITATION_EN,
  CITATION_META,
  CITATION_ORDER,
  POSITIVE_TYPES,
  citationColor,
  roleTierLabel,
  workStats,
} from '../data/derive';
import { Link, updateQuery, useRoute } from '../lib/hashRouter';
import { citationTypesParam, parseCitationTypes } from '../lib/query';

function githubUrl(value?: string) {
  try {
    const url = new URL(value ?? '');
    return url.origin === 'https://github.com' && !url.username && !url.password ? url.href : null;
  } catch {
    return null;
  }
}

function safeHostUrl(value: string | undefined | null, hosts: string[]) {
  try {
    const url = new URL(value ?? '');
    if (url.protocol !== 'https:' || url.username || url.password) return null;
    return hosts.some((host) => url.hostname === host || url.hostname.endsWith(`.${host}`)) ? url.href : null;
  } catch {
    return null;
  }
}

const EXT_STATUS: Record<string, [string, string]> = {
  matched: ['有匹配记录', 'Matched'],
  no_match: ['本次有界检索未命中', 'No match in bounded search'],
  partial: ['检索未完成', 'Incomplete search'],
  not_checked: ['未调查', 'Not checked'],
  rate_limited: ['请求受限', 'Rate limited'],
  unavailable: ['数据源不可用', 'Source unavailable'],
};

const HF_RELATION: Record<string, [string, string]> = {
  asset: ['平台资产', 'Platform asset'],
  derivative: ['派生或微调', 'Derivative / fine-tune'],
  demo: ['演示空间', 'Demo space'],
  mention: ['提及', 'Mention'],
};

function ExternalImpactSection({ impact }: { impact?: ExternalImpact | null }) {
  const { t } = usePrefs();
  const statusText = (status: string) => {
    const label = EXT_STATUS[status];
    return label ? t(label[0], label[1]) : status;
  };
  if (!impact) {
    return (
      <section className="card">
        <h3>{t('开源与社区影响', 'Open-source and community impact')}</h3>
        <p className="muted">{t('此归档没有记录外部影响调查。', 'This archive contains no external impact investigation.')}</p>
      </section>
    );
  }
  const hf = impact.huggingface;
  const hn = impact.community;
  const ind = impact.industry;
  return (
    <section className="card">
      <h3>{t('开源模型、技术社区与产业界引用线索', 'Open assets, community mentions and industry-linked citations')}</h3>
      <div className="rule">
        <h4>Hugging Face · {statusText(hf.status)}</h4>
        <p className="small muted">
          {t('匹配模型', 'Models')} {hf.summary.models} · {t('数据集', 'Datasets')} {hf.summary.datasets} · {t('演示空间', 'Spaces')} {hf.summary.spaces} · {t('下载统计', 'Downloads')} {hf.summary.downloads} · {t('点赞', 'Likes')} {hf.summary.likes} · {t('派生资产', 'Derivatives')} {hf.summary.derivatives}
          {hf.endpoint ? ` · ${hf.endpoint.replace(/^https?:\/\//, '')}` : ''}
        </p>
        {hf.assets.slice(0, 12).map((asset) => {
          const rel = HF_RELATION[asset.relation];
          const href = safeHostUrl(asset.url, ['huggingface.co']);
          return (
            <article key={`${asset.kind}:${asset.id}`} className="rule">
              <h4>{asset.kind} · {asset.id}</h4>
              <p className="small">
                {t('下载', 'Downloads')}：{asset.downloads ?? '—'} · {t('点赞', 'Likes')}：{asset.likes ?? '—'} · {t('关系', 'Relation')}：{rel ? t(rel[0], rel[1]) : asset.relation} · {asset.matched_by}
              </p>
              <blockquote style={{ overflowWrap: 'anywhere' }}>{asset.quote || t('未记录摘录', 'No excerpt recorded')}</blockquote>
              <ExternalLink href={href} empty={t('无可用资产链接', 'No asset link')}>{t('资产页', 'Asset page')}</ExternalLink>
            </article>
          );
        })}
        {hf.assets.length > 12 ? <p className="small muted">{t(`另有 ${hf.assets.length - 12} 项见归档文件。`, `${hf.assets.length - 12} more entries in archive.`)}</p> : null}
        <p className="small muted">{hf.note || t('下载与点赞不是采用量；未命中不代表不存在。', 'Downloads and likes are not adoption counts; no match does not establish absence.')}</p>
      </div>
      <div className="rule">
        <h4>Hacker News · {statusText(hn.status)}</h4>
        <p className="small muted">
          {t('匹配帖子', 'Stories')} {hn.summary.stories} · {t('评论', 'Comments')} {hn.summary.comments} · {t('帖子点数', 'Story points')} {hn.summary.points}
        </p>
        {hn.stories.slice(0, 5).map((story) => (
          <article key={story.id} className="rule">
            <p>{story.title} · {story.points} points · {story.num_comments} comments</p>
            <blockquote style={{ overflowWrap: 'anywhere' }}>{story.quote}</blockquote>
            <ExternalLink href={safeHostUrl(story.hn_url, ['news.ycombinator.com'])}>{t('讨论页', 'Discussion')}</ExternalLink>
          </article>
        ))}
        {hn.comments.slice(0, 3).map((comment) => (
          <article key={comment.id} className="rule">
            <p className="small muted">{comment.story_title || t('评论', 'Comment')}</p>
            <blockquote style={{ overflowWrap: 'anywhere' }}>{comment.quote}</blockquote>
            <ExternalLink href={safeHostUrl(comment.hn_url, ['news.ycombinator.com'])}>{t('评论页', 'Comment')}</ExternalLink>
          </article>
        ))}
        <p className="small muted">{hn.note || t('社区提及不等于正面评价或采用。', 'Community mentions are not endorsement or adoption.')}</p>
      </div>
      <div className="rule">
        <h4>OpenAlex 产业界机构署名引用线索 · {statusText(ind.status)}</h4>
        <p className="small muted">
          {t('被引总数', 'Total citing')} {ind.citing_total} · {t('本次检查', 'Checked')} {ind.citing_checked} · {t('含企业机构署名', 'Company-affiliated')} {ind.company_papers}（{(ind.company_share * 100).toFixed(1)}%）
        </p>
        {ind.companies.length ? (
          <ul>
            {ind.companies.slice(0, 8).map((row) => <li key={row.name}>{row.name}：{row.papers}</li>)}
          </ul>
        ) : null}
        {ind.examples.slice(0, 3).map((example) => (
          <p className="small" key={example.paper_id || example.title}>
            {example.title}（{example.year ?? '?'}，{example.companies.join('、')}）
            {safeHostUrl(example.url, ['openalex.org']) ? (
              <>
                {' '}<ExternalLink href={example.url}>{t('来源', 'Source')}</ExternalLink>
              </>
            ) : null}
          </p>
        ))}
        <p className="small muted">{ind.note || t('企业机构署名只是产业界关注线索，不等同于产品采用。', 'Company affiliations are industry attention clues, not product adoption.')}</p>
      </div>
    </section>
  );
}

function GitHubSection({ impact }: { impact?: GitHubImpact | null }) {
  const { t } = usePrefs();
  const relations: Record<string, string> = {
    mention: t('提及论文', 'Paper mention'), fork: t('派生仓库', 'Fork'),
    official_claim: t('自述为官方实现', 'Claims official implementation'),
    reuse_claim: t('自述复用', 'Claims reuse'),
  };
  const statuses: Record<string, string> = {
    matched: t('已匹配', 'Matched'), no_match: t('本次检索未命中', 'No match in this search'),
    partial: t('检索未完成', 'Incomplete search'), not_checked: t('未调查', 'Not checked'),
    rate_limited: t('请求受限', 'Rate limited'), unavailable: t('数据源不可用', 'Source unavailable'),
  };
  return (
    <section className="card">
      <h3>{t('GitHub 仓库证据', 'GitHub repository evidence')}</h3>
      {impact ? <>
        <p className="small muted">{statuses[impact.status] ?? impact.status} · {t('观测日期', 'Observed on')}：{impact.checked_at?.slice(0, 10) || t('未记录', 'Not recorded')} · {t('最低星数', 'Minimum stars')}：{impact.min_stars ?? '—'}</p>
        {impact.repositories?.length ? impact.repositories.map(repo => (
          <article key={repo.full_name} className="rule">
            <h4>{repo.full_name}</h4>
            <p>{t('星数', 'Stars')}：{repo.stars ?? '—'} · {t('关系', 'Relationship')}：{relations[repo.relationship] ?? repo.relationship}</p>
            <p className="small muted">{t('README 证据摘录', 'README excerpt')}</p>
            <blockquote style={{ overflowWrap: 'anywhere' }}>{repo.quote || t('未记录摘录', 'No excerpt recorded')}</blockquote>
            <ExternalLink href={githubUrl(repo.url)} empty={t('无可用仓库链接', 'No repository link')}>{t('仓库', 'Repository')}</ExternalLink>{' · '}
            <ExternalLink href={githubUrl(repo.readme_url)} empty={t('无可用 README 链接', 'No README link')}>README</ExternalLink>
          </article>
        )) : <p>{t('本次调查没有可展示的仓库记录。', 'No repository records are available for this investigation.')}</p>}
        <p className="small muted">{t('星数表示观测时的仓库关注度，不是采用量。README 自述不等于独立核验，未命中不代表不存在。', 'Stars measure attention at observation time, not adoption. README claims are not independently verified; no match does not establish absence.')}</p>
      </> : <p className="muted">{t('此归档没有记录 GitHub 调查。', 'This archive contains no GitHub investigation.')}</p>}
    </section>
  );
}

export default function PaperDetail({ bundle, paperId }: { bundle: RunBundle; paperId: string }) {
  const { t, lang, theme } = usePrefs();
  const { query } = useRoute();

  // 筛选状态写入 URL，刷新与分享后保持一致
  const types = useMemo(() => parseCitationTypes(query.get('types')), [query]);
  const onlyPositive = query.get('positive') === '1';

  const work = bundle.works.find((w) => w.paper_id === paperId);
  if (!work) {
    return (
      <EmptyState
        title={t('未找到该代表作', 'Work not found')}
        hint={t(`结果中没有 paper_id = ${paperId} 的记录。`, `No record with paper_id = ${paperId}.`)}
        cta={
          <Link to={`/run/${bundle.runId}`} className="btn">
            {t('返回总览', 'Back to overview')}
          </Link>
        }
      />
    );
  }

  const list = bundle.evidence.filter((e) => e.target_paper_id === paperId);
  const stats = workStats(bundle.evidence, paperId);
  const shown = list.filter(
    (e) => types.has(e.citation_type) && (!onlyPositive || POSITIVE_TYPES.includes(e.citation_type)),
  );

  const toggleType = (type: CitationType) => {
    const next = new Set(types);
    if (next.has(type)) next.delete(type);
    else next.add(type);
    updateQuery({ types: citationTypesParam(next) });
  };

  const role = work.teacher_role;

  return (
    <div className="view">
      <div className="breadcrumb">
        <Link to={`/run/${bundle.runId}`}>{t('总览', 'Overview')}</Link>
        <span>/</span>
        <span>{t('代表作', 'Work')}</span>
        <span>/</span>
        <b>{work.paper_id.slice(0, 8)}</b>
      </div>

      <section className="card">
        <div className="paper-head">
          <span className="paper-venue">
            {work.venue || t('出处未记录', 'Venue not recorded')} · {work.year ?? t('年份未知', 'Year unknown')}
          </span>
          <span className="paper-cites">
            {t('被引', 'Cited by')} {work.citation_count ?? t('未获取', 'n/a')}
          </span>
        </div>
        <h2 className="detail-title">{work.title}</h2>
        <p className="muted">{work.authors.join('、') || t('作者未记录', 'Authors not recorded')}</p>

        <div className="signal-row">
          {work.selection_reasons.map((r) => (
            <span className="chip" key={r}>
              {r}
            </span>
          ))}
        </div>

        <details className="rule" open>
          <summary>{t('摘要与署名核验', 'Abstract and authorship check')}</summary>
          <p>{work.abstract || t('未获取摘要。', 'No abstract available.')}</p>
          <dl className="kv-list">
            <KV label={t('署名位置', 'Author position')}>
              {role?.author_position
                ? t(
                    `第 ${role.author_position} / ${role.total_authors ?? '?'} 作者`,
                    `Author ${role.author_position} of ${role.total_authors ?? '?'}`,
                  )
                : t('未记录', 'Not recorded')}
            </KV>
            <KV label={t('作者角色分档', 'Authorship tier')}>
              {roleTierLabel(role?.role_tier, t)}
            </KV>
            <KV label={t('第一作者', 'First author')}>
              {role?.is_first_author ? t('是', 'Yes') : t('否', 'No')}
            </KV>
            <KV label={t('通讯作者', 'Corresponding author')}>
              {role?.is_corresponding_author === true
                ? t('是', 'Yes')
                : role?.is_corresponding_author === false
                  ? t('否', 'No')
                  : t('未核实（缺少正式版本标注）', 'Not verified (no declaration in official version)')}
            </KV>
            <KV label={t('核验说明', 'Verification note')}>{role?.author_role_evidence || t('未记录', 'Not recorded')}</KV>
            <KV label="DOI">
              <ExternalLink
                href={work.doi ? (work.doi.startsWith('10.') ? `https://doi.org/${work.doi}` : work.doi) : null}
              />
            </KV>
            <KV label="arXiv">
              {work.arxiv_id ? (
                <ExternalLink href={`https://arxiv.org/abs/${work.arxiv_id}`}>{work.arxiv_id}</ExternalLink>
              ) : (
                <span className="muted">{t('未提供', 'Not provided')}</span>
              )}
            </KV>
            <KV label={t('开放全文', 'Open full text')}>
              <ExternalLink href={work.open_access_pdf} />
            </KV>
            <KV label={t('论文 ID', 'Paper ID')}>
              <code>{work.paper_id}</code>
            </KV>
          </dl>
        </details>
      </section>

      <GitHubSection impact={work.github_impact} />
      <ExternalImpactSection impact={work.external_impact} />

      <Banner tone="info">
        {t(
          `该代表作本次共处理 ${work.candidate_count} 条候选引用，其中 ${stats.total} 条进入证据表：正向 ${stats.positive} 条、过滤 ${stats.filtered} 条、未计入 ${stats.unknown} 条。`,
          `This work had ${work.candidate_count} candidate citations; ${stats.total} entered the evidence table: ${stats.positive} positive, ${stats.filtered} filtered, ${stats.unknown} not counted.`,
        )}
      </Banner>

      <div className="detail-grid">
        <section>
          <SectionTitle
            extra={
              <span className="muted small">
                {t(`显示 ${shown.length} / ${list.length} 条`, `Showing ${shown.length} of ${list.length}`)}
              </span>
            }
          >
            {t('引用证据', 'Citation evidence')}
          </SectionTitle>
          {shown.length === 0 ? (
            <EmptyState
              title={t('当前筛选条件下没有证据', 'No evidence under the current filters')}
              hint={t('可调整右侧筛选条件。', 'Adjust the filters on the right.')}
            />
          ) : (
            shown.map((e) => <EvidenceCard key={e.evidence_id} evidence={e} runId={bundle.runId} />)
          )}
        </section>

        <aside>
          <section className="card filter-panel">
            <h3>{t('筛选', 'Filters')}</h3>
            <div className="filter-group">
              <div className="filter-title">{t('引用性质（主分类）', 'Citation type (primary)')}</div>
              {CITATION_ORDER.map((type) => (
                <label className="check" key={type}>
                  <input type="checkbox" checked={types.has(type)} onChange={() => toggleType(type)} />
                  <i
                    className="dot"
                    style={{ background: citationColor(type, theme === 'dark') }}
                    aria-hidden="true"
                  />
                  {lang === 'en' ? CITATION_EN[type] : CITATION_META[type].label}
                </label>
              ))}
            </div>
            <div className="filter-group">
              <div className="filter-title">{t('核查状态', 'Verification')}</div>
              <label className="check">
                <input
                  type="checkbox"
                  checked={onlyPositive}
                  onChange={(e) => updateQuery({ positive: e.target.checked ? '1' : null })}
                />
                {t(`仅看正向类型（${stats.positive}）`, `Positive types only (${stats.positive})`)}
              </label>
            </div>
            <div className="filter-summary">
              {t(
                `正向 ${stats.positive} · 过滤 ${stats.filtered} · 未计入 ${stats.unknown}`,
                `Positive ${stats.positive} · Filtered ${stats.filtered} · Not counted ${stats.unknown}`,
              )}
            </div>
          </section>
        </aside>
      </div>
    </div>
  );
}
