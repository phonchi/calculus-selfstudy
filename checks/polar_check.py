"""polar 頁：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/polar_check.py"""
import math
from sympy import *
t, x, y, u, m = symbols('t x y u m', real=True); a = symbols('a', positive=True); N = 0; Q = Rational; q3 = sqrt(3)
def ok(c, w=''):
    global N; N += 1; assert c, w
val = lambda e: complex(sympify(e).evalf(25))
def eq(p, q, w=''):
    d = simplify(sympify(p)-q); ok(d == 0 or (not d.free_symbols and abs(val(d)) < 1e-12) or (d.free_symbols and all(abs(val(d.subs({s: v for s in d.free_symbols}))) < 1e-10 for v in (Q(3, 7), Q(9, 8)))), (w, p, q))
def near(p, q, e, w=''): ok(abs(val(p).real-float(q)) < e, (w, val(p), float(q)))
I = lambda f, *L: integrate(f, *L); D = diff
def num(f, A, B, n=4000):
    f = lambdify(t, f, 'math'); h = (B-A)/n; return sum(f(A+(i+.5)*h) for i in range(n))*h
S1 = lambda X, Y, v=t: D(Y, v)/D(X, v)                              # 斜率
S2 = lambda X, Y, v=t: D(S1(X, Y, v), v)/D(X, v)                    # 二階導數
sp = lambda X, Y: sqrt(D(X, t)**2+D(Y, t)**2); ar = lambda r, A, B: I(expand(r**2), (t, A, B))/2; pi_ = math.pi
# 先備
eq((1-cos(t)), 2*sin(t/2)**2, 'qa2'); eq(I(cos(t)**2, (t, 0, 2*pi)), pi, 'qa3')
# 10.2
k = 14.7*math.sqrt(2); near(k*k, 432.18, 1e-9, '拋射體'); near(4.9/432.18, 1/88.2, 1e-9); near(k, 20.8, .02); near(k-4.9, 15.9, .02); near(k*3*2**.5-4.9*18, 0, 1e-9); near(k*3*2**.5, 88.2, 1e-9); near(29.4*math.cos(pi_/4), k, 1e-9)
ok([(v**2-4, Q(v, 2)) for v in range(-2, 4)] == [(0, -1), (-3, -Q(1, 2)), (-4, 0), (-3, Q(1, 2)), (0, 1), (5, Q(3, 2))], 'e1'); eq(4*(t/2)**2-4, t**2-4, 'e1'); ok((4**2-4, 2) == (12, 2))
eq(1-1/(t+1), t/(t+1), 'e2'); ok([(1/sqrt(v+1), v/(v+1)) for v in (Integer(0), Integer(3), -Q(3, 4))] == [(1, 0), (Q(1, 2), Q(3, 4)), (2, -3)], 'e2')
eq((3*cos(t))**2/9+(4*sin(t))**2/16, 1, 'e3'); near(math.degrees(math.atan(4/3)), 53, .2, 'e3'); eq(D(1-x**2, x).subs(x, -m/2), m, 'e4'); eq((1-x**2).subs(x, -m/2), 1-m**2/4, 'e4')
cx, cy = t-sin(t), 1-cos(t); ok([(cx.subs(t, v), cy.subs(t, v)) for v in (0, pi, 2*pi)] == [(0, 0), (pi, 2), (2*pi, 0)], 'e5'); ok(D(cx, t).subs(t, 2*pi) == 0 == D(cy, t).subs(t, 2*pi), '尖點')
rp = Matrix([[cos(t), sin(t)], [-sin(t), cos(t)]])*Matrix([0, -1]); eq(t+rp[0], cx, 'e5 向量'); eq(1+rp[1], cy, 'e5 向量')
# 10.3
eq(S1(24*sqrt(2)*t, -16*t**2+24*sqrt(2)*t), 1-2*sqrt(2)/3*t, '拋射體'); near(1-2*sqrt(2)/3, .057, 5e-4); near(atan(1-2*sqrt(2)/3)*180/pi, 3.3, .05)
eq(S1(sin(t), cos(t)), -tan(t), 'e1'); eq(S2(sin(t), cos(t)), -sec(t)**3, '二階'); eq(D(-sec(t)**3, t)/cos(t), -3*sec(t)**4*tan(t), '三階')
p = symbols('p', positive=True); X, Y = sqrt(p), (p**2-4)/4; eq(S1(X, Y, p), p**Q(3, 2), 'e2'); eq(S2(X, Y, p), 3*p, 'e2'); ok(S1(X, Y, p).subs(p, 4) == 8 and simplify(S2(X, Y, p)).subs(p, 4) == 12, 'e2'); eq((D(Y, p, 2)/D(X, p, 2)).subs(p, 4), -16, 'e2 錯法'); eq(D(p**Q(3, 2), p).subs(p, 4), 3, 'e2 錯法')
eq(D((x**4-4)/4, x).subs(x, 2), 8); eq(D((x**4-4)/4, x, 2).subs(x, 2), 12)
X, Y = 2*t-pi*sin(t), 2-pi*cos(t); ok(all(X.subs(t, v) == 0 and Y.subs(t, v) == 2 for v in (pi/2, -pi/2)), 'e3'); eq(X.subs(t, 3*pi/2), 4*pi); eq(S1(X, Y).subs(t, pi/2), pi/2, 'e3'); eq(S1(X, Y).subs(t, -pi/2), -pi/2, 'e3')
eq(S1(cx, cy), cot(t/2), '擺線'); eq(S1(t**2, t**3), 3*t/2)
X, Y = 5*cos(t)-cos(5*t), 5*sin(t)-sin(5*t); eq(expand(D(X, t)**2+D(Y, t)**2), 100*sin(2*t)**2, 'e4'); eq(4*I(10*sin(2*t), (t, 0, pi/2)), 40, 'e4'); near(num(sp(X, Y), 0, 2*pi_), 40, 1e-4, 'e4'); near(12*pi, 37.7, .01); near(8*pi, 25.1, .04); near(pi/24*(8*10*sin(pi/4)+20), 10.02, .01, 'e4 辛普森'); eq(I(10*sin(2*t), (t, 0, 2*pi)), 0, 'e4 錯法')
eq(2*pi*I(9*sin(t), (t, 0, pi/3)), 9*pi, 'e5'); eq(2*pi*3*Q(3, 2), 9*pi); near(9*pi, 28.3, .05); eq(2*pi*I(9*cos(t), (t, 0, pi/3)), 9*q3*pi, 'e5 錯法')
eq(I(expand(cy*D(cx, t)), (t, 0, 2*pi)), 3*pi, 'p38'); eq(I(4*sin(t)*-3*sin(t), (t, 0, pi)), -6*pi, 'p38')
ok(set(solve(3*t**2-3)) == {-1, 1}, 'quiz'); near(num(sp(cos(2*t), sin(2*t)), 0, 2*pi_), 4*pi_, 1e-9, 'quiz')
# 10.4
P = lambda r, v: (simplify(r*cos(v)), simplify(r*sin(v))); ok(P(2, pi) == (-2, 0) and P(q3, pi/6) == (Q(3, 2), q3/2), 'e1'); ok(P(-2, pi/3) == P(2, 4*pi/3)); ok(P(3, -pi/6) == P(3, 11*pi/6))
ok(all(P(r, v) == (-1, 1) for r, v in ((sqrt(2), 3*pi/4), (sqrt(2), -5*pi/4), (-sqrt(2), 7*pi/4), (-sqrt(2), -pi/4))), 'e2'); ok(P(sqrt(2), -pi/4) == (1, -1))
eq(sec(t)*cos(t), 1, 'e3'); r = 2*cos(3*t); ok(P(r.subs(t, pi/3), pi/3) == (-1, -q3), 'e4'); eq(expand_trig(r.subs(t, t+pi)+r), 0, 'e4'); ok([D(r, t).subs(t, v) for v in (pi/6, pi/2, 5*pi/6)] == [-6, 6, -6], '10.12')
xy = lambda r: (r*cos(t), r*sin(t)); X, Y = xy(sin(t)); eq(D(X, t), cos(2*t), 'ee5'); eq(D(Y, t), sin(2*t), 'ee5'); ok((X.subs(t, pi/4), Y.subs(t, pi/4)) == (Q(1, 2), Q(1, 2))); eq(X**2+(Y-Q(1, 2))**2, Q(1, 4), 'ee5')
X, Y = xy(2*(1-cos(t))); eq(D(Y, t), -2*(2*cos(t)+1)*(cos(t)-1), 'e6'); eq(D(X, t), 2*sin(t)*(2*cos(t)-1), 'e6'); eq(S1(X, Y), tan(3*t/2), 'e6 尖點'); near(Y.subs(t, 2), 2.575, 5e-4); near(Y.subs(t, Q(11, 5)), 2.569, 5e-4); near(Y.subs(t, 2*pi/3), 2.598, 5e-4)
F = Function('F')(t); X, Y = xy(F); ok(simplify(D(X, t)**2+D(Y, t)**2-F**2-D(F, t)**2) == 0, '10.14')
ok(simplify(D(Y, t)-(F*cos(t)+D(F, t)*sin(t))) == 0 and simplify(D(X, t)-(-F*sin(t)+D(F, t)*cos(t))) == 0, '10.11')
b = P(2, pi/6); ok(P(2, 13*pi/6) == b == P(-2, 7*pi/6) == P(-2, -5*pi/6) and P(-2, 13*pi/6) != b, 'quiz'); ok(P(2, 7*pi/6) == (-q3, -1), 'quiz'); eq(S1(*xy(t)).subs(t, pi), pi, 'quiz')
# 10.5
eq(ar(3*cos(3*t), -pi/6, pi/6), 3*pi/4, 'e1'); eq(ar(3*cos(3*t), 0, pi/3), 3*pi/4, 'e1 錯法'); eq(ar(3*cos(3*t), 0, 2*pi), 9*pi/2, 'e1 錯法')
l = 1-2*sin(t); eq(ar(l, pi/6, 5*pi/6), pi-3*q3/2, 'e2'); eq(ar(l, 5*pi/6, 13*pi/6), 2*pi+3*q3/2, 'e2'); eq(ar(l, 0, 2*pi), 3*pi, 'e2'); near(pi+3*q3, 8.34, 5e-3); near(pi-3*q3/2, .54, 5e-3); near(2*pi+3*q3/2, 8.88, 5e-3)
ok(solveset(1-2*cos(t)+1, t, Interval.Ropen(0, 2*pi)) == {0}, '交點')
c, h = -6*cos(t), 2-2*cos(t); eq(ar(c, pi/2, 2*pi/3), 3*pi/2-9*q3/4, 'e3'); eq(ar(h, 2*pi/3, pi), pi+9*q3/4, 'e3'); eq(2*(ar(c, pi/2, 2*pi/3)+ar(h, 2*pi/3, pi)), 5*pi, 'e3'); eq(ar(h, 0, 2*pi), 6*pi); eq(ar(h, 0, 2*pi/3), 2*pi-9*q3/4); eq(ar(c, 0, pi/2), 9*pi/2, 'e3 錯法'); near(c.subs(t, 5*pi/9), 1.04, 5e-3); near(h.subs(t, 5*pi/9), 2.35, 5e-3)
eq(expand(h**2+D(h, t)**2), 16*sin(t/2)**2, 'e4'); eq(I(4*sin(t/2), (t, 0, 2*pi)), 16, 'e4'); near(num(sp(*xy(h)), 0, 2*pi_), 16, 1e-4); near(pi/6*(16*sqrt(2)+8), 16.04, 5e-3); near(2*(4.5+3*q3), 19.4, .05); eq(I(h, (t, 0, 2*pi)), 4*pi, 'e4 錯法')
eq(2*pi*I(cos(t)**2, (t, 0, pi)), pi**2, 'e5'); eq(2*pi*I(cos(t)**2, (t, 0, 2*pi)), 2*pi**2, 'e5 錯法')
near(num(sqrt(cos(t)**2+sin(t)**2), 0, 2*pi_), 2*pi_, 1e-9)
# 考古題
eq((2*sqrt(p)-1+1)**2, 4*(p+2-2), '26m4a'); ok((-5+1)**2 == 4*(6-2) and solveset(2*sqrt(p)+4, p, S.Reals) == S.EmptySet, '26m4a')
eq((sqrt(p)+1-1)**2-3, p-3, '25m8'); ok((4-1)**2-3 == 6)
eq(S1(cx, cy), sin(t)/(1-cos(t)), '26q7a'); X, Y = 3+cos(t), 2+4*sin(t); eq(S1(X, Y), -4*cot(t), '25m10'); eq(S2(X, Y), -4*csc(t)**3, '25m10'); eq(S1(X, Y).subs(t, pi/6), -4*q3); eq(S2(X, Y).subs(t, pi/6), -32); f = 2+4*sqrt(1-u**2); eq(D(f, u).subs(u, q3/2), -4*q3); eq(D(f, u, 2).subs(u, q3/2), -32)
X, Y = exp(t)*cos(t), exp(t)*sin(t); eq(D(X, t)**2+D(Y, t)**2, 2*exp(2*t), '26q7b'); L = sqrt(2)*(exp(pi)-1); near(L, 31.3, .05); near(num(sp(X, Y), 0, pi_), L, 1e-4); near(exp(pi)+1, 24.1, .05)
L = (37**Q(3, 2)-1)/54; near(num(sp(t**2+1, 4*t**3+3), 0, 1), L, 1e-6, '25q6'); near(L, 4.149, 5e-4); near(sqrt(17), 4.123, 5e-4); eq(I(2*t+12*t**2, (t, 0, 1)), 5)
L = pi*(5*sqrt(5)-8)/9; near(2*pi_*num(t**3/3*sqrt(t**4+4), 0, 1), L, 1e-6, '26m4b'); near(L, 1.11, 5e-3); near(pi/3, 1.05, 5e-3); near(sqrt(5)*pi/6, 1.17, 5e-3); eq(10*pi*I(3*t+1, (t, 0, 2)), 80*pi, '25m9')
eq(expand_trig(cos(2*t)), cos(t)**2-sin(t)**2, '26q8a'); eq(Q(3, 8)-Q(1, 8), Q(1, 4)); r = 2*cos(t)+2*sin(t); X, Y = xy(r); eq((X-1)**2+(Y-1)**2, 2, '26m5a'); X, Y = xy(2+cos(t)); eq(S1(X, Y).subs(t, pi/3), -q3/9, '26m5b'); eq(D(X, t).subs(t, pi/3), -3*q3/2); eq(D(Y, t).subs(t, pi/3), Q(1, 2)); near(-q3/9, -.192, 5e-4)
A = 4*pi/3+2*q3; eq(ar(4*cos(t), -pi/3, pi/3)-ar(Integer(2), -pi/3, pi/3), A, '26q8c'); near(A, 7.65, 5e-3); eq(ar(4*cos(t)-2, -pi/3, pi/3), 4*pi-6*q3, '26q8c 錯法'); near(4*pi-6*q3, 2.17, 5e-3); eq(8*pi/3-2*q3, 2*4*pi/3-Q(1, 2)*2*sqrt(16-4), '透鏡形')
eq(ar(1+cos(t), 0, 2*pi), 3*pi/2, '25q7'); eq(ar(cos(t), 0, pi), pi/4); eq(I(1+2*cos(t), (t, 0, pi/2))/2, pi/4+1); eq(ar(1+cos(t), pi/2, pi), 3*pi/8-1); eq(3*pi/2-pi/4, 5*pi/4); eq(ar(1+cos(t), 0, 2*pi)-ar(cos(t), 0, 2*pi), pi, '25q7 錯法')
eq(ar(3*sin(t), pi/6, 5*pi/6)-ar(1+sin(t), pi/6, 5*pi/6), pi, '24q6'); near(9*pi/4, 7.07, 5e-3)
eq(ar(sin(t), 0, pi/2)+ar(1+cos(t), pi/2, pi), (pi-2)/2, '24m6'); near((pi-2)/2, .571, 5e-4); near(pi/8, .393, 5e-4); near(pi/4, .785, 5e-4); near(ar(1+cos(t), 0, pi/2), 2.18, 5e-3, '24m6 錯法'); near(1+cos(3*pi/4), .29, 5e-3)
r = 8*(1+cos(t)); eq(expand(r**2+D(r, t)**2), 256*cos(t/2)**2, '25m11'); eq(2*I(16*cos(t/2), (t, 0, pi)), 64); eq(ar(r, 0, 2*pi), 96*pi); near(96*pi, 302, .5); eq(I(16*cos(t/2), (t, 0, 2*pi)), 0, '25m11 錯法')
r = 2*(1+sin(t)); eq(r**2+D(r, t)**2, 8*(1+sin(t)), '24q7'); near(2*pi_*num(r*cos(t)*sqrt(8*(1+sin(t))), -pi_/2, pi_/2), 128*pi/5, 1e-4, '24q7'); near(128*pi/5, 80.4, .05); eq(2*pi*I(32*sin(u/2)*cos(u/2)**4, (u, 0, pi)), 128*pi/5)
G = exp(2*a*t)*(sin(t)+2*a*cos(t))/(4*a**2+1); eq(D(G, t), exp(2*a*t)*cos(t), '24m7'); eq(G.subs(t, pi/2)-G.subs(t, 0), (exp(pi*a)-2*a)/(4*a**2+1), '24m7')
# 測驗其餘各題的正解（題號同頁面）
W = Interval(0, 2*pi); ev = lambda e, v: simplify(e.subs(t, v))
ok((ev(sin(t), 0), ev(cos(t), 0)) == (0, 1) and (ev(D(sin(t), t), 0), ev(D(cos(t), t), 0)) == (1, 0), 'Q1 順時針')
eq(exp(t)**2, exp(2*t), 'Q2'); ok(exp(t).is_positive, 'Q2'); ok(imageset(Lambda(t, cos(t)), W) == Interval(-1, 1) or (minimum(cos(t), t, W), maximum(cos(t), t, W)) == (-1, 1), 'Q3')
ok(ev(D(t**2, t), 0) == 0 == ev(D(t**3, t), 0), 'Q4'); ok(limit(3*t/2, t, 0) == 0 and limit(cot(t/2), t, 0, '+') == oo and cancel(3*t**2/(3*t**2)) == 1, 'Q7')
eq(D(2*t, t)/(3*t**2), 2/(3*t**2), 'Q6'); near(2*pi_*num(t*sp(t, t**2), 0, 1), pi*(5*sqrt(5)-1)/6, 1e-6, 'Q9')
f5 = lambda n: 5*sin(n*t); near(max(abs(5*math.sin(4*j*pi_/800)) for j in range(1601)), 5, 1e-9, 'Q12'); tips = {(round(float(5*sin(4*v)*cos(v)), 6), round(float(5*sin(4*v)*sin(v)), 6)) for v in [(2*j+1)*pi/8 for j in range(8)]}; ok(len(tips) == 8, 'Q12 八瓣')
ok(1 < Q(3, 2) < 2 and minimum(3-2*sin(t), t, W) == 1, 'Q13 凹陷、沒有內圈'); X, Y = xy(3-2*sin(t)); ok(ev(D(Y, t, 2), pi/2)*1 > 0, 'Q13 上緣往內凹')
ok(solveset(4*sin(2*t), t, Interval(0, pi/2)) == {0, pi/2}, 'Q15'); eq(ar(4*sin(2*t), 0, pi/2), 2*pi, 'Q15')
ok(solveset(sin(t)-Q(1, 2), t, Interval(0, pi)) == {pi/6, 5*pi/6}, 'Q16'); eq(ar(2*sin(t), pi/6, 5*pi/6)-ar(Integer(1), pi/6, 5*pi/6), I(4*sin(t)**2-1, (t, pi/6, 5*pi/6))/2, 'Q16')
ok(set(solve([x**2+y**2-y, x**2+y**2-x], [x, y])) == {(0, 0), (Q(1, 2), Q(1, 2))}, 'Q17 兩個交點')
near(num(sp(*xy(6*cos(t))), 0, pi_), 6*pi, 1e-6, 'Q18'); eq(xy(F)[1], F*sin(t), 'Q19')
rt = lambda r: tuple(simplify(expand_trig(c.subs(t, t+pi)-c)) == 0 for c in xy(r)); ok(all(rt(cos(3*t))) and not any(all(rt(r)) for r in (1+cos(t), cos(2*t), 2+sin(t))), 'Q20')
r = 1+cos(t); X, Y = xy(r); ok(ev(r, pi) == ev(D(r, t), pi) == ev(D(X, t), pi) == ev(D(Y, t), pi) == 0, 'Q21')
print(f'polar: {N} 項全部通過')
