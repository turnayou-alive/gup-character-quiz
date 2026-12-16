"""Read-only LEDGER-03 snapshot. Run with full Git history, redirect stdout."""
import json
import subprocess
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

import effective
from audit import origin, pointer, require
from final_review import load

ROOT = effective.ROOT
REVISIONS = [
    ('55a93dd49fcc4fbf478f2e9d86ec302280ce427c', 0),
    ('7112b697f556c5e7354a69d803cf1f5cc641d39c', 16),
    ('ed1e7a97e9ea795771364763c359786e2996b03c', 53),
    ('3af37797474aedd6cd981858fee2d9918be8e26e', 142),
    ('ef3cde8e9e9ffc7b9e93de376e693be24a5386b3', 149),
    ('bc0b99700d4f5448a9710fc0713767a0477c0498', 158),
]


def replay():
    previous = None
    with TemporaryDirectory() as tmp:
        for sha, count in REVISIONS:
            path = Path(tmp) / sha
            path.write_bytes(subprocess.check_output(
                ['git', 'show', sha + ':cp49/decisions.json'], cwd=ROOT))
            effective.load(path, previous=previous)
            require(len(effective.read_overlay(path)) == count, sha)
            previous = path
        require(previous.read_bytes() == effective.OVERLAY.read_bytes(), 'R05 drift')
    return effective.load()


def check_events(ledger, rows, view, docs):
    parents = ledger['issues']
    children = ledger['children']
    retired = {}
    for uid, row in rows.items():
        if uid in parents:
            p = parents[uid]
            event, = row['history']
            index = view['index']['holdIndex'][uid]
            base = p['basisPointer'].removeprefix('/index')
            ref = dict(file='cp48/review-04.json', pointer=base + '/disposition')
            require(index['itemId'] == uid and index['source'] == p['source']
                    and event['source'] == ref and event['basis'][0] == {k: p['source'][k] for k in ('file', 'pointer')}
                    and event['basis'][1] == dict(ref, pointer=base + '/unfinished'), uid)
            routes = set(p['routes']) - {'permanent'}
            expected = 'CALIBRATION' if 'CP49' in routes else 'DEFERRED' if routes else 'RESOLVED'
            require(row['effectiveStatus'] == expected
                    and set(index['stages']) == set(p['routes'])
                    and routes == {x['route'] for x in row['remaining']}
                    and bool(index['unfinished']) == bool(routes)
                    and row['permanentRestriction'] == (
                        index['disposition'] if 'permanent' in p['routes'] else None), uid)
            if not p['childIds']:
                require(all(any(work in part['work'] for part in row['remaining'])
                            for work in index['unfinished']), uid)
            if len(event['basis']) > 2:
                require(event['basis'][2] == dict(ref, pointer=base + '/stages'), uid)
            src = p['source']
            raw = pointer(docs[src['cp']], src['pointer'])
            if isinstance(raw, dict):
                if 'id' in raw:
                    require(p['characterIds'] == [raw['id']], uid)
                for key in ('ids', 'bermuda_ids'):
                    if key in raw:
                        require(p['characterIds'] == raw[key], uid)
            for r in p['laterReferences']:
                cp, path = r['cp'], r['pointer']
                pointer(docs[cp], path)
                if r['scope'] in ('character_revision', 'erwin_alias', 'group_calibration_only',
                                  'same_character_tag', 'appearance_only'):
                    cid, = p['characterIds']
                    require(reference_owner(docs[cp], cp, path, cid), (uid, path))
        elif row['history']:
            event, = row['history']
            successor, = row['relatedIds']
            old, new = children[uid], children[successor]
            source = parents[old['itemId']]['source']
            change = pointer(docs[15], new['pointer'])
            require(row['effectiveStatus'] == 'SUPERSEDED'
                    and (old['field'], new['field']) == ('traits', 'changes')
                    and old['itemId'] == new['itemId'] and new['relatedPrior'] == uid
                    and new['cp'] == old['cp'] == 15
                    and event['source'] == dict(file=source['file'], pointer=new['pointer'])
                    and event['basis'] == [dict(event['source'], pointer=old['pointer']), event['source']]
                    and pointer(docs[15], old['pointer'])['value'] == change['old'] != change['value']
                    and not rows[successor]['history'], uid)
            retired[uid] = successor
        else:
            require(row['effectiveStatus'] is None and row['remaining'] is None, uid)
    require((len(parents), len(children), len(retired)) == (142, 1588, 16), 'coverage')
    return retired


