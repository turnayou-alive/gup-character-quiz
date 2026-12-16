# 可繼承基盤 V2.0

CP48 結案依據：cp48/handoffs/CP48-CLOSE.md，commit 39cea7c5c67d093b2637011e3f0896e60dbd8520。PR7/8 已合併，Codex 工程複驗69項通過，非全面原作查證。

資料入口：cp48/final_review.py load()。原始歷史保留。DECISION_LOG.md 為裁定與權限索引。producer-04 原話與提案分離。

已繼承方向：忍溫和優先；艾爾文發明權及安曇時尚未知；百慕達特定寵愛非一般照顧；米卡神秘言談與琴聲方向保留，數值仍為提案；CP36 偵察限制有效。

其餘既有裁定由原件逐項索引，本摘要不取代原件。

## CP49-00 讀取順序

|用途|檔案及界線|
|---|---|
|固定台帳|[ISSUE_LEDGER.json](ISSUE_LEDGER.json) 保留 142 主項、1,588 子項、原 ID 及初始提示。取代先前「預定作為狀態覆層」說明，勿重盤或覆寫。|
|正式追加紀錄|[cp49/decisions.json](cp49/decisions.json) 只依授權追加。R06 已有 159 事件，含 CP49-00-R06-01。不得把 cp44-pending.example.json 當成待追加事件。|
|有效狀態|[cp49/effective.py](cp49/effective.py) 的 load(previous=可信前版路徑) 驗台帳與前綴，讀取各原 ID 最新狀態、歷史、剩餘工作及永久限制。搭配 DECISION_LOG.md 查授權與範圍。若不同步先列差異，勿重問已決事項。|
|固定 R05 查閱資料|[revision-audit-03.json](cp49/revision-audit-03.json) 與 [foundation-review-04.md](cp49/foundation-review-04.md) 僅供追溯。舊 producerQuestions 的 CP44 範圍問題已被 D-06 取代。29 筆方向涵蓋 20 特徵，212 筆候選修訂併讀為 197 組，均不等於核定數值。66 缺口及 175 風險共 202 組，保留原 ID。|

R06 有 16 RESOLVED、108 CALIBRATION、18 DEFERRED 主項，27 項永久限制仍有效。16 個 SUPERSEDED 子項免另派舊值，風險隨後繼保留。1,572 個未裁定子項不等於 1,572 個新工單。跨路由工作按職責拆讀。CP44 維持 DEFERRED，僅核動畫第 4 話三人的具體演出，不推定母性或忠誠。詳見 [複驗報告](cp49/CP49-00-FOUNDATION-05-REPORT.md)。
