import json
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch
from urllib.parse import urlparse

import requests

from backend.services import external_impact as ext


class FakeResponse:
    def __init__(self, status=200, payload=None, text=""):
        self.status_code = status
        self._payload = payload
        self.text = text

    def json(self):
        return self._payload


WORK = SimpleNamespace(
    title="F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching",
    authors=["Siyang Chen"], year=2025, arxiv_id="2410.06885",
    doi="10.48550/arXiv.2410.06885", acl_id="",
)


class HuggingFaceImpactTest(unittest.TestCase):
    @patch.object(ext.requests, "Session")
    def test_exact_tags_derivatives_spaces_and_mirror_fallback(self, session_cls):
        get = session_cls.return_value.__enter__.return_value.get

        def fake_get(url, params=None, **kwargs):
            if url.startswith("https://huggingface.co"):
                raise requests.ConnectionError("dns blocked")
            path = urlparse(url).path
            params = params or {}
            if path == "/api/models" and params.get("filter") == "arxiv:2410.06885":
                return FakeResponse(payload=[{
                    "id": "SWivid/F5-TTS", "downloads": 1037348, "likes": 1232,
                    "tags": ["f5-tts", "arxiv:2410.06885"],
                }])
            if path == "/api/models" and params.get("filter") == "base_model:SWivid/F5-TTS":
                return FakeResponse(payload=[{
                    "id": "Misha24-10/F5-TTS_RUSSIAN", "downloads": 124018, "likes": 284,
                    "tags": ["f5-tts", "base_model:SWivid/F5-TTS", "base_model:finetune:SWivid/F5-TTS"],
                }])
            if path == "/api/models" and params.get("search") == "F5-TTS":
                return FakeResponse(payload=[
                    {"id": "SWivid/F5-TTS", "downloads": 1037348, "likes": 1232, "tags": []},
                    {"id": "hynt/F5-TTS-Vietnamese-ViVoice", "downloads": 123415, "likes": 80, "tags": ["f5-tts"]},
                ])
            if path in ("/api/datasets",):
                return FakeResponse(payload=[])
            if path == "/api/spaces":
                return FakeResponse(payload=[
                    {"id": "mrfakename/E2-F5-TTS", "likes": 2945, "tags": ["gradio"]},
                ])
            if path == "/hynt/F5-TTS-Vietnamese-ViVoice/raw/main/README.md":
                return FakeResponse(text="This model fine-tunes F5-TTS (arXiv:2410.06885) for Vietnamese.")
            if path == "/spaces/mrfakename/E2-F5-TTS/raw/main/README.md":
                return FakeResponse(text="title: F5-TTS\npreload_from_hub:\n  - SWivid/F5-TTS")
            return FakeResponse(status=404)

        get.side_effect = fake_get
        result = ext.investigate_hf_impact(WORK)
        self.assertEqual(result["status"], "matched")
        self.assertEqual(result["endpoint"], "https://hf-mirror.com")
        by_id = {a["id"]: a for a in result["assets"]}
        self.assertEqual(by_id["SWivid/F5-TTS"]["relation"], "asset")
        self.assertEqual(by_id["Misha24-10/F5-TTS_RUSSIAN"]["relation"], "derivative")
        self.assertEqual(by_id["hynt/F5-TTS-Vietnamese-ViVoice"]["relation"], "derivative")
        self.assertEqual(by_id["hynt/F5-TTS-Vietnamese-ViVoice"]["matched_by"], "arxiv_id")
        self.assertEqual(by_id["mrfakename/E2-F5-TTS"]["relation"], "demo")
        self.assertEqual(by_id["mrfakename/E2-F5-TTS"]["matched_by"], "linked_asset")
        self.assertEqual(result["summary"]["models"], 3)
        self.assertEqual(result["summary"]["spaces"], 1)
        self.assertEqual(result["summary"]["derivatives"], 2)
        self.assertEqual(result["summary"]["downloads"], 1037348 + 124018 + 123415)

    @patch.object(ext.requests, "Session")
    def test_no_match_and_disabled_do_not_claim_absence(self, session_cls):
        get = session_cls.return_value.__enter__.return_value.get
        get.return_value = FakeResponse(payload=[])
        result = ext.investigate_hf_impact(WORK)
        self.assertEqual(result["status"], "no_match")
        self.assertIn("未命中", result["note"])
        get.reset_mock()
        disabled = ext.investigate_hf_impact(WORK, enabled=False)
        self.assertEqual(disabled["status"], "not_checked")
        self.assertEqual(disabled["reason"], "disabled")
        get.assert_not_called()


