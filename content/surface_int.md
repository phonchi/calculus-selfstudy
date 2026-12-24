# 曲面積分、散度定理與斯托克斯定理

**這一頁讀完，你要能做到**

- 用兩個參數寫出圓柱、圓錐、球面、旋轉曲面和函數圖形，並定出參數範圍。
- 說出 $dS$ 和 $dA$ 差在哪裡，算出 $\lVert\mathbf r_u\times\mathbf r_v\rVert$。
- 分清楚兩種曲面積分：$\iint_S f\,dS$ 不管哪一側，$\iint_S\mathbf F\cdot\mathbf N\,dS$ 換一側會變號。
- 用散度定理算封閉曲面的通量；曲面少了底，會先補再扣。
- 用斯托克斯定理在「邊界的線積分」和「旋度的通量」之間互換，並把方向配對好。
- 看到題目，選出最省力的工具。

**怎麼讀。** 第 15 章是自主學習的內容。整頁的主線是同一句話：**裡面的微分加總起來，等於邊界上的值**。時間不夠的話，先讀 15.6 的通量，再讀 15.7 和 15.8 的定理與第一個例題。例題先按「遮住，自己先算」，寫完一行再對。

**先檢查先備知識。** 卡住的那一題，先補起來再往下讀。

:::qa 1. 曲面 $z=f(x,y)$ 的面積公式是什麼？根號代表什麼？
$\displaystyle\iint_R\sqrt{1+f_x^2+f_y^2}\,dA$。根號是面積放大倍率：底面 $1$ 平方單位，對應曲面上幾平方單位。忘了就先讀 [14.5 曲面面積](triple_int.html#s145)，這一頁一直用到它。
:::
:::qa 2. $\langle1,0,2\rangle\times\langle0,1,4\rangle$ 是什麼？它和原來兩個向量有什麼關係？
$\langle-2,-4,1\rangle$。外積同時垂直於兩個向量，長度是它們張出的平行四邊形面積。內積檢查：$-2+2=0$，$-4+4=0$。
:::
:::qa 3. 球座標怎麼寫 $x$、$y$、$z$？$dV$ 是什麼？
$x=\rho\sin\phi\cos\theta$、$y=\rho\sin\phi\sin\theta$、$z=\rho\cos\phi$，$dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$。不熟的話回去讀 [14.7 節](triple_int.html)。
:::
:::qa 4. $\mathbf F=\langle2z,x,y^2\rangle$ 的散度和旋度是什麼？
散度是 $0+0+0=0$，是一個數。旋度是 $\langle2y,2,1\rangle$，是向量。這兩個運算在 15.1 節，這個場在本頁會用兩次。
:::
:::qa 5. 格林定理說什麼？
平面上逆時針的封閉曲線 $C$ 圍住 $R$ 時，$\displaystyle\int_CM\,dx+N\,dy=\iint_R\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)dA$。它在 15.4 節。15.7 和 15.8 是它的兩個空間版本。
:::

## 參數曲面 {#s155 15.5}

:::why
汽車鈑金、葉輪葉片、手機外殼，在 CAD 裡都不是 $z=f(x,y)$，因為同一個 $(x,y)$ 上方可能有好幾層。CAD 用的是參數曲面：在一張平的 $uv$ 紙上走，每一點對應到空間中的一個位置。CNC 銑刀要垂直頂在工件表面上，刀軸的方向就是這一節要算的法向量 $\mathbf r_u\times\mathbf r_v$。
:::

:::video 15.5
:::

### 兩個參數，描出一張面

:::predict 空間曲線 $\mathbf r(t)$ 只有一個參數。曲面需要幾個？
兩個。在曲線上只能前進或後退，一個數就能說明位置。在曲面上可以往兩個獨立的方向走，就像地球表面要用經度和緯度兩個數。
:::

:::definition 15.8（參數曲面 Parametric surface）
設 $x$、$y$、$z$ 是 $u$、$v$ 的函數，在 $uv$ 平面的區域 $D$ 上連續。由
$$\mathbf r(u,v)=x(u,v)\,\mathbf i+y(u,v)\,\mathbf j+z(u,v)\,\mathbf k$$
給出的點 $(x,y,z)$ 全體，稱為**參數曲面**。$x=x(u,v)$、$y=y(u,v)$、$z=z(u,v)$ 稱為這個曲面的**參數方程式**。
:::

$(u,v)$ 在 $D$ 裡走動，位置向量 $\mathbf r(u,v)$ 的箭頭尖端就掃出曲面 $S$。

:::widget surface_int_map 平的 uv 紙，貼到彎的曲面上
左邊是參數區域 $D$，右邊是曲面。在左圖上拖曳黃點，或用滑桿改變 $u$、$v$。

1. 選圓柱，只動 $v$。點沿著紅線上下移動，因為紅線是「$u$ 固定」的線。
2. 只動 $u$。點沿著綠色的水平圓繞圈。
3. 換成球面。左邊的直線變成右邊的經線和緯線。把 $u$ 拉到 $0$，整條紅線縮成北極一個點。
4. 換成螺旋面。它在同一個 $(x,y)$ 上方可以有好幾層，寫不成一個 $z=f(x,y)$，用參數式卻只要一行。
:::

把一個參數固定，只動另一個，得到的是曲面上的**格線**。看懂兩組格線，就看懂了曲面。

:::strategy 看到參數式，怎麼認出曲面
1. 找 $x$、$y$、$z$ 之間的關係，把 $u$、$v$ 消掉。看到 $\cos$、$\sin$ 成對出現，先平方相加。
2. 固定 $u$ 看一條格線，固定 $v$ 看另一條。
3. 用 $u$、$v$ 的範圍決定曲面是整個還是一部分。
:::

:::example ch15/15.5/1 認出圓柱面
辨認並畫出參數曲面 $\mathbf r(u,v)=3\cos u\,\mathbf i+3\sin u\,\mathbf j+v\,\mathbf k$，其中 $0\le u\le2\pi$、$0\le v\le4$。

== 步驟
- $x=3\cos u,\quad y=3\sin u,\quad z=v$ :: 把三個分量分開讀。
- $x^2+y^2=9\cos^2u+9\sin^2u=9$ :: $x$、$y$ 是同一個角度的 $\cos$ 與 $\sin$，平方相加可以消掉 $u$。
- 曲面在圓柱 $x^2+y^2=9$ 上 :: 方程式裡沒有 $z$，所以 $z$ 不受限制，圓柱沿 $z$ 軸方向延伸。半徑是 $3$。
- $v$ 固定、$u$ 從 $0$ 到 $2\pi$：高度 $v$ 的一整圈 :: $u$ 的範圍剛好一圈，所以圓是完整的，也沒有重複。
- $u$ 固定、$v$ 從 $0$ 到 $4$：一條長度 $4$ 的鉛直線段 :: $z=v$，所以高度從 $0$ 到 $4$。
- $S$ 是半徑 $3$、高 $4$ 的圓柱側面，沒有上蓋和下底 :: 兩組格線合起來就是整個側面。

== 圖形
想像很多個半徑 $3$ 的圓圈，從高度 $0$ 一路疊到高度 $4$。上面的互動圖選「圓柱」就是這題。

參數區域 $D$ 是 $2\pi\times4$ 的長方形。把它想成一張標籤紙，寬度拉長 $3$ 倍變成周長 $6\pi$，捲起來貼成圓柱。側面積是 $6\pi\times4=24\pi$。

== 驗算與錯法
**代點驗算。** $u=\frac\pi2$、$v=1$ 給 $(0,3,1)$，$0^2+3^2=9$，在圓柱上，高度 $1$ 也在 $0$ 到 $4$ 之間。

**常見錯法一。** 只寫「半徑 $3$ 的圓」。$x$、$y$ 走的是圓，可是 $z=v$ 還會上下動，所以是一張面。

**常見錯法二。** 說成實心的圓柱體。只有兩個參數，畫不出有厚度的東西。$x^2+y^2$ 永遠等於 $9$，不會小於 $9$。
:::

### 反過來：給曲面，寫參數式

這個方向比較難，因為答案不只一種。先記住四種常用的寫法。

| 曲面 | 參數式 $\mathbf r$ | 完整一次的範圍 |
|---|---|---|
| 函數圖形 $z=f(x,y)$ | $\langle x,y,f(x,y)\rangle$ | $(x,y)$ 在投影 $R$ 內 |
| 圓柱 $x^2+y^2=a^2$ | $\langle a\cos u,a\sin u,v\rangle$ | $0\le u\le2\pi$，$v$ 是高度 |
| 球面，半徑 $a$ | $\langle a\sin u\cos v,\;a\sin u\sin v,\;a\cos u\rangle$ | $0\le u\le\pi$，$0\le v\le2\pi$ |
| $y=f(x)$ 繞 $x$ 軸，$f\ge0$ | $\langle u,\;f(u)\cos v,\;f(u)\sin v\rangle$ | $a\le u\le b$，$0\le v\le2\pi$ |

第一種最省事：$x$、$y$ 自己當參數，$z$ 照函數算。球面的 $u$ 就是球座標的 $\phi$，$v$ 就是 $\theta$，$\rho$ 固定成半徑。

:::example ch15/15.5/3 圓錐的參數式 [fold]
為圓錐 $z=\sqrt{x^2+y^2}$ 寫出一組參數方程式。

== 步驟
- 每個高度的水平截面是圓 :: $z=c$ 時 $x^2+y^2=c^2$，半徑等於高度 $c$。圓用角度當參數最方便。
- $x=u\cos v,\quad y=u\sin v,\quad u\ge0$ :: 用極座標。$u$ 是到 $z$ 軸的距離，$v$ 是角度。
- $z=\sqrt{u^2\cos^2v+u^2\sin^2v}=\sqrt{u^2}$ :: 代進圓錐的方程式，提出 $u^2$，用 $\cos^2v+\sin^2v=1$。
- $z=u$ :: $\sqrt{u^2}=\lvert u\rvert$，因為 $u\ge0$，所以等於 $u$。
- $\mathbf r(u,v)=u\cos v\,\mathbf i+u\sin v\,\mathbf j+u\,\mathbf k$ :: 三個分量放在一起。
- $u\ge0,\quad0\le v\le2\pi$ :: 題目沒有限制高度，所以 $u$ 沒有上限。要畫到 $z=3$ 就取 $0\le u\le3$。

== 另一種寫法
直接用函數圖形：$\mathbf r(x,y)=x\,\mathbf i+y\,\mathbf j+\sqrt{x^2+y^2}\,\mathbf k$，$(x,y)$ 是平面上任意一點。它也正確，描出同一個圓錐。

兩種寫法的好用程度不同。第一種的圓錐面到高度 $3$ 為止時，參數區域是長方形 $0\le u\le3$、$0\le v\le2\pi$，積分上下限都是數字，式子裡也沒有根號。

== 驗算與錯法
**代回驗算。** $u=2$、$v=\frac\pi6$ 給 $(\sqrt3,1,2)$，而 $\sqrt{3+1}=2$，相符。

**常見錯法一。** 寫成 $z=u^2$。那是 $z=x^2+y^2$，拋物面。

**常見錯法二。** 讓 $u$ 也取負值。$u=-1$ 時 $z=-1$，跑到下半部的圓錐去了，不滿足 $z=\sqrt{x^2+y^2}\ge0$。
:::

:::widget surface_int_gym 參數化練習台
藍色線框是目標曲面。右邊四組參數式，選一組畫上去，看有沒有剛好蓋住。

1. 選錯時先看圖：是形狀不對，還是範圍不對？
2. 再看兩個面積。球面的第一個選項外觀完全正確，面積卻是兩倍，因為每一點被蓋了兩次。
3. 六個曲面都做對，再往下讀。
:::

### 法向量與切平面

$v$ 固定在 $v_0$，$\mathbf r(u,v_0)$ 是曲面上的一條曲線 $C_1$，切向量是 $\mathbf r_u$。$u$ 固定在 $u_0$，得到另一條曲線 $C_2$，切向量是 $\mathbf r_v$：
$$\mathbf r_u=\frac{\partial x}{\partial u}\,\mathbf i+\frac{\partial y}{\partial u}\,\mathbf j+\frac{\partial z}{\partial u}\,\mathbf k$$
$$\mathbf r_v=\frac{\partial x}{\partial v}\,\mathbf i+\frac{\partial y}{\partial v}\,\mathbf j+\frac{\partial z}{\partial v}\,\mathbf k$$
兩個向量都貼著曲面。同時垂直於這兩個方向的，就是曲面的法向量，而外積正好做這件事。

:::definition 15.9（參數曲面的法向量 Normal vector）
設 $S$ 是定義在開區域 $D$ 上的平滑參數曲面，$(u_0,v_0)$ 在 $D$ 內。在對應的點 $(x_0,y_0,z_0)$，
$$\mathbf r_u\times\mathbf r_v=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\[2pt]\frac{\partial x}{\partial u}&\frac{\partial y}{\partial u}&\frac{\partial z}{\partial u}\\[2pt]\frac{\partial x}{\partial v}&\frac{\partial y}{\partial v}&\frac{\partial z}{\partial v}\end{vmatrix}$$
是一個法向量，偏導數都在 $(u_0,v_0)$ 取值。
:::

**平滑**（smooth）有兩個條件：$x$、$y$、$z$ 對 $u$、$v$ 的一階偏導數都連續，而且 $D$ 內每一點的 $\mathbf r_u\times\mathbf r_v$ 都不是 $\mathbf 0$。直觀上，曲面沒有尖角或摺痕，處處有切平面。球面、橢球面、拋物面都平滑。圓錐不平滑，頂點是尖的。

:::note 記號提醒
$\mathbf r_u\times\mathbf r_v$ 的長度通常不是 $1$。從 15.6 節開始，粗體 $\mathbf N$ 專指**單位**法向量。另外，斜體的 $N$ 是向量場 $\mathbf F=M\,\mathbf i+N\,\mathbf j+P\,\mathbf k$ 的第二個分量，是純量函數。三個東西長得像，看粗體與上下文分辨。
:::

:::widget surface_int_patch 兩個切向量、法向量和小平行四邊形
左圖的紅色是曲面上的一小塊。右圖把它放大，並轉成切平面水平的角度：紅色是曲面，綠色是 $\mathbf r_u\Delta u$ 和 $\mathbf r_v\Delta v$ 張出的平行四邊形。

