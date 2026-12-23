"""applications 頁的圖：橫幅 applications.svg，以及內文 <figure data-fig="名稱"> 的小圖（全部由函數算座標）。
重畫：.venv/bin/python content/hero/gen_applications.py，再執行 tools/build.py applications。"""
import pathlib, re
from math import pi, sin, cos, sqrt, log, exp, hypot, e as E1
HERE = pathlib.Path(__file__).resolve().parent
R = lambda a, b, n=80: [a+(b-a)*i/n for i in range(n+1)]
B, RED, G, AM, GR, INK = '#2c3e7a', '#c0392b', '#1a6b4a', '#a86b07', '#6d685d', '#1a1a2e'; POS, YEL, GRN, GOLD = '#d5e0f3', '#f7e3bd', '#d3eadd', '#f5b041'
def fig(xr, yr, title, area=(), curves=(), labels=(), xt=(), yt=(), dots=(), rect=(), arr=(), axis=None, w=300, h=230, names=('x', 'y'), eq=False):
    """area: (點列, 色)；curves: (點列, 色[, 虛線])；labels: (x, y, 字, 色, 對齊, dx, dy, 字級)；rect: (x0, x1, y0, y1)；arr: 雙箭頭 (x0, y0, x1, y1, 色)；axis: 旋轉軸 ('h'|'v', 位置)"""
    p = 26
    if eq: h = round((w-2*p)*(yr[1]-yr[0])/(xr[1]-xr[0])+2*p)
    X = lambda v: p+(v-xr[0])/(xr[1]-xr[0])*(w-2*p); Y = lambda v: h-p-(v-yr[0])/(yr[1]-yr[0])*(h-2*p); d = lambda q: 'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in q)
    tx = lambda x, y, s, c=B, a='middle', dx=0, dy=0, z=13: f'<text x="{X(x)+dx:.0f}" y="{Y(y)+dy:.0f}" font-size="{z}" font-weight="600" fill="{c}" text-anchor="{a}" paint-order="stroke" stroke="#fff" stroke-width="4">{s}</text>'
    o = ''.join(f'<path d="{d(q)}Z" fill="{c}"/>' for q, c in area)
    o += ''.join(f'<path d="{d([(a, c), (a, t), (b, t), (b, c)])}Z" fill="{GOLD}" stroke="{RED}" stroke-width="1.3"/>' for a, b, c, t in rect)
    ox, oy = min(max(0, xr[0]), xr[1]), min(max(0, yr[0]), yr[1]); o += f'<path d="M{X(xr[0]):.1f} {Y(oy):.1f}H{X(xr[1]):.1f}M{X(ox):.1f} {Y(yr[0]):.1f}V{Y(yr[1]):.1f}" stroke="#77716a" fill="none"/>'
    if axis: o += f'<path d="{d([(xr[0], axis[1]), (xr[1], axis[1])] if axis[0] == "h" else [(axis[1], yr[0]), (axis[1], yr[1])])}" stroke="{INK}" stroke-width="2.6" stroke-dasharray="8 5"/>'
    o += ''.join(f'<path d="{d(c[0])}" stroke="{c[1] if len(c) > 1 else B}" stroke-width="{1.6 if len(c) > 2 else 2.4}" fill="none"{chr(32)+"stroke-dasharray="+chr(34)+"5 4"+chr(34) if len(c) > 2 else ""}/>' for c in curves)
    for a, b, c, t, k in arr:
        L = hypot(X(c)-X(a), Y(t)-Y(b)); u, v = (X(c)-X(a))/L, (Y(t)-Y(b))/L; o += f'<path d="M{X(a):.1f} {Y(b):.1f}L{X(c):.1f} {Y(t):.1f}" stroke="{k}" stroke-width="1.8"/>'
        for x, y, s in ((X(a), Y(b), 1), (X(c), Y(t), -1)): o += f'<path d="M{x:.1f} {y:.1f}L{x+s*u*7-v*3.2:.1f} {y+s*v*7+u*3.2:.1f}L{x+s*u*7+v*3.2:.1f} {y+s*v*7-u*3.2:.1f}Z" fill="{k}"/>'
    o += ''.join(f'<path d="M{X(v):.1f} {Y(oy):.1f}v4" stroke="#77716a"/>'+tx(v, oy, s, GR, dy=17, z=12) for v, s in xt)+''.join(tx(ox, v, s, GR, 'end', -6, 4, 12) for v, s in yt)
    o += ''.join(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="4" fill="{c}"/>' for a, b, c in dots)+''.join(tx(*l) for l in labels)
    o += tx(xr[1], oy, names[0], INK, 'end', 14, -6)+tx(ox, yr[1], names[1], INK, 'start', 7, 2)
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="width:100%;max-width:{w+40}px;background:#fff;border:1px solid #e8e2d6;border-radius:8px">{o}</svg>', title
def row(*F): return '<div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0">'+''.join(f'<div style="flex:1 1 {200 if len(F) == 3 else 240}px;max-width:{440 if len(F) == 1 else 340}px;text-align:center">{s}<div style="font-size:.88rem;color:#55504a;margin-top:.3rem">{t}</div></div>' for s, t in F)+'</div>'
cv = lambda f, a, b, n=80: [(x, f(x)) for x in R(a, b, n)]; inv = lambda q: [(b, a) for a, b in q]
btw = lambda f, g, a, b, c=POS: ([*cv(f, a, b), *cv(g, a, b)[::-1]], c); zero = lambda x: 0
F = {}
f, g = (lambda x: 1.2+1.9*x-.62*x*x), (lambda x: .75-.25*x+.27*x*x); a, b = .55, 2.6; ab = [(a, 'a'), (b, 'b')]; both = [(cv(f, .1, 3.0),), (cv(g, .1, 3.0), G)]
P3 = lambda ar, t: fig((-.2, 3.3), (-.3, 3.2), t, ar, both, [(1.5, f(1.5), 'f', B, 'middle', 0, -8), (2.95, g(2.95), 'g', G, 'start', -2, -9)], ab, h=210)
F['sub'] = row(P3([btw(f, g, a, b)], '兩曲線之間'), P3([btw(f, zero, a, b)], 'f 下面的面積'), P3([btw(g, zero, a, b, GRN)], '減掉 g 下面的面積'))
f1, g1 = (lambda x: x*x+2), (lambda x: -x)
F['e1'] = row(fig((-.7, 1.7), (-1.5, 3.6), '高 = (x² + 2) − (−x)，跨過 x 軸也一樣', [btw(f1, g1, 0, 1)], [(cv(f1, -.5, 1.24),), (cv(g1, -.5, 1.3), G), ([(1, -1), (1, 3)], GR, 1)], [(1.25, 3.4, 'y = x² + 2', B, 'start', 2, 4), (1.3, -1.25, 'y = −x', G, 'start', 2, 4)], [(1, '1')], [], rect=[(.55, .65, -.6, f1(.6))], dots=[(.6, f1(.6), B), (.6, -.6, G)], w=340, h=270))
f2 = lambda x: 2-x*x; idf = lambda x: x
F['e2'] = row(fig((-2.6, 2), (-2.9, 2.6), '兩個交點定出上下限', [btw(f2, idf, -2, 1)], [(cv(f2, -2.15, 1.75),), (cv(idf, -2.6, 1.8, 2), G)], [(-2, -2, '(−2, −2)', RED, 'start', 9, 12), (1, 1, '(1, 1)', RED, 'start', 9, 4), (-1.1, .85, 'y = 2 − x²', B, 'end', -10, -6), (1.6, 1.6, 'y = x', G, 'start', 4, -2)], [], [], rect=[(-.76, -.64, -.7, f2(-.7))], dots=[(-2, -2, RED), (1, 1, RED)], w=340, h=280))
f4, g4 = (lambda x: 3*x**3-x*x-10*x), (lambda x: -x*x+2*x)
F['e4'] = row(fig((-2.5, 2.6), (-11, 8.5), '在 x = 0 換邊，兩塊面積都是 12', [btw(f4, g4, -2, 0), btw(f4, g4, 0, 2, YEL)], [(cv(f4, -2.07, 2.22),), (cv(g4, -2.25, 2.4), G)], [(-1.1, 1.2, '12', B, 'middle', 0, 0, 16), (1.15, -3.6, '12', AM, 'middle', 0, 0, 16), (-1.3, 7, 'f', B, 'end', -10, 0), (1.2, 1.6, 'g', G, 'middle', 0, -8), (-2, -8, '(−2, −8)', RED, 'start', 9, 6)], [(1, '1')], dots=[(-2, -8, RED), (0, 0, RED), (2, 0, RED)], w=360, h=290))
F['ee3'] = row(fig((-.5, 6.7), (-1.4, 1.5), '交點在 π/4 和 5π/4 的一塊', [btw(sin, cos, pi/4, 5*pi/4)], [(cv(sin, -.4, 6.4),), (cv(cos, -.4, 6.4), G)], [(2.2, sin(2.2), 'sin x', B, 'start', 6, -6), (5.7, cos(5.7), 'cos x', G, 'end', -10, -4), (2.4, .02, '2√2', B, 'middle', 0, 0, 16)], [(pi/4, 'π/4'), (5*pi/4, '5π/4')], dots=[(pi/4, sqrt(.5), RED), (5*pi/4, -sqrt(.5), RED)], w=400, h=240))
par, li = (lambda y: 3-y*y), (lambda y: y+1); pc = [(inv(cv(par, -2.25, 1.7)),), (inv(cv(li, -2.5, 1.6, 2)), G)]; reg = (inv(btw(par, li, -2, 1)[0]), POS); pl = [(-1, -2, '(−1, −2)', RED, 'start', 9, 12), (2, 1, '(2, 1)', RED, 'start', 10, -4)]; pd = [(-1, -2, RED), (2, 1, RED)]
r1 = [(x, -sqrt(3-x)) for x in R(-1, 2)]+[(2, 1), (-1, -2)]; r2 = [(par(y), y) for y in R(-1, 1)]
F['e5'] = row(fig((-1.8, 3.8), (-2.7, 1.9), '水平切：左、右邊界從頭到尾不變', [reg], pc, pl, rect=[(li(-.7), par(-.7), -.8, -.6)], dots=pd, h=250), fig((-1.8, 3.8), (-2.7, 1.9), '鉛直切：上邊界在 x = 2 換掉', [(r1, POS), (r2, YEL)], [*pc, ([(2, -1), (2, 1)], GR, 1)], pl, rect=[(.4, .56, -sqrt(2.52), -.52), (2.4, 2.56, -sqrt(.52), sqrt(.52))], dots=pd, h=250))
# ---- 圓盤／墊圈 ----
ss = lambda x: sqrt(max(0, sin(x)))
F['d1'] = row(fig((-.4, 3.6), (-1.35, 1.35), '半徑 R = √(sin x)', [btw(ss, zero, 0, pi, GRN)], [(cv(ss, 0, pi, 300),), (cv(lambda x: -ss(x), 0, pi, 300), GR, 1)], [(2.25, .4, 'R', B, 'start', 10, 4, 16)], [(pi, 'π')], [(1, '1')], rect=[(2.0, 2.12, 0, ss(2.06))], arr=[(2.22, 0, 2.22, ss(2.22), B)], axis=('h', 0), w=360, h=230))
F['d2'] = row(fig((-1.7, 1.7), (-.35, 2.4), '軸是 y = 1：R = f(x) − 1', [btw(f2, lambda x: 1, -1, 1, GRN)], [(cv(f2, -1.42, 1.42),)], [(.62, 1.22, 'R', B, 'start', 7, 4, 16), (-1.6, 1, '軸 y = 1', INK, 'start', 0, -8), (.9, 1.75, 'y = 2 − x²', B, 'start', 0, -8), (.62, .5, '1', G, 'start', 7, 4)], [(-1, '−1'), (1, '1')], [], rect=[(.38, .48, 1, f2(.43))], arr=[(.58, 1, .58, f2(.58), B), (.58, 0, .58, 1, G)], axis=('h', 1), w=360, h=260))
sq, x2 = (lambda x: sqrt(max(0, x))), (lambda x: x*x)
F['d3'] = row(fig((-.2, 1.35), (-.25, 1.25), 'R 到外邊界，r 到內邊界', [btw(sq, x2, 0, 1, GRN)], [([(t*t, t) for t in R(0, 1.12)],), (cv(x2, 0, 1.1), G)], [(.72, .6, 'R = √x', B, 'start', 7, 0), (.45, 0, 'r = x²', G, 'middle', 0, 18), (1, 1, '(1, 1)', RED, 'start', 9, 6)], [(1, '1')], rect=[(.53, .6, x2(.565), sq(.565))], arr=[(.7, 0, .7, sq(.7), B), (.45, 0, .45, x2(.45), G)], axis=('h', 0), dots=[(1, 1, RED)], w=340, h=260))
f17 = lambda x: x*x+1
F['d4'] = row(fig((-.35, 1.6), (-.3, 2.4), '內半徑在 y = 1 換式子', [([(0, 0), (0, 1), (1, 1), (1, 0)], YEL), ([(0, 1), *cv(f17, 0, 1), (1, 1)], GRN)], [(cv(f17, 0, 1.12),), ([(1, 0), (1, 2)],), ([(0, 1), (1, 1)], GR, 1)], [(1, 1.72, 'r = √(y − 1)', G, 'start', 10, 0, 12), (1, .55, 'R = 1，r = 0', AM, 'start', 10, 4, 12), (1, 2, '(1, 2)', RED, 'end', -9, -2)], [(1, '1')], [(1, '1'), (2, '2')], rect=[(sqrt(.6), 1, 1.55, 1.65), (0, 1, .5, .6)], arr=[(0, 1.6, sqrt(.6), 1.6, G)], axis=('v', 0), dots=[(1, 2, RED)], w=360, h=290))
F['base'] = row(fig((-.4, 2.5), (-1.35, 1.35), '底面：截面的底從下邊界量到上邊界', [([(0, -1), (0, 1), (2, 0)], POS)], [([(0, 1), (2, 0)],), ([(0, -1), (2, 0)], G), ([(0, -1), (0, 1)], GR)], [(1.1, .5, 'y = 1 − x/2', B, 'start', 4, -10), (1.1, -.5, 'y = −1 + x/2', G, 'start', 4, 18), (.98, 0, '底', AM, 'start', 6, -5)], [(2, '2')], [(1, '1'), (-1, '−1')], rect=[(.74, .84, -.605, .605)], arr=[(.95, -.525, .95, .525, AM)], w=360, h=260))
# ---- 圓柱殼 ----
cu = lambda x: x-x**3
F['s1'] = row(fig((-.2, 1.25), (-.12, .55), 'p(x) = x，h(x) = x − x³', [btw(cu, zero, 0, 1, GRN)], [(cv(cu, 0, 1),)], [(.36, .12, 'p', B, 'middle', 0, -7, 16), (.86, .12, 'h', G, 'start', 7, 4, 16)], [(1, '1')], [], rect=[(.7, .76, 0, cu(.73))], arr=[(0, .12, .7, .12, B), (.84, 0, .84, cu(.84), G)], axis=('v', 0), w=340, h=230))
ex = lambda y: exp(-y*y)
F['s2'] = row(fig((-.2, 1.35), (-.2, 1.25), 'p(y) = y，h(y) = e^(−y²)', [([(0, 0), *inv(cv(ex, 0, 1)), (0, 1)], GRN)], [(inv(cv(ex, 0, 1.08)),), ([(0, 1), (exp(-1), 1)],)], [(.2, .3, 'p', B, 'start', 7, 4, 16), (.4, .68, 'h', G, 'middle', 0, -7, 16), (.8, .55, 'x = e^(−y²)', B, 'start', 0, -14)], [(1, '1')], [(1, '1')], rect=[(0, ex(.58), .55, .61)], arr=[(.2, 0, .2, .55, B), (0, .68, ex(.68), .68, G)], axis=('h', 0), w=340, h=270))
qc = lambda x: sqrt(max(0, 1.21-x*x)); lo = .28
def cmp(rects, arrs, labs, ax, t): return fig((-.2, 1.35), (-.2, 1.3), t, [([(lo, lo), *[(x, qc(x)) for x in R(lo, qc(lo))], (lo, lo)], POS)], [([(x, qc(x)) for x in R(lo, qc(lo))],), ([(lo, qc(lo)), (lo, lo), (qc(lo), lo)],)], labs, rect=rects, arr=arrs, axis=ax, h=250)
F['cmp4'] = row(cmp([(lo, qc(.6), .57, .63)], [(0, .72, qc(.72), .72, B), (0, .48, lo, .48, G)], [(.45, .72, 'R', B, 'middle', 0, -6), (.14, .48, 'r', G, 'middle', 0, 16)], ('v', 0), '圓盤／墊圈，鉛直軸：對 y 積分'), cmp([(.57, .63, lo, qc(.6))], [(.72, 0, .72, qc(.72), B), (.48, 0, .48, lo, G)], [(.72, .45, 'R', B, 'start', 7, 4), (.48, .14, 'r', G, 'end', -7, 4)], ('h', 0), '圓盤／墊圈，水平軸：對 x 積分'),
  cmp([(.57, .63, lo, qc(.6))], [(0, .4, .57, .4, B), (.72, lo, .72, qc(.72), G)], [(.43, .4, 'p', B, 'middle', 0, -6), (.72, .55, 'h', G, 'start', 7, 4)], ('v', 0), '圓柱殼，鉛直軸：對 x 積分'), cmp([(lo, qc(.6), .57, .63)], [(.4, 0, .4, .57, B), (lo, .72, qc(.72), .72, G)], [(.4, .43, 'p', B, 'start', 7, 4), (.55, .72, 'h', G, 'middle', 0, -6)], ('h', 0), '圓柱殼，水平軸：對 y 積分'))
F['s3'] = row(fig((-.35, 1.6), (-.3, 2.4), '圓盤法：長方形和軸垂直，兩段', [([(0, 0), (0, 1), (1, 1), (1, 0)], YEL), ([(0, 1), *cv(f17, 0, 1), (1, 1)], GRN)], [(cv(f17, 0, 1.12),), ([(1, 0), (1, 2)],)], [], [(1, '1')], [(1, '1'), (2, '2')], rect=[(sqrt(.6), 1, 1.55, 1.65), (0, 1, .5, .6)], axis=('v', 0), h=260), fig((-.35, 1.6), (-.3, 2.4), '圓柱殼法：長方形和軸平行，一段', [([(0, 0), *cv(f17, 0, 1), (1, 0)], GRN)], [(cv(f17, 0, 1.12),), ([(1, 0), (1, 2)],)], [(.3, .5, 'p = x', B, 'middle', 0, -7), (1.02, .75, 'h = x² + 1', G, 'start', 3, 0, 12)], [(1, '1')], [(1, '1'), (2, '2')], rect=[(.6, .68, 0, f17(.64))], arr=[(0, .5, .6, .5, B), (.77, 0, .77, f17(.77), G)], axis=('v', 0), h=260))
# ---- 弧長、旋轉面 ----
fa = lambda x: x**3/6+1/(2*x)
F['a0'] = row(fig((-.2, 3.4), (-.2, 2.7), '一小段：Δs² ≈ Δx² + Δy²', [], [(cv(lambda x: .5+.95*x-.0*x*x+.35*sin(1.7*x), .2, 2.1),), ([(.8, .5+.76+.35*sin(1.36)), (1.9, .5+1.805+.35*sin(3.23))], RED), ([(.8, 1.602), (1.9, 1.602)], G, 1), ([(1.9, 1.602), (1.9, 2.274)], AM, 1)], [(1.35, 1.602, 'Δx', G, 'middle', 0, 18), (1.9, 1.93, 'Δy', AM, 'start', 8, 4), (1.2, 2.02, 'Δs', RED, 'end', -8, -8), (.3, .95, 'y = f(x)', B, 'start', 8, 16)], dots=[(.8, 1.602, RED), (1.9, 2.274, RED)], w=360, h=260))
F['a2'] = row(fig((-.3, 2.7), (-.3, 2.6), '粗線這一段長 33/16', [], [(cv(fa, .22, 2.35), '#9fb0d6'), (cv(fa, .5, 2), RED), ([(.5, 0), (.5, fa(.5))], GR, 1), ([(2, 0), (2, fa(2))], GR, 1)], [(.5, fa(.5), '(1/2, 49/48)', RED, 'start', 9, -8), (2, fa(2), '(2, 19/12)', RED, 'end', -10, -8)], [(.5, '1/2'), (2, '2')], [(1, '1')], dots=[(.5, fa(.5), RED), (2, fa(2), RED)], w=360, h=270))
lc = lambda x: log(cos(x))
F['a4'] = row(fig((-1.6, 1.6), (-1.6, .5), 'y = ln(cos x)，粗線從 0 到 π/4', [], [(cv(lc, -1.35, 1.35), '#9fb0d6'), (cv(lc, 0, pi/4), RED), ([(pi/4, 0), (pi/4, lc(pi/4))], GR, 1)], [(pi/4, lc(pi/4), '(π/4, −0.347)', RED, 'start', 9, 2), (pi/4, 0, 'π/4', GR, 'middle', 0, -8, 12)], [], [(-1, '−1')], dots=[(0, 0, RED), (pi/4, lc(pi/4), RED)], w=360, h=250))
F['f6'] = row(fig((-.2, 1.35), (-1.25, 1.25), '繞 x 軸：r = f(x) = x³', [], [(cv(lambda x: x**3, 0, 1),), (cv(lambda x: -x**3, 0, 1), GR, 1), ([(1, -1), (1, 1)], GR, 1)], [(.8, .2, 'r', G, 'start', 8, 4, 16), (1, 1, '(1, 1)', RED, 'end', -9, 2)], [], [(1, '1')], arr=[(.8, 0, .8, .512, G)], axis=('h', 0), dots=[(1, 1, RED)], h=250), fig((-1.8, 1.9), (-.25, 2.5), '繞 y 軸：r = x', [], [(cv(x2, 0, sqrt(2)),), (cv(x2, -sqrt(2), 0), GR, 1), ([(-sqrt(2), 2), (sqrt(2), 2)], GR, 1)], [(.55, 1.2, 'r = x', G, 'middle', 0, -7), (sqrt(2), 2, '(√2, 2)', RED, 'middle', 0, -9)], [(1, '1')], [], arr=[(0, 1.2, sqrt(1.2), 1.2, G)], axis=('v', 0), dots=[(sqrt(2), 2, RED)], h=250))
# ---- 考古題 ----
F['q26'] = row(fig((-1.5, 1.7), (-.4, 8), 'x 是橫的，y 往上：先直線在右，後曲線在右', [(inv(btw(lambda y: .5, cos, pi/3, 5*pi/3)[0]), POS), (inv(btw(cos, lambda y: .5, 5*pi/3, 7*pi/3)[0]), YEL)], [(inv(cv(cos, 0, 7.8)),), ([(.5, 0), (.5, 7.8)], G)], [(-.3, pi, 'I', B, 'middle', 0, 5, 17), (.78, 2*pi, 'II', AM, 'middle', 0, 5, 15), (.5, 0, '1/2', G, 'middle', 0, 17, 12)], [], [(pi/3, 'π/3'), (5*pi/3, '5π/3'), (7*pi/3, '7π/3')], dots=[(.5, k*pi/3, RED) for k in (1, 5, 7)], w=300, h=330))
h2 = sqrt(.5)
F['f25'] = row(fig((-.12, 1.15), (-.12, 1.15), '上邊界在 x = 1/2 換成水平線', [btw(sq, x2, 0, .5), ([(.5, .25), (.5, h2), (h2, h2), *cv(x2, .5, h2)[::-1]], YEL)], [([(t*t, t) for t in R(0, 1.03)],), (cv(x2, 0, 1.03), G), ([(0, h2), (1.1, h2)], AM, 1), ([(h2, 0), (h2, 1.1)], AM, 1)], [(.23, .5, 'y = √x', B, 'end', -8, -6), (.9, .8, 'y = x²', G, 'start', 6, 10), (.02, h2, 'y = 1/√2', AM, 'start', 0, -6, 12)], [(.5, '1/2'), (h2, '1/√2')], [(h2, '')], dots=[(.5, h2, RED), (h2, .5, RED)], w=340, h=300))
sc = lambda x: sin(x)+cos(x)
F['q24'] = row(fig((-.35, 2.2), (-.3, 1.8), '夾在 y₃ 和（y₁、y₂ 較高者）之間', [btw(sc, cos, 0, pi/4), btw(sc, sin, pi/4, pi/2, YEL)], [(cv(sc, -.25, 1.9), RED), (cv(sin, -.25, 1.9),), (cv(cos, -.25, 1.85), G)], [(.8, sc(.8), 'y₃', RED, 'middle', 0, -8), (1.75, sin(1.75), 'y₁ = sin x', B, 'middle', -4, -10), (1.3, cos(1.3), 'y₂ = cos x', G, 'end', -12, 4)], [(pi/4, 'π/4'), (pi/2, 'π/2')], [], dots=[(0, 1, RED), (pi/4, h2, RED), (pi/2, 1, RED)], w=360, h=270))
F['f24'] = row(fig((-.15, 1.4), (-.2, 2.4), '上邊界在 x = 1/2 換成 y = 1/x', [([(0, 0), (.5, 2), (.5, .5)], POS), btw(lambda x: 1/x, idf, .5, 1, YEL)], [(cv(lambda x: 1/x, .44, 1.32),), (cv(lambda x: 4*x, 0, .58, 2), RED), (cv(idf, 0, 1.3, 2), G)], [(.25, 1.1, 'y = 4x', RED, 'end', -8, 0), (.8, 1.4, 'y = 1/x', B, 'start', 0, -4), (.85, .7, 'y = x', G, 'start', 0, 14), (.5, 2, '(1/2, 2)', RED, 'start', 10, 0)], [(.5, '1/2'), (1, '1')], [], dots=[(0, 0, RED), (.5, 2, RED), (1, 1, RED)], w=340, h=290))
s7 = lambda x: 1+sqrt(max(0, x)); r7 = ([(0, 1), *[(t*t, 1+t) for t in R(0, 1)], (1, 1)], GRN); c7 = [([(t*t, 1+t) for t in R(0, 1.08)],), ([(0, 1), (1.3, 1)], G), ([(1, 0), (1, 2.3)], GR, 1)]
F['v25'] = row(fig((-.3, 1.5), (-.3, 2.5), '(a) 繞 y 軸：水平長方形和軸垂直', [r7], c7, [(.42, 1.75, 'R = 1', B, 'middle', 0, -20), (.12, 1.42, 'r', G, 'middle', 0, 16)], [(1, '1')], [(1, '1'), (2, '2')], rect=[(.25, 1, 1.46, 1.54)], arr=[(0, 1.85, 1, 1.85, B), (0, 1.4, .16, 1.4, G)], axis=('v', 0), h=270), fig((-.3, 1.5), (-.3, 2.5), '(b) 繞 x 軸：同一個長方形和軸平行', [r7], c7, [(.62, .7, 'p = y', B, 'start', 8, 4), (1.02, 1.5, 'h', G, 'start', 10, 4)], [(1, '1')], [(1, '1'), (2, '2')], rect=[(.25, 1, 1.46, 1.54)], arr=[(.6, 0, .6, 1.46, B), (.3, 1.36, 1, 1.36, G)], axis=('h', 0), h=270))
r6 = ([(0, 0), *cv(x2, 0, 1), (0, 1)], GRN); c6 = [(cv(x2, 0, 1.08),), ([(0, 1), (1.2, 1)],)]
F['v24'] = row(fig((-.25, 1.4), (-.25, 1.3), '(a) 繞 x 軸：R = 1，r = x²', [r6], c6, [(.72, .4, 'R', B, 'start', 7, -12), (.5, .1, 'r', G, 'end', -9, 4)], [(1, '1')], [(1, '1')], rect=[(.56, .63, .354, 1)], arr=[(.7, 0, .7, 1, B), (.5, 0, .5, .25, G)], axis=('h', 0), h=250), fig((-.25, 1.4), (-.25, 1.3), '(b) 繞 y 軸：p = x，h = 1 − x²', [r6], c6, [(.3, .7, 'p', B, 'middle', 0, -7), (.7, .75, 'h', G, 'start', 7, 0)], [(1, '1')], [(1, '1')], rect=[(.56, .63, .354, 1)], arr=[(0, .7, .56, .7, B), (.7, .49, .7, 1, G)], axis=('v', 0), h=250))
rx = lambda x: 1/x/x
F['v27'] = row(fig((-.6, 6), (-.05, .34), '高 1/x²，離軸 x', [btw(rx, zero, 2, 5, GRN)], [(cv(rx, 1.75, 5.8),), ([(2, 0), (2, .25)],), ([(5, 0), (5, .04)],)], [(1.5, .05, 'p = x', B, 'middle', 0, -7), (2.9, .13, 'y = 1/x²', B, 'start', 8, -6)], [(2, '2'), (5, '5')], [(.25, '1/4')], rect=[(2.9, 3.1, 0, rx(3))], arr=[(0, .05, 2.9, .05, B)], axis=('v', 0), w=360, h=230))
ci = lambda x: sqrt(max(0, 4-x*x)); th = R(pi/6, 5*pi/6)
F['z24'] = row(fig((-2.5, 2.5), (-2.4, 2.5), '上方的短弧繞 x 軸，得到球面的一條帶子', [], [([(2*cos(t), 2*sin(t)) for t in R(0, 2*pi, 160)], '#b9b3a6', 1), ([(2*cos(t), 2*sin(t)) for t in th], RED), ([(-2*cos(t), -2*sin(t)) for t in th], GR, 1), ([(sqrt(3), -1), (sqrt(3), 1)], GR, 1), ([(-sqrt(3), -1), (-sqrt(3), 1)], GR, 1)], [(sqrt(3), 1, '(√3, 1)', RED, 'start', 3, -10), (-sqrt(3), 1, '(−√3, 1)', RED, 'end', 6, -10), (.75, .9, 'r', G, 'start', 8, 4)], [], [], arr=[(.75, 0, .75, ci(.75), G)], axis=('h', 0), dots=[(sqrt(3), 1, RED), (-sqrt(3), 1, RED)], w=340, eq=True))
def hero():
    """左：平面區域與代表長方形；右：繞水平軸轉出的立體，亮橘色墊圈對齊同一個 x。"""
    f = lambda x: .62+.3*sin(1.5*x+.3)+.1*x; o = ''; x0, x1 = 0, 3.4; sx, cy = 62, 172; K = 98; el = .26
    pth = lambda p, st, fill='none', w=2.5, ex='': '<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)+f'" stroke="{st}" stroke-width="{w}" fill="{fill}"{ex}/>'
    T = lambda x, y, s, c='#fff', z=17, a='start': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
    X = lambda x: 46+x*sx*1.72; Q = R(x0, x1, 60); Yf = lambda x, s=1: cy-s*f(x)*K
    arc = lambda x, a, b, k=1: [(X(x)+el*f(x)*K*k*sin(t), cy-f(x)*K*k*cos(t)) for t in R(a, b, 40)]
    o += pth([(X(x), Yf(x)) for x in Q]+[*arc(x1, 0, pi)]+[(X(x), Yf(x, -1)) for x in Q[::-1]]+arc(x0, pi, 2*pi), '#7fb0e6', '#2f5f97', 2.5)
    o += ''.join(pth(arc(x, 0, pi), 'rgba(207,230,251,.55)', w=1.3) for x in R(.3, 3.1, 9)); o += pth(arc(x1, 0, 2*pi), '#cfe6fb', '#4f86c6', 2)
    o += pth([(X(x0), cy)]+[(X(x), Yf(x)) for x in Q]+[(X(x1), cy)], 'none', 'rgba(127,224,172,.42)', 0)+pth([(X(x), Yf(x)) for x in Q], '#7fe0ac', w=4)
    xm = 1.55; d = .1; o += pth(arc(xm+d, 0, pi)+arc(xm-d, pi, 0), '#ff9a8a', '#f5b041', 1.8)+pth([(X(xm-d), cy), (X(xm-d), Yf(xm-d)), (X(xm+d), Yf(xm+d)), (X(xm+d), cy)], '#ff9a8a', '#f5b041', 1.8)
    o += f'<path d="M14 {cy}H466" stroke="#fff" stroke-width="2" stroke-dasharray="9 6"/>'
    return f'<svg class="hero-art" viewBox="0 0 480 330" role="img" aria-label="平面區域繞水平軸旋轉成立體，代表長方形轉成圓盤">{o}{T(52, 52, "y = R(x)", "#7fe0ac")}{T(X(xm), 306, "ΔV = πR² Δx", "#f5b041", 18, "middle")}{T(462, cy-10, "x", "#fff", 17, "middle")}</svg>'
if __name__ == '__main__':
    (HERE/'applications.svg').write_text(hero()); md = HERE.parent/'applications.md'; t = md.read_text(); use = re.findall(r'<figure data-fig="(\w+)"', t)
    md.write_text(re.sub(r'<figure data-fig="(\w+)"[^\n]*</figure>', lambda m: f'<figure data-fig="{m[1]}" style="margin:0">{F[m[1]]}</figure>', t)); print('圖', len(use), '沒用到', set(F)-set(use), '缺', set(use)-set(F))
