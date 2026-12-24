**學完這一頁，你會做這些事**

- 畫出變數之間的樹狀圖，不背公式就寫出連鎖律，並算出 $\frac{dw}{dt}$、$\frac{\partial w}{\partial s}$。
- 用 $-\frac{F_x}{F_y}$ 做隱微分，並說得出哪些點不能用。
- 算任意方向的變化率 $D_{\mathbf u}f=\nabla f\cdot\mathbf u$，記得先把方向單位化。
- 用梯度回答「往哪裡走升得最快、多快」，以及「等高線的法向量是什麼」。
- 寫出曲面 $F(x,y,z)=0$ 的切平面、法線，還有兩張曲面交線的切線。

**怎麼讀。** 這三節其實是同一個公式的三種用法。13.5 的連鎖律是工具。把它用在一條直線上，得到 13.6 的方向導數。把它用在等高線或曲面上的曲線，得到「梯度垂直」，這就是 13.7 的切平面。例題先按「遮住，自己先算」，寫完一行再對。

**先檢查先備知識。** 卡住的那一題，先補起來再往下讀。

:::qa 1. $f(x,y)=x^2y-y^2$，求 $f_x$ 和 $f_y$。
$f_x=2xy$，$f_y=x^2-2y$。對 $x$ 微分時 $y$ 當常數，對 $y$ 微分時 $x$ 當常數。做不出來，先回去讀 [13.3 偏導數](partial.html)。
:::
:::qa 2. $\frac{d}{dt}\sin(t^2)$ 是多少？
$2t\cos(t^2)$。先微分外層得 $\cos(t^2)$，再乘內層的導數 $2t$。這是單變數的連鎖律（2.4 節），13.5 把它推廣到多個變數。
:::
:::qa 3. $\langle3,-4\rangle$ 的長度是多少？和它同方向的單位向量呢？
長度 $\sqrt{3^2+(-4)^2}=5$。單位向量是 $\left\langle\frac35,-\frac45\right\rangle$，也就是每個分量除以長度。13.6 每一題都要做這個動作。
:::
:::qa 4. 兩個非零向量的內積是 $0$，代表什麼？
代表互相垂直，因為 $\mathbf a\cdot\mathbf b=\lVert\mathbf a\rVert\lVert\mathbf b\rVert\cos\phi$，內積為 $0$ 就是 $\cos\phi=0$，$\phi=90^\circ$。整頁的「垂直」都用這個檢查（11.3 節）。
:::
:::qa 5. 通過 $(1,2,3)$、法向量是 $\langle4,5,6\rangle$ 的平面方程式？
$4(x-1)+5(y-2)+6(z-3)=0$。平面上任一點和 $(1,2,3)$ 連成的向量，都和法向量垂直（11.5 節）。13.7 只是告訴你怎麼找到法向量。
:::

## 連鎖律與隱微分 {#s135 13.5}

:::why
引擎壓縮行程時，汽缸裡的氣體體積 $V$ 在縮小，溫度 $T$ 在升高。對質量固定的理想氣體，$P=\frac{mRT}{V}$，壓力同時受兩件事影響。想知道壓力**每秒**升多少，就要把「溫度造成的」和「體積造成的」兩份加起來：
$$\frac{dP}{dt}=\frac{\partial P}{\partial T}\frac{dT}{dt}+\frac{\partial P}{\partial V}\frac{dV}{dt}$$
這就是多變數的連鎖律。
:::

:::video 13.5
:::

### 直覺：每條路徑貢獻一份，全部加起來

假設 $w=f(x,y)$，而 $x$、$y$ 都隨時間 $t$ 變。$t$ 前進一小段 $\Delta t$ 時：

- $x$ 大約變了 $\frac{dx}{dt}\Delta t$，讓 $w$ 變了大約 $\frac{\partial w}{\partial x}\cdot\frac{dx}{dt}\Delta t$。
- $y$ 大約變了 $\frac{dy}{dt}\Delta t$，讓 $w$ 變了大約 $\frac{\partial w}{\partial y}\cdot\frac{dy}{dt}\Delta t$。

兩份相加，除以 $\Delta t$，就是連鎖律。畫成樹狀圖更好記：$w$ 在最上面，中間是 $x,y$，最下面是 $t$。**同一條路徑上的導數相乘，不同路徑相加。**

:::predict 壓力 $P=100$ kPa、溫度 $T=300$ K、體積 $V=1$ L。溫度每秒升 $2$ K，體積每秒減 $0.01$ L。壓力每秒升多少？溫度和體積哪個影響大？
由 $P=\frac{mRT}V$ 得 $\frac{\partial P}{\partial T}=\frac{mR}V=\frac PT$，$\frac{\partial P}{\partial V}=-\frac{mRT}{V^2}=-\frac PV$。
$$\frac{dP}{dt}=\frac{100}{300}(2)+\left(-\frac{100}{1}\right)(-0.01)\approx0.667+1=1.667\ \text{kPa/s}$$
體積的貢獻是 $1$，比溫度的 $0.667$ 大。注意 $V$ 在減少，$\frac{dV}{dt}$ 是負的，負負得正。
:::

:::widget gradient_tree 選路徑，看總和
按「經過 x 的路徑」「經過 y 的路徑」決定要加哪幾條。少加一條，下面會告訴你差多少。試三件事：例 1 在 $t=0$ 時只選 $y$ 就碰巧對了，把 $t$ 移到 $1$ 再看；切到例 4，換成對 $t$ 微分，看下段的導數怎麼換；切到例 5，數一數要加幾條。
:::

:::theorem 13.6（連鎖律，一個自變數 Chain Rule: one independent variable）
設 $w=f(x,y)$，$f$ 是 $x$、$y$ 的可微函數。若 $x=g(t)$、$y=h(t)$ 都是 $t$ 的可微函數，則 $w$ 是 $t$ 的可微函數，且
$$\frac{dw}{dt}=\frac{\partial w}{\partial x}\frac{dx}{dt}+\frac{\partial w}{\partial y}\frac{dy}{dt}$$
:::

兩個條件，少了會怎樣：

- **$f$ 可微**：只有偏導數存在還不夠。取 $f(x,y)=\frac{x^2y}{x^2+y^2}$、$f(0,0)=0$，在原點 $f_x=f_y=0$。走 $x=t,\ y=t$，$w=\frac{t^3}{2t^2}=\frac t2$，真正的 $\frac{dw}{dt}=\frac12$，公式卻給 $0\cdot1+0\cdot1=0$。$f$ 在原點不可微，公式失效。實際做題時，只要 $f_x$、$f_y$ 連續，$f$ 就可微（定理 13.4）。
- **$g$、$h$ 可微**：不然 $\frac{dx}{dt}$、$\frac{dy}{dt}$ 根本不存在。

**記號要分清楚。** $w$ 最後只剩一個自變數 $t$，所以寫 $\frac{dw}{dt}$，用直的 $d$。$w$ 對 $x$ 時還有 $y$ 在，寫 $\frac{\partial w}{\partial x}$，用彎的 $\partial$。

:::proof 為什麼成立
給 $t$ 一個增量 $\Delta t$，$x$、$y$ 的增量是 $\Delta x$、$\Delta y$。$f$ 可微，所以
$$\Delta w=\frac{\partial w}{\partial x}\Delta x+\frac{\partial w}{\partial y}\Delta y+\varepsilon_1\Delta x+\varepsilon_2\Delta y,$$
其中 $(\Delta x,\Delta y)\to(0,0)$ 時 $\varepsilon_1,\varepsilon_2\to0$。兩邊除以 $\Delta t$，令 $\Delta t\to0$。$g$、$h$ 可微所以連續，$\Delta x,\Delta y\to0$，後兩項變成 $0\cdot\frac{dx}{dt}+0\cdot\frac{dy}{dt}=0$，剩下前兩項就是公式。
:::

:::example ch13/13.5/1 一個自變數的連鎖律
設 $w=x^2y-y^2$，其中 $x=\sin t$、$y=e^t$。求 $t=0$ 時的 $\frac{dw}{dt}$。

== 步驟
- $\frac{\partial w}{\partial x}=2xy,\quad\frac{\partial w}{\partial y}=x^2-2y$ :: 樹的上段。對 $x$ 微分時 $y$ 當常數，對 $y$ 微分時 $x$ 當常數。
- $\frac{dx}{dt}=\cos t,\quad\frac{dy}{dt}=e^t$ :: 樹的下段，都是單變數微分。
- $\frac{dw}{dt}=2xy\cos t+(x^2-2y)e^t$ :: 定理 13.6：每條路徑相乘，兩條相加。$f$ 是多項式，偏導數連續，所以可微，定理可以用。
- $t=0:\quad x=\sin0=0,\quad y=e^0=1$ :: 只要一點的值，可以先算出那一點的 $x$、$y$，不必先把式子展開。
- $\left.\frac{dw}{dt}\right|_{t=0}=2(0)(1)(1)+(0^2-2\cdot1)(1)$ :: 把 $x=0,\ y=1,\ \cos0=1,\ e^0=1$ 代進去。
- $=0+(-2)=-2$ :: $x$ 那條路徑貢獻 $0$，$y$ 那條貢獻 $-2$。

== 圖形與意義
$t$ 是時間，$(x,y)=(\sin t,e^t)$ 是平面上移動的點，$w$ 是那一點的高度。$t=0$ 時點在 $(0,1)$，速度是 $\langle1,1\rangle$，往右上走。$f$ 在這點對 $x$ 的斜率是 $0$，對 $y$ 的斜率是 $-2$，所以高度正以每單位時間 $2$ 的速率下降。

想把答案寫成 $t$ 的函數，就把 $x=\sin t$、$y=e^t$ 代進第三步：
$$\frac{dw}{dt}=2e^t\sin t\cos t+e^t\sin^2t-2e^{2t}$$

== 驗算與錯法
**換方法。** 先代入再微分：$w=\sin^2t\cdot e^t-e^{2t}$，所以 $\frac{dw}{dt}=2\sin t\cos t\,e^t+\sin^2t\,e^t-2e^{2t}$。$t=0$ 時是 $0+0-2=-2$，相同。

**數值。** $w(0.01)\approx-1.02010$，$w(-0.01)\approx-0.98010$，差商 $\frac{-1.02010-(-0.98010)}{0.02}\approx-2.000$。

**常見錯法一。** 寫成 $\frac{dw}{dt}=2xy+(x^2-2y)$，忘了乘 $\frac{dx}{dt}$、$\frac{dy}{dt}$。在 $t=0$ 碰巧也得到 $-2$，因為兩個導數剛好都是 $1$。換 $t=1$ 就錯了。

**常見錯法二。** 把 $\frac{dy}{dt}=e^t$ 誤寫成 $te^{t-1}$。底數是常數 $e$、變數在指數，不能用冪次法則。
:::

:::supp 推廣到 $n$ 個中間變數
如果 $w=f(x_1,x_2,\dots,x_n)$ 可微，每個 $x_i$ 都是 $t$ 的可微函數，那麼
$$\frac{dw}{dt}=\frac{\partial w}{\partial x_1}\frac{dx_1}{dt}+\frac{\partial w}{\partial x_2}\frac{dx_2}{dt}+\cdots+\frac{\partial w}{\partial x_n}\frac{dx_n}{dt}$$
有幾個中間變數，就有幾項。六軸機械手臂末端的位置由六個關節角決定，末端每個座標的速度都是六項相加。
:::

:::quiz 13.5 觀念
$w=f(x,y,z)$，$x$、$y$、$z$ 都是 $t$ 的函數。$\frac{dw}{dt}$ 有幾項相加？
- [ ] $1$ 項 :: 只有單變數函數 $w=f(x)$ 才是一項。這裡 $t$ 透過三個變數影響 $w$。
- [ ] $2$ 項 :: 兩項是 $w=f(x,y)$ 的情形。多了 $z$，就多一條路徑。
- [x] $3$ 項 :: 對。中間變數有三個，從 $w$ 走到 $t$ 有三條路徑，每條一項。
- [ ] $9$ 項 :: 每個中間變數只對 $t$ 微分一次，不用交叉相乘。
:::

:::quiz 13.5 計算
$w=xy^2$，$x=t$，$y=t^2$。$t=1$ 時 $\frac{dw}{dt}$ 是多少？
- [ ] $3$ :: 這是 $y^2+2xy=1+2$，忘了 $\frac{dy}{dt}=2t=2$。
- [x] $5$ :: 對。$y^2\cdot1+2xy\cdot2t=1+2\cdot2=5$。直接代入 $w=t^5$，導數 $5t^4=5$，相同。
- [ ] $6$ :: 把 $\frac{\partial w}{\partial x}$ 也乘了 $2t$。經過 $x$ 的路徑要乘 $\frac{dx}{dt}=1$。
- [ ] $1$ :: 只加了經過 $x$ 的路徑，漏掉經過 $y$ 的 $4$。
:::

### 兩個自變數

:::theorem 13.7（連鎖律，兩個自變數 Chain Rule: two independent variables）
設 $w=f(x,y)$，$f$ 是 $x$、$y$ 的可微函數。若 $x=g(s,t)$、$y=h(s,t)$ 的一階偏導數 $\frac{\partial x}{\partial s},\frac{\partial x}{\partial t},\frac{\partial y}{\partial s},\frac{\partial y}{\partial t}$ 都存在，則
$$\frac{\partial w}{\partial s}=\frac{\partial w}{\partial x}\frac{\partial x}{\partial s}+\frac{\partial w}{\partial y}\frac{\partial y}{\partial s},\qquad\frac{\partial w}{\partial t}=\frac{\partial w}{\partial x}\frac{\partial x}{\partial t}+\frac{\partial w}{\partial y}\frac{\partial y}{\partial t}$$
:::

這不是新的定理。把 $t$ 固定住，$x$、$y$ 就只跟著 $s$ 變，剛好回到定理 13.6。只是現在還有別的變數，所以全部改寫成 $\partial$。

:::strategy 寫連鎖律的四步
1. 畫樹：$w$ → 中間變數 → 自變數。
2. 找出**所有**從 $w$ 走到目標變數的路徑。
3. 每條路徑上的導數相乘，再全部相加。
4. 要函數就把 $x$、$y$ 換回 $s$、$t$；要一點的值就先算出該點的 $x$、$y$ 再代。
:::

:::example ch13/13.5/3 先代入，再微分
$w=2xy$，$x=s^2+t^2$，$y=\frac st$。先代入，再求 $\frac{\partial w}{\partial s}$ 和 $\frac{\partial w}{\partial t}$。

== 步驟
- $w=2(s^2+t^2)\cdot\frac st$ :: 把 $x$、$y$ 換成 $s$、$t$。定義域要求 $t\ne0$。
- $=2\left(\frac{s^3}t+\frac{st^2}t\right)=2\left(\frac{s^3}t+st\right)$ :: 乘開，第二項約掉一個 $t$。先化簡，下面就不用乘積法則。
- $\frac{\partial w}{\partial s}=2\left(\frac{3s^2}t+t\right)$ :: $t$ 當常數，$\frac1t$ 也是常數。$s^3$ 微分得 $3s^2$，$st$ 微分得 $t$。
- $=\frac{6s^2+2t^2}t$ :: 通分：$\frac{6s^2}t+2t=\frac{6s^2}t+\frac{2t^2}t$。
- $\frac{\partial w}{\partial t}=2\left(-\frac{s^3}{t^2}+s\right)$ :: $s$ 當常數。$\frac1t=t^{-1}$ 的導數是 $-t^{-2}$。
- $=\frac{2st^2-2s^3}{t^2}$ :: 通分：$-\frac{2s^3}{t^2}+2s=-\frac{2s^3}{t^2}+\frac{2st^2}{t^2}$。

== 圖形與適用時機
這題完全沒用到連鎖律。$x$、$y$ 都有明確公式時，先代入常常最快。

