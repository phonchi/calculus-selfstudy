"""series 橫幅：調和級數的部分和一直爬升，交錯調和級數的部分和左右夾擠到 ln 2。座標由部分和算出。"""
import math, pathlib
W, H = 480, 330; N = 26; X = lambda n: 40+n/N*400; Y = lambda y: 292-y*62; D = 'rgba(255,255,255,.6)'
a, h, A, B = 0, 0, [], []
for n in range(1, N+1): h += 1/n; a += (-1)**(n+1)/n; A.append((n, h)); B.append((n, a))
line = lambda P, c, w: f'<path d="M{"L".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in P)}" stroke="{c}" stroke-width="{w}" fill="none"/>'
dots = lambda P, c, r: ''.join(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r}" fill="{c}"/>' for x, y in P)
T = lambda x, y, s, c, an='middle', z=16: f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{an}" font-weight="600">{s}</text>'
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="調和級數的部分和一直增加，交錯調和級數的部分和左右夾擠到 ln 2">
<path d="M24 {Y(0):.0f}H462M{X(0):.0f} 312V18" stroke="{D}" stroke-width="1.4" fill="none"/><path d="M{X(0):.0f} {Y(math.log(2)):.1f}H452" stroke="#9be7b9" stroke-width="2" stroke-dasharray="7 6" fill="none"/>
{line(A, '#f5b041', 1.8)}{dots(A, '#f5b041', 4.6)}{line(B, '#7cc4f0', 1.8)}{dots(B, '#7cc4f0', 4.6)}
{T(X(10), Y(3.55), '1 + 1/2 + 1/3 + 1/4 + ⋯', '#f5b041')}{T(X(17), Y(1.12), '1 − 1/2 + 1/3 − 1/4 + ⋯', '#7cc4f0')}{T(452, Y(.69)+24, 'ln 2', '#9be7b9', 'end')}{T(X(0)+12, 30, 'S', '#fff', 'start', 14)}{T(458, Y(0)+20, 'N', '#fff', 'end', 14)}</svg>'''
pathlib.Path(__file__).with_name('series.svg').write_text(s)
