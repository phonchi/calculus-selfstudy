"""13.5–13.7：講義例題、考古題、測驗與內文數字。 .venv/bin/python checks/gradient_check.py"""
import math
from sympy import *
x, y, z, w, s, t, r, u, v, p, q = symbols('x y z w s t r u v p q', real=True); th = symbols('theta', real=True); R = Rational; pos = symbols('X Y', positive=True); N = 0
def ok(c, m=''):
    global N
    N += 1; assert bool(c), m
def eq(a, b, m=''): ok(simplify(sympify(a)-sympify(b)) == 0, f'{m}: {a} != {b}')
def near(a, b, e, m=''): ok(abs(float(a)-float(b)) <= e, f'{m}: {float(a)} vs {b}')
V3 = (x, y, z); at = lambda e, P, V=V3: sympify(e).subs(dict(zip(V, P)), simultaneous=True)
grad = lambda f, P=None, V=V3: Matrix([diff(f, k) for k in V]) if P is None else Matrix([at(diff(f, k), P, V) for k in V])
def vec(a, b, m=''): ok(all(simplify(i-j) == 0 for i, j in zip(a, b)) and len(a) == len(b), f'{m}: {list(a)} != {b}')
G2 = lambda f, P: grad(f, P, (x, y)); unit = lambda a: Matrix(a)/Matrix(a).norm()
def D(f, P, d, V=(x, y)):
    """方向導數：公式與定義 13.8 的極限兩種算法一致"""
    n = unit(d); a = (grad(f, P, V).T*n)[0]; g = at(f, [c+t*k for c, k in zip(P, n)], V); eq(diff(g, t).subs(t, 0), a, '定義'); return simplify(a)
def chain(f, mid, V, wrt, P=None):
    """連鎖律逐條相加，並與先代入再微分比較"""
    a = sum(at(diff(f, k), mid, V)*diff(m, wrt) for k, m in zip(V, mid)); b = diff(at(f, mid, V), wrt); eq(a, b, '連鎖律'); return simplify(a.subs(P) if P else a)
def plane(F, P, n):
    """切平面 n·(X−P)=0：P 在曲面上、∇F 與 n 平行且非零"""
    eq(at(F, P), 0, '點在曲面上'); g = grad(F, P); ok(g.norm() != 0); vec(g.cross(Matrix(n)), (0, 0, 0), '法向量'); return expand(sum(a*(k-c) for a, k, c in zip(n, V3, P)))