有兩種情況代不進去，只能用連鎖律：$f$ 沒有給公式（例如只知道 $f_x$、$f_y$ 在某點的值），或 $x$、$y$ 只有量測到的變化率。

== 驗算與錯法
**數值。** 取 $s=1,\ t=2$。公式給 $\frac{\partial w}{\partial s}=\frac{6+8}2=7$，$\frac{\partial w}{\partial t}=\frac{8-2}4=1.5$。

| | 往前 $0.01$ | 往後 $0.01$ | 差商 |
|---|---|---|---|
| $s$ 方向 | $w(1.01,2)\approx5.07030$ | $w(0.99,2)\approx4.93030$ | $7.000$ |
| $t$ 方向 | $w(1,2.01)\approx5.01502$ | $w(1,1.99)\approx4.98503$ | $1.500$ |

**常見錯法。** 對 $t$ 微分時寫 $\frac{\partial}{\partial t}\frac{s^3}t=\frac{s^3}{1}$，把分母的 $t$ 當成分子處理。$\frac1t$ 要先寫成 $t^{-1}$ 再微分。
:::

:::example ch13/13.5/4 同一題，用連鎖律
用連鎖律求 $w=2xy$ 的 $\frac{\partial w}{\partial s}$ 和 $\frac{\partial w}{\partial t}$，其中 $x=s^2+t^2$、$y=\frac st$。

== 步驟
**先把六個導數準備好**

- $\frac{\partial w}{\partial x}=2y,\quad\frac{\partial w}{\partial y}=2x$ :: 樹的上段。
- $\frac{\partial x}{\partial s}=2s,\quad\frac{\partial y}{\partial s}=\frac1t$ :: 對 $s$ 的下段，$t$ 當常數。
- $\frac{\partial x}{\partial t}=2t,\quad\frac{\partial y}{\partial t}=-\frac s{t^2}$ :: 對 $t$ 的下段，$s$ 當常數。$\frac st=st^{-1}$。

**對 s**

- $\frac{\partial w}{\partial s}=2y(2s)+2x\left(\frac1t\right)$ :: 定理 13.7，兩條路徑：$w\to x\to s$ 和 $w\to y\to s$。
- $=2\left(\frac st\right)(2s)+2(s^2+t^2)\left(\frac1t\right)$ :: 題目問的是 $s$、$t$ 的函數，把 $x$、$y$ 換回去。
- $=\frac{4s^2}t+\frac{2s^2+2t^2}t=\frac{6s^2+2t^2}t$ :: 分母都是 $t$，分子相加。

**對 t**

- $\frac{\partial w}{\partial t}=2y(2t)+2x\left(-\frac s{t^2}\right)$ :: 路徑 $w\to x\to t$ 和 $w\to y\to t$。
- $=2\left(\frac st\right)(2t)-\frac{2s(s^2+t^2)}{t^2}$ :: 換回 $s$、$t$。
- $=4s-\frac{2s^3+2st^2}{t^2}$ :: 第一項的 $t$ 約掉，第二項分子乘開。
- $=\frac{4st^2-2s^3-2st^2}{t^2}=\frac{2st^2-2s^3}{t^2}$ :: 通分後合併 $st^2$ 的項：$4-2=2$。

== 圖形
在上面的樹狀圖選「例 4」，設 $s=1$、$t=2$，會看到 $x=5$、$y=\frac12$：

| 目標 | 經過 $x$ | 經過 $y$ | 總和 |
|---|---|---|---|
| $s$ | $1\times2=2$ | $10\times\frac12=5$ | $7$ |
| $t$ | $1\times4=4$ | $10\times\left(-\frac14\right)=-2.5$ | $1.5$ |

上段的 $1$ 和 $10$ 兩列都一樣，換目標時只換下段。

== 驗算與錯法
**驗算。** 和例題 3 的答案一字不差：$\frac{6s^2+2t^2}t$ 和 $\frac{2st^2-2s^3}{t^2}$。兩種方法算同一個東西，答案必須相同。

**常見錯法一。** 對 $s$ 微分卻用了 $\frac{\partial y}{\partial t}$。每條路徑的終點都要是同一個目標變數。

**常見錯法二。** 答案留著 $x$、$y$，例如 $4sy+\frac{2x}t$。數值上沒錯，但題目把 $w$ 看成 $s$、$t$ 的函數，最後要換回來。
:::

:::supp 一般情形：$n$ 個中間變數、$m$ 個自變數
$w=f(x_1,\dots,x_n)$ 可微，每個 $x_i$ 也是 $t_1,\dots,t_m$ 的可微函數。對每一個 $t_j$ 都有一條公式：
$$\frac{\partial w}{\partial t_j}=\frac{\partial w}{\partial x_1}\frac{\partial x_1}{\partial t_j}+\frac{\partial w}{\partial x_2}\frac{\partial x_2}{\partial t_j}+\cdots+\frac{\partial w}{\partial x_n}\frac{\partial x_n}{\partial t_j}$$
總共 $m$ 條公式，每條 $n$ 項。這正是矩陣乘法：$1\times n$ 的列乘上 $n\times m$ 的矩陣。機器人學的 Jacobian 就是右邊那個矩陣。
:::

:::example ch13/13.5/5 三個中間變數 [fold]
$w=xy+yz+xz$，$x=s\cos t$，$y=s\sin t$，$z=t$。求 $s=1$、$t=2\pi$ 時的 $\frac{\partial w}{\partial s}$ 和 $\frac{\partial w}{\partial t}$。

== 步驟
**準備**

- $\begin{aligned}&s=1,\ t=2\pi\\&x=\cos2\pi=1,\quad y=\sin2\pi=0\\&z=2\pi\end{aligned}$ :: 只要一點的值，先算出該點的中間變數。
- $\frac{\partial w}{\partial x}=y+z,\quad\frac{\partial w}{\partial y}=x+z,\quad\frac{\partial w}{\partial z}=y+x$ :: 每個變數都出現在兩項裡。例如 $x$ 出現在 $xy$ 和 $xz$。
- 在該點：$\frac{\partial w}{\partial x}=2\pi,\quad\frac{\partial w}{\partial y}=1+2\pi,\quad\frac{\partial w}{\partial z}=1$ :: 代 $x=1,\ y=0,\ z=2\pi$。

**對 s**

- $\frac{\partial x}{\partial s}=\cos t=1,\quad\frac{\partial y}{\partial s}=\sin t=0,\quad\frac{\partial z}{\partial s}=0$ :: $t$ 當常數。$z=t$ 裡沒有 $s$，所以是 $0$。
- $\frac{\partial w}{\partial s}=(2\pi)(1)+(1+2\pi)(0)+(1)(0)=2\pi$ :: 三條路徑相加。

**對 t**

- $\frac{\partial x}{\partial t}=-s\sin t=0,\quad\frac{\partial y}{\partial t}=s\cos t=1,\quad\frac{\partial z}{\partial t}=1$ :: $s$ 當常數。
- $\frac{\partial w}{\partial t}=(2\pi)(0)+(1+2\pi)(1)+(1)(1)=2+2\pi$ :: 三條路徑相加。

== 圖形
$(x,y,z)=(s\cos t,s\sin t,t)$ 是螺旋面。固定 $s=1$，讓 $t$ 變，點沿著半徑 $1$ 的螺旋線往上爬。固定 $t=2\pi$，讓 $s$ 變，點沿著水平半徑往外走。$\frac{\partial w}{\partial t}$ 是沿螺旋線走時 $w$ 的變化率，$\frac{\partial w}{\partial s}$ 是沿半徑走的變化率。

== 驗算與錯法
**換方法。** 先代入：
$$w=s^2\cos t\sin t+st\sin t+st\cos t$$
$\frac{\partial w}{\partial s}=2s\cos t\sin t+t\sin t+t\cos t$，代 $(1,2\pi)$ 得 $0+0+2\pi=2\pi$。

$\frac{\partial w}{\partial t}=s^2(\cos^2t-\sin^2t)+s\sin t+st\cos t+s\cos t-st\sin t$，代 $(1,2\pi)$ 得 $1+0+2\pi+1-0=2+2\pi$。兩個都相同。

**常見錯法一。** 漏掉 $z$ 的路徑。$z=t$ 看起來很單純，但 $\frac{\partial z}{\partial t}=1$，要加上 $\frac{\partial w}{\partial z}\cdot1=1$。漏掉會得到 $1+2\pi$。

**常見錯法二。** 把 $\frac{\partial x}{\partial t}$ 寫成 $s\sin t$，少了負號。這一點 $\sin2\pi=0$，看不出錯，換一點就錯。
:::

:::quiz 13.5 觀念
$w=f(x,y)$，$x=g(s,t)$，$y=h(s,t)$。哪一個是正確的 $\frac{\partial w}{\partial t}$？
- [x] $\frac{\partial w}{\partial x}\frac{\partial x}{\partial t}+\frac{\partial w}{\partial y}\frac{\partial y}{\partial t}$ :: 對。兩條路徑的終點都是 $t$。
- [ ] $\frac{\partial w}{\partial x}\frac{\partial x}{\partial s}+\frac{\partial w}{\partial y}\frac{\partial y}{\partial t}$ :: 第一條路徑走到 $s$ 去了。目標是 $t$，每條都要停在 $t$。
- [ ] $\frac{\partial w}{\partial x}+\frac{\partial w}{\partial y}$ :: 只有上段，少了下段的 $\frac{\partial x}{\partial t}$、$\frac{\partial y}{\partial t}$。
- [ ] $\frac{\partial w}{\partial x}\frac{\partial x}{\partial t}\cdot\frac{\partial w}{\partial y}\frac{\partial y}{\partial t}$ :: 同一條路徑上相乘，不同路徑之間是相加。
:::

:::quiz 13.5 計算
只知道 $f_x(3,4)=2$、$f_y(3,4)=-1$。$t=0$ 時 $x=3,\ y=4,\ \frac{dx}{dt}=5,\ \frac{dy}{dt}=6$。$\frac{dw}{dt}$ 是多少？
- [ ] 沒有 $f$ 的公式，算不出來 :: 連鎖律只需要那一點的四個導數，不需要公式。這正是它比「先代入」強的地方。
- [ ] $1$ :: 這是 $2+(-1)$，忘了乘 $\frac{dx}{dt}$ 和 $\frac{dy}{dt}$。
- [ ] $16$ :: 這是 $10+6$，$f_y$ 的負號掉了。
- [x] $4$ :: 對。$2\cdot5+(-1)\cdot6=4$。
:::

### 隱微分：不解出 $y$ 也能求 $\frac{dy}{dx}$

2.5 節做隱微分時，每一項都要對 $x$ 微分，再把 $\frac{dy}{dx}$ 解出來。連鎖律可以把它變成一個公式。

把所有項移到左邊，寫成 $F(x,y)=0$，並假設它在某一段把 $y$ 定成 $x$ 的可微函數 $y=f(x)$。令 $w=F(x,f(x))$，它恆等於 $0$，所以 $\frac{dw}{dx}=0$。另一方面，連鎖律說

$$0=\frac{dw}{dx}=F_x(x,y)\underbrace{\frac{dx}{dx}}_{=1}+F_y(x,y)\frac{dy}{dx}$$

只要 $F_y\ne0$，就可以除過去。

:::theorem 13.8（隱微分 Chain Rule: implicit differentiation）
若方程式 $F(x,y)=0$ 把 $y$ 定成 $x$ 的可微函數，則
$$\frac{dy}{dx}=-\frac{F_x(x,y)}{F_y(x,y)},\qquad F_y(x,y)\ne0$$
若方程式 $F(x,y,z)=0$ 把 $z$ 定成 $x$、$y$ 的可微函數，則
$$\begin{aligned}&\frac{\partial z}{\partial x}=-\frac{F_x(x,y,z)}{F_z(x,y,z)},\qquad\frac{\partial z}{\partial y}=-\frac{F_y(x,y,z)}{F_z(x,y,z)}\\&F_z(x,y,z)\ne0\end{aligned}$$
:::

**$F_y\ne0$ 在保護什麼？** 不只是「分母不能是 $0$」。

| 情形 | 代表 | 例子 |
|---|---|---|
| $F_y\ne0$ | $F$ 的偏導數連續時，保證附近的曲線真的是一個函數 $y=f(x)$ 的圖形，公式可用 | $x^2+y^2=1$ 在 $(0,1)$：斜率 $-\frac02=0$ |
| $F_y=0$、$F_x\ne0$ | 切線是鉛直的，沒有斜率 | $x^2+y^2=1$ 在 $(1,0)$ |
| $F_y=0$、$F_x=0$ | 公式給 $\frac00$，看不出結果，要另外處理 | $x^2-y^2=0$ 在 $(0,0)$，兩條直線交叉 |

第一列的保證叫隱函數定理。有了它，定理 13.8 開頭的「假設 $y$ 是 $x$ 的可微函數」就不必憑空相信，檢查 $F_y\ne0$ 就好。

**負號和順序。** 對 $x$ 的偏導數在**分子**，想解出來的那個變數在**分母**，前面有負號。看起來像 $\frac{dy}{dx}$ 上下顛倒，因為它是把 $F_y\frac{dy}{dx}=-F_x$ 移項得來的，不是把 $\partial F$「約掉」。

::::example ch13/13.5/6 隱微分求斜率
已知 $y^3+y^2-5y-x^2+4=0$，求 $\frac{dy}{dx}$。

== 步驟
- $F(x,y)=y^3+y^2-5y-x^2+4$ :: 右邊已經是 $0$，左邊整個當成 $F$。
- $F_x=-2x$ :: $y$ 當常數，只有 $-x^2$ 留下來。這裡**不要**再乘 $\frac{dy}{dx}$，那是連鎖律已經處理好的。
- $F_y=3y^2+2y-5$ :: $x$ 當常數。
- $\frac{dy}{dx}=-\frac{F_x}{F_y}=-\frac{-2x}{3y^2+2y-5}$ :: 定理 13.8。
- $=\frac{2x}{3y^2+2y-5}$ :: 負負得正。
- 條件：$3y^2+2y-5=(3y+5)(y-1)\ne0$，也就是 $y\ne1$ 且 $y\ne-\frac53$ :: 公式只在分母不為 $0$ 時有效，要寫出來。

== 圖形
:::widget gradient_implicit 哪裡沒有斜率？
拖滑桿讓 $P$ 沿曲線走，綠線是切線。按「x=1, y=1」：$F_y=0$，切線變成鉛直線。再看 $x=2$：這條鉛直線碰到曲線三次，斜率各不相同，所以公式裡一定要同時有 $x$ 和 $y$。
:::

| 點 | $F_x$ | $F_y$ | $\frac{dy}{dx}$ |
|---|---|---|---|
| $(2,0)$ | $-4$ | $-5$ | $-\frac45$ |
| $(1,-3)$ | $-2$ | $16$ | $\frac18$ |
| $(1,1)$ | $-2$ | $0$ | 沒有，切線鉛直 |

== 驗算與錯法
**換方法。** 用 2.5 節的做法，兩邊對 $x$ 微分：
$$3y^2\frac{dy}{dx}+2y\frac{dy}{dx}-5\frac{dy}{dx}-2x=0\ \Rightarrow\ (3y^2+2y-5)\frac{dy}{dx}=2x$$
相同。你會發現括號裡就是 $F_y$，右邊就是 $-F_x$。

**數值。** 在 $(2,0)$ 附近，$x=2.01$ 時解出 $y\approx-0.00801$，差商 $\frac{-0.00801}{0.01}\approx-0.80$，和 $-\frac45$ 相符。

**常見錯法一。** 寫成 $-\frac{F_y}{F_x}$。用 $x^2+y^2=1$ 快速檢查：在 $(0,1)$ 切線應該水平，$-\frac{F_x}{F_y}=0$ 才對，倒過來會除以 $0$。

**常見錯法二。** 漏掉負號，得到 $\frac{-2x}{3y^2+2y-5}$。
::::

