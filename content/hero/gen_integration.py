"""integration 頁的圖：橫幅 integration.svg，以及內文 <figure data-fig="名稱"> 的小圖（全部由函數算座標）。
重畫：.venv/bin/python content/hero/gen_integration.py，再執行 tools/build.py integration。"""
import pathlib, re
from math import pi, sin, cos, sqrt
HERE = pathlib.Path(__file__).resolve().parent
R = lambda a, b, n=80: [a+(b-a)*i/n for i in range(n+1)]
B, RED, G, AM, GR = '#2c3e7a', '#c0392b', '#1a6b4a', '#a86b07', '#6d685d'; POS, NEG, YEL = '#dfe7f5', '#f7d9d3', '#f7e3bd'
def fig(xr, yr, title, area=(), rects=(), curves=(), labels=(), xt=(), yt=(), dots=(), w=300, h=230, names=('x', 'y'), eq=False):
    """area: [(點列, 色)]；rects: [(x0, x1, 高, 色)]；curves: [(點列, 色, 虛線)]；labels: (x, y, 字, 色, 對齊, dx, dy)；xt/yt: [(值, 字)]；dots: (x, y, 色)"""
    p = 26
    if eq: h = round((w-2*p)*(yr[1]-yr[0])/(xr[1]-xr[0])+2*p)
    X = lambda v: p+(v-xr[0])/(xr[1]-xr[0])*(w-2*p); Y = lambda v: h-p-(v-yr[0])/(yr[1]-yr[0])*(h-2*p); d = lambda q: 'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in q)
    tx = lambda x, y, s, c=B, a='middle', dx=0, dy=0, z=13: f'<text x="{X(x)+dx:.0f}" y="{Y(y)+dy:.0f}" font-size="{z}" font-weight="600" fill="{c}" text-anchor="{a}" paint-order="stroke" stroke="#fff" stroke-width="4">{s}</text>'
    o = ''.join(f'<path d="{d(q)}Z" fill="{c}"/>' for q, c in area)
    o += ''.join(f'<path d="{d([(a, 0), (a, t), (b, t), (b, 0)])}Z" fill="{c}" stroke="{RED if t < 0 else B}" stroke-width="1"/>' for a, b, t, c in rects)
    o += f'<path d="M{X(xr[0]):.1f} {Y(0):.1f}H{X(xr[1]):.1f}M{X(0):.1f} {Y(yr[0]):.1f}V{Y(yr[1]):.1f}" stroke="#77716a" fill="none"/>'
    o += ''.join(f'<path d="{d(c[0])}" stroke="{c[1] if len(c) > 1 else B}" stroke-width="{1.6 if len(c) > 2 else 2.4}" fill="none"{chr(32)+"stroke-dasharray="+chr(34)+"5 4"+chr(34) if len(c) > 2 else ""}/>' for c in curves)
    o += ''.join(f'<path d="M{X(v):.1f} {Y(0):.1f}v4" stroke="#77716a"/>'+tx(v, 0, s, GR, dy=17, z=12) for v, s in xt)+''.join(tx(0, v, s, GR, 'end', -6, 4, 12) for v, s in yt)
    o += ''.join(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="4" fill="{c}"/>' for a, b, c in dots)+''.join(tx(*l) for l in labels)
    o += tx(xr[1], 0, names[0], '#1a1a2e', 'end', 14, -6)+tx(0, yr[1], names[1], '#1a1a2e', 'start', 7, 2)
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="width:100%;max-width:{w+40}px;background:#fff;border:1px solid #e8e2d6;border-radius:8px">{o}</svg>', title
def row(*F): return '<div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0">'+''.join(f'<div style="flex:1 1 {200 if len(F) > 2 else 240}px;max-width:{440 if len(F) == 1 else 340}px;text-align:center">{s}<div style="font-size:.88rem;color:#55504a;margin-top:.3rem">{t}</div></div>' for s, t in F)+'</div>'
cv = lambda f, a, b, n=80: [(x, f(x)) for x in R(a, b, n)]
under = lambda f, a, b, c=POS: ([(a, 0), *cv(f, a, b), (b, 0)], c)
sums = lambda f, a, b, n, r, c=POS: [(a+(b-a)*i/n, a+(b-a)*(i+1)/n, f(a+(b-a)*(i+r)/n), c) for i in range(n)]
F = {}
F['lines'] = row(fig((-2.4, 2.4), (-2.6, 4.6), 'y = 2x + C，C = −1、0、2', curves=[(cv(lambda x: 2*x+c, max(-2.3, (-2.5-c)/2), min(2.3, (4.4-c)/2), 2), k) for c, k in ((-1, G), (0, B), (2, RED))], labels=[(1.05, 4.1, 'C = 2', RED, 'end', -10, 0), (1.35, 2.7, 'C = 0', B, 'end', -6, -12), (1.7, 2.4, 'C = −1', G, 'start', 8, 6)], xt=[(-2, '−2'), (-1, '−1'), (1, '1'), (2, '2')], yt=[(2, '2'), (4, '4')], w=360, h=280))
rc = lambda c: lambda x: -1/x+c
F['recip'] = row(fig((-.25, 3.4), (-3.2, 4.2), 'F(x) = −1/x + C，紅色是通過 (1, 0) 的特解', curves=[(cv(rc(c), max(.12, 1/(c+3.1)), 3.3), '#9aa3b5' if c != 1 else RED) for c in (-1, 0, 2, 3, 4, 1)], labels=[(3.3, rc(c)(3.3), f'C = {c}'.replace('-', '−'), RED if c == 1 else GR, 'end', 0, -5, 12) for c in (1, 2, 3, 4)]+[(3.3, rc(c)(3.3), f'C = {c}'.replace('-', '−'), GR, 'end', 0, 15, 12) for c in (-1, 0)]+[(1, 0, '(1, 0)', RED, 'start', 8, 18)], xt=[(2, '2')], dots=[(1, 0, RED)], w=380, h=330))
f5 = lambda x: 5-x*x; tk5 = [(2*i/5, f'{2*i}/5') for i in range(1, 6)]
F['rect5'] = row(fig((-.2, 2.3), (-.4, 5.6), '右端點：總和 6.48', [under(f5, 0, 2, NEG)], sums(f5, 0, 2, 5, 1), [(cv(f5, 0, 2.12),)], xt=tk5, yt=[(1, '1'), (3, '3'), (5, '5')], h=260), fig((-.2, 2.3), (-.4, 5.6), '左端點：總和 8.08', [], sums(f5, 0, 2, 5, 0), [(cv(f5, 0, 2.12),)], xt=tk5, yt=[(1, '1'), (3, '3'), (5, '5')], h=260))
sq = lambda x: x*x; t2 = [(1, '1'), (2, '2')]
F['x2sums'] = row(fig((-.3, 2.4), (-.4, 4.6), '下和：左端點，n = 8', [under(sq, 0, 2, NEG)], sums(sq, 0, 2, 8, 0), [(cv(sq, -.2, 2.1),)], [(1.5, 2.25, 'y = x²', B, 'end', -10, -4)], t2, [(2, '2'), (4, '4')], h=250), fig((-.3, 2.4), (-.4, 4.6), '上和：右端點，n = 8', [], sums(sq, 0, 2, 8, 1), [(cv(sq, -.2, 2.1),)], [(1.25, 1.9, 'y = x²', B, 'end', -10, -8)], t2, [(2, '2'), (4, '4')], h=250))
cu = lambda x: x**3
F['cube'] = row(fig((-.2, 1.3), (-.15, 1.25), 'y = x³ 在 [0, 1] 下的面積是 1/4', [under(cu, 0, 1)], [(.7, .8, .8**3, '#a9bfe6')], [(cv(cu, -.2, 1.07),), ([(0, 1), (1, 1), (1, 0)], GR, 1)], [(.85, .62, 'y = x³', B, 'end', -10, -6), (1, 1, '(1, 1)', RED, 'start', 8, 6)], [(1, '1')], [(1, '1')], [(1, 1, RED)], h=270))
F['par12'] = row(fig((-.3, 2.6), (-.6, 4.6), 'y = 4 − x²，從 x = 1 到 x = 2', [under(lambda x: 4-x*x, 1, 2)], [(1.4, 1.5, 1.75, '#a9bfe6')], [(cv(lambda x: 4-x*x, -.2, 2.12),), ([(1, 0), (1, 3)],), ([(1, 3), (2, 0)], GR, 1)], [(.85, 3.3, 'y = 4 − x²', B, 'start', 12, -8)], t2, [(3, '3'), (4, '4')], h=260))
ln = lambda x: 2*x
F['neg'] = row(fig((-2.6, 1.7), (-4.6, 2.8), 'y = 2x 在 [−2, 1]：右邊加，左邊減', [under(ln, -2, 0, NEG), under(ln, 0, 1)], [], [(cv(ln, -2.25, 1.3, 2),), ([(-2, 0), (-2, -4)], RED), ([(1, 0), (1, 2)],)], [(-1.35, -1.1, '−4', RED, 'middle', 0, 0, 17), (.7, .5, '+1', B, 'middle', 0, 0, 15), (1.15, 2.3, 'y = 2x', B, 'end', -12, 0), (-2, 0, '−2', GR, 'middle', 0, -7, 12)], [(1, '1')], [], w=360, h=280)); 
ci = lambda x: sqrt(max(0, 4-x*x)); fine = [(-2*cos(t), 2*sin(t)) for t in R(0, pi)]
F['geo'] = row(fig((-.4, 3.6), (-.7, 6), '(a) 長方形，面積 8', [under(lambda x: 4, 1, 3)], [], [([(1, 0), (1, 4), (3, 4), (3, 0)],)], [(2, 2, '8', B, 'middle', 0, 4, 17)], [(1, '1'), (3, '3')], [(4, '4')], h=240), fig((-.4, 3.6), (-.7, 6), '(b) 梯形，面積 21/2', [under(lambda x: x+2, 0, 3)], [], [([(0, 0), (0, 2), (3, 5), (3, 0)],)], [(1.6, 1.6, '21/2', B, 'middle', 0, 4, 17), (3, 5, '高 5', GR, 'end', -8, -2)], [(3, '3')], [(2, '2')], h=240),
  fig((-2.6, 2.6), (-.7, 2.8), '(c) 半圓，面積 2π', [([(-2, 0), *fine], POS)], [], [(fine,), ([(-2, 0), (2, 0)],)], [(0, .8, '2π', B, 'middle', 22, 0, 17)], [(-2, '−2'), (2, '2')], [], eq=True))
F['abs'] = row(fig((-1.4, 1.4), (-.25, 1.4), 'y = |x|：兩個三角形，各是 1/2', [under(abs, -1, 0), under(abs, 0, 1)], [], [([(-1.25, 1.25), (0, 0), (1.25, 1.25)],), ([(-1, 0), (-1, 1)],), ([(1, 0), (1, 1)],)], [(-.72, .22, '1/2', B), (.72, .22, '1/2', B), (.5, .5, 'y = x', B, 'end', -8, -8), (-.5, .5, 'y = −x', B, 'start', 8, -8)], [(-1, '−1'), (1, '1')], [], w=360, h=230))
q = lambda x: -(x-1)*(x-3)
F['par13'] = row(fig((-.3, 3.6), (-.35, 1.35), 'y = −x² + 4x − 3 的拱形', [under(q, 1, 3)], [], [(cv(q, .87, 3.13),), ([(1, 0), (1, 1), (3, 1), (3, 0)], GR, 1), ([(1, 0), (2, 1), (3, 0)], G, 1)], [(2, .4, '4/3', B, 'middle', 0, 0, 17), (2, 1, '(2, 1)', RED, 'middle', 0, -9)], [(1, '1'), (2, '2'), (3, '3')], [(1, '1')], [(2, 1, RED)], w=360, h=230))
f2 = lambda x: abs(2*x-1)
F['abs2'] = row(fig((-.3, 2.4), (-.5, 3.6), 'y = |2x − 1| 在 x = 1/2 轉折', [([(0, 0), (0, 1), (.5, 0)], YEL), ([(.5, 0), (2, 3), (2, 0)], POS)], [], [([(-.2, 1.4), (.5, 0), (2.15, 3.3)],), ([(2, 0), (2, 3)],)], [(.16, .3, '1/4', AM, 'middle', 0, 4), (1.55, .8, '9/4', B, 'middle', 0, 0, 16), (1.4, 1.8, 'y = 2x − 1', B, 'end', -10, -4)], [(.5, '1/2'), (2, '2')], [(1, '1'), (3, '3')], w=340, h=260))
qd = lambda x: 2*x*x-3*x+2
F['quad'] = row(fig((-.4, 2.5), (-.6, 4.8), 'y = 2x² − 3x + 2 全部在 x 軸上方', [under(qd, 0, 2)], [], [(cv(qd, -.25, 2.12),), ([(2, 0), (2, 4)],)], [(1.4, .7, '10/3', B, 'middle', 0, 0, 17), (1.75, 2.9, 'y = 2x² − 3x + 2', B, 'end', -8, -6)], t2, [(2, '2'), (4, '4')], [(.75, .875, RED)], w=340, h=270))
g = lambda x: 2+1.15*sin(1.7*x-2.2)-.15*x; lo, hi = min(g(x) for x in R(0, 3)), max(g(x) for x in R(0, 3)); av = sum(g(3*(i+.5)/400) for i in range(400))/400
mv = lambda k, t: fig((-.35, 3.5), (-.45, 3.6), t, [under(g, 0, 3, NEG), ([(0, 0), (0, k), (3, k), (3, 0)], POS)], [], [(cv(g, 0, 3),), ([(0, 0), (0, k), (3, k), (3, 0)], GR)], [], [(0, 'a'), (3, 'b')], [], h=210)
F['mvt3'] = row(mv(lo, '內接長方形：太小'), mv(av, '均值長方形：剛好相等'), mv(hi, '外接長方形：太大'))
a3 = lambda x: 3*x*x-2*x
F['avg'] = row(fig((-.5, 4.6), (-5, 44), '高 16 的長方形，和曲線下的面積相同', [under(a3, 1, 4, NEG), ([(1, 0), (1, 16), (8/3, 16), *cv(a3, 8/3, 1)], YEL), ([(1, 0), *cv(a3, 1, 8/3), (4, 16), (4, 0)], POS)], [], [(cv(a3, .7, 4.05),), ([(1, 0), (1, 16), (4, 16), (4, 0)], G)], [(8/3, 16, 'c = 8/3', RED, 'end', -4, -10), (1.5, 16, '16', G, 'middle', -36, -8), (3.6, 32, 'y = 3x² − 2x', B, 'end', -8, -6)], [(1, '1'), (4, '4')], [(40, '40')], [(8/3, 16, RED)], w=380, h=290))
cf = lambda x, s, v: fig((-.12, 1.85), (-.16, 1.25), f'F({s}) = {v}', [under(cos, 0, x)] if x else [], [], [(cv(cos, 0, max(x, .001)),), (cv(cos, x, pi/2), B, 1)], [], [(x, s)] if x else [], [(1, '1')], [], w=240, h=180, names=('t', 'y'))
F['cosF'] = row(cf(0, '0', '0'), cf(pi/6, 'π/6', '1/2'), cf(pi/4, 'π/4', '√2/2'), cf(pi/3, 'π/3', '√3/2'), cf(pi/2, 'π/2', '1'))
v = lambda t: (t-1)*(t-4)*(t-5)
F['vel'] = row(fig((-.5, 5.7), (-3, 7.4), 'v(t)：[1, 4] 往右，[4, 5] 往左', [under(v, 1, 4), under(v, 4, 5, NEG)], [], [(cv(v, .84, 5.35),)], [(2.4, 2.2, '45/4', B, 'middle', 0, 0, 17), (4.5, -1.5, '7/12', RED, 'middle', 0, 12), (2.7, 6.2, 'v = t³ − 10t² + 29t − 20', B, 'start', 0, -8, 12)], [(1, '1'), (4, '4'), (5, '5')], [(4, '4')], w=400, h=280, names=('t', 'v')))
st = lambda x: 1.7+.45*sin(1.6*x+.6)
F['strip'] = row(fig((-.4, 4.4), (-.4, 3), '細長條的面積大約是 f(x)·h', [under(st, .4, 2.7), under(st, 2.7, 3.05, YEL)], [], [(cv(st, .4, 4),), ([(2.7, 0), (2.7, st(2.7)), (3.05, st(2.7)), (3.05, 0)], AM), ([(.4, 0), (.4, st(.4))], GR)], [(1.5, .8, '面積 A(x)', B, 'middle', 0, 0, 15), (3.1, .8, '多出來的部分', AM, 'start', 6, 0), (2.7, .35, '高 f(x)', B, 'end', -6, 0), (3.6, st(3.6), 'y = f(x)', B, 'start', -14, -14)], [(2.7, 'x'), (3.05, '')], [], w=420, h=250), )
F['strip'] = F['strip'].replace('font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4"></text>', 'font-size="12" font-weight="600" fill="#6d685d" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x + h</text>')
F['sub9'] = row(fig((-.4, 5.6), (-.8, 5.6), 'x 從 1 到 5：y = x/√(2x − 1)', [under(lambda x: x/sqrt(2*x-1), 1, 5)], [], [(cv(lambda x: x/sqrt(2*x-1), .62, 5.4),)], [(3, .7, '16/3', B, 'middle', 0, 4, 16)], [(1, '1'), (5, '5')], [(1, '1'), (5, '5')], h=250), fig((-.4, 5.6), (-.8, 5.6), 'u 從 1 到 3：y = (u² + 1)/2', [under(lambda x: (x*x+1)/2, 1, 3, '#dcefe5')], [], [(cv(lambda x: (x*x+1)/2, 0, 3.15), G)], [(2.2, 1, '16/3', G, 'middle', 0, 4, 16)], [(1, '1'), (3, '3')], [(1, '1'), (5, '5')], h=250, names=('u', 'y')))
od = lambda x: sin(x)**3*cos(x)+sin(x)*cos(x)
F['odd'] = row(fig((-1.8, 1.8), (-1, 1), '兩塊面積都是 3/4，一正一負', [under(od, -pi/2, 0, NEG), under(od, 0, pi/2)], [], [(cv(od, -pi/2, pi/2),)], [(.95, .28, '+3/4', B, 'middle', 0, 0, 15), (-.95, -.32, '−3/4', RED, 'middle', 0, 0, 15)], [(pi/2, 'π/2'), (-pi/2, '−π/2')], [], w=380, h=250))
def hero():
    """上：曲線下的長方形；下：累積函數。兩條紅線對齊同一個 x。"""
    f = lambda t: 1.25+.75*sin(1.25*t-.4); A = lambda x: 1.25*x-.6*(cos(1.25*x-.4)-cos(.4)); X = lambda t: 50+t*80; Y1 = lambda y: 158-y*62; Y2 = lambda y: 300-y*17.5; x0 = 3.2
    pth = lambda p, c, w, e='': '<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)+f'" stroke="{c}" stroke-width="{w}" fill="none"{e}/>'; T = lambda x, y, s, c='#fff', z=17, a='start': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
    n = 16; o = ''.join(f'<rect x="{X(x0*i/n):.1f}" y="{Y1(f(x0*(i+.5)/n)):.1f}" width="{x0/n*80:.1f}" height="{f(x0*(i+.5)/n)*62:.1f}" fill="#5f97d3" stroke="#1d3558" stroke-width="1"/>' for i in range(n))
    ax = '<path d="M40 158H440M50 172V20M40 300H440M50 312V186" stroke="rgba(255,255,255,.6)" stroke-width="1.5" fill="none"/>'
    s = f(x0)*17.5/80; tl = [(X(x0)-62, Y2(A(x0))+62*s), (X(x0)+62, Y2(A(x0))-62*s)]
    o += ax+pth([(X(t), Y1(f(t))) for t in R(0, 4.7)], '#cfe6fb', 3)+pth([(X(t), Y2(A(t))) for t in R(0, 4.7)], '#7fe0ac', 3)+pth(tl, '#f5b041', 2.4)
    o += pth([(X(x0), Y1(f(x0))), (X(x0), 300)], '#ff9a8a', 2, ' stroke-dasharray="5 5"')+''.join(f'<circle cx="{X(x0):.1f}" cy="{y:.1f}" r="5.5" fill="#ff9a8a"/>' for y in (Y1(f(x0)), Y2(A(x0))))
    return f'<svg class="hero-art" viewBox="0 0 480 330" role="img" aria-label="上圖曲線下的面積，等於下圖累積函數的高度">{o}{T(330, 34, "y = f(t)", "#cfe6fb")}{T(64, 212, "F(x) = 面積", "#7fe0ac")}{T(X(x0)+8, 318, "x", "#ff9a8a")}{T(382, 262, "斜率 = f(x)", "#f5b041", 16, "middle")}</svg>'
if __name__ == '__main__':
    (HERE/'integration.svg').write_text(hero()); md = HERE.parent/'integration.md'; t = md.read_text(); use = re.findall(r'<figure data-fig="(\w+)"', t)
    md.write_text(re.sub(r'<figure data-fig="(\w+)"[^\n]*</figure>', lambda m: f'<figure data-fig="{m[1]}" style="margin:0">{F[m[1]]}</figure>', t)); print('圖', len(use), '沒用到', set(F)-set(use))
