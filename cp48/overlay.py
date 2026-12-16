"""CP48C-02. Load the effective candidate in memory and export only review data."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from audit import ROOT, load, pointer, read, require


def restriction(detail):
    if not detail:
        return 'missing'
    if detail.get('supersededBy'):
        return 'superseded'
    if detail.get('state') != 'candidate':
        return detail.get('state') or 'unknown'
    value = detail.get('value')
    if type(value) not in (int, float) or not 0 <= value <= 1:
        return 'invalid_value'
    return None


def eligibility(row, details):
    refs = row.get('detailRefs') or []
    blocks = {ref: reason for ref in refs if (reason := restriction(details.get(ref)))}
    return dict(detailRefs=refs, blockedRefs=blocks,
                reviewOnly=bool(refs) and not blocks, formalMappingEligible=False)


def effective():
    decisions = read(ROOT / 'decisions-02.json')
    data, sources = load()
    digest = hashlib.sha256((ROOT / 'candidate.json').read_bytes()).hexdigest()
    require(digest == decisions['candidateSha256'], 'CP48T snapshot changed')

    def cite(pair):
        cp, path = pair
        s = sources[cp]
        return dict(cp=cp, file=s['path'], blob=s['blob'], pointer=path,
                    original=pointer(s['raw'], path))

    roster = {r['id']: r for r in data['L2']}
    details = {d['detailId']: d for d in data['L3']}
    role = decisions['roleCorrection']
    i = role['characterId']
    baseline = next(c for c in data['L1']['db']['characters'] if c['id'] == i)
    proof = cite(role['source'])
    original = proof['original']
    require((original['id'], original['field'], original['value']) == (i, 'role', role['new'])
            and '裝填手' in baseline['evidence'], 'CP25 mismatch')
    roster[i]['role'] = role['new']
    roster[i]['roleCorrection'] = dict(role, citation=proof, baselineEvidence=baseline['evidence'])

    decision = decisions['acceptance']
    giri = details[decision['detailId']]
    accepted = cite(decision['source'])
    candidate = cite(decision['candidateSource'])
    raw = candidate['original']
    require(accepted['original']['previousBlob'] == candidate['blob']
            and accepted['original']['status'] == 'user accepted CP30 candidate'
            and raw['id'] == decision['characterId'] == giri['characterId']
            and raw['value'] == giri['value'] == 1 and giri['scoring'] is False,
            'CP30/31 mismatch')
    evidence = [dict(scope=scope, quote=quote) for scope, quote in
                zip(decision['evidenceScopes'], raw['evidence'], strict=True)]
    giri['acceptance'] = dict(decision, citation=accepted, candidate=candidate, evidence=evidence)

    data['candidateDictionary'] = decisions['dictionary']
    trait = data['candidateDictionary']['p/maternal_personality']
    trait['citation'] = cite(trait['source'])
    for sid, value in trait['citation']['original']['members'].items():
        cells = {(t['dimension'], t['tag']): t['candidateValue'] for t in roster[int(sid)]['traits']}
        require(cells['p', 'maternal_personality'] == value and cells['a', 'caretaking'] == .4,
                'CP38 mismatch')

    review = decisions['evidenceReview']
    source = cite(review['source'])
    mika = source['original']
    require(mika['id'] == review['characterId'] and 'atomic_details' not in mika, 'CP43 changed')
    cells = {(t['dimension'], t['tag']): t['candidateValue'] for t in roster[mika['id']]['traits']}
    require(all(cells[dim, tag] == value for dim, edits in mika['changes'].items()
                for tag, value in edits.items()), 'CP43 L2 mismatch')
    data['evidenceReview'] = dict(review, citation=source)

    require(all(r['status'] == 'pending_mapping' for r in data['L4'] + data['L5']),
            'mapping activated')
    for row in data['L5']:
        require(row['intentId'] is None and row['reasonText'] is None, 'unexpected L5 mapping')
        row['eligibility'] = eligibility(row, details)
    return data


def report(data):
    roles = [r['roleCorrection'] for r in data['L2'] if 'roleCorrection' in r]
    accepted = [d['acceptance'] for d in data['L3'] if 'acceptance' in d]
    unknown = [f"{r['id']}/{t['dimension']}/{t['tag']}" for r in data['L2'] for t in r['traits']
               if t['tag'] not in data['L1']['db']['traits']
               and f"{t['dimension']}/{t['tag']}" not in data['candidateDictionary']]
    blocked = {d['detailId']: reason for d in data['L3'] if (reason := restriction(d))}
    rows = [r['eligibility'] for r in data['L5']]
    return dict(stage='CP48C-02', roleCorrections=roles, acceptances=accepted,
                candidateDictionary=data['candidateDictionary'], unregisteredL2=unknown,
                evidenceReview=data['evidenceReview'], isolatedL3=blocked,
                isolatedCounts=Counter(blocked.values()), L5=rows,
                blockedL5=sum(not r['reviewOnly'] for r in rows),
                formalMappingEligible=sum(r['formalMappingEligible'] for r in rows))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT)
    folder = parser.parse_args().out
    result = report(effective())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'review-02.json').write_bytes(
        (json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode())
    print(result['isolatedCounts'], 'blocked L5:', result['blockedL5'])
