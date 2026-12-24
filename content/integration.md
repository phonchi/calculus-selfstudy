# 積分與微積分基本定理

**這一頁讀完，你要能做到**

- 看到導數，反推原來的函數，而且記得 $+C$；有初始條件時算出 $C$。
- 用長方形的總和逼近面積，用 $\Sigma$ 公式把總和化簡，再取極限。
- 看懂 $\int_a^bf(x)\,dx$ 是帶號面積，知道它什麼時候是負的。
- 用微積分基本定理算定積分，並且對「上限含有 $x$」的積分微分。
- 用代換積分，上下限跟著一起換。

**怎麼讀。** 每題例題先看題目，按「遮住，自己先算」，寫一行再按「下一步」對答案。不定積分的答案一定可以自己檢查：微分回去，看是不是被積函數。養成這個習慣，這一章的計算題就不會錯。

**這一章還沒有的工具。** $\int\frac1x\,dx$、$e^x$ 和反三角函數要到第 5 章才教。這一頁的題目都用不到它們。

**先檢查先備知識。** 下面五題卡住的話，先補起來再往下讀。

:::qa 1. 把 $\frac1{\sqrt x}$ 和 $\frac1{x^3}$ 寫成 $x$ 的次方，再微分。
$\frac1{\sqrt x}=x^{-1/2}$，導數是 $-\frac12x^{-3/2}$。$\frac1{x^3}=x^{-3}$，導數是 $-3x^{-4}$。次方減一，不是加一。這一章要倒著做，更需要熟這個改寫（2.2）。
:::
:::qa 2. $\tan x$ 和 $\sec x$ 的導數是什麼？
$\sec^2x$ 和 $\sec x\tan x$（2.3）。這一章會反過來問：誰的導數是 $\sec^2x$？
:::
:::qa 3. $\frac{d}{dx}\left[(x^2+1)^3\right]$ 等於多少？
$3(x^2+1)^2\cdot2x=6x(x^2+1)^2$。後面的 $2x$ 是連鎖律（2.4）留下來的。4.5 節的代換積分，就是找出這個 $2x$ 然後收回去。
:::
:::qa 4. $\lim_{n\to\infty}\frac{2n^2+3n+1}{6n^2}$ 等於多少？
分子分母同除以 $n^2$，得 $\frac{2+\frac3n+\frac1{n^2}}6\to\frac26=\frac13$（3.5）。求面積的最後一步都是這種極限。
:::
:::qa 5. 如果 $H'(x)=0$ 在整個區間成立，$H$ 是什麼函數？
常數函數。這是均值定理的推論（3.2）。4.1 節的 $+C$ 就是從這裡來的。
:::

## 反導函數與不定積分 {#s41 4.1}

:::why
手機和無人機裡的加速度計只量得到加速度 $a(t)$，控制器要的卻是速度 $v(t)$。兩者的關係是 $v'(t)=a(t)$：已知導數，要找回原來的函數。

假設量到的加速度一直是 $2$ 公尺/秒²。速度可能是 $2t$，也可能是 $2t+5$，因為微分以後常數都不見了。要知道起始速度，答案才會唯一。這一節就在處理這兩件事：怎麼反推，以及那個不見了的常數。
:::

:::video 4.1
:::

### 反導函數

想找一個函數 $F$，使得 $F'(x)=3x^2$。你記得 $\frac{d}{dx}[x^3]=3x^2$，所以 $F(x)=x^3$ 就是一個答案。

:::definition 4.1（反導函數 Antiderivative）
如果在區間 $I$ 的每一點 $x$ 都有 $F'(x)=f(x)$，就說 $F$ 是 $f$ 在 $I$ 上的**一個**反導函數。
:::

講義的中文摘要寫「反導數」，是同一個詞。注意定義說的是「一個」（an antiderivative），不是「那個」。

:::predict 除了 $x^3$，還有誰的導數是 $3x^2$？
$x^3+1$、$x^3-7$、$x^3+\pi$ 都是。常數的導數是 $0$，加上任何常數都不影響導數。還有沒有其他長相的？沒有，下面的定理會說明。
:::

:::theorem 4.1（反導函數表示法 Representation of antiderivatives）
設 $F$ 是 $f$ 在區間 $I$ 上的一個反導函數。$G$ 也是 $f$ 在 $I$ 上的反導函數，**若且唯若**
$$G(x)=F(x)+C\qquad(\text{對 }I\text{ 的所有 }x)$$
其中 $C$ 是常數。
:::

:::proof 兩個方向都要證
**加常數一定可以。** $\frac{d}{dx}[F(x)+C]=F'(x)+0=f(x)$。

**只有這些。** 設 $G'(x)=f(x)$，令 $H(x)=G(x)-F(x)$。那麼
$$H'(x)=G'(x)-F'(x)=f(x)-f(x)=0$$
在整個區間上導數是 $0$ 的函數只有常數（3.2 均值定理的推論），所以 $H(x)=C$，也就是 $G(x)=F(x)+C$。
:::

**「區間」不能少。** 考慮 $f(x)=\frac1{x^2}$，定義域在 $0$ 斷成兩段。下面這個函數的導數處處等於 $\frac1{x^2}$：
$$G(x)=\begin{cases}-\frac1x,&x\lt0\\[2pt]-\frac1x+5,&x\gt0\end{cases}$$
但它和 $-\frac1x$ 的差，左邊是 $0$，右邊是 $5$，不是同一個常數。斷開的兩段各有各的 $C$。

### 不定積分是一整族函數

$f(x)=2x$ 的所有反導函數是 $G(x)=x^2+C$。講義用了四個名稱，指的是同一件事的不同面：

| 名稱 | 在 $x^2+C$ 裡是哪一部分 |
|---|---|
| 積分常數（constant of integration） | $C$ |
| 一般反導函數（general antiderivative） | 整個 $x^2+C$ |
| 微分方程式（differential equation） | $G'(x)=2x$，含有導數的方程式 |
| 通解（general solution） | 微分方程式的所有解，也是 $x^2+C$ |

解 $\frac{dy}{dx}=f(x)$ 時，可以寫成微分形式 $dy=f(x)\,dx$。找出所有解的動作叫**反微分**或**不定積分**（indefinite integration），記作
$$y=\int f(x)\,dx=F(x)+C$$

- $\int$：積分符號。
- $f(x)$：**被積函數**（integrand）。
- $dx$：指明積分變數是 $x$。$\int2t\,dt$ 的變數是 $t$，$\int2t\,dx$ 就要把 $t$ 當常數。
- $F(x)$：$f$ 的一個反導函數。
- $C$：積分常數。

:::widget integration_family 每一條曲線都對，初始條件選出一條
短線是**斜率場**：每一點的短線斜率都是 $f(x)$。直接在圖上點按或拖曳，紅色曲線會通過你點的位置。

1. 上下拖，$C$ 會變，但曲線永遠順著短線走。
2. 看綠色虛線上的切線：不管 $C$ 是多少，同一個 $x$ 的斜率都一樣。
3. 按「套用初始條件」。條件只剩一個 $C$ 符合。
:::

### 基本積分法則

微分和不定積分互為反運算：
$$\int F'(x)\,dx=F(x)+C,\qquad\frac{d}{dx}\left[\int f(x)\,dx\right]=f(x)$$
先微分再積分，會多出 $C$；先積分再微分，剛好回到原來的函數。因此把微分公式從右讀到左，就得到積分公式。

| 微分公式 | 積分公式 |
|---|---|
| $\frac{d}{dx}[C]=0$ | $\int0\,dx=C$ |
| $\frac{d}{dx}[kx]=k$ | $\int k\,dx=kx+C$ |
| $\frac{d}{dx}[kf(x)]=kf'(x)$ | $\int kf(x)\,dx=k\int f(x)\,dx$（$k\ne0$） |
| $\frac{d}{dx}[f(x)\pm g(x)]=f'(x)\pm g'(x)$ | $\int[f(x)\pm g(x)]\,dx=\int f(x)\,dx\pm\int g(x)\,dx$ |
| $\frac{d}{dx}[x^n]=nx^{n-1}$ | $\int x^n\,dx=\frac{x^{n+1}}{n+1}+C$，$n\ne-1$ |
| $\frac{d}{dx}[\sin x]=\cos x$ | $\int\cos x\,dx=\sin x+C$ |
| $\frac{d}{dx}[\cos x]=-\sin x$ | $\int\sin x\,dx=-\cos x+C$ |
| $\frac{d}{dx}[\tan x]=\sec^2x$ | $\int\sec^2x\,dx=\tan x+C$ |
| $\frac{d}{dx}[\sec x]=\sec x\tan x$ | $\int\sec x\tan x\,dx=\sec x+C$ |
| $\frac{d}{dx}[\cot x]=-\csc^2x$ | $\int\csc^2x\,dx=-\cot x+C$ |
| $\frac{d}{dx}[\csc x]=-\csc x\cot x$ | $\int\csc x\cot x\,dx=-\csc x+C$ |

第五列是**冪法則**（Power Rule）：次方**加一**，再**除以新的次方**。$n=-1$ 時分母是 $0$，公式失效，$\int\frac1x\,dx$ 要等第 5 章。

:::warn 負號最容易記反
$\int\sin x\,dx=-\cos x+C$，$\int\cos x\,dx=\sin x+C$。不要背，用微分檢查：$\frac{d}{dx}[-\cos x]=\sin x$，對；$\frac{d}{dx}[\cos x]=-\sin x$，少一個負號。帶「餘」字的 $\cot$、$\csc$ 積出來也都有負號。
:::

:::warn 乘積和商不能分開積
只有常數倍和加減可以拆。$\int x\cdot x\,dx=\frac{x^3}3+C$，但 $\int x\,dx\cdot\int x\,dx$ 會得到 $\frac{x^2}2\cdot\frac{x^2}2=\frac{x^4}4$ 這種四次式，完全不同。先把乘積展開或把商拆開，再逐項積分。
:::

:::strategy 不定積分的四個動作
1. **原式**（original integral）：看有沒有直接的公式。
2. **改寫**（rewrite）：根號、分母改成次方；乘積展開；三角式化成表上有的形式。
3. **積分**（integrate）：逐項套公式，加 $C$。
4. **化簡**（simplify），再微分檢查。
:::

### 講義例題

:::example ch4/4.1/1 解微分方程式
求微分方程式 $\frac{dy}{dx}=2$ 的通解。

== 步驟
- $\frac{dy}{dx}=2$ :: 題目問：誰的導數是 $2$？
- $dy=2\,dx$ :: 寫成微分形式，右邊只剩 $x$。
- $y=\int2\,dx$ :: 兩邊取不定積分。
- $y=2x+C$ :: 用 $\int k\,dx=kx+C$，$k=2$。「通解」表示 $C$ 要留著。

== 圖形
<figure data-fig="lines" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 360 280" role="img" aria-label="y = 2x + C，C = −1、0、2" style="width:100%;max-width:400px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M26.0 171.7H334.0M180.0 254.0V26.0" stroke="#77716a" fill="none"/><path d="M131.9 250.8L229.7 154.2L327.6 57.7" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M99.8 250.8L210.5 141.6L321.2 32.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M35.6 250.8L146.3 141.6L257.0 32.3" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M51.7 171.7v4" stroke="#77716a"/><text x="52" y="189" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−2</text><path d="M115.8 171.7v4" stroke="#77716a"/><text x="116" y="189" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><path d="M244.2 171.7v4" stroke="#77716a"/><text x="244" y="189" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M308.3 171.7v4" stroke="#77716a"/><text x="308" y="189" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="174" y="112" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="174" y="49" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="237" y="42" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">C = 2</text><text x="261" y="74" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">C = 0</text><text x="297" y="102" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">C = −1</text><text x="348" y="166" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="187" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">y = 2x + C，C = −1、0、2</div></div></div></figure>

$C$ 改變時，直線上下平移，斜率不變。這就是講義圖 1 的三條線。過平面上任何一點，剛好有一條。

== 驗算與錯法
**驗算。** $\frac{d}{dx}[2x+C]=2+0=2$，符合方程式。

**常見錯法。** 只寫 $y=2x$。它是一個解，不是通解。$y=2x-1$ 也滿足 $\frac{dy}{dx}=2$，漏掉 $C$ 就漏掉了無限多個解。
:::

:::example ch4/4.1/2 套用基本積分法則
描述 $3x$ 的所有反導函數。

== 步驟
- $\int3x\,dx=3\int x\,dx$ :: 常數倍可以提到積分號外面。
- $=3\int x^1\,dx$ :: 把 $x$ 寫成 $x^1$，認出 $n=1$。
- $=3\left(\frac{x^2}2+C_1\right)$ :: 冪法則：次方變成 $2$，除以 $2$。
- $=\frac32x^2+3C_1$ :: 乘開。
- $=\frac32x^2+C$ :: $C_1$ 是任意常數，$3C_1$ 也是任意常數，重新命名為 $C$。

== C 為什麼可以合併
$C_1$ 走遍所有實數時，$3C_1$ 也走遍所有實數。所以 $\{3C_1\}$ 和 $\{C\}$ 是同一批數，沒有必要留著 $3$。

同樣地，兩項相加會出現 $C_1+C_2$，也合成一個 $C$。以後中間步驟都不寫 $C_1$，**最後補一個 $C$** 就好。

== 驗算與錯法
**驗算。** $\frac{d}{dx}\left[\frac32x^2+C\right]=\frac32\cdot2x=3x$。

**常見錯法一。** 寫 $3x^2+C$，忘了除以新的次方。微分得 $6x$，是原來的兩倍。

**常見錯法二。** 把 $x$ 也提出去：$x\int3\,dx=3x^2+Cx$。只有**常數**可以提出積分號，含積分變數的東西不行。
:::

:::example ch4/4.1/3 積分前先改寫
計算：(a) $\int\frac1{x^3}\,dx$　(b) $\int\sqrt x\,dx$　(c) $\int2\sin x\,dx$

== 步驟
**a.**

- $\int\frac1{x^3}\,dx=\int x^{-3}\,dx$ :: 改寫成次方才能用冪法則。
- $=\frac{x^{-3+1}}{-3+1}+C=\frac{x^{-2}}{-2}+C$ :: $n=-3$。加一是 $-2$，不是 $-4$。
- $=-\frac1{2x^2}+C$ :: 化簡，負次方寫回分母。

**b.**

- $\int\sqrt x\,dx=\int x^{1/2}\,dx$ :: 平方根是 $\frac12$ 次方。
- $=\frac{x^{3/2}}{3/2}+C$ :: $\frac12+1=\frac32$。
- $=\frac23x^{3/2}+C$ :: 除以 $\frac32$ 等於乘 $\frac23$。

**c.**

- $\int2\sin x\,dx=2\int\sin x\,dx$ :: 提出常數 $2$。
- $=2(-\cos x)+C$ :: $\sin x$ 的反導函數是 $-\cos x$。
- $=-2\cos x+C$ :: 整理。

== 四欄對照
講義把這題排成表格，每題都照同樣的四個動作：

| 原式 | 改寫 | 積分 | 化簡 |
|---|---|---|---|
| $\int\frac1{x^3}\,dx$ | $\int x^{-3}\,dx$ | $\frac{x^{-2}}{-2}+C$ | $-\frac1{2x^2}+C$ |
| $\int\sqrt x\,dx$ | $\int x^{1/2}\,dx$ | $\frac{x^{3/2}}{3/2}+C$ | $\frac23x^{3/2}+C$ |
| $\int2\sin x\,dx$ | $2\int\sin x\,dx$ | $2(-\cos x)+C$ | $-2\cos x+C$ |

== 驗算與錯法
**驗算。** 逐題微分回去：

- a：$\frac{d}{dx}\left[-\frac12x^{-2}\right]=-\frac12(-2)x^{-3}=\frac1{x^3}$。
- b：$\frac{d}{dx}\left[\frac23x^{3/2}\right]=\frac23\cdot\frac32x^{1/2}=\sqrt x$。
- c：$\frac{d}{dx}[-2\cos x]=-2(-\sin x)=2\sin x$。

**常見錯法一。** a 寫成 $\frac1{\frac{x^4}4}=\frac4{x^4}$，只對分母積分。積分沒有這種「分母法則」。

**常見錯法二。** a 把 $-3$「加一」算成 $-4$。負數加一是往 $0$ 靠近。
:::

:::example ch4/4.1/4 多項式
計算：(a) $\int dx$　(b) $\int(x+2)\,dx$　(c) $\int(3x^4-5x^2+x)\,dx$

== 步驟
**a.**

- $\int dx=\int1\,dx$ :: 沒寫被積函數，就是 $1$。
- $=x+C$ :: $\int k\,dx=kx+C$，$k=1$。

**b.**

- $\int(x+2)\,dx=\int x\,dx+\int2\,dx$ :: 和的積分等於積分的和。
- $=\frac{x^2}2+2x+C$ :: 第一項用冪法則，第二項用常數。兩個積分常數合成一個 $C$。

**c.**

- $\int(3x^4-5x^2+x)\,dx$ $=3\int x^4\,dx-5\int x^2\,dx+\int x\,dx$ :: 逐項拆開，常數倍提出來。
- $=3\cdot\frac{x^5}5-5\cdot\frac{x^3}3+\frac{x^2}2+C$ :: 三項都用冪法則。
- $=\frac35x^5-\frac53x^3+\frac12x^2+C$ :: 整理係數。

== 次方怎麼變
每一項的次方加一，所以 $n$ 次多項式積分後是 $n+1$ 次。c 從四次變五次。係數除以**新**次方：$3\div5$、$-5\div3$、$1\div2$。做完先檢查這兩件事，再微分確認。

== 驗算與錯法
**驗算。**

- a：$\frac{d}{dx}[x]=1$。
- b：$\frac{d}{dx}\left[\frac{x^2}2+2x\right]=x+2$。
- c：$\frac35\cdot5x^4-\frac53\cdot3x^2+\frac12\cdot2x=3x^4-5x^2+x$。

**常見錯法。** b 的常數項 $2$ 積成 $\frac{2^2}2=2$。$2$ 不是變數，冪法則對它不適用。$\int2\,dx=2x+C$。
:::

:::example ch4/4.1/5 把分式拆成兩項
計算 $\int\frac{x+1}{\sqrt x}\,dx$。

== 步驟
- $\frac{x+1}{\sqrt x}=\frac x{\sqrt x}+\frac1{\sqrt x}$ :: 分母只有一項，分子可以拆開各除一次。
- $=x^{1/2}+x^{-1/2}$ :: $x^{1-\frac12}=x^{1/2}$，$\frac1{x^{1/2}}=x^{-1/2}$。
- $\int\left(x^{1/2}+x^{-1/2}\right)dx$ $=\frac{x^{3/2}}{3/2}+\frac{x^{1/2}}{1/2}+C$ :: 兩項各用冪法則：$\frac12+1=\frac32$，$-\frac12+1=\frac12$。
- $=\frac23x^{3/2}+2x^{1/2}+C$ :: 除以分數等於乘倒數。
- $=\frac23\sqrt x\,(x+3)+C$ :: 提出 $\frac23x^{1/2}$，這一步可寫可不寫。

== 為什麼要拆
基本公式裡沒有「商的積分」。這裡的辦法是把商改寫成加減。分母是單獨一項 $\sqrt x$ 時，把分子每一項分別除以它就好；如果分母是 $x+1$ 這種兩項的式子，就不能這樣逐項除，要用後面的方法（長除法或代換）。

== 驗算與錯法
**驗算。** $\frac{d}{dx}\left[\frac23x^{3/2}+2x^{1/2}\right]=x^{1/2}+x^{-1/2}=\frac x{\sqrt x}+\frac1{\sqrt x}=\frac{x+1}{\sqrt x}$。

**常見錯法。** 分子分母各自積分：
$$\frac{\int(x+1)\,dx}{\int\sqrt x\,dx}=\frac{\frac12x^2+x}{\frac23x^{3/2}}$$
代 $x=1$ 附近微分看看：這個式子化簡是 $\frac34x^{1/2}+\frac32x^{-1/2}$，在 $x=1$ 的導數是 $\frac38-\frac34=-\frac38$，但被積函數在 $x=1$ 是 $2$。
:::

:::example ch4/4.1/6 改寫成三角公式
計算 $\int\frac{\sin x}{\cos^2x}\,dx$。

== 步驟
- $\frac{\sin x}{\cos^2x}=\frac1{\cos x}\cdot\frac{\sin x}{\cos x}$ :: 把 $\cos^2x$ 拆成兩個 $\cos x$，各配一個。
- $=\sec x\tan x$ :: 用 $\sec x$、$\tan x$ 的定義。這是表上有的形式。
- $\int\sec x\tan x\,dx=\sec x+C$ :: 因為 $\frac{d}{dx}[\sec x]=\sec x\tan x$。

== 另一種看法
學完 4.5 節的代換，可以再做一次。令 $u=\cos x$，$du=-\sin x\,dx$：
$$\int\frac{\sin x}{\cos^2x}\,dx=-\int u^{-2}\,du=\frac1u+C=\frac1{\cos x}+C$$
$\frac1{\cos x}$ 就是 $\sec x$，兩種做法答案相同。

== 驗算與錯法
**驗算。** 用商法則微分 $\frac1{\cos x}$：$\frac{0\cdot\cos x-1\cdot(-\sin x)}{\cos^2x}=\frac{\sin x}{\cos^2x}$。

**常見錯法。** 分子積成 $-\cos x$，分母積成 $\frac{\cos^3x}3$，再相除。商不能分開積；而且 $\cos^2x$ 的反導函數也不是 $\frac{\cos^3x}3$，因為微分後會多出 $-\sin x$。
:::

:::example ee4/4.1/7 四題改寫練習 [fold]
計算：(a) $\int\frac2{\sqrt x}\,dx$　(b) $\int(t^2+1)^2\,dt$　(c) $\int\frac{x^3+3}{x^2}\,dx$　(d) $\int\sqrt[3]x\,(x-4)\,dx$

== 步驟
**a.**

- $\int\frac2{\sqrt x}\,dx=2\int x^{-1/2}\,dx$ :: 提出 $2$，根號改成次方。
- $=2\cdot\frac{x^{1/2}}{1/2}+C$ :: $-\frac12+1=\frac12$。
- $=4x^{1/2}+C$ :: $2\div\frac12=4$。

**b.**

- $(t^2+1)^2=t^4+2t^2+1$ :: 先展開。積分變數是 $t$，做法相同。
- $\int(t^4+2t^2+1)\,dt$ $=\frac{t^5}5+\frac{2t^3}3+t+C$ :: 逐項積分。

**c.**

- $\frac{x^3+3}{x^2}=x+3x^{-2}$ :: 分母只有一項，拆開。
- $\int(x+3x^{-2})\,dx=\frac{x^2}2+3\cdot\frac{x^{-1}}{-1}+C$ :: 冪法則，$-2+1=-1$。
- $=\frac12x^2-\frac3x+C$ :: 化簡。

**d.**

- $\sqrt[3]x\,(x-4)=x^{4/3}-4x^{1/3}$ :: 乘進去，$\frac13+1=\frac43$。
- $\int\left(x^{4/3}-4x^{1/3}\right)dx$ $=\frac{x^{7/3}}{7/3}-4\cdot\frac{x^{4/3}}{4/3}+C$ :: 逐項用冪法則。
- $=\frac37x^{7/3}-3x^{4/3}+C$ :: $4\cdot\frac34=3$。

== 四種改寫
| 題 | 看到什麼 | 怎麼改寫 |
|---|---|---|
| a | 分母有根號 | 負的分數次方 |
| b | 括號的平方 | 展開 |
| c | 分母是單項 | 拆成兩項 |
| d | 乘積 | 分配律乘開 |

四種都把式子變成「次方的加減」。

== 驗算與錯法
**驗算。**

- a：$4\cdot\frac12x^{-1/2}=\frac2{\sqrt x}$。
- b：$t^4+2t^2+1=(t^2+1)^2$。
- c：$x+\frac3{x^2}=\frac{x^3+3}{x^2}$。
- d：$\frac37\cdot\frac73x^{4/3}-3\cdot\frac43x^{1/3}=x^{4/3}-4x^{1/3}$。

**常見錯法。** b 直接寫 $\frac{(t^2+1)^3}3+C$。微分它會多一個 $2t$：$(t^2+1)^2\cdot2t$。內層不是單純的 $t$，冪法則不能這樣套，見 4.5 節。
:::

### 初始條件選出一條曲線

通解是一整族曲線。給定一個點，就能決定 $C$。這個額外的條件叫**初始條件**（initial condition），決定出來的那一條叫**特解**（particular solution）。

:::example ee4/4.1/8 由初始條件決定 C
求 $F'(x)=\frac1{x^2}$（$x\gt0$）的通解，再求滿足 $F(1)=0$ 的特解。

== 步驟
- $F(x)=\int\frac1{x^2}\,dx=\int x^{-2}\,dx$ :: 已知導數，取不定積分，並改寫成次方。
- $=\frac{x^{-1}}{-1}+C$ :: 冪法則，$n=-2$。
- $F(x)=-\frac1x+C,\quad x\gt0$ :: 這是通解。
- $F(1)=-\frac11+C=0$ :: 把 $x=1$、$F=0$ 代入通解。
- $C=1$ :: 解出常數。
- $F(x)=-\frac1x+1,\quad x\gt0$ :: 這是特解。

== 圖形
<figure data-fig="recip" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 380 330" role="img" aria-label="F(x) = −1/x + C，紅色是通過 (1, 0) 的特解" style="width:100%;max-width:420px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M26.0 183.8H354.0M48.5 304.0V26.0" stroke="#77716a" fill="none"/><path d="M91.3 300.2L94.4 294.8L97.6 290.1L100.8 285.9L103.9 282.2L107.1 278.9L110.3 276.0L113.5 273.3L116.6 270.9L119.8 268.7L123.0 266.7L126.1 264.8L129.3 263.1L132.5 261.5L135.7 260.1L138.8 258.7L142.0 257.4L145.2 256.3L148.4 255.1L151.5 254.1L154.7 253.1L157.9 252.2L161.0 251.3L164.2 250.5L167.4 249.7L170.6 249.0L173.7 248.3L176.9 247.6L180.1 247.0L183.2 246.4L186.4 245.8L189.6 245.3L192.8 244.7L195.9 244.2L199.1 243.8L202.3 243.3L205.4 242.9L208.6 242.4L211.8 242.0L215.0 241.6L218.1 241.2L221.3 240.9L224.5 240.5L227.7 240.2L230.8 239.9L234.0 239.5L237.2 239.2L240.3 238.9L243.5 238.7L246.7 238.4L249.9 238.1L253.0 237.9L256.2 237.6L259.4 237.4L262.5 237.1L265.7 236.9L268.9 236.7L272.1 236.4L275.2 236.2L278.4 236.0L281.6 235.8L284.7 235.6L287.9 235.4L291.1 235.3L294.3 235.1L297.4 234.9L300.6 234.7L303.8 234.6L307.0 234.4L310.1 234.3L313.3 234.1L316.5 233.9L319.6 233.8L322.8 233.7L326.0 233.5L329.2 233.4L332.3 233.2L335.5 233.1L338.7 233.0L341.8 232.9L345.0 232.7" stroke="#9aa3b5" stroke-width="2.4" fill="none"/><path d="M77.5 300.2L80.8 288.2L84.1 278.4L87.5 270.3L90.8 263.5L94.2 257.6L97.5 252.6L100.9 248.2L104.2 244.3L107.6 240.9L110.9 237.9L114.2 235.1L117.6 232.6L120.9 230.4L124.3 228.3L127.6 226.4L131.0 224.7L134.3 223.1L137.7 221.6L141.0 220.3L144.3 219.0L147.7 217.8L151.0 216.7L154.4 215.7L157.7 214.7L161.1 213.8L164.4 212.9L167.8 212.1L171.1 211.3L174.4 210.6L177.8 209.9L181.1 209.2L184.5 208.6L187.8 208.0L191.2 207.4L194.5 206.9L197.9 206.4L201.2 205.9L204.5 205.4L207.9 205.0L211.2 204.5L214.6 204.1L217.9 203.7L221.3 203.3L224.6 202.9L228.0 202.6L231.3 202.2L234.6 201.9L238.0 201.6L241.3 201.3L244.7 201.0L248.0 200.7L251.4 200.4L254.7 200.2L258.1 199.9L261.4 199.6L264.7 199.4L268.1 199.2L271.4 198.9L274.8 198.7L278.1 198.5L281.5 198.3L284.8 198.1L288.2 197.9L291.5 197.7L294.8 197.5L298.2 197.3L301.5 197.1L304.9 196.9L308.2 196.8L311.6 196.6L314.9 196.5L318.3 196.3L321.6 196.1L324.9 196.0L328.3 195.8L331.6 195.7L335.0 195.6L338.3 195.4L341.7 195.3L345.0 195.2" stroke="#9aa3b5" stroke-width="2.4" fill="none"/><path d="M66.1 300.2L69.6 268.6L73.1 245.9L76.5 228.9L80.0 215.6L83.5 205.0L87.0 196.2L90.5 189.0L94.0 182.8L97.5 177.5L101.0 173.0L104.4 169.0L107.9 165.4L111.4 162.3L114.9 159.5L118.4 156.9L121.9 154.6L125.4 152.6L128.8 150.6L132.3 148.9L135.8 147.3L139.3 145.8L142.8 144.4L146.3 143.2L149.8 142.0L153.3 140.9L156.7 139.8L160.2 138.9L163.7 137.9L167.2 137.1L170.7 136.3L174.2 135.5L177.7 134.8L181.1 134.1L184.6 133.4L188.1 132.8L191.6 132.2L195.1 131.7L198.6 131.1L202.1 130.6L205.5 130.1L209.0 129.7L212.5 129.2L216.0 128.8L219.5 128.4L223.0 128.0L226.5 127.6L230.0 127.2L233.4 126.9L236.9 126.6L240.4 126.2L243.9 125.9L247.4 125.6L250.9 125.3L254.4 125.0L257.8 124.8L261.3 124.5L264.8 124.3L268.3 124.0L271.8 123.8L275.3 123.5L278.8 123.3L282.3 123.1L285.7 122.9L289.2 122.7L292.7 122.5L296.2 122.3L299.7 122.1L303.2 121.9L306.7 121.7L310.1 121.5L313.6 121.4L317.1 121.2L320.6 121.1L324.1 120.9L327.6 120.7L331.1 120.6L334.6 120.4L338.0 120.3L341.5 120.2L345.0 120.0" stroke="#9aa3b5" stroke-width="2.4" fill="none"/><path d="M63.2 300.2L66.7 256.0L70.2 226.1L73.8 204.5L77.3 188.2L80.8 175.5L84.3 165.2L87.9 156.8L91.4 149.7L94.9 143.8L98.4 138.7L101.9 134.2L105.5 130.3L109.0 126.9L112.5 123.8L116.0 121.0L119.6 118.6L123.1 116.3L126.6 114.3L130.1 112.4L133.7 110.7L137.2 109.1L140.7 107.7L144.2 106.3L147.7 105.1L151.3 103.9L154.8 102.8L158.3 101.8L161.8 100.9L165.4 100.0L168.9 99.1L172.4 98.3L175.9 97.6L179.4 96.9L183.0 96.2L186.5 95.5L190.0 94.9L193.5 94.4L197.1 93.8L200.6 93.3L204.1 92.8L207.6 92.3L211.2 91.8L214.7 91.4L218.2 91.0L221.7 90.6L225.2 90.2L228.8 89.8L232.3 89.4L235.8 89.1L239.3 88.8L242.9 88.4L246.4 88.1L249.9 87.8L253.4 87.6L256.9 87.3L260.5 87.0L264.0 86.7L267.5 86.5L271.0 86.2L274.6 86.0L278.1 85.8L281.6 85.6L285.1 85.3L288.7 85.1L292.2 84.9L295.7 84.7L299.2 84.5L302.7 84.4L306.3 84.2L309.8 84.0L313.3 83.8L316.8 83.7L320.4 83.5L323.9 83.3L327.4 83.2L330.9 83.0L334.4 82.9L338.0 82.7L341.5 82.6L345.0 82.5" stroke="#9aa3b5" stroke-width="2.4" fill="none"/><path d="M61.1 300.2L64.7 241.8L68.2 204.4L71.8 178.4L75.3 159.2L78.9 144.6L82.4 133.0L86.0 123.5L89.5 115.8L93.1 109.2L96.6 103.6L100.2 98.8L103.7 94.6L107.3 90.9L110.8 87.7L114.4 84.8L117.9 82.1L121.4 79.8L125.0 77.6L128.5 75.7L132.1 73.9L135.6 72.2L139.2 70.7L142.7 69.3L146.3 68.0L149.8 66.8L153.4 65.7L156.9 64.6L160.5 63.7L164.0 62.7L167.6 61.9L171.1 61.0L174.7 60.3L178.2 59.5L181.8 58.8L185.3 58.2L188.9 57.6L192.4 57.0L196.0 56.4L199.5 55.9L203.1 55.3L206.6 54.9L210.2 54.4L213.7 53.9L217.3 53.5L220.8 53.1L224.4 52.7L227.9 52.3L231.5 52.0L235.0 51.6L238.6 51.3L242.1 50.9L245.7 50.6L249.2 50.3L252.7 50.0L256.3 49.8L259.8 49.5L263.4 49.2L266.9 49.0L270.5 48.7L274.0 48.5L277.6 48.2L281.1 48.0L284.7 47.8L288.2 47.6L291.8 47.4L295.3 47.2L298.9 47.0L302.4 46.8L306.0 46.6L309.5 46.4L313.1 46.3L316.6 46.1L320.2 45.9L323.7 45.8L327.3 45.6L330.8 45.5L334.4 45.3L337.9 45.2L341.5 45.0L345.0 44.9" stroke="#9aa3b5" stroke-width="2.4" fill="none"/><path d="M70.4 300.2L73.8 279.4L77.2 263.5L80.7 251.0L84.1 240.9L87.5 232.6L91.0 225.6L94.4 219.7L97.8 214.6L101.3 210.1L104.7 206.2L108.1 202.8L111.6 199.7L115.0 196.9L118.4 194.5L121.9 192.2L125.3 190.1L128.7 188.3L132.2 186.5L135.6 185.0L139.0 183.5L142.5 182.1L145.9 180.9L149.3 179.7L152.8 178.6L156.2 177.6L159.6 176.6L163.1 175.7L166.5 174.8L169.9 174.0L173.4 173.2L176.8 172.5L180.2 171.8L183.7 171.2L187.1 170.6L190.5 170.0L194.0 169.4L197.4 168.9L200.8 168.4L204.3 167.9L207.7 167.4L211.1 167.0L214.6 166.5L218.0 166.1L221.4 165.7L224.9 165.4L228.3 165.0L231.7 164.6L235.2 164.3L238.6 164.0L242.0 163.7L245.5 163.4L248.9 163.1L252.3 162.8L255.8 162.5L259.2 162.2L262.6 162.0L266.1 161.7L269.5 161.5L272.9 161.3L276.4 161.0L279.8 160.8L283.2 160.6L286.7 160.4L290.1 160.2L293.5 160.0L297.0 159.8L300.4 159.6L303.8 159.4L307.3 159.3L310.7 159.1L314.1 158.9L317.6 158.8L321.0 158.6L324.4 158.5L327.8 158.3L331.3 158.2L334.7 158.0L338.1 157.9L341.6 157.7L345.0 157.6" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M228.2 183.8v4" stroke="#77716a"/><text x="228" y="201" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><circle cx="138.3" cy="183.8" r="4" fill="#c0392b"/><text x="345" y="153" font-size="12" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">C = 1</text><text x="345" y="115" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">C = 2</text><text x="345" y="77" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">C = 3</text><text x="345" y="40" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">C = 4</text><text x="345" y="248" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">C = −1</text><text x="345" y="210" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">C = 0</text><text x="146" y="202" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(1, 0)</text><text x="368" y="178" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="55" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">F(x) = −1/x + C，紅色是通過 (1, 0) 的特解</div></div></div></figure>

