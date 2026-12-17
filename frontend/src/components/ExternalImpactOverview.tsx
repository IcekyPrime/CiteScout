import { usePrefs } from '../app/prefs';
import type { GitHubImpact, HuggingFaceImpact, RunBundle } from '../data/contract';
import { Link } from '../lib/hashRouter';
import { Banner, ExternalLink, SectionTitle } from './common';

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
  no_match: ['有界检索未命中', 'No match'],
  partial: ['检索未完成', 'Incomplete'],
  not_checked: ['未调查', 'Not checked'],
  rate_limited: ['请求受限', 'Rate limited'],
  unavailable: ['数据源不可用', 'Unavailable'],
};

const GH_RELATION: Record<string, [string, string]> = {
  mention: ['提及论文', 'Mention'],
  fork: ['派生仓库', 'Fork'],
  official_claim: ['自述官方实现', 'Official claim'],
  reuse_claim: ['自述复用', 'Reuse claim'],
};

const HF_RELATION: Record<string, [string, string]> = {
  asset: ['平台资产', 'Asset'],
  derivative: ['派生或微调', 'Derivative'],
  demo: ['演示空间', 'Demo'],
  mention: ['提及', 'Mention'],
};

const HF_KIND: Record<string, [string, string]> = {
  models: ['模型', 'Model'],
  datasets: ['数据集', 'Dataset'],
  spaces: ['空间', 'Space'],
};

function fmt(value: number | null | undefined) {
  if (value === null || value === undefined) return '—';
  return new Intl.NumberFormat('en-US').format(value);
}

