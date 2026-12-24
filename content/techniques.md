# 積分技巧（一）

**這一頁讀完，你要能做到**

- 看到一個積分，先判斷它屬於哪一型，說得出為什麼選這個方法、為什麼不選別的。
- 把被積函數改寫成基本公式的樣子：拆分子、長除、配方、用三角恆等式、乘共軛。
- 用分部積分處理乘積、單獨的 $\ln x$ 與反三角函數，會重複使用，也會處理「積到最後又出現原式」的情形。
- 看 $\sin$、$\cos$、$\tan$、$\sec$ 的次方是奇是偶，決定要拆出哪個因子。
- 把答案微分回去，自己確認有沒有算對。

**怎麼讀。** 微分有固定規則，照做就有答案。積分沒有，所以選方法比計算更重要。每題先花十秒回答「我要用哪一招，憑什麼」，再按「遮住，自己先算」動筆，最後按「下一步」對答案。右欄寫的是每一步的理由。

**先檢查先備知識。** 下面五題卡住的話，先補起來再往下讀。

:::qa 1. $\int x\,e^{x^2}dx$ 怎麼算？
令 $u=x^2$，$du=2x\,dx$，所以 $x\,dx=\frac12du$。
$$\int x\,e^{x^2}dx=\frac12\int e^u\,du=\frac12e^{x^2}+C$$
這是代換法。整頁都會用到它。不熟的話回去讀 4.5 節。
:::
:::qa 2. $\ln x$、$\arcsin x$、$\arctan x$ 的導數各是什麼？
$\frac1x$、$\frac1{\sqrt{1-x^2}}$、$\frac1{1+x^2}$。這三個函數本身不好積分，但微分後都變成代數式。這正是 8.2 節把它們當成 $u$ 的原因。不熟的話回去讀 5.1 與 5.7 節。
:::
:::qa 3. $\tan x$ 和 $\sec x$ 的導數各是什麼？
$(\tan x)'=\sec^2x$，$(\sec x)'=\sec x\tan x$。8.3 節後半只靠這兩條。
:::
:::qa 4. 由 $\sin^2x+\cos^2x=1$，寫出 $\tan^2x$ 和 $\sec^2x$ 的關係。
兩邊同除以 $\cos^2x$，得到 $\tan^2x+1=\sec^2x$，所以 $\tan^2x=\sec^2x-1$。同除以 $\sin^2x$ 則得到 $1+\cot^2x=\csc^2x$。
:::
:::qa 5. 用代換法算 $\int_0^1\frac{2x}{x^2+1}dx$，上下限要怎麼處理？
令 $u=x^2+1$。$x=0$ 時 $u=1$，$x=1$ 時 $u=2$，所以積分變成 $\int_1^2\frac{du}u=\ln2$。換了變數，上下限要跟著換成 $u$ 的值。另一種做法是先算出 $\ln(x^2+1)$，再代 $x$ 的上下限。兩種不要混用。
:::

## 把積分湊成基本公式 {#basic 8.1}

:::why
一條長管線的每一小段都在發出噪音。把它當成一排互不相干的點聲源，離管線 $3$ 公尺的人聽到的總聲強，正比於 $\int\frac{1}{x^2+9}dx$，其中 $x$ 是沿著管線的位置。想知道噪音「平均」從哪個位置傳來，要多乘一個 $x$ 再積分，得到 $\int\frac{x}{x^2+9}dx$，最後除以總聲強。兩個式子只差一個 $x$，答案一個是 $\arctan$，一個是 $\ln$。看錯型，整題就錯。這一節練的就是認型。
:::

:::video 8.1
:::

### 二十條基本公式

下面是第 4、5 章累積下來的公式，$a\gt0$。所有技巧的目標都一樣：把題目改寫到出現在這張表上。

| 類型 | 公式 | 公式 |
|---|---|---|
| 線性 | $\int kf(u)\,du=k\int f(u)\,du$ | $\int[f(u)\pm g(u)]du=\int f(u)\,du\pm\int g(u)\,du$ |
| 次方 | $\int du=u+C$ | $\int u^n\,du=\frac{u^{n+1}}{n+1}+C$，$n\ne-1$ |
| 對數、指數 | $\int\frac{du}u=\ln\lvert u\rvert+C$ | $\int e^u\,du=e^u+C$ |
| 指數、正弦 | $\int a^u\,du=\frac{1}{\ln a}a^u+C$，$a\ne1$ | $\int\sin u\,du=-\cos u+C$ |
| 三角 | $\int\cos u\,du=\sin u+C$ | $\int\tan u\,du=-\ln\lvert\cos u\rvert+C$ |
| 三角 | $\int\cot u\,du=\ln\lvert\sin u\rvert+C$ | $\int\sec u\,du=\ln\lvert\sec u+\tan u\rvert+C$ |
| 三角 | $\int\csc u\,du=-\ln\lvert\csc u+\cot u\rvert+C$ | $\int\sec^2u\,du=\tan u+C$ |
| 三角 | $\int\csc^2u\,du=-\cot u+C$ | $\int\sec u\tan u\,du=\sec u+C$ |
| 三角、反正弦 | $\int\csc u\cot u\,du=-\csc u+C$ | $\int\frac{du}{\sqrt{a^2-u^2}}=\arcsin\frac ua+C$ |
| 反正切、反正割 | $\int\frac{du}{a^2+u^2}=\frac1a\arctan\frac ua+C$ | $\int\frac{du}{u\sqrt{u^2-a^2}}=\frac1a\operatorname{arcsec}\frac{\lvert u\rvert}a+C$ |

公式裡寫的是 $u$，不是 $x$。$u$ 可以是任何可微函數，但 $du$ 也要一起出現。$\int\cos(x^2)\,dx$ 不能寫成 $\sin(x^2)+C$，因為缺了 $du=2x\,dx$ 裡的 $2x$。

:::key 三個很像、結果完全不同的分母
- $\int\frac{dx}{a^2+x^2}$：分子是常數，答案是 $\arctan$，前面有 $\frac1a$。
- $\int\frac{x\,dx}{a^2+x^2}$：分子是分母導數的倍數，答案是 $\ln$。
- $\int\frac{dx}{\sqrt{a^2-x^2}}$：有根號，答案是 $\arcsin$，前面**沒有** $\frac1a$。
:::

### 看到積分，依序問這五個問題

:::strategy 選方法的順序
1. **表上有嗎？** 對照二十條公式，差一個常數倍也算有。
2. **有沒有一塊的導數也在式子裡？** 有就代換，令那一塊是 $u$。
3. **能改寫嗎？** 拆分子、長除、配方、三角恆等式、乘共軛。改寫後回到第 1 題。
4. **是兩種不同類函數相乘，或單獨一個 $\ln$、$\arcsin$、$\arctan$ 嗎？** 用分部積分（8.2）。
5. **是三角函數的次方嗎？** 看奇偶決定拆法（8.3）。

五題都不是，常見的剩下兩型：含 $\sqrt{a^2\pm x^2}$ 或 $\sqrt{x^2-a^2}$，以及分母能因式分解的有理函數。它們要用三角代換與部分分式，是下一頁的主題。
:::

:::predict $\int x\sqrt{4-x^2}\,dx$ 和 $\int\sqrt{4-x^2}\,dx$，哪一個可以用代換 $u=4-x^2$？
第一個。$du=-2x\,dx$，式子裡剛好有 $x\,dx$，所以變成 $-\frac12\int\sqrt u\,du$。第二個少了 $x$，$dx=\frac{du}{-2x}$ 會留下 $x$，硬換成 $u$ 只會更複雜。它看起來比較短，其實比較難，要用下一頁的三角代換。
:::

:::widget techniques_lab 選方法練習台
先選一題，再選策略。按下策略後會看到這一招把積分變成什麼、為什麼行或不行。選對之後才會出現逐步解法，最後一步把答案微分，和原來的函數逐點比對。每題至少故意按一個錯的策略，看它卡在哪裡。
:::

### 改寫的七種手法

講義把常用的改寫整理成一張表。右欄接著把它積完，讓你看到改寫之後真的回到了基本公式。

| 手法 | 改寫 | 接著積分 |
|---|---|---|
| 展開 | $(1+e^x)^2=1+2e^x+e^{2x}$ | $x+2e^x+\frac12e^{2x}+C$ |
| 拆分子 | $\frac{1+x}{x^2+1}=\frac1{x^2+1}+\frac x{x^2+1}$ | $\arctan x+\frac12\ln(x^2+1)+C$ |
| 配方 | $\frac1{\sqrt{2x-x^2}}=\frac1{\sqrt{1-(x-1)^2}}$ | $\arcsin(x-1)+C$ |
| 長除 | $\frac{x^2}{x^2+1}=1-\frac1{x^2+1}$ | $x-\arctan x+C$ |
| 分子加減同一項 | $\frac{2x}{x^2+2x+1}=\frac{2x+2}{x^2+2x+1}-\frac2{(x+1)^2}$ | $\ln(x^2+2x+1)+\frac2{x+1}+C$ |
| 三角恆等式 | $\cot^2x=\csc^2x-1$ | $-\cot x-x+C$ |
| 乘共軛 | $\frac1{1+\sin x}=\frac{1-\sin x}{\cos^2x}=\sec^2x-\frac{\sin x}{\cos^2x}$ | $\tan x-\sec x+C$（在 $\cos x\ne0$ 的區間） |

什麼時候用哪一種：

- 分子次數**大於或等於**分母次數，先長除。
- 根號或分母裡有 $x^2$ 和 $x$ 的一次項，先配方，把一次項藏起來。
- 分母是 $1\pm\sin x$、$1\pm\cos x$、$\sec x\pm1$ 這類，乘共軛。乘開後剛好是平方差，會變成一項。

:::warn 只能拆分子，不能拆分母
$\frac{1+x}{x^2+1}=\frac1{x^2+1}+\frac x{x^2+1}$ 是對的。
$\frac1{x^2+1}=\frac1{x^2}+\frac11$ 是**錯的**。代 $x=1$：左邊是 $\frac12$，右邊是 $2$。
:::

### 講義例題

:::example ch8/8.1/1 三個很像的積分
求下列積分。**a.** $\int\frac4{x^2+9}dx$　**b.** $\int\frac{4x}{x^2+9}dx$　**c.** $\int\frac{4x^2}{x^2+9}dx$

== 步驟

**a. 分子是常數，用反正切**

- $\int\frac4{x^2+9}dx=4\int\frac{dx}{3^2+x^2}$ :: 常數 $4$ 提到外面。$9=3^2$，對到公式 $\int\frac{du}{a^2+u^2}$，其中 $u=x$、$a=3$。
- $=4\cdot\frac13\arctan\frac x3+C$ :: 套公式。前面的 $\frac1a=\frac13$ 不能漏。
- $=\frac43\arctan\frac x3+C$ :: 整理係數。

**b. 分子是分母導數的倍數，用代換**

- $u=x^2+9,\quad du=2x\,dx$ :: 分母的導數是 $2x$，分子有 $x$，只差常數倍。這就是代換的訊號。
- $4x\,dx=2\,du$ :: 把 $du=2x\,dx$ 乘以 $2$。
- $\int\frac{4x}{x^2+9}dx=2\int\frac{du}u=2\ln|u|+C$ :: 現在是對數公式。
- $=2\ln(x^2+9)+C$ :: 換回 $x$。$x^2+9$ 永遠是正的，絕對值可以拿掉。

**c. 分子和分母同次，先長除**

- $4x^2=4(x^2+9)-36$ :: 在分子湊出分母的倍數，多加的 $36$ 要扣掉。
- $\frac{4x^2}{x^2+9}=4-\frac{36}{x^2+9}$ :: 逐項除以分母。這就是長除法的結果。
- $\int\frac{4x^2}{x^2+9}dx=4x-36\int\frac{dx}{x^2+9}$ :: 兩項分開積分。
- $=4x-36\cdot\frac13\arctan\frac x3+C$ :: 剩下的積分和 a 同型。
- $=4x-12\arctan\frac x3+C$ :: 整理係數。

== 怎麼分辨
| 分子 | 和分母 $x^2+9$ 的關係 | 方法 | 答案的主角 |
|---|---|---|---|
| $4$ | 次數比分母的導數低 | 直接套公式 | $\arctan$ |
| $4x$ | 是分母導數的 $2$ 倍 | 代換 $u=x^2+9$ | $\ln$ |
| $4x^2$ | 次數和分母一樣 | 長除 | 多項式加 $\arctan$ |

也可以從 $x$ 很大時的行為看。a 的函數像 $\frac4{x^2}$，下降很快，累積的面積有上限，$\arctan$ 正好有上限。b 像 $\frac4x$，面積會一直慢慢增加，像 $\ln$。c 靠近 $4$，面積大約以每單位 $4$ 的速度增加，所以答案有 $4x$。

== 驗算與錯法
**微分回去。**

$$\text{a: }\frac d{dx}\Big[\frac43\arctan\frac x3\Big]=\frac43\cdot\frac{1}{1+\frac{x^2}9}\cdot\frac13=\frac49\cdot\frac9{9+x^2}=\frac4{x^2+9}$$

$$\text{b: }\frac d{dx}\big[2\ln(x^2+9)\big]=2\cdot\frac{2x}{x^2+9}=\frac{4x}{x^2+9}$$

$$\begin{aligned}\text{c: }\frac d{dx}\Big[4x-12\arctan\frac x3\Big]&=4-12\cdot\frac{3}{x^2+9}\\&=\frac{4x^2+36-36}{x^2+9}\\&=\frac{4x^2}{x^2+9}\end{aligned}$$

c 用到 $\frac d{dx}\arctan\frac x3=\frac{1}{1+x^2/9}\cdot\frac13=\frac3{x^2+9}$。

**常見錯法一。** a 寫成 $4\ln(x^2+9)+C$。微分得到 $\frac{8x}{x^2+9}$，多了 $2x$。$\int\frac1{\text{式子}}dx=\ln|\text{式子}|$ 只在式子的導數是 $1$ 時成立。

**常見錯法二。** c 把 $\frac{4x^2}{x^2+9}$ 拆成 $\frac{4x^2}{x^2}+\frac{4x^2}9$。分母不能拆。代 $x=3$：左邊 $\frac{36}{18}=2$，右邊 $4+4=8$。
:::

:::example ch8/8.1/2 一個積分用兩條公式
求 $\int_0^1\frac{x+3}{\sqrt{4-x^2}}dx$。

== 步驟
- $\begin{aligned}&\int_0^1\frac{x+3}{\sqrt{4-x^2}}dx\\&\quad=\int_0^1\frac{x}{\sqrt{4-x^2}}dx+\int_0^1\frac3{\sqrt{4-x^2}}dx\end{aligned}$ :: 分子有兩項，各自屬於不同型：有 $x$ 的可以代換，常數的是反正弦。所以拆開。
- 第一個：$u=4-x^2,\ du=-2x\,dx,\ x\,dx=-\frac12du$ :: 根號內的導數是 $-2x$，式子裡有 $x\,dx$。
- $x=0\Rightarrow u=4,\qquad x=1\Rightarrow u=3$ :: 換變數，上下限跟著換。
- $\begin{aligned}\int_0^1\frac x{\sqrt{4-x^2}}dx&=-\frac12\int_4^3u^{-1/2}du\\&=\frac12\int_3^4u^{-1/2}du\end{aligned}$ :: 上下限對調，積分變號，負號就消掉了。
- $=\frac12\Big[2u^{1/2}\Big]_3^4=\sqrt4-\sqrt3=2-\sqrt3$ :: $u^{-1/2}$ 的反導函數是 $2u^{1/2}$。
- 第二個：$3\int_0^1\frac{dx}{\sqrt{2^2-x^2}}=3\Big[\arcsin\frac x2\Big]_0^1$ :: 公式 $\int\frac{du}{\sqrt{a^2-u^2}}$，$a=2$。這一條前面沒有 $\frac1a$。
- $=3\Big(\frac\pi6-0\Big)=\frac\pi2$ :: $\sin\frac\pi6=\frac12$，所以 $\arcsin\frac12=\frac\pi6$。
- $\int_0^1\frac{x+3}{\sqrt{4-x^2}}dx=2-\sqrt3+\frac\pi2\approx1.839$ :: 兩部分相加。

== 圖形
<figure data-fig="ex2" style="margin:0"><svg viewBox="0 0 460 270" role="img" aria-label="從 x = 0 到 x = 1 的面積約 1.839" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M207.8 223.8L207.8 126.9L209.4 126.6L211.1 126.2L212.7 125.8L214.4 125.5L216.0 125.1L217.7 124.7L219.3 124.3L220.9 124.0L222.6 123.6L224.2 123.2L225.9 122.8L227.5 122.4L229.2 122.0L230.8 121.6L232.5 121.2L234.1 120.8L235.8 120.4L237.4 119.9L239.1 119.5L240.7 119.1L242.3 118.7L244.0 118.2L245.6 117.8L247.3 117.4L248.9 116.9L250.6 116.5L252.2 116.0L253.9 115.6L255.5 115.1L257.2 114.6L258.8 114.2L260.5 113.7L262.1 113.2L263.7 112.7L265.4 112.2L267.0 111.7L268.7 111.2L270.3 110.7L272.0 110.2L273.6 109.7L275.3 109.2L276.9 108.7L278.6 108.1L280.2 107.6L281.9 107.1L283.5 106.5L285.1 106.0L286.8 105.4L288.4 104.8L290.1 104.3L291.7 103.7L293.4 103.1L295.0 102.5L296.7 101.9L298.3 101.3L300.0 100.7L301.6 100.1L303.3 99.5L304.9 98.8L306.5 98.2L308.2 97.6L309.8 96.9L311.5 96.2L313.1 95.6L314.8 94.9L316.4 94.2L318.1 93.5L319.7 92.8L321.4 92.1L323.0 91.4L324.7 90.6L326.3 89.9L327.9 89.1L329.6 88.4L331.2 87.6L332.9 86.8L334.5 86.0L336.2 85.2L337.8 84.4L339.5 83.6L341.1 82.8L342.8 81.9L344.4 81.0L346.0 80.2L347.7 79.3L349.3 78.4L351.0 77.5L352.6 76.5L354.3 75.6L355.9 74.6L355.9 223.8Z" fill="#dfe7f5"/><path d="M30.0 223.8H430.0M207.8 240.0V30.0" stroke="#77716a" fill="none"/><path d="M30.0 151.2L34.4 150.9L38.9 150.7L43.3 150.4L47.8 150.1L52.2 149.8L56.7 149.5L61.1 149.1L65.6 148.7L70.0 148.3L74.4 147.9L78.9 147.4L83.3 147.0L87.8 146.5L92.2 146.0L96.7 145.4L101.1 144.9L105.6 144.3L110.0 143.8L114.4 143.2L118.9 142.6L123.3 141.9L127.8 141.3L132.2 140.6L136.7 140.0L141.1 139.3L145.6 138.6L150.0 137.9L154.4 137.1L158.9 136.4L163.3 135.6L167.8 134.8L172.2 134.0L176.7 133.2L181.1 132.4L185.6 131.5L190.0 130.6L194.4 129.7L198.9 128.8L203.3 127.9L207.8 126.9L212.2 125.9L216.7 124.9L221.1 123.9L225.6 122.9L230.0 121.8L234.4 120.7L238.9 119.6L243.3 118.4L247.8 117.2L252.2 116.0L256.7 114.8L261.1 113.5L265.6 112.2L270.0 110.8L274.4 109.5L278.9 108.0L283.3 106.6L287.8 105.1L292.2 103.5L296.7 101.9L301.1 100.3L305.6 98.6L310.0 96.8L314.4 95.0L318.9 93.2L323.3 91.2L327.8 89.2L332.2 87.1L336.7 85.0L341.1 82.8L345.6 80.4L350.0 78.0L354.4 75.5L358.9 72.9L363.3 70.1L367.8 67.2L372.2 64.2L376.7 61.1L381.1 57.7L385.6 54.2L390.0 50.5L394.4 46.6L398.9 42.5L403.3 38.1L407.8 33.4L412.2 28.3L416.7 23.0L421.1 17.1L425.6 10.9L430.0 4.0" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M59.6 223.8v5" stroke="#77716a"/><text x="60" y="243" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><path d="M355.9 223.8v5" stroke="#77716a"/><text x="356" y="243" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="201" y="164" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="201" y="100" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="378" y="47" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = (x + 3)/√(4 − x²)</text><text x="285" y="175" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1.839</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">從 x = 0 到 x = 1 的面積約 1.839</p></figure>

