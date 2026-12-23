"""power_series 橫幅：sin x 與馬克勞林多項式 P1、P3、P5、P7，階數越高貼得越遠。座標由函數算出。"""
import math, pathlib
W, H = 480, 330; X = lambda x: 58+(x+1.2)/8.2*400; Y = lambda y: 165-y*52; D = 'rgba(255,255,255,.6)'
P = lambda n, x: sum((-1)**k*x**(2*k+1)/math.factorial(2*k+1) for k in range((n+1)//2))
def path(f, a, b, lim=2.75):
    pts = [(a+(b-a)*i/300, f(a+(b-a)*i/300)) for i in range(301)]; return 'M'+'L'.join(f'{X(x):.1f} {Y(y):.1f}' for x, y in pts if abs(y) <= lim)
T = lambda x, y, s, c, a='middle', z=16: f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
K = {1: ('#f0a08a', 2.6), 3: ('#f5b041', -2.6), 5: ('#9be7b9', 2.6), 7: ('#d2b4f0', -2.6)}; body = lab = ''
for n, (c, e) in K.items():
    body += f'<path d="{path(lambda x: P(n, x), -1.1, 6.6)}" stroke="{c}" stroke-width="2.6" fill="none"/>'
    x = next(i/100 for i in range(100, 700) if abs(P(n, i/100)) >= 2.6 and P(n, i/100)*e > 0); lab += T(X(x)+(9), Y(e)+(4 if e > 0 else 2), 'P'+'₀₁₂₃₄₅₆₇'[n], c, 'start')
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="sin x 和它的馬克勞林多項式 P1、P3、P5、P7">
<path d="M24 {Y(0):.0f}H462M{X(0):.1f} 312V18" stroke="{D}" stroke-width="1.4" fill="none"/>{body}<path d="{path(math.sin, -1.2, 6.9)}" stroke="#7cc4f0" stroke-width="4.2" fill="none"/>
<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="6.5" fill="#fff"/>{lab}{T(X(6.35), Y(.42), 'sin x', '#7cc4f0')}{T(X(0)-10, Y(0)+22, 'c = 0', '#fff', 'end', 14)}</svg>'''
pathlib.Path(__file__).with_name('power_series.svg').write_text(s)
