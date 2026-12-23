"""第 P 章：每題例題、測驗、公式與內文數字。 .venv/bin/python checks/ch_p_check.py"""
import math, random
from sympy import *
x, y, h, a, b, c, t, p, d = symbols('x y h a b c t p d', real=True); D = symbols('D', real=True, nonzero=True); Q = Rational; R = S.Reals; I_ = Interval
near = lambda u, v, e=5e-3: abs(float(u)-float(v)) < e
same = lambda u, v: simplify(u-v) == 0
eq0 = lambda u: simplify(expand_trig(expand(u))) == 0 or trigsimp(expand_trig(u)) == 0
ineq = lambda r: r.as_set() if r not in (True, False) else (R if r else S.EmptySet)
# ---- 診斷 1–10 ----
assert expand((3+h)**2-9) == 6*h+h**2                                                       # 1
assert sqrt((-5)**2) == 5 and ineq(-2*x < 6) == I_.open(-3, oo) and -2*(-4) == 8              # 2, 3
assert (2*x+1).subs(x, 1) == 3 and (2*x+3).subs(x, 1) == 5 and (2*x-1).subs(x, 1) == 1        # 4
f = lambda v: v**2-1; assert expand(f(x+2)) == x**2+4*x+3 and expand(f(x)*(x+2)) == x**3+2*x**2-x-2 and expand(f(x)+2) == x**2+1   # 5
assert solveset(x-2 > 0, x, R) == I_.open(2, oo)                                             # 6
f, g = (lambda v: v+1), (lambda v: v**2); assert f(g(3)) == 10 and g(f(3)) == 16 and f(3)*g(3) == 36   # 7
assert same(2*(x+6)/2-6, x) and 2*5-6 == 4                                                    # 8
assert cos(2*pi/3) == Q(-1, 2) and sin(2*pi/3) == sqrt(3)/2                                   # 9
assert eq0(sin(x)**2-(1-cos(2*x))/2) and eq0(cos(x)**2-(1+cos(2*x))/2)                         # 10
# ---- 符號、代數 ----
assert ineq((x <= -1) | (x > 3)) == Union(I_(-oo, -1), I_.Lopen(3, oo))
for l, r in (((a+b)**2, a**2+2*a*b+b**2), ((a-b)**2, a**2-2*a*b+b**2), ((a-b)*(a+b), a**2-b**2), ((a-b)*(a**2+a*b+b**2), a**3-b**3), ((a+b)*(a**2-a*b+b**2), a**3+b**3),
             ((x+3)**2, x**2+6*x+9), ((x-3)**2, x**2-6*x+9), ((x-2)*(x**2+2*x+4), x**3-8), ((x+2)*(x**2-2*x+4), x**3+8), (x**2+6*x+5, (x+3)**2-4)): assert expand(l-r) == 0
