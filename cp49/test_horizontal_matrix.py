"""Read-only checks of the three CP49A-02 deliverables against independent inputs."""
import csv
import unittest
from collections import Counter

if __package__:
    from . import horizontal_matrix as m
else:
    import horizontal_matrix as m


class MatrixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = m.read('cp49/CP49A-02-index.json')
        cls.rows = cls.doc['rows']
        cls.queue = m.read('cp49/CP49A-02-review-queue.json')
        cls.raw = m.read('cp48/candidate.json')
        cls.view = m.pilot.load()
        cls.ledger, cls.states = m.pilot.replay()

    def test_roster_and_original_matrix(self):
        self.assertEqual(set(self.doc['people']), set(map(str, range(65))))
        self.assertEqual(len(self.rows), 1644)
        with (m.ROOT / 'cp48/matrix.csv').open(encoding='utf-8-sig') as f:
            matrix = list(csv.DictReader(f))
        self.assertEqual(len(matrix), 1363)
        for x in matrix:
            row = self.rows['L2/{id}/{dimension}/{tag}'.format(**x)]
            self.assertEqual(row['name'], x['name'])
            for k in ('baseline', 'candidate'):
                self.assertEqual(row[k], float(x[k]) if x[k] else None)
            if row['baselinePath']:
                self.assertEqual(m.pointer(self.raw, row['baselinePath']), row['baseline'])
            self.assertEqual(row['state'], x['state'])
            original = m.pointer(self.raw, row['candidatePath'])
            self.assertEqual([h['value'] for h in original['history']],
                             [h['value'] for h in row['history']])

    def test_l3_history(self):
        for atom in self.raw['L3']:
            row = self.rows[atom['detailId']]
            self.assertEqual(m.pointer(self.raw, row['candidatePath']), atom)
            self.assertEqual(row['candidate'], atom['value'])
            self.assertEqual(row['members'], atom['crewIds'] or [atom['characterId']])
            self.assertEqual(row['state'], atom['state'])
            self.assertIsNone(row['baseline'])
            self.assertEqual(row['applicability'] == 'historical', 'supersededBy' in atom)
            for a, b in zip(row['history'], row['history'][1:]):
                self.assertEqual(self.rows[a]['supersededBy'], b)
        self.assertEqual(sum(bool(x.get('supersededBy')) for x in self.rows.values()), 32)

    def test_terminal_and_supplemental_isolation(self):
        for rec in self.view['review']['records'] + self.view['review']['supplements']:
            x = self.rows[rec['detailId']]
            self.assertEqual(x['review'], rec)
            self.assertEqual(x['scope'], rec['attributionScope'])
            self.assertFalse(rec['formalMappingEligible'])
            self.assertEqual(x['applicability'] == 'isolated', rec['state'] != 'candidate')
            if rec['state'] in ('withdrawn', 'unknown', 'unvalued_candidate'):
                self.assertIsNone(x['candidate'])
            if rec['state'] == 'hypothesis_not_scoring':
                self.assertEqual(x['candidate'], 0.85)
        self.assertEqual(sum(x['candidate'] == 0 for x in self.rows.values()), 26)

    def test_references_and_purpose(self):
        cache = {}
        for key, source in self.doc['sources'].items():
            file = source['file']
            if file not in cache:
                cache[file] = m.read(file)
            self.assertEqual(key, file + '#' + source['pointer'])
            self.assertEqual(m.pointer(cache[file], source['pointer']), source['original'])
        for x in self.rows.values():
            uses = [(u['source'], u['role'], u['contextOnly']) for u in x['uses']]
            self.assertEqual(len(uses), len(set(uses)))
            for src, role, _ in uses:
                self.assertIn(src, self.doc['sources'])
                self.assertTrue(role)
        sample = self.rows['22:/details/9:3:solo_reconnaissance']
        roles = {u['role'] for u in sample['uses'] if u['source'].endswith('#/details/9')}
        self.assertTrue({'atomicRecord', 'context', 'scopeReview'} <= roles)

    def test_overlay_and_issues(self):
        self.assertEqual(self.doc['issues'].keys(), self.states.keys())
        linked = set()
        for x in self.rows.values():
            self.assertFalse(set(x['direct']) & set(x['context']))
            for uid in x['direct'] + x['context']:
                linked.add(uid)
                self.assertTrue(set(self.doc['issues'][uid]['characterIds']) & set(x['members']))
                if uid in self.ledger['children']:
                    child = self.ledger['children'][uid]
                    self.assertEqual((child['tag'], child['dimension']), (x['tag'], x['dimension']))
        self.assertTrue(self.ledger['children'].keys() <= linked)
        for uid, s in self.states.items():
            out = self.doc['issues'][uid]
            self.assertIn(out['source'], self.doc['sources'])
            for k in ('effectiveStatus', 'remaining', 'permanentRestriction', 'relatedIds'):
                self.assertEqual(out[k], s[k])
            if s['effectiveStatus'] in m.pilot.effective.CLOSED:
                self.assertEqual(out['remaining'], [])
        self.assertEqual(self.doc['issues']['item/CP44/pending_evidence/0']['eventIds'][-1],
                         'CP49-00-R06-01')

    def test_rules(self):
        rules = self.doc['rules']
        self.assertEqual(len(rules), 27)
        self.assertEqual(set(rules), set(self.ledger['routes']['permanent']))
        for uid, rule in rules.items():
            self.assertEqual(rule['text'], self.states[uid]['permanentRestriction'])
            self.assertEqual(set(rule['rows']), {k for k, x in self.rows.items() if uid in x['rules']})
            self.assertEqual(not rule['rows'], rule['appliesBy'] == 'globalPolicy')
            self.assertIn('restriction/' + uid, self.queue['hints'])
        self.assertIn('item/CP31/holds/3', self.rows['32:/rosehip/details/1:36:high_speed_tactical_highlight']['rules'])

    def test_pilot_continuity(self):
        old = m.read('cp49/CP49A-01-pilot.json')
        self.assertEqual(sum('pilot' in x for x in self.rows.values()), 10)
        for s in old['samples']:
            row = self.rows[s['detailId']]
            for k in ('name', 'characterId', 'dimension', 'tag', 'scope', 'state',
                      'evidenceStatus', 'baseline', 'candidate'):
                self.assertEqual(row[k], s[k])
            self.assertEqual(row['history'], [h['detailId'] for h in s['history']])
            self.assertEqual(row['pilot']['limitation'], s['limitation'])
            self.assertEqual(row['pilot']['reviewNote'], s['reviewNote'])
            for ref in s['evidence'] + s['history']:
                key = ref['file'] + '#' + ref['pointer']
                self.assertEqual(self.doc['sources'][key]['original'], ref['original'])
                if 'layer' in ref:
                    self.assertIn(dict(source=key, role=ref['layer'], contextOnly=ref['contextOnly']),
                                  row['uses'])
        for cid, char in old['characters'].items():
            for tag, trait in char['L2'].items():
                row = self.rows[f"L2/{cid}/{trait['dimension']}/{tag}"]
                for k in ('baseline', 'candidate', 'state'):
                    self.assertEqual(row[k], trait[k])
                self.assertEqual([h['source'] for h in row['history']],
                                 [h['file'] + '#' + h['pointer'] for h in trait['history']])

    def test_no_mapping(self):
        self.assertFalse(any(self.doc[k] for k in ('adopted', 'dispatch', 'formalMappingEligible')))
        self.assertEqual(len(self.doc['L4']), 27)
        self.assertEqual(len(self.doc['L5']), 116)
        self.assertEqual(sum(bool(x['eligibility']['blockedRefs']) for x in self.doc['L5']), 10)
        for x in self.doc['L4'] + self.doc['L5']:
            self.assertEqual(x['status'], 'pending_mapping')
        for x in self.doc['L5']:
            self.assertFalse(x['eligibility']['formalMappingEligible'])
            self.assertTrue(set(x['detailRefs']) <= self.rows.keys())
        for group in self.doc['groups']:
            self.assertFalse(group['independentScoring'])
            self.assertTrue(set(group['detailIds']) <= self.rows.keys())

    def test_queue_integrity(self):
        self.assertFalse(self.queue['dispatch'])
        seen = set()
        for key, hint in self.queue['hints'].items():
            ids = hint['rowIds']
            self.assertEqual(ids, sorted(set(ids)))
            self.assertTrue(ids or hint['source'] in self.doc['sources'])
            self.assertTrue(hint['reason'] and hint['suggestedStage'])
            self.assertEqual(hint['characterIds'], sorted({i for k in ids for i in self.rows[k]['members']}))
            if key.startswith('distribution/'):
                self.assertFalse(seen.intersection(ids))
                seen.update(ids)
                self.assertEqual({m.feature(self.rows[i]) for i in ids}, {key.split('/', 1)[1]})
                self.assertEqual(Counter(self.rows[i]['candidate'] for i in ids),
                                 {x['value']: x['count'] for x in hint['histogram']})
            if key.startswith('overlap/'):
                self.assertEqual(hint['comparison'], 'topic_only')
                self.assertEqual({self.rows[i]['layer'] for i in ids}, {'L2','L3'})
        self.assertEqual(seen, {i for i, x in self.rows.items() if x['applicability']=='same_key'})

    def test_csv(self):
        with (m.ROOT / 'cp49/CP49A-02-matrix.csv').open() as f:
            matrix = list(csv.DictReader(f))
        self.assertEqual(Counter(x['originalId'] for x in matrix), Counter(self.rows.keys()))
        for x in matrix:
            row = self.rows[x['originalId']]
            self.assertEqual(x['candidate'], '' if row['candidate'] is None else str(row['candidate']))
            for k in row['rules']:
                self.assertIn(self.doc['rules'][k]['text'], x['permanentContext'])

    def test_reproduction(self):
        for key in ('matrix', 'index', 'review-queue'):
            ext = 'csv' if key == 'matrix' else 'json'
            path = m.ROOT / f'cp49/CP49A-02-{key}.{ext}'
            self.assertEqual(m.render(key).encode(), path.read_bytes())


if __name__ == '__main__':
    unittest.main()
