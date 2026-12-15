# GUP 最推角色測驗｜CP47 結構整合與新對話交接

- 日期：2026-12-16（台灣時間）
- Repository： https://github.com/turnayou-alive/gup-character-quiz
- 本文件性質：使用者已認可的五層架構、遷移計畫與驗收規格；不是已生成的矩陣。
- 最後已確認的角色考據遠端復原點：CP46，`ad7e20c6f2f92c10776a4329e5ded967c0596d52`。
- GitHub 寫入診斷：`e036b2a84238b2c8780a5450634d16d740eb3032`，`github-write-test.md` 已遠端回讀成功。此對話曾遭拒絕特定寫入工具路徑；不得重試該遭拒路徑或繞過。新對話可依當時工具授權狀態正常請求寫入，須以實際回讀確認。
- RC04 基準：`gup-v0140-rc04.html`，最近回讀 blob `bb49837789620368abc8b684e3abbc1b06990bcd`；初建 commit `b39b40fc4a105901eaab7401c26e1d436556326c`。現有 65 個唯一角色 ID、1312 筆 fuzzy 隸屬度已實際解析確認。正式版 V0.13.12 不動；RC04 保留。
- CP47 本文件提交狀態須以 GitHub 查詢為準，不因本地文件存在而宣稱已 push。

## 1. 產品與協作原則

獨立 HTML 可分享、不需 token，找出玩家最喜歡的角色，不是人格配對。角色範圍沿用現有 65 人（TV、劇場版、OVA、最終章；漫畫獨有證據不採計）。現有鯊魚隊只有阿銀，其他四人屬待決 roster 缺口，不擅自擴充。外型 v、個性 p、角色弧光 a 同等基礎權重，開場偏好調整；最多八道有效鑑別題，原先 8–10 題總體驗與開場、延伸題的計數待實作時核對。多選最多選項一半；關係題不在核心；取消具名候選 C 題。結果 TOP1–5、6–10 候補、2–5 意外推薦；三維度各有具體理由，無支持則誠實標記。接受接近排名與自然重玩變動，不針對使用者本命調參。高資訊密度情境喚起記憶，避免重問相似偏好。助手主動考據與校正，只在重要不確定處詢問使用者，不要求逐人填表。

凍結 rank / affinity / exposure / pick 既有公式，直到資料與 UX 驗證；未來展示去重 guard 屬題目資格控制，與計分分離，任何改動需明確標示。先整合，再橫向校正，最後題庫映射與 QA。不得把未驗證的來源或候選數值當官方事實。

## 2. 已認可的五層架構

| 層 | 內容 | 主要欄位建議 |
|---|---|---|
| L1 Baseline | 完整不可變 RC04 基準 | blob、版本、原始角色與 fuzzy、題庫快照 |
| L2 Trait Values | 最新候選特徵及修正歷史 | characterId、dimension、tag、baselineValue、candidateValue、state、history[] |
| L3 Atomic Details | 原子魅力、證據、範圍 | detailId、characterId/crewIds、dimension（未定則 null）、value、scope、evidence、source、uncertainty、scoring:false |
| L4 Intent Mapping | 選項語意及觸發/排除規則 | intentId、optionRefs、allowedTraits、activation、exclusion、conflicts、status |
| L5 Result Evidence | 選擇與角色具體證據的連結 | characterId、intentId、dimension、detailRefs、reasonText、status |

欄位為建議規格，尚未實作或凍結 schema。每層保留來源 checkpoint、原欄位路徑、原始內容或可定位引用。來源管理非第六計分層。原子證據不能自動獨立加分、不能因為同義特徵多而占優；L4 日後精確選擇映射，L5 不可僅複述玩家選項而冒充角色事實。保留未知、明確不符合（零分）、撤回、待審、已接受的差異。

## 3. 遠端來源清單與範圍