1. 選球面，把 $u$ 從 $\frac\pi2\approx1.57$ 拉向 $0$。同樣大小的 $\Delta u\Delta v$，越靠近北極，曲面上的小塊越小。長度剛好是 $\sin u$。
2. 把步長縮小。紅色和綠色越來越貼，後兩格數字越來越近。
3. 按 $\mathbf r_v\times\mathbf r_u$。法向量翻到另一側，長度不變。
4. 選圓錐，把 $u$ 拉到 $0$。法向量消失了，頂點沒有切平面。
:::

:::example ch15/15.5/5 拋物面的切平面
求拋物面 $\mathbf r(u,v)=u\,\mathbf i+v\,\mathbf j+(u^2+v^2)\,\mathbf k$ 在點 $(1,2,5)$ 的切平面方程式。

== 步驟
- $u=1,\quad v=2$ :: 先把點換成參數。$x=u=1$、$y=v=2$，再檢查 $z=1^2+2^2=5$，點真的在曲面上。
- $\mathbf r_u=\mathbf i+2u\,\mathbf k$ :: 對 $u$ 微分，$v$ 當常數。$\mathbf j$ 分量 $v$ 的導數是 $0$。
- $\mathbf r_v=\mathbf j+2v\,\mathbf k$ :: 對 $v$ 微分，$u$ 當常數。
- $\mathbf r_u\times\mathbf r_v=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\1&0&2u\\0&1&2v\end{vmatrix}$ :: 第一列放 $\mathbf r_u$，第二列放 $\mathbf r_v$。
- $=-2u\,\mathbf i-2v\,\mathbf j+\mathbf k$ :: $\mathbf i$：$0\cdot2v-2u\cdot1$。$\mathbf j$：$-(1\cdot2v-2u\cdot0)$。$\mathbf k$：$1\cdot1-0$。
- 在 $(1,2)$：$-2\,\mathbf i-4\,\mathbf j+\mathbf k$ :: 代 $u=1$、$v=2$。要在代點之後才寫平面，法向量必須是常數。
- $-2(x-1)-4(y-2)+(z-5)=0$ :: 平面方程式：法向量和 $\langle x-1,y-2,z-5\rangle$ 內積為 $0$。
- $z=2x+4y-5$ :: 展開得 $-2x+2-4y+8+z-5=0$，移項。

== 換方法：用梯度
把曲面寫成 $G(x,y,z)=z-x^2-y^2=0$。13.7 節說 $\nabla G$ 垂直於等位曲面：
$$\nabla G=\langle-2x,-2y,1\rangle$$
在 $(1,2,5)$ 是 $\langle-2,-4,1\rangle$，和 $\mathbf r_u\times\mathbf r_v$ 完全相同。函數圖形用 $x$、$y$ 當參數時一定會這樣。

== 驗算與錯法
**代點驗算。** $2(1)+4(2)-5=5$，平面通過 $(1,2,5)$。在旁邊取 $(1.1,2,\cdot)$：平面高度 $5.2$，曲面高度 $1.21+4=5.21$，只差 $0.01$。往 $x$ 方向走 $0.1$，誤差是 $0.1$ 的平方，正是相切的特徵。

**常見錯法一。** 把 $-2u\,\mathbf i-2v\,\mathbf j+\mathbf k$ 直接寫進平面，得到 $-2u(x-1)+\cdots$。法向量還含有變數，那不是平面。

**常見錯法二。** 把點 $(1,2,5)$ 的 $5$ 也當成參數代進去。參數只有 $u$、$v$ 兩個。
:::

### 曲面面積：$dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,dA$

想法和 14.5 節一樣。把 $D$ 切成小長方形，面積 $\Delta A_i=\Delta u_i\Delta v_i$。它對應的曲面小塊 $\Delta S_i$，用切平面上的平行四邊形代替，兩邊是 $\Delta u_i\,\mathbf r_u$ 和 $\Delta v_i\,\mathbf r_v$：
$$\Delta S_i\approx\lVert\Delta u_i\,\mathbf r_u\times\Delta v_i\,\mathbf r_v\rVert=\lVert\mathbf r_u\times\mathbf r_v\rVert\,\Delta u_i\Delta v_i$$

:::definition 15.10（參數曲面的面積 Area of a parametric surface）
設 $S$ 是定義在開區域 $D$ 上的平滑參數曲面，而且 $S$ 上每一點恰好對應 $D$ 中一點，則
$$\text{曲面面積}=\iint_SdS=\iint_D\lVert\mathbf r_u\times\mathbf r_v\rVert\,dA$$
:::

條件少了會怎樣：

- **每一點恰好一次。** 球面若取 $0\le u\le2\pi$，每一點蓋兩次，面積會變成兩倍。只在接縫或一兩個點重複沒關係，它們的面積是 $0$。
- **平滑。** 圓錐頂點不平滑，但只壞在一個點，面積公式仍然算得出正確答案。如果一整塊區域的 $\mathbf r_u\times\mathbf r_v$ 都是 $\mathbf 0$，那一塊其實塌成線或點，沒有面積。

:::key $dA$ 和 $dS$ 差在哪裡
$dA$ 是**平的參數區域**裡的面積，$dS$ 是**彎的曲面**上的面積。放大倍率是 $\lVert\mathbf r_u\times\mathbf r_v\rVert$。

| 曲面 | 參數 | $dS$ |
|---|---|---|
| $z=g(x,y)$ | $x,y$ | $\sqrt{1+g_x^2+g_y^2}\,dA$ |
| 圓柱，半徑 $a$ | 角度 $u$、高度 $v$ | $a\,du\,dv$ |
| 球面，半徑 $a$ | $u=\phi$、$v=\theta$ | $a^2\sin u\,du\,dv$ |
| 圓錐 $z=\sqrt{x^2+y^2}$ | 半徑 $u$、角度 $v$ | $\sqrt2\,u\,du\,dv$ |

倍率裡已經包含所有的修正。用 $u$、$v$ 當參數時 $dA=du\,dv$，**不要再乘 $r$**。
:::

第一列可以自己驗證。函數圖形 $\mathbf r(x,y)=\langle x,y,f(x,y)\rangle$ 的 $\mathbf r_x=\langle1,0,f_x\rangle$、$\mathbf r_y=\langle0,1,f_y\rangle$，
$$\mathbf r_x\times\mathbf r_y=-f_x\,\mathbf i-f_y\,\mathbf j+\mathbf k$$
長度是 $\sqrt{1+f_x^2+f_y^2}$，回到 14.5 節的公式。

:::example ch15/15.5/6 單位球面的面積
求單位球面 $\mathbf r(u,v)=\sin u\cos v\,\mathbf i+\sin u\sin v\,\mathbf j+\cos u\,\mathbf k$ 的面積，$D$ 是 $0\le u\le\pi$、$0\le v\le2\pi$。

== 步驟
- $\mathbf r_u=\cos u\cos v\,\mathbf i+\cos u\sin v\,\mathbf j-\sin u\,\mathbf k$ :: 對 $u$ 微分，$v$ 當常數。
- $\mathbf r_v=-\sin u\sin v\,\mathbf i+\sin u\cos v\,\mathbf j$ :: 對 $v$ 微分。$\cos u$ 裡沒有 $v$，$\mathbf k$ 分量是 $0$。

**算外積的三個分量**

- $\mathbf i$：$\cos u\sin v\cdot0-(-\sin u)(\sin u\cos v)$ $=\sin^2u\cos v$ :: 遮住第一行，交叉相乘相減。
- $\mathbf j$：$-\left[\cos u\cos v\cdot0-(-\sin u)(-\sin u\sin v)\right]$ $=\sin^2u\sin v$ :: $\mathbf j$ 前面有負號。括號裡是 $-\sin^2u\sin v$，負負得正。
- $\mathbf k$：$\sin u\cos u\cos^2v+\sin u\cos u\sin^2v$ $=\sin u\cos u$ :: 提出 $\sin u\cos u$，用 $\cos^2v+\sin^2v=1$。

**算長度**

- $\lVert\mathbf r_u\times\mathbf r_v\rVert=\sqrt{\sin^4u+\sin^2u\cos^2u}$ :: 前兩個分量平方相加，$\sin^4u(\cos^2v+\sin^2v)=\sin^4u$。
- $=\sqrt{\sin^2u(\sin^2u+\cos^2u)}=\sqrt{\sin^2u}$ :: 提出 $\sin^2u$。
- $=\sin u$ :: $\sqrt{\sin^2u}=\lvert\sin u\rvert$。在 $0\le u\le\pi$ 上 $\sin u\ge0$，絕對值可以拿掉。

**積分**

- $A=\int_0^{2\pi}\int_0^\pi\sin u\,du\,dv$ :: 定義 15.10，$dA=du\,dv$。
- $\int_0^\pi\sin u\,du=\left[-\cos u\right]_0^\pi=1+1=2$ :: $-\cos\pi=1$，減去 $-\cos0=-1$。
- $A=\int_0^{2\pi}2\,dv=4\pi$ :: 內層是常數，乘上 $2\pi$。

== 圖形
外積可以整理成 $\sin u\,\langle\sin u\cos v,\sin u\sin v,\cos u\rangle=\sin u\;\mathbf r(u,v)$。法向量和位置向量同方向，所以是**朝外**的。

倍率 $\sin u$ 也有幾何意義。緯線圈的半徑是 $\sin u$，角度走 $dv$，弧長是 $\sin u\,dv$；沿經線走 $du$，弧長就是 $du$。小塊是兩個弧長相乘。

== 驗算與錯法
**換方法驗算。** 球面積公式 $4\pi(1)^2=4\pi$，相同。只看赤道附近 $\frac\pi3\le u\le\frac{2\pi}3$，公式給 $2\pi\left(\cos\frac\pi3-\cos\frac{2\pi}3\right)=2\pi$。這一帶高度是 $1$，球帶面積公式 $2\pi Rh=2\pi$，也相同。

**常見錯法一。** 漏掉倍率，算成 $\iint_DdA=2\pi^2\approx19.7$。那是參數區域的面積，不是球面的。

**常見錯法二。** 又多乘一個 $\sin u$。倍率已經從外積算出來，不必再加球座標的 $\rho^2\sin\phi$。
:::

:::supp 旋轉曲面：和 7.4 節的公式一致
$y=f(x)$（$f\ge0$、$f'$ 連續）在 $a\le x\le b$ 的部分繞 $x$ 軸旋轉，7.4 節的面積是 $\displaystyle2\pi\int_a^bf(x)\sqrt{1+[f'(x)]^2}\,dx$。用參數曲面再算一次：
$$\mathbf r(u,v)=u\,\mathbf i+f(u)\cos v\,\mathbf j+f(u)\sin v\,\mathbf k$$
$$\begin{aligned}\mathbf r_u&=\langle1,\;f'\cos v,\;f'\sin v\rangle\\\mathbf r_v&=\langle0,\;-f\sin v,\;f\cos v\rangle\end{aligned}$$
外積的三個分量依序是 $ff'(\cos^2v+\sin^2v)=ff'$、$-f\cos v$、$-f\sin v$，所以
$$\begin{aligned}\lVert\mathbf r_u\times\mathbf r_v\rVert&=\sqrt{f^2(f')^2+f^2}\\&=f\sqrt{1+(f')^2}\end{aligned}$$
最後一步用到 $f\ge0$。對 $v$ 從 $0$ 積到 $2\pi$ 得到 $2\pi$，就是 7.4 節的公式。
:::

:::warn 15.5 最容易出錯的地方
- 範圍蓋了兩次，或少蓋一塊。球面的 $u$ 只到 $\pi$。
- 圓柱的軸認錯。方程式裡缺哪個字母，圓柱就沿那個軸延伸。
- 外積的 $\mathbf j$ 分量漏掉負號。
- 切平面的法向量忘了代入那一點的 $u$、$v$。
- 有了 $\lVert\mathbf r_u\times\mathbf r_v\rVert$ 又多乘一個 $r$。
:::

:::quiz 15.5 觀念
$\mathbf r(u,v)=\langle u,\;2\cos v,\;2\sin v\rangle$，$0\le u\le5$、$0\le v\le2\pi$ 是什麼曲面？
- [ ] 沿 $z$ 軸的圓柱，半徑 $2$ :: 走圓的是 $y$ 和 $z$，自由的是 $x$。
- [x] 沿 $x$ 軸的圓柱，半徑 $2$、長 $5$ :: 對。$y^2+z^2=4$，方程式裡沒有 $x$。
- [ ] 半徑 $2$ 的球面 :: 球面的三個座標平方和要是常數。這裡 $x$ 可以從 $0$ 到 $5$。
- [ ] 沿 $x$ 軸的圓錐 :: 圓錐的半徑會隨 $u$ 改變，這裡固定是 $2$。
:::

:::quiz 15.5 計算
$\mathbf r(u,v)=\langle u,v,uv\rangle$ 在 $(u,v)=(2,3)$ 的一個法向量是？
- [x] $\langle-3,-2,1\rangle$ :: 對。$\mathbf r_u=\langle1,0,v\rangle$、$\mathbf r_v=\langle0,1,u\rangle$，外積是 $\langle-v,-u,1\rangle$。
- [ ] $\langle-2,-3,1\rangle$ :: $u$、$v$ 放反了。$z=uv$ 對 $u$ 的偏導數是 $v$。
- [ ] $\langle3,2,1\rangle$ :: 忘了外積展開時的負號。用內積檢查：和 $\mathbf r_u=\langle1,0,3\rangle$ 的內積是 $6$，不垂直。
- [ ] $\langle2,3,6\rangle$ :: 這是點的位置，不是法向量。
:::

:::quiz 15.5 觀念
半徑 $a$ 的圓柱側面用角度 $u$ 和高度 $v$ 當參數，$dS$ 是什麼？
- [ ] $du\,dv$ :: $u$ 是角度，走 $du$ 的弧長是 $a\,du$。
- [ ] $r\,dr\,du$ :: 這是平面極座標的面積。圓柱側面的半徑固定，沒有 $dr$。
- [ ] $a^2\,du\,dv$ :: 只有角度方向要乘半徑。高度 $v$ 本來就是長度。
- [x] $a\,du\,dv$ :: 對。$\lVert\mathbf r_u\times\mathbf r_v\rVert=a$。對整圈、高 $h$ 積分得 $2\pi ah$。
:::

