import { useEffect, useMemo, useRef } from 'react';
import * as echarts from 'echarts/core';
import { GraphChart } from 'echarts/charts';
import { LegendComponent, TooltipComponent } from 'echarts/components';
import { CanvasRenderer } from 'echarts/renderers';
import { usePrefs } from '../app/prefs';
import type { CitationType, RunBundle } from '../data/contract';
import { citationColor, isCounted, verifiedHonors } from '../data/derive';
import { truncate } from '../lib/format';
import { navigate } from '../lib/hashRouter';

echarts.use([GraphChart, TooltipComponent, LegendComponent, CanvasRenderer]);

export interface GraphFilters {
  types: Set<CitationType>;
  onlyPositive: boolean;
  yearFrom: number | null;
  yearTo: number | null;
}

export type GraphSelection =
  | { kind: 'scholar'; id: string }
  | { kind: 'work'; id: string }
  | { kind: 'evidence'; id: string }
  | { kind: 'honor'; id: string }
  | null;

const CATEGORIES = ['学者', '代表作', '被引文献'];

/** 画布颜色跟随主题切换，避免深色模式下节点与标签不可读 */
interface Palette {
  dark: boolean;
  scholar: string;
  work: string;
  edge: string;
  label: string;
  muted: string;
  ring: string;
  tooltipBg: string;
  tooltipLine: string;
}

const LIGHT_PALETTE: Palette = {
  dark: false,
  scholar: '#2C5CC5',
  work: '#0B8F86',
  edge: '#9AA6B8',
  label: '#374151',
  muted: '#5B6572',
  ring: '#FFFFFF',
  tooltipBg: '#FFFFFF',
  tooltipLine: '#E3E7EC',
};

const DARK_PALETTE: Palette = {
  dark: true,
  scholar: '#7AA2FF',
  work: '#6FE3D2',
  edge: '#3A434F',
  label: '#C3CBD6',
  muted: '#9AA5B4',
  ring: '#0F1318',
  tooltipBg: '#1B222B',
  tooltipLine: '#2B323B',
};

interface GNode {
  id: string;
  name: string;
  shortName: string;
  category: number;
  symbolSize: number;
  value: number;
  itemStyle: Record<string, unknown>;
  raw: NonNullable<GraphSelection>;
}

interface GLink {
  source: string;
  target: string;
  lineStyle: Record<string, unknown>;
}

function buildGraph(bundle: RunBundle, filters: GraphFilters, palette: Palette): { nodes: GNode[]; links: GLink[] } {
  const nodes: GNode[] = [];
  const links: GLink[] = [];

  nodes.push({
    id: 'scholar',
    name: bundle.scholar.name,
    shortName: bundle.scholar.name,
    category: 0,
    symbolSize: 46,
    value: bundle.works.length,
    itemStyle: { color: palette.scholar },
    raw: { kind: 'scholar', id: 'scholar' },
  });

  for (const w of bundle.works) {
    nodes.push({
      id: w.paper_id,
      name: w.title,
      shortName: truncate(w.title, 18),
      category: 1,
      symbolSize: 30,
      value: w.citation_count ?? 0,
      itemStyle: { color: palette.work },
      raw: { kind: 'work', id: w.paper_id },
    });
    links.push({ source: 'scholar', target: w.paper_id, lineStyle: { width: 2, color: palette.edge } });
  }

  for (const e of bundle.evidence) {
    if (!filters.types.has(e.citation_type)) continue;
    if (filters.onlyPositive && !isCounted(e)) continue;
    if (filters.yearFrom != null && (e.citing_year == null || e.citing_year < filters.yearFrom)) continue;
    if (filters.yearTo != null && (e.citing_year == null || e.citing_year > filters.yearTo)) continue;

    const color = citationColor(e.citation_type, palette.dark);
    const nid = `ev:${e.evidence_id}`;
    const counted = isCounted(e);
    nodes.push({
      id: nid,
      name: e.citing_title,
      shortName: truncate(e.citing_title, 18),
      category: 2,
      symbolSize: 16,
      value: 1,
      itemStyle: {
        color,
        borderColor: counted ? color : palette.ring,
        borderWidth: counted ? 2 : 1,
        borderType: counted ? 'solid' : 'dashed',
      },
      raw: { kind: 'evidence', id: e.evidence_id },
    });
    for (const { id, record } of verifiedHonors(e)) {
      const person = `honor:${id}`;
      nodes.push({ id: person, name: record.name, shortName: record.name, category: 3,
        symbolSize: 20, value: 1, itemStyle: { color: palette.dark ? '#D3A7F2' : '#824CA4' }, raw: { kind: 'honor', id } });
      links.push({ source: nid, target: person, lineStyle: { width: 1, color: palette.edge } });
    }
    links.push({
      source: e.target_paper_id,
      target: nid,
      lineStyle: {
        width: 1,
        color,
        type: e.verification_status === 'VERIFIED_FULLTEXT' ? 'solid' : 'dashed',
      },
    });
  }

  return { nodes, links };
}

