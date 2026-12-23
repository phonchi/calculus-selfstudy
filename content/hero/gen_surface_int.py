"""surface_int 橫幅：拋物面 z = h(1 − r²/R²)，一塊小曲面與它的 N，邊界 C 逆時針（N 朝上的右手定則）。斜投影座標由函數算出。"""
import math, pathlib
W, H = 480, 330; B, R, G, A, V = '#7cc4f0', '#ff8f7d', '#9be7b9', '#f5b041', '#d7b3f5'; pi = math.pi; RR, HH = 2.0, 1.75
P = lambda x, y, z: (225+y*82-x*30, 226+x*27-z*84)
S = lambda r, t: (r*math.cos(t), r*math.sin(t), HH*(1-r*r/RR/RR)); rng = lambda a, b, n=60: [a+(b-a)*i/n for i in range(n+1)]
path = lambda q: 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in q)
C = lambda q, c, w, o=1, d='': f'<path d="{path(q)}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{o}" stroke-linecap="round" stroke-linejoin="round"{d}/>'
T = lambda p, t, c, dx=0, dy=0, a='start': f'<text x="{p[0]+dx:.0f}" y="{p[1]+dy:.0f}" font-size="17" font-weight="600" fill="{c}" text-anchor="{a}">{t}</text>'
def head(p, q, c, k=13):                                # p→q 方向、尖端在 q 的箭頭
    L = math.dist(p, q); u = ((q[0]-p[0])/L, (q[1]-p[1])/L); w = k*.45
    return f'<path d="M{q[0]:.1f} {q[1]:.1f}L{q[0]-u[0]*k-u[1]*w:.1f} {q[1]-u[1]*k+u[0]*w:.1f}L{q[0]-u[0]*k+u[1]*w:.1f} {q[1]-u[1]*k-u[0]*w:.1f}Z" fill="{c}"/>'
def arrow(p, q, c, w=3): L = math.dist(p, q); e = (q[0]-(q[0]-p[0])/L*8, q[1]-(q[1]-p[1])/L*8); return C([p, e], c, w)+head(p, q, c)
s = ''
for i in range(16): t = 2*pi*i/16; s += C([P(*S(r, t)) for r in rng(0, RR)], B, 1.2, .75 if math.cos(t) > -.2 else .3)
for r in (.5, 1, 1.5): s += C([P(*S(r, t)) for t in rng(0, 2*pi, 90)], B, 1.2, .65)
def patch(r0, r1, a, b, c): q = [S(r0, t) for t in rng(a, b, 12)]+[S(r1, t) for t in rng(b, a, 12)]; return f'<path d="{path([P(*x) for x in q])}Z" fill="{c}" stroke="#1c3048" stroke-width="1"/>'
def normal(r, t, c, L=1.0): x, y, z = S(r, t); n = (2*HH*x/RR/RR, 2*HH*y/RR/RR, 1); k = L/math.hypot(*n); return arrow(P(x, y, z), P(x+k*n[0], y+k*n[1], z+k*n[2]), c, 3.6)
s += patch(1, 1.5, pi/4, 3*pi/8, G)+patch(1, 1.5, -pi/4, -pi/8, G)+patch(0, .5, 0, 2*pi, G)
s += C([P(RR*math.cos(t), RR*math.sin(t), 0) for t in rng(0, 2*pi, 120)], R, 4.5)
for t in (.25, 1.9, 3.6, 5.2): d = .09; s += head(P(RR*math.cos(t-d), RR*math.sin(t-d), 0), P(RR*math.cos(t+d), RR*math.sin(t+d), 0), R, 19)
s += normal(1.25, 5*pi/16, A)+normal(1.25, -3*pi/16, A)+normal(0, 0, A, .72)
x, y, z = S(1.25, 5*pi/16); s += T(P(x, y, z), 'dS', G, 34, 14)+T(P(0, 0, HH+.55), 'N', A, 12, 0)+T(P(RR*math.cos(1.2), RR*math.sin(1.2), 0), 'C', R, 16, 14)
s += T((466, 318), '∮ F·dr = ∬ (curl F)·N dS', '#fff', a='end')
pathlib.Path(__file__).with_name('surface_int.svg').write_text(f'<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="曲面上的小塊 dS 與法向量 N，邊界 C 的方向依右手定則">{s}</svg>')
