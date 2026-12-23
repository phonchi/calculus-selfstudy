"""logs_exp 橫幅：ln x 與 e^x 對 y = x 鏡射，加上 1/t 之下從 1 到 e、面積為 1 的區域。座標由函數算出，兩軸等比例。"""
import math, pathlib
W, H, S = 480, 330, 52; X = lambda x: 140+x*S; Y = lambda y: 212-y*S; e = math.e
P = lambda f, a, b, n=90: 'M'+'L'.join(f'{X(a+(b-a)*i/n):.1f} {Y(f(a+(b-a)*i/n)):.1f}' for i in range(n+1))
D, B, G, O, R = 'rgba(255,255,255,.6)', '#7cc4f0', '#7be0a8', '#f5b041', '#d7b3f5'
T = lambda x, y, s, k=D, z=16, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{k}" text-anchor="{a}" font-weight="600">{s}</text>'
dot = lambda x, y: f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5.5" fill="#fff"/>'
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="自然對數與自然指數函數互為鏡像，1/t 之下從 1 到 e 的面積等於 1">
<path d="M24 {Y(0):.0f}H456M{X(0):.0f} 26V312" stroke="{D}" stroke-width="1.3" fill="none"/><path d="M{X(-1.8):.0f} {Y(-1.8):.0f}L{X(3.4):.0f} {Y(3.4):.0f}" stroke="{D}" stroke-dasharray="5 6" fill="none"/>
<path d="{P(lambda t: 1/t, 1, e)}L{X(e):.1f} {Y(0):.1f}L{X(1):.1f} {Y(0):.1f}Z" fill="{O}" opacity=".5"/><path d="{P(lambda t: 1/t, .3, 5.8)}" stroke="{O}" stroke-width="2.4" fill="none"/>
<path d="{P(math.exp, -2.2, 1.24)}" stroke="{R}" stroke-width="3.4" fill="none"/><path d="{P(math.log, .16, 5.8)}" stroke="{B}" stroke-width="3.4" fill="none"/>
<path d="M{X(1):.1f} {Y(e):.1f}L{X(e):.1f} {Y(1):.1f}" stroke="{G}" stroke-width="2" stroke-dasharray="4 4"/>{dot(1, e)}{dot(e, 1)}{dot(0, 1)}{dot(1, 0)}
{T(X(1)-14, Y(e)+2, 'y = eˣ', R, 17, 'end')}{T(X(4.7), Y(1.75), 'y = ln x', B, 17)}{T(X(1.75), Y(0)-9, '面積 1', '#fff', 15)}{T(X(1), Y(0)+20, '1')}{T(X(e), Y(0)+20, 'e')}{T(X(5.1), Y(.2)-12, '1/t', O, 15)}{T(X(3.35)+10, Y(3.35)+16, 'y = x', D, 14, 'start')}</svg>'''
pathlib.Path(__file__).with_name('logs_exp.svg').write_text(s)
