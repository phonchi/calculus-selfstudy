# 二重積分

**這一頁讀完，你要能做到**

- 看到逐次積分，先畫出積分區域；看到區域，寫得出 $dy\,dx$ 和 $dx\,dy$ 兩種上下限。
- 內層積不出來時，知道要交換次序，並且重新讀邊界，不是把符號對調。
- 用二重積分算曲面底下的體積、兩曲面之間的體積和函數的平均值。
- 看到圓、圓環或 $x^2+y^2$ 時改用極座標，並且不漏掉 $r$。
- 說得出 Fubini 定理和對稱性各需要什麼條件。

**怎麼讀。** 每題先在紙上畫區域，再按「遮住，自己先算」。這一章的錯誤大多發生在上下限，不在積分技巧。

**先檢查先備知識。** 下面五題卡住的話，先補起來再往下讀。

:::qa 1. 把 $x$ 當常數，對 $y$ 積分：$\int(2xy+3y^2)\,dy$ 是什麼？
$xy^2+y^3+C(x)$。$2x$ 是常數倍，$y$ 積成 $\frac{y^2}2$。「積分常數」可以是 $x$ 的任何函數，因為它對 $y$ 微分是 $0$。偏微分的反向動作，不熟的話回去讀 13.3。
:::
:::qa 2. $\int_0^2xe^{x^2}\,dx$ 等於多少？$\int e^{x^2}\,dx$ 呢？
第一個令 $u=x^2$，$du=2x\,dx$，得 $\frac12\int_0^4e^u\,du=\frac{e^4-1}2$。第二個沒有初等反導函數，寫不出公式。兩題只差一個 $x$，這個差別就是交換次序的理由。
:::
:::qa 3. $y=x^2$ 和 $y=2x$ 圍出的區域，$x$ 從哪裡到哪裡？哪條線在上面？
$x^2=2x$ 得 $x(x-2)=0$，所以 $0\le x\le2$。取中間的 $x=1$：$x^2=1$，$2x=2$，直線在上面。用代點判斷上下，不要憑感覺。
:::
:::qa 4. $\int_0^{\pi/2}\cos^2\theta\,d\theta$ 等於多少？
用 $\cos^2\theta=\frac{1+\cos2\theta}2$，得 $\left[\frac\theta2+\frac{\sin2\theta}4\right]_0^{\pi/2}=\frac\pi4$。極座標會一直用到它，見 8.3。
:::
:::qa 5. 圓 $x^2+y^2=4$ 和直線 $x=3$ 的極座標方程式是什麼？
圓是 $r=2$。直線：$r\cos\theta=3$，所以 $r=3\sec\theta$。用的是 $x=r\cos\theta$、$y=r\sin\theta$、$r^2=x^2+y^2$（10.4）。
:::

## 逐次積分與平面面積 {#s141 14.1}

:::why
雷射切割一塊鋼板，板厚和密度固定，重量就由面積決定。邊界是曲線時，你可以把板子切成很多鉛直細條，每一條的長度隨位置改變。把長度加總就是面積。

同一塊板子也可以切成水平細條。面積不變，但算式會變，有時一種切法只要一個積分，另一種要兩個。這一節練的就是怎麼切、怎麼把切法寫成上下限。
:::

:::video 14.1
:::

### 對一個變數積分，另一個當常數

已知 $f_x(x,y)=2xy$，想找回 $f$。把 $y$ 當常數，對 $x$ 積分：
$$f(x,y)=\int2xy\,dx=y\int2x\,dx=x^2y+C(y)$$
「積分常數」是 $C(y)$，它可以是 $y$ 的任何函數。例如 $x^2y+\sin y$ 對 $x$ 偏微分也是 $2xy$。所以只知道 $f_x$ 時，$f$ 只能還原一部分。

定積分沒有這個麻煩，$C(y)$ 相減就消掉了。上下限可以含有另一個變數：

:::note 對一個變數的定積分
對 $x$ 積分：
$$\begin{aligned}\int_{h_1(y)}^{h_2(y)}f_x(x,y)\,dx&=f(x,y)\Big|_{h_1(y)}^{h_2(y)}\\&=f(h_2(y),y)-f(h_1(y),y)\end{aligned}$$
對 $y$ 積分：
$$\begin{aligned}\int_{g_1(x)}^{g_2(x)}f_y(x,y)\,dy&=f(x,y)\Big|_{g_1(x)}^{g_2(x)}\\&=f(x,g_2(x))-f(x,g_1(x))\end{aligned}$$
:::

對 $x$ 積分時，上下限代進 $x$ 的位置，$y$ 不動。積完之後 $x$ 就消失了，結果只剩 $y$。

**正在積分的變數不能出現在自己的上下限。** $\int_0^xy\,dx$ 這種寫法沒有意義：上下限的工作是告訴你 $x$ 從哪裡走到哪裡，「走到 $x$」等於沒說。

:::predict $\int_1^x(2xy+3y^2)\,dy$ 算完以後，答案裡會有哪些變數？
只有 $x$。$y$ 從 $1$ 走到 $x$，走完就用掉了。如果算完還看到 $y$，就是上下限代錯了地方。
:::

:::example ch14/14.1/2 積分的積分
計算 $\int_1^2\left[\int_1^x(2xy+3y^2)\,dy\right]dx$。

== 步驟
- $\int_1^x(2xy+3y^2)\,dy=\left[xy^2+y^3\right]_{y=1}^{y=x}$ :: 先做括號裡面。$x$ 當常數，$2xy$ 積成 $xy^2$，$3y^2$ 積成 $y^3$。
- $=(x\cdot x^2+x^3)-(x\cdot1^2+1^3)$ :: 把 $y=x$ 和 $y=1$ 代進 $y$ 的位置，原來的 $x$ 不動。
- $=2x^3-x-1$ :: 整理。$y$ 已經消失。
- $\int_1^2(2x^3-x-1)\,dx=\left[\frac{x^4}2-\frac{x^2}2-x\right]_1^2$ :: 剩下普通的單變數積分。
- $=(8-2-2)-\left(\frac12-\frac12-1\right)$ :: 上限減下限。
- $=4-(-1)=5$ :: 減負數變加。

== 積分區域
外層說 $1\le x\le2$，內層說 $1\le y\le x$。兩個條件合起來，是由 $y=1$、$y=x$、$x=2$ 圍成的三角形。

<figure data-fig="ex2" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 300" role="img" aria-label="鉛直切片：1 ≤ y ≤ x，x 從 1 到 2" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M136.0 164.0L229.3 164.0L229.3 70.7Z" fill="#dfe7f5"/><path d="M24.0 257.3H276.0M42.7 276.0V24.0" stroke="#77716a" fill="none"/><path d="M42.7 257.3L266.7 33.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M136.0 164.0L229.3 164.0L229.3 70.7L136.0 164.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M192.0 164.0L192.0 108.0" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="136" y="273" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="229" y="273" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="37" y="168" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="37" y="75" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="240" y="41" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="183" y="182" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 1</text><text x="284" y="251" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="50" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">鉛直切片：1 ≤ y ≤ x，x 從 1 到 2</div></div></div></figure>

固定一個 $x$，紅色切片從下邊界 $y=1$ 走到上邊界 $y=x$。這就是內層的上下限。

== 驗算與錯法
**換次序驗算。** 同一個三角形也可以寫成 $1\le y\le2$、$y\le x\le2$：
$$\begin{aligned}\int_1^2\int_y^2(2xy+3y^2)\,dx\,dy&=\int_1^2\left[x^2y+3xy^2\right]_{x=y}^{x=2}dy\\&=\int_1^2(4y+6y^2-4y^3)\,dy\end{aligned}$$
$$=\left[2y^2+2y^3-y^4\right]_1^2=(8+16-16)-(2+2-1)=5$$
相同。

**常見錯法。** 把 $y$ 的上下限代進 $x$：$xy^2+y^3$ 裡的 $x$ 也換成 $1$，得到 $2x^3-2$。這樣外層積分是 $\frac{11}2$，不是 $5$。在括號右下角寫明 $y=1$、$y=x$ 可以避免。
:::

### 逐次積分與積分區域

例題 2 這種「先積一個變數，再積另一個」的式子叫**逐次積分**（iterated integral）。括號通常省略：
$$\int_a^b\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\,dx\qquad\int_c^d\int_{h_1(y)}^{h_2(y)}f(x,y)\,dx\,dy$$
從裡面往外讀。靠近 $f$ 的 $dy$ 配內層的積分號，最外面的 $dx$ 配外層的積分號。上下限畫出來的平面區域叫**積分區域**（region of integration）$R$。

:::key 上下限的兩條規則
1. **內層**的上下限可以含外層變數，不能含內層變數自己。
2. **外層**的上下限一定是常數。它後面沒有別的積分能把變數積掉。
:::

| 寫法 | 可以嗎？ | 理由 |
|---|---|---|
| $\int_0^1\int_0^xf\,dy\,dx$ | 可以 | 內層對 $y$ 積分，上限含外層的 $x$ |
| $\int_0^1\int_0^yf\,dx\,dy$ | 可以 | 內層對 $x$ 積分，上限含外層的 $y$ |
| $\int_0^1\int_0^yf\,dy\,dx$ | 不行 | 內層對 $y$ 積分，上限又是 $y$ |
| $\int_0^x\int_0^1f\,dy\,dx$ | 不行 | 外層上限含 $x$，算完不是一個數 |

拿到題目可以先用這兩條檢查，不合就是抄錯或換錯。

### 平面區域的面積

設 $R$ 由 $a\le x\le b$、$g_1(x)\le y\le g_2(x)$ 圍成。4.4 和 7.1 的做法是 $\int_a^b[g_2(x)-g_1(x)]\,dx$。中間的長度也可以寫成積分：
$$\int_{g_1(x)}^{g_2(x)}dy=y\Big|_{g_1(x)}^{g_2(x)}=g_2(x)-g_1(x)$$
代回去，面積就是被積函數為 $1$ 的逐次積分。

:::definition 14.1（平面區域的面積 Area of a region in the plane）
1. （鉛直單純 vertically simple）若 $R$ 由 $a\le x\le b$、$g_1(x)\le y\le g_2(x)$ 定義，$g_1$、$g_2$ 在 $[a,b]$ 連續，則
$$A=\int_a^b\int_{g_1(x)}^{g_2(x)}dy\,dx$$
2. （水平單純 horizontally simple）若 $R$ 由 $c\le y\le d$、$h_1(y)\le x\le h_2(y)$ 定義，$h_1$、$h_2$ 在 $[c,d]$ 連續，則
$$A=\int_c^d\int_{h_1(y)}^{h_2(y)}dx\,dy$$
:::

- **鉛直單純**：用鉛直切片。每一刀從下邊界到上邊界，次序是 $dy\,dx$。
- **水平單純**：用水平切片。每一刀從左邊界到右邊界，次序是 $dx\,dy$。
- **$g_1\le g_2$ 不能少。** 上下顛倒的話，長度變成負的，算出負的面積。
- **連續**保證切片長度可以積分。邊界公式中途換掉時，不必硬湊，在換的地方切開。

:::widget double_int_scan 移動切片，讀出上下限
綠點是切片的起點，紫點是終點。它們壓在哪條邊界上，內層的上下限就是那條邊界的公式。

1. 從例題 5 開始，先看水平切片，再換成鉛直切片。區域一樣，兩端碰到的邊界不同，式子也就不同。
2. 換到「2025 期末 6(b) 的三角形」。鉛直切片的上端在 $x=3$ 換了一條線，要拆成兩塊；水平切片一塊就夠。
3. 換到例題 6。兩種切法都要拆。
4. 換到例題 4。鉛直切片一塊，水平切片要三塊。這題就該選 $dy\,dx$。
:::

:::strategy 從區域讀出上下限
1. **畫圖**，標出每條邊界的方程式和交點。
2. **選切片方向。** 鉛直切片是 $dy\,dx$，水平切片是 $dx\,dy$。
3. **內層：跟著一條切片走。** 鉛直切片從下往上，上下限寫成 $x$ 的函數；水平切片從左往右，寫成 $y$ 的函數。
4. **外層：切片能放的最小位置到最大位置**，兩個都是常數。
5. 切片一端碰到的邊界中途換掉，就在那裡把區域拆開。
:::

:::example ee14/14.1/3 矩形 [fold]
用逐次積分表示矩形 $a\le x\le b$、$c\le y\le d$ 的面積。

== 步驟
- $a\le x\le b,\quad c\le y\le d$ :: 四條邊都是常數，鉛直單純，也是水平單純。兩種次序都可以，這裡選 $dy\,dx$。
- $A=\int_a^b\int_c^ddy\,dx$ :: 內層是切片，從 $y=c$ 到 $y=d$。
- $=\int_a^b\left[y\right]_c^ddx=\int_a^b(d-c)\,dx$ :: 每條切片一樣長，都是 $d-c$。
- $=(d-c)\left[x\right]_a^b=(d-c)(b-a)$ :: $d-c$ 是常數，提出來。

== 圖形
<figure data-fig="rect" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 243" role="img" aria-label="矩形 a ≤ x ≤ b，c ≤ y ≤ d" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M104.2 150.2L241.6 150.2L241.6 58.4L104.2 58.4Z" fill="#dfe7f5"/><path d="M24.0 196.1H276.0M46.9 219.0V24.0" stroke="#77716a" fill="none"/><path d="M104.2 150.2L241.6 150.2L241.6 58.4L104.2 58.4L104.2 150.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M161.5 150.2L161.5 58.4" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="104" y="212" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a</text><text x="242" y="212" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">b</text><text x="41" y="154" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">c</text><text x="41" y="62" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">d</text><text x="284" y="190" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="54" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">矩形 a ≤ x ≤ b，c ≤ y ≤ d</div></div></div></figure>

只有矩形的四個上下限全是常數。其他形狀的內層上下限通常含有外層變數。看到四個常數，就可以斷定區域是矩形。

== 驗算與錯法
**換次序驗算。** $\int_c^d\int_a^bdx\,dy=\int_c^d(b-a)\,dy=(b-a)(d-c)$，相同，也就是長乘寬。

**常見錯法。** 換次序時只對調 $dx$、$dy$，寫成 $\int_a^b\int_c^ddx\,dy$。這樣 $x$ 從 $c$ 到 $d$，變成另一個矩形。面積湊巧一樣，被積函數不是常數時就會錯。
:::

:::example ch14/14.1/4 正弦與餘弦之間
用逐次積分求 $f(x)=\sin x$、$g(x)=\cos x$ 在 $x=\frac\pi4$ 到 $x=\frac{5\pi}4$ 之間圍成的面積。

== 步驟
- $\sin x=\cos x\Rightarrow\tan x=1$ :: 先確認交點。$x=\frac\pi4$ 和 $x=\frac{5\pi}4$ 正好是相鄰的兩個。
- $x=\pi$：$\sin\pi=0\gt\cos\pi=-1$ :: 兩個交點之間代一點，判斷 $\sin x$ 在上。兩曲線在中間不再相交，所以整段都是這樣。
- $A=\int_{\pi/4}^{5\pi/4}\int_{\cos x}^{\sin x}dy\,dx$ :: 鉛直切片從 $y=\cos x$ 走到 $y=\sin x$。
- $=\int_{\pi/4}^{5\pi/4}(\sin x-\cos x)\,dx$ :: 內層是切片長度，上減下。
- $=\left[-\cos x-\sin x\right]_{\pi/4}^{5\pi/4}$ :: $\sin x$ 的反導函數是 $-\cos x$，$\cos x$ 的是 $\sin x$。
- $=\left(\frac{\sqrt2}2+\frac{\sqrt2}2\right)-\left(-\frac{\sqrt2}2-\frac{\sqrt2}2\right)$ :: $\frac{5\pi}4$ 的正弦和餘弦都是 $-\frac{\sqrt2}2$，加負號後變正。
- $=2\sqrt2$ :: 約 $2.83$。

== 圖形
<figure data-fig="sincos" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 440 250" role="img" aria-label="sin x 在上，cos x 在下" style="width:100%;max-width:480px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M107.0 74.9L110.6 72.2L114.3 69.8L118.0 67.4L121.6 65.2L125.3 63.2L129.0 61.4L132.6 59.7L136.3 58.3L140.0 57.0L143.6 55.9L147.3 55.0L151.0 54.3L154.6 53.8L158.3 53.5L162.0 53.4L165.6 53.5L169.3 53.8L173.0 54.3L176.6 55.0L180.3 55.9L183.9 57.0L187.6 58.3L191.3 59.7L194.9 61.4L198.6 63.2L202.3 65.2L205.9 67.4L209.6 69.8L213.3 72.2L216.9 74.9L220.6 77.7L224.3 80.6L227.9 83.7L231.6 86.8L235.3 90.1L238.9 93.5L242.6 97.0L246.3 100.5L249.9 104.1L253.6 107.8L257.3 111.6L260.9 115.3L264.6 119.2L268.2 123.0L271.9 126.8L275.6 130.7L279.2 134.5L282.9 138.3L286.6 142.1L290.2 145.8L293.9 149.5L297.6 153.2L301.2 156.7L304.9 160.2L308.6 163.6L312.2 166.8L315.9 170.0L319.6 173.1L323.2 176.0L326.9 178.8L326.9 178.8L323.2 181.4L319.6 183.9L315.9 186.3L312.2 188.4L308.6 190.4L304.9 192.3L301.2 193.9L297.6 195.4L293.9 196.7L290.2 197.8L286.6 198.7L282.9 199.4L279.2 199.9L275.6 200.2L271.9 200.3L268.2 200.2L264.6 199.9L260.9 199.4L257.3 198.7L253.6 197.8L249.9 196.7L246.3 195.4L242.6 193.9L238.9 192.3L235.3 190.4L231.6 188.4L227.9 186.3L224.3 183.9L220.6 181.4L216.9 178.8L213.3 176.0L209.6 173.1L205.9 170.0L202.3 166.8L198.6 163.6L194.9 160.2L191.3 156.7L187.6 153.2L183.9 149.5L180.3 145.8L176.6 142.1L173.0 138.3L169.3 134.5L165.6 130.7L162.0 126.8L158.3 123.0L154.6 119.2L151.0 115.3L147.3 111.6L143.6 107.8L140.0 104.1L136.3 100.5L132.6 97.0L129.0 93.5L125.3 90.1L121.6 86.8L118.0 83.7L114.3 80.6L110.6 77.7L107.0 74.9Z" fill="#dfe7f5"/><path d="M24.0 126.8H416.0M52.0 226.0V24.0" stroke="#77716a" fill="none"/><path d="M52.0 126.8L55.9 122.8L59.8 118.7L63.7 114.7L67.6 110.6L71.4 106.7L75.3 102.8L79.2 99.0L83.1 95.3L87.0 91.6L90.9 88.1L94.8 84.7L98.7 81.4L102.6 78.3L106.4 75.3L110.3 72.5L114.2 69.8L118.1 67.3L122.0 65.0L125.9 62.9L129.8 61.0L133.7 59.3L137.6 57.8L141.4 56.5L145.3 55.4L149.2 54.6L153.1 54.0L157.0 53.6L160.9 53.4L164.8 53.4L168.7 53.7L172.6 54.2L176.4 54.9L180.3 55.9L184.2 57.1L188.1 58.5L192.0 60.0L195.9 61.8L199.8 63.8L203.7 66.0L207.6 68.4L211.4 71.0L215.3 73.7L219.2 76.6L223.1 79.7L227.0 82.9L230.9 86.2L234.8 89.7L238.7 93.2L242.6 96.9L246.4 100.7L250.3 104.6L254.2 108.5L258.1 112.4L262.0 116.5L265.9 120.5L269.8 124.6L273.7 128.7L277.6 132.8L281.4 136.8L285.3 140.8L289.2 144.8L293.1 148.7L297.0 152.6L300.9 156.4L304.8 160.1L308.7 163.7L312.6 167.1L316.4 170.5L320.3 173.7L324.2 176.8L328.1 179.7L332.0 182.4L335.9 185.0L339.8 187.4L343.7 189.6L347.6 191.6L351.4 193.5L355.3 195.1L359.2 196.5L363.1 197.7L367.0 198.6L370.9 199.4L374.8 199.9L378.7 200.2L382.6 200.3L386.4 200.1L390.3 199.8L394.2 199.1L398.1 198.3L402.0 197.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M52.0 53.4L55.9 53.5L59.8 53.8L63.7 54.4L67.6 55.2L71.4 56.2L75.3 57.4L79.2 58.9L83.1 60.5L87.0 62.4L90.9 64.4L94.8 66.7L98.7 69.1L102.6 71.7L106.4 74.5L110.3 77.4L114.2 80.5L118.1 83.8L122.0 87.1L125.9 90.6L129.8 94.2L133.7 98.0L137.6 101.7L141.4 105.6L145.3 109.6L149.2 113.5L153.1 117.6L157.0 121.6L160.9 125.7L164.8 129.8L168.7 133.9L172.6 137.9L176.4 141.9L180.3 145.9L184.2 149.8L188.1 153.6L192.0 157.4L195.9 161.1L199.8 164.6L203.7 168.1L207.6 171.4L211.4 174.5L215.3 177.6L219.2 180.4L223.1 183.2L227.0 185.7L230.9 188.0L234.8 190.2L238.7 192.2L242.6 193.9L246.4 195.5L250.3 196.8L254.2 198.0L258.1 198.9L262.0 199.6L265.9 200.0L269.8 200.3L273.7 200.3L277.6 200.1L281.4 199.6L285.3 198.9L289.2 198.1L293.1 196.9L297.0 195.6L300.9 194.1L304.8 192.3L308.7 190.4L312.6 188.3L316.4 185.9L320.3 183.4L324.2 180.7L328.1 177.9L332.0 174.8L335.9 171.7L339.8 168.4L343.7 165.0L347.6 161.4L351.4 157.8L355.3 154.0L359.2 150.2L363.1 146.3L367.0 142.3L370.9 138.3L374.8 134.3L378.7 130.2L382.6 126.1L386.4 122.0L390.3 118.0L394.2 113.9L398.1 109.9L402.0 106.0" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M206.0 170.1L206.0 67.4" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="107" y="143" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">π/4</text><text x="327" y="143" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">5π/4</text><text x="46" y="57" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="46" y="204" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><text x="193" y="44" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">sin x</text><text x="374" y="111" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">cos x</text><text x="424" y="121" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="59" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">sin x 在上，cos x 在下</div></div></div></figure>

有一部分區域在 $x$ 軸下方。沒關係，切片長度是「上減下」，和在不在軸的上方無關。

== 驗算與錯法
**換方法驗算。** $\sin x-\cos x=\sqrt2\sin\left(x-\frac\pi4\right)$。令 $u=x-\frac\pi4$，面積是 $\sqrt2\int_0^\pi\sin u\,du=\sqrt2\cdot2=2\sqrt2$。

**常見錯法。** 看到 $f$ 寫在前面、$g$ 寫在後面，就把 $\cos x$ 當上邊界，得到 $-2\sqrt2$。面積是負的，表示上下顛倒了。要用代點判斷，不是看題目的順序。
:::

### 交換積分次序

:::predict 把 $\int_0^2\int_{y^2}^4dx\,dy$ 換次序，可以寫成 $\int_{y^2}^4\int_0^2dy\,dx$ 嗎？
不行。外層上下限有 $y^2$，不是常數，違反規則 2。換次序不是搬動符號，而是把同一個區域重新描述一次。
:::

:::strategy 交換次序的四步
1. **寫出原來的不等式。** 外層變數在哪兩個常數之間，內層變數在哪兩條邊界之間。
2. **畫出區域**，標交點。
3. **換方向切，重讀邊界。** 把邊界方程式改成解另一個變數，例如 $x=y^2$ 改成 $y=\sqrt x$。
4. **檢查**：外層是常數；新的切片兩端都落在邊界上；需要時拆塊。
:::

:::example ch14/14.1/5 比較兩種次序
畫出 $\int_0^2\int_{y^2}^4dx\,dy$ 代表的區域，改寫成 $dy\,dx$ 的次序，並驗證兩個值相同。

== 步驟
**原來的次序**

- $0\le y\le2,\quad y^2\le x\le4$ :: 外層是 $y$，內層是 $x$。水平切片從拋物線 $x=y^2$ 走到直線 $x=4$。
- $\int_0^2\int_{y^2}^4dx\,dy=\int_0^2(4-y^2)\,dy$ :: 內層是切片長度，右減左。
- $=\left[4y-\frac{y^3}3\right]_0^2=8-\frac83=\frac{16}3$ :: 代入上下限。

**重讀邊界**

- 邊界是 $x=y^2$、$x=4$、$y=0$，交點 $(0,0)$、$(4,0)$、$(4,2)$ :: 把 $x=4$ 代入 $x=y^2$，$y\ge0$，得 $y=2$。
- $x=y^2\Rightarrow y=\sqrt x$ :: 改用鉛直切片，要把邊界寫成 $y=\cdots$。$0\le y\le2$，取正根。
- $0\le x\le4,\quad0\le y\le\sqrt x$ :: 切片從 $x$ 軸走到 $y=\sqrt x$。$x$ 最小是 $0$，最大是 $4$。

**新的次序**

- $\int_0^4\int_0^{\sqrt x}dy\,dx=\int_0^4\sqrt x\,dx$ :: 內層是上減下。
- $=\left[\frac23x^{3/2}\right]_0^4=\frac23\cdot8=\frac{16}3$ :: $4^{3/2}=8$。兩個值相同。

== 圖形
回到上面的「移動切片」互動，選例題 5，切換兩種次序。

| | 水平切片 $dx\,dy$ | 鉛直切片 $dy\,dx$ |
|---|---|---|
| 內層 | $x$ 從 $y^2$ 到 $4$ | $y$ 從 $0$ 到 $\sqrt x$ |
| 外層 | $y$ 從 $0$ 到 $2$ | $x$ 從 $0$ 到 $4$ |

四個上下限全部換掉了，沒有一個是直接搬過去的。

== 驗算與錯法
**合理性檢查。** 區域裝在 $4\times2=8$ 的長方形裡，又包含頂點 $(0,0)$、$(4,0)$、$(4,2)$、面積 $4$ 的三角形。$4\lt\frac{16}3\lt8$，合理。

**常見錯法。** 換完寫成 $\int_0^4\int_{\sqrt x}^2dy\,dx$。那是拋物線上方的另一塊，面積是 $8-\frac{16}3=\frac83$。要跟著切片從下往上走，先碰到的是 $x$ 軸。
:::

:::example ch14/14.1/6 必須拆成兩塊 [fold]
區域 $R$ 在拋物線 $y=4x-x^2$ 下方、$x$ 軸上方、直線 $y=-3x+6$ 上方。求 $R$ 的面積。

== 步驟
**找交點**

- $4x-x^2=-3x+6\Rightarrow x^2-7x+6=0$ :: 拋物線和直線的交點。
- $(x-1)(x-6)=0\Rightarrow x=1$ :: $x=6$ 時 $y=-12$，在 $x$ 軸下方，不要。交點是 $(1,3)$。
- 直線與 $x$ 軸交於 $x=2$；拋物線與 $x$ 軸交於 $x=0,4$ :: 令 $y=0$。

**下邊界在 $x=2$ 換掉**

- $1\le x\le2$：$6-3x\le y\le4x-x^2$ :: 這一段直線在 $x$ 軸上方，切片從直線開始。
- $2\le x\le4$：$0\le y\le4x-x^2$ :: 直線掉到 $x$ 軸下方，切片改從 $x$ 軸開始。
- $A=\int_1^2\int_{6-3x}^{4x-x^2}dy\,dx+\int_2^4\int_0^{4x-x^2}dy\,dx$ :: 兩塊相加，兩塊只共用一條線段，不重複。

**第一塊**

- $\int_1^2(4x-x^2-6+3x)\,dx=\int_1^2(7x-x^2-6)\,dx$ :: 上減下，減 $6-3x$ 時兩項都要變號。
- $=\left[\frac{7x^2}2-\frac{x^3}3-6x\right]_1^2$ :: 逐項積分。
- $=\left(14-\frac83-12\right)-\left(\frac72-\frac13-6\right)$ :: 代入 $x=2$ 和 $x=1$。
- $=-\frac23+\frac{17}6=\frac{13}6$ :: 通分成六分之幾。

**第二塊**

- $\int_2^4(4x-x^2)\,dx=\left[2x^2-\frac{x^3}3\right]_2^4$ :: 逐項積分。
- $=\frac{32}3-\frac{16}3=\frac{16}3$ :: $32-\frac{64}3=\frac{32}3$，$8-\frac83=\frac{16}3$。

**合計**

- $A=\frac{13}6+\frac{32}6=\frac{45}6=\frac{15}2$ :: 相加。

