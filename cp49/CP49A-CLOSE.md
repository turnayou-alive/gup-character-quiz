# CP49A-CLOSE｜橫向矩陣最終整合與結案準備

日期：2026-12-19（台灣時間）
Repository：turnayou-alive/gup-character-quiz
核准基準 main：`96821c6cfd45e79d33e3fc618b8260f04d63cdf9`
角色：Codex 工程執行；理乃企劃與工程驗收；製作人另核合併及結案生效。

## 1. 授權

製作人原話：「我核准 CP49A-CLOSE 派工方案及剩餘問題路由方向，請產生完整 Codex 工單 MD 並依逐次授權規範持久化。維持既有凍結，PR 合併另行核准。PANZER VOR！」

授權限本工單所列工作、白名單、工作分支提交推送及單一 PR；不得自行合併或直接寫 main（本工單由理乃獨立持久化除外）。不授權新的候選值、正式採值、證據限制解除或下階段製作。若基準至執行 main 的差異僅本工單新增，可使用該 main 並記錄兩 SHA；其他差異先停止交理乃核對。

## 2. 啟動與既有成果

依 AGENTS.md、WORKING_PROTOCOL.md、DECISION_LOG.md、ROADMAP.md、FOUNDATION.md、CHANGE_CONTROL.md、HANDOFF_TEST_LOG.md 做唯讀七項 HAT 靜態核對，確認無開放衝突 PR；管理入口尚停留 CP49-00，依已合併 CP49A-01~04、最新裁定及實際 main 恢復，明示過時索引，不重做 CP48、CP49-00 或65人考據。若有其他實質矛盾、缺檔或授權不明，停止受影響工作。

既有入口 cp49/approved_candidates.py 的 build() 及 CP49A-04-effective.csv、CP49A-04-index.json；索引 Blob d52e5086b34eecd89ccd68c221c131ed6974ae50。追加裁定 cp49/CP49A-ADDITIONAL-DECISIONS.json，Blob b011af2244c0db088db8684245ca0cb62dff67a5。以固定基準核對原件，重用現有工具，不覆寫歷史輸出。04 共65人、1647列，A1580/B43/C0/D0/E24，135項既有回歸，27永久限制，R06。統計不等於正式採值。

## 3. 六筆候選整合

只依追加裁定原始 ID、前值、歷史鏈、權限、來源、歸屬及限制驗證後整批整合。米卡：enigmatic_personality 1、established_personal_philosophy 1、philosophical_banter 0.95、adaptive_tactical_command 0.90；安丘比：reconnaissance_contribution 0.95、showcase 0.90。核准候選與 effective 比較資格分離；保留原始 layer、baseline、recorded、歷史、targets、members、scope、rules、來源及裁定原話。神秘與哲學不得自動重計；哲理互動保留 pair/亞紀/unspecified 限制；臨機指揮 mixed，證據待核，不列為已核實個人能力。偵察 D-02 仍有效，effective 必須 null、excluded；通用高光不得用未核偵察作證，若無足夠獨立支持則保留比較隔離；不得自行補證或把核准數值當事實證明。不得只按 layer 或 E 分類判斷待核狀態；明列已核准但隔離及仍未核准兩類。禁止重複套用，驗證失敗不得部分寫出。其餘1641列完整保留；若衍生統計或索引需變更，說明差異，不改非目標列。

## 4. 剩餘工作路由

