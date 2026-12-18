# CP49A-04｜製作人核准候選整合

2026-12-18 UTC。工程驗證完成，待理乃驗收及製作人另行核准合併。**只有 8 列的查閱結果更新，正式採值、計分與映射均未啟用。**

## 基準與交付

[PR #17](https://github.com/turnayou-alive/gup-character-quiz/pull/17) 已合併至 `1c925c212ecef912d565a2cdab438ae3237d1ee6`。[裁定](CP49A-03-DECISIONS.json) 提交 `9c715f9b8ba8f1a785ac654b27972ba1cbbe9617` 至執行基準 main `cdb4857cbe1dae26b788390c06fba35ca001c5a3` 只新增[工單](CP49A-04.md)。啟動未見開放 PR。

分支 `cp49a/approved-candidate-integration`，實作 `2d97f38836151c96c9d02fbf94a34ea4becd6a56`。[本分支單一 PR](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49a%2Fapproved-candidate-integration) 按分支定位，最終 head 與回讀結果見 PR 說明。僅新增本報告、[載入器](approved_candidates.py)、[測試](test_approved_candidates.py)、[CSV](CP49A-04-effective.csv)、[JSON](CP49A-04-index.json)。

V2 啟動靜態核對七項均 PASS。① 進度見上述 main 與 PR。② [D-06、D-07](../DECISION_LOG.md)、R06 及本次 D01–D08 有效。③ [03 報告](CP49A-03-REPORT.md) 的 125 項已重跑。④ 本輪授權限五檔及一個 PR，合併另核。⑤ [凍結規範](../WORKING_PROTOCOL.md) 持續。⑥ 只整合有效候選供理乃審查。⑦ 未解問題沿用 03 的 E 組。無基準缺漏或衝突，未另作跨對話盲測。

## 查閱方式與修訂

使用 `approved_candidates.build()` 或上列兩份輸出。篩選 state 為 approved_candidate 的 8 列。以 effective 查值，同時讀取 comparison、scope、members、targets、limitation 及 rules。保留原始 layer，兩筆從 proposal 層核准的資料不可只按 layer 判斷待核狀態。

|裁定|候選|前 effective|新 effective|使用限制|
|---|---|---:|---:|---|
|D01|河西忍 calm|空|0.75|原 recorded 0.40，溫和不等於冷靜|
|D02|河西忍 composed|空|0.75|原 recorded 0.40，不推定駕駛能力或成長|
|D03|米卡 unruffled_demeanor|空|1.00|個人魅力，客觀能力未評|
|D04|米卡 philosophical_speech|空|1.00|不合算神秘感或人生哲學|
|D05|米卡 kantele_interest|空|1.00|不推定演奏技術，聲納未核|
|D06|米卡 showcase|0.90|0.95|通用高光，不能獨占車組功績|
|D07|橡實特遣隊掩護高光|空|1.00|scope_review，52、53、54 共同歸屬|
|D08|百慕達寵愛反差|空|0.45|scope_review，57、58、59 對 56，不外推母性或通用反差|

載入器重用 [03 建置入口](reconcile_latest.py)，逐位元組核對 03 兩份輸出。鎖定工單 Blob `ae60552239031c9ebb54d93045c9aae55a703035`、裁定 Blob `097ef3d4e163266a465875c6792b0fdd2bc6e805` 與原索引 Blob `93729b3c1d5e6ee8bcb7b0614e9012f43d3798f4`。03 的 pending 記載保留，本輪工單及製作人明示授權允許載入。先驗整批的身分、前值、修訂鏈、取代關係、來源、權限與歸屬，失敗即停止。重複套用同一批會被拒絕。

由 integration.integratedIds 查原始 ID。baseline、recorded、原鏈及證據指標保留。chain 最後一步保存原提案、原問題、原授權、理由與來源，decisionRefs 連至正式裁定及製作人原話。producer 為歷史原件。現行待核只查 proposedValue 非空列。原 9 筆中 5 筆核准，剩米卡神秘個性、自我哲學、與亞紀互動、臨機指揮 4 筆，均維持 E。仍待原有證據審查，未新增工單。

A 1,580、B 43、C 0、D 0、E 24。1,647 列逐列核對，CSV 僅 8 列不同，JSON 其餘 1,639 列完全相同。27 項永久限制與 R06 Blob `cedbf0641cb48764084b0e8f5fe25873c192e901` 保留。正式 HTML、候選矩陣、計分、裁定、歷史提案及舊測試均未改動，三軸欄位全空。未啟動 CP49B–G、CP50。

## 驗收證據

獨立 Git 副本含完整歷史及四件實作檔。兩種種子重建用時 2.958 秒，均與交付檔逐位元組一致。完整測試用時 10.323 秒。既有 22+6+8+8+8+8+9+11+10+7+8+11+9 共 125，加新增 10，共 **135 通過、0 失敗**。新增測試另先單跑 10/10。涵蓋重複 ID、錯誤前值與歷史、非法數字含布林及非有限值、未核准、錯誤歸屬、來源失配、Blob 漂移與重播拒絕。副本既有檔 diff 為空。

```bash
set -eo pipefail
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
for seed in 17 51; do
  for format in csv json; do
    PYTHONHASHSEED=$seed python3 cp49/approved_candidates.py "$format" > "$t/$seed.$format"
    cmp "$t/$seed.$format" cp49/CP49A-04-*."$format"
    sha256sum "$t/$seed.$format"
  done
done
for f in cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py cp49/test_{ledger,effective,foundation,horizontal_pilot,horizontal_matrix,reconcile_latest,approved_candidates}.py; do
  python3 "$f"
done
git diff --exit-code
```

- CSV SHA-256 `23f3d34e7fa1581b999d04b62a8a94409c767411d969cec7bfb929d29e5bfea1`
- JSON SHA-256 `37b2b843e82a7bf1001ae718ef6720db9c7a2bc5df81bb25d24244860f1e660e`

環境可量測工時自 15:48:51 UTC 至實作提交 15:51:00 共 2 分 9 秒，含報告的送審耗時另見 PR。測試失敗返工 0 次，AI 額度 UNKNOWN。無已知工程阻塞。驗收後仍須獨立合併核准。

PANZER VOR！
