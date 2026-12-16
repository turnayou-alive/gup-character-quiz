"""Read-only CP48C-01 audit of CP48T inputs. Python 3.10+."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_bytes())


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def pointer(obj, path):
    for key in path.split('/')[1:]:
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load():
    data = read(ROOT / 'candidate.json')
    manifest = read(ROOT / 'source-manifest.json')
    sources = {}
    for ref, disp in zip(manifest['sources'], data['dispositions'], strict=True):
        cp = ref['cp']
        raw = (ROOT.parent / ref['path']).read_bytes()
        sha = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
        require(sha == ref['blob'] and cp == disp['cp'] and cp not in sources
                and json.loads(raw) == disp['original'], f'CP{cp} source mismatch')
        sources[cp] = dict(ref, raw=disp['original'])
    with (ROOT / 'matrix.csv').open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    expected = {(str(r['id']), r['name'], t['dimension'], t['tag'],
                 '' if t['candidateValue'] is None else str(t['candidateValue']), t['state'])
                for r in data['L2'] for t in r['traits']}
    actual = {(r['id'], r['name'], r['dimension'], r['tag'], r['candidate'], r['state'])
              for r in rows}
    require(expected == actual and len(rows) == len(expected), 'matrix mismatch')
    return data, sources


def origin(detail):
    cp, path = detail['sourceCP'], detail['sourcePath']
    if cp == 13:  # adapter expanded [tag, value]
        return path.rsplit('/', 1)[0]
    if cp == 45 and path.startswith('/prior_user_calibration/'):
        return '/prior_user_calibration/' + detail['tag']
    return path


def context(doc, path):
    # Keep enclosing statements separate from direct evidence. No inheritance of scope.
    fields = ('e', 'evidence', 'why', 'note', 'source', 'sources', 'userEvidence',
              'notes', 'sourceAccess', 'userCalibration', 'visualEvidence', 'scene', 'sharedEvidence', 'attribution', 'scope',
              'mapping', 'rule', 'rules', 'user_feedback', 'mapping_policy', 'holds')
    result = {}
    while path:
        obj = pointer(doc, path)
        if isinstance(obj, dict):
            for key in fields:
                if key in obj:
                    result[path + '/' + key] = obj[key]
        path = path.rsplit('/', 1)[0]
    for key in fields:
        if key in doc and key not in ('holds', 'scope'):
            result['/' + key] = doc[key]
    return result


def suggest(cp, path, raw, doc, detail):
    if detail['state'] != 'candidate':
        return 'unresolved', '隔離紀錄，狀態為 ' + detail['state']
    scope = raw.get('scope') if isinstance(raw, dict) else None
    if scope in ('individual', 'team', 'crew', 'pair', 'individual supported by crew'):
        return {'team': 'crew', 'individual supported by crew': 'mixed'}.get(scope, scope), '原文明列 scope = ' + scope
    if cp in (25, 26) and isinstance(raw, dict) and raw.get('ids') and path.startswith('/crew'):
        return 'crew', '原件以車組欄位共同列出多位成員，未拆為個人功績。'
    if cp == 29 and path.startswith('/ogin/details/'):
        note = doc['ogin']['scope'][detail['tag']]
        return ('mixed' if 'relationship' in note else 'crew'), note
    if cp == 30 and 'preserve crew scope' in raw['rule']:
        return 'mixed', '阿銀報恩涉及桃，承擔風險為鯊魚組行動，個人指令未確認。'
    if cp == 37 and doc['evidence']['scope'] == 'crew':
        return 'crew', doc['rules'][1] + ' ' + doc['evidence']['ending_scene']
    if cp == 45 and path.startswith('/prior_user_calibration/'):
        note = doc['prior_user_calibration']['note']
        if path.endswith('/specific_captain_doting') and '愛里壽' in note:
            return 'directed', '原文指明疼愛對象為愛里壽，不能外推一般母性。'
        if path.endswith('/older_sister_appearance') and '外型' in note:
            return 'shared_individual', '三人共用校準，各自的成熟外型與 mature 為同一魅力。'
    if cp == 46 and raw.get('mapping') and 'mutual rivalry' in raw['mapping']:
        return 'pair', '兩筆互動規則相同，且 mapping_policy 明列 Ando 與 Oshida。'
    if cp == 38 and "toward Katyusha" in raw.get("source", ""):
        return "directed", raw["source"]
    if cp == 40 and path == '/details/0' and '妹妹' in doc['user_feedback']['46']:
        return 'directed', '使用者觀察指向真穗對妹妹的包容。'
    if cp == 25 and path in ('/details/1', '/details/4', '/details/5'):
        return 'individual', '原文逐人指明練習、職能或進步：' + raw['evidence']
    if (cp == 20 and path in ('/nekonya/details/initiative_rescue',
                             '/nekonya/details/physical_ability',
                             '/nekonya/details/appearance_ability_contrast')
            and '救援' in doc['nekonya']['scene']):
        return 'individual', '貓喵個人救援場景及外觀觀察，未將車組成果外推。'
    return 'unresolved', '缺少明確歸屬依據，須比對原文與場景，單一角色 ID 不足以認定個人功績。'


def previous_sources(detail, sources, index):
    chain = []
    while detail.get('supersedes'):
        detail = index[detail['supersedes']]
        cp, path = detail['sourceCP'], origin(detail)
        doc = sources[cp]['raw']
        require(len(chain) < len(index), 'cyclic supersession')
        chain.append(dict(detailId=detail['detailId'], cp=cp, pointer=path,
                          original=pointer(doc, path), context=context(doc, path)))
    return chain


def review(detail, sources, names, index):
    cp, path = detail['sourceCP'], origin(detail)
    doc = sources[cp]['raw']
    raw = pointer(doc, path)
    ids = detail['crewIds'] or [detail['characterId']]
    suggestion, reason = suggest(cp, path, raw, doc, detail)
    related = {}
    if cp == 43 and path in ('/characters/1/atomic_details/multiple_professional_roles',
                             '/characters/2/atomic_details/driving'):
        quote = sources[44]['raw']['integration_required'][2]
        if '亞紀與米科' in quote and '一人包辦' in quote and '駕駛' in quote:
            suggestion, reason = 'individual', 'CP44 分別指明亞紀的多項職責與米科的駕駛表現。'
            related['CP44/integration_required/2'] = quote
    return dict(detailId=detail['detailId'], characterIds=compact(ids),
                names=compact([names[i] for i in ids]), tag=detail['tag'],
                candidateValue=compact(detail['value']), state=detail['state'],
                scope=detail['scope'], sourceCP=cp, file=sources[cp]['path'],
                jsonPointer=path, sourcePath=detail['sourcePath'], original=compact(raw),
                evidenceAndSourcesByPointer=compact(context(doc, path)),
                relatedEvidence=compact(related), priorEvidence=compact(previous_sources(detail, sources, index)),
                suggestion=suggestion, reason=reason, reviewStatus='pending')


# Subject index for free-text items only. Empty lists denote general policy.
SUBJECTS = {
    28: [[12, 13, 14, 15], [12], [32], [32]],
    31: [[33], [34], [35], [36], [64], [], [56]],
    33: [[39], [39, 35, 37], [39], [37]],
    36: [[40, 41, 42], [41], [42], [40, 41, 42], [40]],
    38: [[43], [], [], []],
    39: [[47], [46], [63], []],
    41: [[48, 49, 50, 51], [], [51], [], []],
    42: [[49], [51], [50]],
}

# Follow-ups to free-text questions, with limited claims about their coverage.
FOLLOW = {
    (28, 2): (29, '/ogin/scope', '區分團體行動與未證實的個人指令'),
    (28, 3): (30, '/ogin', '保留車組歸屬，未證實個人下令'),
    (31, 2): (32, '/assam', '後續分析職能及映射限制'),
    (31, 3): (32, '/rosehip', '後續個人場景與修訂'),
    (31, 6): (44, '/characters/0', '愛里壽已納入後續角色盤點'),
    (36, 0): (37, '/withdrawn', '撤回義氣推論'),
    (36, 3): (37, '/rules', '日常互動與賽後友情分離'),
    (39, 1): (40, '/rules', '對妹妹溫柔的限制，未直接裁定犧牲'),
    (39, 2): (40, '/rules/2', '感恩與義氣分開，義氣仍未定'),
    (41, 0): (42, '/retained/0', '福田個人成長保留，未外推全隊'),
    (41, 2): (42, '/details/5', '外觀有修訂，個人弧線仍待審'),
}


def hold_groups(data, sources, names):
    changes = [(r['id'], t['tag'], h['cp'], h['path'])
               for r in data['L2'] for t in r['traits'] for h in t['history']]
    changes += [(d['characterId'], d['tag'], d['sourceCP'], origin(d)) for d in data['L3']]
    groups = []
    for h in data['holds']:
        cp, path, rec = h['cp'], h['path'], h['record']
        require(pointer(sources[cp]['raw'], path) == rec, 'hold source mismatch')
        group_id = f'CP{cp}{path}'
        items = []
        if isinstance(rec, list):
            entries = enumerate(rec)
        elif path == '/retained':
            entries = sorted(rec.items())
        else:
            entries = [('', rec)]
        for k, obj in entries:
            ptr = path if k == '' else f'{path}/{k}'
            if isinstance(obj, str):
                ids = SUBJECTS[cp][k]
            elif isinstance(k, str) and k:
                ids = [int(k)]
            else:
                ids = obj.get('ids') or obj.get('bermuda_ids') or [obj['id']]
            links = []
            if isinstance(obj, str) and (cp, k) in FOLLOW:
                later, location, note = FOLLOW[cp, k]
                links.append(dict(cp=later, pointer=location, basis=note,
                                  quote=pointer(sources[later]['raw'], location)))
            if cp == 25 and path == '/holds':
                links.append(dict(cp=26, pointer='/limitations/2', basis='後續明示其餘候選仍待審',
                                  quote=sources[26]['raw']['limitations'][2]))
            if path == '/rows' or (isinstance(obj, dict) and 'tag' in obj):
                for i, tag, later, loc in changes:
                    if i in ids and later > cp and (path == '/rows' or tag == obj['tag']):
                        links.append(dict(cp=later, pointer=loc, tag=tag,
                                          basis='同角色後續修訂' if path == '/rows' else '同角色同標籤修訂'))
            question = {
                '/rows': '盤點中的場景與個人歸屬是否仍有未核實項？逐項比對後續修訂。',
                '/retained': '保留值的範圍與原文限制是否仍成立？',
                '/pending_evidence': '衍生動畫是否在範圍內，團體活動可否歸給個人？',
                '/prior_user_calibration': '外型別名、特定對象、未定與假設是否已分開？',
            }.get(path, '原文限制是否已有直接場景或明確裁定？')
            if path == '/holds':
                issue = obj if isinstance(obj, str) else obj.get('issue', obj.get('note'))
                question = f'「{issue}」是否已有場景證據或後續裁定？'
            items.append(dict(id=f'item/CP{cp}{ptr}', pointer=ptr, quote=obj,
                              characters=[dict(id=i, name=names[i]) for i in ids],
                              question=question, status='pending', laterReferences=links,
                              coverage='related_only' if links else 'not_established'))
        groups.append(dict(id=group_id, cp=cp, file=sources[cp]['path'], pointer=path,
                           status='pending', original=rec, items=items,
                           relatedCPs=sorted({l['cp'] for item in items for l in item['laterReferences']})))
    return groups


def overlaps(current, traits):
    # Curated semantic checks, not a proposed scoring or synonym table.
    rules = [
        ([13], ['history', 'military_history', 'military_history_knowledge',
                'wwii_german', 'wwii_german_history'], '歷史興趣、領域與知識可能重疊'),
        ([32], ['giri', 'repaying_debt_to_momo', 'voluntary_risk_for_allies'],
         'CP30 報恩及團體風險是行為證據，不另加分'),
        ([35], ['data_driven', 'data_collection_analysis', 'evidence_based_judgment'],
         '資料分析、方法與判斷可能共用證據'),
        ([44, 45], ['maternal_personality', 'maternal_care_toward_katyusha'],
         'CP38 特定對象與一般母性不可疊加推論'),
        ([51], ['classical_beauty', 'modern_period_beauty'], 'CP42 舊描述已取代'),
        ([57, 58, 59], ['mature', 'older_sister_appearance'], 'CP45 明示同一外型魅力'),
        ([60], ['physical_ability', 'body_control_balance', 'graceful_movement'],
         'CP46 相近身體表現，需核對是否來自同場景'),
        ([61, 62], ['chemistry', 'bickering_chemistry'], 'CP46 已撤回通用項，僅保留特定互動'),
    ]
    for i, tag in sorted({(d['characterId'], d['tag']) for d in current
                          if (d['characterId'], d['tag']) in traits}):
        rules.append(([i], [tag], 'L2 與 L3 同名'))
    for ids, tags, note in rules:
        for i in ids:
            refs = [d['detailId'] for d in current if d['characterId'] == i and d['tag'] in tags]
            keys = [traits[i, t] for t in tags if (i, t) in traits]
            if len(refs) + len(keys) >= 2:
                yield dict(id=f"overlap/{i}/{'-'.join(tags)}", characterId=i, L2=keys,
                           detailRefs=refs, reason=note, status='pending')


def integrity(data, sources, names, reviews):
    details = {d['detailId']: d for d in data['L3']}
    current = [d for d in details.values() if not d.get('supersededBy')]
    isolated = {d['detailId']: d['state'] for d in current if d['state'] != 'candidate'}
    db = data['L1']['db']
    traits, unknown, withheld = {}, [], []
    for row in data['L2']:
        i = row['id']
        for t in row['traits']:
            tag = t['tag']
            key = f"{i}/{t['dimension']}/{tag}"
            traits[i, tag] = key
            if tag not in db['traits']:
                unknown.append(dict(id=key, name=names[i], state=t['state'],
                                    sources=[(h['cp'], h['path']) for h in t['history']]))
            if t['state'] == 'withdrawn' or t['candidateValue'] is None:
                withheld.append(dict(id=key, state=t['state'], value=t['candidateValue']))

    issues, pending_refs, l4, l5 = [], [], [], []
    for entry in withheld:
        if entry['value'] is not None:
            issues.append([entry['id'], 'withdrawn L2 with value'])
    for key, d in details.items():
        if d['value'] is None and d['state'] == 'candidate':
            issues.append([key, 'candidate without value'])
        if d['scoring'] is not False:
            issues.append([key, 'scoring'])
        for field, reverse in [('supersedes', 'supersededBy'), ('supersededBy', 'supersedes')]:
            if field in d and details.get(d[field], {}).get(reverse) != key:
                issues.append([key, field])
        if d['state'] in ('unknown', 'withdrawn', 'superseded') and d['value'] is not None:
            issues.append([key, 'unexpected value'])
    for r in data['L4']:
        key = f"L4/{r['cp']}{r['path']}"
        l4.append(key)
        if r['status'] != 'pending_mapping' or r['record'] != pointer(sources[r['cp']]['raw'], r['path']):
            issues.append([key, 'status/source'])
    for r in data['L5']:
        key = 'L5/' + '|'.join(r['detailRefs'])
        l5.append(key)
        if not r['detailRefs'] or r['status'] != 'pending_mapping' or r['intentId'] is not None:
            issues.append([key, 'unexpected mapping'])
        for ref in r['detailRefs']:
            d = details.get(ref)
            if not d or d.get('supersededBy') or any(
                    d[k] != r[k] for k in ('characterId', 'crewIds', 'sourceCP')):
                issues.append([key, 'invalid detail reference'])
            if ref in isolated:
                pending_refs.append(ref)
    unmapped = {}
    for r in data['dispositions']:
        cp = r['cp']
        keys = sorted(set(sources[cp]['raw']) - set(r['handledTopLevel']))
        require(keys == r['unmappedTopLevel'], f'CP{cp} disposition drift')
        unmapped[cp] = dict(file=sources[cp]['path'], topLevel=keys)
    correction = sources[25]['raw']['corrections'][0]
    acceptance = sources[31]['raw']['giri']
    ogin = next(d for d in current if d['characterId'] == 32 and d['tag'] == 'giri')
    roster = []
    for i, name in names.items():
        refs = [d['detailId'] for d in current if d['characterId'] == i or i in (d['crewIds'] or [])]
        roster.append(dict(id=i, name=name, detailRefs=refs))
    return dict(
        roster=roster, noCurrentDetail=[r['id'] for r in roster if not r['detailRefs']],
        scopeMissing=[r['detailId'] for r in reviews if r['scope'] == 'unspecified'],
        unresolved=[r['detailId'] for r in reviews if r['suggestion'] == 'unresolved'],
        suggestions=Counter(r['suggestion'] for r in reviews),
        potentialOverlap=list(overlaps(current, traits)), unregisteredL2=unknown,
        isolation=dict(L2=withheld, L3=isolated, pendingL5ReferencesToIsolated=pending_refs,
                       warning='待映射引用不具計分效力，啟用前須排除未知、假設與撤回項。'),
        crossLayer=dict(L4=l4, L5=l5, issues=issues,
                        limitation='L4 為來源片段，尚無正式 intentId。L5 僅查核 L3 引用及未啟用狀態。'),
        unmapped=unmapped,
        specialChecks={
            'CP25': dict(pointer='/corrections/0', original=correction,
                         baselineEvidence=next(c['evidence'] for c in db['characters'] if c['id'] == 11),
                         preservedInOriginal='corrections' in unmapped[25]['topLevel'],
                         roleInL2=next(r for r in data['L2'] if r['id'] == 11).get('role'),
                         finding='原文保留砲手修正，L2 無職責欄位，L1 仍沿用原裝填手描述。'),
            'CP31': dict(pointer='/giri', original=acceptance,
                         preservedInOriginal='giri' in unmapped[31]['topLevel'],
                         matchesCP30=acceptance['previousBlob'] == sources[30]['blob'],
                         detailRef=ogin['detailId'], state=ogin['state'],
                         acceptanceInL3=ogin.get('acceptance'),
                         finding='原文保留接受決定，CP30 義氣細項仍為候選，未附 CP31 接受狀態。')
        })


def run(out):
    data, sources = load()
    names = {r['id']: r['name'] for r in data['L2']}
    index = {d['detailId']: d for d in data['L3']}
    rows = [review(d, sources, names, index) for d in data['L3'] if not d.get('supersededBy')]
    groups = hold_groups(data, sources, names)
    report = integrity(data, sources, names, rows)
    require(len(names) == 65 and len(sources) == 33 and len(groups) == 18
            and len(rows) == len({r['detailId'] for r in rows}) == 243, 'unexpected CP48T inputs')
    out.mkdir(parents=True, exist_ok=True)
    with (out / 'scope-review.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    for name, obj in [('hold-review', groups), ('integrity-audit', report)]:
        (out / (name + '.json')).write_bytes(
            (json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + '\n').encode())
    print(dict(report['suggestions']), 'issues:', report['crossLayer']['issues'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT)
    run(parser.parse_args().out)