:::quiz 15.5 觀念
球面在北極明明很平滑，為什麼 $\mathbf r(u,v)=\langle\sin u\cos v,\sin u\sin v,\cos u\rangle$ 在 $u=0$ 的 $\mathbf r_u\times\mathbf r_v=\mathbf 0$？
- [ ] 北極沒有切平面 :: 有，就是水平面 $z=1$。
- [ ] 外積算錯了，應該是 $\langle0,0,1\rangle$ :: 沒算錯。長度是 $\sin u$，$u=0$ 時就是 $0$。
- [x] 這組參數把整條 $u=0$ 的邊擠成一點 :: 對。是參數式的問題，不是曲面的問題。換成 $\langle x,y,\sqrt{1-x^2-y^2}\rangle$，北極的法向量是 $\langle0,0,1\rangle$。
:::

## 曲面積分 {#s156 15.6}

:::why
廚房的排風罩要抽走多少空氣，要看罩口每一小塊的風速，還要看風是不是正對著罩口吹。風斜著掠過罩口，速度再大也沒進去多少。把每一小塊的「風速在法線方向的分量」乘上面積再加總，得到每秒通過的體積，單位是 $\mathrm{m^3/s}$。這個加總就是曲面積分，它的名字叫**通量**。
:::

:::video 15.6
:::

### 純量的曲面積分：$\iint_S f\,dS$

:::predict 一片彎曲的鈑金，面密度 $\rho(x,y,z)$ 各處不同。總質量怎麼算？
切成很多小塊，每塊的質量約是 $\rho\,\Delta S$，加起來取極限。注意乘的是曲面上真正的面積 $\Delta S$，不是影子面積 $\Delta A$。
:::

設 $S$ 是 $z=g(x,y)$，$R$ 是它在 $xy$ 平面的投影。把 $R$ 切成小方格，曲面跟著切成小塊，在每塊取一點的 $f$ 值，乘上那塊的面積：
$$\iint_Sf(x,y,z)\,dS=\lim_{\lVert\Delta\rVert\to0}\sum_{i=1}^nf(x_i,y_i,z_i)\,\Delta S_i$$
這個極限存在時，叫 $f$ 在 $S$ 上的**曲面積分**（也叫第一類曲面積分）。小塊面積 $\Delta S_i\approx\sqrt{1+g_x^2+g_y^2}\,\Delta A_i$，所以它可以變成二重積分。

:::theorem 15.10（曲面積分的計算 Evaluating a surface integral）
設 $S$ 的方程式是 $z=g(x,y)$，$R$ 是它在 $xy$ 平面的投影。若 $g$、$g_x$、$g_y$ 在 $R$ 上連續，$f$ 在 $S$ 上連續，則
$$\begin{aligned}&\iint_Sf(x,y,z)\,dS\\&=\iint_Rf(x,y,g(x,y))\sqrt{1+g_x^2+g_y^2}\,dA\end{aligned}$$
:::

用的時候做三個替換，缺一不可：

1. $z$ 換成 $g(x,y)$。點在曲面上，$z$ 不是自由的。
2. $dS$ 換成 $\sqrt{1+g_x^2+g_y^2}\,dA$。
3. $S$ 換成投影 $R$，上下限看 $R$。

曲面不適合投影到 $xy$ 平面時，換一個方向投影：

| 曲面寫成 | 投影到 | $dS$ |
|---|---|---|
| $z=g(x,y)$ | $xy$ 平面 | $\sqrt{1+g_x^2+g_y^2}\,dA$ |
| $y=g(x,z)$ | $xz$ 平面 | $\sqrt{1+g_x^2+g_z^2}\,dA$ |
| $x=g(y,z)$ | $yz$ 平面 | $\sqrt{1+g_y^2+g_z^2}\,dA$ |

$f=1$ 時，曲面積分就是曲面面積。例如平面 $z=x$ 在 $0\le x\le1$、$0\le y\le1$ 上方的部分，$g_x=1$、$g_y=0$，面積是 $\iint_R\sqrt2\,dA=\sqrt2$。它是一塊寬 $1$、斜邊 $\sqrt2$ 的長方形，答案合理。

:::example ch15/15.6/2 四分之一圓柱：投影到底面
求 $\displaystyle\iint_S(x+z)\,dS$，$S$ 是圓柱 $y^2+z^2=9$ 在第一卦限、$x=0$ 與 $x=4$ 之間的部分。

== 步驟
- $z=g(x,y)=\sqrt{9-y^2}$ :: 第一卦限 $z\ge0$，取正根。
- $R$：$0\le x\le4,\ 0\le y\le3$ :: 圓柱半徑是 $3$，$y$ 從 $0$ 到 $3$。題目給 $x$ 的範圍。
- $g_x=0,\quad g_y=\frac{-y}{\sqrt{9-y^2}}$ :: $g$ 裡沒有 $x$。$g_y$ 用連鎖律：$\frac{-2y}{2\sqrt{9-y^2}}$。
- $1+g_x^2+g_y^2=1+\frac{y^2}{9-y^2}=\frac9{9-y^2}$ :: 通分，$y^2$ 抵消。
- $dS=\frac3{\sqrt{9-y^2}}\,dA$ :: 開根號。
- $(x+z)\,dS=\left(x+\sqrt{9-y^2}\right)\frac3{\sqrt{9-y^2}}\,dA$ :: $z$ 要換成 $\sqrt{9-y^2}$，不能留著。
- $=\left(\frac{3x}{\sqrt{9-y^2}}+3\right)dA$ :: 乘開。第二項的根號抵消。
- $\int_0^4\left(\frac{3x}{\sqrt{9-y^2}}+3\right)dx=\frac{24}{\sqrt{9-y^2}}+12$ :: 先對 $x$ 積分，$y$ 當常數。$\int_0^43x\,dx=24$。
- $\int_0^3\frac{24}{\sqrt{9-y^2}}\,dy=\lim_{b\to3^-}24\arcsin\frac b3=12\pi$ :: $y=3$ 時分母是 $0$，這是瑕積分，要用極限。$\arcsin1=\frac\pi2$。
- $\int_0^312\,dy=36$ :: 常數乘長度。
- $\iint_S(x+z)\,dS=12\pi+36\approx73.70$ :: 兩部分相加。

== 圖形
$S$ 像一段橫放的拱頂，沿 $x$ 軸長 $4$，截面是四分之一圓。上緣 $y=0$、$z=3$ 那裡接近水平，放大倍率接近 $1$。下緣 $y=3$、$z=0$ 那裡是鉛直的，一點點影子就對應很多曲面，倍率衝到無限大。這就是出現瑕積分的原因，曲面本身沒有任何問題。

== 驗算與錯法
**用平均值驗算。** 曲面面積是四分之一圓弧長乘上長度：$\frac14\cdot2\pi\cdot3\cdot4=6\pi$。$x$ 在曲面上平均是 $2$，$z=3\sin\theta$ 對弧長的平均是 $3\cdot\frac2\pi=\frac6\pi$。所以積分是 $6\pi\left(2+\frac6\pi\right)=12\pi+36$，相同。

**常見錯法一。** 忘了把 $dS$ 換掉，直接算 $\iint_R(x+\sqrt{9-y^2})\,dA=24+9\pi\approx52.3$。這把彎的面當成平的，答案偏小。

**常見錯法二。** $z$ 留在積分裡當常數。$z$ 會隨 $y$ 改變。
:::

### 用參數式算

曲面寫成 $\mathbf r(u,v)$ 時，放大倍率換成外積的長度：
$$\iint_Sf\,dS=\iint_Df(\mathbf r(u,v))\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,dA$$
它和 15.2 節的弧長線積分是同一個樣子：

| | 微小量 | 積分 |
|---|---|---|
| 曲線 | $ds=\lVert\mathbf r'(t)\rVert\,dt$ | $\displaystyle\int_a^bf(\mathbf r(t))\,\lVert\mathbf r'(t)\rVert\,dt$ |
| 曲面 | $dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,dA$ | $\displaystyle\iint_Df(\mathbf r(u,v))\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,dA$ |

:::example ch15/15.6/4 同一題，用參數式重算
例題 2 求過 $\displaystyle\iint_S(x+z)\,dS$，$S$ 是圓柱 $y^2+z^2=9$ 在第一卦限、$x=0$ 與 $x=4$ 之間的部分。改用參數式再算一次。

== 步驟
- $\mathbf r(x,\theta)=x\,\mathbf i+3\cos\theta\,\mathbf j+3\sin\theta\,\mathbf k$ :: 方程式缺 $x$，$x$ 自己當參數；$y$、$z$ 走半徑 $3$ 的圓，用角度當參數。
- $0\le x\le4,\quad0\le\theta\le\frac\pi2$ :: 第一卦限要 $y\ge0$、$z\ge0$，所以 $\cos\theta$、$\sin\theta$ 都不能是負的。
- $\mathbf r_x=\mathbf i$ :: 對 $x$ 微分。
- $\mathbf r_\theta=-3\sin\theta\,\mathbf j+3\cos\theta\,\mathbf k$ :: 對 $\theta$ 微分。
- $\mathbf r_x\times\mathbf r_\theta=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\1&0&0\\0&-3\sin\theta&3\cos\theta\end{vmatrix}$ :: 排成行列式。
- $=-3\cos\theta\,\mathbf j-3\sin\theta\,\mathbf k$ :: $\mathbf i$ 分量 $0$；$\mathbf j$ 分量 $-(1\cdot3\cos\theta-0)$；$\mathbf k$ 分量 $1\cdot(-3\sin\theta)-0$。
- $\lVert\mathbf r_x\times\mathbf r_\theta\rVert=\sqrt{9\cos^2\theta+9\sin^2\theta}=3$ :: 倍率是常數，等於半徑。
- $\iint_S(x+z)\,dS=\int_0^4\int_0^{\pi/2}(x+3\sin\theta)\cdot3\,d\theta\,dx$ :: $z$ 換成 $3\sin\theta$，$dS$ 換成 $3\,d\theta\,dx$。
- $\int_0^{\pi/2}(3x+9\sin\theta)\,d\theta=\left[3x\theta-9\cos\theta\right]_0^{\pi/2}$ :: 對 $\theta$ 積分，$x$ 當常數。
- $=\frac{3\pi}2x+9$ :: 上限 $\frac{3\pi}2x-0$，下限 $0-9$，相減。
- $\int_0^4\left(\frac{3\pi}2x+9\right)dx=\frac{3\pi}4\cdot16+36$ :: $\int_0^4x\,dx=8$。
- $=12\pi+36$ :: 和例題 2 相同。

== 兩種做法比較
| | 投影到底面 | 參數式 |
|---|---|---|
| 放大倍率 | $\frac3{\sqrt{9-y^2}}$ | $3$ |
| 在 $z=0$ 的邊 | 倍率無限大，要用極限 | 沒有問題 |
| 要用的積分 | $\arcsin$ | 只有 $\sin$ |

圓柱和球面優先用角度當參數。投影法留給拋物面和平面。

== 驗算與錯法
**檢查外積方向。** $\langle0,-3\cos\theta,-3\sin\theta\rangle$ 指向 $x$ 軸，是朝內的。這一題只用到長度，方向沒有影響。如果是通量，就要先確認題目要哪一側。

**常見錯法。** 看到圓就寫 $r\,dr\,d\theta$。這裡半徑固定是 $3$，沒有 $dr$，參數是 $x$ 和 $\theta$。
:::

### 曲面的方向：先選哪一側

通量要問「從哪一側穿到哪一側」，所以曲面要先選定一側。做法是在每一點（邊界上的點除外）選一個單位法向量 $\mathbf N$，而且沿著曲面移動時連續變化。

**可定向**（orientable）：做得到這件事的曲面。選好 $\mathbf N$ 之後，稱為**有向曲面**（oriented surface）。連成一片的可定向曲面有兩種選法，互差一個負號。球面、拋物面、橢球面、平面都可定向。

不是每張面都有兩側。

:::widget surface_int_mobius 帶著法向量走一圈
1. 先看莫比烏斯帶。把滑桿慢慢拉到 $100\%$，紅色的 $\mathbf N$ 一路連續變化，回到起點時卻和綠色的相反。
2. 換成圓柱帶。走完一圈，$\mathbf N$ 回到原來的方向。
3. 想一想：如果要把莫比烏斯帶的「正面」塗成紅色，會發生什麼事？
:::

莫比烏斯帶（Möbius strip）只有一側，塗到最後整條都是紅的，所以沒辦法說水是從哪一側流到哪一側。通量、散度定理、斯托克斯定理都要求曲面可定向。

單位法向量有兩種算法：

**函數圖形 $z=g(x,y)$。** 令 $G(x,y,z)=z-g(x,y)$，梯度 $\nabla G$ 垂直於曲面。
$$\mathbf N_{\text{上}}=\frac{\nabla G}{\lVert\nabla G\rVert}=\frac{-g_x\,\mathbf i-g_y\,\mathbf j+\mathbf k}{\sqrt{1+g_x^2+g_y^2}}$$
$\mathbf k$ 分量是正的，所以朝上。朝下就整個加負號，分子變成 $g_x\,\mathbf i+g_y\,\mathbf j-\mathbf k$。曲面是 $y=g(x,z)$ 或 $x=g(y,z)$ 時，改用 $G=y-g(x,z)$ 或 $G=x-g(y,z)$。

**參數曲面。**
$$\mathbf N=\frac{\mathbf r_u\times\mathbf r_v}{\lVert\mathbf r_u\times\mathbf r_v\rVert}\quad\text{或}\quad\mathbf N=\frac{\mathbf r_v\times\mathbf r_u}{\lVert\mathbf r_v\times\mathbf r_u\rVert}$$
哪一個朝上，要看參數的順序，**不能背**。例題 4 的 $\mathbf r_x\times\mathbf r_\theta$ 就朝下。算完代一個點進去，看它指哪裡。

:::note 封閉曲面的約定
球面、立方體表面這種圍住一塊立體的曲面，習慣取**朝外**的 $\mathbf N$。所以通量是正的，代表流出比流入多。
:::

### 通量：$\iint_S\mathbf F\cdot\mathbf N\,dS$

把曲面 $S$ 想成放在水流裡的網子，$\mathbf F$ 是水的速度。看一小塊面積 $\Delta S$：單位時間內穿過去的水，形成一個斜的柱體，底是 $\Delta S$，**高**是速度在法線方向的分量 $\mathbf F\cdot\mathbf N$。所以
$$\Delta V\approx(\mathbf F\cdot\mathbf N)\,\Delta S$$

