#!/usr/bin/env python3
"""content/partial.md 的數學核對：.venv/bin/python checks/partial_check.py
極限不存在：找兩條路徑的不同極限。極限存在：驗證頁面寫的上界，並在密集網格上數值確認。"""
import math, pathlib, re
import numpy as np
import sympy as sp
from sympy import Rational as Q, cos, sin, exp, log, sqrt, pi, oo, limit, diff, simplify, symbols

x, y, z, w = symbols('x y z w', real=True); t = symbols('t', positive=True); m = symbols('m', real=True)
r = symbols('r', positive=True); th = symbols('theta', real=True); h, k = symbols('h k', real=True); u = symbols('u', real=True)
N = 0
def ok(c, name):
    global N
    assert bool(c), name
    N += 1
def eq(a, b, name): ok(simplify(sp.sympify(a) - sp.sympify(b)) == 0, f'{name}: {a} != {b}')
def near(a, b, tol, name): ok(abs(float(a) - float(b)) <= tol, f'{name}: {float(a)} vs {float(b)}')
def path(f, X, Y, val, name, d='+'):
    """沿 (X(t),Y(t))、t→0 的極限"""
    g = simplify(sp.sympify(f).subs({x: X, y: Y}, simultaneous=True)); L = limit(g, t, 0, d); ok(L == val or simplify(L - val) == 0, f'{name}: 路徑極限 {L} != {val}')
TH = np.linspace(-np.pi, np.pi, 4001); RR = np.logspace(-6, 0, 25)
def bound(f, b, name, L=0, rmax=1.0):
    """在 r=1e-6…rmax 的圓上，|f-L| ≤ b(X,Y)（逐點），且 b 的圓上最大值隨 r 趨近 0"""
    mx = []
    for R in RR[RR <= rmax]:
        X, Y = R*np.cos(TH), R*np.sin(TH); F = np.abs(f(X, Y) - L); B = b(X, Y)
        ok(np.all(F <= B*(1 + 1e-6) + 1e-9), f'{name}: 上界在 r={R} 不成立'); mx.append(B.max())
    ok(mx[0] < 1e-4 and all(p <= q*(1 + 1e-9) for p, q in zip(mx, mx[1:])), f'{name}: 上界沒有趨近 0')

# ---------------------------------------------------------------- 13.1 講義例題
# 例 1a：定義域 x²+y²≥9 且 x≠0；表格內的點
fa = lambda X, Y: sqrt(X**2 + Y**2 - 9)/X
ok(fa(3, 0) == 0, '13.1#1a (3,0)'); ok(fa(1, 3) == 1, '13.1#1a (1,3)'); eq(fa(-4, 0), -sqrt(7)/4, '13.1#1a (-4,0)'); near(-math.sqrt(7)/4, -0.661, 6e-4, '13.1#1a')
ok(1 + 1 - 9 == -7 and 0 + 16 - 9 == 7, '13.1#1a 被排除的點')
# 例 1b：開球內部
gb = lambda X, Y, Z: X/sqrt(9 - X**2 - Y**2 - Z**2)
eq(gb(1, 1, 1), 1/sqrt(6), '13.1#1b'); near(1/math.sqrt(6), 0.408, 5e-4, '13.1#1b'); ok(9 - 9 == 0 and 9 - 27 == -18, '13.1#1b 排除點')
# 例 2：橢球面上半
f2 = sqrt(16 - 4*x**2 - y**2)
eq(f2.subs({x: 0, y: 0}), 4, '13.1#2'); eq(f2.subs({x: 2, y: 0}), 0, '13.1#2'); eq(f2.subs({x: 0, y: 4}), 0, '13.1#2'); eq(f2.subs({x: 1, y: 2}), 2*sqrt(2), '13.1#2')
eq(x**2/4 + y**2/16 + (16 - 4*x**2 - y**2)/16, 1, '13.1#2 標準式'); near(2*math.sqrt(2), 2.828, 5e-4, '13.1#2')
eq(f2.subs({x: 0, y: 2*sqrt(3)}), 2, '13.1#2 z=2 截痕 y 半軸'); eq(f2.subs({x: sqrt(3), y: 0}), 2, '13.1#2 z=2 截痕 x 半軸')
c = symbols('c', nonnegative=True)   # 值域：每個 c∈[0,4] 都取得到：f(0,√(16-c²))=c
eq(f2.subs({x: 0, y: sqrt(16 - c**2)}), c, '13.1#2 值域')
# 例 3：半徑表
for cc, rad in zip(range(9), (8, 7.94, 7.75, 7.42, 6.93, 6.24, 5.29, 3.87, 0)): near(math.sqrt(64 - cc*cc), rad, 5e-3, f'13.1#3 c={cc}')
near(8 - math.sqrt(63), 0.06, 5e-3, '13.1#3 間距'); near(math.sqrt(15), 3.87, 5e-3, '13.1#3 間距')
ok(64 - 36 - 9 == 19, '13.1#3'); eq(sqrt(64 - 16 - 16), 4*sqrt(2), '13.1#3 驗算點 (4,4)'); near(4*math.sqrt(2), 5.657, 5e-4, '13.1#3')
# 例 4：頂點與漸近線
eq((y**2 - x**2).subs({x: 0, y: 2}), 4, '13.1#4'); eq((y**2 - x**2).subs({x: 3, y: 0}), -9, '13.1#4'); eq((y**2 - x**2).subs({x: 1, y: sqrt(5)}), 4, '13.1#4'); eq((y - x)*(y + x), y**2 - x**2, '13.1#4')
# 例 6：半軸 √c/2, √c, √c
F6 = 4*x**2 + y**2 + z**2
eq(F6.subs({x: sqrt(c)/2, y: 0, z: 0}), c, '13.1#6'); eq(F6.subs({x: 0, y: sqrt(c), z: 0}), c, '13.1#6'); ok(F6.subs({x: 1, y: 2, z: 2}) == 12, '13.1#6'); ok(F6.subs({x: 2, y: 0, z: 0}) == 16 and F6.subs({x: 1, y: 0, z: 0}) == 4, '13.1#6')

