# 積分技巧（二）與瑕積分

**這一頁讀完，你要能做到**

- 看到 $\sqrt{a^2-u^2}$、$\sqrt{a^2+u^2}$、$\sqrt{u^2-a^2}$，選對代換，說得出 $\theta$ 的範圍，並用三角形換回 $x$。
- 把有理函數拆成部分分式：先看要不要長除，再分解分母，寫出足夠的項，最後解係數。
- 判斷一個積分是不是瑕積分，找出瑕點，拆開，寫成極限，再決定收斂或發散。
- 算不出反導函數時，用比較判斷法決定收斂或發散。
- 選讀：用梯形法與辛普森法算近似值，並保證誤差不超過指定的大小。

**怎麼讀。** 前兩個方法都有固定流程，錯誤集中在幾個地方：絕對值、忘了換上下限、少寫一項、沒有先長除。瑕積分的計算反而簡單，難在一開始有沒有看出它是瑕積分。

**先檢查先備知識。** 下面五題卡住的話，先補起來再往下讀。

:::qa 1. $\int\sec^3\theta\,d\theta$ 是多少？
$$\int\sec^3\theta\,d\theta=\frac12\sec\theta\tan\theta+\frac12\ln|\sec\theta+\tan\theta|+C$$
上一頁 8.2 例題 6 用分部積分推導過。這一頁會直接用。
:::
:::qa 2. $\int\cos^2\theta\,d\theta$ 怎麼算？
用降冪公式 $\cos^2\theta=\frac{1+\cos2\theta}2$，得到 $\frac\theta2+\frac{\sin2\theta}4+C$。也可以寫成 $\frac12(\theta+\sin\theta\cos\theta)+C$，因為 $\sin2\theta=2\sin\theta\cos\theta$。不熟的話回去讀上一頁 8.3 節。
:::
:::qa 3. $\sqrt{x^2}$ 等於什麼？
等於 $|x|$，不是 $x$。$x=-3$ 時 $\sqrt9=3$。開根號得到的一定不是負的。這件事決定了三角代換的 $\theta$ 範圍。
:::
:::qa 4. $\int\frac{dx}{2x+1}$ 和 $\int\frac{dx}{x^2+4}$ 各是多少？
$\frac12\ln|2x+1|+C$ 和 $\frac12\arctan\frac x2+C$。部分分式拆完之後，剩下的都是這兩種和次方型。不熟的話回去讀上一頁 8.1 節。
:::
:::qa 5. $\lim_{b\to\infty}be^{-b}$ 和 $\lim_{a\to0^+}a\ln a$ 各是多少？
都是 $0$。前者寫成 $\frac b{e^b}$，後者寫成 $\frac{\ln a}{1/a}$，用羅必達法則。瑕積分的最後一步常常就是這種極限。不熟的話回去讀 5.6 節。
:::

## 三角代換 {#trigsub 8.4}

:::why
工廠裡橫放的圓柱油槽，側面是半徑 $R$ 的圓。從圓心起算高度 $y$ 的地方，液面寬度是 $2\sqrt{R^2-y^2}$。要由油尺的讀數換算還剩多少油，得算 $\int2\sqrt{R^2-y^2}\,dy$。式子裡沒有多出來的 $y$ 可以湊 $du$，代換 $u=R^2-y^2$ 幫不上忙。拋物線形的懸索要算長度，會碰到 $\int\sqrt{1+x^2}\,dx$，情況一樣。這一節的方法專門消掉這種根號。
:::

:::video 8.4
:::

定理 8.2 與三種代換的整理，老師放在 8.5 那支影片的開頭，大約 2:45 到 5:35。

### 想法：讓根號裡變成完全平方

根號裡是兩項相加減，不能直接開。但是畢氏恆等式可以把兩項變成一項：

$$1-\sin^2\theta=\cos^2\theta,\quad1+\tan^2\theta=\sec^2\theta,\quad\sec^2\theta-1=\tan^2\theta$$

所以令 $u=a\sin\theta$，根號裡就只剩一個平方：

$$\begin{aligned}\sqrt{a^2-u^2}&=\sqrt{a^2-a^2\sin^2\theta}\\&=\sqrt{a^2(1-\sin^2\theta)}\\&=\sqrt{a^2\cos^2\theta}=a|\cos\theta|=a\cos\theta\end{aligned}$$

最後拿掉絕對值，是因為規定了 $-\frac\pi2\le\theta\le\frac\pi2$，這時 $\cos\theta\ge0$。沒有這個規定，最後一個等號就不成立。

:::theorem （三種三角代換 Trigonometric Substitution，$a\gt0$）
1. 看到 $\sqrt{a^2-u^2}$，令 $u=a\sin\theta$，$-\frac\pi2\le\theta\le\frac\pi2$。則 $\sqrt{a^2-u^2}=a\cos\theta$。
2. 看到 $\sqrt{a^2+u^2}$，令 $u=a\tan\theta$，$-\frac\pi2\lt\theta\lt\frac\pi2$。則 $\sqrt{a^2+u^2}=a\sec\theta$。
3. 看到 $\sqrt{u^2-a^2}$，令 $u=a\sec\theta$。則
$$\sqrt{u^2-a^2}=\begin{cases}a\tan\theta,&u\gt a,\ 0\le\theta\lt\frac\pi2\\-a\tan\theta,&u\lt-a,\ \frac\pi2\lt\theta\le\pi\end{cases}$$
:::

規定 $\theta$ 的範圍有兩個作用：

- **讓代換可以倒回去。** 在這些範圍裡，每個 $u$ 只對應一個 $\theta$，也就是 $\theta=\arcsin\frac ua$、$\arctan\frac ua$、$\operatorname{arcsec}\frac ua$。
- **決定絕對值怎麼拿掉。** 前兩型在範圍內 $\cos\theta$、$\sec\theta$ 都不是負的。第三型在 $u\lt-a$ 時 $\tan\theta\lt0$，要多一個負號。

:::predict 令 $u=\sqrt3\sec\theta$，當 $u=-2$ 時，$\sqrt{u^2-3}$ 等於 $\sqrt3\tan\theta$ 嗎？
不等於。$\sqrt{4-3}=1$。由 $\sec\theta=-\frac2{\sqrt3}$ 得 $\theta=\frac{5\pi}6$，$\sqrt3\tan\frac{5\pi}6=-1$。差了一個負號，所以要寫 $-\sqrt3\tan\theta$。
:::

:::widget techniques2_tri 三角形、θ 與根號
先選根號的型，再拉 $u$ 和 $a$。看三件事：根號落在哪一邊；由三角形讀出的 $\sin\theta$、$\cos\theta$、$\tan\theta$、$\sec\theta$ 是否等於用 $\theta$ 算出來的值；選第三型並把 $u$ 拉到 $-a$ 左邊時，為什麼 $a\tan\theta$ 變成負的。
:::

### 三角形怎麼畫

算完之後答案裡是 $\theta$，題目問的是 $x$。不用背換回的公式，畫一個直角三角形就好。

1. 由代換寫出一個比值。例如 $u=a\sin\theta$ 就是 $\sin\theta=\frac ua=\frac{\text{對邊}}{\text{斜邊}}$。
2. 把 $u$ 和 $a$ 標在這兩邊。
3. 用畢氏定理算第三邊。它一定就是題目裡的那個根號。
4. 需要什麼三角函數，直接從三邊讀。

| 代換 | 斜邊 | 對邊 | 鄰邊 |
|---|---|---|---|
| $u=a\sin\theta$ | $a$ | $u$ | $\sqrt{a^2-u^2}$ |
| $u=a\tan\theta$ | $\sqrt{a^2+u^2}$ | $u$ | $a$ |
| $u=a\sec\theta$ | $u$ | $\sqrt{u^2-a^2}$ | $a$ |

表裡把 $u$ 當成正的來畫。$u\lt0$ 時邊長取 $|u|$，三角函數的正負再依 $\theta$ 的象限決定。

第三邊若不是題目的根號，代換就選錯了，或邊標錯了。這是最快的檢查。

:::strategy 三角代換的四個步驟
1. **先問能不能用普通代換。** $\int x\sqrt{4-x^2}\,dx$ 令 $u=4-x^2$ 就好，不需要三角代換。
2. **整理成標準型。** $4x^2$ 看成 $(2x)^2$，有一次項就先配方。
3. **換掉三樣東西：** $x$、$dx$、根號。最常漏的是 $dx$。
4. **算完 $\theta$ 的積分再收尾。** 不定積分用三角形換回 $x$。定積分直接換上下限，不必換回。
:::

### 講義例題

:::example ch8/8.4/1 $\sqrt{a^2-u^2}$ 型
求 $\int\frac{dx}{x^2\sqrt{9-x^2}}$。

== 步驟
- 根號是 $\sqrt{3^2-x^2}$，令 $x=3\sin\theta,\ -\frac\pi2\lt\theta\lt\frac\pi2$ :: 「常數減平方」用正弦，$a=3$。分母不能是 $0$，所以端點不取，$\theta=0$ 也要排除。先試過 $u=9-x^2$ 不行，因為分子沒有 $x$。
- $dx=3\cos\theta\,d\theta$ :: 對 $\theta$ 微分。這一項一定要換。
- $\sqrt{9-x^2}=\sqrt{9-9\sin^2\theta}=3\cos\theta$ :: $1-\sin^2\theta=\cos^2\theta$，而且範圍內 $\cos\theta\gt0$。
- $\int\frac{dx}{x^2\sqrt{9-x^2}}=\int\frac{3\cos\theta\,d\theta}{(9\sin^2\theta)(3\cos\theta)}$ :: 三樣東西一起代入，$x^2=9\sin^2\theta$。
- $=\frac19\int\frac{d\theta}{\sin^2\theta}=\frac19\int\csc^2\theta\,d\theta$ :: 約掉 $3\cos\theta$。
- $=-\frac19\cot\theta+C$ :: 基本公式 $\int\csc^2\theta\,d\theta=-\cot\theta+C$。
- $\cot\theta=\frac{\text{鄰邊}}{\text{對邊}}=\frac{\sqrt{9-x^2}}x$ :: $\sin\theta=\frac x3$，所以對邊 $x$、斜邊 $3$、鄰邊 $\sqrt{9-x^2}$。
- $\int\frac{dx}{x^2\sqrt{9-x^2}}=-\frac{\sqrt{9-x^2}}{9x}+C$ :: 代回。

== 三角形
<figure data-fig="t1" style="margin:0"><svg viewBox="0 0 460 240" role="img" aria-label="sin θ = x/3。紅色那一邊是題目的根號。" style="display:block;margin:.4rem auto;width:100%;max-width:460px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M70 200H330V40Z" fill="#eef2fa"/><path d="M314 200v-16h16" stroke="#77716a" fill="none"/><path d="M114 200A44 44 0 0 0 107.5 176.9" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M70 200L330 200" stroke="#c0392b" stroke-width="3.4" stroke-linecap="round"/><path d="M330 200L330 40" stroke="#2c3e7a" stroke-width="3.4" stroke-linecap="round"/><path d="M70 200L330 40" stroke="#2c3e7a" stroke-width="3.4" stroke-linecap="round"/><text x="132" y="187" font-size="17" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ</text><text x="200" y="225" font-size="17" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">√(9 − x²)</text><text x="342" y="126" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="188" y="110" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">sin θ = x/3。紅色那一邊是題目的根號。</p></figure>

$x$ 是負的時候，$\theta$ 也是負的，$\cot\theta$ 和 $\frac{\sqrt{9-x^2}}x$ 都是負的，公式照樣成立。所以不必分兩種情形。

== 驗算與錯法
**微分回去。** 先微分 $\frac{\sqrt{9-x^2}}x$，用除法律：

$$\begin{aligned}\frac d{dx}\frac{\sqrt{9-x^2}}x&=\frac{\frac{-x}{\sqrt{9-x^2}}\cdot x-\sqrt{9-x^2}}{x^2}\\&=\frac{-x^2-(9-x^2)}{x^2\sqrt{9-x^2}}\\&=\frac{-9}{x^2\sqrt{9-x^2}}\end{aligned}$$

乘上 $-\frac19$，剛好是 $\frac1{x^2\sqrt{9-x^2}}$。

**常見錯法一。** 忘了換 $dx$，寫成 $\int\frac{d\theta}{9\sin^2\theta\cdot3\cos\theta}$。少了 $3\cos\theta$，不但約不掉，積分也變難。

**常見錯法二。** 停在 $-\frac19\cot\theta+C$。題目的變數是 $x$，答案也要是 $x$。
:::

:::example ch8/8.4/2 $\sqrt{a^2+u^2}$ 型，先看出 $u=2x$
求 $\int\frac{dx}{\sqrt{4x^2+1}}$。

== 步驟
- $4x^2+1=(2x)^2+1^2$ :: 「平方加平方」用正切。$u=2x$，$a=1$。
- 令 $2x=\tan\theta,\ -\frac\pi2\lt\theta\lt\frac\pi2$ :: 是 $2x$ 等於 $\tan\theta$，不是 $x$。
- $dx=\frac12\sec^2\theta\,d\theta$ :: $x=\frac12\tan\theta$，微分後帶著 $\frac12$。
- $\sqrt{4x^2+1}=\sqrt{\tan^2\theta+1}=\sec\theta$ :: 範圍內 $\sec\theta\gt0$。
- $\int\frac{dx}{\sqrt{4x^2+1}}=\int\frac{\frac12\sec^2\theta}{\sec\theta}d\theta=\frac12\int\sec\theta\,d\theta$ :: 約掉一個 $\sec\theta$。
- $=\frac12\ln|\sec\theta+\tan\theta|+C$ :: 基本公式。
- $\sec\theta=\sqrt{4x^2+1},\quad\tan\theta=2x$ :: 三角形：對邊 $2x$、鄰邊 $1$、斜邊 $\sqrt{4x^2+1}$。
- $=\frac12\ln\left|\sqrt{4x^2+1}+2x\right|+C$ :: 代回。

== 三角形
<figure data-fig="t2" style="margin:0"><svg viewBox="0 0 460 240" role="img" aria-label="tan θ = 2x。紅色那一邊是題目的根號。" style="display:block;margin:.4rem auto;width:100%;max-width:460px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M70 200H330V40Z" fill="#eef2fa"/><path d="M314 200v-16h16" stroke="#77716a" fill="none"/><path d="M114 200A44 44 0 0 0 107.5 176.9" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M70 200L330 200" stroke="#2c3e7a" stroke-width="3.4" stroke-linecap="round"/><path d="M330 200L330 40" stroke="#2c3e7a" stroke-width="3.4" stroke-linecap="round"/><path d="M70 200L330 40" stroke="#c0392b" stroke-width="3.4" stroke-linecap="round"/><text x="132" y="187" font-size="17" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ</text><text x="200" y="225" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="342" y="126" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">2x</text><text x="188" y="110" font-size="17" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">√(4x² + 1)</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">tan θ = 2x。紅色那一邊是題目的根號。</p></figure>

$\sqrt{4x^2+1}\gt\sqrt{4x^2}=|2x|$，所以 $\sqrt{4x^2+1}+2x$ 永遠是正的，絕對值寫不寫都對。

== 驗算與錯法
**微分回去。** 令 $w=\sqrt{4x^2+1}$，則 $w'=\frac{8x}{2w}=\frac{4x}w$。

$$\begin{aligned}\frac d{dx}\Big[\frac12\ln(w+2x)\Big]&=\frac12\cdot\frac{\frac{4x}w+2}{w+2x}\\&=\frac12\cdot\frac{2(2x+w)}{w(w+2x)}=\frac1w\end{aligned}$$

**常見錯法一。** 令 $x=\tan\theta$。這樣根號裡是 $4\tan^2\theta+1$，不是任何恆等式，消不掉。

**常見錯法二。** 令 $2x=\tan\theta$ 之後寫 $dx=\sec^2\theta\,d\theta$，漏掉 $\frac12$，答案大一倍。

**常見錯法三。** 寫成 $\frac12\arctan2x+C$。那是沒有根號的 $\int\frac{dx}{4x^2+1}$。
:::

:::example ch8/8.4/3 分數次方 [fold]
求 $\int\frac{dx}{(x^2+1)^{3/2}}$。

== 步驟
- $(x^2+1)^{3/2}=\left(\sqrt{x^2+1}\right)^3$ :: 分數次方裡藏著根號，所以也屬於三角代換。
- 令 $x=\tan\theta,\ -\frac\pi2\lt\theta\lt\frac\pi2$ :: 平方加平方，$a=1$。
- $dx=\sec^2\theta\,d\theta,\quad\sqrt{x^2+1}=\sec\theta$ :: $\tan^2\theta+1=\sec^2\theta$，$\sec\theta\gt0$。
- $\int\frac{dx}{(x^2+1)^{3/2}}=\int\frac{\sec^2\theta}{\sec^3\theta}d\theta$ :: 分母是 $\sec\theta$ 的三次方。
- $=\int\frac{d\theta}{\sec\theta}=\int\cos\theta\,d\theta=\sin\theta+C$ :: 約分後非常簡單。
- $\sin\theta=\frac{\text{對邊}}{\text{斜邊}}=\frac x{\sqrt{x^2+1}}$ :: 對邊 $x$、鄰邊 $1$、斜邊 $\sqrt{x^2+1}$。
- $\int\frac{dx}{(x^2+1)^{3/2}}=\frac x{\sqrt{x^2+1}}+C$ :: 代回。

== 三角形
<figure data-fig="t3" style="margin:0"><svg viewBox="0 0 460 240" role="img" aria-label="tan θ = x。紅色那一邊是題目的根號。" style="display:block;margin:.4rem auto;width:100%;max-width:460px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M70 200H330V40Z" fill="#eef2fa"/><path d="M314 200v-16h16" stroke="#77716a" fill="none"/><path d="M114 200A44 44 0 0 0 107.5 176.9" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M70 200L330 200" stroke="#2c3e7a" stroke-width="3.4" stroke-linecap="round"/><path d="M330 200L330 40" stroke="#2c3e7a" stroke-width="3.4" stroke-linecap="round"/><path d="M70 200L330 40" stroke="#c0392b" stroke-width="3.4" stroke-linecap="round"/><text x="132" y="187" font-size="17" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ</text><text x="200" y="225" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="342" y="126" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="188" y="110" font-size="17" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">√(x² + 1)</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">tan θ = x。紅色那一邊是題目的根號。</p></figure>

答案 $\frac x{\sqrt{x^2+1}}$ 永遠在 $-1$ 和 $1$ 之間，因為它是 $\sin\theta$。也就是說，$\frac1{(x^2+1)^{3/2}}$ 底下從 $0$ 往右的面積再怎麼加也不會超過 $1$。這是 8.8 節瑕積分的現象。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}\frac d{dx}\frac x{\sqrt{x^2+1}}&=\frac{\sqrt{x^2+1}-x\cdot\frac x{\sqrt{x^2+1}}}{x^2+1}\\&=\frac{(x^2+1)-x^2}{(x^2+1)^{3/2}}\\&=\frac1{(x^2+1)^{3/2}}\end{aligned}$$

**常見錯法。** 用次方公式寫成 $\frac{(x^2+1)^{-1/2}}{-1/2}+C$。微分它會得到 $\frac{2x}{(x^2+1)^{3/2}}$，多了 $2x$。
:::

:::example ch8/8.4/4 定積分直接換上下限
求 $\int_{\sqrt3}^2\frac{\sqrt{x^2-3}}x\,dx$。

== 步驟
- 令 $x=\sqrt3\sec\theta$ :: 「平方減常數」用正割，$a^2=3$，所以 $a=\sqrt3$。
- $dx=\sqrt3\sec\theta\tan\theta\,d\theta$ :: $\sec\theta$ 的導數是 $\sec\theta\tan\theta$。
- $x=\sqrt3:\ \sec\theta=1\Rightarrow\theta=0$ :: 換下限。
- $x=2:\ \sec\theta=\frac2{\sqrt3},\ \cos\theta=\frac{\sqrt3}2\Rightarrow\theta=\frac\pi6$ :: 換上限。取倒數變成 $\cos$ 比較好認。
- $\sqrt{x^2-3}=\sqrt{3\tan^2\theta}=\sqrt3|\tan\theta|=\sqrt3\tan\theta$ :: 區間裡 $x\gt0$，$0\le\theta\le\frac\pi6$，$\tan\theta\ge0$，絕對值可以拿掉。
- $\begin{aligned}&\int_{\sqrt3}^2\frac{\sqrt{x^2-3}}xdx\\&\quad=\int_0^{\pi/6}\frac{\sqrt3\tan\theta}{\sqrt3\sec\theta}\cdot\sqrt3\sec\theta\tan\theta\,d\theta\end{aligned}$ :: 函數、$dx$、上下限三個一起換。
- $=\sqrt3\int_0^{\pi/6}\tan^2\theta\,d\theta$ :: 約掉 $\sqrt3\sec\theta$。
- $=\sqrt3\int_0^{\pi/6}(\sec^2\theta-1)\,d\theta$ :: $\tan^2\theta$ 不在基本公式裡，換成 $\sec^2\theta-1$。
- $=\sqrt3\Big[\tan\theta-\theta\Big]_0^{\pi/6}$ :: 直接代 $\theta$ 的上下限，不必換回 $x$。
- $=\sqrt3\Big(\frac1{\sqrt3}-\frac\pi6\Big)=1-\frac{\sqrt3\pi}6\approx0.0931$ :: 下限代入是 $0$。

== 換回 x 的做法
<figure data-fig="t4" style="margin:0"><svg viewBox="0 0 460 240" role="img" aria-label="sec θ = x/√3。紅色那一邊是題目的根號。" style="display:block;margin:.4rem auto;width:100%;max-width:460px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M70 200H330V40Z" fill="#eef2fa"/><path d="M314 200v-16h16" stroke="#77716a" fill="none"/><path d="M114 200A44 44 0 0 0 107.5 176.9" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M70 200L330 200" stroke="#2c3e7a" stroke-width="3.4" stroke-linecap="round"/><path d="M330 200L330 40" stroke="#c0392b" stroke-width="3.4" stroke-linecap="round"/><path d="M70 200L330 40" stroke="#2c3e7a" stroke-width="3.4" stroke-linecap="round"/><text x="132" y="187" font-size="17" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ</text><text x="200" y="225" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">√3</text><text x="342" y="126" font-size="17" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">√(x² − 3)</text><text x="188" y="110" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">sec θ = x/√3。紅色那一邊是題目的根號。</p></figure>

不換上下限也可以。$\tan\theta=\frac{\sqrt{x^2-3}}{\sqrt3}$，$\theta=\operatorname{arcsec}\frac x{\sqrt3}$，所以反導函數是

$$\sqrt{x^2-3}-\sqrt3\operatorname{arcsec}\frac x{\sqrt3}$$

代 $x=2$ 得 $1-\sqrt3\cdot\frac\pi6$，代 $x=\sqrt3$ 得 $0$。結果相同，但多了換回的工作。

被積函數在這段從 $0$ 升到 $\frac12$，區間寬 $2-\sqrt3\approx0.268$，所以面積一定小於 $0.134$。$0.0931$ 合理。

== 驗算與錯法
**微分回去。** $x\gt\sqrt3$ 時 $\frac d{dx}\operatorname{arcsec}\frac x{\sqrt3}=\frac{\sqrt3}{x\sqrt{x^2-3}}$，所以

$$\begin{aligned}&\frac d{dx}\Big[\sqrt{x^2-3}-\sqrt3\operatorname{arcsec}\frac x{\sqrt3}\Big]\\&\quad=\frac x{\sqrt{x^2-3}}-\frac3{x\sqrt{x^2-3}}\\&\quad=\frac{x^2-3}{x\sqrt{x^2-3}}=\frac{\sqrt{x^2-3}}x\end{aligned}$$

**常見錯法一。** 積分已經換成 $\theta$，卻代 $\sqrt3$ 和 $2$：$\sqrt3[\tan\theta-\theta]_{\sqrt3}^2$。那是把 $x$ 的數字當成角度。

**常見錯法二。** 若題目改成從 $-2$ 到 $-\sqrt3$，還是寫 $\sqrt{x^2-3}=\sqrt3\tan\theta$。那時 $\theta$ 在第二象限，$\tan\theta\lt0$，要寫 $-\sqrt3\tan\theta$。被積函數在那一段是負的，正確的值是 $-0.0931$。
:::

:::example ee8/8.4/5 拋物線的弧長
求 $f(x)=\frac12x^2$ 從 $x=0$ 到 $x=1$ 的弧長。