:::example ch13/13.5/7 隱微分求偏導數
已知 $3x^2z-x^2y^2+2z^3+3yz-5=0$，求 $\frac{\partial z}{\partial x}$ 和 $\frac{\partial z}{\partial y}$。

== 步驟
- $F(x,y,z)=3x^2z-x^2y^2+2z^3+3yz-5$ :: 三個變數地位相同，先不管誰是誰的函數。
- $F_x=6xz-2xy^2$ :: $y$、$z$ 都當常數。後三項沒有 $x$，消失。
- $F_y=-2x^2y+3z$ :: $x$、$z$ 當常數。
- $F_z=3x^2+6z^2+3y$ :: $x$、$y$ 當常數。
- $\frac{\partial z}{\partial x}=-\frac{F_x}{F_z}=-\frac{6xz-2xy^2}{3x^2+6z^2+3y}=\frac{2xy^2-6xz}{3x^2+6z^2+3y}$ :: 定理 13.8。負號分配到分子的每一項。
- $\frac{\partial z}{\partial y}=-\frac{F_y}{F_z}=-\frac{-2x^2y+3z}{3x^2+6z^2+3y}=\frac{2x^2y-3z}{3x^2+6z^2+3y}$ :: 分母一樣是 $F_z$，因為要解的是 $z$。
- 條件：$3x^2+6z^2+3y\ne0$ :: 分母不能是 $0$。

== 圖形與意義
方程式定出空間中的一張曲面。$\frac{\partial z}{\partial x}$ 是在曲面上往 $x$ 方向走的斜率。以點 $(1,0,1)$ 為例，先確認它在曲面上：$3-0+2+0-5=0$。

$F_x=6,\ F_y=3,\ F_z=9$，所以 $\frac{\partial z}{\partial x}=-\frac69=-\frac23$，$\frac{\partial z}{\partial y}=-\frac39=-\frac13$。往 $x$ 或 $y$ 的正方向走，曲面都在下降。

== 驗算與錯法
**換方法。** 直接對 $x$ 微分，記得 $z$ 是 $x$ 的函數，$y$ 是常數：
$$6xz+3x^2z_x-2xy^2+6z^2z_x+3yz_x=0$$
整理得 $(3x^2+6z^2+3y)z_x=2xy^2-6xz$，相同。

**數值。** 令 $y=0,\ x=1.01$，解 $3(1.0201)z+2z^3=5$ 得 $z\approx0.99332$，差商 $\frac{0.99332-1}{0.01}\approx-0.668$，靠近 $-\frac23$。

**常見錯法一。** 算 $F_x$ 時又把 $z$ 當成 $x$ 的函數，多寫 $3x^2\frac{\partial z}{\partial x}$。用公式時，$F_x$ 是把 $z$ 當常數。兩種做法不能混用。

**常見錯法二。** $\frac{\partial z}{\partial x}$ 的分母用了 $F_x$ 或 $F_y$。分母永遠是「要解出來的那個變數」。
:::

:::warn 13.5 最容易扣分的地方
- 漏掉一條路徑，尤其是像 $z=t$ 這種看起來太簡單的。
- $\frac{dw}{dt}$ 和 $\frac{\partial w}{\partial t}$ 混用。最後只剩一個自變數才寫 $d$。
- 隱微分沒有先移項成 $F=0$，常數項或整個右邊被忘掉。
- 沒寫 $F_y\ne0$ 或 $F_z\ne0$。
:::

:::quiz 13.5 計算
$x^2+y^2+z^2=9$ 在 $(1,2,2)$ 的 $\frac{\partial z}{\partial x}$ 是多少？
- [ ] $\frac12$ :: 負號掉了。公式是 $-\frac{F_x}{F_z}$。
- [ ] $-2$ :: 上下顛倒，算成 $-\frac{F_z}{F_x}$。
- [x] $-\frac12$ :: 對。$-\frac{2x}{2z}=-\frac24$。這點在上半球，往 $x$ 增加走是往外緣走，會下降。
- [ ] $-1$ :: 這是 $-\frac{F_y}{F_z}=\frac{\partial z}{\partial y}$。
:::

:::quiz 13.5 觀念
$F$ 有連續的一階偏導數。曲線 $F(x,y)=0$ 上有一點，$F_x=3$、$F_y=0$。可以得到什麼？
- [ ] $\frac{dy}{dx}=0$，切線水平 :: 水平切線是 $F_x=0$、$F_y\ne0$。這裡反過來。
- [ ] $F$ 在那一點不可微 :: 一階偏導數連續，$F$ 就可微，它沒有問題。有問題的是「把 $y$ 寫成 $x$ 的函數」。
- [ ] $\frac{dy}{dx}=-3$ :: 不能忽略分母。$-\frac30$ 沒有定義。
- [x] 切線是鉛直的，$\frac{dy}{dx}$ 不存在 :: 對。這時可以反過來把 $x$ 看成 $y$ 的函數，$\frac{dx}{dy}=-\frac{F_y}{F_x}=0$。
:::

## 方向導數與梯度 {#s136 13.6}

:::why
熱總是往溫度下降最快的方向流。傅立葉熱傳定律寫成 $\mathbf q=-k\nabla T$：$\mathbf q$ 是熱通量，$k$ 是材料的熱傳導係數，$\nabla T$ 就是這一節的主角「梯度」。設計散熱片、安排冷卻水道，都要先知道每一點的溫度往哪個方向變、變多快。

偏導數只回答「往 $x$ 方向」和「往 $y$ 方向」。這一節回答任意方向。
:::

:::video 13.6
第一段從方向導數講到定理 13.11，第二段從梯度的性質接著講例題 5、7、8。
:::

### 方向導數：站在山坡上，往某個方向走

你站在山坡 $z=f(x,y)$ 上。往東走的坡度是 $f_x$，往北走的坡度是 $f_y$。往東北走呢？

做法是把問題變回單變數。用**單位向量** $\mathbf u=\cos\theta\,\mathbf i+\sin\theta\,\mathbf j$ 表示方向，$\theta$ 是和正 $x$ 軸的夾角。過 $P(x_0,y_0)$ 沿 $\mathbf u$ 的直線 $L$ 是

$$x=x_0+t\cos\theta,\qquad y=y_0+t\sin\theta$$

站在 $L$ 上立一片鉛直的平面，它把曲面切出一條曲線 $C$。$C$ 在 $P$ 上方的切線斜率，就是往 $\mathbf u$ 方向走的坡度。

$L$ 上的點 $Q$ 和 $P$ 的距離是 $\sqrt{(t\cos\theta)^2+(t\sin\theta)^2}=\lvert t\rvert$，所以 $\lvert t\rvert$ 剛好就是走的距離，$t$ 的正負表示往 $\mathbf u$ 走或往反方向走。割線斜率是「高度差除以 $t$」，令 $t\to0$ 就得到定義。

:::definition 13.8（方向導數 Directional derivative）
設 $f$ 是 $x$、$y$ 的函數，$\mathbf u=\cos\theta\,\mathbf i+\sin\theta\,\mathbf j$ 是**單位向量**。$f$ 沿 $\mathbf u$ 的方向導數是
$$D_{\mathbf u}f(x,y)=\lim_{t\to0}\frac{f(x+t\cos\theta,\ y+t\sin\theta)-f(x,y)}t$$
只要這個極限存在。
:::

每題都取極限太慢。$f$ 可微時，有公式：

:::theorem 13.9（方向導數的公式）
若 $f$ 是 $x$、$y$ 的可微函數，$\mathbf u=\cos\theta\,\mathbf i+\sin\theta\,\mathbf j$ 是單位向量，則
$$D_{\mathbf u}f(x,y)=f_x(x,y)\cos\theta+f_y(x,y)\sin\theta$$
:::

:::proof 就是連鎖律用在直線上
固定 $(x_0,y_0)$，令 $g(t)=f(x_0+t\cos\theta,\ y_0+t\sin\theta)$。$x$ 對 $t$ 的導數是 $\cos\theta$，$y$ 對 $t$ 的導數是 $\sin\theta$。$f$ 可微，用定理 13.6：
$$g'(t)=f_x(x,y)\cos\theta+f_y(x,y)\sin\theta$$
令 $t=0$，右邊是 $f_x(x_0,y_0)\cos\theta+f_y(x_0,y_0)\sin\theta$。另一方面，$g'(0)=\lim_{t\to0}\frac{g(t)-g(0)}t$ 正是定義 13.8。兩者相等。
:::

**偏導數是特例。** $\theta=0$ 時 $\mathbf u=\mathbf i$，$D_{\mathbf i}f=f_x$。$\theta=\frac\pi2$ 時 $\mathbf u=\mathbf j$，$D_{\mathbf j}f=f_y$。在 $f$ **可微**的點，方向導數有無限多個，但只要知道 $f_x$ 和 $f_y$ 這兩個，其他全部算得出來。

**條件少了會怎樣。**

- **$\mathbf u$ 不是單位向量**：$\lvert t\rvert$ 不再是距離。用 $2\mathbf u$ 代進公式，答案變成兩倍，可是山坡沒有變陡，只是你把「走兩公尺」當成「走一公尺」。
- **$f$ 不可微**：公式可能錯。$f(x,y)=\frac{x^2y}{x^2+y^2}$、$f(0,0)=0$，在原點用定義算得 $D_{\mathbf u}f=\cos^2\theta\sin\theta$，可是 $f_x=f_y=0$，公式給 $0$。

:::warn 給的方向不是單位向量時，先除以長度
題目給方向有三種寫法，第一步不同：

| 題目給的 | 第一步 |
|---|---|
| 角度 $\theta$ | $\mathbf u=\cos\theta\,\mathbf i+\sin\theta\,\mathbf j$，已經是單位向量 |
| 向量 $\mathbf v$ | $\mathbf u=\frac{\mathbf v}{\lVert\mathbf v\rVert}$ |
| 從 $P$ 往 $Q$ | 先算 $\overrightarrow{PQ}=Q-P$，再除以長度 |
:::

:::predict $f$ 在 $P$ 可微，偏導數是 $f_x=3$、$f_y=4$。方向導數最大可以到多少？往哪個方向？
最大是 $5$，不是 $4$ 也不是 $7$。方向是 $\left\langle\frac35,\frac45\right\rangle$：$3\cdot\frac35+4\cdot\frac45=\frac{25}5=5$。

$5=\sqrt{3^2+4^2}$ 剛好是向量 $\langle3,4\rangle$ 的長度，方向也剛好是它自己。下面會看到這不是巧合。
:::

:::supp 不可微時，公式為什麼會錯
$f(x,y)=\frac{x^2y}{x^2+y^2}$，$f(0,0)=0$。沿 $\mathbf u=\langle\cos\theta,\sin\theta\rangle$ 從原點走 $t$：
$$\frac{f(t\cos\theta,t\sin\theta)-0}t=\frac1t\cdot\frac{t^3\cos^2\theta\sin\theta}{t^2(\cos^2\theta+\sin^2\theta)}=\cos^2\theta\sin\theta$$
每個方向的極限都存在。$\theta=0$ 給 $f_x(0,0)=0$，$\theta=\frac\pi2$ 給 $f_y(0,0)=0$，所以 $\nabla f(0,0)=\mathbf 0$。可是 $\theta=\frac\pi4$ 的方向導數是 $\frac12\cdot\frac{\sqrt2}2=\frac{\sqrt2}4\approx0.354$，不是 $\nabla f\cdot\mathbf u=0$。

可微的意思是曲面在那點貼著一個平面，各方向的坡度由兩個數決定。這個曲面在原點像皺起來的紙，兩個數不夠用。這種函數，方向導數要回到定義 13.8 去算。
:::

:::widget gradient_dir 轉動方向，看坡度
拖「方向 θ」或直接在左圖點一個方向。左圖紅箭頭是 $\mathbf u$，綠箭頭是 $\nabla f$，黃色粗線是 $\nabla f$ 投影到 $\mathbf u$ 的部分。右圖是方向導數對角度的圖形，一條餘弦曲線。按「轉到沿著等高線」，方向導數變成 $0$。把「向量 v 的長度」拉大，看沒單位化的答案怎麼跟著放大。最後切到「山頂」。
:::

:::example ch13/13.6/1 給角度的方向導數
求 $f(x,y)=4-x^2-\frac14y^2$ 在 $(1,2)$ 沿 $\mathbf u=\left(\cos\frac\pi3\right)\mathbf i+\left(\sin\frac\pi3\right)\mathbf j$ 的方向導數。

== 步驟
- $\lVert\mathbf u\rVert=\sqrt{\cos^2\frac\pi3+\sin^2\frac\pi3}=1$ :: 先確認方向是單位向量。寫成 $(\cos\theta,\sin\theta)$ 的一定是。
- $f_x=-2x,\quad f_y=-\frac y2$ :: $\frac14y^2$ 微分得 $\frac14\cdot2y=\frac y2$。兩個偏導數都連續，$f$ 可微，可以用定理 13.9。
- $f_x(1,2)=-2,\quad f_y(1,2)=-1$ :: 代入點的座標。
- $D_{\mathbf u}f(1,2)=(-2)\cos\frac\pi3+(-1)\sin\frac\pi3$ :: 定理 13.9。
- $=(-2)\left(\frac12\right)+(-1)\left(\frac{\sqrt3}2\right)$ :: $\cos60^\circ=\frac12$，$\sin60^\circ=\frac{\sqrt3}2$。
- $=-1-\frac{\sqrt3}2\approx-1.866$ :: 負的，表示往這個方向走是下坡。

== 圖形
曲面是開口朝下的拋物面，頂點在 $(0,0,4)$。站在 $(1,2)$，高度是 $4-1-1=2$。$\theta=60^\circ$ 指向右上方，正在遠離山頂，所以下坡。

$-1.866$ 的意思是：水平每走 $1$ 單位，高度大約降 $1.866$，是很陡的坡（約 $62^\circ$）。

== 驗算與錯法
**用定義檢查。** 取 $t=0.01$，新的點是 $(1.005,\ 2.00866)$：
$$\begin{aligned}&f\approx4-1.010025-\tfrac14(4.03471)\approx1.98130\\&\frac{1.98130-2}{0.01}\approx-1.870\end{aligned}$$
靠近 $-1.866$。

**常見錯法一。** 把 $x=1$、$y=2$ 代錯位置，寫成 $f_y=-2$。$f_y=-\frac y2$，$y=2$ 時是 $-1$。

**常見錯法二。** 把計算機留在弧度模式卻輸入 $60$。$\cos(60\text{ 弧度})\approx-0.952$，完全不同。
:::

:::example ch13/13.6/2 給向量的方向導數
求 $f(x,y)=x^2\sin2y$ 在 $\left(1,\frac\pi2\right)$ 沿 $\mathbf v=3\mathbf i-4\mathbf j$ 方向的方向導數。

== 步驟
- $\lVert\mathbf v\rVert=\sqrt{3^2+(-4)^2}=\sqrt{25}=5$ :: $\mathbf v$ 的長度不是 $1$，不能直接用。
- $\mathbf u=\frac{\mathbf v}{\lVert\mathbf v\rVert}=\frac35\mathbf i-\frac45\mathbf j$ :: 除以長度，方向不變，長度變成 $1$。所以 $\cos\theta=\frac35$，$\sin\theta=-\frac45$，不必求出 $\theta$。
- $f_x=2x\sin2y,\quad f_y=2x^2\cos2y$ :: 對 $y$ 微分要用連鎖律，$\sin2y$ 微分得 $2\cos2y$。
- $f_x\left(1,\tfrac\pi2\right)=2\sin\pi=0,\quad f_y\left(1,\tfrac\pi2\right)=2\cos\pi=-2$ :: $2y=\pi$。
- $D_{\mathbf u}f=(0)\left(\frac35\right)+(-2)\left(-\frac45\right)$ :: 定理 13.9。$f_x$、$f_y$ 連續，$f$ 可微。
- $=\frac85$ :: 正的，往這個方向走會上升。