export function ExternalImpactOverview({ bundle }: { bundle: RunBundle }) {
  const { t } = usePrefs();
  const hasAny = bundle.works.some((work) => work.github_impact || work.external_impact);
  const status = (value?: string) => {
    if (!value) return t('未记录', 'Not recorded');
    const label = EXT_STATUS[value];
    return label ? t(label[0], label[1]) : value;
  };

  return (
    <section>
      <SectionTitle
        extra={
          <span className="muted small">
            {t('GitHub · Hugging Face · 技术社区 · 产业界', 'GitHub · Hugging Face · community · industry')}
          </span>
        }
      >
        {t('引用之外的影响线索', 'Impact beyond citations')}
      </SectionTitle>
      {!hasAny ? (
        <Banner tone="info">
          {t(
            '本次归档没有记录 GitHub、Hugging Face、技术社区或产业界引用线索；未记录不代表不存在，可在更新后的运行中查看。',
            'This archive has no GitHub, Hugging Face, community or industry-linked citation clues. Not recorded does not mean absent; rerun with external impact enabled.',
          )}
        </Banner>
      ) : (
        <>
          <p className="muted small impact-lead">
            {t(
              '星标、下载、社区提及和企业机构署名只作有界线索，不等同于独立采用、正面评价或产业落地，也不计入论文引用的正向证据。',
              'Stars, downloads, community mentions and company affiliations are bounded clues only; they are not independent adoption, positive assessment or industrial deployment, and do not count as positive citation evidence.',
            )}
          </p>
          <div className="impact-grid">
            {bundle.works.map((work) => {
              const gh: GitHubImpact | undefined | null = work.github_impact;
              const ext = work.external_impact;
              const hf: HuggingFaceImpact | undefined = ext?.huggingface;
              const hn = ext?.community;
              const ind = ext?.industry;
              const detailPath = `/run/${bundle.runId}/paper/${work.paper_id}`;
              return (
                <article className="card impact-card" key={work.paper_id}>
                  <div className="impact-card-head">
                    <Link to={detailPath} className="impact-work-title">
                      {work.title}
                    </Link>
                    <Link to={detailPath} className="impact-detail-link">
                      {t('查看代表作详情 →', 'View work detail →')}
                    </Link>
                  </div>

                  {!gh && !ext ? (
                    <p className="muted impact-empty">
                      {t('该代表作归档没有记录引用外影响调查。', 'No external impact investigation is recorded for this work.')}
                    </p>
                  ) : (
                    <div className="impact-panels">
                      <section className="impact-panel">
                        <h4>
                          GitHub <span className="impact-status">{status(gh?.status)}</span>
                        </h4>
                        {gh ? (
                          <>
                            <div className="impact-meta">
                              <span className="stat">{t(`仓库 ${gh.repositories?.length ?? 0}`, `${gh.repositories?.length ?? 0} repos`)}</span>
                              <span className="stat">{t(`最低星数 ${gh.min_stars ?? '—'}`, `min stars ${gh.min_stars ?? '—'}`)}</span>
                            </div>
                            {gh.repositories?.length ? (
                              gh.repositories.slice(0, 2).map((repo) => {
                                const rel = GH_RELATION[repo.relationship];
                                return (
                                  <div className="impact-item" key={repo.full_name}>
                                    <div className="impact-item-title">
                                      <ExternalLink href={safeHostUrl(repo.url, ['github.com'])} empty={repo.full_name}>
                                        {repo.full_name}
                                      </ExternalLink>
                                    </div>
                                    <div className="impact-item-meta">
                                      {fmt(repo.stars)} ★ · {rel ? t(rel[0], rel[1]) : repo.relationship}
                                    </div>
                                  </div>
                                );
                              })
                            ) : (
                              <p className="impact-empty">{t('本次有界检索未命中仓库。', 'No repository matched in this bounded search.')}</p>
                            )}
                          </>
                        ) : (
                          <p className="impact-empty">{t('未记录 GitHub 调查。', 'No GitHub investigation recorded.')}</p>
                        )}
                      </section>

                      <section className="impact-panel">
                        <h4>
                          Hugging Face <span className="impact-status">{status(hf?.status)}</span>
                        </h4>
                        {hf ? (
                          <>
                            <div className="impact-meta">
                              <span className="stat">{t(`模型 ${hf.summary.models}`, `models ${hf.summary.models}`)}</span>
                              <span className="stat">{t(`数据集 ${hf.summary.datasets}`, `datasets ${hf.summary.datasets}`)}</span>
                              <span className="stat">{t(`空间 ${hf.summary.spaces}`, `spaces ${hf.summary.spaces}`)}</span>
                              <span className="stat">{t(`下载 ${fmt(hf.summary.downloads)}`, `downloads ${fmt(hf.summary.downloads)}`)}</span>
                              <span className="stat">{t(`点赞 ${fmt(hf.summary.likes)}`, `likes ${fmt(hf.summary.likes)}`)}</span>
                              {hf.summary.derivatives ? (
                                <span className="stat">{t(`派生 ${hf.summary.derivatives}`, `derivatives ${hf.summary.derivatives}`)}</span>
                              ) : null}
                            </div>
                            {hf.assets?.length ? (
                              hf.assets.slice(0, 3).map((asset) => {
                                const rel = HF_RELATION[asset.relation];
                                const kind = HF_KIND[asset.kind];
                                const label = `${kind ? t(kind[0], kind[1]) : asset.kind} · ${asset.id}`;
                                return (
                                  <div className="impact-item" key={`${asset.kind}:${asset.id}`}>
                                    <div className="impact-item-title">
                                      <ExternalLink href={safeHostUrl(asset.url, ['huggingface.co'])} empty={label}>
                                        {label}
                                      </ExternalLink>
                                    </div>
                                    <div className="impact-item-meta">
                                      {t('下载', 'Downloads')} {fmt(asset.downloads)} · {t('点赞', 'Likes')} {fmt(asset.likes)} ·{' '}
                                      {rel ? t(rel[0], rel[1]) : asset.relation}
                                    </div>
                                  </div>
                                );
                              })
                            ) : (
                              <p className="impact-empty">{t('本次有界检索未命中匹配资产。', 'No matching asset in this bounded search.')}</p>
                            )}
                            <p className="impact-foot">
                              {t('检索端点', 'Endpoint')}：{hf.endpoint ? hf.endpoint.replace(/^https?:\/\//, '') : '—'}
                            </p>
                          </>
                        ) : (
                          <p className="impact-empty">{t('未记录 Hugging Face 调查。', 'No Hugging Face investigation recorded.')}</p>
                        )}
                      </section>

                      <section className="impact-panel">
                        <h4>
                          Hacker News <span className="impact-status">{status(hn?.status)}</span>
                        </h4>
                        {hn ? (
                          <>
                            <div className="impact-meta">
                              <span className="stat">{t(`帖子 ${hn.summary.stories}`, `stories ${hn.summary.stories}`)}</span>
                              <span className="stat">{t(`评论 ${hn.summary.comments}`, `comments ${hn.summary.comments}`)}</span>
                              <span className="stat">{t(`点数 ${hn.summary.points}`, `points ${hn.summary.points}`)}</span>
                            </div>
                            {hn.stories?.length ? (
                              hn.stories.slice(0, 2).map((story) => (
                                <div className="impact-item" key={story.id}>
                                  <div className="impact-item-title">
                                    <ExternalLink
                                      href={safeHostUrl(story.hn_url, ['news.ycombinator.com'])}
                                      empty={story.title}
                                    >
                                      {story.title}
                                    </ExternalLink>
                                  </div>
                                  <div className="impact-item-meta">
                                    {story.points} points · {story.num_comments} comments
                                  </div>
                                </div>
                              ))
                            ) : (
                              <p className="impact-empty">{t('本次有界检索未命中帖子或评论。', 'No story or comment matched in this bounded search.')}</p>
                            )}
                          </>
                        ) : (
                          <p className="impact-empty">{t('未记录技术社区调查。', 'No community investigation recorded.')}</p>
                        )}
                      </section>

                      <section className="impact-panel">
                        <h4>
                          OpenAlex 产业界引用线索 <span className="impact-status">{status(ind?.status)}</span>
                        </h4>
                        {ind ? (
                          <>
                            <div className="impact-meta">
                              <span className="stat">
                                {t('企业机构署名', 'Company-affiliated')} {ind.company_papers}/{ind.citing_checked}
                              </span>
                              <span className="stat">{t('占比', 'Share')} {(ind.company_share * 100).toFixed(1)}%</span>
                              <span className="stat">{t('报告被引', 'Total citing')} {fmt(ind.citing_total)}</span>
                            </div>
                            {ind.companies?.length ? (
                              <div className="impact-companies">
                                {ind.companies.slice(0, 4).map((company) => (
                                  <span className="chip" key={company.name}>
                                    {company.name} · {company.papers}
                                  </span>
                                ))}
                              </div>
                            ) : (
                              <p className="impact-empty">{t('本次检查的引用论文未见企业机构署名。', 'No company affiliation in the checked citing papers.')}</p>
                            )}
                          </>
                        ) : (
                          <p className="impact-empty">{t('未记录产业界引用线索。', 'No industry-linked citation clues recorded.')}</p>
                        )}
                      </section>
                    </div>
                  )}
                </article>
              );
            })}
          </div>
        </>
      )}
    </section>
  );
}