== 步驟
- $s=\int_0^1\sqrt{1+[f'(x)]^2}\,dx$ :: 7.4 節的弧長公式。
- $f'(x)=x,\quad s=\int_0^1\sqrt{1+x^2}\,dx$ :: 沒有多的 $x$ 可以湊 $du$，不能用普通代換。
- 令 $x=\tan\theta,\ dx=\sec^2\theta\,d\theta$ :: 平方加平方，$a=1$。
- $x=0\Rightarrow\theta=0,\quad x=1\Rightarrow\theta=\frac\pi4$ :: 換上下限。
- $\sqrt{1+x^2}=\sec\theta$ :: $0\le\theta\le\frac\pi4$ 時 $\sec\theta\gt0$。
- $s=\int_0^{\pi/4}\sec\theta\cdot\sec^2\theta\,d\theta=\int_0^{\pi/4}\sec^3\theta\,d\theta$ :: 根號給一個 $\sec\theta$，$dx$ 給兩個。
- $=\frac12\Big[\sec\theta\tan\theta+\ln|\sec\theta+\tan\theta|\Big]_0^{\pi/4}$ :: 上一頁 8.2 例題 6 的結果。
- $=\frac12\big[\sqrt2+\ln(\sqrt2+1)\big]\approx1.148$ :: $\sec\frac\pi4=\sqrt2$、$\tan\frac\pi4=1$。下限是 $0+\ln1=0$。

== 圖形
<figure data-fig="arc" style="margin:0"><svg viewBox="0 0 460 270" role="img" aria-label="拋物線比兩端點的直線長一點" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0L130.0 220.0Z" fill="#dfe7f5"/><path d="M130.0 220.0L330.0 120.0" stroke="#a86b07" stroke-width="2" stroke-dasharray="6 5"/><path d="M130.0 220.0L132.2 220.0L134.4 220.0L136.7 219.9L138.9 219.8L141.1 219.7L143.3 219.6L145.6 219.4L147.8 219.2L150.0 219.0L152.2 218.8L154.4 218.5L156.7 218.2L158.9 217.9L161.1 217.6L163.3 217.2L165.6 216.8L167.8 216.4L170.0 216.0L172.2 215.5L174.4 215.1L176.7 214.6L178.9 214.0L181.1 213.5L183.3 212.9L185.6 212.3L187.8 211.7L190.0 211.0L192.2 210.3L194.4 209.6L196.7 208.9L198.9 208.1L201.1 207.4L203.3 206.6L205.6 205.7L207.8 204.9L210.0 204.0L212.2 203.1L214.4 202.2L216.7 201.2L218.9 200.2L221.1 199.2L223.3 198.2L225.6 197.2L227.8 196.1L230.0 195.0L232.2 193.9L234.4 192.7L236.7 191.6L238.9 190.4L241.1 189.1L243.3 187.9L245.6 186.6L247.8 185.3L250.0 184.0L252.2 182.7L254.4 181.3L256.7 179.9L258.9 178.5L261.1 177.0L263.3 175.6L265.6 174.1L267.8 172.5L270.0 171.0L272.2 169.4L274.4 167.8L276.7 166.2L278.9 164.6L281.1 162.9L283.3 161.2L285.6 159.5L287.8 157.8L290.0 156.0L292.2 154.2L294.4 152.4L296.7 150.6L298.9 148.7L301.1 146.8L303.3 144.9L305.6 143.0L307.8 141.0L310.0 139.0L312.2 137.0L314.4 135.0L316.7 132.9L318.9 130.8L321.1 128.7L323.3 126.6L325.6 124.4L327.8 122.2L330.0 120.0" stroke="#c0392b" stroke-width="7" opacity=".45" fill="none"/><circle cx="330.0" cy="120.0" r="5" fill="#c0392b"/><text x="339" y="126" font-size="14" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(1, 1/2)</text><text x="210" y="166" font-size="14" font-weight="600" fill="#a86b07" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">直線 1.118</text><text x="280" y="180" font-size="14" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">弧長 1.148</text><path d="M30.0 220.0H430.0M130.0 240.0V30.0" stroke="#77716a" fill="none"/><path d="M30.0 195.0L34.4 197.2L38.9 199.2L43.3 201.2L47.8 203.1L52.2 204.9L56.7 206.6L61.1 208.1L65.6 209.6L70.0 211.0L74.4 212.3L78.9 213.5L83.3 214.6L87.8 215.5L92.2 216.4L96.7 217.2L101.1 217.9L105.6 218.5L110.0 219.0L114.4 219.4L118.9 219.7L123.3 219.9L127.8 220.0L132.2 220.0L136.7 219.9L141.1 219.7L145.6 219.4L150.0 219.0L154.4 218.5L158.9 217.9L163.3 217.2L167.8 216.4L172.2 215.5L176.7 214.6L181.1 213.5L185.6 212.3L190.0 211.0L194.4 209.6L198.9 208.1L203.3 206.6L207.8 204.9L212.2 203.1L216.7 201.2L221.1 199.2L225.6 197.2L230.0 195.0L234.4 192.7L238.9 190.4L243.3 187.9L247.8 185.3L252.2 182.7L256.7 179.9L261.1 177.0L265.6 174.1L270.0 171.0L274.4 167.8L278.9 164.6L283.3 161.2L287.8 157.8L292.2 154.2L296.7 150.6L301.1 146.8L305.6 143.0L310.0 139.0L314.4 135.0L318.9 130.8L323.3 126.6L327.8 122.2L332.2 117.8L336.7 113.2L341.1 108.6L345.6 103.8L350.0 99.0L354.4 94.1L358.9 89.0L363.3 83.9L367.8 78.7L372.2 73.3L376.7 67.9L381.1 62.4L385.6 56.7L390.0 51.0L394.4 45.2L398.9 39.2L403.3 33.2L407.8 27.1L412.2 20.9L416.7 14.6L421.1 8.1L425.6 1.6L430.0 -5.0" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M230.0 220.0v5" stroke="#77716a"/><text x="230" y="239" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">0.5</text><path d="M330.0 220.0v5" stroke="#77716a"/><text x="330" y="239" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="123" y="125" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">0.5</text><text x="380" y="51" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x²/2</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">拋物線比兩端點的直線長一點</p></figure>

兩端點 $(0,0)$ 和 $(1,\frac12)$ 的直線距離是 $\sqrt{1.25}\approx1.118$。曲線比直線長一點，$1.148$ 合理。

== 驗算與錯法
**微分回去。** 換回 $x$ 後的反導函數是 $F(x)=\frac12\big[x\sqrt{1+x^2}+\ln(x+\sqrt{1+x^2})\big]$。

$$\begin{aligned}F'(x)&=\frac12\Big[\sqrt{1+x^2}+\frac{x^2}{\sqrt{1+x^2}}+\frac1{\sqrt{1+x^2}}\Big]\\&=\frac12\cdot\frac{(1+x^2)+x^2+1}{\sqrt{1+x^2}}\\&=\frac{1+x^2}{\sqrt{1+x^2}}=\sqrt{1+x^2}\end{aligned}$$

**常見錯法一。** 把 $\sqrt{1+x^2}$ 拆成 $1+x$，得到 $1.5$。根號不能分給兩項。

**常見錯法二。** 只換根號，忘了 $dx=\sec^2\theta\,d\theta$，算成 $\int_0^{\pi/4}\sec\theta\,d\theta\approx0.881$。比直線距離還短，一定錯。
:::

### 三個常用的結果

:::theorem 8.2（特殊積分公式 Special Integration Formulas，$a\gt0$）
1. $\int\sqrt{a^2-u^2}\,du=\frac12\Big(a^2\arcsin\frac ua+u\sqrt{a^2-u^2}\Big)+C$
2. 當 $u\gt a$ 時，
$$\begin{aligned}&\int\sqrt{u^2-a^2}\,du\\&\quad=\frac12\Big(u\sqrt{u^2-a^2}-a^2\ln\left|u+\sqrt{u^2-a^2}\right|\Big)+C\end{aligned}$$
3. $\begin{aligned}&\int\sqrt{u^2+a^2}\,du\\&\quad=\frac12\Big(u\sqrt{u^2+a^2}+a^2\ln\left|u+\sqrt{u^2+a^2}\right|\Big)+C\end{aligned}$
:::

三條都有 $\frac12u\sqrt{\cdots}$ 這一項。差別在另一項：$a^2-u^2$ 配 $\arcsin$，另外兩個配 $\ln$，而且 $\ln$ 前的正負號和根號裡 $a^2$ 的正負號相同。

:::supp 三條公式怎麼來的
**第 1 條。** 令 $u=a\sin\theta$，$du=a\cos\theta\,d\theta$，根號是 $a\cos\theta$：
$$\int\sqrt{a^2-u^2}\,du=a^2\int\cos^2\theta\,d\theta=\frac{a^2}2(\theta+\sin\theta\cos\theta)+C$$
代回 $\theta=\arcsin\frac ua$，$a\sin\theta=u$，$a\cos\theta=\sqrt{a^2-u^2}$，就是公式。

**第 3 條。** 令 $u=a\tan\theta$，$du=a\sec^2\theta\,d\theta$，根號是 $a\sec\theta$：
$$\begin{aligned}\int\sqrt{u^2+a^2}\,du&=a^2\int\sec^3\theta\,d\theta\\&=\frac{a^2}2\big(\sec\theta\tan\theta+\ln|\sec\theta+\tan\theta|\big)+C\end{aligned}$$
代回後 $\ln$ 裡面是 $\frac{\sqrt{u^2+a^2}+u}a$。拆出來的 $-\frac{a^2}2\ln a$ 是常數，併進 $C$。

**第 2 條。** 令 $u=a\sec\theta$，$du=a\sec\theta\tan\theta\,d\theta$，$u\gt a$ 時根號是 $a\tan\theta$：
$$\begin{aligned}\int\sqrt{u^2-a^2}\,du&=a^2\int\tan^2\theta\sec\theta\,d\theta\\&=a^2\int(\sec^3\theta-\sec\theta)\,d\theta\\&=\frac{a^2}2\big(\sec\theta\tan\theta-\ln|\sec\theta+\tan\theta|\big)+C\end{aligned}$$
代回同樣把 $\ln a$ 併進 $C$。

**用圓檢查第 1 條。** $\int_0^a\sqrt{a^2-u^2}\,du=\frac12\cdot a^2\cdot\frac\pi2=\frac{\pi a^2}4$，正是四分之一圓的面積。
:::

### 有一次項就先配方

$\sqrt{x^2-8x+20}$ 不在三型裡，因為多了 $-8x$。配方之後 $x^2-8x+20=(x-4)^2+4$，令 $u=x-4$、$a=2$，就是第二型。

:::warn 係數不是 1 時先提出來
$\sqrt{3+2x-x^2}$ 要先把負號提出：$3-(x^2-2x)=3-\big[(x-1)^2-1\big]=4-(x-1)^2$，所以是 $a=2$、$u=x-1$ 的第一型。直接寫成 $(x-1)^2+2$ 是**錯的**，代 $x=0$：左邊是 $3$，右邊是 $3$，碰巧相同；代 $x=1$：左邊是 $4$，右邊是 $2$。
:::

:::quiz 8.4 選代換
$\int\frac{dx}{\sqrt{25-4x^2}}$ 用三角代換時，應該令？
- [ ] $x=5\sin\theta$ :: 根號變成 $\sqrt{25-100\sin^2\theta}$，不是完全平方。要用整個 $2x$。
- [x] $2x=5\sin\theta$ :: 對。$4x^2=(2x)^2$，$u=2x$、$a=5$，根號變成 $5\cos\theta$。
- [ ] $2x=5\sec\theta$ :: 正割用在 $u^2-a^2$。這裡是常數減平方。
- [ ] $4x^2=5\sin\theta$ :: 平方後對不上。$u$ 是 $2x$，$a$ 是 $5$。
:::

:::quiz 8.4 不需要三角代換
下面哪一個用普通代換就能一步解決？
- [ ] $\int\sqrt{x^2+9}\,dx$ :: 沒有多的 $x$ 給 $du$，要用 $x=3\tan\theta$。
- [ ] $\int\frac{\sqrt{x^2+9}}{x^2}dx$ :: 分母的 $x^2$ 幫不上 $du=2x\,dx$。
- [ ] $\int\frac{dx}{x\sqrt{x^2-9}}$ :: 少了一個 $x$。這題可以套反正割公式。
- [x] $\int\frac x{\sqrt{x^2+9}}dx$ :: 對。令 $u=x^2+9$，$x\,dx=\frac12du$，答案是 $\sqrt{x^2+9}+C$。
:::

:::quiz 8.4 換回 x
令 $x=2\tan\theta$，算出答案是 $\sin\theta+C$。用 $x$ 表示是？
- [x] $\frac x{\sqrt{x^2+4}}+C$ :: 對。$\tan\theta=\frac x2$，對邊 $x$、鄰邊 $2$、斜邊 $\sqrt{x^2+4}$。
- [ ] $\frac x2+C$ :: 那是 $\tan\theta$。$\sin\theta$ 是對邊除以斜邊。
- [ ] $\frac2{\sqrt{x^2+4}}+C$ :: 那是 $\cos\theta$，用到了鄰邊。
- [ ] $\frac x{\sqrt{4-x^2}}+C$ :: 斜邊算錯。兩股是 $x$ 和 $2$，斜邊是平方相加再開根號。
:::

:::quiz 8.4 絕對值
$x\lt-3$ 時令 $x=3\sec\theta$，$\frac\pi2\lt\theta\lt\pi$。$\sqrt{x^2-9}$ 等於？
- [ ] $3\tan\theta$ :: 這時 $\tan\theta\lt0$，但開根號不能是負的。
- [ ] $3\sec\theta$ :: 那是 $x$ 本身，而且是負的。
- [x] $-3\tan\theta$ :: 對。$\sqrt{9\tan^2\theta}=3|\tan\theta|$，$\tan\theta$ 是負的，所以加負號。
- [ ] $3\cos\theta$ :: 那是正弦代換的結果。
:::

:::quiz 8.4 換上下限
$\int_0^2\sqrt{4-x^2}\,dx$ 令 $x=2\sin\theta$，會變成？
- [ ] $\int_0^24\cos^2\theta\,d\theta$ :: 上下限沒有換。$x=2$ 對應 $\sin\theta=1$。
- [ ] $\int_0^{\pi/2}2\cos\theta\,d\theta$ :: 漏了 $dx=2\cos\theta\,d\theta$。
- [ ] $\int_0^{\pi}4\cos^2\theta\,d\theta$ :: $\sin\theta=1$ 在規定範圍內是 $\theta=\frac\pi2$。
- [x] $\int_0^{\pi/2}4\cos^2\theta\,d\theta$ :: 對。值是 $4\cdot\frac\pi4=\pi$，正是半徑 $2$ 的四分之一圓。
:::

## 部分分式 {#pfrac 8.5}

:::why
物體落下時，空氣阻力大約和速度平方成正比：$m\frac{dv}{dt}=mg-kv^2$。要知道多久會加速到某個速度，把 $dt$ 移到一邊，得到 $t=\int\frac{m}{mg-kv^2}\,dv$。分母可以分解成兩個一次式相乘，但基本公式裡沒有這種積分。把它拆成兩個簡單分式相加，每一個都只是對數。控制課分析馬達的響應時，拆的也是同樣的分式。
:::

:::video 8.5
:::

例題 4、解係數的整理與最後三個提醒，老師放在 8.8 第一支影片的開頭，0:17 到 16:15。

### 想法：把通分倒過來做

通分是這樣：

$$\frac1{x-3}-\frac1{x-2}=\frac{(x-2)-(x-3)}{(x-3)(x-2)}=\frac1{x^2-5x+6}$$

左邊每一項都會積，右邊不會。所以遇到右邊，就想辦法變回左邊：

$$\begin{aligned}\int\frac{dx}{x^2-5x+6}&=\int\Big(\frac1{x-3}-\frac1{x-2}\Big)dx\\&=\ln|x-3|-\ln|x-2|+C\end{aligned}$$

這就是部分分式（partial fractions）。它把一個難的分式，換成幾個分母比較簡單的分式。

:::supp 同一題用三角代換要多久
講義用這題比較兩種方法。先配方：$x^2-5x+6=\left(x-\frac52\right)^2-\left(\frac12\right)^2$。令 $x-\frac52=\frac12\sec\theta$，$dx=\frac12\sec\theta\tan\theta\,d\theta$，分母變成 $\frac14\tan^2\theta$：

$$\begin{aligned}\int\frac{dx}{x^2-5x+6}&=\int\frac{\frac12\sec\theta\tan\theta}{\frac14\tan^2\theta}d\theta\\&=2\int\csc\theta\,d\theta\\&=2\ln|\csc\theta-\cot\theta|+C\end{aligned}$$

三角形的斜邊是 $2x-5$，鄰邊是 $1$，對邊是 $2\sqrt{x^2-5x+6}$。當 $x\gt3$：

$$\begin{aligned}2\ln\left|\frac{2x-5}{2\sqrt{x^2-5x+6}}-\frac1{2\sqrt{x^2-5x+6}}\right|&=2\ln\left|\frac{x-3}{\sqrt{x^2-5x+6}}\right|\\&=2\ln\sqrt{\frac{x-3}{x-2}}\\&=\ln|x-3|-\ln|x-2|\end{aligned}$$

答案一樣，但長得多。只要分母能因式分解，就用部分分式。
:::

### 四個步驟

:::strategy 把 $\frac{N(x)}{D(x)}$ 拆成部分分式
1. **假分式先長除。** 分子次數大於或等於分母次數時，先寫成多項式加真分式：$\frac ND=(\text{多項式})+\frac{N_1}D$。後面只處理 $\frac{N_1}D$。
2. **把分母完全分解**成一次因式 $(px+q)^m$ 和不可約二次因式 $(ax^2+bx+c)^n$。
3. **一次因式** $(px+q)^m$ 要寫 $m$ 項，分子都是常數：
$$\frac{A_1}{px+q}+\frac{A_2}{(px+q)^2}+\cdots+\frac{A_m}{(px+q)^m}$$
4. **不可約二次因式** $(ax^2+bx+c)^n$ 要寫 $n$ 項，分子都是一次式：
$$\begin{aligned}&\frac{B_1x+C_1}{ax^2+bx+c}+\frac{B_2x+C_2}{(ax^2+bx+c)^2}\\&\quad+\cdots+\frac{B_nx+C_n}{(ax^2+bx+c)^n}\end{aligned}$$
:::

不可約（irreducible）是指在實數裡不能再分解，也就是判別式 $b^2-4ac\lt0$。$x^2+4$ 不可約。$x^2-4=(x-2)(x+2)$ 可以分解，要當成兩個一次因式。

| 分母 | 要寫的項 | 未知數個數 |
|---|---|---|
| $(x-3)(x-2)$ | $\frac A{x-3}+\frac B{x-2}$ | $2$ |
| $x(x+1)^2$ | $\frac Ax+\frac B{x+1}+\frac C{(x+1)^2}$ | $3$ |
| $x(x-1)(x^2+4)$ | $\frac Ax+\frac B{x-1}+\frac{Cx+D}{x^2+4}$ | $4$ |
| $(x^2+2)^2$ | $\frac{Ax+B}{x^2+2}+\frac{Cx+D}{(x^2+2)^2}$ | $4$ |
| $x^3(x^2+1)$ | $\frac Ax+\frac B{x^2}+\frac C{x^3}+\frac{Dx+E}{x^2+1}$ | $5$ |

最後一欄剛好等於分母的次數。寫完先數一次，少了就是漏項。

### 為什麼不能少寫

:::predict $\frac x{(x-1)^2}$ 能不能寫成 $\frac A{(x-1)^2}$？
不能。分母相同，分子就要相同，$x=A$。可是 $A$ 是固定的數，$x$ 會變。加上低一次的項才行：$x=A(x-1)+B$，得 $A=1$、$B=1$，所以 $\frac x{(x-1)^2}=\frac1{x-1}+\frac1{(x-1)^2}$。
:::

二次因式只放常數也不行。$\frac x{x^2+1}=\frac A{x^2+1}$ 同樣推出 $x=A$。分母是二次式時，真分式的分子最高可以到一次，所以要給 $Bx+C$ 兩個未知數。

真分式的分子次數比分母小，如果分母是 $n$ 次，分子就有 $n$ 個係數。要對上 $n$ 個係數，就需要 $n$ 個未知數。這就是上表最後一欄的由來。

:::widget techniques2_pf 拆成幾項才夠
按上方選題目，再按項的名稱把它拿掉或加回來。粗的藍線是原式，紅虛線是你選的項加起來。右表比對通分後的分子，每一個次方都相同才算拆成功。先把重根的低次項拿掉，看差在哪裡，再試「假分式」少掉常數 $Q$ 的情形。
:::

### 怎麼解係數

通分去掉分母後，會得到一個多項式等式，講義叫它基本方程式（basic equation）。它對**所有** $x$ 都成立，因此可以代任何數字，也可以比較係數。

:::strategy 解基本方程式的原則
**一次因式**

1. 把每個一次因式的根代進去。一次就能得到一個係數。
2. 有重根時，先代根得到最高次那一項的係數，再把已知的係數放回去，代別的簡單數字（$x=0$、$x=1$）解剩下的。

**二次因式**

1. 展開基本方程式。
2. 依 $x$ 的次方整理。
3. 兩邊同次方的係數相等，得到聯立方程式。
4. 解聯立方程式。
:::

實際做題時兩種混著用最快：先代根得到幾個係數，再比最高次與常數項。

:::note 原式在 $x=3$ 沒有定義，為什麼可以代 $x=3$？
代的是去掉分母後的多項式等式，不是原來的分式。兩個多項式在 $x=3$ 以外的無限多個點都相等，它們的差是一個有無限多個根的多項式，只能是 $0$。所以在 $x=3$ 也相等。
:::

拆完之後，每一種項都積得出來：

| 項 | 積分 |
|---|---|
| $\frac A{px+q}$ | $\frac Ap\ln\lvert px+q\rvert$ |
| $\frac A{(px+q)^m}$，$m\ge2$ | $\frac Ap\cdot\frac{(px+q)^{1-m}}{1-m}$ |
| $\frac{Bx}{x^2+a^2}$ | $\frac B2\ln(x^2+a^2)$ |
| $\frac C{x^2+a^2}$ | $\frac Ca\arctan\frac xa$ |
| $\frac{Bx}{(x^2+a^2)^n}$，$n\ge2$ | 令 $u=x^2+a^2$，次方公式 |
| $\frac C{(x^2+a^2)^n}$，$n\ge2$ | 令 $x=a\tan\theta$ |

二次因式有一次項時先配方。$x^2+bx+c$ 令 $u=x+\frac b2$；$x^2$ 的係數不是 $1$，先把它提出來。

### 講義例題

:::example ch8/8.5/1 相異的一次因式
寫出 $\frac1{x^2-5x+6}$ 的部分分式。

== 步驟
- 分子 $0$ 次，分母 $2$ 次 :: 已經是真分式，不用長除。
- $x^2-5x+6=(x-3)(x-2)$ :: 找兩數相乘得 $6$、相加得 $-5$。
- $\frac1{x^2-5x+6}=\frac A{x-3}+\frac B{x-2}$ :: 兩個不同的一次因式，各一項，分子是常數。
- $1=A(x-2)+B(x-3)$ :: 兩邊同乘 $(x-3)(x-2)$。這就是基本方程式。
- 代 $x=3$：$1=A(1)+B(0)\Rightarrow A=1$ :: 代 $x-3$ 的根，$B$ 那項消失。
- 代 $x=2$：$1=A(0)+B(-1)\Rightarrow B=-1$ :: 代 $x-2$ 的根，$A$ 那項消失。
- $\frac1{x^2-5x+6}=\frac1{x-3}-\frac1{x-2}$ :: 寫回去。

== 比較係數的做法
把基本方程式展開：$1=(A+B)x+(-2A-3B)$。

- $x$ 的係數：$0=A+B$
- 常數項：$1=-2A-3B$

由第一式 $B=-A$，代入第二式得 $1=-2A+3A=A$，所以 $A=1$、$B=-1$。結果相同，但代根比較快。

**遮住法。** 要找 $A$，把原式分母的 $(x-3)$ 遮住，其餘代 $x=3$：$\frac1{3-2}=1$。要找 $B$，遮住 $(x-2)$，代 $x=2$：$\frac1{2-3}=-1$。它和代根是同一件事，只適用於不重複的一次因式，以及重根的最高次項。

== 驗算與錯法
**通分回去。**

$$\frac1{x-3}-\frac1{x-2}=\frac{(x-2)-(x-3)}{(x-3)(x-2)}=\frac1{x^2-5x+6}$$

**代數字。** $x=5$：左邊 $\frac1{25-25+6}=\frac16$，右邊 $\frac12-\frac13=\frac16$。

積分後得 $\ln|x-3|-\ln|x-2|+C$。微分它就回到 $\frac1{x-3}-\frac1{x-2}$。

**常見錯法一。** 寫 $\int\frac{dx}{x^2-5x+6}=\ln|x^2-5x+6|+C$。微分後分子是 $2x-5$，不是 $1$。

**常見錯法二。** 兩個係數放反，得到 $\frac{-1}{x-3}+\frac1{x-2}$。代 $x=5$ 得 $-\frac16$，馬上看得出錯。
:::

:::example ch8/8.5/2 重複的一次因式
求 $\int\frac{5x^2+20x+6}{x^3+2x^2+x}\,dx$。

== 步驟
- 分子 $2$ 次，分母 $3$ 次 :: 真分式，不用長除。
- $x^3+2x^2+x=x(x^2+2x+1)=x(x+1)^2$ :: 先提出 $x$，剩下是完全平方。
- $\frac{5x^2+20x+6}{x(x+1)^2}=\frac Ax+\frac B{x+1}+\frac C{(x+1)^2}$ :: $(x+1)^2$ 是重根，一次方和二次方都要寫。
- $5x^2+20x+6=A(x+1)^2+Bx(x+1)+Cx$ :: 同乘 $x(x+1)^2$。每一項乘上它缺少的因式。
- 代 $x=0$：$6=A$ :: 後兩項都有 $x$，全部消失。
- 代 $x=-1$：$5-20+6=-C\Rightarrow C=9$ :: 前兩項有 $(x+1)$，消失。
- 代 $x=1$：$31=4A+2B+C=24+2B+9$ :: 根用完了，$B$ 還不知道，再代一個簡單的數。
- $2B=-2\Rightarrow B=-1$ :: 解出來。
- $\int\Big(\frac6x-\frac1{x+1}+\frac9{(x+1)^2}\Big)dx$ :: 換成三個簡單的積分。
- $=6\ln|x|-\ln|x+1|+9\cdot\frac{(x+1)^{-1}}{-1}+C$ :: 前兩項是對數。第三項是次方型，**不是**對數。
- $=\ln\left|\frac{x^6}{x+1}\right|-\frac9{x+1}+C$ :: 用對數律合併，不合併也可以。

== 比較係數檢查
展開右邊：$A(x^2+2x+1)+B(x^2+x)+Cx$。

| 次方 | 題目 | 右邊 | 代入 $A=6$、$B=-1$、$C=9$ |
|---|---|---|---|
| $x^2$ | $5$ | $A+B$ | $6-1=5$ |
| $x$ | $20$ | $2A+B+C$ | $12-1+9=20$ |
| 常數 | $6$ | $A$ | $6$ |

三個都對，拆法正確。只看 $x^2$ 的係數也能直接得到 $B=5-A=-1$，比代 $x=1$ 更快。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}&\frac d{dx}\Big[6\ln|x|-\ln|x+1|-\frac9{x+1}\Big]\\&\quad=\frac6x-\frac1{x+1}+\frac9{(x+1)^2}\\&\quad=\frac{6(x+1)^2-x(x+1)+9x}{x(x+1)^2}\\&\quad=\frac{5x^2+20x+6}{x(x+1)^2}\end{aligned}$$

最後一步的分子是 $6x^2+12x+6-x^2-x+9x$。

**常見錯法一。** 只寫 $\frac Ax+\frac C{(x+1)^2}$。基本方程式變成 $A(x+1)^2+Cx$，$x^2$ 的係數是 $A=5$，常數項卻要 $A=6$，互相矛盾。

**常見錯法二。** 寫 $\int\frac9{(x+1)^2}dx=9\ln(x+1)^2$。分母的導數是 $2(x+1)$，不是常數。要用次方公式。
:::

:::example ch8/8.5/3 一次因式和二次因式
求 $\int\frac{2x^3-4x-8}{(x^2-x)(x^2+4)}\,dx$。

== 步驟
- 分子 $3$ 次，分母 $4$ 次 :: 真分式。
- $(x^2-x)(x^2+4)=x(x-1)(x^2+4)$ :: $x^2-x$ 還能分解。$x^2+4$ 的判別式是 $-16$，不可約。
- $\frac{2x^3-4x-8}{x(x-1)(x^2+4)}=\frac Ax+\frac B{x-1}+\frac{Cx+D}{x^2+4}$ :: 二次因式的分子是一次式。四個未知數，和分母的次數相同。
- $\begin{aligned}2x^3-4x-8&=A(x-1)(x^2+4)\\&\quad+Bx(x^2+4)+(Cx+D)x(x-1)\end{aligned}$ :: 同乘分母。
- 代 $x=0$：$-8=A(-1)(4)\Rightarrow A=2$ :: 後兩項有 $x$，消失。
- 代 $x=1$：$2-4-8=5B\Rightarrow B=-2$ :: 第一、三項有 $(x-1)$，消失。
- $x^3$ 的係數：$2=A+B+C\Rightarrow C=2$ :: 三項的最高次分別給 $A$、$B$、$C$。
- 代 $x=-1$：$-6=-10A-5B+2(-C+D)$ :: 左邊 $-2+4-8=-6$。右邊第一項 $(-2)(5)A$，第二項 $(-1)(5)B$，第三項 $(-C+D)(-1)(-2)$。
- $-6=-20+10+2(-2+D)\Rightarrow D=4$ :: 代入已知的 $A$、$B$、$C$。
- $\int\Big(\frac2x-\frac2{x-1}+\frac{2x}{x^2+4}+\frac4{x^2+4}\Big)dx$ :: 把 $\frac{2x+4}{x^2+4}$ 拆成兩項，一項變對數，一項變反正切。
- $\int\frac{2x}{x^2+4}dx=\ln(x^2+4)$ :: 分子正好是分母的導數。
- $\int\frac4{x^2+4}dx=4\cdot\frac12\arctan\frac x2=2\arctan\frac x2$ :: $a=2$，前面有 $\frac1a$。
- $\begin{aligned}&=2\ln|x|-2\ln|x-1|\\&\quad+\ln(x^2+4)+2\arctan\frac x2+C\end{aligned}$ :: 合併四項。

== 為什麼要再拆一次
$\frac{2x+4}{x^2+4}$ 的分子混了兩種成分：$2x$ 是分母導數的倍數，$4$ 是常數。前者給 $\ln$，後者給 $\arctan$。不可約二次因式幾乎每次都要這樣拆。

代 $x=2$ 檢查拆法：原式分子 $16-8-8=0$，右邊是 $1-2+\frac{8}{8}=0$。再代 $x=3$：左邊 $\frac{34}{78}=\frac{17}{39}$，右邊 $\frac23-1+\frac{10}{13}=\frac{26-39+30}{39}=\frac{17}{39}$。

== 驗算與錯法
**微分回去。** 前兩項合併成 $\frac2x-\frac2{x-1}=\frac{-2}{x(x-1)}$，後兩項是 $\frac{2x+4}{x^2+4}$。

$$\begin{aligned}&\frac{-2}{x(x-1)}+\frac{2x+4}{x^2+4}\\&\quad=\frac{-2(x^2+4)+(2x+4)(x^2-x)}{x(x-1)(x^2+4)}\\&\quad=\frac{-2x^2-8+2x^3+2x^2-4x}{x(x-1)(x^2+4)}\\&\quad=\frac{2x^3-4x-8}{x(x-1)(x^2+4)}\end{aligned}$$

**常見錯法一。** 二次因式只寫 $\frac C{x^2+4}$。只剩三個未知數，由 $x=0$ 和 $x=1$ 得 $A=2$、$B=-2$ 後，$x^3$ 的係數是 $A+B=0$，但題目是 $2$。

**常見錯法二。** 不分解 $x^2-x$，寫成 $\frac{Ax+B}{x^2-x}$。這不算錯，但它還是積不出來，最後仍要分解。
:::

:::example ch8/8.5/4 重複的二次因式 [fold]
求 $\int\frac{8x^3+13x}{(x^2+2)^2}\,dx$。

== 步驟
- 分子 $3$ 次，分母 $4$ 次 :: 真分式。$x^2+2$ 不可約，重複兩次。
- $\frac{8x^3+13x}{(x^2+2)^2}=\frac{Ax+B}{x^2+2}+\frac{Cx+D}{(x^2+2)^2}$ :: 一次方、二次方各一項，分子都是一次式。
- $8x^3+13x=(Ax+B)(x^2+2)+Cx+D$ :: 同乘 $(x^2+2)^2$。沒有實根可以代，改用比較係數。
- $=Ax^3+Bx^2+(2A+C)x+(2B+D)$ :: 展開並依次方整理。
- $x^3:\ A=8,\qquad x^2:\ B=0$ :: 左邊沒有 $x^2$ 項，所以 $B=0$。
- $x:\ 13=2A+C\Rightarrow C=-3$ :: 代入 $A=8$。
- 常數：$0=2B+D\Rightarrow D=0$ :: 代入 $B=0$。
- $\int\frac{8x}{x^2+2}dx-\int\frac{3x}{(x^2+2)^2}dx$ :: 兩個積分的分子都只有 $x$，都能令 $u=x^2+2$。
- 令 $u=x^2+2,\ x\,dx=\frac12du$ :: 兩個用同一個代換。
- $=4\int\frac{du}u-\frac32\int u^{-2}\,du$ :: $8\cdot\frac12=4$，$3\cdot\frac12=\frac32$。
- $=4\ln|u|+\frac3{2u}+C$ :: $\int u^{-2}du=-u^{-1}$，負負得正。
- $=4\ln(x^2+2)+\frac3{2(x^2+2)}+C$ :: $x^2+2\gt0$，不需要絕對值。

== 不用部分分式也可以
分子只有奇次方，可以提出 $x$：$8x^3+13x=x(8x^2+13)$。一開始就令 $u=x^2+2$，則 $x^2=u-2$：

$$\begin{aligned}\int\frac{(8x^2+13)\,x\,dx}{(x^2+2)^2}&=\frac12\int\frac{8(u-2)+13}{u^2}du\\&=\frac12\int\Big(\frac8u-\frac3{u^2}\Big)du\\&=4\ln u+\frac3{2u}+C\end{aligned}$$

先看有沒有代換可用，常常能省掉解係數。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}&\frac d{dx}\Big[4\ln(x^2+2)+\frac32(x^2+2)^{-1}\Big]\\&\quad=\frac{8x}{x^2+2}-\frac{3x}{(x^2+2)^2}\\&\quad=\frac{8x(x^2+2)-3x}{(x^2+2)^2}=\frac{8x^3+13x}{(x^2+2)^2}\end{aligned}$$

