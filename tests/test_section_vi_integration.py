"""在服务边界提供固定数据，保留真实的引用检索、预算、分类与报告流程。"""
import json
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import MagicMock, Mock, patch

from backend.agent import workflow
from backend.schemas import RepresentativeWork, ResearchRequest
from backend.services.fulltext import FullTextResult


class SectionVIIntegrationTests(unittest.TestCase):
    def test_zero_budget_with_github(self):
        self.check_workflow(budget=0, github=True, stars=371, openalex=False)

    def test_one_call_with_openalex(self):
        self.check_workflow(budget=1, github=False, stars=54, openalex=True)

    def check_workflow(self, *, budget, github, stars, openalex):
        work = RepresentativeWork(paper_id='target', title='A Dataset for Parsing Tables',
                                  authors=['Alice Carter'], year=2020, source='seed')
        request = ResearchRequest(target={'name': 'Alice Carter'}, scope={
            'max_model_calls': budget, 'investigate_github': github, 'github_min_stars': stars,
            'investigate_external': False,
            'use_openalex_citations': openalex, 'max_fulltext_per_work': 2, 'max_citing_per_work': 2,
        })
        quote = 'We use the dataset [8] for evaluation.'
        fulltext = FullTextResult(ok=True, pages=[f'{quote}\nReferences\n[8] {work.title}.'],
                                  source_url='https://example.org/paper.pdf', version='fixture')
        # 模型把使用数据集误判为采用方法；真实分类器须回查引文并纠正标签。
        answer = {'citation_type': 'METHOD_ADOPTION', 'citation_types': ['METHOD_ADOPTION'],
                  'stance': 'POSITIVE', 'confidence': 0.98, 'evidence_quote': quote}
        response = Mock(status_code=200)
        response.json.return_value = {'choices': [{'message': {'content': json.dumps(answer)}}]}
        search_response = Mock(status_code=200)
        search_response.json.return_value = {'items': [{'full_name': 'fixture/tables',
            'stargazers_count': 500, 'fork': False}]}
        readme = MagicMock(status_code=200)
        readme.iter_content.return_value = [f'We use {work.title} by Alice Carter.'.encode()]

        with tempfile.TemporaryDirectory() as tmp, ExitStack() as stack:
            root = Path(tmp)
            install = stack.enter_context
            install(patch.multiple(workflow.settings, outputs_dir=root, http_cache_dir=root / 'http',
                                   pdf_cache_dir=root / 'pdf', llm_api_key='fixture', openalex_api_key='fixture'))
            install(patch.object(workflow, 'HttpClient', autospec=True))
            install(patch.object(workflow, 'Registry', autospec=True))
            honors = install(patch.object(workflow, 'Honors', autospec=True))
            honors.return_value.evidence_metadata.return_value = {'honor_records': []}
            install(patch.object(workflow, 'resolve_scholar', return_value={
                'entry': {'name': 'Alice Carter'}, 'method': 'registry', 'status': 'resolved'}))
            install(patch.object(workflow, 'select_representative_works', return_value=([work], [])))
            install(patch.object(workflow.SemanticScholar, 'get_citations', return_value=[{
                'paperId': 's2-citing', 'title': 'Evaluating Table Parsing', 'year': 2023,
                'authors': [{'name': 'Bob Bell'}], 'citationCount': 50}]))
            find = install(patch.object(workflow.OpenAlex, 'find_work', return_value={'paper_id': 'W1'}))
            citations = install(patch.object(workflow.OpenAlex, 'citations_of', return_value=[{
                'paper_id': 'oa-citing', 'title': 'Supplementary Uses', 'year': 2024, 'authors': ['C. Chen']}]))
            install(patch.object(workflow, 'acquire_fulltext', return_value=fulltext))
            post = install(patch('backend.services.classify.requests.post', return_value=response))
            session = install(patch('backend.services.github_impact.requests.Session'))
            get = session.return_value.__enter__.return_value.get
            get.side_effect = [search_response, readme]

            result = workflow.run_research(request, run_id=f'section_vi_{budget}')
            out = root / result.run_id

            def archived(filename):
                return json.loads((out / filename).read_text(encoding='utf-8'))

            self.assertEqual(result.status, 'completed')
            self.assertEqual(post.call_count, budget)
            rows = [json.loads(line) for line in (out / 'trace.jsonl').read_text(encoding='utf-8').splitlines()]
            sends = [r for r in rows if r['step'] == 'SOURCE_REQUEST']
            self.assertEqual([r['tool_args']['operation'] for r in sends],
                             (['repository_search', 'repository_readme'] if github else []) + ['chat_completions'] * budget)
            self.assertTrue(all(r['action'] == 'HTTP_ATTEMPT' for r in sends))
            self.assertEqual(result.coverage.model_calls, budget)
            if openalex:
                find.assert_called_once_with(work.title, work.doi)
                citations.assert_called_once()
                self.assertEqual(citations.call_args.args, ('W1',))
            else:
                find.assert_not_called()
                citations.assert_not_called()
            impact = archived('representative_works.json')[0]['github_impact']
            self.assertEqual(impact['min_stars'], stars)
            if github:
                self.assertIn(f'stars:>={stars} ', get.call_args_list[0].kwargs['params']['q'])
                self.assertEqual(impact['status'], 'matched')
                self.assertEqual(impact['repositories'][0]['relationship'], 'reuse_claim')
            else:
                session.assert_not_called()
                self.assertEqual(impact['reason'], 'disabled')

            evidence = archived('evidence.json')
            by_paper = {row['citing_paper_id']: row for row in evidence}
            expected_ids = {'s2-citing', 'oa-citing'} if openalex else {'s2-citing'}
            self.assertEqual(set(by_paper), expected_ids)
            self.assertEqual(len(evidence), len(expected_ids))
            for paper_id, row in by_paper.items():
                classified = bool(budget and paper_id == 's2-citing')
                self.assertEqual(row['target_paper_id'], work.paper_id)
                self.assertEqual(row['verification_status'], 'VERIFIED_FULLTEXT')
                self.assertTrue(row['context_position'])
                self.assertEqual(row['citation_type'], 'DATASET_REUSE_ONLY' if classified else 'UNKNOWN')
                self.assertEqual(row['verified_quote'], quote if classified else '')
                self.assertEqual(row['quote_verified'], classified)

            coverage = archived('coverage.json')
            self.assertEqual(coverage, result.coverage.model_dump(mode='json'))
            self.assertEqual(coverage['positive_evidence'], 0)
            self.assertEqual(coverage['candidates_selected'], len(expected_ids))
            archive = archived('input.json')
            self.assertEqual(archive['scope'], request.scope.model_dump())
            scope = archive['investigation_scope']
            self.assertEqual(scope['实际模型调用（次，含重试）'], post.call_count)
            self.assertEqual(scope['GitHub 高星阈值'], stars)
            self.assertEqual(scope['GitHub 调查开关'], github)
            self.assertEqual(scope['OpenAlex 引用候选开关（不影响身份解析）'], openalex)
            self.assertEqual(Path(result.report_url), out / 'report.html')
            for path in (Path(result.report_url), out / 'raw_report.md'):
                report = path.read_text(encoding='utf-8')
                self.assertIn('正向证据 0 条', report)
                for row in evidence:
                    self.assertIn(f"{result.run_id}/{row['evidence_id']}", report)
                self.assertEqual('fixture/tables' in report, github)
