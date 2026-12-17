import { usePrefs } from '../app/prefs';
import { useToast } from '../app/toast';
import type { RunBundle } from '../data/contract';
import { downloadCsv, evidencesToCsv } from '../lib/csv';
import { downloadUrl } from '../lib/download';
import { useRoute } from '../lib/hashRouter';

const TITLES: Record<string, [string, string]> = {
  home: ['学者引用调研', 'Scholar citation audit'],
  new: ['新建调研', 'New research'],
  overview: ['调研总览', 'Overview'],
  graph: ['引用者关系图谱', 'Citation graph'],
  decisions: ['Agent 决策轨迹', 'Agent decisions'],
  evidence: ['证据溯源', 'Evidence trace'],
  paper: ['代表作详情', 'Paper detail'],
  settings: ['模型与 API 配置', 'Model & API settings'],
};

export function TopBar({ bundle }: { bundle?: RunBundle | null }) {
  const route = useRoute();
  const { t } = usePrefs();
  const { notify } = useToast();
  const title = TITLES[route.name] ?? ['学者引用调研', 'Scholar citation audit'];

  const onExport = () => {
    if (!bundle) return;
    downloadCsv(`evidence_${bundle.runId}.csv`, evidencesToCsv(bundle.evidence));
    notify(t('已导出证据表', 'Evidence table exported'));
  };

  const onDownloadReport = async () => {
    if (!bundle) return;
    const ok = await downloadUrl(bundle.reportUrl, `report_${bundle.runId}.html`);
    if (ok) {
      notify(t('系统报告已开始下载', 'Report download started'));
      return;
    }
    notify(t('下载失败，已在新标签打开', 'Download failed, opened in a new tab'));
    window.open(bundle.reportUrl, '_blank', 'noopener');
  };

  const copyRunId = async () => {
    if (!bundle) return;
    try {
      await navigator.clipboard.writeText(bundle.runId);
      notify(t('已复制 run_id', 'run_id copied'));
    } catch {
      notify(t('复制失败，请手动选择', 'Copy failed, select manually'));
    }
  };

  return (
    <header className="topbar">
      <div className="topbar-inner">
        <div className="page-heading">
          <h1 className="page-title">{t(title[0], title[1])}</h1>
        </div>

        {bundle ? (
          <div className="top-actions">
            <button className="btn" type="button" onClick={onDownloadReport}>
              {t('下载原始报告', 'Download original report')}
            </button>
            <button className="btn btn-ghost" type="button" onClick={onExport}>
              {t('导出证据表', 'Export CSV')}
            </button>
          </div>
        ) : null}
      </div>

      {bundle ? (
        <div className="meta-strip">
          <span className="chip chip-strong">
            {bundle.scholar.name}
            {bundle.scholar.english_name ? ` (${bundle.scholar.english_name})` : ''} ·{' '}
            {bundle.scholar.institution || t('机构未提供', 'Institution not provided')}
          </span>
          <button
            type="button"
            className="chip chip-action"
            onClick={copyRunId}
            title={t('复制 run_id', 'Copy run_id')}
            aria-label={t(`复制 run_id：${bundle.runId}`, `Copy run_id: ${bundle.runId}`)}
          >
            {bundle.runId}
            <span aria-hidden="true">⧉</span>
          </button>
        </div>
      ) : null}
    </header>
  );
}