以下為本階段實際回讀過結構的 33 份檔案（CP11–46，缺 19、23、35）；不等於已完整遷移內容或查證每項動畫證據。CP11 抽查七位軍裝數值已反映於當前 RC04，需完整檢查 23 筆而非再盲目覆寫。CP12 以前的舊版本視作題庫/回歸參考；如有未反映的有效決策另列缺漏，不直接套用。新對話以 GitHub 原始 JSON 為準重新讀取內容，不能僅依本摘要猜測。

| CP | 檔名 | 用途 |
|---|---|---|
|11|optimization-rc04-user-qa-11.json|軍裝23項、QA，基準驗證|
|12|optimization-trait-granularity-12.json|原子拆分、艾爾文|
|13|optimization-erwin-user-review-13.json|艾爾文使用者證據|
|14|optimization-history-team-review-14.json|艾爾文戰術、凱薩|
|15|optimization-all-character-audit-15.json|65人盤點、22變更、13細項|
|16|optimization-shared-trait-evidence-policy-16.json|共享特徵政策|
|17|optimization-salience-handoff-17.json|評價尺度、艾爾文最新候選|
|18|optimization-rabbit-anteater-evidence-18.json|兔兔、食蟻獸|
|20|optimization-leopon-nekonya-evidence-20.json|汽車部、貓喵，恢復19|
|21|optimization-session-semantic-guard-21.json|全場語意去重|
|22|optimization-ankou-turtle-evidence-22.json|鮟鱇魚、烏龜|
|24|optimization-ankou-turtle-user-calibration-24.json|覆蓋22部分、恢復23柚子|
|25|optimization-duck-mallard-evidence-25.json|鴨鴨、風紀|
|26|optimization-duck-mallard-salience-26.json|覆蓋25部分|
|27|optimization-session-handoff-27.json|交接、缺漏與政策|
|28|optimization-hippo-shark-evidence-28.json|歷女、阿銀、roster缺口|
|29|optimization-saemon-ogin-calibration-29.json|左衛門佐、阿銀|
|30|optimization-giri-intent-30.json|義氣獨立語意|
|31|optimization-st-gloriana-evidence-31.json|聖葛羅莉安娜|
|32|optimization-assam-rosehip-calibration-32.json|阿薩姆數據、玫瑰果|
|33|optimization-saunders-evidence-33.json|桑達斯|
|34|optimization-comic-setback-intent-34.json|自信受挫|
|36|optimization-anzio-evidence-36.json|安齊奧、恢復35措辭|
|37|optimization-anzio-crew-calibration-37.json|撤回義氣、日常互動|
|38|optimization-pravda-evidence-38.json|真理、母性映射|
|39|optimization-kuromorimine-evidence-39.json|黑森峰、成長|
|40|optimization-maho-koume-calibration-40.json|真穗、小梅|
|41|optimization-chihatan-evidence-41.json|知波單|
|42|optimization-chihatan-calibration-42.json|知波單級距校正|
|43|optimization-continuation-evidence-43.json|繼續、細見映射|
|44|optimization-university-evidence-44.json|大學選拔、專業高光|
|45|optimization-bc-freedom-evidence-45.json|BC、百慕達校正|
|46|optimization-bc-freedom-calibration-46.json|瑪麗身體能力、拌嘴限制|

CP19、23、35 原件歷史缺漏，核心內容分別由20、24、36恢復；不捏造原檔。文件內 `local candidate` / `not pushed` 等歷史狀態是撰寫當時的文字，不代表現在遠端不存在。

## 4. CP48 實作：遷移與衝突檢查

