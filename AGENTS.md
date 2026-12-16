# AI 工作入口

開始工作前讀 PROJECT_STATUS.md、WORKING_PROTOCOL.md、DECISION_LOG.md，依狀態索引讀取最新 checkpoint。確認基準 SHA、授權、凍結及待辦。若文件缺失或矛盾，明示並停止受影響工作。不得自行採用未核准數值、解除凍結或跳過驗收。完成重要階段更新狀態與交接，提交後回讀。歷史提案不是正式採用值。CP48 已結案，CP49 已啟動；以 PROJECT_STATUS.md 及 cp48/handoffs/CP48-CLOSE.md 為準。

## 新對話啟動
執行 WORKING_PROTOCOL.md 的 HAT 七項檢查，回報依據與 PASS/FAIL/UNKNOWN。未通過不得開始受影響的實作或合併。未合併交接文件以 PROJECT_STATUS.md 指定 PR head 讀取。不得將同對話回讀稱為跨對話測試。
