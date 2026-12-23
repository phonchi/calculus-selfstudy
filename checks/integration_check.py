"""第 4 章：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/integration_check.py
不定積分一律把頁面的答案微分回去；和的極限用閉式和或大 n 數值核對。"""
import math
from sympy import *
x, t, u, w, C, k = symbols('x t u w C k', real=True); p = symbols('p', positive=True); n, i, j = symbols('n i j', positive=True, integer=True); Q = Rational
near = lambda a, b, e=5e-4: abs(float(a)-float(b)) < e
def anti(F, f, v=x, pts=(Q(13, 10), Q(6, 10), Q(27, 10))):
    d = diff(F, v)-f; assert simplify(d) == 0 or all(abs(complex(N(d.subs(v, c), 25))) < 1e-15 for c in pts), (F, f)
def dint(f, a, b, val, v=x): r = integrate(f, (v, a, b)); assert simplify(r-val) == 0, (f, r, val)
num = lambda f, a, b, m=20000: sum(f(a+(b-a)*(q+.5)/m) for q in range(m))*(b-a)/m
S = lambda e, lo=1, hi=n, v=i: simplify(summation(expand(e), (v, lo, hi)))
# 先備
anti(x**Q(-1, 2), -Q(1, 2)*x**Q(-3, 2)); anti((x**2+1)**3, 6*x*(x**2+1)**2); assert limit((2*n**2+3*n+1)/(6*n**2), n, oo) == Q(1, 3)
# 4.1 內文與基本法則表
for F, f in ((sin(x), cos(x)), (-cos(x), sin(x)), (tan(x), sec(x)**2), (sec(x), sec(x)*tan(x)), (-cot(x), csc(x)**2), (-csc(x), csc(x)*cot(x)), (x**8/8, x**7), (-1/x+5, 1/x**2)): anti(F, f)
anti(2*x+C, Integer(2)); anti(Q(3, 2)*x**2+C, 3*x)                                          # 4.1 例 1、2
anti(-1/(2*x**2), x**-3); anti(Q(2, 3)*p**Q(3, 2), sqrt(p), p); anti(-2*cos(x), 2*sin(x))     # 例 3
anti(x, Integer(1)); anti(x**2/2+2*x, x+2); anti(Q(3, 5)*x**5-Q(5, 3)*x**3+x**2/2, 3*x**4-5*x**2+x)   # 例 4
F5 = Q(2, 3)*p**Q(3, 2)+2*sqrt(p); anti(F5, (p+1)/sqrt(p), p); assert simplify(F5-Q(2, 3)*sqrt(p)*(p+3)) == 0  # 例 5
bad = (p**2/2+p)/(Q(2, 3)*p**Q(3, 2)); assert simplify(bad-Q(3, 4)*sqrt(p)-Q(3, 2)/sqrt(p)) == 0 and diff(bad, p).subs(p, 1) == -Q(3, 8)
anti(sec(x), sin(x)/cos(x)**2)                                                               # 例 6
anti(4*sqrt(p), 2/sqrt(p), p); anti(t**5/5+2*t**3/3+t, (t**2+1)**2, t); anti(x**2/2-3/x, (x**3+3)/x**2); anti(Q(3, 7)*p**Q(7, 3)-3*p**Q(4, 3), p**Q(1, 3)*(p-4), p)  # ee4 例 7
G = -1/p+1; anti(G, 1/p**2, p); assert G.subs(p, 1) == 0                                      # ee4 例 8
anti(-1/(3*x**3), x**-4)
for F in (sin(x)**2/2, -cos(x)**2/2, -cos(2*x)/4): anti(F, sin(x)*cos(x))
assert simplify(diff(-sin(x)*cos(x), x)-(sin(x)**2-cos(x)**2)) == 0; anti(3*t**2+2, 6*t, t); assert (3*t**2+2).subs(t, 1) == 5
# 4.2
assert sum(range(1, 7)) == 21 == sum(q+1 for q in range(6)) and sum(q*q for q in range(3, 8)) == 135 and near(sum(q**-.5 for q in range(1, 6)), 3.2317, 5e-5)  # 例 1
for e, c in ((5, 5*n), (i, n*(n+1)/2), (i**2, n*(n+1)*(2*n+1)/6), (i**3, n**2*(n+1)**2/4)): assert simplify(S(sympify(e))-c) == 0
for K in range(1, 6):                                                                         # 冪次和遞迴
    s = lambda q: S(i**q) if q else n
    assert simplify(s(K)-((n+1)**(K+1)-1-sum(binomial(K+1, r)*s(K+1-r) for r in range(2, K+2)))/(K+1)) == 0
