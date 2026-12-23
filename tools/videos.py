#!/usr/bin/env python3
"""由 video_plan、timeline、video_meta 產生 data/videos.json（已存在的節保留），再重算 timecodes。各節起點＝第一次停在該節投影片 ≥20 秒。--force 13.5 可重算某節。
data/videos_manual.json：{"節": [{"id":…, "start":…}]} 可覆寫起點。"""
import json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent; D = R/'data'; J = lambda p, d: json.loads(p.read_text()) if p.exists() else d
P, V, X = J(D/'video_plan.json', {}), J(D/'videos.json', {}), J(D/'videos_manual.json', {}); force = sys.argv[1:]
M = {l.split('|')[0]: l.rsplit('|', 5) for l in (D/'video_meta.txt').read_text().splitlines() if l.count('|') >= 5}
for f in (R/'sources/playlists').glob('*.tsv'):   # 尚未下載的影片：片名與長度先取自播放清單
    for l in f.read_text().splitlines():
        i, d, t = l.split('\t'); M.setdefault(i, [i, t, str(sum(int(x)*60**k for k, x in enumerate(reversed(d.split(':'))))), None])
def term(sec, d):
    y, m = int(d[:4]), int(d[4:6]); t = f'{y} 秋' if m >= 8 else f'{y-1} 秋' if m == 1 else f'{y} 春'; return None if t == ('2025 秋' if int(sec.split('.')[0]) < 8 else '2026 春') else t
def ranges(deck):
    E = J(D/f'examples/{deck}.json', []); first = {}
    for e in E: first.setdefault(e['sec'], []).append(e['page'])
    return {s: (min(p), max(p)) for s, p in first.items()}
for sec, ids in P.items():
    have = {e['id'] for e in V.get(sec, []) if not e.get('untimed')}; raw = lambda v: v in M and not list((D/'timeline').glob(v+'*.json'))   # raw：有影片但還沒抓到時間軸
    if sec == '_' or (sec in V and sec not in force and V[sec] and not any(e.get('untimed') for e in V[sec]) and not any(raw(v) and v not in have for v in ids)): continue
    out = []
    for v in ids:
        T = [J(f, {}) for f in sorted((D/'timeline').glob(v+'*.json'))]; T = [t for t in T if sec in ranges(t['deck'])]
        if raw(v):   # 照樣嵌入，但不宣稱本節起點；有看過的起點仍可由 manual 指定
            m = next((o['start'] for o in X.get(sec, []) if o['id'] == v), None); e = dict(id=v, title=M[v][1], dur=int(M[v][2]), start=m or 0)
            if m is None: e['untimed'] = True
            if M[v][3] and term(sec, M[v][3]): e['term'] = term(sec, M[v][3])
            out.append(e); continue
        if v not in M or not T: continue
        a, b = ranges(T[0]['deck'])[sec]; s = next((s['start'] for s in T[0]['segments'] if s['page'] and a-4 <= s['page'] <= b and s['end']-s['start'] >= 20), None)
        m = next((o['start'] for o in X.get(sec, []) if o['id'] == v), None); e = dict(id=v, title=M[v][1], dur=int(M[v][2]), start=m if m is not None else 0 if s is None or s < 60 else int(s))
        if s is None: print('注意：', sec, v, '沒對到本節頁碼，起點設 0')
        if term(sec, M[v][3]): e['term'] = term(sec, M[v][3])
        out.append(e)
    if out: V[sec] = out
(D/'videos.json').write_text(json.dumps(V, ensure_ascii=False, indent=1)+'\n'); subprocess.run([sys.executable, str(R/'tools/timecodes.py')])
for s in force: print(s, json.dumps(V.get(s), ensure_ascii=False))
