"""8.1–8.3：例題、考古題、quiz 正解與內文數字。 .venv/bin/python checks/techniques_check.py
不定積分一律把頁面上的答案微分回去：先化簡，化不到 0 就在定義域內取點，用 30 位精度比較。"""
import math
from sympy import *
x, u, C1 = symbols('x u C1'); R = Rational; ln = log; S, C, T, Se, Cs, Ct = sin(x), cos(x), tan(x), sec(x), csc(x), cot(x)
near = lambda a, b, e=6e-4: abs(float(a)-b) < e
def anti(name, f, F, *pts):
    for p in pts or (R(3, 10), R(7, 10), R(11, 10)):
        d = (diff(F, x)-f).subs(x, p).evalf(30); assert abs(d) < 1e-22, (name, p, d)
def defi(name, f, F, a, b, val, num=None):
    """微分回去、代上下限、再獨立數值積分"""
    m = [a+(b-a)*R(k, 7) for k in (1, 3, 6)]; anti(name, f, F, *m); v = F.subs(x, b)-F.subs(x, a); assert abs(N(v-val, 25)) < 1e-18, (name, N(v), N(val))
    assert abs(Integral(f, (x, a, b)).evalf(12)-N(val, 12)) < 1e-6, name
    if num is not None: assert near(val, num), (name, N(val), num)
def const(name, F, G, k):
    for p in (R(3, 10), R(7, 10), R(11, 10)): assert abs((F-G).subs(x, p).evalf(30)-N(k, 30)) < 1e-22, name
