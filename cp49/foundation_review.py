"""Render a read-only review of the fixed R05 snapshot to stdout."""
from collections import Counter
import hashlib
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

if __package__:
    from . import effective
else:
    import effective
from audit import pointer, require

ROOT = effective.ROOT
SNAPSHOT = '29f5cba7e1fdddbcbde228905d476bbbddfc836f963d0d9bdf8c00083a5cd4f7'
DIRECTION = '製作人方向'
REVISION = '候選修訂'
# Historical document wording, not verbatim producer transcripts.
SOURCES = {
    0: (24, '/characters/3/evidence'),
    1: (24, '/characters/0/evidence'),
    2: (24, '/characters/1/evidence'),
    3: (24, '/characters/2/evidence'),
    5: (24, '/characters/4/evidence'),
    6: (24, '/yuzuRecovery/evidence'),
    7: (24, '/characters/5/evidence'),
    33: (31, '/holds/0'),
    46: (40, '/user_feedback/46'),
    58: (45, '/prior_user_calibration/note'),
    60: (46, '/mapping_policy/reveal'),
    63: (40, '/user_feedback/63'),
}
SCOPE = {
    (0, 'sacrifice'): '解讀：資源戰術，勿推定犧牲',
    (1, 'belong'): '方向：無深層歸屬弧光',
    (2, 'recognition'): '方向：接受認同，場景待核',
    (2, 'effort'): '間接：成果較快不證明努力強度',
    (2, 'skill'): '間接：花道描述未裁定通用技能',
    (3, 'skill'): '方向：能力與知識、高光分開',
    (3, 'tank_knowledge'): '方向：知識突出，非核定強度',
    (5, 'sacrifice'): '限制：學園使命分開，見 item/CP22/holds/3',
    (6, 'support'): '方向：幕後行政支援',
    (6, 'skill'): '間接：未裁定通用技能',
    (7, 'duty'): '間接：新職責不突出，非一般責任定論',
    (7, 'recognition'): '方向：個人認同不突出，錄取待核',
    (7, 'sacrifice'): '限制：代行不等於犧牲，見 item/CP22/holds/5',
    (33, 'odd'): '歷史保留：與 reveal 並述，未分別核准',
    (33, 'reveal'): '歷史保留：與 odd 並述，未分別核准',
    (33, 'elegant'): '歷史保留：CP31 記述先前校準',
    (46, 'reveal'): '意見：質疑高值，未指定新值',
    (58, 'mature'): '限制：外型不雙計，見 item/CP45/prior_user_calibration',
    (60, 'reveal'): '暫留：仍待比較',
    (63, 'respect'): '意見：可降低，與知恩分開',
}


