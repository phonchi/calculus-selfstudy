"""第 2 章：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/derivatives_check.py"""
import math
from sympy import *
x, t, h, k, a, b, m, n = symbols('x t h k a b m n', real=True); X = symbols('X', positive=True); y = Function('y')(x); Y = symbols('Y'); R = Rational
near = lambda u, v, e=5e-4: abs(float(u)-float(v)) < e
def same(p, q):
    d = simplify(p-q)
    if d == 0: return True
    fs = list(d.free_symbols); return all(abs(complex(d.subs({s: v+.071*i for i, s in enumerate(fs)}).evalf(25))) < 1e-15 for v in (R(31, 100), R(57, 100), R(83, 100)))
def D(e, want, v=x, k=1): assert same(diff(e, v, k), want), (e, simplify(diff(e, v, k)), want)
def quo(e, c, d, want, tol, v=x):  # 內文差商
    q = ((e.subs(v, c+d)-e.subs(v, c))/d).evalf(30); assert near(q, want, tol), (e, c, d, q, want)
def imp(F, want, F2=None):  # 隱微分；F2：二階（可用原方程式化簡，故比較差是否為 F 的倍數）
    G = lambda e: e.subs(y, Y); p = simplify(-diff(F, x)/diff(F, Y)); assert simplify(p-want) == 0, (F, p, want)
    if F2 is not None:
        s = together(diff(want, x)+diff(want, Y)*want-F2); assert simplify(s) == 0 or simplify(rem(expand(numer(s)), expand(F), Y)) == 0, (F, s)
