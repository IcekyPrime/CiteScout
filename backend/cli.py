from __future__ import annotations

import argparse
from pathlib import Path

from backend.agent.workflow import run_research
from backend.schemas import Focus, ResearchRequest, ScholarInput, Scope


def main() -> None:
    parser = argparse.ArgumentParser(description="著名学者引用智能体 - 后端命令行入口")
    parser.add_argument("--scholar", required=True, help="目标学者姓名，例如 俞凯")
    parser.add_argument("--institution", default="Shanghai Jiao Tong University")
    parser.add_argument("--from", dest="year_from", type=int, default=2015)
    parser.add_argument("--to", dest="year_to", type=int, default=2026)
    parser.add_argument("--works", type=int, default=5, help="代表作数量")
    parser.add_argument("--citations", type=int, default=8, help="单篇代表作核查的引用文献数量")
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--no-external", action="store_true",
                        help="关闭 Hugging Face、技术社区与产业界引用线索调查")
    args = parser.parse_args()

    request = ResearchRequest(
        target=ScholarInput(name=args.scholar, institution=args.institution),
        scope=Scope(
            year_from=args.year_from,
            year_to=args.year_to,
            max_representative_works=args.works,
            max_citing_per_work=args.citations,
            max_fulltext_per_work=args.citations,
            investigate_external=not args.no_external,
        ),
        focus=Focus(),
    )
    result = run_research(request, args.run_id)

    positive = result.coverage.positive_evidence
    print("=" * 60)
    print(f"run_id : {result.run_id}")
    print(f"status : {result.status}")
    print(f"代表作 : {len(result.representative_works)} 篇")
    print(f"证据   : {len(result.evidence)} 条（正向 {positive} 条）")
    print(f"全文   : 尝试 {result.coverage.fulltext_attempted}，解析 {result.coverage.fulltext_parsed}")
    print(f"报告   : {result.report_url}")
    print("=" * 60)


if __name__ == "__main__":
    main()
