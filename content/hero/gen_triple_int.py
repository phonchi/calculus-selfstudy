"""triple_int 橫幅：球座標小塊 ρ₁≤ρ≤ρ₂、φ₁≤φ≤φ₂、θ₁≤θ≤θ₂，三邊長 Δρ、ρΔφ、ρ sinφ Δθ。斜投影座標由函數算出。"""
import math, pathlib
W, H = 480, 330; B, R, G, A, V = '#7cc4f0', '#ff8f7d', '#9be7b9', '#f5b041', '#d7b3f5'; D = math.pi/180
def P(r, f, t): x, y, z = r*math.sin(f)*math.cos(t), r*math.sin(f)*math.sin(t), r*math.cos(f); return 165+(y-.62*x)*82, 236+.42*x*82*.75-z*82
path = lambda q: 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in q); rng = lambda a, b, n=40: [a+(b-a)*i/n for i in range(n+1)]
C = lambda q, c, w, o=1, d='': f'<path d="{path(q)}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{o}" stroke-linecap="round"{d}/>'
F = lambda q, c: f'<path d="{path(q)}Z" fill="{c}" stroke="#1c3b3b" stroke-width="1.2" stroke-linejoin="round"/>'
T = lambda p, t, c, dx=0, dy=0, a='start': f'<text x="{p[0]+dx:.0f}" y="{p[1]+dy:.0f}" font-size="16" font-weight="600" fill="{c}" text-anchor="{a}">{t}</text>'
r1, r2, f1, f2, t1, t2 = 1.75, 2.5, 38*D, 60*D, 40*D, 74*D; s = ''
for p in (P(3.1, 90*D, 0), P(3.35, 90*D, 90*D), P(2.75, 0, 0)): s += C([P(0, 0, 0), p], '#fff', 1.5, .6)
s += ''.join(C([P(r1, f, t) for f in rng(0, 90*D)], B, 1.4, .6) for t in (0, t1, t2, 90*D)) + ''.join(C([P(r1, f, t) for t in rng(0, 90*D)], B, 1.4, .6) for f in (f1, f2, 90*D))
s += ''.join(C([P(0, 0, 0), P(r1, f, t)], '#fff', 1, .45, ' stroke-dasharray="4 4"') for f in (f1, f2) for t in (t1, t2))
s += F([P(r1, f1, t) for t in rng(t1, t2)]+[P(r2, f1, t) for t in rng(t2, t1)], '#ffe3a8') + F([P(r1, f, t1) for f in rng(f1, f2)]+[P(r2, f, t1) for f in rng(f2, f1)], '#d99a35')
s += F([P(r2, f1, t) for t in rng(t1, t2)]+[P(r2, f, t2) for f in rng(f1, f2)]+[P(r2, f2, t) for t in rng(t2, t1)]+[P(r2, f, t1) for f in rng(f2, f1)], A)
s += C([P(r1, f1, t1), P(r2, f1, t1)], R, 4.5) + C([P(r2, f, t2) for f in rng(f1, f2)], V, 4.5) + C([P(r2, f1, t) for t in rng(t1, t2)], G, 4.5)
s += T(P((r1+r2)/2, f1, t1), 'Δρ', R, -10, -4, 'end') + T(P(r2, (f1+f2)/2, t2), 'ρ Δφ', V, 12, 6) + T(P(r2, f1, (t1+t2)/2), 'ρ sin φ Δθ', G, -8, -14) + T((462, 312), 'ΔV ≈ ρ² sin φ Δρ Δφ Δθ', '#fff', a='end') + T(P(2.75, 0, 0), 'z', '#fff', 8, 8)
pathlib.Path(__file__).with_name('triple_int.svg').write_text(f'<svg class="hero-art" viewBox="0 0 {W} {H}" role="img" aria-label="球座標的小塊，三個邊長是 Δρ、ρΔφ、ρ sin φ Δθ">{s}</svg>')