每一條都是 $-\frac1x$ 上下平移。$(1,0)$ 只落在 $C=1$ 那一條上。題目限定 $x\gt0$，因為 $x=0$ 沒有定義，左右兩段的 $C$ 互不相干。

== 驗算與錯法
**驗算。** 兩個條件都要查：$F'(x)=\frac1{x^2}$，對；$F(1)=-1+1=0$，對。

**常見錯法。** 先把 $C$ 丟掉，發現 $F(1)=-1\ne0$，就說無解。$C$ 就是用來配合初始條件的。
:::

:::quiz 4.1 觀念
$\int2x\,dx$ 的答案是什麼？
- [ ] 一個數 :: 定積分 $\int_a^b2x\,dx$ 才是數。這裡沒有上下限。
- [ ] 一個函數 $x^2$ :: $x^2$ 是其中一個，$x^2+3$ 也是。漏了 $+C$。
- [x] 一族函數 $x^2+C$ :: 對。每個 $C$ 對應一條曲線，在同一個 $x$ 斜率都是 $2x$。
:::

:::quiz 4.1 計算
$\int\frac1{x^4}\,dx=$？
- [x] $-\frac1{3x^3}+C$ :: 對。$x^{-4}$ 積成 $\frac{x^{-3}}{-3}$。
- [ ] $\frac5{x^5}+C$ :: 對分母套冪法則。先改寫成 $x^{-4}$。
- [ ] $-\frac4{x^5}+C$ :: 這是微分 $x^{-4}$ 的結果，方向反了。
- [ ] $-\frac1{5x^5}+C$ :: $-4+1=-3$，不是 $-5$。
:::

:::quiz 4.1 計算
哪一個**不是** $\int\sin x\cos x\,dx$ 的正確答案？先不要積，微分選項就好。
- [ ] $\frac12\sin^2x+C$ :: 微分得 $\frac12\cdot2\sin x\cos x$，正確。
- [ ] $-\frac12\cos^2x+C$ :: 微分得 $-\frac12\cdot2\cos x(-\sin x)=\sin x\cos x$，正確。它和上一個只差常數 $\frac12$。
- [ ] $-\frac14\cos2x+C$ :: 微分得 $\frac12\sin2x=\sin x\cos x$，正確。
- [x] $-\sin x\cos x+C$ :: 對，這個是錯的。微分得 $\sin^2x-\cos^2x$。它是把 $\sin x$ 和 $\cos x$ 分開積再相乘的結果。
:::

:::quiz 4.1 應用
物體的速度 $v(t)=6t$，$t=1$ 時位置 $s=5$。$s(t)$ 是？
- [ ] $3t^2$ :: 沒用到 $s(1)=5$。這個函數在 $t=1$ 是 $3$。
- [x] $3t^2+2$ :: 對。$s=3t^2+C$，$3+C=5$，$C=2$。
- [ ] $3t^2+5$ :: 直接把 $5$ 當成 $C$。那是 $s(0)=5$ 的情形，這裡給的是 $t=1$。
:::

## 面積 {#s42 4.2}

:::why
拉長一根彈簧，拉力 $F$ 隨位移 $x$ 增加。力固定時，功等於力乘位移，也就是「力—位移圖」上長方形的面積。力一直在變的時候，功還是圖形下的面積，只是這塊面積的上緣不再是水平線。

彈簧的圖是三角形，還有公式。壓縮氣體、壓扁鋁罐時，圖是曲線，沒有公式可查。這一節用最笨也最可靠的方法：切成很多細長方形，加起來，再讓長方形無限變細。
:::

:::video 4.2
:::

### 和符號

幾百個長方形相加，要有簡短的寫法。

:::definition 4.2（和符號 Sigma notation）
$n$ 項 $a_1,a_2,\dots,a_n$ 的和寫成
$$\sum_{i=1}^na_i=a_1+a_2+a_3+\cdots+a_n$$
$i$ 是和的序號（index of summation），$a_i$ 是第 $i$ 項，$n$ 和 $1$ 分別是和的上界與下界。
:::

把 $\sum$ 想成迴圈：$i$ 從下界開始，每次加 $1$，走到上界為止，每一步把 $a_i$ 加進總和。

- 序號用什麼字母都可以：$\sum_{i=1}^3i^2=\sum_{k=1}^3k^2=14$。
- 下界不一定是 $1$。
- 上界 $n$ 在求和的過程中是**固定的數**，$i$ 才會變。

:::example ch4/4.2/1 讀懂和符號
把六個和寫開：(a) $\sum_{i=1}^6i$　(b) $\sum_{i=0}^5(i+1)$　(c) $\sum_{j=3}^7j^2$　(d) $\sum_{j=1}^5\frac1{\sqrt j}$　(e) $\sum_{k=1}^n\frac1n(k^2+1)$　(f) $\sum_{i=1}^nf(x_i)\Delta x$

== 步驟
- a. $1+2+3+4+5+6=21$ :: $i$ 從 $1$ 走到 $6$，每一項就是 $i$ 自己。
- b. $(0+1)+(1+1)+\cdots+(5+1)$ $=1+2+\cdots+6=21$ :: $i$ 從 $0$ 開始。六項和 a 完全相同，只是編號移了一格。
- c. $3^2+4^2+5^2+6^2+7^2=135$ :: 序號是 $j$，從 $3$ 開始，共 $7-3+1=5$ 項。
- d. $\frac1{\sqrt1}+\frac1{\sqrt2}+\frac1{\sqrt3}+\frac1{\sqrt4}+\frac1{\sqrt5}\approx3.2317$ :: 把 $j=1,\dots,5$ 依序代入。
- e. $\frac1n(1^2+1)+\frac1n(2^2+1)+\cdots+\frac1n(n^2+1)$ :: 變的是 $k$。每一項前面的 $\frac1n$ 都一樣，因為 $n$ 固定。
- f. $f(x_1)\Delta x+f(x_2)\Delta x+\cdots+f(x_n)\Delta x$ :: 每一項是「高 $f(x_i)$ 乘寬 $\Delta x$」，也就是一個長方形的面積。這一節的主角。

== 為什麼 f 是主角
$\Delta x$ 沒有下標，表示每個長方形一樣寬，可以提出來：$\Delta x\sum_{i=1}^nf(x_i)$。意思是先把所有高度加起來，再乘共同的寬度。

== 驗算與錯法
**驗算。** c：$9+16+25+36+49=135$。d：$1+0.7071+0.5774+0.5+0.4472=3.2317$。

**常見錯法一。** c 數成 $7-3=4$ 項。頭尾都要算，項數是「上界 $-$ 下界 $+1$」。

**常見錯法二。** e 把 $\frac1n$ 寫成 $\frac1k$，一起跟著變。只有序號會變。
:::

:::note 和的兩條性質
$$\sum_{i=1}^nka_i=k\sum_{i=1}^na_i,\qquad\sum_{i=1}^n(a_i\pm b_i)=\sum_{i=1}^na_i\pm\sum_{i=1}^nb_i$$
第一條是分配律，$k$ 必須和 $i$ 無關。第二條是重新排列加法的順序。**乘積不能拆**：$\sum a_ib_i$ 一般不等於 $\left(\sum a_i\right)\left(\sum b_i\right)$。例如 $1\cdot1+2\cdot2=5$，$(1+2)(1+2)=9$。
:::

:::theorem 4.2（和公式 Summation formulas）
1. $\sum_{i=1}^nc=cn$，$c$ 是常數
2. $\sum_{i=1}^ni=\frac{n(n+1)}2$
3. $\sum_{i=1}^ni^2=\frac{n(n+1)(2n+1)}6$
4. $\sum_{i=1}^ni^3=\left(\sum_{i=1}^ni\right)^2=\frac{n^2(n+1)^2}4$
:::

這些公式的用途是把 $n$ 項的和變成一個 $n$ 的式子，才能取極限。套用時下界要是 $1$。

:::proof 公式 2 和 3 怎麼來的
**公式 2。** 正著寫一次，倒著寫一次，上下相加：
$$\begin{array}{rccccc}S=&1&+&2&+\cdots+&n\\S=&n&+&(n-1)&+\cdots+&1\end{array}$$
每一直行都是 $n+1$，共 $n$ 行，所以 $2S=n(n+1)$。

**公式 3。** 從恆等式 $(i+1)^3-i^3=3i^2+3i+1$ 出發，把 $i=1$ 到 $n$ 全部加起來。左邊前後相消，只剩頭尾：
$$(n+1)^3-1=3\sum i^2+3\cdot\frac{n(n+1)}2+n$$
解出 $\sum i^2$：
$$\begin{aligned}3\sum i^2&=(n+1)^3-(n+1)-\frac{3n(n+1)}2\\&=(n+1)\cdot\frac{2(n+1)^2-2-3n}2\\&=\frac{(n+1)(2n^2+n)}2=\frac{n(n+1)(2n+1)}2\end{aligned}$$
除以 $3$ 就是公式 3。公式 4 用 $(i+1)^4-i^4$ 做一樣的事。
:::

:::supp 更高次方：冪次和的遞迴公式
令 $S_k=\sum_{i=1}^ni^k$，$S_0=n$。用上面同樣的消去法，從 $(i+1)^{k+1}-i^{k+1}$ 得到
$$S_k=\frac1{k+1}\left[(n+1)^{k+1}-1-\binom{k+1}2S_{k-1}-\cdots-\binom{k+1}{k+1}S_0\right]$$
代 $k=1$：$S_1=\frac12\left[(n+1)^2-1-S_0\right]$ $=\frac12(n^2+n)$，就是公式 2。

$n$ 很大時，最大的一項是 $S_k\approx\frac{n^{k+1}}{k+1}$。這個 $\frac1{k+1}$ 和冪法則的 $\frac{x^{k+1}}{k+1}$ 是同一個來源。
:::

:::example ch4/4.2/2 算出和，看 n 變大會怎樣
求 $\sum_{i=1}^n\frac{i+1}{n^2}$ 在 $n=10,\ 100,\ 1000,\ 10000$ 的值。

== 步驟
- $\sum_{i=1}^n\frac{i+1}{n^2}=\frac1{n^2}\sum_{i=1}^n(i+1)$ :: $n$ 對這個和來說是常數，$\frac1{n^2}$ 可以提出來。
- $=\frac1{n^2}\left(\sum_{i=1}^ni+\sum_{i=1}^n1\right)$ :: 和可以拆開。
- $=\frac1{n^2}\left[\frac{n(n+1)}2+n\right]$ :: 公式 2 和公式 1（$c=1$）。
- $=\frac1{n^2}\cdot\frac{n^2+3n}2$ :: 通分：$\frac{n^2+n+2n}2$。
- $=\frac{n+3}{2n}$ :: 約掉一個 $n$。
- $n=10$：$\frac{13}{20}=0.65$；$n=100$：$\frac{103}{200}=0.515$ :: 代入化簡後的式子。
- $n=1000$：$0.5015$；$n=10000$：$0.50015$ :: 同樣代入 $\frac{1003}{2000}$ 和 $\frac{10003}{20000}$。

== 極限
| $n$ | $10$ | $100$ | $1000$ | $10000$ |
|---|---|---|---|---|
| $\frac{n+3}{2n}$ | $0.65000$ | $0.51500$ | $0.50150$ | $0.50015$ |

$\frac{n+3}{2n}=\frac12+\frac3{2n}\to\frac12$。每一項都趨近 $0$，但項數同時變多，加起來仍靠近 $\frac12$。後面求面積時，看到的都是這種現象。

== 驗算與錯法
**驗算。** 取 $n=2$ 直接加：$\frac24+\frac34=\frac54$。公式：$\frac{2+3}{4}=\frac54$，相同。

**常見錯法。** 說「每一項趨近 $0$，所以和趨近 $0$」。$10000$ 個很小的數加起來不一定小。
:::

### 面積從長方形開始

長方形的面積是底乘高，這是**定義**。由它可以推出三角形：取最長的邊當底，把三角形放進底和高都相同的長方形，剛好佔一半，所以 $A=\frac12bh$。多邊形可以切成三角形，也算得出來。

邊界是曲線時切不出三角形。古希臘人用**窮盡法**（exhaustion method）：用內接多邊形從裡面逼近，用外切多邊形從外面逼近，把面積夾在中間。

:::supp 阿基米德怎麼夾住圓面積
半徑 $1$ 的圓，把內接正 $n$ 邊形切成 $n$ 個三角形，面積是 $\frac n2\sin\frac{2\pi}n$。外切正 $n$ 邊形的面積是 $n\tan\frac\pi n$。

| $n$ | 內接 | 外切 |
|---|---|---|
| $6$ | $2.5981$ | $3.4641$ |
| $12$ | $3.0000$ | $3.2154$ |
| $96$ | $3.1394$ | $3.1427$ |

兩邊都靠向 $\pi\approx3.1416$。下面對曲線做的事一模一樣，只是把多邊形換成長方形。
:::

:::example ch4/4.2/3 用五個長方形逼近面積
用五個等寬的長方形，求 $f(x)=-x^2+5$ 的圖形與 $x$ 軸之間，從 $x=0$ 到 $x=2$ 的面積的兩個近似值。

== 步驟
- $\Delta x=\frac{2-0}5=\frac25$ :: 每個長方形的寬。
- 右端點：$\frac{2i}5,\quad i=1,2,3,4,5$ :: 第 $i$ 段是 $\left[\frac{2(i-1)}5,\frac{2i}5\right]$，右端是 $\frac{2i}5$。
- $f\!\left(\frac{2i}5\right)=5-\frac{4i^2}{25}$ :: 代入函數，得到第 $i$ 個高度。
- 用右端點：$\sum_{i=1}^5\left(5-\frac{4i^2}{25}\right)\frac25$ :: 高乘寬，再加總。
- $=\frac25\left(25-\frac4{25}\cdot55\right)=\frac25(16.2)=6.48$ :: $\sum_{i=1}^55=25$，$\sum_{i=1}^5i^2=1+4+9+16+25$ $=55$。
- 左端點：$\frac{2(i-1)}5$，也就是 $0,\frac25,\frac45,\frac65,\frac85$ :: 換成每段的左端。
- 用左端點：$\frac25\left(25-\frac4{25}\cdot30\right)=\frac25(20.2)=8.08$ :: 平方和變成 $0+1+4+9+16=30$。
- $6.48\lt\text{面積}\lt8.08$ :: 函數遞減，右端點的高是每段最低，長方形在曲線下；左端點相反。

== 圖形
<figure data-fig="rect5" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 260" role="img" aria-label="右端點：總和 6.48" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M45.8 220.1L45.8 46.8L48.3 46.8L50.8 46.9L53.3 47.0L55.8 47.1L58.2 47.3L60.7 47.6L63.2 47.9L65.7 48.2L68.2 48.6L70.6 49.0L73.1 49.4L75.6 49.9L78.1 50.5L80.6 51.0L83.0 51.7L85.5 52.3L88.0 53.1L90.5 53.8L93.0 54.6L95.4 55.5L97.9 56.4L100.4 57.3L102.9 58.3L105.4 59.3L107.8 60.3L110.3 61.4L112.8 62.6L115.3 63.8L117.8 65.0L120.2 66.3L122.7 67.6L125.2 69.0L127.7 70.4L130.2 71.8L132.6 73.3L135.1 74.9L137.6 76.5L140.1 78.1L142.6 79.8L145.0 81.5L147.5 83.2L150.0 85.0L152.5 86.9L155.0 88.7L157.4 90.7L159.9 92.6L162.4 94.7L164.9 96.7L167.4 98.8L169.8 101.0L172.3 103.2L174.8 105.4L177.3 107.7L179.8 110.0L182.2 112.3L184.7 114.7L187.2 117.2L189.7 119.7L192.2 122.2L194.6 124.8L197.1 127.4L199.6 130.1L202.1 132.8L204.6 135.5L207.0 138.3L209.5 141.2L212.0 144.1L214.5 147.0L217.0 150.0L219.4 153.0L221.9 156.0L224.4 159.1L226.9 162.3L229.4 165.4L231.8 168.7L234.3 171.9L236.8 175.3L239.3 178.6L241.8 182.0L244.2 185.5L244.2 220.1Z" fill="#f7d9d3"/><path d="M45.8 220.1L45.8 52.3L85.5 52.3L85.5 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M85.5 220.1L85.5 69.0L125.2 69.0L125.2 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M125.2 220.1L125.2 96.7L164.9 96.7L164.9 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M164.9 220.1L164.9 135.5L204.6 135.5L204.6 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M204.6 220.1L204.6 185.5L244.2 185.5L244.2 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M26.0 220.1H274.0M45.8 234.0V26.0" stroke="#77716a" fill="none"/><path d="M45.8 46.8L48.5 46.8L51.1 46.9L53.7 47.0L56.4 47.2L59.0 47.4L61.6 47.7L64.2 48.0L66.9 48.4L69.5 48.8L72.1 49.2L74.8 49.7L77.4 50.3L80.0 50.9L82.6 51.6L85.3 52.3L87.9 53.0L90.5 53.8L93.2 54.7L95.8 55.6L98.4 56.5L101.0 57.5L103.7 58.6L106.3 59.7L108.9 60.8L111.6 62.0L114.2 63.3L116.8 64.5L119.4 65.9L122.1 67.3L124.7 68.7L127.3 70.2L130.0 71.7L132.6 73.3L135.2 74.9L137.8 76.6L140.5 78.4L143.1 80.1L145.7 82.0L148.4 83.8L151.0 85.8L153.6 87.7L156.2 89.7L158.9 91.8L161.5 93.9L164.1 96.1L166.8 98.3L169.4 100.6L172.0 102.9L174.7 105.3L177.3 107.7L179.9 110.1L182.5 112.6L185.2 115.2L187.8 117.8L190.4 120.4L193.1 123.1L195.7 125.9L198.3 128.7L200.9 131.5L203.6 134.4L206.2 137.4L208.8 140.4L211.5 143.4L214.1 146.5L216.7 149.7L219.3 152.8L222.0 156.1L224.6 159.4L227.2 162.7L229.9 166.1L232.5 169.5L235.1 173.0L237.7 176.5L240.4 180.1L243.0 183.7L245.6 187.4L248.3 191.1L250.9 194.9L253.5 198.7L256.1 202.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M85.5 220.1v4" stroke="#77716a"/><text x="86" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2/5</text><path d="M125.2 220.1v4" stroke="#77716a"/><text x="125" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4/5</text><path d="M164.9 220.1v4" stroke="#77716a"/><text x="165" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">6/5</text><path d="M204.6 220.1v4" stroke="#77716a"/><text x="205" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">8/5</text><path d="M244.2 220.1v4" stroke="#77716a"/><text x="244" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">10/5</text><text x="40" y="189" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="40" y="120" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="40" y="51" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="288" y="214" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="53" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">右端點：總和 6.48</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 260" role="img" aria-label="左端點：總和 8.08" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M45.8 220.1L45.8 46.8L85.5 46.8L85.5 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M85.5 220.1L85.5 52.3L125.2 52.3L125.2 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M125.2 220.1L125.2 69.0L164.9 69.0L164.9 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M164.9 220.1L164.9 96.7L204.6 96.7L204.6 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M204.6 220.1L204.6 135.5L244.2 135.5L244.2 220.1Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M26.0 220.1H274.0M45.8 234.0V26.0" stroke="#77716a" fill="none"/><path d="M45.8 46.8L48.5 46.8L51.1 46.9L53.7 47.0L56.4 47.2L59.0 47.4L61.6 47.7L64.2 48.0L66.9 48.4L69.5 48.8L72.1 49.2L74.8 49.7L77.4 50.3L80.0 50.9L82.6 51.6L85.3 52.3L87.9 53.0L90.5 53.8L93.2 54.7L95.8 55.6L98.4 56.5L101.0 57.5L103.7 58.6L106.3 59.7L108.9 60.8L111.6 62.0L114.2 63.3L116.8 64.5L119.4 65.9L122.1 67.3L124.7 68.7L127.3 70.2L130.0 71.7L132.6 73.3L135.2 74.9L137.8 76.6L140.5 78.4L143.1 80.1L145.7 82.0L148.4 83.8L151.0 85.8L153.6 87.7L156.2 89.7L158.9 91.8L161.5 93.9L164.1 96.1L166.8 98.3L169.4 100.6L172.0 102.9L174.7 105.3L177.3 107.7L179.9 110.1L182.5 112.6L185.2 115.2L187.8 117.8L190.4 120.4L193.1 123.1L195.7 125.9L198.3 128.7L200.9 131.5L203.6 134.4L206.2 137.4L208.8 140.4L211.5 143.4L214.1 146.5L216.7 149.7L219.3 152.8L222.0 156.1L224.6 159.4L227.2 162.7L229.9 166.1L232.5 169.5L235.1 173.0L237.7 176.5L240.4 180.1L243.0 183.7L245.6 187.4L248.3 191.1L250.9 194.9L253.5 198.7L256.1 202.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M85.5 220.1v4" stroke="#77716a"/><text x="86" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2/5</text><path d="M125.2 220.1v4" stroke="#77716a"/><text x="125" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4/5</text><path d="M164.9 220.1v4" stroke="#77716a"/><text x="165" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">6/5</text><path d="M204.6 220.1v4" stroke="#77716a"/><text x="205" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">8/5</text><path d="M244.2 220.1v4" stroke="#77716a"/><text x="244" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">10/5</text><text x="40" y="189" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="40" y="120" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="40" y="51" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="288" y="214" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="53" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">左端點：總和 8.08</div></div></div></figure>

左圖的長方形全部在曲線下方，少算了粉色的部分。右圖的長方形都凸出曲線，多算了一些。

== 驗算與錯法
**驗算。** 逐項加右端點的高：$4.84+4.36+3.56+2.44+1=16.2$，乘 $0.4$ 得 $6.48$。真正的面積是 $\frac{22}3\approx7.33$（4.4 節會算），確實在兩個近似值中間。

**常見錯法。** 認定「右端點就是高估」。這要看函數。遞增時右端點高估，遞減時右端點低估。
:::

### 上和與下和

設 $f$ 在 $[a,b]$ 連續而且 $f(x)\ge0$。把 $[a,b]$ 等分成 $n$ 段，每段寬
$$\Delta x=\frac{b-a}n$$
分點是 $a,\ a+\Delta x,\ a+2\Delta x,\ \dots,\ a+n\Delta x=b$。

$f$ 連續，所以極值定理（3.1）保證它在每一小段都有最小值 $f(m_i)$ 和最大值 $f(M_i)$。

| 名稱與圖形 | 算式 |
|---|---|
| 下和（lower sum）：內接長方形，全部在曲線下 | $s(n)=\sum_{i=1}^nf(m_i)\Delta x$ |
| 上和（upper sum）：外接長方形，蓋住曲線 | $S(n)=\sum_{i=1}^nf(M_i)\Delta x$ |

$$s(n)\le\text{面積}\le S(n)$$

:::widget integration_sums 上和、下和把面積夾住
深色是下和，深色加淺色是上和。淺色的總面積就是兩者的差 $S(n)-s(n)$。

1. 先把 $n$ 從 $1$ 拉到 $64$，看差距怎麼縮小。
2. 選 $x^2$，$n$ 每加倍，差距剛好減半。
3. 選 $4x-x^2$。它先增後減，最低點在左端或右端，最高點可能在一段的中間。
:::

:::example ch4/4.2/4 求上和與下和
區域由 $f(x)=x^2$ 的圖形與 $x$ 軸圍成，從 $x=0$ 到 $x=2$。求上和與下和。

== 步驟
- $\Delta x=\frac{2-0}n=\frac2n$ :: 分成 $n$ 等分。
- $f$ 在 $[0,2]$ 遞增，所以最小值在左端，最大值在右端 :: $f'(x)=2x\ge0$。先判斷遞增遞減，才知道取哪一端。
- $m_i=\frac{2(i-1)}n,\qquad M_i=\frac{2i}n$ :: 第 $i$ 段是 $\left[\frac{2(i-1)}n,\frac{2i}n\right]$。

**下和：**

- $s(n)=\sum_{i=1}^n\left[\frac{2(i-1)}n\right]^2\frac2n$ :: 高是 $f(m_i)$，寬是 $\frac2n$。
- $=\frac8{n^3}\sum_{i=1}^n(i^2-2i+1)$ :: 平方展開，把和 $i$ 無關的 $\frac8{n^3}$ 提出來。
- $=\frac8{n^3}\left[\frac{n(n+1)(2n+1)}6-n(n+1)+n\right]$ :: 套公式 3、2、1。$2\cdot\frac{n(n+1)}2=n(n+1)$。
- $=\frac8{n^3}\cdot\frac{2n^3-3n^2+n}6$ :: 通分：$(2n^3+3n^2+n)$ $-(6n^2+6n)+6n$。
- $=\frac83-\frac4n+\frac4{3n^2}$ :: 約成 $\frac4{3n^3}(2n^3-3n^2+n)$，逐項除開。

**上和：**

- $S(n)=\sum_{i=1}^n\left(\frac{2i}n\right)^2\frac2n=\frac8{n^3}\sum_{i=1}^ni^2$ :: 高換成 $f(M_i)$。
- $=\frac8{n^3}\cdot\frac{n(n+1)(2n+1)}6$ :: 公式 3。
- $=\frac4{3n^3}(2n^3+3n^2+n)$ :: $n(n+1)(2n+1)$ $=2n^3+3n^2+n$。
- $=\frac83+\frac4n+\frac4{3n^2}$ :: 逐項除開。

== 圖形與數值
<figure data-fig="x2sums" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 250" role="img" aria-label="下和：左端點，n = 8" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M53.6 208.2L53.6 208.2L55.9 208.1L58.1 208.1L60.4 207.9L62.7 207.8L65.0 207.5L67.3 207.3L69.6 206.9L71.9 206.6L74.2 206.2L76.5 205.7L78.8 205.2L81.1 204.6L83.4 204.0L85.7 203.3L88.0 202.6L90.3 201.8L92.6 201.0L94.9 200.1L97.2 199.2L99.5 198.3L101.8 197.2L104.1 196.2L106.4 195.1L108.7 193.9L111.0 192.7L113.3 191.4L115.6 190.1L117.9 188.8L120.1 187.3L122.4 185.9L124.7 184.4L127.0 182.8L129.3 181.2L131.6 179.5L133.9 177.8L136.2 176.1L138.5 174.3L140.8 172.4L143.1 170.5L145.4 168.6L147.7 166.6L150.0 164.5L152.3 162.4L154.6 160.2L156.9 158.0L159.2 155.8L161.5 153.5L163.8 151.1L166.1 148.7L168.4 146.3L170.7 143.8L173.0 141.2L175.3 138.6L177.6 136.0L179.9 133.3L182.1 130.5L184.4 127.7L186.7 124.9L189.0 122.0L191.3 119.1L193.6 116.1L195.9 113.0L198.2 109.9L200.5 106.8L202.8 103.6L205.1 100.3L207.4 97.1L209.7 93.7L212.0 90.3L214.3 86.9L216.6 83.4L218.9 79.9L221.2 76.3L223.5 72.6L225.8 68.9L228.1 65.2L230.4 61.4L232.7 57.6L235.0 53.7L237.3 49.8L237.3 208.2Z" fill="#f7d9d3"/><path d="M53.6 208.2L53.6 208.2L76.5 208.2L76.5 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M76.5 208.2L76.5 205.7L99.5 205.7L99.5 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M99.5 208.2L99.5 198.3L122.4 198.3L122.4 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M122.4 208.2L122.4 185.9L145.4 185.9L145.4 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M145.4 208.2L145.4 168.6L168.4 168.6L168.4 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M168.4 208.2L168.4 146.3L191.3 146.3L191.3 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M191.3 208.2L191.3 119.1L214.3 119.1L214.3 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M214.3 208.2L214.3 86.9L237.3 86.9L237.3 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M26.0 208.2H274.0M53.6 224.0V26.0" stroke="#77716a" fill="none"/><path d="M35.2 206.6L37.8 207.0L40.5 207.4L43.1 207.6L45.7 207.9L48.4 208.0L51.0 208.1L53.7 208.2L56.3 208.1L59.0 208.0L61.6 207.9L64.2 207.6L66.9 207.3L69.5 207.0L72.2 206.5L74.8 206.0L77.4 205.5L80.1 204.9L82.7 204.2L85.4 203.4L88.0 202.6L90.6 201.7L93.3 200.8L95.9 199.7L98.6 198.7L101.2 197.5L103.8 196.3L106.5 195.0L109.1 193.7L111.8 192.3L114.4 190.8L117.0 189.2L119.7 187.6L122.3 186.0L125.0 184.2L127.6 182.4L130.3 180.5L132.9 178.6L135.5 176.6L138.2 174.6L140.8 172.4L143.5 170.2L146.1 168.0L148.7 165.6L151.4 163.2L154.0 160.8L156.7 158.3L159.3 155.7L161.9 153.0L164.6 150.3L167.2 147.5L169.9 144.7L172.5 141.7L175.1 138.8L177.8 135.7L180.4 132.6L183.1 129.4L185.7 126.2L188.3 122.9L191.0 119.5L193.6 116.1L196.3 112.6L198.9 109.0L201.6 105.4L204.2 101.7L206.8 97.9L209.5 94.1L212.1 90.2L214.8 86.2L217.4 82.2L220.0 78.1L222.7 73.9L225.3 69.7L228.0 65.4L230.6 61.0L233.2 56.6L235.9 52.1L238.5 47.6L241.2 43.0L243.8 38.3L246.4 33.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M145.4 208.2v4" stroke="#77716a"/><text x="145" y="225" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M237.3 208.2v4" stroke="#77716a"/><text x="237" y="225" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="48" y="133" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="48" y="54" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="181" y="115" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x²</text><text x="288" y="202" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="61" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">下和：左端點，n = 8</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 250" role="img" aria-label="上和：右端點，n = 8" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M53.6 208.2L53.6 205.7L76.5 205.7L76.5 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M76.5 208.2L76.5 198.3L99.5 198.3L99.5 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M99.5 208.2L99.5 185.9L122.4 185.9L122.4 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M122.4 208.2L122.4 168.6L145.4 168.6L145.4 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M145.4 208.2L145.4 146.3L168.4 146.3L168.4 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M168.4 208.2L168.4 119.1L191.3 119.1L191.3 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M191.3 208.2L191.3 86.9L214.3 86.9L214.3 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M214.3 208.2L214.3 49.8L237.3 49.8L237.3 208.2Z" fill="#dfe7f5" stroke="#2c3e7a" stroke-width="1"/><path d="M26.0 208.2H274.0M53.6 224.0V26.0" stroke="#77716a" fill="none"/><path d="M35.2 206.6L37.8 207.0L40.5 207.4L43.1 207.6L45.7 207.9L48.4 208.0L51.0 208.1L53.7 208.2L56.3 208.1L59.0 208.0L61.6 207.9L64.2 207.6L66.9 207.3L69.5 207.0L72.2 206.5L74.8 206.0L77.4 205.5L80.1 204.9L82.7 204.2L85.4 203.4L88.0 202.6L90.6 201.7L93.3 200.8L95.9 199.7L98.6 198.7L101.2 197.5L103.8 196.3L106.5 195.0L109.1 193.7L111.8 192.3L114.4 190.8L117.0 189.2L119.7 187.6L122.3 186.0L125.0 184.2L127.6 182.4L130.3 180.5L132.9 178.6L135.5 176.6L138.2 174.6L140.8 172.4L143.5 170.2L146.1 168.0L148.7 165.6L151.4 163.2L154.0 160.8L156.7 158.3L159.3 155.7L161.9 153.0L164.6 150.3L167.2 147.5L169.9 144.7L172.5 141.7L175.1 138.8L177.8 135.7L180.4 132.6L183.1 129.4L185.7 126.2L188.3 122.9L191.0 119.5L193.6 116.1L196.3 112.6L198.9 109.0L201.6 105.4L204.2 101.7L206.8 97.9L209.5 94.1L212.1 90.2L214.8 86.2L217.4 82.2L220.0 78.1L222.7 73.9L225.3 69.7L228.0 65.4L230.6 61.0L233.2 56.6L235.9 52.1L238.5 47.6L241.2 43.0L243.8 38.3L246.4 33.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M145.4 208.2v4" stroke="#77716a"/><text x="145" y="225" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M237.3 208.2v4" stroke="#77716a"/><text x="237" y="225" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="48" y="133" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="48" y="54" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="158" y="125" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x²</text><text x="288" y="202" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="61" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">上和：右端點，n = 8</div></div></div></figure>

| $n$ | 下和 $s(n)$ | 上和 $S(n)$ | 差 |
|---|---|---|---|
| $4$ | $1.7500$ | $3.7500$ | $2$ |
| $10$ | $2.2800$ | $3.0800$ | $0.8$ |
| $100$ | $2.6268$ | $2.7068$ | $0.08$ |
| $1000$ | $2.6627$ | $2.6707$ | $0.008$ |

差是 $\frac8n$，趨近 $0$。兩邊都靠向 $\frac83\approx2.6667$，這就是面積。

== 驗算與錯法
**驗算。** $n=1$：下和的長方形高 $0$，$s(1)=\frac83-4+\frac43=0$，對。上和的長方形高 $4$、寬 $2$，$S(1)=\frac83+4+\frac43=8$，對。

**常見錯法一。** 寬度忘了乘，只加高度，得到 $\frac4{n^2}\sum i^2$。這個式子會趨近無限大。

**常見錯法二。** 把 $(i-1)^2$ 的和直接寫成 $\frac{n(n+1)(2n+1)}6-1$。平方要先展開，再逐項求和。
:::

:::theorem 4.3（下和與上和的極限 Limits of the lower and upper sums）
設 $f$ 在 $[a,b]$ 連續且非負。$n\to\infty$ 時，下和與上和的極限都存在而且相等：
$$\lim_{n\to\infty}s(n)=\lim_{n\to\infty}\sum_{i=1}^nf(m_i)\Delta x=\lim_{n\to\infty}\sum_{i=1}^nf(M_i)\Delta x=\lim_{n\to\infty}S(n)$$
其中 $\Delta x=\frac{b-a}n$，$f(m_i)$、$f(M_i)$ 是 $f$ 在第 $i$ 段的最小值與最大值。
:::

**為什麼有用？** 在第 $i$ 段隨便取一點 $c_i$，都有 $f(m_i)\le f(c_i)\le f(M_i)$。乘上 $\Delta x$ 再加總，中間的和被上下和夾住。兩邊極限相同，由夾擠定理，**不管 $c_i$ 取在哪裡，極限都一樣**。所以面積可以這樣定義：

:::definition 4.3（平面區域的面積 Area of a region in the plane）
設 $f$ 在 $[a,b]$ 連續且非負。由 $f$ 的圖形、$x$ 軸、直線 $x=a$ 和 $x=b$ 圍成的區域，面積是
$$\text{面積}=\lim_{n\to\infty}\sum_{i=1}^nf(c_i)\Delta x,\qquad x_{i-1}\le c_i\le x_i$$
其中 $\Delta x=\frac{b-a}n$。
:::

計算時挑最好算的點，通常是右端點 $c_i=a+i\Delta x$，因為式子最短。

:::strategy 用極限求面積
1. $\Delta x=\frac{b-a}n$。
2. $c_i=a+i\Delta x$。**不要漏掉起點 $a$**。
3. 算 $f(c_i)$，展開成 $i$ 的多項式。
4. 乘 $\Delta x$，把所有 $n$ 提到 $\sum$ 外面，裡面只留 $i$。
5. 套和公式，化簡成 $\frac1n$ 的式子，令 $n\to\infty$。
:::

:::example ch4/4.2/5 用極限定義求面積
求 $f(x)=x^3$ 的圖形、$x$ 軸、直線 $x=0$ 和 $x=1$ 圍成的面積。

