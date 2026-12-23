"""extrema 橫幅：y = x³ − 3x 的山頂、反曲點、谷底，水平切線；下方是 f′ 的正負號帶。座標由函數算出。"""
import pathlib
W, H = 480, 330; X = lambda x: 30+(x+2.2)/4.4*420; Y = lambda y: 142-y*32; f = lambda x: x**3-3*x
P = lambda a, b: 'M'+'L'.join(f'{X(a+(b-a)*i/80):.1f} {Y(f(a+(b-a)*i/80)):.1f}' for i in range(81))
D, B, O, G = 'rgba(255,255,255,.65)', '#7cc4f0', '#f5b041', '#9be7b9'
T = lambda x, y, s, c=D, z=15, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
tan = ''.join(f'<path d="M{X(c)-62:.1f} {Y(f(c)):.1f}H{X(c)+62:.1f}" stroke="{G}" stroke-width="2.6"/><path d="M{X(c):.1f} {Y(f(c)):.1f}V272" stroke="{D}" stroke-dasharray="4 5"/>' for c in (-1, 1))
dot = ''.join(f'<circle cx="{X(c):.1f}" cy="{Y(f(c)):.1f}" r="7" fill="{k}" stroke="#fff" stroke-width="2"/>' for c, k in ((-1, '#ff8a75'), (0, O), (1, '#ff8a75')))
seg = ''.join(f'<rect x="{X(a):.1f}" y="272" width="{X(b)-X(a):.1f}" height="28" fill="{k}" opacity=".34"/>'+T((X(a)+X(b))/2, 292, s, '#fff', 17) for a, b, k, s in ((-2.2, -1, B, '+'), (-1, 1, O, '−'), (1, 2.2, B, '+')))
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="曲線先升後降再升，山頂與谷底的切線水平，下方標出 f′ 的正負號">
<path d="M{X(-2.2):.1f} {Y(0):.1f}H{X(2.2):.1f}" stroke="{D}" stroke-width="1.2" fill="none"/>{seg}{tan}
<path d="{P(-2.12, -1)}" stroke="{B}" stroke-width="3.6" fill="none"/><path d="{P(-1, 1)}" stroke="{O}" stroke-width="3.6" fill="none"/><path d="{P(1, 2.12)}" stroke="{B}" stroke-width="3.6" fill="none"/>{dot}
{T(X(-1), Y(2)-16, 'f′ = 0，極大', G)}{T(X(1)+12, Y(-2)+26, 'f′ = 0，極小', G, a='start')}{T(X(0)+14, Y(0)-12, 'f″ = 0，反曲點', O, 15, 'start')}{T(X(-2.2), 322, 'f′ 的正負號', D, 14, 'start')}</svg>'''
pathlib.Path(__file__).with_name('extrema.svg').write_text(s)
