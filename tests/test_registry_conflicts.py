import unittest

from backend.schemas import ScholarInput
from backend.services.registry import Registry


class RegistryConflictTests(unittest.TestCase):
    def setUp(self):
        self.registry = Registry()

    def test_primary_name_conflicts_with_alias_identifier(self):
        for field, value in [('orcid', '0000-0001-7423-617X'), ('openalex_id', 'A5100329117')]:
            with self.subTest(field=field):
                result = self.registry.inspect(ScholarInput(name='Kai Yu', aliases=['Xie Chen'], **{field: value}))
                self.assertEqual(result['status'], 'needs_review')
                self.assertIsNone(result['entry'])
                names = {entry['english_name'] for entry in result['candidates']}
                self.assertTrue({'Kai Yu', 'Xie Chen'} <= names)
                for clue in ('Kai Yu', 'Xie Chen', field):
                    self.assertIn(clue, '\n'.join(result['evidence']))

    def test_conflicting_homepage_with_and_without_identifier(self):
        known = 'https://chenxie95.github.io/'
        other = known + 'another-person'
        for fields in ({}, {'openalex_id': 'A5100329117'}):
            with self.subTest(fields=fields):
                result = self.registry.inspect(ScholarInput(name='Xie Chen', homepage=other, **fields))
                self.assertEqual(result['status'], 'needs_review')
                self.assertIsNone(result['entry'])
                self.assertIn('xie-chen', [e['id'] for e in result['candidates']])
                self.assertIn(other, '\n'.join(result['evidence']))
                self.assertTrue(result['conflicts'])

    def test_equivalent_homepage(self):
        result = self.registry.inspect(ScholarInput(name='Xie Chen', homepage='HTTP://CHENXIE95.GITHUB.IO'))
        self.assertEqual(result['status'], 'resolved')
