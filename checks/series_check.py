"""9.1–9.6：每題例題、考古題、測驗正解與內文數字。 .venv/bin/python checks/series_check.py
row(...)：把頁面印出的一列數字逐格四捨五入核對，並確認這一列真的在 content/series.md 裡。"""
import math, pathlib, re
from math import e, pi, log, sqrt, sin, cos, atan, exp, factorial as F
import sympy as sp
from sympy import oo, Rational as Q, limit, integrate, summation, diff, simplify, solveset, S as SS
MD = (pathlib.Path(__file__).parents[1]/'content/series.md').read_text()
x, n, k, b, u = sp.symbols('x n k b u', positive=True); cnt = 0
def num(s):
    s = s.replace('−', '-').strip(); m = re.fullmatch(r'(-?[\d.]+)(?:\\times10\^\{?(-?\d+)\}?)?', s); f = re.fullmatch(r'(-?)\\frac\{?(\d+?)\}?\{?(\d+)\}?', s)
    if f: a, c = (f[2], f[3]); return (-1 if f[1] else 1)*int(a)/int(c), 1e-12
    p = int(m[2] or 0); d = len(m[1].split('.')[1]) if '.' in m[1] else 0; return float(m[1])*10**p, .5000001*10**(p-d)+1e-12
def row(vals, *cells):
    """cells 是頁面上連續的幾格（不含 $）；每格都核對四捨五入"""
    global cnt; line = ' | '.join(f'${c}$' for c in cells); assert line in MD, line; assert len(vals) == len(cells)
    for v, c in zip(vals, cells): a, t = num(c); assert abs(v-a) <= t, (v, c); cnt += 1
def said(v, text, s):
    """內文 text 裡寫了數字 s，v 是真值"""
    global cnt; assert text in MD and s in text, text; a, t = num(s); assert abs(v-a) <= t, (v, s); cnt += 1
def part(f, Ns, a=1):
    s, m, o = [], a-1, 0.
    for N in Ns:
        while m < N: m += 1; o += f(m)
        s.append(o)
    return s
