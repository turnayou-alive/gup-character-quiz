"""CP49A-02 read-only export. Run with full Git history for pilot.replay()."""
import csv
import io
import json
import sys
from collections import Counter, defaultdict

if __package__:
    from . import horizontal_pilot as pilot
else:
    import horizontal_pilot as pilot
from audit import context, origin, pointer, require

ROOT = pilot.ROOT
BASE = '6f217fda44e4ebe4af702bbab9fc863289ae9124'
# Topic guards for restrictions without character IDs. UI rules stay global.
TOPICS = {
    'item/CP31/holds/5': {'admiration_for_senior', 'admiration_for_captain', 'giri'},
    'item/CP38/holds/1': {'loyal', 'devotion_to_specific_person', 'giri'},
    'item/CP38/holds/2': {'showcase', 'high_speed_tactical_highlight', 'reconnaissance_contribution'},
    'item/CP39/holds/3': {'maternal_personality', 'maternal_candidate', 'maternal_care_toward_katyusha'},
    'item/CP41/holds/3': {'maternal_personality', 'maternal_candidate', 'maternal_care_toward_katyusha'},
}
BIAS = '記錄密度反映資料覆蓋，不能推論角色魅力、證據強度或缺項為零。'


def read(name):
    return json.loads((ROOT / name).read_bytes())


class Sources:
    """One source per original file and pointer, with distinct uses on each record."""
    def __init__(self, view):
        self.files = {r['cp']: r['path'] for r in view['manifest']['sources']}
        self.files['producer-04'] = 'cp48/producer-04.json'
        self.docs = {r['cp']: r['original'] for r in view['candidate']['dispositions']}
        self.docs['producer-04'] = view['index']['producer']
        self.index = {}

    def add(self, cp, path):
        file = self.files.get(cp, cp)
        key = file + '#' + path
        if key not in self.index:
            if cp not in self.docs:
                self.docs[cp] = read(file)
            self.index[key] = dict(file=file, pointer=path, original=pointer(self.docs[cp], path))
        return key

    def attach(self, row, cp, path, role, contextual=False):
        key = self.add(cp, path)
        use = dict(source=key, role=role, contextOnly=contextual)
        if use not in row['uses']:
            row['uses'].append(use)
        return key

    def trace(self, row, cp, path, role):
        key = self.attach(row, cp, path, role)
        for enclosing in context(self.docs[cp], path):
            self.attach(row, cp, enclosing, 'sourceContext', True)
        return key


def issue_index(ledger, states, sources):
    issues, children, parents = {}, defaultdict(list), defaultdict(list)
    for uid, state in states.items():
        child = ledger['children'].get(uid)
        parent = ledger['issues'][state['itemId']]
        rec = child or parent['source']
        src = sources.add(rec['cp'], rec['pointer'])
        ids = [child['characterId']] if child else parent['characterIds']
        issues[uid] = dict(itemId=state['itemId'], characterIds=ids, source=src,
                           effectiveStatus=state['effectiveStatus'], remaining=state['remaining'],
                           permanentRestriction=state['permanentRestriction'],
                           eventIds=[x['eventId'] for x in state['history']],
                           relatedIds=state['relatedIds'])
        if child:
            layer = 'L3' if child['field'] == 'details' else 'L2'
            children[layer, *ids, child['dimension'], child['tag']].append(uid)
        else:
            for cid in ids:
                parents[cid].append(uid)
    return issues, children, parents


