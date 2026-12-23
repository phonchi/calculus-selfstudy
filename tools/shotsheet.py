#!/usr/bin/env python3
"""把某頁的分段截圖拼成幾張總覽：shotsheet.py <頁> <寬 1440|390> <輸出前綴> [-used] [欄]"""
import glob, pathlib, sys
from PIL import Image
R = pathlib.Path(__file__).resolve().parent/'test-runs/shots'; p, w, out = sys.argv[1:4]; t = '-used' if '-used' in sys.argv else ''
F = sorted(R.glob(f'{p}-{w}{t}-[0-9][0-9].png')); n = 3 if w == '1440' else 6; cw = 700 if w == '1440' else 340
for k in range(0, len(F), n):
    I = [Image.open(f).convert('RGB') for f in F[k:k+n]]; I = [i.crop((160, 0, 1280, i.height)) if w == '1440' else i for i in I]; I = [i.resize((cw, i.height*cw//i.width)) for i in I]
    M = Image.new('RGB', (cw*len(I), max(i.height for i in I)), 'white')
    for j, i in enumerate(I): M.paste(i, (j*cw, 0))
    M.save(f'{out}{k//n}.png'); print(f'{out}{k//n}.png', M.size)