assert sqrt(3**2+4**2) == 5 and Q(1, 2) != 1+1 and simplify((x**2+3*x)/x) == x+3 and solveset(x**2-9, x, R) == {3, -3}
assert solveset(x**2 >= 1, x, R) == Union(I_(-oo, -1), I_(1, oo)) and solveset((x-1)*(x+3) > 0, x, R) == Union(I_.open(-oo, -3), I_.open(1, oo))
assert solveset(x**2-4*x, x, R) == {0, 4} and solveset(x**3-9*x, x, R) == {0, 3, -3} and solveset(Abs(x-2) < 3, x, R) == I_.open(-1, 5)
assert -3**2 == -9 and (-3)**2 == 9 and sqrt(4**2+9) == 5 and (1+3)**2 == 16 and solveset(x**2-9*x, x, R) == {0, 9}
# ---- P.1 ----
assert Q(9-5, 2) == 2 and Q(3-3, 2) == 0 and 14**2+6**2 == 232 and near(sqrt(232), 15.2, .05)
assert [3-Q(1, 2)*v for v in (-4, -2, 0, 2, 4, 6)] == [5, 4, 3, 2, 1, 0]                       # u1
assert [v*v-2 for v in (-2, -1, 0, 1, 2)] == [2, -1, -2, -1, 2] and 1.5**2-2 == .25 and .5**2-2 == -1.75   # u2
assert factor(x**3-4*x) == x*(x-2)*(x+2) and solveset(x**3-4*x, x, R) == {0, 2, -2}              # u3
F = x**3-3*x; assert expand(F.subs(x, -x)+F) == 0 and expand(F.subs(x, -x)-F) != 0               # u4
assert [F.subs(x, v) for v in (1, 2, -2, 3, -3)] == [-2, 2, -2, 18, -18]
G = x**4-2*x**2; assert expand(G.subs(x, -x)-G) == 0
assert solveset(x**2-3-(x-1), x, R) == {2, -1} and [(v, v-1, v*v-3) for v in (2, -1)] == [(2, 1, 1), (-1, -2, -2)] and expand((x+2)*(x-1)) == x**2+x-2   # 1
# ---- P.2 ----
m = lambda P_, Q_: Q(Q_[1]-P_[1], Q_[0]-P_[0])
assert m((-1, 1), (5, 3)) == Q(1, 3) == m((5, 3), (-1, 1)) == m((-1, 1), (2, 2)) and m((-2, 5), (3, 5)) == 0      # 1, 2
s = solve([Eq((b-5)/2, 4), Eq(4, 4*(a-1))], [a, b]); assert s == {a: 2, b: 13} and [4*v-7 for v in (1, 2, 3, 5)] == [-3, 1, 5, 13]   # 3
assert expand(2*(x-1)+3) == 2*x+1                                                               # u1
L = -Q(1, 2)*x+Q(11, 2); assert m((1, 5), (-3, 7)) == -Q(1, 2) and L.subs(x, 1) == 5 and L.subs(x, -3) == 7 and expand(7-Q(1, 2)*(x+3)-L) == 0   # u2
assert (3*x-4).subs(x, 0) == -4 and 3*(0+4) == 12                                               # u3
assert 3*2-(-1) == 7 and 2+3*(-1) == -1 and 3*Q(-1, 3) == -1 and expand(-1-Q(1, 3)*(x-2)-(-Q(1, 3)*x-Q(1, 3))) == 0   # u4
m1, m2 = symbols('m1 m2'); assert expand((1+m1**2)+(1+m2**2)-(m1-m2)**2) == 2+2*m1*m2           # 垂直的證明
assert expand(Q(-1)*a/b*b/a) == -1 and Q(1200-300, 3) == 300 and -2*Q(1, 2) == -1
# ---- P.3 函數 ----
y0 = 2+8*x-3*x**2; assert y0.subs(x, 1) == 7 and solveset(y0-2, x, R) == {0, Q(8, 3)}              # u1
assert Q(1-3, 2) == -1                                                                       # u2
f = lambda v: v**2-2*v; assert f(2) == 0 and expand(f(x+D)-(x**2+2*x*D+D**2-2*x-2*D)) == 0 and same((f(x+D)-f(x))/D, 2*x+D-2) and f(4)-f(3) == 5   # u3
from sympy.calculus.util import continuous_domain, function_range
assert continuous_domain(sqrt(x-1), x, R) == I_(1, oo) and function_range(sqrt(x-1), x, I_(1, oo)) == I_(0, oo)          # u4 a
assert function_range(1-x, x, I_.open(-oo, 1)) == I_.open(0, oo) and sqrt(5-1) == 2                                      # u4 b
assert solve(x**2+y-1, y) == [1-x**2] and set(solve(x+y**2-1, y)) == {sqrt(1-x), -sqrt(1-x)} and len(solve(x**2+y**2-1, y)) == 2   # u5
Y = solve(x**2*y+x*y-1, y); assert len(Y) == 1 and same(Y[0], 1/(x*(x+1))) and Y[0].subs(x, 1) == Q(1, 2) and solveset(x**2+x, x, R) == {0, -1} and -3+4 == 1
assert set(solve(-1+y**2-1, y)) == {sqrt(2), -sqrt(2)}                                           # u6
assert solveset(x+4 >= 0, x, R)-{1} == Union(I_.Ropen(-4, 1), I_.open(1, oo))
# ---- 變換 ----
q, k = symbols('q k'); fn = Function('f'); assert a*fn(b*((p/b+h)-h)).subs(b*((p/b+h)-h), simplify(b*((p/b+h)-h)))+k == a*fn(p)+k
assert expand(2*(x-3)-(2*x-6)) == 0 and expand(-(-x)**2) == -x**2 and -sqrt(-4+4) == 0
# ---- 合成、奇偶 ----
assert expand((x-1)-x**2) == -x**2+x-1 and expand((x-1)**2) == x**2-2*x+1 and 3-1-9 == -7 and (3-1)*9 == 18            # u12
assert solveset(x**2-1 >= 0, x, R) == Union(I_(-oo, -1), I_(1, oo))                              # u13
assert solveset((3*x+4)**2-1 >= 0, x, R) == Union(I_(-oo, -Q(5, 3)), I_(-1, oo)) and expand((3*x+4)**2-1) == 9*x**2+24*x+15 == expand(3*(3*x+5)*(x+1))
assert near(3*-1.3+4, .1, 1e-9) and near(9*2.25-36+15, -.75, 1e-9)
g = lambda v: v**3+v**2; assert g(1) == 2 and g(-1) == 0; g = lambda v: v**3-v+1; assert (g(1), g(-1), g(2), g(-2)) == (1, 1, 7, -5)     # u14
assert degree(expand((x**2+1)*(x**3-x)), x) == 5 and same(x**-2+1, (1+x**2)/x**2) and 1-3+5 == 3       # u11
# ---- 反函數 ----
f, g = (lambda v: 2*v-3), (lambda v: (v+3)/2); assert same(f(g(x)), x) and same(g(f(x)), x) and f(5) == 7 and g(Integer(5)) == 4 and Q(1, f(5)) == Q(1, 7)   # u9, u16
z = symbols('z', nonnegative=True); assert simplify(sqrt(2*(z**2+3)/2-3)) == z and sqrt(2*2-3) == 1 and Q(1+3, 2) == 2                      # u17
assert 2**2-1 == 3 == (-2)**2-1 and set(solve(y**2-1-3, y)) == {2, -2} and set(solve(2-x**2-1, x)) == {1, -1} and simplify(sqrt(z**2-1+1)) == z      # u15, u18, u10
assert real_roots(x**3+1-9) == [2] and 9**3+1 == 730
# ---- P.4 ----
assert 750-30 == 720 == 600-(-120) and rad(750)-rad(30) == 4*pi and sin(rad(750)) == Q(1, 2) and cos(rad(600)) == Q(-1, 2) == cos(rad(-120))      # u1
assert rad(135) == 3*pi/4 and rad(-90) == -pi/2 and deg(11*pi/6) == 330 and deg(-5*pi/4) == -225 and near(deg(1), 57.3, .05) and near(135*180/pi, 7735, 1) and near(3*pi/4, 2.356)   # u2
assert near(math.sin(math.radians(2)), .035, 5e-4) and near(math.sin(2), .909, 5e-4) and near(deg(2), 115, .5) and 3*pi/3 == pi
r = sqrt(1+3); T = 5*pi/3; assert r == 2 and (sin(T), cos(T), tan(T)) == (-sqrt(3)/2, Q(1, 2), -sqrt(3)) and cos(-pi/3) == Q(1, 2)              # u3 (1)
for th, v in {0: (0, 1, 0), pi/6: (Q(1, 2), sqrt(3)/2, 1/sqrt(3)), pi/4: (sqrt(2)/2, sqrt(2)/2, 1), pi/3: (sqrt(3)/2, Q(1, 2), sqrt(3)), pi/2: (1, 0, zoo), pi: (0, -1, 0), 3*pi/2: (-1, 0, zoo)}.items():
    assert (sin(th), cos(th)) == v[:2] and (tan(th) == zoo if v[2] == zoo else same(tan(th), v[2]))                                           # u3 (2)
