"""9.7–9.10：每題例題、考古題、測驗與內文數字。 .venv/bin/python checks/power_series_check.py
近似值一律用 mpmath 40 位核對：實際誤差 < 寫出的上界 < 題目要求。"""
import math
from mpmath import mp, mpf, quad, nsum, inf
import mpmath as M
from sympy import *
mp.dps = 40; x, u, h, n, k, z = symbols('x u h n k z'); Q = Rational
near = lambda a, b, e: abs(mpf(a)-mpf(b)) < e
def same(a, b): return simplify(a-b) == 0
def T(f, c, N): return sum(diff(f, x, j).subs(x, c)*(x-c)**j/factorial(j) for j in range(N+1))          # 定義 9.1，直接微分
def poly(f, c, N, ans): assert expand(simplify(T(f, c, N)-ans)) == 0, (f, c, N)
def co(f, N): return [series(f, x, 0, N+1).removeO().coeff(x, j) for j in range(N+1)]
def psum(a, X, N, s=0): return sum(mpf(1)*a(j)*mpf(X)**j for j in range(s, N+1))
F = math.factorial
# ---- 先備 ----
assert [diff(sin(x), x, j).subs(x, 0) for j in range(5)] == [0, 1, 0, -1, 0] and same(1/(x**2-1), Q(1, 2)/(x-1)-Q(1, 2)/(x+1))
assert all(Q(F(2*j+1), F(2*j+3)) == Q(1, (2*j+3)*(2*j+2)) for j in range(6))
# ---- 9.7 ----
assert near(M.sin(M.radians(10)), .17365, 5e-6) and near(M.radians(10), .1745, 5e-5) and near(M.radians(10)/M.sin(M.radians(10))-1, .005, 2e-4) and near(M.radians(60)/M.sin(M.radians(60))-1, .21, 2e-3)
poly(exp(x), 0, 1, 1+x)                                                                                 # 例 1
for v, e in ((.1, 1.1052), (.5, 1.6487), (1, 2.7183)): assert near(M.e**v, e, 5e-5)
assert near(1+(M.e-1)*.1, 1.1718, 5e-5)
P3 = 1+x+x**2/2+x**3/6; poly(exp(x), 0, 3, P3)                                                          # 例 2 的表
for v, e, p in ((-1, .3679, .3333), (-.2, .81873, .81867), (-.1, .904837, .904833), (.1, 1.105171, 1.105167), (.2, 1.22140, 1.22133), (1, 2.7183, 2.6667)):
    d = 6e-5 if abs(v) == 1 else 6e-6 if abs(v) == .2 else 6e-7; assert near(M.exp(mpf(str(v))), e, d) and near(P3.subs(x, Q(str(v))).evalf(20), p, d)
e1, e2 = (M.exp(mpf(s))-mpf(str(P3.subs(x, Q(s)).evalf(30))) for s in ('0.1', '0.2')); assert near(e1, 4.3e-6, 5e-8) and near(e2, 6.9e-5, 5e-7) and 15.5 < e2/e1 < 16.7 and near(mpf('.1')**4/24, 4.17e-6, 1e-8)
for N, v in ((1, 2), (2, 2.5), (3, 2.66667), (5, 2.71667), (8, 2.7182788)): poly(exp(x), 0, N, sum(x**j/factorial(j) for j in range(N+1))); assert near(sum(mpf(1)/F(j) for j in range(N+1)), v, 5e-6 if N < 8 else 5e-8)   # 例 3
L4 = sum((-1)**(j-1)*(x-1)**j/j for j in range(1, 5))                                                   # 例 4
for N in range(5): poly(log(x), 1, N, sum(Integer(-1)**(j-1)*(x-1)**j/j for j in range(1, N+1)))
for X, vals in ((Q('1.1'), (.1, .095, .095333, .095308, .095310)), (Q(2), (1, .5, .8333, .5833, .6931))):
    for N in range(1, 5): assert near(T(log(x), 1, N).subs(x, X).evalf(20), vals[N-1], 5.1e-5 if X == 2 else 5.1e-7)
    assert near(M.log(mpf(str(X.evalf(30)))), vals[4], 5.1e-5 if X == 2 else 5.1e-7)
