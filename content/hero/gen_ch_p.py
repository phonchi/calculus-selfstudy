"""ch_p 橫幅：單位圓上的點與 y = sin x 同步。座標由函數算出。"""
import math, pathlib
W, H = 480, 330; cx, cy, R = 105, 165, 78; x0, k = 212, 238/(2*math.pi); th = math.radians(50); B, G, D, V = '#7cc4f0', '#f5b041', 'rgba(255,255,255,.65)', '#9be7b9'
px, py = cx+R*math.cos(th), cy-R*math.sin(th); wx = x0+k*th; S = lambda t: f'{x0+k*t:.1f} {cy-R*math.sin(t):.1f}'
P = lambda a, b: 'M'+'L'.join(S(a+(b-a)*i/90) for i in range(91)); T = lambda x, y, s, c=D, z=15, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="600">{s}</text>'
s = f'''<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="單位圓上的點與正弦曲線同步">
<path d="M12 {cy}H466M{cx} 68V262M{x0} 68V262" stroke="{D}" stroke-width="1.3" fill="none"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{B}" stroke-width="3"/>
<path d="{P(0, 2*math.pi)}" fill="none" stroke="{B}" stroke-width="3" opacity=".55"/><path d="{P(0, th)}" fill="none" stroke="{G}" stroke-width="5"/>
<path d="M{cx+R} {cy}A{R} {R} 0 0 0 {px:.1f} {py:.1f}" fill="none" stroke="{G}" stroke-width="5"/><path d="M{cx} {cy}L{px:.1f} {py:.1f}" stroke="#fff" stroke-width="2.6"/>
<path d="M{px:.1f} {py:.1f}V{cy}M{wx:.1f} {py:.1f}V{cy}" stroke="{V}" stroke-width="3"/><path d="M{px:.1f} {py:.1f}H{wx:.1f}" stroke="{D}" stroke-dasharray="4 5"/>
<circle cx="{px:.1f}" cy="{py:.1f}" r="6.5" fill="{G}"/><circle cx="{wx:.1f}" cy="{py:.1f}" r="6.5" fill="{G}"/>
{T(cx+24, cy-9, 'θ', '#fff')}{T(px, 74, '(cos θ, sin θ)', G)}{T(x0+k*math.pi+4, cy+20, 'π', a='start')}{T(x0+k*2*math.pi-4, cy+20, '2π', a='end')}{T(x0+k*3.9, 92, 'y = sin θ', B, 17)}{T(cx, 292, '弧長 = θ', G)}{T(x0+k*math.pi, 292, '往右走 θ，高度 sin θ', V)}</svg>'''
pathlib.Path(__file__).with_name('ch_p.svg').write_text(s)
