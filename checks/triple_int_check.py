"""14.5–14.8：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/triple_int_check.py"""
import math
from sympy import *
x, y, z, u, v, t, s = symbols('x y z u v t s', real=True); r, R, a, h, D, M, p, f, w = symbols('r R a h delta M rho phi theta', positive=True); Q = Rational; N = 0; r2, r3 = sqrt(2), sqrt(3)
def ok(e, why):
    global N; N += 1; assert bool(e), why
eq = lambda p_, q, k: ok(simplify(expand(sympify(p_) - q)) == 0, (k, p_, q))
near = lambda p_, q, e, k: ok(abs(float(p_) - float(q)) <= e, (k, float(p_), float(q)))
def I(g, *L):                                   # 逐次積分，由內到外
    for l in L: g = integrate(expand(g), l)
    return simplify(g)
def gl(n):                                      # Gauss–Legendre 節點
    X = []
    for i in range(n):
        q = math.cos(math.pi*(i+.75)/(n+.5))
        for _ in range(60):
            a0, a1 = 1., q
            for k in range(2, n+1): a0, a1 = a1, ((2*k-1)*q*a1-(k-1)*a0)/k
            d = n*(q*a1-a0)/(q*q-1); q -= a1/d
        X.append((q, 2/((1-q*q)*d*d)))
    return X