assert sin(4*pi/3) == -sqrt(3)/2 and cos(5*pi/6) == -sqrt(3)/2 and tan(7*pi/4) == -1                                                      # u4
assert same(sin(pi/12), (sqrt(6)-sqrt(2))/4) and same(tan(5*pi/12), 2+sqrt(3)) and near(sin(pi/12), .2588, 5e-5) and near(2+sqrt(3), 3.732, 5e-4) and near(sin(pi/4)-sin(pi/6), .207, 5e-4) and near(sin(4*pi/3), -.866, 5e-4)
assert solveset(cos(2*t)-(2-3*sin(t)), t, I_.Ropen(0, 2*pi)) == {pi/6, pi/2, 5*pi/6} and expand((2*x-1)*(x-1)) == 2*x**2-3*x+1                # u5 (2)
assert solveset(sin(t)-Q(1, 2), t, I_.Ropen(0, 2*pi)) == {pi/6, 5*pi/6}                                                                     # u5 (1)
for th, v in ((pi/6, Q(1, 2)), (pi/2, -1), (5*pi/6, Q(1, 2))): assert cos(2*th) == v == 2-3*sin(th)
# 公式表：數值代 40 個隨機角（固定種子），上下號一起取
random.seed(1); C, S_, Tn = math.cos, math.sin, math.tan; P2 = math.pi/2
for _ in range(40):
    u, v = random.uniform(-3, 3), random.uniform(-3, 3)
    if min(abs(C(u)), abs(S_(u)), abs(C(v)), abs(C(u+v)), abs(C(u-v))) < .05: continue
    E = [(S_(-u), -S_(u)), (S_(4*P2-u), -S_(u)), (C(4*P2-u), C(u)), (Tn(4*P2-u), -Tn(u)), (Tn(u)**2+1, 1/C(u)**2), (1/Tn(u)**2+1, 1/S_(u)**2), (Tn(u), S_(u)/C(u)), (1/Tn(u), C(u)/S_(u)),
         (S_(2*u), 2*S_(u)*C(u)), (C(2*u), C(u)**2-S_(u)**2), (C(2*u), 2*C(u)**2-1), (C(2*u), 1-2*S_(u)**2), (S_(3*u), 3*S_(u)-4*S_(u)**3), (C(3*u), 4*C(u)**3-3*C(u)), (S_(u/2)**2, (1-C(u))/2), (C(u/2)**2, (1+C(u))/2)]
    for s in (1, -1): E += [(S_(P2+s*u), C(u)), (C(P2+s*u), -s*S_(u)), (Tn(P2+s*u), -s/Tn(u)), (S_(2*P2+s*u), -s*S_(u)), (C(2*P2+s*u), -C(u)), (Tn(2*P2+s*u), s*Tn(u)), (S_(3*P2+s*u), -C(u)), (C(3*P2+s*u), s*S_(u)), (Tn(3*P2+s*u), -s/Tn(u)),
                          (S_(u+s*v), S_(u)*C(v)+s*C(u)*S_(v)), (C(u+s*v), C(u)*C(v)-s*S_(u)*S_(v)), (Tn(u+s*v), (Tn(u)+s*Tn(v))/(1-s*Tn(u)*Tn(v)))]
    assert all(abs(l-r_) < 1e-6*(1+abs(l)) for l, r_ in E), (u, v)
# 週期、值域、插座電壓
for F_, w in ((sin(t), 2*pi), (cos(t), 2*pi), (tan(t), pi), (cot(t), pi), (sec(t), 2*pi), (csc(t), 2*pi), (sin(120*pi*t), Q(1, 60)), (5*cos(4*t), pi/2), (-3*sin(t/2), 4*pi)): assert periodicity(F_, t) == w, F_
assert near(110*sqrt(2), 155.6, .05) and -sqrt(1-Q(9, 25)) == -Q(4, 5) and near(math.acos(-1/3), 1.91, .01)
# 綜合測驗
assert sqrt((0-1)**2) == 1 and Q(1, 4) != 1 and sin(pi) == 0 and expand(((3+h)**2-9)/h) == h+6
print('ch_p: 全部通過')
