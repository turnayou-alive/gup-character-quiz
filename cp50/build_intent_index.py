"""Read-only CP50-01 lookup. Coordinates are provenance, never intent equivalence."""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cp49 import close_g
import final_review
from audit import require

TASK = 'cp50/CP50-01-INDEX.md'
RC = 'gup-v0140-rc04.html'
BANK = 'optimization-golden-bank-recovery-01.json'
DISP = 'optimization-golden-disposition-06.json'
HOLD = 'optimization-golden-hold-integration-07.json'
INV = 'optimization-golden-bank-intent-inventory-01.json'
LEGACY = 'optimization-golden-bank-source-recovery-01.json'
GUARD = 'optimization-session-semantic-guard-21.json'
G = 'cp49/CP49G-index.json'
PINS = {
    'cp50/CP50-01-INDEX.md': '6deb8997036ccf65781027ac3195106a2cc58f59',
    'gup-v0140-rc04.html': 'bb49837789620368abc8b684e3abbc1b06990bcd',
    'optimization-golden-bank-recovery-01.json': 'e18520e82299d33cbc656e4c8877eae492d9d850',
    'optimization-golden-disposition-06.json': '01e0400518a483e16a5b9bc7053b6850432bcde2',
    'optimization-golden-hold-integration-07.json': '473aa9daf3a986550f86bad8de3d831f535f6772',
    'optimization-golden-bank-intent-inventory-01.json': '4f442170e3704f3022520bb19aa8c05ed194ac7e',
    'optimization-golden-bank-source-recovery-01.json': '0fb30208364c35f01df393b77d0aef9aa427d47c',
    'cp48/baseline.json': '5f965db3bc895d41cec27df23e5a5cea2bf7a0ee',
    'cp48/candidate.json': '3f5eb38004c14f0a51432de37a503cbc00f79bfb',
    'cp49/CP49G-index.json': 'f2854d0db4ae7de09798e0f3b5a997f1e0e811dc',
    'optimization-session-semantic-guard-21.json': '54c7de9e15e7946c1d94832dff98db245e823e8e',
    'cp48/review-03c.json': '89673a884f43adc19352d16adf0d82a13b16aefd',
    'cp48/source-manifest.json': '39a6075b840eb6300bc76d5e122b4c8fc12dfa48',
    'feature-v0140-01-explanation-spec.json': 'd98f3823b8261c429c7ecf8041a7228064424f5c',
    'feature-v0140-04-character-first-selection-direction-01.json': 'c4fe0060b607d7593b9088ba5527077d27692bc3',
    'feature-v0140-04-voice-review-02.json': 'e774056da0dd647a5e8c01b0abc461402eaf9933',
    'optimization-ux-design-pillar-01.md': '8613eb3d9c64ba4914ad5a957b2e77fbd238aa52',
    'optimization-ux-qa-measurement-spec-01.json': '6ff59ec02b377cda2c014fc3b67093bdf84eb9ab',
}


def pinned(path, expected):
    raw = (ROOT / path).read_bytes()
    require(hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == expected, path)
    return raw


def ref(path, *parts):
    return path + '#/' + '/'.join(str(p).replace('~', '~0').replace('/', '~1') for p in parts)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f'duplicate {key}')
        result[key] = value
    return result


def rc_index(html, baseline, inventory, legacy):
    start, end = 'const DB=', ';\nconst D='
    require(html.count(start) == html.count(end) == 1, 'RC delimiters')
    db = json.loads(html.split(start)[1].split(end)[0], object_pairs_hook=unique)
    require(db == baseline['db'] and sorted(c['id'] for c in db['characters']) == list(range(65)),
            'RC04 baseline')
    questions = db['questions']
    require([q['id'] for q in questions] == list(range(32)), 'RC04 IDs')
    require("q.d!=='r'" in html and 'q.broad' in html and not questions[28].get('broad')
            and questions[28]['group'] == 'relationship' and len(questions[28]['options']) == 7
            and [q['id'] for q in questions if q['d'] == 'r'] == [28], 'pick routes')
    options = {}
    for n, q in enumerate(questions):
        route = 'relationship' if n == 28 else 'broad' if q.get('broad') else 'regular'
        for i, op in enumerate(q['options']):
            options[f'{n}:{i}'] = dict(qid=n, index=i, option=op, route=route,
                                       coreCandidate=n != 28, dimension=q['d'],
                                       source=ref(RC, 'questions', n, 'options', i))
    require(len(options) == 190, 'RC04 option count')
    # RC01 has a different option count. Never join versions by option position.
    history = {}
    for j, q in enumerate(inventory['rows']):
        n = q['id']
        path = ('rows', n) if n < len(legacy['rows']) else ('newQuestions', n-len(legacy['rows']))
        require(legacy[path[0]][path[1]]['id'] == n and str(n) not in history, 'RC01 question')
        history[str(n)] = dict(inventory=ref(INV, 'rows', j), comparison=ref(LEGACY, *path),
                          cases=[ref(INV, 'cases', k) for k, v in enumerate(inventory['cases'])
                                 if v['q'] == n])
    require(set(history) == set(map(str, range(32))), 'RC01 coverage')
    return dict(source=RC, fragmentRoot='parsed const DB', pickSource=RC+'#L6',
                characters=len(db['characters']), questions=[{k: v for k, v in q.items() if k != 'options'}
                                                            for q in questions], options=options,
                history=dict(byRC01Question=history, comparisonStatus=legacy['status'],
                             inventoryStatus=inventory['status'], summary=legacy['summary']))


