# CP49-00-FOUNDATION-04 工程驗收報告

2026-12-16，分支 `cp49-00/foundation-04`，[PR #12](https://github.com/turnayou-alive/gup-character-quiz/pull/12) 待理乃審查，未合併。工單基準 `a55e03dc29d113c0d459838f8c26ff667569c7cf` 至啟動 main `237792e4b1c83e0d5476ea99e8784b3e838c1748` 僅新增工單。GitHub 實查 PR #11 已合併 `aa8d04101566f393066f38f7f520b874a189f38c`。六份實作與草案 commit `ff5f288b71789fcbe9fab135ff6a7c558747b250`，本報告另提交。

## 變更與權限界線

- [effective.py](effective.py) 僅放寬非結案同狀態修訂。剩餘工作不可清空，路由與工作文字組成的集合須改變；重排、純空白差異、重複列及單改理由均無效。關聯 ID 集合須保留。沿用先前事件 ID、唯一事件、引用解析、理由、影響、授權及欄位檢查。可信前綴仍須顯式傳 previous。未修改 ledger.py 或 check_transition，已結案的同狀態事件即使帶 trigger 也拒絕，跨狀態重開限制不變。
- [CP44 待核單一事件](cp44-pending.example.json) 僅示範。D-20261216-06 已決定動畫納入、漫畫補充研究。正式 R05 仍顯示作品範圍待決，舊快照 producerQuestions 同步落後，兩者均不得用來重問。以 R02-36 為前件，僅在暫存檔追加第 159 事件，DEFERRED 及永久限制不變，研究改核第 4 話三人個別演出。理乃須另核正式 ID、授權與前件，查當時最新可信覆層後才可追加。程式只能驗格式及工作集合差異，無法認證授權者或判斷改寫是否語意相同，仍須人工審查。
- [產生器](foundation_review.py) 讀取固定 R05 commit `bc0b99700d4f5448a9710fc0713767a0477c0498`，驗證 LEDGER-03 快照雜湊、所有原 ID 與歷史指標內容。需要完整 Git 歷史。[查閱表](foundation-review-04.md) 保留原 ID，逐筆列出 29 筆方向的可定位檔案原文及判斷界線，共 20 個特徵。來源多為摘要、觀察及企劃轉述，無法還原未保存的製作人逐字對話。不得把方向或暫留說法當作分數核准。永久限制直接查正式事件。
- 212 筆修訂整合為 197 組，保留各候選及來源，採用 0。66 缺口與 175 風險的原 ID 不重複，按同角色、層、維度與標籤有 39 組共現，合計 202 組。16 筆舊值沿用免另派，其中 4 筆風險移交後繼。1,572 未裁定子項仍為庫存。實際 126 主項有剩餘路由，三項跨路由，分工時不能整份重派。14 項研究另列，未開始考據。
- [管理差異與 HAT-003](V2-HAT-003-DRAFT.md) 逐檔提供草案與七項驗收條件。本次僅同對話靜態定位 7/7。正式管理入口、裁定、原始台帳、CP48、HTML、候選矩陣、公式與提案值未改。不啟動 CP49A 或 CP50。

## 實測與重現

在獨立臨時 clone 加入工程檔，以正式 R05 為基準，執行以下 Bash 命令。臨時副本內 build 既有產物無差異。

```bash
set -e
python3 -B cp48/build.py
for f in cp48/test_{audit,overlay,semantics,03b,03c,04}.py cp49/test_{ledger,effective,foundation}.py; do
  python3 -B "$f"
done
for seed in 17 51; do
  export PYTHONHASHSEED=$seed
  python3 -B cp49/effective.py > /tmp/effective-$seed
  python3 -B cp49/foundation_review.py > /tmp/foundation-$seed
  cmp /tmp/foundation-$seed cp49/foundation-review-04.md
done
cmp /tmp/effective-{17,51}
python3 -B cp49/revision_audit.py > /tmp/replay04
cmp /tmp/replay04 cp49/revision-audit-03.json
```

- 既有 22 + 6 + 8 + 8 + 8 + 8 + 9 + 11 + 10 = 90，build 內部兩輪只計一次。[新增 7 項](test_foundation.py) 覆蓋 CP44 推演、無效修改、重排、來源與權限、結案保護、前綴及清單追溯。97 通過，0 失敗。Codex 工程驗證，未代替理乃驗收。
- 兩個種子的查閱表及有效狀態輸出逐位元組相同。LEDGER-03 重播亦與原快照一致。查閱表 SHA-256 `07ed697a4e7e480f3ad3639793b9942d995de754f2e408bb6db381fc4fa51d10`，正式覆層 `5dcc8ac7f13ffed47201034fa21b82f9600c480f08c7c16df7220efb6cf45885`。
- 14:03:27 至 14:07:06 UTC，啟動核對至建立 PR 3 分 39 秒，另計報告及回讀。新增套件單跑一次，完整驗收一次含 clone 及重現檢查 7.196 秒。失敗返工 0 次，AI 額度未知。

## 交接結論

工程可送審。請理乃核對引用界線與同狀態追加方案，再決定正式同步 CP44 及 V2 入口。真正跨對話 HAT-003 待執行。沒有需要製作人重新裁定的作品範圍或數值。
