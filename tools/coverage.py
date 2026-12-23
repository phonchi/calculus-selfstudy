#!/usr/bin/env python3
"""例題忠實度：某頁用到的例題對清冊；列出該節範圍內還沒放進頁面的例題。  .venv/bin/python tools/coverage.py <頁>"""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent; P = json.loads((R/'tools/pages.json').read_text())['pages']
for p in sys.argv[1:]:
    u = set(json.loads((R/f'tools/test-runs/{p}.json').read_text())['used']); m = P[p]
    for d in m['decks']:
        f = R/f'data/examples/{d}.json'
        if not f.exists(): print(p, d, '清冊尚未完成'); continue
        X = [x for x in json.loads(f.read_text()) if x['kind'] == 'example' and x['sec'] in m['secs']]
        miss = [f"{x['sec']}#{x['n']}(p{x['page']})" for x in X if f"{d}/{x['sec']}/{x['n']}" not in u]
        print(f'{p} {d}: 用 {len(X)-len(miss)}/{len(X)}', '缺 ' + ' '.join(miss) if miss else '')
    f = R/'data/exams.json'
    if f.exists():
        X = [x for x in json.loads(f.read_text()) if set(x['sec']) & set(m['secs'])]; miss = [x['id'] for x in X if 'exam/'+x['id'] not in u]; print(f'{p} 考古題: 用 {len(X)-len(miss)}/{len(X)}', '未用 ' + ' '.join(miss) if miss else '')
