"""第 5 章 5.6–5.9：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/inverse_trig_check.py
不定積分一律把頁面上的答案（含絕對值）微分回去，取樣點包含 u < 0 的那一側。arccot 用講義的值域 (0, π)。"""
import math
import mpmath as mp
from sympy import *
mp.mp.dps = 30
x, t, a, b = symbols('x t a b', real=True); X = symbols('X', positive=True); R = Rational; L = log; E_ = E
acsec = lambda u: acos(1/u); acot_ = lambda u: pi/2-atan(u); acsc_ = lambda u: asin(1/u); sec2 = lambda u: 1/cosh(u)
near = lambda u, v, e=5e-4: abs(float(u)-float(v)) < e
def num(f, c, v=x, h=R(1, 10**8)): return (N(f.subs(v, c+h), 40)-N(f.subs(v, c-h), 40))/(2*h)
PTS = (-3.1, -2.3, -1.4, -.6, -.2, .3, .8, 1.7, 2.6)
def D(f, want, pts=PTS, n=2):
    """f 是頁面上的函數，want 是頁面上的導數；每個兩邊都有定義的點都要相符，至少 n 點"""
    k = 0
    for c in map(nsimplify, pts):
        y, w = N(f.subs(x, c), 30), N(want.subs(x, c), 30)
        if not (y.is_real and w.is_real and y.is_finite and w.is_finite): continue
        assert abs(num(f, c)-w) < 1e-9*max(1, abs(w)), (f, want, c, num(f, c), w); k += 1
    assert k >= n, (f, k)
    return k
def I(ans, f, pts=PTS, n=2, both=False):
    D(ans, f, pts, n)
    if both: D(ans, f, [p for p in pts if p < 0], 2); D(ans, f, [p for p in pts if p > 0], 2)
def Lim(f, c, want, d='+-'):
    for s in d: assert limit(f, x, c, s) == want or simplify(limit(f, x, c, s)-want) == 0, (f, c, s, limit(f, x, c, s), want)
def Q(f, lo, hi, want, dec=None, tol=5e-4):
    F = lambdify(x, f, 'mpmath'); v = mp.quad(F, [mp.mpf(str(N(lo, 30))), mp.mpf(str(N(hi, 30)))]); assert abs(v-mp.mpf(str(N(want, 30)))) < 1e-9, (f, v, N(want))
    if dec is not None: assert near(want, dec, tol), (N(want), dec)
def T(f, pairs, tol=6e-5):  # 內文的數值表
    for c, v in pairs: assert near(N(f.subs(x, nsimplify(c)), 30), v, tol), (f, c, N(f.subs(x, nsimplify(c))), v)
