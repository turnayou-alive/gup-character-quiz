"""CP49G: read-only reference permissions over the frozen CP49F snapshot."""
import hashlib
import json
import sys
from collections import Counter

if __package__:
    from . import close_f as f
else:
    import close_f as f

from audit import require

INDEX = 'cp49/CP49F-index.json'
TASK = 'cp49/CP49G-CLOSE.md'
BATCH = 'CP49G-BATCH-01'
BLOBS = {INDEX: '222bbe617ada7aeec99c89351e61c557e8e9a4b5',
         TASK: '306993bcb4ad55ee57572edf88465629192d5320'}
FLAGS = ('adopted', 'scoring', 'formalMappingEligible', 'dispatch')
AXES = ('absoluteAbility', 'relativeAbility', 'appealRepresentativeness')
COUNTS = dict(baseline=1102, historical=469, direct=8, scoped=4, isolated=64)


def pinned(path):
    raw = (f.de.ROOT / path).read_bytes()
    require(hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == BLOBS[path], path)
    return raw


def ref(section, uid):
    return f.de.scores.reference(INDEX, section, uid)


def validate(base):
    rows = base['rows']
    require(len(rows) == 1647 and {r['characterId'] for r in rows.values()} == {None, *range(65)},
            'population')
    require(all(base[k] is False for k in FLAGS), 'product freeze')
    require(Counter(r['inheritance'] for r in rows.values()) == COUNTS, 'classes')
    ids = base['authorityReview']['ids']
    history = {k for k, r in rows.items() if r['inheritance'] == 'historical'}
    require(len(ids) == 469 and set(ids) == history, 'batch membership')
    require(Counter(rows[k]['comparison'] for k in history) ==
            dict(same_key=386, scope_review=83), 'batch scope')
    for uid, row in rows.items():
        require(all(row[key] is None for key in AXES), uid)
        isolated = row['inheritance'] == 'isolated'
        require(isolated == (row['effective'] is None) == (row['comparison'] == 'excluded'), uid)
        if uid in history:
            require(row['authority'] == 'historical_record' and row['approvalRef'] is None
                    and row['futureMappingValue'] is None, uid)
    # Includes evidence, prior decisions, restrictions and every original value.
    require(f.render(base).encode() == pinned(INDEX), 'F snapshot drift')


def permission(base, uid, row):
    kind = row['inheritance']
    source = ref('rows', uid)
    item = {k: row[k] for k in ('authority', 'approvalRef', 'inheritance', 'comparison',
                                'scope', 'targets', 'members', 'limitation', 'rules',
                                'futureMappingValue')}
    item.update(rowRef=source, batchId=BATCH if kind == 'historical' else None,
                decisionRef=row['approvalRef'], scoring=False, adopted=False,
                formalMappingEligible=False, dispatch=False)
    if kind != 'isolated':
        field = 'futureMappingValue' if kind == 'direct' else 'effective'
        return dict(item, disposition=kind, referenceEligible=True, use=row['comparison'],
                    value=row[field], valueSource=source + '/' + field)

    # Only the two D/E appeal decisions authorize a value from outside rows.
    item.update(disposition='isolated', referenceEligible=False, use='none',
                value=None, valueSource=None)
    if uid in base['decisions']:
        decision = base['decisions'][uid]
        link = ref('decisions', uid)
        item.update(disposition=decision['action'], decisionRef=link,
                    references=decision['references'], separateContext=decision['separateContext'])
        if decision['action'] == 'candidate':
            item.update(referenceEligible=True, use='appeal_only',
                        value=decision['approvedCandidate'], valueSource=link + '/approvedCandidate')
    elif uid in base['CP49F']['decisions']:
        decision = base['CP49F']['decisions'][uid]
        item.update(decisionRef=ref('CP49F/decisions', uid), decisionId=decision['decisionId'],
                    disposition='approved_isolated' if decision['action'] == 'candidate'
                    else decision['action'])
        if 'directedReference' in decision:
            item['directedReference'] = decision['directedReference']
    elif uid in base['CP49F']['approvedIsolation']:
        item['disposition'] = 'approved_isolated'
    return item


def handoff(base, lines):
    cases = {}
    for n, line in enumerate(lines, 1):
        if not line.startswith('| G'):
            continue
        key, general, detail, boundary = (s.strip() for s in line.strip('|').split('|'))
        group, index = {'G01': ('showcase', 0), 'G02': ('showcase', 1), 'G03': ('skill', 0)}[key]
        case = base['mappingQuestions'][group]['cases'][index]
        require(key not in cases and case['ids'] == [general] and case['related'] == [detail], key)
        pair = [base['rows'][uid] for uid in (general, detail)]
        values = [r['effective'] for r in pair]
        scopes = [r['scope'] for r in pair]
        require(scopes == [None, 'mixed'] and boundary.startswith('%.2f/%.2f；' % tuple(values)), key)
        cases[key] = dict(general=general, detail=detail, values=values, scopes=scopes,
                          boundary=boundary, source=case['source'], task=f'{TASK}#L{n}',
                          caseRef=ref('mappingQuestions', group) + f'/cases/{index}',
                          stage='CP50', selected=None, combine=False)
    require(len(cases) == 3, 'missing handoff')
    return cases


def build():
    lines = pinned(TASK).decode().splitlines()
    base = f.build()
    validate(base)
    quote, = [(n, s[2:]) for n, s in enumerate(lines, 1) if s.startswith('> ')]
    permissions = {uid: permission(base, uid, row) for uid, row in base['rows'].items()}
    view = dict(blobs=BLOBS, permissions=permissions, handoff=handoff(base, lines),
                batch=dict(id=BATCH, source=f'{TASK}#L{quote[0]}', approval=quote[1],
                           pending=0, same_key=386, scope_review=83),
                policy=dict(same_key='依原鍵及原限制引用', scope_review='限原歸屬及題意，不展開個人值',
                            appeal_only='只引用 D/E 魅力候選，不啟用原列',
                            reference='只查目標 ID 各自權限，獨立脈絡不合算',
                            handoff='僅 CP50 同題同時引用兩鍵時依題意擇一，禁止合算',
                            priority='原證據及使用限制優先，候選引用不授權正式映射或計分'),
                **{k: False for k in FLAGS})
    return dict(base, CP49G=view)


def render(doc):
    # Keep each permission on its own line for review.
    view = doc['CP49G']
    def encode(value):
        return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

    entries = ',\n'.join(encode(k) + ':' + encode(v) for k, v in sorted(view['permissions'].items()))
    metadata = encode({k: v for k, v in view.items() if k != 'permissions'})
    original = f.render({k: v for k, v in doc.items() if k != 'CP49G'})
    return original[:-3] + ',\n"CP49G":' + metadata[:-1] + ',"permissions":{\n' + entries + '\n}}}\n'


if __name__ == '__main__':
    sys.stdout.write(render(build()))