# ---------------------------------------------------------------- 13.2 講義例題
f3 = 5*x**2*y/(x**2 + y**2); n3 = lambda X, Y: 5*X*X*Y/(X*X + Y*Y)
bound(lambda X, Y: X, lambda X, Y: np.hypot(X, Y), '13.2#1 |x-a| ≤ 距離')
ok(f3.subs({x: 1, y: 2}) == 2, '13.2#2')
for p, v in (((1.1, 2.1), 2.2607), ((1.01, 2.01), 2.0260), ((0.99, 1.99), 1.9740), ((1.001, 2.001), 2.0026)): near(n3(*p), v, 6e-5, f'13.2#2 {p}')
bound(n3, lambda X, Y: 5*np.abs(Y), '13.2#3 上界 5|y|'); eq(f3.subs({x: r*cos(th), y: r*sin(th)}), 5*r*cos(th)**2*sin(th), '13.2#3 極座標')
for R, v in ((1, 1.9245), (0.1, 0.19245), (0.01, 0.019245)): near(np.abs(n3(R*np.cos(TH), R*np.sin(TH))).max(), v, 2e-4*R + 1e-6, '13.2#3 圓上最大值')
eq(5*Q(2, 3)*sqrt(Q(1, 3)), 10/(3*sqrt(3)), '13.2#3 10/(3√3)')
f4 = ((x**2 - y**2)/(x**2 + y**2))**2
path(f4, t, 0, 1, '13.2#4 x 軸'); path(f4, t, t, 0, '13.2#4 y=x'); path(f4, t, m*t, ((1 - m**2)/(1 + m**2))**2, '13.2#4 y=mx'); eq(f4.subs({x: r*cos(th), y: r*sin(th)}), cos(2*th)**2, '13.2#4 極座標')
eq(((1 - 4)/sp.Integer(5))**2, Q(9, 25), '13.2#4 m=2')
f5 = (x - 2*y)/(x**2 + y**2)
path(f5, t, 0, oo, '13.2#5a 右'); ok(limit(f5.subs({x: -t, y: 0}), t, 0, '+') == -oo, '13.2#5a 左'); ok(simplify(f5.subs({x: 2*t, y: t})) == 0, '13.2#5a x=2y')
g5 = 2/(y - x**2); ok(limit(g5.subs({x: 1, y: 1 + t}), t, 0, '+') == oo and limit(g5.subs({x: 1, y: 1 - t}), t, 0, '+') == -oo, '13.2#5b'); ok(g5.subs({x: 1, y: 3}) == 1 and g5.subs({x: 0, y: 1}) == 2, '13.2#5b 值')
g6 = 1/(x**2 + y**2 - z); ok(g6.subs({x: 1, y: 1, z: 1}) == 1 and g6.subs({x: 0, y: 0, z: 2}) == -Q(1, 2), '13.2#6'); ok(limit(g6.subs({x: 1, y: 1, z: 2 - t}), t, 0, '+') == oo, '13.2#6'); ok(limit(g6.subs({x: 1, y: 1, z: 2 + t}), t, 0, '+') == -oo, '13.2#6')
ok(limit(1/r**2, r, 0, '+') == oo, '1/(x²+y²)')