def l2_rows(data, raw, sources):
    with (ROOT / 'cp48/matrix.csv').open(encoding='utf-8-sig', newline='') as stream:
        matrix = list(csv.DictReader(stream))
    lookup = {(int(m['id']), m['dimension'], m['tag']): m for m in matrix}
    require(len(matrix) == len(lookup) == 1363, 'matrix keys')
    people = {person['id']: (i, person) for i, person in enumerate(data['L1']['db']['characters'])}
    for pos, char in enumerate(data['L2']):
        cid = char['id']
        person_no, person = people[cid]
        require(char['traits'] == raw['L2'][pos]['traits'], cid)
        for j, t in enumerate(char['traits']):
            dim, tag = t['dimension'], t['tag']
            m = lookup.pop((cid, dim, tag))
            require(m['name'] == char['name'] and m['state'] == t['state']
                    and m['source_cp'] == ','.join(str(x['cp']) for x in t['history']), m)
            for k in ('baseline', 'candidate'):
                require((float(m[k]) if m[k] else None) == t[k+'Value'], m)
            row = dict(id=f'L2/{cid}/{dim}/{tag}', characterId=cid, layer='L2', dimension=dim,
                       tag=tag, baseline=t['baselineValue'], candidate=t['candidateValue'],
                       state=t['state'], scope=None, evidenceStatus=None, history=[], uses=[],
                       limitation='矩陣鍵不證明個人歸屬', candidatePath=f'/L2/{pos}/traits/{j}')
            require(person['fuzzy'][dim].get(tag) == t['baselineValue'], m)
            row['baselinePath'] = (f"/L1/db/characters/{person_no}"
                                   f"/fuzzy/{dim}/{tag}" if t['baselineValue'] is not None else None)
            sources.attach(row, 'cp48/candidate.json', f'/L1/db/characters/{person_no}/evidence',
                           'baselineCharacterContext', True)
            current = t['baselineValue']
            for h in t['history']:
                key = sources.trace(row, h['cp'], h['path'], 'revision')
                original = sources.index[key]['original']
                value = original.get('value') if isinstance(original, dict) else original
                require(current == h['old'] and value == h['value'], key)
                row['history'].append(dict(source=key, previous=current, value=value))
                current = value
            require(current == row['candidate'], row['id'])
            yield row
    require(not lookup, 'unmatched matrix')


def l3_rows(view, raw, sources):
    data, review = view['candidate'], view['review']
    records = {r['detailId']: r for r in review['records']}
    for i, x in enumerate(data['L3']):
        uid = x['detailId']
        require(raw['L3'][i].items() <= x.items(), uid)
        rec = records.pop(uid, None)
        require(bool(rec) == ('supersededBy' not in x), uid)
        mixed = view['index']['mixedIndex'].get(uid, {})
        row = dict(id=uid, layer='L3', characterId=x['characterId'], crewIds=x['crewIds'],
                   tag=x['tag'], dimension=x['dimension'], baseline=None, candidate=x['value'],
                   state=x['state'], scope=rec['attributionScope'] if rec else None,
                   originalScope=x['scope'], sourceCP=x['sourceCP'], review=rec, candidatePath=f'/L3/{i}', uses=[],
                   evidenceStatus=rec['evidenceStatus'] if rec else None,
                   limitation=mixed.get('limitation'), supersedes=x.get('supersedes'),
                   supersededBy=x.get('supersededBy'))
        sources.trace(row, x['sourceCP'], origin(x), 'atomicRecord')
        for link in mixed.get('references', []):
            key = sources.attach(row, link['cp'], link['pointer'], link['layer'], link['contextOnly'])
            require(sources.index[key]['original'] == link['original'], key)
        if x['sourceCP'] == 45 and x['sourcePath'].startswith('/prior_user_calibration/'):
            sources.attach(row, 45, '/prior_user_calibration/note', 'sharedCalibration', True)
        if 'acceptance' in x:
            row['limitation'] = '接受候選，不獨立計分。車組風險不證明個人下令。'
            row['acceptance'] = x['acceptance']
            sources.attach(row, *x['acceptance']['source'], 'candidateAcceptance')
        if rec:
            for source in rec.get('isolationReview', {}).get('sourceIds', []):
                sources.attach(row, 'cp48/review-03c.json', '/sources/references/'+source, 'profile')
            if 'producerDecision04' in rec:
                decisions = view['index']['producer']['decisions']
                pos = decisions.index(rec['producerDecision04'])
                sources.attach(row, 'producer-04', f'/decisions/{pos}', 'planningDirection')
            if 'producerReference' in rec:
                sources.attach(row, 'cp48/review-03c.json', '/producerObservation', 'producer')
                row['limitation'] = '限定卡秋莎，禁止外推或展示'
        if x['tag'] == 'reconnaissance_contribution' and x['characterId'] == 40:
            row['limitation'] = 'D-20261216-02 不採未核實偵察。' + row['limitation']
        yield row
    require(not records, 'unmatched reviews')
    for i, x in enumerate(review['supplements']):
        row = dict(id=x['detailId'], layer='L3', characterId=x['characterId'], tag=x['tag'],
                   dimension=None, baseline=None, candidate=x['value'], state=x['state'],
                   scope=x['attributionScope'], review=x, evidenceStatus=x['evidenceStatus'],
                   limitation='補充未賦值，提案隔離', uses=[])
        sources.attach(row, 'cp48/review-03c.json', f'/supplements/{i}', 'supplement')
        sources.attach(row, 'producer-04', f'/decisions/0/existingSupplementProposals/{i}',
                       'proposalOnly', True)
        for source in x['sourceIds']:
            sources.attach(row, 'cp48/review-03c.json', '/sources/references/'+source, 'reference')
        yield row


