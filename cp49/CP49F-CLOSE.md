# CP49F-CLOSE｜定向證據處置與結案工程工單

日期：2026-12-22（台灣）
核准基準：87519fee5e95399d30095ee720cbf867e7e1bf70
分支建議：cp49f/close
制度：V2.1。已核准工程執行，合併及結案另核。

## 1. 製作人裁定原件

> CP49F 製作人批審結果：
> F01 艾爾文／戰術發明能力：0.50
> F02 河嶋桃／學生會協調能力：0.75
> F03 河西忍／短氣、容易急躁：不採用
> F04 安曇／時尚興趣：保留未知
> F05 惠／可愛小物偏好：保留未知；補充：超喜歡愛里壽
> F06 安曇／可愛小物偏好：保留未知；補充：超喜歡愛里壽
> F07 留美／可愛小物偏好：保留未知；補充：超喜歡愛里壽
> F08 惠／一般照顧特質：不採用
> F09 安曇／一般照顧特質：不採用
> F10 留美／一般照顧特質：不採用
> 請依上述結果整理企劃裁定，尚未審定項目不要自行補值。

> 我核准 CP49F-CLOSE 工程派工方案，請持久化本次10筆製作人正式裁定及補充原話，製作完整 Codex 工單。依 V2.1 直接繼承已審定成果，保留三筆既有核准隔離及證據限制，完成工程整合、回歸測試與單一 PR 送審。合併另核，維持正式產品凍結，不啟動 CP49G。PANZER VOR！

以上取代 [研究工單](CP49F.md) 的初步處置建議，不改寫其歷史。依 V2.1 Single Approval 直接實作，不將已審定項目退回待核准。專案核准不取代平台安全、工具、連接器或使用者確認要求。

## 2. 基準與讀取入口

從即時 main AGENTS.md、PROJECT_STATUS.md、WORKING_PROTOCOL.md、適用裁定與本工單開始，完成七項靜態 HAT。核准基準至執行基準預期僅新增本工單；其他漂移先停止並回報。PROJECT_STATUS 舊稱 F 未啟動屬本次授權前狀態。CP48、CP49-00、A–E、MGMT-V21 已結案。重用 close_de.build()、其既有依賴與測試。CP49DE-CLOSE-index.json Blob 3d232624561a7f3f86dab5ece5b1f90bde4130bc；CP49F.md Blob b99cce70bb3f2a5ef913cc32e8764c8c263cd4e8；decisions.json R06 Blob cedbf0641cb48764084b0e8f5fe25873c192e901。

## 3. 十筆機器處置規格

| 批審ID | 原ID | action | approvedCandidate | 限制 |
|---|---|---|---|---|
| F01 | 14:/erwin/detailCandidates/tactical_innovation:13:tactical_innovation | candidate | 0.50 | 魅力代表候選；個人發明權未核實，保留隔離與原條件，不改戰術運用 |
| F02 | 15:/details/5:7:student_council_coordination | candidate | 0.75 | 魅力代表候選；與會長協作證據有限，不認定普遍能力，不解除原歸屬限制 |
| F03 | 15:/details/7:10:short_temper | excluded | null | 不採用非零分，保留官方歷史描述；calm/composed 各0.75不變 |
| F04 | 44:/characters/2/atomic_details/fashion_interest:58:fashion_interest | unknown | null | 個人時尚興趣未核 |
| F05 | 45:/prior_user_calibration/57/cute_small_things_preference:57:cute_small_things_preference | unknown | null | 超喜歡愛里壽，不外推；舊0.85僅歷史假設 |
| F06 | 45:/prior_user_calibration/58/cute_small_things_preference:58:cute_small_things_preference | unknown | null | 同上，獨立原ID |
| F07 | 45:/prior_user_calibration/59/cute_small_things_preference:59:cute_small_things_preference | unknown | null | 同上，獨立原ID |
| F08 | 45:/prior_user_calibration/57/general_caretaking:57:general_caretaking | excluded | null | 不採用，不推定母性 |
| F09 | 45:/prior_user_calibration/58/general_caretaking:58:general_caretaking | excluded | null | 不採用，不推定母性 |
| F10 | 45:/prior_user_calibration/59/general_caretaking:59:general_caretaking | excluded | null | 不採用，不推定母性 |

