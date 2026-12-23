#!/usr/bin/env python3
"""擷取影片影格並拼成總覽圖。frames.py <video.mp4> <out.png> <秒,秒,...> [欄數] [單格寬]"""
import sys, av
from PIL import Image, ImageDraw
v, out, ts = sys.argv[1], sys.argv[2], [float(t) for t in sys.argv[3].split(',')]
cols, w = int((sys.argv[4:] + ['2'])[0]), int((sys.argv[5:] + ['900'])[0])
ims = []
with av.open(v) as c:
    s = c.streams.video[0]
    for t in ts:
        c.seek(int(t / s.time_base), stream=s)
        for f in c.decode(s):
            if f.time >= t - .05: break
        im = f.to_image(); im = im.resize((w, im.height * w // im.width))
        ImageDraw.Draw(im).text((8, 8), f'{int(t)//60}:{int(t)%60:02d}', fill='red', font_size=30); ims.append(im)
h = ims[0].height; M = Image.new('RGB', (cols * w, -(-len(ims) // cols) * h))
for i, im in enumerate(ims): M.paste(im, (i % cols * w, i // cols * h))
M.save(out)
