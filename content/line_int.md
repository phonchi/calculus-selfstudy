# 向量場、線積分與格林定理

**這一頁讀完，你要能做到**

- 看著向量場的箭頭說出它在描述什麼，並算出旋度與散度。
- 分清楚兩種線積分：$\int_C f\,ds$ 不管方向，$\int_C\mathbf F\cdot d\mathbf r$ 反過來走會變號。
- 檢查一個場是不是保守場，是的話求出位勢函數，用「終點減起點」算功。
- 用格林定理把繞一圈的線積分換成二重積分，並說出方向與條件。
- 說明為什麼區域有洞時，$\frac{\partial M}{\partial y}=\frac{\partial N}{\partial x}$ 還不夠。

**怎麼讀。** 第 15 章是自主學習的內容。整頁只有一條主線：把微積分基本定理從一條線段搬到曲線，再搬到平面區域。時間不夠的話，先讀 15.2 的兩種線積分和 15.3 的基本定理，再讀 15.4。例題先按「遮住，自己先算」，寫完一行再對。

**先檢查先備知識。** 卡住的那一題，先補起來再往下讀。

:::qa 1. $f(x,y)=x^2y-\frac{y^2}2$ 的梯度是什麼？它和等高線有什麼關係？
$\nabla f=\langle2xy,\ x^2-y\rangle$。梯度和通過那一點的等高線垂直，指向 $f$ 增加最快的方向。做不出來，先讀 [13.6 方向導數與梯度](gradient.html#s136)。
:::
:::qa 2. 從 $(0,0)$ 到 $(3,4)$ 的線段，怎麼寫成參數式？
$\mathbf r(t)=\langle3t,4t\rangle$，$0\le t\le1$。速度 $\mathbf r'(t)=\langle3,4\rangle$，長度 $5$。向量值函數的微分在 [12.2 節](vectors.html)。
:::
:::qa 3. $\langle1,2\rangle\cdot\langle3,-1\rangle$ 是多少？正負號代表什麼？
$3-2=1$。正的表示兩個向量的夾角小於 $90^\circ$。內積除以第二個向量的長度，就是第一個向量在它方向上的分量。功的計算全靠這件事。
:::
:::qa 4. $\displaystyle\iint_R x^2\,dA$，$R$ 是半徑 $3$ 的圓盤，用極座標怎麼寫？
$\displaystyle\int_0^{2\pi}\int_0^3r^2\cos^2\theta\cdot r\,dr\,d\theta$，不要漏掉 $dA$ 的 $r$。忘了就回去讀 [14.3 節](double_int.html)。
:::
:::qa 5. $\displaystyle\int_0^{\pi}\sin^2t\,dt$ 怎麼算？
用 $\sin^2t=\frac{1-\cos2t}2$，得 $\frac\pi2$。沿著圓做線積分，常常會變成這種積分（8.3 節）。
:::

## 向量場 {#s151 15.1}

:::why
筆電的散熱風扇一轉，機殼裡每個位置的空氣都有自己的速度：有大小，也有方向。把每一點的速度都畫成箭頭，就是一個**向量場**。流體模擬軟體給你的彩色箭頭圖，畫的就是它。

看著這張圖，工程師會問兩個問題：這裡的氣流會不會打轉？這裡的空氣是往外散還是往內擠？這一節的旋度與散度，就是這兩個問題的答案。
:::

:::video 15.1
:::

### 每一點都有一個箭頭

第 12 章的向量值函數 $\mathbf r(t)$，輸入一個數，輸出一個向量，畫出來是一條曲線。向量場輸入的是一個**點**，輸出一個向量，畫出來是滿地的箭頭。

:::definition 15.1（向量場 Vector field）
平面區域 $R$ 上的向量場是一個函數 $\mathbf F$，它對 $R$ 中每一點指定一個向量 $\mathbf F(x,y)$。空間立體區域 $Q$ 上的向量場，對 $Q$ 中每一點指定一個向量 $\mathbf F(x,y,z)$。
:::

用分量寫是 $\mathbf F=M\,\mathbf i+N\,\mathbf j$，空間中是 $\mathbf F=M\,\mathbf i+N\,\mathbf j+P\,\mathbf k$。$M$、$N$、$P$ 都是位置的函數。三個分量在一點都連續，$\mathbf F$ 才在那一點連續。

常見的向量場有三種：

| 種類 | 例子 | 箭頭的樣子 |
|---|---|---|
| 梯度場 | $f=x^2y+3xy^3$ 的梯度 | 每個箭頭指向 $f$ 增加最快的方向 |
| 速度場 | 輪子轉動時的速度 | 離軸越遠，箭頭越長 |
| 力場 | 重力、靜電力 | 都指向（或背離）中心，越近越長 |

第一種直接算就好：
$$\nabla f=(2xy+3y^3)\,\mathbf i+(x^2+9xy^2)\,\mathbf j$$
三個變數也一樣。$f=x^2+y^2+z^2$ 的梯度場是 $2x\,\mathbf i+2y\,\mathbf j+2z\,\mathbf k$，每個箭頭都背離原點。

**轉動的輪子。** 角速度 $\omega$（弧度／秒）、逆時針轉動的圓盤，在 $(x,y)$ 的速度是
$$\mathbf v=-\omega y\,\mathbf i+\omega x\,\mathbf j$$
它和位置向量 $\langle x,y\rangle$ 垂直，大小是 $\omega\sqrt{x^2+y^2}$。轉速 $3000$ rpm 是 $\omega\approx314$ 弧度／秒，離軸 $6$ cm 的輪緣速度大約 $18.8$ m/s。

**重力場。** 原點有質量 $m_2$，$(x,y,z)$ 處有質量 $m_1$。令 $\mathbf r=\langle x,y,z\rangle$，$\mathbf u=\frac{\mathbf r}{\lVert\mathbf r\rVert}$ 是從原點指向該點的單位向量，則
$$\mathbf F=\frac{-Gm_1m_2}{\lVert\mathbf r\rVert^2}\,\mathbf u$$
負號表示吸引，力指向原點。離原點一樣遠的地方，力一樣大。有這兩個性質的場叫**中心力場**（central force field）。

靜電力的形式完全一樣，$\mathbf F=\frac{cq_1q_2}{\lVert\mathbf r\rVert^2}\mathbf u$。同號電荷時係數是正的，力往外推。

:::definition 15.2（平方反比場 Inverse square field）
設 $\mathbf r=x\,\mathbf i+y\,\mathbf j+z\,\mathbf k$ 是位置向量，$\mathbf u=\frac{\mathbf r}{\lVert\mathbf r\rVert}$。若
$$\mathbf F(x,y,z)=\frac k{\lVert\mathbf r\rVert^2}\,\mathbf u,\qquad k\text{ 是實數}$$
則 $\mathbf F$ 稱為平方反比場。它在原點沒有定義。
:::

:::predict 在 $\mathbf F=-y\,\mathbf i+x\,\mathbf j$ 裡放一顆粒子，讓它每一刻都順著箭頭走。它會走出什麼路線？
繞著原點走圓。箭頭 $\langle-y,x\rangle$ 和位置 $\langle x,y\rangle$ 的內積是 $-xy+xy=0$，一直和半徑垂直，所以離原點的距離不變。
:::

:::widget line_int_field 放一顆粒子，看它怎麼走
在圖上點一下放粒子，再拖「粒子走了多久」。紅箭頭是粒子所在位置的 $\mathbf F$。

1. 選例題 2 的場。綠色等高線一直和紅箭頭垂直，這是梯度場的特徵。
2. 換成「旋轉的輪子」，把時間拉到底。粒子回到出發點，這種場不可能是梯度場。
3. 選「剪流」和「例題 5(a)」，看右邊兩個偏導數是不是相等。
4. 按「只看方向」。有些場的箭頭差很多倍，畫成一樣長才看得清楚方向。
:::

::::example ch15/15.1/2 畫出向量場
畫出向量場 $\mathbf F(x,y)=2x\,\mathbf i+y\,\mathbf j$ 中的一些向量。

== 步驟
- $\lVert\mathbf F(x,y)\rVert=\sqrt{(2x)^2+y^2}=\sqrt{4x^2+y^2}$ :: 箭頭有無限多個，畫不完。挑一批長度相同的來畫，規律比較容易看出來，所以先算長度。
- $\sqrt{4x^2+y^2}=c\ \Rightarrow\ 4x^2+y^2=c^2$ :: 令長度等於常數 $c$，兩邊平方。
- $\frac{x^2}{(c/2)^2}+\frac{y^2}{c^2}=1$ :: 同除以 $c^2$。這是橢圓，$x$ 方向半軸 $\frac c2$，$y$ 方向半軸 $c$。
- $c=1$：$\mathbf F\left(\tfrac12,0\right)=\langle1,0\rangle,\quad\mathbf F(0,1)=\langle0,1\rangle$ :: 在半軸是 $\frac12$ 和 $1$ 的橢圓上取點。箭頭長度都是 $1$。
- $c=2$：$\mathbf F(1,0)=\langle2,0\rangle,\quad\mathbf F(0,2)=\langle0,2\rangle$ :: 在半軸是 $1$ 和 $2$ 的橢圓上取點。箭頭長度都是 $2$。
- 把箭尾放在該點，畫出 $\langle2x,y\rangle$ :: $x\gt0$ 時往右，$y\gt0$ 時往上，所以箭頭全部往外指。換到其他象限只差正負號，圖形對稱。

== 圖形與意義
在上面的互動選「例題 2」就是這個場。箭頭往外，左右方向比上下方向長，因為 $x$ 分量乘了 $2$。

**兩種曲線不要混在一起。** 箭頭**等長**的曲線是 $4x^2+y^2=c^2$。和箭頭**垂直**的曲線是 $x^2+\frac{y^2}2=$ 常數，它是 $f=x^2+\frac{y^2}2$ 的等高線，因為 $\nabla f=\langle2x,y\rangle$。兩族都是橢圓，扁的程度不同。

== 驗算與錯法
**檢查一個不在軸上的點。** 取 $\left(\frac{\sqrt2}4,\frac{\sqrt2}2\right)$：$4\cdot\frac18+\frac12=1$，在 $c=1$ 的橢圓上。$\mathbf F=\left\langle\frac{\sqrt2}2,\frac{\sqrt2}2\right\rangle$，長度是 $1$，相符。

**常見錯法一。** 把向量畫成從原點出發。箭尾要放在點 $(x,y)$ 上，$\mathbf F(1,0)=\langle2,0\rangle$ 是從 $(1,0)$ 畫到 $(3,0)$。

**常見錯法二。** 說箭頭和等長橢圓垂直。上面那一點，$4x^2+y^2$ 的梯度是 $\langle2\sqrt2,\sqrt2\rangle$，方向 $\langle2,1\rangle$，而 $\mathbf F$ 的方向是 $\langle1,1\rangle$，不平行。
::::

### 保守向量場：它是某個 $f$ 的梯度

例題 2 的箭頭全部和 $f=x^2+\frac{y^2}2$ 的等高線垂直，因為它就是 $\nabla f$。不是每個向量場都這麼幸運。

:::definition 15.3（保守向量場 Conservative vector field）
若存在可微函數 $f$ 使得 $\mathbf F=\nabla f$，則稱 $\mathbf F$ 是**保守**的。$f$ 稱為 $\mathbf F$ 的**位勢函數**（potential function）。
:::

$f$ 不唯一。$f$ 加上任何常數，梯度都一樣。物理的位能 $U$ 和這裡的 $f$ 差一個負號，$\mathbf F=-\nabla U$，所以 $U=-f$。

:::example ch15/15.1/4 直接找出位勢函數
**a.** 證明 $\mathbf F(x,y)=2x\,\mathbf i+y\,\mathbf j$ 是保守的。
**b.** 證明每個平方反比場都是保守的。

== 步驟
**a. 猜一個 f，再微分檢查**

- $f(x,y)=x^2+\frac12y^2$ :: 要 $f_x=2x$，想到 $x^2$。要 $f_y=y$，想到 $\frac12y^2$。兩項互不干擾，相加就好。
- $\nabla f=2x\,\mathbf i+y\,\mathbf j=\mathbf F$ :: 定義 15.3 只要求找得到一個 $f$。找到了，所以 $\mathbf F$ 保守。

**b. 平方反比場**

- $\mathbf F=\frac k{\lVert\mathbf r\rVert^2}\cdot\frac{\mathbf r}{\lVert\mathbf r\rVert}=\frac{k\,\langle x,y,z\rangle}{(x^2+y^2+z^2)^{3/2}}$ :: 把 $\mathbf u=\frac{\mathbf r}{\lVert\mathbf r\rVert}$ 代入。分母總共是 $\lVert\mathbf r\rVert$ 的三次方。
- $f(x,y,z)=\frac{-k}{\sqrt{x^2+y^2+z^2}}=-k(x^2+y^2+z^2)^{-1/2}$ :: 單變數時 $\frac k{r^2}$ 的反導函數是 $-\frac kr$，照著猜。
- $f_x=-k\left(-\tfrac12\right)(x^2+y^2+z^2)^{-3/2}(2x)$ :: 連鎖律。外層是 $-\frac12$ 次方，內層對 $x$ 微分得 $2x$。
- $=\frac{kx}{(x^2+y^2+z^2)^{3/2}}$ :: $-\frac12\cdot2=-1$，負負得正。正好是 $\mathbf F$ 的第一個分量。
- $f_y=\frac{ky}{(x^2+y^2+z^2)^{3/2}},\quad f_z=\frac{kz}{(x^2+y^2+z^2)^{3/2}}$ :: $f$ 對 $x$、$y$、$z$ 的樣子完全相同，換字母就好。
- $\nabla f=\mathbf F$，在原點以外都成立 :: 所以平方反比場在它的定義域上是保守的。

== 圖形與意義
$f=-\frac k{\lVert\mathbf r\rVert}$ 的等值面是以原點為中心的球面。力和球面垂直，指向或背離中心。

重力的 $k=-Gm_1m_2$，所以 $f=\frac{Gm_1m_2}{\lVert\mathbf r\rVert}$。位能是 $U=-f=-\frac{Gm_1m_2}{\lVert\mathbf r\rVert}$，這就是物理課的公式。

== 驗算與錯法
**代一點檢查 b。** 取 $k=1$、點 $(1,2,2)$，$\lVert\mathbf r\rVert=3$。$\mathbf F=\frac{\langle1,2,2\rangle}{27}$，長度是 $\frac3{27}=\frac19=\frac1{3^2}$，符合「距離平方分之一」。

**常見錯法一。** 把 $\frac k{\lVert\mathbf r\rVert^2}\mathbf u$ 寫成 $\frac{k\,\mathbf r}{\lVert\mathbf r\rVert^2}$，忘了 $\mathbf u$ 自己還有一個分母。這樣長度會變成 $\frac k{\lVert\mathbf r\rVert}$，只剩一次方反比。

**常見錯法二。** 漏掉 $f$ 的負號，得到 $\nabla f=-\mathbf F$。
:::

不可能每題都靠猜，而且猜不到不代表不存在。先用偏導數檢查：

:::theorem 15.1（平面保守場的檢定 Test for conservative vector field in the plane）
設 $M$、$N$ 在開圓盤 $R$ 上有連續的一階偏導數。向量場 $\mathbf F=M\,\mathbf i+N\,\mathbf j$ 是保守的，若且唯若
$$\frac{\partial N}{\partial x}=\frac{\partial M}{\partial y}$$
:::

- **為什麼是交叉微分。** 如果 $M=f_x$、$N=f_y$，那麼 $\frac{\partial M}{\partial y}=f_{xy}$、$\frac{\partial N}{\partial x}=f_{yx}$。混合偏導數連續時兩者相等（13.3 節）。所以不相等就一定不保守。
- **「開圓盤」不是裝飾。** 反過來由「相等」推出「保守」，需要區域沒有洞。圓盤沒有洞，整個平面也沒有。區域有洞時會出事，[15.4 節](#hole)有反例。
- **要在整個區域上相等。** 只在某一點或某條曲線上相等，不算。

:::example ch15/15.1/5 判斷是不是保守場 [fold]
判斷下列向量場是否保守。
**a.** $\mathbf F(x,y)=x^2y\,\mathbf i+xy\,\mathbf j$
**b.** $\mathbf F(x,y)=2x\,\mathbf i+y\,\mathbf j$

== 步驟
**a 小題**

- $M=x^2y,\quad N=xy$ :: $\mathbf i$ 的係數是 $M$，$\mathbf j$ 的係數是 $N$。
- $\frac{\partial M}{\partial y}=x^2,\quad\frac{\partial N}{\partial x}=y$ :: 交叉微分：$M$ 對 $y$，$N$ 對 $x$。
- $x^2\ne y$（例如在 $(1,0)$，$1\ne0$） :: 只要有一點不相等，就不是恆等式。
- $\mathbf F$ 不保守 :: 定理 15.1。

**b 小題**

- $M=2x,\quad N=y$ :: $M$ 裡沒有 $y$，$N$ 裡沒有 $x$。
- $\frac{\partial M}{\partial y}=0,\quad\frac{\partial N}{\partial x}=0$ :: 兩個都是 $0$，在整個平面上相等。
- $\mathbf F$ 保守 :: 定理 15.1。整個平面沒有洞，偏導數也都連續。

== 換個角度看 a
不保守的意思是：同樣的起點和終點，走不同的路，功會不同。從 $(0,0)$ 到 $(1,1)$，先往右再往上走，功是 $\frac12$。沿直線 $y=x$ 走，功是 $\frac7{12}$。兩個數字不同，這是 15.3 節的主題。

== 驗算與錯法
**驗算 b。** 例題 4 已經找到 $f=x^2+\frac12y^2$，和檢定的結論一致。

**驗算 a。** 硬找 $f$ 試試：$f_x=x^2y$ 得 $f=\frac{x^3y}3+g(y)$，於是 $f_y=\frac{x^3}3+g'(y)$ 要等於 $xy$。$g'(y)=xy-\frac{x^3}3$ 含有 $x$，矛盾，所以沒有這種 $f$。

**常見錯法一。** 算成 $\frac{\partial M}{\partial x}=2xy$ 和 $\frac{\partial N}{\partial y}=x$ 來比。那是散度用的兩個偏導數，不是這個檢定。

**常見錯法二。** 在 (a) 說「在 $y=x^2$ 上相等，所以那裡保守」。保守是整個區域的性質，一條曲線不算區域。
:::

### 求位勢函數：積分常數是另一個變數的函數

:::strategy 求位勢函數（兩個變數）
1. 先檢查 $\frac{\partial M}{\partial y}=\frac{\partial N}{\partial x}$。不相等就停手。
2. $f_x=M$ 對 $x$ 積分，寫成 $f=\int M\,dx+g(y)$。
3. 把這個 $f$ 對 $y$ 微分，和 $N$ 比較，解出 $g'(y)$。**這時右邊不該再有 $x$。**
4. $g'(y)$ 對 $y$ 積分，代回去。
5. 驗算：$f$ 對兩個變數微分，要得到 $M$ 和 $N$。

三個變數時，第 2 步的「常數」是 $g(y,z)$，接著是 $h(z)$，一次消掉一個變數。
:::

:::warn 為什麼是 $g(y)$，不是 $K$
對 $x$ 微分時，$y$ 是常數，所以**任何只含 $y$ 的函數**微分後都是 $0$。倒過來積分時，不能確定丟掉的是什麼，就要寫成 $g(y)$。只寫 $K$，例題 6 的 $-\frac{y^2}2$ 會整個消失。
:::

:::example ch15/15.1/6 求位勢函數
求 $\mathbf F(x,y)=2xy\,\mathbf i+(x^2-y)\,\mathbf j$ 的一個位勢函數。

== 步驟
- $\frac{\partial M}{\partial y}=2x,\quad\frac{\partial N}{\partial x}=2x$ :: $M=2xy$、$N=x^2-y$。相等，而且定義域是整個平面，所以 $f$ 存在。
- $f_x=2xy\ \Rightarrow\ f=x^2y+g(y)$ :: 對 $x$ 積分，$y$ 當常數。只含 $y$ 的部分還不知道，寫成 $g(y)$。
- $f_y=x^2+g'(y)$ :: 把剛才的 $f$ 對 $y$ 微分，$x^2$ 是常數。
- $x^2+g'(y)=x^2-y$ :: $f_y$ 必須等於 $N$。
- $g'(y)=-y$ :: $x^2$ 兩邊消掉。右邊沒有 $x$，和「$g$ 只含 $y$」一致。
- $g(y)=-\frac{y^2}2+K$ :: 對 $y$ 積分。這次 $K$ 是真正的常數。
- $f(x,y)=x^2y-\frac{y^2}2+K$ :: 代回第二步。題目只要一個，取 $K=0$ 也可以。

== 另一種做法：兩邊各積一次
$M$ 對 $x$ 積分得 $x^2y$，加上只含 $y$ 的項。$N$ 對 $y$ 積分得 $x^2y-\frac{y^2}2$，加上只含 $x$ 的項。兩個結果是同一個 $f$，所以把出現過的項**各取一次**：$x^2y-\frac{y^2}2$。

重複出現的 $x^2y$ 只能算一次。寫成 $2x^2y-\frac{y^2}2$ 是這個方法最常見的錯。

== 驗算與錯法
**微分回去。** $f_x=2xy=M$，$f_y=x^2-y=N$，兩個都對。

**代一點。** 在 $(1,2)$，$\mathbf F=\langle4,-1\rangle$。用差商檢查：$\frac{f(1.01,2)-f(0.99,2)}{0.02}=4$，$\frac{f(1,2.01)-f(1,1.99)}{0.02}=-1$，相同。

**常見錯法一。** 第二步寫 $f=x^2y+K$，然後直接當答案。微分檢查：$f_y=x^2$，少了 $-y$。

**常見錯法二。** 把兩個分量各自積分再相加：$x^2y+\left(x^2y-\frac{y^2}2\right)$。$f_x$ 變成 $4xy$，不對。
:::

:::widget line_int_potential 求位勢函數，一步一步來
每一步選一個答案。答錯會告訴你錯在哪裡，答對會記進筆記。前三個場做完會自動代一個點驗算。最後選「硬做一個不保守的」，看矛盾會在哪一步冒出來。
:::

### 旋度：這裡會不會打轉

:::predict 河水筆直往右流，靠河心快、靠岸慢。把一個小水車（軸垂直水面）放進去，它會不會轉？
會。水車靠河心的那一側被推得比較用力，兩側受力不同，它就轉起來。流線是直的，水車照樣會轉。旋度量的是水車的自轉，不是水流有沒有繞彎。
:::

:::widget line_int_spin 小水車與小圓
橘色小圓裡有一個水車。在圖上點一下，把它移到別的地方。

1. 選「剛體旋轉」。水車會轉，轉速是旋度的一半。
2. 選「剪流」。流線是直的，水車仍然順時針轉。
3. 切到「看散度」，選「向外流」。箭頭全部往外，流出比流入多。
4. 選「不均勻」，把半徑縮小。「環流量 ÷ 圓面積」會靠近圓心的旋度。
5. 選「渦流」，把圓移離原點。水繞著原點轉，水車卻不自轉。
:::

把水車放在很小的圓裡，沿著圓一圈把「切線方向的速度」加總，叫做**環流量**。環流量除以圓的面積，圓越縮越小，極限就是旋度在 $z$ 方向的分量 $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}$。剛體旋轉 $\mathbf v=\langle-\omega y,\omega x\rangle$ 的值是 $\omega-(-\omega)=2\omega$，所以旋度是角速度的兩倍。

空間中可以繞任何方向轉，所以旋度是一個向量，方向是轉軸，用右手定則決定。

:::definition 15.4（旋度 Curl）
$\mathbf F(x,y,z)=M\,\mathbf i+N\,\mathbf j+P\,\mathbf k$ 的旋度是
$$\begin{aligned}\operatorname{curl}\mathbf F&=\nabla\times\mathbf F\\&=\left(\frac{\partial P}{\partial y}-\frac{\partial N}{\partial z}\right)\mathbf i-\left(\frac{\partial P}{\partial x}-\frac{\partial M}{\partial z}\right)\mathbf j\\&\quad+\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)\mathbf k\end{aligned}$$
若 $\operatorname{curl}\mathbf F=\mathbf 0$，稱 $\mathbf F$ 是**無旋**的（irrotational）。
:::

