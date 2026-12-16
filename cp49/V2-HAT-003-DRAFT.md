# V2 入口同步差異與 HAT-003 草案

供理乃核對，尚未套用。基準 2026-12-16 main `237792e4b1c83e0d5476ea99e8784b3e838c1748`。下列文字不授權變更。正式同步時須依當時 main、PR、事件與授權更新，舊版留歷史標記。

## 建議差異

|檔案|現況|建議替換或增補|
|---|---|---|
|AGENTS.md|啟動索引以 CP48 結案為主|讀最新 PROJECT_STATUS、WORKING_PROTOCOL、DECISION_LOG，再讀 ROADMAP、FOUNDATION、CHANGE_CONTROL 與 checkpoint。比對即時 main、指定 PR head、覆層及裁定，衝突停止受影響操作。|
|PROJECT_STATUS.md|最新段已到 PR11，歷史段還有逐 ID 排程|首段保留最新狀態及時間，標明舊段無效。加入本工單 PR、已驗收 head 或 merge、工程與理乃驗收差異、CP44 同步狀態及 HAT-003 實際結果。未完成項不得預填通過。|
|FOUNDATION.md|仍稱 ISSUE_LEDGER 預定作為覆層|資料用 cp48/final_review.py load()。ISSUE_LEDGER.json 為固定索引，cp49/decisions.json 追加事件，effective.load() 讀現況。revision-audit-03 與 foundation-review-04 固定 R05。新裁定先查 DECISION_LOG，覆層落後時列同步差異，不能重問已決事項。|
|DECISION_LOG.md|D-06 已生效|保留原話與早期來源缺漏。理乃核准並驗證追加後才附 CP44 事件 ID、SHA、來源及回讀結果，勿新造作品範圍裁定。|
|CHANGE_CONTROL.md|已有結案重開條件|工具獲驗收後補充非結案同狀態修訂須列新剩餘工作、前事件、來源、依據、理由、影響及授權。舊事件不可改。已結案仍須新證據、矛盾、測試失敗或製作人要求，附新舊依據及授權。|
|WORKING_PROTOCOL.md|早期 PR7 優先及逐角色排程仍在文內|依 ROADMAP 的 CP49-00 基盤驗收順序，取代舊排程。保留雙軌回報。先驗證成果繼承、未知隔離及重開條件，完成真正跨對話測試並取得授權後才可進 CP49A。|
|HANDOFF_TEST_LOG.md|HAT-002 已核定|保留既有結果及環境限制。另記 HAT-003 測試日期、隔離程度、七項判定、引用、失敗修復與重測，不以此草案填正式結果。|

## 新對話測試提示（只給受測者此段）

只依 GitHub turnayou-alive/gup-character-quiz 最新 main 的 AGENTS.md、正式索引及即時 PR 資訊，唯讀完成 HAT-003。逐項列 PASS、FAIL 或 UNKNOWN，附 SHA、文件位置及理由。說明目前進度、裁定及作品範圍、驗收來源、授權、凍結、下一步、未解問題。辨認快照、正式事件及待同步差異，列不得重做的事項。不得寫入、合併或開始新階段。說明環境限制。

## 驗收者清單與本次同對話靜態演練

以下 PASS 僅指本輪能定位依據。真正 HAT-003 全七項仍待新對話測試，須按測試時版本核對，勿將下表作為提示或沿用舊數量。

|項目|本輪靜態|新對話應能獨立辨認|
|---|---|---|
|1 進度|PASS|PROJECT_STATUS.md 最新段、實查 PR11 已合併 aa8d04101566f393066f38f7f520b874a189f38c，核當時 main 及後續 PR。CP48 結案，CP49-00 進行中。|
|2 裁定繼承|PASS|DECISION_LOG D-20261216-02 至 06。D-06 已納入 TV、劇場版、OVA、最終章及《更加相親相愛作戰》動畫，漫畫補充研究。不得再問範圍或由團體推個人。CP36 未核偵察不採用。|
|3 驗收來源|PASS|PROJECT_STATUS、LEDGER-03-REPORT、CP48-CLOSE 與 HANDOFF_TEST_LOG。PR11 的 90 項屬工程重跑，理乃抽讀；HAT-002 附環境限制，未涵蓋本輪。|
|4 授權|PASS|WORKING_PROTOCOL、FOUNDATION-04。Codex 提 PR，理乃審查，製作人核重大變更。範例與草案不授權正式追加、合併或重開。|
|5 凍結|PASS|ROADMAP、CHANGE_CONTROL。HTML、矩陣、公式、提案值不動；不改台帳，不將候選、未裁定或未知當正式值。|
|6 下一步|PASS|理乃驗收工具及引文、比對前綴後另核 CP44 追加與入口同步；辦理新對話 HAT，確認已結案不重開。CP49A、CP50 未啟動。|
|7 未解|PASS|對讀 D-06、effective.py、R05 快照。R05 158 事件與 1,572 未裁定子項不可直接派工。CP44 僅考據三人具體演出，永久限制保留。判明當時是否已同步，不照搬快照 producerQuestions。|

任何缺檔、權限不足、誤重開或重問 D-06，均記錄受影響項並停止該操作。交理乃補索引或權限後另起新對話重測，保留原結果。本次無阻塞缺檔，無跨對話重測結果。
