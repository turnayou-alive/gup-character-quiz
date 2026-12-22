# CP49F-CLOSE 工程送審｜2026-12-22

分支 `cp49f/close`，執行基準 `34b1d08fdac4ed17deec34cf1eed34f063381071`，實測工程提交 `8468ce7d43bed2fe33c45cc7fbcc7745e5c07e57`。最後僅追加本報告。[單一 PR 查詢](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49f%2Fclose)的送審說明記錄最終 head、回讀及合併可行性，避免提交自引。待理乃獨立驗收與製作人另核合併、結案。

## 啟動靜態 HAT

依 [V2.1](../WORKING_PROTOCOL.md) 核對，無啟動缺口，無修復或重測。限同對話。

1. PASS　即時 main 符合上列基準，PR #21、#22 已合併，啟動時無開放 PR。
2. PASS　[工單](CP49F-CLOSE.md)第 1、3 節取代[文字研究](CP49F.md)初步建議。[裁定索引](../DECISION_LOG.md)的 D-02、D-06、R06 與 D-20261222-01 有效。
3. PASS　[前輪報告](CP49DE-CLOSE-REPORT.md)列 163 項，繼承 D/E 八筆與完整索引。
4. PASS　工單第 5 節授權四增二改、分支提交推送及單一 PR，未授權合併或結案。
5. PASS　[現況](../PROJECT_STATUS.md)維持產品凍結，不重做 CP48 至 E。重開須有新證據、明確矛盾、測試失敗或製作人要求，依[規則](../CHANGE_CONTROL.md)另核。
6. PASS　依工單第 6 節整合、測試、送審後停止。
7. PASS　工單第 3、4 節列證據與隔離缺口。G 的 469 筆及兩組三個條件選鍵不重派，不啟動 G 或 CP50。

## A–E 資料核對通過

- A　[建置器](close_f.py)驗證工單 Blob `299bc98ec3db815f0543e3886e091423e503d573`、研究、R06 與工單第 2 節固定版本。重用 close_de.build()，逐位元組對照 [D/E](CP49DE-CLOSE-index.json)。[輸出](CP49F-index.json)僅增 CP49F 區塊，原 1,647 列、來源、歷史、權限、分類與八筆裁定全等。
- B　依工單表與製作人原話核對十個唯一原 ID。F01 艾爾文 0.50、F02 桃 0.75 僅為魅力候選。F04–07 未知，F03、F08–10 不採用，八筆均為 null。保留河西忍歷史描述及 calm/composed 各 0.75。企劃待審 0。
- C　安丘比偵察 0.95、高光 0.90、米卡臨機指揮 0.90 全欄不變。三舊兩新 effective 均為 null。個人發明權未核實，與會長協作不能推廣為一般能力。原研究只查文字，未播放原作。本次未新增原作查證。
- D　六跨列限制、27 永久限制、R06、G 權限及選鍵全等。惠、安曇、留美「超喜歡愛里壽」各按本人引用對象 56 的 directed 原列 0.95，維持歷史權限，不與反差 0.45 合算，不外推母性、小物興趣或照顧。舊 0.85 僅歷史假設。
- E　頂層 evidence.routes、uses 為原快照。查 CP49F.decisions 的原話、工單行號、理由、原列及 previousRoute。remainingEvidenceRoutes 留 F01/F02/F04–07 六筆原條件，含安曇時尚及三人的獨立興趣缺口。excluded 四筆保留歷史，不作事實否定。三軸全空，scoring、adopted、formalMappingEligible、dispatch 均 false。

## F 實測通過

於第二個乾淨副本逐套執行一次，耗時 14.470 秒，工作樹仍乾淨。既有 163 加[新增 9](test_close_f.py)共 172 通過，0 失敗。build 的兩處 passed 同計一次。新增含錯誤值、重複、缺漏、重入及錯誤引用權限拒絕。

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

## G 重建通過

```bash
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
for seed in 17 51; do
  git clone -q --no-hardlinks . "$t/$seed"
  (cd "$t/$seed" && test -z "$(git status --porcelain)" || exit 1
   time PYTHONHASHSEED=$seed python3 cp49/close_f.py > "$t/$seed.json"
   cmp "$t/$seed.json" cp49/CP49F-index.json
   sha256sum "$t/$seed.json")
done
```

17 用時 0.816 秒，51 用時 0.842 秒。兩份均與提交索引逐位元組一致，SHA256 同為 `62e8d3b46ee76711ca160c53e5d57559f9fc22b1c5e312d2aa94b47bbe94afda`。

## H–I 交付核對

核准基準 `87519fee5e95399d30095ee720cbf867e7e1bf70` 至執行基準只新增工單。新增 cp49 下 close_f.py、test_close_f.py、CP49F-index.json、本報告。僅修改 PROJECT_STATUS.md、DECISION_LOG.md。以 git diff --name-status、git diff --check、git ls-tree -r 對照兩端路徑、模式、類型及 Blob，白名單外 318 項須完全相同。檢查管理文件與報告相對連結、錨點及固定版本路徑。最終檢查與遠端六檔回讀結果附 PR。

工程計時自 UTC 14:01:10 首次 fetch 至測試完成 14:04:26 為 3 分 16 秒，含送審耗時另附 PR。返工 0 次，AI 額度 UNKNOWN。理乃尚未獨立驗收，製作人無須重審候選數值。
