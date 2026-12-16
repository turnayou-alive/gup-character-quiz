"""CP49A-01 read-only projection. No mapping, score or dispatch writes."""
import csv
import io
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

if __package__:
    from . import effective
else:
    import effective
from audit import origin, pointer, require
from final_review import load

ROOT = effective.ROOT
R05 = 'bc0b99700d4f5448a9710fc0713767a0477c0498'
R06 = 'cedbf0641cb48764084b0e8f5fe25873c192e901'
BASE = 'dabb8992bcf5669cf7d57f83b3e45687bc861d88'
# Curated comparisons only. A shared axis does not assert equivalent traits.
SAMPLE = [
    ('知識', 3, 'tank_knowledge', 24, '/characters/2/evidence', '戰車知識與職務能力分開，舊空值不回填。'),
    ('知識', 13, 'military_history_knowledge', 12, '/erwin/userEvidence/0', '軍事史知識與戰車知識領域不同，同值不證明可互換。'),
    ('專業能力', 3, 'tank_role_skill', 24, '/characters/2/evidence', '職務技能與知識分列，與通用能力同值不代表等價。'),
    ('專業能力', 6, 'driving_skill', 24, '/yuzuRecovery/evidence', '駕駛技能仍是候選，幕後行政支援與駕駛高光分開。'),
    ('專業能力', 13, 'tactical_application', 17, '/erwin/note', '分開核對指令觀察與團隊運用，不推定戰術發明權。'),
    ('展演高光', 3, 'solo_reconnaissance', 22, '/details/9', '個人偵察記錄不等於通用高光，也不與共同偵察預設同場。'),
    ('展演高光', 13, 'reconnaissance', 13, '/character/userEvidence/showcase', '參與共同偵察不代表獨立完成，勿與優花里重複歸功。'),
    ('展演高光', 36, 'high_speed_tactical_highlight', 32, '/rosehip/rules/0', '保留車組演出界線，不能拆成個人駕駛功勞。'),
    ('隔離對照', 13, 'tactical_innovation', 14, '/erwin/unresolved', '發明權證據不足，與運用分開，維持未知。'),
    ('隔離對照', 6, 'unexpected_driving_talent', 24, '/yuzuRecovery/evidence', '意外駕駛天賦撤回，不由駕駛技能恢復。'),
]


def replay():
    with TemporaryDirectory() as temp:
        previous = Path(temp) / 'r05.json'
        previous.write_bytes(subprocess.check_output(
            ['git', 'show', R05 + ':cp49/decisions.json'], cwd=ROOT))
        ledger, rows = effective.load(previous=previous)
        require(len(effective.read_overlay(previous)) == 158 and
                sum(len(r['history']) for r in rows.values()) == 159, 'overlay count')
    require(subprocess.check_output(['git', 'hash-object', 'cp49/decisions.json'],
                                    cwd=ROOT, text=True).strip() == R06, 'expected R06')
    return ledger, rows


def matrix_context(data, raw, ids, ref):
    with (ROOT / 'cp48/matrix.csv').open(encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream))
    result = {}
    for cid in sorted(ids):
        char, = [r for r in data['L2'] if r['id'] == cid]
        require(char in raw['L2'], cid)
        context = {}
        for dim, tag in [('p', 'skill'), ('a', 'showcase')]:
            trait, = [t for t in char['traits'] if (t['dimension'], t['tag']) == (dim, tag)]
            row, = [r for r in rows if (int(r['id']), r['dimension'], r['tag']) == (cid, dim, tag)]
            require(row['name'] == char['name'] and row['state'] == trait['state'], row)
            for field in ('baseline', 'candidate'):
                value = float(row[field]) if row[field] else None
                require(value == trait[field + 'Value'], row)
            history = [dict(ref(h['cp'], h['path']), previous=h['old'], value=h['value'])
                       for h in trait['history']]
            require(row['source_cp'] == ','.join(str(h['cp']) for h in history), row)
            context[tag] = dict(dimension=dim, baseline=trait['baselineValue'],
                                candidate=trait['candidateValue'], state=trait['state'], history=history)
        result[str(cid)] = dict(name=char['name'], L2=context)
    return result


