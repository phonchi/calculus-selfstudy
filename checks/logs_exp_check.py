"""第 5 章 5.1–5.5：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/logs_exp_check.py
不定積分一律把頁面上的答案（含絕對值）微分回去，取樣點包含裡面是負數的地方。"""
import math
from sympy import *
x, t, a, b = symbols('x t a b', real=True); X = symbols('X', positive=True); R = Rational; L = log; E_ = E
near = lambda u, v, e=5e-4: abs(float(u)-float(v)) < e
def num(f, c, v=x, h=R(1, 10**8)):  # 高精度中央差商，不依賴 SymPy 對 Abs 的微分
    return (N(f.subs(v, c+h), 40)-N(f.subs(v, c-h), 40))/(2*h)
def D(f, want, pts=(-2.3, -1.4, -.6, .3, .8, 1.7, 2.6), v=x):
    """f 是頁面上的函數，want 是頁面上的導數；在每個兩邊都有定義的點比較，回傳用到的點數"""
    n = 0
    for c in map(lambda q: nsimplify(q), pts):
        y, w = N(f.subs(v, c), 30), N(want.subs(v, c), 30)
        if not (y.is_real and w.is_real and y.is_finite and w.is_finite): continue
        assert abs(num(f, c, v)-w) < 1e-9*max(1, abs(w)), (f, want, c, num(f, c, v), w); n += 1
    assert n >= 2, (f, n); return n
def I(ans, integrand, neg=True, **k):  # 反導函數；neg：兩側都要驗到，要求至少 5 個取樣點可用
    n = D(ans, integrand, **k); assert not neg or n >= 5, (ans, n)
def Q(f, lo, hi, want, dec=None, tol=5e-4):  # 定積分：數值積分對頁面答案
    v = Integral(f, (x, lo, hi)).evalf(20); assert abs(v-N(want, 20)) < 1e-12, (f, v, want)
    if dec is not None: assert near(want, dec, tol), (want, dec)
