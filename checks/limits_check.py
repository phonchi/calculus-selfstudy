"""第 1 章：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/limits_check.py"""
import math
from sympy import *
x, t, h, a, b, m = symbols('x t h a b m', real=True); L = limit; N_ = lambda e, v, n=8: float(e.subs(x, v).evalf(n + 12)); near = lambda u, v, e=5e-4: abs(float(u) - v) < e
same = lambda p, q: p == q or (q not in (oo, -oo) and p not in (oo, -oo) and simplify(p-q) == 0)
def lr(e, c, l, r): assert same(L(e, x, c, '-'), l) and same(L(e, x, c, '+'), r), (e, c, L(e, x, c, '-'), L(e, x, c, '+'))
def both(e, c, v): lr(e, c, v, v)
# 先備與 1.1
assert expand((x-1)*(x**2+x+1)) == x**3-1 and expand((sqrt(x+1)-1)*(sqrt(x+1)+1)) == x
assert expand(((1+h)**2-1)/h) == h+2 and integrate(x**2+1, (x, 0, 2)) == Rational(14, 3)
for n, lo, hi in ((4, 3.75, 5.75), (8, 4.1875, 5.1875), (64, 4.6045, 4.7295), (512, 4.6589, 4.6745)):   # 面積問題的表
    R_ = lambda r: sum(((2*(i+r)/n)**2+1)*2/n for i in range(n)); assert near(R_(0), lo, 6e-5) and near(R_(1), hi, 6e-5)
n_, i_ = symbols('n i', positive=True, integer=True)
for r in (0, 1): assert limit(summation(expand(((2*(i_-1+r)/n_)**2+1)*2/n_), (i_, 1, n_)), n_, oo) == Rational(14, 3)
# 1.2
F = (x**3-1)/(x-1)
for v, w in ((.9, 2.71), (.99, 2.970), (.999, 2.997), (1.001, 3.003), (1.01, 3.030), (1.1, 3.31)): assert near(N_(F, v), w, 6e-4)
G = x/(sqrt(x+1)-1); both(G, 0, 2)
for v, w in ((.01, 2.00499), (.001, 2.0005), (.0001, 2.00005), (-.01, 1.99499), (-.001, 1.9995), (-.0001, 1.99995)): assert near(N_(G, v), w, 6e-6)
assert near(math.sqrt(1.01), 1.0049876, 1e-7) and near(.01/.0049876, 2.00499, 2e-5)
lr(sign(x), 0, -1, 1); both(1/x**2, 0, oo)
for n in range(6): assert sin(1/(2/((2*n+1)*pi))) == (-1)**n          # 例 5 的表
assert near((100-10)/(2*math.pi), 14.3, .05)
for n in (1, 2, 5): assert cos(2*n*pi) == 1 and cos((2*n+1)*pi) == -1
f = lambda v: 2*v-5; assert near(f(3.004), 1.008, 1e-9) and near(f(3.006), 1.012, 1e-9) and near(f(3.008)-1, .016, 1e-9)
assert near(3*2.09-2, 4.27, 1e-9)
for e in (.01, .1, .5, 1, 4, 100):                                       # ε–δ：δ 確實可用
    for K, fn, c, l in ((1/2, lambda v: 2*v-5, 3, 1), (1/3, lambda v: 3*v-2, 2, 4), (1/8, lambda v: 4*v+3, 1, 7)):
        assert all(abs(fn(c+s*e*K*(1-1e-9))-l) < e for s in (-1, 1, .5))
    d = min(1, e/5); assert all(abs((2+s*d*(1-1e-9))**2-4) < e for s in (-1, 1, .3))
    d = min(.5, e/4.5); assert all(abs((2+s*d*(1-1e-9))**2-4) < e for s in (-1, 1))
