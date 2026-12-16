"""CP49-00 read-only index. Run with Python 3.10+ and -B."""
import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'cp48'))
from final_review import load
from audit import pointer, require

BASE = '407a8f78905a561ba717eab5738ba6e552d56493'
STATES = {'OPEN', 'RESOLVED', 'SUPERSEDED', 'CALIBRATION', 'DEFERRED', 'EXCLUDED'}
CLOSED = {'RESOLVED', 'SUPERSEDED', 'EXCLUDED'}
ROUTES = {'CP49': 108, 'CP50': 7, 'permanent': 27, 'research': 14}
SPECIAL = {
    'CP36/holds/0': 'CP37 三人統一義氣撤回，不當作零分',
    'CP31/holds/2': '阿薩姆分析與認同弧光分開',
    'CP31/holds/3': '玫瑰果車組操作不能直接歸於個人駕駛',
    'CP31/holds/6': '愛里壽沿用同一 ID',
    'CP39/holds/1': '真穗犧牲 0.4 僅為候選',
    'CP41/holds/0': '福田成長不可外推',
    'CP41/holds/2': '細見外型不證明個人弧光',
    'CP45/prior_user_calibration': '特定寵愛不外推一般母性，嬌小物件假說不計分',
}
# These describe the extent of a historical link, not a new ruling.
LIMITS = {
    'CP39/holds/1': 'sister_context_not_sacrifice',
    'CP41/holds/0': 'Fukuda_49_only',
    'CP41/holds/2': 'appearance_only',
}


def check_transition(before, after, event=None):
    require(before in STATES and after in STATES, 'unknown status')
    if before == after:
        return
    require(event and all(str(event.get(k) or '').strip() for k in
                           ('reason', 'oldBasis', 'newBasis', 'impact', 'authorization')),
            'missing change record')
    if before in CLOSED:
        require(event.get('trigger') in {'new_evidence', 'contradiction', 'test_failure',
                                         'producer_request'}, 'invalid reopening trigger')


def status(basis, suggest=False):
    return dict(initialStatus='OPEN', suggestedStatus='CALIBRATION' if suggest else 'OPEN',
                statusBasis=basis, finalStatus=None)


def features(item, baseline):
    raw = item['quote']
    root = item['pointer']
    for field in ('traits', 'changes', 'details', 'review', 'narrativeReview'):
        for n, entry in enumerate(raw.get(field, [])):
            tag = entry.get('t', entry.get('tag'))
            dim = entry.get('d')
            origin = 'explicit' if dim else 'unspecified'
            if not dim and field != 'details':
                dims = [d for d, values in baseline.items() if tag in values]
                if len(dims) == 1:
                    dim, origin = dims[0], 'unique_L1_match'
            yield field, f'{root}/{field}/{n}', dim, tag, origin, entry
    for dim, values in raw.get('baseline', {}).items():
        for tag, value in sorted(values.items()):
            yield 'baseline', f'{root}/baseline/{dim}/{tag}', dim, tag, 'explicit', {'value': value}


def reference(documents, item, link):
    cp, path = link['cp'], link['pointer']
    obj = pointer(documents[cp], path)
    tag = link.get('tag')
    short = item['id'][5:]
    scope = 'character_context'
    if short.startswith('CP25/holds/'):
        scope = 'general_pending_only'
    elif short in LIMITS:
        scope = LIMITS[short]
    elif path.startswith('/prior_user_calibration/'):
        scope = 'group_calibration_only'
    elif cp == 17:
        scope = 'erwin_alias'
    elif cp == 37 and not tag:
        scope = 'group_rule_only'
    elif tag:
        scope = 'same_character_tag' if link['basis'] == '同角色同標籤修訂' else 'character_revision'
    if 'quote' in link:
        require(link['quote'] == obj, path)
    return dict(cp=cp, pointer=path, tag=tag, basis=link['basis'], scope=scope)


def inheritance(view):
    """Pointers into the unified input. Numeric proposals never become decisions."""
    entries = []
    for n, rule in enumerate(view['index']['producer']['decisions']):
        entries.append(dict(characterIds=rule.get('characterIds') or [rule['characterId']],
                            source=f'/index/producer/decisions/{n}',
                            direction=rule.get('decision', '保留米卡言談及琴聲方向，聲納未核實'),
                            valuesAdopted=False))
    for i, text in [(40, 'CP36 偵察未核實不採用，/7 僅線索、/8 判讀、/9 不支持'),
                    (6, '意外駕駛天賦撤回'), (7, 'responsibility_under_anxiety 撤回'),
                    (32, '義理不重複計分')]:
        entries.append(dict(characterIds=[i], direction=text, valuesAdopted=False,
                            source='DECISION_LOG.md#D-20261216-02' if i == 40
                            else 'cp48/handoffs/CP48-CLOSE.md#驗收'))
    return entries