不用背三個分量。把 $\nabla$ 當成向量 $\left\langle\frac\partial{\partial x},\frac\partial{\partial y},\frac\partial{\partial z}\right\rangle$，照外積展開：
$$\operatorname{curl}\mathbf F=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\\frac\partial{\partial x}&\frac\partial{\partial y}&\frac\partial{\partial z}\\M&N&P\end{vmatrix}$$
$\mathbf j$ 那一項前面有**負號**，和外積的展開規則一樣。

:::example ch15/15.1/7 計算旋度
求 $\mathbf F(x,y,z)=2xy\,\mathbf i+(x^2+z^2)\,\mathbf j+2yz\,\mathbf k$ 的旋度。$\mathbf F$ 是不是無旋的？

== 步驟
- $M=2xy,\quad N=x^2+z^2,\quad P=2yz$ :: 先認出三個分量，後面才不會代錯。
- $\operatorname{curl}\mathbf F=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\\frac\partial{\partial x}&\frac\partial{\partial y}&\frac\partial{\partial z}\\2xy&x^2+z^2&2yz\end{vmatrix}$ :: 定義 15.4 的行列式寫法。
- $\mathbf i$：$\frac{\partial P}{\partial y}-\frac{\partial N}{\partial z}=2z-2z=0$ :: 遮掉第一行與第一列，剩下的 $2\times2$ 行列式。
- $\mathbf j$：$-\left(\frac{\partial P}{\partial x}-\frac{\partial M}{\partial z}\right)=-(0-0)=0$ :: $2yz$ 裡沒有 $x$，$2xy$ 裡沒有 $z$。前面的負號要寫。
- $\mathbf k$：$\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}=2x-2x=0$ :: 和平面的檢定是同一個式子。
- $\operatorname{curl}\mathbf F=\mathbf 0$，所以 $\mathbf F$ 無旋 :: 三個分量都是 $0$。

== 意義
想像 $\mathbf F$ 是水流的速度。小水車不管放在哪裡、軸朝哪個方向，都不會轉。

旋度的答案是**零向量** $\mathbf 0$，不是數字 $0$。

== 驗算與錯法
**換方法。** 如果 $\mathbf F=\nabla f$，旋度一定是 $\mathbf 0$，因為每個分量都是兩個混合偏導數相減。取 $f=x^2y+yz^2$，$\nabla f=\langle2xy,\ x^2+z^2,\ 2yz\rangle$，正是 $\mathbf F$，吻合。

**常見錯法一。** 把行列式的第二列和第三列對調。每個分量都會變號。這題答案是 $\mathbf 0$，看不出錯，換一題就錯了。

**常見錯法二。** 漏掉 $\mathbf j$ 前面的負號。這題同樣看不出來，所以平常就要寫。
:::

:::theorem 15.2（空間保守場的檢定 Test for conservative vector field in space）
設 $M$、$N$、$P$ 在空間的開球 $Q$ 中有連續的一階偏導數。$\mathbf F=M\,\mathbf i+N\,\mathbf j+P\,\mathbf k$ 是保守的，若且唯若 $\operatorname{curl}\mathbf F=\mathbf 0$，也就是
$$\frac{\partial P}{\partial y}=\frac{\partial N}{\partial z},\qquad\frac{\partial P}{\partial x}=\frac{\partial M}{\partial z},\qquad\frac{\partial N}{\partial x}=\frac{\partial M}{\partial y}$$
:::

三個等式都要成立。「開球」和定理 15.1 的「開圓盤」一樣，用意是排除有洞的區域。

例題 7 的場通過檢定，所以保守。換一個通不過的：$\mathbf F=x^3y^2z\,\mathbf i+x^2z\,\mathbf j+x^2y\,\mathbf k$，算出來
$$\operatorname{curl}\mathbf F=(x^3y^2-2xy)\,\mathbf j+(2xz-2x^3yz)\,\mathbf k$$
$\mathbf i$ 分量雖然是 $0$，另外兩個不是，所以不保守。

:::example ch15/15.1/8 三個變數的位勢函數 [fold]
求 $\mathbf F(x,y,z)=2xy\,\mathbf i+(x^2+z^2)\,\mathbf j+2yz\,\mathbf k$ 的一個位勢函數。

== 步驟
- $\operatorname{curl}\mathbf F=\mathbf 0$ :: 例題 7 算過。定義域是整個空間，所以 $f$ 存在。
- $f_x=2xy\ \Rightarrow\ f=x^2y+g(y,z)$ :: 對 $x$ 積分時 $y$、$z$ 都是常數，所以待定的部分是兩個變數的函數。
- $f_y=x^2+g_y(y,z)=x^2+z^2$ :: 對 $y$ 微分，等於 $N$。
- $g_y(y,z)=z^2$ :: $x^2$ 消掉。右邊沒有 $x$，正常。
- $g(y,z)=yz^2+h(z)$ :: 對 $y$ 積分，$z$ 當常數，待定的部分只剩 $z$ 的函數。
- $f=x^2y+yz^2+h(z)$ :: 代回去。
- $f_z=2yz+h'(z)=2yz$ :: 對 $z$ 微分，等於 $P$。
- $h'(z)=0\ \Rightarrow\ h(z)=K$ :: 到這裡才是真正的常數。
- $f(x,y,z)=x^2y+yz^2+K$ :: 完成。

== 看結構
每做一步，待定函數的變數就少一個：$g(y,z)\to h(z)\to K$。順序可以換。從 $P=2yz$ 開始，先得到 $yz^2+g(x,y)$，最後答案相同。

如果某一步的右邊冒出不該有的變數，不是檢定沒做，就是前面微分錯了。

== 驗算與錯法
**微分回去。** $f_x=2xy$，$f_y=x^2+z^2$，$f_z=2yz$，三個都對。

**常見錯法一。** 第二步寫成 $f=x^2y+g(y)$，漏掉 $z$。接下來 $g'(y)=z^2$，左邊只含 $y$、右邊只含 $z$，就卡住了。

**常見錯法二。** 三個分量各自積分後全部相加，得到 $x^2y+(x^2y+yz^2)+yz^2$。重複的項只能算一次。
:::

### 散度：這裡是往外散還是往內擠

:::definition 15.5（散度 Divergence）
平面向量場 $\mathbf F=M\,\mathbf i+N\,\mathbf j$ 的散度是
$$\operatorname{div}\mathbf F=\nabla\cdot\mathbf F=\frac{\partial M}{\partial x}+\frac{\partial N}{\partial y}$$
空間向量場 $\mathbf F=M\,\mathbf i+N\,\mathbf j+P\,\mathbf k$ 的散度是
$$\operatorname{div}\mathbf F=\nabla\cdot\mathbf F=\frac{\partial M}{\partial x}+\frac{\partial N}{\partial y}+\frac{\partial P}{\partial z}$$
若 $\operatorname{div}\mathbf F=0$，稱 $\mathbf F$ 是**無散度**的（divergence-free）。
:::

散度是把 $\nabla$ 和 $\mathbf F$ 做**內積**，結果是一個數。旋度是做**外積**，結果是向量。

在很小的圓裡，把流出圓周的量減掉流入的量，再除以圓的面積，圓縮小時的極限就是散度。正的表示這裡像水源，負的像排水孔。不可壓縮的流體，流進多少就流出多少，速度場的散度是 $0$。電磁學把散度為 $0$ 的場叫 solenoidal，磁場就是。

| | 旋度 $\operatorname{curl}\mathbf F$ | 散度 $\operatorname{div}\mathbf F$ |
|---|---|---|
| 運算 | $\nabla\times\mathbf F$ | $\nabla\cdot\mathbf F$ |
| 結果 | 向量 | 數 |
| 用哪些偏導數 | 交叉的，例如 $\frac{\partial N}{\partial x}$ | 自己對自己的，例如 $\frac{\partial M}{\partial x}$ |
| 問什麼 | 小水車會不會轉 | 流出比流入多多少 |

