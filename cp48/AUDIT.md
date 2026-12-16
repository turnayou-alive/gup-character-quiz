# CP48C-01 審查說明

從專案根目錄使用 Python 3.10 以上，僅需標準函式庫。

```sh
python3 cp48/audit.py
python3 -B cp48/test_audit.py
```

工具讀取現有 CP48T 產物與 manifest 指定的 33 份原件，檢查 Git blob、候選內嵌原文及矩陣。可用 `--out 目錄` 指定其他輸出位置。三份產物均會重新生成，人工裁定請另存並以識別碼關聯。

- scope-review.csv 每列對應一筆沒有 supersededBy 的 L3，包含撤回、未知、假設及標為 superseded 的末端記錄。以 file 與 jsonPointer 對回原件。sourcePath 是遷移時的路徑，CP13 的二元素陣列及 CP45 共用校準另有展開。original 為直接原文，evidenceAndSourcesByPointer 包含上層脈絡，並非每一個網址都直接支持該細項。priorEvidence 追溯先前版本。所有建議待審，未獨立核實外部網頁或動畫。
- hold-review.json 保留原來 18 組，拆分為 142 個審查項。以 item 的 id 對應原始位置。空角色清單代表未指定個人。related_only 表示有同角色、同標籤或人工對照的後續記錄，須再判斷是否回應問題。not_established 表示未確認覆蓋。兩者皆未結案。
- integrity-audit.json 的 roster 可由角色查回 detailId，含明列成員的車組。potentialOverlap 僅列同名及人工選取的語意風險，未窮舉同義詞。unmapped 依 CP48T handledTopLevel 比對頂層欄位，巢狀資料仍需人工核對。crossLayer.issues 為結構異常，隔離項的待映射引用另見 isolation。特殊決定見 specialChecks。