1. 固定遠端 ref，讀取 RC04 完整 HTML，從 `const DB=` 到 `;\nconst D=` 解析 JSON，驗證 65 IDs、1312 fuzzy memberships、32 questions。原始資料完整保留；可將 baseline snapshot、source manifest 與候選資料分檔。每個來源記錄 path、blob sha、CP、來源欄位及讀取結果。
2. 分批取得 33 份 JSON 原文，避免工具單次呼叫上限。若可使用 Codex 或本地 checkout，優先採用可重現的本地腳本；不要假定聊天工具回傳值會自動成為本地檔案。不得以摘要替代原始 JSON。保存未處理欄位的清單。
3. 實作明確 adapter：`changes`/`overrides` 平面記錄（d、t/tag）、巢狀 p/v/a、`characters.changes`/`characters.overrides`；處理 `erwin`、`nekonya`、`leopon`、`yuzuRecovery`、`ogin`、`rosehip`、`assam`、`prior_user_calibration` 等特殊結構。讀取原件後逐一確認，不假設相同形狀。`details`/`atomic_details`/`detailOverrides`、`crewEvidence` 等轉入 L3；`holds`/`review`/`rows` 多為盤點或待審，不能當新 patch；`options`/`acceptedOptions`/`mappingRules`/`constraints` 轉 L4；具體證據與原因轉 L5 候選。保留原始 unknown fields，報告未映射項。
4. 基準與早期盤點只讀；有效修正依 CP 時序及明確後續使用者決策覆蓋。每次寫入保留舊值、歷史來源、理由；檢查 old/previous 與當前值不一致並列衝突。未設定不等於零分；null 依明確操作判斷是未定、撤回或取代；撤回 CP45 通用 chemistry 不代表自動恢復為可用通用映射。待審值不默認啟用。原子特徵不得自動轉 generic trait；同義別名保留關聯而非重複計分。
5. 生成 65 人候選矩陣與可讀排序檢視，另存來源、覆寫/缺漏報告、可重現腳本及測試。維持原始 RC04 不變。所有 33 檔的處理結果逐檔列出（applied/metadata-only/recovered/hold 等）；原始 1312 筆可回溯，候選總數由程式計算，不預先宣稱。未合併、未裁定、來源不明均列清單。
6. 驗收：65 ID 唯一、無越界值/孤兒 ID、原始基準可還原、相同輸入生成相同輸出、每筆更新可追溯、未裁定不被默默套用、團體與個人分離、L3 不額外計分、正式 HTML/公式未變。通過才提交 CP48；若中途產出有價值，另開小 checkpoint，不需等全部完成。

### 必測回歸案例（數值仍屬候選）

- 艾爾文 CP17：loyal .30、enthusiasm .25、resilience .15、v bookish .05、hobby/individual 1、skill/showcase .90、teamwork .85；歷史興趣與書卷外觀不同。使用者觀察其下令「安齊奧直傳馬卡羅尼作戰 Zwei」；發明者與傳授路徑未定。
- 柚子 CP24：低調行政貢獻，不直接給天賦/高光；優花里知識高不等於操作高光；沙織、華的職能與個人努力分開；美穗資源戰術與犧牲分開。
- 福田 CP41 .90 showcase → CP42 .75；growth 1；玉田 .85→.70；西絹代 energy .95→.65、enthusiasm .95→.70，禮儀 1；細見禮貌 .65、近代復古美感 .95 取代古典美感，不只合併優雅。
- 真理：諾娜/庫拉拉母性 .95、一般照顧 .40；共用母性選項（包括中嶋），不新增按照顧對象拆題。
- 安齊奧 CP37 撤回 GIRI .80，未設定非 0；「ノリと勢いとパスタ」不是義氣。阿銀 GIRI 1 候選，與忠誠、犧牲、感恩區別；小梅感恩 .95，GIRI 未設定。
- 真穗 reveal .85→.35，支持妹妹不等於通用母性；艾莉卡走出自我道路與繼承傳統的起點不同。
- 百慕達三人：v mature .95、older_sister_appearance .95 同一魅力不得雙計；疼愛愛里壽 .95；母性 .60 候選；偏好嬌小物件 .85 僅假設不計分；general caretaking 未定。
- 瑪麗：physical ability、body control/balance、graceful movement .95；reveal .65 暫維持；身體能力不等於運動外型、不推定芭蕾興趣。安藤、押田 CP46 撤回通用 chemistry 1，只有拌嘴型日常互動可精確觸發 bickering_chemistry 1。
- 貓喵最終章第五話救援：個人 MVP，運動能力與纖細外型區別；直美射擊、米科駕駛與亞紀一人包辦砲塔工作須有可識別的具體理由，不因車組共同成績給所有人同一個人高光。

