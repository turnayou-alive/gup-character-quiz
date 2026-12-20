# CP49DE-CLOSE｜個性與角色弧光整合送審

2026-12-20（台灣）。**八筆處置完整，查閱缺口 D 0、E 0。工程測試通過，尚待理乃企劃及工程驗收、製作人另核合併與結案。** 未啟動 CP49F/G、CP50。

## 基準與七項靜態恢復

1. PASS 進度。核准點 `57a6884a32923d63efab48c7c93009148ab75ed7` 至 main `2d49528a5ff0217a4866e1aa6c416cbfb23a6add` 只新增[工單](CP49DE-CLOSE.md)。啟動未見開放 PR。[PR #20](https://github.com/turnayou-alive/gup-character-quiz/pull/20) 已合併至 `933be63d48774588302203471f1eb008aa1ec2a0`。CP49A/B/C 已結案。原有送審文字依[最新狀態](../PROJECT_STATUS.md)同步。
2. PASS 有效裁定。沿用[裁定紀錄](../DECISION_LOG.md) D-02、D-06、D-07、R06 與工單第 1、3 節。工單 Blob `62c104327eb159d20622a274dcfdb5477162f021`。原話存於 closure.authority。
3. PASS 前輪驗收。[B 報告](CP49B-01-REPORT.md) 的 155 項本輪實跑。理乃的 C 驗證與 D/E 驗證分別見狀態文件及下節。同對話靜態恢復，未辦新盲測。
4. PASS 授權。本次明示執行授權含四新增、六修改、分支推送與單一 PR，未授權合併。
5. PASS 凍結。[規範](../WORKING_PROTOCOL.md)及[變更控制](../CHANGE_CONTROL.md)持續有效，未採值、派工或解除限制。
6. PASS 下一步。依[路線圖](../ROADMAP.md)先審查本 PR，再由製作人另核合併及結案。
7. PASS 未解。F、G 待辦完整繼承，詳見 C。無需重判八筆角色內容。

## A、B｜查閱入口與八筆互斥裁定

[close_de.build()](close_de.py) 沿用 [score_inheritance.build()](score_inheritance.py)，後者已呼叫 [close_candidates.build()](close_candidates.py)。檢查原件 Blob 與重建位元組。固定 [B 索引](CP49B-01-index.json) `334c9f583af8e24a591b31da865d96b11e6d0a5a`，固定 [A 索引](CP49A-CLOSE-index.json) `b8569dba5b4081d29fa4c89b0b74979991742602`。

[結案索引](CP49DE-CLOSE-index.json) 以原 ID 查 decisions。decisionSource 指向工單列，previousRoute.source 指向 [CP15](../optimization-all-character-audit-15.json)，history 指向 A 原鏈，historicalRow 指向 B 舊列。原 ID、前值、授權與限制可並讀。只更新處置與路由，rows 完整保留前輪 65 人、1,647 ID、A1583/B43/E21，繼承分類仍為 8 直接、4 限定、1,102 基準、469 歷史、64 隔離。來源列的 unknown 及空值保留。查新候選須讀 decisions，不用舊 effective 推斷是否已核准。

|原 ID|處置與限制|
|---|---|
|15:/details/0:1:romance_enthusiasm|沙織戀愛憧憬 0.95。經驗、能力及喜劇分開。|
|15:/details/4:4:morning_difficulty|麻子早起困難 0.90。勿推定懶惰、悠閒或反差加分。|
|15:/details/6:9:social_blind_spot|妙子保留描述，空值不計分，不外推車組或吐槽。|
|15:/details/3:4:academic_talent|引用既有天賦基準與 CP22 快速學習。學業、學習及駕駛分離。|
|15:/details/9:12:roman_history|引用 CP28 羅馬史知識，興趣另論。|
|15:/details/10:13:wwii_german_history|引用 CP12 二戰德國史與 CP13 軍事史知識，不雙計或推定戰術發明。|
|15:/details/11:15:bakumatsu_history|引用 CP28 幕末史知識，興趣另論。|
|15:/details/1:2:flower_arrangement_self_expression|引用 CP24 藝術自我表達、個人志向及跨領域啟發，不合算。|

兩筆核准候選只表示魅力代表程度，供後續 G/CP50 審查。三軸空值，評分、正式採用、映射與派工皆關閉。五筆 references 共九個既有 ID，依原列讀值、權限與歸屬，不宣告語義等價。華另有 separateContext 三筆，花道能力 1、母親給予認同 0.95（target_to_subject）、集中力 0.95。CP22 舊藝術自我表達已被 CP24 取代，繼續排除。

## C｜剩餘工作

原 A 組按維度計 D 530、E 333，另有未指定維度 200，不能當成全部個性或弧光原子數。原 D7/E1 移至 uses.handledDE，stages 兩階段缺口皆為零。F 的 routes 10 筆、approvedExcluded 3 筆及 restrictionsCP49F 6 項逐項不變。米卡臨機指揮及安丘比偵察、高光仍隔離。G 的 authorityReview 保留 469 筆整批權限核對，mappingQuestions 仍為兩組三個條件式選鍵，不逐列重派。R06 與 27 項永久限制完整保留。

## D｜理乃提供的歷史驗證紀錄

以下逐字引自[工單第 4 節](CP49DE-CLOSE.md)，屬理乃的唯讀 JS 比對結果。本輪 Codex 核對復原版、RC04 的 Git Blob 及既有查閱鏈，未另行重播該歷史 JS 或重新評價角色。

> 以 GitHub 固定基準唯讀取得 HTML/JSON，程式解析 const DB 的 JSON，依角色ID/維度/標籤比對 fuzzy，逐條重播 CP48 L2 history.old/value，核對原子資料及新增裁定。此為理乃實際執行的 JS 比對結果，非Codex重跑或全面企劃審批；CP03起點為復原版而非遺失原版。
> - 起點 focus-v0140-recovery-16.html（Blob 1ccc8672e153988e70fe029af45ae48341f57dc5）；RC04 gup-v0140-rc04.html（Blob bb49837789620368abc8b684e3abbc1b06990bcd）；cp48/candidate.json L1/L2/L3；CP49A-CLOSE索引。
> - D：487→499，13新增/9變更/1移除、477不變。feature-v0140-04-core-calibration-humor-recognition-01.json 的校正rows重播覆蓋22個差異；optimization-rc02-scene-mapping-04.json characterChanges 的大吉嶺odd=0.25覆蓋最後1筆。移除沙織humor是移除會員資格，非0。499筆RC04與L1完全一致。
> - D：L1→L2 521筆，22新增/83變更/416不變，131個帶history特徵的old/value鏈及終值均吻合（含保留/撤回）。L2→CP49A 531筆，519同鍵值、2修訂（忍calm/composed各0.4→核准0.75；原隔離effective=null與recorded=0.4區別），10個既有L3原子ID及值吻合（CP18八筆、CP38兩筆）。530 A、1 B隔離（L2/6/p/talent），非遺失。
> - E：280→296，16新增/1變更/279不變。feature-v0140-04-narrative-integration-plan-02.json facets重播16筆；optimization-rc02-scene-mapping-04.json 大吉嶺reveal 0.4→0.25，全部差異吻合。296筆RC04與L1完全一致。
> - E：L1→L2 322筆，26新增/81變更/215不變；124個history鏈及終值吻合。L2→CP49A 338筆，320同鍵值、16個CP18 L3既有ID及值吻合、2差異（米卡showcase 0.90→0.95；安丘比showcase recorded 0.95、核准0.90、effective null且D-02限制保留）。333 A、4 B撤回（L2/34/a/recognition、L2/6/a/showcase、L2/61/a/chemistry、L2/62/a/chemistry）、1 E核准隔離。無無法解釋差異。
> - 華 CP24 原件 optimization-ankou-turtle-user-calibration-24.json characters[1] 明載製作人對花道力量感、快速成果及獲得認同方向之意見。CP22→24藝術自我表達取代鏈、個人志向及跨領域啟發均已查閱。
> - CP49C前輪驗證及核准已記於PROJECT_STATUS.md，維持結案，不重做。

## E｜Codex 實測

兩份乾淨完整 Git 副本，種子 17、51 各自重建，皆與提交檔逐位元組一致。含複製 6.022 秒。索引 SHA-256 `b536170c3f0baf98d8654670ef34476fd988f8525ee7e434811188a9d02c5904`。

CP48 依序 22、6、8、8、8、8、9。CP49 既有 11、10、7、8、11、9、10、10、10。既有 155 加[新增 8](test_close_de.py)，**163 通過、0 失敗**，共 36.847 秒。含整批重建、來源、兩值與空值、引用歸屬、華取代鏈、路由、不變性、重複與錯誤引用拒絕。測試後副本工作樹乾淨。

```bash
set -eo pipefail
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
for seed in 17 51; do
  git clone -q --no-hardlinks . "$t/$seed"
  (cd "$t/$seed"
   test -z "$(git status --porcelain)"
   PYTHONHASHSEED=$seed python3 cp49/close_de.py > "$t/$seed.json"
   cmp "$t/$seed.json" cp49/CP49DE-CLOSE-index.json
   sha256sum "$t/$seed.json")
done
cd "$t/51"
for f in cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py cp49/test_{ledger,effective,foundation,horizontal_pilot,horizontal_matrix,reconcile_latest,approved_candidates,close_candidates,score_inheritance,close_de}.py; do
  python3 "$f"
done
git diff --exit-code
git diff --check 2d49528a5ff0217a4866e1aa6c416cbfb23a6add HEAD
```

## F｜送審紀錄

分支 `cp49de/close`，實作 `a6107c266276b73230d99cd3b7d31f563808d5f4`。[單一 PR 索引](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49de%2Fclose) 按分支定位，最終 head、推送後回讀與總工時記於 PR 說明。

新增本報告、產生器、測試與索引。只同步 AGENTS、PROJECT_STATUS、ROADMAP、FOUNDATION、DECISION_LOG、WORKING_PROTOCOL 六份管理文件。正式 HTML、矩陣、計分公式、原候選、舊索引、舊工具與測試、台帳、覆層和歷史證據無變更。

送審前 git diff --check 通過，核准清單 4 新增與 6 修改完全相符，七份 Markdown 共 128 處本地連結可解析。

台灣時間 23:28:30 啟動至 23:31:54 完整測試結束共 3 分 24 秒。返工 0 次，AI 額度 UNKNOWN。工程無已知阻塞，待理乃驗收與製作人另核合併及結案。
