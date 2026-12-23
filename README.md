# 微積分互動自學網站

國立中山大學微積分 1、2 的自學網站：<https://phonchi.github.io/calculus-selfstudy/>

每一頁包含課堂講義例題的逐步詳解、互動圖形、課堂錄影時間點、公開考古題詳解、測驗與詞彙卡。

- 課程網站：[微積分 1](https://phonchi.github.io/nsysu-calculus1/)、[微積分 2](https://phonchi.github.io/nsysu-calculus2/)
- 同系列：[演算法自學網站](https://phonchi.github.io/algorithm-selfstudy/)

## 修改內容

內容在 `content/<頁>.md`，互動元件在 `content/widgets/`。

```bash
python3 -m venv .venv && .venv/bin/pip install markdown-it-py mdit-py-plugins sympy
.venv/bin/python tools/build.py            # 建置全部，或加頁名只建一頁
.venv/bin/python tools/check.py            # 結構檢查
.venv/bin/python checks/limits_check.py    # 用 SymPy 驗算該頁
node tools/browser_check.js limits         # 需要 Chrome 與 puppeteer-core
```

寫作規則見 `tools/AUTHORING.md`，進度見 `PROGRESS.md`。
