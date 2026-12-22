"""Acceptance checks against the frozen D/E export and CP49F approval."""
import json
import unittest

if __package__:
    from . import close_f as f
else:
    import close_f as f


class ReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads(f.pinned(f.INDEX))
        cls.lines = f.pinned(f.TASK).decode().splitlines()
        cls.raw = (f.de.ROOT / 'cp49/CP49F-index.json').read_bytes()
        cls.doc = json.loads(cls.raw)
        cls.view = cls.doc['CP49F']
        cls.items = cls.view['decisions']
        cls.rows = cls.doc['rows']
        cls.by_id = {v['decisionId']: k for k, v in cls.items.items()}

    def test_exact_extension(self):
        self.assertEqual(f.render(f.build()).encode(), self.raw)
        self.assertEqual({k: v for k, v in self.doc.items() if k != 'CP49F'}, self.base)
        self.assertEqual((len(self.rows), len(self.doc['decisions'])), (1647, 8))

    def test_batch_and_provenance(self):
        self.assertEqual(len(self.by_id), 10)
        self.assertEqual(self.view['counts'], dict(candidate=2, unknown=4, excluded=4))
        self.assertEqual(self.view['planningPending'], 0)
        for uid, item in self.items.items():
            path, line = item['decisionSource'].split('#L')
            self.assertEqual(path, f.TASK)
            fields = self.lines[int(line)-1].split('|')
            self.assertEqual([s.strip() for s in fields[1:4]], [item['decisionId'], uid, item['action']])
            self.assertEqual(json.loads(fields[4]), item['approvedCandidate'])
            self.assertIn('> ' + item['producerQuote'], self.lines)
            self.assertTrue(item['reason'])
            self.assertEqual(item['historicalRow'], f.de.scores.reference(f.INDEX, 'rows', uid))

    def test_routes(self):
        routes = self.base['evidence']['routes']
        self.assertEqual({k: v['previousRoute'] for k, v in self.items.items()}, routes)
        excluded = {self.by_id[i] for i in ('F03', 'F08', 'F09', 'F10')}
        self.assertEqual(set(self.view['excluded']), excluded)
        self.assertEqual(self.view['remainingEvidenceRoutes'],
                         {k: r for k, r in routes.items() if k not in excluded})

    def test_candidate_isolation(self):
        for i, cid, value in [('F01', 13, .50), ('F02', 7, .75)]:
            uid = self.by_id[i]
            self.assertEqual(self.rows[uid]['characterId'], cid)
            self.assertEqual(self.items[uid]['approvedCandidate'], value)
            self.assertTrue(self.view['remainingEvidenceRoutes'][uid]['condition'])
        for uid, item in self.items.items():
            self.assertIsNone(item['effective'])
            self.assertFalse(item['scoring'])
            self.assertIsNone(self.rows[uid]['effective'])
            if item['action'] != 'candidate':
                self.assertIsNone(item['approvedCandidate'])

    def test_exclusion_and_history(self):
        for tag in ('calm', 'composed'):
            self.assertEqual(self.rows['L2/10/p/' + tag]['effective'], .75)
        for i in ('F05', 'F06', 'F07'):
            row = self.rows[self.by_id[i]]
            self.assertEqual((row['state'], row['recorded']), ('hypothesis_not_scoring', .85))

    def test_directed_only(self):
        refs = {v['decisionId']: v['directedReference'] for v in self.items.values()
                if 'directedReference' in v}
        self.assertEqual(set(refs), {'F05', 'F06', 'F07'})
        for i, cid in zip(sorted(refs), (57, 58, 59)):
            row = self.rows[refs[i].split('#/rows/')[1].replace('~1', '/')]
            self.assertEqual((row['characterId'], row['authority'], row['effective']),
                             (cid, 'historical_record', .95))
            self.assertEqual(row['tag'], 'specific_captain_doting')
            self.assertEqual(row['targets'][0]['target']['id'], 56)
            self.assertIn('超喜歡愛里壽', self.items[self.by_id[i]]['producerQuote'])
        self.assertEqual(self.rows['cp48/producer-04.json#/decisions/4/newProposal']['effective'], .45)

    def test_existing_isolation(self):
        ids = self.view['approvedIsolation']
        self.assertEqual(ids, self.base['evidence']['approvedExcluded'])
        self.assertEqual({self.rows[k]['tag']: self.rows[k]['approvedCandidate'] for k in ids},
                         dict(showcase=.9, reconnaissance_contribution=.95, adaptive_tactical_command=.9))
        for k in ids:
            self.assertIsNone(self.rows[k]['effective'])

    def test_limits_and_permissions(self):
        self.assertEqual(len(self.view['restrictions']), 6)
        self.assertEqual(len(self.doc['rules']), 27)
        self.assertEqual(self.doc['overlay'], f.BLOBS['cp49/decisions.json'])
        self.assertEqual(len(self.doc['authorityReview']['ids']), 469)
        self.assertEqual(sorted(len(v['cases']) for v in self.doc['mappingQuestions'].values()), [1, 2])
        for flag in ('adopted', 'dispatch', 'formalMappingEligible', 'scoring'):
            self.assertIs(self.doc[flag], False)
        for row in self.rows.values():
            for axis in ('absoluteAbility', 'relativeAbility', 'appealRepresentativeness'):
                self.assertIsNone(row[axis])

    def test_reject_invalid_input(self):
        first = next(s for s in self.lines if s.startswith('| F01'))
        for lines in (self.lines + [first], [s for s in self.lines if s != first],
                      [s.replace(' | 0.50 |', ' | 0 |') for s in self.lines]):
            with self.assertRaises(ValueError):
                f.integrate(self.base, lines)
        with self.assertRaises(ValueError):
            f.integrate(self.doc, self.lines)
        uid = next(k for k, r in self.rows.items() if r['tag'] == 'specific_captain_doting'
                   and r['characterId'] == 57)
        with self.assertRaises(ValueError):
            f.doting_reference({uid: dict(self.rows[uid], authority='producer_approved_candidate')}, 57)


if __name__ == '__main__':
    unittest.main()
