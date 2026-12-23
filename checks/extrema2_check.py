"""13.8–13.10：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/extrema2_check.py"""
import math, itertools
from sympy import *
x, y, z, a, b, h, k, l, mu, t, c, m, r, u, v = symbols('x y z a b h k l mu t c m r u v', real=True); Q = Rational; N = 0
def ok(e, why):
    global N; N += 1; assert bool(e), why
eq = lambda p, q, w: ok(simplify(expand(sympify(p) - q)) == 0, (w, p, q))
near = lambda p, q, e, w: ok(abs(float(p) - q) <= e, (w, float(p), q))
H = lambda f: (diff(f, x, 2), diff(f, y, 2), diff(f, x, y)); dd = lambda f: expand(H(f)[0]*H(f)[1] - H(f)[2]**2)
def kind(f, p):
    s = dict(zip((x, y), p)); ok(simplify(diff(f, x).subs(s)) == 0 and simplify(diff(f, y).subs(s)) == 0, ('不是臨界點', f, p)); d = simplify(dd(f).subs(s)); A = simplify(H(f)[0].subs(s))
    return 'saddle' if d < 0 else 'none' if d == 0 else 'min' if A > 0 else 'max'
def crit(f, pts, w):
    S = {tuple(simplify(s[q]) for q in (x, y)) for s in solve([diff(f, x), diff(f, y)], [x, y], dict=True)}; ok(S == {tuple(map(sympify, p)) for p in pts}, (w, S))