== 圖形
在 $\left(1,\frac\pi2\right)$，$f$ 對 $x$ 的坡度是 $0$，對 $y$ 的坡度是 $-2$。$\mathbf v$ 主要往 $-y$ 走，逆著下坡的方向，所以是上坡。用梯度的說法：$\nabla f=\langle0,-2\rangle$，和 $\mathbf v$ 都朝下，夾角小於 $90^\circ$，方向導數必為正。

== 驗算與錯法
**用定義檢查。** 取 $t=0.01$，新的點是 $\left(1.006,\ \frac\pi2-0.008\right)$。$\sin(\pi-0.016)=\sin0.016\approx0.0159993$，$f\approx1.012036\times0.0159993\approx0.016192$。原來 $f=0$，差商約 $1.619$，靠近 $1.6$。

**常見錯法一。** 沒有單位化：$(0)(3)+(-2)(-4)=8$。答案剛好大了 $\lVert\mathbf v\rVert=5$ 倍。這是這一節最常見的扣分。

**常見錯法二。** $f_y$ 忘了乘內層的 $2$，得到 $x^2\cos2y=-1$，最後變成 $\frac45$。
:::

:::quiz 13.6 計算
$f$ 在 $P$ 可微，$f_x(P)=2$、$f_y(P)=1$。沿 $\mathbf v=\langle4,3\rangle$ 方向的方向導數是多少？
- [ ] $11$ :: 這是 $2\cdot4+1\cdot3$，沒有除以 $\lVert\mathbf v\rVert=5$。
- [x] $\frac{11}5$ :: 對。$\mathbf u=\left\langle\frac45,\frac35\right\rangle$，$2\cdot\frac45+1\cdot\frac35=\frac{11}5$。
- [ ] $3$ :: 這是 $f_x+f_y$，完全沒用到方向。
- [ ] $\sqrt5$ :: 這是梯度的長度，是所有方向的最大值，不是沿 $\mathbf v$ 的值。
:::

:::quiz 13.6 觀念
已知 $D_{\mathbf u}f(P)=3$。沿反方向 $-\mathbf u$ 的方向導數是？
- [x] $-3$ :: 對。$\nabla f\cdot(-\mathbf u)=-\nabla f\cdot\mathbf u$。往前是上坡 $3$，回頭就是下坡 $3$。
- [ ] $3$ :: 坡度的陡峭程度相同，但上坡變下坡，正負號要換。
- [ ] $\frac13$ :: 倒數沒有意義。方向相反是乘 $-1$。
- [ ] 資料不夠 :: 夠。$f$ 可微時方向導數是 $\mathbf u$ 的線性式，換方向只差一個負號。
:::

### 梯度：把所有方向的資訊裝進一個向量

$f_x\cos\theta+f_y\sin\theta$ 長得就像內積：$\langle f_x,f_y\rangle\cdot\langle\cos\theta,\sin\theta\rangle$。前面那個向量只和 $f$、點有關，和方向無關，值得取個名字。

:::definition 13.9（梯度 Gradient）
設 $z=f(x,y)$ 的 $f_x$、$f_y$ 都存在。$f$ 的梯度是向量
$$\nabla f(x,y)=f_x(x,y)\,\mathbf i+f_y(x,y)\,\mathbf j$$
$\nabla f$ 讀作「del $f$」，也寫成 $\operatorname{grad}f$。
:::

注意 $\nabla f$ 是 $xy$ **平面上**的向量，不是空間裡貼著曲面的向量。它畫在地圖上，不畫在山坡上。

:::theorem 13.10（方向導數的內積形式）
若 $f$ 是 $x$、$y$ 的可微函數，$\mathbf u$ 是單位向量，則
$$D_{\mathbf u}f(x,y)=\nabla f(x,y)\cdot\mathbf u$$
:::

:::strategy 方向導數三步
1. 把方向變成單位向量 $\mathbf u$。
2. 算 $\nabla f$，代入點。
3. 內積。答案是**一個數**，不是向量。
:::

:::example ch13/13.6/3 求梯度
求 $f(x,y)=y\ln x+xy^2$ 在 $(1,2)$ 的梯度。

== 步驟
- $f_x=\frac yx+y^2$ :: $y$ 當常數。$\ln x$ 微分得 $\frac1x$，$xy^2$ 微分得 $y^2$。
- $f_y=\ln x+2xy$ :: $x$ 當常數，$\ln x$ 也是常數，所以 $y\ln x$ 微分得 $\ln x$。
- $\nabla f(x,y)=\left(\frac yx+y^2\right)\mathbf i+(\ln x+2xy)\,\mathbf j$ :: 定義 13.9。定義域是 $x\gt0$。
- $\nabla f(1,2)=\left(\frac21+4\right)\mathbf i+(\ln1+4)\,\mathbf j$ :: 代 $x=1$、$y=2$。
- $=6\,\mathbf i+4\,\mathbf j$ :: $\ln1=0$。

== 圖形與意義
在 $(1,2)$，往 $x$ 方向的坡度是 $6$，往 $y$ 方向是 $4$。站在這點往 $\langle6,4\rangle$ 走，上升最快，坡度是 $\sqrt{36+16}=2\sqrt{13}\approx7.21$。

== 驗算與錯法
**數值。** $f(1,2)=0+4=4$。$f(1.001,2)=2\ln1.001+4.004\approx4.005999$，差商 $\approx5.999$。$f(1,2.001)=4.004001$，差商 $\approx4.001$。和 $6$、$4$ 相符。

**常見錯法。** 把答案寫成 $6+4=10$。梯度是向量，$\mathbf i$、$\mathbf j$ 不能省。
:::

:::example ch13/13.6/4 從 P 往 Q 的方向導數 [fold]
求 $f(x,y)=3x^2-2y^2$ 在 $P\left(-\frac34,0\right)$ 沿 $P$ 到 $Q(0,1)$ 方向的方向導數。

== 步驟
- $\overrightarrow{PQ}=\left(0-\left(-\tfrac34\right)\right)\mathbf i+(1-0)\,\mathbf j=\frac34\mathbf i+\mathbf j$ :: 終點減起點。順序寫反，答案會差一個負號。
- $\lVert\overrightarrow{PQ}\rVert=\sqrt{\frac9{16}+1}=\sqrt{\frac{25}{16}}=\frac54$ :: 長度不是 $1$。
- $\mathbf u=\frac{\frac34\mathbf i+\mathbf j}{\frac54}=\frac35\mathbf i+\frac45\mathbf j$ :: 除以 $\frac54$ 就是乘 $\frac45$。
- $\nabla f=6x\,\mathbf i-4y\,\mathbf j$ :: 多項式的偏導數連續，$f$ 可微。
- $\nabla f\left(-\tfrac34,0\right)=-\frac92\mathbf i+0\,\mathbf j$ :: $6\cdot\left(-\frac34\right)=-\frac{18}4=-\frac92$。
- $D_{\mathbf u}f=\left(-\frac92\right)\left(\frac35\right)+(0)\left(\frac45\right)=-\frac{27}{10}$ :: 定理 13.10。

== 圖形
$z=3x^2-2y^2$ 是馬鞍面，沿 $x$ 方向像山谷，沿 $y$ 方向像山脊。$P$ 在 $x$ 軸負側的谷坡上，$\nabla f$ 朝 $-x$，也就是遠離谷底的方向上升。往 $Q$ 走是朝谷底靠近，所以下降。

== 驗算與錯法
**用定義檢查。** $t=0.01$ 時的點是 $(-0.744,\ 0.008)$，$f\approx3(0.553536)-2(0.000064)=1.660480$。$f(P)=3\cdot\frac9{16}=1.6875$。差商 $\frac{1.660480-1.6875}{0.01}\approx-2.702$，靠近 $-2.7$。

**常見錯法一。** 直接用 $\overrightarrow{PQ}$ 做內積：$\left(-\frac92\right)\left(\frac34\right)=-\frac{27}8=-3.375$。大了 $\frac54$ 倍。

**常見錯法二。** 把梯度代在 $Q$。方向導數問的是**起點** $P$ 的坡度。
:::

### 梯度的三個性質

把內積寫成 $D_{\mathbf u}f=\lVert\nabla f\rVert\,\lVert\mathbf u\rVert\cos\phi=\lVert\nabla f\rVert\cos\phi$，$\phi$ 是 $\nabla f$ 和 $\mathbf u$ 的夾角。轉動 $\mathbf u$ 時，只有 $\cos\phi$ 在變，而 $-1\le\cos\phi\le1$。三個性質一次看完：

:::theorem 13.11（梯度的性質 Properties of the gradient）
設 $f$ 在 $(x,y)$ 可微。

1. 若 $\nabla f(x,y)=\mathbf 0$，則對所有 $\mathbf u$，$D_{\mathbf u}f(x,y)=0$。
2. 若 $\nabla f(x,y)\ne\mathbf 0$，$f$ **增加最快**的方向是 $\nabla f(x,y)$，$D_{\mathbf u}f$ 的最大值是 $\lVert\nabla f(x,y)\rVert$。
3. 若 $\nabla f(x,y)\ne\mathbf 0$，$f$ **減少最快**的方向是 $-\nabla f(x,y)$，$D_{\mathbf u}f$ 的最小值是 $-\lVert\nabla f(x,y)\rVert$。
:::

| $\phi$ | $\cos\phi$ | 走的方向 | $D_{\mathbf u}f$ |
|---|---|---|---|
| $0$ | $1$ | 順著 $\nabla f$ | $\lVert\nabla f\rVert$，上升最快 |
| $90^\circ$ | $0$ | 和 $\nabla f$ 垂直，沿等高線 | $0$，瞬間不升不降 |
| $180^\circ$ | $-1$ | 逆著 $\nabla f$ | $-\lVert\nabla f\rVert$，下降最快 |

講義把第 3 條的方向叫 direction of minimum increase（最小增加）。最小的「增加率」是負數，所以就是下降最快。考題寫 steepest decrease 或 minimum increase，問的是同一件事。

**梯度是 $\mathbf 0$ 的點。** 零向量沒有方向，所以「最陡方向」不存在，第 2、3 條不適用。這種點可能是山頂、谷底，也可能是鞍點，例如 $x^2-y^2$ 在原點。要分辨是哪一種，是 13.8 節的工作。

**兩個問題，兩種答案。** 「往哪個方向」要答向量，「變化率多少」要答數。寫方向時，$\nabla f$ 和 $\frac{\nabla f}{\lVert\nabla f\rVert}$ 都表示同一個方向；題目要求單位向量時才一定要除。

:::example ch13/13.6/5 溫度上升最快的方向
金屬板上的溫度（攝氏）是 $T(x,y)=20-4x^2-y^2$，$x$、$y$ 以公分計。從 $(2,-3)$ 往哪個方向走，溫度上升最快？上升率是多少？

== 步驟
- $\nabla T=T_x\,\mathbf i+T_y\,\mathbf j=-8x\,\mathbf i-2y\,\mathbf j$ :: 各別偏微分。
- $\nabla T(2,-3)=-16\,\mathbf i+6\,\mathbf j$ :: $-8\cdot2=-16$，$-2\cdot(-3)=6$。不是零向量，定理 13.11 第 2 條可用。
- 方向：$-16\,\mathbf i+6\,\mathbf j$ :: 上升最快的方向就是梯度的方向。
- $\lVert\nabla T(2,-3)\rVert=\sqrt{(-16)^2+6^2}=\sqrt{256+36}=\sqrt{292}$ :: 最大的方向導數等於梯度的長度。
- $=2\sqrt{73}\approx17.09$（°C/cm） :: $292=4\cdot73$。單位是溫度除以距離。

== 圖形
等溫線 $4x^2+y^2=20-T$ 是一圈一圈的橢圓，中心 $(0,0)$ 最熱，$20$ °C。$(2,-3)$ 的溫度是 $20-16-9=-5$ °C。

$-16\,\mathbf i+6\,\mathbf j$ 往左上指，垂直通過 $(2,-3)$ 的那圈橢圓。它**不是**指向中心：指向中心的方向是 $\langle-2,3\rangle$。$x$ 方向的等溫線比較密，所以梯度比較偏向 $x$。

== 驗算與錯法
**比較其他方向。** 往中心走，$\mathbf u=\frac{\langle-2,3\rangle}{\sqrt{13}}$，$D_{\mathbf u}T=\frac{32+18}{\sqrt{13}}\approx13.87$。往 $-x$ 走是 $16$，往 $+y$ 走是 $6$。都小於 $17.09$。

**數值。** 沿單位化的梯度 $\langle-0.9363,\ 0.3511\rangle$ 走 $0.01$ cm，到 $(1.990637,\ -2.996489)$，$T\approx-4.82949$，差商 $\frac{-4.82949-(-5)}{0.01}\approx17.05$，靠近 $17.09$。

**常見錯法一。** 答「指向中心，因為中心最熱」。上升最快是**當下**這一步最快，不是直達終點。

**常見錯法二。** 上升率寫成 $-16+6=-10$。最大上升率是長度，一定不是負的。
:::

:::example ee13/13.6/6 追熱粒子的路徑
一個粒子在金屬板上的 $(2,-3)$，板上溫度是 $T(x,y)=20-4x^2-y^2$。粒子不斷朝溫度上升最快的方向移動。求它的路徑。

== 步驟
- 設路徑 $\mathbf r(t)=x(t)\,\mathbf i+y(t)\,\mathbf j$，切向量 $\mathbf r'(t)=\frac{dx}{dt}\,\mathbf i+\frac{dy}{dt}\,\mathbf j$ :: 粒子的移動方向就是切向量的方向。
- $\nabla T=-8x\,\mathbf i-2y\,\mathbf j$ :: 每一點上升最快的方向。
- $-8x=k\frac{dx}{dt},\quad-2y=k\frac{dy}{dt}$ :: 兩個向量同方向，就是差一個正的倍數 $k$（$k$ 可以隨 $t$ 變）。只知道方向，不知道速率，所以留著 $k$。
- $\frac{dt}k=\frac{dx}{-8x}=\frac{dy}{-2y}$ :: 兩式各自解出 $\frac{dt}k$，令它們相等，$k$ 就消掉了。
- $\frac{dx}x=4\,\frac{dy}y$ :: 兩邊乘 $-8$。變數分開了，$x$ 在左、$y$ 在右。
- $\ln\lvert x\rvert=4\ln\lvert y\rvert+C_1$ :: 兩邊積分。
- $x=Cy^4$ :: 兩邊取指數。$4\ln\lvert y\rvert=\ln y^4$，$\pm e^{C_1}$ 合併成常數 $C$。
- $2=C(-3)^4=81C\ \Rightarrow\ C=\frac2{81}$ :: 用起點 $(2,-3)$ 決定 $C$。
- $x=\frac2{81}y^4$，$y$ 從 $-3$ 走向 $0$ :: 粒子只走這條曲線的一段，朝最熱的原點前進。

== 圖形
在下面的互動選「溫度」，按「走 1」幾次，再打開「畫出 x = Cy⁴」。數值走出來的橘色路徑，和公式解疊在一起。

一開始 $x$ 方向的坡度大，粒子先快速往左，$x$ 接近 $0$ 後才沿著 $y$ 軸走向原點。路徑在每一點都垂直穿過等溫線。

== 驗算與錯法
**驗算方向。** 對 $y$ 微分：$\frac{dx}{dy}=\frac8{81}y^3$，$y=-3$ 時是 $\frac{8(-27)}{81}=-\frac83$。梯度 $\langle-16,6\rangle$ 的 $\frac{dx}{dy}=\frac{-16}6=-\frac83$，相同。

**驗算每一點。** 在曲線上，$\frac{dx}{dy}=\frac{4x}y$（因為 $\frac8{81}y^3=\frac4y\cdot\frac2{81}y^4$），而梯度給 $\frac{-8x}{-2y}=\frac{4x}y$，整條都相同。