== 步驟
- $f$ 在 $[0,1]$ 連續且非負 :: 先確認符合定義 4.3 的條件。
- $\Delta x=\frac1n,\qquad c_i=0+\frac in=\frac in$ :: 取右端點。
- $\text{面積}=\lim_{n\to\infty}\sum_{i=1}^n\left(\frac in\right)^3\frac1n$ :: 代入定義。
- $=\lim_{n\to\infty}\frac1{n^4}\sum_{i=1}^ni^3$ :: 三個 $n$ 加上寬度的一個 $n$，合成 $n^4$。
- $=\lim_{n\to\infty}\frac1{n^4}\cdot\frac{n^2(n+1)^2}4$ :: 公式 4。
- $=\lim_{n\to\infty}\frac{n^2+2n+1}{4n^2}$ :: 約掉 $n^2$，展開 $(n+1)^2$。
- $=\lim_{n\to\infty}\left(\frac14+\frac1{2n}+\frac1{4n^2}\right)=\frac14$ :: 後兩項趨近 $0$。

== 圖形
<figure data-fig="cube" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 300 270" role="img" aria-label="y = x³ 在 [0, 1] 下的面積是 1/4" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M59.1 220.6L59.1 220.6L61.1 220.6L63.2 220.6L65.3 220.6L67.3 220.6L69.4 220.6L71.5 220.6L73.5 220.5L75.6 220.5L77.7 220.4L79.7 220.3L81.8 220.2L83.9 220.1L85.9 220.0L88.0 219.8L90.1 219.6L92.1 219.4L94.2 219.1L96.3 218.9L98.3 218.6L100.4 218.2L102.5 217.8L104.5 217.4L106.6 216.9L108.7 216.4L110.7 215.9L112.8 215.3L114.9 214.7L116.9 214.0L119.0 213.2L121.1 212.4L123.1 211.6L125.2 210.7L127.3 209.7L129.3 208.7L131.4 207.6L133.5 206.5L135.5 205.2L137.6 204.0L139.7 202.6L141.7 201.2L143.8 199.7L145.9 198.1L147.9 196.5L150.0 194.7L152.1 192.9L154.1 191.0L156.2 189.1L158.3 187.0L160.3 184.9L162.4 182.6L164.5 180.3L166.5 177.9L168.6 175.4L170.7 172.8L172.7 170.0L174.8 167.2L176.9 164.3L178.9 161.3L181.0 158.2L183.1 155.0L185.1 151.6L187.2 148.2L189.3 144.6L191.3 140.9L193.4 137.1L195.5 133.2L197.5 129.2L199.6 125.0L201.7 120.7L203.7 116.3L205.8 111.8L207.9 107.1L209.9 102.3L212.0 97.4L214.1 92.3L216.1 87.1L218.2 81.8L220.3 76.3L222.3 70.7L224.4 64.9L224.4 220.6Z" fill="#dfe7f5"/><path d="M174.8 220.6L174.8 140.9L191.3 140.9L191.3 220.6Z" fill="#a9bfe6" stroke="#2c3e7a" stroke-width="1"/><path d="M26.0 220.6H274.0M59.1 244.0V26.0" stroke="#77716a" fill="none"/><path d="M26.0 221.9L28.6 221.6L31.2 221.4L33.9 221.2L36.5 221.0L39.1 220.9L41.7 220.8L44.4 220.8L47.0 220.7L49.6 220.7L52.2 220.7L54.9 220.6L57.5 220.6L60.1 220.6L62.7 220.6L65.4 220.6L68.0 220.6L70.6 220.6L73.2 220.5L75.9 220.5L78.5 220.4L81.1 220.3L83.7 220.1L86.4 219.9L89.0 219.7L91.6 219.5L94.2 219.1L96.9 218.8L99.5 218.4L102.1 217.9L104.7 217.4L107.4 216.8L110.0 216.1L112.6 215.4L115.2 214.5L117.9 213.6L120.5 212.7L123.1 211.6L125.7 210.4L128.4 209.2L131.0 207.8L133.6 206.4L136.2 204.8L138.9 203.1L141.5 201.4L144.1 199.5L146.7 197.4L149.4 195.3L152.0 193.0L154.6 190.6L157.2 188.0L159.9 185.4L162.5 182.5L165.1 179.6L167.7 176.4L170.4 173.2L173.0 169.7L175.6 166.1L178.2 162.3L180.9 158.4L183.5 154.3L186.1 150.0L188.7 145.5L191.4 140.9L194.0 136.0L196.6 131.0L199.2 125.8L201.9 120.3L204.5 114.7L207.1 108.9L209.7 102.8L212.4 96.6L215.0 90.1L217.6 83.4L220.2 76.4L222.9 69.3L225.5 61.9L228.1 54.2L230.7 46.4L233.3 38.3L236.0 29.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M59.1 64.9L224.4 64.9L224.4 220.6" stroke="#6d685d" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M224.4 220.6v4" stroke="#77716a"/><text x="224" y="238" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="53" y="69" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><circle cx="224.4" cy="64.9" r="4" fill="#c0392b"/><text x="190" y="118" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x³</text><text x="232" y="71" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(1, 1)</text><text x="288" y="215" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="66" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">y = x³ 在 [0, 1] 下的面積是 1/4</div></div></div></figure>

單位正方形的面積是 $1$，曲線壓得很低，只佔四分之一，看起來合理。

== 驗算與錯法
**驗算。** 改取左端點 $c_i=\frac{i-1}n$，和少掉最後一項 $\frac{n^3}{n^4}=\frac1n$，極限是 $\frac14-0=\frac14$，相同。

$n=10$：右端點和 $\frac14+0.05+0.0025=0.3025$，左端點和 $0.2025$，$\frac14$ 在中間。

**常見錯法。** 先令 $n\to\infty$，說每一項 $\left(\frac in\right)^3\frac1n\to0$，所以面積是 $0$。項數也跟著 $n$ 變多，一定要先求和，再取極限。
:::

:::example ee4/4.2/6 起點不是 0 [fold]
求 $f(x)=4-x^2$ 的圖形、$x$ 軸、直線 $x=1$ 和 $x=2$ 圍成的面積。

== 步驟
- $1\le x\le2$ 時 $4-x^2\ge0$ :: 非負且連續，可以用定義 4.3。
- $\Delta x=\frac{2-1}n=\frac1n,\qquad c_i=1+\frac in$ :: 右端點要從 $a=1$ 算起。
- $f(c_i)=4-\left(1+\frac in\right)^2$ $=3-\frac{2i}n-\frac{i^2}{n^2}$ :: 展開平方：$1+\frac{2i}n+\frac{i^2}{n^2}$。
- $\sum_{i=1}^nf(c_i)\Delta x$ $=\frac1n\sum_{i=1}^n3-\frac2{n^2}\sum_{i=1}^ni-\frac1{n^3}\sum_{i=1}^ni^2$ :: 乘上 $\frac1n$，逐項拆開。
- $=3-\left(1+\frac1n\right)-\left(\frac13+\frac1{2n}+\frac1{6n^2}\right)$ :: 三個公式：$\frac{3n}n$、$\frac{2}{n^2}\cdot\frac{n(n+1)}2$、$\frac{2n^3+3n^2+n}{6n^3}$。
- $\text{面積}=3-1-\frac13=\frac53$ :: 令 $n\to\infty$，含 $\frac1n$ 的項都消失。

== 圖形
<figure data-fig="par12" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 300 260" role="img" aria-label="y = 4 − x²，從 x = 1 到 x = 2" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M137.2 210.0L137.2 90.0L138.2 91.0L139.3 92.0L140.4 93.1L141.4 94.1L142.5 95.2L143.6 96.2L144.7 97.3L145.7 98.4L146.8 99.5L147.9 100.6L148.9 101.8L150.0 102.9L151.1 104.1L152.1 105.2L153.2 106.4L154.3 107.6L155.3 108.8L156.4 110.0L157.5 111.3L158.6 112.5L159.6 113.8L160.7 115.0L161.8 116.3L162.8 117.6L163.9 118.9L165.0 120.2L166.0 121.6L167.1 122.9L168.2 124.3L169.2 125.6L170.3 127.0L171.4 128.4L172.4 129.8L173.5 131.2L174.6 132.7L175.7 134.1L176.7 135.6L177.8 137.0L178.9 138.5L179.9 140.0L181.0 141.5L182.1 143.0L183.1 144.6L184.2 146.1L185.3 147.7L186.3 149.2L187.4 150.8L188.5 152.4L189.6 154.0L190.6 155.6L191.7 157.3L192.8 158.9L193.8 160.6L194.9 162.2L196.0 163.9L197.0 165.6L198.1 167.3L199.2 169.0L200.2 170.8L201.3 172.5L202.4 174.3L203.4 176.0L204.5 177.8L205.6 179.6L206.7 181.4L207.7 183.2L208.8 185.1L209.9 186.9L210.9 188.8L212.0 190.6L213.1 192.5L214.1 194.4L215.2 196.3L216.3 198.2L217.3 200.2L218.4 202.1L219.5 204.1L220.6 206.0L221.6 208.0L222.7 210.0L222.7 210.0Z" fill="#dfe7f5"/><path d="M171.4 210.0L171.4 140.0L179.9 140.0L179.9 210.0Z" fill="#a9bfe6" stroke="#2c3e7a" stroke-width="1"/><path d="M26.0 210.0H274.0M51.7 234.0V26.0" stroke="#77716a" fill="none"/><path d="M34.6 51.6L37.0 51.2L39.5 50.8L42.0 50.5L44.5 50.3L47.0 50.1L49.4 50.0L51.9 50.0L54.4 50.0L56.9 50.1L59.4 50.3L61.8 50.6L64.3 50.9L66.8 51.3L69.3 51.7L71.8 52.2L74.2 52.8L76.7 53.4L79.2 54.1L81.7 54.9L84.2 55.8L86.6 56.7L89.1 57.7L91.6 58.7L94.1 59.8L96.6 61.0L99.0 62.3L101.5 63.6L104.0 65.0L106.5 66.4L109.0 68.0L111.4 69.5L113.9 71.2L116.4 72.9L118.9 74.7L121.4 76.6L123.8 78.5L126.3 80.5L128.8 82.5L131.3 84.7L133.8 86.9L136.2 89.1L138.7 91.5L141.2 93.8L143.7 96.3L146.2 98.8L148.6 101.4L151.1 104.1L153.6 106.8L156.1 109.6L158.6 112.5L161.0 115.4L163.5 118.4L166.0 121.5L168.5 124.6L171.0 127.8L173.4 131.1L175.9 134.4L178.4 137.9L180.9 141.3L183.4 144.9L185.8 148.5L188.3 152.1L190.8 155.9L193.3 159.7L195.8 163.6L198.2 167.5L200.7 171.5L203.2 175.6L205.7 179.7L208.2 184.0L210.6 188.2L213.1 192.6L215.6 197.0L218.1 201.5L220.6 206.0L223.0 210.6L225.5 215.3L228.0 220.1L230.5 224.9L233.0 229.8" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M137.2 210.0L137.2 90.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M137.2 90.0L222.7 210.0" stroke="#6d685d" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M137.2 210.0v4" stroke="#77716a"/><text x="137" y="227" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M222.7 210.0v4" stroke="#77716a"/><text x="223" y="227" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="46" y="94" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="46" y="54" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="136" y="70" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = 4 − x²</text><text x="288" y="204" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="59" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">y = 4 − x²，從 x = 1 到 x = 2</div></div></div></figure>

高從 $3$ 降到 $0$，底是 $1$。如果是三角形，面積是 $1.5$。曲線往上凸，所以比 $1.5$ 多一點，$\frac53\approx1.67$ 合理。

== 驗算與錯法
**驗算。** $n=10$：$3-1.1-(0.3333+0.05+0.0017)=1.515$。遞減函數取右端點會低估，$1.515\lt1.667$，方向對。

**常見錯法。** 寫 $c_i=\frac in$。那是在算 $[0,1]$ 上的面積，會得到 $4-\frac13=\frac{11}3$。
:::

:::quiz 4.2 計算
$\sum_{i=1}^{n}\frac{6i}{n^2}$ 化簡是？
- [ ] $\frac{6}{n^2}$ :: 只算了 $i=1$ 那一項。
- [x] $3+\frac3n$ :: 對。$\frac6{n^2}\cdot\frac{n(n+1)}2=\frac{3(n+1)}n$。
- [ ] $3$ :: 這是 $n\to\infty$ 的極限。題目還沒有取極限。
- [ ] $\frac{6i}{n}$ :: 求完和不應該還有 $i$，序號已經走完了。
:::

:::quiz 4.2 觀念
$f$ 在 $[a,b]$ 遞減且為正。取**左端點**的長方形總和是？
- [ ] 下和 :: 遞減時左端是每段最高的地方，長方形會凸出曲線。
- [x] 上和 :: 對。每段最大值在左端。
- [ ] 剛好等於面積 :: 只有常數函數才會剛好相等。
- [ ] 要看 $n$ 是奇數還是偶數 :: 和 $n$ 的奇偶無關，只和遞增遞減有關。
:::

:::quiz 4.2 觀念
為什麼定義面積時，$c_i$ 可以取每段裡的任何一點？
- [ ] 因為長方形的高都一樣 :: 不同的 $c_i$ 一般高度不同，和也不同。相同的是極限。
- [ ] 因為 $n$ 很大時誤差可以忽略不計 :: 說「忽略」不夠。要說明誤差的極限是 $0$。
- [x] 因為和被 $s(n)$ 與 $S(n)$ 夾住，而這兩者的極限相同 :: 對。這是定理 4.3 加上夾擠定理，前提是 $f$ 連續。
:::

:::quiz 4.2 計算
求 $[1,4]$ 上的面積，分成 $n$ 等分取右端點，$c_i$ 是？
- [ ] $\frac{3i}n$ :: 漏了起點 $1$。這是 $[0,3]$ 的分點。
- [ ] $1+\frac in$ :: 寬度是 $\frac{4-1}n=\frac3n$，不是 $\frac1n$。
- [ ] $1+\frac{4i}n$ :: 寬度要用 $b-a=3$，不是 $b=4$。這樣 $i=n$ 會走到 $5$。
- [x] $1+\frac{3i}n$ :: 對。$i=n$ 時剛好是 $4$。用頭尾檢查最快。
:::

## 黎曼和與定積分 {#s43 4.3}

:::why
電動車加速時電池放電，電流是正的；煞車回充時電流是負的。跑完一趟，電池淨流出多少電量？把電流對時間累加就知道，而且回充的部分要扣掉。

所以我們需要一種「累加」，函數可以是負的，切的寬度可以不一樣（感測器的取樣間隔常常不固定），結果也不一定是面積。這就是定積分。
:::

:::video 4.3
:::

### 黎曼和：三個限制都放寬

4.2 節要求等寬、$f\ge0$、$f$ 連續。黎曼和把三個都拿掉。

:::definition 4.4（黎曼和 Riemann sum）
設 $f$ 定義在 $[a,b]$ 上，$\Delta$ 是 $[a,b]$ 的一個分割（partition）：
$$a=x_0\lt x_1\lt x_2\lt\cdots\lt x_{n-1}\lt x_n=b$$
$\Delta x_i=x_i-x_{i-1}$ 是第 $i$ 段的寬度。在第 $i$ 段 $[x_{i-1},x_i]$ 裡任取一點 $c_i$，則
$$\sum_{i=1}^nf(c_i)\Delta x_i,\qquad x_{i-1}\le c_i\le x_i$$
叫作 $f$ 對分割 $\Delta$ 的黎曼和。
:::

$f(c_i)$ 是負的時候，這一項也是負的。它不再是長方形的面積，而是面積加上負號。

### 用最寬的一段控制精細程度

每段寬度不同時，光說「段數很多」不夠。最寬的那一段的寬度叫分割的**範數**（norm），記作 $\|\Delta\|$。

- 等分的分割叫**正則分割**（regular partition），$\|\Delta\|=\Delta x=\frac{b-a}n$。這時 $\|\Delta\|\to0$ 和 $n\to\infty$ 是同一件事。
- 一般的分割有 $\frac{b-a}{\|\Delta\|}\le n$，因為 $n$ 段每段最多 $\|\Delta\|$ 寬。所以 $\|\Delta\|\to0$ 時一定 $n\to\infty$。
- **反過來不成立。**

:::predict 把 $[0,1]$ 切成 $0\lt\frac1{2^n}\lt\frac1{2^{n-1}}\lt\cdots\lt\frac14\lt\frac12\lt1$。$n\to\infty$ 時，$\|\Delta\|$ 趨近多少？
不管 $n$ 多大，最右邊那一段 $\left[\frac12,1\right]$ 永遠沒有再切，所以 $\|\Delta\|=\frac12$，不趨近 $0$。段數無限多，右半邊的近似卻一點都沒有改善。因此定義要用 $\|\Delta\|\to0$，不用 $n\to\infty$。
:::

:::supp 不等寬有時更好算：$\sqrt x$ 的面積
求 $f(x)=\sqrt x$ 在 $[0,1]$ 下的面積。等分的話會出現 $\sum\sqrt i$，沒有公式。講義圖 9 改用分點 $x_i=\frac{i^2}{n^2}$，取右端點 $c_i=\frac{i^2}{n^2}$，根號剛好開得掉：
$$\Delta x_i=\frac{i^2}{n^2}-\frac{(i-1)^2}{n^2}=\frac{2i-1}{n^2}$$
$$\begin{aligned}\sum_{i=1}^n\sqrt{\frac{i^2}{n^2}}\cdot\frac{2i-1}{n^2}&=\frac1{n^3}\sum_{i=1}^n(2i^2-i)\\&=\frac1{n^3}\left[\frac{n(n+1)(2n+1)}3-\frac{n(n+1)}2\right]\\&=\frac{(n+1)(4n-1)}{6n^2}\to\frac46=\frac23\end{aligned}$$
最寬的一段是最後一段，$\frac{2n-1}{n^2}\to0$，所以這個分割合格。
:::

### 定積分

:::definition 4.5（定積分 Definite integral）
設 $f$ 定義在 $[a,b]$ 上。如果黎曼和的極限
$$\lim_{\|\Delta\|\to0}\sum_{i=1}^nf(c_i)\Delta x_i$$
存在（不管怎麼分割、怎麼取 $c_i$，都趨近同一個數），就說 $f$ 在 $[a,b]$ **可積**（integrable），這個極限記作
$$\lim_{\|\Delta\|\to0}\sum_{i=1}^nf(c_i)\Delta x_i=\int_a^bf(x)\,dx$$
稱為 $f$ 從 $a$ 到 $b$ 的**定積分**。$a$ 是積分的下限（lower limit），$b$ 是上限（upper limit）。
:::

符號是刻意設計的：$\sum$ 拉長變成 $\int$，$\Delta x_i$ 變成 $dx$，$f(c_i)$ 變成 $f(x)$。

:::warn 不定積分和定積分是兩種東西
| | $\int f(x)\,dx$ | $\int_a^bf(x)\,dx$ |
|---|---|---|
| 是什麼 | 一族**函數** | 一個**數** |
| 從哪裡來 | 反推導數 | 黎曼和的極限 |
| 有沒有 $C$ | 有 | 沒有 |
| 例子 | $\int2x\,dx=x^2+C$ | $\int_0^32x\,dx=9$ |

兩者目前看不出關係，只是符號很像。把它們連起來的是 4.4 節的微積分基本定理。
:::

:::strategy 用黎曼和求定積分的四步
1. **分割**（partition）：$a=x_0\lt x_1\lt\cdots\lt x_n=b$。
2. **取樣**（sampling）：$c_i\in[x_{i-1},x_i]$，$i=1,2,\dots,n$。
3. **求和**（summation）：$\sum_{i=1}^nf(c_i)\Delta x_i$。
4. **求極限**（limit）：$\lim_{\|\Delta\|\to0}\sum_{i=1}^nf(c_i)\Delta x_i=\int_a^bf(x)\,dx$。
:::

:::theorem 4.4（連續保證可積 Continuity implies integrability）
如果 $f$ 在閉區間 $[a,b]$ 連續，那麼 $f$ 在 $[a,b]$ 可積，也就是 $\int_a^bf(x)\,dx$ 存在。
:::

這個定理讓我們放心偷懶。知道極限存在以後，用**等分、取右端點**這一種特別的算法，得到的就是答案。

- **反過來不成立。** 可積不一定連續。階梯函數有跳躍，仍然可積：$\int_0^2\lfloor x\rfloor\,dx=0\cdot1+1\cdot1=1$。
- **少了連續就不保證。** $\frac1{x^2}$ 在 $[-1,1]$ 包含 $x=0$ 的地方無界。靠近 $0$ 的那一段，取樣點可以讓高度要多大有多大，黎曼和不會靠向任何一個數，所以不可積。

:::supp 有界也可能不可積
$f(x)=1$（$x$ 是有理數），$f(x)=0$（$x$ 是無理數）。在 $[0,1]$ 上，每一段都同時有有理數和無理數。全部取有理數，黎曼和是 $1$；全部取無理數，黎曼和是 $0$。切得再細都一樣，所以極限不存在。
:::

:::widget integration_riemann 分割、取樣、帶號的長方形
藍色長方形在軸上方，算正的；紅色在軸下方，算負的。黑點是取樣點 $c_i$。

1. 選 $2x$，取右端點。$n$ 變大時，和靠向 $-3$，不是面積 $5$。
2. 移動取樣位置，和會變；再把 $n$ 加大，不同取法的差距就消失了。
3. 選 $\sin x$ 在 $[0,2\pi]$。正負剛好抵消，積分是 $0$，但塗色的總面積是 $4$。
4. 切換「不等寬」，看最寬的一段 $\|\Delta\|$。
:::

:::example ch4/4.3/2 用極限算定積分
計算定積分 $\int_{-2}^12x\,dx$。

== 步驟
- $f(x)=2x$ 在 $[-2,1]$ 連續，所以可積 :: 定理 4.4。可以自由選擇方便的分割和取樣點。
- $\Delta x=\frac{1-(-2)}n=\frac3n$ :: 等分。減負數要變加。
- $c_i=-2+i\cdot\frac3n=-2+\frac{3i}n$ :: 取右端點，從下限 $-2$ 出發。
- $\sum_{i=1}^nf(c_i)\Delta x$ $=\sum_{i=1}^n2\left(-2+\frac{3i}n\right)\frac3n$ :: 代入函數，乘寬度。
- $=\frac6n\sum_{i=1}^n\left(-2+\frac{3i}n\right)$ :: 提出 $2\cdot\frac3n$。
- $=\frac6n\left[-2n+\frac3n\cdot\frac{n(n+1)}2\right]$ :: 公式 1 和公式 2。
- $=-12+9+\frac9n=-3+\frac9n$ :: 乘開：$\frac6n\cdot\frac{3(n+1)}2=9+\frac9n$。
- $\int_{-2}^12x\,dx=\lim_{n\to\infty}\left(-3+\frac9n\right)=-3$ :: 取極限。

== 圖形
<figure data-fig="neg" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 360 280" role="img" aria-label="y = 2x 在 [−2, 1]：右邊加，左邊減" style="width:100%;max-width:400px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M69.0 112.3L69.0 235.5L70.8 234.0L72.6 232.4L74.3 230.9L76.1 229.4L77.9 227.8L79.7 226.3L81.5 224.7L83.3 223.2L85.1 221.6L86.9 220.1L88.7 218.6L90.5 217.0L92.3 215.5L94.0 213.9L95.8 212.4L97.6 210.9L99.4 209.3L101.2 207.8L103.0 206.2L104.8 204.7L106.6 203.2L108.4 201.6L110.2 200.1L112.0 198.5L113.7 197.0L115.5 195.5L117.3 193.9L119.1 192.4L120.9 190.8L122.7 189.3L124.5 187.8L126.3 186.2L128.1 184.7L129.9 183.1L131.7 181.6L133.4 180.1L135.2 178.5L137.0 177.0L138.8 175.4L140.6 173.9L142.4 172.4L144.2 170.8L146.0 169.3L147.8 167.7L149.6 166.2L151.3 164.6L153.1 163.1L154.9 161.6L156.7 160.0L158.5 158.5L160.3 156.9L162.1 155.4L163.9 153.9L165.7 152.3L167.5 150.8L169.3 149.2L171.0 147.7L172.8 146.2L174.6 144.6L176.4 143.1L178.2 141.5L180.0 140.0L181.8 138.5L183.6 136.9L185.4 135.4L187.2 133.8L189.0 132.3L190.7 130.8L192.5 129.2L194.3 127.7L196.1 126.1L197.9 124.6L199.7 123.1L201.5 121.5L203.3 120.0L205.1 118.4L206.9 116.9L208.7 115.4L210.4 113.8L212.2 112.3L212.2 112.3Z" fill="#f7d9d3"/><path d="M212.2 112.3L212.2 112.3L213.1 111.5L214.0 110.7L214.9 110.0L215.8 109.2L216.7 108.4L217.6 107.6L218.5 106.9L219.4 106.1L220.3 105.3L221.2 104.6L222.1 103.8L223.0 103.0L223.9 102.3L224.8 101.5L225.7 100.7L226.6 99.9L227.5 99.2L228.3 98.4L229.2 97.6L230.1 96.9L231.0 96.1L231.9 95.3L232.8 94.6L233.7 93.8L234.6 93.0L235.5 92.2L236.4 91.5L237.3 90.7L238.2 89.9L239.1 89.2L240.0 88.4L240.9 87.6L241.8 86.9L242.7 86.1L243.6 85.3L244.5 84.5L245.4 83.8L246.3 83.0L247.2 82.2L248.0 81.5L248.9 80.7L249.8 79.9L250.7 79.1L251.6 78.4L252.5 77.6L253.4 76.8L254.3 76.1L255.2 75.3L256.1 74.5L257.0 73.8L257.9 73.0L258.8 72.2L259.7 71.4L260.6 70.7L261.5 69.9L262.4 69.1L263.3 68.4L264.2 67.6L265.1 66.8L266.0 66.1L266.8 65.3L267.7 64.5L268.6 63.7L269.5 63.0L270.4 62.2L271.3 61.4L272.2 60.7L273.1 59.9L274.0 59.1L274.9 58.4L275.8 57.6L276.7 56.8L277.6 56.0L278.5 55.3L279.4 54.5L280.3 53.7L281.2 53.0L282.1 52.2L283.0 51.4L283.9 50.6L283.9 112.3Z" fill="#dfe7f5"/><path d="M26.0 112.3H334.0M212.2 254.0V26.0" stroke="#77716a" fill="none"/><path d="M51.1 250.9L178.2 141.5L305.3 32.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M69.0 112.3L69.0 235.5" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M283.9 112.3L283.9 50.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M283.9 112.3v4" stroke="#77716a"/><text x="284" y="129" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="116" y="146" font-size="17" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−4</text><text x="262" y="97" font-size="15" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">+1</text><text x="283" y="41" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = 2x</text><text x="69" y="105" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−2</text><text x="348" y="106" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="219" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">y = 2x 在 [−2, 1]：右邊加，左邊減</div></div></div></figure>

左邊三角形在軸下，面積 $\frac12\cdot2\cdot4=4$，算 $-4$。右邊三角形在軸上，面積 $\frac12\cdot1\cdot2=1$，算 $+1$。合計 $-4+1=-3$。

定積分是負的，所以它不是這個區域的面積。真正的面積是 $4+1=5$。

== 驗算與錯法
**驗算。** 上面的三角形算法得到同一個數 $-3$。

**常見錯法一。** 覺得積分「就是面積」，看到 $-3$ 就改成 $3$。$3$ 既不是積分，也不是面積（面積是 $5$）。

**常見錯法二。** 取 $c_i=\frac{3i}n$，漏了起點，算出的是 $\int_0^32x\,dx=9$。
:::

### 面積、帶號面積、總面積

:::theorem 4.5（定積分作為區域的面積 The definite integral as the area of a region）
如果 $f$ 在 $[a,b]$ **連續且非負**，那麼由 $f$ 的圖形、$x$ 軸、$x=a$ 和 $x=b$ 圍成的面積是
$$\text{面積}=\int_a^bf(x)\,dx$$
:::

例如 $f(x)=4x-x^2=x(4-x)$ 在 $[0,4]$ 上非負，所以它和 $x$ 軸圍成的面積就是 $\int_0^4(4x-x^2)\,dx$。

「非負」不能少。$f$ 有正有負時，要分清兩個量：

| | 算式 | 意思 |
|---|---|---|
| 帶號面積（signed area） | $\int_a^bf(x)\,dx$ | 軸上的面積減軸下的面積 |
| 總面積 | $\int_a^b\lvert f(x)\rvert\,dx$ | 軸上的面積加軸下的面積 |

題目問「積分」，答帶號面積；題目問「圍成的面積」，答總面積。

算定積分目前有兩個辦法：用極限的定義，或者看出圖形是長方形、三角形、半圓這類有公式的形狀。

:::example ch4/4.3/3 用幾何公式算定積分
畫出每個定積分對應的區域，再用幾何公式求值：(a) $\int_1^34\,dx$　(b) $\int_0^3(x+2)\,dx$　(c) $\int_{-2}^2\sqrt{4-x^2}\,dx$

== 步驟
**a.**

- $y=4$ 是水平線，區域是長方形 :: $4\gt0$，積分等於面積。
- $\int_1^34\,dx=4\cdot(3-1)=8$ :: 高 $4$，寬 $2$。

**b.**

- $y=x+2$ 是直線，在 $x=0$ 高 $2$，在 $x=3$ 高 $5$ :: 在 $[0,3]$ 上都是正的。區域是梯形，兩條平行邊是鉛直的。
- $\int_0^3(x+2)\,dx=\frac12(2+5)\cdot3=\frac{21}2$ :: 梯形面積：（上底加下底）乘高除以 $2$。這裡的「高」是水平寬度 $3$。

**c.**

- $y=\sqrt{4-x^2}\Rightarrow y^2=4-x^2,\ y\ge0$ :: 兩邊平方。根號的值不是負的，要記得 $y\ge0$。
- $x^2+y^2=4,\ y\ge0$ :: 圓心在原點、半徑 $2$ 的**上半圓**。
- $\int_{-2}^2\sqrt{4-x^2}\,dx=\frac12\pi\cdot2^2=2\pi$ :: 從 $-2$ 到 $2$ 剛好涵蓋整個半圓。

== 圖形
<figure data-fig="geo" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 300 240" role="img" aria-label="(a) 長方形，面積 8" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M112.8 194.4L112.8 82.1L114.3 82.1L115.9 82.1L117.5 82.1L119.0 82.1L120.5 82.1L122.1 82.1L123.7 82.1L125.2 82.1L126.8 82.1L128.3 82.1L129.8 82.1L131.4 82.1L132.9 82.1L134.5 82.1L136.1 82.1L137.6 82.1L139.2 82.1L140.7 82.1L142.2 82.1L143.8 82.1L145.3 82.1L146.9 82.1L148.4 82.1L150.0 82.1L151.6 82.1L153.1 82.1L154.7 82.1L156.2 82.1L157.8 82.1L159.3 82.1L160.8 82.1L162.4 82.1L164.0 82.1L165.5 82.1L167.0 82.1L168.6 82.1L170.2 82.1L171.7 82.1L173.2 82.1L174.8 82.1L176.3 82.1L177.9 82.1L179.5 82.1L181.0 82.1L182.5 82.1L184.1 82.1L185.6 82.1L187.2 82.1L188.8 82.1L190.3 82.1L191.8 82.1L193.4 82.1L195.0 82.1L196.5 82.1L198.0 82.1L199.6 82.1L201.1 82.1L202.7 82.1L204.2 82.1L205.8 82.1L207.3 82.1L208.9 82.1L210.5 82.1L212.0 82.1L213.5 82.1L215.1 82.1L216.6 82.1L218.2 82.1L219.8 82.1L221.3 82.1L222.8 82.1L224.4 82.1L226.0 82.1L227.5 82.1L229.0 82.1L230.6 82.1L232.1 82.1L233.7 82.1L235.2 82.1L236.8 82.1L236.8 194.4Z" fill="#dfe7f5"/><path d="M26.0 194.4H274.0M50.8 214.0V26.0" stroke="#77716a" fill="none"/><path d="M112.8 194.4L112.8 82.1L236.8 82.1L236.8 194.4" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M112.8 194.4v4" stroke="#77716a"/><text x="113" y="211" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M236.8 194.4v4" stroke="#77716a"/><text x="237" y="211" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="45" y="86" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="175" y="142" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">8</text><text x="288" y="188" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="58" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">(a) 長方形，面積 8</div></div><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 300 240" role="img" aria-label="(b) 梯形，面積 21/2" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M50.8 194.4L50.8 138.2L53.1 137.2L55.5 136.1L57.8 135.1L60.1 134.0L62.4 133.0L64.8 131.9L67.1 130.9L69.4 129.8L71.7 128.8L74.1 127.7L76.4 126.7L78.7 125.6L81.0 124.6L83.3 123.5L85.7 122.5L88.0 121.4L90.3 120.4L92.7 119.3L95.0 118.2L97.3 117.2L99.6 116.1L102.0 115.1L104.3 114.0L106.6 113.0L108.9 111.9L111.2 110.9L113.6 109.8L115.9 108.8L118.2 107.7L120.5 106.7L122.9 105.6L125.2 104.6L127.5 103.5L129.8 102.5L132.2 101.4L134.5 100.4L136.8 99.3L139.2 98.3L141.5 97.2L143.8 96.1L146.1 95.1L148.4 94.0L150.8 93.0L153.1 91.9L155.4 90.9L157.8 89.8L160.1 88.8L162.4 87.7L164.7 86.7L167.0 85.6L169.4 84.6L171.7 83.5L174.0 82.5L176.3 81.4L178.7 80.4L181.0 79.3L183.3 78.3L185.6 77.2L188.0 76.2L190.3 75.1L192.6 74.1L195.0 73.0L197.3 71.9L199.6 70.9L201.9 69.8L204.2 68.8L206.6 67.7L208.9 66.7L211.2 65.6L213.5 64.6L215.9 63.5L218.2 62.5L220.5 61.4L222.8 60.4L225.2 59.3L227.5 58.3L229.8 57.2L232.1 56.2L234.5 55.1L236.8 54.1L236.8 194.4Z" fill="#dfe7f5"/><path d="M26.0 194.4H274.0M50.8 214.0V26.0" stroke="#77716a" fill="none"/><path d="M50.8 194.4L50.8 138.2L236.8 54.1L236.8 194.4" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M236.8 194.4v4" stroke="#77716a"/><text x="237" y="211" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="45" y="142" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="150" y="153" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">21/2</text><text x="229" y="52" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">高 5</text><text x="288" y="188" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="58" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">(b) 梯形，面積 21/2</div></div><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 300 219" role="img" aria-label="(c) 半圓，面積 2π" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M54.6 159.6L54.6 159.6L54.7 155.9L54.9 152.1L55.3 148.4L55.8 144.7L56.4 141.0L57.3 137.3L58.2 133.7L59.3 130.1L60.5 126.6L61.9 123.1L63.4 119.6L65.0 116.3L66.8 113.0L68.7 109.7L70.7 106.6L72.8 103.5L75.1 100.5L77.5 97.6L80.0 94.8L82.6 92.1L85.3 89.5L88.1 87.0L90.9 84.7L93.9 82.4L97.0 80.3L100.2 78.2L103.4 76.3L106.7 74.6L110.1 72.9L113.5 71.4L117.0 70.1L120.5 68.8L124.1 67.8L127.7 66.8L131.4 66.0L135.1 65.3L138.8 64.8L142.5 64.5L146.3 64.2L150.0 64.2L153.7 64.2L157.5 64.5L161.2 64.8L164.9 65.3L168.6 66.0L172.3 66.8L175.9 67.8L179.5 68.8L183.0 70.1L186.5 71.4L189.9 72.9L193.3 74.6L196.6 76.3L199.8 78.2L203.0 80.3L206.1 82.4L209.1 84.7L211.9 87.0L214.7 89.5L217.4 92.1L220.0 94.8L222.5 97.6L224.9 100.5L227.2 103.5L229.3 106.6L231.3 109.7L233.2 113.0L235.0 116.3L236.6 119.6L238.1 123.1L239.5 126.6L240.7 130.1L241.8 133.7L242.7 137.3L243.6 141.0L244.2 144.7L244.7 148.4L245.1 152.1L245.3 155.9L245.4 159.6Z" fill="#dfe7f5"/><path d="M26.0 159.6H274.0M150.0 193.0V26.0" stroke="#77716a" fill="none"/><path d="M54.6 159.6L54.7 155.9L54.9 152.1L55.3 148.4L55.8 144.7L56.4 141.0L57.3 137.3L58.2 133.7L59.3 130.1L60.5 126.6L61.9 123.1L63.4 119.6L65.0 116.3L66.8 113.0L68.7 109.7L70.7 106.6L72.8 103.5L75.1 100.5L77.5 97.6L80.0 94.8L82.6 92.1L85.3 89.5L88.1 87.0L90.9 84.7L93.9 82.4L97.0 80.3L100.2 78.2L103.4 76.3L106.7 74.6L110.1 72.9L113.5 71.4L117.0 70.1L120.5 68.8L124.1 67.8L127.7 66.8L131.4 66.0L135.1 65.3L138.8 64.8L142.5 64.5L146.3 64.2L150.0 64.2L153.7 64.2L157.5 64.5L161.2 64.8L164.9 65.3L168.6 66.0L172.3 66.8L175.9 67.8L179.5 68.8L183.0 70.1L186.5 71.4L189.9 72.9L193.3 74.6L196.6 76.3L199.8 78.2L203.0 80.3L206.1 82.4L209.1 84.7L211.9 87.0L214.7 89.5L217.4 92.1L220.0 94.8L222.5 97.6L224.9 100.5L227.2 103.5L229.3 106.6L231.3 109.7L233.2 113.0L235.0 116.3L236.6 119.6L238.1 123.1L239.5 126.6L240.7 130.1L241.8 133.7L242.7 137.3L243.6 141.0L244.2 144.7L244.7 148.4L245.1 152.1L245.3 155.9L245.4 159.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M54.6 159.6L245.4 159.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M54.6 159.6v4" stroke="#77716a"/><text x="55" y="177" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−2</text><path d="M245.4 159.6v4" stroke="#77716a"/><text x="245" y="177" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="172" y="121" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2π</text><text x="288" y="154" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="157" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">(c) 半圓，面積 2π</div></div></div></figure>

