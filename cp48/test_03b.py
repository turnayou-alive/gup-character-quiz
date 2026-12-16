import copy
import csv
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from integrate_03b import ROOT, build, effective, read, resolve, snapshot, unique


class Rev2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report, cls.batch = build()
        cls.rows = unique(cls.report['records'], 'detailId')
        cls.old = unique(read(ROOT / 'review-03a.json')['records'], 'detailId')
        cls.plan = read(ROOT / 'decisions-03b.json')

    def test_batch(self):
        expected = {k for k, r in self.old.items()
                    if r['state'] == 'candidate' and r['reviewStatus'] == 'pending'}
        self.assertEqual(len(expected), 171)
        self.assertEqual(set(self.batch), expected)
        self.assertEqual(self.report['batchCounts'], dict(individual=122, crew=10, mixed=24,
                         directed=8, pair=4, shared_individual=3))
        with (ROOT / 'batch-03b.csv').open(encoding='utf-8-sig', newline='') as f:
            self.assertEqual(list(csv.reader(f))[1:], [[k, v] for k, v in self.batch.items()])
        exceptions = {tuple(ref): scope for scope, refs in self.plan['exceptions'].items() for ref in refs}
        self.assertEqual(len(exceptions), 49)
        for key, scope in self.batch.items():
            ref = self.old[key]['sourceReferences'][0]
            self.assertEqual(scope, exceptions.get((ref['cp'], ref['characterId'], ref['tag']), 'individual'))

    def test_fail_closed(self):
        with self.assertRaises(ValueError):
            snapshot((ROOT / 'review-03a.json').read_bytes() + b' ')
        rows = list(self.old.values())
        data = effective()
        for replacement in ([13, 13, 'missing'], [34, 39, 'overconfidence_comic_setback']):
            bad = copy.deepcopy(self.plan)
            bad['exceptions']['shared_individual'][0] = replacement
            with self.assertRaises(ValueError):
                resolve(rows, data, bad)
        with self.assertRaises(ValueError):
            resolve(rows[:-1], data, self.plan)

    def test_preservation(self):
        self.assertEqual(self.rows.keys(), self.old.keys())
        self.assertEqual(self.report['reviewCounts'], dict(scope_confirmed=219, pending=24))
        self.assertEqual(self.report['scopeCounts'], dict(individual=134, shared_individual=9,
                         pair=7, crew=22, directed=19, mixed=28, unresolved=24))
        for k, r in self.rows.items():
            for field in ('originalScope', 'state', 'sourceReferences', 'isolationReason',
                          'evidenceStatus', 'calibrationStatus', 'formalMappingEligible'):
                self.assertEqual(r[field], self.old[k][field])
            self.assertFalse(r['formalMappingEligible'])
            self.assertEqual(r['reviewStatus'] == 'pending', r['isolationReason'] is not None)
            if k not in self.batch:
                self.assertEqual(r['attributionScope'], self.old[k]['attributionScope'])

    def test_relationships(self):
        links = [(t['subjectId'], t['target'].get('id', t['target'].get('name')), t['direction'])
                 for r in self.rows.values() for t in r['relationshipTargets']]
        self.assertCountEqual(links, [(2, 1, 'unknown'), (53, 52, 'unknown'),
            (2, '五十鈴華的母親', 'target_to_subject')]
            + [(a, b, 'bidirectional') for a, b in [(41, 12), (61, 62), (62, 61)]]
            + [(a, b, 'subject_to_target') for a, b in [(7, 5), (62, 60), (44, 43),
               (44, 43), (45, 43), (57, 56), (58, 56), (59, 56), (46, 0)]])
        self.assertEqual(len(self.report['missingPairOrDirectedTargets']), 11)

    def test_nonna(self):
        key = '38:/details/2:44:composed_teasing'
        row = self.rows[key]
        producer = read(ROOT / row['producerReference'])
        self.assertEqual(producer['date'], '2026-12-16')
        self.assertEqual(producer['quote'], '她只會調侃（作弄她想看她反應）卡秋莎。')
        self.assertEqual(producer['source'], '製作人原作觀察')
        self.assertEqual(row['relationshipTargets'], [dict(subjectId=44, target=dict(type='character', id=43),
                                                           direction='subject_to_target')])
        self.assertEqual(row['attributionScope'], 'directed')
        rule = row['useRestrictions']
        self.assertFalse(rule['display'] or rule['generalizationAllowed'] or rule['independentlyVerified']
                         or rule['formalMappingEligible'])
        self.assertEqual(rule['genericTraitUpdates'], [])
        self.assertEqual(rule['futureUse'], 'exact_selected_intent_only')
        data = effective()
        d = next(d for d in data['L3'] if d['detailId'] == key)
        self.assertEqual(d['value'], .85)
        self.assertFalse(d['record']['display'])
        self.assertNotIn(producer['quote'], str(d))
        raw = read(ROOT / 'candidate.json')
        self.assertEqual(data['L2'][44]['traits'], raw['L2'][44]['traits'])
        self.assertTrue(all(r['status'] == 'pending_mapping' for r in data['L4'] + data['L5']))

    def test_groups(self):
        groups = unique(self.report['groups'], 'groupId')
        self.assertEqual(len(groups), 15)
        for g in read(ROOT / 'groups-03a.json'):
            self.assertTrue(set(g['detailIds']) <= set(groups[g['groupId']]['detailIds']))
        for name, g in groups.items():
            self.assertFalse(g['independentScoring'])
            self.assertEqual(g['reviewStatus'], 'pending')
            self.assertCountEqual(g['detailIds'], [k for k, r in self.rows.items() if name in r['evidenceGroupIds']])
            self.assertTrue(all(self.rows[k]['state'] == 'candidate' for k in g['detailIds']))
        self.assertEqual(len(groups['HANA-IKEBANA']['detailIds']), 5)
        self.assertFalse(any('innovation' in k for k in groups['ERWIN-TACTICS']['detailIds']))

    def test_layers(self):
        mixed = [r['mixedEvidence'] for r in self.rows.values() if r['attributionScope'] == 'mixed']
        self.assertEqual(len(mixed), 28)
        self.assertTrue(all(not m['individual'] for m in mixed))
        self.assertIn('個人指令尚未確認', self.rows['30:/ogin:32:giri']['mixedEvidence']['group'][0]['quote'])

    def test_rebuild(self):
        for seed in ('11', '83'):
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, '-B', ROOT / 'integrate_03b.py', '--out', tmp],
                               env=dict(os.environ, PYTHONHASHSEED=seed), cwd=tmp, check=True)
                for name in ('review-03b.json', 'batch-03b.csv'):
                    self.assertEqual((Path(tmp) / name).read_bytes(), (ROOT / name).read_bytes())


if __name__ == '__main__':
    unittest.main()
