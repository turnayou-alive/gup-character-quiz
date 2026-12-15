# CP48T 候選資料建置

在專案根目錄以 Python 3.10 以上執行 `python3 cp48/build.py`，只需標準函式庫與完整 checkout。請保持 Python 斷言啟用。可用 `git diff --exit-code -- cp48/candidate.json cp48/matrix.csv cp48/report.json` 檢查重建結果。

建置會在兩個獨立暫存目錄，以不同雜湊種子各執行一次遷移及回歸測試。程式核對 manifest 的來源 blob、RC04 快照、五層資料關聯、CSV 每個欄位與 CP48B 歷史報告。兩次產物位元組一致後才寫入 cp48 並列印 SHA-256。若失敗，既有產物不能代表本次結果。歷史報告固定為此 checkpoint 的驗收基準，後續調整需另行審查。

- candidate.json 保留五層資料、歷史、待審項與每份來源的原文資料。查看 dispositions[].unmappedTopLevel 可找到未映射的頂層欄位，其中也包含中繼資料。
- matrix.csv 為 L2 長表，UTF-8 BOM，依角色、維度、候選值降序及標籤排序。空值與零不同，撤回請參考 state。
- report.json 為本次回歸報告。L3 不計分，L4 與 L5 仍待映射。通過結構檢查不代表角色考據或語意已審定。
