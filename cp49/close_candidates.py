"""CP49A-CLOSE: read-only addition to the verified 04 candidate view."""
import hashlib
import json
import sys

if __package__:
    from . import approved_candidates as previous
else:
    import approved_candidates as previous

from audit import require

ROOT = previous.ROOT
effective = previous.effective
prior = previous.prior
INDEX = 'cp49/CP49A-04-index.json'
CSV = 'cp49/CP49A-04-effective.csv'
BATCH = 'cp49/CP49A-ADDITIONAL-DECISIONS.json'
ORDER = 'cp49/CP49A-CLOSE.md'
BLOBS = {
    INDEX: 'd52e5086b34eecd89ccd68c221c131ed6974ae50',
    CSV: 'ef8616c59afb3135ccfec95cb4f01c8882a3dbe6',
    BATCH: 'b011af2244c0db088db8684245ca0cb62dff67a5',
    ORDER: '6885c8192b6ffc8215838f7af80643db6971d60a',
}
# Explicit comparison boundaries, independent of proposedComparisonAfterIntegration.
# No independent scene support for command, reconnaissance or general showcase.
POLICY = {
    'enigmatic_personality': ('individual', 'same_key'),
    'established_personal_philosophy': ('individual', 'same_key'),
    'philosophical_banter': ('pair', 'scope_review'),
    'adaptive_tactical_command': ('mixed', 'excluded'),
    'reconnaissance_contribution': ('mixed', 'excluded'),
    'showcase': (None, 'excluded'),
}
ROUTES = {
    'romance_enthusiasm': ('D', '官方設定已有支持，待獨立強度依據'),
    'flower_arrangement_self_expression': ('E', '核對花道自我表達與既有藝術弧光差異'),
    'academic_talent': ('D', '學業天賦須有領域強度依據，不外推通用技能'),
    'morning_difficulty': ('D', '起床困難僅為習性，待強度依據'),
    'student_council_coordination': ('F', '需個人協調事例，請理乃確認能力或弧光歸屬'),
    'social_blind_spot': ('D', '需支持該特質的強度依據'),
    'short_temper': ('F', '沿用溫和優先，僅新證據可複核描述差異，不推定成長'),
    'roman_history': ('D', '須區分羅馬史興趣與既有知識'),
    'wwii_german_history': ('D', '須區分二戰德國史興趣與既有知識'),
    'bakumatsu_history': ('D', '須區分幕末史興趣與既有知識'),
    'tactical_innovation': ('F', '須有戰術發明權直接證據，運用不證明發明'),
    'fashion_interest': ('F', '須定位動畫中的本人時尚興趣'),
    'cute_small_things_preference': ('F', '須有獨立於愛里壽的本人興趣證據'),
    'general_caretaking': ('F', '須有一般照顧的個人證據，不推定母性'),
}


def pinned(path):
    raw = (ROOT / path).read_bytes()
    require(hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == BLOBS[path], path)
    return raw


def validate(doc, batch):
    require('close' not in doc, 'already integrated')
    require(batch['baseCommit'] == '5066ddea97974acb35e09187a8c78fa9cd183056'
            and batch['sourceBlob'] == BLOBS[INDEX], 'wrong base')
    policy = batch['policy']
    require(batch['kind'] == 'producer_approved_candidate_decisions'
            and effective.text(batch['producerApproval']['quote'])
            and all(policy[k] is True for k in ('historyImmutable', 'retainD02',
                                                 'integrationAuthorizationRequired'))
            and all(policy[k] is False for k in ('applyToCandidateMatrix', 'formalMappingEligible',
                                                 'scoring', 'dispatch')), 'authorization')
    entries = batch['decisions']
    require(len(entries) == policy['approvedCount'] == 6 and
            len({x['originalId'] for x in entries}) == len({x['decisionId'] for x in entries}) == 6
            and {x['tag'] for x in entries} == set(POLICY), 'duplicate or missing ID')
    cache = {(ROOT / INDEX).resolve(): doc}
    for x in entries:
        uid = x['originalId']
        require(uid in doc['groups']['E'], 'not an original E row')
        row = doc['rows'][uid]
        require(x['authority'] == 'producer_approved_candidate'
                and x['status'] == 'approved_pending_integration'
                and x['evidenceRestrictionRetained'] is True
                and all(effective.text(x[k]) for k in ('reason', 'restriction')), 'authority ' + uid)
        value = x['approvedCandidate']
        require(type(value) in (int, float) and 0 <= value <= 1, 'value ' + uid)
        require(row['id'] == uid and not row['successor'] and row['scope'] == POLICY[row['tag']][0]
                and all(row[k] == x[k] for k in ('layer', 'members', 'targets', 'scope', 'characterId', 'tag')),
                'identity or scope ' + uid)
        before = {k: row[k] for k in ('baseline', 'recorded', 'effective', 'proposedValue', 'category',
                                     'comparison', 'state', 'authority', 'proposalAuthority')}
        require(prior.matrix.encode(before) == prior.matrix.encode(x['previous'])
                and row['chain'] == x['previousHistory'] and row['rules'] == x['permanentRuleIds']
                and row['limitation'] == x['previousLimitation'], 'previous ' + uid)
        ref = INDEX + '#/rows/' + uid.replace('~', '~0').replace('/', '~1')
        refs = {ref, row['source'], *row['decisionRefs'], *(h['source'] for h in row['chain'])}
        require(refs == set(x['sourceRefs']), 'sources ' + uid)
        for link in refs:
            file, path = link.split('#', 1)
            target = dict(quote='## ' + path.upper()) if file.endswith('.md') else dict(pointer=path)
            effective.resolve(dict(file=file, **target), cache)
    # Even a plausible edit to a valid value or restriction needs fresh authorization.
    require(batch == json.loads(pinned(BATCH)), 'unapproved batch')


