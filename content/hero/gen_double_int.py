"""double_int 頁的圖：橫幅 double_int.svg，以及內文 <figure data-fig="名稱"> 裡的區域小圖（全部由函數算座標）。
重畫：.venv/bin/python content/hero/gen_double_int.py，再執行 tools/build.py double_int。"""
import math, pathlib, re
from math import pi, sin, cos, sqrt, exp, log
HERE = pathlib.Path(__file__).resolve().parent
R = lambda a, b, n=60: [a+(b-a)*i/n for i in range(n+1)]
# ---- 橫幅：z = 1 − x²/2 − y²/2 底下的 6×6 根柱子（等角投影，由後往前畫） ----
def hero():
    N, S, Z = 6, 150, 168; ox, oy = 240, 122; cx, cy = cos(pi/6), sin(pi/6)
    P = lambda x, y, z: (ox+(y-x)*S*cx, oy+(x+y)*S*cy*.92-z*Z+66); f = lambda x, y: 1-x*x/2-y*y/2
    poly = lambda q, c: '<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in q)+f'Z" fill="{c}" stroke="#16324a" stroke-width="1"/>'
    o = ''
    for i in range(N):
        for j in range(N):
            a, b, s = i/N, j/N, 1/N; h = f(a+s/2, b+s/2); hot = (i, j) == (3, 3); T = ('#f5b041', '#d08a1e', '#b87312') if hot else ('#cfe6fb', '#7cb4e6', '#4f88c4')
            o += poly([P(a, b, h), P(a+s, b, h), P(a+s, b+s, h), P(a, b+s, h)], T[0])+poly([P(a+s, b, h), P(a+s, b+s, h), P(a+s, b+s, 0), P(a+s, b, 0)], T[1])+poly([P(a, b+s, h), P(a+s, b+s, h), P(a+s, b+s, 0), P(a, b+s, 0)], T[2])
    ln = lambda p, c, w: '<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in p)+f'" stroke="{c}" stroke-width="{w}" fill="none"/>'
    o += ln([P(1, t, f(1, t)) for t in R(0, 1)], '#f5b041', 2.6)+ln([P(t, 1, f(t, 1)) for t in R(0, 1)], '#f5b041', 2.6)
    ax = ln([P(1, 0, 0), P(1.28, 0, 0)], 'rgba(255,255,255,.7)', 1.6)+ln([P(0, 1, 0), P(0, 1.28, 0)], 'rgba(255,255,255,.7)', 1.6)+ln([P(0, 0, 1), P(0, 0, 1.17)], 'rgba(255,255,255,.7)', 1.6)
    t = lambda p, s, d=(0, 0), z=17, c='#fff', a='middle': f'<text x="{p[0]+d[0]:.0f}" y="{p[1]+d[1]:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
    return f'<svg class="hero-art" viewBox="0 0 {W0} {H0}" role="img" aria-label="曲面底下的 36 根柱子，體積總和逼近二重積分">{ax}{o}{t(P(1.33, 0, 0), "x", (-4, 6))}{t(P(0, 1.33, 0), "y", (4, 6))}{t(P(0, 0, 1.17), "z", (14, 6))}{t((462, 40), "Σ f(xᵢ, yᵢ) ΔAᵢ", z=19, c="#f5b041", a="end")}</svg>'