def render():
    raw = (ROOT / 'cp49/revision-audit-03.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SNAPSHOT, 'R05 snapshot drift')
    snapshot = json.loads(raw)
    children = snapshot['children']
    # Read the fixed overlay even after later decisions have been appended.
    sha, count = snapshot['revisions'][-1]
    with TemporaryDirectory() as folder:
        path = Path(folder) / 'R05.json'
        path.write_bytes(subprocess.check_output(
            ['git', 'show', sha + ':cp49/decisions.json'], cwd=ROOT))
        ledger, rows = effective.load(path)
    require(set(children) == set(ledger['children']), 'ledger mismatch')
    require(all(rows[i]['effectiveStatus'] == x['effectiveStatus'] for i, x in children.items())
            and sum(len(r['history']) for r in rows.values()) == count == 158, 'requires R05 overlay')
    files = snapshot['sources']
    docs = {int(cp): json.loads((ROOT / path).read_bytes()) for cp, path in files.items()}
    groups = sorted(snapshot['byFeature'].items(), key=lambda g: (int(g[0].split('/')[0]), g[0]))
    require(Counter(i for _, ids in groups for i in ids) == Counter(children.keys()), 'ID coverage')
    for i, r in children.items():
        require(pointer(docs[r['cp']], r['pointer']) == r['original'], i)
        for step in r['chain']:
            require(pointer(docs[step['cp']], step['pointer']) == step['original'], i)

    directions, revisions, flags = [], [], []
    classes = Counter()
    for key, ids in groups:
        candidates, gaps, risks = [], [], []
        for i in ids:
            r = children[i]
            cid = r['characterId']
            kind = r['suggestedReview']
            classes[kind] += 1
            if kind == DIRECTION:
                cp, path = SOURCES[cid]
                quote = pointer(docs[cp], path)
                directions.append(f"|{i}|{r['name']} {r['tag']}|CP{cp} {path}|{quote}|"
                                  f"{SCOPE[cid, r['tag']]}|")
            if kind == REVISION:
                candidates.append(i)
            if 'gaps' in r['priority']:
                gaps.append(i)
            if 'risk' in r['priority']:
                risks.append(i)
        if candidates:
            entry = children[candidates[0]]
            require(all(children[i]['chain'] == entry['chain'] for i in candidates), key)
            chain = ' → '.join(f"CP{h['cp']} {h['pointer']}={json.dumps(h['value'])}"
                               for h in entry['chain'])
            revisions.append(f"|{key}|{', '.join(candidates)}|{chain}|")
        if gaps or risks:
            links = [f"{i} → {snapshot['supersededOnly'][i]}" if i in snapshot['supersededOnly']
                     else i for i in risks]
            flags.append(f"|{key}|{', '.join(gaps)}|{', '.join(links)}|")

    require((len(directions), classes[REVISION], len(revisions), len(flags)) ==
            (29, 212, 197, 202), 'review counts')
    routes = effective.review(ledger, rows, 'routes')['recordedRemaining']
    research = [f"|{x['targetId']}|{x['work']}|" for x in routes['research']
                if x['targetId'] != 'item/CP44/pending_evidence/0']
    research.append('|item/CP44/pending_evidence/0|依 D-20261216-06 僅核具體個人演出，R05 範圍文字待同步|')
    return '\n'.join([
        '# FOUNDATION-04 基盤查閱表（固定 R05）', '',
        'ID 回指 revision-audit-03.json 的 children。按角色／層／維度／標籤併讀，'
        '未指定維度用 None。各表可重疊，不相加派工。即時狀態另讀 effective.py 與 DECISION_LOG.md。',
        '', '## 基準、限制與已記錄工作', '',
        '1,588 子項互斥分類：' + '、'.join(f'{k} {n}' for k, n in sorted(classes.items())) + '。',
        '16 舊值免另派，1,572 未裁定。未見直接修訂、僅相關、原始細項只供查閱；'
        '未知及撤回維持隔離，描述衝突沿用忍溫和優先。證據旗標另列，不把庫存轉工單。',
        '142 主項中 16 已結規則持續有效。126 有剩餘工作，按 effective.py --review routes 查原 ID，'
        'CP49 108（含 89 盤點父項）、CP50 7、研究 14。CP22/holds/4、CP36/holds/4、CP39/holds/0'
        ' 跨路由分工，僅查各自部分。以下研究清單不啟動考據。', '',
        '|研究 ID|既有工作及適用界線|', '|---|---|', *research,
        '', 'CP28/holds/3 的 ID32 只作鯊魚組脈絡。CP36 偵察限制仍依 D-20261216-02。',
        '', '## 29 筆方向，20 個特徵', '',
        '逐字摘錄檔案原文。所列來源未提供可核對的逐字對話，不能認定為製作人親口核准各值。'
        '「限制」有正式規則依據，其餘僅按記錄繼承方向、意見或候選，間接項不作裁定。'
        'CP24 /constraints/2 明訂數值為編輯提案。producer-04 的百慕達原話談寵愛反差，未核准 mature 數值。',
        '', '|原 ID|角色及特徵|來源|檔案原文|裁定界線|', '|---|---|---|---|---|', *directions,
        '', '## 212 筆候選修訂，197 組，全部未採用', '',
        '|特徵鍵|原 ID|來源與歷史候選鏈|', '|---|---|---|', *revisions,
        '', '## 66 缺口及 175 風險，39 組共現，合計 202 組', '',
        '缺口保留個人或場景證據要求，風險保留語意及歸屬限制。箭頭僅轉交舊值風險，不重派舊值。',
        '', '|特徵鍵|缺口 ID|風險 ID 及承接|', '|---|---|---|', *flags,
        '', '## 原始來源', '',
        *[f'- CP{cp} [{path}](../{path})' for cp, path in files.items()], '',
    ])


if __name__ == '__main__':
    print(render(), end='')
