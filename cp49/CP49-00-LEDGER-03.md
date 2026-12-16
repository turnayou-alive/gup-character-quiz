# CP49-00-LEDGER-03｜歷史修訂鏈比對與裁定驗證
基準裁定 commit bc0b99700d4f5448a9710fc0713767a0477c0498。先讀 AGENTS、PROJECT_STATUS、ROADMAP、CHANGE_CONTROL、FOUNDATION、WORKING_PROTOCOL、DECISION_LOG 及 LEDGER-01/02 報告。PROJECT_STATUS 可能落後，以本工單及實際覆層為本次範圍，不自行變更治理。
目的：恢復既有成果而非重新考據。使用 final_review.load()、ISSUE_LEDGER.json、effective.py 及原始文件，覆蓋1588子項；優先241同標籤引用、235 relatedPrior、66缺口、175風險（集合可重疊）。逐項輸出原ID、角色、維度、層、標籤、原始pointer、後續來源pointer、原文或精確值、修訂鏈、歸屬及限制、建議狀態與剩餘工作。區分明示製作人裁定、候選修訂、僅相關、未知、矛盾；同tag或同角色不得自動結案。明示舊值取代只取消舊值獨立派工，候選不採用。保留所有原ID，按特徵整合審查清單，列真正需製作人裁定事項。不得自動寫入正式裁定。
驗證現有158事件（142主項、16子項），對可信PR10空覆層及R01-R05各歷史commit檢查append-only前綴；執行effective驗證、既有90測試、兩次可重現建置。檢查來源pointer、角色歸屬（含inheritance硬編ID）、路由與永久限制、未裁定子項不被父項遮蔽；發現錯誤列精確ID及修正建議，不自行改裁定。輸出覆蓋數、分類數、重疊數、未解數、可減少的獨立工作數及計算方式。禁止假結案。
僅新增一次性審查輸出、必要唯讀腳本及工程報告；不改原始台帳、decisions.json、正式HTML、候選矩陣、公式、提案值或治理文件。不啟動橫向校正或CP50。新分支PR，不合併。
雙軌交付：GitHub MD含基準SHA、檔案、測試、實際耗時、風險；Codex對話繁中摘要含結果、待裁定、PR連結、實際工時與額度（未知標未知）。
PANZER VOR！
