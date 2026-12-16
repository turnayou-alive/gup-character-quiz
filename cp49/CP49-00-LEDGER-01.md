# CP49-00-LEDGER-01｜工程驗收與理乃交接

2026-12-16 UTC，工程交付完成，最終問題狀態與基盤驗收待理乃判定。[PR #9](https://github.com/turnayou-alive/gup-character-quiz/pull/9)，分支 `cp49-00/ledger-01`。工單 `ef241310b4c3605d6f56924bccc31ce034145dbe`，實際乾淨 checkout `407a8f78905a561ba717eab5738ba6e552d56493` 包含最低基準 ee9b25d，較工單多一筆 PROJECT_STATUS.md 同步。實作 SHA `3af4a8da51ae3848e5688ffbfd1f10e44470114a`，報告另行提交，最終 SHA 見 PR。

只新增根目錄 ISSUE_LEDGER.json、cp49/ledger.py、cp49/test_ledger.py 及本報告。管理入口由理乃同步。沒有合併、變更凍結資料、開啟橫向校正或 CP50。

## 接手順序

1. 先查 inheritance、review.inherited 與各角色 constraintIds。已核准方向沿用 FOUNDATION.md、CP48-CLOSE.md、D-20261216-02 及 producer-04 的限制。忍溫和優先不推論成長，艾爾文發明權及安曇時尚仍未知，百慕達寵愛不外推一般照顧，米卡言談與琴聲方向保留。安丘比偵察不採用，CP36 /7 只是線索。unadoptedProposalPointers 只定位提案，禁止回填。繼承限制不表示整個問題已查證。
2. 先看 review.research 的 14 項與 evidenceGaps 的 66 筆原文明示缺口（41 筆要求個人證據、25 筆場景待核）。riskFlags 的 175 筆為原始風險標記，未判為新問題。isolatedDetailIds 保留 24 筆隔離細項。review.unresolved 索引 126 筆仍有子工作者，含盤點，不等於 126 個新研究案。各集合可重疊。
3. review.byCharacter 按 65 位角色提供原問題、待辦與逐標籤子項。review.byTag 跨角色反查 116 種標籤，specificByTag 僅收具結構鍵的具體項，自由文字不推測標籤。無角色的一般規則仍在 issues 及 routes。永久限制與 remaining 分列。CP50 的 7 項獨立列於 review.mapping。
4. 理乃請判定各項最終狀態、哪些關聯確屬同一問題、剩餘研究是否隔離。請先認可繼承邊界再決定是否開放下一階段。

## 覆蓋及解讀

資料唯一入口為 cp48/final_review.py 的 load()。不抄錄原始分數或整份證據。issues 的 source 指向原件，basisPointer 為統一視圖中的 JSON Pointer（鍵內 ~1 表示斜線）。children 透過 itemId 取回原件路徑。子項 ID 由 CP 與原始 pointer 組成，來源變更時應另行驗收。

| 母體 | 覆蓋 |
|---|---|
| 18 組、142 個原始 ID | 89 盤點、53 具體項 |
| 1,588 盤點子項 | traits 1,312、changes 22、details 37、review 60、narrativeReview 51、baseline 106 |
| 路由（可重疊） | CP49 108、CP50 7、永久 27、研究 14 |
| 後續引用 | 609 筆，保留 CP、指標、標籤、依據及適用範圍 |

歷史缺維度時，僅對非細項使用 L1 同角色唯一維度並標示來源。13 筆 CP15 details 缺 value 欄位，valuePresent=false，無數值與原有零值分開。relatedPrior 以同角色、類型、維度及標籤回指前一出現位置，共 235 條無環關聯，含同輪不同欄位，未合併問題。sameTagReferenceOrdinals 僅定位父項 laterReferences 中同名標籤的零起算序號，仍須檢查維度、範圍及原文。related_only 永不直接結案。

CP25 五筆總括限制不證明個人。CP39 真穗相關規則不證明犧牲強度，CP41 福田僅限 ID 49，細見外型不證明弧光。保留原 QA-01 的間接引用限制，未重做原作考據。

清冊初始 OPEN 只表示本層尚待理乃判定，CP48 維持結案。原 pending 另存。僅對明列 CP49、尚有待辦、不含研究的具體項建議 CALIBRATION（17 筆），其餘 125 項及所有子項建議 OPEN。全數 finalStatus=null。此規則只整理既有路由，不核定數值。changeLog 初始為空。生成器拒絕覆蓋已有最終狀態或變更紀錄的清冊。未來重開須依 CHANGE_CONTROL.md 限新證據、矛盾、測試失敗或製作人要求，記錄理由、前後依據、影響及授權。工具只驗欄位，不代驗授權真實性。

## 實測與重建

Python 3.12.14，根目錄執行，最終驗收外層 PYTHONHASHSEED=19。各程式牆鐘秒數含啟動。

| 命令 | 通過 | 退出碼 | 秒 |
|---|---:|---:|---:|
| python3 cp48/build.py | 22 | 0 | 0.640 |
| python3 -B cp48/test_audit.py | 6 | 0 | 0.358 |
| python3 -B cp48/test_overlay.py | 8 | 0 | 0.280 |
| python3 -B cp48/test_semantics.py | 8 | 0 | 0.315 |
| python3 -B cp48/test_03b.py | 8 | 0 | 0.367 |
| python3 -B cp48/test_03c.py | 8 | 0 | 0.407 |
| python3 -B cp48/test_04.py | 9 | 0 | 0.818 |
| python3 -B cp49/ledger.py | 生成 | 0 | 0.189 |
| python3 -B cp49/test_ledger.py | 11 | 0 | 0.625 |

既有 69（build 內部兩輪只計一次）加新增 11，共 80 項通過、0 失敗。最終完整腳本 4.000 秒。新套件開發期跑三次、最終一次。首輪與診斷重跑發現同一缺漏，修正一次父項 childIds 回鏈後通過。新增套件在獨立暫存目錄以 PYTHONHASHSEED=37、101 分別執行 python3 -B cp49/ledger.py --out 指定檔案，兩份均與提交檔逐位元組相同。ISSUE_LEDGER.json SHA-256 為 `dce459897ae12f429d945c47d04379679b29bfa6237038fa1616cb421828e31a`。既有檔案 git diff 為空。總工時與 AI 額度未知。

## HAT 靜態交接

同對話讀取 GitHub，非跨對話重測。七項 PASS，無阻塞缺檔。管理索引與正式狀態留理乃更新。

- PASS 進度依 PROJECT_STATUS.md 首節，CP49-00 取代逐人排程。PR #7、#8 即時查詢均已合併。
- PASS 裁定依 DECISION_LOG.md D-20261216-02 至 05 及 FOUNDATION.md。04 取代 01 排程，05 核准 CP48 結案。
- PASS 驗收依 cp48/handoffs/CP48-CLOSE.md 與本次測試。理乃核對與工程重跑分列。
- PASS 權限依工單，僅交付清冊、工具、測試、報告。
- PASS 凍結依 ROADMAP.md 及工單，原始 HTML、公式、矩陣、提案與 CP48 原件不動。
- PASS 下一步依工單，由理乃驗收、同步及防返工 HAT。
- PASS 未解項依 CHANGE_CONTROL.md、CP48-CLOSE.md 與上列研究清單。不得重做已核准方向或無依據重開。
