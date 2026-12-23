"""partial 橫幅：z=4−x²−y²（畫成斜投影網格）與下方等高線，紅線為 y=y0 的切片。座標由函數算出。"""
import math, pathlib
W, H = 480, 330; B, R, G = '#7cc4f0', '#f5b041', '#9be7b9'
P = lambda x, y, z: (240+(x-y)*62, 203+(x+y)*27-z*42)
path = lambda pts: 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts); f = lambda x, y: 3.6-.9*(x*x+y*y)
def curve(c, col, w, o=1): return f'<path d="{path([P(*q) for q in c])}" fill="none" stroke="{col}" stroke-width="{w}" opacity="{o}"/>'
s = ''; n = 60
for r in (.5, 1, 1.5, 2): s += curve([(r*math.cos(t*math.tau/n), r*math.sin(t*math.tau/n), -1) for t in range(n+1)], G, 1.8, .85)
for r in (.5, 1, 1.5, 2): s += curve([(r*math.cos(t*math.tau/n), r*math.sin(t*math.tau/n), f(r, 0)) for t in range(n+1)], B, 1.6, .75)
for k in range(12):
    a = k*math.tau/12; s += curve([(u/20*2*math.cos(a), u/20*2*math.sin(a), f(u/10, 0)) for u in range(21)], B, 1, .45)
y0 = .6; x1 = math.sqrt(4-y0*y0); s += curve([(-x1+2*x1*i/n, y0, f(-x1+2*x1*i/n, y0)) for i in range(n+1)], R, 3.4)
a = .8; m = -1.8*a; z = f(a, y0); s += curve([(a+t, y0, z+m*t) for t in (-.8, .8)], '#fff', 2.6); cx, cy = P(a, y0, z)
T = lambda x, y, t, c, an='start': f'<text x="{x:.0f}" y="{y:.0f}" font-size="15" font-weight="600" fill="{c}" text-anchor="{an}">{t}</text>'
e = P(a+.8, y0, z+m*.8)
s += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{R}"/>' + T(e[0]+8, e[1]+4, '斜率 ∂f/∂x', '#fff') + T(20, 40, 'z = f(x, y)', B) + T(20, 312, '等高線 f = c', G)
pathlib.Path(__file__).with_name('partial.svg').write_text(f'<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="碗形曲面、它的一條切片與切線，下方是等高線">{s}</svg>')