W0, H0 = 480, 330
# ---- 內文小圖 ----
B, RED, G, PU, AM = '#2c3e7a', '#c0392b', '#1a6b4a', '#8e44ad', '#a86b07'
def fig(xr, yr, region, curves=(), strips=(), labels=(), ticks=((), ()), title='', w=300, h=250, eq=False, names=('x', 'y')):
    p = 24
    if eq: h = round((w-2*p)*(yr[1]-yr[0])/(xr[1]-xr[0])+2*p)
    X = lambda v: p+(v-xr[0])/(xr[1]-xr[0])*(w-2*p); Y = lambda v: h-p-(v-yr[0])/(yr[1]-yr[0])*(h-2*p); d = lambda q: 'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in q)
    tx = lambda x, y, s, c, a='middle', dx=0, dy=0, z=13: f'<text x="{X(x)+dx:.0f}" y="{Y(y)+dy:.0f}" font-size="{z}" font-weight="600" fill="{c}" text-anchor="{a}" paint-order="stroke" stroke="#fff" stroke-width="4">{s}</text>'
    o = ''.join(f'<path d="{d(q)}Z" fill="{c}"/>' for q, c in (region if isinstance(region[0], tuple) and isinstance(region[0][1], str) else [(region, '#dfe7f5')]))
    o += f'<path d="M{X(xr[0]):.1f} {Y(0):.1f}H{X(xr[1]):.1f}M{X(0):.1f} {Y(yr[0]):.1f}V{Y(yr[1]):.1f}" stroke="#77716a" fill="none"/>'
    o += ''.join(f'<path d="{d(q)}" stroke="{c}" stroke-width="{2.4 if not ds else 1.6}" fill="none"{" stroke-dasharray=" + chr(34) + "5 4" + chr(34) if ds else ""}/>' for q, c, ds in ((*c, B, 0)[:3] if len(c) == 1 else (*c, 0)[:3] for c in curves))
    for q in strips: o += f'<path d="{d(q)}" stroke="{RED}" stroke-width="7" fill="none" opacity=".85"/>'
    o += ''.join(tx(v, 0, s, '#6d685d', dy=16, z=12) for v, s in ticks[0])+''.join(tx(0, v, s, '#6d685d', 'end', -6, 4, 12) for v, s in ticks[1])+''.join(tx(*l) for l in labels)
    o += tx(xr[1], 0, names[0], '#1a1a2e', 'end', 8, -6)+tx(0, yr[1], names[1], '#1a1a2e', 'start', 7, 6)
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="width:100%;max-width:{w+40}px;background:#fff;border:1px solid #e8e2d6;border-radius:8px">{o}</svg>', title
def row(*F): return '<div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0">'+''.join(f'<div style="flex:1 1 240px;max-width:340px;text-align:center">{s}<div style="font-size:.88rem;color:#55504a;margin-top:.3rem">{t}</div></div>' for s, t in F)+'</div>'
L = lambda *p: list(p)
pol = lambda f, a, b, n=120: [(f(t)*cos(t), f(t)*sin(t)) for t in R(a, b, n)]
def pair(xr, yr, reg, cur, lab, tick, v, hz, tv, th, **k):
    return row(fig(xr, yr, reg, cur, [v], lab, tick, tv, **k), fig(xr, yr, reg, cur, [hz], lab, tick, th, **k))