def inheritance(ledger, view, names):
    checks = {}
    for constraint in ledger['inheritance']:
        key, path = constraint['id'], constraint['source']
        if path.startswith('/'):
            decision = pointer(view, path)
            ids = decision.get('characterIds', [decision.get('characterId')])
        else:
            file, heading = path.split('#')
            section = (ROOT / file).read_text().split('## ' + heading + '\n')[1].split('\n## ')[0]
            token, phrase = {
                'constraint/5': ('安丘比', '未核實安丘比偵察歸屬不採用'),
                'constraint/6': ('柚子', '撤回柚子意外駕駛天賦'),
                'constraint/7': ('桃', '桃 responsibility_under_anxiety'),
                'constraint/8': ('阿銀', '阿銀義理不重複計分'),
            }[key]
            require(phrase in section, key)
            ids = [i for i, name in names.items() if name.split('（')[0].endswith(token)]
        require(ids == constraint['characterIds'] and not constraint['valuesAdopted'], key)
        checks[key] = dict(constraint, names=[names[i] for i in ids])
    require(len(checks) == 9, 'inheritance')
    return checks


def feature(x):
    layer = 'L3' if x['field'] == 'details' else 'L2'
    return x['characterId'], layer, x['dimension'], x['tag']


def project(x, raw, matrix, details, reviews, docs):
    cid, layer, dim, tag = feature(x)
    if layer == 'L2':
        trait = matrix[cid, dim, tag]
        chain = []
        current = trait['baselineValue']
        for h in trait['history']:
            cp, path = h['cp'], h['path']
            source = pointer(docs[cp], path)
            value = source.get('value') if isinstance(source, dict) else source
            require(h['old'] == current and value == h['value'], (cid, tag, path))
            current = value
            step = dict(cp=cp, pointer=path, original=source, previousCandidate=h['old'],
                        value=value)
            if cp == 24:
                step['context'] = pointer(docs[24], path.split('/overrides/')[0])['evidence']
            if isinstance(source, dict) and 'old' in source and source['old'] != h['old']:
                require(source['old'] == trait['baselineValue'], path)
                step['oldBasis'] = '原文件 old 對應基準，非前一候選'
            chain.append(step)
        require(current == trait['candidateValue'], (cid, tag))
        if x['field'] == 'changes':
            require(any(h['cp'] == 15 and h['original'] == raw for h in chain), x['pointer'])
        else:
            require(trait['baselineValue'] == (raw['value'] if isinstance(raw, dict) else raw),
                    x['pointer'])
        return dict(baseline=trait['baselineValue'], chain=chain, candidate=current,
                    state=trait['state'], scope='team' if x['sourceStatus'] == 'retain-team-scope'
                    else '角色矩陣鍵，非個人證明')

    detail, = [z for z in details.values() if (z['sourceCP'], z['characterId'], z['tag'])
               == (x['cp'], cid, tag)]
    require(raw.items() <= detail['record'].items(), x['pointer'])
    chain = []
    while True:
        cp, path = detail['sourceCP'], origin(detail)
        require((detail['characterId'], detail['tag']) == (cid, tag), path)
        chain.append(dict(cp=cp, pointer=path, detailId=detail['detailId'],
                          original=pointer(docs[cp], path), value=detail['value'], state=detail['state']))
        if 'supersededBy' not in detail:
            break
        detail = details[detail['supersededBy']]
        require(detail['supersedes'] == chain[-1]['detailId'], path)
    review = reviews[detail['detailId']]
    require(not review['formalMappingEligible'], path)
    return dict(chain=chain, scope=review['attributionScope'], review=review,
                candidate=detail['value'], state=detail['state'])


