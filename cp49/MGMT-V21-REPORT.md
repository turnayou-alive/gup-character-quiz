# MGMT-V21｜最小管理優化工程送審

2026-12-22（台灣）。[工單](MGMT-V21.md)核准執行，V2.0 正式有效。本 PR 提供 V2.1 候選。獨立驗收及 HAT-004 待理乃執行，合併、正式採用與結案另核。

## 範圍與證據

核准基準 `0226605f182a478fd9d8e4c757f171c315a2bf5e` 至執行 main `7167c2ed383e1a0ae6cafeaffed2389cb79e5fd9` 只有新增工單，Blob `c67f3c1eb94d55a672db02b1e960c2859abdbb22`。工作分支 `mgmt/v21`。僅修改下表六檔及新增本報告。逐份歷史連結固定於核准基準，包含移出的進度、依據及全部舊文字。此處為交付時點的驗證紀錄。

|文件及原版|原位元組|送審位元組|責任|
|---|---:|---:|---|
|[AGENTS](https://github.com/turnayou-alive/gup-character-quiz/blob/0226605f182a478fd9d8e4c757f171c315a2bf5e/AGENTS.md)|2679|1066|啟動、導航|
|[PROJECT_STATUS](https://github.com/turnayou-alive/gup-character-quiz/blob/0226605f182a478fd9d8e4c757f171c315a2bf5e/PROJECT_STATUS.md)|2033|1965|唯一現行進度與下一步|
|[WORKING_PROTOCOL](https://github.com/turnayou-alive/gup-character-quiz/blob/0226605f182a478fd9d8e4c757f171c315a2bf5e/WORKING_PROTOCOL.md)|4805|4053|協作、權限及交接|
|[DECISION_LOG](https://github.com/turnayou-alive/gup-character-quiz/blob/0226605f182a478fd9d8e4c757f171c315a2bf5e/DECISION_LOG.md)|7501|8469|裁定、來源、取代及權限|
|[ROADMAP](https://github.com/turnayou-alive/gup-character-quiz/blob/0226605f182a478fd9d8e4c757f171c315a2bf5e/ROADMAP.md)|2675|1077|順序、目標及邊界|
|[FOUNDATION](https://github.com/turnayou-alive/gup-character-quiz/blob/0226605f182a478fd9d8e4c757f171c315a2bf5e/FOUNDATION.md)|3747|2040|穩定工具及資料繼承|
|合計|23440|18670|減少 4770 位元組，約 20.3%|

UTF-8 原始位元組實測，不計新增報告。舊啟動指引列八份根目錄管理文件合計 30,079 位元組，另列多份 checkpoint。新固定入口四份文件合計 15,553 位元組，其餘依任務補讀。這是文件整檔規模比較，舊指引只需狀態首段，新規範與裁定亦可按適用節讀取。實際閱讀、傳輸、額度節省均 UNKNOWN。SHA、PR、工單、凍結、HAT 和所有必要安全核對仍須完成。

## 17 項工程驗收

PASS 表示對應的工程或流程邊界核對完成。E1 的實際遠端資料及 E3 的第二軌於送審時回報。E2 驗收的是兩種測試分開記錄，真正的 HAT-004 結果為 **UNKNOWN，未執行**。

|項目|結果|證據與限制|
|---|---|---|
|A1|PASS|[現況](../PROJECT_STATUS.md)獨管階段、最新成果、待授權與下一步。|
|A2|PASS|[啟動](../AGENTS.md)只導航，[規範](../WORKING_PROTOCOL.md)只管流程與權限，[路線圖](../ROADMAP.md)只排順序與邊界，[基盤](../FOUNDATION.md)只索引工具與繼承。|
|A3|PASS|[裁定紀錄](../DECISION_LOG.md)以事件、原件及取代關係查閱。舊送審文字有固定版本，歷史報告不重寫。|
|B1|PASS|唯讀核對下列三例。工程實作先對原裁定，不將既有核准退回重審。|
|B2|PASS|WORKING_PROTOCOL 的「逐次授權」分列企劃審定、工程執行、正式採用、PR 合併、階段結案。工單第 1 節適用邊界原文保留。平台安全政策、工具權限、連接器授權、使用者確認機制不受取代。|
|B3|PASS|原 D-20261216-01 至 07、三組階段裁定、全部原話及取代依據保留。MGMT-V21 只索引核准原件。D-02、D-06、D-07、R06 與 27 項永久限制仍可追溯。|
|C1|PASS|驗收依 SHA、PR、授權、凍結及七項 HAT 啟動。追分數查基盤與原 ID，重開查變更控制，查測試歷史讀正式紀錄。|
|C2|PASS|核准基準六份全文及 c74967c 的完整狀態均按固定 commit 與路徑驗證。見下節。|
|C3|PASS|紙上模擬單純進度變化見下。不執行階段轉換。|
|D1|PASS|以執行基準比對遞迴 Git tree，317→318 個檔案項目，六改一增。其餘 311 項路徑、模式、類型、物件 ID 全同，含本工單。|
|D2|PASS|保留原六檔 30 個標題、36 個不同 Markdown 連結目標及裁定檔 8 行引文。程式依賴、固定 Blob 與 R06 兩段原文檢查見下。|
|D3|PASS|完整回歸 163 通過、0 失敗，15.438 秒。|
|D4|PASS|兩個種子各從乾淨副本產生，與正式成果 cmp 相同，含複製 2.484 秒。未提交生成物。|
|E1|PASS|核准點至執行點僅新增工單。白名單七檔，分支 mgmt/v21 單一 PR。最終 head、base、mergeable 與回讀結果記於 PR 及對話。|
|E2|PASS|下列七項為 V2.0 靜態核對。HAT-004 另由理乃執行，未預填正式測試紀錄。|
|E3|PASS|GitHub 本報告及送審 PR 保存證據，另以繁中對話簡報回報結果與成本。|
|E4|PASS|核准範圍僅工程送審。合併、V2.1 正式採用、結案及後續啟動權限均未推定。|

## 啟動核對與限制

2026-12-22（台灣），以上述 main 為準。同對話資訊恢復 7 PASS、0 FAIL、0 UNKNOWN。

1. **PASS 進度**。git fetch 與 gh pr list、gh pr view 核實當時無開放 PR，#19–21 已合併。#21 merge `c74967c132b027a99b06c3a05e08de6519b45e3a`。CP48、CP49-00、CP49A–E 已結案。依核准點狀態辨識其餘文件舊送審文字。
2. **PASS 裁定**。D-02 限制未核偵察，D-06 已核定作品範圍，D-07 核定 V2.0。R06-01 承接 R02-36，未新增事件。
3. **PASS 已驗收範圍**。[D/E 報告](CP49DE-CLOSE-REPORT.md)記錄工程 163 項及理乃歷史比對。工程測試本輪由 Codex 重跑，不代稱理乃重跑。
4. **PASS 授權**。[工單第 1、2 節](MGMT-V21.md)和製作人執行指示限定本次管理文件及送審，合併另核。
5. **PASS 凍結**。正式 HTML、矩陣、計分、候選值、角色資料、台帳、覆層、歷史工單與報告、程式及測試皆未改。[變更控制](../CHANGE_CONTROL.md)規定觸發條件及另行授權，不重開。
6. **PASS 下一步**。工程交付後理乃獨立核對，HAT-004 需真正新對話唯讀查即時 main 及已核對 PR head，不能預給答案。揭露可能帶入上下文、無法保證完全記憶隔離。依另行授權記錄結果，未修改[正式測試歷史](../HANDOFF_TEST_LOG.md)。
7. **PASS 未解**。[原索引](CP49DE-CLOSE-index.json)保留 1,647 列。F 為 10 筆證據路由、3 筆核准隔離、6 項跨列限制。G 為 469 筆整批權限、兩組三個條件選鍵。F/G、CP50 均未啟動。

### 唯讀例證與最小寫入

- 查 decisions 的 `15:/details/0:1:romance_enthusiasm`，沙織 0.95 依[原裁定](CP49DE-CLOSE.md)繼承，只核對身分、值、理由與用途。不得改舊未知值或啟用計分。此處為本次查驗紀錄，數值權威仍在原件。
- evidence.approvedExcluded 三個原 ID 對應米卡臨機指揮、安丘比偵察及通用高光。各列 effective 仍為 null。不得由核准值推斷證據已核實。
- authorityReview.ids 的 469 筆沿用歷史審查，只整批核對權限，不追認正式採用或逐列重評。

C3 假設已有可引用結案授權且只需更新進度。舊六檔各有階段動態，若逐處同步估計涉及六檔；候選流程只寫 PROJECT_STATUS 一檔。新增裁定或正式報告不屬此情境，須各按原件、授權及權責記錄。此為模擬，實際階段寫入零檔，未以安全提示頻率評量。

### 依賴與驗證方法

- git grep 掃描 Python 與測試。horizontal_pilot.py 讀取 D-05/06/07 標題，ledger.py、horizontal_matrix.py、reconcile_latest.py、foundation_review.py 與 score_inheritance.py 保留來源引用。test_reconcile_latest.py 核對裁定錨點。effective.py 解析引用，test_effective.py、test_foundation.py 涵蓋引文與不存在來源。CHANGE_CONTROL 及其「未知不假結案」「重開條件」未改。
- 逐段核對 cp49/decisions.json 對 DECISION_LOG 的兩段原文，保留標題及大小寫引用。R06 Blob `cedbf0641cb48764084b0e8f5fe25873c192e901` 不變。既有 pinned 檢查與完整重建涵蓋 04、A、B、D/E 的固定資料與工單。未發現依賴六檔舊整檔雜湊而失效的程式。
- 以 git show 讀原文，比對標題、引文及連結集合。固定文件依 git cat-file 與 git show 驗證 commit:path，含[更早的完整狀態](https://github.com/turnayou-alive/gup-character-quiz/blob/c74967c132b027a99b06c3a05e08de6519b45e3a/PROJECT_STATUS.md)內的 B/C 結案及外型驗證。核對 Git 物件，不聲稱一般網頁或跨帳戶存取測試。首次檢查在新增報告前指出報告連結尚無目標，補齊本檔後重驗。沒有放寬檢查或修改依賴。
- 以 git diff --check、git diff --name-status 及 git ls-tree -r 比對執行基準與送審樹。沒有新增管理工具或資料庫。

## 工程測試命令與輸出

實作提交 `bb0645096f544371e9760d24c2e6f29527bac8c1`。測試後僅補本報告。兩個乾淨副本使用相同 Git 歷史。各套件檢查失敗即停止，輸出摘要如下。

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
git diff --check 7167c2ed383e1a0ae6cafeaffed2389cb79e5fd9 HEAD
```

|套件（依上列順序）|實測通過|失敗|
|---|---|---:|
|CP48 build、audit、overlay、semantics、03b、03c、04|22、6、8、8、8、8、9|0|
|CP49 ledger、effective、foundation、horizontal_pilot、horizontal_matrix|11、10、7、8、11|0|
|CP49 reconcile_latest、approved_candidates、close_candidates、score_inheritance、close_de|9、10、10、10、8|0|

build 輸出 passed 22，重複摘要只計一次。其餘 16 套件均為 OK，副本無變更。17.json、51.json 及正式 JSON 的 SHA-256 均為 `b536170c3f0baf98d8654670ef34476fd988f8525ee7e434811188a9d02c5904`。

台灣 02:18:07 首次執行基準核對至 02:21:36 完整測試結束共 3 分 29 秒。完整送審耗時另見 PR，環境啟動等待另計。連結檢查補驗一次，程式與回歸返工零次。AI 額度 UNKNOWN。獨立驗收、HAT-004 與核准結果均未預填。
