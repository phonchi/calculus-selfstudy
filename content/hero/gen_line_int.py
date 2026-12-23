"""line_int 橫幅：格林定理。封閉曲線 r(t) 逆時針，內部小格各自逆時針轉，外框的環流等於內部旋度的總和。座標由函數算出。"""
import math, pathlib
W, H = 480, 330; B, R, G, A = '#7cc4f0', '#ff8f7d', '#9be7b9', '#f5b041'; X0, Y0, S = 236, 158, 118
rad = lambda t: 1+.13*math.cos(2*t+.5)+.07*math.sin(3*t)
C = lambda t: (1.42*rad(t)*math.cos(t), .98*rad(t)*math.sin(t)); P = lambda p: (X0+S*p[0], Y0-S*p[1])
def inside(x, y):
    t = math.atan2(y/.98, x/1.42); return math.hypot(x/1.42, y/.98) < rad(t)
path = lambda q: 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in q)
def arrow(a, b, c, w, k):                      # a→b 的線段加箭頭（像素座標）
    L = math.dist(a, b); u = ((b[0]-a[0])/L, (b[1]-a[1])/L); e = (b[0]-u[0]*k*.8, b[1]-u[1]*k*.8)
    return f'<path d="{path([a, e])}" stroke="{c}" stroke-width="{w}" fill="none"/><path d="M{b[0]:.1f} {b[1]:.1f}L{b[0]-u[0]*k-u[1]*k*.5:.1f} {b[1]-u[1]*k+u[0]*k*.5:.1f}L{b[0]-u[0]*k+u[1]*k*.5:.1f} {b[1]-u[1]*k-u[0]*k*.5:.1f}Z" fill="{c}"/>'
s = f'<path d="{path([P(C(2*math.pi*i/160)) for i in range(160)])}Z" fill="{B}" opacity=".16"/>'; h = .4
for i in range(-5, 5):                         # 完全在區域內的小格：逆時針小圓弧
    for j in range(-4, 4):
        x, y = i*h, j*h
        if not all(inside((x+a*h)*1.04, (y+b*h)*1.04) for a in (0, 1) for b in (0, 1)): continue
        a, b = P((x, y+h)), P((x+h, y)); s += f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0]-a[0]:.1f}" height="{b[1]-a[1]:.1f}" fill="none" stroke="#fff" stroke-width=".9" opacity=".35"/>'
        q = [P((x+h/2+.115*math.cos(t), y+h/2+.115*math.sin(t))) for t in [math.pi*(-.35+1.6*k/20) for k in range(21)]]; s += f'<path d="{path(q[:-1])}" fill="none" stroke="{A}" stroke-width="1.8"/>' + arrow(q[-3], (2*q[-1][0]-q[-2][0], 2*q[-1][1]-q[-2][1]), A, 1.4, 6.5)
s += f'<path d="{path([P(C(2*math.pi*i/160)) for i in range(160)])}Z" fill="none" stroke="{R}" stroke-width="4"/>'
for t in (.35, 1.45, 2.5, 3.6, 4.7, 5.75): s += arrow(P(C(t-.05)), P(C(t+.06)), R, 4, 17)
T = lambda x, y, t, c, a='start', z=17: f'<text x="{x}" y="{y}" font-size="{z}" font-weight="600" fill="{c}" text-anchor="{a}">{t}</text>'
q = P(C(.62)); s += T(round(q[0]+12), round(q[1]-8), 'C', R, z=20) + T(240, 314, '沿邊界走一圈 ＝ 內部的旋轉總和', '#fff', 'middle')
pathlib.Path(__file__).with_name('line_int.svg').write_text(f'<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="逆時針的封閉曲線，內部的小格各自逆時針旋轉">{s}</svg>')
