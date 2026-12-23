"""第 3 章 3.6–3.9：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/optimization_check.py"""
import math
from sympy import *
x, y, t, a, h, r, n = symbols('x y t a h r n', real=True); R = Rational; L = limit; near = lambda u, v, e=5e-4: abs(float(u)-float(v)) < e
z = lambda e: simplify(e) == 0; D = lambda e, k=1: diff(e, x, k); at = lambda e, v: simplify(e.subs(x, v)); roots = lambda e, dom=S.Reals: solveset(e, x, dom)
def sg(e, *P): return ''.join('+' if e.subs(x, p) > 0 else '-' if e.subs(x, p) < 0 else '0' for p in P)
num = lambda f, v, k=1, d=1e-4: (f(v+d)-f(v-d))/(2*d) if k == 1 else (f(v+d)-2*f(v)+f(v-d))/d**2
def slant(f, m, b): return all(L(f-(m*x+b), x, s) == 0 for s in (oo, -oo))
def rng(f, S_): return calculus.util.function_range(f, x, S_)
# 先備
assert z(D(x+4/(x-2), 2)-8/(x-2)**3) and L(4/(x-2), x, oo) == 0 and L(4/(x-2), x, 2, '-') == -oo and at(D(x**3), 1) == 3
# 3.6 視窗（講義 p.72）
f = x**3-25*x**2+74*x-20; c = sorted(roots(D(f))); assert z(c[1]-(25+sqrt(403))/3) and near(c[0], 1.64, 5e-3) and near(c[1], 15.02, 6e-3) and roots(D(f, 2)) == {R(25, 3)} and len(real_roots(f)) == 3
# ee3 3.6/1
f = 2*(x**2-9)/(x**2-4); assert z(D(f)-20*x/(x**2-4)**2) and z(D(f, 2)+20*(3*x**2+4)/(x**2-4)**3) and roots(f) == {-3, 3} and at(f, 0) == R(9, 2) and L(f, x, oo) == L(f, x, -oo) == 2 and L(f, x, 2, '+') == -oo and L(f, x, 2, '-') == oo
assert [at(D(f), v) for v in (-3, -1, 1, 3)] == [-R(12, 5), -R(20, 9), R(20, 9), R(12, 5)] and at(D(f, 2), 3) == at(D(f, 2), -3) == -R(620, 125) and at(D(f, 2), 0) == R(80, 64) and z(f-2+10/(x**2-4)) and at(f, -1) == R(16, 3) and at(f, -3) == 0
assert rng(f, Interval.open(-2, 2)) == Interval(R(9, 2), oo) and rng(f, Interval.open(2, oo)) == Interval.open(-oo, 2)
# ch3 3.6/2
f = (x**2-2*x+4)/(x-2); assert z(f-x-4/(x-2)) and slant(f, 1, 0) and z(D(f)-x*(x-4)/(x-2)**2) and z(D(f, 2)-8/(x-2)**3) and [at(D(f), v) for v in (-1, 1, 3, 5)] == [R(5, 9), -3, -3, R(5, 9)] and at(f, 0) == -2 and at(f, 4) == 6 and at(f, 1) == -3 and at(f, 3) == 7 and at(f, 5) == R(19, 3)
assert rng(f, Interval.open(-oo, 2)) == Interval(-oo, -2) and rng(f, Interval.open(2, oo)) == Interval(6, oo) and z(f.subs(x, 2+t)+f.subs(x, 2-t)-4) and L(f, x, 2, '+') == oo and L(f, x, 2, '-') == -oo
# ch3 3.6/3
f = x/sqrt(x**2+2); assert z(D(f)-2/(x**2+2)**R(3, 2)) and z(D(f, 2)+6*x/(x**2+2)**R(5, 2)) and L(f, x, oo) == 1 and L(f, x, -oo) == -1 and near(at(f, 2), .816) and near(at(f, 10), .990) and z(f+f.subs(x, -x))
# ee3 3.6/4（實數立方根）
q = math.cbrt; F = lambda v: 2*q(v)**5-5*q(v)**4; g = lambda v: 10/3*q(v)*(q(v)-2); k = lambda v: 20*(q(v)-1)/(9*q(v)**2)
assert all(near(num(F, v), g(v), 1e-4) and near(num(F, v, 2), k(v), 1e-4) for v in (-5, -1, .5, 2, 8, 20)) and [round(F(v), 9) for v in (-1, 0, 1, 8, 27, 125/8)] == [-7, 0, -3, -16, 81, 0] and near(g(-1), 10) and near(g(1), -10/3) and near(g(27), 10) and near(k(-1), -40/9) and near(k(1/8), -40/9) and near(k(8), 5/9)
# ee3 3.6/5
f = x**4-12*x**3+48*x**2-64*x; assert z(f-x*(x-4)**3) and z(D(f)-4*(x-1)*(x-4)**2) and z(D(f, 2)-12*(x-4)*(x-2)) and [at(D(f), v) for v in (0, 3, 5)] == [-64, 8, 16] and [at(D(f, 2), v) for v in (0, 3, 5)] == [96, -12, 36] and [at(f, v) for v in (1, 2, 4)] == [-27, -16, 0] and z(D(f)-(4*x**3-36*x**2+96*x-64)) and rng(f, S.Reals) == Interval(-27, oo)
# ch3 3.6/6
f = cos(x)/(1+sin(x)); assert z(D(f)+1/(1+sin(x))) and z(D(f, 2)-cos(x)/(1+sin(x))**2) and at(f, 0) == 1 and at(f, pi/2) == 0 and L(f, x, -pi/2, '+') == oo and L(f, x, 3*pi/2, '-') == -oo
assert all(near(f.subs(x, math.pi/2+v), -math.tan(v/2), 1e-9) and near(f.subs(x, math.pi/2+v), (1-math.cos(v))/-math.sin(v), 1e-9) for v in (-2.5, -1, .7, 2))
# 3.6 測驗
assert slant((2*x**3-x)/(x**2+1), 2, 0) and slant((x**2+3*x)/(x-1), 1, 4) and L((x**2-4)/(x-2), x, 2) == 4 and z((x**4+1)/(x**2+1)-(x**2-1)-2/(x**2+1)) and sg(x*(x-6), -1, 1, 4, 7) == '+--+'
# 3.7 盒子
V = 27*x-x**3/4; assert z(x**2*(108-x**2)/(4*x)-V) and roots(D(V)) == {-6, 6} and at(V, 6) == 108 and at(V, 6*sqrt(3)) == 0 and at(V, 5) == R(41500, 400) and at(V, 7) == R(10325, 100) and at((108-x**2)/(4*x), 6) == 3 and z(D(V, 2)+R(3, 2)*x) and near(at(V, 3), 74.25)
V = x*(12-2*x)**2; assert z(D(V)-(12-2*x)*(12-6*x)) and at(V, 2) == 128
# 3.7/2
g = x**2+(2-x**2)**2; s = sqrt(6)/2; assert z(g-(x**4-3*x**2+4)) and roots(D(g)) == {0, s, -s} and [at(D(g), v) for v in (-2, -1, 1, 2)] == [-20, 2, -2, 20] and at(g, s) == R(7, 4) and at(4-x**2, s) == R(5, 2) and rng(g, S.Reals) == Interval(R(7, 4), oo) and z(g-(x**2-R(3, 2))**2-R(7, 4)) and z(-2*s*(R(1, 2)/s)+1)
# 3.7/5
A = x**2+pi*(2*(1-x)/pi)**2; c = 4/(pi+4); assert z(D(A)-(2*(pi+4)*x-8)/pi) and z(at(D(A), c)) and z(at(A, c)-c) and at(A, 0) == 4/pi and at(A, 1) == 1 and near(c, .560) and near(4/pi, 1.273) and near(at(A, R(1, 2)), .568) and z(D(A, 2)-2*(pi+4)/pi)
A = 200*x-2*x**2; assert roots(D(A)) == {50}
# 3.8
def newton(f, x0, k):
    v = [x0]
    for _ in range(k): v.append(v[-1]-f.subs(x, v[-1])/diff(f, x).subs(x, v[-1]))
    return v