:::example ch15/15.1/9 計算一點的散度 [fold]
求 $\mathbf F(x,y,z)=x^3y^2z\,\mathbf i+x^2z\,\mathbf j+x^2y\,\mathbf k$ 在 $(2,1,-1)$ 的散度。

== 步驟
- $\frac{\partial M}{\partial x}=\frac\partial{\partial x}(x^3y^2z)=3x^2y^2z$ :: $M$ 對自己的變數 $x$ 微分，$y^2z$ 是常數。
- $\frac{\partial N}{\partial y}=\frac\partial{\partial y}(x^2z)=0$ :: $x^2z$ 裡沒有 $y$。
- $\frac{\partial P}{\partial z}=\frac\partial{\partial z}(x^2y)=0$ :: $x^2y$ 裡沒有 $z$。
- $\operatorname{div}\mathbf F=3x^2y^2z$ :: 三個相加。
- $\operatorname{div}\mathbf F(2,1,-1)=3(4)(1)(-1)=-12$ :: 微分完再代點。

== 意義
負的，表示 $(2,1,-1)$ 附近流進去的比流出來的多。如果 $\mathbf F$ 是氣體的速度，那裡的氣體正在被壓縮。

散度在每一點的值不同。在 $z=0$ 的平面上是 $0$，在 $z\gt0$ 的地方大於或等於 $0$。

== 驗算與錯法
**差商檢查。** 後兩項是 $0$，只需檢查第一項。固定 $y=1$、$z=-1$，$M=-x^3$：
$$\frac{-(2.01)^3+(1.99)^3}{0.02}\approx-12.0001$$
和 $-12$ 相符。

**常見錯法一。** 答案寫成向量 $\langle-12,0,0\rangle$。散度是把三個數加起來，結果是一個數。

**常見錯法二。** 先代點再微分。代了點以後都是常數，微分全部變成 $0$。
:::

:::theorem 15.3（旋度的散度 Divergence and curl）
若 $\mathbf F=M\,\mathbf i+N\,\mathbf j+P\,\mathbf k$，且 $M$、$N$、$P$ 有連續的二階偏導數，則
$$\operatorname{div}(\operatorname{curl}\mathbf F)=0$$
:::

:::proof 六項兩兩抵消
把旋度的三個分量分別對 $x$、$y$、$z$ 微分再相加：
$$(P_{yx}-N_{zx})+(M_{zy}-P_{xy})+(N_{xz}-M_{yz})$$
二階偏導數連續，混合偏導數與順序無關：$P_{yx}=P_{xy}$、$N_{zx}=N_{xz}$、$M_{zy}=M_{yz}$。全部抵消，剩下 $0$。
:::

這個定理可以當作驗算工具：算完旋度，再取散度，不是 $0$ 就一定算錯了。前面那個通不過檢定的場，旋度是 $\langle0,\ x^3y^2-2xy,\ 2xz-2x^3yz\rangle$，散度是 $(2x^3y-2x)+(2x-2x^3y)=0$，通過。

:::warn 15.1 最容易出錯的地方
- 檢定用的是交叉的偏導數 $\frac{\partial M}{\partial y}$、$\frac{\partial N}{\partial x}$，不是 $\frac{\partial M}{\partial x}$、$\frac{\partial N}{\partial y}$。
- 旋度的 $\mathbf j$ 分量漏掉負號。
- 求位勢函數時，把 $g(y)$ 寫成常數。
- 沒檢查就開始找位勢函數。做到一半發現矛盾，不是你算錯，是它不存在。
:::

:::quiz 15.1 觀念
下列哪一個向量場在整個平面上是保守的？
- [ ] $\langle y,\ -x\rangle$ :: $\frac{\partial M}{\partial y}=1$，$\frac{\partial N}{\partial x}=-1$，不相等。這是順時針旋轉的場。
- [ ] $\langle x,\ x\rangle$ :: $\frac{\partial M}{\partial y}=0$，$\frac{\partial N}{\partial x}=1$，不相等。
- [x] $\langle2xy,\ x^2\rangle$ :: 對。兩個偏導數都是 $2x$，位勢函數是 $x^2y$。
- [ ] $\langle x^2y,\ xy^2\rangle$ :: $\frac{\partial M}{\partial y}=x^2$，$\frac{\partial N}{\partial x}=y^2$，只在 $y=\pm x$ 上相等。
:::

:::quiz 15.1 計算
$\mathbf F=xy\,\mathbf k$，也就是 $M=N=0$、$P=xy$。旋度是什麼？
- [x] $x\,\mathbf i-y\,\mathbf j$ :: 對。$\mathbf i$ 分量是 $P_y=x$，$\mathbf j$ 分量是 $-P_x=-y$。
- [ ] $x\,\mathbf i+y\,\mathbf j$ :: $\mathbf j$ 分量前面的負號漏掉了。
- [ ] $y\,\mathbf i+x\,\mathbf j$ :: 這是 $P$ 的梯度。旋度要交叉配對。
- [ ] $0$ :: 這是散度 $\frac{\partial P}{\partial z}=0$。旋度是向量，而且這裡不是零向量。
:::

:::quiz 15.1 計算
$\mathbf F=\langle x^2,\ yz,\ z\rangle$ 在 $(1,5,2)$ 的散度是多少？
- [ ] $\langle2,2,1\rangle$ :: 三個偏導數都對，但散度要把它們加起來，結果是一個數。
- [ ] $13$ :: 這是 $1+10+2$，把分量的值加起來了，沒有微分。
- [ ] $4$ :: 忘了 $\frac{\partial P}{\partial z}=1$。
- [x] $5$ :: 對。$2x+z+1=2+2+1=5$。
:::

:::quiz 15.1 觀念
求 $\langle3x^2+y,\ x+2y\rangle$ 的位勢函數，對 $x$ 積分後應該寫成什麼？
- [ ] $x^3+xy+K$ :: 只含 $y$ 的函數，對 $x$ 微分也是 $0$。寫成常數會漏掉 $y^2$。
- [x] $x^3+xy+g(y)$ :: 對。接著 $x+g'(y)=x+2y$，$g=y^2+K$，所以 $f=x^3+xy+y^2+K$。
- [ ] $x^3+xy+g(x)$ :: 積分變數是 $x$，還不確定的是只含 $y$ 的部分。
- [ ] $6x$ :: 這是微分。要由 $f_x$ 找 $f$，得積分。
:::

:::quiz 15.1 觀念
流線全部是水平直線的速度場 $\mathbf F=y\,\mathbf i$，它的旋度與散度如何？
- [ ] 旋度是零向量，因為流線不彎 :: 旋度看的是水車會不會自轉。上快下慢，水車會被推著轉。
- [ ] 散度不是 $0$，因為上面流得比較快 :: 速度隨 $y$ 變，但 $M=y$ 不隨 $x$ 變，$\frac{\partial M}{\partial x}=0$。
- [ ] 旋度和散度都不是 $0$ :: 散度是 $\frac{\partial M}{\partial x}+\frac{\partial N}{\partial y}=0+0$。
- [x] 旋度是 $-\mathbf k$，散度是 $0$ :: 對。$\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}=0-1=-1$，負號表示順時針轉。
:::

## 線積分 {#s152 15.2}

:::why
機械手臂推著工件沿一條彎曲的軌道走。推力的大小和方向一路在變，走的方向也一路在變。它總共做了多少功？「力乘距離」只適用於力固定、路徑筆直的情況。

把路徑切成很多小段，每一小段都近似筆直，力也近似固定。每段算「順著路徑的分力乘長度」，全部加起來再取極限。這就是**線積分**。

同樣的想法也能算另一種量：一條粗細不均的鋼索，已知每公尺的質量隨位置改變，總質量是多少？
:::

:::video 15.2
:::

### 先把曲線寫成參數式

線積分沿著一條曲線加總，第一步永遠是參數式。

平面曲線 $\mathbf r(t)=x(t)\,\mathbf i+y(t)\,\mathbf j$（$a\le t\le b$），如果 $x'(t)$、$y'(t)$ 在 $[a,b]$ 上連續，而且在 $(a,b)$ 上不同時為 $0$，就叫**平滑**（smooth）。空間曲線多一個 $z'(t)$，條件相同。

如果 $[a,b]$ 能切成有限段，每一段都平滑，就叫**分段平滑**（piecewise smooth）。折線有轉角，不平滑，但是分段平滑，可以一段一段算。

| 曲線 | 參數式 | 範圍 |
|---|---|---|
| 從 $P$ 到 $Q$ 的線段 | $\mathbf r=P+t(Q-P)$ | $0\le t\le1$ |
| 半徑 $a$ 的圓，逆時針 | $\langle a\cos t,\ a\sin t\rangle$ | $0\le t\le2\pi$ |
| $y=g(x)$，由左到右 | $\langle t,\ g(t)\rangle$ | $x$ 的範圍 |
| $x=h(y)$，由下到上 | $\langle h(t),\ t\rangle$ | $y$ 的範圍 |
| 把 $\mathbf r(t)$ 反過來走 | $\mathbf r(a+b-t)$ | $a\le t\le b$ |

$t$ 由小到大時點移動的方向，就是曲線的**方向**（orientation）。同一條曲線可以有兩個方向。

:::example ch15/15.2/1 分段平滑曲線的參數式 [fold]
曲線 $C=C_1+C_2+C_3$ 由三條線段接成：從 $(0,0,0)$ 到 $(0,2,0)$，再到 $(1,2,0)$，最後到 $(1,2,1)$。求 $C$ 的一個分段平滑參數式。

== 步驟
- $C_1$：$\langle0,\ 2t,\ 0\rangle,\quad0\le t\le1$ :: 只有 $y$ 在變，從 $0$ 到 $2$，所以 $y=2t$。
- $C_2$：$\langle t-1,\ 2,\ 0\rangle,\quad1\le t\le2$ :: 只有 $x$ 在變，從 $0$ 到 $1$。想讓 $t$ 從 $1$ 接著走，就把 $t$ 換成 $t-1$。
- $C_3$：$\langle1,\ 2,\ t-2\rangle,\quad2\le t\le3$ :: 只有 $z$ 在變，從 $0$ 到 $1$，用 $t-2$。
- $\mathbf r(t)=\begin{cases}2t\,\mathbf j,&0\le t\le1\\(t-1)\,\mathbf i+2\,\mathbf j,&1\le t\le2\\\mathbf i+2\,\mathbf j+(t-2)\,\mathbf k,&2\le t\le3\end{cases}$ :: 三段合起來寫，整條曲線用同一個 $t$。

== 反過來走
題目接著問：怎麼讓方向相反，從 $(1,2,1)$ 走回 $(0,0,0)$？把 $t$ 換成 $3-t$：

| 範圍 | 位置 | 走法 |
|---|---|---|
| $0\le t\le1$ | $\langle1,2,1-t\rangle$ | $(1,2,1)$ 往下到 $(1,2,0)$ |
| $1\le t\le2$ | $\langle2-t,2,0\rangle$ | 到 $(0,2,0)$ |
| $2\le t\le3$ | $\langle0,6-2t,0\rangle$ | 到 $(0,0,0)$ |

段的順序也反過來了，$C_3$ 變成第一段。

== 驗算與錯法
**檢查接點。** $t=1$ 時，$C_1$ 給 $\langle0,2,0\rangle$，$C_2$ 也給 $\langle0,2,0\rangle$。$t=2$ 時，$C_2$ 和 $C_3$ 都給 $\langle1,2,0\rangle$。端點 $\mathbf r(0)=\langle0,0,0\rangle$、$\mathbf r(3)=\langle1,2,1\rangle$，都對。

**參數式不唯一。** 每段都用自己的 $0\le t\le1$ 也可以，計算線積分時常常這樣寫。只是三段不能再合成一個 $\mathbf r(t)$。

**常見錯法。** $C_2$ 寫成 $\langle t,2,0\rangle$、$1\le t\le2$。$t=1$ 時在 $(1,2,0)$，沒有接上 $(0,2,0)$。
:::

### 對弧長的線積分：$\int_C f\,ds$

一條鋼索沿著曲線 $C$，在 $(x,y,z)$ 的線密度（每單位長度的質量）是 $f(x,y,z)$。把 $C$ 切成 $n$ 小段，第 $i$ 段長 $\Delta s_i$，在裡面取一點 $(x_i,y_i,z_i)$。總質量大約是
$$\sum_{i=1}^nf(x_i,y_i,z_i)\,\Delta s_i$$
令最長的那一段 $\lVert\Delta\rVert\to0$，近似就變成等於。

:::definition 15.6（線積分 Line integral）
設 $f$ 定義在包含平滑曲線 $C$ 的區域上，$C$ 的長度有限。$f$ 沿 $C$ 的線積分是
$$\int_Cf(x,y)\,ds=\lim_{\lVert\Delta\rVert\to0}\sum_{i=1}^nf(x_i,y_i)\,\Delta s_i$$
只要這個極限存在。空間曲線把 $f(x,y)$ 換成 $f(x,y,z)$。
:::

:::predict 沿著上半單位圓立起一道簾幕，每一點的高度是那一點的 $y$ 座標。簾幕面積大約是多少？比底下的半圓盤面積 $\frac\pi2$ 大還是小？
面積是 $\displaystyle\int_Cy\,ds=2$，比 $\frac\pi2\approx1.571$ 大。底邊是半圓弧，長 $\pi$，平均高度是 $\frac2\pi\approx0.64$。它和半圓盤是兩個不同的東西，一個立著，一個躺著。
:::

:::widget line_int_curtain 沿曲線立起的簾幕
左圖黑線是地面上的曲線 $C$，簾幕的高度是 $f$。右圖把簾幕攤平，橫軸是走過的弧長 $s$。

1. 把「切成幾片」從 $1$ 拉到 $40$，長方形總和靠近簾幕面積。
2. 選 $f=1$。面積就是曲線長度 $\pi$。
3. 選 $f=x$。左半邊的簾幕在地面下，算負的，整條加起來是 $0$。
4. 按「反方向走」。每片的寬還是正的，走完整條的總和不變。
:::

實際計算時，用 $t$ 來走。$dt$ 時間內走的距離是速率乘時間：
$$ds=\lVert\mathbf r'(t)\rVert\,dt$$