G = gl(40)
def q1(g, lo, hi): m, k = (hi+lo)/2, (hi-lo)/2; return k*sum(W*g(m+k*X) for X, W in G)
q2 = lambda g, lo, hi, c, d: q1(lambda X: q1(lambda Y: g(X, Y), c(X), d(X)), lo, hi)       # 外 X、內 Y
def q3(g, lo, hi, c, d, e, k): return q2(lambda X, Y: q1(lambda Z: g(X, Y, Z), e(X, Y), k(X, Y)), lo, hi, c, d)
K = lambda g: sqrt(simplify(1+diff(g, x)**2+diff(g, y)**2)); pol = lambda g: simplify(g.subs({x: r*cos(w), y: r*sin(w)}))
S2, PI, E1 = math.sqrt, math.pi, math.e; c0 = lambda *_: 0
# 先備
eq(I(2, (y, 0, x), (x, 0, 1)), 1, '先備1'); eq(integrate(r*sqrt(1+r**2), (r, 0, 3)), (10*sqrt(10)-1)/3, '先備4'); P_ = Matrix([a, 0, u]).cross(Matrix([0, h, v])); ok(simplify(P_ - Matrix([-u*h, -v*a, a*h])) == zeros(3, 1), '先備3')
dx, dy = symbols('dx dy', positive=True); ok(Matrix([dx, 0, u*dx]).cross(Matrix([0, dy, v*dy])) == Matrix([-u*dx*dy, -v*dx*dy, dx*dy]), '外積')
# 14.5 例 1–4
eq(K(2-x-y), r3, 'ex1'); near(r3*pi/4, 1.360, 5e-4, 'ex1'); ok(Matrix([1, 0, -1]).cross(Matrix([0, 1, -1])) == Matrix([1, 1, 1]), 'ex1')
eq(K(1-x**2+y)**2, 2+4*x**2, 'ex2'); F = x*sqrt(2+4*x**2)+log(r2*x+sqrt(1+2*x**2))-(2+4*x**2)**Q(3, 2)/6; eq(diff(F, x), 2*(1-x)*sqrt(2+4*x**2), 'ex2'); A = log(r2+r3)+r2/3; ok(abs(float(F.subs(x, 1)-F.subs(x, 0)-A)) < 1e-12, 'ex2')
near(A, 1.618, 5e-4, 'ex2'); near(q2(lambda X, Y: S2(2+4*X*X), 0, 1, lambda X: X-1, lambda X: 1-X), A, 1e-9, 'ex2'); g = lambda X: 2*(1-X)*S2(2+4*X*X); near(g(0), 2.828, 5e-4, 'ex2'); near(g(.5), 1.732, 5e-4, 'ex2'); near((g(0)+4*g(.5)+g(1))/6, 1.626, 5e-4, 'ex2'); near(log(r2+r3), 1.146, 5e-4, 'ex2')
eq(diff(sec(t)*tan(t)/2+log(sec(t)+tan(t))/2, t), sec(t)**3, 'sec³')
eq(pol(K(1+x**2+y**2)), sqrt(1+4*r**2), 'ex3'); A = pi/6*(5*sqrt(5)-1); eq(2*pi*integrate(sqrt(1+4*r**2)*r, (r, 0, 1)), A, 'ex3'); near(A, 5.330, 5e-4, 'ex3'); near(A/pi, 1.697, 5e-4, 'ex3'); near(pi*r2, 4.443, 5e-4, 'ex3'); near(sqrt(5), 2.236, 5e-4, 'ex3')
eq(K(sqrt(25-x**2-y**2))**2, 25/(25-x**2-y**2), 'ex4'); near(2*PI*q1(lambda X: 5*X/S2(25-X*X), 0, 3), 10*PI, 1e-9, 'ex4'); near(10*pi, 31.416, 5e-4, 'ex4'); near(9*pi, 28.27, 5e-3, 'ex4'); eq(limit(10*pi*(5-sqrt(25-u**2)), u, 5, '-'), 50*pi, 'ex4 半球'); ok(2*5*1 == 10, '球冠')
# 14.5 quiz
eq(K(3*x+4*y), sqrt(26), 'q'); eq(pol(K(x**2-y**2)), sqrt(1+4*r**2), 'q')
# 14.6 例 1
g = exp(x)*(y+2*z); g1 = integrate(g, (z, 0, x+y)); eq(g1, exp(x)*(x**2+3*x*y+2*y**2), 'ex1'); g2 = integrate(expand(g1), (y, 0, x)); eq(g2, Q(19, 6)*x**3*exp(x), 'ex1'); A = 19*(exp(2)/3+1); eq(integrate(g2, (x, 0, 2)), A, 'ex1'); near(A, 65.797, 5e-4, 'ex1')
F = exp(x)*(x**3-3*x**2+6*x-6); eq(diff(F, x), x**3*exp(x), 'ex1'); g = lambda X: X**3*math.exp(X); T = (g(0)+4*g(.5)+2*g(1)+4*g(1.5)+g(2))/6; near(T, 20.979, 5e-4, 'ex1'); near(T*19/6, 66.43, 5e-3, 'ex1'); near(Q(19, 3)*exp(2), 46.80, 5e-3, 'ex1 錯法')
# 例 2–4
A = 64*pi/3; eq(16*integrate(pi*(4-x**2)/4, (x, 0, 2)), A, 'ex2'); near(16*q2(lambda X, Y: S2(max(0, 4-X*X-Y*Y)), 0, 2, c0, lambda X: S2(4-X*X)), A, 2e-3, 'ex2'); near(A, 67.02, 5e-3, 'ex2'); ok(Q(4, 3)*2*2*4 == Q(64, 3), 'ex2'); eq(integrate(cos(t)**2, (t, 0, pi/2)), pi/4, 'ex2')
q = sqrt(pi/2); eq(integrate(2*y*sin(y**2), (y, 0, q)), 1, 'ex3'); c = float(q); near(q2(lambda X, Y: 2*math.sin(Y*Y), 0, c, lambda X: X, lambda X: c), 1, 1e-9, 'ex3 原次序'); near(2/pi, .637, 5e-4, 'ex3'); near(pi/2, 1.571, 5e-4, 'ex3')
eq(I(1, (z, 0, 1-y**2), (x, 1-y, 3-y), (y, 0, 1)), Q(4, 3), 'ex4a'); near(q2(lambda Y, X: S2(max(0, 1-X*X-Y*Y)), -1, 1, lambda Y: -S2(1-Y*Y), lambda Y: S2(1-Y*Y)), 2*PI/3, 2e-3, 'ex4b')
A = 2*pi*(2*sqrt(6)-Q(11, 3)); eq(2*pi*integrate((sqrt(6-r**2)-r**2)*r, (r, 0, r2)), A, 'ex4c'); near(A, 7.743, 5e-4, 'ex4c'); near(q2(lambda X, Y: S2(6-X*X-Y*Y)-X*X-Y*Y, -S2(2), S2(2), lambda X: -S2(max(0, 2-X*X)), lambda X: S2(max(0, 2-X*X))), A, 1e-3, 'ex4c 直角'); near(2*pi*sqrt(6), 15.39, 5e-3, 'ex4c'); ok(set(solve(z+z**2-6, z)) == {-3, 2}, 'ex4c')
# 質心、轉動慣量
C = [(x, 0, 1), (y, 0, 1), (z, 0, 1)]; ok(I(z, *C) == Q(1, 2) and I(x**2+y**2, *C) == Q(2, 3) and I((x-Q(1, 2))**2+(y-Q(1, 2))**2, *C) == Q(1, 6) and Q(2, 3)-Q(1, 2) == Q(1, 6), '正方體')
Iz = lambda b: 2*pi*D*h*integrate(r**3, (r, b, R)); mass = lambda b: D*pi*(R**2-b**2)*h; eq(Iz(0), mass(0)*R**2/2, '圓柱'); eq(Iz(a), mass(a)*(a**2+R**2)/2, '管'); eq(2*pi*D*h*integrate(r**2, (r, 0, R)), 2*pi*D*h*R**3/3, '漏 r'); near(.5*2*.01, .01, 1e-12, '圓盤'); near(2*.01, .02, 1e-12, '環')
Mxy = 2*pi*integrate(p**3, (p, 0, R))*integrate(sin(f)*cos(f), (f, 0, pi/2)); eq(Mxy, pi*R**4/4, '半球'); eq(Mxy/(Q(2, 3)*pi*R**3), 3*R/8, '半球質心')
# 14.6 quiz
eq(integrate(2-x-y, (y, 0, 1), (x, 0, 1)), 1, 'q'); ok(solve(2*r**2-8, r) == [2], 'q'); g = (1+2*x+5*y**2)*z; eq(I(g, (z, 0, 2), (y, 0, 1-x), (x, 0, 1)), I(g, (z, 0, 2), (x, 0, 1-y), (y, 0, 1)), 'q 換次序'); ok(2*3*4 == 24, 'q')
# 14.7 小塊、例 1
eq((R**2-a**2)/2, (R+a)/2*(R-a), '扇環'); A = Q(16, 9)*(3*pi-4); near(2*q2(lambda t_, r_: 2*r_*S2(max(0, 4-r_*r_)), 0, PI/2, c0, lambda t_: 2*math.sin(t_)), A, 1e-5, '14.7 ex1'); eq(Q(32, 3)*integrate(1-cos(t)**3, (t, 0, pi/2)), A, 'ex1'); near(A, 9.644, 5e-4, 'ex1'); near(A/pi, 3.07, 5e-3, 'ex1'); near(16*pi/3, 16.76, 5e-3, 'ex1 錯法'); eq(integrate(cos(t)**3, (t, 0, pi)), 0, 'ex1 錯法'); near(4*pi, 12.57, 5e-3, 'ex1')
sph = lambda g, p1, f0, f1, W=2*pi: integrate(integrate(g*p**2*sin(f), (p, 0, p1)), (f, f0, f1))*W
A = 9*pi*(2-r2); eq(sph(1, 3, 0, pi/4), A, 'ex2'); near(A, 16.563, 5e-4, 'ex2'); near(2*PI*q1(lambda X: (S2(9-X*X)-X)*X, 0, 3/S2(2)), A, 1e-9, 'ex2 柱'); eq(Q(9, 2)**Q(3, 2), 27/(2*r2), 'ex2'); eq(sph(1, 3, pi/4, pi/2), 9*pi*r2, 'ex2 錯法'); near(9*pi*r2, 39.99, 5e-3, 'ex2'); near(9*pi**2/2, 44.41, 5e-3, 'ex2 錯法'); near(18*pi, 56.55, 5e-3, 'ex2'); eq(integrate(sin(f), (f, 0, 2*pi)), 0, 'φ 到 2π')
X_ = Matrix([p*sin(f)*cos(w), p*sin(f)*sin(w), p*cos(f)]); J3 = X_.jacobian([p, f, w]); eq(J3.det(), p**2*sin(f), '球 Jacobian'); g = (J3.T*J3).applyfunc(simplify); ok(g == diag(1, p**2, p**2*sin(f)**2), '三邊'); eq(X_.dot(X_), p**2, 'ρ²'); eq(Matrix([r*cos(w), r*sin(w), z]).jacobian([r, w, z]).det(), r, '柱 Jacobian'); eq(atan(1/r3), pi/6, '圓錐角')
# 14.7 quiz
eq(I(r, (z, 0, 4-r**2), (r, 0, 2))*2*pi, 8*pi, 'q'); eq(sph(p, 1, 0, pi), pi, 'q'); eq(simplify(X_[0]**2+X_[1]**2), p**2*sin(f)**2, 'q'); eq((M*(2*R)**2)/(M*R**2), 4, 'q')
# 14.8 例 1–4
J = lambda X, Y, U, W_: simplify(Matrix([X, Y]).jacobian([U, W_]).det()); eq(J(r*cos(w), r*sin(w), r, w), r, '14.8 ex1'); eq(integrate(r, (r, 1, 2))*pi/2, 3*pi/4, 'ex1')
X, Y = (2*u+v)/3, (u-v)/3; eq(X+Y, u, 'ex2'); eq(X-2*Y, v, 'ex2'); ok([(X.subs({u: i, v: j}), Y.subs({u: i, v: j})) for i, j in ((1, 0), (4, 0), (4, -4), (1, -4))] == [(Q(2, 3), Q(1, 3)), (Q(8, 3), Q(4, 3)), (Q(4, 3), Q(8, 3)), (-Q(2, 3), Q(5, 3))], 'ex2 角點'); ok(J(X, Y, u, v) == -Q(1, 3) and J(x+y, x-2*y, x, y) == -3, 'ex3')
A = I(3*X*Y/3, (v, -4, 0), (u, 1, 4)); ok(A == Q(164, 9), 'ex3'); near(A, 18.222, 5e-4, 'ex3'); near(A/4, 4.556, 5e-4, 'ex3'); ok((X.subs({u: Q(5, 2), v: -2}), Y.subs({u: Q(5, 2), v: -2})) == (1, Q(3, 2)), 'ex3'); eq(integrate(3*X*Y/3, (v, -4, 0)), (8*u**2+8*u-Q(64, 3))/9, 'ex3')
# 不換變數：平行四邊形拆三段（頂點 x = −2/3, 2/3, 4/3, 8/3）
lo, hi = lambda X: Max(1-X, X/2), lambda X: Min((X+4)/2, 4-X); T = sum(integrate(integrate(3*x*y, (y, l, k)), (x, i, j)) for i, j, l, k in ((-Q(2, 3), Q(2, 3), 1-x, (x+4)/2), (Q(2, 3), Q(4, 3), x/2, (x+4)/2), (Q(4, 3), Q(8, 3), x/2, 4-x))); ok(T == A, 'ex3 直接積分')
X, Y = (u+v)/2, (u-v)/2; ok(J(X, Y, u, v) == -Q(1, 2), 'ex4'); A = Q(13, 6)*(2-sin(2)); eq(integrate(u**2, (u, 1, 3))*integrate(sin(v)**2, (v, -1, 1))/2, A, 'ex4'); near(A, 2.363, 5e-4, 'ex4'); near(2*A, 4.726, 6e-4, 'ex4 錯法'); near(13/6*(2-math.sin(math.radians(2))), 4.258, 5e-4, 'ex4 錯法'); near(sin(2), .9093, 5e-5, 'ex4'); near((1-sin(2)/2)/2, .273, 5e-4, 'ex4'); near(4.333*.2727*2, 2.363, 1e-3, 'ex4')
g = lambda X, Y: (X+Y)**2*math.sin(X-Y)**2; near(q2(g, 0, 1, lambda X: 1-X, lambda X: 1+X)+q2(g, 1, 2, lambda X: X-1, lambda X: 3-X), A, 1e-9, 'ex4 直接積分')
ok(J(3*u+v, u-2*v, u, v) == -7 and J(x+2*y, x-y, x, y) == -3 and J(2*u, 3*v, u, v) == 6 and J(2*u, -3*v, u, v) == -6, '14.8 quiz')
# 考古題：曲面面積
ok(K(2*x+3*y) == sqrt(14) and Matrix([1, 0, 2]).cross(Matrix([0, 2, 6])) == Matrix([-4, -6, 2]) and I(2*x+3*y, (y, 0, 2), (x, 0, 1)) == 8, 'c2-2026-q2-8'); near(2*sqrt(14), 7.483, 5e-4, 'q2-8')
ok(K(6-2*x-3*y) == sqrt(14) and Matrix([-3, 2, 0]).cross(Matrix([-3, 0, 6])) == Matrix([12, 18, 6]) and sqrt(504) == 6*sqrt(14), 'c2-2026-final-8'); near(3*sqrt(14), 11.225, 5e-4, 'final-8')
A = Q(3, 2)*(3*sqrt(10)+log(sqrt(10)+3)); near(3*q1(lambda X: S2(1+X*X), 0, 3), A, 1e-9, 'c2-2025-q2-7'); near(A, 16.958, 5e-4, 'q2-7'); near(sqrt(29.25), 5.408, 5e-4, 'q2-7'); near(3*S2(29.25), 16.22, 6e-3, 'q2-7')
A = 13*r2/3; eq(integrate(x*sqrt(2+4*x**2), (x, 0, 2)), A, 'c2-2025-final-7'); near(A, 6.128, 5e-4, 'f7'); near(sqrt(18), 4.24, 5e-3, 'f7')
eq(pol(K(x*y)), sqrt(1+r**2), 'c2-2024-q2-6'); A = 2*pi/3*(10*sqrt(10)-1); near(2*PI*q1(lambda X: X*S2(1+X*X), 0, 3), A, 1e-9, 'q2-6'); near(A, 64.14, 5e-3, 'q2-6'); near(A/9/pi, 2.27, 5e-3, 'q2-6')
eq(pol(K(25-x**2-y**2)), sqrt(1+4*r**2), 'c2-2024-final-7'); A = pi/6*(101*sqrt(101)-1); near(2*PI*q1(lambda X: X*S2(1+4*X*X), 0, 5), A, 1e-6, 'f7'); near(A, 530.95, 6e-3, 'f7'); near(5*pi*sqrt(650), 400.5, .05, 'f7')
# 三重積分
eq(I(1, (z, 0, 2-y), (y, 2*x**2, 2), (x, -1, 1)), Q(32, 15), 'c2-2026-final-9'); eq(integrate(2*sqrt(y/2)*(2-y), (y, 0, 2)), Q(32, 15), 'f9 換次序'); eq(I(1, (z, 0, y), (y, 0, sqrt(1-x**2)), (x, 0, 1)), Q(1, 3), 'c2-2025-final-8'); eq(integrate(r**2, (r, 0, 1))*integrate(sin(w), (w, 0, pi/2)), Q(1, 3), 'f8 柱')
A = Q(1, 2)-r2/4; eq(integrate(sin(y)/2, (y, 0, pi/4)), A, 'c2-2024-final-5b'); near(A, .146, 5e-4, '5b'); near(.5*.785*.354, .139, 5e-4, '5b')
A = sin(1)/3; eq(integrate(x**2*cos(x**3-1), (x, 0, 1)), A, 'c2-2024-final-8'); near(.5*q2(lambda Y, X: Y*math.cos(X**3-1), 0, 2, lambda Y: Y/2, lambda Y: 1), A, 1e-9, 'f8 原次序'); near(A, .280, 6e-4, 'f8'); near(cos(1)/3, .180, 5e-4, 'f8')
# 柱與球
eq(2*pi*I(r, (z, 0, 9-r**2), (r, 0, 3)), 81*pi/2, 'c2-2026-q2-10'); near(81*pi/2, 127.23, 5e-3, 'q2-10'); eq(2*pi*integrate(9-r**2, (r, 0, 3)), 36*pi, 'q2-10 錯法'); eq(integrate(r**2/2, (r, 0, 2)), Q(4, 3), 'c2-2026-final-7d'); eq(I(y/2, (y, 0, sqrt(4-x**2)), (x, 0, 2)), Q(4, 3), '7d')
eq(sph(1, 4, 0, pi/3), 64*pi/3, 'c2-2026-final-10'); near(2*PI*q1(lambda X: X*(S2(16-X*X)-X/S2(3)), 0, 2*S2(3)), 64*PI/3, 1e-9, 'f10 柱'); near(q1(lambda X: X*S2(16-X*X), 0, 2*S2(3)), 56/3, 1e-9, 'f10')
eq(I(r*z, (z, 0, 6-r), (r, 0, 6)), 54, 'c2-2025-q2-6c'); near(27*pi/2, 42.41, 5e-3, '6c'); eq(integrate((6-s)*s**2/2, (s, 0, 6)), 54, '6c')
A = 72*pi*(2-r2); eq(sph(1, 6, 0, pi/4), A, 'c2-2025-q2-8'); near(A, 132.50, 5e-3, 'q2-8'); near(2*PI*q1(lambda X: X*(S2(36-X*X)-X), 0, 3*S2(2)), A, 1e-8, 'q2-8 柱')
A = 18*r3*pi; near(2*PI*3*q1(lambda t_: (3*math.sin(t_))*S2(27)*math.cos(t_)*math.cos(t_), 0, PI/2), A, 1e-8, 'c2-2025-final-9'); near(A, 97.95, 5e-3, 'f9'); eq(Q(2, 3)*pi*27*r3, A, 'f9')
eq(2*pi*I(r**3, (z, r, 1), (r, 0, 1)), pi/10, 'c2-2024-q2-7'); eq(2*pi*integrate(z**4/4, (z, 0, 1)), pi/10, 'q2-7'); eq(2*pi*I(r**2, (z, r, 1), (r, 0, 1)), pi/6, 'q2-7 錯法'); eq(Q(3, 10)*pi/3, pi/10, 'q2-7')
# 變數變換
V_ = symbols('V', positive=True); ok(simplify(J(V_, u/V_, u, V_)+1/V_) == 0 and J(x*y, x, x, y) == -x, 'c2-2025-q2-9'); A = 6*log(2)-1; near(q2(lambda X, Y: math.log(X*X*Y+X), 1, E1, lambda X: 1/X, lambda X: 3/X), A, 1e-9, 'q2-9 直接'); near(A, 3.159, 5e-4, 'q2-9'); eq(diff((u+1)*log(u+1)-u, u), log(u+1), 'q2-9')
# 綜合 quiz
eq(2*pi*I(r, (z, r, 2), (r, 0, 2)), 8*pi/3, 'q'); eq(2*pi*I(r, (z, 0, r), (r, 0, 2)), 16*pi/3, 'q'); eq(sph(p*cos(f), 3, 0, pi/2), 81*pi/4, 'q'); X, Y = x*y, y/x; ok(simplify(X.subs(y, 1/x)) == 1 and simplify(Y.subs(y, 4*x)) == 4, 'q')
print(f'triple_int: {N} 項通過')
