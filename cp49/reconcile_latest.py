"""CP49A-03 read-only reconciliation. Requires Git history for R06 replay."""
import csv
import hashlib
import io
import json
import sys
from collections import Counter

if __package__:
    from . import foundation_review as legacy, horizontal_matrix as matrix
else:
    import foundation_review as legacy
    import horizontal_matrix as matrix

from audit import pointer, require

ROOT = matrix.ROOT
INDEX = 'cp49/CP49A-02-index.json'
PRODUCER = 'cp48/producer-04.json#'
CANDIDATE = 'cp48/candidate.json#'
TASK = 'cp49/CP49A-03.md'
ANCHOVY = '36:/details/1:40:reconnaissance_contribution'
SHINOBU = {'L2/10/p/calm', 'L2/10/p/composed'}
BERMUDA = dict(matureAppearance='mature', olderSisterAppearance='older_sister_appearance',
               specificCaptainDoting='specific_captain_doting', maternalCandidate='maternal_candidate',
               generalCaretaking='general_caretaking', cuteSmallThingsHypothesis='cute_small_things_preference')


def inputs():
    # build() replays R06 with trusted R05, validates raw sources and both CP48 layers.
    doc = matrix.build()
    queue = matrix.queue(doc)
    require(doc == matrix.read(INDEX) and queue == matrix.read('cp49/CP49A-02-review-queue.json')
            and matrix.table(doc).encode() == (ROOT / 'cp49/CP49A-02-matrix.csv').read_bytes(),
            'horizontal export drift')
    require(sum('pilot' in x for x in doc['rows'].values()) == 10, 'pilot')
    cp44 = doc['issues']['item/CP44/pending_evidence/0']
    require(cp44['effectiveStatus'] == 'DEFERRED' and cp44['eventIds'][-1] == 'CP49-00-R06-01', 'R06')
    return doc, queue['summary']


