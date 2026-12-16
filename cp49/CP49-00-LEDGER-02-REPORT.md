# CP49-00-LEDGER-02 工程交接

2026-12-16 UTC，工程測試通過，待理乃審查。工單 `468719a6b4fe822edf23193d86ef5ce5342e25b0`。PR #9 合併基準 `e516582000f6503afdf93bd6443a838c95920777`，實際 checkout 為 main `4e598ca8b15ced224b5d6bb93b381f576b4010b0`，兩者只差工單與狀態文件。分支 `cp49-00/ledger-02`，實作 `f9efc12d784a44342f8f47f7f8684c615fc5a2e3`，[PR #10](https://github.com/turnayou-alive/gup-character-quiz/pull/10)。本報告另行提交，最終 SHA 見 PR。

## 交付及接手

只新增 cp49 下 decisions.json、effective.py、test_effective.py 及本報告。未改 ISSUE_LEDGER.json、PR #9 原件、CP48、管理文件、正式 HTML、公式、矩陣或提案數值。未校正、未映射、未合併。

正式 events 為空。142 主項與 1588 子項的 effectiveStatus 全為 null，摘要顯示 UNDECIDED。索引 initialStatus 及 suggestedStatus 為背景，不會派工。已核定方向與永久限制仍有效。主項狀態不傳播至子項或同標籤項目。

從根目錄執行以下唯讀查詢。Python 可用 `from cp49.effective import load` 取回 `ledger, rows = load()`。

```bash
python3 -B cp49/effective.py
python3 -B cp49/effective.py --id item/CP22/holds/0
python3 -B cp49/effective.py --id CP15/rows/0/traits/0
python3 -B cp49/effective.py --review decisions
python3 -B cp49/effective.py --review tags
python3 -B cp49/effective.py --review gaps
python3 -B cp49/effective.py --review routes
```

- decisions 分列 9 筆繼承方向、原問題限制及本層最新明示事件。tags 列出 241 個有同標籤引用的子項與引用範圍，不宣告等價或結案。
- gaps 保留原始 66 筆證據缺口、175 個風險標記、24 個隔離 ID、14 個研究項。屬歷史索引，複核當前狀態請查 ID。
- routes 分開未裁定主項的歷史路由、最新事件明列的剩餘工作、永久限制。初始路由為 CP49 108、CP50 7、研究 14，另有 27 個永久限制，可重疊。子項查詢保留父項永久限制。事件的 remaining 是完整剩餘清單，空陣列表示該事件未列其他工作。

## 如何由理乃追加裁定

僅在有正式依據後於 decisions.json 的 events 尾部追加。欄位範例可看 test_effective.py 的 event() 與 fixture()，測試樣本沒有正式效力。

- eventId 全域唯一，targetId 必須是原主項或子項 ID。首次 previousEventId 為 null，之後必須精確指向相同對象最新事件。status 限 CHANGE_CONTROL.md 六種狀態。重複狀態、分叉、未知欄位及重複 JSON 鍵會遭拒。當前版本只接受狀態轉換，未支援同狀態的純文字修訂。
- source 為裁定來源，basis 為至少一個依據。每個引用以 file 加 pointer 指向庫內 JSON 值（支援 ~0、~1 與 null），或 file 加 quote 指向 Markdown 原文。請用穩定的相對路徑。來源移動或原文被刪會導致讀取失敗。
- reason、impact、authorization 皆須明列。relatedIds 不可自指、重複或指向不存在的 ID，只作關聯。remaining 各筆指定 route（CP49、CP50 或 research）與 work。永久限制獨立繼承，不可由事件取消。
- 從 RESOLVED、SUPERSEDED、EXCLUDED 轉出須額外指定 trigger，限 new_evidence、contradiction、test_failure、producer_request。history 保留舊依據，新依據由本事件提供。變更時以可信前版比對，防止刪除或改寫歷史。例如在已有覆層的版本上取 `git show <前版SHA>:cp49/decisions.json` 存成暫存檔，再執行 `python3 -B cp49/effective.py --previous <暫存檔>`。可加 --overlay 指定待驗檔。
- 限制：單看現檔無法偵測整段歷史遭刪，須傳入可信前版。工具驗證引用可讀與欄位齊備，不鑑定授權真偽或語意充分性。請理乃檢查授權、依據適用範圍、同標籤關聯及未決工作，再判定狀態。既有資料入口仍由 cp48/final_review.py load() 提供。

## 測試證據

Python 3.12.14。先以正式空覆層執行新增套件，10/10。再在獨立臨時 clone 放入新工具與測試，將 fixture() 的兩筆模擬裁定放在臨時副本的預設路徑，確認恰有兩筆有效狀態後才跑下列回歸。可在該臨時副本根目錄以此重現樣本，切勿在正式工作樹寫入測試裁定。

```python
import json
from cp49.test_effective import fixture
from cp49.effective import OVERLAY, load
OVERLAY.write_text(json.dumps(fixture(), ensure_ascii=False), encoding="utf-8")
assert sum(r["effectiveStatus"] is not None for r in load()[1].values()) == 2
```

| 命令 | 通過數 | 退出碼 | 秒 |
|---|---:|---:|---:|
| python3 cp48/build.py | 22 | 0 | 0.537 |
| python3 -B cp48/test_audit.py | 6 | 0 | 0.326 |
| python3 -B cp48/test_overlay.py | 8 | 0 | 0.304 |
| python3 -B cp48/test_semantics.py | 8 | 0 | 0.315 |
| python3 -B cp48/test_03b.py | 8 | 0 | 0.395 |
| python3 -B cp48/test_03c.py | 8 | 0 | 0.391 |
| python3 -B cp48/test_04.py | 9 | 0 | 0.851 |
| python3 -B cp49/test_ledger.py | 11 | 0 | 0.616 |
| python3 -B cp49/test_effective.py | 10 | 0 | 1.224 |

既有 80 + 新增 10，共 90 項、0 失敗。build 內部兩輪僅計一次。完整臨時驗收耗時 5.915 秒（含 clone、載入、回歸與下列重建），總工時與 AI 額度未知，測試失敗返工 0 次。

以 PYTHONHASHSEED=29、103 各跑 python3 -B cp49/ledger.py 及 python3 -B cp49/effective.py，退出碼均 0。兩輪生成耗時 0.211、0.198 秒，讀取 0.059、0.066 秒。兩輪 CP48 與索引 git diff 均為空。新增套件另在兩個獨立輸出檔驗證生成內容及有效裁定輸出逐位元組相同。

- 索引兩輪 SHA-256 均為 `dce459897ae12f429d945c47d04379679b29bfa6237038fa1616cb421828e31a`。
- 臨時裁定檔前後均為 `83b5e96ecaf5c972392bfa699a0cf9f6bfbd78a8783591cc2f94dd5e30fced83`。
- 正式空覆層 SHA-256 為 `2be06cc97b8f2bf2ae7139c1ab4dd9a2fe8075c902a71216cc6927c42073e22f`。

## HAT 靜態交接

同對話回讀，七項 PASS，無阻塞缺檔。① PROJECT_STATUS.md 指向 LEDGER-02，GitHub 確認 #9 已合併。② DECISION_LOG.md D-20261216-02 至 05 與 FOUNDATION.md 繼承限制有效。③ LEDGER-01 80 項及本輪 90 項均為 Codex 工程測試。④ 工單授權僅限四檔，正式裁定留理乃。⑤ ROADMAP.md 凍結維持。⑥ 交理乃驗收、清理狀態及同步管理入口。⑦ CHANGE_CONTROL.md 防返工與未決證據仍須人工審核，CP48 不重開。

PANZER VOR！
