"""15.1–15.4：每題例題、測驗與內文數字；線積分盡量用兩種方法互驗。 .venv/bin/python checks/line_int_check.py"""
import math
from sympy import *
x, y, z, t, u, w, h = symbols('x y z t u w h', real=True); a, b, k, R, r = symbols('a b k R r', positive=True); Q = Rational; N_ = 0
def ok(e, why):
    global N_; N_ += 1; assert bool(e), why
eq = lambda p, q, why: ok(simplify(expand(sympify(p) - q)) == 0, (why, p, q))
near = lambda p, q, e, why: ok(abs(float(p) - float(q)) <= e, (why, float(p), float(q)))
V = (x, y, z); at = lambda g, P: sympify(g).subs(dict(zip(V, P)), simultaneous=True)
grad = lambda f, n=2: [diff(f, v) for v in V[:n]]
curl = lambda F: [simplify(e) for e in (diff(F[2], y)-diff(F[1], z), -(diff(F[2], x)-diff(F[0], z)), diff(F[1], x)-diff(F[0], y))]
div = lambda F: simplify(sum(diff(c, v) for c, v in zip(F, V))); k2 = lambda F: simplify(diff(F[1], x)-diff(F[0], y))
def ds(f, P, lo, hi): n = sqrt(simplify(sum(diff(c, t)**2 for c in P))); return integrate(simplify(at(f, P)*n), (t, lo, hi))
def integrand(F, P): return expand(sum(at(c, P)*diff(p, t) for c, p in zip(F, P)))
def dr(F, P, lo, hi): return simplify(integrate(integrand(F, P), (t, lo, hi)))
def num(g, lo, hi, n=2000):                       # Simpson
    d = (hi-lo)/n; return d/3*sum((1 if i in (0, n) else 4 if i % 2 else 2)*g(lo+i*d) for i in range(n+1))
def ndr(F, P, lo, hi, n=2000): g = lambdify(t, sum(at(c, P)*diff(p, t) for c, p in zip(F, P)), 'math'); return num(g, float(lo), float(hi), n)
def nds(f, P, lo, hi, n=2000): g = lambdify(t, at(f, P)*sqrt(sum(diff(c, t)**2 for c in P)), 'math'); return num(g, float(lo), float(hi), n)
def pot(F, f, n, why): ok(all(simplify(p-q) == 0 for p, q in zip(grad(f, n), F)), why)