quo = lambda f, c, h, want, tol=6e-5: near((N(f.subs(x, nsimplify(c)+h), 30)-N(f.subs(x, nsimplify(c)), 30))/h, want, tol) or (_ for _ in ()).throw(AssertionError((f, c, want)))
h4 = R(1, 10**4)
# 先備
Lim((x**2-1)/(x-1), 1, 2); assert sin(pi/6) == cos(pi/3) == R(1, 2) and tan(pi/3) == sqrt(3) and sec(pi/3) == 2 and expand((x-2)**2+3) == x**2-4*x+7; I(L(x**2+5), 2*x/(x**2+5))
# 5.6
assert limit((1-exp(-a*X))/a, a, 0) == X  # RL 電路：R → 0 得 (V/L)t
Lim((2*x**2-2)/(x+1), -1, -4); assert limit((3*x**2-1)/(2*x**2+1), x, oo) == R(3, 2); Lim((exp(2*x)-1)/(exp(x)-1), 0, 2)
f = (exp(2*x)-1)/x; Lim(f, 0, 2); T(f, ((-1, .865), (-.1, 1.813), (-.01, 1.980), (-.001, 1.998), (.001, 2.002), (.01, 2.020), (.1, 2.214), (1, 6.389)), 6e-4)
f = L(x)/x; assert limit(f, x, oo) == 0; T(f, ((10, .2303), (100, .0461), (1000, .00691)), 6e-5); assert near(L(10**6)/10**6, .0000138, 1e-7) and near(L(10**6), 13.816)
f = x**2*exp(x); assert limit(f, x, -oo) == 0; T(f, ((-5, .168), (-10, .00454)), 5e-4); assert near(400*exp(-20), 8.2e-7, 5e-9)
f = exp(-x)*sqrt(x); assert limit(f, x, oo) == 0; T(f, ((1, .368), (5, .0151), (10, .000144)), 2e-4); assert near(exp(-20)*sqrt(20), 9.2e-9, 5e-11); D(exp(-X.subs(X, x)), -exp(-x)); D(1/sqrt(x), -x**R(-3, 2)/2)
f = (1+1/x)**x; assert limit(f, x, oo) == E_; assert all(near((1+mp.mpf(1)/n)**n, v, 6e-5) for n, v in ((10, 2.5937), (100, 2.7048), (1000, 2.7169), (10**6, 2.71828)))
f = sin(x)**x; Lim(f, 0, 1, '+'); T(f, ((.1, .794), (.01, .955), (.001, .993)), 6e-4)
f = 1/L(x)-1/(x-1); Lim(f, 1, R(1, 2), '+'); T(f, ((1.1, .4921), (1.01, .4992), (1.001, .4999)), 6e-5); D((x-1)*L(x), L(x)+(x-1)/x)
assert limit(exp(x)/x, x, 0, '+') == oo and limit(exp(x)/x, x, 0, '-') == -oo and limit(x/sqrt(x**2+1), x, oo) == 1 and near((10**8+math.sin(10**8))/10**8, 1, 1e-7)
D(x/sqrt(x**2+1), 1/(x**2+1)**R(3, 2)); D(sqrt(x**2+1), x/sqrt(x**2+1))
Lim(x*L(x), 0, 0, '+'); Lim((1+x)**(1/x), 0, E_, '+'); Lim(1/x-1/sin(x), 0, 0, '+'); Lim(sin(5*x)/x, 0, 5); assert limit((2*x+cos(x))/x, x, oo) == 2; assert ((x**2+2*x)/(x+1)).subs(x, 1) == R(3, 2) and near(1e-3**1e3, 0)
# 5.7
f = atan(t/500); assert diff(f, t).subs(t, 0) == R(1, 500)
assert near(asin(.5), .524) and near(1/sin(.5), 2.086, 6e-4) and near(asin(sin(2)), pi-2, 1e-12) and near(pi-2, 1.142) and near(math.degrees(2), 115, .5) and asin(sin(pi)) == 0
assert asin(-R(1, 2)) == -pi/6 and acos(0) == pi/2 and atan(sqrt(3)) == pi/3 and sin(7*pi/6) == sin(11*pi/6) == -R(1, 2)
assert near(asin(.3), .305) and near(sin(.305), .3003, 5e-5) and near(math.degrees(math.asin(.3)), 17.46, 5e-3)
assert atan(2*2-3) == pi/4 and atan(0) == 0
D(cos(asin(x)), -x/sqrt(1-x**2)); assert cos(asin(R(3, 5))) == R(4, 5) and near(asin(.6), .6435, 5e-5) and tan(acsec(sqrt(5)/2)) == R(1, 2) and near(acsec(sqrt(5)/2), .4636, 5e-5)
IN = (-.9, -.6, -.2, .3, .7); OUT = (-3.1, -2, -1.2, 1.3, 2, 2.6)
D(asin(x), 1/sqrt(1-x**2), IN, 5); D(acos(x), -1/sqrt(1-x**2), IN, 5); D(atan(x), 1/(1+x**2), n=9); D(acot_(x), -1/(1+x**2), n=9); D(acsec(x), 1/(Abs(x)*sqrt(x**2-1)), OUT, 6); D(acsc_(x), -1/(Abs(x)*sqrt(x**2-1)), OUT, 6)
for c in OUT: assert 0 <= N(acsec(c)) <= math.pi and abs(N(acsc_(c))) <= math.pi/2
for c in PTS: assert 0 < N(acot_(c)) < math.pi and near(1/tan(N(acot_(c))), c, 1e-9)
D(asin(2*x), 2/sqrt(1-4*x**2), (-.4, -.1, .2, .4), 4); quo(asin(2*x), .2, h4, 2.1823); T(2/sqrt(1-4*x**2), ((.2, 2.1822),))
D(atan(3*x), 3/(1+9*x**2)); quo(atan(3*x), .5, h4, .9229); T(3/(1+9*x**2), ((.5, .9231),))
D(asin(sqrt(x)), 1/(2*sqrt(x-x**2)), (.1, .3, .7)); quo(asin(sqrt(x)), .3, h4, 1.0910); T(1/(2*sqrt(x-x**2)), ((.3, 1.0911),))
D(acsec(exp(2*x)), 2/sqrt(exp(4*x)-1), (.1, .5, 1.2)); quo(acsec(exp(2*x)), .5, h4, .7912); T(2/sqrt(exp(4*x)-1), ((.5, .7912),))
f = asin(x)+x*sqrt(1-x**2); D(f, 2*sqrt(1-x**2), IN, 5); quo(f, .6, h4, 1.5999); Q(sqrt(1-x**2), -1, 1, pi/2)
f = atan(x)**2; d2 = 2*(1-2*x*atan(x))/(1+x**2)**2; D(f, 2*atan(x)/(1+x**2), n=9); D(2*atan(x)/(1+x**2), d2, n=9); r = nsolve(2*x*atan(x)-1, x, .8); assert near(r, .765) and near(f.subs(x, r), .427) and near(pi**2/4, 2.467) and limit(f, x, oo) == limit(f, x, -oo) == pi**2/4
w = 2*x*atan(x)-1; s = [R(4, 5)]; [s.append(N(s[-1]-(w/diff(w, x)).subs(x, s[-1]))) for _ in range(2)]; assert near(s[1], .7658, 5e-5) and near(s[2], .7654, 5e-5) and near(d2.subs(x, .5), .687) and near(d2.subs(x, 1), -.285)
D(Abs(x), x/Abs(x)); assert acos(-R(1, 2)) == 2*pi/3 and near(atan(tan(3)), 3-pi, 1e-12) and near(tan(3), -.143) and near(3-pi, -.142); D(atan(x**2), 2*x/(1+x**4)); assert N(1/(2*sqrt(3))) == N((1/(Abs(x)*sqrt(x**2-1))).subs(x, -2)); assert simplify(sin(atan(x))-x/sqrt(1+x**2)) == 0 and simplify(cos(atan(x))-1/sqrt(1+x**2)) == 0
# 5.8
for c in IN: assert near(asin(c)+acos(c), pi/2, 1e-12)
for c in OUT: assert near(acsec(c)+acsc_(c), pi/2, 1e-12)
for A_ in (1, 2, R(5, 2)):
    S_ = [float(A_)*k for k in (-.9, -.4, .3, .8)]; O_ = [float(A_)*k for k in (-3, -1.5, 1.2, 2.5)]
    I(asin(x/A_), 1/sqrt(A_**2-x**2), S_, 4); I(atan(x/A_)/A_, 1/(A_**2+x**2), n=9); I(acsec(Abs(x)/A_)/A_, 1/(x*sqrt(x**2-A_**2)), O_, 4)
