import type { ReactNode } from 'react';
import { usePrefs } from '../app/prefs';
import { useToast } from '../app/toast';
import type { CitationType, EvidenceRecord, VerificationStatus } from '../data/contract';
import {
  CITATION_EN,
  CITATION_META,
  VERIFICATION_EN,
  VERIFICATION_META,
  citationColor,
  evidenceGroup,
  isCounted,
  type EvidenceGroup,
} from '../data/derive';

export function SectionTitle({ children, extra }: { children: ReactNode; extra?: ReactNode }) {
  return (
    <div className="section-title">
      <h2>{children}</h2>
      {extra ? <div className="section-extra">{extra}</div> : null}
    </div>
  );
}

export function Chip({ children }: { children: ReactNode }) {
  return <span className="chip">{children}</span>;
}

export function KV({ label, children }: { label: string; children: ReactNode }) {
  return (
    <div className="kv">
      <dt>{label}</dt>
      <dd>{children}</dd>
    </div>
  );
}

export function Muted({ children }: { children: ReactNode }) {
  return <span className="muted">{children}</span>;
}

export function CitationTag({ type, muted }: { type: CitationType; muted?: boolean }) {
  const { lang, theme } = usePrefs();
  const meta = CITATION_META[type] ?? CITATION_META.UNKNOWN;
  const label = lang === 'en' ? (CITATION_EN[type] ?? CITATION_EN.UNKNOWN) : meta.label;
  const color = citationColor(type, theme === 'dark');
  return (
    <span
      className={`tag ${muted ? 'tag-muted' : ''}`}
      style={{ color, borderColor: color }}
      title={type}
    >
      <i className="dot" style={{ background: color }} aria-hidden="true" />
      {label}
    </span>
  );
}

export function CitationTags({ types }: { types: CitationType[] }) {
  const list = types && types.length ? types : (['UNKNOWN'] as CitationType[]);
  return (
    <span className="tag-row">
      {list.map((t) => (
        <CitationTag key={t} type={t} />
      ))}
    </span>
  );
}

export function VerificationPill({ status }: { status: VerificationStatus }) {
  const { lang } = usePrefs();
  const meta = VERIFICATION_META[status] ?? VERIFICATION_META.NOT_CHECKED;
  const label = lang === 'en' ? (VERIFICATION_EN[status] ?? VERIFICATION_EN.NOT_CHECKED) : meta.label;
  return <span className={`pill pill-${meta.tone}`}>{label}</span>;
}

export function EvidencePills({ evidence }: { evidence: EvidenceRecord }) {
  const { t } = usePrefs();
  const group = evidenceGroup(evidence);
  const groupLabel: Record<EvidenceGroup, string> = {
    positive: t('已计入', 'Counted'),
    filtered: t('已过滤', 'Filtered'),
    unknown: t('未计入', 'Not counted'),
  };
  return (
    <span className="pills">
      <VerificationPill status={evidence.verification_status} />
      <span className={`pill pill-group-${group}`}>{groupLabel[group]}</span>
    </span>
  );
}

export function CountedFlag({ evidence }: { evidence: EvidenceRecord }) {
  const { t } = usePrefs();
  return isCounted(evidence) ? (
    <span className="pill pill-counted">{t('正向证据', 'Positive evidence')}</span>
  ) : (
    <span className="pill">{t('未计入正向', 'Not counted as positive')}</span>
  );
}

export function ExternalLink({
  href,
  children,
  empty,
}: {
  href?: string | null;
  children?: ReactNode;
  empty?: string;
}) {
  const { t } = usePrefs();
  if (!href) return <Muted>{empty ?? t('未提供', 'Not provided')}</Muted>;
  return (
    <a href={href} target="_blank" rel="noopener noreferrer" className="ext-link">
      {children ?? href}
    </a>
  );
}

export function Banner({ tone = 'warn', children }: { tone?: 'warn' | 'info' | 'error'; children: ReactNode }) {
  const isError = tone === 'error';
  return (
    <div className={`banner banner-${tone}`} role={isError ? 'alert' : 'status'} aria-live={isError ? 'assertive' : 'polite'}>
      {children}
    </div>
  );
}

export function EmptyState({ title, hint, cta }: { title: string; hint?: ReactNode; cta?: ReactNode }) {
  return (
    <div className="empty">
      <div className="empty-title">{title}</div>
      {hint ? <div className="empty-hint">{hint}</div> : null}
      {cta ? <div className="empty-cta">{cta}</div> : null}
    </div>
  );
}

export function CopyId({ value, label }: { value: string; label?: string }) {
  const { t } = usePrefs();
  const { notify } = useToast();

  const copy = async () => {
    try {
      await navigator.clipboard?.writeText(value);
      notify(t('已复制到剪贴板', 'Copied to clipboard'));
    } catch {
      notify(t('复制失败，请手动选择', 'Copy failed, select manually'));
    }
  };

  return (
    <span className="copy-id">
      <code>{value}</code>
      <button type="button" className="copy-btn" onClick={copy}>
        {label ?? t('复制', 'Copy')}
      </button>
    </span>
  );
}
