**這一頁讀完，你要能做到**

- 看到極限先代入，說出它是七種不定型的哪一種，或者根本不是不定型。
- 把 $0\cdot\infty$、$\infty-\infty$、$1^\infty$、$0^0$、$\infty^0$ 改寫成分式，再用羅必達法則算完。
- 記住每個反三角函數的值落在哪個範圍，會微分它們。
- 看到二次式就配方，對到 $\arcsin$、$\arctan$、$\text{arcsec}$ 三個積分公式中的一個。
- 用 $e^x$ 和 $e^{-x}$ 做出雙曲函數，會微分、積分，也會寫反雙曲函數的對數形式。

**怎麼讀。** 5.6 節是極限的工具，和後面三節互相獨立，可以單獨讀。5.7 節的六條導數公式倒過來讀，就是 5.8 節的積分公式。5.9 節把同一套流程在雙曲函數上再走一次，所以要先把 5.7、5.8 讀熟。

**先檢查先備知識。** 下面五題要能在三分鐘內做完。

:::qa 1. $\lim_{x\to1}\frac{x^2-1}{x-1}$ 是多少？為什麼不能直接代 $x=1$？
$2$。直接代得到 $\frac00$，看不出答案。約分後是 $x+1$，代 $1$ 得 $2$。不熟的話回去讀 1.3 節。
:::
:::qa 2. $\sin\frac\pi6$、$\cos\frac\pi3$、$\tan\frac\pi3$、$\sec\frac\pi3$ 各是多少？
$\frac12$、$\frac12$、$\sqrt3$、$2$。5.7 節要反過來問：正弦值是 $\frac12$ 的角度是多少。這四個值要馬上想得出來。
:::
:::qa 3. $\sin x$ 在所有實數上有反函數嗎？
沒有。$\sin0=\sin\pi=0$，不是一對一。限制在 $-\frac\pi2\le x\le\frac\pi2$ 之後就有。不熟的話回去讀 5.3 節。
:::
:::qa 4. 把 $x^2-4x+7$ 配方。
$(x-2)^2+3$。取一次項係數的一半 $-2$，平方得 $4$，$7-4=3$。5.8 節有一半的題目從這一步開始。
:::
:::qa 5. $\int\frac{2x}{x^2+5}\,dx$ 是多少？
$\ln(x^2+5)+C$。分子剛好是分母的導數。分子如果是 $1$，這個方法就不能用，要等 5.8 節。不熟的話回去讀 5.2 節。
:::

## 不定型與羅必達法則 {#lhopital 5.6}

:::why
馬達的線圈可以看成電阻 $R$ 和電感 $L$ 串聯。$t=0$ 接上固定電壓 $V$，電流是 $i=\frac VR\left(1-e^{-Rt/L}\right)$。如果導線的電阻小到可以忽略，電流會變成什麼？直接代 $R=0$，得到 $\frac00$，公式不說話。用這一節的方法，固定 $t$、讓 $R\to0$，馬上得到 $i=\frac VLt$：電流隨時間等速上升。這正是理想電感該有的樣子。
:::

:::video 5.6
:::

### 代進去得到 $\frac00$，不代表答案是 0 或 1

$\frac00$ 和 $\frac\infty\infty$ 叫**不定型**（indeterminate form）。「不定」的意思是：只看型態，不能保證極限存在；就算存在，也看不出是多少。前面幾章遇到它，我們靠代數改寫：

| 不定型 | 極限 | 代數方法 |
|---|---|---|
| $\frac00$ | $\lim_{x\to-1}\frac{2x^2-2}{x+1}=\lim_{x\to-1}2(x-1)=-4$ | 約掉 $x+1$ |
| $\frac\infty\infty$ | $\lim_{x\to\infty}\frac{3x^2-1}{2x^2+1}=\lim_{x\to\infty}\frac{3-1/x^2}{2+1/x^2}=\frac32$ | 上下同除 $x^2$ |
| $\frac00$ | $\lim_{x\to0}\frac{e^{2x}-1}{e^x-1}=\lim_{x\to0}(e^x+1)=2$ | $e^{2x}-1=(e^x+1)(e^x-1)$，再約分 |

可是把第三題的分母換成 $x$，變成 $\lim_{x\to0}\frac{e^{2x}-1}x$，就沒有東西可以約。拆成 $\frac{e^{2x}}x-\frac1x$，從右邊靠近時是 $\infty-\infty$，也看不出答案。先用數值表猜：

| $x$ | $-1$ | $-0.1$ | $-0.01$ | $-0.001$ | $0.001$ | $0.01$ | $0.1$ | $1$ |
|---|---|---|---|---|---|---|---|---|
| $\frac{e^{2x}-1}x$ | $0.865$ | $1.813$ | $1.980$ | $1.998$ | $2.002$ | $2.020$ | $2.214$ | $6.389$ |

看起來是 $2$。為什麼是 $2$？

:::predict $e^{2x}-1$ 在 $x=0$ 的斜率是多少？$x$ 的斜率呢？和上面的 $2$ 有什麼關係？
$(e^{2x}-1)'=2e^{2x}$，在 $0$ 是 $2$。$x$ 的斜率是 $1$。兩個函數都從 $0$ 出發，走了很短的一段 $h$ 之後，高度大約是 $2h$ 和 $h$，比值就是 $\frac{2h}h=2$。極限等於**斜率的比**。
:::

:::widget inverse_trig_lhop 放大之後，只剩兩條切線
藍線是分子 $f$，金線是分母 $g$，兩條都通過同一個零點。虛線是它們在那一點的切線。把「放大」往右拉：曲線越來越像切線，兩個高度的比 $\frac{f(x)}{g(x)}$ 就靠近斜率的比 $\frac{f'(a)}{g'(a)}$。
:::

### 羅必達法則

要把這個想法寫成證明，需要均值定理（3.2 節）的加強版。

:::theorem 5.16（廣義均值定理 The Extended Mean Value Theorem）
$f$、$g$ 在 $[a,b]$ 連續，在 $(a,b)$ 可微，而且在 $(a,b)$ 內 $g'(x)\ne0$，則存在 $c\in(a,b)$，使得
$$\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$$
:::

取 $g(x)=x$，就回到原來的均值定理。它的重點是分子、分母用**同一個** $c$。如果對 $f$ 和 $g$ 各用一次均值定理，得到的兩個 $c$ 通常不同，沒辦法合成一個分式。

:::proof 造一個兩端等高的函數
先看分母：如果 $g(a)=g(b)$，洛爾定理會給出某個點 $g'=0$，和條件矛盾。所以 $g(b)-g(a)\ne0$。

令 $h(x)=[f(b)-f(a)]\,g(x)-[g(b)-g(a)]\,f(x)$。把 $a$、$b$ 代進去展開，兩個都等於 $f(b)g(a)-f(a)g(b)$，所以 $h(a)=h(b)$。

洛爾定理給出 $c\in(a,b)$，使 $h'(c)=0$：
$$[f(b)-f(a)]\,g'(c)=[g(b)-g(a)]\,f'(c)$$
兩邊除以 $g'(c)$ 和 $g(b)-g(a)$，它們都不是 $0$，就是定理的式子。
:::

:::theorem 5.17（羅必達法則 L'Hôpital's Rule）
$f$、$g$ 在包含 $c$ 的開區間 $(a,b)$ 上可微（$c$ 本身可以除外），而且 $x\ne c$ 時 $g'(x)\ne0$。如果 $x\to c$ 時 $\frac{f(x)}{g(x)}$ 是 $\frac00$ 型，則
$$\lim_{x\to c}\frac{f(x)}{g(x)}=\lim_{x\to c}\frac{f'(x)}{g'(x)}$$
前提是右邊的極限存在，或是 $\infty$、$-\infty$。

$\frac\infty\infty$、$\frac{-\infty}\infty$、$\frac\infty{-\infty}$、$\frac{-\infty}{-\infty}$ 型也適用。單側極限，以及 $x\to\infty$、$x\to-\infty$，也都適用。
:::

:::proof $\frac00$ 型
$f$、$g$ 在 $c$ 的極限都是 $0$，所以規定 $f(c)=g(c)=0$，兩個函數在 $c$ 就連續了。這不影響極限，因為極限不看 $c$ 那一點。

取 $c$ 右邊的 $x$，在 $[c,x]$ 上用廣義均值定理，存在 $z\in(c,x)$：
$$\frac{f(x)}{g(x)}=\frac{f(x)-f(c)}{g(x)-g(c)}=\frac{f'(z)}{g'(z)}$$
$x\to c^+$ 時，$z$ 被夾在中間，也跟著 $\to c^+$，所以左右兩邊的極限相同。左邊同理。$\frac\infty\infty$ 型的證明比較長，這裡不寫。
:::

每一個條件少了會怎樣：

| 條件 | 少了它 |
|---|---|
| 型態是 $\frac00$ 或 $\frac\infty\infty$ | 答案不可靠，通常是錯的，而且不會有任何警訊 |
| 分母的導數在附近不是 $0$ | $\frac{f'}{g'}$ 沒有意義 |
| $\lim\frac{f'}{g'}$ 存在或是無窮大 | 不能下結論。原來的極限可能存在，也可能不存在 |

:::strategy 每次用羅必達法則的四個動作
1. **代入，寫下型態。** 不是 $\frac00$ 或 $\frac\infty\infty$，就不能用。
2. **分子、分母各自微分。** 不是商法則。
3. **先化簡，再代入。**
4. 如果還是 $\frac00$ 或 $\frac\infty\infty$，回到第 1 步。每一輪都要重新確認型態。
:::

:::example ch5/5.6/1 $\frac00$ 型
求 $\lim_{x\to0}\frac{e^{2x}-1}x$。

== 步驟
- 代 $x=0$：分子 $e^0-1=0$，分母 $0$ :: 先確認型態。是 $\frac00$，可以用羅必達法則。
- $\lim_{x\to0}\frac{e^{2x}-1}x=\lim_{x\to0}\frac{(e^{2x}-1)'}{(x)'}$ :: 分子和分母**各自**微分。
- $=\lim_{x\to0}\frac{2e^{2x}}1$ :: $e^{2x}$ 的內層導數是 $2$。
- $=2e^0=2$ :: 現在可以直接代入。右邊的極限存在，所以法則成立。

== 另一種看法
這個極限其實是導數的定義。令 $F(x)=e^{2x}$，$F(0)=1$：
$$\lim_{x\to0}\frac{e^{2x}-1}{x-0}=\lim_{x\to0}\frac{F(x)-F(0)}{x-0}=F'(0)=2$$
分母剛好是 $x$ 的時候，羅必達法則就是在算分子在那一點的斜率。

== 驗算與錯法
**驗算。** $x=0.001$ 得 $2.002$，$x=-0.001$ 得 $1.998$，兩邊夾住 $2$。

**常見錯法。** 用商法則微分整個分式：$\frac{2xe^{2x}-(e^{2x}-1)}{x^2}$。那是 $\frac{e^{2x}-1}x$ 的導數，在問「變化多快」，和「靠近多少」是兩件事。
:::

:::example ch5/5.6/2 $\frac\infty\infty$ 型
求 $\lim_{x\to\infty}\frac{\ln x}x$。

== 步驟
- $x\to\infty$ 時，$\ln x\to\infty$，$x\to\infty$ :: 型態是 $\frac\infty\infty$，可以用。
- $\lim_{x\to\infty}\frac{\ln x}x=\lim_{x\to\infty}\frac{1/x}1$ :: 各自微分，$(\ln x)'=\frac1x$，$(x)'=1$。
- $=\lim_{x\to\infty}\frac1x=0$ :: 分母越來越大，分數趨近 $0$。

== 這個答案的意思
$\ln x$ 和 $x$ 都會跑到無窮大，但是 $x$ 快太多。

| $x$ | $10$ | $100$ | $1000$ | $10^6$ |
|---|---|---|---|---|
| $\ln x$ | $2.303$ | $4.605$ | $6.908$ | $13.816$ |
| $\frac{\ln x}x$ | $0.2303$ | $0.0461$ | $0.00691$ | $0.0000138$ |

水平線 $y=0$ 是 $y=\frac{\ln x}x$ 的水平漸近線。

== 驗算與錯法
**驗算。** 上表的比值一路往 $0$ 走，和答案一致。

**常見錯法。** 認為「無窮大除以無窮大等於 $1$」。兩個都很大，不表示一樣大。
:::

:::example ch5/5.6/3 用兩次羅必達法則
求 $\lim_{x\to-\infty}\frac{x^2}{e^{-x}}$。

== 步驟
- $x\to-\infty$ 時，$x^2\to\infty$，$e^{-x}\to\infty$ :: $-x\to\infty$，所以分母也是無窮大。$\frac\infty\infty$ 型。
- $\lim_{x\to-\infty}\frac{x^2}{e^{-x}}=\lim_{x\to-\infty}\frac{2x}{-e^{-x}}$ :: 各自微分。$(e^{-x})'=-e^{-x}$，負號不能漏。
- 現在 $2x\to-\infty$，$-e^{-x}\to-\infty$ :: 再檢查一次型態：$\frac{-\infty}{-\infty}$，還可以用。
- $=\lim_{x\to-\infty}\frac2{e^{-x}}$ :: 再各自微分：$(2x)'=2$，$(-e^{-x})'=e^{-x}$。
- $=0$ :: 分子固定是 $2$，分母 $\to\infty$。這不是不定型，直接得到答案。

== 為什麼一定會停
每微分一次，$x^2$ 的次方就少 $1$，$e^{-x}$ 卻一點都沒變小。分子是 $x^n$（$n$ 是正整數）時，微分 $n$ 次就變成常數，所以指數函數一定贏。

== 驗算與錯法
**驗算。** $\frac{x^2}{e^{-x}}=x^2e^x$：$x=-5$ 得 $0.168$，$x=-10$ 得 $0.00454$，$x=-20$ 得 $8.2\times10^{-7}$。

**常見錯法。** 看成 $x\to+\infty$。那時 $e^{-x}\to0$，$\frac{x^2}{e^{-x}}\to\infty$，答案完全不同。先看箭頭指向哪裡。
:::

### 其他五種不定型：先改寫成分式

羅必達法則只處理分式。其他型態要先改寫：

:::strategy 七種不定型的處理方式
| 型態 | 第一步 | 例子 |
|---|---|---|
| $\frac00$、$\frac\infty\infty$ | 直接用 | $\frac{\ln x}x$ |
| $0\cdot\infty$ | 把其中一個搬到分母 | $e^{-x}\sqrt x=\frac{\sqrt x}{e^x}$ |
| $\infty-\infty$ | 通分，或提出一個因式 | $\frac1{\ln x}-\frac1{x-1}$ |
| $1^\infty$、$0^0$、$\infty^0$ | 取 $\ln$，指數搬下來變成 $0\cdot\infty$ | $\left(1+\frac1x\right)^x$ |
:::

:::example ch5/5.6/4 $0\cdot\infty$ 型
求 $\lim_{x\to\infty}e^{-x}\sqrt x$。

== 步驟
- $e^{-x}\to0$，$\sqrt x\to\infty$ :: $0\cdot\infty$ 型。一個往 $0$ 拉，一個往無窮大拉，看不出誰贏。
- $e^{-x}\sqrt x=\frac{\sqrt x}{e^x}$ :: $e^{-x}=\frac1{e^x}$，把它搬到分母。現在是 $\frac\infty\infty$ 型。
- $\lim_{x\to\infty}\frac{\sqrt x}{e^x}=\lim_{x\to\infty}\frac{1/(2\sqrt x)}{e^x}$ :: 各自微分。
- $=\lim_{x\to\infty}\frac1{2\sqrt x\,e^x}$ :: 把小分數整理掉。
- $=0$ :: 分母 $\to\infty$。

== 搬誰到分母
如果改搬 $\sqrt x$，寫成 $\frac{e^{-x}}{1/\sqrt x}$，是 $\frac00$ 型，也合法。各自微分之後是
$$\frac{-e^{-x}}{-\frac12x^{-3/2}}=2x^{3/2}e^{-x}$$
$x$ 的次方從 $\frac12$ 變成 $\frac32$，越算越複雜。遇到這種情形，就回頭改搬另一個。原則是：**讓微分之後變簡單的那個留在分子**。

== 驗算與錯法
**驗算。** $x=1,5,10,20$ 時，$e^{-x}\sqrt x$ 是 $0.368$、$0.0151$、$0.000144$、$9.2\times10^{-9}$。

**常見錯法。** 對乘積 $e^{-x}\cdot\sqrt x$ 直接「各自微分」成 $-e^{-x}\cdot\frac1{2\sqrt x}$。法則只對分式有效。
:::

:::example ch5/5.6/5 $1^\infty$ 型：$e$ 的極限
求 $\lim_{x\to\infty}\left(1+\frac1x\right)^x$。