def applicability(row):
    if row.get('supersededBy'):
        return 'historical'
    if row['state'] not in ('baseline', 'candidate') or row['candidate'] is None:
        return 'isolated'
    if row['layer'] == 'L3' and row['scope'] != 'individual':
        return 'scope_review'
    return 'same_key'


def build():
    ledger, states = pilot.replay()
    view = pilot.load()
    data, raw = view['candidate'], read('cp48/candidate.json')
    src = Sources(view)
    issues, children, parents = issue_index(ledger, states, src)
    rules = {k: dict(text=issues[k]['permanentRestriction'], characterIds=issues[k]['characterIds'],
                     appliesBy=('characterContext' if issues[k]['characterIds'] else
                                'topicContext' if k in TOPICS else 'globalPolicy'), rows=[])
             for k in ledger['routes']['permanent']}
    require(len(rules) == 27 and all(x['text'] for x in rules.values()), 'permanent rules')
    people = {}
    for i, person in enumerate(data['L1']['db']['characters']):
        cid = person['id']
        people[str(cid)] = dict(name=person['name'], school=person['school'],
                                source=f'/L1/db/characters/{i}', evidence=person['evidence'])
    require(len(people) == len(data['L2']) == 65, 'characters')
    for char in data['L2']:
        person = people[str(char['id'])]
        require(char['name'] == person['name'], char['id'])
        if 'roleCorrection' in char:
            person['roleCorrection'] = char['roleCorrection']
    samples = read('cp49/CP49A-01-pilot.json')['samples']
    pilot_rows = {s['detailId']: s for s in samples}
    rows = {}
    for row in [*l2_rows(data, raw, src), *l3_rows(view, raw, src)]:
        uid, cid = row['id'], row['characterId']
        require(uid not in rows, uid)
        rows[uid] = row
        ids = [cid] if cid is not None else row['crewIds']
        row['members'] = ids
        row['name'] = '、'.join(people[str(i)]['name'] for i in ids)
        key = row['layer'], cid, row['dimension'], row['tag']
        direct = list(children[key])
        if row.get('supersededBy'):
            direct = [k for k in direct if ledger['children'][k]['cp'] == row['sourceCP']]
        for i in ids:
            for k in parents[i]:
                tags = ledger['issues'][k].get('sourceTags', [])
                if ((row['tag'] in tags and (row['layer'] == 'L2' or
                                             k == 'item/CP45/prior_user_calibration'))
                        or f"{row['dimension']}_{row['tag']}" in tags):
                    direct.append(k)
        row['direct'] = sorted(set(direct))
        row['context'] = sorted({k for i in ids for k in parents[i]} - set(direct))
        row['rules'] = []
        for k, rule in rules.items():
            if (k in row['context'] or k in direct or row['tag'] in TOPICS.get(k, ())):
                rule['rows'].append(uid)
                row['rules'].append(k)
        row['applicability'] = applicability(row)
        if row.get('review') and row['review'].get('relationshipNote'):
            row['limitation'] = ' '.join(filter(None, [row['limitation'], row['review']['relationshipNote']]))
        if row.get('review'):
            for ref in row['review'].get('sourceReferences', []):
                src.attach(row, ref['cp'], ref['pointer'], 'scopeReview')
        if uid in pilot_rows:
            sample = pilot_rows[uid]
            row['pilot'] = dict(axis=sample['axis'], reviewNote=sample['reviewNote'],
                                limitation=sample['limitation'], contextIssueIds=sample['contextIssueIds'],
                                directIssueIds=sample['directIssueIds'])
            for ref in sample['evidence']:
                src.attach(row, ref['cp'], ref['pointer'], ref['layer'], ref['contextOnly'])
    for row in rows.values():
        if row['layer'] == 'L3':
            chain = [row['id']]
            while rows[chain[0]].get('supersedes'):
                prior = rows[chain[0]]['supersedes']
                require(prior not in chain and rows[prior]['supersededBy'] == chain[0], prior)
                chain.insert(0, prior)
            row['history'] = chain
            row['lineageIssues'] = sorted({k for i in chain[:-1] for k in rows[i]['direct']})
    require(len(rows) == 1363 + 275 + 6 and pilot_rows.keys() <= rows.keys(), 'coverage')
    for uid, rule in rules.items():
        require(rule['rows'] or rule['appliesBy'] == 'globalPolicy', uid)
    return dict(base=BASE, previous=pilot.R05, overlay=pilot.R06, adopted=False, dispatch=False,
                formalMappingEligible=False, densityWarning=BIAS, L1=data['L1']['source'],
                people=people, rows=rows, issues=issues, rules=rules, sources=src.index,
                groups=view['review']['groups'], L4=data['L4'], L5=data['L5'],
                dictionary=data['L1']['db']['traits'], additions=data['candidateDictionary'],
                inherited=ledger['inheritance'], decisionLog='DECISION_LOG.md',
                guardrails=['D-02 安丘比未核實偵察不採用', 'D-06 動畫範圍已定，CP44 只待核個人演出',
                            'D-07 凍結持續。查閱分組不計分、不派工。'],
                inventoryFlags={k: ledger['review'][k] for k in ('evidenceGaps', 'riskFlags')})