# 反例 x²y/(x⁴+y²)：所有直線極限 0，拋物線 y=kx² 為 k/(1+k²)
P = x**2*y/(x**4 + y**2); nP = lambda X, Y: X*X*Y/(X**4 + Y*Y)
path(P, t, m*t, 0, 'P 直線（m 一般）'); path(P, 0, t, 0, 'P y 軸'); path(P, t, 0, 0, 'P x 軸（m=0）'); path(P, t, t**2, Q(1, 2), 'P y=x²'); path(P, t, m*t**2, m/(1 + m**2), 'P y=mx²'); path(P, t, 2*t**2, Q(2, 5), 'P y=2x²')
eq(P.subs({x: r*cos(th), y: r*sin(th)}), r*cos(th)**2*sin(th)/(r**2*cos(th)**4 + sin(th)**2), 'P 極座標')
tP = sp.Symbol('tP', positive=True)
for R in (1, .5, .1, .01, .001):       # 圓上最大值恆為 1/2：|x²y| ≤ (x⁴+y²)/2，等號在 y=x²
    X = math.sqrt((-1 + math.sqrt(1 + 4*R*R))/2); near(math.hypot(X, X*X), R, 1e-12, 'P 等號點在圓上'); near(nP(X, X*X), .5, 1e-9, 'P 圓上最大值 1/2')
    ok(np.abs(nP(R*np.cos(TH), R*np.sin(TH) + 1e-300)).max() <= .5 + 1e-12, 'P ≤ 1/2')
for R, v in ((.1, .1467), (.01, .0150), (.001, .0015)): near(nP(R*math.cos(math.pi/6), R*math.sin(math.pi/6)), v, 6e-5, 'P θ=30°')

