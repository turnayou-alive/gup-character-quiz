"""CP49 entry point. load() returns the complete view; CLI exports the review index."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

import integrate_03c
from audit import ROOT, pointer, read, require
from overlay import effective
from semantics import unique

PINS = {
    'producer-04.json': '280fdaa8e17b3d2b26f50349d308c0012709b73da413520a1959a17e9dae6569',
    'hold-review.json': '318edd7d43345b95e23bd64042a8dc17997923b32fcf60aa17d1d891397b600f',
    'review-03c.json': '16a6158bf6c456b9330dbd9749103442ed6d782d051060177dfb25adae50aab4',
}
POLICY = [
    '相近細項不累加。語意群組不構成計分群組。',
    '未來推薦證據僅限精確對應玩家所選意圖，仍須通過資格審查。',
    '個性及弧光可有不同意圖，同場不重複詢問高度相似選項。',
    'CP21 全場去重涵蓋所有展示過的選項，包括跳過的題目。',
    '詳細映射與個別群組重疊規則交 CP50。'
]


def pinned(name):
    raw = (ROOT / name).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == PINS[name], f'blocking: {name} changed')
    return json.loads(raw)


def route(groups, docs):
    rules = read(ROOT / 'holds-04.json')
    index = {}
    for group in groups:
        name = group['id']
        cp = group['cp']
        doc = docs[cp]
        require(pointer(doc, group['pointer']) == group['original'], name)
        if name in rules:
            require(len(rules[name]) == len(group['items']), name)
        for n, item in enumerate(group['items']):
            key = item['id']
            require(key not in index and pointer(doc, item['pointer']) == item['quote'], key)
            if name.endswith('/rows'):
                rule = ['CP49', '角色盤點移交逐項校正，後續修訂只涉及所列項目',
                        '逐一核實原始盤點子項與風險，未修訂部分仍待查']
            elif name.endswith('/retained'):
                rule = ['CP49', '保留原候選、依據及限制', '逐項複核既有候選']
            else:
                rule = rules[name][n]
            stages, reason, *todo = rule
            index[key] = dict(itemId=key, group=name, ordinal=n, question=item['question'],
                              source=dict(cp=cp, file=group['file'], pointer=item['pointer']),
                              basis=f'CP48C-04 §04 {name}[{n}]', disposition=reason,
                              stages=stages.split(), unfinished=todo, blocksCP49=False,
                              laterReferences=item['laterReferences'])
    require(len(groups) == 18 and len(index) == 142, 'hold coverage')
    return index


def mixed(rows, docs, issues):
    rules = read(ROOT / 'mixed-04.json')
    result = {}
    for row in rows:
        if row['attributionScope'] != 'mixed':
            continue
        key = row['detailId']
        origin = row['sourceReferences'][0]
        note, *refs = rules[origin['tag']]
        evidence = []
        for layer, cp, path in refs:
            if path == 'self':
                path = origin['pointer']
            try:
                quote = pointer(docs[cp], path)
            except (KeyError, IndexError, ValueError, TypeError):
                layer, quote = 'unresolved', None
                issues.append(f'{key} CP{cp}{path} 無法解析，待理乃核對，不採用')
            evidence.append(dict(layer=layer, cp=cp, pointer=path, original=quote,
                                 contextOnly=layer in ('context', 'missing', 'mismatch', 'unresolved')))
        result[key] = dict(references=evidence, limitation=note,
                           independentVerification=False, formalMappingEligible=False)
    require(len(result) == 28, 'mixed coverage')
    return result


def producer_plan(producer, review):
    mika, shinobu, azumi, erwin, bermuda = producer['decisions']
    extras = unique(review['supplements'], 'detailId')
    proposals = unique(mika['existingSupplementProposals'], 'detailId')
    require(extras.keys() == proposals.keys() and len(extras) == 6, 'Mika mismatch')
    for key, row in extras.items():
        require(row['value'] is None and not row['scoring'], key)
        row['proposedValue'] = proposals[key]['proposedValue']
    records = unique(review['records'], 'detailId')
    for entry in (shinobu, azumi, erwin):
        row = records[entry['detailId']]
        require(row['isolationReason'] == 'unknown', entry['detailId'])
        row['producerDecision04'] = entry
    new = [dict(p, characterId=52) for p in mika['newProposals']]
    new.append(dict(bermuda['newProposal'], characterIds=bermuda['characterIds'],
                    targetId=bermuda['targetId']))
    for p in new:
        p.update(adopted=False, scoring=False, formalMappingEligible=False)
    return dict(newProposals=new, supplementalProposals=list(proposals.values()),
                showcaseReview=mika['showcaseReview'], characterId=52,
                restrictions=producer['restrictions'], profileReview=shinobu,
                bermudaReview=bermuda, sharedIntent=dict(mika['sharedIntentProposal'],
                characterId=52, formalMappingEligible=False))


def validate(data, review):
    db = data['L1']['db']
    require(data['L1'] == read(ROOT / 'baseline.json'), 'L1 changed')
    require(sorted(c['id'] for c in db['characters']) == sorted(c['id'] for c in data['L2']) == list(range(65)),
            'roster mismatch')
    require(sum(len(t) for r in db['characters'] for t in r['fuzzy'].values()) == 1312, 'L1 count')
    require(len(data['dispositions']) == 33 and sum(len(r['traits']) for r in data['L2']) == 1363,
            'matrix or source count')
    details = unique(data['L3'], 'detailId')
    current = unique(review['records'], 'detailId')
    require(len(details) == 275 and len(current) == 243 and
            current.keys() == {k for k, d in details.items() if not d.get('supersededBy')}, 'L3')
    require(sum(r['state'] == 'candidate' for r in current.values()) == 219
            and sum(bool(r['isolationReason']) for r in current.values()) == 24, 'isolation')
    require(len(review['groups']) == 15 and len(data['L4']) == 27 and len(data['L5']) == 116
            and sum(bool(r['eligibility']['blockedRefs']) for r in data['L5']) == 10, 'mapping')
    require(all(r['formalMappingEligible'] is False for r in
                review['records'] + review['supplements'] + review['l5Review']), 'eligibility')


def load():
    producer = pinned('producer-04.json')
    review = pinned('review-03c.json')
    require(review == integrate_03c.build(), '03C rebuild mismatch')
    data = effective()
    validate(data, review)
    docs = {r['cp']: r['original'] for r in data['dispositions']}
    docs['producer-04'] = producer
    groups = pinned('hold-review.json')
    holds = route(groups, docs)
    plan = producer_plan(producer, review)
    issues = [
        'CP36 /sources/8 是動向判讀，/sources/9 是其他角色。/sources/7 為可能線索，待理乃確認，暫不採用偵察歸屬。',
        '安曇時尚與艾爾文戰術發明權維持未知。',
        '米卡琴聲作聲納未核實，個人戰術指揮待與車組表現分離。',
        '衍生動畫納入範圍及未核實場景待確認。'
    ]
    layers = mixed(review['records'], docs, issues)

    def assigned(stage):
        return [key for key, item in holds.items() if stage in item['stages']]

    shared_intent = plan.pop('sharedIntent')
    queue49 = dict(characterIds=sorted(r['id'] for r in data['L2']), items=assigned('CP49'),
                   pendingDetails=[r['detailId'] for r in review['records']
                                   if r['state'] == 'candidate'], proposalReview=plan,
                   unvaluedOfficial=[r['detailId'] for r in review['records']
                                     if r['evidenceStatus'] == 'official_profile_supported'])
    queue50 = dict(items=assigned('CP50'), intentProposal=shared_intent,
                   pendingL4=[(r['cp'], r['path']) for r in data['L4']],
                   groupPolicyPending=[g['groupId'] for g in review['groups']], restrictions=POLICY)
    index = dict(stage='CP48C-04', producer=producer, holdIndex=holds, mixedIndex=layers,
                 CP49=queue49, CP50=queue50, permanent=assigned('permanent'),
                 blocking=[], nonblocking=dict(notes=issues, items=assigned('research'),
                 evidenceReview=[k for k, v in layers.items() if any(
                     ref['contextOnly'] for ref in v['references'])]))
    # The CP02 research note predates the six supplemental candidates.
    index['priorMikaReview02'] = data.pop('evidenceReview')
    index['historicalScope'] = '原始 CP48T 與補正歷史；企劃歸屬以 review.records 為準。'
    return dict(candidate=data, review=review, history=groups,
                manifest=read(ROOT / 'source-manifest.json'), index=index)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT)
    parser.add_argument('--full', action='store_true', help='export complete view instead of index')
    args = parser.parse_args()
    view = load()
    args.out.mkdir(parents=True, exist_ok=True)
    filename = 'full-04.json' if args.full else 'review-04.json'
    (args.out / filename).write_bytes((json.dumps(view if args.full else view['index'],
        ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode())
    print(Counter(stage for item in view['index']['holdIndex'].values() for stage in item['stages']))
    print(view['index']['nonblocking']['notes'])
