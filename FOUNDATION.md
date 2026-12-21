# 可繼承基盤 V2.1

依[現況](PROJECT_STATUS.md)選擇查閱版本。以原 ID 追溯，歷史快照只解釋當時資料。角色裁定以各自原件及 JSON 為準，權限查[裁定索引](DECISION_LOG.md)。

|查詢目的|入口與方法|
|---|---|
|D/E 處置|[close_de.build()](cp49/close_de.py) 的 decisions 查新候選、引用或描述，rows 保留原快照。stages、evidence 查路由，history 回溯原鏈。|
|評分資格|[score_inheritance.build()](cp49/score_inheritance.py) 區分核准、限定、基準、歷史與隔離。futureMappingValue 僅供後續審查。|
|候選歷史|[close_candidates.build()](cp49/close_candidates.py) 繼承 [04](cp49/approved_candidates.py)。核准看 approvedCandidate，比較另查 effective、comparison、scope、targets、members、rules 與限制，不以 layer 或分組猜測。|
|原始五層|[final_review.load()](cp48/final_review.py) 搭配[製作人回饋](cp48/producer-04.json)。原話與提案分讀。|

## CP49-00 讀取順序

1. [固定台帳](ISSUE_LEDGER.json) 提供原 ID、主子項及初始提示。
2. [正式覆層](cp49/decisions.json) 保留追加歷史。按[複驗方法](cp49/CP49-00-FOUNDATION-05-REPORT.md)用完整 Git 歷史及可信前版執行 [effective.load(previous=前版路徑)](cp49/effective.py)，查有效狀態、剩餘工作與永久限制。
3. [R05 稽核](cp49/revision-audit-03.json)及[查閱表](cp49/foundation-review-04.md)僅供追溯。勿以舊提問取代 D-06，勿以庫存派工或重播已追加的 R06 事件。

[舊版完整入口、歷史統計與證據界線](https://github.com/turnayou-alive/gup-character-quiz/blob/0226605f182a478fd9d8e4c757f171c315a2bf5e/FOUNDATION.md)

按需追溯：[CP48 交接](cp48/handoffs/CP48-CLOSE.md)、[基盤方法](cp49/CP49-00-FOUNDATION-04-REPORT.md)、[A 索引](cp49/CP49A-CLOSE-index.json)與[表格](cp49/CP49A-CLOSE-effective.csv)及[欄位說明](cp49/CP49A-CLOSE-REPORT.md)、[B 索引](cp49/CP49B-01-index.json)及[語義說明](cp49/CP49B-01-REPORT.md)。