## 5. CP49 橫向校正

統一採 CP17 尺度：.95–1 招牌；.80–.94 強烈鮮明；.55–.79 有支持的次要（CP42 高光細分 .70–.79 為明確貢獻）；.25–.54 一般；.10–.24 偶發；.00–.09 明確不符合；未知未設定。依原作展演、個人歸屬、觀眾辨識性校正，不設配額、不整體壓縮、不新增觀眾認知權重。先列排序與證據再修改，區分 skill/talent/showcase、knowledge、energy/enthusiasm、maternal/caretaking/doting、禮貌、成熟外觀、成長與團體成長、忠誠/犧牲/義氣/感恩、身體能力/外觀、個人與團體日常。保留阿薩姆數據分析、細見復古美感等必映射要求；不為單角色硬加題。對重要不確定來源直接核實，尤其先前只看摘要或使用者觀察的場景；不用未驗證引文或虛構來源。使用者只需裁定關鍵疑義。

## 6. CP50 題庫映射及推薦理由

L4 先完成原子意圖對應，L5 由玩家實際選擇觸發。共同興趣（歷女）、歡樂日常（安齊奧）、拌嘴（安藤押田）、常識人反應（亞紀等）、賽後敵手友情分開。母性共用選項不按對象拆。軍裝要鎖定個人化軍服魅力，不因學校制服普遍存在而匹配。CP21 五組候選語意衝突 17 個選項（interest_enthusiasm 7、own_path 4、earned_payoff 2、hidden_side 2、skill_highlight 2）；逐對確認，不把整組當必然等義。全場追蹤所有已展示選項（未選、跳過亦計），同題及跨題不得近義重問；替代措辭可留題庫但同場互斥；不能為湊題數放寬。記錄映射覆蓋率、語意衝突、無足夠證據的理由，不能把候選原子證據直接加到現有計分公式。回讀 CP21、30、32、34、36、38、43–46 等原件確認各項具體要求。

## 7. CP51 RC05 候選與 QA

獨立檔名，保留 RC04/正式版。測試所有開場偏好、跳過、多選上限、晚段兩道動態鑑別、無可用題目 fallback、最多8有效鑑別題、完整結果頁與分享。保留固定路徑回歸與實際瀏覽器互動測試，重播 RC04 QA（若本地檔可取得）；分析滿意度、答題時間與題目負擔，不以時間越短越好。缺失 trait fallback .15 可能高於已知低值是待測風險，不能暗改公式。角色排名不以使用者本命作唯一正確答案。記錄差異、缺漏、所有測試方法與實際結果。

## 8. 存檔與交接制度

CP47 = 已認可架構/遷移設計；CP48 = 實作矩陣與測試；CP49 = 橫向校正；CP50 = 映射與理由；CP51 = RC05 QA。編號可按實際工作拆分。每個有意義的設計、實作或驗證節點即保存，不等整階段結束。GitHub 正常寫入必須依授權；回讀 commit SHA、blob SHA 或內容比對，確認只修改預期檔案。無法寫入則先保存實體檔案供手動上傳，誠實標記未提交，勿重試已拒絕的工具路徑。對話接近上限前主動交接。美術資產另線，65人插畫與審核網頁不混入本階段數據遷移。

## 9. 新對話開工指令

請讀取本 CP47 文件與 GitHub 專案 `turnayou-alive/gup-character-quiz`，核對最新 main、CP47 是否存在及 CP46 安全復原點。以原始 JSON 為準，採五層架構，直接進行 CP48 資料遷移實作；不要再只做結構摘要。先生成來源 manifest 與明確 adapter、65人候選矩陣及衝突報告，分批處理工具上限。不得宣稱未實作或未驗證的成果已完成。重要成果立即 commit/push 並回讀驗證；保留 RC04 與正式版，計分公式凍結。若 GitHub 寫入需授權請正常提出；失敗則保存本地備份、報告實際錯誤。Panzer Vor!