函數從 $f(0)=\frac32$ 升到 $f(1)=\frac4{\sqrt3}\approx2.309$，底寬是 $1$，所以面積一定在 $1.5$ 和 $2.31$ 之間。$1.839$ 合理。

== 驗算與錯法
**微分回去。** 不換上下限的寫法是 $F(x)=-\sqrt{4-x^2}+3\arcsin\frac x2$。

$$\begin{aligned}F'(x)&=-\frac{-2x}{2\sqrt{4-x^2}}+3\cdot\frac{1}{\sqrt{1-\frac{x^2}4}}\cdot\frac12\\&=\frac x{\sqrt{4-x^2}}+\frac3{\sqrt{4-x^2}}\end{aligned}$$

再代值：$F(1)-F(0)=\big(-\sqrt3+\frac\pi2\big)-(-2)$，和上面相同。

**常見錯法一。** 換成 $u$ 之後還代 $0$ 和 $1$，算出 $\frac12\big[2\sqrt u\big]_0^1$。那是 $x$ 的上下限，不是 $u$ 的。

**常見錯法二。** 代下限時以為 $F(0)=0$。這裡 $F(0)=-\sqrt4=-2$，漏掉會得到負的面積 $-0.161$，和圖形矛盾。
:::

:::example ch8/8.1/3 藏起來的 $a^2-u^2$
求 $\int\frac{x^2}{\sqrt{16-x^6}}dx$。

== 步驟
- $16-x^6=4^2-(x^3)^2$ :: 看到「常數減平方」就想到 $\arcsin$。$x^6$ 是 $x^3$ 的平方，所以 $a=4$、$u=x^3$。
- $u=x^3,\quad du=3x^2\,dx$ :: 檢查 $du$ 有沒有現成的材料。分子正好有 $x^2$，所以這個選擇可行。
- $x^2\,dx=\frac13du$ :: 差一個常數 $3$，移到另一邊。
- $\int\frac{x^2}{\sqrt{16-x^6}}dx=\frac13\int\frac{du}{\sqrt{4^2-u^2}}$ :: 全部換成 $u$，沒有剩下 $x$。
- $=\frac13\arcsin\frac u4+C$ :: 套公式。
- $=\frac13\arcsin\frac{x^3}4+C$ :: 換回 $x$。

== 為什麼不令 u = 16 − x⁶
看到根號，很多人先試 $u=16-x^6$。這時 $du=-6x^5\,dx$，可是分子只有 $x^2$，還差 $x^3$，代不乾淨。

如果分子是 $x^5$，那就要用 $u=16-x^6$，答案是次方型，不是 $\arcsin$。**分子決定誰是 $u$**，不是根號。

== 驗算與錯法
**微分回去。** 用連鎖律：

$$\begin{aligned}\frac d{dx}\Big[\frac13\arcsin\frac{x^3}4\Big]&=\frac13\cdot\frac1{\sqrt{1-\frac{x^6}{16}}}\cdot\frac{3x^2}4\\&=\frac{x^2}{4\sqrt{1-\frac{x^6}{16}}}\\&=\frac{x^2}{\sqrt{16-x^6}}\end{aligned}$$

最後一步把 $4=\sqrt{16}$ 乘進根號。

**常見錯法。** 寫成 $\frac13\cdot\frac14\arcsin\frac{x^3}4$。$\frac1a$ 只屬於 $\arctan$ 和 $\operatorname{arcsec}$，$\arcsin$ 沒有。從上面的微分可以看出原因：$\frac14$ 剛好和根號裡提出來的 $\frac1{\sqrt{16}}$ 抵銷。
:::

:::example ch8/8.1/4 偽裝的對數公式
求 $\int\frac1{1+e^x}dx$。

== 步驟
- 令 $u=1+e^x$，則 $du=e^x\,dx$ :: 分母的導數是 $e^x$，但分子是 $1$，缺少 $e^x$。不能直接代換，要先在分子把 $e^x$ 造出來。
- $\frac1{1+e^x}=\frac{(1+e^x)-e^x}{1+e^x}$ :: 分子加 $e^x$ 再減 $e^x$，值沒有變。
- $=1-\frac{e^x}{1+e^x}$ :: 拆成兩項。第一項約成 $1$，第二項的分子正好是分母的導數。
- $\int\frac1{1+e^x}dx=\int1\,dx-\int\frac{e^x}{1+e^x}dx$ :: 逐項積分。
- $=x-\int\frac{du}u$ :: 第二項用 $u=1+e^x$。
- $=x-\ln(1+e^x)+C$ :: $1+e^x\gt0$，不需要絕對值。

== 另一種做法
分子分母同乘 $e^{-x}$：

$$\int\frac1{1+e^x}dx=\int\frac{e^{-x}}{e^{-x}+1}dx=-\ln(1+e^{-x})+C$$

因為 $\frac d{dx}(e^{-x}+1)=-e^{-x}$。兩個答案看起來不同，其實是同一個函數：

$$\begin{aligned}-\ln(1+e^{-x})&=-\ln\frac{e^x+1}{e^x}\\&=-\ln(1+e^x)+\ln e^x\\&=x-\ln(1+e^x)\end{aligned}$$

== 驗算與錯法
**微分回去。**

$$\frac d{dx}\big[x-\ln(1+e^x)\big]=1-\frac{e^x}{1+e^x}=\frac{1+e^x-e^x}{1+e^x}=\frac1{1+e^x}$$

**常見錯法。** 直接寫 $\ln(1+e^x)+C$。微分得到 $\frac{e^x}{1+e^x}$，在 $x=0$ 時碰巧也是 $\frac12$，和原函數相同，所以只代 $x=0$ 檢查不出來。代 $x=1$：錯的是 $0.731$，正確是 $0.269$。驗算要微分，或至少代兩個點。
:::

:::example ch8/8.1/5 偽裝的次方公式 [fold]
求 $\int(\cot x)\ln(\sin x)\,dx$，其中 $\sin x\gt0$。

== 步驟
- $u=\ln(\sin x)$ :: 式子有兩塊：$\cot x$ 和 $\ln(\sin x)$。先問「哪一塊的導數是另一塊」。
- $du=\frac{1}{\sin x}\cdot\cos x\,dx=\cot x\,dx$ :: 連鎖律。果然就是另一塊，代換可行。
- $\int(\cot x)\ln(\sin x)\,dx=\int u\,du$ :: 整個式子只剩 $u$，是次方公式 $n=1$。
- $=\frac{u^2}2+C$ :: 次方加一，除以新的次方。
- $=\frac12\big[\ln(\sin x)\big]^2+C$ :: 換回 $x$。平方是對整個 $\ln(\sin x)$。

== 為什麼不用分部積分
它是兩個函數相乘，也有 $\ln$，看起來像 8.2 節的題目。但選方法的順序是先問代換。代換一步就完成。

若用分部積分取 $u=\ln(\sin x)$、$dv=\cot x\,dx$，則 $v=\ln(\sin x)$，得到
$$I=[\ln(\sin x)]^2-\int\ln(\sin x)\cot x\,dx=[\ln(\sin x)]^2-I$$
移項也得到同一個答案，只是繞了一圈。

== 驗算與錯法
**微分回去。**

$$\frac d{dx}\Big[\frac12[\ln(\sin x)]^2\Big]=\frac12\cdot2\ln(\sin x)\cdot\frac{\cos x}{\sin x}=(\cot x)\ln(\sin x)$$

**常見錯法一。** 把答案寫成 $\frac12\ln(\sin^2x)$。那等於 $\ln|\sin x|$，平方的位置不同。$[\ln(\sin x)]^2$ 是先取對數再平方。

**常見錯法二。** 令 $u=\sin x$，得到 $\int\frac{\ln u}u\,du$，這沒有錯，但還要再代換一次 $w=\ln u$。直接選最外層的 $\ln(\sin x)$ 比較快。
:::

:::example ch8/8.1/6 用三角恆等式換成 $\sec^2$ [fold]
求 $\int\tan^2 2x\,dx$。

== 步驟
- $\tan^2u$ 不在表上，$\sec^2u$ 在表上 :: 找到「表上有的親戚」，再用恆等式換過去。
- $\tan^22x=\sec^22x-1$ :: 恆等式 $\tan^2u+1=\sec^2u$，兩邊的角度都是 $2x$。
- $\int\tan^22x\,dx=\int\sec^22x\,dx-\int1\,dx$ :: 逐項積分。
- $\int\sec^22x\,dx=\frac12\int\sec^2u\,du=\frac12\tan2x$ :: 令 $u=2x$，$du=2\,dx$，所以多一個 $\frac12$。
- $=\frac12\tan2x-x+C$ :: 合併。$\int1\,dx=x$，這一項沒有 $\frac12$。

== 圖形的意思
$\tan^22x\ge0$，所以反導函數 $\frac12\tan2x-x$ 在每一段連續的區間（例如 $-\frac\pi4\lt x\lt\frac\pi4$）都不會下降。在 $x=0$ 附近，$\tan^22x$ 幾乎是 $0$，反導函數也幾乎是平的。如果你算出來的答案在 $0$ 附近明顯上升，就是漏了 $-x$。

== 驗算與錯法
**微分回去。**

$$\frac d{dx}\Big[\frac12\tan2x-x\Big]=\frac12\sec^22x\cdot2-1=\sec^22x-1=\tan^22x$$

**常見錯法一。** 寫 $\frac{\tan^32x}3+C$。次方公式需要 $du=2\sec^22x\,dx$，式子裡沒有。

**常見錯法二。** 令 $u=2x$ 後把 $-1$ 也積成 $-u$，卻忘了外面的 $\frac12$，得到 $\frac12\tan2x-2x$。正確是 $\frac12(\tan u-u)=\frac12\tan2x-x$。
:::

### 答案長得不一樣，不一定錯

同一個積分用不同方法，常常得到不同的式子。以 $\int\sin x\cos x\,dx$ 為例：

| 做法 | 答案 |
|---|---|
| 令 $u=\sin x$ | $\frac12\sin^2x+C$ |
| 令 $u=\cos x$ | $-\frac12\cos^2x+C$ |
| 用 $\sin x\cos x=\frac12\sin2x$ | $-\frac14\cos2x+C$ |

三個都對。$\frac12\sin^2x-\big(-\frac12\cos^2x\big)=\frac12$，差一個常數，而 $C$ 本來就是任意常數。

:::key 怎麼判斷兩個答案是不是同一個
1. 各自微分，看是否都等於被積函數。這是最可靠的方法。
2. 兩式相減，看結果是不是常數。代兩三個 $x$ 可以先檢查；要確定，就把差微分，看是不是 $0$。

這也是 $+C$ 不能省的理由。少了 $C$，看起來就像三個互相矛盾的答案。
:::

:::widget techniques_const 差一個常數
兩條曲線是同一個積分的兩種答案。拉滑桿把第二條上下平移，找到讓它們完全重合的 $C$。再看第四組：不管怎麼移都合不起來，因為其中一個答案是錯的。
:::

:::quiz 8.1 認型
$\int\frac{x}{x^4+1}dx$ 用哪個代換？
- [ ] $u=x^4+1$ :: $du=4x^3\,dx$，分子只有 $x$，差了 $x^2$，代不乾淨。
- [x] $u=x^2$ :: 對。$du=2x\,dx$，而且 $x^4+1=u^2+1$，得到 $\frac12\arctan(x^2)+C$。
- [ ] $u=x$，直接套 $\arctan$ :: 公式的分母是 $u^2+a^2$，現在是 $x^4+1$，要先看成 $(x^2)^2+1$。
- [ ] 先長除 :: 分子次數 $1$ 小於分母次數 $4$，不需要長除。
:::

:::quiz 8.1 改寫
$\int\frac{x^2+2x+5}{x^2+5}dx$ 的第一步應該是？
- [ ] 令 $u=x^2+5$ :: 分子不是 $du$ 的倍數，還多了 $x^2+5$ 這部分。要先改寫。
- [ ] 拆成 $\frac{x^2+2x+5}{x^2}+\frac{x^2+2x+5}5$ :: 分母不能拆。代 $x=1$：左邊 $\frac86$，右邊 $8+\frac85$。
- [x] 寫成 $1+\frac{2x}{x^2+5}$ :: 對。分子和分母同次，先除出 $1$，剩下的分子剛好是分母的導數，答案是 $x+\ln(x^2+5)+C$。
- [ ] 用反正切公式 :: 反正切需要分子是常數。這裡要先除完才看得出型。
:::

:::quiz 8.1 配方
$\int\frac{dx}{x^2-4x+13}$ 等於？
- [x] $\frac13\arctan\frac{x-2}3+C$ :: 對。$x^2-4x+13=(x-2)^2+9$，$u=x-2$、$a=3$。
- [ ] $\ln|x^2-4x+13|+C$ :: 微分會得到分子 $2x-4$，原題分子是 $1$。
- [ ] $\arctan\frac{x-2}3+C$ :: 漏了 $\frac1a=\frac13$。
- [ ] $\arcsin\frac{x-2}3+C$ :: $\arcsin$ 需要分母是 $\sqrt{a^2-u^2}$，這裡沒有根號。
:::

:::quiz 8.1 驗算
甲算出 $\int\frac{dx}{1+\cos x}=\csc x-\cot x+C$，乙算出 $\tan\frac x2+C$。
- [ ] 甲對乙錯 :: 對乙微分：$\frac12\sec^2\frac x2=\frac1{2\cos^2(x/2)}=\frac1{1+\cos x}$，乙也對。
- [ ] 乙對甲錯 :: 對甲微分：$-\csc x\cot x+\csc^2x=\frac{1-\cos x}{\sin^2x}=\frac1{1+\cos x}$，甲也對。
- [ ] 兩人都錯，因為答案不同 :: 積分的答案可以差一個常數，也可以是同一函數的不同寫法。要微分才能判斷。
- [x] 兩人都對 :: 對。$\csc x-\cot x=\frac{1-\cos x}{\sin x}=\tan\frac x2$，在兩邊都有定義的地方（$\sin x\ne0$）完全相同。
:::

## 分部積分 {#parts 8.2}

:::why
錘子敲在機件上，力量很快升高再慢慢消退，常用的模型是 $F(t)=F_0\,t\,e^{-t/\tau}$。機件得到的動量變化等於衝量 $\int F\,dt$，於是要積 $t\,e^{-t/\tau}$。伺服馬達停下來時會邊振邊衰減，速度像 $e^{-at}\sin bt$，要知道它最後停在離原位多遠的地方，得積 $\int e^{-at}\sin bt\,dt$。這兩個都是「兩種不同類的函數相乘」，代換法沒有用。分部積分就是為乘積準備的。
:::

:::video 8.2
:::

### 公式從乘法律來

乘法律說 $\frac d{dx}[uv]=uv'+vu'$。兩邊對 $x$ 積分：

$$uv=\int uv'\,dx+\int vu'\,dx=\int u\,dv+\int v\,du$$

把其中一個積分移到左邊，就是分部積分。

:::theorem 8.1（分部積分 Integration by Parts）
若 $u$、$v$ 都是 $x$ 的函數，而且導函數都連續，則
$$\int u\,dv=uv-\int v\,du=uv-\int vu'\,dx$$
定積分的版本是
$$\int_a^bu\,dv=\Big[uv\Big]_a^b-\int_a^bv\,du$$
:::

為什麼要求導函數連續：這樣 $uv'$ 和 $vu'$ 都連續，兩個積分才一定存在，公式的每一項才有意義。

它沒有直接給你答案，只是**拿一個積分換另一個積分**。換到比較簡單的，才算賺到。所以重點全在怎麼分配 $u$ 和 $dv$。

:::note $v$ 要不要加常數？
不用。把 $v$ 換成 $v+K$：
$$\begin{aligned}u(v+K)-\int(v+K)\,du&=uv+Ku-\int v\,du-Ku\\&=uv-\int v\,du\end{aligned}$$
$K$ 會自己消掉。所以中途求 $v$ 時取最簡單的一個就好，$+C$ 留到最後一次積分再寫。
:::

### 面積圖：長方形切成兩塊

:::predict 曲線 $u=\arcsin v$ 把長方形 $0\le v\le1$、$0\le u\le\frac\pi2$ 分成兩塊。曲線下方那塊不好算，左上方那塊好不好算？
好算。左上方那塊從 $u$ 軸往右量，寬度是 $v=\sin u$，面積是 $\int_0^{\pi/2}\sin u\,du=1$。長方形面積是 $\frac\pi2$，所以曲線下方是 $\frac\pi2-1$。這就是分部積分在做的事，也是例題 4 的答案。
:::

:::widget techniques_area ∫u dv 加 ∫v du 等於長方形
橫軸是 $v$，縱軸是 $u$。藍色是 $\int u\,dv$，黃色是 $\int v\,du$。拉動終點與起點，看藍加黃是否一直等於「大長方形減小長方形」，也就是 $[uv]_a^b$。起點不在原點時，左下角的小長方形要扣掉，那就是下限代進去的那一項。
:::

:::supp 反函數的積分公式
把這張圖寫成公式。設 $f$ 嚴格遞增且可微，則
$$\int_a^bf^{-1}(y)\,dy=b\,f^{-1}(b)-a\,f^{-1}(a)-\int_{f^{-1}(a)}^{f^{-1}(b)}f(x)\,dx$$
右邊第一項是大長方形，第二項是左下角的小長方形，最後一項是曲線下的面積。$f$ 嚴格遞減時公式相同。

用途：只要會積 $f$，就會積 $f^{-1}$。取 $f=\sin$、$a=0$、$b=1$，得到 $\int_0^1\arcsin y\,dy=\frac\pi2-0-\int_0^{\pi/2}\sin x\,dx=\frac\pi2-1$。
:::

### 怎麼選 u

:::strategy 分部積分的選擇原則
1. 讓 $dv$ 是**還積得出來**的部分裡最複雜的一塊，剩下的當 $u$。$dv$ 一定包含 $dx$。
2. 讓 $u$ 是**微分後變簡單**的那一塊。
3. 記憶法 **LIATE**：排在前面的優先當 $u$。
:::

| 順序 | 類型 | 例子 | 微分後 |
|---|---|---|---|
| L | 對數 logarithmic | $\ln x$ | $\frac1x$，變成代數式 |
| I | 反三角 inverse trig | $\arctan x$ | $\frac1{1+x^2}$，變成代數式 |
| A | 代數 algebraic | $x^2$ | $2x$，次數降低 |
| T | 三角 trigonometric | $\sin x$ | $\cos x$，沒有變簡單 |
| E | 指數 exponential | $e^x$ | $e^x$，沒有變 |

LIATE 是經驗法則，不是定理。它的道理是：前面的微分後會變簡單但不好積分，後面的好積分但微分沒有好處。遇到例外時回到原則 1 和 2。

:::widget techniques_parts 同一題，兩種選法並列
左右兩欄是同一個積分的兩種分配。先看「新的積分」哪一邊比較簡單，再拉動上限 $b$，確認兩邊算出來的值都一樣。兩種選法都是**正確**的等式，差別只在新積分有沒有變簡單。
:::

常見的三大類整理如下，$n$ 是正整數，$a$、$b$ 是非零常數。

| 積分的形式 | $u$ | $dv$ | 做幾次 |
|---|---|---|---|
| $\int x^ne^{ax}dx$、$\int x^n\sin ax\,dx$、$\int x^n\cos ax\,dx$ | $x^n$ | $e^{ax}dx$、$\sin ax\,dx$、$\cos ax\,dx$ | $n$ 次 |
| $\int x^n\ln x\,dx$、$\int x^n\arcsin ax\,dx$、$\int x^n\arctan ax\,dx$ | $\ln x$、$\arcsin ax$、$\arctan ax$ | $x^ndx$ | $1$ 次 |
| $\int e^{ax}\sin bx\,dx$、$\int e^{ax}\cos bx\,dx$ | $\sin bx$ 或 $\cos bx$ | $e^{ax}dx$ | $2$ 次，再移項 |

