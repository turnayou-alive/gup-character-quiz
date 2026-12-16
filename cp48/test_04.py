import copy
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import final_review as final
from audit import ROOT, read, pointer


class FinalReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = final.load()
        cls.data = cls.view['candidate']
        cls.review = cls.view['review']
        cls.index = cls.view['index']
        cls.old = read(ROOT / 'candidate.json')
        cls.docs = {r['cp']: read(ROOT.parent / r['path']) for r in cls.view['manifest']['sources']}
        cls.docs['producer-04'] = read(ROOT / 'producer-04.json')

    def test_baseline(self):
        self.assertEqual(len(self.docs), 34)
        self.assertEqual(self.data['L1'], self.old['L1'])
        self.assertEqual(sorted(r['id'] for r in self.data['L2']), list(range(65)))
        for r, old in zip(self.data['L2'], self.old['L2'], strict=True):
            self.assertEqual(r['traits'], old['traits'])
        self.assertEqual(sum(len(r['traits']) for r in self.data['L2']), 1363)
        self.assertEqual(self.data['L4'], self.old['L4'])

    def test_current_and_history(self):
        self.assertEqual(len(self.data['L3']), 275)
        self.assertEqual(len(self.review['records']), 243)
        self.assertEqual(len(self.index['CP49']['pendingDetails']), 219)
        self.assertEqual(len(self.index['CP49']['unvaluedOfficial']), 5)
        self.assertEqual(self.review['producerObservation'], read(ROOT / 'producer-03b.json'))
        self.assertEqual(len(self.review['groups']), 15)
        records = copy.deepcopy(self.review['records'])
        decisions = {d['detailId']: d for d in self.docs['producer-04']['decisions'] if 'detailId' in d}
        for row in records:
            if row['detailId'] in decisions:
                self.assertEqual(row.pop('producerDecision04'), decisions.pop(row['detailId']))
        self.assertFalse(decisions)
        self.assertEqual(records, read(ROOT / 'review-03c.json')['records'])

    def test_immutable_feedback(self):
        self.assertEqual(self.index['producer'], self.docs['producer-04'])
        with tempfile.TemporaryDirectory() as tmp, patch.object(final, 'ROOT', Path(tmp)):
            with self.assertRaises(FileNotFoundError):
                final.load()
        with tempfile.TemporaryDirectory() as tmp, patch.object(final, 'ROOT', Path(tmp)):
            (Path(tmp) / 'producer-04.json').write_text('{}')
            with self.assertRaises(ValueError):
                final.load()

    def test_no_adoption(self):
        extra = self.review['supplements']
        self.assertEqual(len(extra), 6)
        self.assertEqual([r['proposedValue'] for r in extra], [1]*5 + [.95])
        self.assertTrue(all(r['value'] is None and not r['scoring'] and not r['formalMappingEligible']
                            for r in extra))
        plan = self.index['CP49']['proposalReview']
        self.assertEqual([r['proposedValue'] for r in plan['newProposals']], [.95, 1, .45])
        self.assertTrue(all(not r['adopted'] and not r['formalMappingEligible']
                            for r in plan['newProposals']))
        self.assertIsNone(plan['showcaseReview']['newValue'])
        self.assertEqual(plan['profileReview']['decision'], 'prefer_gentle_profile')
        self.assertEqual(plan['bermudaReview']['retain']['generalCaretaking'], None)
        self.assertEqual(self.index['CP50']['intentProposal']['withCharacterId'], 33)

    def test_holds(self):
        self.assertEqual(self.view['history'], read(ROOT / 'hold-review.json'))
        items = self.index['holdIndex']
        self.assertEqual(len(items), 142)
        self.assertEqual(sum(i['group'].endswith('/rows') for i in items.values()), 89)
        for group in self.view['history']:
            for n, item in enumerate(group['items']):
                row = items[item['id']]
                self.assertEqual(row['ordinal'], n)
                self.assertEqual(row['laterReferences'], item['laterReferences'])
                self.assertEqual(item['quote'], pointer(self.docs[group['cp']], item['pointer']))
                self.assertTrue(row['stages'] and row['basis'] and row['disposition'])
                self.assertFalse(row['blocksCP49'])
                self.assertEqual(item['status'], 'pending')
                if 'research' in row['stages'] or 'CP49' in row['stages']:
                    self.assertTrue(row['unfinished'])

    def test_mixed(self):
        mixed = self.index['mixedIndex']
        self.assertEqual(len(mixed), 28)
        for d in self.review['records']:
            if d['attributionScope'] != 'mixed':
                continue
            info = mixed[d['detailId']]
            self.assertTrue(info['references'] and info['limitation'])
            self.assertFalse(info['formalMappingEligible'])
            for ref in info['references']:
                self.assertEqual(pointer(self.docs[ref['cp']], ref['pointer']), ref['original'])
        refs = mixed['36:/details/1:40:reconnaissance_contribution']['references']
        self.assertEqual(refs[1]['layer'], 'mismatch')
        self.assertTrue(refs[1]['contextOnly'])

    def test_missing_pointer(self):
        docs = copy.copy(self.docs)
        docs[13] = {}
        issues = []
        info = final.mixed(self.review['records'], docs, issues)
        self.assertEqual(len(issues), 4)
        self.assertTrue(all(v['references'][0]['layer'] == 'unresolved'
                            for key, v in info.items() if key.startswith('13:')))

    def test_mapping(self):
        self.assertEqual(len(self.index['CP50']['pendingL4']), 27)
        self.assertEqual(len(self.data['L5']), 116)
        self.assertEqual(sum(bool(r['eligibility']['blockedRefs']) for r in self.data['L5']), 10)
        for old, row in zip(self.old['L5'], self.data['L5'], strict=True):
            self.assertEqual(old['detailRefs'], row['detailRefs'])
            self.assertFalse(row['eligibility']['formalMappingEligible'])
        self.assertTrue(all(g['independentScoring'] is False for g in self.review['groups']))

    def test_rebuild(self):
        hashes = []
        for seed in ('19', '87'):
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, '-B', ROOT / 'final_review.py', '--full', '--out', tmp],
                               env=dict(os.environ, PYTHONHASHSEED=seed), cwd=tmp, check=True)
                raw = (Path(tmp) / 'full-04.json').read_bytes()
                hashes.append(hashlib.sha256(raw).hexdigest())
                self.assertEqual(json.loads(raw)['index'], read(ROOT / 'review-04.json'))
        self.assertEqual(hashes[0], hashes[1])
        print('full SHA256', hashes[0])


if __name__ == '__main__':
    unittest.main()
