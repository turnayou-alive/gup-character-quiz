# CP49A-03｜最新裁定與候選核對

2026-12-17 UTC。工程複驗完成，等理乃判讀。採值、派工、正式映射均為零。**先看 C 的 8 列，再看 E 的證據界線。沒有查到明確相反的有效數值命令。**

## 交付與範圍

依 [工單](CP49A-03.md)、[V2 入口](../AGENTS.md)、[裁定](../DECISION_LOG.md) 及製作人本輪授權執行。啟動 HAT 七項 PASS，限資訊恢復。PR #16 已合併，原核准點 `9328926f5a1dfeec3d44fdd501f8d415ef5b57c1` 至 main `9e9bd6cd3ee0882a901218e96184c8f8179b9a31` 只增加工單，Blob `433fc0aa054e0b9acfba8ac32060131647c32b9e`。啟動與送審前未見開放 PR。

分支 `cp49a/latest-reconciliation`，實作 `fc292683cc1c87a3c146a35684f97eda8eb9ed3c`。[單一 PR](https://github.com/turnayou-alive/gup-character-quiz/pulls?q=is%3Apr+head%3Acp49a%2Flatest-reconciliation) 以分支查閱，最終 head 及回讀結果記於 PR 說明。合併另核。

只新增本報告、[有效表](CP49A-03-effective.csv)、[追溯索引](CP49A-03-reconciliation.json)、[產生器](reconcile_latest.py)、[測試](test_reconcile_latest.py)。未改既有檔，包括 HTML、計分、矩陣、台帳、覆層與提案。未啟動 CP49B–G 或 CP50。

## 如何讀取

以 CSV 的 id 查 JSON rows。65 人，1,363 個 L2 鍵、275 筆歷史 L3、6 筆未賦值補充及 3 筆獨立提案，共 1,647 列。群體提案只列一次。分組按查閱列互斥統計，與歷史工單及事件數無關。

|類|列數|判讀|
|---|---:|---|
|A|1,572|1,102 筆沿用基準、470 筆現行候選。僅表示繼承正確，未補作原作查證或正式核准。|
|B|43|32 筆有後繼的歷史 L3、1 筆古典美取代關聯、10 筆撤回（兩層各 5）。均不可比較。|
|C|8|方向可辨，數值待整合。只有米卡既有高光保留原參考值。|
|D|0|未發現直接抵觸明確保留值、隔離指示或已核定歸屬的紀錄。測試以虛擬錯值驗證攔截。|
|E|24|15 筆未知、3 筆假設、3 筆米卡補充、1 筆指揮提案、2 筆偵察相關保守隔離。|

只讀 effective，並服從 comparison、scope、targets、limitation、rules。scope_review 不可直接當個人值。recorded 保留歷史現貌，空值不補零。proposedValue 共 9 筆，均為企劃助手提案，全部 effective 空白。absoluteAbility、relativeAbility、appealRepresentativeness 各自留空，遵守工單九項方向，不以密度補償、不設定總量或強制拉開同值。

chain 逐步列前值、值、操作、原文依據及文件指標。316 步 L2 中有 196 次替換、64 次保留、51 次新增、5 次撤回。舊值只留在鏈與基準，不單獨加入 B。例為優花里 p/skill 從空值經 0.90、0.95 至 0.65。CP22 原件 old 為空，實際前值為 0.90。原文自述另記 reportedPrevious。CP37 撤回的三筆 0.80 只有文字記載，未虛構前置原子。L3 依雙向取代鏈及明定 replaced_by，related_detail 不當等價。

source 以 JSON Pointer 回連 [02 索引](CP49A-02-index.json)，原始修訂見 chain.source，基準見 baselineSource，關係與證據限制見原列 review、uses。部分原件只列覆寫值及共用來源，basis 記明操作依據及缺欄，contextOnly 僅為脈絡，不能從共用清單還原作者逐值理由。decisionRefs 含 D-07 凍結依據，無逐值授權時僅標歷史紀錄或基準。阿銀 CP31 接受 CP30 候選仍不獨立計分。

## 給理乃的判讀清單

完整逐項見 groups.C、groups.D、groups.E 對應 rows 的 members、tag、question、decisionRefs 及 chain。下列比較排除是本表的保守處理，不改正式有效狀態。

- C 河西忍兩筆。CP15 /changes/2、/changes/3 以短氣為由降低沉著與冷靜至 0.40。CP25 /holds/0 與 [最新回饋](../cp48/producer-04.json) /decisions/1 要求溫和優先。請確認耐心、冷靜及沉著的分界。理由已受質疑，沒有相反核准值，暫不比較、不恢復高值、不推定成長。駕駛另論。
- C 米卡五筆。/decisions/0 的處事、哲學式發言、彈琴有明示方向。高光 0.90 僅要求向上複核。橡實掩護屬 52、53、54 車組，請分開判讀。E 的神秘個性、自我哲學、與亞紀互動和臨機指揮欠逐項強度方向或個人證明。琴聲聲納未核，與大吉嶺的言談意圖留待未來。
- C 百慕達一筆。/decisions/4 限對愛里壽的反差，0.45 未採。三人各六項保留條件已核。寵愛 0.95、母性候選 0.60 分開，不外推一般照顧或興趣。成熟與大姊姊外型不雙計。CP44 僅待核三人個別演出。
- E 安丘比。D-02 限制未核偵察，CP36 /sources/8 只支持動向判讀，/9 不採。原子與一般高光各 0.95 均保留原記錄，請核對一般高光有無其他獨立支持。玫瑰果 CP32 車組表現維持 mixed，不給個人駕駛功勞。
- E 其餘隔離沿用 03C。短氣、安曇時尚、艾爾文發明權維持未知。官方支持亦不自動賦值。柚子意外駕駛天賦撤回，保留駕駛技能。優花里知識、職務能力與高光分開。

## 全量複驗

重建 02 三件並比對，保留 01 十案例和 274 描述、94 已知、66 可能提示。固定歷史索引只取分組及來源，29 筆方向對應 20 個角色特徵組，212 筆修訂對應 197 組，逐鏈核回原件。角色 21 的 quirky_collecting 沿 CP15 歷史引用找到 CP18。正式狀態由可信 R05 重播 R06 共 159 事件，142 主項、1,588 子項及 27 項永久限制均繼承。限制按原有全域、主題及角色脈絡使用。未裁定庫存不派工。D-06 範圍已決，不重問。

在獨立 Git 副本放入實作四檔，根目錄執行下列 Bash。既有 22+6+8+8+8+8+9+11+10+7+8+11 共 116，加新增 9，共 125 通過、0 失敗。兩輪完整驗證各 10.201、9.869 秒。最後一輪兩種種子均與送審檔逐位元組一致，副本既有檔無差異。

```bash
set -eo pipefail
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d)
for seed in 17 51; do
  for format in csv json; do
    PYTHONHASHSEED=$seed python3 cp49/reconcile_latest.py "$format" > "$t/$seed.$format"
    cmp "$t/$seed.$format" cp49/CP49A-03-*."$format"
    sha256sum "$t/$seed.$format"
  done
done
for f in cp48/{build,test_audit,test_overlay,test_semantics,test_03b,test_03c,test_04}.py cp49/test_{ledger,effective,foundation,horizontal_pilot,horizontal_matrix,reconcile_latest}.py; do
  python3 "$f"
done
git diff --exit-code
```

CSV SHA-256 `5c4a162f76b89ce2087554770b6ad4f01bf314101b7cc80b4ca18aa752e893f2`
JSON SHA-256 `1382c7a51e1e62b4b4717220be67284ef6290d1e396fd3e95e50969783edf633`

09:10:55 UTC 啟動至 09:19:38 實作提交約 8 分 43 秒，送審時間另記 PR。開發期修正三次，分別處理 L3 無基準欄、跨期引用，以及新測試誤按 13 種 tag 計數的失敗，改按正式 20 組複核。另補原文脈絡後完整重驗。AI 額度未知。建議理乃確認 C/E 邊界後再由製作人決定是否合併。

PANZER VOR！