def reference_owner(doc, cp, path, cid):
    # Inspect the nearest identified owner, including scalar and keyed overrides.
    value = doc
    owner = None
    for part in path.strip('/').split('/'):
        value = value[int(part)] if isinstance(value, list) else value[part]
        if isinstance(value, dict) and 'id' in value:
            owner = value['id']
    if cp in (14, 17) and path.startswith('/erwin/'):
        owner = 13
    if cp in (33, 36) and path.startswith('/retained/'):
        owner = int(path.split('/')[2])
    if path.startswith('/prior_user_calibration/'):
        return cid in doc['prior_user_calibration']['bermuda_ids']
    return owner == cid


def verify_owner(doc, cp, path, cid, dim, tag):
    require(reference_owner(doc, cp, path, cid), (cp, path, cid))
    value = pointer(doc, path)
    if isinstance(value, dict):
        require(value.get('d', dim) == dim and value.get('tag', value.get('t')) == tag, path)
    else:
        require(path.endswith('/' + tag) or path.endswith('/' + dim + '_' + tag), path)


def context_links(cid, tag, docs):
    """Hand-selected documentary links, never numeric edges or automatic closure."""
    links = []
    for ids, tags, cp, path in [
        ((10,), 'composed calm short_temper', 25, '/holds/0'),
        ((11,), 'lively calm', 25, '/holds/1'),
        ((12,), 'bookish', 28, '/holds/1'),
        ((13,), '*', 17, '/erwin/note'),
        ((23, 24), 'belong', 25, '/holds/2'),
        ((8, 9, 10, 11), 'showcase', 25, '/holds/4'),
        ((32,), 'sacrifice showcase', 28, '/holds/2'),
        ((32,), 'sacrifice showcase', 30, '/ogin'),
        ((32,), 'sacrifice showcase', 31, '/giri'),
        ((33,), 'elegant odd reveal lead leader sacrifice', 31, '/holds/0'),
        ((34,), 'recognition command', 31, '/holds/1'),
        ((35,), 'recognition skill showcase', 32, '/assam/rules'),
        ((36,), 'showcase skill growth', 32, '/rosehip/rules'),
        ((40, 41, 42), 'chemistry enthusiasm energy', 37, '/rules'),
        ((40,), 'humor', 36, '/holds/4'),
        ((42,), 'comic', 36, '/holds/2'),
        ((25, 44, 45), 'caretaking', 38, '/maternalMapping'),
        ((47,), 'tradition own path growth change', 39, '/holds/0'),
        ((49,), 'tradition', 41, '/holds/1'),
        ((46,), 'sacrifice', 39, '/holds/1'),
        ((46,), 'reveal tradition', 40, '/user_feedback/46'),
        ((63,), 'respect', 40, '/user_feedback/63'),
        ((49,), 'growth showcase', 42, '/retained/0'),
        ((51,), 'elegant', 43, '/integration_required/0'),
        ((50,), 'direct impatience', 42, '/retained/2'),
        ((60,), 'reveal', 46, '/mapping_policy/reveal'),
    ]:
        if cid in ids and (tags == '*' or tag in tags.split()):
            links.append(dict(cp=cp, pointer=path, original=pointer(docs[cp], path)))
    return links


