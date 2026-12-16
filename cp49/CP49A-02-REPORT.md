# CP49A-02｜65 位角色唯讀橫向矩陣

2026-12-16，工程驗收完成，企劃可用性待理乃審查。**未採值、未排名、未改映射、未派工。**

## 先看三個例子

1. 在 [CSV](CP49A-02-matrix.csv) 篩選 `L2/p/lead`。18 位有記錄者的候選都是 0.8，單看此欄無法區分這 18 人。其餘角色沒有這個鍵，不能當作零，也不能據此判定全體鑑別度或調分。
2. 查 `L2/v/mature` 的 ID 57、58、59。三人修訂共用 CP45 的 `/prior_user_calibration/v_mature`，只是一個來源位置。對照 older_sister_appearance 時保留成熟與大姊姊外型不可雙計的限制。特定隊長寵愛不外推一般照顧。
3. 查玫瑰果 `32:/rosehip/details/1:36:high_speed_tactical_highlight`。原子候選 0.95 屬 mixed，指揮、駕駛不可拆分。L2 showcase 候選 0.85 是另一層的值。item/CP31/holds/3 已 RESOLVED，個人駕駛不歸功的限制仍在，不重開。

## 交付與讀法

[正式工單](CP49A-02.md) 的原核准基準 `29c2667c306ea7bb97783fb6feab751a3a7bd4e5` 即 [PR #15](https://github.com/turnayou-alive/gup-character-quiz/pull/15) 合併點。啟動時無開放 PR。正式執行 main `6f217fda44e4ebe4af702bbab9fc863289ae9124` 只新增工單，Blob `b98e1ca61a3ee538dc61053d2e1e9e3007d9ae9c`。依 V2 啟動索引、D-06、D-07、本輪製作人授權及 [試作驗收](CP49A-01-REPORT.md) 執行。

分支 `cp49a/horizontal-full`，[實作提交](https://github.com/turnayou-alive/gup-character-quiz/commit/0ee238fa8b1cb363536144537c146e15018ea138) `0ee238fa8b1cb363536144537c146e15018ea138`。[單一 PR 索引](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49a%2Fhorizontal-full) 按工作分支定位，送審 head 記於 PR 說明。合併另核。

- [CP49A-02-matrix.csv](CP49A-02-matrix.csv) 依層、維度、標籤與角色 ID 排列。candidate 旁列歸屬、個別限制及永久脈絡。空欄依 state、applicability 及層級解讀，未指定維度用鍵中的「-」。保留實際 26 筆零值。L2 未指定個人歸屬，L3 不另造基準。
- [CP49A-02-index.json](CP49A-02-index.json) 以 originalId 查 rows。L2 ID 是角色／維度／原標籤組成的查閱鍵，L3 沿用 detailId。candidatePath、baselinePath、people.source 相對 cp48/candidate.json。history 在 L2 列修訂前後值，在 L3 列由舊至新的原 ID。L3 原始狀態與 supersededBy 分列。米卡補充從 review-03c 追溯，proposedValue 留在 review，候選仍空。L1 身分與職責補正分開。L4、L5 保留原索引及引用，27 與 116 筆均待映射，L5 的 10 筆隔離引用仍封鎖。
- [CP49A-02-review-queue.json](CP49A-02-review-queue.json) 的 hints 以類型與比較鍵、角色、問題或來源組合識別。按 rowIds 回查 rows，再由 uses 查 sources。全域限制以 issueId 和 source 直接定位。suggestedStage 僅供理乃分題，不更新正式路由。
- [horizontal_matrix.py](horizontal_matrix.py) 沿用 horizontal_pilot 的 load、replay 及 ROOT，重用 audit 的 origin、pointer、context。試作只投影指定技能及高光欄，故新增唯讀通用匯出，不重建整合或狀態機制。全體取自 final_review.load()，與原始 candidate.json、matrix.csv 核對。試作 JSON 只在全量 ID 確定後附原註記及引文。
- [test_horizontal_matrix.py](test_horizontal_matrix.py) 驗證來源、覆層、案例、隔離、比較與交付檔。上述五檔與本報告合計六檔。

## 完整度與適用性

|來源|總列|同鍵查閱|歸屬另審|隔離|歷史|
|---|---:|---:|---:|---:|---:|
|L2|1,363|1,358|0|5|0|
|L3 原有|275|134|85|24|32|
|L3 補充|6|0|0|6|0|
|合計|1,644|1,492|85|35|32|

- 65 個唯一角色 ID。原 L2、L3 無刪列，沒有不存在的角色特徵組合。L2 由 1,102 基準、256 候選、5 撤回組成。L3 原有 243 末端中 219 有效候選；24 隔離含 15 未知、5 撤回、3 非計分假設、1 已取代。32 個有後繼的歷史版本不參與比較。假設即使有數字也不參與。
- same_key 僅同層同維度同標籤。L3 只將個人候選納入數值分布。scope_review 包含 28 混合、22 車組、19 定向、9 共享個人、7 雙人。保留 originalScope、關係方向、對象及限制。沒有角色 ID 的 3 筆現行車組原件及 1 筆歷史原件各列一次，不複製為個人。topicOnly、groups 與跨層並列不授予可比性。
- 每人 L2 有 10–35 列，具本人 ID 的現行 L3 有 1–16 列，含隔離及補充，不拆車組。這是登錄密度差異，不能拿來比較魅力、證據可信度或重要性。
- 來源識別為檔案與原始 JSON pointer 組合。2,801 個來源位置涵蓋問題原件與列引用。列上 3,429 次用途指向 1,072 個不同位置，含基準脈絡、歷史、歸屬審查及混合證據。相同位置不重算，不同位置仍可能描述同場或轉述同源，不能當成獨立佐證數。contextOnly 不作直接證明。CP36 安丘比受 D-02 限制，/7 僅線索、/8 動向判讀、/9 非本人證據。

## 有效狀態及企劃提示

可信 R05 `bc0b99700d4f5448a9710fc0713767a0477c0498` 的 158 事件以前綴驗證保留。正式 R06 Blob `cedbf0641cb48764084b0e8f5fe25873c192e901` 共 159 事件。issues 索引全部 142 主項、1,588 子項，eventIds 可回查 decisions.json。direct 指角色、層、維度與標籤相符的子項或明列來源標籤；lineageIssues 保留前身關聯。context 是同角色及車組成員的背景，不代替直接裁定。CP28/holds/3 的 32 僅用作鯊魚組脈絡。16 已結案、16 已取代均無剩餘派工，1,572 未裁定不轉新工單。

27 項 rules 逐項回查原文及有效狀態。20 項按原角色範圍保守提示，並非每列直接命中；5 項按 TOPICS 的明列標籤提示敬重、義氣、高光、母性等限制；2 項全域政策（CP38/holds/3、CP41/holds/4）保留全場語意去重及凍結，不強綁角色。D-06 已決定動畫範圍。CP44 保留原限制文字，R06 僅核第 4 話三人各自演出。

|類別|提示數|判讀方式|
|---|---:|---|
|descriptive|274|220 組分布（L2 93、L3 127），53 組基準差異（47 新增鍵、166 既有值變動），1 份密度表。|
|known|94|36 組歸屬、3 組車組、20 組隔離、6 筆證據不足或敘述衝突、27 項永久限制、2 份原缺口與風險索引（66、175）。|
|possible|66|20 組現值全同、29 組跨層主題、16 條修訂鏈重現同值、1 組共用修訂位置。|

每類按鍵去重，同列可有不同理由，434 項提示不等於 434 個待辦。全同篩選僅要求至少兩筆可比列且只有一個不同值。單筆仍列分布，不判定鑑別力。跨層探索只查同角色在 THEMES 明列的七類標籤共現，並非完整語意判定。重現同值未必引用相同，反之同一位置也可能合法共用。均不以固定強度門檻判分。

請理乃判斷全同組是否原意即共享、主題並列有無誤連、混合歸屬是否應維持分層查閱。未重新考據場景或評定強度。現階段不需製作人裁定數值。

## A–L 驗收與重現

|項目|工程結果|
|---|---|
|A|通過。雙基準、Blob、PR #15 及本輪授權相符。|
|B|通過。65 角色、1,644 列及全部原 ID 可追溯。|
|C|通過。基準、候選、提案、撤回、歷史與有效狀態分列。|
|D|通過。原始引用逐一解析，來源與用途分開。|
|E|通過。27 項永久限制有適用範圍，未重開。|
|F|通過。10 筆試作案例核對原值、來源、修訂鏈、歸屬與限制。|
|G|通過。分布只用同鍵可比列，跨層主題無評分排名。|
|H|通過。三類提示保留來源與建議，無派工寫入。|
|I|通過。兩種種子各生成三檔，全部與送審檔逐位元組一致。|
|J|通過。既有 105 加新增 11，共 116 通過、0 失敗。|
|K|通過。完整差異僅六個白名單新增檔，凍結內容及試作無差異。|
|L|本報告、製作人簡報與單一 PR 送審，待理乃企劃及工程驗收。|

需完整 Git 歷史以讀取 previous。在正式基準的獨立臨時 clone 放入五份實作檔，既有 build 僅在副本執行，驗後既有檔案無差異。可於送審版乾淨副本執行以下命令。

```bash
set -eo pipefail
tmp=$(mktemp -d)
for seed in 17 51; do
  for f in matrix index review-queue; do
    ext=json
    if test "$f" = matrix; then ext=csv; fi
    PYTHONHASHSEED=$seed python3 -B cp49/horizontal_matrix.py "$f" > "$tmp/$seed-$f"
    cmp "$tmp/$seed-$f" "cp49/CP49A-02-$f.$ext"
  done
done
sha256sum cp49/CP49A-02-{matrix.csv,index.json,review-queue.json}
for f in cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py cp49/test_{ledger,effective,foundation,horizontal_pilot,horizontal_matrix}.py; do
  python3 -B "$f"
done
git diff --exit-code
```

依序通過 22、6、8、8、8、8、9、11、10、7、8、11。build 內部兩輪只計一次，新增測試初跑不重計。三檔 SHA-256 如下。

- matrix.csv `b15c4206ae9f309d91e17176119fe83531d43f42aae04179a82deac86fe1c21f`
- index.json `56b98dcdd7e43db4886fb78f19544a6efd2dc988151fd3867cc4270f66e6e06a`
- review-queue.json `d1de2b782753c1c9651c4f3e823526aa5775bbf2a2a3c5cbc0a1f4cc76a0b526`

17:39:36 至 17:46:25 UTC，啟動至實作提交 6 分 49 秒，另計報告與 PR。獨立驗收一次含複製、生成與比對 9.783 秒。新增測試另單跑一次。測試失敗返工 0 次，開發時修正 1 次 producer-04 來源別名解析。AI 額度未知。
