"""CP48C-03C additive review. Inputs are immutable, no scoring or mapping."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

import integrate_03b
from audit import ROOT, pointer, read, require
from overlay import effective, report
from semantics import selector, unique

SHA03B = '008348d89293e1dc8b292465f145441a08f5b7f269a03b3130725fdaed4ba5a7'


def target(subject, obj, direction, specificity='unspecified'):
    entity = dict(type='school', name=obj) if isinstance(obj, str) else dict(type='character', id=obj)
    return dict(subjectId=subject, target=entity, direction=direction, targetSpecificity=specificity)


def relations(index, plan):
    missing = {key for key, row in index.items() if row['attributionScope'] in ('pair', 'directed')
               and not row['relationshipTargets']}
    unknown = {key for key, row in index.items()
               if any(t['direction'] == 'unknown' for t in row['relationshipTargets'])}
    changed = set()
    for cp, subject, tag, objects, direction in plan['relations']:
        key = cp, subject, tag
        require(key in missing | unknown and key not in changed, str(key))
        row = index[key]
        links = [target(subject, obj, direction) for obj in objects]
        if key in unknown:
            require([t['target'] for t in links] == [t['target'] for t in row['relationshipTargets']],
                    'direction correction changed target')
        row['relationshipTargets'] = links
        changed.add(key)
    require(len(missing) == 11 and len(unknown) == 2 and changed == missing | unknown, 'coverage')
    specific = {tuple(ref): kind for kind, ref in plan['specificity'].items()}
    for key, row in index.items():
        for link in row['relationshipTargets']:
            link['targetSpecificity'] = specific.get(key, 'unspecified')
    cp, subject, tag, note = plan['interpretation']
    index[cp, subject, tag]['relationshipNote'] = note


def isolation(index, plan, details):
    pending = {key for key, row in index.items() if row['isolationReason']}
    counts = Counter()
    for action, items in plan['isolation'].items():
        for cp, subject, tag, *args in items:
            key = cp, subject, tag
            require(key in pending, f'unexpected isolation decision {key}')
            pending.remove(key)
            row = index[key]
            expected = {'keep_withdrawn': 'withdrawn', 'keep_superseded': 'superseded',
                        'keep_hypothesis': 'hypothesis_not_scoring'}.get(action, 'unknown')
            require(row['state'] == expected and row['calibrationStatus'] == 'pending', str(key))
            value = details[row['detailId']]['value']
            require(value == .85 if expected == 'hypothesis_not_scoring' else value is None, str(key))
            review = dict(action=action, originalValue=value, retainIsolation=True)
            if action in ('related_detail', 'keep_superseded'):
                other = index[args[0], subject, args[1]]
                require(other['state'] == 'candidate', 'invalid link')
                review['reviewLink'] = dict(kind='related_detail' if action == 'related_detail'
                                            else 'replaced_by', detailId=other['detailId'])
            elif action in ('official_profile_supported', 'profile_description_conflict',
                            'insufficient_evidence'):
                row['evidenceStatus'] = action
                review['sourceIds'] = args
                if action == 'profile_description_conflict':
                    review['note'] = plan['conflictNote']
            row['isolationReview'] = review
            counts[action] += 1
    require(not pending and counts.total() == 24, 'incomplete isolation review')
    return counts


def supplements(plan):
    rows = []
    for tag, label, status, refs in plan['mika']:
        pair = tag == 'philosophical_banter'
        row = dict(detailId=f'CP48C-03C:52:{tag}', characterId=52, tag=tag, label=label,
                   state='unvalued_candidate', value=None, scoring=False, formalMappingEligible=False,
                   calibrationStatus='pending', evidenceStatus=status, sourceIds=refs,
                   attributionScope='pair' if pair else 'individual', reviewStatus='scope_confirmed',
                   relationshipTargets=[target(52, 53, 'subject_to_target')] if pair else [])
        if pair:
            row['interactionNote'] = plan['interactionNote']
        rows.append(row)
    require(len(unique(rows, 'detailId')) == 6, 'supplement count')
    return rows


def build():
    raw = (ROOT / 'review-03b.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SHA03B, '03B snapshot drift')
    base = json.loads(raw)
    require(base == integrate_03b.build()[0], '03B input drift')
    data = effective()
    prior = read(ROOT / 'review-02.json')
    require(report(data) == prior, '02 isolation drift')
    plan = read(ROOT / 'decisions-03c.json')
    sources = read(ROOT / 'sources-03c.json')
    cp43 = sources['references']['cp43']
    src = next(r for r in data['dispositions'] if r['cp'] == cp43['cp'])
    original = pointer(src['original'], cp43['pointer'])
    require(original['id'] == 52 and 'atomic_details' not in original, 'CP43 drift')
    cp43['notes'] = original['notes']
    rows = base['records']
    index = {selector(r['sourceReferences'][0]): r for r in rows}
    require(len(index) == len(rows) == 243, 'ambiguous selector')
    relations(index, plan)
    counts = isolation(index, plan, unique(data['L3'], 'detailId'))
    extra = supplements(plan)
    for r in rows + extra:
        refs = r.get('sourceIds', []) + r.get('isolationReview', {}).get('sourceIds', [])
        require(all(k in sources['references'] for k in refs), 'missing source')
        require(not r['formalMappingEligible'], 'mapping enabled')
        if r['attributionScope'] in ('pair', 'directed'):
            require(r['relationshipTargets'] and all(t['direction'] != 'unknown'
                    for t in r['relationshipTargets']), r['detailId'])
    return dict(stage='CP48C-03C', records=rows, groups=base['groups'], supplements=extra,
                sources=sources, producerObservation=read(ROOT / 'producer-03b.json'),
                researchOnly=plan['researchOnly'], isolationCounts=counts,
                historicalStates=Counter(r['state'] for r in rows), supplementalCount=len(extra),
                blockedL5=prior['blockedL5'], l5Review=prior['L5'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT)
    out = parser.parse_args().out
    result = build()
    out.mkdir(parents=True, exist_ok=True)
    (out / 'review-03c.json').write_bytes(
        (json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode())
    print(result['historicalStates'], result['isolationCounts'])