# 先備
f = x**3 - 3*x*y + y**2; ok((diff(f, x), diff(f, y)) + H(f) == (3*x**2 - 3*y, -3*x + 2*y, 6*x, 2, -3), '先備1'); eq(x**2 + 6*x + y**2 - 2*y, (x + 3)**2 + (y - 1)**2 - 10, '先備2'); ok(set(solve([x**2 - y, y**2 - x], [x, y])) == {(0, 0), (1, 1)}, '先備3')
# 13.8 例 1
f = 2*x**2 + y**2 + 8*x - 6*y + 20; crit(f, [(-2, 3)], 'ex1'); eq(f, 2*(x + 2)**2 + (y - 3)**2 + 3, 'ex1'); ok(kind(f, (-2, 3)) == 'min' and dd(f) == 8, 'ex1'); near(f.subs({x: -1.9, y: 3}), 3.02, 1e-9, 'ex1'); near(f.subs({x: -2, y: 3.1}), 3.01, 1e-9, 'ex1')
# 例 2
R2 = x**2 + y**2; f = 1 - R2**Q(1, 3); eq(diff(f, x), -2*x/(3*R2**Q(2, 3)), 'ex2'); g = lambda q: (float(f.subs({x: q, y: 0})) - 1)/q; near(g(.001), -10, 1e-6, 'ex2'); near(g(1e-6), -100, 1e-4, 'ex2'); near(f.subs({x: .001, y: 0}), .99, 1e-9, 'ex2')
ok(limit(-(h**2)**Q(1, 3)/h, h, 0, '+') == -oo and limit(-(h**2)**Q(1, 3)/h, h, 0, '-') == oo, 'ex2')
ok(kind(y**2 - x**2, (0, 0)) == 'saddle', 'saddle'); f = x**2 + 3*x*y + y**2; eq(f.subs(y, -x), -x**2, 'predict'); ok(kind(f, (0, 0)) == 'saddle', 'predict')
A, B, D = symbols('A B D', nonzero=True); eq(((A*h + B*k)**2 + (A*D - B**2)*k**2)/A, A*h**2 + 2*B*h*k + D*k**2, '配方'); eq(dd(a*x**2 + b*x*y + c*y**2), 4*a*c - b**2, 'widget d')
# 例 3
f = -x**3 + 4*x*y - 2*y**2 + 1; p = (Q(4, 3), Q(4, 3)); crit(f, [(0, 0), p], 'ex3'); eq(dd(f), 24*x - 16, 'ex3'); ok(kind(f, (0, 0)) == 'saddle' and kind(f, p) == 'max', 'ex3'); e = dict(zip((x, y), p)); ok(f.subs(e) == Q(59, 27) and dd(f).subs(e) == 16 and H(f)[0].subs(e) == -8, 'ex3')
eq(f.subs(y, x), 1 + 2*x**2 - x**3, 'ex3'); eq(f.subs(x, 0), 1 - 2*y**2, 'ex3'); ok(f.subs({x: -2, y: 0}) == 9, 'ex3'); near(f.subs({x: 1.4, y: 1.4}), 2.176, 5e-4, 'ex3'); near(f.subs({x: 1.3, y: 1.3}), 2.183, 5e-4, 'ex3'); near(Q(59, 27), 2.18519, 5e-6, 'ex3')
# 例 4 與 d=0
f = x**2*y**2; eq(dd(f), -12*x**2*y**2, 'ex4'); near(f.subs({x: 3.1, y: .1}), .0961, 1e-9, 'ex4'); near(f.subs({x: 2.9, y: -.1}), .0841, 1e-9, 'ex4')
for q in (x**4 + y**4, -x**4 - y**4, x**4 - y**4, x**3 + y**3, x**2 + y**4, x**2 - y**4, x**2*y**2, (y - x**2)*(y - 2*x**2)): ok(kind(q, (0, 0)) == 'none', q)
f = (y - x**2)*(y - 2*x**2); eq(f.subs(y, m*x), x**2*(m - x)*(m - 2*x), 'supp'); eq(f.subs(y, Q(3, 2)*x**2), -x**4/4, 'supp'); eq(f.subs(y, 0), 2*x**4, 'supp')
# 例 5
f = sin(x*y); s = {y: pi/2/x}; ok([simplify(q.subs(s)) for q in (diff(f, x), diff(f, y), f)] == [0, 0, 1], 'ex5'); eq((H(f)[0]*H(f)[1] - H(f)[2]**2).subs(s), 0, 'ex5 d'); eq(H(f)[2].subs(s), -pi/2, 'ex5 fxy'); ok(kind(f, (0, 0)) == 'saddle' and dd(f).subs({x: 0, y: 0}) == -1, 'ex5')
vals = [math.sin(math.pi*i/300*j/300) for i in range(301) for j in range(301)]; near(min(vals), 0, 1e-12, 'ex5'); near(max(vals), 1, 1e-4, 'ex5'); near(math.sin(1), .841, 5e-4, 'ex5'); near(math.sin(2.7), .427, 5e-4, 'ex5')
f = x**2 + y**2*(1 - x)**3; crit(f, [(0, 0)], 'supp'); ok(kind(f, (0, 0)) == 'min' and dd(f).subs({x: 0, y: 0}) == 4 and f.subs({x: 4, y: 1}) == -11, 'supp')
# 13.8 quiz
ok(3*2 - 9 == -3, 'q'); near(sqrt(8), 2*math.sqrt(2), 1e-12, 'q')
# 13.9 例 1
V = expand(x*y*(24 - 6*x - 4*y)/3); eq(diff(V, x), y*(24 - 12*x - 4*y)/3, 'box'); eq(diff(V, y), x*(24 - 6*x - 8*y)/3, 'box'); p = (Q(4, 3), 2); e = dict(zip((x, y), p)); ok(kind(V, p) == 'max' and V.subs(e) == Q(64, 9) and dd(V).subs(e) == Q(64, 3), 'box'); ok([q.subs(e) for q in H(V)] == [-8, -Q(32, 9), -Q(8, 3)], 'box')
near(V.subs({x: 1.3, y: 2}), 7.107, 5e-4, 'box'); near(V.subs({x: 1.4, y: 2.1}), 7.056, 5e-4, 'box'); ok(Q(512, 72) == Q(64, 9) and 6*p[0] == 8 and p[1]*Q(8, 3) == 6*Q(8, 9) and p[0]*Q(8, 3) == 4*Q(8, 9) and p[0]*p[1] == 3*Q(8, 9), 'box λ')
inside = [s for s in solve([diff(V, x), diff(V, y)], [x, y]) if s[0] > 0 and s[1] > 0 and 6*s[0] + 4*s[1] < 24]; ok(inside == [p], 'box 唯一')
# 例 2
P = 8*x + 10*y - Q(1, 1000)*(x**2 + x*y + y**2) - 10000; crit(P, [(2000, 4000)], 'profit'); P0 = lambda i, j: P.subs({x: i, y: j}); ok(kind(P, (2000, 4000)) == 'max' and P0(2000, 4000) == 18000 and dd(P) == Q(3, 10**6), 'profit'); ok(P0(2100, 4000) == 17990 and P0(2000, 3900) == 17990 and P0(4000, 5000) == 11000, 'profit')
eq(P.subs({x: 2000 + u, y: 4000 + v}, simultaneous=True), 18000 - Q(1, 1000)*((u + v/2)**2 + Q(3, 4)*v**2), 'profit')
# 最小平方
def lsq(D):
    n = len(D); sx, sy, sxx, sxy = sum(p for p, _ in D), sum(q for _, q in D), sum(p*p for p, _ in D), sum(p*q for p, q in D); al = Q(n*sxy - sx*sy, n*sxx - sx*sx); be = (sy - al*sx)/Q(n)
    S = sum((a*p + b - q)**2 for p, q in D); sol = solve([diff(S, a), diff(S, b)], [a, b]); ok(sol == {a: al, b: be}, D); eq(diff(S, a, 2)*diff(S, b, 2) - diff(S, a, b)**2, 4*(n*sxx - sx**2), 'd'); eq(n*sxx - sx**2, n*sum((p - Q(sx, n))**2 for p, _ in D), 'var'); eq(n*sxy - sx*sy, n*sum((p - Q(sx, n))*(q - Q(sy, n)) for p, q in D), 'cov')
    U, W = symbols('U W'); eq(S.subs({a: al + U, b: be + W}), S.subs(sol) + sum((U*p + W)**2 for p, _ in D), '絕對極小'); return al, be, S
