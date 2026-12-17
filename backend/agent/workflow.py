from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from backend.agent.trace import TraceWriter, request_trace
from backend.config import settings
from backend.providers import ACLAnthology, Arxiv, Crossref, HttpClient, OpenAlex, SemanticScholar
from backend.schemas import (
    CitationCandidate,
    Evidence,
    RepresentativeWork,
    ResearchRequest,
    RunResult,
)
from backend.services.citations import find_citations
from backend.services.classify import LLMClient, _quote_verified, classify_citation
from backend.services.coverage import POSITIVE, build_coverage, is_positive_evidence
from backend.services.fulltext import acquire_fulltext
from backend.services.external_impact import investigate_external_impact
from backend.services.github_impact import investigate_github_impact
from backend.services.honors import Honors
from backend.services.identity import resolve_scholar
from backend.services.locate import locate_context
from backend.services.registry import Registry
from backend.services.report import render_reports
from backend.services.works import select_representative_works
from backend.utils import now_iso, run_stamp, short_hash, write_json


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


def _fallback_works_from_openalex(author_id: str, openalex: OpenAlex, request: ResearchRequest) -> list[RepresentativeWork]:
    rows = openalex.works_by_author(author_id, request.scope.year_from, request.scope.year_to, limit=200)
    works = []
    for p in rows:
        if not p.get("title"):
            continue
        year = p.get("year") or 0
        if year < request.scope.year_from or year > request.scope.year_to:
            continue
        works.append(
            RepresentativeWork(
                **p,
                selection_reasons=[f"OpenAlex 作者记录；被引 {p.get('citation_count') or 0} 次"],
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
        "author_honor_evidence", "verified_quote", "verification_status", "quote_verified", "confidence",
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
    out_dir.mkdir(parents=True, exist_ok=False)

    write_json(out_dir / "input.json", request)
    trace = TraceWriter(run_id, out_dir / "trace.jsonl")
    with request_trace(trace):
        return _run_research(request, run_id, out_dir, trace)


def _run_research(request: ResearchRequest, run_id: str, out_dir: Path, trace: TraceWriter) -> RunResult:
    trace.add("START", result=f"run_id={run_id}", rationale="接收调研输入，开始执行。")

    http = HttpClient()
    s2 = SemanticScholar(http)
    openalex = OpenAlex(http)
    crossref = Crossref(http)
    arxiv = Arxiv(http)
    acl = ACLAnthology(http)
    honors = Honors()
    llm = LLMClient()
    llm.max_calls = request.scope.max_model_calls
    registry = Registry()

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
    identity_status = resolution.get("status", "unresolved")
    scholar_info = dict(entry) if entry else {"name": request.target.name, "english_name": request.target.name}
    scholar_info["institution_resolution"] = institution
    scholar_info["identity_status"] = identity_status
    scholar_info["identity_method"] = resolution.get("method", "")
    scholar_info["identity_evidence"] = resolution.get("evidence", [])
    if resolution.get("candidates"):
        scholar_info["identity_candidates"] = [
            {
                k: cand.get(k)
                for k in (
                    "source", "author_id", "name", "english_name", "institutions",
                    "orcid", "openalex_id", "homepage", "works_count", "cited_by_count",
                )
                if cand.get(k) not in (None, "", [])
            }
            for cand in resolution["candidates"]
        ]

    if entry:
        entry["_seed_papers"] = registry.seed_papers(entry)
        works, selection_notes = select_representative_works(entry, request, s2)
        notes.extend(selection_notes)
    else:
        entry = dict(scholar_info)
        entry["_seed_papers"] = []
        works = []
        if identity_status != "resolved":
            trace.add(
                "RESOLVE_SCHOLAR",
                action="STOP_FOR_IDENTITY_REVIEW",
                trigger=f"学者身份匹配状态：{identity_status}；候选数 {len(resolution.get('candidates') or [])}",
                tool="identity_gate",
                result="保留候选并停止论文采集",
                rationale="存在同名候选或机构匹配不足，标记待人工核验；不自动选择首个候选，不继续采集论文。",
                state_before=identity_status,
                state_after="awaiting_human_review",
            )
            notes.append(
                f"学者身份匹配状态为 {identity_status}，已保留 {len(resolution.get('candidates') or [])} 个候选并停止论文采集，需人工核验后重跑。"
            )
        else:
            cand = resolution.get("confirmed_candidate") or {}
            if cand.get("source") == "semanticscholar" and cand.get("author_id"):
                try:
                    works = _fallback_works_from_s2(request.target.name, cand["author_id"], s2, request)
                    notes.append("仅检索已确认的 Semantic Scholar 作者记录。")
                except Exception as exc:
                    notes.append(f"回退检索失败：{exc}")
            elif cand.get("source") == "openalex" and cand.get("author_id"):
                try:
                    works = _fallback_works_from_openalex(cand["author_id"], openalex, request)
                    notes.append("仅检索已确认的 OpenAlex 作者记录。")
                except Exception as exc:
                    notes.append(f"回退检索失败：{exc}")
            else:
                notes.append("已确认的候选没有可核实的作者 ID，未检索其论文。")

    scholar_info = {k: v for k, v in scholar_info.items() if not k.startswith("_")}
    trace.add(
        "SELECT_WORKS",
        action="SELECT_TOP_N",
        trigger=f"时间范围 {request.scope.year_from}-{request.scope.year_to}",
        tool="registry_seed+semanticscholar" if entry.get("_seed_papers") else "scholar_lookup",
        result=f"选中 {len(works)} 篇代表作",
        rationale="被引次数优先，结合会议层级、年份、署名位置与方向相关性进行透明筛选。",
        state_before="0",
        state_after=str(len(works)),
    )

    ev_counter = 0
    all_candidates: list[CitationCandidate] = []
    for work in works:
        work.github_impact = investigate_github_impact(work, min_stars=request.scope.github_min_stars, enabled=request.scope.investigate_github)
        trace.add('EXTERNAL_IMPACT', action='CHECK_GITHUB', target_id=work.paper_id, tool='github',
                  result=work.github_impact['status'], rationale=work.github_impact['note'])
        if request.scope.investigate_external:
            work.external_impact = investigate_external_impact(work, openalex, enabled=True)
            for key, action in (('huggingface', 'CHECK_HF'), ('community', 'CHECK_COMMUNITY'), ('industry', 'CHECK_INDUSTRY')):
                info = work.external_impact[key]
                trace.add('EXTERNAL_IMPACT', action=action, target_id=work.paper_id, tool=key,
                          result=info['status'], rationale=info['note'])
        candidates, meta = find_citations(work, request.scope, s2, honors, openalex=openalex, prioritize_honors=request.focus.notable_scholar_citation)
        all_candidates.extend(candidates)
        citation_meta.append(meta)
        work.candidate_count = len(candidates)
        trace.add(
            "TRACK_CITATIONS",
            action="QUERY_CITATIONS",
            target_id=work.paper_id,
            trigger=f"目标论文：{work.title}",
            tool="semanticscholar+openalex" if request.scope.use_openalex_citations and settings.openalex_api_key else "semanticscholar",
            result=(
                f"来源 {meta.get('source_counts', {})}；原始 {meta.get('raw_count', 0)} 条，"
                f"去重后 {meta.get('deduped', 0)} 条，选中 {len(candidates)} 条"
            ),
            rationale="按年份过滤并去重；结合全文线索、被引量，以及本次关注方向启用的已核实引用者加权。",
        )

        stats = {"fulltext_obtained": 0}
        fulltext_budget = max(0, request.scope.max_fulltext_per_work)
        fulltext_attempts = 0
        for cand in candidates:
            checks = meta.get('evidence_metadata', {}).get(cand.paper_id, {}).get('honor_records', [])
            confirmed = [r for r in checks if r['status'] == 'verified']
            honor_evidence = [f"{r['name']}：{r['title']} — {r['source_url']}" for r in confirmed]
            author_fields = dict(honor_checks=checks, author_honor_evidence=honor_evidence)
            if checks:
                trace.add('VERIFY_AUTHOR', action='VERIFY_AUTHOR', target_id=cand.paper_id, tool='honors',
                          result=f'已核实 {len(confirmed)} / 核查 {len(checks)}', rationale='合著不能推定个人评价。')
            if fulltext_attempts >= fulltext_budget:
                trace.add(
                    "ACQUIRE_FULLTEXT",
                    action="SKIP_DUE_TO_BUDGET",
                    target_id=cand.paper_id,
                    trigger=f"已达到单篇全文核查预算（{fulltext_budget} 篇）：{cand.title}",
                    tool="fulltext",
                    result="NOT_CHECKED",
                    rationale="超出全文核查预算的候选标记为未核查，不视为全文缺失，也不计入正向证据。",
                    state_before="selected",
                    state_after="NOT_CHECKED",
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
                        **author_fields,
                        citing_year=cand.year,
                        source_url="",
                        paper_version="",
                        citation_type="UNKNOWN",
                        citation_types=["UNKNOWN"],
                        stance="UNCLEAR",
                        verification_status="NOT_CHECKED",
                        quote_verified=False,
                        confidence=0.0,
                        decision_note="超出单篇全文核查预算，未获取全文，用途未知，不计入正向证据。",
                    )
                )
                continue
            fulltext_attempts += 1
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
                    tool_args={"attempted_sources": [a.get("source") for a in ft.attempts]},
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
                        **author_fields,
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
                        **author_fields,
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

            position = loc["position"]
            if cls.get("quote_verified"):
                page = int(position.split(",", 1)[0].removeprefix("p."))
                if not _quote_verified(cls["evidence_quote"], ft.pages[page - 1]):
                    position = f"引用标记位于 {position}；短引页码未确认"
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
                    citation_context=expanded if cls.get("expanded") and expanded else context,
                    context_position=position,
                    source_url=ft.source_url,
                    paper_version=ft.version,
                    citation_type=cls["citation_type"],
                    citation_types=cls["citation_types"],
                    stance=cls["stance"],
                    **author_fields,
                    verification_status="VERIFIED_FULLTEXT",
                    verified_quote=cls.get("evidence_quote", "") if cls.get("quote_verified") else "",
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
    coverage.model_calls = llm.calls
    coverage.works_selected = len(works)
    coverage.works_with_citations = sum(1 for w in works if w.candidate_count > 0)
    coverage.candidates_selected = sum(w.candidate_count for w in works)

    positive_count = sum(1 for e in evidence if is_positive_evidence(e))
    missing = sum(1 for e in evidence if e.verification_status == "FULLTEXT_UNAVAILABLE")
    not_checked = sum(1 for e in evidence if e.verification_status == "NOT_CHECKED")
    unverified_positive_labels = sum(
        1 for e in evidence if e.citation_type in POSITIVE and not is_positive_evidence(e)
    )
    notes.append(f"本次共有 {missing} 篇候选引用因全文不可得标记为未知，未计入正向证据。")
    notes.append(
        f"正向证据 {positive_count} 条，按主分类统计，且限定在已核查全文、定位到语境并引文回查通过的材料内。"
    )
    if not_checked:
        notes.append(
            f"本次有 {not_checked} 篇候选因超出单篇全文核查预算标记为未核查（NOT_CHECKED），未计入正向证据。"
        )
    if unverified_positive_labels:
        notes.append(
            f"另有 {unverified_positive_labels} 条证据带有正向标签但未满足已核查全文、定位成功且引文回查通过的条件，未计入正向证据。"
        )
    notes.append("Semantic Scholar 的引用列表与开放获取链接存在覆盖偏差，可能遗漏部分引用。")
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
