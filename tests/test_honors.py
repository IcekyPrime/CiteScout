import json
import unittest
from types import SimpleNamespace

from backend.providers import OpenAlex, SemanticScholar, ProviderError
from backend.schemas import Scope
from backend.services.citations import find_citations
from backend.services.honors import AAAI, Honors


ROLL = '''<h1>Elected AAAI Fellows</h1><h2>Elected in 2010</h2>
<p>Pedro Domingos,&nbsp;<em>University of Washington</em><br>For contributions to AI.</p>
<p>Other Person <em>Another University</em><br>For collaborating with Mention Only.</p>
<p><a href="/mention">Mention Only</a></p>'''


class Official:
    def get_text(self, url, **kwargs):
        assert url == AAAI
        return ROLL

    def get_json(self, url, **kwargs):
        return {'authorId': '12', 'name': 'Pedro Domingos', 'affiliations': ['University of Washington']}


class HonorTests(unittest.TestCase):
    def test_outside_registry_without_fulltext(self):
        honors = Honors(Official())
        s2 = SimpleNamespace(get_citations=lambda *a, **kw: [dict(paperId='citing', title='Paper',
                             authors=[dict(name='Pedro Domingos', authorId='12')])])
        work = SimpleNamespace(paper_id='target', year=None)
        selected, meta = find_citations(work, Scope(), s2, honors)
        self.assertEqual(selected[0].notable_authors, ['Pedro Domingos'])
        record, = json.loads(json.dumps(meta['evidence_metadata']['citing']))['honor_records']
        self.assertEqual((record['source_url'], record['status'], record['title']), (AAAI, 'verified', 'AAAI Fellow（2010）'))
        self.assertTrue(record['identity_url'].endswith('/12'))

    def test_mentions_self_reports_namesakes_and_id_conflicts(self):
        honors = Honors(Official())
        def lookup(name, **extra):
            row = {'name': name, 'openalex_id': 'A1', **extra}
            return honors.evidence_metadata([name], [row])['honor_records'][0]
        self.assertEqual(lookup('Mention Only')['status'], 'unverified')
        self.assertEqual(lookup('Dan Jurafsky')['status'], 'candidate')
        self.assertEqual(lookup('Pedro Domingos', institutions=['Washington University'])['status'], 'candidate')
        row = dict(name='Pedro Domingos', openalex_id='A1', institutions=['University of Washington'])
        self.assertEqual(honors.evidence_metadata([row['name']], [row, {**row, 'openalex_id':'A2'}])['honor_records'][0]['status'], 'candidate')
        self.assertFalse(honors.check(['Pedro Domingos'])[0])

    def test_profile_mismatch_budget_and_outage(self):
        for author_id, budget in [('13', 1), ('12', 0)]:
            honors = Honors(Official(), budget)
            row = dict(name='Pedro Domingos', s2_id=author_id)
            self.assertEqual(honors.evidence_metadata([row['name']], [row])['honor_records'][0]['status'], 'candidate')
        class Unavailable(Official):
            def get_text(self, *args, **kwargs):
                raise ProviderError('aaai', 'limited', 429)
        row = dict(name='Pedro Domingos', openalex_id='A1', institutions=['University of Washington'])
        rec, = Honors(Unavailable()).evidence_metadata([row['name']], [row])['honor_records']
        self.assertEqual(rec['status'], 'unverified')
        self.assertIn('429', rec['reason'])

    def test_openalex_authorship_binding(self):
        paper = OpenAlex.to_paper({'authorships': [dict(author=dict(id='https://openalex.org/A1', display_name='Pedro Domingos'),
                                                        institutions=[dict(display_name='University of Washington')])]})
        rec, = Honors(Official()).evidence_metadata(paper['authors'], paper['author_identities'])['honor_records']
        self.assertEqual((rec['status'], rec['identity_url']), ('verified', 'https://openalex.org/A1'))
        s2 = SemanticScholar.to_paper({'authors':[dict(name='Other Person', authorId='25')]})
        self.assertEqual(s2['author_identities'][0]['s2_id'], '25')