D3 = [(-3, 0), (-1, 1), (0, 2), (2, 3)]; al, be, S = lsq(D3); ok((al, be) == (Q(8, 13), Q(47, 26)) and S.subs({a: al, b: be}) == Q(1, 13), 'lsq3'); ok([al*p + be - q for p, q in D3] == [Q(-1, 26), Q(5, 26), Q(-5, 26), Q(1, 26)], 'lsq3'); ok(S.subs({a: Q(3, 5), b: Q(9, 5)}) == Q(2, 25), 'lsq3'); near(al, .615, 5e-4, 'lsq3'); near(be, 1.808, 5e-4, 'lsq3')
F5 = [(2, 1), (5, 2), (7, 6), (9, 12), (11, 17)]; al, be, S = lsq(F5); ok(S.subs({a: Q(19, 10), b: -5}) == Q(176, 10), 'fig43'); q = lambda p: Q(1, 5)*p*p - Q(7, 10)*p + 1; ok([(Q(19, 10)*p - 5 - w)**2 for p, w in F5] == [Q(484, 100), Q(625, 100), Q(529, 100), Q(1, 100), Q(121, 100)], 'fig43'); ok([(q(p) - w)**2 for p, w in F5] == [Q(36, 100), Q(25, 100), Q(1, 100), Q(121, 100), Q(25, 100)] and sum((q(p) - w)**2 for p, w in F5) == Q(208, 100), 'fig43'); ok([q(p) for p, _ in F5] == [Q(4, 10), Q(5, 2), Q(59, 10), Q(109, 10), Q(35, 2)], 'fig43'); near(S.subs({a: al, b: be}), 16.996, 5e-4, 'fig43 最佳')
ok(lsq([(-1, 1), (0, 3), (1, 2)])[:2] == (Q(1, 2), 2) and lsq([(1, 2), (2, 2), (3, 2)])[:2] == (0, 2), 'q')
# 13.10 例 1
f = 4*x*y; g = x**2/9 + y**2/16; X, Y = 3/sqrt(2), 2*sqrt(2); e = {x: X, y: Y}; ok(simplify(g.subs(e)) == 1 and simplify(f.subs(e)) == 24, 'lag1'); [eq(diff(f, w).subs(e), 24*diff(g, w).subs(e), 'lag1') for w in (x, y)]; S = solve([diff(f - l*g, x), diff(f - l*g, y), g - 1], [x, y, l]); ok([s for s in S if s[0] > 0 and s[1] > 0] == [(3*sqrt(2)/2, Y, 24)], 'lag1'); eq(4*(3*cos(t))*(4*sin(t)), 24*sin(2*t), 'lag1'); eq(-Y/X, -Q(4, 3), 'lag1'); eq(-16*X/(9*Y), -Q(4, 3), 'lag1')
# 反例
ok(set(solve([1 - l*y, 1 - l*x, x*y - 1], [x, y, l])) == {(1, 1, 1), (-1, -1, -1)}, 'xy=1'); near(10.1, 10 + 1/10, 1e-12, 'xy=1'); ok([diff(y**2 - x**3, w).subs({x: 0, y: 0}) for w in (x, y)] == [0, 0], '尖點')
# 例 3
f = 2*x**2 + y**2 + 3*z**2; g = 2*x - 3*y - 4*z; ok(solve([diff(f - l*g, w) for w in (x, y, z)] + [g - 49], [x, y, z, l]) == {x: 3, y: -9, z: -4, l: 6}, 'lag3'); ok(f.subs({x: 3, y: -9, z: -4}) == 147 and g.subs({x: 5, y: -9, z: -3}) == 49 and f.subs({x: 5, y: -9, z: -3}) == 158, 'lag3'); ok(Q(2) + 9 + Q(16, 3) == Q(49, 3) and Q(49**2)/Q(49, 3) == 147, 'lag3'); ok(49/math.sqrt(29) < 13 and 169 > 147, 'lag3')
# 例 4
f = x**2 + 2*y**2 - 2*x + 3; S = {s[:2] for s in solve([diff(f, x) - 2*l*x, diff(f, y) - 2*l*y, R2 - 10], [x, y, l])}; ok(S == {(-1, 3), (-1, -3), (sqrt(10), 0), (-sqrt(10), 0)}, 'lag4'); ok(f.subs({x: -1, y: 3}) == 24 and f.subs({x: 1, y: 0}) == 2, 'lag4'); near(f.subs({x: sqrt(10), y: 0}), 6.675, 5e-4, 'lag4'); near(f.subs({x: -sqrt(10), y: 0}), 19.325, 5e-4, 'lag4'); eq((x**2 + 2*(10 - x**2) - 2*x + 3), 24 - (x + 1)**2, 'lag4'); eq(f, (x - 1)**2 + 2*y**2 + 2, 'lag4')
# 例 5
T = 20 + 2*x + 2*y + z**2; r3 = sqrt(3); C = [(3, -1, 1), (-1, 3, 1)] + [((3 + s*2*r3)/3, (3 + s*2*r3)/3, (3 - s*4*r3)/3) for s in (1, -1)]
for i, p in enumerate(C):
    e = dict(zip((x, y, z), p)); eq(x.subs(e) + y.subs(e) + z.subs(e), 3, 'lag5'); eq((x**2 + y**2 + z**2).subs(e), 11, 'lag5'); eq(T.subs(e), 25 if i < 2 else Q(91, 3), 'lag5'); eq(Matrix([[2, 2, 2*z], [2*x, 2*y, 2*z], [1, 1, 1]]).det().subs(e), 0, 'lag5 共面')
