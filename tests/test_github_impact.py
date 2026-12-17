import os
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import requests

from backend.services import github_impact as gh


class GitHubImpactTest(unittest.TestCase):
    def setUp(self):
        self.paper = SimpleNamespace(title='Attention Is All You Need', authors=['Ashish Vaswani'],
                                     arxiv_id='1706.03762v2', acl_id='P19-1001', doi='10.1234/abcd')

    def evidence(self, text, fork=False):
        return gh._evidence(self.paper, gh._identifiers(self.paper), text, fork)

    def test_exact_identity_and_homonyms(self):
        for text in ['arXiv:1706.037620', 'https://doi.org/10.1234/abcd-other',
                     'Attention Is All You Need by Someone Else', 'Attention Is All You Need by Ashish Vaswanian']:
            self.assertIsNone(self.evidence(text))
        for text, kind in [('https://arxiv.org/pdf/1706.03762v3.pdf', 'arxiv'),
                           ('https://doi.org/10.1234/abcd', 'doi'), ('https://aclanthology.org/P19-1001/', 'acl'),
                           ('Attention Is All You Need (Ashish Vaswani)', 'title_author')]:
            self.assertEqual(self.evidence(text)['matched_by'], kind)

    def test_classifies_only_direct_statements(self):
        target = '[Attention Is All You Need](https://arxiv.org/abs/1706.03762)'
        for prefix, expected in [('We use ', 'reuse_claim'), ('We do not use ', 'mention'),
                                 ('References: ', 'mention'), ('We use Another Paper; see ', 'mention'),
                                 ('This repository contains the official code for ', 'official_claim'),
                                 ('This is a PyTorch implementation of the Transformer model in ', 'reuse_claim')]:
            self.assertEqual(self.evidence(prefix + target)['relationship'], expected)
        self.assertEqual(self.evidence('We use '+target, True)['relationship'], 'fork')

    @patch.object(gh.requests, 'Session')
    def test_disabled_and_missing_identity_skip_network(self, session):
        self.assertEqual(gh.investigate_github_impact(self.paper, enabled=False)['status'], 'not_checked')
        self.paper.arxiv_id = self.paper.acl_id = self.paper.doi = ''
        self.paper.authors = []
        self.assertEqual(gh.investigate_github_impact(self.paper)['reason'], 'insufficient_identity')
        session.assert_not_called()

    @patch.object(gh.requests, 'Session')
    def test_no_match_query_budget_and_threshold(self, session):
        get = session.return_value.__enter__.return_value.get
        response = MagicMock(status_code=200)
        response.json.return_value = {'items': [{'full_name':'org/low', 'stargazers_count':599}]}
        get.return_value = response
        result = gh.investigate_github_impact(self.paper, min_stars=600)
        self.assertEqual(result['status'], 'no_match')
        self.assertEqual(get.call_count, 2)
        self.assertTrue(all('stars:>=600' in q for q in result['queries']))

    @patch.object(gh.requests, 'Session')
    def test_partial_results_survive_quota_and_network_errors(self, session):
        get = session.return_value.__enter__.return_value.get
        search = MagicMock(status_code=200)
        search.json.return_value = {'items': [{'full_name':'org/repo', 'stargazers_count':100, 'fork':False}]}
        readme = MagicMock(status_code=200)
        readme.iter_content.return_value = [b'We use arXiv:1706.03762']
        for error, status in [(MagicMock(status_code=403, headers={'X-RateLimit-Remaining':'0'}), 'rate_limited'),
                              (requests.Timeout(), 'unavailable')]:
            get.side_effect = [search, readme, error]
            result = gh.investigate_github_impact(self.paper)
            self.assertEqual(result['status'], status)
            self.assertEqual(result['repositories'][0]['relationship'], 'reuse_claim')

    @unittest.skipUnless(os.getenv('GITHUB_IMPACT_LIVE') == '1', 'opt-in live GitHub API check')
    def test_real_github(self):
        self.paper.doi = self.paper.acl_id = ''
        result = gh.investigate_github_impact(self.paper)
        self.assertIn(result['status'], ('matched', 'partial'), result)
        self.assertTrue(result['repositories'], result)
        for repo in result['repositories']:
            self.assertGreaterEqual(repo['stars'], result['min_stars'])
            self.assertTrue(repo['quote'])