== 圖形
<figure data-fig="ex6" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 360 330" role="img" aria-label="在 x = 2 換下邊界，拆成兩塊" style="width:100%;max-width:400px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M111.4 110.8L112.4 113.5L113.4 116.2L114.5 118.9L115.5 121.6L116.6 124.3L117.6 127.0L118.6 129.7L119.7 132.5L120.7 135.2L121.8 137.9L122.8 140.6L123.8 143.3L124.9 146.0L125.9 148.7L127.0 151.4L128.0 154.2L129.0 156.9L130.1 159.6L131.1 162.3L132.2 165.0L133.2 167.7L134.2 170.4L135.3 173.1L136.3 175.8L137.4 178.6L138.4 181.3L139.4 184.0L140.5 186.7L141.5 189.4L142.6 192.1L143.6 194.8L144.6 197.5L145.7 200.2L146.7 203.0L147.8 205.7L148.8 208.4L149.8 211.1L150.9 213.8L151.9 216.5L153.0 219.2L154.0 221.9L155.0 224.7L156.1 227.4L157.1 230.1L158.2 232.8L159.2 235.5L160.2 238.2L161.3 240.9L162.3 243.6L163.4 246.3L164.4 249.1L165.4 251.8L166.5 254.5L167.5 257.2L168.6 259.9L169.6 262.6L170.6 265.3L171.7 268.0L172.7 270.8L173.8 273.5L173.8 56.5L172.7 56.6L171.7 56.6L170.6 56.7L169.6 56.8L168.6 56.9L167.5 57.1L166.5 57.3L165.4 57.5L164.4 57.8L163.4 58.0L162.3 58.4L161.3 58.7L160.2 59.1L159.2 59.5L158.2 59.9L157.1 60.4L156.1 60.9L155.0 61.4L154.0 62.0L153.0 62.6L151.9 63.2L150.9 63.8L149.8 64.5L148.8 65.2L147.8 66.0L146.7 66.7L145.7 67.5L144.6 68.3L143.6 69.2L142.6 70.1L141.5 71.0L140.5 72.0L139.4 72.9L138.4 74.0L137.4 75.0L136.3 76.1L135.3 77.2L134.2 78.3L133.2 79.5L132.2 80.6L131.1 81.9L130.1 83.1L129.0 84.4L128.0 85.7L127.0 87.0L125.9 88.4L124.9 89.8L123.8 91.2L122.8 92.7L121.8 94.2L120.7 95.7L119.7 97.3L118.6 98.9L117.6 100.5L116.6 102.1L115.5 103.8L114.5 105.5L113.4 107.2L112.4 109.0L111.4 110.8Z" fill="#f7e3bd"/><path d="M173.8 273.5L298.6 273.5L298.6 273.5L296.5 266.3L294.4 259.2L292.3 252.3L290.2 245.5L288.2 238.8L286.1 232.2L284.0 225.8L281.9 219.5L279.8 213.3L277.8 207.2L275.7 201.2L273.6 195.4L271.5 189.6L269.4 184.0L267.4 178.6L265.3 173.2L263.2 168.0L261.1 162.8L259.0 157.8L257.0 152.9L254.9 148.2L252.8 143.5L250.7 139.0L248.6 134.6L246.6 130.4L244.5 126.2L242.4 122.2L240.3 118.2L238.2 114.4L236.2 110.8L234.1 107.2L232.0 103.8L229.9 100.5L227.8 97.3L225.8 94.2L223.7 91.2L221.6 88.4L219.5 85.7L217.4 83.1L215.4 80.6L213.3 78.3L211.2 76.1L209.1 74.0L207.0 72.0L205.0 70.1L202.9 68.3L200.8 66.7L198.7 65.2L196.6 63.8L194.6 62.6L192.5 61.4L190.4 60.4L188.3 59.5L186.2 58.7L184.2 58.0L182.1 57.5L180.0 57.1L177.9 56.8L175.8 56.6L173.8 56.5Z" fill="#dfe7f5"/><path d="M24.0 273.5H336.0M49.0 306.0V24.0" stroke="#77716a" fill="none"/><path d="M49.0 273.5L53.1 259.2L57.3 245.5L61.4 232.2L65.6 219.5L69.8 207.2L73.9 195.4L78.1 184.0L82.2 173.2L86.4 162.8L90.6 152.9L94.7 143.5L98.9 134.6L103.0 126.2L107.2 118.2L111.4 110.8L115.5 103.8L119.7 97.3L123.8 91.2L128.0 85.7L132.2 80.6L136.3 76.1L140.5 72.0L144.6 68.3L148.8 65.2L153.0 62.6L157.1 60.4L161.3 58.7L165.4 57.5L169.6 56.8L173.8 56.5L177.9 56.8L182.1 57.5L186.2 58.7L190.4 60.4L194.6 62.6L198.7 65.2L202.9 68.3L207.0 72.0L211.2 76.1L215.4 80.6L219.5 85.7L223.7 91.2L227.8 97.3L232.0 103.8L236.2 110.8L240.3 118.2L244.5 126.2L248.6 134.6L252.8 143.5L257.0 152.9L261.1 162.8L265.3 173.2L269.4 184.0L273.6 195.4L277.8 207.2L281.9 219.5L286.1 232.2L290.2 245.5L294.4 259.2L298.6 273.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M80.2 29.4L183.1 297.9" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M173.8 273.5L173.8 56.5" stroke="#a86b07" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M142.6 192.1L142.6 70.1" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><path d="M236.2 273.5L236.2 110.8" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="111" y="289" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="174" y="289" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="299" y="289" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="43" y="115" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="324" y="117" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = 4x − x²</text><text x="94" y="46" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = 6 − 3x</text><text x="154" y="119" font-size="15" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">R₁</text><text x="199" y="187" font-size="15" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">R₂</text><text x="344" y="267" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="56" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">在 x = 2 換下邊界，拆成兩塊</div></div></div></figure>

在 $x=1.5$ 和 $x=3$ 各切一刀，下端碰到的邊界不同。這就是要拆的訊號。

== 另一種次序
水平切片也要拆，因為左邊界在 $y=3$ 換掉。把拋物線解成 $x$：$x=2\pm\sqrt{4-y}$。
$$A=\int_0^3\int_{(6-y)/3}^{2+\sqrt{4-y}}dx\,dy+\int_3^4\int_{2-\sqrt{4-y}}^{2+\sqrt{4-y}}dx\,dy$$
第一項 $\int_0^3\left(\frac y3+\sqrt{4-y}\right)dy=\frac32+\frac{14}3=\frac{37}6$，第二項 $\int_3^42\sqrt{4-y}\,dy=\frac43$。合計 $\frac{45}6=\frac{15}2$。答案相同，計算比較麻煩，所以選 $dy\,dx$。

== 驗算與錯法
**換方法驗算。** 整個拋物線拱形的面積是 $\int_0^4(4x-x^2)\,dx=\frac{32}3$。扣掉 $0\le x\le1$ 的部分 $\int_0^1(4x-x^2)\,dx=\frac53$，再扣掉直線下方、$1\le x\le2$ 的三角形 $\frac12\cdot1\cdot3=\frac32$：
$$\frac{32}3-\frac53-\frac32=\frac{15}2$$

**常見錯法。** 不拆，直接寫 $\int_1^4\int_{6-3x}^{4x-x^2}dy\,dx$。算出來是 $\frac{27}2$，因為把 $x$ 軸下方、直線上方的三角形也算進去了。那塊面積是 $\frac12\cdot2\cdot6=6$，剛好是多出來的量。
:::

:::warn 14.1 最常見的錯
- 換次序只對調 $dx$、$dy$ 或把上下限搬過去，沒有重讀邊界。
- 外層上下限留著變數。算完的面積一定是數字。
- 沒有檢查誰在上、誰在右，得到負的面積。
- 切片端點換了邊界卻沒有拆塊。
:::

:::quiz 14.1 上下限
下列哪一個是有意義的逐次積分？
- [ ] $\int_0^1\int_0^{x}xy\,dx\,dy$ :: 內層對 $x$ 積分，上限又是 $x$。正在積的變數不能當自己的上下限。
- [ ] $\int_0^{y}\int_0^1xy\,dx\,dy$ :: 外層對 $y$ 積分，上限是 $y$。外層上下限必須是常數。
- [x] $\int_0^1\int_{y^2}^{y}xy\,dx\,dy$ :: 對。內層對 $x$ 積分，上下限只含外層的 $y$；外層是常數。
- [ ] $\int_x^1\int_0^1xy\,dy\,dx$ :: 外層下限是 $x$，算完會留下變數。
:::

:::quiz 14.1 偏積分
$\int_0^{y}2xy\,dx$ 等於多少？
- [x] $y^3$ :: 對。$y$ 當常數，$\left[x^2y\right]_0^y=y^2\cdot y$。
- [ ] $x^2y$ :: 還沒有代上下限。定積分做完，$x$ 要消失。
- [ ] $xy^2$ :: 這是對 $y$ 積分的結果。看清楚後面是 $dx$。
- [ ] $y^2$ :: 代入 $x=y$ 時漏掉原本就有的 $y$。
:::

:::quiz 14.1 交換次序
$\int_0^1\int_{x}^{1}f\,dy\,dx$ 換次序之後是哪一個？
- [ ] $\int_x^1\int_0^1f\,dx\,dy$ :: 只是搬動上下限，外層出現變數 $x$。
- [ ] $\int_0^1\int_y^1f\,dx\,dy$ :: 這是 $x$ 比 $y$ 大的三角形。原區域是 $x\le y$，在直線 $y=x$ 上方。
- [ ] $\int_0^1\int_0^1f\,dx\,dy$ :: 四個常數代表整個正方形，原區域只有一半。
- [x] $\int_0^1\int_0^{y}f\,dx\,dy$ :: 對。水平切片從 $x=0$ 走到 $x=y$，$y$ 從 $0$ 到 $1$。
:::

:::quiz 14.1 拆塊
什麼時候要把區域拆開？
- [ ] 區域有一部分在 $x$ 軸下方時 :: 面積看的是上減下，和軸的位置無關。
- [ ] 邊界是曲線時 :: 曲線邊界只要用同一個公式就不用拆，例題 5 就是。
- [x] 移動切片時，某一端碰到的邊界換成另一條 :: 對。公式一換，上下限就換，要在那個位置分段。
- [ ] 兩種次序的答案不同時 :: 同一個區域、連續函數，兩種次序答案一定相同。不同就是算錯。
:::

:::quiz 14.1 選次序
區域由 $x=y^2$ 和 $x=y+2$ 圍成。哪一種次序只要一個積分？
- [ ] $dy\,dx$ :: 鉛直切片在 $0\le x\le1$ 時，兩端都在拋物線上；$1\le x\le4$ 時，下端換成直線。要兩塊。
- [x] $dx\,dy$ :: 對。$-1\le y\le2$，每條水平切片都從 $x=y^2$ 走到 $x=y+2$。
- [ ] 兩種都只要一個 :: 只有水平切片的兩端不換邊界。
- [ ] 兩種都要兩個 :: 水平切片的左端一直在拋物線上，右端一直在直線上，不用拆。
:::

## 二重積分與體積 {#s142 14.2}

:::why
水庫的鉛直閘門受水壓。深度 $h$ 處的壓力是 $\rho gh$，越深越大，所以總力不能用「壓力乘面積」一次算完。做法是把閘門切成很多小塊，每塊幾乎是均勻壓力，力是 $p(x,y)\,\Delta A$，全部加起來再取極限：
$$F=\iint_Rp(x,y)\,dA$$
這就是二重積分。把 $p$ 畫成高度，它就是一塊立體的體積。單位面積的發熱量、薄板的面密度，都是同一種加總。
:::

:::video 14.2
:::

### 用柱體逼近體積

設 $f$ 在區域 $R$ 上連續而且 $f(x,y)\ge0$。要算曲面 $z=f(x,y)$ 和 $xy$ 平面之間、立在 $R$ 上方的體積。

1. 用長方形格線蓋住 $R$，只留下**完全落在 $R$ 裡**的長方形。這叫**內分割**（inner partition）$\Delta$。
2. 最長的對角線長度叫**範數**（norm），記作 $\lVert\Delta\rVert$。它變小，表示每一格都變小。
3. 第 $i$ 格的面積是 $\Delta A_i$，裡面任選一點 $(x_i,y_i)$，立一根高 $f(x_i,y_i)$ 的柱子，體積是 $f(x_i,y_i)\,\Delta A_i$。
4. 全部加起來，是**黎曼和**（Riemann sum）$\sum_{i=1}^nf(x_i,y_i)\,\Delta A_i$。

:::predict 用中心點取高度，$z=1-\frac12x^2-\frac12y^2$ 的柱體總和會比真正的體積大還是小？
偏大。這個曲面向下彎，像倒扣的碗。每一格的中心高度會比整格的平均高度高一點。下面算出來是 $0.672$，真正的體積是 $0.667$。
:::

:::widget double_int_riemann 把柱子切細
1. 例題 1 模式先看 $n=4$，也就是講義的 $16$ 根柱子。把 $n$ 拉大，看誤差怎麼縮小。
2. 換取樣點。取最靠近原點的角，柱子最高，總和偏大；取最遠的角，總和偏小。真正的體積夾在兩者中間。$n$ 變大，兩邊都靠向同一個數。
3. 換到例題 3。橢圓邊緣有放不下整格的空隙。$n$ 變大，空隙也會補滿。
:::

:::example ch14/14.2/1 用 16 根柱子估計體積
估計拋物面 $f(x,y)=1-\frac12x^2-\frac12y^2$ 與正方形 $0\le x\le1$、$0\le y\le1$ 之間立體的體積。用邊長 $\frac14$ 的正方形分割。

== 步驟
- 每邊 $1\div\frac14=4$ 格，共 $16$ 格，$\Delta A_i=\frac14\cdot\frac14=\frac1{16}$ :: 每格面積相同，可以最後再乘。
- 取中心點：$x_i,\ y_i\in\left\{\frac18,\frac38,\frac58,\frac78\right\}$ :: 第一格從 $0$ 到 $\frac14$，中點是 $\frac18$，之後每次加 $\frac14$。
- $V\approx\sum_{i=1}^{16}\left[1-\frac12x_i^2-\frac12y_i^2\right]\cdot\frac1{16}$ :: 柱體體積是高乘底面積。
- 四個 $x$ 值的平方和：$\frac{1+9+25+49}{64}=\frac{84}{64}$ :: $\frac18,\frac38,\frac58,\frac78$ 各自平方後通分。
- $\sum_{i=1}^{16}x_i^2=4\cdot\frac{84}{64}=\frac{21}4$ :: 每個 $x$ 值配四個 $y$ 值，所以出現四次。$\sum y_i^2$ 由對稱性也是 $\frac{21}4$。
- $\sum_{i=1}^{16}f(x_i,y_i)=16-\frac12\cdot\frac{21}4-\frac12\cdot\frac{21}4=\frac{43}4$ :: $16$ 個 $1$ 相加是 $16$。
- $V\approx\frac{43}4\cdot\frac1{16}=\frac{43}{64}\approx0.672$ :: 乘上底面積。

== 圖形
上面的互動停在 $n=4$、「取中心」，就是這一題。四個角的高度是 $f(0,0)=1$、$f(1,0)=f(0,1)=\frac12$、$f(1,1)=0$，所以柱子從原點往對角逐漸變矮。

== 驗算與錯法
**和真正的值比。** 例題 2 會算出 $V=\frac23\approx0.6667$。誤差是 $\frac{43}{64}-\frac23=\frac1{192}\approx0.0052$，不到 $1\%$。

**上下界。** 取最近的角總和是 $\frac{25}{32}\approx0.781$，取最遠的角是 $\frac{17}{32}\approx0.531$。$0.672$ 在中間。

**常見錯法。** 忘了乘 $\Delta A=\frac1{16}$，得到 $10.75$。整個立體裝得進邊長 $1$ 的方塊，體積不可能超過 $1$。
:::

### 二重積分的定義

格子越細越準，所以把體積定義成極限：
$$V=\lim_{\lVert\Delta\rVert\to0}\sum_{i=1}^nf(x_i,y_i)\,\Delta A_i$$
把這個極限記作 $L$。精確意思是：對每個 $\varepsilon\gt0$，都有一個 $\delta\gt0$，使得**所有** $\lVert\Delta\rVert\lt\delta$ 的分割、**不管每格取哪一點**，都有
$$\left|L-\sum_{i=1}^nf(x_i,y_i)\,\Delta A_i\right|\lt\varepsilon$$

:::definition 14.2（二重積分 Double integral）
設 $f$ 定義在 $xy$ 平面的封閉有界區域 $R$ 上。$f$ 在 $R$ 上的二重積分是
$$\iint_Rf(x,y)\,dA=\lim_{\lVert\Delta\rVert\to0}\sum_{i=1}^nf(x_i,y_i)\,\Delta A_i$$
前提是極限存在。極限存在時，說 $f$ 在 $R$ 上**可積分**（integrable）。
:::

定義本身不要求 $f$ 是正的，也不要求連續。那什麼時候保證極限存在？講義給的**充分條件**是兩項同時成立：

- $f$ 在 $R$ 上連續。
- $R$ 可以拆成有限多塊不重疊的鉛直單純或水平單純區域。

「不重疊」的意思是兩塊的交集面積為 $0$，共用一條邊沒有關係。「封閉有界」的意思見 13.8：包含自己的邊界，而且裝得進某個圓盤。上半平面封閉但無界，不能直接用這個定義。

有了二重積分，為了區別，原來的定積分有時稱為**單積分**（single integral）。

:::note 立體區域的體積
若 $f$ 在平面區域 $R$ 上可積分，而且對 $R$ 內所有 $(x,y)$ 都有 $f(x,y)\ge0$，則在 $R$ 上方、$f$ 的圖形下方的立體體積是
$$V=\iint_Rf(x,y)\,dA$$
:::

**$f\ge0$ 不能省。** $f$ 有負的部分時，積分得到的是「$xy$ 平面上方的體積減去下方的體積」。例如 $f=x$ 在 $-1\le x\le1$、$0\le y\le1$ 上，積分是 $0$，可是上下兩塊立體各有體積 $\frac12$。

:::theorem 14.1（二重積分的性質 Properties of double integrals）
設 $f$、$g$ 在封閉有界區域 $R$ 上連續，$c$ 是常數。

1. $\iint_Rcf\,dA=c\iint_Rf\,dA$
2. $\iint_R(f\pm g)\,dA=\iint_Rf\,dA\pm\iint_Rg\,dA$
3. 若 $f\ge0$，則 $\iint_Rf\,dA\ge0$
4. 若 $f\ge g$，則 $\iint_Rf\,dA\ge\iint_Rg\,dA$
5. 若 $R$ 是兩個不重疊的子區域 $R_1$、$R_2$ 的聯集，則 $\iint_Rf\,dA=\iint_{R_1}f\,dA+\iint_{R_2}f\,dA$
6. 若 $R=[a,b]\times[c,d]$ 且 $f(x,y)=g(x)h(y)$，$g$、$h$ 連續，則
$$\iint_Rf\,dA=\left(\int_a^bg(x)\,dx\right)\left(\int_c^dh(y)\,dy\right)$$
:::

性質 5 就是拆塊的依據。性質 4 可以用來估計答案：若 $m\le f\le M$，積分就在 $m$ 乘面積和 $M$ 乘面積之間。

:::warn 性質 6 的兩個條件都要成立
區域必須是**四邊平行座標軸的長方形**，函數必須能拆成**只含 $x$ 的乘以只含 $y$ 的**。

拿三角形 $0\le x\le1$、$0\le y\le x$ 上的 $f=xy$ 來試。正確算法是 $\int_0^1x\cdot\frac{x^2}2\,dx=\frac18$。如果硬拆成 $\int_0^1x\,dx\cdot\int_0^1y\,dy$，會得到 $\frac14$，那是整個正方形的值。
:::

### 切片法：為什麼可以一次積一個變數

用黎曼和的極限算太慢。換個看法：把立體切成薄片。

平面 $z=2-x-2y$ 和三個座標平面圍成一個四面體。固定 $x$，用平行 $yz$ 平面的刀切下去，截面是三角形，底是 $y=\frac{2-x}2$，高是 $z=2-x$，所以
$$A(x)=\frac12\cdot\frac{2-x}2\cdot(2-x)=\frac{(2-x)^2}4$$
7.2 說體積是截面積的積分：
$$V=\int_0^2\frac{(2-x)^2}4\,dx=\left[-\frac{(2-x)^3}{12}\right]_0^2=\frac8{12}=\frac23$$

截面積本身也可以用積分算。固定 $x$，把高度 $2-x-2y$ 對 $y$ 積分：
$$\begin{aligned}A(x)&=\int_0^{(2-x)/2}(2-x-2y)\,dy\\&=\left[(2-x)y-y^2\right]_0^{(2-x)/2}=\frac{(2-x)^2}4\end{aligned}$$
兩步合起來，就是逐次積分：
$$\iint_R(2-x-2y)\,dA=\int_0^2\underbrace{\int_0^{(2-x)/2}(2-x-2y)\,dy}_{A(x)}\,dx$$

可以想成兩次掃描。內層積分時，一條鉛直線掃出一片截面；外層積分時，這片截面掃出整個立體。

:::predict 改成固定 $y$ 來切，截面積公式會不同。算出的體積會一樣嗎？
一樣。固定 $y$ 時截面也是三角形，底和高都是 $2-2y$，$A(y)=2(1-y)^2$，$\int_0^12(1-y)^2\,dy=\frac23$。切法不同，立體是同一個。
:::

:::widget double_int_slice 拿刀切立體
左圖橘色是截面，深藍是已經掃過的部分。右圖是截面積函數，紅線高度是現在的截面積，藍色面積是已經掃過的體積。

1. 四面體：移動切面，再換成固定 $y$ 切。兩條曲線不同，曲線下的面積都是 $\frac23$。
2. 例題 4：固定 $x$ 切，$A(x)=xe^{-x^2}$，積得出來。固定 $y$ 切，$A(y)$ 寫不出公式。
3. 例題 5：立體夾在兩個曲面之間，截面是「上曲線減下曲線」圍出的弓形。
:::

:::theorem 14.2（富比尼定理 Fubini's Theorem）
設 $f$ 在平面區域 $R$ 上連續。

1. 若 $R$ 由 $a\le x\le b$、$g_1(x)\le y\le g_2(x)$ 定義，$g_1$、$g_2$ 在 $[a,b]$ 連續，則
$$\iint_Rf(x,y)\,dA=\int_a^b\int_{g_1(x)}^{g_2(x)}f(x,y)\,dy\,dx$$
2. 若 $R$ 由 $c\le y\le d$、$h_1(y)\le x\le h_2(y)$ 定義，$h_1$、$h_2$ 在 $[c,d]$ 連續，則
$$\iint_Rf(x,y)\,dA=\int_c^d\int_{h_1(y)}^{h_2(y)}f(x,y)\,dx\,dy$$
:::

逐條看條件：

- **$f$ 在封閉有界的 $R$ 上連續。** 這樣 $f$ 有界，切片加總不會出問題。條件少了，兩種次序可能算出不同的數，見下面的補充。
- **$R$ 是鉛直單純或水平單純。** 不是的話，先用性質 5 拆塊。
- **$R$ 兩種都是時，兩個式子的值相同。** 所以可以選好算的那一個。這就是交換次序的依據。

:::supp 條件不成立：兩種次序算出不同答案
看 $f(x,y)=\frac{x^2-y^2}{(x^2+y^2)^2}$，區域是正方形 $0\lt x\le1$、$0\lt y\le1$。先對 $y$ 積分，因為 $\frac{\partial}{\partial y}\frac y{x^2+y^2}=\frac{x^2-y^2}{(x^2+y^2)^2}$：
$$\int_0^1\left[\frac y{x^2+y^2}\right]_{y=0}^{y=1}dx=\int_0^1\frac{dx}{1+x^2}=\frac\pi4$$
$x$ 和 $y$ 對調時 $f$ 變號，所以先對 $x$ 積分會得到 $-\frac\pi4$。

原因是 $f$ 在原點附近沒有界，沿 $x$ 軸趨近 $+\infty$，沿 $y$ 軸趨近 $-\infty$。Fubini 定理的條件不成立，結論就沒有保證。課堂和考試中的題目大多連續，可以放心交換，但要知道憑的是什麼。
:::

:::strategy 選哪一種次序
1. **看區域**：哪個方向的切片不用拆塊，就優先選它。
2. **看被積函數**：出現 $e^{x^2}$、$e^{y^3}$、$\sin(x^2)$、$\frac{\sin x}x$ 這類積不出來的函數，就**先積另一個變數**。先積的那一步會產生一個因子，常常剛好讓外層可以代換。
3. 兩者衝突時，被積函數優先。拆塊只是麻煩，積不出來是做不下去。
:::

:::example ch14/14.2/2 化成逐次積分
計算 $\iint_R\left(1-\frac12x^2-\frac12y^2\right)dA$，$R$ 是 $0\le x\le1$、$0\le y\le1$。

== 步驟
- $\int_0^1\int_0^1\left(1-\frac12x^2-\frac12y^2\right)dy\,dx$ :: $f$ 是多項式，連續；$R$ 是正方形。Fubini 定理適用，兩種次序都行。
- $=\int_0^1\left[\left(1-\frac12x^2\right)y-\frac{y^3}6\right]_{y=0}^{y=1}dx$ :: 對 $y$ 積分，$1-\frac12x^2$ 當常數。
- $=\int_0^1\left(\frac56-\frac12x^2\right)dx$ :: $1-\frac16=\frac56$。
- $=\left[\frac56x-\frac{x^3}6\right]_0^1=\frac56-\frac16=\frac23$ :: 這就是例題 1 的真正體積。

== 圖形
內層算出 $A(x)=\frac56-\frac12x^2$。它是在位置 $x$ 用鉛直平面切下去的截面積：$x=0$ 時是 $\frac56$，$x=1$ 時縮小成 $\frac13$。

== 驗算與錯法
**用性質驗算。** 拆成三項：$\iint1\,dA=1$，$\iint\frac12x^2\,dA=\frac12\cdot\frac13\cdot1=\frac16$，$\iint\frac12y^2\,dA=\frac16$。合計 $1-\frac16-\frac16=\frac23$。第二、三項用了性質 6。

**常見錯法。** 把整個 $f$ 當成乘積來拆，寫成 $\int_0^1\left(1-\frac12x^2\right)dx\cdot\int_0^1\left(1-\frac12y^2\right)dy=\frac{25}{36}$。$f$ 是相加，不是相乘，性質 6 不能直接用在整個 $f$ 上。
:::

:::example ch14/14.2/3 拋物面下的體積 [fold]
求拋物面 $z=4-x^2-2y^2$ 與 $xy$ 平面圍成的立體體積。

== 步驟
**找底面區域**

- $z=0\Rightarrow x^2+2y^2=4$ :: 立體碰到 $xy$ 平面的地方就是 $R$ 的邊界，是一個橢圓。橢圓內部 $z\ge0$。
- $-\sqrt{\frac{4-x^2}2}\le y\le\sqrt{\frac{4-x^2}2}$ :: 解出 $y$。這是內層的上下限。
- $-2\le x\le2$ :: 根號裡要 $\ge0$，也就是橢圓的左右端點。

**內層積分**

- 令 $b=\sqrt{\frac{4-x^2}2}$，則 $4-x^2=2b^2$ :: 先換短的記號，免得一直抄根號。$x$ 固定時 $b$ 是常數。
- $V=\int_{-2}^2\int_{-b}^b(4-x^2-2y^2)\,dy\,dx$ :: Fubini 定理。
- $\int_{-b}^b(2b^2-2y^2)\,dy=2\left[2b^2y-\frac{2y^3}3\right]_0^b$ :: 被積函數是 $y$ 的偶函數，區間對稱，算一半乘 $2$。
- $=2\left(2b^3-\frac23b^3\right)=\frac83b^3$ :: 代入 $y=b$。
- $=\frac83\cdot\frac{(4-x^2)^{3/2}}{2\sqrt2}=\frac4{3\sqrt2}(4-x^2)^{3/2}$ :: $b^3=\left(\frac{4-x^2}2\right)^{3/2}$，而 $2^{3/2}=2\sqrt2$。

**外層積分**

- $V=\frac4{3\sqrt2}\int_{-2}^2(4-x^2)^{3/2}\,dx$ :: 出現 $\sqrt{a^2-x^2}$ 的次方，用三角代換（8.4）。
- $x=2\sin\theta,\quad dx=2\cos\theta\,d\theta$ :: $x=-2$ 對應 $\theta=-\frac\pi2$，$x=2$ 對應 $\theta=\frac\pi2$。
- $(4-x^2)^{3/2}\,dx=8\cos^3\theta\cdot2\cos\theta\,d\theta$ :: $4-x^2=4\cos^2\theta$。這個範圍裡 $\cos\theta\ge0$，所以 $(4\cos^2\theta)^{3/2}=8\cos^3\theta$。相乘是 $16\cos^4\theta\,d\theta$。
- $V=\frac4{3\sqrt2}\cdot16\cdot2\int_0^{\pi/2}\cos^4\theta\,d\theta$ :: $\cos^4\theta$ 是偶函數，取一半乘 $2$。
- $V=\frac{128}{3\sqrt2}\cdot\frac{3\pi}{16}=\frac{8\pi}{\sqrt2}=4\sqrt2\,\pi$ :: $\cos^4\theta$ 的積分見下一個分頁。約 $17.77$。

== $\cos^4\theta$ 的積分
用兩次半角公式 $\cos^2u=\frac{1+\cos2u}2$：
$$\cos^4\theta=\left(\frac{1+\cos2\theta}2\right)^2=\frac14\left(1+2\cos2\theta+\cos^22\theta\right)$$
$$=\frac14\left(1+2\cos2\theta+\frac{1+\cos4\theta}2\right)=\frac18\left(3+4\cos2\theta+\cos4\theta\right)$$
積分：
$$\int_0^{\pi/2}\cos^4\theta\,d\theta=\frac18\left[3\theta+2\sin2\theta+\frac14\sin4\theta\right]_0^{\pi/2}=\frac18\cdot\frac{3\pi}2=\frac{3\pi}{16}$$
兩個正弦項在 $0$ 和 $\frac\pi2$ 都是 $0$。這個值例題 5 還會用到。

== 圖形
<figure data-fig="ellipse" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 360 276" role="img" aria-label="底面是橢圓，不是圓" style="width:100%;max-width:400px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M300.0 138.0L299.7 132.1L298.8 126.2L297.4 120.4L295.4 114.6L292.8 109.0L289.6 103.5L286.0 98.2L281.8 93.0L277.1 88.1L271.9 83.5L266.3 79.1L260.3 74.9L253.9 71.1L247.1 67.7L240.0 64.5L232.6 61.7L225.0 59.3L217.1 57.3L209.0 55.7L200.8 54.4L192.5 53.6L184.2 53.2L175.8 53.2L167.5 53.6L159.2 54.4L151.0 55.7L142.9 57.3L135.0 59.3L127.4 61.7L120.0 64.5L112.9 67.7L106.1 71.1L99.7 74.9L93.7 79.1L88.1 83.5L82.9 88.1L78.2 93.0L74.0 98.2L70.4 103.5L67.2 109.0L64.6 114.6L62.6 120.4L61.2 126.2L60.3 132.1L60.0 138.0L60.3 143.9L61.2 149.8L62.6 155.6L64.6 161.4L67.2 167.0L70.4 172.5L74.0 177.8L78.2 183.0L82.9 187.9L88.1 192.5L93.7 196.9L99.7 201.1L106.1 204.9L112.9 208.3L120.0 211.5L127.4 214.3L135.0 216.7L142.9 218.7L151.0 220.3L159.2 221.6L167.5 222.4L175.8 222.8L184.2 222.8L192.5 222.4L200.8 221.6L209.0 220.3L217.1 218.7L225.0 216.7L232.6 214.3L240.0 211.5L247.1 208.3L253.9 204.9L260.3 201.1L266.3 196.9L271.9 192.5L277.1 187.9L281.8 183.0L286.0 177.8L289.6 172.5L292.8 167.0L295.4 161.4L297.4 155.6L298.8 149.8L299.7 143.9L300.0 138.0Z" fill="#dfe7f5"/><path d="M24.0 138.0H336.0M180.0 252.0V24.0" stroke="#77716a" fill="none"/><path d="M300.0 138.0L299.7 132.1L298.8 126.2L297.4 120.4L295.4 114.6L292.8 109.0L289.6 103.5L286.0 98.2L281.8 93.0L277.1 88.1L271.9 83.5L266.3 79.1L260.3 74.9L253.9 71.1L247.1 67.7L240.0 64.5L232.6 61.7L225.0 59.3L217.1 57.3L209.0 55.7L200.8 54.4L192.5 53.6L184.2 53.2L175.8 53.2L167.5 53.6L159.2 54.4L151.0 55.7L142.9 57.3L135.0 59.3L127.4 61.7L120.0 64.5L112.9 67.7L106.1 71.1L99.7 74.9L93.7 79.1L88.1 83.5L82.9 88.1L78.2 93.0L74.0 98.2L70.4 103.5L67.2 109.0L64.6 114.6L62.6 120.4L61.2 126.2L60.3 132.1L60.0 138.0L60.3 143.9L61.2 149.8L62.6 155.6L64.6 161.4L67.2 167.0L70.4 172.5L74.0 177.8L78.2 183.0L82.9 187.9L88.1 192.5L93.7 196.9L99.7 201.1L106.1 204.9L112.9 208.3L120.0 211.5L127.4 214.3L135.0 216.7L142.9 218.7L151.0 220.3L159.2 221.6L167.5 222.4L175.8 222.8L184.2 222.8L192.5 222.4L200.8 221.6L209.0 220.3L217.1 218.7L225.0 216.7L232.6 214.3L240.0 211.5L247.1 208.3L253.9 204.9L260.3 201.1L266.3 196.9L271.9 192.5L277.1 187.9L281.8 183.0L286.0 177.8L289.6 172.5L292.8 167.0L295.4 161.4L297.4 155.6L298.8 149.8L299.7 143.9L300.0 138.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M108.0 205.9L108.0 70.1" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="60" y="154" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−2</text><text x="300" y="154" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="174" y="57" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">√2</text><text x="226" y="50" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x² + 2y² = 4</text><text x="344" y="132" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="187" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">底面是橢圓，不是圓</div></div></div></figure>