eq((20 + 2*(3 - z) + z**2), 25 + (z - 1)**2, 'lag5'); S = solve([x + y + z - 3, x**2 + y**2 + z**2 - 11, Matrix([[2, 2, 2*z], [2*x, 2*y, 2*z], [1, 1, 1]]).det()], [x, y, z]); ok({tuple(simplify(q) for q in s) for s in S} == {tuple(simplify(q) for q in p) for p in C}, 'lag5 全部解'); near(Q(91, 3), 30.33, 5e-3, 'lag5')
# 13.10 quiz
S = solve([2*x - l, 2*y - 2*l, x + 2*y - 5], [x, y, l]); ok(S == {x: 1, y: 2, l: 2}, 'q'); eq((sqrt(2))**2, 2, 'q'); near(max((w*(1 - w*w), w) for w in [i/20000 for i in range(1, 20000)])[1], 1/math.sqrt(3), 1e-4, '圓木')
# 考古題
def exam(f, table, w): crit(f, list(table), w); [ok(kind(f, p) == q[0] and simplify(f.subs(dict(zip((x, y), p))) - q[1]) == 0, (w, p)) for p, q in table.items()]
exam(x**3 - 3*x + y**2 - 4*y, {(1, 2): ('min', -6), (-1, 2): ('saddle', -2)}, '2026-q2-6')
f = x**2 + x*y + y**2 - 3*x - 3*y; ok((diff(f, x), diff(f, y)) == (2*x + y - 3, x + 2*y - 3) and dd(f) == 3, '2026-final-6'); exam(f, {(1, 1): ('min', -3)}, '2026-final-6'); eq(f, (x - 1 + (y - 1)/2)**2 + Q(3, 4)*(y - 1)**2 - 3, '2026-final-6')
f = x**3 + y**3 - 3*x*y; exam(f, {(0, 0): ('saddle', 0), (1, 1): ('min', -1)}, '2025-q2-5'); near(f.subs({x: 1.1, y: 1}), -.969, 1e-9, '2025-q2-5'); near(f.subs({x: .9, y: .9}), -.972, 1e-9, '2025-q2-5')
g = 9*x*y - x**3 - y**3; exam(g, {(0, 0): ('saddle', 0), (3, 3): ('max', 27)}, '2025-final-5'); eq(g.subs({x: 3*u, y: 3*v}), -27*f.subs({x: u, y: v}), '2025-final-5'); ok(dd(g).subs({x: 3, y: 3}) == 243 and g.subs({x: -10, y: 0}) == 1000, '2025-final-5')
f = x**4 - 2*x**2 - 2*x*y**2 - y**2; exam(f, {(0, 0): ('max', 0), (1, 0): ('saddle', -1), (-1, 0): ('min', -1), (-Q(1, 2), sqrt(3)/2): ('saddle', -Q(7, 16)), (-Q(1, 2), -sqrt(3)/2): ('saddle', -Q(7, 16))}, '2024-q2-4'); ok([dd(f).subs({x: i, y: j}) for i, j in ((0, 0), (1, 0), (-1, 0), (-Q(1, 2), sqrt(3)/2))] == [8, -48, 16, -12], '2024-q2-4')
f = exp(-x*y/2); ok(kind(f, (0, 0)) == 'saddle' and dd(f).subs({x: 0, y: 0}) == -Q(1, 4), '2024-final-4'); eq(H(f)[0], y**2/4*f, '2024-final-4'); eq(H(f)[2], (x*y/4 - Q(1, 2))*f, '2024-final-4')
for i, j in itertools.product((1, -1), repeat=2): e = {x: i*sqrt(2)/2, y: j*sqrt(2)/2}; eq((diff(f, x)*2*y - diff(f, y)*2*x).subs(e), 0, '2024-final-4'); eq(f.subs(e), exp(-Q(i*j, 4)), '2024-final-4')
near(exp(-Q(1, 4)), .779, 5e-4, '2024-final-4'); near(exp(Q(1, 4)), 1.284, 5e-4, '2024-final-4')
# 綜合 quiz
ok(kind(x**2 - 4*x*y + y**2, (0, 0)) == 'saddle' and dd(x**2 - 4*x*y + y**2) == -12, 'q'); f = 4*x*y - x**4 - y**4; ok(all(kind(f, (i, i)) == 'max' and dd(f).subs({x: i, y: i}) == 128 for i in (1, -1)), 'q'); ok(kind(x**2 + y**2 - x, (Q(1, 2), 0)) == 'min', 'q')
print(f'extrema2_check: {N} 個 assert 全部通過')
