"""Synthetic decisions for isolated tests only. No approved decisions are included."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

if __package__:
    from . import effective as e
else:
    import effective as e

PARENT = 'item/CP22/holds/0'
CHILD = 'CP15/rows/0/traits/0'


def event(target=PARENT, status='RESOLVED', name='T1', previous=None):
    section = 'issues' if target.startswith('item/') else 'children'
    escaped = target.replace('/', '~1')
    return dict(eventId=name, targetId=target, previousEventId=previous, status=status,
                source=dict(file='CHANGE_CONTROL.md', quote='未知不假結案'),
                basis=[dict(file='ISSUE_LEDGER.json', pointer=f'/{section}/{escaped}/statusBasis')],
                reason='測試用', authorization='fixture only', impact='暫存副本',
                remaining=[], relatedIds=[])


def fixture():
    a = event()
    a.update(relatedIds=[CHILD], remaining=[dict(route='CP49', work='測試甲'),
                                           dict(route='research', work='測試乙')])
    return dict(schema=1, ledgerSha256=e.PIN, events=[a, event(CHILD, 'DEFERRED', 'T2')])


class EffectiveTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.path = self.folder / 'fixture.json'

    def read(self, *events, previous=None):
        doc = fixture()
        doc['events'] = events
        self.path.write_text(json.dumps(doc), encoding='utf-8')
        return e.load(self.path, previous=previous)

    def test_undecided(self):
        ledger, rows = self.read()
        self.assertEqual(len(rows), 1730)
        self.assertTrue(all(r['effectiveStatus'] is None and r['remaining'] is None
                            for r in rows.values()))
        self.assertEqual(rows[PARENT]['suggestedStatus'], 'CALIBRATION')
        self.assertEqual(e.review(ledger, rows, 'decisions')['recorded'], {})
        self.assertFalse(any(e.review(ledger, rows, 'routes')['recordedRemaining'].values()))

    def test_scopes_and_routes(self):
        ledger, rows = self.read(*fixture()['events'])
        self.assertEqual(rows[PARENT]['effectiveStatus'], 'RESOLVED')
        self.assertEqual(rows[CHILD]['effectiveStatus'], 'DEFERRED')
        self.assertEqual(rows[PARENT]['relatedIds'], [CHILD])
        self.assertIsNone(rows['item/CP15/rows/0']['effectiveStatus'])
        self.assertEqual(rows[PARENT]['permanentRestriction'], ledger['issues'][PARENT]['permanentRestriction'])
        routes = e.review(ledger, rows, 'routes')
        self.assertIn(PARENT, routes['permanent'])
        self.assertNotIn(PARENT, routes['unadjudicatedHints']['CP49'])
        for stage in ('CP49', 'research'):
            self.assertEqual(routes['recordedRemaining'][stage][0]['targetId'], PARENT)
        self.assertFalse(routes['recordedRemaining']['CP50'])

    def test_reject_bad_events(self):
        for bad in [dict(targetId='invented'), dict(status='DONE'), dict(basis=[]),
                    dict(authorization=' '), dict(relatedIds=[PARENT]), dict(relatedIds=['missing']),
                    dict(value=1), dict(remaining=[dict(route='permanent', work='x')]),
                    dict(previousEventId='missing')]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.read(dict(event(), **bad))

    def test_duplicates(self):
        for second in [event(CHILD), event(name='T2'), event(name='T2', previous='T1'),
                       event(status='OPEN', name='T2')]:
            with self.assertRaises(ValueError):
                self.read(event(), second)
        self.path.write_text('{"events":[],"events":[]}', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            e.load(self.path)

    def test_sources(self):
        for source in [None, dict(file='../hidden.md', quote='a'),
                       dict(file='missing.json', pointer='/foo'),
                       dict(file='CHANGE_CONTROL.md', quote='no such quotation'),
                       dict(file='ISSUE_LEDGER.json', pointer='/children/~9'),
                       dict(file='ISSUE_LEDGER.json', pointer='/inheritance/-1')]:
            with self.assertRaises(ValueError):
                self.read(dict(event(), source=source))
        # A pointer to null is valid and cannot acquire a numeric meaning.
        ref = dict(file='ISSUE_LEDGER.json', pointer='/issues/item~1CP22~1holds~10/finalStatus')
        self.read(dict(event(), basis=[ref]))

    def test_reopen(self):
        for closed in e.CLOSED:
            for trigger in ('new_evidence', 'contradiction', 'test_failure', 'producer_request'):
                old = event(status=closed)
                new = dict(event(PARENT, 'OPEN', 'T2', 'T1'), trigger=trigger)
                new['basis'] = [dict(file='CHANGE_CONTROL.md', quote='重開條件')]
                _, rows = self.read(old, new)
                self.assertEqual(rows[PARENT]['history'], [old, new])
                self.assertEqual(rows[PARENT]['effectiveStatus'], 'OPEN')

    def test_reopen_rejections(self):
        second = dict(event(PARENT, 'OPEN', 'T2', 'T1'), trigger='test_failure')
        for key in ('trigger', 'reason', 'authorization', 'impact', 'basis', 'source'):
            bad = second.copy()
            del bad[key]
            with self.assertRaises(ValueError):
                self.read(event(), bad)
        with self.assertRaises(ValueError):
            self.read(event(), dict(second, trigger='changed_mind'))

    def test_prior_overlay(self):
        self.read(event())
        prior = self.folder / 'prior.json'
        self.path.rename(prior)
        self.read(event(), event(CHILD, 'OPEN', 'T2'), previous=prior)
        with self.assertRaises(ValueError):
            self.read(previous=prior)
        with self.assertRaises(ValueError):
            self.read(dict(event(), reason='rewrite'), previous=prior)

    def test_review(self):
        ledger, rows = self.read(*fixture()['events'])
        summary = e.review(ledger, rows)
        self.assertEqual(summary['sameTagChildren'], 241)
        self.assertEqual(summary['historicalGaps']['evidenceGaps'], 66)
        self.assertEqual(len(e.review(ledger, rows, 'decisions')['recorded']), 2)
        for uid, links in e.review(ledger, rows, 'tags').items():
            self.assertTrue(all(link['scope'] and link['tag'] == ledger['children'][uid]['tag']
                                for link in links))

    def test_rebuild(self):
        self.read(*fixture()['events'])
        before = self.path.read_bytes()
        pinned = (e.ROOT / 'ISSUE_LEDGER.json').read_bytes()
        results = []
        for seed in ('29', '103'):
            env = dict(os.environ, PYTHONHASHSEED=seed)
            out = self.folder / f'ledger-{seed}.json'
            subprocess.run([sys.executable, '-B', e.ROOT / 'cp49/ledger.py', '--out', out],
                           env=env, check=True, cwd=self.folder, stdout=subprocess.PIPE)
            self.assertEqual(out.read_bytes(), pinned)
            results.append(subprocess.check_output([sys.executable, '-B', e.ROOT / 'cp49/effective.py',
                                                    '--overlay', self.path, '--review', 'decisions'],
                                                   env=env, cwd=self.folder))
            self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(results[0], results[1])
        self.assertEqual(json.loads(results[0])['recorded'][PARENT]['status'], 'RESOLVED')


if __name__ == '__main__':
    unittest.main()
