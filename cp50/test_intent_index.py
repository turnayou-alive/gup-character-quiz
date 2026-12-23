"""Read-back checks against the independent documents, including negative controls."""
import json
import unittest
from collections import Counter
from functools import lru_cache

if __package__:
    from . import build_intent_index as b
else:
    import build_intent_index as b


@lru_cache(None)
def read(path):
    raw = (b.ROOT / path).read_text()
    if path == b.RC:
        raw = raw.partition('const DB=')[2].partition(';\nconst D=')[0]
    return json.loads(raw, object_pairs_hook=b.unique)


def resolve(ref):
    path, fragment = ref.split('#', 1)
    if fragment.startswith('L'):
        return (b.ROOT / path).read_text().splitlines()[int(fragment[1:])-1]
    obj = read(path)
    for segment in fragment.split('/')[1:]:
        key = segment.replace('~1', '/').replace('~0', '~')
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj


class IntentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (b.ROOT / 'cp50/CP50-01-index.json').read_bytes()
        cls.doc = json.loads(cls.raw, object_pairs_hook=b.unique)
        cls.gold = cls.doc['golden']['rows']
        cls.rc = cls.doc['rc04']
        cls.g = cls.doc['CP49G']

    def test_rebuild_and_pins(self):
        self.assertEqual(b.render(b.build()).encode(), self.raw)
        task = (b.ROOT / b.TASK).read_text()
        for path, blob in b.re.findall(r'([\w./-]+\.(?:json|html)) ([0-9a-f]{40})', task):
            self.assertEqual(self.doc['blobs'][path], blob)
        self.assertEqual(self.doc['ux']['directions'], resolve(self.doc['ux']['source']))
        self.assertFalse(self.doc['ux']['implemented'])

    def test_golden(self):
        self.assertEqual(len(self.gold), 60)
        self.assertEqual(Counter(x['history']['disposition']['status'] for x in self.gold.values()),
                         {'hold': 12, 'deferred': 18, 'existing-proxy-review': 30})
        for q in read(b.BANK)['questions']:
            for i, text in enumerate(q['options']):
                x = self.gold[f"{q['id']}:{i}"]
                self.assertEqual((x['qid'], x['index'], x['title'], x['type'], x['cap']),
                                 (q['id'], i, q['title'], q['type'], q['cap']))
                self.assertEqual(x['text'], text)
                self.assertEqual(resolve(x['source']), text)
                h = x['history']
                self.assertEqual(h['disposition'], resolve(h['source']))
                self.assertIsNone(x['semanticEquivalent'])
                if q['id'] in (4, 6, 8):
                    self.assertEqual(h['disposition']['status'], 'deferred')
                    self.assertFalse(x['planning']['restoreCore'])

    def test_rc04(self):
        self.assertEqual(self.rc['characters'], 65)
        self.assertEqual(len(self.rc['options']), 190)
        self.assertEqual(len(self.rc['questions']), 32)
        for q in read(b.RC)['questions']:
            self.assertEqual(self.rc['questions'][q['id']], {k: v for k, v in q.items() if k != 'options'})
            for i, op in enumerate(q['options']):
                row = self.rc['options'][f"{q['id']}:{i}"]
                self.assertEqual(row['option'], op)
                self.assertEqual(resolve(row['source']), op)
                self.assertEqual(row['dimension'], q['d'])
                self.assertEqual(row['coreCandidate'], q['id'] != 28)
        self.assertEqual(sum(not r['coreCandidate'] for r in self.rc['options'].values()), 7)

    def test_history(self):
        for k, entry in self.rc['history']['byRC01Question'].items():
            self.assertEqual(resolve(entry['inventory'])['id'], int(k))
            self.assertEqual(resolve(entry['comparison'])['id'], int(k))
            for case in entry['cases']:
                self.assertEqual(resolve(case)['q'], int(k))

    def test_proxy_differences(self):
        self.assertEqual(self.doc['golden']['proxyAudit'], dict(uniqueTargets=25, sameRC02Text=28,
                                                               changed=['2:1', '7:0'], sameGoldenText=7))
        for key, entry in self.gold.items():
            if entry['rc04']:
                target = entry['rc04']
                text = resolve(target['source'])['text']
                self.assertEqual(target['text'], text)
                self.assertEqual(target['sameGoldenText'], text == entry['text'])
                if key in ('2:1', '7:0'):
                    self.assertEqual(target['id'], '23:0')
                    self.assertEqual(entry['planning']['researchOnly'], ['19:1'])
                    self.assertNotEqual(text, entry['history']['disposition']['rc02']['text'])

    def test_holds(self):
        proposed = {'2:0': '19:4', '2:3': '19:5', '5:0': '31:6', '5:1': '31:7',
                    '5:2': '31:0', '5:3': '9:0', '7:5': '19:6'}
        approved = {'1:1', '2:2', '5:5', '7:1', '7:2'}
        for k, v in self.gold.items():
            plan, h = v['planning'], v['history']
            if k in approved:
                self.assertEqual(plan['status'], 'approved_no_new_core_option')
                self.assertIn(f"| {k} | {plan['action']} |", resolve(plan['source']))
                self.assertIsNone(v['rc04'])
            else:
                self.assertEqual(plan['status'], 'pending_rino')
            if k in proposed:
                self.assertEqual(v['rc04']['id'], proposed[k])
                self.assertEqual(plan['positionChanged'], k != '5:3')
            if k in proposed or k in approved:
                self.assertEqual(h['hold'], resolve(h['holdSource']))
                self.assertEqual(h['hold']['gold'], [v['qid'], v['index']])

    def test_rules(self):
        layer = self.doc['L4']
        self.assertEqual((len(layer['records']), len(layer['gaps']), len(layer['groups'])), (27, 26, 15))
        for entry in layer['records']:
            self.assertEqual(resolve(entry['rule'])['record'], resolve(entry['original']))
            self.assertEqual(entry['status'], 'pending_mapping')
        for group in layer['groups'].values():
            self.assertFalse(group['independentScoring'])
            self.assertEqual(resolve(group['source'])['detailIds'], group['detailIds'])
            self.assertTrue(set(group['detailIds']) <= self.g['byId'].keys())
        self.assertEqual(len(layer['conflicts']), 5)
        self.assertEqual(sum(len(c['options']) for c in layer['conflicts'].values()), 17)
        for c in layer['conflicts'].values():
            self.assertEqual(c['status'], 'candidate_conflict_only')
            self.assertEqual(c['options'], [f'{a}:{i}' for a, i in resolve(c['source'])['pairs']])

    def test_permissions(self):
        self.assertEqual(self.g['eligible'], 1585)
        self.assertEqual(len(self.g['byId']), 1647)
        for uid, item in self.g['byId'].items():
            self.assertEqual(set(item), {'source', 'use', 'referenceEligible'})
            v = resolve(item['source'])
            self.assertEqual(v, read(b.G)['CP49G']['permissions'][uid])
            self.assertEqual(item['use'], v['use'])
            self.assertEqual(item['referenceEligible'], v['referenceEligible'])
        for k, n in [('permanent', 27), ('pendingEvidence', 6), ('crossRow', 6)]:
            self.assertEqual(len(resolve(self.g[k])), n)
        self.assertEqual(len(self.g['approvedIsolated']), 5)
        for uid in self.g['approvedIsolated']:
            self.assertFalse(self.g['byId'][uid]['referenceEligible'])
        self.assertEqual(set(self.g['handoff']), {'G01', 'G02', 'G03'})
        for v in self.g['handoff'].values():
            for item in (v, resolve(v['source'])):
                self.assertIsNone(item['selected'])
                self.assertFalse(item['combine'])
        for flag in b.close_g.FLAGS:
            self.assertIs(self.doc[flag], False)

    def test_reject_sources_and_duplicates(self):
        with self.assertRaises(ValueError):
            b.unique([('1:1', {}), ('1:1', {})])
        with self.assertRaises(FileNotFoundError):
            b.pinned('cp50/__missing__.json', '')
        with self.assertRaises(ValueError):
            b.pinned(b.TASK, b.PINS[b.G])

    def test_reject_bad_permissions(self):
        g = read(b.G)
        view = g['CP49G']
        perms = view['permissions']
        uid = self.g['approvedIsolated'][0]
        def changed(key, **fields):
            copy = dict(perms)
            copy[key] = dict(copy[key], **fields)
            return dict(g, CP49G=dict(view, permissions=copy))
        for bad in (changed(uid, referenceEligible=True), changed(uid, rowRef='invalid'),
                    changed('L2/13/p/skill', batchId=None), dict(g, adopted=True)):
            with self.assertRaises(ValueError):
                b.permission_index(bad)
        for axis in b.close_g.AXES:
            rows = dict(g['rows'])
            rows[uid] = dict(rows[uid], **{axis: 0})
            with self.assertRaises(ValueError):
                b.permission_index(dict(g, rows=rows))


if __name__ == '__main__':
    unittest.main()
