# GUP 專案工作入口 V2

啟動時先唯讀核對 GitHub 即時 main SHA、指定基準與 PR 狀態。基準有變先比對差異及授權影響。未合併交接以指定 PR 的已核對 head SHA 讀取，勿當成已合併成果。

1. 讀 [最新狀態](PROJECT_STATUS.md) 首段、[工作規範](WORKING_PROTOCOL.md) 及 [裁定紀錄](DECISION_LOG.md)。先確認有效裁定、取代關係、逐次寫入授權與凍結。
2. 讀 [階段順序](ROADMAP.md)、[成果繼承與資料入口](FOUNDATION.md)、[變更控制](CHANGE_CONTROL.md) 及 [交接測試紀錄](HANDOFF_TEST_LOG.md)。
3. 依最新狀態讀指定 checkpoint。目前為 [CP48 結案](cp48/handoffs/CP48-CLOSE.md)、[FOUNDATION-04](cp49/CP49-00-FOUNDATION-04-REPORT.md) 及 [FOUNDATION-05](cp49/CP49-00-FOUNDATION-05-REPORT.md)。核對 [正式覆層](cp49/decisions.json) 與 [有效狀態](cp49/effective.py)，勿依 R05 快照派工。
4. 依工作規範完成 HAT 七項，逐項回報 PASS、FAIL 或 UNKNOWN 及依據。缺檔、矛盾、權限或授權不明時停止受影響工作，列出修復項。不得用同對話回讀冒充跨對話驗收。

CP48 已結案，CP49-00 待驗收。PR #12 已合併，R06 已追加。不得重問 D-06 作品範圍、重做盤點、採用未核准數值或解除凍結。正式 HTML、候選矩陣、計分公式、提案數值凍結。未獲授權不啟動 CP49A 或 CP50。重要階段依授權同步狀態及交接，提交後回讀。PR 合併另須製作人核准。