def build():
    view = load()
    data, index = view['candidate'], view['index']
    docs = {s['cp']: s['original'] for s in data['dispositions']}
    roster = {r['id']: r for r in data['L1']['db']['characters']}
    issues = {}
    specific_tags = defaultdict(list)
    constraints = inheritance(view)
    for n, entry in enumerate(constraints):
        entry['id'] = f'constraint/{n}'

    children = {}
    by_character = {str(i): dict(name=r['name'], itemIds=[], features={}) for i, r in roster.items()}
    by_tag = defaultdict(list)
    last = {}
    for group in view['history']:
        cp = group['cp']
        inventory = group['pointer'] == '/rows'
        for item in group['items']:
            key = item['id']
            rule = index['holdIndex'][key]
            ids = [c['id'] for c in item['characters']]
            require(key not in issues and item['status'] == 'pending', key)
            require(pointer(docs[cp], item['pointer']) == item['quote'], key)
            refs = [reference(docs, item, link) for link in item['laterReferences']]
            routes = rule['stages']
            remaining = rule['unfinished']
            inherited = SPECIAL.get(key[5:])
            if key == 'item/CP25/holds/0':
                inherited = '忍溫和優先，短氣隔離，不推論人格成長'
            suggest = not inventory and 'CP49' in routes and 'research' not in routes and bool(remaining)
            row = dict(itemId=key, kind='inventory' if inventory else 'specific',
                       characterIds=ids, source=rule['source'], historicalStatus=item['status'],
                       coverage=item['coverage'], laterReferences=refs, routes=routes,
                       basisPointer='/index/holdIndex/' + key.replace('/', '~1'),
                       disposition=rule['disposition'], remaining=remaining,
                       permanentRestriction=rule['disposition'] if 'permanent' in routes else None,
                       inheritedConstraint=inherited, childIds=[],
                       **status(rule['basis'], suggest))
            issues[key] = row
            for i in ids:
                by_character[str(i)]['itemIds'].append(key)
            if not inventory:
                # Only structured source keys can enter the feature index.
                raw = item['quote']
                tags = []
                if isinstance(raw, dict) and 'tag' in raw:
                    tags = [raw['tag']]
                elif group['pointer'] == '/retained' and isinstance(raw, dict):
                    for field, value in raw.items():
                        tags.extend(value.keys() if isinstance(value, dict) else [field])
                elif group['pointer'] == '/prior_user_calibration':
                    tags = [t for t in raw if t not in ('bermuda_ids', 'note')]
                row['sourceTags'] = sorted(tags)
                for tag in tags:
                    specific_tags[tag].append(key)
                continue
            i, = ids
            for field, path, dim, tag, origin, entry in features(item, roster[i]['fuzzy']):
                uid = f'CP{cp}{path}'
                require(uid not in children and entry.get('id', i) == i and tag, uid)
                layer = 'detail' if field == 'details' else 'trait'
                signature = i, layer, dim, tag
                links = [n for n, ref in enumerate(refs) if ref['tag'] == tag]
                child = dict(itemId=key, characterId=i, cp=cp, pointer=path, field=field,
                             dimension=dim, dimensionSource=origin, tag=tag,
                             sourceStatus=entry.get('status', entry.get('disposition')),
                             risk=entry.get('risk'), valuePresent='value' in entry,
                             valueIsNull=entry.get('value') is None,
                             sameTagReferenceOrdinals=links, relatedPrior=last.get(signature),
                             **status('inventory_only'))
                children[uid] = child
                row["childIds"].append(uid)
                last[signature] = uid
                by_tag[tag].append(uid)
                by_character[str(i)]['features'].setdefault(tag, []).append(uid)
    routes = {r: [k for k, x in issues.items() if r in x['routes']] for r in ROUTES}
    require({r: len(ids) for r, ids in routes.items()} == ROUTES, 'route mismatch')
    require(len(issues) == 142 and sum(x['kind'] == 'inventory' for x in issues.values()) == 89,
            'issue coverage')
    for i, entry in by_character.items():
        entry['constraintIds'] = [c['id'] for c in constraints if int(i) in c['characterIds']]
        entry['remainingItems'] = [k for k in entry['itemIds'] if issues[k]['remaining']]
    evidence_gaps = [uid for uid, child in children.items()
                     if child['sourceStatus'] in ('requires-specific-personal-evidence',
                                                  'scene-specific evidence pending')]
    for uid in evidence_gaps:
        by_character[str(children[uid]['characterId'])].setdefault('evidenceGaps', []).append(uid)
    proposals = ['/index/CP49/proposalReview/'+name for name in
                 ('newProposals', 'supplementalProposals', 'showcaseReview', 'bermudaReview')]
    return dict(base=BASE, input='cp48/final_review.py load()', stateOwner='理乃',
                inheritance=constraints, unadoptedProposalPointers=proposals, issues=issues, children=children, routes=routes,
                review=dict(evidenceGaps=evidence_gaps,
                            riskFlags=[k for k, x in children.items() if x['risk'] is not None],
                            isolatedDetailIds=[r['detailId'] for r in view['review']['records']
                                               if r['isolationReason']],
                            inherited=[k for k, x in issues.items() if x['inheritedConstraint']],
                            unresolved=[k for k, x in issues.items() if x['remaining']],
                            research=routes['research'], mapping=routes['CP50'],
                            byCharacter=by_character, byTag=by_tag, specificByTag=specific_tags),
                changeLog=[], numericAdoption=False)


def write_ledger(path, ledger):
    # Preserve future dispositions. Never regenerate a fresh OPEN snapshot over a decision.
    if path.exists():
        previous = json.loads(path.read_bytes())
        for section in ('issues', 'children'):
            for key, row in previous[section].items():
                old = row.get('finalStatus') or row['initialStatus']
                new = ledger[section][key]
                check_transition(old, new.get('finalStatus') or new['initialStatus'])
                require(row.get('finalStatus') is None, 'do not overwrite final status')
        require(not previous.get('changeLog'), 'preserve adjudicated ledger; generate separately')
    payload = (json.dumps(ledger, ensure_ascii=False, indent=2, sort_keys=True)+'\n').encode()
    path.write_bytes(payload)
    print(hashlib.sha256(payload).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT / 'ISSUE_LEDGER.json')
    args = parser.parse_args()
    ledger = build()
    write_ledger(args.out, ledger)
    print(len(ledger['issues']), Counter(c['field'] for c in ledger['children'].values()))