def classify(x, data, retired, related):
    # Direction and numeric adoption are independent. Preserve conflicts even
    # where a producer direction already governs use of the evidence.
    cid, layer, dim, tag = feature(x)
    steps = data['chain']
    cps = {h['cp'] for h in steps}
    limits = []
    if cid == 10 and tag in ('composed', 'calm', 'short_temper'):
        limits.append('constraint/1 溫和優先，短氣隔離，勿沿用單一舊描述推論強度或成長')
    if cid == 3 and tag == 'skill':
        limits.append('CP22 /changes/7 明示覆蓋 CP15，後續 CP24 優先查閱，原子項未裁定')
    if cid == 13 and 17 in cps:
        limits.append('CP17 /erwin/note 原則接受，不逐值核准；戰術發明權未知')
    if 24 in cps:
        limits.append('CP24 /constraints/2 製作人解讀，數值僅候選')
    if cid == 33 and tag in ('elegant', 'odd', 'reveal'):
        limits.append('CP31 /holds/0 繼承既有校準，領導及犧牲另審')
    if cid == 60 and tag == 'reveal':
        limits.append('CP46 /mapping_policy/reveal 暫留，未採用')
    if 40 in cps:
        limits.append(f'CP40 /user_feedback/{cid} 意見與候選分開')
    if 45 in cps and tag == 'mature':
        limits.append('constraint/4 成熟與大姊姊外型不重複計分')
    if 32 in cps and cid == 36:
        limits.append('CP32 /rosehip/rules 不歸個人駕駛')
    if cid == 40 and tag == 'showcase':
        limits.append('constraint/5 不採未核實偵察')
    if x['sourceStatus'] == 'retain-team-scope':
        limits.append('保留團隊層級')
    if data['state'] == 'withdrawn':
        limits.append('撤回保留空值，不恢復')
    if retired:
        status = '既裁定舊值取代'
    elif cid == 10 and tag in ('short_temper', 'calm', 'composed'):
        status = '描述衝突或受其影響'
    elif data['state'] == 'withdrawn':
        status = '撤回'
    elif data['state'] == 'unknown':
        status = '未知'
    elif (24 in cps or 40 in cps or (45 in cps and tag == 'mature')
          or (cid == 33 and tag in ('elegant', 'odd', 'reveal'))
          or (cid == 60 and tag == 'reveal')):
        status = '製作人方向'
    elif (layer == 'L2' and steps) or len(steps) > 1:
        status = '候選修訂'
    elif related:
        status = '僅相關'
    elif layer == 'L3':
        status = '原始細項候選'
    else:
        status = '未見直接修訂'
    return status, limits


