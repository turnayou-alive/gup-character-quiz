# CP50-01-SLA-PILOT｜參數語意演進調查交接

Codex 給理乃 · 2026-12-24（台灣） · V2.1 · 企劃判讀用

**已確認題意重疊，尚未證明數值錯誤繼承。** 最有力的證據來自 V0.12.1，同一份題庫以兩個不同的故事鍵表達「失敗仍保持風格」。重要反例是磯邊典子，她在新增 resilience 之前沒有 persist，無法用舊鍵直接搬值解釋她的 1.0。

請優先確認玩家在選項中喜歡的究竟是持續追求目標、逆境中保持風格，還是日常鮮明的自我。三者是否應分開、如何使用現有資料，仍待企劃判讀。本文沒有裁定新值、認定語意等價或核准映射。

## 交接狀態與調查方法

- [調查基準](https://github.com/turnayou-alive/gup-character-quiz/tree/78cb5d958e0dd945aee24447bd1fcedb06e8fb30)為 `78cb5d958e0dd945aee24447bd1fcedb06e8fb30`。原調查前後本地 HEAD 均為 `6581dbe55d665ecceacde73c2d7caed71b4b79ed`，工作樹乾淨。兩端只差 PROJECT_STATUS.md 的內容，管理現況已從遠端讀取。
- 啟動靜態 HAT 七項 PASS。[PR #25](https://github.com/turnayou-alive/gup-character-quiz/pull/25) 已合併，CP49 已結案。[現況](../PROJECT_STATUS.md)記錄 CP50-01 索引工程已驗收，55 筆仍待判讀。沿用 [CP49G-BATCH-01](../DECISION_LOG.md#cp49g-batch-01) 及原有限制。原調查僅授權唯讀，製作人後續另請將報告交付 GitHub。此文件不變更專案狀態。
- 依 Git 祖先關係讀歷史 Blob，解析 HTML 內嵌 DB 與 V0.11 JSON。44 個物件中 42 份可解析，另兩份圖片診斷頁無題庫。按字典、選項、目標角色欄位及證據去重得到 12 個切片。Git 提交順序只能證明保存先後，恢復稿、平行試驗及 RC 的承接另查原件。
- 補充清冊 142 份 JSON，根目錄掃描命中 59 份相關鍵或文字。排除僅表示歸屬的 scope=individual。沿 [CP48 基準](../cp48/baseline.json)、[CP49A 修訂鏈](../cp49/CP49A-CLOSE-index.json)、[CP49G 引用權限](../cp49/CP49G-index.json) 至 [CP50-01 索引](CP50-01-index.json) 逐 ID 比對。未做外部作品研究、重評角色或執行正式計分。
- 下方附表保留完整 Commit、Blob、路徑及原件連結，適合核對個案。題號和選項以零起算，Golden 題號以一起算。

## 三鍵演進

|鍵|首次可驗證位置|字典原文|實際維度|
|---|---|---|---|
|persist|V0.11 index.html，3c41ce8|堅持自我|a|
|individual|V0.12 focus-v012.html，5b89e06|堅持自我風格|p|
|resilience|V0.12.1 focus-v0121.html，d9d4472|即使遭遇挫折，依然保有自己的風格|a|

三鍵後續未見字典直接改名或改寫。V0.12.1 的 a 維度從「角色故事」擴為「原作表現與故事魅力」。應依專案中文定義解讀，不能直接套用英文常見詞義。

|階段|persist|resilience|individual|
|---|---:|---:|---:|
|V0.11|4 人，二元|無此鍵|無此鍵|
|V0.12|4 人，fuzzy|無此鍵|10 人|
|V0.12.1|4|12|10|
|V0.13.6|4|13|10|
|Recovery 12 至 RC04|7|13|13|

早期二元存在不可換算為 1.0。缺值、未知和明示零分開保存。V0.12.1 同時持有 persist 與 resilience 的角色僅安丘比和米卡，沒有整批直接搬移的證據。

## 題庫變更與確定性

1. V0.11 的 persist 涵蓋 Q2:2 珍貴特質、Q5:3 繼續自己的路、Q14:2 賽後致意、Q17:3 失敗仍保持風格、Q23:0 堅守信念、Q25:5 面對勝負仍維持風格。
2. V0.12.1 的 Q17:3「即使失敗仍不失自己的風格。」沿用 persist，Q25:6「即使遭遇挫折，依然保有自己的風格」新增 resilience，Q30:14「堅持自我風格」使用 individual。三者並存到 V0.13.12，見[當時的標籤盤點](../personality-narrative-tag-audit-v01312.json)。
3. [恢復 09](../checkpoint-v0140-03-export-recovery-09.json) 到[恢復 10](../checkpoint-v0140-03-export-recovery-10.json) 移除 Q14、17、23 舊 persist 選項。恢復 10 的 /patches/0 引用 message 457，記錄 Q14:3「即使沒有獲勝，仍然為自己的戰車道感到自豪。」使用 resilience。沒有明示 Q17:3 直接遷移至 Q14:3 的指令。
4. Q31:5「有自己的步調，也很重情義」從 [individual, devoted] 變為 [individual, loyal]。保留 individual 的同時換了共同標籤。[CP30](../optimization-giri-intent-30.json) 的 /existingOptions/2 及 /finding 已指出義氣與忠誠混用。Unique Bank Pilot 曾停用部分題目，RC02 沒有全數沿用。
5. RC01–04 的 Q2:2、Q5:3 使用 persist，Q14:3、Q25:6 使用 resilience，Q27:3、Q30:14、Q31:5 含 individual。RC03 起 Q19:6 加入 [easygoing, individual]。三鍵命中的歷史 HTML 選項均未另設 op。題號或文字相同仍須比對完整標籤及用途。
6. [Golden 初審](../optimization-golden-mapping-audit-01.json) 的 3:4 曾提出 a:resilience 與 p:individual，原文「即使面對廢校危機與強大的對手，仍然保持原有的樂觀與個人風格。」[後續代理](../optimization-golden-disposition-06.json) /rows/16 只指 Q14:3。請核對樂觀、個人風格與戰車道自豪的覆蓋差異。7:5 則由[早期提案](../optimization-golden-hold-integration-07.json) /rows/11 的 19:2 到[RC03 實際位置](../optimization-rc03-integration-10.json) /edits/6 的 19:6。兩例皆不自動認定等價。

## 四個優先個案

### 磯邊典子 ID 8

[V0.12](../focus-v012.html) 的 fuzzy.a 僅有 belong 0.8。[V0.12.1](../focus-v0121.html) 的 DB.characters[8].fuzzy.a 同時出現 effort 0.4、teamwork 0.7、resilience 1.0。這是目前可定位的第一份 1.0。該提交只新增 HTML。角色描述為「TV：以排球部的團隊精神帶領鴨子隊。」當時 draft，V0.12.2 起逐鍵信心 provisional。

[CP15](../optimization-all-character-audit-15.json) /rows/8/traits/22 保存 unverified 與 semantic-or-attribution-review。[CP25](../optimization-duck-mallard-evidence-25.json) /details/0–1 補充復部目標及日常練習，/crewEvidence/0–1 保存車組共同目標及堅持，/changes/0 修訂 focus。CP25、[CP26](../optimization-duck-mallard-salience-26.json) 未修訂該 resilience。CP49G 的 L2/8/a/resilience 仍為 inherited_baseline 1.0。

**最初為何給 1.0 仍為 UNKNOWN。** 製作人提出「為目標堅持不懈」供研究，請區分復部目標、日常練習、團隊毅力及本人逆境中的風格。

### 安丘比 ID 40

V0.12.1 僅典子與安丘比的 resilience 為 1.0。[CP36](../optimization-anzio-evidence-36.json) /overrides/0/a/resilience 下調至 0.65，逐值理由不完整。persist 0.80、individual 0.85 保留。請比對製作人觀察與現有來源，區分個人處世態度、團體作戰及有限資源下的應對。未建議恢復舊值。

### 西絹代 ID 48

[恢復 02](../checkpoint-v0140-03-export-recovery-02.json) /nishiFukuda 及[恢復 07](../checkpoint-v0140-03-export-recovery-07.json) /changes 保存 message 474 的 persist 與 individual 各 0.95。[CP41](../optimization-chihatan-evidence-41.json) /overrides/2 將 individual 下調至 0.70。resilience 0.70 自 V0.12.1 保留。請區分製作人提及的蛻變前知波單、改革過程、團隊文化與本人魅力。

### 艾爾文 ID 13

[CP13](../optimization-erwin-user-review-13.json) /character/userEvidence/resilience 原文如下。

> History team removed flags after flags exposed position behind wall; adapts tactically; camouflage was detected in movie.

該段描述車組調整與戰術適應。/character/attribution 限制個人歸屬。resilience 從 0.70 經 CP13 0.25、CP15 同值重述，到 [CP17](../optimization-salience-handoff-17.json) 0.15。[CP12](../optimization-trait-granularity-12.json) /erwin/userEvidence/2 則談自我設定角色風格，individual 由 0.85 到 1.00。請核對戰術適應與「逆境保持風格」的適用邊界，優先查既有戰術學習、運用及適應證據。

## CP49G 逐 ID 複核

|鍵|原 ID|inherited_baseline|historical_record|
|---|---:|---:|---:|
|resilience|13|4|9|
|persist|7|4|3|
|individual|13|6|7|
|合計|33|14|19|

19 人共 33 筆，全部 same_key。CP49A 修訂鏈共 27 個事件，其中 20 次改值，7 次同值。矩陣鍵本身不能證明個人歸屬。此表採逐列重算結果，取代早期簡報的分類誤差。批次引用權限未授權逐題採值。

## 風險與給理乃的回饋

|類別|目前證據|待判讀|
|---|---|---|
|R1 定義變更|僅見 a 維度名稱擴張|未證實鍵定義改寫|
|R2 換鍵未重評|Q25 重組、Q31:5 換副標籤|無法確認是否另有未保存重評|
|R3 不同鍵近似題意|V0.12.1 Q17:3 與 Q25:6|優先界定三鍵|
|R4 同鍵多題意|V0.11 六筆 persist、RC04 四筆 individual|檢查共通魅力與複合偏好|
|R5 歸屬|典子、艾爾文、西絹代均涉及團體來源|核對 L3、證據群組及故事時期|
|R6 理由缺漏|典子首次賦值、部分 CP28/36/41 修訂|缺少逐值理由時保留 UNKNOWN|

**建議理乃先回覆三個問題。** 玩家實際選擇哪種魅力？該鍵的專案定義能否表達它？支持角色取得該值的證據是否符合當下題意、個人或團隊歸屬及故事時期？請另列需要製作人裁定的最小問題，尤其是四個個案與 Golden 3:4。未發現須重開 CP49 的遷移錯誤。

可按實際疑義定向擴展。優先研究 effort／focus／enthusiasm 及 own／path／tradition／change／growth，其次為忠誠與義氣、技能與高光、幽默與意外喜劇。沿用歷史解析方式，粗估 3–5 鍵 4–8 分鐘、5–10 鍵 8–18 分鐘、複雜群組 15–30 分鐘，不含企劃與原作查證。僅為調查建議，未派工。

## 原調查驗收與限制

A 版本清冊、B 鍵定義、C 題意差異、D 角色變動、E 原 ID 統計、F 典子首次位置、G 風險分離、H 唯讀、I 前後狀態均 PASS。9 項指交付完整性。最初賦值理由、部分題目是否重評及任何具體數值是否錯誤均未核實。

原調查 UTC 2026-12-23 16:59:47 至 17:04:43，工具耗時 4 分 56 秒。核心解析失敗 0，工程返工 0，AI 額度 UNKNOWN。原調查沒有 GitHub 寫入。本次另行授權的交接僅新增這份 Markdown，不合併、不採值、不改映射、不重開已結案階段、不結案 CP50-01、不啟動 CP50-02。

## 證據附錄

<details>
<summary>版本清冊</summary>

|檔案|Commit|Blob|性質|人/題/命中選項|切片|
|---|---|---|---|---|---|
|[index.html](https://github.com/turnayou-alive/gup-character-quiz/blob/3c41ce822e213f68162ebbddf6ac06324e059e34/index.html)|3c41ce822e213f68162ebbddf6ac06324e059e34|24560e2ed3d6978fb36dd85f29bc1e743115e7c5|Alpha|63/29/6|1|
|[gup_database_v011.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a0e6f557ac84e4c73020bbda2c5fdc7d581d7c44/gup_database_v011.json)|a0e6f557ac84e4c73020bbda2c5fdc7d581d7c44|50d77ab9dad6303e42bf587797cd021a67a28140|資料庫|63/29/6|1|
|[index.html](https://github.com/turnayou-alive/gup-character-quiz/blob/4ed4f4b8f78929b6eaac063b927edb3689633fbb/index.html)|4ed4f4b8f78929b6eaac063b927edb3689633fbb|7b80dd4fb1ddceb08973ab841e45e4cedb548fdf|Alpha|63/29/6|1|
|[focus-v012.html](https://github.com/turnayou-alive/gup-character-quiz/blob/5b89e061cad76e44198433ddef6fb7aafb101027/focus-v012.html)|5b89e061cad76e44198433ddef6fb7aafb101027|6a457da323d3721a63f4be03541c5c6127031ebb|焦點測試|63/32/8|2|
|[focus-v0121.html](https://github.com/turnayou-alive/gup-character-quiz/blob/d9d44721c2052d80b70e1cb83a9b1f783da30bc4/focus-v0121.html)|d9d44721c2052d80b70e1cb83a9b1f783da30bc4|4e1d04dc6162c5ada16503817124f6b452af21b8|焦點測試|63/32/8|3|
|[focus-v0122.html](https://github.com/turnayou-alive/gup-character-quiz/blob/a1ff8645aab3422b3fdb841608b4c059eff61533/focus-v0122.html)|a1ff8645aab3422b3fdb841608b4c059eff61533|335711ceeb2b62fbcfac82df876ef9f910b7eda9|焦點測試|63/32/8|4|
|[focus-v0123.html](https://github.com/turnayou-alive/gup-character-quiz/blob/1a623453aad8df73abedbaaa2ad6d552760a821e/focus-v0123.html)|1a623453aad8df73abedbaaa2ad6d552760a821e|5fada21d515e0af2074a8ab1d5c25469e994db1c|焦點測試|63/32/8|4|
|[focus-v0124.html](https://github.com/turnayou-alive/gup-character-quiz/blob/e0e34e096a7d23c851ec292eb9255d5fe1f32f3a/focus-v0124.html)|e0e34e096a7d23c851ec292eb9255d5fe1f32f3a|acd332e1877d374dbcc1e739e305a2dd5bff2ef0|焦點測試|63/32/8|4|
|[focus-v0125.html](https://github.com/turnayou-alive/gup-character-quiz/blob/d63b346167e68927dc151637bc0b4e4876fcedea/focus-v0125.html)|d63b346167e68927dc151637bc0b4e4876fcedea|b7607943e004f696dff3b74bc8ef900f34fcab92|焦點測試|63/32/8|4|
|[focus-v0126.html](https://github.com/turnayou-alive/gup-character-quiz/blob/d25f46802ee7f6a15da07c087b6a06b1bd2144d6/focus-v0126.html)|d25f46802ee7f6a15da07c087b6a06b1bd2144d6|fb68778c0ab7afb632c5df4e68a7f91b626ec90e|焦點測試|65/32/8|4|
|[focus-v0127.html](https://github.com/turnayou-alive/gup-character-quiz/blob/3402786c526346ac003b60b5de5989f443944bec/focus-v0127.html)|3402786c526346ac003b60b5de5989f443944bec|cfeaf28ca0a39b873f82b7e8f7ac1f7dd3281e04|焦點測試|65/32/8|4|
|[focus-v0128.html](https://github.com/turnayou-alive/gup-character-quiz/blob/3eb4d6f9ade7f54c1f62859b64860b2037e6e3fe/focus-v0128.html)|3eb4d6f9ade7f54c1f62859b64860b2037e6e3fe|14ea91279bfb8e8426aeb331e40bbd3119425220|焦點測試|65/32/8|4|
|[embed-test-v0129.html](https://github.com/turnayou-alive/gup-character-quiz/blob/56709dde07fcb479c7cb265aac2e6c40830e54cd/embed-test-v0129.html)|56709dde07fcb479c7cb265aac2e6c40830e54cd|194850984138c31bf8f06683a996ce444287494b|診斷頁，無題庫 DB|不適用|—|
|[focus-v0130.html](https://github.com/turnayou-alive/gup-character-quiz/blob/12743f0ce794b31dc98cdb19178fe63cc63e8ee6/focus-v0130.html)|12743f0ce794b31dc98cdb19178fe63cc63e8ee6|b1535480857c424a3f0f3c2a93f42ab729b31cc7|焦點測試|65/32/8|4|
|[asset-test-v0130.html](https://github.com/turnayou-alive/gup-character-quiz/blob/a8450f5e3d5e75a07e16c1a17f7f856a8850daad/asset-test-v0130.html)|a8450f5e3d5e75a07e16c1a17f7f856a8850daad|cf5a2957418272d0f30b219cf13a0bcc756d3409|診斷頁，無題庫 DB|不適用|—|
|[focus-v0131.html](https://github.com/turnayou-alive/gup-character-quiz/blob/1ac096c308fe6eae8f3fb23ace7cf385477155f7/focus-v0131.html)|1ac096c308fe6eae8f3fb23ace7cf385477155f7|08b7685cda4e69b10304777b6b58a0a628d70d47|焦點測試|65/32/8|4|
|[focus-v0132.html](https://github.com/turnayou-alive/gup-character-quiz/blob/f73243e2074af8225e673007b3b233139e8379a2/focus-v0132.html)|f73243e2074af8225e673007b3b233139e8379a2|06e0a629ce0e7a3ec8e77ffe07aaae083af2cb93|焦點測試|65/32/8|5|
|[focus-v0133.html](https://github.com/turnayou-alive/gup-character-quiz/blob/ae57ae5b40273f68c23c62784a5471e64986292a/focus-v0133.html)|ae57ae5b40273f68c23c62784a5471e64986292a|672fd77ae7a018d096377315862e199823440ebe|焦點測試|65/32/8|5|
|[focus-v0134.html](https://github.com/turnayou-alive/gup-character-quiz/blob/f3d0fb99bef15ae240a4a339374b3ac23c1c6442/focus-v0134.html)|f3d0fb99bef15ae240a4a339374b3ac23c1c6442|d7470a65193a3af2b1b82f2ae2ba42435d7f15ac|焦點測試|65/32/8|5|
|[focus-v0135.html](https://github.com/turnayou-alive/gup-character-quiz/blob/4484994f3f66425145b1007c1f03410017068a10/focus-v0135.html)|4484994f3f66425145b1007c1f03410017068a10|4e90c5c371f12ac01ab0e0dedd42ef6315ce6f29|焦點測試|65/32/8|5|
|[focus-v0136.html](https://github.com/turnayou-alive/gup-character-quiz/blob/8ecba7f7d34641ef171d0c6e37f9d2b25c76bd7b/focus-v0136.html)|8ecba7f7d34641ef171d0c6e37f9d2b25c76bd7b|6fd088de6ed2aa770ede9095526cfc1d555b8248|焦點測試|65/32/8|6|
|[focus-v0137.html](https://github.com/turnayou-alive/gup-character-quiz/blob/3956360b9507f8357073a0d88243f7095a6d85d2/focus-v0137.html)|3956360b9507f8357073a0d88243f7095a6d85d2|00f59cae54dbb3347699f8657f5fa20fd21ca036|焦點測試|65/32/8|6|
|[focus-v0138.html](https://github.com/turnayou-alive/gup-character-quiz/blob/4fff6acd7476aaca6a895e98813a51010b7b4341/focus-v0138.html)|4fff6acd7476aaca6a895e98813a51010b7b4341|8153367f56713a84f718249c7e4bede498662c22|焦點測試|65/32/8|6|
|[focus-v0139.html](https://github.com/turnayou-alive/gup-character-quiz/blob/c889a3135f9b94eeb9921634afb2fc58fbfd7904/focus-v0139.html)|c889a3135f9b94eeb9921634afb2fc58fbfd7904|1db2d1ba0d59f459110715c3df2ba2e8c46b2032|焦點測試|65/32/8|6|
|[focus-v01310.html](https://github.com/turnayou-alive/gup-character-quiz/blob/cc965c49e70cf62868c52c8c5a7bada78f75a3a5/focus-v01310.html)|cc965c49e70cf62868c52c8c5a7bada78f75a3a5|5c823ed55a1cdcc1f5dda575205f91d87e2847fa|焦點測試|65/32/8|6|
|[focus-v01311.html](https://github.com/turnayou-alive/gup-character-quiz/blob/91c30b1e4b7de940f48400062ca6f0fd63ee2d96/focus-v01311.html)|91c30b1e4b7de940f48400062ca6f0fd63ee2d96|34be7312a780ac919f965861e85cd51c53338bf4|焦點測試|65/32/8|6|
|[focus-v01312.html](https://github.com/turnayou-alive/gup-character-quiz/blob/68fb3654a7eaadc396cbfdb7acf87ef082e6f197/focus-v01312.html)|68fb3654a7eaadc396cbfdb7acf87ef082e6f197|ccac3af99d3b68c48b83e27ae23f2e5dced6ad2f|焦點測試|65/32/8|6|
|[feature-v0140-03-result-prototype-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/0d69720e87e1f259d1b02729fa8e2d3febca22d1/feature-v0140-03-result-prototype-01.html)|0d69720e87e1f259d1b02729fa8e2d3febca22d1|c450e03f71d923fcf0d448c2a62993e42cfb4c91|原型或試驗|65/32/8|6|
|[feature-v0140-03-result-prototype-02.html](https://github.com/turnayou-alive/gup-character-quiz/blob/28aad03ece25507545901f63c201bc299040b747/feature-v0140-03-result-prototype-02.html)|28aad03ece25507545901f63c201bc299040b747|f741f84c439ee032db2682f0778462c5e409d1af|原型或試驗|65/32/8|6|
|[feature-v0140-04-voice-draft-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/96aa111fcff2b40075051be31cbddd5dd7956f63/feature-v0140-04-voice-draft-01.html)|96aa111fcff2b40075051be31cbddd5dd7956f63|644509638e04d9f05f607a48540703a4a1f2c026|原型或試驗|65/32/8|7|
|[feature-v0140-04-relationship-draft-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/e9f4d018cf68e2d3f90ae1cff0bcf4a058911c87/feature-v0140-04-relationship-draft-01.html)|e9f4d018cf68e2d3f90ae1cff0bcf4a058911c87|24afaeb4731e7a0f0c88b297dbf6dbaa99d69551|原型或試驗|65/32/8|7|
|[feature-v0140-04-relationship-ab-draft-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/07bd1512a974287cbb4d5b2b09c39719ec1e5d58/feature-v0140-04-relationship-ab-draft-01.html)|07bd1512a974287cbb4d5b2b09c39719ec1e5d58|475e38ce5d43ce03ac87cfcf005cde1d3b07407c|原型或試驗|65/32/8|7|
|[focus-v0140-recovery-12.html](https://github.com/turnayou-alive/gup-character-quiz/blob/dd763e3581df84ac7824896f5e1b4038565f6630/focus-v0140-recovery-12.html)|dd763e3581df84ac7824896f5e1b4038565f6630|86a11371c53988ee7e238fe780759d1064705cd0|恢復快照|65/32/6|8|
|[focus-v0140-recovery-15.html](https://github.com/turnayou-alive/gup-character-quiz/blob/204603b7633e9b6c1aa182bad3bc7f95805b1d8b/focus-v0140-recovery-15.html)|204603b7633e9b6c1aa182bad3bc7f95805b1d8b|3315fafde68887b52c8edcd5eadabdf698050206|恢復快照|65/32/6|8|
|[focus-v0140-recovery-16.html](https://github.com/turnayou-alive/gup-character-quiz/blob/d22b6aa63cdf802c2132ae220ee86ff32e47093f/focus-v0140-recovery-16.html)|d22b6aa63cdf802c2132ae220ee86ff32e47093f|1ccc8672e153988e70fe029af45ae48341f57dc5|恢復快照|65/32/6|8|
|[feature-v0140-04-voice-recovery-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/8d719cc08c1f48a918f2ec581f389dbe965f3fea/feature-v0140-04-voice-recovery-01.html)|8d719cc08c1f48a918f2ec581f389dbe965f3fea|ff0983340d84983ed188bdbd9aaebd98bfab6fb0|恢復快照|65/32/6|9|
|[feature-v0140-04-broad-pace-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/bd47b2650ad1bd9433d3c9d80a500aa72b03d46a/feature-v0140-04-broad-pace-01.html)|bd47b2650ad1bd9433d3c9d80a500aa72b03d46a|7e03479abec288d8844349eeb5cea79e0ddced5d|原型或試驗|65/32/6|9|
|[feature-v0140-04-integrated-preview-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/d0841d8d54980a1822163af17efeb050b08154ac/feature-v0140-04-integrated-preview-01.html)|d0841d8d54980a1822163af17efeb050b08154ac|0975212d2350adf7711f34d5c39464e1488c7d25|原型或試驗|65/32/7|10|
|[feature-v0140-04-narrative-candidate-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/03bf71107733c5404774a9341db00354740ea059/feature-v0140-04-narrative-candidate-01.html)|03bf71107733c5404774a9341db00354740ea059|5ed416b91ff255929052a2f9fdfabde0712773eb|原型或試驗|65/32/7|10|
|[gup-v0140-rc01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/d53a781fd8cfdf8430d2132456214386b2c839ec/gup-v0140-rc01.html)|d53a781fd8cfdf8430d2132456214386b2c839ec|5ec6bbad5ee7f1372bfe1af1124f6a1189536f85|候選版|65/32/7|10|
|[feature-v0140-05-unique-bank-pilot-01.html](https://github.com/turnayou-alive/gup-character-quiz/blob/b35b279c78e143ea9d040628587f0dba4947bc5d/feature-v0140-05-unique-bank-pilot-01.html)|b35b279c78e143ea9d040628587f0dba4947bc5d|852d7f24a347a39799901cf3bbde9f6b20fc05fd|原型或試驗|65/32/6|11|
|[gup-v0140-rc02.html](https://github.com/turnayou-alive/gup-character-quiz/blob/aabfc2149c4d7c7cdb43794f3380cf65dd167922/gup-v0140-rc02.html)|aabfc2149c4d7c7cdb43794f3380cf65dd167922|d0c45496fa646b414902028ad5c83f0ae5718f1c|候選版|65/32/7|10|
|[gup-v0140-rc03.html](https://github.com/turnayou-alive/gup-character-quiz/blob/1174f1ec87e2e2af8619532baa3e2f611ff57a5a/gup-v0140-rc03.html)|1174f1ec87e2e2af8619532baa3e2f611ff57a5a|63375f85557fc713bbfec522a593d39534aa2f40|候選版|65/32/8|12|
|[gup-v0140-rc04.html](https://github.com/turnayou-alive/gup-character-quiz/blob/b39b40fc4a105901eaab7401c26e1d436556326c/gup-v0140-rc04.html)|b39b40fc4a105901eaab7401c26e1d436556326c|bb49837789620368abc8b684e3abbc1b06990bcd|候選版|65/32/8|12|

</details>

<details>
<summary>補充原件</summary>

列出本次根目錄 JSON 掃描及使用的工程索引。未命中三鍵的檔案僅作來源清冊。未把 scope=individual 當特徵。

|來源|該 Blob 在此路徑的提交|Blob|
|---|---|---|
|[ISSUE_LEDGER.json](https://github.com/turnayou-alive/gup-character-quiz/blob/3af4a8da51ae3848e5688ffbfd1f10e44470114a/ISSUE_LEDGER.json)|3af4a8da51ae3848e5688ffbfd1f10e44470114a|e799eaa989f4f5c159e1c0037dd0d5e128e434e8|
|[appearance-audit-v01311.json](https://github.com/turnayou-alive/gup-character-quiz/blob/87b192aab6e52a229f9078ac9d36ee7c4c64e88b/appearance-audit-v01311.json)|87b192aab6e52a229f9078ac9d36ee7c4c64e88b|e7f16748ac7a1bcf70bda537ced6f8afd3dd63c7|
|[appearance-calibration-pilot-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/9138fad75a9b46b9ae1e4bc6afbf5ebd7f75caa4/appearance-calibration-pilot-v01312.json)|9138fad75a9b46b9ae1e4bc6afbf5ebd7f75caa4|6ec3def96d744674bff88330f10389857d0ece8d|
|[appearance-dynamic-audit-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/477d0d86a84771c436e72a0c62424e0a5cd80222/appearance-dynamic-audit-v01312.json)|477d0d86a84771c436e72a0c62424e0a5cd80222|8754b7a1e1e2323b81a7573140258250bf425616|
|[appearance-tag-effectiveness-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/13300a52de8aa80eb175c7e8be00ff1a04d2a37d/appearance-tag-effectiveness-v01312.json)|13300a52de8aa80eb175c7e8be00ff1a04d2a37d|e0b6bb207a1909848899ebde8d3b938531698a97|
|[broad-exploration-abc-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c5bdcbcb3acb6df136ee7a531f1aaa2345629536/broad-exploration-abc-v01312.json)|c5bdcbcb3acb6df136ee7a531f1aaa2345629536|133c930d55e446420e47affb9debef271eb7bdf5|
|[broad-exploration-pilot-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/3c441831872fccc3fcd2d6756e2522fb3b6b6784/broad-exploration-pilot-v01312.json)|3c441831872fccc3fcd2d6756e2522fb3b6b6784|695c1cef149730b47fb9ce83d4f02562e718e2f3|
|[checkpoint-v0140-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/cc8194ec32bfa58e5c5284df8093903a21c6279c/checkpoint-v0140-01.json)|cc8194ec32bfa58e5c5284df8093903a21c6279c|4d20c1c28ff17b28fd0d5fef647c51492481b42a|
|[checkpoint-v0140-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/86f8dda2cb871ac8f117d319b76581588aafad54/checkpoint-v0140-02.json)|86f8dda2cb871ac8f117d319b76581588aafad54|227010583938b07bf9abe7df7723ebab07e95ff3|
|[checkpoint-v0140-03-export-recovery-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/71478ddec960e57770f98f3cb3636bef04d4e8e1/checkpoint-v0140-03-export-recovery-01.json)|71478ddec960e57770f98f3cb3636bef04d4e8e1|b4e460efc481f4e1d869608bea5d771dd0ba644a|
|[checkpoint-v0140-03-export-recovery-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/13c718e528180bcbbe9c9ccc6f18bb337bcbf040/checkpoint-v0140-03-export-recovery-02.json)|13c718e528180bcbbe9c9ccc6f18bb337bcbf040|42e396e1302b7696c170ab8fd67036a602ea81be|
|[checkpoint-v0140-03-export-recovery-03.json](https://github.com/turnayou-alive/gup-character-quiz/blob/006461f6cb59032a1f12640c8771396a770c47fa/checkpoint-v0140-03-export-recovery-03.json)|006461f6cb59032a1f12640c8771396a770c47fa|881e306d0bab2451dc17c6f1e8012145a8c8a9aa|
|[checkpoint-v0140-03-export-recovery-04.json](https://github.com/turnayou-alive/gup-character-quiz/blob/e4821ac421faf3022d480aaa3977dd8eda0c6efd/checkpoint-v0140-03-export-recovery-04.json)|e4821ac421faf3022d480aaa3977dd8eda0c6efd|fd6edff5eda4f8ee9ba3937080fd46769bb0c48c|
|[checkpoint-v0140-03-export-recovery-05.json](https://github.com/turnayou-alive/gup-character-quiz/blob/8e4aa16412af2ce496eda6a1dd778b965db64a44/checkpoint-v0140-03-export-recovery-05.json)|8e4aa16412af2ce496eda6a1dd778b965db64a44|2b2d8625223b410f25ff50233a12352225d66e61|
|[checkpoint-v0140-03-export-recovery-06.json](https://github.com/turnayou-alive/gup-character-quiz/blob/9bf359dca80ae64e071090d3ff3d06a1d266849e/checkpoint-v0140-03-export-recovery-06.json)|9bf359dca80ae64e071090d3ff3d06a1d266849e|6a378de92c4de3ba2a7c70ba0b4ad791ba1b0e87|
|[checkpoint-v0140-03-export-recovery-07.json](https://github.com/turnayou-alive/gup-character-quiz/blob/dbdfa65ac118635165e508e6d715da79b1651022/checkpoint-v0140-03-export-recovery-07.json)|dbdfa65ac118635165e508e6d715da79b1651022|13e17f9c7e439a1654d1921a433cf7a4fe830ddb|
|[checkpoint-v0140-03-export-recovery-08.json](https://github.com/turnayou-alive/gup-character-quiz/blob/7f80080caf30c30ce5c635dd79039a26fb580311/checkpoint-v0140-03-export-recovery-08.json)|7f80080caf30c30ce5c635dd79039a26fb580311|14e9626583c549ec9143ca92ff41d353d291152a|
|[checkpoint-v0140-03-export-recovery-09.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a0e0f7d232848f4c6805bc897901674bc01a1bbc/checkpoint-v0140-03-export-recovery-09.json)|a0e0f7d232848f4c6805bc897901674bc01a1bbc|e42d6eaeeb344baac042a3a97c4ee03233025fba|
|[checkpoint-v0140-03-export-recovery-10.json](https://github.com/turnayou-alive/gup-character-quiz/blob/cf994ff57dc653427ec7a6481da8a683300a93ab/checkpoint-v0140-03-export-recovery-10.json)|cf994ff57dc653427ec7a6481da8a683300a93ab|e7e8026e19505a6ac0ff809ae9733066802992b2|
|[checkpoint-v0140-03-export-recovery-11.json](https://github.com/turnayou-alive/gup-character-quiz/blob/1dcc7511c090e9fc1cf840bfad3f929264960594/checkpoint-v0140-03-export-recovery-11.json)|1dcc7511c090e9fc1cf840bfad3f929264960594|9ea52d4fa3bce711f762de63b084f59b6915a8f1|
|[checkpoint-v0140-03-export-recovery-12-test.json](https://github.com/turnayou-alive/gup-character-quiz/blob/3c4c217861a27de43291fb4d261eb42a4978483a/checkpoint-v0140-03-export-recovery-12-test.json)|3c4c217861a27de43291fb4d261eb42a4978483a|1d65fc81e6c5efbf42575df14eadab285f70ef83|
|[checkpoint-v0140-03-export-recovery-13-test.json](https://github.com/turnayou-alive/gup-character-quiz/blob/f173183041bb4460e19acfd7b30d3349377c5e8a/checkpoint-v0140-03-export-recovery-13-test.json)|f173183041bb4460e19acfd7b30d3349377c5e8a|24796bcc66d77f1150b5506dcd3f2d4c4e2a39cc|
|[checkpoint-v0140-03-export-recovery-14-test.json](https://github.com/turnayou-alive/gup-character-quiz/blob/8c19241103ae02cf07307ad4444e31bec6aa2d2e/checkpoint-v0140-03-export-recovery-14-test.json)|8c19241103ae02cf07307ad4444e31bec6aa2d2e|99161ddd65c22d35c92eebe18aeb81aec6927c3e|
|[checkpoint-v0140-03-export-recovery-15-test.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c941e1f097200c571ea2d12e0bc25789a9571e9e/checkpoint-v0140-03-export-recovery-15-test.json)|c941e1f097200c571ea2d12e0bc25789a9571e9e|bb0a17a1377df724c7786489fb9f9a1f873762f0|
|[checkpoint-v0140-03-export-recovery-16-test.json](https://github.com/turnayou-alive/gup-character-quiz/blob/f86e4b643c5eba688df07f97511b1d4e87798587/checkpoint-v0140-03-export-recovery-16-test.json)|f86e4b643c5eba688df07f97511b1d4e87798587|1db0e5291b94d63f721ad5d61b6e98433db11966|
|[checkpoint-v0140-03-export-recovery-17-reasons.json](https://github.com/turnayou-alive/gup-character-quiz/blob/4b442d80a0769c233cf3c41619ec9eebafc38fb3/checkpoint-v0140-03-export-recovery-17-reasons.json)|4b442d80a0769c233cf3c41619ec9eebafc38fb3|ff1f0afc5a2c1a0d1f1f0f099438944aaca186bc|
|[checkpoint-v0140-03-export-recovery-17-test.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a4387507fd6f3397904a264063b8739593be809d/checkpoint-v0140-03-export-recovery-17-test.json)|a4387507fd6f3397904a264063b8739593be809d|846ec6f9376702e80684b2848228454703670eaa|
|[checkpoint-v0140-03-recovery-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/2df7cc0f7ed5176632e97b1442edb8feb4ac684c/checkpoint-v0140-03-recovery-01.json)|2df7cc0f7ed5176632e97b1442edb8feb4ac684c|93f7eedf67ddbcf902b8c6d5a44e0003b81e142e|
|[checkpoint-v0140-03-recovery-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/dc88eac3e812db2182ea66d6a6d2d6167104aaea/checkpoint-v0140-03-recovery-02.json)|dc88eac3e812db2182ea66d6a6d2d6167104aaea|9f5db57c81bc926b74bfb3315c7b2be30774f336|
|[checkpoint-v0140-03-recovery-03.json](https://github.com/turnayou-alive/gup-character-quiz/blob/36901d812fb152a0488826591be1f9d0dddf1108/checkpoint-v0140-03-recovery-03.json)|36901d812fb152a0488826591be1f9d0dddf1108|0a0d9948ef361843d22de301909ce09ac5d0329c|
|[checkpoint-v0140-03-recovery-04.json](https://github.com/turnayou-alive/gup-character-quiz/blob/1be6324b8d2fd35b2d0382ba09ec5fbc75fc0685/checkpoint-v0140-03-recovery-04.json)|1be6324b8d2fd35b2d0382ba09ec5fbc75fc0685|1dce159fc669a28fbff9621510c66007747c33ad|
|[checkpoint-v0140-feature04-eod-20261201.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c61a5edad8118a909ccaff8e4e00a9716add17aa/checkpoint-v0140-feature04-eod-20261201.json)|c61a5edad8118a909ccaff8e4e00a9716add17aa|2b3956d3b6102425862fd808359b69679971d02b|
|[cp48/baseline.json](https://github.com/turnayou-alive/gup-character-quiz/blob/be4198bfd89db535e488989fad45fc041ac444c4/cp48/baseline.json)|be4198bfd89db535e488989fad45fc041ac444c4|5f965db3bc895d41cec27df23e5a5cea2bf7a0ee|
|[cp48/candidate.json](https://github.com/turnayou-alive/gup-character-quiz/blob/51e3f0b1707278b8c7e9bda18b4e041191bed46c/cp48/candidate.json)|51e3f0b1707278b8c7e9bda18b4e041191bed46c|3f5eb38004c14f0a51432de37a503cbc00f79bfb|
|[cp49/CP49A-CLOSE-index.json](https://github.com/turnayou-alive/gup-character-quiz/blob/1b7a0514022c4db5900f7e33cc4e97542c00e9a0/cp49/CP49A-CLOSE-index.json)|1b7a0514022c4db5900f7e33cc4e97542c00e9a0|b8569dba5b4081d29fa4c89b0b74979991742602|
|[cp49/CP49G-index.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a7b94e47f1a219a9d141918b5f96a90521956c5e/cp49/CP49G-index.json)|a7b94e47f1a219a9d141918b5f96a90521956c5e|f2854d0db4ae7de09798e0f3b5a997f1e0e811dc|
|[cp50/CP50-01-index.json](https://github.com/turnayou-alive/gup-character-quiz/blob/790afc2d02a88a7b3b0f77c22ea93f7420cc970b/cp50/CP50-01-index.json)|790afc2d02a88a7b3b0f77c22ea93f7420cc970b|8a47de704f0fe0da985126fddf46534bac69ba31|
|[data-audit-v0134.json](https://github.com/turnayou-alive/gup-character-quiz/blob/02f1e58d8b29094295f73d29a3fe7a7b9e078632/data-audit-v0134.json)|02f1e58d8b29094295f73d29a3fe7a7b9e078632|4fff3ae85efca298dd63b7d9daec31f46239d54f|
|[feature-v0140-01-explanation-spec.json](https://github.com/turnayou-alive/gup-character-quiz/blob/da59b539e6b8868330767afa75709e9fc93530fe/feature-v0140-01-explanation-spec.json)|da59b539e6b8868330767afa75709e9fc93530fe|d98f3823b8261c429c7ecf8041a7228064424f5c|
|[feature-v0140-02-discovery-spec-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/57fda5ae9052d38f40864d6864bc79a379cc6b03/feature-v0140-02-discovery-spec-01.json)|57fda5ae9052d38f40864d6864bc79a379cc6b03|f8ac5e6b0ef8ff9eda3e677d7815aeb9c3a4b367|
|[feature-v0140-02-discovery-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/bf21c9de5a2bd025917ae9d86d8d131ed5effdfd/feature-v0140-02-discovery-test-01.json)|bf21c9de5a2bd025917ae9d86d8d131ed5effdfd|33647f654df5a122474427c7dbaeac5bbcf340bb|
|[feature-v0140-02-product-direction-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/cbf1b462f31f2b6885874643321dc3c2d5d7c87d/feature-v0140-02-product-direction-01.json)|cbf1b462f31f2b6885874643321dc3c2d5d7c87d|1ab35c7a3cf6dbbaf36c5f1185efe4794be749d2|
|[feature-v0140-03-browser-handoff-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a66985804566d43fdec98fcebe090712a35c662b/feature-v0140-03-browser-handoff-01.json)|a66985804566d43fdec98fcebe090712a35c662b|da269ebab4c3d158e14c3d0ac9945f064dd009b0|
|[feature-v0140-03-flow-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/f977316451948ba24047e7a2ad6f305354a58cc8/feature-v0140-03-flow-test-01.json)|f977316451948ba24047e7a2ad6f305354a58cc8|9d98edf69dc2bb5355efffc5a741e1107101b6c5|
|[feature-v0140-03-qa-direction-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/8405945b5a87cfce51189bc05103988268052937/feature-v0140-03-qa-direction-01.json)|8405945b5a87cfce51189bc05103988268052937|abad7ec2ebc06371131efc0724562431be52d247|
|[feature-v0140-03-qa-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/886db43ed6e88607b6e970b182833f700f996fcd/feature-v0140-03-qa-test-01.json)|886db43ed6e88607b6e970b182833f700f996fcd|5e04a655aafc1034ca188e7b6e743782f0a619aa|
|[feature-v0140-03-runtime-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/1b53e436e81f78c7766da6cf611c2239b0703b41/feature-v0140-03-runtime-test-01.json)|1b53e436e81f78c7766da6cf611c2239b0703b41|584cc62aad624a58d7731f098f6dff345efb59e7|
|[feature-v0140-04-broad-pace-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c4cffe4adcbe2152a980f6c5506f9c03e7ed5057/feature-v0140-04-broad-pace-test-01.json)|c4cffe4adcbe2152a980f6c5506f9c03e7ed5057|dfd73800b04a43131214a60d6aedb52ef21ed79a|
|[feature-v0140-04-candidate-focus-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a299fa28c796a8f8424c7c6f44361e383e70b146/feature-v0140-04-candidate-focus-pilot-01.json)|a299fa28c796a8f8424c7c6f44361e383e70b146|00d3e7f97758a79c786e49dba3aa3b032fa0b759|
|[feature-v0140-04-character-first-selection-direction-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/977c641913d6893bb4eef61d2061e307fa5c8579/feature-v0140-04-character-first-selection-direction-01.json)|977c641913d6893bb4eef61d2061e307fa5c8579|c4fe0060b607d7593b9088ba5527077d27692bc3|
|[feature-v0140-04-core-calibration-humor-recognition-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/793c976048863c47fbd2756c5cae461a597f1abe/feature-v0140-04-core-calibration-humor-recognition-01.json)|793c976048863c47fbd2756c5cae461a597f1abe|dbb4250b5548e7a47ba4e408445ff7cc21d2ff64|
|[feature-v0140-04-core-change-combination-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/cadc54487a3ecb6ba0402a9597a192be5e51c726/feature-v0140-04-core-change-combination-01.json)|cadc54487a3ecb6ba0402a9597a192be5e51c726|a5873b8375bf57c4b0b3b6d24c53cc25eca9ff5d|
|[feature-v0140-04-core-change-combination-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a709df1eaa3a4297edeefa7ee63d42d5ea51783e/feature-v0140-04-core-change-combination-test-01.json)|a709df1eaa3a4297edeefa7ee63d42d5ea51783e|97f734ced8f9dc3738c2a593a4cb8151b5f54fc2|
|[feature-v0140-04-core-fine-grained-direction-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/65106afc83bceb02fdab0aa7aa9af6b979ed8516/feature-v0140-04-core-fine-grained-direction-01.json)|65106afc83bceb02fdab0aa7aa9af6b979ed8516|e784f3515eb11e9de2371a57df85defbfa7af838|
|[feature-v0140-04-core-fine-grained-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a03120ecb527587069ea2d5d2e4978f1eb9ec62a/feature-v0140-04-core-fine-grained-pilot-01.json)|a03120ecb527587069ea2d5d2e4978f1eb9ec62a|5e7ae0f73b839040b4251fb815c7f9a4fb2f7380|
|[feature-v0140-04-core-priority-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/56bc3f919e49243d200721a10aff80ee8d85b4c4/feature-v0140-04-core-priority-01.json)|56bc3f919e49243d200721a10aff80ee8d85b4c4|4ea4cd188d07ae85c39c4de1b49cce525e530f0c|
|[feature-v0140-04-core-set-audit-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/88e093c58abba4278bc762a4525b2c793bf4f5f9/feature-v0140-04-core-set-audit-01.json)|88e093c58abba4278bc762a4525b2c793bf4f5f9|947b6333eee4126e3f59d8e64177e2cadbe3e861|
|[feature-v0140-04-discovery-regression-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/b738c1e0b923ddacfac3b4e10b72763ca8ec4c41/feature-v0140-04-discovery-regression-01.json)|b738c1e0b923ddacfac3b4e10b72763ca8ec4c41|5467eb1407f8b7712ca211c8b1d6a8dbc0b76643|
|[feature-v0140-04-facet-link-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a9c0f7d7c91ed6c9fa521582d6ae023a70e7b9dc/feature-v0140-04-facet-link-pilot-01.json)|a9c0f7d7c91ed6c9fa521582d6ae023a70e7b9dc|dd2f228562a7eaa1d3d30a380bbe5a797cf141e1|
|[feature-v0140-04-factorial-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/59081468484d631ca0f37a5161840e8dfde010e6/feature-v0140-04-factorial-pilot-01.json)|59081468484d631ca0f37a5161840e8dfde010e6|59e4abc4b097ffe6d585b615894c628ac8e87e9e|
|[feature-v0140-04-humor-union-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/cc1b638b0ac5bd76e03d6286f364b208c8724093/feature-v0140-04-humor-union-pilot-01.json)|cc1b638b0ac5bd76e03d6286f364b208c8724093|df5601062b31643f4f00ec59572b583b87f985a3|
|[feature-v0140-04-humor-union-pilot-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/39640a035d45b69809880d9e8125bc9780d977ff/feature-v0140-04-humor-union-pilot-02.json)|39640a035d45b69809880d9e8125bc9780d977ff|c1d199454ce3e77d49e05aef7f347b7a3ba3cffe|
|[feature-v0140-04-integrated-preview-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/e34c42aca07485f0772ad00b24f94fcf6ac25f29/feature-v0140-04-integrated-preview-test-01.json)|e34c42aca07485f0772ad00b24f94fcf6ac25f29|bd0a9271a472bd028c3af655d0a9052afa5e162f|
|[feature-v0140-04-narrative-integration-plan-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/3289ae4668c57e91663a37e65137a6bd6dd02942/feature-v0140-04-narrative-integration-plan-01.json)|3289ae4668c57e91663a37e65137a6bd6dd02942|a846c408a1e0bee22837ed996f7d16758a0aa1a0|
|[feature-v0140-04-narrative-integration-plan-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/56e8fc388c90d2298d92f30839417033ce94c6a9/feature-v0140-04-narrative-integration-plan-02.json)|56e8fc388c90d2298d92f30839417033ce94c6a9|94aaf08e90eb5906f785fe72ed829689b445222d|
|[feature-v0140-04-narrative-regression-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/db553a8f39aa2f828305aa8742fa29f756f912ee/feature-v0140-04-narrative-regression-01.json)|db553a8f39aa2f828305aa8742fa29f756f912ee|84ebb8bd5a41ea7104d97d0d13bfaf142ab6089a|
|[feature-v0140-04-pattern-pace-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/7aa264800f164d47803351355d556a35a4462def/feature-v0140-04-pattern-pace-pilot-01.json)|7aa264800f164d47803351355d556a35a4462def|90831c88c5ab989b602953d59c2c7685e6c0ec0d|
|[feature-v0140-04-playtest-review-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c3ef8e30e349cb9e36d8edeca123c7d0c4a0bb17/feature-v0140-04-playtest-review-01.json)|c3ef8e30e349cb9e36d8edeca123c7d0c4a0bb17|8b99eaa989aacbcd026f34b91e1d3dce153fe7a0|
|[feature-v0140-04-q0-wording-confirmation-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/951161b3555a36737dbd31abee492c034802dce0/feature-v0140-04-q0-wording-confirmation-01.json)|951161b3555a36737dbd31abee492c034802dce0|b491f150400223aa963c73580e0e7fe2abe9443a|
|[feature-v0140-04-question-audit-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c2eb1ec3c778d2a7416084e7ee02e9eced598389/feature-v0140-04-question-audit-01.json)|c2eb1ec3c778d2a7416084e7ee02e9eced598389|60b517ea7baaf9d105a9eca89a5db0fcd851058f|
|[feature-v0140-04-question-load-feedback-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/3b3692189ed1531e2520230c5212cca33426386a/feature-v0140-04-question-load-feedback-01.json)|3b3692189ed1531e2520230c5212cca33426386a|4dd8c1de4fb7592e83918c4bede0a32bb05aa23e|
|[feature-v0140-04-question-rebalance-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a10e5706c5fd6f1b97217ab56bf92298a1c688ac/feature-v0140-04-question-rebalance-pilot-01.json)|a10e5706c5fd6f1b97217ab56bf92298a1c688ac|84ba33680d7f732dab1868e22f64e4716d303e0b|
|[feature-v0140-04-recovery-flow-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/763991e47e63097b35d7c42c9bfc9ecc645de218/feature-v0140-04-recovery-flow-test-01.json)|763991e47e63097b35d7c42c9bfc9ecc645de218|27dd085d8909e1c124e3d79df7c27e5cc28c2585|
|[feature-v0140-04-relationship-ab-spec-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c535fda7f0a9b8451cfbefe2234bf5c6da26fea4/feature-v0140-04-relationship-ab-spec-01.json)|c535fda7f0a9b8451cfbefe2234bf5c6da26fea4|757862bd5492b0ad91deaefcbe5b70631b29a707|
|[feature-v0140-04-relationship-ab-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/f53d15dbdb65a710bc0c77997f42c3f52b739027/feature-v0140-04-relationship-ab-test-01.json)|f53d15dbdb65a710bc0c77997f42c3f52b739027|5a480209ee71ef1fab69b7df22182f682a4a83c0|
|[feature-v0140-04-relationship-postresult-direction-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/4da8f2687df2b4f233b38411d504892c74f4cd93/feature-v0140-04-relationship-postresult-direction-01.json)|4da8f2687df2b4f233b38411d504892c74f4cd93|d57f17f5b4c2a4957cd1434f6b43c5ca341e6df0|
|[feature-v0140-04-relationship-postresult-spec-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/8730c5dfaa16e3e610dc270fb412f3d59ff69e27/feature-v0140-04-relationship-postresult-spec-02.json)|8730c5dfaa16e3e610dc270fb412f3d59ff69e27|191db163dc92a02e66dac012144e58f6cd42332b|
|[feature-v0140-04-relationship-research-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/39b145975921f7d4391cdf70d36db33afdedcff9/feature-v0140-04-relationship-research-02.json)|39b145975921f7d4391cdf70d36db33afdedcff9|67d64bee0525528fc13e018986669a0ecc56d3c4|
|[feature-v0140-04-relationship-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/4fea4ddb0a6fb430b0db1691653abe2d547f2dc2/feature-v0140-04-relationship-test-01.json)|4fea4ddb0a6fb430b0db1691653abe2d547f2dc2|34e0ca2d533684584624338271509d1804cd11fc|
|[feature-v0140-04-union-exposure-path-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/559272be5246c228e44cc6f5a514ca996e4b5eef/feature-v0140-04-union-exposure-path-test-01.json)|559272be5246c228e44cc6f5a514ca996e4b5eef|c6174146bc96c744896a2d5220872af9de4bb45e|
|[feature-v0140-04-union-exposure-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/5a48c6514b9c97c1c79b8130401dbe14d6999ed9/feature-v0140-04-union-exposure-pilot-01.json)|5a48c6514b9c97c1c79b8130401dbe14d6999ed9|1f27184e712fa97fb40405b06bf0942cd3e3ed10|
|[feature-v0140-04-union-integration-path-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a3252b33e91dfd65b294d77f8660d4ef971fc5a6/feature-v0140-04-union-integration-path-01.json)|a3252b33e91dfd65b294d77f8660d4ef971fc5a6|67aa22defa09864541da7dfefe72a37d5808ed29|
|[feature-v0140-04-voice-mutual-exclusion-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/b1a4a25d74870970b7bb53392eeab09121f5b561/feature-v0140-04-voice-mutual-exclusion-test-01.json)|b1a4a25d74870970b7bb53392eeab09121f5b561|b1e9bf7161181072fdee5fce2fdd16bda2f7d5af|
|[feature-v0140-04-voice-recovery-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/09e57d597fb554ededf636a07cde9e557f67b4c2/feature-v0140-04-voice-recovery-test-01.json)|09e57d597fb554ededf636a07cde9e557f67b4c2|e0158b9cdf9de4b3b0793c1e2116d7d5bc9292d9|
|[feature-v0140-04-voice-review-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/e827e0971e5eecee984ff7d55450489f936da1dd/feature-v0140-04-voice-review-02.json)|e827e0971e5eecee984ff7d55450489f936da1dd|e774056da0dd647a5e8c01b0abc461402eaf9933|
|[feature-v0140-04-voice-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/0c9401f5158ea4ab58a17982efc6dda3dc22e284/feature-v0140-04-voice-test-01.json)|0c9401f5158ea4ab58a17982efc6dda3dc22e284|b93495665fe42e307fc09c5b9b3bc10c014fcfb7|
|[feature-v0140-05-question-uniqueness-plan-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/e24356080eded2783ba0eb2d12c6483776dea08b/feature-v0140-05-question-uniqueness-plan-01.json)|e24356080eded2783ba0eb2d12c6483776dea08b|a9ac88d2060d339c15c767d5a7a1b0a0887072ca|
|[feature-v0140-05-unique-bank-regression-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/aac567efc576673204aa537e3cc8e4af2a4e2915/feature-v0140-05-unique-bank-regression-01.json)|aac567efc576673204aa537e3cc8e4af2a4e2915|a512824df277847a497b6d9ed05832abf8289b32|
|[gup-v0140-rc01-test-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ffabffc64c23e1ebb9688c098949c54b544357ca/gup-v0140-rc01-test-01.json)|ffabffc64c23e1ebb9688c098949c54b544357ca|4a1aff65d2c9a232ac67b1032c5dec47ecd05153|
|[gup_database_v011.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a0e6f557ac84e4c73020bbda2c5fdc7d581d7c44/gup_database_v011.json)|a0e6f557ac84e4c73020bbda2c5fdc7d581d7c44|50d77ab9dad6303e42bf587797cd021a67a28140|
|[membership-audit-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/dcf0ceea5031a4d32ea31c12c345d0341c4afd22/membership-audit-v01312.json)|dcf0ceea5031a4d32ea31c12c345d0341c4afd22|866f76f0caa27dd3fde338471ba6286877c46f15|
|[optimization-all-character-audit-15.json](https://github.com/turnayou-alive/gup-character-quiz/blob/067a82ed589a2a39d78c29352f9fcce5c604b41d/optimization-all-character-audit-15.json)|067a82ed589a2a39d78c29352f9fcce5c604b41d|cbea28a22b993e3f99c9941b4f0f215134c3703f|
|[optimization-ankou-turtle-evidence-22.json](https://github.com/turnayou-alive/gup-character-quiz/blob/f9c455c320f330bbba63fc2d038f6185f05d0ae7/optimization-ankou-turtle-evidence-22.json)|f9c455c320f330bbba63fc2d038f6185f05d0ae7|dc3e0a34f75308c70c75469221d8c204d6c7d02e|
|[optimization-ankou-turtle-user-calibration-24.json](https://github.com/turnayou-alive/gup-character-quiz/blob/86d9fbd22a43bb84cc6eab58e46d91217abfc44e/optimization-ankou-turtle-user-calibration-24.json)|86d9fbd22a43bb84cc6eab58e46d91217abfc44e|0004458b3284c41c0dc91af3ee20375fe25147ba|
|[optimization-anzio-crew-calibration-37.json](https://github.com/turnayou-alive/gup-character-quiz/blob/fbf4b226dab67b0ef53ee5f56557bea4bf7db1a1/optimization-anzio-crew-calibration-37.json)|fbf4b226dab67b0ef53ee5f56557bea4bf7db1a1|3c1f86532f38c009679a515b82278bb65b85b9ea|
|[optimization-anzio-evidence-36.json](https://github.com/turnayou-alive/gup-character-quiz/blob/0623f164dfa6089d68d629d4aa6dcc8cf48f899c/optimization-anzio-evidence-36.json)|0623f164dfa6089d68d629d4aa6dcc8cf48f899c|5293e31f2ffc1469865b398165f858e48297d14d|
|[optimization-assam-rosehip-calibration-32.json](https://github.com/turnayou-alive/gup-character-quiz/blob/0c6607e7b155612275bce3e27eaa600b1cdd18b3/optimization-assam-rosehip-calibration-32.json)|0c6607e7b155612275bce3e27eaa600b1cdd18b3|5d713ab3ad9ba5a9c98a22a2c3c21fd4cdf807d4|
|[optimization-bc-freedom-calibration-46.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ad7e20c6f2f92c10776a4329e5ded967c0596d52/optimization-bc-freedom-calibration-46.json)|ad7e20c6f2f92c10776a4329e5ded967c0596d52|4e221054927b3d4fc409e9b4e311fe2b029b0969|
|[optimization-bc-freedom-evidence-45.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ad7e20c6f2f92c10776a4329e5ded967c0596d52/optimization-bc-freedom-evidence-45.json)|ad7e20c6f2f92c10776a4329e5ded967c0596d52|1cc14cbba5ef3c5232b555e9929306ef32838f72|
|[optimization-charm-mapping-pilot-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/67095a210f71b0a21b86fbd7dd0ac2d5284c75b3/optimization-charm-mapping-pilot-01.json)|67095a210f71b0a21b86fbd7dd0ac2d5284c75b3|97d4ffb95e96d0eef4791bd415a3d0df7cf39ff2|
|[optimization-chihatan-calibration-42.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ad7e20c6f2f92c10776a4329e5ded967c0596d52/optimization-chihatan-calibration-42.json)|ad7e20c6f2f92c10776a4329e5ded967c0596d52|5f278cab07003ce1773d3a3347c30f3ce9db0560|
|[optimization-chihatan-evidence-41.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ad7e20c6f2f92c10776a4329e5ded967c0596d52/optimization-chihatan-evidence-41.json)|ad7e20c6f2f92c10776a4329e5ded967c0596d52|3b7c67426e015db739d10ca5934a67b412c21e33|
|[optimization-comic-setback-intent-34.json](https://github.com/turnayou-alive/gup-character-quiz/blob/e7c84c9df5458e475c9a736a75efd2b3378aa310/optimization-comic-setback-intent-34.json)|e7c84c9df5458e475c9a736a75efd2b3378aa310|3b98f0c32418a9c825dd9c90f412e7b8468670e6|
|[optimization-continuation-evidence-43.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ad7e20c6f2f92c10776a4329e5ded967c0596d52/optimization-continuation-evidence-43.json)|ad7e20c6f2f92c10776a4329e5ded967c0596d52|34f35431b593874f94730792484356483acb4727|
|[optimization-duck-mallard-evidence-25.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c781f0bceb5a75b7397c5cdd6e69839d11b17c1b/optimization-duck-mallard-evidence-25.json)|c781f0bceb5a75b7397c5cdd6e69839d11b17c1b|690d04a0f38eab64dd5350aa124ab0c0d150c768|
|[optimization-duck-mallard-salience-26.json](https://github.com/turnayou-alive/gup-character-quiz/blob/3b861a7b1a311ebbb0c5287adbe731053dfa454c/optimization-duck-mallard-salience-26.json)|3b861a7b1a311ebbb0c5287adbe731053dfa454c|2d47f6b26f6a8b5b2e98eb2201b66c262e06a680|
|[optimization-erwin-user-review-13.json](https://github.com/turnayou-alive/gup-character-quiz/blob/b756ffa48bdb1c898dbd926d84d5bb6a2af13e4e/optimization-erwin-user-review-13.json)|b756ffa48bdb1c898dbd926d84d5bb6a2af13e4e|12496d521ee7b896bdc96405fa4bb33361333cb1|
|[optimization-giri-intent-30.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a79bd0ef2218b8590071a1a7101d65934d7a2b7e/optimization-giri-intent-30.json)|a79bd0ef2218b8590071a1a7101d65934d7a2b7e|e7b147e9854d551d1eb69d2d46e4017ce2fb4adb|
|[optimization-golden-bank-intent-inventory-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/f174ef6dd7716f748f877294d51d453e781bbbc3/optimization-golden-bank-intent-inventory-01.json)|f174ef6dd7716f748f877294d51d453e781bbbc3|4f442170e3704f3022520bb19aa8c05ed194ac7e|
|[optimization-golden-bank-recovery-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/684ecec9b4bc5b1caccedce2034bd39d333d3007/optimization-golden-bank-recovery-01.json)|684ecec9b4bc5b1caccedce2034bd39d333d3007|e18520e82299d33cbc656e4c8877eae492d9d850|
|[optimization-golden-bank-source-recovery-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/b513d2f447cc2239e79a756204ad9104848d47ca/optimization-golden-bank-source-recovery-01.json)|b513d2f447cc2239e79a756204ad9104848d47ca|0fb30208364c35f01df393b77d0aef9aa427d47c|
|[optimization-golden-disposition-06.json](https://github.com/turnayou-alive/gup-character-quiz/blob/38a5f619115a5ed79106519fe7412fe1eb6a8b04/optimization-golden-disposition-06.json)|38a5f619115a5ed79106519fe7412fe1eb6a8b04|01e0400518a483e16a5b9bc7053b6850432bcde2|
|[optimization-golden-hold-integration-07.json](https://github.com/turnayou-alive/gup-character-quiz/blob/05c147116098a5bdbeb899f719248cbb65239a97/optimization-golden-hold-integration-07.json)|05c147116098a5bdbeb899f719248cbb65239a97|473aa9daf3a986550f86bad8de3d831f535f6772|
|[optimization-golden-mapping-audit-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/4eed4d836d0b55e94cf8ef79da0b5f99a38b29ca/optimization-golden-mapping-audit-01.json)|4eed4d836d0b55e94cf8ef79da0b5f99a38b29ca|825664129a619a95905a74932dbf200bda308786|
|[optimization-golden-semantic-calibration-02.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a3b4e72d984f3cf7403541e2c64cfbea5e7e09d7/optimization-golden-semantic-calibration-02.json)|a3b4e72d984f3cf7403541e2c64cfbea5e7e09d7|38ce28e659e27c5a8685efef01998453e562bca9|
|[optimization-hippo-shark-evidence-28.json](https://github.com/turnayou-alive/gup-character-quiz/blob/e2ae2f8bbb3840ca7de7f4fa1af3d73029389e63/optimization-hippo-shark-evidence-28.json)|e2ae2f8bbb3840ca7de7f4fa1af3d73029389e63|6a9551b3071af0665543cd27971939c571b29e00|
|[optimization-history-team-review-14.json](https://github.com/turnayou-alive/gup-character-quiz/blob/b5149a743bffca71b9a34868794d0851804baa6f/optimization-history-team-review-14.json)|b5149a743bffca71b9a34868794d0851804baa6f|04365b93830061198f4537cd456b77b58f00f7d0|
|[optimization-kuromorimine-evidence-39.json](https://github.com/turnayou-alive/gup-character-quiz/blob/fbf4b226dab67b0ef53ee5f56557bea4bf7db1a1/optimization-kuromorimine-evidence-39.json)|fbf4b226dab67b0ef53ee5f56557bea4bf7db1a1|05cd7e60be013bd35fc09daf528988ba911105af|
|[optimization-leopon-nekonya-evidence-20.json](https://github.com/turnayou-alive/gup-character-quiz/blob/2b4bd5cd432842fbc011f1a629e740849d0e5f0e/optimization-leopon-nekonya-evidence-20.json)|2b4bd5cd432842fbc011f1a629e740849d0e5f0e|a1070abfffb7212c3e780c05ce669c1946d29e52|
|[optimization-maho-koume-calibration-40.json](https://github.com/turnayou-alive/gup-character-quiz/blob/fbf4b226dab67b0ef53ee5f56557bea4bf7db1a1/optimization-maho-koume-calibration-40.json)|fbf4b226dab67b0ef53ee5f56557bea4bf7db1a1|28d215cc322ea3de8ecbce2a7a08e967fc7ebb31|
|[optimization-pravda-evidence-38.json](https://github.com/turnayou-alive/gup-character-quiz/blob/fbf4b226dab67b0ef53ee5f56557bea4bf7db1a1/optimization-pravda-evidence-38.json)|fbf4b226dab67b0ef53ee5f56557bea4bf7db1a1|affb1d0f75dc8e0451464e776f3aabaca07f0e96|
|[optimization-rabbit-anteater-evidence-18.json](https://github.com/turnayou-alive/gup-character-quiz/blob/b4b5e284176306e5fd558149fb9d140a74702340/optimization-rabbit-anteater-evidence-18.json)|b4b5e284176306e5fd558149fb9d140a74702340|4c94692e69273ecee72dce1d4c2833f65076b03e|
|[optimization-rc02-fixed-path-regression-05.json](https://github.com/turnayou-alive/gup-character-quiz/blob/f9e77f28851eb20e82c4518f0375b734790af209/optimization-rc02-fixed-path-regression-05.json)|f9e77f28851eb20e82c4518f0375b734790af209|076f3e0c356d9f041b71bbbbf29a9b06ccd2fa8c|
|[optimization-rc02-scene-mapping-04.json](https://github.com/turnayou-alive/gup-character-quiz/blob/c6497346c156145756736085c8493ad6083945e3/optimization-rc02-scene-mapping-04.json)|c6497346c156145756736085c8493ad6083945e3|8e4473471e6b7439d8f67f0cc9fbbc2ba82890a5|
|[optimization-rc02-top-gap-audit-08.json](https://github.com/turnayou-alive/gup-character-quiz/blob/a11b3f5916d034701c135ce7bec3e44e1e7dd355/optimization-rc02-top-gap-audit-08.json)|a11b3f5916d034701c135ce7bec3e44e1e7dd355|bf4c8fa527e8fcf3847441ca8a8d5492d8d52f6f|
|[optimization-rc03-integration-10.json](https://github.com/turnayou-alive/gup-character-quiz/blob/7b142f56ba7234c87802956f25776a146458b228/optimization-rc03-integration-10.json)|7b142f56ba7234c87802956f25776a146458b228|0b233a2081e9839aedb1e930d25e2f6d038f72ef|
|[optimization-rc04-user-qa-11.json](https://github.com/turnayou-alive/gup-character-quiz/blob/d8a31e5368e1aae617c3b90a0fc948b94cfbbf50/optimization-rc04-user-qa-11.json)|d8a31e5368e1aae617c3b90a0fc948b94cfbbf50|5f5dbd558c3b5201eaad192e1fcfcc8b60b24b98|
|[optimization-replay-close-candidates-09.json](https://github.com/turnayou-alive/gup-character-quiz/blob/438fb5fa1429962071a76f7e26a15a2be8d9e17f/optimization-replay-close-candidates-09.json)|438fb5fa1429962071a76f7e26a15a2be8d9e17f|f511ea9c2e5b40fc7a42a6870242580ec169dd48|
|[optimization-saemon-ogin-calibration-29.json](https://github.com/turnayou-alive/gup-character-quiz/blob/240ddd3948c9834aaf3788a60feb40c3d0fbb491/optimization-saemon-ogin-calibration-29.json)|240ddd3948c9834aaf3788a60feb40c3d0fbb491|d7b4232cc093051dc59a6dcd8f6dc5ffd4b2e85f|
|[optimization-salience-handoff-17.json](https://github.com/turnayou-alive/gup-character-quiz/blob/5cc157ba1e75199fbdd99650ddde0ec265e9fe2f/optimization-salience-handoff-17.json)|5cc157ba1e75199fbdd99650ddde0ec265e9fe2f|65f82fc1ded3371170c7e8953b4429d9960cc320|
|[optimization-saunders-evidence-33.json](https://github.com/turnayou-alive/gup-character-quiz/blob/52dab3c7fece486d93fd090e1f57997342e995bd/optimization-saunders-evidence-33.json)|52dab3c7fece486d93fd090e1f57997342e995bd|89a110fa9189c65fc84a3d257cc98b14fbdd0978|
|[optimization-scope-freeze-03.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ada43c5b8858614f14cca1ebb0ffd50abfc95f58/optimization-scope-freeze-03.json)|ada43c5b8858614f14cca1ebb0ffd50abfc95f58|b99419409899e58e02f8339f0ebe6368162dd1ab|
|[optimization-session-handoff-27.json](https://github.com/turnayou-alive/gup-character-quiz/blob/68a29122d84785b3086f3b0e57e1a71806a93686/optimization-session-handoff-27.json)|68a29122d84785b3086f3b0e57e1a71806a93686|db8a3c71a52db0ea88386b78c5e5cc20d907b838|
|[optimization-session-semantic-guard-21.json](https://github.com/turnayou-alive/gup-character-quiz/blob/e01c29188e828d71ad1e091f7a7e42f6057d1b35/optimization-session-semantic-guard-21.json)|e01c29188e828d71ad1e091f7a7e42f6057d1b35|54c7de9e15e7946c1d94832dff98db245e823e8e|
|[optimization-shared-trait-evidence-policy-16.json](https://github.com/turnayou-alive/gup-character-quiz/blob/373e23b4e8bbad6bdbe9858a7852a518166ac88f/optimization-shared-trait-evidence-policy-16.json)|373e23b4e8bbad6bdbe9858a7852a518166ac88f|f31a974b84eca6da824bfc9210ed224c3a605bf8|
|[optimization-st-gloriana-evidence-31.json](https://github.com/turnayou-alive/gup-character-quiz/blob/fd9ca9a08dd357d0fc8da069a5fbffd7159d1ec6/optimization-st-gloriana-evidence-31.json)|fd9ca9a08dd357d0fc8da069a5fbffd7159d1ec6|eb5250986db5f2ad5e013cf00a86c79bb4f0c6a2|
|[optimization-trait-granularity-12.json](https://github.com/turnayou-alive/gup-character-quiz/blob/25e69e051f236193215575f5f81d1c2a76f88c57/optimization-trait-granularity-12.json)|25e69e051f236193215575f5f81d1c2a76f88c57|18788c41a5a5b3bacc4eca4fac58440ed2479f2e|
|[optimization-university-evidence-44.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ad7e20c6f2f92c10776a4329e5ded967c0596d52/optimization-university-evidence-44.json)|ad7e20c6f2f92c10776a4329e5ded967c0596d52|08d9d33f29c82073c63f64b06c569f49fbe8b124|
|[optimization-ux-qa-measurement-spec-01.json](https://github.com/turnayou-alive/gup-character-quiz/blob/46e5523d7276a3d28a9fc58a7a4da7f16172a0b8/optimization-ux-qa-measurement-spec-01.json)|46e5523d7276a3d28a9fc58a7a4da7f16172a0b8|6ff59ec02b377cda2c014fc3b67093bdf84eb9ab|
|[personality-narrative-dynamic-audit-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/993017e69d1293faa7f21c9a99540720f097c15f/personality-narrative-dynamic-audit-v01312.json)|993017e69d1293faa7f21c9a99540720f097c15f|14e06d5e92f73bd7969b92fae28820ac6cf312b0|
|[personality-narrative-tag-audit-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/0a2d80b0fa0e66bd8d430318f7fb9838065455d3/personality-narrative-tag-audit-v01312.json)|0a2d80b0fa0e66bd8d430318f7fb9838065455d3|1b1e854aee98cda93207d7b7cd581455b6314aba|
|[personality-semantics-v01312.json](https://github.com/turnayou-alive/gup-character-quiz/blob/ad754e8c28009dfc8be438455411a0d5ea192ab6/personality-semantics-v01312.json)|ad754e8c28009dfc8be438455411a0d5ea192ab6|4e6a3d459b699f5b53b4481b6d5f747610c5d5ed|

</details>

<details>
<summary>RC04 到 G 的逐筆差異</summary>

表內 CP15 位置為 /rows/角色 ID/traits/索引。原值與信心取自 RC04。未改值仍可能有文字紀錄。

|原 ID|角色|RC04|信心|CP15 索引、狀態與風險|候選來源與各步結果|G 值與權限|
|---|---|---|---|---|---|---|
|L2/12/a/resilience|凱薩（鈴木貴子）|0.7|provisional|19 unverified semantic-or-attribution-review|optimization-hippo-shark-evidence-28.json#/overrides/0/a/resilience → 0.3|0.3 historical_record|
|L2/12/p/individual|凱薩（鈴木貴子）|0.85|provisional|2 candidate-corrected |optimization-all-character-audit-15.json#/changes/19 → 1<br>optimization-hippo-shark-evidence-28.json#/overrides/0/p/individual → 1|1 historical_record|
|L2/13/a/resilience|艾爾文（松本里子）|0.7|provisional|19 candidate-corrected semantic-or-attribution-review|optimization-erwin-user-review-13.json#/character/proposedExisting/resilience → 0.25<br>optimization-all-character-audit-15.json#/changes/14 → 0.25<br>optimization-salience-handoff-17.json#/erwin/pendingCandidateOverrides/resilience → 0.15|0.15 historical_record|
|L2/13/p/individual|艾爾文（松本里子）|0.85|provisional|1 candidate-corrected |optimization-trait-granularity-12.json#/erwin/proposed/individual → 1<br>optimization-erwin-user-review-13.json#/character/proposedExisting/individual → 1<br>optimization-all-character-audit-15.json#/changes/17 → 1<br>optimization-salience-handoff-17.json#/erwin/pendingCandidateOverrides/individual → 1|1 historical_record|
|L2/14/a/resilience|左衛門佐（杉山清美）|0.7|provisional|20 unverified semantic-or-attribution-review|optimization-hippo-shark-evidence-28.json#/overrides/1/a/resilience → 0.3|0.3 historical_record|
|L2/14/p/individual|左衛門佐（杉山清美）|0.85|provisional|2 candidate-corrected |optimization-all-character-audit-15.json#/changes/20 → 1<br>optimization-hippo-shark-evidence-28.json#/overrides/1/p/individual → 1|1 historical_record|
|L2/15/a/resilience|阿龍（野上武子）|0.7|provisional|17 unverified semantic-or-attribution-review|optimization-hippo-shark-evidence-28.json#/overrides/2/a/resilience → 0.3|0.3 historical_record|
|L2/15/p/individual|阿龍（野上武子）|0.85|provisional|0 candidate-corrected |optimization-all-character-audit-15.json#/changes/21 → 1<br>optimization-hippo-shark-evidence-28.json#/overrides/2/p/individual → 1|1 historical_record|
|L2/20/p/individual|宇津木優季|0.8|provisional|8 unverified |無修訂|0.8 inherited_baseline|
|L2/32/a/persist|阿銀|1|provisional|18 unverified |optimization-hippo-shark-evidence-28.json#/overrides/3/a/persist → 0.45|0.45 historical_record|
|L2/32/a/resilience|阿銀|0.7|provisional|15 unverified semantic-or-attribution-review|optimization-hippo-shark-evidence-28.json#/overrides/3/a/resilience → 0.4|0.4 historical_record|
|L2/32/p/individual|阿銀|1|provisional|2 unverified |無修訂|1 inherited_baseline|
|L2/33/a/persist|大吉嶺|0.8|provisional|22 unverified |無修訂|0.8 inherited_baseline|
|L2/33/p/individual|大吉嶺|0.85|provisional|4 unverified |無修訂|0.85 inherited_baseline|
|L2/36/p/individual|玫瑰果|0.95|provisional|2 unverified |無修訂|0.95 inherited_baseline|
|L2/37/a/persist|凱伊|0.8|provisional|21 unverified |optimization-saunders-evidence-33.json#/overrides/0/a/persist → 0.4|0.4 historical_record|
|L2/40/a/persist|安丘比（安齋千代美）|0.8|provisional|24 unverified |無修訂|0.8 inherited_baseline|
|L2/40/a/resilience|安丘比（安齋千代美）|1|provisional|28 unverified semantic-or-attribution-review|optimization-anzio-evidence-36.json#/overrides/0/a/resilience → 0.65|0.65 historical_record|
|L2/40/p/individual|安丘比（安齋千代美）|0.85|provisional|3 unverified |無修訂|0.85 inherited_baseline|
|L2/42/a/resilience|佩帕羅尼|0.7|provisional|20 unverified semantic-or-attribution-review|optimization-anzio-evidence-36.json#/overrides/2/a/resilience → 0.35|0.35 historical_record|
|L2/43/a/resilience|卡秋沙|0.4|provisional|23 unverified semantic-or-attribution-review|optimization-pravda-evidence-38.json#/overrides/0/a/resilience → 0.6|0.6 historical_record|
|L2/47/a/resilience|逸見艾莉卡|0.4|provisional|27 unverified semantic-or-attribution-review|無修訂|0.4 inherited_baseline|
|L2/48/a/persist|西絹代|0.95|provisional|28 unverified |無修訂|0.95 inherited_baseline|
|L2/48/a/resilience|西絹代|0.7|provisional|25 unverified semantic-or-attribution-review|無修訂|0.7 inherited_baseline|
|L2/48/p/individual|西絹代|0.95|provisional|9 unverified |optimization-chihatan-evidence-41.json#/overrides/2 → 0.7|0.7 historical_record|
|L2/49/a/persist|福田|0.8|provisional|20 unverified |無修訂|0.8 inherited_baseline|
|L2/50/p/individual|玉田|0.8|provisional|7 unverified |無修訂|0.8 inherited_baseline|
|L2/52/a/persist|米卡|0.8|provisional|19 unverified |optimization-continuation-evidence-43.json#/characters/0/changes/a/persist → 0.45|0.45 historical_record|
|L2/52/a/resilience|米卡|0.7|provisional|23 unverified semantic-or-attribution-review|無修訂|0.7 inherited_baseline|
|L2/52/p/individual|米卡|0.85|provisional|3 unverified |optimization-continuation-evidence-43.json#/characters/0/changes/p/individual → 0.95|0.95 historical_record|
|L2/60/a/resilience|瑪麗|0.8|cast interview: singing continues as teammates drop out; interpretive|16 unverified semantic-or-attribution-review|optimization-bc-freedom-evidence-45.json#/characters/0/changes/a/resilience → 0.65|0.65 historical_record|
|L2/60/p/individual|瑪麗|0.85|provisional|2 unverified |optimization-bc-freedom-evidence-45.json#/characters/0/changes/p/individual → 0.95|0.95 historical_record|
|L2/8/a/resilience|磯邊典子|1|provisional|22 unverified semantic-or-attribution-review|無修訂|1 inherited_baseline|

</details>

<details>
<summary>題目及選項原文差異</summary>

各列列出適用切片。座標零起，題目其他欄與完整 op 如有均列在原件。

一覽 2:2，切片 1,2,3,4,5,6,7,8,9,10,11,12

    {"d": "a", "option": {"tags": ["persist"], "text": "經歷挫折仍保有最珍貴的特質。"}, "questionFields": {"group": "2", "id": 2, "late": false}, "title": "哪些故事的結尾會讓你久久難忘？"}


一覽 5:3，切片 1,2,3,4,5,6,7,8,9,10,12

    {"d": "a", "option": {"tags": ["persist"], "text": "帶著不甘心繼續走自己的路。"}, "questionFields": {"group": "5", "id": 5, "late": false}, "title": "面對過去的失敗，你更期待看見哪些後續？"}


一覽 14:2，切片 1,2,3,4,5,6,7

    {"d": "a", "option": {"tags": ["persist"], "text": "依然從容地向對手致意。"}, "questionFields": {"group": "14", "id": 14, "late": false}, "title": "一場難忘的比賽結束，你想看到哪些收尾？"}


一覽 17:3，切片 1,2,3,4,5,6,7

    {"d": "a", "option": {"tags": ["persist"], "text": "即使失敗仍不失自己的風格。"}, "questionFields": {"group": "17", "id": 17, "late": false}, "title": "你更願意重溫哪些故事？"}


一覽 23:0，切片 1,2,3,4,5,6,7

    {"d": "a", "option": {"tags": ["persist"], "text": "不因結果改變自己的信念。"}, "questionFields": {"group": "23", "id": 23, "late": false}, "title": "哪些選擇最能讓你記住一個角色？"}


一覽 25:5，切片 1,2

    {"d": "a", "option": {"tags": ["persist"], "text": "面對勝負仍維持自己的風格。"}, "questionFields": {"group": "25", "id": 25, "late": false}, "title": "回想動畫中的人物故事，哪些發展最讓你難忘？"}


一覽 30:13，切片 2

    {"d": "p", "option": {"tags": ["individual"], "text": "堅持自我風格"}, "questionFields": {"broad": true, "group": "broad-p", "id": 30, "late": false}, "title": "哪些個性或行事風格容易讓你喜歡上一位角色？"}


一覽 31:5，切片 2,3,4,5,6,7

    {"d": "p", "option": {"tags": ["individual", "devoted"], "text": "有自己的步調，也很重情義"}, "questionFields": {"group": "contrast", "id": 31, "late": false}, "title": "哪些日常反差會讓你特別喜歡一位角色？"}


一覽 25:6，切片 3,4,5,6,7,8,9,10,11,12

    {"d": "a", "option": {"tags": ["resilience"], "text": "即使遭遇挫折，依然保有自己的風格"}, "questionFields": {"broad": true, "group": "25", "id": 25, "late": false}, "title": "回想動畫中的各種場面，哪些角色表現最容易讓你留下深刻印象？"}


一覽 30:14，切片 3,4,5,6,8

    {"d": "p", "option": {"tags": ["individual"], "text": "堅持自我風格"}, "questionFields": {"broad": true, "group": "broad-p", "id": 30, "late": false}, "title": "哪些個性或行事風格容易讓你喜歡上一位角色？"}


一覽 30:14，切片 7,9,10,11,12

    {"d": "p", "option": {"tags": ["individual"], "text": "堅持自我風格"}, "questionFields": {"broad": true, "group": "broad-p", "id": 30, "late": false}, "title": "回想動畫中讓你漸漸喜歡上一位角色的片段，哪些個性或行事風格最容易打動你？"}


一覽 14:3，切片 8,9,10,12

    {"d": "a", "option": {"tags": ["resilience"], "text": "即使沒有獲勝，仍然為自己的戰車道感到自豪。"}, "questionFields": {"group": "14", "id": 14, "late": false}, "title": "一場精彩的戰車道比賽結束後，哪些收尾最容易讓你感動？"}


一覽 31:5，切片 8,9,10,12

    {"d": "p", "option": {"tags": ["individual", "loyal"], "text": "有自己的步調，也很重情義"}, "questionFields": {"group": "contrast", "id": 31, "late": false}, "title": "哪些日常反差會讓你特別喜歡一位角色？"}


一覽 27:3，切片 10,12

    {"d": "p", "option": {"tags": ["individual"], "text": "即使大家流行同一種東西，仍自在地享受自己的興趣。"}, "questionFields": {"group": "contrast", "id": 27, "late": true}, "title": "如果新日常篇描寫以下魅力，哪些會讓你更加喜歡她？"}


一覽 14:3，切片 11

    {"d": "a", "option": {"tags": ["resilience"], "text": "即使沒有獲勝，仍然為自己的戰車道感到自豪。"}, "questionFields": {"disabled": true, "group": "14", "id": 14, "late": false}, "title": "一場精彩的戰車道比賽結束後，哪些收尾最容易讓你感動？"}


一覽 27:3，切片 11

    {"d": "p", "option": {"tags": ["individual"], "text": "即使大家流行同一種東西，仍自在地享受自己的興趣。"}, "questionFields": {"disabled": true, "group": "contrast", "id": 27, "late": true}, "title": "如果新日常篇描寫以下魅力，哪些會讓你更加喜歡她？"}


一覽 31:5，切片 11

    {"d": "p", "option": {"tags": ["individual", "loyal"], "text": "有自己的步調，也很重情義"}, "questionFields": {"disabled": true, "group": "contrast", "id": 31, "late": false}, "title": "哪些日常反差會讓你特別喜歡一位角色？"}


一覽 19:6，切片 12

    {"d": "p", "option": {"tags": ["easygoing", "individual"], "text": "即使沒有重要劇情，只是悠閒地做著自己的事也很有魅力。"}, "questionFields": {"group": "19", "id": 19, "late": false}, "title": "回想動畫中沒有比賽的日常片段，哪些畫面會讓你想再多看一些？"}

</details>

<details>
<summary>角色信心與數值變更點</summary>

各切片僅列相對前一編號有異的目標列。hasFuzzy=false 表示未見 fuzzy 值。evidence 為整體角色文字，非逐值理由。

### 切片 1

    L2/33/a/persist {"name": "大吉嶺", "tagPresent": true, "hasFuzzy": false, "fuzzy": null, "confidence": null, "evidence": "TV及劇場版：維持優雅風格，常以格言評論戰局。", "status": "draft"}
    L2/37/a/persist {"name": "凱伊", "tagPresent": true, "hasFuzzy": false, "fuzzy": null, "confidence": null, "evidence": "TV：反對不公平的情報優勢，重視堂堂正正的比賽。", "status": "draft"}
    L2/40/a/persist {"name": "安丘比", "tagPresent": true, "hasFuzzy": false, "fuzzy": null, "confidence": null, "evidence": "安齊奧OVA：在有限資源下運用誘餌戰術，與隊員關係親密。", "status": "draft"}
    L2/52/a/persist {"name": "米卡", "tagPresent": true, "hasFuzzy": false, "fuzzy": null, "confidence": null, "evidence": "劇場版：以悠然態度指揮BT-42，展現機動戰術。", "status": "draft"}

### 切片 2

    L2/12/p/individual {"name": "凱撒", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "TV：歷女組，以羅馬史興趣形成鮮明風格。", "status": "draft"}
    L2/13/p/individual {"name": "艾爾文", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "TV：歷女組，以軍事史興趣及車長職責為特色。", "status": "draft"}
    L2/14/p/individual {"name": "左衛門佐", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "TV：歷女組，喜愛日本戰國史。", "status": "draft"}
    L2/15/p/individual {"name": "阿龍", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "TV：歷女組，喜愛幕末歷史。", "status": "draft"}
    L2/32/p/individual {"name": "阿銀", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "最終章：帶領船舶科的鯊魚隊參戰。", "status": "draft"}
    L2/33/p/individual {"name": "大吉嶺", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "TV及劇場版：維持優雅風格，常以格言評論戰局。", "status": "draft"}
    L2/33/a/persist {"name": "大吉嶺", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": null, "evidence": "TV及劇場版：維持優雅風格，常以格言評論戰局。", "status": "draft"}
    L2/36/p/individual {"name": "玫瑰果", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "劇場版：以高速巡航戰車作戰，風格與校風形成反差。", "status": "draft"}
    L2/37/a/persist {"name": "凱伊", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": null, "evidence": "TV：反對不公平的情報優勢，重視堂堂正正的比賽。", "status": "draft"}
    L2/40/p/individual {"name": "安丘比（安齋千代美）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "安齊奧OVA：在有限資源下運用誘餌戰術，與隊員關係親密。", "status": "draft"}
    L2/40/a/persist {"name": "安丘比（安齋千代美）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": null, "evidence": "安齊奧OVA：在有限資源下運用誘餌戰術，與隊員關係親密。", "status": "draft"}
    L2/52/p/individual {"name": "米卡", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "劇場版：以悠然態度指揮BT-42，展現機動戰術。", "status": "draft"}
    L2/52/a/persist {"name": "米卡", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": null, "evidence": "劇場版：以悠然態度指揮BT-42，展現機動戰術。", "status": "draft"}
    L2/60/p/individual {"name": "瑪麗", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": null, "evidence": "最終章：在校內派系矛盾之中維持從容並指揮隊伍。", "status": "draft"}

### 切片 3

    L2/8/a/resilience {"name": "磯邊典子", "tagPresent": true, "hasFuzzy": true, "fuzzy": 1, "confidence": null, "evidence": "TV：以排球部的團隊精神帶領鴨子隊。", "status": "draft"}
    L2/12/a/resilience {"name": "凱撒", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": null, "evidence": "TV：歷女組，以羅馬史興趣形成鮮明風格。", "status": "draft"}
    L2/13/a/resilience {"name": "艾爾文", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": null, "evidence": "TV：歷女組，以軍事史興趣及車長職責為特色。", "status": "draft"}
    L2/14/a/resilience {"name": "左衛門佐", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": null, "evidence": "TV：歷女組，喜愛日本戰國史。", "status": "draft"}
    L2/15/a/resilience {"name": "阿龍", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": null, "evidence": "TV：歷女組，喜愛幕末歷史。", "status": "draft"}
    L2/32/a/resilience {"name": "阿銀", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": null, "evidence": "最終章：帶領船舶科的鯊魚隊參戰。", "status": "draft"}
    L2/40/a/resilience {"name": "安丘比（安齋千代美）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 1, "confidence": null, "evidence": "安齊奧OVA：在有限資源下運用誘餌戰術，與隊員關係親密。", "status": "draft"}
    L2/42/a/resilience {"name": "佩帕羅尼", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": null, "evidence": "安齊奧OVA：熱情直率，參與誘餌作戰。", "status": "draft"}
    L2/43/a/resilience {"name": "卡秋沙", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.4, "confidence": null, "evidence": "劇場版：在困境中由隊友支援撤退，展現隊伍凝聚力。", "status": "draft"}
    L2/47/a/resilience {"name": "逸見艾莉卡", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.4, "confidence": null, "evidence": "最終章：逐漸探索不同於既有傳統的戰術風格。", "status": "draft"}
    L2/48/a/resilience {"name": "西絹代", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": null, "evidence": "最終章：帶領隊伍逐步改變一味突擊的習慣。", "status": "draft"}
    L2/52/a/resilience {"name": "米卡", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": null, "evidence": "劇場版：以悠然態度指揮BT-42，展現機動戰術。", "status": "draft"}

### 切片 4

    L2/8/a/resilience {"name": "磯邊典子", "tagPresent": true, "hasFuzzy": true, "fuzzy": 1, "confidence": "provisional", "evidence": "TV：以排球部的團隊精神帶領鴨子隊。", "status": "draft"}
    L2/12/p/individual {"name": "凱撒", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV：歷女組，以羅馬史興趣形成鮮明風格。", "status": "draft"}
    L2/12/a/resilience {"name": "凱撒", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "TV：歷女組，以羅馬史興趣形成鮮明風格。", "status": "draft"}
    L2/13/p/individual {"name": "艾爾文", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV：歷女組，以軍事史興趣及車長職責為特色。", "status": "draft"}
    L2/13/a/resilience {"name": "艾爾文", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "TV：歷女組，以軍事史興趣及車長職責為特色。", "status": "draft"}
    L2/14/p/individual {"name": "左衛門佐", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV：歷女組，喜愛日本戰國史。", "status": "draft"}
    L2/14/a/resilience {"name": "左衛門佐", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "TV：歷女組，喜愛日本戰國史。", "status": "draft"}
    L2/15/p/individual {"name": "阿龍", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV：歷女組，喜愛幕末歷史。", "status": "draft"}
    L2/15/a/resilience {"name": "阿龍", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "TV：歷女組，喜愛幕末歷史。", "status": "draft"}
    L2/32/p/individual {"name": "阿銀", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "最終章：帶領船舶科的鯊魚隊參戰。", "status": "draft"}
    L2/32/a/resilience {"name": "阿銀", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "最終章：帶領船舶科的鯊魚隊參戰。", "status": "draft"}
    L2/33/p/individual {"name": "大吉嶺", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV及劇場版：維持優雅風格，常以格言評論戰局。", "status": "draft"}
    L2/33/a/persist {"name": "大吉嶺", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": "provisional", "evidence": "TV及劇場版：維持優雅風格，常以格言評論戰局。", "status": "draft"}
    L2/36/p/individual {"name": "玫瑰果", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "劇場版：以高速巡航戰車作戰，風格與校風形成反差。", "status": "draft"}
    L2/37/a/persist {"name": "凱伊", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": "provisional", "evidence": "TV：反對不公平的情報優勢，重視堂堂正正的比賽。", "status": "draft"}
    L2/40/p/individual {"name": "安丘比（安齋千代美）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "安齊奧OVA：在有限資源下運用誘餌戰術，與隊員關係親密。", "status": "draft"}
    L2/40/a/resilience {"name": "安丘比（安齋千代美）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 1, "confidence": "provisional", "evidence": "安齊奧OVA：在有限資源下運用誘餌戰術，與隊員關係親密。", "status": "draft"}
    L2/40/a/persist {"name": "安丘比（安齋千代美）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": "provisional", "evidence": "安齊奧OVA：在有限資源下運用誘餌戰術，與隊員關係親密。", "status": "draft"}
    L2/42/a/resilience {"name": "佩帕羅尼", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "安齊奧OVA：熱情直率，參與誘餌作戰。", "status": "draft"}
    L2/43/a/resilience {"name": "卡秋沙", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.4, "confidence": "provisional", "evidence": "劇場版：在困境中由隊友支援撤退，展現隊伍凝聚力。", "status": "draft"}
    L2/47/a/resilience {"name": "逸見艾莉卡", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.4, "confidence": "provisional", "evidence": "最終章：逐漸探索不同於既有傳統的戰術風格。", "status": "draft"}
    L2/48/a/resilience {"name": "西絹代", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "最終章：帶領隊伍逐步改變一味突擊的習慣。", "status": "draft"}
    L2/52/p/individual {"name": "米卡", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "劇場版：以悠然態度指揮BT-42，展現機動戰術。", "status": "draft"}
    L2/52/a/resilience {"name": "米卡", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "劇場版：以悠然態度指揮BT-42，展現機動戰術。", "status": "draft"}
    L2/52/a/persist {"name": "米卡", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": "provisional", "evidence": "劇場版：以悠然態度指揮BT-42，展現機動戰術。", "status": "draft"}
    L2/60/p/individual {"name": "瑪麗", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "最終章：在校內派系矛盾之中維持從容並指揮隊伍。", "status": "draft"}

### 切片 5

    L2/12/p/individual {"name": "凱薩（鈴木貴子）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV：歷女組，以羅馬史興趣形成鮮明風格。", "status": "draft"}
    L2/12/a/resilience {"name": "凱薩（鈴木貴子）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "TV：歷女組，以羅馬史興趣形成鮮明風格。", "status": "draft"}
    L2/13/p/individual {"name": "艾爾文（松本里子）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV：歷女組，以軍事史興趣及車長職責為特色。", "status": "draft"}
    L2/13/a/resilience {"name": "艾爾文（松本里子）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "TV：歷女組，以軍事史興趣及車長職責為特色。", "status": "draft"}
    L2/14/p/individual {"name": "左衛門佐（杉山清美）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV：歷女組，喜愛日本戰國史。", "status": "draft"}
    L2/14/a/resilience {"name": "左衛門佐（杉山清美）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "TV：歷女組，喜愛日本戰國史。", "status": "draft"}
    L2/15/p/individual {"name": "阿龍（野上武子）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "TV：歷女組，喜愛幕末歷史。", "status": "draft"}
    L2/15/a/resilience {"name": "阿龍（野上武子）", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.7, "confidence": "provisional", "evidence": "TV：歷女組，喜愛幕末歷史。", "status": "draft"}

### 切片 6

    L2/60/p/individual {"name": "瑪麗", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.85, "confidence": "provisional", "evidence": "《最終章》第2話賽後招待大洗隊員吃蛋糕；在比賽中制止安藤與押田爭執。OVA《鯛魚燒戰爭！》中嘗試化解隊內派系對立。", "status": "draft"}
    L2/60/a/resilience {"name": "瑪麗", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": "cast interview: singing continues as teammates drop out; interpretive", "evidence": "《最終章》第2話賽後招待大洗隊員吃蛋糕；在比賽中制止安藤與押田爭執。OVA《鯛魚燒戰爭！》中嘗試化解隊內派系對立。", "status": "draft"}

### 切片 8

    L2/20/p/individual {"name": "宇津木優季", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": "provisional", "evidence": "TV：兔子隊成員，日常態度較為悠閒。", "status": "draft"}
    L2/32/p/individual {"name": "阿銀", "tagPresent": true, "hasFuzzy": true, "fuzzy": 1, "confidence": "provisional", "evidence": "最終章：帶領船舶科的鯊魚隊參戰。", "status": "draft"}
    L2/32/a/persist {"name": "阿銀", "tagPresent": true, "hasFuzzy": true, "fuzzy": 1, "confidence": "provisional", "evidence": "最終章：帶領船舶科的鯊魚隊參戰。", "status": "draft"}
    L2/36/p/individual {"name": "玫瑰果", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.95, "confidence": "provisional", "evidence": "劇場版：以高速巡航戰車作戰，風格與校風形成反差。", "status": "draft"}
    L2/48/p/individual {"name": "西絹代", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.95, "confidence": "provisional", "evidence": "最終章：帶領隊伍逐步改變一味突擊的習慣。", "status": "draft"}
    L2/48/a/persist {"name": "西絹代", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.95, "confidence": "provisional", "evidence": "最終章：帶領隊伍逐步改變一味突擊的習慣。", "status": "draft"}
    L2/49/a/persist {"name": "福田", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": "provisional", "evidence": "劇場版及最終章：開始質疑既有突擊方式並提出新想法。", "status": "draft"}
    L2/50/p/individual {"name": "玉田", "tagPresent": true, "hasFuzzy": true, "fuzzy": 0.8, "confidence": "provisional", "evidence": "劇場版：展現知波單傳統的突擊精神。", "status": "draft"}

</details>
