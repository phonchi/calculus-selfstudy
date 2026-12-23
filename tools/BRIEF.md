# 交給撰稿代理的共同說明

專案在 `/home/phonchi/calculus-selfstudy`（微積分自學網站，靜態 HTML，已公開上線）。你負責**一頁**，從內容、互動、檢查做到全部通過。

## 先讀（依序）
1. `tools/AUTHORING.md`：規則、語法、檢查。每條都要遵守。
2. `content/limits.md` 與兩三個 `content/widgets/limits_*.html`、`checks/limits_check.py`、`checks/limits_widgets.js`：完成品的樣子與密度。
3. `tools/pages.json` 裡你那頁的 `secs`、`decks`；`data/examples/<講義>.json`（例題清冊，`year` 是歷年題，`worked`／`answer` 是講義解答）；`data/exams.json`（篩 `sec`）；`data/exam_notes.json`（考題註記，先查再寫）；`data/errata.md`（已知筆誤）。
4. 講義頁面圖在 `sources/png/<講義>/p-NNN.png`。**沒有收進清冊的公式框、策略框、圖要自己看頁面圖**，講義的觀念內容都要涵蓋到。同題在歷年講義（ee*、2024、2025 版）常印有完整解法，可對照。

## 內容要求
- 所有今年的講義例題都要放；清冊裡屬於本頁各節的歷年例題也要放。考古題每節挑到涵蓋所有題型（一頁約 10–18 題，重複題型不必全收，優先近年）。
- 每一題完整詳解，學生沒有老師也看得懂：每一步寫出式子與理由，不跳代數；最後真的驗算（代回、數值、另一種方法）。
- 讀者是機械／機電系大一。每節開頭用一個具體的工程情境說明為什麼要學，情境裡的物理要正確。
- 寫作直接、短句、口語但精確，不要宣傳語氣、不要空話、不要破折號串句。

## 限制
- 只能新增或修改你那頁的檔案：`content/<頁>.md`、`content/widgets/<頁>_*.html`、`content/hero/<頁>.svg` 與 `gen_<頁>.py`、`checks/<頁>_check.py`、`checks/<頁>_widgets.js`、`data/timecodes/<頁>.json`，以及 `tools/pages.json` 中你那頁的 `subtitle`／`formula`／`tint`（改之前重讀檔案，只動那幾個鍵）。共用工具（`tools/`、`style*.css`、`site*.js`）有問題就在回報裡說，不要改。
- 不讀取 `/home/phonchi/calculus_exam`，不要掃描整個家目錄。不 commit、不 push、不發布、不安裝套件、不再派子代理。
- 電腦與其他代理共用：同一時間最多跑一個瀏覽器檢查；暫存檔放 `tools/test-runs/<頁>/`；只停止自己啟動的程序。

## 完成條件（全部要實際跑過並看到通過）
```
.venv/bin/python tools/videos.py
.venv/bin/python tools/build.py <頁>
.venv/bin/python checks/<頁>_check.py      # SymPy 驗每題例題、考古題、quiz 正解與內文數字，1 分鐘內
node checks/<頁>_widgets.js                # 元件計算函式
.venv/bin/python tools/check.py <頁>
.venv/bin/python tools/coverage.py <頁>    # 今年例題不可漏
node tools/browser_check.js <頁>           # 1440／390
```
後五項互不相依，同時跑。再用 `tools/shotsheet.py` 拼圖並**親眼看過**桌面、手機與每個互動元件，修掉看不清楚、重疊、沒有高低感、標示錯誤的地方。例題影片時間點逐一抽影格確認。

## 回報（簡短，資料為主）
各檢查結果與統計列；涵蓋的例題與考古題編號；你發現的來源筆誤（頁碼、原文、正確值）；沒做到或沒把握的地方；共用工具的問題。