第二類在 $n=0$ 時也成立，就是例題 3 和例題 4。

### 講義例題

:::example ch8/8.2/1 多項式乘指數
求 $\int xe^x\,dx$。

== 步驟
- $u=x,\quad dv=e^x\,dx$ :: $x$ 微分後變成 $1$，消失了；$e^x$ 積分不會變難。LIATE 裡 A 在 E 前面，結論相同。
- $du=dx,\quad v=\int e^x\,dx=e^x$ :: $u$ 微分，$dv$ 積分。先把四個量都寫好再代公式，比較不會錯。
- $\int xe^x\,dx=x\,e^x-\int e^x\,dx$ :: 代入 $uv-\int v\,du$。
- $=xe^x-e^x+C$ :: 新積分是基本公式。
- $=(x-1)e^x+C$ :: 提出公因式，方便檢查。

== 其他三種分配
講義列了四種寫成 $u\,dv$ 的方法。

| $u$ | $dv$ | 結果 |
|---|---|---|
| $x$ | $e^x\,dx$ | $xe^x-\int e^x\,dx$，變簡單 |
| $e^x$ | $x\,dx$ | $\frac{x^2}2e^x-\int\frac{x^2}2e^x\,dx$，次數升高，更難 |
| $1$ | $xe^x\,dx$ | 求 $v$ 就要先會原題，沒有進展 |
| $xe^x$ | $dx$ | $x^2e^x-\int x(x+1)e^x\,dx$，更難 |

後三種的等式都對，只是沒有幫助。

== 驗算與錯法
**微分回去。** 用乘法律：

$$\frac d{dx}\big[xe^x-e^x\big]=(1\cdot e^x+x\,e^x)-e^x=xe^x$$

可以看到 $-e^x$ 的作用：把乘法律多出來的那一項消掉。

**常見錯法一。** $\int xe^x\,dx=\frac{x^2}2e^x+C$。這是把乘積分開積。微分得到 $xe^x+\frac{x^2}2e^x$，多了一項。乘積的積分不等於積分的乘積。

**常見錯法二。** 中間的減號寫成加號，得到 $xe^x+e^x$。微分是 $2e^x+xe^x$，不對。
:::

:::example ch8/8.2/2 多項式乘對數
求 $\int x^2\ln x\,dx$，$x\gt0$。

== 步驟
- $u=\ln x,\quad dv=x^2\,dx$ :: 這次**不是**讓 $x^2$ 當 $u$。$\ln x$ 沒有現成的積分公式，不適合放進 $dv$，但微分後變成 $\frac1x$，很簡單。
- $du=\frac1x\,dx,\quad v=\frac{x^3}3$ :: 各自微分與積分。
- $\int x^2\ln x\,dx=\frac{x^3}3\ln x-\int\frac{x^3}3\cdot\frac1x\,dx$ :: 代入公式。
- $=\frac{x^3}3\ln x-\frac13\int x^2\,dx$ :: $\frac{x^3}x=x^2$，對數不見了。這就是選 $\ln x$ 當 $u$ 的好處。
- $=\frac{x^3}3\ln x-\frac{x^3}9+C$ :: $\frac13\cdot\frac{x^3}3=\frac{x^3}9$。

== 如果反過來選
$u=x^2$、$dv=\ln x\,dx$ 時，$v=x\ln x-x$（例題 3 的結果），得到

$$\int x^2\ln x\,dx=x^2(x\ln x-x)-\int2x(x\ln x-x)\,dx$$

新積分裡還有 $2x^2\ln x$，等於原題的兩倍。移項得到 $3\int x^2\ln x\,dx=x^3\ln x-x^3+\frac23x^3$，除以 $3$ 還是 $\frac{x^3}3\ln x-\frac{x^3}9$。答案一樣，但先要會 $\int\ln x\,dx$，也多了一次移項。

== 驗算與錯法
**微分回去。**

$$\frac d{dx}\Big[\frac{x^3}3\ln x-\frac{x^3}9\Big]=x^2\ln x+\frac{x^3}3\cdot\frac1x-\frac{x^2}3=x^2\ln x$$

**常見錯法。** 看到「多項式乘某個函數」就讓多項式當 $u$。那只適用於另一個是 $e^x$、$\sin x$、$\cos x$ 的情形。另一個是 $\ln$ 或反三角函數時要反過來。
:::

:::example ch8/8.2/3 只有一個函數
求 $\int\ln x\,dx$，$x\gt0$。

== 步驟
- $\ln x=\ln x\cdot1$ :: 只有一個函數也能分部。把 $1\,dx$ 當成 $dv$。
- $u=\ln x,\quad dv=dx$ :: 不知道 $\ln x$ 的積分，所以它只能當 $u$。
- $du=\frac1x\,dx,\quad v=x$ :: 各自處理。
- $\int\ln x\,dx=x\ln x-\int x\cdot\frac1x\,dx$ :: 代入公式。$x\cdot\frac1x=1$。
- $=x\ln x-\int1\,dx=x\ln x-x+C$ :: 剩下的積分很簡單。

== 用反函數看
$y=\ln x$ 的反函數是 $x=e^y$。從 $x=1$ 到 $x=b$，曲線下方的面積加上左邊的面積，等於長方形 $b\ln b$：

$$\int_1^b\ln x\,dx=b\ln b-\int_0^{\ln b}e^y\,dy=b\ln b-(b-1)$$

用公式算 $\big[x\ln x-x\big]_1^b=b\ln b-b+1$，一樣。上面的面積圖選「ln」可以看到這兩塊。

== 驗算與錯法
**微分回去。**

$$\frac d{dx}\big[x\ln x-x\big]=\ln x+x\cdot\frac1x-1=\ln x$$

**常見錯法。** 寫 $\int\ln x\,dx=\frac1x+C$。那是微分，方向反了。$\ln x$ 的**導數**是 $\frac1x$，不是積分。

這個結果很常用，建議記起來。
:::

:::example ch8/8.2/4 反三角函數的定積分
求 $\int_0^1\sin^{-1}x\,dx$。這裡 $\sin^{-1}x$ 是 $\arcsin x$，不是 $\frac1{\sin x}$。

== 步驟
- $u=\arcsin x,\quad dv=dx$ :: 和例題 3 相同，單獨一個函數時讓 $dv=dx$。
- $du=\frac{1}{\sqrt{1-x^2}}\,dx,\quad v=x$ :: 反正弦微分後變成代數式。
- $\int\arcsin x\,dx=x\arcsin x-\int\frac x{\sqrt{1-x^2}}\,dx$ :: 先算不定積分，最後再代上下限。
- 令 $w=1-x^2,\ dw=-2x\,dx,\ x\,dx=-\frac12dw$ :: 剩下的積分用代換。換一個字母 $w$，避免和 $u$ 混淆。
- $\begin{aligned}-\int\frac x{\sqrt{1-x^2}}\,dx&=\frac12\int w^{-1/2}\,dw\\&=w^{1/2}\\&=\sqrt{1-x^2}\end{aligned}$ :: 兩個負號相乘變正。
- $\int\arcsin x\,dx=x\arcsin x+\sqrt{1-x^2}+C$ :: 合併。
- $\int_0^1\arcsin x\,dx=\Big[x\arcsin x+\sqrt{1-x^2}\Big]_0^1$ :: 兩項一起代上下限。
- $=\Big(1\cdot\frac\pi2+0\Big)-(0+1)=\frac\pi2-1\approx0.571$ :: $\arcsin1=\frac\pi2$。代下限時 $\sqrt{1-0}=1$，不是 $0$。

== 圖形
在上面的面積圖選「arcsin」，把終點拉到 $1$。長方形是 $1\times\frac\pi2$，左上方是 $\int_0^{\pi/2}\sin y\,dy=1$，所以曲線下方是 $\frac\pi2-1$。不用分部積分也得到同一個答案。

曲線在 $0\le x\le1$ 向上彎，位於直線 $y=\frac\pi2x$ 的下方，所以面積要小於三角形的 $\frac\pi4\approx0.785$。$0.571$ 合理。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}\frac d{dx}\big[x\arcsin x+\sqrt{1-x^2}\big]&=\arcsin x+\frac x{\sqrt{1-x^2}}+\frac{-2x}{2\sqrt{1-x^2}}\\&=\arcsin x\end{aligned}$$

$x=1$ 時 $\frac x{\sqrt{1-x^2}}$ 沒有定義，但答案 $x\arcsin x+\sqrt{1-x^2}$ 在整個 $[0,1]$ 連續，在 $(0,1)$ 內的導數就是 $\arcsin x$，所以仍然可以代 $1$ 和 $0$ 相減。

**常見錯法一。** 只對新積分代上下限，忘了 $uv$ 也要代。定積分的公式是 $[uv]_a^b-\int_a^bv\,du$，兩項都有上下限。

**常見錯法二。** 把 $\sin^{-1}x$ 當成 $\csc x$，寫成 $-\ln|\csc x+\cot x|$。
:::

::::example ch8/8.2/5 重複使用與表格法
求 $\int x^2\sin x\,dx$。

== 步驟
- 第一次：$u=x^2,\ dv=\sin x\,dx$ :: $x^2$ 微分兩次會變成常數，$\sin x$ 怎麼積都不會變難。
- $du=2x\,dx,\quad v=-\cos x$ :: $\sin x$ 的積分是 $-\cos x$，負號別掉。
- $\int x^2\sin x\,dx=-x^2\cos x+\int2x\cos x\,dx$ :: $-\int v\,du=-\int(-\cos x)(2x)\,dx$，負負得正。
- 第二次：$u=2x,\ dv=\cos x\,dx$ :: $x^2$ 降成 $2x$，還有一次。**同一類的函數繼續當 $u$**。
- $du=2\,dx,\quad v=\sin x$ :: 各自處理。
- $\begin{aligned}\int2x\cos x\,dx&=2x\sin x-\int2\sin x\,dx\\&=2x\sin x+2\cos x+C\end{aligned}$ :: 多項式消失，剩下基本公式。
- $\int x^2\sin x\,dx=-x^2\cos x+2x\sin x+2\cos x+C$ :: 代回第一次的結果。

== 表格法
重複分部的每一步都在做同一件事：一欄微分，一欄積分，正負號交替。把它排成表就叫表格法（tabular method）。

| 正負號 | $u$ 一直微分 | $dv$ 一直積分 |
|---|---|---|
| $+$ | $x^2$ | $\sin x$ |
| $-$ | $2x$ | $-\cos x$ |
| $+$ | $2$ | $-\sin x$ |
| | $0$ | $\cos x$ |

每一列的「正負號、左欄」乘上**下一列**的右欄：

$$\begin{aligned}&+x^2(-\cos x)-2x(-\sin x)+2(\cos x)\\&\quad=-x^2\cos x+2x\sin x+2\cos x\end{aligned}$$

:::widget techniques_tabular 表格法逐列產生
按「下一步」，一次長出一列。粗線標出這一步相乘的兩格。最後一題的左欄永遠不會變成 $0$，看看第三列出現什麼，以及那時該怎麼收尾。
:::

== 驗算與錯法
**微分回去。** 三項各自用乘法律：

$$\frac d{dx}[-x^2\cos x]=-2x\cos x+x^2\sin x$$
$$\frac d{dx}[2x\sin x]=2\sin x+2x\cos x$$
$$\frac d{dx}[2\cos x]=-2\sin x$$

相加：$\pm2x\cos x$ 抵銷，$\pm2\sin x$ 抵銷，剩下 $x^2\sin x$。

**常見錯法一。** 第二次把角色對調，令 $u=\cos x$、$dv=2x\,dx$。這會把第一次做的事倒回去，得到 $\int x^2\sin x\,dx=\int x^2\sin x\,dx$，白做一場。

**常見錯法二。** 第二次分部外面的係數或負號沒有乘到每一項。習慣上先把第二個積分單獨算完，加括號，再代回去。
::::

為什麼表格法的正負號會交替：每做一次分部積分，公式就貢獻一個負號。第一次的負號留在第二項，第二次再乘一個負號變回正，如此下去。它只是把重複的分部積分寫得省一點，沒有新的數學。左欄能微分到 $0$ 時最好用，也就是多項式乘 $e^{ax}$、$\sin ax$、$\cos ax$。

### 原式又出現了，怎麼辦

:::strategy 回到原式的解法
1. 把原積分叫做 $I$。
2. 分部一次或兩次，直到右邊又出現 $I$ 的倍數，例如 $I=(\text{某些項})-I$。
3. 移項，解出 $I$，像解一次方程式。
4. **最後**加上 $+C$。
:::

第 4 步常常讓人疑惑。右邊的積分還沒算出來之前，它本身就代表「一整族」函數，常數藏在裡面。移項之後左邊變成 $2I$，右邊已經沒有積分符號了，常數就要自己寫出來：$2I=(\text{某些項})+C_1$，除以 $2$ 得到 $I=\frac12(\text{某些項})+\frac{C_1}2$。$\frac{C_1}2$ 還是任意常數，重新叫它 $C$ 就好。

如果移項後 $I$ 的係數變成 $0$，得到 $0=0$，表示第二次把 $u$ 和 $dv$ 對調了，等於走回頭路。

:::example ch8/8.2/6 $\sec^3x$ 的積分
求 $\int\sec^3x\,dx$。

== 步驟
- $\sec^3x=\sec x\cdot\sec^2x$ :: 找出最複雜又積得出來的一塊：$\sec^2x$ 的積分是 $\tan x$。
- $u=\sec x,\quad dv=\sec^2x\,dx$ :: 剩下的 $\sec x$ 當 $u$。
- $du=\sec x\tan x\,dx,\quad v=\tan x$ :: 各自處理。
- $\int\sec^3x\,dx=\sec x\tan x-\int\sec x\tan^2x\,dx$ :: $v\,du=\tan x\cdot\sec x\tan x\,dx$。
- $=\sec x\tan x-\int\sec x(\sec^2x-1)\,dx$ :: 用 $\tan^2x=\sec^2x-1$，全部換成 $\sec$。
- $=\sec x\tan x-\int\sec^3x\,dx+\int\sec x\,dx$ :: 展開。原來的積分出現了，前面是負號，可以移項。
- $2\int\sec^3x\,dx=\sec x\tan x+\int\sec x\,dx$ :: 把 $\int\sec^3x\,dx$ 移到左邊。
- $\begin{aligned}&2\int\sec^3x\,dx\\&\quad=\sec x\tan x+\ln|\sec x+\tan x|+C_1\end{aligned}$ :: 基本公式第 12 條。積分符號消失，常數要寫出來。
- $\begin{aligned}&\int\sec^3x\,dx\\&\quad=\frac12\sec x\tan x+\frac12\ln|\sec x+\tan x|+C\end{aligned}$ :: 兩邊除以 $2$，$C=\frac{C_1}2$。

== 為什麼值得記
$\int\sec^3x\,dx$ 會在拋物線的弧長、含 $\sqrt{a^2+x^2}$ 的積分裡反覆出現。記法：$\sec x$ 的**導數**是 $\sec x\tan x$，$\sec x$ 的**積分**是 $\ln|\sec x+\tan x|$，$\sec^3x$ 的積分剛好是這兩個的平均。

同樣的做法適用於所有奇數次的 $\sec$：拆出 $\sec^2x$ 當 $dv$，其餘當 $u$。

== 驗算與錯法
**微分回去。** 先算兩塊：

$$\begin{aligned}\frac d{dx}[\sec x\tan x]&=\sec x\tan^2x+\sec^3x\\&=\sec x(\sec^2x-1)+\sec^3x\\&=2\sec^3x-\sec x\end{aligned}$$
$$\frac d{dx}\ln|\sec x+\tan x|=\frac{\sec x\tan x+\sec^2x}{\sec x+\tan x}=\sec x$$

相加除以 $2$：$\frac12(2\sec^3x-\sec x+\sec x)=\sec^3x$。

**常見錯法一。** 令 $u=\sec^2x$、$dv=\sec x\,dx$。$v=\ln|\sec x+\tan x|$，新積分變成 $\int2\sec^2x\tan x\ln|\sec x+\tan x|\,dx$，更難。

**常見錯法二。** 寫 $\frac{\sec^4x}4+C$。次方公式需要 $du=\sec x\tan x\,dx$，式子裡沒有 $\tan x$。
:::

:::warn 分部積分「證明」$0=1$？
對 $\int\frac1x\,dx$ 取 $u=\frac1x$、$dv=dx$，則 $du=-\frac1{x^2}dx$、$v=x$：
$$\int\frac1x\,dx=1+\int\frac1x\,dx$$
兩邊消掉積分，得到 $0=1$？問題在於不定積分代表一族函數，兩邊的常數不必相同。等式的正確讀法是「兩邊差一個常數」。改用定積分就沒事（區間不跨過 $x=0$ 這類沒定義的點）：$\big[1\big]_a^b=1-1=0$。
:::

### 長得像，方法卻不同

選 $u$ 之前，永遠先檢查代換。下面每一列的兩題只差一點點，左邊代換一步就完成，右邊一定要分部。

| 代換就好 | 為什麼 | 需要分部 | 為什麼 |
|---|---|---|---|
| $\int xe^{x^2}dx$ | $x^2$ 的導數在外面 | $\int xe^x\,dx$ | 指數裡是 $x$，外面的 $x$ 是多的 |
| $\int\frac{\ln x}x\,dx$ | $\ln x$ 的導數 $\frac1x$ 在外面 | $\int x\ln x\,dx$ | 外面是 $x$，不是 $\frac1x$ |
| $\int x\cos(x^2)\,dx$ | $x^2$ 的導數在外面 | $\int x^2\cos x\,dx$ | 多項式要靠微分降次 |
| $\int\frac{\arctan x}{1+x^2}dx$ | $\frac1{1+x^2}$ 就是 $\arctan x$ 的導數 | $\int\arctan x\,dx$ | 沒有現成的 $du$ |

判斷的動作都一樣：指著一塊當 $u$，在心裡微分它，再看剩下的部分是不是剛好等於那個導數乘上常數。是就代換，不是就考慮分部。

:::warn 分部積分最常丟分的四個地方
1. $v$ 的正負號。$\int\sin x\,dx=-\cos x$，$\int e^{-x}dx=-e^{-x}$。
2. $-\int v\,du$ 的負號沒有乘進括號裡的每一項。第二次分部的結果先加括號再代回。
3. 定積分只在最後一項代上下限，忘了 $uv$ 也要代。
4. 第二次分部把 $u$ 和 $dv$ 的角色對調，回到原點。
:::

:::quiz 8.2 選 u
$\int x^3\ln x\,dx$ 要怎麼選？
- [ ] $u=x^3$，$dv=\ln x\,dx$ :: 要先會積 $\ln x$，而且新積分裡還是有 $\ln x$。等式沒錯，但比較繞。
- [ ] $u=1$，$dv=x^3\ln x\,dx$ :: 求 $v$ 就要先會原題，沒有進展。
- [x] $u=\ln x$，$dv=x^3\,dx$ :: 對。$\ln x$ 微分變成 $\frac1x$，新積分是 $\int\frac{x^3}4dx$，答案 $\frac{x^4}4\ln x-\frac{x^4}{16}+C$。
- [ ] 不能用分部積分，要代換 $u=\ln x$ :: 代換後 $x=e^u$，變成 $\int ue^{4u}du$，還是得分部。直接分部比較快。
:::

:::quiz 8.2 該用哪一招
下列哪一個**不需要**分部積分？
- [ ] $\int x\cos x\,dx$ :: 多項式乘三角，取 $u=x$，要分部一次。
- [x] $\int x\cos(x^2)\,dx$ :: 對。$x^2$ 的導數 $2x$ 就在外面，令 $u=x^2$ 得 $\frac12\sin(x^2)+C$。先問代換，再問分部。
- [ ] $\int x^2e^{3x}dx$ :: 多項式乘指數，要分部兩次。
- [ ] $\int\arctan x\,dx$ :: 單獨一個反三角函數，取 $dv=dx$ 分部。
:::

