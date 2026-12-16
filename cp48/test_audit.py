"""Run with python3 cp48/test_audit.py. Never writes into the checkout."""
import csv
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


def read(file):
    return json.loads(file.read_bytes())


def resolve(source, pointer):
    result = source
    for part in pointer.removeprefix('/').split('/'):
        result = result[int(part)] if isinstance(result, list) else result[part]
    return result


class AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = read(ROOT / 'candidate.json')
        cls.sources = {r['cp']: ROOT.parent / r['path']
                       for r in read(ROOT / 'source-manifest.json')['sources']}
        cls.docs = {cp: read(path) for cp, path in cls.sources.items()}
        cls.report = read(ROOT / 'integrity-audit.json')
        cls.groups = read(ROOT / 'hold-review.json')
        with (ROOT / 'scope-review.csv').open(encoding='utf-8-sig', newline='') as f:
            cls.rows = list(csv.DictReader(f))

    def test_reproduction(self):
        for seed in ('19', '71'):
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, ROOT / 'audit.py', '--out', tmp],
                               cwd=tmp, env=dict(os.environ, PYTHONHASHSEED=seed), check=True)
                for name in ('scope-review.csv', 'hold-review.json', 'integrity-audit.json'):
                    self.assertEqual((Path(tmp) / name).read_bytes(), (ROOT / name).read_bytes())

    def test_scope(self):
        current = {d['detailId']: d for d in self.data['L3'] if not d.get('supersededBy')}
        self.assertEqual(len(self.rows), 243)
        self.assertEqual(len(current), 243)
        self.assertEqual(set(current), {r['detailId'] for r in self.rows})
        for r in self.rows:
            d = current[r['detailId']]
            cp = int(r['sourceCP'])
            self.assertEqual(cp, d['sourceCP'])
            self.assertEqual(ROOT.parent / r['file'], self.sources[cp])
            self.assertEqual(json.loads(r['candidateValue']), d['value'])
            self.assertEqual(json.loads(r['characterIds']), d['crewIds'] or [d['characterId']])
            raw = resolve(self.docs[cp], r['jsonPointer'])
            self.assertEqual(raw, json.loads(r['original']))
            if cp == 13:
                self.assertEqual(raw, [d['tag'], d['value']])
            elif r['jsonPointer'].startswith('/prior_user_calibration/'):
                self.assertIn(d['characterId'], self.docs[cp]['prior_user_calibration']['bermuda_ids'])
            for path, quote in json.loads(r['evidenceAndSourcesByPointer']).items():
                self.assertEqual(resolve(self.docs[cp], path), quote)
            for ref, quote in json.loads(r["relatedEvidence"]).items():
                cp_text, path = ref.split("/", 1)
                self.assertEqual(resolve(self.docs[int(cp_text[2:])], "/" + path), quote)
            for prev in json.loads(r['priorEvidence']):
                self.assertEqual(resolve(self.docs[prev['cp']], prev['pointer']), prev['original'])
            self.assertEqual(r['reviewStatus'], 'pending')
            self.assertIn(r['suggestion'], 'individual shared_individual pair crew directed mixed unresolved'.split())
            if d['state'] != 'candidate':
                self.assertEqual(r['suggestion'], 'unresolved')

    def test_holds(self):
        self.assertEqual(len(self.groups), 18)
        ids = set()
        for h, source in zip(self.groups, self.data['holds'], strict=True):
            self.assertNotIn(h['id'], ids)
            ids.add(h['id'])
            self.assertEqual(h['original'], source['record'])
            self.assertEqual(h['original'], resolve(self.docs[h['cp']], h['pointer']))
            self.assertEqual(h['status'], 'pending')
            self.assertEqual(len(h['items']), 1 if h['pointer'] == '/prior_user_calibration'
                             else len(h['original']))
            for item in h['items']:
                self.assertNotIn(item['id'], ids)
                ids.add(item['id'])
                self.assertEqual(item['status'], 'pending')
                self.assertEqual(resolve(self.docs[h['cp']], item['pointer']), item['quote'])
                for link in item['laterReferences']:
                    self.assertGreater(link['cp'], h['cp'])
                    quote = resolve(self.docs[link['cp']], link['pointer'])
                    if 'quote' in link:
                        self.assertEqual(quote, link['quote'])

    def test_integrity(self):
        a = self.report
        self.assertEqual(len({r['id'] for r in a['roster']}), 65)
        self.assertEqual(a['noCurrentDetail'], [52])
        self.assertEqual(len(a['scopeMissing']), 200)
        self.assertEqual(len(a['unmapped']), 33)
        self.assertEqual({r['id'] for r in a['unregisteredL2']},
                         {'44/p/maternal_personality', '45/p/maternal_personality'})
        self.assertEqual(a['crossLayer']['issues'], [])
        for layer in ('L4', 'L5'):
            self.assertEqual(len(set(a['crossLayer'][layer])), len(self.data[layer]))
        isolated = a['isolation']
        self.assertEqual(len(isolated['L3']), 24)
        refs = isolated['pendingL5ReferencesToIsolated']
        self.assertEqual(len(refs), 10)
        self.assertTrue(all(isolated['L3'][key] == 'unknown' for key in refs))
        self.assertTrue(all(t['value'] is None for t in isolated['L2']))
        self.assertEqual(len(set(r['id'] for r in a['potentialOverlap'])), len(a['potentialOverlap']))

    def test_special_records(self):
        checks = self.report['specialChecks']
        role = checks['CP25']['original']
        self.assertEqual((role['id'], role['field'], role['value']), (11, 'role', 'gunner'))
        self.assertTrue(checks['CP31']['matchesCP30'])
        self.assertEqual(checks['CP31']['original']['status'], 'user accepted CP30 candidate')
        for cp in (25, 31):
            check = checks[f'CP{cp}']
            self.assertEqual(check['original'], resolve(self.docs[cp], check['pointer']))
            self.assertTrue(check['preservedInOriginal'])

    def test_invalid_links(self):
        import audit
        data, sources = audit.load()
        data['L5'][0]['detailRefs'] = ['missing']
        data['L4'][0]['status'] = 'active'
        data['L3'][0]['scoring'] = True
        report = audit.integrity(data, sources, {r['id']: r['name'] for r in data['L2']}, self.rows)
        self.assertEqual(len(report['crossLayer']['issues']), 3)


if __name__ == '__main__':
    unittest.main()