function tooltipHtml(data: { name?: string; raw?: { kind: string } }, palette: Palette, lang: 'zh' | 'en'): string {
  if (!data?.name) return '';
  const kindLabel: Record<string, string> =
    lang === 'en'
      ? { scholar: 'Target scholar', work: 'Representative work', evidence: 'Citing paper', honor: 'Verified citing author' }
      : { scholar: '目标学者', work: '代表作', evidence: '被引文献', honor: '已核验引用者' };
  const kind = data.raw?.kind ?? '';
  const hint =
    lang === 'en'
      ? 'Click for details · double-click a citing paper to open evidence'
      : '单击查看详情 · 双击被引文献打开证据页';
  return `<div style="max-width:320px;white-space:normal;line-height:1.5">
    <div style="color:${palette.muted};font-size:12px;margin-bottom:4px">${kindLabel[kind] ?? ''}</div>
    <div style="font-weight:600">${echarts.format.encodeHTML(data.name)}</div>
    <div style="color:${palette.muted};font-size:12px;margin-top:6px">${hint}</div>
  </div>`;
}

export function GraphCanvas({
  bundle,
  filters,
  onSelect,
}: {
  bundle: RunBundle;
  filters: GraphFilters;
  onSelect: (s: GraphSelection) => void;
}) {
  const { theme, lang } = usePrefs();
  const palette = theme === 'dark' ? DARK_PALETTE : LIGHT_PALETTE;
  const elRef = useRef<HTMLDivElement>(null);
  const chartRef = useRef<ReturnType<typeof echarts.init> | null>(null);
  const selectRef = useRef(onSelect);
  selectRef.current = onSelect;

  const { nodes, links } = useMemo(() => buildGraph(bundle, filters, palette), [bundle, filters, palette]);

  const categories = lang === 'en' ? ['Scholar', 'Works', 'Citing papers'] : [...CATEGORIES];
  if (nodes.some((node) => node.category === 3)) categories.push(lang === 'en' ? 'Verified citing authors' : '已核验引用者');

  const option = useMemo(
    () => ({
      backgroundColor: 'transparent',
      tooltip: {
        trigger: 'item',
        confine: true,
        backgroundColor: palette.tooltipBg,
        borderColor: palette.tooltipLine,
        textStyle: { color: palette.label, fontSize: 12 },
        formatter: (p: unknown) => {
          const data = (p as { data?: { name?: string; raw?: { kind: string } } }).data;
          return data ? tooltipHtml(data, palette, lang) : '';
        },
      },
      legend: {
        data: categories,
        bottom: 4,
        icon: 'circle',
        itemWidth: 10,
        itemHeight: 10,
        textStyle: { color: palette.muted, fontSize: 12 },
      },
      series: [
        {
          type: 'graph',
          layout: 'force',
          roam: true,
          draggable: true,
          categories: categories.map((name) => ({ name })),
          data: nodes,
          links,
          force: { repulsion: 360, edgeLength: 110, gravity: 0.12, layoutAnimation: true },
          label: {
            show: true,
            position: 'right',
            fontSize: 11,
            color: palette.label,
            formatter: (p: unknown) => (p as { data?: { shortName?: string } }).data?.shortName ?? '',
          },
          labelLayout: { hideOverlap: true },
          lineStyle: { opacity: 0.75, curveness: 0.06 },
          emphasis: { focus: 'adjacency', lineStyle: { width: 2 } },
          itemStyle: { borderColor: palette.ring, borderWidth: 1 },
          selectedMode: 'single',
        },
      ],
    }),
    [nodes, links, palette, categories, lang],
  );

  useEffect(() => {
    if (!elRef.current) return;
    const chart = echarts.init(elRef.current);
    chartRef.current = chart;
    const ro = new ResizeObserver(() => chart.resize());
    ro.observe(elRef.current);

    chart.on('click', (params: unknown) => {
      const raw = (params as { data?: { raw?: GraphSelection } }).data?.raw;
      if (raw) selectRef.current(raw);
    });
    chart.on('dblclick', (params: unknown) => {
      const raw = (params as { data?: { raw?: { kind: string; id: string } } }).data?.raw;
      if (raw?.kind === 'evidence' && bundle) {
        navigate(`/run/${bundle.runId}/evidence/${raw.id}`);
      }
    });

    return () => {
      ro.disconnect();
      chart.dispose();
      chartRef.current = null;
    };
  }, [bundle]);

  useEffect(() => {
    chartRef.current?.setOption(option, true);
  }, [option]);

  return (
    <div
      className="graph-canvas"
      ref={elRef}
      role="img"
      aria-label={`引用关系图：${bundle.works.length} 篇代表作、${bundle.evidence.length} 条被引文献。单击节点可在右侧查看详情，完整列表见总览页的代表作卡片。`}
    />
  );
}
