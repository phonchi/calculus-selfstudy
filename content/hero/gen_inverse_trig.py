"""inverse_trig 橫幅：單位圓與雙曲線 x² − y² = 1 在 (1, 0) 相切，同一個 t 掃出相同的扇形面積 t/2。座標由函數算出，兩軸等比例。"""
import math, pathlib
W, H, S = 480, 330, 88; X = lambda x: 142+x*S; Y = lambda y: 196-y*S; t = 1.05
P = lambda f, g, a, b, n=90: 'M'+'L'.join(f'{X(f(a+(b-a)*i/n)):.1f} {Y(g(a+(b-a)*i/n)):.1f}' for i in range(n+1))
D, B, G, O, R = 'rgba(255,255,255,.6)', '#7cc4f0', '#7be0a8', '#f5b041', '#d7b3f5'
T = lambda x, y, s, k=D, z=16, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{k}" text-anchor="{a}" font-weight="600">{s}</text>'
dot = lambda x, y: f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5.5" fill="#fff"/>'
c, s, ch, sh = math.cos, math.sin, math.cosh, math.sinh; O0 = f'{X(0):.1f} {Y(0):.1f}'
v = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="單位圓與雙曲線在同一個 t 掃出相同的扇形面積">
<path d="M24 {Y(0):.0f}H456M{X(0):.0f} 26V312" stroke="{D}" stroke-width="1.3" fill="none"/><path d="M{X(-1.2):.0f} {Y(-1.2):.0f}L{X(1.85):.0f} {Y(1.85):.0f}" stroke="{D}" stroke-dasharray="5 6" fill="none"/>
<path d="{P(ch, sh, 0, t)}L{O0}Z" fill="{O}" opacity=".5"/><path d="{P(c, s, 0, t)}L{O0}Z" fill="{B}" opacity=".55"/>
<path d="{P(c, s, 0, 2*math.pi)}" stroke="{B}" stroke-width="3.2" fill="none"/><path d="{P(ch, sh, -1.05, 1.36)}" stroke="{O}" stroke-width="3.2" fill="none"/>
<path d="M{O0}L{X(c(t)):.1f} {Y(s(t)):.1f}M{O0}L{X(ch(t)):.1f} {Y(sh(t)):.1f}" stroke="#fff" stroke-width="1.8" fill="none"/>{dot(1, 0)}{dot(c(t), s(t))}{dot(ch(t), sh(t))}
{T(X(0)-14, Y(1)-8, '(cos t, sin t)', B, 16, 'end')}{T(X(ch(t))+12, Y(sh(t))+8, '(cosh t, sinh t)', O, 16, 'start')}{T(X(1.85), Y(-.62), '面積都是 t/2', '#fff', 16, 'start')}{T(X(.12), Y(-1.24), 'x² + y² = 1', B, 14, 'start')}{T(X(1.85), Y(-1.1), 'x² − y² = 1', O, 14, 'start')}</svg>'''
pathlib.Path(__file__).with_name('inverse_trig.svg').write_text(v)
