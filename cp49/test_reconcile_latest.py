"""Independent checks on CP49A-03 outputs and adverse inputs."""
import csv
import unittest
from collections import Counter
from copy import deepcopy

if __package__:
    from . import reconcile_latest as rec
else:
    import reconcile_latest as rec


class Reconciliation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = rec.matrix.read('cp49/CP49A-03-reconciliation.json')
        cls.rows = cls.doc['rows']
        cls.index = rec.matrix.read(rec.INDEX)
        cls.producer = rec.matrix.read('cp48/producer-04.json')

    def test_exports(self):
        rebuilt = rec.build()
        self.assertEqual(rebuilt, self.doc)
        path = rec.ROOT / 'cp49/CP49A-03-effective.csv'
        self.assertEqual(path.read_bytes(), rec.table(rebuilt).encode())
        with path.open(newline='') as stream:
            keys = [x['id'] for x in csv.DictReader(stream)]
        self.assertEqual(keys, sorted(self.rows))
        self.assertEqual(Counter(r['layer'] for r in self.rows.values()), dict(L2=1363, L3=281, proposal=3))
        self.assertEqual(self.doc['counts'], dict(A=1572, B=43, C=8, D=0, E=24))
        self.assertEqual(sorted(sum(self.doc['groups'].values(), [])), keys)
        for r in self.rows.values():
            if r['category'] in 'CDE':
                self.assertTrue(r['question'] and r['members'] and r['source'])

    def test_replay_and_restrictions(self):
        _, states = rec.matrix.pilot.replay()
        self.assertEqual({k: v['effectiveStatus'] for k, v in self.doc['issues'].items()},
                         {k: v['effectiveStatus'] for k, v in states.items()})
        self.assertEqual(self.doc['rules'], self.index['rules'])
        self.assertEqual(len(self.doc['rules']), 27)
        self.assertEqual(self.doc['overlay'], rec.matrix.pilot.R06)
        self.assertEqual(len(self.doc['policy']), 9)
        self.assertFalse(any(self.doc[k] for k in ('formalMappingEligible', 'dispatch', 'adopted')))
        items = self.doc['inventory'].values()
        self.assertEqual(len({x['group'] for x in items if x['kind'] == '候選修訂'}), 197)
        self.assertEqual(Counter(x['kind'] for x in items), {'製作人方向': 29, '候選修訂': 212})
        self.assertEqual(len({x['group'] for x in items if 'directionSource' in x}), 20)

    def test_sources(self):
        files = {}
        def resolve(ref):
            file, path = ref.split('#')
            if file == 'DECISION_LOG.md':
                self.assertIn(path.upper(), (rec.ROOT / file).read_text())
                return
            if file not in files:
                files[file] = rec.matrix.read(file)
            value = files[file]
            for token in path.split('/')[1:]:
                key = token.replace('~1', '/').replace('~0', '~')
                value = value[int(key)] if isinstance(value, list) else value[key]
            return value

        for uid, r in self.rows.items():
            source = resolve(r['source'])
            if r['layer'] != 'proposal':
                self.assertEqual((uid, r['recorded']), (source['id'], source['candidate']))
            if r['baselineSource']:
                self.assertEqual(resolve(r['baselineSource']), r['baseline'])
            for ref in r['decisionRefs']:
                resolve(ref)
            for h in r['chain']:
                resolve(h['source'])
                self.assertTrue(h['basis'])
                for ref in h['context']:
                    resolve(ref)

    def test_no_resurrection(self):
        for uid, x in self.index['rows'].items():
            row = self.rows[uid]
            if row['successor'] or x['applicability'] in ('isolated', 'historical'):
                self.assertIsNone(row['effective'], uid)
                self.assertEqual(row['comparison'], 'excluded')
            if x['layer'] == 'L2':
                value = x['baseline']
                for h in row['chain']:
                    self.assertEqual(h['previous'], value)
                    value = h['value']
                self.assertEqual(value, row['recorded'])
            else:
                self.assertEqual([h['detailId'] for h in row['chain']], x['history'])
        x = deepcopy(self.index['rows']['L2/3/p/skill'])
        x['candidate'] = .95
        with self.assertRaises(ValueError):
            rec.record(self.index, x)
        self.assertTrue(self.doc['inventory']['CP15/rows/21/details/0']['row'].startswith('18:'))

    def test_yukari_yuzu(self):
        self.assertEqual([h['value'] for h in self.rows['L2/3/p/skill']['chain']], [.9, .95, .65])
        self.assertEqual([self.rows[k]['effective'] for k in (
            '24:/characters/2/details/tank_knowledge:3:tank_knowledge',
            '24:/characters/2/details/tank_role_skill:3:tank_role_skill',
            '22:/details/9:3:solo_reconnaissance', 'L2/3/a/showcase')], [1, .65, 1, .65])
        for x in self.rows.values():
            if x['tag'] == 'unexpected_driving_talent' or x['id'] in ('L2/6/a/showcase', 'L2/6/p/talent'):
                self.assertEqual(x['category'], 'B')
                self.assertIsNone(x['effective'])

    def test_mika_proposals(self):
        self.assertEqual(self.doc['producer'], self.producer)
        self.assertEqual(sum(x['proposedValue'] is not None for x in self.rows.values()), 9)
        for p in self.producer['decisions'][0]['existingSupplementProposals']:
            x = self.rows[p['detailId']]
            self.assertEqual((x['effective'], x['recorded'], x['proposedValue']), (None, None, p['proposedValue']))
        for x in self.rows.values():
            if x['proposedValue'] is not None:
                self.assertEqual(x['proposalAuthority'], 'assistant_only')
                self.assertIsNone(x['effective'])
        self.assertEqual(self.rows['L2/52/a/showcase']['effective'], .9)
        self.assertEqual(self.rows[rec.PRODUCER+'/decisions/0/newProposals/1']['members'], [52, 53, 54])
        self.assertEqual(self.rows[rec.PRODUCER+'/decisions/0/newProposals/0']['category'], 'E')

    def test_unknown_and_rationale(self):
        for p in self.producer['decisions'][1:4]:
            x = self.rows[p['detailId']]
            self.assertEqual((x['state'], x['effective']), ('unknown', None))
        for uid in rec.SHINOBU:
            x = self.rows[uid]
            self.assertEqual((x['category'], x['recorded'], x['effective']), ('C', .4, None))
        self.assertEqual(self.rows['26:/detailOverrides/0:10:driving_development']['effective'], .6)

    def test_scope(self):
        for k in (rec.ANCHOVY, 'L2/40/a/showcase'):
            self.assertIsNone(self.rows[k]['effective'])
        rose = self.rows['32:/rosehip/details/1:36:high_speed_tactical_highlight']
        self.assertEqual((rose['scope'], rose['comparison']), ('mixed', 'scope_review'))
        self.assertIn('駕駛', rose['limitation'])
        self.assertEqual(self.rows['30:/ogin:32:giri']['authority'], 'user_accepted_candidate')
        self.assertEqual(self.rows['38:/details/2:44:composed_teasing']['targets'][0]['targetSpecificity'], 'exclusive')

    def test_bermuda_and_conflict(self):
        rows = deepcopy(self.rows)
        for cid in (57, 58, 59):
            values = {x['tag']: x for x in rows.values() if x['characterId'] == cid}
            self.assertEqual(values['specific_captain_doting']['targets'][0]['target']['id'], 56)
            self.assertEqual(values['maternal_candidate']['effective'], .6)
            self.assertIsNone(values['general_caretaking']['effective'])
            self.assertIsNone(values['cute_small_things_preference']['effective'])
        self.assertEqual(rows[rec.PRODUCER+'/decisions/4/newProposal']['proposedValue'], .45)
        rows['L2/57/v/mature']['recorded'] = .45
        rows = {k: x for k, x in rows.items() if x['layer'] != 'proposal'}
        rec.planning(self.index, rows, self.producer)
        self.assertEqual(rows['L2/57/v/mature']['category'], 'D')
        self.assertIsNone(rows['L2/57/v/mature']['effective'])


if __name__ == '__main__':
    unittest.main()
