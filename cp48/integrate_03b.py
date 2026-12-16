"""Apply only the frozen CP48C-03B Rev.2 batch, without writing to L1–L5."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

import semantics
from audit import ROOT, pointer, read, require
from overlay import effective
from semantics import selector, source, unique

SHA03A = 'b0a4f3728257fd6039611381b71bd49454ae78c8903836ee3ab2e92b0ab1443f'
BATCH = dict(individual=122, shared_individual=3, crew=10, pair=4, directed=8, mixed=24)
TOTAL = dict(individual=134, shared_individual=9, crew=22, pair=7, directed=19,
             mixed=28, unresolved=24)


def snapshot(raw):
    require(hashlib.sha256(raw).hexdigest() == SHA03A, '03A snapshot drift')
    frozen = json.loads(raw)
    require(frozen == semantics.build(), '03A inputs changed')
    return frozen['records']


def resolve(rows, data, plan):
    details = unique([d for d in data['L3'] if not d.get('supersededBy')], 'detailId')
    require(len(rows) == 243 and unique(rows, 'detailId').keys() == details.keys(), 'roster drift')
    index, batch = {}, {}
    for row in rows:
        key = row['detailId']
        d = details[key]
        ref = selector(source(d))
        require(ref not in index and ref == selector(row['sourceReferences'][0])
                and d['state'] == row['state'], f'nonunique or inconsistent {ref}')
        index[ref] = key
        if row['state'] == 'candidate' and row['reviewStatus'] == 'pending':
            batch[key] = None
    require(len(batch) == 171, 'wrong batch')
    for scope, refs in plan['exceptions'].items():
        require(scope in BATCH and scope != 'individual', 'unexpected scope')
        for ref in refs:
            key = index.get(tuple(ref))
            require(key in batch and batch[key] is None, f'unknown or repeated {ref}')
            batch[key] = scope
    require(plan['batchRemainder'] == 'individual' and list(batch.values()).count(None) == 122,
            'invalid remainder')
    batch = {k: v or 'individual' for k, v in batch.items()}
    require(Counter(batch.values()) == BATCH, 'wrong scope totals')
    return index, batch


def enrich(records, index, data, plan, producer):
    roster = {r['id'] for r in data['L2']}
    for ref, kind, target, direction in plan['relationships']:
        row = records[index[tuple(ref)]]
        require(row['reviewStatus'] == 'scope_confirmed' and direction in
                ('subject_to_target', 'target_to_subject', 'bidirectional', 'unknown'), str(ref))
        if kind == 'character':
            require(type(target) is int and target in roster, str(ref))
            entity = dict(type=kind, id=target)
        else:
            require(kind in ('crew', 'school', 'person', 'entity') and isinstance(target, str)
                    and target.strip(), str(ref))
            entity = dict(type=kind, name=target)
        item = dict(subjectId=ref[1], target=entity, direction=direction)
        require(item not in row['relationshipTargets'], 'duplicate relationship')
        row['relationshipTargets'].append(item)

    docs = {d['cp']: d['original'] for d in data['dispositions']}
    for ref, layer, cp, path in plan['mixedEvidence']:
        row = records[index[tuple(ref)]]
        require(row['attributionScope'] == 'mixed' and layer in ('individual', 'group'), str(ref))
        row['mixedEvidence'][layer].append(dict(cp=cp, pointer=path, quote=pointer(docs[cp], path)))

    key = index[38, 44, 'composed_teasing']
    row = records[key]
    detail = next(d for d in data['L3'] if d['detailId'] == key)
    rule = producer['decision']
    require(producer['detailId'] == key and detail['value'] == .85
            and detail['record']['display'] is rule['display'] is False
            and rule['subjectId'] == 44 and rule['targetId'] == 43
            and rule['direction'] == 'subject_to_target'
            and row['relationshipTargets'] == [dict(subjectId=44, target=dict(type='character', id=43),
                                                    direction=rule['direction'])]
            and rule['attributionScope'] == row['attributionScope'] == 'directed'
            and rule['reviewStatus'] == row['reviewStatus'] == 'scope_confirmed'
            and rule['futureUse'] == 'exact_selected_intent_only'
            and rule['genericTraitUpdates'] == []
            and all(rule[k] is False for k in ('independentlyVerified', 'generalizationAllowed',
                                               'formalMappingEligible')), 'producer restriction drift')
    row['producerReference'] = 'producer-03b.json'
    row['useRestrictions'] = rule


def build():
    rows = snapshot((ROOT / 'review-03a.json').read_bytes())
    data = effective()
    plan = read(ROOT / 'decisions-03b.json')
    index, batch = resolve(rows, data, plan)
    records = unique(rows, 'detailId')
    for key, row in records.items():
        if key in batch:
            row.update(attributionScope=batch[key], reviewStatus='scope_confirmed',
                       decisionReason=plan['ticket'] + (' §05' if batch[key] == 'individual' else ' §04'))
        require((row['state'] == 'candidate') == (row['reviewStatus'] == 'scope_confirmed')
                == (row['isolationReason'] is None) and not row['formalMappingEligible'], key)
        row['relationshipTargets'] = []
        if row['attributionScope'] == 'mixed':
            row['mixedEvidence'] = dict(individual=[], group=[])
    enrich(records, index, data, plan, read(ROOT / 'producer-03b.json'))

    groups = unique(read(ROOT / 'groups-03a.json'), 'groupId')
    require(set(plan['extend']) == {'HANA-IKEBANA'} and set(plan['groups']) == {
        'KAY-FAIRPLAY', 'COMIC-SETBACK', 'FUKUDA-REFORM', 'ERWIN-TACTICS'}, 'group drift')
    for name in plan['groups']:
        require(name not in groups, name)
        groups[name] = dict(groupId=name, detailIds=[], kind='semantic_candidate',
                            reviewStatus='pending', independentScoring=False, basis=plan['ticket'] + ' §08')
    for name, refs in {**plan['extend'], **plan['groups']}.items():
        for ref in refs:
            key = index[tuple(ref)]
            require(key in batch and key not in groups[name]['detailIds'], f'invalid member {key}')
            groups[name]['detailIds'].append(key)
            records[key]['evidenceGroupIds'].append(name)
    counts = Counter(r['attributionScope'] for r in rows)
    require(counts == TOTAL and len(groups) == 15, 'wrong integrated totals')
    missing = [r['detailId'] for r in rows if r['attributionScope'] in ('pair', 'directed')
               and not r['relationshipTargets']]
    return dict(stage=plan['ticket'], batchCounts=Counter(batch.values()), scopeCounts=counts,
                reviewCounts=Counter(r['reviewStatus'] for r in rows), unmatched=[],
                missingPairOrDirectedTargets=missing, groups=list(groups.values()), records=rows), batch


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT)
    folder = parser.parse_args().out
    report, batch = build()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'review-03b.json').write_bytes(
        (json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode())
    with (folder / 'batch-03b.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['detailId', 'attributionScope'])
        writer.writerows(batch.items())
    print(report['reviewCounts'], report['scopeCounts'])
