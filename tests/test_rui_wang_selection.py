import unittest
from unittest.mock import Mock

from backend.providers import ProviderError, SemanticScholar
from backend.schemas import ResearchRequest
from backend.services.registry import Registry
from backend.services.works import select_representative_works


class TestRuiWangSelection(unittest.TestCase):
    def test_default_scopes_without_external_enrichment(self):
        registry = Registry()
        request = ResearchRequest(target={'name': '王瑞', 'institution': '上海交通大学'})
        entry = registry.match(request.target)
        self.assertEqual(entry['id'], 'rui-wang')
        entry = dict(entry, _seed_papers=registry.seed_papers(entry))
        provider = Mock(spec=SemanticScholar)
        provider.batch.side_effect = ProviderError('semanticscholar', 'rate limited', 429)
        provider.get_paper.return_value = provider.match_paper.return_value = None
        for limit in (request.scope.max_representative_works, 3):
            with self.subTest(limit=limit):
                request.scope.max_representative_works = limit
                works, _ = select_representative_works(entry, request, provider)
                self.assertEqual(len({w.title for w in works}), limit)
                self.assertEqual(len({w.paper_id for w in works}), limit)
                for work in works:
                    self.assertLessEqual(request.scope.year_from, work.year)
                    self.assertLessEqual(work.year, request.scope.year_to)
                    self.assertEqual(work.authors[work.teacher_role.author_position - 1], 'Rui Wang')
                    self.assertTrue(work.source.startswith('https://'))
                    self.assertIn(work.source, work.teacher_role.author_role_evidence)
                    self.assertIsNone(work.citation_count)
        identifiers = provider.batch.call_args.args[0]
        self.assertTrue(any(key.startswith('DOI:') for key in identifiers))
        provider.match_paper.assert_not_called()


class TestFirstAuthorSeat(unittest.TestCase):
    def setUp(self):
        self.registry = Registry()
        self.request = ResearchRequest(target={'name': '俞凯', 'institution': '上海交通大学'})
        entry = self.registry.match(self.request.target)
        self.assertEqual(entry['id'], 'kai-yu')
        self.entry = dict(entry, _seed_papers=self.registry.seed_papers(entry))
        self.provider = Mock(spec=SemanticScholar)
        self.provider.batch.return_value = []
        self.provider.match_paper.return_value = None

    def test_real_scope_and_single_year(self):
        for start, end, expected in [(2015, 2026, True), (2020, 2020, True), (2021, 2026, False)]:
            with self.subTest(start=start, end=end):
                self.request.scope.year_from, self.request.scope.year_to = start, end
                self.request.scope.max_representative_works = 3
                works, notes = select_representative_works(self.entry, self.request, self.provider)
                self.assertEqual(len(works), 3)
                self.assertTrue(all(start <= w.year <= end for w in works))
                first = [w for w in works if w.teacher_role.is_first_author]
                self.assertEqual(bool(first), expected)
                if start == 2020:
                    self.assertEqual(first[0].authors, ['Kai Yu', 'Rao Ma', 'Kaiyu Shi', 'Qi Liu'])
                    self.assertEqual(first[0].doi, '10.1109/TASLP.2020.3015659')
                if not expected:
                    self.assertTrue(any('署名均非首位' in note for note in notes))

    def test_first_beyond_shortlist_respects_kind_cap_and_order(self):
        rows = [dict(title=title, authors=['Other', 'Kai Yu'], year=2025, venue='ACL')
                for title in ['Top survey'] + [f'Method {i}' for i in range(20)]]
        rows.append(dict(title='Older survey', authors=['Kai Yu'], year=2020, venue='Journal'))
        self.entry['_seed_papers'] = rows
        self.request.scope.max_representative_works = 3
        works, _ = select_representative_works(self.entry, self.request, self.provider)
        self.assertEqual([w.title for w in works], ['Method 0', 'Method 1', 'Older survey'])
        self.request.scope.max_representative_works = 1
        works, _ = select_representative_works(self.entry, self.request, self.provider)
        self.assertEqual([w.title for w in works], ['Older survey'])
