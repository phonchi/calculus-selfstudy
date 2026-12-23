"""第 7 章：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/applications_check.py
體積盡量用圓盤法與圓柱殼法各算一次；弧長、旋轉面另用折線、圓台加總核對。"""
import math
from sympy import *
x, y, u, m, k = symbols('x y u m k', real=True); p = symbols('p', positive=True); Q = Rational
near = lambda a, b, e=6e-4: abs(float(a)-float(b)) < e
def eq(a, b): assert simplify(a-b) == 0 or abs(N(a-b, 30)) < 1e-20, (a, b)
I = lambda f, a, b, v=x: integrate(f, (v, a, b))
def dint(f, a, b, val, v=x): eq(I(f, a, b, v), val)
def anti(F, f, v=x, pts=(Q(3, 5), Q(13, 10), Q(27, 10))): assert all(abs(N((diff(F, v)-f).subs(v, c), 25)) < 1e-18 for c in pts), (F, f)
num = lambda f, a, b, n=20000: sum(f(a+(b-a)*(q+.5)/n) for q in range(n))*(b-a)/n
P = lambda f, a, b, n: [(a+(b-a)*i/n, f(a+(b-a)*i/n)) for i in range(n+1)]
poly = lambda f, a, b, n: sum(math.dist(s, t) for s, t in zip(P(f, a, b, n), P(f, a, b, n)[1:]))
def band(f, r, a, b, n): q = P(f, a, b, n); return sum(math.pi*(r(*s)+r(*t))*math.dist(s, t) for s, t in zip(q, q[1:]))
arc = lambda f, a, b: num(lambda v: math.sqrt(1+f(v)**2), a, b)
# 先備
assert solveset(2-x**2-x, x, S.Reals) == {-2, 1}; dint(x*sqrt(1+x**2), 0, 2, (5*sqrt(5)-1)/3); dint(1/p, 1, 3, log(3), p); assert near(math.log(3), 1.099)
eq(expand((x/2-1/(2*x))**2)+1, expand((x/2+1/(2*x))**2))
# 7.1
dint(x**2+x+2, 0, 1, Q(17, 6)); dint(x**2+2, 0, 1, Q(7, 3)); dint(x**2+2-x, 0, 1, Q(11, 6)); assert near(.36+2, 2.36) and near(17/6, 2.833)                     # 例 1
g2 = lambda v: 2-v*v-v; dint(g2(x), -2, 1, Q(9, 2)); assert near(num(g2, -2, 1, 6), 4.5625, 1e-9) and near(num(g2, -2, 1, 3), 4.75, 1e-9) and Q(7, 6)+4+Q(8, 3)+2 == Q(59, 6)  # 例 2
f4, g4 = 3*x**3-x**2-10*x, -x**2+2*x; assert solveset(f4-g4, x, S.Reals) == {-2, 0, 2} and [f4.subs(x, c) for c in (-1, 1)] == [6, -8] and [g4.subs(x, c) for c in (-1, 1)] == [-3, 1]     # 例 4
dint(f4-g4, -2, 0, 12); dint(g4-f4, 0, 2, 12); dint(f4-g4, -2, 2, 0); h4 = lambda v: abs(3*v**3-12*v); assert near(num(h4, -2, 2, 4), 27, 1e-9) and near(num(h4, -2, 2, 8), 24.75, 1e-9)
dint(sin(x)-cos(x), pi/4, 5*pi/4, 2*sqrt(2)); dint(sin(x)-cos(x), 0, 2*pi, 0); eq(expand_trig(sqrt(2)*sin(x-pi/4)), sin(x)-cos(x))                                 # ee7 例 3
dint(2-y-y**2, -2, 1, Q(9, 2), y); assert near(num(lambda v: v-1+math.sqrt(3-v), -1, 2), 19/6) and near(num(lambda v: 2*math.sqrt(3-v), 2, 3), 4/3) and Q(19, 6)+Q(4, 3) == Q(9, 2)  # 例 5
dint(2*x-x**2, 0, 2, Q(4, 3)); dint(x**2+2*x, 0, 2, Q(20, 3)); dint(x-x**3, 0, 1, Q(1, 4)); dint(4-y**2, -2, 2, Q(32, 3), y)                                    # quiz
# 7.2（V1 圓盤／墊圈，V2 圓柱殼）
dint(sin(x), 0, pi, 2); assert near(math.pi*num(math.sin, 0, math.pi, 4), 6.448) and near(2*math.pi*num(lambda v: v*(math.pi-2*math.asin(v*v)), 0, 1), 2*math.pi, 2e-3) and near(math.pi**2, 9.87, 1e-2)  # 例 1
dint((1-x**2)**2, -1, 1, Q(16, 15)); dint(2*(y-1)*2*sqrt(2-y), 1, 2, Q(16, 15), y); assert near(math.pi*num(lambda v: (1-v*v)**2, -1, 1, 4), 3.362) and near(16*math.pi/15, 3.351)     # 例 2
dint(x-x**4, 0, 1, Q(3, 10)); dint(2*y*(sqrt(y)-y**2), 0, 1, Q(3, 10), y); dint((sqrt(x)-x**2)**2, 0, 1, Q(9, 70)); assert near(9*math.pi/70, .404) and near(.3*math.pi, .942)       # 例 3
eq(I(1, 0, 1, y)+I(2-y, 1, 2, y), Q(3, 2)); dint(2*x*(x**2+1), 0, 1, Q(3, 2)); dint(y-1, 1, 2, Q(1, 2), y); dint(2-y, 0, 2, 2, y)                                # 例 4 = 7.3 例 3
for K, v in ((0, Q(3, 10)), (-1, Q(29, 30))): eq(I(expand((sqrt(x)-K)**2-(x**2-K)**2), 0, 1), v)
dint(expand((1-x**2)**2-(1-sqrt(x))**2), 0, 1, Q(11, 30)); dint(2*(1-y)*(sqrt(y)-y**2), 0, 1, Q(11, 30), y)
dint(sqrt(3)/4*(2-x)**2, 0, 2, 2*sqrt(3)/3); eq(Q(1, 3)*sqrt(3)*2, 2*sqrt(3)/3); assert near(2/math.sqrt(3), 1.155) and near(num(lambda t: math.sqrt(t-t*t), 0, 1), math.pi/8)       # ee7 例 6、半圓係數
dint(x**4, 0, 2, Q(32, 5)); dint(4*(1-x**2), -1, 1, Q(16, 3)); assert 25-9 == 16                                                                                 # quiz
# 7.3
w = symbols('w'); q = symbols('q'); eq(expand((q+w/2)**2-(q-w/2)**2), 2*q*w)
dint(2*x*(x-x**3), 0, 1, Q(4, 15)); assert near(2*math.pi*num(lambda v: v*v-v**4, 0, 1, 4), .870) and near(4*math.pi/15, .838) and near(math.pi*2/(3*math.sqrt(3)), 1.209); dint(2*(x-x**3), 0, 1, Q(1, 2))   # 例 1
def rt(c, a, b):
    s = a-a**3 < c
    for _ in range(45): t = (a+b)/2; a, b = (t, b) if (t-t**3 < c) == s else (a, t)
    return (a+b)/2
