# CP50-01-INDEX｜題庫意圖繼承與差異索引送審

2026-12-23，分支 `cp50/intent-index`，執行基準 `4a767ef79249c6cefda13801cc49ad8047720f83`，實測工程提交 `790afc2d02a88a7b3b0f77c22ea93f7420cc970b`。最後只追加本報告。[單一 PR](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp50%2Fintent-index)說明記錄最終 head、遠端回讀、mergeable 與總耗時，避免提交自引。

## V2.1 七項靜態恢復

依 [AGENTS](../AGENTS.md) 及[規範](../WORKING_PROTOCOL.md)於同對話核對，未做跨對話盲測。無啟動缺漏、修復或重測。

1. PASS　main 符合執行基準，開放 PR 0。[PR #24](https://github.com/turnayou-alive/gup-character-quiz/pull/24) 已合併於 `10474ed2b5bcb356287048284228c7a59fa66255`。
2. PASS　[工單](CP50-01-INDEX.md) Blob `6deb8997036ccf65781027ac3195106a2cc58f59` 取代 CP50 待啟動狀態。[CP49G-BATCH-01](../DECISION_LOG.md#cp49g-batch-01)、D-02、D-06 與 R06 持續。
3. PASS　[現況](../PROJECT_STATUS.md)確認 CP49 已結案，依[G 工程報告](../cp49/CP49G-REPORT.md)重跑 182 項。
4. PASS　工單第 6 節的工單由理乃持久化，本輪四增一改、工程測試、單一 PR。合併與結案另核。
5. PASS　凍結正式產品與既有資料、程式、測試和制度。不重盤角色或重開 CP48、CP49、MGMT-V21。[重開](../CHANGE_CONTROL.md)須有新證據、明確矛盾、測試失敗或製作人要求，記錄影響並另核。
6. PASS　交理乃獨立驗收與企劃判讀，不啟動 CP50-02。
7. PASS　工單第 4、5 節的 60 項最終處置與題數口徑仍待確認，保留證據及使用限制。

## A｜原件及查閱入口通過

[建置器](build_intent_index.py)對照工單第 3 節全部固定 Git Blob，雜湊見[查閱索引](CP50-01-index.json)的 blobs。Golden 按題號 1 起、選項 0 起查 golden.rows，10 題 60 唯一座標，保留原題、原文、類型、cap、歷史處置及原件指標。歷史分類為 30 代理、12 Hold、18 延後。

RC04 依指定分隔符解析 const DB，與 [baseline](../cp48/baseline.json) 的 db 全等。65 人、32 題、190 選項。rc04.questions 保留題目欄位，rc04.options 用 0 起題號和選項位置保留完整選項物件，未補原本不存在的 op。HTML 片段指標以解析後 DB 為根。依 [pick](../gup-v0140-rc04.html#L6) 先查 broad，後續一般路徑排除 r 並受 late 等條件限制。Q28 屬 relationship 且非 broad，七項獨列，其餘 183 項僅為核心候選。未模擬玩家流程。rc04.history 按 RC01 題號連回 32 題 185 選項、五項意圖案例與 V0.11 的 29 題比較及三題新增，未按位置推定跨版本題意。

## B｜代理與 Hold 重算通過

逐字比較，30 代理共 25 個目標，28 筆 RC02 與 RC04 相同，變更兩筆為 2:1、7:0，均指 23:0。七筆 Golden 與 RC04 同文。semanticEquivalent 一律 null。兩筆變更另查 19:1，1:5 查 31:0，3:3 分開看個人反思與團隊變革，均為研究方向。

|Golden|歷史 Hold 位置|理乃初步對應|
|---|---|---|
|2:0|19:3|19:4|
|2:3|19 未定|19:5|
|5:0|31 未定|31:6|
|5:1|15:0|31:7|
|5:2|31 未定|31:0|
|5:3|9:0|9:0|
|7:5|19:2|19:6|

僅一筆位置相同。history 與 planning 分列，五筆核准範圍限不新增核心選項。1:1 查既有軍事知識分享方向，2:2 不採原選項，5:5 不新增，7:1 留作歷史研究，7:2 待判讀整合方向。其餘 55 筆保留待判讀狀態，含 GQ4/6/8 的 18 筆延後，不恢復具名、確認本命或關係題為核心。沒有建立正式映射。

## C｜來源、缺口及權限通過

- [final_review.load()](../cp48/final_review.py) 實讀 27 筆 L4，沿原 cp、path、原件 Blob 及 candidate 指標逐項比對，全部 pending_mapping。CP21 五組 17 個選項可按座標與原文核對，只標候選衝突。其餘 26 筆缺直接選項座標，見 L4.gaps，包含一般規則，不推定 26 個映射工單。15 組語意候選涉及 58 個不同 detailId，均可查 G 原 ID，不獨立計分。
- [close_g.build()](../cp49/close_g.py) 重建與[G 原件](../cp49/CP49G-index.json)位元組一致。CP49G.byId 只存指標、用途與資格，讀取時只切首個 # 並解碼 JSON Pointer。1,647 筆中 1,585 可供候選引用（1,496 同鍵、87 限定、2 僅魅力），62 無直接引用值。原始限制優先，不製作第二份參數表。
- G01–03 仍 selected=null、combine=false。27 永久限制、六跨列限制、R06、六筆證據缺口及五核准隔離沿原件。三軸全空，四旗標 false。主要風險為誤用位置相同、跨歸屬引用或把衝突群組當成等價。
- ux 依工單第 5 節及各原件狀態保留本命辨識、情境密度、8–10 總題與最多 8 有效鑑別的計數疑問、多選上限、後段動態鑑別、聲音、推薦分段、L5 理由與自願本地回饋。展示未選及跳過仍屬展示。未實作去重或計分。

## D｜工程測試通過

第二個乾淨副本逐套一次，17.965 秒，測試後工作樹乾淨。既有 182 加[新增 10](test_intent_index.py)共 192 通過，0 失敗。build 的兩處 passed 計一次。新增測試含重複 ID、缺失來源、錯誤指標、隔離轉有效、越權、填軸與旗標啟用的拒絕案例。

|實際命令|通過|失敗|
|---|---:|---:|
|python3 cp48/build.py|22|0|
|python3 cp48/test_audit.py|6|0|
|python3 cp48/test_overlay.py|8|0|
|python3 cp48/test_semantics.py|8|0|
|python3 cp48/test_03b.py|8|0|
|python3 cp48/test_03c.py|8|0|
|python3 cp48/test_04.py|9|0|
|python3 cp49/test_ledger.py|11|0|
|python3 cp49/test_effective.py|10|0|
|python3 cp49/test_foundation.py|7|0|
|python3 cp49/test_horizontal_pilot.py|8|0|
|python3 cp49/test_horizontal_matrix.py|11|0|
|python3 cp49/test_reconcile_latest.py|9|0|
|python3 cp49/test_approved_candidates.py|10|0|
|python3 cp49/test_close_candidates.py|10|0|
|python3 cp49/test_score_inheritance.py|10|0|
|python3 cp49/test_close_de.py|8|0|
|python3 cp49/test_close_f.py|9|0|
|python3 cp49/test_close_g.py|10|0|
|python3 cp50/test_intent_index.py|10|0|

## E｜可重現性與變更範圍

```bash
set -e
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
for seed in 17 51; do
  git clone -q --no-hardlinks . "$t/$seed"
  (cd "$t/$seed"
   test -z "$(git status --porcelain)"
   time PYTHONHASHSEED=$seed python3 cp50/build_intent_index.py > "$t/$seed.json"
   cmp "$t/$seed.json" cp50/CP50-01-index.json
   sha256sum "$t/$seed.json")
done
```

17 耗時 1.188 秒，51 耗時 1.051 秒，均與提交版逐位元組相同。SHA256 為 `468af47e4da85013f7329ff1d0a50404d3fd685dbee5e93290d38db5eb4580fb`。

核准基準 `40b03c843c5b41da4bca78efe34aec0d2bcd916f` 至執行基準僅新增工單。本分支新增 cp50 下 build_intent_index.py、test_intent_index.py、CP50-01-index.json 及本報告，只改 PROJECT_STATUS.md。以 git diff --check、git diff --name-status 及 git ls-tree -r 比對白名單外 329 項路徑、模式、類型、Blob。提交後檢查與遠端回讀結果附 PR。

## F｜送審與成本

UTC 15:24:50 啟動至 15:29:06 測試完成共 4 分 16 秒，工程返工 0 次，臨時連結檢查器修正 1 次（原始碼行號與 Markdown 標題分開驗證，42 處通過），AI 額度 UNKNOWN。上述為 Codex 工程實測，未代填理乃獨立驗收。CP50-01 未結案，未啟動後續階段。