**常見錯法。** 只寫 $\frac{Cx+D}{(x^2+2)^2}$。這會變成 $8x^3+13x=Cx+D$，三次式不可能等於一次式。
:::

### 動手拆之前，先看這三件事

講義最後提醒：不是每個有理函數都要用部分分式。

1. **分子是不是分母導數的倍數？** 是的話直接是對數。
$$\int\frac{x^2+1}{x^3+3x-4}dx=\frac13\int\frac{3x^2+3}{x^3+3x-4}dx=\frac13\ln|x^3+3x-4|+C$$
2. **分子分母能不能約分？** 約完可能就不用拆了。
$$\begin{aligned}\int\frac{x^2-x-2}{x^3-2x-4}dx&=\int\frac{(x+1)(x-2)}{(x-2)(x^2+2x+2)}dx\\&=\int\frac{x+1}{x^2+2x+2}dx\\&=\frac12\ln|x^2+2x+2|+C\end{aligned}$$
3. **不是有理函數，代換後會不會變成有理函數？** 例如 $u=\sin x$：
$$\int\frac{\cos x}{\sin x(\sin x-1)}dx=\int\frac{du}{u(u-1)}$$

第三個接著拆：$\frac1{u(u-1)}=\frac1{u-1}-\frac1u$，所以答案是 $\ln|\sin x-1|-\ln|\sin x|+C$。考古題很喜歡這一型，$u$ 常是 $e^x$、$\tan x$ 或整個根號。

:::warn 忘記長除
$\frac{x^2}{x^2-1}$ 直接設成 $\frac A{x-1}+\frac B{x+1}$ 會怎樣？去分母得 $x^2=A(x+1)+B(x-1)$。代根得到 $A=\frac12$、$B=-\frac12$，看起來一切正常。但右邊是 $\frac12(x+1)-\frac12(x-1)=1$，不是 $x^2$。

正確做法先除出 $1$：$\frac{x^2}{x^2-1}=1+\frac1{x^2-1}=1+\frac12\cdot\frac1{x-1}-\frac12\cdot\frac1{x+1}$。代根**不會**告訴你忘了長除，所以第一步一定要比次數。
:::

:::quiz 8.5 寫出正確的項
$\frac{x+4}{x^2(x^2+9)}$ 應該拆成？
- [ ] $\frac A{x^2}+\frac B{x^2+9}$ :: 分母是 $4$ 次，要 $4$ 個未知數，這裡只有兩個。
- [ ] $\frac Ax+\frac B{x^2}+\frac C{x^2+9}$ :: 二次因式的分子要是 $Cx+D$。
- [x] $\frac Ax+\frac B{x^2}+\frac{Cx+D}{x^2+9}$ :: 對。$x^2$ 是一次因式 $x$ 重複兩次，$x^2+9$ 不可約。
- [ ] $\frac{Ax+B}{x^2}+\frac C{x+3}+\frac D{x-3}$ :: $x^2+9$ 在實數裡不能分解。$x^2-9$ 才可以。
:::

:::quiz 8.5 第一步
$\int\frac{x^3}{x^2-4}dx$ 的第一步應該是？
- [x] 長除，得到 $x+\frac{4x}{x^2-4}$ :: 對。分子次數比較大。剩下的 $\frac{4x}{x^2-4}$ 直接用 $u=x^2-4$，答案是 $\frac{x^2}2+2\ln|x^2-4|+C$。
- [ ] 設 $\frac A{x-2}+\frac B{x+2}$ :: 它是假分式。兩個常數湊不出 $x^3$。
- [ ] 令 $x=2\sec\theta$ :: 做得到，但沒有根號，繞遠路。
- [ ] 寫成 $\ln|x^2-4|+C$ :: 分子不是分母導數的倍數。
:::

:::quiz 8.5 解係數
$\frac{3x+5}{(x-1)(x+3)}=\frac A{x-1}+\frac B{x+3}$，$A$ 是多少？
- [ ] $1$ :: 那是 $B$。代 $x=-3$：$-4=-4B$。
- [x] $2$ :: 對。$3x+5=A(x+3)+B(x-1)$，代 $x=1$ 得 $8=4A$。
- [ ] $8$ :: 忘了除以 $x+3$ 在 $x=1$ 的值 $4$。
- [ ] $3$ :: $3$ 是 $A+B$，也就是 $x$ 的係數。
:::

:::quiz 8.5 積分每一項
$\int\frac5{(x-2)^3}dx$ 等於？
- [ ] $5\ln|(x-2)^3|+C$ :: 只有一次方的分母才得到對數。
- [ ] $-\frac5{(x-2)^2}+C$ :: 次方加一變 $-2$，要除以 $-2$，不是 $-1$。
- [ ] $-\frac5{4(x-2)^4}+C$ :: $-3$ 加 $1$ 是 $-2$，不是 $-4$。
- [x] $-\frac5{2(x-2)^2}+C$ :: 對。$5\cdot\frac{(x-2)^{-2}}{-2}$。
:::

:::quiz 8.5 選方法
下面哪一個的分子剛好是分母的導數，一步就能用對數公式？
- [x] $\int\frac{2x+5}{x^2+5x+6}dx$ :: 對。分子就是分母的導數，答案是 $\ln|x^2+5x+6|+C$。
- [ ] $\int\frac{dx}{x^2+5x+6}$ :: 分母是 $(x+2)(x+3)$，分子是常數，不是分母的導數 $2x+5$，要拆。
- [ ] $\int\frac{x}{x^2+5x+6}dx$ :: 分子差了常數項，要拆。
- [ ] $\int\frac{dx}{x(x^2+1)}$ :: 分子不是分母的導數。拆成 $\frac1x-\frac x{x^2+1}$ 再積分。
:::

## 數值積分 {#numeric 8.6*}

:::why
測引擎的示功圖時，感測器每隔一段體積記下一次缸內壓力。活塞做的功是 $W=\int P\,dV$，但你手上只有十幾個數據點，沒有 $P(V)$ 的公式。就算有公式也不一定積得出來，例如 $\int e^{-x^2}dx$ 寫不成初等函數。這時候改成估計面積，而且要說得出誤差最多是多少。
:::

:::video 8.6
:::

這一節是選讀，可以先跳到 8.8，需要時再回來。

### 梯形法：用斜線當屋頂

把 $[a,b]$ 分成 $n$ 等份，每份寬 $\Delta x=\frac{b-a}n$，分點是 $a=x_0\lt x_1\lt\cdots\lt x_n=b$。每一小段用直線連接曲線上的兩點，形成一個梯形。第 $i$ 個梯形的面積是

$$\frac{f(x_{i-1})+f(x_i)}2\cdot\frac{b-a}n$$

全部加起來時，中間每個分點同時屬於左右兩個梯形，所以算了兩次。頭尾只算一次。

:::theorem 8.3（梯形法 Trapezoidal Rule）
設 $f$ 在 $[a,b]$ 連續，則
$$\begin{aligned}\int_a^bf(x)\,dx\approx\frac{b-a}{2n}\big[&f(x_0)+2f(x_1)+2f(x_2)\\&+\cdots+2f(x_{n-1})+f(x_n)\big]\end{aligned}$$
當 $n\to\infty$，右邊趨近 $\int_a^bf(x)\,dx$。
:::

:::supp 為什麼 $n\to\infty$ 會趨近積分
把梯形和改寫成右端點的黎曼和，加上頭尾的修正：
$$\sum_{i=1}^nf(x_i)\Delta x+\frac{[f(a)-f(b)]\Delta x}2$$
第一項的極限就是定積分。第二項等於 $\frac{[f(a)-f(b)](b-a)}{2n}$，分子是固定的數，$n\to\infty$ 時趨近 $0$。

中點法（Midpoint Rule）是另一種選擇：$\sum f\Big(\frac{x_{i-1}+x_i}2\Big)\Delta x$，用每段中點的高度當長方形的高。
:::

### 辛普森法：用拋物線當屋頂

直線只能貼合兩點。拋物線可以貼合三點，更接近彎曲的曲線。先看拋物線底下的面積怎麼算。

:::theorem 8.4（二次函數的積分）
若 $p(x)=Ax^2+Bx+C$，則
$$\int_a^bp(x)\,dx=\frac{b-a}6\Big[p(a)+4p\Big(\frac{a+b}2\Big)+p(b)\Big]$$
:::

:::supp 定理 8.4 的證明
把中點移到原點，令 $h=\frac{b-a}2$，$p(t)=\alpha t^2+\beta t+\gamma$，從 $-h$ 積到 $h$。奇次項抵消：
$$\int_{-h}^hp(t)\,dt=\frac{2\alpha h^3}3+2\gamma h=\frac h3(2\alpha h^2+6\gamma)$$
另一方面 $p(-h)+4p(0)+p(h)$ $=(2\alpha h^2+2\gamma)+4\gamma$ $=2\alpha h^2+6\gamma$。兩邊相同，而 $\frac h3=\frac{b-a}6$。
:::

把每**兩**個小段當一組，用一條拋物線通過三個分點。一組的寬是 $\frac{2(b-a)}n$，代入定理 8.4 得到

$$\frac{b-a}{3n}\big[f(x_0)+4f(x_1)+f(x_2)\big]$$

各組相加，組和組的交界點算了兩次，所以係數是 $1,4,2,4,2,\dots,4,1$。

:::theorem 8.5（辛普森法 Simpson's Rule）
設 $f$ 在 $[a,b]$ 連續，$n$ 是**偶數**，則
$$\begin{aligned}\int_a^bf(x)\,dx\approx\frac{b-a}{3n}\big[&f(x_0)+4f(x_1)+2f(x_2)+4f(x_3)\\&+\cdots+4f(x_{n-1})+f(x_n)\big]\end{aligned}$$
當 $n\to\infty$，右邊趨近 $\int_a^bf(x)\,dx$。
:::

為什麼 $n$ 一定要偶數：小段要兩個兩個配成一組。$n$ 是奇數時會剩下一段沒有拋物線可用。

:::widget techniques2_num 梯形法、辛普森法與誤差
先用梯形法，把 $n$ 從 $2$ 拉到 $20$。再換成辛普森法，看同樣的 $n$ 誤差小多少。下表列出 $n$、$2n$、$4n$：誤差界每次剛好變成 $\frac14$ 或 $\frac1{16}$，實際誤差只是接近這個倍數。最後選三次多項式，看辛普森法的誤差。
:::

### 誤差最多有多大

:::theorem 8.6（梯形法與辛普森法的誤差）
若 $f''$ 在 $[a,b]$ 連續，梯形法的誤差 $E$ 滿足
$$|E|\le\frac{(b-a)^3}{12n^2}\Big[\max_{a\le x\le b}|f''(x)|\Big]$$
若 $f^{(4)}$ 在 $[a,b]$ 連續，辛普森法的誤差 $E$ 滿足
$$|E|\le\frac{(b-a)^5}{180n^4}\Big[\max_{a\le x\le b}|f^{(4)}(x)|\Big]$$
:::

- $f''$ 衡量彎曲程度。直線的 $f''=0$，梯形法完全準確，誤差界也是 $0$。
- $n$ 加倍，梯形法的誤差界變成 $\frac14$，辛普森法的變成 $\frac1{16}$。
- 這是**上限**。實際誤差通常更小。
- 最大值要取**絕對值**在**整個區間**上的最大值，不是只看兩個端點。例如 $f''(x)=-\sin x$ 在 $[0,\pi]$ 的兩端都是 $0$，但 $|f''|$ 的最大值是 $1$，發生在中間。

### 講義例題

:::example ch8_2024/8.6/1 梯形法
用梯形法估計 $\int_0^\pi\sin x\,dx$，比較 $n=4$ 與 $n=8$ 的結果。

== 步驟

**n = 4**

- $\Delta x=\frac\pi4,\quad x_i=0,\frac\pi4,\frac\pi2,\frac{3\pi}4,\pi$ :: 四段要五個分點。
- $\frac{b-a}{2n}=\frac\pi8$ :: 公式前面的係數。
- $\frac\pi8\Big[\sin0+2\sin\frac\pi4+2\sin\frac\pi2+2\sin\frac{3\pi}4+\sin\pi\Big]$ :: 頭尾係數 $1$，中間係數 $2$。
- $=\frac\pi8\big[0+\sqrt2+2+\sqrt2+0\big]=\frac{\pi(1+\sqrt2)}4$ :: $2\cdot\frac{\sqrt2}2=\sqrt2$。
- $\approx1.896$ :: 計算機。

**n = 8**

- $\Delta x=\frac\pi8,\quad\frac{b-a}{2n}=\frac\pi{16}$ :: 八段，九個分點。
- $\sin\frac\pi8=\sin\frac{7\pi}8,\ \sin\frac{3\pi}8=\sin\frac{5\pi}8$ :: 函數對 $x=\frac\pi2$ 對稱，可以合併。
- $\frac\pi{16}\Big[4\sin\frac\pi8+4\sin\frac\pi4+4\sin\frac{3\pi}8+2\Big]$ :: 三對各出現兩次，乘以係數 $2$ 後是 $4$。中間的 $\sin\frac\pi2=1$ 只有一個。
- $=\frac\pi{16}\Big[2+2\sqrt2+4\sin\frac\pi8+4\sin\frac{3\pi}8\Big]$ :: $4\cdot\frac{\sqrt2}2=2\sqrt2$。
- $\approx1.974$ :: $\sin\frac\pi8\approx0.38268$，$\sin\frac{3\pi}8\approx0.92388$。

== 圖形
<figure data-fig="trap" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center"><div style="flex:1 1 260px;max-width:460px"><svg viewBox="0 0 460 270" role="img" aria-label="n = 4：弦在曲線下方，低估" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4Z" fill="#dfe7f5"/><path d="M52.2 218.4L139.5 109.2L226.8 64.0L314.0 109.2L401.3 218.4Z" fill="#fbeccb"/><path d="M52.2 218.4V218.4" stroke="#c9a65a"/><path d="M139.5 218.4V109.2" stroke="#c9a65a"/><path d="M226.8 218.4V64.0" stroke="#c9a65a"/><path d="M314.0 218.4V109.2" stroke="#c9a65a"/><path d="M401.3 218.4V218.4" stroke="#c9a65a"/><path d="M52.2 218.4L139.5 109.2L226.8 64.0L314.0 109.2L401.3 218.4" stroke="#a86b07" stroke-width="2.6" fill="none"/><path d="M30.0 218.4H430.0M52.2 240.0V30.0" stroke="#77716a" fill="none"/><path d="M52.2 218.4L56.1 213.0L60.0 207.6L63.9 202.2L67.7 196.9L71.6 191.6L75.5 186.3L79.4 181.0L83.3 175.8L87.1 170.7L91.0 165.6L94.9 160.5L98.8 155.6L102.6 150.7L106.5 145.9L110.4 141.2L114.3 136.6L118.2 132.0L122.0 127.6L125.9 123.3L129.8 119.1L133.7 115.1L137.5 111.1L141.4 107.3L145.3 103.6L149.2 100.1L153.1 96.7L156.9 93.5L160.8 90.4L164.7 87.4L168.6 84.7L172.5 82.0L176.3 79.6L180.2 77.3L184.1 75.2L188.0 73.3L191.8 71.5L195.7 70.0L199.6 68.6L203.5 67.3L207.4 66.3L211.2 65.5L215.1 64.8L219.0 64.3L222.9 64.1L226.8 64.0L230.6 64.1L234.5 64.3L238.4 64.8L242.3 65.5L246.1 66.3L250.0 67.3L253.9 68.6L257.8 70.0L261.7 71.5L265.5 73.3L269.4 75.2L273.3 77.3L277.2 79.6L281.1 82.0L284.9 84.7L288.8 87.4L292.7 90.4L296.6 93.5L300.4 96.7L304.3 100.1L308.2 103.6L312.1 107.3L316.0 111.1L319.8 115.1L323.7 119.1L327.6 123.3L331.5 127.6L335.4 132.0L339.2 136.6L343.1 141.2L347.0 145.9L350.9 150.7L354.7 155.6L358.6 160.5L362.5 165.6L366.4 170.7L370.3 175.8L374.1 181.0L378.0 186.3L381.9 191.6L385.8 196.9L389.7 202.2L393.5 207.6L397.4 213.0L401.3 218.4" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M226.8 218.4v5" stroke="#77716a"/><text x="227" y="237" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/2</text><path d="M401.3 218.4v5" stroke="#77716a"/><text x="401" y="237" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π</text><text x="45" y="69" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="227" y="154" font-size="19" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1.896</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">n = 4：弦在曲線下方，低估</p></div><div style="flex:1 1 260px;max-width:460px"><svg viewBox="0 0 460 270" role="img" aria-label="n = 8：弦在曲線下方，低估" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4L52.2 218.4Z" fill="#dfe7f5"/><path d="M52.2 218.4L95.9 159.3L139.5 109.2L183.1 75.7L226.8 64.0L270.4 75.7L314.0 109.2L357.7 159.3L401.3 218.4Z" fill="#fbeccb"/><path d="M52.2 218.4V218.4" stroke="#c9a65a"/><path d="M95.9 218.4V159.3" stroke="#c9a65a"/><path d="M139.5 218.4V109.2" stroke="#c9a65a"/><path d="M183.1 218.4V75.7" stroke="#c9a65a"/><path d="M226.8 218.4V64.0" stroke="#c9a65a"/><path d="M270.4 218.4V75.7" stroke="#c9a65a"/><path d="M314.0 218.4V109.2" stroke="#c9a65a"/><path d="M357.7 218.4V159.3" stroke="#c9a65a"/><path d="M401.3 218.4V218.4" stroke="#c9a65a"/><path d="M52.2 218.4L95.9 159.3L139.5 109.2L183.1 75.7L226.8 64.0L270.4 75.7L314.0 109.2L357.7 159.3L401.3 218.4" stroke="#a86b07" stroke-width="2.6" fill="none"/><path d="M30.0 218.4H430.0M52.2 240.0V30.0" stroke="#77716a" fill="none"/><path d="M52.2 218.4L56.1 213.0L60.0 207.6L63.9 202.2L67.7 196.9L71.6 191.6L75.5 186.3L79.4 181.0L83.3 175.8L87.1 170.7L91.0 165.6L94.9 160.5L98.8 155.6L102.6 150.7L106.5 145.9L110.4 141.2L114.3 136.6L118.2 132.0L122.0 127.6L125.9 123.3L129.8 119.1L133.7 115.1L137.5 111.1L141.4 107.3L145.3 103.6L149.2 100.1L153.1 96.7L156.9 93.5L160.8 90.4L164.7 87.4L168.6 84.7L172.5 82.0L176.3 79.6L180.2 77.3L184.1 75.2L188.0 73.3L191.8 71.5L195.7 70.0L199.6 68.6L203.5 67.3L207.4 66.3L211.2 65.5L215.1 64.8L219.0 64.3L222.9 64.1L226.8 64.0L230.6 64.1L234.5 64.3L238.4 64.8L242.3 65.5L246.1 66.3L250.0 67.3L253.9 68.6L257.8 70.0L261.7 71.5L265.5 73.3L269.4 75.2L273.3 77.3L277.2 79.6L281.1 82.0L284.9 84.7L288.8 87.4L292.7 90.4L296.6 93.5L300.4 96.7L304.3 100.1L308.2 103.6L312.1 107.3L316.0 111.1L319.8 115.1L323.7 119.1L327.6 123.3L331.5 127.6L335.4 132.0L339.2 136.6L343.1 141.2L347.0 145.9L350.9 150.7L354.7 155.6L358.6 160.5L362.5 165.6L366.4 170.7L370.3 175.8L374.1 181.0L378.0 186.3L381.9 191.6L385.8 196.9L389.7 202.2L393.5 207.6L397.4 213.0L401.3 218.4" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M226.8 218.4v5" stroke="#77716a"/><text x="227" y="237" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/2</text><path d="M401.3 218.4v5" stroke="#77716a"/><text x="401" y="237" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π</text><text x="45" y="69" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="227" y="154" font-size="19" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1.974</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">n = 8：弦在曲線下方，低估</p></div></div></figure>

$\sin x$ 在 $(0,\pi)$ 向下凹，弦永遠在曲線下方，所以梯形法一定低估。

== 驗算與錯法
**和精確值比。** $\int_0^\pi\sin x\,dx=\big[-\cos x\big]_0^\pi=2$。

| $n$ | 近似 | 誤差 | 誤差界 $\frac{\pi^3}{12n^2}$ |
|---|---|---|---|
| $4$ | $1.8961$ | $0.1039$ | $0.1615$ |
| $8$ | $1.9742$ | $0.0258$ | $0.0404$ |

$|f''|=|\sin x|\le1$。兩次的誤差都在界內。$n$ 加倍，誤差從 $0.1039$ 變成 $0.0258$，大約是 $\frac14$。

**常見錯法。** 每一點都乘 $2$，包括頭尾。這題 $\sin0=\sin\pi=0$，所以看不出錯，換一個函數就會出錯。
:::

:::example ch8_2024/8.6/2 辛普森法
用辛普森法估計 $\int_0^\pi\sin x\,dx$，比較 $n=4$ 與 $n=8$ 的結果。

== 步驟

**n = 4**

- $\frac{b-a}{3n}=\frac\pi{12}$ :: 分母是 $3n$，不是 $2n$。$n=4$ 是偶數，可以用。
- $\frac\pi{12}\Big[\sin0+4\sin\frac\pi4+2\sin\frac\pi2+4\sin\frac{3\pi}4+\sin\pi\Big]$ :: 係數 $1,4,2,4,1$。
- $=\frac\pi{12}\big[2\sqrt2+2+2\sqrt2\big]=\frac{\pi(1+2\sqrt2)}6$ :: $4\cdot\frac{\sqrt2}2=2\sqrt2$，再約掉 $2$。
- $\approx2.0046$ :: 計算機。

**n = 8**

- $\frac{b-a}{3n}=\frac\pi{24}$ :: 係數是 $1,4,2,4,2,4,2,4,1$。
- $\frac\pi{24}\Big[8\sin\frac\pi8+8\sin\frac{3\pi}8+4\sin\frac\pi4+2\sin\frac\pi2\Big]$ :: 奇數編號的四點係數是 $4$，兩兩相同。偶數編號的 $\frac\pi4,\frac\pi2,\frac{3\pi}4$ 係數是 $2$。
- $=\frac\pi{24}\Big[8\sin\frac\pi8+8\sin\frac{3\pi}8+2\sqrt2+2\Big]$ :: 代入特殊角。
- $\approx2.0003$ :: 同樣用 $0.38268$ 和 $0.92388$。

== 和梯形法比較
| $n$ | 梯形法 | 誤差 | 辛普森法 | 誤差 |
|---|---|---|---|---|
| $4$ | $1.8961$ | $0.1039$ | $2.0046$ | $0.0046$ |
| $8$ | $1.9742$ | $0.0258$ | $2.0003$ | $0.0003$ |

兩種方法用的是同樣五個（或九個）函數值，只是加權不同。辛普森法用 $n=4$ 就比梯形法用 $n=8$ 準。

== 驗算與錯法
**和誤差界比。** $f^{(4)}(x)=\sin x$，最大值 $1$。$n=4$ 時的界是 $\frac{\pi^5}{180\cdot4^4}\approx0.00664$，實際誤差 $0.00456$ 在界內。$n=8$ 時的界是 $0.000415$，實際誤差 $0.000269$。

**另一個關係。** 辛普森法等於梯形法的組合：$S_{8}=\frac{4T_8-T_4}3$。代入 $\frac{4(1.97423)-1.89612}3\approx2.0003$，和上面相同。

**常見錯法。** 係數寫成 $1,2,4,2,1$。奇數編號的點是每條拋物線的中點，才是 $4$。
:::

:::example ch8_2024/8.6/3 要分幾段才夠準
決定 $n$，使梯形法估計 $\int_0^1\sqrt{1+x^2}\,dx$ 的誤差不超過 $0.01$。

== 步驟
- $|E|\le\frac{(b-a)^3}{12n^2}\max|f''|$ :: 誤差界裡唯一不知道的是 $\max|f''|$，先求它。
- $f'(x)=\frac x{\sqrt{1+x^2}}$ :: 連鎖律。
- $f''(x)=\frac{\sqrt{1+x^2}-\frac{x^2}{\sqrt{1+x^2}}}{1+x^2}=\frac1{(1+x^2)^{3/2}}$ :: 除法律，分子通分後是 $1$。
- $\max_{0\le x\le1}|f''(x)|=f''(0)=1$ :: 分母隨 $x$ 增加而變大，所以 $f''$ 遞減且為正，最大值在 $x=0$。
- $|E|\le\frac{(1-0)^3}{12n^2}\cdot1=\frac1{12n^2}$ :: 代入 $a=0$、$b=1$。
- $\frac1{12n^2}\le\frac1{100}\iff n^2\ge\frac{100}{12}$ :: 要求界不超過 $0.01$。兩邊都是正數，交叉相乘不變號。
- $n\ge\sqrt{\frac{100}{12}}\approx2.89$ :: 開根號。
- 取 $n=3$ :: $n$ 是整數，要**往上**取。