:::theorem 15.4（用定積分計算線積分 Evaluation of a line integral as a definite integral）
設 $f$ 在包含平滑曲線 $C$ 的區域上連續。若 $C$ 是 $\mathbf r(t)=x(t)\,\mathbf i+y(t)\,\mathbf j$，$a\le t\le b$，則
$$\int_Cf\,ds=\int_a^bf(x(t),y(t))\sqrt{[x'(t)]^2+[y'(t)]^2}\,dt$$
空間曲線則是
$$\begin{aligned}\int_Cf\,ds=\int_a^b&f(x(t),y(t),z(t))\\&\cdot\sqrt{[x'(t)]^2+[y'(t)]^2+[z'(t)]^2}\,dt\end{aligned}$$
:::

- **$f=1$** 時得到曲線的長度：$\int_C1\,ds=\int_a^b\lVert\mathbf r'(t)\rVert\,dt$。
- **換參數式，答案不變。** 走得快，$\lVert\mathbf r'\rVert$ 變大，花的時間變短，兩者抵消。
- **換方向，答案也不變。** $ds$ 是長度，一定是正的。下限永遠放**比較小**的 $t$。

:::strategy 計算 $\int_Cf\,ds$
1. 寫出參數式與 $t$ 的範圍。
2. 算 $\mathbf r'(t)$ 和 $\lVert\mathbf r'(t)\rVert$，**先化簡**。
3. 把 $f$ 裡的 $x$、$y$、$z$ 全部換成 $t$。
4. 乘上 $\lVert\mathbf r'(t)\rVert$，對 $t$ 積分。
5. 曲線有轉角就分段，最後相加。
:::

:::example ch15/15.2/2 沿線段積分
求 $\displaystyle\int_C(x^2-y+3z)\,ds$，$C$ 是從 $(0,0,0)$ 到 $(1,2,1)$ 的線段。

== 步驟
- $\mathbf r(t)=\langle t,\ 2t,\ t\rangle,\quad0\le t\le1$ :: 起點加上 $t$ 乘方向向量 $\langle1,2,1\rangle$。
- $\mathbf r'(t)=\langle1,2,1\rangle,\quad\lVert\mathbf r'(t)\rVert=\sqrt{1+4+1}=\sqrt6$ :: 等速直線運動，速率是常數。
- $x^2-y+3z=t^2-2t+3t=t^2+t$ :: 代 $x=t$、$y=2t$、$z=t$。被積函數變成只有 $t$。
- $\int_C(x^2-y+3z)\,ds=\int_0^1(t^2+t)\sqrt6\,dt$ :: 定理 15.4。
- $=\sqrt6\left[\frac{t^3}3+\frac{t^2}2\right]_0^1$ :: $\sqrt6$ 是常數，提出來。
- $=\sqrt6\left(\frac13+\frac12\right)=\frac{5\sqrt6}6\approx2.041$ :: 通分 $\frac26+\frac36=\frac56$。

== 意義
把線段想成長 $\sqrt6$ 的鋼絲，線密度從一端的 $0$ 增加到另一端的 $2$。質量等於「平均密度 $\frac56$ 乘長度 $\sqrt6$」。

== 驗算與錯法
**反方向再算一次。** $\mathbf r(t)=\langle1-t,2-2t,1-t\rangle$，$\lVert\mathbf r'\rVert$ 還是 $\sqrt6$，被積函數是 $(1-t)^2+(1-t)$。令 $u=1-t$，得到同一個積分，答案也是 $\frac{5\sqrt6}6$。

**常見錯法一。** 忘了乘 $\sqrt6$，得到 $\frac56$。這是平均密度，不是質量。

**常見錯法二。** 只把 $dt$ 換成 $ds$，$x$、$y$、$z$ 沒換成 $t$。積分裡同時出現 $x$ 和 $t$，沒辦法算。
:::

曲線由幾段平滑曲線接成時，一段一段算，再加起來：
$$\int_Cf\,ds=\int_{C_1}f\,ds+\int_{C_2}f\,ds+\cdots+\int_{C_n}f\,ds$$

:::example ch15/15.2/3 兩段曲線相加
求 $\displaystyle\int_Cx\,ds$。$C$ 先沿 $y=x$ 從 $(0,0)$ 到 $(1,1)$，這段是 $C_1$；再沿 $y=x^2$ 從 $(1,1)$ 回到 $(0,0)$，這段是 $C_2$。

== 步驟
**第一段**

- $C_1:\ \mathbf r(t)=\langle t,t\rangle,\quad0\le t\le1$ :: $y=x$ 用 $x$ 當參數。
- $\lVert\mathbf r'(t)\rVert=\sqrt{1^2+1^2}=\sqrt2$ :: $\mathbf r'=\langle1,1\rangle$。
- $\int_{C_1}x\,ds=\int_0^1t\sqrt2\,dt=\frac{\sqrt2}2$ :: $\sqrt2\cdot\frac12$。

**第二段**

- $C_2:\ \mathbf r(t)=\langle1-t,\ (1-t)^2\rangle,\quad0\le t\le1$ :: 要從 $(1,1)$ 走回 $(0,0)$，所以 $x$ 由 $1$ 降到 $0$。
- $\mathbf r'(t)=\langle-1,\ -2(1-t)\rangle$ :: 連鎖律，$(1-t)$ 的導數是 $-1$。
- $\lVert\mathbf r'(t)\rVert=\sqrt{1+4(1-t)^2}$ :: 負號平方後消失。
- $\int_{C_2}x\,ds=\int_0^1(1-t)\sqrt{1+4(1-t)^2}\,dt$ :: 定理 15.4。
- $u=1+4(1-t)^2,\quad du=-8(1-t)\,dt$ :: 前面的 $(1-t)$ 剛好湊成 $du$。$t=0$ 時 $u=5$，$t=1$ 時 $u=1$。
- $=-\frac18\int_5^1\sqrt u\,du=\frac18\int_1^5\sqrt u\,du$ :: 上下限對調，負號消失。
- $=\frac18\cdot\frac23\left[u^{3/2}\right]_1^5=\frac{5\sqrt5-1}{12}$ :: $5^{3/2}=5\sqrt5$，$\frac18\cdot\frac23=\frac1{12}$。

**相加**

- $\int_Cx\,ds=\frac{\sqrt2}2+\frac{5\sqrt5-1}{12}\approx1.555$ :: $0.707+0.848$。

== 圖形
互動「簾幕」選「例題 3 的 $y=x^2$」就是第二段。高度從 $(0,0)$ 的 $0$ 升到 $(1,1)$ 的 $1$。攤平以後不是直線，因為 $x$ 和弧長不成正比。

$C$ 是封閉曲線，走一圈回到起點。這一題 $x\ge0$，每一小段的貢獻都不是負的，所以答案不會因為回到起點就變成 $0$。

== 驗算與錯法
**換方向驗算第二段。** 改用 $\langle t,t^2\rangle$、$0\le t\le1$，得 $\int_0^1t\sqrt{1+4t^2}\,dt=\frac{5\sqrt5-1}{12}$，完全相同。對 $ds$ 積分可以挑好算的方向走。

**合理性。** $y=x^2$ 這段長約 $1.479$，$x$ 的平均是 $\frac{0.848}{1.479}\approx0.574$，在 $0$ 和 $1$ 之間，合理。

**常見錯法。** 因為第二段「往回走」就加負號，算成 $\frac{\sqrt2}2-\frac{5\sqrt5-1}{12}\approx-0.141$。$x\ge0$、$ds\gt0$，答案不可能是負的。
:::

:::example ch15/15.2/4 空間曲線 [fold]
求 $\displaystyle\int_C(x+2)\,ds$，$C$ 是 $\mathbf r(t)=t\,\mathbf i+\frac43t^{3/2}\,\mathbf j+\frac12t^2\,\mathbf k$，$0\le t\le2$。

== 步驟
- $\mathbf r'(t)=\left\langle1,\ 2t^{1/2},\ t\right\rangle$ :: $\frac43\cdot\frac32=2$，次方減一是 $\frac12$。
- $\lVert\mathbf r'(t)\rVert=\sqrt{1+4t+t^2}$ :: $(2t^{1/2})^2=4t$。它不是完全平方，先放著。
- $x+2=t+2$ :: $x(t)=t$。
- $\int_C(x+2)\,ds=\int_0^2(t+2)\sqrt{1+4t+t^2}\,dt$ :: 定理 15.4。
- $u=1+4t+t^2,\quad du=(4+2t)\,dt=2(t+2)\,dt$ :: 根號裡微分後正好出現 $(t+2)$。
- $t=0\Rightarrow u=1,\quad t=2\Rightarrow u=1+8+4=13$ :: 上下限一起換。
- $=\frac12\int_1^{13}\sqrt u\,du=\frac12\cdot\frac23\left[u^{3/2}\right]_1^{13}$ :: $(t+2)\,dt=\frac12du$。
- $=\frac{13\sqrt{13}-1}3\approx15.291$ :: $13^{3/2}=13\sqrt{13}$。

== 看題目怎麼設計
被積函數挑 $x+2$，是為了配合 $\sqrt{1+4t+t^2}$ 的內層導數。遇到根號化不開，先檢查外面的因子是不是內層的導數。如果被積函數是 $1$（求弧長），就要配方 $t^2+4t+1=(t+2)^2-3$，再用三角代換。

== 驗算與錯法
**數值。** 令 $g(t)=(t+2)\sqrt{1+4t+t^2}$，$g(0)=2$、$g(1)=3\sqrt6\approx7.348$、$g(2)=4\sqrt{13}\approx14.422$。辛普森法給 $\frac13\left[2+4(7.348)+14.422\right]\approx15.272$，靠近 $15.291$。

**常見錯法一。** 把 $\sqrt{1+4t+t^2}$ 當成 $t+2$。$(t+2)^2=t^2+4t+4$，多了 $3$。

**常見錯法二。** 換成 $u$ 之後，上下限還寫 $0$ 到 $2$。
:::

### 向量場的線積分：功

力固定、路線又是直線的時候，功是力乘距離。實際上兩者都會變。以指向中心的平方反比力場為例：沿著以中心為圓心的圓走，力的**大小**不變，方向一直在轉；沿著拋物線走，離中心的距離一路在變，連大小都不同。所以要切成小段，一段一段看。

力 $\mathbf F$ 推著物體沿 $C$ 走。只有**順著前進方向**的分力做功。前進方向是單位切向量 $\mathbf T$，分力大小是 $\mathbf F\cdot\mathbf T$。走一小段 $\Delta s_i$，功大約是
$$\Delta W_i\approx\left[\mathbf F(x_i,y_i,z_i)\cdot\mathbf T(x_i,y_i,z_i)\right]\Delta s_i$$
全部加起來，讓最長的一段趨近 $0$，總和的極限就是功：
$$W=\lim_{\lVert\Delta\rVert\to0}\sum_{i=1}^n\left[\mathbf F(x_i,y_i,z_i)\cdot\mathbf T(x_i,y_i,z_i)\right]\Delta s_i=\int_C\mathbf F\cdot\mathbf T\,ds$$

計算時不用真的求 $\mathbf T$，速率會消掉：
$$\mathbf F\cdot\mathbf T\,ds=\mathbf F\cdot\frac{\mathbf r'(t)}{\lVert\mathbf r'(t)\rVert}\lVert\mathbf r'(t)\rVert\,dt=\mathbf F\cdot\mathbf r'(t)\,dt=\mathbf F\cdot d\mathbf r$$

:::definition 15.7（向量場的線積分 Line integral of a vector field）
設 $\mathbf F$ 是定義在平滑曲線 $C$ 上的連續向量場，$C$ 是 $\mathbf r(t)$，$a\le t\le b$。$\mathbf F$ 沿 $C$ 的線積分是
$$\int_C\mathbf F\cdot d\mathbf r=\int_C\mathbf F\cdot\mathbf T\,ds=\int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt$$
:::

:::predict 推著箱子翻過一座山坡，起點和終點一樣高。重力總共做多少功？如果倒著走回來呢？
兩次都是 $0$。上坡時重力和前進方向相反，做負功；下坡時做正功，剛好抵消。倒著走時，每一段的正負號都反過來，總和仍是 $-0=0$。下面的互動可以看到抵消的過程。
:::

:::widget line_int_work 沿路徑走，看功怎麼累積
藍箭頭是力 $\mathbf F$，紫箭頭是前進方向 $\mathbf T$，黃色粗箭頭是 $\mathbf F$ 在前進方向上的分量。路徑綠色的地方做正功，紅色的地方做負功。右圖是 $\mathbf F\cdot\mathbf T$ 對弧長的圖形，塗色面積就是累積的功。

1. 「重力」：上坡紅、下坡綠，總和是 $0$。
2. 選「例題 7」，按「反方向走」。右圖上下翻轉，總功從 $-34.5$ 變成 $34.5$，路徑長沒有變。
3. 選「例題 8」。繞一圈回到原點，功不是 $0$。
:::

:::key 兩種線積分的差別
| | $\displaystyle\int_Cf\,ds$ | $\displaystyle\int_C\mathbf F\cdot d\mathbf r$ |
|---|---|---|
| 被積的東西 | 數 $f$ | 向量場 $\mathbf F$ |
| 小段是什麼 | 長度 $ds=\lVert\mathbf r'\rVert dt$，恆正 | 位移 $d\mathbf r=\mathbf r'\,dt$，有方向 |
| 上下限 | 小的 $t$ 到大的 $t$ | **起點**的 $t$ 到**終點**的 $t$ |
| 換參數式，方向不變 | 不變 | 不變 |
| 反方向走 | 不變 | **變號** |
| 典型用途 | 長度、質量、簾幕面積 | 功、環流量 |
:::

反方向的曲線記作 $-C$。切向量由 $\mathbf T$ 變成 $-\mathbf T$，所以
$$\int_{-C}\mathbf F\cdot d\mathbf r=-\int_C\mathbf F\cdot d\mathbf r$$

拿上半單位圓試一次。沿逆時針，$\int_Cy\,ds=\int_0^\pi\sin t\,dt=2$，而 $\int_Cy\,dx=\int_0^\pi\sin t(-\sin t)\,dt=-\frac\pi2$。改成順時針，前者還是 $2$，後者變成 $\frac\pi2$。

:::example ch15/15.2/6 螺旋線上的功
質點沿螺旋線 $\mathbf r(t)=\cos t\,\mathbf i+\sin t\,\mathbf j+t\,\mathbf k$ 從 $(1,0,0)$ 走到 $(-1,0,3\pi)$。求力場 $\mathbf F(x,y,z)=-\frac12x\,\mathbf i-\frac12y\,\mathbf j+\frac14\,\mathbf k$ 做的功。

== 步驟
- $\mathbf r(0)=\langle1,0,0\rangle,\quad\mathbf r(3\pi)=\langle-1,0,3\pi\rangle$ :: 題目只給端點，要先找 $t$ 的範圍。$z=t$，所以 $t$ 從 $0$ 到 $3\pi$。
- $\mathbf r'(t)=\langle-\sin t,\ \cos t,\ 1\rangle$ :: 逐項微分。
- $\mathbf F(\mathbf r(t))=\left\langle-\tfrac12\cos t,\ -\tfrac12\sin t,\ \tfrac14\right\rangle$ :: 把 $x=\cos t$、$y=\sin t$ 代入 $\mathbf F$。
- $\mathbf F\cdot\mathbf r'=\tfrac12\sin t\cos t-\tfrac12\sin t\cos t+\tfrac14$ :: 對應分量相乘再相加。前兩項負負得正與負正得負。
- $=\frac14$ :: 前兩項抵消，剩下常數。
- $W=\int_0^{3\pi}\frac14\,dt=\frac{3\pi}4\approx2.356$ :: 定義 15.7。

== 為什麼前兩項抵消
力的水平部分 $\left\langle-\frac x2,-\frac y2\right\rangle$ 指向 $z$ 軸，也就是沿半徑往內。螺旋線的水平運動是繞著 $z$ 軸轉圈，和半徑垂直。互相垂直，所以水平方向不做功。

做功的只有鉛直分力 $\frac14$，升高了 $3\pi$，功是 $\frac14\cdot3\pi$。

== 驗算與錯法
**換方法。** $\mathbf F$ 有位勢函數 $f=-\frac{x^2}4-\frac{y^2}4+\frac z4$。終點的值是 $-\frac14+\frac{3\pi}4$，起點的值是 $-\frac14$，相減得 $\frac{3\pi}4$，相同。這是 15.3 節的方法。

**常見錯法一。** 多乘 $\lVert\mathbf r'\rVert=\sqrt2$，得到 $\frac{3\sqrt2\pi}4$。$\mathbf F\cdot\mathbf r'\,dt$ 已經把速率算進去，不能再乘一次。

**常見錯法二。** 看到終點 $x=-1$ 就把上限寫成 $\pi$。那時 $z=\pi$，還沒走到 $3\pi$。
:::

:::example ch15/15.2/7 方向相反，答案變號 [fold]
設 $\mathbf F(x,y)=y\,\mathbf i+x^2\,\mathbf j$，求 $\displaystyle\int_C\mathbf F\cdot d\mathbf r$。
**a.** $C_1:\ \mathbf r_1(t)=(4-t)\,\mathbf i+(4t-t^2)\,\mathbf j$，$0\le t\le3$
**b.** $C_2:\ \mathbf r_2(t)=t\,\mathbf i+(4t-t^2)\,\mathbf j$，$1\le t\le4$

== 步驟
**a. 從 (4,0) 走到 (1,3)**

- $\mathbf r_1'(t)=\langle-1,\ 4-2t\rangle$ :: 逐項微分。
- $\mathbf F(\mathbf r_1(t))=\langle4t-t^2,\ (4-t)^2\rangle$ :: $M=y=4t-t^2$，$N=x^2=(4-t)^2$。
- $\mathbf F\cdot\mathbf r_1'=-(4t-t^2)+(4-t)^2(4-2t)$ :: 內積。
- $(4-t)^2(4-2t)=64-64t+20t^2-2t^3$ :: 先展開 $(4-t)^2=16-8t+t^2$，再乘 $4-2t$，合併同次項。
- $\mathbf F\cdot\mathbf r_1'=-2t^3+21t^2-68t+64$ :: 加上 $-4t+t^2$。
- $\int_0^3(-2t^3+21t^2-68t+64)\,dt$ $=\left[-\frac{t^4}2+7t^3-34t^2+64t\right]_0^3$ :: 逐項積分。
- $=-\frac{81}2+189-306+192=\frac{69}2$ :: 代 $t=3$。

**b. 從 (1,3) 走到 (4,0)**

- $\mathbf r_2'(t)=\langle1,\ 4-2t\rangle,\quad\mathbf F(\mathbf r_2(t))=\langle4t-t^2,\ t^2\rangle$ :: 這次 $x=t$。
- $\mathbf F\cdot\mathbf r_2'=4t-t^2+4t^2-2t^3$ :: $t^2(4-2t)=4t^2-2t^3$。
- $\int_1^4(-2t^3+3t^2+4t)\,dt=\left[-\frac{t^4}2+t^3+2t^2\right]_1^4$ :: 合併後積分。
- $=(-128+64+32)-\left(-\frac12+1+2\right)$ $=-32-\frac52=-\frac{69}2$ :: 上限減下限。

== 圖形與意義
$\mathbf r_1$ 中 $x=4-t$，所以 $t=4-x$，$y=4t-t^2=4x-x^2$，和 $\mathbf r_2$ 是**同一條拋物線**，只是方向相反。所以兩個答案差一個負號：
$$\int_{C_1}\mathbf F\cdot d\mathbf r=-\int_{C_2}\mathbf F\cdot d\mathbf r$$

如果改成 $\int_C f\,ds$，兩條路徑的答案會完全相同。

== 驗算與錯法
**用 $x$ 當變數驗算 b。** $y=4x-x^2$，$dy=(4-2x)\,dx$：
$$\int_1^4(4x-x^2)\,dx+\int_1^4x^2(4-2x)\,dx=9-\frac{87}2=-\frac{69}2$$
相同。

**常見錯法一。** 覺得 $t$ 的範圍怪怪的，就把 (a) 改成 $\int_3^0$。方向已經寫在 $\mathbf r_1$ 裡，$t$ 從 $0$ 到 $3$ 就是從 $(4,0)$ 走到 $(1,3)$。

**常見錯法二。** 把 $(4-t)^2$ 寫成 $16-t^2$，漏掉 $-8t$。
:::

### 微分形式：$\int_CM\,dx+N\,dy$

$\mathbf F=M\,\mathbf i+N\,\mathbf j$，$d\mathbf r=\langle dx,dy\rangle$，內積就是 $M\,dx+N\,dy$：
$$\int_C\mathbf F\cdot d\mathbf r=\int_a^b\left(M\frac{dx}{dt}+N\frac{dy}{dt}\right)dt=\int_CM\,dx+N\,dy$$
空間中是 $\int_CM\,dx+N\,dy+P\,dz$。這只是換寫法，內容和定義 15.7 相同，方向反過來一樣會變號。

括號通常省略，但兩項都在積分裡面。

:::example ch15/15.2/8 微分形式
設 $C$ 是半徑 $3$ 的圓 $\mathbf r(t)=3\cos t\,\mathbf i+3\sin t\,\mathbf j$，$0\le t\le2\pi$。求 $\displaystyle\int_Cy^3\,dx+(x^3+3xy^2)\,dy$。

== 步驟
- $x=3\cos t,\quad y=3\sin t$ :: 逆時針走一圈。
- $dx=-3\sin t\,dt,\quad dy=3\cos t\,dt$ :: $x$、$y$ 換掉時，$dx$、$dy$ 也要一起換。
- $y^3\,dx=27\sin^3t(-3\sin t)\,dt=-81\sin^4t\,dt$ :: 第一項。
- $x^3\,dy=27\cos^3t(3\cos t)\,dt=81\cos^4t\,dt$ :: 第二項的前半。
- $3xy^2\,dy=3(3\cos t)(9\sin^2t)(3\cos t)\,dt=243\sin^2t\cos^2t\,dt$ :: 第二項的後半。$3\cdot3\cdot9\cdot3=243$。
- $81(\cos^4t-\sin^4t)=81\cos2t$ :: 平方差：$(\cos^2t-\sin^2t)(\cos^2t+\sin^2t)$，後面是 $1$。
- $243\sin^2t\cos^2t=\frac{243}4\sin^22t=\frac{243}8(1-\cos4t)$ :: 倍角 $\sin t\cos t=\frac12\sin2t$，再用半角。
- $\int_0^{2\pi}\left[81\cos2t+\frac{243}8(1-\cos4t)\right]dt$ :: 三項合起來。
- $=0+\frac{243}8(2\pi)-0=\frac{243\pi}4\approx190.85$ :: $\cos2t$、$\cos4t$ 在完整週期上積分是 $0$。

== 有沒有更快的方法
有。這個積分繞了一整圈，[15.4 節的格林定理](#s154)可以把它換成圓盤上的 $\iint3x^2\,dA$，三行就算完。這裡先練習硬算，之後拿來對答案。

== 驗算與錯法
**格林定理驗算。** $\displaystyle\int_0^{2\pi}\int_0^33r^2\cos^2\theta\cdot r\,dr\,d\theta=3\cdot\pi\cdot\frac{81}4=\frac{243\pi}4$，相同。

**常見錯法一。** 只換 $x$、$y$，留著 $dx$、$dy$，或把兩個都直接寫成 $dt$。

**常見錯法二。** 走一圈回到原點，就說答案是 $0$。只有保守場才是這樣。這個場 $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}=3x^2$，不保守。
:::

:::warn 15.2 最容易出錯的地方
- $\int f\,ds$ 忘記乘 $\lVert\mathbf r'\rVert$，或在 $\int\mathbf F\cdot d\mathbf r$ 裡多乘一次。
- 沒把 $\mathbf F$ 裡的 $x$、$y$ 換成 $t$。
- 參數式的方向和題目要的相反。寫完先代 $t$ 的兩端，看看是不是起點和終點。
- 封閉曲線就認定答案是 $0$。
:::

:::quiz 15.2 觀念
曲線 $C$ 反過來走，哪一個積分的值會改變？
- [ ] $\displaystyle\int_Cds$ :: 這是長度，走哪個方向都一樣長。
- [ ] $\displaystyle\int_Cf\,ds$ :: $ds$ 恆正，和方向無關。
- [x] $\displaystyle\int_C\mathbf F\cdot d\mathbf r$ :: 對。$d\mathbf r$ 有方向，反過來走就變號。（積分本來是 $0$ 的話，變號後還是 $0$。）
- [ ] 三個都會 :: 只有含 $d\mathbf r$ 的會。$ds$ 量的是長度，$d\mathbf r$ 量的是位移。
:::

:::quiz 15.2 計算
$C$ 是從 $(0,0)$ 到 $(3,4)$ 的線段，$\displaystyle\int_C(x+y)\,ds$ 是多少？
- [ ] $\frac72$ :: 忘了乘 $\lVert\mathbf r'\rVert=5$。這是 $\int_0^17t\,dt$。
- [x] $\frac{35}2$ :: 對。$\mathbf r=\langle3t,4t\rangle$，$\int_0^17t\cdot5\,dt=\frac{35}2$。
- [ ] $35$ :: 積分 $\int_0^1t\,dt=\frac12$ 漏掉了。
- [ ] $\frac{49}2$ :: 把 $ds$ 寫成 $(3+4)\,dt$。長度要用 $\sqrt{3^2+4^2}=5$。
:::

:::quiz 15.2 計算
沿 $y=x^2$ 從 $(0,0)$ 到 $(1,1)$，$\mathbf F=y\,\mathbf i$。$\displaystyle\int_C\mathbf F\cdot d\mathbf r$ 是多少？
- [ ] $\frac12$ :: 沒有把 $y$ 換成 $x^2$，而是當成 $x$。那是沿 $y=x$ 走的答案。
- [ ] $\displaystyle\int_0^1t^2\sqrt{1+4t^2}\,dt$ :: 這是 $\int_Cy\,ds$。向量場的線積分不乘速率。
- [ ] $1$ :: 這是起點到終點的 $x$ 位移，沒有乘上力。
- [x] $\frac13$ :: 對。$\int_Cy\,dx=\int_0^1t^2\,dt=\frac13$。
:::

:::quiz 15.2 觀念
$C$ 是半徑 $2$ 的上半圓，$\displaystyle\int_C3\,ds$ 等於？
- [ ] $3\pi$ :: 用成半徑 $1$ 的長度了。半徑 $2$ 的半圓弧長是 $2\pi$。
- [x] $6\pi$ :: 對。被積函數是常數，等於 $3$ 乘弧長 $2\pi$，不必參數化。
- [ ] $12\pi$ :: 用成整個圓的周長 $4\pi$。
- [ ] $0$ :: 起點和終點的高度相同，和這個積分無關。
:::

:::quiz 15.2 觀念
質點沿圓走，力 $\mathbf F$ 永遠指向圓心。這個力做的功是多少？
- [ ] 正的，因為力一直在作用 :: 有力不代表做功。要看它在前進方向上有沒有分量。
- [ ] 負的，因為力往內拉 :: 往內拉改變的是方向，不是減速。它和前進方向垂直。
- [ ] 要知道力的大小才算得出來 :: 不需要。每一點的 $\mathbf F\cdot\mathbf T$ 都是 $0$，乘多少都是 $0$。
- [x] $0$ :: 對。半徑和切線互相垂直，$\mathbf F\cdot\mathbf T=0$。例題 6 的水平分力就是這樣。
:::

## 保守向量場與路徑無關 {#s153 15.3}

:::why
吊車把 $200$ kg 的工件從地面送到 $3$ m 高的平台。直直往上吊，或先繞一大圈再放上去，重力做的功都是 $-200\times9.8\times3=-5880$ J。只看高度差，不看路線。

摩擦力就不是這樣，拖著工件走得越遠，損失越多。哪些力「只看起點和終點」？答案是保守場。遇到保守場，再彎的路徑也不用參數化。
:::

:::video 15.3
:::

### 同一個場，換三條路

:::widget line_int_path 起點終點不變，換路徑
紅線是現在的路徑，虛線是 $y=x$。用滑桿或按鈕換路徑，看右邊的功。

1. 保守場 $\mathbf F$：不管怎麼換，功都是 $0.25$。綠線是位勢函數的等高線。
2. 換成 $\mathbf G$：$y=x$、$x=y^2$、$y=x^3$ 的功是 $0$、$-\frac13$、$\frac12$，全都不同。
3. 看「去走紅線、回走虛線」。$\mathbf F$ 永遠是 $0$，$\mathbf G$ 不是。
:::

:::example ch15/15.3/1 三條路徑，同一個答案
力場 $\mathbf F(x,y)=\frac12xy\,\mathbf i+\frac14x^2\,\mathbf j$。質點從 $(0,0)$ 移到 $(1,1)$，求沿下列路徑所做的功。
**a.** $C_1:\ y=x$　**b.** $C_2:\ x=y^2$　**c.** $C_3:\ y=x^3$

== 步驟
**a. 沿 y = x**

- $\mathbf r(t)=\langle t,t\rangle,\quad d\mathbf r=\langle1,1\rangle\,dt,\quad0\le t\le1$ :: 用 $x$ 當參數。
- $\mathbf F\cdot\mathbf r'=\frac12t\cdot t+\frac14t^2=\frac34t^2$ :: 代 $x=y=t$。
- $W=\int_0^1\frac34t^2\,dt=\frac14$ :: $\frac34\cdot\frac13$。

**b. 沿 x = y²**

- $\mathbf r(t)=\langle t^2,t\rangle,\quad d\mathbf r=\langle2t,1\rangle\,dt,\quad0\le t\le1$ :: $x$ 是 $y$ 的函數，用 $y$ 當參數比較好算。
- $\mathbf F\cdot\mathbf r'=\frac12(t^2)(t)(2t)+\frac14(t^2)^2$ :: 代 $x=t^2$、$y=t$。
- $=t^4+\frac14t^4=\frac54t^4$ :: 合併。
- $W=\int_0^1\frac54t^4\,dt=\frac14$ :: $\frac54\cdot\frac15$。

**c. 沿 y = x³**

- $\mathbf r(t)=\langle t,t^3\rangle,\quad d\mathbf r=\langle1,3t^2\rangle\,dt,\quad0\le t\le1$ :: 用 $x$ 當參數。
- $\mathbf F\cdot\mathbf r'=\frac12(t)(t^3)+\frac14t^2(3t^2)$ :: 代 $x=t$、$y=t^3$。
- $=\frac12t^4+\frac34t^4=\frac54t^4$ :: 合併。
- $W=\int_0^1\frac54t^4\,dt=\frac14$ :: 三條路徑的功都是 $\frac14$。

== 為什麼會一樣
$\frac{\partial M}{\partial y}=\frac12x=\frac{\partial N}{\partial x}$，$\mathbf F$ 保守，位勢函數是 $f=\frac14x^2y$。沿路徑走時，$\mathbf F\cdot d\mathbf r$ 就是 $f$ 的微小變化。全部加起來是 $f(1,1)-f(0,0)=\frac14-0$，和中間怎麼走無關。

== 驗算與錯法
**驗算。** $f_x=\frac12xy$、$f_y=\frac14x^2$，都對。$f(1,1)-f(0,0)=\frac14$，和三個直接計算的結果相同。

**不能倒過來推。** 只試三條路徑得到同樣的答案，還不能證明保守。要用偏導數檢定，或找出 $f$。

**常見錯法。** (b) 寫成 $\mathbf r=\langle t,t^2\rangle$。那是 $y=x^2$，不是 $x=y^2$。
:::

### 線積分基本定理

:::theorem 15.5（線積分基本定理 Fundamental theorem of line integrals）
設 $C$ 是開區域 $R$ 中的分段平滑曲線，$\mathbf r(t)=x(t)\,\mathbf i+y(t)\,\mathbf j$，$a\le t\le b$。若 $\mathbf F=M\,\mathbf i+N\,\mathbf j$ 在 $R$ 上保守，且 $M$、$N$ 連續，則
$$\begin{aligned}\int_C\mathbf F\cdot d\mathbf r&=\int_C\nabla f\cdot d\mathbf r\\&=f(x(b),y(b))-f(x(a),y(a))\end{aligned}$$
其中 $f$ 是 $\mathbf F$ 的位勢函數，$\mathbf F=\nabla f$。空間中也成立。
:::

:::proof 連鎖律加上微積分基本定理
$C$ 平滑時，
$$\int_C\nabla f\cdot d\mathbf r=\int_a^b\left(f_x\frac{dx}{dt}+f_y\frac{dy}{dt}\right)dt=\int_a^b\frac d{dt}f(x(t),y(t))\,dt$$
中間那步是 13.5 節的連鎖律倒過來用。最後一個積分用微積分基本定理，得終點的值減起點的值。分段平滑時每段各做一次，中間接點的值一加一減，全部消掉。
:::

它就是 $\int_a^bf'(x)\,dx=f(b)-f(a)$ 的曲線版。永遠是**終點減起點**。位勢函數的常數 $K$ 相減時會消掉，取 $0$ 就好。

:::example ch15/15.3/2 不知道曲線也能算
$C$ 是從 $(-1,4)$ 到 $(1,2)$ 的分段平滑曲線，$\mathbf F(x,y)=2xy\,\mathbf i+(x^2-y)\,\mathbf j$。求 $\displaystyle\int_C\mathbf F\cdot d\mathbf r$。

== 步驟
- $\frac{\partial M}{\partial y}=2x=\frac{\partial N}{\partial x}$ :: 沒給曲線的公式，只給兩端，這題只可能用位勢函數。先確認保守。
- $f(x,y)=x^2y-\frac{y^2}2$ :: 15.1 例題 6 求過。取 $K=0$。
- $\int_C\mathbf F\cdot d\mathbf r=f(1,2)-f(-1,4)$ :: 定理 15.5，終點減起點。
- $f(1,2)=1\cdot2-\frac42=0$ :: 終點的值。
- $f(-1,4)=1\cdot4-\frac{16}2=-4$ :: 起點的值。$(-1)^2=1$。
- $=0-(-4)=4$ :: 減負四等於加四。

== 圖形
講義的圖是一條彎來彎去的曲線。形狀完全沒用到，換成任何一條接這兩點的曲線，答案都是 $4$。

== 驗算與錯法
**挑一條折線直接算。** 先沿 $y=4$ 從 $(-1,4)$ 到 $(1,4)$：$dy=0$，$\int_{-1}^18x\,dx=0$。再沿 $x=1$ 從 $(1,4)$ 到 $(1,2)$：$dx=0$，
$$\int_4^2(1-y)\,dy=\left[y-\frac{y^2}2\right]_4^2=0-(-4)=4$$
總和 $4$，相同。

**常見錯法一。** 起點減終點，得到 $-4$。

**常見錯法二。** 沒檢查就用。不保守的場沒有 $f$，寫出來的「$f$」微分回去一定對不上。
:::

### 路徑無關與等價條件

**路徑無關**（independent of path）的意思是：在區域 $R$ 裡，只要起點和終點固定，不管走哪條分段平滑曲線，$\int_C\mathbf F\cdot d\mathbf r$ 都一樣。定理 15.5 說保守場一定路徑無關。反過來也對，只要區域是連通的。

**連通**（connected）：區域裡任意兩點，都能用一條完全留在區域裡的分段平滑曲線接起來。兩塊分開的區域不連通。

:::theorem 15.6（路徑無關與保守場 Independence of path and conservative vector fields）
若 $\mathbf F$ 在**開**且**連通**的區域上連續，則 $\int_C\mathbf F\cdot d\mathbf r$ 路徑無關，若且唯若 $\mathbf F$ 保守。
:::

:::supp 路徑無關時，位勢函數怎麼造出來
固定一點 $(x_0,y_0)$，定義
$$f(x,y)=\int_{(x_0,y_0)}^{(x,y)}\mathbf F\cdot d\mathbf r$$
路徑無關，所以右邊只由終點決定，$f$ 是一個真正的函數。區域連通，才保證每一點都走得到。

要求 $f_x$，就選一條最後一段是水平線的路徑。區域是開的，$(x,y)$ 左邊有空間讓你走這一段。在這一段上 $dy=0$，積分是 $\int M\,dx$，對 $x$ 微分得 $f_x=M$。最後一段換成鉛直線，同理得 $f_y=N$。
:::

起點和終點相同，$\mathbf r(a)=\mathbf r(b)$，叫**封閉曲線**（closed curve）。保守場繞一圈，終點的值減起點的值是 $0$。

:::theorem 15.7（等價條件 Equivalent conditions）
設 $\mathbf F=M\,\mathbf i+N\,\mathbf j+P\,\mathbf k$ 在開連通區域 $R$ 上有連續的一階偏導數，$C$ 是 $R$ 中的分段平滑曲線。下列三件事等價：

1. $\mathbf F$ 是保守的，也就是有 $f$ 使 $\mathbf F=\nabla f$。
2. $\int_C\mathbf F\cdot d\mathbf r$ 路徑無關。
3. 對 $R$ 中**每一條**封閉曲線 $C$，$\int_C\mathbf F\cdot d\mathbf r=0$。
:::

**用法要注意方向。** 想證明不保守，找到**一條**封閉曲線的積分不是 $0$ 就夠了。想證明保守，只試一條得到 $0$ 不夠，要每一條都是 $0$，所以實際上都用偏導數或直接找 $f$。

偏導數的檢定不在這張清單上。平面上是 $\frac{\partial M}{\partial y}=\frac{\partial N}{\partial x}$，空間中是 $\operatorname{curl}\mathbf F=\mathbf 0$（三個分量都是 $0$）。要多一個條件，它才能加進來：平面區域沒有洞，或空間區域裡每一條封閉曲線都能在區域內縮成一點。原因在 [15.4 節](#hole)。

:::example ch15/15.3/4 空間中的保守力場
力場 $\mathbf F(x,y,z)=e^x\cos y\,\mathbf i-e^x\sin y\,\mathbf j+2\,\mathbf k$。證明 $\displaystyle\int_C\mathbf F\cdot d\mathbf r$ 路徑無關，並求物體沿曲線 $C$ 從 $\left(0,\frac\pi2,1\right)$ 移到 $(1,\pi,3)$ 時 $\mathbf F$ 做的功。

== 步驟
**證明路徑無關**

- $\frac{\partial P}{\partial y}=0=\frac{\partial N}{\partial z}$ :: $P=2$ 是常數，$N=-e^x\sin y$ 裡沒有 $z$。
- $\frac{\partial P}{\partial x}=0=\frac{\partial M}{\partial z}$ :: $M=e^x\cos y$ 裡沒有 $z$。
- $\frac{\partial N}{\partial x}=-e^x\sin y=\frac{\partial M}{\partial y}$ :: $\cos y$ 微分得 $-\sin y$。
- $\operatorname{curl}\mathbf F=\mathbf 0$，整個空間沒有洞 :: 定理 15.2，$\mathbf F$ 保守。再由定理 15.6，路徑無關。

**求位勢函數**

- $f_x=e^x\cos y\ \Rightarrow\ f=e^x\cos y+g(y,z)$ :: 對 $x$ 積分。
- $f_y=-e^x\sin y+g_y=-e^x\sin y$ :: 等於 $N$，所以 $g_y=0$，$g$ 只含 $z$，記作 $h(z)$。
- $f_z=h'(z)=2\ \Rightarrow\ h(z)=2z+K$ :: 等於 $P$。
- $f(x,y,z)=e^x\cos y+2z+K$ :: 完成。

**求功**

- $f(1,\pi,3)=e\cos\pi+6=6-e$ :: 終點，$\cos\pi=-1$。
- $f\left(0,\tfrac\pi2,1\right)=1\cdot0+2=2$ :: 起點，$\cos\frac\pi2=0$。
- $W=(6-e)-2=4-e\approx1.282$ :: 終點減起點。

== 走回起點呢
再走回 $\left(0,\frac\pi2,1\right)$，總功是 $0$，不管回程走哪條路。這不代表力沒有作用。去程的淨功是 $4-e$，回程的淨功是 $-(4-e)$，剛好抵消。

== 驗算與錯法
**沿座標軸方向的折線直接算。**

| 路段 | 積分 | 功 |
|---|---|---|
| $y$：$\frac\pi2\to\pi$（$x=0$） | $\displaystyle\int_{\pi/2}^\pi-\sin y\,dy$ | $-1$ |
| $x$：$0\to1$（$y=\pi$） | $\displaystyle\int_0^1-e^x\,dx$ | $1-e$ |
| $z$：$1\to3$ | $\displaystyle\int_1^32\,dz$ | $4$ |

總和 $-1+1-e+4=4-e$，相同。

**常見錯法一。** 只寫「算出 $f$ 了」，沒有回答題目要的「路徑無關」。要寫出保守，再引用定理 15.5 或 15.6。

**常見錯法二。** 把 $f(0,\frac\pi2,1)$ 算成 $1+2=3$，忘了 $\cos\frac\pi2=0$。
:::

:::example ch15/15.3/5 換一條好走的路 [fold]
求 $\displaystyle\int_{C_1}\mathbf F\cdot d\mathbf r$，其中 $\mathbf F(x,y)=(y^3+1)\,\mathbf i+(3xy^2+1)\,\mathbf j$，$C_1$ 是從 $(0,0)$ 沿上半圓到 $(2,0)$ 的路徑。

== 步驟
- $\frac{\partial M}{\partial y}=3y^2=\frac{\partial N}{\partial x}$ :: 在整個平面上相等，平面沒有洞，所以保守，路徑無關。
- $C_2:\ \mathbf r(t)=\langle t,0\rangle,\quad0\le t\le2$ :: 換成沿 $x$ 軸的直線。起點和終點都相同，才可以換。
- $\mathbf r'(t)=\langle1,0\rangle,\quad\mathbf F(t,0)=\langle1,1\rangle$ :: 在 $x$ 軸上 $y=0$，兩個分量都變成 $1$。
- $\int_{C_1}\mathbf F\cdot d\mathbf r=\int_{C_2}\mathbf F\cdot d\mathbf r=\int_0^21\,dt=2$ :: 內積是 $1\cdot1+1\cdot0=1$。

== 也可以用位勢函數
- $f_x=y^3+1$ 給 $f=xy^3+x+g(y)$。
- $f_y=3xy^2+g'(y)=3xy^2+1$ 給 $g(y)=y$。
- $f=xy^3+x+y$，$f(2,0)-f(0,0)=2-0=2$。

兩種方法都不用碰那個半圓。

== 驗算與錯法
**硬算半圓。** $\mathbf r(t)=\langle1-\cos t,\sin t\rangle$，$0\le t\le\pi$，$\mathbf r'=\langle\sin t,\cos t\rangle$，內積展開是
$$\sin^4t+\sin t+3\sin^2t\cos t-3\sin^2t\cos^2t+\cos t$$
從 $0$ 到 $\pi$ 逐項積分，得 $\frac{3\pi}8+2+0-\frac{3\pi}8+0=2$，相同，但麻煩很多。

**常見錯法一。** 沒檢查保守就換路徑。不保守的場換了路徑，答案就變了。

**常見錯法二。** 換成端點不同的路徑，例如從 $(2,0)$ 走回 $(0,0)$，會差一個負號。
:::

:::strategy 看到 $\int_C\mathbf F\cdot d\mathbf r$，先問三個問題
1. **保守嗎？** 平面上比較 $\frac{\partial M}{\partial y}$ 和 $\frac{\partial N}{\partial x}$；空間中看 $\operatorname{curl}\mathbf F$ 是不是 $\mathbf 0$。並確認定義域沒有洞、一階偏導數連續。保守的話：封閉曲線是 $0$；不封閉就找 $f$ 相減，或換一條好走的路。
2. **不保守，但曲線封閉嗎？** 平面上用格林定理（15.4 節）。
3. **不保守也不封閉？** 參數化直接算，或補一條邊讓它封閉。
:::

:::warn 15.3 最容易出錯的地方
- 起點和終點弄反。先看題目說的是「從哪裡到哪裡」。
- 只檢查了一條封閉曲線是 $0$，就說保守。
- 不保守的場也去「找 $f$」。
- 把基本定理用在 $\int_Cf\,ds$ 上。它只對 $\int_C\nabla f\cdot d\mathbf r$ 有效。
:::

:::quiz 15.3 計算
$\mathbf F=\nabla f$，$f=xy^2$。從 $(1,1)$ 到 $(2,3)$ 的功是多少？
- [ ] $19$ :: 這是 $18+1$。終點和起點要相減。
- [x] $17$ :: 對。$f(2,3)-f(1,1)=18-1$。
- [ ] $-17$ :: 起點減終點，順序反了。
- [ ] 要知道路徑才能算 :: $\mathbf F$ 是梯度，路徑無關，兩端就夠了。
:::

:::quiz 15.3 觀念
$\mathbf F$ 沿某一條圓形路徑走一圈，積分是 $0$。可以下什麼結論？
- [ ] $\mathbf F$ 是保守的 :: 要「每一條」封閉曲線都是 $0$。一條可能只是碰巧。
- [ ] $\mathbf F$ 和圓處處垂直 :: 也可能是正功和負功抵消。
- [ ] $\mathbf F$ 是零向量場 :: 重力場沿任何封閉路徑都是 $0$，但它不是零向量場。
- [x] 還不能判斷 $\mathbf F$ 是否保守 :: 對。要再檢查偏導數與定義域，或直接找位勢函數。
:::

:::quiz 15.3 觀念
$\mathbf F$ 沿某一條封閉曲線的積分是 $3$。可以下什麼結論？
- [x] $\mathbf F$ 在包含這條曲線的區域上不保守 :: 對。保守場沿每條封閉曲線都是 $0$，一個反例就夠了。
- [ ] 一定是算錯了，封閉曲線的積分都是 $0$ :: 只有保守場才是。15.2 例題 8 的答案是 $\frac{243\pi}4$。
- [ ] 換一條封閉曲線，積分也是 $3$ :: 沒有這種保證。
- [ ] $\mathbf F$ 的位勢函數在起點和終點差 $3$ :: 起點和終點是同一點，$f$ 的值不可能差 $3$。所以 $f$ 不存在。
:::

:::quiz 15.3 觀念
哪一種情況可以把彎曲的路徑換成直線來算 $\int_C\mathbf F\cdot d\mathbf r$？
- [ ] 任何連續的 $\mathbf F$ :: 連續不夠。$\langle-y,x\rangle$ 連續，換路徑答案就變了。
- [ ] 曲線是平滑的就可以 :: 平滑只保證積分能算，和路徑無關沒有關係。
- [x] $\mathbf F$ 在包含兩條路徑的區域上保守，端點相同 :: 對。例題 5 就是這樣把半圓換成 $x$ 軸。
- [ ] 兩條路徑一樣長 :: 長度和 $\int\mathbf F\cdot d\mathbf r$ 沒有直接關係。
:::

:::quiz 15.3 計算
$\mathbf F=\langle y,\ x\rangle$，$C$ 是從 $(1,0)$ 沿單位圓的四分之一到 $(0,1)$。積分是多少？
- [ ] $\frac\pi2$ :: 這是弧長。沒有把力乘進去。
- [ ] $1$ :: 位勢函數取錯了。$f=xy$，不是 $x+y$ 或 $y$。
- [ ] $\frac12$ :: 這像是只積了一項。$y\,dx$ 和 $x\,dy$ 都要算。
- [x] $0$ :: 對。$f=xy$，$f(0,1)-f(1,0)=0-0$。
:::

## 格林定理 {#s154 15.4}

:::why
引擎每完成一個循環，汽缸裡的氣體壓力 $p$ 和體積 $V$ 都回到原來的狀態。把過程畫在 $p$–$V$ 圖上，是一條封閉曲線。氣體一個循環做的功是 $\oint p\,dV$。

課本說這個功等於封閉曲線**圍住的面積**。為什麼沿著邊界走一圈的積分，會等於裡面的面積？這正是格林定理：**邊界上的線積分，等於內部的二重積分。**
:::

:::video 15.4
:::

### 簡單、單連通、正向

三個名詞先講清楚：

- **簡單曲線**（simple）：不會自己交叉。封閉曲線只有起點和終點重合。
- **單連通**（simply connected）：區域是一整塊，而且沒有洞。說得精確一點，區域連通，而且裡面任何一條簡單封閉曲線，圍住的點全部都在區域裡。圓盤是單連通，圓環不是。
- **正向**（positively oriented）：沿著邊界走時，區域一直在你的**左手邊**。沒有洞的區域，就是逆時針。

$\oint$ 這個記號表示沿封閉曲線的線積分，和 $\int_C$ 的意思相同。

:::theorem 15.8（格林定理 Green's theorem）
設 $R$ 是單連通區域，邊界 $C$ 分段平滑、逆時針走一圈，$R$ 永遠在左邊。若 $M$、$N$ 在包含 $R$ 的開區域上有連續的一階偏導數，則
$$\int_CM\,dx+N\,dy=\iint_R\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)dA$$
:::

條件一個一個看：

- **封閉。** 不封閉就沒有「裡面」，不能直接用。可以先補一條邊。
- **逆時針。** 順時針走，答案差一個負號。
- **$M$、$N$ 在整個 $R$ 裡都要好。** 不只在邊界上。裡面只要有一點沒定義，就不能直接用。
- **順序。** 是 $\frac{\partial N}{\partial x}$ 減 $\frac{\partial M}{\partial y}$，$dy$ 的係數對 $x$ 微分在前面。

:::predict 把一塊正方形切成 $9$ 個小正方形，每格都逆時針走一圈，九個環流量全部加起來。內部的邊會怎樣？
每一條內部的邊都屬於左右或上下兩格，兩格走的方向相反，加起來是 $0$。最後只剩最外圈。所以「所有小格的環流量總和」等於「沿外框走一圈」。
:::

:::widget line_int_green 小格環流量相加，只剩外框
每格中間的數字是那一格的環流量。紅線是還沒抵消的邊，淡褐色的成對箭頭是抵消掉的共用邊。

1. 把「放上幾格」從最小慢慢拉到最大，看紅線怎麼變成外框。
2. 比較右邊三個數：小格相加、外邊界、二重積分。任何時候都相等。
3. 把「每邊切幾格」拉大。格子變多，總和不變。
4. 選「例題 3」的場。每一格都是 $0$。
5. 按「挖掉正中間一格」並放滿。內框也出現紅線，而且是**順時針**。
:::

小格很小時，一格的環流量大約是 $\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)\Delta A$，這就是 15.1 節水車量到的旋度。全部加起來變成二重積分，內部的邊抵消變成外框的線積分。定理的兩邊就是這樣來的。

:::proof 上下夾住的區域，$M$ 的那一半
設 $R$ 是 $a\le x\le b$、$g_1(x)\le y\le g_2(x)$。邊界逆時針走：下緣由左到右，上緣由右到左，兩側鉛直邊 $dx=0$。所以
$$\begin{aligned}\int_CM\,dx&=\int_a^bM(x,g_1(x))\,dx-\int_a^bM(x,g_2(x))\,dx\\&=-\int_a^b\left[M(x,y)\right]_{y=g_1(x)}^{y=g_2(x)}dx\\&=-\int_a^b\int_{g_1(x)}^{g_2(x)}\frac{\partial M}{\partial y}\,dy\,dx=-\iint_R\frac{\partial M}{\partial y}\,dA\end{aligned}$$
負號來自「上緣是由右往左走」。左右夾住的區域，同樣可得 $\int_CN\,dy=\iint_R\frac{\partial N}{\partial x}\,dA$。相加就是定理。比較複雜的區域切成幾塊這種形狀，共用邊抵消。
:::

回頭看 $p$–$V$ 圖：橫軸是 $V$，縱軸是 $p$，$M=p$、$N=0$。逆時針走，$\oint p\,dV=\iint(0-1)\,dA=-$面積。引擎的循環是**順時針**，再變一次號，所以功是正的面積。

:::strategy 用格林定理
1. 確認曲線封閉，畫出 $R$，看方向。順時針就先記一個負號。
2. 認出 $M$（$dx$ 的係數）和 $N$（$dy$ 的係數），確認它們在 $R$ 裡面都有定義。
3. 算 $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}$。是 $0$ 就直接得 $0$。
4. 寫出 $R$ 的上下限，做二重積分。圓形區域用極座標。
:::