L = limit
# 先備
assert expand((x+h)**3) == x**3+3*x**2*h+3*x*h**2+h**3 and L((sqrt(4+h)-2)/h, h, 0) == R(1, 4) and near(math.sin(4), -.757) and near(math.sin(2)**2, .827)
# 2.1
dq = lambda f, c=x: L((f.subs(x, c+h)-f.subs(x, c))/h, h, 0)
assert dq(2*x-3, 2) == 2 and expand(dq(x**2+1, a)) == 2*a; quo(x**2+1, -1, R(1, 100), -1.99, 1e-9)
assert expand(dq(x**3+2*x)) == 3*x**2+2; quo(x**3+2*x, 1, R(1, 100), 5.0301, 1e-9); assert same(expand(((x+h)**3+2*(x+h)-x**3-2*x)/h), 3*x**2+3*x*h+h**2+2)
assert L((sqrt(X+h)-sqrt(X))/h, h, 0) == 1/(2*sqrt(X)) and L(sqrt(h)/h, h, 0, '+') == oo; quo(sqrt(x), 1, R(1, 100), .49876, 1e-5); quo(sqrt(x), 4, R(1, 100), .24984, 1e-5)
assert simplify(dq(2/x)+2/x**2) == 0; quo(2/x, 2, R(1, 100), -.4975, 1e-4)
assert L(-1/x, x, 0, '-') == oo; f = Abs(x-2); assert L(f/(x-2), x, 2, '-') == -1 and L(f/(x-2), x, 2, '+') == 1
g = Abs(x**2-1); assert all(L(g/(x-c), x, c, '-') == -2 and L(g/(x-c), x, c, '+') == 2 for c in (1, -1))
assert L(X**R(-2, 3), X, 0, '+') == oo and near(.001**(1/3)/.001, 100, 1e-6) and near(1e-6**(1/3)/1e-6, 10000, 1e-3)
assert expand(((3+h)**2-9)/h) == h+6 and L(((2+h)**5-32)/h, h, 0) == 80 and L(Abs(x), x, 0) == 0
# 2.2
D(x**3, 3*x**2); D(X**R(1, 3), 1/(3*X**R(2, 3)), X); D(x**-2, -2/x**3); quo(cbrt(x), 8, R(1, 100), .0833, 1e-5); quo(x**-2, 1, R(1, 100), -1.970, 5e-4); D(k*pi**2, 0)
D(x**4, 4*x**3); quo(x**4, 1, R(1, 1000), 4.006, 1e-4); assert factor(x**2-(-4*x-4)) == (x+2)**2
D(5*x**3, 15*x**2); D(2/x, -2/x**2); D(4*t**2/5, 8*t/5, t); D(2*sqrt(X), 1/sqrt(X), X); D(X**R(-2, 3)/2, -1/(3*X**R(5, 3)), X); D(-3*x/2, -R(3, 2)); quo(x**R(-2, 3)/2, 1, R(1, 1000), -.3331, 1e-4)
for e, w in ((5/(2*x**3), -15/(2*x**4)), (5/(2*x)**3, -15/(8*x**4)), (7/(3*x**-2), 14*x/3), (7/(3*x)**-2, 126*x)): D(e, w)
quo(5/(2*x**3), 1, R(1, 1000), -7.485, 1e-3); quo(5/(2*x)**3, 1, R(1, 1000), -1.871, 1e-3); quo(63*x**2, 1, R(1, 1000), 126.063, 1e-9)
D(x**3-4*x+5, 3*x**2-4); D(-x**4/2+3*x**3-2*x, -2*x**3+9*x**2-2); D((3*x**2-x+1)/x, (3*x**2-1)/x**2); quo((3*x**2-x+1)/x, 1, R(1, 1000), 2.001, 1e-5)
D(sin(x), cos(x)); D(cos(x), -sin(x)); D(2*sin(x), 2*cos(x)); D(sin(x)/2, cos(x)/2); D(x+cos(x), 1-sin(x)); D(cos(x)-pi/3*sin(x), -sin(x)-pi/3*cos(x)); quo(cos(x)-pi/3*sin(x), 0, R(1, 1000), -1.0477, 1e-4)
assert L(sin(pi*h/180)/h, h, 0) == pi/180 and near(math.pi/180, .01745, 1e-5) and near(180/math.pi, 57.3, .01)
s = -R(49, 10)*t**2+R(147, 10)*t+R(98, 5); v = diff(s, t); assert solve(v, t) == [R(3, 2)] and s.subs(t, R(3, 2)) == R(30625, 1000) and set(solve(s, t)) == {4, -1} and v.subs(t, 4) == -R(49, 2) and expand(-R(49, 10)*(t-4)*(t+1)-s) == 0
D(3/sqrt(X), -R(3, 2)*X**R(-3, 2), X); assert solve(diff(x**3-3*x, x), x) == [-1, 1]; s = t**3-6*t**2+9*t; assert [s.subs(t, 2), diff(s, t).subs(t, 2), diff(s, t, 2).subs(t, 2), diff(s, t).subs(t, 0)] == [2, -3, 0, 9]
# 2.3
H = (3*x-2*x**2)*(5+4*x); D(H, -24*x**2+4*x+15); assert expand(H) == -8*x**3+2*x**2+15*x and diff(H, x).subs(x, 1) == -5 and same((3*x-2*x**2)*4+(5+4*x)*(3-4*x), diff(H, x))
D(3*x**2*sin(x), 3*x*(x*cos(x)+2*sin(x))); quo(3*x**2*sin(x), pi/2, R(1, 1000), 9.4241, 2e-4); assert near(3*math.pi, 9.4248, 1e-4)
D(2*x*cos(x)-2*sin(x), -2*x*sin(x)); quo(2*x*cos(x)-2*sin(x), pi/2, R(1, 1000), -3.1426, 1e-4)
e = (5*x-2)/(x**2+1); D(e, (-5*x**2+4*x+5)/(x**2+1)**2); quo(e, 0, R(1, 1000), 5.002, 1e-4)
e = (3-1/x)/(x+5); D(e, (-3*x**2+2*x+5)/(x**2+5*x)**2); assert e.subs(x, -1) == 1 and diff(e, x).subs(x, -1) == 0 and near(e.subs(x, -R(999, 1000)), 1.00000025, 1e-8) and same(diff(e, x), ((x+5)/x**2-(3-1/x))/(x+5)**2)
D((x**2+3*x)/6, (2*x+3)/6); D(5*x**4/8, R(5, 2)*x**3); D(-3*(3*X-2*sqrt(X))/(7*X), -3/(7*X**R(3, 2)), X); D(9/(5*x**2), -18/(5*x**3)); quo(-3*(3*x-2*sqrt(x))/(7*x), 1, R(1, 1000), -.42825, 1e-5)
D(-3*(3*x-2*x**2)/(7*x), R(6, 7)); assert expand(7*x*(-9+12*x)-(-9*x+6*x**2)*7) == 42*x**2
for j in range(1, 6): D(x**-j, -j*x**(-j-1))
D(tan(x), sec(x)**2); D(cot(x), -csc(x)**2); D(sec(x), sec(x)*tan(x)); D(csc(x), -csc(x)*cot(x)); D(x-tan(x), -tan(x)**2); D(x*sec(x), sec(x)*(1+x*tan(x)))
e = (1-cos(x))/sin(x); D(e, (1-cos(x))/sin(x)**2); D(e, csc(x)**2-csc(x)*cot(x)); assert simplify(diff(e, x).subs(x, pi/3)) == R(2, 3) and simplify(diff(e, x).subs(x, pi/2)) == 1
D(sin(x), sin(x), k=4); D(x*cos(x), -2*sin(x)-x*cos(x), k=2); assert 3*5+4*-1 == 11 and R(4*-1-3*5, 16) == -R(19, 16)
# 2.4
for e, w in ((1/(x+1), -1/(x+1)**2), (sin(2*x), 2*cos(2*x)), (sqrt(3*x**2-x+1), (6*x-1)/(2*sqrt(3*x**2-x+1))), (tan(x)**2, 2*tan(x)*sec(x)**2), ((x**2+1)**3, 6*x*(x**2+1)**2), ((3*x-2*x**2)**3, 3*(3*x-2*x**2)**2*(3-4*x)), (-7/(2*x-3)**2, 28/(2*x-3)**3),
    (x**2*sqrt(1-x**2), x*(2-3*x**2)/sqrt(1-x**2)), (x/(x**2+4)**R(1, 3), (x**2+12)/(3*(x**2+4)**R(4, 3))), (((3*x-1)/(x**2+3))**2, 2*(3*x-1)*(-3*x**2+2*x+9)/(x**2+3)**3), (cos(x-1), -sin(x-1)), (tan(3*x), 3*sec(3*x)**2),
    (cos(3*x**2), -6*x*sin(3*x**2)), (cos(3)*x**2, 2*x*cos(3)), (cos((3*x)**2), -18*x*sin(9*x**2)), (cos(x)**2, -2*cos(x)*sin(x)), (sqrt(cos(x)), -sin(x)/(2*sqrt(cos(x)))), (sin(4*x)**3, 12*sin(4*x)**2*cos(4*x))): D(e, w)
