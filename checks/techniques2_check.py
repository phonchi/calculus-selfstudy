"""8.4–8.6、8.8：例題、考古題、quiz 正解與內文數字。 .venv/bin/python checks/techniques2_check.py
不定積分一律把頁面上的答案微分回去（在定義域內取點，30 位精度）。瑕積分每一段各自取極限，不跨過瑕點。"""
import math
from sympy import *
x, t, u, A, B, C, D = symbols('x t u A B C D', real=True); q = symbols('q', positive=True); R = Rational; ln = log; I = Integer; s3 = sqrt(3)
near = lambda a, b, e=6e-4: abs(float(a)-b) < e
def anti(name, f, F, *pts):
    for p in pts or (R(3, 10), R(7, 10), R(11, 10)):
        d = (diff(F, x)-f).subs(x, p).evalf(30); assert abs(d) < 1e-22, (name, p, d)
def defi(name, f, F, a, b, val, num=None):
    anti(name, f, F, *[a+(b-a)*R(k, 7) for k in (1, 3, 6)]); assert abs(N(F.subs(x, b)-F.subs(x, a)-val, 25)) < 1e-18, name
    assert abs(Integral(f, (x, a, b)).evalf(12)-N(val, 12)) < 1e-6, name
    if num is not None: assert near(val, num), (name, N(val), num)
def imp(name, f, F, a, b, val, num=None):
    """瑕積分的一段：上下限用單側極限；val=oo 或 -oo 代表發散"""
    lo, hi = [e.subs(q, 0) if e.has(q) else e for e in map(sympify, (a, b))]
    v = limit(F, x, hi, '-')-limit(F, x, lo, '+') if hi.is_infinite is False else limit(F, x, hi)-limit(F, x, lo, '+' if lo.is_finite else '-')
    assert v == val or simplify(v-val) == 0 or abs(N(v-val)) < 1e-12, (name, v, val)
    if num is not None: assert near(val, num), (name, N(val), num)
def same(name, f, g, *pts):
    for p in pts or (R(3, 10), R(17, 10), R(-7, 3)): assert abs((f-g).subs(x, p).evalf(30)) < 1e-22, (name, p)
# ---- 先備 ----
th = symbols('th'); assert limit(x*exp(-x), x, oo) == 0 and limit(x*ln(x), x, 0, '+') == 0; anti('sec³', sec(x)**3, sec(x)*tan(x)/2+ln(sec(x)+tan(x))/2); anti('cos²', cos(x)**2, (x+sin(x)*cos(x))/2); anti('q4', 1/(2*x+1), ln(2*x+1)/2); anti('q4', 1/(x**2+4), atan(x/2)/2)
# ---- 8.4 ----
assert sec(5*pi/6) == -2/s3 and s3*tan(5*pi/6) == -1
F = -sqrt(9-x**2)/(9*x); anti('8.4/1', 1/(x**2*sqrt(9-x**2)), F, R(1, 2), 2, -1, R(-5, 2)); w = sqrt(4*x**2+1); anti('8.4/2', 1/w, ln(w+2*x)/2, -2, R(1, 3), 3); anti('8.4/3', (x**2+1)**R(-3, 2), x/sqrt(x**2+1), -2, R(1, 3), 3)
F = sqrt(x**2-3)-s3*acos(s3/x); V4 = 1-s3*pi/6; defi('8.4/4', sqrt(x**2-3)/x, F, s3, I(2), V4, .0931); assert abs(Integral(sqrt(x**2-3)/x, (x, -2, -s3)).evalf()+N(V4)) < 1e-9 and near(2-s3, .268) and .268/2 < .1345
F = (x*sqrt(1+x**2)+ln(x+sqrt(1+x**2)))/2; L5 = (sqrt(2)+ln(1+sqrt(2)))/2; defi('ee 8.4/5', sqrt(1+x**2), F, I(0), I(1), L5, 1.148); assert near(math.sqrt(1.25), 1.118) and near(ln(1+sqrt(2)), .881)
for a in (I(2), R(3, 2)):   # 定理 8.2；第 2 條只要求 u>a
    r = sqrt(a**2-x**2); anti('8.2-1', r, (a**2*asin(x/a)+x*r)/2); r = sqrt(x**2-a**2); anti('8.2-2', r, (x*r-a**2*ln(x+r))/2, a+1, a+3); r = sqrt(x**2+a**2); anti('8.2-3', r, (x*r+a**2*ln(x+r))/2, -2, 1, 3)
