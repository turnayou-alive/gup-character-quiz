# CP49-00-FOUNDATION-05｜正式 R06 複驗與 V2 同步

2026-12-16，分支 `cp49-00/foundation-05`。核准基準及啟動時 main 均為 `4c22d89fda3ee65b958799d5c09d22b4408be4b3`。GitHub 實查 PR #12 已合併，merge `f33f754e2858e609516e02521c0dfaa21878670c`。本輪沿用既有成果，未新增裁定。

## 關卡 A

乾淨完整 Git 副本，Python 3.12.14。R05 `bc0b99700d4f5448a9710fc0713767a0477c0498`，R06 `23afe7dd0aab9324f28e286ee6a4600ee99ec346`。R06 及核准基準的 cp49/decisions.json blob 均為 `cedbf0641cb48764084b0e8f5fe25873c192e901`。

- 正式 effective.load(previous=可信 R05) 成功，159 事件中前 158 逐事件相等。明確比較兩版 1,730 列，僅 item/CP44/pending_evidence/0 有差異，維持 DEFERRED 及原永久限制。CP49-00-R06-01 接 CP49-00-R02-36，source 與 basis 引文逐字命中 DECISION_LOG.md 的 D-20261216-06，原始 /pending_evidence/0 可解析。
- 動畫版納入、漫畫補充研究。唯一 research 工作為核對動畫第 4 話宣傳場景中惠、安曇、留美各自的具體演出，區分搞笑語境與團體行為。範圍不再待決，不賦值。R05 的 producerQuestions 僅供追溯。
- 測試 97 通過、0 失敗。build 內部兩輪各 22，只計一次。下列為實際輸出摘錄，依執行順序列出。

```text
events=159 prefix=158
issues 142 Counter({'CALIBRATION': 108, 'DEFERRED': 18, 'RESOLVED': 16})
children 1588 Counter({None: 1572, 'SUPERSEDED': 16})
permanent 27
cp48/build.py           "passed": 22 (兩輪)
cp48/test_audit.py      Ran 6 tests in 0.244s OK
cp48/test_overlay.py    Ran 8 tests in 0.198s OK
cp48/test_semantics.py  Ran 8 tests in 0.293s OK
cp48/test_03b.py        Ran 8 tests in 0.355s OK
cp48/test_03c.py        Ran 8 tests in 0.405s OK
cp48/test_04.py         Ran 9 tests in 0.746s OK
cp49/test_ledger.py     Ran 11 tests in 0.576s OK
cp49/test_effective.py  Ran 10 tests in 1.059s OK
cp49/test_foundation.py Ran 7 tests in 0.908s OK
```

### 重現命令

在核准基準乾淨副本執行。以下整合原暫存檢查，輸出置於副本外。revision_audit.py 強制比對當時 R05 原檔，故僅該歷史生成步驟使用 PR #12 合併版乾淨副本。其輸出對照 R06 基準內的原快照，未將正式覆層換回舊版。

```bash
set -eo pipefail
tmp=$(mktemp -d)
export tmp
git show bc0b99700d4f5448a9710fc0713767a0477c0498:cp49/decisions.json > "$tmp/r05"
for rev in 23afe7dd0aab9324f28e286ee6a4600ee99ec346 HEAD; do
  test "$(git rev-parse "$rev:cp49/decisions.json")" = cedbf0641cb48764084b0e8f5fe25873c192e901
done
for seed in 17 51; do
  export PYTHONHASHSEED=$seed
  python3 -B - <<'PY'
import json, os
from pathlib import Path
from collections import Counter
from cp49 import effective as e
out = Path(os.environ['tmp'])
p = out/'r05'
ledger, rows = e.load(previous=p)
old = e.load(p)[1]
a = e.read_overlay(e.OVERLAY)
assert len(a)==159 and a[:-1]==e.read_overlay(p)
for name, counts in [('issues', {'CALIBRATION':108,'DEFERRED':18,'RESOLVED':16}),
                     ('children', {None:1572,'SUPERSEDED':16})]:
    assert Counter(rows[i]['effectiveStatus'] for i in ledger[name]) == counts
t = 'item/CP44/pending_evidence/0'
assert [i for i in rows if rows[i]!=old[i]] == [t]
x = rows[t]
assert [b['eventId'] for b in x['history']]==['CP49-00-R02-36','CP49-00-R06-01']
assert x['history'][-1]==a[-1] and x['effectiveStatus']=='DEFERRED'
assert x['permanentRestriction']==old[t]['permanentRestriction'] and x['permanentRestriction']
d = Path('DECISION_LOG.md').read_text().split('## D-20261216-06\n')[1].split('\n## ')[0]
assert all(y['file']=='DECISION_LOG.md' and y['quote'] in d for y in [a[-1]['source'],a[-1]['basis'][0]])
assert 'D-20261216-06' in a[-1]['authorization']
w, = x['remaining']
assert w['route']=='research' and all(z in w['work'] for z in ['惠','安曇','留美','具體演出'])
assert '裁定衍生作品範圍' not in w['work']
(out/('rows-'+os.environ['PYTHONHASHSEED'])).write_text(json.dumps(rows,ensure_ascii=False,sort_keys=True))
PY
  python3 -B cp49/effective.py --previous "$tmp/r05" > "$tmp/effective-$seed"
  python3 -B cp49/foundation_review.py > "$tmp/foundation-$seed"
  cmp "$tmp/foundation-$seed" cp49/foundation-review-04.md
done
cmp "$tmp"/rows-{17,51}
cmp "$tmp"/effective-{17,51}
for f in cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py cp49/test_{ledger,effective,foundation}.py; do
  python3 -B "$f"
done
git clone -q --no-hardlinks . "$tmp/historical"
(cd "$tmp/historical" && git checkout -q --detach f33f754e2858e609516e02521c0dfaa21878670c && cmp cp49/decisions.json "$tmp/r05" && python3 -B cp49/revision_audit.py > "$tmp/replay")
cmp "$tmp/replay" cp49/revision-audit-03.json
git diff --exit-code f33f754 HEAD -- . ':!PROJECT_STATUS.md' ':!cp49/decisions.json'
test -z "$(git status --porcelain)"
```

兩個種子的完整有效列與摘要均逐位元組一致。兩個副本驗後乾淨。PR #12 合併版至核准基準僅狀態文件及正式覆層不同。SHA-256 如下。

|項目|實測 SHA-256|
|---|---|
|ISSUE_LEDGER.json（符合程式固定值）|dce459897ae12f429d945c47d04379679b29bfa6237038fa1616cb421828e31a|
|cp49/decisions.json|81ff21283f51e38ec82f05af66104ce92c16d29c1a813e3b94be551954f747db|
|完整有效列|2c365598a46940c4aa1be8bffe46afeadd8a40fb6b3ed21218f61f74368cc339|
|有效摘要|aa90c1112f118b2d31fef755f701ef138203dcc90f87deab5b5b8e07071dc16d|
|foundation-review-04.md|07ed697a4e7e480f3ad3639793b9942d995de754f2e408bb6db381fc4fa51d10|
|revision-audit-03.json|29f5cba7e1fdddbcbde228905d476bbbddfc836f963d0d9bdf8c00083a5cd4f7|
|cp48/matrix.csv|7a525ce5b206a2ff6bbefe4eb0702d7e54623f09799cccd4abc6695e8a85fa81|
|cp48/candidate.json|c8e620953399168e84f0ca0e1e74986af61bd29904bd9e769ee4d30282c8e1ad|