:::definition 15.11（通量積分 Flux integral）
設 $\mathbf F=M\,\mathbf i+N\,\mathbf j+P\,\mathbf k$，$M$、$N$、$P$ 在曲面 $S$ 上有連續的一階偏導數，$S$ 用單位法向量 $\mathbf N$ 定向。$\mathbf F$ 穿過 $S$ 的**通量**是
$$\iint_S\mathbf F\cdot\mathbf N\,dS$$
:::

這也叫第二類曲面積分，常簡寫成 $\iint_S\mathbf F\cdot d\mathbf S$，其中 $d\mathbf S=\mathbf N\,dS$ 是向量，$dS$ 是純量。$\mathbf F$ 是速度時，通量是每單位時間通過的體積。乘上流體密度 $\rho$，$\iint_S\rho\,\mathbf F\cdot\mathbf N\,dS$ 就是每單位時間通過的質量。

:::widget surface_int_flux 場穿過曲面，正負怎麼來
綠色的地方順著 $\mathbf N$ 穿過，紅色的地方逆著 $\mathbf N$ 穿過，灰色的地方剛好和曲面平行。

1. 圓盤配「等速往上」，把傾斜角從 $0^\circ$ 拉到 $180^\circ$。通量照 $4\pi\cos$ 變化，$90^\circ$ 時是 $0$，面積從頭到尾沒變。
2. 按「$\mathbf N$ 反過來」。綠和紅互換，淨通量變號。
3. 換成整個球面，場還是「等速往上」。下半部流進來 $4\pi$，上半部流出去 $4\pi$，淨通量是 $0$。
4. 場換成「向外散」，每一處都是綠的，通量 $16\pi$。
5. 把傾斜角拉回 $0^\circ$，比較上半球面和圓盤，它們的邊界相同。場用「等速往上」時，兩者的通量也相同，都是 $4\pi$。15.7 節會說明原因。
:::

### 計算通量：根號會抵消

通量看起來有兩個根號，一個在 $\mathbf N$ 的分母，一個在 $dS$。它們剛好抵消：
$$\begin{aligned}\mathbf N\,dS&=\frac{\nabla G}{\lVert\nabla G\rVert}\,dS\\&=\frac{\nabla G}{\sqrt{g_x^2+g_y^2+1}}\sqrt{g_x^2+g_y^2+1}\;dA\\&=\nabla G\,dA\end{aligned}$$

:::theorem 15.11（通量積分的計算 Evaluating a flux integral）
設 $S$ 是有向曲面 $z=g(x,y)$，$R$ 是它在 $xy$ 平面的投影。

$S$ 朝**上**定向：
$$\iint_S\mathbf F\cdot\mathbf N\,dS=\iint_R\mathbf F\cdot\left[-g_x\,\mathbf i-g_y\,\mathbf j+\mathbf k\right]dA$$
$S$ 朝**下**定向：
$$\iint_S\mathbf F\cdot\mathbf N\,dS=\iint_R\mathbf F\cdot\left[g_x\,\mathbf i+g_y\,\mathbf j-\mathbf k\right]dA$$
:::

參數曲面也一樣，倍率和分母抵消：
$$\iint_S\mathbf F\cdot\mathbf N\,dS=\pm\iint_D\mathbf F(\mathbf r(u,v))\cdot(\mathbf r_u\times\mathbf r_v)\,dA$$
$\mathbf r_u\times\mathbf r_v$ 和題目指定的 $\mathbf N$ 同側取正號，異側取負號。

:::strategy 計算通量的步驟
1. 曲面封閉嗎？封閉又處處有定義，先想 15.7 節的散度定理。
2. $\mathbf F\cdot\mathbf N$ 在曲面上是不是常數？是的話，直接乘面積。
3. 都不是，就寫 $\mathbf N\,dS=\langle-g_x,-g_y,1\rangle\,dA$ 或 $(\mathbf r_u\times\mathbf r_v)\,dA$，**不要再算長度**。
4. 代一個點，確認方向和題目要求的一致。
5. 把 $\mathbf F$ 裡的 $x$、$y$、$z$ 全部換成參數，再積分。
:::

:::example ch15/15.6/6 平方反比場穿過球面
求 $\mathbf F$ 穿過球面 $S$：$x^2+y^2+z^2=a^2$ 的通量，$S$ 朝外定向。$\mathbf F$ 是平方反比場
$$\mathbf F(x,y,z)=\frac{kq}{\lVert\mathbf r\rVert^2}\,\frac{\mathbf r}{\lVert\mathbf r\rVert}=\frac{kq\,\mathbf r}{\lVert\mathbf r\rVert^3}$$
其中 $\mathbf r=x\,\mathbf i+y\,\mathbf j+z\,\mathbf k$。

== 步驟
- 在 $S$ 上，$\lVert\mathbf r\rVert=\sqrt{x^2+y^2+z^2}=a$ :: 積分只用到曲面上的點，它們到原點的距離都是 $a$。
- $\mathbf F=\frac{kq}{a^3}\,\mathbf r$ :: 把 $\lVert\mathbf r\rVert^3$ 換成 $a^3$。
- $\mathbf N=\frac{\mathbf r}{\lVert\mathbf r\rVert}=\frac{\mathbf r}a$ :: 球面朝外的方向就是從球心指出來的方向，除以長度變成單位向量。
- $\mathbf F\cdot\mathbf N=\frac{kq}{a^3}\cdot\frac{\mathbf r\cdot\mathbf r}a$ :: 純量提到前面。
- $=\frac{kq}{a^4}\cdot a^2=\frac{kq}{a^2}$ :: $\mathbf r\cdot\mathbf r=\lVert\mathbf r\rVert^2=a^2$。整個球面上都是同一個常數。
- $\iint_S\mathbf F\cdot\mathbf N\,dS=\frac{kq}{a^2}\iint_SdS$ :: 常數提到積分外面。
- $=\frac{kq}{a^2}\cdot4\pi a^2$ :: 剩下的積分就是球面積。
- $=4\pi kq$ :: $a^2$ 抵消，答案和半徑無關。

== 換方法：投影到 $xy$ 平面
對稱性用不上時，要會走一般的路。先算上半球面 $g=\sqrt{a^2-x^2-y^2}$，朝上就是朝外。

- $-g_x=\frac xg,\quad-g_y=\frac yg$。微分 $\sqrt{a^2-x^2-y^2}$。
- $\mathbf F\cdot\langle-g_x,-g_y,1\rangle=\frac{kq}{a^3}\left(\frac{x^2}g+\frac{y^2}g+g\right)$。定理 15.11，曲面上 $z=g$。
- $=\frac{kq}{a^3}\cdot\frac{x^2+y^2+g^2}g=\frac{kq}{a\,g}$。通分，分子是 $a^2$。
- $\iint_R\frac{kq}{a\sqrt{a^2-r^2}}\,dA=\frac{2\pi kq}a\int_0^a\frac r{\sqrt{a^2-r^2}}\,dr$。$R$ 是半徑 $a$ 的圓盤，用極座標。
- $\int_0^a\frac r{\sqrt{a^2-r^2}}\,dr=\lim_{b\to a^-}\left[-\sqrt{a^2-r^2}\right]_0^b=a$。邊緣的分母是 $0$，是瑕積分。
- 上半球面得 $2\pi kq$。$\frac{2\pi kq}a\cdot a$。

下半球面朝外是朝下，由對稱性也是 $2\pi kq$。合起來 $4\pi kq$，相同。

== 這代表什麼
場隨距離變弱，$\frac1{a^2}$；球面隨半徑變大，$a^2$。兩者剛好抵消，所以每一層球面攔到的總量都一樣。像一盞燈，不管燈罩多大，穿過燈罩的光總量相同。

$\mathbf F$ 換成點電荷 $q$ 的電場 $\mathbf E$，$k$ 是庫侖常數，就是**高斯定律**（Gauss's Law）：
$$\iint_S\mathbf E\cdot\mathbf N\,dS=4\pi kq$$
它對任何包住電荷的封閉曲面都成立，不限球面。15.7 節會說明為什麼。

== 驗算與錯法
**檢查單位。** $\mathbf F$ 的大小是 $\frac{kq}{\text{長度}^2}$，乘上面積，長度消掉，剩下 $kq$。答案裡不應該有 $a$。

**常見錯法一。** 把 $\mathbf N$ 寫成 $\mathbf r$，忘了除以 $a$，得到 $4\pi kqa$。答案還含有 $a$，單位不對。

**常見錯法二。** 算出 $\operatorname{div}\mathbf F=0$ 就說通量是 $0$。$\mathbf F$ 在原點沒有定義，而原點在球裡面，散度定理不能這樣用。
:::

:::note 熱通量
熱從高溫流向低溫，沿著 $-\nabla T$ 的方向。穿過曲面 $S$ 的熱流率是
$$H=\iint_S-k\nabla T\cdot\mathbf N\,dS$$
$k$ 是材料的**熱傳導係數**，單位 $\mathrm{W/(m\cdot K)}$。檢查單位：$\nabla T$ 是 $\mathrm{K/m}$，乘 $k$ 得 $\mathrm{W/m^2}$，乘面積得 $\mathrm W$。例如耐火磚牆 $k=1$、厚 $0.2\ \mathrm m$，兩面差 $200\ \mathrm K$，每平方公尺流過 $1\times\frac{200}{0.2}=1000\ \mathrm W$，$3\ \mathrm{m^2}$ 的牆就是 $3000\ \mathrm W$。
:::

### 兩種曲面積分比一比

| | $\displaystyle\iint_Sf\,dS$ | $\displaystyle\iint_S\mathbf F\cdot\mathbf N\,dS$ |
|---|---|---|
| 積什麼 | 純量函數 | 向量場的法線分量 |
| 算出 | 面積、質量、平均溫度 | 流量、熱流率、電通量 |
| 換一側 | 不變 | 變號 |
| 代參數 | 乘 $\lVert\mathbf r_u\times\mathbf r_v\rVert$ | 內積 $\mathbf r_u\times\mathbf r_v$ |
| 函數圖形 | 乘 $\sqrt{1+g_x^2+g_y^2}$ | 內積 $\langle-g_x,-g_y,1\rangle$ |
| 有根號嗎 | 通常有 | 抵消了，沒有 |

:::warn 15.6 最容易出錯的地方
- 把 $dS$ 直接寫成 $dA$。純量積分一定要乘倍率。
- 通量用了 $\langle-g_x,-g_y,1\rangle$，又多乘一次 $\sqrt{1+g_x^2+g_y^2}$。
- 曲面上的 $z$ 沒有換成 $g(x,y)$。
- 沒看題目要朝上還是朝下。
- 以為 $\mathbf r_u\times\mathbf r_v$ 一定朝上或朝外。
:::

:::quiz 15.6 計算
$S$ 是平面 $z=2x+2y$ 在 $0\le x\le1$、$0\le y\le1$ 上方的部分。$\displaystyle\iint_Sz\,dS$ 是多少？
- [ ] $2$ :: 這是 $\iint_R(2x+2y)\,dA$，漏了倍率 $\sqrt{1+4+4}=3$。
- [ ] $3$ :: 這是曲面面積，忘了乘上 $z$。
- [x] $6$ :: 對。$3\iint_R(2x+2y)\,dA=3\cdot2$。
- [ ] $18$ :: 倍率忘了開根號，乘了 $9$。
:::

:::quiz 15.6 觀念
把 $S$ 的定向從朝上改成朝下，下面哪一個會變號？
- [ ] $\displaystyle\iint_SdS$ :: 這是面積，永遠是正的。
- [ ] $\displaystyle\iint_Sx\,dS$ :: 純量曲面積分裡沒有 $\mathbf N$，和方向無關。
- [ ] 三個都會 :: 只有出現 $\mathbf N$ 的才會變號。
- [x] $\displaystyle\iint_S\mathbf F\cdot\mathbf N\,dS$ :: 對。$\mathbf N$ 變成 $-\mathbf N$，內積變號。
:::

:::quiz 15.6 計算
$S$ 是拋物面 $z=x^2+y^2$ 在單位圓盤上方的部分，**朝下**定向。$\mathbf F=\langle0,0,1\rangle$ 的通量是？
- [x] $-\pi$ :: 對。朝下用 $\langle2x,2y,-1\rangle$，內積是 $-1$，乘圓盤面積 $\pi$。
- [ ] $\pi$ :: 這是朝上的答案。
- [ ] $-\frac\pi6(5\sqrt5-1)$ :: 多乘了 $\sqrt{1+4x^2+4y^2}$。用 $\langle g_x,g_y,-1\rangle$ 的時候，根號已經抵消了。
- [ ] $0$ :: $\mathbf F$ 往上吹，會穿過這個碗，不是平行。
:::

:::quiz 15.6 觀念
莫比烏斯帶為什麼不能談通量？
- [ ] 它的面積算不出來 :: 面積只用到 $\lVert\mathbf r_u\times\mathbf r_v\rVert$，可以算。純量曲面積分也沒問題。
- [x] 選不出一整片連續的單位法向量 $\mathbf N$ :: 對。繞一圈回來 $\mathbf N$ 就反向，沒有一致的「這一側」。
- [ ] 它有尖角 :: 它處處平滑，每一點都有切平面。
- [ ] 它不是封閉曲面 :: 圓盤也不封閉，照樣可以算通量。
:::

:::quiz 15.6 計算
$\mathbf F=\langle x,y,z\rangle$，$S$ 是半徑 $3$ 的球面，朝外。最快的算法和答案是？
- [ ] $\mathbf F\cdot\mathbf N=1$，答案 $36\pi$ :: $\mathbf N=\frac{\mathbf r}3$，$\mathbf F\cdot\mathbf N=\frac{9}{3}=3$，不是 $1$。
- [ ] $\mathbf F\cdot\mathbf N=9$，答案 $324\pi$ :: 忘了把 $\mathbf N$ 除以長度 $3$。
- [x] $\mathbf F\cdot\mathbf N=3$，答案 $108\pi$ :: 對。常數 $3$ 乘上球面積 $36\pi$。
- [ ] 球面對稱，答案 $0$ :: 球面對稱不代表流進和流出會抵消。這個場在球面上處處朝外，全部都是流出。
:::

## 散度定理 {#s157 15.7}

:::why
電池模組裡每個電芯都在發熱。溫度穩定之後，外殼每秒散出去的熱，一定等於裡面每秒產生的熱，否則溫度還會繼續變。所以想知道總發熱量，可以在外殼上量熱通量，不必拆開電池。