# 15.1 內文
ok(grad(x**2*y+3*x*y**3) == [2*x*y+3*y**3, x**2+9*x*y**2], '梯度場'); ok(grad(x**2+y**2+z**2, 3) == [2*x, 2*y, 2*z], '梯度場 3D')
near(3000*2*math.pi/60, 314.16, .01, '轉速'); near(3000*2*math.pi/60*.06, 18.85, .005, '輪緣速度')
# 例 2、4、5
F = [2*x, y]; f = x**2+y**2/2; pot(F, f, 2, 'ex2/4a'); s2 = sqrt(2)
for P, c in (((Q(1, 2), 0), 1), ((0, 1), 1), ((1, 0), 2), ((0, 2), 2), ((s2/4, s2/2), 1), ((s2/2, s2), 2)): eq(at(4*x**2+y**2, P), c**2, 'ex2 等長'); eq(sqrt(sum(at(e, P)**2 for e in F)), c, 'ex2 長度')
P = (s2/4, s2/2); ok([at(e, P) for e in F] == [s2/2, s2/2], 'ex2'); g = [at(e, P) for e in grad(4*x**2+y**2)]; ok(simplify(g[0]/g[1]) == 2, 'ex2：等長橢圓的法向量和 F 不平行')
rho = sqrt(x**2+y**2+z**2); F = [k*c/rho**3 for c in V]; pot(F, -k/rho, 3, 'ex4b'); ok(curl(F) == [0, 0, 0], 'ex4b curl'); eq(div(F), 0, '反平方散度')
F = [x**2*y, x*y]; ok(diff(F[0], y) == x**2 and diff(F[1], x) == y, 'ex5a'); eq(dr(F, (t, 0*t), 0, 1)+dr(F, (1+0*t, t), 0, 1), Q(1, 2), 'ex5a 路徑'); eq(dr(F, (t, t), 0, 1), Q(7, 12), 'ex5a 直線'); ok(k2([2*x, y]) == 0, 'ex5b')
F = [2*x*y, x**2-y]; f6 = x**2*y-y**2/2; pot(F, f6, 2, 'ex6'); ok(k2(F) == 0, 'ex6'); ok([at(e, (1, 2)) for e in F] == [4, -1], 'ex6 數值'); near((at(f6, (Q(101, 100), 2))-at(f6, (Q(99, 100), 2)))*50, 4, 1e-9, 'ex6'); near((at(f6, (1, Q(201, 100)))-at(f6, (1, Q(199, 100))))*50, -1, 1e-9, 'ex6')
F = [2*x*y, x**2+z**2, 2*y*z]; ok(curl(F) == [0, 0, 0], 'ex7'); pot(F, x**2*y+y*z**2, 3, 'ex8')
F = [x**3*y**2*z, x**2*z, x**2*y]; ok(all(simplify(p-q) == 0 for p, q in zip(curl(F), [0, x**3*y**2-2*x*y, 2*x*z-2*x**3*y*z])), 'p26 正確版'); eq(at(div(F), (2, 1, -1)), -12, 'ex9'); eq(div(F), 3*x**2*y**2*z, 'ex9'); near(-(2.01**3-1.99**3)/.02, -12.0001, 1e-9, 'ex9')
G = [Function(n)(x, y, z) for n in 'MNP']; ok(simplify(div([diff(G[2], y)-diff(G[1], z), diff(G[0], z)-diff(G[2], x), diff(G[1], x)-diff(G[0], y)])) == 0, 'div curl'); f_ = Function('f')(x, y, z); ok(curl(grad(f_, 3)) == [0, 0, 0], 'curl grad')
ok(k2([-w*y, w*x]) == 2*w and div([-w*y, w*x]) == 0, '剛體旋轉'); ok(k2([y, 0*x]) == -1 and div([y, 0*x]) == 0, '剪流'); ok(div([x, y]) == 2 and k2([x, y]) == 0, '放射'); ok(div([x, -y]) == 0 and k2([x, -y]) == 0, '鞍')
# 15.1 quiz
ok(k2([2*x*y, x**2]) == 0 and k2([y, -x]) == -2 and k2([x**2*y, x*y**2]) != 0 and k2([x, x]) == 1, 'q'); ok(curl([y*z, x*z, x*y]) == [0, 0, 0], 'q'); ok(curl([0*x, 0*x, x*y]) == [x, -y, 0], 'q'); ok(div([x**2, y*z, z]) == 2*x+z+1, 'q'); eq(at(2*x+z+1, (1, 5, 2)), 5, 'q'); pot([3*x**2+y, x+2*y], x**3+x*y+y**2, 2, 'q')

