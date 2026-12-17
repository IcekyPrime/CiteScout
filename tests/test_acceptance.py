"""CS3602 步骤 6 两层九项验收测试（离线可重复执行）。"""
from __future__ import annotations

import csv
import json
import re
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pymupdf
from fastapi.testclient import TestClient
from pydantic import ValidationError

from backend.agent import workflow as wf
from backend.api import routes
from backend.config import settings
from backend.main import app
from backend.schemas import CitationCandidate, Evidence, ResearchRequest, ScholarInput, Scope
from backend.services import citations
from backend.services.coverage import is_filtered_evidence, is_positive_evidence
from backend.services.identity import resolve_scholar
from backend.services.locate import _find_references_start, _title_pattern
from backend.services.registry import Registry
from backend.utils import clean_pdf_text, norm_key, safe_slug, short_hash

ROOT = Path(__file__).resolve().parents[1]
PROJECT1 = ROOT.parent
MAIN_RUN = "run_20261215_225049_776e6d"
MAIN_DIR = ROOT / "outputs" / MAIN_RUN
OLD_RUN = "run_20261207_215412_776e6d"
HUMAN_TABLE = PROJECT1 / "主运行人工核验表.md"

EXPECTED_PAPER_COUNTS = {
    "kai-yu": 283,
    "lu-chen": 85,
    "rui-wang": 8,
    "liping-shen": 9,
    "mengyue-wu": 60,
    "xie-chen": 63,
    "xiaobao-wu": 0,
    "yiqiong-mao": 0,
    "jiayi-wei": 0,
}


def _load_json(name: str, run_dir: Path = MAIN_DIR):
    return json.loads((run_dir / name).read_text(encoding="utf-8"))


