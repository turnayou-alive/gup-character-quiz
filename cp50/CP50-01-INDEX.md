# CP50-01-INDEX｜題庫意圖繼承與差異索引
日期：2026-12-23（台灣）
核准基準：40b03c843c5b41da4bca78efe34aec0d2bcd916f
建議分支：cp50/intent-index
制度：V2.1

## 1. 製作人正式授權
> 我核准 CP50-01-INDEX 派工方案，剩餘五筆 Hold 依理乃研究建議處置，不新增核心題目選項。請製作完整 Codex 工單並依 V2.1 持久化，沿用既有資料與工程入口，完成題庫、歷史題意及引用限制索引。維持上述六檔白名單及正式產品凍結，不自行裁定題意或採用數值，PR 合併另行核准。PANZER VOR！

CP50-01 已獲製作人啟動授權；本工單僅授權候選查閱索引、測試、報告與單一PR，不授權正式映射、計分、採值、產品接線、合併、結案或 CP50-02。平台安全及工具授權獨立適用。

## 2. 啟動
依 AGENTS.md、PROJECT_STATUS.md、WORKING_PROTOCOL.md、DECISION_LOG.md 與本工單完成七項靜態 HAT；按需查 ROADMAP、FOUNDATION、CHANGE_CONTROL。核准基準至執行 main 預期僅新增本工單；其他漂移停止受影響工作。PR #24 已合併，CP49 CLOSED；本工單取代 CP50 待啟動狀態，不重開 CP48、CP49-00、A–G 或 MGMT-V21。不重盤65人，不新增管理基盤。

## 3. 固定輸入與成果繼承
按 Git blob 核對以下原件：
- gup-v0140-rc04.html bb49837789620368abc8b684e3abbc1b06990bcd：解析 const DB= 至分隔符 ;\nconst D= 的 JSON，65角色、32題、190選項（含關係題 Q28 七選項；不代表核心題）。
- optimization-golden-bank-recovery-01.json e18520e82299d33cbc656e4c8877eae492d9d850：10題、60原始選項。
- optimization-golden-disposition-06.json 01e0400518a483e16a5b9bc7053b6850432bcde2：30 existing-proxy-review、12 hold、18 deferred，歷史不可覆寫。
- optimization-golden-hold-integration-07.json 473aa9daf3a986550f86bad8de3d831f535f6772：12筆歷史整合提案。
- optimization-golden-bank-intent-inventory-01.json 4f442170e3704f3022520bb19aa8c05ed194ac7e：RC01歷史題意盤點，非RC04正式等價關係。
- optimization-golden-bank-source-recovery-01.json 0fb30208364c35f01df393b77d0aef9aa427d47c：V0.11/RC01比較。
- cp48/baseline.json 5f965db3bc895d41cec27df23e5a5cea2bf7a0ee；cp48/candidate.json 3f5eb38004c14f0a51432de37a503cbc00f79bfb；重用 cp48/final_review.py load()，核對既有 L4 及群組規則實際數量與來源，不預填27為實測。
- cp49/CP49G-index.json f2854d0db4ae7de09798e0f3b5a997f1e0e811dc；重用 close_g.build()，驗證輸出與既有索引一致。按 CP49G.permissions 原ID引用，1647原ID，1585具候選引用資格（1496同鍵、87限定、2僅魅力），62無直接引用值。禁止複製第二份數值表。
- optimization-session-semantic-guard-21.json 54c7de9e15e7946c1d94832dff98db245e823e8e：五組17選項為候選衝突，非整組等價。
按需讀 CP47、UX design pillar、character-first selection、voice review、explanation spec、UX QA measurement spec；保留來源及狀態，無須重做歷史研究。

## 4. 企劃處置（Golden qid 為1起、option index 為0起；RC04 qid/index 皆0起）
製作人回饋：剩餘五筆 Hold 閱讀起來沒有感覺，初步不需納入題庫，允許理乃研究；本工單第1節正式核准下列處置。只核准不新增核心選項，不代表新映射已採用：
| Golden ID | 處置 | 邊界 |
|---|---|---|
| 1:1 | 改善既有映射方向 | 軍事知識分享；研究 Q19:0、Q26:0 等既有情境，不新增選項；興趣、知識、專業能力分離 |
| 2:2 | 不採用原選項 | 睡不飽與陪伴不互推，不補麻子體貼值 |
| 5:5 | 不新增 | 嬌小與領袖氣勢可由既有獨立偏好表達；複合理由僅後續候選，不額外計分 |
| 7:1 | 保留歷史研究 | 出場注意屬直接喜愛訊號，不作通用特徵代理、不復活具名鑑別 |
| 7:2 | 整合既有題意方向 | 領袖親和力及團隊日常，禁止重複計分；確切映射待理乃判讀 |