== 驗算與錯法
**驗算。**

- b 也可以拆成長方形加三角形：$3\cdot2+\frac12\cdot3\cdot3=6+4.5=10.5$。
- c 的半圓放在寬 $4$、高 $2$ 的長方形裡，面積 $2\pi\approx6.28$ 小於 $8$，合理。

**常見錯法。** c 寫成整個圓 $4\pi$。$\sqrt{\ }$ 只給上半部。看到 $\sqrt{r^2-x^2}$ 要先想半圓，再看上下限涵蓋多少。這一章還沒有 $\sqrt{4-x^2}$ 的反導函數公式，幾何是唯一的辦法。
:::

### 積分變數只是代號

定積分的值只和函數與上下限有關，用什麼字母沒有差別：
$$\int_0^3(x+2)\,dx=\int_0^3(t+2)\,dt=\frac{21}2$$
這種變數叫**啞變數**（dummy variable），和 $\sum$ 的序號 $i$ 一樣。

### 上下限的兩個約定

定積分的定義假設 $a\lt b$。把它推廣到其他情形會方便很多。

:::definition 4.6（兩個特殊定積分 Two special definite integrals）
1. 若 $f$ 在 $x=a$ 有定義，規定 $\int_a^af(x)\,dx=0$。
2. 若 $f$ 在 $[a,b]$ 可積，規定 $\int_b^af(x)\,dx=-\int_a^bf(x)\,dx$。
:::

第一條：寬度是 $0$，面積當然是 $0$。第二條：從右往左走，每個 $\Delta x$ 都是負的，所以整個變號。

:::example ch4/4.3/4 上下限相同或顛倒
計算：(a) $\int_\pi^\pi\sin x\,dx$　(b) $\int_3^0(x+2)\,dx$

== 步驟
- a. $\int_\pi^\pi\sin x\,dx=0$ :: 上下限相同，而且 $\sin x$ 在 $\pi$ 有定義。不用積分。
- b. $\int_3^0(x+2)\,dx=-\int_0^3(x+2)\,dx$ :: 下限比上限大。對調上下限，前面加負號。
- $=-\frac{21}2$ :: 例題 3 的 b 已經算過 $\int_0^3(x+2)\,dx=\frac{21}2$。

== 為什麼負的不奇怪
$x+2$ 在 $[0,3]$ 上是正的，答案卻是負的。負號來自方向，不是來自函數。電流一直是正的，但時間倒著算，電量就是減少的。

== 驗算與錯法
**驗算。** b 取 $n=3$ 等分、從 $3$ 走到 $0$：$\Delta x=-1$，中點高度 $4.5,3.5,2.5$，和是 $10.5\times(-1)=-10.5$。直線用中點算剛好精確。

**常見錯法。** 說「函數是正的，所以積分一定是正的」。這句話要加條件「下限小於上限」。
:::

### 定積分的性質

:::theorem 4.6（區間加法性質 Additive interval property）
如果 $f$ 在 $a$、$b$、$c$ 決定的三個閉區間上都可積，那麼
$$\int_a^bf(x)\,dx=\int_a^cf(x)\,dx+\int_c^bf(x)\,dx$$
:::

$c$ 在 $a$、$b$ 中間時，就是把區域從 $x=c$ 切成兩塊；切線的面積是 $0$，不會多算。有了定義 4.6，$c$ 在外面也成立。例如 $a=0$、$b=1$、$c=3$：$\int_0^3+\int_3^1=\int_0^3-\int_1^3=\int_0^1$。

這條性質最常用在絕對值和分段函數：在換公式的地方切開。

:::example ch4/4.3/5 絕對值要切開
計算 $\int_{-1}^1|x|\,dx$。

== 步驟
- $|x|=\begin{cases}-x,&x\lt0\\x,&x\ge0\end{cases}$ :: 絕對值在 $x=0$ 換公式。
- $\int_{-1}^1|x|\,dx=\int_{-1}^0-x\,dx+\int_0^1x\,dx$ :: 定理 4.6，在 $c=0$ 切開。每一段只剩一個公式。
- $\int_{-1}^0-x\,dx=\frac12\cdot1\cdot1=\frac12$ :: 三角形，底 $1$、高 $1$。$x\lt0$ 時 $-x$ 是正的。
- $\int_0^1x\,dx=\frac12$ :: 右邊的三角形，大小相同。
- $\int_{-1}^1|x|\,dx=\frac12+\frac12=1$ :: 相加。

== 圖形
<figure data-fig="abs" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 360 230" role="img" aria-label="y = |x|：兩個三角形，各是 1/2" style="width:100%;max-width:400px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M70.0 177.0L70.0 69.2L71.4 70.5L72.8 71.8L74.1 73.2L75.5 74.5L76.9 75.9L78.2 77.2L79.6 78.6L81.0 79.9L82.4 81.3L83.8 82.6L85.1 84.0L86.5 85.3L87.9 86.7L89.2 88.0L90.6 89.4L92.0 90.7L93.4 92.1L94.8 93.4L96.1 94.8L97.5 96.1L98.9 97.5L100.2 98.8L101.6 100.2L103.0 101.5L104.4 102.9L105.7 104.2L107.1 105.6L108.5 106.9L109.9 108.3L111.2 109.6L112.6 111.0L114.0 112.3L115.4 113.7L116.8 115.0L118.1 116.3L119.5 117.7L120.9 119.0L122.2 120.4L123.6 121.7L125.0 123.1L126.4 124.4L127.8 125.8L129.1 127.1L130.5 128.5L131.9 129.8L133.2 131.2L134.6 132.5L136.0 133.9L137.4 135.2L138.8 136.6L140.1 137.9L141.5 139.3L142.9 140.6L144.2 142.0L145.6 143.3L147.0 144.7L148.4 146.0L149.8 147.4L151.1 148.7L152.5 150.1L153.9 151.4L155.2 152.8L156.6 154.1L158.0 155.5L159.4 156.8L160.8 158.2L162.1 159.5L163.5 160.8L164.9 162.2L166.2 163.5L167.6 164.9L169.0 166.2L170.4 167.6L171.8 168.9L173.1 170.3L174.5 171.6L175.9 173.0L177.2 174.3L178.6 175.7L180.0 177.0L180.0 177.0Z" fill="#dfe7f5"/><path d="M180.0 177.0L180.0 177.0L181.4 175.7L182.8 174.3L184.1 173.0L185.5 171.6L186.9 170.3L188.2 168.9L189.6 167.6L191.0 166.2L192.4 164.9L193.7 163.5L195.1 162.2L196.5 160.8L197.9 159.5L199.2 158.2L200.6 156.8L202.0 155.5L203.4 154.1L204.8 152.8L206.1 151.4L207.5 150.1L208.9 148.7L210.2 147.4L211.6 146.0L213.0 144.7L214.4 143.3L215.8 142.0L217.1 140.6L218.5 139.3L219.9 137.9L221.2 136.6L222.6 135.2L224.0 133.9L225.4 132.5L226.8 131.2L228.1 129.8L229.5 128.5L230.9 127.1L232.3 125.8L233.6 124.4L235.0 123.1L236.4 121.7L237.8 120.4L239.1 119.0L240.5 117.7L241.9 116.3L243.3 115.0L244.6 113.7L246.0 112.3L247.4 111.0L248.8 109.6L250.1 108.3L251.5 106.9L252.9 105.6L254.3 104.2L255.6 102.9L257.0 101.5L258.4 100.2L259.8 98.8L261.1 97.5L262.5 96.1L263.9 94.8L265.2 93.4L266.6 92.1L268.0 90.7L269.4 89.4L270.8 88.0L272.1 86.7L273.5 85.3L274.9 84.0L276.2 82.6L277.6 81.3L279.0 79.9L280.4 78.6L281.8 77.2L283.1 75.9L284.5 74.5L285.9 73.2L287.3 71.8L288.6 70.5L290.0 69.2L290.0 177.0Z" fill="#dfe7f5"/><path d="M26.0 177.0H334.0M180.0 204.0V26.0" stroke="#77716a" fill="none"/><path d="M42.5 42.2L180.0 177.0L317.5 42.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M70.0 177.0L70.0 69.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M290.0 177.0L290.0 69.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M70.0 177.0v4" stroke="#77716a"/><text x="70" y="194" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><path d="M290.0 177.0v4" stroke="#77716a"/><text x="290" y="194" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="101" y="153" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1/2</text><text x="259" y="153" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1/2</text><text x="227" y="115" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="133" y="115" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = −x</text><text x="348" y="171" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="187" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">y = |x|：兩個三角形，各是 1/2</div></div></div></figure>

== 驗算與錯法
**驗算。** 兩個三角形可以拼成一個邊長 $1$ 的正方形，面積 $1$。

**常見錯法。** 忽略絕對值，算 $\int_{-1}^1x\,dx=0$。或者整段都用 $-x$，也得到 $0$。被積函數是正的，積分不可能是 $0$，由此就能發現錯誤。
:::

:::theorem 4.7（定積分的性質 Properties of definite integrals）
如果 $f$、$g$ 在 $[a,b]$ 可積，$k$ 是常數，那麼 $kf$ 和 $f\pm g$ 也可積，而且
1. $\int_a^bkf(x)\,dx=k\int_a^bf(x)\,dx$
2. $\int_a^b[f(x)\pm g(x)]\,dx=\int_a^bf(x)\,dx\pm\int_a^bg(x)\,dx$
:::

性質 2 可以用在任意有限多個函數。它們都來自 $\sum$ 的同名性質，取極限後保留下來。乘積仍然不能拆。

:::example ch4/4.3/6 用已知的積分組合
已知 $\int_1^3x^2\,dx=\frac{26}3$、$\int_1^3x\,dx=4$、$\int_1^3dx=2$，計算 $\int_1^3(-x^2+4x-3)\,dx$。

== 步驟
- $\int_1^3(-x^2+4x-3)\,dx$ $=\int_1^3(-x^2)\,dx+\int_1^34x\,dx+\int_1^3(-3)\,dx$ :: 性質 2，逐項拆開。三個積分的上下限都相同。
- $=-\int_1^3x^2\,dx+4\int_1^3x\,dx-3\int_1^3dx$ :: 性質 1，提出常數。
- $=-\frac{26}3+4(4)-3(2)$ :: 代入已知的值。
- $=-\frac{26}3+10=\frac43$ :: $10=\frac{30}3$。

== 圖形
<figure data-fig="par13" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 360 230" role="img" aria-label="y = −x² + 4x − 3 的拱形" style="width:100%;max-width:400px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M128.7 167.4L128.7 167.4L130.6 162.2L132.6 157.1L134.6 152.2L136.6 147.5L138.5 142.8L140.5 138.3L142.5 133.9L144.5 129.7L146.4 125.5L148.4 121.5L150.4 117.7L152.4 114.0L154.3 110.4L156.3 106.9L158.3 103.5L160.3 100.3L162.2 97.3L164.2 94.3L166.2 91.5L168.2 88.8L170.1 86.3L172.1 83.9L174.1 81.6L176.1 79.4L178.0 77.4L180.0 75.5L182.0 73.7L183.9 72.1L185.9 70.6L187.9 69.2L189.9 67.9L191.8 66.8L193.8 65.9L195.8 65.0L197.8 64.3L199.7 63.7L201.7 63.2L203.7 62.9L205.7 62.7L207.6 62.6L209.6 62.7L211.6 62.9L213.6 63.2L215.5 63.7L217.5 64.3L219.5 65.0L221.5 65.9L223.4 66.8L225.4 67.9L227.4 69.2L229.4 70.6L231.3 72.1L233.3 73.7L235.3 75.5L237.3 77.4L239.2 79.4L241.2 81.6L243.2 83.9L245.2 86.3L247.1 88.8L249.1 91.5L251.1 94.3L253.1 97.3L255.0 100.3L257.0 103.5L259.0 106.9L260.9 110.4L262.9 114.0L264.9 117.7L266.9 121.5L268.8 125.5L270.8 129.7L272.8 133.9L274.8 138.3L276.7 142.8L278.7 147.5L280.7 152.2L282.7 157.1L284.6 162.2L286.6 167.4L286.6 167.4Z" fill="#dfe7f5"/><path d="M26.0 167.4H334.0M49.7 204.0V26.0" stroke="#77716a" fill="none"/><path d="M118.4 196.3L120.6 189.7L122.9 183.3L125.1 177.0L127.3 170.9L129.6 165.0L131.8 159.2L134.0 153.6L136.2 148.2L138.5 142.9L140.7 137.9L142.9 132.9L145.2 128.2L147.4 123.6L149.6 119.1L151.9 114.9L154.1 110.8L156.3 106.9L158.6 103.1L160.8 99.5L163.0 96.1L165.3 92.8L167.5 89.7L169.7 86.8L171.9 84.0L174.2 81.4L176.4 79.0L178.6 76.8L180.9 74.7L183.1 72.8L185.3 71.0L187.6 69.4L189.8 68.0L192.0 66.7L194.3 65.7L196.5 64.7L198.7 64.0L200.9 63.4L203.2 63.0L205.4 62.7L207.6 62.6L209.9 62.7L212.1 63.0L214.3 63.4L216.6 64.0L218.8 64.7L221.0 65.7L223.3 66.7L225.5 68.0L227.7 69.4L230.0 71.0L232.2 72.8L234.4 74.7L236.6 76.8L238.9 79.0L241.1 81.4L243.3 84.0L245.6 86.8L247.8 89.7L250.0 92.8L252.3 96.1L254.5 99.5L256.7 103.1L259.0 106.9L261.2 110.8L263.4 114.9L265.6 119.1L267.9 123.6L270.1 128.2L272.3 132.9L274.6 137.9L276.8 142.9L279.0 148.2L281.3 153.6L283.5 159.2L285.7 165.0L288.0 170.9L290.2 177.0L292.4 183.3L294.7 189.7L296.9 196.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M128.7 167.4L128.7 62.6L286.6 62.6L286.6 167.4" stroke="#6d685d" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M128.7 167.4L207.6 62.6L286.6 167.4" stroke="#1a6b4a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M128.7 167.4v4" stroke="#77716a"/><text x="129" y="184" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M207.6 167.4v4" stroke="#77716a"/><text x="208" y="184" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><path d="M286.6 167.4v4" stroke="#77716a"/><text x="287" y="184" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="44" y="67" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><circle cx="207.6" cy="62.6" r="4" fill="#c0392b"/><text x="208" y="125" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4/3</text><text x="208" y="54" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">(2, 1)</text><text x="348" y="161" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="57" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">y = −x² + 4x − 3 的拱形</div></div></div></figure>

$-x^2+4x-3=-(x-1)(x-3)$，在 $[1,3]$ 上非負，頂點 $(2,1)$。所以 $\frac43$ 也是拱形的面積。它小於外接長方形 $2\cdot1=2$，大於內接三角形 $\frac12\cdot2\cdot1=1$，合理。

== 驗算與錯法
**驗算。** 對稱軸是 $x=2$，令 $w=x-2$，函數是 $1-w^2$，$w$ 從 $-1$ 到 $1$。取 $4$ 段中點：$w=\pm0.25,\pm0.75$，高 $0.9375,0.4375$，和是 $0.5\cdot2(0.9375+0.4375)=1.375$，靠近 $1.333$。

**常見錯法。** 把 $\int_1^3(-3)\,dx$ 寫成 $-3$。常數也要乘寬度：$-3\cdot2=-6$。
:::

:::theorem 4.8（不等關係的保留 Preservation of inequality）
1. 若 $f$ 在 $[a,b]$ 可積且非負，則 $0\le\int_a^bf(x)\,dx$。
2. 若 $f$、$g$ 在 $[a,b]$ 可積，且每一點都有 $f(x)\le g(x)$，則
$$\int_a^bf(x)\,dx\le\int_a^bg(x)\,dx$$
:::

第二條的理由：$g-f\ge0$，由第一條 $\int_a^b(g-f)\,dx\ge0$，再用定理 4.7 拆開。

**用途：不用算也能估計。** 若 $m\le f(x)\le M$，則 $m(b-a)\le\int_a^bf(x)\,dx\le M(b-a)$。例如 $1\le\sqrt{1+x^4}\le\sqrt2$ 在 $[0,1]$ 成立，所以 $1\le\int_0^1\sqrt{1+x^4}\,dx\le1.415$。

### 把極限認成定積分

考試常常倒過來問：給你一個和的極限，要認出它是哪個定積分。

:::strategy 和的極限變成定積分
先確認 $f$ 在 $[0,1]$ 上可積，最常見的是**連續**。

1. 從每一項裡**提出 $\frac1n$**，它是 $\Delta x$，會變成 $dx$。
2. 剩下的部分寫成 $\frac in$ 的函數。$\frac in$ 變成 $x$。
3. 下限是第一項的 $\frac in$ 的極限，上限是最後一項的 $\frac in$ 的極限。$i$ 從 $1$ 到 $n$ 時就是 $0$ 到 $1$。
4. 得到 $\lim_{n\to\infty}\frac1n\sum_{i=1}^nf\!\left(\frac in\right)=\int_0^1f(x)\,dx$。
:::

例如 $\lim_{n\to\infty}\sum_{i=1}^n\frac{i^2}{n^3}=\lim_{n\to\infty}\frac1n\sum_{i=1}^n\left(\frac in\right)^2=\int_0^1x^2\,dx=\frac13$。提不出 $\frac1n$，或者剩下的不是只含 $\frac in$，就要再整理。

:::quiz 4.3 觀念
$\int_0^{2\pi}\sin x\,dx=0$ 表示什麼？
- [ ] $\sin x$ 和 $x$ 軸沒有圍出面積 :: 有，兩塊各是 $2$，總面積 $4$。
- [x] 軸上方和軸下方的面積相等，正負抵消 :: 對。定積分是帶號面積。
- [ ] $\sin x$ 在 $[0,2\pi]$ 不可積 :: 它連續，一定可積。積分是 $0$ 不等於不存在。
- [ ] $\sin x$ 在 $[0,2\pi]$ 上處處是 $0$ :: 積分為 $0$ 推不出函數為 $0$，除非函數不變號而且連續。
:::

:::quiz 4.3 計算
已知 $\int_0^5f\,dx=10$、$\int_0^2f\,dx=4$，則 $\int_5^22f(x)\,dx=$？
- [ ] $12$ :: $\int_2^5f=6$，乘 $2$ 是 $12$。但這裡是從 $5$ 到 $2$，方向相反。
- [ ] $-6$ :: 方向對了，忘了乘 $2$。
- [x] $-12$ :: 對。$\int_2^5f=10-4=6$，對調變號，再乘 $2$。
- [ ] $28$ :: 把兩個積分相加了。$[2,5]$ 是相減得到的。
:::

:::quiz 4.3 觀念
哪一個敘述正確？
- [ ] 可積的函數一定連續 :: 反例：$\lfloor x\rfloor$ 在 $[0,2]$ 可積，但在 $1$ 不連續。
- [x] 在 $[a,b]$ 連續的函數一定可積 :: 對，這是定理 4.4。
- [ ] 有定義就可積 :: 反例：有理數取 $1$、無理數取 $0$ 的函數。
- [ ] 段數 $n\to\infty$ 就保證 $\|\Delta\|\to0$ :: 反例：每次都只切左半邊，右半段永遠是 $\frac12$ 寬。
:::

:::quiz 4.3 讀式
$\lim_{n\to\infty}\sum_{i=1}^n\frac3n\sqrt{1+\frac{3i}n}$ 等於哪個定積分？
- [ ] $\int_0^1\sqrt{1+x}\,dx$ :: 寬度是 $\frac3n$，區間長度是 $3$，不是 $1$。
- [ ] $\int_1^4\sqrt{1+x}\,dx$ :: 如果 $x$ 從 $1$ 開始，根號裡就已經是 $x$，不能再加 $1$。
- [ ] $3\int_0^3\sqrt{1+x}\,dx$ :: $\frac3n$ 整個是 $\Delta x$，不能又提出一個 $3$。
- [x] $\int_0^3\sqrt{1+x}\,dx$ :: 對。$\Delta x=\frac3n$，$c_i=\frac{3i}n$ 從 $0$ 走到 $3$。寫成 $\int_1^4\sqrt x\,dx$ 也對。
:::

## 微積分基本定理 {#s44 4.4}

:::why
水廠的流量計每一刻都給出流率 $r(t)$（公升/分）。你想知道一小時進了多少水。照 4.3 節，要把時間切細、流率乘時間、加總、取極限。

但是如果水槽有水位刻度，你只要看「最後的水量減最初的水量」就好，中間怎麼流完全不用管。微積分基本定理說的就是這件事：**變化率的總和，等於總量的頭尾差**。它讓你不用再算黎曼和。
:::

:::video 4.4
:::

### 微分和積分為什麼會互相抵消

切線的斜率從 $\frac{\Delta y}{\Delta x}$ 開始，是**除法**。曲線下的面積從「高乘 $\Delta x$」開始，是**乘法**。乘和除本來就互為反運算。牛頓和萊布尼茲各自發現：取了極限以後，這個關係仍然成立。

看圖。令 $A(x)$ 是曲線下從左端累積到 $x$ 的面積。$x$ 往右移一小步 $h$，多出來的是一條細長條：

<figure data-fig="strip" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 420 250" role="img" aria-label="細長條的面積大約是 f(x)·h" style="width:100%;max-width:460px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M87.3 200.7L87.3 76.9L89.5 76.6L91.7 76.2L93.9 76.0L96.1 75.8L98.4 75.6L100.6 75.5L102.8 75.5L105.0 75.5L107.2 75.6L109.4 75.7L111.6 75.9L113.8 76.1L116.0 76.4L118.2 76.8L120.4 77.2L122.6 77.6L124.8 78.1L127.0 78.7L129.2 79.3L131.4 79.9L133.6 80.6L135.8 81.3L138.0 82.1L140.2 83.0L142.4 83.8L144.6 84.7L146.8 85.6L149.0 86.6L151.3 87.6L153.5 88.6L155.7 89.7L157.9 90.8L160.1 91.9L162.3 93.0L164.5 94.2L166.7 95.3L168.9 96.5L171.1 97.7L173.3 98.9L175.5 100.1L177.7 101.3L179.9 102.5L182.1 103.7L184.3 104.9L186.5 106.1L188.7 107.3L190.9 108.5L193.1 109.6L195.3 110.8L197.5 111.9L199.7 113.0L201.9 114.0L204.2 115.1L206.4 116.1L208.6 117.1L210.8 118.1L213.0 119.0L215.2 119.9L217.4 120.7L219.6 121.5L221.8 122.3L224.0 123.0L226.2 123.7L228.4 124.3L230.6 124.9L232.8 125.5L235.0 125.9L237.2 126.4L239.4 126.8L241.6 127.1L243.8 127.4L246.0 127.6L248.2 127.7L250.4 127.9L252.6 127.9L254.8 127.9L257.1 127.8L259.3 127.7L261.5 127.6L263.7 127.3L263.7 200.7Z" fill="#dfe7f5"/><path d="M263.7 200.7L263.7 127.3L264.0 127.3L264.3 127.3L264.7 127.2L265.0 127.2L265.3 127.1L265.7 127.1L266.0 127.1L266.4 127.0L266.7 127.0L267.0 126.9L267.4 126.9L267.7 126.8L268.0 126.8L268.4 126.7L268.7 126.6L269.0 126.6L269.4 126.5L269.7 126.5L270.0 126.4L270.4 126.3L270.7 126.3L271.0 126.2L271.4 126.2L271.7 126.1L272.1 126.0L272.4 125.9L272.7 125.9L273.1 125.8L273.4 125.7L273.7 125.7L274.1 125.6L274.4 125.5L274.7 125.4L275.1 125.4L275.4 125.3L275.7 125.2L276.1 125.1L276.4 125.0L276.7 124.9L277.1 124.9L277.4 124.8L277.8 124.7L278.1 124.6L278.4 124.5L278.8 124.4L279.1 124.3L279.4 124.2L279.8 124.1L280.1 124.0L280.4 123.9L280.8 123.8L281.1 123.7L281.4 123.6L281.8 123.5L282.1 123.4L282.4 123.3L282.8 123.2L283.1 123.1L283.5 123.0L283.8 122.9L284.1 122.8L284.5 122.7L284.8 122.6L285.1 122.5L285.5 122.4L285.8 122.3L286.1 122.1L286.5 122.0L286.8 121.9L287.1 121.8L287.5 121.7L287.8 121.6L288.2 121.4L288.5 121.3L288.8 121.2L289.2 121.1L289.5 120.9L289.8 120.8L290.2 120.7L290.5 120.6L290.5 200.7Z" fill="#f7e3bd"/><path d="M26.0 200.7H394.0M56.7 224.0V26.0" stroke="#77716a" fill="none"/><path d="M87.3 76.9L90.8 76.4L94.2 76.0L97.7 75.7L101.1 75.5L104.6 75.5L108.0 75.6L111.5 75.9L114.9 76.3L118.4 76.8L121.8 77.5L125.3 78.2L128.7 79.1L132.2 80.2L135.6 81.3L139.1 82.5L142.5 83.9L146.0 85.3L149.4 86.8L152.9 88.4L156.3 90.0L159.8 91.8L163.2 93.5L166.7 95.3L170.1 97.2L173.6 99.0L177.0 100.9L180.5 102.8L183.9 104.7L187.4 106.6L190.8 108.4L194.3 110.2L197.7 112.0L201.2 113.7L204.6 115.3L208.1 116.9L211.5 118.4L215.0 119.8L218.4 121.1L221.9 122.3L225.3 123.4L228.8 124.4L232.2 125.3L235.7 126.1L239.1 126.7L242.6 127.2L246.0 127.6L249.5 127.8L252.9 127.9L256.4 127.9L259.8 127.7L263.3 127.4L266.7 127.0L270.2 126.4L273.6 125.7L277.1 124.9L280.5 123.9L284.0 122.9L287.4 121.7L290.9 120.4L294.3 119.0L297.8 117.6L301.2 116.0L304.7 114.4L308.1 112.8L311.6 111.0L315.0 109.2L318.5 107.4L321.9 105.5L325.4 103.7L328.8 101.8L332.3 99.9L335.7 98.0L339.2 96.2L342.6 94.3L346.1 92.6L349.5 90.8L353.0 89.1L356.4 87.5L359.9 86.0L363.3 84.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M263.7 200.7L263.7 127.3L290.5 127.3L290.5 200.7" stroke="#a86b07" stroke-width="2.4" fill="none"/><path d="M87.3 200.7L87.3 76.9" stroke="#6d685d" stroke-width="2.4" fill="none"/><path d="M263.7 200.7v4" stroke="#77716a"/><text x="264" y="218" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><path d="M290.5 200.7v4" stroke="#77716a"/><text x="290" y="218" font-size="12" font-weight="600" fill="#6d685d" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x + h</text><text x="172" y="154" font-size="15" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">面積 A(x)</text><text x="300" y="154" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">多出來的部分</text><text x="258" y="180" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">高 f(x)</text><text x="319" y="86" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = f(x)</text><text x="408" y="195" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="64" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">細長條的面積大約是 f(x)·h</div></div></div></figure>

$$A(x+h)-A(x)\approx f(x)\cdot h\quad\Rightarrow\quad\frac{A(x+h)-A(x)}h\approx f(x)$$

$h\to0$ 時，左邊是 $A'(x)$。所以**面積函數的導數就是曲線的高度**，$A$ 是 $f$ 的反導函數。

:::theorem 4.9（微積分基本定理 The Fundamental Theorem of Calculus）
如果 $f$ 在 $[a,b]$ **連續**，$F$ 是 $f$ 在 $[a,b]$ 上的一個反導函數，那麼
$$\int_a^bf(x)\,dx=F(b)-F(a)$$
:::

:::proof 把頭尾差拆成很多小段
任取分割 $a=x_0\lt x_1\lt\cdots\lt x_n=b$。同時加減中間各點的 $F$ 值：
$$F(b)-F(a)=\sum_{i=1}^n\left[F(x_i)-F(x_{i-1})\right]$$
$F$ 可微，由均值定理（3.2），每一段裡都有一點 $c_i$ 使得
$$F(x_i)-F(x_{i-1})=F'(c_i)\Delta x_i=f(c_i)\Delta x_i$$
因此
$$F(b)-F(a)=\sum_{i=1}^nf(c_i)\Delta x_i$$
右邊是一個黎曼和。左邊和分割無關。$f$ 連續所以可積，令 $\|\Delta\|\to0$，右邊趨近 $\int_a^bf(x)\,dx$，左邊不變，兩邊相等。
:::

有兩個條件：

- **$f$ 在整個 $[a,b]$ 連續。** 少了會出大錯，見下方的警告。
- **$F'=f$ 在整個 $[a,b]$ 成立。** 中間不能有斷點。

:::strategy 使用微積分基本定理
1. 只要找得到 $f$ 的反導函數，就不必再算和的極限。
2. 用這個記號：$\int_a^bf(x)\,dx=\Big[F(x)\Big]_a^b=F(b)-F(a)$。例如
$$\int_1^3x^3\,dx=\left[\frac{x^4}4\right]_1^3=\frac{81}4-\frac14=20$$
3. 不必寫 $C$，因為它會消掉：$[F(b)+C]-[F(a)+C]=F(b)-F(a)$。
:::

:::warn 被積函數在區間裡斷掉，公式不能用
下面的算式每一步看起來都很正常，答案卻是錯的：
$$\int_{-1}^1\frac1{x^2}\,dx=\left[-\frac1x\right]_{-1}^1=-1-1=-2$$
$\frac1{x^2}$ 永遠是正的，積分不可能是 $-2$。問題出在 $x=0$：函數在那裡沒有定義而且無界，$-\frac1x$ 也不是整段 $[-1,1]$ 的反導函數。這個定積分不存在（8.8 節會用瑕積分處理）。

**代公式之前，先看分母在 $[a,b]$ 裡有沒有變成 $0$。** $\tan x$、$\sec x$ 要檢查 $\pm\frac\pi2$、$\pm\frac{3\pi}2$ 等所有 $\cos x=0$ 的點。
:::

### 講義例題

:::example ch4/4.4/1 三個基本計算
計算：(a) $\int_1^2(x^2-3)\,dx$　(b) $\int_1^43\sqrt x\,dx$　(c) $\int_0^{\pi/4}\sec^2x\,dx$

== 步驟
**a.**

- $\int_1^2(x^2-3)\,dx=\left[\frac{x^3}3-3x\right]_1^2$ :: 多項式處處連續，可以用定理。逐項找反導函數。
- $=\left(\frac83-6\right)-\left(\frac13-3\right)$ :: 先代上限 $2$，再減去代下限 $1$ 的**整個**結果。
- $=-\frac{10}3+\frac83=-\frac23$ :: 減負數變加。

**b.**

- $\int_1^43\sqrt x\,dx=3\int_1^4x^{1/2}\,dx$ :: 提出 $3$，改寫成次方。$\sqrt x$ 在 $[1,4]$ 連續。
- $=3\left[\frac{x^{3/2}}{3/2}\right]_1^4=\left[2x^{3/2}\right]_1^4$ :: $3\cdot\frac23=2$。
- $=2(4)^{3/2}-2(1)^{3/2}=16-2=14$ :: $4^{3/2}=(\sqrt4)^3=8$。

**c.**

- $\int_0^{\pi/4}\sec^2x\,dx=\left[\tan x\right]_0^{\pi/4}$ :: $\cos x$ 在 $\left[0,\frac\pi4\right]$ 不為 $0$，$\sec^2x$ 連續。$\tan x$ 的導數是 $\sec^2x$。
- $=\tan\frac\pi4-\tan0=1-0=1$ :: 代入特殊角。

== 先估計大小
- a：$x^2-3$ 在 $x=1$ 是 $-2$，在 $x=2$ 是 $1$，大部分是負的，答案 $-\frac23$ 合理。
- b：高度從 $3$ 到 $6$，寬 $3$，答案應在 $9$ 和 $18$ 之間。
- c：高度從 $1$ 到 $2$，寬約 $0.785$，答案應在 $0.785$ 和 $1.571$ 之間。

這是定理 4.8 的用法，花五秒就能抓到大錯。

== 驗算與錯法
**驗算。** 微分反導函數：$\left(\frac{x^3}3-3x\right)'=x^2-3$，$\left(2x^{3/2}\right)'=3x^{1/2}$，$(\tan x)'=\sec^2x$。

**常見錯法。** a 的減號只管到第一項：$\frac83-6-\frac13-3=-\frac{20}3$。代下限的結果要先用括號包起來。
:::

:::example ch4/4.4/2 含絕對值的定積分
計算 $\int_0^2|2x-1|\,dx$。

== 步驟
- $2x-1=0\Rightarrow x=\frac12$ :: 絕對值在裡面變號的地方換公式。$\frac12$ 在 $[0,2]$ 裡面，要切開。
- $|2x-1|=\begin{cases}-(2x-1),&x\lt\frac12\\2x-1,&x\ge\frac12\end{cases}$ :: 左邊代 $x=0$，$2x-1=-1$ 是負的，要變號。
- $\int_0^2|2x-1|\,dx$ $=\int_0^{1/2}(1-2x)\,dx+\int_{1/2}^2(2x-1)\,dx$ :: 區間加法性質。
- $=\left[x-x^2\right]_0^{1/2}+\left[x^2-x\right]_{1/2}^2$ :: 各自找反導函數。
- $=\left(\frac12-\frac14\right)-0+(4-2)-\left(\frac14-\frac12\right)$ :: 代上下限。
- $=\frac14+2+\frac14=\frac52$ :: 相加。