:::example ch15/15.4/1 用格林定理
用格林定理求 $\displaystyle\int_Cy^3\,dx+(x^3+3xy^2)\,dy$。$C$ 先沿 $y=x^3$ 從 $(0,0)$ 到 $(1,1)$，再沿 $y=x$ 從 $(1,1)$ 回到 $(0,0)$。

== 步驟
- $M=y^3,\quad N=x^3+3xy^2$ :: $dx$ 的係數是 $M$，$dy$ 的係數是 $N$。都是多項式，到處都好。
- 方向：下緣 $y=x^3$ 往右，上緣 $y=x$ 往回 :: $0\lt x\lt1$ 時 $x^3\lt x$。這是逆時針，$R$ 在左邊，不必補負號。
- $\frac{\partial N}{\partial x}=3x^2+3y^2,\quad\frac{\partial M}{\partial y}=3y^2$ :: 交叉微分。
- $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}=3x^2$ :: $3y^2$ 抵消。
- $R:\ 0\le x\le1,\quad x^3\le y\le x$ :: 由下緣到上緣。
- $\int_C=\int_0^1\int_{x^3}^x3x^2\,dy\,dx$ :: 定理 15.8。
- $=\int_0^13x^2(x-x^3)\,dx=\int_0^1(3x^3-3x^5)\,dx$ :: 內層對 $y$ 積分，$3x^2$ 是常數，乘上長度。
- $=\frac34-\frac36=\frac14$ :: 逐項積分。