「外殼上的總流出」等於「裡面所有源頭的加總」，這就是散度定理。流體力學的質量守恆、熱傳的能量平衡、電學的高斯定律，用的都是它。
:::

:::video 15.7
:::

### 從格林定理往上一個維度

15.4 節的第二種向量形式說：平面上，穿過邊界曲線流出去的量，等於裡面散度的加總。
$$\int_C\mathbf F\cdot\mathbf n_{\text{外}}\,ds=\iint_R\operatorname{div}\mathbf F\,dA$$
把平面區域 $R$ 換成立體 $Q$，邊界曲線 $C$ 換成封閉曲面 $S$，就得到空間的版本。

**封閉曲面**是一塊立體的完整邊界，沒有開口。球面、橢球面、立方體的六個面、四面體的四個面都是。碗不是，因為上面是開的。

:::predict 把一塊立體切成兩塊，兩塊各自的流出量相加，和原來整塊的流出量一樣嗎？
一樣。切開的那一面被算了兩次：對左塊來說 $\mathbf N$ 朝右，對右塊來說 $\mathbf N$ 朝左，兩次剛好抵消。剩下的就是原來的外表面。
:::

:::widget surface_int_div 切成小盒子，內部的面互相抵消
區域是一個單位正方體，$Q$：$0\le x,y,z\le1$。綠色盒子流出比流入多，紅色盒子相反。箭頭是選中那一盒六個面的通量。

1. 用 $\langle x^2,xy,-z\rangle$，把「選哪一盒」一格一格拉過去。不管切幾份，內部的面加起來都是 $0$，前後兩個總和相同。
2. 看最後兩格。每一盒的「通量 ÷ 體積」和盒子中心的散度相同。所以散度就是**每單位體積的淨流出**。
3. 換成 $\langle-y,x,0\rangle$。每一盒進出相等，總通量 $0$。
4. 換成點源。散度處處是 $0$，總通量卻是 $4\pi$，因為有一點沒有定義。把它找出來。
:::

（這個互動選的場比較簡單，所以第 2 點的兩個數字完全相等。一般的場要讓盒子縮小，兩者才會靠近。）

把抵消的想法寫成式子。第 $i$ 個小盒子的流出量約是 $\operatorname{div}\mathbf F(x_i,y_i,z_i)\,\Delta V_i$。全部相加，內部的面抵消，左邊剩外表面的通量，右邊變成三重積分。

:::theorem 15.12（散度定理 The Divergence Theorem）
設 $Q$ 是由封閉曲面 $S$ 圍成的立體，$S$ 用**朝外**的單位法向量 $\mathbf N$ 定向。若 $\mathbf F$ 的分量函數在 $Q$ 中有連續的一階偏導數，則
$$\iint_S\mathbf F\cdot\mathbf N\,dS=\iiint_Q\operatorname{div}\mathbf F\,dV$$
:::

條件少了會怎樣：

- **$S$ 要封閉。** 只有碗沒有蓋子，水可以從開口跑掉，裡面的源頭就不等於穿過碗的量。
- **$\mathbf N$ 要朝外。** 朝內就差一個負號。
- **$\mathbf F$ 在整個 $Q$ 裡面都要有連續偏導數。** 只在表面上沒問題還不夠。平方反比場在原點爆掉，只要 $Q$ 含有原點就不能直接用。

:::supp 為什麼成立：只看 $P$ 那一項
設 $Q$ 夾在兩個曲面之間，上面是 $z=g_2(x,y)$，下面是 $z=g_1(x,y)$，投影是 $R$。先對 $z$ 積分：
$$\begin{aligned}&\iiint_Q\frac{\partial P}{\partial z}\,dV\\&=\iint_R\left[P(x,y,g_2)-P(x,y,g_1)\right]dA\end{aligned}$$
再看 $\iint_SP\,\mathbf k\cdot\mathbf N\,dS$。上曲面朝上，$\mathbf N\,dS$ 的 $\mathbf k$ 分量是 $dA$，得 $\iint_RP(x,y,g_2)\,dA$。下曲面朝外就是朝下，$\mathbf k$ 分量是 $-dA$，得 $-\iint_RP(x,y,g_1)\,dA$。側面如果是鉛直的，$\mathbf k\cdot\mathbf N=0$，沒有貢獻。兩邊相同。

$M$ 和 $N$ 兩項換方向投影，做法一樣。三項相加就是散度定理。立體不是這麼單純時，切成幾塊單純的再相加，切面互相抵消。
:::

:::strategy 用散度定理
1. 確認 $S$ 封閉、朝外，而且 $\mathbf F$ 在裡面處處有定義。
2. 算 $\operatorname{div}\mathbf F$，它通常比 $\mathbf F$ 簡單。
3. 看 $Q$ 的形狀選座標，做三重積分。散度是常數 $c$ 時，答案就是 $c$ 乘上體積。
4. 不要把曲面的方程式代進散度。三重積分走的是**裡面**的點，不只在表面。
:::

:::example ch15/15.7/1 四面體：四個面一次解決
設 $Q$ 是座標平面和平面 $2x+2y+z=6$ 圍成的立體，$\mathbf F=x\,\mathbf i+y^2\,\mathbf j+z\,\mathbf k$。求 $\displaystyle\iint_S\mathbf F\cdot\mathbf N\,dS$，$S$ 是 $Q$ 的表面。

== 步驟
- $S$ 由四個三角形組成，是封閉曲面 :: 三個座標平面加一個斜面。直接算要做四次曲面積分。
- $\operatorname{div}\mathbf F=1+2y+1=2+2y$ :: $\frac{\partial x}{\partial x}+\frac{\partial y^2}{\partial y}+\frac{\partial z}{\partial z}$。分量都是多項式，處處可微，條件符合。
- $\iint_S\mathbf F\cdot\mathbf N\,dS=\iiint_Q(2+2y)\,dV$ :: 散度定理。
- $0\le z\le6-2x-2y$ :: 內層：從 $xy$ 平面往上走到斜面。
- $0\le x\le3-y,\quad0\le y\le3$ :: 投影：斜面和 $z=0$ 交於 $x+y=3$。被積函數只含 $y$，把 $y$ 留到最外層。
- $\int_0^{6-2x-2y}(2+2y)\,dz=(2+2y)(6-2x-2y)$ :: $2+2y$ 和 $z$ 無關，乘上長度。
- $\int_0^{3-y}(6-2y-2x)\,dx=\left[(6-2y)x-x^2\right]_0^{3-y}$ :: 對 $x$ 積分，$(2+2y)$ 先放在外面。
- $=2(3-y)^2-(3-y)^2=(3-y)^2$ :: $6-2y=2(3-y)$。
- $\int_0^3(2+2y)(3-y)^2\,dy=\int_0^3(8-2w)w^2\,dw$ :: 令 $w=3-y$，$2+2y=2+2(3-w)=8-2w$。上下限對調和 $dy=-dw$ 的負號抵消。
- $=\left[\frac83w^3-\frac12w^4\right]_0^3=72-\frac{81}2$ :: $\frac83\cdot27=72$，$\frac12\cdot81=\frac{81}2$。
- $=\frac{63}2=31.5$ :: 通量是正的，淨流出。

== 圖形
四面體的四個頂點是 $(0,0,0)$、$(3,0,0)$、$(0,3,0)$、$(0,0,6)$。三個面貼著座標平面，朝外的法向量分別是 $-\mathbf j$（$xz$ 平面）、$-\mathbf i$（$yz$ 平面）、$-\mathbf k$（$xy$ 平面）。第四個面是斜面，朝外就是朝上。

== 驗算與錯法
**直接算四個面。**

- $xz$ 平面，$y=0$：$\mathbf F\cdot(-\mathbf j)=-y^2=0$。通量 $0$。
- $yz$ 平面，$x=0$：$\mathbf F\cdot(-\mathbf i)=-x=0$。通量 $0$。
- $xy$ 平面，$z=0$：$\mathbf F\cdot(-\mathbf k)=-z=0$。通量 $0$。
- 斜面 $z=6-2x-2y$：$\mathbf F\cdot\langle2,2,1\rangle=2x+2y^2+z$。$-g_x=2$、$-g_y=2$，朝上。
- $=2x+2y^2+6-2x-2y=2y^2-2y+6$。$z$ 換成斜面的高度，$2x$ 抵消。
- $\int_0^3(2y^2-2y+6)(3-y)\,dy$。每個 $y$ 對應的 $x$ 從 $0$ 到 $3-y$，被積函數沒有 $x$。
- $=\int_0^3(-2y^3+8y^2-12y+18)\,dy=-\frac{81}2+72-54+54$。乘開後逐項積分。
- $=\frac{63}2$。和散度定理的答案相同。

**常見錯法一。** 只算斜面就說「其他三面沒有流量」。這題剛好是 $0$，換一個 $\mathbf F$ 就不一定，要逐面檢查。

**常見錯法二。** 把 $z=6-2x-2y$ 代進散度。散度要在整個立體裡積分，不是在斜面上。
:::

:::example ch15/15.7/2 兩邊都算一次
設 $Q$ 是拋物面 $z=4-x^2-y^2$ 和 $xy$ 平面之間的立體。對 $\mathbf F(x,y,z)=2z\,\mathbf i+x\,\mathbf j+y^2\,\mathbf k$ 驗證散度定理。

== 步驟
**三重積分這一邊**

- $\operatorname{div}\mathbf F=\frac{\partial(2z)}{\partial x}+\frac{\partial x}{\partial y}+\frac{\partial(y^2)}{\partial z}=0$ :: 每個分量都不含「自己的」變數，三項都是 $0$。
- $\iiint_Q\operatorname{div}\mathbf F\,dV=0$ :: 被積函數是 $0$。所以要驗證的是：曲面這邊加起來也是 $0$。

**底面 $S_1$：$z=0$，$x^2+y^2\le4$**

- $\mathbf N_1=-\mathbf k$ :: 立體在上面，朝外就是朝下。
- $\mathbf F\cdot\mathbf N_1=-y^2,\quad dS=dA$ :: 水平面，倍率是 $1$。
- $\iint_{S_1}\mathbf F\cdot\mathbf N_1\,dS=-\int_0^{2\pi}\int_0^2r^2\sin^2\theta\;r\,dr\,d\theta$ :: 換極座標，$y=r\sin\theta$。
- $=-\left(\int_0^2r^3\,dr\right)\left(\int_0^{2\pi}\sin^2\theta\,d\theta\right)=-4\cdot\pi$ :: $r$、$\theta$ 可以分開積分。$\frac{2^4}4=4$，$\int_0^{2\pi}\sin^2\theta\,d\theta=\pi$。
- $=-4\pi$ :: 底面的通量。

**拋物面 $S_2$：$g=4-x^2-y^2$，朝上**

- $\mathbf N_2\,dS=\langle2x,2y,1\rangle\,dA$ :: $-g_x=2x$、$-g_y=2y$。朝上就是朝外。
- $\mathbf F\cdot\langle2x,2y,1\rangle=4xz+2xy+y^2$ :: 逐項相乘：$2z\cdot2x+x\cdot2y+y^2\cdot1$。
- $=4x(4-x^2-y^2)+2xy+y^2$ :: $z$ 換成曲面的高度。
- $\iint_R4x(4-x^2-y^2)\,dA=0$ :: $R$ 是圓盤，被積函數把 $x$ 換成 $-x$ 會變號，左右抵消。
- $\iint_R2xy\,dA=0$ :: 同樣的道理。
- $\iint_Ry^2\,dA=4\pi$ :: 剛才底面算過。
- $\iint_{S_2}\mathbf F\cdot\mathbf N_2\,dS=4\pi$ :: 三項相加。

**合起來**

- $-4\pi+4\pi=0$ :: 兩邊都是 $0$，驗證完成。

== 圖形
散度是 $0$，表示裡面沒有源頭也沒有排水孔。$\mathbf F$ 的 $\mathbf k$ 分量 $y^2\ge0$，水從底面往上流進來 $4\pi$，再從拋物面流出去 $4\pi$。底面的通量是負的，因為 $\mathbf N_1$ 朝下，而水往上走。

== 不用對稱性，老實積分
把 $x=r\cos\theta$、$y=r\sin\theta$ 代進去：
$$\begin{aligned}&\int_0^{2\pi}\int_0^2\big[4r\cos\theta(4-r^2)+2r^2\sin\theta\cos\theta\\&\qquad+r^2\sin^2\theta\big]\,r\,dr\,d\theta\end{aligned}$$
$\int_0^{2\pi}\cos\theta\,d\theta=0$，$\int_0^{2\pi}\sin\theta\cos\theta\,d\theta=0$，只剩第三項 $4\cdot\pi=4\pi$。

== 驗算與錯法
**抽一點檢查方向。** 拋物面頂點 $(0,0,4)$ 的 $\langle2x,2y,1\rangle=\langle0,0,1\rangle$ 朝上，離開立體，是朝外。

**常見錯法一。** 底面用 $\mathbf N_1=\mathbf k$，得到 $+4\pi$，總和變成 $8\pi$。封閉曲面每一片都要朝外，底面朝下。

**常見錯法二。** 只算拋物面，忘了底面，然後說定理不成立。拋物面自己不封閉。
:::

### 曲面沒有底：先補，再扣

例題 2 有一個很實用的副產品。假設題目只要**拋物面** $S_2$ 的通量，它不封閉，不能直接用散度定理。做法是把底面 $S_1$ 補上：
$$\underbrace{\iint_{S_2}+\iint_{S_1}}_{\text{封閉，朝外}}=\iiint_Q\operatorname{div}\mathbf F\,dV$$
$$\iint_{S_2}\mathbf F\cdot\mathbf N\,dS=\iiint_Q\operatorname{div}\mathbf F\,dV-\iint_{S_1}\mathbf F\cdot\mathbf N_1\,dS$$
代數字：$0-(-4\pi)=4\pi$。只要算一個平的圓盤，不必碰拋物面。

再看一個散度不是 $0$ 的小例子。$\mathbf F=\langle x,y,1\rangle$ 穿過上半單位球面，朝上：

| 步驟 | 算式 | 值 |
|---|---|---|
| 補上圓盤後的總通量 | $\operatorname{div}\mathbf F\cdot$ 體積 $=2\cdot\frac{2\pi}3$ | $\frac{4\pi}3$ |
| 圓盤，$\mathbf N=-\mathbf k$ | $-1\cdot\pi$ | $-\pi$ |
| 半球面 | $\frac{4\pi}3-(-\pi)$ | $\frac{7\pi}3$ |

