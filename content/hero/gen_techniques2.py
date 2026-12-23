"""techniques2 頁的圖：橫幅 techniques2.svg（1/x² 從 1 到無窮遠，面積是 1），以及內文 <figure data-fig="名稱"> 的小圖。座標全部由函數算出。
重畫：.venv/bin/python content/hero/gen_techniques2.py，再執行 tools/build.py techniques2。"""
import pathlib, re
from math import pi, sin, cos, exp, sqrt, hypot, atan2, atan
from gen_techniques import fig, R, B, G, AM
HERE = pathlib.Path(__file__).resolve().parent; RED = '#c0392b'
def hero():
    X = lambda v: 46+v*45; Y = lambda y: 280-y*225; f = lambda x: 1/x**2; w = 'rgba(255,255,255,.75)'
    d = lambda P: 'M'+'L'.join(f'{X(a):.1f} {Y(b):.1f}' for a, b in P)
    t = lambda x, y, s, c='#fff', z=17, k='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z}" fill="{c}" text-anchor="{k}" font-weight="600">{s}</text>'
    a = lambda p, q, c: f'<path d="{d([(p, 0), *[(x, f(x)) for x in R(p, q)], (q, 0)])}Z" fill="{c}"/>'
    return f'''<svg class="hero-art" viewBox="0 0 480 330" role="img" aria-label="1/x² 從 1 往右到無窮遠的面積是 1">
{a(1, 2, "#3f7fbf")}{a(2, 4, "#d9962b")}{a(4, 8.4, "#4f9d78")}<path d="M{X(0)} {Y(0)}H462M{X(0)} {Y(0)}V24" stroke="{w}" stroke-width="1.6" fill="none"/>
<path d="{d([(x, f(x)) for x in R(.94, 8.6, 160)])}" stroke="#fff" stroke-width="3.4" fill="none"/>
{t(X(1.42), Y(.17), "1/2", z=20)}{t(X(3.1), Y(.17), "1/4", "#ffd98a")}{t(X(6), Y(.09), "1/8", "#a9e0c4")}{t(X(1.75), Y(.6), "y = 1/x²", z=19, k="start")}{t(X(3.1), Y(.82), "1/2 + 1/4 + 1/8 + ⋯ = 1", "#ffe08a", 20, "start")}
{"".join(t(X(v), 302, str(v), w, 14) for v in (1, 2, 4, 8))}{t(452, 302, "→ ∞", w, 15)}</svg>'''
def tri(opp, adj, hyp, ang, title, root):
    """直角三角形：θ 在左下，直角在右下；root 指出哪一邊是題目的根號"""
    A, Bx, Cy, w, h = (70, 200), 330, 40, 460, 240; c = lambda k: RED if k == root else B; m = atan2(A[1]-Cy, Bx-A[0]); hx, hy = (A[0]+Bx)/2, (A[1]+Cy)/2
    t = lambda x, y, s, col, a='middle': f'<text x="{x:.0f}" y="{y:.0f}" font-size="17" font-weight="600" fill="{col}" text-anchor="{a}" paint-order="stroke" stroke="#fff" stroke-width="4">{s}</text>'
    l = lambda x1, y1, x2, y2, col: f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="3.4" stroke-linecap="round"/>'
    o = f'<path d="M{A[0]} {A[1]}H{Bx}V{Cy}Z" fill="#eef2fa"/><path d="M{Bx-16} {A[1]}v-16h16" stroke="#77716a" fill="none"/><path d="M{A[0]+44} {A[1]}A44 44 0 0 0 {A[0]+44*cos(m):.1f} {A[1]-44*sin(m):.1f}" stroke="{G}" stroke-width="2.4" fill="none"/>'
    o += l(*A, Bx, A[1], c('adj'))+l(Bx, A[1], Bx, Cy, c('opp'))+l(*A, Bx, Cy, c('hyp'))+t(A[0]+62, A[1]-13, 'θ', G)+t((A[0]+Bx)/2, A[1]+25, adj, c('adj'))+t(Bx+12, (A[1]+Cy)/2+6, opp, c('opp'), 'start')+t(hx-12, hy-10, hyp, c('hyp'), 'end')
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" style="display:block;margin:.4rem auto;width:100%;max-width:{w}px;background:#fff;border:1px solid #e8e2d6;border-radius:8px">{o}</svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">{title}</p>'
F = {}
F['t1'] = tri('x', '√(9 − x²)', '3', 0, 'sin θ = x/3。紅色那一邊是題目的根號。', 'adj'); F['t2'] = tri('2x', '1', '√(4x² + 1)', 0, 'tan θ = 2x。紅色那一邊是題目的根號。', 'hyp')
F['t3'] = tri('x', '1', '√(x² + 1)', 0, 'tan θ = x。紅色那一邊是題目的根號。', 'hyp'); F['t4'] = tri('√(x² − 3)', '√3', 'x', 0, 'sec θ = x/√3。紅色那一邊是題目的根號。', 'opp')
line = lambda P, c, w=2, dash='': (lambda X, Y, d, tx: f'<path d="{d(P)}" stroke="{c}" stroke-width="{w}" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def arc(X, Y, d, tx): return f'<path d="{d([(0, 0), (1, .5)])}" stroke="{AM}" stroke-width="2" stroke-dasharray="6 5"/><path d="{d([(x, x*x/2) for x in R(0, 1)])}" stroke="{RED}" stroke-width="7" opacity=".45" fill="none"/><circle cx="{X(1):.1f}" cy="{Y(.5):.1f}" r="5" fill="{RED}"/>'+tx(1, .5, '(1, 1/2)', RED, 'start', 9, 6)+tx(.42, .27, '直線 1.118', AM, 'end', -4, 0)+tx(.72, .2, '弧長 1.148', RED, 'start', 6, 0)
F['arc'] = fig((-.5, 1.5), (-.1, .95), lambda x: x*x/2, (0, 0), [(1.3, .845, 'y = x²/2', B, 'end', -10, 0)], [(.5, '0.5'), (1, '1')], [(.5, '0.5')], '拋物線比兩端點的直線長一點', extra=arc)
def two(a, b): return f'<div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center"><div style="flex:1 1 260px;max-width:460px">{a}</div><div style="flex:1 1 260px;max-width:460px">{b}</div></div>'
F['conv'] = two(fig((-.4, 5.2), (-.12, 1.3), lambda x: exp(-x), (0, 5.2), [(.8, .62, 'y = e⁻ˣ', B, 'start', 6, 0, 17), (.62, .2, '面積 1', B, 'middle', 6, 0, 17)], [(1, '1'), (3, '3'), (5, '5')], [(1, '1')], 'a：往右無限延伸，面積是 1', cur=(-.15, 5.2)), fig((-.4, 5.2), (-.12, 1.3), lambda x: 1/(1+x*x), (0, 5.2), [(.95, .62, 'y = 1/(x² + 1)', B, 'start', 6, 0, 17), (.72, .24, '面積 π/2', B, 'middle', 4, 0, 17)], [(1, '1'), (3, '3'), (5, '5')], [(1, '1')], 'b：往右無限延伸，面積是 π/2'))
F['neg'] = fig((-.6, 9), (-.165, .05), lambda x: (1-x)*exp(-x), (1, 9), [(3.6, -.085, 'y = (1 − x)e⁻ˣ', B, 'start', 8, 0), (2.4, -.055, '積分值 −1/e', RED, 'middle', 14, 0, 16)], [(1, '1'), (4, '4'), (8, '8')], [(-.1, '−0.1')], '區域在 x 軸下方：面積 1/e，積分值 −1/e', cur=(.72, 9), fill='#f7dcd8')
def bell(X, Y, d, tx): f = lambda x: 1/(exp(x)+exp(-x)); return f'<path d="{d([(-4, 0), *[(x, f(x)) for x in R(-4, 0)], (0, 0)])}Z" fill="#fbeccb"/>'
F['bell'] = fig((-4.2, 4.2), (-.07, .62), lambda x: 1/(exp(x)+exp(-x)), (0, 4), [(.7, .42, 'y = eˣ/(1 + e²ˣ)', B, 'start', 8, 0), (.55, .16, 'π/4', B, 'middle', 6, 0, 17), (-.55, .16, 'π/4', AM, 'middle', -6, 0, 17)], [(-3, '−3'), (-1, '−1'), (1, '1'), (3, '3')], [(.5, '1/2')], '在 x = 0 拆開，兩段各是 π/4', extra=bell, cur=(-4, 4), h=250)
F['cube'] = fig((-.16, 1.5), (-.5, 6), lambda x: min(x, 1e9)**(-1/3) if x > .0047 else 5.97, (.0047, 1), [(.06, 3.2, 'y = 1/∛x', B, 'start', 14, 0), (.45, .55, '面積 3/2', B, 'middle', 0, 0, 17), (1, 1, '(1, 1)', RED, 'start', 6, -8)], [(.5, '0.5'), (1, '1')], [(2, '2'), (4, '4')], '左邊沿著 y 軸無限往上，面積仍然是 3/2', cur=(.0047, 1.45), h=300)
def horn(X, Y, d, tx):
    q = [(x, 1/x) for x in R(1, 10)]; e = lambda x, c, sw=1.4: f'<ellipse cx="{X(x):.1f}" cy="{Y(0):.1f}" rx="{max(2, 11/x):.1f}" ry="{Y(0)-Y(1/x):.1f}" fill="{c}" stroke="{B}" stroke-width="{sw}"/>'
    return f'<path d="{d([*q, *[(x, -y) for x, y in reversed(q)]])}Z" fill="#dfe7f5"/><path d="{d([(x, -y) for x, y in q])}" stroke="{B}" stroke-width="2.4" fill="none"/>'+''.join(e(x, 'none', 1) for x in (6, 4, 2.7, 1.8))+e(1, '#b9c8e6')+f'<path d="M{X(3.3):.1f} {Y(0):.1f}V{Y(1/3.3):.1f}" stroke="{RED}" stroke-width="2.6"/>'+tx(3.3, 1/3.3, '半徑 1/x', RED, 'middle', 6, -10)
F['horn'] = fig((-.4, 10.4), (-1.25, 1.3), lambda x: 1/x, (1, 1), [(1.35, .8, 'y = 1/x', B, 'start', 10, 0)], [(1, '1'), (5, '5'), (10, '10')], [(1, '1'), (-1, '−1')], '體積是 π，表面積是無限', extra=horn, w=560, h=270, cur=(1, 10))
F['gauss'] = fig((.5, 3.7), (-.05, .62), lambda x: exp(-x*x), (1, 3.6), [(1.55, .235, 'y = e⁻ˣ（比較大，收斂）', AM, 'start', 10, 0), (1.55, .06, 'y = e^(−x²)', B, 'start', 14, -8)], [(1, '1'), (2, '2'), (3, '3')], [], 'x ≥ 1 時藍線永遠在黃線下方，兩線在 x = 1 相遇', extra=lambda X, Y, d, tx: f'<path d="{d([(1, 0), *[(x, exp(-x)) for x in R(1, 3.6)], (3.6, 0)])}Z" fill="#fbeccb"/><path d="{d([(1, 0), *[(x, exp(-x*x)) for x in R(1, 3.6)], (3.6, 0)])}Z" fill="#dfe7f5"/><path d="{d([(x, exp(-x)) for x in R(.75, 3.6)])}" stroke="{AM}" stroke-width="2.6" fill="none"/><path d="M{X(1):.1f} {Y(0):.1f}V{Y(exp(-1)):.1f}" stroke="{RED}" stroke-width="2"/>', cur=(.78, 3.6))
def circ():
    X = lambda v: 60+v*190; Y = lambda v: 225-v*190; P = lambda a, b: 'M'+'L'.join(f'{X(cos(t)):.1f} {Y(sin(t)):.1f}' for t in R(a, b)); t = lambda x, y, s, c, a='start': f'<text x="{x:.0f}" y="{y:.0f}" font-size="15" font-weight="600" fill="{c}" text-anchor="{a}">{s}</text>'; T = '四分之一圓的弧長是 π/2'
    return f'<svg viewBox="0 0 400 265" role="img" aria-label="{T}" style="display:block;margin:.4rem auto;width:100%;max-width:420px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M30 {Y(0)}H300M{X(0)} 250V14" stroke="#77716a"/><path d="M{X(1)} {Y(0)}V80" stroke="{AM}" stroke-width="2" stroke-dasharray="6 5"/><path d="{P(0, pi/2)}" stroke="{B}" stroke-width="4" fill="none"/><circle cx="{X(1)}" cy="{Y(0)}" r="5" fill="{RED}"/>{t(X(.62), Y(.5), "y = √(1 − x²)", B, "end")}{t(X(1)+9, Y(0)-12, "這裡切線垂直", RED)}{t(X(1), 246, "1", "#6d685d", "middle")}{t(X(0)-8, Y(1)+5, "1", "#6d685d", "end")}</svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">{T}</p>'
F['circ'] = circ()
def tr(n):
    def e(X, Y, d, tx):
        q = [(pi*i/n, sin(pi*i/n)) for i in range(n+1)]; return f'<path d="{d(q)}Z" fill="#fbeccb"/>'+''.join(f'<path d="M{X(x):.1f} {Y(0):.1f}V{Y(y):.1f}" stroke="#c9a65a"/>' for x, y in q)
    def a(X, Y, d, tx): q = [(pi*i/n, sin(pi*i/n)) for i in range(n+1)]; return e(X, Y, d, tx)+f'<path d="{d(q)}" stroke="{AM}" stroke-width="2.6" fill="none"/>'
    return fig((-.2, 3.4), (-.14, 1.22), sin, (0, 0), [(pi/2, .42, {4: '1.896', 8: '1.974'}[n], AM, 'middle', 0, 0, 19)], [(pi/2, 'π/2'), (pi, 'π')], [(1, '1')], f'n = {n}：弦在曲線下方，低估', extra=a, cur=(0, pi))
F['trap'] = two(tr(4), tr(8))
def hy(X, Y, d, tx): q = [(i/3, sqrt(1+i*i/9)) for i in range(4)]; return f'<path d="{d([(0, 0), *q, (1, 0)])}Z" fill="#fbeccb"/>'+''.join(f'<path d="M{X(x):.1f} {Y(0):.1f}V{Y(y):.1f}" stroke="#c9a65a"/>' for x, y in q)+f'<path d="{d(q)}" stroke="{AM}" stroke-width="2.6" fill="none"/>'+tx(.5, .4, 'n = 3：1.1544', AM, z=17)
F['hyp'] = fig((-.35, 1.35), (-.17, 1.75), lambda x: sqrt(1+x*x), (0, 0), [(.62, 1.19, 'y = √(1 + x²)', B, 'middle', -30, -22), (0, 1, "f″(0) = 1 最大", RED, 'end', 104, 28)], [(1/3, '1/3'), (2/3, '2/3'), (1, '1')], [], '曲線向上凹，弦在上方，梯形法高估', extra=hy, cur=(-.25, 1.25))
if __name__ == '__main__':
    (HERE/'techniques2.svg').write_text(hero()); md = HERE.parent/'techniques2.md'; t = md.read_text(); use = re.findall(r'<figure data-fig="(\w+)"', t)
    md.write_text(re.sub(r'<figure data-fig="(\w+)"[^\n]*</figure>', lambda m: f'<figure data-fig="{m[1]}" style="margin:0">{F[m[1]]}</figure>', t)); print('圖', len(use), '沒用到', set(F)-set(use))
