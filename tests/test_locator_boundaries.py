import unittest

from backend.services.locate import locate_context


class TestLocatorBoundaries(unittest.TestCase):
    title = "A Dataset for Parsing Tables"

    def locate(self, pages):
        return locate_context(pages, self.title, ["Alice Carter"], 2023)

    def test_named_system_beats_an_unrelated_author_year(self):
        result = locate_context(["ASR benchmarks (Chen et al., 2024).", "We compare against F5-TTS."],
                                "F5-TTS: A Fairytaler", ["Yushen Chen"], 2024)
        self.assertEqual(result["position"].split(",", 1)[0], "p.2")
        self.assertIn("F5-TTS", result["context"])

    def test_same_page_body_and_reference_entry_are_separate(self):
        result = self.locate(["Introduction", f"We use the benchmark [8].\n■ References\n[8] {self.title}."])
        self.assertEqual(result["method"], "numeric_label")
        self.assertTrue(result["position"].startswith("p.2,"))
        self.assertIn("We use", result["context"])
        self.assertNotIn("References", result["context_expanded"])

    def test_reference_entries_never_supply_body_matches(self):
        for heading in ("References", "Bibliography"):
            with self.subTest(heading=heading):
                result = self.locate([f"Discussion\n{heading}\n[8] {self.title}.\n" + "x" * 1200,
                                      "[9] Supplementary material for parsing. Carter et al., 2023."])
                self.assertEqual(result["ref_label"], "[8]")
                self.assertEqual(result["method"], "none")
                self.assertEqual(result["context"], "")

    def test_appendix_fallback_is_confined_to_its_body(self):
        for heading in ("Appendix A", "Supplementary Material"):
            with self.subTest(heading=heading):
                result = self.locate(["Abstract", f"References\n[8] {self.title}.",
                                      f"Other bibliography text.\n{heading}\nWe use [8] for evaluation."])
                self.assertEqual(result["method"], "numeric_label")
                self.assertEqual(result["position"], "p.3")
                self.assertEqual(result["context_expanded"], "We use [8] for evaluation.")
                self.assertNotIn("We use", result["ref_entry"])

    def test_prose_mention_is_not_a_heading(self):
        result = self.locate(["Overview", "This section references prior work. Carter et al., 2023."])
        self.assertEqual(result["method"], "author_year")
        self.assertIn("prior work", result["context_expanded"])