**常見錯法一。** 用起點的梯度畫直線 $\langle2-16t,\ -3+6t\rangle$。梯度方向每一點都不同，路徑是彎的。

**常見錯法二。** 積分時寫 $x=y^4+C$。常數在取對數之前加上去，取指數後變成**乘**上去。
:::

:::quiz 13.6 計算
$f(x,y)=x^2+3y^2$ 在 $(1,1)$，沿哪個方向**減少**最快？
- [ ] $\langle2,6\rangle$ :: 這是 $\nabla f$，增加最快的方向。
- [ ] $\langle-1,-1\rangle$ :: 這是指向最低點 $(0,0)$ 的方向。最低點的方向和下降最快的方向一般不同。
- [x] $\langle-1,-3\rangle$ :: 對。$-\nabla f=\langle-2,-6\rangle$，和 $\langle-1,-3\rangle$ 同方向。
- [ ] $\langle3,-1\rangle$ :: 和 $\nabla f$ 內積為 $0$，這是沿等高線走，瞬間不升不降。
:::

:::quiz 13.6 觀念
$f$ 在 $P$ 可微，$\nabla f(P)=\langle5,-12\rangle$。下列哪個數**不可能**是 $f$ 在 $P$ 的某個方向導數？
- [ ] $-13$ :: 可能。沿 $-\nabla f$ 就是 $-13$。
- [ ] $0$ :: 可能。沿著和 $\nabla f$ 垂直的方向，例如 $\frac{\langle12,5\rangle}{13}$。
- [ ] $12$ :: 可能。沿 $-\mathbf j$ 就是 $12$。
- [x] $17$ :: 對。最大值是 $\sqrt{25+144}=13$，$17$ 超過了。
:::

### 梯度垂直等高線

:::theorem 13.12（梯度垂直等高線 Gradient is normal to level curves）
若 $f$ 在 $(x_0,y_0)$ 可微且 $\nabla f(x_0,y_0)\ne\mathbf 0$，則 $\nabla f(x_0,y_0)$ 垂直於通過 $(x_0,y_0)$ 的等高線。
:::

:::proof 又是連鎖律
把等高線 $f(x,y)=c$ 寫成 $\mathbf r(t)=x(t)\,\mathbf i+y(t)\,\mathbf j$。線上每一點都有 $f(x(t),y(t))=c$。兩邊對 $t$ 微分，左邊用連鎖律，右邊常數微分得 $0$：
$$f_x\,x'(t)+f_y\,y'(t)=0,\qquad\text{也就是}\quad\nabla f\cdot\mathbf r'(t)=0$$
$\mathbf r'(t)$ 是等高線的切向量，內積是 $0$，所以垂直。
:::

直覺也很簡單：沿等高線走，高度不變，方向導數是 $0$，所以 $\cos\phi=0$，$\phi=90^\circ$。

**$\nabla f\ne\mathbf 0$ 的作用。** 如果 $f$ 在附近有連續的一階偏導數，它保證附近的等高線是一條光滑曲線，有明確的切線（這是隱函數定理）。$\nabla f=\mathbf 0$ 時等高線可能縮成一點（山頂），也可能交叉（鞍點），連切線都說不清楚，也就沒有「垂直」可言。

:::widget gradient_ascent 拖動點，看梯度怎麼垂直等高線
在圖上拖點 $P$。綠箭頭是 $\nabla f$ 的方向，黑色虛線是等高線的切線，兩者永遠垂直。按「沿 ∇f 走」畫出最陡上升路徑，它每一步都垂直穿過等高線。在「溫度」和「馬鞍」按「放到 (0, 0)」，看梯度是 $\mathbf 0$ 時發生什麼事。
:::

:::example ch13/13.6/7 等高線的法向量 [fold]
畫出 $f(x,y)=y-\sin x$ 對應 $c=0$ 的等高線，並在曲線上幾個點求法向量。

== 步驟
- $y-\sin x=0\ \Rightarrow\ y=\sin x$ :: 等高線是 $f(x,y)=c$。$c=0$ 時就是正弦曲線。
- $f_x=-\cos x,\quad f_y=1$ :: 對 $x$ 微分時 $y$ 是常數，$-\sin x$ 微分得 $-\cos x$。
- $\nabla f(x,y)=-\cos x\,\mathbf i+\mathbf j$ :: 第二個分量永遠是 $1$，所以梯度不會是 $\mathbf 0$，定理 13.12 在每一點都能用。
- $x=0:\ \nabla f(0,0)=-\mathbf i+\mathbf j$ :: $\cos0=1$。
- $x=\tfrac\pi3:\ \nabla f\left(\tfrac\pi3,\tfrac{\sqrt3}2\right)=-\tfrac12\mathbf i+\mathbf j$ :: $\cos\frac\pi3=\frac12$。$y$ 座標要用 $\sin\frac\pi3$，點才在曲線上。
- $x=\tfrac\pi2:\ \nabla f\left(\tfrac\pi2,1\right)=\mathbf j$ :: $\cos\frac\pi2=0$。波峰的切線水平，法向量鉛直。
- $x=\pi:\ \nabla f(\pi,0)=\mathbf i+\mathbf j$ :: $\cos\pi=-1$，負負得正。

== 圖形
| 點 | $\nabla f$ | 切線斜率 $\cos x$ |
|---|---|---|
| $(-\pi,0)$ | $\mathbf i+\mathbf j$ | $-1$ |
| $\left(-\frac\pi2,-1\right)$ | $\mathbf j$ | $0$ |
| $(0,0)$ | $-\mathbf i+\mathbf j$ | $1$ |
| $\left(\frac\pi2,1\right)$ | $\mathbf j$ | $0$ |
| $(\pi,0)$ | $\mathbf i+\mathbf j$ | $-1$ |

所有箭頭都朝上，因為往上走 $y-\sin x$ 會變大。上面的互動選「例 7」，可以把點拖到這些位置。

== 驗算與錯法
**驗算。** 正弦曲線在 $x$ 的切向量是 $\langle1,\cos x\rangle$。內積 $\langle-\cos x,1\rangle\cdot\langle1,\cos x\rangle=-\cos x+\cos x=0$，每一點都垂直。

**常見錯法。** 把 $\nabla f$ 當成切線方向。梯度是法向量，切線方向要轉 $90^\circ$：$\langle a,b\rangle$ 轉成 $\langle-b,a\rangle$。
:::

:::quiz 13.6 觀念
$\nabla f(2,1)=\langle3,-1\rangle$。通過 $(2,1)$ 的等高線，在那一點的切線斜率是多少？
- [ ] $-\frac13$ :: 這是 $\nabla f$ 自己的斜率，是法線的斜率。
- [x] $3$ :: 對。切線垂直 $\langle3,-1\rangle$，方向是 $\langle1,3\rangle$。用隱微分也一樣：$-\frac{f_x}{f_y}=-\frac3{-1}=3$。
- [ ] $-3$ :: 正負號錯。檢查：$\langle1,-3\rangle\cdot\langle3,-1\rangle=6\ne0$，不垂直。
- [ ] $\frac13$ :: $\langle3,1\rangle\cdot\langle3,-1\rangle=8\ne0$，不垂直。
:::

### 三個變數

公式完全相同，多一個分量而已。

:::definition 13.10（三變數的方向導數與梯度）
設 $f(x,y,z)$ 的一階偏導數連續，$\mathbf u=a\,\mathbf i+b\,\mathbf j+c\,\mathbf k$ 是單位向量。
$$D_{\mathbf u}f=af_x+bf_y+cf_z,\qquad\nabla f=f_x\,\mathbf i+f_y\,\mathbf j+f_z\,\mathbf k$$
性質也一樣：

1. $D_{\mathbf u}f=\nabla f\cdot\mathbf u$。
2. 若 $\nabla f=\mathbf 0$，則對所有 $\mathbf u$，$D_{\mathbf u}f=0$。
3. $\nabla f\ne\mathbf 0$ 時，增加最快的方向是 $\nabla f$，最大值 $\lVert\nabla f\rVert$。
4. $\nabla f\ne\mathbf 0$ 時，減少最快的方向是 $-\nabla f$，最小值 $-\lVert\nabla f\rVert$。
:::

兩變數的梯度垂直等高**線**，三變數的梯度垂直等位**面**。這就是下一節的起點。

:::example ch13/13.6/8 三變數的梯度 [fold]
求 $f(x,y,z)=x^2+y^2-4z$ 的 $\nabla f(x,y,z)$，並求 $f$ 在 $(2,-1,1)$ 增加最快的方向。

== 步驟
- $f_x=2x,\quad f_y=2y,\quad f_z=-4$ :: 每次只動一個變數。$-4z$ 對 $z$ 微分得 $-4$。
- $\nabla f(x,y,z)=2x\,\mathbf i+2y\,\mathbf j-4\,\mathbf k$ :: 定義 13.10。
- $\nabla f(2,-1,1)=4\,\mathbf i-2\,\mathbf j-4\,\mathbf k$ :: 代入點。$z=1$ 沒有出現，因為 $f_z$ 是常數。
- 增加最快的方向是 $4\,\mathbf i-2\,\mathbf j-4\,\mathbf k$ :: 性質 3。
- $\lVert\nabla f\rVert=\sqrt{16+4+16}=6$ :: 順便求出最大變化率。單位方向是 $\left\langle\frac23,-\frac13,-\frac23\right\rangle$。

== 圖形
$f(2,-1,1)=4+1-4=1$，所以這點在等位面 $x^2+y^2-4z=1$ 上，也就是拋物面 $z=\frac{x^2+y^2-1}4$。梯度的 $\mathbf k$ 分量是負的，指向拋物面的外側下方，和曲面垂直。

== 驗算與錯法
**數值。** 沿單位方向走 $0.01$，到 $(2.006667,\ -1.003333,\ 0.993333)$，$f\approx1.060056$，差商約 $6.006$，靠近 $6$。

**常見錯法。** 把 $f$ 的圖形想成 $z=x^2+y^2-4z$。三變數函數的圖形在四維空間，畫不出來。畫得出來的是等位面 $f=c$。
:::

:::quiz 13.6 觀念
$\nabla f(P)=\mathbf 0$。下列哪個敘述正確？
- [ ] $f$ 在 $P$ 一定是最大值或最小值 :: 不一定。$x^2-y^2$ 在原點的梯度是 $\mathbf 0$，可是那是鞍點。
- [x] $f$ 在 $P$ 可微的話，每個方向的方向導數都是 $0$ :: 對。這是定理 13.11 第 1 條，$\mathbf 0\cdot\mathbf u=0$。
- [ ] 增加最快的方向是任意方向 :: 每個方向的方向導數都是 $0$，沒有「增加最快」的方向。
- [ ] 等高線在 $P$ 和零向量垂直，所以有切線 :: 零向量沒有方向，定理 13.12 明確排除這種點。
:::

## 切平面與法線 {#s137 13.7}

:::why
用球頭銑刀加工曲面時，刀尖是一顆半徑 $R$ 的球。要讓球剛好碰到工件上的 $P$ 而不過切，球心必須放在 $P$ 沿著**法線**往外 $R$ 的地方。每一個加工點都要算一次法線方向。

撞球也是同一件事。忽略摩擦時，兩顆球碰撞的力沿著接觸點的法線（課堂上叫 line of impact），所以被撞的球會沿那條線飛出去，和母球從哪裡來無關。
:::

:::video 13.7
這段錄影和本節的講義內容相同。
:::

### 把曲面寫成 $F(x,y,z)=0$

$z=f(x,y)$ 可以改寫成 $f(x,y)-z=0$。令 $F(x,y,z)=f(x,y)-z$，曲面就是 $F$ 的等位面 $F=0$。

為什麼要多這一步？因為球面 $x^2+y^2+z^2=4$ 不是一個函數的圖形，但它可以寫成 $F=0$。用 $F$ 的寫法，所有曲面用同一套公式。

:::example ch13/13.7/1 認出等位面
$F(x,y,z)=x^2+y^2+z^2-4$。描述等位面 $F(x,y,z)=0$。

== 步驟
- $x^2+y^2+z^2-4=0$ :: 把 $F=0$ 寫出來。
- $x^2+y^2+z^2=4$ :: 移項。左邊是點到原點距離的平方。
- $\sqrt{x^2+y^2+z^2}=2$ :: 開根號，距離不是負的，取正根。
- 圓心在原點、半徑 $2$ 的球面 :: 到原點距離都等於 $2$ 的點。只有球的表面，不含內部。

== 圖形與梯度
$\nabla F=\langle2x,2y,2z\rangle=2\langle x,y,z\rangle$，是位置向量的兩倍，沿著半徑往外指。半徑垂直球面，這正是下面要證明的：$\nabla F$ 垂直等位面。

== 驗算與錯法
**驗算。** $(2,0,0)$、$(0,-2,0)$、$(1,1,\sqrt2)$ 代入都得 $4$，都在球面上。原點代入得 $F=-4\ne0$，不在上面。

**常見錯法。** 說半徑是 $4$。右邊是半徑的平方。
:::

### 為什麼 $\nabla F$ 是法向量

在曲面 $S$ 上任意畫一條通過 $P$ 的曲線 $\mathbf r(t)=\langle x(t),y(t),z(t)\rangle$。它一直留在曲面上，所以 $F(x(t),y(t),z(t))=0$。對 $t$ 微分，用連鎖律：

$$0=F_x\,x'(t)+F_y\,y'(t)+F_z\,z'(t)=\underbrace{\nabla F(x_0,y_0,z_0)}_{\text{梯度}}\cdot\underbrace{\mathbf r'(t_0)}_{\text{切向量}}$$

$\nabla F$ 和**每一條**曲線的切向量都垂直。所以這些切線全部躺在同一個平面上，那個平面的法向量就是 $\nabla F$。

:::definition 13.11（切平面與法線 Tangent plane and normal line）
設 $F$ 在曲面 $S$：$F(x,y,z)=0$ 上的點 $P(x_0,y_0,z_0)$ 可微，且 $\nabla F(x_0,y_0,z_0)\ne\mathbf 0$。

1. 通過 $P$、以 $\nabla F(x_0,y_0,z_0)$ 為法向量的平面，叫 $S$ 在 $P$ 的**切平面**。
2. 通過 $P$、以 $\nabla F(x_0,y_0,z_0)$ 為方向的直線，叫 $S$ 在 $P$ 的**法線**。
:::

:::theorem 13.13（切平面方程式 Equation of tangent plane）
若 $F$ 在 $(x_0,y_0,z_0)$ 可微，$\nabla F(x_0,y_0,z_0)\ne\mathbf 0$，且該點在曲面 $F(x,y,z)=0$ 上，則切平面是
$$\begin{aligned}&F_x(x_0,y_0,z_0)(x-x_0)+F_y(x_0,y_0,z_0)(y-y_0)\\&\quad{}+F_z(x_0,y_0,z_0)(z-z_0)=0\end{aligned}$$
:::

三個條件，少了會怎樣：

- **$F$ 可微**：不然連鎖律不能用，上面的推導就斷了。
- **$\nabla F\ne\mathbf 0$**：法向量是 $\mathbf 0$ 時，方程式變成 $0=0$，不是平面。圓錐 $x^2+y^2-z^2=0$ 的頂點就是這樣，那裡是尖的，本來就沒有切平面。
- **點在曲面上**：不在的話，算出來的平面和曲面無關。動筆前先代一次。

:::strategy 切平面與法線的步驟
1. 全部移到一邊，寫成 $F(x,y,z)=0$。
2. 把點代進 $F$，確認是 $0$。
3. 算 $\nabla F$，代入點，得到數字向量 $\langle a,b,c\rangle$。確認不是 $\mathbf 0$。
4. 切平面：$a(x-x_0)+b(y-y_0)+c(z-z_0)=0$。
5. 法線：$x=x_0+at,\ y=y_0+bt,\ z=z_0+ct$；$a,b,c$ 都不是 $0$ 時可寫成 $\frac{x-x_0}a=\frac{y-y_0}b=\frac{z-z_0}c$。