# ---------------------------------------------------------------- 13.3 講義例題
f = 3*x - x**2*y**2 + 2*x**3*y; eq(diff(f, x), 3 - 2*x*y**2 + 6*x**2*y, '13.3#1a fx'); eq(diff(f, y), -2*x**2*y + 2*x**3, '13.3#1a fy'); ok(diff(f, x).subs({x: 1, y: 2}) == 7 and diff(f, y).subs({x: 1, y: 2}) == -2, '13.3#1a (1,2)')
ok(f.subs({x: 1, y: 2}) == 3, '13.3#1a f(1,2)'); near((f.subs({x: 1.001, y: 2}) - 3)/.001, 7.008, 1e-3, '13.3#1a 差商'); near((f.subs({x: 1, y: 2.001}) - 3)/.001, -2.001, 1e-6, '13.3#1a 差商')
f = log(x)*sin(x**2*y); eq(diff(f, x), sin(x**2*y)/x + 2*x*y*log(x)*cos(x**2*y), '13.3#1b fx'); eq(diff(f, y), x**2*log(x)*cos(x**2*y), '13.3#1b fy')
eq(diff(f, x).subs({x: 1, y: pi/2}), 1, '13.3#1b (1,π/2)'); near((f.subs({x: 1.001, y: pi/2}) - 0)/.001, 0.9995, 2e-4, '13.3#1b 差商'); eq(diff(f, y).subs(x, 1), 0, '13.3#1b fy(1,y)')
f = x*exp(x**2*y); eq(diff(f, x), exp(x**2*y)*(1 + 2*x**2*y), '13.3#2'); eq(diff(f, y), x**3*exp(x**2*y), '13.3#2'); P2 = {x: 1, y: log(2)}
eq(diff(f, x).subs(P2), 2 + 4*log(2), '13.3#2'); near(2 + 4*math.log(2), 4.7726, 5e-5, '13.3#2'); eq(diff(f, y).subs(P2), 2, '13.3#2')
near((f.subs({x: 1.001, y: log(2)}) - 2)/.001, 4.7787, 5e-5, '13.3#2 差商'); near((f.subs({x: 1, y: log(2) + Q(1, 1000)}) - 2)/.001, 2.001, 1e-4, '13.3#2 差商')
f = -x**2/2 - y**2 + Q(25, 8); P3 = {x: Q(1, 2), y: 1}; ok(f.subs(P3) == 2 and diff(f, x).subs(P3) == -Q(1, 2) and diff(f, y).subs(P3) == -2, '13.3#3')
eq(f.subs(y, 1), Q(17, 8) - x**2/2, '13.3#3 截線'); eq(f.subs(x, Q(1, 2)), 3 - y**2, '13.3#3 截線'); near((f.subs({x: .6, y: 1}) - 2)/.1, -.55, 1e-9, '13.3#3'); near((f.subs({x: .5, y: 1.1}) - 2)/.1, -2.1, 1e-9, '13.3#3')
f = 1 - (x - 1)**2 - (y - 2)**2; ok(all(diff(f, v).subs({x: 1, y: 2}) == 0 for v in (x, y)) and f.subs({x: 1, y: 2}) == 1, 'ee13 13.3#4'); near(f.subs({x: 1.1, y: 2}), .99, 1e-9, 'ee13 #4'); eq((f.subs({x: 1 + h, y: 2}) - 1)/h, -h, 'ee13 #4 差商')
a, b = symbols('a b', positive=True); A = a*b*sin(th); S = {a: 10, b: 20, th: pi/6}
eq(diff(A, a).subs(S), 10, 'ee13 13.3#5a'); eq(diff(A, th).subs(S), 100*sqrt(3), 'ee13 13.3#5b'); eq(A.subs(S), 100, 'ee13 #5'); near(100*math.sqrt(3), 173.205, 1e-3, 'ee13 #5')
near(11*20*.5 - 100, 10, 1e-12, 'ee13 #5a 驗算'); near((200*math.sin(math.pi/6 + .01) - 100)/.01, 172.70, 6e-3, 'ee13 #5b 驗算'); near(100*math.sqrt(3)*math.pi/180, 3.02, 5e-3, 'ee13 #5 每度')
eq(diff(x*y + y*z**2 + x*z, z), 2*y*z + x, '13.3#6a'); eq(diff(z*sin(x*y**2 + 2*z), z), sin(x*y**2 + 2*z) + 2*z*cos(x*y**2 + 2*z), '13.3#6b'); eq(diff((x + y + z)/w, w), -(x + y + z)/w**2, '13.3#6c')
f = x*y + y*z**2 + x*z; ok(f.subs({x: 1, y: 2, z: 3}) == 23 and diff(f, z).subs({x: 1, y: 2, z: 3}) == 13, '13.3#6a 點'); near((f.subs({x: 1, y: 2, z: 3.01}) - 23)/.01, 13.02, 1e-6, '13.3#6a 差商'); f = (x + y + z)/w; near((f.subs({x: 1, y: 2, z: 3, w: 2.01}) - 3)/.01, -1.4925, 1e-4, '13.3#6c 差商')
eq(diff(z*sin(x*y**2 + 2*z), z).subs({x: 0, z: 0}), 0, '13.3#6b 點'); near(.01*math.sin(.02)/.01, .02, 1e-5, '13.3#6b 差商')
f = 3*x*y**2 - 2*y + 5*x**2*y**2; eq(diff(f, x), 3*y**2 + 10*x*y**2, '13.3#7'); eq(diff(f, y), 6*x*y - 2 + 10*x**2*y, '13.3#7'); eq(diff(f, x, 2), 10*y**2, '13.3#7'); eq(diff(f, y, 2), 6*x + 10*x**2, '13.3#7'); eq(diff(f, x, y), 6*y + 20*x*y, '13.3#7'); eq(diff(f, y, x), 6*y + 20*x*y, '13.3#7'); ok(diff(f, x, y).subs({x: -1, y: 2}) == -28, '13.3#7')
fx = diff(f, x); ok(fx.subs({x: -1, y: 2}) == -28, '13.3#7 fx(-1,2)'); near((fx.subs({x: -1, y: 2.01}) + 28)/.01, -28.07, 1e-6, '13.3#7 差商')
f = y*exp(x) + x*log(z); eq(diff(f, x), y*exp(x) + log(z), '13.3#8'); eq(diff(f, z), x/z, '13.3#8'); eq(diff(f, z, 2), -x/z**2, '13.3#8')
for v in ((x, z), (z, x)): eq(diff(f, *v), 1/z, '13.3#8 二階')
for v in ((x, z, z), (z, x, z), (z, z, x)): eq(diff(f, *v), -1/z**2, '13.3#8 三階')
# 混合偏導不相等的反例 xy(x²-y²)/(x²+y²)
C = x*y*(x**2 - y**2)/(x**2 + y**2); eq(limit(simplify(C.subs({x: h, y: k})/h), h, 0), -k, 'fx(0,k)=-k'); eq(limit(simplify(C.subs({x: h, y: k})/k), k, 0), h, 'fy(h,0)=h')
ok(diff(-k, k) == -1 and diff(h, h) == 1, 'fxy(0,0)=-1, fyx(0,0)=1')