立體的形狀在「拿刀切立體」互動裡選例題 3 可以看到。底面是橢圓，$y$ 方向比較窄。

== 驗算與錯法
**換方法驗算。** 改用水平面切。高度 $z$ 的截面是橢圓 $x^2+2y^2=4-z$，半軸是 $\sqrt{4-z}$ 和 $\sqrt{\frac{4-z}2}$，面積是 $\frac{\pi(4-z)}{\sqrt2}$。
$$V=\int_0^4\frac{\pi(4-z)}{\sqrt2}\,dz=\frac\pi{\sqrt2}\cdot8=4\sqrt2\,\pi$$

**常見錯法一。** 把底面當成 $-2\le x\le2$、$-\sqrt2\le y\le\sqrt2$ 的長方形。在角落 $z$ 是負的，會多減掉一些體積。

**常見錯法二。** 上下限代入時，$2y^2$ 積成 $\frac{y^3}3$，漏了係數 $2$。應該是 $\frac{2y^3}3$。
:::

:::example ch14/14.2/4 次序決定做不做得出來
求曲面 $f(x,y)=e^{-x^2}$ 與平面 $z=0$、$y=0$、$y=x$、$x=1$ 圍成的立體體積。

== 步驟
- 底面是頂點 $(0,0)$、$(1,0)$、$(1,1)$ 的三角形 :: $z=0$ 是底，其餘三個平面決定底面的三條邊。$e^{-x^2}\gt0$，所以體積就是二重積分。

**先試 $dx\,dy$**

- $\int_0^1\int_y^1e^{-x^2}\,dx\,dy$ :: 水平切片從 $x=y$ 走到 $x=1$。
- $e^{-x^2}$ 沒有初等反導函數 :: 第一步就卡住。不是技巧不夠，是真的寫不出公式。

**改用 $dy\,dx$**

- $V=\int_0^1\int_0^xe^{-x^2}\,dy\,dx$ :: 鉛直切片從 $y=0$ 走到 $y=x$，$x$ 從 $0$ 到 $1$。
- $=\int_0^1e^{-x^2}\left[y\right]_0^xdx=\int_0^1xe^{-x^2}\,dx$ :: 對 $y$ 來說 $e^{-x^2}$ 是常數。內層多出一個因子 $x$，正好是需要的。
- $u=-x^2,\quad du=-2x\,dx$ :: $x=0$ 時 $u=0$，$x=1$ 時 $u=-1$。
- $=-\frac12\int_0^{-1}e^u\,du=-\frac12\left(e^{-1}-1\right)$ :: 代換。
- $V=\frac12\left(1-\frac1e\right)\approx0.316$ :: 整理。

== 圖形
<figure data-fig="ex4v" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 283" role="img" aria-label="先 y：0 到 x" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M49.2 233.8L217.2 233.8L217.2 66.0Z" fill="#dfe7f5"/><path d="M24.0 233.8H276.0M49.2 259.0V24.0" stroke="#77716a" fill="none"/><path d="M49.2 233.8L217.2 233.8L217.2 66.0L49.2 233.8" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M166.8 233.8L166.8 116.3" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="217" y="250" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="43" y="70" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="117" y="139" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="225" y="150" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x = 1</text><text x="284" y="228" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="56" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">先 y：0 到 x</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 283" role="img" aria-label="先 x：y 到 1" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M49.2 233.8L217.2 233.8L217.2 66.0Z" fill="#dfe7f5"/><path d="M24.0 233.8H276.0M49.2 259.0V24.0" stroke="#77716a" fill="none"/><path d="M49.2 233.8L217.2 233.8L217.2 66.0L49.2 233.8" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M116.4 166.7L217.2 166.7" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="217" y="250" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="43" y="70" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="117" y="139" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="225" y="150" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x = 1</text><text x="284" y="228" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="56" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">先 x：y 到 1</div></div></div></figure>

兩張圖是同一個三角形。左邊切片的長度是 $x$，剛好補上缺少的因子。

== 驗算與錯法
**上下界。** 底面積是 $\frac12$，在底面上 $e^{-1}\le e^{-x^2}\le1$。由性質 4，$0.184\le V\le0.5$，$0.316$ 在範圍內。

**級數驗算。** $xe^{-x^2}=x-x^3+\frac{x^5}2-\frac{x^7}6+\cdots$，逐項積分：$\frac12-\frac14+\frac1{12}-\frac1{48}+\frac1{240}\approx0.3167$，和 $0.3161$ 接近。

**常見錯法。** 寫 $\int e^{-x^2}\,dx=\frac{e^{-x^2}}{-2x}$。對右邊微分就會發現多出一項，因為 $\frac1{-2x}$ 不是常數。
:::

:::example ch14/14.2/5 兩個曲面之間的體積 [fold]
求上方是拋物面 $z=1-x^2-y^2$、下方是平面 $z=1-y$ 的立體體積。

== 步驟
**找底面區域**

- $1-x^2-y^2=1-y\Rightarrow x^2+y^2=y$ :: 兩個曲面相交的地方就是立體的邊緣。把它投影到 $xy$ 平面，得到 $R$ 的邊界。
- $x^2+\left(y-\frac12\right)^2=\frac14$ :: 配方，是圓心 $\left(0,\frac12\right)$、半徑 $\frac12$ 的圓。
- $0\le y\le1,\quad-\sqrt{y-y^2}\le x\le\sqrt{y-y^2}$ :: 用水平切片，由 $x^2=y-y^2$ 解出 $x$。

**高度差**

- $(1-x^2-y^2)-(1-y)=y-y^2-x^2$ :: 上減下。圓內 $x^2\lt y-y^2$，所以是正的，拋物面確實在上方。
- $V=\int_0^1\int_{-\sqrt{y-y^2}}^{\sqrt{y-y^2}}(y-y^2-x^2)\,dx\,dy$ :: 兩個體積相減，合成一個積分。

**內層**

- 令 $c=\sqrt{y-y^2}$：$\int_{-c}^c(c^2-x^2)\,dx=2\left(c^3-\frac{c^3}3\right)=\frac43c^3$ :: $y$ 固定時 $c$ 是常數，被積函數是 $x$ 的偶函數。
- $V=\frac43\int_0^1(y-y^2)^{3/2}\,dy$ :: 把 $c$ 換回來。

**外層**

- $y-y^2=\frac14\left[1-(2y-1)^2\right]$ :: 配方。展開檢查：$\frac14(1-4y^2+4y-1)=y-y^2$。
- $(y-y^2)^{3/2}=\frac18\left[1-(2y-1)^2\right]^{3/2}$ :: $\left(\frac14\right)^{3/2}=\frac18$。
- $2y-1=\sin\theta,\quad dy=\frac{\cos\theta}2\,d\theta$ :: $y=0$ 對應 $\theta=-\frac\pi2$，$y=1$ 對應 $\theta=\frac\pi2$。
- $V=\frac43\cdot\frac18\int_{-\pi/2}^{\pi/2}\cos^3\theta\cdot\frac{\cos\theta}2\,d\theta$ :: $\left[1-\sin^2\theta\right]^{3/2}=\cos^3\theta$。
- $=\frac1{12}\int_{-\pi/2}^{\pi/2}\cos^4\theta\,d\theta$ :: 常數相乘：$\frac43\cdot\frac18\cdot\frac12=\frac1{12}$。
- $=\frac16\int_0^{\pi/2}\cos^4\theta\,d\theta=\frac16\cdot\frac{3\pi}{16}=\frac\pi{32}$ :: 偶函數取一半乘 $2$，再用例題 3 的結果。約 $0.098$。

== 圖形
<figure data-fig="ex5" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 261" role="img" aria-label="底面是圓：0 ≤ y ≤ 1" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M228.8 134.4L228.6 128.9L228.0 123.5L227.0 118.0L225.7 112.7L224.0 107.5L221.9 102.4L219.5 97.4L216.8 92.6L213.7 88.1L210.3 83.7L206.6 79.6L202.7 75.8L198.5 72.3L194.0 69.0L189.4 66.1L184.5 63.5L179.5 61.3L174.3 59.4L169.1 57.9L163.7 56.8L158.2 56.0L152.7 55.6L147.3 55.6L141.8 56.0L136.3 56.8L130.9 57.9L125.7 59.4L120.5 61.3L115.5 63.5L110.6 66.1L106.0 69.0L101.5 72.3L97.3 75.8L93.4 79.6L89.7 83.7L86.3 88.1L83.2 92.6L80.5 97.4L78.1 102.4L76.0 107.5L74.3 112.7L73.0 118.0L72.0 123.5L71.4 128.9L71.2 134.4L71.4 139.9L72.0 145.4L73.0 150.8L74.3 156.2L76.0 161.4L78.1 166.5L80.5 171.5L83.2 176.2L86.3 180.8L89.7 185.2L93.4 189.2L97.3 193.1L101.5 196.6L106.0 199.8L110.6 202.8L115.5 205.3L120.5 207.6L125.7 209.5L130.9 211.0L136.3 212.1L141.8 212.9L147.3 213.3L152.7 213.3L158.2 212.9L163.7 212.1L169.1 211.0L174.3 209.5L179.5 207.6L184.5 205.3L189.4 202.8L194.0 199.8L198.5 196.6L202.7 193.1L206.6 189.2L210.3 185.2L213.7 180.8L216.8 176.2L219.5 171.5L221.9 166.5L224.0 161.4L225.7 156.2L227.0 150.8L228.0 145.4L228.6 139.9L228.8 134.4Z" fill="#dfe7f5"/><path d="M24.0 213.3H276.0M150.0 237.0V24.0" stroke="#77716a" fill="none"/><path d="M228.8 134.4L228.6 128.9L228.0 123.5L227.0 118.0L225.7 112.7L224.0 107.5L221.9 102.4L219.5 97.4L216.8 92.6L213.7 88.1L210.3 83.7L206.6 79.6L202.7 75.8L198.5 72.3L194.0 69.0L189.4 66.1L184.5 63.5L179.5 61.3L174.3 59.4L169.1 57.9L163.7 56.8L158.2 56.0L152.7 55.6L147.3 55.6L141.8 56.0L136.3 56.8L130.9 57.9L125.7 59.4L120.5 61.3L115.5 63.5L110.6 66.1L106.0 69.0L101.5 72.3L97.3 75.8L93.4 79.6L89.7 83.7L86.3 88.1L83.2 92.6L80.5 97.4L78.1 102.4L76.0 107.5L74.3 112.7L73.0 118.0L72.0 123.5L71.4 128.9L71.2 134.4L71.4 139.9L72.0 145.4L73.0 150.8L74.3 156.2L76.0 161.4L78.1 166.5L80.5 171.5L83.2 176.2L86.3 180.8L89.7 185.2L93.4 189.2L97.3 193.1L101.5 196.6L106.0 199.8L110.6 202.8L115.5 205.3L120.5 207.6L125.7 209.5L130.9 211.0L136.3 212.1L141.8 212.9L147.3 213.3L152.7 213.3L158.2 212.9L163.7 212.1L169.1 211.0L174.3 209.5L179.5 207.6L184.5 205.3L189.4 202.8L194.0 199.8L198.5 196.6L202.7 193.1L206.6 189.2L210.3 185.2L213.7 180.8L216.8 176.2L219.5 171.5L221.9 166.5L224.0 161.4L225.7 156.2L227.0 150.8L228.0 145.4L228.6 139.9L228.8 134.4" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M87.0 87.1L213.0 87.1" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="71" y="229" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−1/2</text><text x="229" y="229" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1/2</text><text x="144" y="60" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="211" y="192" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x² + y² = y</text><text x="284" y="207" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="157" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">底面是圓：0 ≤ y ≤ 1</div></div></div></figure>

立體像一片斜放的凸透鏡。在「拿刀切立體」互動裡選例題 5 可以轉著看。

在圓心 $\left(0,\frac12\right)$，上面是 $\frac34$，下面是 $\frac12$，厚度 $\frac14$，是最厚的地方。

== 驗算與錯法
**用極座標驗算（14.3）。** 圓 $x^2+y^2=y$ 是 $r=\sin\theta$，$0\le\theta\le\pi$：
$$\begin{aligned}V&=\int_0^\pi\int_0^{\sin\theta}(r\sin\theta-r^2)\,r\,dr\,d\theta\\&=\int_0^\pi\left(\frac{\sin^4\theta}3-\frac{\sin^4\theta}4\right)d\theta\\&=\frac1{12}\cdot\frac{3\pi}8\\&=\frac\pi{32}\end{aligned}$$

**常見錯法一。** 用拋物面和 $xy$ 平面的交線 $x^2+y^2=1$ 當區域。$z=0$ 不是這個立體的底，區域要由兩個曲面的交線決定。

**常見錯法二。** 沒有檢查誰在上面。若寫成平面減拋物面，會得到 $-\frac\pi{32}$。
:::

### 函數的平均值

單變數函數在 $[a,b]$ 上的平均值是 $\frac1{b-a}\int_a^bf(x)\,dx$，也就是總量除以長度。兩變數時改成除以面積。

:::definition 14.3（函數在區域上的平均值 Average value）
若 $f$ 在平面區域 $R$ 上可積分，$A$ 是 $R$ 的面積，則 $f$ 在 $R$ 上的平均值是
$$\frac1A\iint_Rf(x,y)\,dA$$
:::

$f\ge0$ 時的意思是：把曲面底下的立體壓平成底面同樣是 $R$ 的直柱，體積不變，柱高就是平均值。板子的平均溫度就是這樣定義的。

:::example ee14/14.2/6 求平均值 [fold]
求 $f(x,y)=\frac12xy$ 在頂點 $(0,0)$、$(4,0)$、$(4,3)$、$(0,3)$ 的長方形 $R$ 上的平均值。

== 步驟
- $A=4\cdot3=12$ :: 長方形面積。
- $\frac1A\iint_Rf\,dA=\frac1{12}\int_0^4\int_0^3\frac12xy\,dy\,dx$ :: 定義 14.3，$0\le x\le4$，$0\le y\le3$。
- $=\frac1{12}\int_0^4\left[\frac14xy^2\right]_0^3dx=\frac1{12}\int_0^4\frac94x\,dx$ :: 對 $y$ 積分，$x$ 當常數。
- $=\frac1{12}\cdot\frac94\cdot\left[\frac{x^2}2\right]_0^4=\frac3{16}\cdot8=\frac32$ :: $\frac9{48}=\frac3{16}$。

== 圖形
$f$ 在原點是 $0$，在角落 $(4,3)$ 是 $6$，沿兩條座標軸都是 $0$。平均值 $1.5$ 比最大值的一半小，因為高的地方只集中在一個角落。

== 驗算與錯法
**用性質 6 驗算。** 長方形，而且 $\frac12xy$ 是乘積：$\frac12\int_0^4x\,dx\cdot\int_0^3y\,dy=\frac12\cdot8\cdot\frac92=18$，$\frac{18}{12}=\frac32$。

**常見錯法。** 忘了除以面積，回答 $18$。平均值不能超過最大值 $6$，$18$ 一定不對。
:::

### 對稱性：什麼時候可以直接寫 0

:::widget double_int_symmetry 兩側會不會抵消
藍色是 $f\gt0$，紅色是 $f\lt0$。$P'$ 是 $P$ 對折線的鏡像。

