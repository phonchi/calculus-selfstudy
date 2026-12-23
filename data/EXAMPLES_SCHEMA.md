# data/examples/<deck>.json
一份講義一個檔。陣列，依頁序：
{"kind":"example|definition|theorem","sec":"13.4","n":"3","title":"Using a differential as an approximation","page":71,"pages":[71,72],"statement":"題目全文（英文原文，公式用 LaTeX 行內 $...$，忠實轉錄，不改寫）","parts":3,"answer":"講義有寫就轉錄；空白就寫 null","fig":"該題附圖的一句描述或 null","note":"講義的疑似筆誤或特別說明，或 null"}
- sec 用課本節號（Larson 12e），不是投影片目錄流水號。
- n 是講義上印的編號；例題編號每節重新起算，會跳號，照印的寫。
- 一題跨多頁（題目頁＋空白作答頁＋圖）全部列進 pages。
- 不要把內文「see Example 7」的引用當成一題。
