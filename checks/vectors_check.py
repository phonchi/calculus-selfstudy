"""11.6、11.7、12.1、12.2：講義例題、考古題、測驗與內文數字。 .venv/bin/python checks/vectors_check.py"""
import math
from sympy import *
x, y, z, t, h, m, u, a, s = symbols('x y z t h m u a s', real=True); r, p = symbols('r rho', positive=True); th, ph = symbols('theta phi', real=True); R = Rational; N = 0; X3 = (x, y, z)
def ok(c, w=''):
    global N; N += 1; assert bool(c), w
def eq(A, B, w=''): ok(simplify(sympify(A) - sympify(B)) == 0, f'{w}: {A} != {B}')
def near(A, B, e, w=''): ok(abs(float(A) - float(B)) <= e, f'{w}: {float(A)} vs {B}')
def vec(A, B, w=''): ok(len(A) == len(B) and all(simplify(sympify(i) - sympify(j)) == 0 for i, j in zip(A, B)), f'{w}: {list(A)} != {list(B)}')
V = lambda *c: Matrix(c); at = lambda F, P: F.subs(dict(zip(X3, P)), simultaneous=True); on = lambda F, *Ps: [eq(at(F, P), 0, f'{P} 在 {F}') for P in Ps]
cyl = lambda P: (P[0]*cos(P[1]), P[0]*sin(P[1]), P[2]); s2c = lambda P: (P[0]*sin(P[2]), P[1], P[0]*cos(P[2])); sph = lambda P: cyl(s2c(P))
def r2c(P): q = atan2(P[1], P[0]); return sqrt(P[0]**2 + P[1]**2), q if q >= 0 else q + 2*pi, P[2]
def r2s(P): q = sqrt(sum(c**2 for c in P)); return simplify(q), r2c(P)[1], acos(simplify(P[2]/q))
CY = {x: r*cos(th), y: r*sin(th)}; SP = {x: p*sin(ph)*cos(th), y: p*sin(ph)*sin(th), z: p*cos(ph)}
D = lambda F, v=t: F.diff(v)
def dc(F, T, w=''):  # 導數與定義的差商極限一致
    for c in F: eq(limit((c.subs(t, T + h) - c.subs(t, T))/h, h, 0), c.diff(t).subs(t, T), w)
def kind(q, e):
    """對角型 q=[α,β,γ]、右邊 e 的分類；頁面的數負號規則"""
    if e == 0: return 'point' if len({sign(c) for c in q}) == 1 else 'cone'
    return ('ellipsoid', 'one', 'two', 'empty')[sum(bool(c/e < 0) for c in q)]