def build():
    view = load()
    ledger, states = replay()
    data = view['candidate']
    raw = json.loads((ROOT / 'cp48/candidate.json').read_bytes())
    docs = {x['cp']: x['original'] for x in data['dispositions']}
    files = {x['cp']: x['path'] for x in view['manifest']['sources']}

    def ref(cp, path):
        value = pointer(docs[cp], path)
        return dict(cp=cp, file=files[cp], pointer=path, original=value)

    chars = matrix_context(data, raw, {row[1] for row in SAMPLE}, ref)
    issues = {}

    def issue(uid, cid):
        state = states[uid]
        parent = ledger['issues'][state['itemId']]
        child = ledger['children'].get(uid)
        require(cid in parent['characterIds'] and (not child or child['characterId'] == cid), uid)
        record = child or parent['source']
        issues[uid] = dict(itemId=state['itemId'], source=ref(record['cp'], record['pointer']),
                           effectiveStatus=state['effectiveStatus'], remaining=state['remaining'],
                           permanentRestriction=state['permanentRestriction'],
                           relatedIds=state['relatedIds'],
                           eventIds=[h['eventId'] for h in state['history']])
        return uid

    # Matrix issue IDs describe broad traits, not claims about a specific L3.
    for cid, char in chars.items():
        for tag, trait in char['L2'].items():
            matches = [uid for uid, x in ledger['children'].items()
                       if (x['characterId'], x['dimension'], x['tag']) ==
                       (int(cid), trait['dimension'], tag) and x['field'] != 'details']
            trait['issueIds'] = [issue(uid, int(cid)) for uid in sorted(matches)]

    records = {x['detailId']: x for x in view['review']['records']}
    details = {x['detailId']: x for x in data['L3']}
    samples = []
    for axis, cid, tag, cp, path, note in SAMPLE:
        atom, = [x for x in details.values() if x['characterId'] == cid and
                 x['tag'] == tag and x['detailId'] in records]
        key = atom['detailId']
        review = records[key]
        require(not atom['scoring'] and not review['formalMappingEligible'], key)
        history = []
        step = atom
        while True:
            require(step in raw['L3'] and (step['characterId'], step['tag']) == (cid, tag), key)
            history.append(dict(ref(step['sourceCP'], origin(step)), detailId=step['detailId'],
                                state=step['state'], value=step['value'],
                                supersededBy=step.get('supersededBy')))
            if 'supersedes' not in step:
                break
            prior = details[step['supersedes']]
            require(prior['supersededBy'] == step['detailId'], key)
            step = prior
        evidence = [dict(ref(cp, path), layer='context', contextOnly=True)]
        if tag == 'tank_role_skill':
            evidence.append(dict(ref(22, '/details/8'), layer='context', contextOnly=True))
        mixed = view['index']['mixedIndex'].get(key)
        for link in mixed['references'] if mixed else []:
            source = ref(link['cp'], link['pointer'])
            require(source['original'] == link['original'], key)
            evidence.append(dict(source, layer=link['layer'], contextOnly=link['contextOnly']))
        direct = [issue(uid, cid) for uid, x in ledger['children'].items()
                  if x['field'] == 'details' and (x['characterId'], x['tag']) == (cid, tag)]
        context = [issue(f'item/CP15/rows/{cid}', cid)]
        if cid == 36:
            context.append(issue('item/CP31/holds/3', cid))
        # Suggestions concern comparison questions only, never individual issue dispatch.
        suggestion = {'知識': 'CP49B', '專業能力': 'CP49B', '展演高光': 'CP49E'}.get(axis)
        samples.append(dict(axis=axis, characterId=cid, name=chars[str(cid)]['name'],
                            layer='L3', dimension=atom['dimension'], detailId=key, tag=tag,
                            baseline=None, candidate=atom['value'], state=atom['state'],
                            scope=review['attributionScope'], evidenceStatus=review['evidenceStatus'],
                            reviewStatus=review['reviewStatus'], isolation=review.get('isolationReview'),
                            history=history[::-1], evidence=evidence, directIssueIds=direct,
                            contextIssueIds=context, limitation=mixed['limitation'] if mixed else None,
                            reviewNote=note, suggestedStage=suggestion))

    require(view['index']['producer']['decisions'][3]['detailId'] ==
            next(s['detailId'] for s in samples if s['tag'] == 'tactical_innovation'),
            'producer decision mismatch')
    decisions = (ROOT / 'DECISION_LOG.md').read_text()
    require(all('## D-20261216-' + n in decisions for n in ('05', '06', '07')), 'decisions')
    return dict(base=BASE, trustedPrevious=R05, overlayBlob=R06, adopted=False,
                formalMappingEligible=False, dispatch=False,
                policy='L3 無獨立基準；L2 僅並列同角色脈絡。候選及分組不計分、不映射、不派工。',
                directions=dict(source='DECISION_LOG.md D-20261216-05/06/07',
                                producerDecision=view['index']['producer']['decisions'][3],
                                inherited=[x for x in ledger['inheritance']
                                           if x['id'] in ('constraint/3', 'constraint/6')],
                                rules=[ref(24, '/constraints/2'), ref(17, '/erwin/note'),
                                       ref(32, '/rosehip/rules/0')]),
                characters=chars, issues=issues, samples=samples)


def table(doc):
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, lineterminator='\n')
    fields = ['axis', 'characterId', 'name', 'layer', 'dimension', 'detailId', 'tag',
              'baseline', 'candidate', 'state', 'scope', 'evidenceStatus']
    writer.writerow(fields + [f'L2_{tag}_{key}' for tag in ('skill', 'showcase')
                              for key in ('dimension', 'baseline', 'candidate', 'state')] +
                    ['sourceHistory', 'evidenceRefs', 'directIssues', 'contextIssues',
                     'L2ContextIssues', 'permanentRestriction', 'reviewNote', 'suggestedStage'])
    for s in doc['samples']:
        def statuses(ids):
            return ' | '.join(uid + '=' + (doc['issues'][uid]['effectiveStatus'] or '未裁定')
                              for uid in ids)
        traits = doc['characters'][str(s['characterId'])]['L2']
        writer.writerow([s[f] for f in fields] +
                        [traits[tag][k] for tag in ('skill', 'showcase')
                         for k in ('dimension', 'baseline', 'candidate', 'state')] +
                        [' → '.join(f"CP{x['cp']}{x['pointer']}" for x in s['history']),
                         ' | '.join(f"CP{x['cp']}{x['pointer']}" for x in s['evidence']),
                         statuses(s['directIssueIds']), statuses(s['contextIssueIds']),
                         statuses(traits['skill']['issueIds'] + traits['showcase']['issueIds']),
                         ' | '.join(doc['issues'][i]['permanentRestriction'] for i in
                                    s['contextIssueIds'] if doc['issues'][i]['permanentRestriction']),
                         s['reviewNote'], s['suggestedStage']])
    return stream.getvalue()


if __name__ == '__main__':
    if sys.argv[1:] not in (['csv'], ['json']):
        sys.exit('Usage: horizontal_pilot.py csv|json')
    result = build()
    print(table(result) if sys.argv[1] == 'csv' else
          json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + '\n', end='')
