"""Emit the approved CP49F review alongside the intact D/E snapshot."""
import hashlib
import json
import sys
from collections import Counter

if __package__:
    from . import close_de as de
else:
    import close_de as de

from audit import pointer, require

render = de.scores.close.prior.render
TASK = 'cp49/CP49F-CLOSE.md'
RESEARCH = 'cp49/CP49F.md'
INDEX = 'cp49/CP49DE-CLOSE-index.json'
BLOBS = {
    TASK: '299bc98ec3db815f0543e3886e091423e503d573',
    RESEARCH: 'b99cce70bb3f2a5ef913cc32e8764c8c263cd4e8',
    INDEX: '3d232624561a7f3f86dab5ece5b1f90bde4130bc',
    'cp49/decisions.json': 'cedbf0641cb48764084b0e8f5fe25873c192e901',
}


def pinned(path):
    raw = (de.ROOT / path).read_bytes()
    require(hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == BLOBS[path], path)
    return raw


def doting_reference(rows, cid):
    tag = 'specific_captain_doting'
    key = f'45:/prior_user_calibration/{cid}/{tag}:{cid}:{tag}'
    row = rows[key]
    target, = row['targets']
    require(row['characterId'] == cid and row['scope'] == 'directed'
            and row['effective'] == .95 and row['authority'] == 'historical_record'
            and target['subjectId'] == cid and target['direction'] == 'subject_to_target'
            and target['target'] == {'id': 56, 'type': 'character'}, key)
    return de.scores.reference(INDEX, 'rows', key)


def integrate(base, lines):
    require('CP49F' not in base, 'already integrated')
    routes = base['evidence']['routes']
    quotes = {line[2:5]: line[2:] for line in lines if line.startswith('> F')}
    expected = {f'F{i:02}' for i in range(1, 11)}
    require(set(quotes) == expected and len(routes) == 10, 'incomplete batch')
    decisions, remaining, excluded = {}, {}, []
    for n, line in enumerate(lines, 1):
        if not line.startswith('| F'):
            continue
        batch, uid, action, value, reason = (s.strip() for s in line.strip('|').split('|'))
        require(batch in expected and uid in routes and uid not in decisions, uid)
        expected.remove(batch)
        row, route = base['rows'][uid], routes[uid]
        cid, tag = row['characterId'], row['tag']
        file, path = route['source'].split('#')
        # CP45's shared JSON pointer omits the individual ID in the historical row key.
        detail_path = path.replace('/prior_user_calibration/', f'/prior_user_calibration/{cid}/')
        require(uid == f"{uid.split(':')[0]}:{detail_path}:{cid}:{tag}"
                and route['stage'] == 'CP49F' and route['condition']
                and route['state'] == row['state'] and row['inheritance'] == 'isolated'
                and row['effective'] is None and row['approvedCandidate'] is None, uid)
        pointer(json.loads((de.ROOT / file).read_bytes()), path)
        quote = quotes[batch]
        label = quote.split('：', 1)[1].split('；')[0]
        if label in ('保留未知', '不採用'):
            require(action == ('unknown' if label == '保留未知' else 'excluded')
                    and value == 'null', batch)
        else:
            require(action == 'candidate' and label == value and value in ('0.50', '0.75'), batch)
        item = dict(decisionId=batch, action=action, approvedCandidate=json.loads(value),
                    producerQuote=quote, reason=reason, decisionSource=f'{TASK}#L{n}',
                    historicalRow=de.scores.reference(INDEX, 'rows', uid),
                    previousRoute=route, effective=None, scoring=False)
        if tag == 'cute_small_things_preference':
            require(quote.endswith('超喜歡愛里壽') and row['recorded'] == .85, uid)
            item['directedReference'] = doting_reference(base['rows'], cid)
            item['reason'] = reason.replace('同上', '超喜歡愛里壽，不外推；舊0.85僅歷史假設')
        decisions[uid] = item
        if action == 'excluded':
            excluded.append(uid)
        else:
            remaining[uid] = route
    counts = Counter(x['action'] for x in decisions.values())
    require(not expected and counts == dict(candidate=2, unknown=4, excluded=4), 'batch mismatch')
    # Inherited evidence.routes and uses are the D/E snapshot, not the current queue.
    return dict(base, CP49F=dict(
        blobs=BLOBS, decisions=decisions, counts=counts, planningPending=0,
        remainingEvidenceRoutes=remaining, excluded=excluded,
        approvedIsolation=base['evidence']['approvedExcluded'],
        restrictions=base['evidence']['restrictionsCP49F'],
        meaning='企劃已審定。未決證據沿用原條件，候選隔離。排除僅指不採用。'
                '愛里壽限定關愛只引用原權限與方向，不與反差合算。'))


def build():
    base = de.build()
    require(render(base).encode() == pinned(INDEX), INDEX)
    pinned(RESEARCH)
    pinned('cp49/decisions.json')
    return integrate(base, pinned(TASK).decode().splitlines())


if __name__ == '__main__':
    sys.stdout.write(render(build()))