D(asin(x/2)/3, 1/(3*sqrt(4-x**2)), IN)  # 簡諧運動 t = (1/ω) arcsin(x/A)，ω = 3、A = 2
I(atan(x/3)/3, 1/(9+x**2)); I(L(9+x**2)/2, x/(9+x**2)); I(asin(x/2), 1/sqrt(4-x**2)); I(atan(3*x/sqrt(2))/(3*sqrt(2)), 1/(2+9*x**2), n=9); I(acsec(Abs(2*x)/3)/3, 1/(x*sqrt(4*x**2-9)), OUT, 4, both=True)
I(acsec(exp(x)), 1/sqrt(exp(2*x)-1)); I(atan(sqrt(exp(2*x)-1)), 1/sqrt(exp(2*x)-1)); assert near(acsec(exp(1)), atan(sqrt(exp(2)-1)), 1e-12)
I(-sqrt(4-x**2)+2*asin(x/2), (x+2)/sqrt(4-x**2)); I(atan((x-2)/sqrt(3))/sqrt(3), 1/(x**2-4*x+7), n=9)
assert expand((x+b/2)**2-(b/2)**2+a-(x**2+b*x+a)) == 0 and expand(R(9, 4)-(x-R(3, 2))**2) == 3*x-x**2; f = 1/sqrt(3*x-x**2); I(asin((2*x-3)/3), f); Q(f, R(3, 2), R(9, 4), pi/6, .524); assert f.subs(x, R(3, 2)) == R(2, 3) and near(f.subs(x, R(9, 4)), .770)
I(acsec(Abs(x)), 1/(x*sqrt(x**2-1)), OUT, 6, both=True); assert near(-1/(2*sqrt(3)), -.2887, 5e-5); I(sqrt(x**2-1), x/sqrt(x**2-1), OUT, 6); I(L(Abs(x+sqrt(x**2-1))), 1/sqrt(x**2-1), OUT, 6, both=True)
LP = (.2, .5, .8, 1.7, 2.6); I(L(Abs(L(x))), 1/(x*L(x)), LP, 5); I(L(x)**2/2, L(x)/x, LP, 5); I(x*L(x)-x, L(x), LP, 5)
TB = {exp(x): exp(x), 3**x/L(3): 3**x, -cos(x): sin(x), sin(x): cos(x), -L(Abs(cos(x))): tan(x), L(Abs(sin(x))): cot(x), L(Abs(sec(x)+tan(x))): sec(x), -L(Abs(csc(x)+cot(x))): csc(x), tan(x): sec(x)**2, -cot(x): csc(x)**2, sec(x): sec(x)*tan(x), -csc(x): csc(x)*cot(x), L(Abs(x)): 1/x}
for F, f in TB.items(): I(F, f, n=7)
I(atan(x/4)/4, 1/(16+x**2)); I(asin(3*x)/3, 1/sqrt(1-9*x**2), (-.3, -.1, .1, .3)); I(atan(x**2)/2, x/(1+x**4)); I(-sqrt(1-x**2), x/sqrt(1-x**2)); I(-1/(1+x), 1/(1+x)**2); I(asin((x-3)/3), 1/sqrt(6*x-x**2)); assert expand(9-(x-3)**2) == 6*x-x**2; I(-acos(x), 1/sqrt(1-x**2))
# 5.9
Q(sqrt(1-x**2), -1, 1, pi/2, 1.571); Q(sqrt(1+x**2), -1, 1, sqrt(2)+asinh(1), 2.296); I((x*sqrt(1+x**2)+L(x+sqrt(x**2+1)))/2, sqrt(1+x**2), n=9)
e = lambda f: simplify(f.rewrite(exp)); assert e(cosh(x)**2-sinh(x)**2) == 1 and e(1-tanh(x)**2-1/cosh(x)**2) == 0 and e(coth(x)**2-1-1/sinh(x)**2) == 0 and e(sinh(2*x)-2*sinh(x)*cosh(x)) == 0 and e(cosh(2*x)-cosh(x)**2-sinh(x)**2) == 0
for F, f in ((sinh(x), cosh(x)), (cosh(x), sinh(x)), (tanh(x), 1/cosh(x)**2), (coth(x), -1/sinh(x)**2), (1/cosh(x), -tanh(x)/cosh(x)), (1/sinh(x), -coth(x)/sinh(x))): D(F, f, n=9)
y = X*cosh(x/X); assert simplify(diff(y, x, 2)-cosh(x/X)/X) == 0 and simplify((1+diff(y, x)**2-cosh(x/X)**2).rewrite(exp)) == 0
D(sinh(x**2-3), 2*x*cosh(x**2-3)); D(L(cosh(x)), tanh(x), n=9); D(x*sinh(x)-cosh(x), x*cosh(x), n=9); f = (x-1)*cosh(x)-sinh(x); D(f, (x-1)*sinh(x), n=9)
quo(sinh(x**2-3), 2, h4, 6.173, 6e-4); assert near(4*cosh(1), 6.172); quo(L(cosh(x)), 1, h4, .7616); assert near(tanh(1), .7616, 5e-5); quo(x*sinh(x)-cosh(x), 1, h4, 1.5432); assert near(cosh(1), 1.5431, 5e-5); quo(f, 2, h4, 3.6272); assert near(sinh(2), 3.6269, 5e-5)
assert f.subs(x, 0) == -1 and f.subs(x, 1) == -sinh(1) and near(sinh(1), 1.1752, 5e-5); T(f, ((-.1, -1.0053), (.1, -1.0047), (.9, -1.1698), (1.1, -1.1688))); g = (x-1)*sinh(x); assert g.subs(x, -1) > 0 > g.subs(x, .5) and g.subs(x, 2) > 0 and limit(f, x, oo) == oo and limit(f, x, -oo) == -oo
I(sinh(2*x)**3/6, cosh(2*x)*sinh(2*x)**2, n=9); Q(cosh(2*x)*sinh(2*x)**2, 0, R(1, 2), sinh(1)**3/6, .2705); I(sin(2*x)**3/6, cos(2*x)*sin(2*x)**2, n=9); I(cosh(x)**4/4, sinh(x)*cosh(x)**3, n=9)
IS, IC, IT, IK = L(x+sqrt(x**2+1)), L(x+sqrt(x**2-1)), L((1+x)/(1-x))/2, L((x+1)/(x-1))/2; IH, IX = L((1+sqrt(1-x**2))/x), L(1/x+sqrt(1+x**2)/Abs(x))
for F, G, P in ((sinh, IS, PTS), (cosh, IC, (1.1, 2, 3)), (tanh, IT, IN), (coth, IK, OUT), (lambda u: 1/cosh(u), IH, (.1, .5, .9)), (lambda u: 1/sinh(u), IX, PTS)):
    for c in map(nsimplify, P): assert abs(N(F(G.subs(x, c)), 30)-N(c, 30)) < 1e-20, (G, c)
