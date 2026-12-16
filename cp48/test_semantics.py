import copy
import os
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from semantics import ROOT, compile_review, effective, pointer, read


class SemanticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = effective()
        cls.decisions = read(ROOT / 'decisions-03a.json')
        cls.groups = read(ROOT / 'groups-03a.json')
        cls.result = compile_review(cls.data, cls.decisions, cls.groups)
        cls.rows = {r['detailId']: r for r in cls.result['records']}

    def test_snapshot(self):
        self.assertEqual(self.data, effective())
        self.assertEqual(len(self.rows), 243)
        self.assertEqual(Counter(r['state'] for r in self.rows.values()), dict(
            candidate=219, unknown=15, withdrawn=5, superseded=1, hypothesis_not_scoring=3))
        self.assertEqual(self.result['reviewCounts'], dict(pending=195, scope_confirmed=48))
        self.assertEqual(self.result['unmatched'], [])
        self.assertEqual(self.result['scopeCounts'], dict(
            unresolved=195, individual=12, crew=12, mixed=4, directed=11, shared_individual=6, pair=3))
        self.assertEqual({d['detailId'] for d in self.decisions},
                         {k for k, r in self.rows.items() if r['reviewStatus'] == 'scope_confirmed'})
        for row in self.rows.values():
            if row['reviewStatus'] == 'pending':
                self.assertEqual(row['attributionScope'], 'unresolved')
            self.assertEqual(row['calibrationStatus'], 'pending')
            self.assertEqual(row['evidenceStatus'], 'not_independently_verified')

    def test_provenance(self):
        docs = {x['cp']: read(ROOT.parent / x['path'])
                for x in read(ROOT / 'source-manifest.json')['sources']}
        for d in self.data['L3']:
            if d.get('supersededBy'):
                self.assertNotIn(d['detailId'], self.rows)
                continue
            row = self.rows[d['detailId']]
            ref = row['sourceReferences'][0]
            self.assertEqual((ref['cp'], ref['characterId'], ref['tag'], row['originalScope']),
                             (d['sourceCP'], d['characterId'], d['tag'], d['scope']))
            pointer(docs[ref['cp']], ref['pointer'])
            if d['sourcePath'].startswith('/nekonya/details/'):
                self.assertEqual(row['attributionScope'], 'individual')

    def test_duplicate_and_wrong_source(self):
        with self.assertRaises(ValueError):
            compile_review(self.data, self.decisions * 2, self.groups)
        bad = copy.deepcopy(self.decisions)
        bad[0]['sourceReferences'][0]['pointer'] = '/details/0'
        with self.assertRaises(ValueError):
            compile_review(self.data, bad, self.groups)

    def test_no_guess(self):
        data = copy.deepcopy(self.data)
        key = self.decisions[0]['detailId']
        record = next(d for d in data['L3'] if d['detailId'] == key)
        data['L3'].append(dict(record, detailId='ambiguous'))
        result = compile_review(data, self.decisions, self.groups)
        self.assertEqual(result['unmatched'][0]['matchCount'], 2)
        self.assertEqual(result['reviewCounts']['scope_confirmed'], 47)
        missing = copy.deepcopy(self.decisions)
        missing[0]['sourceReferences'][0]['tag'] = 'missing'
        result = compile_review(self.data, missing, self.groups)
        self.assertEqual(result['unmatched'][0]['matchCount'], 0)

    def test_groups(self):
        self.assertEqual(len(self.groups), 11)
        for g in self.groups:
            self.assertFalse(g['independentScoring'])
            self.assertEqual(g['reviewStatus'], 'pending')
            self.assertCountEqual(g['detailIds'], [k for k, r in self.rows.items()
                                                   if g['groupId'] in r['evidenceGroupIds']])
        bad = copy.deepcopy(self.groups)
        bad[0]['detailIds'].append('missing')
        with self.assertRaises(ValueError):
            compile_review(self.data, self.decisions, bad)

    def test_isolation(self):
        old = read(ROOT / 'review-02.json')['isolatedL3']
        for key, row in self.rows.items():
            self.assertEqual(row['isolationReason'], old.get(key))
            self.assertFalse(row['formalMappingEligible'])
        self.assertTrue(all(r['status'] == 'pending_mapping' for r in self.data['L4'] + self.data['L5']))
        self.assertFalse(any(r['eligibility']['formalMappingEligible'] for r in self.data['L5']))

    def test_support_does_not_calibrate(self):
        decisions = copy.deepcopy(self.decisions)
        decisions[0]['evidenceStatus'] = 'supported'
        report = compile_review(self.data, decisions, self.groups)
        row = next(r for r in report['records'] if r['detailId'] == decisions[0]['detailId'])
        self.assertEqual(row['calibrationStatus'], 'pending')
        self.assertFalse(row['formalMappingEligible'])
        self.assertNotIn('value', row)
        self.assertEqual(self.data, effective())

    def test_reproduction(self):
        for seed in ('17', '97'):
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, '-B', ROOT / 'semantics.py', '--out', tmp],
                               cwd=tmp, env=dict(os.environ, PYTHONHASHSEED=seed), check=True)
                self.assertEqual((Path(tmp) / 'review-03a.json').read_bytes(),
                                 (ROOT / 'review-03a.json').read_bytes())


if __name__ == '__main__':
    unittest.main()
