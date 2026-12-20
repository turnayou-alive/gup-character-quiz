# GUP 專案工作入口 V2

啟動時先唯讀核對 GitHub 即時 main SHA、指定基準與 PR 狀態。基準有變先比對差異及授權影響。未合併交接以指定 PR 的已核對 head SHA 讀取，勿當成已合併成果。

1. 讀 [最新狀態](PROJECT_STATUS.md) 首段、[工作規範](WORKING_PROTOCOL.md) 及 [裁定紀錄](DECISION_LOG.md)。先確認有效裁定、取代關係、逐次寫入授權與凍結。
2. 讀 [階段順序](ROADMAP.md)、[成果繼承與資料入口](FOUNDATION.md)、[變更控制](CHANGE_CONTROL.md) 及 [交接測試紀錄](HANDOFF_TEST_LOG.md)。
3. 依最新狀態讀指定 checkpoint。先讀 [D/E 結案送審報告](cp49/CP49DE-CLOSE-REPORT.md) 與 [最新查閱入口](cp49/close_de.py)，再查 [CP49B-01 報告](cp49/CP49B-01-REPORT.md) 與 [唯讀繼承入口](cp49/score_inheritance.py)，再查 [CP49A 結案報告](cp49/CP49A-CLOSE-REPORT.md)、[六筆追加裁定](cp49/CP49A-ADDITIONAL-DECISIONS.json) 與 [候選入口](cp49/close_candidates.py)。前期依據見 [CP49-00 結案與交接](cp49/CP49-00-CLOSE.md) 及 [HAT-003 原報告](cp49/HAT-003-REPORT.md)，核定狀態以 D-20261216-07 為準。前階段依據見 [CP48 結案](cp48/handoffs/CP48-CLOSE.md)、[FOUNDATION-04](cp49/CP49-00-FOUNDATION-04-REPORT.md) 及 [FOUNDATION-05](cp49/CP49-00-FOUNDATION-05-REPORT.md)。核對 [正式覆層](cp49/decisions.json) 與 [有效狀態](cp49/effective.py)，勿依 R05 快照派工。
4. 依工作規範完成 HAT 七項，逐項回報 PASS、FAIL 或 UNKNOWN 及依據。缺檔、矛盾、權限或授權不明時停止受影響工作，列出修復項。不得用同對話回讀冒充跨對話驗收。

CP48 已結案，PR #12、#13 已合併，R06 已追加。製作人已核准 HAT-003、正式採用 V2.0 並核准 CP49-00 結案方案。CP49-00 結案紀錄已由 PR #14 合併，CP49A-01 至 04 已由 PR #15–18 合併。製作人於 2026-12-19 核准 CP49A 結案，PR #19 已合併（`23f999112e94653dbf529f4757f30310553aa551`）。PR #20 已合併，CP49B 已結案。理乃完成[外型來源驗證](PROJECT_STATUS.md)，製作人明示核准 CP49C 結案，520 筆直接繼承。依[核准工單](cp49/CP49DE-CLOSE.md)，[D/E 結案查閱](cp49/CP49DE-CLOSE-index.json)與[工程報告](cp49/CP49DE-CLOSE-REPORT.md)送審，待理乃驗收及製作人另核合併與結案。不得重問 D-06 作品範圍、重做盤點、採用未核准數值或解除凍結。正式 HTML、候選矩陣、計分公式、提案數值凍結。未獲授權不重開已結案階段，不啟動 CP49F/G 或 CP50。重要階段依授權同步狀態及交接，提交後回讀。PR 合併另須製作人核准。