# 二十條基本公式（取 a=3）
for n, (f, F) in enumerate([(x**4, x**5/5), (1/x, ln(x)), (exp(x), exp(x)), (3**x, 3**x/ln(3)), (S, -C), (C, S), (T, -ln(C)), (Ct, ln(S)), (Se, ln(Se+T)), (Cs, -ln(Cs+Ct)), (Se**2, T), (Cs**2, -Ct), (Se*T, Se), (Cs*Ct, -Cs), (1/sqrt(9-x**2), asin(x/3)), (1/(9+x**2), atan(x/3)/3)]): anti(f'表 {n}', f, F)
for s in (1, -1): anti('表 20', 1/(x*sqrt(x**2-9)), acos(3/(s*x))/3, s*4, s*5)       # arcsec(|u|/a) = arccos(a/|u|)，兩側都對
# 改寫表、先備
anti('展開', (1+exp(x))**2, x+2*exp(x)+exp(2*x)/2); anti('拆分子', (1+x)/(x**2+1), atan(x)+ln(x**2+1)/2); anti('配方', 1/sqrt(2*x-x**2), asin(x-1)); anti('長除', x**2/(x**2+1), x-atan(x))
anti('加減', 2*x/(x**2+2*x+1), ln(x**2+2*x+1)+2/(x+1)); anti('cot²', Ct**2, -Ct-x); anti('共軛', 1/(1+S), T-Se); anti('先備1', x*exp(x**2), exp(x**2)/2); assert integrate(2*x/(x**2+1), (x, 0, 1)) == ln(2)
# 8.1 例題
anti('8.1/1a', 4/(x**2+9), R(4, 3)*atan(x/3)); anti('8.1/1b', 4*x/(x**2+9), 2*ln(x**2+9)); anti('8.1/1c', 4*x**2/(x**2+9), 4*x-12*atan(x/3))
defi('8.1/2', (x+3)/sqrt(4-x**2), -sqrt(4-x**2)+3*asin(x/2), Integer(0), Integer(1), 2-sqrt(3)+pi/2, 1.839); assert near(4/math.sqrt(3), 2.309) and near(-math.sqrt(3)+math.pi/2, -.161)
anti('8.1/3', x**2/sqrt(16-x**6), asin(x**3/4)/3); anti('8.1/4', 1/(1+exp(x)), x-ln(1+exp(x))); anti('8.1/4b', 1/(1+exp(x)), -ln(1+exp(-x))); const('8.1/4', x-ln(1+exp(x)), -ln(1+exp(-x)), 0)
assert near(math.e/(1+math.e), .731) and near(1/(1+math.e), .269)
anti('8.1/5', Ct*ln(S), ln(S)**2/2); anti('8.1/6', tan(2*x)**2, tan(2*x)/2-x, R(1, 10), R(1, 3), R(1, 2))
for F in (S**2/2, -C**2/2, -cos(2*x)/4): anti('常數', S*C, F)
const('常數', S**2/2, -C**2/2, R(1, 2)); const('常數', S**2/2, -cos(2*x)/4, R(1, 4))
# 8.1 quiz
anti('q', x/(x**4+1), atan(x**2)/2); anti('q', (x**2+2*x+5)/(x**2+5), x+ln(x**2+5)); anti('q', 1/(x**2-4*x+13), atan((x-2)/3)/3); anti('q', 1/(1+C), Cs-Ct); anti('q', 1/(1+C), tan(x/2)); const('q', Cs-Ct, tan(x/2), 0)
# 8.2 例題
anti('8.2/1', x*exp(x), x*exp(x)-exp(x)); anti('8.2/1 du', (x+1)*exp(x), x*exp(x)); anti('8.2/2', x**2*ln(x), x**3/3*ln(x)-x**3/9); anti('8.2/3', ln(x), x*ln(x)-x)
I2 = x**3/3*ln(x)-x**3/9; assert simplify(3*I2-(x**3*ln(x)-x**3+R(2, 3)*x**3)) == 0
defi('8.2/4', asin(x), x*asin(x)+sqrt(1-x**2), Integer(0), Integer(1), pi/2-1, .571); assert near(pi/4, .785)
anti('8.2/5', x**2*S, -x**2*C+2*x*S+2*C); anti('8.2/6', Se**3, Se*T/2+ln(Se+T)/2); anti('8.2/6 積', 2*Se**3-Se, Se*T)
b = symbols('b', positive=True); assert simplify(b*ln(b)-(b-1)-(b*ln(b)-b+1)) == 0
# 8.2 quiz、對照表
anti('q', x**3*ln(x), x**4/4*ln(x)-x**4/16); anti('q', x*cos(x**2), sin(x**2)/2); assert integrate(x*exp(x), (x, 0, 1)) == 1
anti('q', x**2*exp(2*x), exp(2*x)*(x**2/2-x/2+R(1, 4))); anti('q', exp(x)*C, exp(x)*(C+S)/2); anti('表', ln(x)/x, ln(x)**2/2); anti('表', atan(x)/(1+x**2), atan(x)**2/2)
# 8.3 例題
anti('例 sin⁵cos', S**5*C, S**6/6); anti('8.3/1', S**3*C**4, -C**5/5+C**7/7)
F = 2*sqrt(S)-R(2, 5)*S**R(5, 2); defi('8.3/2', C**3/sqrt(S), F, pi/6, pi/3, F.subs(x, pi/3)-19*sqrt(2)/20, .239); g = lambda t: math.cos(t)**3/math.sqrt(math.sin(t))
assert near(F.subs(x, pi/3), 1.5820) and near(F.subs(x, pi/6), 1.3435) and near((math.sqrt(3)/2)**.5, .93060, 1e-5) and near((math.sqrt(3)/2)**2.5, .69795, 1e-5) and near(g(math.pi/6), .919) and near(g(math.pi/3), .134) and near(g(math.pi/4), .420) and near(.524*(.919+.134)/2, .276) and near(.524/6*(.919+4*.42+.134), .239)
anti('8.3/3', C**4, 3*x/8+sin(2*x)/4+sin(4*x)/32); anti('8.3/4', T**3/sqrt(Se), R(2, 3)*Se**R(3, 2)+2/sqrt(Se)); assert integrate(C**4, (x, 0, 2*pi)) == 3*pi/4
F5 = tan(3*x)**4/12+tan(3*x)**6/18; G5 = sec(3*x)**6/18-sec(3*x)**4/12; anti('8.3/5', sec(3*x)**4*tan(3*x)**3, F5, R(1, 10), R(1, 3), R(1, 5)); const('8.3/5', G5, F5, -R(1, 36))
defi('8.3/6', T**4, T**3/3-T+x, Integer(0), pi/4, pi/4-R(2, 3), .119); h = math.pi/60; assert near(sum(math.tan((i+.5)*h)**4 for i in range(15))*h, .1178, 5e-5) and near(math.pi/4-2/3, .1187, 5e-5) and near(1/3-1-math.pi/4, -1.452)
anti('8.3/7', Se/T**2, -Cs); anti('8.3/8', sin(5*x)*cos(4*x), -C/2-cos(9*x)/18); assert near(math.cos(2*math.pi/5), .309) and near((math.cos(math.pi/10)-math.cos(.9*math.pi))/2, .951)
for m, n in ((5, 4), (2, 7), (3, 3)):
    for p in (.37, 1.9):
        s, c = math.sin, math.cos; assert near(s(m*p)*s(n*p), (c((m-n)*p)-c((m+n)*p))/2, 1e-12) and near(s(m*p)*c(n*p), (s((m-n)*p)+s((m+n)*p))/2, 1e-12) and near(c(m*p)*c(n*p), (c((m-n)*p)+c((m+n)*p))/2, 1e-12)