def report():
    ledger, rows = replay()
    view = load()
    d = view['candidate']
    docs = {x['cp']: x['original'] for x in d['dispositions']}
    files = {x['cp']: x['path'] for x in view['manifest']['sources']}
    names = {x['id']: x['name'] for x in d['L1']['db']['characters']}
    retired = check_events(ledger, rows, view, docs)
    constraints = inheritance(ledger, view, names)
    matrix = {(t['characterId'], t['dimension'], t['tag']): t
              for r in d['L2'] for t in r['traits']}
    details = {z['detailId']: z for z in d['L3']}
    reviews = {z['detailId']: z for z in view['review']['records']}
    children = ledger['children']
    priorities = dict(sameTag={u for u, x in children.items() if x['sameTagReferenceOrdinals']},
                      relatedPrior={u for u, x in children.items() if x['relatedPrior']},
                      gaps=set(ledger['review']['evidenceGaps']), risk=set(ledger['review']['riskFlags']))
    require([len(g) for g in priorities.values()] == [241, 235, 66, 175], 'priority drift')
    union = set.union(*priorities.values())
    require(union <= children.keys(), 'missing priority id')
    groups = defaultdict(list)
    for uid, x in children.items():
        groups[feature(x)].append(uid)

    result = {}
    for uid, x in children.items():
        cid, layer, dim, tag = key = feature(x)
        parent = ledger['issues'][x['itemId']]
        cp = x['cp']
        raw = pointer(docs[cp], x['pointer'])
        require(parent['characterIds'] == [cid] and parent['source']['file'] == files[cp]
                and pointer(docs[cp], parent['source']['pointer'])['id'] == cid
                and uid == f"CP{cp}{x['pointer']}" and uid in parent['childIds'], uid)
        if isinstance(raw, dict):
            require(raw.get('id', cid) == cid and raw.get('t', raw.get('tag')) == tag
                    and raw.get('d', dim) == dim, uid)
        else:
            require(x['pointer'].endswith(f'/{dim}/{tag}'), uid)
        if x['relatedPrior']:
            require(feature(children[x['relatedPrior']]) == key, uid)
        data = project(x, raw, matrix, details, reviews, docs)
        paths = set()
        for step in data['chain']:
            number, path = step['cp'], step['pointer']
            if layer == 'L2':
                verify_owner(docs[number], number, path, cid, dim, tag)
            paths.add((number, path))
        references = []
        for i in x['sameTagReferenceOrdinals']:
            ref = parent['laterReferences'][i]
            require(ref['tag'] == tag and (ref['cp'], ref['pointer']) in paths, uid)
            references.append(dict(ref, ordinal=i))
        flags = [k for k, members in priorities.items() if uid in members]
        context = context_links(cid, tag, docs)
        status, limits = classify(x, data, uid in retired, bool(context) or len(groups[key]) > 1)
        work = []
        if uid in retired:
            work.append('舊值免另派，限制與風險隨 ' + retired[uid] + ' 保留')
        elif data['state'] in ('unknown', 'withdrawn'):
            work.append('保留隔離，不補值')
        else:
            work.append('併同鍵查閱，待 CP49 複核，未採用')
        if 'gaps' in flags:
            work.append('補個人或指定場景證據')
        if 'risk' in flags:
            work.append('核對語意與歸屬')
        result[uid] = dict(itemId=x['itemId'], characterId=cid, name=names[cid], layer=layer,
                           dimension=dim, tag=tag, cp=cp, pointer=x['pointer'], original=raw,
                           contextOnly=context, prior=x['relatedPrior'], sameTag=references, priority=flags,
                           effectiveStatus=rows[uid]['effectiveStatus'], limits=limits,
                           characterContextOnly=[k for k, r in constraints.items() if cid in r['characterIds']],
                           suggestedReview=status, remaining=work, **data)

    summary = dict(children=len(result), classes=Counter(r['suggestedReview'] for r in result.values()),
                   priorities={k: len(v) for k, v in priorities.items()}, union=len(union),
                   intersections={a+'+'+b: len(priorities[a] & priorities[b])
                                  for a, b in combinations(priorities, 2)},
                   multiplicity=Counter(len(r['priority']) for r in result.values()),
                   groups=len(groups), groupSizes=Counter(map(len, groups.values())),
                   sameTagLinks=sum(len(r['sameTag']) for r in result.values()),
                   retired=len(retired), undecided=len(result)-len(retired),
                   events=Counter(row['effectiveStatus'] for row in rows.values() if row['history']))
    require(len(result) == sum(map(len, groups.values())) == 1588, 'group coverage')
    require({u for u, r in result.items() if r['effectiveStatus']} == retired.keys(),
            'parent masking')
    return dict(summary=summary, revisions=REVISIONS, sources=files, inheritance=constraints,
                supersededOnly=retired,
                producerQuestions={'item/CP44/pending_evidence/0':
                                   '衍生動畫是否納入？維持研究路由，未核前不賦值。'},
                routingCautions={'item/CP28/holds/3': 'CP28 /scope ID32 僅作車組脈絡，其他成員不在名冊',
                                 **{u: '多路由共用原文，分工僅處理所屬部分'
                                    for u in ledger['issues'] if len(rows[u]['remaining']) > 1}},
                byFeature={'/'.join(map(str, k)): sorted(ids) for k, ids in groups.items()},
                children=result)


if __name__ == '__main__':
    print(json.dumps(report(), ensure_ascii=False, sort_keys=True, indent=2))