2 candidate / 4 unknown / 4 excluded，企劃待審0。每筆保留原路由、歷史列、來源、限制、裁定ID、工單指標及處置理由。新候選只在F處置覆層記錄，原1647 rows 不變；effective、三軸及正式採用不得因核准而啟用。F01/F02 的企劃值已核准，證據資格仍受限，無需重審值。未知保持研究未決與可追溯條件，excluded為不採用處置而非0或宣告事實不存在。不得將研究處置完成冒充證據已核實；分開呈現企劃處置完成與剩餘證據，保留全部十筆原始路由快照及實際剩餘證據路由（至少F01/F02/F04–07仍受限）。不得新增未授權的正式覆層事件或改既有台帳狀態。

補充原話對應三筆既有 directed 0.95：45:/prior_user_calibration/{57,58,59}/specific_captain_doting:{57,58,59}:specific_captain_doting（逐一對應同一ID），target 56 愛里壽；直接引用原列、原權限、原方向，不提高、不複製、不追認歷史值為新逐值核准。另有既有 directed 0.45 原件不變，不合算。不得重派469筆。

## 4. 保留限制

三筆既有核准隔離：安丘比偵察0.95、通用高光0.90、米卡臨機指揮0.90；原ID、值、歸屬、effective=null與限制不變。六項跨列限制及27永久限制全部保留，D-02、D-06、R06不改、不重問或重播。研究工單為前次文字研究記錄，未直接播放原作；不將二手線索或製作人魅力數值視為新原作證據。G的469筆整批權限、兩組三條件選鍵完整不變。正式 HTML、矩陣、公式、角色資料、歷史、既有工程與測試凍結。不啟動G或CP50。

## 5. 工程交付與白名單

以本工單為核准輸入，新增：
- cp49/close_f.py：重用 close_de.build()，驗證固定原件及十個原ID，產生可重現唯讀處置視圖。
- cp49/test_close_f.py：測試裁定對應、歷史不變、未知/排除語義、隔離及路由繼承。
- cp49/CP49F-index.json：完整繼承DE視圖，新增具名F處置區塊；明示企劃待審0、未決證據及保留限制，不覆寫DE決策。
- cp49/CP49F-REPORT.md：工程實測、資料來源、限制、交付及成本。
僅修改 PROJECT_STATUS.md（F送審，未結案）及 DECISION_LOG.md（本工單裁定索引、取代研究建議與權限；不複製數值表）。其餘檔案均不得修改，含本工單及 CP49F.md。單一工作分支、單一PR，提交推送與回讀；合併、結案另核。若須擴大範圍先停止回報。

## 6. 驗收

A 原1647 ID及rows、DE八筆裁定、來源、分類、歷史與權限完全一致。
B 十筆原ID完整互斥，2候選/4未知/4不採用，值0.50/0.75精確；無未審定補值，無0取代null。
C 三筆舊核准隔離全欄一致，兩筆新候選證據限制保留，不啟用effective。
D 六跨列限制、27永久限制、R06及G權限/選鍵不變；三筆關愛0.95原列不變、正確引用且不新增重複分數。
E 原證據路由可追溯；處置完成、未決證據、排除明確分列；所有三軸null、scoring/adopted/formalMappingEligible/dispatch=false。
F 重跑 CP49DE-CLOSE-REPORT.md 的163項既有回歸，新增F專屬測試，逐套列實際命令、通過/失敗數；失敗停止送審，不放寬測試。
G 使用兩個乾淨副本、PYTHONHASHSEED 17/51 產生F索引，cmp與提交索引一致，記SHA256及耗時；不提交臨時生成物。
H 核准基準至執行基準只有本工單；執行基準至head六檔白名單（四增二改），完整Git tree非白名單路徑、模式、類型、Blob不變；git diff --check、管理連結及推送後回讀。
I 報告區分原研究、工程實測與獨立驗收；不得預填理乃驗收或製作人合併/結案。雙軌回報：GitHub報告及繁中對話摘要，含PR、head/base、mergeable、成果、待辦、測試、風險、實際工時、返工及可得AI額度（未知UNKNOWN）。預估工程5–15分鐘，非實測。

PANZER VOR！
