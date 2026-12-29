# CP50-01-SLA-EXT-01｜九鍵參數語意演進調查

Codex → 理乃 · V2.1 · 2026-12-29 UTC · 工程研究交接，待獨立企劃判讀

**請先判讀福田的 tradition 與 Golden 3:3。** 前者有校正方向衝突，後者的代理題只表達個人反思。九鍵查閱範圍共 144 筆角色參數、24 個 RC04 選項。尚無證據證明角色數值曾整批錯誤搬移。建議沿用既有原子證據，只對以下差異決定適用範圍。

[核准 main](https://github.com/turnayou-alive/gup-character-quiz/tree/78cb5d958e0dd945aee24447bd1fcedb06e8fb30) 為 `78cb5d958e0dd945aee24447bd1fcedb06e8fb30`。本報告獨立保存於 `cp50/sla-ext-01-handoff`。前次 [SLA-PILOT](https://github.com/turnayou-alive/gup-character-quiz/blob/1c57503ad8d05e60cbf9e7931d2dd33458fe16bd/cp50/CP50-01-SLA-PILOT.md) 的 Blob 為 `314968cc0b3d1eff39e6a47157296f3887e8de67`，未合併。繼承其版本清冊與三鍵結論。

## 理乃優先判讀的五個問題

|順序|待判讀問題|已確認的差異與可用資料|
|---|---|---|
|1|遵循傳統、突破慣例、尊重傳統後創新，哪一種適用 Q8:1？|字典寫「突破慣例」。[CP41](../optimization-chihatan-evidence-41.json) /overrides/10 把福田從 1 調至 0.4，/holds/1 明載該次下調依遵循傳統解讀，並要求分開。既有值暫不推用至相反方向。|
|2|Golden 3:3 要保留哪些個人與團隊層次？|[早期審查](../optimization-golden-mapping-audit-01.json) /rows/15 為 growth、reflection。[代理紀錄](../optimization-golden-disposition-06.json) /rows/15 指向 Q5:0「重新思考曾經深信不疑的觀念。」未表達後輩觀察及促成團隊改革。CP41 /options/0 已有未採用文案「從別人的做法中受到啟發，將學到的東西轉化為改變團隊的力量。」|
|3|持續投入和努力有成是否分別取證？|Q8:0、20:0 描述練習或持續努力，Q17:5、25:1 明示結果。四題均用 effort。典子有日常練習紀錄，單靠該證據無法確認關鍵時刻的成果。|
|4|專注何時能跨情境使用，分享熱情何時需要另取證？|Q30:9 是一般性描述。Q19:0、26:0 同用 hobby、enthusiasm。Q31:6 另涉及 skill。16 人同時有興趣與熱情兩鍵，共存不足以認定重複計分。|
|5|自主安排、找到方向、突破框架及成熟成長如何分開？|Q23:1 安排假日和 Q2:0 找到道路都用 own。own、path 共存於 0、47、48、49。change、growth 共存於 16、19、29、30、31、47、48、49、61、62。應按敘事時期查證。|

Golden 3:4 沿用前三鍵調查。原始 resilience、individual 對到 Q14:3 的 resilience，沒有直接命中九鍵。典子、安丘比及蛻變前知波單的比較保留為研究方向，沒有新值裁定。保留 1:1 不新增核心選項的決定。2:1、7:0 的同好互動與 2:5、9:0 的戰車興趣各有共用代理，尚不能宣告等價。其餘判讀沿用原狀態。

## 可直接查閱的原子證據

按 CP、原始路徑、角色及 tag 查 [CP48](../cp48/review-04.json)、[CP49G](../cp49/CP49G-index.json) 與 [CP50-01](CP50-01-index.json)。按原 ID 保留同鍵、限定歸屬、排除及隔離，細項不加總。

- **典子 8**：[CP25](../optimization-duck-mallard-evidence-25.json) /details/0–2 分別為復興目標、日常練習及激勵隊員。/crewEvidence/0–1 保留共同目標與車組堅持。/changes/0 的 focus 0.4 → 0.85 依排球情境。effort 0.85、hobby 0.95、enthusiasm 1 仍為候選。
- **優花里 3**：[CP24](../optimization-ankou-turtle-user-calibration-24.json) /characters/2/details 的 tank_interest 1、tank_knowledge 1、tank_role_skill 0.65、reconnaissance_initiative 0.95 可分別取證。Golden 5:0 不宜用興趣代替職責能力。
- **艾爾文及歷女組 12–15**：[CP13](../optimization-erwin-user-review-13.json) /character/proposedDetailed/0、2、3 分別保留個人知識、共享個人興趣、車組凝聚。[CP28](../optimization-hippo-shark-evidence-28.json) /details/0、2、5 分別為羅馬、戰國、幕末知識，/3 為日常典故。艾爾文 hobby 1、focus 0.7、enthusiasm 0.25，CP17 已區分直接情緒與一般外顯熱情。
- **西絹代、福田、玉田 48–50**：CP41 /holds/0 禁止從團隊成長推定個人成長。/details/2–3 分開西接納後輩與帶領改革，福田為代表性對象。/4–5 為福田觀察學習與質疑慣例，/6–7 的個人貢獻與團隊契機須保留混合歸屬。/9–10 為玉田學會節制及成長後保留信念。
- **美穗 0、艾莉卡 47**：[CP22](../optimization-ankou-turtle-evidence-22.json) /details/0–1、CP24 /characters/3 的戰術、同伴及資源運用不能單獨證明找到道路。[CP39](../optimization-kuromorimine-evidence-39.json) /holds/0、/details/0–1 區分傳統起點、繼承後找到道路與指揮發展。艾莉卡 own、path、change、growth 均為 1，避免同一弧光多次使用。

## 版本取證與風險

沿 Git 提交關係解析 42 份含 DB 的版本，排除 2 份無資料庫的診斷頁。比對 DB.traits、characters 的二元標籤與 fuzzy、questions 的題號及零起算選項、原文與完整 tags。座標相同不能證明題意延續。下列為變更點，完整版本見前次清冊。

|版本與路徑|Commit / Blob 前綴|九鍵變更|
|---|---|---|
|V11 index.html|3c41ce8 / 24560e2e|31 筆二元標籤，20 選項。Q25:0 美穗 [own,belong]、:2 艾莉卡 [own,change]、:3 知波單 [tradition,change]。|
|focus-v012.html|5b89e06 / 6a457da3|31 筆轉 fuzzy 0.8，早期存在標籤不能倒推 1。|
|V121 focus-v0121.html|d9d4472 / 4e1d04dc|新增 80 筆。Q25:0–3 改為 [path]、[effort]、[showcase]、[teamwork]。Q30:8、9 引入 enthusiasm、focus。|
|REC12 focus-v0140-recovery-12.html|dd763e3 / 86a11371|先前 V0126 新增 ID64 enthusiasm、V0138 新增 ID22 change，累計 113。恢復新增 14、改 31，成為 127。退出九鍵 Q17:0、17:1、23:2，加入 Q17:5、30:17、31:2。後者 [reserved,passion] → [reserved,hobby]。Q19:0、22:1、30:9 改寫。|
|PRE feature-v0140-04-integrated-preview-01.html|d0841d8 / 0975212d|Q8:0 [own] → [effort]，Q23:1 [chemistry,rival] → [own]，同時改寫。|
|NAR feature-v0140-04-narrative-candidate-01.html|03bf711 / 5ed416b9|Q2:3 [rival] → [growth]，新增 9 筆 growth。Q5:0 [change] → [reflection]、Q20:0 [recognition] → [effort]，兩題文字未變，其餘八鍵未同步改值。|
|gup-v0140-rc01.html|d53a781 / 5ec6bbad|23 項，136 筆角色資料。另有平行試作 feature-v0140-05-unique-bank-pilot-01.html（b35b279 / 852d7f24），20 項，分開看待。|
|gup-v0140-rc02.html|aabfc21 / d0c45496|Q11:3 改寫追隨前輩。Q26:0 [hobby,energy] → [hobby,enthusiasm]，:1 [hobby,free] → [hobby,easygoing]。|
|gup-v0140-rc03.html、rc04|1174f1e / 63375f85、b39b40f / bb498377|Q19:0 [hobby] → [hobby,enthusiasm]，新增 Q31:6 [hobby,skill]。兩版均 24 項，RC01–04 的九鍵角色資料一致。|

[個性定義](../checkpoint-v0140-01.json) /personality/definitions 已分開持續偏愛與行動當下的集中。[恢復批次](../checkpoint-v0140-03-export-recovery-01.json) /batches/0–1、[西與福田修訂](../checkpoint-v0140-03-export-recovery-02.json) /nishiFukuda/rows 和 [別名操作](../checkpoint-v0140-03-export-recovery-07.json) /changes 須連同 REC12 讀取。典子 effort 0.4 → 0.85，優花里 effort 0.4 → 0.65。早期 growth 字樣見 V0127 /characters/47/compositeDetails/0，當時未獨立計分。後續 [細分試作](../feature-v0140-04-core-fine-grained-pilot-01.json) /facets/growth、[修訂理由](../feature-v0140-04-narrative-integration-plan-02.json) /revision/reason 先於 NAR。

**R1** 未找到同鍵字典改名且值沿用的直接證據，另確認 tradition 解讀衝突。**R2** 兩項同文換鍵屬實，完整重評未知。**R3** 近似鍵共存、**R4** 同鍵多用途見五個問題。**R5** 團體與個人須按 CP13、25、41 分層。**R6** 早期逐人賦值理由部分缺漏。風險數不能當作錯誤數。保留 CP21 全場去重，含已跳過的選項，查 L4/conflicts 的 interest_enthusiasm、earned_payoff、own_path。

## 九鍵字典與候選統計

p 為個性、a 為故事弧光。下表每鍵原 ID 數與該鍵角色數相同。

|鍵|字典原文|首見資料庫|原 ID／人|基準繼承|歷史候選|淨變動|
|---|---|---|---|---|---|---|
|a/effort|默默累積努力，在關鍵時刻開花結果|V121|17|14|3|2|
|p/focus|專注投入|V121|31|26|5|5|
|p/enthusiasm|熱情洋溢|V121|27|22|5|2|
|p/hobby|興趣熱忱|V11|20|14|6|5|
|a/own|找到自己的道路|V11|6|5|1|1|
|a/path|突破既有框架，走出自己的道路|V121|9|8|1|1|
|a/tradition|突破慣例|V11|7|4|3|3|
|a/change|改變觀念|V11|13|8|5|5|
|a/growth|成長|NAR|14|4|10|10|

九鍵共 144 個 L2 原 ID、57 人。A 組 95 筆，B 組 49 筆。105 筆繼承基準、39 筆有歷史候選紀錄。與 RC04 相比，新增 8 筆、原有值淨變動 26 筆。144 筆均為 same_key，仍須遵守原限制。∅ 表示缺值，不能補 0。現行九鍵沒有明示 0。

### 候選修訂鏈

依 [CP49A 修訂鏈](../cp49/CP49A-CLOSE-index.json) 的 rows → 原 ID → chain 順序列出全部有事件的原 ID。相同值表示保留或再次記錄。來源按事件排列，原件的 basis、context 及限制優先。有效候選查 [CP49G](../cp49/CP49G-index.json) 的 rows 與 CP49G.permissions。


|原 ID|基準 → 歷史候選|原始操作座標|
|---|---|---|
|L2/1/a/effort|∅ → 0.8 → 0.35|`optimization-ankou-turtle-evidence-22.json#/changes/3`、`optimization-ankou-turtle-user-calibration-24.json#/characters/0/overrides/a/effort`|
|L2/2/a/effort|0.85 → 0.45|`optimization-ankou-turtle-user-calibration-24.json#/characters/1/overrides/a/effort`|
|L2/29/a/effort|1 → 1|`optimization-leopon-nekonya-evidence-20.json#/nekonya/candidateOverrides/a/effort`|
|L2/2/p/focus|0.9 → 0.95|`optimization-ankou-turtle-evidence-22.json#/changes/5`|
|L2/8/p/focus|0.4 → 0.85|`optimization-duck-mallard-evidence-25.json#/changes/0`|
|L2/35/p/focus|1 → 0.65|`optimization-st-gloriana-evidence-31.json#/overrides/5`|
|L2/38/p/focus|1 → 0.85|`optimization-saunders-evidence-33.json#/overrides/1/p/focus`|
|L2/55/p/focus|1 → 0.85|`optimization-continuation-evidence-43.json#/characters/3/changes/p/focus`|
|L2/13/p/enthusiasm|0.4 → 0.4 → 0.4 → 0.25|`optimization-erwin-user-review-13.json#/character/proposedExisting/enthusiasm`、`optimization-all-character-audit-15.json#/changes/13`、`optimization-salience-handoff-17.json#/erwin/pendingCandidateOverrides/enthusiasm`|
|L2/42/p/enthusiasm|1 → 1|`optimization-anzio-evidence-36.json#/retained/42/p/enthusiasm`|
|L2/48/p/enthusiasm|0.7 → 0.95 → 0.7|`optimization-chihatan-evidence-41.json#/overrides/1`、`optimization-chihatan-calibration-42.json#/overrides/1`|
|L2/56/p/enthusiasm|0.4 → 0.4|`optimization-university-evidence-44.json#/characters/0/changes/p/enthusiasm`|
|L2/59/p/enthusiasm|0.7 → 0.6|`optimization-university-evidence-44.json#/characters/3/changes/p/enthusiasm`|
|L2/12/p/hobby|0.85 → 1 → 1|`optimization-all-character-audit-15.json#/changes/7`、`optimization-hippo-shark-evidence-28.json#/overrides/0/p/hobby`|
|L2/13/p/hobby|0.85 → 1 → 1 → 1 → 1|`optimization-trait-granularity-12.json#/erwin/proposed/hobby`、`optimization-erwin-user-review-13.json#/character/proposedExisting/hobby`、`optimization-all-character-audit-15.json#/changes/8`、`optimization-salience-handoff-17.json#/erwin/pendingCandidateOverrides/hobby`|
|L2/14/p/hobby|0.95 → 1|`optimization-hippo-shark-evidence-28.json#/overrides/1/p/hobby`|
|L2/15/p/hobby|0.85 → 1 → 1|`optimization-all-character-audit-15.json#/changes/9`、`optimization-hippo-shark-evidence-28.json#/overrides/2/p/hobby`|
|L2/56/p/hobby|1 → 1|`optimization-university-evidence-44.json#/characters/0/changes/p/hobby`|
|L2/60/p/hobby|0.9 → 0.85|`optimization-bc-freedom-evidence-45.json#/characters/0/changes/p/hobby`|
|L2/52/a/own|0.8 → 0.25|`optimization-continuation-evidence-43.json#/characters/0/changes/a/own`|
|L2/46/a/path|0.7 → 0.35|`optimization-kuromorimine-evidence-39.json#/overrides/5`|
|L2/46/a/tradition|∅ → 0.95|`optimization-maho-koume-calibration-40.json#/overrides/1`|
|L2/49/a/tradition|1 → 0.4|`optimization-chihatan-evidence-41.json#/overrides/10`|
|L2/50/a/tradition|∅ → 0.9|`optimization-chihatan-evidence-41.json#/overrides/15`|
|L2/22/a/change|0.65 → 0.85 → 0.5|`optimization-duck-mallard-evidence-25.json#/changes/5`、`optimization-duck-mallard-salience-26.json#/overrides/4`|
|L2/39/a/change|0.8 → 0.35|`optimization-saunders-evidence-33.json#/overrides/2/a/change`|
|L2/47/a/change|0.95 → 1|`optimization-kuromorimine-evidence-39.json#/overrides/0`|
|L2/61/a/change|0.8 → 0.6|`optimization-bc-freedom-evidence-45.json#/characters/1/changes/a/change`|
|L2/62/a/change|0.8 → 0.6|`optimization-bc-freedom-evidence-45.json#/characters/2/changes/a/change`|
|L2/10/a/growth|∅ → 0.8 → 0.45|`optimization-duck-mallard-evidence-25.json#/changes/2`、`optimization-duck-mallard-salience-26.json#/overrides/0`|
|L2/29/a/growth|0.9 → 1|`optimization-leopon-nekonya-evidence-20.json#/nekonya/candidateOverrides/a/growth`|
|L2/36/a/growth|∅ → 0.75 → 0.55|`optimization-st-gloriana-evidence-31.json#/overrides/7`、`optimization-assam-rosehip-calibration-32.json#/rosehip/overrides/0`|
|L2/47/a/growth|∅ → 1|`optimization-kuromorimine-evidence-39.json#/overrides/1`|
|L2/48/a/growth|0.85 → 0.95|`optimization-chihatan-evidence-41.json#/overrides/3`|
|L2/49/a/growth|0.9 → 1|`optimization-chihatan-evidence-41.json#/overrides/7`|
|L2/50/a/growth|∅ → 0.8|`optimization-chihatan-evidence-41.json#/overrides/13`|
|L2/51/a/growth|∅ → 0.45|`optimization-chihatan-evidence-41.json#/overrides/18`|
|L2/61/a/growth|0.65 → 0.55|`optimization-bc-freedom-evidence-45.json#/characters/1/changes/a/growth`|
|L2/62/a/growth|0.65 → 0.55|`optimization-bc-freedom-evidence-45.json#/characters/2/changes/a/growth`|

## RC04 與 Golden 的不同統計口徑

[CP50-01 索引](CP50-01-index.json) 的 rc04/options 按完整 tags 精確命中，以題號及零起算選項位置去重。A 組 16 項、B 組 8 項，交集 0、聯集 24，占 190 項的 12.63%。末欄只列 golden/rows 中 rc04.id 直接指到該位置的 7 個 Golden ID，共 6 個代理位置。空白不排除其他歷史關聯。


|RC04|維度|選項原文|完整 tags|Golden 直接對應|
|---|---|---|---|---|
|0:2|p|興致勃勃地翻開筆記討論剛才的比賽。|hobby, energy||
|2:0|a|終於找到屬於自己的道路。|own||
|2:3|a|一路累積經驗，逐漸成為更成熟可靠的角色。|growth||
|6:0|p|熱情分享自己熟悉的知識。|hobby, energy||
|8:0|a|為了勝任新職務，私下反覆練習。|effort||
|8:1|a|在尊重傳統的同時找到新可能。|tradition||
|11:3|a|一直追隨自己憧憬的人，最後找到屬於自己的道路。|own|3:2|
|17:5|a|先前累積的練習，終於在重要時刻得到成果。|effort||
|19:0|p|興致勃勃地向夥伴分享自己喜愛的事物與知識。|hobby, enthusiasm||
|20:0|a|不被理解卻仍努力。|effort||
|20:1|a|願意承認自己需要改變。|change|3:5|
|20:3|a|逐漸找到自己的方向。|own||
|22:1|p|談起自己喜愛的事物時特別有精神。|hobby||
|23:1|a|一個人終於有機會按照自己的想法安排假日。|own||
|25:0|a|突破既有框架，走出自己的道路|path||
|25:1|a|默默累積努力，在關鍵時刻開花結果|effort||
|26:0|p|在戰車博物館裡，她興奮地向你介紹各種戰車的歷史與細節。|hobby, enthusiasm|2:5, 9:0|
|26:1|p|一起在街上閒逛，偶爾聊聊彼此感興趣的歷史話題。|hobby, easygoing|9:1|
|27:1|p|談起喜歡的事物，表情語氣格外生動。|hobby, energy|10:1|
|30:8|p|熱情洋溢|enthusiasm||
|30:9|p|做事專注|focus||
|30:17|p|對喜愛的事物充滿熱忱|hobby||
|31:2|p|平時沉默，談起興趣卻很投入|reserved, hobby||
|31:6|p|平時熱衷於自己的興趣，重要任務中卻展現令人信賴的專業能力。|hobby, skill|5:0|

### 歷史 Golden 標籤

[早期審查](../optimization-golden-mapping-audit-01.json) 的 rows 按維度前綴後的完整鍵匹配。A 組 9 項、B 組 5 項，9:3 同時命中，聯集 13。另列 3:4 供跨組參考，不計入 13。歷史標籤、現行查閱代理及正式語意等價須分開看。


|Golden|原文|歷史 tags|現行代理|索引企劃狀態|
|---|---|---|---|---|
|1:1|在戰車裡興致勃勃地分享自己的軍事知識。|p:hobby, p:enthusiasm|無|approved_no_new_core_option|
|1:3|從其他學校的戰術獲得啟發，重新思考自己的戰法。|a:reflection, a:growth|24:3|pending_rino|
|2:1|歷女組聚在一起時，自然而然地用歷史典故與同好交流。|p:hobby, a:chemistry|23:0|pending_rino|
|2:5|遇到自己喜歡的戰車時，完全藏不住興奮的心情。|p:hobby, p:enthusiasm|26:0|pending_rino|
|3:2|一直追隨著自己憧憬的前輩，最後找到了屬於自己的道路。|a:own, a:path|11:3|pending_rino|
|3:3|身為資歷尚淺的後輩，透過觀察與思考，逐漸改變整個團隊的作風。|a:growth, a:reflection|5:0|pending_rino|
|3:4|即使面對廢校危機與強大的對手，仍然保持原有的樂觀與個人風格。|a:resilience, p:individual|14:3|pending_rino|
|3:5|曾經想要遠離戰車道，卻因為新的朋友與經歷，重新發現其中的樂趣。|a:change, a:belong|20:1|pending_rino|
|5:0|平時總是興高采烈地談論自己的興趣，但遇到重要任務時，卻能展現令人信賴的專業能力。|p:hobby, p:skill|31:6|pending_rino|
|7:0|看到她與同好聊得十分開心，自己也會不自覺地露出笑容。|p:hobby, a:chemistry|23:0|pending_rino|
|9:0|在戰車博物館裡，她興奮地向你介紹各種戰車的歷史與細節。|p:hobby, p:enthusiasm|26:0|pending_rino|
|9:1|一起在街上閒逛，偶爾聊聊彼此感興趣的歷史話題。|p:hobby, p:easygoing|26:1|pending_rino|
|9:3|和她一起練習戰車道，偶爾聽見她談起自己對未來的想法。|p:focus, a:own|26:3|pending_rino|
|10:1|談起自己喜歡的事物時，表情與語氣都變得格外生動。|p:hobby, p:enthusiasm|27:1|pending_rino|

## 驗收與交接界線

原調查 **10 PASS、0 FAIL、2 UNKNOWN**。A 基準與工作樹、B 前次成果、C 定義、D 選項、E 候選鏈、F 原子證據、G 風險分類、H RC04、I Golden、L 唯讀限制均 PASS。J 早期逐筆賦值理由、K 換鍵時完整重評均 UNKNOWN。未重跑工程回歸，無獨立企劃驗收結論。

原調查前後 main 同核准基準，本地 cp50/intent-index HEAD 6581dbe55d665ecceacde73c2d7caed71b4b79ed 乾淨，PR #25 已合併，開放 PR 0。原調查唯讀，15:04:41–15:08:59 UTC 約 4 分 18 秒，不含報告編排。資料庫解析失敗 0，Golden 字串鍵查詢修正 1 次，專案返工 0，AI 額度 UNKNOWN。

後續製作人要求 GitHub 工程報告，僅獨立分支新增本文，重新由固定索引產出表格。送交識別以本文件固定 Commit 和 Blob 為準，不開合併 PR。V2.1 七項入口靜態核對完成，未執行跨對話 HAT。R06、27 項永久限制及所有凍結維持，CP48、CP49、MGMT-V21 不重開。請理乃只回報可繼承項、需另判讀項及證據缺口。未採值、未改映射或計分、未結案 CP50-01、未啟動 CP50-02。
