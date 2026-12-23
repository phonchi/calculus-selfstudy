"""第 3 章 3.1–3.5：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/extrema_check.py"""
import math
from sympy import *
x, y, t, a, h, s, n = symbols('x y t a h s n', real=True); R = Rational; L = limit; near = lambda u, v, e=5e-4: abs(float(u)-float(v)) < e
z = lambda e: simplify(e) == 0; D = lambda e, k=1: diff(e, x, k); at = lambda e, v: simplify(e.subs(x, v)); roots = lambda e, dom=S.Reals: solveset(e, x, dom)
def sg(e, *P): return ''.join('+' if e.subs(x, p) > 0 else '-' if e.subs(x, p) < 0 else '0' for p in P)
cb = lambda e: sign(e)*Abs(e)**R(1, 3)                         # 實數立方根
num = lambda f, v, k=1, d=1e-4: (f(v+d)-f(v-d))/(2*d) if k == 1 else (f(v+d)-2*f(v)+f(v-d))/d**2
# 先備
assert z(D(x**R(2, 3)).subs(x, 8)-R(2, 3)/2) and z(D(6/(x**2+3))+12*x/(x**2+3)**2) and roots(cos(x)-R(1, 2), Interval(0, 2*pi)) == {pi/3, 5*pi/3}
g = 3*x*(x-1); assert [at(g, v) for v in (-1, R(1, 2), 2)] == [6, -R(3, 4), 6]
# 3.1 內文與例 1
assert at(x**3-3*x**2, 2) == -4 and at(x**3-3*x**2, 4) == 16 and roots(D(x**3-3*x**2)) == {0, 2}
f = 9*(x**2-3)/x**3; assert z(D(f)-9*(9-x**2)/x**4) and at(f, 3) == 2 and at(D(f), 3) == 0 and near(f.subs(x, 2.9), 1.9964, 6e-5) and near(f.subs(x, 3.1), 1.9969, 6e-5)
assert L(Abs(x)/x, x, 0, '-') == -1 and L(Abs(x)/x, x, 0, '+') == 1 and cos(pi/2) == 0 == cos(3*pi/2)
def closed(fn, a, b, mx, mn, N=200000):                          # 掃描確認最大最小值
    V = [fn(a+(b-a)*i/N) for i in range(N+1)]; assert near(max(V), mx, 2e-3) and near(min(V), mn, 2e-3), (max(V), min(V))
