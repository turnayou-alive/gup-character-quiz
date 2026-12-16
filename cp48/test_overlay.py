import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from overlay import ROOT, effective, eligibility, read, report


class OverlayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old = read(ROOT / 'candidate.json')
        cls.new = effective()
        cls.result = report(cls.new)
        cls.people = {r['id']: r for r in cls.new['L2']}

    def test_snapshot(self):
        self.assertEqual(self.new['L1'], read(ROOT / 'baseline.json'))
        self.assertEqual(len(self.people), 65)
        self.assertEqual(len(self.new['dispositions']), 33)
        holds = read(ROOT / 'hold-review.json')
        self.assertEqual(len(holds), 18)
        self.assertEqual(sum(len(h['items']) for h in holds), 142)
        self.assertEqual([h['original'] for h in holds], [h['record'] for h in self.new['holds']])
        cells = [t for r in self.new['L2'] for t in r['traits']]
        self.assertEqual(len(cells), 1363)
        self.assertEqual(sum(t['state'] == 'withdrawn' and t['candidateValue'] is None
                             for t in cells), 5)
        # Removing only the additive fields must recover the complete CP48T object.
        restored = effective()
        del restored['candidateDictionary'], restored['evidenceReview']
        for layer, fields in [('L2', ['role', 'roleCorrection']), ('L3', ['acceptance']),
                              ('L5', ['eligibility'])]:
            for row in restored[layer]:
                for field in fields:
                    row.pop(field, None)
        self.assertEqual(restored, self.old)

    def test_role(self):
        row = self.people[11]
        self.assertEqual(row['role'], 'gunner')
        fix = row['roleCorrection']
        self.assertEqual((fix['old'], fix['new']), ('loader', 'gunner'))
        self.assertEqual(fix['source'], [25, '/corrections/0'])
        self.assertIn('裝填手', fix['baselineEvidence'])

    def test_acceptance(self):
        giri = next(d for d in self.new['L3'] if d['detailId'] == '30:/ogin:32:giri')
        self.assertEqual(giri['value'], 1)
        self.assertFalse(giri['scoring'])
        a = giri['acceptance']
        self.assertEqual(a['status'], 'user_accepted_candidate')
        self.assertEqual(a['source'], [31, '/giri'])
        self.assertEqual(a['individualOrder'], 'unconfirmed')
        self.assertFalse(a['allEvidenceVerified'] or a['independentScoring'])
        self.assertEqual([e['scope'] for e in a['evidence']], ['behavior', 'crew'])

    def test_dictionary(self):
        self.assertEqual(self.result['unregisteredL2'], [])
        entry = self.new['candidateDictionary']['p/maternal_personality']
        self.assertFalse(entry['mappingEnabled'])
        self.assertIn('中嶋', entry['citation']['original']['rule'])
        for i in (44, 45):
            cells = {(t['dimension'], t['tag']): t['candidateValue'] for t in self.people[i]['traits']}
            self.assertEqual(cells['p', 'maternal_personality'], .95)
            self.assertEqual(cells['a', 'caretaking'], .4)

    def test_isolation(self):
        old = read(ROOT / 'integrity-audit.json')['isolation']
        refs = [key for row in self.result['L5'] for key in row['blockedRefs']]
        self.assertCountEqual(refs, old['pendingL5ReferencesToIsolated'])
        self.assertEqual(self.result['blockedL5'], 10)
        self.assertEqual(self.result['formalMappingEligible'], 0)
        self.assertEqual(len(self.result['L5']), 116)
        self.assertEqual(self.result['isolatedCounts'],
                         dict(unknown=15, withdrawn=5, superseded=33, hypothesis_not_scoring=3))

    def test_mixed_and_invalid_references(self):
        valid = dict(state='candidate', value=0)
        for bad in [dict(state=s, value=1) for s in
                    ('unknown', 'withdrawn', 'superseded', 'hypothesis_not_scoring', 'other')] + [
                        dict(valid, supersededBy='new'), dict(valid, value=None), None]:
            index = {'ok': valid, 'bad': bad}
            for refs in ([], ['missing'], ['bad'], ['ok', 'bad']):
                check = eligibility(dict(detailRefs=refs), index)
                self.assertFalse(check['reviewOnly'] or check['formalMappingEligible'])
        self.assertTrue(eligibility(dict(detailRefs=['ok']), index)['reviewOnly'])

    def test_mika(self):
        review = self.new['evidenceReview']
        self.assertEqual(review['characterId'], 52)
        self.assertEqual(review['cause'], 'source_lacks_atomic_details')
        self.assertEqual(len(review['researchOnly']), 5)
        self.assertFalse(any(d['characterId'] == 52 or 52 in (d['crewIds'] or [])
                             for d in self.new['L3']))

    def test_rebuild(self):
        for seed in ('13', '57'):
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, '-B', ROOT / 'overlay.py', '--out', tmp],
                               cwd=tmp, env=dict(os.environ, PYTHONHASHSEED=seed), check=True)
                self.assertEqual((Path(tmp) / 'review-02.json').read_bytes(),
                                 (ROOT / 'review-02.json').read_bytes())


if __name__ == '__main__':
    unittest.main()
