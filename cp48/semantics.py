"""Build a separate review index. Never write to the five candidate layers."""
import argparse
import json
from collections import Counter
from pathlib import Path

from audit import ROOT, origin, pointer, read, require
from overlay import effective, restriction

SCOPES = {'individual', 'shared_individual', 'pair', 'crew', 'directed', 'mixed', 'unresolved'}


def unique(rows, key):
    result = {}
    for row in rows:
        value = row[key]
        require(value and value not in result, f'duplicate or empty {key}: {value}')
        result[value] = row
    return result


def source(detail):
    return dict(cp=detail['sourceCP'], characterId=detail['characterId'],
                tag=detail['tag'], pointer=origin(detail))


def selector(ref):
    return ref['cp'], ref['characterId'], ref['tag']


def compile_review(data, decisions, groups):
    current = unique([d for d in data['L3'] if not d.get('supersededBy')], 'detailId')
    matches = Counter(selector(source(d)) for d in current.values())
    documents = {d['cp']: d['original'] for d in data['dispositions']}
    manifest = unique(read(ROOT / 'source-manifest.json')['sources'], 'cp')
    memberships = {key: [] for key in current}
    for name, group in unique(groups, 'groupId').items():
        ids = group['detailIds']
        require(group['kind'] == 'semantic_candidate' and group['reviewStatus'] == 'pending'
                and group['independentScoring'] is False and group['basis'].strip()
                and len(ids) == len(set(ids)) >= 2, f'invalid group {name}')
        for key in ids:
            require(key in current, f'unknown group member {key}')
            memberships[key].append(name)

    records = {}
    for key, d in current.items():
        ref = source(d)
        cp, path = ref['cp'], ref['pointer']
        pointer(documents[cp], path)
        records[key] = dict(detailId=key, attributionScope='unresolved',
                            evidenceStatus='not_independently_verified', calibrationStatus='pending',
                            evidenceGroupIds=memberships[key], appealIntent=None, overlapPolicy=None,
                            reviewStatus='pending', sourceReferences=[ref], decisionReason=None)

    unmatched = []
    for key, decision in unique(decisions, 'detailId').items():
        refs = decision['sourceReferences']
        require(isinstance(refs, list) and refs, f'no provenance: {key}')
        count = matches[selector(refs[0])]
        if count != 1 or key not in current or selector(source(current[key])) != selector(refs[0]):
            unmatched.append(dict(detailId=key, selector=refs[0], matchCount=count))
            continue
        require(set(decision) == set(records[key]), f'bad decision schema: {key}')
        require(refs[0] == source(current[key]), f'source mismatch: {key}')
        for ref in refs:
            pointer(documents[ref['cp']], ref['pointer'])
        require(decision['attributionScope'] in SCOPES and decision['decisionReason'].strip()
                and decision['reviewStatus'] in ('pending', 'scope_confirmed')
                and decision['evidenceStatus'] in ('not_independently_verified', 'supported', 'disputed')
                and decision['calibrationStatus'] in ('pending', 'reviewed')
                and all(decision[k] is None or isinstance(decision[k], str)
                        for k in ('appealIntent', 'overlapPolicy')), f'invalid decision: {key}')
        require(sorted(decision['evidenceGroupIds']) == sorted(memberships[key]),
                f'group mismatch: {key}')
        records[key] = decision

    rows = []
    for key, record in records.items():
        d = current[key]
        cp = d['sourceCP']
        rows.append(dict(record, originalScope=d['scope'], state=d['state'],
                         sourceFile=manifest[cp]['path'], sourceBlob=manifest[cp]['blob'],
                         isolationReason=restriction(d), formalMappingEligible=False))
    return dict(stage='CP48C-03A', records=rows, unmatched=unmatched,
                reviewCounts=Counter(r['reviewStatus'] for r in rows),
                scopeCounts=Counter(r['attributionScope'] for r in rows),
                groupCount=len(groups))


def build():
    return compile_review(effective(), read(ROOT / 'decisions-03a.json'),
                          read(ROOT / 'groups-03a.json'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT)
    folder = parser.parse_args().out
    report = build()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'review-03a.json').write_bytes(
        (json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode())
    print(report['reviewCounts'], report['scopeCounts'], report['unmatched'])