從04的24筆 E 扣除本次六筆，逐原 ID 保留18筆：CP15歷史原子特徵10筆（依實際 tag 與證據分送 CP49C/D/E 或 F，強度基準依 B）；艾爾文 tactical_innovation 1筆隔離、安曇 fashion_interest 1筆定向證據、百慕達57/58/59的 cute_small_things_preference 及 general_caretaking 各3筆隔離。不得由愛里壽限定互動外推一般興趣或母性。逐筆核對來源、現況、路由及重開條件，不改正式台帳或覆層，不將未知標已解決。另保留跨列證據限制：安丘比偵察及高光、米卡琴聲聲納及個人指揮、艾爾文發明權、CP44動畫第4話惠/安曇/留美個別演出、安曇時尚；移交 CP49F，不重問 D-06 範圍、不重複派工。以上為核准路由方向，不授權執行下階段。若某列已有有效裁定，沿用，不因路由重開；若路由有歧義，記錄待理乃確認，不自行採值。B組43筆歷史隔離不可比較，保留原限制；不把未裁定庫存當新工單。

## 5. 檔案白名單

新增：
- cp49/close_candidates.py（重用04入口的最小追加整合與確定性輸出）
- cp49/test_close_candidates.py
- cp49/CP49A-CLOSE-effective.csv
- cp49/CP49A-CLOSE-index.json
- cp49/CP49A-CLOSE-REPORT.md（含逐原ID路由表、證據限制、驗收、交接與結案條件）

僅同步以下既有管理 Markdown：AGENTS.md、PROJECT_STATUS.md、FOUNDATION.md、ROADMAP.md、DECISION_LOG.md、WORKING_PROTOCOL.md。保留歷史及有效規範，補本次原話、來源、階段及最新入口。WORKING_PROTOCOL.md 增列製作人本日指示：核准前精簡摘要，核准後完整MD，保留逐次授權及雙軌交付；不改其他治理機制。狀態須明示本 PR 仍待理乃驗收、製作人另核合併及結案；不可預填未知 merge SHA 或聲稱 CP49B 已啟動。下一步為 CP49B 強度基準企劃與另行授權。任何其他檔案需先停下請求擴權。

## 6. 驗收條件

A. 固定基準、04輸出與裁定 Blob 核對，七項資訊恢復及差異清楚。
B. 6筆逐項正確整合，保留原鏈、來源、權限、限制，未核准不得採用；其餘1641列不變，65人1647列不增減。
C. 數值核准與比較資格分離，偵察 null/excluded，mixed/pair 不作個人比較；無未知補零、無重複套用。
D. 18筆剩餘 E 逐ID可追溯，另列6筆證據限制與後續路由；27永久限制及R06保留，無重複派工。
E. 三軸欄位全空、正式映射/計分/派工皆未啟用；正式 HTML、cp48/matrix.csv、cp48/candidate.json、計分公式、正式覆層、歷史及原始證據全部不變。
F. 重跑04報告全部135項既有測試（cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py、cp49/test_{ledger,effective,foundation,horizontal_pilot,horizontal_matrix,reconcile_latest,approved_candidates}.py），加新測試涵蓋6筆身分、前值、來源、權限、限制、錯誤及重複套用拒絕、非目標列不變、路由完整性；報告實際數量與失敗，不能以舊測試代替。
G. 兩個不同 PYTHONHASHSEED（17、51）從乾淨副本重建 CSV/JSON，逐位元組一致；報告 SHA-256、命令、實際結果。驗證白名單及凍結 diff、git diff --check、管理連結可解析。
H. 單一工作分支 cp49a/close，單一 PR，推送後重新 fetch 比對 head、逐檔遠端內容與變更範圍；附實際 head SHA、PR 連結、已知限制及失敗記錄。未通過不得宣告結案。

## 7. 交付與停止條件

工程報告持久化於 GitHub；另於 Codex 對話提供繁中短摘要：完成/未完成、主要成果、測試通過/失敗數、重大風險、製作人決策需求、PR與報告連結、可取得實際工時/返工/AI額度（未知標 UNKNOWN）。區分工程測試、理乃驗收、製作人核准、合併及結案。若來源衝突、證據隔離被解除、白名單外改動、基準漂移或測試失敗，停止受影響工作，列明原因；不得自動合併。工時粗估5–15分鐘，不是承諾或實測。

PANZER VOR！