== 圖形
<figure data-fig="abs2" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 340 260" role="img" aria-label="y = |2x − 1| 在 x = 1/2 轉折" style="width:100%;max-width:380px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M58.0 208.6L58.0 157.9L111.3 208.6Z" fill="#f7e3bd"/><path d="M111.3 208.6L271.3 56.4L271.3 208.6Z" fill="#dfe7f5"/><path d="M26.0 208.6H314.0M58.0 234.0V26.0" stroke="#77716a" fill="none"/><path d="M36.7 137.6L111.3 208.6L287.3 41.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M271.3 208.6L271.3 56.4" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M111.3 208.6v4" stroke="#77716a"/><text x="111" y="226" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1/2</text><path d="M271.3 208.6v4" stroke="#77716a"/><text x="271" y="226" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="52" y="162" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="52" y="60" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="75" y="197" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1/4</text><text x="223" y="168" font-size="16" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">9/4</text><text x="197" y="113" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = 2x − 1</text><text x="328" y="203" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="65" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">y = |2x − 1| 在 x = 1/2 轉折</div></div></div></figure>

左邊三角形：底 $\frac12$、高 $1$，面積 $\frac14$。右邊三角形：底 $\frac32$、高 $3$，面積 $\frac94$。合計 $\frac{10}4=\frac52$。

== 驗算與錯法
**驗算。** 上面的三角形面積和積分結果相同。

**常見錯法一。** 直接積 $2x-1$：$\left[x^2-x\right]_0^2=2$。左邊的 $\frac14$ 被當成負的扣掉了。

**常見錯法二。** 寫 $\left|\int_0^2(2x-1)\,dx\right|=2$。絕對值要在積分**之前**取。
:::

:::example ch4/4.4/3 用基本定理求面積
求 $y=2x^2-3x+2$ 的圖形、$x$ 軸、直線 $x=0$ 和 $x=2$ 圍成的面積。

== 步驟
- $(-3)^2-4(2)(2)=-7\lt0$，且首項係數 $2\gt0$ :: 判別式是負的，拋物線不碰 $x$ 軸，開口向上，所以 $y\gt0$。
- $\text{面積}=\int_0^2(2x^2-3x+2)\,dx$ :: 函數非負而且連續，定理 4.5 說積分就是面積。
- $=\left[\frac{2x^3}3-\frac{3x^2}2+2x\right]_0^2$ :: 逐項找反導函數。
- $=\left(\frac{16}3-6+4\right)-0$ :: 代入 $x=2$ 和 $x=0$。
- $=\frac{10}3$ :: $\frac{16}3-2=\frac{10}3$。

== 圖形
<figure data-fig="quad" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 340 270" role="img" aria-label="y = 2x² − 3x + 2 全部在 x 軸上方" style="width:100%;max-width:380px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M65.7 219.8L65.7 139.0L68.2 142.0L70.7 144.9L73.2 147.7L75.7 150.3L78.1 152.9L80.6 155.4L83.1 157.8L85.6 160.0L88.1 162.2L90.6 164.3L93.0 166.2L95.5 168.1L98.0 169.9L100.5 171.5L103.0 173.1L105.4 174.6L107.9 175.9L110.4 177.2L112.9 178.3L115.4 179.4L117.9 180.4L120.3 181.2L122.8 182.0L125.3 182.6L127.8 183.2L130.3 183.6L132.8 184.0L135.2 184.3L137.7 184.4L140.2 184.5L142.7 184.4L145.2 184.3L147.7 184.0L150.1 183.6L152.6 183.2L155.1 182.6L157.6 182.0L160.1 181.2L162.6 180.4L165.0 179.4L167.5 178.3L170.0 177.2L172.5 175.9L175.0 174.6L177.4 173.1L179.9 171.5L182.4 169.9L184.9 168.1L187.4 166.2L189.9 164.3L192.3 162.2L194.8 160.0L197.3 157.8L199.8 155.4L202.3 152.9L204.8 150.3L207.2 147.7L209.7 144.9L212.2 142.0L214.7 139.0L217.2 136.0L219.7 132.8L222.1 129.5L224.6 126.1L227.1 122.6L229.6 119.1L232.1 115.4L234.6 111.6L237.0 107.7L239.5 103.7L242.0 99.6L244.5 95.4L247.0 91.1L249.4 86.8L251.9 82.3L254.4 77.7L256.9 73.0L259.4 68.2L261.9 63.3L264.3 58.3L264.3 219.8Z" fill="#dfe7f5"/><path d="M26.0 219.8H314.0M65.7 244.0V26.0" stroke="#77716a" fill="none"/><path d="M40.9 103.7L43.8 108.4L46.8 113.0L49.7 117.4L52.7 121.7L55.6 125.9L58.5 129.9L61.5 133.7L64.4 137.4L67.4 141.0L70.3 144.5L73.3 147.8L76.2 150.9L79.1 153.9L82.1 156.8L85.0 159.5L88.0 162.1L90.9 164.6L93.9 166.9L96.8 169.0L99.7 171.0L102.7 172.9L105.6 174.7L108.6 176.3L111.5 177.7L114.4 179.0L117.4 180.2L120.3 181.2L123.3 182.1L126.2 182.9L129.2 183.5L132.1 183.9L135.0 184.2L138.0 184.4L140.9 184.4L143.9 184.3L146.8 184.1L149.8 183.7L152.7 183.2L155.6 182.5L158.6 181.7L161.5 180.7L164.5 179.6L167.4 178.4L170.3 177.0L173.3 175.5L176.2 173.8L179.2 172.0L182.1 170.1L185.1 168.0L188.0 165.8L190.9 163.4L193.9 160.9L196.8 158.2L199.8 155.4L202.7 152.5L205.7 149.4L208.6 146.2L211.5 142.8L214.5 139.3L217.4 135.6L220.4 131.9L223.3 127.9L226.2 123.8L229.2 119.6L232.1 115.3L235.1 110.8L238.0 106.1L241.0 101.4L243.9 96.4L246.8 91.4L249.8 86.2L252.7 80.8L255.7 75.3L258.6 69.7L261.6 63.9L264.5 58.0L267.4 51.9L270.4 45.7L273.3 39.4L276.3 32.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M264.3 219.8L264.3 58.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M165.0 219.8v4" stroke="#77716a"/><text x="165" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M264.3 219.8v4" stroke="#77716a"/><text x="264" y="237" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="60" y="143" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="60" y="62" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><circle cx="140.2" cy="184.5" r="4" fill="#c0392b"/><text x="205" y="192" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">10/3</text><text x="232" y="97" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = 2x² − 3x + 2</text><text x="328" y="214" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="73" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">y = 2x² − 3x + 2 全部在 x 軸上方</div></div></div></figure>

== 驗算與錯法
**驗算。** 取 $4$ 段中點 $0.25,0.75,1.25,1.75$，高是 $1.375,0.875,1.375,2.875$，總和 $6.5$，乘 $0.5$ 得 $3.25$，靠近 $3.333$。

**常見錯法。** 沒有檢查正負就積分。這題剛好全部為正。如果函數在中間變成負的，就要像例題 2 一樣切開。
:::

### 積分形式的均值定理

曲線下的面積不小於內接長方形，也不大於外接長方形。中間一定有一個高度，讓長方形的面積剛好相等。

<figure data-fig="mvt3" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 300 210" role="img" aria-label="內接長方形：太小" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M48.5 166.4L48.5 124.7L51.0 126.5L53.4 128.2L55.8 129.7L58.2 131.1L60.6 132.2L63.0 133.2L65.5 134.1L67.9 134.7L70.3 135.2L72.7 135.5L75.1 135.6L77.5 135.5L79.9 135.2L82.4 134.8L84.8 134.2L87.2 133.4L89.6 132.5L92.0 131.3L94.4 130.1L96.9 128.6L99.3 127.1L101.7 125.4L104.1 123.5L106.5 121.5L108.9 119.5L111.4 117.3L113.8 115.0L116.2 112.7L118.6 110.2L121.0 107.7L123.4 105.2L125.8 102.6L128.3 100.0L130.7 97.3L133.1 94.7L135.5 92.1L137.9 89.4L140.3 86.9L142.8 84.3L145.2 81.8L147.6 79.4L150.0 77.0L152.4 74.7L154.8 72.6L157.2 70.5L159.7 68.5L162.1 66.7L164.5 65.0L166.9 63.4L169.3 61.9L171.7 60.7L174.2 59.5L176.6 58.6L179.0 57.8L181.4 57.2L183.8 56.7L186.2 56.5L188.6 56.4L191.1 56.5L193.5 56.8L195.9 57.3L198.3 57.9L200.7 58.7L203.1 59.7L205.6 60.9L208.0 62.2L210.4 63.8L212.8 65.4L215.2 67.3L217.6 69.2L220.1 71.3L222.5 73.6L224.9 76.0L227.3 78.4L229.7 81.0L232.1 83.7L234.5 86.5L237.0 89.4L239.4 92.3L241.8 95.2L241.8 166.4Z" fill="#f7d9d3"/><path d="M48.5 166.4L48.5 135.6L241.8 135.6L241.8 166.4Z" fill="#dfe7f5"/><path d="M26.0 166.4H274.0M48.5 184.0V26.0" stroke="#77716a" fill="none"/><path d="M48.5 124.7L51.0 126.5L53.4 128.2L55.8 129.7L58.2 131.1L60.6 132.2L63.0 133.2L65.5 134.1L67.9 134.7L70.3 135.2L72.7 135.5L75.1 135.6L77.5 135.5L79.9 135.2L82.4 134.8L84.8 134.2L87.2 133.4L89.6 132.5L92.0 131.3L94.4 130.1L96.9 128.6L99.3 127.1L101.7 125.4L104.1 123.5L106.5 121.5L108.9 119.5L111.4 117.3L113.8 115.0L116.2 112.7L118.6 110.2L121.0 107.7L123.4 105.2L125.8 102.6L128.3 100.0L130.7 97.3L133.1 94.7L135.5 92.1L137.9 89.4L140.3 86.9L142.8 84.3L145.2 81.8L147.6 79.4L150.0 77.0L152.4 74.7L154.8 72.6L157.2 70.5L159.7 68.5L162.1 66.7L164.5 65.0L166.9 63.4L169.3 61.9L171.7 60.7L174.2 59.5L176.6 58.6L179.0 57.8L181.4 57.2L183.8 56.7L186.2 56.5L188.6 56.4L191.1 56.5L193.5 56.8L195.9 57.3L198.3 57.9L200.7 58.7L203.1 59.7L205.6 60.9L208.0 62.2L210.4 63.8L212.8 65.4L215.2 67.3L217.6 69.2L220.1 71.3L222.5 73.6L224.9 76.0L227.3 78.4L229.7 81.0L232.1 83.7L234.5 86.5L237.0 89.4L239.4 92.3L241.8 95.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M48.5 166.4L48.5 135.6L241.8 135.6L241.8 166.4" stroke="#6d685d" stroke-width="2.4" fill="none"/><path d="M48.5 166.4v4" stroke="#77716a"/><text x="49" y="183" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a</text><path d="M241.8 166.4v4" stroke="#77716a"/><text x="242" y="183" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">b</text><text x="288" y="160" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="56" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">內接長方形：太小</div></div><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 300 210" role="img" aria-label="均值長方形：剛好相等" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M48.5 166.4L48.5 124.7L51.0 126.5L53.4 128.2L55.8 129.7L58.2 131.1L60.6 132.2L63.0 133.2L65.5 134.1L67.9 134.7L70.3 135.2L72.7 135.5L75.1 135.6L77.5 135.5L79.9 135.2L82.4 134.8L84.8 134.2L87.2 133.4L89.6 132.5L92.0 131.3L94.4 130.1L96.9 128.6L99.3 127.1L101.7 125.4L104.1 123.5L106.5 121.5L108.9 119.5L111.4 117.3L113.8 115.0L116.2 112.7L118.6 110.2L121.0 107.7L123.4 105.2L125.8 102.6L128.3 100.0L130.7 97.3L133.1 94.7L135.5 92.1L137.9 89.4L140.3 86.9L142.8 84.3L145.2 81.8L147.6 79.4L150.0 77.0L152.4 74.7L154.8 72.6L157.2 70.5L159.7 68.5L162.1 66.7L164.5 65.0L166.9 63.4L169.3 61.9L171.7 60.7L174.2 59.5L176.6 58.6L179.0 57.8L181.4 57.2L183.8 56.7L186.2 56.5L188.6 56.4L191.1 56.5L193.5 56.8L195.9 57.3L198.3 57.9L200.7 58.7L203.1 59.7L205.6 60.9L208.0 62.2L210.4 63.8L212.8 65.4L215.2 67.3L217.6 69.2L220.1 71.3L222.5 73.6L224.9 76.0L227.3 78.4L229.7 81.0L232.1 83.7L234.5 86.5L237.0 89.4L239.4 92.3L241.8 95.2L241.8 166.4Z" fill="#f7d9d3"/><path d="M48.5 166.4L48.5 93.8L241.8 93.8L241.8 166.4Z" fill="#dfe7f5"/><path d="M26.0 166.4H274.0M48.5 184.0V26.0" stroke="#77716a" fill="none"/><path d="M48.5 124.7L51.0 126.5L53.4 128.2L55.8 129.7L58.2 131.1L60.6 132.2L63.0 133.2L65.5 134.1L67.9 134.7L70.3 135.2L72.7 135.5L75.1 135.6L77.5 135.5L79.9 135.2L82.4 134.8L84.8 134.2L87.2 133.4L89.6 132.5L92.0 131.3L94.4 130.1L96.9 128.6L99.3 127.1L101.7 125.4L104.1 123.5L106.5 121.5L108.9 119.5L111.4 117.3L113.8 115.0L116.2 112.7L118.6 110.2L121.0 107.7L123.4 105.2L125.8 102.6L128.3 100.0L130.7 97.3L133.1 94.7L135.5 92.1L137.9 89.4L140.3 86.9L142.8 84.3L145.2 81.8L147.6 79.4L150.0 77.0L152.4 74.7L154.8 72.6L157.2 70.5L159.7 68.5L162.1 66.7L164.5 65.0L166.9 63.4L169.3 61.9L171.7 60.7L174.2 59.5L176.6 58.6L179.0 57.8L181.4 57.2L183.8 56.7L186.2 56.5L188.6 56.4L191.1 56.5L193.5 56.8L195.9 57.3L198.3 57.9L200.7 58.7L203.1 59.7L205.6 60.9L208.0 62.2L210.4 63.8L212.8 65.4L215.2 67.3L217.6 69.2L220.1 71.3L222.5 73.6L224.9 76.0L227.3 78.4L229.7 81.0L232.1 83.7L234.5 86.5L237.0 89.4L239.4 92.3L241.8 95.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M48.5 166.4L48.5 93.8L241.8 93.8L241.8 166.4" stroke="#6d685d" stroke-width="2.4" fill="none"/><path d="M48.5 166.4v4" stroke="#77716a"/><text x="49" y="183" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a</text><path d="M241.8 166.4v4" stroke="#77716a"/><text x="242" y="183" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">b</text><text x="288" y="160" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="56" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">均值長方形：剛好相等</div></div><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 300 210" role="img" aria-label="外接長方形：太大" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M48.5 166.4L48.5 124.7L51.0 126.5L53.4 128.2L55.8 129.7L58.2 131.1L60.6 132.2L63.0 133.2L65.5 134.1L67.9 134.7L70.3 135.2L72.7 135.5L75.1 135.6L77.5 135.5L79.9 135.2L82.4 134.8L84.8 134.2L87.2 133.4L89.6 132.5L92.0 131.3L94.4 130.1L96.9 128.6L99.3 127.1L101.7 125.4L104.1 123.5L106.5 121.5L108.9 119.5L111.4 117.3L113.8 115.0L116.2 112.7L118.6 110.2L121.0 107.7L123.4 105.2L125.8 102.6L128.3 100.0L130.7 97.3L133.1 94.7L135.5 92.1L137.9 89.4L140.3 86.9L142.8 84.3L145.2 81.8L147.6 79.4L150.0 77.0L152.4 74.7L154.8 72.6L157.2 70.5L159.7 68.5L162.1 66.7L164.5 65.0L166.9 63.4L169.3 61.9L171.7 60.7L174.2 59.5L176.6 58.6L179.0 57.8L181.4 57.2L183.8 56.7L186.2 56.5L188.6 56.4L191.1 56.5L193.5 56.8L195.9 57.3L198.3 57.9L200.7 58.7L203.1 59.7L205.6 60.9L208.0 62.2L210.4 63.8L212.8 65.4L215.2 67.3L217.6 69.2L220.1 71.3L222.5 73.6L224.9 76.0L227.3 78.4L229.7 81.0L232.1 83.7L234.5 86.5L237.0 89.4L239.4 92.3L241.8 95.2L241.8 166.4Z" fill="#f7d9d3"/><path d="M48.5 166.4L48.5 56.4L241.8 56.4L241.8 166.4Z" fill="#dfe7f5"/><path d="M26.0 166.4H274.0M48.5 184.0V26.0" stroke="#77716a" fill="none"/><path d="M48.5 124.7L51.0 126.5L53.4 128.2L55.8 129.7L58.2 131.1L60.6 132.2L63.0 133.2L65.5 134.1L67.9 134.7L70.3 135.2L72.7 135.5L75.1 135.6L77.5 135.5L79.9 135.2L82.4 134.8L84.8 134.2L87.2 133.4L89.6 132.5L92.0 131.3L94.4 130.1L96.9 128.6L99.3 127.1L101.7 125.4L104.1 123.5L106.5 121.5L108.9 119.5L111.4 117.3L113.8 115.0L116.2 112.7L118.6 110.2L121.0 107.7L123.4 105.2L125.8 102.6L128.3 100.0L130.7 97.3L133.1 94.7L135.5 92.1L137.9 89.4L140.3 86.9L142.8 84.3L145.2 81.8L147.6 79.4L150.0 77.0L152.4 74.7L154.8 72.6L157.2 70.5L159.7 68.5L162.1 66.7L164.5 65.0L166.9 63.4L169.3 61.9L171.7 60.7L174.2 59.5L176.6 58.6L179.0 57.8L181.4 57.2L183.8 56.7L186.2 56.5L188.6 56.4L191.1 56.5L193.5 56.8L195.9 57.3L198.3 57.9L200.7 58.7L203.1 59.7L205.6 60.9L208.0 62.2L210.4 63.8L212.8 65.4L215.2 67.3L217.6 69.2L220.1 71.3L222.5 73.6L224.9 76.0L227.3 78.4L229.7 81.0L232.1 83.7L234.5 86.5L237.0 89.4L239.4 92.3L241.8 95.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M48.5 166.4L48.5 56.4L241.8 56.4L241.8 166.4" stroke="#6d685d" stroke-width="2.4" fill="none"/><path d="M48.5 166.4v4" stroke="#77716a"/><text x="49" y="183" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a</text><path d="M241.8 166.4v4" stroke="#77716a"/><text x="242" y="183" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">b</text><text x="288" y="160" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="56" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">外接長方形：太大</div></div></div></figure>

:::theorem 4.10（積分形式的均值定理 Mean Value Theorem for Integrals）
如果 $f$ 在 $[a,b]$ 連續，那麼在 $[a,b]$ 裡存在一點 $c$，使得
$$\int_a^bf(x)\,dx=f(c)(b-a)$$
:::

:::proof 極值定理加中間值定理
$f$ 連續，所以在 $[a,b]$ 有最小值 $m$ 和最大值 $M$（3.1）。由定理 4.8：
$$m(b-a)\le\int_a^bf(x)\,dx\le M(b-a)$$
除以 $b-a\gt0$，$\frac1{b-a}\int_a^bf(x)\,dx$ 是介於 $m$ 和 $M$ 之間的數。$f$ 連續，由中間值定理（1.4），一定有某個 $c$ 使 $f(c)$ 等於這個數。
:::

定理只說 $c$ **存在**，可能不只一個，也沒有說怎麼找。「連續」不能少：$f=0$（$x\lt1$）、$f=1$（$x\ge1$）在 $[0,2]$ 上積分是 $1$，需要的高度是 $\frac12$，可是 $f$ 從來不等於 $\frac12$。

:::definition 4.7（函數在區間上的平均值 Average value）
如果 $f$ 在 $[a,b]$ 可積，$f$ 在這個區間的平均值是
$$\frac1{b-a}\int_a^bf(x)\,dx$$
:::

**為什麼這樣定義？** 等分成 $n$ 段，每段取一點，$n$ 個函數值的普通平均是
$$\begin{aligned}\frac1n\sum_{i=1}^nf(c_i)&=\frac1n\sum_{i=1}^nf(c_i)\cdot\frac{b-a}{b-a}\\&=\frac1{b-a}\sum_{i=1}^nf(c_i)\,\Delta x\end{aligned}$$
因為 $\frac{b-a}n=\Delta x$。令 $n\to\infty$，就得到上面的式子。平均功率、平均溫度都是這樣算的。

:::widget integration_mvt 找出面積相等的長方形
調整長方形的高度，讓它的面積等於曲線下的面積。這時高度就是平均值，紅點是 $f(c)$ 等於平均值的位置。

1. 藍色是曲線高出長方形的部分，黃色是長方形多出來的部分。面積相等時，兩塊一樣大。
2. 選 $\sin x$，找到的 $c$ 有兩個。
3. 選「跳躍函數」。面積相等的高度是 $\frac12$，但曲線從來沒有到過 $\frac12$。
:::

:::example ch4/4.4/4 求平均值
求 $f(x)=3x^2-2x$ 在 $[1,4]$ 的平均值。

== 步驟
- $\frac1{b-a}\int_a^bf(x)\,dx=\frac1{4-1}\int_1^4(3x^2-2x)\,dx$ :: 代入定義 4.7。
- $=\frac13\left[x^3-x^2\right]_1^4$ :: $3x^2$ 的反導函數是 $x^3$，$2x$ 的是 $x^2$。
- $=\frac13\left[(64-16)-(1-1)\right]$ :: 代入上下限。
- $=\frac{48}3=16$ :: 平均值是 $16$。

== 圖形
<figure data-fig="avg" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 380 290" role="img" aria-label="高 16 的長方形，和曲線下的面積相同" style="width:100%;max-width:420px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M122.5 239.7L122.5 234.9L124.9 234.1L127.3 233.3L129.7 232.5L132.1 231.6L134.5 230.7L136.9 229.7L139.4 228.8L141.8 227.7L144.2 226.6L146.6 225.5L149.0 224.4L151.4 223.2L153.8 221.9L156.2 220.6L158.6 219.3L161.1 218.0L163.5 216.5L165.9 215.1L168.3 213.6L170.7 212.1L173.1 210.5L175.5 208.9L177.9 207.3L180.4 205.6L182.8 203.8L185.2 202.1L187.6 200.2L190.0 198.4L192.4 196.5L194.8 194.6L197.2 192.6L199.6 190.6L202.1 188.5L204.5 186.4L206.9 184.3L209.3 182.1L211.7 179.8L214.1 177.6L216.5 175.3L218.9 172.9L221.4 170.5L223.8 168.1L226.2 165.6L228.6 163.1L231.0 160.6L233.4 158.0L235.8 155.3L238.2 152.7L240.6 150.0L243.1 147.2L245.5 144.4L247.9 141.6L250.3 138.7L252.7 135.8L255.1 132.8L257.5 129.8L259.9 126.8L262.4 123.7L264.8 120.5L267.2 117.4L269.6 114.2L272.0 110.9L274.4 107.6L276.8 104.3L279.2 100.9L281.6 97.5L284.1 94.1L286.5 90.6L288.9 87.0L291.3 83.5L293.7 79.8L296.1 76.2L298.5 72.5L300.9 68.7L303.4 65.0L305.8 61.1L308.2 57.3L310.6 53.4L313.0 49.4L315.4 45.4L315.4 239.7Z" fill="#f7d9d3"/><path d="M122.5 239.7L122.5 162.0L229.7 162.0L229.7 162.0L228.3 163.4L227.0 164.8L225.6 166.2L224.3 167.6L223.0 168.9L221.6 170.3L220.3 171.6L218.9 172.9L217.6 174.2L216.3 175.5L214.9 176.8L213.6 178.1L212.2 179.3L210.9 180.6L209.6 181.8L208.2 183.0L206.9 184.3L205.5 185.5L204.2 186.6L202.9 187.8L201.5 189.0L200.2 190.1L198.8 191.2L197.5 192.4L196.2 193.5L194.8 194.6L193.5 195.6L192.1 196.7L190.8 197.8L189.5 198.8L188.1 199.8L186.8 200.9L185.4 201.9L184.1 202.9L182.8 203.8L181.4 204.8L180.1 205.8L178.7 206.7L177.4 207.6L176.1 208.5L174.7 209.5L173.4 210.3L172.0 211.2L170.7 212.1L169.4 212.9L168.0 213.8L166.7 214.6L165.3 215.4L164.0 216.2L162.7 217.0L161.3 217.8L160.0 218.6L158.6 219.3L157.3 220.1L156.0 220.8L154.6 221.5L153.3 222.2L151.9 222.9L150.6 223.6L149.3 224.2L147.9 224.9L146.6 225.5L145.2 226.1L143.9 226.8L142.6 227.4L141.2 228.0L139.9 228.5L138.5 229.1L137.2 229.6L135.9 230.2L134.5 230.7L133.2 231.2L131.8 231.7L130.5 232.2L129.2 232.7L127.8 233.1L126.5 233.6L125.2 234.0L123.8 234.4L122.5 234.9Z" fill="#f7e3bd"/><path d="M122.5 239.7L122.5 234.9L123.8 234.4L125.2 234.0L126.5 233.6L127.8 233.1L129.2 232.7L130.5 232.2L131.8 231.7L133.2 231.2L134.5 230.7L135.9 230.2L137.2 229.6L138.5 229.1L139.9 228.5L141.2 228.0L142.6 227.4L143.9 226.8L145.2 226.1L146.6 225.5L147.9 224.9L149.3 224.2L150.6 223.6L151.9 222.9L153.3 222.2L154.6 221.5L156.0 220.8L157.3 220.1L158.6 219.3L160.0 218.6L161.3 217.8L162.7 217.0L164.0 216.2L165.3 215.4L166.7 214.6L168.0 213.8L169.4 212.9L170.7 212.1L172.0 211.2L173.4 210.3L174.7 209.5L176.1 208.5L177.4 207.6L178.7 206.7L180.1 205.8L181.4 204.8L182.8 203.8L184.1 202.9L185.4 201.9L186.8 200.9L188.1 199.8L189.5 198.8L190.8 197.8L192.1 196.7L193.5 195.6L194.8 194.6L196.2 193.5L197.5 192.4L198.8 191.2L200.2 190.1L201.5 189.0L202.9 187.8L204.2 186.6L205.5 185.5L206.9 184.3L208.2 183.0L209.6 181.8L210.9 180.6L212.2 179.3L213.6 178.1L214.9 176.8L216.3 175.5L217.6 174.2L218.9 172.9L220.3 171.6L221.6 170.3L223.0 168.9L224.3 167.6L225.6 166.2L227.0 164.8L228.3 163.4L229.7 162.0L315.4 162.0L315.4 239.7Z" fill="#dfe7f5"/><path d="M26.0 239.7H354.0M58.2 264.0V26.0" stroke="#77716a" fill="none"/><path d="M103.2 239.4L105.9 238.9L108.6 238.4L111.3 237.8L113.9 237.2L116.6 236.5L119.3 235.8L122.0 235.0L124.7 234.2L127.4 233.3L130.1 232.3L132.8 231.4L135.5 230.3L138.2 229.2L140.9 228.1L143.6 226.9L146.3 225.7L149.0 224.4L151.7 223.0L154.3 221.6L157.0 220.2L159.7 218.7L162.4 217.2L165.1 215.6L167.8 213.9L170.5 212.2L173.2 210.5L175.9 208.7L178.6 206.8L181.3 204.9L184.0 203.0L186.7 200.9L189.4 198.9L192.0 196.8L194.7 194.6L197.4 192.4L200.1 190.2L202.8 187.8L205.5 185.5L208.2 183.1L210.9 180.6L213.6 178.1L216.3 175.5L219.0 172.9L221.7 170.2L224.4 167.5L227.1 164.7L229.8 161.9L232.4 159.0L235.1 156.1L237.8 153.1L240.5 150.1L243.2 147.0L245.9 143.9L248.6 140.7L251.3 137.5L254.0 134.2L256.7 130.9L259.4 127.5L262.1 124.0L264.8 120.5L267.5 117.0L270.2 113.4L272.8 109.8L275.5 106.1L278.2 102.3L280.9 98.5L283.6 94.7L286.3 90.8L289.0 86.8L291.7 82.9L294.4 78.8L297.1 74.7L299.8 70.5L302.5 66.3L305.2 62.1L307.9 57.8L310.5 53.4L313.2 49.0L315.9 44.6L318.6 40.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M122.5 239.7L122.5 162.0L315.4 162.0L315.4 239.7" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M122.5 239.7v4" stroke="#77716a"/><text x="122" y="257" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M315.4 239.7v4" stroke="#77716a"/><text x="315" y="257" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="52" y="49" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">40</text><circle cx="229.7" cy="162.0" r="4" fill="#c0392b"/><text x="226" y="152" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">c = 8/3</text><text x="119" y="154" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">16</text><text x="282" y="78" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = 3x² − 2x</text><text x="368" y="234" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="65" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">高 16 的長方形，和曲線下的面積相同</div></div></div></figure>

哪一個 $c$ 有 $f(c)=16$？解 $3c^2-2c-16=0$，也就是 $(3c-8)(c+2)=0$，$c=\frac83$ 或 $-2$。只有 $c=\frac83$ 在 $[1,4]$ 裡。

== 驗算與錯法
**驗算。** $f\!\left(\frac83\right)=3\cdot\frac{64}9-\frac{16}3=\frac{64-16}3=16$。長方形面積 $16\cdot3=48$，等於積分。

**常見錯法一。** 取頭尾平均：$\frac{f(1)+f(4)}2=\frac{1+40}2=20.5$。直線才保證能這樣算。

**常見錯法二。** 忘了除以 $b-a$，答 $48$。
:::

### 定積分當成函數

到目前為止上限是常數，積分是一個數。如果上限是變數 $x$，每個 $x$ 給出一個數，積分就成了 $x$ 的函數。

| 定積分是一個數 | 定積分是 $x$ 的函數 |
|---|---|
| $\int_a^bf(x)\,dx$ | $F(x)=\int_a^xf(t)\,dt$ |
| $a$、$b$ 都是常數 | $a$ 是常數，上限 $x$ 會變 |
| $f$ 是 $x$ 的函數 | $f$ 是 $t$ 的函數，$F$ 是 $x$ 的函數 |

裡面改用 $t$，是因為 $x$ 已經拿去當上限。$x$ 是「累積到哪裡」，$t$ 是「正在走的位置」。$F$ 叫**累積函數**（accumulation function）。

:::example ch4/4.4/6 累積函數的值
$F(x)=\int_0^x\cos t\,dt$，求 $x=0,\frac\pi6,\frac\pi4,\frac\pi3,\frac\pi2$ 時的值。

== 步驟
- $F(x)=\int_0^x\cos t\,dt=\left[\sin t\right]_0^x$ :: 先把 $x$ 當成固定的數，積分一次就好，不用做五次。
- $=\sin x-\sin0=\sin x$ :: 上限代 $t=x$。
- $F(0)=0,\qquad F\!\left(\frac\pi6\right)=\frac12$ :: 代入 $\sin x$。
- $F\!\left(\frac\pi4\right)=\frac{\sqrt2}2,\qquad F\!\left(\frac\pi3\right)=\frac{\sqrt3}2$ :: 特殊角。
- $F\!\left(\frac\pi2\right)=\sin\frac\pi2=1$ :: 累積到 $\frac\pi2$ 的面積是 $1$。

