from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from backend.agent.trace import TraceWriter
from backend.config import settings
from backend.providers import ACLAnthology, Acemap, Arxiv, Crossref, HttpClient, OpenAlex, SemanticScholar
from backend.schemas import (
    CitationCandidate,
    Evidence,
    RepresentativeWork,
    ResearchRequest,
    RunResult,
)
from backend.services.citations import find_citations
from backend.services.classify import LLMClient, classify_citation
from backend.services.coverage import build_coverage
from backend.services.fulltext import acquire_fulltext
from backend.services.honors import Honors
from backend.services.identity import resolve_scholar
from backend.services.locate import locate_context
from backend.services.registry import Registry
from backend.services.report import render_reports
from backend.services.works import select_representative_works
from backend.utils import now_iso, run_stamp, short_hash, write_json, write_jsonl

POSITIVE = {"METHOD_ADOPTION", "METHOD_EXTENSION", "POSITIVE_ASSESSMENT"}


def _fallback_works_from_s2(scholar_name: str, author_id: str, s2: SemanticScholar, request: ResearchRequest) -> list[RepresentativeWork]:
    rows = s2.author_papers(author_id, limit=200)
    works = []
    for raw in rows:
        p = SemanticScholar.to_paper(raw)
        if not p["title"]:
            continue
        year = p.get("year") or 0
        if year < request.scope.year_from or year > request.scope.year_to:
            continue
        works.append(
            RepresentativeWork(
                **p,
                selection_reasons=[f"Semantic Scholar 作者记录；被引 {p.get('citation_count') or 0} 次"],
                candidate_count=0,
            )
        )
    works.sort(key=lambda w: w.citation_count or -1, reverse=True)
    return works[: request.scope.max_representative_works]


def _write_evidence_csv(path: Path, evidence: list[Evidence]) -> None:
    fields = [
        "evidence_id", "target_paper_id", "target_title", "citing_paper_id", "citing_title",
        "citing_authors", "citing_year", "citation_type", "citation_types", "stance",
        "citation_context", "context_position", "source_url", "paper_version",
        "author_honor_evidence", "verification_status", "quote_verified", "confidence",
        "decision_note", "llm_reasoning",
    ]
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for e in evidence:
            row = e.model_dump(mode="json")
            row["citing_authors"] = "; ".join(row.get("citing_authors") or [])
            row["citation_types"] = "; ".join(row.get("citation_types") or [])
            row["author_honor_evidence"] = "; ".join(row.get("author_honor_evidence") or [])
            writer.writerow({k: row.get(k, "") for k in fields})