:::quiz 8.2 定積分
$\int_0^1xe^x\,dx$ 等於？
- [ ] $e-1$ :: 這是 $\int_0^1e^x\,dx$。
- [ ] $0$ :: 代上限得到 $(1-1)e=0$，但下限是 $(0-1)e^0=-1$，要減掉。
- [ ] $-1$ :: 差在下限的符號：$0-(-1)=1$。被積函數大於等於 $0$，答案不可能是負的。
- [x] $1$ :: 對。$\big[(x-1)e^x\big]_0^1=0-(-1)=1$。
:::

:::quiz 8.2 表格法
用表格法算 $\int x^2e^{2x}dx$，三項的右欄依序是 $\frac12e^{2x}$、$\frac14e^{2x}$、$\frac18e^{2x}$。答案是？
- [x] $e^{2x}\big(\frac{x^2}2-\frac x2+\frac14\big)+C$ :: 對。$+x^2\cdot\frac12-2x\cdot\frac14+2\cdot\frac18$。
- [ ] $e^{2x}\big(\frac{x^2}2+\frac x2+\frac14\big)+C$ :: 正負號沒有交替，第二項應該是負的。
- [ ] $e^{2x}\big(x^2-2x+2\big)+C$ :: 積分 $e^{2x}$ 時漏了除以 $2$。這是 $\int x^2e^x\,dx$ 的係數。
- [ ] $e^{2x}\big(\frac{x^2}2-\frac x4+\frac18\big)+C$ :: 右欄對了，但左欄微分的係數沒乘：第二項是 $2x\cdot\frac14=\frac x2$，第三項是 $2\cdot\frac18=\frac14$。
:::

:::quiz 8.2 回到原式
設 $I=\int e^{x}\cos x\,dx$。分部兩次後得到 $I=e^x\cos x+e^x\sin x-I$。接下來？
- [ ] 兩邊的 $I$ 消掉，所以做錯了 :: 右邊是 $-I$，不是 $+I$，移項後是 $2I$，不會消掉。
- [ ] $I=e^x(\cos x+\sin x)+C$ :: 忘了右邊的 $-I$。移項後要除以 $2$。
- [x] $2I=e^x(\cos x+\sin x)+C_1$，再除以 $2$ :: 對。$I=\frac12e^x(\cos x+\sin x)+C$。微分檢查：$\frac12e^x(\cos x+\sin x-\sin x+\cos x)=e^x\cos x$。
- [ ] 再分部一次 :: 再做只會繼續循環。原式出現時就該停下來移項。
:::

:::quiz 8.2 面積圖
$u$、$v$ 都不是負的，而且一起遞增。$\int_a^bu\,dv$ 是曲線下方的面積，$\int_a^bv\,du$ 是曲線左邊的面積。$[uv]_a^b$ 代表什麼？
- [ ] 大長方形的面積 :: 只有起點在 $u=0$ 或 $v=0$ 時才是。一般還要扣掉左下角。
- [x] 大長方形減去左下角小長方形 :: 對。$u(b)v(b)-u(a)v(a)$，正好是藍色加黃色的 L 形區域。
- [ ] 曲線的長度 :: 弧長要積 $\sqrt{(dv)^2+(du)^2}$，和這裡無關。
- [ ] 兩塊面積的差 :: 是兩塊的**和**：$\int u\,dv+\int v\,du=[uv]_a^b$。
:::

## 三角函數的積分 {#trig 8.3}

:::why
家用插座的電流是 $i(t)=I_0\sin\omega t$。電阻發熱的功率正比於 $i^2$，所以平均功率要積 $\int\sin^2\omega t\,dt$。算出來 $\sin^2$ 在一個週期的平均是 $\frac12$，這就是「有效值等於峰值除以 $\sqrt2$」的來源。振動與訊號分析還要把不同頻率的波相乘再積分，也就是 $\int\sin mx\cos nx\,dx$。這些次方與乘積沒有現成公式，要先用恆等式改寫。
:::

:::video 8.3
:::

### 核心想法：留一個給 du，其餘換掉

$\int\sin^5x\cos x\,dx$ 很簡單。令 $u=\sin x$，$du=\cos x\,dx$：

$$\int\sin^5x\cos x\,dx=\int u^5\,du=\frac{\sin^6x}6+C$$

它簡單，是因為旁邊剛好有**一個** $\cos x$ 可以當 $du$。所以遇到 $\int\sin^mx\cos^nx\,dx$，目標就是：留一個因子給 $du$，把其餘的全部換成另一個函數。能不能換，看剩下的次方是不是偶數，因為恆等式 $\sin^2x+\cos^2x=1$ 只認識平方。

:::predict $\int\sin^3x\cos^4x\,dx$ 要留 $\sin x$ 還是 $\cos x$？
留 $\sin x$。拿走一個之後剩下 $\sin^2x$，可以換成 $1-\cos^2x$，全部變成 $\cos$。如果留 $\cos x$，剩下 $\cos^3x$ 是奇數次，$\cos^3x=(1-\sin^2x)^{3/2}$ 會冒出根號。**要拆的是奇數次的那個。**
:::

:::strategy $\int\sin^mx\cos^nx\,dx$ 的三種情形
1. **$\sin$ 的次方是正奇數** $m=2k+1$：留一個 $\sin x$，其餘換成 $\cos$，令 $u=\cos x$。
$$\int\sin^{2k+1}x\cos^nx\,dx=\int(1-\cos^2x)^k\cos^nx\ \sin x\,dx$$
2. **$\cos$ 的次方是正奇數** $n=2k+1$：留一個 $\cos x$，其餘換成 $\sin$，令 $u=\sin x$。
$$\int\sin^mx\cos^{2k+1}x\,dx=\int\sin^mx\,(1-\sin^2x)^k\cos x\,dx$$
3. **兩個都是非負偶數**：沒有因子可以留，用降冪公式，次方會減半。
$$\sin^2x=\frac{1-\cos2x}2,\qquad\cos^2x=\frac{1+\cos2x}2$$
:::

前兩種情形中，另一個函數的次方可以是**任何實數**，例如 $\frac1{\sqrt{\sin x}}$，因為它只是跟著變成 $u^{-1/2}$。兩個都是奇數時，兩種拆法都行，拆次方小的那個比較省事。

:::widget techniques_sincos 奇偶決策
調整 $m$、$n$，先自己判斷該拆哪一個，再按按鈕。選錯時會看到剩下的次方卡在哪裡；選對時會列出代換後的多項式，並用反導函數與數值積分各算一次圖中的面積，互相對照。
:::

降冪公式從哪裡來：$\cos2x=\cos^2x-\sin^2x$。用 $\sin^2x=1-\cos^2x$ 代入得到 $\cos2x=2\cos^2x-1$，解出 $\cos^2x$；用 $\cos^2x=1-\sin^2x$ 代入得到 $\cos2x=1-2\sin^2x$，解出 $\sin^2x$。記法：$x=0$ 時 $\cos^20=1$，所以 $\cos^2x$ 用加號；$\sin^20=0$，所以 $\sin^2x$ 用減號。

<figure data-fig="sin2" style="margin:0"><svg viewBox="0 0 560 280" role="img" aria-label="sin²x 永遠不是負的，在中線 1/2 上下擺動，一個 sin 週期內擺兩次" style="display:block;margin:.4rem auto;width:100%;max-width:600px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M51.7 144.4L51.7 144.4L56.8 144.0L61.9 142.7L66.9 140.6L72.0 137.7L77.0 134.1L82.1 129.8L87.2 125.0L92.2 119.7L97.3 114.0L102.3 108.0L107.4 101.9L112.4 95.8L117.5 89.8L122.6 83.9L127.6 78.4L132.7 73.3L137.7 68.7L142.8 64.8L147.9 61.6L152.9 59.1L158.0 57.4L163.0 56.5L168.1 56.5L173.2 57.4L178.2 59.1L183.3 61.6L188.3 64.8L193.4 68.7L198.4 73.3L203.5 78.4L208.6 83.9L213.6 89.8L218.7 95.8L223.7 101.9L228.8 108.0L233.9 114.0L238.9 119.7L244.0 125.0L249.0 129.8L254.1 134.1L259.2 137.7L264.2 140.6L269.3 142.7L274.3 144.0L279.4 144.4L284.4 144.0L289.5 142.7L294.6 140.6L299.6 137.7L304.7 134.1L309.7 129.8L314.8 125.0L319.9 119.7L324.9 114.0L330.0 108.0L335.0 101.9L340.1 95.8L345.2 89.8L350.2 83.9L355.3 78.4L360.3 73.3L365.4 68.7L370.5 64.8L375.5 61.6L380.6 59.1L385.6 57.4L390.7 56.5L395.7 56.5L400.8 57.4L405.9 59.1L410.9 61.6L416.0 64.8L421.0 68.7L426.1 73.3L431.2 78.4L436.2 83.9L441.3 89.8L446.3 95.8L451.4 101.9L456.5 108.0L461.5 114.0L466.6 119.7L471.6 125.0L476.7 129.8L481.7 134.1L486.8 137.7L491.9 140.6L496.9 142.7L502.0 144.0L507.0 144.4L507.0 144.4Z" fill="#dfe7f5"/><path d="M51.7 100.4L507.0 100.4" stroke="#a86b07" stroke-width="2" stroke-dasharray="6 5"/><path d="M51.7 144.4L56.8 138.3L61.9 132.2L66.9 126.1L72.0 120.1L77.0 114.3L82.1 108.6L87.2 103.1L92.2 97.8L97.3 92.7L102.3 87.8L107.4 83.3L112.4 79.0L117.5 75.1L122.6 71.4L127.6 68.2L132.7 65.3L137.7 62.8L142.8 60.7L147.9 59.0L152.9 57.7L158.0 56.9L163.0 56.5L168.1 56.5L173.2 56.9L178.2 57.7L183.3 59.0L188.3 60.7L193.4 62.8L198.4 65.3L203.5 68.2L208.6 71.4L213.6 75.1L218.7 79.0L223.7 83.3L228.8 87.8L233.9 92.7L238.9 97.8L244.0 103.1L249.0 108.6L254.1 114.3L259.2 120.1L264.2 126.1L269.3 132.2L274.3 138.3L279.4 144.4L284.4 150.5L289.5 156.6L294.6 162.7L299.6 168.7L304.7 174.5L309.7 180.2L314.8 185.7L319.9 191.0L324.9 196.1L330.0 201.0L335.0 205.5L340.1 209.8L345.2 213.7L350.2 217.4L355.3 220.6L360.3 223.5L365.4 226.0L370.5 228.1L375.5 229.8L380.6 231.1L385.6 231.9L390.7 232.3L395.7 232.3L400.8 231.9L405.9 231.1L410.9 229.8L416.0 228.1L421.0 226.0L426.1 223.5L431.2 220.6L436.2 217.4L441.3 213.7L446.3 209.8L451.4 205.5L456.5 201.0L461.5 196.1L466.6 191.0L471.6 185.7L476.7 180.2L481.7 174.5L486.8 168.7L491.9 162.7L496.9 156.6L502.0 150.5L507.0 144.4" stroke="#9aa3b5" stroke-width="1.8" stroke-dasharray="3 4" fill="none"/><text x="507" y="92" font-size="14" font-weight="600" fill="#a86b07" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">平均 1/2</text><text x="419" y="226" font-size="14" font-weight="600" fill="#6b7489" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">sin x</text><path d="M30.0 144.4H530.0M51.7 250.0V30.0" stroke="#77716a" fill="none"/><path d="M51.7 144.4L56.8 144.0L61.9 142.7L66.9 140.6L72.0 137.7L77.0 134.1L82.1 129.8L87.2 125.0L92.2 119.7L97.3 114.0L102.3 108.0L107.4 101.9L112.4 95.8L117.5 89.8L122.6 83.9L127.6 78.4L132.7 73.3L137.7 68.7L142.8 64.8L147.9 61.6L152.9 59.1L158.0 57.4L163.0 56.5L168.1 56.5L173.2 57.4L178.2 59.1L183.3 61.6L188.3 64.8L193.4 68.7L198.4 73.3L203.5 78.4L208.6 83.9L213.6 89.8L218.7 95.8L223.7 101.9L228.8 108.0L233.9 114.0L238.9 119.7L244.0 125.0L249.0 129.8L254.1 134.1L259.2 137.7L264.2 140.6L269.3 142.7L274.3 144.0L279.4 144.4L284.4 144.0L289.5 142.7L294.6 140.6L299.6 137.7L304.7 134.1L309.7 129.8L314.8 125.0L319.9 119.7L324.9 114.0L330.0 108.0L335.0 101.9L340.1 95.8L345.2 89.8L350.2 83.9L355.3 78.4L360.3 73.3L365.4 68.7L370.5 64.8L375.5 61.6L380.6 59.1L385.6 57.4L390.7 56.5L395.7 56.5L400.8 57.4L405.9 59.1L410.9 61.6L416.0 64.8L421.0 68.7L426.1 73.3L431.2 78.4L436.2 83.9L441.3 89.8L446.3 95.8L451.4 101.9L456.5 108.0L461.5 114.0L466.6 119.7L471.6 125.0L476.7 129.8L481.7 134.1L486.8 137.7L491.9 140.6L496.9 142.7L502.0 144.0L507.0 144.4" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M279.4 144.4v5" stroke="#77716a"/><text x="279" y="163" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π</text><path d="M507.0 144.4v5" stroke="#77716a"/><text x="507" y="163" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2π</text><text x="45" y="61" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="45" y="237" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><text x="180" y="47" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">sin²x = 1/2 − (1/2)cos 2x</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">sin²x 永遠不是負的，在中線 1/2 上下擺動，一個 sin 週期內擺兩次</p></figure>

$\sin^2x$ 在 $0$ 和 $1$ 之間上下對稱地擺動，中線是 $\frac12$，頻率是原來的兩倍。圖上看得到的這兩件事，就是 $\frac12-\frac12\cos2x$ 的兩項。

### 正弦與餘弦的例題

:::example ch8/8.3/1 $\sin$ 是奇數次
求 $\int\sin^3x\cos^4x\,dx$。

== 步驟
- $\sin^3x\cos^4x=\sin^2x\cos^4x\cdot\sin x$ :: $\sin$ 是 $3$ 次，奇數。留一個 $\sin x$ 準備給 $du$。
- $=(1-\cos^2x)\cos^4x\cdot\sin x$ :: 剩下的 $\sin^2x$ 換成 $1-\cos^2x$。現在除了留下的那個，全部都是 $\cos$。
- $u=\cos x,\quad du=-\sin x\,dx$ :: 注意負號，$\sin x\,dx=-du$。
- $\int\sin^3x\cos^4x\,dx=-\int(1-u^2)u^4\,du$ :: 全部換成 $u$。
- $=-\int(u^4-u^6)\,du=-\frac{u^5}5+\frac{u^7}7+C$ :: 先展開再逐項積分。負號要乘進每一項。
- $=-\frac{\cos^5x}5+\frac{\cos^7x}7+C$ :: 換回 $x$。

== 換另一種拆法會怎樣
若留 $\cos x$、令 $u=\sin x$，剩下的是 $\sin^3x\cos^3x$：

$$\int\sin^3x\cos^3x\cdot\cos x\,dx=\int u^3(1-u^2)^{3/2}\,du\quad(\cos x\ge0)$$

出現了分數次方，沒有變簡單。偶數次的那個拿走一個之後變成奇數，恆等式就用不上了。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}\frac d{dx}\Big[-\frac{\cos^5x}5+\frac{\cos^7x}7\Big]&=\cos^4x\sin x-\cos^6x\sin x\\&=\cos^4x\sin x(1-\cos^2x)\\&=\sin^3x\cos^4x\end{aligned}$$

第一項：$-\frac15\cdot5\cos^4x\cdot(-\sin x)=\cos^4x\sin x$。

**常見錯法一。** 忘了 $du=-\sin x\,dx$ 的負號，兩項的正負都相反。檢查方法：在 $0\lt x\lt\frac\pi2$ 被積函數是正的，答案應該遞增。

**常見錯法二。** 沒展開就積分，寫成 $-\big(u-\frac{u^3}3\big)\cdot\frac{u^5}5$。乘積不能分開積。
:::

:::example ch8/8.3/2 $\cos$ 是奇數次，$\sin$ 是負的分數次
求 $\int_{\pi/6}^{\pi/3}\frac{\cos^3x}{\sqrt{\sin x}}\,dx$。

== 步驟
- $\frac{\cos^3x}{\sqrt{\sin x}}=(\sin x)^{-1/2}\cos^2x\cdot\cos x$ :: $\cos$ 是 $3$ 次，奇數，留一個 $\cos x$。$\sin$ 的次方是 $-\frac12$，沒有關係。
- $=(\sin x)^{-1/2}(1-\sin^2x)\cdot\cos x$ :: $\cos^2x$ 換成 $1-\sin^2x$。
- $u=\sin x,\quad du=\cos x\,dx$ :: 這次沒有負號。
- $x=\frac\pi6\Rightarrow u=\frac12,\qquad x=\frac\pi3\Rightarrow u=\frac{\sqrt3}2$ :: 上下限換成 $u$ 的值。
- $\int_{1/2}^{\sqrt3/2}(u^{-1/2}-u^{3/2})\,du$ :: 展開：$u^{-1/2}\cdot u^2=u^{3/2}$。
- $=\Big[2u^{1/2}-\frac25u^{5/2}\Big]_{1/2}^{\sqrt3/2}$ :: 次方加一，除以新次方。$\frac1{1/2}=2$，$\frac1{5/2}=\frac25$。
- 上限：$2\Big(\frac{\sqrt3}2\Big)^{1/2}-\frac25\Big(\frac{\sqrt3}2\Big)^{5/2}\approx1.5820$ :: $\big(\frac{\sqrt3}2\big)^{1/2}\approx0.93060$，再乘 $\frac34$ 得到 $\frac52$ 次方 $0.69795$。
- 下限：$\sqrt2-\frac{\sqrt2}{20}=\frac{19\sqrt2}{20}\approx1.3435$ :: $2\cdot\frac1{\sqrt2}=\sqrt2$；$\big(\frac12\big)^{5/2}=\frac{\sqrt2}8$，乘 $\frac25$ 得 $\frac{\sqrt2}{20}$。
- $\int_{\pi/6}^{\pi/3}\frac{\cos^3x}{\sqrt{\sin x}}\,dx\approx1.5820-1.3435\approx0.239$ :: 上限減下限。

