"""Read-only cross-checks for the CP49A-01 pilot."""
import csv
import io
import json
import unittest
from collections import Counter

if __package__:
    from . import horizontal_pilot as pilot
else:
    import horizontal_pilot as pilot


class PilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pilot.build()
        cls.samples = cls.doc['samples']
        cls.by_tag = {s['tag']: s for s in cls.samples}
        cls.source = pilot.load()
        cls.ledger, cls.states = pilot.replay()

    def test_unique_current_ids(self):
        records = {x['detailId']: x for x in self.source['review']['records']}
        details = {x['detailId']: x for x in self.source['candidate']['L3']}
        self.assertEqual(len({s['detailId'] for s in self.samples}), len(self.samples))
        self.assertEqual(Counter(s['axis'] for s in self.samples),
                         {'知識': 2, '專業能力': 3, '展演高光': 3, '隔離對照': 2})
        for s in self.samples:
            atom = details[s['detailId']]
            self.assertNotIn('supersededBy', atom)
            for k in ('characterId', 'tag', 'state', 'dimension'):
                self.assertEqual(s[k], atom[k])
            self.assertEqual(s['candidate'], atom['value'])
            self.assertIsNone(s['baseline'])
            self.assertEqual(s['scope'], records[s['detailId']]['attributionScope'])

    def test_matrix_is_context_only(self):
        with (pilot.ROOT / 'cp48/matrix.csv').open(encoding='utf-8-sig') as stream:
            matrix = {(row['id'], row['dimension'], row['tag']): row for row in csv.DictReader(stream)}
        for cid, char in self.doc['characters'].items():
            for tag, t in char['L2'].items():
                raw = matrix[cid, t['dimension'], tag]
                self.assertEqual(raw['name'], char['name'])
                for k in ('baseline', 'candidate'):
                    self.assertEqual(t[k], float(raw[k]) if raw[k] else None)
                self.assertEqual(t['history'][-1]['value'], t['candidate'])
        self.assertEqual(self.by_tag['solo_reconnaissance']['candidate'], 1)
        self.assertEqual(self.doc['characters']['3']['L2']['showcase']['candidate'], 0.65)

    def test_original_evidence(self):
        cache = {}
        def walk(node):
            if isinstance(node, list):
                for child in node:
                    walk(child)
            elif isinstance(node, dict):
                if {'file', 'pointer', 'original'} <= node.keys():
                    name = node['file']
                    if name not in cache:
                        cache[name] = json.loads((pilot.ROOT / name).read_bytes())
                    self.assertEqual(pilot.pointer(cache[name], node['pointer']), node['original'])
                for child in node.values():
                    walk(child)
        walk(self.doc)
        self.assertTrue(cache)
        for s in self.samples:
            self.assertTrue(s['evidence'])
            self.assertEqual(s['history'][-1]['detailId'], s['detailId'])
            for a, b in zip(s['history'], s['history'][1:]):
                self.assertEqual(a['supersededBy'], b['detailId'])

    def test_attribution(self):
        self.assertEqual({x['layer'] for x in self.by_tag['tactical_application']['evidence']
                          if not x['contextOnly']}, {'individual', 'group'})
        self.assertEqual(self.by_tag['high_speed_tactical_highlight']['scope'], 'mixed')
        self.assertIn('不可拆分', self.by_tag['high_speed_tactical_highlight']['limitation'])

    def test_isolation(self):
        for tag, state in [('unexpected_driving_talent', 'withdrawn'), ('tactical_innovation', 'unknown')]:
            row = self.by_tag[tag]
            self.assertEqual(row['state'], state)
            self.assertIsNone(row['candidate'])
            self.assertIsNone(row['suggestedStage'])
            self.assertTrue(row['isolation']['retainIsolation'])
        self.assertIsNone(self.doc['characters']['6']['L2']['showcase']['candidate'])
        self.assertEqual(self.by_tag['tactical_innovation']['evidenceStatus'], 'insufficient_evidence')

    def test_official_state_and_no_dispatch(self):
        self.assertFalse(any(self.doc[k] for k in ('dispatch', 'adopted', 'formalMappingEligible')))
        self.assertEqual(self.states['item/CP44/pending_evidence/0']['history'][-1]['eventId'],
                         'CP49-00-R06-01')
        issues = self.doc['issues']
        for uid, issue in issues.items():
            for k in ('effectiveStatus', 'permanentRestriction', 'remaining', 'relatedIds'):
                self.assertEqual(issue[k], self.states[uid][k])
            if issue['effectiveStatus'] in pilot.effective.CLOSED:
                self.assertEqual(issue['remaining'], [])
        self.assertEqual(issues['CP15/rows/13/traits/17']['effectiveStatus'], 'SUPERSEDED')
        rose = issues['item/CP31/holds/3']
        self.assertEqual(rose['effectiveStatus'], 'RESOLVED')
        self.assertIn('不歸給個人駕駛功勞', rose['permanentRestriction'])

    def test_issue_links(self):
        for s in self.samples:
            cid = str(s['characterId'])
            links = s['directIssueIds'] + s['contextIssueIds']
            for t in self.doc['characters'][cid]['L2'].values():
                links.extend(t['issueIds'])
            for uid in links:
                item = self.doc['issues'][uid]['itemId']
                self.assertIn(s['characterId'], self.ledger['issues'][item]['characterIds'])
            for uid in s['directIssueIds']:
                self.assertEqual(self.ledger['children'][uid]['tag'], s['tag'])

    def test_deliverables(self):
        folder = pilot.ROOT / 'cp49'
        self.assertEqual(json.loads((folder / 'CP49A-01-pilot.json').read_bytes()), self.doc)
        text = pilot.table(self.doc)
        self.assertEqual((folder / 'CP49A-01-pilot.csv').read_bytes(), text.encode())
        rows = list(csv.DictReader(io.StringIO(text)))
        self.assertEqual(len(rows), len(self.samples))
        for row, s in zip(rows, self.samples):
            self.assertEqual(row['detailId'], s['detailId'])
            self.assertEqual(row['candidate'], '' if s['candidate'] is None else str(s['candidate']))


if __name__ == '__main__':
    unittest.main()