s2 = S((i+1)/n**2); assert simplify(s2-(n+3)/(2*n)) == 0 and [s2.subs(n, q) for q in (10, 100, 1000, 10000)] == [Q(65, 100), Q(515, 1000), Q(5015, 10000), Q(50015, 100000)] and s2.subs(n, 2) == Q(5, 4)  # 例 2
for m, a, b in ((6, 2.5981, 3.4641), (12, 3, 3.2154), (96, 3.1394, 3.1427)): assert near(m/2*math.sin(2*math.pi/m), a, 6e-5) and near(m*math.tan(math.pi/m), b, 6e-5)
f = lambda v: 5-v*v; assert near(.4*sum(f(.4*q) for q in range(1, 6)), 6.48, 1e-9) and near(.4*sum(f(.4*q) for q in range(5)), 8.08, 1e-9); dint(5-x**2, 0, 2, Q(22, 3))  # 例 3
assert all(near(f(.4*q), v, 1e-9) for q, v in zip(range(1, 6), (4.84, 4.36, 3.56, 2.44, 1)))
lo, up = S((2*(i-1)/n)**2*2/n), S((2*i/n)**2*2/n); assert simplify(lo-(Q(8, 3)-4/n+Q(4, 3)/n**2)) == 0 == simplify(up-(Q(8, 3)+4/n+Q(4, 3)/n**2))      # 例 4
for m, a, b in ((4, 1.75, 3.75), (10, 2.28, 3.08), (100, 2.6268, 2.7068), (1000, 2.6627, 2.6707)): assert near(lo.subs(n, m), a, 6e-5) and near(up.subs(n, m), b, 6e-5)
assert lo.subs(n, 1) == 0 and up.subs(n, 1) == 8 and limit(lo, n, oo) == Q(8, 3) == limit(up, n, oo)
s5 = S((i/n)**3/n); assert simplify(s5-Q(1, 4)-1/(2*n)-1/(4*n**2)) == 0 and near(s5.subs(n, 10), .3025, 1e-9) and near(s5.subs(n, 10)-Q(1, 10), .2025, 1e-9) and limit(s5, n, oo) == Q(1, 4)  # 例 5
s6 = S((4-(1+i/n)**2)/n); assert limit(s6, n, oo) == Q(5, 3) and near(s6.subs(n, 10), 1.515, 1e-9); dint(4-x**2, 0, 1, Q(11, 3))                    # ee4 例 6
assert simplify(S(6*i/n**2)-3-3/n) == 0
# 4.3
sr = S(i/n*(2*i-1)/n**2); assert simplify(sr-(n+1)*(4*n-1)/(6*n**2)) == 0 and limit(sr, n, oo) == Q(2, 3)                       # √x 不等寬
r2 = S(2*(-2+3*i/n)*3/n); assert simplify(r2+3-9/n) == 0; dint(2*x, -2, 1, -3); dint(Abs(2*x), -2, 1, 5); dint(2*x, 0, 3, 9)       # 例 2
dint(Integer(4), 1, 3, 8); dint(x+2, 0, 3, Q(21, 2)); assert near(num(lambda v: math.sqrt(4-v*v), -2, 2), 2*math.pi)             # 例 3
dint(sin(x), pi, pi, 0); dint(x+2, 3, 0, -Q(21, 2)); assert (4.5+3.5+2.5)*-1 == -10.5                                              # 例 4
dint(Abs(x), -1, 1, 1); dint(x, -1, 1, 0)                                                                                           # 例 5
dint(x**2, 1, 3, Q(26, 3)); dint(x, 1, 3, 4); dint(-x**2+4*x-3, 1, 3, Q(4, 3)); assert -Q(26, 3)+16-6 == Q(4, 3) and .5*2*(.9375+.4375) == 1.375   # 例 6
v = num(lambda q: math.sqrt(1+q**4), 0, 1); assert 1 <= v <= 1.415
dint(sin(x), 0, 2*pi, 0); assert near(num(lambda q: abs(math.sin(q)), 0, 2*math.pi), 4); dint(x**2, 0, 1, Q(1, 3)); assert 2*(10-4)*-1 == -12
m = 20000; assert near(sum(3/m*math.sqrt(1+3*q/m) for q in range(1, m+1)), N(integrate(sqrt(1+x), (x, 0, 3)))) and integrate(sqrt(x), (x, 1, 4)) == Q(14, 3)
# 4.4
dint(x**3, 1, 3, 20); dint(x**2-3, 1, 2, -Q(2, 3)); dint(3*sqrt(p), 1, 4, 14, p); dint(sec(x)**2, 0, pi/4, 1); assert Q(8, 3)-6-Q(1, 3)-3 == -Q(20, 3)   # 例 1
dint(1-2*x, 0, Q(1, 2), Q(1, 4)); dint(2*x-1, Q(1, 2), 2, Q(9, 4)); dint(Abs(2*x-1), 0, 2, Q(5, 2)); dint(2*x-1, 0, 2, 2)              # 例 2
q3 = 2*x**2-3*x+2; dint(q3, 0, 2, Q(10, 3)); assert discriminant(q3, x) == -7 and sum(q3.subs(x, c) for c in (.25, .75, 1.25, 1.75))*.5 == 3.25          # 例 3
f4 = 3*x**2-2*x; dint(f4, 1, 4, 48); assert f4.subs(x, Q(8, 3)) == 16 and set(solve(f4-16, x)) == {Q(8, 3), -2} and (f4.subs(x, 1)+f4.subs(x, 4))/2 == Q(41, 2)  # 例 4
F6 = integrate(cos(t), (t, 0, x)); assert [F6.subs(x, c) for c in (0, pi/6, pi/4, pi/3, pi/2)] == [0, Q(1, 2), sqrt(2)/2, sqrt(3)/2, 1] and near(math.cos(math.pi/12)*math.pi/6, .506)  # 例 6
FT = lambda f, a, b: simplify(diff(Integral(f, (t, a, b)), x).doit())
assert simplify(FT(sqrt(t**2+1), 0, x)-sqrt(x**2+1)) == 0 and near(math.sqrt(1.005**2+1), 1.41775, 1e-5)                                             # 例 7
assert simplify(FT(cos(t), pi/2, x**3)-3*x**2*cos(x**3)) == 0; anti(sin(x**3)-1, 3*x**2*cos(x**3))                                                     # 例 8
assert simplify(diff(x*integrate(cos(t), (t, 0, x)), x)-sin(x)-x*cos(x)) == 0
dint(180+3*t, 0, 20, 4200, t)                                                                                                                       # ee4 例 9
V = t**3-10*t**2+29*t-20; s = lambda c: integrate(V, t).subs(t, c); assert factor(V) == (t-1)*(t-4)*(t-5) and (s(5), s(1), s(4)) == (Q(25, 12), -Q(103, 12), Q(8, 3))   # ee4 例 10
assert s(5)-s(1) == Q(32, 3) and s(4)-s(1) == Q(45, 4) and s(5)-s(4) == -Q(7, 12) and Q(45, 4)+Q(7, 12) == Q(71, 6) and V.subs(t, 2) == 6 and V.subs(t, 4.5) < 0
assert simplify(FT(sqrt(1+t**3), 2, x**2)-2*x*sqrt(1+x**6)) == 0 and simplify(FT(cos(t**2), x, 3)+cos(x**2)) == 0; dint(x**2, 0, 3, 9); assert integrate(1/x**2, (x, -1, 1)) == oo
# 4.5
anti((x**2+1)**3/3, (x**2+1)**2*2*x); anti(x**5/5+2*x**3/3+x, (x**2+1)**2); anti(sin(5*x), 5*cos(5*x)); anti(sin(5*x)/5, cos(5*x))                    # 例 1、2
anti((x**2+1)**3/6, x*(x**2+1)**2); assert expand((x**2+1)**3/6-(x**6/6+x**4/2+x**2/2)) == Q(1, 6)                                                     # 例 3
anti(Q(1, 3)*(2*x-1)**Q(3, 2), sqrt(2*x-1)); anti((2*x-1)**Q(5, 2)/10+(2*x-1)**Q(3, 2)/6, x*sqrt(2*x-1)); anti(sin(3*x)**3/9, sin(3*x)**2*cos(3*x))      # 例 4、ee4 例 5、例 6
for F, f in (((3*x-1)**5/5, 3*(3*x-1)**4), ((x**2+x)**2/2, (2*x+1)*(x**2+x)), (Q(2, 3)*(x**3-2)**Q(3, 2), 3*x**2*sqrt(x**3-2)), (-1/(1-2*x**2), -4*x/(1-2*x**2)**2), (-cos(x)**3/3, cos(x)**2*sin(x))): anti(F, f)  # 例 7
dint(x*(x**2+1)**3, 0, 1, Q(15, 8)); dint(u**3/2, 1, 2, Q(15, 8), u); dint(u**3/2, 0, 1, Q(1, 8), u); assert Q(1, 8)+Q(3, 6)+Q(3, 4)+Q(1, 2) == Q(15, 8)       # 例 8
dint((u**2+1)/2, 1, 3, Q(16, 3), u); assert near(num(lambda v: v/math.sqrt(2*v-1), 1, 5), 16/3) and Q(1, 4)*(24-Q(8, 3)) == Q(16, 3)                          # 例 9
f10 = sin(x)**3*cos(x)+sin(x)*cos(x); dint(f10, -pi/2, pi/2, 0); dint(f10, 0, pi/2, Q(3, 4)); dint(u**3+u, 0, 1, Q(3, 4), u); assert simplify(f10.subs(x, -x)+f10) == 0   # 例 10
anti(Q(2, 9)*(x**3+1)**Q(3, 2), x**2*sqrt(x**3+1)); assert near(num(lambda v: v*math.cos(v*v), 0, 3, 200000), math.sin(9)/2, 1e-5); dint(x**5-3*x**2+x, -2, 2, -16); anti((3*x+2)**6/18, (3*x+2)**5)
# 考古題
anti(2*t-cot(t), 3+cot(t)**2, t)                                                              # c1-2024-q1-8a
anti(Q(9, 2)*p**Q(2, 3)+p**3/3+2*p, 3*p**-Q(1, 3)+p**2+2, p)                                   # c1-2024-mid-10a
anti(Q(3, 2)*x**2+3/x**2+5*sec(x), 3*x-6/x**3+5*sec(x)*tan(x))                                 # c1-2023-mid-7a
assert near(num(lambda v: 5-abs(v-5), 0, 5), 12.5); dint(10-x, 0, 5, Q(75, 2))                  # c1-2025-q2-2c
assert near(num(lambda v: math.sqrt(9-v*v), -3, 0), 9*math.pi/4)                                # c1-2025-final-2c
assert limit(2*S(i)/n**2, n, oo) == 1                                                          # c1-2024-q1-8c
R = lambda m: sum(math.sqrt(max(0, 1-(q/m)**2)) for q in range(1, m+1))/m; assert near(R(4), .624) and near(R(200000), math.pi/4, 1e-4)      # c1-2024-mid-10b
assert limit(simplify(32/n**5*summation(i**4, (i, 1, 2*n))), n, oo) == Q(1024, 5) and Q(4**5, 5) == Q(1024, 5)                               # c1-2023-mid-7c
H = lambda m: sum(1/math.sqrt(m+q) for q in range(1, m+1))/math.sqrt(m); assert near(H(2), .762) and near(H(200000), 2*math.sqrt(2)-2, 1e-4)  # c1-2023-q1-7c
e5 = 2-sqrt(3)-1/sqrt(3); anti(sec(x)-tan(x), sec(x)*(tan(x)-sec(x))); assert simplify((sec(x)-tan(x)).subs(x, pi/3)-(sec(x)-tan(x)).subs(x, pi/6)-e5) == 0 and simplify(e5-2+4/sqrt(3)) == 0 and near(e5, -.309) and near(math.sqrt(2)*(1-math.sqrt(2))*math.pi/6, -.307)  # c1-2025-final-5b
assert -2-1 == -3 and -4-3 == -7                                                               # c1-2024-final-2
d8 = 2*x*sqrt(1+x**4)-sqrt(1+x**2); assert simplify(FT(sqrt(1+t**2), x, x**2)-d8) == 0 and simplify(d8.subs(x, 1)-sqrt(2)) == 0 and near(math.sqrt(1+1.01505**2)*.0101/.01, 1.439)   # c1-2023-mid-8
for m in (1, 2, 5): g = sum(q*cos(q*x) for q in range(1, m+1)); G8 = integrate(g, x); assert G8.subs(x, 0) == 0 == G8.subs(x, pi) and expand(G8-sum(sin(q*x) for q in range(1, m+1))) == 0   # c1-2023-q1-8
h2 = cos(x)+2*cos(2*x); assert h2.subs(x, 0) == 3 and h2.subs(x, pi/2) == -2
fa = sin(x)**3/(2+cos(x)); assert simplify(fa.subs(x, -x)+fa) == 0 and near(fa.subs(x, 1), .2345, 1e-4)                                         # c1-2025-final-2a
fb = t**3+t**6*tan(t); assert simplify(fb.subs(t, -t)+fb) == 0 and near(fb.subs(t, .5), .1335, 1e-4)                                             # c1-2023-q1-7b
anti(-cos(sin(x)), cos(x)*sin(sin(x)))                                                         # c1-2024-final-4a
dint(2*sqrt(u), 0, Q(1, 2), sqrt(2)/3, u); assert near(num(lambda v: math.sqrt(1-math.sqrt(v))/math.sqrt(v), .25, 1), math.sqrt(2)/3)             # c1-2023-q1-9
dint(sqrt(u), 0, 2, 4*sqrt(2)/3, u); assert near(num(lambda v: math.sqrt(1+math.tan(v))/math.cos(v)**2+v**3*math.sin(v)**2, -math.pi/4, math.pi/4), 4*math.sqrt(2)/3)   # c1-2023-mid-9
# 綜合 quiz
dint(x**2, -1, 1, Q(2, 3)); dint(sin(x), 0, pi, 2); dint(Abs(t-2), 0, 4, 4, t); dint(t-2, 0, 4, 0, t); assert near(num(lambda v: v*math.sqrt(4-v*v), -2, 2), 0)
P = integrate(t**2-4, (t, 0, x)); assert diff(P, x, 2).subs(x, 2) > 0 and diff(P, x).subs(x, 2) == 0 and P.subs(x, 2*sqrt(3)) == 0
print('integration: 全部通過')