:::strategy 補面的三個注意事項
1. 補的面要簡單，通常是水平的圓盤。
2. 補的面也要**朝外**。補在下面朝下，補在上面朝上。
3. 最後要**扣掉**補上去的那一片。扣掉負的，等於加上去。
:::

:::example ch15/15.7/4 球面的向外通量
設 $Q$ 是球面 $x^2+y^2+z^2=4$ 圍成的區域。求向量場 $\mathbf F(x,y,z)=2x^3\,\mathbf i+2y^3\,\mathbf j+2z^3\,\mathbf k$ 穿過球面的向外通量。

== 步驟
- $\operatorname{div}\mathbf F=6x^2+6y^2+6z^2$ :: $\frac{\partial}{\partial x}2x^3=6x^2$，另外兩個同理。
- $\iint_S\mathbf F\cdot\mathbf N\,dS=\iiint_Q6(x^2+y^2+z^2)\,dV$ :: 球面封閉、朝外，$\mathbf F$ 是多項式，可以用散度定理。
- $x^2+y^2+z^2=\rho^2$ :: 區域是球，被積函數又是到原點的距離平方，用球座標。
- $dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ :: 球座標的體積元素。
- $0\le\rho\le2,\quad0\le\phi\le\pi,\quad0\le\theta\le2\pi$ :: 整個球，半徑 $2$。
- $=\int_0^{2\pi}\int_0^\pi\int_0^26\rho^4\sin\phi\,d\rho\,d\phi\,d\theta$ :: $6\rho^2\cdot\rho^2=6\rho^4$。
- $\int_0^26\rho^4\,d\rho=\frac65\cdot32=\frac{192}5$ :: $2^5=32$。
- $\int_0^\pi\sin\phi\,d\phi=2,\quad\int_0^{2\pi}d\theta=2\pi$ :: 上下限都是常數，三個積分可以分開做再相乘。
- $\frac{192}5\cdot2\cdot2\pi=\frac{768\pi}5\approx482.5$ :: 向外通量。

== 直接算會怎樣
$\mathbf N=\frac12\langle x,y,z\rangle$，所以 $\mathbf F\cdot\mathbf N=x^4+y^4+z^4$，在球面上不是常數。要算
$$\iint_S(x^4+y^4+z^4)\,dS=3\iint_Sz^4\,dS$$
等號用到球面的對稱性，三個字母的積分一樣大。球面上 $z=2\cos\phi$、$dS=4\sin\phi\,d\phi\,d\theta$：
$$\begin{aligned}3\iint_Sz^4\,dS&=3\int_0^{2\pi}\int_0^\pi16\cos^4\phi\cdot4\sin\phi\,d\phi\,d\theta\\&=3\cdot2\pi\cdot64\cdot\frac25=\frac{768\pi}5\end{aligned}$$
其中 $\int_0^\pi\cos^4\phi\sin\phi\,d\phi=\left[-\frac{\cos^5\phi}5\right]_0^\pi=\frac25$。兩種方法相同。

== 驗算與錯法
**範圍檢查。** 散度在球心是 $0$，在表面是 $24$。用最大值估計，通量不會超過 $24\cdot\frac{32\pi}3=256\pi$。$\frac{768}5=153.6$，落在 $0$ 和 $256$ 之間。

**常見錯法一。** 把 $x^2+y^2+z^2=4$ 代進散度，得到 $24\times$ 體積 $=256\pi$。球**裡面**的點不滿足 $x^2+y^2+z^2=4$，只有表面才滿足。

**常見錯法二。** $dV$ 漏掉 $\rho^2$，變成 $\int_0^26\rho^2\,d\rho$，答案是 $64\pi$。
:::

### 兩層曲面，和有奇異點的場

立體中間可以是空的。$Q$ 夾在內層 $S_1$ 和外層 $S_2$ 之間，它的邊界是兩層合起來。朝外的意思是**離開 $Q$**：在外層往外指，在內層往空洞裡指。

令 $\mathbf N_1$、$\mathbf N_2$ 都是背離中心的單位法向量，那麼內層要用 $-\mathbf N_1$：
$$\begin{aligned}&\iiint_Q\operatorname{div}\mathbf F\,dV\\&=-\iint_{S_1}\mathbf F\cdot\mathbf N_1\,dS+\iint_{S_2}\mathbf F\cdot\mathbf N_2\,dS\end{aligned}$$

這可以回答 15.6 節留下的問題。平方反比場在原點以外散度處處是 $0$。任取一個包住原點的封閉曲面 $S_2$，在裡面放一個很小的球面 $S_1$，兩者之間沒有奇異點，左邊是 $0$，所以
$$\iint_{S_2}\mathbf F\cdot\mathbf N_2\,dS=\iint_{S_1}\mathbf F\cdot\mathbf N_1\,dS=4\pi kq$$
不管 $S_2$ 是什麼形狀，通量都是 $4\pi kq$。原點不在裡面時，直接用散度定理，通量是 $0$。

:::proof 平方反比場在原點以外的散度是 $0$
令 $\rho=\sqrt{x^2+y^2+z^2}$，$\frac{\partial\rho}{\partial x}=\frac x\rho$。用除法法則：
$$\frac{\partial}{\partial x}\left(\frac x{\rho^3}\right)=\frac{\rho^3-x\cdot3\rho^2\cdot\frac x\rho}{\rho^6}=\frac1{\rho^3}-\frac{3x^2}{\rho^5}$$
$y$、$z$ 同理。三項相加：
$$\frac3{\rho^3}-\frac{3(x^2+y^2+z^2)}{\rho^5}=\frac3{\rho^3}-\frac3{\rho^3}=0$$
每一步都除以 $\rho$，所以只在原點以外成立。
:::

### 散度的意義：每單位體積流出多少

以 $(x_0,y_0,z_0)$ 為中心放一個半徑 $\alpha$ 的小球面 $S_\alpha$，體積是 $\Delta V_\alpha$。球很小時，散度在裡面幾乎不變，由散度定理
$$\text{穿過 }S_\alpha\text{ 的通量}\approx\operatorname{div}\mathbf F(x_0,y_0,z_0)\,\Delta V_\alpha$$
除以體積，再讓球縮小：
$$\operatorname{div}\mathbf F(x_0,y_0,z_0)=\lim_{\alpha\to0}\frac{\text{穿過 }S_\alpha\text{ 的通量}}{\Delta V_\alpha}$$

| 散度 | 名稱 | 流體的樣子 |
|---|---|---|
| $\operatorname{div}\mathbf F>0$ | 源（source） | 流出比流入多 |
| $\operatorname{div}\mathbf F<0$ | 匯（sink） | 流入比流出多 |
| $\operatorname{div}\mathbf F=0$ | 不可壓縮（incompressible） | 流入多少就流出多少 |

回到電池模組。令 $\mathbf q$ 是熱通量向量，溫度穩定時 $\operatorname{div}\mathbf q$ 就是每立方公尺的發熱功率。

:::warn 15.7 最容易出錯的地方
- 曲面沒有封閉就直接用。
- 補了底面，忘了扣掉；或補的面方向朝內。
- 把曲面方程式代進三重積分裡的散度。
- 沒檢查裡面有沒有 $\mathbf F$ 不能定義的點。
- 題目問的是純量積分 $\iint_Sf\,dS$，卻去找散度。
:::

:::quiz 15.7 計算
$\mathbf F=\langle3x,\ -y,\ 2z\rangle$，$S$ 是半徑 $1$ 的球面，朝外。通量是多少？
- [ ] $16\pi$ :: 把散度 $4$ 乘上球面積 $4\pi$。散度要乘**體積**。
- [x] $\frac{16\pi}3$ :: 對。散度 $3-1+2=4$ 是常數，乘體積 $\frac{4\pi}3$。
- [ ] $8\pi$ :: 散度算成 $3+1+2=6$，漏了 $-y$ 的負號。
- [ ] $\frac{4\pi}3$ :: 這是體積，還要乘散度 $4$。
:::

:::quiz 15.7 觀念
下面哪一個可以**直接**用散度定理，不必補面？
- [ ] 半球面 $z=\sqrt{1-x^2-y^2}$，朝上 :: 沒有底，不封閉。
- [ ] 圓柱側面 $x^2+y^2=1$，$0\le z\le2$，朝外 :: 上下都開著，要補兩個圓盤。
- [ ] 圓錐 $z=\sqrt{x^2+y^2}$，$0\le z\le1$，朝下 :: 上面是開的，要補一個蓋子。
- [x] 正方體 $0\le x,y,z\le1$ 的六個面，朝外 :: 對。六個面圍成完整的邊界。
:::

:::quiz 15.7 計算
$S$ 是上半球面 $x^2+y^2+z^2=4$、$z\ge0$，朝上。$\operatorname{div}\mathbf F=0$，而 $\mathbf F$ 穿過底面圓盤（$\mathbf N=-\mathbf k$）的通量是 $-6$。穿過 $S$ 的通量是？
- [ ] $-6$ :: 總和要是 $0$，兩片的通量互為相反數。
- [ ] $0$ :: 總和是 $0$，不是半球面自己是 $0$。
- [x] $6$ :: 對。$0-(-6)=6$。從底面進來多少，就從上面出去多少。
- [ ] $6+\frac{16\pi}3$ :: 多加了體積。散度是 $0$，三重積分就是 $0$。
:::

:::quiz 15.7 觀念
$\mathbf F=\frac{\mathbf r}{\lVert\mathbf r\rVert^3}$。$S$ 是包住原點的正方體表面，朝外。通量是多少？
- [x] $4\pi$ :: 對。中間挖掉一個小球，夾層裡散度是 $0$，所以和小球面的通量相同。
- [ ] $0$，因為散度是 $0$ :: 散度在原點沒有定義，原點在正方體裡面，定理不能直接用。
- [ ] 要看正方體多大 :: 平方反比場的通量和大小、形狀都無關。
- [ ] 算不出來，正方體不是球 :: 用夾層的方法就能換成球面。
:::

:::quiz 15.7 觀念
某點的 $\operatorname{div}\mathbf F=-2$，$\mathbf F$ 是流體速度。這代表什麼？
- [ ] 那裡的流體速度是 $-2$ :: 散度看的是速度的變化，不是速度本身。
- [ ] 流體在那裡順時針轉 :: 轉動看旋度。
- [x] 附近每單位體積，流入比流出多，每單位時間多 $2$ :: 對。負的散度是匯。
- [ ] 流體往下流 :: 散度是一個數，沒有方向。
:::

## 斯托克斯定理 {#s158 15.8}

:::why
發電機的線圈在磁場裡轉。法拉第定律說，繞線圈一圈的電動勢，等於穿過線圈的磁通量的變化率（加負號）。線圈是一條封閉曲線，磁通量卻要用一張**面**來算。這張面要選哪一張？線圈撐出來的平面可以，鼓起來的也可以，答案相同。

「繞邊界一圈的線積分」和「撐在邊界上的曲面積分」之間的橋，就是斯托克斯定理。
:::

:::video 15.8
:::

### 格林定理的另一個空間版本

15.4 節的第一種向量形式說：平面上，沿邊界的環流量等於裡面旋度的加總。
$$\int_C\mathbf F\cdot d\mathbf r=\iint_R(\operatorname{curl}\mathbf F)\cdot\mathbf k\,dA$$
現在讓平面區域鼓起來，變成空間中的曲面 $S$。邊界 $C$ 是空間曲線，固定的 $\mathbf k$ 換成曲面上每一點的 $\mathbf N$，$dA$ 換成 $dS$。

先把方向配好。

:::definition 邊界的正向（右手定則）
$S$ 用單位法向量 $\mathbf N$ 定向。右手大拇指指向 $\mathbf N$，其他四指彎曲的方向，就是邊界 $C$ 的**正向**。
:::

另一個等價的說法：頭朝 $\mathbf N$ 的方向，沿著 $C$ 走，曲面在你的**左手邊**。

| $\mathbf N$ | 從上往下看，$C$ 的方向 |
|---|---|
| 朝上 | 逆時針 |
| 朝下 | 順時針 |

:::predict 一個圓圈，可以撐一張平的膜，也可以把膜吹鼓。旋度穿過這兩張膜的通量會不會不同？
相同。兩張膜的邊界是同一個圓，環流量只有一個值。旋度的通量只由邊界決定。
:::

:::widget surface_int_stokes 邊界不動，曲面隨便鼓
紅色圓是邊界 $C$，箭頭是它的方向；黃色箭頭是 $\mathbf N$。曲面的綠色部分是 $(\operatorname{curl}\mathbf F)\cdot\mathbf N>0$，紅色部分是負的。

1. 用例題 2 的場，拉動高度 $h$。面積一直變，前兩格不動。
2. $h=0$ 時曲面變成平的圓盤，這就是格林定理。
3. 按「$\mathbf N$ 向下」。$C$ 的箭頭跟著反過來，前兩格一起變號。
4. 換成 $\langle-y,x,z\rangle$，再拉 $h$。第四格 $\mathbf F$ **自己**的通量會變，旋度的通量不會。
:::

:::theorem 15.13（斯托克斯定理 Stokes's Theorem）
設 $S$ 是有向曲面，單位法向量是 $\mathbf N$，邊界 $C$ 是分段平滑的簡單封閉曲線，取正向。若 $\mathbf F$ 的分量函數在包含 $S$ 和 $C$ 的一個開區域上有連續的一階偏導數，則
$$\int_C\mathbf F\cdot d\mathbf r=\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$$
:::

條件少了會怎樣：

- **方向要配對。** $\mathbf N$ 和 $C$ 只要有一個反了，答案就差一個負號。
- **$\mathbf F$ 在整張 $S$ 上都要有定義。** $\left\langle\frac{-y}{x^2+y^2},\frac x{x^2+y^2},0\right\rangle$ 在 $z$ 軸上沒有定義。繞 $z$ 軸一圈的積分是 $2\pi$，可是任何撐在這個圓上的可定向曲面都會被 $z$ 軸刺穿，不能用定理得出 $0$。
- **$S$ 要可定向。** 莫比烏斯帶沒有 $\mathbf N$ 可以選。

為什麼成立，直觀和格林定理相同。把曲面切成許多小塊，每一小塊的環流量約是 $(\operatorname{curl}\mathbf F)\cdot\mathbf N\,\Delta S$。相鄰兩塊共用的邊，走的方向相反，互相抵消，只剩最外圈的 $C$。