def _load_trace() -> list[dict]:
    return [
        json.loads(line)
        for line in (MAIN_DIR / "trace.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def _cached_pdf_path(evidence: dict) -> Path:
    return settings.pdf_cache_dir / f"{safe_slug(evidence['citing_paper_id'])}_{short_hash(evidence['source_url'])}.pdf"


class TestFirstLayerXlance(unittest.TestCase):
    """第一层：步骤 2 全名单身份与出版物覆盖。"""

    def test_full_list_identity_and_publication_coverage(self):
        reg = Registry()
        self.assertEqual(len(reg.entries), 9)
        for entry in reg.entries:
            result = reg.inspect(ScholarInput(name=entry["name"], institution="上海交通大学"))
            self.assertEqual(result["status"], "resolved", entry["id"])
            self.assertEqual(result["entry"]["id"], entry["id"])
            names = {norm_key(entry["english_name"])}
            names.update(norm_key(a) for a in entry.get("aliases", []))
            matched = [
                p for p in reg.seed_papers(entry)
                if any(norm_key(a) in names for a in p.get("authors", []))
            ]
            self.assertEqual(len(matched), EXPECTED_PAPER_COUNTS[entry["id"]], entry["id"])

        for name, inst, expected in [
            ("俞凯", "上海交通大学", "kai-yu"),
            ("陈露", "上交", "lu-chen"),
            ("王瑞", "SJTU", "rui-wang"),
        ]:
            result = reg.inspect(ScholarInput(name=name, institution=inst))
            self.assertEqual(result["entry"]["id"], expected)


class TestSecondLayerYuKai(unittest.TestCase):
    """第二层：步骤 4 主运行与步骤 5 核验表深度验收。"""

    @classmethod
    def setUpClass(cls):
        cls.evidence = _load_json("evidence.json")
        cls.evidence_models = [Evidence(**e) for e in cls.evidence]
        cls.coverage = _load_json("coverage.json")
        cls.works = _load_json("representative_works.json")
        cls.trace = _load_trace()
        cls.work_by_id = {w["paper_id"]: w for w in cls.works}
        cls.ev_by_id = {e["evidence_id"]: e for e in cls.evidence}

    def test_01_scholar_input(self):
        self.assertEqual(ScholarInput(name="俞凯", institution="上海交通大学").name, "俞凯")
        self.assertEqual(ScholarInput(name="Kai Yu", institution="Shanghai Jiao Tong University").name, "Kai Yu")
        with self.assertRaises(ValidationError):
            ScholarInput.model_validate({"institution": "上海交通大学"})

        client = TestClient(app)
        before = client.get("/api/research").json()
        bad = client.post(
            "/api/research/run",
            json={
                "target": {"institution": "上海交通大学"},
                "scope": {"max_representative_works": 1, "max_citing_per_work": 1, "max_fulltext_per_work": 1},
            },
        )
        self.assertEqual(bad.status_code, 422)
        for body in [{"target": {"name": "  "}}, {"scope": {"max_citing_per_work": -1}},
                     {"scope": {"year_from": 2026, "year_to": 2020}}]:
            self.assertEqual(client.post("/api/research/run", json={"target": {"name": "俞凯"}, **body}).status_code, 422)
        after_invalid = client.get("/api/research").json()
        self.assertEqual(len(after_invalid), len(before))

        class DummyThread:
            def __init__(self, *args, **kwargs):
                pass

            def start(self):
                pass

        with patch.object(routes, "threading", SimpleNamespace(Thread=DummyThread)):
            for target in [
                {"name": "俞凯", "institution": "上海交通大学"},
                {"name": "Kai Yu", "institution": "Shanghai Jiao Tong University"},
            ]:
                resp = client.post(
                    "/api/research/run",
                    json={
                        "target": target,
                        "scope": {"max_representative_works": 1, "max_citing_per_work": 1, "max_fulltext_per_work": 1},
                    },
                )
                self.assertEqual(resp.status_code, 200)
                self.assertEqual(resp.json()["status"], "running")
                with routes._LOCK:
                    routes._RUNS.pop(resp.json()["run_id"], None)

    def test_02_identity_disambiguation(self):
        reg = Registry()
        for name, inst, expected in [
            ("俞凯", "上交", "kai-yu"),
            ("陈露", "上海交通大学", "lu-chen"),
            ("王瑞", "SJTU", "rui-wang"),
        ]:
            result = reg.inspect(ScholarInput(name=name, institution=inst))
            self.assertEqual(result["status"], "resolved")
            self.assertEqual(result["entry"]["id"], expected)

        conflict = ScholarInput(name="俞凯", institution="上海交通大学", orcid="0000-0001-7423-617X")
        inspected = reg.inspect(conflict)
        self.assertEqual(inspected["status"], "needs_review")
        self.assertIsNone(inspected["entry"])
        self.assertEqual({c["id"] for c in inspected["candidates"]}, {"kai-yu", "xie-chen"})
        self.assertTrue(inspected["conflicts"])

        resolved = resolve_scholar(conflict, reg, s2=None, openalex=None)
        self.assertEqual(resolved["status"], "needs_review")
        self.assertIsNone(resolved["entry"])
        self.assertEqual(resolved["method"], "faculty_registry_conflict")
        self.assertEqual({c["author_id"] for c in resolved["candidates"]}, {"kai-yu", "xie-chen"})

        mixed = reg.inspect(
            ScholarInput(
                name="俞凯",
                institution="上海交通大学",
                orcid="0000-0002-7102-9826",
                openalex_id="A9999999999",
            )
        )
        self.assertEqual(mixed["status"], "needs_review")
        self.assertTrue(any("openalex_id" in c for c in mixed["conflicts"]))

        inst_conflict = reg.inspect(ScholarInput(name="俞凯", institution="清华大学"))
        self.assertEqual(inst_conflict["status"], "needs_review")
        self.assertEqual(inst_conflict["candidates"][0]["id"], "kai-yu")

        with tempfile.TemporaryDirectory() as td, patch.object(settings, "outputs_dir", Path(td)):
            request = ResearchRequest(target=conflict, scope=Scope(max_representative_works=1))
            result = wf.run_research(request, run_id="test_conflict_gate")
            self.assertFalse(any(e.step == "PROBE_SOURCE" for e in result.decision_trace))
            for artifact in ("coverage.json", "trace.jsonl", "report.html", "raw_report.md"):
                with self.subTest(artifact=artifact):
                    self.assertNotIn("acemap", (Path(td) / result.run_id / artifact).read_text(encoding="utf-8").lower())
            self.assertEqual(result.scholar["identity_status"], "needs_review")
            self.assertEqual(result.representative_works, [])
            self.assertEqual(result.evidence, [])
            self.assertTrue(any(e.action == "STOP_FOR_IDENTITY_REVIEW" for e in result.decision_trace))
            cand_ids = {c.get("author_id") for c in result.scholar.get("identity_candidates", [])}
            self.assertEqual(cand_ids, {"kai-yu", "xie-chen"})

    def test_03_paper_retrieval(self):
        seed = json.loads((ROOT / "integration" / "xlance_papers.json").read_text(encoding="utf-8"))["papers"]
        expected = [
            ("WebSRC: A Dataset for Web-Based Structural Reading Comprehension", 2021, 8, 8),
            ("ACT-SQL: In-Context Learning for Text-to-SQL with Automatically-Generated Chain-of-Thought", 2023, 5, 5),
            ("IBSEN: Director-Actor Agent Collaboration for Controllable and Interactive Drama Script Generation", 2024, 5, 5),
        ]
        self.assertEqual(len(self.works), 3)
        for work, (title, year, pos, total) in zip(self.works, expected):
            self.assertEqual(work["title"], title)
            self.assertEqual(work["year"], year)
            role = work["teacher_role"]
            self.assertEqual((role["author_position"], role["total_authors"]), (pos, total))
            self.assertEqual(role["role_tier"], "participant")
            self.assertIsNone(role["is_corresponding_author"])
            seed_paper = next(p for p in seed if p["title"] == title)
            self.assertIn("Kai Yu", seed_paper["authors"])
            self.assertEqual(seed_paper["authors"].index("Kai Yu") + 1, pos)
            self.assertGreaterEqual(year, 2015)
            self.assertLessEqual(year, 2026)

    def test_04_citation_direction(self):
        verified = [e for e in self.evidence if e["verification_status"] == "VERIFIED_FULLTEXT"]
        ok, missing = [], []
        for e in self.evidence:
            work = self.work_by_id[e["target_paper_id"]]
            self.assertEqual(e["target_title"], work["title"])
            self.assertNotEqual(e["citing_title"], work["title"])
            if e["citing_year"] and work.get("year"):
                self.assertGreaterEqual(e["citing_year"], work["year"])
        for e in verified:
            work = self.work_by_id[e["target_paper_id"]]
            pdf = _cached_pdf_path(e)
            self.assertTrue(pdf.exists(), str(pdf))
            doc = pymupdf.open(pdf)
            pages = [clean_pdf_text(page.get_text("text")) for page in doc]
            doc.close()
            ref_start = _find_references_start(pages)
            ref_text = "\n".join(pages[ref_start:]) if ref_start is not None else "\n".join(pages)
            pattern = _title_pattern(work["title"])
            found = bool(pattern and pattern.search(ref_text)) or norm_key(work["title"]) in norm_key(ref_text)
            (ok if found else missing).append(e["evidence_id"])
        self.assertEqual(set(missing), {"E09"})
        self.assertEqual(len(ok), 10)

    def test_05_version_deduplication(self):
        rows = [
            {
                "paperId": "p1", "title": "Sample Paper on Testing Deduplication",
                "authors": [{"name": "Alice Smith"}, {"name": "Bob Lee"}], "year": 2025,
                "externalIds": {"DOI": "10.1234/ABC"}, "citationCount": 10,
            },
            {
                "paperId": "p2", "title": "Sample Paper on Testing Deduplication",
                "authors": [{"name": "Alice Smith"}, {"name": "Bob Lee"}], "year": 2025,
                "externalIds": {"ArXiv": "2501.00001"}, "citationCount": 5,
            },
            {
                "paperId": "p3", "title": "Sample Paper on Testing Deduplication",
                "authors": [{"name": "Alice Smith"}, {"name": "Bob Lee"}], "year": 2025,
                "externalIds": {}, "citationCount": 2,
            },
            {
                "paperId": "p4", "title": "Sample Paper on Testing Deduplication",
                "authors": [{"name": "Alice Smith"}, {"name": "Bob Lee"}], "year": 2025,
                "externalIds": {"DOI": "10.1234/abc"}, "citationCount": 1,
            },
            {
                "paperId": "p5", "title": "Completely Different Work on Evaluation",
                "authors": [{"name": "Carol Wu"}], "year": 2025,
                "externalIds": {"DOI": "10.1234/xyz"}, "citationCount": 3,
            },
        ]

        class FakeS2:
            def get_paper(self, cid):
                return None

            def get_citations(self, sid, limit=40):
                return rows

        class FakeHonors:
            def check(self, authors):
                return [], []

        work = SimpleNamespace(paper_id="pid1", title="Target Work", year=2024, doi="", arxiv_id="")
        selected, meta = citations.find_citations(work, Scope(max_citing_per_work=6), FakeS2(), FakeHonors())
        self.assertEqual(meta["raw_count"], 5)
        self.assertEqual(meta["deduped"], 2)
        self.assertEqual(len(selected), 2)
        sample = next(s for s in selected if "Sample Paper" in s.title)
        self.assertEqual(sample.doi, "10.1234/ABC")
        self.assertEqual(sample.arxiv_id, "2501.00001")
        self.assertNotEqual(selected[0].title, selected[1].title)

        # 仅标题/arXiv ID 元数据重复也不得重复入账
        rows_only = [
            {"paperId": "q1", "title": "Only Metadata Work Title", "authors": [{"name": "Dan Li"}], "year": 2025, "externalIds": {"ArXiv": "2502.00002"}, "citationCount": 4},
            {"paperId": "q2", "title": "Only Metadata Work Title", "authors": [{"name": "Dan Li"}], "year": 2025, "externalIds": {}, "citationCount": 1},
        ]

        class FakeS2Only:
            def get_paper(self, cid):
                return None

            def get_citations(self, sid, limit=40):
                return rows_only

        selected_only, meta_only = citations.find_citations(work, Scope(max_citing_per_work=6), FakeS2Only(), FakeHonors())
        self.assertEqual(meta_only["deduped"], 1)
        self.assertEqual(len(selected_only), 1)

        record = dict(title="A Study of Translation", year=2017, authors=["Alice Smith"], doi="10.1/a-b")
        for fields in [dict(year=2025), dict(authors=["Bob Lee"]), dict(doi="10.1/a.b")]:
            self.assertFalse(citations._same_work(record, {**record, "doi": "", **fields}))

    def test_06_fulltext_retrieval(self):
        available = self.ev_by_id["E04"]
        self.assertEqual(available["verification_status"], "VERIFIED_FULLTEXT")
        self.assertIn("arxiv.org", available["source_url"])
        self.assertEqual(available["paper_version"], "arXiv 预印本")
        self.assertTrue(available["context_position"])
        self.assertTrue(available["quote_verified"])
        pdf = _cached_pdf_path(available)
        self.assertTrue(pdf.exists())
        doc = pymupdf.open(pdf)
        self.assertGreaterEqual(doc.page_count, 2)
        doc.close()
        human_row = next(line for line in HUMAN_TABLE.read_text(encoding="utf-8").splitlines() if "| E04 |" in line)
        self.assertIn("p.18", human_row)

        unavailable = self.ev_by_id["E01"]
        self.assertEqual(unavailable["verification_status"], "FULLTEXT_UNAVAILABLE")
        self.assertEqual(unavailable["source_url"], "")
        unavailable_model = next(e for e in self.evidence_models if e.evidence_id == "E01")
        self.assertFalse(is_positive_evidence(unavailable_model))
        self.assertEqual(self.coverage["unknown_due_to_missing_fulltext"], 7)
        self.assertGreaterEqual(self.coverage["failed_sources"].get("arxiv", 0), 1)
        fail_events = [
            e for e in self.trace
            if e["action"] == "SEARCH_ALTERNATIVE_VERSION" and e["target_id"] == unavailable["citing_paper_id"]
        ]
        self.assertTrue(fail_events)
        self.assertEqual(fail_events[0]["result"], "FAILED")
        self.assertEqual(fail_events[0]["state_after"], "FULLTEXT_UNAVAILABLE")

    def test_07_citation_classification(self):
        system_positive = [e.evidence_id for e in self.evidence_models if is_positive_evidence(e)]
        self.assertEqual(system_positive, [])
        self.assertEqual(self.coverage["positive_evidence"], 0)
        self.assertEqual(self.coverage["filtered_negative_or_background"], 7)
        self.assertEqual(self.ev_by_id["E12"]["citation_type"], "BACKGROUND_MENTION")
        for eid in ("E11", "E16", "E17"):
            self.assertEqual(self.ev_by_id[eid]["citation_type"], "UNKNOWN")
        self.assertEqual(self.ev_by_id["E09"]["citation_type"], "UNKNOWN")

        table = HUMAN_TABLE.read_text(encoding="utf-8")
        for i in range(1, 19):
            eid = f"E{i:02d}"
            self.assertRegex(table, rf"\| run_20261215_225049_776e6d \| {eid} \|")
        def row(eid: str) -> str:
            return next(line for line in table.splitlines() if f"| {eid} |" in line and line.startswith("| run_"))
        self.assertIn("NEGATIVE_OR_LIMITATION", row("E12"))
        for eid in ("E11", "E16", "E17"):
            self.assertIn("BACKGROUND_MENTION", row(eid))
        self.assertIn("UNKNOWN", row("E09"))
        self.assertIn("正向证据（方法采用/扩展/正面评价） | 0 | 0", table)

    def test_08_agent_decisions(self):
        actions = {e["action"] for e in self.trace if e.get("action")}
        for action in (
            "USE_REGISTRY", "SELECT_TOP_N", "QUERY_CITATIONS",
            "EXPAND_CONTEXT", "SEARCH_ALTERNATIVE_VERSION", "STOP_FOR_THIS_PAPER", "STOP",
        ):
            self.assertIn(action, actions)
        expand = next(e for e in self.trace if e["action"] == "EXPAND_CONTEXT")
        self.assertIn("字符", expand["trigger"])
        self.assertIn("扩展至", expand["result"])
        fail = next(e for e in self.trace if e["action"] == "SEARCH_ALTERNATIVE_VERSION")
        self.assertEqual(fail["result"], "FAILED")
        self.assertEqual(fail["state_after"], "FULLTEXT_UNAVAILABLE")
        stop_paper = next(e for e in self.trace if e["action"] == "STOP_FOR_THIS_PAPER")
        self.assertEqual(stop_paper["target_id"], self.ev_by_id["E11"]["citing_paper_id"])
        stop = next(e for e in self.trace if e["action"] == "STOP")
        self.assertIn("18", stop["result"])
        for action in ("SKIP_DUE_TO_BUDGET", "RECLASSIFY", "STOP_FOR_IDENTITY_REVIEW"):
            self.assertNotIn(action, actions)

    def test_archive_collision_stops_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(settings, "outputs_dir", Path(tmp)):
            run_dir = Path(tmp) / "run_duplicate"
            run_dir.mkdir()
            marker = run_dir / "input.json"
            marker.write_bytes(b"original")
            with self.assertRaises(FileExistsError):
                wf.run_research(ResearchRequest(target=ScholarInput(name="Kai Yu")), run_dir.name)
            self.assertEqual(marker.read_bytes(), b"original")
            self.assertEqual(list(run_dir.iterdir()), [marker])

    def test_09_output_consistency(self):
        expected_files = {
            "input.json", "scholar.json", "representative_works.json", "evidence.json",
            "evidence.csv", "coverage.json", "trace.jsonl", "raw_report.md",
            "raw_output.md", "report.html",
        }
        self.assertEqual({p.name for p in MAIN_DIR.iterdir()}, expected_files)
        with (MAIN_DIR / "evidence.csv").open(encoding="utf-8-sig", newline="") as f:
            csv_rows = list(csv.DictReader(f))
        expected_rows = [
            {k: ("; ".join(v) if isinstance(v, list) else "" if v is None else str(v)) for k, v in e.items()}
            for e in self.evidence
        ]
        self.assertEqual(csv_rows, expected_rows)
        self.assertEqual(len(csv_rows), 18)

        positive = sum(1 for e in self.evidence_models if is_positive_evidence(e))
        filtered = sum(1 for e in self.evidence_models if is_filtered_evidence(e))
        missing = sum(1 for e in self.evidence if e["verification_status"] == "FULLTEXT_UNAVAILABLE")
        not_checked = sum(1 for e in self.evidence if e["verification_status"] == "NOT_CHECKED")
        self.assertEqual(positive, self.coverage["positive_evidence"])
        self.assertEqual(filtered, self.coverage["filtered_negative_or_background"])
        self.assertEqual(missing, self.coverage["unknown_due_to_missing_fulltext"])
        self.assertEqual(not_checked, self.coverage["not_checked_due_to_budget"])
        self.assertEqual(18 - positive - filtered - missing - not_checked, 4)

        md = (MAIN_DIR / "raw_report.md").read_text(encoding="utf-8")
        html = (MAIN_DIR / "report.html").read_text(encoding="utf-8")
        self.assertIn("识别出 0 条正向实质引用证据", md)
        self.assertIn("| 过滤（数据复用/背景/负向） | 7 |", md)
        self.assertIn("参与论文", md)
        self.assertIn("通讯作者：未核实", md)
        self.assertIn("参与论文", html)
        self.assertIn("通讯作者：未核实", html)

        client = TestClient(app)
        with routes._LOCK:
            routes._RUNS.clear()
        run = client.get(f"/api/research/{MAIN_RUN}")
        self.assertEqual(run.status_code, 200)
        payload = run.json()
        self.assertEqual(payload["status"], "completed")
        self.assertEqual(payload["summary"]["works"], 3)
        self.assertEqual(payload["summary"]["evidence"], 18)
        self.assertEqual(payload["summary"]["coverage"]["positive_evidence"], 0)
        self.assertEqual(client.get(f"/api/research/{MAIN_RUN}/trace").json(), self.trace)
        self.assertEqual(client.get(f"/api/research/{MAIN_RUN}/evidence").json(), self.evidence)
        self.assertEqual(payload["summary"]["coverage"], self.coverage)
        self.assertEqual(client.get(f"/api/research/{MAIN_RUN}/report").status_code, 200)

        old = client.get(f"/api/research/{OLD_RUN}")
        self.assertEqual(old.status_code, 200)
        self.assertEqual(old.json()["status"], "completed")
        self.assertEqual(len(client.get(f"/api/research/{OLD_RUN}/evidence").json()), 18)
        self.assertEqual(client.get(f"/api/research/{OLD_RUN}/report").status_code, 200)

        app_page = client.get("/app/")
        self.assertEqual(app_page.status_code, 200)
        assets = re.findall(r'(?:src|href)="\./(assets/[^"]+)"', app_page.text)
        self.assertTrue(assets)
        for asset in assets:
            self.assertEqual(client.get("/app/" + asset).status_code, 200)


if __name__ == "__main__":
    unittest.main()
