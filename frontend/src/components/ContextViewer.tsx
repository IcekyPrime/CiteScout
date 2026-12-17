import { usePrefs } from '../app/prefs';
import type { EvidenceRecord } from '../data/contract';
import { verifiedPageLink } from '../data/derive';
import { EmptyState, ExternalLink } from './common';

export function ContextViewer({ evidence }: { evidence: EvidenceRecord }) {
  const { t } = usePrefs();

  const quote = evidence.quote_verified && evidence.verified_quote?.trim();
  const page = verifiedPageLink(evidence);
  const context = (evidence.citation_context || '').normalize('NFC');
  const pattern = quote && quote.normalize('NFC').split(/\s+/).map(word => word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('\\s+');
  const match = pattern ? new RegExp(pattern, 'u').exec(context) : null;
  if (!evidence.citation_context && !quote) {
    return (
      <EmptyState
        title={t('未取得该文献正文', 'Full text unavailable')}
        hint={
          evidence.verification_status === 'FULLTEXT_UNAVAILABLE'
            ? t(
                '全文不可得，系统已依次尝试 ACL Anthology、arXiv、开放获取与 Unpaywall；该证据按“用途未知”处理。',
                'No full text was obtainable after trying ACL Anthology, arXiv, open access and Unpaywall. This evidence is treated as unknown.',
              )
            : t(
                '该证据没有可展示的引用上下文，请查看核查状态与判断依据。',
                'This evidence has no citation context; check the verification status and rationale.',
              )
        }
      />
    );
  }

  return (
    <div className="source-viewer">
      <div className="source-meta">
        <span>
          {t('位置', 'Position')}：{evidence.context_position || t('未定位', 'Not located')}
        </span>
        <span>
          {t('所读版本', 'Version read')}：{evidence.paper_version || t('未记录', 'Not recorded')}
        </span>
        <span>
          {t('引文回查', 'Quote check')}：{evidence.quote_verified ? t('通过', 'Passed') : t('未通过', 'Failed')}
        </span>
      </div>
      {quote && <div className="source-text">
        <strong>{t('已核验短引', 'Verified excerpt')}</strong>
        <blockquote>{quote}</blockquote>
        {page ? <ExternalLink href={page.url}>{t(`打开所读 PDF 第 ${page.page} 页`, `Open source PDF at page ${page.page}`)}</ExternalLink>
          : <ExternalLink href={/^https?:\/\//i.test(evidence.source_url) ? evidence.source_url : undefined}>{t('查看原文', 'Open source')}</ExternalLink>}
      </div>}
      {context && <div className="source-text">{match ? <>{context.slice(0, match.index)}<mark>{match[0]}</mark>{context.slice(match.index + match[0].length)}</> : context}</div>}
      {!page && <p className="small muted">{t('无法确认所读版本的准确页码；请使用普通原文链接。', 'An exact page in the version read could not be confirmed; use the regular source link.')}</p>}
    </div>
  );
}