class CommunityImpactTest(unittest.TestCase):
    @patch.object(ext.requests, "Session")
    def test_story_and_comment_identity_filter(self, session_cls):
        get = session_cls.return_value.__enter__.return_value.get

        def fake_get(url, params=None, **kwargs):
            params = params or {}
            if params.get("tags") == "story":
                return FakeResponse(payload={"hits": [
                    {"objectID": "1", "title": "Show HN: Voice-Pro", "story_text": "Supports F5-TTS voices.",
                     "url": "https://example.org/voice", "points": 271, "num_comments": 189,
                     "created_at": "2024-11-28T02:37:01Z"},
                    {"objectID": "2", "title": "OpenF5-TTS benchmark", "url": "https://example.org/x",
                     "points": 999, "num_comments": 9, "created_at": "2024-11-28T02:37:01Z"},
                ]})
            return FakeResponse(payload={"hits": [
                {"objectID": "3", "story_title": "Audiobooks", "story_id": 9,
                 "comment_text": "We switched to F5-TTS for narration.", "created_at": "2026-01-02T00:00:00Z"},
                {"objectID": "4", "story_title": "Other", "comment_text": "No match here.",
                 "created_at": "2026-01-01T00:00:00Z"},
            ]})

        get.side_effect = fake_get
        result = ext.investigate_hn_impact(WORK)
        self.assertEqual(result["status"], "matched")
        self.assertEqual([s["id"] for s in result["stories"]], ["1"])
        self.assertEqual([c["id"] for c in result["comments"]], ["3"])
        self.assertEqual(result["summary"]["points"], 271)
        self.assertEqual(result["summary"]["story_comments"], 189)
        self.assertIn("不代表正面评价", result["note"])

    @patch.object(ext.requests, "Session")
    def test_transient_timeout_is_retried(self, session_cls):
        get = session_cls.return_value.__enter__.return_value.get
        get.side_effect = [
            requests.ReadTimeout("slow"),
            FakeResponse(payload={"hits": [
                {"objectID": "1", "title": "F5-TTS demo", "url": "https://example.org",
                 "points": 2, "num_comments": 0, "created_at": "2025-01-01T00:00:00Z"},
            ]}),
            FakeResponse(payload={"hits": []}),
            FakeResponse(payload={"hits": []}),
            FakeResponse(payload={"hits": []}),
        ]
        result = ext.investigate_hn_impact(WORK)
        self.assertEqual(result["status"], "matched")
        self.assertEqual(len(result["stories"]), 1)
        self.assertGreaterEqual(get.call_count, 2)


class IndustryImpactTest(unittest.TestCase):
    class FakeOpenAlex:
        def __init__(self):
            self.called = False

        def find_work(self, title, doi=""):
            return {"paper_id": "W100"}

        def citing_works_with_institutions(self, work_id, limit=200):
            self.called = True
            self.args = (work_id, limit)
            rows = [
                {"id": "https://openalex.org/W2", "display_name": "Speech System", "publication_year": 2025,
                 "cited_by_count": 30, "authorships": [
                     {"institutions": [{"display_name": "Tencent (China)", "type": "company"}]},
                     {"institutions": [{"display_name": "Tsinghua University", "type": "education"}]},
                 ]},
                {"id": "https://openalex.org/W3", "display_name": "Academic Paper", "publication_year": 2024,
                 "authorships": [{"institutions": [{"display_name": "MIT", "type": "education"}]}]},
                {"id": "https://openalex.org/W4", "display_name": "Codec Study", "publication_year": 2023,
                 "authorships": [
                     {"institutions": [{"display_name": "Tencent (China)", "type": "company"},
                                       {"display_name": "Alibaba Group (China)", "type": "company"}]},
                 ]},
            ]
            return rows, 20

    def test_company_affiliated_citations_are_bounded_clues(self):
        oa = self.FakeOpenAlex()
        result = ext.investigate_industry_impact(WORK, oa)
        self.assertTrue(oa.called)
        self.assertEqual(result["status"], "matched")
        self.assertEqual((result["citing_total"], result["citing_checked"]), (20, 3))
        self.assertEqual(result["company_papers"], 2)
        self.assertAlmostEqual(result["company_share"], 0.6667, places=4)
        self.assertEqual(result["companies"][0], {"name": "Tencent (China)", "papers": 2})
        self.assertEqual(len(result["examples"]), 2)
        self.assertIn("不等同于产品采用", result["note"])

    @patch.object(ext.requests, "Session")
    def test_disabled_skips_network(self, session_cls):
        oa = self.FakeOpenAlex()
        result = ext.investigate_external_impact(WORK, oa, enabled=False)
        session_cls.assert_not_called()
        self.assertFalse(oa.called)
        for key in ("huggingface", "community", "industry"):
            self.assertEqual(result[key]["status"], "not_checked")
            self.assertEqual(result[key]["reason"], "disabled")
        json.dumps(result, ensure_ascii=False)


if __name__ == "__main__":
    unittest.main()