assert near(2.09**2, 4.3681, 1e-9) and near(1.91**2, 3.6481, 1e-9)
# 1.3
both(x**2, 2, 4); both(4*x**2+3, 2, 19); both((x**2+x+2)/(x+1), 1, 2); both(sqrt(x**2+4), 0, 2); both(cbrt(2*x**2-10), 3, 2)
both(tan(x), 0, 0); both(x*cos(x), pi, -pi); both(sin(x)**2, 0, 0); both(F, 1, 3); both((x**2+x-6)/(x+3), -3, -5)
both((sqrt(x+1)-1)/x, 0, Rational(1, 2)); both(tan(x)/x, 0, 1); both(sin(4*x)/x, 0, 4); both(sin(x)/x, 0, 1); both((1-cos(x))/x, 0, 0)
both(sin(3*x)/(5*x), 0, Rational(3, 5)); both(sin(3*x)/sin(5*x), 0, Rational(3, 5)); both(sin(pi*x/180)/x, 0, pi/180)
for e, v, w, tol in ((4*x**2+3, 1.99, 18.8404, 1e-9), (4*x**2+3, 2.01, 19.1604, 1e-9), ((x**2+x+2)/(x+1), 1.01, 2.00502, 1e-5), ((x**2+x+2)/(x+1), .99, 1.99503, 1e-5), (sqrt(x**2+4), .1, 2.0025, 1e-5), (cbrt(2*x**2-10), 3.01, 2.00997, 1e-5),
    (x*cos(x), 3.14, -3.13999, 1e-5), ((x**2+x-6)/(x+3), -3.001, -5.001, 1e-6), ((sqrt(x+1)-1)/x, .01, .49876, 1e-5), ((sqrt(x+1)-1)/x, -.01, .50126, 1e-5), (tan(x), .1, .100335, 1e-6), (sin(4*x)/x, .01, 3.99893, 1e-5)): assert near(N_(e, v), w, tol), (e, v, N_(e, v))
