"""extrema2 橫幅：橢圓 x²/9+y²/16=1 與雙曲線 4xy=k，k=24 時相切；切點上 ∇f、∇g 平行。座標由函數算出。"""
import math, pathlib
W, H = 480, 330; s = 50; X = lambda x: 178+x*s*.98; Y = lambda y: 268-y*s*.98
path = lambda P: 'M'+'L'.join(f'{X(x):.1f} {Y(y):.1f}' for x, y in P)
D, B, G, A = 'rgba(255,255,255,.6)', '#7cc4f0', '#9be7b9', '#f5b041'
T = lambda x, y, t, c=D, z=15, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{t}</text>'
E = path([(3*math.cos(t*math.pi/120), 4*math.sin(t*math.pi/120)) for t in range(-14, 135)])
def hyp(k, top=5.0, right=5.7): a = k/4/top; return path([(a*(right/a)**(i/80), k/4/(a*(right/a)**(i/80))) for i in range(81)])
hy = ''.join(f'<path d="{hyp(k)}" stroke="{A if k == 24 else B}" stroke-width="{3.6 if k == 24 else 1.7}" opacity="{1 if k == 24 else .65}" fill="none"/>' for k in (6, 14, 24, 38, 54))
px, py = 3/math.sqrt(2), 2*math.sqrt(2); n = math.hypot(4*py, 4*px); u = (4*py/n, 4*px/n)      # ∇f 方向；∇g 同向
def arrow(l, c, w):
    x, y = X(px+u[0]*l), Y(py+u[1]*l); dx, dy = u[0], -u[1]; k = 13
    return f'<path d="M{X(px):.1f} {Y(py):.1f}L{x-dx*k*.7:.1f} {y-dy*k*.7:.1f}" stroke="{c}" stroke-width="{w}"/><path d="M{x:.1f} {y:.1f}L{x-dx*k-dy*k*.45:.1f} {y-dy*k+dx*k*.45:.1f}L{x-dx*k+dy*k*.45:.1f} {y-dy*k-dx*k*.45:.1f}Z" fill="{c}"/>', x, y
f, fx, fy = arrow(2.1, B, 4); g, gx, gy = arrow(1.05, G, 6)
svg = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="雙曲線 4xy = 24 與橢圓相切，切點上兩個梯度平行">
<path d="M20 {Y(0):.1f}H466M{X(0):.1f} 318V12" stroke="{D}" stroke-width="1.4" fill="none"/>{hy}
<path d="{E}" stroke="#fff" stroke-width="3.2" fill="none"/>{f}{g}<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="7" fill="#e74c3c" stroke="#fff" stroke-width="2.5"/>
{T(fx+8, fy-4, '∇f', B, 18, 'start')}{T(gx+2, gy+26, '∇g', G, 18, 'start')}{T(X(-1.75), Y(-.55), 'g(x, y) = c', '#fff')}{T(X(5.68), Y(24/4/5.68)-9, 'f = 24', A, 15, 'end')}</svg>'''
pathlib.Path(__file__).with_name('extrema2.svg').write_text(svg)
