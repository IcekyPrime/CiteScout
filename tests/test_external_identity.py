import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, call, patch

from backend.agent import workflow
from backend.schemas import ResearchRequest, ScholarInput
from backend.services.identity import resolve_scholar


NAME = "Lin Example"
ORCID = "0000-0002-1825-0097"


def oa(author_id="A12", institution="SJTU", **fields):
    return {"name": NAME, "author_id": author_id, "institutions": [institution], **fields}


def s2(author_id, institution, **fields):
    return {"name": NAME, "authorId": author_id, "affiliations": [institution], **fields}


class ExternalIdentityTests(unittest.TestCase):
    def setUp(self):
        self.registry = Mock()
        self.registry.inspect.return_value = {"status": "no_match"}
        self.oa = Mock()
        self.s2 = Mock()
        self.s2.author_search.return_value = []

    def resolve(self, rows, **fields):
        self.oa.search_authors.return_value = rows
        return resolve_scholar(ScholarInput(name=NAME, **fields), self.registry, self.s2, self.oa)

    def test_single_conflicting_institution(self):
        self.assertEqual(self.resolve([oa()], institution="清华大学")["status"], "needs_review")

    def test_tie_not_broken_by_citations(self):
        rows = [oa(cited_by_count=500), oa("A13", cited_by_count=1)]
        result = self.resolve(rows, institution="上海交通大学")
        self.assertEqual(result["status"], "needs_review")
        self.assertEqual(len(result["candidates"]), 2)

    def test_all_identifiers_must_match_the_same_record(self):
        for rows in ([oa()], [oa(orcid="other")], [oa(), oa("A13", orcid=ORCID)]):
            with self.subTest(rows=rows):
                result = self.resolve(rows, openalex_id="A12", orcid=ORCID, institution="SJTU")
                self.assertEqual(result["status"], "needs_review")
        result = self.resolve([oa(), oa("A13", orcid=ORCID)],
                              openalex_id="https://openalex.org/A13", orcid="https://orcid.org/" + ORCID)
        self.assertEqual(result["status"], "resolved")
        self.assertEqual(result["candidates"][0]["author_id"], "A13")

    def test_s2_id_is_not_an_openalex_id(self):
        self.s2.author_search.return_value = [s2("A12", "SJTU", externalIds={"ORCID": ORCID})]
        self.assertEqual(self.resolve([], openalex_id="A12")["status"], "needs_review")
        self.assertEqual(self.resolve([], orcid=ORCID)["status"], "resolved")

    def test_workflow_fetches_only_confirmed_s2_id(self):
        self.s2.author_papers.return_value = []
        for openalex_rows, s2_rows, calls in [
            ([oa()], [s2("other", "清华大学")], []),
            ([], [s2("winner", "SJTU"), s2("other", "清华大学")], [call("winner", limit=200)]),
        ]:
            with (
                self.subTest(calls=calls),
                tempfile.TemporaryDirectory() as out,
                patch.object(workflow.settings, "outputs_dir", Path(out)),
                patch.object(workflow, "Registry", return_value=self.registry),
                patch.object(workflow, "SemanticScholar", return_value=self.s2),
                patch.object(workflow, "OpenAlex", return_value=self.oa),
            ):
                self.oa.search_authors.return_value = openalex_rows
                self.s2.author_search.return_value = s2_rows
                self.s2.author_papers.reset_mock()
                result = workflow.run_research(ResearchRequest(target=ScholarInput(name=NAME, institution="上海交通大学")))
                self.assertEqual(result.scholar["identity_status"], "resolved")
                self.assertEqual(self.s2.author_papers.call_args_list, calls)