== 圖形
<figure data-fig="hyp" style="margin:0"><svg viewBox="0 0 460 270" role="img" aria-label="曲線向上凹，弦在上方，梯形法高估" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M112.4 221.4L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 112.0L112.4 221.4Z" fill="#dfe7f5"/><path d="M112.4 221.4L112.4 112.0L190.8 106.1L269.2 90.0L347.6 66.7L347.6 221.4Z" fill="#fbeccb"/><path d="M112.4 221.4V112.0" stroke="#c9a65a"/><path d="M190.8 221.4V106.1" stroke="#c9a65a"/><path d="M269.2 221.4V90.0" stroke="#c9a65a"/><path d="M347.6 221.4V66.7" stroke="#c9a65a"/><path d="M112.4 112.0L190.8 106.1L269.2 90.0L347.6 66.7" stroke="#a86b07" stroke-width="2.6" fill="none"/><text x="230" y="178" font-size="17" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">n = 3：1.1544</text><path d="M30.0 221.4H430.0M112.4 240.0V30.0" stroke="#77716a" fill="none"/><path d="M53.5 108.7L57.5 109.1L61.4 109.5L65.3 109.9L69.2 110.2L73.1 110.5L77.1 110.8L81.0 111.1L84.9 111.3L88.8 111.5L92.7 111.7L96.7 111.8L100.6 111.9L104.5 112.0L108.4 112.0L112.4 112.0L116.3 112.0L120.2 112.0L124.1 111.9L128.0 111.8L132.0 111.7L135.9 111.5L139.8 111.3L143.7 111.1L147.6 110.8L151.6 110.5L155.5 110.2L159.4 109.9L163.3 109.5L167.3 109.1L171.2 108.7L175.1 108.2L179.0 107.7L182.9 107.2L186.9 106.7L190.8 106.1L194.7 105.5L198.6 104.9L202.5 104.3L206.5 103.6L210.4 102.9L214.3 102.2L218.2 101.5L222.2 100.7L226.1 99.9L230.0 99.1L233.9 98.3L237.8 97.4L241.8 96.6L245.7 95.7L249.6 94.8L253.5 93.9L257.5 92.9L261.4 91.9L265.3 91.0L269.2 90.0L273.1 88.9L277.1 87.9L281.0 86.8L284.9 85.8L288.8 84.7L292.7 83.6L296.7 82.5L300.6 81.3L304.5 80.2L308.4 79.0L312.4 77.9L316.3 76.7L320.2 75.5L324.1 74.3L328.0 73.0L332.0 71.8L335.9 70.5L339.8 69.3L343.7 68.0L347.6 66.7L351.6 65.4L355.5 64.1L359.4 62.8L363.3 61.5L367.3 60.2L371.2 58.8L375.1 57.5L379.0 56.1L382.9 54.7L386.9 53.3L390.8 52.0L394.7 50.6L398.6 49.2L402.5 47.7L406.5 46.3" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M190.8 221.4v5" stroke="#77716a"/><text x="191" y="240" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1/3</text><path d="M269.2 221.4v5" stroke="#77716a"/><text x="269" y="240" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2/3</text><path d="M347.6 221.4v5" stroke="#77716a"/><text x="348" y="240" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="228" y="69" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = √(1 + x²)</text><text x="216" y="140" font-size="14" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">f″(0) = 1 最大</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">曲線向上凹，弦在上方，梯形法高估</p></figure>

曲線在 $x=0$ 附近彎得最厲害，越往右越接近直線。所以最大值在左端點。

== 驗算與錯法
**真的算一次 $n=3$。**

$$\begin{aligned}T_3&=\frac16\Big[1+2\sqrt{1+\tfrac19}+2\sqrt{1+\tfrac49}+\sqrt2\Big]\\&\approx1.1544\end{aligned}$$

精確值就是 8.4 節的弧長 $\frac12[\sqrt2+\ln(1+\sqrt2)]\approx1.1478$。誤差約 $0.0066\le0.01$，符合要求。若用 $n=2$，$T_2\approx1.1626$，誤差約 $0.0148$，超過了。

**常見錯法一。** 把 $2.89$ 四捨五入或捨去。捨去得到 $n=2$，不符合要求。

**常見錯法二。** 用 $f''(1)=\frac1{2\sqrt2}\approx0.354$ 當最大值，得到 $n\ge1.72$，取 $n=2$，實際誤差超過 $0.01$。
:::

:::quiz 8.6 係數
辛普森法 $n=6$ 時，七個函數值的係數依序是？
- [ ] $1,2,2,2,2,2,1$ :: 這是梯形法。
- [ ] $1,4,4,4,4,4,1$ :: 兩組拋物線的交界點算兩次 $1$，係數是 $2$。
- [ ] $1,2,4,2,4,2,1$ :: $4$ 和 $2$ 放反了。$x_1$ 是第一條拋物線的中點，係數是 $4$。
- [x] $1,4,2,4,2,4,1$ :: 對。三條拋物線，中點係數 $4$，交界係數 $2$。
:::

:::quiz 8.6 誤差界
某個梯形近似用 $n=10$，誤差界是 $0.08$。想把誤差界降到 $0.005$，$n$ 至少要多少？
- [ ] $20$ :: 加倍只變成 $\frac14$，也就是 $0.02$。
- [x] $40$ :: 對。要縮小 $16$ 倍，$n^2$ 要變 $16$ 倍，所以 $n$ 變 $4$ 倍。
- [ ] $160$ :: 誤差界和 $n^2$ 成反比，不是和 $n$ 成反比。
- [ ] $80$ :: 這會降到 $\frac1{64}$，比需要的多。
:::

:::quiz 8.6 何時完全準確
哪一種情形辛普森法 $n=2$ 會得到精確值？
- [ ] $\int_0^1e^x\,dx$ :: $f^{(4)}=e^x\ne0$，有誤差。
- [ ] $\int_0^1x^4\,dx$ :: $f^{(4)}=24$。$n=2$ 得到 $\frac5{24}$，精確值是 $\frac15$。
- [x] $\int_0^1(x^3-x)\,dx$ :: 對。三次多項式的 $f^{(4)}=0$，誤差界是 $0$。
- [ ] $\int_0^1\sqrt x\,dx$ :: $f^{(4)}$ 在 $0$ 附近沒有上限，連誤差界的公式都不能用。
:::

## 瑕積分 {#improper 8.8}

:::why
把質量 $m$ 的探測器從地球表面送到離地心 $r$ 的地方，引力是 $\frac{GMm}{r^2}$。要讓它永遠不掉回來，得把它送到無窮遠，需要的功是 $\int_R^\infty\frac{GMm}{r^2}dr$。距離是無限的，功會不會也是無限？答案是有限的 $\frac{GMm}R$，由它就能算出脫離速度。如果引力是和 $\frac1r$ 成正比，答案就會是無限，沒有火箭離得開。差別只在次方，這一節就是要學會判斷。
:::

:::video 8.8
:::

### 哪些積分是瑕積分

定積分 $\int_a^bf(x)\,dx$ 的定義要求區間 $[a,b]$ 有限，而且微積分基本定理要求 $f$ 在 $[a,b]$ 連續。下面兩種情形不符合要求，叫做瑕積分（improper integral）：

- **第一型：** 上限或下限是 $\infty$ 或 $-\infty$。
- **第二型：** $f$ 在 $[a,b]$ 裡有無窮不連續點，也就是在某個 $c$，從左邊或右邊靠近時 $f(x)\to\infty$ 或 $-\infty$。這個 $c$ 常叫做瑕點。

第一型一眼就看得出來。第二型沒有任何記號提醒你，$\int_{-1}^2\frac{dx}{x^3}$ 看起來和普通定積分一模一樣。所以拿到任何定積分，先檢查：**分母在區間裡會不會是 $0$？$\ln$ 裡面會不會是 $0$？**

處理方法只有一招：先積到一個安全的地方，再取極限。

### 第一型：積到無窮遠

:::definition 8.1（無窮上下限的瑕積分 Improper Integrals with Infinite Integration Limits）
1. 若 $f$ 在 $[a,\infty)$ 連續，則
$$\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^bf(x)\,dx$$
2. 若 $f$ 在 $(-\infty,b]$ 連續，則
$$\int_{-\infty}^bf(x)\,dx=\lim_{a\to-\infty}\int_a^bf(x)\,dx$$
3. 若 $f$ 在 $(-\infty,\infty)$ 連續，則
$$\int_{-\infty}^\infty f(x)\,dx=\int_{-\infty}^cf(x)\,dx+\int_c^\infty f(x)\,dx$$
其中 $c$ 是任意實數。

前兩種情形，極限存在（有限）就說瑕積分**收斂**（converges），否則**發散**（diverges）。第三種情形，右邊兩個只要有一個發散，左邊就發散。
:::

$\infty$ 不是數，不能代進反導函數。$\big[F(x)\big]_a^\infty$ 只是 $\lim_{b\to\infty}F(b)-F(a)$ 的簡寫，考試時請把極限寫出來。

第三種情形選哪個 $c$ 都一樣。換成另一個 $c'$，只是把有限的一塊 $\int_c^{c'}f(x)\,dx$ 從右邊搬到左邊，總和不變，收斂或發散也不變。

:::predict $\frac1x$ 和 $\frac1{x^2}$ 在 $x\to\infty$ 時都趨近 $0$。它們從 $1$ 往右的面積，是不是都有限？
不是。$\int_1^\infty\frac{dx}{x^2}=1$，$\int_1^\infty\frac{dx}x=\infty$。**函數趨近 $0$ 還不夠，要趨近得夠快。** 下面的元件可以看到每往外十倍，面積多出多少。
:::

:::widget techniques2_tail 端點走遠，面積有沒有上限
$p$ 是 $\frac1{x^p}$ 的次方。先放在 $p=1$，把端點拉遠，看表格最右欄：每往外十倍，多出來的面積一樣大。再把 $p$ 調成 $1.5$ 和 $0.8$。最後切到「靠近 0」，會發現收斂的條件剛好反過來。
:::

### 無窮上下限的例題

:::example ch8/8.8/1 發散的瑕積分
求 $\int_1^\infty\frac{dx}x$。

== 步驟
- $\int_1^\infty\frac{dx}x=\lim_{b\to\infty}\int_1^b\frac{dx}x$ :: 上限是 $\infty$，用定義 8.1 第 1 種。$\frac1x$ 在 $[1,\infty)$ 連續。
- $=\lim_{b\to\infty}\Big[\ln x\Big]_1^b$ :: $x\ge1$，不需要絕對值。
- $=\lim_{b\to\infty}(\ln b-\ln1)=\lim_{b\to\infty}\ln b$ :: $\ln1=0$。
- $=\infty$，**發散** :: $\ln b$ 沒有上限。極限不是有限的數，所以發散。

== 為什麼沒有上限
把 $[1,\infty)$ 切成 $[1,2],[2,4],[4,8],\dots$。每一段的面積都是

$$\int_{2^k}^{2^{k+1}}\frac{dx}x=\ln2^{k+1}-\ln2^k=\ln2\approx0.693$$

有無限多段，每一段都一樣大，總和當然是無限。寬度加倍，剛好抵消高度減半。

== 驗算與錯法
**數值。** $b=10$ 得 $2.303$，$b=10^3$ 得 $6.908$，$b=10^6$ 得 $13.816$。增加得慢，但從來沒有停下來。

**微分回去。** $\frac d{dx}\ln x=\frac1x$。

**常見錯法。** 「因為 $\frac1x\to0$，所以收斂。」趨近 $0$ 不能保證收斂，這一題就是反例。
:::

:::example ch8/8.8/2 收斂的瑕積分
求 **a.** $\int_0^\infty e^{-x}\,dx$　**b.** $\int_0^\infty\frac1{x^2+1}\,dx$

== 步驟

**a.**

- $\int_0^\infty e^{-x}\,dx=\lim_{b\to\infty}\int_0^be^{-x}\,dx$ :: 改寫成極限。
- $=\lim_{b\to\infty}\Big[-e^{-x}\Big]_0^b$ :: $-e^{-x}$ 的導數是 $e^{-x}$。
- $=\lim_{b\to\infty}(-e^{-b}+1)$ :: 減去下限 $-e^0=-1$，變成加 $1$。
- $=0+1=1$，**收斂** :: $e^{-b}=\frac1{e^b}\to0$。

**b.**

- $\int_0^\infty\frac{dx}{x^2+1}=\lim_{b\to\infty}\Big[\arctan x\Big]_0^b$ :: 改寫成極限，再用基本公式。
- $=\lim_{b\to\infty}\arctan b-\arctan0$ :: 代上下限。
- $=\frac\pi2-0=\frac\pi2$，**收斂** :: $\tan\theta\to\infty$ 時 $\theta\to\frac\pi2$，所以 $\arctan$ 有水平漸近線 $y=\frac\pi2$。

== 圖形
<figure data-fig="conv" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center"><div style="flex:1 1 260px;max-width:460px"><svg viewBox="0 0 460 270" role="img" aria-label="a：往右無限延伸，面積是 1" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M58.6 222.3L58.6 74.4L62.7 82.7L66.8 90.5L71.0 97.9L75.1 104.9L79.2 111.5L83.3 117.7L87.5 123.6L91.6 129.1L95.7 134.3L99.8 139.3L104.0 143.9L108.1 148.3L112.2 152.5L116.3 156.4L120.5 160.1L124.6 163.6L128.7 166.9L132.9 170.0L137.0 172.9L141.1 175.7L145.2 178.3L149.4 180.8L153.5 183.1L157.6 185.3L161.7 187.4L165.9 189.3L170.0 191.2L174.1 192.9L178.3 194.6L182.4 196.1L186.5 197.6L190.6 199.0L194.8 200.3L198.9 201.5L203.0 202.7L207.1 203.8L211.3 204.8L215.4 205.8L219.5 206.7L223.7 207.6L227.8 208.4L231.9 209.2L236.0 209.9L240.2 210.6L244.3 211.3L248.4 211.9L252.5 212.5L256.7 213.0L260.8 213.5L264.9 214.0L269.0 214.5L273.2 214.9L277.3 215.3L281.4 215.7L285.6 216.1L289.7 216.4L293.8 216.8L297.9 217.1L302.1 217.4L306.2 217.6L310.3 217.9L314.4 218.1L318.6 218.4L322.7 218.6L326.8 218.8L331.0 219.0L335.1 219.2L339.2 219.3L343.3 219.5L347.5 219.7L351.6 219.8L355.7 219.9L359.8 220.1L364.0 220.2L368.1 220.3L372.2 220.4L376.3 220.5L380.5 220.6L384.6 220.7L388.7 220.8L392.9 220.9L397.0 221.0L401.1 221.0L405.2 221.1L409.4 221.2L413.5 221.2L417.6 221.3L421.7 221.3L425.9 221.4L430.0 221.4L430.0 222.3Z" fill="#dfe7f5"/><path d="M30.0 222.3H430.0M58.6 240.0V30.0" stroke="#77716a" fill="none"/><path d="M47.9 50.4L52.1 60.3L56.3 69.7L60.6 78.5L64.8 86.8L69.1 94.6L73.3 102.0L77.6 108.9L81.8 115.5L86.1 121.6L90.3 127.4L94.6 132.9L98.8 138.1L103.1 142.9L107.3 147.5L111.5 151.8L115.8 155.9L120.0 159.7L124.3 163.3L128.5 166.7L132.8 169.9L137.0 172.9L141.3 175.8L145.5 178.5L149.8 181.0L154.0 183.4L158.3 185.6L162.5 187.7L166.7 189.7L171.0 191.6L175.2 193.4L179.5 195.0L183.7 196.6L188.0 198.1L192.2 199.5L196.5 200.8L200.7 202.0L205.0 203.2L209.2 204.3L213.5 205.3L217.7 206.3L221.9 207.2L226.2 208.1L230.4 208.9L234.7 209.7L238.9 210.4L243.2 211.1L247.4 211.7L251.7 212.3L255.9 212.9L260.2 213.5L264.4 214.0L268.7 214.4L272.9 214.9L277.1 215.3L281.4 215.7L285.6 216.1L289.9 216.5L294.1 216.8L298.4 217.1L302.6 217.4L306.9 217.7L311.1 217.9L315.4 218.2L319.6 218.4L323.8 218.6L328.1 218.9L332.3 219.1L336.6 219.2L340.8 219.4L345.1 219.6L349.3 219.7L353.6 219.9L357.8 220.0L362.1 220.1L366.3 220.3L370.6 220.4L374.8 220.5L379.0 220.6L383.3 220.7L387.5 220.8L391.8 220.9L396.0 220.9L400.3 221.0L404.5 221.1L408.8 221.2L413.0 221.2L417.3 221.3L421.5 221.3L425.8 221.4L430.0 221.4" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M130.0 222.3v5" stroke="#77716a"/><text x="130" y="241" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M272.9 222.3v5" stroke="#77716a"/><text x="273" y="241" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><path d="M415.7 222.3v5" stroke="#77716a"/><text x="416" y="241" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="52" y="79" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="122" y="131" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = e⁻ˣ</text><text x="109" y="193" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">面積 1</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">a：往右無限延伸，面積是 1</p></div><div style="flex:1 1 260px;max-width:460px"><svg viewBox="0 0 460 270" role="img" aria-label="b：往右無限延伸，面積是 π/2" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M58.6 222.3L58.6 74.4L62.7 74.9L66.8 76.3L71.0 78.7L75.1 81.9L79.2 85.8L83.3 90.2L87.5 95.2L91.6 100.4L95.7 105.8L99.8 111.4L104.0 116.9L108.1 122.4L112.2 127.7L116.3 132.9L120.5 137.8L124.6 142.5L128.7 147.0L132.9 151.2L137.0 155.2L141.1 158.9L145.2 162.4L149.4 165.7L153.5 168.8L157.6 171.7L161.7 174.3L165.9 176.8L170.0 179.2L174.1 181.4L178.3 183.4L182.4 185.3L186.5 187.1L190.6 188.8L194.8 190.3L198.9 191.8L203.0 193.2L207.1 194.5L211.3 195.7L215.4 196.8L219.5 197.9L223.7 198.9L227.8 199.9L231.9 200.8L236.0 201.6L240.2 202.4L244.3 203.2L248.4 203.9L252.5 204.6L256.7 205.2L260.8 205.8L264.9 206.4L269.0 207.0L273.2 207.5L277.3 208.0L281.4 208.5L285.6 208.9L289.7 209.4L293.8 209.8L297.9 210.2L302.1 210.5L306.2 210.9L310.3 211.2L314.4 211.6L318.6 211.9L322.7 212.2L326.8 212.5L331.0 212.7L335.1 213.0L339.2 213.3L343.3 213.5L347.5 213.7L351.6 214.0L355.7 214.2L359.8 214.4L364.0 214.6L368.1 214.8L372.2 215.0L376.3 215.1L380.5 215.3L384.6 215.5L388.7 215.6L392.9 215.8L397.0 215.9L401.1 216.1L405.2 216.2L409.4 216.4L413.5 216.5L417.6 216.6L421.7 216.7L425.9 216.9L430.0 217.0L430.0 222.3Z" fill="#dfe7f5"/><path d="M30.0 222.3H430.0M58.6 240.0V30.0" stroke="#77716a" fill="none"/><path d="M30.0 94.8L34.4 89.5L38.9 84.8L43.3 80.8L47.8 77.7L52.2 75.5L56.7 74.5L61.1 74.6L65.6 75.8L70.0 78.1L74.4 81.3L78.9 85.4L83.3 90.2L87.8 95.5L92.2 101.2L96.7 107.1L101.1 113.1L105.6 119.0L110.0 124.9L114.4 130.5L118.9 135.9L123.3 141.1L127.8 146.0L132.2 150.6L136.7 154.9L141.1 158.9L145.6 162.7L150.0 166.2L154.4 169.5L158.9 172.5L163.3 175.3L167.8 177.9L172.2 180.4L176.7 182.6L181.1 184.7L185.6 186.7L190.0 188.5L194.4 190.2L198.9 191.8L203.3 193.3L207.8 194.7L212.2 196.0L216.7 197.2L221.1 198.3L225.6 199.4L230.0 200.4L234.4 201.3L238.9 202.2L243.3 203.0L247.8 203.8L252.2 204.5L256.7 205.2L261.1 205.9L265.6 206.5L270.0 207.1L274.4 207.7L278.9 208.2L283.3 208.7L287.8 209.2L292.2 209.6L296.7 210.0L301.1 210.5L305.6 210.8L310.0 211.2L314.4 211.6L318.9 211.9L323.3 212.2L327.8 212.5L332.2 212.8L336.7 213.1L341.1 213.4L345.6 213.6L350.0 213.9L354.4 214.1L358.9 214.3L363.3 214.6L367.8 214.8L372.2 215.0L376.7 215.2L381.1 215.3L385.6 215.5L390.0 215.7L394.4 215.9L398.9 216.0L403.3 216.2L407.8 216.3L412.2 216.5L416.7 216.6L421.1 216.7L425.6 216.9L430.0 217.0" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M130.0 222.3v5" stroke="#77716a"/><text x="130" y="241" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M272.9 222.3v5" stroke="#77716a"/><text x="273" y="241" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><path d="M415.7 222.3v5" stroke="#77716a"/><text x="416" y="241" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="52" y="79" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="132" y="131" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = 1/(x² + 1)</text><text x="114" y="187" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">面積 π/2</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">b：往右無限延伸，面積是 π/2</p></div></div></figure>

兩個區域都往右延伸到無窮遠，面積卻是有限的 $1$ 和 $\frac\pi2\approx1.571$。

== 驗算與錯法
**數值。** a：$b=5$ 得 $1-e^{-5}\approx0.9933$，$b=10$ 得 $0.99995$。b：$b=10$ 得 $1.4711$，$b=1000$ 得 $1.5698$。都在靠近答案，a 快得多。

**微分回去。** $\frac d{dx}(-e^{-x})=e^{-x}$，$\frac d{dx}\arctan x=\frac1{1+x^2}$。

**常見錯法一。** a 的下限當成 $0$，得到 $0$。但 $-e^{-0}=-1$，而且正函數的面積不可能是 $0$。

**常見錯法二。** b 寫成 $\arctan\infty=90$。角度要用弧度。
:::

:::example ch8/8.8/3 極限要用羅必達法則
求 $\int_1^\infty(1-x)e^{-x}\,dx$。

== 步驟
- $u=1-x,\ dv=e^{-x}dx$ :: 多項式乘指數，分部積分。先把不定積分算好，再處理極限。
- $du=-dx,\quad v=-e^{-x}$ :: 各自處理。
- $\int(1-x)e^{-x}dx=-(1-x)e^{-x}-\int e^{-x}dx$ :: $-\int v\,du=-\int(-e^{-x})(-dx)$ $=-\int e^{-x}dx$。
- $=-e^{-x}+xe^{-x}+e^{-x}+C=xe^{-x}+C$ :: 展開後 $e^{-x}$ 抵消，結果很簡單。
- $\int_1^\infty(1-x)e^{-x}dx=\lim_{b\to\infty}\Big[xe^{-x}\Big]_1^b$ :: 改寫成極限。
- $=\lim_{b\to\infty}\frac b{e^b}-\frac1e$ :: 第一項是 $\frac\infty\infty$ 型，還不能下結論。
- $\lim_{b\to\infty}\frac b{e^b}=\lim_{b\to\infty}\frac1{e^b}=0$ :: 羅必達法則：分子分母各自微分。
- $\int_1^\infty(1-x)e^{-x}dx=-\frac1e\approx-0.368$，**收斂** :: 積分值是負的。

== 圖形
<figure data-fig="neg" style="margin:0"><svg viewBox="0 0 460 270" role="img" aria-label="區域在 x 軸下方：面積 1/e，積分值 −1/e" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M96.7 78.8L96.7 78.8L100.4 108.1L104.1 132.3L107.8 152.2L111.5 168.4L115.2 181.2L118.9 191.3L122.6 198.8L126.3 204.3L130.0 208.0L133.7 210.1L137.4 211.0L141.1 210.7L144.8 209.6L148.5 207.7L152.2 205.1L155.9 202.1L159.6 198.7L163.3 194.9L167.0 190.9L170.7 186.8L174.4 182.6L178.1 178.3L181.9 173.9L185.6 169.6L189.3 165.4L193.0 161.2L196.7 157.1L200.4 153.1L204.1 149.2L207.8 145.4L211.5 141.8L215.2 138.3L218.9 134.9L222.6 131.7L226.3 128.6L230.0 125.7L233.7 122.9L237.4 120.3L241.1 117.7L244.8 115.3L248.5 113.1L252.2 110.9L255.9 108.9L259.6 107.0L263.3 105.2L267.0 103.5L270.7 101.9L274.4 100.3L278.1 98.9L281.9 97.6L285.6 96.3L289.3 95.2L293.0 94.1L296.7 93.0L300.4 92.1L304.1 91.2L307.8 90.3L311.5 89.5L315.2 88.8L318.9 88.1L322.6 87.4L326.3 86.8L330.0 86.3L333.7 85.8L337.4 85.3L341.1 84.8L344.8 84.4L348.5 84.0L352.2 83.6L355.9 83.3L359.6 83.0L363.3 82.7L367.0 82.4L370.7 82.1L374.4 81.9L378.1 81.7L381.9 81.5L385.6 81.3L389.3 81.1L393.0 80.9L396.7 80.8L400.4 80.6L404.1 80.5L407.8 80.4L411.5 80.3L415.2 80.2L418.9 80.1L422.6 80.0L426.3 79.9L430.0 79.8L430.0 78.8Z" fill="#f7dcd8"/><path d="M30.0 78.8H430.0M55.0 240.0V30.0" stroke="#77716a" fill="none"/><path d="M85.0 -54.3L88.8 -2.7L92.7 40.9L96.5 77.4L100.3 107.8L104.2 132.9L108.0 153.3L111.8 169.7L115.7 182.7L119.5 192.7L123.3 200.1L127.2 205.3L131.0 208.7L134.8 210.5L138.7 211.0L142.5 210.4L146.3 208.9L150.2 206.6L154.0 203.7L157.8 200.4L161.7 196.6L165.5 192.6L169.3 188.4L173.2 184.0L177.0 179.6L180.8 175.1L184.7 170.7L188.5 166.2L192.3 161.9L196.2 157.6L200.0 153.5L203.8 149.4L207.7 145.5L211.5 141.8L215.3 138.2L219.2 134.7L223.0 131.4L226.8 128.2L230.7 125.2L234.5 122.3L238.3 119.6L242.2 117.0L246.0 114.6L249.8 112.3L253.7 110.1L257.5 108.1L261.3 106.1L265.2 104.3L269.0 102.6L272.8 101.0L276.7 99.5L280.5 98.1L284.3 96.7L288.2 95.5L292.0 94.3L295.8 93.3L299.7 92.2L303.5 91.3L307.3 90.4L311.2 89.6L315.0 88.8L318.8 88.1L322.7 87.4L326.5 86.8L330.3 86.2L334.2 85.7L338.0 85.2L341.8 84.7L345.7 84.3L349.5 83.9L353.3 83.5L357.2 83.2L361.0 82.8L364.8 82.5L368.7 82.3L372.5 82.0L376.3 81.8L380.2 81.5L384.0 81.3L387.8 81.2L391.7 81.0L395.5 80.8L399.3 80.7L403.2 80.5L407.0 80.4L410.8 80.3L414.7 80.2L418.5 80.1L422.3 80.0L426.2 79.9L430.0 79.8" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M96.7 78.8v5" stroke="#77716a"/><text x="97" y="98" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M221.7 78.8v5" stroke="#77716a"/><text x="222" y="98" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><path d="M388.3 78.8v5" stroke="#77716a"/><text x="388" y="98" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">8</text><text x="48" y="182" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">−0.1</text><text x="213" y="162" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = (1 − x)e⁻ˣ</text><text x="169" y="133" font-size="16" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">積分值 −1/e</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">區域在 x 軸下方：面積 1/e，積分值 −1/e</p></figure>

$x\gt1$ 時 $1-x\lt0$，曲線在 $x$ 軸下方，所以積分是負的。這塊區域的**面積**是 $\frac1e$，**積分值**是 $-\frac1e$。題目問積分就要保留負號。

== 驗算與錯法
**微分回去。** $\frac d{dx}(xe^{-x})=e^{-x}-xe^{-x}=(1-x)e^{-x}$。

**數值。** $b=5$：$5e^{-5}-e^{-1}\approx0.0337-0.3679=-0.3342$。$b=10$：$-0.3674$。靠近 $-0.3679$。

**常見錯法。** 寫 $\lim_{b\to\infty}be^{-b}=\infty\cdot0=0$。$\infty\cdot0$ 是不定型，不能直接說是 $0$。例如 $b\cdot\frac1b$ 也是 $\infty\cdot0$，極限卻是 $1$。
:::

:::example ch8/8.8/4 兩端都是無窮
求 $\int_{-\infty}^\infty\frac{e^x}{1+e^{2x}}\,dx$。