def wallis(n): return prod([R(k-1, k) for k in range(3 if n % 2 else 2, n+1, 2)])*(1 if n % 2 else pi/2)
for n in range(2, 9):
    for f in (cos, sin): assert abs(Integral(f(x)**n, (x, 0, pi/2)).evalf(15)-N(wallis(n), 15)) < 1e-12, n
assert wallis(4) == 3*pi/16 and wallis(5) == R(8, 15)
# 8.3 quiz
anti('q', S**2, x/2-sin(2*x)/4); anti('q', Se*T**3, Se**3/3-Se); assert integrate(sin(3*x)*sin(5*x), (x, 0, 2*pi)) == 0
# 考古題
anti('2026-q1-1a', x*atan(x), ((x**2+1)*atan(x)-x)/2); anti('2024-q2-8a', ln(x)/x**3, -ln(x)/(2*x**2)-1/(4*x**2)); defi('2024-final-4c', ln(x), x*ln(x)-x, Integer(1), E**2, E**2+1, 8.389)
defi('2023-q2-6b', ln(x**2+1), x*ln(x**2+1)-2*x+2*atan(x), Integer(0), Integer(1), ln(2)-2+pi/2, .264); assert near((4*math.log(1.25)+math.log(2))/6, .264)
anti('2023-final-5a', x*Cs*Ct, -x*Cs-ln(Cs+Ct)); anti('2024-final-9a', x*asin(x**2), x**2/2*asin(x**2)+sqrt(1-x**4)/2, R(3, 10), R(7, 10), R(9, 10)); anti('2023-final-5c', atan(sqrt(x)), (x+1)*atan(sqrt(x))-sqrt(x))
anti('2026-mid-1d', x**2*exp(-x), -exp(-x)*(x**2+2*x+2)); anti('2026-q1-1b', exp(x)*S, exp(x)*(S-C)/2); anti('2026-mid-1b', exp(2*x)*S, exp(2*x)*(2*S-C)/5)
a, B = symbols('a B', positive=True); assert simplify(diff(exp(a*x)*(a*sin(B*x)-B*cos(B*x))/(a**2+B**2), x)-exp(a*x)*sin(B*x)) == 0
defi('2024-q2-5', pi*ln(x)**2, pi*(x*ln(x)**2-2*x*ln(x)+2*x), Integer(1), E, pi*(E-2), 2.257); assert near(math.pi*(math.e-1), 5.40, 5e-3)
anti('2026-q1-2a', C**5, S-2*S**3/3+S**5/5); assert 1-R(2, 3)+R(1, 5) == R(8, 15); anti('2026-mid-1a', S**3*C**2, -C**3/3+C**5/5); anti('2026-mid-1e', S**4, 3*x/8-sin(2*x)/4+sin(4*x)/32)
defi('2023-q2-6c', T**3*Se**2, T**4/4, Integer(0), pi/4, R(1, 4)); assert integrate((u**2-1)*u, (u, 1, sqrt(2))) == R(1, 4) and near((math.pi/4)**4/4, .095)
anti('2026-q1-2b', Se**4*T**2, T**3/3+T**5/5); F = Se**6/6-Se**4/4; G = T**4/4+T**6/6; anti('2024-final-4d', T**3*Se**4, F); anti('2024-final-4d b', T**3*Se**4, G); const('2024-final-4d', G, F, R(1, 12))
F = -Cs**6/6+Cs**4/4; G = -Ct**4/4-Ct**6/6; anti('2023-final-5b', Ct**3*Cs**4, F); anti('2023-final-5b b', Ct**3*Cs**4, G); const('2023-final-5b', F, G, R(1, 12))
# 綜合 quiz
anti('q', exp(sqrt(x)), 2*(sqrt(x)-1)*exp(sqrt(x))); anti('q', T*Se**2, T**2/2); anti('q', T*Se**2, Se**2/2); const('q', Se**2/2, T**2/2, R(1, 2)); anti('q', x*ln(x), x**2/2*ln(x)-x**2/4); anti('q', x/sqrt(9-x**2), -sqrt(9-x**2)); anti('q', S**2*C**2, x/8-sin(4*x)/32)
assert integrate(exp(-x**2), x).has(erf)
print('techniques: 全部通過')