anti('sec u<-a', 1/sqrt(x**2-9), ln(-(x+sqrt(x**2-9))), -4, -7)
same('配方', x**2-8*x+20, (x-4)**2+4); same('配方', 3+2*x-x**2, 4-(x-1)**2)
anti('q', x*sqrt(4-x**2), -(4-x**2)**R(3, 2)/3); anti('q', x/sqrt(x**2+9), sqrt(x**2+9)); assert simplify(sin(atan(x/2))-x/sqrt(x**2+4)) == 0 and integrate(4*cos(x)**2, (x, 0, pi/2)) == pi
# ---- 8.5 ----
e1 = 1/(x**2-5*x+6); same('8.5/1', e1, 1/(x-3)-1/(x-2)); anti('8.5/1', e1, ln(x-3)-ln(x-2), 4, 7); assert e1.subs(x, 5) == R(1, 6)
z = 2*sqrt(x**2-5*x+6); anti('8.5/1 三角', e1, 2*ln((2*x-5)/z-1/z), 4, 7)
e2 = (5*x**2+20*x+6)/(x**3+2*x**2+x); same('8.5/2', e2, 6/x-1/(x+1)+9/(x+1)**2); anti('8.5/2', e2, ln(x**6/(x+1))-9/(x+1))
e3 = (2*x**3-4*x-8)/((x**2-x)*(x**2+4)); same('8.5/3', e3, 2/x-2/(x-1)+(2*x+4)/(x**2+4)); anti('8.5/3', e3, 2*ln(x)-2*ln(x-1)+ln(x**2+4)+2*atan(x/2), 2, 3, 5); assert e3.subs(x, 3) == R(17, 39) and e3.subs(x, 2) == 0
e4 = (8*x**3+13*x)/(x**2+2)**2; same('8.5/4', e4, 8*x/(x**2+2)-3*x/(x**2+2)**2); anti('8.5/4', e4, 4*ln(x**2+2)+R(3, 2)/(x**2+2), -2, R(1, 3), 3)
same('重根', x/(x-1)**2, 1/(x-1)+1/(x-1)**2); assert simplify(x**2/(x**2-1)-(1+R(1, 2)/(x-1)-R(1, 2)/(x+1))) == 0
for a, m in ((3, 2), (2, 3)): anti('表', 5/(a*x+1)**m, R(5, a)*(a*x+1)**(1-m)/(1-m))
anti('提醒1', (x**2+1)/(x**3+3*x-4), ln(x**3+3*x-4)/3, 2, 3); same('提醒2', (x**2-x-2)/(x**3-2*x-4), (x+1)/(x**2+2*x+2)); anti('提醒2', (x**2-x-2)/(x**3-2*x-4), ln(x**2+2*x+2)/2, 1, 3); anti('提醒3', cos(x)/(sin(x)*(sin(x)-1)), ln(1-sin(x))-ln(sin(x)))
assert apart((x+4)/(x**2*(x**2+9))).subs(x, 2) == R(6, 52); anti('q', x**3/(x**2-4), x**2/2+2*ln(x**2-4), 3, 5); same('q', (3*x+5)/((x-1)*(x+3)), 2/(x-1)+1/(x+3)); anti('q', 5/(x-2)**3, -R(5, 2)/(x-2)**2, 3, 5); same('q', 1/(x*(x**2+1)), 1/x-x/(x**2+1))
# ---- 8.6 ----
def T(f, a, b, n): h = (b-a)/n; return h*((f(a)+f(b))/2+sum(f(a+i*h) for i in range(1, n)))
def S(f, a, b, n): h = (b-a)/n; return h/3*(f(a)+f(b)+sum((4 if i % 2 else 2)*f(a+i*h) for i in range(1, n)))
pi_, sn, hyp = math.pi, math.sin, lambda v: math.sqrt(1+v*v)
assert near(T(sn, 0, pi_, 4), 1.8961, 6e-5) and near(T(sn, 0, pi_, 8), 1.9742, 6e-5) and near(S(sn, 0, pi_, 4), 2.0046, 6e-5) and near(S(sn, 0, pi_, 8), 2.0003, 6e-5)
assert near(pi_*(1+2**.5)/4, T(sn, 0, pi_, 4), 1e-12) and near(pi_*(1+8**.5)/6, S(sn, 0, pi_, 4), 1e-12) and near(sn(pi_/8), .38268, 1e-5) and near(sn(3*pi_/8), .92388, 1e-5)
assert near(2-T(sn, 0, pi_, 4), .1039, 6e-5) and near(2-T(sn, 0, pi_, 8), .0258, 6e-5) and near(pi_**3/192, .1615, 6e-5) and near(pi_**3/768, .0404, 6e-5) and near(S(sn, 0, pi_, 4)-2, .00456, 1e-5) and near(S(sn, 0, pi_, 8)-2, .000269, 1e-6) and near(pi_**5/180/256, .00664, 1e-5) and near(pi_**5/180/4096, .000415, 1e-6)
assert near((4*T(sn, 0, pi_, 8)-T(sn, 0, pi_, 4))/3, S(sn, 0, pi_, 8), 1e-12); f2 = diff(sqrt(1+x**2), x, 2); assert simplify(f2-(1+x**2)**R(-3, 2)) == 0 and near(math.sqrt(100/12), 2.89, 5e-3) and near(math.sqrt(100/12/8**.5), 1.72, 5e-3)
assert near(T(hyp, 0, 1, 3), 1.1544, 6e-5) and near(L5, 1.1478, 6e-5) and near(T(hyp, 0, 1, 2), 1.1626, 6e-5) and T(hyp, 0, 1, 3)-float(L5) < .01 < T(hyp, 0, 1, 2)-float(L5) and near(T(hyp, 0, 1, 2)-float(L5), .0148, 6e-5) and near(T(hyp, 0, 1, 3)-float(L5), .0066, 6e-5)
h, al, be, ga = symbols('h al be ga'); P = al*x**2+be*x+ga; assert expand(integrate(P, (x, -h, h))-h/3*(P.subs(x, -h)+4*P.subs(x, 0)+P.subs(x, h))) == 0
assert R(8, 100)/16 == R(5, 1000) and S(lambda v: R(v)**4, I(0), I(1), 2) == R(5, 24) and S(lambda v: R(v)**3-v, I(0), I(1), 2) == -R(1, 4) == integrate(x**3-x, (x, 0, 1))
# ---- 8.8 ----
x = symbols('x', real=True); y = symbols('y', positive=True)
imp('8.8/1', 1/x, ln(x), 1, oo, oo); assert near(math.log(10), 2.303) and near(math.log(1e3), 6.908) and near(math.log(1e6), 13.816)
imp('8.8/2a', exp(-x), -exp(-x), 0, oo, I(1)); imp('8.8/2b', 1/(1+x**2), atan(x), 0, oo, pi/2, 1.5708); assert near(1-math.exp(-5), .9933, 6e-5) and near(math.atan(10), 1.4711, 6e-5) and near(math.atan(1000), 1.5698, 6e-5)
anti('8.8/3', (1-x)*exp(-x), x*exp(-x)); imp('8.8/3', 0, x*exp(-x), 1, oo, -exp(-1), -.3679); assert near(5*math.exp(-5)-1/math.e, -.3342, 6e-5) and near(10*math.exp(-10)-1/math.e, -.3674, 6e-5)
E4 = atan(exp(x)); anti('8.8/4', exp(x)/(1+exp(2*x)), E4, -1, 0, 2); assert limit(E4, x, -oo) == 0 and limit(E4, x, oo) == pi/2 and E4.subs(x, 0) == pi/4
anti('x/(1+x²)²', x/(1+x**2)**2, -1/(2*(1+x**2))); imp('右半', 0, -1/(2*(1+x**2)), 0, oo, R(1, 2)); a_, b_ = symbols('a_ b_'); assert expand(integrate(x, (x, -a_, b_))-(b_**2-a_**2)/2) == 0
F6 = R(3, 2)*y**R(2, 3); assert simplify(diff(F6, y)-y**R(-1, 3)) == 0 and limit(F6, y, 0, '+') == 0 and F6.subs(y, 1) == R(3, 2) and integrate(y**-3, (y, 1, oo)) == R(1, 2) and near(F6.subs(y, 1)-F6.subs(y, R(1, 1000)), 1.485, 1e-9) and near(F6.subs(y, 1)-F6.subs(y, R(1, 10**6)), 1.49985, 1e-9)
F7 = -1/(2*x**2); anti('8.8/7', x**-3, F7); assert limit(F7.subs(x, 2)-F7, x, 0, '+') == oo and near(F7.subs(x, 2)-F7.subs(x, R(1, 10)), 49.875) and near(F7.subs(x, 2)-F7.subs(x, R(1, 100)), 4999.875)
assert limit(F7-F7.subs(x, -1), x, 0, '-') == -oo and F7.subs(x, 2)-F7.subs(x, -1) == R(3, 8)                       # 例 8：兩段都發散；直接代得到錯的 3/8
cut = lambda s, r: R(3, 8)-1/(2*R(s)**2)+1/(2*R(r)**2); assert cut('0.01', '0.01') == R(3, 8) and near(cut('0.01', '0.005'), 15000.375) and near(cut('0.005', '0.01'), -14999.625)
F9 = 2*atan(sqrt(y)); assert simplify(diff(F9, y)-1/(sqrt(y)*(y+1))) == 0 and limit(F9, y, 0, '+') == 0 and limit(F9, y, oo) == pi and F9.subs(y, 1) == pi/2 and near(2*math.atan(100)-2*math.atan(.01), 3.1016, 6e-5)
for p in (R(11, 10), R(3, 2), I(2), I(3)): assert integrate(y**-p, (y, 1, oo)) == 1/(p-1) and limit(y**(1-p)/(1-p), y, 0, '+') == -oo
for p in (R(1, 2), R(9, 10)): assert integrate(y**-p, (y, 0, 1)) == 1/(1-p) and limit(y**(1-p)/(1-p), y, oo) == oo
assert near(math.pi*.9, 2.827) and near(math.pi*.999, 3.138) and near(2*math.pi*math.log(10), 14.47, 5e-3) and near(2*math.pi*math.log(1e3), 43.40, 5e-3) and near(2*math.pi*math.log(1e6), 86.81, 6e-3)
G = float(Integral(exp(-x**2), (x, 1, 4)).evalf()); assert near(G, .1394, 6e-5) and near(math.exp(-16)/4, 3e-8, 2e-9) and near(sqrt(pi)/2*erfc(1), .1394, 6e-5) and near(math.exp(-.25), .779) and near(math.exp(-.5), .607) and limit(exp(x-x**2), x, oo) == 0
same('ee 8.8/10', 1+(diff(sqrt(1-x**2), x))**2, 1/(1-x**2), R(1, 3), R(4, 5)); assert limit(asin(x), x, 1, '-') == pi/2 and near(math.asin(.99), 1.4293, 6e-5) and near(math.asin(.9999), 1.5567, 6e-5)
assert abs(N(integrate(1/(y-1), (y, 2, 5))-ln(4))) < 1e-12 and limit((x+2)/(x**3+5)*x**2, x, oo) == 1 and limit(ln(1+x**2)/2, x, oo) == oo and limit(ln(y), y, 0, '+') == -oo
# ---- 考古題 ----
r = sqrt(4-x**2); defi('26q1-3a', x**2*r, 2*asin(x/2)-x*(2-x**2)*r/4, I(0), I(1), pi/3-s3/4, .614); assert near((4*.25*math.sqrt(3.75)+math.sqrt(3))/6, .6114, 6e-5)
defi('26mid-1f', (4+x**2)**R(-3, 2), x/(4*sqrt(x**2+4)), I(0), I(2), sqrt(2)/8, .177)
same('24f-7', 1+diff(x**2/4-2*x, x)**2, (x**2-8*x+20)/4); u_ = x-4; F = (u_*sqrt(u_**2+4)+4*ln(u_+sqrt(u_**2+4)))/4; defi('24f-7', sqrt((x**2-8*x+20)/4), F, I(4), I(8), 2*sqrt(5)+ln(2+sqrt(5)), 5.916); assert near(math.sqrt(32), 5.657)
defi('23f-7', 4*pi*x**2/(x**2+1)**2, 4*pi*(atan(x)/2-x/(2*(x**2+1))), I(0), I(1), pi**2/2-pi, 1.793); assert integrate(2*x/(x**2+1), (x, 0, 1)) == ln(2)
rs = lambda n: sum(1/math.hypot(n, i) for i in range(1, n+1)); assert near(rs(10), .866) and near(rs(100), .880) and near(rs(10**5), float(ln(1+sqrt(2))), 1e-4)
anti('26q1-3b', exp(x)/(exp(2*x)+3*exp(x)+2), ln(exp(x)+1)-ln(exp(x)+2)); anti('26mid-1c', sec(x)**2/(tan(x)**2+3*tan(x)+2), ln((tan(x)+1)/(tan(x)+2)))
f = (3*x**2+6*x+2)/(x**2+3*x+2); defi('24f-4e', f, 3*x-ln(x+1)-2*ln(x+2), I(1), I(2), 3+ln(R(3, 8)), 2.019); assert f.subs(x, 1) == R(11, 6) and f.subs(x, 2) == R(26, 12) and near(-math.log(1.5)-2*math.log(4/3), -.981)
anti('24f-9b', (x**2+2*x)/(x**3-x**2+x-1), R(3, 2)*ln(x-1)-ln(x**2+1)/4+R(3, 2)*atan(x), 2, 3)
f = (-8*x**2-7*x+3)/((x+1)*(x+2)*(x**2+1)); F = ln(x+1)+3*ln(x+2)-2*ln(x**2+1)-atan(x); anti('23q2-7a', f, F); assert f.subs(x, 1) == -1 and f.subs(x, 0) == R(3, 2)
G7 = (x+1)*(x+2)**3/(x**2+1)**2; assert limit(G7, x, oo) == 1 and F.subs(x, 0) == 3*ln(2); val = -pi/2-ln(8); assert near(val, -3.650) and abs(Integral(f, (x, 0, oo)).evalf()-N(val)) < 1e-6
anti('24q2-8d', 1/(1+tan(x)), (ln(cos(x)+sin(x))+x)/2); same('24q2-8d', 1/((1+x)*(1+x**2)), (1/(1+x)-x/(1+x**2)+1/(1+x**2))/2)
w = sqrt(1+exp(2*x)); anti('23q2-4b', w, w+ln((w-1)/(w+1))/2, -1, 0, 1)
f = 12*x**2+6*x-1; same('23f-9', f/((x+1)**2*(4*x**2+1)), 1/(x+1)**2-2/(x+1)+8*x/(4*x**2+1)); F = -1/(x+1)-2*ln(x+1)+ln(4*x**2+1); anti('23f-9', f/((x+1)**2*(4*x**2+1)), F)
assert simplify(limit(ln((4*x**2+1)/(x+1)**2), x, oo)-F.subs(x, 1)-ln(R(16, 5))-R(1, 2)) == 0 and near(ln(3.2)+.5, 1.663); Cx = expand(A*(4*x**2+1)+B*(x+1)*(4*x**2+1)+(C*x+D)*(x+1)**2); assert Cx.coeff(x, 3) == 4*B+C
anti('23f-9b', 1/(4*x**2+1), atan(2*x)/2); anti('23f-9b', x/(4*x**2+1), ln(4*x**2+1)/8)
anti('26mid-2a', ln(x)/x**2, -(ln(x)+1)/x); assert limit((ln(x)+1)/x, x, oo) == 0 and near(1-7.908/1000, .992)
F = exp(-x)*(sin(x)-cos(x))/2; anti('23f-6c', exp(-x)*cos(x), F); assert F.subs(x, 0) == -R(1, 2) and integrate(exp(-x)*cos(x), (x, 0, oo)) == R(1, 2) and near((1-math.exp(-2*math.pi))/2, .4991, 6e-5)
F = -exp(-2*x)*(2*x**2+2*x+1)/4; anti('23q2-9', x**2*exp(-2*x), F); assert limit(F, x, oo) == 0 and F.subs(x, 0) == -R(1, 4) and near(math.pi/4, .785)
F = y*ln(y)-y; assert diff(F, y) == ln(y) and limit(F, y, 0, '+') == 0 and F.subs(y, 1) == -1 and integrate(exp(x), (x, -oo, 0)) == 1
assert limit(3*y**R(1, 3), y, 0, '+') == 0 and integrate(y**R(-2, 3), (y, 0, 1)) == 3                                  # 26mid-2b：右段 3，偶函數，左段也是 3
F = -1/(x-2); anti('24q2-8e', (x-2)**-2, F, 1, 3); assert limit(F-F.subs(x, 1), x, 2, '-') == oo and F.subs(x, 4)-F.subs(x, 1) == -R(3, 2); F = -1/x; assert limit(F.subs(x, 1)-F, x, 0, '+') == oo and F.subs(x, 1)-F.subs(x, -1) == -2
anti('23q2-8b', 1/(1+exp(x)), -ln(1+exp(-x))); assert near(math.log(1+1/math.e), .313) and near(1/math.e, .368); anti('23f-6b', 1/sqrt(x**2-R(1, 10)), ln(x+sqrt(x**2-R(1, 10))), 1, 3); assert limit(x/sqrt(x**2-R(1, 10)), x, oo) == 1
assert limit(sin(x)/x, x, 0) == 1 and near(Si(1), .946); assert integrate(y*exp(-y**2), (y, 0, oo)) == R(1, 2) and limit(ln((2-x)/(x+2))/4, x, 2, '-') == -oo
f = (1+x**2)/(1-x**2); assert simplify(1+diff(ln(1-x**2), x)**2-f**2) == 0; F = -x-ln(1-x)+ln(1+x)   # 24q2-7、23f-8 弧長
defi('24q2-7', f, F, I(0), R(1, 3), ln(2)-R(1, 3), .360); defi('23f-8', f, F, I(0), R(1, 2), ln(3)-R(1, 2), .599); assert near(math.hypot(1/3, math.log(8/9)), .354)
print('techniques2: 全部通過')