assert near(L(1+sqrt(2)), .8814, 5e-5) and near(L(2+sqrt(3)), 1.3170, 5e-5) and near(L(3)/2, .5493, 5e-5)
D(IS, 1/sqrt(x**2+1), n=9); D(IC, 1/sqrt(x**2-1), (1.1, 2, 3)); D(IT, 1/(1-x**2), IN, 5); D(IK, 1/(1-x**2), OUT, 6); D(IH, -1/(x*sqrt(1-x**2)), (.1, .5, .9)); D(IX, -1/(Abs(x)*sqrt(1+x**2)), n=9)
for A_ in (1, 2):
    I(L(Abs(x+sqrt(x**2+A_**2))), 1/sqrt(x**2+A_**2), n=9); I(L(Abs(x+sqrt(x**2-A_**2))), 1/sqrt(x**2-A_**2), PTS+(3.4,), 4, both=True); I(L(Abs((A_+x)/(A_-x)))/(2*A_), 1/(A_**2-x**2), n=9)
    for s in (1, -1): I(-L((A_+sqrt(A_**2+s*x**2))/Abs(x))/A_, 1/(x*sqrt(A_**2+s*x**2)), n=4, both=True)
D(L(2*x+sqrt(4*x**2+1)), 2/sqrt(4*x**2+1), n=9); quo(L(2*x+sqrt(4*x**2+1)), 1, h4, .8944); f = IT.subs(x, x**3); D(f, 3*x**2/(1-x**6), IN, 5); quo(f, .5, h4, .7621); assert near(.75/(1-1/64), .7619, 5e-5)
f = -L((2+sqrt(4-9*x**2))/Abs(3*x))/2; I(f, 1/(x*sqrt(4-9*x**2)), (-.6, -.5, -.1, .1, .5, .6), 6); quo(f, .5, h4, 1.5119); quo(f, -.5, h4, -1.5119, 2e-4); f = L(Abs((sqrt(5)+2*x)/(sqrt(5)-2*x)))/(4*sqrt(5)); I(f, 1/(5-4*x**2), n=9); quo(f, 1, h4, 1.0004); quo(f, 2, h4, -.0909)
assert cosh(L(2)).rewrite(exp) == R(5, 4) and sinh(L(2)).rewrite(exp) == R(3, 4) and sqrt(R(25, 9)-1) == R(4, 3); D(cosh(3*x), 3*sinh(3*x))
# 考古題：極限
f = (1-sqrt(x-2))/(x**2-9); Lim(f, 3, -R(1, 12)); f = (exp(x)-1)*cot(x); Lim(f, 0, 1); T(f, ((.1, 1.0482), (.01, 1.0050), (.001, 1.0005)))
f = 2*x/(x-1)-2/L(x); Lim(f, 1, 1); T(f, ((1.1, 1.0159), (1.01, 1.0017), (1.001, 1.0002))); D(2*x*L(x)-2*(x-1), 2*L(x))
f = cos(x)**(1/x**2); Lim(f, 0, exp(-R(1, 2))); T(f, ((.5, .5931), (.1, .6060), (.01, .6065), (-.1, .6060)))
f = (exp(x)+exp(-x))/(exp(x)-exp(-x)); assert limit((1+exp(-2*x))/(1-exp(-2*x)), x, oo) == 1; T(f, ((1, 1.3130), (3, 1.0050), (5, 1.0001)))
for c, v in ((2, .4567), (5, .3424), (10, .3345)): assert near(mp.quad(lambda s: mp.sqrt(1+s**4), mp.linspace(0, c, 6))/c**3, v, 5e-5)
assert limit(sqrt(1/x**4+1)/3, x, oo) == R(1, 3); g = lambda F, c: mp.quad(lambda s: (F(s)-s)*2*s, [0, c])  # t = s² 代換後的同一個積分
for c, v in ((.5, -.4599), (.1, -.4984), (.01, -.5000)): assert near(g(mp.sin, mp.mpf(str(c)))/g(mp.tan, mp.mpf(str(c))), v, 6e-5)
Lim((sin(x)-x)/(tan(x)-x), 0, -R(1, 2)); f = exp(x)-x**2; assert limit(f, x, oo) == oo; T(f, ((2, 3.39), (5, 123.4), (10, 21926.5)), .05)
f = sin(x)**(1/L(x)); Lim(cot(x)*x, 0, 1, '+'); T(f, ((.1, 2.7203), (.01, 2.7183), (.001, 2.7183)))
# 考古題：微分
f = 5**(3*x)+asin(exp(-x))+L(x)/L(3); d = 3*L(5)*5**(3*x)-exp(-x)/sqrt(1-exp(-2*x))+1/(L(3)*x); D(f, d, (.3, 1, 2)); assert near(375*L(5), 603.539) and near(exp(-1)/sqrt(1-exp(-2)), .396) and near(1/L(3), .910) and near(d.subs(x, 1), 604.05, 5e-3); quo(f, 1, R(1, 10**5), 604.07, 5e-3)
Y = Function('Y'); G = atan(x*Y(x))-asin(x+Y(x)); d = diff(G, x).subs(Derivative(Y(x), x), a).subs(Y(x), b).subs({x: 0, b: 0}); assert solve(d, a) == [-1]; assert near(nsolve(atan(b/100)-asin(R(1, 100)+b), b, -.01), -.010101, 1e-6)
for c in (.1, 1, 5, 80): assert c/(1+c*c) < math.atan(c) < c
assert near(math.atan(.1), .0997, 5e-5) and near(.1/1.01, .0990, 5e-5) and near(math.atan(5), 1.3734, 5e-5) and near(5/26, .1923, 5e-5)
# 考古題：積分
I(asin((x+2)/3), 1/sqrt(5-4*x-x**2)); assert expand(9-(x+2)**2) == 5-4*x-x**2; I(atan(sin(x)**2)/2, sin(x)*cos(x)/(1+sin(x)**4), n=9); I(atan(x/2)**2, 4*atan(x/2)/(4+x**2), n=9)
f = 1/(2*sqrt(3-x)*sqrt(x+1)); Q(f, 0, 1, pi/12, .262); assert expand((3-x)*(x+1)-4+(x-1)**2) == 0 and near(f.subs(x, 0), .289) and near(f.subs(x, 1), .25, 1e-12); I(asin(sqrt(x+1)/2), f); I(asin((x-1)/2)/2, f)
Q(cos(x)/(sin(x)*sqrt(sin(x)**2-R(1, 4))), pi/3, pi/2, 2*pi/3-2*acsec(sqrt(3)), .184); assert near(acsec(sqrt(3)), .9553, 5e-5) and near(2*pi/3-2*acsec(sqrt(3)), .1838, 5e-5)
Q(1/(1+x**2), 0, 1, pi/4, .7854)
for n, v in ((10, .7600), (100, .7829), (1000, .7851)): assert near(sum(1/(1+(i/n)**2) for i in range(1, n+1))/n, v, 6e-5)
f = 2*sqrt(exp(x)-3)-2*sqrt(3)*atan(sqrt((exp(x)-3)/3)); I(f, sqrt(exp(x)-3), (1.2, 2, 3)); quo(f, 2, R(1, 10**5), 2.0950); assert near(sqrt(exp(2)-3), 2.0950, 5e-5)
f = 1/((x-1)*sqrt(x**2-2*x)); I(acsec(Abs(x-1)), f, (-2, -1, 3, 4), 4); Q(f, 4, 5, acsec(4)-acsec(3), .0872, 5e-5); assert near(f.subs(x, 4), .118) and near(f.subs(x, 5), .065)
# 綜合測驗
Lim(atan(2*x)/x, 0, 2); I(atan(exp(x)), exp(x)/(1+exp(2*x)), n=9); assert asin(sin(5*pi/6)) == pi/6 and limit(cos(x)/x, x, 0, '+') == oo
print('inverse_trig: 全部通過')