1. 圓環、$f=y$、沿 $x$ 軸對折：$f(P')=-f(P)$，一正一負抵消，積分是 $0$。
2. 區域換成「上半圓環」。鏡像點跑到區域外面，不能抵消，積分不是 $0$。
3. $f=x^2+y$：整體不能抵消，但拆成兩項之後，$y$ 那一項是 $0$，只剩 $x^2$ 要算。
:::

:::key 用對稱性寫 0，兩個條件缺一不可
前提是 $f$ 在 $R$ 上可積，例如連續。

1. **區域對稱**：$R$ 對 $x$ 軸對稱，也就是 $(x,y)$ 在 $R$ 裡，$(x,-y)$ 也在。
2. **函數是奇的**：$f(x,-y)=-f(x,y)$。

兩個都成立，$\iint_Rf\,dA=0$。若改成 $f(x,-y)=f(x,y)$（偶的），則可以只算上半部再乘 $2$。對 $y$ 軸也一樣，把 $x$ 換成 $-x$ 檢查。
:::

只有區域對稱不夠。圓盤很對稱，但 $\iint x^2\,dA$ 不是 $0$，因為 $x^2$ 兩側相等，是加倍不是抵消。

:::warn 14.2 最常見的錯
- 性質 6 用在三角形或圓上，或用在不能拆成乘積的函數上。
- 遇到積不出來的內層還硬積。先想到換次序。
- 兩曲面之間的體積，區域用錯。要讓兩個 $z$ 相等來找邊界。
- 區域不對稱，或函數不是奇的，卻直接寫 $0$。
:::

:::quiz 14.2 黎曼和
關於二重積分的定義，哪一個說法正確？
- [ ] 每一格一定要取中心點 :: 中心點只是方便。定義要求不管取哪一點，極限都相同。
- [x] 所有格子的對角線都要趨近 $0$ :: 對。這就是 $\lVert\Delta\rVert\to0$。
- [ ] 只要格子數 $n\to\infty$ 就夠 :: 可以把左半邊切得很細，右半邊留一大格。$n$ 很大，誤差卻不會消失。
- [ ] $f$ 必須是正的 :: 體積公式才需要 $f\ge0$，二重積分的定義不需要。
:::

:::quiz 14.2 性質 6
下列哪一個可以寫成兩個單積分相乘？
- [ ] $\iint_R(x+y)\,dA$，$R=[0,1]\times[0,2]$ :: $x+y$ 不是「只含 $x$」乘「只含 $y$」。可以拆成兩個積分相加。
- [ ] $\iint_Rxy\,dA$，$R$ 是單位圓盤的第一象限部分 :: 函數可以拆，但區域不是長方形。
- [x] $\iint_Re^{x-y}\,dA$，$R=[0,1]\times[0,2]$ :: 對。$e^{x-y}=e^x\cdot e^{-y}$，區域是長方形，兩個條件都成立。
- [ ] $\iint_R\sin(xy)\,dA$，$R=[0,1]\times[0,2]$ :: $\sin(xy)$ 拆不成兩個單變數函數的乘積。
:::

:::quiz 14.2 選次序
計算 $\int_0^1\int_y^1\sin(x^2)\,dx\,dy$，第一步應該做什麼？
- [x] 換成 $\int_0^1\int_0^x\sin(x^2)\,dy\,dx$ :: 對。先積 $y$ 得到 $x\sin(x^2)$，再令 $u=x^2$，答案是 $\frac{1-\cos1}2$。
- [ ] 直接積，$\int\sin(x^2)\,dx=-\frac{\cos(x^2)}{2x}$ :: 對右邊微分得不回 $\sin(x^2)$。這個函數沒有初等反導函數。
- [ ] 換成 $\int_y^1\int_0^1\sin(x^2)\,dy\,dx$ :: 外層下限有變數 $y$，不是合法的逐次積分。
- [ ] 換成 $\int_0^1\int_x^1\sin(x^2)\,dy\,dx$ :: 原區域是 $y\le x$，切片應該從 $0$ 到 $x$。
:::

:::quiz 14.2 兩曲面之間
立體夾在 $z=8-x^2-y^2$ 和 $z=x^2+y^2$ 之間，底面區域 $R$ 是什麼？
- [ ] $x^2+y^2\le8$ :: 這是上方拋物面和 $xy$ 平面的交線，但立體的底不是 $xy$ 平面。
- [ ] $x^2+y^2\le2$ :: $8-x^2-y^2=x^2+y^2$ 給出 $x^2+y^2=4$，不是 $2$。半徑才是 $2$。
- [ ] $x^2+y^2\le16$ :: 移項時應該除以 $2$，不是乘以 $2$。
- [x] $x^2+y^2\le4$ :: 對。讓兩個 $z$ 相等，$2(x^2+y^2)=8$。
:::

:::quiz 14.2 對稱性
$R$ 是圓盤 $x^2+y^2\le9$。下列哪個積分**不是** $0$？
- [ ] $\iint_Rx^3\,dA$ :: $x$ 換成 $-x$ 會變號，$R$ 對 $y$ 軸對稱，所以是 $0$。
- [ ] $\iint_Rxy^2\,dA$ :: $x$ 換成 $-x$ 變號，所以是 $0$。
- [x] $\iint_Rx^2y^2\,dA$ :: 對。兩個方向都是偶的，而且處處 $\ge0$，不會抵消。
- [ ] $\iint_Ry\cos x\,dA$ :: $y$ 換成 $-y$ 變號，所以是 $0$。
:::

:::quiz 14.2 平均值
$f$ 在面積 $5$ 的區域上平均值是 $4$。$\iint_Rf\,dA$ 是多少？
- [ ] $\frac45$ :: 平均值是積分除以面積，所以積分要乘回去，不是再除一次。
- [ ] $4$ :: 只有面積是 $1$ 時，積分才等於平均值。
- [ ] $9$ :: 平均值和面積是相乘，不是相加。
- [x] $20$ :: 對。$4\times5=20$。
:::

## 極座標換變數 {#s143 14.3}

:::why
碟式煞車的來令片壓在圓盤上，接觸區是一段圓環。設壓力 $p$ 均勻，摩擦係數是 $\mu$。面積 $dA$ 的小塊提供摩擦力 $\mu p\,dA$，離轉軸 $r$，所以力矩是 $\mu pr\,dA$。總煞車力矩是
$$T=\iint_R\mu pr\,dA$$
圓環用 $x$、$y$ 描述，上下限全是根號，還要拆塊。用極座標，它只是「$r$ 從內徑到外徑、$\theta$ 從起始角到終止角」，四個常數。條件是要知道極座標裡的 $dA$ 是什麼。
:::

:::video 14.3
:::

### 用極座標描述區域

換算公式（10.4）：
$$x=r\cos\theta,\quad y=r\sin\theta,\quad r^2=x^2+y^2,\quad\tan\theta=\frac yx$$

描述區域的方法和 14.1 一樣是切片，只是切片換成**從原點射出的射線**。固定一個角度 $\theta$，看射線從哪個 $r$ 進入區域，從哪個 $r$ 離開。然後讓射線轉動，看 $\theta$ 從哪裡到哪裡。

:::example ch14/14.3/1 描述三個區域
用極座標描述每個區域：(a) 第一象限、半徑 $2$ 的四分之一圓；(b) 半徑 $1$ 和 $3$ 的同心圓之間；(c) 心臟線（cardioid）$r=3+3\sin\theta$ 圍成的區域。

<figure data-fig="pol1" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 300" role="img" aria-label="(a) 四分之一圓，半徑 2" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M57.6 242.4L225.6 242.4L225.6 240.2L225.5 238.0L225.5 235.8L225.4 233.6L225.2 231.4L225.1 229.2L224.9 227.0L224.7 224.8L224.4 222.7L224.2 220.5L223.9 218.3L223.5 216.1L223.2 213.9L222.8 211.8L222.4 209.6L221.9 207.5L221.5 205.3L221.0 203.2L220.4 201.0L219.9 198.9L219.3 196.8L218.7 194.7L218.0 192.6L217.4 190.5L216.7 188.4L216.0 186.3L215.2 184.3L214.4 182.2L213.6 180.1L212.8 178.1L212.0 176.1L211.1 174.1L210.2 172.1L209.2 170.1L208.3 168.1L207.3 166.1L206.3 164.2L205.2 162.2L204.2 160.3L203.1 158.4L202.0 156.5L200.8 154.6L199.7 152.8L198.5 150.9L197.3 149.1L196.1 147.2L194.8 145.4L193.5 143.7L192.2 141.9L190.9 140.1L189.5 138.4L188.2 136.7L186.8 135.0L185.3 133.3L183.9 131.6L182.4 130.0L181.0 128.4L179.5 126.8L177.9 125.2L176.4 123.6L174.8 122.1L173.2 120.5L171.6 119.0L170.0 117.6L168.4 116.1L166.7 114.7L165.0 113.2L163.3 111.8L161.6 110.5L159.9 109.1L158.1 107.8L156.3 106.5L154.6 105.2L152.8 103.9L150.9 102.7L149.1 101.5L147.2 100.3L145.4 99.2L143.5 98.0L141.6 96.9L139.7 95.8L137.8 94.8L135.8 93.7L133.9 92.7L131.9 91.7L129.9 90.8L127.9 89.8L125.9 88.9L123.9 88.0L121.9 87.2L119.9 86.4L117.8 85.6L115.7 84.8L113.7 84.0L111.6 83.3L109.5 82.6L107.4 82.0L105.3 81.3L103.2 80.7L101.1 80.1L99.0 79.6L96.8 79.0L94.7 78.5L92.5 78.1L90.4 77.6L88.2 77.2L86.1 76.8L83.9 76.5L81.7 76.1L79.5 75.8L77.3 75.6L75.2 75.3L73.0 75.1L70.8 74.9L68.6 74.8L66.4 74.6L64.2 74.5L62.0 74.5L59.8 74.4L57.6 74.4Z" fill="#dfe7f5"/><path d="M24.0 242.4H276.0M57.6 276.0V24.0" stroke="#77716a" fill="none"/><path d="M57.6 242.4L225.6 242.4L225.6 240.2L225.5 238.0L225.5 235.8L225.4 233.6L225.2 231.4L225.1 229.2L224.9 227.0L224.7 224.8L224.4 222.7L224.2 220.5L223.9 218.3L223.5 216.1L223.2 213.9L222.8 211.8L222.4 209.6L221.9 207.5L221.5 205.3L221.0 203.2L220.4 201.0L219.9 198.9L219.3 196.8L218.7 194.7L218.0 192.6L217.4 190.5L216.7 188.4L216.0 186.3L215.2 184.3L214.4 182.2L213.6 180.1L212.8 178.1L212.0 176.1L211.1 174.1L210.2 172.1L209.2 170.1L208.3 168.1L207.3 166.1L206.3 164.2L205.2 162.2L204.2 160.3L203.1 158.4L202.0 156.5L200.8 154.6L199.7 152.8L198.5 150.9L197.3 149.1L196.1 147.2L194.8 145.4L193.5 143.7L192.2 141.9L190.9 140.1L189.5 138.4L188.2 136.7L186.8 135.0L185.3 133.3L183.9 131.6L182.4 130.0L181.0 128.4L179.5 126.8L177.9 125.2L176.4 123.6L174.8 122.1L173.2 120.5L171.6 119.0L170.0 117.6L168.4 116.1L166.7 114.7L165.0 113.2L163.3 111.8L161.6 110.5L159.9 109.1L158.1 107.8L156.3 106.5L154.6 105.2L152.8 103.9L150.9 102.7L149.1 101.5L147.2 100.3L145.4 99.2L143.5 98.0L141.6 96.9L139.7 95.8L137.8 94.8L135.8 93.7L133.9 92.7L131.9 91.7L129.9 90.8L127.9 89.8L125.9 88.9L123.9 88.0L121.9 87.2L119.9 86.4L117.8 85.6L115.7 84.8L113.7 84.0L111.6 83.3L109.5 82.6L107.4 82.0L105.3 81.3L103.2 80.7L101.1 80.1L99.0 79.6L96.8 79.0L94.7 78.5L92.5 78.1L90.4 77.6L88.2 77.2L86.1 76.8L83.9 76.5L81.7 76.1L79.5 75.8L77.3 75.6L75.2 75.3L73.0 75.1L70.8 74.9L68.6 74.8L66.4 74.6L64.2 74.5L62.0 74.5L59.8 74.4L57.6 74.4L57.6 242.4" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M57.6 242.4L174.6 121.9" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="226" y="258" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="52" y="78" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="284" y="236" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="65" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">(a) 四分之一圓，半徑 2</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 300" role="img" aria-label="(b) 半徑 1 和 3 之間" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M249.5 150.0L249.3 144.8L248.9 139.6L248.2 134.4L247.3 129.3L246.1 124.3L244.6 119.3L242.9 114.4L240.9 109.5L238.6 104.8L236.1 100.3L233.4 95.8L230.5 91.5L227.3 87.4L223.9 83.4L220.3 79.7L216.6 76.1L212.6 72.7L208.5 69.5L204.2 66.6L199.7 63.9L195.2 61.4L190.5 59.1L185.6 57.1L180.7 55.4L175.7 53.9L170.7 52.7L165.6 51.8L160.4 51.1L155.2 50.7L150.0 50.5L144.8 50.7L139.6 51.1L134.4 51.8L129.3 52.7L124.3 53.9L119.3 55.4L114.4 57.1L109.5 59.1L104.8 61.4L100.3 63.9L95.8 66.6L91.5 69.5L87.4 72.7L83.4 76.1L79.7 79.7L76.1 83.4L72.7 87.4L69.5 91.5L66.6 95.8L63.9 100.3L61.4 104.8L59.1 109.5L57.1 114.4L55.4 119.3L53.9 124.3L52.7 129.3L51.8 134.4L51.1 139.6L50.7 144.8L50.5 150.0L50.7 155.2L51.1 160.4L51.8 165.6L52.7 170.7L53.9 175.7L55.4 180.7L57.1 185.6L59.1 190.5L61.4 195.2L63.9 199.7L66.6 204.2L69.5 208.5L72.7 212.6L76.1 216.6L79.7 220.3L83.4 223.9L87.4 227.3L91.5 230.5L95.8 233.4L100.3 236.1L104.8 238.6L109.5 240.9L114.4 242.9L119.3 244.6L124.3 246.1L129.3 247.3L134.4 248.2L139.6 248.9L144.8 249.3L150.0 249.5L155.2 249.3L160.4 248.9L165.6 248.2L170.7 247.3L175.7 246.1L180.7 244.6L185.6 242.9L190.5 240.9L195.2 238.6L199.7 236.1L204.2 233.4L208.5 230.5L212.6 227.3L216.6 223.9L220.3 220.3L223.9 216.6L227.3 212.6L230.5 208.5L233.4 204.2L236.1 199.7L238.6 195.2L240.9 190.5L242.9 185.6L244.6 180.7L246.1 175.7L247.3 170.7L248.2 165.6L248.9 160.4L249.3 155.2L249.5 150.0L183.2 150.0L183.1 151.7L183.0 153.5L182.7 155.2L182.4 156.9L182.0 158.6L181.5 160.2L181.0 161.9L180.3 163.5L179.5 165.1L178.7 166.6L177.8 168.1L176.8 169.5L175.8 170.9L174.6 172.2L173.4 173.4L172.2 174.6L170.9 175.8L169.5 176.8L168.1 177.8L166.6 178.7L165.1 179.5L163.5 180.3L161.9 181.0L160.2 181.5L158.6 182.0L156.9 182.4L155.2 182.7L153.5 183.0L151.7 183.1L150.0 183.2L148.3 183.1L146.5 183.0L144.8 182.7L143.1 182.4L141.4 182.0L139.8 181.5L138.1 181.0L136.5 180.3L134.9 179.5L133.4 178.7L131.9 177.8L130.5 176.8L129.1 175.8L127.8 174.6L126.6 173.4L125.4 172.2L124.2 170.9L123.2 169.5L122.2 168.1L121.3 166.6L120.5 165.1L119.7 163.5L119.0 161.9L118.5 160.2L118.0 158.6L117.6 156.9L117.3 155.2L117.0 153.5L116.9 151.7L116.8 150.0L116.9 148.3L117.0 146.5L117.3 144.8L117.6 143.1L118.0 141.4L118.5 139.8L119.0 138.1L119.7 136.5L120.5 134.9L121.3 133.4L122.2 131.9L123.2 130.5L124.2 129.1L125.4 127.8L126.6 126.6L127.8 125.4L129.1 124.2L130.5 123.2L131.9 122.2L133.4 121.3L134.9 120.5L136.5 119.7L138.1 119.0L139.8 118.5L141.4 118.0L143.1 117.6L144.8 117.3L146.5 117.0L148.3 116.9L150.0 116.8L151.7 116.9L153.5 117.0L155.2 117.3L156.9 117.6L158.6 118.0L160.2 118.5L161.9 119.0L163.5 119.7L165.1 120.5L166.6 121.3L168.1 122.2L169.5 123.2L170.9 124.2L172.2 125.4L173.4 126.6L174.6 127.8L175.8 129.1L176.8 130.5L177.8 131.9L178.7 133.4L179.5 134.9L180.3 136.5L181.0 138.1L181.5 139.8L182.0 141.4L182.4 143.1L182.7 144.8L183.0 146.5L183.1 148.3L183.2 150.0Z" fill="#dfe7f5"/><path d="M24.0 150.0H276.0M150.0 276.0V24.0" stroke="#77716a" fill="none"/><path d="M249.5 150.0L249.3 144.8L248.9 139.6L248.2 134.4L247.3 129.3L246.1 124.3L244.6 119.3L242.9 114.4L240.9 109.5L238.6 104.8L236.1 100.3L233.4 95.8L230.5 91.5L227.3 87.4L223.9 83.4L220.3 79.7L216.6 76.1L212.6 72.7L208.5 69.5L204.2 66.6L199.7 63.9L195.2 61.4L190.5 59.1L185.6 57.1L180.7 55.4L175.7 53.9L170.7 52.7L165.6 51.8L160.4 51.1L155.2 50.7L150.0 50.5L144.8 50.7L139.6 51.1L134.4 51.8L129.3 52.7L124.3 53.9L119.3 55.4L114.4 57.1L109.5 59.1L104.8 61.4L100.3 63.9L95.8 66.6L91.5 69.5L87.4 72.7L83.4 76.1L79.7 79.7L76.1 83.4L72.7 87.4L69.5 91.5L66.6 95.8L63.9 100.3L61.4 104.8L59.1 109.5L57.1 114.4L55.4 119.3L53.9 124.3L52.7 129.3L51.8 134.4L51.1 139.6L50.7 144.8L50.5 150.0L50.7 155.2L51.1 160.4L51.8 165.6L52.7 170.7L53.9 175.7L55.4 180.7L57.1 185.6L59.1 190.5L61.4 195.2L63.9 199.7L66.6 204.2L69.5 208.5L72.7 212.6L76.1 216.6L79.7 220.3L83.4 223.9L87.4 227.3L91.5 230.5L95.8 233.4L100.3 236.1L104.8 238.6L109.5 240.9L114.4 242.9L119.3 244.6L124.3 246.1L129.3 247.3L134.4 248.2L139.6 248.9L144.8 249.3L150.0 249.5L155.2 249.3L160.4 248.9L165.6 248.2L170.7 247.3L175.7 246.1L180.7 244.6L185.6 242.9L190.5 240.9L195.2 238.6L199.7 236.1L204.2 233.4L208.5 230.5L212.6 227.3L216.6 223.9L220.3 220.3L223.9 216.6L227.3 212.6L230.5 208.5L233.4 204.2L236.1 199.7L238.6 195.2L240.9 190.5L242.9 185.6L244.6 180.7L246.1 175.7L247.3 170.7L248.2 165.6L248.9 160.4L249.3 155.2L249.5 150.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M183.2 150.0L183.1 148.3L183.0 146.5L182.7 144.8L182.4 143.1L182.0 141.4L181.5 139.8L181.0 138.1L180.3 136.5L179.5 134.9L178.7 133.4L177.8 131.9L176.8 130.5L175.8 129.1L174.6 127.8L173.4 126.6L172.2 125.4L170.9 124.2L169.5 123.2L168.1 122.2L166.6 121.3L165.1 120.5L163.5 119.7L161.9 119.0L160.2 118.5L158.6 118.0L156.9 117.6L155.2 117.3L153.5 117.0L151.7 116.9L150.0 116.8L148.3 116.9L146.5 117.0L144.8 117.3L143.1 117.6L141.4 118.0L139.8 118.5L138.1 119.0L136.5 119.7L134.9 120.5L133.4 121.3L131.9 122.2L130.5 123.2L129.1 124.2L127.8 125.4L126.6 126.6L125.4 127.8L124.2 129.1L123.2 130.5L122.2 131.9L121.3 133.4L120.5 134.9L119.7 136.5L119.0 138.1L118.5 139.8L118.0 141.4L117.6 143.1L117.3 144.8L117.0 146.5L116.9 148.3L116.8 150.0L116.9 151.7L117.0 153.5L117.3 155.2L117.6 156.9L118.0 158.6L118.5 160.2L119.0 161.9L119.7 163.5L120.5 165.1L121.3 166.6L122.2 168.1L123.2 169.5L124.2 170.9L125.4 172.2L126.6 173.4L127.8 174.6L129.1 175.8L130.5 176.8L131.9 177.8L133.4 178.7L134.9 179.5L136.5 180.3L138.1 181.0L139.8 181.5L141.4 182.0L143.1 182.4L144.8 182.7L146.5 183.0L148.3 183.1L150.0 183.2L151.7 183.1L153.5 183.0L155.2 182.7L156.9 182.4L158.6 182.0L160.2 181.5L161.9 181.0L163.5 180.3L165.1 179.5L166.6 178.7L168.1 177.8L169.5 176.8L170.9 175.8L172.2 174.6L173.4 173.4L174.6 172.2L175.8 170.9L176.8 169.5L177.8 168.1L178.7 166.6L179.5 165.1L180.3 163.5L181.0 161.9L181.5 160.2L182.0 158.6L182.4 156.9L182.7 155.2L183.0 153.5L183.1 151.7L183.2 150.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M173.1 126.2L219.3 78.6" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="183" y="166" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="249" y="166" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="284" y="144" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="157" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">(b) 半徑 1 和 3 之間</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 289" role="img" aria-label="(c) 心臟線 r = 3 + 3 sin θ" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M232.2 215.7L236.4 211.2L240.3 206.2L243.9 200.8L247.1 195.1L249.9 188.9L252.3 182.5L254.2 175.7L255.6 168.7L256.5 161.5L256.7 154.1L256.5 146.6L255.6 139.0L254.1 131.5L251.9 123.9L249.2 116.5L245.8 109.3L241.9 102.2L237.4 95.5L232.3 89.0L226.7 82.9L220.5 77.3L214.0 72.1L206.9 67.4L199.5 63.3L191.8 59.7L183.8 56.7L175.6 54.4L167.1 52.7L158.6 51.7L150.0 51.4L141.4 51.7L132.9 52.7L124.4 54.4L116.2 56.7L108.2 59.7L100.5 63.3L93.1 67.4L86.0 72.1L79.5 77.3L73.3 82.9L67.7 89.0L62.6 95.5L58.1 102.2L54.2 109.3L50.8 116.5L48.1 123.9L45.9 131.5L44.4 139.0L43.5 146.6L43.3 154.1L43.5 161.5L44.4 168.7L45.8 175.7L47.7 182.5L50.1 188.9L52.9 195.1L56.1 200.8L59.7 206.2L63.6 211.2L67.8 215.7L72.2 219.8L76.8 223.4L81.5 226.5L86.3 229.2L91.2 231.5L96.0 233.2L100.8 234.6L105.5 235.5L110.0 236.1L114.4 236.2L118.6 236.1L122.6 235.6L126.3 234.9L129.8 233.9L133.0 232.7L135.9 231.4L138.5 229.9L140.8 228.4L142.8 226.8L144.5 225.2L145.9 223.7L147.1 222.2L148.0 220.8L148.8 219.5L149.3 218.4L149.6 217.5L149.8 216.7L150.0 216.2L150.0 215.8L150.0 215.7L150.0 215.8L150.0 216.2L150.2 216.7L150.4 217.5L150.7 218.4L151.2 219.5L152.0 220.8L152.9 222.2L154.1 223.7L155.5 225.2L157.2 226.8L159.2 228.4L161.5 229.9L164.1 231.4L167.0 232.7L170.2 233.9L173.7 234.9L177.4 235.6L181.4 236.1L185.6 236.2L190.0 236.1L194.5 235.5L199.2 234.6L204.0 233.2L208.8 231.5L213.7 229.2L218.5 226.5L223.2 223.4L227.8 219.8L232.2 215.7Z" fill="#dfe7f5"/><path d="M24.0 215.7H276.0M150.0 265.0V24.0" stroke="#77716a" fill="none"/><path d="M232.2 215.7L236.4 211.2L240.3 206.2L243.9 200.8L247.1 195.1L249.9 188.9L252.3 182.5L254.2 175.7L255.6 168.7L256.5 161.5L256.7 154.1L256.5 146.6L255.6 139.0L254.1 131.5L251.9 123.9L249.2 116.5L245.8 109.3L241.9 102.2L237.4 95.5L232.3 89.0L226.7 82.9L220.5 77.3L214.0 72.1L206.9 67.4L199.5 63.3L191.8 59.7L183.8 56.7L175.6 54.4L167.1 52.7L158.6 51.7L150.0 51.4L141.4 51.7L132.9 52.7L124.4 54.4L116.2 56.7L108.2 59.7L100.5 63.3L93.1 67.4L86.0 72.1L79.5 77.3L73.3 82.9L67.7 89.0L62.6 95.5L58.1 102.2L54.2 109.3L50.8 116.5L48.1 123.9L45.9 131.5L44.4 139.0L43.5 146.6L43.3 154.1L43.5 161.5L44.4 168.7L45.8 175.7L47.7 182.5L50.1 188.9L52.9 195.1L56.1 200.8L59.7 206.2L63.6 211.2L67.8 215.7L72.2 219.8L76.8 223.4L81.5 226.5L86.3 229.2L91.2 231.5L96.0 233.2L100.8 234.6L105.5 235.5L110.0 236.1L114.4 236.2L118.6 236.1L122.6 235.6L126.3 234.9L129.8 233.9L133.0 232.7L135.9 231.4L138.5 229.9L140.8 228.4L142.8 226.8L144.5 225.2L145.9 223.7L147.1 222.2L148.0 220.8L148.8 219.5L149.3 218.4L149.6 217.5L149.8 216.7L150.0 216.2L150.0 215.8L150.0 215.7L150.0 215.8L150.0 216.2L150.2 216.7L150.4 217.5L150.7 218.4L151.2 219.5L152.0 220.8L152.9 222.2L154.1 223.7L155.5 225.2L157.2 226.8L159.2 228.4L161.5 229.9L164.1 231.4L167.0 232.7L170.2 233.9L173.7 234.9L177.4 235.6L181.4 236.1L185.6 236.2L190.0 236.1L194.5 235.5L199.2 234.6L204.0 233.2L208.8 231.5L213.7 229.2L218.5 226.5L223.2 223.4L227.8 219.8L232.2 215.7" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M150.0 215.7L248.3 114.5" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="68" y="232" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−3</text><text x="232" y="232" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="144" y="55" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">6</text><text x="284" y="210" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="157" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">(c) 心臟線 r = 3 + 3 sin θ</div></div></div></figure>

== 步驟
**(a) 四分之一圓**

- 射線從原點出發，到圓周 $r=2$ :: 圓盤包含原點，所以 $r$ 從 $0$ 開始。
- 射線從正 $x$ 軸轉到正 $y$ 軸 :: 第一象限，$\theta$ 從 $0$ 到 $\frac\pi2$。
- $R=\left\{(r,\theta):0\le r\le2,\ 0\le\theta\le\frac\pi2\right\}$ :: 合起來。

**(b) 圓環**

- 射線在 $r=1$ 進入，在 $r=3$ 離開 :: 中間挖空，$r$ 不能從 $0$ 開始。
- 射線要轉一整圈 :: $\theta$ 從 $0$ 到 $2\pi$。
- $R=\left\{(r,\theta):1\le r\le3,\ 0\le\theta\le2\pi\right\}$ :: 合起來。

**(c) 心臟線**

- 由圖：最高點在 $(0,6)$，與 $x$ 軸交於 $(\pm3,0)$，尖點在原點 :: 用這三個條件確認方程式 $r=3+3\sin\theta$。$\theta=\frac\pi2$ 時 $r=6$，$\theta=0,\pi$ 時 $r=3$，$\theta=\frac{3\pi}2$ 時 $r=0$。
- 射線從原點出發，到曲線 $r=3+3\sin\theta$ :: 外邊界隨 $\theta$ 改變，所以 $r$ 的上限是 $\theta$ 的函數。
- $R=\left\{(r,\theta):0\le r\le3+3\sin\theta,\ 0\le\theta\le2\pi\right\}$ :: $3+3\sin\theta\ge0$ 永遠成立，轉一圈剛好描一次。

== 和直角座標比較
圓環用直角座標寫，鉛直切片在 $-1\lt x\lt1$ 會被中間的洞切成上下兩段，總共要拆成四塊，而且每個上下限都有根號。極座標只要一塊，四個上下限都是常數。

== 驗算與錯法
**代點驗算。** 取 $(0,2)$，也就是 $r=2$、$\theta=\frac\pi2$。它在 (a) 的邊界上、在 (b) 裡面（$1\le2\le3$）、在 (c) 裡面（$2\le6$），和圖一致。

**常見錯法一。** (b) 寫成 $0\le r\le3$。那是整個圓盤，洞也算進去了。

**常見錯法二。** (c) 寫成 $0\le r\le6$，把最大值當成上限。那是半徑 $6$ 的圓盤。射線每個方向的終點不同，上限必須跟著 $\theta$ 變。
:::

### 為什麼多一個 $r$

直角座標的格子是長方形，$\Delta A=\Delta x\,\Delta y$。極座標的格子由兩條射線和兩段圓弧圍成，叫**極座標扇形塊**（polar sector）：
$$\{(r,\theta):r_1\le r\le r_2,\ \theta_1\le\theta\le\theta_2\}$$
例題 1 的 (a) 和 (b) 就是兩個大的扇形塊。

:::predict 兩個扇形塊的 $\Delta r$、$\Delta\theta$ 一樣，一塊離原點 $1$，一塊離原點 $3$。面積一樣嗎？
不一樣，遠的比較大。弧長是半徑乘角度，離原點 $3$ 的那一塊，弧長大約是三倍，所以面積也大約是三倍。$\Delta r\,\Delta\theta$ 看不出這件事，因為 $\Delta\theta$ 是角度，不是長度。
:::

:::widget double_int_sector 同樣的 Δr 和 Δθ，面積不一樣
1. 只拉內半徑 $r_1$。右邊的長方形大小不變，左邊的小塊越來越寬。
2. 看「放大倍率」。它正好等於平均半徑 $\bar r=\frac{r_1+r_2}2$，不是近似。
3. 把 $\Delta r$、$\Delta\theta$ 縮小，內弧和外弧差不多長，小塊接近邊長 $\Delta r$ 和 $r\Delta\theta$ 的長方形。
:::

算出精確面積。整個圓環 $r_1\le r\le r_2$ 的面積是 $\pi r_2^2-\pi r_1^2$，扇形塊佔全圈的 $\frac{\Delta\theta}{2\pi}$：
$$\begin{aligned}\Delta A&=\frac{\Delta\theta}{2\pi}\left(\pi r_2^2-\pi r_1^2\right)\\&=\frac{r_2+r_1}2(r_2-r_1)\,\Delta\theta=\bar r\,\Delta r\,\Delta\theta\end{aligned}$$
第二個等號用了 $r_2^2-r_1^2=(r_2+r_1)(r_2-r_1)$。

用射線和圓弧在 $R$ 上畫格子，只留**完全在 $R$ 裡面**的扇形塊，這叫極座標的內分割。分割的範數 $\lVert\Delta\rVert$ 是這些扇形塊裡最長的對角線。在每一塊取中間的點，黎曼和是
$$\sum_{i=1}^nf(r_i\cos\theta_i,r_i\sin\theta_i)\,r_i\,\Delta r_i\,\Delta\theta_i$$
這可以看成 $r\theta$ 平面上的黎曼和，函數是 $f(r\cos\theta,r\sin\theta)\cdot r$，格子是普通的長方形 $\Delta r_i\,\Delta\theta_i$。令 $\lVert\Delta\rVert\to0$，每一塊都縮小，留下的扇形塊填滿 $R$，極限就是換變數公式。

:::theorem 14.3（極座標換變數 Change of variables to polar form）
設平面區域 $R$ 由所有滿足 $0\le g_1(\theta)\le r\le g_2(\theta)$、$\alpha\le\theta\le\beta$ 的點 $(x,y)=(r\cos\theta,r\sin\theta)$ 組成，其中 $0\le\beta-\alpha\le2\pi$。若 $g_1$、$g_2$ 在 $[\alpha,\beta]$ 連續，$f$ 在 $R$ 連續，則
$$\iint_Rf(x,y)\,dA=\int_\alpha^\beta\int_{g_1(\theta)}^{g_2(\theta)}f(r\cos\theta,r\sin\theta)\,r\,dr\,d\theta$$
:::

講義把兩個條件標成紅字，因為它們最常被忽略：

- **$g_1(\theta)\ge0$。** $r$ 是到原點的距離時，$dA=r\,dr\,d\theta$ 才是正的面積。$r$ 變負，點會畫到反方向，$r\,dr\,d\theta$ 也會變號。
- **$\beta-\alpha\le2\pi$。** 轉超過一圈，區域會重複計算。

兩個條件都是為了讓區域**剛好掃過一次**。例題 4 會看到不注意的後果。

區域也有兩種基本類型：

<figure data-fig="simple" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 293" role="img" aria-label="r 單純：沿射線從 g₁(θ) 到 g₂(θ)" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M223.8 181.8L222.8 180.7L221.7 179.7L220.7 178.7L219.6 177.7L218.5 176.7L217.5 175.7L216.4 174.8L215.3 173.8L214.2 172.9L213.1 171.9L212.0 171.0L210.9 170.1L209.8 169.2L208.7 168.3L207.6 167.4L206.4 166.5L205.3 165.7L204.2 164.8L203.1 164.0L202.0 163.2L200.9 162.3L199.8 161.5L198.7 160.7L197.6 159.9L196.5 159.1L195.5 158.3L194.4 157.5L193.3 156.7L192.2 156.0L191.2 155.2L190.1 154.4L189.1 153.7L188.0 152.9L187.0 152.2L185.9 151.4L184.9 150.7L183.9 149.9L182.9 149.2L181.9 148.4L180.9 147.7L179.9 147.0L178.9 146.2L178.0 145.5L177.0 144.7L176.0 144.0L175.1 143.2L174.2 142.5L173.2 141.7L172.3 141.0L171.4 140.2L170.5 139.5L169.6 138.7L168.7 137.9L167.8 137.2L167.0 136.4L166.1 135.6L165.3 134.8L164.4 134.0L163.6 133.2L162.7 132.4L161.9 131.6L161.1 130.8L160.3 130.0L159.5 129.1L158.7 128.3L157.9 127.5L157.1 126.6L156.3 125.7L155.6 124.9L154.8 124.0L154.0 123.1L153.3 122.2L152.5 121.3L151.7 120.4L151.0 119.5L150.2 118.5L149.5 117.6L148.8 116.6L148.0 115.7L147.3 114.7L146.5 113.8L145.8 112.8L145.1 111.8L144.3 110.8L143.6 109.8L142.8 108.8L142.1 107.8L141.3 106.7L140.6 105.7L139.8 104.7L139.1 103.6L138.3 102.5L137.6 101.5L136.8 100.4L136.0 99.3L135.2 98.3L134.5 97.2L133.7 96.1L132.9 95.0L132.1 93.9L131.3 92.8L130.4 91.7L129.6 90.6L128.8 89.5L127.9 88.4L127.1 87.3L126.2 86.2L125.4 85.1L124.5 84.0L123.6 82.8L122.7 81.7L121.8 80.6L120.9 79.5L119.9 78.4L119.0 77.3L118.0 76.2L117.1 75.1L116.1 74.1L115.1 73.0L114.1 71.9L70.1 185.2L70.7 185.0L71.3 184.9L71.8 184.7L72.4 184.6L73.0 184.4L73.6 184.3L74.2 184.1L74.8 184.0L75.4 183.8L76.0 183.7L76.6 183.6L77.2 183.4L77.8 183.3L78.5 183.2L79.1 183.1L79.7 183.0L80.3 182.9L81.0 182.7L81.6 182.7L82.3 182.6L82.9 182.5L83.6 182.4L84.2 182.3L84.9 182.3L85.5 182.2L86.2 182.1L86.9 182.1L87.5 182.1L88.2 182.0L88.9 182.0L89.5 182.0L90.2 182.0L90.9 182.0L91.6 182.0L92.2 182.0L92.9 182.0L93.6 182.0L94.3 182.1L95.0 182.1L95.6 182.2L96.3 182.3L97.0 182.3L97.7 182.4L98.3 182.5L99.0 182.6L99.7 182.7L100.4 182.8L101.0 183.0L101.7 183.1L102.4 183.3L103.0 183.4L103.7 183.6L104.3 183.8L105.0 184.0L105.6 184.2L106.3 184.4L106.9 184.6L107.6 184.8L108.2 185.1L108.8 185.3L109.5 185.6L110.1 185.8L110.7 186.1L111.3 186.4L111.9 186.7L112.5 187.0L113.1 187.3L113.7 187.7L114.3 188.0L114.8 188.4L115.4 188.7L115.9 189.1L116.5 189.5L117.0 189.9L117.6 190.3L118.1 190.7L118.6 191.1L119.1 191.5L119.6 191.9L120.1 192.4L120.6 192.8L121.1 193.3L121.5 193.8L122.0 194.3L122.4 194.7L122.9 195.2L123.3 195.7L123.7 196.3L124.1 196.8L124.5 197.3L124.9 197.8L125.3 198.4L125.6 198.9L126.0 199.5L126.3 200.0L126.6 200.6L127.0 201.2L127.3 201.8L127.6 202.4L127.8 203.0L128.1 203.6L128.4 204.2L128.6 204.8L128.8 205.4L129.1 206.0L129.3 206.6L129.5 207.3L129.7 207.9L129.8 208.5L130.0 209.2L130.2 209.8L130.3 210.5L130.4 211.1L130.5 211.8L130.6 212.4L130.7 213.1L130.8 213.8L130.9 214.4L130.9 215.1L131.0 215.7Z" fill="#dfe7f5"/><path d="M24.0 246.7H276.0M46.2 269.0V24.0" stroke="#77716a" fill="none"/><path d="M223.8 181.8L222.8 180.7L221.7 179.7L220.7 178.7L219.6 177.7L218.5 176.7L217.5 175.7L216.4 174.8L215.3 173.8L214.2 172.9L213.1 171.9L212.0 171.0L210.9 170.1L209.8 169.2L208.7 168.3L207.6 167.4L206.4 166.5L205.3 165.7L204.2 164.8L203.1 164.0L202.0 163.2L200.9 162.3L199.8 161.5L198.7 160.7L197.6 159.9L196.5 159.1L195.5 158.3L194.4 157.5L193.3 156.7L192.2 156.0L191.2 155.2L190.1 154.4L189.1 153.7L188.0 152.9L187.0 152.2L185.9 151.4L184.9 150.7L183.9 149.9L182.9 149.2L181.9 148.4L180.9 147.7L179.9 147.0L178.9 146.2L178.0 145.5L177.0 144.7L176.0 144.0L175.1 143.2L174.2 142.5L173.2 141.7L172.3 141.0L171.4 140.2L170.5 139.5L169.6 138.7L168.7 137.9L167.8 137.2L167.0 136.4L166.1 135.6L165.3 134.8L164.4 134.0L163.6 133.2L162.7 132.4L161.9 131.6L161.1 130.8L160.3 130.0L159.5 129.1L158.7 128.3L157.9 127.5L157.1 126.6L156.3 125.7L155.6 124.9L154.8 124.0L154.0 123.1L153.3 122.2L152.5 121.3L151.7 120.4L151.0 119.5L150.2 118.5L149.5 117.6L148.8 116.6L148.0 115.7L147.3 114.7L146.5 113.8L145.8 112.8L145.1 111.8L144.3 110.8L143.6 109.8L142.8 108.8L142.1 107.8L141.3 106.7L140.6 105.7L139.8 104.7L139.1 103.6L138.3 102.5L137.6 101.5L136.8 100.4L136.0 99.3L135.2 98.3L134.5 97.2L133.7 96.1L132.9 95.0L132.1 93.9L131.3 92.8L130.4 91.7L129.6 90.6L128.8 89.5L127.9 88.4L127.1 87.3L126.2 86.2L125.4 85.1L124.5 84.0L123.6 82.8L122.7 81.7L121.8 80.6L120.9 79.5L119.9 78.4L119.0 77.3L118.0 76.2L117.1 75.1L116.1 74.1L115.1 73.0L114.1 71.9L70.1 185.2L70.7 185.0L71.3 184.9L71.8 184.7L72.4 184.6L73.0 184.4L73.6 184.3L74.2 184.1L74.8 184.0L75.4 183.8L76.0 183.7L76.6 183.6L77.2 183.4L77.8 183.3L78.5 183.2L79.1 183.1L79.7 183.0L80.3 182.9L81.0 182.7L81.6 182.7L82.3 182.6L82.9 182.5L83.6 182.4L84.2 182.3L84.9 182.3L85.5 182.2L86.2 182.1L86.9 182.1L87.5 182.1L88.2 182.0L88.9 182.0L89.5 182.0L90.2 182.0L90.9 182.0L91.6 182.0L92.2 182.0L92.9 182.0L93.6 182.0L94.3 182.1L95.0 182.1L95.6 182.2L96.3 182.3L97.0 182.3L97.7 182.4L98.3 182.5L99.0 182.6L99.7 182.7L100.4 182.8L101.0 183.0L101.7 183.1L102.4 183.3L103.0 183.4L103.7 183.6L104.3 183.8L105.0 184.0L105.6 184.2L106.3 184.4L106.9 184.6L107.6 184.8L108.2 185.1L108.8 185.3L109.5 185.6L110.1 185.8L110.7 186.1L111.3 186.4L111.9 186.7L112.5 187.0L113.1 187.3L113.7 187.7L114.3 188.0L114.8 188.4L115.4 188.7L115.9 189.1L116.5 189.5L117.0 189.9L117.6 190.3L118.1 190.7L118.6 191.1L119.1 191.5L119.6 191.9L120.1 192.4L120.6 192.8L121.1 193.3L121.5 193.8L122.0 194.3L122.4 194.7L122.9 195.2L123.3 195.7L123.7 196.3L124.1 196.8L124.5 197.3L124.9 197.8L125.3 198.4L125.6 198.9L126.0 199.5L126.3 200.0L126.6 200.6L127.0 201.2L127.3 201.8L127.6 202.4L127.8 203.0L128.1 203.6L128.4 204.2L128.6 204.8L128.8 205.4L129.1 206.0L129.3 206.6L129.5 207.3L129.7 207.9L129.8 208.5L130.0 209.2L130.2 209.8L130.3 210.5L130.4 211.1L130.5 211.8L130.6 212.4L130.7 213.1L130.8 213.8L130.9 214.4L130.9 215.1L131.0 215.7L223.8 181.8" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M46.2 246.7L70.1 185.2" stroke="#77716a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M46.2 246.7L131.0 215.7" stroke="#77716a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M111.0 186.3L165.7 135.2" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="220" y="202" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = α</text><text x="117" y="60" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = β</text><text x="284" y="241" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="53" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r 單純：沿射線從 g₁(θ) 到 g₂(θ)</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 293" role="img" aria-label="θ 單純：沿圓弧從 h₁(r) 到 h₂(r)" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M120.2 242.3L122.1 242.8L124.0 243.2L125.8 243.5L127.7 243.8L129.6 244.0L131.4 244.1L133.3 244.1L135.1 244.0L137.0 243.8L138.8 243.5L140.7 243.0L142.5 242.5L144.3 241.8L146.1 241.0L147.9 240.1L149.7 239.0L151.5 237.9L153.2 236.6L155.0 235.2L156.7 233.8L158.3 232.3L160.0 230.7L161.6 229.0L163.2 227.3L164.8 225.6L166.4 223.9L167.9 222.2L169.5 220.5L171.0 218.9L172.6 217.3L174.1 215.7L175.7 214.3L177.2 212.9L178.8 211.7L180.4 210.6L182.1 209.6L183.8 208.8L185.5 208.1L187.3 207.6L189.2 207.3L191.0 207.2L193.0 207.2L194.9 207.4L196.9 207.8L199.0 208.3L201.1 209.1L203.2 210.0L205.4 211.1L207.5 212.3L209.7 213.6L211.9 215.1L214.1 216.7L216.2 218.4L218.4 220.1L220.5 222.0L222.6 223.8L224.7 225.6L226.8 227.5L228.8 229.3L230.9 231.0L230.9 231.0L230.5 227.3L230.1 223.5L229.6 219.8L229.0 216.1L228.3 212.4L227.6 208.7L226.8 205.0L225.9 201.3L224.9 197.7L223.9 194.1L222.8 190.5L221.6 186.9L220.4 183.4L219.1 179.8L217.7 176.3L216.2 172.9L214.7 169.4L213.1 166.0L211.4 162.6L209.7 159.3L207.9 156.0L206.0 152.7L204.1 149.5L202.1 146.3L200.0 143.2L197.9 140.1L195.7 137.0L193.4 134.0L191.1 131.0L188.7 128.1L186.3 125.2L183.8 122.4L181.3 119.6L178.7 116.9L176.0 114.3L173.3 111.6L170.5 109.1L167.7 106.6L164.9 104.2L162.0 101.8L159.0 99.5L156.0 97.2L152.9 95.0L149.8 92.9L146.7 90.8L143.5 88.8L140.3 86.8L137.1 84.9L133.8 83.1L130.4 81.4L127.1 79.7L123.7 78.1L120.2 76.6L116.8 75.1L113.3 73.7L109.8 72.4L106.2 71.1L102.7 69.9L99.1 68.8L95.4 67.8L95.4 67.8L93.1 69.1L90.9 70.4L88.7 71.8L86.7 73.2L84.8 74.7L83.0 76.2L81.4 77.7L79.8 79.3L78.5 80.9L77.2 82.6L76.1 84.3L75.1 86.0L74.3 87.7L73.6 89.5L73.1 91.3L72.7 93.1L72.4 94.9L72.3 96.8L72.2 98.7L72.3 100.6L72.5 102.5L72.8 104.4L73.1 106.4L73.6 108.4L74.1 110.4L74.7 112.4L75.4 114.4L76.1 116.5L76.8 118.6L77.6 120.7L78.3 122.8L79.1 124.9L79.9 127.0L80.7 129.2L81.4 131.3L82.1 133.5L82.8 135.7L83.5 137.9L84.1 140.0L84.6 142.2L85.1 144.4L85.5 146.5L85.8 148.6L86.1 150.8L86.3 152.9L86.4 154.9L86.4 157.0L86.4 159.0L86.2 161.0L86.0 162.9L85.7 164.8L85.3 166.7L84.9 168.6L84.4 170.4L83.8 172.1L83.1 173.9L82.3 175.6L81.5 177.3L80.7 178.9L79.8 180.5L79.8 180.5L80.9 181.1L82.0 181.7L83.2 182.4L84.3 183.0L85.4 183.7L86.5 184.4L87.5 185.1L88.6 185.8L89.6 186.5L90.7 187.3L91.7 188.1L92.7 188.9L93.7 189.7L94.7 190.5L95.7 191.4L96.6 192.3L97.5 193.2L98.5 194.1L99.4 195.0L100.3 195.9L101.1 196.8L102.0 197.8L102.8 198.8L103.7 199.8L104.5 200.8L105.2 201.8L106.0 202.8L106.8 203.9L107.5 204.9L108.2 206.0L108.9 207.1L109.6 208.2L110.3 209.3L110.9 210.4L111.5 211.6L112.1 212.7L112.7 213.9L113.3 215.0L113.8 216.2L114.3 217.4L114.8 218.6L115.3 219.8L115.7 221.0L116.2 222.2L116.6 223.4L117.0 224.6L117.4 225.9L117.7 227.1L118.0 228.3L118.4 229.6L118.6 230.8L118.9 232.1L119.1 233.4L119.4 234.6L119.6 235.9L119.7 237.2L119.9 238.5L120.0 239.8L120.1 241.0L120.2 242.3Z" fill="#dfe7f5"/><path d="M24.0 246.7H276.0M46.2 269.0V24.0" stroke="#77716a" fill="none"/><path d="M120.2 242.3L122.1 242.8L124.0 243.2L125.8 243.5L127.7 243.8L129.6 244.0L131.4 244.1L133.3 244.1L135.1 244.0L137.0 243.8L138.8 243.5L140.7 243.0L142.5 242.5L144.3 241.8L146.1 241.0L147.9 240.1L149.7 239.0L151.5 237.9L153.2 236.6L155.0 235.2L156.7 233.8L158.3 232.3L160.0 230.7L161.6 229.0L163.2 227.3L164.8 225.6L166.4 223.9L167.9 222.2L169.5 220.5L171.0 218.9L172.6 217.3L174.1 215.7L175.7 214.3L177.2 212.9L178.8 211.7L180.4 210.6L182.1 209.6L183.8 208.8L185.5 208.1L187.3 207.6L189.2 207.3L191.0 207.2L193.0 207.2L194.9 207.4L196.9 207.8L199.0 208.3L201.1 209.1L203.2 210.0L205.4 211.1L207.5 212.3L209.7 213.6L211.9 215.1L214.1 216.7L216.2 218.4L218.4 220.1L220.5 222.0L222.6 223.8L224.7 225.6L226.8 227.5L228.8 229.3L230.9 231.0L230.9 231.0L230.5 227.3L230.1 223.5L229.6 219.8L229.0 216.1L228.3 212.4L227.6 208.7L226.8 205.0L225.9 201.3L224.9 197.7L223.9 194.1L222.8 190.5L221.6 186.9L220.4 183.4L219.1 179.8L217.7 176.3L216.2 172.9L214.7 169.4L213.1 166.0L211.4 162.6L209.7 159.3L207.9 156.0L206.0 152.7L204.1 149.5L202.1 146.3L200.0 143.2L197.9 140.1L195.7 137.0L193.4 134.0L191.1 131.0L188.7 128.1L186.3 125.2L183.8 122.4L181.3 119.6L178.7 116.9L176.0 114.3L173.3 111.6L170.5 109.1L167.7 106.6L164.9 104.2L162.0 101.8L159.0 99.5L156.0 97.2L152.9 95.0L149.8 92.9L146.7 90.8L143.5 88.8L140.3 86.8L137.1 84.9L133.8 83.1L130.4 81.4L127.1 79.7L123.7 78.1L120.2 76.6L116.8 75.1L113.3 73.7L109.8 72.4L106.2 71.1L102.7 69.9L99.1 68.8L95.4 67.8L95.4 67.8L93.1 69.1L90.9 70.4L88.7 71.8L86.7 73.2L84.8 74.7L83.0 76.2L81.4 77.7L79.8 79.3L78.5 80.9L77.2 82.6L76.1 84.3L75.1 86.0L74.3 87.7L73.6 89.5L73.1 91.3L72.7 93.1L72.4 94.9L72.3 96.8L72.2 98.7L72.3 100.6L72.5 102.5L72.8 104.4L73.1 106.4L73.6 108.4L74.1 110.4L74.7 112.4L75.4 114.4L76.1 116.5L76.8 118.6L77.6 120.7L78.3 122.8L79.1 124.9L79.9 127.0L80.7 129.2L81.4 131.3L82.1 133.5L82.8 135.7L83.5 137.9L84.1 140.0L84.6 142.2L85.1 144.4L85.5 146.5L85.8 148.6L86.1 150.8L86.3 152.9L86.4 154.9L86.4 157.0L86.4 159.0L86.2 161.0L86.0 162.9L85.7 164.8L85.3 166.7L84.9 168.6L84.4 170.4L83.8 172.1L83.1 173.9L82.3 175.6L81.5 177.3L80.7 178.9L79.8 180.5L79.8 180.5L80.9 181.1L82.0 181.7L83.2 182.4L84.3 183.0L85.4 183.7L86.5 184.4L87.5 185.1L88.6 185.8L89.6 186.5L90.7 187.3L91.7 188.1L92.7 188.9L93.7 189.7L94.7 190.5L95.7 191.4L96.6 192.3L97.5 193.2L98.5 194.1L99.4 195.0L100.3 195.9L101.1 196.8L102.0 197.8L102.8 198.8L103.7 199.8L104.5 200.8L105.2 201.8L106.0 202.8L106.8 203.9L107.5 204.9L108.2 206.0L108.9 207.1L109.6 208.2L110.3 209.3L110.9 210.4L111.5 211.6L112.1 212.7L112.7 213.9L113.3 215.0L113.8 216.2L114.3 217.4L114.8 218.6L115.3 219.8L115.7 221.0L116.2 222.2L116.6 223.4L117.0 224.6L117.4 225.9L117.7 227.1L118.0 228.3L118.4 229.6L118.6 230.8L118.9 232.1L119.1 233.4L119.4 234.6L119.6 235.9L119.7 237.2L119.9 238.5L120.0 239.8L120.1 241.0L120.2 242.3L120.2 242.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M169.5 220.5L169.0 218.3L168.4 216.0L167.9 213.8L167.2 211.6L166.6 209.3L165.9 207.1L165.1 205.0L164.4 202.8L163.5 200.6L162.7 198.5L161.8 196.4L160.8 194.3L159.9 192.2L158.8 190.1L157.8 188.0L156.7 186.0L155.6 184.0L154.4 182.0L153.2 180.0L152.0 178.1L150.7 176.2L149.4 174.3L148.0 172.4L146.7 170.5L145.3 168.7L143.8 166.9L142.4 165.1L140.8 163.4L139.3 161.7L137.7 160.0L136.1 158.3L134.5 156.7L132.9 155.1L131.2 153.5L129.4 152.0L127.7 150.4L125.9 149.0L124.1 147.5L122.3 146.1L120.5 144.7L118.6 143.4L116.7 142.1L114.8 140.8L112.8 139.6L110.8 138.4L108.9 137.2L106.8 136.1L104.8 135.0L102.8 133.9L100.7 132.9L98.6 131.9L96.5 131.0L94.4 130.1L92.2 129.2L90.1 128.4L87.9 127.6L85.7 126.9L83.6 126.2L81.3 125.5L79.1 124.9" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="188" y="116" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">r = r₂</text><text x="92" y="201" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">r = r₁</text><text x="284" y="241" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="53" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">θ 單純：沿圓弧從 h₁(r) 到 h₂(r)</div></div></div></figure>

- **r 單純**（$r$-simple）：先積 $r$，$\int_\alpha^\beta\int_{g_1(\theta)}^{g_2(\theta)}f\,r\,dr\,d\theta$。沿著射線走。大部分題目用這種。
- **θ 單純**（$\theta$-simple）：先積 $\theta$，$\int_{r_1}^{r_2}\int_{h_1(r)}^{h_2(r)}f\,r\,d\theta\,dr$。沿著圓弧走。

不管哪一種次序，$r$ 都要乘。

:::widget double_int_polar 轉動射線，讀出 r 和 θ 的範圍
綠點是射線進入區域的地方，紫點是離開的地方。

1. 圓環、四分之一圓、心臟線是例題 1。注意圓環的綠點不在原點。
2. 「漏掉 r，掃到底會得到」這一格是把 $r$ 忘掉的結果。圓環得到 $4\pi$，真正的面積是 $8\pi$。半徑 $2$ 的四分之一圓和半圓剛好相同，因為平均的 $r$ 是 $1$，那是巧合。
3. 圓 $r=\sin\theta$ 的 $\theta$ 只要到 $\pi$，就已經走完一整圈。
4. 選「例題 4 的錯誤範圍」，慢慢拉到底。花瓣被掃了兩次。
5. 螺線：先積 $r$ 要拆兩塊，先積 $\theta$ 一塊就好。
:::

:::strategy 換成極座標的四步
1. **區域**：畫圖，沿射線讀 $r$ 的範圍，再讀 $\theta$ 的範圍。直線邊界用 $x=r\cos\theta$、$y=r\sin\theta$ 換成 $r=\cdots$。
2. **被積函數**：$x\to r\cos\theta$，$y\to r\sin\theta$，$x^2+y^2\to r^2$。
3. **面積元素**：$dA\to r\,dr\,d\theta$。先把 $r$ 寫上去，再做其他整理。
4. **積分**。四個上下限都是常數，而且函數可以拆成乘積時，可以分開算兩個單積分。

什麼時候該用：區域是圓、扇形、圓環，或被積函數含 $x^2+y^2$。兩個都有，幾乎一定要用。
:::

:::example ch14/14.3/2 圓環上的積分
設 $R$ 是兩圓 $x^2+y^2=1$ 和 $x^2+y^2=5$ 之間的圓環。計算 $\iint_R(x^2+y)\,dA$。

== 步驟
- $1\le r\le\sqrt5,\quad0\le\theta\le2\pi$ :: $r^2=1$ 和 $r^2=5$。注意外半徑是 $\sqrt5$，不是 $5$。
- $x^2+y=r^2\cos^2\theta+r\sin\theta$ :: 代入 $x=r\cos\theta$、$y=r\sin\theta$。
- $\int_0^{2\pi}\int_1^{\sqrt5}(r^2\cos^2\theta+r\sin\theta)\,r\,dr\,d\theta$ :: 定理 14.3，$dA=r\,dr\,d\theta$。
- $=\int_0^{2\pi}\int_1^{\sqrt5}(r^3\cos^2\theta+r^2\sin\theta)\,dr\,d\theta$ :: 把 $r$ 乘進去。兩項的次方都加一。
- $=\int_0^{2\pi}\left[\frac{r^4}4\cos^2\theta+\frac{r^3}3\sin\theta\right]_1^{\sqrt5}d\theta$ :: 對 $r$ 積分，$\theta$ 當常數。
- $=\int_0^{2\pi}\left(6\cos^2\theta+\frac{5\sqrt5-1}3\sin\theta\right)d\theta$ :: $\frac{25-1}4=6$，$(\sqrt5)^3=5\sqrt5$。
- $=\int_0^{2\pi}\left(3+3\cos2\theta+\frac{5\sqrt5-1}3\sin\theta\right)d\theta$ :: 半角公式 $\cos^2\theta=\frac{1+\cos2\theta}2$。
- $=\left[3\theta+\frac32\sin2\theta-\frac{5\sqrt5-1}3\cos\theta\right]_0^{2\pi}=6\pi$ :: 正弦和餘弦項在 $0$ 和 $2\pi$ 的值相同，相減是 $0$，只剩 $3\cdot2\pi$。

== 用對稱性
圓環對 $x$ 軸對稱，$y$ 換成 $-y$ 會變號，所以 $\iint_Ry\,dA=0$。這一項不用算。

圓環對直線 $y=x$ 也對稱，$x$ 和 $y$ 可以互換，所以 $\iint_Rx^2\,dA=\iint_Ry^2\,dA=\frac12\iint_R(x^2+y^2)\,dA$：
$$\frac12\int_0^{2\pi}\int_1^{\sqrt5}r^2\cdot r\,dr\,d\theta=\frac12\cdot2\pi\cdot6=6\pi$$
答案相同。這也是一個獨立的驗算。

== 驗算與錯法
**合理性檢查。** 圓環面積是 $5\pi-\pi=4\pi$，所以平均值是 $\frac{6\pi}{4\pi}=1.5$。圓環上 $x^2$ 的平均值是 $r^2$ 平均值 $3$ 的一半，合理。

**常見錯法一。** 漏掉 $r$，算成 $\int_1^{\sqrt5}r^2\,dr\cdot\pi=\frac{5\sqrt5-1}3\pi\approx10.7$，不是 $6\pi\approx18.8$。

**常見錯法二。** 上限寫成 $r=5$。圓的方程式是 $r^2=5$，要開根號。
:::

:::example ch14/14.3/3 半球面下的體積 [fold]
用極座標求上方是半球面 $z=\sqrt{16-x^2-y^2}$、底面是圓盤 $x^2+y^2\le4$ 的立體體積。

== 步驟
- $R:\ 0\le r\le2,\quad0\le\theta\le2\pi$ :: 底面是半徑 $2$ 的整個圓盤。球的半徑是 $4$，和積分區域無關。
- $z=\sqrt{16-r^2}$ :: $x^2+y^2=r^2$，根號裡只剩 $r$。
- $V=\int_0^{2\pi}\int_0^2\sqrt{16-r^2}\;r\,dr\,d\theta$ :: 高度乘面積元素。
- $u=16-r^2,\quad du=-2r\,dr$ :: $dA$ 帶來的 $r$ 剛好讓代換成立。$r=0$ 時 $u=16$，$r=2$ 時 $u=12$。
- $\int_0^2\sqrt{16-r^2}\;r\,dr=\frac12\int_{12}^{16}u^{1/2}\,du$ :: 負號用來對調上下限。
- $=\frac13\left[u^{3/2}\right]_{12}^{16}$ :: $\frac12\cdot\frac23=\frac13$。
- $=\frac13\left(64-24\sqrt3\right)$ :: $16^{3/2}=64$，$12^{3/2}=12\cdot2\sqrt3=24\sqrt3$。
- $V=2\pi\cdot\frac13(64-24\sqrt3)=\frac{16\pi}3\left(8-3\sqrt3\right)$ :: 內層結果與 $\theta$ 無關，乘上 $2\pi$。約 $46.98$。

== 為什麼要換座標
用直角座標寫是
$$\int_{-2}^2\int_{-\sqrt{4-x^2}}^{\sqrt{4-x^2}}\sqrt{16-x^2-y^2}\,dy\,dx$$
內層要做三角代換，出現反正弦，外層更難。極座標把區域變成長方形，又送一個 $r$ 給代換用。

== 驗算與錯法
**上下界。** 圓盤上最低的高度是 $\sqrt{12}$，最高是 $4$，底面積 $4\pi$。所以 $43.5\le V\le50.3$，$46.98$ 在範圍內。

**換方法驗算。** 立體分成圓柱和上面的球冠。圓柱高 $2\sqrt3$，體積 $8\sqrt3\,\pi$。球冠高 $h=4-2\sqrt3$，體積 $\frac{\pi h^2(12-h)}3$，其中 $h^2=28-16\sqrt3$、$12-h=8+2\sqrt3$，乘開是 $128-72\sqrt3$。
$$8\sqrt3\,\pi+\frac{\pi(128-72\sqrt3)}3=\frac{\pi(128-48\sqrt3)}3=\frac{16\pi}3(8-3\sqrt3)$$

**常見錯法。** 看到半球面半徑是 $4$，就寫 $0\le r\le4$。那是整個半球，體積是 $\frac{128\pi}3\approx134$。
:::

:::example ch14/14.3/4 玫瑰線的面積
用二重積分求 $r=3\cos3\theta$ 圍成的面積。

<figure data-fig="rose" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 340 326" role="img" aria-label="一瓣在 −π/6 ≤ θ ≤ π/6" style="width:100%;max-width:380px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M144.5 163.0L147.7 164.8L150.9 166.5L154.1 168.2L157.3 169.8L160.6 171.4L163.9 172.9L167.2 174.3L170.5 175.7L173.8 177.0L177.1 178.2L180.4 179.4L183.8 180.5L187.1 181.5L190.4 182.5L193.7 183.4L196.9 184.2L200.2 184.9L203.4 185.6L206.7 186.2L209.8 186.8L213.0 187.2L216.1 187.6L219.2 188.0L222.2 188.2L225.2 188.4L228.2 188.6L231.1 188.6L233.9 188.6L236.7 188.6L239.5 188.4L242.2 188.2L244.8 188.0L247.3 187.7L249.8 187.3L252.2 186.9L254.5 186.4L256.8 185.8L259.0 185.2L261.1 184.6L263.1 183.9L265.0 183.2L266.9 182.4L268.6 181.5L270.3 180.7L271.9 179.8L273.4 178.8L274.7 177.8L276.0 176.8L277.2 175.8L278.3 174.7L279.3 173.6L280.2 172.5L281.0 171.3L281.7 170.2L282.2 169.0L282.7 167.8L283.1 166.6L283.3 165.4L283.5 164.2L283.6 163.0L283.5 161.8L283.3 160.6L283.1 159.4L282.7 158.2L282.2 157.0L281.7 155.8L281.0 154.7L280.2 153.5L279.3 152.4L278.3 151.3L277.2 150.2L276.0 149.2L274.7 148.2L273.4 147.2L271.9 146.2L270.3 145.3L268.6 144.5L266.9 143.6L265.0 142.8L263.1 142.1L261.1 141.4L259.0 140.8L256.8 140.2L254.5 139.6L252.2 139.1L249.8 138.7L247.3 138.3L244.8 138.0L242.2 137.8L239.5 137.6L236.7 137.4L233.9 137.4L231.1 137.4L228.2 137.4L225.2 137.6L222.2 137.8L219.2 138.0L216.1 138.4L213.0 138.8L209.8 139.2L206.7 139.8L203.4 140.4L200.2 141.1L196.9 141.8L193.7 142.6L190.4 143.5L187.1 144.5L183.8 145.5L180.4 146.6L177.1 147.8L173.8 149.0L170.5 150.3L167.2 151.7L163.9 153.1L160.6 154.6L157.3 156.2L154.1 157.8L150.9 159.5L147.7 161.2L144.5 163.0Z" fill="#dfe7f5"/><path d="M24.0 163.0H316.0M144.5 302.0V24.0" stroke="#77716a" fill="none"/><path d="M283.6 163.0L283.4 161.2L283.1 159.4L282.5 157.6L281.7 155.8L280.6 154.1L279.3 152.4L277.8 150.8L276.0 149.2L274.1 147.7L271.9 146.2L269.5 144.9L266.9 143.6L264.1 142.5L261.1 141.4L257.9 140.5L254.5 139.6L251.0 138.9L247.3 138.3L243.5 137.9L239.5 137.6L235.3 137.4L231.1 137.4L226.7 137.5L222.2 137.8L217.7 138.2L213.0 138.8L208.3 139.5L203.4 140.4L198.6 141.4L193.7 142.6L188.7 144.0L183.8 145.5L178.8 147.2L173.8 149.0L168.8 151.0L163.9 153.1L159.0 155.4L154.1 157.8L149.3 160.3L144.5 163.0L139.8 165.8L135.2 168.7L130.7 171.7L126.3 174.8L122.0 178.1L117.8 181.4L113.7 184.8L109.7 188.2L105.9 191.8L102.3 195.4L98.8 199.0L95.4 202.7L92.3 206.4L89.3 210.2L86.4 213.9L83.8 217.7L81.3 221.4L79.0 225.1L76.9 228.8L75.0 232.5L73.3 236.1L71.7 239.7L70.4 243.2L69.2 246.6L68.3 249.9L67.5 253.1L66.9 256.2L66.5 259.2L66.3 262.1L66.3 264.9L66.5 267.5L66.8 269.9L67.3 272.3L67.9 274.4L68.7 276.4L69.7 278.1L70.8 279.7L72.1 281.2L73.5 282.4L75.0 283.4L76.6 284.2L78.4 284.8L80.2 285.2L82.2 285.3L84.2 285.3L86.3 285.0L88.5 284.5L90.7 283.8L93.0 282.8L95.3 281.6L97.7 280.2L100.1 278.6L102.5 276.8L104.9 274.7L107.3 272.4L109.7 269.9L112.1 267.2L114.5 264.3L116.8 261.2L119.1 257.9L121.3 254.5L123.4 250.8L125.5 246.9L127.5 242.9L129.4 238.7L131.3 234.4L133.0 229.9L134.6 225.3L136.2 220.6L137.6 215.7L138.9 210.8L140.0 205.7L141.1 200.6L142.0 195.3L142.7 190.1L143.4 184.7L143.9 179.3L144.2 173.9L144.4 168.5L144.5 163.0L144.4 157.5L144.2 152.1L143.9 146.7L143.4 141.3L142.7 135.9L142.0 130.7L141.1 125.4L140.0 120.3L138.9 115.2L137.6 110.3L136.2 105.4L134.6 100.7L133.0 96.1L131.3 91.6L129.4 87.3L127.5 83.1L125.5 79.1L123.4 75.2L121.3 71.5L119.1 68.1L116.8 64.8L114.5 61.7L112.1 58.8L109.7 56.1L107.3 53.6L104.9 51.3L102.5 49.2L100.1 47.4L97.7 45.8L95.3 44.4L93.0 43.2L90.7 42.2L88.5 41.5L86.3 41.0L84.2 40.7L82.2 40.7L80.2 40.8L78.4 41.2L76.6 41.8L75.0 42.6L73.5 43.6L72.1 44.8L70.8 46.3L69.7 47.9L68.7 49.6L67.9 51.6L67.3 53.7L66.8 56.1L66.5 58.5L66.3 61.1L66.3 63.9L66.5 66.8L66.9 69.8L67.5 72.9L68.3 76.1L69.2 79.4L70.4 82.8L71.7 86.3L73.3 89.9L75.0 93.5L76.9 97.2L79.0 100.9L81.3 104.6L83.8 108.3L86.4 112.1L89.3 115.8L92.3 119.6L95.4 123.3L98.8 127.0L102.3 130.6L105.9 134.2L109.7 137.8L113.7 141.2L117.8 144.6L122.0 147.9L126.3 151.2L130.7 154.3L135.2 157.3L139.8 160.2L144.5 163.0L149.3 165.7L154.1 168.2L159.0 170.6L163.9 172.9L168.8 175.0L173.8 177.0L178.8 178.8L183.8 180.5L188.7 182.0L193.7 183.4L198.6 184.6L203.4 185.6L208.3 186.5L213.0 187.2L217.7 187.8L222.2 188.2L226.7 188.5L231.1 188.6L235.3 188.6L239.5 188.4L243.5 188.1L247.3 187.7L251.0 187.1L254.5 186.4L257.9 185.5L261.1 184.6L264.1 183.5L266.9 182.4L269.5 181.1L271.9 179.8L274.1 178.3L276.0 176.8L277.8 175.2L279.3 173.6L280.6 171.9L281.7 170.2L282.5 168.4L283.1 166.6L283.4 164.8L283.6 163.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M144.5 163.0L273.0 88.9" stroke="#a86b07" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M144.5 163.0L273.0 237.1" stroke="#a86b07" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M144.5 163.0L276.7 149.7" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="284" y="179" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="276" y="80" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/6</text><text x="272" y="256" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = −π/6</text><text x="324" y="157" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="152" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">一瓣在 −π/6 ≤ θ ≤ π/6</div></div></div></figure>

== 步驟
- 三瓣形狀相同，先算一瓣再乘 $3$ :: $\cos3\theta$ 的 $3$ 是奇數，玫瑰線有 $3$ 瓣（10.4）。
- $3\cos3\theta\ge0\iff-\frac\pi2\le3\theta\le\frac\pi2$ :: 找包含 $\theta=0$ 的那一瓣。$r$ 從 $0$ 長到 $3$ 再回到 $0$。
- $-\frac\pi6\le\theta\le\frac\pi6,\quad0\le r\le3\cos3\theta$ :: 除以 $3$。這個範圍裡 $r\ge0$，符合定理 14.3。
- $\frac A3=\int_{-\pi/6}^{\pi/6}\int_0^{3\cos3\theta}r\,dr\,d\theta$ :: 面積的被積函數是 $1$，只剩 $dA$ 帶來的 $r$。
- $=\int_{-\pi/6}^{\pi/6}\left[\frac{r^2}2\right]_0^{3\cos3\theta}d\theta=\frac92\int_{-\pi/6}^{\pi/6}\cos^23\theta\,d\theta$ :: 這就是 10.5 的面積公式 $\frac12\int r^2\,d\theta$。
- $=\frac94\int_{-\pi/6}^{\pi/6}(1+\cos6\theta)\,d\theta$ :: 半角公式，$3\theta$ 變成 $6\theta$。
- $=\frac94\left[\theta+\frac16\sin6\theta\right]_{-\pi/6}^{\pi/6}=\frac94\cdot\frac\pi3=\frac{3\pi}4$ :: $\sin(\pm\pi)=0$。
- $A=3\cdot\frac{3\pi}4=\frac{9\pi}4$ :: 三瓣合計，約 $7.07$。

== 為什麼不能直接積到 $2\pi$
$\theta$ 從 $0$ 走到 $\pi$，整朵花就畫完了，其中有一部分是 $r\lt0$ 畫出來的。再走到 $2\pi$，每一瓣都重畫一次。直接算
$$\int_0^{2\pi}\int_0^{3\cos3\theta}r\,dr\,d\theta=\int_0^{2\pi}\frac92\cos^23\theta\,d\theta=\frac{9\pi}2$$
是真正面積的兩倍。上面的互動選「例題 4 的錯誤範圍」可以看到重複的過程。只算一瓣、確定 $r\ge0$，就不會有這個問題。

== 驗算與錯法
**合理性檢查。** 半徑 $3$ 的圓面積是 $9\pi$。三瓣玫瑰線佔其中的 $\frac14$，和圖上看到的比例相符。

**常見錯法一。** 寫 $\int\int dr\,d\theta$，漏掉 $r$。一瓣會變成 $\int_{-\pi/6}^{\pi/6}3\cos3\theta\,d\theta=2$，總和 $6$。

**常見錯法二。** 一瓣的範圍寫成 $0\le\theta\le\frac\pi3$。在 $\frac\pi6$ 之後 $r$ 是負的，畫的是另一瓣的一半。
:::

:::example ee14/14.3/5 改成先積 θ [fold]
求螺線 $r=\frac\pi{3\theta}$ 下方、極軸上方、$r=1$ 和 $r=2$ 之間的區域面積。

<figure data-fig="spiral" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 380 261" role="img" aria-label="半徑固定時，圓弧從 θ = 0 走到螺線" style="width:100%;max-width:420px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M296.7 201.5L296.7 200.5L296.7 199.4L296.7 198.4L296.7 197.4L296.7 196.3L296.6 195.3L296.6 194.3L296.6 193.2L296.5 192.2L296.5 191.2L296.4 190.1L296.4 189.1L296.3 188.1L296.3 187.1L296.2 186.0L296.1 185.0L296.1 184.0L296.0 182.9L295.9 181.9L295.8 180.9L295.7 179.8L295.6 178.8L295.5 177.8L295.4 176.8L295.3 175.7L295.2 174.7L295.1 173.7L294.9 172.7L294.8 171.6L294.7 170.6L294.5 169.6L294.4 168.6L294.3 167.5L294.1 166.5L294.0 165.5L293.8 164.5L293.6 163.5L293.5 162.4L293.3 161.4L293.1 160.4L292.9 159.4L292.7 158.4L292.6 157.4L292.4 156.3L292.2 155.3L292.0 154.3L291.7 153.3L291.5 152.3L291.3 151.3L291.1 150.3L290.9 149.3L290.6 148.3L290.4 147.3L290.2 146.3L289.9 145.2L289.7 144.2L289.4 143.2L289.2 142.2L288.9 141.2L288.6 140.2L288.4 139.2L288.1 138.3L287.8 137.3L287.5 136.3L287.2 135.3L286.9 134.3L286.7 133.3L286.4 132.3L286.0 131.3L285.7 130.3L285.4 129.3L285.1 128.4L284.8 127.4L284.5 126.4L284.1 125.4L283.8 124.4L283.5 123.5L283.1 122.5L282.8 121.5L282.4 120.6L282.1 119.6L281.7 118.6L281.3 117.7L281.0 116.7L280.6 115.7L280.2 114.8L279.8 113.8L279.4 112.8L279.1 111.9L278.7 110.9L278.3 110.0L277.9 109.0L277.5 108.1L277.0 107.1L276.6 106.2L276.2 105.2L275.8 104.3L275.4 103.4L274.9 102.4L274.5 101.5L274.1 100.5L273.6 99.6L273.2 98.7L272.7 97.8L272.3 96.8L271.8 95.9L271.3 95.0L270.9 94.1L270.4 93.1L269.9 92.2L269.4 91.3L269.0 90.4L268.5 89.5L268.0 88.6L267.5 87.7L267.0 86.8L266.5 85.9L266.0 85.0L265.5 84.1L264.9 83.2L264.9 83.2L262.7 83.3L260.6 83.4L258.4 83.4L256.3 83.5L254.2 83.6L252.1 83.7L250.1 83.8L248.1 83.9L246.1 84.0L244.2 84.1L242.3 84.2L240.4 84.3L238.5 84.4L236.7 84.5L234.8 84.6L233.0 84.7L231.3 84.8L229.5 84.9L227.8 85.0L226.1 85.1L224.4 85.3L222.7 85.4L221.1 85.5L219.4 85.6L217.8 85.7L216.3 85.8L214.7 85.9L213.1 86.0L211.6 86.1L210.1 86.2L208.6 86.4L207.1 86.5L205.6 86.6L204.2 86.7L202.8 86.8L201.3 86.9L199.9 87.0L198.5 87.2L197.2 87.3L195.8 87.4L194.5 87.5L193.1 87.6L191.8 87.8L190.5 87.9L189.2 88.0L188.0 88.1L186.7 88.3L185.5 88.4L184.2 88.5L183.0 88.6L181.8 88.8L180.6 88.9L179.4 89.0L178.2 89.1L177.0 89.3L175.9 89.4L174.7 89.5L173.6 89.7L172.5 89.8L171.4 89.9L170.3 90.1L169.2 90.2L168.1 90.3L167.0 90.5L165.9 90.6L164.9 90.7L163.8 90.9L162.8 91.0L161.8 91.2L160.8 91.3L159.7 91.4L158.7 91.6L157.8 91.7L156.8 91.9L155.8 92.0L154.8 92.1L153.9 92.3L152.9 92.4L152.0 92.6L151.0 92.7L150.1 92.9L149.2 93.0L148.3 93.2L147.4 93.3L146.5 93.5L145.6 93.6L144.7 93.8L143.8 93.9L142.9 94.1L142.1 94.2L141.2 94.4L140.4 94.5L139.5 94.7L138.7 94.8L137.8 95.0L137.0 95.1L136.2 95.3L135.4 95.4L134.6 95.6L133.8 95.8L133.0 95.9L132.2 96.1L131.4 96.2L130.6 96.4L129.8 96.6L129.1 96.7L128.3 96.9L127.5 97.0L126.8 97.2L126.0 97.4L125.3 97.5L124.6 97.7L123.8 97.9L123.1 98.0L122.4 98.2L121.7 98.3L121.0 98.5L120.3 98.7L119.6 98.9L118.9 99.0L118.9 99.0L119.8 99.5L120.6 100.1L121.5 100.6L122.4 101.1L123.3 101.7L124.2 102.3L125.0 102.8L125.9 103.4L126.7 104.0L127.6 104.6L128.4 105.2L129.3 105.8L130.1 106.4L130.9 107.0L131.8 107.6L132.6 108.3L133.4 108.9L134.2 109.5L135.0 110.2L135.8 110.9L136.6 111.5L137.4 112.2L138.1 112.9L138.9 113.6L139.7 114.3L140.4 115.0L141.2 115.7L141.9 116.4L142.7 117.1L143.4 117.8L144.1 118.6L144.9 119.3L145.6 120.0L146.3 120.8L147.0 121.6L147.7 122.3L148.4 123.1L149.1 123.9L149.7 124.6L150.4 125.4L151.1 126.2L151.7 127.0L152.4 127.8L153.0 128.6L153.6 129.5L154.3 130.3L154.9 131.1L155.5 131.9L156.1 132.8L156.7 133.6L157.3 134.5L157.9 135.3L158.4 136.2L159.0 137.1L159.6 137.9L160.1 138.8L160.7 139.7L161.2 140.6L161.7 141.4L162.3 142.3L162.8 143.2L163.3 144.1L163.8 145.0L164.3 145.9L164.7 146.9L165.2 147.8L165.7 148.7L166.1 149.6L166.6 150.6L167.0 151.5L167.5 152.4L167.9 153.4L168.3 154.3L168.7 155.3L169.1 156.2L169.5 157.2L169.9 158.1L170.3 159.1L170.6 160.1L171.0 161.0L171.3 162.0L171.7 163.0L172.0 164.0L172.3 164.9L172.7 165.9L173.0 166.9L173.3 167.9L173.5 168.9L173.8 169.9L174.1 170.9L174.4 171.9L174.6 172.9L174.9 173.9L175.1 174.9L175.3 175.9L175.6 176.9L175.8 177.9L176.0 178.9L176.2 179.9L176.3 181.0L176.5 182.0L176.7 183.0L176.8 184.0L177.0 185.0L177.1 186.1L177.3 187.1L177.4 188.1L177.5 189.1L177.6 190.2L177.7 191.2L177.8 192.2L177.9 193.2L177.9 194.3L178.0 195.3L178.0 196.3L178.1 197.4L178.1 198.4L178.1 199.4L178.1 200.5L178.1 201.5Z" fill="#dfe7f5"/><path d="M24.0 201.5H356.0M59.6 237.0V24.0" stroke="#77716a" fill="none"/><path d="M296.7 201.5L296.7 200.5L296.7 199.4L296.7 198.4L296.7 197.4L296.7 196.3L296.6 195.3L296.6 194.3L296.6 193.2L296.5 192.2L296.5 191.2L296.4 190.1L296.4 189.1L296.3 188.1L296.3 187.1L296.2 186.0L296.1 185.0L296.1 184.0L296.0 182.9L295.9 181.9L295.8 180.9L295.7 179.8L295.6 178.8L295.5 177.8L295.4 176.8L295.3 175.7L295.2 174.7L295.1 173.7L294.9 172.7L294.8 171.6L294.7 170.6L294.5 169.6L294.4 168.6L294.3 167.5L294.1 166.5L294.0 165.5L293.8 164.5L293.6 163.5L293.5 162.4L293.3 161.4L293.1 160.4L292.9 159.4L292.7 158.4L292.6 157.4L292.4 156.3L292.2 155.3L292.0 154.3L291.7 153.3L291.5 152.3L291.3 151.3L291.1 150.3L290.9 149.3L290.6 148.3L290.4 147.3L290.2 146.3L289.9 145.2L289.7 144.2L289.4 143.2L289.2 142.2L288.9 141.2L288.6 140.2L288.4 139.2L288.1 138.3L287.8 137.3L287.5 136.3L287.2 135.3L286.9 134.3L286.7 133.3L286.4 132.3L286.0 131.3L285.7 130.3L285.4 129.3L285.1 128.4L284.8 127.4L284.5 126.4L284.1 125.4L283.8 124.4L283.5 123.5L283.1 122.5L282.8 121.5L282.4 120.6L282.1 119.6L281.7 118.6L281.3 117.7L281.0 116.7L280.6 115.7L280.2 114.8L279.8 113.8L279.4 112.8L279.1 111.9L278.7 110.9L278.3 110.0L277.9 109.0L277.5 108.1L277.0 107.1L276.6 106.2L276.2 105.2L275.8 104.3L275.4 103.4L274.9 102.4L274.5 101.5L274.1 100.5L273.6 99.6L273.2 98.7L272.7 97.8L272.3 96.8L271.8 95.9L271.3 95.0L270.9 94.1L270.4 93.1L269.9 92.2L269.4 91.3L269.0 90.4L268.5 89.5L268.0 88.6L267.5 87.7L267.0 86.8L266.5 85.9L266.0 85.0L265.5 84.1L264.9 83.2L264.9 83.2L262.7 83.3L260.6 83.4L258.4 83.4L256.3 83.5L254.2 83.6L252.1 83.7L250.1 83.8L248.1 83.9L246.1 84.0L244.2 84.1L242.3 84.2L240.4 84.3L238.5 84.4L236.7 84.5L234.8 84.6L233.0 84.7L231.3 84.8L229.5 84.9L227.8 85.0L226.1 85.1L224.4 85.3L222.7 85.4L221.1 85.5L219.4 85.6L217.8 85.7L216.3 85.8L214.7 85.9L213.1 86.0L211.6 86.1L210.1 86.2L208.6 86.4L207.1 86.5L205.6 86.6L204.2 86.7L202.8 86.8L201.3 86.9L199.9 87.0L198.5 87.2L197.2 87.3L195.8 87.4L194.5 87.5L193.1 87.6L191.8 87.8L190.5 87.9L189.2 88.0L188.0 88.1L186.7 88.3L185.5 88.4L184.2 88.5L183.0 88.6L181.8 88.8L180.6 88.9L179.4 89.0L178.2 89.1L177.0 89.3L175.9 89.4L174.7 89.5L173.6 89.7L172.5 89.8L171.4 89.9L170.3 90.1L169.2 90.2L168.1 90.3L167.0 90.5L165.9 90.6L164.9 90.7L163.8 90.9L162.8 91.0L161.8 91.2L160.8 91.3L159.7 91.4L158.7 91.6L157.8 91.7L156.8 91.9L155.8 92.0L154.8 92.1L153.9 92.3L152.9 92.4L152.0 92.6L151.0 92.7L150.1 92.9L149.2 93.0L148.3 93.2L147.4 93.3L146.5 93.5L145.6 93.6L144.7 93.8L143.8 93.9L142.9 94.1L142.1 94.2L141.2 94.4L140.4 94.5L139.5 94.7L138.7 94.8L137.8 95.0L137.0 95.1L136.2 95.3L135.4 95.4L134.6 95.6L133.8 95.8L133.0 95.9L132.2 96.1L131.4 96.2L130.6 96.4L129.8 96.6L129.1 96.7L128.3 96.9L127.5 97.0L126.8 97.2L126.0 97.4L125.3 97.5L124.6 97.7L123.8 97.9L123.1 98.0L122.4 98.2L121.7 98.3L121.0 98.5L120.3 98.7L119.6 98.9L118.9 99.0L118.9 99.0L119.8 99.5L120.6 100.1L121.5 100.6L122.4 101.1L123.3 101.7L124.2 102.3L125.0 102.8L125.9 103.4L126.7 104.0L127.6 104.6L128.4 105.2L129.3 105.8L130.1 106.4L130.9 107.0L131.8 107.6L132.6 108.3L133.4 108.9L134.2 109.5L135.0 110.2L135.8 110.9L136.6 111.5L137.4 112.2L138.1 112.9L138.9 113.6L139.7 114.3L140.4 115.0L141.2 115.7L141.9 116.4L142.7 117.1L143.4 117.8L144.1 118.6L144.9 119.3L145.6 120.0L146.3 120.8L147.0 121.6L147.7 122.3L148.4 123.1L149.1 123.9L149.7 124.6L150.4 125.4L151.1 126.2L151.7 127.0L152.4 127.8L153.0 128.6L153.6 129.5L154.3 130.3L154.9 131.1L155.5 131.9L156.1 132.8L156.7 133.6L157.3 134.5L157.9 135.3L158.4 136.2L159.0 137.1L159.6 137.9L160.1 138.8L160.7 139.7L161.2 140.6L161.7 141.4L162.3 142.3L162.8 143.2L163.3 144.1L163.8 145.0L164.3 145.9L164.7 146.9L165.2 147.8L165.7 148.7L166.1 149.6L166.6 150.6L167.0 151.5L167.5 152.4L167.9 153.4L168.3 154.3L168.7 155.3L169.1 156.2L169.5 157.2L169.9 158.1L170.3 159.1L170.6 160.1L171.0 161.0L171.3 162.0L171.7 163.0L172.0 164.0L172.3 164.9L172.7 165.9L173.0 166.9L173.3 167.9L173.5 168.9L173.8 169.9L174.1 170.9L174.4 171.9L174.6 172.9L174.9 173.9L175.1 174.9L175.3 175.9L175.6 176.9L175.8 177.9L176.0 178.9L176.2 179.9L176.3 181.0L176.5 182.0L176.7 183.0L176.8 184.0L177.0 185.0L177.1 186.1L177.3 187.1L177.4 188.1L177.5 189.1L177.6 190.2L177.7 191.2L177.8 192.2L177.9 193.2L177.9 194.3L178.0 195.3L178.0 196.3L178.1 197.4L178.1 198.4L178.1 199.4L178.1 200.5L178.1 201.5L296.7 201.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M329.5 81.2L324.3 81.3L319.3 81.4L314.4 81.6L309.6 81.7L305.0 81.8L300.5 81.9L296.1 82.1L291.8 82.2L287.7 82.3L283.6 82.5L279.7 82.6L275.9 82.7L272.1 82.9L268.4 83.0L264.9 83.2L261.4 83.3L258.0 83.5L254.6 83.6L251.4 83.8L248.2 83.9L245.1 84.1L242.0 84.2L239.0 84.4L236.1 84.6L233.2 84.7L230.4 84.9L227.7 85.0L225.0 85.2L222.3 85.4L219.8 85.6L217.2 85.7L214.7 85.9L212.3 86.1L209.9 86.3L207.5 86.4L205.2 86.6L202.9 86.8L200.6 87.0L198.4 87.2L196.3 87.4L194.1 87.6L192.0 87.7L190.0 87.9L188.0 88.1L186.0 88.3L184.0 88.5L182.1 88.7L180.2 88.9L178.3 89.1L176.4 89.3L174.6 89.6L172.8 89.8L171.1 90.0L169.3 90.2L167.6 90.4L165.9 90.6L164.2 90.8L162.6 91.0L161.0 91.3L159.4 91.5L157.8 91.7L156.2 91.9L154.7 92.2L153.2 92.4L151.7 92.6L150.2 92.8L148.8 93.1L147.3 93.3L145.9 93.6L144.5 93.8L143.1 94.0L141.7 94.3L140.4 94.5L139.0 94.8L137.7 95.0L136.4 95.2L135.1 95.5L133.8 95.7L132.6 96.0L131.3 96.2L130.1 96.5L128.9 96.7L127.7 97.0L126.5 97.3L125.3 97.5L124.1 97.8L123.0 98.0L121.9 98.3L120.7 98.6L119.6 98.8L118.5 99.1L117.4 99.4L116.3 99.6L115.3 99.9L114.2 100.2L113.2 100.5L112.1 100.7L111.1 101.0L110.1 101.3L109.1 101.6L108.1 101.9L107.1 102.1L106.1 102.4L105.1 102.7L104.2 103.0L103.2 103.3L102.3 103.6L101.4 103.9L100.5 104.1L99.5 104.4L98.6 104.7L97.7 105.0L96.9 105.3L96.0 105.6L95.1 105.9L94.3 106.2L93.4 106.5L92.6 106.8L91.7 107.1L90.9 107.4" stroke="#1a6b4a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M59.6 201.5L264.9 83.2" stroke="#a86b07" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M59.6 201.5L118.9 99.0" stroke="#a86b07" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M237.4 201.5L237.4 200.5L237.4 199.4L237.4 198.4L237.4 197.4L237.4 196.3L237.3 195.3L237.3 194.3L237.2 193.2L237.2 192.2L237.1 191.2L237.1 190.1L237.0 189.1L236.9 188.1L236.8 187.1L236.8 186.0L236.7 185.0L236.6 184.0L236.5 182.9L236.3 181.9L236.2 180.9L236.1 179.9L236.0 178.8L235.8 177.8L235.7 176.8L235.6 175.8L235.4 174.8L235.2 173.7L235.1 172.7L234.9 171.7L234.7 170.7L234.5 169.7L234.4 168.6L234.2 167.6L234.0 166.6L233.8 165.6L233.5 164.6L233.3 163.6L233.1 162.6L232.9 161.6L232.6 160.6L232.4 159.6L232.1 158.6L231.9 157.6L231.6 156.6L231.4 155.6L231.1 154.6L230.8 153.6L230.5 152.6L230.3 151.6L230.0 150.6L229.7 149.6L229.4 148.6L229.0 147.6L228.7 146.6L228.4 145.7L228.1 144.7L227.7 143.7L227.4 142.7L227.1 141.8L226.7 140.8L226.3 139.8L226.0 138.9L225.6 137.9L225.2 136.9L224.9 136.0L224.5 135.0L224.1 134.1L223.7 133.1L223.3 132.1L222.9 131.2L222.5 130.2L222.1 129.3L221.6 128.4L221.2 127.4L220.8 126.5L220.3 125.6L219.9 124.6L219.4 123.7L219.0 122.8L218.5 121.8L218.0 120.9L217.6 120.0L217.1 119.1L216.6 118.2L216.1 117.3L215.6 116.4L215.1 115.4L214.6 114.5L214.1 113.6L213.6 112.8L213.1 111.9L212.6 111.0L212.0 110.1L211.5 109.2L210.9 108.3L210.4 107.4L209.9 106.6L209.3 105.7L208.7 104.8L208.2 104.0L207.6 103.1L207.0 102.2L206.4 101.4L205.9 100.5L205.3 99.7L204.7 98.8L204.1 98.0L203.5 97.2L202.9 96.3L202.2 95.5L201.6 94.7L201.0 93.9L200.4 93.0L199.7 92.2L199.1 91.4L198.4 90.6L197.8 89.8L197.1 89.0L196.5 88.2L195.8 87.4" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="178" y="218" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="297" y="218" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="184" y="68" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">r = π/(3θ)</text><text x="268" y="75" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/6</text><text x="115" y="85" font-size="13" font-weight="600" fill="#a86b07" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/3</text><text x="364" y="196" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="67" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">半徑固定時，圓弧從 θ = 0 走到螺線</div></div></div></figure>

== 步驟
- 固定 $r$（$1\le r\le2$），沿圓弧走 :: 圓弧從極軸 $\theta=0$ 出發，碰到螺線停止。整段 $1\le r\le2$ 都是這兩條邊界，是 θ 單純區域。
- $r=\frac\pi{3\theta}\Rightarrow\theta=\frac\pi{3r}$ :: 把螺線解成 $\theta$，當作內層上限。
- $A=\int_1^2\int_0^{\pi/(3r)}r\,d\theta\,dr$ :: 先積 $\theta$ 也要乘 $r$。
- $=\int_1^2r\left[\theta\right]_0^{\pi/(3r)}dr=\int_1^2r\cdot\frac\pi{3r}\,dr$ :: 對 $\theta$ 積分時 $r$ 是常數。
- $=\int_1^2\frac\pi3\,dr=\frac\pi3$ :: $r$ 約掉，剩下常數。約 $1.047$。

== 先積 r 會怎樣
射線的外端在 $\theta=\frac\pi6$ 換邊界：之前碰到圓 $r=2$，之後碰到螺線。要拆兩塊：
$$\int_0^{\pi/6}\int_1^2r\,dr\,d\theta+\int_{\pi/6}^{\pi/3}\int_1^{\pi/(3\theta)}r\,dr\,d\theta$$
第一塊是 $\frac\pi6\cdot\frac32=\frac\pi4$。第二塊是
$$\int_{\pi/6}^{\pi/3}\frac12\left(\frac{\pi^2}{9\theta^2}-1\right)d\theta=\frac12\left[-\frac{\pi^2}{9\theta}\right]_{\pi/6}^{\pi/3}-\frac\pi{12}=\frac\pi6-\frac\pi{12}=\frac\pi{12}$$
合計 $\frac\pi4+\frac\pi{12}=\frac\pi3$。相同，但計算多了一倍。

== 驗算與錯法
**驗算。** 上一個分頁用另一種次序算出同樣的 $\frac\pi3$。另外，$0\le\theta\le\frac\pi3$ 的整個扇形塊面積是 $\frac\pi3\cdot\frac32=\frac\pi2$，區域是它的一部分，所以 $\frac\pi3\lt\frac\pi2$ 合理。

**常見錯法。** 先積 $\theta$ 時漏了 $r$，寫成 $\int_1^2\int_0^{\pi/(3r)}d\theta\,dr=\frac\pi3\ln2$。$r$ 來自面積元素，和次序無關。
:::

:::supp 極座標算出 $\int_{-\infty}^\infty e^{-x^2}\,dx$
14.2 例題 4 說 $e^{-x^2}$ 沒有初等反導函數。可是整條實數線上的積分算得出來。

在半徑 $a$ 的圓盤 $D_a$ 上用極座標：
$$\begin{aligned}\iint_{D_a}e^{-(x^2+y^2)}\,dA&=\int_0^{2\pi}\int_0^ae^{-r^2}\,r\,dr\,d\theta\\&=\pi\left(1-e^{-a^2}\right)\end{aligned}$$
$dA$ 帶來的 $r$ 讓代換成立。$a\to\infty$ 時趨近 $\pi$。

另一方面，在正方形 $[-a,a]\times[-a,a]$ 上，由性質 6，同一個函數的積分是 $\left(\int_{-a}^ae^{-x^2}\,dx\right)^2$。這個正方形夾在 $D_a$ 和 $D_{\sqrt2a}$ 之間，被積函數是正的，所以由夾擠定理也趨近 $\pi$。因此
$$\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi$$
機率論的常態分布用的就是這個結果。
:::

:::warn 14.3 最常見的錯
- 漏掉 $r$。寫 $dA$ 的當下就寫 $r\,dr\,d\theta$。
- 只換被積函數，上下限還留著 $x$、$y$。三個地方都要換。
- 圓的半徑沒開根號，$x^2+y^2=5$ 寫成 $r=5$。
- $\theta$ 的範圍掃過頭。$r=\sin\theta$ 只要到 $\pi$，玫瑰線先算一瓣。
- 半圓、四分之一圓的區域，$\theta$ 還是寫到 $2\pi$。
:::

:::quiz 14.3 面積元素
$\iint_R\frac1{x^2+y^2}\,dA$，$R$ 是 $1\le x^2+y^2\le4$。換成極座標是哪一個？
- [ ] $\int_0^{2\pi}\int_1^2\frac1{r^2}\,dr\,d\theta$ :: 漏掉 $dA$ 帶來的 $r$。
- [ ] $\int_0^{2\pi}\int_1^4\frac1r\,dr\,d\theta$ :: $r^2=4$，所以外半徑是 $2$，不是 $4$。
- [x] $\int_0^{2\pi}\int_1^2\frac1r\,dr\,d\theta$ :: 對。$\frac1{r^2}\cdot r=\frac1r$，答案是 $2\pi\ln2$。
- [ ] $\int_0^{2\pi}\int_1^2r\,dr\,d\theta$ :: 這是面積的積分，被積函數被丟掉了。
:::

:::quiz 14.3 直線邊界
直線 $y=2$ 的極座標方程式是什麼？
- [x] $r=2\csc\theta$ :: 對。$r\sin\theta=2$，除以 $\sin\theta$。
- [ ] $r=2\sec\theta$ :: 這是 $r\cos\theta=2$，也就是直線 $x=2$。
- [ ] $r=2$ :: 這是半徑 $2$ 的圓。
- [ ] $\theta=2$ :: 固定角度是從原點出發的射線，不是水平線。
:::

:::quiz 14.3 上半圓盤
$R$ 是 $x^2+y^2\le4$、$y\ge0$。$\theta$ 的範圍是什麼？
- [ ] $0\le\theta\le2\pi$ :: 這是整個圓盤，下半部也算進去了。
- [ ] $0\le\theta\le\frac\pi2$ :: 只有第一象限，漏掉左上的四分之一。
- [ ] $-\frac\pi2\le\theta\le\frac\pi2$ :: 這是右半圓盤，$x\ge0$。
- [x] $0\le\theta\le\pi$ :: 對。射線從正 $x$ 軸轉到負 $x$ 軸，$y=r\sin\theta\ge0$。
:::

:::quiz 14.3 掃幾次
圓 $r=4\cos\theta$ 的面積，哪一個積分正確？
- [ ] $\int_0^{2\pi}\int_0^{4\cos\theta}r\,dr\,d\theta$ :: 圓在 $\theta$ 走 $\pi$ 時就畫完，走 $2\pi$ 會算兩次，得到 $8\pi$。
- [x] $\int_{-\pi/2}^{\pi/2}\int_0^{4\cos\theta}r\,dr\,d\theta$ :: 對。這個範圍裡 $4\cos\theta\ge0$，剛好掃一次，得到 $4\pi$，也就是半徑 $2$ 的圓面積。
- [ ] $\int_0^{\pi/2}\int_0^{4\cos\theta}r\,dr\,d\theta$ :: 只有上半圓，得到 $2\pi$，還要乘 $2$。
- [ ] $\int_{-\pi/2}^{\pi/2}\int_0^{4}r\,dr\,d\theta$ :: 這是半徑 $4$ 的右半圓盤。上限要用曲線 $4\cos\theta$。
:::

:::quiz 14.3 先積 θ
$\int_1^3\int_0^{\pi/2}f\,d\theta\,dr$ 是某個函數 $g(x,y)$ 在四分之一圓環上的積分。$f$ 和 $g$ 的關係是什麼？
- [ ] $f=g(r\cos\theta,r\sin\theta)$，因為先積 $\theta$ 不用乘 $r$ :: $r$ 來自扇形塊的面積，和積分次序無關。
- [ ] $f=g(r\cos\theta,r\sin\theta)\cdot\theta$ :: 面積元素裡沒有 $\theta$。
- [x] $f=g(r\cos\theta,r\sin\theta)\cdot r$ :: 對。$dA=r\,dr\,d\theta=r\,d\theta\,dr$。
- [ ] $f=\frac{g(r\cos\theta,r\sin\theta)}r$ :: 是乘不是除。離原點越遠，小塊越大。
:::

:::quiz 14.3 要不要換
下列哪個積分**最不適合**換成極座標？
- [ ] $\iint_R\sqrt{x^2+y^2}\,dA$，$R$ 是單位圓盤 :: 區域是圓，被積函數變成 $r$，非常適合。
- [ ] $\iint_Re^{-(x^2+y^2)}\,dA$，$R$ 是第一象限的四分之一圓盤 :: 適合。直角座標做不出來，極座標可以代換。
- [ ] $\int_0^1\int_0^{\sqrt{1-x^2}}(x^2+y^2)\,dy\,dx$ :: 區域是四分之一圓盤，適合。
- [x] $\iint_Rxy\,dA$，$R=[0,2]\times[0,3]$ :: 對。長方形用極座標要拆塊，上限變成 $2\sec\theta$、$3\csc\theta$。直角座標用性質 6 就好。
:::

## 考古題練習 {#exams}

下面是公開考卷裡這三節的題目。題型集中在三類：交換次序、求體積或在曲線圍成的區域上積分、換極座標。每題先畫區域，再動筆積分。

### 交換積分次序

:::exam c2-2026-q2-7a 最基本的三角形

<figure data-fig="q7a" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 300" role="img" aria-label="原式：y 從 x 到 1" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M50.1 249.9L223.9 76.1L50.1 76.1Z" fill="#dfe7f5"/><path d="M24.0 249.9H276.0M50.1 276.0V24.0" stroke="#77716a" fill="none"/><path d="M50.1 249.9L223.9 76.1L50.1 76.1L50.1 249.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M119.6 180.4L119.6 76.1" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="224" y="266" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="44" y="80" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="166" y="167" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="137" y="68" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 1</text><text x="284" y="244" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="57" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">原式：y 從 x 到 1</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 300" role="img" aria-label="交換後：x 從 0 到 y" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M50.1 249.9L223.9 76.1L50.1 76.1Z" fill="#dfe7f5"/><path d="M24.0 249.9H276.0M50.1 276.0V24.0" stroke="#77716a" fill="none"/><path d="M50.1 249.9L223.9 76.1L50.1 76.1L50.1 249.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M50.1 137.0L163.0 137.0" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="224" y="266" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="44" y="80" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="166" y="167" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="137" y="68" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 1</text><text x="284" y="244" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="57" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">交換後：x 從 0 到 y</div></div></div></figure>

== 步驟
- $0\le x\le1,\quad x\le y\le1$ :: 先抄下原來的不等式。鉛直切片從 $y=x$ 走到 $y=1$。
- 區域是頂點 $(0,0)$、$(0,1)$、$(1,1)$ 的三角形 :: 在直線 $y=x$ 的上方。
- $0\le y\le1,\quad0\le x\le y$ :: 水平切片從 $y$ 軸走到直線 $x=y$。
- $\int_0^1\int_0^y2y\,dx\,dy=\int_0^12y\left[x\right]_0^ydy$ :: 對 $x$ 積分，$2y$ 是常數。
- $=\int_0^12y^2\,dy=\frac23$ :: $\left[\frac23y^3\right]_0^1$。

== 驗算與錯法
**用原次序驗算。** $\int_0^1\left[y^2\right]_x^1dx=\int_0^1(1-x^2)\,dx=\frac23$，相同。

**常見錯法。** 換成 $\int_0^1\int_y^12y\,dx\,dy=\int_0^12y(1-y)\,dy=\frac13$。那是直線下方的三角形，沒有畫圖就容易選錯。
:::

:::exam c2-2026-final-7a 同一個區域，換被積函數

區域和上一題相同。題目明說要交換次序，就要照做：官方評分註明沒有先交換次序不給分。

== 步驟
- $0\le x\le1,\ x\le y\le1\ \Rightarrow\ 0\le y\le1,\ 0\le x\le y$ :: 三角形在 $y=x$ 上方，水平切片從 $x=0$ 走到 $x=y$。
- $\int_0^1\int_0^y(x+y)\,dx\,dy=\int_0^1\left[\frac{x^2}2+xy\right]_{x=0}^{x=y}dy$ :: 對 $x$ 積分，$y$ 當常數，所以 $y$ 積成 $xy$。
- $=\int_0^1\left(\frac{y^2}2+y^2\right)dy=\int_0^1\frac32y^2\,dy$ :: 代入 $x=y$。
- $=\left[\frac{y^3}2\right]_0^1=\frac12$ :: 答案。

== 驗算與錯法
**用原次序驗算。** $\int_x^1(x+y)\,dy=x(1-x)+\frac{1-x^2}2=\frac12+x-\frac32x^2$，再積 $\int_0^1$ 得 $\frac12+\frac12-\frac12=\frac12$。

**常見錯法。** 把 $\int(x+y)\,dx$ 寫成 $\frac{(x+y)^2}2$ 後只代上限。這個反導函數可以用，但下限 $x=0$ 時是 $\frac{y^2}2$，不是 $0$，要減掉。
:::

:::exam c2-2024-q2-5a 積不出來的 $e^{y^3}$

<figure data-fig="q5a" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 300" role="img" aria-label="原式：y 從 √x 到 1" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M50.1 249.9L50.1 247.0L50.3 244.1L50.5 241.2L50.8 238.3L51.3 235.4L51.8 232.6L52.4 229.7L53.2 226.8L54.0 223.9L54.9 221.0L55.9 218.1L57.0 215.2L58.2 212.3L59.5 209.4L60.9 206.5L62.4 203.6L64.0 200.7L65.7 197.8L67.5 194.9L69.4 192.0L71.4 189.1L73.4 186.2L75.6 183.3L77.9 180.4L80.2 177.5L82.7 174.6L85.3 171.7L87.9 168.8L90.7 165.9L93.5 163.0L96.5 160.1L99.5 157.2L102.6 154.3L105.9 151.4L109.2 148.6L112.6 145.7L116.2 142.8L119.8 139.9L123.5 137.0L127.3 134.1L131.2 131.2L135.2 128.3L139.3 125.4L143.5 122.5L147.8 119.6L152.2 116.7L156.7 113.8L161.3 110.9L166.0 108.0L170.8 105.1L175.6 102.2L180.6 99.3L185.7 96.4L190.8 93.5L196.1 90.6L201.5 87.7L206.9 84.8L212.5 81.9L218.1 79.0L223.9 76.1L50.1 76.1Z" fill="#dfe7f5"/><path d="M24.0 249.9H276.0M50.1 276.0V24.0" stroke="#77716a" fill="none"/><path d="M50.1 249.9L50.1 247.0L50.3 244.1L50.5 241.2L50.8 238.3L51.3 235.4L51.8 232.6L52.4 229.7L53.2 226.8L54.0 223.9L54.9 221.0L55.9 218.1L57.0 215.2L58.2 212.3L59.5 209.4L60.9 206.5L62.4 203.6L64.0 200.7L65.7 197.8L67.5 194.9L69.4 192.0L71.4 189.1L73.4 186.2L75.6 183.3L77.9 180.4L80.2 177.5L82.7 174.6L85.3 171.7L87.9 168.8L90.7 165.9L93.5 163.0L96.5 160.1L99.5 157.2L102.6 154.3L105.9 151.4L109.2 148.6L112.6 145.7L116.2 142.8L119.8 139.9L123.5 137.0L127.3 134.1L131.2 131.2L135.2 128.3L139.3 125.4L143.5 122.5L147.8 119.6L152.2 116.7L156.7 113.8L161.3 110.9L166.0 108.0L170.8 105.1L175.6 102.2L180.6 99.3L185.7 96.4L190.8 93.5L196.1 90.6L201.5 87.7L206.9 84.8L212.5 81.9L218.1 79.0L223.9 76.1L50.1 76.1L50.1 249.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M93.5 163.0L93.5 76.1" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="224" y="266" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="44" y="80" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="154" y="138" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = √x</text><text x="137" y="68" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 1</text><text x="284" y="244" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="57" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">原式：y 從 √x 到 1</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 300" role="img" aria-label="交換後：x 從 0 到 y²" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M50.1 249.9L50.1 247.0L50.3 244.1L50.5 241.2L50.8 238.3L51.3 235.4L51.8 232.6L52.4 229.7L53.2 226.8L54.0 223.9L54.9 221.0L55.9 218.1L57.0 215.2L58.2 212.3L59.5 209.4L60.9 206.5L62.4 203.6L64.0 200.7L65.7 197.8L67.5 194.9L69.4 192.0L71.4 189.1L73.4 186.2L75.6 183.3L77.9 180.4L80.2 177.5L82.7 174.6L85.3 171.7L87.9 168.8L90.7 165.9L93.5 163.0L96.5 160.1L99.5 157.2L102.6 154.3L105.9 151.4L109.2 148.6L112.6 145.7L116.2 142.8L119.8 139.9L123.5 137.0L127.3 134.1L131.2 131.2L135.2 128.3L139.3 125.4L143.5 122.5L147.8 119.6L152.2 116.7L156.7 113.8L161.3 110.9L166.0 108.0L170.8 105.1L175.6 102.2L180.6 99.3L185.7 96.4L190.8 93.5L196.1 90.6L201.5 87.7L206.9 84.8L212.5 81.9L218.1 79.0L223.9 76.1L50.1 76.1Z" fill="#dfe7f5"/><path d="M24.0 249.9H276.0M50.1 276.0V24.0" stroke="#77716a" fill="none"/><path d="M50.1 249.9L50.1 247.0L50.3 244.1L50.5 241.2L50.8 238.3L51.3 235.4L51.8 232.6L52.4 229.7L53.2 226.8L54.0 223.9L54.9 221.0L55.9 218.1L57.0 215.2L58.2 212.3L59.5 209.4L60.9 206.5L62.4 203.6L64.0 200.7L65.7 197.8L67.5 194.9L69.4 192.0L71.4 189.1L73.4 186.2L75.6 183.3L77.9 180.4L80.2 177.5L82.7 174.6L85.3 171.7L87.9 168.8L90.7 165.9L93.5 163.0L96.5 160.1L99.5 157.2L102.6 154.3L105.9 151.4L109.2 148.6L112.6 145.7L116.2 142.8L119.8 139.9L123.5 137.0L127.3 134.1L131.2 131.2L135.2 128.3L139.3 125.4L143.5 122.5L147.8 119.6L152.2 116.7L156.7 113.8L161.3 110.9L166.0 108.0L170.8 105.1L175.6 102.2L180.6 99.3L185.7 96.4L190.8 93.5L196.1 90.6L201.5 87.7L206.9 84.8L212.5 81.9L218.1 79.0L223.9 76.1L50.1 76.1L50.1 249.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M50.1 110.9L161.3 110.9" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="224" y="266" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="44" y="80" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="154" y="138" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = √x</text><text x="137" y="68" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 1</text><text x="284" y="244" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="57" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">交換後：x 從 0 到 y²</div></div></div></figure>

== 步驟
- $\int e^{y^3}\,dy$ 沒有初等反導函數 :: 原次序第一步就卡住，所以要換次序。
- $0\le x\le1,\quad\sqrt x\le y\le1$ :: 原來的鉛直切片從 $y=\sqrt x$ 走到 $y=1$。
- $y=\sqrt x\Rightarrow x=y^2$ :: 邊界改寫成 $x=\cdots$。
- $0\le y\le1,\quad0\le x\le y^2$ :: 水平切片從 $y$ 軸走到拋物線。
- $\int_0^1\int_0^{y^2}e^{y^3}\,dx\,dy=\int_0^1y^2e^{y^3}\,dy$ :: 對 $x$ 積分，$e^{y^3}$ 是常數，長度是 $y^2$。
- $u=y^3,\ du=3y^2\,dy$：$\frac13\int_0^1e^u\,du=\frac{e-1}3$ :: 內層給的 $y^2$ 正好是代換需要的。約 $0.573$。

== 驗算與錯法
**上下界。** 區域面積是 $\int_0^1y^2\,dy=\frac13$，而 $1\le e^{y^3}\le e$，所以積分在 $0.333$ 和 $0.906$ 之間。$0.573$ 在範圍內。

**常見錯法。** 換成 $\int_0^1\int_{y^2}^1e^{y^3}\,dx\,dy$。切片從 $x=y^2$ 走到 $x=1$，是拋物線右下方的區域，被積函數又變成積不出來的 $(1-y^2)e^{y^3}$。
:::

:::exam c2-2025-final-6a 積不出來的 $e^{x^2}$

<figure data-fig="f6a" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 270" role="img" aria-label="交換後：y 從 0 到 2x" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M91.6 222.2L220.5 222.2L220.5 56.0Z" fill="#dfe7f5"/><path d="M24.0 222.2H276.0M91.6 246.0V24.0" stroke="#77716a" fill="none"/><path d="M91.6 222.2L220.5 222.2L220.5 56.0L91.6 222.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M190.0 222.2L190.0 95.4" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="220" y="238" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">√(ln 3)</text><text x="86" y="60" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2√(ln 3)</text><text x="141" y="143" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = 2x</text><text x="208" y="25" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">x = √(ln 3)</text><text x="284" y="216" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="99" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">交換後：y 從 0 到 2x</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 270" role="img" aria-label="原式：x 從 y/2 到 √(ln 3)" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M91.6 222.2L220.5 222.2L220.5 56.0Z" fill="#dfe7f5"/><path d="M24.0 222.2H276.0M91.6 246.0V24.0" stroke="#77716a" fill="none"/><path d="M91.6 222.2L220.5 222.2L220.5 56.0L91.6 222.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M140.8 158.8L220.5 158.8" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="220" y="238" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">√(ln 3)</text><text x="86" y="60" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2√(ln 3)</text><text x="141" y="143" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = 2x</text><text x="208" y="25" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">x = √(ln 3)</text><text x="284" y="216" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="99" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">原式：x 從 y/2 到 √(ln 3)</div></div></div></figure>

== 步驟
- $0\le y\le2\sqrt{\ln3},\quad\frac y2\le x\le\sqrt{\ln3}$ :: 水平切片從直線 $x=\frac y2$ 走到鉛直線 $x=\sqrt{\ln3}$。
- $x=\frac y2\Rightarrow y=2x$ :: 改寫邊界。交點是 $\left(\sqrt{\ln3},2\sqrt{\ln3}\right)$。
- $0\le x\le\sqrt{\ln3},\quad0\le y\le2x$ :: 鉛直切片從 $x$ 軸走到 $y=2x$。
- $\int_0^{\sqrt{\ln3}}\int_0^{2x}e^{x^2}\,dy\,dx=\int_0^{\sqrt{\ln3}}2xe^{x^2}\,dx$ :: 對 $y$ 積分，長度是 $2x$。
- $=\left[e^{x^2}\right]_0^{\sqrt{\ln3}}=e^{\ln3}-e^0=3-1=2$ :: $2x$ 是 $x^2$ 的導數，直接看出反導函數。

== 驗算與錯法
**上下界。** 三角形面積是 $\frac12\cdot\sqrt{\ln3}\cdot2\sqrt{\ln3}=\ln3\approx1.10$，被積函數在 $1$ 和 $3$ 之間，所以積分在 $1.10$ 和 $3.30$ 之間。

**常見錯法。** 外層上限留著 $2\sqrt{\ln3}$。那是 $y$ 的範圍，換次序後外層是 $x$，最大只到 $\sqrt{\ln3}$。
:::

:::exam c2-2024-final-5a 邊界是指數函數

<figure data-fig="f5a" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 270" role="img" aria-label="原式：y 從 eˣ 到 5" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M52.0 192.3L55.0 191.3L58.0 190.3L61.0 189.3L64.0 188.2L67.0 187.2L70.0 186.0L73.0 184.9L76.0 183.7L79.0 182.5L82.0 181.3L85.0 180.0L88.1 178.7L91.1 177.4L94.1 176.0L97.1 174.6L100.1 173.1L103.1 171.6L106.1 170.1L109.1 168.5L112.1 166.9L115.1 165.2L118.1 163.5L121.1 161.7L124.1 159.9L127.1 158.1L130.1 156.2L133.1 154.2L136.1 152.2L139.1 150.2L142.1 148.0L145.1 145.9L148.1 143.6L151.1 141.3L154.1 139.0L157.1 136.5L160.2 134.1L163.2 131.5L166.2 128.9L169.2 126.2L172.2 123.4L175.2 120.6L178.2 117.6L181.2 114.6L184.2 111.5L187.2 108.4L190.2 105.1L193.2 101.8L196.2 98.3L199.2 94.8L202.2 91.2L205.2 87.5L208.2 83.6L211.2 79.7L214.2 75.7L217.2 71.5L220.2 67.3L223.2 62.9L226.2 58.4L229.3 53.8L232.3 49.1L52.0 49.1Z" fill="#dfe7f5"/><path d="M24.0 228.1H276.0M52.0 246.0V24.0" stroke="#77716a" fill="none"/><path d="M52.0 192.3L55.0 191.3L58.0 190.3L61.0 189.3L64.0 188.2L67.0 187.2L70.0 186.0L73.0 184.9L76.0 183.7L79.0 182.5L82.0 181.3L85.0 180.0L88.1 178.7L91.1 177.4L94.1 176.0L97.1 174.6L100.1 173.1L103.1 171.6L106.1 170.1L109.1 168.5L112.1 166.9L115.1 165.2L118.1 163.5L121.1 161.7L124.1 159.9L127.1 158.1L130.1 156.2L133.1 154.2L136.1 152.2L139.1 150.2L142.1 148.0L145.1 145.9L148.1 143.6L151.1 141.3L154.1 139.0L157.1 136.5L160.2 134.1L163.2 131.5L166.2 128.9L169.2 126.2L172.2 123.4L175.2 120.6L178.2 117.6L181.2 114.6L184.2 111.5L187.2 108.4L190.2 105.1L193.2 101.8L196.2 98.3L199.2 94.8L202.2 91.2L205.2 87.5L208.2 83.6L211.2 79.7L214.2 75.7L217.2 71.5L220.2 67.3L223.2 62.9L226.2 58.4L229.3 53.8L232.3 49.1L52.0 49.1L52.0 192.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M119.2 162.9L119.2 49.1" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="232" y="244" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">ln 5</text><text x="46" y="196" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="46" y="53" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="187" y="133" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = eˣ</text><text x="142" y="42" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 5</text><text x="284" y="222" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="59" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">原式：y 從 eˣ 到 5</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 270" role="img" aria-label="交換後：x 從 0 到 ln y" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M52.0 192.3L55.0 191.3L58.0 190.3L61.0 189.3L64.0 188.2L67.0 187.2L70.0 186.0L73.0 184.9L76.0 183.7L79.0 182.5L82.0 181.3L85.0 180.0L88.1 178.7L91.1 177.4L94.1 176.0L97.1 174.6L100.1 173.1L103.1 171.6L106.1 170.1L109.1 168.5L112.1 166.9L115.1 165.2L118.1 163.5L121.1 161.7L124.1 159.9L127.1 158.1L130.1 156.2L133.1 154.2L136.1 152.2L139.1 150.2L142.1 148.0L145.1 145.9L148.1 143.6L151.1 141.3L154.1 139.0L157.1 136.5L160.2 134.1L163.2 131.5L166.2 128.9L169.2 126.2L172.2 123.4L175.2 120.6L178.2 117.6L181.2 114.6L184.2 111.5L187.2 108.4L190.2 105.1L193.2 101.8L196.2 98.3L199.2 94.8L202.2 91.2L205.2 87.5L208.2 83.6L211.2 79.7L214.2 75.7L217.2 71.5L220.2 67.3L223.2 62.9L226.2 58.4L229.3 53.8L232.3 49.1L52.0 49.1Z" fill="#dfe7f5"/><path d="M24.0 228.1H276.0M52.0 246.0V24.0" stroke="#77716a" fill="none"/><path d="M52.0 192.3L55.0 191.3L58.0 190.3L61.0 189.3L64.0 188.2L67.0 187.2L70.0 186.0L73.0 184.9L76.0 183.7L79.0 182.5L82.0 181.3L85.0 180.0L88.1 178.7L91.1 177.4L94.1 176.0L97.1 174.6L100.1 173.1L103.1 171.6L106.1 170.1L109.1 168.5L112.1 166.9L115.1 165.2L118.1 163.5L121.1 161.7L124.1 159.9L127.1 158.1L130.1 156.2L133.1 154.2L136.1 152.2L139.1 150.2L142.1 148.0L145.1 145.9L148.1 143.6L151.1 141.3L154.1 139.0L157.1 136.5L160.2 134.1L163.2 131.5L166.2 128.9L169.2 126.2L172.2 123.4L175.2 120.6L178.2 117.6L181.2 114.6L184.2 111.5L187.2 108.4L190.2 105.1L193.2 101.8L196.2 98.3L199.2 94.8L202.2 91.2L205.2 87.5L208.2 83.6L211.2 79.7L214.2 75.7L217.2 71.5L220.2 67.3L223.2 62.9L226.2 58.4L229.3 53.8L232.3 49.1L52.0 49.1L52.0 192.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M52.0 99.2L195.5 99.2" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="232" y="244" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">ln 5</text><text x="46" y="196" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="46" y="53" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">5</text><text x="187" y="133" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = eˣ</text><text x="142" y="42" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 5</text><text x="284" y="222" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="59" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">交換後：x 從 0 到 ln y</div></div></div></figure>

== 步驟
- $0\le x\le\ln5,\quad e^x\le y\le5$ :: 鉛直切片從 $y=e^x$ 走到 $y=5$。
- $y=e^x\Rightarrow x=\ln y$ :: 改寫邊界。
- $1\le y\le5,\quad0\le x\le\ln y$ :: 區域最低點在 $(0,1)$，所以 $y$ 從 $1$ 開始，不是 $0$。
- $\int_1^5\int_0^{\ln y}\frac1y\,dx\,dy=\int_1^5\frac{\ln y}y\,dy$ :: 對 $x$ 積分，$\frac1y$ 是常數。
- $u=\ln y,\ du=\frac{dy}y$：$\int_0^{\ln5}u\,du=\frac{(\ln5)^2}2$ :: 約 $1.295$。

== 驗算與錯法
**不換次序也做得出來，拿來驗算。**
$$\int_0^{\ln5}\left[\ln y\right]_{e^x}^5dx=\int_0^{\ln5}(\ln5-x)\,dx=(\ln5)^2-\frac{(\ln5)^2}2=\frac{(\ln5)^2}2$$

**常見錯法。** 把 $\frac{(\ln5)^2}2$ 寫成 $\frac{\ln5^2}2=\ln5$。平方是整個 $\ln5$ 的平方，不是 $5$ 的平方。
:::

:::exam c2-2025-q2-6a 換次序再分部積分

<figure data-fig="q6a" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 220" role="img" aria-label="原式：y 從 √x 到 2" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M48.2 175.6L48.3 173.6L48.4 171.7L48.7 169.8L49.1 167.8L49.6 165.9L50.2 163.9L50.9 162.0L51.7 160.0L52.6 158.1L53.6 156.2L54.7 154.2L56.0 152.3L57.3 150.3L58.8 148.4L60.3 146.4L62.0 144.5L63.8 142.6L65.7 140.6L67.7 138.7L69.8 136.7L72.0 134.8L74.3 132.8L76.7 130.9L79.2 128.9L81.9 127.0L84.6 125.1L87.5 123.1L90.4 121.2L93.5 119.2L96.7 117.3L100.0 115.3L103.4 113.4L106.9 111.5L110.5 109.5L114.2 107.6L118.0 105.6L121.9 103.7L126.0 101.7L130.1 99.8L134.4 97.9L138.7 95.9L143.2 94.0L147.8 92.0L152.5 90.1L157.3 88.1L162.2 86.2L167.2 84.2L172.3 82.3L177.5 80.4L182.8 78.4L188.3 76.5L193.8 74.5L199.5 72.6L205.2 70.6L211.1 68.7L217.1 66.8L223.2 64.8L229.4 62.9L235.7 60.9L242.1 59.0L48.2 59.0Z" fill="#dfe7f5"/><path d="M24.0 175.6H276.0M48.2 196.0V24.0" stroke="#77716a" fill="none"/><path d="M48.2 175.6L48.3 173.6L48.4 171.7L48.7 169.8L49.1 167.8L49.6 165.9L50.2 163.9L50.9 162.0L51.7 160.0L52.6 158.1L53.6 156.2L54.7 154.2L56.0 152.3L57.3 150.3L58.8 148.4L60.3 146.4L62.0 144.5L63.8 142.6L65.7 140.6L67.7 138.7L69.8 136.7L72.0 134.8L74.3 132.8L76.7 130.9L79.2 128.9L81.9 127.0L84.6 125.1L87.5 123.1L90.4 121.2L93.5 119.2L96.7 117.3L100.0 115.3L103.4 113.4L106.9 111.5L110.5 109.5L114.2 107.6L118.0 105.6L121.9 103.7L126.0 101.7L130.1 99.8L134.4 97.9L138.7 95.9L143.2 94.0L147.8 92.0L152.5 90.1L157.3 88.1L162.2 86.2L167.2 84.2L172.3 82.3L177.5 80.4L182.8 78.4L188.3 76.5L193.8 74.5L199.5 72.6L205.2 70.6L211.1 68.7L217.1 66.8L223.2 64.8L229.4 62.9L235.7 60.9L242.1 59.0L48.2 59.0L48.2 175.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M96.7 117.3L96.7 59.0" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="242" y="192" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="42" y="63" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="164" y="108" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = √x</text><text x="145" y="51" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 2</text><text x="284" y="170" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="55" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">原式：y 從 √x 到 2</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 220" role="img" aria-label="交換後：x 從 0 到 y²" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M48.2 175.6L48.3 173.6L48.4 171.7L48.7 169.8L49.1 167.8L49.6 165.9L50.2 163.9L50.9 162.0L51.7 160.0L52.6 158.1L53.6 156.2L54.7 154.2L56.0 152.3L57.3 150.3L58.8 148.4L60.3 146.4L62.0 144.5L63.8 142.6L65.7 140.6L67.7 138.7L69.8 136.7L72.0 134.8L74.3 132.8L76.7 130.9L79.2 128.9L81.9 127.0L84.6 125.1L87.5 123.1L90.4 121.2L93.5 119.2L96.7 117.3L100.0 115.3L103.4 113.4L106.9 111.5L110.5 109.5L114.2 107.6L118.0 105.6L121.9 103.7L126.0 101.7L130.1 99.8L134.4 97.9L138.7 95.9L143.2 94.0L147.8 92.0L152.5 90.1L157.3 88.1L162.2 86.2L167.2 84.2L172.3 82.3L177.5 80.4L182.8 78.4L188.3 76.5L193.8 74.5L199.5 72.6L205.2 70.6L211.1 68.7L217.1 66.8L223.2 64.8L229.4 62.9L235.7 60.9L242.1 59.0L48.2 59.0Z" fill="#dfe7f5"/><path d="M24.0 175.6H276.0M48.2 196.0V24.0" stroke="#77716a" fill="none"/><path d="M48.2 175.6L48.3 173.6L48.4 171.7L48.7 169.8L49.1 167.8L49.6 165.9L50.2 163.9L50.9 162.0L51.7 160.0L52.6 158.1L53.6 156.2L54.7 154.2L56.0 152.3L57.3 150.3L58.8 148.4L60.3 146.4L62.0 144.5L63.8 142.6L65.7 140.6L67.7 138.7L69.8 136.7L72.0 134.8L74.3 132.8L76.7 130.9L79.2 128.9L81.9 127.0L84.6 125.1L87.5 123.1L90.4 121.2L93.5 119.2L96.7 117.3L100.0 115.3L103.4 113.4L106.9 111.5L110.5 109.5L114.2 107.6L118.0 105.6L121.9 103.7L126.0 101.7L130.1 99.8L134.4 97.9L138.7 95.9L143.2 94.0L147.8 92.0L152.5 90.1L157.3 88.1L162.2 86.2L167.2 84.2L172.3 82.3L177.5 80.4L182.8 78.4L188.3 76.5L193.8 74.5L199.5 72.6L205.2 70.6L211.1 68.7L217.1 66.8L223.2 64.8L229.4 62.9L235.7 60.9L242.1 59.0L48.2 59.0L48.2 175.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M48.2 88.1L157.3 88.1" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="242" y="192" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="42" y="63" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="164" y="108" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = √x</text><text x="145" y="51" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">y = 2</text><text x="284" y="170" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="55" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">交換後：x 從 0 到 y²</div></div></div></figure>

== 步驟
- $0\le x\le4,\quad\sqrt x\le y\le2$ :: $\sin\frac xy$ 對 $y$ 積不出來，但對 $x$ 很容易，所以換次序。
- $0\le y\le2,\quad0\le x\le y^2$ :: $y=\sqrt x$ 改寫成 $x=y^2$，水平切片從 $y$ 軸出發。
- $\int_0^{y^2}\sin\frac xy\,dx=\left[-y\cos\frac xy\right]_{x=0}^{x=y^2}$ :: $y$ 當常數。對 $x$ 微分檢查：$-y\cdot\left(-\sin\frac xy\right)\cdot\frac1y=\sin\frac xy$。
- $=-y\cos y+y$ :: $x=y^2$ 時 $\frac xy=y$；$x=0$ 時 $\cos0=1$。
- $\int_0^2(y-y\cos y)\,dy=2-\int_0^2y\cos y\,dy$ :: $\int_0^2y\,dy=2$。
- $\int_0^2y\cos y\,dy=\left[y\sin y+\cos y\right]_0^2$ :: 分部積分，$u=y$、$dv=\cos y\,dy$。代入得 $2\sin2+\cos2-1$。
- 答案 $3-2\sin2-\cos2$ :: $2-(2\sin2+\cos2-1)$，注意 $-1$ 變成 $+1$。約 $1.598$。

== 驗算與錯法
**上下界。** 區域裡 $0\le\frac xy\le y\le2$，$\sin$ 在 $0$ 和 $1$ 之間。區域面積是 $\int_0^2y^2\,dy=\frac83$，積分在 $0$ 和 $2.67$ 之間，合理。

被積函數在 $y=0$ 沒有定義，但區域碰到 $y=0$ 只有原點一點，而且函數有界，不影響積分。

**常見錯法。** 內層寫成 $-\cos\frac xy$，漏了 $y$。用微分檢查一次就會發現。
:::

:::exam c2-2025-final-6b 兩個積分合成一個

題目要畫出 $R$ 並求值。積分的被積函數是 $1$，所以值就是面積。

<figure data-fig="f6b" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 200" role="img" aria-label="先 y：上邊界在 x = 3 換式子" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M41.5 155.3L251.5 155.3L146.5 51.6Z" fill="#dfe7f5"/><path d="M24.0 155.3H276.0M41.5 176.0V24.0" stroke="#77716a" fill="none"/><path d="M41.5 155.3L251.5 155.3L146.5 51.6L41.5 155.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M146.5 155.3L146.5 51.6" stroke="#a86b07" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M188.5 155.3L188.5 93.1" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="146" y="171" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="252" y="171" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">6</text><text x="36" y="56" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="82" y="100" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="208" y="100" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = 6 − x</text><text x="284" y="149" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="48" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">先 y：上邊界在 x = 3 換式子</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 200" role="img" aria-label="先 x：y 到 6 − y，一塊就夠" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M41.5 155.3L251.5 155.3L146.5 51.6Z" fill="#dfe7f5"/><path d="M24.0 155.3H276.0M41.5 176.0V24.0" stroke="#77716a" fill="none"/><path d="M41.5 155.3L251.5 155.3L146.5 51.6L41.5 155.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M146.5 155.3L146.5 51.6" stroke="#a86b07" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M76.5 120.7L216.5 120.7" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="146" y="171" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="252" y="171" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">6</text><text x="36" y="56" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="82" y="100" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="208" y="100" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = 6 − x</text><text x="284" y="149" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="48" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">先 x：y 到 6 − y，一塊就夠</div></div></div></figure>

== 步驟
- 第一個：$0\le x\le3,\ 0\le y\le x$ :: 直線 $y=x$ 下方的三角形，頂點 $(0,0)$、$(3,0)$、$(3,3)$。
- 第二個：$3\le x\le6,\ 0\le y\le6-x$ :: 直線 $y=6-x$ 下方的三角形，頂點 $(3,0)$、$(6,0)$、$(3,3)$。
- $R$ 是頂點 $(0,0)$、$(6,0)$、$(3,3)$ 的三角形 :: 兩塊沿 $x=3$ 接起來。
- $\int_0^3x\,dx+\int_3^6(6-x)\,dx$ :: 內層各自積出切片長度。
- $=\frac92+\left[6x-\frac{x^2}2\right]_3^6=\frac92+\left(18-\frac{27}2\right)$ :: $36-18=18$，$18-\frac92=\frac{27}2$。
- $=\frac92+\frac92=9$ :: 答案。

== 驗算與錯法
**幾何驗算。** 底 $6$、高 $3$，面積 $\frac12\cdot6\cdot3=9$。

**換次序驗算。** 水平切片從 $x=y$ 走到 $x=6-y$，一塊就夠：$\int_0^3\int_y^{6-y}dx\,dy=\int_0^3(6-2y)\,dy=18-9=9$。

**常見錯法。** 第二個積分的外層下限寫成 $0$，得到 $\int_0^6(6-x)\,dx=18$，把左邊重複算了。
:::

### 區域與體積

:::exam c2-2026-q2-7b 拋物線與直線之間

<figure data-fig="q7b" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 290" role="img" aria-label="上邊界 y = 2x，下邊界 y = x²" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M57.6 242.3L60.4 242.2L63.2 242.1L66.0 241.8L68.8 241.4L71.6 241.0L74.4 240.4L77.2 239.7L80.0 238.9L82.8 238.0L85.6 237.0L88.4 235.9L91.2 234.7L94.0 233.4L96.8 231.9L99.6 230.4L102.4 228.8L105.2 227.0L108.0 225.2L110.8 223.2L113.6 221.2L116.4 219.0L119.2 216.8L122.0 214.4L124.8 211.9L127.6 209.3L130.4 206.6L133.2 203.8L136.0 200.9L138.8 197.9L141.6 194.8L144.4 191.6L147.2 188.3L150.0 184.9L152.8 181.3L155.6 177.7L158.4 173.9L161.2 170.1L164.0 166.1L166.8 162.1L169.6 157.9L172.4 153.6L175.2 149.3L178.0 144.8L180.8 140.2L183.6 135.5L186.4 130.7L189.2 125.8L192.0 120.8L194.8 115.7L197.6 110.5L200.4 105.1L203.2 99.7L206.0 94.2L208.8 88.5L211.6 82.8L214.4 76.9L217.2 71.0L220.0 64.9L222.8 58.7L225.6 52.5Z" fill="#dfe7f5"/><path d="M24.0 242.3H276.0M57.6 266.0V24.0" stroke="#77716a" fill="none"/><path d="M40.8 240.4L44.0 241.0L47.3 241.6L50.5 241.9L53.8 242.2L57.0 242.3L60.3 242.2L63.5 242.0L66.8 241.7L70.0 241.2L73.3 240.6L76.5 239.9L79.8 239.0L83.0 237.9L86.3 236.7L89.5 235.4L92.8 234.0L96.0 232.3L99.3 230.6L102.5 228.7L105.8 226.7L109.0 224.5L112.3 222.2L115.5 219.7L118.8 217.1L122.0 214.4L125.2 211.5L128.5 208.5L131.7 205.3L135.0 202.0L138.2 198.5L141.5 194.9L144.7 191.2L148.0 187.3L151.2 183.3L154.5 179.2L157.7 174.9L161.0 170.4L164.2 165.8L167.5 161.1L170.7 156.2L174.0 151.2L177.2 146.1L180.5 140.8L183.7 135.3L187.0 129.7L190.2 124.0L193.5 118.2L196.7 112.1L200.0 106.0L203.2 99.7L206.4 93.3L209.7 86.7L212.9 80.0L216.2 73.1L219.4 66.1L222.7 59.0L225.9 51.7L229.2 44.3L232.4 36.7L235.7 29.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M49.2 251.8L242.4 33.5" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M158.4 173.9L158.4 128.4" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="226" y="258" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="52" y="56" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="181" y="163" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = x²</text><text x="129" y="143" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">y = 2x</text><text x="284" y="236" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="65" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">上邊界 y = 2x，下邊界 y = x²</div></div></div></figure>

== 步驟
- $x^2=2x\Rightarrow x(x-2)=0\Rightarrow x=0,2$ :: 找交點。不要直接約掉 $x$。
- $x=1$ 時 $1\lt2$，直線在上 :: 代一點判斷。
- $D=\{(x,y):0\le x\le2,\ x^2\le y\le2x\}$ :: 題目要求描述區域，寫成集合。
- $\iint_Dx\,dA=\int_0^2\int_{x^2}^{2x}x\,dy\,dx$ :: 鉛直切片，$dy\,dx$。
- $=\int_0^2x(2x-x^2)\,dx$ :: 內層的 $x$ 是常數，乘上切片長度。
- $=\left[\frac23x^3-\frac{x^4}4\right]_0^2$ :: 乘開後逐項積分。
- $=\frac{16}3-4=\frac43$ :: 答案。

== 驗算與錯法
**換次序驗算。** $0\le y\le4$，$\frac y2\le x\le\sqrt y$：
$$\int_0^4\frac12\left(y-\frac{y^2}4\right)dy=\frac12\left(8-\frac{16}3\right)=\frac43$$

**常見錯法。** 忘了被積函數 $x$，算成面積 $\int_0^2(2x-x^2)\,dx=\frac43$。這題兩個值剛好相同，因為區域的平均 $x$ 是 $1$。過程還是錯的，不會每題都這麼巧。
:::

:::exam c2-2026-q2-9 平面底下的體積

== 步驟
- 在長方形上 $6-x-2y\ge6-1-4=1\gt0$ :: 先確認曲面在 $xy$ 平面上方，積分才等於體積。最小值在角落 $(1,2)$。
- $V=\int_0^1\int_0^2(6-x-2y)\,dy\,dx$ :: 長方形區域，次序任選。
- $=\int_0^1\left[(6-x)y-y^2\right]_0^2dx=\int_0^1(8-2x)\,dx$ :: $2(6-x)-4=8-2x$。
- $=\left[8x-x^2\right]_0^1=7$ :: 答案。

== 驗算與錯法
**用平均值驗算。** 一次函數在長方形上的平均值等於中心點的值。中心 $\left(\frac12,1\right)$ 的高度是 $6-\frac12-2=\frac72$，乘面積 $2$ 得 $7$。

**常見錯法。** 把上下限放反，$x$ 從 $0$ 到 $2$、$y$ 從 $0$ 到 $1$，得到 $\int_0^2(5-x)\,dx=8$。內層是 $dy$，要配 $y$ 的範圍。
:::

:::exam c2-2026-final-7b 用性質簡化

== 步驟
- $0\le y\le1$ 時 $x^2ye^y\ge0$，所以 $z\ge2\gt0$ :: 曲面在 $z=0$ 上方，體積等於二重積分。
- $V=\int_{-2}^2\int_0^1(2+x^2ye^y)\,dy\,dx$ :: 底面是長方形 $-2\le x\le2$、$0\le y\le1$。
- $\int_0^1ye^y\,dy=\left[ye^y-e^y\right]_0^1=0-(-1)=1$ :: 分部積分，$u=y$、$dv=e^y\,dy$。
- $V=\int_{-2}^2(2+x^2)\,dx$ :: 內層：$2\cdot1+x^2\cdot1$。
- $=2\int_0^2(2+x^2)\,dx=2\left(4+\frac83\right)$ :: 偶函數，區間對稱。
- $=\frac{40}3$ :: 約 $13.33$。

== 驗算與錯法
**拆開驗算。** 常數項是高 $2$ 的長方體，體積 $2\cdot4=8$。另一項用性質 6：$\int_{-2}^2x^2\,dx\cdot\int_0^1ye^y\,dy=\frac{16}3\cdot1$。合計 $8+\frac{16}3=\frac{40}3$。

**常見錯法。** $\int_0^1ye^y\,dy$ 代入時漏掉下限的 $-e^0=-1$，得到 $0$。
:::

:::exam c2-2025-final-8 圓柱被斜面切開

第一卦限是 $x$、$y$、$z\ge0$。這題也可以用三重積分（14.6），二重積分已經夠用。

== 步驟
- 底面：$x\ge0,\ y\ge0,\ x^2+y^2\le1$ :: 圓柱面 $x^2+y^2=1$ 是鉛直的，決定底面的邊界。底面是四分之一圓盤。
- 高度：$z$ 從 $0$ 到 $y$ :: 底面上 $y\ge0$，所以平面 $z=y$ 在 $z=0$ 上方。
- $V=\int_0^1\int_0^{\sqrt{1-x^2}}y\,dy\,dx$ :: 鉛直切片從 $x$ 軸走到圓弧。
- $=\int_0^1\left[\frac{y^2}2\right]_0^{\sqrt{1-x^2}}dx=\int_0^1\frac{1-x^2}2\,dx$ :: 平方之後根號消失。
- $=\frac12\left(1-\frac13\right)=\frac13$ :: 答案。

== 驗算與錯法
**極座標驗算。** $\int_0^{\pi/2}\int_0^1(r\sin\theta)\,r\,dr\,d\theta=\int_0^{\pi/2}\sin\theta\,d\theta\cdot\int_0^1r^2\,dr=1\cdot\frac13$。

**常見錯法。** 把圓柱面當成被積函數，寫 $z=\sqrt{1-x^2-y^2}$。那是球面。圓柱面的方程式沒有 $z$，它只用來決定底面。
:::

### 極座標

:::exam c2-2026-final-7c 四分之一圓盤

== 步驟
- $0\le r\le2,\quad0\le\theta\le\frac\pi2$ :: 半徑 $2$，第一象限。
- $(x^2+y^2)\,dA=r^2\cdot r\,dr\,d\theta=r^3\,dr\,d\theta$ :: 被積函數給 $r^2$，面積元素給 $r$。
- $\int_0^{\pi/2}\int_0^2r^3\,dr\,d\theta=\frac\pi2\cdot\left[\frac{r^4}4\right]_0^2$ :: 上下限都是常數，內層與 $\theta$ 無關。
- $=\frac\pi2\cdot4=2\pi$ :: 答案。

== 驗算與錯法
**合理性檢查。** 面積是 $\pi$，所以 $x^2+y^2$ 的平均值是 $2$，在 $0$ 和 $4$ 之間，合理。

**常見錯法。** 漏掉 $r$，得到 $\frac\pi2\cdot\frac83=\frac{4\pi}3$。
:::

:::exam c2-2026-q2-7c 四分之一圓環

== 步驟
- $1\le r\le2,\quad0\le\theta\le\frac\pi2$ :: $x^2+y^2=4$ 的半徑是 $2$。
- $\int_0^{\pi/2}\int_1^2r^2\cdot r\,dr\,d\theta$ :: $x^2+y^2=r^2$，$dA=r\,dr\,d\theta$。
- $=\frac\pi2\cdot\left[\frac{r^4}4\right]_1^2=\frac\pi2\cdot\frac{16-1}4$ :: 內層與 $\theta$ 無關，直接乘上角度範圍的長度。
- $=\frac{15\pi}8$ :: 約 $5.89$。

== 驗算與錯法
**用上一題驗算。** 半徑 $2$ 的四分之一圓盤是 $2\pi$，半徑 $1$ 的是 $\frac\pi2\cdot\frac14=\frac\pi8$，相減得 $\frac{15\pi}8$。

**常見錯法。** 內層下限寫成 $0$，把中間的洞也算進去，變成上一題的 $2\pi$。
:::

:::exam c2-2025-final-6c 代換 $u=r^2$

== 步驟
- $2\le r\le3,\quad0\le\theta\le\frac\pi2$ :: 第一象限的四分之一圓環。
- $\int_0^{\pi/2}\int_2^3\sin(r^2)\,r\,dr\,d\theta$ :: 換被積函數，乘上 $r$。
- $u=r^2,\quad du=2r\,dr$ :: $r=2$ 時 $u=4$，$r=3$ 時 $u=9$。面積元素的 $r$ 讓代換成立。
- $\int_2^3r\sin(r^2)\,dr=\frac12\int_4^9\sin u\,du$ :: 等於 $\frac12(\cos4-\cos9)$。
- $\frac\pi2\cdot\frac12(\cos4-\cos9)=\frac\pi4(\cos4-\cos9)$ :: 乘上角度範圍 $\frac\pi2$。約 $0.202$。

== 驗算與錯法
**數值檢查。** 角度用弧度：$\cos4\approx-0.6536$，$\cos9\approx-0.9111$，差是 $0.2575$，乘 $\frac\pi4$ 得 $0.202$。被積函數在這個範圍有正有負，所以答案很小是合理的。

**常見錯法。** 換成 $u$ 之後上下限還是 $2$ 和 $3$。代換時上下限要一起換。
:::

:::exam c2-2025-q2-6b 先認出區域

== 步驟
- $0\le x\le2,\quad0\le y\le\sqrt{4-x^2}$ :: 切片從 $x$ 軸走到上半圓 $x^2+y^2=4$。
- 第一象限的四分之一圓盤：$0\le r\le2,\ 0\le\theta\le\frac\pi2$ :: $x\ge0$、$y\ge0$。
- $\int_0^{\pi/2}\int_0^2\cos(r)\,r\,dr\,d\theta$ :: $\sqrt{x^2+y^2}=r$，因為 $r\ge0$。
- $\int_0^2r\cos r\,dr=\left[r\sin r+\cos r\right]_0^2$ :: 分部積分，$u=r$、$dv=\cos r\,dr$。這次的 $r$ 不是給代換用，而是分部積分的一部分。
- $=2\sin2+\cos2-1$ :: 下限 $r=0$ 給 $\cos0=1$，要減掉。
- $\frac\pi2(2\sin2+\cos2-1)$ :: 乘上 $\frac\pi2$。約 $0.632$。

== 驗算與錯法
**微分檢查。** $\frac d{dr}(r\sin r+\cos r)=\sin r+r\cos r-\sin r=r\cos r$。

**上下界。** $r$ 從 $0$ 到 $2$，$\cos r$ 從 $1$ 降到 $-0.416$，面積是 $\pi$。外圈面積大但函數值是負的，所以總和遠小於 $\pi$，$0.632$ 合理。

**常見錯法。** 上下限直接照抄，寫成 $\int_0^2\int_0^{\sqrt{4-x^2}}\cos(r)\,r\,dr\,d\theta$。上下限也要換成 $r$、$\theta$ 的範圍。
:::

:::exam c2-2024-q2-5b 直線邊界的區域

<figure data-fig="q5b" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 340 326" role="img" aria-label="射線從 x = 1 進入，從 x = 3 離開" style="width:100%;max-width:380px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M123.7 273.5L266.1 273.5L266.1 59.6L123.7 202.2Z" fill="#dfe7f5"/><path d="M24.0 273.5H316.0M52.5 302.0V24.0" stroke="#77716a" fill="none"/><path d="M123.7 273.5L266.1 273.5L266.1 59.6L123.7 202.2L123.7 273.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M52.5 273.5L123.7 202.2" stroke="#77716a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M52.5 273.5L123.7 239.1" stroke="#77716a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M123.7 239.1L266.1 170.2" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="124" y="289" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="266" y="289" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="46" y="64" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="158" y="265" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">r = sec θ</text><text x="260" y="243" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">r = 3 sec θ</text><text x="180" y="132" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/4</text><text x="324" y="267" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="59" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">射線從 x = 1 進入，從 x = 3 離開</div></div></div></figure>

== 步驟
- $1\le x\le3,\quad0\le y\le x$ :: 夾在 $x=1$、$x=3$ 之間，$x$ 軸和 $y=x$ 之間的梯形。
- $y=0\Rightarrow\theta=0$，$y=x\Rightarrow\theta=\frac\pi4$ :: 兩條過原點的直線決定角度範圍。
- $x=1\Rightarrow r=\sec\theta$，$x=3\Rightarrow r=3\sec\theta$ :: $r\cos\theta=1$ 和 $r\cos\theta=3$。
- $\int_0^{\pi/4}\int_{\sec\theta}^{3\sec\theta}\frac1r\cdot r\,dr\,d\theta$ :: $\frac1{\sqrt{x^2+y^2}}=\frac1r$，和面積元素的 $r$ 約掉。
- $=\int_0^{\pi/4}(3\sec\theta-\sec\theta)\,d\theta=2\int_0^{\pi/4}\sec\theta\,d\theta$ :: 內層的被積函數是 $1$，只剩長度。
- $=2\left[\ln\lvert\sec\theta+\tan\theta\rvert\right]_0^{\pi/4}$ :: $\sec\theta$ 的積分（5.7）。
- $=2\ln(\sqrt2+1)$ :: $\sec\frac\pi4=\sqrt2$、$\tan\frac\pi4=1$，下限是 $\ln1=0$。約 $1.763$。

== 驗算與錯法
**用原次序驗算。** 固定 $x$，令 $y=x\tan t$，內層是 $\int_0^{\pi/4}\frac{x\sec^2t}{x\sec t}\,dt=\ln(\sqrt2+1)$，與 $x$ 無關。外層乘上 $3-1=2$，得 $2\ln(\sqrt2+1)$。

**常見錯法。** 把 $x=1$、$x=3$ 寫成 $r=1$、$r=3$。那是圓弧。固定 $x$ 是鉛直線，極座標方程式是 $r=\sec\theta$、$r=3\sec\theta$。
:::

:::exam c2-2024-final-6 不從 $\theta=0$ 開始的扇形

<figure data-fig="f6" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem 0"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 283" role="img" aria-label="夾在 y 軸與 y = x 之間的扇形" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M57.6 233.8L176.4 115.1L175.6 114.4L174.8 113.6L174.0 112.8L173.2 112.1L172.4 111.3L171.6 110.6L170.8 109.8L170.0 109.1L169.2 108.3L168.4 107.6L167.5 106.9L166.7 106.2L165.9 105.5L165.0 104.8L164.2 104.1L163.3 103.4L162.5 102.7L161.6 102.0L160.7 101.3L159.9 100.7L159.0 100.0L158.1 99.3L157.2 98.7L156.3 98.0L155.5 97.4L154.6 96.7L153.7 96.1L152.8 95.5L151.8 94.9L150.9 94.3L150.0 93.6L149.1 93.0L148.2 92.4L147.2 91.9L146.3 91.3L145.4 90.7L144.4 90.1L143.5 89.6L142.6 89.0L141.6 88.5L140.6 87.9L139.7 87.4L138.7 86.8L137.8 86.3L136.8 85.8L135.8 85.3L134.8 84.8L133.9 84.3L132.9 83.8L131.9 83.3L130.9 82.8L129.9 82.3L128.9 81.8L127.9 81.4L126.9 80.9L125.9 80.5L124.9 80.0L123.9 79.6L122.9 79.2L121.9 78.7L120.9 78.3L119.9 77.9L118.8 77.5L117.8 77.1L116.8 76.7L115.7 76.3L114.7 76.0L113.7 75.6L112.6 75.2L111.6 74.9L110.6 74.5L109.5 74.2L108.5 73.8L107.4 73.5L106.4 73.2L105.3 72.9L104.3 72.6L103.2 72.3L102.1 72.0L101.1 71.7L100.0 71.4L99.0 71.1L97.9 70.9L96.8 70.6L95.7 70.3L94.7 70.1L93.6 69.9L92.5 69.6L91.5 69.4L90.4 69.2L89.3 69.0L88.2 68.8L87.1 68.6L86.1 68.4L85.0 68.2L83.9 68.0L82.8 67.9L81.7 67.7L80.6 67.5L79.5 67.4L78.4 67.3L77.3 67.1L76.3 67.0L75.2 66.9L74.1 66.8L73.0 66.7L71.9 66.6L70.8 66.5L69.7 66.4L68.6 66.3L67.5 66.3L66.4 66.2L65.3 66.1L64.2 66.1L63.1 66.1L62.0 66.0L60.9 66.0L59.8 66.0L58.7 66.0L57.6 66.0Z" fill="#dfe7f5"/><path d="M24.0 233.8H276.0M57.6 259.0V24.0" stroke="#77716a" fill="none"/><path d="M57.6 233.8L176.4 115.1L175.6 114.4L174.8 113.6L174.0 112.8L173.2 112.1L172.4 111.3L171.6 110.6L170.8 109.8L170.0 109.1L169.2 108.3L168.4 107.6L167.5 106.9L166.7 106.2L165.9 105.5L165.0 104.8L164.2 104.1L163.3 103.4L162.5 102.7L161.6 102.0L160.7 101.3L159.9 100.7L159.0 100.0L158.1 99.3L157.2 98.7L156.3 98.0L155.5 97.4L154.6 96.7L153.7 96.1L152.8 95.5L151.8 94.9L150.9 94.3L150.0 93.6L149.1 93.0L148.2 92.4L147.2 91.9L146.3 91.3L145.4 90.7L144.4 90.1L143.5 89.6L142.6 89.0L141.6 88.5L140.6 87.9L139.7 87.4L138.7 86.8L137.8 86.3L136.8 85.8L135.8 85.3L134.8 84.8L133.9 84.3L132.9 83.8L131.9 83.3L130.9 82.8L129.9 82.3L128.9 81.8L127.9 81.4L126.9 80.9L125.9 80.5L124.9 80.0L123.9 79.6L122.9 79.2L121.9 78.7L120.9 78.3L119.9 77.9L118.8 77.5L117.8 77.1L116.8 76.7L115.7 76.3L114.7 76.0L113.7 75.6L112.6 75.2L111.6 74.9L110.6 74.5L109.5 74.2L108.5 73.8L107.4 73.5L106.4 73.2L105.3 72.9L104.3 72.6L103.2 72.3L102.1 72.0L101.1 71.7L100.0 71.4L99.0 71.1L97.9 70.9L96.8 70.6L95.7 70.3L94.7 70.1L93.6 69.9L92.5 69.6L91.5 69.4L90.4 69.2L89.3 69.0L88.2 68.8L87.1 68.6L86.1 68.4L85.0 68.2L83.9 68.0L82.8 67.9L81.7 67.7L80.6 67.5L79.5 67.4L78.4 67.3L77.3 67.1L76.3 67.0L75.2 66.9L74.1 66.8L73.0 66.7L71.9 66.6L70.8 66.5L69.7 66.4L68.6 66.3L67.5 66.3L66.4 66.2L65.3 66.1L64.2 66.1L63.1 66.1L62.0 66.0L60.9 66.0L59.8 66.0L58.7 66.0L57.6 66.0L57.6 233.8" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M225.6 233.8L225.6 231.6L225.5 229.4L225.5 227.2L225.4 225.0L225.2 222.8L225.1 220.7L224.9 218.5L224.7 216.3L224.4 214.1L224.2 211.9L223.9 209.7L223.5 207.6L223.2 205.4L222.8 203.2L222.4 201.1L221.9 198.9L221.5 196.8L221.0 194.6L220.4 192.5L219.9 190.4L219.3 188.3L218.7 186.1L218.0 184.0L217.4 182.0L216.7 179.9L216.0 177.8L215.2 175.7L214.4 173.7L213.6 171.6L212.8 169.6L212.0 167.6L211.1 165.5L210.2 163.5L209.2 161.6L208.3 159.6L207.3 157.6L206.3 155.7L205.2 153.7L204.2 151.8L203.1 149.9L202.0 148.0L200.8 146.1L199.7 144.3L198.5 142.4L197.3 140.6L196.1 138.7L194.8 136.9L193.5 135.2L192.2 133.4L190.9 131.6L189.5 129.9L188.2 128.2L186.8 126.5L185.3 124.8L183.9 123.1L182.4 121.5L181.0 119.9L179.5 118.3L177.9 116.7L176.4 115.1L174.8 113.6L173.2 112.1L171.6 110.6L170.0 109.1L168.4 107.6L166.7 106.2L165.0 104.8L163.3 103.4L161.6 102.0L159.9 100.7L158.1 99.3L156.3 98.0L154.6 96.7L152.8 95.5L150.9 94.3L149.1 93.0L147.2 91.9L145.4 90.7L143.5 89.6L141.6 88.5L139.7 87.4L137.8 86.3L135.8 85.3L133.9 84.3L131.9 83.3L129.9 82.3L127.9 81.4L125.9 80.5L123.9 79.6L121.9 78.7L119.9 77.9L117.8 77.1L115.7 76.3L113.7 75.6L111.6 74.9L109.5 74.2L107.4 73.5L105.3 72.9L103.2 72.3L101.1 71.7L99.0 71.1L96.8 70.6L94.7 70.1L92.5 69.6L90.4 69.2L88.2 68.8L86.1 68.4L83.9 68.0L81.7 67.7L79.5 67.4L77.3 67.1L75.2 66.9L73.0 66.7L70.8 66.5L68.6 66.3L66.4 66.2L64.2 66.1L62.0 66.0L59.8 66.0L57.6 66.0" stroke="#77716a" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M57.6 233.8L126.2 80.6" stroke="#c0392b" stroke-width="7" fill="none" opacity=".85"/><text x="176" y="250" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">√2/2</text><text x="52" y="70" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="156" y="156" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y = x</text><text x="129" y="70" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">x² + y² = 1</text><text x="284" y="228" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="65" y="30" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">夾在 y 軸與 y = x 之間的扇形</div></div></div></figure>

== 步驟
- $0\le x\le\frac{\sqrt2}2,\quad x\le y\le\sqrt{1-x^2}$ :: 鉛直切片從直線 $y=x$ 走到單位圓。
- 交點：$x=\sqrt{1-x^2}\Rightarrow x=\frac{\sqrt2}2$ :: 正好是外層上限，所以沒有第三條邊。
- 區域在 $y=x$ 上方、$y$ 軸右方：$\frac\pi4\le\theta\le\frac\pi2,\ 0\le r\le1$ :: $y=x$ 是 $\theta=\frac\pi4$，$y$ 軸是 $\theta=\frac\pi2$。
- $\int_{\pi/4}^{\pi/2}\int_0^1\sqrt{1-r^2}\;r\,dr\,d\theta$ :: $1-x^2-y^2=1-r^2$。
- $u=1-r^2$：$\int_0^1\sqrt{1-r^2}\;r\,dr=\frac12\int_0^1u^{1/2}\,du=\frac13$ :: $du=-2r\,dr$，負號用來對調上下限。
- $\left(\frac\pi2-\frac\pi4\right)\cdot\frac13=\frac\pi{12}$ :: 約 $0.262$。

== 驗算與錯法
**幾何驗算。** $z=\sqrt{1-x^2-y^2}$ 是單位球的上半部。上半球體積是 $\frac{2\pi}3$，角度 $\frac\pi4$ 佔全圈的 $\frac18$，$\frac{2\pi}3\cdot\frac18=\frac\pi{12}$。

**常見錯法。** $\theta$ 寫成 $0$ 到 $\frac\pi4$。那是直線 $y=x$ 下方的扇形。這題因為被積函數只和 $r$ 有關，答案剛好相同，但區域錯了。
:::

:::exam c2-2026-final-7d 圓柱上的斜面

== 步驟
- 底面：第一象限的四分之一圓盤，$0\le r\le2,\ 0\le\theta\le\frac\pi2$ :: 圓柱 $x^2+y^2=4$ 決定底面，第一卦限給 $x\ge0$、$y\ge0$。
- $y=2z\Rightarrow z=\frac y2=\frac{r\sin\theta}2$ :: 這是立體的上表面，下表面是 $z=0$。
- $V=\int_0^{\pi/2}\int_0^2\frac{r\sin\theta}2\cdot r\,dr\,d\theta$ :: 高度乘面積元素。
- $=\frac12\int_0^{\pi/2}\sin\theta\,d\theta\cdot\int_0^2r^2\,dr$ :: 上下限是常數，函數可以拆成乘積。
- $=\frac12\cdot1\cdot\frac83=\frac43$ :: 答案。

== 驗算與錯法
**直角座標驗算。** $\int_0^2\int_0^{\sqrt{4-x^2}}\frac y2\,dy\,dx=\int_0^2\frac{4-x^2}4\,dx=\frac14\left(8-\frac83\right)=\frac43$。

**常見錯法。** 把 $y=2z$ 解成 $z=2y$，得到 $\frac{16}3$，是正確答案的四倍。
:::

## 建議習題 {#homework}

課本：Larson《Calculus》第 12 版，這三節的題號和第 11 版相同。題目請看課本，這裡只列老師指定的題號。

| 節 | 題號 | 主要練習 |
|---|---|---|
| 14.1 | 3, 7, 15, 17, 19, 25, 29, 37, 39, 41, 45, 53, 61, 63, 65 | 逐次積分、面積、交換次序 |
| 14.2 | 7, 11, 13, 15, 23, 25, 31, 47, 49, 53 | 二重積分、體積、平均值 |
| 14.3 | 7, 9, 13, 17, 21, 25, 29, 33, 37, 63 | 極座標積分、換座標、面積與體積 |

每題先畫區域，標出一條切片和它的兩個端點，再寫積分。

## 速查表 {#cheat}

| 要做什麼 | 式子 | 別忘了 |
|---|---|---|
| 面積 | $\iint_R1\,dA$ | 上減下、右減左 |
| 體積（曲面在上） | $\iint_Rf\,dA$ | 確認 $f\ge0$ |
| 兩曲面之間 | $\iint_R(\text{上}-\text{下})\,dA$ | $R$ 由兩個 $z$ 相等求得 |
| 平均值 | $\frac1A\iint_Rf\,dA$ | 除以面積 |
| 拆成乘積 | $\int_a^bg\,dx\cdot\int_c^dh\,dy$ | 長方形，而且 $f=g(x)h(y)$ |
| 直接寫 $0$ | $\iint_Rf\,dA=0$ | 區域對稱，而且函數是奇的 |
| 極座標 | $\iint f(r\cos\theta,r\sin\theta)\,r\,dr\,d\theta$ | 乘 $r$；$r\ge0$；只掃一次 |

| 次序 | 切片 | 內層上下限 | 外層上下限 |
|---|---|---|---|
| $dy\,dx$ | 鉛直，由下往上 | $x$ 的函數 | 常數 |
| $dx\,dy$ | 水平，由左往右 | $y$ 的函數 | 常數 |
| $dr\,d\theta$ | 射線，由內往外 | $\theta$ 的函數 | 常數 |
| $d\theta\,dr$ | 圓弧，逆時針 | $r$ 的函數 | 常數 |

:::quiz 綜合
要計算 $\int_0^1\int_0^{\sqrt{1-y^2}}e^{x^2+y^2}\,dx\,dy$，最好的做法是什麼？
- [ ] 交換成 $dy\,dx$ :: 換次序後內層是 $\int e^{x^2+y^2}\,dy$，一樣積不出來。
- [ ] 用性質 6 拆成 $\int e^{x^2}\,dx\cdot\int e^{y^2}\,dy$ :: 區域是四分之一圓盤，不是長方形，不能拆。
- [x] 換成極座標 :: 對。變成 $\int_0^{\pi/2}\int_0^1e^{r^2}r\,dr\,d\theta=\frac{\pi(e-1)}4$。
- [ ] 用對稱性寫 $0$ :: 被積函數處處是正的，積分不可能是 $0$。
:::

:::quiz 綜合
$\iint_R(3+x)\,dA$，$R$ 是圓盤 $x^2+y^2\le4$。最快的正確算法是哪一個？
- [ ] 區域對稱，所以答案是 $0$ :: 只有奇的部分會抵消。常數 $3$ 是偶的，不會消失。
- [x] $\iint_Rx\,dA=0$，剩下 $3$ 乘面積，得 $12\pi$ :: 對。$x$ 是奇的，$R$ 對 $y$ 軸對稱；面積是 $4\pi$。
- [ ] 只算右半邊再乘 $2$ :: $3+x$ 不是偶函數，左右兩側不相等。
- [ ] $\int_0^{2\pi}\int_0^2(3+r\cos\theta)\,dr\,d\theta=12\pi$ :: 漏掉 $r$。這個值剛好也是 $12\pi$，但算法是錯的，半徑換成 $3$ 就會不同。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。

:::cards
- 逐次積分 iterated integral :: 先對一個變數積分，再對另一個積分
- 積分區域 region of integration :: 內外層上下限合起來畫出的平面區域
- 內層上下限可以含什麼？ :: 只能含外層變數，不能含正在積的變數
- 外層上下限 :: 一定是常數
- 鉛直單純 vertically simple :: $a\le x\le b$，$g_1(x)\le y\le g_2(x)$，次序 $dy\,dx$
- 水平單純 horizontally simple :: $c\le y\le d$，$h_1(y)\le x\le h_2(y)$，次序 $dx\,dy$
- 用二重積分表示面積 :: $A=\iint_R1\,dA$
- 交換次序的步驟 :: 寫不等式、畫區域、換方向重讀邊界、檢查外層是常數
- 內分割 inner partition :: 完全落在 $R$ 裡的那些長方形
- 範數 $\lVert\Delta\rVert$ :: 所有格子中最長的對角線長度
- 二重積分 double integral :: $\lim_{\lVert\Delta\rVert\to0}\sum f(x_i,y_i)\,\Delta A_i$
- 二重積分何時等於體積？ :: $f\ge0$ 時
- 富比尼定理 Fubini's Theorem :: $f$ 連續、$R$ 單純時，二重積分等於逐次積分
- 截面積函數 $A(x)$ :: 內層積分的結果，固定 $x$ 切出的面積
- 可以拆成兩個單積分相乘的條件 :: 長方形區域，而且 $f=g(x)h(y)$
- 平均值 average value :: $\frac1A\iint_Rf\,dA$
- 對稱性寫 $0$ 的兩個條件（$f$ 可積） :: 區域對稱，而且函數在兩側差一個負號
- 極座標的面積元素 :: $dA=r\,dr\,d\theta$
- 為什麼有 $r$？ :: 小塊的弧長是 $r\,\Delta\theta$，越遠越寬
- $r$ 單純與 $\theta$ 單純 :: 沿射線先積 $r$；沿圓弧先積 $\theta$
- 直線 $x=a$ 的極座標式 :: $r=a\sec\theta$
- $\int_0^{\pi/2}\cos^4\theta\,d\theta$ :: $\frac{3\pi}{16}$
:::
