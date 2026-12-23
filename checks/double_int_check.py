"""double_int 頁：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/double_int_check.py"""
import math
from sympy import *
x, y, r, t, u, z = symbols('x y r t u z', real=True); a, b = symbols('a b', positive=True); N = 0; Q = Rational
def ok(c, w=''):
    global N; N += 1; assert c, w
def eq(p, q, w=''): d = simplify(p-q); ok(d == 0 or abs(float(N_(d))) < 1e-12, (w, p, q))
def N_(e): return complex(e.evalf(25)).real
def near(p, q, e, w=''): ok(abs(float(p)-float(q)) < e, (w, float(p), float(q)))
I = lambda f, *L: integrate(f, *L)
def num(f, A, B, lo, hi, n=160):
    """獨立的數值二重積分（中點法，cos 換元處理端點的根號）"""
    s = 0
    for i in range(n):
        p = math.pi*(i+.5)/n; v = A+(B-A)*(1-math.cos(p))/2; l, h = lo(v), hi(v); w = (B-A)*math.sin(p)/2*math.pi/n
        for j in range(n): q = math.pi*(j+.5)/n; s += f(v, l+(h-l)*(1-math.cos(q))/2)*(h-l)*math.sin(q)/2*math.pi/n*w
    return s
pi2 = math.pi/2
# 先備
eq(I(x*exp(x**2), (x, 0, 2)), (exp(4)-1)/2, 'qa2'); eq(I(cos(t)**2, (t, 0, pi/2)), pi/4, 'qa4'); eq(diff(x*y**2+y**3, y), 2*x*y+3*y**2, 'qa1'); ok(solveset(x**2-2*x, x, S.Reals) == {0, 2}, 'qa3')
# 14.1
eq(diff(x**2*y+sin(y), x), 2*x*y, '14.1 C(y)'); eq(I(2*x*y+3*y**2, (y, 1, x)), 2*x**3-x-1, 'e2'); eq(I(2*x*y+3*y**2, (y, 1, x), (x, 1, 2)), 5, 'e2'); eq(I(2*x*y+3*y**2, (x, y, 2)), 4*y+6*y**2-4*y**3, 'e2'); eq(I(2*x*y+3*y**2, (x, y, 2), (y, 1, 2)), 5, 'e2'); eq(I(2*x**3-2, (x, 1, 2)), Q(11, 2), 'e2 錯法')
eq(I(1, (y, z, u), (x, a, b)), (b-a)*(u-z), 'ee3')
eq(I(sin(x)-cos(x), (x, pi/4, 5*pi/4)), 2*sqrt(2), 'e4'); eq(expand_trig(sqrt(2)*sin(x-pi/4)), sin(x)-cos(x), 'e4')
eq(I(1, (x, y**2, 4), (y, 0, 2)), Q(16, 3), 'e5'); eq(I(sqrt(x), (x, 0, 4)), Q(16, 3), 'e5'); eq(I(2-sqrt(x), (x, 0, 4)), Q(8, 3), 'e5 錯法')
ok(set(solve(4*x-x**2-6+3*x)) == {1, 6}, 'e6'); eq(I(7*x-x**2-6, (x, 1, 2)), Q(13, 6), 'e6'); eq(I(4*x-x**2, (x, 2, 4)), Q(16, 3), 'e6'); eq(Q(13, 6)+Q(16, 3), Q(15, 2), 'e6'); eq(I(y/3+sqrt(4-y), (y, 0, 3)), Q(37, 6), 'e6'); eq(I(2*sqrt(4-y), (y, 3, 4)), Q(4, 3), 'e6'); eq(Q(32, 3)-Q(5, 3)-Q(3, 2), Q(15, 2), 'e6'); eq(I(7*x-x**2-6, (x, 1, 4)), Q(27, 2), 'e6 錯法'); eq(Q(27, 2)-6, Q(15, 2)); near(num(lambda v, w: 1, 0, 3, lambda v: (6-v)/3, lambda v: 2+math.sqrt(4-v)), Q(37, 6), 2e-3, 'e6')
eq(I(2*x*y, (x, 0, y)), y**3, 'quiz'); ok(set(solve(y**2-y-2)) == {-1, 2}, 'quiz')
# 14.2
f = 1-x**2/2-y**2/2; mid = lambda pts: sum(f.subs({x: p, y: q}) for p in pts for q in pts)/16
eq(mid([Q(k, 8) for k in (1, 3, 5, 7)]), Q(43, 64), 'e1'); eq(Q(43, 64)-Q(2, 3), Q(1, 192), 'e1'); eq(mid([Q(k, 4) for k in range(4)]), Q(25, 32), 'e1'); eq(mid([Q(k, 4) for k in range(1, 5)]), Q(17, 32), 'e1'); near(Q(43, 64), .672, 5e-4); near(Q(1, 192), .0052, 5e-5)
eq(I(x, (x, -1, 1), (y, 0, 1)), 0); eq(I(x*y, (y, 0, x), (x, 0, 1)), Q(1, 8), '性質6'); eq(I(x, (x, 0, 1))**2, Q(1, 4), '性質6')
eq(I(2-x-2*y, (y, 0, (2-x)/2)), (2-x)**2/4, '四面體'); eq(I((2-x)**2/4, (x, 0, 2)), Q(2, 3)); eq(I(2-x-2*y, (x, 0, 2-2*y)), 2*(1-y)**2); eq(I(2*(1-y)**2, (y, 0, 1)), Q(2, 3))
F = (x**2-y**2)/(x**2+y**2)**2; eq(diff(y/(x**2+y**2), y), F, 'Fubini 反例'); eq(I(1/(1+x**2), (x, 0, 1)), pi/4); eq(F.subs({x: y, y: x}, simultaneous=True), -F)
eq(I(f, (y, 0, 1)), Q(5, 6)-x**2/2, 'e2'); eq(I(f, (y, 0, 1), (x, 0, 1)), Q(2, 3), 'e2'); eq(I(1-x**2/2, (x, 0, 1))**2, Q(25, 36), 'e2 錯法')
eq(I(2*b**2-2*y**2, (y, -b, b)), Q(8, 3)*b**3, 'e3'); eq(Q(8, 3)/(2*sqrt(2)), 4/(3*sqrt(2)), 'e3'); C4 = I(cos(t)**4, (t, 0, pi/2)); eq(C4, 3*pi/16, 'cos4'); eq(expand_trig((3+4*cos(2*t)+cos(4*t))/8), expand(cos(t)**4), 'cos4'); eq(128/(3*sqrt(2))*C4, 4*sqrt(2)*pi, 'e3'); eq(I(pi*(4-z)/sqrt(2), (z, 0, 4)), 4*sqrt(2)*pi, 'e3'); near(4*sqrt(2)*pi, 17.77, 5e-3)
near(num(lambda v, w: 4-v*v-2*w*w, -2, 2, lambda v: -math.sqrt((4-v*v)/2), lambda v: math.sqrt((4-v*v)/2)), 4*sqrt(2)*pi, 3e-3, 'e3')
V4 = (1-exp(-1))/2; eq(I(x*exp(-x**2), (x, 0, 1)), V4, 'e4'); near(V4, .3161, 1e-4); near(sum(Q((-1)**k, factorial(k)*(2*k+2)) for k in range(5)), .3167, 1e-4, 'e4 級數'); near(exp(-1)/2, .184, 5e-4); near(num(lambda v, w: math.exp(-w*w), 0, 1, lambda v: v, lambda v: 1), V4, 1e-3, 'e4 dx dy')
eq(I(b**2-x**2, (x, -b, b)), Q(4, 3)*b**3, 'e5'); eq((1-(2*y-1)**2)/4, y-y**2, 'e5'); eq(C4/6, pi/32, 'e5'); eq(I(sin(t)**4, (t, 0, pi))/12, pi/32, 'e5 極座標'); near(num(lambda v, w: v-v*v-w*w, 0, 1, lambda v: -math.sqrt(v-v*v), lambda v: math.sqrt(v-v*v)), pi/32, 1e-4, 'e5'); near(pi/32, .098, 5e-4); eq((1-Q(1, 4))-(1-Q(1, 2)), Q(1, 4))
eq(I(x*y/2, (y, 0, 3), (x, 0, 4)), 18, 'ee6'); eq(Q(18, 12), Q(3, 2), 'ee6')
eq(I(sin(x**2)*x, (x, 0, 1)), (1-cos(1))/2, 'quiz')
for g in (x**3, x*y**2, y*cos(x)): ok(g.subs(x, -x) == -g or g.subs(y, -y) == -g, 'quiz 對稱')
P = lambda g, R, T: I(expand(g.subs({x: r*cos(t), y: r*sin(t)})*r), (r, *R), (t, *T))
ok(P(x**2*y**2, (0, 3), (0, 2*pi)) > 0, 'quiz 對稱')
# 14.3
eq(((z+u)**2-z**2)*a/2, (z+u/2)*u*a, 'ΔA'); g = 3+3*sin(t); ok([g.subs(t, k*pi/2) for k in range(4)] == [3, 6, 3, 0], 'e1c')
eq(P(x**2+y, (1, sqrt(5)), (0, 2*pi)), 6*pi, 'e2'); eq(P(x**2, (1, sqrt(5)), (0, 2*pi)), 6*pi, 'e2'); eq(I(r**2, (r, 1, sqrt(5))), (5*sqrt(5)-1)/3, 'e2'); near((5*sqrt(5)-1)/3*pi, 10.7, .05, 'e2 錯法'); near(6*pi, 18.8, .06)
V3 = 16*pi/3*(8-3*sqrt(3)); eq(2*pi*I(sqrt(u)/2, (u, 12, 16)), V3, 'e3'); near(V3, 46.98, 5e-3); near(4*pi*sqrt(12), 43.5, .05); near(16*pi, 50.3, .05); h = 4-2*sqrt(3); eq(expand(h**2*(12-h)), 128-72*sqrt(3), 'e3 球冠'); eq(8*sqrt(3)*pi+pi*(128-72*sqrt(3))/3, V3, 'e3'); near(128*pi/3, 134, .1)
eq(I(Q(9, 2)*cos(3*t)**2, (t, -pi/6, pi/6)), 3*pi/4, 'e4'); eq(I(Q(9, 2)*cos(3*t)**2, (t, 0, 2*pi)), 9*pi/2, 'e4 掃兩次'); eq(I(3*cos(3*t), (t, -pi/6, pi/6)), 2, 'e4 錯法'); near(9*pi/4, 7.07, 5e-3)
eq(I(r, (t, 0, pi/(3*r)), (r, 1, 2)), pi/3, 'ee5'); eq(pi/6*Q(3, 2), pi/4); eq(I((pi**2/(9*t**2)-1)/2, (t, pi/6, pi/3)), pi/12, 'ee5'); eq(I(pi/(3*r), (r, 1, 2)), pi*log(2)/3, 'ee5 錯法')
eq(I(exp(-r**2)*r, (r, 0, a))*2*pi, pi*(1-exp(-a**2)), '高斯'); eq(I(exp(-x**2), (x, -oo, oo)), sqrt(pi), '高斯')
eq(I(1/r, (r, 1, 2))*2*pi, 2*pi*log(2), 'quiz'); eq(I(8*cos(t)**2, (t, -pi/2, pi/2)), 4*pi, 'quiz'); eq(I(8*cos(t)**2, (t, 0, 2*pi)), 8*pi, 'quiz')
eq(I(1, (r, 1, 3))*2*pi, 4*pi, '漏 r'); eq(I(r, (r, 1, 3))*2*pi, 8*pi, '圓環'); eq(I(1, (r, 0, 2)), I(r, (r, 0, 2)), '漏 r 巧合')
# 考古題：答案、換次序或另一種算法
eq(I(2*y, (x, 0, y), (y, 0, 1)), Q(2, 3), '26q7a'); eq(I(2*y, (y, x, 1), (x, 0, 1)), Q(2, 3), '26q7a'); eq(I(2*y, (x, y, 1), (y, 0, 1)), Q(1, 3), '26q7a 錯法')
eq(I(x+y, (x, 0, y), (y, 0, 1)), Q(1, 2), '26f7a'); eq(I(x+y, (y, x, 1), (x, 0, 1)), Q(1, 2), '26f7a')
E1 = (E-1)/3; eq(I(y**2*exp(y**3), (y, 0, 1)), E1, '24q5a'); near(E1, .573, 5e-4); near(num(lambda v, w: math.exp(w**3), 0, 1, math.sqrt, lambda v: 1), E1, 1e-3, '24q5a')
s = sqrt(log(3)); eq(I(2*x*exp(x**2), (x, 0, s)), 2, '25f6a'); m = float(s); near(num(lambda v, w: math.exp(w*w), 0, 2*m, lambda v: v/2, lambda v: m), 2, 2e-3, '25f6a'); near(log(3), 1.10, 5e-3)
eq(I(log(y)/y, (y, 1, 5)), log(5)**2/2, '24f5a'); eq(I(log(5)-x, (x, 0, log(5))), log(5)**2/2, '24f5a'); near(log(5)**2/2, 1.295, 5e-4)
A6 = 3-2*sin(2)-cos(2); eq(I(y-y*cos(y), (y, 0, 2)), A6, '25q6a'); near(A6, 1.598, 5e-4); near(num(lambda v, w: math.sin(v/w), 0, 4, math.sqrt, lambda v: 2), A6, 2e-3, '25q6a')
eq(I(x, (x, 0, 3))+I(6-x, (x, 3, 6)), 9, '25f6b'); eq(I(6-2*y, (y, 0, 3)), 9, '25f6b'); eq(I(6-x, (x, 0, 6)), 18, '25f6b 錯法')
eq(I(x, (y, x**2, 2*x), (x, 0, 2)), Q(4, 3), '26q7b'); eq(I((y-y**2/4)/2, (y, 0, 4)), Q(4, 3), '26q7b'); eq(I(2*x-x**2, (x, 0, 2)), Q(4, 3), '26q7b 巧合')
eq(I(6-x-2*y, (y, 0, 2), (x, 0, 1)), 7, '26q9'); eq(I(6-x-2*y, (y, 0, 1), (x, 0, 2)), 8, '26q9 錯法')
eq(I(2+x**2*y*exp(y), (y, 0, 1), (x, -2, 2)), Q(40, 3), '26f7b')
eq(I((1-x**2)/2, (x, 0, 1)), Q(1, 3), '25f8'); eq(P(y, (0, 1), (0, pi/2)), Q(1, 3), '25f8')
eq(P(x**2+y**2, (0, 2), (0, pi/2)), 2*pi, '26f7c'); eq(P(x**2+y**2, (1, 2), (0, pi/2)), 15*pi/8, '26q7c'); near(15*pi/8, 5.89, 5e-3); eq(I(r**2, (r, 0, 2))*pi/2, 4*pi/3, '26f7c 錯法')
A = pi/4*(cos(4)-cos(9)); eq(pi/2*I(r*sin(r**2), (r, 2, 3)), A, '25f6c'); near(A, .202, 5e-4); near(cos(4), -.6536, 1e-4); near(cos(9), -.9111, 1e-4)
A = pi/2*(2*sin(2)+cos(2)-1); eq(pi/2*I(r*cos(r), (r, 0, 2)), A, '25q6b'); near(A, .632, 5e-4); near(num(lambda v, w: math.cos(math.hypot(v, w)), 0, 2, lambda v: 0, lambda v: math.sqrt(4-v*v)), A, 1e-3, '25q6b')
A = 2*log(sqrt(2)+1); near(A, 1.763, 5e-4); eq(2*(log(sec(t)+tan(t)).subs(t, pi/4)-0), A, '24q5b'); eq(diff(log(sec(t)+tan(t)), t), sec(t), '24q5b'); near(num(lambda v, w: 1/math.hypot(v, w), 1, 3, lambda v: 0, lambda v: v), A, 1e-3, '24q5b')
eq(pi/4*I(sqrt(u)/2, (u, 0, 1)), pi/12, '24f6'); near(num(lambda v, w: math.sqrt(max(0, 1-v*v-w*w)), 0, math.sqrt(.5), lambda v: v, lambda v: math.sqrt(1-v*v)), pi/12, 1e-3, '24f6'); near(pi/12, .262, 5e-4)
eq(P(y/2, (0, 2), (0, pi/2)), Q(4, 3), '26f7d'); eq(I((4-x**2)/4, (x, 0, 2)), Q(4, 3), '26f7d'); eq(P(2*y, (0, 2), (0, pi/2)), Q(16, 3), '26f7d 錯法')
eq(pi/2*I(exp(r**2)*r, (r, 0, 1)), pi*(E-1)/4, 'quiz'); eq(P(3+x, (0, 2), (0, 2*pi)), 12*pi, 'quiz'); eq(I(3+r*cos(t), (r, 0, 2), (t, 0, 2*pi)), 12*pi, 'quiz 巧合'); ok(P(3+x, (0, 3), (0, 2*pi)) != I(3+r*cos(t), (r, 0, 3), (t, 0, 2*pi)), 'quiz')
print(f'double_int_check: {N} 個 assert 全部通過')