== 圖形
$R$ 是夾在 $y=x$ 和 $y=x^3$ 之間的彎月形。被積函數 $3x^2$ 是正的，所以答案是正的。

== 驗算與錯法
**直接算線積分。** 第一段 $y=t^3$：$t^9+(t^3+3t^7)(3t^2)=10t^9+3t^5$，從 $0$ 到 $1$ 積分得 $1+\frac12=\frac32$。

第二段沿 $y=x$ 由 $1$ 走到 $0$：$t^3+t^3+3t^3=5t^3$，$\int_1^05t^3\,dt=-\frac54$。

總和 $\frac32-\frac54=\frac14$，相同。

**常見錯法一。** 寫成 $\frac{\partial M}{\partial y}-\frac{\partial N}{\partial x}=-3x^2$，答案變成 $-\frac14$。

**常見錯法二。** 看到 $y=x$ 就把內層下限寫成 $x$、上限寫成 $x^3$。在 $0$ 和 $1$ 之間，$x^3$ 比較小，要放下面。
:::

:::example ch15/15.4/2 用格林定理算功
質點受力 $\mathbf F(x,y)=y^3\,\mathbf i+(x^3+3xy^2)\,\mathbf j$，沿半徑 $3$ 的圓逆時針走一圈。用格林定理求 $\mathbf F$ 做的功。