assert newton(x**2-2, Integer(1), 3) == [1, R(3, 2), R(17, 12), R(577, 408)] and near(R(577, 408), 1.414216, 6e-7) and [round(abs(float(v)-math.sqrt(2)), k_) for v, k_ in zip(newton(x**2-2, 1., 3), (2, 3, 4, 6))] == [.41, .086, .0025, .000002] and z(x-(x**2-2)/(2*x)-(x+2/x)/2)
f = 2*x**3+x**2-x+1; v = -1.2; T = []                              # 3.8/2：每列用五位小數的 x
for _ in range(3): p, q_ = float(f.subs(x, v)), float(D(f).subs(x, v)); w = round(v-p/q_, 5); T.append((round(v, 5), round(p, 5), round(q_, 5), abs(round(p/q_, 5)), w)); v = w
assert T == [(-1.2, .184, 5.24, .03511, -1.23511), (-1.23511, -.00771, 5.68276, .00136, -1.23375), (-1.23375, .00001, 5.66533, 0, -1.23375)], T
e = newton(f, -1.2, 3); assert near(f.subs(x, e[1]), -.00773, 6e-6) and near(e[3], -1.23375, 5e-6) and at(f, -2) == -9 and at(f, -1) == 1 and len(real_roots(f)) == 1 and near(f.subs(x, .274), .842) and near((-1-math.sqrt(7))/6, -.608) and near((-1+math.sqrt(7))/6, .274) and near(f.subs(x, -1.2338), -.00027, 6e-6) and near(f.subs(x, -1.2337), .00029, 6e-6)
f = x**3-2*x+2; assert newton(f, Integer(0), 4) == [0, 1, 0, 1, 0]
f = x**3-3*x**2+3; e = newton(f, 2.1, 20); assert near(D(f).subs(x, 2.1), .63, 1e-9) and near(e[1], 3.64, 5e-3) and near(e[-1], 2.532) and near(newton(f, 1., 9)[-1], 1.347)
v = .1; rows = []
for _ in range(4): p, d = math.cbrt(v), 1/(3*math.cbrt(v*v)); rows += [(p, d, p/d)]; assert near(v-p/d, -2*v, 1e-12); v = -2*v
assert all(near(a_, b_, 6e-6) for u, w in zip(rows, ((.46416, 1.5472, .3), (-.5848, .97467, -.6), (.73681, .61401, 1.2), (-.92832, .3868, -2.4))) for a_, b_ in zip(u, w)) and near(v, 1.6, 1e-9)
f = Function('f')(x); assert z(D(x-f/D(f))-f*D(f, 2)/D(f)**2) and z((x**2-2)*2/(4*x**2)-(R(1, 2)-1/x**2)); X = symbols('X', positive=True); u = X**R(1, 3); assert simplify(u*diff(u, X, 2)/diff(u, X)**2) == -2
assert z((x-1)*(x+1)*(x-2)-(x**3-2*x**2-x+2)); w = -math.cbrt((3-math.sqrt(23/3))/6)-math.cbrt((3+math.sqrt(23/3))/6); assert abs(w**3-w+1) < 1e-12 and near(w, -1.32472, 6e-6) and all(near(p, q_, 6e-6) for p, q_ in zip(newton(x**3-x+1, -1.5, 3)[1:], (-1.34783, -1.32520, -1.32472)))
assert newton(x**2-5, Integer(2), 1)[1] == R(9, 4); f = x**3-12*x+3; assert at(D(f), 2) == 0 and at(D(f), 3) == 15 and at(D(f), 1) == -9 and newton(f, Integer(0), 1)[1] == R(1, 4)
# 3.9
assert near(4+R(9, 8), 5.125) and near(5.125-5, .125) and [round(1+math.sin(v), k_) for v, k_ in ((-.5, 3), (-.1, 4), (-.01, 7), (.01, 7), (.1, 4), (.5, 3))] == [.521, .9002, .9900002, 1.0099998, 1.0998, 1.479]
assert z((x+h)**2-x**2-2*x*h-h**2) and near(1.01**2-1, .0201, 1e-12) and all(near(v*v-(2*v-1), (v-1)**2, 1e-12) for v in (.5, .9, .99, 1.01, 1.1, 1.5))      # 3.9/2
for f, d in ((x**2, 2*x), (sqrt(x), 1/(2*sqrt(x))), (2*sin(x), 2*cos(x)), (x*cos(x), cos(x)-x*sin(x)), (1/x, -1/x**2), (sin(3*x), 3*cos(3*x)), (sqrt(x**2+1), x/sqrt(x**2+1)), (x*sin(x), sin(x)+x*cos(x))): assert z(D(f)-d)     # 3.9/4–6
assert near(math.sqrt(4.01)-2, .002498, 6e-7) and near(1/2.01-.5, -.002488, 6e-7) and near(.01*math.cos(.01), .0099995, 1e-8) and near(math.sin(.03), .0299955, 6e-8) and near(math.sqrt(1.01**2+1)-math.sqrt(2), .007089, 6e-7) and near(.01/math.sqrt(2), .007071, 6e-7)
assert 4+R(1, 8)*R(1, 2) == R(65, 16) == R(33, 2)/8+2 and near(4.0625**2, 16.50390625, 1e-12) and near(math.sqrt(16.5), 4.06202, 6e-6) and near(15.8/8+2, 3.975, 1e-9)      # 3.9/7
V = R(4, 3)*pi*r**3; dV = diff(V, r)*R(2, 100); assert z(dV.subs(r, 5)-2*pi) and near(2*pi, 6.28, 5e-3) and near(V.subs(r, 5), 523.6, .05) and z((dV/V).subs(r, 5)-R(12, 1000)) and near(.05/3, .017)
assert near(2.1**3-8, 1.261, 1e-9) and near(3-.3/27, 2.989) and near(math.cbrt(26.7), 2.989)
# 考古題
f = x**3/(x**2-1); assert z(D(f)-x**2*(x**2-3)/(x**2-1)**2) and z(D(f, 2)-2*x*(x**2+3)/(x**2-1)**3) and [at(D(f), v) for v in (R(1, 2), R(3, 2), 2)] == [-R(11, 9), -R(27, 25), R(4, 9)] and at(D(f, 2), 2) == R(28, 27) and at(D(f, 2), R(1, 2)) == -R(208, 27) and slant(f, 1, 0) and at(f, sqrt(3)) == 3*sqrt(3)/2 and L(f, x, 1, '+') == oo and L(f, x, 1, '-') == -oo and L(f, x, -1, '+') == oo and near(f.subs(x, 1.6), 2.626)     # c1-2025-mid-5
f = x**3/(x+2)**2; assert z(D(f)-x**2*(x+6)/(x+2)**3) and z(D(f, 2)-24*x/(x+2)**4) and [at(D(f), v) for v in (-7, -3, -1, 1)] == [R(49, 125), -27, 5, R(7, 27)] and slant(f, 1, -4) and at(f, -6) == -R(27, 2) and z(f-(x-4)-(12*x+16)/(x+2)**2) and L(f, x, -2, '+') == L(f, x, -2, '-') == -oo and near(at(f, 100), 96.117)     # c1-2023-q1-6
f = (-x**2-4*x-7)/(x+3); assert z(f+x+1+4/(x+3)) and z(D(f)+(x+1)*(x+5)/(x+3)**2) and z(D(f, 2)+8/(x+3)**3) and [at(D(f), v) for v in (-6, -4, -2, 0)] == [-R(5, 9), 3, 3, -R(5, 9)] and at(f, -5) == 6 and at(f, -1) == -2 and [at(D(f, 2), v) for v in (-5, -1, -4, -2)] == [1, -1, 8, -8] and slant(f, -1, -1) and at(f, 0) == -R(7, 3) and at(f, -4) == 7 and at(f, -2) == -3 and near(at(f, -6), 6.33, 5e-3)    # c1-2023-mid-6：(-5,6) 極小、(-1,-2) 極大
assert rng(f, Interval.open(-oo, -3)) == Interval(6, oo) and rng(f, Interval.open(-3, oo)) == Interval(-oo, -2)
A = R(4, 3)*x*sqrt(144-x**2); assert z(at(D(A), 6*sqrt(2))) and at(A, 6*sqrt(2)) == 96 and z(sqrt(144-72)/3-2*sqrt(2)) and max(float(A.subs(x, .05*i)) for i in range(240)) <= 96 and z(D(A)-R(4, 3)*(144-2*x**2)/sqrt(144-x**2)) and near(4*14.4, 57.6)     # c1-2025-q1-6
l = (3-2*a)*(x-a)+3*a-a**2; assert z(l-(3-2*a)*x-a**2); B = a**4/(2*(2*a-3)); assert z(diff(B, a)-3*a**3*(a-2)/(2*a-3)**2) and B.subs(a, 2) == 8 and near(B.subs(a, 1.9), 8.145) and near(B.subs(a, 2.1), 8.103)     # c1-2025-mid-6
assert z(10*y+(y-4)**2-(y+1)**2-15); g = (x-12)**2+x-8; assert z(g-(x**2-23*x+136)) and roots(D(g)) == {R(23, 2)} and at(g, R(23, 2)) == R(15, 4) and at(g, 8) == 16 and at(g, 12) == 4      # c1-2024-q1-6、mid-8a
v = newton(-x**5-x-1, -1., 3); assert all(near(p, q_, 6e-5) for p, q_ in zip(v, (-1, -.8333, -.7644, -.7550))) and abs(v[3]-v[2]) < .01 < abs(v[2]-v[1]) and near((-.755)**5, -.2453, 6e-5)      # c1-2025-q1-7
assert newton(x**3-3*x**2+3, Integer(1), 2) == [1, R(4, 3), R(97, 72)] and near((x**3-3*x**2+3).subs(x, 1.3472), .00025, 1e-5) and near(newton(x**3-3*x**2+3, 1., 3)[3], 1.34730, 6e-6)     # c1-2025-mid-7
f = 2*x**3-3*x**2+2; assert newton(f, Integer(-1), 2) == [-1, -R(3, 4), -R(43, 63)] and near(f.subs(x, -.68254), -.0335, 6e-5) and near(f.subs(x, -.67), .05, 5e-3)      # c1-2024-mid-8b
assert near(8-.1/16, 7.99375, 1e-12) and near(7.99375**2, 63.9000390625, 1e-10) and near(243+405*.02, 251.1, 1e-9) and near(3.02**5, 251.209)    # c1-2025-q1-8、mid-8
assert at(D(tan(x)), pi/4) == 2 and near(1+pi/90, 1.0349, 6e-5) and near(math.tan(math.radians(46)), 1.03553, 6e-6) and at(D(sqrt(1+sin(x))), 0) == R(1, 2) and near(math.sqrt(1+math.sin(.01)), 1.0049875, 6e-8)     # c1-2024-q1-7、mid-9
f = x+9/x; assert at(f, 3) == 6 and at(D(f), 3) == 0 and slant(f, 1, 0)
print('optimization: 全部通過')
