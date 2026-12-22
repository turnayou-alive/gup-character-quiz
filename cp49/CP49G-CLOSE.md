# CP49G-CLOSE｜參數引用整合與權限驗收工單

日期：2026-12-22（台灣）
核准基準：02d0773c5fb2602079c206270f9b1a5cb87f4a77
建議分支：cp49g/close
制度：V2.1。CP49G 工程已核准；合併、階段結案、正式產品採用及 CP50 啟動各不在本次授權。

## 1. 製作人正式裁定及授權

> 我核准 CP49G-CLOSE 參數整合方案，整批核准469筆歷史候選作為CP50可引用的候選參數來源，其中386筆依同鍵引用、83筆保留歸屬限定。不重審既有數值，不強制三軸賦值，三組條件選鍵移交CP50，不解除證據隔離。請持久化正式裁定及完整Codex工單，依上述白名單完成工程、測試與單一PR送審，合併及結案另核。維持正式產品凍結，不啟動CP50。PANZER VOR！

本裁定為整批候選引用授權（CP49G-BATCH-01），取代 CP49B authorityReview 的待整批權限核對狀態，不追認歷史候選為逐值製作人核准，不代表正式產品採值。原權限、原值、證據、歸屬與歷史保持。專案核准不取代平台安全、工具權限、連接器授權及使用者確認。

## 2. 啟動及固定輸入

依即時 AGENTS.md、PROJECT_STATUS.md、WORKING_PROTOCOL.md、DECISION_LOG.md、本工單完成七項靜態HAT，按需讀 ROADMAP.md、FOUNDATION.md 及相關依賴。不重做新對話盲測或管理基盤。核准基準至執行 main 預期僅新增本工單；其他漂移停止受影響工作。PR #23 已合併（329bb53dc1fece8217d4fdfacf1eeac835707cc2），F 正式結案；啟動基準開放PR 0。先前未啟動G的狀態由本次授權取代。

重用 close_f.build()，驗證 CP49F-index.json（Blob 222bbe617ada7aeec99c89351e61c557e8e9a4b5）及重建位元組；CP49DE-CLOSE-index.json Blob 3d232624561a7f3f86dab5ece5b1f90bde4130bc，R06 decisions.json Blob cedbf0641cb48764084b0e8f5fe25873c192e901。CP49B-01-REPORT.md 為分類、語義與G待辦依據；CP49F-REPORT.md 為172項既有回歸來源。固定本工單Blob，沿原ID查必要原件。65角色（characterId 0–64；非個人列 null 不算新增角色）、1647原ID，保留F頂層全部欄位及歷史快照。

## 3. 參數整合輸出規格

新增 CP49G 區塊及按原ID索引的引用資格視圖，不改原 rows、classes、authorityReview、uses、decisions、CP49F 等欄位。每個原ID唯一，引用原列與有效裁定（JSON Pointer 正確轉義，只切第一個#）。區分數值來源、候選引用資格、原始 authority、此輪批次授權、使用條件、正式採用/計分狀態；不能只憑數值非空判定資格。以原值引用或精確衍生值，禁止重評及重複計分。

| 原分類 | 筆數 | G處理 |
|---|---:|---|
| baseline | 1102 | 原基準引用，非新核准，保留原限制 |
| historical same_key | 386 | CP49G-BATCH-01 整批允許CP50按原鍵引用 effective，保留歷史authority |
| historical scope_review | 83 | 同批授權限定引用，保留 scope、targets、members、mixed、原限制；不得作無條件個人分數 |
| direct | 8 | 精確繼承既有核准、來源及 futureMappingValue |
| scoped | 4 | 繼承原核准/接受及限定用途，不改成個人值 |
| isolated | 64 | 原隔離不變；按下面D/E/F覆層另表達最新處置，不復活歷史值 |

歷史集合必須精確等於 authorityReview.ids（469唯一ID，386 same_key、83 scope_review，均 historical_record、有效值非null、原 approvalRef 與 futureMappingValue 為null），批次權限只新增於G視圖，不覆寫原列。批次權限待核0，不派469新工單。限定候選可供符合語義及歸屬的CP50題意選擇，但不可在尚未選定題意時展開成個人分數。基準與原有直接候選不得自動升格為三軸值。候選引用資格不是正式映射資格。