== 步驟
- $\int_{-\infty}^\infty=\int_{-\infty}^0+\int_0^\infty$ :: 函數在整個實數連續。選 $c=0$ 拆成兩個，各自取極限。
- 令 $u=e^x,\ du=e^x\,dx$，則 $\int\frac{e^x}{1+e^{2x}}dx=\int\frac{du}{1+u^2}$ :: $e^{2x}=(e^x)^2=u^2$，分子剛好是 $du$。
- $=\arctan(e^x)+C$ :: 換回 $x$。
- $\int_{-\infty}^0=\lim_{a\to-\infty}\Big[\arctan(e^x)\Big]_a^0=\frac\pi4-\lim_{a\to-\infty}\arctan(e^a)$ :: $\arctan1=\frac\pi4$。
- $=\frac\pi4-0=\frac\pi4$ :: $a\to-\infty$ 時 $e^a\to0$。這一段收斂。
- $\int_0^\infty=\lim_{b\to\infty}\Big[\arctan(e^x)\Big]_0^b=\frac\pi2-\frac\pi4=\frac\pi4$ :: $e^b\to\infty$，$\arctan\to\frac\pi2$。這一段也收斂。
- $\int_{-\infty}^\infty\frac{e^x}{1+e^{2x}}dx=\frac\pi4+\frac\pi4=\frac\pi2$ :: 兩段都收斂，才可以相加。

== 圖形
<figure data-fig="bell" style="margin:0"><svg viewBox="0 0 460 250" role="img" aria-label="在 x = 0 拆開，兩段各是 π/4" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M230.0 200.7L230.0 63.0L232.1 63.2L234.2 63.6L236.3 64.3L238.5 65.2L240.6 66.4L242.7 67.8L244.8 69.4L246.9 71.3L249.0 73.4L251.2 75.6L253.3 78.0L255.4 80.5L257.5 83.2L259.6 86.0L261.7 88.8L263.9 91.8L266.0 94.8L268.1 97.8L270.2 100.8L272.3 103.9L274.4 106.9L276.6 110.0L278.7 113.0L280.8 116.0L282.9 118.9L285.0 121.8L287.1 124.7L289.3 127.5L291.4 130.2L293.5 132.9L295.6 135.4L297.7 138.0L299.8 140.4L302.0 142.8L304.1 145.1L306.2 147.3L308.3 149.5L310.4 151.5L312.5 153.5L314.7 155.5L316.8 157.3L318.9 159.1L321.0 160.9L323.1 162.5L325.2 164.1L327.4 165.7L329.5 167.1L331.6 168.6L333.7 169.9L335.8 171.2L337.9 172.5L340.1 173.7L342.2 174.8L344.3 175.9L346.4 177.0L348.5 178.0L350.6 179.0L352.8 179.9L354.9 180.8L357.0 181.7L359.1 182.5L361.2 183.3L363.3 184.0L365.4 184.8L367.6 185.5L369.7 186.1L371.8 186.7L373.9 187.3L376.0 187.9L378.1 188.5L380.3 189.0L382.4 189.5L384.5 190.0L386.6 190.5L388.7 190.9L390.8 191.3L393.0 191.7L395.1 192.1L397.2 192.5L399.3 192.9L401.4 193.2L403.5 193.5L405.7 193.8L407.8 194.1L409.9 194.4L412.0 194.7L414.1 195.0L416.2 195.2L418.4 195.5L420.5 195.7L420.5 200.7Z" fill="#dfe7f5"/><path d="M39.5 200.7L39.5 195.7L41.6 195.5L43.8 195.2L45.9 195.0L48.0 194.7L50.1 194.4L52.2 194.1L54.3 193.8L56.5 193.5L58.6 193.2L60.7 192.9L62.8 192.5L64.9 192.1L67.0 191.7L69.2 191.3L71.3 190.9L73.4 190.5L75.5 190.0L77.6 189.5L79.7 189.0L81.9 188.5L84.0 187.9L86.1 187.3L88.2 186.7L90.3 186.1L92.4 185.5L94.6 184.8L96.7 184.0L98.8 183.3L100.9 182.5L103.0 181.7L105.1 180.8L107.2 179.9L109.4 179.0L111.5 178.0L113.6 177.0L115.7 175.9L117.8 174.8L119.9 173.7L122.1 172.5L124.2 171.2L126.3 169.9L128.4 168.6L130.5 167.1L132.6 165.7L134.8 164.1L136.9 162.5L139.0 160.9L141.1 159.1L143.2 157.3L145.3 155.5L147.5 153.5L149.6 151.5L151.7 149.5L153.8 147.3L155.9 145.1L158.0 142.8L160.2 140.4L162.3 138.0L164.4 135.4L166.5 132.9L168.6 130.2L170.7 127.5L172.9 124.7L175.0 121.8L177.1 118.9L179.2 116.0L181.3 113.0L183.4 110.0L185.6 106.9L187.7 103.9L189.8 100.8L191.9 97.8L194.0 94.8L196.1 91.8L198.3 88.8L200.4 86.0L202.5 83.2L204.6 80.5L206.7 78.0L208.8 75.6L211.0 73.4L213.1 71.3L215.2 69.4L217.3 67.8L219.4 66.4L221.5 65.2L223.7 64.3L225.8 63.6L227.9 63.2L230.0 63.0L230.0 200.7Z" fill="#fbeccb"/><path d="M30.0 200.7H430.0M230.0 220.0V30.0" stroke="#77716a" fill="none"/><path d="M39.5 195.7L43.8 195.2L48.0 194.7L52.2 194.1L56.5 193.5L60.7 192.9L64.9 192.1L69.2 191.3L73.4 190.5L77.6 189.5L81.9 188.5L86.1 187.3L90.3 186.1L94.6 184.8L98.8 183.3L103.0 181.7L107.2 179.9L111.5 178.0L115.7 175.9L119.9 173.7L124.2 171.2L128.4 168.6L132.6 165.7L136.9 162.5L141.1 159.1L145.3 155.5L149.6 151.5L153.8 147.3L158.0 142.8L162.3 138.0L166.5 132.9L170.7 127.5L175.0 121.8L179.2 116.0L183.4 110.0L187.7 103.9L191.9 97.8L196.1 91.8L200.4 86.0L204.6 80.5L208.8 75.6L213.1 71.3L217.3 67.8L221.5 65.2L225.8 63.6L230.0 63.0L234.2 63.6L238.5 65.2L242.7 67.8L246.9 71.3L251.2 75.6L255.4 80.5L259.6 86.0L263.9 91.8L268.1 97.8L272.3 103.9L276.6 110.0L280.8 116.0L285.0 121.8L289.3 127.5L293.5 132.9L297.7 138.0L302.0 142.8L306.2 147.3L310.4 151.5L314.7 155.5L318.9 159.1L323.1 162.5L327.4 165.7L331.6 168.6L335.8 171.2L340.1 173.7L344.3 175.9L348.5 178.0L352.8 179.9L357.0 181.7L361.2 183.3L365.4 184.8L369.7 186.1L373.9 187.3L378.1 188.5L382.4 189.5L386.6 190.5L390.8 191.3L395.1 192.1L399.3 192.9L403.5 193.5L407.8 194.1L412.0 194.7L416.2 195.2L420.5 195.7" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M87.1 200.7v5" stroke="#77716a"/><text x="87" y="220" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−3</text><path d="M182.4 200.7v5" stroke="#77716a"/><text x="182" y="220" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><path d="M277.6 200.7v5" stroke="#77716a"/><text x="278" y="220" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M372.9 200.7v5" stroke="#77716a"/><text x="373" y="220" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="223" y="68" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1/2</text><text x="271" y="85" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = eˣ/(1 + e²ˣ)</text><text x="262" y="157" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/4</text><text x="198" y="157" font-size="17" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/4</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">在 x = 0 拆開，兩段各是 π/4</p></figure>

分子分母同除以 $e^x$，得到 $\frac1{e^{-x}+e^x}$，$x$ 換成 $-x$ 不變，所以圖形左右對稱，兩段面積相等。最高點在 $x=0$，高度 $\frac12$。

== 驗算與錯法
**微分回去。** $\frac d{dx}\arctan(e^x)=\frac1{1+(e^x)^2}\cdot e^x=\frac{e^x}{1+e^{2x}}$。

**換一個 $c$。** 選 $c=1$：左段 $\arctan e$，右段 $\frac\pi2-\arctan e$，相加還是 $\frac\pi2$。

**常見錯法。** 寫成 $\frac12\ln(1+e^{2x})$。那需要分子是 $e^{2x}$。
:::

### $\infty-\infty$ 不能抵消

:::predict $f(x)=x$ 是奇函數，左右對稱。$\int_{-\infty}^\infty x\,dx$ 是不是 $0$？
不是，它**發散**。依定義要拆成 $\int_{-\infty}^0x\,dx$ 和 $\int_0^\infty x\,dx$，前者是 $-\infty$，後者是 $\infty$。只要一段發散，整個就發散，走不到「相加」那一步。
:::

為什麼不准抵消？因為左右兩端是各走各的，沒有理由走一樣遠。

$$\int_{-a}^bx\,dx=\frac{b^2-a^2}2$$

| 兩端的走法 | 積分值 | 結果 |
|---|---|---|
| $b=a$ | $0$ | $0$ |
| $b=2a$ | $\frac{3a^2}2$ | $\infty$ |
| $a=2b$ | $-\frac{3b^2}2$ | $-\infty$ |

走法不同，答案就不同，所以沒有一個值可以稱為「這個積分」。如果兩段各自收斂，例如 $\frac x{(1+x^2)^2}$，兩段分別是 $-\frac12$ 和 $\frac12$，怎麼走都會得到 $0$，這時才可以說奇函數的積分是 $0$。

:::note 柯西主值是另一個概念
強迫左右走一樣遠，$\lim_{R\to\infty}\int_{-R}^Rf(x)\,dx$，叫做柯西主值（Cauchy principal value）。$f(x)=x$ 的主值是 $0$。它在訊號處理會用到，但它不是這門課的瑕積分。考試問收斂或發散時，不能用主值回答。
:::

### 第二型：函數衝到無窮大

:::definition 8.2（有無窮不連續點的瑕積分 Improper Integrals with Infinite Discontinuities）
1. 若 $f$ 在 $[a,b)$ 連續，在 $b$ 有無窮不連續點，則
$$\int_a^bf(x)\,dx=\lim_{c\to b^-}\int_a^cf(x)\,dx$$
2. 若 $f$ 在 $(a,b]$ 連續，在 $a$ 有無窮不連續點，則
$$\int_a^bf(x)\,dx=\lim_{c\to a^+}\int_c^bf(x)\,dx$$
3. 若 $f$ 在 $[a,b]$ 上除了 $(a,b)$ 裡的一點 $c$ 以外都連續，在 $c$ 有無窮不連續點，則
$$\int_a^bf(x)\,dx=\int_a^cf(x)\,dx+\int_c^bf(x)\,dx$$

前兩種情形，極限存在就收斂，否則發散。第三種情形，右邊兩個只要有一個發散，左邊就發散。
:::

極限的方向永遠是從**積分區間裡面**走向瑕點。瑕點在上限，從左邊靠近。瑕點在下限，從右邊靠近。

:::example ch8/8.8/6 函數無界，積分卻收斂
求 $\int_0^1\frac{dx}{\sqrt[3]x}$。

== 步驟
- $\frac1{\sqrt[3]x}\to\infty$ 當 $x\to0^+$ :: 先檢查區間。下限 $0$ 是瑕點，屬於定義 8.2 第 2 種。
- $\int_0^1x^{-1/3}dx=\lim_{c\to0^+}\int_c^1x^{-1/3}dx$ :: 從右邊靠近 $0$，因為區間在 $0$ 的右邊。
- $=\lim_{c\to0^+}\Big[\frac{x^{2/3}}{2/3}\Big]_c^1$ :: 次方公式，$-\frac13+1=\frac23$。
- $=\lim_{c\to0^+}\frac32\big(1-c^{2/3}\big)$ :: 除以 $\frac23$ 等於乘 $\frac32$。
- $=\frac32$，**收斂** :: 次方 $\frac23$ 是正的，$c^{2/3}\to0$。

== 圖形
<figure data-fig="cube" style="margin:0"><svg viewBox="0 0 460 300" role="img" aria-label="左邊沿著 y 軸無限往上，面積仍然是 3/2" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M69.7 251.5L69.7 31.1L72.4 104.3L75.0 128.2L77.7 141.6L80.3 150.6L83.0 157.2L85.7 162.4L88.3 166.6L91.0 170.1L93.7 173.1L96.3 175.7L99.0 178.0L101.7 180.0L104.3 181.8L107.0 183.5L109.7 185.0L112.3 186.3L115.0 187.6L117.7 188.8L120.3 189.9L123.0 190.9L125.6 191.9L128.3 192.8L131.0 193.6L133.6 194.4L136.3 195.2L139.0 195.9L141.6 196.6L144.3 197.2L147.0 197.9L149.6 198.5L152.3 199.0L155.0 199.6L157.6 200.1L160.3 200.6L163.0 201.1L165.6 201.5L168.3 202.0L170.9 202.4L173.6 202.8L176.3 203.2L178.9 203.6L181.6 204.0L184.3 204.4L186.9 204.7L189.6 205.1L192.3 205.4L194.9 205.8L197.6 206.1L200.3 206.4L202.9 206.7L205.6 207.0L208.3 207.3L210.9 207.5L213.6 207.8L216.3 208.1L218.9 208.3L221.6 208.6L224.2 208.8L226.9 209.1L229.6 209.3L232.2 209.5L234.9 209.8L237.6 210.0L240.2 210.2L242.9 210.4L245.6 210.6L248.2 210.8L250.9 211.0L253.6 211.2L256.2 211.4L258.9 211.6L261.6 211.8L264.2 212.0L266.9 212.1L269.5 212.3L272.2 212.5L274.9 212.7L277.5 212.8L280.2 213.0L282.9 213.1L285.5 213.3L288.2 213.5L290.9 213.6L293.5 213.8L296.2 213.9L298.9 214.1L301.5 214.2L304.2 214.3L306.9 214.5L309.5 214.6L309.5 251.5Z" fill="#dfe7f5"/><path d="M30.0 251.5H430.0M68.6 270.0V30.0" stroke="#77716a" fill="none"/><path d="M69.7 31.1L73.6 117.2L77.4 140.5L81.3 153.2L85.2 161.5L89.0 167.6L92.9 172.3L96.8 176.1L100.6 179.2L104.5 181.9L108.4 184.3L112.3 186.3L116.1 188.1L120.0 189.8L123.9 191.2L127.7 192.6L131.6 193.8L135.5 194.9L139.3 196.0L143.2 197.0L147.1 197.9L150.9 198.7L154.8 199.5L158.7 200.3L162.6 201.0L166.4 201.7L170.3 202.3L174.2 202.9L178.0 203.5L181.9 204.1L185.8 204.6L189.6 205.1L193.5 205.6L197.4 206.0L201.3 206.5L205.1 206.9L209.0 207.3L212.9 207.7L216.7 208.1L220.6 208.5L224.5 208.8L228.3 209.2L232.2 209.5L236.1 209.9L239.9 210.2L243.8 210.5L247.7 210.8L251.6 211.1L255.4 211.4L259.3 211.6L263.2 211.9L267.0 212.1L270.9 212.4L274.8 212.6L278.6 212.9L282.5 213.1L286.4 213.4L290.3 213.6L294.1 213.8L298.0 214.0L301.9 214.2L305.7 214.4L309.6 214.6L313.5 214.8L317.3 215.0L321.2 215.2L325.1 215.4L329.0 215.6L332.8 215.7L336.7 215.9L340.6 216.1L344.4 216.2L348.3 216.4L352.2 216.6L356.0 216.7L359.9 216.9L363.8 217.0L367.6 217.2L371.5 217.3L375.4 217.5L379.3 217.6L383.1 217.8L387.0 217.9L390.9 218.0L394.7 218.2L398.6 218.3L402.5 218.4L406.3 218.5L410.2 218.7L414.1 218.8L418.0 218.9" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M189.0 251.5v5" stroke="#77716a"/><text x="189" y="271" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">0.5</text><path d="M309.5 251.5v5" stroke="#77716a"/><text x="310" y="271" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="62" y="183" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="62" y="109" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="97" y="133" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = 1/∛x</text><text x="177" y="231" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">面積 3/2</text><text x="316" y="207" font-size="14" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(1, 1)</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">左邊沿著 y 軸無限往上，面積仍然是 3/2</p></figure>

曲線在 $x=0$ 旁邊沒有上限，但那條尖峰窄得夠快，面積仍然有限。

== 驗算與錯法
**微分回去。** $\frac d{dx}\Big[\frac32x^{2/3}\Big]=\frac32\cdot\frac23x^{-1/3}=x^{-1/3}$。

**數值。** $c=0.001$ 得 $\frac32(1-0.01)=1.485$，$c=10^{-6}$ 得 $1.49985$。

**另一種算法。** 把圖形轉過來對 $y$ 積分。$0\le y\le1$ 是一個面積 $1$ 的正方形。$y\ge1$ 時寬度是 $x=y^{-3}$，面積 $\int_1^\infty y^{-3}dy=\frac12$。加起來是 $\frac32$。

**常見錯法。** 看到 $x=0$ 沒有定義就說發散。沒有定義只代表要用極限算，結果可能收斂。
:::

:::example ch8/8.8/7 函數無界，積分發散
求 $\int_0^2\frac{dx}{x^3}$。

== 步驟
- $x\to0^+$ 時 $\frac1{x^3}\to\infty$ :: 下限是瑕點。
- $\int_0^2\frac{dx}{x^3}=\lim_{c\to0^+}\int_c^2x^{-3}dx$ :: 從右邊靠近。
- $=\lim_{c\to0^+}\Big[-\frac1{2x^2}\Big]_c^2$ :: $\frac{x^{-2}}{-2}$。
- $=\lim_{c\to0^+}\Big(-\frac18+\frac1{2c^2}\Big)$ :: 減去下限的負值，變成加。
- $=\infty$，**發散** :: $c\to0^+$ 時 $\frac1{2c^2}\to\infty$。

== 和上一題比較
| | $\int_0^1x^{-1/3}dx$ | $\int_0^2x^{-3}dx$ |
|---|---|---|
| 反導函數的次方 | $\frac23$，正的 | $-2$，負的 |
| $c\to0^+$ 時 | $c^{2/3}\to0$ | $c^{-2}\to\infty$ |
| 結果 | 收斂 | 發散 |

關鍵是積分後的次方是正還是負。$\int_0^1\frac{dx}{x^p}$ 在 $p\lt1$ 收斂，在 $p\ge1$ 發散。

== 驗算與錯法
**微分回去。** $\frac d{dx}\Big[-\frac12x^{-2}\Big]=x^{-3}$。

**數值。** $c=0.1$ 得 $49.875$，$c=0.01$ 得 $4999.875$。$c$ 每縮小十倍，面積大約變一百倍。

**常見錯法。** 代下限時寫 $-\frac1{2\cdot0^2}=0$。$\frac10$ 沒有定義，一定要取極限。
:::

:::example ch8/8.8/8 瑕點在區間內部
求 $\int_{-1}^2\frac{dx}{x^3}$。

== 步驟
- $\frac1{x^3}$ 在 $x=0$ 有無窮不連續點，而 $-1\lt0\lt2$ :: 先看分母何時是 $0$，再看它在不在區間裡。這一步沒做，後面全錯。
- $\int_{-1}^2\frac{dx}{x^3}=\int_{-1}^0\frac{dx}{x^3}+\int_0^2\frac{dx}{x^3}$ :: 在瑕點拆開。依定義 8.2 第 3 種，兩個都要收斂才行。
- $\int_0^2\frac{dx}{x^3}=\infty$ :: 上一題算過，發散。
- $\int_{-1}^2\frac{dx}{x^3}$ **發散** :: 有一段發散，整個就發散。不必再算另一段。

== 直接代會怎樣
沒有注意到瑕點，直接用基本定理：

$$\Big[-\frac1{2x^2}\Big]_{-1}^2=-\frac18+\frac12=\frac38$$

得到一個看起來很正常的數字 $\frac38$，但它是**錯的**。微積分基本定理要求 $f$ 在整個 $[-1,2]$ 連續，這裡不符合。計算過程不會跳出任何警告，只能靠自己先檢查。

也不能說左右抵消。左段是 $\lim_{c\to0^-}\Big(-\frac1{2c^2}+\frac12\Big)=-\infty$，右段是 $\infty$，$\infty-\infty$ 沒有意義。

== 驗算與錯法
**數值。** 左邊切掉 $(-s,0)$，右邊切掉 $(0,t)$，剩下的和是 $\frac38-\frac1{2s^2}+\frac1{2t^2}$。

| $s$ | $t$ | 和 |
|---|---|---|
| $0.01$ | $0.01$ | $0.375$ |
| $0.01$ | $0.005$ | $15000.375$ |
| $0.005$ | $0.01$ | $-14999.625$ |

切法稍微不同，結果就從正一萬五變成負一萬五，所以沒有極限。

**常見錯法。** 寫出 $\frac38$。下面的元件可以看到同樣的錯誤用在 $\frac1{x^2}$ 時，正函數竟然積出負數。
:::

:::widget techniques2_mid 瑕點在中間：一定要拆開
兩個滑桿分別控制左右兩段離 $0$ 多近。先看 $\frac1{x^3}$：只動其中一個滑桿，「兩段相加」往哪裡跑？再換 $\frac1{x^2}$，看「直接代」得到的負數有多荒謬。最後選 $\frac1{x^{2/3}}$，這是兩段都收斂的情形。
:::

:::example ch8/8.8/9 兩種瑕同時出現
求 $\int_0^\infty\frac1{\sqrt x(x+1)}\,dx$。

== 步驟
- 下限 $0$：$\frac1{\sqrt x}\to\infty$。上限：$\infty$ :: 兩端都有問題，一個是第二型，一個是第一型。
- $\int_0^\infty=\int_0^1+\int_1^\infty$ :: 每個積分只能處理一個問題，所以在中間選一點拆開。選 $1$ 是因為 $\arctan1$ 好算。
- 令 $u=\sqrt x,\ x=u^2,\ dx=2u\,du$ :: 先求反導函數，消掉根號。
- $\int\frac{dx}{\sqrt x(x+1)}=\int\frac{2u\,du}{u(u^2+1)}=2\int\frac{du}{u^2+1}$ :: 約掉 $u$。
- $=2\arctan\sqrt x+C$ :: 換回 $x$。
- $\int_0^1=\lim_{c\to0^+}\Big[2\arctan\sqrt x\Big]_c^1=2\cdot\frac\pi4-0=\frac\pi2$ :: $\arctan\sqrt c\to0$，收斂。
- $\int_1^\infty=\lim_{b\to\infty}\Big[2\arctan\sqrt x\Big]_1^b=2\cdot\frac\pi2-\frac\pi2=\frac\pi2$ :: $\arctan\sqrt b\to\frac\pi2$，收斂。
- $\int_0^\infty\frac{dx}{\sqrt x(x+1)}=\frac\pi2+\frac\pi2=\pi$，**收斂** :: 兩段都收斂，相加。

== 兩端各像什麼
| 位置 | 函數像 | 判斷 |
|---|---|---|
| 靠近 $0$ | $\frac1{\sqrt x}$，因為 $x+1\approx1$ | $p=\frac12\lt1$，收斂 |
| 很遠 | $\frac1{x^{3/2}}$，因為 $x+1\approx x$ | $p=\frac32\gt1$，收斂 |

單獨的 $\frac1{\sqrt x}$ 在 $[1,\infty)$ 發散，單獨的 $\frac1{x^{3/2}}$ 在 $(0,1]$ 發散。這個函數剛好兩端都取到好的那一半。

== 驗算與錯法
**微分回去。** $\frac d{dx}\big[2\arctan\sqrt x\big]=\frac2{1+x}\cdot\frac1{2\sqrt x}=\frac1{\sqrt x(x+1)}$。

**數值。** 從 $0.0001$ 積到 $10000$：$2\arctan100-2\arctan0.01\approx3.1016$，靠近 $\pi\approx3.1416$。

**常見錯法。** 只注意到 $\infty$，忘了 $0$ 也是瑕點。這題兩段都收斂，答案碰巧不受影響。換成 $\int_0^\infty\frac{dx}{x^2}$ 就會出錯：遠端收斂，靠近 $0$ 卻發散。
:::

### p 積分：最重要的比較對象

:::theorem 8.7（特殊的瑕積分，p 積分）
$$\int_1^\infty\frac{dx}{x^p}=\begin{cases}\dfrac1{p-1},&p\gt1\\[2pt]\text{發散},&p\le1\end{cases}$$
:::

:::proof 分兩種情形
**$p=1$：** 例題 1 已經算過，是 $\lim_{b\to\infty}\ln b=\infty$。

**$p\ne1$：**
$$\int_1^\infty x^{-p}dx=\lim_{b\to\infty}\Big[\frac{x^{1-p}}{1-p}\Big]_1^b=\lim_{b\to\infty}\frac{b^{1-p}-1}{1-p}$$
若 $p\gt1$，次方 $1-p$ 是負的，$b^{1-p}\to0$，得到 $\frac{-1}{1-p}=\frac1{p-1}$。
若 $p\lt1$，次方是正的，$b^{1-p}\to\infty$，發散。
:::

下限改成別的正數，收斂或發散不變，因為只差一塊有限的面積。但**值**會變，$\frac1{p-1}$ 只適用於下限是 $1$。

:::supp 靠近 0 的版本剛好相反
$$\int_0^1\frac{dx}{x^p}=\begin{cases}\dfrac1{1-p},&p\lt1\\[2pt]\text{發散},&p\ge1\end{cases}$$
因為 $p\ne1$ 時 $\int_c^1x^{-p}dx=\frac{1-c^{1-p}}{1-p}$，$c\to0^+$ 時要 $1-p\gt0$ 才會趨近有限的數。$p=1$ 時積分是 $-\ln c$，趨近無窮，發散。

記法：$p$ 大的函數，在遠處降得快，在 $0$ 附近升得兇。所以遠處喜歡 $p$ 大，靠近 $0$ 喜歡 $p$ 小。$p=1$ 兩邊都發散。
:::

:::example ch8/8.8/10 加百列號角
把 $f(x)=\frac1x$（$x\ge1$）和 $x$ 軸之間的無界區域繞 $x$ 軸旋轉，得到的立體叫加百列號角（Gabriel's Horn）。證明它的體積有限，表面積卻是無限。

== 步驟

**體積**

- $V=\pi\int_1^\infty\Big(\frac1x\Big)^2dx$ :: 圓盤法，截面是半徑 $\frac1x$ 的圓。
- $=\pi\int_1^\infty\frac{dx}{x^2}=\pi\cdot\frac1{2-1}$ :: p 積分，$p=2\gt1$，收斂。
- $V=\pi$ :: 體積有限。

**表面積**

