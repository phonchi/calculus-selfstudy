"""split_long.py <頁>：讀 mobile_check.js 的輸出（stdin），把太長的連等式在頂層 = 拆行。"""
import re, sys, pathlib
p = pathlib.Path(f'content/{sys.argv[1]}.md'); s = p.read_text(); W = lambda t: re.sub(r'\s+', '', t)
def parts(t):
    d = 0; out = ['']
    for i, c in enumerate(t):
        d += (c in '{([') - (c in '})]')
        if c == '=' and d == 0 and out[-1].strip(): out.append('=')
        else: out[-1] += c
    return out
for l in sys.stdin:
    m = re.match(r'  (?:算式|行內).*? \d+px：(.*)$', l)
    if not m: continue
    t = m[1].replace('\\displaystyle ', '').strip(); hit = 0
    for q in re.finditer(r'(\$\$?)([^$]+)\1', s):
        if W(q[2]) != W(t): continue
        P = parts(q[2].strip()); hit = 1
        if len(P) < 3: print('要手動：', t[:90]); break
        if q[1] == '$$': new = '$$\\begin{aligned}' + P[0] + '&' + P[1] + ''.join('\\\\&' + x for x in P[2:]) + '\\end{aligned}$$'
        else: new = '$' + P[0] + P[1] + '$' + ''.join(f' ${x}$' for x in P[2:])
        s = s[:q.start()] + new + s[q.end():]; print('拆', new[:150]); break
    if not hit: print('找不到：', t[:90])
p.write_text(s)