# ---------------------------------------------------------------- 13.4 講義例題
f = 2*x*sin(y) - 3*x**2*y**2; eq(diff(f, x), 2*sin(y) - 6*x*y**2, '13.4#1a'); eq(diff(f, y), 2*x*cos(y) - 6*x**2*y, '13.4#1a'); W = x**2 + y**2 + z**2; ok([diff(W, v) for v in (x, y, z)] == [2*x, 2*y, 2*z], '13.4#1b')
near(f.subs({x: 1.01, y: .02}) - 0, .0392, 1e-4, '13.4#1a 驗算 Δz'); ok(diff(f, x).subs({x: 1, y: 0}) == 0 and diff(f, y).subs({x: 1, y: 0}) == 2, '13.4#1a (1,0)')
near(1.01**2 + 2.02**2 + 1.97**2 - 9, -.0186, 1e-9, '13.4#1b Δw'); near(2*.01 + 4*.02 + 4*(-.03), -.02, 1e-12, '13.4#1b dw'); near(.01**2 + .02**2 + .03**2, .0014, 1e-12, '13.4#1b 差')
f = x**2 + 3*y; eq(f.subs({x: x + h, y: y + k}, simultaneous=True) - f, 2*x*h + 3*k + h*h, '13.4#2'); near(1.1**2 + 3*2.1 - 7, .51, 1e-9, '13.4#2 驗算')
f = sqrt(4 - x**2 - y**2); I = {x: 1, y: 1}; eq(diff(f, x), -x/f, '13.4#3'); eq(diff(f, x).subs(I), -1/sqrt(2), '13.4#3'); dz = float((diff(f, x)*Q(1, 100) - diff(f, y)*Q(3, 100)).subs(I)); near(dz, .0141, 5e-5, '13.4#3 dz'); near(dz, math.sqrt(2)/100, 1e-12, '13.4#3 dz')
Dz = math.sqrt(4 - 1.01**2 - .97**2) - math.sqrt(2); near(Dz, .0137, 5e-5, '13.4#3 Δz'); near(1.01**2 + .97**2, 1.961, 1e-12, '13.4#3'); near(math.sqrt(2.039), 1.42794, 5e-6, '13.4#3'); near(dz - Dz, .00042, 5e-6, '13.4#3 誤差'); near(math.hypot(.01, .03), .0316, 5e-5, '13.4#3 距離'); near((dz - Dz)/math.hypot(.01, .03), .0133, 5e-5, '13.4#3 誤差/距離')
dz2 = dz/2; Dz2 = math.sqrt(4 - 1.005**2 - .985**2) - math.sqrt(2); near(dz2 - Dz2, .000105, 1e-6, '13.4#3 減半'); near((dz - Dz)/(dz2 - Dz2), 4, .03, '13.4#3 誤差約變 1/4')
f5 = -3*x*y/(x**2 + y**2); ok(f5.subs({x: h, y: 0}) == 0 and f5.subs({x: 0, y: h}) == 0, '13.4#5 軸上為 0'); path(f5, t, t, -Q(3, 2), '13.4#5 y=x'); path(f5, t, -t, Q(3, 2), '13.4#5 y=-x'); path(f5, t, m*t, -3*m/(1 + m**2), '13.4#5 y=mx'); eq(f5.subs({x: r*cos(th), y: r*sin(th)}), -Q(3, 2)*sin(2*th), '13.4#5 極座標')