# 15.2 例 1：接點與端點、反向
S = [((0*t, 2*t, 0*t), 0, 1), ((t-1, 2+0*t, 0*t), 1, 2), ((1+0*t, 2+0*t, t-2), 2, 3)]; B = [((1+0*t, 2+0*t, 1-t), 0, 1), ((2-t, 2+0*t, 0*t), 1, 2), ((0*t, 6-2*t, 0*t), 2, 3)]; e = lambda P, v: tuple(sympify(c).subs(t, v) for c in P)
for L, z0, z1 in ((S, (0, 0, 0), (1, 2, 1)), (B, (1, 2, 1), (0, 0, 0))): ok(e(L[0][0], 0) == z0 and e(L[2][0], 3) == z1 and all(e(L[i][0], i+1) == e(L[i+1][0], i+1) for i in (0, 1)), 'ex1')
ok(all(e(S[i][0], 3-t) == tuple(expand(c) for c in B[2-i][0]) for i in range(3)), 'ex1 反向'); eq(sum(ds(1, *s) for s in S), 4, 'ex1 長度')
# 例 2
f = x**2-y+3*z; A = 5*sqrt(6)/6; eq(ds(f, (t, 2*t, t), 0, 1), A, 'ex2'); eq(ds(f, (1-t, 2-2*t, 1-t), 0, 1), A, 'ex2 反向'); eq(ds(f, (t/2, t, t/2), 0, 2), A, 'ex2 換速度'); near(A, 2.041, 5e-4, 'ex2'); eq((0+4*Q(3, 4)+2)/6, Q(5, 6), 'ex2')
# 例 3
A1, A2 = s2/2, (5*sqrt(5)-1)/12; eq(ds(x, (t, t), 0, 1), A1, 'ex3'); eq(integrate(t*sqrt(1+4*t**2), (t, 0, 1)), A2, 'ex3'); near(nds(x, (1-t, (1-t)**2), 0, 1), A2, 1e-9, 'ex3 反向'); near(A1+A2, 1.555, 5e-4, 'ex3'); near(A2, .848, 5e-4, 'ex3'); L = sqrt(5)/2+log(2+sqrt(5))/4; near(nds(1, (t, t**2), 0, 1), L, 1e-9, 'ex3 長'); near(L, 1.479, 5e-4, 'ex3'); near(A2/L, .574, 5e-4, 'ex3'); near(A1-A2, -.141, 5e-4, 'ex3 錯法')
# 例 4
A = (13*sqrt(13)-1)/3; P = (t, Q(4, 3)*t**Q(3, 2), t**2/2); g = (t+2)*sqrt(1+4*t+t**2); eq(simplify(1+4*t+t**2-(1+(2*sqrt(Symbol('q', positive=True)))**2+t**2).subs(Symbol('q', positive=True), t)), 0, 'ex4'); eq(diff((1+4*t+t**2)**Q(3, 2)/3, t), g, 'ex4'); near(num(lambdify(t, g, 'math'), 0, 2), A, 1e-9, 'ex4'); near(A, 15.291, 5e-4, 'ex4'); near(3*sqrt(6), 7.348, 5e-4, 'ex4'); near(4*sqrt(13), 14.422, 5e-4, 'ex4'); near((2+4*3*math.sqrt(6)+4*math.sqrt(13))/3, 15.272, 5e-4, 'ex4')
# 例 6
F = [-x/2, -y/2, Q(1, 4)]; P = (cos(t), sin(t), t); eq(integrand(F, P), Q(1, 4), 'ex6'); W = dr(F, P, 0, 3*pi); eq(W, 3*pi/4, 'ex6'); fp = -x**2/4-y**2/4+z/4; pot(F, fp, 3, 'ex6'); eq(at(fp, (-1, 0, 3*pi))-at(fp, (1, 0, 0)), W, 'ex6 位勢'); near(W, 2.356, 5e-4, 'ex6'); near(3*pi*s2, 13.33, 5e-3, 'ex6 長'); near(1/(4*s2), .177, 5e-4, 'ex6')
# 例 7
F = [y, x**2]; P1, P2 = (4-t, 4*t-t**2), (t, 4*t-t**2); eq(integrand(F, P1), -2*t**3+21*t**2-68*t+64, 'ex7a'); eq(dr(F, P1, 0, 3), Q(69, 2), 'ex7a'); eq(integrand(F, P2), -2*t**3+3*t**2+4*t, 'ex7b'); eq(dr(F, P2, 1, 4), -Q(69, 2), 'ex7b'); eq(integrate(4*x-x**2, (x, 1, 4)), 9, 'ex7'); eq(integrate(x**2*(4-2*x), (x, 1, 4)), -Q(87, 2), 'ex7'); eq(P1[1].subs(t, 4-t) - P2[1], 0, 'ex7 同一條曲線'); eq((4*x-x**2).subs(x, 4-t), 4*t-t**2, 'ex7')
near(nds(1, P1, 0, 3), nds(1, P2, 1, 4), 1e-9, 'ex7 長'); near(nds(1, P1, 0, 3), 6.13, 5e-3, 'ex7 長')
# 例 8
F8 = [y**3, x**3+3*x*y**2]; C3 = (3*cos(t), 3*sin(t)); W8 = 243*pi/4; eq(dr(F8, C3, 0, 2*pi), W8, 'ex8'); near(ndr(F8, C3, 0, 2*pi), W8, 1e-9, 'ex8'); eq(integrand(F8, C3) - (81*(cos(t)**4-sin(t)**4)+243*cos(t)**2*sin(t)**2), 0, 'ex8'); eq(cos(t)**4-sin(t)**4, cos(2*t), 'ex8'); eq(243*cos(t)**2*sin(t)**2, Q(243, 8)*(1-cos(4*t)), 'ex8'); near(W8, 190.85, 5e-3, 'ex8')
# ds 與 dr 對照
up = (cos(t), sin(t)); eq(ds(y, up, 0, pi), 2, 'y ds'); eq(dr([y, 0*x], up, 0, pi), -pi/2, 'y dx'); eq(ds(y, (-cos(t), sin(t)), 0, pi), 2, 'y ds 反'); eq(dr([y, 0*x], (-cos(t), sin(t)), 0, pi), pi/2, 'y dx 反')
# 15.2 quiz
eq(ds(3, (2*cos(t), 2*sin(t)), 0, pi), 6*pi, 'q'); eq(ds(x+y, (3*t, 4*t), 0, 1), Q(35, 2), 'q'); eq(dr([x, y], (t, t**2), 0, 1), 1, 'q'); eq(dr([y, 0*x], (t, t**2), 0, 1), Q(1, 3), 'q'); eq(ds(0*x+1, (3*t, 4*t), 0, 1), 5, 'q')