:::supp 證明 $S$ 是函數圖形 $z=g(x,y)$ 的情形
設 $g$ 有連續的二階偏導數，$S$ 朝上，$C$ 在 $xy$ 平面的投影是 $C_1$，圍住 $R$。沿曲面走時 $dz=g_x\,dx+g_y\,dy$，所以
$$\begin{aligned}&\int_CM\,dx+N\,dy+P\,dz\\&=\int_{C_1}(M+Pg_x)\,dx+(N+Pg_y)\,dy\end{aligned}$$
右邊是平面曲線，用格林定理。被積函數裡的 $z$ 是 $g(x,y)$，微分時要用連鎖律：
$$\begin{aligned}\frac{\partial}{\partial x}(N+Pg_y)&=N_x+N_zg_x\\&\quad+(P_x+P_zg_x)g_y+Pg_{yx}\end{aligned}$$
$$\begin{aligned}\frac{\partial}{\partial y}(M+Pg_x)&=M_y+M_zg_y\\&\quad+(P_y+P_zg_y)g_x+Pg_{xy}\end{aligned}$$
相減。$P_zg_xg_y$ 抵消，$g_{xy}=g_{yx}$ 也抵消，剩下
$$\begin{aligned}&-(P_y-N_z)\,g_x+(P_x-M_z)\,g_y\\&\quad+(N_x-M_y)\end{aligned}$$
這正是 $(\operatorname{curl}\mathbf F)\cdot\langle-g_x,-g_y,1\rangle$，也就是定理 15.11 裡旋度通量的被積函數。
:::

:::strategy 用斯托克斯定理
1. 求 $\int_C\mathbf F\cdot d\mathbf r$，$C$ 是空間中的封閉曲線：先算 $\operatorname{curl}\mathbf F$。它是 $\mathbf 0$，而且 $\mathbf F$ 在撐住 $C$ 的曲面上處處有定義，答案就是 $0$。
2. 選一張以 $C$ 為邊界、**最簡單**的曲面。$C$ 在一個平面上，就選那塊平面。
3. 用右手定則，由 $C$ 的方向決定 $\mathbf N$。
4. 照定理 15.11 算旋度的通量。
5. 反過來，求 $\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$ 而 $S$ 很複雜時，換成邊界的線積分，或換成邊界相同的平面。
:::

:::example ch15/15.8/1 三角形邊界：一張平面換三段線積分
設 $C$ 是平面 $2x+2y+z=6$ 在第一卦限的三角形邊界，方向如講義圖示：從 $(3,0,0)$ 到 $(0,3,0)$，到 $(0,0,6)$，再回到 $(3,0,0)$。求 $\displaystyle\int_C\mathbf F\cdot d\mathbf r$，$\mathbf F(x,y,z)=-y^2\,\mathbf i+z\,\mathbf j+x\,\mathbf k$。

== 步驟
- $S$ 取三角形平面 $z=g(x,y)=6-2x-2y$ :: $C$ 躺在這個平面上，平面是最簡單的選擇。
- $\mathbf N$ 朝上 :: 從上往下看，$(3,0)\to(0,3)\to(0,0)$ 是逆時針。右手定則給朝上。
- $\operatorname{curl}\mathbf F=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\\frac\partial{\partial x}&\frac\partial{\partial y}&\frac\partial{\partial z}\\-y^2&z&x\end{vmatrix}$ :: $M=-y^2$、$N=z$、$P=x$。

**三個分量**

- $\mathbf i$：$\frac{\partial x}{\partial y}-\frac{\partial z}{\partial z}=0-1=-1$ :: $P$ 對 $y$ 減 $N$ 對 $z$。
- $\mathbf j$：$-\left(\frac{\partial x}{\partial x}-\frac{\partial(-y^2)}{\partial z}\right)=-1$ :: 前面有負號，括號裡是 $1-0$。
- $\mathbf k$：$\frac{\partial z}{\partial x}-\frac{\partial(-y^2)}{\partial y}=2y$ :: $0-(-2y)$。

**通量**

- $\mathbf N\,dS=\langle2,2,1\rangle\,dA$ :: $-g_x=2$、$-g_y=2$，朝上。
- $\langle-1,-1,2y\rangle\cdot\langle2,2,1\rangle=2y-4$ :: 內積：$-2-2+2y$。
- $\int_C\mathbf F\cdot d\mathbf r=\int_0^3\int_0^{3-y}(2y-4)\,dx\,dy$ :: 斯托克斯定理加定理 15.11。投影 $R$ 是 $x+y\le3$ 的三角形。
- $=\int_0^3(2y-4)(3-y)\,dy$ :: 被積函數沒有 $x$，乘上長度 $3-y$。
- $=\int_0^3(-2y^2+10y-12)\,dy$ :: 乘開：$6y-2y^2-12+4y$。
- $=\left[-\frac23y^3+5y^2-12y\right]_0^3=-18+45-36$ :: 逐項積分，代 $y=3$。
- $=-9$ :: 負號表示沿 $C$ 走一圈，$\mathbf F$ 整體上是逆著走的。

== 圖形
$\operatorname{curl}\mathbf F\cdot\langle2,2,1\rangle=2y-4$，在 $y<2$ 的地方是負的，$y>2$ 才是正的。三角形大部分面積落在 $y<2$，所以總和是負的。

== 直接算三段，驗算
**$C_1$**：$(3,0,0)\to(0,3,0)$，$\mathbf r=\langle3-t,\,t,\,0\rangle$，$0\le t\le3$

- $\mathbf F=\langle-t^2,\,0,\,3-t\rangle,\quad\mathbf r'=\langle-1,1,0\rangle$。代 $x=3-t$、$y=t$、$z=0$。
- $\int_0^3t^2\,dt=9$。內積是 $t^2$。

**$C_2$**：$(0,3,0)\to(0,0,6)$，$\mathbf r=\langle0,\,3-t,\,2t\rangle$，$0\le t\le3$

- $\mathbf F=\langle-(3-t)^2,\,2t,\,0\rangle,\quad\mathbf r'=\langle0,-1,2\rangle$。代 $x=0$。
- $\int_0^3-2t\,dt=-9$。內積是 $-2t$。

**$C_3$**：$(0,0,6)\to(3,0,0)$，$\mathbf r=\langle t,\,0,\,6-2t\rangle$，$0\le t\le3$

- $\mathbf F=\langle0,\,6-2t,\,t\rangle,\quad\mathbf r'=\langle1,0,-2\rangle$。代 $y=0$。
- $\int_0^3-2t\,dt=-9$。內積是 $-2t$。

相加：$9-9-9=-9$，和斯托克斯定理相同。

== 常見錯法
**錯法一。** 旋度的 $\mathbf j$ 分量漏掉負號，寫成 $+1$。內積變成 $-2+2+2y=2y$，答案變成 $9$。

**錯法二。** 把 $\mathbf N\,dS$ 寫成 $\frac13\langle2,2,1\rangle\,dA$。單位法向量的 $\frac13$ 會和 $dS=3\,dA$ 抵消，不能只留一半。

**錯法三。** 用散度定理。三角形平面不封閉，而且題目問的是線積分。
:::

:::example ch15/15.8/2 兩邊都算一次
設 $S$ 是拋物面 $z=4-x^2-y^2$ 在 $xy$ 平面上方的部分，朝上。$C$ 是它在 $xy$ 平面上的邊界，逆時針。對 $\mathbf F(x,y,z)=2z\,\mathbf i+x\,\mathbf j+y^2\,\mathbf k$，把曲面積分和等價的線積分都算出來，驗證斯托克斯定理。

== 步驟
**曲面積分**

- $\operatorname{curl}\mathbf F=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\\frac\partial{\partial x}&\frac\partial{\partial y}&\frac\partial{\partial z}\\2z&x&y^2\end{vmatrix}$ :: $M=2z$、$N=x$、$P=y^2$。
- $=\langle2y-0,\ -(0-2),\ 1-0\rangle=\langle2y,2,1\rangle$ :: $\mathbf j$ 分量是 $-\left(\frac{\partial y^2}{\partial x}-\frac{\partial(2z)}{\partial z}\right)=2$。
- $\mathbf N\,dS=\langle2x,2y,1\rangle\,dA$ :: $g=4-x^2-y^2$，朝上取 $\langle-g_x,-g_y,1\rangle$。
- $(\operatorname{curl}\mathbf F)\cdot\langle2x,2y,1\rangle=4xy+4y+1$ :: 逐項相乘。
- $\iint_R4xy\,dA=0,\quad\iint_R4y\,dA=0$ :: $R$ 是圓盤 $x^2+y^2\le4$，把 $y$ 換成 $-y$ 會變號，上下抵消。
- $\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS=\iint_R1\,dA=4\pi$ :: 圓盤半徑 $2$，面積 $4\pi$。

**線積分**

- $\mathbf r(t)=\langle2\cos t,\,2\sin t,\,0\rangle,\ 0\le t\le2\pi$ :: 拋物面和 $z=0$ 交於半徑 $2$ 的圓。$\mathbf N$ 朝上，$C$ 逆時針，方向配對正確。
- $\mathbf F=\langle0,\,2\cos t,\,4\sin^2t\rangle$ :: 在 $C$ 上 $z=0$，所以第一個分量是 $0$。
- $\mathbf r'(t)=\langle-2\sin t,\,2\cos t,\,0\rangle$ :: 逐分量微分。
- $\mathbf F\cdot\mathbf r'=4\cos^2t$ :: 只有第二個分量有貢獻。
- $\int_0^{2\pi}4\cos^2t\,dt=4\cdot\pi=4\pi$ :: $\int_0^{2\pi}\cos^2t\,dt=\pi$。

兩邊都是 $4\pi$，驗證完成。

== 換一張曲面更快
$C$ 是平面上的圓，直接選平的圓盤當曲面，$\mathbf N=\mathbf k$、$dS=dA$：
$$(\operatorname{curl}\mathbf F)\cdot\mathbf k=1\ \Rightarrow\ \iint_{\text{圓盤}}1\,dA=4\pi$$
不必碰拋物面。這就是第 3 種算法，也是格林定理。

== 和 15.7 例題 2 的 $4\pi$ 是同一回事嗎
不是。15.7 例題 2 算的是 $\mathbf F$ 穿過拋物面的通量，被積函數是 $4xz+2xy+y^2$。這裡算的是 $\operatorname{curl}\mathbf F$ 的通量，被積函數是 $4xy+4y+1$。兩個不同的積分剛好都等於 $4\pi$。看到「驗證」兩個字，先分清楚題目要的是哪一個定理。

== 驗算與錯法
**換方向檢查。** 若 $\mathbf N$ 改成朝下，曲面積分是 $-4\pi$。$C$ 要改成順時針，線積分也變成 $-4\pi$。兩邊仍然相等。

**常見錯法一。** 曲面積分用 $\mathbf F$ 而不是 $\operatorname{curl}\mathbf F$。這題的答案剛好一樣，換一個場就錯了。

**常見錯法二。** 參數化 $C$ 時忘了 $z=0$，把 $2z$ 寫成 $2(4-x^2-y^2)$ 又沒有化簡。在 $C$ 上 $x^2+y^2=4$，它就是 $0$。
:::

### 三個馬上能用的結論

