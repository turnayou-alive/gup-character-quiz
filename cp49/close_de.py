"""CP49DE-CLOSE. Emit a review overlay without changing CP15 or inherited scores."""
import hashlib
import json
import sys
from collections import Counter

if __package__:
    from . import score_inheritance as scores
else:
    import score_inheritance as scores

from audit import pointer, require

ROOT = scores.ROOT
TASK = 'cp49/CP49DE-CLOSE.md'
INDEX = 'cp49/CP49B-01-index.json'
BLOBS = {TASK: '62c104327eb159d20622a274dcfdb5477162f021',
         INDEX: '334c9f583af8e24a591b31da865d96b11e6d0a5a', scores.SOURCE: scores.BLOB}
CP15 = 'optimization-all-character-audit-15.json'
HANA = '15:/details/1:2:flower_arrangement_self_expression'
OLD_ART = '22:/details/4:2:artistic_self_expression'
VALUES = {'15:/details/0:1:romance_enthusiasm': .95, '15:/details/4:4:morning_difficulty': .90}
DESCRIPTION = '15:/details/6:9:social_blind_spot'
# Values here are assertions on reference targets, never assignments to CP15.
REFERENCES = {
    '15:/details/3:4:academic_talent': {'L2/4/p/talent': 1, '22:/details/11:4:rapid_learning_talent': 1},
    '15:/details/9:12:roman_history': {'28:/details/0:12:roman_history_knowledge': 1},
    '15:/details/10:13:wwii_german_history': {
        '12:/erwin/proposed/wwii_german:13:wwii_german': 1,
        '13:/character/proposedDetailed/0/military_history_knowledge:13:military_history_knowledge': 1},
    '15:/details/11:15:bakumatsu_history': {'28:/details/5:15:bakumatsu_history_knowledge': 1},
    HANA: {'24:/characters/1/details/artistic_self_expression:2:artistic_self_expression': 1,
           '24:/characters/1/details/personal_aspiration:2:personal_aspiration': .95,
           '24:/characters/1/details/cross_domain_creative_inspiration:2:cross_domain_creative_inspiration': .95},
}
SEPARATE = {'24:/characters/1/details/flower_arrangement_skill:2:flower_arrangement_skill': 1,
            '24:/characters/1/details/received_recognition:2:received_recognition': .95,
            'L2/2/p/focus': .95}


def pinned(path):
    raw = (ROOT / path).read_bytes()
    require(hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == BLOBS[path], path)
    return raw


def validate_reference(rows, key, value, cid):
    target = rows[key]
    require(target['characterId'] == cid and target['category'] == 'A' and
            target['effective'] == value and target['successor'] is None, key)
    if target['tag'] == 'received_recognition':
        require(target['scope'] == 'directed' and target['comparison'] == 'scope_review'
                and target['targets'][0]['direction'] == 'target_to_subject', key)
    else:
        require(target['comparison'] == 'same_key' and target['scope'] in (None, 'individual'), key)


def integrate(base, lines):
    require('decisions' not in base, 'already integrated')
    rows = base['rows']
    routes = base['evidence']['routes']
    expected = set(VALUES) | set(REFERENCES) | {DESCRIPTION}
    require(len(expected) == 8 and expected == {i for i, x in routes.items()
                                              if x['stage'] in ('CP49D', 'CP49E')}, 'route mismatch')
    require(rows[OLD_ART]['successor'] in REFERENCES[HANA] and rows[OLD_ART]['effective'] is None
            and rows[OLD_ART]['comparison'] == 'excluded', 'CP22 supersession')
    original = json.loads((ROOT / CP15).read_bytes())
    decisions = {}
    for n, line in enumerate(lines, 1):
        if not line.startswith('| 15:/details/'):
            continue
        uid, label, reason = (s.strip() for s in line.strip('|').split('|'))
        require(uid in expected and uid not in decisions, 'unknown or duplicate ID')
        row, route = rows[uid], routes[uid]
        require(route['stage'] == ('CP49E' if uid == HANA else 'CP49D'), uid)
        file, path = route['source'].split('#')
        require(file == CP15 and uid == f"15:{path}:{row['characterId']}:{row['tag']}", uid)
        detail = pointer(original, path)
        require(detail['id'] == row['characterId'] and detail['tag'] == row['tag']
                and row['state'] == 'unknown' and row['comparison'] == 'excluded'
                and all(row[k] is None for k in ('baseline', 'recorded', 'effective',
                                                 'approvedCandidate', 'futureMappingValue')), uid)
        refs = REFERENCES.get(uid, {})
        separate = SEPARATE if uid == HANA else {}
        for key, value in {**refs, **separate}.items():
            validate_reference(rows, key, value, row['characterId'])
        value = VALUES.get(uid)
        action = 'candidate' if uid in VALUES else 'reference' if refs else 'description'
        require(label == (f'核准候選{value:.2f}' if value is not None else
                          '既有成果引用' if refs else '描述保留，暫不計分'), uid)
        require(all(key in reason for key in refs), uid)
        decisions[uid] = dict(action=action, approvedCandidate=value, references=list(refs),
                              separateContext=list(separate), scoring=False, reason=reason,
                              decisionSource=f'{TASK}#L{n}', previousRoute=route,
                              historicalRow=scores.reference(INDEX, 'rows', uid),
                              history=row['snapshot']+'/chain', originalDescription=detail['e'])
    require(decisions.keys() == expected, 'missing decision')
    # Keep all source rows and classification counts intact. Only workflow queues advance.
    stages = dict(base['stages'])
    for stage in ('CP49D', 'CP49E'):
        require(set(stages[stage]['existingGaps']) ==
                {k for k in decisions if routes[k]['stage'] == stage}, stage)
        stages[stage] = dict(stages[stage], existingGaps=[], gapCount=0)
    remaining = {k: v for k, v in routes.items() if k not in decisions}
    require(len(remaining) == 10 and all(v['stage'] == 'CP49F' for v in remaining.values()), 'F routes')
    uses = dict(base['uses'], evidence=[i for i in base['uses']['evidence'] if i not in decisions],
                handledDE=sorted(decisions))
    return dict(base, stages=stages, decisions=decisions, evidence=dict(base['evidence'], routes=remaining),
                uses=uses, decisionCounts=Counter(x['action'] for x in decisions.values()),
                closure=dict(blobs=BLOBS, checkpoint='2d49528a5ff0217a4866e1aa6c416cbfb23a6add',
                             authority=[s[2:] for s in lines if s.startswith('> ')],
                             meaning='魅力代表程度候選，僅供後續 G 與 CP50 審查，引用不代表等價或逐值核准'))


def build():
    # scores.build() already calls close_candidates.build() and verifies its pinned output.
    base = scores.build()
    require(scores.close.prior.render(base).encode() == pinned(INDEX), 'CP49B snapshot drift')
    return integrate(base, pinned(TASK).decode().splitlines())


if __name__ == '__main__':
    sys.stdout.write(scores.close.prior.render(build()))
