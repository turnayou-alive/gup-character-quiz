"""Acceptance and rejection tests for the candidate-only view."""
import csv
import json
import unittest
from copy import deepcopy
from unittest.mock import patch

if __package__:
    from . import approved_candidates as view
else:
    import approved_candidates as view


def read(path):
    return json.loads((view.ROOT / path).read_bytes())


class ApprovedCandidates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old = read(view.SOURCE)
        cls.new = read('cp49/CP49A-04-index.json')
        cls.batch = read(view.DECISIONS)
        cls.rows = cls.new['rows']

    def test_outputs(self):
        result = view.build()
        self.assertEqual(self.new, result)
        path = view.ROOT / 'cp49/CP49A-04-effective.csv'
        self.assertEqual(path.read_bytes(), view.prior.table(result).encode())
        with path.open(newline='') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([x['id'] for x in rows], sorted(self.rows))
        for record in rows:
            value = record['effective']
            self.assertEqual(float(value) if value else None, self.rows[record['id']]['effective'])
        self.assertEqual(self.new['counts'], dict(A=1580, B=43, C=0, D=0, E=24))

    def test_exact_diff_and_freeze(self):
        old = self.old['rows']
        self.assertEqual(old.keys(), self.rows.keys())
        changed = {k for k in old if old[k] != self.rows[k]}
        self.assertEqual(changed, set(self.old['groups']['C']))
        self.assertEqual(len(old.keys() - changed), 1639)
        for k in self.old.keys() - {'counts', 'groups', 'rows'}:
            self.assertEqual(self.old[k], self.new[k], k)
        self.assertEqual(len(self.new['rules']), 27)
        self.assertEqual(self.new['overlay'], 'cedbf0641cb48764084b0e8f5fe25873c192e901')
        self.assertEqual(self.new['groups']['E'], self.old['groups']['E'])
        self.assertFalse(self.new['adopted'] or self.new['formalMappingEligible'] or
                         self.new['dispatch'] or self.new['integration']['scoring'])
        for r in self.rows.values():
            for axis in ('absoluteAbility', 'relativeAbility', 'appealRepresentativeness'):
                self.assertIsNone(r[axis])

    def test_values_and_chain(self):
        values = [.75, .75, 1, 1, 1, .95, 1, .45]
        for i, decision in enumerate(self.batch['decisions']):
            uid = decision['originalId']
            row, old = self.rows[uid], self.old['rows'][uid]
            self.assertEqual((row['effective'], row['category'], row['authority']),
                             (values[i], 'A', 'producer_approved_candidate'))
            for k in ('baseline', 'recorded', 'scope', 'members', 'targets', 'rules', 'source'):
                self.assertEqual(row[k], old[k])
            self.assertEqual(row['chain'][:-1], old['chain'])
            step = row['chain'][-1]
            self.assertEqual(step['previousRecord'], decision['previous'])
            self.assertEqual(step['source'], view.DECISIONS+'#/decisions/'+str(i))
            self.assertEqual(step['basis'], decision['reason'])
            self.assertIn(decision['restriction'], row['limitation'])
            self.assertEqual(step['priorProposalAuthority'], old['proposalAuthority'])

    def test_scoped_comparison(self):
        for uid, members, scope in [
                ('cp48/producer-04.json#/decisions/0/newProposals/1', [52, 53, 54], 'crew'),
                ('cp48/producer-04.json#/decisions/4/newProposal', [57, 58, 59], 'directed')]:
            r = self.rows[uid]
            self.assertEqual((r['members'], r['scope'], r['comparison']), (members, scope, 'scope_review'))
            self.assertIsNone(r['characterId'])
            if scope == 'directed':
                self.assertEqual(r['targets'][0]['target']['id'], 56)
        self.assertIn('車組', self.rows['L2/52/a/showcase']['limitation'])

    def test_pending_proposals(self):
        self.assertEqual({r['tag'] for r in self.rows.values() if r['proposedValue'] is not None},
                         {'enigmatic_personality', 'established_personal_philosophy',
                          'philosophical_banter', 'adaptive_tactical_command'})
        for uid in self.old['groups']['C']:
            self.assertIsNone(self.rows[uid]['proposedValue'])
            self.assertIsNone(self.rows[uid]['proposalAuthority'])

    def reject(self, field, value, error, index=0):
        batch = deepcopy(self.batch)
        batch['decisions'][index][field] = value
        with self.assertRaisesRegex(ValueError, error):
            view.validate(self.old, batch)

    def test_duplicates(self):
        for key in ('decisionId', 'originalId'):
            self.reject(key, self.batch['decisions'][1][key], 'duplicate')

    def test_invalid_values(self):
        for value in (-.01, 1.01, True, None, '1', float('nan'), float('inf')):
            self.reject('approvedCandidate', value, 'value')

    def test_prior_and_evidence(self):
        self.reject('previous', dict(self.batch['decisions'][0]['previous'], recorded=.75), 'previous')
        self.reject('previousHistory', [], 'previous')
        self.reject('permanentRuleIds', [], 'previous', 7)
        self.reject('sourceRefs', [], 'source set')

    def test_authority_and_scope(self):
        self.reject('authority', 'assistant_only', 'authority')
        self.reject('status', 'pending', 'authority')
        self.reject('scope', 'individual', 'scope', 6)
        self.reject('members', [52], 'scope', 6)
        self.reject('targets', [], 'scope', 7)

    def test_unapproved_blob_and_replay(self):
        for path in view.BLOBS:
            with patch.dict(view.BLOBS, {path: '0'*40}), self.assertRaisesRegex(ValueError, 'blob'):
                view.build()
        with self.assertRaisesRegex(ValueError, 'target set'):
            view.validate(self.new, self.batch)


if __name__ == '__main__':
    unittest.main()