F = {}
tri = L((1, 1), (2, 1), (2, 2)); F['ex2'] = row(fig((-.2, 2.5), (-.2, 2.5), tri, [(L((0, 0), (2.4, 2.4)),), (L(*tri, tri[0]),)], [L((1.6, 1), (1.6, 1.6))], [(2.2, 2.32, 'y = x', B, 'end', -8, 0), (1.5, 1, 'y = 1', B, 'middle', 0, 18)], ([(1, '1'), (2, '2')], [(1, '1'), (2, '2')]), '鉛直切片：1 ≤ y ≤ x，x 從 1 到 2', eq=True))
rect = L((1, .8), (3.4, .8), (3.4, 2.4), (1, 2.4)); F['rect'] = row(fig((-.4, 4), (-.4, 3), rect, [(L(*rect, rect[0]),)], [L((2, .8), (2, 2.4))], (), ([(1, 'a'), (3.4, 'b')], [(.8, 'c'), (2.4, 'd')]), '矩形 a ≤ x ≤ b，c ≤ y ≤ d', eq=True))
sc = [(x, sin(x)) for x in R(pi/4, 5*pi/4)]+[(x, cos(x)) for x in R(5*pi/4, pi/4)]
F['sincos'] = row(fig((-.4, 5.2), (-1.35, 1.4), sc, [([(x, sin(x)) for x in R(0, 5, 90)],), ([(x, cos(x)) for x in R(0, 5, 90)], G)], [L((2.2, cos(2.2)), (2.2, sin(2.2)))], [(1.9, 1.02, 'sin x', B, 'start', 8, -8), (4.72, .1, 'cos x', G, 'end', -8, -8)], ([(pi/4, 'π/4'), (5*pi/4, '5π/4')], [(1, '1'), (-1, '−1')]), 'sin x 在上，cos x 在下', w=440, h=250))
par = lambda x: 4*x-x*x; r1 = [(x, 6-3*x) for x in R(1, 2)]+[(x, par(x)) for x in R(2, 1)]; r2 = [(2, 0), (4, 0)]+[(x, par(x)) for x in R(4, 2)]
F['ex6'] = row(fig((-.4, 4.6), (-.6, 4.6), [(r1, '#f7e3bd'), (r2, '#dfe7f5')], [([(x, par(x)) for x in R(0, 4)],), (L((.5, 4.5), (2.15, -.45)), G), (L((2, 0), (2, 4)), AM, 1)], [L((1.5, 1.5), (1.5, par(1.5))), L((3, 0), (3, 3))], [(3.35, 2.4, 'y = 4x − x²', B, 'end', 66, -26), (.62, 4.2, 'y = 6 − 3x', G, 'start', 6, 0), (1.55, 3.1, 'R₁', AM, 'start', 8, 14, 15), (2.4, 1.6, 'R₂', B, 'middle', 0, 0, 15)], ([(1, '1'), (2, '2'), (4, '4')], [(3, '3')]), '在 x = 2 換下邊界，拆成兩塊', w=360, h=330))
el = [(2*cos(t), sqrt(2)*sin(t)) for t in R(0, 2*pi, 90)]; yy = lambda x: sqrt((4-x*x)/2)
F['ellipse'] = row(fig((-2.6, 2.6), (-1.9, 1.9), el, [(el,)], [L((-1.2, -yy(1.2)), (-1.2, yy(1.2)))], [(.9, 1.3, 'x² + 2y² = 4', B, 'start', -8, -10)], ([(-2, '−2'), (2, '2')], [(sqrt(2), '√2')]), '底面是橢圓，不是圓', w=360, eq=True))
t4 = L((0, 0), (1, 0), (1, 1)); F['ex4v'] = pair((-.15, 1.35), (-.15, 1.25), t4, [(L(*t4, t4[0]),)], [(.45, .52, 'y = x', B, 'end', -8, -8), (1, .5, 'x = 1', B, 'start', 8, 0)], ([(1, '1')], [(1, '1')]), L((.7, 0), (.7, .7)), L((.4, .4), (1, .4)), '先 y：0 到 x', '先 x：y 到 1', eq=True)
ci = [(.5*cos(t), .5+.5*sin(t)) for t in R(0, 2*pi, 90)]; F['ex5'] = row(fig((-.8, .8), (-.15, 1.2), ci, [(ci,)], [L((-.4, .8), (.4, .8))], [(.36, .16, 'x² + y² = y', B, 'start', 4, 4)], ([(-.5, '−1/2'), (.5, '1/2')], [(1, '1')]), '底面是圓：0 ≤ y ≤ 1', eq=True))
q1 = [(0, 0)]+pol(lambda t: 2, 0, pi/2); an = pol(lambda t: 3, 0, 2*pi)+pol(lambda t: 1, 2*pi, 0); ca = pol(lambda t: 3+3*sin(t), 0, 2*pi)
F['pol1'] = row(fig((-.4, 2.6), (-.4, 2.6), q1, [([*q1, (0, 0)],)], [L((0, 0), (2*cos(.8), 2*sin(.8)))], (), ([(2, '2')], [(2, '2')]), '(a) 四分之一圓，半徑 2', eq=True),
  fig((-3.8, 3.8), (-3.8, 3.8), an, [(pol(lambda t: 3, 0, 2*pi),), (pol(lambda t: 1, 0, 2*pi),)], [L((cos(.8), sin(.8)), (3*cos(.8), 3*sin(.8)))], (), ([(1, '1'), (3, '3')], ()), '(b) 半徑 1 和 3 之間', eq=True),
  fig((-4.6, 4.6), (-1.8, 7), ca, [(ca,)], [L((0, 0), ((3+3*sin(.8))*cos(.8), (3+3*sin(.8))*sin(.8)))], (), ([(-3, '−3'), (3, '3')], [(6, '6')]), '(c) 心臟線 r = 3 + 3 sin θ', eq=True))
rs = lambda t: 1+.25*sin(3*t); ro = lambda t: 2.5+.3*cos(4*t); rg = pol(ro, .35, 1.2)+pol(rs, 1.2, .35)
ha = lambda r: .15+.12*sin(4*r); hb = lambda r: 1.25+.15*cos(3*r); tg = [(r*cos(ha(r)), r*sin(ha(r))) for r in R(1, 2.5)]+[(2.5*cos(t), 2.5*sin(t)) for t in R(ha(2.5), hb(2.5))]+[(r*cos(hb(r)), r*sin(hb(r))) for r in R(2.5, 1)]+[(cos(t), sin(t)) for t in R(hb(1), ha(1))]
F['simple'] = row(fig((-.3, 3.1), (-.3, 3), rg, [([*rg, rg[0]],), (L((0, 0), (rs(1.2)*cos(1.2), rs(1.2)*sin(1.2))), '#77716a', 1), (L((0, 0), (rs(.35)*cos(.35), rs(.35)*sin(.35))), '#77716a', 1)], [L((rs(.75)*cos(.75), rs(.75)*sin(.75)), (ro(.75)*cos(.75), ro(.75)*sin(.75)))], [(2.55*cos(.35), 2.55*sin(.35), 'θ = α', B, 'middle', -4, 20), (2.5*cos(1.2), 2.5*sin(1.2), 'θ = β', B, 'middle', 4, -14)], title='r 單純：沿射線從 g₁(θ) 到 g₂(θ)', eq=True),
  fig((-.3, 3.1), (-.3, 3), tg, [([*tg, tg[0]],)], [[(1.7*cos(t), 1.7*sin(t)) for t in R(ha(1.7), hb(1.7))]], [(2.5*cos(.75), 2.5*sin(.75), 'r = r₂', B, 'start', 6, -4), (cos(.8), sin(.8), 'r = r₁', B, 'end', -6, 8)], title='θ 單純：沿圓弧從 h₁(r) 到 h₂(r)', eq=True))
