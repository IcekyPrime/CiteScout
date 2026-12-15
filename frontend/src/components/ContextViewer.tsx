import { usePrefs } from '../app/prefs';
import type { EvidenceRecord } from '../data/contract';
import { EmptyState } from './common';

export function ContextViewer({ evidence }: { evidence: EvidenceRecord }) {
  const { t } = usePrefs();

  if (!evidence.citation_context) {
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
          {t('位置：', 'Position: ')}
          {evidence.context_position || t('未定位', 'Not located')}
        </span>
        <span>
          {t('所读版本：', 'Version read: ')}
          {evidence.paper_version || t('未记录', 'Not recorded')}
        </span>
        <span>
          {t('引文回查：', 'Quote check: ')}
          {evidence.quote_verified ? t('通过', 'Passed') : t('未通过', 'Failed')}
        </span>
      </div>
      <div className="source-text">{evidence.citation_context}</div>
    </div>
  );
}
