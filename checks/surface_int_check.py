"""15.5–15.8：每題例題（兩種方法）、測驗與內文數字。 .venv/bin/python checks/surface_int_check.py"""
import math
from sympy import *
x, y, z, u, v, t, w = symbols('x y z u v t w', real=True); r, a, k, q, p, th = symbols('r a k q phi theta', positive=True); Q = Rational; N_ = 0; V = lambda *c: Matrix(c)
def ok(e, why):
    global N_; N_ += 1; assert bool(e), why
def eq(A, B, why): D = simplify(A-B); ok(D == zeros(*D.shape) if isinstance(D, MatrixBase) else D == 0, (why, A, B))
near = lambda A, B, e, why: ok(abs(float(A)-float(B)) <= e, (why, float(A), float(B)))
def I(g, *L):
    for l in L: g = integrate(expand(g), l)
    return simplify(g)
div = lambda F: diff(F[0], x)+diff(F[1], y)+diff(F[2], z)
curl = lambda F: V(diff(F[2], y)-diff(F[1], z), diff(F[0], z)-diff(F[2], x), diff(F[1], x)-diff(F[0], y))
at = lambda F, P: F.subs(dict(zip((x, y, z), P)), simultaneous=True)
X = lambda R, s=u, m=v: simplify(diff(R, s).cross(diff(R, m)))
up = lambda g: V(-diff(g, x), -diff(g, y), 1)
gf = lambda F, g: expand(simplify((F.subs(z, g)).dot(up(g))))                                  # 朝上通量的被積函數
def disk(g, R): return simplify(integrate(integrate(expand(g.subs({x: r*cos(th), y: r*sin(th)}, simultaneous=True)*r), (r, 0, R)), (th, 0, 2*pi)))
def ps(F, R, U, W): return I(simplify(at(F, R).dot(X(R))), (u, *U), (v, *W))                   # 參數曲面通量
def line(F, R, lo, hi): return integrate(expand(at(F, R).dot(diff(R, t))), (t, lo, hi))
sph = lambda c: c*V(sin(u)*cos(v), sin(u)*sin(v), cos(u)); PI2 = (0, 2*pi)
# 先備
eq(V(1, 0, 2).cross(V(0, 1, 4)), V(-2, -4, 1), '先備2'); F2 = V(2*z, x, y**2); eq(div(F2), 0, '先備4'); eq(curl(F2), V(2*y, 2, 1), '先備4')
# 15.5 例 1、3
R = V(3*cos(u), 3*sin(u), v); eq(R[0]**2+R[1]**2, 9, 'ex1'); eq(R.subs({u: pi/2, v: 1}), V(0, 3, 1), 'ex1'); eq(sqrt(X(R).dot(X(R))), 3, 'ex1'); eq(I(3, (u, *PI2), (v, 0, 4)), 24*pi, 'ex1')
cone = V(u*cos(v), u*sin(v), u); eq(cone[0]**2+cone[1]**2, u**2, 'ex3'); eq(cone.subs({u: 2, v: pi/6}), V(sqrt(3), 1, 2), 'ex3'); eq(X(cone).dot(X(cone)), 2*u**2, '圓錐 dS')
# 例 5
R = V(u, v, u**2+v**2); eq(X(R), V(-2*u, -2*v, 1), 'ex5'); n = X(R).subs({u: 1, v: 2}); eq(n.dot(V(x-1, y-2, z-5)), -2*x-4*y+z+5, 'ex5'); ok(2+8-5 == 5, 'ex5'); near(2*1.1+8-5, 5.2, 1e-9, 'ex5'); near(1.1**2+4, 5.21, 1e-9, 'ex5')
# 例 6 與 dS 表
eq(X(sph(1)), sin(u)*sph(1), 'ex6'); eq(I(sin(u), (u, 0, pi), (v, *PI2)), 4*pi, 'ex6'); eq(I(sin(u), (u, pi/3, 2*pi/3), (v, *PI2)), 2*pi, 'ex6'); near(2*pi**2, 19.7, .05, 'ex6'); eq(X(sph(a)).dot(X(sph(a))), a**4*sin(u)**2, '球 dS'); eq(X(V(a*cos(u), a*sin(u), v)).dot(X(V(a*cos(u), a*sin(u), v))), a**2, '圓柱 dS')
f = Function('f')(u); R = V(u, f*cos(v), f*sin(v)); eq(X(R), V(f*diff(f, u), -f*cos(v), -f*sin(v)), '旋轉曲面'); eq(X(R).dot(X(R)), f**2*(1+diff(f, u)**2), '旋轉曲面')
g = Function('g')(x, y); eq(V(1, 0, diff(g, x)).cross(V(0, 1, diff(g, y))), up(g), '圖形')
# 15.5 quiz
eq(X(V(u, v, u*v)).subs({u: 2, v: 3}), V(-3, -2, 1), 'q'); ok(V(3, 2, 1).dot(V(1, 0, 3)) == 6, 'q'); eq(X(V(u, 2*cos(v), 2*sin(v))).dot(X(V(u, 2*cos(v), 2*sin(v)))), 4, 'q')
# 15.6 例 2、4
A = 12*pi+36; near(A, 73.70, 5e-3, 'ex2'); g = sqrt(9-y**2); eq(1+diff(g, y)**2, 9/(9-y**2), 'ex2'); eq(integrate(3*x/g+3, (x, 0, 4)), 24/g+12, 'ex2'); eq(limit(24*asin(w/3), w, 3, '-')+36, A, 'ex2')
R = V(u, 3*cos(v), 3*sin(v)); eq(X(R), V(0, -3*cos(v), -3*sin(v)), 'ex4'); eq(integrate(3*x+9*sin(v), (v, 0, pi/2)), 3*pi*x/2+9, 'ex4'); eq(I(3*u+9*sin(v), (v, 0, pi/2), (u, 0, 4)), A, 'ex4'); eq(6*pi*(2+6/pi), A, 'ex2 平均'); eq(integrate(3*sin(v), (v, 0, pi/2))/(pi/2), 6/pi, 'ex2 平均'); eq(I(x, (x, 0, 4), (y, 0, 3))+4*integrate(g, (y, 0, 3)), 24+9*pi, 'ex2 錯法'); near(24+9*pi, 52.3, .05, 'ex2 錯法')
# 例 6：球座標、投影、散度
rho = sqrt(x**2+y**2+z**2); F6 = k*q*V(x, y, z)/rho**3; S = sph(a); eq(simplify(at(F6, S).dot(X(S))), k*q*sin(u), 'ex6'); eq(I(k*q*sin(u), (u, 0, pi), (v, *PI2)), 4*pi*k*q, 'ex6'); b = symbols('b', positive=True)
g = sqrt(a**2-x**2-y**2); eq((V(x, y, g)*k*q/a**3).dot(up(g)), k*q/(a*g), 'ex6 投影'); near(2*float(2*pi)*(3-math.sqrt(9-2.9999999**2))/3, 4*math.pi, 5e-3, 'ex6 投影 a=3'); eq(diff(-sqrt(a**2-r**2), r), r/sqrt(a**2-r**2), 'ex6'); eq(div(F6), 0, '平方反比 div'); ro = symbols('rho', positive=True); eq(diff(x/rho**3, x), 1/rho**3-3*x**2/rho**5, '證明')
ok(1*200/.2 == 1000, '熱'); eq(I(sqrt(2), (x, 0, 1), (y, 0, 1)), sqrt(2), 'z=x')
# 15.6 quiz
eq(I(3*(2*x+2*y), (x, 0, 1), (y, 0, 1)), 6, 'q'); eq(-disk(gf(V(0, 0, 1), x**2+y**2), 1), -pi, 'q'); eq(2*pi*integrate(r*sqrt(1+4*r**2), (r, 0, 1)), pi/6*(5*sqrt(5)-1), 'q'); eq(ps(V(x, y, z), sph(3), (0, pi), PI2), 108*pi, 'q')
# 15.6 元件文字
eq(ps(V(0*x, 0, 1), sph(2), (0, pi/2), PI2), 4*pi, '半球'); eq(ps(V(0*x, 0, 1), sph(2), (pi/2, pi), PI2), -4*pi, '下半'); eq(ps(V(x, y, z)/2, sph(2), (0, pi), PI2), 16*pi, '向外散')
# 15.7 例 1
F = V(x, y**2, z); g = 6-2*x-2*y; eq(div(F), 2+2*y, 'd1'); eq(I(2+2*y, (z, 0, g), (x, 0, 3-y), (y, 0, 3)), Q(63, 2), 'd1'); eq(I(g, (x, 0, 3-y)), (3-y)**2, 'd1'); eq(gf(F, g), 2*y**2-2*y+6, 'd1 斜面'); eq(I(gf(F, g), (x, 0, 3-y), (y, 0, 3)), Q(63, 2), 'd1 直接'); eq(expand((2*y**2-2*y+6)*(3-y)), -2*y**3+8*y**2-12*y+18, 'd1'); eq(integrate((8-2*w)*w**2, (w, 0, 3)), Q(63, 2), 'd1'); ok(-Q(81, 2)+72-54+54 == Q(63, 2), 'd1')
# 例 2
g = 4-x**2-y**2; eq(gf(F2, g), 4*x*g+2*x*y+y**2, 'd2'); eq(disk(gf(F2, g), 2), 4*pi, 'd2 拋物面'); eq(disk(-y**2, 2), -4*pi, 'd2 底面')
F = V(x, y, 1); eq(div(F)*2*pi/3-(-pi), 7*pi/3, '補底'); eq(ps(F, sph(1), (0, pi/2), PI2), 7*pi/3, '補底 直接')
# 例 4
F = V(2*x**3, 2*y**3, 2*z**3); A = 768*pi/5; eq(div(F), 6*(x**2+y**2+z**2), 'd4'); eq(I(6*r**4*sin(p), (r, 0, 2), (p, 0, pi), (th, 0, 2*pi)), A, 'd4'); eq(ps(F, sph(2), (0, pi), PI2), A, 'd4 直接'); eq(3*2*pi*integrate(64*cos(p)**4*sin(p), (p, 0, pi)), A, 'd4'); near(A, 482.5, .05, 'd4'); ok(24*Q(32, 3) == 256 and Q(768, 5) < 256, 'd4'); eq(I(6*r**2*sin(p), (r, 0, 2), (p, 0, pi), (th, 0, 2*pi)), 64*pi, 'd4 錯法')
# 15.7 quiz
F = V(3*x, -y, 2*z); eq(div(F)*4*pi/3, 16*pi/3, 'q'); eq(ps(F, sph(1), (0, pi), PI2), 16*pi/3, 'q 直接')
def cube(L):                                     # 點源對原點置中的正方體：六面數值
    n, s = 400, 0.
    for i in range(n):
        for j in range(n): X_, Y_ = -L+2*L*(i+.5)/n, -L+2*L*(j+.5)/n; s += L/(X_*X_+Y_*Y_+L*L)**1.5
    return 6*s*(2*L/n)**2
