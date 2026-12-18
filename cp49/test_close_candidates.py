"""CP49A-CLOSE acceptance and fail-closed checks."""
import csv
import json
import unittest
from copy import deepcopy
from unittest.mock import patch

if __package__:
    from . import close_candidates as close
else:
    import close_candidates as close


def read(path):
    return json.loads((close.ROOT / path).read_bytes())


class CloseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old = read(close.INDEX)
        cls.new = read('cp49/CP49A-CLOSE-index.json')
        cls.rows = cls.new['rows']
        cls.batch = read(close.BATCH)
        cls.ids = [d['originalId'] for d in cls.batch['decisions']]

    def test_exports(self):
        doc = close.build()
        self.assertEqual(doc, self.new)
        path = close.ROOT / 'cp49/CP49A-CLOSE-effective.csv'
        self.assertEqual(close.table(doc).encode(), path.read_bytes())
        with path.open(newline='') as f, (close.ROOT / close.CSV).open(newline='') as old:
            output = list(csv.DictReader(f))
            self.assertEqual([x['id'] for x in output], sorted(self.rows))
            self.assertEqual(sum(bool(x['approvedCandidate']) for x in output), 14)
            for x, y in zip(output, csv.DictReader(old), strict=True):
                approved = x.pop('approvedCandidate')
                if x['id'] in self.ids:
                    self.assertEqual(float(approved), self.rows[x['id']]['approvedCandidate'])
                else:
                    self.assertEqual(x, y)

    def test_only_six(self):
        old = self.old['rows']
        self.assertEqual(len(self.rows), 1647)
        self.assertEqual({i for x in self.rows.values() for i in x['members']}, set(range(65)))
        self.assertEqual(old.keys(), self.rows.keys())
        self.assertEqual({k for k in old if old[k] != self.rows[k]}, set(self.ids))
        for k in self.old.keys() - {'counts', 'groups', 'rows'}:
            self.assertEqual(self.old[k], self.new[k], k)
        self.assertEqual(self.new['counts'], dict(A=1583, B=43, C=0, D=0, E=21))
        self.assertEqual(len(self.new['rules']), 27)
        self.assertEqual(self.new['overlay'], 'cedbf0641cb48764084b0e8f5fe25873c192e901')

    def test_chain(self):
        self.assertEqual(self.new['close']['producerApproval'], self.batch['producerApproval'])
        for i, d in enumerate(self.batch['decisions']):
            k = d['originalId']
            r, old = self.rows[k], self.old['rows'][k]
            self.assertEqual(r['approvedCandidate'], [1, 1, .95, .9, .95, .9][i])
            self.assertEqual(r['authority'], 'producer_approved_candidate')
            self.assertEqual(r['chain'][:-1], old['chain'])
            step = r['chain'][-1]
            self.assertEqual(step['source'], close.BATCH+'#/decisions/'+str(i))
            self.assertEqual(step['previousRecord'], d['previous'])
            self.assertEqual(step['context'], d['sourceRefs'])
            self.assertEqual(step['basis'], d['reason'])
            self.assertIn(d['restriction'], r['limitation'])
            for key in ('characterId', 'layer', 'members', 'targets', 'tag', 'scope', 'rules',
                        'recorded', 'baseline', 'source'):
                self.assertEqual(r[key], old[key])

    def test_eligibility(self):
        for i, k in enumerate(self.ids):
            r = self.rows[k]
            self.assertEqual(r['effective'], [1, 1, .95, None, None, None][i])
            self.assertEqual(r['comparison'], (['same_key']*2 + ['scope_review'] + ['excluded']*3)[i])
        pair = self.rows[self.ids[2]]
        self.assertEqual(pair['scope'], 'pair')
        self.assertEqual(pair['targets'][0]['target']['id'], 53)
        self.assertEqual(pair['targets'][0]['targetSpecificity'], 'unspecified')
        self.assertEqual(self.rows[self.ids[3]]['scope'], 'mixed')
        self.assertIn('D-20261216-02', self.rows[self.ids[4]]['limitation'])

    def test_routes(self):
        meta = self.new['close']
        pending = meta['unapprovedRoutes']
        self.assertEqual(set(pending), set(self.old['groups']['E']) - set(self.ids))
        self.assertEqual(set(meta['approvedExcluded']), set(self.ids[3:]))
        self.assertEqual(set(self.new['groups']['E']), set(pending) | set(self.ids[3:]))
        self.assertEqual(len(meta['evidenceReviewCP49F']), 6)
        self.assertEqual(meta['pendingProposals'], [])
        self.assertEqual(sum(k.startswith('15:') for k in pending), 10)
        for k, route in pending.items():
            self.assertIn(route['stage'], ('CP49C', 'CP49D', 'CP49E', 'CP49F'))
            self.assertTrue(route['condition'])
            file, path = route['source'].split('#', 1)
            close.effective.resolve(dict(file=file, pointer=path), {})
            self.assertNotEqual(self.rows[k]['authority'], 'producer_approved_candidate')

    def test_freeze(self):
        self.assertFalse(self.new['adopted'] or self.new['dispatch'] or
                         self.new['formalMappingEligible'] or self.new['integration']['scoring'])
        for k, r in self.rows.items():
            for axis in ('absoluteAbility', 'relativeAbility', 'appealRepresentativeness'):
                self.assertIsNone(r[axis])
            if r['category'] in ('B', 'E'):
                self.assertEqual(r['comparison'], 'excluded')
                self.assertIsNone(r['effective'])

    def reject(self, field, value, error, index=0):
        batch = deepcopy(self.batch)
        batch['decisions'][index][field] = value
        with self.assertRaisesRegex(ValueError, error):
            close.validate(self.old, batch)

    def test_identity_and_replay(self):
        for key in ('decisionId', 'originalId'):
            self.reject(key, self.ids[1] if key == 'originalId' else 'CP49A-AD-D02', 'duplicate')
        with self.assertRaisesRegex(ValueError, 'already integrated'):
            close.validate(self.new, self.batch)

    def test_authority_and_value(self):
        self.reject('authority', 'assistant_only', 'authority')
        self.reject('status', 'pending', 'authority')
        self.reject('approvedCandidate', .88, 'unapproved batch')
        for value in (None, True, -.01, 1.01, '1', float('nan')):
            self.reject('approvedCandidate', value, 'value')

    def test_limits(self):
        self.reject('previousHistory', [], 'previous')
        self.reject('previous', dict(self.batch['decisions'][0]['previous'], effective=0), 'previous')
        self.reject('sourceRefs', [], 'sources')
        self.reject('scope', 'individual', 'scope', 3)
        self.reject('targets', [], 'scope', 2)
        self.reject('permanentRuleIds', [], 'previous', 4)
        self.reject('evidenceRestrictionRetained', False, 'authority', 5)
        self.reject('restriction', '放行', 'unapproved batch', 4)

    def test_pins(self):
        for path in close.BLOBS:
            with patch.dict(close.BLOBS, {path: '0'*40}), self.assertRaises(ValueError):
                close.pinned(path)


if __name__ == '__main__':
    unittest.main()