== 圖形
<figure data-fig="cos3" style="margin:0"><svg viewBox="0 0 460 270" role="img" aria-label="從 π/6 到 π/3 的面積約 0.239" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M179.7 223.8L179.7 75.5L181.0 77.7L182.4 79.9L183.7 82.1L185.1 84.2L186.4 86.4L187.8 88.5L189.1 90.6L190.5 92.7L191.9 94.7L193.2 96.8L194.6 98.8L195.9 100.8L197.3 102.7L198.6 104.7L200.0 106.6L201.3 108.5L202.7 110.4L204.0 112.3L205.4 114.1L206.7 116.0L208.1 117.8L209.4 119.6L210.8 121.3L212.1 123.1L213.5 124.8L214.9 126.6L216.2 128.3L217.6 130.0L218.9 131.6L220.3 133.3L221.6 134.9L223.0 136.5L224.3 138.1L225.7 139.7L227.0 141.3L228.4 142.8L229.7 144.3L231.1 145.8L232.4 147.3L233.8 148.8L235.1 150.3L236.5 151.7L237.9 153.1L239.2 154.5L240.6 155.9L241.9 157.3L243.3 158.7L244.6 160.0L246.0 161.3L247.3 162.6L248.7 163.9L250.0 165.2L251.4 166.5L252.7 167.7L254.1 168.9L255.4 170.1L256.8 171.3L258.1 172.5L259.5 173.7L260.9 174.8L262.2 176.0L263.6 177.1L264.9 178.2L266.3 179.3L267.6 180.3L269.0 181.4L270.3 182.4L271.7 183.4L273.0 184.4L274.4 185.4L275.7 186.4L277.1 187.4L278.4 188.3L279.8 189.3L281.1 190.2L282.5 191.1L283.9 192.0L285.2 192.8L286.6 193.7L287.9 194.5L289.3 195.3L290.6 196.2L292.0 197.0L293.3 197.7L294.7 198.5L296.0 199.3L297.4 200.0L298.7 200.7L300.1 201.4L301.4 202.1L301.4 223.8Z" fill="#dfe7f5"/><path d="M30.0 223.8H430.0M57.9 240.0V30.0" stroke="#77716a" fill="none"/><path d="M155.6 31.3L158.6 37.2L161.5 43.0L164.5 48.7L167.5 54.2L170.4 59.6L173.4 64.8L176.4 70.0L179.4 75.0L182.3 79.8L185.3 84.6L188.3 89.3L191.3 93.8L194.2 98.3L197.2 102.7L200.2 106.9L203.2 111.1L206.1 115.2L209.1 119.1L212.1 123.0L215.1 126.8L218.0 130.5L221.0 134.2L224.0 137.7L226.9 141.2L229.9 144.5L232.9 147.8L235.9 151.0L238.8 154.2L241.8 157.2L244.8 160.2L247.8 163.1L250.7 165.9L253.7 168.6L256.7 171.2L259.7 173.8L262.6 176.3L265.6 178.7L268.6 181.1L271.6 183.3L274.5 185.5L277.5 187.7L280.5 189.7L283.4 191.7L286.4 193.6L289.4 195.4L292.4 197.2L295.3 198.9L298.3 200.5L301.3 202.1L304.3 203.6L307.2 205.0L310.2 206.4L313.2 207.6L316.2 208.9L319.1 210.1L322.1 211.2L325.1 212.2L328.1 213.2L331.0 214.2L334.0 215.1L337.0 215.9L339.9 216.7L342.9 217.4L345.9 218.1L348.9 218.7L351.8 219.3L354.8 219.8L357.8 220.3L360.8 220.8L363.7 221.2L366.7 221.6L369.7 221.9L372.7 222.2L375.6 222.5L378.6 222.7L381.6 222.9L384.6 223.1L387.5 223.3L390.5 223.4L393.5 223.5L396.4 223.6L399.4 223.7L402.4 223.7L405.4 223.8L408.3 223.8L411.3 223.8L414.3 223.8L417.3 223.8L420.2 223.8L423.2 223.8" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M179.7 223.8v5" stroke="#77716a"/><text x="180" y="243" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/6</text><path d="M301.4 223.8v5" stroke="#77716a"/><text x="301" y="243" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/3</text><path d="M423.2 223.8v5" stroke="#77716a"/><text x="423" y="243" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/2</text><text x="51" y="148" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">0.5</text><text x="51" y="67" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="186" y="62" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = cos³x / √(sin x)</text><text x="225" y="192" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">0.239</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">從 π/6 到 π/3 的面積約 0.239</p></figure>

函數從 $f(\frac\pi6)\approx0.919$ 降到 $f(\frac\pi3)\approx0.134$，底寬 $\frac\pi6\approx0.524$。用梯形粗估：$0.524\times\frac{0.919+0.134}2\approx0.276$。曲線落在梯形斜邊的下方，實際面積比較小，$0.239$ 合理。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}&\frac d{dx}\Big[2(\sin x)^{1/2}-\frac25(\sin x)^{5/2}\Big]\\&\quad=(\sin x)^{-1/2}\cos x-(\sin x)^{3/2}\cos x\\&\quad=\frac{\cos x(1-\sin^2x)}{\sqrt{\sin x}}\\&\quad=\frac{\cos^3x}{\sqrt{\sin x}}\end{aligned}$$

**數值核對。** 中點 $x=\frac\pi4$ 的函數值是 $\frac{(\sqrt2/2)^3}{(\sqrt2/2)^{1/2}}=\big(\frac{\sqrt2}2\big)^{5/2}\approx0.420$。辛普森公式 $\frac{0.524}6(0.919+4\times0.420+0.134)\approx0.239$。

**常見錯法。** 換成 $u$ 之後，上下限還寫 $\frac\pi6$、$\frac\pi3$。那會把角度當成 $\sin$ 值代進去。
:::

:::example ch8/8.3/3 偶數次，用降冪公式
求 $\int\cos^4x\,dx$。

== 步驟
- $m=0,\ n=4$，兩個都是偶數 :: 沒有奇數次可以留，改用降冪公式。
- $\cos^4x=(\cos^2x)^2=\Big(\frac{1+\cos2x}2\Big)^2$ :: 先寫成平方的平方，再代入。
- $=\frac14+\frac{\cos2x}2+\frac{\cos^22x}4$ :: 展開。中間項是 $2\cdot\frac12\cdot\frac{\cos2x}2$。
- $\cos^22x=\frac{1+\cos4x}2$ :: 還有平方，再降一次。角度從 $2x$ 變成 $4x$。
- $\begin{aligned}\cos^4x&=\frac14+\frac{\cos2x}2+\frac18+\frac{\cos4x}8\\&=\frac38+\frac{\cos2x}2+\frac{\cos4x}8\end{aligned}$ :: 合併常數 $\frac14+\frac18=\frac38$。現在沒有任何次方了。
- $\int\cos^4x\,dx=\frac{3x}8+\frac12\cdot\frac{\sin2x}2+\frac18\cdot\frac{\sin4x}4+C$ :: $\int\cos kx\,dx=\frac{\sin kx}k$，每一項都要除以角度的係數。
- $=\frac{3x}8+\frac{\sin2x}4+\frac{\sin4x}{32}+C$ :: 整理。

== 每一項的意思
$\frac38$ 是 $\cos^4x$ 的長期平均值，其餘兩項是上下振盪，一個週期的淨面積是 $0$。所以積一整個週期 $[0,2\pi]$，直接得到 $\frac38\cdot2\pi=\frac{3\pi}4$。

從圖形看：$\cos^2x$ 的平均是 $\frac12$，再平方之後小的值被壓得更低，平均降到 $\frac38$，方向正確。

== 驗算與錯法
**微分回去。**

$$\frac d{dx}\Big[\frac{3x}8+\frac{\sin2x}4+\frac{\sin4x}{32}\Big]=\frac38+\frac{\cos2x}2+\frac{\cos4x}8$$

再用 $\cos4x=2\cos^22x-1$ 換回去：$\frac38-\frac18+\frac{\cos2x}2+\frac{\cos^22x}4=\Big(\frac{1+\cos2x}2\Big)^2=\cos^4x$。

代點檢查：$x=0$ 時 $\frac38+\frac12+\frac18=1=\cos^40$。

**常見錯法一。** 寫 $\frac{\cos^5x}5$。沒有 $du=-\sin x\,dx$，次方公式不能用。

**常見錯法二。** 第二次降冪時寫成 $\cos^22x=\frac{1+\cos2x}2$。角度要加倍，是 $\cos4x$。
:::

### 華利斯公式

積分範圍剛好是 $0$ 到 $\frac\pi2$ 時，有現成的公式。

:::theorem 華利斯公式（Wallis's Formulas）
**a.** $n$ 是奇數（$n\ge3$）：
$$\int_0^{\pi/2}\cos^nx\,dx=\Big(\frac23\Big)\Big(\frac45\Big)\Big(\frac67\Big)\cdots\Big(\frac{n-1}n\Big)$$
**b.** $n$ 是偶數（$n\ge2$）：
$$\int_0^{\pi/2}\cos^nx\,dx=\Big(\frac12\Big)\Big(\frac34\Big)\Big(\frac56\Big)\cdots\Big(\frac{n-1}n\Big)\Big(\frac\pi2\Big)$$
把 $\cos^nx$ 換成 $\sin^nx$，公式同樣成立。
:::

用例題 3 檢查：$\int_0^{\pi/2}\cos^4x\,dx=\frac12\cdot\frac34\cdot\frac\pi2=\frac{3\pi}{16}$。代反導函數得到 $\frac38\cdot\frac\pi2+0+0=\frac{3\pi}{16}$，相同。

只有上下限是 $0$ 和 $\frac\pi2$ 才能直接用。偶數才有 $\frac\pi2$，因為偶數次有常數平均值；奇數次用 $u=\sin x$ 積出來是多項式，代 $0$ 和 $1$ 得到有理數。

:::supp 華利斯公式怎麼來的：分部積分加上「回到原式」
設 $J_n=\int_0^{\pi/2}\cos^nx\,dx$，$n\ge2$。取 $u=\cos^{n-1}x$、$dv=\cos x\,dx$，則 $du=-(n-1)\cos^{n-2}x\sin x\,dx$、$v=\sin x$：

$$J_n=\Big[\cos^{n-1}x\sin x\Big]_0^{\pi/2}+(n-1)\int_0^{\pi/2}\cos^{n-2}x\sin^2x\,dx$$

中括號在兩端都是 $0$。用 $\sin^2x=1-\cos^2x$：

$$\begin{aligned}J_n&=(n-1)J_{n-2}-(n-1)J_n\\ nJ_n&=(n-1)J_{n-2}\\J_n&=\frac{n-1}nJ_{n-2}\end{aligned}$$

每次降兩階。奇數一路降到 $J_1=1$，偶數降到 $J_0=\frac\pi2$，就是上面兩條公式。$\sin$ 的版本：令 $x\to\frac\pi2-x$，圖形左右翻轉，面積不變。
:::

### 正割與正切的次方

同樣的想法，換一組導數：$(\tan x)'=\sec^2x$，$(\sec x)'=\sec x\tan x$。所以能留給 $du$ 的是 **$\sec^2x$** 或 **$\sec x\tan x$**，其餘用 $\sec^2x=1+\tan^2x$ 換掉。

:::strategy $\int\sec^mx\tan^nx\,dx$ 的五種情形
1. **$\sec$ 是正偶數次** $m=2k$：留 $\sec^2x$，其餘換成 $\tan$，令 $u=\tan x$。
$$\begin{aligned}&\int\sec^{2k}x\tan^nx\,dx\\&\quad=\int(1+\tan^2x)^{k-1}\tan^nx\ \sec^2x\,dx\end{aligned}$$
2. **$\tan$ 是正奇數次** $n=2k+1$：留 $\sec x\tan x$，其餘換成 $\sec$，令 $u=\sec x$。
$$\begin{aligned}&\int\sec^mx\tan^{2k+1}x\,dx\\&\quad=\int\sec^{m-1}x\,(\sec^2x-1)^k\ \sec x\tan x\,dx\end{aligned}$$
3. **沒有 $\sec$，$\tan$ 是正偶數次**：把一個 $\tan^2x$ 換成 $\sec^2x-1$，展開，需要時重複。
$$\int\tan^nx\,dx=\int\tan^{n-2}x(\sec^2x-1)\,dx$$
4. **只有 $\sec$ 的正奇數次** $\int\sec^mx\,dx$：分部積分，見 8.2 的例題 6。$m=1$ 直接用公式。
5. **都不符合**：全部寫成 $\sin$ 和 $\cos$ 再看。
:::

| | $\sin$、$\cos$ | $\sec$、$\tan$ |
|---|---|---|
| 可以留給 $du$ 的 | $\sin x$ 或 $\cos x$ | $\sec^2x$ 或 $\sec x\tan x$ |
| 換掉其餘的恆等式 | $\sin^2x+\cos^2x=1$ | $1+\tan^2x=\sec^2x$ |
| 好做的情形 | 有一個是奇數次 | $\sec$ 偶數次，或 $\tan$ 奇數次 |
| 麻煩的情形 | 兩個都偶數：降冪 | $\sec$ 奇數且 $\tan$ 偶數：換成 $\sec$ 後分部 |

$\csc$、$\cot$ 的做法完全相同，只是 $(\cot x)'=-\csc^2x$、$(\csc x)'=-\csc x\cot x$ 多一個負號。

:::example ch8/8.3/4 $\tan$ 是奇數次
求 $\int\frac{\tan^3x}{\sqrt{\sec x}}\,dx$，其中 $\sec x\gt0$。

== 步驟
- $\frac{\tan^3x}{\sqrt{\sec x}}=(\sec x)^{-1/2}\tan^3x$ :: 把根號寫成次方。$\tan$ 是 $3$ 次，奇數，屬於第 2 種情形。
- $=(\sec x)^{-3/2}\tan^2x\cdot(\sec x\tan x)$ :: 留出 $\sec x\tan x$。原本沒有整數個 $\sec$ 可以拿，就從次方借一個：$-\frac12-1=-\frac32$。
- $=(\sec x)^{-3/2}(\sec^2x-1)\cdot(\sec x\tan x)$ :: 剩下的 $\tan^2x$ 換成 $\sec^2x-1$。
- $u=\sec x,\quad du=\sec x\tan x\,dx$ :: 留下的正好是 $du$。
- $\int u^{-3/2}(u^2-1)\,du=\int(u^{1/2}-u^{-3/2})\,du$ :: 展開：$-\frac32+2=\frac12$。
- $=\frac23u^{3/2}+2u^{-1/2}+C$ :: 第二項：$-\frac{u^{-1/2}}{-1/2}=+2u^{-1/2}$，兩個負號變正。
- $=\frac23(\sec x)^{3/2}+2(\sec x)^{-1/2}+C$ :: 換回 $x$。

== 也可以全部換成 sin、cos
$\tan^3x=\frac{\sin^3x}{\cos^3x}$，$\frac1{\sqrt{\sec x}}=(\cos x)^{1/2}$，所以

$$\int\sin^3x(\cos x)^{-5/2}\,dx$$

$\sin$ 是奇數次，留一個 $\sin x$，令 $w=\cos x$：

$$\begin{aligned}-\int(1-w^2)w^{-5/2}\,dw&=-\int(w^{-5/2}-w^{-1/2})\,dw\\&=\frac23w^{-3/2}+2w^{1/2}+C\end{aligned}$$

$w^{-3/2}=(\sec x)^{3/2}$，$w^{1/2}=(\sec x)^{-1/2}$，答案相同。

== 驗算與錯法
**微分回去。** 用 $(\sec x)'=\sec x\tan x$：

$$\begin{aligned}&\frac d{dx}\Big[\frac23(\sec x)^{3/2}+2(\sec x)^{-1/2}\Big]\\&\quad=(\sec x)^{1/2}\sec x\tan x-(\sec x)^{-3/2}\sec x\tan x\end{aligned}$$
$$=(\sec x)^{-1/2}\tan x(\sec^2x-1)=\frac{\tan^3x}{\sqrt{\sec x}}$$

**常見錯法。** 令 $u=\tan x$。那需要留 $\sec^2x$，會剩下 $(\sec x)^{-5/2}$，換成 $\tan$ 就變成 $(1+u^2)^{-5/4}$，做不下去。$\sec$ 的次方不是正偶數時，不要選 $u=\tan x$。
:::

:::example ch8/8.3/5 $\sec$ 是偶數次
求 $\int\sec^43x\tan^33x\,dx$。

== 步驟
- $\sec^43x\tan^33x=\sec^23x\tan^33x\cdot\sec^23x$ :: $\sec$ 是 $4$ 次，偶數，留一個 $\sec^23x$。
- $=(1+\tan^23x)\tan^33x\cdot\sec^23x$ :: 剩下的 $\sec^23x$ 換成 $1+\tan^23x$。
- $u=\tan3x,\quad du=3\sec^23x\,dx$ :: 連鎖律多一個 $3$，所以 $\sec^23x\,dx=\frac13du$。
- $\int\sec^43x\tan^33x\,dx=\frac13\int(1+u^2)u^3\,du$ :: 全部換成 $u$。
- $=\frac13\int(u^3+u^5)\,du=\frac13\Big(\frac{u^4}4+\frac{u^6}6\Big)+C$ :: 展開，逐項積分。
- $=\frac{\tan^43x}{12}+\frac{\tan^63x}{18}+C$ :: $\frac13$ 乘進每一項，換回 $x$。

== 另一種拆法，答案差一個常數
$\tan$ 是 $3$ 次，也是奇數，所以第 2 種情形同樣適用。留 $\sec3x\tan3x$，令 $w=\sec3x$：

$$\frac13\int w^3(w^2-1)\,dw=\frac{\sec^63x}{18}-\frac{\sec^43x}{12}+C$$

兩個答案長得不同。令 $t=\tan3x$、$\sec^23x=t^2+1$ 代入第二個：

$$\frac{(t^2+1)^3}{18}-\frac{(t^2+1)^2}{12}=\frac{t^6}{18}+\frac{t^4}{12}-\frac1{36}$$

和第一個只差常數 $-\frac1{36}$，兩個都對。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}&\frac d{dx}\Big[\frac{\tan^43x}{12}+\frac{\tan^63x}{18}\Big]\\&\quad=\frac{4\tan^33x}{12}\cdot3\sec^23x+\frac{6\tan^53x}{18}\cdot3\sec^23x\end{aligned}$$
$$=\tan^33x\sec^23x(1+\tan^23x)=\tan^33x\sec^43x$$

**常見錯法。** 漏掉 $\frac13$，答案變成三倍。被積函數裡有 $3x$ 時，先把 $du$ 寫出來再換，不要用心算。
:::

:::example ch8/8.3/6 只有 $\tan$ 的偶數次
求 $\int_0^{\pi/4}\tan^4x\,dx$。

== 步驟
- $\tan^4x=\tan^2x(\sec^2x-1)$ :: 沒有 $\sec$，$\tan$ 是偶數次，屬於第 3 種情形。把**一個** $\tan^2x$ 換掉就好。
- $\int\tan^4x\,dx=\int\tan^2x\sec^2x\,dx-\int\tan^2x\,dx$ :: 展開。第一項已經是 $u^2\,du$ 的型。
- $\int\tan^2x\sec^2x\,dx=\frac{\tan^3x}3$ :: 令 $u=\tan x$，$du=\sec^2x\,dx$。
- $\int\tan^2x\,dx=\int(\sec^2x-1)\,dx=\tan x-x$ :: 還有 $\tan^2x$，再換一次。
- $\int\tan^4x\,dx=\frac{\tan^3x}3-\tan x+x+C$ :: 減去整個括號，所以 $-x$ 變成 $+x$。
- $\Big[\frac{\tan^3x}3-\tan x+x\Big]_0^{\pi/4}=\frac13-1+\frac\pi4$ :: $\tan\frac\pi4=1$，下限三項都是 $0$。
- $=\frac\pi4-\frac23\approx0.119$ :: 整理。