near(cube(1.), 4*math.pi, 1e-3, 'q 正方體')
# 15.8 例 1
F = V(-y**2, z, x); c = curl(F); eq(c, V(-1, -1, 2*y), 's1'); g = 6-2*x-2*y; eq(c.dot(up(g)), 2*y-4, 's1'); eq(I(2*y-4, (x, 0, 3-y), (y, 0, 3)), -9, 's1'); L = [line(F, R, 0, 3) for R in (V(3-t, t, 0), V(0, 3-t, 2*t), V(t, 0, 6-2*t))]; ok(L == [9, -9, -9], ('s1 三段', L)); eq(I(2*y, (x, 0, 3-y), (y, 0, 3)), 9, 's1 錯法'); eq(expand((2*y-4)*(3-y)), -2*y**2+10*y-12, 's1')
# 例 2
g = 4-x**2-y**2; eq(gf(curl(F2), g), 4*x*y+4*y+1, 's2'); eq(disk(4*x*y+4*y+1, 2), 4*pi, 's2'); eq(line(F2, V(2*cos(t), 2*sin(t), 0), 0, 2*pi), 4*pi, 's2')
# 一般證明：g 與 F 任意
M, N, P = [Function(n)(x, y, z) for n in 'MNP']; g = Function('g')(x, y); S_ = lambda e: e.subs(z, g).doit(); lhs = diff(S_(N)+S_(P)*diff(g, y), x)-diff(S_(M)+S_(P)*diff(g, x), y)
M0, N0, P0, g0 = x*y*z+z**2, x**2*z-y, x*z+y**3, x**2*y-3*y**2+x; SB = lambda e: e.subs(z, g0); eq(diff(SB(N0)+SB(P0)*diff(g0, y), x)-diff(SB(M0)+SB(P0)*diff(g0, x), y), SB(curl(V(M0, N0, P0))).dot(up(g0)), '圖形的斯托克斯')
H = V(-y/(x**2+y**2), x/(x**2+y**2), 0*x); eq(curl(H), zeros(3, 1), '渦旋'); eq(line(H, V(cos(t), sin(t), 0), 0, 2*pi), 2*pi, '渦旋'); eq(div(curl(V(M0, N0, P0))), 0, 'div curl')
# 15.8 quiz
F = V(z, x, y); eq(curl(F), V(1, 1, 1), 'q'); eq(sum(line(F, R, 0, 1) for R in (V(1-t, t, 0), V(0, 1-t, t), V(t, 0, 1-t))), Q(3, 2), 'q'); eq(I(3, (x, 0, 1-y), (y, 0, 1)), Q(3, 2), 'q'); eq(3*4*pi, 12*pi, 'q'); eq(line(V(-3*y/2, 3*x/2, 0*x), V(2*cos(t), 2*sin(t), 5), 0, 2*pi), 12*pi, 'q'); ok(ps(V(0*x, 0, z), sph(1), (0, pi/2), PI2) != 0, 'q')
# 綜合
cyl = V(cos(u), sin(u), v); F = V(x, y, z); eq(ps(F, cyl, PI2, (0, 2)), 4*pi, 'q'); eq(3*2*pi-2*pi, 4*pi, 'q')
# 選工具練習台：各題的說明
F = V(y**3, x**3+3*x*y**2, 0*x); eq(curl(F)[2], 3*x**2, 'c1'); F = V(exp(x)*cos(y), -exp(x)*sin(y), 2+0*x); eq(curl(F), zeros(3, 1), 'c3'); eq(V(*[diff(exp(x)*cos(y)+2*z, s) for s in (x, y, z)]), F, 'c3'); F = V(x**2-y, x+exp(y**2), 0*x); eq(curl(F)[2], 2, 'c10'); eq(line(F, V(t, 0, 0), -1, 1), Q(2, 3), 'c10')
print(f'surface_int 檢查全部通過：{N_} 項')
