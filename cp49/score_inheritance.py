"""Read-only CP49B-01 score provenance. No scoring or calibration."""
import hashlib
import sys
from collections import Counter

if __package__:
    from . import close_candidates as close
else:
    import close_candidates as close

from audit import require

ROOT = close.ROOT
SOURCE = 'cp49/CP49A-CLOSE-index.json'
BLOB = 'b8569dba5b4081d29fa4c89b0b74979991742602'
QUEUE = 'cp49/CP49A-02-review-queue.json'
AXES = ('absoluteAbility', 'relativeAbility', 'appealRepresentativeness')
FIELDS = ('characterId', 'tag', 'dimension', 'layer', 'authority', 'state', 'category',
          'comparison', 'scope', 'targets', 'members', 'effective', 'baseline', 'recorded',
          'limitation', 'rules', 'successor', 'source', 'decisionRefs', *AXES)
# Only combinations explicitly supported by the accepted snapshot.
ACTIVE = {
    ('producer_approved_candidate', 'approved_candidate', 'same_key'): 'direct',
    ('producer_approved_candidate', 'approved_candidate', 'scope_review'): 'scoped',
    ('user_accepted_candidate', 'candidate', 'scope_review'): 'scoped',
    ('inherited_baseline', 'baseline', 'same_key'): 'baseline',
    ('historical_record', 'candidate', 'same_key'): 'historical',
    ('historical_record', 'candidate', 'scope_review'): 'historical',
}


def reference(file, section, key):
    return file + '#/' + section + '/' + key.replace('~', '~0').replace('/', '~1')


def classify(row):
    require(all(row[k] is None for k in AXES), 'axes already populated')
    if row['category'] in ('B', 'E'):
        require(row['effective'] is None and row['comparison'] == 'excluded', 'isolation')
        return 'isolated'
    key = row['authority'], row['state'], row['comparison']
    require(row['category'] == 'A' and key in ACTIVE and row['effective'] is not None
            and row['successor'] is None, 'unrecognized eligibility')
    require((row['comparison'] == 'same_key') == (row['scope'] in (None, 'individual')),
            'scope mismatch')
    return ACTIVE[key]


def project(uid, row, approvals):
    kind = classify(row)
    item = {k: row[k] for k in FIELDS}
    item.update(inheritance=kind, snapshot=reference(SOURCE, 'rows', uid),
                approvedCandidate=row.get('approvedCandidate'), approvalRef=None,
                futureMappingValue=row['effective'] if kind == 'direct' else None)
    if row['authority'] == 'producer_approved_candidate':
        last = row['chain'][-1]
        require(last['action'] == 'approve_candidate' and approvals[last['decisionId']] == uid
                and last['source'] in row['decisionRefs'], uid)
        # The eight 04 approvals use the chain and effective field, not a separate JSON key.
        require(last['value'] == row.get('approvedCandidate', last['value'])
                and (kind == 'isolated' or row['effective'] == last['value']), uid)
        item.update(approvedCandidate=last['value'], approvalRef=last['source'])
    elif row['authority'] == 'user_accepted_candidate':
        ref = 'optimization-st-gloriana-evidence-31.json#/giri'
        require(ref in row['decisionRefs'] and uid == '30:/ogin:32:giri', uid)
        item['approvalRef'] = ref
    elif kind == 'historical':
        require(not any(h['action'] == 'approve_candidate' for h in row['chain']), uid)
    if row['category'] == 'B':
        item['historyReason'] = 'superseded' if row['successor'] else row['state']
    return item


def mapping_questions(rows):
    # Reuse existing overlap hints. Only flag the generic side of a live,
    # cross-scope collision. Equality of numbers alone never triggers review.
    topics = {
        '技能與專長': ('skill', '通用專業能力不能直接代替混合歸屬的戰術運用'),
        '高光與參與': ('showcase', '展演代表性不能直接代替共同參與或個人技術強度'),
    }
    groups = {}
    for key, hint in close.prior.matrix.read(QUEUE)['hints'].items():
        topic = key.split('/')[-1]
        if not key.startswith('overlap/') or topic not in topics:
            continue
        tag, reason = topics[topic]
        generic = [i for i in hint['rowIds'] if rows[i]['tag'] == tag and
                   rows[i]['inheritance'] == 'historical' and rows[i]['comparison'] == 'same_key']
        mixed = [i for i in hint['rowIds'] if rows[i]['scope'] == 'mixed' and
                 rows[i]['comparison'] == 'scope_review']
        if generic and mixed:
            group = groups.setdefault(tag, dict(reason=reason, stage=hint['suggestedStage'],
                                                impact='只在題意同時引用兩者時確認取用鍵，禁止合算',
                                                cases=[]))
            group['cases'].append(dict(ids=generic, related=mixed, source=reference(QUEUE, 'hints', key)))
    return groups


def build():
    raw = (ROOT / SOURCE).read_bytes()
    require(hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == BLOB, 'CLOSE blob')
    doc = close.build()
    require(close.prior.render(doc).encode() == raw, 'CLOSE rebuild drift')
    approvals = {**doc['integration']['integratedIds'], **doc['close']['integratedIds']}
    rows = {k: project(k, r, approvals) for k, r in sorted(doc['rows'].items())}
    classes = {name: [k for k, r in rows.items() if r['inheritance'] == name]
               for name in ('direct', 'scoped', 'baseline', 'historical', 'isolated')}
    questions = mapping_questions(rows)
    ambiguous = {i for g in questions.values() for case in g['cases'] for i in case['ids']}
    uses = {'inherit': [], 'clarify': [], 'evidence': []}
    for uid, row in rows.items():
        # B inherits only the exclusion. E remains evidence-limited.
        use = 'evidence' if row['category'] == 'E' else 'clarify' if uid in ambiguous else 'inherit'
        uses[use].append(uid)
    pending = doc['close']['unapprovedRoutes']
    stages = {}
    for stage, dim in [('CP49C', 'v'), ('CP49D', 'p'), ('CP49E', 'a'), ('unassigned', None)]:
        counts = Counter(x['inheritance'] for x in rows.values()
                         if x['category'] == 'A' and x['dimension'] == dim)
        gaps = sorted(i for i, x in pending.items() if x['stage'] == stage)
        stages[stage] = dict(inherited=counts.total(), breakdown=counts,
                             existingGaps=gaps, gapCount=len(gaps), newCalibration=0)
    return dict(source=SOURCE, blob=BLOB, overlay=doc['overlay'], rules=doc['rules'],
                adopted=False, scoring=False, formalMappingEligible=False, dispatch=False,
                rows=rows, classes=classes, counts={k: len(v) for k, v in classes.items()},
                uses=uses, stages=stages, mappingQuestions=questions,
                authorityReview=dict(ids=classes['historical'], stage='CP49G',
                                     source=SOURCE, reviewer='理乃', reason='未有逐值採用權限',
                                     impact='僅繼承審查與原候選，整批核對有無另行授權，不逐列重評'),
                evidence=dict(routes=pending, approvedExcluded=doc['close']['approvedExcluded'],
                              restrictionsCP49F=doc['close']['evidenceReviewCP49F'],
                              source=SOURCE+'#/close', stageForApprovedExcluded='CP49F'),
                historyPolicy='B 僅繼承隔離。依 CHANGE_CONTROL.md 取得重開授權，勿派工或恢復舊值。')


if __name__ == '__main__':
    sys.stdout.write(close.prior.render(build()))
