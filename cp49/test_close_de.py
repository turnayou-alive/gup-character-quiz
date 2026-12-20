"""Regression checks for the CP49D/E decision overlay."""
import json
import unittest
from unittest.mock import patch

if __package__:
    from . import close_de as de
else:
    import close_de as de


def read(file):
    return json.loads((de.ROOT / file).read_bytes())


class ClosureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = read(de.INDEX)
        cls.doc = read('cp49/CP49DE-CLOSE-index.json')
        cls.rows = cls.doc['rows']
        cls.actions = cls.doc['decisions']
        cls.lines = (de.ROOT / de.TASK).read_text().splitlines()

    def test_rebuild_and_preservation(self):
        self.assertEqual(de.build(), self.doc)
        self.assertEqual(self.rows, self.base['rows'])
        self.assertEqual(len(self.rows), 1647)
        self.assertEqual({i for r in self.rows.values() for i in r['members']}, set(range(65)))
        self.assertEqual(self.doc['counts'], dict(direct=8, scoped=4, baseline=1102,
                                                  historical=469, isolated=64))

    def test_provenance(self):
        self.assertEqual(self.doc['decisionCounts'], dict(candidate=2, reference=5, description=1))
        history = read(de.scores.SOURCE)['rows']
        for uid, x in self.actions.items():
            file, n = x['decisionSource'].split('#L')
            self.assertEqual(file, de.TASK)
            self.assertIn(uid, self.lines[int(n)-1])
            self.assertIn(x['reason'], self.lines[int(n)-1])
            self.assertEqual(x['previousRoute'], self.base['evidence']['routes'][uid])
            self.assertEqual(x['history'], self.rows[uid]['snapshot']+'/chain')
            self.assertEqual(history[uid]['chain'][-1]['source'], x['previousRoute']['source'])
            self.assertEqual(self.rows[uid]['state'], 'unknown')
            self.assertIsNone(self.rows[uid]['effective'])
            self.assertIsNone(self.rows[uid]['recorded'])

    def test_approved_only(self):
        self.assertEqual({uid: x['approvedCandidate'] for uid, x in self.actions.items()
                          if x['approvedCandidate'] is not None},
                         {'15:/details/0:1:romance_enthusiasm': .95,
                          '15:/details/4:4:morning_difficulty': .90})
        desc = self.actions['15:/details/6:9:social_blind_spot']
        self.assertEqual(desc['action'], 'description')
        self.assertEqual(desc['references'], [])
        self.assertTrue(desc['originalDescription'])
        self.assertFalse(any(x['scoring'] for x in self.actions.values()))

    def test_reference_targets(self):
        count = 0
        for uid, item in self.actions.items():
            if item['action'] != 'reference':
                continue
            self.assertIsNone(item['approvedCandidate'])
            for key in item['references']:
                count += 1
                target = self.rows[key]
                self.assertEqual(target['characterId'], self.rows[uid]['characterId'])
                self.assertEqual(target['comparison'], 'same_key')
                self.assertIn(target['authority'], ('inherited_baseline', 'historical_record'))
                expected = .95 if target['tag'] in ('personal_aspiration', 'cross_domain_creative_inspiration') else 1
                self.assertEqual(target['effective'], expected)
                self.assertIn(key, item['reason'])
        self.assertEqual(count, 9)

    def test_hana_boundaries(self):
        x = self.actions[de.HANA]
        self.assertEqual(len(x['references']), 3)
        self.assertEqual(len(x['separateContext']), 3)
        old = self.rows[de.OLD_ART]
        self.assertIsNone(old['effective'])
        self.assertIn(old['successor'], x['references'])
        self.assertNotIn(de.OLD_ART, x['references'])
        recognition, = [self.rows[i] for i in x['separateContext'] if i.endswith(':received_recognition')]
        self.assertEqual(recognition['targets'][0]['direction'], 'target_to_subject')
        self.assertEqual(recognition['comparison'], 'scope_review')

    def test_remaining_routes(self):
        routes = self.base['evidence']['routes']
        self.assertEqual(set(self.actions), {i for i, x in routes.items() if x['stage'] != 'CP49F'})
        for stage in ('CP49D', 'CP49E'):
            self.assertEqual(self.doc['stages'][stage]['gapCount'], 0)
            self.assertEqual(self.doc['stages'][stage]['existingGaps'], [])
        e = self.doc['evidence']
        self.assertEqual(e['routes'], {i: x for i, x in routes.items() if x['stage'] == 'CP49F'})
        self.assertEqual(len(e['routes']), 10)
        for key, n in [('approvedExcluded', 3), ('restrictionsCP49F', 6)]:
            self.assertEqual(e[key], self.base['evidence'][key])
            self.assertEqual(len(e[key]), n)
        self.assertEqual(set(self.doc['uses']['evidence']), set(e['routes']) | set(e['approvedExcluded']))
        self.assertEqual(sorted(sum(self.doc['uses'].values(), [])), sorted(self.rows))

    def test_freeze_and_g(self):
        for k in ('overlay', 'rules', 'authorityReview', 'mappingQuestions', 'classes'):
            self.assertEqual(self.doc[k], self.base[k])
        self.assertEqual(len(self.doc['rules']), 27)
        self.assertEqual(len(self.doc['authorityReview']['ids']), 469)
        self.assertEqual(sum(len(g['cases']) for g in self.doc['mappingQuestions'].values()), 3)
        self.assertFalse(any(self.doc[k] for k in ('scoring', 'dispatch', 'formalMappingEligible', 'adopted')))
        self.assertTrue(all(x[k] is None for x in self.rows.values() for k in de.scores.AXES))

    def test_reject_drift_and_replay(self):
        with self.assertRaisesRegex(ValueError, 'already integrated'):
            de.integrate(self.doc, self.lines)
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            de.integrate(self.base, self.lines + [next(s for s in self.lines if s.startswith('| 15:'))])
        with patch.dict(de.BLOBS, {de.TASK: '0'*40}), self.assertRaises(ValueError):
            de.pinned(de.TASK)
        with self.assertRaises(ValueError):
            de.validate_reference(self.rows, de.OLD_ART, 1, 2)
        with self.assertRaises(ValueError):
            de.validate_reference(self.rows, 'L2/4/p/talent', .95, 4)


if __name__ == '__main__':
    unittest.main()
