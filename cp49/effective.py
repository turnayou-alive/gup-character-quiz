"""Read-only CP49 status projection. Never creates tickets or updates the ledger."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

if __package__:
    from .ledger import CLOSED, ROOT, STATES, check_transition, require
else:
    from ledger import CLOSED, ROOT, STATES, check_transition, require

PIN = 'dce459897ae12f429d945c47d04379679b29bfa6237038fa1616cb421828e31a'
OVERLAY = ROOT / 'cp49/decisions.json'
FIELDS = {'eventId', 'targetId', 'previousEventId', 'status', 'basis', 'source',
          'reason', 'authorization', 'impact', 'remaining', 'relatedIds'}
ROUTES = {'CP49', 'CP50', 'research'}


def distinct(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f'duplicate JSON field: {key}')
        obj[key] = value
    return obj


def text(value):
    return isinstance(value, str) and bool(value.strip())


def read_overlay(path):
    doc = json.loads(path.read_bytes(), object_pairs_hook=distinct)
    require(isinstance(doc, dict) and set(doc) == {'schema', 'ledgerSha256', 'events'}
            and type(doc['schema']) is int and doc['schema'] == 1
            and doc['ledgerSha256'] == PIN and isinstance(doc['events'], list), 'wrong overlay')
    return doc['events']


def resolve(ref, cache):
    """Repository JSON pointer or exact Markdown quotation. A null leaf is valid."""
    require(isinstance(ref, dict) and text(ref.get('file')), 'missing source file')
    path = (ROOT / ref['file']).resolve()
    require(not Path(ref['file']).is_absolute() and path.is_relative_to(ROOT)
            and path.is_file() and path != OVERLAY, f'invalid source: {path.name}')
    if path.suffix == '.md':
        require(set(ref) == {'file', 'quote'} and text(ref['quote'])
                and ref['quote'] in path.read_text(encoding='utf-8'), 'missing quotation')
        return
    require(path.suffix == '.json' and set(ref) == {'file', 'pointer'}
            and text(ref['pointer']) and ref['pointer'].startswith('/'), 'invalid source pointer')
    if path not in cache:
        cache[path] = json.loads(path.read_bytes(), object_pairs_hook=distinct)
    node = cache[path]
    for token in ref['pointer'][1:].split('/'):
        require(not re.search('~(?![01])', token), 'bad JSON pointer escape')
        key = token.replace('~1', '/').replace('~0', '~')
        if isinstance(node, list):
            require(re.fullmatch('0|[1-9][0-9]*', key) and int(key) < len(node), 'bad list index')
            node = node[int(key)]
        else:
            require(isinstance(node, dict) and key in node, f'missing pointer: {key}')
            node = node[key]


def work_set(tasks):
    """Ordering, duplicates and whitespace do not change the work."""
    return {(task['route'], ' '.join(task['work'].split())) for task in tasks}


def validate(event, rows, seen, cache):
    require(isinstance(event, dict) and FIELDS <= event.keys(), 'incomplete event')
    for field in ('targetId', 'eventId', 'status', 'reason', 'authorization', 'impact'):
        require(text(event[field]), f'missing {field}')
    key = event['targetId']
    require(key in rows and event['eventId'] not in seen, f'unknown ID or duplicate event: {key}')
    row = rows[key]
    old = row['history'][-1] if row['history'] else None
    before, after = row['effectiveStatus'], event['status']
    require(event['previousEventId'] == (old['eventId'] if old else None),
            f'duplicate or out-of-order ruling: {key}')
    require(after in STATES, f'invalid status: {key}')
    require(set(event) == (FIELDS | {'trigger'} if before in CLOSED else FIELDS),
            'unexpected fields or missing reopening trigger')
    require(isinstance(event['basis'], list) and event['basis'], 'basis required')
    for ref in [event['source'], *event['basis']]:
        resolve(ref, cache)
    links = event['relatedIds']
    require(isinstance(links, list) and all(text(x) and x in rows and x != key for x in links)
            and len(links) == len(set(links)), 'invalid relation')
    todo = event['remaining']
    require(isinstance(todo, list), 'remaining must be a list')
    for task in todo:
        require(isinstance(task, dict) and set(task) == {'route', 'work'}
                and text(task['route']) and task['route'] in ROUTES and text(task['work']),
                'invalid remaining work')
    if before == after:
        # Amend open work only. Closed states still require a real transition.
        require(before not in CLOSED and todo and work_set(todo) != work_set(old['remaining']),
                f'closed or unchanged work: {key}')
        require(set(links) == set(old['relatedIds']), 'work amendment changed relations')
    if old:
        require(before not in CLOSED or text(event['trigger']), 'missing reopening trigger')
        check_transition(before, after, dict(event, oldBasis=old['basis'], newBasis=event['basis']))


def load(path=OVERLAY, *, previous=None):
    """Replay ordered events. Compare against a trusted prior overlay before accepting updates."""
    raw = (ROOT / 'ISSUE_LEDGER.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest() == PIN, 'PR9 ledger drift')
    ledger = json.loads(raw)
    events = read_overlay(Path(path))
    if previous is not None:
        prior = read_overlay(Path(previous))
        require(events[:len(prior)] == prior, 'prior events edited or removed')
    rows = {}
    for key, entry in {**ledger['issues'], **ledger['children']}.items():
        parent = ledger['issues'][entry['itemId']]
        rows[key] = dict(initialStatus=entry['initialStatus'], suggestedStatus=entry['suggestedStatus'],
                         effectiveStatus=None, history=[], permanentRestriction=parent['permanentRestriction'],
                         remaining=None, relatedIds=[], itemId=entry['itemId'])
    seen = set()
    cache = {ROOT / 'ISSUE_LEDGER.json': ledger}
    for event in events:
        validate(event, rows, seen, cache)
        seen.add(event['eventId'])
        row = rows[event['targetId']]
        row['history'].append(event)
        row.update(effectiveStatus=event['status'], remaining=event['remaining'],
                   relatedIds=event['relatedIds'])
    return ledger, rows


def review(ledger, rows, section='summary'):
    hints = ledger['review']
    if section == 'decisions':
        return dict(inherited=ledger['inheritance'],
                    constraints={k: ledger['issues'][k]['inheritedConstraint'] for k in hints['inherited']},
                    recorded={k: r['history'][-1] for k, r in rows.items() if r['history']})
    if section == 'tags':
        result = {}
        for key, child in ledger['children'].items():
            refs = ledger['issues'][child['itemId']]['laterReferences']
            if child['sameTagReferenceOrdinals']:
                result[key] = [refs[n] for n in child['sameTagReferenceOrdinals']]
        return result
    if section == 'gaps':
        return {name: hints[name] for name in ('evidenceGaps', 'riskFlags', 'isolatedDetailIds', 'research')}
    if section == 'routes':
        pending = {route: [k for k in keys if rows[k]['effectiveStatus'] is None]
                   for route, keys in ledger['routes'].items() if route in ROUTES}
        recorded = {route: [] for route in sorted(ROUTES)}
        for key, row in rows.items():
            for task in row['remaining'] or []:
                recorded[task['route']].append(dict(targetId=key, work=task['work']))
        return dict(unadjudicatedHints=pending, recordedRemaining=recorded,
                    permanent=ledger['routes']['permanent'])
    require(section == 'summary', 'unknown review')
    return dict(issues=len(ledger['issues']), children=len(ledger['children']),
                statuses=Counter(r['effectiveStatus'] or 'UNDECIDED' for r in rows.values()),
                inherited=len(ledger['inheritance']), sameTagChildren=len(review(ledger, rows, 'tags')),
                historicalGaps={k: len(v) for k, v in review(ledger, rows, 'gaps').items()},
                historicalRoutes={k: len(v) for k, v in ledger['routes'].items()})


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--overlay', type=Path, default=OVERLAY)
    parser.add_argument('--previous', type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--id')
    mode.add_argument('--review', choices=['summary', 'decisions', 'tags', 'gaps', 'routes'],
                      default='summary')
    try:
        args = parser.parse_args()
        ledger, rows = load(args.overlay, previous=args.previous)
        if args.id is not None:
            require(args.id in rows, 'unknown target')
            output = rows[args.id]
        else:
            output = review(ledger, rows, args.review)
        print(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True))
    except (ValueError, OSError) as error:
        parser.error(str(error))