pe = pol(lambda t: 3*cos(3*t), -pi/6, pi/6); F['rose'] = row(fig((-2.6, 3.7), (-3, 3), pe, [(pol(lambda t: 3*cos(3*t), 0, pi, 240),), (L((0, 0), (3.2*cos(pi/6), 3.2*sin(pi/6))), AM, 1), (L((0, 0), (3.2*cos(pi/6), -3.2*sin(pi/6))), AM, 1)], [L((0, 0), (3*cos(.3)*cos(.1), 3*cos(.3)*sin(.1)))], [(2.7, 1.62, 'θ = π/6', AM, 'middle', 6, -8), (2.7, -1.62, 'θ = −π/6', AM, 'middle', 2, 18)], ([(3, '3')], ()), '一瓣在 −π/6 ≤ θ ≤ π/6', w=340, eq=True))
sp = lambda t: pi/(3*t); st = pol(lambda t: 2, 0, pi/6)+pol(sp, pi/6, pi/3)+pol(lambda t: 1, pi/3, 0); arc = pol(lambda t: 1.5, 0, pi/4.5)
F['spiral'] = row(fig((-.3, 2.5), (-.3, 1.5), st, [([*st, st[0]],), (pol(sp, .42, 1.25), G, 1), (L((0, 0), (2*cos(pi/6), 1)), AM, 1), (L((0, 0), (.5, sqrt(3)/2)), AM, 1)], [arc], [(1.05, 1.06, 'r = π/(3θ)', G, 'middle', 0, -8), (1.76, 1, 'θ = π/6', AM, 'start', 0, -8), (.42, .9, 'θ = π/3', AM, 'end', 6, -10)], ([(1, '1'), (2, '2')], ()), '半徑固定時，圓弧從 θ = 0 走到螺線', w=380, eq=True))
T1 = L((0, 0), (1, 1), (0, 1)); F['q7a'] = pair((-.15, 1.3), (-.15, 1.3), T1, [(L(*T1, T1[0]),)], [(.62, .5, 'y = x', B, 'start', 8, 4), (.5, 1, 'y = 1', B, 'middle', 0, -8)], ([(1, '1')], [(1, '1')]), L((.4, .4), (.4, 1)), L((0, .65), (.65, .65)), '原式：y 從 x 到 1', '交換後：x 從 0 到 y', eq=True)
s3 = sqrt(log(3)); T2 = L((0, 0), (s3, 0), (s3, 2*s3)); F['f6a'] = pair((-.55, 1.5), (-.3, 2.5), T2, [(L(*T2, T2[0]),)], [(.45, 1, 'y = 2x', B, 'end', -6, 0), (s3, 1.5, 'x = √(ln 3)', B, 'middle', -12, -78)], ([(s3, '√(ln 3)')], [(2*s3, '2√(ln 3)')]), L((.8, 0), (.8, 1.6)), L((.4, .8), (s3, .8)), '交換後：y 從 0 到 2x', '原式：x 從 y/2 到 √(ln 3)', h=270)
rt = [(u*u, u) for u in R(0, 1)]+[(0, 1)]; F['q5a'] = pair((-.15, 1.3), (-.15, 1.3), rt, [([*rt, (0, 0)],)], [(.55, .7, 'y = √x', B, 'start', 8, 10), (.5, 1, 'y = 1', B, 'middle', 0, -8)], ([(1, '1')], [(1, '1')]), L((.25, .5), (.25, 1)), L((0, .8), (.64, .8)), '原式：y 從 √x 到 1', '交換後：x 從 0 到 y²', eq=True)
r4 = [(u*u, u) for u in R(0, 2)]+[(0, 2)]; F['q6a'] = pair((-.5, 4.7), (-.35, 2.6), r4, [([*r4, (0, 0)],)], [(2.3, 1.5, 'y = √x', B, 'start', 4, 20), (2, 2, 'y = 2', B, 'middle', 0, -8)], ([(4, '4')], [(2, '2')]), L((1, 1), (1, 2)), L((0, 1.5), (2.25, 1.5)), '原式：y 從 √x 到 2', '交換後：x 從 0 到 y²', h=220)
ex = [(x, exp(x)) for x in R(0, log(5))]+[(0, 5)]; F['f5a'] = pair((-.25, 2), (-.5, 5.7), ex, [([*ex, (0, 1)],)], [(1.15, 3, 'y = eˣ', B, 'start', 6, 12), (.8, 5, 'y = 5', B, 'middle', 0, -7)], ([(log(5), 'ln 5')], [(1, '1'), (5, '5')]), L((.6, exp(.6)), (.6, 5)), L((0, 3.6), (log(3.6), 3.6)), '原式：y 從 eˣ 到 5', '交換後：x 從 0 到 ln y', h=270)
T3 = L((0, 0), (6, 0), (3, 3)); F['f6b'] = pair((-.5, 6.7), (-.6, 3.8), T3, [(L(*T3, T3[0]),), (L((3, 0), (3, 3)), AM, 1)], [(1.4, 1.6, 'y = x', B, 'end', -8, 0), (4.6, 1.6, 'y = 6 − x', B, 'start', 6, 0)], ([(3, '3'), (6, '6')], [(3, '3')]), L((4.2, 0), (4.2, 1.8)), L((1, 1), (5, 1)), '先 y：上邊界在 x = 3 換式子', '先 x：y 到 6 − y，一塊就夠', h=200)
pb = [(x, x*x) for x in R(0, 2)]; F['q7b'] = row(fig((-.4, 2.6), (-.5, 4.6), pb, [([(x, x*x) for x in R(-.2, 2.12)],), (L((-.1, -.2), (2.2, 4.4)), G)], [L((1.2, 1.44), (1.2, 2.4))], [(1.35, 1.8, 'y = x²', B, 'start', 10, 6), (.9, 2, 'y = 2x', G, 'end', -4, -4)], ([(2, '2')], [(4, '4')]), '上邊界 y = 2x，下邊界 y = x²', h=290))
tz = L((1, 0), (3, 0), (3, 3), (1, 1)); a = .45; F['q5b'] = row(fig((-.4, 3.7), (-.4, 3.5), tz, [(L(*tz, tz[0]),), (L((0, 0), (1, 1)), '#77716a', 1), (L((0, 0), (1, .483)), '#77716a', 1)], [L((1, .483), (3, 1.449))], [(1, 0, 'r = sec θ', B, 'middle', 34, -8), (3, 0, 'r = 3 sec θ', B, 'end', -6, -30), (1.9, 1.9, 'θ = π/4', B, 'end', -8, -6)], ([(1, '1'), (3, '3')], [(3, '3')]), '射線從 x = 1 進入，從 x = 3 離開', eq=True, w=340))
w = [(0, 0)]+pol(lambda t: 1, pi/4, pi/2); F['f6'] = row(fig((-.2, 1.3), (-.15, 1.25), w, [([*w, (0, 0)],), (pol(lambda t: 1, 0, pi/2), '#77716a', 1)], [L((0, 0), (cos(1.15), sin(1.15)))], [(.62, .62, 'y = x', B, 'start', -6, 26), (.38, .93, 'x² + y² = 1', B, 'start', 8, -8)], ([(sqrt(.5), '√2/2')], [(1, '1')]), '夾在 y 軸與 y = x 之間的扇形', eq=True))
if __name__ == '__main__':
    (HERE/'double_int.svg').write_text(hero()); md = HERE.parent/'double_int.md'
    if md.exists():
        t = md.read_text(); use = re.findall(r'<figure data-fig="(\w+)"', t); t = re.sub(r'<figure data-fig="(\w+)"[^\n]*</figure>', lambda m: f'<figure data-fig="{m[1]}" style="margin:0">{F[m[1]]}</figure>', t); md.write_text(t); print('圖', len(use), '沒用到', set(F)-set(use))
    else: (HERE.parent.parent/'tools/test-runs/double_int/figs.html').write_text('<body style="width:760px;font-family:sans-serif">'+(HERE/'double_int.svg').read_text().replace('<svg', '<svg style="background:#1f4f5f;width:480px"')+''.join(f'<h4>{k}</h4>{v}' for k, v in F.items()))