最新裁定優先處理，不把原隔離行當全部仍待審：
- D/E 八筆：沙織戀愛憧憬0.95、麻子早起困難0.90，為核准魅力候選可供CP50查閱引用，依原裁定用途限制，不改原隔離列或啟用effective；五筆 reference 僅沿既有九個ID及各目標權限查閱，不給舊鍵複製值；妙子 description 不計分。保留 separateContext 不合算。
- F 十筆：F01 0.50、F02 0.75 核准但證據隔離；F04–07 unknown、F03/F08–10 excluded；均無可用個人計分值，不復活0.85假設或用0替代null。三筆限定愛里壽關愛只引用原0.95歷史列及方向，遵守新批次授權的原scope；不合算反差0.45，不新增特徵。F的10原始路由歷史、6實際剩餘證據及3舊核准隔離分列。三筆舊核准0.95/0.90/0.90及兩筆F新核准值維持隔離，原證據條件不變。
- 所有64原隔離、27永久限制、六跨列限制及R06原件不改。排除、未知、描述、引用、隔離與候選來源應明確不同；不可把可查閱核准值當可直接計分。若引用資格與原限制衝突，以限制優先並列具體例外，不擴大授權。
- 三軸 absoluteAbility / relativeAbility / appealRepresentativeness 仍全null；語義沿CP49B，非三種加總權重，不做正規化、排名、填空、推導或強制分布。
- adopted、scoring、formalMappingEligible、dispatch 均 false；不建立正式題目映射、不接線產品、不啟動CP50。

## 4. 三項條件選鍵移交（兩個歷史群組，三個案例）

完整保留 mappingQuestions 原件，G新增CP50條件移交引用，不提前選定實際題目，不合算同題相同魅力：
| ID | 通用鍵 | 原子鍵 | 原值與使用邊界 |
|---|---|---|---|
| G01 | L2/13/a/showcase | 13:/character/proposedDetailed/8/reconnaissance:13:reconnaissance | 0.90/0.70；一般展演vs偵察參與；mixed非獨立偵察 |
| G02 | L2/36/a/showcase | 32:/rosehip/details/1:36:high_speed_tactical_highlight | 0.85/0.95；一般展演vs高速戰術；指揮駕駛共同貢獻不可拆為個人 |
| G03 | L2/13/p/skill | 14:/erwin/detailCandidates/tactical_application:13:tactical_application | 0.90/0.90；一般專長vs戰術運用；不證發明權 |

只在CP50實際同題引用兩者時依題意選鍵，限定原歸屬，不重審值、不任意加總。記錄條件式防重與來源，不宣稱CP50映射完成。

## 5. 交付白名單

本工單由理乃獨立持久化至main。Codex工作分支僅四增二改：
- cp49/close_g.py：重用close_f.build()，固定輸入、產生確定性按ID候選引用視圖。
- cp49/test_close_g.py：完整性、批次權限、覆層、限定歸屬、隔離、選鍵及錯誤輸入測試。
- cp49/CP49G-index.json：完整繼承F索引，只新增CP49G區塊，參數來源、資格、限制及待辦可機械查閱。
- cp49/CP49G-REPORT.md：實測、驗收證據、未決、工時及交付。
- PROJECT_STATUS.md：更新G送審、CP49待結案及最新入口，明確區別歷史469與已完成權限核對；不宣告結案。
- DECISION_LOG.md：追加本工單及CP49G-BATCH-01正式裁定索引，保留原文與取代關係，不複製數值表。

其他文件（含本工單、正式HTML、cp48/matrix.csv、cp48/candidate.json、計分公式、原台帳、歷史、既有工程測試、管理制度）凍結。單一PR，合併及結案另核；擴大白名單需另核。

## 6. 驗收

A 固定基準、原1647唯一ID及65人（排除null）、全部F原欄位/DE八筆/F十筆/歷史逐項等同。
B 469唯一ID完全等於原集合、386/83分類精確，批次引用授權與原authority分離，值精確且不重評；權限待核0。
C 1102/8/4/64原分類無變更，每原ID恰一引用資格處置；限定對象與團體不外推。最新覆層優先且非採值，五筆引用、描述、四未知、四排除及核准隔離語義正確；F六未決、三舊兩新隔離保留；拒絕錯誤權限、缺漏、重複、漂移及隔離轉可計分。
D 三條件選鍵原ID、值、scope與來源精確；只移交CP50條件，不提前映射；三軸全null、四旗標false、27永久限制/六跨列/R06不變。
E 重跑CP49F-REPORT.md列172項既有測試（不得放寬），加本輪測試，記逐套命令及通過/失敗；失敗停止送審。
F 兩個乾淨副本以PYTHONHASHSEED 17/51重建，與提交索引逐位元組一致，記SHA256與耗時。
G 核准基準到執行基準僅本工單，執行基準到head四增二改；完整Git tree非白名單路徑/模式/類型/Blob不變；git diff --check、相對連結、錨點及推送後回讀。
H GitHub報告及繁中對話摘要雙軌交付：PR、base/head、mergeable、實際工時、返工、AI額度（未知UNKNOWN）、完成/未完成及風險；區分工程實測與理乃後續獨立驗收。預估工程5–15分鐘非實測。不預填合併/結案，不啟動CP50。

PANZER VOR！