== 步驟
- $W=\int_Cy^3\,dx+(x^3+3xy^2)\,dy$ :: 功寫成微分形式。
- $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}=(3x^2+3y^2)-3y^2=3x^2$ :: 和例題 1 是同一個場。
- $W=\iint_R3x^2\,dA$ :: $R$ 是整個圓盤 $x^2+y^2\le9$，不是只有圓周。
- $=\int_0^{2\pi}\int_0^33(r\cos\theta)^2\,r\,dr\,d\theta$ :: 圓盤用極座標，$dA=r\,dr\,d\theta$。
- $=3\int_0^{2\pi}\cos^2\theta\,d\theta\int_0^3r^3\,dr$ :: 上下限都是常數，被積函數可以拆成 $\theta$ 的部分乘 $r$ 的部分。
- $=3\cdot\pi\cdot\frac{81}4$ :: $\int_0^{2\pi}\cos^2\theta\,d\theta=\pi$，$\int_0^3r^3\,dr=\frac{3^4}4$。
- $W=\frac{243\pi}4\approx190.85$ :: 完成。

== 和硬算比較
15.2 例題 8 直接參數化，要處理 $\sin^4t$、$\cos^4t$ 和 $\sin^2t\cos^2t$，答案相同。

格林定理有用的原因，是 $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}$ 常常比原來的 $M$、$N$ 簡單很多。

== 驗算與錯法
**用對稱檢查。** 圓盤上 $\iint x^2\,dA=\iint y^2\,dA$，所以 $\iint3x^2\,dA=\frac32\iint(x^2+y^2)\,dA=\frac32\cdot2\pi\cdot\frac{81}4=\frac{243\pi}4$，相同。

**常見錯法一。** 把 $x^2+y^2=9$ 代進二重積分。邊界的等式只在圓周上成立，內部的 $r$ 從 $0$ 變到 $3$。

**常見錯法二。** 漏掉 $dA$ 的 $r$，得到 $3\cdot\pi\cdot9=27\pi$。
:::

:::example ch15/15.4/3 保守場繞一圈 [fold]
求 $\displaystyle\int_Cy^3\,dx+3xy^2\,dy$，$C$ 是一條分段平滑的簡單封閉曲線，形狀不規則。

== 步驟
- $M=y^3,\quad N=3xy^2$ :: 沒給曲線的公式，參數化行不通。
- $\frac{\partial N}{\partial x}=3y^2,\quad\frac{\partial M}{\partial y}=3y^2$ :: 交叉微分，相等。
- $\int_C=\iint_R(3y^2-3y^2)\,dA=\iint_R0\,dA=0$ :: 定理 15.8。被積函數是 $0$，$R$ 長什麼樣子都沒關係。

== 另一種看法
$f=xy^3$ 的梯度是 $\langle y^3,3xy^2\rangle$，所以場是保守的。封閉曲線的起點和終點是同一點，由定理 15.7，積分是 $0$。

格林定理說「裡面每一點都不打轉」，基本定理說「回到同一點，$f$ 沒有變」。兩種說法得到同一個 $0$。

== 驗算與錯法
**拿一條具體的曲線試。** 半徑 $3$ 的圓：$y^3\,dx=-81\sin^4t\,dt$，$3xy^2\,dy=243\sin^2t\cos^2t\,dt$。在 $0$ 到 $2\pi$ 上，前者積分是 $-81\cdot\frac{3\pi}4$，後者是 $243\cdot\frac\pi4$，相加得 $0$。

**常見錯法。** 覺得「沒給曲線就不能算」。先檢查偏導數。題目故意畫一條怪曲線，就是在提示答案和曲線無關。
:::

### 用線積分算面積

把格林定理倒過來用。只要 $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}=1$，右邊就是 $\iint_R1\,dA$，也就是面積。取 $M=-\frac y2$、$N=\frac x2$ 就符合。

:::theorem 15.9（用線積分求面積 Line integral for area）
若 $R$ 是平面區域，邊界 $C$ 是分段平滑的簡單封閉曲線，逆時針走一圈，則 $R$ 的面積是
$$A=\frac12\int_Cx\,dy-y\,dx$$
:::

$M=0$、$N=x$ 也符合，$M=-y$、$N=0$ 也可以，所以 $A=\int_Cx\,dy=-\int_Cy\,dx$。三個公式的答案相同，挑好算的用。求積儀就是照這個原理做的：拿探針沿地圖或圖紙的邊界描一圈，讀數就是面積。

:::example ch15/15.4/5 橢圓的面積
用線積分求橢圓 $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ 的面積。

== 步驟
- $x=a\cos t,\quad y=b\sin t,\quad0\le t\le2\pi$ :: 代回方程式得 $\cos^2t+\sin^2t=1$。$t$ 增加時是逆時針。
- $dx=-a\sin t\,dt,\quad dy=b\cos t\,dt$ :: 微分。
- $x\,dy-y\,dx=(a\cos t)(b\cos t)\,dt-(b\sin t)(-a\sin t)\,dt$ :: 代入，注意第二項負負得正。
- $=ab(\cos^2t+\sin^2t)\,dt=ab\,dt$ :: 提出 $ab$，剩下的是 $1$。
- $A=\frac12\int_0^{2\pi}ab\,dt=\pi ab$ :: 定理 15.9。

== 為什麼選對稱的那個公式
用 $A=\int_Cx\,dy$ 也對，但會得到 $ab\int_0^{2\pi}\cos^2t\,dt$，還要用半角公式。對稱的版本把 $\cos^2t+\sin^2t$ 湊成 $1$，省一步。

以前的做法是 $4\int_0^ab\sqrt{1-\frac{x^2}{a^2}}\,dx$，要三角代換。

== 驗算與錯法
**特例。** $a=b$ 時是圓，$\pi a^2$，對。$a=3$、$b=2$ 時是 $6\pi\approx18.85$，比外接矩形 $6\times4=24$ 小，合理。

**常見錯法一。** 忘了 $\frac12$，得到 $2\pi ab$。

**常見錯法二。** 走順時針，例如用 $\langle a\cos t,-b\sin t\rangle$，得到 $-\pi ab$。面積出現負的，就是方向反了。
:::

:::supp 多邊形的面積：頂點座標就夠了
從 $(x_1,y_1)$ 到 $(x_2,y_2)$ 的線段，$\frac12\int x\,dy-y\,dx=\frac12(x_1y_2-x_2y_1)$。所以多邊形面積是把每條邊的這個量加起來，頂點依逆時針排列。測量軟體和 CAD 用的就是這個公式。

四邊形 $(0,0)$、$(4,0)$、$(4,2)$、$(1,3)$：四條邊的 $x_1y_2-x_2y_1$ 依序是 $0$、$8$、$10$、$0$，總和 $18$，面積是 $9$。
:::

### 曲線不封閉：先補一條邊

:::supp 補邊的做法
曲線 $C_1$ 不封閉，直接算又很難。補一條簡單的 $C_2$，讓 $C_1+C_2$ 封閉而且逆時針，那麼
$$\int_{C_1}=\iint_R\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)dA-\int_{C_2}$$
**補上去的要扣掉。** $C_2$ 通常選水平或鉛直線，$dy$ 或 $dx$ 會消失。

拿例題 1 的場 $M=y^3$、$N=x^3+3xy^2$，只走前半段：$C_1$ 沿 $y=x^3$ 從 $(0,0)$ 到 $(1,1)$。

- 補 $C_2$：沿 $y=x$ 從 $(1,1)$ 回到 $(0,0)$。合起來就是例題 1 的封閉曲線，逆時針，二重積分是 $\frac14$。
- 在 $C_2$ 上 $y=x$、$dy=dx$，被積函數是 $x^3+(x^3+3x^3)=5x^3$，所以 $\int_{C_2}=\int_1^05x^3\,dx=-\frac54$。
- $\int_{C_1}=\frac14-\left(-\frac54\right)=\frac32$。

這條曲線也能直接算，用來核對：代 $y=x^3$、$dy=3x^2\,dx$，得
$$\int_0^1\left[x^9+(x^3+3x^7)\,3x^2\right]dx=\int_0^1(3x^5+10x^9)\,dx=\frac12+1=\frac32$$
兩種方法相同。直接算很難的時候，補邊就很划算。

常見的錯：算完二重積分就停手，寫 $\frac14$。那是走完整圈的值，不是 $C_1$ 的值。
:::

<span id="hole"></span>

### 區域有洞：偏導數相等還不夠

看這個場：
$$\mathbf F=\frac{-y}{x^2+y^2}\,\mathbf i+\frac x{x^2+y^2}\,\mathbf j$$
在原點以外，
$$\frac{\partial N}{\partial x}=\frac{\partial M}{\partial y}=\frac{y^2-x^2}{(x^2+y^2)^2}$$
檢定看起來過關。可是沿半徑 $a$ 的圓逆時針走一圈，$\mathbf r=\langle a\cos t,a\sin t\rangle$：
$$\mathbf F\cdot\mathbf r'=\frac{-a\sin t}{a^2}(-a\sin t)+\frac{a\cos t}{a^2}(a\cos t)=1$$
$$\oint_C\mathbf F\cdot d\mathbf r=\int_0^{2\pi}1\,dt=2\pi\ne0$$
封閉曲線的積分不是 $0$，所以在「平面去掉原點」這個區域上，$\mathbf F$ **不保守**。

**哪裡出了問題？** 圓盤裡面包含原點，$\mathbf F$ 在那裡沒有定義。格林定理要求 $M$、$N$ 在整個 $R$ 上都有連續偏導數，這裡不成立，不能寫 $\iint0\,dA=0$。

:::widget line_int_hole 有沒有包住原點
在圖上點一下移動圓心，滑桿改變半徑。黃線連接原點和紅點，右圖是累積的線積分。

1. 圓包住原點時走完一圈，得 $2\pi$。改變半徑，答案不變。
2. 按「圓移到右邊，不包原點」。積分有升有降，最後回到 $0$。
3. 選「逆時針兩圈」和「順時針一圈」，得 $4\pi$ 和 $-2\pi$。
:::

**這個積分量的是角度。** $x\gt0$ 時 $\mathbf F$ 是 $\theta=\arctan\frac yx$ 的梯度。$\int_C\mathbf F\cdot d\mathbf r$ 就是從原點看過去，角度總共轉了多少。繞原點一圈，角度多了 $2\pi$，沒辦法回到同一個值，所以在整圈上造不出一個連續的 $f$。

:::theorem 平面保守場檢定的完整條件
設 $M$、$N$ 在開的**單連通**區域 $R$ 上有連續的一階偏導數。若 $\frac{\partial N}{\partial x}=\frac{\partial M}{\partial y}$ 在 $R$ 上處處成立，則 $\mathbf F$ 在 $R$ 上保守。
:::