== 圖形
<figure data-fig="tan4" style="margin:0"><svg viewBox="0 0 460 270" role="img" aria-label="從 0 到 π/4 的面積約 0.119" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M68.1 223.2L68.1 223.2L71.4 223.2L74.7 223.2L78.1 223.2L81.4 223.2L84.7 223.2L88.0 223.2L91.4 223.2L94.7 223.2L98.0 223.2L101.3 223.2L104.7 223.2L108.0 223.2L111.3 223.2L114.6 223.2L118.0 223.1L121.3 223.1L124.6 223.1L127.9 223.1L131.3 223.1L134.6 223.0L137.9 223.0L141.2 223.0L144.6 222.9L147.9 222.9L151.2 222.8L154.5 222.7L157.9 222.6L161.2 222.6L164.5 222.4L167.8 222.3L171.2 222.2L174.5 222.1L177.8 221.9L181.1 221.7L184.5 221.5L187.8 221.3L191.1 221.1L194.4 220.8L197.7 220.6L201.1 220.3L204.4 219.9L207.7 219.6L211.0 219.2L214.4 218.7L217.7 218.3L221.0 217.7L224.3 217.2L227.7 216.6L231.0 216.0L234.3 215.3L237.6 214.5L241.0 213.7L244.3 212.8L247.6 211.9L250.9 210.9L254.3 209.8L257.6 208.6L260.9 207.3L264.2 206.0L267.6 204.5L270.9 203.0L274.2 201.3L277.5 199.5L280.9 197.6L284.2 195.5L287.5 193.3L290.8 191.0L294.2 188.4L297.5 185.7L300.8 182.8L304.1 179.7L307.5 176.4L310.8 172.8L314.1 169.0L317.4 165.0L320.8 160.6L324.1 155.9L327.4 151.0L330.7 145.6L334.1 139.9L337.4 133.8L340.7 127.3L344.0 120.3L347.3 112.8L350.7 104.8L354.0 96.2L357.3 87.0L360.6 77.1L364.0 66.5L367.3 55.2L367.3 223.2Z" fill="#dfe7f5"/><path d="M30.0 223.2H430.0M68.1 240.0V30.0" stroke="#77716a" fill="none"/><path d="M49.0 223.2L52.7 223.2L56.3 223.2L59.9 223.2L63.5 223.2L67.1 223.2L70.8 223.2L74.4 223.2L78.0 223.2L81.6 223.2L85.2 223.2L88.9 223.2L92.5 223.2L96.1 223.2L99.7 223.2L103.3 223.2L107.0 223.2L110.6 223.2L114.2 223.2L117.8 223.2L121.4 223.1L125.0 223.1L128.7 223.1L132.3 223.1L135.9 223.0L139.5 223.0L143.1 222.9L146.8 222.9L150.4 222.8L154.0 222.7L157.6 222.6L161.2 222.5L164.9 222.4L168.5 222.3L172.1 222.2L175.7 222.0L179.3 221.8L183.0 221.6L186.6 221.4L190.2 221.2L193.8 220.9L197.4 220.6L201.0 220.3L204.7 219.9L208.3 219.5L211.9 219.0L215.5 218.6L219.1 218.0L222.8 217.5L226.4 216.8L230.0 216.2L233.6 215.4L237.2 214.6L240.9 213.7L244.5 212.8L248.1 211.7L251.7 210.6L255.3 209.4L259.0 208.1L262.6 206.7L266.2 205.1L269.8 203.5L273.4 201.7L277.0 199.8L280.7 197.7L284.3 195.5L287.9 193.0L291.5 190.4L295.1 187.6L298.8 184.6L302.4 181.4L306.0 177.9L309.6 174.1L313.2 170.0L316.9 165.7L320.5 161.0L324.1 155.9L327.7 150.5L331.3 144.6L335.0 138.3L338.6 131.5L342.2 124.2L345.8 116.3L349.4 107.8L353.0 98.7L356.7 88.8L360.3 78.2L363.9 66.7L367.5 54.4L371.1 41.1L374.8 26.7" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M217.7 223.2v5" stroke="#77716a"/><text x="218" y="242" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/8</text><path d="M367.3 223.2v5" stroke="#77716a"/><text x="367" y="242" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/4</text><text x="61" y="144" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">0.5</text><text x="61" y="60" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="327" y="97" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = tan⁴x</text><text x="296" y="173" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">0.119</text><text x="359" y="51" font-size="14" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">(π/4, 1)</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">從 0 到 π/4 的面積約 0.119</p></figure>

在 $[0,\frac\pi4]$ 上 $0\le\tan x\le1$，四次方之後大部分地方都很小，只有靠近右端才升到 $1$。底寬 $0.785$、最高 $1$，面積只有 $0.119$，和圖形相符。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}\frac d{dx}\Big[\frac{\tan^3x}3-\tan x+x\Big]&=\tan^2x\sec^2x-\sec^2x+1\\&=\sec^2x(\tan^2x-1)+1\end{aligned}$$
$$=(\tan^2x+1)(\tan^2x-1)+1=\tan^4x-1+1=\tan^4x$$

**數值核對。** 用 $n=15$ 的中點法檢查，得到約 $0.1178$，和 $0.1187$ 的差距在 $0.001$ 以內。

**常見錯法一。** 一次把 $\tan^4x$ 全部換成 $(\sec^2x-1)^2=\sec^4x-2\sec^2x+1$。沒有錯，但還要再處理 $\sec^4x$，比較長。

**常見錯法二。** 括號前的負號沒有分配，寫成 $\frac{\tan^3x}3-\tan x-x$。代上下限得到負數 $-1.452$，和圖形矛盾。
:::

:::example ch8/8.3/7 換成 $\sin$ 和 $\cos$
求 $\int\frac{\sec x}{\tan^2x}\,dx$。

== 步驟
- $\sec$ 是 $1$ 次，$\tan$ 是 $-2$ 次 :: $\sec$ 不是偶數，$\tan$ 不是正奇數，前四種情形都不符合。走第 5 種。
- $\frac{\sec x}{\tan^2x}=\frac1{\cos x}\cdot\Big(\frac{\cos x}{\sin x}\Big)^2$ :: 全部寫成 $\sin$、$\cos$。除以 $\tan^2x$ 等於乘 $\frac{\cos^2x}{\sin^2x}$。
- $=\frac{\cos x}{\sin^2x}=(\sin x)^{-2}\cos x$ :: 約掉一個 $\cos x$。剩下一個 $\cos x$，正好可以當 $du$。
- $u=\sin x,\quad du=\cos x\,dx$ :: $\cos$ 是 $1$ 次，奇數，符合 $\sin$、$\cos$ 的第 2 種情形。
- $\int u^{-2}\,du=-u^{-1}+C$ :: 次方 $-2+1=-1$，除以 $-1$。
- $=-\frac1{\sin x}+C=-\csc x+C$ :: 換回 $x$。

== 另一個角度
$\frac{\cos x}{\sin^2x}=\frac1{\sin x}\cdot\frac{\cos x}{\sin x}=\csc x\cot x$，這就是基本公式第 17 條：$\int\csc u\cot u\,du=-\csc u+C$。換成 $\sin$、$\cos$ 之後，常常會發現它本來就在表上。

== 驗算與錯法
**微分回去。**

$$\frac d{dx}\big[-(\sin x)^{-1}\big]=(\sin x)^{-2}\cos x=\frac{\cos x}{\sin^2x}=\frac{\sec x}{\tan^2x}$$

最後一個等號：$\frac{\sec x}{\tan^2x}=\frac{1}{\cos x}\cdot\frac{\cos^2x}{\sin^2x}$。

**常見錯法。** 寫 $\int u^{-2}\,du=\frac{u^{-3}}{-3}$。次方是**加** $1$，$-2+1=-1$，不是 $-3$。
:::

### 不同角度的乘積

$\sin5x\cos4x$ 的兩個角度不同，上面的拆法都用不上。用積化和差把乘積變成相加：

$$\sin mx\sin nx=\frac12\big(\cos[(m-n)x]-\cos[(m+n)x]\big)$$
$$\sin mx\cos nx=\frac12\big(\sin[(m-n)x]+\sin[(m+n)x]\big)$$
$$\cos mx\cos nx=\frac12\big(\cos[(m-n)x]+\cos[(m+n)x]\big)$$

這三條由和角公式相加減得到。例如 $\sin(A+B)=\sin A\cos B+\cos A\sin B$ 與 $\sin(A-B)=\sin A\cos B-\cos A\sin B$ 相加，右邊剩下 $2\sin A\cos B$。

:::example ch8/8.3/8 積化和差
求 $\int\sin5x\cos4x\,dx$。

== 步驟
- $m=5,\ n=4$，用 $\sin mx\cos nx$ 的公式 :: 一個 $\sin$ 一個 $\cos$，右邊是兩個 $\sin$ 相加。
- $\sin5x\cos4x=\frac12\big(\sin x+\sin9x\big)$ :: $m-n=1$，$m+n=9$。
- $\int\sin5x\cos4x\,dx=\frac12\int\sin x\,dx+\frac12\int\sin9x\,dx$ :: 乘積變成相加，可以逐項積分。
- $=\frac12(-\cos x)+\frac12\Big(-\frac{\cos9x}9\Big)+C$ :: $\int\sin kx\,dx=-\frac{\cos kx}k$，$k=9$ 要除以 $9$。
- $=-\frac{\cos x}2-\frac{\cos9x}{18}+C$ :: 整理。

== 工程上的意義
兩個不同頻率的波相乘，得到差頻 $1$ 和和頻 $9$。收音機的混頻器就是這樣把高頻訊號搬到低頻。

在 $[0,2\pi]$ 這種完整週期上，每一項都積成 $0$。所以 $m$、$n$ 是不同的正整數時，$\sin mx$ 和 $\sin nx$ 相乘的積分是 $0$。訊號分析靠這個性質把各頻率分開，叫做正交性。

== 驗算與錯法
**微分回去。**

$$\begin{aligned}\frac d{dx}\Big[-\frac{\cos x}2-\frac{\cos9x}{18}\Big]&=\frac{\sin x}2+\frac{9\sin9x}{18}\\&=\frac12(\sin x+\sin9x)\end{aligned}$$

再用和角公式確認：$\sin9x+\sin x=\sin(5x+4x)+\sin(5x-4x)=2\sin5x\cos4x$，所以等於 $\sin5x\cos4x$。

**常見錯法一。** 分開積：$-\frac{\cos5x}5\cdot\frac{\sin4x}4$。乘積不能分開積。

**常見錯法二。** 用錯公式，寫成 $\frac12(\cos x-\cos9x)$，那是 $\sin\cdot\sin$ 的公式。代 $x=0$ 檢查：$\sin0\cos0=0$，而 $\frac12(1-1)=0$ 也是 $0$，看不出來。改代 $x=\frac\pi{10}$：左邊 $\sin\frac\pi2\cos\frac{2\pi}5\approx0.309$，錯的式子是 $\approx0.951$。
:::

:::warn 三角次方最常丟分的四個地方
1. 令 $u=\cos x$ 時忘了 $du=-\sin x\,dx$ 的負號。$\cot$、$\csc$ 也有負號，$\tan$、$\sec$ 沒有。
2. 角度是 $3x$ 時忘了 $du$ 多一個 $3$。
3. 降冪後角度要加倍：$\cos^22x=\frac{1+\cos4x}2$。
4. 看到平方就降冪。只要 $\sin$、$\cos$ 有一個是奇數次，代換比較快。
:::

:::supp $\int\sec x\,dx$ 的公式怎麼來的
分子分母同乘 $\sec x+\tan x$：
$$\int\sec x\,dx=\int\frac{\sec^2x+\sec x\tan x}{\sec x+\tan x}\,dx$$
令 $u=\sec x+\tan x$，則 $du=(\sec x\tan x+\sec^2x)\,dx$，剛好是分子。所以答案是 $\ln|\sec x+\tan x|+C$。

這個乘法很難自己想到，但檢查很容易：微分回去，分子會提出一個 $\sec x$ 和分母約掉。$\int\csc x\,dx$ 用同樣的方法，乘 $\csc x+\cot x$，多一個負號。
:::

:::quiz 8.3 奇偶
$\int\sin^4x\cos^5x\,dx$ 該留哪個因子？
- [ ] 留 $\sin x$，令 $u=\cos x$ :: 剩下 $\sin^3x$ 是奇數次，換成 $\cos$ 會出現根號。
- [x] 留 $\cos x$，令 $u=\sin x$ :: 對。剩下 $\cos^4x=(1-\sin^2x)^2$，得到 $\int u^4(1-u^2)^2du$。
- [ ] 用降冪公式 :: 只有兩個都是偶數次才需要。這裡 $\cos$ 是奇數次，代換比較快。
- [ ] 分部積分 :: 做得到，但會很長。先看奇偶。
:::

:::quiz 8.3 降冪
$\int\sin^2x\,dx$ 等於？
- [ ] $\frac{\sin^3x}3+C$ :: 微分得到 $\sin^2x\cos x$，多了一個 $\cos x$。
- [ ] $\frac x2+\frac{\sin2x}4+C$ :: 這是 $\int\cos^2x\,dx$。$\sin^2x=\frac{1-\cos2x}2$ 是減號。
- [ ] $\frac x2-\frac{\sin2x}2+C$ :: $\int\cos2x\,dx=\frac{\sin2x}2$，再乘外面的 $\frac12$ 應該是 $\frac14$。
- [x] $\frac x2-\frac{\sin2x}4+C$ :: 對。微分：$\frac12-\frac{\cos2x}2=\sin^2x$。
:::

:::quiz 8.3 正割與正切
下列哪一個**不適合**用 $u=\tan x$，因為留不出 $\sec^2x\,dx$？
- [ ] $\int\sec^4x\,dx$ :: 可以。留 $\sec^2x$，另一個換成 $1+\tan^2x$。
- [ ] $\int\sec^2x\sqrt{\tan x}\,dx$ :: 可以。$\sec^2x\,dx$ 就是 $du$，得到 $\int\sqrt u\,du$。
- [x] $\int\sec x\tan^3x\,dx$ :: 對。$\sec$ 只有一次，沒有 $\sec^2x$ 可以留，硬換會跑出 $\sqrt{1+u^2}$。應該留 $\sec x\tan x$，令 $u=\sec x$，得到 $\frac{\sec^3x}3-\sec x+C$。
- [ ] $\int\sec^6x\tan^2x\,dx$ :: 可以。$\sec$ 是偶數次，留 $\sec^2x$，其餘 $\sec^4x=(1+\tan^2x)^2$。
:::

:::quiz 8.3 華利斯
$\int_0^{\pi/2}\sin^5x\,dx$ 等於？
- [x] $\frac8{15}$ :: 對。$n=5$ 是奇數，$\frac23\cdot\frac45=\frac8{15}$，沒有 $\frac\pi2$。
- [ ] $\frac8{15}\cdot\frac\pi2$ :: $\frac\pi2$ 只有偶數次才有。
- [ ] $\frac12\cdot\frac34\cdot\frac\pi2$ :: 這是 $n=4$ 的值。
- [ ] $\frac16$ :: 那是把 $\sin^5x$ 當成 $u^5$ 直接積，缺少 $du=\cos x\,dx$。
:::

:::quiz 8.3 不同角度
$\int_0^{2\pi}\sin3x\sin5x\,dx$ 等於？
- [ ] $\pi$ :: $m=n$ 時才會有 $\frac12\cos0=\frac12$ 這個常數項，積出 $\pi$。
- [x] $0$ :: 對。$\frac12(\cos2x-\cos8x)$，兩項在完整週期上都積成 $0$。
- [ ] $\frac12$ :: 積化和差的係數是 $\frac12$，但積分後兩項都是 $0$。
- [ ] $2\pi$ :: 被積函數最大不超過 $1$，而且有正有負，不可能積出 $2\pi$。
:::

## 考古題練習 {#exams}

下面選自公開考卷，涵蓋這幾節出現過的題型。先判斷方法再動筆，寫完後把答案微分回去。瑕積分與三角代換的考古題放在下一頁。

### 分部積分：一次就完成

:::exam c2-2026-q1-1a 反三角函數乘多項式

== 步驟
- $u=\arctan x,\quad dv=x\,dx$ :: LIATE：反三角在代數前面。$\arctan x$ 微分後變成分式。
- $du=\frac{dx}{1+x^2},\quad v=\frac{x^2}2$ :: 各自處理。
- $\int x\arctan x\,dx=\frac{x^2}2\arctan x-\frac12\int\frac{x^2}{1+x^2}\,dx$ :: 代入公式。
- $\frac{x^2}{1+x^2}=1-\frac1{1+x^2}$ :: 分子分母同次，先長除。這是 8.1 的手法。
- $\frac12\int\Big(1-\frac1{1+x^2}\Big)dx=\frac x2-\frac12\arctan x$ :: 兩項都在表上。
- $\begin{aligned}&\int x\arctan x\,dx\\&\quad=\frac{x^2}2\arctan x-\frac x2+\frac12\arctan x+C\end{aligned}$ :: 減去整個括號，$-\frac12\arctan x$ 變成加號。
- $=\frac{(x^2+1)\arctan x-x}2+C$ :: 合併。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}&\frac12\Big[2x\arctan x+(x^2+1)\cdot\frac1{x^2+1}-1\Big]\\&\quad=\frac12[2x\arctan x+1-1]\\&\quad=x\arctan x\end{aligned}$$

**小技巧。** 取 $v=\frac{x^2+1}2$ 也可以，因為 $v$ 差一個常數不影響。這時 $v\,du=\frac12dx$，長除都省了。

**常見錯法。** 把 $\int\frac{x^2}{1+x^2}dx$ 寫成 $\ln(1+x^2)$。分子是 $x^2$，不是 $2x$。
:::

:::exam c1-2024-q2-8a 對數除以次方

== 步驟
- $\frac{\ln x}{x^3}=x^{-3}\ln x$ :: 寫成乘積，看出是「代數乘對數」。
- $u=\ln x,\quad dv=x^{-3}\,dx$ :: 對數當 $u$。
- $du=\frac1x\,dx,\quad v=\frac{x^{-2}}{-2}=-\frac1{2x^2}$ :: 次方 $-3+1=-2$，除以 $-2$。
- $\int\frac{\ln x}{x^3}dx=-\frac{\ln x}{2x^2}-\int\Big(-\frac1{2x^2}\Big)\frac1x\,dx$ :: 代入公式，負號照抄。
- $=-\frac{\ln x}{2x^2}+\frac12\int x^{-3}\,dx$ :: 負負得正。
- $=-\frac{\ln x}{2x^2}+\frac12\cdot\frac{x^{-2}}{-2}+C$ :: 再用一次次方公式。
- $=-\frac{\ln x}{2x^2}-\frac1{4x^2}+C$ :: 整理。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}&-\frac12\Big[\frac1x\cdot x^{-2}+\ln x\cdot(-2)x^{-3}\Big]-\frac14(-2)x^{-3}\\&\quad=-\frac1{2x^3}+\frac{\ln x}{x^3}+\frac1{2x^3}\\&\quad=\frac{\ln x}{x^3}\end{aligned}$$

**常見錯法。** $v$ 寫成 $\frac{x^{-4}}{-4}$。那是把次方減一，和微分搞混。
:::

:::exam c1-2024-final-4c 對數的定積分

== 步驟
- $u=\ln x,\quad dv=dx$ :: 單獨一個 $\ln x$，和例題 3 相同。
- $\int\ln x\,dx=x\ln x-\int x\cdot\frac1x\,dx=x\ln x-x+C$ :: 剩下 $\int1\,dx$。
- $\int_1^{e^2}\ln x\,dx=\Big[x\ln x-x\Big]_1^{e^2}$ :: 兩項一起代上下限。
- 上限：$e^2\ln e^2-e^2=2e^2-e^2=e^2$ :: $\ln e^2=2$。
- 下限：$1\cdot\ln1-1=-1$ :: $\ln1=0$，但還有 $-1$。
- $=e^2-(-1)=e^2+1\approx8.389$ :: 減去負的等於加。

== 驗算與錯法
**另一種方法。** 用反函數看面積。長方形 $0\le x\le e^2$、$0\le y\le2$ 的面積是 $2e^2$，曲線左邊是 $\int_0^2e^y\,dy=e^2-1$，所以曲線下方是 $2e^2-(e^2-1)=e^2+1$。

**微分回去。** $\frac d{dx}[x\ln x-x]=\ln x+1-1=\ln x$。

**常見錯法。** 下限當成 $0$，得到 $e^2$。
:::

:::exam c1-2023-q2-6b 對數裡面有多項式

== 步驟
- $u=\ln(x^2+1),\quad dv=dx$ :: 對數單獨出現，讓 $dv=dx$。
- $du=\frac{2x}{x^2+1}\,dx,\quad v=x$ :: 連鎖律，分子的 $2x$ 不能漏。
- $\int\ln(x^2+1)\,dx=x\ln(x^2+1)-\int\frac{2x^2}{x^2+1}\,dx$ :: 代入公式。
- $\frac{2x^2}{x^2+1}=2-\frac2{x^2+1}$ :: 同次，先長除。
- $=x\ln(x^2+1)-2x+2\arctan x+C$ :: 減去 $2x-2\arctan x$。
- 上限：$\ln2-2+2\cdot\frac\pi4=\ln2-2+\frac\pi2$ :: $\arctan1=\frac\pi4$。
- 下限：$0-0+0=0$ :: 三項在 $x=0$ 都是 $0$。
- $\int_0^1\ln(x^2+1)\,dx=\ln2-2+\frac\pi2\approx0.264$ :: 相減。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}&\ln(x^2+1)+\frac{2x^2}{x^2+1}-2+\frac2{x^2+1}\\&\quad=\ln(x^2+1)+\frac{2x^2+2}{x^2+1}-2\\&\quad=\ln(x^2+1)\end{aligned}$$

**估計大小。** 被積函數從 $0$ 增到 $\ln2\approx0.693$，中點 $\ln1.25\approx0.223$。辛普森公式：$\frac16(0+4\times0.223+0.693)\approx0.264$。

