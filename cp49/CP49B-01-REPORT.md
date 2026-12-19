# CP49B-01｜評分語義與既有成果繼承

2026-12-20（台灣）。工程測試通過，待理乃驗收，合併由製作人另核。**建議 CP49C 直接繼承結案，D、E 僅保留原有 7 與 1 筆缺口。沒有新增校正或需要製作人重判的個別數值。** 本輪未執行後續階段。

## A｜七項靜態恢復

1. PASS 進度。核准點 `f0e927aff6e3aeb8417ec9c6beb3e815e1cf229b` 到 main `7302ddebc8b7d179e3c28ce6383e45884f104c2b` 僅新增[工單](CP49B-01.md)。啟動時無開放 PR。[PR #19](https://github.com/turnayou-alive/gup-character-quiz/pull/19) 已合併。從 merge 第一父提交至 merge 的變更清單逐檔以 git rev-parse 比對 head `c98874823dbe392f1eaf0fbcc07816240126a24e` 和 merge `23f999112e94653dbf529f4757f30310553aa551`，11/11 Blob 一致。依[路線圖](../ROADMAP.md)修正舊送審文字，CP49A 已結案。
2. PASS 裁定。[製作人 2026-12-19 方向](../ROADMAP.md)、[D-02、D-06、D-07](../DECISION_LOG.md)、兩批候選與 R06 有效。未知不回填，不重問作品範圍。
3. PASS 驗收。繼承[前輪報告](CP49A-CLOSE-REPORT.md)的 145 項，工程方已重跑，無重做角色考據或 HAT 盲測。
4. PASS 授權。本輪工單與明示執行授權限十檔、分支、測試及單一 PR，合併另核。
5. PASS 凍結。[工作規範](../WORKING_PROTOCOL.md)與[變更控制](../CHANGE_CONTROL.md)持續。無正式採用、題意映射、計分、派工或產品接線。
6. PASS 下一步。理乃核對權限界線與最小缺口，製作人另核合併。本輪不宣告 B 或 C 結案。
7. PASS 未解。沿用 18 筆路由、3 筆核准隔離、6 項跨列限制。歷史授權不明者合併查閱，見下。

## B、C｜唯讀引用規則

[score_inheritance.build()](score_inheritance.py) 驗證 [CLOSE 索引](CP49A-CLOSE-index.json) Blob `b8569dba5b4081d29fa4c89b0b74979991742602` 及 [close_candidates.build()](close_candidates.py) 重建位元組。沿用原 ID 查[輸出](CP49B-01-index.json)的 rows。snapshot 指向前輪完整修訂鏈，source、decisionRefs、approvalRef 回溯依據。定位時只切第一個 #，再解碼 JSON Pointer。

|互斥分類|筆數|讀取界線|
|---|---:|---|
|direct|8|製作人核准且 same_key，futureMappingValue 精確引用 effective。仍受原有用途限制，僅可供後續映射。|
|scoped|4|製作人核准 3、使用者接受 1，均 scope_review。限定對象、車組或混合證據不作個人值。|
|baseline|1,102|保留既有基準，不重評，不新增核准。|
|historical|469|same_key 386、scope_review 83。繼承審查、方向及限制，數值尚無可識別的正式採用授權。|
|isolated|64|B 43、E 21，全部 effective 空，排除比較。|

原 A 為前四類共 1,583。65 人共 1,647 個唯一 ID。原 JSON 中 04 的八筆核准值存於末步裁定，依原核准欄與鏈交叉讀取。追加六筆直接保留 approvedCandidate。核准值、接受候選及可作未來映射來源分開。除 direct 外 futureMappingValue 全空，零與未知分開保存。

|直接引用的原 ID|值|裁定|
|---|---:|---|
|L2/10/p/calm|0.75|03 D01|
|L2/10/p/composed|0.75|03 D02|
|CP48C-03C:52:unruffled_demeanor|1|03 D03|
|CP48C-03C:52:philosophical_speech|1|03 D04|
|CP48C-03C:52:kantele_interest|1|03 D05|
|L2/52/a/showcase|0.95|03 D06|
|CP48C-03C:52:enigmatic_personality|1|AD D01|
|CP48C-03C:52:established_personal_philosophy|1|AD D02|

見 [03 裁定](CP49A-03-DECISIONS.json)與[追加裁定](CP49A-ADDITIONAL-DECISIONS.json)。忍兩值不推定成長或駕駛。米卡原補充的「未賦值」屬歷史脈絡，現行候選依明確後繼核准。琴聲聲納未核，興趣不證明演奏能力，言談、神秘與哲學不合算，展演不可獨占車組功績。

03 D07 車組 52–54、D08 百慕達對 56、AD D03 米卡與亞紀及 CP31 /giri 接受的阿銀義氣各沿用原 scope。歷史候選的 83 筆 scope_review 同受歸屬限制。B 內 33 筆有取代關聯、10 筆撤回，原 state 保留歷史未知。重開須有新證據、明確矛盾、測試失敗或製作人要求，記錄依據與影響並另核。E 內 AD D04–06 指揮、偵察、高光核准值 0.90、0.95、0.90 仍隔離，另有未知 15、非計分假設 3。D-02 繼續限制安丘比偵察，不支撐一般高光。R06 與 27 項永久限制均保留，含全域限制。

## D｜三軸語義與校正範圍

絕對能力指特定領域實際能力，相對能力限同領域可比角色，魅力代表性指特徵對角色魅力的代表程度，排除玩家偏好與人氣。三者不加總，不要求外型、性格、興趣具備能力軸。未複製或換算舊值，未正規化、排名或強制分布，三軸全空。

|範圍|依原 dimension 繼承 A 列|基準／歷史／直接／限定|既有缺口|新增校正|
|---|---:|---|---:|---:|
|C 外型 v|520|514／6／0／0|0|0|
|D 個性 p|530|390／138／2／0|7|0|
|E 弧光 a|333|198／134／1／0|1|0|
|未指定維度|200|0／191／5／4|不另派|0|

缺口依 CLOSE 原 ID 路由另計，不從 A 列扣除，也不猜測未指定維度。D、E 共 8 筆是待判讀上限，含官方支持未賦值或僅相關的歷史紀錄。若既有語義已足夠，保留隔離即可。其餘 10 筆及核准隔離 3 筆沿用 F。evidence 保留[逐項條件及六項限制](CP49A-CLOSE-REPORT.md)，含 CP44 動畫三人個別演出，不新增工單。

用途清單 uses 與權限正交。inherit 1,623 列含 43 筆只繼承排除狀態，clarify 3 列，evidence 21 列。兩類例外均不要求重評角色。

- **權限一次核對**。authorityReview.ids 列全部 469 個原 ID，按同一問題合併。請理乃在 G 整合前只確認是否另有可引用的採用授權。未找到時整批維持候選，不推定正式值、不派出 469 項校正。
- **題意條件式檢查**。mappingQuestions 只取[既有跨層提示](CP49A-02-review-queue.json)中歷史通用鍵與仍可查閱的 mixed 證據同時出現者。若將來同題引用才需選鍵，沒有直接相衝的評價。技能一組為 L2/13/p/skill 對戰術運用。展演一組為 L2/13/a/showcase 對共同偵察、L2/36/a/showcase 對車組高速戰術。三個通用鍵均在上述歷史批次內，沿用原 G 提示，不外推個人能力或合算。知識、職務、技術與高光已有清楚界線者直接繼承，無須製作人逐項裁定。

## E、F｜驗證與交付

分支 `cp49b/score-inheritance`，實作 `de086f00b1f0f5752454af14bad6206770180e92`。[單一 PR 索引](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49b%2Fscore-inheritance) 依分支定位，最終 head、遠端回讀與送審工時記於 PR 說明。

兩份乾淨完整 Git 副本，種子 17、51 重建各自與交付索引逐位元組相同，含複製 2.475 秒。SHA-256 `b3c7a539817b69548f110a72ee25cced36654650fe4fd5629057c40439dc58e5`。

既有 CP48 依序 22、6、8、8、8、8、9，CP49 依序 11、10、7、8、11、9、10、10。既有 145 及新增 10 共 **155 通過，0 失敗**，完整測試 12.207 秒。新增測試涵蓋分類、來源值、錯誤權限、歸屬、隔離、空值、語義例外、路由與凍結。工程測試不取代企劃驗收。

```bash
set -eo pipefail
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
for seed in 17 51; do
  git clone -q --no-hardlinks . "$t/$seed"
  (cd "$t/$seed"
   test -z "$(git status --porcelain)"
   PYTHONHASHSEED=$seed python3 cp49/score_inheritance.py > "$t/$seed.json"
   cmp "$t/$seed.json" cp49/CP49B-01-index.json
   sha256sum "$t/$seed.json")
done
cd "$t/51"
for f in cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py cp49/test_{ledger,effective,foundation,horizontal_pilot,horizontal_matrix,reconcile_latest,approved_candidates,close_candidates,score_inheritance}.py; do
  python3 "$f"
done
git diff --exit-code
git diff --check 7302ddebc8b7d179e3c28ce6383e45884f104c2b HEAD
```

新增產生器、[測試](test_score_inheritance.py)、索引及本報告。僅同步 AGENTS、PROJECT_STATUS、FOUNDATION、ROADMAP、DECISION_LOG、WORKING_PROTOCOL 六份管理 Markdown。正式 HTML、矩陣、候選、公式、台帳、覆層、舊工具測試與歷史證據保持原狀。

送審前 git diff --check 通過，白名單 4 新增與 6 修改完全相符，七份 Markdown 的 103 處本地連結均可解析。

台灣時間 01:36:30 至完整回歸結束 01:40:03 共 3 分 33 秒，返工 0 次，AI 額度 UNKNOWN。無已知工程阻塞，待理乃驗收及製作人另核合併。

PANZER VOR！
