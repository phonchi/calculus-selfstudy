"""techniques 頁的圖：橫幅 techniques.svg（分部積分的面積圖），以及內文 <figure data-fig="名稱"> 的小圖。座標全部由函數算出。
重畫：.venv/bin/python content/hero/gen_techniques.py，再執行 tools/build.py techniques。"""
import pathlib, re
from math import pi, sin, cos, tan, sqrt, log, asin, e
HERE = pathlib.Path(__file__).resolve().parent
R = lambda a, b, n=90: [a+(b-a)*i/n for i in range(n+1)]
def hero():
    X = lambda v: 70+v*330; Y = lambda u: 286-u/(pi/2)*236; a, b = .28, .94
    d = lambda P: 'M'+'L'.join(f'{X(v):.1f} {Y(u):.1f}' for v, u in P)
    C = [(v, asin(v)) for v in R(a, b)]; ua, ub = asin(a), asin(b); w = 'rgba(255,255,255,.75)'
    t = lambda x, y, s, c='#fff', z=17, k='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{k}" font-weight="600">{s}</text>'
    return f'''<svg class="hero-art" viewBox="0 0 480 330" role="img" aria-label="長方形被曲線分成 ∫u dv 與 ∫v du 兩塊">
<path d="{d([(a, 0), *C, (b, 0)])}Z" fill="#3f7fbf"/><path d="{d([(0, ua), *C, (0, ub)])}Z" fill="#d9962b"/><path d="{d([(0, 0), (a, 0), (a, ua), (0, ua)])}Z" fill="#5b6472"/>
<path d="{d([(0, ub), (b, ub), (b, 0)])}" stroke="#fff" stroke-width="2" fill="none"/><path d="M{X(0)} {Y(0)}H452M{X(0)} {Y(0)}V22" stroke="{w}" stroke-width="1.6" fill="none"/>
<path d="{d([(v, asin(v)) for v in R(0, .9999)])}" stroke="#fff" stroke-width="3.4" fill="none"/><circle cx="{X(b):.1f}" cy="{Y(ub):.1f}" r="6" fill="#ffe08a"/><circle cx="{X(a):.1f}" cy="{Y(ua):.1f}" r="5" fill="#ffe08a"/>
{t(X(.7), Y(.3), "∫ u dv", z=21)}{t(X(.3), Y(.88), "∫ v du", z=21)}{t(X(a), 306, "v(a)", w, 14)}{t(X(b), 306, "v(b)", w, 14)}{t(62, Y(ua)+5, "u(a)", w, 14, "end")}{t(62, Y(ub)+5, "u(b)", w, 14, "end")}{t(458, 290, "v", w, 16)}{t(84, 30, "u", w, 16)}</svg>'''
B, G, AM = '#2c3e7a', '#1a6b4a', '#a86b07'
def fig(xr, yr, f, reg, lab, xt, yt, title, extra='', w=460, h=270, cur=None, fill='#dfe7f5'):
    p = 30; X = lambda v: p+(v-xr[0])/(xr[1]-xr[0])*(w-2*p); Y = lambda v: h-p-(v-yr[0])/(yr[1]-yr[0])*(h-2*p)
    d = lambda q: 'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in q)
    tx = lambda x, y, s, c=B, a='middle', dx=0, dy=0, z=14: f'<text x="{X(x)+dx:.0f}" y="{Y(y)+dy:.0f}" font-size="{z}" font-weight="600" fill="{c}" text-anchor="{a}" paint-order="stroke" stroke="#fff" stroke-width="4">{s}</text>'
    o = f'<path d="{d([(reg[0], 0), *[(x, f(x)) for x in R(*reg)], (reg[1], 0)])}Z" fill="{fill}"/>'
    if callable(extra): o += extra(X, Y, d, tx)
    o += f'<path d="M{X(xr[0])} {Y(0):.1f}H{X(xr[1])}M{X(0):.1f} {Y(yr[0])}V{Y(yr[1])}" stroke="#77716a" fill="none"/><path d="{d([(x, f(x)) for x in R(*(cur or xr))])}" stroke="{B}" stroke-width="2.6" fill="none"/>'
    o += ''.join(f'<path d="M{X(v):.1f} {Y(0):.1f}v5" stroke="#77716a"/>'+tx(v, 0, s, '#6d685d', dy=19, z=13) for v, s in xt)+''.join(tx(0, v, s, '#6d685d', 'end', -7, 5, 13) for v, s in yt)+''.join(tx(*l) for l in lab)
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="display:block;margin:.4rem auto;width:100%;max-width:{w+40}px;background:#fff;border:1px solid #e8e2d6;border-radius:8px">{o}</svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">{title}</p>'
F = {}
F['ex2'] = fig((-1.2, 1.5), (-.25, 3), lambda x: (x+3)/sqrt(4-x*x), (0, 1), [(1.2, 2.62, 'y = (x + 3)/√(4 − x²)', B, 'end', -8, -8), (.52, .75, '1.839', B, 'middle', 0, 0, 17)], [(-1, '−1'), (1, '1')], [(1, '1'), (2, '2')], '從 x = 0 到 x = 1 的面積約 1.839')
F['cos3'] = fig((-.12, 1.6), (-.1, 1.2), lambda x: cos(x)**3/sqrt(sin(x)), (pi/6, pi/3), [(.5, 1, 'y = cos³x / √(sin x)', B, 'start', 12, 0), (.72, .2, '0.239', B, 'middle', 0, 0, 17)], [(pi/6, 'π/6'), (pi/3, 'π/3'), (pi/2, 'π/2')], [(.5, '0.5'), (1, '1')], '從 π/6 到 π/3 的面積約 0.239', cur=(.42, pi/2))
F['tan4'] = fig((-.1, .95), (-.1, 1.15), lambda x: tan(x)**4, (0, pi/4), [(.7, .75, 'y = tan⁴x', B, 'end', -8, 0), (.62, .3, '0.119', B, 'end', -8, 0, 17), (pi/4, 1, '(π/4, 1)', '#c0392b', 'end', -8, -4)], [(pi/8, 'π/8'), (pi/4, 'π/4')], [(.5, '0.5'), (1, '1')], '從 0 到 π/4 的面積約 0.119', cur=(-.05, .805))
def mid(X, Y, d, tx): return f'<path d="{d([(0, .5), (2*pi, .5)])}" stroke="{AM}" stroke-width="2" stroke-dasharray="6 5"/>'+f'<path d="{d([(x, sin(x)) for x in R(0, 2*pi)])}" stroke="#9aa3b5" stroke-width="1.8" stroke-dasharray="3 4" fill="none"/>'+tx(2*pi, .5, '平均 1/2', AM, 'end', 0, -8)+tx(3*pi/2, -1, 'sin x', '#6b7489', 'start', 26, -6)
F['sin2'] = fig((-.3, 6.6), (-1.2, 1.3), lambda x: sin(x)**2, (0, 2*pi), [(pi/2, 1, 'sin²x = 1/2 − (1/2)cos 2x', B, 'start', 14, -9)], [(pi, 'π'), (2*pi, '2π')], [(1, '1'), (-1, '−1')], 'sin²x 永遠不是負的，在中線 1/2 上下擺動，一個 sin 週期內擺兩次', extra=mid, w=560, h=280, cur=(0, 2*pi))
def vol(X, Y, d, tx):
    q = [(x, log(x)) for x in R(1, e)]
    return f'<path d="{d([*q, *[(x, -y) for x, y in reversed(q)]])}Z" fill="#dfe7f5"/><path d="{d([(x, -y) for x, y in q])}" stroke="{B}" stroke-width="1.6" stroke-dasharray="5 4" fill="none"/><ellipse cx="{X(e):.1f}" cy="{Y(0):.1f}" rx="13" ry="{Y(0)-Y(1):.1f}" fill="#b9c8e6" stroke="{B}" stroke-width="1.6"/><path d="M{X(2):.1f} {Y(0):.1f}V{Y(log(2)):.1f}" stroke="#c0392b" stroke-width="2.6"/>'+tx(2, .3, '半徑 ln x', '#c0392b', 'start', 7, 0)
F['lnvol'] = fig((-.2, 3.2), (-1.25, 1.35), log, (1, e), [(1.75, log(1.75), 'y = ln x', B, 'end', -6, -12)], [(1, '1'), (e, 'e')], [(1, '1'), (-1, '−1')], '繞 x 軸旋轉，每個截面是半徑 ln x 的圓', extra=vol, w=460, h=300, cur=(.75, e))
if __name__ == '__main__':
    (HERE/'techniques.svg').write_text(hero()); md = HERE.parent/'techniques.md'; t = md.read_text(); use = re.findall(r'<figure data-fig="(\w+)"', t)
    md.write_text(re.sub(r'<figure data-fig="(\w+)"[^\n]*</figure>', lambda m: f'<figure data-fig="{m[1]}" style="margin:0">{F[m[1]]}</figure>', t)); print('圖', len(use), '沒用到', set(F)-set(use))