- $S=2\pi\int_1^\infty f(x)\sqrt{1+[f'(x)]^2}\,dx$ :: 7.4 節的旋轉面表面積公式。
- $f'(x)=-\frac1{x^2},\quad S=2\pi\int_1^\infty\frac1x\sqrt{1+\frac1{x^4}}\,dx$ :: 平方後負號消失。
- $\sqrt{1+\frac1{x^4}}\gt1\Rightarrow\frac1x\sqrt{1+\frac1{x^4}}\gt\frac1x$ :: 這個積分不必真的算，和簡單的函數比大小就好。
- $\int_1^\infty\frac{dx}x=\infty$ :: 例題 1。
- $S=\infty$ :: 比發散的還大，一定發散。這就是下面定理 8.8 的用法。

== 圖形
<figure data-fig="horn" style="margin:0"><svg viewBox="0 0 560 270" role="img" aria-label="體積是 π，表面積是無限" style="display:block;margin:.4rem auto;width:100%;max-width:600px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M94.8 137.1L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 54.7L94.8 137.1Z" fill="#dfe7f5"/><path d="M94.8 54.7L99.4 62.2L104.1 68.4L108.7 73.7L113.3 78.2L118.0 82.2L122.6 85.6L127.2 88.6L131.9 91.3L136.5 93.7L141.1 95.9L145.7 97.8L150.4 99.6L155.0 101.3L159.6 102.7L164.3 104.1L168.9 105.4L173.5 106.6L178.1 107.6L182.8 108.7L187.4 109.6L192.0 110.5L196.7 111.3L201.3 112.1L205.9 112.8L210.6 113.5L215.2 114.2L219.8 114.8L224.4 115.4L229.1 115.9L233.7 116.5L238.3 117.0L243.0 117.5L247.6 117.9L252.2 118.3L256.9 118.8L261.5 119.2L266.1 119.5L270.7 119.9L275.4 120.3L280.0 120.6L284.6 120.9L289.3 121.2L293.9 121.5L298.5 121.8L303.1 122.1L307.8 122.4L312.4 122.6L317.0 122.9L321.7 123.1L326.3 123.3L330.9 123.6L335.6 123.8L340.2 124.0L344.8 124.2L349.4 124.4L354.1 124.6L358.7 124.8L363.3 124.9L368.0 125.1L372.6 125.3L377.2 125.5L381.9 125.6L386.5 125.8L391.1 125.9L395.7 126.1L400.4 126.2L405.0 126.4L409.6 126.5L414.3 126.6L418.9 126.8L423.5 126.9L428.1 127.0L432.8 127.1L437.4 127.3L442.0 127.4L446.7 127.5L451.3 127.6L455.9 127.7L460.6 127.8L465.2 127.9L469.8 128.0L474.4 128.1L479.1 128.2L483.7 128.3L488.3 128.4L493.0 128.5L497.6 128.6L502.2 128.7L506.9 128.7L511.5 128.8L511.5 145.3L506.9 145.4L502.2 145.5L497.6 145.5L493.0 145.6L488.3 145.7L483.7 145.8L479.1 145.9L474.4 146.0L469.8 146.1L465.2 146.2L460.6 146.3L455.9 146.4L451.3 146.5L446.7 146.6L442.0 146.7L437.4 146.9L432.8 147.0L428.1 147.1L423.5 147.2L418.9 147.4L414.3 147.5L409.6 147.6L405.0 147.8L400.4 147.9L395.7 148.0L391.1 148.2L386.5 148.3L381.9 148.5L377.2 148.7L372.6 148.8L368.0 149.0L363.3 149.2L358.7 149.4L354.1 149.5L349.4 149.7L344.8 149.9L340.2 150.1L335.6 150.3L330.9 150.6L326.3 150.8L321.7 151.0L317.0 151.3L312.4 151.5L307.8 151.8L303.1 152.0L298.5 152.3L293.9 152.6L289.3 152.9L284.6 153.2L280.0 153.5L275.4 153.9L270.7 154.2L266.1 154.6L261.5 155.0L256.9 155.4L252.2 155.8L247.6 156.2L243.0 156.7L238.3 157.1L233.7 157.6L229.1 158.2L224.4 158.7L219.8 159.3L215.2 159.9L210.6 160.6L205.9 161.3L201.3 162.0L196.7 162.8L192.0 163.6L187.4 164.5L182.8 165.5L178.1 166.5L173.5 167.6L168.9 168.7L164.3 170.0L159.6 171.4L155.0 172.9L150.4 174.5L145.7 176.3L141.1 178.2L136.5 180.4L131.9 182.8L127.2 185.5L122.6 188.5L118.0 192.0L113.3 195.9L108.7 200.4L104.1 205.7L99.4 211.9L94.8 219.4Z" fill="#dfe7f5"/><path d="M94.8 219.4L99.4 211.9L104.1 205.7L108.7 200.4L113.3 195.9L118.0 192.0L122.6 188.5L127.2 185.5L131.9 182.8L136.5 180.4L141.1 178.2L145.7 176.3L150.4 174.5L155.0 172.9L159.6 171.4L164.3 170.0L168.9 168.7L173.5 167.6L178.1 166.5L182.8 165.5L187.4 164.5L192.0 163.6L196.7 162.8L201.3 162.0L205.9 161.3L210.6 160.6L215.2 159.9L219.8 159.3L224.4 158.7L229.1 158.2L233.7 157.6L238.3 157.1L243.0 156.7L247.6 156.2L252.2 155.8L256.9 155.4L261.5 155.0L266.1 154.6L270.7 154.2L275.4 153.9L280.0 153.5L284.6 153.2L289.3 152.9L293.9 152.6L298.5 152.3L303.1 152.0L307.8 151.8L312.4 151.5L317.0 151.3L321.7 151.0L326.3 150.8L330.9 150.6L335.6 150.3L340.2 150.1L344.8 149.9L349.4 149.7L354.1 149.5L358.7 149.4L363.3 149.2L368.0 149.0L372.6 148.8L377.2 148.7L381.9 148.5L386.5 148.3L391.1 148.2L395.7 148.0L400.4 147.9L405.0 147.8L409.6 147.6L414.3 147.5L418.9 147.4L423.5 147.2L428.1 147.1L432.8 147.0L437.4 146.9L442.0 146.7L446.7 146.6L451.3 146.5L455.9 146.4L460.6 146.3L465.2 146.2L469.8 146.1L474.4 146.0L479.1 145.9L483.7 145.8L488.3 145.7L493.0 145.6L497.6 145.5L502.2 145.5L506.9 145.4L511.5 145.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><ellipse cx="326.3" cy="137.1" rx="2.0" ry="13.7" fill="none" stroke="#2c3e7a" stroke-width="1"/><ellipse cx="233.7" cy="137.1" rx="2.8" ry="20.6" fill="none" stroke="#2c3e7a" stroke-width="1"/><ellipse cx="173.5" cy="137.1" rx="4.1" ry="30.5" fill="none" stroke="#2c3e7a" stroke-width="1"/><ellipse cx="131.9" cy="137.1" rx="6.1" ry="45.8" fill="none" stroke="#2c3e7a" stroke-width="1"/><ellipse cx="94.8" cy="137.1" rx="11.0" ry="82.4" fill="#b9c8e6" stroke="#2c3e7a" stroke-width="1.4"/><path d="M201.3 137.1V112.1" stroke="#c0392b" stroke-width="2.6"/><text x="207" y="102" font-size="14" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">半徑 1/x</text><path d="M30.0 137.1H530.0M48.5 240.0V30.0" stroke="#77716a" fill="none"/><path d="M94.8 54.7L99.4 62.2L104.1 68.4L108.7 73.7L113.3 78.2L118.0 82.2L122.6 85.6L127.2 88.6L131.9 91.3L136.5 93.7L141.1 95.9L145.7 97.8L150.4 99.6L155.0 101.3L159.6 102.7L164.3 104.1L168.9 105.4L173.5 106.6L178.1 107.6L182.8 108.7L187.4 109.6L192.0 110.5L196.7 111.3L201.3 112.1L205.9 112.8L210.6 113.5L215.2 114.2L219.8 114.8L224.4 115.4L229.1 115.9L233.7 116.5L238.3 117.0L243.0 117.5L247.6 117.9L252.2 118.3L256.9 118.8L261.5 119.2L266.1 119.5L270.7 119.9L275.4 120.3L280.0 120.6L284.6 120.9L289.3 121.2L293.9 121.5L298.5 121.8L303.1 122.1L307.8 122.4L312.4 122.6L317.0 122.9L321.7 123.1L326.3 123.3L330.9 123.6L335.6 123.8L340.2 124.0L344.8 124.2L349.4 124.4L354.1 124.6L358.7 124.8L363.3 124.9L368.0 125.1L372.6 125.3L377.2 125.5L381.9 125.6L386.5 125.8L391.1 125.9L395.7 126.1L400.4 126.2L405.0 126.4L409.6 126.5L414.3 126.6L418.9 126.8L423.5 126.9L428.1 127.0L432.8 127.1L437.4 127.3L442.0 127.4L446.7 127.5L451.3 127.6L455.9 127.7L460.6 127.8L465.2 127.9L469.8 128.0L474.4 128.1L479.1 128.2L483.7 128.3L488.3 128.4L493.0 128.5L497.6 128.6L502.2 128.7L506.9 128.7L511.5 128.8" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M94.8 137.1v5" stroke="#77716a"/><text x="95" y="156" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M280.0 137.1v5" stroke="#77716a"/><text x="280" y="156" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><path d="M511.5 137.1v5" stroke="#77716a"/><text x="511" y="156" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">10</text><text x="42" y="60" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="42" y="224" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><text x="121" y="71" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = 1/x</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">體積是 π，表面積是無限</p></figure>

裝得滿，卻漆不完？矛盾來自「漆有固定厚度」的想像。號角的半徑越來越小，到後面比任何固定的漆膜還窄，所以真正的漆塗不進去。數學上體積和表面積是兩個不同的積分，一個看 $\frac1{x^2}$，一個看 $\frac1x$，斂散性可以不同。

== 驗算與錯法
**數值。** 只算到 $x=b$：

| $b$ | 體積 $\pi(1-\frac1b)$ | 表面積至少 $2\pi\ln b$ |
|---|---|---|
| $10$ | $2.827$ | $14.47$ |
| $1000$ | $3.138$ | $43.40$ |
| $10^6$ | $3.14159$ | $86.81$ |

體積停在 $\pi$，表面積一直增加。

**常見錯法。** 表面積漏掉 $\sqrt{1+[f'(x)]^2}$，寫成 $2\pi\int\frac1xdx$。這題結論碰巧相同，但公式是錯的。
:::

### 算不出來時，用比較的

有些積分沒有初等反導函數，但仍然可以判斷收斂或發散。作法是找一個已知的函數來比。

:::theorem 8.8（瑕積分的比較判斷法 Comparison Test）
設 $f$、$g$ 在 $[a,\infty)$ 連續，而且 $0\le g(x)\le f(x)$。
1. 若 $\int_a^\infty f(x)\,dx$ 收斂，則 $\int_a^\infty g(x)\,dx$ 也收斂。
2. 若 $\int_a^\infty g(x)\,dx$ 發散，則 $\int_a^\infty f(x)\,dx$ 也發散。
:::

換成面積說：大的有限，小的就有限。小的無限，大的就無限。

**反方向什麼都說不了。** 比收斂的大，可能收斂也可能發散。比發散的小，也一樣。

**少了 $g\ge0$ 會怎樣。** 取 $g(x)=-\frac1x$、$f(x)=\frac1{x^2}$。$g\le f$ 而且 $\int_1^\infty f$ 收斂，但 $\int_1^\infty g$ 是 $-\infty$。

:::theorem 8.9（瑕積分的極限比較判斷法 Limit Comparison Test）
設 $f$、$g$ 在 $[a,\infty)$ 連續，而且 $f(x)\gt0$、$g(x)\gt0$。若
$$\lim_{x\to\infty}\frac{f(x)}{g(x)}=L,\quad0\lt L\lt\infty$$
則 $\int_a^\infty f(x)\,dx$ 和 $\int_a^\infty g(x)\,dx$ 同時收斂或同時發散。
:::

比值趨近正的有限數，表示很遠的地方 $f$ 大約是 $g$ 的 $L$ 倍，倍數不影響有限或無限。$L=0$ 或 $\infty$ 時，這個定理不適用，要換一個比較對象。

:::strategy 怎麼選比較對象
1. 只看**很遠的地方**哪一項最大。分子分母各留最大的一項，得到一個簡單的函數。
2. 這個簡單的函數通常是 $\frac1{x^p}$ 或 $e^{-x}$，斂散性已知。
3. 大小關係清楚，用比較判斷法。大小關係不順，例如 $\frac1{x+1}$ 比 $\frac1x$ 小卻想證明發散，改用極限比較。
:::

:::widget techniques2_cmp 選誰來比，得到什麼結論
第一列選題目，第二列選比較對象。下方分別說明兩種判斷法能不能用。每一題至少找到一個有用的對象，也看一次「大小關係對了，卻什麼都不能說」的情形。
:::

:::example ch8/8.8/11 沒有初等反導函數
判斷 $\int_1^\infty e^{-x^2}\,dx$ 收斂還是發散。

== 步驟
- $e^{-x^2}$ 沒有初等反導函數 :: 代換、分部都做不到，只能比較。
- $x\ge1\Rightarrow x^2\ge x$ :: 兩邊同乘正數 $x$。這一步用到區間從 $1$ 開始。
- $-x^2\le-x\Rightarrow0\lt e^{-x^2}\le e^{-x}$ :: 乘 $-1$ 不等號反向。指數函數遞增，保持方向。
- $\int_1^\infty e^{-x}dx=\lim_{b\to\infty}\Big[-e^{-x}\Big]_1^b=\frac1e$ :: 比較對象收斂。
- $\int_1^\infty e^{-x^2}dx$ **收斂** :: 比較判斷法：大的收斂，小的也收斂。

== 圖形
<figure data-fig="gauss" style="margin:0"><svg viewBox="0 0 460 270" role="img" aria-label="x ≥ 1 時藍線永遠在黃線下方，兩線在 x = 1 相遇" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M92.5 224.3L92.5 109.0L96.1 115.6L99.7 121.9L103.3 128.1L106.9 134.0L110.6 139.7L114.2 145.2L117.8 150.5L121.4 155.5L125.0 160.3L128.6 164.8L132.2 169.1L135.8 173.2L139.4 177.1L143.1 180.7L146.7 184.2L150.3 187.4L153.9 190.4L157.5 193.2L161.1 195.9L164.7 198.3L168.3 200.6L171.9 202.7L175.6 204.7L179.2 206.5L182.8 208.2L186.4 209.7L190.0 211.1L193.6 212.4L197.2 213.6L200.8 214.7L204.4 215.7L208.1 216.6L211.7 217.4L215.3 218.2L218.9 218.8L222.5 219.4L226.1 220.0L229.7 220.5L233.3 220.9L236.9 221.3L240.6 221.7L244.2 222.0L247.8 222.3L251.4 222.5L255.0 222.7L258.6 222.9L262.2 223.1L265.8 223.3L269.4 223.4L273.1 223.5L276.7 223.6L280.3 223.7L283.9 223.8L287.5 223.9L291.1 223.9L294.7 224.0L298.3 224.0L301.9 224.1L305.6 224.1L309.2 224.1L312.8 224.2L316.4 224.2L320.0 224.2L323.6 224.2L327.2 224.2L330.8 224.3L334.4 224.3L338.1 224.3L341.7 224.3L345.3 224.3L348.9 224.3L352.5 224.3L356.1 224.3L359.7 224.3L363.3 224.3L366.9 224.3L370.6 224.3L374.2 224.3L377.8 224.3L381.4 224.3L385.0 224.3L388.6 224.3L392.2 224.3L395.8 224.3L399.4 224.3L403.1 224.3L406.7 224.3L410.3 224.3L413.9 224.3L417.5 224.3L417.5 224.3Z" fill="#dfe7f5"/><path d="M92.5 224.3L92.5 109.0L96.1 112.3L99.7 115.5L103.3 118.6L106.9 121.6L110.6 124.5L114.2 127.4L117.8 130.1L121.4 132.8L125.0 135.4L128.6 138.0L132.2 140.4L135.8 142.8L139.4 145.1L143.1 147.4L146.7 149.6L150.3 151.7L153.9 153.8L157.5 155.8L161.1 157.7L164.7 159.6L168.3 161.5L171.9 163.3L175.6 165.0L179.2 166.7L182.8 168.3L186.4 169.9L190.0 171.5L193.6 173.0L197.2 174.4L200.8 175.9L204.4 177.2L208.1 178.6L211.7 179.9L215.3 181.1L218.9 182.4L222.5 183.6L226.1 184.7L229.7 185.9L233.3 187.0L236.9 188.0L240.6 189.1L244.2 190.1L247.8 191.0L251.4 192.0L255.0 192.9L258.6 193.8L262.2 194.7L265.8 195.5L269.4 196.3L273.1 197.1L276.7 197.9L280.3 198.7L283.9 199.4L287.5 200.1L291.1 200.8L294.7 201.5L298.3 202.1L301.9 202.7L305.6 203.4L309.2 204.0L312.8 204.5L316.4 205.1L320.0 205.6L323.6 206.2L327.2 206.7L330.8 207.2L334.4 207.7L338.1 208.2L341.7 208.6L345.3 209.1L348.9 209.5L352.5 209.9L356.1 210.3L359.7 210.7L363.3 211.1L366.9 211.5L370.6 211.9L374.2 212.2L377.8 212.6L381.4 212.9L385.0 213.2L388.6 213.5L392.2 213.8L395.8 214.1L399.4 214.4L403.1 214.7L406.7 215.0L410.3 215.3L413.9 215.5L417.5 215.8L417.5 224.3Z" fill="#fbeccb"/><path d="M92.5 224.3L92.5 109.0L96.1 115.6L99.7 121.9L103.3 128.1L106.9 134.0L110.6 139.7L114.2 145.2L117.8 150.5L121.4 155.5L125.0 160.3L128.6 164.8L132.2 169.1L135.8 173.2L139.4 177.1L143.1 180.7L146.7 184.2L150.3 187.4L153.9 190.4L157.5 193.2L161.1 195.9L164.7 198.3L168.3 200.6L171.9 202.7L175.6 204.7L179.2 206.5L182.8 208.2L186.4 209.7L190.0 211.1L193.6 212.4L197.2 213.6L200.8 214.7L204.4 215.7L208.1 216.6L211.7 217.4L215.3 218.2L218.9 218.8L222.5 219.4L226.1 220.0L229.7 220.5L233.3 220.9L236.9 221.3L240.6 221.7L244.2 222.0L247.8 222.3L251.4 222.5L255.0 222.7L258.6 222.9L262.2 223.1L265.8 223.3L269.4 223.4L273.1 223.5L276.7 223.6L280.3 223.7L283.9 223.8L287.5 223.9L291.1 223.9L294.7 224.0L298.3 224.0L301.9 224.1L305.6 224.1L309.2 224.1L312.8 224.2L316.4 224.2L320.0 224.2L323.6 224.2L327.2 224.2L330.8 224.3L334.4 224.3L338.1 224.3L341.7 224.3L345.3 224.3L348.9 224.3L352.5 224.3L356.1 224.3L359.7 224.3L363.3 224.3L366.9 224.3L370.6 224.3L374.2 224.3L377.8 224.3L381.4 224.3L385.0 224.3L388.6 224.3L392.2 224.3L395.8 224.3L399.4 224.3L403.1 224.3L406.7 224.3L410.3 224.3L413.9 224.3L417.5 224.3L417.5 224.3Z" fill="#dfe7f5"/><path d="M61.2 76.3L65.2 80.9L69.2 85.4L73.1 89.7L77.1 93.9L81.0 98.0L85.0 101.9L89.0 105.7L92.9 109.4L96.9 113.0L100.8 116.5L104.8 119.8L108.7 123.1L112.7 126.2L116.7 129.3L120.6 132.3L124.6 135.1L128.5 137.9L132.5 140.6L136.5 143.2L140.4 145.7L144.4 148.2L148.3 150.6L152.3 152.9L156.2 155.1L160.2 157.2L164.2 159.3L168.1 161.4L172.1 163.3L176.0 165.2L180.0 167.1L184.0 168.9L187.9 170.6L191.9 172.3L195.8 173.9L199.8 175.5L203.8 177.0L207.7 178.5L211.7 179.9L215.6 181.3L219.6 182.6L223.5 183.9L227.5 185.2L231.5 186.4L235.4 187.6L239.4 188.7L243.3 189.8L247.3 190.9L251.2 191.9L255.2 193.0L259.2 193.9L263.1 194.9L267.1 195.8L271.0 196.7L275.0 197.6L279.0 198.4L282.9 199.2L286.9 200.0L290.8 200.7L294.8 201.5L298.7 202.2L302.7 202.9L306.7 203.5L310.6 204.2L314.6 204.8L318.5 205.4L322.5 206.0L326.5 206.6L330.4 207.1L334.4 207.7L338.3 208.2L342.3 208.7L346.2 209.2L350.2 209.7L354.2 210.1L358.1 210.6L362.1 211.0L366.0 211.4L370.0 211.8L374.0 212.2L377.9 212.6L381.9 212.9L385.8 213.3L389.8 213.6L393.8 214.0L397.7 214.3L401.7 214.6L405.6 214.9L409.6 215.2L413.5 215.5L417.5 215.8" stroke="#a86b07" stroke-width="2.6" fill="none"/><path d="M92.5 224.3V109.0" stroke="#c0392b" stroke-width="2"/><path d="M30.0 224.3H430.0M-32.5 240.0V30.0" stroke="#77716a" fill="none"/><path d="M65.0 53.8L68.9 62.0L72.8 70.2L76.8 78.3L80.7 86.2L84.6 94.0L88.5 101.5L92.4 108.9L96.3 116.0L100.2 122.9L104.2 129.5L108.1 135.9L112.0 142.0L115.9 147.8L119.8 153.3L123.8 158.6L127.7 163.6L131.6 168.4L135.5 172.8L139.4 177.1L143.3 181.0L147.2 184.7L151.2 188.1L155.1 191.4L159.0 194.3L162.9 197.1L166.8 199.7L170.8 202.0L174.7 204.2L178.6 206.2L182.5 208.1L186.4 209.7L190.3 211.3L194.2 212.7L198.2 213.9L202.1 215.1L206.0 216.1L209.9 217.0L213.8 217.9L217.8 218.6L221.7 219.3L225.6 219.9L229.5 220.5L233.4 220.9L237.3 221.4L241.3 221.7L245.2 222.1L249.1 222.4L253.0 222.6L256.9 222.9L260.8 223.1L264.8 223.2L268.7 223.4L272.6 223.5L276.5 223.6L280.4 223.7L284.3 223.8L288.2 223.9L292.2 224.0L296.1 224.0L300.0 224.1L303.9 224.1L307.8 224.1L311.8 224.2L315.7 224.2L319.6 224.2L323.5 224.2L327.4 224.2L331.3 224.3L335.2 224.3L339.2 224.3L343.1 224.3L347.0 224.3L350.9 224.3L354.8 224.3L358.8 224.3L362.7 224.3L366.6 224.3L370.5 224.3L374.4 224.3L378.3 224.3L382.3 224.3L386.2 224.3L390.1 224.3L394.0 224.3L397.9 224.3L401.8 224.3L405.8 224.3L409.7 224.3L413.6 224.3L417.5 224.3" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M92.5 224.3v5" stroke="#77716a"/><text x="92" y="243" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M217.5 224.3v5" stroke="#77716a"/><text x="218" y="243" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><path d="M342.5 224.3v5" stroke="#77716a"/><text x="342" y="243" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="171" y="151" font-size="14" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = e⁻ˣ（比較大，收斂）</text><text x="175" y="198" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = e^(−x²)</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">x ≥ 1 時藍線永遠在黃線下方，兩線在 x = 1 相遇</p></figure>

比較判斷法只告訴我們收斂，而且值不超過 $\frac1e\approx0.368$。實際的值約為 $0.139$，要用數值方法求。

== 驗算與錯法
**數值。** 用辛普森法算 $\int_1^4e^{-x^2}dx\approx0.1394$，而 $x\ge4$ 的部分不超過 $\int_4^\infty e^{-4x}dx=\frac{e^{-16}}4\approx3\times10^{-8}$。所以值約 $0.1394$，確實小於 $0.368$。

**換成極限比較。** $\frac{e^{-x^2}}{e^{-x}}=e^{x-x^2}\to0$，$L=0$，定理 8.9 不適用。這題要用直接比較。

**常見錯法一。** 在 $[0,1]$ 也寫 $e^{-x^2}\le e^{-x}$。$x=0.5$ 時 $e^{-0.25}\approx0.779$，$e^{-0.5}\approx0.607$，方向相反。若題目從 $0$ 開始，先拆成 $\int_0^1+\int_1^\infty$，前一段是普通定積分，一定有限。

**常見錯法二。** 說「$e^{-x^2}\to0$，所以收斂」。理由不成立，$\frac1x$ 也趨近 $0$。
:::

:::example ee8/8.8/10 用弧長算圓周 [fold]
用弧長公式證明圓 $x^2+y^2=1$ 的圓周長是 $2\pi$。

== 步驟
- $y=\sqrt{1-x^2},\ 0\le x\le1$ :: 取第一象限的四分之一圓，再乘 $4$。
- $y'=\frac{-x}{\sqrt{1-x^2}}$ :: 連鎖律。$x=1$ 時分母是 $0$，切線垂直。
- $1+(y')^2=1+\frac{x^2}{1-x^2}=\frac1{1-x^2}$ :: 通分。
- $s=\int_0^1\frac{dx}{\sqrt{1-x^2}}$ :: 弧長公式。被積函數在 $x\to1^-$ 時趨近 $\infty$，所以是瑕積分。
- $=\lim_{b\to1^-}\Big[\arcsin x\Big]_0^b$ :: 瑕點在上限，從左邊靠近。
- $=\lim_{b\to1^-}\arcsin b-0=\frac\pi2$ :: 收斂。
- 圓周長 $=4s=2\pi$ :: 四段等長。

== 圖形
<figure data-fig="circ" style="margin:0"><svg viewBox="0 0 400 265" role="img" aria-label="四分之一圓的弧長是 π/2" style="display:block;margin:.4rem auto;width:100%;max-width:420px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M30 225H300M60 250V14" stroke="#77716a"/><path d="M250 225V80" stroke="#a86b07" stroke-width="2" stroke-dasharray="6 5"/><path d="M250.0 225.0L250.0 221.7L249.9 218.4L249.7 215.1L249.5 211.7L249.3 208.4L249.0 205.1L248.6 201.8L248.2 198.6L247.7 195.3L247.1 192.0L246.5 188.7L245.8 185.5L245.1 182.3L244.4 179.0L243.5 175.8L242.6 172.6L241.7 169.4L240.7 166.3L239.6 163.1L238.5 160.0L237.4 156.9L236.2 153.8L234.9 150.8L233.6 147.7L232.2 144.7L230.8 141.7L229.3 138.7L227.8 135.8L226.2 132.9L224.5 130.0L222.9 127.1L221.1 124.3L219.3 121.5L217.5 118.8L215.6 116.0L213.7 113.3L211.7 110.7L209.7 108.0L207.7 105.4L205.5 102.9L203.4 100.3L201.2 97.9L199.0 95.4L196.7 93.0L194.4 90.6L192.0 88.3L189.6 86.0L187.1 83.8L184.7 81.6L182.1 79.5L179.6 77.3L177.0 75.3L174.3 73.3L171.7 71.3L169.0 69.4L166.2 67.5L163.5 65.7L160.7 63.9L157.9 62.1L155.0 60.5L152.1 58.8L149.2 57.2L146.3 55.7L143.3 54.2L140.3 52.8L137.3 51.4L134.2 50.1L131.2 48.8L128.1 47.6L125.0 46.5L121.9 45.4L118.7 44.3L115.6 43.3L112.4 42.4L109.2 41.5L106.0 40.6L102.7 39.9L99.5 39.2L96.3 38.5L93.0 37.9L89.7 37.3L86.4 36.8L83.2 36.4L79.9 36.0L76.6 35.7L73.3 35.5L69.9 35.3L66.6 35.1L63.3 35.0L60.0 35.0" stroke="#2c3e7a" stroke-width="4" fill="none"/><circle cx="250" cy="225" r="5" fill="#c0392b"/><text x="178" y="130" font-size="15" font-weight="600" fill="#2c3e7a" text-anchor="end">y = √(1 − x²)</text><text x="259" y="213" font-size="15" font-weight="600" fill="#c0392b" text-anchor="start">這裡切線垂直</text><text x="250" y="246" font-size="15" font-weight="600" fill="#6d685d" text-anchor="middle">1</text><text x="52" y="40" font-size="15" font-weight="600" fill="#6d685d" text-anchor="end">1</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">四分之一圓的弧長是 π/2</p></figure>

函數在 $x=1$ 衝到無窮大，是因為圓在那裡垂直。$x$ 只動一點，弧長卻增加很多。弧長本身仍然有限。

== 驗算與錯法
**微分回去。** $\frac d{dx}\arcsin x=\frac1{\sqrt{1-x^2}}$。

**數值。** $b=0.99$ 時 $\arcsin0.99\approx1.4293$，$b=0.9999$ 時約 $1.5567$，靠近 $\frac\pi2\approx1.5708$。

**常見錯法。** 直接對整個圓從 $-1$ 積到 $1$，忘了上下兩個半圓，只得到 $\pi$。
:::

:::quiz 8.8 認出瑕積分
下面哪一個**不是**瑕積分？
- [ ] $\int_0^{\pi/2}\tan x\,dx$ :: $x\to\frac\pi2^-$ 時 $\tan x\to\infty$，上限是瑕點。
- [ ] $\int_0^3\frac{dx}{x-1}$ :: $x=1$ 在區間內部，分母是 $0$。
- [x] $\int_2^5\frac{dx}{x-1}$ :: 對。分母的零點 $x=1$ 不在 $[2,5]$ 裡，這是普通定積分，值是 $\ln4$。
- [ ] $\int_0^1\ln x\,dx$ :: $x\to0^+$ 時 $\ln x\to-\infty$，下限是瑕點。
:::

:::quiz 8.8 p 積分
下面哪一個收斂？
- [ ] $\int_1^\infty\frac{dx}{\sqrt x}$ :: $p=\frac12\le1$，發散。
- [ ] $\int_0^1\frac{dx}{x^{1.1}}$ :: 靠近 $0$ 要 $p\lt1$ 才收斂。
- [ ] $\int_1^\infty\frac{dx}{x^{0.99}}$ :: $p$ 差一點點也不行，$p\le1$ 就發散。
- [x] $\int_1^\infty\frac{dx}{x^{1.01}}$ :: 對。$p\gt1$，值是 $\frac1{0.01}=100$。
:::

:::quiz 8.8 瑕點在中間
$\int_{-1}^1\frac{dx}x$ 的正確結論是？
- [x] 發散，因為 $\int_0^1\frac{dx}x$ 發散 :: 對。在 $0$ 拆開，有一段發散就整個發散。
- [ ] $0$，因為是奇函數 :: 對稱抵消要先確認兩段各自收斂。
- [ ] $0$，因為 $\ln|1|-\ln|-1|=0$ :: 函數在 $x=0$ 不連續，不能直接用基本定理。
- [ ] $2\int_0^1\frac{dx}x$ :: 那是偶函數才有的性質。
:::

:::quiz 8.8 比較的方向
已知 $x\ge1$ 時 $0\lt h(x)\le\frac1x$。由此可以說 $\int_1^\infty h(x)\,dx$？
- [ ] 收斂，因為比 $\frac1x$ 小 :: $\frac1x$ 的積分發散。比無限小，不代表有限。
- [ ] 發散，因為 $\frac1x$ 發散 :: $h(x)=\frac1{x^2}$ 也符合條件，它收斂。
- [x] 不能判斷 :: 對。$\frac1{x^2}$ 收斂，$\frac1{2x}$ 發散，兩個都符合條件。
- [ ] 收斂，因為 $h(x)\to0$ :: 趨近 $0$ 不保證收斂。
:::

:::quiz 8.8 兩端無窮
$\int_{-\infty}^\infty\frac{x}{1+x^2}dx$ 是？
- [ ] $0$，因為是奇函數 :: 要先看兩段是否各自收斂。
- [x] 發散，因為 $\int_0^\infty\frac x{1+x^2}dx=\infty$ :: 對。反導函數是 $\frac12\ln(1+x^2)$，沒有上限。
- [ ] $\pi$ :: 那是 $\int_{-\infty}^\infty\frac{dx}{1+x^2}$。
- [ ] $0$，因為 $\lim_{R\to\infty}\int_{-R}^R\frac x{1+x^2}dx=0$ :: 這是柯西主值，不是瑕積分的定義。
:::

:::quiz 8.8 選比較對象
要判斷 $\int_1^\infty\frac{x+2}{x^3+5}dx$，最合適的比較對象是？
- [ ] $\frac1x$ :: 比值趨近 $0$，而且 $\frac1x$ 發散，得不到結論。
- [ ] $\frac1{x^3}$ :: 比值趨近 $\infty$。分子的 $x$ 不能忽略。
- [ ] $e^{-x}$ :: 降得太快，比值趨近 $\infty$。
- [x] $\frac1{x^2}$ :: 對。分子留 $x$，分母留 $x^3$。比值趨近 $1$，$p=2$ 收斂，所以原積分收斂。
:::

## 考古題練習 {#exams}

下面選自公開考卷，涵蓋出現過的題型。公開的考卷沒有考過 8.6。先判斷方法再動筆。看到定積分，先檢查有沒有瑕點。

### 三角代換

:::exam c2-2026-q1-3a 正弦代換加降冪

== 步驟
- 令 $x=2\sin\theta,\ dx=2\cos\theta\,d\theta$ :: $\sqrt{4-x^2}$ 是常數減平方，$a=2$。式子裡是 $x^2$，不是 $x$，普通代換不行。
- $x=0\Rightarrow\theta=0,\quad x=1\Rightarrow\sin\theta=\frac12,\ \theta=\frac\pi6$ :: 換上下限。
- $\sqrt{4-x^2}=2\cos\theta$ :: $0\le\theta\le\frac\pi6$ 時 $\cos\theta\gt0$。
- $\int_0^1x^2\sqrt{4-x^2}dx=\int_0^{\pi/6}4\sin^2\theta\cdot2\cos\theta\cdot2\cos\theta\,d\theta$ :: 三樣一起換。
- $=16\int_0^{\pi/6}\sin^2\theta\cos^2\theta\,d\theta=4\int_0^{\pi/6}\sin^22\theta\,d\theta$ :: $\sin\theta\cos\theta=\frac12\sin2\theta$，平方後是 $\frac14\sin^22\theta$。
- $=2\int_0^{\pi/6}(1-\cos4\theta)\,d\theta$ :: 降冪公式，角度加倍成 $4\theta$。
- $=\Big[2\theta-\frac12\sin4\theta\Big]_0^{\pi/6}$ :: $\int\cos4\theta\,d\theta=\frac14\sin4\theta$，乘 $2$ 得 $\frac12$。
- $=\frac\pi3-\frac12\sin\frac{2\pi}3=\frac\pi3-\frac{\sqrt3}4\approx0.614$ :: $\sin\frac{2\pi}3=\frac{\sqrt3}2$。

== 驗算與錯法
**數值。** 被積函數在 $x=0,\frac12,1$ 的值是 $0$、$0.4841$、$1.7321$。用辛普森法 $n=2$：$\frac16(0+4\times0.4841+1.7321)\approx0.6114$，和 $0.614$ 接近。

**微分回去。** 換回 $x$ 的反導函數是 $2\arcsin\frac x2-\frac{x(2-x^2)\sqrt{4-x^2}}4$。把第二項寫成 $\frac14(2x-x^3)\sqrt{4-x^2}$ 再微分：
$$\begin{aligned}&\frac2{\sqrt{4-x^2}}-\frac14\Big[(2-3x^2)\sqrt{4-x^2}-\frac{x(2x-x^3)}{\sqrt{4-x^2}}\Big]\\&\quad=\frac{8-(2-3x^2)(4-x^2)+2x^2-x^4}{4\sqrt{4-x^2}}\\&\quad=\frac{16x^2-4x^4}{4\sqrt{4-x^2}}=x^2\sqrt{4-x^2}\end{aligned}$$

**常見錯法。** 上限用 $\theta=1$ 或 $\frac\pi2$。$x=1$ 對應 $2\sin\theta=1$。
:::

:::exam c2-2026-mid-1f 分數次方的定積分

== 步驟
- 令 $x=2\tan\theta,\ dx=2\sec^2\theta\,d\theta$ :: $4+x^2$ 是平方加平方，$a=2$。
- $x=0\Rightarrow\theta=0,\quad x=2\Rightarrow\tan\theta=1,\ \theta=\frac\pi4$ :: 換上下限。
- $(4+x^2)^{3/2}=(4\sec^2\theta)^{3/2}=8\sec^3\theta$ :: $4^{3/2}=8$，$\sec\theta\gt0$。
- $\int_0^2\frac{dx}{(4+x^2)^{3/2}}=\int_0^{\pi/4}\frac{2\sec^2\theta}{8\sec^3\theta}d\theta$ :: 代入。
- $=\frac14\int_0^{\pi/4}\cos\theta\,d\theta=\frac14\Big[\sin\theta\Big]_0^{\pi/4}$ :: $\frac1{\sec\theta}=\cos\theta$。
- $=\frac14\cdot\frac{\sqrt2}2=\frac{\sqrt2}8\approx0.177$ :: 下限是 $0$。

== 驗算與錯法
**微分回去。** 換回 $x$ 是 $\frac14\sin\theta=\frac x{4\sqrt{x^2+4}}$。
$$\begin{aligned}\frac d{dx}\frac x{4\sqrt{x^2+4}}&=\frac14\cdot\frac{(x^2+4)-x^2}{(x^2+4)^{3/2}}\\&=\frac1{(x^2+4)^{3/2}}\end{aligned}$$
代 $x=2$：$\frac2{4\sqrt8}=\frac{\sqrt2}8$。

**常見錯法。** $(4\sec^2\theta)^{3/2}$ 寫成 $4\sec^3\theta$，忘了 $4$ 也要做 $\frac32$ 次方。
:::

:::exam c1-2024-final-7 弧長：先配方再代換
(a) 寫出 $y=\frac{x^2}4-2x$ 的弧長積分。(b) 用三角代換改寫成 $\theta$ 的積分。(c) 算出 $[4,8]$ 上的弧長。

== 步驟

**(a)**

- $y'=\frac x2-2$ :: 微分。
- $1+(y')^2=1+\frac{x^2}4-2x+4=\frac14(x^2-8x+20)$ :: 展開後提出 $\frac14$。
- $s=\int\sqrt{\frac14(x^2-8x+20)}\,dx=\frac12\int\sqrt{x^2-8x+20}\,dx$ :: 弧長公式。

**(b)**

- $x^2-8x+20=(x-4)^2+4$ :: 有一次項，先配方。
- 令 $x-4=2\tan\theta,\ dx=2\sec^2\theta\,d\theta$ :: $u=x-4$、$a=2$。
- $\sqrt{(x-4)^2+4}=2\sec\theta$ :: 範圍內 $\sec\theta\gt0$。
- $s=\frac12\int2\sec\theta\cdot2\sec^2\theta\,d\theta=2\int\sec^3\theta\,d\theta$ :: 係數 $\frac12\cdot2\cdot2=2$。

**(c)**

- $x=4\Rightarrow\theta=0$，$x=8\Rightarrow\tan\theta=2$ :: 上限不是特殊角，記住 $\tan\theta=2$ 就夠了。
- $\sec\theta=\sqrt{1+\tan^2\theta}=\sqrt5$ :: 上限的 $\sec\theta$，取正。
- $2\int\sec^3\theta\,d\theta=\sec\theta\tan\theta+\ln|\sec\theta+\tan\theta|$ :: $\sec^3$ 的公式乘以 $2$。
- $s=2\sqrt5+\ln(2+\sqrt5)\approx5.916$ :: 下限是 $1\cdot0+\ln1=0$。

== 驗算與錯法
**和直線距離比。** 端點是 $(4,-4)$ 和 $(8,0)$，距離 $\sqrt{32}\approx5.657$。弧長 $5.916$ 略大，合理。

**用公式再算一次。** 定理 8.2 第 3 條，$u$ 從 $0$ 到 $4$，$a=2$：
$$\begin{aligned}&\frac12\cdot\frac12\Big[u\sqrt{u^2+4}+4\ln\big(u+\sqrt{u^2+4}\big)\Big]_0^4\\&\quad=\frac14\big[8\sqrt5+4\ln(4+2\sqrt5)-4\ln2\big]\\&\quad=2\sqrt5+\ln(2+\sqrt5)\end{aligned}$$

**常見錯法。** 令 $x=2\tan\theta$，忘了 $-4$。根號裡會留下一次項，消不掉。
:::

:::exam c1-2023-final-7 旋轉體體積

== 步驟
- $V=\pi\int_0^1\Big(\frac{2x}{x^2+1}\Big)^2dx=4\pi\int_0^1\frac{x^2}{(x^2+1)^2}dx$ :: 圓盤法，半徑是 $y$。
- 令 $x=\tan\theta,\ dx=\sec^2\theta\,d\theta,\ 0\le\theta\le\frac\pi4$ :: 沒有根號也能用，因為 $x^2+1$ 變成單獨一個 $\sec^2\theta$。
- $=4\pi\int_0^{\pi/4}\frac{\tan^2\theta}{\sec^4\theta}\sec^2\theta\,d\theta=4\pi\int_0^{\pi/4}\frac{\tan^2\theta}{\sec^2\theta}d\theta$ :: 代入並約分。
- $=4\pi\int_0^{\pi/4}\sin^2\theta\,d\theta$ :: $\tan^2\theta\cos^2\theta=\sin^2\theta$。
- $=2\pi\int_0^{\pi/4}(1-\cos2\theta)\,d\theta$ :: 降冪公式。
- $=2\pi\Big[\theta-\frac12\sin2\theta\Big]_0^{\pi/4}=2\pi\Big(\frac\pi4-\frac12\Big)$ :: $\sin\frac\pi2=1$。
- $=\frac{\pi^2}2-\pi\approx1.793$ :: 乘開。

== 驗算與錯法
**換方法：分部積分。** $u=x$，$dv=\frac x{(x^2+1)^2}dx$，$v=-\frac1{2(x^2+1)}$：
$$\begin{aligned}\int_0^1\frac{x^2}{(x^2+1)^2}dx&=\Big[-\frac x{2(x^2+1)}\Big]_0^1+\frac12\int_0^1\frac{dx}{x^2+1}\\&=-\frac14+\frac\pi8\end{aligned}$$
乘 $4\pi$ 得 $\frac{\pi^2}2-\pi$，相同。

**大小。** 半徑最大是 $1$，所以體積小於 $\pi\approx3.14$。

**常見錯法。** 忘了平方，算成 $\pi\int\frac{2x}{x^2+1}dx=\pi\ln2$。
:::

:::exam c1-2023-final-1a 黎曼和變成三角代換

== 步驟
- 第 $i$ 項是 $\frac1{\sqrt{n^2+i^2}}=\frac1{n\sqrt{1+(i/n)^2}}$ :: 從根號提出 $n$，露出 $\frac in$。
- 和 $=\sum_{i=1}^n\frac1{\sqrt{1+(i/n)^2}}\cdot\frac1n$ :: 這是右端點黎曼和，$x_i=\frac in$、$\Delta x=\frac1n$。
- 極限 $=\int_0^1\frac{dx}{\sqrt{1+x^2}}$ :: 函數在 $[0,1]$ 連續，黎曼和趨近定積分。
- 令 $x=\tan\theta,\ 0\le\theta\le\frac\pi4$ :: 平方加平方，$a=1$。
- $=\int_0^{\pi/4}\frac{\sec^2\theta}{\sec\theta}d\theta=\int_0^{\pi/4}\sec\theta\,d\theta$ :: 約分。
- $=\Big[\ln|\sec\theta+\tan\theta|\Big]_0^{\pi/4}=\ln(\sqrt2+1)\approx0.881$ :: 下限是 $\ln1=0$。

== 驗算與錯法
**夾住它。** 每一項都在 $\frac1{\sqrt{2n^2}}$ 和 $\frac1n$ 之間，共 $n$ 項，所以和在 $\frac1{\sqrt2}\approx0.707$ 和 $1$ 之間。$0.881$ 在範圍內。

**直接加。** $n=10$ 時和約為 $0.866$，$n=100$ 時約為 $0.880$，靠近 $0.881$。

**常見錯法。** 說「每一項都趨近 $0$，所以和是 $0$」。項數也趨近無限多，不能這樣算。
:::

### 部分分式

:::exam c2-2026-q1-3b 先代換成有理函數

== 步驟
- 令 $u=e^x,\ du=e^x\,dx$ :: 分子剛好是 $du$，分母是 $e^x$ 的二次式。
- $\begin{aligned}\int\frac{e^x}{e^{2x}+3e^x+2}dx&=\int\frac{du}{u^2+3u+2}\\&=\int\frac{du}{(u+1)(u+2)}\end{aligned}$ :: $e^{2x}=u^2$。現在是有理函數。
- $\frac1{(u+1)(u+2)}=\frac A{u+1}+\frac B{u+2}$ :: 相異一次因式。
- $1=A(u+2)+B(u+1)$ :: 去分母。
- $u=-1:\ A=1,\qquad u=-2:\ B=-1$ :: 代根。
- $\int\Big(\frac1{u+1}-\frac1{u+2}\Big)du=\ln|u+1|-\ln|u+2|+C$ :: 逐項積分。
- $=\ln(e^x+1)-\ln(e^x+2)+C$ :: 換回 $x$。兩個都是正的，拿掉絕對值。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}\frac{e^x}{e^x+1}-\frac{e^x}{e^x+2}&=\frac{e^x\big[(e^x+2)-(e^x+1)\big]}{(e^x+1)(e^x+2)}\\&=\frac{e^x}{e^{2x}+3e^x+2}\end{aligned}$$

**同型題。** 2026 年期中考把 $e^x$ 換成 $\tan x$，$e^x\,dx$ 換成 $\sec^2x\,dx$，考 $\int\frac{\sec^2x}{\tan^2x+3\tan x+2}dx$。做法完全一樣，答案是 $\ln\left|\frac{\tan x+1}{\tan x+2}\right|+C$。這時絕對值不能拿掉，因為 $\tan x$ 可以是任何數。

**常見錯法。** 把 $e^{2x}$ 寫成 $2u$。$e^{2x}=(e^x)^2$。
:::

:::exam c1-2024-final-4e 假分式的定積分

== 步驟
- 分子和分母都是 $2$ 次 :: 假分式，先長除。
- $3x^2+6x+2=3(x^2+3x+2)-3x-4$ :: 商是 $3$，$3$ 倍分母是 $3x^2+9x+6$，差 $-3x-4$。
- $\frac{3x^2+6x+2}{x^2+3x+2}=3+\frac{-3x-4}{(x+1)(x+2)}$ :: 剩下的是真分式。
- $-3x-4=A(x+2)+B(x+1)$ :: 設 $\frac A{x+1}+\frac B{x+2}$，去分母。
- $x=-1:\ -1=A,\qquad x=-2:\ 2=-B\Rightarrow B=-2$ :: 代根。
- $\int_1^2\Big(3-\frac1{x+1}-\frac2{x+2}\Big)dx$ :: 區間 $[1,2]$ 不含 $-1$、$-2$，是普通定積分。
- $=\Big[3x-\ln|x+1|-2\ln|x+2|\Big]_1^2$ :: 逐項積分。
- $=3-\ln\frac32-2\ln\frac43$ :: $6-3=3$，對數相減變成商。
- $=3-\ln\Big(\frac32\cdot\frac{16}9\Big)=3-\ln\frac83=3+\ln\frac38\approx2.019$ :: 合併。

== 驗算與錯法
**大小。** 被積函數在 $x=1$ 是 $\frac{11}6\approx1.833$，在 $x=2$ 是 $\frac{26}{12}\approx2.167$。區間長 $1$，答案應該在這兩個數之間。$2.019$ 符合。

**通分檢查。** $3-\frac1{x+1}-\frac2{x+2}$ 代 $x=1$：$3-\frac12-\frac23=\frac{11}6$。

**常見錯法。** 沒有長除就代根。代 $x=-1$ 得 $A=-1$，代 $x=-2$ 得 $B=-2$，兩個係數碰巧都對，卻漏了 $3$，積出來是負的 $-0.981$。
:::

:::exam c1-2024-q2-7 弧長：根號開掉以後是假分式

== 步驟
- $y'=\frac{-2x}{1-x^2}$ :: 連鎖律。$1-x^2$ 的導數是 $-2x$。
- $1+(y')^2=\frac{(1-x^2)^2+4x^2}{(1-x^2)^2}$ :: 通分。
- 分子 $=1-2x^2+x^4+4x^2=(1+x^2)^2$ :: 展開後 $-2x^2+4x^2=2x^2$，剛好是完全平方。
- $\sqrt{1+(y')^2}=\frac{1+x^2}{1-x^2}$ :: 在 $\left[0,\frac13\right]$ 上分子、分母都是正的，不必寫絕對值。
- $\frac{1+x^2}{1-x^2}=-1+\frac2{1-x^2}$ :: 分子、分母次數相同，是假分式，先長除：$1+x^2=-(1-x^2)+2$。
- $\frac2{(1-x)(1+x)}=\frac A{1-x}+\frac B{1+x}$ :: 分母是相異的一次因式。
- $2=A(1+x)+B(1-x)$ :: 去分母。
- 代 $x=1$：$A=1$；代 $x=-1$：$B=1$ :: 代根，各消掉一項。
- $s=\int_0^{1/3}\left(-1+\frac1{1-x}+\frac1{1+x}\right)dx$ :: 弧長公式。
- $=\Big[-x-\ln|1-x|+\ln|1+x|\Big]_0^{1/3}$ :: $\int\frac{dx}{1-x}=-\ln|1-x|$，內層 $1-x$ 的導數是 $-1$。
- $=-\frac13-\ln\frac23+\ln\frac43$ :: 下限代入全部是 $0$。
- $=\ln2-\frac13\approx0.360$ :: $\ln\frac43-\ln\frac23=\ln\frac{4/3}{2/3}=\ln2$。

== 驗算與錯法
**和直線距離比。** 端點是 $(0,0)$ 和 $\left(\frac13,\ln\frac89\right)$，$\ln\frac89\approx-0.118$，直線距離約 $0.354$。弧長 $0.360$ 略大，合理。

**常見錯法一。** 沒有先長除，直接設 $\frac{1+x^2}{1-x^2}=\frac A{1-x}+\frac B{1+x}$。代根得到 $A=B=1$，看起來正常，但是少了 $-1$，答案會多出 $\frac13$。

**常見錯法二。** $\int\frac{dx}{1-x}$ 寫成 $\ln|1-x|$，漏了負號。

**同型題。** 2023 年期末考第 8 題是同一條曲線，區間換成 $0\le x\le\frac12$。前面每一步都相同，只有上限不同：
$$-\frac12-\ln\frac12+\ln\frac32=\ln3-\frac12\approx0.599$$
:::

:::exam c1-2024-final-9b 分組分解分母

== 步驟
- $x^3-x^2+x-1=x^2(x-1)+(x-1)=(x-1)(x^2+1)$ :: 兩兩分組。$x^2+1$ 不可約。
- $\frac{x^2+2x}{(x-1)(x^2+1)}=\frac A{x-1}+\frac{Bx+C}{x^2+1}$ :: 分子 $2$ 次、分母 $3$ 次，是真分式。
- $x^2+2x=A(x^2+1)+(Bx+C)(x-1)$ :: 去分母。
- $x=1:\ 3=2A\Rightarrow A=\frac32$ :: 代根。
- $x^2:\ 1=A+B\Rightarrow B=-\frac12$ :: 比最高次。
- 常數：$0=A-C\Rightarrow C=\frac32$ :: 比常數項。
- $\int\Big(\frac{3/2}{x-1}-\frac12\cdot\frac x{x^2+1}+\frac{3/2}{x^2+1}\Big)dx$ :: 二次因式那項拆成兩個。
- $=\frac32\ln|x-1|-\frac14\ln(x^2+1)+\frac32\arctan x+C$ :: $\int\frac x{x^2+1}dx=\frac12\ln(x^2+1)$，再乘 $-\frac12$。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}&\frac{3}{2(x-1)}-\frac x{2(x^2+1)}+\frac3{2(x^2+1)}\\&\quad=\frac{3(x^2+1)+(3-x)(x-1)}{2(x-1)(x^2+1)}\\&\quad=\frac{3x^2+3-x^2+4x-3}{2(x-1)(x^2+1)}\\&\quad=\frac{2x^2+4x}{2(x-1)(x^2+1)}=\frac{x^2+2x}{(x-1)(x^2+1)}\end{aligned}$$

**常見錯法。** $-\frac12\int\frac x{x^2+1}dx$ 寫成 $-\frac12\ln(x^2+1)$，少了代換帶來的 $\frac12$。
:::

:::exam c1-2023-q2-7a 四個未知數

== 步驟
- 分子 $2$ 次、分母 $4$ 次，$x^2+1$ 不可約 :: 真分式，分母已經分解好。
- $f(x)=\frac A{x+1}+\frac B{x+2}+\frac{Cx+D}{x^2+1}$ :: 四次分母，四個未知數。
- $\begin{aligned}-8x^2-7x+3&=A(x+2)(x^2+1)+B(x+1)(x^2+1)\\&\quad+(Cx+D)(x+1)(x+2)\end{aligned}$ :: 去分母。
- $x=-1:\ -8+7+3=2=A(1)(2)\Rightarrow A=1$ :: 代根。
- $x=-2:\ -32+14+3=-15=B(-1)(5)\Rightarrow B=3$ :: 代根。
- $x^3:\ 0=A+B+C\Rightarrow C=-4$ :: 左邊沒有 $x^3$。
- 常數：$3=2A+B+2D\Rightarrow D=-1$ :: $3=2+3+2D$。
- $\int f(x)\,dx=\int\Big(\frac1{x+1}+\frac3{x+2}-\frac{4x}{x^2+1}-\frac1{x^2+1}\Big)dx$ :: 逐項寫開。
- $\begin{aligned}&=\ln|x+1|+3\ln|x+2|\\&\quad-2\ln(x^2+1)-\arctan x+C\end{aligned}$ :: $\int\frac{4x}{x^2+1}dx=2\ln(x^2+1)$。

== 驗算與錯法
**用沒代過的數檢查拆法。** $x=1$：原式 $\frac{-8-7+3}{2\cdot3\cdot2}=-1$，右邊 $\frac12+\frac33+\frac{-5}2=-1$。$x=0$：原式 $\frac32$，右邊 $1+\frac32-1=\frac32$。

**微分回去。** 每一項的導數是 $\frac1{x+1}$、$\frac3{x+2}$、$-\frac{4x}{x^2+1}$、$-\frac1{x^2+1}$，加起來就是拆開後的 $f(x)$。
$$\begin{aligned}&(x+2)(x^2+1)+3(x+1)(x^2+1)=(4x+5)(x^2+1)\\&(4x+5)(x^2+1)-(4x+1)(x^2+3x+2)\\&\quad=-8x^2-7x+3\end{aligned}$$

**常見錯法。** 比常數項時漏掉 $D$ 前面的 $2$。$(Cx+D)(x+1)(x+2)$ 的常數項是 $2D$。
:::

:::exam c1-2024-q2-8d 令 $u=\tan\theta$

== 步驟
- 令 $u=\tan\theta,\ du=\sec^2\theta\,d\theta=(1+u^2)\,d\theta$ :: 分母只有 $\tan\theta$。$\sec^2\theta=1+\tan^2\theta$。
- $d\theta=\frac{du}{1+u^2}$ :: 移項。
- $\int\frac{d\theta}{1+\tan\theta}=\int\frac{du}{(1+u)(1+u^2)}$ :: 變成有理函數。
- $1=A(1+u^2)+(Bu+C)(1+u)$ :: 設 $\frac A{1+u}+\frac{Bu+C}{1+u^2}$。
- $u=-1:\ 1=2A\Rightarrow A=\frac12$ :: 代根。
- $u^2:\ 0=A+B\Rightarrow B=-\frac12$；常數：$1=A+C\Rightarrow C=\frac12$ :: 比係數。
- $=\frac12\int\Big(\frac1{1+u}-\frac u{1+u^2}+\frac1{1+u^2}\Big)du$ :: 提出 $\frac12$。
- $=\frac12\Big[\ln|1+u|-\frac12\ln(1+u^2)+\arctan u\Big]+C$ :: 逐項積分。
- $\frac12\ln(1+u^2)=\ln|\sec\theta|$，所以 $\ln|1+\tan\theta|-\ln|\sec\theta|=\ln|\cos\theta+\sin\theta|$ :: $\frac{1+\tan\theta}{\sec\theta}=\cos\theta+\sin\theta$。
- $=\frac12\big[\ln|\cos\theta+\sin\theta|+\theta\big]+C$ :: 在每一段 $\tan\theta$ 有定義的區間上，$\arctan(\tan\theta)$ 和 $\theta$ 只差常數，併進 $C$。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}\frac12\Big[\frac{-\sin\theta+\cos\theta}{\cos\theta+\sin\theta}+1\Big]&=\frac12\cdot\frac{2\cos\theta}{\cos\theta+\sin\theta}\\&=\frac1{1+\tan\theta}\end{aligned}$$

**更快的做法。** 分子分母同乘 $\cos\theta$，得到 $\frac{\cos\theta}{\cos\theta+\sin\theta}$，再把分子寫成 $\frac12\big[(\cos\theta+\sin\theta)+(\cos\theta-\sin\theta)\big]$。第一塊約成 $1$，第二塊是分母的導數。

**常見錯法。** 代換後忘了 $\frac1{1+u^2}$，寫成 $\int\frac{du}{1+u}=\ln|1+\tan\theta|$。微分會多出 $\sec^2\theta$。
:::

:::exam c1-2023-q2-4b 令 $u$ 是整個根號

== 步驟
- 令 $u=\sqrt{1+e^{2x}}$，則 $u^2=1+e^{2x}$ :: 根號無法用普通代換消掉，就把整個根號設成 $u$。
- $2u\,du=2e^{2x}dx=2(u^2-1)\,dx$ :: 兩邊微分，再用 $e^{2x}=u^2-1$。
- $dx=\frac u{u^2-1}du$ :: 解出 $dx$。
- $\int\sqrt{1+e^{2x}}\,dx=\int u\cdot\frac u{u^2-1}du=\int\frac{u^2}{u^2-1}du$ :: 變成有理函數。
- $=\int\Big(1+\frac1{u^2-1}\Big)du$ :: 同次，先長除。
- $\frac1{(u-1)(u+1)}=\frac12\cdot\frac1{u-1}-\frac12\cdot\frac1{u+1}$ :: 代 $u=1$ 得 $\frac12$，代 $u=-1$ 得 $-\frac12$。
- $=u+\frac12\ln\left|\frac{u-1}{u+1}\right|+C$ :: 逐項積分。
- $\begin{aligned}&=\sqrt{1+e^{2x}}\\&\quad+\frac12\ln\left|\frac{\sqrt{1+e^{2x}}-1}{\sqrt{1+e^{2x}}+1}\right|+C\end{aligned}$ :: 換回 $x$。

== 驗算與錯法
**微分回去。** 對 $u$ 微分是 $1+\frac1{u^2-1}=\frac{u^2}{u^2-1}$。再乘 $\frac{du}{dx}=\frac{e^{2x}}u=\frac{u^2-1}u$，得到 $u=\sqrt{1+e^{2x}}$。

**合理性。** $x$ 很小時 $e^{2x}\to0$，被積函數接近 $1$，反導函數應該像 $x$。這時 $u-1\approx\frac12e^{2x}$，$\frac12\ln\frac{e^{2x}/2}2=x-\ln2$，符合。

**常見錯法。** 寫 $\sqrt{1+e^{2x}}=1+e^x$，得到 $x+e^x$。根號不能拆開。
:::

:::exam c1-2023-final-9 由積分值反推多項式
$f(x)$ 是整係數多項式，已知 $\int_1^\infty\frac{f(x)}{(x+1)^2(4x^2+1)}dx=\ln\frac{16}5+\frac12$。(a) $f$ 最高幾次？(b) 用給定的部分分式形式寫出不定積分。(c) 求 $f(x)$。

== 步驟

**(a) 次數**

- 設 $f$ 是 $q$ 次，$x$ 很大時分式像 $k\cdot\frac{x^q}{x^4}=\frac k{x^{4-q}}$ :: 分母展開後最高次是 $4x^4$，$k$ 是非零常數。
- 和 $\frac1{x^{4-q}}$ 作極限比較，比值趨近 $k\ne0$ :: 兩者同時收斂或發散。$k\lt0$ 時對 $-f$ 比較。
- 積分收斂 $\iff4-q\gt1\iff q\lt3$ :: p 積分。次數是整數，所以最高 $2$ 次。

**(b) 不定積分**

- $\int\frac A{(x+1)^2}dx=-\frac A{x+1},\quad\int\frac B{x+1}dx=B\ln|x+1|$ :: 次方型與對數型。
- $\int\frac{Cx}{4x^2+1}dx=\frac C8\ln(4x^2+1)$ :: 分母的導數是 $8x$。
- $\int\frac D{4x^2+1}dx=\frac D2\arctan2x$ :: 令 $w=2x$，$dx=\frac12dw$。
- $\begin{aligned}F(x)&=-\frac A{x+1}+B\ln|x+1|\\&\quad+\frac C8\ln(4x^2+1)+\frac D2\arctan2x+K\end{aligned}$ :: 合併。積分常數寫成 $K$，避免和係數 $C$ 混淆。

**(c) 求係數**

- $f$ 最高 $2$ 次，$x^3$ 的係數是 $0$：$4B+C=0$ :: 去分母後 $B(x+1)(4x^2+1)$ 給 $4B$，$(Cx+D)(x+1)^2$ 給 $C$。
- $B\ln(x+1)-\frac B2\ln(4x^2+1)=B\ln\frac{x+1}{\sqrt{4x^2+1}}$ :: 代 $C=-4B$，兩個對數合併，$x\to\infty$ 時才有有限極限。
- $x\to\infty:\ B\ln\frac12,\qquad x=1:\ B\ln\frac2{\sqrt5}$ :: 上下限的對數部分。
- 相減：$B\ln\frac{\sqrt5}4=-\frac B2\ln\frac{16}5$ :: $\frac12\div\frac2{\sqrt5}=\frac{\sqrt5}4$，平方是 $\frac5{16}$。
- 其餘部分：$\frac A2+\frac D2\Big(\frac\pi2-\arctan2\Big)$ :: $-\frac A{x+1}$ 從 $1$ 到 $\infty$ 給 $\frac A2$。
- 和 $\ln\frac{16}5+\frac12$ 比較：$B=-2,\ A=1,\ D=0$ :: 照題目提示比較對數、常數與反正切的係數。右邊沒有反正切，取 $D=0$，代回去兩邊相等。
- $C=-4B=8$ :: 用第一式。
- $f(x)=(4x^2+1)-2(x+1)(4x^2+1)+8x(x+1)^2$ :: 去分母後代入四個係數。
- $=12x^2+6x-1$ :: $x^3$ 項 $-8+8=0$，$x^2$ 項 $4-8+16=12$，$x$ 項 $-2+8=6$，常數 $1-2=-1$。

== 驗算與錯法
**代數字。** $x=0$：原式 $-1$，右邊 $\frac11-\frac21+\frac01=-1$。$x=1$：原式 $\frac{17}{4\cdot5}=\frac{17}{20}$，右邊 $\frac14-1+\frac85=\frac{17}{20}$。

**數值。** $\int_1^\infty\frac{12x^2+6x-1}{(x+1)^2(4x^2+1)}dx\approx1.663$，而 $\ln3.2+0.5\approx1.663$。

**常見錯法。** (a) 寫成 $3$ 次。$q=3$ 時分式像 $\frac kx$，$p=1$ 發散。
:::

### 瑕積分：第一型

:::exam c2-2026-mid-2a 對數除以平方

== 步驟
- $\int_1^\infty\frac{\ln x}{x^2}dx=\lim_{b\to\infty}\int_1^bx^{-2}\ln x\,dx$ :: 上限無窮。$x=1$ 時函數是 $0$，沒有瑕點。
- $u=\ln x,\ dv=x^{-2}dx,\quad du=\frac{dx}x,\ v=-\frac1x$ :: 對數當 $u$。
- $\int_1^b\frac{\ln x}{x^2}dx=\Big[-\frac{\ln x}x\Big]_1^b+\int_1^b\frac{dx}{x^2}$ :: $-\int v\,du=+\int\frac1{x^2}dx$。
- $=-\frac{\ln b}b+\Big[-\frac1x\Big]_1^b=-\frac{\ln b}b-\frac1b+1$ :: $\ln1=0$。
- $\lim_{b\to\infty}\frac{\ln b}b=\lim_{b\to\infty}\frac{1/b}1=0$ :: $\frac\infty\infty$ 型，羅必達法則。
- $\int_1^\infty\frac{\ln x}{x^2}dx=1$，**收斂** :: $0-0+1$。

== 驗算與錯法
**微分回去。** 反導函數 $-\frac{\ln x+1}x$：
$$\frac d{dx}\Big[-\frac{\ln x+1}x\Big]=-\frac{\frac1x\cdot x-(\ln x+1)}{x^2}=\frac{\ln x}{x^2}$$

**數值。** $b=1000$：$1-\frac{6.908}{1000}-\frac1{1000}\approx0.992$，靠近 $1$。

**常見錯法。** 說「$\ln x\to\infty$，所以發散」。分母 $x^2$ 增加得快很多，要看整個商。
:::

:::exam c1-2023-q2-7b 對數要先合併再取極限
$f(x)$ 就是前面「四個未知數」那一題，2023 年小考二第 7(a) 題。求 $\int_0^\infty f(x)\,dx$。

== 步驟
- 分母的零點 $-1$、$-2$ 不在 $[0,\infty)$ :: 只有上限有問題，不用再拆。
- $F(x)=\ln|x+1|+3\ln|x+2|-2\ln(x^2+1)-\arctan x$ :: 用 (a) 的結果。
- $=\ln\frac{(x+1)(x+2)^3}{(x^2+1)^2}-\arctan x$ :: $x\ge0$，都是正的。三個對數各自趨近無窮，必須先合併。
- $\lim_{x\to\infty}\frac{(x+1)(x+2)^3}{(x^2+1)^2}=1$ :: 分子分母都是 $4$ 次，最高次係數都是 $1$。
- $\lim_{b\to\infty}F(b)=\ln1-\frac\pi2=-\frac\pi2$ :: $\ln$ 在 $1$ 連續，可以把極限代進去。
- $F(0)=\ln\frac{1\cdot8}1-0=\ln8$ :: 下限。
- $\int_0^\infty f(x)\,dx=-\frac\pi2-\ln8\approx-3.650$，**收斂** :: 上限減下限。

== 驗算與錯法
**先看會不會收斂。** $x$ 很大時 $f(x)\approx\frac{-8x^2}{x^4}=-\frac8{x^2}$，$p=2$，會收斂，而且後面是負的。答案是負數合理。

**為什麼這裡可以把 $\infty$ 合併。** 三個對數屬於**同一個**極限，變數都是 $b$，所以能先化簡再取極限。$\int_{-\infty}^\infty$ 的左右兩段是**兩個**極限，變數不同，不能合併。

**常見錯法。** 逐項寫成 $\infty+3\infty-2\infty=2\infty$，說它發散。不定型要先化簡。
:::

:::exam c1-2023-final-6c 指數乘餘弦

== 步驟
- $I=\int e^{-x}\cos x\,dx$，取 $u=\cos x,\ dv=e^{-x}dx$ :: 循環型，分部兩次。$du=-\sin x\,dx$，$v=-e^{-x}$。
- $I=-e^{-x}\cos x-\int e^{-x}\sin x\,dx$ :: $-\int v\,du=-\int(-e^{-x})(-\sin x)dx$。
- $\int e^{-x}\sin x\,dx=-e^{-x}\sin x+\int e^{-x}\cos x\,dx$ :: 第二次，同樣讓三角當 $u$。
- $I=-e^{-x}\cos x+e^{-x}\sin x-I$ :: 原式又出現。
- $I=\frac12e^{-x}(\sin x-\cos x)+C$ :: 移項除以 $2$。
- $\int_0^\infty e^{-x}\cos x\,dx=\lim_{b\to\infty}\frac{e^{-b}(\sin b-\cos b)}2-\frac{0-1}2$ :: 代上下限。
- $\left|e^{-b}(\sin b-\cos b)\right|\le2e^{-b}\to0$ :: $\sin b$、$\cos b$ 沒有極限，但有界。用夾擠定理。
- $=0+\frac12=\frac12$，**收斂** :: 下限貢獻 $+\frac12$。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}&\frac12\big[-e^{-x}(\sin x-\cos x)+e^{-x}(\cos x+\sin x)\big]\\&\quad=\frac12e^{-x}\cdot2\cos x=e^{-x}\cos x\end{aligned}$$

**數值。** $b=2\pi$ 時是 $\frac12(1-e^{-2\pi})\approx0.4991$。

**常見錯法。** 說「$\cos x$ 沒有極限，所以發散」。沒有極限的是 $\cos x$，乘上 $e^{-x}$ 之後會被壓到 $0$。
:::

:::exam c1-2023-q2-9 無界區域的旋轉體

== 步驟
- $V=\pi\int_0^\infty(xe^{-x})^2dx=\pi\int_0^\infty x^2e^{-2x}dx$ :: 圓盤法，半徑 $xe^{-x}$。區域一直延伸到無窮遠。
- $u=x^2,\ dv=e^{-2x}dx$：$\int x^2e^{-2x}dx=-\frac{x^2}2e^{-2x}+\int xe^{-2x}dx$ :: $v=-\frac12e^{-2x}$，$du=2x\,dx$。
- $\int xe^{-2x}dx=-\frac x2e^{-2x}-\frac14e^{-2x}$ :: 再分部一次。
- 反導函數 $=-\frac{e^{-2x}}4(2x^2+2x+1)$ :: 提出 $-\frac14e^{-2x}$。
- $\lim_{b\to\infty}\frac{2b^2+2b+1}{4e^{2b}}=0$ :: 羅必達法則用兩次，分子變常數，分母仍趨近 $\infty$。
- $V=\pi\Big[0-\Big(-\frac14\Big)\Big]=\frac\pi4\approx0.785$ :: $x=0$ 代入反導函數是 $-\frac14$。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}&-\frac14\big[-2e^{-2x}(2x^2+2x+1)+e^{-2x}(4x+2)\big]\\&\quad=-\frac{e^{-2x}}4(-4x^2)=x^2e^{-2x}\end{aligned}$$

**常見錯法。** $(xe^{-x})^2$ 寫成 $x^2e^{-x^2}$。$(e^{-x})^2=e^{-2x}$，指數相乘，不是平方。
:::

### 瑕積分：第二型

:::exam c2-2026-q1-4b 對數在 0 的瑕點

== 步驟
- $\lim_{x\to0^+}\ln x=-\infty$ :: 下限 $0$ 是瑕點。
- $\int_0^1\ln x\,dx=\lim_{a\to0^+}\int_a^1\ln x\,dx$ :: 從右邊靠近。
- $=\lim_{a\to0^+}\Big[x\ln x-x\Big]_a^1$ :: 上一頁 8.2 例題 3 的結果。
- $=\lim_{a\to0^+}\big[(0-1)-(a\ln a-a)\big]$ :: 代上下限。
- $\lim_{a\to0^+}a\ln a=\lim_{a\to0^+}\frac{\ln a}{1/a}=\lim_{a\to0^+}\frac{1/a}{-1/a^2}=\lim_{a\to0^+}(-a)=0$ :: $0\cdot(-\infty)$ 不定型。改寫成商，再用羅必達法則。
- $\int_0^1\ln x\,dx=-1$，**收斂** :: $-1-0+0$。

== 驗算與錯法
**用反函數看面積。** $y=\ln x$ 在 $x$ 軸下方。把圖轉過來，對每個 $y\le0$ 寬度是 $x=e^y$，面積 $\int_{-\infty}^0e^y\,dy=1$，在軸下方，所以積分是 $-1$。

**微分回去。** $\frac d{dx}(x\ln x-x)=\ln x+1-1=\ln x$。

**常見錯法。** 沒有寫極限，直接把 $0\cdot\ln0$ 當成 $0$。答案雖然對，過程不成立，會被扣分。
:::

:::exam c2-2026-mid-2b 瑕點在中間，兩段都收斂

== 步驟
- $x^{-2/3}\to\infty$ 當 $x\to0$，而 $-1\lt0\lt1$ :: 瑕點在區間內部，一定要拆。
- $\int_{-1}^1x^{-2/3}dx=\int_{-1}^0x^{-2/3}dx+\int_0^1x^{-2/3}dx$ :: 在 $0$ 拆開。
- 反導函數 $\frac{x^{1/3}}{1/3}=3x^{1/3}$ :: $-\frac23+1=\frac13$。
- 左段：$\lim_{c\to0^-}\Big[3x^{1/3}\Big]_{-1}^c=\lim_{c\to0^-}(3c^{1/3}+3)=3$ :: $(-1)^{1/3}=-1$，減去 $-3$ 變成加。
- 右段：$\lim_{c\to0^+}\Big[3x^{1/3}\Big]_c^1=\lim_{c\to0^+}(3-3c^{1/3})=3$ :: 也收斂。
- $\int_{-1}^1\frac{dx}{x^{2/3}}=3+3=6$，**收斂** :: 兩段都收斂才能相加。

== 驗算與錯法
**對稱性。** $x^{-2/3}=\frac1{(\sqrt[3]x)^2}$ 是偶函數，兩段相等，符合。

**微分回去。** $\frac d{dx}(3x^{1/3})=x^{-2/3}$，$x\ne0$。

**常見錯法。** 不拆，直接寫 $\big[3x^{1/3}\big]_{-1}^1=6$。這題數字碰巧對，但沒有檢查兩段是否收斂。同樣的寫法用在下一題就會得到錯誤的答案。
:::

:::exam c1-2024-q2-8e 瑕點在中間，發散

== 步驟
- $x=2$ 時分母是 $0$，而 $1\lt2\lt4$ :: 瑕點在區間內部。
- $\int_1^4\frac{dx}{(x-2)^2}=\int_1^2\frac{dx}{(x-2)^2}+\int_2^4\frac{dx}{(x-2)^2}$ :: 在 $2$ 拆開。
- $\int_1^2\frac{dx}{(x-2)^2}=\lim_{c\to2^-}\Big[-\frac1{x-2}\Big]_1^c$ :: 先算左段，從左邊靠近。
- $=\lim_{c\to2^-}\Big(-\frac1{c-2}-1\Big)$ :: 下限：$-\frac1{1-2}=1$，減去 $1$。
- $=\infty$ :: $c\to2^-$ 時 $c-2$ 是很小的負數，$-\frac1{c-2}\to\infty$。
- $\int_1^4\frac{dx}{(x-2)^2}$ **發散** :: 有一段發散就結束，右段不用算。

== 驗算與錯法
**直接代的結果。** $\Big[-\frac1{x-2}\Big]_1^4=-\frac12-1=-\frac32$。被積函數永遠是正的，積分卻是負的，立刻看得出有問題。

**同型題。** 2023 年期末考的 $\int_{-1}^1\frac{dx}{x^2}$ 完全一樣，直接代會得到 $-2$，正確答案是發散。

**常見錯法。** 看到 $\int_1^4$ 就以為是普通定積分。任何分母有變數的定積分，都先找分母的零點。
:::

### 瑕積分：只判斷收斂或發散

:::exam c1-2023-q2-8b 和 $e^{-x}$ 比

== 步驟
- $x$ 很大時 $1+e^x\approx e^x$，函數像 $e^{-x}$ :: 選比較對象。
- $1+e^x\gt e^x\Rightarrow0\lt\frac1{1+e^x}\lt\frac1{e^x}=e^{-x}$ :: 分母變大，分數變小。
- $\int_1^\infty e^{-x}dx=\frac1e$，收斂 :: 比較對象收斂。
- $\int_1^\infty\frac{dx}{1+e^x}$ **收斂** :: 小的被收斂的大的蓋住。

== 驗算與錯法
**真的算出來。** 上一頁 8.1 例題 4：$\int\frac{dx}{1+e^x}=x-\ln(1+e^x)+C=-\ln(1+e^{-x})+C$。所以
$$\int_1^\infty\frac{dx}{1+e^x}=0+\ln(1+e^{-1})\approx0.313$$
確實小於 $\frac1e\approx0.368$。

**常見錯法。** 和 $1$ 比：$\frac1{1+e^x}\lt1$。$\int_1^\infty1\,dx$ 發散，比發散的小，什麼都不能說。
:::

:::exam c1-2023-final-6b 和 $\frac1x$ 比

== 步驟
- $x\ge1$ 時 $x^2-0.1\gt0$，分母不為 $0$ :: 沒有第二型的瑕點，只有上限有問題。
- $0\lt\sqrt{x^2-0.1}\lt\sqrt{x^2}=x$ :: 減掉一個正數，根號變小。
- $\frac1{\sqrt{x^2-0.1}}\gt\frac1x\gt0$ :: 分母小，分數大。
- $\int_1^\infty\frac{dx}x=\infty$ :: p 積分，$p=1$。
- $\int_1^\infty\frac{dx}{\sqrt{x^2-0.1}}$ **發散** :: 比發散的還大。

== 驗算與錯法
**極限比較也可以。**
$$\lim_{x\to\infty}\frac{1/\sqrt{x^2-0.1}}{1/x}=\lim_{x\to\infty}\frac1{\sqrt{1-0.1/x^2}}=1$$
$L=1$ 是正的有限數，兩者同時發散。如果題目是 $\sqrt{x^2+0.1}$，大小關係會反過來，同一個比較函數就用不上，要先乘一個小一點的常數；極限比較則照樣可以。

**用三角代換驗證。** 反導函數是 $\ln\left|x+\sqrt{x^2-0.1}\right|$，$x\to\infty$ 時趨近 $\infty$。

**常見錯法。** 只寫「函數像 $\frac1x$，所以發散」。要寫出不等式，或算出比值的極限。
:::

:::exam c2-2024-mid-8 看起來是瑕積分，其實不是

== 步驟
- $x=0$ 時 $\frac{\sin x}x$ 沒有定義 :: 先看靠近 $0$ 時會不會趨近無窮。
- $\lim_{x\to0^+}\frac{\sin x}x=1$ :: 基本極限。函數沒有衝到無窮大，只是缺了一個點。
- 令 $g(x)=\frac{\sin x}x$（$0\lt x\le1$），$g(0)=1$ :: 補上這個點，$g$ 就在 $[0,1]$ 連續。
- $\int_0^1g(x)\,dx$ 存在，$\lim_{c\to0^+}\int_c^1\frac{\sin x}xdx=\int_0^1g(x)\,dx$ :: 連續函數在閉區間一定可積，補一個點不影響面積。
- $\int_0^1\frac{\sin x}x\,dx$ **收斂** :: 而且 $0\lt\frac{\sin x}x\lt1$，值在 $0$ 和 $1$ 之間。

== 驗算與錯法
**用級數估計值。** $\frac{\sin x}x=1-\frac{x^2}6+\frac{x^4}{120}-\cdots$，逐項積分得 $1-\frac1{18}+\frac1{600}-\cdots\approx0.946$。這是第 9 章的方法，考卷的標準解答也是用交錯級數。

**常見錯法。** 說 $\frac{\sin x}x\le\frac1x$，而 $\int_0^1\frac{dx}x$ 發散，所以發散。比發散的小，不能下結論。
:::

## 建議習題 {#homework}

課本：Larson《Calculus》第 12 版。題目請看課本，這裡只列老師指定的題號。

| 節 | 題號 | 主要練習 |
|---|---|---|
| 8.4 | 5, 7, 12, 17, 21, 29, 35, 40 | 三種代換、換上下限、應用 |
| 8.5 | 9, 11, 15, 23, 27, 31, 37, 51 | 各種分母、代換後再拆 |
| 8.6 | 3, 13, 17, 25, 29 | 選讀 |
| 8.8 | 21, 25, 35, 37, 45, 47, 50, 59, 61, 67 | 兩型瑕積分、判斷收斂、應用 |

用第 11 版的同學，8.4 多一題第 53 題，8.5 的第 37 題改成第 41 題，8.8 題號相同。

## 速查表 {#cheat}

| 看到 | 令 | 根號變成 | 三角形（對、鄰、斜） |
|---|---|---|---|
| $\sqrt{a^2-u^2}$ | $u=a\sin\theta$ | $a\cos\theta$ | $u$、根號、$a$ |
| $\sqrt{a^2+u^2}$ | $u=a\tan\theta$ | $a\sec\theta$ | $u$、$a$、根號 |
| $\sqrt{u^2-a^2}$，$u\gt a$ | $u=a\sec\theta$ | $a\tan\theta$ | 根號、$a$、$u$ |
| $\sqrt{u^2-a^2}$，$u\lt-a$ | $u=a\sec\theta$ | $-a\tan\theta$ | 注意負號 |

| 分母的因式 | 要寫的項 |
|---|---|
| $(px+q)^m$ | $m$ 項，分子是常數，次方從 $1$ 到 $m$ |
| 不可約 $(ax^2+bx+c)^n$ | $n$ 項，分子是 $Bx+C$，次方從 $1$ 到 $n$ |
| 分子次數 $\ge$ 分母次數 | 先長除 |

| 積分 | 收斂 | 值 | 發散 |
|---|---|---|---|
| $\int_1^\infty\frac{dx}{x^p}$ | $p\gt1$ | $\frac1{p-1}$ | $p\le1$ |
| $\int_0^1\frac{dx}{x^p}$ | $p\lt1$ | $\frac1{1-p}$ | $p\ge1$ |
| $\int_0^\infty e^{-kx}dx$ | $k\gt0$ | $\frac1k$ | $k\le0$ |

| 數值方法 | 公式前的係數 | 權重 | 誤差界 |
|---|---|---|---|
| 梯形法 | $\frac{b-a}{2n}$ | $1,2,2,\dots,2,1$ | $\frac{(b-a)^3}{12n^2}\max\lvert f''\rvert$ |
| 辛普森法（$n$ 偶數） | $\frac{b-a}{3n}$ | $1,4,2,\dots,4,1$ | $\frac{(b-a)^5}{180n^4}\max\lvert f^{(4)}\rvert$ |

:::key 算定積分之前的檢查
1. 上下限有沒有 $\infty$？
2. 分母、$\ln$、$\tan$ 在區間裡有沒有出問題的點？端點和內部都要看。
3. 有幾個問題點，就拆到每一段只剩一個，而且在端點。
4. 每一段寫成極限。全部收斂才能相加，有一段發散就結束。
5. 下限小於上限時，正函數積出負數，一定有錯。
:::

:::quiz 綜合
$\int\frac{\sqrt{x^2-9}}xdx$（$x\gt3$）最適合的第一步是？
- [ ] 令 $u=x^2-9$ :: $du=2x\,dx$，$x$ 在分母，換完變成 $\int\frac{\sqrt u}{2(u+9)}du$，根號還在。
- [ ] 部分分式 :: 有根號，不是有理函數。
- [x] 令 $x=3\sec\theta$ :: 對。得到 $3\int\tan^2\theta\,d\theta$，和 8.4 例題 4 同型。
- [ ] 令 $x=3\sin\theta$ :: $x\gt3$，但 $3\sin\theta\le3$，範圍不對。
:::

:::quiz 綜合
$\int_0^\infty\frac{dx}{x^2-4}$ 要拆成幾個瑕積分來判斷？
- [ ] 一個，只有上限是 $\infty$ :: 分母在 $x=2$ 是 $0$，而 $2$ 在 $[0,\infty)$ 裡。
- [ ] 兩個，$[0,2]$ 和 $[2,\infty)$ :: 第二段的兩端都有問題，每一段只能有一個。
- [ ] 四個，還要在 $-2$ 拆 :: $-2$ 不在積分範圍裡。
- [x] 三個，$[0,2]$、$[2,3]$、$[3,\infty)$ :: 對。每段只剩一端有問題。第一段就發散，所以整個發散。
:::

:::quiz 綜合
哪一個收斂？
- [x] $\int_0^\infty xe^{-x^2}dx$ :: 對。令 $u=x^2$，得到 $\frac12\int_0^\infty e^{-u}du=\frac12$。
- [ ] $\int_0^\infty\frac{x}{x^2+1}dx$ :: 反導函數 $\frac12\ln(x^2+1)$ 沒有上限。
- [ ] $\int_0^1\frac{dx}{x^2}$ :: 靠近 $0$，$p=2\ge1$，發散。
- [ ] $\int_0^\infty\cos x\,dx$ :: $\sin b$ 沒有極限，發散。發散不一定是無窮大。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。說得出理由才算會。

:::cards
- 三角代換 trigonometric substitution :: 用畢氏恆等式把根號裡的兩項變成一個平方
- $\sqrt{a^2-u^2}$ :: 令 $u=a\sin\theta$，根號是 $a\cos\theta$
- $\sqrt{a^2+u^2}$ :: 令 $u=a\tan\theta$，根號是 $a\sec\theta$
- $\sqrt{u^2-a^2}$ :: 令 $u=a\sec\theta$，$u\gt a$ 時根號是 $a\tan\theta$
- 為什麼要限制 $\theta$ 的範圍？ :: 讓代換可以倒回去，也才能決定絕對值怎麼拿掉
- 怎麼換回 $x$？ :: 畫直角三角形，第三邊就是題目的根號
- 部分分式 partial fractions :: 把有理函數拆成幾個分母較簡單的分式
- 假分式 improper fraction :: 分子次數大於或等於分母次數，先長除
- 不可約二次因式 irreducible quadratic :: $b^2-4ac\lt0$，實數裡不能分解，分子要寫 $Bx+C$
- 重根 $(x-r)^m$ :: 次方從 $1$ 到 $m$ 都要寫一項
- 未知數要有幾個？ :: 等於分母的次數
- 梯形法 Trapezoidal Rule :: 係數 $1,2,2,\dots,2,1$，前面乘 $\frac{b-a}{2n}$
- 辛普森法 Simpson's Rule :: 係數 $1,4,2,\dots,4,1$，前面乘 $\frac{b-a}{3n}$，$n$ 是偶數
- 瑕積分 improper integral :: 上下限有無窮，或函數在區間裡衝到無窮大
- 收斂 converge :: 極限存在而且有限
- $\int_1^\infty\frac{dx}{x^p}$ :: $p\gt1$ 收斂，值是 $\frac1{p-1}$；$p\le1$ 發散
- $\int_0^1\frac{dx}{x^p}$ :: $p\lt1$ 收斂，值是 $\frac1{1-p}$；$p\ge1$ 發散
- 瑕點在區間內部 :: 一定要拆開，每段各自收斂才算收斂
- $\infty-\infty$ :: 不能抵消；有一段發散，整個就發散
- 比較判斷法 Comparison Test :: 大的收斂則小的收斂；小的發散則大的發散
- 極限比較判斷法 Limit Comparison Test :: 比值趨近正的有限數，兩者同進退
:::