def golden(data, options, lines):
    holds = unique((tuple(v['gold']), (i, v)) for i, v in enumerate(data[HOLD]['rows']))
    past = unique(((v['qid'], v['index']), (i, v)) for i, v in enumerate(data[DISP]['rows']))
    approved = {}
    for n, line in enumerate(lines, 1):
        if re.match(r'^\| \d+:\d+ ', line):
            key, action, limit = map(str.strip, line.strip('|').split('|'))
            require(key not in approved, key)
            approved[key] = dict(action=action, boundary=limit, source=f'{TASK}#L{n}',
                                 status='approved_no_new_core_option')
    preliminary = unique(re.findall(r'(\d+:\d+)→(\d+:\d+)', lines[37]))
    research = {'1:1': ['19:0', '26:0'], '2:1': ['19:1'], '7:0': ['19:1'],
                '1:5': ['31:0'], '3:3': []}
    rows, targets, changed = {}, set(), []
    same = exact = 0
    for pos, q in enumerate(data[BANK]['questions']):
        n = q['id']
        require(n == pos + 1 and len(q['options']) == 6, 'Golden coordinates')
        for i, text in enumerate(q['options']):
            key = f'{n}:{i}'
            j, old = past[n, i]
            status = old['status']
            prior = dict(disposition=old, source=ref(DISP, 'rows', j))
            plan = dict(status='pending_rino', source=TASK+'#L41')
            target = None
            if status == 'existing-proxy-review':
                proxy = old['rc02']
                target = f"{proxy['qid']}:{proxy['index']}"
                targets.add(target)
                current = options[target]['option']['text']
                prior['sameRC02Text'] = proxy['text'] == current
                same += prior['sameRC02Text']
                exact += text == current
                if not prior['sameRC02Text']:
                    changed.append(key)
            elif status == 'hold':
                h, proposal = holds.pop((n, i))
                prior.update(hold=proposal, holdSource=ref(HOLD, 'rows', h))
                if key in approved:
                    plan = approved.pop(key)
                else:
                    target = preliminary.pop(key)
                    plan.update(source=TASK+'#L38', preliminaryTarget=target,
                                positionChanged=proposal['target'] != list(map(int, target.split(':'))))
            else:
                require(status == 'deferred' and n in (4, 6, 8), key)
                plan.update(source=TASK+'#L39', restoreCore=False)
            if key in research:
                plan.update(researchOnly=research[key], researchStatus='pending_rino',
                            researchSource=plan['source'] if key == '1:1' else TASK+'#L40',
                            researchNote=plan.get('boundary') or next(
                                part for part in lines[39].split('方向：')[-1].split('；') if key in part))
                require(all(t in options for t in research[key]), key)
            match = None
            if target is not None:
                op = options[target]
                match = dict(id=target, source=op['source'], text=op['option']['text'],
                             sameGoldenText=text == op['option']['text'])
            rows[key] = dict(qid=n, index=i, title=q['title'], type=q['type'], cap=q['cap'],
                             text=text, source=ref(BANK, 'questions', pos, 'options', i),
                             history=prior, rc04=match, planning=plan, semanticEquivalent=None)
    counts = Counter(v['status'] for _, v in past.values())
    require(len(rows) == len(past) == 60 and counts == data[DISP]['counts']
            and not (approved or preliminary or holds), 'Golden coverage')
    return dict(rows=rows, counts=counts, sourceStatus={p: data[p]['status'] for p in (BANK, DISP, HOLD)},
                proxyAudit=dict(uniqueTargets=len(targets),
                sameRC02Text=same, changed=changed, sameGoldenText=exact))


