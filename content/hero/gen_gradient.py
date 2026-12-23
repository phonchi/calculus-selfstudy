"""gradient 橫幅：T=20−4x²−y² 的等溫線、(2,−3) 的梯度與最陡上升路徑 x=2y⁴/81。座標由函數算出。"""
import math, pathlib
W, H = 480, 330; S = 37; X = lambda x: 250+S*x; Y = lambda y: 160-S*y
E = lambda c: f'<ellipse cx="{X(0):.1f}" cy="{Y(0):.1f}" rx="{S*math.sqrt(c)/2:.1f}" ry="{S*math.sqrt(c):.1f}" fill="none" stroke="{{}}" stroke-width="{{}}"/>'
def arrow(x, y, k, c, w):
    """梯度方向的箭頭；兩軸等比例，畫面上的垂直就是真的垂直"""
    g = (-8*x, 2*y); n = math.hypot(*g); u = (g[0]/n, g[1]/n); a = (X(x), Y(y)); b = (a[0]+k*u[0], a[1]+k*u[1])
    return f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]-7*u[0]:.1f} {b[1]-7*u[1]:.1f}" stroke="{c}" stroke-width="{w}" fill="none"/><path d="M{b[0]:.1f} {b[1]:.1f}L{b[0]-11*u[0]-5*u[1]:.1f} {b[1]-11*u[1]+5*u[0]:.1f}L{b[0]-11*u[0]+5*u[1]:.1f} {b[1]-11*u[1]-5*u[0]:.1f}Z" fill="{c}"/>'
T = lambda x, y, s, c, z=15, a='start': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
rings = ''.join(E(c).format('rgba(255,255,255,.5)', 1.6) for c in (1, 4, 9, 25)) + E(16).format('#7cc4f0', 3)
path = 'M'+'L'.join(f'{X(2*y**4/81):.1f} {Y(y):.1f}' for y in [-3+3*i/60 for i in range(61)])
q = math.sqrt(16); P = [(q/2*math.cos(t), q*math.sin(t)) for t in (.35, 1.1, 2.1, 2.9, 3.7)]
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="橢圓等溫線、垂直等溫線的梯度箭頭，以及從 (2, −3) 出發的最陡上升路徑">
{rings}{''.join(arrow(x, y, 38, '#9be7b9', 2.6) for x, y in P)}
<path d="{path}" stroke="#f5b041" stroke-width="3.6" fill="none" stroke-dasharray="9 6"/><circle cx="{X(2):.1f}" cy="{Y(-3):.1f}" r="6.5" fill="#f5b041"/><circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="4.5" fill="#fff"/>
{T(X(2)+12, Y(-3)+5, '(2, −3)', '#f5b041')}{T(X(0)+10, Y(0)-8, '最熱', '#fff')}{T(X(2.75), 60, '∇T ⊥ 等溫線', '#9be7b9', 16)}</svg>'''
pathlib.Path(__file__).with_name('gradient.svg').write_text(s)
