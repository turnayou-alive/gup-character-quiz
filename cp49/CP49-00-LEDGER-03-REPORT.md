# CP49-00-LEDGER-03 歷史修訂鏈與裁定驗證

2026-12-16 工程複驗通過，待理乃驗收。[PR #11](https://github.com/turnayou-alive/gup-character-quiz/pull/11) 分支 `cp49-00/ledger-03`，未合併。main 工單 `f70a2a8afef89e9285dfb4d40fc2ab65bc43a13e`，裁定基準 `bc0b99700d4f5448a9710fc0713767a0477c0498`。程式與輸出 commit `af5b2b80fb8dbbe4732a3b0bf0e3fdf4d1625053`，本報告另提交。

## 理乃可直接沿用的工作

- [唯讀腳本](revision_audit.py) 用 final_review.load()、effective.load()、原始來源及 Git 歷史核對。[一次性清單](revision-audit-03.json) 的 byFeature 以角色 ID／層／維度／標籤查全部原 ID，None 表示來源未指定維度。children 以原 ID 回查原文、角色、來源、候選鏈、限制及剩餘工作。sources 將 CP 對回原檔。三檔均新增。
- 1,588/1,588 唯一子項，含 1,551 筆 L2 矩陣對照及 37 筆 L3。CP15 traits 與後續盤點值對基準，changes 對 CP15 修訂。chain 包含盤點之前的已知候選歷程，同 CP 亦保留。L3 從原始副本沿 supersededBy 追到末端及 03C 審查。sameTag 的 ordinal 回指父項 laterReferences，實際值在同 CP、pointer 的 chain。contextOnly 和 characterContextOnly 只供查閱，不證明個人歸屬。L2 鍵不授予個人功勞。
- 1,121 單筆、229 雙筆、3 三筆，共 1,353 組。按鍵查一次可省 229 + 3×2 = 235 次重複查閱。**可免獨立派工僅 16 筆**，即 supersededOnly 逐對列出的 R04 七筆與 R05 九筆。本輪新增取消 0。剩 1,572 筆無子項裁定，併讀仍可少查 219 次，不扣除任何待審 ID。16 中有 4 筆帶風險，CP15/rows/13/traits/4、7、17、19 的限制仍須隨修訂查閱。
- 241 筆同標籤子項共有 253 個來源連結；235 relatedPrior、66 缺口、175 風險。四集合聯集 555，恰中一類 403、兩類 142、三類 10、四類 0，另 1,033 全數掃描。兩兩交集含三重者，同標籤與先前關聯 30、缺口 10、風險 66；先前關聯與缺口 66、風險 0；缺口與風險 0。
- suggestedReview 為互斥查閱分類，依序為既裁定舊值取代 16、描述衝突或受影響 5、撤回 1、未知 9、製作人方向 29、候選修訂 212、僅相關 410、原始細項候選 24、未見直接修訂 882。僅相關含同鍵盤點及明列脈絡。方向含使用者觀察及留用意見，只限原文範圍，不代表 29 個分數獲准。另看 state 可見 baseline 1,295、candidate 282、unknown 10（含短氣）、withdrawn 1。這是按子項計數，非矩陣總數。未見直接修訂不代表已查證。

## 歷史差異及防返工

1. CP15/rows/13/changes/3、6 對 traits/5、18 同值，留待審。CP17 /erwin/note 只接受方向。七個艾爾文舊值的 old 對原基準，CP12–14 已有先行候選，不能把 CP15 再算一次改幅。
2. CP15/rows/3/changes/0 的 0.90 在 CP22 /changes/7 明說覆蓋為候選 0.95，old=null 對應基準缺鍵，CP24 /characters/2/overrides/p/skill 又為 0.65。建議只查整鏈，交理乃判斷舊值派工，不補事件。上述共八個唯一來源的 old 與前一候選不同，oldBasis 已註明。L3 的 CP15/rows/3、11、21 各 details/0 已有後繼，沿鏈看，不回填原空值。
3. 河西忍 CP15/rows/10/details/0、changes/0、1 及 CP25/rows/2/baseline/p/calm、composed 受描述差異影響。繼承 producer-04 /decisions/1，溫和優先、短氣隔離，不推論成長或重新採值。CP15/rows/34/traits/22 認同候選撤回維持 null，研究仍在 item/CP31/holds/1。
4. **歸屬提醒** item/CP28/holds/3 的 characterIds=[32] 只能索引鯊魚組。CP28 /scope 明示其他四人未在名冊，CP30 /ogin 不證明他人個人貢獻。建議派工介面將 32 標為脈絡，保留研究路由。item/CP22/holds/4、item/CP36/holds/4、item/CP39/holds/0 兩路由文字各含兩段工作，按校正、取證、映射職責拆讀，勿派兩次全案。未改原始紀錄。
5. 真正需製作人決定的範圍問題為 item/CP44/pending_evidence/0 衍生動畫是否納入。沿用 research，未核不賦值，無須為本 PR 先決定。其他證據缺口由理乃按原路由核對。未進行原作查證、橫向校正或 CP50。

## 驗收證據

PR #10 空覆層 → R01 → R02 → R03 → R04 → R05 的事件數 0 → 16 → 53 → 142 → 149 → 158。完整 SHA 見清單 revisions。逐版 git show 取出並以 previous 驗前綴及 effective 重播，工作樹覆層與 R05 位元組一致。142 主項中 CALIBRATION 108、DEFERRED 18、RESOLVED 16。27 項永久限制仍可讀，研究 14 與 CP50 七項可重疊。16 子項均有同角色同維度同標籤、不同值及未裁定後繼。所有其餘子項 effectiveStatus 與 remaining 皆 null，未被父狀態遮蔽。

609 後續指標均可解析，逐項檢查來源、同標籤鏈、角色鍵及路由。九項 inheritance 通過，前五項對 producer-04，硬編 constraint/5–8 經決策原文及 L1 姓名反查為安丘比 40、柚子 6、桃 7、阿銀 32。未見須修改正式事件的錯誤。內容引用可定位不保證場景屬實。

完整 Git 歷史下，在獨立臨時 clone 執行下列命令。既有 90/90 通過，失敗 0。順序為 22、6、8、8、8、8、9、11、10。含 clone 共 4.897 秒。

```bash
python3 -B cp48/build.py
for f in cp48/test_{audit,overlay,semantics,03b,03c,04}.py cp49/test_{ledger,effective}.py; do python3 -B "$f" || exit 1; done
```

另在兩份乾淨基準副本加入腳本，各設 PYTHONHASHSEED=29、103，分別執行以下命令，共 3.003 秒。cmp 比對兩輪台帳生成日誌、有效摘要和審查輸出一致。兩份 git diff 均空，正式 HTML、矩陣、歷史、公式、提案、治理及覆層未改。另獨立比對輸出子項鍵及分組展開，多重集合完全等於原台帳。

```bash
python3 -B cp48/build.py
python3 -B cp49/ledger.py
python3 -B cp49/effective.py
python3 -B cp49/revision_audit.py > /tmp/revision-03.json
cmp /tmp/revision-03.json cp49/revision-audit-03.json
```

SHA-256

- 審查檔 `29f5cba7e1fdddbcbde228905d476bbbddfc836f963d0d9bdf8c00083a5cd4f7`
- 台帳 `dce459897ae12f429d945c47d04379679b29bfa6237038fa1616cb421828e31a`
- 覆層 `5dcc8ac7f13ffed47201034fa21b82f9600c480f08c7c16df7220efb6cf45885`

實測分支建立到兩輪完成 12:56:24–13:03:52 UTC，7 分 28 秒，不含後續提交及報告。完整回歸一次，另兩輪建置。回歸失敗返工 0，臨時 clone 跨磁碟改用 --no-hardlinks 一次，開發時修正轉義路徑、來源欄位與特例解析。AI 額度未知。

## HAT 同對話靜態核對

1. PASS — AGENTS.md、PROJECT_STATUS.md、工單 main f70a2a8，PR #10 已合併。狀態僅到 R01，依本工單取 R05，未改治理。
2. PASS — DECISION_LOG.md D-20261216-02 至 05、FOUNDATION.md、R01–05 繼承。
3. PASS — LEDGER-01/02 報告與本輪 Codex 工程重跑分列，企劃驗收待辦。
4. PASS — WORKING_PROTOCOL.md、LEDGER-03 僅授權審查交付，未授權改裁定。
5. PASS — ROADMAP.md、CP48-CLOSE.md 凍結維持。
6. PASS — 理乃審查 PR #11，無自動合併或開始校正。
7. PASS — CHANGE_CONTROL.md 重開條件維持，未解及引用界線見上。無阻塞缺檔。限三檔可送審，未核准合併。

PANZER VOR！