$\langle a,b,c\rangle$ 可以同除一個非零常數，平面和直線都不變。
:::

:::widget gradient_tangent 移動切點
選一張曲面，用滑桿移動切點 $P$。橘色是切平面，綠色是法線。球面的法線永遠穿過球心。例 2 到例 4 的起始位置就是題目的點，可以拿顯示的切平面方程式對答案。最後選「圓錐頂點」：$\nabla F=\mathbf 0$，切平面消失；把 $x_0$ 移開一格，它又出現了。
:::

:::example ch13/13.7/2 雙曲面的切平面
求雙曲面 $z^2-2x^2-2y^2=12$ 在 $(1,-1,4)$ 的切平面方程式。

== 步驟
- $F(x,y,z)=z^2-2x^2-2y^2-12$ :: 移項，寫成 $F=0$。
- $F(1,-1,4)=16-2-2-12=0$ :: 確認點在曲面上。
- $F_x=-4x,\quad F_y=-4y,\quad F_z=2z$ :: 各別偏微分，常數 $-12$ 消失。
- $\nabla F(1,-1,4)=\langle-4,\ 4,\ 8\rangle$ :: 代入點。$-4\cdot(-1)=4$。不是零向量。
- $-4(x-1)+4(y+1)+8(z-4)=0$ :: 定理 13.13。$y-(-1)=y+1$。
- $-4x+4+4y+4+8z-32=0$ :: 展開。
- $-4x+4y+8z-24=0$ :: 合併常數：$4+4-32=-24$。
- $x-y-2z+6=0$ :: 除以 $-4$，式子比較乾淨。

== 圖形
曲面是上下兩片的雙葉雙曲面，$(1,-1,4)$ 在上面那片。$\nabla F$ 的 $z$ 分量是正的，往上指，指向 $F$ 增加的那一側。

== 驗算與錯法
**點在平面上。** $1-(-1)-8+6=0$，正確。

**平面貼著曲面。** 取附近的 $x=1.1,\ y=-1$。平面給 $z=\frac{1.1+1+6}2=4.05$，曲面給 $z=\sqrt{12+2.42+2}\approx4.05216$。差約 $0.002$，$x$ 走了 $0.1$，誤差只有它的 $2\%$。

**常見錯法一。** 沒代入點，寫成 $-4x(x-1)-4y(y+1)+2z(z-4)=0$。那是二次式，不是平面。偏導數要先變成數字。

**常見錯法二。** $z=4$ 時寫 $(z+4)$，正負號弄反。寫完把點代回去，一秒就查得出來。
:::

:::supp 撞球的 line of impact
靜止的球在表面的 $P$ 點被母球撞到。忽略摩擦，力沿著 $P$ 點的法線作用，也就是 $P$ 和球心的連線，所以被撞的球沿這條線前進。

- 母球本來就沿著法線來（正撞）：在兩球質量相同、碰撞沒有能量損失的理想情形，母球停住，動量全部交給另一顆球。
- 母球從旁邊斜著來：動量只有沿法線的那一份傳過去。母球留下其餘的動量，往旁邊偏。

把母球的動量拆成「沿法線」和「沿切平面」兩份，用的就是和單位法向量做內積，和方向導數是同一個動作。
:::

### 曲面是 $z=f(x,y)$ 時

令 $F(x,y,z)=f(x,y)-z$，則 $F_x=f_x$、$F_y=f_y$、$F_z=-1$，切平面變成

$$f_x(x_0,y_0)(x-x_0)+f_y(x_0,y_0)(y-y_0)-(z-z_0)=0$$

把 $z$ 移過去，就是 $z=z_0+f_x\,(x-x_0)+f_y\,(y-y_0)$。這正是 13.4 節用微分做的線性近似。切平面就是可微函數在那一點最好的「平的」近似。這時 $F_z=-1$，$\nabla F$ 不可能是 $\mathbf 0$，不必另外檢查。

:::example ch13/13.7/3 拋物面的切平面
求拋物面 $z=1-\frac1{10}(x^2+4y^2)$ 在 $\left(1,1,\frac12\right)$ 的切平面方程式。

== 步驟
- $f(1,1)=1-\frac1{10}(1+4)=\frac12$ :: 確認點在曲面上。
- $f_x=-\frac{2x}{10}=-\frac x5,\quad f_y=-\frac{8y}{10}=-\frac{4y}5$ :: $\frac1{10}$ 是常數，$4y^2$ 微分得 $8y$。
- $f_x(1,1)=-\frac15,\quad f_y(1,1)=-\frac45$ :: 代入 $x=1$、$y=1$。
- $-\frac15(x-1)-\frac45(y-1)-\left(z-\frac12\right)=0$ :: 用上面 $z=f(x,y)$ 的公式，$z$ 前面是 $-1$。
- $2(x-1)+8(y-1)+10\left(z-\frac12\right)=0$ :: 乘 $-10$，去掉分母和負號。
- $2x+8y+10z=15$ :: 展開：$-2-8-5=-15$，移到右邊。

== 圖形
拋物面開口朝下，頂點 $(0,0,1)$。$(1,1)$ 在頂點的右上方，兩個方向都在下坡，$y$ 方向陡四倍，所以切平面主要朝 $+y$ 方向往下傾。

== 驗算與錯法
**點在平面上。** $2+8+5=15$，正確。

**換方法。** 寫成線性近似 $z=\frac12-\frac15(x-1)-\frac45(y-1)$。取 $(1.1,1.1)$：平面給 $0.5-0.02-0.08=0.4$，曲面給 $1-\frac{1.21+4.84}{10}=0.395$，很接近。

**常見錯法一。** 忘了 $z$ 那一項的係數是 $-1$，寫成 $+(z-z_0)$。平面會往反方向傾斜。

**常見錯法二。** 令 $F=z-f(x,y)$ 卻沒把 $f_x$、$f_y$ 變號。兩種寫法都可以，整個向量一起差一個負號，不能只變一部分。
:::

:::example ch13/13.7/4 曲面的法線
求曲面 $xyz=12$ 在 $(2,-2,-3)$ 的法線的對稱方程式。

== 步驟
- $F(x,y,z)=xyz-12$ :: 移項成 $F=0$。
- $F(2,-2,-3)=(2)(-2)(-3)-12=0$ :: 點在曲面上。
- $F_x=yz,\quad F_y=xz,\quad F_z=xy$ :: 對一個變數微分時，另外兩個的乘積是常數。
- $\begin{aligned}&F_x=(-2)(-3)=6\\&F_y=(2)(-3)=-6\\&F_z=(2)(-2)=-4\end{aligned}$ :: 小心正負號。
- $\nabla F(2,-2,-3)=\langle6,-6,-4\rangle$ :: 法線的方向向量。
- $x=2+6t,\quad y=-2-6t,\quad z=-3-4t$ :: 通過 $P$、方向是 $\nabla F$ 的直線的參數式。
- $\frac{x-2}6=\frac{y+2}{-6}=\frac{z+3}{-4}$ :: 三式各自解出 $t$，令它們相等。三個分量都不是 $0$，可以這樣寫。

== 圖形
方向也可以約成 $\langle3,-3,-2\rangle$，寫成 $\frac{x-2}3=\frac{y+2}{-3}=\frac{z+3}{-2}$，是同一條直線。

同一點的切平面用同一個向量：$3(x-2)-3(y+2)-2(z+3)=0$，化簡得 $3x-3y-2z=18$。

== 驗算與錯法
**驗算垂直。** 曲面上有曲線 $x=2,\ y=s,\ z=\frac6s$，在 $s=-2$ 的切向量是 $\left\langle0,1,-\frac6{s^2}\right\rangle=\left\langle0,1,-\frac32\right\rangle$。和 $\langle6,-6,-4\rangle$ 的內積是 $0-6+6=0$，垂直。

**常見錯法一。** 把法線寫成平面 $6(x-2)-6(y+2)-4(z+3)=0$。看清楚題目要的是**線**還是**面**。

**常見錯法二。** 對稱式的分子寫 $y-2$、$z-3$。點的座標是 $-2$、$-3$，減掉負數變成加。
:::

:::warn 分量有 0 時，不能寫成對稱式
方向向量是 $\langle3,0,2\rangle$ 時，$\frac{y-y_0}0$ 沒有意義。改寫成參數式，或寫成 $\frac{x-x_0}3=\frac{z-z_0}2,\ y=y_0$。
:::

:::quiz 13.7 計算
球面 $x^2+y^2+z^2=9$ 在 $(1,2,2)$ 的切平面是？
- [ ] $2x+4y+4z=9$ :: 法向量對了，常數錯了。代 $(1,2,2)$：$2+8+8=18\ne9$。
- [x] $x+2y+2z=9$ :: 對。$\nabla F=\langle2,4,4\rangle$，約成 $\langle1,2,2\rangle$。代入點：$1+4+4=9$。
- [ ] $\frac{x-1}2=\frac{y-2}4=\frac{z-2}4$ :: 這是法線，不是切平面。
- [ ] $x+2y+2z=0$ :: 和切平面平行，但通過原點，沒有通過切點。
:::

:::quiz 13.7 觀念
曲面 $F(x,y,z)=0$ 在 $P$ 有 $\nabla F(P)=\mathbf 0$。關於切平面，哪個說法正確？
- [ ] 切平面是 $z=0$ :: 沒有根據。$z=0$ 甚至不一定通過 $P$。
- [ ] 套公式，得到 $0=0$，所以整個空間都是切平面 :: $0=0$ 表示公式沒有給出任何資訊，不是答案。
- [ ] 曲面在 $P$ 一定是尖的 :: 不一定。平面 $z=0$ 寫成 $z^2=0$，梯度是 $\mathbf 0$，曲面卻很平。
- [x] 定理 13.13 的條件不成立，要用別的方法判斷 :: 對。公式不能用，但有沒有切平面要另外看。
:::

### 兩張曲面交線的切線

交線同時在兩張曲面上，所以它的切線同時躺在兩個切平面裡，也就是同時垂直 $\nabla F$ 和 $\nabla G$。同時垂直兩個向量的方向，用**外積**：

$$\text{切線方向}=\nabla F\times\nabla G$$

$\nabla F$ 和 $\nabla G$ 平行時，外積是 $\mathbf 0$，這個方法失效。那時兩張曲面在該點相切。

:::widget gradient_curve 交線的切線
拖滑桿讓 $P$ 沿交線走。藍箭頭是橢球面的法向量，黃箭頭是拋物面的法向量，紅線是切線，同時垂直兩者。按「只看橢球面」，確認紅線貼著它；再換成拋物面。
:::

:::example ch13/13.7/5 交線的切線
求橢球面 $x^2+2y^2+2z^2=20$ 與拋物面 $x^2+y^2+z=4$ 的交線，在 $(0,1,3)$ 的切線。

== 步驟
- $F=x^2+2y^2+2z^2-20,\quad G=x^2+y^2+z-4$ :: 兩張曲面各寫成 $=0$。
- $\begin{aligned}&F(0,1,3)=0+2+18-20=0\\&G(0,1,3)=0+1+3-4=0\end{aligned}$ :: 點同時在兩張曲面上，才在交線上。
- $\nabla F=\langle2x,4y,4z\rangle,\quad\nabla G=\langle2x,2y,1\rangle$ :: 各別求梯度。
- $\nabla F(0,1,3)=\langle0,4,12\rangle,\quad\nabla G(0,1,3)=\langle0,2,1\rangle$ :: 代入點。兩者不平行，外積不會是 $\mathbf 0$。
- $\nabla F\times\nabla G=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\0&4&12\\0&2&1\end{vmatrix}$ :: 切線同時垂直兩個法向量。
- $=(4\cdot1-12\cdot2)\,\mathbf i-(0\cdot1-12\cdot0)\,\mathbf j+(0\cdot2-4\cdot0)\,\mathbf k$ :: 依第一列展開，$\mathbf j$ 項前面是負號。
- $=-20\,\mathbf i$ :: 只剩 $x$ 分量，可以約成 $\mathbf i$。
- $x=t,\quad y=1,\quad z=3$ :: 通過 $(0,1,3)$、平行 $x$ 軸的直線。寫 $x=-20t$ 或 $x=-t$ 也對，是同一條線。

== 圖形
兩張曲面在頂部交出一小圈封閉曲線。圖形對 $yz$ 平面對稱，$(0,1,3)$ 剛好在對稱面上，所以切線一定垂直對稱面，平行 $x$ 軸。

== 驗算與錯法
**驗算垂直。** $\langle-20,0,0\rangle\cdot\langle0,4,12\rangle=0$，$\langle-20,0,0\rangle\cdot\langle0,2,1\rangle=0$。

**換方法。** 切線上的點 $(0.1,1,3)$ 代回：$F=0.01$，$G=0.01$。走了 $0.1$，兩個式子只偏離 $0.01$，是二階的小量，表示真的相切。

**常見錯法一。** 用 $\nabla F+\nabla G$ 或只用一個梯度當方向。梯度是法向量，切線要垂直它們。

**常見錯法二。** 寫成對稱式 $\frac x{-20}=\frac{y-1}0=\frac{z-3}0$。分母不能是 $0$，要用參數式。
:::

### 兩種梯度不要混在一起

:::theorem 13.14（梯度垂直等位面 Gradient is normal to level surfaces）
若 $F$ 在 $(x_0,y_0,z_0)$ 可微且 $\nabla F(x_0,y_0,z_0)\ne\mathbf 0$，則 $\nabla F(x_0,y_0,z_0)$ 垂直於通過 $(x_0,y_0,z_0)$ 的等位面。
:::

| | $\nabla f(x,y)$ | $\nabla F(x,y,z)$ |
|---|---|---|
| 住在哪裡 | $xy$ 平面，兩個分量 | 空間，三個分量 |
| 垂直什麼 | 等高**線** $f=c$ | 等位**面** $F=c$ |
| 用途 | 最陡方向、等高線的法線 | 切平面、曲面的法線 |
| 同一座山 $z=f(x,y)$ | $\langle f_x,f_y\rangle$：地圖上的最陡方向 | $\langle f_x,f_y,-1\rangle$：垂直山坡 |

最後一列是最常搞混的地方。$\nabla f$ **不**垂直曲面 $z=f(x,y)$，它只垂直地圖上的等高線。要垂直曲面，得用三個分量的 $\langle f_x,f_y,-1\rangle$。

:::quiz 13.7 計算
曲面 $z=x^2+y^2$ 在 $(1,1,2)$ 的一個法向量是？
- [ ] $\langle2,2\rangle$ :: 這是 $\nabla f$，是平面上的向量，垂直等高線 $x^2+y^2=2$，不垂直曲面。
- [ ] $\langle2,2,1\rangle$ :: $F=x^2+y^2-z$ 的 $F_z$ 是 $-1$，不是 $1$。
- [x] $\langle2,2,-1\rangle$ :: 對。$F=x^2+y^2-z$，$\nabla F=\langle2x,2y,-1\rangle$。
- [ ] $\langle2,2,2\rangle$ :: 第三個分量不是點的 $z$ 座標。要對 $z$ 微分。
:::

:::quiz 13.7 觀念
要求兩張曲面 $F=0$、$G=0$ 交線的切線方向，應該算什麼？
- [x] $\nabla F\times\nabla G$ :: 對。切線同時垂直兩個法向量，外積正好給這個方向。
- [ ] $\nabla F\cdot\nabla G$ :: 內積是一個數，不是方向。它可以用來求兩個切平面的夾角。
- [ ] $\nabla F+\nabla G$ :: 相加得到的向量還在兩個法向量張開的平面裡，和切線垂直。
- [ ] $\nabla(F-G)$ :: 這是另一張曲面 $F-G=0$ 的法向量。那張曲面也通過交線，但法向量不是切線。
:::

## 考古題練習 {#exams}

下面選自公開的小考與期末考，依方法排列。先自己寫，再打開解答。答案對了也要看右欄，確認理由和你想的一樣。