== 圖形
<figure data-fig="cosF" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 240 180" role="img" aria-label="F(0) = 0" style="width:100%;max-width:280px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M26.0 139.5H214.0M37.5 154.0V26.0" stroke="#77716a" fill="none"/><path d="M37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7L37.5 48.7" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M37.5 48.7L39.3 48.7L41.2 48.8L43.1 48.9L44.9 49.0L46.8 49.1L48.7 49.3L50.6 49.6L52.4 49.8L54.3 50.1L56.2 50.4L58.1 50.8L59.9 51.2L61.8 51.6L63.7 52.1L65.6 52.6L67.4 53.1L69.3 53.7L71.2 54.3L73.1 54.9L74.9 55.6L76.8 56.3L78.7 57.0L80.5 57.8L82.4 58.6L84.3 59.4L86.2 60.3L88.0 61.2L89.9 62.1L91.8 63.0L93.7 64.0L95.5 65.0L97.4 66.0L99.3 67.1L101.2 68.2L103.0 69.3L104.9 70.4L106.8 71.6L108.7 72.8L110.5 74.0L112.4 75.3L114.3 76.6L116.2 77.9L118.0 79.2L119.9 80.5L121.8 81.9L123.6 83.3L125.5 84.7L127.4 86.1L129.3 87.6L131.1 89.0L133.0 90.5L134.9 92.0L136.8 93.6L138.6 95.1L140.5 96.7L142.4 98.3L144.3 99.9L146.1 101.5L148.0 103.1L149.9 104.7L151.8 106.4L153.6 108.1L155.5 109.7L157.4 111.4L159.2 113.1L161.1 114.8L163.0 116.6L164.9 118.3L166.7 120.0L168.6 121.8L170.5 123.5L172.4 125.3L174.2 127.0L176.1 128.8L178.0 130.6L179.9 132.4L181.7 134.1L183.6 135.9L185.5 137.7L187.4 139.5" stroke="#2c3e7a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><text x="31" y="53" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="228" y="133" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t</text><text x="44" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">F(0) = 0</div></div><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 240 180" role="img" aria-label="F(π/6) = 1/2" style="width:100%;max-width:280px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M37.5 139.5L37.5 48.7L38.1 48.7L38.7 48.7L39.3 48.7L40.0 48.7L40.6 48.7L41.2 48.8L41.8 48.8L42.4 48.8L43.1 48.9L43.7 48.9L44.3 48.9L44.9 49.0L45.6 49.0L46.2 49.1L46.8 49.1L47.4 49.2L48.1 49.3L48.7 49.3L49.3 49.4L49.9 49.5L50.6 49.6L51.2 49.6L51.8 49.7L52.4 49.8L53.1 49.9L53.7 50.0L54.3 50.1L54.9 50.2L55.6 50.3L56.2 50.4L56.8 50.6L57.4 50.7L58.1 50.8L58.7 50.9L59.3 51.1L59.9 51.2L60.6 51.3L61.2 51.5L61.8 51.6L62.4 51.8L63.1 51.9L63.7 52.1L64.3 52.3L64.9 52.4L65.6 52.6L66.2 52.8L66.8 53.0L67.4 53.1L68.1 53.3L68.7 53.5L69.3 53.7L69.9 53.9L70.6 54.1L71.2 54.3L71.8 54.5L72.4 54.7L73.1 54.9L73.7 55.2L74.3 55.4L74.9 55.6L75.6 55.8L76.2 56.1L76.8 56.3L77.4 56.5L78.1 56.8L78.7 57.0L79.3 57.3L79.9 57.5L80.5 57.8L81.2 58.1L81.8 58.3L82.4 58.6L83.0 58.9L83.7 59.1L84.3 59.4L84.9 59.7L85.5 60.0L86.2 60.3L86.8 60.6L87.4 60.9L87.4 139.5Z" fill="#dfe7f5"/><path d="M26.0 139.5H214.0M37.5 154.0V26.0" stroke="#77716a" fill="none"/><path d="M37.5 48.7L38.1 48.7L38.7 48.7L39.3 48.7L40.0 48.7L40.6 48.7L41.2 48.8L41.8 48.8L42.4 48.8L43.1 48.9L43.7 48.9L44.3 48.9L44.9 49.0L45.6 49.0L46.2 49.1L46.8 49.1L47.4 49.2L48.1 49.3L48.7 49.3L49.3 49.4L49.9 49.5L50.6 49.6L51.2 49.6L51.8 49.7L52.4 49.8L53.1 49.9L53.7 50.0L54.3 50.1L54.9 50.2L55.6 50.3L56.2 50.4L56.8 50.6L57.4 50.7L58.1 50.8L58.7 50.9L59.3 51.1L59.9 51.2L60.6 51.3L61.2 51.5L61.8 51.6L62.4 51.8L63.1 51.9L63.7 52.1L64.3 52.3L64.9 52.4L65.6 52.6L66.2 52.8L66.8 53.0L67.4 53.1L68.1 53.3L68.7 53.5L69.3 53.7L69.9 53.9L70.6 54.1L71.2 54.3L71.8 54.5L72.4 54.7L73.1 54.9L73.7 55.2L74.3 55.4L74.9 55.6L75.6 55.8L76.2 56.1L76.8 56.3L77.4 56.5L78.1 56.8L78.7 57.0L79.3 57.3L79.9 57.5L80.5 57.8L81.2 58.1L81.8 58.3L82.4 58.6L83.0 58.9L83.7 59.1L84.3 59.4L84.9 59.7L85.5 60.0L86.2 60.3L86.8 60.6L87.4 60.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M87.4 60.9L88.7 61.5L89.9 62.1L91.2 62.7L92.4 63.3L93.7 64.0L94.9 64.7L96.2 65.3L97.4 66.0L98.7 66.7L99.9 67.5L101.2 68.2L102.4 68.9L103.7 69.7L104.9 70.4L106.2 71.2L107.4 72.0L108.7 72.8L109.9 73.6L111.2 74.4L112.4 75.3L113.7 76.1L114.9 77.0L116.2 77.9L117.4 78.7L118.6 79.6L119.9 80.5L121.1 81.4L122.4 82.3L123.6 83.3L124.9 84.2L126.1 85.2L127.4 86.1L128.6 87.1L129.9 88.1L131.1 89.0L132.4 90.0L133.6 91.0L134.9 92.0L136.1 93.1L137.4 94.1L138.6 95.1L139.9 96.2L141.1 97.2L142.4 98.3L143.6 99.3L144.9 100.4L146.1 101.5L147.4 102.6L148.6 103.6L149.9 104.7L151.1 105.8L152.4 106.9L153.6 108.1L154.9 109.2L156.1 110.3L157.4 111.4L158.6 112.6L159.9 113.7L161.1 114.8L162.4 116.0L163.6 117.1L164.9 118.3L166.1 119.4L167.4 120.6L168.6 121.8L169.9 122.9L171.1 124.1L172.4 125.3L173.6 126.4L174.9 127.6L176.1 128.8L177.4 130.0L178.6 131.2L179.9 132.4L181.1 133.5L182.4 134.7L183.6 135.9L184.9 137.1L186.1 138.3L187.4 139.5" stroke="#2c3e7a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M87.4 139.5v4" stroke="#77716a"/><text x="87" y="156" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/6</text><text x="31" y="53" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="228" y="133" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t</text><text x="44" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">F(π/6) = 1/2</div></div><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 240 180" role="img" aria-label="F(π/4) = √2/2" style="width:100%;max-width:280px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M37.5 139.5L37.5 48.7L38.4 48.7L39.3 48.7L40.3 48.7L41.2 48.8L42.1 48.8L43.1 48.9L44.0 48.9L44.9 49.0L45.9 49.0L46.8 49.1L47.8 49.2L48.7 49.3L49.6 49.4L50.6 49.6L51.5 49.7L52.4 49.8L53.4 50.0L54.3 50.1L55.3 50.3L56.2 50.4L57.1 50.6L58.1 50.8L59.0 51.0L59.9 51.2L60.9 51.4L61.8 51.6L62.7 51.9L63.7 52.1L64.6 52.3L65.6 52.6L66.5 52.9L67.4 53.1L68.4 53.4L69.3 53.7L70.2 54.0L71.2 54.3L72.1 54.6L73.1 54.9L74.0 55.3L74.9 55.6L75.9 56.0L76.8 56.3L77.7 56.7L78.7 57.0L79.6 57.4L80.5 57.8L81.5 58.2L82.4 58.6L83.4 59.0L84.3 59.4L85.2 59.8L86.2 60.3L87.1 60.7L88.0 61.2L89.0 61.6L89.9 62.1L90.9 62.5L91.8 63.0L92.7 63.5L93.7 64.0L94.6 64.5L95.5 65.0L96.5 65.5L97.4 66.0L98.4 66.6L99.3 67.1L100.2 67.6L101.2 68.2L102.1 68.7L103.0 69.3L104.0 69.9L104.9 70.4L105.8 71.0L106.8 71.6L107.7 72.2L108.7 72.8L109.6 73.4L110.5 74.0L111.5 74.7L112.4 75.3L112.4 139.5Z" fill="#dfe7f5"/><path d="M26.0 139.5H214.0M37.5 154.0V26.0" stroke="#77716a" fill="none"/><path d="M37.5 48.7L38.4 48.7L39.3 48.7L40.3 48.7L41.2 48.8L42.1 48.8L43.1 48.9L44.0 48.9L44.9 49.0L45.9 49.0L46.8 49.1L47.8 49.2L48.7 49.3L49.6 49.4L50.6 49.6L51.5 49.7L52.4 49.8L53.4 50.0L54.3 50.1L55.3 50.3L56.2 50.4L57.1 50.6L58.1 50.8L59.0 51.0L59.9 51.2L60.9 51.4L61.8 51.6L62.7 51.9L63.7 52.1L64.6 52.3L65.6 52.6L66.5 52.9L67.4 53.1L68.4 53.4L69.3 53.7L70.2 54.0L71.2 54.3L72.1 54.6L73.1 54.9L74.0 55.3L74.9 55.6L75.9 56.0L76.8 56.3L77.7 56.7L78.7 57.0L79.6 57.4L80.5 57.8L81.5 58.2L82.4 58.6L83.4 59.0L84.3 59.4L85.2 59.8L86.2 60.3L87.1 60.7L88.0 61.2L89.0 61.6L89.9 62.1L90.9 62.5L91.8 63.0L92.7 63.5L93.7 64.0L94.6 64.5L95.5 65.0L96.5 65.5L97.4 66.0L98.4 66.6L99.3 67.1L100.2 67.6L101.2 68.2L102.1 68.7L103.0 69.3L104.0 69.9L104.9 70.4L105.8 71.0L106.8 71.6L107.7 72.2L108.7 72.8L109.6 73.4L110.5 74.0L111.5 74.7L112.4 75.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M112.4 75.3L113.3 75.9L114.3 76.6L115.2 77.2L116.2 77.9L117.1 78.5L118.0 79.2L119.0 79.8L119.9 80.5L120.8 81.2L121.8 81.9L122.7 82.6L123.6 83.3L124.6 84.0L125.5 84.7L126.5 85.4L127.4 86.1L128.3 86.8L129.3 87.6L130.2 88.3L131.1 89.0L132.1 89.8L133.0 90.5L134.0 91.3L134.9 92.0L135.8 92.8L136.8 93.6L137.7 94.3L138.6 95.1L139.6 95.9L140.5 96.7L141.4 97.5L142.4 98.3L143.3 99.1L144.3 99.9L145.2 100.7L146.1 101.5L147.1 102.3L148.0 103.1L148.9 103.9L149.9 104.7L150.8 105.6L151.8 106.4L152.7 107.2L153.6 108.1L154.6 108.9L155.5 109.7L156.4 110.6L157.4 111.4L158.3 112.3L159.2 113.1L160.2 114.0L161.1 114.8L162.1 115.7L163.0 116.6L163.9 117.4L164.9 118.3L165.8 119.2L166.7 120.0L167.7 120.9L168.6 121.8L169.6 122.6L170.5 123.5L171.4 124.4L172.4 125.3L173.3 126.2L174.2 127.0L175.2 127.9L176.1 128.8L177.0 129.7L178.0 130.6L178.9 131.5L179.9 132.4L180.8 133.2L181.7 134.1L182.7 135.0L183.6 135.9L184.5 136.8L185.5 137.7L186.4 138.6L187.4 139.5" stroke="#2c3e7a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M112.4 139.5v4" stroke="#77716a"/><text x="112" y="156" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/4</text><text x="31" y="53" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="228" y="133" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t</text><text x="44" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">F(π/4) = √2/2</div></div><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 240 180" role="img" aria-label="F(π/3) = √3/2" style="width:100%;max-width:280px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M37.5 139.5L37.5 48.7L38.7 48.7L40.0 48.7L41.2 48.8L42.4 48.8L43.7 48.9L44.9 49.0L46.2 49.1L47.4 49.2L48.7 49.3L49.9 49.5L51.2 49.6L52.4 49.8L53.7 50.0L54.9 50.2L56.2 50.4L57.4 50.7L58.7 50.9L59.9 51.2L61.2 51.5L62.4 51.8L63.7 52.1L64.9 52.4L66.2 52.8L67.4 53.1L68.7 53.5L69.9 53.9L71.2 54.3L72.4 54.7L73.7 55.2L74.9 55.6L76.2 56.1L77.4 56.5L78.7 57.0L79.9 57.5L81.2 58.1L82.4 58.6L83.7 59.1L84.9 59.7L86.2 60.3L87.4 60.9L88.7 61.5L89.9 62.1L91.2 62.7L92.4 63.3L93.7 64.0L94.9 64.7L96.2 65.3L97.4 66.0L98.7 66.7L99.9 67.5L101.2 68.2L102.4 68.9L103.7 69.7L104.9 70.4L106.2 71.2L107.4 72.0L108.7 72.8L109.9 73.6L111.2 74.4L112.4 75.3L113.7 76.1L114.9 77.0L116.2 77.9L117.4 78.7L118.6 79.6L119.9 80.5L121.1 81.4L122.4 82.3L123.6 83.3L124.9 84.2L126.1 85.2L127.4 86.1L128.6 87.1L129.9 88.1L131.1 89.0L132.4 90.0L133.6 91.0L134.9 92.0L136.1 93.1L137.4 94.1L137.4 139.5Z" fill="#dfe7f5"/><path d="M26.0 139.5H214.0M37.5 154.0V26.0" stroke="#77716a" fill="none"/><path d="M37.5 48.7L38.7 48.7L40.0 48.7L41.2 48.8L42.4 48.8L43.7 48.9L44.9 49.0L46.2 49.1L47.4 49.2L48.7 49.3L49.9 49.5L51.2 49.6L52.4 49.8L53.7 50.0L54.9 50.2L56.2 50.4L57.4 50.7L58.7 50.9L59.9 51.2L61.2 51.5L62.4 51.8L63.7 52.1L64.9 52.4L66.2 52.8L67.4 53.1L68.7 53.5L69.9 53.9L71.2 54.3L72.4 54.7L73.7 55.2L74.9 55.6L76.2 56.1L77.4 56.5L78.7 57.0L79.9 57.5L81.2 58.1L82.4 58.6L83.7 59.1L84.9 59.7L86.2 60.3L87.4 60.9L88.7 61.5L89.9 62.1L91.2 62.7L92.4 63.3L93.7 64.0L94.9 64.7L96.2 65.3L97.4 66.0L98.7 66.7L99.9 67.5L101.2 68.2L102.4 68.9L103.7 69.7L104.9 70.4L106.2 71.2L107.4 72.0L108.7 72.8L109.9 73.6L111.2 74.4L112.4 75.3L113.7 76.1L114.9 77.0L116.2 77.9L117.4 78.7L118.6 79.6L119.9 80.5L121.1 81.4L122.4 82.3L123.6 83.3L124.9 84.2L126.1 85.2L127.4 86.1L128.6 87.1L129.9 88.1L131.1 89.0L132.4 90.0L133.6 91.0L134.9 92.0L136.1 93.1L137.4 94.1" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M137.4 94.1L138.0 94.6L138.6 95.1L139.3 95.6L139.9 96.2L140.5 96.7L141.1 97.2L141.8 97.7L142.4 98.3L143.0 98.8L143.6 99.3L144.3 99.9L144.9 100.4L145.5 100.9L146.1 101.5L146.8 102.0L147.4 102.6L148.0 103.1L148.6 103.6L149.3 104.2L149.9 104.7L150.5 105.3L151.1 105.8L151.8 106.4L152.4 106.9L153.0 107.5L153.6 108.1L154.3 108.6L154.9 109.2L155.5 109.7L156.1 110.3L156.7 110.9L157.4 111.4L158.0 112.0L158.6 112.6L159.2 113.1L159.9 113.7L160.5 114.3L161.1 114.8L161.7 115.4L162.4 116.0L163.0 116.6L163.6 117.1L164.2 117.7L164.9 118.3L165.5 118.9L166.1 119.4L166.7 120.0L167.4 120.6L168.0 121.2L168.6 121.8L169.2 122.3L169.9 122.9L170.5 123.5L171.1 124.1L171.7 124.7L172.4 125.3L173.0 125.9L173.6 126.4L174.2 127.0L174.9 127.6L175.5 128.2L176.1 128.8L176.7 129.4L177.4 130.0L178.0 130.6L178.6 131.2L179.2 131.8L179.9 132.4L180.5 132.9L181.1 133.5L181.7 134.1L182.4 134.7L183.0 135.3L183.6 135.9L184.2 136.5L184.9 137.1L185.5 137.7L186.1 138.3L186.7 138.9L187.4 139.5" stroke="#2c3e7a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M137.4 139.5v4" stroke="#77716a"/><text x="137" y="156" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/3</text><text x="31" y="53" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="228" y="133" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t</text><text x="44" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">F(π/3) = √3/2</div></div><div style="flex:1 1 200px;max-width:340px;text-align:center"><svg viewBox="0 0 240 180" role="img" aria-label="F(π/2) = 1" style="width:100%;max-width:280px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M37.5 139.5L37.5 48.7L39.3 48.7L41.2 48.8L43.1 48.9L44.9 49.0L46.8 49.1L48.7 49.3L50.6 49.6L52.4 49.8L54.3 50.1L56.2 50.4L58.1 50.8L59.9 51.2L61.8 51.6L63.7 52.1L65.6 52.6L67.4 53.1L69.3 53.7L71.2 54.3L73.1 54.9L74.9 55.6L76.8 56.3L78.7 57.0L80.5 57.8L82.4 58.6L84.3 59.4L86.2 60.3L88.0 61.2L89.9 62.1L91.8 63.0L93.7 64.0L95.5 65.0L97.4 66.0L99.3 67.1L101.2 68.2L103.0 69.3L104.9 70.4L106.8 71.6L108.7 72.8L110.5 74.0L112.4 75.3L114.3 76.6L116.2 77.9L118.0 79.2L119.9 80.5L121.8 81.9L123.6 83.3L125.5 84.7L127.4 86.1L129.3 87.6L131.1 89.0L133.0 90.5L134.9 92.0L136.8 93.6L138.6 95.1L140.5 96.7L142.4 98.3L144.3 99.9L146.1 101.5L148.0 103.1L149.9 104.7L151.8 106.4L153.6 108.1L155.5 109.7L157.4 111.4L159.2 113.1L161.1 114.8L163.0 116.6L164.9 118.3L166.7 120.0L168.6 121.8L170.5 123.5L172.4 125.3L174.2 127.0L176.1 128.8L178.0 130.6L179.9 132.4L181.7 134.1L183.6 135.9L185.5 137.7L187.4 139.5L187.4 139.5Z" fill="#dfe7f5"/><path d="M26.0 139.5H214.0M37.5 154.0V26.0" stroke="#77716a" fill="none"/><path d="M37.5 48.7L39.3 48.7L41.2 48.8L43.1 48.9L44.9 49.0L46.8 49.1L48.7 49.3L50.6 49.6L52.4 49.8L54.3 50.1L56.2 50.4L58.1 50.8L59.9 51.2L61.8 51.6L63.7 52.1L65.6 52.6L67.4 53.1L69.3 53.7L71.2 54.3L73.1 54.9L74.9 55.6L76.8 56.3L78.7 57.0L80.5 57.8L82.4 58.6L84.3 59.4L86.2 60.3L88.0 61.2L89.9 62.1L91.8 63.0L93.7 64.0L95.5 65.0L97.4 66.0L99.3 67.1L101.2 68.2L103.0 69.3L104.9 70.4L106.8 71.6L108.7 72.8L110.5 74.0L112.4 75.3L114.3 76.6L116.2 77.9L118.0 79.2L119.9 80.5L121.8 81.9L123.6 83.3L125.5 84.7L127.4 86.1L129.3 87.6L131.1 89.0L133.0 90.5L134.9 92.0L136.8 93.6L138.6 95.1L140.5 96.7L142.4 98.3L144.3 99.9L146.1 101.5L148.0 103.1L149.9 104.7L151.8 106.4L153.6 108.1L155.5 109.7L157.4 111.4L159.2 113.1L161.1 114.8L163.0 116.6L164.9 118.3L166.7 120.0L168.6 121.8L170.5 123.5L172.4 125.3L174.2 127.0L176.1 128.8L178.0 130.6L179.9 132.4L181.7 134.1L183.6 135.9L185.5 137.7L187.4 139.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5L187.4 139.5" stroke="#2c3e7a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M187.4 139.5v4" stroke="#77716a"/><text x="187" y="156" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/2</text><text x="31" y="53" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="228" y="133" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t</text><text x="44" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">F(π/2) = 1</div></div></div></figure>

$x$ 往右走，塗色的面積越來越大。但增加得越來越慢，因為 $\cos t$ 的高度越來越低。

而且 $F'(x)=\frac{d}{dx}[\sin x]=\cos x$，就是原來的被積函數。

== 驗算與錯法
**驗算。** $F\!\left(\frac\pi6\right)$：寬 $0.5236$，高度從 $1$ 降到 $0.866$，中點高約 $0.966$，面積約 $0.506$，靠近 $0.5$。

**常見錯法。** 把 $F(x)$ 寫成 $\cos x$。$F(x)$ 是累積的**面積**，$\cos x$ 是那一刻的**高度**。
:::

### 微積分第二基本定理

:::theorem 4.11（微積分第二基本定理 The Second Fundamental Theorem of Calculus）
如果 $f$ 在包含 $a$ 的開區間 $I$ 上連續，那麼對 $I$ 中每一點 $x$，
$$\frac{d}{dx}\left[\int_a^xf(t)\,dt\right]=f(x)$$
:::

:::proof 用導數的定義
令 $F(x)=\int_a^xf(t)\,dt$。由區間加法性質：
$$F(x+\Delta x)-F(x)=\int_x^{x+\Delta x}f(t)\,dt$$
$f$ 連續，由積分形式的均值定理，$x$ 和 $x+\Delta x$ 之間有一點 $c$，使右邊等於 $f(c)\,\Delta x$。除以 $\Delta x$：
$$\frac{F(x+\Delta x)-F(x)}{\Delta x}=f(c)$$
$\Delta x\to0$ 時，$c$ 被夾在 $x$ 和 $x+\Delta x$ 之間，所以 $c\to x$；$f$ 連續，所以 $f(c)\to f(x)$。
:::

- 下限 $a$ 換成別的常數，$F$ 只差一個常數，導數不變。
- 它保證**連續函數一定有反導函數**，即使寫不出公式。例如 $\sqrt{1+t^4}$ 的反導函數就是 $\int_0^x\sqrt{1+t^4}\,dt$。

:::predict 如果 $f(x)\lt0$，累積函數 $F(x)=\int_a^xf(t)\,dt$ 在那裡是遞增還是遞減？
遞減，因為 $F'(x)=f(x)\lt0$。$f$ 在軸下，累積進來的是負的面積。$f$ 由正變負的地方，$F$ 有極大值。
:::

:::widget integration_accum 上圖的面積，就是下圖的高度
拖動 $x$。上圖塗色的帶號面積，等於下圖 $F$ 的高度；上圖的高度 $f(x)$，等於下圖切線的斜率。

1. 選 $\cos t$，看 $x=\frac\pi2$：$f=0$，$F$ 的切線是水平的，剛好是最高點。
2. 讓 $x$ 走到起點 $a$ 的左邊。$F$ 的正負和面積的關係會反過來。
3. 選例題 10 的速度。$F$ 是位移，$t=4$ 以後開始往回走。
4. 換一個起點 $a$，下圖整條平移，斜率不變。
:::

:::example ch4/4.4/7 直接用第二基本定理
計算 $\frac{d}{dx}\left[\int_0^x\sqrt{t^2+1}\,dt\right]$。

== 步驟
- $f(t)=\sqrt{t^2+1}$ 對所有實數連續 :: $t^2+1\ge1$，根號沒有問題。符合定理條件。
- $\frac{d}{dx}\left[\int_0^x\sqrt{t^2+1}\,dt\right]=\sqrt{x^2+1}$ :: 下限是常數，上限剛好是 $x$。把 $t$ 換成 $x$ 就好。

== 為什麼不用先積分
$\sqrt{t^2+1}$ 的反導函數要到第 8 章才會算，而且很長。但是先累積再微分，等於什麼都沒做，所以不需要知道它。

== 驗算與錯法
**驗算。** 在 $x=1$ 用數值檢查。$\int_1^{1.01}\sqrt{t^2+1}\,dt$ 約等於中點高 $\sqrt{1.005^2+1}\approx1.41775$ 乘寬 $0.01$，除以 $0.01$ 得 $1.4178$，靠近 $\sqrt2\approx1.4142$。

**常見錯法。** 對被積函數再微分一次，答 $\frac{x}{\sqrt{x^2+1}}$。微分和積分抵消了，剩下的是被積函數本身，不是它的導數。
:::

### 上限不是 x 的時候

上限是 $g(x)$ 時，它是合成函數，要用連鎖律。設 $G(u)=\int_a^uf(t)\,dt$，則 $\int_a^{g(x)}f(t)\,dt=G(g(x))$，導數是 $G'(g(x))g'(x)$：

:::key 變動上下限的微分公式
$$\frac{d}{dx}\int_a^{g(x)}f(t)\,dt=f(g(x))\,g'(x)$$
上下限都有 $x$ 時，先在常數 $a$ 切開：
$$\begin{aligned}\int_{h(x)}^{g(x)}f(t)\,dt&=\int_a^{g(x)}f(t)\,dt-\int_a^{h(x)}f(t)\,dt\\\frac{d}{dx}\int_{h(x)}^{g(x)}f(t)\,dt&=f(g(x))\,g'(x)-f(h(x))\,h'(x)\end{aligned}$$
:::

:::example ch4/4.4/8 上限是 x³
求 $F(x)=\int_{\pi/2}^{x^3}\cos t\,dt$ 的導數。

== 步驟
- 令 $u=x^3$，則 $F=\int_{\pi/2}^u\cos t\,dt$ :: 上限不是單純的 $x$，把它叫做 $u$。
- $\frac{dF}{dx}=\frac{dF}{du}\cdot\frac{du}{dx}$ :: 連鎖律。$F$ 透過 $u$ 依賴 $x$。
- $\frac{dF}{du}=\cos u$ :: 第二基本定理。對 $u$ 來說，上限剛好是變數本身。
- $\frac{du}{dx}=3x^2$ :: 微分 $x^3$。
- $F'(x)=\cos(x^3)\cdot3x^2=3x^2\cos(x^3)$ :: 相乘，把 $u$ 換回 $x^3$。

== 為什麼多一個 $3x^2$
累積的速度有兩個因素：右端點那裡的高度 $\cos(x^3)$，以及右端點移動得多快。$x$ 增加一點點，$x^3$ 增加約 $3x^2$ 倍。端點跑得快，面積就累積得快。

== 驗算與錯法
**先積分再微分。** $F(x)=\left[\sin t\right]_{\pi/2}^{x^3}=\sin(x^3)-1$，$F'(x)=\cos(x^3)\cdot3x^2$，相同。

**常見錯法一。** 答 $\cos(x^3)$，漏了連鎖律的 $3x^2$。上限不是單純的 $x$ 時，都要多乘這一項。

**常見錯法二。** 把下限也代進去，寫 $3x^2\cos(x^3)-\cos\frac\pi2$。下限是常數，它的導數是 $0$，沒有貢獻。這題 $\cos\frac\pi2$ 剛好是 $0$，看不出錯，換成別的下限就錯了。
:::

:::widget integration_moving 兩端都在動的積分
上下限都跟著 $x$ 移動。右端進來的面積速率是 $f(g)\,g'$，左端離開的是 $f(h)\,h'$，相減就是 $F'(x)$。

1. 選 $\int_{\pi/2}^{x^3}\cos t\,dt$，比較「漏掉 $g'$」和正確的導數。
2. 選 $\int_x^{x^2}\sqrt{1+t^2}\,dt$（2023 期中考題）。$x=1$ 時兩端重合，$F=0$，但 $F'$ 不是 $0$。
3. 最後一格是用很小的 $\Delta x$ 算出來的差商，用來核對公式。
:::

:::supp 被積函數裡也有 x：萊布尼茲積分法則
如果被積函數本身含有 $x$，例如 $\int_0^x(x-t)f(t)\,dt$，上面的公式就不夠。講義的中文摘要列了完整版。$a(x)$、$b(x)$ 可微，$f$ 和 $\frac{\partial f}{\partial x}$ 都連續時：
$$\begin{aligned}\frac{d}{dx}\int_{a(x)}^{b(x)}f(x,t)\,dt=\ &f(x,b(x))\,b'(x)-f(x,a(x))\,a'(x)\\&+\int_{a(x)}^{b(x)}\frac{\partial}{\partial x}f(x,t)\,dt\end{aligned}$$
$\frac\partial{\partial x}$ 表示把 $t$ 當常數，只對 $x$ 微分（13.3 節）。被積函數沒有 $x$ 時，最後一項是 $0$，就回到上面的公式。

簡單的情形可以自己處理：$x$ 對 $t$ 的積分是常數，先提出來。$\int_0^xx\cos t\,dt=x\int_0^x\cos t\,dt$，再用積法則，得 $\sin x+x\cos x$。**千萬不要直接把 $t$ 換成 $x$ 寫 $x\cos x$。**
:::

### 淨變化定理

把基本定理的 $f$ 寫成 $F'$，就得到工程上最常用的樣子：

:::theorem （淨變化定理 The Net Change Theorem）
變化率 $F'(x)$ 在 $[a,b]$ 上的定積分，等於 $F$ 的淨變化：
$$\int_a^bF'(x)\,dx=F(b)-F(a)$$
（$F'$ 連續）
:::

| 變化率 | 積分得到 |
|---|---|
| 流率（公升/分） | 流入的體積（公升） |
| 速度（公尺/秒） | 位移（公尺） |
| 加速度（公尺/秒²） | 速度的變化 |
| 電流（安培） | 通過的電量（庫侖） |

單位也會告訴你對不對：$\int$ 的單位是「被積函數的單位」乘「積分變數的單位」。

:::example ee4/4.4/9 流入儲槽的量 [fold]
化學藥品以每分鐘 $180+3t$ 公升的速率流入儲槽（$0\le t\le60$，$t$ 的單位是分）。前 $20$ 分鐘流入多少公升？

== 步驟
- 令 $c(t)$ 是時刻 $t$ 槽內的量，$c'(t)=180+3t$ :: 題目給的是速率，也就是導數。
- $c(20)-c(0)=\int_0^{20}(180+3t)\,dt$ :: 淨變化定理。「前 $20$ 分鐘」是 $t=0$ 到 $t=20$。
- $=\left[180t+\frac32t^2\right]_0^{20}$ :: 逐項找反導函數。
- $=3600+600=4200$ :: $\frac32\cdot400=600$。
- 流入 $4200$ 公升 :: 單位：（公升/分）乘分。

== 圖形的意思
流率圖是一條上升的直線，從 $180$ 升到 $240$。底下是梯形，面積 $\frac12(180+240)\cdot20=4200$。

== 驗算與錯法
**驗算。** 梯形面積和積分相同。

**常見錯法。** 只代 $t=20$：$180+60=240$。那是第 $20$ 分鐘當下的**速率**，不是總量。或者用起始速率乘時間，$180\cdot20=3600$，漏掉了速率變快的部分。
:::

位移和路程的差別，就是帶號面積和總面積的差別：
$$\text{位移}=\int_a^bv(t)\,dt,\qquad\text{總路程}=\int_a^b|v(t)|\,dt$$

:::example ee4/4.4/10 位移與總路程
質點沿直線運動，速度 $v(t)=t^3-10t^2+29t-20$（公尺/秒）。在 $1\le t\le5$ 內，(a) 位移是多少？(b) 總路程是多少？

== 步驟
**a.**

- $\text{位移}=\int_1^5(t^3-10t^2+29t-20)\,dt$ :: 位移是速度的定積分，往左的部分自動扣掉。
- $=\left[\frac{t^4}4-\frac{10}3t^3+\frac{29}2t^2-20t\right]_1^5$ :: 逐項找反導函數，記為 $s(t)$。
- $s(5)=\frac{625}4-\frac{1250}3+\frac{725}2-100=\frac{25}{12}$ :: 通分到 $12$：$1875-5000+4350-1200=25$。
- $s(1)=\frac14-\frac{10}3+\frac{29}2-20=-\frac{103}{12}$ :: $3-40+174-240=-103$。
- $\frac{25}{12}+\frac{103}{12}=\frac{128}{12}=\frac{32}3$ :: 往右 $\frac{32}3$ 公尺。

**b.**

- $v(t)=(t-1)(t-4)(t-5)$ :: 找速度變號的時刻。$v(1)=1-10+29-20=0$，所以有因式 $t-1$，剩下 $t^2-9t+20$。
- $[1,4]$ 上 $v\ge0$，$[4,5]$ 上 $v\le0$ :: 代 $t=2$：$1\cdot(-2)(-3)=6$。代 $t=4.5$：$3.5(0.5)(-0.5)\lt0$。
- $\text{路程}=\int_1^4v\,dt-\int_4^5v\,dt$ :: 後段速度是負的，加負號變正。
- $s(4)=64-\frac{640}3+232-80=\frac83$ :: 同一個反導函數。
- $\int_1^4v\,dt=\frac83+\frac{103}{12}=\frac{45}4$ :: $\frac{32+103}{12}=\frac{135}{12}$。
- $\int_4^5v\,dt=\frac{25}{12}-\frac83=-\frac7{12}$ :: 往左走了 $\frac7{12}$ 公尺。
- $\text{路程}=\frac{45}4+\frac7{12}=\frac{142}{12}=\frac{71}6$ :: 約 $11.83$ 公尺。

== 圖形
<figure data-fig="vel" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 400 280" role="img" aria-label="v(t)：[1, 4] 往右，[4, 5] 往左" style="width:100%;max-width:440px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M110.2 188.2L110.2 188.2L112.3 178.6L114.4 169.4L116.5 160.5L118.6 152.1L120.7 144.2L122.8 136.6L124.9 129.4L127.0 122.5L129.1 116.1L131.2 110.0L133.3 104.3L135.5 98.9L137.6 93.9L139.7 89.2L141.8 84.9L143.9 80.9L146.0 77.2L148.1 73.8L150.2 70.8L152.3 68.0L154.4 65.5L156.5 63.3L158.6 61.4L160.7 59.8L162.8 58.4L164.9 57.3L167.0 56.4L169.1 55.8L171.2 55.4L173.3 55.3L175.4 55.4L177.5 55.6L179.7 56.1L181.8 56.8L183.9 57.7L186.0 58.8L188.1 60.1L190.2 61.5L192.3 63.1L194.4 64.9L196.5 66.8L198.6 68.9L200.7 71.1L202.8 73.5L204.9 75.9L207.0 78.5L209.1 81.2L211.2 84.1L213.3 87.0L215.4 90.0L217.5 93.0L219.6 96.2L221.8 99.4L223.9 102.7L226.0 106.1L228.1 109.5L230.2 113.0L232.3 116.4L234.4 120.0L236.5 123.5L238.6 127.0L240.7 130.6L242.8 134.2L244.9 137.7L247.0 141.3L249.1 144.8L251.2 148.3L253.3 151.8L255.4 155.2L257.5 158.6L259.6 161.9L261.7 165.1L263.8 168.3L266.0 171.5L268.1 174.5L270.2 177.5L272.3 180.3L274.4 183.1L276.5 185.7L278.6 188.2L278.6 188.2Z" fill="#dfe7f5"/><path d="M278.6 188.2L278.6 188.2L279.3 189.0L280.0 189.8L280.7 190.6L281.4 191.4L282.1 192.2L282.8 192.9L283.5 193.6L284.2 194.3L284.9 195.0L285.6 195.7L286.3 196.4L287.0 197.0L287.7 197.7L288.4 198.3L289.1 198.9L289.8 199.5L290.5 200.0L291.2 200.6L291.9 201.1L292.6 201.6L293.3 202.1L294.0 202.5L294.7 203.0L295.4 203.4L296.1 203.8L296.8 204.2L297.5 204.6L298.2 204.9L298.9 205.3L299.6 205.6L300.3 205.9L301.0 206.1L301.7 206.4L302.4 206.6L303.1 206.8L303.8 207.0L304.5 207.1L305.2 207.2L305.9 207.3L306.6 207.4L307.3 207.5L308.0 207.5L308.7 207.5L309.5 207.5L310.2 207.5L310.9 207.4L311.6 207.3L312.3 207.2L313.0 207.0L313.7 206.9L314.4 206.7L315.1 206.4L315.8 206.2L316.5 205.9L317.2 205.6L317.9 205.3L318.6 204.9L319.3 204.5L320.0 204.1L320.7 203.6L321.4 203.2L322.1 202.7L322.8 202.1L323.5 201.6L324.2 201.0L324.9 200.3L325.6 199.7L326.3 199.0L327.0 198.3L327.7 197.5L328.4 196.7L329.1 195.9L329.8 195.1L330.5 194.2L331.2 193.3L331.9 192.3L332.6 191.4L333.3 190.4L334.0 189.3L334.7 188.2L334.7 188.2Z" fill="#f7d9d3"/><path d="M26.0 188.2H374.0M54.1 254.0V26.0" stroke="#77716a" fill="none"/><path d="M101.2 234.3L104.4 217.2L107.5 201.0L110.7 185.8L113.9 171.7L117.0 158.4L120.2 146.1L123.4 134.7L126.5 124.1L129.7 114.4L132.9 105.6L136.0 97.5L139.2 90.3L142.3 83.8L145.5 78.0L148.7 72.9L151.8 68.6L155.0 64.9L158.2 61.8L161.3 59.3L164.5 57.5L167.7 56.2L170.8 55.5L174.0 55.3L177.2 55.6L180.3 56.3L183.5 57.6L186.6 59.2L189.8 61.3L193.0 63.7L196.1 66.5L199.3 69.6L202.5 73.1L205.6 76.8L208.8 80.8L212.0 85.1L215.1 89.5L218.3 94.2L221.5 99.0L224.6 104.0L227.8 109.0L230.9 114.2L234.1 119.5L237.3 124.8L240.4 130.2L243.6 135.5L246.8 140.9L249.9 146.2L253.1 151.4L256.3 156.5L259.4 161.6L262.6 166.4L265.8 171.2L268.9 175.7L272.1 180.1L275.2 184.2L278.4 188.0L281.6 191.6L284.7 194.9L287.9 197.8L291.1 200.5L294.2 202.7L297.4 204.5L300.6 205.9L303.7 206.9L306.9 207.4L310.1 207.5L313.2 207.0L316.4 205.9L319.5 204.4L322.7 202.2L325.9 199.4L329.0 196.0L332.2 191.9L335.4 187.2L338.5 181.7L341.7 175.6L344.9 168.7L348.0 161.0L351.2 152.5L354.4 143.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M110.2 188.2v4" stroke="#77716a"/><text x="110" y="205" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M278.6 188.2v4" stroke="#77716a"/><text x="279" y="205" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><path d="M334.7 188.2v4" stroke="#77716a"/><text x="335" y="205" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="48" y="105" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="189" y="140" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">45/4</text><text x="307" y="233" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">7/12</text><text x="206" y="44" font-size="12" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">v = t³ − 10t² + 29t − 20</text><text x="388" y="182" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t</text><text x="61" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">v</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">v(t)：[1, 4] 往右，[4, 5] 往左</div></div></div></figure>

