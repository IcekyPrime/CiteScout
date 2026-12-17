import unittest
from unittest.mock import Mock

from backend.services.classify import _quote_verified, classify_citation


class TestClassification(unittest.TestCase):
    quote = "We adopt the proposed model for our analysis"
    response = {"citation_type": "METHOD_ADOPTION", "citation_types": ["METHOD_ADOPTION"],
                "stance": "NEUTRAL", "confidence": 0.8, "evidence_quote": quote}

    def test_quote_must_be_contiguous_and_word_aligned(self):
        for source in ("We do not adopt the proposed model for our analysis.",
                       "We adopt the model proposed for our analysis.",
                       "We adopt the proposed model, for our analysis.",
                       "x" + self.quote, self.quote + "es"):
            with self.subTest(source=source):
                self.assertFalse(_quote_verified(self.quote, source))
        self.assertTrue(_quote_verified("We use the café model", "(We use\nthe cafe\u0301\u00a0model)."))

    def test_without_key(self):
        for context, expected in (("we use the dataset", "DATASET_REUSE_ONLY"),
                                  ("we adopt the model and use the dataset", "METHOD_ADOPTION")):
            with self.subTest(context=context):
                result = classify_citation({}, {}, context, llm=Mock(available=False))
                self.assertEqual(result["citation_type"], expected)
                self.assertFalse(result["quote_verified"])

    def test_invalid_response_is_local_to_one_classification(self):
        for invalid in ([], {"citation_type": "other"}, {"citation_types": "METHOD_ADOPTION"},
                        {"citation_types": ["BACKGROUND_MENTION"]}, {"citation_types": ["METHOD_ADOPTION", []]},
                        {"stance": "other"}, {"confidence": "0.9"}, {"confidence": True},
                        {"confidence": float("nan")}, {"confidence": 2}, {"evidence_quote": {}}):
            with self.subTest(invalid=invalid):
                llm = Mock(available=True)
                bad = dict(self.response, **invalid) if isinstance(invalid, dict) else invalid
                llm.chat_json.side_effect = [bad, self.response]
                result = classify_citation({}, {}, self.quote, llm=llm)
                self.assertEqual(result["citation_types"], ["UNKNOWN"])
                self.assertEqual(result["stance"], "UNCLEAR")
                self.assertEqual(result["confidence"], 0.0)
                self.assertFalse(result["quote_verified"])
                valid = classify_citation({}, {}, self.quote, llm=llm)
                self.assertTrue(valid["quote_verified"])
                self.assertEqual(valid["citation_type"], "METHOD_ADOPTION")

    def test_invalid_retry_response(self):
        llm = Mock(available=True)
        llm.chat_json.side_effect = [self.response, dict(self.response, confidence=None)]
        result = classify_citation({}, {}, "We do not adopt the proposed model for our analysis.", llm=llm)
        self.assertEqual(llm.chat_json.call_count, 2)
        self.assertEqual(result["citation_type"], "UNKNOWN")
        self.assertFalse(result["quote_verified"])