### 連鎖律

:::exam c2-2026-q2-4b 兩個自變數

== 步驟
- $u=1,\ v=1:\quad x=1^2+1=2,\quad y=1-1^2=0$ :: 只問一點的值，先算出該點的 $x$、$y$。
- $z_x=e^y=e^0=1,\quad z_y=xe^y=2e^0=2$ :: 上段。對 $y$ 微分時 $x$ 是常數倍。
- $x_u=2u=2,\quad y_u=1$ :: 對 $u$ 的下段，$v$ 當常數。
- $x_v=1,\quad y_v=-2v=-2$ :: 對 $v$ 的下段，$u$ 當常數。
- $z_u=z_xx_u+z_yy_u=(1)(2)+(2)(1)=4$ :: 定理 13.7，兩條路徑相加。
- $z_v=z_xx_v+z_yy_v=(1)(1)+(2)(-2)=-3$ :: 上段相同，只換下段。

== 驗算與錯法
**換方法。** 代入：$z=(u^2+v)e^{u-v^2}$。$z_u=2ue^{u-v^2}+(u^2+v)e^{u-v^2}$，在 $(1,1)$ 是 $2+2=4$。$z_v=e^{u-v^2}+(u^2+v)(-2v)e^{u-v^2}$，是 $1-4=-3$。相同。

**常見錯法。** 把 $u=1,\ v=1$ 直接當成 $x=1,\ y=1$，得到 $z_x=e$。中間變數的值要另外算。
:::

:::exam c2-2026-final-4b 三個中間變數

== 步驟
**準備**

- $\begin{aligned}&r=1,\ \theta=\pi\\&x=\cos\pi=-1,\quad y=\sin\pi=0\\&z=1^2\cdot\pi=\pi\end{aligned}$ :: 先算中間變數。
- $\begin{aligned}&w_x=y+z=\pi\\&w_y=x+z=\pi-1\\&w_z=y+x=-1\end{aligned}$ :: $w=xy+yz+zx$，每個變數出現在兩項。

**對 r**

- $x_r=\cos\theta=-1,\quad y_r=\sin\theta=0,\quad z_r=2r\theta=2\pi$ :: $\theta$ 當常數。
- $\frac{\partial w}{\partial r}=\pi(-1)+(\pi-1)(0)+(-1)(2\pi)=-3\pi$ :: 三條路徑相加。

**對 θ**

- $x_\theta=-r\sin\theta=0,\quad y_\theta=r\cos\theta=-1,\quad z_\theta=r^2=1$ :: $r$ 當常數。
- $\frac{\partial w}{\partial\theta}=\pi(0)+(\pi-1)(-1)+(-1)(1)=-\pi$ :: $-\pi+1-1=-\pi$。

== 驗算與錯法
**換方法。** 代入得 $w=r^2\cos\theta\sin\theta+r^3\theta(\sin\theta+\cos\theta)$。對 $r$ 微分：$2r\cos\theta\sin\theta+3r^2\theta(\sin\theta+\cos\theta)$，在 $(1,\pi)$ 是 $0+3\pi(-1)=-3\pi$，相同。

**常見錯法。** $z=r^2\theta$ 同時含 $r$ 和 $\theta$，兩次都要算 $z$ 的路徑。漏掉 $z_r$ 會得到 $-\pi$。
:::

:::exam c2-2024-final-2b 答案要寫成 s 和 t

== 步驟
- $w_x=2\cos(2x+3y),\quad w_y=3\cos(2x+3y)$ :: 內層對 $x$ 微分是 $2$，對 $y$ 是 $3$。
- $x_s=1,\ y_s=1,\quad x_t=1,\ y_t=-1$ :: $y=s-t$ 對 $t$ 微分是 $-1$。
- $\frac{\partial w}{\partial s}=2\cos(2x+3y)+3\cos(2x+3y)=5\cos(2x+3y)$ :: 兩條路徑相加。
- $\frac{\partial w}{\partial t}=2\cos(2x+3y)-3\cos(2x+3y)=-\cos(2x+3y)$ :: $y$ 那條路徑乘 $-1$。
- $2x+3y=2(s+t)+3(s-t)=5s-t$ :: 換回自變數。
- $\frac{\partial w}{\partial s}=5\cos(5s-t),\quad\frac{\partial w}{\partial t}=-\cos(5s-t)$ :: 最後答案只含 $s$、$t$。

== 驗算與錯法
**換方法。** $w=\sin(5s-t)$，直接微分：對 $s$ 得 $5\cos(5s-t)$，對 $t$ 得 $-\cos(5s-t)$。相同。

**常見錯法。** $3(s-t)$ 展開成 $3s-t$。係數要乘進去：$3s-3t$，和 $2t$ 相加才是 $-t$。
:::

### 隱微分

:::exam c2-2025-q2-3b 兩個變數的隱函數

== 步驟
- $F(x,y,z)=xz^2-y\sin z$ :: 右邊已經是 $0$。
- $F_x=z^2,\quad F_y=-\sin z$ :: 對 $x$、$y$ 微分時，$z$ 是常數。
- $F_z=2xz-y\cos z$ :: 對 $z$ 微分時，$x$、$y$ 是常數。
- $\frac{\partial z}{\partial x}=-\frac{F_x}{F_z}=\frac{-z^2}{2xz-y\cos z}$ :: 定理 13.8。
- $\frac{\partial z}{\partial y}=-\frac{F_y}{F_z}=\frac{\sin z}{2xz-y\cos z}$ :: 負負得正。
- 條件：$2xz-y\cos z\ne0$ :: 分母不能是 $0$。

== 驗算與錯法
**換方法。** 直接對 $x$ 微分：$z^2+2xzz_x-y\cos z\,z_x=0$，得 $z_x(2xz-y\cos z)=-z^2$，相同。

**常見錯法。** $F_z$ 寫成 $2xz+y\cos z$。$-y\sin z$ 微分是 $-y\cos z$，負號要留著。
:::

:::exam c2-2024-q2-2b 三個自變數

== 步驟
- $F(x,y,z,w)=w-\sqrt{x-y}-\sqrt{y-z}$ :: 四個變數，要解的是 $w$，所以分母是 $F_w$。
- $F_w=1$ :: 不會是 $0$，公式一定能用。
- $F_x=-\frac1{2\sqrt{x-y}}$ :: $\sqrt u$ 微分得 $\frac1{2\sqrt u}$，內層 $x-y$ 對 $x$ 微分是 $1$。需要 $x\gt y$。
- $F_y=-\frac{-1}{2\sqrt{x-y}}-\frac1{2\sqrt{y-z}}=\frac1{2\sqrt{x-y}}-\frac1{2\sqrt{y-z}}$ :: $y$ 出現在兩個根號裡。第一個的內層導數是 $-1$。
- $F_z=-\frac{-1}{2\sqrt{y-z}}=\frac1{2\sqrt{y-z}}$ :: 內層 $y-z$ 對 $z$ 微分是 $-1$。需要 $y\gt z$。
- $\frac{\partial w}{\partial x}=-\frac{F_x}{F_w}=\frac1{2\sqrt{x-y}}$ :: 除以 $1$，只換負號。
- $\frac{\partial w}{\partial y}=-\frac{F_y}{F_w}=-\frac1{2\sqrt{x-y}}+\frac1{2\sqrt{y-z}}$ :: 兩項都要變號。
- $\frac{\partial w}{\partial z}=-\frac{F_z}{F_w}=-\frac1{2\sqrt{y-z}}$ :: 同樣的做法。

== 驗算與錯法
**換方法。** $w=\sqrt{x-y}+\sqrt{y-z}$ 可以直接解出來，直接偏微分得到相同的三個答案。

**快速檢查。** 三個偏導數加起來是 $0$。合理，因為 $x$、$y$、$z$ 同時加同一個數，$w$ 不變。

**常見錯法。** $\frac{\partial w}{\partial y}$ 只寫一項。$y$ 影響兩個根號，兩份都要算。
:::

### 方向導數與最陡方向

:::exam c2-2026-q2-5 從 P 往 Q，還有最陡方向

== 步驟
**從 P 往 Q 的方向導數**