assert near(diff(L4, x).subs(x, Q('1.1')).evalf(20), .909, 1e-12) and all(diff(log(x), x, j).subs(x, 1) == (-1)**(j-1)*F(j-1) for j in range(1, 7))
E5 = [abs(M.log(mpf('2.5'))-sum((-1)**(j-1)*mpf('1.5')**j/j for j in range(1, N+1))) for N in range(3, 12)]; assert all(a < b for a, b in zip(E5, E5[1:]))
P6 = 1-x**2/2+x**4/24-x**6/720; poly(cos(x), 0, 6, P6); poly(cos(x), 0, 4, 1-x**2/2+x**4/24); c6 = mpf(str(P6.subs(x, Q('0.1')).evalf(35)))   # 例 5
assert near(c6, '.99500416527778', 5e-15) and near(M.cos(mpf('.1')), '.99500416527803', 5e-15) and near(M.cos(mpf('.1'))-c6, 2.5e-13, 1e-14) and near(mpf('.1')**8/F(8), 2.5e-13, 5e-15) and near(M.cos(M.radians(mpf('.1'))), .9999985, 5e-8)
S6 = Q(1, 2)+sqrt(3)/2*(x-pi/6)-Q(1, 4)*(x-pi/6)**2-sqrt(3)/12*(x-pi/6)**3; poly(sin(x), pi/6, 3, S6); X = pi/6+Q('0.1')                      # 例 6
tv = M.sin(M.pi/6+mpf('.1')); a = mpf(str(S6.subs(x, X).evalf(30))); b = mpf(str((X-X**3/6).evalf(30)))
assert near(tv, .5839604, 5e-8) and near(a, .5839582, 5e-8) and near(b, .5831817, 6e-8) and near(tv-a, 2.2e-6, 5e-8) and near(tv-b, 7.8e-4, 5e-6)
G4 = x-x**2/2+x**3/3-x**4/4; poly(log(1+x), 0, 4, G4); g = mpf(str(G4.subs(x, Q('0.1')).evalf(30))); assert near(g, .0953083, 5e-8) and near(M.log(mpf('1.1')), .0953102, 5e-8) and near(M.log(mpf('1.1'))-g, 1.8e-6, 6e-8) and near(G4.subs(x, Q('1.1')).evalf(20), .5726, 5e-5)   # 例 7
s3 = mpf('.1')-mpf('.001')/6; r = M.sin(mpf('.1'))-s3                                                  # 例 8
assert near(s3, .099833333, 5e-10) and mpf('.099833') < M.sin(mpf('.1')) < mpf('.099838') and s3+mpf('.0001')/24 < mpf('.099838') and 0 < r < mpf('.1')**5/24 < mpf('.0001')/24 and near(r, 8.3e-8, 1e-9) and r < mpf('.1')**5/120 and near(mpf('.1')**5/120, 8.3e-8, 5e-10) and 45 < mpf('.0001')/24/r < 55 and near(M.sin(mpf('.1')), .0998334166, 5e-11)
assert 3/mpf(F(6)) > .001 > 3/mpf(F(7)) and M.e-sum(mpf(1)/F(j) for j in range(7)) < 3/mpf(F(7))      # e 的誤差
poly(x**2*0+cos(x), 0, 5, 1-x**2/2+x**4/24); q = 5-(x-2)+3*(x-2)**2; assert [diff(q, x, j).subs(x, 2) for j in range(3)] == [5, -1, 6] and near(M.sqrt(mpf('4.1')), 2.02485, 5e-6) and M.e**2 < 9
# ---- 9.8 ----
def ratio(un, L): assert same(limit(simplify(gammasimp(Abs(combsimp(un.subs(n, n+1)/un)))), n, oo), L), un
X = symbols('X', positive=True); m = symbols('m', positive=True)
R = lambda a: limit(simplify(gammasimp(a.subs(n, m)/a.subs(n, m+1))), m, oo)                            # 收斂半徑 = lim|a_n/a_{n+1}|
assert R(factorial(n)) == 0 and R(Integer(3)*1**n) == 1 and R(1/n) == 1 and R(1/factorial(n)) == oo     # ee9 例 2、3，今年例 8
assert limit(X**2/((2*m+3)*(2*m+2)), m, oo) == 0 and near(M.sin(10), -.5440, 5e-5) and [round(10.**(2*j+1)/F(2*j+1), 1) for j in range(4)] == [10, 166.7, 833.3, 1984.1] and 100/(11*10) < 1 < 100/(9*8)      # ee9 例 4
assert near(F(10)*mpf('.1')**10, .00036, 5e-6) and near(F(25)*mpf('.1')**25, 1.55, 5e-3) and near(F(40)*mpf('.1')**40/10**7, 8.2, .05)
assert near(nsum(lambda j: 3*mpf('.5')**j, [0, inf]), 6, 1e-20) and near(nsum(lambda j: (-mpf('.5'))**j, [0, inf]), mpf(2)/3, 1e-20)
f = -log(1-x); assert co(f, 6) == [0]+[Q(1, j) for j in range(1, 7)] and near(psum(lambda j: mpf(1)/j, .5, 10, 1), .693065, 5e-7) and near(M.log(2), .693147, 5e-7)   # 例 8
G = integrate(f, x); assert [co(simplify(G-G.subs(x, 0)), 6)[j] for j in range(2, 7)] == [Q(1, j*(j-1)) for j in range(2, 7)]
assert summation(1/(n*(n+1)), (n, 1, oo)) == 1 and summation((-1)**n/n, (n, 1, oo)) == -log(2) and summation(1/n, (n, 1, oo)) == oo
# ---- 9.9 ----
assert same((1+x)/(2+x)-Q(1, 2), x/(4+2*x)) and near((M.mpf('1.25')**-1.5), .7155, 1e-4) and near(1-(mpf('1.01'))**-1.5, .015, 3e-4)
assert series(1/(1-x), x, -1, 4).removeO().subs(x, x-1).expand() == sum(Q(1, 2)*(x/2)**j for j in range(4)).expand()                               # p.39 中心 −1
assert co(4/(x+2), 4) == [2*Q(-1, 2)**j for j in range(5)] and [float(sum(2*Q(-1, 2)**j for j in range(N+1))) for N in range(6)] == [2, 1, 1.5, 1.25, 1.375, 1.3125]     # 例 1
assert expand(sum((-1-x)**j for j in range(4))-sum((-1)**j*(x+1)**j for j in range(4))) == 0 and same(4/(1-(-x-1)), 4/(x+2))
poly(1/x, 1, 5, sum((-1)**j*(x-1)**j for j in range(6))); assert near(1-.2+.04-.008+.0016, .8336, 1e-12) and near(1/mpf('1.2'), .8333, 5e-5)       # 例 2
f3 = (3*x-1)/(x**2-1); assert same(f3, 2/(x+1)+1/(x-1)) and co(f3, 7) == [2*(-1)**j-1 for j in range(8)] and f3.subs(x, Q(1, 2)) == Q(-2, 3)      # 例 3
assert near(.5-.125+.0416667-.015625+.00625, .407292, 1e-6) and near(M.log(1.5), .405465, 5e-7) and abs(mpf('.407291667')-M.log(mpf('1.5'))) < mpf('.5')**6/6 and near(mpf('.5')**6/6, .0026, 5e-5)   # 例 4
for N in (3, 10, 40): assert abs(M.log(2)-sum(mpf(-1)**(j-1)/j for j in range(1, N+1))) < mpf(1)/(N+1) and abs(M.pi/4-sum(mpf(-1)**j/(2*j+1) for j in range(N+1))) < mpf(1)/(2*N+3)
assert 1/(2*499+3) < .001 < 1/(2*490+3)
assert co(1/(1-x)**2, 5) == [1, 2, 3, 4, 5, 6] and co(atan(x), 7) == [0, 1, 0, -Q(1, 3), 0, Q(1, 5), 0, -Q(1, 7)] and co(1/(3-x), 4) == [Q(1, 3**(j+1)) for j in range(5)] and co(log(1+x**2), 6) == [0, 0, 1, 0, -Q(1, 2), 0, Q(1, 3)]
# ---- 9.10 ----
assert co(sin(x), 7) == [0, 1, 0, -Q(1, 6), 0, Q(1, 120), 0, -Q(1, 5040)]                               # 例 1
t = symbols('t', real=True); fl = exp(-1/x**2)                                                         # e^{-1/x²} 在 0 的各階導數
for j in range(1, 6): assert limit(fl/x**j, x, 0, '+') == 0 == limit(fl/x**j, x, 0, '-') and limit(diff(fl, x, j), x, 0, '+') == 0 and simplify(diff(fl, x, j)/fl).subs(x, 1/t).expand().is_polynomial(t)
assert near(M.exp(-1), .3679, 5e-5) and diff(sin(x), x, 2).subs(x, pi/2) == -1
P = lambda N, v: sum(mpf(-1)**j*mpf(v)**(2*j+1)/F(2*j+1) for j in range((N+1)//2))                      # 例 2：貼合範圍與 x = 3
reach = [next(i/1000 for i in range(1, 9000) if abs(P(N, mpf(i)/1000)-M.sin(mpf(i)/1000)) > .1) for N in (1, 3, 5, 7)]
assert all(abs(a-b) < .01 for a, b in zip(reach, (.85, 1.67, 2.46, 3.24))), reach
assert near(P(7, 3), .091071, 6e-7) and near(M.sin(3), .141120, 5e-7) and near(M.sin(3)-P(7, 3), .05, 6e-5) and M.sin(3)-P(7, 3) < mpf(3)**9/F(9) and near(mpf(3)**9/F(9), .0542, 5e-5)
s = sin(x**2); assert [co(s, 14)[j] for j in (2, 6, 10, 14)] == [1, -Q(1, 6), Q(1, 120), -Q(1, 5040)] and same(diff(s, x, 3), -12*x*sin(x**2)-8*x**3*cos(x**2)) and diff(s, x, 6).subs(x, 0) == -120 and near(M.sin(mpf('.25')), .2474040, 5e-8) and near(.25-.015625/6+.0009765625/120, .2474040, 5e-8)   # 例 3
bn = lambda K, j: prod([K-i for i in range(j)])/F(j) if j else Integer(1)                               # 例 4
for K in (Q(1, 3), Q(-1, 2), Q(-3, 2), Integer(-1)): assert co((1+x)**K, 6) == [bn(K, j) for j in range(7)]
assert all(simplify((j+1)*bn(k, j+1)-(k-j)*bn(k, j)) == 0 for j in range(6)) and bn(Q(-3, 2), 1) == -Q(3, 2)
assert [bn(Q(1, 3), j) for j in range(5)] == [1, Q(1, 3), -Q(1, 9), Q(5, 81), -Q(10, 243)] and all(bn(Q(1, 3), j) == (-1)**(j-1)*prod(range(2, 3*j-3, 3))/Integer(3**j*F(j)) for j in range(2, 8))   # 例 5
v = sum(mpf(str(bn(Q(1, 3), j).evalf(30)))*mpf('.1')**j for j in range(5)); assert near(v, 1.0322798, 1.1e-7) and near(M.cbrt(mpf('1.1')), 1.0322801, 5e-8)
# 二項級數端點：係數大小 ~ n^{-k-1}；三種 k 各取一例
assert abs(bn(Q(-1), 50)) == 1 and abs(bn(Q(-1, 2), 200)) < abs(bn(Q(-1, 2), 199)) and limit(m**Q(-1, 2), m, oo) == 0 and sum(abs(float(bn(Q(1, 2), j))) for j in range(1, 300)) < 1.0001
assert co(asin(x), 7) == [0, 1, 0, Q(1, 6), 0, Q(3, 40), 0, Q(15, 336)] and all(co(asin(x), 9)[2*j+1] == Q(F(2*j), (2**j*F(j))**2*(2*j+1)) for j in range(5))        # 常用表
assert same(exp(I*pi), -1)
assert near(1-.5+1/24-1/720+1/40320, .5403026, 5e-8) and near(M.cos(1), .5403023, 5e-8)                  # 例 6
assert co(exp(x)*atan(x), 4) == [0, 1, 1, Q(1, 6), -Q(1, 6)] and near(M.exp(mpf('.1'))*M.atan(mpf('.1')), .1101509, 5e-8) and near(.11+.001/6, .1101667, 5e-8)          # 例 7
assert co(tan(x), 5) == [0, 1, 0, Q(1, 3), 0, Q(2, 15)] and near(.2+.008/3+2*.00032/15, .2027093, 6e-8) and near(M.tan(mpf('.2')), .2027100, 6e-8)                  # 例 8
assert expand((x-x**3/6+x**5/120)-x*(1-x**2/2+x**4/24)-(x**3/3-x**5/30)) == 0 and expand((x**3/3-x**5/30)-x**3/3*(1-x**2/2)-2*x**5/15) == 0
assert co(sin(x)**2, 6) == [0, 0, 1, 0, -Q(1, 3), 0, Q(2, 45)] and all(co(sin(x)**2, 8)[2*j] == Q((-1)**(j+1)*2**(2*j-1), F(2*j)) for j in range(1, 5))               # 例 9
v = .25-.0625/3+2*.015625/45; assert near(v, .2298611, 5e-8) and near(M.sin(mpf('.5'))**2, .2298488, 6e-8) and near(v-float(M.sin(.5)**2), 1.2e-5, 1e-6) and near(2**7/F(8)*.5**8, 1.2e-5, 5e-7)
def alt(f, a, b, term, N, tol, ans, few=None):                                                         # 交錯級數估積分／函數值：誤差 < 下一項 < 要求；前一個 N 不夠
    tr = quad(f, [a, (a+b)/2, b]) if f else None; S = sum((-1)**j*term(j) for j in range(N)); e = abs(tr-S)
    assert near(S, ans, 1e-30) and e < term(N) < tol <= term(N-1) and all(term(j+1) < term(j) for j in range(30)); return tr, e
tr, e = alt(lambda s: M.exp(-s*s), 0, 1, lambda j: mpf(1)/((2*j+1)*F(j)), 4, .01, mpf(26)/35)            # 例 10
assert near(tr, .746824, 5e-7) and near(e, .00397, 5e-6) and near(mpf(26)/35, .7429, 5e-5) and mpf(26)/35 < tr < mpf(26)/35+mpf(1)/216 < .7475 and near(1-mpf(1)/3+.1-tr, .0198, 6e-5)
simp = sum(w*M.exp(-(mpf(i)/4)**2) for i, w in enumerate((1, 4, 2, 4, 1)))/12; assert near(simp, .746855, 5e-7)
assert co(x**2*exp(x), 5)[5]*120 == 20 and co(exp(-3*x), 2)[2] == Q(9, 2) and co((1+x)**Q(-1, 2), 2)[2] == Q(3, 8) and abs(M.cos(1)-(1-.5+mpf(1)/24)) < mpf(1)/720
# ---- 考古題 ----
poly(x*exp(x), 0, 4, x+x**2+x**3/2+x**4/6)                                                              # c2-2026-q1-5a
A = log(2)+(x-2)/2-(x-2)**2/8+(x-2)**3/24; poly(log(x), 2, 3, A); assert near(A.subs(x, Q('2.1')).evalf(20), .7419388, 6e-8) and near(M.log(mpf('2.1')), .7419373, 6e-8)   # c2-2026-mid-6
a = lambda j: (mpf(3)**j+(-2)**j)/j; assert near(a(400)/a(401), mpf(1)/3, 1e-3) and near(nsum(lambda j: (mpf(-2)/3)**j/j, [1, inf]), -M.log(mpf(5)/3), 1e-15)               # c2-2025-q1-2a
for N in (1, 2, 5): assert Q(3**N+(-2)**N, N)*Q(-1, 3)**N == Q((-1)**N, N)+Q(2, 3)**N/N and Q(3**N+(-2)**N, N)*Q(1, 3)**N == Q(1, N)+Q(-2, 3)**N/N
T3 = [mpf('.1')]; [T3.append(T3[-1]*(4*j+3)*mpf('.1')/3) for j in range(1, 40)]; assert near(T3[1], .0233, 5e-5) and near(T3[2], .00856, 5e-6) and (4*6+3)/30 < 1 < (4*7+3)/30 and T3[-1] > 1e3          # c2-2025-q1-2b
assert R(1/(2**n*(n**2+1))) == 2 and nsum(lambda j: 1/(j*j+1), [1, inf]) < M.pi**2/6                    # c2-2025-mid-4a
assert limit(log(1+1/(m+1))/log(1+1/m), m, oo) == 1 and all(near(sum(M.log(mpf(j+1)/j) for j in range(1, N+1)), M.log(N+1), 1e-30) for N in (3, 50))                     # c2-2024-mid-2a
r = symbols('r', real=True); assert solveset(3*r**2+4*r+1 > 0, r, S.Reals) == Union(Interval.open(-oo, -1), Interval.open(-Q(1, 3), oo)) and all((abs(v/(2*v+1)) < 1) == (v < -1 or v > -1/3) for v in (-5, -2, -1.01, -.99, -.6, -.4, -.34, -.32, 0, 1, 9))   # c2-2024-q1-2a
assert co(x/(1+x**2), 7) == [0, 1, 0, -1, 0, 1, 0, -1]                                                  # c2-2026-q1-5b
assert near(nsum(lambda j: (j+1)*mpf('.5')**j, [0, inf]), 4, 1e-15)                                           # c2-2026-q1-6b
assert co(1/(1-x-6*x**2), 6) == [Q(3**(j+1), 5)+Q(2*(-2)**j, 5) for j in range(7)] and co(1/(1-x-6*x**2), 3) == [1, 1, 7, 13]                                             # c2-2026-mid-3b
assert co(-atan(2*x), 5) == [0, -2, 0, Q(8, 3), 0, -Q(32, 5)] and near(M.pi/2-M.atan(mpf('.2')), 1.3734008, 5e-8) and near(M.pi/2-.2+.008/3-.00032/5+.0000128/7, 1.3734008, 6e-8)   # c2-2024-q1-5
assert co(exp(-x/2)*log(1-2*x), 3) == [0, -2, -1, -Q(23, 12)] and near(M.exp(mpf('-.005'))*M.log(mpf('.98')), -.0201019, 6e-8)                                             # c2-2026-mid-3a
w = (x-sin(x))/(x-atan(x)); assert limit(w, x, 0) == Q(1, 2) and near(.1-M.sin(mpf('.1')), .000166583, 6e-10) and near(.1-M.atan(mpf('.1')), .000331348, 6e-10) and near(w.subs(x, Q('0.1')).evalf(20), .50274, 6e-6)   # c2-2026-q1-6a
w = (sin(3*x)-3*x+Q(9, 2)*x**3)/x**3; assert limit(w, x, 0) == 0 and co(sin(3*x), 5)[5] == Q(81, 40) and near(w.subs(x, Q('0.1')).evalf(20), .0202, 5e-5)                    # c2-2025-mid-6c
assert co(exp(-x**2), 8)[8]*F(8) == 1680 and diff(exp(-x**2), x, 2).subs(x, 0) == -2                    # c2-2026-mid-3c
b5 = bn(Q(-1, 2), 5); assert b5 == -Q(63, 256) and co(asin(3*x**2), 10)[2:11:4] == [bn(Q(-1, 2), j)*(-1)**j*Q(3**(2*j+1), 2*j+1) for j in range(3)] and Q(945, 32*120) == Q(63, 256)          # c2-2025-q1-5
v = .5+.125/6+3*.03125/40; assert near(v, .523177, 5e-7) and near(M.pi/6, .523599, 5e-7) and near(15/336*.5**7, .00035, 5e-6)
c22 = -b5*Q(3**11, 11)*F(22); assert c22 == Q(63*3**11*F(22), 256*11) and c22 > 0
s = lambda N: sum(mpf(2)**j*(j+1)/F(j) for j in range(1, N+1)); assert near(s(60), 3*M.e**2-1, 1e-30) and near(3*M.e**2-1, 21.1672, 5e-5) and near(s(6), 20.8889, 5e-5) and near(s(10), 21.1664, 5e-5) and [round(float(mpf(2)**j*(j+1)/F(j)), 4) for j in range(1, 7)] == [4, 6, 5.3333, 3.3333, 1.6, .6222]   # c2-2025-q1-4b
tr, e = alt(lambda s: (1-M.exp(-s*s))/s**2 if s else mpf(1), 0, 1, lambda j: mpf(1)/((2*j+1)*F(j+1)), 3, .01, mpf(13)/15); assert near(tr, .861528, 5e-7) and near(e, .00514, 5e-6)      # c2-2025-mid-5
# ---- 綜合測驗 ----
assert limit((cos(x)-1+x**2/2)/x**4, x, 0) == Q(1, 24) and near(nsum(lambda j: (-1)**j*M.pi**(2*j)/M.factorial(2*j), [0, inf]), -1, 1e-15)
rr = symbols('rr', real=True)
assert solveset(Abs((rr-4)/4) < 1, rr, S.Reals) == Interval.open(0, 8) and all(near(sum(mpf(1)/4*(-(mpf(v)-4)/4)**j for j in range(900)), 1/mpf(v), 1e-12) for v in ('.2', '2', '7.8'))   # 9.9 換中心
assert solveset(Abs(rr**3) < 8, rr, S.Reals) == Interval.open(-2, 2) and 125 > 8                      # 9.9 代換與半徑
poly(exp(x), 1, 5, sum(E*(x-1)**j/factorial(j) for j in range(6)))                                      # e^x 以 1 為中心
S2 = lambda N: sum((-1)**j/math.sqrt(j) for j in range(1, N+1)); assert abs((S2(40000)+S2(40001))/2-float(-M.altzeta(.5))) < 1e-5 and sum(1/math.sqrt(j) for j in range(1, 10001)) > 190   # Σ(−1)ⁿ/√n
print('power_series: 全部通過')