f = 3*x**4-4*x**3; assert roots(D(f)) == {0, 1} and [at(f, v) for v in (-1, 0, 1, 2)] == [7, 0, -1, 16]; closed(lambda v: 3*v**4-4*v**3, -1, 2, 16, -1)     # ee3 3.1/2
assert near(f.subs(x, .9), -.9477, 6e-5) and near(f.subs(x, 1.1), -.9317, 6e-5)
c23 = lambda v: math.cbrt(v*v); F = lambda v: 2*v-3*c23(v); closed(F, -1, 3, 0, -5)                          # ch3 3.1/3
assert F(1) == -1 and near(F(3), -.24) is True and near(math.cbrt(9), 2.0801, 1e-4) and near(num(F, 1), 0) and near(num(F, -.5), 2-2/math.cbrt(-.5), 1e-4) and near(F(.001), -.028, 1e-9) and near(F(-.001), -.032, 1e-9)
f = 2*sin(x)-cos(2*x); assert z(D(f)-2*cos(x)*(1+2*sin(x))) and [at(f, v) for v in (0, pi/2, 7*pi/6, 3*pi/2, 11*pi/6, 2*pi)] == [-1, 3, -R(3, 2), -1, -R(3, 2), -1]        # 3.1/4
closed(lambda v: 2*math.sin(v)-math.cos(2*v), 0, 2*math.pi, 3, -1.5); assert z(expand(2*(s+R(1, 2))**2-R(3, 2))-(2*s-1+2*s**2)); assert all(abs(D(f).subs(x, v)) < 1e-12 for v in (pi/2, 7*pi/6, 3*pi/2, 11*pi/6))
assert z(D(x**2/(x-1))-x*(x-2)/(x-1)**2); f = x**3-12*x; assert [at(f, v) for v in (0, 2, 3, -2)] == [0, -16, -9, 16]
# 3.2
f = x**2-3*x+2; assert roots(f) == {1, 2} and roots(D(f)) == {R(3, 2)} and at(f, R(3, 2)) == -R(1, 4)      # ee3 3.2/1
f = x**4-2*x**2; assert at(f, 2) == at(f, -2) == 8 and roots(D(f)) == {-1, 0, 1} and at(f, 1) == at(f, -1) == -1     # ch3 3.2/2
def mvt(e, a, b): return solveset(D(e)-(e.subs(x, b)-e.subs(x, a))/(b-a), x, Interval.open(a, b))
f = 5-4/x; assert mvt(f, 1, 4) == {2} and at(f, 2) == 3 and at(D(f), 2) == 1 and at(f, 4) == 4 and at(f, 1) == 1      # ch3 3.2/3
assert mvt(x**2, 1, 5) == {3} and R(3600, 1)/120*R(36, 10) == 108
# 3.3
f = x**3-R(3, 2)*x**2; assert roots(D(f)) == {0, 1} and sg(D(f), -1, R(1, 2), 2) == '+-+' and at(D(f), R(1, 2)) == -R(3, 4) and [at(f, v) for v in (-1, 0, 1, 2)] == [-R(5, 2), 0, -R(1, 2), 2] and near(f.subs(x, 1.1), -.484, 1e-9)
f = x/2-sin(x); assert roots(D(f), Interval.open(0, 2*pi)) == {pi/3, 5*pi/3} and sg(D(f), pi/4, pi, 7*pi/4) == '-+-' and near(at(f, pi/3), -.3424, 6e-5) and near(at(f, 5*pi/3), 3.484) and near(f.subs(x, 1), -.3415, 6e-5) and near(f.subs(x, 1.1), -.3412, 6e-5)
G = lambda v: math.cbrt((v*v-4)**2); g = lambda v: 4*v/(3*math.cbrt(v*v-4))                                    # 3.3/3
assert all(near(num(G, v), g(v), 1e-4) for v in (-3, -1, 1, 3)) and [g(v) > 0 for v in (-3, -1, 1, 3)] == [False, True, False, True] and near(G(0), math.cbrt(16), 1e-12) and near(G(0), 2.52, 1e-3) and G(2) == 0 == G(-2) and near(math.cbrt(-3), -1.442)
f = (x**4+1)/x**2; assert z(D(f)-2*(x**2+1)*(x-1)*(x+1)/x**3) and sg(D(f), -2, -R(1, 2), R(1, 2), 2) == '-+-+' and at(D(f), -R(1, 2)) == 15 and at(D(f), 2) == 4-R(1, 4) and at(f, 1) == at(f, -1) == 2 and z(f-(x-1/x)**2-2)
assert roots(D(x**3-3*x+1)) == {-1, 1} and at(D(x**3-3*x+1), 0) == -3 and at(D(x**3-3*x+1), 2) == 9 and at((x-1)/(x**2*(x-3)), 2) == -R(1, 4)
a_ = symbols('a_', positive=True); assert solve(diff(x*(1-x/a_), x), x) == [a_/2]                                 # 直流馬達：功率先增後減
# 3.4
f = 6/(x**2+3); assert z(D(f, 2)-36*(x**2-1)/(x**2+3)**3) and sg(D(f, 2), -2, 0, 2) == '+-+' and at(D(f, 2), 0) == -R(4, 3) and at(D(f, 2), 2) == R(108, 343) and at(f, 1) == R(3, 2) and near(f.subs(x, .5), 1.846)
f = (x**2+1)/(x**2-4); assert z(D(f)+10*x/(x**2-4)**2) and z(D(f, 2)-10*(3*x**2+4)/(x**2-4)**3) and sg(D(f, 2), -3, 0, 3) == '+-+' and at(D(f, 2), 0) == -R(5, 8) and at(D(f, 2), 3) == R(310, 125) and z(f-1-5/(x**2-4)) and at(f, 0) == -R(1, 4)
f = x**4-4*x**3; assert z(D(f, 2)-12*x*(x-2)) and [at(D(f, 2), v) for v in (-1, 1, 3)] == [36, -12, 36] and at(f, 2) == -16 and at(f, 3) == -27 and at(D(f), 2) == -16 and z(D(f)-4*x**2*(x-3))
T = -16-16*(x-2); assert near((f-T).subs(x, 2.1), .0041, 1e-6) and near((f-T).subs(x, 1.9), -.0039, 1e-6) and near(f.subs(x, 2.1), -17.5959, 1e-6) and near(f.subs(x, 1.9), -14.4039, 1e-6)
f = -3*x**5+5*x**3; assert z(D(f)-15*x**2*(1-x**2)) and z(D(f, 2)-30*x*(1-2*x**2)) and [at(D(f, 2), v) for v in (-1, 0, 1)] == [30, 0, -30] and at(f, 1) == 2 and at(f, -1) == -2 and at(D(f), R(1, 2)) == at(D(f), -R(1, 2)) == R(45, 16)
for e, w in ((x**4, '-+'), (-x**4, '+-'), (x**3, '++')): assert sg(D(e), -1, 1) == w and at(D(e, 2), 0) == 0
assert sg(x*(x-1)**2, -1, R(1, 2), 2) == '-++' and D(2*x-x**2/2) == 2-x
# 3.5
f = 3*x**2/(x**2+1); assert L(f, x, oo) == L(f, x, -oo) == 3 and near(f.subs(x, 10), 2.970) and near(f.subs(x, 100), 2.9997, 5e-5) and at(f, 1) == R(3, 2)
f = 5-2/x**2; assert L(f, x, oo) == 5 and near(f.subs(x, 10), 4.98, 1e-9) and near(f.subs(x, 100), 4.9998, 1e-9) and math.isclose(math.sqrt(2/.02), 10)
f = (2*x-1)/(x+1); assert L(f, x, oo) == 2 and z(f-2+3/(x+1)) and near(f.subs(x, 100), 1.9703, 6e-5) and near(f.subs(x, 10000), 1.9997, 6e-5)
for p, l, v, e in ((1, 0, .00067, 5e-6), (2, R(2, 3), .66667, 5e-6), (3, oo, 666.67, 5e-3)): f = (2*x**p+5)/(3*x**2+1); assert L(f, x, oo) == l and near(f.subs(x, 1000), v, e)
f = (3*x-2)/sqrt(2*x**2+1); assert L(f, x, oo) == 3/sqrt(2) and L(f, x, -oo) == -3/sqrt(2) and near(f.subs(x, 1000).evalf(), 2.1199, 6e-5) and near(f.subs(x, -1000).evalf(), -2.1227, 6e-5) and near(3/math.sqrt(2), 2.1213, 6e-5)
assert L(sin(x)/x, x, oo) == 0 and near(math.sin(100)/100, -.0051, 6e-5) and near(math.sin(1000)/1000, .0008, 6e-5)
f = (x**2-x+1)/(x**2+1); assert [at(f, v) for v in (1, 2, 10)] == [R(1, 2), R(3, 5), R(91, 101)] and L(f, x, oo) == 1 and z(D(f)-(x**2-1)/(x**2+1)**2) and near(f.subs(x, 10), .901, 6e-4) and near(f.subs(x, 100), .990) and near(f.subs(x, 1000), .999)
assert L(x**3, x, oo) == oo and L(x**3, x, -oo) == -oo; f = (2*x**2-4*x)/(x+1); assert L(f, x, oo) == oo and L(f, x, -oo) == -oo and z(f-(2*x-6)-6/(x+1)) and near(f.subs(x, 100), 194.06, 6e-3) and near(f.subs(x, -100), -206.06, 6e-3)
assert L((5-4*x**3)/(2*x**3+x), x, -oo) == -2 and L(sqrt(9*x**2+1)/x, x, -oo) == -3 and L(1+sin(x)/x, x, oo) == 1
# 考古題
C = x**2+x*y+y**2-12; yp = (-2*x-y)/(x+2*y); assert z(idiff(C, y, x)-yp)                                  # c1-2023-mid-5
assert set(solve([C, y+2*x], [x, y])) == {(2, -4), (-2, 4)} and set(solve([C, x+2*y], [x, y])) == {(-4, 2), (4, -2)} and solveset(y**2-4*(y**2-12) >= 0, y, S.Reals) == Interval(-4, 4)
assert mvt(x-cos(x), -pi/2, pi/2) == {0}; assert mvt(x**3+2*x+4, -1, 1) == {sqrt(3)/3, -sqrt(3)/3} and at(x**3+2*x+4, 1) == 7 and at(x**3+2*x+4, -1) == 1      # 2025-mid-3b、2024-mid-5
assert Abs(4-5) == Abs(4-3) == 1 and at(2*x+6, 1) == 8 and at(2*x+6, 4) == 14                              # 2025-mid-3a、2024-q1-3
f = x**5+x+R(3, 2); assert at(f, -1) == -R(1, 2) and at(f, 0) == R(3, 2) and near(nsolve(f, -.9), -.902) and near(f.subs(x, -.91), -.034) and near(f.subs(x, -.9), .0095, 1e-4) and Poly(f, x).count_roots() == 1
f = 2*x-2-cos(x); assert at(f, 0) == -3 and z(at(f, pi)-2*pi+1) and D(f) == sin(x)+2 and near(nsolve(f, 1.2), 1.187) and near(math.cos(1.17), .390) and near(math.cos(1.2), .362)
f = 3*x**3+2*x-sin(x); assert f.subs(x, -1) < 0 < f.subs(x, 1) and at(f, 0) == 0 and z(D(f)-9*x**2-2+cos(x))
f = 4*x**2/(2*x**2+x+cos(x)); assert near(f.subs(x, -100), 2.0100, 6e-5) and near(f.subs(x, -1e7), 2, 1e-6)                       # 2025-mid-1d
f = sqrt(4*x**2-2*x)+2*x; assert L(f, x, -oo) == R(1, 2) and near(f.subs(x, -1000).evalf(30), .49994, 1e-5); f = x*(sqrt(x**2+1)-x); assert L(f, x, oo) == R(1, 2) and near(f.subs(x, 100).evalf(30), .49999, 1e-5)
assert L(sqrt(3*x**2+1)*tan(1/x), x, oo) == sqrt(3) and near(math.sqrt(301)*math.tan(.1), 1.7407, 6e-5) and near(math.sqrt(301), 17.3494, 6e-5)
assert L(cos(pi*x)/(x+1), x, oo) == 0 and cos(99*pi) == -1 and near((math.sin(100)+math.sin(.02))/100, -.0049, 5e-5) and near(math.sin(100), -.5064, 6e-5)
f = (x+1)**2/(x**2+1); r = sqrt(3); assert z(D(f)-2*(1-x**2)/(x**2+1)**2) and z(D(f, 2)-4*x*(x**2-3)/(x**2+1)**3) and sg(D(f), -2, 0, 2) == '-+-' and [at(D(f, 2), v) for v in (-2, -1, 1, 2)] == [-R(8, 125), 1, -1, R(8, 125)] and L(f, x, oo) == 1 == L(f, x, -oo)      # 2025-q1-5
assert at(f, -1) == 0 and at(f, 1) == 2 and z(at(f, r)-1-r/2) and z(at(f, -r)-1+r/2) and at(D(f), -2) == -R(6, 25) and z(f-1-2*x/(x**2+1))
f = x**2+1/x; c = 2**R(-1, 3); assert z(D(f)-(2*x**3-1)/x**2) and z(D(f, 2)-2*(x**3+1)/x**3) and near(c, .794) and near(f.subs(x, c), 3/4**(1/3), 1e-9) and near(3/4**(1/3), 1.890) and [at(D(f), v) for v in (-1, R(1, 2), 1)] == [-3, -3, 1] and [at(D(f, 2), v) for v in (-2, -R(1, 2), 1)] == [R(7, 4), -14, 4]      # 2024-q1-5
assert L(f, x, 0, '+') == oo and L(f, x, 0, '-') == -oo and L(f, x, oo) == oo == L(f, x, -oo) and at(f, -1) == 0 and near(f.subs(x, .7), 1.919) and near(f.subs(x, .9), 1.921)
f = x**3+x+4; assert z((x**4+x**2+4*x)/x-f) and near(nsolve(f, -1.4), -1.38, 2e-3) and near(f.subs(x, -1.4), -.144, 1e-9) and near(f.subs(x, -1.3), .503, 1e-9) and near(f.subs(x, -1.38), -.008) and near(f.subs(x, -1.37), .059) and at(f, 1) == 6      # 2024-mid-7
f = (x-1)**2*(x-4); assert sg(f, 0, 2, 5) == '--+' and at(f, 0) == -4 and at(f, 5) == 16
print('extrema: 全部通過')