# 四個性質的反例
g = f3; ok(g.subs({x: h, y: 0}) == 0 and g.subs({x: 0, y: h}) == 0, '連續、有偏導、不可微：偏導為 0'); path(g/sqrt(x**2 + y**2), t, t, 5/(2*sqrt(2)), '誤差/距離沿 y=x'); near(5/(2*math.sqrt(2)), 1.768, 5e-4, '5/(2√2)')
D = (x**2 + y**2)*sin(1/(x**2 + y**2)); bound(lambda X, Y: (X*X + Y*Y)*np.sin(1/(X*X + Y*Y))/np.hypot(X, Y), lambda X, Y: np.hypot(X, Y), '可微：誤差/距離 ≤ 距離')
eq(diff(D, x), 2*x*sin(1/(x**2 + y**2)) - 2*x/(x**2 + y**2)*cos(1/(x**2 + y**2)), 'fx 公式')
for n in (1, 10, 1000): X = 1/math.sqrt(2*math.pi*n); near(2*X*math.sin(1/X**2) - 2/X*math.cos(1/X**2), -2*math.sqrt(2*math.pi*n), 1e-6*n, 'fx 在原點附近無界')
ok(limit(sqrt(h**2)/h, h, 0, '+') == 1 and limit(sqrt(h**2)/h, h, 0, '-') == -1, '√(x²+y²) 沒有偏導數'); bound(lambda X, Y: np.hypot(X, Y), lambda X, Y: np.hypot(X, Y), '√(x²+y²) 連續')