# 先備檢查
eq(x**2 - 4*x + 2*y**2 + 4*y, (x - 2)**2 + 2*(y + 1)**2 - 6); vec(r2c((-1, 1, 0)), (sqrt(2), 3*pi/4, 0)); eq(limit(sin(3*t)/t, t, 0), 3); eq(diff(exp(-t)*(t + 1)**2, t), exp(-t)*(t + 1)*(1 - t))
U, W = V(1, 2, 2), V(3, 0, -4); eq(U.norm(), 3); eq(W.norm(), 5); eq(U.dot(W), -5); near(deg(acos(R(-1, 3))), 109.5, .05); C = U.cross(W); vec(C, (-8, 10, -6)); eq(C.dot(U), 0); eq(C.dot(W), 0); vec(W.cross(U), -C)
vec([c.subs(t, 2) for c in (1 + 2*t, -t, 2 + 3*t)], (5, -2, 8)); P, Q, S = V(1, 0, 0), V(0, 2, 0), V(0, 0, 3); n = (Q - P).cross(S - P); vec(n, (6, 3, 2)); ok(all(n.dot(k) == 6 for k in (P, Q, S))); eq(abs(6 + 3 + 2 - 6)/n.norm(), R(5, 7))
# 11.6
on(z - y**2, (3, -2, 4), (-7, -2, 4), (0, 1, 1), (0, 2, 4)); on(z - sin(x), (pi/2, 5, 1), (3*pi/2, 0, -1)); on(x**2 + y**2 - 4, (2, 0, 0), (2, 0, 5), (2, 0, -100))
ok(kind((1, 1, -1), -1) == 'two' and kind((R(1, 4), 1, -R(1, 4)), 1) == 'one' and kind((-1, -1, -1), 1) == 'empty' and kind((1, 1, 1), 0) == 'point' and kind((1, 1, -1), 0) == 'cone')
F = 4*x**2 - 3*y**2 + 12*z**2 + 12; ok(kind((4, -3, 12), -12) == 'two'); eq(F/-12, y**2/4 - x**2/3 - z**2 - 1); on(F, (0, 2, 0), (0, -2, 0), (3, 4, 0), (0, 4, sqrt(3))); eq(R(16, 4) - 1, 3)
F = x - y**2 - 4*z**2; on(F, (4, 2, 0), (4, 0, 1), (4, 0, -1), (2, 1, R(1, 2)))
F = x**2 + 2*y**2 + z**2 - 4*x + 4*y - 2*z + 3; eq(F, (x - 2)**2 + 2*(y + 1)**2 + (z - 1)**2 - 4); on(F, (4, -1, 1), (2, -1, 3), (2, -1 + sqrt(2), 1)); near(sqrt(2), 1.41, .005)
rot = lambda P, A, ax: (P[0]*cos(A) - P[1]*sin(A), P[0]*sin(A) + P[1]*cos(A), P[2]) if ax == 'z' else (P[0]*cos(A), P[1], P[0]*sin(A))
eq(at(x**2 + y**2 - 1/z**2, rot((0, 1/t, t), th, 'z')), 0, 'ex5a'); eq(at(x**2 + z**2 - y**3/9, rot((r**3/3, r**2, 0), th, 'y')), 0, 'ex5b'); on(9*x**2 - y**3, (sqrt(3), 3, 0)); on(x**2 + z**2 - y**3/9, (0, 3, sqrt(3))); on(x**2 + y**2 - 1/z**2, (R(1, 2), 0, 2))
F = x**2 + 3*y**2 + z**2 - 9; eq(at(F, rot((sqrt(9 - 3*t**2), t, 0), th, 'y')), 0, 'ex6'); on(F, (sqrt(6), 1, 0), (sqrt(3), 1, sqrt(3)), (0, sqrt(3), 0))
F = x**2/4 + y**2 - z**2/4 - 1; eq((x/2 - z/2)*(x/2 + z/2) - (1 - y)*(1 + y), F); X = solve([x/2 - z/2 - m*(1 - y), x/2 + z/2 - (1 + y)/m], [x, y], dict=True)[0]; eq(F.subs(X), 0, '直線族'); on(F, (2, t, 2*t), (2, t, -2*t))
# 11.6 quiz
on(x**2 + z**2 - 9, (3, 7, 0)); ok(kind((1, 1, -1), -4) == 'two'); on(x**2 + y**2 - z**2 + 4, (0, 0, 2)); eq(at(x**2 + z**2 - 4*y**2, rot((2*t, t, 0), th, 'y')), 0); ok(kind((-R(1, 4), -1, R(1, 9)), 1) == 'two')
# 11.7
vec(cyl((4, 5*pi/6, 3)), (-2*sqrt(3), 2, 3)); near(-2*sqrt(3), -3.46, .005); vec(r2c((-2*sqrt(3), 2, 3)), (4, 5*pi/6, 3)); vec(r2c((1, sqrt(3), 2)), (2, pi/3, 2)); vec(cyl((-2, 4*pi/3, 2)), (1, sqrt(3), 2)); vec(cyl((-2, pi/3, 2)), (-1, -sqrt(3), 2)); vec(r2c((-1, -1, 0)), (sqrt(2), 5*pi/4, 0))
eq((x**2 + y**2 - 4*z**2).subs(CY), r**2 - 4*z**2, '3a'); eq((y**2 - x).subs(CY).subs(r, csc(th)*cot(th)), 0, '3b'); eq((csc(th)*cot(th)).subs(th, pi/2), 0); T = atan2(2, 4); eq(cos(T)/sin(T)**2, sqrt(20)); eq((x**2 + y**2 - z**2 - 1).subs(CY), r**2 - z**2 - 1)
eq((x**2 - y**2 + z**2 + 1).subs(CY), r**2*cos(2*th) + z**2 + 1, 'ex4'); on(y**2 - x**2 - z**2 - 1, (0, sqrt(2), 1), (sqrt(3), 2, 0)); eq(2*cos(pi) + 1 + 1, 0)
eq((x**2 + y**2 - z**2).subs(SP), p**2*(sin(ph)**2 - cos(ph)**2), '5a'); ok(solveset(sin(ph)**2 - cos(ph)**2, ph, Interval(0, pi)) == {pi/4, 3*pi/4}); eq(r2s((3, 4, 5))[2], pi/4); eq(r2s((3, 4, -5))[2], 3*pi/4)
eq((x**2 + y**2 + z**2 - 4*z).subs(SP), p**2 - 4*p*cos(ph), '5b'); vec(r2s((0, 2, 2)), (2*sqrt(2), pi/2, pi/4)); eq(4*cos(pi/4), 2*sqrt(2)); eq(x**2 + y**2 + z**2 - 4*z, x**2 + y**2 + (z - 2)**2 - 4)
vec(r2c((-sqrt(3), -1, 4)), (2, 7*pi/6, 4)); vec(sph((2, pi/2, 2*pi/3)), (0, sqrt(3), -1)); eq((x**2 + y**2).subs(SP), (p*sin(ph))**2); eq(sqrt(9 + 16), 5)
# 12.1
q = V(2*cos(t), -3*sin(t)); eq(q[0]**2/4 + q[1]**2/9, 1); ok([tuple(q.subs(t, k*pi/2)) for k in range(5)] == [(2, 0), (0, -3), (-2, 0), (0, 3), (2, 0)]); vec(q.subs(t, pi/4), (sqrt(2), -3*sqrt(2)/2))
q = V(4*cos(t), 4*sin(t), t); eq(q[0]**2 + q[1]**2, 16); vec(q.subs(t, 4*pi), (4, 0, 4*pi)); vec(q.subs(t, pi/2), (0, 4, pi/2)); near(2*pi, 6.28, .005)
for c in (t, -t, 2*t, t**3): eq({t: t**2 + 1, -t: t**2 + 1, 2*t: 4*t**2 + 1, t**3: t**6 + 1}[c], c**2 + 1)
Z = (6 + t**2)*(4 - t**2)/6; eq(t**2/12 + t**4/24 + Z/4, 1, 'ex4'); eq(Z, (24 - 2*t**2 - t**4)/6); ok(Z.subs(t, 1) == R(7, 2) and Z.subs(t, 2) == 0 and Z.subs(t, 0) == 4); near(sqrt(R(7, 2)), 1.87, .005); ok(solveset(Z >= 0, t, Reals) == Interval(-2, 2))
q = V(t, a, a**2 - t**2); vec([limit(c, t, 0) for c in q], (0, a, a**2)); eq(a**2 - t**2, (y**2 - x**2).subs({x: t, y: a})); near(4 - .01**2, 3.9999, 1e-9)
eq(limit(sqrt(t + 1), t, -1, '+'), 0); vec([c.subs(t, -1) for c in (t, sqrt(t + 1), t**2 + 1)], (-1, 0, 2))
ok(Interval(-2, 2) & Interval.open(-1, oo) == Interval.Lopen(-1, 2)); eq((t*cos(t))**2 + (t*sin(t))**2, t**2); eq(limit((1 - cos(t))/t, t, 0), 0); ok(limit(abs(t)/t, t, 0, '+') == 1 and limit(abs(t)/t, t, 0, '-') == -1); ok(Interval.open(0, oo) & Interval(-oo, 1) == Interval.Lopen(0, 1))
# 12.2 例 1、2
q = V(t, t**2 + 2); dc(q, 1); vec(D(q), (1, 2*t)); vec(q.subs(t, 1), (1, 3)); vec(D(q).subs(t, 1), (1, 2))
q = V(cos(t), sin(t), 2*t); A, B = D(q), q.diff(t, 2); vec(A, (-sin(t), cos(t), 2)); vec(B, (-cos(t), -sin(t), 0)); eq(A.dot(B), 0); C = A.cross(B); vec(C, (2*sin(t), -2*cos(t), 1)); eq(C.dot(A), 0); eq(C.dot(B), 0); eq(C.dot(C), 5); eq(A.dot(A), 5)
# 例 3 外擺線
q = V(5*cos(t) - cos(5*t), 5*sin(t) - sin(5*t)); A = D(q); vec(A, (-5*sin(t) + 5*sin(5*t), 5*cos(t) - 5*cos(5*t))); eq(expand_trig(A.dot(A)), expand_trig(50*(1 - cos(4*t))), 'ex3'); ok([tuple(q.subs(t, k*pi/2)) for k in range(5)] == [(4, 0), (0, 4), (-4, 0), (0, -4), (4, 0)]); ok(all(A.subs(t, k*pi/2) == zeros(2, 1) for k in range(5))); eq(q.dot(q).subs(t, pi/4), 36); vec(A.subs(t, pi/3), (-5*sqrt(3), 0)); eq(A.dot(A).subs(t, pi/4), 100)
eq(D(V(t**3, t**6)).norm().subs(t, 0), 0); eq(D(V(t**2, t**3)).norm().subs(t, 0), 0)
# 定理 12.2 以一般函數驗證
f = [Function(k)(t) for k in 'abcdef']; r1, u1 = V(*f[:3]), V(*f[3:]); eq(expand(D(r1.dot(u1)) - r1.dot(D(u1)) - D(r1).dot(u1)), 0); vec(D(r1.cross(u1)).applyfunc(expand), (r1.cross(D(u1)) + D(r1).cross(u1)).applyfunc(expand)); eq(D(r1.dot(r1)), 2*r1.dot(D(r1)))
# 例 4
q, w = V(1/t, -1, log(t)), V(t**2, -2*t, 1); eq(q.dot(D(w)), 4); eq(D(q).dot(w), -1 + 1/t); eq(D(q.dot(w)), 3 + 1/t); vec(w.cross(D(w)), (2, 2*t, 2*t**2)); vec(D(w.cross(D(w))), (0, 2, 4*t)); vec(w.cross(w.diff(t, 2)), (0, 2, 4*t)); g = lambda k: 3*k + math.log(k); near((g(1.01) - g(.99))/.02, 4.00003, 5e-6)
# 拋體、例 5–7
q = V(12*t, 16*t - R(49, 10)*t**2); vec(q.diff(t, 2), (0, -R(98, 10))); near(16/9.8, 1.63, .005); near(q[1].subs(t, 16/9.8), 13.06, .005)
vec(D(V(t**2/2, 3*t)), (t, 3)); eq((3*t)**2/18, t**2/2); I = [integrate(c, (t, 0, 1)) for c in (t**R(1, 3), 1/(t + 1), exp(-t))]; vec(I, (R(3, 4), log(2), 1 - exp(-1))); [near(i, j, 5e-4) for i, j in zip(I, (.75, .693, .632))]; near(sqrt(sum(i**2 for i in I)), 1.20, .005); [near(i, j, 5e-4) for i, j in zip((.5**(1/3), 1/1.5, math.exp(-.5)), (.794, .667, .607))]
q = V(sin(2*t)/2 + 3, 2*cos(t) - 4, atan(t) + 1); vec(D(q), (cos(2*t), -2*sin(t), 1/(1 + t**2))); vec(q.subs(t, 0), (3, -2, 1)); eq(-2 + integrate(-2*sin(s), (s, 0, t)), 2*cos(t) - 4)
# 12.2 quiz
vec(D(V(t**2, t**3)).subs(t, -1), (-2, 3)); A = D(V(t**2 - 2*t, t**3 - 3*t)); ok(solve(list(A), t) in ([(1,)], {t: 1}, [1])); vec(A.subs(t, -1), (-4, 0)); G = V(t**2/2, t, exp(t)); vec(D(G.subs(t, 2*t)), (4*t, 2, 2*exp(2*t))); q = V(exp(t) + 3, t**2 + 1); vec(D(q), (exp(t), 2*t)); vec(q.subs(t, 0), (4, 1)); q = V(3*cos(t), 3*sin(t), 4); eq(q.norm(), 5); eq(q[2]/5, R(4, 5))
# 考古題：座標
on(x**2 + y**2 - z, (1, 2, 5), (sqrt(5), 0, 5)); eq((x**2 + y**2 - z**2 - 4).subs(CY), r**2 - z**2 - 4); ok(kind((1, 1, -1), 4) == 'one'); eq(SP[x].subs(p, 4*csc(ph)*sec(th)), 4); eq(r2s((4, 3, 0))[0], 5); eq(4*csc(pi/2)*R(5, 4), 5)
P = (sqrt(3), -1, 2); vec(r2c(P), (2, 11*pi/6, 2)); vec(r2s(P), (2*sqrt(2), 11*pi/6, pi/4)); vec(sph((2*sqrt(2), 11*pi/6, pi/4)), P)
P = (6, pi/3, pi/6); vec(s2c(P), (3, pi/3, 3*sqrt(3))); vec(sph(P), (R(3, 2), 3*sqrt(3)/2, 3*sqrt(3))); near(3*sqrt(3)/2, 2.60, .005); near(3*sqrt(3), 5.20, .005)
P = (-2, 2, 2*sqrt(2)); vec(r2c(P), (2*sqrt(2), 3*pi/4, 2*sqrt(2))); vec(r2s(P), (4, 3*pi/4, pi/4)); vec(sph((4, 3*pi/4, pi/4)), P)
F = y**2 + 3*x + 1; eq(F.subs(CY), r**2*sin(th)**2 + 3*r*cos(th) + 1); ok(F.subs({x: 0, y: 2}) == 5); eq((x**2 + y**2 + z**2 - 9).subs(CY), r**2 + z**2 - 9); on(x**2 + y**2 + z**2 - 9, (2, 2, 1))
eq((x**2 - y**2 - 2*z).subs(SP), p**2*sin(ph)**2*cos(2*th) - 2*p*cos(ph), '12d'); eq((x**2 - y**2 - 2*z).subs(SP).subs(p, 2*sec(2*th)*cos(ph)*csc(ph)**2), 0); on(x**2 - y**2 - 2*z, (2, 0, 2), (t, t, 0), (t, -t, 0)); vec(r2s((2, 0, 2)), (2*sqrt(2), 0, pi/4)); eq(2*cos(pi/4)*csc(pi/4)**2, 2*sqrt(2))
# 考古題：極限、平滑、內積
Rq, Gq = V(t**2, exp(t), log(t + 1)), V(exp(-t), t, t**2); vec([limit(c, t, 0, '+') for c in Rq], (0, 1, 0)); vec(D(Rq), (2*t, exp(t), 1/(t + 1))); near(exp(.001), 1.0010, 1e-5); near(log(1.001), .0009995, 1e-7)
v = D(Rq.dot(Gq)).subs(t, 1); eq(v, exp(-1) + 2*E + 2*log(2) + R(1, 2)); near(v, 7.691, 5e-4); eq(D(Rq).dot(Gq).subs(t, 1), 2*exp(-1) + E + R(1, 2)); eq(Rq.dot(D(Gq)).subs(t, 1), -exp(-1) + E + 2*log(2)); eq(D(Rq.dot(Gq)), 2*t*exp(-t) - t**2*exp(-t) + exp(t) + t*exp(t) + 2*t*log(t + 1) + t**2/(t + 1))
Rf, Gf = V(exp(2*t), sin(2*t)/t, 3), V(exp(-t)*(t + 2)**2, 0, (t + 2)**3); vec([limit(c, t, 0) for c in Rf], (1, 2, 3)); near(exp(.02), 1.0202, 1e-4); near(sin(.02)/.01, 1.99987, 1e-5); vec(D(Gf), (-t*(t + 2)*exp(-t), 0, 3*(t + 2)**2)); vec(D(Gf).subs(t, -2), (0, 0, 0)); vec(D(Gf).subs(t, 0), (0, 0, 12)); v = D(Rf.dot(Gf)); eq(v, exp(t)*(t + 2)*(t + 4) + 9*(t + 2)**2); eq(v.subs(t, 1), 15*E + 81); near(15*E + 81, 121.774, 5e-4)
Rr, Gr = V(1/sqrt(t + 1), sin(2*t)/t, 1/t), V(sqrt(1 + t), t, t/(t - 2)); ok([limit(Rr[0], t, 0), limit(Rr[1], t, 0), limit(Rr[2], t, 0, '+'), limit(Rr[2], t, 0, '-')] == [1, 2, oo, -oo]); vec(D(Gr), (1/(2*sqrt(1 + t)), 1, -2/(t - 2)**2)); vec(D(Gr).subs(t, 1), (1/(2*sqrt(2)), 1, -2)); v = D(1 + sin(2*t) + 1/(t - 2)); near(max(abs(N_) for N_ in [float((Rr.dot(Gr) - 1 - sin(2*t) - 1/(t - 2)).subs(t, k)) for k in (-.5, .7, 3.1)]), 0, 1e-12); eq(v, 2*cos(2*t) - 1/(t - 2)**2); near(v.subs(t, 1), -1.8323, 5e-5)
g = lambda k: 1 + math.sin(2*k) + 1/(k - 2); near((g(1.001) - g(.999))/.002, -1.8323, 5e-5); g = lambda k: math.exp(k)*(k + 2)**2 + 3*(k + 2)**3; near((g(1.001) - g(.999))/.002, 121.774, 1e-3)
print(f'vectors_check: {N} 項全部通過')