def l4_index(data, options):
    view = final_review.load()
    sources = unique((s['cp'], s) for s in view['manifest']['sources'])
    layers = view['candidate']['L4']
    require(layers == data['cp48/candidate.json']['L4'], 'L4 mismatch')
    entries, gaps = [], []
    for i, layer in enumerate(layers):
        cp, path = layer['cp'], layer['path']
        source = sources[cp]
        raw = json.loads(pinned(source['path'], source['blob']))
        require(final_review.pointer(raw, path) == layer['record']
                and layer['status'] == 'pending_mapping', path)
        link = ref('cp48/candidate.json', 'L4', i)
        if (cp, path) != (21, '/clusters'):
            gaps.append(link)
        entries.append(dict(cp=cp, path=path, status=layer['status'], rule=link,
                            original=source['path']+'#'+path, blob=source['blob']))
    require(len({(x['cp'], x['path']) for x in entries}) == len(entries), 'duplicate L4')
    clusters = {}
    for j, cluster in enumerate(data[GUARD]['clusters']):
        ids = []
        for op in cluster['options']:
            key = f"{op['qid']}:{op['index']}"
            require(options[key]['option']['text'] == op['text'], key)
            ids.append(key)
        require(cluster['id'] not in clusters and len(ids) == len(set(ids)), 'cluster')
        clusters[cluster['id']] = dict(source=ref(GUARD, 'clusters', j), options=ids,
                                       note=cluster['note'], status='candidate_conflict_only')
    groups = unique((v['groupId'], dict(source=ref('cp48/review-03c.json', 'groups', i), **v))
                    for i, v in enumerate(view['review']['groups']))
    return dict(records=entries, groups=groups, restrictions=view['index']['CP50']['restrictions'],
                conflicts=clusters, guardRules=data[GUARD]['rules'], guardStatus=data[GUARD]['status'],
                gaps=gaps, gapReason='無可直接核對的 RC04 選項座標，不按關鍵字推定題意。')


def permission_index(doc):
    g = doc['CP49G']
    items = g['permissions']
    require(items.keys() == doc['rows'].keys() and len(items) == 1647, 'permissions')
    require(all(obj[k] is False for obj in (doc, g, *items.values()) for k in close_g.FLAGS),
            'formal flag')
    require(all(row[k] is None for row in doc['rows'].values() for k in close_g.AXES), 'axes')
    require(all(i['selected'] is None and i['combine'] is False for i in g['handoff'].values()),
            'early mapping')
    counts = Counter(v['use'] for v in items.values())
    require(counts == dict(same_key=1496, scope_review=87, appeal_only=2, none=62), 'permission mix')
    refs = {}
    for uid, v in items.items():
        allowed = v['use'] != 'none'
        require(v['referenceEligible'] is allowed and (v['value'] is not None) == allowed, uid)
        if v['inheritance'] == 'isolated' and allowed:
            require(doc['decisions'].get(uid, {}).get('action') == 'candidate'
                    and v['use'] == 'appeal_only', uid)
        refs[uid] = dict(source=ref(G, 'CP49G', 'permissions', uid), use=v['use'],
                         referenceEligible=allowed)
    # Exact bytes also lock individual grants, pointers and restrictions against swaps.
    require(close_g.render(doc).encode() == pinned(G, PINS[G]), 'G drift')
    return dict(byId=refs, counts=counts, eligible=sum(v['referenceEligible'] for v in items.values()),
                policy=g['policy'], permanent=ref(G, 'rules'), r06=doc['overlay'],
                pendingEvidence=ref(G, 'CP49F', 'remainingEvidenceRoutes'),
                crossRow=ref(G, 'CP49F', 'restrictions'),
                approvedIsolated=[k for k, v in items.items() if v['disposition'] == 'approved_isolated'],
                handoff={k: dict(source=ref(G, 'CP49G', 'handoff', k), selected=None, combine=False)
                         for k in g['handoff']})


def build():
    data = {}
    for path, blob in PINS.items():
        if path == G:
            continue
        raw = pinned(path, blob)
        data[path] = json.loads(raw, object_pairs_hook=unique) if path.endswith('.json') else raw.decode()
    lines = data[TASK].splitlines()
    rc = rc_index(data[RC], data['cp48/baseline.json'], data[INV], data[LEGACY])
    bank = golden(data, rc['options'], lines)
    layers = l4_index(data, rc['options'])
    access = permission_index(close_g.build())
    require(all(uid in access['byId'] for v in layers['groups'].values() for uid in v['detailIds']),
            'group member missing')
    ux = {p: v['status'] for p, v in data.items() if p.startswith(('feature-', 'optimization-ux-qa'))}
    ux['optimization-ux-design-pillar-01.md'] = 'user direction'
    return dict(blobs=PINS, golden=bank, rc04=rc, L4=layers, CP49G=access,
                ux=dict(source=TASK+'#L46', directions=lines[45], history=ux, implemented=False),
                adopted=False, scoring=False, formalMappingEligible=False, dispatch=False)


def render(doc):
    return json.dumps(doc, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + '\n'


if __name__ == '__main__':
    sys.stdout.write(render(build()))