def feature(row):
    return '/'.join((row['layer'], row['dimension'] or '-', row['tag']))


def table(doc):
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(['featureKey', 'characterId', 'name', 'layer', 'dimension', 'tag', 'originalId',
                     'baseline', 'candidate', 'scope', 'limits', 'permanentContext', 'state',
                     'applicability', 'evidenceStatus', 'originalScope', 'crewIds', 'directStatus',
                     'contextStatus', 'priorIssues', 'ruleIds', 'globalRuleIds', 'supersededBy',
                     'sourceRefs', 'topicOnly'])
    global_ids = [k for k, x in doc['rules'].items() if x['appliesBy'] == 'globalPolicy']

    def status(ids):
        return ' | '.join(k + '=' + (doc['issues'][k]['effectiveStatus'] or '未裁定') for k in ids)

    for row in sorted(doc['rows'].values(), key=lambda x: (feature(x), x['members'], x['id'])):
        scope = row['scope'] or ('未裁定歷史列' if row['layer'] == 'L3' else '未指定')
        limits = [row['limitation'], row.get('pilot', {}).get('reviewNote')]
        if row['applicability'] == 'historical':
            limits.insert(0, '後續已取代，僅供追溯')
        if row['applicability'] == 'isolated':
            limits.insert(0, '隔離，不參與比較')
        if row['scope'] == 'mixed' and not row['limitation']:
            limits.insert(0, '混合證據未能分層')
        if 'item/CP44/pending_evidence/0' in row['rules']:
            limits.append('D-06 作品範圍已定，僅核個人演出')
        writer.writerow([feature(row), row['characterId'], row['name'], row['layer'],
                         row['dimension'], row['tag'], row['id'], row['baseline'], row['candidate'],
                         scope, ' | '.join(filter(None, limits)),
                         ' | '.join(doc['rules'][k]['text'] for k in row['rules']),
                         row['state'], row['applicability'], row['evidenceStatus'],
                         row.get('originalScope'), ' '.join(map(str, row.get('crewIds') or [])),
                         status(row['direct']), status(row['context']), status(row.get('lineageIssues', [])),
                         ' '.join(row['rules']), ' '.join(global_ids), row.get('supersededBy'),
                         ' | '.join(dict.fromkeys(u['source'] for u in row['uses'] if not u['contextOnly']))
                         or 'cp48/candidate.json#' + row['candidatePath'], row.get('pilot', {}).get('axis')])
    return stream.getvalue()


