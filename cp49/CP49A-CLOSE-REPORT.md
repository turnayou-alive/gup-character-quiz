# CP49A-CLOSE｜橫向矩陣最終整合與結案送審

2026-12-19 台灣時間。**工程測試通過，尚待理乃企劃與工程驗收、製作人另核合併及結案生效。** CP49B–G 及 CP50 均未啟動。

## A｜基準與七項靜態恢復

1. **PASS 進度**。核准點 `96821c6cfd45e79d33e3fc618b8260f04d63cdf9` 至執行 main `9bd0647f55f606edfb42a6792b1554a4878543fe` 僅新增[本工單](CP49A-CLOSE.md)。GitHub 啟動時無開放 PR。原管理入口仍列 CP49-00，依實際已合併 PR #14 及 #15–18 恢復進度。試作、全矩陣、核對、八筆整合依序見 [01](CP49A-01-REPORT.md)、[02](CP49A-02-REPORT.md)、[03](CP49A-03-REPORT.md)、[04](CP49A-04-REPORT.md)。
2. **PASS 裁定**。[D-02、D-06、D-07](../DECISION_LOG.md)、R06、[八筆原裁定](CP49A-03-DECISIONS.json)及[六筆追加裁定](CP49A-ADDITIONAL-DECISIONS.json)有效。追加裁定以 #18 合併點 `5066ddea97974acb35e09187a8c78fa9cd183056` 為來源基準。核准原話另存 close.producerApproval。
3. **PASS 驗收來源**。繼承 04 報告 135 項並實際重跑。固定 Blob 如下，04 入口重建結果與兩份原件均逐位元組相同。
4. **PASS 授權**。製作人核准工單與剩餘路由方向，本輪明示執行限 11 檔與單一 PR。裁定文件原有「只存檔」說明屬當時授權，整合依本次工單第 3 節。
5. **PASS 凍結**。[工作規範](../WORKING_PROTOCOL.md)與[變更控制](../CHANGE_CONTROL.md)持續，核准值不證明場景或授權正式採值。
6. **PASS 下一步**。[路線圖](../ROADMAP.md)列 CP49B 強度基準企劃與另行授權。本輪停在送審。
7. **PASS 未解問題**。04 的 24 筆 E 逐 ID 分流見下，無缺檔。管理進度落後已同步，保留歷史文字與查閱界線。本次為同對話靜態核對，無新增 HAT 門檻。

|原件|Git Blob|
|---|---|
|工單|6885c8192b6ffc8215838f7af80643db6971d60a|
|04 索引|d52e5086b34eecd89ccd68c221c131ed6974ae50|
|04 CSV|ef8616c59afb3135ccfec95cb4f01c8882a3dbe6|
|追加裁定|b011af2244c0db088db8684245ca0cb62dff67a5|

## B、C｜六筆候選與比較資格

[新入口](close_candidates.py) build() 先呼叫 [04](approved_candidates.py)，檢查所有身分、前值、鏈、權限、來源與限制後才產出新視圖。[索引](CP49A-CLOSE-index.json)保留 integration 為 04 的歷史資訊，最新批次看 close.integratedIds 與 rows。chain 末步含歷史提案、原問題、原限制、理由與原始來源。可由 decisionRefs 查製作人授權。已核准的舊提案不再掛在 proposedValue。

[CSV](CP49A-CLOSE-effective.csv) 增加 approvedCandidate 查閱欄，顯示前輪 8 筆及本輪 6 筆。其餘欄位逐列比對，非目標 1,641 列全同，JSON 非目標列也完全相同。保留 65 人、1,647 列。原 layer 代表來源。比較時須同讀 effective、comparison、scope、targets、members、limitation 及 rules。

|CP49A-AD|項目|先前紀錄|核准|effective 與比較界線|
|---|---|---|---:|---|
|D01|米卡神秘個性|提案 1|1|1，同鍵。神秘、言談、哲學分開|
|D02|米卡人生哲學|提案 1|1|1，同鍵。不推定成長或哲學興趣|
|D03|哲理互動|提案 0.95|0.95|0.95，scope_review。pair，米卡對亞紀 53，unspecified，不推論排他性|
|D04|臨機指揮|提案 0.95|0.90|空，excluded。mixed，待分離車組操作與指揮證據|
|D05|安丘比偵察|原記錄 0.95|0.95|空，excluded。D-02 持續，mixed|
|D06|安丘比通用高光|原記錄 0.95|0.90|空，excluded。CP36 保留值缺少獨立個人場景支持|

六筆先前 effective 都是空。D04 的 scope_review 與 D06 的 same_key 是理乃建議，未構成證據核定。依工單的隔離要求暫時排除，請理乃確認此界線。CP36 /retained/40/a/showcase 僅沿用舊值，不能用偵察補足。兩筆個人魅力與一筆關係候選進 A，故 **A 1,583、B 43、C 0、D 0、E 21**。B 仍全數隔離。E 含 close.approvedExcluded 三筆及 close.unapprovedRoutes 十八筆。尚待核准的明確數值提案為零，未知與非計分假設仍待審。

