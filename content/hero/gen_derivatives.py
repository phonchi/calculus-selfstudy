"""derivatives 橫幅：上圖 f(x)=x³/3−x+1 的割線逼近切線，下圖 f′(x)=x²−1，高度等於上圖斜率。座標由函數算出。"""
import pathlib
W, H = 480, 330; X = lambda x: 40+(x+2.3)/4.6*400; Y = lambda y: 128-y*38; Z = lambda y: 278-y*20
f = lambda x: x**3/3-x; d = lambda x: x*x-1; c = 1.45; m = d(c)
P = lambda g, S, a, b: 'M'+'L'.join(f'{X(a+(b-a)*i/90):.1f} {S(g(a+(b-a)*i/90)):.1f}' for i in range(91))
D, B, G, O, R = 'rgba(255,255,255,.6)', '#7cc4f0', '#7be0a8', '#f5b041', '#d7b3f5'
T = lambda x, y, s, k=D, z=15, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{k}" text-anchor="{a}" font-weight="600">{s}</text>'
L = lambda s, a, b, k, w, e='': f'<path d="M{X(a):.1f} {Y(f(c)+s*(a-c)):.1f}L{X(b):.1f} {Y(f(c)+s*(b-c)):.1f}" stroke="{k}" stroke-width="{w}" fill="none" {e}/>'
sec = ''.join(L((f(c)-f(c-h))/h, c-h-.15, c+.45, O, 1.8, f'opacity="{o}"')+f'<circle cx="{X(c-h):.1f}" cy="{Y(f(c-h)):.1f}" r="4.5" fill="{O}" opacity="{o}"/>' for h, o in ((1.7, .45), (1.1, .65), (.55, .9)))
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="割線逼近切線，切線的斜率就是導函數的高度">
<path d="M40 {Y(0):.0f}H444M40 {Z(0):.0f}H444" stroke="{D}" stroke-width="1.3" fill="none"/><path d="M{X(c):.1f} {Y(f(c)):.1f}V{Z(0):.1f}" stroke="{D}" stroke-dasharray="4 5" fill="none"/>
{sec}<path d="{P(f, Y, -2.2, 2.2)}" stroke="{B}" stroke-width="3.4" fill="none"/>{L(m, c-.75, c+.75, G, 3.6)}<circle cx="{X(c):.1f}" cy="{Y(f(c)):.1f}" r="6.5" fill="#fff"/>
<path d="{P(d, Z, -1.95, 1.95)}" stroke="{R}" stroke-width="3" fill="none"/><path d="M{X(c):.1f} {Z(0):.1f}V{Z(m):.1f}" stroke="{G}" stroke-width="4"/><circle cx="{X(c):.1f}" cy="{Z(m):.1f}" r="6" fill="#fff"/>
{T(X(-1.35), Y(f(-1.2))-14, 'y = f(x)', B, 16)}{T(X(-1.95)+24, Z(d(-1.95))+14, 'y = f′(x)', R, 16, 'start')}{T(X(c)+22, Y(f(c))+22, '斜率 m', G, 15, 'start')}{T(X(c)+16, Z(m/2)+5, '高度 m', G, 15, 'start')}</svg>'''
pathlib.Path(__file__).with_name('derivatives.svg').write_text(s)
