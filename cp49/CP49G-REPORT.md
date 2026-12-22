# CP49G-CLOSE｜候選參數引用權限工程送審

2026-12-22（台灣），分支 `cp49g/close`。執行基準 `fe31cb9b0161433381b090cc470f432442a0a7d4`，工程實測提交 `a7b94e47f1a219a9d141918b5f96a90521956c5e`。最後只追加本報告。最終 head、遠端回讀、mergeable 與總工時記於[本分支唯一 PR](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49g%2Fclose)說明，避免提交自引。

## V2.1 啟動七項靜態核對

依[工作入口](../AGENTS.md)與[工作規範](../WORKING_PROTOCOL.md)核對，無缺漏、修復或重測。限同對話。

1. PASS　main 符合執行基準，開放 PR 0。[PR #23](https://github.com/turnayou-alive/gup-character-quiz/pull/23) 合併於 `329bb53dc1fece8217d4fdfacf1eeac835707cc2`，F 已結案。
2. PASS　[工單](CP49G-CLOSE.md) Blob `306993bcb4ad55ee57572edf88465629192d5320`。[CP49G-BATCH-01](../DECISION_LOG.md#cp49g-batch-01)取代 B 待核及 G 待啟動狀態。D-02、D-06、R06 持續。
3. PASS　沿用[B 分類與三軸語義](CP49B-01-REPORT.md)、[F 工程與 172 項來源](CP49F-REPORT.md)，[現況](../PROJECT_STATUS.md)保留 F 的理乃驗收範圍。
4. PASS　工單第 5 節僅授權四增二改、測試、分支提交推送及單一 PR。
5. PASS　正式產品與舊資料凍結，不重做 A–F。依[變更控制](../CHANGE_CONTROL.md)，重開須有新證據、明確矛盾、測試失敗或製作人要求，記錄影響及另核。
6. PASS　送理乃獨立驗收。合併、階段結案、正式採用及 CP50 啟動分別另核。
7. PASS　工單第 3、4 節保留 F 六筆證據缺口及兩組三項條件選鍵。沒有新增數值待審。

## A–D 實測結果

**A 通過。** [建置器](close_g.py)重用 close_f.build()，重建與[F 索引](CP49F-index.json)逐位元組相同。核對 F、D/E、R06 Blob 分別為 `222bbe617ada7aeec99c89351e61c557e8e9a4b5`、`3d232624561a7f3f86dab5ece5b1f90bde4130bc`、`cedbf0641cb48764084b0e8f5fe25873c192e901`。[輸出](CP49G-index.json)移除 CP49G 區塊後與 F 全等。保留 65 人（0–64，null 不計）、1,647 原 ID 及所有修訂、來源、限制與路由。

**B 通過。** 依原 ID 查 CP49G.permissions。batchId 集合精確等於 authorityReview.ids 的 469 筆，386 同鍵、83 限定，待核 0。保留 historical_record、空 approvalRef 與空 futureMappingValue。批次授權僅供未來候選引用。rowRef、decisionRef、valueSource 只切首個 #，依 JSON Pointer 解碼。對照全部原列、值及可用裁定指標。

**C 通過。** 原分類保留。1,102 基準、8 直接與 386 歷史合計 1,496 同鍵。4 既有限定與 83 歷史合計 87 限定。保留成員、方向、對象、歸屬與原限制，不展開個人值。另有 2 筆僅供魅力引用與 62 筆無可引用值。原限制優先，未發現需擴權的衝突。

原隔離 64 列的 effective 全空，依最新裁定分流如下。

- D/E 八筆中沙織 0.95、麻子 0.90 僅經裁定引用。五筆 reference 依九個目標各自權限查閱，separateContext 不合算。妙子僅描述。
- F 十筆保留原路由。F01、F02 核准但隔離，F04–07 未知，合計六筆未決證據。F03、F08–10 不採用。三筆舊 0.85 假設不復活。惠、安曇、留美僅引用對愛里壽原方向 0.95，不合算反差 0.45。
- 三筆舊核准隔離為安丘比偵察 0.95、高光 0.90、米卡臨機指揮 0.90。其餘 43 筆續隔離。未知未補零。

**D 通過。** CP49G.handoff 只保留同題同時涉及兩鍵時依題意擇一的條件。G01 展演與偵察參與 0.90/0.70，G02 展演與高速戰術 0.85/0.95，G03 專長與戰術運用 0.90/0.90。原子鍵均 mixed，保留原 ID、來源及歸屬，不推定獨立貢獻或發明權。selected 均 null，禁止合算。三軸空白、四旗標 false，27 永久限制、六跨列限制與 R06 不變。風險在下游忽略限制，例如諾娜調侃限定卡秋莎且禁止展示，阿銀義氣不獨立計分。

## E 回歸通過

第二個乾淨副本逐套跑一次，共 15.915 秒，工作樹乾淨。172 既有加[新增 10](test_close_g.py)，182 通過，0 失敗。build 的兩處 passed 同計一次。含錯誤權限、重複、缺漏、數值漂移、隔離轉有效與計分開關拒絕。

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

## F 重建通過

```bash
set -e
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
for seed in 17 51; do
  git clone -q --no-hardlinks . "$t/$seed"
  (cd "$t/$seed"
   test -z "$(git status --porcelain)"
   time PYTHONHASHSEED=$seed python3 cp49/close_g.py > "$t/$seed.json"
   cmp "$t/$seed.json" cp49/CP49G-index.json
   sha256sum "$t/$seed.json")
done
```

17 耗時 1.086 秒，51 耗時 0.874 秒，均與提交版逐位元組相同。SHA256 同為 `251276f5ed420e08398a3a598a8aa9c4114d66d011669e5a4c1446275e0320d7`。

## G–H 交付證據

核准基準 `02d0773c5fb2602079c206270f9b1a5cb87f4a77` 至執行基準僅新增工單。四增為 cp49 下 close_g.py、test_close_g.py、CP49G-index.json 與本報告，二改為 PROJECT_STATUS.md、DECISION_LOG.md。以 git diff --check、git diff --name-status、git ls-tree -r 核對非白名單 323 個項目的路徑、模式、類型與 Blob，另驗相對連結、錨點及固定版本路徑。最終提交與推送後的六檔比對附 PR。

UTC 15:38:50 啟動至 15:41:30 測試完成共 2 分 40 秒。返工 0，AI 額度 UNKNOWN。本次為 Codex 工程實測。理乃尚未獨立驗收，G 與 CP49 待結案，未啟動 CP50。