def inventory(doc):
    # Only reuse immutable group membership and source locations, never R05 statuses.
    raw = (ROOT / 'cp49/revision-audit-03.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest() == legacy.SNAPSHOT, 'historical index')
    audit = json.loads(raw)
    files = audit['sources']
    originals = {cp: matrix.read(path) for cp, path in files.items()}
    found = {}
    groups = set()
    for group, ids in audit['byFeature'].items():
        for key in ids:
            x = audit['children'][key]
            kind = x['suggestedReview']
            if kind not in (legacy.DIRECTION, legacy.REVISION):
                continue
            target, = [r for r in doc['rows'].values() if not r.get('supersededBy')
                       and key in r['direct'] + r.get('lineageIssues', [])]
            require(key not in found and target['candidate'] == x['candidate']
                    and target['baseline'] == x.get('baseline'), key)
            for step in [x, *x['chain']]:
                require(pointer(originals[str(step['cp'])], step['pointer']) == step['original'], key)
            if x['layer'] == 'L2':
                expected = [dict(source=files[str(h['cp'])]+'#'+h['pointer'],
                                 previous=h['previousCandidate'], value=h['value']) for h in x['chain']]
            else:
                expected = [h['detailId'] for h in x['chain']]
            require(expected == target['history'], key)
            item = dict(kind=kind, group=group, row=target['id'], issue=doc['issues'][key],
                        limits=x['limits'])
            if kind == legacy.DIRECTION:
                cp, path = legacy.SOURCES[x['characterId']]
                item.update(directionSource=files[str(cp)]+'#'+path,
                            historicalWording=pointer(originals[str(cp)], path),
                            interpretation=legacy.SCOPE[x['characterId'], x['tag']])
            else:
                groups.add(group)
            found[key] = item
    require(len(found) == 241 and len(groups) == 197 and
            sum('directionSource' in x for x in found.values()) == 29, 'inventory')
    return found


def revision(doc, row, source, old, value, action):
    raw = doc['sources'][source]['original']
    fields = ('reason', 'why', 'operation', 'note', 'evidence', 'e', 'rule', 'status', 'activation', 'decisionReason')
    reasons = {k: raw[k] for k in fields if isinstance(raw, dict) and k in raw}
    context = [u['source'] for u in row['uses'] if u['role'] == 'sourceContext'
               and u['source'].split('#')[0] == source.split('#')[0]]
    file = source.split('#')[0]
    # Quote nearby rationale separately. A chapter's evidence list is not a
    # per-trait finding, nor is a source's 'old' necessarily the previous step.
    for ref in context:
        text = doc['sources'][ref]['original']
        if isinstance(text, dict):
            text = text.get(str(row['characterId']), text.get(row['tag']))
        if isinstance(text, str) and not text.startswith('http'):
            reasons.setdefault('contextOnly', {})[ref] = text
    if file.endswith('-37.json') and action == 'withdrawn':
        context.append(file+'#/withdrawn')
        reasons['withdrawal'] = matrix.read(file)['withdrawn']
        require('GIRI 0.80' in reasons['withdrawal'], source)
        reasons['reportedPrevious'] = 0.80
    if file.endswith('-42.json'):
        context.append(file+'#/calibration')
    if file.endswith('-26.json'):
        context.append(file+'#/policy')
    if isinstance(raw, dict) and ('old' in raw or 'previous' in raw):
        reasons['reportedPrevious'] = raw.get('old', raw.get('previous'))
    if not reasons.keys() - {'reportedPrevious', 'contextOnly'}:
        reasons['operationBasis'] = ('依 ' + source.split('#')[1] + ' 的 ' + action +
                                     ' 操作繼承，無逐值理由欄，參見 context 與原件')
    return dict(source=source, previous=old, value=value, action=action,
                basis=reasons, context=context)


def history(doc, row):
    chain = []
    if row['layer'] == 'L2':
        current = row['baseline']
        for h in row['history']:
            require(h['previous'] == current, row['id'])
            value = h['value']
            action = ('withdraw' if value is None else 'add' if current is None else
                      'retain' if current == value else 'replace')
            chain.append(revision(doc, row, h['source'], current, value, action))
            current = value
        require(current == row['candidate'], row['id'])
    else:
        previous = None
        for uid in row['history']:
            x = doc['rows'][uid]
            ref, = [u['source'] for u in x['uses'] if u['role'] in ('atomicRecord', 'supplement')]
            step = revision(doc, x, ref, previous, x['candidate'], x['state'])
            step.update(detailId=uid, supersedes=x.get('supersedes'), supersededBy=x.get('supersededBy'))
            chain.append(step)
            previous = x['candidate']
    return chain


def record(doc, x):
    uid = x['id']
    review = x.get('review') or {}
    link = review.get('isolationReview', {}).get('reviewLink', {})
    successor = x.get('supersededBy')
    if link.get('kind') == 'replaced_by':
        successor = link['detailId']
    if successor:
        y = doc['rows'][successor]
        require(y['characterId'] == x['characterId'] and
                (y.get('supersedes') == uid or link.get('detailId') == successor), uid)
    current = x['candidate']
    category, question = 'A', None
    if successor or x['state'] == 'withdrawn':
        category, current = 'B', None
    elif x['applicability'] == 'isolated':
        category, current = 'E', None
        question = review.get('isolationReview', {}).get('action', '維持隔離') + '。是否另有可用依據？不從關聯項回填。'
    require(current is None or x['state'] in ('baseline', 'candidate'), uid)
    auth = ('inherited_baseline' if x['state'] == 'baseline' else
            x.get('acceptance', {}).get('status', 'historical_record'))
    refs = [u['source'] for u in x['uses'] if u['role'] in
            ('producer', 'candidateAcceptance', 'sharedCalibration', 'scopeReview', 'planningDirection')]
    if uid in ('L2/44/a/caretaking', 'L2/45/a/caretaking',
               'L2/44/p/maternal_personality', 'L2/45/p/maternal_personality'):
        refs.append('optimization-pravda-evidence-38.json#/userCalibration')
    if any(h.get('source', '').split('#')[0].endswith('-32.json')
           for h in x['history'] if isinstance(h, dict)) or x.get('sourceCP') == 32:
        refs.append('optimization-saunders-evidence-33.json#/userAcceptance')
    if uid == 'L2/36/a/showcase':
        refs.append(doc['issues']['item/CP31/holds/3']['source'])
    if uid in SHINOBU:
        # The rationale conflicts, but there is no numeric counter-order.
        category, current = 'C', None
        refs += [PRODUCER+'/decisions/1', doc['issues']['item/CP25/holds/0']['source'],
                 'optimization-all-character-audit-15.json#/changes/2']
        question = 'CP15 以短氣下修，溫和優先後缺獨立支持。請分別複核冷靜、沉著與耐心，不推定成長或恢復舊高值。'
    if uid in (ANCHOVY, 'L2/40/a/showcase'):
        refs.append('DECISION_LOG.md#d-20261216-02')
        question = '未核偵察不得採用。一般高光另需獨立依據，不以 /sources/7 或 /9 歸功。'
        category, current = 'E', None
    return dict(id=uid, characterId=x['characterId'], members=x['members'], name=x['name'],
                layer=x['layer'], dimension=x['dimension'], tag=x['tag'], category=category,
                state=x['state'], baseline=x['baseline'], recorded=x['candidate'], effective=current,
                proposedValue=None, scope=x['scope'], targets=review.get('relationshipTargets', []),
                comparison=x['applicability'] if current is not None else 'excluded',
                authority=auth, decisionRefs=refs, successor=successor, question=question,
                limitation=' '.join(filter(None, [x['limitation'], x.get('pilot', {}).get('limitation')])),
                source=INDEX+'#/rows/'+uid.replace('~', '~0').replace('/', '~1'),
                baselineSource=CANDIDATE+x['baselinePath'] if x.get('baselinePath') else None,
                chain=history(doc, x), rules=x['rules'], issueIds=x['direct'] + x.get('lineageIssues', []),
                absoluteAbility=None, relativeAbility=None, appealRepresentativeness=None)


def check(row, valid, reason):
    """Quarantine a real mismatch, never synthesize a corrective value."""
    if not valid:
        row.update(category='D', comparison='excluded', effective=None, question=reason)


def planning(doc, rows, producer):
    restrictions = producer['restrictions']
    require(restrictions['valuesAreAssistantProposalsNotProducerScores'] and not any(
        restrictions[k] for k in ('applyToCandidateMatrix', 'formalMappingEligible', 'scoring')), 'authority')
    mika, gentle, fashion, invention, team = producer['decisions']
    for pos, decision in enumerate([gentle, fashion, invention], 1):
        row = rows[decision['detailId']]
        require(row['characterId'] == decision['characterId'], row['id'])
        row['question'] = decision['note'] + '。維持隔離，僅新證據可供複核。'
        check(row, row['recorded'] is None and row['state'] == 'unknown', '最新未知／隔離限制與現值不符，請核對。')

    for i, proposal in enumerate(mika['existingSupplementProposals']):
        row = rows[proposal['detailId']]
        ref = PRODUCER+f'/decisions/0/existingSupplementProposals/{i}'
        require(row['characterId'] == 52 and row['state'] == 'unvalued_candidate'
                and row['recorded'] is None and doc['sources'][ref]['original'] == proposal, ref)
        row['decisionRefs'].append(ref)
        row['proposedValue'] = proposal['proposedValue']
        if row['tag'] in ('unruffled_demeanor', 'philosophical_speech', 'kantele_interest'):
            row.update(category='C', question='依製作人處事、神秘發言或彈琴方向分別評估。聲納未核，不採提案值。')
        else:
            row['question'] = '補充項有企劃提案，原話未逐項確認強度方向。請判讀是否有獨立支持，勿外推哲學興趣。'
    show = rows['L2/52/a/showcase']
    show['decisionRefs'].append(PRODUCER+'/decisions/0/showcaseReview')
    require(mika['showcaseReview'] == dict(previousCandidate=show['recorded'],
                                          direction='review_upward', newValue=None), 'showcase')
    show.update(category='C', question='原候選仍在。請核對向上複核尺度，勿把車組高光當成個人指揮。')

    require(set(team['retain']) == set(BERMUDA), 'retention coverage')
    for cid in team['characterIds']:
        for field, tag in BERMUDA.items():
            row, = [r for r in rows.values() if r['characterId'] == cid and r['tag'] == tag
                    and not r['successor']]
            row['decisionRefs'].append(PRODUCER+'/decisions/4/retain/'+field)
            valid = row['recorded'] == team['retain'][field]
            if field == 'specificCaptainDoting':
                valid &= row['scope'] == 'directed' and [t['target']['id'] for t in row['targets']] == [56]
            if field in ('generalCaretaking', 'cuteSmallThingsHypothesis'):
                valid &= row['effective'] is None and row['state'] == (
                    'unknown' if field == 'generalCaretaking' else 'hypothesis_not_scoring')
                row['question'] = '限定對象寵愛不能證實一般照顧或嬌小事物興趣，維持隔離，待獨立證據。'
            row['limitation'] += ' 愛里壽限定，不外推母性。成熟與大姊姊外型不可雙計。'
            check(row, valid, '保留值、對象或隔離與 producer-04 不符，請核對。')

    # Distinct review-only keys, not additions to L2 or L3.
    for path, members, category in [
            ('/decisions/0/newProposals/0', [52], 'E'),
            ('/decisions/0/newProposals/1', [52, 53, 54], 'C'),
            ('/decisions/4/newProposal', [57, 58, 59], 'C')]:
        p = pointer(producer, path)
        uid = PRODUCER+path
        require(uid not in rows and p.get('crewIds', members) == members, uid)
        rows[uid] = dict(id=uid, characterId=members[0] if len(members) == 1 else None,
                         members=members, name='、'.join(doc['people'][str(i)]['name'] for i in members),
                         layer='proposal', dimension=None, tag=p['tag'], category=category,
                         state='proposal_only', baseline=None, recorded=None, effective=None,
                         proposedValue=p['proposedValue'], scope=p['scope'],
                         targets=[dict(target=dict(id=56, type='character'), direction='subject_to_target')]
                         if p['scope'] == 'directed' else [], comparison='excluded', authority='assistant_only',
                         decisionRefs=[uid], successor=None, question=p['note']+'。請判讀歸屬及尺度，未採值。',
                         limitation=p['note'], source=uid, baselineSource=None, chain=[],
                         rules=[k for k, rule in doc['rules'].items() if set(rule['characterIds']) & set(members)],
                         issueIds=[], absoluteAbility=None, relativeAbility=None, appealRepresentativeness=None)


def build():
    doc, hints = inputs()
    producer = matrix.read('cp48/producer-04.json')
    inherited = inventory(doc)
    rows = {uid: record(doc, x) for uid, x in doc['rows'].items()}
    planning(doc, rows, producer)
    for uid, row in rows.items():
        if row['layer'] == 'proposal':
            continue
        original = doc['rows'][uid]
        if row['tag'] == 'giri' and row['characterId'] in (40, 41, 42) and not row['successor']:
            check(row, row['state'] == 'withdrawn' and row['recorded'] is None, '核對 CP37 義氣撤回')
        if row['layer'] == 'L3' and row['effective'] is not None:
            review = original['review']
            check(row, review['reviewStatus'] == 'scope_confirmed' and
                  row['scope'] == review['attributionScope'] and
                  (row['scope'] not in ('pair', 'directed') or bool(row['targets'])),
                  '歸屬或關係對象與 03C 不符，請核對')
        if row['tag'] == 'composed_teasing' and row['characterId'] == 44:
            check(row, row['scope'] == 'directed' and
                  [(t['target']['id'], t['targetSpecificity']) for t in row['targets']] == [(43, 'exclusive')],
                  '請核對諾娜限定對象')
        if row['characterId'] == 36 and row['tag'] in ('high_speed_tactical_highlight',
                                                       'protecting_commander_under_risk'):
            check(row, row['scope'] == 'mixed', 'CP32 車組駕駛不得歸功個人')
    for cid in (44, 45):
        for key, expected in [('a/caretaking', 0.4), ('p/maternal_personality', 0.95)]:
            row = rows[f'L2/{cid}/{key}']
            check(row, row['recorded'] == expected, '請核對 CP38 母性與照顧保留值')
    for key, item in inherited.items():
        if 'directionSource' in item:
            rows[item['row']]['decisionRefs'].append(item['directionSource'])
    groups = {c: sorted(i for i, x in rows.items() if x['category'] == c) for c in 'ABCDE'}
    for row in rows.values():
        row['decisionRefs'].append('DECISION_LOG.md#d-20261216-07')
        row['decisionRefs'] = sorted(set(row['decisionRefs']))
        row['proposalAuthority'] = 'assistant_only' if row['proposedValue'] is not None else None
        require(row['category'] in 'AB' or row['question'], row['id'])
    require(sum(x['proposedValue'] is not None for x in rows.values()) == 9, 'proposal coverage')
    return dict(base='9e9bd6cd3ee0882a901218e96184c8f8179b9a31', overlay=doc['overlay'],
                adopted=False, formalMappingEligible=False, dispatch=False, producer=producer,
                policy=[s[2:] for s in (ROOT / TASK).read_text().split('## 2.')[1].split('## 3.')[0]
                        .splitlines() if s.startswith('- ')], decisionLog=doc['decisionLog'],
                guardrails=doc['guardrails'], densityWarning=doc['densityWarning'], hints=hints,
                rules=doc['rules'], issues=doc['issues'], inventory=inherited,
                groups=groups, counts={k: len(v) for k, v in groups.items()}, rows=rows)


def table(doc):
    stream = io.StringIO(newline='')
    rows = doc['rows']
    writer = csv.DictWriter(stream, fieldnames=list(next(iter(rows.values()))), lineterminator='\n')
    writer.writeheader()
    for uid in sorted(rows):
        writer.writerow({k: matrix.encode(v) if isinstance(v, (list, dict)) else v
                         for k, v in rows[uid].items()})
    return stream.getvalue()


def render(doc):
    return '{\n' + ',\n'.join(matrix.encode(k) + ':' + (
        '{\n' + ',\n'.join(matrix.encode(i)+':'+matrix.encode(v[i]) for i in sorted(v)) + '\n}'
        if k in ('rows', 'inventory', 'issues', 'rules') else matrix.encode(v))
        for k, v in sorted(doc.items())) + '\n}\n'


if __name__ == '__main__':
    if sys.argv[1:] not in (['csv'], ['json']):
        sys.exit('usage: python3 cp49/reconcile_latest.py csv|json')
    sys.stdout.write((table if sys.argv[1] == 'csv' else render)(build()))
