import json
import os
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

import ledger
from audit import pointer


class LedgerTests(unittest.TestCase):
    maxDiff = None
    @classmethod
    def setUpClass(cls):
        cls.view = ledger.load()
        cls.doc = json.loads((ledger.ROOT / 'ISSUE_LEDGER.json').read_bytes())
        cls.items = cls.doc['issues']
        cls.children = cls.doc['children']
        cls.raw = {r['cp']: json.loads((ledger.ROOT / r['path']).read_bytes())
                   for r in cls.view['manifest']['sources']}
        cls.orig = {i['id']: i for g in cls.view['history'] for i in g['items']}

    def test_identity(self):
        self.assertEqual(len(self.items), 142)
        self.assertEqual(self.items.keys(), self.orig.keys())
        self.assertEqual(Counter(r['kind'] for r in self.items.values()), dict(inventory=89, specific=53))
        for key, r in self.items.items():
            src = r['source']
            self.assertEqual(r['itemId'], key)
            self.assertEqual(pointer(self.raw[src['cp']], src['pointer']), self.orig[key]['quote'])
            self.assertEqual(r['characterIds'], [x['id'] for x in self.orig[key]['characters']])

    def test_complete_children(self):
        expected = set()
        for key, r in self.items.items():
            if r['kind'] == 'specific':
                continue
            raw = self.orig[key]['quote']
            root = r['source']['pointer']
            paths = {f'{root}/{name}/{n}' for name, values in raw.items()
                     if isinstance(values, list) for n in range(len(values))}
            paths.update(f'{root}/baseline/{dim}/{tag}' for dim, cells in
                         raw.get('baseline', {}).items() for tag in cells)
            ids = {f"CP{r['source']['cp']}{p}" for p in paths}
            self.assertCountEqual(r['childIds'], ids)
            expected.update(ids)
        self.assertEqual(expected, self.children.keys())
        self.assertEqual(Counter(c['field'] for c in self.children.values()),
                         dict(traits=1312, details=37, changes=22, review=60,
                              narrativeReview=51, baseline=106))

    def test_null_and_zero(self):
        zeros = absent = 0
        for c in self.children.values():
            obj = pointer(self.raw[c['cp']], c['pointer'])
            row = obj if isinstance(obj, dict) else {'value': obj}
            self.assertEqual(c['valuePresent'], 'value' in row)
            self.assertEqual(c['valueIsNull'], row.get('value') is None)
            self.assertEqual(c['risk'], row.get('risk'))
            self.assertNotIn('value', c)
            zeros += row.get('value') == 0
            absent += 'value' not in row
        self.assertGreater(zeros, 0)
        self.assertEqual(absent, 13)
        self.assertEqual(sum(bool(c['risk']) for c in self.children.values()), 175)

    def test_tag_and_dimension(self):
        for c in self.children.values():
            obj = pointer(self.raw[c['cp']], c['pointer'])
            if c['field'] == 'baseline':
                self.assertEqual(c['pointer'].split('/')[-2:], [c['dimension'], c['tag']])
            else:
                self.assertEqual(c['tag'], obj.get('t', obj.get('tag')))
                if c['dimensionSource'] == 'unique_L1_match':
                    fuzzy = self.view['candidate']['L1']['db']['characters'][c['characterId']]['fuzzy']
                    self.assertEqual([d for d in fuzzy if c['tag'] in fuzzy[d]], [c['dimension']])
                else:
                    self.assertEqual(c['dimension'], obj.get('d'))

    def test_references(self):
        self.assertEqual(sum(len(r['laterReferences']) for r in self.items.values()), 609)
        for key, row in self.items.items():
            for link, old in zip(row['laterReferences'], self.orig[key]['laterReferences'], strict=True):
                self.assertTrue(link['scope'])
                for name in ('cp', 'pointer', 'basis', 'tag'):
                    self.assertEqual(link[name], old.get(name))
                pointer(self.raw[link['cp']], link['pointer'])
            for uid in row['childIds']:
                c = self.children[uid]
                self.assertEqual(c['sameTagReferenceOrdinals'], [
                    n for n, ref in enumerate(row['laterReferences']) if ref['tag'] == c['tag']])
        for i in range(5):
            self.assertEqual(self.items[f'item/CP25/holds/{i}']['laterReferences'][0]['scope'],
                             'general_pending_only')
        for key, scope in ledger.LIMITS.items():
            self.assertEqual(self.items['item/'+key]['laterReferences'][0]['scope'], scope)

    def test_acyclic(self):
        self.assertGreater(sum(bool(c['relatedPrior']) for c in self.children.values()), 0)
        for key, c in self.children.items():
            seen = set()
            while key:
                self.assertNotIn(key, seen)
                seen.add(key)
                node = self.children[key]
                for field in ('characterId', 'dimension', 'tag'):
                    self.assertEqual(node[field], c[field])
                key = node['relatedPrior']

    def test_routes(self):
        for stage, count in [('CP49', 108), ('CP50', 7), ('research', 14), ('permanent', 27)]:
            keys = self.doc['routes'][stage]
            self.assertEqual(len(keys), count)
            self.assertCountEqual(keys, [k for k, r in self.view['index']['holdIndex'].items()
                                         if stage in r['stages']])
        self.assertEqual(self.doc['review']['mapping'], self.view['index']['CP50']['items'])
        for key, row in self.items.items():
            original = self.view['index']['holdIndex'][key]
            self.assertEqual(row['remaining'], original['unfinished'])
            self.assertEqual(row['statusBasis'], original['basis'])
            self.assertEqual(bool(row['permanentRestriction']), 'permanent' in original['stages'])
            if row['suggestedStatus'] == 'CALIBRATION':
                self.assertIn('CP49', original['stages'])
                self.assertNotIn('research', original['stages'])
                self.assertTrue(row['remaining'])
                self.assertEqual(row['kind'], 'specific')

    def test_aggregates(self):
        review = self.doc['review']
        self.assertEqual(len(review['byCharacter']), 65)
        self.assertEqual(len(review["evidenceGaps"]), 66)
        self.assertEqual(len(review["isolatedDetailIds"]), 24)
        self.assertEqual(len(review["riskFlags"]), 175)
        for uid, c in self.children.items():
            self.assertIn(uid, review['byTag'][c['tag']])
            self.assertIn(uid, review['byCharacter'][str(c['characterId'])]['features'][c['tag']])
        for key, row in self.items.items():
            for i in row['characterIds']:
                self.assertIn(key, review['byCharacter'][str(i)]['itemIds'])

    def test_no_auto_adoption(self):
        self.assertFalse(self.doc['numericAdoption'])
        for row in list(self.items.values()) + list(self.children.values()):
            self.assertEqual(row['initialStatus'], 'OPEN')
            self.assertIsNone(row['finalStatus'])
            self.assertIn(row['suggestedStatus'], ('CALIBRATION', 'OPEN'))
        for ref in self.doc['unadoptedProposalPointers']:
            pointer(self.view, ref)
        for entry in self.doc['inheritance']:
            self.assertFalse(entry['valuesAdopted'])
            if entry['source'].startswith('/'):
                pointer(self.view, entry['source'])
            else:
                self.assertTrue((ledger.ROOT / entry['source'].split('#')[0]).exists())

    def test_reopen_guard(self):
        event = dict(reason='test', oldBasis='old', newBasis='new', impact='fixture',
                     authorization='fixture', trigger='new_evidence')
        for state in ledger.CLOSED:
            for field in event:
                with self.assertRaises(ValueError):
                    ledger.check_transition(state, 'OPEN', {**event, field: ''})
            ledger.check_transition(state, 'OPEN', event)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'prior.json'
            old = json.loads(json.dumps(self.doc))
            next(iter(old['children'].values()))['finalStatus'] = 'RESOLVED'
            path.write_text(json.dumps(old))
            saved = path.read_bytes()
            with self.assertRaises(ValueError):
                ledger.write_ledger(path, self.doc)
            self.assertEqual(saved, path.read_bytes())

    def test_rebuild(self):
        for seed in ('37', '101'):
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / 'ISSUE_LEDGER.json'
                subprocess.run([sys.executable, '-B', Path(ledger.__file__), '--out', out],
                               cwd=tmp, env=dict(os.environ, PYTHONHASHSEED=seed), check=True)
                self.assertEqual(out.read_bytes(), (ledger.ROOT / out.name).read_bytes())


if __name__ == '__main__':
    unittest.main()