def build():
    pinned(ORDER)
    doc = previous.build()
    require(prior.render(doc).encode() == pinned(INDEX) and prior.table(doc).encode() == pinned(CSV),
            '04 rebuild differs')
    batch = json.loads(pinned(BATCH), object_pairs_hook=effective.distinct)
    validate(doc, batch)
    rows = doc['rows']
    integrated = {}
    excluded = []
    for i, x in enumerate(batch['decisions']):
        uid = x['originalId']
        row = rows[uid]
        integrated[x['decisionId']] = uid
        ref = BATCH + '#/decisions/' + str(i)
        mode = POLICY[x['tag']][1]
        blocked = mode == 'excluded'
        if blocked:
            excluded.append(uid)
        row['chain'].append(dict(action='approve_candidate', decisionId=x['decisionId'], source=ref,
                                 previous=row['effective'], previousRecord=x['previous'],
                                 priorLimitation=row['limitation'], priorQuestion=row['question'],
                                 value=x['approvedCandidate'], basis=x['reason'],
                                 restriction=x['restriction'], context=x['sourceRefs']))
        row['decisionRefs'].extend([ref, BATCH+'#/producerApproval'])
        row.update(approvedCandidate=x['approvedCandidate'], authority=x['authority'],
                   state='approved_candidate', category='E' if blocked else 'A',
                   effective=None if blocked else x['approvedCandidate'], comparison=mode,
                   proposedValue=None, proposalAuthority=None, limitation=x['restriction'],
                   question='CP49F 待獨立證據及另行裁定，維持比較隔離。' if blocked else None)

    remaining = sorted(set(doc['groups']['E']) - set(integrated.values()))
    routes = {}
    for uid in remaining:
        row = rows[uid]
        stage, condition = ROUTES[row['tag']]
        routes[uid] = dict(stage='CP49'+stage, condition=condition, state=row['state'],
                           source=row['chain'][-1]['source'], issueIds=row['issueIds'])
    require(len(routes) == 18 and all(rows[k]['comparison'] == 'excluded'
                                      and rows[k]['effective'] is None for k in remaining), 'routing')
    doc['close'] = dict(base='9bd0647f55f606edfb42a6792b1554a4878543fe', blobs=BLOBS,
                        producerApproval=batch['producerApproval'], integratedIds=integrated,
                        approvedExcluded=sorted(excluded), unapprovedRoutes=routes,
                        pendingProposals=sorted(k for k, r in rows.items() if r['proposedValue'] is not None),
                        evidenceReviewCP49F=['安丘比偵察', '安丘比通用高光', '米卡琴聲聲納與個人指揮',
                                             '艾爾文發明權', 'CP44動畫第4話三人個別演出', '安曇時尚'])
    doc['groups'] = {c: sorted(k for k, r in rows.items() if r['category'] == c) for c in 'ABCDE'}
    doc['counts'] = {c: len(ids) for c, ids in doc['groups'].items()}
    return doc


def table(doc):
    # One extra export column, including the eight approvals already applied in 04.
    rows = {k: dict(r, approvedCandidate=r.get('approvedCandidate', r['effective']
                    if r['authority'] == 'producer_approved_candidate' else None))
            for k, r in doc['rows'].items()}
    return prior.table({'rows': rows})


if __name__ == '__main__':
    if sys.argv[1:] not in (['csv'], ['json']):
        sys.exit('usage: python3 cp49/close_candidates.py csv|json')
    sys.stdout.write((table if sys.argv[1] == 'csv' else prior.render)(build()))
