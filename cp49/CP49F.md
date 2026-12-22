# CP49F｜定向證據研究與啟動工單

2026-12-22（台灣）。核准基準 610493491fe63ed907b1998b1b971c5a34409b50。V2.1 生效。狀態：製作人核准啟動研究；下列新處置為理乃建議，待必要企劃裁定，尚未派工工程。

## 授權原件
> 我核准 CP49F 最小製作方案，請依 V2.1 規範正式啟動，進行定向證據研究與必要企劃校正。已審定成果直接繼承，證據不足可保留隔離，不強制賦值。依逐次授權規範持久化必要工單，工程整合及 PR 合併依授權處理。維持正式產品凍結，不啟動 CP49G。PANZER VOR！

## 範圍與研究結果
以 CP49DE-CLOSE-index.json 的 evidence.routes 十筆、approvedExcluded 三筆及 restrictionsCP49F 六項為準。以下為2026-12-22實際讀取既有原件及公開文字來源的初步結論，未直接播放原作影片。

| 原ID | 處置建議與證據 |
|---|---|
| 14:/erwin/detailCandidates/tactical_innovation:13:tactical_innovation | 保留未知隔離。CP14及 https://w.atwiki.jp/aniwotawiki/pages/45034.html 與 https://ug-yuyujiteki.com/game/dreamtankmatchdx-combination.html/2 支持車組改良及艾爾文喊令線索，未證實個人發明。既有戰術運用不重審。 |
| 15:/details/5:7:student_council_coordination | 描述限定與會長協作，不賦值。https://girls-und-panzer.jp/chara/momo/ 官方支持默契輔佐，非普遍協調能力。 |
| 15:/details/7:10:short_temper | 官方 https://girls-und-panzer.jp/chara/shinobu/ 支持積極短氣描述，為既有CP15證據。維持溫和優先及既有 calm/composed 各0.75，不新增分數、不推定成長。 |
| 44:/characters/2/atomic_details/fashion_interest:58:fashion_interest | 保留未知隔離。https://girls-und-panzer-finale.jp/chara/azumi/ 支持中隊長及三人協作，無個人時尚興趣證據；商品插圖不採。 |
| 45:/prior_user_calibration/57/cute_small_things_preference:57:cute_small_things_preference | 假設不計分，維持隔離。 |
| 45:/prior_user_calibration/57/general_caretaking:57:general_caretaking | 未知，不推定母性。 |
| 45:/prior_user_calibration/58/cute_small_things_preference:58:cute_small_things_preference | 假設不計分，維持隔離。 |
| 45:/prior_user_calibration/58/general_caretaking:58:general_caretaking | 未知，不推定母性。 |
| 45:/prior_user_calibration/59/cute_small_things_preference:59:cute_small_things_preference | 假設不計分，維持隔離。 |
| 45:/prior_user_calibration/59/general_caretaking:59:general_caretaking | 未知，不推定母性。 |

三人共同證據：CP44/45 原件；https://gup-mottolovelove.jp/article-b4/ 官方2026-10-27第4話介紹證實共同宣傳與愛里壽來訪。https://figurekaitori.net/column/garupan-mottolovelove-2nd-review/ 二手觀後感述三人爭取與隊長遊玩，不能支持獨立興趣或一般照顧。個別演出未直接驗證，R06維持，既有特定對象關愛不重評。

## 三筆核准隔離
- 36:/details/1:40:reconnaissance_contribution：0.95不重審。https://www.anime-graffiti.com/20161008-gpm08/ 二手場景記錄支持安丘比個人回報敵方主力與自願提供GPS支援，卡爾帕喬亦有回報。https://rearguard.blog105.fc2.com/blog-entry-176.html 支持車組偵察。https://girls-und-panzer-finale.jp/chara/anchobi/ 官方證實隊長及三人乘CV33。仍非直接原作查驗，D-02、mixed及有效比較隔離維持。
- L2/40/a/showcase：0.90不重審。官方支持統率及受隊員愛戴，不等於獨立場景高光；不以未核偵察支撐。維持隔離。
- cp48/producer-04.json#/decisions/0/newProposals/0：米卡臨機戰術指揮0.90不重審。https://girls-und-panzer-finale.jp/chara/mika/ 官方支持隊長、車長及琴興趣；https://w.atwiki.jp/aniwotawiki/pages/39829.html 二手解讀稱琴聲傳遞指示，非聲納設定證明；https://ckworks.jp/blog/archives/2015/12/girlsundpanzer_garupan_movie_bare_memo_2.html 觀後感支持車組信任線索。保持mixed、隔離及琴聲聲納未核。

六跨列限制全部保留。現有27永久限制、R06、D-02/D-06不變。建議將已查證但不足的問題記為研究處置完成、證據仍不足（非事實結案或正式採用）；兩筆描述限定，其餘八筆未證實，三筆已核准仍隔離。新處置待製作人集中核定，不重審核准值。

## 後續工程方案（尚未授權執行）
重用 close_de.build()；新增 close_f.py、test_close_f.py、CP49F-index.json、CP49F-REPORT.md，依核准處置整合。原1647列、八筆DE裁定、G469及兩組三選鍵完整保留，三軸空值、採用/計分/映射/派工關閉；不得覆寫歷史或正式產品。管理只更新 PROJECT_STATUS.md，新增正式裁定才更新 DECISION_LOG.md。工程白名單與完整裁定待另核；單一PR，163既有測試加本輪測試、雙種子重建、回讀及雙軌報告。合併結案另核，不啟動G。預估工程5–15分鐘，非實測。
