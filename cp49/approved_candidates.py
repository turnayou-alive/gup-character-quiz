"""CP49A-04 read-only candidate view. Run with csv or json and full Git history."""
import hashlib
import json
import sys

if __package__:
    from . import effective, reconcile_latest as prior
else:
    import effective
    import reconcile_latest as prior

from audit import require

ROOT = prior.ROOT
BASE = 'cdb4857cbe1dae26b788390c06fba35ca001c5a3'
TASK = 'cp49/CP49A-04.md'
DECISIONS = 'cp49/CP49A-03-DECISIONS.json'
SOURCE = 'cp49/CP49A-03-reconciliation.json'
BLOBS = {
    TASK: 'ae60552239031c9ebb54d93045c9aae55a703035',
    DECISIONS: '097ef3d4e163266a465875c6792b0fdd2bc6e805',
    SOURCE: '93729b3c1d5e6ee8bcb7b0614e9012f43d3798f4',
}


def pinned(path):
    raw = (ROOT / path).read_bytes()
    blob = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
    require(blob == BLOBS[path], 'unexpected Git blob: ' + path)
    return raw


def validate(doc, batch):
    """Validate the entire batch before changing any derived row."""
    require(batch['baseCommit'] == '1c925c212ecef912d565a2cdab438ae3237d1ee6'
            and batch['sourceBlob'] == BLOBS[SOURCE], 'decision base')
    policy = batch['policy']
    require(batch['kind'] == 'producer_approved_candidate_decisions'
            and effective.text(batch['producerApproval']['quote'])
            and policy['integrationAuthorizationRequired'] is True
            and policy['historyImmutable'] is True
            and all(policy[k] is False for k in ('applyToCandidateMatrix', 'formalMappingEligible',
                                                 'scoring', 'dispatch')), 'authority')
    decisions = batch['decisions']
    require(len(decisions) == policy['approvedCount'] == 8, 'batch size')
    require(len({x['decisionId'] for x in decisions}) == 8, 'duplicate decision')
    require(len({x['originalId'] for x in decisions}) == 8, 'duplicate target')
    require({x['originalId'] for x in decisions} == set(doc['groups']['C']), 'target set')
    cache = {(ROOT / SOURCE).resolve(): doc}
    for x in decisions:
        uid = x['originalId']
        row = doc['rows'][uid]
        require(x['authority'] == 'producer_approved_candidate' and
                x['status'] == 'approved_pending_integration' and
                all(effective.text(x[k]) for k in ('reason', 'restriction')), 'authority ' + uid)
        value = x['approvedCandidate']
        require(type(value) in (int, float) and 0 <= value <= 1, 'value ' + uid)
        require(row['id'] == uid and row['category'] == 'C' and row['successor'] is None
                and all(x[k] == row[k] for k in ('characterId', 'members', 'layer', 'scope',
                                                 'tag', 'targets')), 'identity or scope ' + uid)
        previous = {k: row[k] for k in ('baseline', 'recorded', 'effective', 'proposedValue', 'category')}
        require(prior.matrix.encode(x['previous']) == prior.matrix.encode(previous)
                and x['previousHistory'] == row['chain'] and x['previousLimitation'] == row['limitation']
                and x['permanentRuleIds'] == row['rules'], 'previous record ' + uid)
        ref = SOURCE + '#/rows/' + uid.replace('~', '~0').replace('/', '~1')
        refs = {ref, row['source'], *row['decisionRefs'], *(h['source'] for h in row['chain'])}
        require(set(x['sourceRefs']) == refs, 'source set ' + uid)
        for link in refs:
            file, path = link.split('#', 1)  # proposal IDs themselves contain '#'
            target = dict(quote='## ' + path.upper()) if file.endswith('.md') else dict(pointer=path)
            effective.resolve(dict(file=file, **target), cache)


def build():
    # The pinned 04 task grants view-only integration of the earlier pending file.
    pinned(TASK)
    batch = json.loads(pinned(DECISIONS), object_pairs_hook=effective.distinct)
    doc = prior.build()
    require(prior.render(doc).encode() == pinned(SOURCE), '03 index drift')
    require(prior.table(doc).encode() == (ROOT / 'cp49/CP49A-03-effective.csv').read_bytes(),
            '03 CSV drift')
    validate(doc, batch)
    doc['integration'] = dict(base=BASE, blobs=BLOBS, approval=DECISIONS+'#/producerApproval',
                              candidateViewOnly=True, scoring=False, integratedIds={})
    for i, x in enumerate(batch['decisions']):
        uid = x['originalId']
        row = doc['rows'][uid]
        link = DECISIONS + '#/decisions/' + str(i)
        doc['integration']['integratedIds'][x['decisionId']] = uid
        row['chain'].append(dict(action='approve_candidate', source=link, decisionId=x['decisionId'],
                                 previous=row['effective'], previousRecord=x['previous'],
                                 priorProposalAuthority=row['proposalAuthority'], priorState=row['state'],
                                 priorQuestion=row['question'], priorAuthority=row['authority'],
                                 value=x['approvedCandidate'], basis=x['reason'],
                                 restriction=x['restriction'], context=x['sourceRefs']))
        row['decisionRefs'].extend([link, DECISIONS+'#/producerApproval'])
        row.update(category='A', state='approved_candidate', authority=x['authority'],
                   effective=x['approvedCandidate'], proposedValue=None, proposalAuthority=None,
                   question=None, limitation=row['limitation'] + ' ' + x['restriction'],
                   comparison='scope_review' if x['scope'] in ('crew', 'directed') else 'same_key')
    doc['groups'] = {c: sorted(k for k, row in doc['rows'].items() if row['category'] == c)
                     for c in 'ABCDE'}
    doc['counts'] = {c: len(ids) for c, ids in doc['groups'].items()}
    require(doc['counts'] == dict(A=1580, B=43, C=0, D=0, E=24), 'category totals')
    return doc


if __name__ == '__main__':
    if sys.argv[1:] not in (['csv'], ['json']):
        sys.exit('usage: python3 cp49/approved_candidates.py csv|json')
    sys.stdout.write((prior.table if sys.argv[1] == 'csv' else prior.render)(build()))
