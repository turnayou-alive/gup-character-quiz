"""Check the read-only inheritance index against the accepted CP49A artifacts."""
import json
import unittest
from collections import Counter

if __package__:
    from . import score_inheritance as scores
else:
    import score_inheritance as scores


def read(file):
    return json.loads((scores.ROOT / file).read_bytes())


class InheritanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = read(scores.SOURCE)
        cls.doc = read('cp49/CP49B-01-index.json')
        cls.rows = cls.doc['rows']

    def test_export(self):
        self.assertEqual(scores.build(), self.doc)
        self.assertEqual(set(self.rows), set(self.base['rows']))
        self.assertEqual({i for x in self.rows.values() for i in x['members']}, set(range(65)))
        self.assertEqual(len(self.rows), 1647)
        self.assertEqual(self.doc['counts'], dict(direct=8, scoped=4, baseline=1102,
                                                  historical=469, isolated=64))
        for section in ('classes', 'uses'):
            self.assertEqual(sorted(sum(self.doc[section].values(), [])), sorted(self.rows))

    def test_preservation(self):
        for k, x in self.rows.items():
            old = self.base['rows'][k]
            for field in scores.FIELDS:
                self.assertEqual(x[field], old[field], (k, field))
            self.assertEqual(x['snapshot'].split('#/rows/', 1)[1].replace('~1', '/').replace('~0', '~'), k)
            if x['inheritance'] != 'direct':
                self.assertIsNone(x['futureMappingValue'])
            if x['inheritance'] == 'baseline':
                self.assertEqual((x['authority'], x['effective']), ('inherited_baseline', x['baseline']))

    def test_decision_values(self):
        checked = set()
        for name in ('CP49A-03-DECISIONS', 'CP49A-ADDITIONAL-DECISIONS'):
            path = 'cp49/'+name+'.json'
            for pos, d in enumerate(read(path)['decisions']):
                uid = d['originalId']
                checked.add(uid)
                x = self.rows[uid]
                self.assertEqual(x['approvalRef'], path+'#/decisions/'+str(pos))
                self.assertEqual(x['approvedCandidate'], d['approvedCandidate'])
                self.assertIn(d['restriction'], x['limitation'])
                if uid in self.doc['classes']['direct']:
                    self.assertEqual(x['futureMappingValue'], d['approvedCandidate'])
                    self.assertEqual(x['comparison'], 'same_key')
        self.assertEqual(len(checked), 14)
        self.assertEqual(checked, {i for i, x in self.rows.items() if x['approvedCandidate'] is not None})

    def test_scoped(self):
        scoped = [self.rows[k] for k in self.doc['classes']['scoped']]
        self.assertEqual({x['scope'] for x in scoped}, {'crew', 'pair', 'directed', 'mixed'})
        self.assertEqual(self.rows['30:/ogin:32:giri']['approvalRef'],
                         'optimization-st-gloriana-evidence-31.json#/giri')
        for x in self.rows.values():
            if x['scope'] not in (None, 'individual'):
                self.assertIsNone(x['futureMappingValue'])
        self.assertEqual(sum(x['comparison'] == 'scope_review' for x in scoped), 4)

    def test_isolation_and_zero(self):
        seen = Counter()
        for uid in self.doc['classes']['isolated']:
            x = self.rows[uid]
            seen[x['category']] += 1
            self.assertIsNone(x['effective'])
            self.assertEqual(x['comparison'], 'excluded')
        self.assertEqual(seen, {'B': 43, 'E': 21})
        self.assertEqual(len(self.doc['evidence']['approvedExcluded']), 3)
        for uid in self.doc['evidence']['approvedExcluded']:
            self.assertIsNotNone(self.rows[uid]['approvedCandidate'])
            self.assertIsNone(self.rows[uid]['effective'])
        self.assertGreater(sum(r['effective'] == 0 for r in self.rows.values()), 0)

    def test_semantic_cases(self):
        cases = [case for g in self.doc['mappingQuestions'].values() for case in g['cases']]
        self.assertEqual({i for c in cases for i in c['ids']},
                         {'L2/13/p/skill', 'L2/13/a/showcase', 'L2/36/a/showcase'})
        hints = read(scores.QUEUE)['hints']
        for case in cases:
            key = case['source'].split('#/hints/')[1].replace('~1', '/')
            self.assertCountEqual(hints[key]['rowIds'], case['ids'] + case['related'])
            self.assertTrue(all(self.rows[k]['scope'] == 'mixed' for k in case['related']))
        self.assertEqual(set(self.doc['uses']['evidence']), set(self.base['groups']['E']))

    def test_historical_batch(self):
        batch = self.doc['authorityReview']['ids']
        self.assertEqual(set(batch), {k for k, x in self.base['rows'].items()
                                      if x['category'] == 'A' and x['authority'] == 'historical_record'})
        self.assertEqual(Counter(self.rows[k]['comparison'] for k in batch),
                         dict(same_key=386, scope_review=83))
        self.assertTrue(all(self.rows[k]['approvalRef'] is None for k in batch))

    def test_routes(self):
        e = self.doc['evidence']
        self.assertEqual(e['routes'], self.base['close']['unapprovedRoutes'])
        self.assertEqual(e['restrictionsCP49F'], self.base['close']['evidenceReviewCP49F'])
        self.assertEqual(Counter(x['stage'] for x in e['routes'].values()),
                         dict(CP49D=7, CP49E=1, CP49F=10))
        stages = self.doc['stages']
        for key, n, gaps in [('CP49C', 520, 0), ('CP49D', 530, 7), ('CP49E', 333, 1), ('unassigned', 200, 0)]:
            s = stages[key]
            self.assertEqual((s['inherited'], s['gapCount'], s['newCalibration']), (n, gaps, 0))
            self.assertEqual(set(s['existingGaps']), {i for i, x in e['routes'].items() if x['stage'] == key})

    def test_freeze(self):
        self.assertFalse(any(self.doc[k] for k in ('scoring', 'adopted', 'formalMappingEligible', 'dispatch')))
        self.assertTrue(all(x[k] is None for x in self.rows.values() for k in scores.AXES))
        self.assertEqual(self.doc['rules'], self.base['rules'])
        self.assertEqual(len(self.doc['rules']), 27)
        self.assertEqual(self.doc['overlay'], 'cedbf0641cb48764084b0e8f5fe25873c192e901')

    def test_no_silent_promotion(self):
        row = self.rows['L2/10/p/calm']
        for changes in [dict(authority='assistant_only'), dict(scope='crew'), dict(effective=None),
                        dict(absoluteAbility=.75), dict(successor='later')]:
            with self.assertRaises(ValueError):
                scores.classify(dict(row, **changes))


if __name__ == '__main__':
    unittest.main()
