#!/usr/bin/env python3
"""講義頁總覽圖。sheet.py <png目錄> <out.png> <頁碼起> <頁碼迄> [欄]"""
import sys, glob, re
from PIL import Image, ImageDraw
d, out, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); cols = int((sys.argv[5:] + ['4'])[0])
F = {int(re.search(r'-(\d+)\.png$', f)[1]): f for f in glob.glob(d + '/p-*.png')}
I = [(n, Image.open(F[n]).convert('RGB')) for n in range(a, b + 1) if n in F]
w, h = I[0][1].size; M = Image.new('RGB', (cols * w, -(-len(I) // cols) * h), 'white')
for i, (n, im) in enumerate(I):
    ImageDraw.Draw(im).text((4, 2), str(n), fill='red', font_size=20); M.paste(im, (i % cols * w, i // cols * h))
M.save(out)
