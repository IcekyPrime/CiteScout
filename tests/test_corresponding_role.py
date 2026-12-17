import unittest

from backend.services.works import compute_role


class TestCorrespondingRole(unittest.TestCase):
    def role(self, authors=("Alice", "Kai Yu"), **paper):
        return compute_role(list(authors), {"kai yu"}, paper)

    def test_formal_reference_and_named_author_required(self):
        for field in ("corresponding_author_source", "corresponding_author_evidence"):
            for source in ("ACL 2025 PDF p.1", "EMNLP 2024 PDF p. 3",
                           "https://aclanthology.org/2025.acl-long.123/"):
                with self.subTest(field=field, source=source):
                    role = self.role(corresponding_authors="Kai Yu", **{field: source})
                    self.assertEqual(role.role_tier, "corresponding")
                    self.assertIs(role.is_corresponding_author, True)
                    self.assertIn(source, role.author_role_evidence)

    def test_rejects_uncertain_informal_and_untraceable_sources(self):
        for source in (None, "N/A", "待核（未见原文）", "口头猜测", "ACL 2025 PDF p.1（待核）",
                       "未标注通讯作者：ACL 2025 PDF p.1", "ACL 2025 PDF p.1: not confirmed",
                       "PDF p.1", "ACL 2025 PDF", "https://aclanthology.org/",
                       "https://aclanthology.org.example.com/2025.acl-long.123/", ["ACL 2025 PDF p.1"]):
            with self.subTest(source=source):
                role = self.role(corresponding_authors=["Kai Yu"], corresponding_author_source=source)
                self.assertEqual(role.role_tier, "participant")
                self.assertIsNone(role.is_corresponding_author)
                self.assertIn("未核实", role.author_role_evidence)

    def test_first_author_and_identity_guards(self):
        paper = dict(corresponding_authors=["Kai Yu"], corresponding_author_source="ACL 2025 PDF p.1")
        first = self.role(("Kai Yu", "Alice"), **paper)
        self.assertEqual(first.role_tier, "core_first")
        self.assertIs(first.is_corresponding_author, True)
        for role, tier in ((self.role(("Alice",), **paper), "unverified"),
                           (self.role(**dict(paper, corresponding_authors=["Alice"])), "participant"),
                           (self.role(is_corresponding_author=True), "participant")):
            self.assertEqual(role.role_tier, tier)
            self.assertIsNone(role.is_corresponding_author)