理由就是格林定理。$R$ 裡任何一條簡單封閉曲線，圍住的部分都在 $R$ 裡，所以線積分等於 $\iint0\,dA=0$。再用定理 15.7，保守。

幾件事不要搞混：

- **「保守推出偏導數相等」不需要單連通。** 這個方向永遠對。
- **有洞不代表一定不保守。** $\frac{x\,\mathbf i+y\,\mathbf j}{x^2+y^2}$ 在原點也沒有定義，但 $f=\frac12\ln(x^2+y^2)$ 在原點以外處處可用，所以它保守。有洞只表示「偏導數相等」這個檢定不夠用，要改用別的方法。
- **換一塊沒有洞的區域就沒事。** 上面的場限制在右半平面 $x\gt0$，就是保守的。

:::supp 有洞的區域也能用格林定理
區域有一個洞時，邊界有兩條：外圈 $C_1$ 和內圈 $C_2$。只要兩條都讓區域在左手邊，定理依然成立。洞不只一個時，每個洞各有一條內圈，做法相同。外圈逆時針，**內圈順時針**。互動「小格環流量」挖掉中間一格，看到的就是這件事。

如果兩圈都改成逆時針來寫，而且 $\frac{\partial N}{\partial x}=\frac{\partial M}{\partial y}$，就得到
$$\oint_{C_1}\mathbf F\cdot d\mathbf r=\oint_{C_2}\mathbf F\cdot d\mathbf r$$
所以任何逆時針繞原點一圈的簡單封閉曲線，不管多怪，上面那個場的積分都是 $2\pi$。把怪曲線換成小圓來算就好。
:::

### 格林定理的兩種向量形式

把平面的場看成 $\mathbf F=M\,\mathbf i+N\,\mathbf j+0\,\mathbf k$，$M$、$N$ 都不含 $z$，旋度只剩 $\mathbf k$ 分量：
$$(\operatorname{curl}\mathbf F)\cdot\mathbf k=\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}$$

**第一種：切線方向。**
$$\int_C\mathbf F\cdot d\mathbf r=\iint_R(\operatorname{curl}\mathbf F)\cdot\mathbf k\,dA$$
沿邊界的環流量，等於裡面所有小水車的旋度加總。搬到空間中的曲面，就是 15.8 節的斯托克斯定理。

**第二種：法線方向。** 用弧長 $s$ 當參數，$\mathbf T=x'(s)\,\mathbf i+y'(s)\,\mathbf j$。逆時針走時區域在左邊，所以朝外的單位法向量在右邊，把 $\mathbf T$ 順時針轉 $90^\circ$：
$$\mathbf n_{\text{外}}=y'(s)\,\mathbf i-x'(s)\,\mathbf j$$

:::proof 換一組 $M$、$N$，再用一次格林定理
$$\begin{aligned}\int_C\mathbf F\cdot\mathbf n_{\text{外}}\,ds&=\int_C\left(M\frac{dy}{ds}-N\frac{dx}{ds}\right)ds\\&=\int_C-N\,dx+M\,dy\end{aligned}$$
現在 $dx$ 的係數是 $-N$，$dy$ 的係數是 $M$。套格林定理：
$$=\iint_R\left(\frac{\partial M}{\partial x}-\frac{\partial(-N)}{\partial y}\right)dA=\iint_R\left(\frac{\partial M}{\partial x}+\frac{\partial N}{\partial y}\right)dA$$
:::

$$\int_C\mathbf F\cdot\mathbf n_{\text{外}}\,ds=\iint_R\operatorname{div}\mathbf F\,dA$$
流出邊界的總量，等於裡面所有源頭的加總。搬到空間中，就是 15.7 節的散度定理。例如 $\mathbf F=\langle x,y\rangle$、半徑 $a$ 的圓：圓周上流出速度是 $a$，乘周長 $2\pi a$ 得 $2\pi a^2$；散度是 $2$，乘面積 $\pi a^2$ 也得 $2\pi a^2$。

:::warn 15.4 最容易出錯的地方
- 順時針忘了加負號。
- 曲線沒封閉就直接用，或補了邊忘了扣掉。
- 把邊界的等式（例如 $x^2+y^2=9$）代進二重積分。
- 沒看 $M$、$N$ 在區域裡面有沒有不能定義的點。
- $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}$ 的順序顛倒。
:::

:::quiz 15.4 計算
$C$ 是矩形 $0\le x\le1$、$0\le y\le2$ 的邊界，逆時針。$\displaystyle\int_C-3y\,dx+5x\,dy$ 是多少？
- [ ] $4$ :: 算成 $5-3=2$ 再乘面積。$M=-3y$，$\frac{\partial M}{\partial y}=-3$，減去 $-3$ 是加 $3$。
- [ ] $8$ :: 被積函數 $5-(-3)=8$ 對了，還要乘面積 $2$。
- [ ] $-16$ :: 相減的順序顛倒，或把方向當成順時針。
- [x] $16$ :: 對。$\iint_R8\,dA=8\cdot2$。
:::

:::quiz 15.4 觀念
單位圓**順時針**走一圈，$\displaystyle\int_C-y\,dx+x\,dy$ 是多少？
- [x] $-2\pi$ :: 對。逆時針是 $\iint2\,dA=2\pi$，順時針變號。
- [ ] $2\pi$ :: 這是逆時針的答案。順時針走，圓盤在右手邊。
- [ ] $0$ :: 這個場 $\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}=2$，不保守，封閉曲線不會是 $0$。
- [ ] $-\pi$ :: 這是面積加負號，少乘了被積函數 $2$。
:::

:::quiz 15.4 計算
$C$ 是矩形 $0\le x\le2$、$0\le y\le1$ 的邊界，逆時針。$\displaystyle\int_Cxy\,dx+x^2\,dy$ 是多少？
- [ ] $4$ :: 只算了 $\iint2x\,dA$，沒有減掉 $\frac{\partial M}{\partial y}=x$。
- [ ] $6$ :: 這是 $\iint(2x+x)\,dA$，減號寫成加號。
- [x] $2$ :: 對。$\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}=2x-x=x$，$\int_0^2\int_0^1x\,dy\,dx=2$。
- [ ] $0$ :: $x$ 在矩形上不是 $0$，這個場不保守。
:::

:::quiz 15.4 觀念
$\mathbf F=\frac{\langle-y,x\rangle}{x^2+y^2}$ 在原點以外 $\frac{\partial N}{\partial x}=\frac{\partial M}{\partial y}$。哪一個說法正確？
- [ ] 沿任何封閉曲線的積分都是 $0$ :: 繞原點一圈是 $2\pi$。圍住的區域裡有一點沒定義，不能用格林定理。
- [x] 沿不包住原點的簡單封閉曲線，積分是 $0$ :: 對。曲線不能通過原點。圍住的區域沒有洞，格林定理可以用。
- [ ] 沿單位圓的積分是 $2\pi$，沿半徑 $2$ 的圓是 $4\pi$ :: 圓變大，力變小，剛好抵消。繞一圈都是 $2\pi$。
- [ ] 在右半平面 $x\gt0$ 上也不保守 :: 右半平面沒有洞，$f=\arctan\frac yx$ 就是位勢函數。
:::

:::quiz 15.4 觀念
$C$ 逆時針繞區域 $R$ 一圈。哪一個**不**等於 $R$ 的面積？
- [ ] $\displaystyle\int_Cx\,dy$ :: 這個等於面積。$M=0$、$N=x$，$\frac{\partial N}{\partial x}=1$。
- [ ] $\displaystyle\frac12\int_Cx\,dy-y\,dx$ :: 這是定理 15.9，等於面積。
- [x] $\displaystyle\int_Cy\,dx$ :: 對，它不是面積。$M=y$，$-\frac{\partial M}{\partial y}=-1$，所以它是面積的**負值**。
- [ ] $\displaystyle-\int_Cy\,dx$ :: 這個等於面積。$-\frac{\partial M}{\partial y}=1$。
:::

:::quiz 15.4 觀念
$C_1$ 是上半單位圓，從 $(1,0)$ 到 $(-1,0)$。想用格林定理求 $\int_{C_1}M\,dx+N\,dy$，要怎麼做？
- [ ] 直接算半圓盤上的二重積分 :: $C_1$ 不封閉。二重積分等於走**整圈**的值，還包含底邊。
- [ ] 不能用，只能參數化 :: 補一條邊就能用。
- [ ] 補上從 $(1,0)$ 到 $(-1,0)$ 的直徑 :: 方向接不起來。$C_1$ 停在 $(-1,0)$，補的邊要從那裡出發。
- [x] 補上從 $(-1,0)$ 到 $(1,0)$ 的直徑，算完二重積分後扣掉直徑的線積分 :: 對。合起來是逆時針的封閉曲線。
:::

## 考古題練習 {#exams}

想檢查自己會不會，把下面這些講義例題蓋住答案重做一次，每一類至少一題。

| 要會的事 | 回去做 |
|---|---|
| 檢查保守、求位勢函數 | 15.1 例題 5、6、8 |
| 旋度與散度 | 15.1 例題 7、9 |
| $\int_Cf\,ds$ | 15.2 例題 2、3、4 |
| $\int_C\mathbf F\cdot d\mathbf r$ 直接算 | 15.2 例題 6、7、8 |
| 線積分基本定理、換路徑 | 15.3 例題 2、4、5 |
| 格林定理 | 15.4 例題 1、2、3 |
| 用線積分算面積 | 15.4 例題 5 |

:::quiz 綜合
$\mathbf F=\langle2x\cos y,\ -x^2\sin y\rangle$，$C$ 是一條從 $(0,0)$ 到 $(1,\pi)$ 的複雜曲線。最省力的第一步是？
- [ ] 找出 $C$ 的參數式 :: 題目沒給公式，而且用不到。
- [x] 檢查 $\frac{\partial M}{\partial y}=\frac{\partial N}{\partial x}$ :: 對。兩個都是 $-2x\sin y$，保守。$f=x^2\cos y$，答案是 $f(1,\pi)-f(0,0)=-1$。
- [ ] 用格林定理換成二重積分 :: $C$ 不封閉，沒有圍住區域。
- [ ] 算 $\operatorname{div}\mathbf F$ :: 散度和路徑無關沒有關係。
:::

:::quiz 綜合
下列哪一組「題目」和「方法」配錯了？
- [ ] 鋼索的質量：$\int_Cf\,ds$ :: 配對正確。密度乘長度再加總，和方向無關。
- [ ] 不保守的場沿圓走一圈的功：格林定理 :: 配對正確，只要 $M$、$N$ 在包含整個圓盤的開區域上有連續的一階偏導數。
- [ ] 重力把物體從 $A$ 移到 $B$ 的功：位勢函數相減 :: 配對正確，重力場是保守的。
- [x] $\int_Cf\,ds$：用 $f(\text{終點})-f(\text{起點})$ :: 對，這組配錯了。基本定理只用在 $\int_C\nabla f\cdot d\mathbf r$。$\int_Cf\,ds$ 要參數化。
:::

:::quiz 綜合
三個積分都沿**逆時針**的單位圓：(甲) $\oint ds$、(乙) $\oint x\,dx+y\,dy$、(丙) $\oint x\,dy$。值依序是？
- [x] $2\pi$、$0$、$\pi$ :: 對。甲是周長。乙是保守場（$f=\frac{x^2+y^2}2$）。丙是面積。
- [ ] $0$、$0$、$0$ :: 只有保守場的 $\oint\mathbf F\cdot d\mathbf r$ 會因為繞一圈而是 $0$。
- [ ] $2\pi$、$2\pi$、$\pi$ :: 乙的場 $\langle x,y\rangle$ 沿半徑方向，和圓的切線垂直，不做功。
- [ ] $2\pi$、$0$、$2\pi$ :: 丙用格林定理是 $\iint1\,dA$，單位圓盤的面積是 $\pi$。
:::

## 建議習題 {#homework}

老師公布的建議習題清單只到第 14 章，第 15 章沒有指定題號。想多練習，請翻 Larson《Calculus》15.1 到 15.4 各節後面的習題，先挑和講義例題同類型的做。

## 速查表 {#cheat}

| 題目問什麼 | 做法 | 別忘了 |
|---|---|---|
| 是不是保守場（平面） | 比較 $\frac{\partial N}{\partial x}$ 和 $\frac{\partial M}{\partial y}$ | 定義域不能有洞 |
| 是不是保守場（空間） | $\operatorname{curl}\mathbf F=\mathbf 0$ | 三個分量都要檢查；區域要夠好（例如整個空間） |
| 位勢函數 | 對 $x$ 積分，加 $g(y)$ 或 $g(y,z)$，再比較 | 最後微分回去 |
| 質量、長度、簾幕面積 | $\displaystyle\int_a^bf(\mathbf r(t))\lVert\mathbf r'(t)\rVert\,dt$ | 和方向無關 |
| 功 | $\displaystyle\int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt$ | 起點到終點，反向變號 |
| 保守場的功 | $f(\text{終點})-f(\text{起點})$ | 封閉曲線是 $0$ |
| 平面封閉曲線 | $\displaystyle\iint_R\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)dA$ | 逆時針；裡面和邊界上一階偏導數都連續 |
| 平面不封閉 | 補一條邊，用格林定理，再扣掉 | 補的邊要接得起來 |
| 面積 | $\displaystyle\frac12\int_Cx\,dy-y\,dx$ | 逆時針 |

| 名稱 | 算式 | 結果 |
|---|---|---|
| 梯度 | $\nabla f$ | 向量 |
| 旋度 | $\nabla\times\mathbf F$ | 向量 |
| 散度 | $\nabla\cdot\mathbf F$ | 數 |
| 恆等式 | $\operatorname{curl}(\nabla f)=\mathbf 0$ | 混合偏導數連續時成立 |
| 恆等式 | $\operatorname{div}(\operatorname{curl}\mathbf F)=0$ | 二階偏導數連續時成立 |

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。

:::cards
- 向量場 vector field :: 每一點都指定一個向量的函數
- 保守向量場 conservative vector field :: 有 $f$ 使 $\mathbf F=\nabla f$
- 位勢函數 potential function :: 滿足 $\nabla f=\mathbf F$ 的 $f$，差一個常數
- 平面保守場檢定 :: $\frac{\partial N}{\partial x}=\frac{\partial M}{\partial y}$，且區域單連通
- 旋度 curl :: $\nabla\times\mathbf F$，小水車轉速的兩倍，是向量
- 散度 divergence :: $\nabla\cdot\mathbf F$，流出比流入多多少，是數
- 求 $f$ 時為什麼加 $g(y)$？ :: 只含 $y$ 的函數，對 $x$ 微分都是 $0$
- $ds$ 是什麼？ :: $\lVert\mathbf r'(t)\rVert\,dt$，長度，恆正
- $d\mathbf r$ 是什麼？ :: $\mathbf r'(t)\,dt$，位移，有方向
- 反方向走，哪個變號？ :: $\int\mathbf F\cdot d\mathbf r$ 變號，$\int f\,ds$ 不變
- 線段的參數式 :: $\mathbf r=P+t(Q-P)$，$0\le t\le1$
- 功 work :: $\int_C\mathbf F\cdot\mathbf T\,ds=\int_C\mathbf F\cdot d\mathbf r$
- 線積分基本定理 :: $\int_C\nabla f\cdot d\mathbf r=f(\text{終點})-f(\text{起點})$
- 路徑無關 independent of path :: 端點固定，走哪條路積分都一樣
- 單連通 simply connected :: 一整塊而且沒有洞
- 格林定理 Green's theorem :: $\oint M\,dx+N\,dy=\iint_R(N_x-M_y)\,dA$
- 正向是哪個方向？ :: 走的時候區域在左手邊，外圈是逆時針
- 用線積分求面積 :: $\frac12\oint x\,dy-y\,dx$
- 不封閉怎麼用格林定理？ :: 補一條邊，算完再扣掉那條邊
- $\frac{\langle-y,x\rangle}{x^2+y^2}$ 逆時針繞原點一圈 :: $2\pi$，因為原點是洞；順時針是 $-2\pi$
:::