lim = lambda f, v=n: limit(f, v, oo)
sgn = lambda m: -1 if m % 2 else 1
R = lambda s: s.split()
# ---- 9.1 ----
assert sp.ceiling(sp.N(log(120)/log(1.25))) == 22 and 60*.8**22 < .5 < 60*.8**21
said(log(120)/log(1.25), r'\frac{\ln120}{\ln1.25}\approx21.5', '21.5')
row([m/(1-2*m) for m in (1, 2, 3, 4, 10, 100)], *R('-1 -0.667 -0.6 -0.571 -0.526 -0.503'))
row([m*m/(2**m-1) for m in (1, 2, 3, 4, 10)], *R('1 1.333 1.286 1.067 0.098')); row([30-5*m for m in (1, 2, 3, 4, 10, 100)], *R('25 20 15 10 -20 -470'))
assert [Q(m, 1-2*m) for m in range(1, 5)] == [-1, Q(-2, 3), Q(-3, 5), Q(-4, 7)] and [Q(m*m, 2**m-1) for m in range(1, 5)] == [1, Q(4, 3), Q(9, 7), Q(16, 15)]
assert lim((1+1/n)**n) == sp.E and lim(n/(1-2*n)) == Q(-1, 2) and limit(x**2/(2**x-1), x, oo) == 0
row([(1+1/m)**m for m in (1, 10, 100, 1000, 10000)], *R('2 2.5937 2.7048 2.7169 2.7181')); assert abs(e-1.001**1000-.00136) < 5e-6 and abs(e/2000-.00136) < 5e-6 and abs(e-1.01**100-.013) < 5e-4
assert simplify(sp.Abs(1)*(n/(1-2*n)+Q(1, 2))+1/(2*(2*n-1))) == 0
row([m*m/(2**m-1) for m in (1, 2, 3, 5, 10, 20)], *R('1 1.333 1.286 0.806 0.0978 0.00038')); assert 11**3/1000 < 1.34 and 2**10 > 1000
row([log(5), 25, 32, 120, 3125], *R('1.6 25 32 120 3125')); row([log(10), 100, 1024, F(10), 10**10][:3], *R('2.3 100 1024')); row([log(20), 400], '3.0', '400')
assert abs(F(10)/3.6e6-1) < .01 and abs(F(20)/2.4e18-1) < .02 and abs(20**20/1.0e26-1) < .05 and all(F(m) > 2**m for m in range(4, 30)) and F(3) < 8
row([-.5**m for m in range(1, 7)], *R('-0.5 -0.25 -0.125 -0.0625 -0.0313 -0.0156')); row([sgn(m)/F(m) for m in range(1, 7)], *R('-1 0.5 -0.1667 0.0417 -0.0083 0.0014'))
assert [Q(2*m-1, 2**m) for m in range(1, 6)] == [Q(1, 2), Q(3, 4), Q(5, 8), Q(7, 16), Q(9, 32)] and [(m*m-m+2)//2 for m in range(1, 5)] == [1, 2, 4, 7]
row([(2*m-1)/2**m for m in (1, 2, 3, 4, 5, 10)], *R('0.5 0.75 0.625 0.4375 0.28125 0.0186')); row([(2*m-1)/2**m for m in (1, 2, 3, 5, 10, 20)], *R('0.5 0.75 0.625 0.281 0.0186 0.00004')); row([2**m/(2*m-1) for m in (1, 2, 3, 5, 10, 20)], *R('2 1.33 1.6 3.56 53.9 26887'))
assert [sgn(m)*Q(3**m-1, F(m)) for m in range(1, 6)] == [-2, 4, Q(-26, 6), Q(80, 24), Q(-242, 120)]; row([sgn(m)*(3**m-1)/F(m) for m in (1, 2, 3, 4, 5, 10, 15)], *R('-2 4 -4.33 3.33 -2.02 0.0163 -0.000011'))
bn = 2*n/(1+n); assert simplify(bn.subs(n, n+1)-bn-2/((n+1)*(n+2))) == 0; row([2*m/(1+m) for m in range(1, 5)], *R('1 1.333 1.5 1.6'))
assert simplify(n**2/(n+1)-(n-1+1/(n+1))) == 0 and 99**2/100 == 98.01 and lim(5**n/sp.gamma(n+1)) == 0; said(5**5/F(5), '$n=5$ 時還有 $26.04$', '26.04')
# ---- 9.2 ----
assert abs(2+4*.6/(1-.6)-8) < 1e-12 and summation(Q(1, 2)**n, (n, 1, oo)) == 1 and all(sum(Q(1, j)-Q(1, j+1) for j in range(1, m+1)) == 1-Q(1, m+1) for m in range(1, 30))
row([1-.5**m for m in (1, 2, 3, 4, 10, 100)], *R('0.5 0.75 0.875 0.9375 0.99902 1.00000')); row([m/(m+1) for m in (1, 2, 3, 4, 10, 100)], *R('0.5 0.6667 0.75 0.8 0.90909 0.99010'))
assert [sum(Q(2, 4*j*j-1) for j in range(1, m+1)) for m in range(1, 5)] == [Q(2, 3), Q(4, 5), Q(6, 7), Q(8, 9)] and simplify(1/(2*n-1)-1/(2*n+1)-2/(4*n**2-1)) == 0
row([6*(1-.5**m) for m in (1, 2, 3, 5, 10, 20)], *R('3 4.5 5.25 5.8125 5.9941 6.0000')); row([2*(1.5**m-1) for m in (1, 2, 3, 5, 10, 20)], *R('1 2.5 4.75 13.19 113.3 6648.5'))
assert Q(8, 100)/(1-Q(1, 100)) == Q(8, 99) and abs(.08/.9-.0888) < 1e-4
assert [round(F(m)/(2*F(m)+1), 3) for m in (1, 3, 5)] == [.333, .462, .498] and lim(1/(2+1/sp.gamma(n+1))) == Q(1, 2)
H = part(lambda m: 1/m, [10, 100, 1000, 10**6]); said(H[2], r'$S_{1000}\approx7.49$', '7.49'); said(H[3], r'$S_{1000000}\approx14.39$', '14.39')
assert all(part(lambda m: 1/m, [2**j])[0] >= 1+j/2 for j in range(15))
assert lim(3*n/(n+1)) == 3 and simplify(3*n/(n+1)-3*(n-1)/n-3/(n*(n+1))) == 0 and summation(3*Q(1, 4)**n, (n, 2, oo)) == Q(1, 4)
# ---- 9.3 ----
h = 0; hit = {}
for m in range(1, 12400):
    h += 1/m
    for t in (4, 10):
        if h >= t: hit.setdefault(t, m)
assert hit == {4: 31, 10: 12367} and Q(1, 2)*sum(Q(1, j) for j in range(1, 5)) == Q(25, 24)
f1 = x/(x**2+1); assert simplify(diff(f1, x)-(1-x**2)/(x**2+1)**2) == 0 and integrate(f1, (x, 1, oo)) == oo and integrate(1/(x**2+1), (x, 1, oo)) == sp.pi/4
s1 = part(lambda m: m/(m*m+1), [10, 100, 1000, 10000]); row(s1, *R('2.262 4.516 6.814 9.116')); assert all(abs(q-p-2.30) < .06 for p, q in zip(s1, s1[1:]))
row(part(lambda m: 1/(m*m+1), [10, 100, 1000, 10000]), *R('0.9818 1.0667 1.0757 1.0766')); said((pi/math.tanh(pi)-1)/2, '靠向 $1.0767$', '1.0767')
row(H[:3], *R('2.929 5.187 7.485')); row(part(lambda m: 1/m**2, [10, 100, 1000]), *R('1.550 1.635 1.644'))
f4 = 1/(x*sp.log(x)); assert simplify(diff(f4, x)+(sp.log(x)+1)/(x*sp.log(x))**2) == 0 and simplify(diff(sp.log(sp.log(x)), x)-f4) == 0
L = part(lambda m: 1/(m*log(m)), [10, 1000, 10**6], 2); row(L, *R('1.650 2.727 3.420')); said(log(log(1001))-log(log(2)), '右邊是 $2.299$', '2.299')
s10 = part(lambda m: 1/m**2, [10])[0]; said(s10, '$S_{10}=1.549768$', '1.549768'); assert r'$1.6406\le S\le1.6498$' in MD and int((s10+1/11)*1e4) == 16406 and 0 <= s10+1/11-1.6406; said(s10+.1, r'$1.6406\le S\le1.6498$', '1.6498'); said(pi**2/6, r'\frac{\pi^2}6=1.6449', '1.6449')
# ---- 9.4 ----
row(part(lambda m: 1/(2+3**m), [1, 2, 3, 5, 10]), *R('0.2 0.2909 0.3254 0.3415 0.3436')); row(part(lambda m: 3.**-m, [1, 2, 3, 5, 10]), *R('0.3333 0.4444 0.4815 0.4979 0.5000'))
row([1/(2+sqrt(m)) for m in (1, 2, 3, 4, 9, 100)], *R('0.3333 0.2929 0.2679 0.25 0.2 0.0833')); assert all((1/m <= 1/(2+sqrt(m))+1e-15) == (m >= 4) for m in range(1, 200))
assert lim(n**2/(3*n**2-4*n+5)) == Q(1, 3) and lim(sp.sqrt(n)/sp.sqrt(3*n-2)) == 1/sp.sqrt(3) and lim(n**3*(n**2-10)/(4*n**5+n**3)) == Q(1, 4) and [m*m > 10 for m in (1, 2, 3, 4)] == [0, 0, 0, 1]
row([sqrt(m)/(m*m+1)*m**1.5 for m in (1, 10, 100)], *R('0.5 0.9901 0.9999')); row(part(lambda m: sqrt(m)/(m*m+1), [10, 100, 1000, 10**6]), *R('1.390 1.807 1.943 2.004'))
row([m*2**m/(4*m**3+1) for m in (1, 2, 3, 4, 10, 20)], *R('0.4 0.242 0.220 0.249 2.56 655.3')); assert lim(n**3/(4*n**3+1)) == Q(1, 4)
assert lim(n**Q(3, 2)*(3*n**2+n)/sp.sqrt(n**7+5)) == 3 and lim(n*(3*n**2+n)/sp.sqrt(n**7+5)) == 0
# ---- 9.5 ----
row(part(lambda m: -sgn(m)/m, [1, 2, 3, 4, 5, 6, 100, 1000]), *R('1 0.5 0.8333 0.5833 0.7833 0.6167 0.6882 0.6926')); assert abs(log(2)-part(lambda m: -sgn(m)/m, [100])[0]-.0050) < 5e-5
row([m/2**(m-1) for m in (1, 2, 3, 4, 5, 6, 10)], *R('1 1 0.75 0.5 0.3125 0.1875 0.0195')); row(part(lambda m: m/(-2)**(m-1), [1, 2, 3, 4, 5, 6, 10]), *R('1 0 0.75 0.25 0.5625 0.375 0.4375')); said(part(lambda m: m/(-2)**(m-1), [60])[0], '收攏到大約 $0.4444$', '0.4444')
row(part(lambda m: -sgn(m)*(m+1)/m, [9, 10, 99, 100, 999, 1000]), *R('1.746 0.646 1.698 0.688 1.694 0.693'))
t3 = [y for j in range(1, 400) for y in (Q(2, j), -Q(1, j))]; assert t3[:6] == [2, -1, 1, Q(-1, 2), Q(2, 3), Q(-1, 3)] and all(sum(t3[:2*N]) == sum(Q(1, j) for j in range(1, N+1)) for N in (1, 2, 7, 30))
said(pi**2/6-s10, r'誤差是 $0.095$', '0.095'); said(1/121, r'只有 $0.0083$', '0.0083')
sq = lambda N: 4/pi*part(lambda m: -sgn(m)/(2*m-1), [N])[0]; said(4/pi/21, '上界是 $0.061$', '0.061'); said(sq(10), '實際的值是 $0.968$', '0.968'); said(1-sq(10), '差 $0.032$', '0.032')
s6 = sum(-sgn(m)*Q(1, F(m)) for m in range(1, 7)); assert s6 == Q(91, 144) == Q(455, 720); T6 = 1-1/e
row(part(lambda m: -sgn(m)/F(m), range(1, 7)), *R('1 0.5 0.66667 0.625 0.63333 0.63194')); row([1/F(m+1) for m in range(1, 7)], *R('0.5 0.16667 0.04167 0.00833 0.00139 0.00020')); said(float(s6)+1/5040, r'$0.63194\le S\le0.63214$', '0.63214')
said(T6, '$1-e^{-1}=0.632121$', '0.632121'); assert abs(T6-float(s6)-.000176) < 1e-6 and 1/5040 < .0002
assert [sin(m) > 0 for m in range(1, 7)] == [1, 1, 1, 0, 0, 0] and cos(1) > 0 and all(cos(m) < 0 for m in (2, 3, 4))
row([F(m)/2**m for m in range(7)], *R('1 0.5 0.5 0.75 1.5 3.75 11.25'))
for v, s in zip(part(lambda m: sgn(m)/sqrt(m), [99, 100, 9999, 10000]), R('-0.655 -0.555 -0.610 -0.600')): said(v, r'$S_{99}=-0.655$，$S_{100}=-0.555$，$S_{9999}=-0.610$，$S_{10000}=-0.600$', s)
assert abs(sum(part(lambda m: sgn(m)/sqrt(m), [9999, 10000]))/2+.605) < 5e-4
row(part(lambda m: sgn(m*(m+1)//2)/3**m, [1, 2, 3, 4, 5, 20]), *R('-0.3333 -0.4444 -0.4074 -0.3951 -0.3992 -0.4000')); assert Q(-32, 81)/(1-Q(1, 81)) == Q(-2, 5) and -Q(1, 3)-Q(1, 9)+Q(1, 27)+Q(1, 81) == Q(-32, 81)
for v, s in zip(part(lambda m: sgn(m)/log(m+1), [9999, 10000]), R('-0.979 -0.870')): said(v, r'b 的 $S_{9999}=-0.979$、$S_{10000}=-0.870$', s)
row([sum(1/(2*j-1)-1/(4*j-2)-1/(4*j) for j in range(1, m+1)) for m in (1, 2, 3, 10, 1000)], *R('0.25 0.2917 0.3083 0.3344 0.3464')); said(log(2)/2, r'$\frac12\ln2=0.3466$', '0.3466')
said(abs(part(lambda m: -sgn(m)/m, [5])[0]-log(2)), '它大約是 $0.09$', '0.09'); assert all((F(m+1)/10**(m+1) < F(m)/10**m) == (m < 9) for m in range(1, 9)) and F(10)/10**10 == F(9)/10**9
assert min(N for N in range(1, 50) if Q(1, (N+1)**2) <= Q(1, 100)) == 9
# ---- 9.6 ----
said(10**10/F(10), '達到 $2755.7$', '2755.7'); assert 10**9/F(9) == 10**10/F(10) and round(10**30/F(30), 3) == .004; said(10**40/F(40)*1e8, r'第 $40$ 項是 $1.2\times10^{-8}$', '1.2')
row([2**m/F(m) for m in (0, 1, 2, 3, 4, 5, 10)], *R('1 2 2 1.333 0.667 0.267 0.00028')); row(part(lambda m: 2**m/F(m), [0, 1, 2, 3, 4, 5, 10], 0), *R('1 3 5 6.333 7 7.267 7.38899')); said(e**2, '$7.38906=e^2$', '7.38906')
assert all(2**m/F(m) <= 16/24*.4**(m-4)+1e-15 for m in range(4, 40)) and summation(n**2*2**(n+1)/3**n, (n, 0, oo)) == 60
row([m**m/F(m) for m in range(1, 7)], *R('1 2 4.5 10.67 26.04 64.8'))
for v, s in zip(part(lambda m: m*m*2**(m+1)/3**m, [10, 20, 40]), R('47.86 59.36 59.999')): said(v, '加到 $n=10$ 是 $47.86$，$n=20$ 是 $59.36$，$n=40$ 是 $59.999$', s)
g = sp.sqrt(x)/(x+1); assert simplify(diff(g, x)-(1-x)/(2*sp.sqrt(x)*(x+1)**2)) == 0
row(part(lambda m: sgn(m)*sqrt(m)/(m+1), [9, 10, 99, 100, 9999, 10000]), *R('-0.401 -0.113 -0.304 -0.205 -0.259 -0.249')); assert [round(sqrt(m)/(m+1), 3) for m in (1, 2, 3, 4)] == [.5, .471, .433, .4]
N4 = (1, 2, 3, 4, 7, 8, 10, 15); row([e**2/m for m in N4], *R('7.39 3.69 2.46 1.85 1.06 0.92 0.74 0.49')); row([exp(2*m)/m**m for m in N4], *R('7.39 13.65 14.94 11.64 1.46 0.530 0.0485 0.00002')); said(part(lambda m: exp(2*m)/m**m, [60])[0], '部分和停在 $60.386$', '60.386')
said(pi/(6-pi), r'\frac\pi{6-\pi}\approx1.099', '1.099'); fc = x*sp.exp(-x**2); assert integrate(fc, (x, 1, oo)) == sp.exp(-1)/2 and simplify(diff(fc, x)-sp.exp(-x**2)*(1-2*x**2)) == 0
row(part(lambda m: (pi/6)**m, [10, 20, 40]), *R('1.0974 1.0991 1.0991')); row(part(lambda m: ((m+1)/(2*m+1))**m, [10, 20, 40]), *R('1.4043 1.4058 1.4058'))
for m, s in ((10, '0.00036'), (20, '0.024'), (30, '265')): said(F(m)/10**m, 'f 的第 $10$ 項是 $0.00036$，第 $20$ 項是 $0.024$，第 $30$ 項是 $265$', s)
assert lim((n+1)/(3*n+1)) == Q(1, 3) and lim(n*3**n/(n**3+n*3**n)) == 1 and lim((n+1)**3/(4*n**3)) == Q(1, 4)
# ---- 考古題 ----
assert limit(x**(1/x), x, oo) == 1 and limit(3*sp.log(x)/x, x, oo) == 0
for m, s in ((10, '1.259'), (100, '1.047'), (1000, '1.0069')): said(m**(1/m), r'$\sqrt[10]{10}=1.259$，$\sqrt[100]{100}=1.047$，$\sqrt[1000]{1000}=1.0069$', s)
for m, s in ((10, '0.691'), (100, '0.138'), (1000, '0.0207')): said(3*log(m)/m, '$a_{10}=0.691$，$a_{100}=0.138$，$a_{1000}=0.0207$', s)
assert summation(1/(n*(n+2)), (n, 1, oo)) == Q(3, 4); said(1/(e-1)+.75, r'\frac34\approx1.332', '1.332')
for v, s in zip(part(lambda m: exp(-m)+1/m/(m+2), [10, 100, 1000]), R('1.2448 1.3221 1.3310')): said(v, '加到 $10$ 項是 $1.2448$，$100$ 項是 $1.3221$，$1000$ 項是 $1.3310$', s)
f = sp.log(x+1)/(x+1); assert simplify(diff(f, x)-(1-sp.log(x+1))/(x+1)**2) == 0 and simplify(diff(sp.log(x+1)**2/2, x)-f) == 0
for m, s in ((10, '0.49958'), (100, '0.499996')): said(m*m*(1-cos(1/m)), '在 $n=10$ 是 $0.49958$，在 $n=100$ 是 $0.499996$', s)
assert limit((1-sp.cos(u))/u**2, u, 0) == Q(1, 2) and lim(1/(sp.sqrt(1+n**-3)+1)) == Q(1, 2)
for v, s in zip(part(lambda m: abs(sin(sqrt(m)))/m**1.5, [100, 1000, 100000]), R('1.915 2.005 2.042')): said(v, '加到 $100$ 項是 $1.915$，$1000$ 項是 $2.005$，十萬項是 $2.042$', s)
said(float(sp.zeta(Q(3, 2))), r'\approx2.612$', '2.612'); assert all(round(sin((2*m-1)*pi/2)) == -sgn(m) for m in range(1, 9))
said(1-log(2), r'1-\ln2\approx0.3069', '0.3069')
for v, s in zip(part(lambda m: -sgn(m)/(m+1), [100, 1000]), R('0.3019 0.3064')): said(v, '$S_{100}=0.3019$、$S_{1000}=0.3064$', s)
for v, s in zip(part(lambda m: sgn(m)/(5*m-3), [100, 1000]), R('-0.4059 -0.4068')): said(v, '$S_{100}=-0.4059$、$S_{1000}=-0.4068$', s)
for v, s in zip(part(lambda m: 1/(5*m-3), [100, 1000, 10000]), R('1.43 1.89 2.35')): said(v, '$S_{100}=1.43$、$S_{1000}=1.89$、$S_{10000}=2.35$', s)
f = sp.atan(x)/(x**2+1); assert simplify(diff(f, x)-(1-2*x*sp.atan(x))/(x**2+1)**2) == 0 and integrate(u, (u, sp.pi/4, sp.pi/2)) == 3*sp.pi**2/32; said(3*pi**2/32, r'\frac{3\pi^2}{32}\approx0.925', '0.925')
said(part(lambda m: atan(m)/(m*m+1), [10**5])[0]+pi/2/1e5, '大約是 $1.136$', '1.136')
f = 2*x**2/(x**3+3); assert simplify(diff(f, x)-2*x*(6-x**3)/(x**3+3)**2) == 0 and [round(2*m*m/(m**3+3), 3) for m in (1, 2, 3, 4)] == [.5, .727, .6, .478]
assert [round(1/(m*log(log(m))), 3) for m in (3, 4, 5, 10)] == [3.544, .765, .420, .120] and log(log(2)) < 0 and all(1/(m*log(log(m))) > 1/(m*log(m)) for m in range(3, 500))
for m, s in ((1, '1'), (5, '9.31'), (10, '163.7')): said((4*m/(3*m+1))**(2*m), r'$1,\ 9.31,\ 163.7$', s)
def pr(m): return math.prod(2*j/(3*j-1) for j in range(1, m+1))
assert [round(pr(m), 3) for m in (1, 2, 3, 5, 10)] == [1, .8, .6, .312, .051] and abs(pr(3)/pr(2)-6/8) < 1e-12 and lim((2*n+2)/(3*n+2)) == Q(2, 3)
for v, s in zip(part(lambda m: F(m)/m**m, [10, 20]), R('1.87963 1.87985')): said(v, '$S_{10}=1.87963$、$S_{20}=1.87985$', s)
assert all(F(m)/m**m <= 2/m**2+1e-15 for m in range(2, 60))
for m, s in ((10, '0.775'), (100, '0.676'), (1000, '0.668')): said(((2*m+3)/(3*m-1))**((m+1)/m), r'$0.775,\ 0.676,\ 0.668$', s)
for v, s in zip(part(lambda m: ((2*m+3)/(3*m-1))**(m+1), [20, 40]), R('13.452 13.455')): said(v, '$S_{20}=13.452$、$S_{40}=13.455$', s)
for m, s in ((1, '2'), (2, '5.06'), (3, '13.3'), (5, '95.4'), (10, '13781')): said((1+1/m)**(m*m), '$a_1=2$，$a_2=5.06$，$a_3=13.3$，$a_5=95.4$，$a_{10}=13781$', s)
assert [round(F(m)/m**2, 3) for m in range(1, 7)] == [1, .5, .667, 1.5, 4.8, 20] and all(sp.Integer(F(m))**m/sp.Integer(m**m)**2 == Q(F(m), m*m)**m for m in range(1, 6))
print('series: 全部通過，頁面數字', cnt, '個')