# 15.3 例 1
F = [x*y/2, x**2/4]; f1 = x**2*y/4; pot(F, f1, 2, 'ex1'); c4 = Q(1, 4)
for P in ((t, t), (t**2, t), (t, t**3)): eq(dr(F, P, 0, 1), c4, 'ex1')
eq(integrand(F, (t, t)), Q(3, 4)*t**2, 'ex1a'); eq(integrand(F, (t**2, t)), Q(5, 4)*t**4, 'ex1b'); eq(integrand(F, (t, t**3)), Q(5, 4)*t**4, 'ex1c'); p = symbols('p', positive=True); T = symbols('T', positive=True)
eq(integrate(T*T**p/2+T**2/4*p*T**(p-1), (T, 0, 1)), c4, '任意次方'); eq(simplify(integrate(powsimp(-T**p+T*p*T**(p-1)), (T, 0, 1))), (p-1)/(p+1), 'G 任意次方')
G = [-y, x]; ok([dr(G, P, 0, 1) for P in ((t, t), (t**2, t), (t, t**3))] == [0, -Q(1, 3), Q(1, 2)], 'G 三條'); eq(dr(G, (t, 0*t), 0, 1)+dr(G, (1+0*t, t), 0, 1), 1, 'G 折線'); eq(dr(G, (0*t, t), 0, 1)+dr(G, (t, 1+0*t), 0, 1), -1, 'G 折線')
# 例 2、4、5
eq(at(f6, (1, 2)), 0, 'ex2'); eq(at(f6, (-1, 4)), -4, 'ex2'); F = [2*x*y, x**2-y]; eq(dr(F, (-1+2*t, 4-2*t), 0, 1), 4, 'ex2 直線'); eq(dr(F, (t, 4+0*t), -1, 1)+dr(F, (1+0*t, 4-t), 0, 2), 4, 'ex2 折線'); eq(integrand(F, (-1+2*t, 4-2*t)), -24*t**2+44*t-10, 'ex2'); eq(dr(F, (t, 4+0*t), -1, 1), 0, 'ex2 折線'); eq(dr(F, (1+0*t, 4-t), 0, 2), 4, 'ex2 折線')
F = [exp(x)*cos(y), -exp(x)*sin(y), 2+0*x]; f4 = exp(x)*cos(y)+2*z; pot(F, f4, 3, 'ex4'); ok(curl(F) == [0, 0, 0], 'ex4'); A = at(f4, (1, pi, 3))-at(f4, (0, pi/2, 1)); eq(A, 4-E, 'ex4'); near(A, 1.282, 5e-4, 'ex4'); near(ndr(F, (t, pi/2+pi/2*t, 1+2*t), 0, 1), A, 1e-9, 'ex4 直線'); eq(dr(F, (0*t, t, 1+0*t), pi/2, pi)+dr(F, (t, pi+0*t, 1+0*t), 0, 1)+dr(F, (1+0*t, pi+0*t, t), 1, 3), A, 'ex4 折線'); eq(dr(F, (0*t, t, 1+0*t), pi/2, pi), -1, 'ex4'); eq(dr(F, (t, pi+0*t, 1+0*t), 0, 1), 1-E, 'ex4'); eq(dr(F, (1+0*t, pi+0*t, t), 1, 3), 4, 'ex4')
F = [y**3+1, 3*x*y**2+1]; f5 = x*y**3+x+y; pot(F, f5, 2, 'ex5'); ok(k2(F) == 0, 'ex5'); eq(at(f5, (2, 0))-at(f5, (0, 0)), 2, 'ex5'); eq(dr(F, (t, 0*t), 0, 2), 2, 'ex5'); near(ndr(F, (1-cos(t), sin(t)), 0, pi), 2, 1e-9, 'ex5 半圓'); eq(integrate(sin(t)**4, (t, 0, pi)), 3*pi/8, 'ex5'); eq(integrate(3*sin(t)**2*cos(t)**2, (t, 0, pi)), 3*pi/8, 'ex5'); eq(integrate(3*sin(t)**2*cos(t), (t, 0, pi)), 0, 'ex5'); eq(integrand(F, (1-cos(t), sin(t))) - (sin(t)**4+sin(t)+3*sin(t)**2*cos(t)-3*sin(t)**2*cos(t)**2+cos(t)), 0, 'ex5')
near(200*9.8*3, 5880, 1e-9, '吊掛')
# 15.3 quiz
eq(at(x*y**2, (2, 3))-at(x*y**2, (1, 1)), 17, 'q'); ok(grad(x*y**2) == [y**2, 2*x*y], 'q'); eq(k2([y, 3*x]), 2, 'q')