assert near(math.tan(1)**2, 2.4255, 1e-4) and near(math.tan(1), 1.5574, 1e-4) and near(math.cos(3), -.98999, 1e-5)
T = R(1, 1000); T4 = R(1, 10000); quo((x**2+1)**3, 1, T, 24.036, 1e-3); quo((3*x-2*x**2)**3, 1, T, -3.003, 1e-3); assert near(3*1.001-2*1.001**2, .998998, 1e-9)
e = (X**2-1)**R(2, 3); D(e, 4*X/(3*(X**2-1)**R(1, 3)), X); quo((x**2-1)**R(2, 3), 3, T, 2.0001, 1e-4); assert L((X+1)**R(2, 3)/(X-1)**R(1, 3), X, 1, '+') == oo; q = lambda u: (abs(u*u-1)**(2/3))/(u-1); assert q(1-1e-9) < -1e2 < 1e2 < q(1+1e-9)
quo(-7/(2*x-3)**2, 2, T4, 27.99, 5e-3); quo(x**2*sqrt(1-x**2), R(3, 5), T4, .6900, 1e-4); assert near(diff(x**2*sqrt(1-x**2), x).subs(x, R(3, 5)), .69, 1e-9)
quo(x/cbrt(x**2+4), 2, T, .3333, 1e-4); quo(((3*x-1)/(x**2+3))**2, 0, T, -.6657, 1e-4)
quo(cos(3*x**2), 1, T4, -.8450, 1e-4); assert near(-6*math.sin(3), -.8467, 1e-4) and near(-18*math.sin(9), -7.4181, 1e-4) and near(-math.sin(2), -.90930, 1e-5); quo(cos(9*x**2), 1, T4, -7.4037, 1e-4); quo(cos(x)**2, 1, T4, -.90926, 1e-5)
assert simplify(diff(sin(4*x)**3, x).subs(x, pi/16)-3*sqrt(2)) == 0 and near(3*math.sqrt(2), 4.2426, 1e-4); quo(sin(4*x)**3, pi/16, T4, 4.2435, 2e-4)
e = 2*sin(x)+cos(2*x); d = diff(e, x); assert e.subs(x, pi) == 1 and d.subs(x, pi) == -2 and [e.subs(x, c) for c in (pi/6, pi/2, 5*pi/6, 3*pi/2)] == [R(3, 2), 1, R(3, 2), -3] and all(simplify(d.subs(x, c)) == 0 for c in (pi/6, pi/2, 5*pi/6, 3*pi/2)); zs = [float(z) for z in [2*pi*j/4000 for j in range(1, 4000)] if abs(float(d.subs(x, z))) < 4e-3]; assert len({round(z, 1) for z in zs}) == 4
D(sqrt(5*x+1), 5/(2*sqrt(5*x+1))); assert near((math.sqrt(1.005)-1)/.001, 2.497, 1e-3) and 4*-5 == -20; D(cos(5*x)**2, -10*cos(5*x)*sin(5*x))
# 2.5
D(x*y**2, 2*x*y*diff(y, x)+y**2); D(y**3, 3*y**2*diff(y, x)); D(x+3*y, 1+3*diff(y, x)); D(x**2*y, x**2*diff(y, x)+2*x*y)
F = Y**3+Y**2-5*Y-x**2+4; w = 2*x/(3*Y**2+2*Y-5); imp(F, w); assert all(F.subs({x: p, Y: q}) == 0 for p, q in ((2, 0), (1, -3), (1, 1))) and w.subs({x: 2, Y: 0}) == -R(4, 5) and w.subs({x: 1, Y: -3}) == R(1, 8) and factor(3*Y**2+2*Y-5) == (Y-1)*(3*Y+5); z = nsolve(F.subs(x, R(201, 100)), Y, 0); assert near(z, -.00801, 1e-5)
F = x**2+4*Y**2-4; imp(F, -x/(4*Y)); P = {x: sqrt(2), Y: -1/sqrt(2)}; assert simplify(F.subs(P)) == 0 and simplify((-x/(4*Y)).subs(P)) == R(1, 2) and simplify(diff(-sqrt(4-x**2)/2, x).subs(x, sqrt(2))) == R(1, 2)
imp(x**2+Y**2-25, -x/Y, -25/Y**3); e = sqrt(25-x**2); assert diff(e, x, 2).subs(x, 3) == -R(25, 64) and near(diff(e, x).subs(x, 3.001), -.7503907, 1e-7)
F = x**2*(x**2+Y**2)-Y**2; w = x*(2*x**2+Y**2)/(Y*(1-x**2)); imp(F, w); P = {x: sqrt(2)/2, Y: sqrt(2)/2}; assert simplify(F.subs(P)) == 0 and simplify(w.subs(P)) == 3 and simplify(F.subs(Y, x**2/sqrt(1-x**2))) == 0; quo(x**2/sqrt(1-x**2), sqrt(2)/2, T4, 3.0007, 1e-4)
imp(x*Y-1, -Y/x); imp(x**2+x*Y-6, -(2*x+Y)/x); assert (-(2*x+Y)/x).subs({x: 2, Y: 1}) == -R(5, 2); imp(Y**2-x, 1/(2*Y), -1/(4*Y**3))
# 考古題
assert expand(dq(x**2+2*x-3)) == 2*x+2 and L((cos(pi+x)+1)/x, x, 0) == 0                     # 2024-mid-4, 2023-q1-4a
g = x/sqrt(x**2+1); D(g, (x**2+1)**R(-3, 2)); assert L((g-1/sqrt(2))/(x-1), x, 1) == sqrt(2)/4 and near(1/(2*math.sqrt(2)), .35355, 1e-5) and near((g.subs(x, 1.001)-g.subs(x, 1)), .00035329, 2e-8), g.subs(x, 1.001)-g.subs(x, 1).evalf()  # 2025-q1-4a
e = x*(x-1)*(x-2)*(x-3)/((x+1)*(x+2)*(x+3)); assert diff(e, x).subs(x, 1) == R(1, 12)          # 2025-mid-4b
assert solve([4-a-2*b-6, 4-b], [a, b]) == {a: -10, b: 4}                                       # 2025-q1-2
assert L(x*sin(1/x), x, 0) == 0 and L(sin(3*x)/x, x, 0) == 3 and near(math.sin(-.003)/-.001, 2.9999955, 1e-7) and L(a-1/X, X, 0, '+') == -oo  # 2024-q1-2, mid-3b, 2023-mid-4c
for j in range(5): assert sin(1/(2/((2*j+1)*pi))) == (-1)**j                                   # 2023-q1-2b
e = x**3-sqrt(x); assert e.subs(x, 1) == 0 and diff(e, x).subs(x, 1) == R(5, 2); quo(e, 1, T, 2.5031, 1e-4)      # 2025-q1-4d
e = (x**3+3*x-1)/(x+1); D(e, (2*x**3+3*x**2+4)/(x+1)**2); quo(e, 0, T, 3.996, 1e-5)               # 2023-q1-4b
e = cos(x)-3*tan(x); D(e, -sin(x)-3*sec(x)**2); D(e, -cos(x)-6*sec(x)**2*tan(x), k=2); assert near(diff(e, x, 2).subs(x, pi/4), -12.7071, 1e-4); quo(diff(e, x), pi/4, T4, -12.7095, 2e-4)  # 2025-mid-4a
e = 2*csc(pi*x)**2; D(e, -4*pi*csc(pi*x)**2*cot(pi*x)); assert near(-8*math.pi, -25.1327, 1e-4); quo(e, R(1, 4), T4/10, -25.1312, 6e-4)          # 2024-q1-4b
e = x**3*sec(x**-2); w = 3*x**2*sec(x**-2)-2*sec(x**-2)*tan(x**-2); D(e, w); assert near(3*sec(1).evalf(), 5.5524, 1e-4) and near((2*sec(1)*tan(1)).evalf(), 5.7649, 1e-4) and near(w.subs(x, 1).evalf(), -.2125, 2e-4); quo(e, 1, T4/10, -.212, 1e-3)  # 2025-q1-4b
e = sqrt(1+cot(x**2)); w = -x*csc(x**2)**2/e; D(e, w); assert near((csc(1)**2).evalf(), 1.41228, 1e-5) and near((1+cot(1)).evalf(), 1.64209, 1e-5) and near(math.sqrt(1.64209), 1.28144, 1e-5) and near(w.subs(x, 1).evalf(), -1.1021, 1e-4); quo(e, 1, T4/10, -1.1021, 1e-4)  # 2023-mid-4a
e = (x+8)/sqrt(3*x+1); assert e.subs(x, 0) == 8 and diff(e, x).subs(x, 0) == -11; quo(e, 0, T4, -10.9975, 1e-4)     # 2024-mid-6a
F = (x+Y)**3-x**3-Y**3; w = -Y*(2*x+Y)/(x*(x+2*Y)); imp(F, w); assert w.subs({x: -1, Y: 1}) == -1 and factor(F) == 3*x*Y*(x+Y)  # 2025-mid-4c
imp(x**3+Y**3-2, -x**2/Y**2, -4*x/Y**5); assert (-4*x/Y**5).subs({x: 1, Y: 1}) == -4                 # 2024-q1-4c
F = 3*x*Y+sin(x)-2; w2 = (x*sin(x)+6*Y+2*cos(x))/(3*x**2); w = -(3*Y+cos(x))/(3*x); assert simplify(diff(w, x)+diff(w, Y)*w-w2) == 0; imp(F, w); e = (2-sin(x))/(3*x)
assert near(e.subs(x, 1).evalf(), .386176, 1e-6) and near(diff(e, x, 2).subs(x, 1).evalf(), 1.41304, 1e-4) and near((.841471+2.317058+1.080605)/3, 1.41304, 1e-4)  # 2025-q1-4c
F = 2*x*Y-1-3*x-Y**2; w = (3-2*Y)/(2*(x-Y)); imp(F, w, 13/(4*(x-Y)**3)); assert simplify(diff(w, x)+diff(w, Y)*w-(9-12*x+8*x*Y-4*Y**2)/(4*(x-Y)**3)) == 0; e = x-sqrt(x**2-3*x-1); assert simplify(F.subs(Y, e)) == 0 and near(e.subs(x, 4), 2.26795, 1e-5) and near(diff(e, x, 2).subs(x, 4), .62546, 1e-5) and near(13/(12*math.sqrt(3)), .62546, 1e-5)  # 2024-mid-6c
F = x**2+Y**2/4-1; w = -4*x/Y; imp(F, w); P = {x: R(1, 3), Y: 4*sqrt(2)/3}; assert simplify(F.subs(P)) == 0 and simplify(w.subs(P)+1/sqrt(2)) == 0 and simplify(w.subs(P)-P[Y]/(R(1, 3)-3)) == 0 and expand(8*(x**2+(x-3)**2/8-1)) == expand((3*x-1)**2)  # 2023-q1-5
# 綜合 quiz
D(x**2*sin(3*x), 2*x*sin(3*x)+3*x**2*cos(3*x)); D((x**2+4)/x, 1-4/x**2); assert 2*3*-1 == -6 and L(Abs(x), x, 0) == 0
print('derivatives：全部通過')