藍色是往右走的 $11.25$ 公尺，紅色是往左走的約 $0.58$ 公尺。相減是位移，相加是路程。

== 驗算與錯法
**驗算。** 位移 $\frac{45}4-\frac7{12}=\frac{128}{12}=\frac{32}3$，和 a 相同。路程要大於或等於位移：$11.83\ge10.67$，對。

**常見錯法。** 寫 $\left|\int_1^5v\,dt\right|$ 當路程。這還是位移的大小。要先找出 $v=0$ 的時刻，切開，各自取絕對值。
:::

:::quiz 4.4 觀念
$\int_{-1}^2\frac1{x^2}\,dx=\left[-\frac1x\right]_{-1}^2=-\frac12-1=-\frac32$，哪裡錯了？
- [ ] 反導函數找錯 :: $\left(-\frac1x\right)'=\frac1{x^2}$，在 $x\ne0$ 沒有錯。
- [ ] 代上下限時正負號算錯 :: $-\frac12-(1)=-\frac32$，算術沒錯。
- [x] $\frac1{x^2}$ 在 $x=0$ 不連續，不能用基本定理 :: 對。正的函數積出負數，就是警訊。
- [ ] 少了 $+C$ :: 定積分本來就不用寫 $C$，它會抵消。
:::

:::quiz 4.4 計算
$\frac{d}{dx}\int_2^{x^2}\sqrt{1+t^3}\,dt=$？
- [x] $2x\sqrt{1+x^6}$ :: 對。把 $t=x^2$ 代入得 $\sqrt{1+x^6}$，再乘 $(x^2)'=2x$。
- [ ] $\sqrt{1+x^6}$ :: 漏了連鎖律的 $2x$。
- [ ] $2x\sqrt{1+x^3}$ :: $t$ 要換成 $x^2$，不是 $x$。$(x^2)^3=x^6$。
- [ ] $2x\sqrt{1+x^6}-3$ :: $3$ 是 $\sqrt{1+2^3}$。下限是常數，沒有貢獻。
:::

:::quiz 4.4 計算
$\frac{d}{dx}\int_x^3\cos(t^2)\,dt=$？
- [ ] $\cos(x^2)$ :: $x$ 在下限。先對調上下限，會多一個負號。
- [ ] $\cos9-\cos(x^2)$ :: 這是 $f(3)-f(x)$。基本定理用的是反導函數 $F$ 的差，不是 $f$ 的差。
- [x] $-\cos(x^2)$ :: 對。$\int_x^3=-\int_3^x$，微分後是負的被積函數。
- [ ] $2x\sin(x^2)$ :: 這是對 $-\cos(x^2)$ 微分的結果。不需要再微分被積函數。
:::

:::quiz 4.4 應用
$f(x)=x^2$ 在 $[0,3]$ 的平均值是？
- [ ] $9$ :: 這是 $\int_0^3x^2\,dx$，還沒除以寬度 $3$。
- [ ] $4.5$ :: 這是頭尾值 $0$ 和 $9$ 的平均。直線才保證能這樣算，這裡是曲線。
- [ ] $2.25$ :: 這是中點 $x=1.5$ 的函數值，不是平均值。
- [x] $3$ :: 對。$\frac13\cdot9=3$，在 $c=\sqrt3$ 達到。
:::

## 代換積分 {#s45 4.5}

:::why
馬達轉一個有偏心負載的軸，扭矩 $\tau$ 隨**角度** $\theta$ 改變，角度又隨**時間** $t$ 改變。馬達做的功是功率對時間的積分：
$$W=\int_{t_1}^{t_2}\tau(\theta(t))\,\theta'(t)\,dt$$
式子看起來很複雜。可是如果直接用角度當變數，它就是 $\int_{\theta_1}^{\theta_2}\tau(\theta)\,d\theta$，和轉得快或慢完全無關。

把積分換到比較自然的變數，式子就變簡單。這就是代換積分。
:::

:::video 4.5
:::

### 倒著用連鎖律

連鎖律說 $\frac{d}{dx}[F(g(x))]=F'(g(x))\,g'(x)$。從右讀到左，就是一條積分公式。

:::theorem 4.12（合成函數的反微分 Antidifferentiation of a composite function）
設 $g$ 的值域是區間 $I$，$f$ 在 $I$ 上連續。如果 $g$ 在定義域可微，$F$ 是 $f$ 在 $I$ 上的反導函數，那麼
$$\int f(g(x))\,g'(x)\,dx=F(g(x))+C$$
令 $u=g(x)$，則 $du=g'(x)\,dx$，上式變成
$$\int f(u)\,du=F(u)+C$$
:::

被積函數要有兩個零件：

| 零件 | 在 $\int(x^2+1)^2(2x)\,dx$ 裡 |
|---|---|
| 外層函數 $f$ | 平方 $(\ )^2$ |
| 內層函數 $g(x)$ | $x^2+1$ |
| 內層的導數 $g'(x)$ | $2x$ |

:::predict $\int(x^2+1)^2\,dx$ 可以令 $u=x^2+1$ 嗎？
$du=2x\,dx$，可是式子裡沒有 $x$ 可以湊，硬換會跑出 $\sqrt{u-1}$，更難算。這題展開最快：$\int(x^4+2x^2+1)\,dx=\frac{x^5}5+\frac{2x^3}3+x+C$。少了內層的導數，代換通常就幫不上忙。
:::

### 看出樣式

:::example ch4/4.5/1 認出樣式
求 $\int(x^2+1)^2(2x)\,dx$。

== 步驟
- 內層 $g(x)=x^2+1$，$g'(x)=2x$ :: 被平方的東西就是內層。它的導數 $2x$ 剛好在旁邊。
- 外層 $f(u)=u^2$，反導函數 $F(u)=\frac{u^3}3$ :: 冪法則。
- $\int(x^2+1)^2(2x)\,dx=\frac{(x^2+1)^3}3+C$ :: 定理 4.12：把 $u=x^2+1$ 放進 $F$。$2x$ 被「用掉」了，不出現在答案裡。

== 寫成 u
同一件事用變數變換寫一次：令 $u=x^2+1$，$du=2x\,dx$，
$$\int\underbrace{(x^2+1)^2}_{u^2}\ \underbrace{(2x)\,dx}_{du}=\int u^2\,du=\frac{u^3}3+C=\frac{(x^2+1)^3}3+C$$

== 驗算與錯法
**驗算。** $\frac{d}{dx}\left[\frac{(x^2+1)^3}3\right]=\frac{3(x^2+1)^2\cdot2x}3=(x^2+1)^2(2x)$。

**常見錯法。** 把 $2x$ 也積分，寫 $\frac{(x^2+1)^3}3\cdot x^2$。乘積不能分開積。$2x\,dx$ 是 $du$ 的一部分，換掉就不見了。
:::

:::example ch4/4.5/2 三角函數的內層
求 $\int5\cos5x\,dx$。

== 步驟
- 內層 $g(x)=5x$，$g'(x)=5$ :: 餘弦裡面是 $5x$，前面剛好有 $5$。
- 外層 $f(u)=\cos u$，$F(u)=\sin u$ :: 基本公式。
- $\int5\cos5x\,dx=\sin5x+C$ :: 定理 4.12。

== 少了 5 會怎樣
$\int\cos5x\,dx=\frac15\int5\cos5x\,dx=\frac15\sin5x+C$。內層是 $ax$（$a\ne0$）時，答案前面要除以 $a$。這個結果很常用：
$$\int\cos ax\,dx=\frac1a\sin ax+C,\qquad\int\sin ax\,dx=-\frac1a\cos ax+C$$

== 驗算與錯法
**驗算。** $\frac{d}{dx}[\sin5x]=\cos5x\cdot5$，相同。

**常見錯法。** 答 $5\sin5x+C$。微分得到 $25\cos5x$，多了 $5$ 倍。前面的 $5$ 已經當成 $g'(x)$ 用掉了。
:::

### 差一個常數倍：乘一個、除一個

內層導數的「變數部分」有了，只缺常數倍，就自己補上，再除回來。依據是 $k\ne0$ 時 $\int kf(x)\,dx=k\int f(x)\,dx$。

:::example ch4/4.5/3 補常數倍
求 $\int x(x^2+1)^2\,dx$。

== 步驟
- 內層 $g(x)=x^2+1$，需要 $g'(x)=2x$ :: 式子裡只有 $x$，缺一個 $2$。
- $\int x(x^2+1)^2\,dx=\int(x^2+1)^2\left(\frac12\right)(2x)\,dx$ :: 乘 $2$ 再乘 $\frac12$，值不變。
- $=\frac12\int(x^2+1)^2(2x)\,dx$ :: $\frac12$ 是常數，可以提出去。
- $=\frac12\cdot\frac{(x^2+1)^3}3+C$ :: 剩下的就是例題 1。
- $=\frac{(x^2+1)^3}6+C$ :: 化簡。

== 換方法
展開再積：
$$\int(x^5+2x^3+x)\,dx=\frac{x^6}6+\frac{x^4}2+\frac{x^2}2+C$$
而 $\frac{(x^2+1)^3}6=\frac{x^6}6+\frac{x^4}2+\frac{x^2}2+\frac16$。兩個答案差常數 $\frac16$，都正確，$C$ 會吸收掉。

== 驗算與錯法
**驗算。** $\frac{d}{dx}\left[\frac{(x^2+1)^3}6\right]=\frac{3(x^2+1)^2\cdot2x}6=x(x^2+1)^2$。

**常見錯法一。** 漏掉 $\frac12$，答 $\frac{(x^2+1)^3}3$。微分回去就會發現多了 $2$ 倍。

**常見錯法二。** 用同樣的辦法補**變數**，例如 $\int(x^2+1)^2\,dx=\frac1{2x}\int(x^2+1)^2(2x)\,dx$。$\frac1{2x}$ 不是常數，不能提到積分號外面。
:::

### 變數變換：完整換成 u

:::strategy 變數變換的六步
1. **選 $u=g(x)$。** 通常選合成函數的內層，例如被取次方、被開根號的部分。
2. **算 $du=g'(x)\,dx$。**
3. **把積分全部改寫成 $u$。** $x$ 和 $dx$ 一個都不能留。
4. **算出對 $u$ 的積分。**
5. **把 $u$ 換回 $g(x)$**，答案用 $x$ 表示。
6. **微分檢查。**
:::

:::example ch4/4.5/4 根號裡是一次式
求 $\int\sqrt{2x-1}\,dx$。

== 步驟
- 令 $u=2x-1$ :: 根號裡面是內層。
- $du=2\,dx\ \Rightarrow\ dx=\frac{du}2$ :: 微分，再解出 $dx$。
- $\int\sqrt{2x-1}\,dx=\int u^{1/2}\cdot\frac{du}2$ :: $\sqrt{2x-1}$ 和 $dx$ 都換掉，沒有 $x$ 了。
- $=\frac12\cdot\frac{u^{3/2}}{3/2}+C=\frac13u^{3/2}+C$ :: 冪法則，$\frac12\cdot\frac23=\frac13$。
- $=\frac13(2x-1)^{3/2}+C$ :: 換回 $x$。

== 為什麼 $dx$ 不等於 $du$
$u=2x-1$ 走得比 $x$ 快一倍。$x$ 走 $1$ 格，$u$ 走 $2$ 格，所以 $du=2\,dx$。直接把 $dx$ 寫成 $du$，寬度就多算了一倍。

== 驗算與錯法
**驗算。** $\frac{d}{dx}\left[\frac13(2x-1)^{3/2}\right]=\frac13\cdot\frac32(2x-1)^{1/2}\cdot2=\sqrt{2x-1}$。

**常見錯法。** 答 $\frac23(2x-1)^{3/2}+C$。忘了 $dx=\frac{du}2$，微分會得到 $2\sqrt{2x-1}$。
:::

:::example ee4/4.5/5 換完還剩下 x
求 $\int x\sqrt{2x-1}\,dx$。

== 步驟
- 令 $u=2x-1$，則 $dx=\frac{du}2$ :: 和例題 4 一樣。
- $x=\frac{u+1}2$ :: 前面多了一個 $x$，要從 $u=2x-1$ 解出 $x$ 來換掉。
- $\int x\sqrt{2x-1}\,dx=\int\frac{u+1}2\cdot u^{1/2}\cdot\frac{du}2$ :: 三個部分全部換成 $u$。
- $=\frac14\int\left(u^{3/2}+u^{1/2}\right)du$ :: 乘開，$u\cdot u^{1/2}=u^{3/2}$。
- $=\frac14\left(\frac25u^{5/2}+\frac23u^{3/2}\right)+C$ :: 冪法則。
- $=\frac1{10}(2x-1)^{5/2}+\frac16(2x-1)^{3/2}+C$ :: 乘開，換回 $x$。

== 什麼時候可以這樣做
$x$ 不是 $du$ 的一部分（$du=2\,dx$ 沒有 $x$），所以例題 3 的「補常數」用不上。但 $u$ 是一次式，$x$ 很容易用 $u$ 表示。關鍵的好處是：根號裡的兩項變成一項，乘法就能展開。

== 驗算與錯法
**驗算。** 微分：$\frac1{10}\cdot\frac52\cdot2(2x-1)^{3/2}+\frac16\cdot\frac32\cdot2(2x-1)^{1/2}$ $=\frac12(2x-1)^{1/2}\left[(2x-1)+1\right]=x\sqrt{2x-1}$。

**常見錯法。** 把 $x$ 當常數提出去，寫 $x\cdot\frac13(2x-1)^{3/2}$。$x$ 會變，必須跟著換成 $u$。
:::

:::example ch4/4.5/6 三角函數的次方
求 $\int\sin^23x\cos3x\,dx$。

== 步驟
- $\sin^23x=(\sin3x)^2$ :: 先改寫，才看得出誰被平方。
- 令 $u=\sin3x$ :: 內層是被平方的 $\sin3x$。
- $du=3\cos3x\,dx\ \Rightarrow\ \cos3x\,dx=\frac{du}3$ :: 連鎖律：$\sin$ 變 $\cos$，再乘 $3x$ 的導數 $3$。
- $\int\sin^23x\cos3x\,dx=\int u^2\cdot\frac{du}3$ :: 全部換成 $u$。
- $=\frac13\cdot\frac{u^3}3+C=\frac{u^3}9+C$ :: 冪法則。
- $=\frac19\sin^33x+C$ :: 換回 $x$。

== 為什麼不選 $u=\cos3x$
那樣 $du=-3\sin3x\,dx$，只能用掉一個 $\sin3x$，還剩下一個換不掉。選 $u$ 的原則：**選完以後，剩下的部分要剛好是它的導數（差常數倍）**。

== 驗算與錯法
**驗算。** $\frac{d}{dx}\left[\frac19(\sin3x)^3\right]=\frac19\cdot3(\sin3x)^2\cdot3\cos3x=\sin^23x\cos3x$。

**常見錯法。** 答 $\frac13\sin^33x+C$，漏了內層 $3x$ 的 $3$。微分會多出 $3$ 倍。
:::

### 廣義冪法則

最常見的代換，是某個式子的次方。

:::theorem 4.13（廣義積分冪法則 The General Power Rule for Integration）
如果 $g$ 是 $x$ 的可微函數，那麼
$$\int[g(x)]^ng'(x)\,dx=\frac{[g(x)]^{n+1}}{n+1}+C,\qquad n\ne-1$$
令 $u=g(x)$，就是
$$\int u^n\,du=\frac{u^{n+1}}{n+1}+C,\qquad n\ne-1$$
:::

$g'(x)$ 一定要在場。少了它，這個公式就不成立。

:::example ch4/4.5/7 五題廣義冪法則
計算：(a) $\int3(3x-1)^4\,dx$　(b) $\int(2x+1)(x^2+x)\,dx$　(c) $\int3x^2\sqrt{x^3-2}\,dx$　(d) $\int\frac{-4x}{(1-2x^2)^2}\,dx$　(e) $\int\cos^2x\sin x\,dx$

== 步驟
**a.**

- $u=3x-1,\quad du=3\,dx$ :: 被四次方的是 $3x-1$，前面的 $3$ 剛好是它的導數。
- $\int u^4\,du=\frac{u^5}5+C=\frac{(3x-1)^5}5+C$ :: 冪法則，換回 $x$。

**b.**

- $u=x^2+x,\quad du=(2x+1)\,dx$ :: 一次方也是次方，$n=1$。
- $\int u\,du=\frac{u^2}2+C=\frac{(x^2+x)^2}2+C$ :: 換回 $x$。

**c.**

- $u=x^3-2,\quad du=3x^2\,dx$ :: 根號裡面是內層。
- $\int u^{1/2}\,du=\frac23u^{3/2}+C$ :: $n=\frac12$。
- $=\frac23(x^3-2)^{3/2}+C$ :: 換回 $x$。

**d.**

- $u=1-2x^2,\quad du=-4x\,dx$ :: 分母被平方的部分，分子剛好是它的導數，負號也對。
- $\int\frac{du}{u^2}=\int u^{-2}\,du=\frac{u^{-1}}{-1}+C$ :: 分母的次方改成負次方，$n=-2$。
- $=-\frac1{1-2x^2}+C$ :: 換回 $x$。

**e.**

- $u=\cos x,\quad du=-\sin x\,dx$ :: 被平方的是 $\cos x$。導數多一個負號。
- $\int\cos^2x\sin x\,dx=-\int u^2\,du$ :: $\sin x\,dx=-du$。
- $=-\frac{u^3}3+C=-\frac{\cos^3x}3+C$ :: 換回 $x$。

== 各題的 u 和 n
| 題 | $u$ | $du$ | $n$ |
|---|---|---|---|
| a | $3x-1$ | $3\,dx$ | $4$ |
| b | $x^2+x$ | $(2x+1)\,dx$ | $1$ |
| c | $x^3-2$ | $3x^2\,dx$ | $\frac12$ |
| d | $1-2x^2$ | $-4x\,dx$ | $-2$ |
| e | $\cos x$ | $-\sin x\,dx$ | $2$ |

只有 e 需要自己補負號，其他四題的 $du$ 都現成。

== 驗算與錯法
**驗算。** 逐題微分：

- a：$\frac{5(3x-1)^4\cdot3}5=3(3x-1)^4$。
- b：$\frac{2(x^2+x)(2x+1)}2=(2x+1)(x^2+x)$。
- c：$\frac23\cdot\frac32(x^3-2)^{1/2}\cdot3x^2=3x^2\sqrt{x^3-2}$。
- d：$-(-1)(1-2x^2)^{-2}(-4x)=\frac{-4x}{(1-2x^2)^2}$。
- e：$-\frac{3\cos^2x\,(-\sin x)}3=\cos^2x\sin x$。

**常見錯法。** e 忘了負號，答 $\frac{\cos^3x}3$。d 把 $\frac1{u^2}$ 的次方加一算成 $-3$。
:::

### 定積分的代換：上下限一起換

:::theorem 4.14（定積分的變數變換 Change of variables for definite integrals）
如果 $u=g(x)$ 在 $[a,b]$ 上有**連續的導數**，$f$ 在 $g$ 的值域上連續，那麼
$$\int_a^bf(g(x))\,g'(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du$$
:::

原因：設 $F$ 是 $f$ 的反導函數，兩邊都等於 $F(g(b))-F(g(a))$。

上下限 $a$、$b$ 是 $x$ 的值。換成 $u$ 以後，上下限要換成 $u$ 的值。有兩種正確的寫法：

| | 換上下限 | 換回 $x$ |
|---|---|---|
| 做法 | $u=g(a)$ 到 $u=g(b)$，直接代 $u$ | 先求 $x$ 的反導函數，再代 $a$、$b$ |
| 優點 | 不用把 $u$ 換回去，比較短 | 上下限不動 |
| 最常見的錯 | $u$ 的積分配 $x$ 的上下限 | 忘了換回來 |

**新的上下限照順序填**：$g(a)$ 放下面，$g(b)$ 放上面，即使 $g(a)\gt g(b)$。不要自己調大小。

:::widget integration_sub 兩張圖，同一個面積
左圖用 $x$，右圖用 $u$。拖動 $x$，$u=g(x)$ 跟著走，兩邊塗色的帶號面積一直相同，雖然形狀不一樣。

1. 選例題 8，看 $x$ 從 $0$ 到 $1$ 時，$u$ 從 $1$ 到 $2$。
2. 打開「上下限沒換」，看拿 $x$ 的上下限去算 $u$ 的積分會差多少。
3. 選 2023 小考的 $u=1-\sqrt x$。$x$ 往右，$u$ 往左走。
:::

:::example ch4/4.5/8 換上下限
計算 $\int_0^1x(x^2+1)^3\,dx$。

== 步驟
- 令 $u=x^2+1$，$du=2x\,dx\ \Rightarrow\ x\,dx=\frac{du}2$ :: 內層是 $x^2+1$，缺常數 $2$。
- $x=0\Rightarrow u=0^2+1=1$ :: 新的下限。
- $x=1\Rightarrow u=1^2+1=2$ :: 新的上限。
- $\int_0^1x(x^2+1)^3\,dx=\frac12\int_1^2u^3\,du$ :: 函數、微分、上下限一次全換。
- $=\frac12\left[\frac{u^4}4\right]_1^2=\frac12\left(4-\frac14\right)$ :: 直接代 $u$ 的上下限，不用換回 $x$。
- $=\frac{15}8$ :: $\frac12\cdot\frac{15}4$。

== 換回 x 的寫法
先算不定積分：$\int x(x^2+1)^3\,dx=\frac{(x^2+1)^4}8+C$。再代 $x$ 的上下限：
$$\left[\frac{(x^2+1)^4}8\right]_0^1=\frac{16}8-\frac18=\frac{15}8$$
兩種寫法都對，選一種從頭用到尾。

== 驗算與錯法
**驗算。** 展開 $x(x^2+1)^3=x^7+3x^5+3x^3+x$，積分 $\frac18+\frac36+\frac34+\frac12=\frac{15}8$。

**常見錯法。** 寫 $\frac12\int_0^1u^3\,du=\frac18$。上下限還是 $x$ 的值。這是代換積分最常見的錯。
:::

:::example ch4/4.5/9 根號換成整個 u
計算 $\int_1^5\frac x{\sqrt{2x-1}}\,dx$。

== 步驟
- 令 $u=\sqrt{2x-1}$ :: 把整個根號設成 $u$，根號就消失了。在 $[1,5]$ 上 $2x-1\ge1$，沒有分母為 $0$ 的問題。
- $u^2=2x-1\ \Rightarrow\ x=\frac{u^2+1}2$ :: 解出 $x$。
- $2u\,du=2\,dx\ \Rightarrow\ dx=u\,du$ :: 對 $u^2=2x-1$ 兩邊微分。
- $x=1\Rightarrow u=1$；$x=5\Rightarrow u=\sqrt9=3$ :: 換上下限。
- $\int_1^5\frac x{\sqrt{2x-1}}\,dx=\int_1^3\frac1u\cdot\frac{u^2+1}2\cdot u\,du$ :: 三個部分都換掉。
- $=\frac12\int_1^3(u^2+1)\,du$ :: $\frac1u\cdot u=1$ 約掉。
- $=\frac12\left[\frac{u^3}3+u\right]_1^3$ :: 冪法則。
- $=\frac12\left(9+3-\frac13-1\right)=\frac{16}3$ :: 括號內是 $\frac{32}3$。

== 圖形
<figure data-fig="sub9" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 250" role="img" aria-label="x 從 1 到 5：y = x/√(2x − 1)" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M83.9 199.2L83.9 168.3L85.9 168.3L88.0 168.2L90.1 168.0L92.1 167.9L94.2 167.7L96.3 167.5L98.3 167.2L100.4 167.0L102.5 166.7L104.5 166.4L106.6 166.2L108.7 165.9L110.7 165.6L112.8 165.3L114.9 165.0L116.9 164.7L119.0 164.4L121.1 164.1L123.1 163.8L125.2 163.5L127.3 163.2L129.3 162.9L131.4 162.6L133.5 162.3L135.5 162.0L137.6 161.7L139.7 161.5L141.7 161.2L143.8 160.9L145.9 160.6L147.9 160.3L150.0 160.0L152.1 159.7L154.1 159.4L156.2 159.1L158.3 158.9L160.3 158.6L162.4 158.3L164.5 158.0L166.5 157.7L168.6 157.5L170.7 157.2L172.7 156.9L174.8 156.6L176.9 156.4L178.9 156.1L181.0 155.8L183.1 155.6L185.1 155.3L187.2 155.0L189.3 154.8L191.3 154.5L193.4 154.3L195.5 154.0L197.5 153.7L199.6 153.5L201.7 153.2L203.7 153.0L205.8 152.7L207.9 152.5L209.9 152.2L212.0 152.0L214.1 151.7L216.1 151.5L218.2 151.2L220.3 151.0L222.3 150.8L224.4 150.5L226.5 150.3L228.5 150.0L230.6 149.8L232.7 149.6L234.7 149.3L236.8 149.1L238.9 148.8L240.9 148.6L243.0 148.4L245.1 148.1L247.1 147.9L249.2 147.7L249.2 199.2Z" fill="#dfe7f5"/><path d="M26.0 199.2H274.0M42.5 224.0V26.0" stroke="#77716a" fill="none"/><path d="M68.2 160.1L70.6 164.2L73.1 166.2L75.6 167.3L78.0 167.9L80.5 168.2L83.0 168.3L85.4 168.3L87.9 168.2L90.4 168.0L92.9 167.8L95.3 167.6L97.8 167.3L100.3 167.0L102.7 166.7L105.2 166.3L107.7 166.0L110.1 165.7L112.6 165.3L115.1 165.0L117.6 164.6L120.0 164.3L122.5 163.9L125.0 163.6L127.4 163.2L129.9 162.8L132.4 162.5L134.8 162.1L137.3 161.8L139.8 161.4L142.2 161.1L144.7 160.7L147.2 160.4L149.7 160.0L152.1 159.7L154.6 159.4L157.1 159.0L159.5 158.7L162.0 158.4L164.5 158.0L166.9 157.7L169.4 157.4L171.9 157.0L174.4 156.7L176.8 156.4L179.3 156.1L181.8 155.7L184.2 155.4L186.7 155.1L189.2 154.8L191.6 154.5L194.1 154.2L196.6 153.9L199.1 153.6L201.5 153.3L204.0 152.9L206.5 152.6L208.9 152.3L211.4 152.1L213.9 151.8L216.3 151.5L218.8 151.2L221.3 150.9L223.7 150.6L226.2 150.3L228.7 150.0L231.2 149.7L233.6 149.4L236.1 149.2L238.6 148.9L241.0 148.6L243.5 148.3L246.0 148.0L248.4 147.8L250.9 147.5L253.4 147.2L255.9 147.0L258.3 146.7L260.8 146.4L263.3 146.1L265.7 145.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M83.9 199.2v4" stroke="#77716a"/><text x="84" y="216" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M249.2 199.2v4" stroke="#77716a"/><text x="249" y="216" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="37" y="172" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="37" y="49" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="167" y="182" font-size="16" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">16/3</text><text x="288" y="193" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="50" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">x 從 1 到 5：y = x/√(2x − 1)</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 250" role="img" aria-label="u 從 1 到 3：y = (u² + 1)/2" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M83.9 199.2L83.9 168.3L84.9 167.5L85.9 166.7L87.0 165.9L88.0 165.1L89.0 164.2L90.1 163.3L91.1 162.4L92.1 161.5L93.2 160.6L94.2 159.6L95.2 158.6L96.3 157.6L97.3 156.6L98.3 155.6L99.4 154.5L100.4 153.5L101.4 152.4L102.5 151.3L103.5 150.1L104.5 149.0L105.6 147.8L106.6 146.6L107.6 145.4L108.7 144.2L109.7 142.9L110.7 141.7L111.8 140.4L112.8 139.1L113.8 137.8L114.9 136.4L115.9 135.0L116.9 133.7L118.0 132.3L119.0 130.8L120.0 129.4L121.1 127.9L122.1 126.5L123.1 125.0L124.2 123.4L125.2 121.9L126.2 120.3L127.3 118.8L128.3 117.2L129.3 115.6L130.4 113.9L131.4 112.3L132.4 110.6L133.5 108.9L134.5 107.2L135.5 105.5L136.6 103.7L137.6 102.0L138.6 100.2L139.7 98.4L140.7 96.5L141.7 94.7L142.8 92.8L143.8 90.9L144.8 89.0L145.9 87.1L146.9 85.2L147.9 83.2L149.0 81.2L150.0 79.2L151.0 77.2L152.1 75.2L153.1 73.1L154.1 71.0L155.2 68.9L156.2 66.8L157.2 64.7L158.3 62.5L159.3 60.3L160.3 58.1L161.4 55.9L162.4 53.7L163.4 51.4L164.5 49.2L165.5 46.9L166.5 44.6L166.5 199.2Z" fill="#dcefe5"/><path d="M26.0 199.2H274.0M42.5 224.0V26.0" stroke="#77716a" fill="none"/><path d="M42.5 183.8L44.2 183.8L45.8 183.7L47.4 183.6L49.0 183.4L50.7 183.2L52.3 182.9L53.9 182.6L55.6 182.2L57.2 181.8L58.8 181.4L60.4 180.9L62.1 180.3L63.7 179.7L65.3 179.1L66.9 178.4L68.6 177.6L70.2 176.9L71.8 176.0L73.5 175.1L75.1 174.2L76.7 173.2L78.3 172.2L80.0 171.1L81.6 170.0L83.2 168.8L84.8 167.6L86.5 166.3L88.1 165.0L89.7 163.6L91.4 162.2L93.0 160.7L94.6 159.2L96.2 157.7L97.9 156.1L99.5 154.4L101.1 152.7L102.8 150.9L104.4 149.2L106.0 147.3L107.6 145.4L109.3 143.5L110.9 141.5L112.5 139.4L114.1 137.4L115.8 135.2L117.4 133.0L119.0 130.8L120.7 128.5L122.3 126.2L123.9 123.8L125.5 121.4L127.2 118.9L128.8 116.4L130.4 113.8L132.0 111.2L133.7 108.6L135.3 105.9L136.9 103.1L138.6 100.3L140.2 97.4L141.8 94.5L143.4 91.6L145.1 88.6L146.7 85.5L148.3 82.5L149.9 79.3L151.6 76.1L153.2 72.9L154.8 69.6L156.5 66.3L158.1 62.9L159.7 59.5L161.3 56.0L163.0 52.5L164.6 48.9L166.2 45.3L167.9 41.6L169.5 37.9L171.1 34.1L172.7 30.3" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M83.9 199.2v4" stroke="#77716a"/><text x="84" y="216" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M166.5 199.2v4" stroke="#77716a"/><text x="167" y="216" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="37" y="172" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="37" y="49" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="133" y="172" font-size="16" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">16/3</text><text x="288" y="193" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">u</text><text x="50" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">u 從 1 到 3：y = (u² + 1)/2</div></div></div></figure>

左邊寬 $4$，高約 $1$ 到 $1.7$。右邊寬 $2$，高 $1$ 到 $5$。形狀完全不同，面積都是 $\frac{16}3\approx5.33$。

== 驗算與錯法
**換一個 u。** 令 $u=2x-1$，$dx=\frac{du}2$，$u$ 從 $1$ 到 $9$：
$$\frac14\int_1^9\left(u^{1/2}+u^{-1/2}\right)du=\frac14\left[\frac23u^{3/2}+2u^{1/2}\right]_1^9=\frac14\left(24-\frac83\right)=\frac{16}3$$

**常見錯法。** 從 $u=\sqrt{2x-1}$ 直接寫 $dx=du$。先平方再微分，$dx=u\,du$，少了這個 $u$ 就約不掉分母。
:::

### 偶函數與奇函數

區間左右對稱時，先看函數的對稱性，有時一步就寫出答案。

- **偶函數**（even）：$f(-x)=f(x)$，圖形對 $y$ 軸對稱。例如 $x^2$、$\cos x$、$|x|$。
- **奇函數**（odd）：$f(-x)=-f(x)$，圖形對原點對稱。例如 $x$、$x^3$、$\sin x$、$\tan x$。

:::theorem 4.15（偶函數和奇函數的積分 Integration of even and odd functions）
設 $f$ 在 $[-a,a]$ 可積。
1. 若 $f$ 是偶函數，則 $\int_{-a}^af(x)\,dx=2\int_0^af(x)\,dx$。
2. 若 $f$ 是奇函數，則 $\int_{-a}^af(x)\,dx=0$。
:::

:::proof 把左半邊翻到右邊（$f$ 連續的情形）
在左半邊令 $u=-x$，$du=-dx$。$x=-a$ 時 $u=a$，$x=0$ 時 $u=0$：
$$\int_{-a}^0f(x)\,dx=-\int_a^0f(-u)\,du=\int_0^af(-u)\,du$$
偶函數 $f(-u)=f(u)$，左半等於右半，總和是兩倍。奇函數 $f(-u)=-f(u)$，左半是右半的負值，總和是 $0$。
:::

判斷乘積：偶乘偶是偶，奇乘奇是偶，奇乘偶是**奇**。例如 $x^3\sin^2x$ 是奇乘偶，所以是奇函數。

:::widget integration_parity 左半邊和右半邊
藍色是正的面積，紅色是負的。改變 $a$，看左右兩塊怎麼抵消或加倍。

1. 圖上的奇函數都連續，不管 $a$ 多大，總和都是 $0$。
2. 選 $x^2+x$。它不奇也不偶，但是可以拆成偶的 $x^2$ 加奇的 $x$，只有 $x^2$ 留下來。
3. 把左端改成不對稱，奇函數的總和一般就不再是 $0$。
:::

:::example ch4/4.5/10 奇函數的積分
計算 $\int_{-\pi/2}^{\pi/2}(\sin^3x\cos x+\sin x\cos x)\,dx$。

== 步驟
- 區間 $\left[-\frac\pi2,\frac\pi2\right]$ 對稱於 $0$ :: 看到對稱區間，先檢查奇偶。
- $f(-x)=\sin^3(-x)\cos(-x)+\sin(-x)\cos(-x)$ :: 把每個 $x$ 換成 $-x$。
- $=-\sin^3x\cos x-\sin x\cos x$ :: $\sin(-x)=-\sin x$，三次方仍是負的；$\cos(-x)=\cos x$。
- $=-f(x)$ :: 所以 $f$ 是奇函數，而且連續。
- $\int_{-\pi/2}^{\pi/2}f(x)\,dx=0$ :: 定理 4.15 第 2 條。

