import os
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from integrate_03c import ROOT, build, read, selector, unique


class ReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = build()
        cls.old = read(ROOT / 'review-03b.json')
        cls.rows = cls.result['records']
        cls.index = {selector(r['sourceReferences'][0]): r for r in cls.rows}
        cls.isolated = [r for r in cls.rows if 'isolationReview' in r]

    def test_history(self):
        self.assertEqual(len(self.rows), 243)
        self.assertEqual(sum(r['state'] == 'candidate' for r in self.rows), 219)
        for old, new in zip(self.old['records'], self.rows, strict=True):
            for key in old.keys() - {'relationshipTargets', 'evidenceStatus'}:
                self.assertEqual(new[key], old[key])
            if old['state'] == 'candidate':
                self.assertEqual(new['evidenceStatus'], old['evidenceStatus'])
        self.assertEqual(self.result['groups'], self.old['groups'])
        self.assertTrue(all(not g['independentScoring'] for g in self.result['groups']))

    def test_targets(self):
        expected = {
            (22, 5, 'school_commitment'): ['大洗女子學園'],
            (24, 7, 'school_devotion'): ['大洗女子學園'],
            (26, 22, 'unexpected_mutual_understanding'): [4],
            (28, 32, 'rough_exterior_respect_for_senior'): [7],
            (38, 44, 'devotion_to_specific_person'): [43],
            (38, 45, 'devotion_to_specific_person'): [43],
            (39, 46, 'sibling_combat_coordination'): [0],
            (40, 46, 'respect_for_independent_path'): [0, 47],
            (40, 46, 'encouraging_successor_independence'): [47],
            (40, 63, 'expressing_gratitude'): [0],
            (41, 48, 'receptive_to_juniors'): [49],
            (22, 2, 'friendly_banter'): [1], (43, 53, 'common_sense_reaction'): [52]}
        for key, ids in expected.items():
            links = self.index[key]['relationshipTargets']
            self.assertEqual([t['target'].get('id', t['target'].get('name')) for t in links], ids)
            for t in links:
                self.assertEqual(t['subjectId'], key[1])
                self.assertEqual(t['direction'], 'bidirectional' if key[0] in (26, 39)
                                 else 'subject_to_target')
        self.assertIn('綜合解讀', self.index[40, 46, 'respect_for_independent_path']['relationshipNote'])

    def test_specificity(self):
        for key, row in self.index.items():
            for t in row['relationshipTargets']:
                self.assertEqual(t['targetSpecificity'], {
                    (38, 44, 'composed_teasing'): 'exclusive',
                    (41, 48, 'receptive_to_juniors'): 'representative'}.get(key, 'unspecified'))
        producer = read(ROOT / 'producer-03b.json')
        self.assertEqual(self.result['producerObservation'], producer)
        row = self.index[38, 44, 'composed_teasing']
        self.assertEqual(row['relationshipTargets'][0]['target']['id'], 43)
        self.assertEqual(row['useRestrictions'], producer['decision'])

    def test_dispositions(self):
        self.assertEqual(len(self.isolated), 24)
        self.assertEqual(self.result['isolationCounts'], dict(keep_withdrawn=5, keep_superseded=1,
            keep_hypothesis=3, official_profile_supported=5, related_detail=4,
            profile_description_conflict=1, insufficient_evidence=5))
        for r in self.isolated:
            review = r['isolationReview']
            self.assertTrue(r['isolationReason'] and review['retainIsolation'])
            self.assertEqual(review['originalValue'], .85 if r['state'] == 'hypothesis_not_scoring' else None)

    def test_review_links(self):
        links = {r['sourceReferences'][0]['tag']: r['isolationReview']['reviewLink']['detailId'].split(':')[-1]
                 for r in self.isolated if 'reviewLink' in r['isolationReview']}
        self.assertEqual(links, dict(classical_beauty='modern_period_beauty',
            flower_arrangement_self_expression='artistic_self_expression',
            roman_history='roman_history_knowledge', wwii_german_history='wwii_german',
            bakumatsu_history='bakumatsu_history_knowledge'))

    def test_evidence_not_value(self):
        supported = [r for r in self.rows if r['evidenceStatus'] == 'official_profile_supported']
        self.assertEqual(len(supported), 5)
        for r in supported:
            self.assertEqual(r['state'], 'unknown')
            self.assertEqual(r['calibrationStatus'], 'pending')
            self.assertIsNone(r['isolationReview']['originalValue'])
        self.assertEqual(self.index[15, 10, 'short_temper']['evidenceStatus'], 'profile_description_conflict')
        self.assertEqual(self.result['l5Review'], read(ROOT / 'review-02.json')['L5'])
        self.assertEqual(len(self.result['l5Review']), 116)
        self.assertEqual(sum(bool(r['blockedRefs']) for r in self.result['l5Review']), 10)
        self.assertFalse(any(r['formalMappingEligible'] for r in self.rows + self.result['l5Review']))

    def test_mika(self):
        extra = self.result['supplements']
        self.assertEqual(len(unique(self.rows + extra, 'detailId')), 249)
        self.assertEqual(Counter(r['evidenceStatus'] for r in extra), dict(official_profile_supported=4,
                         historical_planning_interpretation=1, official_interaction_supported=1))
        for r in extra:
            self.assertEqual(r['characterId'], 52)
            self.assertIsNone(r['value'])
            self.assertFalse(r['scoring'] or r['formalMappingEligible'])
            self.assertEqual(r['calibrationStatus'], 'pending')
        by_tag = unique(extra, 'tag')
        self.assertEqual(by_tag['established_personal_philosophy']['sourceIds'], ['cp43'])
        pair = by_tag['philosophical_banter']
        self.assertEqual(pair['attributionScope'], 'pair')
        self.assertEqual(pair['relationshipTargets'][0]['target']['id'], 53)

    def test_rebuild(self):
        for seed in ('7', '91'):
            with tempfile.TemporaryDirectory() as folder:
                subprocess.run([sys.executable, '-B', ROOT / 'integrate_03c.py', '--out', folder],
                               env=dict(os.environ, PYTHONHASHSEED=seed), cwd=folder, check=True)
                self.assertEqual((Path(folder) / 'review-03c.json').read_bytes(),
                                 (ROOT / 'review-03c.json').read_bytes())


if __name__ == '__main__':
    unittest.main()