## D｜十八筆未核准列與重審條件

下表原 ID 對應 rows，原件指標由 close.unapprovedRoutes.source 取得。CP15 五筆已有官方設定支持，四筆僅相關，短氣一筆保留衝突。強度全待 B 基準。未見需派往 C 外型的直接項。D 暫按個性與興趣、E 按弧光、F 按定向證據分流。請理乃確認華的自我表達是否歸弧光、桃的協調屬能力或弧光，以及學業與歷史興趣的界線。路由不改狀態，不從相關項回填。

|原 ID|原件與指標|現況|路由|再審所需依據或界線|
|---|---|---|---|---|
|`14:/erwin/detailCandidates/tactical_innovation:13:tactical_innovation`|[CP14](../optimization-history-team-review-14.json) `/erwin/detailCandidates/tactical_innovation`|未知、隔離|CP49F|須有戰術發明權直接證據，運用不證明發明|
|`15:/details/0:1:romance_enthusiasm`|[CP15](../optimization-all-character-audit-15.json) `/details/0`|官方支持、未賦值|CP49D|官方設定已有支持，待獨立強度依據|
|`15:/details/10:13:wwii_german_history`|[CP15](../optimization-all-character-audit-15.json) `/details/10`|僅關聯、未賦值|CP49D|須區分二戰德國史興趣與既有知識|
|`15:/details/11:15:bakumatsu_history`|[CP15](../optimization-all-character-audit-15.json) `/details/11`|僅關聯、未賦值|CP49D|須區分幕末史興趣與既有知識|
|`15:/details/1:2:flower_arrangement_self_expression`|[CP15](../optimization-all-character-audit-15.json) `/details/1`|僅關聯、未賦值|CP49E|核對花道自我表達與既有藝術弧光差異|
|`15:/details/3:4:academic_talent`|[CP15](../optimization-all-character-audit-15.json) `/details/3`|官方支持、未賦值|CP49D|學業天賦須有領域強度依據，不外推通用技能|
|`15:/details/4:4:morning_difficulty`|[CP15](../optimization-all-character-audit-15.json) `/details/4`|官方支持、未賦值|CP49D|起床困難僅為習性，待強度依據|
|`15:/details/5:7:student_council_coordination`|[CP15](../optimization-all-character-audit-15.json) `/details/5`|官方支持、未賦值|CP49F|需個人協調事例，請理乃確認能力或弧光歸屬|
|`15:/details/6:9:social_blind_spot`|[CP15](../optimization-all-character-audit-15.json) `/details/6`|官方支持、未賦值|CP49D|需支持該特質的強度依據|
|`15:/details/7:10:short_temper`|[CP15](../optimization-all-character-audit-15.json) `/details/7`|描述衝突、隔離|CP49F|沿用溫和優先，僅新證據可複核描述差異，不推定成長|
|`15:/details/9:12:roman_history`|[CP15](../optimization-all-character-audit-15.json) `/details/9`|僅關聯、未賦值|CP49D|須區分羅馬史興趣與既有知識|
|`44:/characters/2/atomic_details/fashion_interest:58:fashion_interest`|[CP44](../optimization-university-evidence-44.json) `/characters/2/atomic_details/fashion_interest`|未知、隔離|CP49F|須定位動畫中的本人時尚興趣|
|`45:/prior_user_calibration/57/cute_small_things_preference:57:cute_small_things_preference`|[CP45](../optimization-bc-freedom-evidence-45.json) `/prior_user_calibration/cute_small_things_preference`|非計分假設 0.85|CP49F|須有獨立於愛里壽的本人興趣證據|
|`45:/prior_user_calibration/57/general_caretaking:57:general_caretaking`|[CP45](../optimization-bc-freedom-evidence-45.json) `/prior_user_calibration/general_caretaking`|未知、隔離|CP49F|須有一般照顧的個人證據，不推定母性|
|`45:/prior_user_calibration/58/cute_small_things_preference:58:cute_small_things_preference`|[CP45](../optimization-bc-freedom-evidence-45.json) `/prior_user_calibration/cute_small_things_preference`|非計分假設 0.85|CP49F|須有獨立於愛里壽的本人興趣證據|
|`45:/prior_user_calibration/58/general_caretaking:58:general_caretaking`|[CP45](../optimization-bc-freedom-evidence-45.json) `/prior_user_calibration/general_caretaking`|未知、隔離|CP49F|須有一般照顧的個人證據，不推定母性|
|`45:/prior_user_calibration/59/cute_small_things_preference:59:cute_small_things_preference`|[CP45](../optimization-bc-freedom-evidence-45.json) `/prior_user_calibration/cute_small_things_preference`|非計分假設 0.85|CP49F|須有獨立於愛里壽的本人興趣證據|
|`45:/prior_user_calibration/59/general_caretaking:59:general_caretaking`|[CP45](../optimization-bc-freedom-evidence-45.json) `/prior_user_calibration/general_caretaking`|未知、隔離|CP49F|須有一般照顧的個人證據，不推定母性|