另七筆 Hold 的理乃初步對應（不是語意等價或正式採用）：2:0→19:4、2:3→19:5、5:0→31:6、5:1→31:7、5:2→31:0、5:3→9:0、7:5→19:6。保留歷史提案位置與實際位置的差異。
18 deferred（GQ4/6/8）原文保留，直接具名外型/本命確認及關係題不恢復核心；歷史設計價值可供後續研究。
30代理映射先前機械比對：25個唯一目標，28筆RC02代理文字與RC04相同，2筆變更（2:1、7:0 均指23:0）；7筆與Golden原文完全相同。以上須獨立重算，不把字面相同當語意等價。理乃初步研究方向：2:1、7:0 查19:1同好交流；1:5 一般高光與反差分離，查31:0；3:3 個人反思與團隊變革分離。均待企劃驗收，不自行新增映射。
60筆完整最終企劃處置尚未完成，未核定者標明待理乃判讀；歷史狀態與現行候選建議分欄，禁止自動裁定。

## 5. 最小輸出
每筆Golden保留原qid/index、原文、題目、類型、cap、歷史處置、原代理與Hold提案引用、實際RC04目標（若可定位）、文字差異、企劃處置來源及狀態。每筆RC04保留qid/index、原文、維度、tags、op、題組/late/broad等原欄位與來源；區分核心候選與關係題，不能只憑維度推定執行路徑。
沿既有 L4 原ID查閱規則、原始來源、適用限制及群組；未能機械連結者列明缺口，不造ID、不用關鍵字相似度自動裁定。不要求1585筆全映射；未映射不派工。只保存引用、必要查閱欄位與統計，不重建參數表。G01–G03保留條件選鍵 selected=null、combine=false；27永久限制、六跨列限制、R06、F六證據缺口及五核准隔離維持。三軸全null，adopted/scoring/formalMappingEligible/dispatch維持false，不補零。
UX承接：角色本命辨識而非人格配對、高資訊密度情境、8–10總題與最多8有效鑑別（計數待核）、多選最多一半、後段兩道動態鑑別、聲音題條件保留、TOP1–5/6–10/2–5意外推薦、L5具體理由、本地自願JSON玩家回饋。題庫去重與計分分離；已展示未選或跳過也算展示；本輪僅索引，不實作guard或產品。
## 6. 六檔白名單
理乃先在main新增本工單 cp50/CP50-01-INDEX.md；Codex不得修改本工單。Codex工作分支僅：
- cp50/build_intent_index.py（新增）
- cp50/test_intent_index.py（新增）
- cp50/CP50-01-index.json（新增）
- cp50/CP50-01-REPORT.md（新增）
- PROJECT_STATUS.md（修改：CP50-01工程送審及入口，不宣告結案或啟動後續）
其他全部路徑/模式/類型/Blob不變，尤其正式HTML、RC04、矩陣、公式、角色資料、舊程式測試、管理制度及裁定索引。必要擴權先停並提案。單一PR，合併另核。

## 7. 驗收
A 固定基準、輸入Blob、60唯一Golden ID及原文、30/12/18分類；32題190選項與RC04逐項一致、65角色；不把關係題當核心。
B 重算30代理/25目標/28同RC02文字/2差異/7同Golden文字，七Hold對應及五正式處置來源正確；18延後保留；歷史與候選分離，無自動等價或最終處置捏造。
C L4及群組、CP49G引用可追溯；實際數量與缺口報告；拒絕重複ID、缺失來源、錯誤指標、隔離轉有效、越權引用、三軸補值及正式旗標啟用。G01–03不提前選鍵。
D 依 cp49/CP49G-REPORT.md 逐套重跑182項既有測試，加本輪測試；記命令、通過與失敗；失敗停止送審，不放寬既有測試。
E 兩個乾淨副本以PYTHONHASHSEED 17/51重建索引，與提交版逐位元組一致，記SHA256與耗時。git diff --check；核准基準至執行基準僅本工單，執行基準至head四增一改；全Git tree非白名單路徑/模式/類型/Blob一致。檢查相對連結及推送後回讀。
F 雙軌交付：GitHub工程報告與繁中對話摘要，含PR、base/head、mergeable、實際工時、返工、AI額度（未知UNKNOWN）、完成/未完成、風險；工程實測與理乃獨立驗收分離。工程預估5–15分鐘非實測。未完成60筆企劃最終處置，不宣告CP50-01結案。

PANZER VOR！
