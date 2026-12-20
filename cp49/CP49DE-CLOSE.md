# CP49DE-CLOSE｜個性與角色弧光結案整合

日期：2026-12-20（台灣）
Repository：turnayou-alive/gup-character-quiz
核准基準：57a6884a32923d63efab48c7c93009148ab75ed7
工作分支：cp49de/close

## 1. 製作人裁定與本輪範圍

製作人 CP49D 原話：
> CP49D 企劃回饋：沙織戀愛憧憬 0.95；麻子早起困難 0.90；妙子不察言觀色 保留描述，暫不計分。其餘四筆依既有特徵繼承方案處理。

本輪授權原話：
> 我核准 CP49DE-CLOSE 派工方案，五十鈴華直接繼承既有校正成果。請製作完整工單，持久化 D/E 八筆企劃裁定與歷史驗證結果，交由 Codex 醬整合。維持正式產品凍結，PR 合併另行核准。PANZER VOR！

目的：整合已完成的D/E企劃裁定及歷史驗證，交付可重現的唯讀結案查閱結果。不重評角色、不另做65人考據、不將歷史候選追認為正式值。工程完成後由理乃驗收，製作人另核合併及結案。

## 2. 基準與繼承

依 AGENTS.md、PROJECT_STATUS.md 首段、WORKING_PROTOCOL.md、DECISION_LOG.md、ROADMAP.md 及 FOUNDATION.md 恢復。CP49A/B/C 已結案，PR19/20已合併；最新狀態文件記錄CP49C歷史驗證及明示核准，其他管理文件仍有舊送審文字，本輪同步。核對即時main與開放PR；若自核准基準僅新增本工單，記錄新SHA後沿用，其他漂移先確認。
重用 cp49/score_inheritance.py build()、cp49/close_candidates.py build() 及既有測試；CP49B-01-index.json Blob 334c9f583af8e24a591b31da865d96b11e6d0a5a；CP49A-CLOSE-index.json Blob b8569dba5b4081d29fa4c89b0b74979991742602。原1647 ID、65人，A1583/B43/E21；繼承分類8直接、4限定、1102基準、469歷史、64隔離。此為不可變的前輪快照，不覆寫。D 530、E 333是原A組維度筆數，非全部個性/弧光原子魅力，另有未指定維度200筆。原18待處理路由D7/E1/F10，3核准隔離及6跨列限制原樣保留至F。本輪僅解決指定八筆。

## 3. 八筆裁定（原ID不變）

以下新數值指魅力代表程度的候選值，非客觀能力或正式計分權重。保留原CP15記錄、未知狀態、歷史鏈及來源；透過新的裁定覆層／結案查閱索引表示目前狀態，不回填歷史。兩筆核准候選可供後續G/CP50審查，不自動連接測驗或填寫三軸。其餘五筆使用明確引用，不複製既有值到舊鍵，不把不同語義宣告完全等價。

| 原ID | 裁定 | 來源與限制 |
|---|---|---|
| 15:/details/0:1:romance_enthusiasm | 核准候選0.95 | 沙織戀愛憧憬；CP15官方設定、製作人本輪裁定；不等同戀愛經驗、能力或喜劇魅力，不自動合算 |
| 15:/details/4:4:morning_difficulty | 核准候選0.90 | 麻子早起困難；CP15官方設定、製作人本輪裁定；不等同懶惰或悠閒，也不自動新增反差分數 |
| 15:/details/6:9:social_blind_spot | 描述保留，暫不計分 | 妙子偶爾不察言觀色；原值null，無新分數，不由吐槽或車組表現推定 |
| 15:/details/3:4:academic_talent | 既有成果引用 | L2/4/p/talent (1.00)、22:/details/11:4:rapid_learning_talent (1.00)；學業成績、快速學習、駕駛技能不同，不把任一值直接賦予舊鍵 |
| 15:/details/9:12:roman_history | 既有成果引用 | 28:/details/0:12:roman_history_knowledge (1.00)；保留興趣/知識語義差異 |
| 15:/details/10:13:wwii_german_history | 既有成果引用 | 12:/erwin/proposed/wwii_german:13:wwii_german (1.00)、13:/character/proposedDetailed/0/military_history_knowledge:13:military_history_knowledge (1.00)；興趣與知識不重複加分，不外推戰術發明 |
| 15:/details/11:15:bakumatsu_history | 既有成果引用 | 28:/details/5:15:bakumatsu_history_knowledge (1.00)；興趣與知識分離 |
| 15:/details/1:2:flower_arrangement_self_expression | 既有成果引用 | 24:/characters/1/details/artistic_self_expression:2:artistic_self_expression (1.00)、24:/characters/1/details/personal_aspiration:2:personal_aspiration (0.95)、24:/characters/1/details/cross_domain_creative_inspiration:2:cross_domain_creative_inspiration (0.95)。CP22/24；花道能力1.00、獲得認同0.95（限定方向）、集中力0.95另保留；不合算、不復活已取代CP22藝術自我表達舊鍵 |

五筆引用保留其現有authority/scope/eligibility，非新逐值核准。若實際原ID或來源不符，停止受影響項，回報而非猜測修正。

## 4. 理乃已完成的歷史驗證（2026-12-20）