**常見錯法。** 寫 $\ln(x^2+1)=\ln x^2+\ln1$。對數不能對加法拆開。
:::

:::exam c1-2023-final-5a 三角函數裡找出現成的導數

== 步驟
- $u=t,\quad dv=\csc t\cot t\,dt$ :: $\csc t\cot t$ 在表上，積得出來；$t$ 微分後消失。
- $du=dt,\quad v=-\csc t$ :: 基本公式第 17 條，有負號。
- $\int t\csc t\cot t\,dt=-t\csc t-\int(-\csc t)\,dt$ :: 代入公式。
- $=-t\csc t+\int\csc t\,dt$ :: 負負得正。
- $=-t\csc t-\ln|\csc t+\cot t|+C$ :: 基本公式第 13 條，前面有負號。

== 驗算與錯法
**微分回去。** 第一項：$-\csc t-t(-\csc t\cot t)=-\csc t+t\csc t\cot t$。第二項：
$$-\frac{-\csc t\cot t-\csc^2t}{\csc t+\cot t}=\frac{\csc t(\cot t+\csc t)}{\csc t+\cot t}=\csc t$$
相加：$t\csc t\cot t$。

**常見錯法。** $v$ 寫成 $+\csc t$。$(\csc t)'=-\csc t\cot t$，凡是 co 開頭的函數（$\cos$、$\cot$、$\csc$）微分都有負號。
:::

### 分部積分：先代換，或分部後再代換

:::exam c1-2024-final-9a 先分部，再代換

== 步驟
- $u=\arcsin(x^2),\quad dv=x\,dx$ :: 反三角函數當 $u$。
- $du=\frac{2x}{\sqrt{1-x^4}}\,dx,\quad v=\frac{x^2}2$ :: 連鎖律：$(x^2)^2=x^4$，再乘內層導數 $2x$。
- $\begin{aligned}&\int x\arcsin(x^2)\,dx\\&\quad=\frac{x^2}2\arcsin(x^2)-\int\frac{x^3}{\sqrt{1-x^4}}\,dx\end{aligned}$ :: $\frac{x^2}2\cdot2x=x^3$。
- $w=1-x^4,\quad dw=-4x^3\,dx$ :: $x^4$ 的導數就在分子，代換可行。
- $\int\frac{x^3}{\sqrt{1-x^4}}\,dx=-\frac14\int w^{-1/2}\,dw=-\frac12\sqrt{1-x^4}$ :: $\frac14\cdot2=\frac12$。
- $=\frac{x^2}2\arcsin(x^2)+\frac12\sqrt{1-x^4}+C$ :: 減去負的變成加。

== 驗算與錯法
**另一種順序。** 先令 $s=x^2$，$x\,dx=\frac12ds$，變成 $\frac12\int\arcsin s\,ds$，直接套例題 4 的結果 $\frac12\big(s\arcsin s+\sqrt{1-s^2}\big)$，得到同一個答案。

**微分回去。**
$$\begin{aligned}&x\arcsin(x^2)+\frac{x^2}2\cdot\frac{2x}{\sqrt{1-x^4}}+\frac12\cdot\frac{-4x^3}{2\sqrt{1-x^4}}\\&\quad=x\arcsin(x^2)+\frac{x^3-x^3}{\sqrt{1-x^4}}\\&\quad=x\arcsin(x^2)\end{aligned}$$

**常見錯法。** $du$ 寫成 $\frac{2x}{\sqrt{1-x^2}}dx$。根號裡是「$u$ 的內層平方」，內層是 $x^2$，平方是 $x^4$。
:::

:::exam c1-2023-final-5c 先代換，再分部

== 步驟
- $y=\sqrt x,\quad x=y^2,\quad dx=2y\,dy$ :: 根號在 $\arctan$ 裡面，先換掉讓式子乾淨。
- $\int\arctan\sqrt x\,dx=\int2y\arctan y\,dy$ :: 變成「多項式乘反三角」。
- $u=\arctan y,\quad dv=2y\,dy$ :: 反三角當 $u$。
- $du=\frac{dy}{1+y^2},\quad v=y^2$ :: 各自處理。
- $=y^2\arctan y-\int\frac{y^2}{1+y^2}\,dy$ :: 代入公式。
- $=y^2\arctan y-\int\Big(1-\frac1{1+y^2}\Big)dy$ :: 長除。
- $=y^2\arctan y-y+\arctan y+C$ :: 逐項積分。
- $=(x+1)\arctan\sqrt x-\sqrt x+C$ :: 換回 $x$，合併兩個 $\arctan$。

== 驗算與錯法
**微分回去。** $\frac d{dx}\arctan\sqrt x=\frac1{1+x}\cdot\frac1{2\sqrt x}$，所以
$$\arctan\sqrt x+(x+1)\cdot\frac1{(1+x)2\sqrt x}-\frac1{2\sqrt x}=\arctan\sqrt x$$

**常見錯法。** 代換時忘了 $dx=2y\,dy$，直接寫 $\int\arctan y\,dy$。變數換了，$dx$ 一定要跟著換。
:::

### 分部積分：重複使用與回到原式

:::exam c2-2026-mid-1d 多項式乘指數，做兩次

== 步驟
- $u=x^2,\quad dv=e^{-x}\,dx$ :: 多項式當 $u$，每次降一次方。
- $du=2x\,dx,\quad v=-e^{-x}$ :: $\int e^{-x}dx=-e^{-x}$，負號來自內層的 $-1$。
- $\int x^2e^{-x}\,dx=-x^2e^{-x}+2\int xe^{-x}\,dx$ :: $-\int(-e^{-x})(2x)\,dx$，負負得正。
- $\int xe^{-x}\,dx=-xe^{-x}+\int e^{-x}\,dx=-xe^{-x}-e^{-x}$ :: 第二次取 $u=x$、$dv=e^{-x}dx$。
- $\int x^2e^{-x}\,dx=-x^2e^{-x}+2(-xe^{-x}-e^{-x})+C$ :: 代回，括號整個乘 $2$。
- $=-e^{-x}(x^2+2x+2)+C$ :: 提出 $-e^{-x}$。

== 表格法
| 正負號 | 微分 | 積分 |
|---|---|---|
| $+$ | $x^2$ | $e^{-x}$ |
| $-$ | $2x$ | $-e^{-x}$ |
| $+$ | $2$ | $e^{-x}$ |
| | $0$ | $-e^{-x}$ |

$$x^2(-e^{-x})-2x(e^{-x})+2(-e^{-x})=-e^{-x}(x^2+2x+2)$$

== 驗算與錯法
**微分回去。**
$$e^{-x}(x^2+2x+2)-e^{-x}(2x+2)=x^2e^{-x}$$

**常見錯法。** 右欄每次都寫 $-e^{-x}$。每積一次要變一次號：$e^{-x}\to-e^{-x}\to e^{-x}\to-e^{-x}$。
:::

:::exam c2-2026-q1-1b 指數乘三角，移項求解

== 步驟
- $I=\int e^x\sin x\,dx$ :: 先替原積分取名字，等一下要移項。
- 第一次：$u=e^x,\ dv=\sin x\,dx,\ v=-\cos x$ :: 指數或三角誰當 $u$ 都可以，但兩次要一致。
- $I=-e^x\cos x+\int e^x\cos x\,dx$ :: 沒有變簡單，但先別放棄。
- 第二次：$u=e^x,\ dv=\cos x\,dx,\ v=\sin x$ :: **仍然讓指數當 $u$**，和第一次一致。
- $\begin{aligned}\int e^x\cos x\,dx&=e^x\sin x-\int e^x\sin x\,dx\\&=e^x\sin x-I\end{aligned}$ :: 原式出現了，而且帶負號。
- $I=-e^x\cos x+e^x\sin x-I$ :: 代回第一次的結果。
- $2I=e^x(\sin x-\cos x)+C_1$ :: 移項。積分符號都消失了，補上常數。
- $I=\frac{e^x(\sin x-\cos x)}2+C$ :: 除以 $2$，$C=\frac{C_1}2$。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}\frac12\big[e^x(\sin x-\cos x)+e^x(\cos x+\sin x)\big]&=\frac12\cdot2e^x\sin x\\&=e^x\sin x\end{aligned}$$

**常見錯法一。** 第二次改成 $u=\cos x$、$dv=e^x\,dx$，得到 $\int e^x\cos x\,dx=e^x\cos x+I$，代回變成 $I=I$。這是走回頭路。

**常見錯法二。** 移項後忘了除以 $2$。
:::

:::exam c2-2026-mid-1b 指數有係數的情形

== 步驟
- $I=\int e^{2x}\sin x\,dx$ :: 取名字。
- 第一次：$u=\sin x,\ dv=e^{2x}\,dx,\ v=\frac12e^{2x}$ :: 這次讓三角當 $u$，和講義的整理表一致。
- $I=\frac12e^{2x}\sin x-\frac12\int e^{2x}\cos x\,dx$ :: $du=\cos x\,dx$。
- 第二次：$u=\cos x,\ dv=e^{2x}\,dx,\ v=\frac12e^{2x}$ :: 三角繼續當 $u$。$du=-\sin x\,dx$。
- $\int e^{2x}\cos x\,dx=\frac12e^{2x}\cos x+\frac12I$ :: 兩個負號變正。
- $I=\frac12e^{2x}\sin x-\frac14e^{2x}\cos x-\frac14I$ :: 代回，外面的 $-\frac12$ 乘進兩項。
- $\frac54I=\frac14e^{2x}(2\sin x-\cos x)+C_1$ :: 移項：$I+\frac14I=\frac54I$。
- $I=\frac{e^{2x}(2\sin x-\cos x)}5+C$ :: 兩邊乘 $\frac45$。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}\frac15\big[2e^{2x}(2\sin x-\cos x)+e^{2x}(2\cos x+\sin x)\big]&=\frac{e^{2x}}5(5\sin x)\\&=e^{2x}\sin x\end{aligned}$$

**一般公式。** 同樣的做法得到 $\int e^{ax}\sin bx\,dx=\frac{e^{ax}(a\sin bx-b\cos bx)}{a^2+b^2}+C$。代 $a=2$、$b=1$ 就是這題。

**常見錯法。** 移項寫成 $\frac34I$。右邊是 $-\frac14I$，移到左邊要加。
:::

:::exam c1-2024-q2-5 旋轉體體積，做兩次分部

== 步驟
- 曲線 $y=\ln x$ 與 $y=0$ 交在 $x=1$，區域是 $1\le x\le e$ :: 先找左邊界：$\ln x=0$ 得 $x=1$。
- $V=\pi\int_1^e(\ln x)^2\,dx$ :: 圓盤法，半徑是 $\ln x$。
- $u=(\ln x)^2,\ dv=dx,\ du=\frac{2\ln x}x\,dx,\ v=x$ :: 對數當 $u$。$du$ 用連鎖律。
- $\int(\ln x)^2\,dx=x(\ln x)^2-2\int\ln x\,dx$ :: $x\cdot\frac{2\ln x}x=2\ln x$，次方降了一次。
- $=x(\ln x)^2-2(x\ln x-x)+C$ :: 用例題 3 的結果。
- $V=\pi\Big[x(\ln x)^2-2x\ln x+2x\Big]_1^e$ :: 代上下限。
- 上限：$e-2e+2e=e$，下限：$0-0+2=2$ :: $\ln e=1$，$\ln1=0$。
- $V=\pi(e-2)\approx2.257$ :: 相減乘 $\pi$。

== 圖形
<figure data-fig="lnvol" style="margin:0"><svg viewBox="0 0 460 300" role="img" aria-label="繞 x 軸旋轉，每個截面是半徑 ln x 的圓" style="display:block;margin:.4rem auto;width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M171.2 154.6L171.2 154.6L173.4 152.9L175.7 151.2L177.9 149.5L180.2 147.8L182.4 146.2L184.7 144.6L186.9 143.0L189.1 141.5L191.4 140.0L193.6 138.5L195.9 137.0L198.1 135.6L200.4 134.2L202.6 132.7L204.9 131.4L207.1 130.0L209.4 128.7L211.6 127.3L213.9 126.0L216.1 124.8L218.3 123.5L220.6 122.2L222.8 121.0L225.1 119.8L227.3 118.6L229.6 117.4L231.8 116.2L234.1 115.1L236.3 113.9L238.6 112.8L240.8 111.7L243.1 110.6L245.3 109.5L247.5 108.4L249.8 107.4L252.0 106.3L254.3 105.3L256.5 104.3L258.8 103.2L261.0 102.2L263.3 101.2L265.5 100.3L267.8 99.3L270.0 98.3L272.3 97.4L274.5 96.4L276.7 95.5L279.0 94.6L281.2 93.7L283.5 92.8L285.7 91.9L288.0 91.0L290.2 90.1L292.5 89.2L294.7 88.4L297.0 87.5L299.2 86.6L301.5 85.8L303.7 85.0L305.9 84.1L308.2 83.3L310.4 82.5L312.7 81.7L314.9 80.9L317.2 80.1L319.4 79.3L321.7 78.6L323.9 77.8L326.2 77.0L328.4 76.3L330.7 75.5L332.9 74.8L335.1 74.0L337.4 73.3L339.6 72.6L341.9 71.9L344.1 71.1L346.4 70.4L348.6 69.7L350.9 69.0L353.1 68.3L355.4 67.6L357.6 67.0L359.9 66.3L362.1 65.6L364.3 64.9L366.6 64.3L368.8 63.6L371.1 63.0L373.3 62.3L373.3 154.6Z" fill="#dfe7f5"/><path d="M171.2 154.6L173.4 152.9L175.7 151.2L177.9 149.5L180.2 147.8L182.4 146.2L184.7 144.6L186.9 143.0L189.1 141.5L191.4 140.0L193.6 138.5L195.9 137.0L198.1 135.6L200.4 134.2L202.6 132.7L204.9 131.4L207.1 130.0L209.4 128.7L211.6 127.3L213.9 126.0L216.1 124.8L218.3 123.5L220.6 122.2L222.8 121.0L225.1 119.8L227.3 118.6L229.6 117.4L231.8 116.2L234.1 115.1L236.3 113.9L238.6 112.8L240.8 111.7L243.1 110.6L245.3 109.5L247.5 108.4L249.8 107.4L252.0 106.3L254.3 105.3L256.5 104.3L258.8 103.2L261.0 102.2L263.3 101.2L265.5 100.3L267.8 99.3L270.0 98.3L272.3 97.4L274.5 96.4L276.7 95.5L279.0 94.6L281.2 93.7L283.5 92.8L285.7 91.9L288.0 91.0L290.2 90.1L292.5 89.2L294.7 88.4L297.0 87.5L299.2 86.6L301.5 85.8L303.7 85.0L305.9 84.1L308.2 83.3L310.4 82.5L312.7 81.7L314.9 80.9L317.2 80.1L319.4 79.3L321.7 78.6L323.9 77.8L326.2 77.0L328.4 76.3L330.7 75.5L332.9 74.8L335.1 74.0L337.4 73.3L339.6 72.6L341.9 71.9L344.1 71.1L346.4 70.4L348.6 69.7L350.9 69.0L353.1 68.3L355.4 67.6L357.6 67.0L359.9 66.3L362.1 65.6L364.3 64.9L366.6 64.3L368.8 63.6L371.1 63.0L373.3 62.3L373.3 246.9L371.1 246.3L368.8 245.6L366.6 245.0L364.3 244.3L362.1 243.6L359.9 242.9L357.6 242.3L355.4 241.6L353.1 240.9L350.9 240.2L348.6 239.5L346.4 238.8L344.1 238.1L341.9 237.4L339.6 236.6L337.4 235.9L335.1 235.2L332.9 234.4L330.7 233.7L328.4 233.0L326.2 232.2L323.9 231.4L321.7 230.7L319.4 229.9L317.2 229.1L314.9 228.3L312.7 227.5L310.4 226.7L308.2 225.9L305.9 225.1L303.7 224.3L301.5 223.4L299.2 222.6L297.0 221.7L294.7 220.9L292.5 220.0L290.2 219.1L288.0 218.3L285.7 217.4L283.5 216.5L281.2 215.6L279.0 214.7L276.7 213.7L274.5 212.8L272.3 211.9L270.0 210.9L267.8 209.9L265.5 209.0L263.3 208.0L261.0 207.0L258.8 206.0L256.5 205.0L254.3 203.9L252.0 202.9L249.8 201.9L247.5 200.8L245.3 199.7L243.1 198.6L240.8 197.5L238.6 196.4L236.3 195.3L234.1 194.1L231.8 193.0L229.6 191.8L227.3 190.6L225.1 189.4L222.8 188.2L220.6 187.0L218.3 185.7L216.1 184.5L213.9 183.2L211.6 181.9L209.4 180.6L207.1 179.2L204.9 177.9L202.6 176.5L200.4 175.1L198.1 173.7L195.9 172.2L193.6 170.7L191.4 169.3L189.1 167.7L186.9 166.2L184.7 164.6L182.4 163.0L180.2 161.4L177.9 159.8L175.7 158.1L173.4 156.4L171.2 154.6Z" fill="#dfe7f5"/><path d="M171.2 154.6L173.4 156.4L175.7 158.1L177.9 159.8L180.2 161.4L182.4 163.0L184.7 164.6L186.9 166.2L189.1 167.7L191.4 169.3L193.6 170.7L195.9 172.2L198.1 173.7L200.4 175.1L202.6 176.5L204.9 177.9L207.1 179.2L209.4 180.6L211.6 181.9L213.9 183.2L216.1 184.5L218.3 185.7L220.6 187.0L222.8 188.2L225.1 189.4L227.3 190.6L229.6 191.8L231.8 193.0L234.1 194.1L236.3 195.3L238.6 196.4L240.8 197.5L243.1 198.6L245.3 199.7L247.5 200.8L249.8 201.9L252.0 202.9L254.3 203.9L256.5 205.0L258.8 206.0L261.0 207.0L263.3 208.0L265.5 209.0L267.8 209.9L270.0 210.9L272.3 211.9L274.5 212.8L276.7 213.7L279.0 214.7L281.2 215.6L283.5 216.5L285.7 217.4L288.0 218.3L290.2 219.1L292.5 220.0L294.7 220.9L297.0 221.7L299.2 222.6L301.5 223.4L303.7 224.3L305.9 225.1L308.2 225.9L310.4 226.7L312.7 227.5L314.9 228.3L317.2 229.1L319.4 229.9L321.7 230.7L323.9 231.4L326.2 232.2L328.4 233.0L330.7 233.7L332.9 234.4L335.1 235.2L337.4 235.9L339.6 236.6L341.9 237.4L344.1 238.1L346.4 238.8L348.6 239.5L350.9 240.2L353.1 240.9L355.4 241.6L357.6 242.3L359.9 242.9L362.1 243.6L364.3 244.3L366.6 245.0L368.8 245.6L371.1 246.3L373.3 246.9" stroke="#2c3e7a" stroke-width="1.6" stroke-dasharray="5 4" fill="none"/><ellipse cx="373.3" cy="154.6" rx="13" ry="92.3" fill="#b9c8e6" stroke="#2c3e7a" stroke-width="1.6"/><path d="M288.8 154.6V90.6" stroke="#c0392b" stroke-width="2.6"/><text x="296" y="127" font-size="14" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">半徑 ln x</text><path d="M30.0 154.6H430.0M53.5 270.0V30.0" stroke="#77716a" fill="none"/><path d="M141.8 181.2L144.3 178.5L146.9 175.9L149.5 173.4L152.1 171.0L154.6 168.6L157.2 166.3L159.8 164.0L162.3 161.8L164.9 159.7L167.5 157.6L170.1 155.5L172.6 153.5L175.2 151.5L177.8 149.6L180.4 147.7L182.9 145.8L185.5 144.0L188.1 142.2L190.7 140.5L193.2 138.8L195.8 137.1L198.4 135.4L200.9 133.8L203.5 132.2L206.1 130.6L208.7 129.1L211.2 127.6L213.8 126.1L216.4 124.6L219.0 123.2L221.5 121.7L224.1 120.3L226.7 118.9L229.2 117.6L231.8 116.2L234.4 114.9L237.0 113.6L239.5 112.3L242.1 111.1L244.7 109.8L247.3 108.6L249.8 107.4L252.4 106.2L255.0 105.0L257.5 103.8L260.1 102.6L262.7 101.5L265.3 100.4L267.8 99.3L270.4 98.2L273.0 97.1L275.6 96.0L278.1 94.9L280.7 93.9L283.3 92.8L285.8 91.8L288.4 90.8L291.0 89.8L293.6 88.8L296.1 87.8L298.7 86.8L301.3 85.9L303.9 84.9L306.4 84.0L309.0 83.0L311.6 82.1L314.2 81.2L316.7 80.3L319.3 79.4L321.9 78.5L324.4 77.6L327.0 76.7L329.6 75.9L332.2 75.0L334.7 74.2L337.3 73.3L339.9 72.5L342.5 71.7L345.0 70.9L347.6 70.1L350.2 69.2L352.7 68.4L355.3 67.7L357.9 66.9L360.5 66.1L363.0 65.3L365.6 64.6L368.2 63.8L370.8 63.1L373.3 62.3" stroke="#2c3e7a" stroke-width="2.6" fill="none"/><path d="M171.2 154.6v5" stroke="#77716a"/><text x="171" y="174" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><path d="M373.3 154.6v5" stroke="#77716a"/><text x="373" y="174" font-size="13" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">e</text><text x="47" y="67" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="47" y="252" font-size="13" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><text x="253" y="91" font-size="14" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = ln x</text></svg><p style="text-align:center;font-size:.9rem;color:#55504a;margin:.3rem 0 1rem">繞 x 軸旋轉，每個截面是半徑 ln x 的圓</p></figure>

