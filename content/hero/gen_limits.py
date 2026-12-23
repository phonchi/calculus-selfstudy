"""limits 橫幅：f(x)=(x³−1)/(x−1) 缺一點，左右逼近 (1,3)；ε–δ 帶。座標由函數算出。"""
import pathlib
W, H = 480, 330; X = lambda x: 40+(x+.8)/2.9*400; Y = lambda y: 300-y/6.6*270; f = lambda x: x*x+x+1
P = lambda a, b: 'M'+'L'.join(f'{X(a+(b-a)*i/80):.1f} {Y(f(a+(b-a)*i/80)):.1f}' for i in range(81))
D, B = 'rgba(255,255,255,.65)', '#7cc4f0'; e = f(1.22)-3; T = lambda x, y, s, c=D, z=15, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
dots = ''.join(f'<circle cx="{X(1+s*d):.1f}" cy="{Y(f(1+s*d)):.1f}" r="{r}" fill="#f5b041" opacity="{o}"/>' for s in (-1, 1) for d, r, o in ((.75, 5, .5), (.45, 5, .75), (.2, 5.5, 1)))
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="曲線缺一個點，左右兩側的點都靠近 (1, 3)">
<rect x="40" y="{Y(3+e):.1f}" width="400" height="{Y(3-e)-Y(3+e):.1f}" fill="#2ecc71" opacity=".18"/><rect x="{X(.78):.1f}" y="24" width="{X(1.22)-X(.78):.1f}" height="276" fill="#f5b041" opacity=".16"/>
<path d="M40 300H452M{X(0):.1f} 312V14" stroke="{D}" stroke-width="1.4" fill="none"/><path d="M{X(0):.1f} {Y(3):.1f}H{X(1):.1f}V300" stroke="{D}" stroke-dasharray="4 5" fill="none"/>
<path d="{P(-.8, 1)}" stroke="{B}" stroke-width="3.4" fill="none"/><path d="{P(1, 1.9)}" stroke="{B}" stroke-width="3.4" fill="none"/>{dots}<circle cx="{X(1):.1f}" cy="{Y(3):.1f}" r="7" fill="#24365f" stroke="#fff" stroke-width="3"/>
{T(X(1), 320, 'c = 1')}{T(X(0)-12, Y(3)+5, '3', a='end')}{T(446, Y(3+e)+16, 'L ± ε', '#9be7b9', a='end')}{T(X(1.22)+6, 40, 'c ± δ', '#f5b041', a='start')}{T(X(-.72), Y(5.6), 'y = (x³ − 1)/(x − 1)', B, 16, 'start')}</svg>'''
pathlib.Path(__file__).with_name('limits.svg').write_text(s)
