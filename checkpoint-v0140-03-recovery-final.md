# V0.14.0 Recovery Checkpoint 03
2026-12-07 — 開發基準歸檔，非正式發布，非原始 CP03 逐字復原。

## 基準與規則
正式 V0.13.12 不變。開發基準 focus-v0140-recovery-16.html。新工作另建檔案，禁止覆蓋歷史 checkpoint、force push、discard；提交後回讀驗證。不得公開私人對話或個人 QA。
獨立 HTML，無執行期 AI/token；65角色，32題庫，核心8–10題含開場；三維度同等重要，開場偏好調權重；複選上限半數；影視為主。未知 .15；B只影響選題；關係性、延伸推薦及複合特徵不增加核心分數。資訊不足不排名，有限資訊無名次，理由可追溯，延伸最多3位且可不足。

## 復原成果
p487/v517/a280，共1284筆，歷史1297（488/517/292），淨差13，不等於已辨識13筆遺失資料。集合35/32/21，啟用33/29/21，共83/88。
Recovery17：910組跨版本配對全部一致，59150角色分數紀錄；非歷史輸出逐筆重現，非玩家命中率。65場理由17807筆及195延伸推薦無規則違反，歷史快照訊號未測。Recovery16 人工並列第一2/5/11/65人及三種資訊狀態名單一致性通過，非真正瀏覽器測試。

## 未決事項
13筆淨差異、Q23暫定映射、Q25歷史映射、Q17以弱勝強後期嚴格定義；土屋等弱證據、evidenceConfidence型別、舊audit/alias及metadata待查。勿湊數。
B係數 .12 與分類為重建參數，非歷史原值；Q17集中增加，A/B保留。合成模擬不能代表真實玩家。
第二至第十名同分邊界、有限候選第五位同分專門測試、大量候選版面、QA完整欄位、歷史訊號、瀏覽器及Pages部署待驗證。
friendly、sport獨立深度鑑別；sport目前20角色均.8，重新校準，不直接合併 athletic。

## Feature04 恢復順序（建議）
1. Recovery16另建候選，瀏覽器與操作QA，本機匯出不送正式表單。
2. 移植 voice draft 文字與Q4/Q21互斥，核對新題庫再套用。
3. 移植 relationship A/B：晚期可選，A不顯示/B顯示，1:1，核心相同，不影響排名或核心選題。可能11題，須解決8–10題預算；測試restart/back/preview/QA。不直接覆蓋舊HTML。
4. 與使用者逐項校對集合、隸屬度、場景題；調校B、Q17及其他同分邊界。真實焦點群體優先。
5. 整合回歸、正式候選及交接。無精確對話剩餘長度計量，定期checkpoint。

## 主要依賴（Git blob SHA）
- focus-v0140-recovery-16.html — 1ccc8672e153988e70fe029af45ae48341f57dc5
- checkpoint-v0140-03-export-recovery-08.json — 14e9626583c549ec9143ca92ff41d353d291152a
- checkpoint-v0140-03-export-recovery-10.json — e7e8026e19505a6ac0ff809ae9733066802992b2
- checkpoint-v0140-03-export-recovery-11.json — 9ea52d4fa3bce711f762de63b084f59b6915a8f1
- checkpoint-v0140-03-export-recovery-17-test.json — 846ec6f9376702e80684b2848228454703670eaa
- checkpoint-v0140-03-export-recovery-17-reasons.json — ff1f0afc5a2c1a0d1f1f0f099438944aaca186bc
- feature-v0140-04-relationship-ab-draft-01.html — 475e38ce5d43ce03ac87cfcf005cde1d3b07407c
- feature-v0140-04-voice-draft-01.html — 644509638e04d9f05f607a48540703a4a1f2c026
其餘歷史復原檔案為 checkpoint-v0140-03-export-recovery-01 至 11.json，以及 recovery-12/13/14/15/16/17-test.json；各自獨立保存。
