"""optimization 橫幅：V = 27x − x³/4（例題 1 的盒子體積），最高點的水平切線，右側是牛頓法從 x₁=8.2 走向零點。座標由函數算出。"""
import pathlib
W, H = 480, 330; X = lambda x: 34+x/13.6*414; Y = lambda y: 176-y*.98; f = lambda x: 27*x-x**3/4; d = lambda x: 27-.75*x*x
D, B, O, G, R = 'rgba(255,255,255,.65)', '#7cc4f0', '#f5b041', '#9be7b9', '#ff8a75'
P = 'M'+'L'.join(f'{X(12.55*i/90):.1f} {Y(f(12.55*i/90)):.1f}' for i in range(91))
T = lambda x, y, s, c=D, z=15, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
L = lambda a, b, c, w=2.4, k='': f'<path d="M{X(a[0]):.1f} {Y(a[1]):.1f}L{X(b[0]):.1f} {Y(b[1]):.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{k}"' if k else '')+' fill="none"/>'
o = lambda x, y, c, r=6: f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r}" fill="{c}" stroke="#fff" stroke-width="1.8"/>'
N = [8.2]
for _ in range(2): N.append(N[-1]-f(N[-1])/d(N[-1]))
newton = ''.join(L((u, 0), (u, f(u)), D, 1.4, '4 5')+L((u, f(u)), (v, 0), O, 2.8) for u, v in zip(N, N[1:]))
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="體積曲線在最高點有水平切線；右側用切線一步一步走向零點">
<path d="M{X(0):.1f} {Y(0):.1f}H{X(13.5):.1f}M{X(0):.1f} {H-14}V34" stroke="{D}" stroke-width="1.3" fill="none"/>
<path d="{P}" stroke="{B}" stroke-width="3.6" fill="none"/>{L((3.4, 108), (8.6, 108), G, 2.8)}{L((6, 0), (6, 108), D, 1.4, '4 5')}{newton}
{o(6, 108, G, 7)}{o(N[0], f(N[0]), O)}{o(N[1], f(N[1]), O)}{''.join(o(v, 0, R, 5) for v in N)}
{T(X(6), Y(108)-14, 'V′ = 0，體積最大', G, 16)}{T(X(6), Y(0)+22, 'x = 6', D)}{T(X(N[0])+2, Y(0)+22, 'x₁', R, 16)}{T(X(N[1])+6, Y(0)-12, 'x₂', R, 16)}{T(X(N[2])-13, Y(0)+22, 'x₃', R, 16)}{T(X(N[1])-20, 300, '切線帶你走向零點', O, 15, 'end')}</svg>'''
pathlib.Path(__file__).with_name('optimization.svg').write_text(s); print(N)
