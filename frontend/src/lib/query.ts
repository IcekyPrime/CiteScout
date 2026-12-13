import type { CitationType } from '../data/contract';
import { CITATION_ORDER } from '../data/derive';

/** 解析数字型查询参数，空值或非法值返回 null */
export function parseNumber(value: string | null): number | null {
  if (!value) return null;
  const n = Number(value);
  return Number.isFinite(n) ? n : null;
}

/** 引用性质查询参数：缺省为全选，none 为全不选，其余为逗号分隔的枚举 */
export function parseCitationTypes(raw: string | null): Set<CitationType> {
  if (!raw) return new Set(CITATION_ORDER);
  if (raw === 'none') return new Set<CitationType>();
  const valid = raw.split(',').filter((x): x is CitationType => (CITATION_ORDER as string[]).includes(x));
  return new Set(valid);
}

/** 将选中集合编码回查询参数，全选与全不选使用可读的缺省值 */
export function citationTypesParam(types: Set<CitationType>): string | null {
  if (types.size === CITATION_ORDER.length) return null;
  if (types.size === 0) return 'none';
  return [...types].join(',');
}