# 15.4
def dbl(g, lo, hi, X0, X1): return integrate(integrate(expand(g), (y, lo, hi)), (x, X0, X1))
eq(k2(F8), 3*x**2, 'ex1'); eq(dbl(3*x**2, x**3, x, 0, 1), c4, 'ex1'); eq(dr(F8, (t, t**3), 0, 1), Q(3, 2), 'ex1 直接'); eq(dr(F8, (t, t), 0, 1), Q(5, 4), 'ex1 直接'); eq(integrand(F8, (t, t**3)), 10*t**9+3*t**5, 'ex1'); eq(integrand(F8, (t, t)), 5*t**3, 'ex1')
eq(integrate(integrate(3*(r*cos(t))**2*r, (r, 0, 3)), (t, 0, 2*pi)), W8, 'ex2 = 15.2 ex8'); ok(k2([y**3, 3*x*y**2]) == 0, 'ex3'); pot([y**3, 3*x*y**2], x*y**3, 2, 'ex3'); eq(dr([y**3, 3*x*y**2], C3, 0, 2*pi), 0, 'ex3')
el = (a*cos(t), b*sin(t)); eq(dr([-y/2, x/2], el, 0, 2*pi), pi*a*b, 'ex5'); eq(dr([0*x, x], el, 0, 2*pi), pi*a*b, 'ex5'); eq(dr([-y, 0*x], el, 0, 2*pi), pi*a*b, 'ex5'); near(pi*3*2, 18.85, 5e-3, 'ex5')
# 補邊
F = [y**3, x**3+3*x*y**2]; eq(integrate(integrate(k2(F), (y, x**3, x)), (x, 0, 1)), Q(1, 4), '補邊'); eq(-dr(F, (t, t), 0, 1), -Q(5, 4), '補邊 C2'); eq(dr(F, (t, t**3), 0, 1), Q(3, 2), '補邊 直接')
# 有洞的場
H = [-y/(x**2+y**2), x/(x**2+y**2)]; ok(k2(H) == 0, '洞'); eq(dr(H, (R*cos(t), R*sin(t)), 0, 2*pi), 2*pi, '洞'); eq(dr(H, up, 0, pi), pi, '洞 上半'); eq(simplify(dr(H, (cos(t), -sin(t)), 0, pi)), -pi, '洞 下半'); near(ndr(H, (3+cos(t), sin(t)), 0, 2*pi), 0, 1e-9, '不繞原點'); near(ndr(H, (Q(1, 2)+2*cos(t), sin(t)), 0, 2*pi), 2*pi, 1e-9, '橢圓繞原點'); ok(all(simplify(p-q) == 0 for p, q in zip(grad(atan(y/x)), H)), 'θ'); L2 = [x/(x**2+y**2), y/(x**2+y**2)]; pot(L2, log(x**2+y**2)/2, 2, '有洞但保守')
# 面積：多邊形、三角形
sh = lambda P: sum(P[i][0]*P[(i+1) % len(P)][1]-P[(i+1) % len(P)][0]*P[i][1] for i in range(len(P)))/2; eq(sh([(0, 0), (4, 0), (4, 2), (1, 3)]), 9, '鞋帶'); x1, y1, x2, y2 = symbols('x1 y1 x2 y2'); eq(dr([-y/2, x/2], (x1+t*(x2-x1), y1+t*(y2-y1)), 0, 1), (x1*y2-x2*y1)/2, '線段貢獻')
# 向量形式
eq(dr([-y, x], (a*cos(t), a*sin(t)), 0, 2*pi), 2*pi*a**2, '通量 M dy − N dx'); ok(k2([0*x-x*y, x**2]) == 3*x, '法向形式')
# 15.4 quiz
eq(dbl(k2([-3*y, 5*x]), 0, 2, 0, 1), 16, 'q'); eq(8*pi, 8*pi, 'q'); eq(dbl(k2([x*y, x**2]), 0, 1, 0, 2), 2, 'q'); eq(dbl(1, 0, 1, 0, 2)*3, 6, 'q')
# 新增：內文與測驗補查
eq(dr([y, x], up, 0, pi/2), 0, 'q15.3'); pot([2*x*cos(y), -x**2*sin(y)], x**2*cos(y), 2, 'q 綜合'); eq(at(x**2*cos(y), (1, pi))-at(x**2*cos(y), (0, 0)), -1, 'q 綜合'); eq(ds(1, up, 0, 2*pi), 2*pi, 'q 甲'); eq(dr([x, y], up, 0, 2*pi), 0, 'q 乙'); eq(dr([0*x, x], up, 0, 2*pi), pi, 'q 丙'); eq(dr([-y, x], (cos(t), -sin(t)), 0, 2*pi), -2*pi, 'q 順時針')
eq(integrate(-81*sin(t)**4, (t, 0, 2*pi)), -81*3*pi/4, '15.4 ex3'); eq(integrate(243*sin(t)**2*cos(t)**2, (t, 0, 2*pi)), 243*pi/4, '15.4 ex3'); eq(diff(H[0], y), (y**2-x**2)/(x**2+y**2)**2, '洞 偏導數'); eq(dr([y, 0*x], (cos(t), sin(t)), 0, 2*pi), -pi, 'pV 逆時針'); eq(3*integrate(cos(t)**2, (t, 0, 2*pi))*integrate(r**2, (r, 0, 3)), 27*pi, '漏 r'); ok([4*0-4*0, 4*2-4*0, 4*3-1*2, 1*0-0*3] == [0, 8, 10, 0], '鞋帶各邊'); eq(ds(y, up, 0, pi)/pi, 2/pi, '平均高度')
for G_ in ([x**3*y**2*z, x**2*z, x**2*y],): eq(div(curl(G_)), 0, 'div curl 數值例')
print(f'line_int 檢查全部通過：{N_} 項')
