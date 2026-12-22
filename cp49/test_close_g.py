"""CP49G acceptance against the original F document and approval."""
import json
import unittest
from collections import Counter
from functools import lru_cache

if __package__:
    from . import close_g as g
else:
    import close_g as g


@lru_cache(None)
def read(path):
    return json.loads((g.f.de.ROOT / path).read_bytes())


def resolve(link):
    path, pointer = link.split('#', 1)
    obj = read(path)
    for part in pointer.split('/')[1:]:
        key = part.replace('~1', '/').replace('~0', '~')
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj


class PermissionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = read(g.INDEX)
        cls.raw = (g.f.de.ROOT / 'cp49/CP49G-index.json').read_bytes()
        cls.doc = json.loads(cls.raw)
        cls.view = cls.doc['CP49G']
        cls.items = cls.view['permissions']
        cls.rows = cls.base['rows']

    def test_snapshot(self):
        self.assertEqual(g.render(g.build()).encode(), self.raw)
        self.assertEqual({k: v for k, v in self.doc.items() if k != 'CP49G'}, self.base)
        self.assertEqual(self.items.keys(), self.rows.keys())
        self.assertEqual(len(self.items), 1647)
        self.assertEqual({r['characterId'] for r in self.rows.values()} - {None}, set(range(65)))

    def test_pointers_and_values(self):
        for uid, item in self.items.items():
            row = self.rows[uid]
            self.assertEqual(resolve(item['rowRef']), row)
            for key in ('approvalRef', 'decisionRef'):
                if item[key]:
                    self.assertIsNotNone(resolve(item[key]))
            if item['referenceEligible']:
                self.assertIsNotNone(item['value'])
                self.assertEqual(resolve(item['valueSource']), item['value'])
            else:
                self.assertIsNone(item['valueSource'])
                self.assertIsNone(item['value'])
                self.assertEqual(item['use'], 'none')
            for key in ('authority', 'approvalRef', 'scope', 'targets', 'members', 'rules',
                        'limitation', 'inheritance', 'futureMappingValue'):
                self.assertEqual(item[key], row[key])

    def test_exact_batch(self):
        ids = {k for k, v in self.items.items() if v['batchId'] is not None}
        self.assertEqual(ids, set(self.base['authorityReview']['ids']))
        self.assertEqual(self.view['batch']['pending'], 0)
        self.assertEqual(Counter(self.items[k]['use'] for k in ids),
                         dict(same_key=386, scope_review=83))
        for k in ids:
            item = self.items[k]
            self.assertEqual(item['batchId'], 'CP49G-BATCH-01')
            self.assertEqual(item['authority'], 'historical_record')
            self.assertIsNone(item['approvalRef'])
            self.assertIsNone(item['futureMappingValue'])

    def test_class_boundaries(self):
        self.assertEqual(Counter(v['inheritance'] for v in self.items.values()),
                         dict(baseline=1102, historical=469, direct=8, scoped=4, isolated=64))
        for k, row in self.rows.items():
            item = self.items[k]
            if row['inheritance'] != 'isolated':
                self.assertTrue(item['referenceEligible'])
                self.assertEqual(item['value'], row['effective'])
                self.assertEqual(item['use'], row['comparison'])
                if item['use'] == 'scope_review':
                    self.assertNotIn(item['scope'], (None, 'individual'))
            elif k not in self.base['decisions']:
                self.assertFalse(item['referenceEligible'])

    def test_de_overrides(self):
        refs, values = [], {}
        for uid, decision in self.base['decisions'].items():
            item = self.items[uid]
            self.assertIsNone(self.rows[uid]['effective'])
            self.assertEqual(resolve(item['decisionRef']), decision)
            self.assertEqual(item['disposition'], decision['action'])
            self.assertEqual(item['separateContext'], decision['separateContext'])
            self.assertEqual(item['references'], decision['references'])
            if item['disposition'] == 'candidate':
                values[self.rows[uid]['characterId']] = item['value']
                self.assertEqual(item['use'], 'appeal_only')
            else:
                self.assertFalse(item['referenceEligible'])
                refs.extend(item['references'])
        self.assertEqual(values, {1: .95, 4: .90})
        self.assertEqual(len(set(refs)), 9)
        self.assertTrue(all(self.items[k]['referenceEligible'] for k in refs))

    def test_f_outcomes(self):
        review = self.base['CP49F']
        self.assertEqual(len(review['remainingEvidenceRoutes']), 6)
        outcomes = Counter()
        for uid, decision in review['decisions'].items():
            item = self.items[uid]
            self.assertEqual(resolve(item['decisionRef']), decision)
            self.assertFalse(item['referenceEligible'])
            outcomes[item['disposition']] += 1
            if item['decisionId'] in ('F05', 'F06', 'F07'):
                target = resolve(item['directedReference'])
                self.assertEqual(target['characterId'], self.rows[uid]['characterId'])
                self.assertEqual(target['targets'][0]['target']['id'], 56)
                self.assertEqual(target['effective'], .95)
                key = item['directedReference'].split('#/rows/')[1].replace('~1', '/')
                self.assertEqual(self.items[key]['use'], 'scope_review')
        self.assertEqual(outcomes, dict(approved_isolated=2, unknown=4, excluded=4))
        self.assertEqual(len(review['approvedIsolation']), 3)
        for uid in review['approvedIsolation']:
            self.assertEqual(self.items[uid]['disposition'], 'approved_isolated')

    def test_conditional_handoff(self):
        cases = self.view['handoff']
        self.assertEqual({k: v['values'] for k, v in cases.items()},
                         dict(G01=[.9, .7], G02=[.85, .95], G03=[.9, .9]))
        for v in cases.values():
            prior = resolve(v['caseRef'])
            self.assertEqual(prior['ids'] + prior['related'], [v['general'], v['detail']])
            self.assertEqual(prior['source'], v['source'])
            self.assertIsNotNone(resolve(v['source']))
            self.assertEqual(v['scopes'], [None, 'mixed'])
            self.assertEqual(v['stage'], 'CP50')
            self.assertIsNone(v['selected'])
            self.assertFalse(v['combine'])

    def test_freeze(self):
        self.assertEqual(len(self.doc['rules']), 27)
        self.assertEqual(len(self.doc['CP49F']['restrictions']), 6)
        self.assertEqual(self.doc['overlay'], 'cedbf0641cb48764084b0e8f5fe25873c192e901')
        for obj in [self.doc, self.view, *self.items.values()]:
            for flag in ('adopted', 'scoring', 'dispatch', 'formalMappingEligible'):
                self.assertIs(obj[flag], False)
        for row in self.rows.values():
            for key in ('absoluteAbility', 'relativeAbility', 'appealRepresentativeness'):
                self.assertIsNone(row[key])

    def test_reject_missing_or_duplicate(self):
        batch = self.base['authorityReview']
        ids = batch['ids']
        for bad in (ids[:-1], ids[:-1] + ids[:1]):
            with self.assertRaises(ValueError):
                g.validate(dict(self.base, authorityReview=dict(batch, ids=bad)))

    def test_reject_authority_value_or_isolation_drift(self):
        key = self.base['authorityReview']['ids'][0]
        blocked = self.base['CP49F']['approvedIsolation'][0]
        for uid, change in [(key, dict(authority='producer_approved_candidate')),
                            (key, dict(effective=-1)), (blocked, dict(effective=.9))]:
            rows = dict(self.rows)
            rows[uid] = dict(rows[uid], **change)
            with self.assertRaises(ValueError):
                g.validate(dict(self.base, rows=rows))
        with self.assertRaises(ValueError):
            g.validate(dict(self.base, scoring=True))


if __name__ == '__main__':
    unittest.main()