以 GitHub 固定基準唯讀取得 HTML/JSON，程式解析 const DB 的 JSON，依角色ID/維度/標籤比對 fuzzy，逐條重播 CP48 L2 history.old/value，核對原子資料及新增裁定。此為理乃實際執行的 JS 比對結果，非Codex重跑或全面企劃審批；CP03起點為復原版而非遺失原版。
- 起點 focus-v0140-recovery-16.html（Blob 1ccc8672e153988e70fe029af45ae48341f57dc5）；RC04 gup-v0140-rc04.html（Blob bb49837789620368abc8b684e3abbc1b06990bcd）；cp48/candidate.json L1/L2/L3；CP49A-CLOSE索引。
- D：487→499，13新增/9變更/1移除、477不變。feature-v0140-04-core-calibration-humor-recognition-01.json 的校正rows重播覆蓋22個差異；optimization-rc02-scene-mapping-04.json characterChanges 的大吉嶺odd=0.25覆蓋最後1筆。移除沙織humor是移除會員資格，非0。499筆RC04與L1完全一致。
- D：L1→L2 521筆，22新增/83變更/416不變，131個帶history特徵的old/value鏈及終值均吻合（含保留/撤回）。L2→CP49A 531筆，519同鍵值、2修訂（忍calm/composed各0.4→核准0.75；原隔離effective=null與recorded=0.4區別），10個既有L3原子ID及值吻合（CP18八筆、CP38兩筆）。530 A、1 B隔離（L2/6/p/talent），非遺失。
- E：280→296，16新增/1變更/279不變。feature-v0140-04-narrative-integration-plan-02.json facets重播16筆；optimization-rc02-scene-mapping-04.json 大吉嶺reveal 0.4→0.25，全部差異吻合。296筆RC04與L1完全一致。
- E：L1→L2 322筆，26新增/81變更/215不變；124個history鏈及終值吻合。L2→CP49A 338筆，320同鍵值、16個CP18 L3既有ID及值吻合、2差異（米卡showcase 0.90→0.95；安丘比showcase recorded 0.95、核准0.90、effective null且D-02限制保留）。333 A、4 B撤回（L2/34/a/recognition、L2/6/a/showcase、L2/61/a/chemistry、L2/62/a/chemistry）、1 E核准隔離。無無法解釋差異。
- 華 CP24 原件 optimization-ankou-turtle-user-calibration-24.json characters[1] 明載製作人對花道力量感、快速成果及獲得認同方向之意見。CP22→24藝術自我表達取代鏈、個人志向及跨領域啟發均已查閱。
- CP49C前輪驗證及核准已記於PROJECT_STATUS.md，維持結案，不重做。
可將上述摘要與來源固定到工程報告，必要時以既有程式／小型唯讀斷言複核，不展開新盤點工程。若複核出現差異，明示實際結果與限制，不偽稱獨立驗證。

## 5. 工程交付與白名單

新增四檔：
- cp49/close_de.py：重用既有繼承入口，載入並檢查本輪八筆固定裁定，產生唯讀結案索引。原快照不變，輸出可回溯原ID、原值、來源、裁定理由與引用；可將機器裁定定義放在程式常量，工單為權限原件。
- cp49/test_close_de.py：驗證原快照、八筆裁定、引用、隔離、路由與不變性。
- cp49/CP49DE-CLOSE-index.json：可重現結案視圖，八筆處理互斥，保存完整舊歷史引用；明示兩新核准候選、五既有引用、一本描述；新視圖D/E剩餘0，F原10及3核准隔離、6限制完整保留。
- cp49/CP49DE-CLOSE-REPORT.md：實際工程、裁定、來源驗證、測試與限制、下一步。

既有檔案僅同步 AGENTS.md、PROJECT_STATUS.md、ROADMAP.md、FOUNDATION.md、DECISION_LOG.md、WORKING_PROTOCOL.md 六份管理文件。更新 CP49B/C已結案及CP49C來源驗證、D/E本輪核准與送審、最新入口；不提前宣告本輪結案生效。其他檔案凍結，包括正式HTML、矩陣、計分公式、原候選、原索引、舊測試、R06、台帳及歷史證據。任何擴大範圍另核；只提交一個PR，合併另行核准。

## 6. 驗收

A. 原1647 ID保留，原快照不變；八筆原ID與D/E路由完全吻合，2/5/1互斥；所有引用存在、值與歸屬不變。B. 新值精確0.95與0.90，僅新候選裁定，不把原null改成0，不替五筆引用賦值，描述項仍不計分；所有三軸空值、正式採用/計分/映射/派工關閉。C. D/E剩餘缺口0，F原10+3核准隔離及6跨列限制不變，R06及27永久限制不變；不重派469歷史候選，保持G批次權限與三項條件選鍵。D. 工程報告保留理乃實際驗證與來源、限制，區分Codex測試，不重做角色考據。E. 既有155項回歸全部重跑，加本輪必要測試；兩個不同PYTHONHASHSEED（17、51）重建逐位元組一致，記錄命令、通過數、SHA及耗時。F. 白名單4新增6修改，git diff --check、管理連結、凍結範圍，單一PR推送後回讀head與變更。若失敗或重大漂移，停止受影響項並回報。

## 7. 雙軌回報

GitHub工程報告與PR記錄基準/head、分類、剩餘缺口、測試、耗時、返工、AI額度（未知標UNKNOWN）。Codex對話另給繁中精簡摘要及PR/報告連結。預估工程5–15分鐘（非實測）。理乃驗收後製作人另核合併與結案；CP49F/G、CP50本輪未啟動。

PANZER VOR！