assert near(math.tan(math.radians(.1))/.1, .01745, 1e-5) and near(math.sin((math.pi/2)**2), .624, 1e-3)
assert near(math.radians(5), .08727, 1e-5) and near(math.sin(math.radians(5)), .08716, 1e-5) and near((math.radians(5)/math.sin(math.radians(5))-1)*100, .13, .01) and near((math.radians(20)/math.sin(math.radians(20))-1)*100, 2.1, .1)
for v in (.05, .3, .8, 1.4, -.3, -1.2): assert math.cos(v) <= math.sin(v)/v <= 1 and -abs(v) <= v*math.sin(1/v) <= abs(v)
both((sqrt(x)-2)/(x-4), 4, Rational(1, 4)); both(sin(6*x)/(2*x), 0, 3); both((x**2-4)/(x-2), 2, 4)
# 1.4
both((x**2-1)/(x-1), 1, 2); lr(1/x, 0, -oo, oo); assert L(x+1, x, 0, '-') == 1 == L(x**2+1, x, 0, '+')
assert L(sqrt(4-x**2), x, -2, '+') == 0 and near(N_(sqrt(4-x**2), -1.99), .19975, 1e-5) and near(N_(sqrt(4-x**2), -1.9999), .02, 1e-4)
assert floor(-.1) == -1 and floor(.9) == 0 and floor(-2.5) == -3 and L(floor(x), x, 0, '-') == -1 and L(floor(x), x, 0, '+') == 0
assert L(sqrt(1-x**2), x, 1, '-') == 0 and near(math.sqrt(1-.9999**2), .01414, 1e-5)
T = [-40, -20, 0, 20, 40, 60, 80]; V = [19.1482, 20.7908, 22.4334, 24.0760, 25.7186, 27.3612, 29.0038]          # ee1 1.4 例 5
assert all(near(.08213*u+22.4334, v, 1e-9) for u, v in zip(T, V)) and near(-22.4334/.08213, -273.15, .01)
assert near((1.57**2+1)/math.cos(1.57), 4351, 3) and near(1.57**2+1, 3.4649, 1e-4) and near(.001*math.sin(1000), .00083, 1e-5)
p = x**3+2*x-1; assert p.subs(x, 0) == -1 and p.subs(x, 1) == 2 and near(nsolve(p, .45), .4534, 5e-5) and near(.4534**3, .09321, 1e-5) and len(real_roots(p)) == 1
assert solve(5-(2*m-1), m) == [3]; g = (x-3)/(x**2-9); both(g, 3, Rational(1, 6)); lr(g, -3, -oo, oo); assert L((-(x-2))/(x-2), x, 2) == -1
# 1.5
for v, w in ((1.9, -30), (1.99, -300), (1.999, -3000), (2.001, 3000), (2.01, 300), (2.1, 30)): assert near(3/(v-2), w, 1e-6)
both(1/(x-1)**2, 1, oo); lr(-1/(x-1), 1, oo, -oo); lr(1/(2*(x+1)), -1, -oo, oo); q = (x**2+1)/(x**2-1); lr(q, 1, -oo, oo); lr(q, -1, oo, -oo)
assert near(N_(q, 1.001), 1000, 2) and near(N_(q, .999), -999, 2) and N_(q, 0) == -1 and all(N_(q, v) <= -1 for v in (-.9, -.2, .5))
lr(cot(x), 0, -oo, oo); r = (x**2+2*x-8)/(x**2-4); both(r, 2, Rational(3, 2)); lr(r, -2, -oo, oo); assert near(N_(r, 2.01), 1.49875, 1e-5) and near(N_(r, -1.99), 201, 1e-6)
s = (x**2-3*x)/(x-1); lr(s, 1, oo, -oo); assert simplify(s-(x-2-2/(x-1))) == 0 and near(N_(s, .99), 198.99, 1e-6) and near(N_(s, 1.01), -200.99, 1e-6)
both(1+1/x**2, 0, oo); u = (x**2+1)*tan(pi*x); both(u, 1, 0); assert near(1/math.tan(.99*math.pi), -31.82, .01) and near(N_(u, .99), -.0622, 1e-4) and near(N_(u, .999), -.00628, 1e-5)
assert L(3*cot(x), x, 0, '+') == oo and L(x**2+1/x, x, 0, '-') == -oo and integrate(1/sqrt(x), (x, 0, 1)) == 2 and integrate(1/x, (x, 0, 1)) == oo and L(1/x**2-1/x**4, x, 0) == -oo
w = (x-5)/(x-3); lr(w, 3, oo, -oo); assert near(N_(w, 2.9), 21, 1e-9); y = (x**2-x-6)/(x**2-9); both(y, 3, Rational(5, 6)); lr(y, -3, oo, -oo)
# 考古題
both((2*x**3-3*x**2-3*x+2)/(x**2+x-6), 2, Rational(9, 5)); assert expand((x-2)*(2*x**2+x-1)) == 2*x**3-3*x**2-3*x+2 and near((2*2.01**2+2.01-1)/5.01, 1.8144, 1e-3)
both((x**3-3*x+2)/(x**3-x**2-x+1), 1, Rational(3, 2)); assert expand((x-1)**2*(x+2)) == x**3-3*x+2 and expand((x-1)**2*(x+1)) == x**3-x**2-x+1
both((sqrt(x+2)-2)/(x-2), 2, Rational(1, 4)); assert near((math.sqrt(4.01)-2)/.01, .24984, 1e-5)
k = (1/(x-1)+1/(x-5))/(x-3); both(k, 3, -Rational(1, 2)); assert near(N_(k, 3.01), -.50001, 1e-5)
k = 3/(1+2/x); both(k, 0, 0); assert near(N_(k, .01), .0149, 1e-4) and near(N_(k, -.01), -.0151, 1e-4)
both((1-cos(x))/x**2, 0, Rational(1, 2)); assert near((1-math.cos(.1))/.01, .49958, 1e-5)
k = 2*sin(x**2)/(1-cos(x)); both(k, 0, 4); assert near(N_(k, .1), 4.0033, 1e-4)
for v in (.3, .01, .0007): assert abs(math.sin(v)*math.sin(2/v**2)) <= math.sin(v) and abs(v*(math.cos(2*v)+math.cos(1/(2*v)))) <= 2*v
k = Abs(x+3)/(x**2+x-6); assert near(N_(k, -2.99), -.2004, 1e-4) and near(N_(k, -3.01), .1996, 1e-4) and L(1/(x-2), x, -3) == -Rational(1, 5)
k = x*sqrt(1+4/x**2); assert near(N_(k, .01), 2.00002, 1e-4) and near(N_(k, -.01), -2.00002, 1e-4)
k = (sqrt(1+x)-1)/Abs(x**2+x); assert near(N_(k, .01), .4938, 1e-4) and near(N_(k, -.01), -.5063, 1e-4) and near(N_(k, 1e-6), .5) and near(N_(k, -1e-6), -.5)
P, Q = symbols('P Q'); assert solve([3*P+Q-4, P-2*Q-6]) == {P: 2, Q: -2}
assert solve([(-a+1-a)-(a-b+6), (4*a+2*b+6)-(12-2*b-b)]) == {a: -1, b: 2}
k = sqrt(3*x+1)/(x-3); lr(k, 3, -oo, oo); assert near(N_(k, 3.01), 316.7, .05) and near(N_(k, 2.99), -315.8, .05)
assert near(N_(sqrt(x**2+x**4)/x, 1e-5), 1) and near(N_(sqrt(x**2+x**4)/x, -1e-5), -1) and cos(pi)/pi == -1/pi
print('limits: 全部通過')