# Cross-layer cues for editorial inspection, never feature aliases or scoring links.
THEMES = {
    '技能與專長': ('skill', 'driving_skill tank_role_skill gunnery_skill tactical_application data_collection_analysis'),
    '高光與參與': ('showcase', 'reconnaissance solo_reconnaissance high_speed_tactical_highlight reconnaissance_contribution'),
    '母性與照顧': ('caretaking', 'maternal_care_toward_katyusha specific_captain_doting maternal_candidate'),
    '外型不可雙計': ('mature', 'older_sister_appearance'),
    '公平與情境': ('fairplay', 'fairness_despite_cost principled_highlight'),
    '成長與團隊': ('growth', 'crew_growth catalyst_for_team_growth leadership_development'),
    '日常互動': ('chemistry', 'crew_daily_chemistry group_bond bickering_chemistry'),
}


def queue(doc):
    rows = doc['rows']
    hints = {}
    groups, by_person, revisions = defaultdict(list), defaultdict(list), defaultdict(list)
    counts = {cid: dict(L2=0, L3=0, isolated=0) for cid in doc['people']}
    for uid, x in rows.items():
        if x['applicability'] == 'historical':
            continue
        if x['characterId'] is not None:
            cid = x['characterId']
            by_person[cid].append(uid)
            counts[str(cid)][x['layer']] += 1
            counts[str(cid)]['isolated'] += int(x['applicability'] == 'isolated')
        if x['applicability'] == 'same_key':
            groups[feature(x)].append(uid)
        if x['layer'] == 'L2':
            for h in x['history']:
                revisions[h['source']].append(uid)

    def add(kind, category, key, ids, reason, stage, **data):
        code = kind + '/' + key
        require(code not in hints, code)
        ids = sorted(set(ids))
        members = sorted({i for uid in ids for i in rows[uid]['members']})
        hints[code] = dict(category=category, rowIds=ids, characterIds=members,
                           reason=reason, suggestedStage=stage, **data)

    for key, ids in groups.items():
        hist = Counter(rows[i]['candidate'] for i in ids)
        add('distribution', 'descriptive', key, ids, '同層同維度同標籤，僅描述現有可比列，不推估缺項。',
            'CP49A', histogram=[dict(value=k, count=v) for k, v in sorted(hist.items())])
        if len(ids) > 1 and len(hist) == 1:
            add('flat', 'possible', key, ids, '已記錄者候選全同，該數值無法區分這些角色；不判定應改分。', 'CP49B')
        if key.startswith('L2/'):
            changed = [i for i in ids if rows[i]['baseline'] != rows[i]['candidate']]
            if changed:
                add('difference', 'descriptive', key, changed, '候選與基準不同，缺鍵新增與既有值變動分列。',
                    'CP49B', added=[i for i in changed if rows[i]['baseline'] is None],
                    revised=[i for i in changed if rows[i]['baseline'] is not None])

    for cid, ids in by_person.items():
        for theme, (broad, tags) in THEMES.items():
            parent = [i for i in ids if rows[i]['layer'] == 'L2' and rows[i]['tag'] == broad]
            details = [i for i in ids if rows[i]['layer'] == 'L3' and rows[i]['tag'] in tags.split()]
            if parent and details:
                add('overlap', 'possible', f'{cid}/{theme}', parent + details,
                    '跨層主題並列，檢查是否重述同一魅力。不得合算或直接排名，既有永久限制優先。',
                    'CP49G', comparison='topic_only')
        for kind, subset, reason in [
                ('scope', [i for i in ids if rows[i]['applicability'] == 'scope_review'],
                 '非單人獨立證據，保留共享、對象、方向與不可拆分界線。'),
                ('isolation', [i for i in ids if rows[i]['applicability'] == 'isolated'
                  and rows[i]['evidenceStatus'] not in ('insufficient_evidence', 'profile_description_conflict')],
                 '保留未知、未賦值、撤回、假設或已取代。描述衝突依既有方向，不推論成長。')]:
            if subset:
                add(kind, 'known', str(cid), subset, reason, 'CP49F',
                    evidence={i: rows[i]['evidenceStatus'] for i in subset})
    for uid, row in rows.items():
        if row['evidenceStatus'] in ('insufficient_evidence', 'profile_description_conflict'):
            reason = ('TV 與最終章描述不同，沿用溫和優先，短氣隔離，不推論成長。'
                      if row['evidenceStatus'] == 'profile_description_conflict'
                      else '證據不足，保留未知，不從相鄰特徵推論。')
            add('evidence', 'known', uid, [uid], reason, 'CP49F')
        if row['characterId'] is None and not row.get('supersededBy'):
            add('crew', 'known', uid, [uid], '共用車組原件僅列一次，不拆成人員各自的功績。', 'CP49F')
    for key, ids in revisions.items():
        if len(ids) > 1:
            add('sharedRevision', 'possible', key, ids,
                '多筆修訂共用同一來源位置，核對共享範圍，勿計為獨立佐證。', 'CP49A', source=key)
    for uid, row in rows.items():
        if row['layer'] == 'L2':
            values = [h['value'] for h in row['history']]
            if len(values) != len(set(values)):
                add('repeatedValue', 'possible', uid, [uid],
                    '歷次修訂重現同值，查閱修訂鏈以區分沿用與新證據；不認定為重複採值。', 'CP49A')
    for uid, rule in doc['rules'].items():
        add('restriction', 'known', uid, rule['rows'], rule['text'], 'CP49A',
            issueId=uid, scope=rule['appliesBy'], source=doc['issues'][uid]['source'])
    for key, ids in doc['inventoryFlags'].items():
        flagged = set(ids)
        links = [uid for uid, row in rows.items() if flagged.intersection(row['direct'])]
        add('inventory', 'known', key, links, '沿用缺口或風險索引，保留原 ID；已取代只查後繼，勿重派。',
            'CP49F', issueIds=ids)
    add('coverage', 'descriptive', 'density', [i for ids in by_person.values() for i in ids],
        BIAS + '只計具角色 ID 的現行列，含隔離與補充，車組另列。', 'CP49A', counts=counts)
    return dict(base=BASE, dispatch=False, index='CP49A-02-index.json',
                sourcePath='rowIds → rows[id] → uses[].source → sources[source]；candidatePath 指 cp48/candidate.json',
                policy='同特徵只看 same_key。跨層僅列主題，不排名。已結案限制不重開，建議階段不變更正式路由。',
                densityWarning=BIAS,
                summary=Counter(x['category'] for x in hints.values()), hints=hints)


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def render(format_name):
    doc = build()
    if format_name == 'matrix':
        return table(doc)
    if format_name == 'review-queue':
        doc = queue(doc)
    # One line per indexed entry keeps large exports searchable by original ID.
    sections = []
    for key, value in sorted(doc.items()):
        if isinstance(value, dict):
            body = ',\n'.join(encode(k) + ':' + encode(v) for k, v in sorted(value.items()))
            sections.append(encode(key) + ':{\n' + body + '\n}')
        else:
            sections.append(encode(key) + ':' + encode(value))
    return '{\n' + ',\n'.join(sections) + '\n}\n'


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('matrix', 'index', 'review-queue'):
        sys.exit('Usage: horizontal_matrix.py matrix|index|review-queue')
    sys.stdout.buffer.write(render(sys.argv[1]).encode('utf-8'))