**1. 邊界相同，旋度的通量就相同。** $S_1$、$S_2$ 有同一條邊界 $C$，方向也一致，而且 $\mathbf F$ 在兩張面上都符合條件，那麼
$$\iint_{S_1}(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS=\iint_{S_2}(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$$
所以複雜的帽子可以換成平的圓盤。這個結論只適用於**旋度**的通量，一般的 $\mathbf F$ 不行。

**2. 封閉曲面的旋度通量是 $0$。** 球面沒有邊界，沒有 $C$ 可以繞。用散度定理看也一樣，因為 $\operatorname{div}(\operatorname{curl}\mathbf F)=0$（$\mathbf F$ 的二階偏導數連續時）。

**3. 平面的情形就是格林定理。** $S$ 是 $xy$ 平面上的區域 $R$，$\mathbf N=\mathbf k$、$dS=dA$、$dz=0$：
$$\begin{aligned}\int_CM\,dx+N\,dy&=\iint_R(\operatorname{curl}\mathbf F)\cdot\mathbf k\,dA\\&=\iint_R\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)dA\end{aligned}$$

### 旋度的意義：繞著 $\mathbf N$ 轉得多快

在點 $(x,y,z)$ 放一個半徑 $\alpha$ 的小圓盤 $S_\alpha$，法向量是 $\mathbf N$，邊界是 $C_\alpha$。在圓周上，$\mathbf F$ 可以分成切線方向的 $\mathbf F\cdot\mathbf T$ 和法線方向的分量。$\mathbf F$ 越貼著圓周走，$\mathbf F\cdot\mathbf T$ 越大，所以
$$\int_{C_\alpha}\mathbf F\cdot\mathbf T\,ds$$
量的是流體繞著 $C_\alpha$ 打轉的程度，叫做**環流量**（circulation）。

圓盤很小，$(\operatorname{curl}\mathbf F)\cdot\mathbf N$ 在上面幾乎不變。由斯托克斯定理
$$\int_{C_\alpha}\mathbf F\cdot\mathbf T\,ds\approx(\operatorname{curl}\mathbf F)\cdot\mathbf N\;(\pi\alpha^2)$$
除以面積，讓 $\alpha\to0$：
$$(\operatorname{curl}\mathbf F)\cdot\mathbf N=\lim_{\alpha\to0}\frac1{\pi\alpha^2}\int_{C_\alpha}\mathbf F\cdot\mathbf T\,ds$$

所以 $(\operatorname{curl}\mathbf F)\cdot\mathbf N$ 是**每單位面積的環流量**，也就是繞著 $\mathbf N$ 這根軸旋轉的程度。小水車的軸和 $\operatorname{curl}\mathbf F$ 同方向時轉得最快；軸和它垂直時不轉。斯托克斯定理把整張曲面上的旋轉加總，得到邊界的環流量。

:::warn 15.8 最容易出錯的地方
- $C$ 的方向和 $\mathbf N$ 沒有配對。
- 把 $\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$ 寫成 $\iint_S\mathbf F\cdot\mathbf N\,dS$。
- 旋度的 $\mathbf j$ 分量漏掉負號。
- 以為換曲面時，任何 $\mathbf F$ 的通量都不變。
- $C$ 不封閉就使用定理。
:::

:::quiz 15.8 觀念
$S$ 是下半球面 $z=-\sqrt{1-x^2-y^2}$，$\mathbf N$ 朝外（朝下）。從上往下看，邊界 $C$ 的正向是？
- [ ] 逆時針 :: 這是 $\mathbf N$ 朝上的情形。
- [x] 順時針 :: 對。右手大拇指朝下，四指從上面看是順時針。
- [ ] 都可以 :: 定理要求 $C$ 和 $\mathbf N$ 配對，反了就差負號。
- [ ] 下半球面沒有邊界 :: 有，就是 $xy$ 平面上的單位圓。整個球面才沒有邊界。
:::

:::quiz 15.8 計算
$\operatorname{curl}\mathbf F=\langle0,0,3\rangle$。$C$ 是平面 $z=5$ 上半徑 $2$ 的圓，從上往下看是逆時針。$\displaystyle\int_C\mathbf F\cdot d\mathbf r$ 是多少？
- [x] $12\pi$ :: 對。選平的圓盤，$\mathbf N=\mathbf k$，$3\times4\pi$。
- [ ] $6\pi$ :: 用成 $3\times2\pi$。要乘的是圓盤面積 $4\pi$，不是角度。
- [ ] $60\pi$ :: 圓所在的高度 $5$ 不影響這個旋度的通量。
- [ ] $0$ :: 旋度不是零向量，環流量不會自動是 $0$。
:::

:::quiz 15.8 觀念
$S_1$ 是上半單位球面，$S_2$ 是單位圓盤，兩者都朝上，邊界相同。$\mathbf F$ 處處有連續偏導數。哪一個**一定**成立？
- [ ] $\mathbf F$ 穿過兩張面的通量相等 :: 只有 $\operatorname{div}\mathbf F$ 在中間的立體上積分為 $0$ 時才成立。$\mathbf F=\langle0,0,z\rangle$ 就不相等。
- [ ] 兩張面的面積相等 :: 面積分別是 $2\pi$ 和 $\pi$。
- [x] $\operatorname{curl}\mathbf F$ 穿過兩張面的通量相等 :: 對。兩邊都等於同一個 $\int_C\mathbf F\cdot d\mathbf r$。
:::

:::quiz 15.8 計算
$\mathbf F=\langle z,x,y\rangle$ 的旋度是 $\langle1,1,1\rangle$。$C$ 是 $(1,0,0)\to(0,1,0)\to(0,0,1)\to(1,0,0)$ 的三角形。$\displaystyle\int_C\mathbf F\cdot d\mathbf r$ 是多少？
- [ ] $\frac{\sqrt3}2$ :: 這是三角形的面積。還要乘 $(\operatorname{curl}\mathbf F)\cdot\mathbf N=\sqrt3$。
- [ ] $\frac12$ :: 這是投影 $R$ 的面積。被積函數是 $\langle1,1,1\rangle\cdot\langle1,1,1\rangle=3$。
- [ ] $3$ :: 被積函數 $3$ 對了，還要乘投影面積 $\frac12$。
- [x] $\frac32$ :: 對。平面 $z=1-x-y$ 朝上，$\iint_R3\,dA=3\cdot\frac12$。
:::

:::quiz 15.8 觀念
$S$ 是整個球面，朝外。$\displaystyle\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$ 是多少？（$\mathbf F$ 處處有連續的二階偏導數。）
- [ ] 要看 $\mathbf F$ :: 不管哪個 $\mathbf F$，結果都一樣。
- [ ] $4\pi$ :: 這是平方反比場 $\frac{\mathbf r}{\lVert\mathbf r\rVert^3}$ 自己的通量，它不是這裡的旋度場。
- [x] $0$ :: 對。沿赤道切成兩半，兩半的邊界方向相反，線積分抵消。
- [ ] 球的體積乘 $3$ :: 那是 $\langle x,y,z\rangle$ 的通量。旋度的散度是 $0$。
:::

## 要用哪個定理 {#choose}

### 全部是同一句話

微積分基本定理是 $\int_a^bf'(x)\,dx=f(b)-f(a)$：**裡面**的導數加總，等於**邊界**上的值。第 15 章的每個定理都是它的延伸。

| 定理 | 裡面（有微分） | 邊界（沒有微分） |
|---|---|---|
| 微積分基本定理 | $\displaystyle\int_a^bf'(x)\,dx$ | $f(b)-f(a)$ |
| 線積分基本定理 | $\displaystyle\int_C\nabla f\cdot d\mathbf r$ | $f(\text{終點})-f(\text{起點})$ |
| 格林定理 | $\displaystyle\iint_R\left(\frac{\partial N}{\partial x}-\frac{\partial M}{\partial y}\right)dA$ | $\displaystyle\int_CM\,dx+N\,dy$ |
| 斯托克斯定理 | $\displaystyle\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$ | $\displaystyle\int_C\mathbf F\cdot d\mathbf r$ |
| 散度定理 | $\displaystyle\iiint_Q\operatorname{div}\mathbf F\,dV$ | $\displaystyle\iint_S\mathbf F\cdot\mathbf N\,dS$ |

:::strategy 線積分 $\int_C\mathbf F\cdot d\mathbf r$
1. $\operatorname{curl}\mathbf F=\mathbf 0$，區域又沒有洞：找位勢函數，終點減起點。封閉就是 $0$。
2. $C$ 封閉、在平面上：格林定理。
3. $C$ 封閉、在空間中：斯托克斯定理，選最簡單的曲面。
4. $C$ 差一段就封閉：補上那一段，用定理，再扣掉。
5. 都不行：寫參數式直接算。
:::

:::strategy 曲面積分
1. 是 $\iint_Sf\,dS$ 嗎？沒有定理可用，寫參數式，乘 $\lVert\mathbf r_u\times\mathbf r_v\rVert$。
2. 是 $\iint_S\mathbf F\cdot\mathbf N\,dS$，$S$ 封閉、朝外，場在整個立體上有連續的一階偏導數（沒有奇異點）：散度定理。
3. $S$ 差一片就封閉：補上那一片，用散度定理，再扣掉。
4. 被積的是 $\operatorname{curl}\mathbf F$：斯托克斯定理，換成線積分或換一張平的面。
5. $\mathbf F\cdot\mathbf N$ 是常數：乘上面積。
6. 都不行：用 $\langle-g_x,-g_y,1\rangle\,dA$ 或 $(\mathbf r_u\times\mathbf r_v)\,dA$ 直接算。
:::

:::widget surface_int_choose 選工具練習台
十個題目，只選方法，不用算完。選完看說明，再試試其他選項，看它們為什麼不適合。

有些題目不只一種做法。這裡標的是最省力的那一種。
:::

:::quiz 綜合
$S$ 是圓錐 $z=\sqrt{x^2+y^2}$、$0\le z\le2$ 的側面，朝下（朝外）。想用散度定理求 $\mathbf F$ 的通量，要補哪一片、朝哪個方向？
- [ ] $z=0$ 的圓盤，朝下 :: $z=0$ 那裡只有頂點一個點，開口在上面。
- [ ] $z=2$ 的圓盤，朝下 :: 位置對，方向錯。立體在圓盤下面，朝外是朝上。
- [ ] 不用補 :: 圓錐上面是開的。
- [x] $z=2$ 的圓盤，朝上 :: 對。補上蓋子，朝離開立體的方向。
:::

:::quiz 綜合
下列哪一個式子**沒有意義**？
- [ ] $\operatorname{div}(\operatorname{curl}\mathbf F)$ :: 旋度是向量場，可以取散度，結果是 $0$。
- [x] $\operatorname{curl}(\operatorname{div}\mathbf F)$ :: 對。散度是純量，不能取旋度。
- [ ] $\displaystyle\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$ :: 向量場的通量，正是斯托克斯定理的一邊。
- [ ] $\displaystyle\iint_S(\operatorname{div}\mathbf F)\,dS$ :: 散度是純量函數，可以做純量的曲面積分，只是不出現在散度定理裡。
:::

:::quiz 綜合
$\mathbf F=\langle x,y,z\rangle$，$S$ 是半徑 $1$、高 $2$ 的圓柱**側面**（$0\le z\le2$），朝外。通量是多少？
- [x] $4\pi$ :: 對。側面上 $\mathbf F\cdot\mathbf N=x^2+y^2=1$，乘側面積 $4\pi$。散度定理驗算：$3\cdot2\pi=6\pi$，扣掉上蓋 $2\pi$ 和底面 $0$。
- [ ] $6\pi$ :: 這是整個封閉圓柱的通量，還要扣掉上蓋的 $2\pi$。
- [ ] $0$ :: 在側面上 $\mathbf F$ 處處朝外，不會抵消。
- [ ] $8\pi$ :: 扣上蓋時符號反了，變成加。
:::

## 考古題練習 {#exams}

想檢查自己會不會，把下面這些講義例題蓋住答案重做一次，每一類至少一題。

| 要會的事 | 回去做 |
|---|---|
| 認曲面、寫參數式 | 15.5 例題 1、3 |
| 法向量與切平面 | 15.5 例題 5 |
| 參數曲面的面積 | 15.5 例題 6 |
| 純量曲面積分 $\iint_Sf\,dS$ | 15.6 例題 2、4 |
| 直接算通量 | 15.6 例題 6 |
| 散度定理 | 15.7 例題 1、4 |
| 補面再扣掉 | 15.7 例題 2，只求拋物面那一片 |
| 斯托克斯定理 | 15.8 例題 1、2 |

## 建議習題 {#homework}

老師公布的建議習題清單只到第 14 章，第 15 章沒有指定題號。想多練習，請翻 Larson《Calculus》15.5 到 15.8 各節後面的習題，先挑和講義例題同類型的做。

## 速查表 {#cheat}

| 題目問什麼 | 做法 | 別忘了 |
|---|---|---|
| 切平面 | 法向量 $\mathbf r_u\times\mathbf r_v$ | 先代入 $u_0$、$v_0$ |
| 曲面面積 | $\displaystyle\iint_D\lVert\mathbf r_u\times\mathbf r_v\rVert\,dA$ | 每一點只蓋一次 |
| 純量曲面積分 | $\displaystyle\iint_Df(\mathbf r)\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,dA$ | 和方向無關 |
| 圖形的通量，朝上 | $\displaystyle\iint_R\mathbf F\cdot\langle-g_x,-g_y,1\rangle\,dA$ | 沒有根號 |
| 圖形的通量，朝下 | $\displaystyle\iint_R\mathbf F\cdot\langle g_x,g_y,-1\rangle\,dA$ | $z$ 換成 $g(x,y)$ |
| 參數曲面的通量 | $\displaystyle\pm\iint_D\mathbf F\cdot(\mathbf r_u\times\mathbf r_v)\,dA$ | 代點檢查方向 |
| 封閉曲面的通量 | $\displaystyle\iiint_Q\operatorname{div}\mathbf F\,dV$ | 朝外；整個立體上一階偏導數連續 |
| 少一片的曲面 | 補上，散度定理，扣掉 | 補的面也朝外 |
| 空間封閉曲線 | $\displaystyle\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$ | 右手定則 |
| 包住原點的 $\frac{\mathbf r}{\lVert\mathbf r\rVert^3}$ | 通量 $4\pi$ | 不包住就是 $0$ |

| 曲面 | 參數式 | $dS$ |
|---|---|---|
| 圖形 $z=g(x,y)$ | $\langle x,y,g\rangle$ | $\sqrt{1+g_x^2+g_y^2}\,dA$ |
| 圓柱，半徑 $a$ | $\langle a\cos u,a\sin u,v\rangle$ | $a\,du\,dv$ |
| 球面，半徑 $a$ | $a\langle\sin u\cos v,\sin u\sin v,\cos u\rangle$ | $a^2\sin u\,du\,dv$ |
| 圓錐 $z=\sqrt{x^2+y^2}$ | $\langle u\cos v,u\sin v,u\rangle$ | $\sqrt2\,u\,du\,dv$ |

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。

:::cards
- 參數曲面 parametric surface :: 用兩個參數 $u$、$v$ 描出的曲面 $\mathbf r(u,v)$
- $\mathbf r_u$ 是什麼？ :: $v$ 固定時那條格線的切向量
- $\mathbf r_u\times\mathbf r_v$ :: 曲面的法向量，長度是面積放大倍率
- 平滑曲面 smooth surface :: 一階偏導數連續，而且處處 $\mathbf r_u\times\mathbf r_v\ne\mathbf 0$
- $dS$ 和 $dA$ :: $dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,dA$，彎的對平的
- 圖形 $z=g(x,y)$ 的 $dS$ :: $\sqrt{1+g_x^2+g_y^2}\,dA$
- 球面的 $dS$ :: $a^2\sin\phi\,d\phi\,d\theta$
- 純量曲面積分 :: $\iint_Sf\,dS$，算質量或面積，不管哪一側
- 可定向 orientable :: 能選出連續的單位法向量 $\mathbf N$
- 莫比烏斯帶 :: 只有一側，不能定向，不能談通量
- 通量 flux :: $\iint_S\mathbf F\cdot\mathbf N\,dS$，換一側就變號
- $\mathbf N\,dS$ 朝上 :: $\langle-g_x,-g_y,1\rangle\,dA$，根號已抵消
- 封閉曲面的 $\mathbf N$ :: 習慣朝外，正的通量是淨流出
- 散度定理 Divergence Theorem :: $\iint_S\mathbf F\cdot\mathbf N\,dS=\iiint_Q\operatorname{div}\mathbf F\,dV$
- 散度定理的條件 :: 曲面封閉、朝外；場在整個立體上有連續的一階偏導數
- 曲面沒有底怎麼辦？ :: 補一片朝外的面，算完再扣掉
- 高斯定律 Gauss's Law :: 包住電荷 $q$ 的通量都是 $4\pi kq$
- 斯托克斯定理 Stokes's Theorem :: $\int_C\mathbf F\cdot d\mathbf r=\iint_S(\operatorname{curl}\mathbf F)\cdot\mathbf N\,dS$
- $C$ 和 $\mathbf N$ 怎麼配對？ :: 右手拇指指 $\mathbf N$，四指是 $C$ 的方向
- 邊界相同、曲面不同 :: 旋度的通量相同
- 封閉曲面的旋度通量 :: $0$，因為沒有邊界
- 平面上的斯托克斯 :: 就是格林定理
:::
