"""vectors 橫幅：圓柱面上的螺線，某點的位置向量 r 與切線向量 r′。斜投影座標由函數算出，背面的線畫淡。"""
import math, pathlib
W, H = 480, 330; B, R, G = '#7cc4f0', '#f5b041', '#9be7b9'; D = 'rgba(255,255,255,.6)'; a, b, S = 1.5, .3, 58
al = math.radians(32); el = math.radians(20)   # 視角：先繞 z 轉 al，再俯視 el
def P(x, y, z):
    u = -x*math.sin(al) + y*math.cos(al); d = x*math.cos(al) + y*math.sin(al); return 232 + S*u, 282 + S*(d*math.sin(el) - z*math.cos(el))
front = lambda t: math.cos(t - al) >= 0
path = lambda q: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in q)
def seg(f, I, col, w, n=400, back=.3):
    out, cur, st = '', [], None
    for i in range(n+1):
        t = I[0] + (I[1]-I[0])*i/n; k = front(t)
        if st is not None and k != st: cur.append(P(*f(t))); out += f'<path d="{path(cur)}" fill="none" stroke="{col}" stroke-width="{w}" opacity="{1 if st else back}"/>'; cur = []
        cur.append(P(*f(t))); st = k
    return out + f'<path d="{path(cur)}" fill="none" stroke="{col}" stroke-width="{w}" opacity="{1 if st else back}"/>'
r = lambda t: (a*math.cos(t), a*math.sin(t), b*t); d = lambda t: (-a*math.sin(t), a*math.cos(t), b); top = b*4*math.pi
s = ''.join(f'<path d="M{P(0,0,0)[0]:.1f} {P(0,0,0)[1]:.1f}L{P(*q)[0]:.1f} {P(*q)[1]:.1f}" stroke="{D}" stroke-width="1.5"/>' for q in ((2.1, 0, 0), (0, 2.9, 0), (0, 0, top+.7)))
for z in (0, top): s += seg(lambda t: (a*math.cos(t), a*math.sin(t), z), (0, math.tau), B, 1.7, back=.45)
for k in (-1, 1):
    t = al + k*math.pi/2; p, q = P(a*math.cos(t), a*math.sin(t), 0), P(a*math.cos(t), a*math.sin(t), top); s += f'<path d="{path([p, q])}" stroke="{B}" stroke-width="1.7"/>'
s += seg(r, (0, 4*math.pi), '#fff', 3.6)
def arrow(p, q, c, w):
    (x0, y0), (x, y) = P(*p), P(*q); L = math.hypot(x-x0, y-y0); u, v = (x-x0)/L, (y-y0)/L; k = 14
    return f'<path d="M{x0:.1f} {y0:.1f}L{x-u*k*.7:.1f} {y-v*k*.7:.1f}" stroke="{c}" stroke-width="{w}"/><path d="M{x:.1f} {y:.1f}L{x-u*k-v*k*.45:.1f} {y-v*k+u*k*.45:.1f}L{x-u*k+v*k*.45:.1f} {y-v*k-u*k*.45:.1f}Z" fill="{c}"/>'
t0 = math.tau + al + .25; p = r(t0); e = tuple(i + j for i, j in zip(p, d(t0))); s += arrow((0, 0, 0), p, R, 3.2) + arrow(p, e, G, 4.2)
T = lambda x, y, t, c, z=18: f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" font-weight="600" fill="{c}">{t}</text>'
c, m, q = P(*p), P(*[i/2 for i in p]), P(*e); s += f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="7" fill="#e74c3c" stroke="#fff" stroke-width="2.5"/>' + T(m[0]+9, m[1]+4, 'r(t)', R) + T(q[0]+8, q[1]+6, 'r′(t)', G)
for n, z in (('x', (2.3, 0, 0)), ('y', (0, 3.05, 0)), ('z', (0, 0, top+.85))): s += T(P(*z)[0]-5, P(*z)[1]+5, n, D, 15)
pathlib.Path(__file__).with_name('vectors.svg').write_text(f'<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="圓柱面上的螺線，標出位置向量與切線向量">{s}</svg>')
