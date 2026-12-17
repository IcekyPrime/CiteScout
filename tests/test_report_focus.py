"""同一组归档证据的报告对照，不依赖网络或模型。"""
import json
import tempfile
import unittest
from pathlib import Path

from backend.schemas import Coverage, Evidence, Focus, RepresentativeWork, ResearchRequest
from backend.services.report import render_reports


class ReportFocusTests(unittest.TestCase):
    def render(self, focus):
        work = RepresentativeWork(paper_id='w', title='<script>work</script>', source='seed', abstract='We propose a bilingual aligner.', github_impact={
            'status': 'ok', 'repositories': [{'full_name': 'org/code', 'relationship': 'mention',
            'quote': '<script>readme</script>', 'url': 'javascript:alert(1)'}]})
        rows = []
        for index, (label, quote) in enumerate([
            ('METHOD_ADOPTION', 'We adopt the aligner only for short queries.'),
            ('METHOD_EXTENSION', 'We extend the encoder for multilingual retrieval.'),
            ('POSITIVE_ASSESSMENT', 'There is no such sentence in the source.'),
        ], 1):
            rows.append(Evidence(evidence_id=f'E0{index}', target_paper_id='w', target_title=work.title,
                citing_paper_id=str(index), citing_title=f'Paper {index}', citing_authors=['A'],
                context_position='p.2', citation_type=label, citation_types=[label], quote_verified=True,
                verified_quote=quote, citation_context=quote if index < 3 else 'Different text here.',
                verification_status='VERIFIED_FULLTEXT'))
        rows[0].honor_checks = [{'name': 'A', 'status': 'verified', 'title': 'Fellow', 'source_url': 'https://example.org/fellow'},
                                {'name': 'Unverified Person', 'status': 'unverified'}]
        with tempfile.TemporaryDirectory() as tmp:
            request = ResearchRequest(target={'name': 'Test'}, focus=Focus(**{k: k == focus for k in Focus.model_fields}))
            md, html = render_reports(Path(tmp), 'run_A', 'now', request, {'name': 'Test'}, [work], rows,
                                      Coverage(model_calls=4, positive_evidence=3), [], [], {})
            return (md.read_text(encoding='utf-8'), html.read_text(encoding='utf-8'),
                    json.loads((Path(tmp) / 'input.json').read_text(encoding='utf-8')))

    def test_focus_changes_lead_not_counts(self):
        for key, lead, other in [('method_adoption', 'E01', 'E02'), ('research_extension', 'E02', 'E01')]:
            md, html, archive = self.render(key)
            for output in (md, html):
                self.assertLess(output.index(f'run_A/{lead}'), output.index(f'run_A/{other}'))
                self.assertIn('正向证据 3 条', output)
                self.assertIn('We propose a bilingual aligner.', output)
                self.assertIn('run_A/representative_works.json#w/abstract', output)
                self.assertIn('only for short queries', output)
                self.assertIn('采用的对象是“the aligner”', output)
                self.assertNotIn('There is no such sentence', output)
                self.assertIn('署名不等于个人表态', output)
                self.assertNotIn('Unverified Person', output)
                self.assertIn('org/code', output)
                self.assertIn('分类文献独立硬上限', output)
            self.assertNotIn('<script>', html)
            self.assertNotIn('href="javascript:', html)
            self.assertIn('&lt;script&gt;readme', html)
            scope = archive['investigation_scope']
            self.assertEqual(4, scope['实际模型调用（次，含重试）'])
            self.assertEqual(['seed'], scope['入选论文来源'])
            self.assertEqual(key, next(k for k,v in archive['focus'].items() if v))

    def test_missing_focus_does_not_invent_a_finding(self):
        md, html, _ = self.render('positive_assessment')
        for output in (md, html):
            self.assertIn('当前关注方向没有可核实的结论', output)
            self.assertNotIn('run_A/E03', output)