# 先備與引言
vec(G2(x**2*y-y**2, (x, y)), (2*x*y, x**2-2*y)); eq(diff(sin(t**2), t), 2*t*cos(t**2)); vec(unit((3, -4)), (R(3, 5), -R(4, 5)))
Pr = p*s/v; near(R(100, 300)*2+100*R(1, 100), 1.667, 5e-4); eq(diff(Pr, s), Pr/s); eq(diff(Pr, v), -Pr/v)
# 13.5 不可微反例：真正 1/2，公式 0
bad = x**2*y/(x**2+y**2); eq(diff(simplify(at(bad, (t, t), (x, y))), t), R(1, 2)); eq(limit(at(bad, (t*cos(th), t*sin(th)), (x, y))/t, t, 0), cos(th)**2*sin(th)); near(sqrt(2)/4, .354, 5e-4); eq((cos(th)**2*sin(th)).subs(th, pi/4), sqrt(2)/4)
# 13.5 例 1
W = x**2*y-y**2; m = (sin(t), exp(t)); eq(chain(W, m, (x, y), t, {t: 0}), -2); eq(chain(W, m, (x, y), t), 2*exp(t)*sin(t)*cos(t)+exp(t)*sin(t)**2-2*exp(2*t))
g = lambda a: math.sin(a)**2*math.exp(a)-math.exp(2*a); near(g(.01), -1.02010, 6e-6); near(g(-.01), -.98010, 6e-6); near((g(.01)-g(-.01))/.02, -2, 5e-4)
wrong = (2*x*y+x**2-2*y).subs({x: m[0], y: m[1]}); eq(wrong.subs(t, 0), -2); ok(abs(N_ := float((wrong-chain(W, m, (x, y), t)).subs(t, 1))) > .1)
# 例 3、4
W = 2*x*y; m = (s**2+t**2, s/t); a, b = (6*s**2+2*t**2)/t, (2*s*t**2-2*s**3)/t**2; eq(chain(W, m, (x, y), s), a); eq(chain(W, m, (x, y), t), b); eq(a.subs({s: 1, t: 2}), 7); eq(b.subs({s: 1, t: 2}), R(3, 2))
g = lambda a, b: 2*(a*a+b*b)*a/b
for v0, w0 in ((g(1.01, 2), 5.07030), (g(.99, 2), 4.93030), (g(1, 2.01), 5.01502), (g(1, 1.99), 4.98503)): near(v0, w0, 6e-6, '例3表')
near((g(1.01, 2)-g(.99, 2))/.02, 7, 5e-4); near((g(1, 2.01)-g(1, 1.99))/.02, 1.5, 5e-4); eq(2*R(1, 2)*2, 2); eq(10*R(1, 2), 5); eq(1*4-10*R(1, 4), R(3, 2))
# 例 5
W = x*y+y*z+x*z; m = (s*cos(t), s*sin(t), t); P = {s: 1, t: 2*pi}; eq(chain(W, m, V3, s, P), 2*pi); eq(chain(W, m, V3, t, P), 2+2*pi); vec([k.subs(P) for k in m], (1, 0, 2*pi)); vec(grad(W, (1, 0, 2*pi)), (2*pi, 1+2*pi, 1))
sub = s**2*cos(t)*sin(t)+s*t*sin(t)+s*t*cos(t); eq(at(W, m), sub); eq(diff(sub, t), s**2*(cos(t)**2-sin(t)**2)+s*sin(t)+s*t*cos(t)+s*cos(t)-s*t*sin(t))
# 例 6
F = y**3+y**2-5*y-x**2+4; dy = 2*x/(3*y**2+2*y-5); eq(-diff(F, x)/diff(F, y), dy); eq(3*y**2+2*y-5, (3*y+5)*(y-1)); eq(idiff(F, y, x), dy)
for a, b, k in ((2, 0, -R(4, 5)), (1, -3, R(1, 8))): eq(F.subs({x: a, y: b}), 0); eq(dy.subs({x: a, y: b}), k)
eq(F.subs({x: 1, y: 1}), 0); eq(diff(F, y).subs({x: 1, y: 1}), 0); eq(diff(F, x).subs({x: 1, y: 1}), -2); eq(diff(F, y).subs(y, -3), 16); ok(len([k for k in Poly(F.subs(x, 2), y).nroots() if abs(im(k)) < 1e-9]) == 3)
yy = nsolve(F.subs(x, 2.01), y, 0); near(yy, -.00801, 6e-6); near(yy/.01, -.80, 5e-3)
C = x**2+y**2-1; eq((-diff(C, x)/diff(C, y)).subs({x: 0, y: 1}), 0); eq(diff(C, y).subs({x: 1, y: 0}), 0); vec(G2(x**2-y**2, (0, 0)), (0, 0))
# 例 7
F = 3*x**2*z-x**2*y**2+2*z**3+3*y*z-5; eq(-diff(F, x)/diff(F, z), (2*x*y**2-6*x*z)/(3*x**2+6*z**2+3*y)); eq(-diff(F, y)/diff(F, z), (2*x**2*y-3*z)/(3*x**2+6*z**2+3*y)); eq(at(F, (1, 0, 1)), 0); vec(grad(F, (1, 0, 1)), (6, 3, 9))
zz = nsolve(at(F, (1.01, 0, z)), z, 1); near(zz, .99332, 6e-6); near((zz-1)/.01, -.668, 6e-4)
# 13.5 測驗
eq(chain(x*y**2, (t, t**2), (x, y), t, {t: 1}), 5); eq(2*5+(-1)*6, 4); vec(grad(x**2+y**2+z**2-9, (1, 2, 2)), (2, 4, 4)); eq(at(x**2+y**2+z**2-9, (1, 2, 2)), 0)
# 13.6 例 1
f = 4-x**2-y**2/4; a = D(f, (1, 2), (cos(pi/3), sin(pi/3))); eq(a, -1-sqrt(3)/2); near(a, -1.866, 5e-4); near(math.degrees(math.atan(1.866)), 62, .5)
P = (1.005, 2+.01*math.sqrt(3)/2); near(P[1], 2.00866, 1e-5); near(P[1]**2, 4.03471, 1e-5); near(1.005**2, 1.010025, 1e-9); k = 4-P[0]**2-P[1]**2/4; near(k, 1.98130, 6e-6); near((k-2)/.01, -1.870, 1e-3); near(math.cos(60), -.952, 5e-4)
# 例 2
f = x**2*sin(2*y); a = D(f, (1, pi/2), (3, -4)); eq(a, R(8, 5)); vec(G2(f, (1, pi/2)), (0, -2)); near(math.sin(.016), .0159993, 1e-7); near(1.006**2, 1.012036, 1e-9); near(1.012036*math.sin(.016), .016192, 1e-6); near(1.012036*math.sin(.016)/.01, 1.619, 5e-4)
eq(D(x*2+y, (0, 0), (4, 3)), R(11, 5))
# 例 3
f = y*log(pos[0])+pos[0]*y**2; vec([diff(f, pos[0]).subs({pos[0]: 1, y: 2}), diff(f, y).subs({pos[0]: 1, y: 2})], (6, 4)); near(sqrt(52), 7.21, 5e-3); eq(sqrt(52), 2*sqrt(13)); near(2*math.log(1.001)+4.004, 4.005999, 6e-7); near(1*2.001**2, 4.004001, 1e-9)
# 例 4
f = 3*x**2-2*y**2; P = (-R(3, 4), 0); eq(D(f, P, (R(3, 4), 1)), -R(27, 10)); vec(G2(f, P), (-R(9, 2), 0)); near(3*.744**2-2*.008**2, 1.660480, 1e-6); near((1.660480-1.6875)/.01, -2.702, 1e-3); eq(-R(9, 2)*R(3, 4), -R(27, 8)); near(-27/8, -3.375, 1e-9)
# 例 5
T = 20-4*x**2-y**2; vec(G2(T, (2, -3)), (-16, 6)); eq(sqrt(292), 2*sqrt(73)); near(sqrt(292), 17.09, 5e-3); eq(T.subs({x: 2, y: -3}), -5); near(D(T, (2, -3), (-2, 3)), 13.87, 5e-3); eq(D(T, (2, -3), (-1, 0)), 16); eq(D(T, (2, -3), (0, 1)), 6)
n = (-16/math.sqrt(292), 6/math.sqrt(292)); near(n[0], -.9363, 6e-5); near(n[1], .3511, 6e-5); P = (2+.01*n[0], -3+.01*n[1]); near(P[0], 1.990637, 1e-6); near(P[1], -2.996489, 1e-6); k = 20-4*P[0]**2-P[1]**2; near(k, -4.82949, 2e-5); near((k+5)/.01, 17.05, 6e-3)
# 例 6（2022 春）
c = R(2, 81)*y**4; eq(c.subs(y, -3), 2); eq(diff(c, y).subs(y, -3), -R(8, 3)); eq(diff(c, y), 4*c/y); X_, Y_ = 2*exp(-8*t), -3*exp(-2*t); eq(diff(X_, t), -8*X_); eq(diff(Y_, t), -2*Y_); eq(X_, c.subs(y, Y_))
# 測驗
f = x**2+3*y**2; vec(G2(f, (1, 1)), (2, 6)); ok(sqrt(25+144) == 13 and 17 > 13); eq(-R(3)/-1, 3); eq(Matrix([1, 3]).dot(Matrix([3, -1])), 0)
# 例 7、8
f = y-sin(x); vec(grad(f, V=(x, y)), (-cos(x), 1))
for a, k in ((-pi, 1), (-pi/2, 0), (0, -1), (pi/3, -R(1, 2)), (pi/2, 0), (pi, 1)): vec(G2(f, (a, sin(a))), (k, 1))
f = x**2+y**2-4*z; vec(grad(f, (2, -1, 1)), (4, -2, -4)); eq(D(f, (2, -1, 1), (4, -2, -4), V3), 6); eq(at(f, (2, -1, 1)), 1); vec(unit((4, -2, -4)), (R(2, 3), -R(1, 3), -R(2, 3))); k = at(f, (2+.02/3, -1-.01/3, 1-.02/3)); near(k, 1.060056, 1e-6); near((k-1)/.01, 6.006, 5e-4)
# 13.7 例 1–5
F = x**2+y**2+z**2-4
for P in ((2, 0, 0), (0, -2, 0), (1, 1, sqrt(2))): eq(at(F, P), 0)
eq(at(F, (0, 0, 0)), -4)
F = z**2-2*x**2-2*y**2-12; e = plane(F, (1, -1, 4), (-4, 4, 8)); eq(e, -4*x+4*y+8*z-24); eq(e/-4, x-y-2*z+6); near((1.1+1+6)/2, 4.05, 1e-9); near(math.sqrt(12+2.42+2), 4.05216, 1e-5)
f = 1-(x**2+4*y**2)/10; e = plane(f-z, (1, 1, R(1, 2)), (-R(1, 5), -R(4, 5), -1)); eq(-10*e, 2*x+8*y+10*z-15); near(1-(1.21+4.84)/10, .395, 1e-9)
F = x*y*z-12; vec(grad(F, (2, -2, -3)), (6, -6, -4)); eq(plane(F, (2, -2, -3), (3, -3, -2)), 3*x-3*y-2*z-18); eq(at(F, (2, s, 6/s)), 0); c = [diff(sympify(k), s).subs(s, -2) for k in (2, s, 6/s)]; vec(c, (0, 1, -R(3, 2))); eq(Matrix(c).dot(Matrix([6, -6, -4])), 0)
F, G = x**2+2*y**2+2*z**2-20, x**2+y**2+z-4; P = (0, 1, 3); eq(at(F, P), 0); eq(at(G, P), 0); vec(grad(F, P), (0, 4, 12)); vec(grad(G, P), (0, 2, 1)); vec(grad(F, P).cross(grad(G, P)), (-20, 0, 0)); eq(at(F, (R(1, 10), 1, 3)), R(1, 100)); eq(at(G, (R(1, 10), 1, 3)), R(1, 100))
vec(grad(x**2+y**2-z**2, (0, 0, 0)), (0, 0, 0)); eq(plane(x**2+y**2+z**2-9, (1, 2, 2), (1, 2, 2)), x+2*y+2*z-9); vec(grad(x**2+y**2-z, (1, 1, 2)), (2, 2, -1)); vec(grad(z**2, (0, 0, 0)), (0, 0, 0))
# 考古題 13.5
m = (u**2+v, u-v**2); P = {u: 1, v: 1}; eq(chain(x*exp(y), m, (x, y), u, P), 4); eq(chain(x*exp(y), m, (x, y), v, P), -3)
W = x*y+y*z+z*x; m = (r*cos(th), r*sin(th), r**2*th); P = {r: 1, th: pi}; eq(chain(W, m, V3, r, P), -3*pi); eq(chain(W, m, V3, th, P), -pi); vec(grad(W, (-1, 0, pi)), (pi, pi-1, -1)); eq(at(W, m), r**2*cos(th)*sin(th)+r**3*th*(sin(th)+cos(th)))
m = (s+t, s-t); eq(chain(sin(2*x+3*y), m, (x, y), s), 5*cos(5*s-t)); eq(chain(sin(2*x+3*y), m, (x, y), t), -cos(5*s-t))
F = x*z**2-y*sin(z); eq(-diff(F, x)/diff(F, z), -z**2/(2*x*z-y*cos(z))); eq(-diff(F, y)/diff(F, z), sin(z)/(2*x*z-y*cos(z)))
f = sqrt(x-y)+sqrt(y-z); F = w-f; vec([-diff(F, k)/diff(F, w) for k in V3], (1/(2*sqrt(x-y)), -1/(2*sqrt(x-y))+1/(2*sqrt(y-z)), -1/(2*sqrt(y-z)))); eq(sum(diff(f, k) for k in V3), 0)
# 考古題 13.6
f = log(1+x**2+y**2); vec(G2(f, (1, 2)), (R(1, 3), R(2, 3))); eq(D(f, (1, 2), (3, 4)), R(11, 15)); eq(G2(f, (1, 2)).norm(), sqrt(5)/3); near(R(11, 15), .733, 5e-4); near(sqrt(5)/3, .745, 5e-4); near(math.degrees(math.atan2(2, 1)-math.atan2(4, 3)), 10, .5); near(11/3, 3.67, 5e-3)
f = x*exp(y)+y**2; vec(G2(f, (2, 0)), (1, 2)); eq(D(f, (2, 0), (3, 4)), R(11, 5)); eq(D(f, (2, 0), (-1, -2)), -sqrt(5)); k = 2.006*math.exp(.008)+.000064; near(k, 2.022176, 1.5e-6); near((k-2)/.01, 2.218, 5e-4)
f = exp(-x)*cos(y); vec(G2(f, (1, 0)), (-exp(-1), 0)); eq(D(f, (1, 0), (5, 12)), -5*exp(-1)/13); near(-5/13/math.e, -.141, 6e-4); near(-1/math.e, -.368, 5e-4)
f = y**2+sin(x*y); vec(G2(f, (0, 1)), (1, 2)); S = solve([p+2*q-1, p**2+q**2-1], [p, q]); ok(set(S) == {(1, 0), (-R(3, 5), R(4, 5))}); [eq(D(f, (0, 1), k), 1) for k in S]
f = exp(2*y-x**2)-E; eq(integrate(exp(t), (t, 1, 2*y-x**2)), f); vec(grad(f, V=(x, y)), (-2*x*exp(2*y-x**2), 2*exp(2*y-x**2))); eq(grad(f, V=(x, y)).norm()**2, (2*exp(2*y-x**2)*sqrt(x**2+1))**2)
f = exp(sqrt(x+y+z**2)); g3 = grad(f, (5, 0, 2)); vec(g3, (exp(3)/6, exp(3)/6, 2*exp(3)/3)); eq(g3.norm(), exp(3)/sqrt(2)); near(exp(3)/sqrt(2), 14.20, 5e-3)
# 考古題 13.7
eq(plane(x**2-y**2+z**2-1, (1, 1, 1), (1, -1, 1)), x-y+z-1); near(math.sqrt(.79), .8888, 5e-5)
F = x**2+2*y**2+3*z**2-12; vec(grad(F, (1, 2, 1)), (2, 8, 6)); eq(plane(F, (1, 2, 1), (1, 4, 3)), x+4*y+3*z-12)
F = z**5+sin(x)*z**3+y*z-4; vec(grad(F, (0, 3, 1)), (1, 1, 8)); eq(plane(F, (0, 3, 1), (1, 1, 8)), x+y+8*z-11); near((11-3.1)/8, .9875, 1e-9); near(.9875**5, .9391, 1e-4); near(math.sin(.1)*.9875**3, .0961, 1e-4); near(at(F, (.1, 3, .9875)), -.002, 5e-4)
F, G = x**2+y**2+z**2-4, (x-1)**2+y**2-1; P = (1, 1, sqrt(2)); eq(at(F, P), 0); eq(at(G, P), 0); vec(grad(F, P).cross(grad(G, P)), (-4*sqrt(2), 0, 4))
# 綜合測驗
eq(D(x*y, (2, 1), (3, 4)), R(11, 5)); eq(G2(x*y, (2, 1)).norm(), sqrt(5))
print(f'gradient: {N} 項全部通過')