== 圖形
<figure data-fig="odd" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:440px;text-align:center"><svg viewBox="0 0 380 250" role="img" aria-label="兩塊面積都是 3/4，一正一負" style="width:100%;max-width:420px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M46.9 125.0L46.9 125.0L48.7 128.9L50.5 132.8L52.2 136.6L54.0 140.4L55.8 144.2L57.6 148.0L59.4 151.6L61.2 155.2L63.0 158.7L64.8 162.2L66.6 165.5L68.4 168.7L70.1 171.8L71.9 174.8L73.7 177.7L75.5 180.4L77.3 183.0L79.1 185.4L80.9 187.7L82.7 189.9L84.5 191.9L86.2 193.7L88.0 195.3L89.8 196.8L91.6 198.2L93.4 199.3L95.2 200.3L97.0 201.2L98.8 201.8L100.6 202.3L102.3 202.7L104.1 202.9L105.9 202.9L107.7 202.8L109.5 202.6L111.3 202.2L113.1 201.6L114.9 201.0L116.7 200.2L118.4 199.2L120.2 198.2L122.0 197.1L123.8 195.8L125.6 194.5L127.4 193.1L129.2 191.6L131.0 190.0L132.8 188.3L134.5 186.6L136.3 184.8L138.1 183.0L139.9 181.1L141.7 179.2L143.5 177.3L145.3 175.3L147.1 173.3L148.9 171.3L150.6 169.2L152.4 167.2L154.2 165.1L156.0 163.1L157.8 161.0L159.6 158.9L161.4 156.9L163.2 154.8L165.0 152.8L166.7 150.7L168.5 148.7L170.3 146.7L172.1 144.7L173.9 142.7L175.7 140.7L177.5 138.7L179.3 136.7L181.1 134.7L182.8 132.8L184.6 130.8L186.4 128.9L188.2 126.9L190.0 125.0L190.0 125.0Z" fill="#f7d9d3"/><path d="M190.0 125.0L190.0 125.0L191.8 123.1L193.6 121.1L195.4 119.2L197.2 117.2L198.9 115.3L200.7 113.3L202.5 111.3L204.3 109.3L206.1 107.3L207.9 105.3L209.7 103.3L211.5 101.3L213.3 99.3L215.0 97.2L216.8 95.2L218.6 93.1L220.4 91.1L222.2 89.0L224.0 86.9L225.8 84.9L227.6 82.8L229.4 80.8L231.1 78.7L232.9 76.7L234.7 74.7L236.5 72.7L238.3 70.8L240.1 68.9L241.9 67.0L243.7 65.2L245.5 63.4L247.2 61.7L249.0 60.0L250.8 58.4L252.6 56.9L254.4 55.5L256.2 54.2L258.0 52.9L259.8 51.8L261.6 50.8L263.3 49.8L265.1 49.0L266.9 48.4L268.7 47.8L270.5 47.4L272.3 47.2L274.1 47.1L275.9 47.1L277.7 47.3L279.4 47.7L281.2 48.2L283.0 48.8L284.8 49.7L286.6 50.7L288.4 51.8L290.2 53.2L292.0 54.7L293.8 56.3L295.5 58.1L297.3 60.1L299.1 62.3L300.9 64.6L302.7 67.0L304.5 69.6L306.3 72.3L308.1 75.2L309.9 78.2L311.6 81.3L313.4 84.5L315.2 87.8L317.0 91.3L318.8 94.8L320.6 98.4L322.4 102.0L324.2 105.8L326.0 109.6L327.8 113.4L329.5 117.2L331.3 121.1L333.1 125.0L333.1 125.0Z" fill="#dfe7f5"/><path d="M26.0 125.0H354.0M190.0 224.0V26.0" stroke="#77716a" fill="none"/><path d="M46.9 125.0L50.5 132.8L54.0 140.4L57.6 148.0L61.2 155.2L64.8 162.2L68.4 168.7L71.9 174.8L75.5 180.4L79.1 185.4L82.7 189.9L86.2 193.7L89.8 196.8L93.4 199.3L97.0 201.2L100.6 202.3L104.1 202.9L107.7 202.8L111.3 202.2L114.9 201.0L118.4 199.2L122.0 197.1L125.6 194.5L129.2 191.6L132.8 188.3L136.3 184.8L139.9 181.1L143.5 177.3L147.1 173.3L150.6 169.2L154.2 165.1L157.8 161.0L161.4 156.9L165.0 152.8L168.5 148.7L172.1 144.7L175.7 140.7L179.3 136.7L182.8 132.8L186.4 128.9L190.0 125.0L193.6 121.1L197.2 117.2L200.7 113.3L204.3 109.3L207.9 105.3L211.5 101.3L215.0 97.2L218.6 93.1L222.2 89.0L225.8 84.9L229.4 80.8L232.9 76.7L236.5 72.7L240.1 68.9L243.7 65.2L247.2 61.7L250.8 58.4L254.4 55.5L258.0 52.9L261.6 50.8L265.1 49.0L268.7 47.8L272.3 47.2L275.9 47.1L279.4 47.7L283.0 48.8L286.6 50.7L290.2 53.2L293.8 56.3L297.3 60.1L300.9 64.6L304.5 69.6L308.1 75.2L311.6 81.3L315.2 87.8L318.8 94.8L322.4 102.0L326.0 109.6L329.5 117.2L333.1 125.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M333.1 125.0v4" stroke="#77716a"/><text x="333" y="142" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/2</text><path d="M46.9 125.0v4" stroke="#77716a"/><text x="47" y="142" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−π/2</text><text x="277" y="97" font-size="15" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">+3/4</text><text x="103" y="157" font-size="15" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−3/4</text><text x="368" y="119" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="197" y="28" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">兩塊面積都是 3/4，一正一負</div></div></div></figure>

右邊的面積是 $\int_0^1(u^3+u)\,du=\frac34$（令 $u=\sin x$），左邊是 $-\frac34$。兩塊面積相同，一塊在軸上，一塊在軸下。

== 驗算與錯法
**驗算。** 直接代換：令 $u=\sin x$，$du=\cos x\,dx$，上下限變成 $-1$ 到 $1$：
$$\int_{-1}^1(u^3+u)\,du=\left[\frac{u^4}4+\frac{u^2}2\right]_{-1}^1=\frac34-\frac34=0$$

**常見錯法。** 只看到奇函數就寫 $0$，沒看區間。$\int_0^{\pi/2}f(x)\,dx=\frac34$，不是 $0$。要寫明「奇函數」**和**「對稱區間」兩個條件，考試才有分。
:::

:::quiz 4.5 觀念
哪一個積分可以直接令 $u=x^3+1$ 做完？
- [ ] $\int x\sqrt{x^3+1}\,dx$ :: $du=3x^2\,dx$，只有 $x$，差的是變數，不能用常數補。
- [ ] $\int\sqrt{x^3+1}\,dx$ :: 完全沒有 $x^2$ 可以湊 $du$。
- [x] $\int x^2\sqrt{x^3+1}\,dx$ :: 對。$x^2\,dx=\frac{du}3$，只差常數倍，答案 $\frac29(x^3+1)^{3/2}+C$。
- [ ] $\int x^3\sqrt{x^3+1}\,dx$ :: 用掉 $x^2$ 後還剩一個 $x$，換成 $u$ 會出現立方根，做不下去。
:::

:::quiz 4.5 計算
令 $u=x^2$，$\int_0^3x\cos(x^2)\,dx$ 變成？
- [ ] $\frac12\int_0^3\cos u\,du$ :: 上限要換：$x=3$ 時 $u=9$。
- [x] $\frac12\int_0^9\cos u\,du$ :: 對。$x\,dx=\frac{du}2$，上下限 $0$ 和 $9$。
- [ ] $\int_0^9\cos u\,du$ :: 漏了 $\frac12$，因為 $du=2x\,dx$。
- [ ] $\int_0^9u\cos u\,du$ :: $x$ 已經和 $dx$ 一起變成 $\frac{du}2$，不能再留下來。
:::

:::quiz 4.5 計算
$\int_{-2}^2(x^5-3x^2+x)\,dx=$？
- [ ] $0$ :: $-3x^2$ 是偶函數，不會抵消。整個函數不是奇函數。
- [ ] $-8$ :: 這是 $\int_0^2(-3x^2)\,dx$。偶函數要乘 $2$。
- [ ] $16$ :: 正負號反了。$-3x^2\le0$，積分是負的。
- [x] $-16$ :: 對。$x^5$ 和 $x$ 是奇的，積分為 $0$；$2\int_0^2(-3x^2)\,dx=-16$。
:::

:::quiz 4.5 計算
$\int(3x+2)^5\,dx=$？
- [ ] $\frac{(3x+2)^6}6+C$ :: 漏了 $dx=\frac{du}3$。微分會多出 $3$ 倍。
- [ ] $\frac{(3x+2)^6}2+C$ :: 乘了 $3$，應該除以 $3$。
- [x] $\frac{(3x+2)^6}{18}+C$ :: 對。$\frac13\cdot\frac{u^6}6$。
- [ ] $15(3x+2)^4+C$ :: 這是微分的結果。
:::

## 考古題練習 {#exams}

先看題型，自己寫完再打開解答。這裡只收用第 1 到 4 章就能做的題目；需要 $\ln x$、$e^x$、反三角函數或羅必達法則的，放在第 5 章。

### 不定積分

:::exam c1-2024-q1-8a 三角恆等式先改寫
題目省略了括號，意思是 $\int(3+\cot^2t)\,dt$。

== 步驟
- $1+\cot^2t=\csc^2t\ \Rightarrow\ \cot^2t=\csc^2t-1$ :: 表上沒有 $\cot^2t$，但有 $\csc^2t$。用恆等式換過去。
- $3+\cot^2t=2+\csc^2t$ :: $3-1=2$。
- $\int(2+\csc^2t)\,dt=2t-\cot t+C$ :: $\csc^2t$ 的反導函數是 $-\cot t$。

== 驗算與錯法
**驗算。** $\frac{d}{dt}[2t-\cot t]=2+\csc^2t=3+\cot^2t$。

**常見錯法。** 把 $\cot^2t$ 積成 $\frac{\cot^3t}3$。內層 $\cot t$ 的導數 $-\csc^2t$ 不在場，冪法則不能用。
:::

:::exam c1-2024-mid-10a 根號改次方

== 步驟
- $\frac3{\sqrt[3]x}=3x^{-1/3}$ :: 立方根是 $\frac13$ 次方，在分母是負的。
- $\int\left(3x^{-1/3}+x^2+2\right)dx$ $=3\cdot\frac{x^{2/3}}{2/3}+\frac{x^3}3+2x+C$ :: 逐項積分，$-\frac13+1=\frac23$。
- $=\frac92x^{2/3}+\frac13x^3+2x+C$ :: $3\cdot\frac32=\frac92$。

== 驗算與錯法
**驗算。** $\frac92\cdot\frac23x^{-1/3}+x^2+2=3x^{-1/3}+x^2+2$。

**常見錯法。** $3\div\frac23$ 算成 $2$。除以分數是乘倒數，$3\cdot\frac32=\frac92$。
:::

:::exam c1-2023-mid-7a 逐項套公式

== 步驟
- $\frac6{x^3}=6x^{-3}$ :: 改寫成次方。
- $\int3x\,dx=\frac32x^2$ :: 冪法則，$C$ 最後一起寫。
- $\int-6x^{-3}\,dx=-6\cdot\frac{x^{-2}}{-2}=\frac3{x^2}$ :: 負負得正。
- $\int5\sec x\tan x\,dx=5\sec x$ :: 基本公式。
- 答案：$\frac32x^2+\frac3{x^2}+5\sec x+C$ :: 三項相加，補一個 $C$。

== 驗算與錯法
**驗算。** $3x+3(-2)x^{-3}+5\sec x\tan x=3x-\frac6{x^3}+5\sec x\tan x$。

**常見錯法。** 第二項寫成 $-\frac3{x^2}$。次方是負的，除以 $-2$ 會變號。
:::

### 用幾何算定積分

:::exam c1-2025-q2-2c 絕對值函數的三角形

== 步驟
- $0\le x\le5$ 時 $x-5\le0$，所以 $|x-5|=5-x$ :: 先看區間，絕對值在這裡只有一種情形。
- $5-|x-5|=5-(5-x)=x$ :: 化簡後就是直線 $y=x$。
- $\int_0^5x\,dx=\frac12\cdot5\cdot5=\frac{25}2$ :: 底 $5$、高 $5$ 的直角三角形。

== 驗算與錯法
**驗算。** 用基本定理：$\left[\frac{x^2}2\right]_0^5=\frac{25}2$。

**常見錯法。** 寫 $|x-5|=x-5$，得到 $\int_0^5(10-x)\,dx=\frac{75}2$。代 $x=0$ 檢查：$|0-5|=5$，不是 $-5$。
:::

:::exam c1-2025-final-2c 四分之一圓

== 步驟
- $y=\sqrt{9-x^2}\Rightarrow x^2+y^2=9,\ y\ge0$ :: 半徑 $3$ 的上半圓。
- $-3\le x\le0$ 是左半邊 :: 上半圓的左半，也就是四分之一圓。
- $\int_{-3}^0\sqrt{9-x^2}\,dx=\frac14\pi\cdot3^2=\frac{9\pi}4$ :: 圓面積的四分之一。

== 驗算與錯法
**驗算。** 函數是偶函數，$\int_{-3}^3=2\int_{-3}^0$，而半圓面積是 $\frac{9\pi}2$，一半是 $\frac{9\pi}4\approx7.07$。它小於 $3\times3=9$，合理。

**常見錯法。** 寫成半圓 $\frac{9\pi}2$，沒有看上下限只到 $0$。或者認為 $x$ 是負的所以積分是負的。函數值是正的，而且下限小於上限，積分是正的。
:::

### 把和的極限認成定積分

:::exam c1-2024-q1-8c 可以直接算，也可以用黎曼和

== 步驟
- $\frac{2(1+2+\cdots+n)}{n^2}=\frac2n\sum_{i=1}^n\frac in$ :: 一個 $\frac1n$ 當 $\Delta x$，另一個放進和裡面，配成 $\frac in$。
- $\lim_{n\to\infty}2\cdot\frac1n\sum_{i=1}^n\frac in=2\int_0^1x\,dx$ :: $\frac1n\to dx$，$\frac in\to x$，$\frac in$ 從 $\frac1n$ 走到 $1$，所以是 $0$ 到 $1$。
- $=2\cdot\frac12=1$ :: 三角形面積 $\frac12$。

== 驗算與錯法
**驗算。** 用和公式：$\frac2{n^2}\cdot\frac{n(n+1)}2=\frac{n+1}n\to1$，相同。

**常見錯法。** 說 $\frac1{n^2},\frac2{n^2},\dots$ 每一項都趨近 $0$，所以極限是 $0$。項數也在增加。
:::

:::exam c1-2024-mid-10b 認出圓

== 步驟
- 第 $k$ 項：$\sqrt{\frac{n^2-k^2}{n^2}}=\sqrt{1-\left(\frac kn\right)^2}$ :: 分子分母同除以 $n^2$，湊出 $\frac kn$。
- 原式 $=\lim_{n\to\infty}\sum_{k=1}^n\frac1n\sqrt{1-\left(\frac kn\right)^2}$ :: 前面的 $\frac1n$ 就是 $\Delta x$。
- $=\int_0^1\sqrt{1-x^2}\,dx$ :: $\frac kn\to x$，從 $0$ 到 $1$。函數連續，所以可積。
- $=\frac\pi4$ :: 半徑 $1$ 的四分之一圓。

== 驗算與錯法
**驗算。** $n=4$：$\frac14(0.968+0.866+0.661+0)=0.624$。函數遞減，右端點會低估，$0.624\lt0.785$，而且 $n$ 越大越靠近。

**常見錯法。** 看不出圓，想找 $\sqrt{1-x^2}$ 的反導函數。看到「$1$ 減平方再開根號」，先畫圖。
:::

:::exam c1-2023-mid-7c 加到 2n

== 步驟
- 和的第 $i$ 項是 $i^4$，$i$ 從 $1$ 到 $2n$ :: 最後一項是 $(2n)^4$，共 $2n$ 項。
- $\frac{2^5}{n^5}\sum_{i=1}^{2n}i^4=2^5\cdot\frac1n\sum_{i=1}^{2n}\left(\frac in\right)^4$ :: $n^5=n\cdot n^4$。一個 $n$ 給 $\Delta x$，四個給 $\left(\frac in\right)^4$。
- $\frac in$ 從 $\frac1n$ 走到 $\frac{2n}n=2$ :: 所以區間是 $[0,2]$，每段寬 $\frac1n$，共 $2n$ 段。
- 極限 $=2^5\int_0^2x^4\,dx=32\left[\frac{x^5}5\right]_0^2$ :: 換成定積分，用基本定理。
- $=32\cdot\frac{32}5=\frac{1024}5$ :: 也就是 $\frac{2^{10}}5=204.8$。

== 驗算與錯法
**換一種切法。** 令 $\Delta x=\frac{4}{2n}=\frac2n$，$c_i=\frac{2i}n$ 從 $0$ 到 $4$。原式是 $\sum\left(\frac{2i}n\right)^4\frac2n$，因為 $2^4\cdot2=2^5$。所以等於 $\int_0^4x^4\,dx=\frac{4^5}5=\frac{1024}5$，相同。

**常見錯法。** 上限寫成 $1$，得到 $\frac{32}5$。和加到 $2n$，不是 $n$。
:::

:::exam c1-2023-q1-7c 提出藏起來的 1/n

== 步驟
- 第 $i$ 項：$\frac1{\sqrt n}\cdot\frac1{\sqrt{n+i}}$ :: $i$ 從 $1$ 到 $n$。
- $\sqrt{n+i}=\sqrt n\sqrt{1+\frac in}$ :: 根號裡提出 $n$，湊出 $\frac in$。
- 第 $i$ 項 $=\frac1n\cdot\frac1{\sqrt{1+\frac in}}$ :: $\sqrt n\cdot\sqrt n=n$，$\Delta x$ 出現了。
- 極限 $=\int_0^1\frac1{\sqrt{1+x}}\,dx$ :: $\frac in\to x$，從 $0$ 到 $1$。
- $=\int_1^2u^{-1/2}\,du=\left[2\sqrt u\right]_1^2$ :: 令 $u=1+x$，$du=dx$，上下限變成 $1$ 和 $2$。
- $=2\sqrt2-2$ :: 約 $0.828$。

== 驗算與錯法
**驗算。** $n=2$：$\frac1{\sqrt2}\left(\frac1{\sqrt3}+\frac1{\sqrt4}\right)=0.7071\times1.0774\approx0.762$。函數遞減，右端點低估，往 $0.828$ 靠近，合理。

**常見錯法。** 換了 $u=1+x$，上下限還寫 $0$ 到 $1$，得到 $2$。
:::

### 微積分基本定理

:::exam c1-2025-final-5b 展開後都是基本公式

== 步驟
- $\sec x(\tan x-\sec x)=\sec x\tan x-\sec^2x$ :: 乘開。兩項都在表上。
- $\int_{\pi/6}^{\pi/3}(\sec x\tan x-\sec^2x)\,dx=\left[\sec x-\tan x\right]_{\pi/6}^{\pi/3}$ :: 在 $\left[\frac\pi6,\frac\pi3\right]$ 上 $\cos x\ne0$，函數連續。
- $x=\frac\pi3$：$2-\sqrt3$ :: $\sec\frac\pi3=2$，$\tan\frac\pi3=\sqrt3$。
- $x=\frac\pi6$：$\frac2{\sqrt3}-\frac1{\sqrt3}=\frac1{\sqrt3}$ :: $\sec\frac\pi6=\frac2{\sqrt3}$，$\tan\frac\pi6=\frac1{\sqrt3}$。
- 答案：$2-\sqrt3-\frac1{\sqrt3}=2-\frac4{\sqrt3}$ :: 約 $-0.309$。兩種寫法相等，因為 $\sqrt3=\frac3{\sqrt3}$。

== 驗算與錯法
**驗算。** $\tan x\lt\sec x$，被積函數是負的，答案也是負的。中點 $\frac\pi4$ 的值是 $\sqrt2(1-\sqrt2)\approx-0.586$，乘寬 $0.524$ 約 $-0.307$，相近。

**常見錯法。** 把 $\sec x$ 和括號分開積分再相乘。先展開。
:::

:::exam c1-2024-final-2 只需要端點的值

== 步驟
- $f'$ 連續，$f$ 是 $f'$ 的反導函數 :: 基本定理的條件成立。
- $\int_1^2f'(x)\,dx=f(2)-f(1)=-2-1=-3$ :: 變化率的積分等於總量的頭尾差。
- $f''$ 連續，$f'$ 是 $f''$ 的反導函數 :: 再用一次，這次「總量」是 $f'$。
- $\int_1^2f''(x)\,dx=f'(2)-f'(1)=-4-3=-7$ :: 代入題目給的值。

== 驗算與錯法
**驗算。** 對照次數：積分一次，撇號少一個。$f''$ 積成 $f'$，所以要代 $f'$ 的值。$f''(1)$、$f''(2)$ 沒有用到，是用來干擾的。

**常見錯法。** 第一個寫成 $f'(2)-f'(1)=-7$。那是 $\int f''$ 的答案。
:::

:::exam c1-2023-mid-8 上下限都有 x

== 步驟
- $f(t)=\sqrt{1+t^2}$ 處處連續 :: 可以用第二基本定理。
- $\int_x^{x^2}f(t)\,dt=\int_x^1f(t)\,dt+\int_1^{x^2}f(t)\,dt$ :: 在常數 $1$ 切開。選別的常數也可以。
- $=-\int_1^xf(t)\,dt+\int_1^{x^2}f(t)\,dt=-F(x)+F(x^2)$ :: 第一個對調上下限變號。$F$ 是提示給的函數。
- $\frac{d}{dx}[F(x)]=\sqrt{1+x^2}$ :: 第二基本定理。
- $\frac{d}{dx}[F(x^2)]=\sqrt{1+(x^2)^2}\cdot2x$ :: 連鎖律，內層是 $x^2$。
- 答案：$2x\sqrt{1+x^4}-\sqrt{1+x^2}$ :: 相加。

== 驗算與錯法
**驗算。** 在 $x=1$：公式給 $2\sqrt2-\sqrt2=\sqrt2\approx1.414$。取 $\Delta x=0.01$，積分從 $1.01$ 到 $1.0201$，寬 $0.0101$，中點高約 $1.425$，面積 $0.01439$，除以 $0.01$ 是 $1.439$，相近。

**常見錯法一。** 寫 $\sqrt{1+x^4}-\sqrt{1+x^2}$，漏了 $2x$。

**常見錯法二。** 把 $t=x^2$ 代入時寫成 $\sqrt{1+x^2}$。$(x^2)^2=x^4$。
:::

:::exam c1-2023-q1-8 基本定理加洛爾定理

== 步驟
- 令 $F(x)=\int_0^xf(t)\,dt$ :: 照提示。$f$ 是餘弦的有限和，處處連續。
- $F$ 可微而且 $F'(x)=f(x)$ :: 第二基本定理。所以找 $f$ 的根，就是找 $F'(c)=0$ 的點。
- $\int_0^xk\cos kt\,dt=\left[\sin kt\right]_0^x=\sin kx$ :: 每一項是 $k\cos kt$，$\sin kt$ 的導數剛好是它。
- $F(x)=\sin x+\sin2x+\cdots+\sin nx$ :: $k$ 從 $1$ 加到 $n$。
- $F(0)=0$，$F(\pi)=\sin\pi+\sin2\pi+\cdots+\sin n\pi=0$ :: 整數倍的 $\pi$，正弦都是 $0$。
- $F$ 在 $[0,\pi]$ 連續、在 $(0,\pi)$ 可微、$F(0)=F(\pi)$ :: 洛爾定理（3.2）的三個條件都成立。
- 存在 $c\in(0,\pi)$ 使 $F'(c)=f(c)=0$ :: 所以 $f$ 在 $(0,\pi)$ 至少有一個根。得證。

== 驗算與錯法
**驗算。** 取 $n=1$，$f=\cos x$，根是 $\frac\pi2$，在 $(0,\pi)$ 裡。取 $n=2$，$f=\cos x+2\cos2x$，$f(0)=3\gt0$，$f\!\left(\frac\pi2\right)=-2\lt0$，中間確實有根。

**常見錯法。** 想直接對 $f$ 用中間值定理，但 $f(\pi)=-1+2-3+\cdots$ 的正負隨 $n$ 改變，不能一次處理所有 $n$。
:::

### 代換與對稱

:::exam c1-2025-final-2a 奇函數

== 步驟
- 分母 $2+\cos x\ge1$，所以函數連續 :: 先確認可積。
- $f(-x)=\frac{\sin^3(-x)}{2+\cos(-x)}=\frac{-\sin^3x}{2+\cos x}=-f(x)$ :: 分子奇、分母偶，商是奇函數。
- $[-3,3]$ 對稱，所以 $\int_{-3}^3f(x)\,dx=0$ :: 定理 4.15。

== 驗算與錯法
**驗算。** $f(1)=\frac{0.5958}{2.5403}\approx0.2345$，$f(-1)\approx-0.2345$，正負相消。

**常見錯法。** 只寫「等於 $0$」，沒有寫 $f(-x)=-f(x)$ 和區間對稱。理由就是分數。
:::

:::exam c1-2023-q1-7b 兩項都是奇函數

== 步驟
- $\left[-\frac\pi6,\frac\pi6\right]$ 裡 $\cos t\ne0$，$\tan t$ 連續 :: 確認可積。
- $(-t)^3=-t^3$ :: 第一項是奇函數。
- $(-t)^6\tan(-t)=t^6\cdot(-\tan t)=-t^6\tan t$ :: 偶乘奇是奇函數。
- $\int_{-\pi/6}^{\pi/6}(t^3+t^6\tan t)\,dt=0$ :: 兩個奇函數相加還是奇函數，區間對稱。

== 驗算與錯法
**驗算。** 取 $t=\pm0.5$：$0.125+0.015625\times0.5463\approx0.1335$，另一邊是 $-0.1335$，和是 $0$。

**常見錯法。** 看到六次方就說 $t^6\tan t$ 是偶函數。奇偶要看整個乘積。
:::

:::exam c1-2024-final-4a 內層是 sin x

== 步驟
- 令 $u=\sin x$，$du=\cos x\,dx$ :: 最裡面的函數是 $\sin x$，它的導數 $\cos x$ 就在前面。
- $\int\cos x\,\sin(\sin x)\,dx=\int\sin u\,du$ :: 全部換成 $u$。
- $=-\cos u+C=-\cos(\sin x)+C$ :: 換回 $x$。

== 驗算與錯法
**驗算。** $\frac{d}{dx}[-\cos(\sin x)]=\sin(\sin x)\cdot\cos x$。

**常見錯法。** 把 $\sin(\sin x)$ 當成 $\sin^2x$。前者是合成，後者是平方。
:::

:::exam c1-2023-q1-9 上下限會顛倒

== 步驟
- 令 $u=1-\sqrt x$ :: 大根號裡面是內層。
- $du=-\frac1{2\sqrt x}\,dx\ \Rightarrow\ \frac{dx}{\sqrt x}=-2\,du$ :: 分母的 $\sqrt x$ 剛好配成 $du$。
- $x=\frac14\Rightarrow u=\frac12$；$x=1\Rightarrow u=0$ :: 照順序換，下限是 $\frac12$，上限是 $0$。
- 原式 $=\int_{1/2}^0\sqrt u\,(-2)\,du=2\int_0^{1/2}\sqrt u\,du$ :: 負號用來對調上下限。
- $=2\left[\frac23u^{3/2}\right]_0^{1/2}=\frac43\left(\frac12\right)^{3/2}$ :: 冪法則。
- $=\frac43\cdot\frac{\sqrt2}4=\frac{\sqrt2}3$ :: $\left(\frac12\right)^{3/2}=\frac1{2\sqrt2}=\frac{\sqrt2}4$。

== 驗算與錯法
**驗算。** 被積函數從 $x=\frac14$ 的 $\sqrt2\approx1.414$ 降到 $x=1$ 的 $0$，寬 $0.75$。答案 $0.471$，平均高度約 $0.63$，合理。

**常見錯法。** 保留了 $-2$，又把上下限寫成 $0$ 到 $\frac12$，答案變成負的。負號和對調只能抵消一次。
:::

:::exam c1-2023-mid-9 先拆出奇函數

== 步驟
- 拆成 $\int_{-\pi/4}^{\pi/4}\frac{\sqrt{1+\tan t}}{\cos^2t}\,dt+\int_{-\pi/4}^{\pi/4}t^3\sin^2t\,dt$ :: 兩項性質不同，分開處理。
- $t^3\sin^2t$ 是奇乘偶，奇函數，第二個積分是 $0$ :: 區間對稱，定理 4.15。
- 令 $u=1+\tan t$，$du=\sec^2t\,dt=\frac{dt}{\cos^2t}$ :: 根號裡面是內層，$\frac1{\cos^2t}$ 剛好是它的導數。
- $t=-\frac\pi4\Rightarrow u=0$；$t=\frac\pi4\Rightarrow u=2$ :: $\tan\left(-\frac\pi4\right)=-1$。
- $\int_0^2u^{1/2}\,du=\left[\frac23u^{3/2}\right]_0^2$ :: 冪法則。
- $=\frac23\cdot2\sqrt2=\frac{4\sqrt2}3$ :: $2^{3/2}=2\sqrt2$，約 $1.886$。

== 驗算與錯法
**驗算。** 微分 $\frac23(1+\tan t)^{3/2}$，得 $(1+\tan t)^{1/2}\sec^2t$，就是第一項。在 $t=0$ 的高度是 $1$，寬 $1.571$，$t=\frac\pi4$ 的高度是 $2.83$，答案 $1.886$ 合理。

**常見錯法。** 因為區間對稱，就把整題寫成 $0$。$\sqrt{1+\tan t}$ 不是奇函數。
:::

## 建議習題 {#homework}

課本：Larson《Calculus》。題目請看課本，這裡只列老師指定的題號。不定積分每一題都微分回去檢查；定積分先估計正負和大小再算。

| 節 | 題號 | 主要練習 |
|---|---|---|
| 4.1 | 13, 21, 25, 27, 31, 33, 35 | 改寫、基本積分法則、微分檢查 |
| 4.2 | 11, 13, 15, 25, 27, 47, 49, 51 | 和公式、上下和、用極限求面積 |
| 4.3 | 7, 9, 11, 25, 27, 31, 43 | 用定義求定積分、幾何公式、性質 |
| 4.4 | 13, 17, 27, 31, 37, 43, 47, 53, 71, 83, 114, 117 | 基本定理、平均值、變動上限的微分 |
| 4.5 | 15, 19, 23, 27, 45, 47, 51, 57, 67, 100 | 代換、換上下限、奇偶函數 |

## 速查表 {#cheat}

| 題目長什麼樣 | 先做什麼 |
|---|---|
| $\int$ 裡有根號、分母是單項 | 改寫成次方，逐項積分 |
| 乘積或平方，沒有內層導數 | 展開 |
| 看到 $g(x)$ 和 $g'(x)$（差常數倍） | 令 $u=g(x)$ |
| 有 $\lvert\ \rvert$ 或分段 | 在換公式的地方切開 |
| $\sqrt{r^2-x^2}$ | 畫圓，用面積 |
| 區間 $[-a,a]$ | 先檢查奇偶 |
| $\lim\sum$ | 提出 $\frac1n$，把 $\frac in$ 換成 $x$（$f$ 要可積，例如連續） |
| 對積分微分 | 代上限，乘上限的導數，減去下限的部分（被積函數只含 $t$、不含 $x$） |
| 分母在區間內會是 $0$ | 不能用基本定理 |

| 定理 | 條件 | 結論 |
|---|---|---|
| 反導函數表示法 | $F'=f$ 在一個區間上 | 全部反導函數是 $F+C$ |
| 連續隱含可積 | $f$ 在 $[a,b]$ 連續 | $\int_a^bf\,dx$ 存在 |
| 微積分基本定理 | $f$ 連續，$F'=f$ | $\int_a^bf\,dx=F(b)-F(a)$ |
| 第二基本定理 | $f$ 連續 | $\frac{d}{dx}\int_a^xf(t)\,dt=f(x)$ |
| 積分形式的均值定理 | $f$ 連續 | 有 $c$ 使 $\int_a^bf\,dx=f(c)(b-a)$ |
| 定積分的變數變換 | $g'$ 連續，$f$ 連續 | 上下限變成 $g(a)$、$g(b)$ |
| 奇偶函數 | 區間 $[-a,a]$，$f$ 可積 | 奇的是 $0$，偶的是兩倍 |

:::quiz 綜合
哪一個積分等於 $0$？
- [ ] $\int_{-1}^1x^2\,dx$ :: 偶函數，等於 $2\int_0^1x^2\,dx=\frac23$。
- [ ] $\int_0^\pi\sin x\,dx$ :: 在 $[0,\pi]$ 上 $\sin x\ge0$，積分是 $2$。
- [ ] $\int_{-1}^1\frac1{x^3}\,dx$ :: 看起來是奇函數，但在 $x=0$ 無界，這個積分不存在。
- [x] $\int_{-2}^2x\sqrt{4-x^2}\,dx$ :: 對。連續的奇函數，區間對稱。
:::

:::quiz 綜合
速度 $v(t)=t-2$，$0\le t\le4$。總路程是？
- [ ] $0$ :: 這是位移 $\int_0^4(t-2)\,dt$。先往左再往右，回到起點，但有走路。
- [x] $4$ :: 對。$\int_0^2(2-t)\,dt+\int_2^4(t-2)\,dt=2+2$。
- [ ] $2$ :: 只算了其中一段。
- [ ] $8$ :: $\frac12\cdot2\cdot2=2$ 才是每個三角形的面積，忘了乘 $\frac12$。
:::

:::quiz 綜合
$F(x)=\int_0^x(t^2-4)\,dt$ 在 $x\gt0$ 時，哪裡有極小值？
- [x] $x=2$ :: 對。$F'(x)=x^2-4$，在 $2$ 由負變正。
- [ ] $x=0$ :: 在 $0$，$F'(0)=-4\ne0$，$F$ 正在遞減。
- [ ] $x=2\sqrt3$ :: 這是 $F(x)=0$ 的地方。極小值要找 $F'(x)=0$。
- [ ] 沒有 :: $F'(x)=x^2-4$ 有正有負，在變號的地方有極值。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。公式要能不看就寫出來。

:::cards
- 反導函數 antiderivative :: 導數是 $f$ 的函數 $F$；在區間上彼此只差常數
- 不定積分 indefinite integral :: 所有反導函數 $F(x)+C$，是一族函數
- 初始條件 initial condition :: 給一個點，用來決定 $C$，選出特解
- 冪法則（積分） :: $\int x^n\,dx=\frac{x^{n+1}}{n+1}+C$，$n\ne-1$
- $\int\sin x\,dx$、$\int\cos x\,dx$ :: $-\cos x+C$、$\sin x+C$
- $\int\sec^2x\,dx$、$\int\sec x\tan x\,dx$ :: $\tan x+C$、$\sec x+C$
- $\int\csc^2x\,dx$、$\int\csc x\cot x\,dx$ :: $-\cot x+C$、$-\csc x+C$
- $\sum_{i=1}^ni$、$\sum_{i=1}^ni^2$ :: $\frac{n(n+1)}2$、$\frac{n(n+1)(2n+1)}6$
- $\sum_{i=1}^ni^3$ :: $\frac{n^2(n+1)^2}4$，也是 $\sum i$ 的平方
- 下和與上和 lower / upper sum :: 每段取最小值、最大值；把面積夾在中間
- 黎曼和 Riemann sum :: $\sum f(c_i)\Delta x_i$，分割和取樣點都可以任意
- 分割的範數 $\lVert\Delta\rVert$ :: 最寬一段的寬度；趨近 $0$ 才算切得夠細
- 定積分 definite integral :: 黎曼和的極限，是一個數；代表帶號面積
- 連續與可積 :: 連續一定可積；可積不一定連續
- 帶號面積與總面積 :: $\int_a^bf\,dx$ 與 $\int_a^b\lvert f\rvert\,dx$
- 上下限對調 :: 變號；上下限相同時是 $0$
- 微積分基本定理 FTC :: $\int_a^bf\,dx=F(b)-F(a)$，$f$ 要在 $[a,b]$ 連續
- 微積分第二基本定理 :: $\frac{d}{dx}\int_a^xf(t)\,dt=f(x)$
- 上限是 $g(x)$ 時的導數 :: $f(g(x))\,g'(x)$，不要漏掉 $g'(x)$
- 平均值 average value :: $\frac1{b-a}\int_a^bf(x)\,dx$
- 淨變化定理 Net Change Theorem :: 變化率的積分等於總量的頭尾差
- 代換積分 substitution :: 令 $u=g(x)$，$du=g'(x)\,dx$，$x$ 全部換掉
- 定積分代換要多做什麼？ :: 上下限換成 $g(a)$、$g(b)$，照原順序放
- 可積的偶函數、奇函數在 $[-a,a]$ :: 偶：$2\int_0^af\,dx$；奇：$0$
:::