- $\overrightarrow{PQ}=\langle4-1,\ 6-2\rangle=\langle3,4\rangle,\quad\lVert\overrightarrow{PQ}\rVert=5$ :: 終點減起點，再算長度。
- $\mathbf u=\left\langle\frac35,\frac45\right\rangle$ :: 單位化。
- $\nabla f=\left\langle\frac{2x}{1+x^2+y^2},\ \frac{2y}{1+x^2+y^2}\right\rangle$ :: $\ln u$ 微分得 $\frac{u'}u$。
- $\nabla f(1,2)=\left\langle\frac26,\frac46\right\rangle=\left\langle\frac13,\frac23\right\rangle$ :: $1+1+4=6$。
- $D_{\mathbf u}f=\frac13\cdot\frac35+\frac23\cdot\frac45=\frac3{15}+\frac8{15}=\frac{11}{15}$ :: 定理 13.10。

**最陡上升**

- $\lVert\nabla f(1,2)\rVert=\sqrt{\frac19+\frac49}=\frac{\sqrt5}3$ :: 最大的變化率。
- 方向 $\frac{\nabla f}{\lVert\nabla f\rVert}=\left\langle\frac1{\sqrt5},\frac2{\sqrt5}\right\rangle$ :: $\langle\frac13,\frac23\rangle$ 和 $\langle1,2\rangle$ 同方向，除以 $\sqrt5$。

== 驗算與錯法
**大小合理。** $\frac{11}{15}\approx0.733$，最大值 $\frac{\sqrt5}3\approx0.745$。沒有超過最大值，而且很接近，因為 $\langle3,4\rangle$ 和 $\langle1,2\rangle$ 的方向只差約 $10^\circ$。

**常見錯法。** 用 $\langle3,4\rangle$ 直接內積得 $\frac{11}3\approx3.67$，比最大值還大，一看就知道錯。
:::

:::exam c2-2026-final-5a 梯度與方向導數

== 步驟
- $f_x=e^y,\quad f_y=xe^y+2y$ :: 對 $x$ 微分時 $e^y$ 是常數，$y^2$ 消失。
- $\nabla f(2,0)=\langle e^0,\ 2e^0+0\rangle=\langle1,2\rangle$ :: 代 $x=2$、$y=0$。
- $\lVert\mathbf u\rVert=\sqrt{\frac9{25}+\frac{16}{25}}=1$ :: 先確認方向已經是單位向量。
- $D_{\mathbf u}f(2,0)=1\cdot\frac35+2\cdot\frac45=\frac{11}5$ :: 內積。

== 驗算與錯法
**數值。** 走 $0.01$ 到 $(2.006,\ 0.008)$：$f\approx2.006e^{0.008}+0.000064\approx2.022176$，$f(2,0)=2$，差商約 $2.218$，靠近 $2.2$。

**大小合理。** 最大值是 $\sqrt5\approx2.236$，$2.2$ 沒有超過。

**常見錯法。** $f_y$ 漏掉 $xe^y$，只寫 $2y$，得到 $\nabla f=\langle1,0\rangle$。
:::

:::exam c2-2026-final-5b 最陡下降

== 步驟
- $\nabla f(2,0)=\langle1,2\rangle$ :: 沿用 (a)。
- 方向：$-\nabla f(2,0)=\langle-1,-2\rangle$ :: 定理 13.11 第 3 條。
- 單位向量：$\frac{\langle-1,-2\rangle}{\sqrt{1+4}}=\left\langle-\frac1{\sqrt5},-\frac2{\sqrt5}\right\rangle$ :: 除以長度。
- 變化率：$-\lVert\nabla f(2,0)\rVert=-\sqrt5$ :: 最小的方向導數，負號表示下降。

== 驗算與錯法
**驗算。** 直接內積：$\langle1,2\rangle\cdot\left\langle-\frac1{\sqrt5},-\frac2{\sqrt5}\right\rangle=-\frac5{\sqrt5}=-\sqrt5$，相同。

**常見錯法。** 變化率寫成 $\sqrt5$。題目問的是沿下降方向的變化率，要有負號。
:::

:::exam c2-2025-q2-4 最小增加

== 步驟
**a.**

- $\overrightarrow{PQ}=\langle5,12\rangle,\quad\lVert\overrightarrow{PQ}\rVert=\sqrt{25+144}=13$ :: 終點減起點。
- $\mathbf u=\left\langle\frac5{13},\frac{12}{13}\right\rangle$ :: 單位化。
- $f_x=-e^{-x}\cos y,\quad f_y=-e^{-x}\sin y$ :: $e^{-x}$ 微分得 $-e^{-x}$，$\cos y$ 微分得 $-\sin y$。
- $\nabla f(1,0)=\left\langle-\frac1e,\ 0\right\rangle$ :: $\cos0=1$，$\sin0=0$。
- $D_{\mathbf u}f(1,0)=-\frac1e\cdot\frac5{13}+0=-\frac5{13e}$ :: 內積。

**b.**

- 方向：$-\nabla f(1,0)=\frac1e\,\mathbf i$，也就是 $\mathbf i$ 的方向 :: 增加率最小（下降最快）的方向是 $-\nabla f$。
- 最小變化率：$-\lVert\nabla f(1,0)\rVert=-\frac1e$ :: $\sqrt{\frac1{e^2}+0}=\frac1e$。

== 驗算與錯法
**驗算。** 沿 $\mathbf i$ 走就是 $f_x(1,0)=-\frac1e\approx-0.368$。(a) 的答案 $-\frac5{13e}\approx-0.141$ 比它大，合理，因為 $-\frac1e$ 是最小值。

**常見錯法。** 把 minimum increase 解讀成「變化率最接近 $0$」，答成和梯度垂直的方向 $\mathbf j$。最小值是負的，不是 $0$。
:::

:::exam c2-2024-q2-3 反過來求方向

== 步驟
- $f_x=y\cos(xy),\quad f_y=2y+x\cos(xy)$ :: $\sin(xy)$ 對 $x$ 微分，內層給 $y$；對 $y$ 微分，內層給 $x$。
- $\nabla f(0,1)=\langle1\cdot\cos0,\ 2+0\rangle=\langle1,2\rangle$ :: 代 $x=0$、$y=1$。
- 設 $\mathbf u=\langle p,q\rangle$，則 $p+2q=1$ :: 方向導數 $\nabla f\cdot\mathbf u$ 要等於 $1$。
- $p^2+q^2=1$ :: $\mathbf u$ 必須是單位向量，這是第二個方程式。
- $(1-2q)^2+q^2=1$ :: 由第一式 $p=1-2q$ 代入。
- $5q^2-4q=0\ \Rightarrow\ q(5q-4)=0$ :: 展開 $1-4q+4q^2+q^2=1$，兩邊的 $1$ 消掉。
- $q=0,\ p=1$ 或 $q=\frac45,\ p=-\frac35$ :: 代回 $p=1-2q$。
- $\mathbf u=\mathbf i$ 或 $\mathbf u=-\frac35\mathbf i+\frac45\mathbf j$ :: 有兩個方向。

== 驗算與錯法
**驗算。** $\langle1,2\rangle\cdot\langle1,0\rangle=1$；$\langle1,2\rangle\cdot\left\langle-\frac35,\frac45\right\rangle=-\frac35+\frac85=1$。長度都是 $1$。

**為什麼是兩個。** 最大值是 $\sqrt5\gt1$，所以 $\cos\phi=\frac1{\sqrt5}$，在 $\nabla f$ 的左右兩側各有一個角度。

**常見錯法。** 兩邊除以 $q$，只剩 $q=\frac45$，漏掉 $q=0$。要用因式分解。
:::

:::exam c2-2024-final-3 積分定義的函數

== 步驟
- 令 $u=2y-x^2$，$f=\int_1^ue^t\,dt$，$\frac{df}{du}=e^u$ :: 微積分基本定理（4.4 節）：對積分上限微分，得到被積函數代上限。
- $f_x=e^{2y-x^2}\cdot(-2x)$ :: 連鎖律，$u$ 對 $x$ 微分得 $-2x$。
- $f_y=e^{2y-x^2}\cdot2$ :: $u$ 對 $y$ 微分得 $2$。
- $\nabla f=2e^{2y-x^2}\langle-x,\ 1\rangle$ :: 提出共同的正數 $2e^{2y-x^2}$。第二個分量是 $1$，所以梯度永遠不是 $\mathbf 0$。
- 方向：$\frac{\langle-x,1\rangle}{\sqrt{x^2+1}}$ :: 正的倍數不影響方向，只要單位化 $\langle-x,1\rangle$。
- 變化率：$\lVert\nabla f\rVert=2e^{2y-x^2}\sqrt{x^2+1}$ :: 正的常數可以提到長度外面。

== 驗算與錯法
**換方法。** 直接積分：$f=e^{2y-x^2}-e$，微分後得到相同的 $f_x$、$f_y$。

**代一點。** 在 $(0,0)$：方向 $\mathbf j$，變化率 $2$。$f(0,y)=e^{2y}-e$，在 $y=0$ 的導數確實是 $2$。

**常見錯法。** 只寫 $f_x=e^{2y-x^2}$，忘了乘上限的導數 $-2x$。
:::

:::exam c2-2025-final-4 三變數的最大變化率

== 步驟
**a.** 令 $\rho=\sqrt{x+y+z^2}$。

- $\frac{\partial\rho}{\partial x}=\frac1{2\rho},\quad\frac{\partial\rho}{\partial y}=\frac1{2\rho},\quad\frac{\partial\rho}{\partial z}=\frac{2z}{2\rho}=\frac z\rho$ :: 根號微分再乘內層導數，內層對 $z$ 是 $2z$。
- $\nabla f=\frac{e^\rho}{2\rho}\,\mathbf i+\frac{e^\rho}{2\rho}\,\mathbf j+\frac{ze^\rho}\rho\,\mathbf k$ :: $e^\rho$ 微分還是 $e^\rho$，再乘 $\rho$ 的偏導數。需要 $x+y+z^2\gt0$。

**b.**

- $\rho(5,0,2)=\sqrt{5+0+4}=3$ :: 先算根號。
- $\nabla f(5,0,2)=\frac{e^3}6\,\mathbf i+\frac{e^3}6\,\mathbf j+\frac{2e^3}3\,\mathbf k$ :: 代入 $\rho=3$、$z=2$。
- $=\frac{e^3}6\langle1,1,4\rangle$ :: 提出公因數，方向就是 $\langle1,1,4\rangle$。
- $\lVert\nabla f\rVert=\frac{e^3}6\sqrt{1+1+16}=\frac{e^3}6\cdot3\sqrt2=\frac{e^3\sqrt2}2=\frac{e^3}{\sqrt2}$ :: 最大的方向導數。$\sqrt{18}=3\sqrt2$。

== 驗算與錯法
**驗算。** 沿 $\mathbf u=\frac{\langle1,1,4\rangle}{3\sqrt2}$ 內積：$\frac{e^3}6\cdot\frac{18}{3\sqrt2}=\frac{e^3}{\sqrt2}\approx14.20$，相同。

**常見錯法。** $z$ 分量寫成 $\frac{e^\rho}{2\rho}$，漏掉內層的 $2z$。
:::

### 切平面、法線與交線

:::exam c2-2026-q2-4c 切平面

== 步驟
- $\begin{aligned}&F=x^2-y^2+z^2-1\\&F(1,1,1)=1-1+1-1=0\end{aligned}$ :: 寫成 $F=0$，確認點在曲面上。
- $\nabla F=\langle2x,-2y,2z\rangle$ :: 注意 $-y^2$ 微分得 $-2y$。
- $\nabla F(1,1,1)=\langle2,-2,2\rangle$ :: 不是零向量，當作法向量。
- $2(x-1)-2(y-1)+2(z-1)=0$ :: 定理 13.13。
- $x-y+z=1$ :: 除以 $2$，常數 $-1+1-1=-1$ 移到右邊。

== 驗算與錯法
**驗算。** 點代入：$1-1+1=1$。附近的點 $x=1.1,\ y=1$：平面給 $z=0.9$，曲面給 $z=\sqrt{1-1.21+1}\approx0.8888$，很接近。

**常見錯法。** 法向量寫成 $\langle2,2,2\rangle$，漏掉 $y$ 的負號。
:::

:::exam c2-2026-final-4c 切平面與法線

== 步驟
- $\begin{aligned}&F=x^2+2y^2+3z^2-12\\&F(1,2,1)=1+8+3-12=0\end{aligned}$ :: 點在曲面上。
- $\nabla F=\langle2x,4y,6z\rangle$ :: 各別偏微分。
- $\nabla F(1,2,1)=\langle2,8,6\rangle$ :: 代入點。也可以約成 $\langle1,4,3\rangle$。
- $2(x-1)+8(y-2)+6(z-1)=0$ :: 切平面。
- $x+4y+3z=12$ :: 除以 $2$ 得 $(x-1)+4(y-2)+3(z-1)=0$，常數 $1+8+3=12$。
- $x=1+2t,\quad y=2+8t,\quad z=1+6t$ :: 法線：通過 $(1,2,1)$，方向 $\langle2,8,6\rangle$，$t$ 是任意實數。

== 驗算與錯法
**驗算。** 切平面代 $(1,2,1)$：$1+8+3=12$，正確。法線取 $t=0$ 得到切點。

**常見錯法。** 只寫切平面就交卷。題目問兩件事，法線也要寫出來。
:::

:::exam c2-2025-q2-3c 含三角函數的等位面

== 步驟
- $\begin{aligned}&F=z^5+(\sin x)z^3+yz-4\\&F(0,3,1)=1+0+3-4=0\end{aligned}$ :: 點在曲面上。
- $F_x=(\cos x)z^3$ :: 只有中間那項含 $x$，$z^3$ 是常數倍。
- $F_y=z$ :: 只有 $yz$ 含 $y$。
- $F_z=5z^4+3(\sin x)z^2+y$ :: 三項都含 $z$。
- $\nabla F(0,3,1)=\langle1,\ 1,\ 8\rangle$ :: $\cos0=1$；$5+0+3=8$。
- $1(x-0)+1(y-3)+8(z-1)=0$ :: 定理 13.13。
- $x+y+8z=11$ :: 常數 $3+8=11$。

== 驗算與錯法
**驗算。** 點代入：$0+3+8=11$，正確。附近取 $x=0.1,\ y=3$：平面給 $z=0.9875$，代回 $F\approx0.9391+0.0961+2.9625-4\approx-0.002$，幾乎是 $0$。

**常見錯法。** $F_z$ 漏掉 $yz$ 對 $z$ 微分得到的 $y$，算成 $5$。
:::

:::exam c2-2024-q2-2c 交線的切線

== 步驟
- $F=x^2+y^2+z^2-4,\quad G=(x-1)^2+y^2-1$ :: 球面和圓柱面，各寫成 $=0$。
- $\begin{aligned}&F(1,1,\sqrt2)=1+1+2-4=0\\&G(1,1,\sqrt2)=0+1-1=0\end{aligned}$ :: 點在交線上。
- $\nabla F=\langle2x,2y,2z\rangle\to\langle2,2,2\sqrt2\rangle$ :: 代入點。
- $\nabla G=\langle2(x-1),2y,0\rangle\to\langle0,2,0\rangle$ :: $G$ 裡沒有 $z$，第三個分量是 $0$。
- $\nabla F\times\nabla G=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\2&2&2\sqrt2\\0&2&0\end{vmatrix}$ :: 切線同時垂直兩個法向量。
- $=(0-4\sqrt2)\,\mathbf i-(0-0)\,\mathbf j+(4-0)\,\mathbf k=\langle-4\sqrt2,0,4\rangle$ :: 依第一列展開。
- 方向約成 $\langle-\sqrt2,0,1\rangle$ :: 除以 $4$，方向不變。
- $x=1-\sqrt2\,t,\quad y=1,\quad z=\sqrt2+t$ :: 通過 $(1,1,\sqrt2)$ 的參數式。

== 驗算與錯法
**驗算垂直。** $\langle-\sqrt2,0,1\rangle\cdot\langle2,2,2\sqrt2\rangle=-2\sqrt2+2\sqrt2=0$，和 $\langle0,2,0\rangle$ 的內積也是 $0$。

**常見錯法。** 只把 $z=\sqrt2$ 固定，用平面曲線算切線。交線在空間裡，$z$ 也在變。
:::

## 建議習題 {#homework}

課本：Larson《Calculus》第 12 版。題目請看課本，這裡只列題號。手上是第 11 版的話，13.7 的題號不同，寫在括號裡，其他兩節相同。

| 節 | 題號 | 主要練習 |
|---|---|---|
| 13.5 | 5、9、16、21、24、29、34、37 | 連鎖律、先代入再微分、隱微分 |
| 13.6 | 4、9、13、17、24、27、31、42、57 | 方向導數、梯度、最陡方向、等高線的法向量 |
| 13.7 | 19、21、23、25、27、29、31、33（第 11 版：17、19、21、23、25、27、29、31） | 切平面、法線、交線的切線 |

做的時候守兩個規則：看到方向，先寫「長度是多少」；寫完切平面，先把點代回去。

## 速查表 {#cheat}

| 要求什麼 | 公式 | 先檢查 |
|---|---|---|
| $\frac{dw}{dt}$ | $w_x\frac{dx}{dt}+w_y\frac{dy}{dt}$ | $f$ 可微；每條路徑都算到 |
| $\frac{\partial w}{\partial s}$ | $w_xx_s+w_yy_s$ | 每條路徑都停在 $s$ |
| $\frac{dy}{dx}$（$F(x,y)=0$） | $-\frac{F_x}{F_y}$ | $F_y\ne0$ |
| $\frac{\partial z}{\partial x}$（$F(x,y,z)=0$） | $-\frac{F_x}{F_z}$ | $F_z\ne0$ |
| 方向導數 | $\nabla f\cdot\mathbf u$ | $\lVert\mathbf u\rVert=1$，$f$ 可微 |
| 增加最快 | 方向 $\nabla f$，變化率 $\lVert\nabla f\rVert$ | $\nabla f\ne\mathbf 0$ |
| 減少最快 | 方向 $-\nabla f$，變化率 $-\lVert\nabla f\rVert$ | $\nabla f\ne\mathbf 0$ |
| 等高線的法向量 | $\nabla f=\langle f_x,f_y\rangle$ | $\nabla f\ne\mathbf 0$ |
| 切平面 | $\nabla F(P)\cdot\langle x-x_0,\ y-y_0,\ z-z_0\rangle=0$ | $\nabla F\ne\mathbf 0$，點在曲面上 |
| 法線 | $P+t\,\nabla F(P)$ | 分量有 $0$ 就用參數式 |
| 交線的切線方向 | $\nabla F\times\nabla G$ | 兩個梯度不平行 |

**交卷前三秒檢查**

- 方向導數的絕對值不能超過 $\lVert\nabla f\rVert$。超過了，多半是沒有單位化。
- 切平面代入切點要成立。
- 「方向」答向量，「變化率」答數。

:::quiz 綜合
$f(x,y)=xy$。在 $(2,1)$ 沿 $\mathbf v=\langle3,4\rangle$ 方向的方向導數是？
- [ ] $11$ :: 這是 $\langle1,2\rangle\cdot\langle3,4\rangle$，沒有除以 $\lVert\mathbf v\rVert=5$。它超過最大值 $\sqrt5$，一看就知道錯。
- [ ] $2$ :: 把 $\nabla f$ 寫成 $\langle x,y\rangle=\langle2,1\rangle$ 了。$xy$ 對 $x$ 微分得 $y$，對 $y$ 微分得 $x$。
- [ ] $\sqrt5$ :: 這是 $\lVert\nabla f\rVert$，所有方向中的最大值。
- [x] $\frac{11}5$ :: 對。$\nabla f=\langle y,x\rangle=\langle1,2\rangle$，$\frac{1\cdot3+2\cdot4}5=\frac{11}5$。
:::

:::quiz 綜合
山的高度是 $z=f(x,y)$。你想沿著**同樣高度**走，應該往哪個方向？
- [ ] $\nabla f$ 的方向 :: 那是上升最快的方向。
- [ ] $-\nabla f$ 的方向 :: 那是下降最快的方向。
- [x] 和 $\nabla f$ 垂直的方向 :: 對。沿等高線走，$\nabla f\cdot\mathbf u=0$。左右兩個方向都可以。
- [ ] 往最高點的方向 :: 往最高點走，高度會改變。
:::

:::quiz 綜合
把球頭銑刀放到曲面 $F(x,y,z)=0$ 上的 $P$，需要曲面在 $P$ 的法線方向。應該算什麼？
- [x] $\nabla F(P)$，三個分量 :: 對。$\nabla F$ 垂直等位面。再除以長度、乘上刀具半徑，就是球心的偏移量。
- [ ] $\nabla f=\langle f_x,f_y\rangle$，兩個分量 :: 這是地圖上的最陡方向，沒有高度分量，不垂直曲面。
- [ ] $\nabla F(P)\times P$ :: 外積和 $\nabla F$ 垂直，不可能是法線方向。
- [ ] $F(P)$ 的值 :: $P$ 在曲面上，$F(P)=0$，沒有方向的資訊。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。說得出理由才算會。

:::cards
- 連鎖律 Chain Rule :: 每條路徑的導數相乘，不同路徑相加。
- $\frac{dw}{dt}$ 和 $\frac{\partial w}{\partial t}$ 差在哪？ :: 最後只剩一個自變數寫 $d$，還有別的自變數寫 $\partial$。
- 連鎖律需要 $f$ 滿足什麼？ :: 可微。只有偏導數存在不夠。
- 隱微分公式 :: $F(x,y)=0$ 時 $\frac{dy}{dx}=-\frac{F_x}{F_y}$，要 $F_y\ne0$。
- $F_y=0$、$F_x\ne0$ 代表什麼？ :: 切線鉛直，$\frac{dy}{dx}$ 不存在。
- $\frac{\partial z}{\partial y}$（$F(x,y,z)=0$） :: $-\frac{F_y}{F_z}$，分母是要解的變數。
- 方向導數 directional derivative :: 沿單位向量 $\mathbf u$ 走，$f$ 每單位距離的變化率。
- 為什麼 $\mathbf u$ 要是單位向量？ :: 這樣 $\lvert t\rvert$ 才等於走的距離。否則答案會多乘一個向量長度。
- 梯度 gradient $\nabla f$ :: 向量 $\langle f_x,f_y\rangle$，畫在 $xy$ 平面上。
- 方向導數的內積公式 :: $D_{\mathbf u}f=\nabla f\cdot\mathbf u=\lVert\nabla f\rVert\cos\phi$
- 增加最快的方向與變化率 :: 方向 $\nabla f$，變化率 $\lVert\nabla f\rVert$。
- minimum increase 是什麼？ :: 下降最快。方向 $-\nabla f$，變化率 $-\lVert\nabla f\rVert$。
- $\nabla f=\mathbf 0$ 時 :: 每個方向導數都是 $0$，沒有最陡方向。
- 梯度和等高線的關係 :: 互相垂直（$\nabla f\ne\mathbf 0$ 時）。
- 切平面 tangent plane :: 通過 $P$、法向量是 $\nabla F(P)$ 的平面。
- 法線 normal line :: 通過 $P$、方向是 $\nabla F(P)$ 的直線。
- $z=f(x,y)$ 的法向量 :: $\langle f_x,f_y,-1\rangle$，三個分量。
- 交線的切線方向 :: $\nabla F\times\nabla G$，同時垂直兩個法向量。
- 哪種點沒有定理 13.13 的切平面？ :: $\nabla F=\mathbf 0$ 的點，例如圓錐頂點。
:::