== 步驟
- 底數 $1+\frac1x\to1$，指數 $x\to\infty$ :: $1^\infty$ 型。底數和指數都在動，先取對數。
- 令 $y=\left(1+\frac1x\right)^x$，則 $\ln y=x\ln\left(1+\frac1x\right)$ :: 對數性質：指數搬下來。現在是 $\infty\cdot0$ 型。
- $\ln y=\frac{\ln(1+1/x)}{1/x}$ :: 把 $x$ 搬到分母，寫成 $\frac1x$。變成 $\frac00$ 型。
- 分子的導數是 $\frac1{1+1/x}\cdot\left(-\frac1{x^2}\right)$ :: $\frac{u'}u$，$u=1+\frac1x$。
- 分母的導數是 $-\frac1{x^2}$ :: 冪次 $-1$ 的微分。
- $\lim_{x\to\infty}\ln y=\lim_{x\to\infty}\frac1{1+1/x}=1$ :: 兩個 $-\frac1{x^2}$ 約掉，再讓 $\frac1x\to0$。
- $\lim_{x\to\infty}y=\lim_{x\to\infty}e^{\ln y}=e^1=e$ :: 還原。$e^x$ 是連續函數，極限可以搬進指數。

== 圖形
$x\gt0$ 時，$y=\left(1+\frac1x\right)^x$ 的圖形從 $1$ 附近開始遞增，貼近水平線 $y=e\approx2.718$，但是不會碰到。

這就是 5.5 節的定理 5.15。連續複利用的也是這個極限。

== 驗算與錯法
**驗算。** $x=10,100,1000,10^6$ 時，得 $2.5937$、$2.7048$、$2.7169$、$2.71828$。

**常見錯法一。** 「$1$ 的任何次方都是 $1$」，所以答案是 $1$。底數不是 $1$，只是靠近 $1$，次方又一直變大。

**常見錯法二。** 算出 $\lim\ln y=1$ 就把 $1$ 當成答案。那是 $\ln y$ 的極限，還要還原成 $e^1$。
:::

:::example ch5/5.6/6 $0^0$ 型
求 $\lim_{x\to0^+}(\sin x)^x$。

== 步驟
- 底數 $\sin x\to0^+$，指數 $x\to0^+$ :: $0^0$ 型。只取右極限，因為底數要是正的。
- 令 $y=(\sin x)^x$，$\ln y=x\ln(\sin x)$ :: 取對數。$\ln(\sin x)\to-\infty$，所以是 $0\cdot(-\infty)$ 型。
- $\ln y=\frac{\ln(\sin x)}{1/x}$ :: 搬到分母。$\frac{-\infty}\infty$ 型。
- $\lim_{x\to0^+}\ln y=\lim_{x\to0^+}\frac{\cot x}{-1/x^2}$ :: 分子：$\frac{(\sin x)'}{\sin x}=\frac{\cos x}{\sin x}=\cot x$。分母：$-\frac1{x^2}$。
- $=\lim_{x\to0^+}\frac{-x^2}{\tan x}$ :: $\cot x=\frac1{\tan x}$，除以 $-\frac1{x^2}$ 等於乘 $-x^2$。現在是 $\frac00$ 型。
- $=\lim_{x\to0^+}\frac{-2x}{\sec^2x}=\frac0{1}=0$ :: 再用一次羅必達法則。$\sec^20=1$，直接代入。
- $\lim_{x\to0^+}(\sin x)^x=e^0=1$ :: 還原。

== 不用第二次羅必達法則
$\frac{-x^2}{\tan x}=-x\cdot\frac x{\sin x}\cdot\cos x$。$x\to0^+$ 時三個因子分別趨近 $0$、$1$、$1$，乘積是 $0$。用 1.3 節的 $\lim\frac{\sin x}x=1$ 就夠了。

== 驗算與錯法
**驗算。** $x=0.1,0.01,0.001$ 時，$(\sin x)^x$ 是 $0.794$、$0.955$、$0.993$，慢慢靠近 $1$。

**常見錯法。** 說「$0$ 的次方都是 $0$」或「任何數的 $0$ 次方都是 $1$」。兩種說法在搶，所以才叫不定型。這題剛好是 $1$，別題不一定。例如考古題的 $(\sin x)^{1/\ln x}$，也是 $0^0$ 型，極限卻是 $e$。
:::

:::example ch5/5.6/7 $\infty-\infty$ 型
求 $\lim_{x\to1^+}\left(\frac1{\ln x}-\frac1{x-1}\right)$。

== 步驟
- $x\to1^+$ 時，$\ln x\to0^+$，$x-1\to0^+$ :: 兩項都 $\to\infty$，是 $\infty-\infty$ 型。
- $\frac1{\ln x}-\frac1{x-1}=\frac{x-1-\ln x}{(x-1)\ln x}$ :: 通分。現在是 $\frac00$ 型。
- 分子的導數是 $1-\frac1x$ :: 逐項微分。
- 分母的導數是 $\ln x+\frac{x-1}x$ :: 積法則：$(x-1)'\ln x+(x-1)(\ln x)'$。
- $\lim_{x\to1^+}\frac{1-\frac1x}{\ln x+\frac{x-1}x}$ $=\lim_{x\to1^+}\frac{x-1}{x\ln x+x-1}$ :: 上下同乘 $x$，消掉小分數。代 $x=1$ 還是 $\frac00$。
- $=\lim_{x\to1^+}\frac1{\ln x+1+1}$ :: 再各自微分：$(x\ln x)'=\ln x+1$。
- $=\frac1{0+2}=\frac12$ :: 可以代入了。

== 答案的意思
兩項都跑到無窮大，但是差距停在 $\frac12$。如果只寫 $\infty-\infty=0$，就把這個差距弄丟了。

== 驗算與錯法
**驗算。** $x=1.1,1.01,1.001$ 時，差是 $0.4921$、$0.4992$、$0.4999$。

**常見錯法。** 沒有化簡就再微分一次。$1-\frac1x$ 和 $\ln x+\frac{x-1}x$ 還是能微分，但是多出很多小分數，容易算錯。先上下同乘 $x$。
:::

:::widget inverse_trig_forms 先認型態，再選做法
每題先回答「它是哪一型」，答對了再選第一步要做什麼。十三題裡有五題根本不是不定型，直接就有答案。最後的表會用數字確認極限。
:::

### 哪些不是不定型

有些寫法看起來很像，結果卻是固定的：

| 型態 | 結果 | 為什麼 |
|---|---|---|
| $\infty+\infty$ | $\infty$ | 兩個都往同一邊 |
| $-\infty-\infty$ | $-\infty$ | 兩個都往同一邊 |
| $0^\infty$ | $0$ | 很小的正數一直乘自己，更小 |
| $0^{-\infty}$ | $\infty$ | 上一列的倒數 |
| $\frac0\infty$ | $0$ | 分子變小、分母變大，兩邊都幫忙 |
| $\frac{\text{非零}}0$、$\frac\infty0$ | 絕對值 $\to\infty$ | 正負號要左右分開看 |

表裡的 $0^\infty$ 和 $0^{-\infty}$，底數都是從正的那邊趨近 $0$。

:::warn 三種會出事的用法
**一、不是不定型就套。**
$$\lim_{x\to0}\frac{e^x}x\ \text{寫成}\ \lim_{x\to0}\frac{e^x}1=1$$
這是錯的。代 $x=0$，分子是 $1$、分母是 $0$，不是 $\frac00$。真正的情形是右極限 $\infty$、左極限 $-\infty$，極限不存在。

**二、微分之後沒有極限，就說原來也沒有。** $\lim_{x\to\infty}\frac{x+\sin x}x$ 是 $\frac\infty\infty$ 型，各自微分得到 $1+\cos x$，一直振盪，沒有極限。這時法則**沒有給任何結論**。改用代數：$1+\frac{\sin x}x\to1$，極限存在。

**三、繞圈子。** $\lim_{x\to\infty}\frac x{\sqrt{x^2+1}}$ 用一次變成 $\frac{\sqrt{x^2+1}}x$，再用一次又回到原題。上下同除 $x$，得 $\frac1{\sqrt{1+1/x^2}}\to1$。
:::

:::widget inverse_trig_fail 法則什麼時候會騙人
藍線是原來的 $\frac fg$，紅線是各自微分後的 $\frac{f'}{g'}$。移動 $x$ 靠近目標，比較兩條線的去處。第一個例子可以放心用，後面三個各壞在一個地方。
:::

:::key 5.6 的四句話
1. 只有 $\frac00$ 和 $\frac\infty\infty$ 可以直接用。每一輪都要重新確認。
2. 分子、分母各自微分，不是商法則。
3. 指數型先取 $\ln$，算完的是 $\ln y$ 的極限，記得還原成 $e^{(\ )}$。
4. $\lim\frac{f'}{g'}$ 不存在時，沒有結論，換方法。
:::

:::quiz 5.6 認型態
$x\to0^+$ 時，下列哪一個**不是**不定型？
- [ ] $x\ln x$ :: $0\cdot(-\infty)$ 型，是不定型。改寫成 $\frac{\ln x}{1/x}$ 再算，極限是 $0$。
- [ ] $(1+x)^{1/x}$ :: $1^\infty$ 型，是不定型。取對數後的極限是 $1$，還原得到 $e$。
- [ ] $\frac1x-\frac1{\sin x}$ :: 兩項都 $\to\infty$，$\infty-\infty$ 型。通分後極限是 $0$。
- [x] $x^{1/x}$ :: 對。底數 $\to0^+$，指數 $\to\infty$，$0^\infty$ 的結果固定是 $0$。
:::

:::quiz 5.6 各自微分
$\lim_{x\to0}\frac{\sin5x}{x}$ 用羅必達法則，下一步是？
- [ ] $\lim_{x\to0}\frac{5x\cos5x-\sin5x}{x^2}$ :: 這是商法則。法則要的是兩個導數的比，不是分式的導數。
- [x] $\lim_{x\to0}\frac{5\cos5x}1$ :: 對。各自微分，再代 $0$ 得 $5$。
- [ ] $\lim_{x\to0}\frac{\cos5x}1$ :: 漏乘內層的導數 $5$，會得到錯的答案 $1$。
- [ ] $\lim_{x\to0}\frac{5\cos5x}x$ :: 只微分了分子，分母也要微分。
:::

:::quiz 5.6 檢查條件
$\lim_{x\to1}\frac{x^2+2x}{x+1}$ 是多少？
- [x] $\frac32$ :: 對。分母代 $1$ 得 $2$，不是 $0$，直接代入就好。
- [ ] $4$ :: 這是 $\frac{2x+2}1$ 代 $1$。原式不是不定型，不能用羅必達法則。
- [ ] 不存在 :: 分母在 $x=1$ 是 $2$，函數在那裡連續，極限存在。
- [ ] $\infty$ :: 要分母趨近 $0$ 才可能是無窮大，這裡分母趨近 $2$。
:::

:::quiz 5.6 還原
算 $\lim y$ 時取了對數，得到 $\lim\ln y=-3$。$\lim y$ 是？
- [ ] $-3$ :: 這是 $\ln y$ 的極限，還沒還原。
- [ ] $\ln(-3)$ :: 方向反了，而且負數不能取 $\ln$。
- [x] $e^{-3}$ :: 對。$y=e^{\ln y}$，$e^x$ 連續，所以極限是 $e^{-3}$。
- [ ] $-e^3$ :: 負號在指數上，不能搬到前面。$e$ 的任何次方都是正的。
:::

:::quiz 5.6 沒有結論的時候
$\lim_{x\to\infty}\frac{2x+\cos x}x$，各自微分得到 $2-\sin x$，沒有極限。原來的極限是？
- [ ] 不存在，因為微分後的極限不存在 :: 法則的前提不成立，只能說「法則幫不上忙」，不能推出原極限不存在。
- [x] $2$ :: 對。寫成 $2+\frac{\cos x}x$，第二項被 $\frac1x$ 夾到 $0$。
- [ ] $0$ :: 分母是無窮大，但是分子的 $2x$ 也是無窮大，兩個要一起看。
- [ ] $1$ :: 可能是把 $-\sin x$ 當成 $-1$。$\sin x$ 一直振盪，不會停在 $1$。
:::

## 反三角函數：微分 {#invdiff 5.7}

:::why
地面上的攝影機離發射台 $500$ 公尺，要一直對準垂直上升的火箭。火箭高度是 $h$ 時，鏡頭的仰角滿足 $\tan\theta=\frac h{500}$。控制馬達的程式要的是角度本身，所以要把正切「倒過來」：$\theta=\arctan\frac h{500}$。馬達還要知道轉多快，也就是 $\frac{d\theta}{dt}$，這就需要反三角函數的導數。機械手臂、感測器校正，只要是由長度反算角度，都會遇到同一件事。
:::

:::video 5.7
:::

### 先限制定義域，才有反函數

六個三角函數都是週期函數，每個值會重複無限多次，所以沒有一個是一對一，也就都沒有反函數。5.3 節的解法是**限制定義域**：只留下一段，讓函數在那一段一對一，而且每個值都還取得到。

:::definition（反三角函數 Inverse trigonometric functions）
| 函數 | 意思 | 定義域 | 值域 |
|---|---|---|---|
| $y=\arcsin x$ | $\sin y=x$ | $-1\le x\le1$ | $-\frac\pi2\le y\le\frac\pi2$ |
| $y=\arccos x$ | $\cos y=x$ | $-1\le x\le1$ | $0\le y\le\pi$ |
| $y=\arctan x$ | $\tan y=x$ | 所有實數 | $-\frac\pi2\lt y\lt\frac\pi2$ |
| $y=\text{arccot}\,x$ | $\cot y=x$ | 所有實數 | $0\lt y\lt\pi$ |
| $y=\text{arcsec}\,x$ | $\sec y=x$ | $\lvert x\rvert\ge1$ | $0\le y\le\pi,\ y\ne\frac\pi2$ |
| $y=\text{arccsc}\,x$ | $\csc y=x$ | $\lvert x\rvert\ge1$ | $-\frac\pi2\le y\le\frac\pi2,\ y\ne0$ |
:::

$\arcsin x$ 讀作「正弦值是 $x$ 的那個角度」。角度有很多個，值域規定只能回答其中一個，這個值叫**主值**（principal value）。

記值域可以分兩組：$\arcsin$、$\arctan$、$\text{arccsc}$ 落在 $-\frac\pi2$ 到 $\frac\pi2$；$\arccos$、$\text{arccot}$、$\text{arcsec}$ 落在 $0$ 到 $\pi$。不包含的端點，都是原函數沒有定義的地方，例如 $\tan\frac\pi2$、$\sec\frac\pi2$、$\csc0$。

:::warn 記號
**$\sin^{-1}x$ 就是 $\arcsin x$，不是 $\frac1{\sin x}$。** 考卷兩種記號都會用。$\sin^{-1}\frac12=\frac\pi6\approx0.524$，而 $\frac1{\sin(1/2)}\approx2.086$。偏偏 $\sin^2x$ 又是 $(\sin x)^2$，所以只有上標 $-1$ 要特別解讀。

**$\text{arcsec}$ 的值域各書不同。** 有些書取 $\left[0,\frac\pi2\right)\cup\left[\pi,\frac{3\pi}2\right)$，導數公式就不必寫絕對值。本課程採用上表的範圍，導數要寫 $|x|$。查別的資料之前，先看它用哪一種。
:::

:::predict $\arcsin(\sin2)$ 等於 $2$ 嗎？（$2$ 弧度大約是 $115^\circ$）
不等於。$\arcsin$ 的答案一定在 $-\frac\pi2$ 到 $\frac\pi2$ 之間，$2$ 比 $\frac\pi2\approx1.571$ 大。正弦值和 $\sin2$ 相同、又落在範圍內的角度是 $\pi-2\approx1.142$，所以答案是 $\pi-2$。
:::

:::widget inverse_trig_range 限制、鏡射，再看它回答哪個角度
第一張圖：灰色是完整的三角函數，藍色是留下來的那一段，紫色是它對 $y=x$ 鏡射得到的反函數。第二張圖的橫軸是你輸入的角度 $\theta$，縱軸是「先取三角函數，再取反函數」的結果。$\theta$ 在藍色那一段時，結果就是 $\theta$；跑出去之後，結果還是留在值域裡。
:::

### 求值與兩條抵消規則

:::example ch5/5.7/1 求反三角函數的值
求值：**a.** $\arcsin\left(-\frac12\right)$　**b.** $\arccos0$　**c.** $\arctan\sqrt3$

== 步驟
**a.**

- 令 $y=\arcsin\left(-\frac12\right)$，則 $\sin y=-\frac12$，$-\frac\pi2\le y\le\frac\pi2$ :: 把反函數翻成三角方程式，連值域一起寫。
- $\sin\frac\pi6=\frac12$，所以 $\sin\left(-\frac\pi6\right)=-\frac12$ :: 正弦是奇函數。
- $y=-\frac\pi6$ :: 它在值域裡。

**b.**

- 令 $y=\arccos0$，則 $\cos y=0$，$0\le y\le\pi$ :: 反餘弦的值域是 $0$ 到 $\pi$。
- $y=\frac\pi2$ :: 這個範圍裡只有它的餘弦是 $0$。

**c.**

- 令 $y=\arctan\sqrt3$，則 $\tan y=\sqrt3$，$-\frac\pi2\lt y\lt\frac\pi2$ :: 反正切的值域是開區間。
- $y=\frac\pi3$ :: $\tan\frac\pi3=\frac{\sqrt3/2}{1/2}=\sqrt3$。

== 圖形
在單位圓上，$\arcsin$ 只在右半圓找點，$\arccos$ 只在上半圓找點，$\arctan$ 在右半圓找點（不含最上和最下）。a 的高度是 $-\frac12$，右半圓上只有一點，角度往下轉 $30^\circ$。

== 驗算與錯法
**驗算。** 代回去：$\sin\left(-\frac\pi6\right)=-\frac12$，$\cos\frac\pi2=0$，$\tan\frac\pi3=\sqrt3$。

**常見錯法。** a 寫成 $\frac{7\pi}6$ 或 $\frac{11\pi}6$。它們的正弦也是 $-\frac12$，但是不在 $\left[-\frac\pi2,\frac\pi2\right]$ 裡。
:::

:::example ee5/5.7/1 用計算機求值 [fold]
求 $\arcsin(0.3)$ 的近似值。

== 步驟
- $0.3$ 不是特殊角的正弦值 :: 沒有漂亮的答案，只能用計算機。
- 計算機切到**弧度**（radian）模式 :: 微積分的公式全部用弧度。
- $\arcsin(0.3)\approx0.305$ :: 按 $\sin^{-1}$ 鍵。

== 估計
$x$ 很小時 $\sin x\approx x$，反過來 $\arcsin x\approx x$。所以答案應該比 $0.3$ 多一點點。

== 驗算與錯法
**驗算。** $\sin(0.305)\approx0.3003$，和 $0.3$ 很接近。

**常見錯法。** 計算機在角度模式，得到 $17.46$。那是 $17.46^\circ$，換成弧度是 $17.46\times\frac\pi{180}\approx0.305$。看到大於 $\frac\pi2\approx1.57$ 的 $\arcsin$，就知道模式錯了。
:::

:::theorem（反三角函數的性質 Properties of inverse trigonometric functions）
1. $-1\le x\le1$ 且 $-\frac\pi2\le y\le\frac\pi2$ 時，$\sin(\arcsin x)=x$，$\arcsin(\sin y)=y$。
2. $x$ 是任意實數且 $-\frac\pi2\lt y\lt\frac\pi2$ 時，$\tan(\arctan x)=x$，$\arctan(\tan y)=y$。
3. $|x|\ge1$ 且 $0\le y\lt\frac\pi2$ 或 $\frac\pi2\lt y\le\pi$ 時，$\sec(\text{arcsec}\,x)=x$，$\text{arcsec}(\sec y)=y$。

其他三個函數也有同樣的性質。
:::

左邊那一條（先反三角、再三角）只要有定義就成立。右邊那一條（先三角、再反三角）**有範圍限制**。例如 $\arcsin(\sin\pi)=\arcsin0=0$，不是 $\pi$，因為 $\pi$ 不在 $\left[-\frac\pi2,\frac\pi2\right]$ 裡。

:::example ch5/5.7/2 解方程式
解 $\arctan(2x-3)=\frac\pi4$。

== 步驟
- $\tan[\arctan(2x-3)]=\tan\frac\pi4$ :: 兩邊取正切，拿掉外層的 $\arctan$。
- $2x-3=1$ :: 性質 2 的左邊那一條，對所有實數都成立。$\tan\frac\pi4=1$。
- $x=2$ :: 移項，除以 $2$。

== 有沒有解要先看值域
$\frac\pi4$ 在 $\left(-\frac\pi2,\frac\pi2\right)$ 裡，所以有解。如果右邊是 $\pi$，$\arctan$ 永遠到不了 $\pi$，就沒有解。這時照樣兩邊取正切，會得到 $2x-3=0$、$x=\frac32$，代回去 $\arctan0=0\ne\pi$。

== 驗算與錯法
**驗算。** $x=2$：$\arctan(4-3)=\arctan1=\frac\pi4$。

**常見錯法。** 把 $\arctan$ 當成一個數乘開，寫成 $2x\arctan-3\arctan$。它是函數，不能分配進去。
:::

### 用直角三角形

看到 $\cos(\arcsin x)$ 這種混在一起的式子，畫一個直角三角形，就能變成普通的代數式。

:::example ch5/5.7/3 用直角三角形化簡
**a.** $y=\arcsin x$，$0\lt y\lt\frac\pi2$，求 $\cos y$。　**b.** $y=\text{arcsec}\frac{\sqrt5}2$，求 $\tan y$。

== 步驟
**a.**

- $\sin y=x=\frac x1$ :: 對邊取 $x$，斜邊取 $1$。
- 鄰邊 $=\sqrt{1^2-x^2}=\sqrt{1-x^2}$ :: 畢氏定理。
- $\cos y=\frac{\sqrt{1-x^2}}1=\sqrt{1-x^2}$ :: 鄰邊除以斜邊。

**b.**

- $\sec y=\frac{\sqrt5}2$ :: 正割是斜邊除以鄰邊，所以斜邊 $\sqrt5$、鄰邊 $2$。$\frac{\sqrt5}2\gt1$，$y$ 在第一象限。
- 對邊 $=\sqrt{(\sqrt5)^2-2^2}=1$ :: 畢氏定理，$5-4=1$。
- $\tan y=\frac12$ :: 對邊除以鄰邊。

== 用恆等式也可以
a：$\cos^2y=1-\sin^2y=1-x^2$，開根號得 $\pm\sqrt{1-x^2}$。$y$ 在 $\left[-\frac\pi2,\frac\pi2\right]$ 裡，餘弦不是負的，所以取正號。這個理由對 $x\lt0$ 也成立，所以 $\cos(\arcsin x)=\sqrt{1-x^2}$ 在整個 $[-1,1]$ 都對。

b：$\tan^2y=\sec^2y-1=\frac54-1=\frac14$，第一象限取正，得 $\frac12$。

== 驗算與錯法
**驗算。** a 取 $x=0.6$：$y\approx0.6435$，$\cos y\approx0.8$，$\sqrt{1-0.36}=0.8$。b：$y=\arccos\frac2{\sqrt5}\approx0.4636$，$\tan y\approx0.5$。

**常見錯法。** b 把 $\sqrt5$ 當成對邊。先寫出「$\sec=\frac{\text{斜邊}}{\text{鄰邊}}$」，再把數字填進三角形。
:::

### 六條導數公式

$\ln x$ 是超越函數，導數 $\frac1x$ 卻只是代數函數。反三角函數也一樣，導數裡沒有任何三角函數。

:::theorem 5.18（反三角函數的導數 Derivatives of inverse trigonometric functions）
$u$ 是 $x$ 的可微函數，則

| 函數 | 導數 | 函數 | 導數 |
|---|---|---|---|
| $\arcsin u$ | $\frac{u'}{\sqrt{1-u^2}}$ | $\arccos u$ | $\frac{-u'}{\sqrt{1-u^2}}$ |
| $\arctan u$ | $\frac{u'}{1+u^2}$ | $\text{arccot}\,u$ | $\frac{-u'}{1+u^2}$ |
| $\text{arcsec}\,u$ | $\frac{u'}{\lvert u\rvert\sqrt{u^2-1}}$ | $\text{arccsc}\,u$ | $\frac{-u'}{\lvert u\rvert\sqrt{u^2-1}}$ |

右半邊都是左半邊加一個負號，所以只要記三條。

公式用在分母不是 $0$ 的地方：$\arcsin$、$\arccos$ 要 $|u|\lt1$，$\text{arcsec}$、$\text{arccsc}$ 要 $|u|\gt1$。
:::

:::proof 隱微分，加上直角三角形
**$\arcsin$。** $y=\arcsin x$，也就是 $\sin y=x$。兩邊對 $x$ 微分：$\cos y\cdot y'=1$，所以 $y'=\frac1{\cos y}$。例題 3 已經算出 $\cos y=\sqrt{1-x^2}$，得到 $y'=\frac1{\sqrt{1-x^2}}$。$x=\pm1$ 時分母是 $0$，切線鉛直，沒有導數。

**$\arctan$。** $\tan y=x$，微分得 $\sec^2y\cdot y'=1$。$\sec^2y=1+\tan^2y=1+x^2$，所以 $y'=\frac1{1+x^2}$。

**$\text{arcsec}$。** $\sec y=x$，微分得 $\sec y\tan y\cdot y'=1$，所以 $y'=\frac1{x\tan y}$。$\tan y=\pm\sqrt{x^2-1}$，正負號要看 $y$ 在哪裡：

- $x\gt1$ 時 $y$ 在第一象限，$\tan y=\sqrt{x^2-1}$，$x\tan y=x\sqrt{x^2-1}$。
- $x\lt-1$ 時 $y$ 在第二象限，$\tan y=-\sqrt{x^2-1}$，$x\tan y=-x\sqrt{x^2-1}$，還是正的。

兩種情形合起來就是 $|x|\sqrt{x^2-1}$。所以 $\text{arcsec}$ 的斜率**永遠是正的**，絕對值就是這樣來的。

**帶「餘」字的三個。** $\arccos x=\frac\pi2-\arcsin x$，微分後常數不見，多一個負號。另外兩個相同。$u$ 不是單純的 $x$ 時，再乘連鎖律的 $u'$。
:::

:::widget inverse_trig_tri 三角形的邊長，就是導數的分母
選一個函數，拖動 $x$。三角形用 $x$ 和 $1$ 當其中兩邊，第三邊由畢氏定理算出。綠線是反函數的切線，它的斜率等於 $\sin y$、$\tan y$ 或 $\sec y$ 的導數取倒數，這個導數可以直接從三角形的邊長讀出來。選 $\text{arcsec}$，把 $x$ 拖到負的，看斜率為什麼還是正的。
:::

:::example ch5/5.7/4 四題連鎖律
求導數：**a.** $\frac{d}{dx}[\arcsin(2x)]$　**b.** $\frac{d}{dx}[\arctan(3x)]$　**c.** $\frac{d}{dx}[\arcsin\sqrt x]$　**d.** $\frac{d}{dx}[\text{arcsec}\,e^{2x}]$

== 步驟
**a.**

- $u=2x,\quad u'=2$ :: 先寫出內層。
- $\frac{u'}{\sqrt{1-u^2}}=\frac2{\sqrt{1-(2x)^2}}=\frac2{\sqrt{1-4x^2}}$ :: $(2x)^2=4x^2$，$2$ 也要平方。

**b.**

- $u=3x,\quad u'=3$ :: 內層。
- $\frac{u'}{1+u^2}=\frac3{1+(3x)^2}=\frac3{1+9x^2}$ :: $\arctan$ 的公式沒有根號。

**c.**

- $u=\sqrt x,\quad u'=\frac1{2\sqrt x}$ :: 內層是 $x^{1/2}$。
- $\frac{u'}{\sqrt{1-u^2}}=\frac{1/(2\sqrt x)}{\sqrt{1-x}}$ :: $u^2=x$。
- $=\frac1{2\sqrt x\,\sqrt{1-x}}=\frac1{2\sqrt{x-x^2}}$ :: 兩個根號合併，$x(1-x)=x-x^2$，$0\lt x\lt1$。

**d.**

- $u=e^{2x},\quad u'=2e^{2x}$ :: 內層本身又是連鎖律。
- $\frac{u'}{|u|\sqrt{u^2-1}}=\frac{2e^{2x}}{e^{2x}\sqrt{(e^{2x})^2-1}}$ :: $e^{2x}\gt0$，絕對值可以拿掉。
- $=\frac2{\sqrt{e^{4x}-1}}$ :: 約掉 $e^{2x}$。$(e^{2x})^2=e^{4x}$，要 $x\gt0$ 根號裡才是正的。

== 定義域
| 題 | 函數的定義域 | 導數的定義域 |
|---|---|---|
| a | $\lvert x\rvert\le\frac12$ | $\lvert x\rvert\lt\frac12$ |
| b | 所有實數 | 所有實數 |
| c | $0\le x\le1$ | $0\lt x\lt1$ |
| d | $x\ge0$ | $x\gt0$ |

端點的切線是鉛直的，所以導數的定義域少了端點。

== 驗算與錯法
**驗算。** 用 $\Delta x=0.0001$ 算差商：

| 題 | $x$ | 差商 | 公式 |
|---|---|---|---|
| a | $0.2$ | $2.1823$ | $2.1822$ |
| b | $0.5$ | $0.9229$ | $0.9231$ |
| c | $0.3$ | $1.0910$ | $1.0911$ |
| d | $0.5$ | $0.7912$ | $0.7912$ |

**常見錯法。** a 寫成 $\frac2{\sqrt{1-2x^2}}$，忘了平方係數；或寫成 $\frac1{\sqrt{1-4x^2}}$，忘了乘 $u'$。
:::

:::example ch5/5.7/5 化簡之後很乾淨
求 $y=\arcsin x+x\sqrt{1-x^2}$ 的導數。

== 步驟
- 第一項：$\frac1{\sqrt{1-x^2}}$ :: 定理 5.18。
- 第二項用積法則：$1\cdot\sqrt{1-x^2}+x\cdot\left(\sqrt{1-x^2}\right)'$ :: $x$ 乘根號。
- $\left(\sqrt{1-x^2}\right)'=\frac{-2x}{2\sqrt{1-x^2}}=\frac{-x}{\sqrt{1-x^2}}$ :: 連鎖律，內層導數 $-2x$。
- $y'=\frac1{\sqrt{1-x^2}}+\sqrt{1-x^2}-\frac{x^2}{\sqrt{1-x^2}}$ :: 三項合起來。
- $=\frac{1-x^2}{\sqrt{1-x^2}}+\sqrt{1-x^2}$ :: 第一項和第三項分母相同，合併。
- $=\sqrt{1-x^2}+\sqrt{1-x^2}=2\sqrt{1-x^2}$ :: $\frac{A}{\sqrt A}=\sqrt A$。

== 這題的用處
把它倒過來，再除以 $2$：
$$\int\sqrt{1-x^2}\,dx=\frac12\left[x\sqrt{1-x^2}+\arcsin x\right]+C$$
這是半圓高度的反導函數。4.3 節算 $\int_{-1}^1\sqrt{1-x^2}\,dx$ 只能說「它是半圓」，現在可以用基本定理算出 $\frac12\left[\frac\pi2-\left(-\frac\pi2\right)\right]=\frac\pi2$。5.9 節還會再用到它。

== 驗算與錯法
**驗算。** $x=0.6$：公式 $2\sqrt{0.64}=1.6$，差商（$\Delta x=0.0001$）約 $1.5999$。

**常見錯法。** 停在三個分式相加就不化簡。這三項有共同的 $\sqrt{1-x^2}$，看到同分母就先合併。
:::

:::example ee5/5.7/6 分析圖形 [fold]
分析 $y=(\arctan x)^2$ 的圖形。

== 步驟
- 定義域是所有實數，$y\ge0$，而且 $y(-x)=y(x)$ :: $\arctan$ 是奇函數，平方之後是偶函數，圖形對 $y$ 軸對稱。
- $y'=2\arctan x\cdot\frac1{1+x^2}=\frac{2\arctan x}{1+x^2}$ :: 廣義指數法則，內層是 $\arctan x$。
- $y'=0\ \Rightarrow\ x=0$ :: 分母不會是 $0$，$\arctan x=0$ 只有 $x=0$。
- $x\lt0$ 時 $y'\lt0$，$x\gt0$ 時 $y'\gt0$ :: 正負號看 $\arctan x$。所以 $(0,0)$ 是相對極小，也是最小值。
- $y''=\frac{(1+x^2)\cdot\frac2{1+x^2}-2\arctan x\cdot2x}{(1+x^2)^2}$ :: 商法則。
- $=\frac{2(1-2x\arctan x)}{(1+x^2)^2}$ :: 分子第一項約成 $2$，再提出 $2$。
- $y''=0\ \Rightarrow\ 2x\arctan x=1$ :: 沒有公式解，用牛頓法（3.8 節）。
- $x\approx\pm0.765$ :: 從 $0.8$ 開始：$0.8\to0.7658\to0.7654$。
- 正根記作 $\alpha\approx0.765$。$|x|\lt\alpha$ 時 $y''\gt0$，$|x|\gt\alpha$ 時 $y''\lt0$ :: 凹向上變凹向下，所以兩個都是反曲點，高度約 $0.427$。
- $\lim_{x\to\pm\infty}(\arctan x)^2=\left(\frac\pi2\right)^2=\frac{\pi^2}4$ :: 水平漸近線 $y=\frac{\pi^2}4\approx2.467$，左右兩邊是同一條。

== 圖形
圖形像一個碗：底部在原點，往兩邊上升，過了 $x\approx\pm0.765$ 之後開始變平，最後貼近 $y\approx2.467$，永遠碰不到。

== 驗算與錯法
**驗算。** $y''$ 的正負號：$x=0.5$ 得 $0.687\gt0$，$x=1$ 得 $-0.285\lt0$，中間確實變號。

**常見錯法。** 把 $(\arctan x)^2$ 看成 $\arctan(x^2)$，漸近線就會寫成 $y=\frac\pi2$。平方在外面，$\frac\pi2$ 也要平方。
:::

:::supp 基本微分法則總整理
到這裡，初等函數的微分公式全部到齊。講義把它們列成 $24$ 條，$u$、$v$ 都是 $x$ 的函數：

| 類型 | 公式 |
|---|---|
| 運算 | $(cu)'=cu'$，$(u\pm v)'=u'\pm v'$ |
| 積與商 | $(uv)'=uv'+vu'$，$\left(\frac uv\right)'=\frac{vu'-uv'}{v^2}$ |
| 常數與次方 | $(c)'=0$，$(x)'=1$，$(u^n)'=nu^{n-1}u'$ |
| 絕對值 | $\lvert u\rvert'=\frac u{\lvert u\rvert}u'$，$u\ne0$ |
| 對數 | $(\ln u)'=\frac{u'}u$，$(\log_au)'=\frac{u'}{(\ln a)u}$ |
| 指數 | $(e^u)'=e^uu'$，$(a^u)'=(\ln a)a^uu'$ |
| 正弦、餘弦 | $(\sin u)'=(\cos u)u'$，$(\cos u)'=-(\sin u)u'$ |
| 正切、餘切 | $(\tan u)'=(\sec^2u)u'$，$(\cot u)'=-(\csc^2u)u'$ |
| 正割、餘割 | $(\sec u)'=(\sec u\tan u)u'$，$(\csc u)'=-(\csc u\cot u)u'$ |
| 反正弦、反餘弦 | $\frac{u'}{\sqrt{1-u^2}}$，$\frac{-u'}{\sqrt{1-u^2}}$ |
| 反正切、反餘切 | $\frac{u'}{1+u^2}$，$\frac{-u'}{1+u^2}$ |
| 反正割、反餘割 | $\frac{u'}{\lvert u\rvert\sqrt{u^2-1}}$，$\frac{-u'}{\lvert u\rvert\sqrt{u^2-1}}$ |
:::

:::key 5.7 的四句話
1. 反三角函數回答的是角度，而且只回答值域裡的那一個。
2. $\sin(\arcsin x)=x$ 一定對；$\arcsin(\sin y)=y$ 只有 $y\in\left[-\frac\pi2,\frac\pi2\right]$ 才對。
3. 三條導數：$\frac{u'}{\sqrt{1-u^2}}$、$\frac{u'}{1+u^2}$、$\frac{u'}{|u|\sqrt{u^2-1}}$。帶「餘」字的加負號。
4. 混合的式子畫直角三角形。
:::

:::quiz 5.7 主值
$\arccos\left(-\frac12\right)$ 是？
- [ ] $-\frac\pi3$ :: $\cos\left(-\frac\pi3\right)=+\frac12$，而且 $\arccos$ 的值域沒有負數。
- [ ] $\frac{4\pi}3$ :: 餘弦確實是 $-\frac12$，但是 $\frac{4\pi}3\gt\pi$，超出值域。
- [x] $\frac{2\pi}3$ :: 對。$\cos\frac{2\pi}3=-\frac12$，而且在 $[0,\pi]$ 裡。
- [ ] $-\frac\pi6$ :: 這是 $\arcsin\left(-\frac12\right)$。
:::

:::quiz 5.7 抵消規則
$\arctan(\tan3)$ 是？（$3$ 弧度）
- [ ] $3$ :: $3\gt\frac\pi2$，不在 $\arctan$ 的值域裡，不能直接抵消。
- [x] $3-\pi$ :: 對。正切的週期是 $\pi$，$3-\pi\approx-0.142$ 在值域裡，而且正切值相同。
- [ ] $\pi-3$ :: $\tan(\pi-3)=-\tan3$，正負號反了。
- [ ] 沒有定義 :: $\tan3$ 是普通的數，約 $-0.143$，$\arctan$ 對所有實數都有定義。
:::

:::quiz 5.7 連鎖律
$\frac{d}{dx}\left[\arctan(x^2)\right]$ 是？
- [x] $\frac{2x}{1+x^4}$ :: 對。$u=x^2$，$u'=2x$，$u^2=x^4$。
- [ ] $\frac{2x}{1+x^2}$ :: 分母要的是 $1+u^2=1+(x^2)^2$，不是 $1+u$。
- [ ] $\frac1{1+x^4}$ :: 漏乘內層導數 $2x$。
- [ ] $\frac{2\arctan x}{1+x^2}$ :: 這是 $(\arctan x)^2$ 的導數，平方的位置不同。
:::

:::quiz 5.7 絕對值
$y=\text{arcsec}\,x$ 在 $x=-2$ 的斜率是？
- [ ] $-\frac1{2\sqrt3}$ :: 忘了絕對值，寫成 $\frac1{x\sqrt{x^2-1}}$。圖形在左右兩段都是遞增的。
- [ ] 不存在 :: $|-2|\ge1$，在定義域裡，而且不是端點。
- [ ] $\frac1{2\sqrt5}$ :: 根號裡是 $x^2-1=3$，不是 $x^2+1$。
- [x] $\frac1{2\sqrt3}$ :: 對。$\frac1{|-2|\sqrt{4-1}}=\frac1{2\sqrt3}$，斜率是正的。
:::

:::quiz 5.7 直角三角形
$x\gt0$，$\sin(\arctan x)$ 等於？
- [ ] $\frac1{\sqrt{1+x^2}}$ :: 這是 $\cos(\arctan x)$，用到了鄰邊。
- [x] $\frac x{\sqrt{1+x^2}}$ :: 對。對邊 $x$、鄰邊 $1$、斜邊 $\sqrt{1+x^2}$。
- [ ] $\sqrt{1-x^2}$ :: 這是 $\cos(\arcsin x)$。這裡的 $x$ 是正切值，不是正弦值。
- [ ] $x$ :: 只有 $\tan(\arctan x)=x$ 才能直接抵消。
:::

## 反三角函數：積分 {#invint 5.8}

:::why
滑塊接在彈簧上，在光滑平面左右振動，振幅是 $A$。由能量守恆，位置在 $x$ 時的速率是 $v=\omega\sqrt{A^2-x^2}$，$\omega$ 由彈簧和質量決定。從中間往正方向出發，第一次走到 $x$（$0\le x\le A$）要多久？時間等於距離除以速率，一小段一小段加起來：$t=\int_0^x\frac{ds}{\omega\sqrt{A^2-s^2}}$。根號裡是「常數減平方」，分子又沒有 $s$，前面學過的代換都用不上。這一節會得到 $t=\frac1\omega\arcsin\frac xA$，倒過來就是 $x=A\sin\omega t$，簡諧運動。
:::

:::video 5.8
:::

### 六條導數，只需要三條積分

5.7 節的導數兩兩成對，只差一個負號：
$$\frac{d}{dx}[\arcsin x]=\frac1{\sqrt{1-x^2}},\qquad\frac{d}{dx}[\arccos x]=-\frac1{\sqrt{1-x^2}}$$
所以 $\int\frac{dx}{\sqrt{1-x^2}}$ 可以寫成 $\arcsin x+C$，也可以寫成 $-\arccos x+C$。兩個答案都對，因為它們只差常數：

:::theorem（反三角函數的恆等式 Identities involving inverse trigonometric functions）
1. $\arcsin x+\arccos x=\frac\pi2,\quad|x|\le1$
2. $\arctan x+\text{arccot}\,x=\frac\pi2,\quad x$ 是任意實數
3. $\text{arcsec}\,x+\text{arccsc}\,x=\frac\pi2,\quad|x|\ge1$
:::

直角三角形的兩個銳角加起來是 $\frac\pi2$，一個角的正弦就是另一個角的餘弦，這就是第 1 條。習慣上每一對只用左邊那一個，所以積分公式有三條。

:::theorem 5.19（與反三角函數有關的積分 Integrals involving inverse trigonometric functions）
$u$ 是 $x$ 的可微函數，$a\gt0$，則
1. $\int\frac{du}{\sqrt{a^2-u^2}}=\arcsin\frac ua+C$
2. $\int\frac{du}{a^2+u^2}=\frac1a\arctan\frac ua+C$
3. $\int\frac{du}{u\sqrt{u^2-a^2}}=\frac1a\text{arcsec}\frac{|u|}a+C$
:::

:::proof 全部微分回去
**第 1 條。** $\frac{d}{du}\left[\arcsin\frac ua\right]=\frac{1/a}{\sqrt{1-u^2/a^2}}$。分母的 $a$ 移進根號，$a\sqrt{1-\frac{u^2}{a^2}}=\sqrt{a^2-u^2}$，得到 $\frac1{\sqrt{a^2-u^2}}$。內層的 $\frac1a$ 剛好被根號吃掉，所以前面沒有 $\frac1a$。

**第 2 條。** $\frac{d}{du}\left[\frac1a\arctan\frac ua\right]=\frac1a\cdot\frac{1/a}{1+u^2/a^2}=\frac1{a^2+u^2}$。這裡沒有根號，分母要乘 $a^2$ 才乾淨，兩個 $\frac1a$ 都要用上，所以前面**有** $\frac1a$。

**第 3 條。** $u\gt a$ 時，$\frac1a\cdot\frac{1/a}{(u/a)\sqrt{u^2/a^2-1}}=\frac1{u\sqrt{u^2-a^2}}$。$u\lt-a$ 時，$|u|=-u$，內層多一個負號，分母是 $\frac{-u}a$，兩個負號抵消，結果一樣是 $\frac1{u\sqrt{u^2-a^2}}$。沒有絕對值，左半邊的正負號就會錯。
:::

:::key 怎麼選
| 分母長相 | 用哪一條 | 前面有 $\frac1a$ 嗎 |
|---|---|---|
| $\sqrt{\text{常數}-\text{平方}}$ | $\arcsin$ | 沒有 |
| $\text{常數}+\text{平方}$，沒有根號 | $\arctan$ | 有 |
| $u\sqrt{\text{平方}-\text{常數}}$，外面多一個 $u$ | $\text{arcsec}$ | 有 |

共同的條件：分子只剩 $du$，沒有多的變數。
:::

:::predict $\int\frac{dx}{9+x^2}$ 和 $\int\frac{x\,dx}{9+x^2}$，哪一個用 $\arctan$？
第一個，答案是 $\frac13\arctan\frac x3+C$。第二個的分子有 $x$，剛好是分母導數的一半，用對數法則，得 $\frac12\ln(9+x^2)+C$。先看分子，再決定。
:::

:::example ch5/5.8/1 三條公式各一題
求下列不定積分：**a.** $\int\frac{dx}{\sqrt{4-x^2}}$　**b.** $\int\frac{dx}{2+9x^2}$　**c.** $\int\frac{dx}{x\sqrt{4x^2-9}}$

== 步驟
**a.**

- $a^2=4,\quad u=x,\quad du=dx$ :: 根號裡是「常數減平方」，用第 1 條，$a=2$。
- $\int\frac{dx}{\sqrt{2^2-x^2}}=\arcsin\frac x2+C$ :: 直接套，前面沒有 $\frac12$。

**b.**

- $2=(\sqrt2)^2,\quad9x^2=(3x)^2$ :: 沒有根號，「常數加平方」，用第 2 條。$a=\sqrt2$，$u=3x$。
- $du=3\,dx,\quad dx=\frac13\,du$ :: $u$ 有係數，一定要換 $dx$。
- $\int\frac{dx}{2+9x^2}=\frac13\int\frac{du}{(\sqrt2)^2+u^2}$ :: 常數提到外面。
- $=\frac13\cdot\frac1{\sqrt2}\arctan\frac{3x}{\sqrt2}+C$ :: 公式的 $\frac1a=\frac1{\sqrt2}$。
- $=\frac1{3\sqrt2}\arctan\frac{3x}{\sqrt2}+C$ :: 兩個係數來源不同：$\frac13$ 來自 $dx$，$\frac1{\sqrt2}$ 來自公式。

**c.**

- $4x^2=(2x)^2,\quad9=3^2$ :: 「平方減常數」，外面還有 $x$，用第 3 條。$u=2x$，$a=3$。
- $\frac{dx}x=\frac{du/2}{u/2}=\frac{du}u$ :: $dx=\frac{du}2$，$x=\frac u2$，兩個 $\frac12$ 約掉。
- $\int\frac{dx}{x\sqrt{4x^2-9}}=\int\frac{du}{u\sqrt{u^2-3^2}}$ :: 換完只剩 $u$。
- $=\frac13\text{arcsec}\frac{|2x|}3+C$ :: 第 3 條，$\frac1a=\frac13$。

== 找 $a$ 和 $u$ 的方法
把兩項都寫成完全平方。常數那一項開根號就是 $a$，有 $x$ 的那一項開根號就是 $u$。

| 題 | 常數項 | $a$ | 變數項 | $u$ |
|---|---|---|---|---|
| a | $4$ | $2$ | $x^2$ | $x$ |
| b | $2$ | $\sqrt2$ | $9x^2$ | $3x$ |
| c | $9$ | $3$ | $4x^2$ | $2x$ |

== 驗算與錯法
**驗算。** 微分回去。a：$\frac{1/2}{\sqrt{1-x^2/4}}=\frac1{\sqrt{4-x^2}}$。b：$\frac1{3\sqrt2}\cdot\frac{3/\sqrt2}{1+9x^2/2}=\frac{1/2}{1+9x^2/2}=\frac1{2+9x^2}$。c（$x\gt\frac32$）：$\frac13\cdot\frac{2/3}{(2x/3)\sqrt{4x^2/9-1}}=\frac1{3x\cdot\frac13\sqrt{4x^2-9}}=\frac1{x\sqrt{4x^2-9}}$。

**常見錯法。** b 寫成 $\frac1{\sqrt2}\arctan\frac{3x}{\sqrt2}$，漏掉 $dx=\frac13du$ 的 $\frac13$。微分回去會多 $3$ 倍。
:::

:::example ch5/5.8/2 先代換，才看得出公式
求 $\int\frac{dx}{\sqrt{e^{2x}-1}}$。

== 步驟
- $e^{2x}=(e^x)^2$，令 $u=e^x$ :: 根號裡變成 $u^2-1$，「平方減常數」。
- $du=e^x\,dx=u\,dx\ \Rightarrow\ dx=\frac{du}u$ :: 第 3 條需要的那個 $u$，從 $dx$ 跑出來了。
- $\int\frac{dx}{\sqrt{e^{2x}-1}}=\int\frac{du}{u\sqrt{u^2-1}}$ :: 完全符合第 3 條，$a=1$。
- $=\text{arcsec}|u|+C$ :: $\frac1a=1$。
- $=\text{arcsec}\,e^x+C$ :: $e^x\gt0$，絕對值可以拿掉。

== 另一種代換
令 $w=\sqrt{e^{2x}-1}$，則 $w^2+1=e^{2x}$，$2w\,dw=2e^{2x}dx$，$dx=\frac{w\,dw}{w^2+1}$：
$$\int\frac1w\cdot\frac{w\,dw}{w^2+1}=\int\frac{dw}{w^2+1}=\arctan\sqrt{e^{2x}-1}+C$$
兩個答案是同一個角度。畫直角三角形，斜邊 $e^x$、鄰邊 $1$，對邊就是 $\sqrt{e^{2x}-1}$。

== 驗算與錯法
**驗算。** $\frac{d}{dx}\left[\text{arcsec}\,e^x\right]=\frac{e^x}{e^x\sqrt{e^{2x}-1}}=\frac1{\sqrt{e^{2x}-1}}$。

**常見錯法。** 看到根號就套 $\arcsin$。$\arcsin$ 要「常數減平方」，這裡是「平方減常數」。
:::

:::example ch5/5.8/3 拆成兩個分式
求 $\int\frac{x+2}{\sqrt{4-x^2}}\,dx$。

== 步驟
- $\int\frac{x+2}{\sqrt{4-x^2}}\,dx$ $=\int\frac x{\sqrt{4-x^2}}\,dx+\int\frac2{\sqrt{4-x^2}}\,dx$ :: 分子是和，可以拆。一項有 $x$，一項沒有，要用不同的方法。
- 第一項令 $w=4-x^2$，$dw=-2x\,dx$ :: 分子的 $x\,dx=-\frac12dw$。
- $\int\frac x{\sqrt{4-x^2}}\,dx=-\frac12\int w^{-1/2}\,dw$ :: 變成次方的積分。
- $=-\frac12\cdot2w^{1/2}=-\sqrt{4-x^2}$ :: 指數法則，$-\frac12+1=\frac12$。
- 第二項 $=2\arcsin\frac x2$ :: 第 1 條，$a=2$，外面的 $2$ 是分子的常數。
- 合起來：$-\sqrt{4-x^2}+2\arcsin\frac x2+C$ :: 兩個常數合成一個 $C$。

== 為什麼要拆
| 分子 | 方法 | 答案的長相 |
|---|---|---|
| 有 $x$ | 令根號裡面是 $w$ | 根號 |
| 常數 | $\arcsin$ 公式 | 反三角函數 |

分子同時有兩種，就要拆開各自處理。

== 驗算與錯法
**驗算。** $\frac{d}{dx}\left[-\sqrt{4-x^2}\right]=\frac x{\sqrt{4-x^2}}$，$\frac{d}{dx}\left[2\arcsin\frac x2\right]=\frac2{\sqrt{4-x^2}}$，相加就是被積函數。

**常見錯法。** 整個套 $\arcsin$，寫成 $(x+2)\arcsin\frac x2$。分子有變數就不能當成常數提出來。
:::

### 配方

分母是 $x^2+bx+c$，中間有一次項，三條公式都對不上。先配方，把一次項藏進平方裡：

$$\begin{aligned}x^2+bx+c&=x^2+bx+\left(\frac b2\right)^2-\left(\frac b2\right)^2+c\\&=\left(x+\frac b2\right)^2-\left(\frac b2\right)^2+c\end{aligned}$$

:::strategy 配方的四步
1. $x^2$ 的係數不是 $1$（特別是 $-1$），先把它從前兩項提出來。
2. 取一次項係數的一半，平方，加上去再減掉。
3. 括號裡寫成 $(x+h)^2+k$，令 $u=x+h$，$du=dx$。
4. 看是「常數加平方」「常數減平方」還是「平方減常數」，選公式。
:::

:::example ch5/5.8/4 配方後用 $\arctan$
求 $\int\frac{dx}{x^2-4x+7}$。

== 步驟
- $-4$ 的一半是 $-2$，平方是 $4$ :: 配方要加的數。
- $x^2-4x+7=(x^2-4x+4)-4+7$ :: 加 $4$ 再減 $4$，值不變。
- $=(x-2)^2+3$ :: 前三項是完全平方。
- $\int\frac{dx}{x^2-4x+7}=\int\frac{dx}{(x-2)^2+(\sqrt3)^2}$ :: 「平方加常數」，沒有根號，用第 2 條。
- $u=x-2,\quad du=dx,\quad a=\sqrt3$ :: $u$ 的係數是 $1$，不用補倍數。
- $=\frac1{\sqrt3}\arctan\frac{x-2}{\sqrt3}+C$ :: 前面的 $\frac1a$ 不能漏。

== 圖形
$x^2-4x+7$ 是開口向上的拋物線，頂點 $(2,3)$，永遠在 $x$ 軸上方，所以分母不會是 $0$。配方後的 $+3$ 就是頂點的高度。頂點在 $x$ 軸上方，才會得到 $\arctan$。

== 驗算與錯法
**驗算。** 微分：$\frac1{\sqrt3}\cdot\frac{1/\sqrt3}{1+(x-2)^2/3}=\frac{1/3}{1+(x-2)^2/3}=\frac1{3+(x-2)^2}$，展開就是 $\frac1{x^2-4x+7}$。

**常見錯法。** 寫成 $\ln|x^2-4x+7|$。對數法則要分子是 $2x-4$，這裡的分子是 $1$。
:::

:::example ch5/5.8/5 平方項的係數是負的
求 $f(x)=\frac1{\sqrt{3x-x^2}}$ 的圖形、$x$ 軸、直線 $x=\frac32$ 與 $x=\frac94$ 圍成的面積。

== 步驟
- 面積 $=\int_{3/2}^{9/4}\frac{dx}{\sqrt{3x-x^2}}$ :: 在這個區間 $3x-x^2=x(3-x)\gt0$，$f\gt0$。
- $3x-x^2=-(x^2-3x)$ :: $x^2$ 的係數是 $-1$，先提出負號。
- $=-\left[x^2-3x+\left(\frac32\right)^2-\left(\frac32\right)^2\right]$ :: $-3$ 的一半是 $-\frac32$，平方是 $\left(\frac32\right)^2$。
- $=\left(\frac32\right)^2-\left(x-\frac32\right)^2$ :: 把負號乘回去，變成「常數減平方」，用第 1 條。
- $u=x-\frac32,\quad du=dx,\quad a=\frac32$ :: 準備套公式。
- 反導函數 $=\arcsin\frac{x-3/2}{3/2}=\arcsin\frac{2x-3}3$ :: 上下同乘 $2$。
- $\left[\arcsin\frac{2x-3}3\right]_{3/2}^{9/4}=\arcsin\frac12-\arcsin0$ :: $x=\frac94$ 時 $\frac{4.5-3}3=\frac12$；$x=\frac32$ 時是 $0$。
- $=\frac\pi6-0=\frac\pi6\approx0.524$ :: 特殊角。

== 圖形
$f$ 只在 $0\lt x\lt3$ 有定義，兩端都衝到無窮大，像一個 U 形槽，最低點在正中間 $x=\frac32$，高度 $\frac23$。所求的區域從最低點開始往右，寬 $\frac34$，高度從 $0.667$ 慢慢升到 $0.770$。用中間的高度估計，$0.75\times0.70\approx0.52$，和答案相符。

== 驗算與錯法
**驗算。** 微分：$\frac{2/3}{\sqrt{1-(2x-3)^2/9}}=\frac2{\sqrt{9-(2x-3)^2}}=\frac2{\sqrt{12x-4x^2}}=\frac1{\sqrt{3x-x^2}}$。

**常見錯法。** 負號只提一半，寫成 $3x-x^2=\left(x-\frac32\right)^2-\frac94$。代 $x=1$ 檢查：左邊 $2$，右邊 $\frac14-\frac94=-2$，正負號反了。
:::

:::widget inverse_trig_square 配方之後，用哪一條
圖上畫的是題目裡的二次式，紅點是頂點，頂點的座標就是配方的結果。先看頂點在 $x$ 軸上方還是下方、開口朝哪裡，再選方法。選對了會列出配方、$u$、$a$ 和答案，並用數值微分回去檢查。
:::

### 目前能做和還不能做的

:::supp 基本積分法則總整理
講義的表 2，$a\gt0$。到第 8 章之前，能用的就是這 $20$ 條：

| 被積函數 | 積分 |
|---|---|
| $kf(u)$ | $k\int f(u)\,du$ |
| $f(u)\pm g(u)$ | $\int f(u)\,du\pm\int g(u)\,du$ |
| $1$ | $u+C$ |
| $u^n$，$n\ne-1$ | $\frac{u^{n+1}}{n+1}+C$ |
| $\frac1u$ | $\ln\lvert u\rvert+C$ |
| $e^u$ | $e^u+C$ |
| $a^u$（$a\ne1$） | $\frac{a^u}{\ln a}+C$ |
| $\sin u$ | $-\cos u+C$ |
| $\cos u$ | $\sin u+C$ |
| $\tan u$ | $-\ln\lvert\cos u\rvert+C$ |
| $\cot u$ | $\ln\lvert\sin u\rvert+C$ |
| $\sec u$ | $\ln\lvert\sec u+\tan u\rvert+C$ |
| $\csc u$ | $-\ln\lvert\csc u+\cot u\rvert+C$ |
| $\sec^2u$ | $\tan u+C$ |
| $\csc^2u$ | $-\cot u+C$ |
| $\sec u\tan u$ | $\sec u+C$ |
| $\csc u\cot u$ | $-\csc u+C$ |
| $\frac1{\sqrt{a^2-u^2}}$ | $\arcsin\frac ua+C$ |
| $\frac1{a^2+u^2}$ | $\frac1a\arctan\frac ua+C$ |
| $\frac1{u\sqrt{u^2-a^2}}$ | $\frac1a\text{arcsec}\frac{\lvert u\rvert}a+C$ |

微分的時候，每個初等函數都有法則可以套。積分不是這樣：這張表看起來很長，還是有很多簡單的函數不在裡面。所以要練習的是**認出哪一條能用**。
:::

:::example ch5/5.8/6 三個很像的積分（一）
用目前學過的方法，能算幾個就算幾個：**a.** $\int\frac{dx}{x\sqrt{x^2-1}}$　**b.** $\int\frac{x\,dx}{\sqrt{x^2-1}}$　**c.** $\int\frac{dx}{\sqrt{x^2-1}}$

== 步驟
**a.**

- $u=x,\quad a=1$ :: 根號外面有 $x$，完全符合第 3 條。
- $=\text{arcsec}|x|+C$ :: $\frac1a=1$。

**b.**

- $u=x^2-1,\quad du=2x\,dx$ :: 分子有 $x$，是根號內導數的一半。
- $=\frac12\int u^{-1/2}\,du=\frac12\cdot2u^{1/2}+C$ :: 指數法則。
- $=\sqrt{x^2-1}+C$ :: 換回 $x$。

**c.**

- 令 $u=x^2-1$ :: 沒有 $x\,dx$ 可以湊，失敗。
- 對 $\text{arcsec}$ 公式：根號外面少一個 $x$ :: 只有常數能補，$x$ 不能補，失敗。
- 對 $\arcsin$ 公式：要的是 $1-x^2$，這裡是 $x^2-1$ :: 兩個相差負號，根號裡不能提出 $-1$，失敗。
- 結論：這一節的三條公式都套不上，現在還算不出來 :: 這就是答案。5.9 節的定理 5.22 會補上這一條。

== 差別只在分子和外面的 $x$
| $x$ 在哪裡 | 方法 |
|---|---|
| 分母，根號外 | $\text{arcsec}$ |
| 分子 | 令根號裡面是 $u$ |
| 沒有 | 5.9 節的反雙曲函數 |

== 驗算與錯法
**驗算。** a：$\frac{d}{dx}\text{arcsec}|x|=\frac1{x\sqrt{x^2-1}}$，$x=-2$ 時兩邊都是 $-\frac1{2\sqrt3}\approx-0.2887$。b：$\frac{2x}{2\sqrt{x^2-1}}=\frac x{\sqrt{x^2-1}}$。c 先偷看 5.9 節的答案 $\ln\left|x+\sqrt{x^2-1}\right|+C$：微分後的確是 $\frac1{\sqrt{x^2-1}}$。

**常見錯法。** c 硬寫成 $\frac1{2x}\cdot2\sqrt{x^2-1}$，想用 $\frac1{2x}$ 補回缺的 $x$。變數不能搬到積分外面。
:::

:::example ch5/5.8/7 三個很像的積分（二）
用目前學過的方法，能算幾個就算幾個：**a.** $\int\frac{dx}{x\ln x}$　**b.** $\int\frac{\ln x\,dx}x$　**c.** $\int\ln x\,dx$

== 步驟
**a.**

- $u=\ln x,\quad du=\frac1x\,dx$ :: 題目有 $\frac1x\,dx$，分母還有 $\ln x$。
- $=\int\frac{du}u=\ln|u|+C$ :: 對數法則。
- $=\ln|\ln x|+C$ :: $0\lt x\lt1$ 時 $\ln x\lt0$，絕對值要留。

**b.**

- $u=\ln x,\quad du=\frac1x\,dx$ :: 同一個代換，這次 $u$ 在分子。
- $=\int u\,du=\frac{u^2}2+C$ :: 指數法則。
- $=\frac{(\ln x)^2}2+C$ :: 平方在 $\ln$ 外面，不等於 $\ln x$。

**c.**

- 令 $u=\ln x$ :: 需要 $\frac1x\,dx$，題目沒有，失敗。
- 對照 $20$ 條基本法則 :: 沒有任何一條的被積函數是 $\ln u$。
- 結論：用目前的方法算不出來 :: 要用第 8 章的分部積分。

== $\ln x$ 的反導函數其實看過線索
5.1 節算過 $\frac{d}{dx}[x\ln x]=\ln x+1$，多了一個 $1$。減掉 $x$，$\frac{d}{dx}[x\ln x-x]=\ln x$，所以答案是 $x\ln x-x+C$。這是湊出來的，不是照步驟算出來的。第 8 章會給一個不用猜的方法。

== 驗算與錯法
**驗算。** a：$\frac{1/x}{\ln x}=\frac1{x\ln x}$。b：$\frac{2\ln x}2\cdot\frac1x=\frac{\ln x}x$。c：$\ln x+x\cdot\frac1x-1=\ln x$。

**常見錯法。** c 寫成 $\frac1x+C$。那是 $\ln x$ 的**導數**，方向反了。
:::

:::warn 這一節最常見的四個錯
1. **$\frac1a$ 放錯。** $\arctan$ 和 $\text{arcsec}$ 有，$\arcsin$ 沒有。忘記的話，微分回去就看得出來。
2. **$u$ 有係數，沒有換 $dx$。** $u=3x$ 時 $dx=\frac13du$。
3. **沒配方就套公式。** 有一次項就要先配方。
4. **分子有 $x$ 還套反三角函數。** 先看分子能不能湊 $du$。
:::

:::key 5.8 的四句話
1. 根號裡「常數減平方」用 $\arcsin$，沒根號「常數加平方」用 $\arctan$，$u\sqrt{\text{平方}-\text{常數}}$ 用 $\text{arcsec}$。
2. 有一次項就先配方。$x^2$ 的係數是負的，先提負號。
3. 分子是「有 $x$ 的加常數」，拆成兩個分式。
4. 每個答案都微分回去。
:::

:::quiz 5.8 係數
$\int\frac{dx}{16+x^2}$ 是？
- [ ] $\arctan\frac x4+C$ :: 漏了 $\frac1a=\frac14$。微分回去是 $\frac4{16+x^2}$。
- [ ] $\frac1{16}\arctan\frac x{16}+C$ :: $a^2=16$，$a=4$，不是 $16$。
- [x] $\frac14\arctan\frac x4+C$ :: 對。$a=4$，前面有 $\frac1a$。
- [ ] $\ln(16+x^2)+C$ :: 分子要有 $2x$ 才能用對數法則。
:::

:::quiz 5.8 係數
$\int\frac{dx}{\sqrt{1-9x^2}}$ 是？
- [x] $\frac13\arcsin(3x)+C$ :: 對。$u=3x$，$dx=\frac13du$，$a=1$。
- [ ] $\arcsin(3x)+C$ :: 沒有換 $dx$。微分回去多了 $3$ 倍。
- [ ] $\frac19\arcsin(9x)+C$ :: $9x^2=(3x)^2$，所以 $u=3x$。
- [ ] $\arcsin\frac x3+C$ :: 這對應根號裡是 $9-x^2$。係數在 $x^2$ 上，不是在常數上。
:::

:::quiz 5.8 選方法
下列哪一個積分的答案有反三角函數？
- [ ] $\int\frac{x\,dx}{\sqrt{1-x^2}}$ :: 分子有 $x$，令 $u=1-x^2$，答案是 $-\sqrt{1-x^2}+C$。
- [ ] $\int\frac{2x\,dx}{1+x^2}$ :: 分子是分母的導數，答案是 $\ln(1+x^2)+C$。
- [ ] $\int\frac{dx}{(1+x)^2}$ :: 分母是平方，不是「常數加平方」，答案是 $-\frac1{1+x}+C$。
- [x] $\int\frac{x\,dx}{1+x^4}$ :: 對。$x^4=(x^2)^2$，令 $u=x^2$，得 $\frac12\arctan(x^2)+C$。
:::

:::quiz 5.8 配方
$\int\frac{dx}{\sqrt{6x-x^2}}$ 配方後，根號裡是？
- [ ] $(x-3)^2-9$ :: 負號沒有提好。代 $x=1$：原式是 $5$，這裡是 $-5$。
- [x] $9-(x-3)^2$ :: 對。$-(x^2-6x)=-(x-3)^2+9$，所以答案是 $\arcsin\frac{x-3}3+C$。
- [ ] $36-(x-6)^2$ :: 要取一次項係數的**一半**，$6$ 的一半是 $3$。
- [ ] $9+(x-3)^2$ :: $x^2$ 的係數是 $-1$，平方項前面應該是負號。
:::

:::quiz 5.8 兩個答案
甲算出 $\int\frac{dx}{\sqrt{1-x^2}}=\arcsin x+C$，乙算出 $-\arccos x+C$。誰對？
- [ ] 只有甲對，公式表裡寫的是 $\arcsin$ :: 公式表選 $\arcsin$ 是習慣。$-\arccos x$ 微分後也是 $\frac1{\sqrt{1-x^2}}$。
- [ ] 只有乙對 :: 甲的答案就是定理 5.19 的第 1 條。
- [x] 都對 :: 對。$\arcsin x=\frac\pi2-\arccos x$，只差常數 $\frac\pi2$，併進 $C$ 裡。
- [ ] 都不對，應該是對數 :: 被積函數沒有「分子是分母導數」的樣子。
:::

## 雙曲函數 {#hyper 5.9}

:::why
兩座電塔之間的電線只受自己的重量，垂下來的形狀看起來像拋物線，其實不是。把線上一小段的受力平衡寫下來，會得到 $y''=\frac1a\sqrt{1+(y')^2}$，其中 $a$ 是最低點的水平張力除以每公尺的重量。滿足它的函數是 $y=a\cosh\frac xa$，叫**懸鏈線**（catenary）。電線要留多長、最低點離地多高、塔頂受多大的拉力，都要用這個函數算。
:::

:::video 5.9
:::

### 用 $e^x$ 和 $e^{-x}$ 組出來

「雙曲」這個名字來自兩塊面積的比較。講義的圖 24 是半圓 $y=\sqrt{1-x^2}$ 之下的面積，圖 25 是雙曲線 $y^2-x^2=1$ 的上半支 $y=\sqrt{1+x^2}$ 之下、$-1\le x\le1$ 的面積：

$$\int_{-1}^1\sqrt{1-x^2}\,dx=\frac12\Big[x\sqrt{1-x^2}+\arcsin x\Big]_{-1}^1=\frac\pi2\approx1.571$$

$$\int_{-1}^1\sqrt{1+x^2}\,dx=\frac12\Big[x\sqrt{1+x^2}+\sinh^{-1}x\Big]_{-1}^1\approx2.296$$

兩個式子長得一樣，只是 $\arcsin$ 換成了新的函數 $\sinh^{-1}$。圓對應三角函數，雙曲線對應**雙曲函數**（hyperbolic functions）。

:::definition 5.7（雙曲函數 The hyperbolic functions）
| 函數 | 定義 | 定義域 | 值域 |
|---|---|---|---|
| $\sinh x$ | $\frac{e^x-e^{-x}}2$ | 所有實數 | 所有實數 |
| $\cosh x$ | $\frac{e^x+e^{-x}}2$ | 所有實數 | $[1,\infty)$ |
| $\tanh x$ | $\frac{\sinh x}{\cosh x}$ | 所有實數 | $(-1,1)$ |
| $\text{csch}\,x$ | $\frac1{\sinh x}$ | $x\ne0$ | $y\ne0$ |
| $\text{sech}\,x$ | $\frac1{\cosh x}$ | 所有實數 | $(0,1]$ |
| $\coth x$ | $\frac1{\tanh x}$ | $x\ne0$ | $\lvert y\rvert\gt1$ |
:::

$\sinh$ 讀作 hyperbolic sine，$\cosh$ 是 hyperbolic cosine。它們不是週期函數，和角度也沒有直接關係，本體就是指數函數。

圖形可以用加的畫出來：$\cosh x$ 的高度是 $\frac12e^x$ 加 $\frac12e^{-x}$，$\sinh x$ 是 $\frac12e^x$ 加 $-\frac12e^{-x}$。$x$ 很大時 $e^{-x}$ 幾乎是 $0$，所以兩個都貼近 $\frac12e^x$，$\tanh x$ 就靠近 $1$。

:::widget inverse_trig_hyper 兩條指數曲線疊出六個函數
選一個函數，拖動 $x$。綠色和金色是 $\frac12e^x$ 與 $\pm\frac12e^{-x}$，兩段高度接起來就是藍色的 $\sinh x$ 或 $\cosh x$。選 $\tanh$、$\text{sech}$ 等函數，看它們的漸近線和缺口。數字格裡，$\cosh^2x-\sinh^2x$ 永遠是 $1$。
:::

### 恆等式：長得像三角，正負號要小心

直接用定義展開：
$$\begin{aligned}\cosh^2x-\sinh^2x&=\left(\frac{e^x+e^{-x}}2\right)^2-\left(\frac{e^x-e^{-x}}2\right)^2\\&=\frac{e^{2x}+2+e^{-2x}}4-\frac{e^{2x}-2+e^{-2x}}4\\&=\frac44=1\end{aligned}$$

中間那個 $2$ 來自 $2\cdot e^x\cdot e^{-x}=2$。其他恆等式也都能這樣驗證：

| 三角 | 雙曲 | 差別 |
|---|---|---|
| $\cos^2x+\sin^2x=1$ | $\cosh^2x-\sinh^2x=1$ | 正變負 |
| $1+\tan^2x=\sec^2x$ | $1-\tanh^2x=\text{sech}^2x$ | 正變負 |
| $\cot^2x+1=\csc^2x$ | $\coth^2x-1=\text{csch}^2x$ | 正變負 |
| $\sin2x=2\sin x\cos x$ | $\sinh2x=2\sinh x\cosh x$ | 相同 |
| $\cos2x=\cos^2x-\sin^2x$ | $\cosh2x=\cosh^2x+\sinh^2x$ | 負變正 |

規律是：**三角恆等式裡出現兩個正弦相乘的地方，換成雙曲之後要變號**。$\tan^2$ 裡面藏了兩個正弦，所以也變號。

:::predict 點 $(\cos t,\sin t)$ 在單位圓上。點 $(\cosh t,\sinh t)$ 在哪條曲線上？
$x=\cosh t$、$y=\sinh t$ 代入 $\cosh^2t-\sinh^2t=1$，得 $x^2-y^2=1$，是雙曲線。又因為 $\cosh t\ge1$，只會在右邊那一支。這就是「雙曲」的意思。
:::

:::widget inverse_trig_conic 同一個 t，掃過同樣大的面積
第一張圖是單位圓 $x^2+y^2=1$，第二張圖是雙曲線 $x^2-y^2=1$。從 $(1,0)$ 出發，走到 $t$ 的位置，兩塊陰影的面積都是 $\frac t2$。$t$ 在圓上是角度，在雙曲線上不是角度，但是面積的意義完全一樣。
:::

### 微分與積分

:::theorem 5.20（雙曲函數的導數與積分 Derivatives and integrals of hyperbolic functions）
$u$ 是 $x$ 的可微函數，則

| 函數 | 導數 | 對應的積分 |
|---|---|---|
| $\sinh u$ | $(\cosh u)u'$ | $\int\cosh u\,du=\sinh u+C$ |
| $\cosh u$ | $(\sinh u)u'$ | $\int\sinh u\,du=\cosh u+C$ |
| $\tanh u$ | $(\text{sech}^2u)u'$ | $\int\text{sech}^2u\,du=\tanh u+C$ |
| $\coth u$ | $-(\text{csch}^2u)u'$ | $\int\text{csch}^2u\,du=-\coth u+C$ |
| $\text{sech}\,u$ | $-(\text{sech}\,u\tanh u)u'$ | $\int\text{sech}\,u\tanh u\,du=-\text{sech}\,u+C$ |
| $\text{csch}\,u$ | $-(\text{csch}\,u\coth u)u'$ | $\int\text{csch}\,u\coth u\,du=-\text{csch}\,u+C$ |
:::

:::proof 從定義微分
$$\frac{d}{dx}[\sinh x]=\frac{e^x-(-e^{-x})}2=\frac{e^x+e^{-x}}2=\cosh x$$
$$\frac{d}{dx}[\cosh x]=\frac{e^x+(-e^{-x})}2=\frac{e^x-e^{-x}}2=\sinh x$$
$\tanh x$ 用商法則：
$$\frac{\cosh x\cosh x-\sinh x\sinh x}{\cosh^2x}=\frac1{\cosh^2x}=\text{sech}^2x$$
其他三個也用商法則，最後乘連鎖律的 $u'$。
:::

:::warn 和三角函數不一樣的正負號
$(\cosh x)'=+\sinh x$，**沒有負號**；$(\cos x)'=-\sin x$ 才有。反過來，$(\text{sech}\,x)'=-\text{sech}\,x\tanh x$ **有負號**，$(\sec x)'=\sec x\tan x$ 沒有。忘記的時候看圖：$x\gt0$ 時 $\cosh x$ 往上走，$\text{sech}\,x$ 往下走。
:::

:::example ch5/5.9/1 四題微分
求導數：**a.** $\frac{d}{dx}[\sinh(x^2-3)]$　**b.** $\frac{d}{dx}[\ln(\cosh x)]$　**c.** $\frac{d}{dx}[x\sinh x-\cosh x]$　**d.** $\frac{d}{dx}[(x-1)\cosh x-\sinh x]$

== 步驟
**a.**

- $u=x^2-3,\quad u'=2x$ :: 內層。
- $(\cosh u)u'=2x\cosh(x^2-3)$ :: $\sinh$ 微分是 $\cosh$，內層照抄，再乘 $u'$。

**b.**

- $u=\cosh x,\quad u'=\sinh x$ :: 外層是 $\ln$，用 $\frac{u'}u$。
- $\frac{\sinh x}{\cosh x}=\tanh x$ :: $\cosh x\ge1$，不必擔心 $\ln$ 的定義域。

**c.**

- $(x\sinh x)'=\sinh x+x\cosh x$ :: 積法則。
- $\sinh x+x\cosh x-\sinh x$ :: 減掉 $(\cosh x)'=\sinh x$。
- $=x\cosh x$ :: 兩個 $\sinh x$ 抵消。

**d.**

- $[(x-1)\cosh x]'=\cosh x+(x-1)\sinh x$ :: 積法則，$(x-1)'=1$。
- $\cosh x+(x-1)\sinh x-\cosh x$ :: 減掉 $(\sinh x)'=\cosh x$。
- $=(x-1)\sinh x$ :: 兩個 $\cosh x$ 抵消。

== 和三角函數對照
b 的三角版本是 $\frac{d}{dx}[\ln|\cos x|]=-\tan x$。雙曲版本沒有負號，也不需要絕對值，因為 $\cosh x$ 永遠是正的。把 b 倒過來就得到 $\int\tanh x\,dx=\ln(\cosh x)+C$。

== 驗算與錯法
**驗算。** 差商（$\Delta x=0.0001$）：a 在 $x=2$ 約 $6.173$，公式 $4\cosh1\approx6.172$；b 在 $x=1$ 約 $0.7616$，公式 $\tanh1\approx0.7616$；c 在 $x=1$ 約 $1.5432$，公式 $\cosh1\approx1.5431$；d 在 $x=2$ 約 $3.6272$，公式 $\sinh2\approx3.6269$。

**常見錯法。** c 寫成 $\sinh x+x\cosh x+\sinh x$，把 $\cosh$ 的導數當成 $-\sinh$。
:::

:::example ch5/5.9/2 找相對極值
求 $f(x)=(x-1)\cosh x-\sinh x$ 的相對極值。

== 步驟
- $f'(x)=(x-1)\sinh x$ :: 上一題的 d。
- $f'(x)=0\ \Rightarrow\ x=1$ 或 $\sinh x=0$ :: 兩個因子相乘等於 $0$。
- $\sinh x=0\ \Rightarrow\ e^x=e^{-x}\ \Rightarrow\ x=0$ :: 臨界數是 $0$ 和 $1$。$f'$ 處處存在，沒有別的。
- $x\lt0$：$(x-1)\lt0$，$\sinh x\lt0$，$f'\gt0$ :: 負負得正。
- $0\lt x\lt1$：$(x-1)\lt0$，$\sinh x\gt0$，$f'\lt0$ :: 一負一正。
- $x\gt1$：兩個都是正的，$f'\gt0$ :: 遞增。
- $f(0)=(-1)\cosh0-\sinh0=-1$ :: 由增變減，$(0,-1)$ 是相對極大。
- $f(1)=0\cdot\cosh1-\sinh1=-\sinh1\approx-1.175$ :: 由減變增，$(1,-\sinh1)$ 是相對極小。

== 圖形
圖形從左下方上來，到 $(0,-1)$ 轉彎，稍微下降到 $(1,-1.175)$，再快速上升。兩個極值的高度只差 $0.175$，畫圖很容易看漏，所以要靠 $f'$ 的正負號。$x\to\infty$ 時 $f\to\infty$，$x\to-\infty$ 時 $f\to-\infty$，所以兩個都只是相對極值，不是最大或最小值。

== 驗算與錯法
**驗算。** $f(-0.1)\approx-1.0053$、$f(0.1)\approx-1.0047$，都比 $-1$ 小。$f(0.9)\approx-1.1698$、$f(1.1)\approx-1.1688$，都比 $-1.1752$ 大。

**常見錯法。** 只解 $x-1=0$，漏掉 $\sinh x=0$ 的 $x=0$。
:::

:::example ch5/5.9/4 雙曲函數的積分
求 $\int\cosh2x\,\sinh^22x\,dx$。

== 步驟
- $u=\sinh2x$ :: 被平方的那一個當 $u$，因為它的導數 $\cosh2x$ 就在旁邊。
- $du=2\cosh2x\,dx\ \Rightarrow\ \cosh2x\,dx=\frac12\,du$ :: 內層 $2x$ 的導數是 $2$。
- $\int\cosh2x\,\sinh^22x\,dx=\frac12\int u^2\,du$ :: 全部換成 $u$。
- $=\frac12\cdot\frac{u^3}3+C=\frac{\sinh^32x}6+C$ :: 指數法則，換回 $x$。

== 和三角函數同一招
$\int\cos2x\sin^22x\,dx=\frac{\sin^32x}6+C$，做法和答案的樣子完全相同。反過來，如果次方在 $\cosh$ 上，例如 $\int\sinh x\cosh^3x\,dx$，就令 $u=\cosh x$，而且 $du=\sinh x\,dx$，不會多出負號。

== 驗算與錯法
**驗算。** 微分：$\frac{3\sinh^22x\cdot2\cosh2x}6=\sinh^22x\cosh2x$。從 $0$ 積到 $\frac12$，公式給 $\frac{\sinh^31}6\approx0.2705$，數值積分也是 $0.2705$。

**常見錯法。** 漏掉 $\frac12$，寫成 $\frac{\sinh^32x}3$。內層是 $2x$，$du$ 有一個 $2$。
:::

:::widget inverse_trig_cable 懸鏈線和拋物線差多少
藍線是只受自重的電線 $y=a\cosh\frac xa$（最低點移到高度 $0$），虛線是兩端與最低點都相同的拋物線。兩座塔相距 $100$ 公尺。把 $a$ 調小，等於把線放鬆，看下垂量、線長，以及兩條曲線的差距。
:::

:::note 什麼時候是拋物線
電線的重量沿著**線長**均勻分布，所以是懸鏈線。吊橋的主纜要撐住整片橋面，重量沿著**水平方向**均勻分布，主纜自己的重量相對很小，形狀就接近拋物線。線拉得很緊時，線長和水平距離幾乎相同，兩種曲線也就幾乎重合。

驗證 $y=a\cosh\frac xa$ 滿足開頭那條方程式：$y'=\sinh\frac xa$，$y''=\frac1a\cosh\frac xa$。由 $\cosh^2-\sinh^2=1$，$\sqrt{1+(y')^2}=\sqrt{1+\sinh^2\frac xa}=\cosh\frac xa$。$\cosh$ 是正的，開根號不用加負號。
:::

### 反雙曲函數

$\sinh$、$\tanh$、$\coth$、$\text{csch}$ 都是一對一，直接有反函數。$\cosh$ 和 $\text{sech}$ 是偶函數，左右對稱，要限制在 $x\ge0$。

雙曲函數由指數做成，反過來解就會出現對數：

:::theorem 5.21（反雙曲函數 Inverse hyperbolic functions）
| 函數 | 定義域 | 值域 |
|---|---|---|
| $\sinh^{-1}x=\ln\left(x+\sqrt{x^2+1}\right)$ | 所有實數 | 所有實數 |
| $\cosh^{-1}x=\ln\left(x+\sqrt{x^2-1}\right)$ | $[1,\infty)$ | $[0,\infty)$ |
| $\tanh^{-1}x=\frac12\ln\frac{1+x}{1-x}$ | $(-1,1)$ | 所有實數 |
| $\coth^{-1}x=\frac12\ln\frac{x+1}{x-1}$ | $\lvert x\rvert\gt1$ | $y\ne0$ |
| $\text{sech}^{-1}x=\ln\frac{1+\sqrt{1-x^2}}x$ | $(0,1]$ | $[0,\infty)$ |
| $\text{csch}^{-1}x=\ln\left(\frac1x+\frac{\sqrt{1+x^2}}{\lvert x\rvert}\right)$ | $x\ne0$ | $y\ne0$ |
:::

:::proof 解二次方程式
**$\sinh^{-1}$。** 令 $y=\sinh^{-1}x$，也就是 $x=\frac{e^y-e^{-y}}2$。兩邊乘 $2e^y$ 再移項：
$$(e^y)^2-2x\,e^y-1=0$$
這是 $e^y$ 的二次方程式，公式解給 $e^y=x\pm\sqrt{x^2+1}$。$\sqrt{x^2+1}\gt|x|$，取負號會得到負數，但是 $e^y\gt0$，所以只能取正號。取 $\ln$ 就得到公式。

**$\cosh^{-1}$。** 同樣的做法得到 $e^y=x\pm\sqrt{x^2-1}$。這次兩個都是正的，而且互為倒數，對應 $y$ 和 $-y$。限制 $y\ge0$，就要 $e^y\ge1$，取正號。

**$\tanh^{-1}$。** $x=\frac{e^y-e^{-y}}{e^y+e^{-y}}=\frac{e^{2y}-1}{e^{2y}+1}$。解出 $e^{2y}=\frac{1+x}{1-x}$，取 $\ln$ 再除以 $2$。右邊要是正的，所以 $-1\lt x\lt1$。
:::

代數字看看：$\sinh^{-1}1=\ln(1+\sqrt2)\approx0.8814$，$\cosh^{-1}2=\ln(2+\sqrt3)\approx1.3170$，$\tanh^{-1}\frac12=\frac12\ln3\approx0.5493$。

:::theorem 5.22（反雙曲函數的微分與積分 Differentiation and integration involving inverse hyperbolic functions）
$u$ 是 $x$ 的可微函數，則

| 函數 | 導數 | 函數 | 導數 |
|---|---|---|---|
| $\sinh^{-1}u$ | $\frac{u'}{\sqrt{u^2+1}}$ | $\cosh^{-1}u$ | $\frac{u'}{\sqrt{u^2-1}}$ |
| $\tanh^{-1}u$ | $\frac{u'}{1-u^2}$ | $\coth^{-1}u$ | $\frac{u'}{1-u^2}$ |
| $\text{sech}^{-1}u$ | $\frac{-u'}{u\sqrt{1-u^2}}$ | $\text{csch}^{-1}u$ | $\frac{-u'}{\lvert u\rvert\sqrt{1+u^2}}$ |

$\cosh^{-1}u$ 用在 $u\gt1$，$\text{sech}^{-1}u$ 用在 $0\lt u\lt1$，$\tanh^{-1}u$ 用在 $|u|\lt1$，$\coth^{-1}u$ 用在 $|u|\gt1$，$\text{csch}^{-1}u$ 用在 $u\ne0$。

$a\gt0$ 時，對應的積分寫成對數：
1. $\int\frac{du}{\sqrt{u^2\pm a^2}}=\ln\left|u+\sqrt{u^2\pm a^2}\right|+C$
2. $\int\frac{du}{a^2-u^2}=\frac1{2a}\ln\left|\frac{a+u}{a-u}\right|+C$
3. $\int\frac{du}{u\sqrt{a^2\pm u^2}}=-\frac1a\ln\frac{a+\sqrt{a^2\pm u^2}}{|u|}+C$
:::

:::proof 第 1 個積分
令 $w=u+\sqrt{u^2\pm a^2}$。
$$\frac{dw}{du}=1+\frac u{\sqrt{u^2\pm a^2}}=\frac{\sqrt{u^2\pm a^2}+u}{\sqrt{u^2\pm a^2}}=\frac w{\sqrt{u^2\pm a^2}}$$
所以 $\frac{d}{du}\ln|w|=\frac1w\cdot\frac{dw}{du}=\frac1{\sqrt{u^2\pm a^2}}$。

取加號時 $w$ 一定是正的，絕對值可以省。取減號而且 $u\lt-a$ 時，$w$ 是負的，絕對值不能省。
:::

$\tanh^{-1}u$ 和 $\coth^{-1}u$ 的導數公式一樣，但是定義域不重疊：$|u|\lt1$ 用 $\tanh^{-1}$，$|u|\gt1$ 用 $\coth^{-1}$。積分第 2 條的絕對值把兩種情形合在一起，所以寫成對數比較省事。

:::key 反三角還是反雙曲
差別只在正負號：

| 被積函數 | 答案 |
|---|---|
| $\frac1{\sqrt{a^2-u^2}}$ | $\arcsin\frac ua+C$ |
| $\frac1{\sqrt{u^2+a^2}}$ 或 $\frac1{\sqrt{u^2-a^2}}$ | $\ln\left\lvert u+\sqrt{u^2\pm a^2}\right\rvert+C$ |
| $\frac1{a^2+u^2}$ | $\frac1a\arctan\frac ua+C$ |
| $\frac1{a^2-u^2}$ | $\frac1{2a}\ln\left\lvert\frac{a+u}{a-u}\right\rvert+C$ |
| $\frac1{u\sqrt{u^2-a^2}}$ | $\frac1a\text{arcsec}\frac{\lvert u\rvert}a+C$ |
| $\frac1{u\sqrt{a^2\pm u^2}}$ | $-\frac1a\ln\frac{a+\sqrt{a^2\pm u^2}}{\lvert u\rvert}+C$ |
:::

:::example ch5/5.9/6 反雙曲函數的微分
求導數：**a.** $\frac{d}{dx}[\sinh^{-1}(2x)]$　**b.** $\frac{d}{dx}[\tanh^{-1}(x^3)]$

== 步驟
**a.**

- $u=2x,\quad u'=2$ :: 內層。
- $\frac{u'}{\sqrt{u^2+1}}=\frac2{\sqrt{(2x)^2+1}}=\frac2{\sqrt{4x^2+1}}$ :: 定理 5.22。

**b.**

- $u=x^3,\quad u'=3x^2$ :: 內層。
- $\frac{u'}{1-u^2}=\frac{3x^2}{1-(x^3)^2}=\frac{3x^2}{1-x^6}$ :: $(x^3)^2=x^6$。
- 只在 $|x|\lt1$ 成立 :: $\tanh^{-1}$ 的定義域要求 $|x^3|\lt1$。

== 用對數形式再做一次
a：$\sinh^{-1}(2x)=\ln\left(2x+\sqrt{4x^2+1}\right)$。微分得
$$\frac{2+\frac{4x}{\sqrt{4x^2+1}}}{2x+\sqrt{4x^2+1}}=\frac2{\sqrt{4x^2+1}}\cdot\frac{\sqrt{4x^2+1}+2x}{2x+\sqrt{4x^2+1}}=\frac2{\sqrt{4x^2+1}}$$
答案一樣，但是公式快很多。

== 驗算與錯法
**驗算。** 差商（$\Delta x=0.0001$）：a 在 $x=1$ 約 $0.8944$，公式 $\frac2{\sqrt5}\approx0.8944$。b 在 $x=0.5$ 約 $0.7621$，公式 $\frac{0.75}{1-1/64}\approx0.7619$。

**常見錯法。** 把 $\sinh^{-1}$ 和 $\arcsin$ 弄混，根號裡寫成 $1-4x^2$。$\sinh^{-1}$ 對所有實數都有定義，根號裡不可能變成負的，所以一定是加號。
:::

:::example ch5/5.9/7 用反雙曲函數積分
求 **a.** $\int\frac{dx}{x\sqrt{4-9x^2}}$　**b.** $\int\frac{dx}{5-4x^2}$

== 步驟
**a.**

- $4=2^2,\quad9x^2=(3x)^2$ :: 根號裡「常數減平方」，外面還有一個 $x$，用第 3 個積分公式。
- $u=3x,\quad a=2,\quad\frac{dx}x=\frac{du/3}{u/3}=\frac{du}u$ :: 兩個 $\frac13$ 約掉。
- $\int\frac{dx}{x\sqrt{4-9x^2}}=\int\frac{du}{u\sqrt{2^2-u^2}}$ :: 完全符合公式，取減號。
- $=-\frac12\ln\frac{2+\sqrt{4-9x^2}}{|3x|}+C$ :: $\frac1a=\frac12$，前面有負號。

**b.**

- $5=(\sqrt5)^2,\quad4x^2=(2x)^2$ :: 沒有根號，「常數減平方」，用第 2 個積分公式。
- $u=2x,\quad a=\sqrt5,\quad dx=\frac12\,du$ :: 這題的 $\frac12$ 不會約掉。
- $\int\frac{dx}{5-4x^2}=\frac12\int\frac{du}{(\sqrt5)^2-u^2}$ :: 常數提出來。
- $=\frac12\cdot\frac1{2\sqrt5}\ln\left|\frac{\sqrt5+2x}{\sqrt5-2x}\right|+C$ :: 公式的 $\frac1{2a}$。
- $=\frac1{4\sqrt5}\ln\left|\frac{\sqrt5+2x}{\sqrt5-2x}\right|+C$ :: 合併係數。

== 和 5.8 節比較
| 這一題 | 5.8 節的親戚 |
|---|---|
| $\int\frac{dx}{x\sqrt{4-9x^2}}$，對數 | $\int\frac{dx}{x\sqrt{4x^2-9}}$，$\text{arcsec}$ |
| $\int\frac{dx}{5-4x^2}$，對數 | $\int\frac{dx}{2+9x^2}$，$\arctan$ |

只差一個正負號，答案從反三角函數變成對數。先看清楚哪一項是減的。

== 驗算與錯法
**驗算。** a 取 $x=0.5$：被積函數 $\frac1{0.5\sqrt{1.75}}\approx1.5119$，答案的差商也約 $1.5119$；$x=-0.5$ 時兩個都約 $-1.5119$，所以絕對值是需要的。b 取 $x=1$：被積函數 $1$，差商約 $1.0004$；$x=2$（在 $\frac{\sqrt5}2\approx1.118$ 的右邊）：被積函數 $-\frac1{11}\approx-0.0909$，差商約 $-0.0909$。

**常見錯法。** a 看到「常數減平方」的根號就寫 $\arcsin$。根號外面多一個 $x$，公式就換了。
:::

:::key 5.9 的四句話
1. $\cosh x=\frac{e^x+e^{-x}}2$，$\sinh x=\frac{e^x-e^{-x}}2$，忘了任何公式都可以從這裡重推。
2. $\cosh^2x-\sinh^2x=1$，中間是減號。
3. $(\cosh x)'=\sinh x$，沒有負號。
4. 反雙曲函數就是對數。寫之前先確認定義域。
:::

:::quiz 5.9 求值
$\cosh(\ln2)$ 是？
- [x] $\frac54$ :: 對。$\frac{e^{\ln2}+e^{-\ln2}}2=\frac{2+1/2}2=\frac54$。
- [ ] $\frac34$ :: 這是 $\sinh(\ln2)$，中間用了減號。
- [ ] $2$ :: 只看 $e^{\ln2}$，忘了 $e^{-\ln2}$ 和除以 $2$。
- [ ] $0$ :: $e^{-\ln2}=\frac12$，不是 $-2$。而且 $\cosh x\ge1$，不可能是 $0$。
:::

:::quiz 5.9 恆等式
$\cosh x=\frac53$，$x\gt0$，$\sinh x$ 是？
- [ ] $\frac{\sqrt{34}}3$ :: 用成了 $\sinh^2x=\cosh^2x+1$。正確是 $\sinh^2x=\cosh^2x-1$。
- [ ] $-\frac43$ :: 大小對了，但是 $x\gt0$ 時 $e^x\gt e^{-x}$，$\sinh x$ 是正的。
- [ ] 不存在，因為 $\frac53\gt1$ :: $\cos x$ 才不能超過 $1$。$\cosh x\ge1$，$\frac53$ 完全沒問題。
- [x] $\frac43$ :: 對。$\frac{25}9-1=\frac{16}9$，取正根。
:::

:::quiz 5.9 微分
$\frac{d}{dx}[\cosh(3x)]$ 是？
- [ ] $-3\sinh(3x)$ :: 負號是 $\cos$ 才有的。$\cosh$ 微分沒有負號。
- [ ] $\sinh(3x)$ :: 漏乘內層導數 $3$。
- [x] $3\sinh(3x)$ :: 對。外層變 $\sinh$，再乘內層的 $3$。
- [ ] $3\cosh(3x)$ :: $e^{3x}$ 微分才是自己的 $3$ 倍，$\cosh$ 會變成 $\sinh$。
:::

:::quiz 5.9 反雙曲函數
$\tanh^{-1}x$ 的定義域是？
- [ ] 所有實數 :: 這是 $\sinh^{-1}$ 的。$\tanh$ 的值域只有 $(-1,1)$，反函數的輸入就只有這些。
- [x] $-1\lt x\lt1$ :: 對。$\frac{1+x}{1-x}$ 也只有在這裡是正的，$\ln$ 才有意義。
- [ ] $x\ge1$ :: 這是 $\cosh^{-1}$ 的定義域。
- [ ] $-1\le x\le1$ :: 端點不行。$x=1$ 分母是 $0$，$x=-1$ 要取 $\ln0$。
:::

:::quiz 5.9 選公式
$\int\frac{dx}{\sqrt{x^2+4}}$ 是？
- [ ] $\arcsin\frac x2+C$ :: 要「常數減平方」$\sqrt{4-x^2}$ 才是 $\arcsin$。
- [ ] $\frac12\arctan\frac x2+C$ :: 這是沒有根號的 $\int\frac{dx}{x^2+4}$。
- [ ] $\sqrt{x^2+4}+C$ :: 這要分子有 $x$，才能令 $u=x^2+4$。
- [x] $\ln\left(x+\sqrt{x^2+4}\right)+C$ :: 對。定理 5.22 第 1 個積分，取加號，$a=2$。
:::

## 考古題練習 {#exams}

先自己寫，再對答案。極限題動筆前先寫型態，積分題算完先微分回去。這裡收錄的考古題沒有考到 5.9 節，那一節以講義例題為主。

### 不定型與羅必達法則

:::exam c1-2025-final-1c 最基本的一題

== 步驟
- 代 $x=3$：$1-\sqrt1=0$，$9-9=0$ :: $\frac00$ 型。
- 分子的導數是 $-\frac1{2\sqrt{x-2}}$ :: $(x-2)^{1/2}$ 微分，前面有負號。
- 分母的導數是 $2x$ :: 冪次微分。
- $\lim_{x\to3^+}\frac{-1/(2\sqrt{x-2})}{2x}=\frac{-1/2}6=-\frac1{12}$ :: 直接代 $x=3$。

== 驗算與錯法
**驗算。** 換方法，用有理化：上下同乘 $1+\sqrt{x-2}$，分子變成 $1-(x-2)=-(x-3)$，和 $x^2-9=(x-3)(x+3)$ 約分，剩下 $\frac{-1}{(x+3)(1+\sqrt{x-2})}\to\frac{-1}{6\cdot2}=-\frac1{12}$。

**常見錯法。** 分子的負號漏掉，得到 $\frac1{12}$。$x$ 比 $3$ 大一點時分子是負的、分母是正的，答案不可能是正的。
:::

:::exam c1-2025-final-1a 乘積先變成分式

== 步驟
- $e^x-1\to0$，$\cot x\to\infty$ :: $0\cdot\infty$ 型，不能直接用。
- $(e^x-1)\cot x=\frac{e^x-1}{\tan x}$ :: $\cot x=\frac1{\tan x}$，搬到分母，變成 $\frac00$ 型。
- $\lim_{x\to0^+}\frac{e^x-1}{\tan x}=\lim_{x\to0^+}\frac{e^x}{\sec^2x}$ :: 各自微分。
- $=\frac{1}{1}=1$ :: $e^0=1$，$\sec^20=1$。

== 驗算與錯法
**驗算。** $x=0.1,0.01,0.001$ 時，值是 $1.0482$、$1.0050$、$1.0005$。

**常見錯法。** 改搬 $e^x-1$，寫成 $\frac{\cot x}{1/(e^x-1)}$。這是合法的 $\frac\infty\infty$ 型，但是微分後變得很複雜。先選簡單的搬。
:::

:::exam c1-2025-q2-1a 通分，用兩次

== 步驟
- $\frac{2x}{x-1}\to\infty$，$\frac2{\ln x}\to\infty$ :: $\infty-\infty$ 型。
- $\frac{2x}{x-1}-\frac2{\ln x}=\frac{2x\ln x-2(x-1)}{(x-1)\ln x}$ :: 通分。代 $x=1$，上下都是 $0$，$\frac00$ 型。
- 分子的導數：$2\ln x+2x\cdot\frac1x-2=2\ln x$ :: 積法則，$+2$ 和 $-2$ 抵消。
- 分母的導數：$\ln x+\frac{x-1}x$ :: 積法則。
- $\lim_{x\to1^+}\frac{2\ln x}{\ln x+\frac{x-1}x}$ $=\lim_{x\to1^+}\frac{2x\ln x}{x\ln x+x-1}$ :: 上下同乘 $x$。代 $x=1$ 還是 $\frac00$，要再用一次。
- $=\lim_{x\to1^+}\frac{2\ln x+2}{\ln x+1+1}$ :: 各自微分，$(x\ln x)'=\ln x+1$。
- $=\frac{0+2}{0+2}=1$ :: 可以代入了。

== 驗算與錯法
**驗算。** $x=1.1,1.01,1.001$ 時，值是 $1.0159$、$1.0017$、$1.0002$。

**常見錯法。** 第一次微分後沒有再檢查型態，把 $\frac00$ 當成 $0$ 或「不存在」。
:::

:::exam c1-2025-q2-1b 取對數，記得還原

== 步驟
- $\cos x\to1$，$\frac1{x^2}\to\infty$ :: $1^\infty$ 型。
- 令 $y=(\cos x)^{1/x^2}$，$\ln y=\frac{\ln(\cos x)}{x^2}$ :: 取對數，指數搬下來。$x$ 靠近 $0$ 時 $\cos x\gt0$。$\frac00$ 型。
- $\lim_{x\to0}\ln y=\lim_{x\to0}\frac{-\tan x}{2x}$ :: $(\ln\cos x)'=\frac{-\sin x}{\cos x}=-\tan x$。代 $0$ 還是 $\frac00$。
- $=\lim_{x\to0}\frac{-\sec^2x}2=-\frac12$ :: 再用一次。
- $\lim_{x\to0}y=e^{-1/2}=\frac1{\sqrt e}$ :: 還原。

== 驗算與錯法
**驗算。** $x=0.5,0.1,0.01$ 時，$y$ 是 $0.5931$、$0.6060$、$0.6065$，而 $e^{-1/2}\approx0.6065$。$x$ 換成負的，值相同，所以左右極限一樣。

**常見錯法。** 答 $-\frac12$。底數和次方都是正的式子，極限不會是負數，看到負數就知道忘了還原。
:::

:::exam c1-2025-q2-1c 用羅必達法則會繞圈子

== 步驟
- 分子、分母都 $\to\infty$ :: $\frac\infty\infty$ 型，可以用羅必達法則，但是先看會發生什麼事。
- 各自微分：$\frac{e^x-e^{-x}}{e^x+e^{-x}}$ :: 分子分母互換了。再微分一次又回到原題，永遠算不完。
- 上下同除 $e^x$：$\frac{e^x+e^{-x}}{e^x-e^{-x}}=\frac{1+e^{-2x}}{1-e^{-2x}}$ :: 除以最大的那一項，$\frac{e^{-x}}{e^x}=e^{-2x}$。
- $\lim_{x\to\infty}\frac{1+e^{-2x}}{1-e^{-2x}}=\frac{1+0}{1-0}=1$ :: $e^{-2x}\to0$。

== 驗算與錯法
**驗算。** 這個函數就是 5.9 節的 $\coth x$。$x=1,3,5$ 時是 $1.3130$、$1.0050$、$1.0001$，靠近 $1$。

**常見錯法。** 因為繞圈子就說極限不存在。法則沒有結論，只代表要換方法。
:::

:::exam c1-2025-final-1d 分子是一個積分

== 步驟
- $\sqrt{1+t^4}\ge1$，所以 $\int_0^x\sqrt{1+t^4}\,dt\ge x\to\infty$ :: 分子 $\to\infty$，分母 $x^3\to\infty$，$\frac\infty\infty$ 型。
- $\frac{d}{dx}\int_0^x\sqrt{1+t^4}\,dt=\sqrt{1+x^4}$ :: 微積分第二基本定理（4.4 節），不必真的積出來。
- 原式 $=\lim_{x\to\infty}\frac{\sqrt{1+x^4}}{3x^2}$ :: 各自微分。
- $=\lim_{x\to\infty}\frac{\sqrt{1/x^4+1}}3$ :: 上下同除 $x^2$，搬進根號變成 $x^4$。
- $=\frac13$ :: $\frac1{x^4}\to0$。

== 驗算與錯法
**驗算。** 用數值積分，$x=2,5,10$ 時比值是 $0.4567$、$0.3424$、$0.3345$，往 $0.3333$ 靠近。

**常見錯法。** 想先把 $\int\sqrt{1+t^4}\,dt$ 積出來。它沒有初等的反導函數，這題要的只是它的導數。
:::

:::exam c1-2024-q2-1a 上下都是積分

== 步驟
- $x\to0^+$ 時，兩個積分的上限 $x^2\to0$ :: 積分都 $\to0$，$\frac00$ 型。
- 分子的導數：$\left(\sin\sqrt{x^2}-\sqrt{x^2}\right)\cdot2x$ :: 第二基本定理加連鎖律，上限 $x^2$ 的導數是 $2x$。
- $=(\sin x-x)\cdot2x$ :: $x\gt0$，$\sqrt{x^2}=x$。
- 分母的導數：$(\tan x-x)\cdot2x$ :: 同樣的做法。
- 原式 $=\lim_{x\to0^+}\frac{\sin x-x}{\tan x-x}$ :: 約掉 $2x$。代 $0$ 是 $\frac00$。
- $=\lim_{x\to0^+}\frac{\cos x-1}{\sec^2x-1}$ :: 再各自微分，還是 $\frac00$。
- $=\lim_{x\to0^+}\frac{-(1-\cos x)}{\tan^2x}$ :: $\sec^2x-1=\tan^2x$，先化簡。
- $=\lim_{x\to0^+}\frac{-(1-\cos x)\cos^2x}{(1-\cos x)(1+\cos x)}$ :: $\tan^2x=\frac{\sin^2x}{\cos^2x}$，$\sin^2x=1-\cos^2x$ 再因式分解。
- $=\lim_{x\to0^+}\frac{-\cos^2x}{1+\cos x}=-\frac12$ :: 約掉 $1-\cos x$，代入。

== 驗算與錯法
**驗算。** 用數值積分算原來的比值，$x=0.5,0.1,0.01$ 時是 $-0.4599$、$-0.4984$、$-0.5000$。

**常見錯法。** 微分積分時漏乘上限的導數 $2x$。這題上下都漏，剛好約掉，答案還是對的，換一題就會錯。
:::

:::exam c1-2024-q2-1d 不是分式，先提出因式

== 步驟
- $e^x\to\infty$，$x^2\to\infty$ :: $\infty-\infty$ 型。沒有分母可以通分。
- $e^x-x^2=x^2\left(\frac{e^x}{x^2}-1\right)$ :: 提出 $x^2$，讓比值出現。
- $\lim_{x\to\infty}\frac{e^x}{x^2}=\lim_{x\to\infty}\frac{e^x}{2x}$ :: $\frac\infty\infty$ 型，各自微分。還是 $\frac\infty\infty$。
- $=\lim_{x\to\infty}\frac{e^x}2=\infty$ :: 再用一次。
- $x^2\to\infty$，括號 $\to\infty$，乘積 $\to\infty$ :: $\infty\cdot\infty$ 不是不定型。極限是 $\infty$（沒有有限的極限）。

== 驗算與錯法
**驗算。** $x=2,5,10$ 時，$e^x-x^2$ 是 $3.39$、$123.4$、$21926.5$，越來越快。

**常見錯法。** 直接寫 $\infty-\infty=0$。或者寫 $e^x$ 比較大所以是 $\infty$，卻沒有說明大多少。比值 $\frac{e^x}{x^2}\to\infty$ 才是理由。
:::

:::exam c1-2024-final-1a $0^0$ 型，答案不是 1

== 步驟
- $\sin x\to0^+$，$\ln x\to-\infty$，所以 $\frac1{\ln x}\to0$ :: $0^0$ 型。
- 令 $y=(\sin x)^{1/\ln x}$，$\ln y=\frac{\ln(\sin x)}{\ln x}$ :: 取對數。上下都 $\to-\infty$，可以用羅必達法則。
- $\lim_{x\to0^+}\ln y=\lim_{x\to0^+}\frac{\cot x}{1/x}$ :: $(\ln\sin x)'=\cot x$，$(\ln x)'=\frac1x$。
- $=\lim_{x\to0^+}\frac{x\cos x}{\sin x}$ :: 整理成 $\frac x{\sin x}\cdot\cos x$。
- $=1\cdot1=1$ :: $\lim_{x\to0}\frac{\sin x}x=1$（1.3 節）。
- $\lim_{x\to0^+}y=e^1=e$ :: 還原。

== 驗算與錯法
**驗算。** $x=0.1,0.01,0.001$ 時，$y$ 是 $2.7203$、$2.7183$、$2.7183$，而 $e\approx2.7183$。

**常見錯法。** 看到 $0^0$ 就答 $1$。例題 6 的 $0^0$ 剛好是 $1$，這題是 $e$。型態相同，答案不同，這就是「不定」。
:::

### 反三角函數的微分

:::exam c1-2025-final-4a 三種函數各一項

== 步驟
- $\frac{d}{dx}\left[5^{3x}\right]=(\ln5)5^{3x}\cdot3$ :: 底數是常數，用 $a^u$ 的公式，$u=3x$。
- $\frac{d}{dx}\left[\sin^{-1}(e^{-x})\right]=\frac{u'}{\sqrt{1-u^2}}$ :: $\sin^{-1}$ 就是 $\arcsin$，$u=e^{-x}$。
- $u'=-e^{-x},\quad u^2=e^{-2x}$ :: 內層的導數有負號。
- 第二項 $=\frac{-e^{-x}}{\sqrt{1-e^{-2x}}}$ :: 代入。第三項的 $\log_3x$ 要求 $x\gt0$，這時 $e^{-x}\lt1$，根號裡是正的。
- $\frac{d}{dx}\left[\log_3x\right]=\frac1{(\ln3)x}$ :: 一般底數的對數微分，5.5 節。
- $f'(x)=3(\ln5)5^{3x}-\frac{e^{-x}}{\sqrt{1-e^{-2x}}}+\frac1{(\ln3)x}$ :: 三項相加。

== 驗算與錯法
**驗算。** $x=1$：三項是 $603.539$、$-0.396$、$0.910$，合計約 $604.05$。差商（$\Delta x=0.00001$）約 $604.07$，相對誤差不到萬分之一。

**常見錯法。** 把 $\sin^{-1}(e^{-x})$ 當成 $\frac1{\sin(e^{-x})}$ 去微分。上標 $-1$ 寫在函數名稱上，是反函數。
:::

:::exam c1-2023-q2-5 隱函數的切線

== 步驟
- 代 $(0,0)$：$\tan^{-1}0=0$，$\sin^{-1}0=0$ :: 點在曲線上。
- 左邊微分：$\frac{(xy)'}{1+(xy)^2}=\frac{y+xy'}{1+x^2y^2}$ :: $\arctan u$，$u=xy$ 用積法則，$y$ 是 $x$ 的函數。
- 右邊微分：$\frac{(x+y)'}{\sqrt{1-(x+y)^2}}=\frac{1+y'}{\sqrt{1-(x+y)^2}}$ :: $\arcsin u$，$u=x+y$。
- 代入 $x=0,\ y=0$：$\frac{0+0}1=\frac{1+y'}1$ :: 微分完馬上代點，不必先解出 $y'$。
- $y'=-1$ :: 切線斜率。
- $y-0=-1(x-0)\ \Rightarrow\ y=-x$ :: 點斜式。

== 驗算與錯法
**驗算。** 在原方程式代 $x=0.01$，用牛頓法解出 $y\approx-0.010101$，斜率約 $-1.01$，和 $-1$ 相符。

**常見錯法。** 左邊的 $(xy)'$ 寫成 $y'$ 或 $xy'$。兩個都是變數，要用積法則。
:::

:::exam c1-2023-q2-3 用均值定理證明不等式

== 步驟
- $a=0$ 時三個數都是 $0$，等號成立 :: 均值定理要有長度大於 $0$ 的區間，先分開處理。
- $a\gt0$，令 $f(x)=\tan^{-1}x$，在 $[0,a]$ 連續、在 $(0,a)$ 可微 :: 均值定理（3.2 節）的條件都滿足。
- 存在 $c\in(0,a)$，使 $\frac{\tan^{-1}a-\tan^{-1}0}{a-0}=\frac1{1+c^2}$ :: $f'(x)=\frac1{1+x^2}$。
- $\frac{\tan^{-1}a}a=\frac1{1+c^2}$ :: $\tan^{-1}0=0$。
- $0\lt c\lt a\ \Rightarrow\ 1\lt1+c^2\lt1+a^2$ :: 正數平方保持大小順序。
- $\frac1{1+a^2}\lt\frac{\tan^{-1}a}a\lt1$ :: 取倒數，不等號反向，再把中間換掉。
- $\frac a{1+a^2}\lt\tan^{-1}a\lt a$ :: 同乘 $a\gt0$。連同 $a=0$ 的情形，得證。

== 驗算與錯法
**驗算。** $a=1$：$0.5\lt0.7854\lt1$。$a=0.1$：$0.0990\lt0.0997\lt0.1$。$a=5$：$0.1923\lt1.3734\lt5$。

**常見錯法。** 只代幾個 $a$ 就說成立。題目要求對**所有** $a\ge0$，要用均值定理把 $c$ 的範圍變成不等式。
:::

### 反三角函數的積分

:::exam c1-2025-final-5f 配方，用 arcsin

== 步驟
- $5-4x-x^2=-(x^2+4x)+5$ :: $x^2$ 的係數是負的，先提出負號。
- $=-[(x+2)^2-4]+5$ :: $4$ 的一半是 $2$，平方是 $4$。
- $=9-(x+2)^2$ :: 負號乘回去，$4+5=9$。
- $\int\frac{dx}{\sqrt{3^2-(x+2)^2}}$ :: 「常數減平方」，$u=x+2$，$du=dx$，$a=3$。
- $=\sin^{-1}\frac{x+2}3+C$ :: 前面沒有 $\frac13$。

== 驗算與錯法
**驗算。** 微分：$\frac{1/3}{\sqrt{1-(x+2)^2/9}}=\frac1{\sqrt{9-(x+2)^2}}=\frac1{\sqrt{5-4x-x^2}}$。

**常見錯法。** 配方時負號沒有乘到 $-4$，得到 $1-(x+2)^2$。代 $x=0$ 檢查：原式是 $5$，$9-4=5$ 才對。
:::

:::exam c1-2025-final-5e 分母的四次方是平方的平方

== 步驟
- $\sin^4\theta=(\sin^2\theta)^2$ :: 分母是「$1$ 加平方」，可能是 $\arctan$。
- $u=\sin^2\theta,\quad du=2\sin\theta\cos\theta\,d\theta$ :: 分子剛好是 $\frac12du$。
- $\int\frac{\sin\theta\cos\theta}{1+\sin^4\theta}\,d\theta=\frac12\int\frac{du}{1+u^2}$ :: 換成 $u$。
- $=\frac12\tan^{-1}u+C=\frac12\tan^{-1}(\sin^2\theta)+C$ :: 第 2 條，$a=1$。

== 驗算與錯法
**驗算。** 微分：$\frac12\cdot\frac{2\sin\theta\cos\theta}{1+(\sin^2\theta)^2}=\frac{\sin\theta\cos\theta}{1+\sin^4\theta}$。

**常見錯法。** 令 $u=1+\sin^4\theta$，想用對數法則。$du=4\sin^3\theta\cos\theta\,d\theta$，分子沒有 $\sin^3\theta$，湊不出來。
:::

:::exam c1-2025-q2-5d 令 u 等於整個 arctan

== 步驟
- $u=\tan^{-1}\frac x2$ :: 分母 $4+x^2$ 是它的導數的一部分。
- $du=\frac{1/2}{1+(x/2)^2}\,dx$ :: 內層 $\frac x2$ 的導數是 $\frac12$。
- $=\frac2{4+x^2}\,dx$ :: 上下同乘 $4$。
- $\frac4{4+x^2}\,dx=2\,du$ :: 比較係數。
- $\int2u\,du=u^2+C$ :: 指數法則。
- $=\left(\tan^{-1}\frac x2\right)^2+C$ :: 換回 $x$。

== 驗算與錯法
**驗算。** 微分：$2\tan^{-1}\frac x2\cdot\frac2{4+x^2}=\frac{4\tan^{-1}(x/2)}{4+x^2}$。

**常見錯法。** 把 $\int\frac{dx}{4+x^2}$ 先算成 $\frac12\tan^{-1}\frac x2$，再乘上原來的 $4\tan^{-1}\frac x2$，得到兩倍的答案。乘積的積分不是積分的乘積。
:::

:::exam c1-2025-q2-5a 根號相乘，先換一個

== 步驟
- $u=\sqrt{x+1},\quad du=\frac{dx}{2\sqrt{x+1}}$ :: 題目裡有 $\frac1{2\sqrt{x+1}}$，剛好是 $du$。
- $x=u^2-1\ \Rightarrow\ 3-x=4-u^2$ :: 另一個根號也換成 $u$。
- $x=0\to u=1,\qquad x=1\to u=\sqrt2$ :: 換上下限。
- $\int_1^{\sqrt2}\frac{du}{\sqrt{4-u^2}}$ :: 「常數減平方」，$a=2$。
- $=\left[\sin^{-1}\frac u2\right]_1^{\sqrt2}=\sin^{-1}\frac{\sqrt2}2-\sin^{-1}\frac12$ :: 第 1 條。
- $=\frac\pi4-\frac\pi6=\frac\pi{12}\approx0.262$ :: 特殊角。

== 驗算與錯法
**驗算。** 被積函數在 $x=0$ 是 $\frac1{2\sqrt3}\approx0.289$，在 $x=1$ 是 $\frac1{2\sqrt2\sqrt2}=0.25$，寬度是 $1$，面積約 $0.26$，合理。也可以把 $(3-x)(x+1)$ 乘開成 $4-(x-1)^2$，直接得到 $\frac12\left[\sin^{-1}\frac{x-1}2\right]_0^1=\frac\pi{12}$。

**常見錯法。** 換成 $u$ 之後還代 $0$ 和 $1$，得到 $\frac\pi6$。
:::

:::exam c1-2025-q2-5e 正弦藏在裡面

== 步驟
- $u=\sin x,\quad du=\cos x\,dx$ :: 分子有 $\cos x\,dx$。
- $x=\frac\pi3\to u=\frac{\sqrt3}2,\qquad x=\frac\pi2\to u=1$ :: 換上下限。
- $\int_{\sqrt3/2}^1\frac{du}{u\sqrt{u^2-\left(\frac12\right)^2}}$ :: 「$u$ 乘根號，平方減常數」，第 3 條，$a=\frac12$。
- $=\left[2\sec^{-1}(2|u|)\right]_{\sqrt3/2}^1$ :: $\frac1a=2$，$\frac{|u|}a=2|u|$。
- $=2\sec^{-1}2-2\sec^{-1}\sqrt3$ :: 代入。
- $=\frac{2\pi}3-2\sec^{-1}\sqrt3\approx0.184$ :: $\sec\frac\pi3=2$；$\sec^{-1}\sqrt3$ 不是特殊角，$\cos^{-1}\frac1{\sqrt3}\approx0.9553$。

== 驗算與錯法
**驗算。** 對原來的被積函數做數值積分，也得到約 $0.1838$。

**常見錯法。** $\frac1a$ 寫成 $\frac12$。$a=\frac12$ 時 $\frac1a=2$。
:::

:::exam c1-2025-q2-2b 黎曼和變成 arctan

== 步驟
- $\Delta x=\frac1n,\quad x_i=\frac in$ :: 把 $[0,1]$ 切成 $n$ 等份，取右端點。
- $\frac{i^2}{n^2}=x_i^2$，被加的是 $\frac1{1+x_i^2}\Delta x$ :: 認出 $f(x)=\frac1{1+x^2}$。
- 極限 $=\int_0^1\frac{dx}{1+x^2}$ :: $f$ 連續，黎曼和的極限就是定積分（4.3 節）。
- $=\left[\tan^{-1}x\right]_0^1=\frac\pi4-0=\frac\pi4$ :: 第 2 條，$a=1$。

== 驗算與錯法
**驗算。** 直接加：$n=10$ 得 $0.7600$，$n=100$ 得 $0.7829$，$n=1000$ 得 $0.7851$，靠近 $\frac\pi4\approx0.7854$。$f$ 遞減，右端點和都偏小，方向也對。

**常見錯法。** 反導函數寫成 $\ln(1+x^2)$。分子沒有 $2x$。
:::

:::exam c1-2024-q2-3b 令 u 等於整個根號

== 步驟
- $u=\sqrt{e^t-3}\ \Rightarrow\ e^t=u^2+3$ :: 把根號整個換掉。
- $e^t\,dt=2u\,du\ \Rightarrow\ dt=\frac{2u}{u^2+3}\,du$ :: 兩邊微分，再除以 $e^t=u^2+3$。
- $\int\sqrt{e^t-3}\,dt=\int\frac{2u^2}{u^2+3}\,du$ :: $u\cdot\frac{2u}{u^2+3}$。
- $=\int\left(2-\frac6{u^2+3}\right)du$ :: 分子次數沒有比分母小，先除：$2u^2=2(u^2+3)-6$。
- $=2u-6\cdot\frac1{\sqrt3}\tan^{-1}\frac u{\sqrt3}+C$ :: 第 2 條，$a=\sqrt3$。
- $=2\sqrt{e^t-3}-2\sqrt3\tan^{-1}\sqrt{\frac{e^t-3}3}+C$ :: $\frac6{\sqrt3}=2\sqrt3$，換回 $t$。

== 驗算與錯法
**驗算。** $t=2$：被積函數 $\sqrt{e^2-3}\approx2.0950$，答案的差商（$\Delta t=0.00001$）約 $2.0950$。

**常見錯法。** 令 $u=e^t-3$，$du=e^t\,dt$，題目沒有 $e^t$，就硬寫成 $\int\sqrt u\,du$。$dt=\frac{du}{u+3}$，不能漏。
:::

:::exam c1-2023-final-4a 配方後是 arcsec

== 步驟
- $x^2-2x=(x-1)^2-1$ :: $-2$ 的一半是 $-1$，平方是 $1$。
- $u=x-1,\quad du=dx$ :: 根號外面剛好也是 $x-1$。
- $x=4\to u=3,\qquad x=5\to u=4$ :: 換上下限。
- $\int_3^4\frac{du}{u\sqrt{u^2-1}}=\left[\sec^{-1}|u|\right]_3^4$ :: 第 3 條，$a=1$。
- $=\sec^{-1}4-\sec^{-1}3\approx0.0872$ :: 不是特殊角，留著反函數就可以。

== 驗算與錯法
**驗算。** 被積函數在 $x=4$ 是 $\frac1{3\sqrt8}\approx0.118$，在 $x=5$ 是 $\frac1{4\sqrt{15}}\approx0.065$，寬度是 $1$，面積 $0.087$ 在兩者之間。

**常見錯法。** 看到 $\sqrt{x^2-2x}$ 就想令 $u=x^2-2x$。$du=2(x-1)\,dx$，但是 $x-1$ 在分母，湊不出來。
:::

## 建議習題 {#homework}

課本：Larson《Calculus》。題目請看課本，這裡只列老師指定的題號。極限題先寫型態，積分題每一題都把答案微分回去。

| 節 | 題號 | 主要練習 |
|---|---|---|
| 5.6 | 7, 9, 11, 15, 17, 23, 27, 29, 47, 51, 53, 57 | 各種不定型 |
| 5.7 | 5, 11, 26, 33, 37, 40, 44, 45, 46, 49 | 求值、直角三角形、微分 |
| 5.8 | 3, 4, 7, 10, 13, 17, 21, 29, 31, 35, 46 | 三條公式、代換、配方 |

老師的題號表沒有列 5.9 節。這一節請把講義例題 1、2、4、6、7 遮住解答，重做一次。

## 速查表 {#cheat}

| 型態 | 第一步 | 小心 |
|---|---|---|
| $\frac00$、$\frac\infty\infty$ | 各自微分 | 每一輪都要確認型態 |
| $0\cdot\infty$ | 搬一個到分母 | 搬錯會越算越複雜 |
| $\infty-\infty$ | 通分或提因式 | 不能直接當成 $0$ |
| $1^\infty$、$0^0$、$\infty^0$ | 取 $\ln$ | 最後還原成 $e^{(\ )}$ |
| $0^\infty$、$\infty+\infty$、$\frac0\infty$ | 直接有答案 | 不能用羅必達法則 |

| 函數 | 值域 | 導數 |
|---|---|---|
| $\arcsin u$ | $\left[-\frac\pi2,\frac\pi2\right]$ | $\frac{u'}{\sqrt{1-u^2}}$ |
| $\arccos u$ | $[0,\pi]$ | $\frac{-u'}{\sqrt{1-u^2}}$ |
| $\arctan u$ | $\left(-\frac\pi2,\frac\pi2\right)$ | $\frac{u'}{1+u^2}$ |
| $\text{arccot}\,u$ | $(0,\pi)$ | $\frac{-u'}{1+u^2}$ |
| $\text{arcsec}\,u$ | $[0,\pi]$，$y\ne\frac\pi2$ | $\frac{u'}{\lvert u\rvert\sqrt{u^2-1}}$ |
| $\text{arccsc}\,u$ | $\left[-\frac\pi2,\frac\pi2\right]$，$y\ne0$ | $\frac{-u'}{\lvert u\rvert\sqrt{u^2-1}}$ |

導數公式用在分母不是 $0$ 的地方：$\arcsin$、$\arccos$ 要 $|u|\lt1$，$\text{arcsec}$、$\text{arccsc}$ 要 $|u|\gt1$。

| 看到 | 答案 |
|---|---|
| $\int\frac{du}{\sqrt{a^2-u^2}}$ | $\arcsin\frac ua+C$ |
| $\int\frac{du}{a^2+u^2}$ | $\frac1a\arctan\frac ua+C$ |
| $\int\frac{du}{u\sqrt{u^2-a^2}}$ | $\frac1a\text{arcsec}\frac{\lvert u\rvert}a+C$ |
| $\int\frac{du}{\sqrt{u^2\pm a^2}}$ | $\ln\left\lvert u+\sqrt{u^2\pm a^2}\right\rvert+C$ |
| $\int\frac{du}{a^2-u^2}$ | $\frac1{2a}\ln\left\lvert\frac{a+u}{a-u}\right\rvert+C$ |
| $\int\frac{du}{u\sqrt{a^2\pm u^2}}$ | $-\frac1a\ln\frac{a+\sqrt{a^2\pm u^2}}{\lvert u\rvert}+C$ |

| 雙曲 | 式子 |
|---|---|
| 定義 | $\sinh x=\frac{e^x-e^{-x}}2$，$\cosh x=\frac{e^x+e^{-x}}2$ |
| 恆等式 | $\cosh^2x-\sinh^2x=1$，$1-\tanh^2x=\text{sech}^2x$ |
| 導數 | $(\sinh x)'=\cosh x$，$(\cosh x)'=\sinh x$，$(\tanh x)'=\text{sech}^2x$ |
| 反函數 | $\sinh^{-1}x=\ln\left(x+\sqrt{x^2+1}\right)$，$\tanh^{-1}x=\frac12\ln\frac{1+x}{1-x}$ |

:::quiz 綜合
$\lim_{x\to0}\frac{\arctan(2x)}{x}$ 是？
- [ ] $1$ :: 漏乘內層導數 $2$。$\frac{d}{dx}\arctan(2x)=\frac2{1+4x^2}$。
- [ ] $0$ :: 只看分子趨近 $0$。分母也趨近 $0$，是 $\frac00$ 型。
- [x] $2$ :: 對。$\frac00$ 型，各自微分得 $\frac{2/(1+4x^2)}1\to2$。
- [ ] $\frac\pi2$ :: 這是 $x\to\infty$ 時 $\arctan(2x)$ 的極限，箭頭方向不同。
:::

:::quiz 綜合
$\int\frac{e^x}{1+e^{2x}}\,dx$ 是？
- [ ] $\ln(1+e^{2x})+C$ :: 分母的導數是 $2e^{2x}$，分子只有 $e^x$，對數法則不能用。
- [x] $\arctan(e^x)+C$ :: 對。$u=e^x$，$du=e^x\,dx$，得 $\int\frac{du}{1+u^2}$。
- [ ] $\arcsin(e^x)+C$ :: 沒有根號，而且分母是加號。
- [ ] $e^x\arctan(e^x)+C$ :: $e^x\,dx$ 已經變成 $du$，不能再留在外面。
:::

:::quiz 綜合
下列哪一個計算正確？
- [x] $\arcsin\left(\sin\frac{5\pi}6\right)=\frac\pi6$ :: 對。$\sin\frac{5\pi}6=\frac12$，值域裡正弦是 $\frac12$ 的角度是 $\frac\pi6$。
- [ ] $\sin^{-1}x=\frac1{\sin x}$ :: 上標 $-1$ 是反函數，不是倒數。
- [ ] $\cosh^2x+\sinh^2x=1$ :: 中間是減號。加號的版本等於 $\cosh2x$。
- [ ] $\lim_{x\to0^+}\frac{\cos x}x$ $=\lim_{x\to0^+}\frac{-\sin x}1=0$ :: 分子趨近 $1$，不是不定型，不能用羅必達法則。正確答案是 $\infty$。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。公式要能不看就寫出來。

:::cards
- 不定型 indeterminate form :: 只看型態，不能決定極限是多少，也不能保證存在。
- 七種不定型 :: $\frac00$、$\frac\infty\infty$、$0\cdot\infty$、$\infty-\infty$、$1^\infty$、$0^0$、$\infty^0$
- 羅必達法則 L'Hôpital's Rule :: $\frac00$ 或 $\frac\infty\infty$ 時，$\lim\frac fg=\lim\frac{f'}{g'}$（右邊要有極限或無窮大）
- 廣義均值定理 Extended Mean Value Theorem :: $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$，上下用同一個 $c$
- $1^\infty$ 型怎麼算 :: 取 $\ln$，算出 $L$，答案是 $e^L$
- $0^\infty$ 是不定型嗎 :: 不是，極限是 $0$。
- 主值 principal value :: 角度有很多個，反三角函數只回答值域裡的那一個。
- $\arcsin$ 的值域 :: $-\frac\pi2\le y\le\frac\pi2$
- $\arccos$ 的值域 :: $0\le y\le\pi$
- $\text{arcsec}$ 的值域（本課程） :: $0\le y\le\pi$，$y\ne\frac\pi2$
- $\arcsin(\sin y)=y$ 何時成立 :: $-\frac\pi2\le y\le\frac\pi2$
- $\frac{d}{dx}\arcsin u$ :: $\frac{u'}{\sqrt{1-u^2}}$
- $\frac{d}{dx}\arctan u$ :: $\frac{u'}{1+u^2}$
- $\frac{d}{dx}\text{arcsec}\,u$ :: $\frac{u'}{|u|\sqrt{u^2-1}}$
- $\int\frac{du}{\sqrt{a^2-u^2}}$ :: $\arcsin\frac ua+C$，前面沒有 $\frac1a$
- $\int\frac{du}{a^2+u^2}$ :: $\frac1a\arctan\frac ua+C$
- 配方 completing the square :: 加上一次項係數一半的平方，再減掉。
- 雙曲餘弦 hyperbolic cosine :: $\cosh x=\frac{e^x+e^{-x}}2$，最小值是 $1$
- 雙曲正弦 hyperbolic sine :: $\sinh x=\frac{e^x-e^{-x}}2$，奇函數
- 雙曲恆等式 hyperbolic identity :: $\cosh^2x-\sinh^2x=1$，中間是減號
- 懸鏈線 catenary :: 只受自重的纜線，$y=a\cosh\frac xa$
- $\sinh^{-1}x$ 的對數形式 :: $\ln\left(x+\sqrt{x^2+1}\right)$，所有實數都有定義
- $\tanh^{-1}x$ 的定義域 :: $-1\lt x\lt1$
:::