def run_research(request: ResearchRequest, run_id: str | None = None) -> RunResult:
    run_id = run_id or f"run_{run_stamp()}_{short_hash(request.target.name, 6)}"
    out_dir = settings.outputs_dir / run_id
    out_dir.mkdir(parents=True, exist_ok=True)

    write_json(out_dir / "input.json", request)
    trace = TraceWriter(run_id, out_dir / "trace.jsonl")
    trace.add("START", result=f"run_id={run_id}", rationale="接收调研输入，开始执行。")

    http = HttpClient()
    s2 = SemanticScholar(http)
    openalex = OpenAlex(http)
    crossref = Crossref(http)
    arxiv = Arxiv(http)
    acl = ACLAnthology(http)
    acemap = Acemap(http)
    honors = Honors()
    llm = LLMClient()
    registry = Registry()

    acemap_status = acemap.probe()
    trace.add(
        "PROBE_SOURCE",
        action="PROBE_AVAILABILITY",
        trigger="Acemap 数据源可用性检查",
        tool="acemap.probe",
        result=f"available={acemap_status.get('available')}；{acemap_status.get('reason', '')}",
        rationale="Acemap 无稳定公开 REST API；只保留可用性探测与失败记录，不将其作为引用证据来源。",
    )

    notes: list[str] = []
    evidence: list[Evidence] = []
    citation_meta: list[dict] = []
    failed_sources: Counter = Counter()
    work_stats: dict[str, dict] = {}
    fulltext_stats = {"attempted": 0, "obtained": 0, "parsed": 0}

    resolution = resolve_scholar(request.target, registry, s2, openalex)
    institution = resolution.get("institution") or {}
    trace.add(
        "RESOLVE_SCHOLAR",
        action="USE_REGISTRY" if resolution["entry"] else "FALLBACK_SEARCH",
        trigger=f"输入学者：{request.target.name}；机构：{request.target.institution or '未提供'}",
        tool=resolution["method"],
        result=(
            f"{resolution['status']}；机构归一化为 {institution.get('canonical') or '未识别'}"
            f"（{institution.get('method') or 'none'}，{institution.get('score') or 0}）"
        ),
        rationale="优先使用课程学者库；未命中时回退到 OpenAlex / Semantic Scholar 候选，并用机构别名与相似度排序。",
        state_before="unresolved",
        state_after=resolution["status"],
    )

    entry = resolution["entry"]
    scholar_info = dict(entry) if entry else {"name": request.target.name, "english_name": request.target.name}
    scholar_info["institution_resolution"] = institution

    if entry:
        entry["_seed_papers"] = registry.seed_papers(entry)
        works, selection_notes = select_representative_works(entry, request, s2)
        notes.extend(selection_notes)
    else:
        entry = dict(scholar_info)
        entry["_seed_papers"] = []
        works = []
        for cand in resolution["candidates"]:
            if cand.get("source") == "semanticscholar" and cand.get("author_id"):
                try:
                    works = _fallback_works_from_s2(request.target.name, cand["author_id"], s2, request)
                    if works:
                        break
                except Exception as exc:
                    notes.append(f"回退检索失败：{exc}")
        notes.append("未命中课程学者库，使用 Semantic Scholar 作者记录作为论文清单，消歧置信度较低。")

    scholar_info = {k: v for k, v in scholar_info.items() if not k.startswith("_")}
    trace.add(
        "SELECT_WORKS",
        action="SELECT_TOP_N",
        trigger=f"时间范围 {request.scope.year_from}-{request.scope.year_to}",
        tool="xlance_seed+semanticscholar",
        result=f"选中 {len(works)} 篇代表作",
        rationale="被引次数优先，结合会议层级、年份、署名位置与方向相关性进行透明筛选。",
        state_before="0",
        state_after=str(len(works)),
    )

    ev_counter = 0
    all_candidates: list[CitationCandidate] = []
    for work in works:
        candidates, meta = find_citations(work, request.scope, s2, honors, openalex=openalex)
        all_candidates.extend(candidates)
        citation_meta.append(meta)
        work.candidate_count = len(candidates)
        trace.add(
            "TRACK_CITATIONS",
            action="QUERY_CITATIONS",
            target_id=work.paper_id,
            trigger=f"目标论文：{work.title}",
            tool="semanticscholar+openalex",
            result=(
                f"来源 {meta.get('source_counts', {})}；原始 {meta.get('raw_count', 0)} 条，"
                f"去重后 {meta.get('deduped', 0)} 条，选中 {len(candidates)} 条"
            ),
            rationale="按年份过滤、DOI/arXiv/标题去重，并优先选择有开放全文与知名引用者的候选。",
        )

        stats = {"fulltext_obtained": 0}
        for cand in candidates:
            fulltext_stats["attempted"] += 1
            ft = acquire_fulltext(cand, http)
            if not ft.ok:
                for att in ft.attempts:
                    if not att.get("ok"):
                        failed_sources[att.get("source", "unknown")] += 1
                trace.add(
                    "ACQUIRE_FULLTEXT",
                    action="SEARCH_ALTERNATIVE_VERSION",
                    target_id=cand.paper_id,
                    trigger=f"全文获取失败：{cand.title}",
                    tool="fulltext",
                    tool_args={"attempts": [a.get("url") for a in ft.attempts]},
                    result="FAILED",
                    rationale="已依次尝试 ACL Anthology、arXiv、开放获取与 Unpaywall；仍不可得则标记未知，不臆测用途。",
                    state_before="no_fulltext",
                    state_after="FULLTEXT_UNAVAILABLE",
                )
                ev_counter += 1
                evidence.append(
                    Evidence(
                        evidence_id=f"E{ev_counter:02d}",
                        target_paper_id=work.paper_id,
                        target_title=work.title,
                        citing_paper_id=cand.paper_id,
                        citing_title=cand.title,
                        citing_authors=cand.authors,
                        citing_year=cand.year,
                        source_url="",
                        paper_version="",
                        citation_type="UNKNOWN",
                        citation_types=["UNKNOWN"],
                        stance="UNCLEAR",
                        verification_status="FULLTEXT_UNAVAILABLE",
                        quote_verified=False,
                        confidence=0.0,
                        decision_note="未取得可解析全文，引用用途未知，不计入正向证据。",
                    )
                )
                continue

            fulltext_stats["obtained"] += 1
            fulltext_stats["parsed"] += 1
            stats["fulltext_obtained"] += 1

            loc = locate_context(ft.pages, work.title, work.authors, work.year)
            if not loc["context"]:
                trace.add(
                    "LOCATE_CONTEXT",
                    action="STOP_FOR_THIS_PAPER",
                    target_id=cand.paper_id,
                    trigger="正文中未定位到目标论文的引用语境",
                    tool="locate",
                    result="context_not_found",
                    rationale="无法定位语境时不强行分类，标记未知。",
                    state_before="fulltext_ready",
                    state_after="UNKNOWN",
                )
                ev_counter += 1
                evidence.append(
                    Evidence(
                        evidence_id=f"E{ev_counter:02d}",
                        target_paper_id=work.paper_id,
                        target_title=work.title,
                        citing_paper_id=cand.paper_id,
                        citing_title=cand.title,
                        citing_authors=cand.authors,
                        citing_year=cand.year,
                        source_url=ft.source_url,
                        paper_version=ft.version,
                        citation_type="UNKNOWN",
                        citation_types=["UNKNOWN"],
                        stance="UNCLEAR",
                        verification_status="VERIFIED_FULLTEXT",
                        quote_verified=False,
                        confidence=0.0,
                        decision_note="已取得全文，但未能定位到明确引用语境，标记未知。",
                    )
                )
                continue

            context = loc["context"]
            expanded = loc["context_expanded"]
            if len(context) < 220 and len(expanded) > len(context):
                trace.add(
                    "LOCATE_CONTEXT",
                    action="EXPAND_CONTEXT",
                    target_id=cand.paper_id,
                    trigger=f"引用上下文过短（{len(context)} 字符）",
                    tool="locate",
                    result=f"扩展至 {len(expanded)} 字符",
                    rationale="上下文不足以判断引用性质，扩大前后文再分类。",
                    state_before="short_context",
                    state_after="expanded_context",
                )
                context = expanded

            cls = classify_citation(
                target=work.model_dump(mode="json"),
                citing=cand.model_dump(mode="json"),
                context=context,
                expanded_context=expanded,
                llm=llm,
            )

            if cls.get("decision_note") and "规则修正" in cls["decision_note"]:
                trace.add(
                    "CLASSIFY",
                    action="RECLASSIFY",
                    target_id=cand.paper_id,
                    trigger=cls["decision_note"],
                    tool="rule_guard",
                    result=cls["citation_type"],
                    rationale="模型初判与原文证据冲突，按规则修正引用性质。",
                    state_before="METHOD_ADOPTION",
                    state_after=cls["citation_type"],
                )

            notable, honor_evidence = honors.check(cand.authors)
            if notable:
                trace.add(
                    "VERIFY_AUTHOR",
                    action="VERIFY_AUTHOR",
                    target_id=cand.paper_id,
                    trigger=f"引用者中出现候选知名学者：{', '.join(notable)}",
                    tool="honors_registry",
                    result="verified" if honor_evidence else "unverified",
                    rationale="只记录可核验的头衔来源；无来源时标记未核实，不作为正面评价依据。",
                )

            ev_counter += 1
            evidence.append(
                Evidence(
                    evidence_id=f"E{ev_counter:02d}",
                    target_paper_id=work.paper_id,
                    target_title=work.title,
                    citing_paper_id=cand.paper_id,
                    citing_title=cand.title,
                    citing_authors=cand.authors,
                    citing_year=cand.year,
                    citation_context=context,
                    context_position=loc["position"],
                    source_url=ft.source_url,
                    paper_version=ft.version,
                    citation_type=cls["citation_type"],
                    citation_types=cls["citation_types"],
                    stance=cls["stance"],
                    author_honor_evidence=honor_evidence,
                    verification_status="VERIFIED_FULLTEXT",
                    quote_verified=bool(cls.get("quote_verified")),
                    confidence=float(cls.get("confidence", 0.0) or 0.0),
                    decision_note=cls.get("decision_note", ""),
                    llm_reasoning=cls.get("reasoning", ""),
                )
            )
        work_stats[work.paper_id] = stats

    trace.add(
        "STOP",
        action="STOP",
        trigger="预算内的代表作与候选引用已处理完毕",
        result=f"共生成 {len(evidence)} 条证据",
        rationale="达到本次调查范围与调用预算，停止继续扩展；未发现不等于不存在。",
        state_before="running",
        state_after="completed",
    )

    coverage = build_coverage(works, all_candidates, evidence, citation_meta, fulltext_stats, dict(failed_sources))
    coverage.works_selected = len(works)
    coverage.works_with_citations = sum(1 for w in works if w.candidate_count > 0)
    coverage.candidates_selected = sum(w.candidate_count for w in works)
    coverage.source_status["acemap"] = acemap_status

    positive_count = sum(1 for e in evidence if set(e.citation_types) & POSITIVE)
    missing = sum(1 for e in evidence if e.verification_status == "FULLTEXT_UNAVAILABLE")
    notes.append(f"本次共有 {missing} 篇候选引用因全文不可得标记为未知，未计入正向证据。")
    notes.append(f"正向证据 {positive_count} 条，均限定在已取得并解析全文的材料内。")
    notes.append("Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。")
    notes.append(
        "Acemap：可用性探测结果为{}；原因：{}；未将其作为引用证据来源。".format(
            "可用" if acemap_status.get("available") else "不可用",
            acemap_status.get("reason") or "无稳定公开 REST API",
        )
    )
    coverage.notes = notes

    generated_at = now_iso()
    render_reports(
        out_dir=out_dir,
        run_id=run_id,
        generated_at=generated_at,
        request=request,
        scholar=scholar_info,
        works=works,
        evidence=evidence,
        coverage=coverage,
        trace=trace.events,
        notes=notes,
        work_stats=work_stats,
    )
    md_path = out_dir / "raw_report.md"
    (out_dir / "raw_output.md").write_text(md_path.read_text(encoding="utf-8"), encoding="utf-8")

    write_json(out_dir / "scholar.json", scholar_info)
    write_json(out_dir / "representative_works.json", works)
    write_json(out_dir / "evidence.json", evidence)
    write_json(out_dir / "coverage.json", coverage)
    write_jsonl(out_dir / "trace.jsonl", trace.events)
    _write_evidence_csv(out_dir / "evidence.csv", evidence)

    return RunResult(
        run_id=run_id,
        status="completed",
        request=request,
        scholar=scholar_info,
        representative_works=works,
        citation_candidates=all_candidates,
        evidence=evidence,
        coverage=coverage,
        decision_trace=trace.events,
        report_url=str(out_dir / "report.html"),
    )