top = 2/(3*math.sqrt(3)); assert near(top, .385) and near(math.pi*num(lambda c: rt(c, 1/math.sqrt(3), 1)**2-rt(c, 0, 1/math.sqrt(3))**2, 0, top, 4000), 4*math.pi/15)     # 例 1 用墊圈法
dint(2*y*exp(-y**2), 0, 1, 1-exp(-1), y); assert near(2*math.pi*num(lambda v: v*math.exp(-v*v), 0, 1, 4), 2.009) and near(math.pi*(1-1/math.e), 1.986); eq(exp(-1)+I(-log(p), exp(-1), 1, p), 1-exp(-1))  # 例 2 用圓盤法
dint(2*x**3, 0, 2, 8); dint(2*x**2, 0, 2, Q(16, 3)); eq(I(4-y, 0, 4, y), 8); dint(2*(3-x)*x**2, 0, 2, 8); eq(I((3-sqrt(y))**2-1, 0, 4, y), 8)                     # quiz
# 7.4
eq(sqrt(1+Q(16, 9))*3, 5); assert near(math.sqrt(7/3)*3, 4.58, 5e-3)                                                                                              # 例 1
f = x**3/6+1/(2*x); eq(1+diff(f, x)**2, ((x**2+1/x**2)/2)**2); dint((x**2+1/x**2)/2, Q(1, 2), 2, Q(33, 16)); eq(Q(3, 2)+f.subs(x, 2)-f.subs(x, Q(1, 2)), Q(33, 16)); F = lambda v: v**3/6+1/(2*v)   # 例 2
assert f.subs(x, Q(1, 2)) == Q(49, 48) and f.subs(x, 2) == Q(19, 12) and all(near(poly(F, .5, 2, n), v) for n, v in ((1, 1.602), (3, 2.013), (6, 2.050), (12, 2.059)))
anti(log(sec(x)+tan(x)), sec(x), pts=(Q(1, 5), Q(3, 5))); L = lambda v: math.log(math.cos(v)); assert near(arc(math.tan, 0, math.pi/4), math.log(1+math.sqrt(2))) and near(poly(L, 0, math.pi/4, 1), .858) and near(poly(L, 0, math.pi/4, 4), .880) and near(L(math.pi/4), -.347)  # ee7 例 4
dint(sqrt(1+Q(9, 4)*y), 0, 4, Q(8, 27)*(10*sqrt(10)-1), y); assert near(poly(lambda v: v**(2/3), 0, 8, 200000), 9.073) and near(math.sqrt(80), 8.944)
r1, r2, l1, l2 = symbols('r1 r2 l1 l2', positive=True); eq((r2*l2-r1*l1-(r1+r2)*(l2-l1)).subs(r1, r2*l1/l2), 0)
dint(sqrt(u), 1, 10, Q(2, 3)*(10**Q(3, 2)-1), u); c = math.pi/27*(10**1.5-1); C3 = lambda v: v**3; assert near(c, 3.563) and near(2*math.pi*num(lambda v: v**3*math.sqrt(1+9*v**4), 0, 1), c) and all(near(band(C3, lambda a, b: b, 0, 1, n), v) for n, v in ((1, 4.443), (4, 3.613), (10, 3.571)))  # 例 6
dint(2*x*sqrt(1+4*x**2), 0, sqrt(2), Q(13, 3)); dint(2*sqrt(y+Q(1, 4)), 0, 2, Q(13, 3), y); assert near(13*math.pi/3, 13.614) and all(near(band(lambda v: v*v, lambda a, b: a, 0, 2**.5, n), v, 6e-3) for n, v in ((1, 10.88), (2, 12.98), (4, 13.46)))   # 例 7
assert math.dist((0, 0), (3, 4)) == 5; eq(simplify(x*(1+1/(4*x))), x+Q(1, 4))
# 考古題
eq(I(Q(1, 2)-cos(y), pi/3, 5*pi/3, y), 2*pi/3+sqrt(3)); eq(I(cos(y)-Q(1, 2), 5*pi/3, 7*pi/3, y), sqrt(3)-pi/3); dint(Q(1, 2)-cos(y), pi/3, 7*pi/3, pi, y); assert near(math.pi/3+2*math.sqrt(3), 4.511)   # c1-2025-q2-6
s1 = I(sqrt(x)-x**2, 0, Q(1, 2)); s2 = I(1/sqrt(2)-x**2, Q(1, 2), 1/sqrt(2)); eq(s1, sqrt(2)/6-Q(1, 24)); eq(s2, Q(1, 2)-sqrt(2)/3+Q(1, 24)); eq(s1+s2, (3-sqrt(2))/6); dint(sqrt(x)-x**2, 0, 1, Q(1, 3)); assert near((3-2**.5)/6, .264)   # c1-2025-final-6
eq(I(sin(x), 0, pi/4)+I(cos(x), pi/4, pi/2), 2-sqrt(2)); eq(I(cos(x), 0, pi/4)+I(sin(x), pi/4, pi/2), sqrt(2)); assert near(num(lambda v: math.sin(v)+math.cos(v)-max(math.sin(v), math.cos(v)), 0, math.pi/2), 2-2**.5)   # c1-2024-q2-4
eq(I(3*x, 0, Q(1, 2))+I(1/p-p, Q(1, 2), 1, p), log(2)); dint(3*y/4, 0, 1, Q(3, 8), y); eq(I(1/p-p/4, 1, 2, p), log(2)-Q(3, 8))                                      # c1-2024-final-5
dint(1-(y-1)**4, 1, 2, Q(4, 5), y); dint(2*x*sqrt(x), 0, 1, Q(4, 5))                                                                                             # c1-2025-final-7a
dint(2*y*(1-(y-1)**2), 1, 2, Q(11, 6), y); dint(x+2*sqrt(x), 0, 1, Q(11, 6)); assert near(11*math.pi/6, 5.760)                                                      # c1-2025-final-7b
dint(1-x**4, 0, 1, Q(4, 5)); dint(2*y*sqrt(y), 0, 1, Q(4, 5), y); dint(2*x*(1-x**2), 0, 1, Q(1, 2)); dint(y, 0, 1, Q(1, 2), y); dint(2*x**3, 0, 1, Q(1, 2))         # c1-2024-final-6a、6b
eq(2*I(1/p, 2, 5, p), 2*log(Q(5, 2))); eq(Q(21, 25)+I(1/p-4, Q(1, 25), Q(1, 4), p), 2*log(Q(5, 2))); assert near(2*math.pi*math.log(2.5), 5.757)                     # c1-2025-q2-7
f = x**2/4-log(x)/2; eq(1+diff(f, x)**2, (x/2+1/(2*x))**2); dint(p/2+1/(2*p), 1, E, (E**2+1)/4, p); H = lambda v: v*v/4-math.log(v)/2; assert near(H(math.e), 1.347) and near(poly(H, 1, math.e, 1), 2.039) and near(poly(H, 1, math.e, 4), 2.093) and near((math.e**2+1)/4, 2.097)   # c1-2025-final-8
v8 = math.pi/324*(1332**1.5-117**1.5); G = lambda v: v**3/18; assert near(v8, 459.1, .01) and near(2*math.pi*num(lambda v: v**3/18*math.sqrt(1+v**4/36), 3, 6), v8) and near(band(G, lambda a, b: b, 3, 6, 3), 459.6, .05) and near(band(G, lambda a, b: b, 3, 6, 6), 459.2, .05)   # c1-2025-q2-8
dint(2*x*sqrt(1+x**2), 0, 2, Q(2, 3)*(5*sqrt(5)-1)); dint(2*sqrt(2*y-7), 4, 6, Q(2, 3)*(5*sqrt(5)-1), y); assert near(2*math.pi/3*(5*5**.5-1), 21.32, 5e-3)           # c1-2025-final-9
eq(1+diff(sqrt(4-x**2), x)**2, 4/(4-x**2)); assert near(8*math.pi*3**.5, 43.53, 5e-3) and near(band(lambda v: math.sqrt(4-v*v), lambda a, b: b, -3**.5, 3**.5, 2000), 8*math.pi*3**.5, 1e-2)   # c1-2024-final-8
# 綜合 quiz
dint(x**2, 0, 1, Q(1, 3)); dint(2*x*x, 0, 1, Q(2, 3))
print('applications: 全部通過')