三人共用 CP45 原件欄位，按原 ID 各自隔離。愛里壽限定寵愛不證實一般興趣或母性。R06 的 item/CP45/prior_user_calibration 留有當時的提案文字，反差 0.45 核准狀態依 03 D08 與 04 正式候選查閱，保留指定對象 56，不重派。重開已結案事項須有新證據、明確矛盾、測試失敗或製作人要求，先記錄原由、新舊依據、影響及授權。未裁定庫存不轉成工單。

### CP49F 六項跨列限制

與上表重疊者共用同一原 ID。以下只交接限制，不啟動研究。

1. 安丘比偵察，依 D-02、AD-D05。[CP36](../optimization-anzio-evidence-36.json) /sources/7 僅線索、/8 動向判讀、/9 非本人支持。需獨立歸屬證據及另行裁定。
2. 安丘比高光，依 AD-D06。需另有本人展演依據，不能用未核偵察。
3. 米卡琴聲與指揮。[製作人回饋](../cp48/producer-04.json) /decisions/0/sonarInterpretation 未核，興趣不證明聲納。AD-D04 個人指令需與車組操作分辨。
4. 艾爾文發明權，依上表 CP14 及製作人回饋 /decisions/3。沿用未知。
5. CP44 動畫第 4 話惠、安曇、留美，依 item/CP44/pending_evidence/0 與 R06-01。僅待個別演出及搞笑語境，不重問 D-06 作品範圍，不推定母性或忠誠。
6. 安曇時尚，依上表 CP44 及製作人回饋 /decisions/2。OVA 推測不足以賦值。

## E–G｜工程驗證

固定 27 項永久限制及 R06 覆層 `cedbf0641cb48764084b0e8f5fe25873c192e901`。三軸全空，正式映射、計分、派工均未啟用。兩份乾淨完整 Git 副本，種子 17、51 各自建置 CSV 與 JSON，均與提交檔 cmp 一致，含複製共 4.234 秒。第二副本跑完整回歸後工作樹乾淨。

- CSV SHA-256 `8aa2c7b15b881a88cfdcef151e4f62fa3a14780b7f532fd4e07fb94c3b88baed`
- JSON SHA-256 `f0d4843a19e3c2ab6f51c76e649c8ddc976e32c8f89975fba59643bf4e4d8448`
- CP48 依序 22、6、8、8、8、8、9。CP49 既有 11、10、7、8、11、9、10。合計既有 135 項，新增 10 項，**145 通過，0 失敗**，耗時 11.089 秒。含反例拒絕、來源、歸屬、原鏈、重播、完整性及路由測試。無失敗返工。

重現指令，於送審分支根目錄執行。

```bash
set -eo pipefail
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
for seed in 17 51; do
  git clone -q --no-hardlinks . "$t/$seed"
  (cd "$t/$seed"
   test -z "$(git status --porcelain)"
   for format in csv json; do
     PYTHONHASHSEED=$seed python3 cp49/close_candidates.py "$format" > "$t/$seed.$format"
     cmp "$t/$seed.$format" cp49/CP49A-CLOSE-*."$format"
     sha256sum "$t/$seed.$format"
   done)
done
cd "$t/51"
for f in cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py cp49/test_{ledger,effective,foundation,horizontal_pilot,horizontal_matrix,reconcile_latest,approved_candidates,close_candidates}.py; do
  python3 "$f"
done
git diff --exit-code
git diff --check 9bd0647f55f606edfb42a6792b1554a4878543fe HEAD
```

## H｜交付與停止

分支 `cp49a/close`，實作 `1b7a0514022c4db5900f7e33cc4e97542c00e9a0`。[單一 PR 索引](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49a%2Fclose) 按分支定位。送審 head、遠端逐檔回讀及最終範圍核對記於 PR 說明，避免自引提交雜湊。無預填合併結果。

新增本報告、[整合器](close_candidates.py)、[測試](test_close_candidates.py)、查閱 CSV 及索引 JSON。同步 [AGENTS](../AGENTS.md)、[PROJECT_STATUS](../PROJECT_STATUS.md)、[FOUNDATION](../FOUNDATION.md)、[ROADMAP](../ROADMAP.md)、[DECISION_LOG](../DECISION_LOG.md)、[WORKING_PROTOCOL](../WORKING_PROTOCOL.md)。保留舊階段歷史及生效規範。正式 HTML、cp48/matrix.csv、cp48/candidate.json、公式、台帳、覆層、舊工具、測試及原始證據不在差異內。

送審前按基準比對 git diff --name-status，僅 5 新增與 6 修改，git diff --check 通過。七份變更 Markdown 共 103 處本地連結可解析。

台灣時間 2026-12-19 02:17:00 起至完整測試結束 02:20:26 為 3 分 26 秒。送審總工時見 PR，返工 0 次，AI 額度 UNKNOWN。等待理乃驗收及製作人核准合併與結案。後續 CP49B 強度基準企劃另行授權。

PANZER VOR！