# ---------------------------------------------------------------- 考古題（頁面詳解的 16 題）
R2 = x**2 + y**2; polar = {x: r*cos(th), y: r*sin(th)}
def rad(e, L, name): g = simplify(sp.sympify(e).subs(polar)); ok(not g.has(th), f'{name}: 應只含 r'); ok(simplify(limit(g, r, 0, '+') - L) == 0, name)
rad((sqrt(4 + R2) - 2)/R2, Q(1, 4), '2026-q2-3a'); near((math.sqrt(4.01) - 2)/.01, .249844, 1e-6, '2026-q2-3a 數值')
bound(lambda X, Y: (X*X + Y*Y)*np.sin(1/(X*X + Y*Y)), lambda X, Y: X*X + Y*Y, '2026-q2-3b')
rad(sin(R2)/R2, 1, '2026-final-3c'); near(math.sin(.01)/.01, .999983, 1e-6, '2026-final-3c')
f = x**2*exp(x*y); eq(diff(f, x), 2*x*exp(x*y) + x**2*y*exp(x*y), '2026-final-4a'); eq(diff(f, y), x**3*exp(x*y), '2026-final-4a'); E = {x: 1, y: 0}; ok(f.subs(E) == 1 and diff(f, x).subs(E) == 2 and diff(f, y).subs(E) == 1, '2026-final-4a'); near(1 + 2*.02 - .01, 1.03, 1e-12, '2026-final-4a'); near(1.02**2*math.exp(-.0102), 1.02984, 5e-6, '2026-final-4a 真值')
f = x**2*y**2 - x*y**3; q = sp.expand((f.subs(y, y + h) - f)/h); eq(q, x**2*(2*y + h) - x*(3*y**2 + 3*y*h + h**2), '2026-final-4d 差商'); eq(limit(q, h, 0), 2*x**2*y - 3*x*y**2, '2026-final-4d'); eq(diff(f, y), 2*x**2*y - 3*x*y**2, '2026-final-4d'); ok((2*x**2*y - 3*x*y**2).subs({x: 2, y: 1}) == 2, '2026-final-4d 點'); near((4*1.01**2 - 2*1.01**3 - 2)/.01, 1.9798, 1e-6, '2026-final-4d 差商數值')
f = 2*x/(x**2 - y**2); path(f, t, 0, oo, '2025-q2-2a'); path(f, 0, t, 0, '2025-q2-2a'); ok(limit(f.subs({x: -t, y: 0}), t, 0, '+') == -oo, '2025-q2-2a 左')
rad(R2/4*log(R2), 0, '2025-q2-2b'); near(.01/4*math.log(.01), -.0115, 5e-5, '2025-q2-2b'); near(.0001/4*math.log(.0001), -.00023, 1e-6, '2025-q2-2b')
ok(P.subs({x: h, y: 0}) == 0 and P.subs({x: 0, y: h}) == 0, '2025-q2-3a 偏導'); near(nP(.1, .01), .5, 1e-12, '2025-q2-3a')
f = 4*x**2*y/(x**3 + y**3); ok(f.subs({x: h, y: 0}) == 0 and f.subs({x: 0, y: h}) == 0, '2025-final-3a 偏導'); path(f, t, m*t, 4*m/(1 + m**3), '2025-final-3a y=mx'); path(f, t, t, 2, '2025-final-3a y=x'); path(f, t, 2*t, Q(8, 9), '2025-final-3a y=2x')
bound(lambda X, Y: (X**3 + Y**3)/(X*X + Y*Y), lambda X, Y: np.abs(X) + np.abs(Y), '2024-q2-1a 內層'); ok(sp.acos(0) == pi/2, '2024-q2-1a'); near(math.acos((.1**3 + .1**3)/.02), 1.4706, 5e-5, '2024-q2-1a 數值'); near(math.acos(.01), 1.5608, 5e-5, '2024-q2-1a 數值')
f = x*y**3/(x**2 + y**6); path(f, t**3, t, Q(1, 2), '2024-q2-1b x=y³'); path(f, t, 0, 0, '2024-q2-1b'); path(f, t, m*t, 0, '2024-q2-1b 直線'); path(f, 0, t, 0, '2024-q2-1b y 軸'); path(f, m*t**3, t, m/(1 + m**2), '2024-q2-1b x=my³')
rng = np.random.default_rng(0)                                         # 2024-q2-1c：|e^u-1| ≤ |u|e^{|u|}，|xyz| ≤ ρ³
for R in (1, .1, .01, 1e-3): V = rng.normal(size=(3, 20000)); V = R*V/np.linalg.norm(V, axis=0); U = V.prod(0); ok(np.all(np.abs(np.expm1(U))/R**2 <= R*math.exp(R**3)*(1 + 1e-12)), '2024-q2-1c 上界')
near(math.expm1(.001)/.03, .03335, 1e-5, '2024-q2-1c (0.1,0.1,0.1)')
f = ((x - 1)**2 - (y - 2)**2)/((x - 1)**2 + (y - 2)**2); path(f, 1 + t, 2, 1, '2024-final-1a'); path(f, 1, 2 + t, -1, '2024-final-1a'); path(f, 1 + t, 2 + t, 0, '2024-final-1a')
f = (x*y + y*z**2 + x*z**2)/(x**2 + y**2 + z**2); ok(limit(f.subs({x: t, y: 0, z: 0}), t, 0) == 0 and limit(simplify(f.subs({x: t, y: t, z: 0})), t, 0) == Q(1, 2), '2024-final-1c')
f = x*y/R2; eq(diff(f, x), (y**3 - x**2*y)/R2**2, '2024-q2-2a fx'); eq(simplify(diff(f, x).subs(x, 0)), 1/y, '2024-q2-2a fx(0,y)=1/y'); ok(limit((1/h - 0)/h, h, 0, '+') == oo and limit((1/h)/h, h, 0, '-') == oo, '2024-q2-2a fxy(0,0)')
f = sin(x*y)/x; eq(diff(f, x), -sin(x*y)/x**2 + y*cos(x*y)/x, '2024-final-2a'); ok(f.subs(y, 0) == 0, '2024-final-2a 原點'); near(diff(f, x).subs({x: 1, y: pi}), -math.pi, 1e-12, '2024-final-2a (1,π)')
near((math.sin(1.001*math.pi)/1.001)/.001, -3.1384, 5e-4, '2024-final-2a 差商')
# 同型題表
path(x*y/R2, t, t, Q(1, 2), '2026-q2-4a'); path(x*y/R2, t, 0, 0, '2026-q2-4a'); path(x**2/R2, t, 0, 1, '2026-final-3a'); path(x**2/R2, 0, t, 0, '2026-final-3a')
bound(lambda X, Y: X*X*np.cos(1/(X*X + Y*Y)), lambda X, Y: X*X, '2026-final-3b'); bound(lambda X, Y: X*Y*Y/(X*X + Y*Y), lambda X, Y: np.abs(X), '2024-q2-1d')
rad(3*R2/(sqrt(R2 + 4) - 2), 12, '2025-final-2c'); rad(R2/(sqrt(R2 + 1) - 1), 2, '2024-final-1d'); path(2*x*y*cos(x)/R2, t, t, 1, '2025-final-2b'); path(2*x*y*cos(x)/R2, t, 0, 0, '2025-final-2b'); path(x*y*cos(y)/R2, t, t, Q(1, 2), '2024-final-1b'); path(x*y*cos(y)/R2, t, 0, 0, '2024-final-1b')
ok(limit(sin(x)/x, x, 0) == 1 and exp(0) == 1, '2025-final-2a'); bound(lambda X, Y: np.exp(Y)*np.sinc(X/np.pi), lambda X, Y: np.expm1(np.abs(Y)) + X*X, '2025-final-2a', L=1)
# ---------------------------------------------------------------- 測驗題正解與內文其他數字
ok(1 - 2*2 == -3 and 2 - 2*1 == 0, '定義：有序'); near(math.sqrt(.06**2 + .07**2), .092, 5e-4, '13.2#1 數字')
ok(4 - 9 == -5, 'quiz 1'); ok(sqrt(25) == 5, 'quiz 2'); ok((10/.5)/(10/2) == 4, 'quiz 3'); eq((x**2 + y**2 - z).subs(z, x**2 + y**2 - c), c, 'quiz 4')
bound(lambda X, Y: X*Y*Y/(X*X + Y*Y), lambda X, Y: np.abs(X), 'quiz 6'); eq((y**2/x).subs(x, y**2), 1, 'quiz 6 錯誤選項：沿 x=y² 不趨近 0')
f = x*y**2/(x**2 + y**4); path(f, t**2, t, Q(1, 2), 'quiz 8 正解'); path(f, t, 0, 0, 'quiz 8 x 軸'); path(f, t, t, 0, 'quiz 8 y=x'); path(f, t, t**2, 0, 'quiz 8 y=x²'); path(f, t, 3*t, 0, 'quiz 8 y=3x')
eq(x**2 - y**2, (x - y)*(x + y), 'quiz 10')
eq(diff(x**2*exp(3*y), y), 3*x**2*exp(3*y), 'quiz 11'); ok(sp.cbrt(t**3)/t == 1, 'quiz 13'); f = x**3*y + sin(exp(y**2)); eq(diff(f, y, x), 3*x**2, 'quiz 15'); eq(diff(f, x, y), 3*x**2, 'quiz 15')
f = x**2*y; near(diff(f, x).subs({x: 3, y: 2})*.1 - diff(f, y).subs({x: 3, y: 2})*.2, -.6, 1e-9, 'quiz 16'); near(3.1**2*1.8 - 18, -.702, 1e-9, 'quiz 16 Δz')
f = sqrt(x**2 + y**2); eq(diff(f, x).subs({x: 3, y: 4}), Q(3, 5), 'quiz 21'); eq(diff(f, y).subs({x: 3, y: 4}), Q(4, 5), 'quiz 21'); near(5 + .6*.02 - .8*.03, 4.988, 1e-12, 'quiz 21'); near(5 - .8*.03, 4.976, 1e-12, 'quiz 21'); near(math.hypot(3.02, 3.97), 4.988, 5e-4, 'quiz 21 真值')
near(.01*math.sin(100), -.0051, 5e-5, '2026-q2-3b 數值'); near(.1*math.sqrt(3)*math.exp((.1*math.sqrt(3))**3), .174, 5e-4, '2024-q2-1c 上界數值'); near(math.hypot(.02, .01), .0224, 5e-5, '2026-final-4a 距離'); near(1.03 - 1.02**2*math.exp(-.0102), .00016, 5e-6, '2026-final-4a 誤差')
near(200*math.sin(math.pi/6 + .01), 101.727, 5e-4, 'ee13 #5b 面積'); near(math.cos(30), .154, 5e-4, 'ee13 #5 錯法')
near(-.04/math.sqrt(2), -.028, 5e-4, '13.4#3 錯法'); near(1.43 - 1.41421, .016, 5e-4, '13.4#3 錯法'); near((dz2 - Dz2)/math.hypot(.005, .015), .0067, 5e-5, '13.4#3 減半比值')
ok(5*1/2 == 2.5 and 5 + 5 == 10, '13.2#3 錯法二'); eq((3*x**2*y - 3*y**3)/(x**2 + y**2)**2, diff(f5, x), '13.4#5 fx 公式')
print(f'partial_check: {N} 個 assert 全部通過')
