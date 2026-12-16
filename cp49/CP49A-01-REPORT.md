# CP49A-01｜知識、專業能力與展演高光橫向試作

2026-12-16，工程驗收完成，待理乃審查比較格式與證據界線。僅比較，不調分、不採值、不派工。

## 交付與基準

- [正式工單](CP49A-01.md) Blob `aba03943def6b930527fd187dac317f39d53e563`。原核准基準 `ba04e520b1ef889d590b4daaddbe4aaf144e076d` 即 PR #14 合併點。啟動時 GitHub 查得 #14 MERGED、無開放 PR。實際 main `dabb8992bcf5669cf7d57f83b3e45687bc861d88` 僅新增工單。繼承 V2、D-06、D-07 及 CP49-00 結案成果。本輪授權僅限試作。
- 分支 `cp49a/horizontal-pilot`，實作提交 [720fd3093e8b0c5cb6ddd4583d462468c18ab998](https://github.com/turnayou-alive/gup-character-quiz/commit/720fd3093e8b0c5cb6ddd4583d462468c18ab998)。[本分支唯一 PR](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49a%2Fhorizontal-pilot) 說明列最終送審 SHA。合併另核。
- 新增 [CSV 查閱表](CP49A-01-pilot.csv)、[JSON 證據索引](CP49A-01-pilot.json)、[唯讀產生器](horizontal_pilot.py)、[回歸測試](test_horizontal_pilot.py) 及本報告。沿用 final_review.load() 的角色與末端審查、candidate.json 的原值、matrix.csv 的 L2 鍵及 effective.load(previous=可信前版) 的狀態。既有工具沒有將每筆 L3、同角色兩個 L2 對照欄及 R06 問題索引放在同一列，故只新增投影與驗證。

## 理乃查閱方式

先按 CSV 的 axis 比較，再以 detailId 查 JSON 的 samples，依 characterId 讀 characters 下的 L2 修訂鏈。issues 以原 ID 查原文、有效狀態、事件、關聯、限制與正式剩餘工作。directIssueIds 只收同角色同標籤的歷史細項，contextIssueIds 是角色盤點或適用限制，L2 各自保留問題 ID。沒有直接問題的細項留空，不借用父項狀態。引用的 14 個問題 ID 包含 5 主項、9 子項，均為既有紀錄。

L3 未提供獨立基準或維度，因此這批 baseline 與 dimension 均空。CSV 空欄對應 JSON null 或無引用，請搭配 state 閱讀。L2 的 p/skill 和 a/showcase 是同角色背景，重複出現在多列，不可累加、回填 L3 或視為正式映射。歷史鏈保留舊候選及 supersededBy。取證用 file 與 pointer，勿把經轉換的 detailId 直接當原始 JSON 路徑。contextOnly 僅作脈絡；個人、團體與不可拆分觀察另看 evidence.layer 和 limitation。

### 為何選這四人

優花里提供三軸交叉對照，艾爾文補入另一知識領域、團隊運用與歸屬不明，柚子可同時呈現有效技能與撤回紀錄，玫瑰果檢查已結案的車組限制。依這些差異選取 8 筆有效候選與 2 筆隔離對照，不依強度設門檻。無法據此推估其他角色。

|比較軸|現有 L3 候選|應由企劃判讀的差異|
|---|---|---|
|知識|優花里 tank_knowledge 1.00；艾爾文 military_history_knowledge 1.00|優花里 CP15 空值經 CP22、24 保留修訂鏈。相同數字涉及不同知識領域，是否只並列領域、避免當成共通能力排名？|
|專業能力|優花里 tank_role_skill 0.65；柚子 driving_skill 0.70；艾爾文 tactical_application 0.90|優花里 L2 skill 從缺鍵經 0.90、0.95 到 0.65。艾爾文 CP14 指令觀察與團隊改編的來源不同，尚無法核定個人發明。是否分開查閱職務操作及團體運用？|
|展演高光|優花里 solo_reconnaissance 1.00；艾爾文 reconnaissance 0.70；玫瑰果 high_speed_tactical_highlight 0.95|優花里 L2 showcase 為 0.65，不能直接用偵察細項覆蓋。共同偵察不預設與個人偵察同場。玫瑰果 L2 showcase 由 0.40 至 0.85，車組演出不得歸為個人駕駛。是否將 mixed 限制置於比較表前欄？|
|隔離對照|艾爾文 tactical_innovation 未知；柚子 unexpected_driving_talent 撤回|發明權證據不足。柚子 CP22 舊 0.95 經 CP24 撤回，L2 showcase 亦撤回。均留 null，不視為零，無後續階段建議。|

上述差異是不同層級及證據範圍的審查提示，未發現正式裁定衝突。item/CP31/holds/3 已 RESOLVED，仍保留不歸個人駕駛的永久限制。CP15/rows/13/traits/3、17 已 SUPERSEDED，不重派。既有方向與歷史提案見 directions，CP17 scale 原則不構成逐值核准。未獨立查證原作。

suggestedStage 僅建議日後在 CP49B 檢視知識及技能強度的可比性、在 CP49E 區分展演與弧光。作用對象為比較問題，非原 ID 的重開或路由變更。未啟動 B–G 或 CP50。未重新詢問作品範圍，未追加 R06。

## 工程驗收 A–I

|項目|檢查與結果|
|---|---|
|A|通過。核對雙基準、工單 Blob、PR 及正式資料來源。可信 R05 `bc0b99700d4f5448a9710fc0713767a0477c0498` 的 158 事件保留於 R06 共 159 事件，Blob `cedbf0641cb48764084b0e8f5fe25873c192e901`。|
|B|通過。10 個唯一末端 detailId 可回查，4 位角色姓名、ID 及 8 組 L2 鍵相符。|
|C|通過。分列基準、候選、歸屬及證據狀態，未知、撤回未補值。|
|D|通過。原始檔案指標、前後修訂鏈、角色及問題 ID 均核對。|
|E|通過。正式狀態及永久限制保持，已結案與已取代項目無剩餘派工。|
|F|通過。兩個種子各生成兩種格式，逐位元組與提交檔相同。|
|G|通過。既有 97 加新增 8，共 105 通過，0 失敗。|
|H|通過。完整差異限白名單五個新增檔，既有程式、台帳、覆層、快照、正式 HTML、矩陣、公式與提案均無差異。|
|I|本報告、製作人簡報及單一 PR 交付。待理乃驗收，製作人合併核准另行取得。|

### 重現與測試

需完整 Git 歷史以取可信前版。於獨立基準副本放入四份試作檔，執行以下命令。既有 build 僅在臨時副本執行，驗後既有檔案 git diff 為空。

```bash
set -eo pipefail
tmp=$(mktemp -d)
for seed in 17 51; do
  for fmt in csv json; do
    PYTHONHASHSEED=$seed python3 -B cp49/horizontal_pilot.py "$fmt" > "$tmp/$seed.$fmt"
    cmp "$tmp/$seed.$fmt" "cp49/CP49A-01-pilot.$fmt"
  done
done
sha256sum cp49/CP49A-01-pilot.*
for f in cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py cp49/test_{ledger,effective,foundation,horizontal_pilot}.py; do
  python3 -B "$f"
done
git diff --exit-code
```

按以上順序通過 22、6、8、8、8、8、9、11、10、7、8。build 內部兩輪只算一次。新增測試涵蓋現行 ID、矩陣分層、原始證據、混合歸屬、隔離、R06 限制、問題引用與成品一致性。

- CSV SHA-256 `4b17ad1e7f548f375ec99caab91a77238f95e2351f56288cf32d80fd2927dd17`
- JSON SHA-256 `68576f909eae16276b990260faa792e92ed869ba6e8b5d2136a5069893d115b1`

2026-12-16 16:05:57 至 16:09:09 UTC，啟動至實作提交 3 分 12 秒，另計報告與 PR。新增套件單跑一次，獨立副本完整驗收一次含複製與重現 7.235 秒。測試失敗返工 0 次。資料探索時修正一次把歷史列表視為字典的查詢，未改原始資料。AI 額度未知。
