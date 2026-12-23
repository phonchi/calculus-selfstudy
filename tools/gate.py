#!/usr/bin/env python3
"""審稿用：gate.py <頁> <輸出資料夾>：互動元件拼圖＋橫幅，並列出每題最後幾步。"""
import glob, pathlib, re, sys
from PIL import Image
p, o = sys.argv[1], pathlib.Path(sys.argv[2]); R = pathlib.Path(__file__).resolve().parent.parent
W = [Image.open(f).convert('RGB') for f in sorted(glob.glob(str(R/f'tools/test-runs/shots/{p}-w-{p}_*.png')))]
W = [w.resize((760, w.height*760//w.width)) for w in W]; h = [max(w.height for w in W[i:i+3]) for i in range(0, len(W), 3)]; M = Image.new('RGB', (2280, sum(h)), 'white')
for i, w in enumerate(W): M.paste(w, (i % 3*760, sum(h[:i//3])))
M.save(o/f'{p}-w.png'); Image.open(R/f'tools/test-runs/shots/{p}-1440-00.png').crop((0, 0, 1440, 460)).resize((960, 306)).save(o/f'{p}-h.png')
t = (R/f'content/{p}.md').read_text()
for m in re.finditer(r'^:{3,}(example|exam) (.+?)\n(.*?)^:{3,}\n', t, re.M | re.S):
    s = m[3].split('== ')[1:]; st = [l for l in (s[0] if s else '').split('\n') if l.startswith('- ')]
    print(f'## {m[2]}  [{len(st)}步/{len(s)}頁]'); q = re.sub(r'<figure.*?</figure>', '〔圖〕', m[3].split('== ')[0], flags=re.S).strip().replace('\n', ' '); print('  題', q[:260]) if q else None
    for l in st[-3:]: print('  ', l[:230])
