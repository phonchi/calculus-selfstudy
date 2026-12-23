#!/usr/bin/env python3
"""靜態檢查：連結與錨點、id、術語、殘留語法、quiz 正解位置、密度。  .venv/bin/python tools/check.py [頁 ...]"""
import collections, html, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
S = json.loads((ROOT/'tools/pages.json').read_text()); G = {p for g in S['groups'] for p in g['pages']}
TERMS = {'叉積': '外積', '叉乘': '外積', '點積': '內積', '點乘': '內積', '鏈式法則': '連鎖律', '鏈鎖律': '連鎖律', '拉格朗日乘數': '拉格朗日乘子', '介值定理': '中間值定理', '三明治定理': '夾擠定理', '洛必達': '羅必達', '函數值域': '值域', '質量': None, '視頻': '影片', '默認': '預設', '通過計算': '計算後', '信息': '資訊', '優化': '最佳化'}
MIN = dict(cjk=12000, quiz=18, cards=15, widget=3)
pages = sys.argv[1:] or [p for p in S['pages'] if (ROOT/f'{p}.html').exists()]; bad = 0
ids = {p: set(re.findall(r'\bid="([^"]+)"', (ROOT/f'{p}.html').read_text())) for p in S['pages'] if (ROOT/f'{p}.html').exists()}
for p in pages:
    h = (ROOT/f'{p}.html').read_text(); E, W = [], []
    body = re.sub(r'<(script|style|svg)\b.*?</\1>', '', h, flags=re.S); txt = html.unescape(re.sub(r'<[^>]+>', ' ', body))
    for c, n in ((':::', '沒解析的容器'), ('TODO', 'TODO'), ('待補', '待補'), ('**', '沒解析的粗體'), (' :: ', '沒解析的 ::')):
        if c in txt: E.append(f'{n}：{txt[max(0, txt.index(c)-40):txt.index(c)+30]!r}')
    if m := re.search(r'[\U0001F300-\U0001FAFF]', txt): E.append(f'emoji {m[0]}')
    for t, r in TERMS.items():
        if r and t in txt: E.append(f'用詞「{t}」應為「{r}」')
    # 裸 $：拿掉配對的數學後不應再有 $；數學裡不應有中文以外的壞巢狀
    raw = html.unescape(re.sub(r'<[^>]+>', '\x00', body)); rest = re.sub(r'\$\$[^$]+\$\$|\$[^$\x00]+\$', '', raw)
    if '$' in rest: E.append(f'裸 $：{rest[max(0, rest.index("$")-30):rest.index("$")+30]!r}')
    d = [k for k, v in collections.Counter(re.findall(r'\bid="([^"]+)"', h)).items() if v > 1]
    if d: E.append(f'id 重複 {d[:6]}')
    for u in re.findall(r'<a [^>]*?href="([^"]+)"', body):
        if re.match(r'https?:|mailto:', u): continue
        f, _, i = html.unescape(u).partition('#'); q = f.removesuffix('.html') or p
        if q not in ids: E.append(f'連到不存在的頁 {u}')
        elif i and i not in ids[q]: E.append(f'錨點不存在 {u}')
    R = [re.findall(r'data-correct="(\w+)"', q) for q in re.findall(r'<div class="quiz-options">(.*?)<div class="quiz-feedback"', h, re.S)]
    if any(r.count('true') != 1 for r in R): E.append('有 quiz 不是恰一個正解')
    pos = collections.Counter(r.index('true') for r in R)
    if len(R) > 7 and max(pos.values()) > .45*len(R): E.append(f'正解太集中：{dict(pos)}')
    fb = re.findall(r'<template>(.*?)</template>', h, re.S)
    if fb and sum(map(len, fb))/len(fb) < 28: E.append('quiz 回饋太短')
    if p != 'index':
        r = json.loads((ROOT/f'tools/test-runs/{p}.json').read_text()); W += [f'密度 {k} {r[k]} < {v}' for k, v in MIN.items() if r[k] < v]
        dup = [k for k, v in collections.Counter(r['used']).items() if v > 1]
        if dup: E.append(f'同一題用兩次 {dup}')
        if not (ROOT/f'checks/{p}_check.py').exists(): E.append(f'沒有 checks/{p}_check.py')
    print(('FAIL ' if E else 'ok   ') + p, *[f'\n   - {e}' for e in E], *[f'\n   · {w}' for w in W], sep=''); bad += bool(E)
sys.exit(bool(bad))
