"""R05 and D-06 regression checks. Never write the repository overlay."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

if __package__:
    from . import effective as e, foundation_review as review
else:
    import effective as e
    import foundation_review as review


class FoundationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / 'overlay.json'
        self.previous = self.path.with_name('previous.json')
        self.draft = json.loads((e.ROOT / 'cp49/cp44-pending.example.json').read_bytes())
        self.key = self.draft['targetId']
        self.previous.write_bytes(subprocess.check_output(
            ['git', 'show', 'bc0b99700d4f5448a9710fc0713767a0477c0498:cp49/decisions.json'],
            cwd=e.ROOT))
        self.doc = json.loads(self.previous.read_bytes())
        self.old, = [x for x in self.doc['events'] if x['targetId'] == self.key]

    def replay(self, **changes):
        events = self.doc['events'] + [dict(self.draft, **changes)]
        self.path.write_text(json.dumps(dict(self.doc, events=events)))
        return e.load(self.path, previous=self.previous)

    def test_cp44_only_remaining_changes(self):
        original = e.OVERLAY.read_bytes()
        _, baseline = e.load(self.previous)
        ledger, rows = self.replay()
        after = rows.pop(self.key)
        before = baseline.pop(self.key)
        self.assertEqual(rows, baseline)
        self.assertEqual(after['history'], [self.old, self.draft])
        self.assertEqual(after['effectiveStatus'], 'DEFERRED')
        self.assertEqual(after['permanentRestriction'], before['permanentRestriction'])
        self.assertTrue(after['permanentRestriction'])
        rows[self.key] = after
        work = e.review(ledger, rows, 'routes')['recordedRemaining']['research']
        task, = [x['work'] for x in work if x['targetId'] == self.key]
        self.assertIn('具體演出', task)
        self.assertNotIn('裁定衍生作品範圍', task)
        self.assertEqual(e.OVERLAY.read_bytes(), original)

    def test_noop_or_clear(self):
        todo = self.old['remaining']
        for tasks in [[], todo, todo * 2, [dict(todo[0], work='  裁定衍生作品範圍\n')]]:
            with self.subTest(tasks=tasks), self.assertRaisesRegex(ValueError, 'unchanged'):
                self.replay(remaining=tasks)

    def test_reorder(self):
        old = next(x for x in self.doc['events'] if len(x['remaining']) > 1)
        with self.assertRaisesRegex(ValueError, 'unchanged'):
            self.replay(targetId=old['targetId'], previousEventId=old['eventId'],
                        status=old['status'], remaining=old['remaining'][::-1])

    def test_source_authority_and_scope(self):
        for change in [dict(source=dict(file='DECISION_LOG.md', quote='無此裁定')),
                       dict(authorization=' '), dict(basis=[]), dict(impact=''),
                       dict(relatedIds=['item/CP22/holds/0']), dict(previousEventId=None),
                       dict(eventId=self.old['eventId']), dict(value=1)]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.replay(**change)

    def test_closed_amendment_even_with_trigger(self):
        for status in e.CLOSED:
            event = next(x for x in self.doc['events'] if x['status'] == 'RESOLVED')
            event['status'] = status
            self.previous.write_text(json.dumps(self.doc))
            with self.subTest(status=status), self.assertRaisesRegex(ValueError, 'closed'):
                self.replay(targetId=event['targetId'], previousEventId=event['eventId'],
                            status=status, trigger='producer_request')
            event['status'] = 'RESOLVED'

    def test_prefix(self):
        self.old['reason'] += '改寫'
        with self.assertRaisesRegex(ValueError, 'prior events'):
            self.replay()

    def test_snapshot_and_sources(self):
        output = review.render()
        self.assertEqual(output, (e.ROOT / 'cp49/foundation-review-04.md').read_text())
        self.assertNotIn('裁定衍生作品範圍', output)
        _, directions, revisions, flags, _ = output.split('\n## ')[1:]
        snapshot = json.loads((e.ROOT / 'cp49/revision-audit-03.json').read_bytes())
        for uid, row in snapshot['children'].items():
            if row['suggestedReview'] == review.DIRECTION:
                line, = [s for s in directions.splitlines() if s.startswith('|' + uid + '|')]
                cp, path = line.split('|')[3].split()
                doc = json.loads((e.ROOT / snapshot['sources'][cp[2:]]).read_bytes())
                self.assertEqual(line.split('|')[4], review.pointer(doc, path))
            if row['suggestedReview'] == review.REVISION:
                self.assertIn(uid, revisions.replace(', ', '|').split('|'))
            if set(row['priority']) & {'risk', 'gaps'}:
                self.assertIn(uid, flags.replace(' → ', '|').split('|'))


if __name__ == '__main__':
    unittest.main()
