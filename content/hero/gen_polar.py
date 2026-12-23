"""polar 頁的圖：橫幅 polar.svg，以及內文 <figure data-fig="名稱"> 裡的小圖（全部由函數算座標）。
重畫：.venv/bin/python content/hero/gen_polar.py，再執行 tools/build.py polar。"""
import math, pathlib, re, sys
from math import pi, sin, cos, sqrt, exp, atan2
HERE = pathlib.Path(__file__).resolve().parent
R = lambda a, b, n=60: [a+(b-a)*i/n for i in range(n+1)]
B, RED, G, PU, AM, MU, INK = '#2c3e7a', '#c0392b', '#1a6b4a', '#8e44ad', '#a86b07', '#8d877c', '#1a1a2e'
LB, LG, LO = '#dfe7f5', '#dcefe5', '#f7e3bd'
pol = lambda f, a, b, n=180: [(f(t)*cos(t), f(t)*sin(t)) for t in R(a, b, n)]
par = lambda f, a, b, n=160: [f(t) for t in R(a, b, n)]
P = lambda r, t: (r*cos(t), r*sin(t))
# ---- 橫幅：左邊 r = 2 cos 3θ 的直角圖，右邊同一條線的極座標圖 ----
def hero():
    cx, cy, k = 335, 172, 66; f = lambda t: 2*cos(3*t); d = lambda q: 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in q)
    o = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{k*r}" fill="none" stroke="rgba(255,255,255,.22)"/>' for r in (1, 2))
    o += ''.join(f'<path d="M{cx-2*k*cos(t):.1f} {cy+2*k*sin(t):.1f}L{cx+2*k*cos(t):.1f} {cy-2*k*sin(t):.1f}" stroke="rgba(255,255,255,.16)"/>' for t in R(0, pi*5/6, 5))
    q = lambda a, b: [(cx+k*x, cy-k*y) for x, y in pol(f, a, b)]; u = lambda a, b: [(28+130*t/pi, cy-34*f(t)) for t in R(a, b, 120)]
    o += f'<path d="M28 {cy}H168M28 {cy-86}V{cy+86}" stroke="rgba(255,255,255,.55)"/>'
    for a, b, c in ((0, pi/6, '#8fd0ff'), (pi/6, pi/2, '#ff9d8c'), (pi/2, 5*pi/6, '#8fd0ff'), (5*pi/6, pi, '#ff9d8c')):
        o += f'<path d="{d(q(a, b))}" fill="none" stroke="{c}" stroke-width="3.4"/><path d="{d(u(a, b))}" fill="none" stroke="{c}" stroke-width="3"/>'
    t = 2.35; r = f(t); X, Y = cx+k*r*cos(t), cy-k*r*sin(t)
    o += f'<path d="M{cx} {cy}L{X:.1f} {Y:.1f}" stroke="#f5b041" stroke-width="3"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="6.5" fill="#f5b041"/><circle cx="{28+130*t/pi:.1f}" cy="{cy-34*r:.1f}" r="6" fill="#f5b041"/>'
    tx = lambda x, y, s, c='#fff', z=16, a='middle': f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
    o += tx(30, cy-94, 'r')+tx(176, cy+5, 'θ')+tx(98, cy+118, 'r &lt; 0 時', '#ff9d8c', 15)+tx(98, cy+138, '點畫在反方向', '#ff9d8c', 15)+tx(cx, 24, 'r = 2 cos 3θ', '#f5b041', 19)
    return f'<svg class="hero-art" viewBox="0 0 480 330" role="img" aria-label="r = 2 cos 3θ 的直角座標圖與極座標圖，r 為負的部分用紅色">{o}</svg>'
