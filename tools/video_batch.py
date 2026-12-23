#!/usr/bin/env python3
"""依 data/video_plan.json 循序下載影片（只抓畫面）並做時間軸。系統 python3 跑：video_batch.py [章 …]。已完成的略過；記憶體不足就暫停。"""
import json, pathlib, subprocess, sys, time
R = pathlib.Path(__file__).resolve().parent.parent; V = R/'sources/video'; P = json.loads((R/'data/video_plan.json').read_text()); Y = str(R/'.venv/bin/yt-dlp')
def deck(sec):
    a, b = map(int, sec.split('.')); return 'ch9_2025' if a == 9 and b < 7 else f'ch{a}'
jobs = []
for ch in sys.argv[1:] or dict.fromkeys(k.split('.')[0] for k in P if k != '_'):
    for s, ids in P.items():
        if s.split('.')[0] == ch: jobs += [j for v in ids if (j := (v, deck(s))) not in jobs]
def avail(): return int(next(l for l in open('/proc/meminfo') if l.startswith('MemAvailable')).split()[1])/1e6
meta = R/'data/video_meta.txt'
for v, d in jobs:
    t0 = time.time(); url = 'https://www.youtube.com/watch?v='+v; opt = [Y, '-q', '--no-warnings', '--js-runtimes', 'node']
    if not (V/f'{v}.v.mp4').exists():
        r = subprocess.run(opt+['-f', 'bv*[height<=720][ext=mp4]', '-o', str(V/'%(id)s.v.%(ext)s'), url], capture_output=True, text=True)
        if r.returncode and 'cookies' in r.stderr: print('YouTube 要求驗證，停止；過幾小時再跑', v, flush=True); sys.exit(2)
        if r.returncode: print('FAIL 下載', v, r.stderr[-300:], flush=True); continue
        time.sleep(75)
    if v not in meta.read_text():
        r = subprocess.run(opt+['--skip-download', '--print', '%(id)s|%(title)s|%(duration)s|%(upload_date)s|%(availability)s|%(playable_in_embed)s', url], capture_output=True, text=True); meta.open('a').write(r.stdout)
    old = R/f'data/timeline/{v}.json'; tag = '' if not old.exists() or json.loads(old.read_text())['deck'] == d else '.'+d
    if not (R/f'data/timeline/{v}{tag}.json').exists():
        while avail() < 3: print('等記憶體', flush=True); time.sleep(20)
        r = subprocess.run(['nice', '-n', '10', sys.executable, str(R/'tools/video_timeline.py'), v, d, '--tag', tag], capture_output=True, text=True)
        if r.returncode: print('FAIL 時間軸', v, d, r.stderr[-300:], flush=True); continue
    s = json.loads((R/f'data/timeline/{v}{tag}.json').read_text())['segments']; ok = [x for x in s if x['page'] is not None]
    print(f'ok {v} {d} {time.time()-t0:.0f}s 頁 {min((x["page"] for x in ok), default=0)}–{max((x["page"] for x in ok), default=0)} 對上時間 {sum(x["end"]-x["start"] for x in ok)/max(1, s[-1]["end"]):.0%}', flush=True)
