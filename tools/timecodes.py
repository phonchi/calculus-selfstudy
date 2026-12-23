#!/usr/bin/env python3
"""由 data/timeline/*.json 產生 data/timecodes.json：例題 -> [[影片, 秒]]。
規則：講義例題所在頁第一次連續停留 ≥20 秒的起點；data/timecodes/<頁>.json 可覆寫（null＝不放）。每個時間點都要再用 frames.py 看影格確認。"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent; D = R/'data'; out = {}
V = {k: {v['id'] for v in x} for k, x in json.loads((D/'videos.json').read_text()).items()}
for f in sorted((D/'timeline').glob('*.json')):
    t = json.loads(f.read_text()); g = D/f'examples/{t["deck"]}.json'
    if not g.exists(): continue
    for x in json.loads(g.read_text()):
        if x['kind'] != 'example' or t['video'] not in V.get(x['sec'], ()): continue   # 只收該節的錄影，避免相似頁誤配
        s = next((s for s in t['segments'] if s['page'] == x['page'] and s['end']-s['start'] >= 20), None)
        if s: out.setdefault(f'{t["deck"]}/{x["sec"]}/{x["n"]}', []).append([t['video'], int(s['start'])+1])
man = {}
for f in [D/'timecodes_manual.json', *sorted((D/'timecodes').glob('*.json'))]:
    if f.exists(): man.update(json.loads(f.read_text()))
for k, v in man.items():
    if v is None: out.pop(k, None)
    else: out[k] = v
(D/'timecodes.json').write_text(json.dumps(out, ensure_ascii=False, indent=0)); print(len(out), '題有時間點')