def quo(f, c, h, want, tol=6e-5): q = (N(f.subs(x, c+h), 30)-N(f.subs(x, c), 30))/h; assert near(q, want, tol), (f, c, q, want)
mid = lambda f, lo, hi, n: sum(N(f.subs(x, lo+(hi-lo)*(i+R(1, 2))/n)) for i in range(n))*(hi-lo)/n
T = R(1, 1000)
# 先備
D(sin(2*x)**3, 6*sin(2*x)**2*cos(2*x)); I((x**2+1)**6/6, 2*x*(x**2+1)**5); assert 2**8/2**6 == 4
# 5.1
assert near(L(2), .693147, 1e-6) and near(mid(1/x, 1, 2, 4), .6912, 1e-4) and near(L(32), 3.466) and near(5*L(2), L(32), 1e-12) and near(L(10), 2.302585, 1e-6)
assert near(exp(.693), 2, 5e-4) and near(exp(3.466), 32.01, 5e-3) and near(exp(-2.303), .1, 5e-5) and near(math.log10(2), .301)
for n, v in ((-3, .050), (-2, .135), (-1, .368), (2, 7.389)): assert near(exp(n), v)
assert near(L(4), 1.386) and abs(N(L((-2)**2)-2*L(Abs(-2)))) < 1e-14 and L(R(101, 100)) > 0 > L(R(99, 100)) and near(L(1.01), .00995, 1e-5) and near(L(.99), -.01005, 1e-5)
for c in (-2, -R(1, 3), R(1, 2), 5): assert abs(N(L(Integer(c)**2 if c == int(c) else c**2)-2*L(Abs(c)))) < 1e-14 and abs(N(L(c**4)-4*L(Abs(c)))) < 1e-14
D(L(2*x), 1/x); D(L(x**2+1), 2*x/(x**2+1)); D(x*L(x), L(x)+1); D(L(x)**3, 3*L(x)**2/x); D(L(5*x), 1/x)
quo(L(2*x), 2, T, .49988); quo(L(x**2+1), 2, T, .79988); quo(x*L(x), 2, T, 1.6934); quo(L(x)**3, 2, T, .7210); assert near(R(3, 2)*L(2)**2, .7207, 5e-5) and near(L(2)+1, 1.6931, 1e-4)
D(L(sqrt(x+1)), 1/(2*(x+1))); quo(L(sqrt(x+1)), 3, T, .12498)
f = L(x*(x**2+1)**2/sqrt(2*x**3-1)); D(f, 1/x+4*x/(x**2+1)-3*x**2/(2*x**3-1), pts=(.8, 1, 1.7, 2.6)); quo(f, 2, T, 1.2999); assert near(cbrt(R(1, 2)), .794)
f = L(x**2+2*x+3); D(f, (2*x+2)/(x**2+2*x+3)); assert f.subs(x, -1) == L(2) and near(f.subs(x, -1.1), .69814, 1e-5) and near(f.subs(x, -.9), .69814, 1e-5)
f = (x-2)**2/sqrt(x**2+1); d = (x-2)*(x**2+2*x+2)/(x**2+1)**R(3, 2); D(f, d); assert d.subs(x, 0) == -4 and near(d.subs(x, 3), .5376, 5e-5); quo(f, 3, T, .5377); quo(f, 0, T/10, -4.0001, 2e-5)
assert simplify(2/(x-2)-x/(x**2+1)-(x**2+2*x+2)/((x-2)*(x**2+1))) == 0
assert D(L(Abs(cos(x))), -tan(x)) == 7 and D(L(Abs(x)), 1/x) == 7; quo(L(Abs(cos(x))), 2, T/10, 2.1848); assert near(-tan(2), 2.1850, 5e-5) and near(cos(2), -.416)
D(x**2*(x+1)**3, x**2*(x+1)**3*(2/x+3/(x+1)))
# 5.2
I(2*L(Abs(x)), 2/x); I(L(x**2), 2/x); I(L(Abs(4*x-1))/4, 1/(4*x-1)); quo(L(Abs(4*x-1))/4, 0, T/10, -1.0002)
Q(x/(x**2+1), 0, 3, L(10)/2, 1.151); assert near(mid(x/(x**2+1), 0, 3, 6), 1.163) and near(L(10)/6, .38, 5e-3)
I(L(Abs(x**3+x)), (3*x**2+1)/(x**3+x)); I(L(Abs(tan(x))), sec(x)**2/tan(x)); I(L(Abs(x**2+2*x))/2, (x+1)/(x**2+2*x)); I(L(Abs(3*x+2))/3, 1/(3*x+2))
quo(L(Abs(x**2+2*x))/2, -R(3, 2), T, .666, 6e-4); quo(L(Abs(tan(x))), 2, T, -2.640, 6e-4); assert near(sec(2)**2/tan(2), -2.643)
I(x+L(x**2+1)/2, (x**2+x+1)/(x**2+1)); I(2*L(Abs(x+1))+2/(x+1), 2*x/(x+1)**2); I(L((x+1)**2)+2/(x+1), 2*x/(x+1)**2)
D(L(Abs(L(x))), 1/(x*L(x)), pts=(.2, .5, .8, 1.7, 2.6)); quo(L(Abs(L(x))), R(1, 2), T/100, -2.8854); assert near(1/(.5*L(.5)), -2.885) and D(L(Abs(x*L(x))), (L(x)+1)/(x*L(x)), pts=(.2, .5, 1.7)) == 3
I(-L(Abs(cos(x))), tan(x)); I(L(Abs(sec(x))), tan(x)); I(L(Abs(sec(x)+tan(x))), sec(x)); I(L(Abs(sin(x))), cot(x)); I(-L(Abs(csc(x)+cot(x))), csc(x))
Q(sqrt(1+tan(x)**2), 0, pi/4, L(sqrt(2)+1), .881); assert near(mid(sec(x), 0, pi/4, 4), .879) and near(pi/4*sqrt(2), 1.111)
assert near(2/pi*L(2), .441) and abs(N(-4/pi*L(sqrt(2)/2)-2/pi*L(2))) < 1e-14 and near(mid(tan(x), 0, pi/4, 4)*4/pi, .439); Q(tan(x), 0, pi/4, L(2)/2)
I(L(Abs(x**3+4))/3, x**2/(x**3+4)); I(L(2+sin(x)), cos(x)/(2+sin(x))); Q(2*x/(x**2+3), 0, 1, L(R(4, 3)), .288); I(x+2*L(Abs(x+1)), (x+3)/(x+1)); I(-1/(x+1), 1/(x+1)**2)
# 5.3
f = 2*x**3-1; assert expand(f.subs(x, t)) == 2*t**3-1 and f.subs(x, 2) == 15 and cbrt(R(15+1, 2)) == 2 and simplify(2*((X+1)/2)-1-X) == 0
f = x**3-x+1; assert {f.subs(x, c) for c in (-1, 0, 1)} == {1} and [(x**3+x-1).subs(x, c) for c in (1, 2)] == [1, 9]
f = sqrt(2*x-3); g = (x**2+3)/2; assert simplify(g.subs(x, f)-x) == 0 and simplify(f.subs(x, g).subs(x, X)-X) == 0 and f.subs(x, 2) == 1 and g.subs(x, -1) == 2; D(f, 1/f, pts=(1.7, 2.6, 4))
assert near(sin(pi/2+.1), .995) and near(sin(pi/2+.1), sin(pi/2-.1), 1e-12)
f = x**3/4+x-1; assert f.subs(x, 2) == 3 and diff(f, x).subs(x, 2) == 4 and near(f.subs(x, 2.0025), 3.01, 2e-5) and diff(f, x).subs(x, 3) == R(31, 4)
quo(sqrt(x), 4, R(1, 100), .2498); quo(sqrt(x), 9, R(1, 100), .1666); assert diff(sqrt(x), x).subs(x, 4) == R(1, 4) and diff(sqrt(x), x).subs(x, 9) == R(1, 6)
f = x**3-3*x; assert f.subs(x, 0) == f.subs(x, sqrt(3)) == 0 and simplify(((1+sqrt(X))-1)**2-X) == 0
# 5.4
assert near(-1+L(7), .946) and near((exp(5)+3)/2, 75.707) and near(exp(5), 148.413) and near(L(5)/2, .805)
D(exp(2*x-1), 2*exp(2*x-1)); D(exp(-3/x), 3*exp(-3/x)/x**2); D(x**2*exp(x), x*exp(x)*(x+2)); d = exp(3*x)*(2*exp(x)+3)/(exp(x)+1)**2; D(exp(3*x)/(exp(x)+1), d); assert d.subs(x, 0) == R(5, 4)
quo(exp(-3/x), 3, T/10, .12262, 6e-6); assert near(exp(-1)/3, .12263, 5e-6) and near(3*E_, 8.1548, 6e-5); quo(x**2*exp(x), 1, T/10, 8.1558); quo(exp(3*x)/(exp(x)+1), 0, T/10, 1.2502)
f = x*exp(x); assert solve(diff(f, x), x) == [-1] and near(f.subs(x, -1), -.3679, 5e-5) and near(f.subs(x, -1.1), -.3662, 5e-5) and near(f.subs(x, -.9), -.3659, 5e-5)
f = 2+exp(1-x); assert f.subs(x, 1) == 3 and diff(f, x).subs(x, 1) == -1 and near(f.subs(x, 1.01), 2.99005, 1e-5)
f = exp(-x**2/2)/sqrt(2*pi); assert simplify(diff(f, x, 2)-f*(x**2-1)) == 0 and near(f.subs(x, 0), .399) and near(erf(1/sqrt(2)), .683)
I(exp(3*x+1)/3, exp(3*x+1)); I(-R(5, 2)*exp(-x**2), 5*x*exp(-x**2)); I(-exp(1/x), exp(1/x)/x**2); I(-exp(cos(x)), sin(x)*exp(cos(x)))
Q(exp(-x), 0, 1, 1-1/E_, .632); Q(exp(x)/(1+exp(x)), 0, 1, L((1+E_)/2), .620); Q(exp(x)*cos(exp(x)), -1, 0, sin(1)-sin(1/E_), .482)
for f, lo, v in ((exp(-x), 0, .6305), (exp(x)/(1+exp(x)), 0, .6203), (exp(x)*cos(exp(x)), -1, .4833)): assert near(mid(f, lo, lo+1, 4), v, 6e-5)
assert near(sin(1), .8415, 5e-5) and near(sin(exp(-1)), .3596, 5e-5) and near(exp(-5), .007) and near(L(3), 1.099)
D(exp(x**2), 2*x*exp(x**2)); I(-exp(-2*x)/2, exp(-2*x)); I(-1/(1+exp(x)), exp(x)/(1+exp(x))**2)
# 5.5
assert near(.5**(10/5.27), .268) and near(10*math.log10(2), 3.01, .01) and 3**4 == 81 and near(L(5)/L(3), 1.465)
D(2**x, L(2)*2**x); D(2**(3*x), 3*L(2)*2**(3*x)); D(L(cos(x))/L(10), -tan(x)/L(10)); d = (5-x)/(2*L(3)*x*(x+5)); D(L(sqrt(x)/(x+5))/L(3), d, pts=(.3, 1.7, 4, 6))
quo(2**x, 3, T/10, 5.5454); assert near(8*L(2), 5.5452, 5e-5) and near(tan(1)/L(10), .6764, 5e-5) and near(d.subs(x, 1), .3034, 5e-5)
I(2**x/L(2), 2**x); assert near(1/L(2), 1.4427, 5e-5) and near(mid(2**x, 0, 1, 4), 1.4409, 5e-5); D(10**x, L(10)*10**x); I(5**x/L(5), 5**x); D(L(x**2+1)/L(2), 2*x/(L(2)*(x**2+1)))
D(x**E_, E_*x**(E_-1), pts=(.3, 1.7, 2.6)); d = x**x*(1+L(x)); D(x**x, d, pts=(.3, 1.7, 2.6)); assert near(d.subs(x, 2), 6.7726, 5e-5) and near(E_*2**(E_-1), 8.9444, 5e-5) and near(4*L(2), 2.7726, 5e-5) and near(E_**E_, 15.15, 5e-3); quo(x**x, 2, T/100, 6.7727, 6e-5)
for n, v in ((1, 1080), (2, 1081.6), (4, 1082.43), (12, 1083), (365, 1083.28)): assert near(1000*(1+R(8, 100)/n)**n, v, 5e-3)
for n, v in ((1, 2.59374), (2, 2.70481), (3, 2.71692), (4, 2.71815), (5, 2.71827), (6, 2.71828)): assert near(exp(N(10**n*L(1+R(1, 10**n)), 40)), v, 6e-6)
assert near(1000*exp(.08), 1083.29, 5e-3) and limit((1+1/X)**X, X, oo) == E_ and limit((1+3/X)**X, X, oo) == exp(3) and limit(L(1+X)/X, X, 0) == 1
# 考古題
D(L(L(x**2))+L(x*sqrt(x-1)/2)/L(2), 1/(x*L(x))+(1/x+1/(2*(x-1)))/L(2), pts=(1.2, 1.7, 2, 3)); assert near(1/(2*L(2))+1/L(2), 2.1640, 5e-5)
for c in (R(1, 10), 1, 7, 200): assert c/(1+c) < L(1+c) < c
assert near(L(1.1), .0953, 5e-5) and near(1/11, .0909, 5e-5)
D(-sin(1-L(x)), cos(1-L(x))/x); Q(1/(1+x), 0, 1, L(2), .6931)
for n, v in ((10, .6688), (100, .6907), (1000, .6929)): assert near(sum(1/(n+i) for i in range(1, n+1)), v, 6e-5)
I(L(exp(4*x)+exp(-4*x))/4, (exp(4*x)-exp(-4*x))/(exp(4*x)+exp(-4*x))); D(2*sqrt(5*x)-2*L(1+sqrt(5*x)), 5/(1+sqrt(5*x)))
assert near(Integral(sqrt(1+x**3), (x, 1, 1.01)).evalf(), .0141, 1e-4) and near(1/sqrt(2), .707)
f = x**3+3*x+1; assert f.subs(x, 1) == 5 and diff(f, x).subs(x, 1) == 6 and expand((x-1)*(x**2+x+4)) == x**3+3*x-4 and diff(f, x).subs(x, 5) == 78 and near(f.subs(x, 1.01), 5.060301, 1e-9)
f = 3+x+exp(x); assert f.subs(x, 0) == 4 and (-diff(f, x, 2)/diff(f, x)**3).subs(x, 0) == -R(1, 8)
h = lambda v: nsolve(f-v, x, 0, prec=40); e = R(1, 10**6); assert near((h(4+e)-2*h(4)+h(4-e))/e**2, -.125, 1e-5)
y = symbols('y'); F = x**2-y**3-x*y; assert F.subs({x: 4, y: 2}) == 0 and (-diff(F, y)/diff(F, x)).subs({x: 4, y: 2}) == R(8, 3) and set(solve(F.subs(y, 2), x)) == {4, -2}
f = x*exp(-x**4); assert simplify(f+f.subs(x, -x)) == 0
D(exp(sin(x))+cos(exp(2*x))-2**sqrt(x), exp(sin(x))*cos(x)-2*exp(2*x)*sin(exp(2*x))-L(2)*2**sqrt(x)/(2*sqrt(x))); assert near(exp(sin(1))*cos(1)-2*exp(2)*sin(exp(2))-L(2), -12.649)
Q(3**(x**2+2*x)*(x+1), 0, 1, 13/L(3), 11.833); Q((4-x)*6**((4-x)**2), 3, 4, 5/(2*L(6)), 1.3953, 5e-5); Q(7**x+2**x, 0, 1, 6/L(7)+1/L(2), 4.526); assert near(6/L(7), 3.083) and near(1/L(2), 1.443); I(10**(x**2)/(2*L(10)), x*10**(x**2))
# 綜合測驗
D(L(exp(3*x)), Integer(3)+0*x); I(L(exp(2*x)+5)/2, exp(2*x)/(exp(2*x)+5)); f = x+L(x); assert f.subs(x, 1) == 1 and diff(f, x).subs(x, 1) == 2 and diff(1/f, x).subs(x, 1) == -2; Q(1/x, -2, -1, -L(2)); Q(1/x**2, 1, 2, R(1, 2))
print('logs_exp: 全部通過')