# ---- 內文小圖。C(點列, 顏色, 虛線, 箭頭參數位置…)；單位等長 eq ----
def fig(xr, yr, regions=(), curves=(), arrows=(), dots=(), labels=(), xt=(), yt=(), title='', w=300, h=230, eq=True, names=('x', 'y'), axes=True, rings=()):
    p = 22
    if eq: h = round((w-2*p)*(yr[1]-yr[0])/(xr[1]-xr[0])+2*p)
    X = lambda v: p+(v-xr[0])/(xr[1]-xr[0])*(w-2*p); Y = lambda v: h-p-(v-yr[0])/(yr[1]-yr[0])*(h-2*p); d = lambda q: 'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in q)
    tx = lambda x, y, s, c=INK, a='middle', dx=0, dy=0, z=13: f'<text x="{X(x)+dx:.0f}" y="{Y(y)+dy:.0f}" font-size="{z}" font-weight="600" fill="{c}" text-anchor="{a}" paint-order="stroke" stroke="#fff" stroke-width="4">{s}</text>'
    o = ''.join(f'<path d="{d(q)}Z" fill="{c}"/>' for q, c in regions)
    o += ''.join(f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(r)-X(0):.1f}" fill="none" stroke="#e3ddd0"/>' for r in rings)
    if axes: o += f'<path d="M{X(xr[0]):.1f} {Y(0):.1f}H{X(xr[1]):.1f}M{X(0):.1f} {Y(yr[0]):.1f}V{Y(yr[1]):.1f}" stroke="#77716a" fill="none"/>'
    for c in curves:
        q, col, ds, wd = (*c, *(B, 0, 0)[len(c)-1:])[:4] if len(c) < 4 else c; o += f'<path d="{d(q)}" stroke="{col}" stroke-width="{wd or (1.5 if ds else 2.4)}" fill="none"{" stroke-dasharray=" + chr(34) + "5 4" + chr(34) if ds else ""}/>'
    for f, t, col, s in arrows:   # f 是參數曲線，在 t 處畫箭頭，方向 t 增加（s=±1）
        a, b = f(t-1e-3*s), f(t+1e-3*s); u = atan2(-(Y(b[1])-Y(a[1])), X(b[0])-X(a[0])); x, y = X(f(t)[0]), Y(f(t)[1]); pt = lambda L, v: f'{x+L*cos(u+v):.1f} {y-L*sin(u+v):.1f}'
        o += f'<path d="M{pt(8, 0)}L{pt(8, 2.45)}L{pt(8, -2.45)}Z" fill="{col}"/>'
    o += ''.join(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="4.6" fill="{c}"/>' for a, b, c in dots)
    o += ''.join(tx(v, 0, s, '#6d685d', dy=16, z=12) for v, s in xt)+''.join(tx(0, v, s, '#6d685d', 'end', -6, 4, 12) for v, s in yt)
    if axes: o += tx(xr[1], 0, names[0], INK, 'end', 10, -6)+tx(0, yr[1], names[1], INK, 'start', 7, 4)
    o += ''.join(tx(*l) for l in labels)
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="width:100%;max-width:{w+40}px;background:#fff;border:1px solid #e8e2d6;border-radius:8px">{o}</svg>', title
def row(*F, m=240, M=340, box=''): return f'<div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto{box}">'+''.join(f'<div style="flex:1 1 {m}px;max-width:{M}px;text-align:center">{s}<div style="font-size:.88rem;color:#55504a;margin-top:.3rem">{t}</div></div>' for s, t in F)+'</div>'
ray = lambda t, r, c=AM: ([(0, 0), P(r, t)], c, 1); seg = lambda a, b, c=G, ds=0, wd=0: ([a, b], c, ds, wd)
F = {}
k = 14.7*sqrt(2); pj = lambda t: (k*t, k*t-4.9*t*t)
F['proj'] = row(fig((-6, 112), (-4, 30), (), [(par(pj, 0, 3*sqrt(2)),)], [(pj, .5, B, 1), (pj, 2.8, B, 1)], [(*pj(0), RED), (*pj(1), RED), (*pj(1.5*sqrt(2)), RED), (*pj(3*sqrt(2)), RED)], [(*pj(1), 't = 1', RED, 'end', -8, -6), (*pj(1.5*sqrt(2)), 't ≈ 2.12，最高點', RED, 'middle', 0, -10), (*pj(3*sqrt(2)), 't ≈ 4.24', RED, 'start', 4, -10)], [(k, '20.8'), (88.2, '88.2')], (), '拋射體的路徑，點上標的是時間（公尺、秒）', w=440), M=480)
e1 = lambda t: (t*t-4, t/2)
F['ex1'] = row(fig((-5.2, 6.4), (-2.1, 2.5), (), [(par(lambda y: (4*y*y-4, y), -1.55, 1.62), MU, 1), (par(e1, -2, 3),)], [(e1, -1.45, B, 1), (e1, .5, B, 1), (e1, 2.5, B, 1)], [(*e1(t), RED) for t in range(-2, 4)], [(0, -1, 't = −2', RED, 'start', 4, 19), (-3, -.5, '−1', RED, 'middle', 0, 18), (-4, 0, '0', RED, 'end', -7, -5), (-3, .5, '1', RED, 'middle', 0, -9), (0, 1, '2', RED, 'start', 7, 15), (5, 1.5, 't = 3', RED, 'middle', 0, -10)], (), (), '實線是曲線 C，虛線是整條拋物線 x = 4y² − 4', w=420), M=460)
e2 = lambda t: (1/sqrt(t+1), t/(t+1))
F['ex2'] = row(fig((-2.2, 2.4), (-3.3, 1.6), (), [([(x, 1-x*x) for x in R(-2.05, 0)], MU, 1), ([(x, 1-x*x) for x in R(.012, 2.05)],)], [(lambda t: e2(t), -.6, B, 1), (lambda t: e2(t), .8, B, 1)], [(1, 0, RED), (2, -3, RED), (.5, .75, RED)], [(1, 0, 't = 0', RED, 'start', 8, -8), (2, -3, 't = −3/4', RED, 'end', -8, 4), (.5, .75, 't = 3', RED, 'start', 9, -3), (0, 1, '取不到', AM, 'end', -9, -6)], [(-1, '−1')], (), '只有 x &gt; 0 的右半邊（實線）', w=320), )
F['ex2'] = F['ex2'].replace('</svg>', '<circle cx="154.0" cy="58.0" r="4.6" fill="#fff" stroke="#2c3e7a" stroke-width="2"/></svg>')
el = lambda t: (3*cos(t), 4*sin(t))
F['ex3'] = row(fig((-4, 4.4), (-4.8, 4.9), (), [(par(el, 0, 2*pi),)], [(el, .8, B, 1), (el, 2.5, B, 1), (el, 4.1, B, 1), (el, 5.6, B, 1)], [(3, 0, RED), (0, 4, RED)], [(3, 0, 'θ = 0', RED, 'start', 5, -8), (0, 4, 'θ = π/2', RED, 'start', 9, -7)], [(-3, '−3'), (3, '3')], [(-4, '−4'), (4, '4')], '逆時針走一圈', w=300))
e4 = lambda m: (-m/2, 1-m*m/4); f4 = lambda t: (t, 1-t*t)
tk = [(-2, '−2'), (2, '2')]
F['ex4'] = row(fig((-2.8, 2.9), (-3.6, 1.8), (), [(par(f4, -2.1, 2.1),)], [(f4, -1.5, B, 1), (f4, 1.5, B, 1)], [(*f4(t), RED) for t in (-2, -1, 0, 1, 2)], [(-2, -3, 't = −2', RED, 'start', 8, 4), (0, 1, 't = 0', RED, 'start', 8, -7), (2, -3, 't = 2', RED, 'end', -8, 4)], (), (), 'a. t = x，由左往右'), fig((-2.8, 2.9), (-3.6, 1.8), (), [(par(e4, -4.2, 4.2),)], [(e4, -3, B, 1), (e4, 3, B, 1)], [(*e4(m), RED) for m in (-4, -2, 0, 2, 4)], [(-2, -3, 'm = 4', RED, 'start', 8, 4), (-1, 0, 'm = 2', RED, 'end', -7, -7), (0, 1, 'm = 0', RED, 'start', 8, -7), (1, 0, 'm = −2', RED, 'start', 7, -7), (2, -3, 'm = −4', RED, 'end', -8, 4)], (), (), 'b. m 增加時由右往左'))
th = 2.0; cy = lambda t: (t-sin(t), 1-cos(t)); Px, Py = cy(th); O = (Px, 1)
F['cyc'] = row(fig((-.5, 7), (-.45, 2.6), (), [(par(cy, 0, 2*pi+.35),), ([(th+cos(t), 1+sin(t)) for t in R(0, 2*pi, 90)], MU, 0, 1.8), seg((Px, 1), (th, 1), RED), seg((Px, Py), (Px, 1), RED), seg((Px, 1), (Px, 0), AM, 1), seg((th, 1), (th, 0), AM, 1), seg((0, 0), (th, 0), G, 0, 5), seg((Px, Py), (th, 1), INK, 0, 1.6)], (), [(Px, Py, RED), (th, 1, INK)], [(Px, Py, 'P', RED, 'end', -7, -5, 15), (th, 1, 'C', INK, 'start', 8, 5, 15), (Px, 1, 'A', INK, 'end', -7, 5), (Px, 0, 'B', INK, 'middle', 0, 17), (th, 0, 'D', INK, 'middle', 0, 17), (0, 0, 'O', INK, 'end', -5, 16), (.62, 0, 'OD = aθ', G, 'middle', -2, -9), (pi, 2, '(πa, 2a)', B, 'start', 6, -8), (2*pi, 0, '2πa', INK, 'middle', 0, 17)], (), (), '綠色線段 OD 的長度等於滾過的弧長 aθ', w=460), M=520)
e32 = lambda t: (sqrt(t), (t*t-4)/4)
F['ex32'] = row(fig((-.9, 3), (-1.7, 4.4), (), [([(x, (x**4-4)/4) for x in R(0, 2.13)],), seg((1.45, -1.4), (2.15, 4.2))], (), [(2, 3, RED), (0, -1, RED)], [(2, 3, '(2, 3)，t = 4', RED, 'end', -9, -2), (1.62, 0, '斜率 8', G, 'start', 9, 14), (0, -1, 't = 0', RED, 'end', -7, 4)], [(1, '1')], [(1, '1'), (3, '3')], '切線（綠）在曲線下方，凹向上（兩軸單位不同）', w=300, h=300, eq=False))
pc = lambda t: (2*t-pi*sin(t), 2-pi*cos(t))
F['ex33'] = row(fig((-5.2, 5.4), (-2, 6.2), (), [(par(pc, -3.4, 3.4),), seg((-2.5, 2-1.25*pi), (2.6, 2+1.3*pi)), seg((2.5, 2-1.25*pi), (-2.6, 2+1.3*pi), PU)], [(pc, -2.6, B, 1), (pc, 0.02, B, 1), (pc, 2.6, B, 1)], [(0, 2, RED)], [(0, 2, '(0, 2)', RED, 'start', 14, 5), (2.5, 5.93, 't = π/2', G, 'end', -10, 0), (-2.5, 5.93, 't = −π/2', PU, 'start', 10, 0)], (), (), '同一點通過兩次，各有一條切線', w=340))
ep = lambda t: (5*cos(t)-cos(5*t), 5*sin(t)-sin(5*t)); ci = lambda r, a=0, b=0: [(a+r*cos(t), b+r*sin(t)) for t in R(0, 2*pi, 90)]; T = .62
F['epi'] = row(fig((-6.8, 7), (-6.6, 6.7), [(ci(4), '#f3f0e8')], [(ci(4), MU, 0, 1.5), (ci(1, 5*cos(T), 5*sin(T)), AM, 0, 1.8), (par(ep, 0, 2*pi, 400),), seg((5*cos(T), 5*sin(T)), ep(T), AM)], [(ep, 1.1, B, 1), (ep, 2.6, B, 1)], [(*ep(T), RED), (4, 0, INK), (0, 4, INK), (-4, 0, INK), (0, -4, INK)], [(4, 0, 't = 0', INK, 'end', -8, -7), (0, 4, 't = π/2', INK, 'middle', 0, 19)], (), (), '四個尖點把曲線分成相同的四段', w=330))
ar = lambda t: (3*cos(t), 3*sin(t)); zone = par(ar, -pi/3, pi/3)
F['cap'] = row(fig((-.8, 4), (-3.3, 3.5), [(zone, '#cfe5ea')], [(par(ar, -pi/3, 0), '#5a8f99', 1), ([(1.5+.35*cos(t), 1.5*sqrt(3)*sin(t)) for t in R(0, 2*pi)], '#5a8f99', 0, 1.6), (par(ar, 0, pi/3),)], [(ar, .5, B, 1)], [(3, 0, RED), (1.5, 1.5*sqrt(3), RED)], [(3, 0, 't = 0', RED, 'start', 6, -8), (1.5, 1.5*sqrt(3), 't = π/3', RED, 'start', 8, -4), (2.6, 1.6, 'C', B, 'start', 10, -4, 15)], [(1.5, '3/2')], (), '圓弧繞 x 軸轉，形成球面的一塊', w=280))
rg = (1, 2, 3)
F['pts'] = row(*[fig((-3.4, 3.7), (-3.4, 3.5), (), [seg((0, 0), P(r, t), B), *([ray(t, 3.3, MU)])], (), [(*P(r, t), RED)], [(*P(r, t), s, RED, a, dx, dy)], [(1, '1'), (2, '2'), (3, '3')], (), c, w=195, rings=rg, names=('', '')) for r, t, s, a, dx, dy, c in ((2, pi/3, '(2, π/3)', 'start', 9, 6, 'θ 逆時針量'), (3, -pi/6, '(3, −π/6)', 'end', -2, 22, 'θ 是負的，順時針量'), (3, 11*pi/6, '(3, 11π/6)', 'end', -2, 22, '和 (3, −π/6) 是同一點'))], m=170, M=250)
F['ex41'] = row(fig((-2.8, 2.9), (-1, 1.6), (), [seg((0, 0), (-2, 0), G), seg((0, 0), (1.5, sqrt(3)/2), G)], (), [(-2, 0, RED), (1.5, sqrt(3)/2, RED)], [(-2, 0, 'a. (−2, 0)', RED, 'middle', 6, -11), (1.5, sqrt(3)/2, 'b. (3/2, √3/2)', RED, 'middle', 4, -10), (.7, .4, 'r = √3', G, 'end', -6, -4), (-1, 0, 'r = 2', G, 'middle', 6, 18)], [(1, '1'), (2, '2')], (), '兩個點的位置', w=360))
F['ex42'] = row(fig((-2.2, 2.2), (-1.2, 2.5), (), [seg((0, 0), (-1, 1), G), seg((0, 0), (0, 2), G), seg((0, 0), (1.05, -1.05), AM, 1)], (), [(-1, 1, RED), (0, 2, RED), (1, -1, AM)], [(-1, 1, 'a. (−1, 1)', RED, 'middle', -6, -10), (0, 2, 'b. (0, 2)', RED, 'start', 9, 4), (1, -1, 'arctan 給的方向', AM, 'middle', -6, -10)], (), (), '橘色方向差了 π', w=330))
F['ex43'] = row(fig((-3, 3.2), (-3, 3.1), (), [(ci(2),)], (), (), (), [(2, '2')], (), 'a. r = 2', w=230), fig((-3, 3.2), (-3, 3.1), (), [seg(P(-3, pi/3), P(3, pi/3), B)], (), (), [(*P(2, pi/3), 'r &gt; 0', G, 'end', -10, 0), (*P(-2, pi/3), 'r &lt; 0', RED, 'start', 10, 8)], (), (), 'b. θ = π/3', w=230), fig((-3, 3.2), (-3, 3.1), (), [seg((1, -2.9), (1, 2.9), B)], (), (), (), [(1, '1')], (), 'c. r = sec θ', w=230), m=170, M=250)
r3 = lambda t: 2*cos(3*t)
def stage(j):
    s = [(pol(r3, pi*i/6, pi*(i+1)/6, 40), RED if i in (1, 2, 5) else B) for i in range(j)]; t = pi*j/6
    return fig((-2.3, 2.5), (-2.2, 2.2), (), s, [(lambda t: P(r3(t), t), t-.16, s[-1][1], 1)], (), (), [(2, '2')], (), f'0 ≤ θ ≤ {["", "π/6", "π/3", "π/2", "2π/3", "5π/6", "π"][j]}', w=190, names=('', ''))
F['rose6'] = row(*[stage(j) for j in range(1, 7)], m=135, M=205, box=';max-width:560px')
gs = lambda t: P(sin(t), t)
F['ee5'] = row(fig((-.95, .95), (-.22, 1.25), (), [(par(gs, 0, pi),), seg((-.5, 1), (.5, 1)), seg((-.6, 0), (.6, 0)), seg((.5, .1), (.5, .9), PU), seg((-.5, .1), (-.5, .9), PU)], [(gs, .4, B, 1), (gs, 2.1, B, 1)], [(0, 0, RED), (0, 1, RED), (.5, .5, RED), (-.5, .5, RED)], [(0, 1, 'θ = π/2', RED, 'start', 8, -8), (.5, .5, 'θ = π/4', RED, 'start', 8, 4), (-.5, .5, 'θ = 3π/4', RED, 'end', -8, 4), (0, 0, 'θ = 0、π', RED, 'middle', 0, 19)], (), (), '兩條水平切線（綠）、兩條鉛直切線（紫）', w=330))
cd = lambda t: P(2*(1-cos(t)), t); h = .9
F['ex46'] = row(fig((-4.7, 1.9), (-3.2, 3.3), (), [(par(cd, 0, 2*pi, 240),), *[seg((x-h, y), (x+h, y)) for x, y in (cd(2*pi/3), cd(4*pi/3))], *[seg((x, y-.7), (x, y+.7), PU) for x, y in (cd(pi/3), cd(pi), cd(5*pi/3))]], [(cd, 1.5, B, 1)], [(*cd(t), RED) for t in (pi/3, 2*pi/3, pi, 4*pi/3, 5*pi/3)]+[(0, 0, AM)], [(*cd(pi/3), '(1, π/3)', RED, 'start', 8, -6), (*cd(2*pi/3), '(3, 2π/3)', RED, 'middle', 0, -9), (*cd(pi), '(4, π)', RED, 'start', 9, -9), (*cd(4*pi/3), '(3, 4π/3)', RED, 'middle', 0, 20), (*cd(5*pi/3), '(1, 5π/3)', RED, 'start', 8, 14), (0, 0, '尖點', AM, 'end', -9, -7)], (), (), '水平切線綠色，鉛直切線紫色', w=360), M=400)
def g(f, a, b, t, L, w=170): return fig((-L[0], L[1]), (-L[2], L[3]), (), [(pol(f, a, b, 360),)], (), (), (), (), (), t, w=w, names=('', ''))
Q = (2.9, 2.9, 2.9, 2.9)
F['lima'] = row(g(lambda t: 1+2*cos(t), 0, 2*pi, 'a/b &lt; 1：有內圈', (1.6, 3.4, 2.5, 2.5)), g(lambda t: 1.5+1.5*cos(t), 0, 2*pi, 'a/b = 1：心臟線', (1.6, 3.4, 2.5, 2.5)), g(lambda t: 1.8+1.2*cos(t), 0, 2*pi, '1 &lt; a/b &lt; 2：凹陷', (1.6, 3.4, 2.5, 2.5)), g(lambda t: 2.1+.9*cos(t), 0, 2*pi, 'a/b ≥ 2：凸', (1.6, 3.4, 2.5, 2.5)), m=135, M=205)
W = (2.4, 2.4, 2.4, 2.4)
F['roses'] = row(g(lambda t: 2*cos(3*t), 0, pi, 'r = a cos 3θ：3 瓣', W), g(lambda t: 2*cos(4*t), 0, 2*pi, 'r = a cos 4θ：8 瓣', W), g(lambda t: 2*sin(5*t), 0, pi, 'r = a sin 5θ：5 瓣', W), g(lambda t: 2*sin(2*t), 0, 2*pi, 'r = a sin 2θ：4 瓣', W), m=135, M=205)
lem = lambda c: (lambda t: 2*sqrt(max(0, c(t))))
def lm(c, a, b, t): return fig((-2.4, 2.4), (-2.4, 2.4), (), [(pol(lem(c), a, b, 300),), (pol(lambda t: -lem(c)(t), a, b, 300),)], (), (), (), (), (), t, w=170, names=('', ''))
F['circ'] = row(g(lambda t: 2*cos(t), 0, pi, 'r = a cos θ', W), g(lambda t: 2*sin(t), 0, pi, 'r = a sin θ', W), lm(lambda t: sin(2*t), 0, pi/2, 'r² = a² sin 2θ'), lm(lambda t: cos(2*t), -pi/4, pi/4, 'r² = a² cos 2θ'), m=135, M=205)
ff = lambda t: 2+.5*sin(2.4*t); a0, b0 = .3, 1.35; reg = [(0, 0)]+pol(ff, a0, b0)
sec = [([(0, 0)]+[P(ff(a0+(b0-a0)*(i+.5)/5), t) for t in R(a0+(b0-a0)*i/5, a0+(b0-a0)*(i+1)/5, 12)], LB if i % 2 else LO) for i in range(5)]
ang = [(2.75*cos(b0), 2.75*sin(b0), 'θ = β', AM, 'start', 6, 4), (2.75*cos(a0), 2.75*sin(a0), 'θ = α', AM, 'middle', 0, 18)]
F['sector'] = row(fig((-.4, 3.1), (-.4, 3), [(reg, LB)], [(pol(ff, a0, b0),), ray(a0, 2.75), ray(b0, 2.75)], (), (), [*ang, (.75, .72, 'A', B, 'middle', 6, 0, 17)], (), (), '區域：曲線與兩條射線之間', w=270), fig((-.4, 3.1), (-.4, 3), sec, [(pol(ff, a0, b0),), ray(a0, 2.75), ray(b0, 2.75)], (), (), ang, (), (), '用 5 個圓扇形近似', w=270))
p3 = lambda t: 3*cos(3*t)
F['petal'] = row(fig((-2.7, 3.7), (-3, 3.1), [(pol(p3, -pi/6, pi/6), LB)], [(pol(p3, 0, pi, 240),), ray(pi/6, 3.2), ray(-pi/6, 3.2)], (), (), [(*P(3.2, pi/6), 'θ = π/6', AM, 'middle', 4, -8), (*P(3.2, -pi/6), 'θ = −π/6', AM, 'middle', 0, 19)], [(3, '3')], (), '一瓣夾在兩條射線之間', w=320))
l2 = lambda t: 1-2*sin(t)
F['lim2'] = row(fig((-2.5, 2.7), (-3.4, 1.5), [(pol(l2, 5*pi/6, 13*pi/6), LB), (pol(l2, pi/6, 5*pi/6), '#fff')], [(pol(l2, 5*pi/6, 13*pi/6),), (pol(l2, pi/6, 5*pi/6), RED), ray(pi/6, 2.2), ray(5*pi/6, 2.2)], (), (), [(*P(2.2, pi/6), 'θ = π/6', AM, 'middle', 0, -8), (*P(2.2, 5*pi/6), 'θ = 5π/6', AM, 'middle', 0, -8), (0, -2, '內圈（紅）r &lt; 0', RED, 'middle', 0, 6)], (), (), '要算的是藍色區域', w=320))
c6 = lambda t: -6*cos(t); ca = lambda t: 2-2*cos(t)
F['ex53'] = row(fig((-6.6, 1.7), (-3.4, 3.8), [(pol(c6, pi/2, 2*pi/3), LO), (([(0, 0)]+pol(ca, 2*pi/3, pi)), LB)], [(pol(c6, pi/2, 3*pi/2), G), (pol(ca, 0, 2*pi, 240),), ray(2*pi/3, 3.9)], (), [(*P(3, 2*pi/3), RED), (*P(3, 4*pi/3), RED), (0, 0, RED)], [(*P(3.9, 2*pi/3), 'θ = 2π/3', AM, 'middle', 6, -6), (-6, 0, '圓', G, 'start', 10, -16), (.45, .9, '心臟線', B, 'start', 8, -8), (0, 0, '極點', RED, 'start', 8, 17)], [(-4, '−4')], (), '上半：橘色用圓，藍色用心臟線', w=390), M=430)
F['card16'] = row(fig((-4.6, 1.4), (-2.9, 3), (), [(par(lambda t: P(ca(t), t), 0, 2*pi, 240),)], [(lambda t: P(ca(t), t), 1.6, B, 1), (lambda t: P(ca(t), t), 4.4, B, 1)], [(0, 0, RED), (-4, 0, RED)], [(-4, 0, 'θ = π', RED, 'start', 8, -8), (0, 0, 'θ = 0、2π', RED, 'middle', -34, 18)], (), (), 'r = 2 − 2 cos θ，走一圈', w=310))
F['torus'] = row(fig((-1.3, 1.4), (-.8, .9), [(ci(.5, .5), LB), (ci(.5, -.5), '#efece4')], [(ci(.5, .5),), (ci(.5, -.5), MU, 1), seg((0, -.75), (0, .82), AM, 1, 2)], (), [(.5, 0, RED)], [(.5, 0, '圓心', RED, 'middle', 0, -9), (0, -.7, '旋轉軸 θ = π/2', AM, 'start', 10, 2)], [(1, '1')], (), '圓繞 y 軸轉一圈，中間的洞縮成一點', w=340))
# 考古題
m8 = lambda t: (sqrt(t)+1, t-3)
F['m8'] = row(fig((-1.8, 4), (-3.8, 3.4), (), [([(x, (x-1)**2-3) for x in R(-1.4, 1)], MU, 1), ([(x, (x-1)**2-3) for x in R(1, 3.45)],)], [(m8, .8, B, 1), (m8, 3.2, B, 1)], [(1, -3, RED), (2, -2, RED), (3, 1, RED)], [(1, -3, 't = 0', RED, 'middle', 0, 18), (2, -2, 't = 1', RED, 'start', 8, 6), (3, 1, 't = 4', RED, 'start', 8, 6)], [(1, '1'), (3, '3')], (), '從 (1, −3) 出發往右上（實線）', w=290))
q7a, q7b = (lambda t: 1+cos(t)), (lambda t: cos(t))
F['q7'] = row(fig((-.7, 2.5), (-1.55, 1.6), [(pol(q7a, 0, 2*pi), LB), (pol(q7b, 0, pi), '#fff')], [(pol(q7a, 0, 2*pi, 240),), (pol(q7b, 0, pi), G)], (), (), [(1.5, 1.2, 'a(1 + cos θ)', B, 'middle', 10, -8), (.5, 0, 'a cos θ', G, 'middle', 0, -8)], [(1, 'a'), (2, '2a')], (), '心臟線之內、圓之外', w=310))
F['m11'] = row(fig((-4, 18.5), (-11.5, 12), [(pol(lambda t: 8+8*cos(t), 0, 2*pi), LB)], [(pol(lambda t: 8+8*cos(t), 0, 2*pi, 240),)], [(lambda t: P(8+8*cos(t), t), .9, B, 1)], [(16, 0, RED), (0, 8, RED), (0, -8, RED), (0, 0, RED)], [(16, 0, 'θ = 0', RED, 'end', -8, -8), (0, 8, 'θ = π/2', RED, 'end', -6, -6), (0, -8, 'θ = 3π/2', RED, 'end', -4, 18), (0, 0, 'π', RED, 'end', -8, -6)], [(16, '16')], (), '心臟線 r = 8(1 + cos θ)', w=320))
o3 = lambda t: 3*sin(t); s1 = lambda t: 1+sin(t)
F['q16'] = row(fig((-2.6, 2.7), (-.6, 3.4), [(pol(o3, pi/6, 5*pi/6)+pol(s1, 5*pi/6, pi/6), LB)], [(pol(o3, 0, pi), G), (pol(s1, 0, 2*pi, 240),), ray(pi/6, 2.2), ray(5*pi/6, 2.2)], (), [(*P(1.5, pi/6), RED), (*P(1.5, 5*pi/6), RED)], [(*P(2.2, pi/6), 'π/6', AM, 'start', 3, -4), (*P(2.2, 5*pi/6), '5π/6', AM, 'end', -3, -4), (1.2, 2.5, '3 sin θ', G, 'start', 6, 0), (0, 1.55, '1 + sin θ', B, 'middle', 0, 4)], (), (), '圓之內、心臟線之外', w=310))
as_ = lambda t: sin(t)
F['m6'] = row(fig((-.85, 2.35), (-1.45, 1.5), [(pol(as_, 0, pi/2), LO), ([(0, 0)]+pol(q7a, pi/2, pi), LB)], [(pol(q7a, 0, 2*pi, 240),), (pol(as_, 0, pi), G)], (), [(0, 1, RED), (0, 0, RED)], [(0, 1, 'θ = π/2', RED, 'end', -7, -7), (1.5, 1.2, 'a(1 + cos θ)', B, 'middle', 0, -10), (.5, .5, 'a sin θ', G, 'start', 8, 4)], [(2, '2a')], (), '右半用圓（橘），左半用心臟線（藍）', w=310))
f8 = lambda t: 4*cos(t); two = lambda t: 2
F['q8c'] = row(fig((-2.5, 4.7), (-2.5, 2.7), [(pol(f8, -pi/3, pi/3)+pol(two, pi/3, -pi/3), LB)], [(ci(2),), (pol(f8, 0, pi), G), ray(pi/3, 2.9), ray(-pi/3, 2.9)], (), [(*P(2, pi/3), RED), (*P(2, -pi/3), RED)], [(*P(2.9, pi/3), 'θ = π/3', AM, 'start', 6, 6), (*P(2.9, -pi/3), 'θ = −π/3', AM, 'start', 6, 2), (3.3, 1.5, '4 cos θ', G, 'start', 12, -4), (-1.4, 1.4, 'r = 2', B, 'end', -4, -4)], [(2, '2'), (4, '4')], (), '圓 4 cos θ 之內、圓 r = 2 之外', w=350))
F['q5a'] = row(fig((-.9, 3), (-.9, 2.9), (), [([(1+sqrt(2)*cos(t), 1+sqrt(2)*sin(t)) for t in R(0, 2*pi, 120)],)], (), [(1, 1, RED), (0, 0, AM), (2, 0, AM), (0, 2, AM)], [(1, 1, '圓心 (1, 1)', RED, 'middle', 0, -9), (0, 0, '極點', AM, 'start', 8, -6)], [(2, '2')], [(2, '2')], '通過極點的圓', w=270))
if __name__ == '__main__':
    (HERE/'polar.svg').write_text(hero()); md = HERE.parent/'polar.md'
    (HERE.parent.parent/'tools/test-runs/polar/figs.html').write_text('<meta charset="utf-8"><body style="width:1200px;margin:8px;font-family:sans-serif;columns:2">'+hero().replace('<svg', '<svg style="background:#2b3f73;width:480px"')+''.join(f'<div style="break-inside:avoid"><b>{k}</b>{v}</div>' for k, v in F.items()))
    if md.exists():
        t = md.read_text(); use = re.findall(r'<figure data-fig="(\w+)"', t); t = re.sub(r'<figure data-fig="(\w+)"[^\n]*</figure>', lambda m: f'<figure data-fig="{m[1]}" style="margin:0">{F[m[1]]}</figure>', t); md.write_text(t); print('圖', len(use), '沒用到', set(F)-set(use))