== 驗算與錯法
**微分回去。**
$$(\ln x)^2+x\cdot\frac{2\ln x}x-2\ln x-2+2=(\ln x)^2$$

**估計大小。** 若整段都用最大半徑 $1$，圓柱體積是 $\pi(e-1)\approx5.40$。$2.257$ 比它小，合理。

**常見錯法。** 把 $(\ln x)^2$ 寫成 $2\ln x$。$\ln(x^2)=2\ln x$ 才對，平方的位置不同。
:::

### 正弦與餘弦的次方

:::exam c2-2026-q1-2a 單獨一個奇數次

== 步驟
- $\cos^5x=\cos^4x\cdot\cos x$ :: $5$ 是奇數，留一個 $\cos x$。
- $\cos^4x=(1-\sin^2x)^2$ :: 剩下偶數次，全部換成 $\sin$。
- $u=\sin x,\quad du=\cos x\,dx$ :: 留下的就是 $du$。
- $\int(1-u^2)^2\,du=\int(1-2u^2+u^4)\,du$ :: 展開平方，中間項別漏。
- $=u-\frac{2u^3}3+\frac{u^5}5+C$ :: 逐項積分。
- $=\sin x-\frac{2\sin^3x}3+\frac{\sin^5x}5+C$ :: 換回 $x$。

== 驗算與錯法
**微分回去。**
$$\cos x-2\sin^2x\cos x+\sin^4x\cos x=\cos x(1-\sin^2x)^2=\cos^5x$$

**用華利斯公式核對。** $\int_0^{\pi/2}\cos^5x\,dx=\frac23\cdot\frac45=\frac8{15}$。代答案：$1-\frac23+\frac15=\frac8{15}$，相同。

**常見錯法。** 把 $(1-u^2)^2$ 寫成 $1-u^4$，漏掉 $-2u^2$。
:::

:::exam c2-2026-mid-1a 奇數次配偶數次

== 步驟
- $\sin^3x\cos^2x=(1-\cos^2x)\cos^2x\cdot\sin x$ :: $\sin$ 是奇數次，留一個 $\sin x$，其餘換成 $\cos$。
- $u=\cos x,\quad\sin x\,dx=-du$ :: 負號別掉。
- $-\int(1-u^2)u^2\,du=-\int(u^2-u^4)\,du$ :: 展開。
- $=-\frac{u^3}3+\frac{u^5}5+C$ :: 負號乘進兩項。
- $=-\frac{\cos^3x}3+\frac{\cos^5x}5+C$ :: 換回 $x$。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}\cos^2x\sin x-\cos^4x\sin x&=\cos^2x\sin x(1-\cos^2x)\\&=\sin^3x\cos^2x\end{aligned}$$

**常見錯法。** 看到 $\cos^2x$ 就先用降冪公式。只要有一個是奇數次，就用代換，不需要降冪。
:::

:::exam c2-2026-mid-1e 偶數次

== 步驟
- $\sin^4x=\Big(\frac{1-\cos2x}2\Big)^2$ :: 沒有奇數次，用降冪公式。
- $=\frac14(1-2\cos2x+\cos^22x)$ :: 展開。
- $\cos^22x=\frac{1+\cos4x}2$ :: 還有平方，再降一次，角度加倍。
- $\begin{aligned}\sin^4x&=\frac14\Big(\frac32-2\cos2x+\frac{\cos4x}2\Big)\\&=\frac38-\frac{\cos2x}2+\frac{\cos4x}8\end{aligned}$ :: 合併 $1+\frac12=\frac32$。
- $\int\sin^4x\,dx=\frac{3x}8-\frac{\sin2x}4+\frac{\sin4x}{32}+C$ :: 每一項除以角度的係數。

== 驗算與錯法
**微分回去。** $\frac38-\frac{\cos2x}2+\frac{\cos4x}8$。用 $\cos4x=2\cos^22x-1$：
$$\frac14-\frac{\cos2x}2+\frac{\cos^22x}4=\Big(\frac{1-\cos2x}2\Big)^2=\sin^4x$$

**用華利斯公式核對。** $\int_0^{\pi/2}\sin^4x\,dx=\frac12\cdot\frac34\cdot\frac\pi2=\frac{3\pi}{16}$，代答案得 $\frac38\cdot\frac\pi2=\frac{3\pi}{16}$。

**常見錯法。** 和 $\cos^4x$ 的答案混淆。兩者只差 $\frac{\sin2x}4$ 的正負號。
:::

### 正割、正切與餘割、餘切

:::exam c1-2023-q2-6c 直接就是 $u^3\,du$

== 步驟
- $\sec^2\theta$ 是 $\tan\theta$ 的導數 :: 先檢查有沒有現成的 $du$。有，直接代換。
- $u=\tan\theta,\quad du=\sec^2\theta\,d\theta$ :: 全部對上。
- $\theta=0\Rightarrow u=0,\qquad\theta=\frac\pi4\Rightarrow u=1$ :: 上下限跟著換。
- $\int_0^{\pi/4}\tan^3\theta\sec^2\theta\,d\theta=\int_0^1u^3\,du=\frac14$ :: 次方公式。

== 驗算與錯法
**另一種方法。** 令 $w=\sec\theta$，$\tan^3\theta\sec^2\theta\,d\theta=(w^2-1)w\,dw$，上下限是 $1$ 到 $\sqrt2$：
$$\Big[\frac{w^4}4-\frac{w^2}2\Big]_1^{\sqrt2}=(1-1)-\Big(\frac14-\frac12\Big)=\frac14$$

**常見錯法。** 換成 $u$ 之後還代 $\frac\pi4$，得到 $\frac14\big(\frac\pi4\big)^4\approx0.095$。
:::

:::exam c2-2026-q1-2b $\sec$ 是偶數次

== 步驟
- $\sec^4x\tan^2x=\sec^2x\tan^2x\cdot\sec^2x$ :: $\sec$ 是 $4$ 次，偶數，留 $\sec^2x$。
- $=(1+\tan^2x)\tan^2x\cdot\sec^2x$ :: 另一個 $\sec^2x$ 換成 $1+\tan^2x$。
- $u=\tan x,\quad du=\sec^2x\,dx$ :: 留下的就是 $du$。
- $\int(1+u^2)u^2\,du=\int(u^2+u^4)\,du$ :: 展開。
- $=\frac{\tan^3x}3+\frac{\tan^5x}5+C$ :: 積分後換回 $x$。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}\tan^2x\sec^2x+\tan^4x\sec^2x&=\tan^2x\sec^2x(1+\tan^2x)\\&=\tan^2x\sec^4x\end{aligned}$$

**常見錯法。** 想留 $\sec x\tan x$。拿走後剩 $\sec^3x\tan x$，$\tan$ 變成奇數次，換不成 $\sec$ 的多項式。$\tan$ 是偶數次時不適合用 $u=\sec x$。
:::

:::exam c1-2024-final-4d 兩種代換都可以

== 步驟
- $\tan^3\theta\sec^4\theta=\tan^2\theta\sec^3\theta\cdot(\sec\theta\tan\theta)$ :: $\tan$ 是奇數次，留 $\sec\theta\tan\theta$。
- $=(\sec^2\theta-1)\sec^3\theta\cdot(\sec\theta\tan\theta)$ :: 其餘換成 $\sec$。
- $u=\sec\theta,\quad du=\sec\theta\tan\theta\,d\theta$ :: 對上。
- $\int(u^2-1)u^3\,du=\int(u^5-u^3)\,du$ :: 展開。
- $=\frac{\sec^6\theta}6-\frac{\sec^4\theta}4+C$ :: 積分後換回 $\theta$。

== 另一個正確答案
$\sec$ 也是偶數次，所以可以留 $\sec^2\theta$，令 $t=\tan\theta$：

$$\int(1+t^2)t^3\,dt=\frac{\tan^4\theta}4+\frac{\tan^6\theta}6+C$$

用 $\sec^2\theta=t^2+1$ 展開第一個答案：

$$\frac{(t^2+1)^3}6-\frac{(t^2+1)^2}4=\frac{t^6}6+\frac{t^4}4-\frac1{12}$$

兩者差常數 $\frac1{12}$，都是滿分答案。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}\sec^5\theta\cdot\sec\theta\tan\theta-\sec^3\theta\cdot\sec\theta\tan\theta&=\sec^4\theta\tan\theta(\sec^2\theta-1)\\&=\sec^4\theta\tan^3\theta\end{aligned}$$

**常見錯法。** 發現答案和同學不同，就以為自己錯了而改掉。先微分檢查再決定。
:::

:::exam c1-2023-final-5b 換成 $\cot$ 和 $\csc$

== 步驟
- $\cot^3\theta\csc^4\theta=\cot^2\theta\csc^3\theta\cdot(\csc\theta\cot\theta)$ :: 和 $\tan$、$\sec$ 完全平行。$\cot$ 是奇數次，留 $\csc\theta\cot\theta$。
- $=(\csc^2\theta-1)\csc^3\theta\cdot(\csc\theta\cot\theta)$ :: 恆等式 $1+\cot^2\theta=\csc^2\theta$。
- $u=\csc\theta,\quad du=-\csc\theta\cot\theta\,d\theta$ :: 餘割的導數有負號。
- $-\int(u^2-1)u^3\,du=-\int(u^5-u^3)\,du$ :: 展開。
- $=-\frac{\csc^6\theta}6+\frac{\csc^4\theta}4+C$ :: 負號乘進兩項。

== 驗算與錯法
**微分回去。**
$$\begin{aligned}&-\csc^5\theta(-\csc\theta\cot\theta)+\csc^3\theta(-\csc\theta\cot\theta)\\&\quad=\csc^4\theta\cot\theta(\csc^2\theta-1)\\&\quad=\csc^4\theta\cot^3\theta\end{aligned}$$

**另一個寫法。** 留 $\csc^2\theta$、令 $u=\cot\theta$，得到 $-\frac{\cot^4\theta}4-\frac{\cot^6\theta}6+C$，和上面差常數 $\frac1{12}$。

**常見錯法。** 照抄 $\sec$、$\tan$ 的答案，忘了整體多一個負號。
:::

## 建議習題 {#homework}

課本：Larson《Calculus》第 12 版。題目請看課本，這裡只列老師指定的題號。

| 節 | 題號 | 主要練習 |
|---|---|---|
| 8.1 | 19, 21, 23, 31, 33, 37, 39, 45, 61, 69 | 認型、改寫、代換 |
| 8.2 | 11, 16, 19, 25, 31, 46, 65, 67, 68 | 分部積分、重複使用、應用 |
| 8.3 | 9, 11, 28, 33, 43, 46, 48, 61, 63 | 次方的奇偶、積化和差 |

8.2 的第 46 題老師註明不需要用繪圖軟體。用第 11 版的同學，8.1 和 8.2 的題號相同，8.3 多一題第 71 題。

## 速查表 {#cheat}

| 看到什麼 | 用什麼 | 第一步 |
|---|---|---|
| 某一塊的導數也在式子裡 | 代換 | 令那一塊是 $u$ |
| 分子次數 $\ge$ 分母次數 | 長除 | 化成多項式加真分式 |
| 分子有兩種不同型的項 | 拆分子 | 分成兩個積分 |
| 分母或根號內有一次項 | 配方 | $x^2+bx=(x+\frac b2)^2-\frac{b^2}4$ |
| 分母是 $1\pm\sin x$、$1\pm\cos x$ | 乘共軛 | 分母變成 $\cos^2x$ 或 $\sin^2x$ |
| $x^n$ 乘 $e^{ax}$、$\sin ax$、$\cos ax$ | 分部 $n$ 次，或表格法 | $u=x^n$ |
| $\ln x$、$\arcsin x$、$\arctan x$，單獨或乘 $x^n$ | 分部一次 | 它當 $u$ |
| $e^{ax}\sin bx$、$e^{ax}\cos bx$ | 分部兩次再移項 | 兩次的 $u$ 同一類 |
| $\sec^3x$ | 分部一次再移項 | $dv=\sec^2x\,dx$ |
| 單獨 $\sqrt{a^2-x^2}$、可分解的有理函數 | 下一頁的方法 | 先確定代換行不通 |

| 三角次方 | 留給 $du$ | 其餘換成 |
|---|---|---|
| $\sin$ 正奇數次 | $\sin x$ | $\cos$，注意負號 |
| $\cos$ 正奇數次 | $\cos x$ | $\sin$ |
| $\sin$、$\cos$ 都偶數次 | 沒有 | 降冪公式 |
| $\sec$ 正偶數次 | $\sec^2x$ | $\tan$ |
| $\tan$ 正奇數次 | $\sec x\tan x$ | $\sec$ |
| 只有 $\tan$ 偶數次 | 沒有 | 一個 $\tan^2x$ 換成 $\sec^2x-1$ |
| $\sin mx\cos nx$ | 沒有 | 積化和差 |

:::key 交卷前的檢查
1. 不定積分有沒有 $+C$？
2. 答案微分回去等於被積函數嗎？至少代一個 $x$ 核對數值，不要代 $0$。
3. 定積分換了變數，上下限有沒有一起換？$[uv]$ 有沒有代上下限？
4. 定積分的正負與大小和圖形相符嗎？
:::

:::quiz 綜合
$\int\frac{\ln x}x\,dx$ 用哪個方法最快？
- [ ] 分部積分，$u=\ln x$ :: 做得到，$I=(\ln x)^2-I$，移項得 $\frac12(\ln x)^2$。但代換一步就完成。
- [x] 代換 $u=\ln x$ :: 對。$du=\frac{dx}x$ 就在式子裡，得到 $\frac{(\ln x)^2}2+C$。
- [ ] 拆成 $\int\ln x\,dx\cdot\int\frac1x\,dx$ :: 乘積的積分不等於積分的乘積。
- [ ] 長除 :: 長除用在多項式除以多項式，這裡沒有。
:::

:::quiz 綜合
$\int e^{\sqrt x}\,dx$ 的第一步最好是？
- [ ] 分部，$u=e^{\sqrt x}$、$dv=dx$ :: 得到 $xe^{\sqrt x}-\frac12\int\sqrt x\,e^{\sqrt x}dx$，根號還在，更複雜。
- [ ] 直接寫 $2\sqrt x\,e^{\sqrt x}+C$ :: 微分得到 $\frac{e^{\sqrt x}}{\sqrt x}+e^{\sqrt x}$，多了一項。
- [ ] 令 $u=e^{\sqrt x}$ :: $du=\frac{e^{\sqrt x}}{2\sqrt x}dx$，會留下 $\sqrt x$，要再用 $\ln u$ 表示。
- [x] 令 $y=\sqrt x$，變成 $\int2ye^y\,dy$ :: 對。接著分部，得到 $2(y-1)e^y=2(\sqrt x-1)e^{\sqrt x}+C$。
:::

:::quiz 綜合
甲算 $\int\tan x\sec^2x\,dx$ 得 $\frac12\tan^2x+C$，乙得 $\frac12\sec^2x+C$。
- [x] 都對，兩者差常數 $\frac12$ :: 對。$\sec^2x=1+\tan^2x$，所以 $\frac12\sec^2x=\frac12\tan^2x+\frac12$。
- [ ] 甲對，因為 $\sec^2x$ 是 $\tan x$ 的導數 :: 乙令 $u=\sec x$，$du=\sec x\tan x\,dx$，得到 $\int u\,du$，也對。
- [ ] 乙對，甲少了 $\sec$ :: 甲的答案微分是 $\tan x\sec^2x$，正確。
- [ ] 都錯，應該是 $\frac13\sec^3x$ :: 微分得到 $\sec^3x\tan x$，多了一個 $\sec x$。
:::

:::quiz 綜合
哪一個積分**不能**只用這一頁的方法算出來？
- [ ] $\int x\ln x\,dx$ :: 分部一次：$\frac{x^2}2\ln x-\frac{x^2}4+C$。
- [ ] $\int\frac{x}{\sqrt{9-x^2}}dx$ :: 代換 $u=9-x^2$，得到 $-\sqrt{9-x^2}+C$。
- [ ] $\int\sin^2x\cos^2x\,dx$ :: 兩個都是偶數次，用降冪公式：$\frac x8-\frac{\sin4x}{32}+C$。
- [x] $\int e^{-x^2}dx$ :: 對。它的反導函數無法用初等函數寫出來，任何代換或分部都做不到。機率課裡的常態分布要查表就是這個原因。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。說得出理由才算會。

:::cards
- 被積函數 integrand :: 積分符號裡、$dx$ 前面的那個函數
- 選方法的第一個問題 :: 有沒有一塊的導數也在式子裡？有就代換
- $\int\frac{dx}{a^2+x^2}$ :: $\frac1a\arctan\frac xa+C$
- $\int\frac{dx}{\sqrt{a^2-x^2}}$ :: $\arcsin\frac xa+C$，前面沒有 $\frac1a$
- $\int\sec x\,dx$ :: $\ln\lvert\sec x+\tan x\rvert+C$
- 什麼時候先長除？ :: 分子次數大於或等於分母次數
- 配方 completing the square :: 把一次項併進平方，用來湊 $\arctan$ 或 $\arcsin$
- 分部積分 integration by parts :: $\int u\,dv=uv-\int v\,du$
- LIATE :: 對數、反三角、代數、三角、指數，前面的優先當 $u$
- $\int\ln x\,dx$ :: $x\ln x-x+C$，取 $dv=dx$
- 表格法 tabular method :: 左欄微分、右欄積分，斜著相乘，正負號交替
- 積到又出現原式 :: 叫它 $I$，移項解出來，最後補 $+C$
- $\int\sec^3x\,dx$ :: $\frac12\sec x\tan x+\frac12\ln\lvert\sec x+\tan x\rvert+C$
- 分部積分的面積意義（$u,v\ge0$ 且遞增） :: 曲線下方加左方，等於大長方形減小長方形
- $\sin^mx\cos^nx$ 要拆哪個？ :: 奇數次的那個，留一個給 $du$
- 降冪公式 :: $\sin^2x=\frac{1-\cos2x}2$，$\cos^2x=\frac{1+\cos2x}2$
- $\sec$ 偶數次 :: 留 $\sec^2x$，其餘換成 $\tan$
- $\tan$ 奇數次 :: 留 $\sec x\tan x$，其餘換成 $\sec$
- 華利斯公式 Wallis :: $\int_0^{\pi/2}\cos^nx\,dx$ 的連乘；偶數次才有 $\frac\pi2$
- 積化和差 product-to-sum :: $\sin mx\cos nx=\frac12(\sin(m-n)x+\sin(m+n)x)$
- 兩個答案不一樣 :: 相減看是不是常數，或各自微分
:::
