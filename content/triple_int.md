# 曲面面積、三重積分與變數變換

**這一頁讀完，你要能做到**

- 用 $\sqrt{1+f_x^2+f_y^2}$ 把底面積換成曲面面積，並說出這個倍率從哪裡來。
- 看著立體寫出三重積分的上下限：先找內層線段，再找投影，最後寫外層。
- 判斷一題該用直角、柱座標還是球座標，不漏掉 $r$ 或 $\rho^2\sin\phi$。
- 說出質心與轉動慣量的積分在算什麼。
- 換變數時算出 Jacobian、取絕對值，並把區域變成矩形。

**怎麼讀。** 每題先按「遮住，自己先算」，在紙上寫一步，再按「下一步」對答案。右欄寫的是這一步的理由。

**先檢查先備知識。** 下面五題卡住的話，先補起來再往下讀。

:::qa 1. $\displaystyle\int_0^1\int_0^{x}2\,dy\,dx$ 是多少？內層的上限為什麼可以有 $x$？
內層得 $2x$，再積分得 $1$。內層對 $y$ 積分時 $x$ 當常數，所以上下限可以是 $x$ 的函數。最外層的上下限必須是數字。不熟的話回去讀 14.1。
:::
:::qa 2. 用極座標寫 $\displaystyle\iint_R f\,dA$ 時，$dA$ 換成什麼？
$dA=r\,dr\,d\theta$，不是 $dr\,d\theta$。這是 14.3 的核心，柱座標會直接沿用。
:::
:::qa 3. $\mathbf u=\langle a,0,p\rangle$、$\mathbf v=\langle0,b,q\rangle$ 張出的平行四邊形面積怎麼算？
$\lVert\mathbf u\times\mathbf v\rVert$。這裡 $\mathbf u\times\mathbf v=\langle-pb,-qa,ab\rangle$。外積在第 11 章。
:::
:::qa 4. $\displaystyle\int_0^3 r\sqrt{1+r^2}\,dr$ 用什麼方法？
令 $u=1+r^2$，$du=2r\,dr$，得 $\frac12\int_1^{10}\sqrt u\,du=\frac13(10\sqrt{10}-1)$。前面那個 $r$ 剛好用來湊 $du$。
:::
:::qa 5. $\sqrt{\cos^2\theta}$ 等於 $\cos\theta$ 嗎？
等於 $\lvert\cos\theta\rvert$。$\theta$ 超過 $90^\circ$ 時 $\cos\theta$ 是負的，差一個負號。14.7 的例題 1 會用到。
:::

## 曲面面積 {#s145 14.5}

:::why
散熱量和表面積成正比：$q=hA\,\Delta T$，$h$ 是對流熱傳係數，$A$ 是接觸空氣的面積。外殼如果是弧面，$A$ 不是它在桌面上的影子面積，而是攤在弧面上的真正面積。估算烤漆用量、沖壓板材的展開面積，問的也是同一件事。

第 7 章算弧長時，把 $dx$ 乘上 $\sqrt{1+f'(x)^2}$。這一節把同樣的想法用到曲面。
:::

:::video 14.5
:::

### 一小塊曲面放大多少倍

:::predict 斜屋頂的坡度是 $1$（往前 1 公尺，升高 1 公尺），蓋住 $1\ \mathrm m^2$ 的地面需要多少屋頂？
$\sqrt2\approx1.414\ \mathrm m^2$。水平方向的寬度沒變，沿坡的長度從 $1$ 變成 $\sqrt{1^2+1^2}$。坡度越大，倍率越大。曲面的每一小塊都可以這樣看，只是每個位置的坡度不同。
:::

設曲面 $S$ 是 $z=f(x,y)$，底下的區域是 $R$，而且 $f$ 的一階偏導數連續。做法分四步：

1. 把 $R$ 切成小方格，第 $i$ 格的面積是 $\Delta A_i=\Delta x_i\Delta y_i$。
2. 在小方格靠近原點的角點 $(x_i,y_i)$ 作曲面的切平面。
3. 切平面在小方格正上方的部分是平行四邊形，面積記為 $\Delta T_i$，用它代替曲面小塊的面積 $\Delta S_i$。
4. 全部加起來，讓方格縮小。

平行四邊形的兩個邊是沿 $x$ 走一步和沿 $y$ 走一步。沿 $x$ 走 $\Delta x_i$ 時，高度改變 $f_x\Delta x_i$，所以
$$\mathbf u=\Delta x_i\,\mathbf i+f_x\Delta x_i\,\mathbf k,\qquad\mathbf v=\Delta y_i\,\mathbf j+f_y\Delta y_i\,\mathbf k$$
面積是外積的長度：
$$\mathbf u\times\mathbf v=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\\Delta x_i&0&f_x\Delta x_i\\0&\Delta y_i&f_y\Delta y_i\end{vmatrix}=\left(-f_x\,\mathbf i-f_y\,\mathbf j+\mathbf k\right)\Delta A_i$$
$$\Delta T_i=\lVert\mathbf u\times\mathbf v\rVert=\sqrt{1+f_x^2+f_y^2}\;\Delta A_i$$

所以 $\sqrt{1+f_x^2+f_y^2}$ 是**面積放大倍率**。它永遠 $\ge1$：曲面面積不會小於影子面積。

:::widget triple_int_patch 小塊曲面與切平面平行四邊形
左圖的紅色小塊在曲面上，它的影子在 $xy$ 平面上。右圖把這一小塊放大：藍色是曲面，綠色是切平面上的平行四邊形，灰色是底面的方格 $\Delta A$，兩個箭頭是 $\mathbf u$、$\mathbf v$。

1. 選拋物面，把 $r$ 拉到 $0$。那裡幾乎水平，倍率接近 $1$。
2. 把 $r$ 往外拉。坡度變大，倍率跟著變大。
3. 把方格邊長 $h$ 縮小。最後兩格數字會靠近，表示平行四邊形可以代替曲面小塊。
4. 換成平面。倍率到處都是 $\sqrt3$，這就是例題 1 不必真的積分的原因。
:::

:::definition 14.3（曲面面積 Surface area）
若 $f$ 和它的一階偏導數在 $xy$ 平面的封閉區域 $R$ 上連續，則曲面 $z=f(x,y)$ 在 $R$ 上方的面積定義為
$$\text{曲面面積}=\iint_R dS=\iint_R\sqrt{1+[f_x(x,y)]^2+[f_y(x,y)]^2}\;dA$$
:::

條件的作用：

- **偏導數連續。** 倍率才會是連續函數，積分才有保證。半球面在赤道上的坡度是無限大，那裡不符合條件，要用瑕積分處理。
- **曲面要能寫成 $z=f(x,y)$。** 同一個 $(x,y)$ 上方只有一個高度。整個球面要拆成上下兩半。

和弧長對照，比較好記：

| 量的東西 | 公式 |
|---|---|
| $x$ 軸上的長度 | $\displaystyle\int_a^b dx$ |
| $xy$ 平面上的弧長 | $\displaystyle\int_a^b ds=\int_a^b\sqrt{1+[f'(x)]^2}\,dx$ |
| $xy$ 平面上的面積 | $\displaystyle\iint_R dA$ |
| 空間中的曲面面積 | $\displaystyle\iint_R dS=\iint_R\sqrt{1+f_x^2+f_y^2}\,dA$ |

:::strategy 求曲面面積
1. 確認曲面寫成 $z=f(x,y)$，畫出底下的區域 $R$。
2. 算 $f_x$、$f_y$，整理 $1+f_x^2+f_y^2$，**先化簡再開根號**。
3. 看化簡結果與 $R$ 的形狀選座標。出現 $x^2+y^2$ 而且 $R$ 是圓，就用極座標，記得 $dA=r\,dr\,d\theta$。
4. 積分後和 $R$ 的面積比較。答案比 $R$ 的面積小，一定有錯。
:::

:::example ch14/14.5/1 平面：倍率是常數
求平面 $z=2-x-y$ 在第一象限、圓盤 $x^2+y^2\le1$ 上方部分的面積。

== 步驟
- $f(x,y)=2-x-y,\quad f_x=-1,\quad f_y=-1$ :: 先認出 $f$。平面的坡度到處一樣，所以偏導數是常數。
- $\sqrt{1+f_x^2+f_y^2}=\sqrt{1+1+1}=\sqrt3$ :: 負號平方後消失。倍率與位置無關。
- $S=\iint_R\sqrt3\,dA=\sqrt3\iint_R dA$ :: 定義 14.3。常數可以提到積分外面。
- $\iint_R dA=\frac14\pi(1)^2=\frac\pi4$ :: $R$ 是單位圓盤在第一象限的四分之一。面積用公式就好。
- $S=\frac{\sqrt3\,\pi}4\approx1.360$ :: 倍率乘上底面積。

== 圖形
立體像一塊四分之一的圓柱，頂面被斜平面切開。頂面投影回去就是四分之一圓。

平面的法向量是 $\langle1,1,1\rangle$，和鉛直方向 $\mathbf k$ 的夾角 $\gamma$ 滿足 $\cos\gamma=\frac1{\sqrt3}$。面積放大倍率正好是 $\frac1{\cos\gamma}=\sqrt3$。一般情形也對：$\sqrt{1+f_x^2+f_y^2}=\frac1{\cos\gamma}$，$\gamma$ 是曲面法線和鉛直線的夾角。

== 驗算與錯法
**換方法驗算。** 取同一平面在 $0\le x\le1$、$0\le y\le1$ 上的部分。它是由 $\langle1,0,-1\rangle$、$\langle0,1,-1\rangle$ 張出的平行四邊形，外積是 $\langle1,1,1\rangle$，長度 $\sqrt3$。底面積是 $1$，倍率確實是 $\sqrt3$。

**常見錯法一。** 把 $f_x=-1$ 代成 $1+(-1)+(-1)=-1$，忘了平方。根號裡不可能是負的，看到就要回頭查。

**常見錯法二。** 用整個圓盤的面積 $\pi$。題目限制第一象限，只有 $\frac\pi4$。
:::

:::example ch14/14.5/2 三角形區域，要用到 $\sec^3\theta$ [fold]
求曲面 $f(x,y)=1-x^2+y$ 在三角形區域上方的面積。三角形的頂點是 $(1,0,0)$、$(0,-1,0)$、$(0,1,0)$。

== 步驟
- $f_x=-2x,\quad f_y=1$ :: 對 $x$ 微分時 $y$ 當常數，反過來也一樣。
- $\sqrt{1+f_x^2+f_y^2}=\sqrt{1+4x^2+1}=\sqrt{2+4x^2}$ :: 倍率只和 $x$ 有關。
- $0\le x\le1,\quad x-1\le y\le1-x$ :: 上邊界連接 $(0,1)$、$(1,0)$，是 $y=1-x$。下邊界連接 $(0,-1)$、$(1,0)$，是 $y=x-1$。
- $S=\int_0^1\int_{x-1}^{1-x}\sqrt{2+4x^2}\,dy\,dx$ :: 先對 $y$ 積分。被積函數沒有 $y$，內層只是乘上長度。
- $=\int_0^1\left[(1-x)-(x-1)\right]\sqrt{2+4x^2}\,dx$ :: 上限減下限。
- $=\int_0^1\left(2\sqrt{2+4x^2}-2x\sqrt{2+4x^2}\right)dx$ :: 長度是 $2-2x$，拆成兩項分別處理。

**第一項**

- $2\sqrt{2+4x^2}=2\sqrt2\sqrt{1+2x^2}$ :: 提出 $\sqrt2$，湊成 $1+(\ )^2$ 的樣子。
- $x=\frac{\tan\theta}{\sqrt2},\quad dx=\frac{\sec^2\theta}{\sqrt2}\,d\theta$ :: 這樣 $1+2x^2=1+\tan^2\theta=\sec^2\theta$。
- $\int2\sqrt{2+4x^2}\,dx=2\int\sec^3\theta\,d\theta$ :: $2\sqrt2\cdot\sec\theta\cdot\frac{\sec^2\theta}{\sqrt2}=2\sec^3\theta$。
- $=\sec\theta\tan\theta+\ln\lvert\sec\theta+\tan\theta\rvert+C$ :: $\int\sec^3\theta\,d\theta=\frac12\sec\theta\tan\theta$ $+\frac12\ln\lvert\sec\theta+\tan\theta\rvert+C$，推導在下一個分頁。
- $=x\sqrt{2+4x^2}+\ln\left(\sqrt2\,x+\sqrt{1+2x^2}\right)+C$ :: $\tan\theta=\sqrt2x$、$\sec\theta=\sqrt{1+2x^2}$，而 $\sqrt2x\sqrt{1+2x^2}=x\sqrt{2+4x^2}$。

**第二項**

- $\int2x\sqrt{2+4x^2}\,dx=\frac14\int\sqrt u\,du=\frac{(2+4x^2)^{3/2}}6+C$ :: 令 $u=2+4x^2$，$du=8x\,dx$，所以 $2x\,dx=\frac14du$；$\frac14\cdot\frac23=\frac16$。

**合起來**

- $\begin{aligned}S=\Big[&x\sqrt{2+4x^2}+\ln\left(\sqrt2x+\sqrt{1+2x^2}\right)\\&-\tfrac16(2+4x^2)^{3/2}\Big]_0^1\end{aligned}$ :: 第一項減第二項。
- 上限 $x=1$：$\sqrt6+\ln(\sqrt2+\sqrt3)-\sqrt6$ :: $6^{3/2}=6\sqrt6$，除以 $6$ 剩 $\sqrt6$，兩個 $\sqrt6$ 抵消。
- 下限 $x=0$：$0+\ln1-\frac{2\sqrt2}6=-\frac{\sqrt2}3$ :: $2^{3/2}=2\sqrt2$。下限不是 $0$，要減掉。
- $S=\ln(\sqrt2+\sqrt3)+\frac{\sqrt2}3\approx1.618$ :: 減去負數變成加。

== $\int\sec^3\theta\,d\theta$ 的推導
這個積分在曲面面積常常出現，值得記住結果。用分部積分，取 $u=\sec\theta$、$dv=\sec^2\theta\,d\theta$，則 $du=\sec\theta\tan\theta\,d\theta$、$v=\tan\theta$：
$$\int\sec^3\theta\,d\theta=\sec\theta\tan\theta-\int\sec\theta\tan^2\theta\,d\theta$$
把 $\tan^2\theta=\sec^2\theta-1$ 代入：
$$=\sec\theta\tan\theta-\int\sec^3\theta\,d\theta+\int\sec\theta\,d\theta$$
右邊又出現原來的積分。移到左邊合併，再用 $\int\sec\theta\,d\theta=\ln\lvert\sec\theta+\tan\theta\rvert+C$：
$$2\int\sec^3\theta\,d\theta=\sec\theta\tan\theta+\ln\lvert\sec\theta+\tan\theta\rvert+C$$
兩邊除以 $2$ 就得到公式。

== 驗算與錯法
**範圍檢查。** 三角形面積是 $1$。倍率在 $x=0$ 是 $\sqrt2\approx1.41$，在 $x=1$ 是 $\sqrt6\approx2.45$。答案 $1.618$ 在兩者之間，而且靠近 $1.41$，因為三角形在 $x=0$ 那側比較寬。

**數值檢查。** 令 $g(x)=2(1-x)\sqrt{2+4x^2}$。$g(0)=2.828$、$g(0.5)=1.732$、$g(1)=0$，辛普森法得 $\frac16(2.828+4\times1.732+0)=1.626$，和 $1.618$ 接近。

**常見錯法。** 把下限代入當成 $0$，答案只剩 $\ln(\sqrt2+\sqrt3)\approx1.146$。$(2+4x^2)^{3/2}$ 在 $x=0$ 不是 $0$。
:::

:::example ch14/14.5/3 拋物面：換成極座標
求拋物面 $z=1+x^2+y^2$ 在單位圓盤上方的面積。

== 步驟
- $f_x=2x,\quad f_y=2y$ :: 常數 $1$ 微分後消失。把曲面整個往上搬不會改變面積。
- $\sqrt{1+f_x^2+f_y^2}=\sqrt{1+4x^2+4y^2}$ :: 先平方再相加：$(2x)^2=4x^2$。
- $=\sqrt{1+4r^2}$ :: $x^2+y^2=r^2$。區域是圓，被積函數又只含 $x^2+y^2$，用極座標。
- $S=\int_0^{2\pi}\int_0^1\sqrt{1+4r^2}\;r\,dr\,d\theta$ :: 單位圓盤是 $0\le r\le1$、$0\le\theta\le2\pi$，$dA=r\,dr\,d\theta$。
- $u=1+4r^2,\quad r\,dr=\frac18du$ :: $du=8r\,dr$。$r=0$ 時 $u=1$，$r=1$ 時 $u=5$。
- $\int_0^1\sqrt{1+4r^2}\,r\,dr=\frac18\int_1^5\sqrt u\,du$ :: 上下限一起換，就不用換回 $r$。
- $=\frac18\cdot\frac23\left[u^{3/2}\right]_1^5=\frac{5\sqrt5-1}{12}$ :: $5^{3/2}=5\sqrt5$。
- $S=2\pi\cdot\frac{5\sqrt5-1}{12}=\frac\pi6\left(5\sqrt5-1\right)\approx5.330$ :: 內層結果沒有 $\theta$，外層乘上 $2\pi$。

== 圖形
碗底在 $(0,0,1)$，碗口是高度 $2$、半徑 $1$ 的圓。碗底幾乎水平，倍率接近 $1$；碗口的坡度是 $2$，倍率是 $\sqrt5\approx2.236$。平均倍率是 $\frac{5.330}{\pi}\approx1.697$，落在中間。

== 驗算與錯法
**換方法驗算。** 用一個比較簡單的形狀估計。同樣的頂點和碗口，如果換成直線側面的圓錐，斜高是 $\sqrt{1^2+1^2}=\sqrt2$，側面積 $\pi\cdot1\cdot\sqrt2\approx4.443$。拋物線的側面比直線長，面積應該比 $4.443$ 大一些，$5.330$ 合理。

**常見錯法一。** 漏掉 $dA$ 的 $r$，變成 $\int_0^1\sqrt{1+4r^2}\,dr$。這時沒有現成的 $r$ 可以湊 $du$，會被迫做三角代換，那是一個警訊。

**常見錯法二。** 把 $\sqrt{1+4r^2}$ 拆成 $1+2r$。根號不能逐項開。取 $r=1$ 檢查，左邊 $2.236$，右邊 $3$。
:::

:::example ch14/14.5/4 半球面的一頂帽子
求半球面 $f(x,y)=\sqrt{25-x^2-y^2}$ 在圓盤 $x^2+y^2\le9$ 上方的面積。

== 步驟
- $f_x=\frac{-2x}{2\sqrt{25-x^2-y^2}}=\frac{-x}{\sqrt{25-x^2-y^2}}$ :: 連鎖律：外層 $\sqrt{\ }$ 的導數是 $\frac1{2\sqrt{\ }}$，內層對 $x$ 是 $-2x$。
- $f_y=\frac{-y}{\sqrt{25-x^2-y^2}}$ :: 函數對 $x$、$y$ 對稱，直接換字母。
- $1+f_x^2+f_y^2=1+\frac{x^2+y^2}{25-x^2-y^2}$ :: 分母相同，分子相加。
- $=\frac{25}{25-x^2-y^2}$ :: 把 $1$ 寫成 $\frac{25-x^2-y^2}{25-x^2-y^2}$ 再通分，$x^2+y^2$ 抵消。
- $\sqrt{1+f_x^2+f_y^2}=\frac5{\sqrt{25-r^2}}$ :: 化簡後才開根號，再用 $x^2+y^2=r^2$。
- $S=\int_0^{2\pi}\int_0^3\frac5{\sqrt{25-r^2}}\,r\,dr\,d\theta$ :: 圓盤半徑是 $3$，$dA=r\,dr\,d\theta$。
- $\int_0^3\frac{5r}{\sqrt{25-r^2}}\,dr=\left[-5\sqrt{25-r^2}\right]_0^3$ :: 令 $u=25-r^2$，$du=-2r\,dr$；$-\frac52\int u^{-1/2}du=-5\sqrt u$。
- $=-5(4)+5(5)=5$ :: $\sqrt{25-9}=4$，$\sqrt{25}=5$。
- $S=\int_0^{2\pi}5\,d\theta=10\pi\approx31.416$ :: 內層是常數，乘 $2\pi$。

== 圖形
這是半徑 $5$ 的球頂上的帽子，帽緣高度是 $\sqrt{25-9}=4$，帽高 $5-4=1$。底面圓盤面積 $9\pi\approx28.27$，帽子面積 $10\pi\approx31.42$，只大一點，因為頂端很平。

== 整個半球呢
想求整個半球，要讓 $r$ 走到 $5$。可是 $r\to5$ 時倍率 $\frac5{\sqrt{25-r^2}}\to\infty$，偏導數不連續，定義 14.3 不能直接用。改成瑕積分：
$$\lim_{b\to5^-}\int_0^{2\pi}\int_0^b\frac{5r}{\sqrt{25-r^2}}\,dr\,d\theta=\lim_{b\to5^-}10\pi\left(5-\sqrt{25-b^2}\right)=50\pi$$
這正是球面積 $4\pi(5)^2=100\pi$ 的一半。

== 驗算與錯法
**換方法驗算。** 球冠的面積公式是 $2\pi Rh$，$R$ 是球半徑，$h$ 是帽高。$2\pi\cdot5\cdot1=10\pi$，相同。

**常見錯法一。** 不化簡就硬積 $\sqrt{1+\frac{x^2}{25-x^2-y^2}+\frac{y^2}{25-x^2-y^2}}$。通分後分子剩常數 $25$，題目立刻變簡單。

**常見錯法二。** 把球半徑 $5$ 當成 $r$ 的上限。$r$ 的範圍由底面區域 $x^2+y^2\le9$ 決定，是 $3$。
:::

:::warn 14.5 最常見的錯
- 忘記根號裡的 $1$。水平面 $f_x=f_y=0$，倍率應該是 $1$，不是 $0$。
- 把 $z=f(x,y)$ 本身放進積分。$\iint f\,dA$ 是體積，$\iint\sqrt{1+f_x^2+f_y^2}\,dA$ 才是面積。
- 換成極座標時漏掉 $r$。
:::

:::quiz 14.5
曲面 $z=f(x,y)$ 往上平移 $10$ 單位，它在 $R$ 上方的面積會怎樣？
- [ ] 增加 $10$ 乘上 $R$ 的面積 :: 那是底下**體積**的增加量，面積公式沒有用到 $f$ 的值。
- [x] 不變 :: 對。公式只含 $f_x$、$f_y$，加常數不影響偏導數。
- [ ] 變成 $\sqrt{1+10^2}$ 倍 :: 倍率由坡度決定，平移不改變坡度。
- [ ] 要看曲面的形狀才知道 :: 不管形狀如何，加常數後 $f_x$、$f_y$ 都一樣。
:::

:::quiz 14.5
$z=3x+4y$ 的面積放大倍率是多少？
- [ ] $5$ :: 這是 $\sqrt{3^2+4^2}$，漏掉根號裡的 $1$。
- [ ] $8$ :: 這是 $1+3+4$，沒有平方也沒有開根號。
- [ ] $\sqrt8$ :: 這是 $\sqrt{1+3+4}$，偏導數忘了平方。
- [x] $\sqrt{26}$ :: 對。$\sqrt{1+9+16}=\sqrt{26}$，而且到處一樣。
:::

:::quiz 14.5
$z=x^2-y^2$ 在圓盤 $x^2+y^2\le4$ 上方的面積，正確的式子是哪一個？
- [x] $\displaystyle\int_0^{2\pi}\int_0^2\sqrt{1+4r^2}\;r\,dr\,d\theta$ :: 對。$f_x^2+f_y^2=4x^2+4y^2=4r^2$。平方後負號消失，和 $z=x^2+y^2$ 的面積一樣。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^2\sqrt{1+4r^2}\,dr\,d\theta$ :: 倍率正確，但 $dA$ 少了 $r$。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^2\sqrt{1+4r^2\cos2\theta}\;r\,dr\,d\theta$ :: 把 $f_y=-2y$ 平方成 $-4y^2$ 了，應該是 $+4y^2$。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^4\sqrt{1+4r^2}\;r\,dr\,d\theta$ :: $x^2+y^2\le4$ 的半徑是 $2$，不是 $4$。
:::

:::quiz 14.5
某同學算出圓盤（面積 $4\pi$）上方一塊曲面的面積是 $3\pi$。可以確定什麼？
- [ ] 曲面有一部分在 $xy$ 平面下方 :: 面積和高度的正負無關。
- [x] 一定算錯 :: 對。倍率 $\sqrt{1+f_x^2+f_y^2}\ge1$，曲面面積不會小於底面積。
- [ ] 曲面很平 :: 最平的情形是水平面，面積剛好等於 $4\pi$，不會更小。
- [ ] 曲面是往下凹的碗 :: 碗和丘的倍率都 $\ge1$，凹凸方向不影響。
:::

## 三重積分與應用 {#s146 14.6}

:::why
一個鑄鐵零件的密度如果到處相同，質量是密度乘體積。實際上靠近表面的地方冷卻得快，密度和內部不一樣，密度是位置的函數 $\delta(x,y,z)$。要算質量，就把零件切成小方塊，每塊的質量是 $\delta\,\Delta V$，全部加起來：
$$m=\iiint_Q\delta(x,y,z)\,dV$$
馬達要多大的扭矩才轉得動零件，要看轉動慣量，那也是一個三重積分。
:::

:::video 14.6
:::

### 三重積分的定義

做法和二重積分相同，只是把小方格換成小方塊。

1. 用小方塊填滿立體 $Q$，只留完全在 $Q$ 裡面的。第 $i$ 塊的體積是 $\Delta V_i=\Delta x_i\Delta y_i\Delta z_i$。
2. $\lVert\Delta\rVert$ 是所有小方塊中最長的對角線長度。它趨近 $0$，表示每一塊都縮成一點。
3. 每塊選一點 $(x_i,y_i,z_i)$，把 $f(x_i,y_i,z_i)\,\Delta V_i$ 加起來。

:::definition 14.4（三重積分 Triple integral）
若 $f$ 在有界的立體區域 $Q$ 上連續，則 $f$ 在 $Q$ 上的三重積分定義為
$$\iiint_Q f(x,y,z)\,dV=\lim_{\lVert\Delta\rVert\to0}\sum_{i=1}^n f(x_i,y_i,z_i)\,\Delta V_i$$
（極限存在時）。$Q$ 的體積是
$$Q\text{ 的體積}=\iiint_Q dV$$
:::

被積函數 $f$ 不一定要看成高度。它可以是密度、溫度、電荷密度，單位乘上體積就是總量。$f=1$ 時總量就是體積。

三條性質和二重積分相同：

1. $\displaystyle\iiint_Q cf\,dV=c\iiint_Q f\,dV$
2. $\displaystyle\iiint_Q(f\pm g)\,dV=\iiint_Q f\,dV\pm\iiint_Q g\,dV$
3. 若 $Q$ 由互不重疊的 $Q_1$、$Q_2$ 合成，則 $\displaystyle\iiint_Q f\,dV=\iiint_{Q_1}f\,dV+\iiint_{Q_2}f\,dV$

### 用逐次積分計算

:::theorem 14.4（用逐次積分計算 Evaluation by iterated integrals）
設 $f$ 在立體區域 $Q$ 上連續，$Q$ 由
$$a\le x\le b,\quad h_1(x)\le y\le h_2(x),\quad g_1(x,y)\le z\le g_2(x,y)$$
定出，其中 $h_1$、$h_2$、$g_1$、$g_2$ 都是連續函數，則
$$\iiint_Q f(x,y,z)\,dV=\int_a^b\int_{h_1(x)}^{h_2(x)}\int_{g_1(x,y)}^{g_2(x,y)}f(x,y,z)\,dz\,dy\,dx$$
:::

三層上下限能用的變數不同：

| 層 | 對誰積分 | 上下限可以含有 |
|---|---|---|
| 內層 | $z$ | $x$、$y$ |
| 中層 | $y$ | 只有 $x$ |
| 外層 | $x$ | 只有常數 |

規則是：**上下限只能含有還沒積掉的變數。** 外層出現變數，或中層出現已經積掉的 $z$，式子一定寫錯。換成別的次序，規則一樣，總共有 $3!=6$ 種次序。

:::predict 立體在 $z=0$ 和 $z=4-x^2-y^2$ 之間。先對 $z$ 積分，投影是什麼區域？
圓盤 $x^2+y^2\le4$。上下兩個面在 $4-x^2-y^2=0$ 的地方碰在一起，那一圈就是影子的邊緣。投影不是讀某個面的方程式，而是問「從正上方照光，影子蓋到哪裡」。
:::

:::strategy 寫三重積分的上下限
以 $dz\,dy\,dx$ 為例：

1. **內層。** 想像一根平行 $z$ 軸的針穿過立體。從哪個面進去，就是下限；從哪個面出來，就是上限。
2. **投影。** 沿 $z$ 方向把立體壓到 $xy$ 平面，得到影子 $R$。上下兩個面的 $z$ 相等時，消去 $z$ 就得到它們的交線投影；鉛直的側面直接投影成曲線。
3. **中層與外層。** 對 $R$ 照二重積分的方法寫上下限。
4. **選次序。** 如果針進出的面會換，就要拆成好幾塊。改選一個方向，讓針永遠從同一個面進、同一個面出。
:::

:::widget triple_int_limits 內層線段、投影、外層範圍
紅色是內層的線段，橘色是中層掃出的切片，藍色是外層掃出的立體。米色區域是投影，畫在立體外面方便看。右圖是同一個投影的平面圖，橫軸是外層變數，縱軸是中層變數。

1. 選拋物柱面、次序 $dz\,dy\,dx$，依序按三個步驟。
2. 拖曳兩個位置。看紅線段的兩個端點落在哪兩個面上，那就是內層的上下限。
3. 換成 $dy\,dz\,dx$。針改成沿 $y$ 方向，影子也換到 $xz$ 平面。三層上下限全部重寫，體積仍然是 $\frac{32}{15}\approx2.133$。
4. 選例 4a，比較 $dz\,dx\,dy$ 和 $dx\,dy\,dz$。
:::

:::warn 交換次序不是交換積分符號
$dz\,dy\,dx$ 改成 $dy\,dz\,dx$ 時，不能只把兩個積分符號對調。每一層的上下限都要從立體重新讀。相鄰兩層可以直接對調，條件是這兩層的上下限**互不依賴對方**。$Q$ 是長方體時三層都是常數，怎麼換都行。
:::

:::example ch14/14.6/1 三層依序積分
求 $\displaystyle\int_0^2\int_0^x\int_0^{x+y}e^x(y+2z)\,dz\,dy\,dx$。

== 步驟
**第一層：對 $z$**

- $\int_0^{x+y}e^x(y+2z)\,dz=e^x\left[yz+z^2\right]_0^{x+y}$ :: $x$、$y$ 都當常數，$e^x$ 提到外面。
- $=e^x\left[y(x+y)+(x+y)^2\right]$ :: 代入上限 $z=x+y$，下限 $z=0$ 得 $0$。
- $=e^x\left(x^2+3xy+2y^2\right)$ :: $xy+y^2+x^2+2xy+y^2$，合併同類項。

**第二層：對 $y$**

- $\int_0^x e^x\left(x^2+3xy+2y^2\right)dy=e^x\left[x^2y+\frac{3xy^2}2+\frac{2y^3}3\right]_0^x$ :: 現在 $x$ 當常數。
- $=e^x\left(x^3+\frac32x^3+\frac23x^3\right)=\frac{19}6x^3e^x$ :: $1+\frac32+\frac23=\frac{6+9+4}6=\frac{19}6$。

**第三層：對 $x$**

- $\int x^3e^x\,dx=e^x\left(x^3-3x^2+6x-6\right)+C$ :: 分部積分三次，過程在下一個分頁。
- $\left[e^x(x^3-3x^2+6x-6)\right]_0^2=2e^2+6$ :: 上限：$8-12+12-6=2$。下限：$1\cdot(-6)=-6$，減掉變成加。
- $\frac{19}6\left(2e^2+6\right)=19\left(\frac{e^2}3+1\right)\approx65.797$ :: 乘回 $\frac{19}6$。

== 分部積分三次
每次都讓多項式當 $u$、$e^x\,dx$ 當 $dv$，多項式次數就會降一次：

- $\displaystyle\int x^3e^x\,dx=x^3e^x-3\int x^2e^x\,dx$
- $\displaystyle\int x^2e^x\,dx=x^2e^x-2\int xe^x\,dx$
- $\displaystyle\int xe^x\,dx=xe^x-e^x+C$

由下往上代回去：
$$\int x^3e^x\,dx=x^3e^x-3x^2e^x+6xe^x-6e^x+C$$
多項式的部分就是 $x^3$ 逐次微分、正負號交替：$x^3,\ -3x^2,\ +6x,\ -6$。

== 驗算與錯法
**微分驗算。** 對 $e^x(x^3-3x^2+6x-6)$ 微分：$e^x(x^3-3x^2+6x-6)+e^x(3x^2-6x+6)=x^3e^x$，正確。

**數值驗算。** 用四等分的辛普森法估計 $\int_0^2x^3e^x\,dx$，得 $20.979$，乘上 $\frac{19}6$ 是 $66.43$，和 $65.797$ 差約 $1\%$。

**常見錯法。** 最後一層把下限當成 $0$，漏掉 $-(-6)$，得到 $\frac{19}3e^2\approx46.80$。多項式有常數項 $-6$，$x=0$ 時不會消失。
:::

:::example ch14/14.6/2 橢球的體積
求橢球 $4x^2+4y^2+z^2=16$ 的體積。

== 步驟
- 只算第一卦限，再乘 $8$ :: 把 $x$ 換成 $-x$、$y$ 換成 $-y$、$z$ 換成 $-z$，方程式都不變，八塊全等。
- $0\le z\le2\sqrt{4-x^2-y^2}$ :: 針從 $xy$ 平面進去，從橢球面出來：$z^2=16-4x^2-4y^2$ $=4(4-x^2-y^2)$，第一卦限取正根。
- $0\le x\le2,\quad0\le y\le\sqrt{4-x^2}$ :: 投影：令 $z=0$ 得 $x^2+y^2=4$，第一象限的四分之一圓。
- $V=8\int_0^2\int_0^{\sqrt{4-x^2}}\int_0^{2\sqrt{4-x^2-y^2}}dz\,dy\,dx$ :: 被積函數是 $1$，算的是體積。
- $=16\int_0^2\int_0^{\sqrt{4-x^2}}\sqrt{(4-x^2)-y^2}\;dy\,dx$ :: 內層就是上限減下限，$8\times2=16$。
- $\int_0^{\sqrt A}\sqrt{A-y^2}\,dy=\frac{\pi A}4,\quad A=4-x^2$ :: 內層的 $x$ 當常數。這是半徑 $\sqrt A$ 的四分之一圓面積。
- $V=16\int_0^2\frac\pi4(4-x^2)\,dx=4\pi\int_0^2(4-x^2)\,dx$ :: 把 $A$ 換回 $4-x^2$。
- $=4\pi\left[4x-\frac{x^3}3\right]_0^2=4\pi\left(8-\frac83\right)=\frac{64\pi}3\approx67.02$ :: $8-\frac83=\frac{16}3$。

== 不用四分之一圓的寫法
講義用三角代換算同一個內層積分。令 $y=\sqrt A\sin\theta$，$dy=\sqrt A\cos\theta\,d\theta$，$y=0$ 對應 $\theta=0$，$y=\sqrt A$ 對應 $\theta=\frac\pi2$：
$$\begin{aligned}\int_0^{\sqrt A}\sqrt{A-y^2}\,dy&=A\int_0^{\pi/2}\cos^2\theta\,d\theta\\&=\frac A2\int_0^{\pi/2}(1+\cos2\theta)\,d\theta\\&=\frac A2\cdot\frac\pi2\\&=\frac{\pi A}4\end{aligned}$$
寫成反導函數是 $\frac y2\sqrt{A-y^2}+\frac A2\sin^{-1}\frac y{\sqrt A}$。兩種方法答案相同。看到 $\sqrt{a^2-y^2}$ 從 $0$ 積到 $a$，用面積最快。

== 驗算與錯法
**換方法驗算。** 橢球寫成 $\frac{x^2}{2^2}+\frac{y^2}{2^2}+\frac{z^2}{4^2}=1$，半軸是 $2$、$2$、$4$。體積公式 $\frac43\pi abc=\frac43\pi\cdot16=\frac{64\pi}3$，相同。

**常見錯法一。** 開根號時寫成 $z=4-2x-2y$。要整個開：$\sqrt{16-4x^2-4y^2}=2\sqrt{4-x^2-y^2}$。

**常見錯法二。** 乘 $8$ 之後，上下限又寫成 $-2\le x\le2$。用了對稱就只能積第一卦限，否則重複計算。
:::

:::example ch14/14.6/3 積不出來就換次序
求 $\displaystyle\int_0^{\sqrt{\pi/2}}\int_x^{\sqrt{\pi/2}}\int_1^3\sin(y^2)\,dz\,dy\,dx$。

== 步驟
- 內層對 $z$：$\int_1^3\sin(y^2)\,dz=2\sin(y^2)$ :: 被積函數沒有 $z$，乘上長度 $3-1=2$。
- 接著要算 $\int\sin(y^2)\,dy$，沒有初等的反導函數 :: 這是換次序的訊號。讓 $x$ 先積，$y$ 放到外層。
- 原來的投影：$0\le x\le\sqrt{\frac\pi2},\quad x\le y\le\sqrt{\frac\pi2}$ :: 三角形，三條邊是 $x=0$、$y=x$、$y=\sqrt{\pi/2}$。
- 改寫：$0\le y\le\sqrt{\frac\pi2},\quad0\le x\le y$ :: 固定 $y$，水平線從 $x=0$ 走到 $x=y$。
- $\int_0^{\sqrt{\pi/2}}\int_0^y\int_1^3\sin(y^2)\,dz\,dx\,dy$ :: $z$ 的上下限是常數，不受影響。
- $=2\int_0^{\sqrt{\pi/2}}\int_0^y\sin(y^2)\,dx\,dy=2\int_0^{\sqrt{\pi/2}}y\sin(y^2)\,dy$ :: 對 $x$ 積分時 $\sin(y^2)$ 是常數，乘上長度 $y$。
- $=\left[-\cos(y^2)\right]_0^{\sqrt{\pi/2}}$ :: 令 $u=y^2$，$du=2y\,dy$。多出來的 $y$ 剛好用上。
- $=-\cos\frac\pi2+\cos0=1$ :: 上限代入 $y^2=\frac\pi2$。

== 圖形
立體是一根三角柱，底在 $z=1$，頂在 $z=3$。$xy$ 平面上的影子是直角三角形，頂點 $(0,0)$、$\left(0,\sqrt{\frac\pi2}\right)$、$\left(\sqrt{\frac\pi2},\sqrt{\frac\pi2}\right)$。

原來的次序用鉛直線掃三角形，從斜邊 $y=x$ 走到上邊。新的次序用水平線掃，從 $y$ 軸走到斜邊。

== 驗算與錯法
**合理性。** 三角形面積是 $\frac12\cdot\frac\pi2=\frac\pi4$，高 $2$，柱體體積 $\frac\pi2\approx1.571$。被積函數在 $0$ 和 $1$ 之間，答案 $1$ 在 $0$ 和 $1.571$ 之間。平均值是 $\frac1{1.571}\approx0.637$。

**常見錯法一。** 直接把兩個積分對調，寫成 $\int_x^{\sqrt{\pi/2}}\int_0^{\sqrt{\pi/2}}\cdots dx\,dy$。外層的下限有 $x$，答案會含有 $x$，不可能是數字。

**常見錯法二。** 換次序時照抄成 $y\le x\le\sqrt{\frac\pi2}$。那是斜邊另一側的三角形。
:::

:::example ch14/14.6/4 三個立體，只列式
列出下列立體體積的三重積分。

a. 第一卦限中，上方是柱面 $z=1-y^2$，夾在鉛直平面 $x+y=1$ 與 $x+y=3$ 之間。

b. 上半球 $z=\sqrt{1-x^2-y^2}$ 之下（$xy$ 平面之上）。

c. 下方是拋物面 $z=x^2+y^2$，上方是球面 $x^2+y^2+z^2=6$。

== 步驟
**a.**

- $0\le z\le1-y^2$ :: 沿 $z$ 方向的針從 $xy$ 平面進去，從柱面出來。
- $0\le y\le1$ :: 上限 $1-y^2$ 要 $\ge0$，第一卦限又要 $y\ge0$。
- $1-y\le x\le3-y$ :: 影子是平行四邊形，左右兩邊是 $x+y=1$ 和 $x+y=3$。固定 $y$ 時 $x$ 從左邊走到右邊，所以 $x$ 放中層。
- $V=\int_0^1\int_{1-y}^{3-y}\int_0^{1-y^2}dz\,dx\,dy$ :: 若 $x$ 放外層，影子要拆成三段，比較麻煩。

**b.**

- $0\le z\le\sqrt{1-x^2-y^2}$ :: 針從 $xy$ 平面進去，從球面出來。
- 影子是圓盤 $x^2+y^2\le1$ :: 令 $z=0$ 得到邊緣。
- $V=\int_{-1}^1\int_{-\sqrt{1-y^2}}^{\sqrt{1-y^2}}\int_0^{\sqrt{1-x^2-y^2}}dz\,dx\,dy$ :: 整個圓盤，所以 $x$ 從左半圓走到右半圓。

**c.**

- $x^2+y^2\le z\le\sqrt{6-x^2-y^2}$ :: 從拋物面進去，從球面上半出來。
- $z+z^2=6\Rightarrow(z+3)(z-2)=0\Rightarrow z=2$ :: 求兩面交線：把 $x^2+y^2=z$ 代入球面方程式。$z=x^2+y^2\ge0$，$z=-3$ 不合。
- 影子是圓盤 $x^2+y^2\le2$ :: 交線在 $z=2$，$x^2+y^2=2$，半徑 $\sqrt2$。
- $V=\int_{-\sqrt2}^{\sqrt2}\int_{-\sqrt{2-x^2}}^{\sqrt{2-x^2}}\int_{x^2+y^2}^{\sqrt{6-x^2-y^2}}dz\,dy\,dx$ :: 中層是半徑 $\sqrt2$ 的圓。

== 怎麼看投影
這些立體找影子的方法不同：

| 小題 | 影子的邊緣來自 |
|---|---|
| a | 鉛直平面直接投影成直線，加上 $y=0$，以及頂面碰到 $z=0$ 的 $y=1$ |
| b | 頂面碰到底面 $z=0$ 的那一圈 |
| c | 上下兩個曲面的交線，消去 $z$ |

c 小題最容易錯。球的半徑是 $\sqrt6$，但立體的影子只有半徑 $\sqrt2$，因為兩個面在 $r=\sqrt2$ 就碰在一起了。

== 驗算與錯法
題目只要求列式，把體積算出來可以檢查。

- a：$\int_0^1 2(1-y^2)\,dy=\frac43$。中層長度永遠是 $2$。
- b：半徑 $1$ 的半球，$\frac{2\pi}3\approx2.094$。
- c：用極座標，$2\pi\int_0^{\sqrt2}\left(\sqrt{6-r^2}-r^2\right)r\,dr=2\pi\left(2\sqrt6-\frac{11}3\right)\approx7.743$。

c 的上界檢查：立體裝在半徑 $\sqrt2$、高 $\sqrt6$ 的圓柱裡，圓柱體積 $2\pi\sqrt6\approx15.39$，答案比它小，合理。

**常見錯法一。** c 小題把影子寫成 $x^2+y^2\le6$。在 $r=2$ 的位置，拋物面高度 $4$，球面高度只有 $\sqrt2$，下限比上限大，那裡根本沒有立體。

**常見錯法二。** a 小題寫 $0\le x\le3-y$，漏掉平面 $x+y=1$ 切掉的部分。
:::

### 質心與轉動慣量

設 $Q$ 的密度是 $\delta(x,y,z)$。每一小塊的質量是 $dm=\delta\,dV$，下面所有公式都只是把「小塊的貢獻」加起來。

| 量 | 小塊的貢獻 | 積分 |
|---|---|---|
| 質量 $m$ | $dm$ | $\displaystyle\iiint_Q\delta\,dV$ |
| 對 $yz$ 平面的矩 $M_{yz}$ | $x\,dm$ | $\displaystyle\iiint_Q x\,\delta\,dV$ |
| 對 $xy$ 平面的矩 $M_{xy}$ | $z\,dm$ | $\displaystyle\iiint_Q z\,\delta\,dV$ |
| 對 $z$ 軸的轉動慣量 $I_z$ | $(x^2+y^2)\,dm$ | $\displaystyle\iiint_Q(x^2+y^2)\,\delta\,dV$ |

**質心**（center of mass）是位置的加權平均，質量大的地方權重大：
$$\bar x=\frac{M_{yz}}m,\qquad\bar y=\frac{M_{xz}}m,\qquad\bar z=\frac{M_{xy}}m$$
把物體支撐在質心下方，左右的重力矩會抵消。下標寫的是平面，不是座標：$\bar x$ 要量到 $yz$ 平面的距離，所以用 $M_{yz}$。

**轉動慣量**（moment of inertia，也叫慣性矩）是物體抵抗轉速改變的程度。離轉軸距離 $d$ 的小塊，角速度是 $\omega$ 時速率是 $d\,\omega$，動能是 $\frac12(d\omega)^2dm$。加起來就是 $\frac12I\omega^2$，其中 $I=\iiint_Q d^2\,\delta\,dV$。在 $\tau=I\alpha$ 裡，$I$ 的角色和 $F=ma$ 的質量一樣。

:::predict 兩個飛輪質量、外徑都相同，一個是實心圓盤，一個把質量集中在輪緣。哪個比較難加速？
集中在輪緣的那個。距離在積分裡是平方，質量離軸越遠，影響越大。實心圓盤是 $\frac12MR^2$，全部在輪緣的薄環是 $MR^2$，差兩倍。飛輪要儲存能量，所以做成輪緣厚、中間薄。$\frac12MR^2$ 會在 14.7 用柱座標算出來。
:::

各軸要用的距離平方：

- $z$ 軸：$x^2+y^2$，所以 $I_z=\iiint_Q(x^2+y^2)\,\delta\,dV$。
- $x$ 軸：$y^2+z^2$，所以 $I_x=\iiint_Q(y^2+z^2)\,\delta\,dV$。
- $y$ 軸：$x^2+z^2$，所以 $I_y=\iiint_Q(x^2+z^2)\,\delta\,dV$。

記法：繞哪個軸轉，就**不出現**那個座標。沿著轉軸搬動小塊，不會改變它離軸的距離。

:::supp 用單位正方體檢查公式
取 $0\le x,y,z\le1$、$\delta=1$，$m=1$。

$M_{xy}=\int_0^1\int_0^1\int_0^1z\,dz\,dy\,dx=\frac12$，所以 $\bar z=\frac12$，正好在中間。

繞 $z$ 軸，也就是正方體的一條稜邊：$I_z=\int_0^1\int_0^1\int_0^1(x^2+y^2)\,dz\,dy\,dx=\frac13+\frac13=\frac23$。

如果轉軸平行移到質心，$I$ 會變小。平行軸定理說 $I=I_{\text{質心}}+md^2$，$d$ 是兩軸距離。這裡 $d^2=\frac14+\frac14=\frac12$，所以 $I_{\text{質心}}=\frac23-\frac12=\frac16$。直接積分 $\left(x-\frac12\right)^2+\left(y-\frac12\right)^2$ 也得到 $\frac1{12}+\frac1{12}=\frac16$。
:::

:::warn 14.6 最常見的錯
- 外層上下限含有變數。最後的答案應該是數字。
- 投影寫成某一個曲面的方程式，沒有去找兩個面的交線。
- 用了對稱性乘上倍數，上下限卻還是整個區域。
- $I_z$ 寫成 $\iiint z^2\delta\,dV$。距離是量到 $z$ **軸**，不是量到 $xy$ 平面。
:::

:::quiz 14.6
下列哪個三重積分的上下限一定寫錯？
- [ ] $\displaystyle\int_0^1\int_0^x\int_0^{xy}dz\,dy\,dx$ :: 內層含 $x$、$y$，中層含 $x$，外層是常數，合乎規則。
- [ ] $\displaystyle\int_0^1\int_0^1\int_{y}^{2}dx\,dy\,dz$ :: 內層對 $x$，可以含 $y$，外兩層是常數，沒有問題。
- [x] $\displaystyle\int_0^1\int_0^{z}\int_0^{x+y}dz\,dy\,dx$ :: 對。內層已經把 $z$ 積掉，中層的上限不能再有 $z$。
- [ ] $\displaystyle\int_0^2\int_0^{3}\int_0^{4}dz\,dy\,dx$ :: 三層都是常數，是長方體，體積 $24$。
:::

:::quiz 14.6
立體下方是 $z=x^2+y^2$，上方是 $z=8-x^2-y^2$。它在 $xy$ 平面的投影是？
- [x] $x^2+y^2\le4$ :: 對。令兩個 $z$ 相等：$2(x^2+y^2)=8$。
- [ ] $x^2+y^2\le8$ :: 這是上面的面碰到 $z=0$ 的地方，可是那裡下面的面高度已經是 $8$。
- [ ] $x^2+y^2\le2$ :: 解 $2(x^2+y^2)=8$ 時多除了一次 $2$。
- [ ] $x^2+y^2\le16$ :: 半徑平方是 $4$，不必再平方。
:::

:::quiz 14.6
把 $\displaystyle\int_0^1\int_0^{1-x}\int_0^{2}f\,dz\,dy\,dx$ 改成 $dz\,dx\,dy$，正確的是？
- [ ] $\displaystyle\int_0^{1-x}\int_0^1\int_0^2f\,dz\,dx\,dy$ :: 只對調符號，外層出現了 $x$。
- [ ] $\displaystyle\int_0^1\int_0^1\int_0^2f\,dz\,dx\,dy$ :: 影子變成正方形了，原來是三角形。
- [ ] $\displaystyle\int_0^1\int_{1-y}^{1}\int_0^2f\,dz\,dx\,dy$ :: 這是斜邊另一側的三角形，不包含原點。
- [x] $\displaystyle\int_0^1\int_0^{1-y}\int_0^2f\,dz\,dx\,dy$ :: 對。三角形由 $x+y\le1$ 定出，固定 $y$ 時 $x$ 從 $0$ 到 $1-y$。
:::

:::quiz 14.6
繞 $x$ 軸的轉動慣量，被積函數（除了密度）是？
- [ ] $x^2$ :: 這量的是到 $yz$ 平面的距離平方，不是到 $x$ 軸。
- [x] $y^2+z^2$ :: 對。點 $(x,y,z)$ 到 $x$ 軸的距離是 $\sqrt{y^2+z^2}$。
- [ ] $x^2+y^2+z^2$ :: 這是到原點的距離平方。沿 $x$ 軸移動不會改變到 $x$ 軸的距離。
- [ ] $\sqrt{y^2+z^2}$ :: 這是距離本身。動能 $\frac12v^2dm$ 裡速率要平方，所以距離也要平方。
:::

## 柱座標與球座標的三重積分 {#s147 14.7}

:::why
機械零件很多是車出來的：軸、飛輪、軸承環、壓力容器的圓筒與半球封頭。它們繞著一根軸轉一圈都一樣。用 $x$、$y$、$z$ 寫上下限會到處是 $\sqrt{a^2-x^2}$，換成配合形狀的座標，上下限常常變成常數。

代價是小塊不再是長方體，體積元素 $dV$ 要乘上一個修正因子。這一節的重點就是那個因子。
:::

:::video 14.7
:::

### 柱座標

柱座標（cylindrical coordinates，也叫圓柱座標）是極座標再加上高度：
$$x=r\cos\theta,\qquad y=r\sin\theta,\qquad z=z$$
反過來，$r^2=x^2+y^2$，$\tan\theta=\frac yx$。$r$ 是到 **$z$ 軸**的距離，不是到原點的距離。

:::predict $r$ 從 $1$ 到 $1.1$，和 $r$ 從 $10$ 到 $10.1$，其他範圍都相同，兩個小塊一樣大嗎？
不一樣。轉同樣的角度，離軸 $10$ 的弧長大約是離軸 $1$ 的十倍。小塊的寬度是 $r\,\Delta\theta$，所以體積裡一定要有 $r$。
:::

最簡單的立體是柱塊：$r_1\le r\le r_2$、$\theta_1\le\theta\le\theta_2$、$z_1\le z\le z_2$。它的三邊大約是 $\Delta r$、$r\,\Delta\theta$、$\Delta z$，所以
$$\Delta V\approx r\,\Delta r\,\Delta\theta\,\Delta z,\qquad dV=r\,dz\,dr\,d\theta$$

精確算也行。底面是扇環，面積是 $\frac12(r_2^2-r_1^2)\Delta\theta=\frac{r_1+r_2}2\,\Delta r\,\Delta\theta$。所以把 $r$ 取成內外半徑的平均，$r\,\Delta r\,\Delta\theta\,\Delta z$ 就是**正確**體積。

:::widget triple_int_cyl 柱座標的小塊
左圖三條粗邊分別是 $\Delta r$（紅）、$r\,\Delta\theta$（綠）、$\Delta z$（紫）。右圖是小塊體積隨 $r$ 的變化。

1. 只改 $r$。$\Delta r$、$\Delta\theta$、$\Delta z$ 都沒變，小塊卻變大，因為綠色的邊變長。
2. 把 $\Delta r$ 縮小。綠色虛線貼近藍線，誤差趨近 $0$。
3. 看紅色虛線，那是漏掉 $r$ 的結果。它是水平線，不管切多細都不會變對，只有在 $r\approx1$ 附近碰巧接近。
:::

公式怎麼來？設 $f$ 在 $Q$ 上連續，$Q$ 在曲面 $z=h_1(x,y)$ 與 $z=h_2(x,y)$ 之間，投影是 $R$。先沿 $z$ 積分，剩下 $R$ 上的二重積分：
$$\iiint_Qf(x,y,z)\,dV=\iint_R\left[\int_{h_1(x,y)}^{h_2(x,y)}f(x,y,z)\,dz\right]dA$$
外面這個二重積分，用 14.3 節的方法換成極座標，$dA=r\,dr\,d\theta$。如果 $R$ 寫成 $\theta_1\le\theta\le\theta_2$、$g_1(\theta)\le r\le g_2(\theta)$，就得到
$$\iiint_Q f(x,y,z)\,dV=\int_{\theta_1}^{\theta_2}\int_{g_1(\theta)}^{g_2(\theta)}\int_{h_1(r\cos\theta,\,r\sin\theta)}^{h_2(r\cos\theta,\,r\sin\theta)}f(r\cos\theta,r\sin\theta,z)\;r\,dz\,dr\,d\theta$$

要改寫的地方有三個：被積函數、三層上下限、$dV$。少改一個就錯。

如果 $R$ 比較適合先固定 $r$，寫成 $r_1\le r\le r_2$、$k_1(r)\le\theta\le k_2(r)$，次序就是 $dz\,d\theta\,dr$，一樣要乘 $r$。

次序可以更換。每積一層，圖形就多一個維度。以 $dr\,d\theta\,dz$ 為例，$r$ 先走，一個點掃成一條徑向線段；$\theta$ 再走，線段掃成扇形；最後 $z$ 走，扇形往上堆成一塊楔形。

::::example ch14/14.7/1 球被偏心圓柱截出的部分
球 $x^2+y^2+z^2=4$ 被圓柱 $r=2\sin\theta$ 截出的立體 $Q$，求體積。

== 步驟
- $r^2+z^2=4\Rightarrow-\sqrt{4-r^2}\le z\le\sqrt{4-r^2}$ :: 用 $x^2+y^2=r^2$ 改寫球面。針從下半球面進去，從上半球面出來。
- $0\le r\le2\sin\theta,\quad0\le\theta\le\pi$ :: $r=2\sin\theta$ 是圓心 $(0,1)$、半徑 $1$ 的圓。$r\ge0$ 需要 $\sin\theta\ge0$，$\theta$ 從 $0$ 到 $\pi$ 就畫完一圈。
- $V=2\int_0^{\pi/2}\int_0^{2\sin\theta}\int_{-\sqrt{4-r^2}}^{\sqrt{4-r^2}}r\,dz\,dr\,d\theta$ :: 立體對 $yz$ 平面左右對稱，只算 $0\le\theta\le\frac\pi2$ 再乘 $2$。這也避開了後面的絕對值。
- $=2\int_0^{\pi/2}\int_0^{2\sin\theta}2r\sqrt{4-r^2}\,dr\,d\theta$ :: 內層是長度 $2\sqrt{4-r^2}$ 乘上 $r$。
- $\int_0^{2\sin\theta}2r\sqrt{4-r^2}\,dr=\left[-\frac23(4-r^2)^{3/2}\right]_0^{2\sin\theta}$ :: 令 $u=4-r^2$，$du=-2r\,dr$。
- $=\frac23\left[8-(4-4\sin^2\theta)^{3/2}\right]=\frac{16}3\left(1-\cos^3\theta\right)$ :: $4-4\sin^2\theta=4\cos^2\theta$，$(4\cos^2\theta)^{3/2}=8\lvert\cos\theta\rvert^3$。$0\le\theta\le\frac\pi2$ 時 $\cos\theta\ge0$，絕對值可以拿掉。
- $V=\frac{32}3\int_0^{\pi/2}\left(1-\cos^3\theta\right)d\theta$ :: 外面還有一個 $2$。
- $\cos^3\theta=\cos\theta\,(1-\sin^2\theta)$ :: 留一個 $\cos\theta$ 給 $du$，令 $u=\sin\theta$。
- $V=\frac{32}3\left[\theta-\sin\theta+\frac{\sin^3\theta}3\right]_0^{\pi/2}=\frac{32}3\left(\frac\pi2-\frac23\right)$ :: 上限代入：$\frac\pi2-1+\frac13$。
- $=\frac{16}9(3\pi-4)\approx9.644$ :: $\frac{32}3\cdot\frac{3\pi-4}6=\frac{16(3\pi-4)}9$。

== 圖形
:::widget triple_int_viv 讓 θ 掃過偏心圓柱
藍色是掃出來的立體，橘色是目前的切面，灰線是球。右圖是俯視的投影。

1. 把 $\theta$ 從小拉到 $90^\circ$。$r$ 的上限 $2\sin\theta$ 從 $0$ 增加到 $2$。
2. 超過 $90^\circ$ 之後 $r$ 的上限又變小，到 $180^\circ$ 圓就畫完。
3. 比較最後兩個數字。把 $\lvert\cos\theta\rvert$ 寫成 $\cos\theta$，在 $90^\circ$ 之後會越差越多。
:::

圓柱碰到球的邊緣只有一點 $(0,2,0)$，另一側通過 $z$ 軸。所以立體在 $z$ 軸上最高（從 $-2$ 到 $2$），在 $(0,2,0)$ 收成一點。

== 驗算與錯法
**大小檢查。** 投影是半徑 $1$ 的圓，面積 $\pi$。鉛直高度最多 $4$，體積上限 $4\pi\approx12.57$。$9.644$ 是平均高度 $3.07$，合理。

**常見錯法一。** 直接從 $0$ 積到 $\pi$，又把 $(\cos^2\theta)^{3/2}$ 寫成 $\cos^3\theta$。$\int_0^\pi\cos^3\theta\,d\theta=0$，答案變成 $\frac{16\pi}3\approx16.76$，比上限 $12.57$ 還大，馬上知道有錯。

**常見錯法二。** $\theta$ 寫成 $0$ 到 $2\pi$。$\theta$ 在 $\pi$ 與 $2\pi$ 之間時 $r=2\sin\theta\lt0$，同一個圓會再走一次。
::::

:::supp 實心圓柱的轉動慣量 $I_z=\frac12MR^2$
均勻圓柱半徑 $R$、高 $h$、密度 $\delta$，繞自己的中心軸轉。柱座標中 $x^2+y^2=r^2$：
$$I_z=\int_0^{2\pi}\int_0^R\int_0^h r^2\cdot\delta\cdot r\,dz\,dr\,d\theta=2\pi\delta h\int_0^Rr^3\,dr=\frac{\pi\delta hR^4}2$$
質量是 $M=\delta\pi R^2h$，代入得 $I_z=\frac12MR^2$。

被積函數的 $r^2$ 來自距離平方，另一個 $r$ 來自 $dV$，合起來是 $r^3$。漏掉後面那個 $r$，結果會是 $\frac{2\pi\delta hR^3}3$，單位變成質量乘長度，不是質量乘長度平方。檢查單位就能抓到這個錯。

代數字：質量 $2$ kg、半徑 $0.1$ m 的圓盤，$I_z=\frac12(2)(0.1)^2=0.01\ \mathrm{kg\,m^2}$。同樣質量全部放在半徑 $0.1$ m 的輪緣，則是 $0.02\ \mathrm{kg\,m^2}$。

管子的內半徑 $a$、外半徑 $R$，把 $r$ 的下限改成 $a$，得到 $I_z=\frac12M(a^2+R^2)$。注意是**相加**：同樣質量的管子比實心軸更難轉動。
:::

### 球座標

球座標（spherical coordinates）用三個數描述一點：

- $\rho$：到**原點**的距離，$\rho\ge0$。
- $\phi$：從**正 $z$ 軸**往下量的角度，$0\le\phi\le\pi$。
- $\theta$：和極座標相同的水平方位角，轉一圈是 $2\pi$。

點到 $z$ 軸的距離是 $r=\rho\sin\phi$，高度是 $z=\rho\cos\phi$，所以
$$x=\rho\sin\phi\cos\theta,\qquad y=\rho\sin\phi\sin\theta,\qquad z=\rho\cos\phi$$
而且 $x^2+y^2+z^2=\rho^2$。

| $\phi$ | 位置 |
|---|---|
| $0$ | 正 $z$ 軸 |
| $\frac\pi4$ | 圓錐 $z=\sqrt{x^2+y^2}$ |
| $\frac\pi2$ | $xy$ 平面 |
| $\frac{3\pi}4$ | 圓錐 $z=-\sqrt{x^2+y^2}$ |
| $\pi$ | 負 $z$ 軸 |

:::warn 符號要看清楚
有些物理和工程課本把 $\theta$ 和 $\phi$ 的角色對調，也有書從 $xy$ 平面往上量仰角。這份講義的 $\phi$ 一律從正 $z$ 軸量起。這裡的 $\rho$ 是距離，不是密度，所以本頁的密度寫成 $\delta$。
:::

小塊的範圍是 $\rho_1\le\rho\le\rho_2$、$\phi_1\le\phi\le\phi_2$、$\theta_1\le\theta\le\theta_2$。三邊各是：

1. 沿半徑往外：$\Delta\rho$。
2. $\phi$ 轉動 $\Delta\phi$，走的是半徑 $\rho$ 的弧：$\rho\,\Delta\phi$。
3. $\theta$ 轉動 $\Delta\theta$，繞 $z$ 軸走。那個圓的半徑不是 $\rho$，是 $\rho\sin\phi$，所以弧長是 $\rho\sin\phi\,\Delta\theta$。

三邊互相垂直，相乘得到
$$\Delta V\approx(\Delta\rho)(\rho\,\Delta\phi)(\rho\sin\phi\,\Delta\theta)=\rho^2\sin\phi\;\Delta\rho\,\Delta\phi\,\Delta\theta$$

:::widget triple_int_sph 球座標的小塊與三個邊長
紅邊是 $\Delta\rho$，紫邊是 $\rho\,\Delta\phi$，綠邊是 $\rho\sin\phi\,\Delta\theta$。綠色的圓是繞 $z$ 軸的圓，半徑 $\rho\sin\phi$。右圖是因子 $\rho^2\sin\phi$ 隨 $\phi$ 的變化。

1. 把 $\phi$ 拉到接近 $0$。綠邊縮短，小塊貼著 $z$ 軸變得很瘦。這就是 $\sin\phi$ 的來源。
2. 把 $\phi$ 拉到 $90^\circ$ 附近，體積最大。繼續拉到 $90^\circ$ 以上，小塊跑到 $xy$ 平面下方，$\sin\phi$ 還是正的。
3. 把 $\Delta\phi=\Delta\theta$ 縮小，三邊相乘和真正體積會靠近。這時剩下的差來自 $\Delta\rho$ 沒有縮小。
4. 把 $\rho$ 加倍。因子變成 $4$ 倍，因為有兩個邊都和 $\rho$ 成正比。
:::

接下來和前面一樣：把 $Q$ 切成許多球座標小塊，只留完全在 $Q$ 裡面的，在每一塊取一點 $P_i$，加起來再讓小塊縮小，取極限：
$$\iiint_Qf\,dV=\lim_{\lVert\Delta\rVert\to0}\sum_{i=1}^nf(P_i)\,\rho_i^2\sin\phi_i\,\Delta\rho_i\,\Delta\phi_i\,\Delta\theta_i$$
$f$ 在 $Q$ 上連續，而且 $\theta_2-\theta_1\le2\pi$（不要繞超過一圈，重複計算）時：
$$\begin{aligned}&\iiint_Q f\,dV=\int_{\theta_1}^{\theta_2}\int_{\phi_1}^{\phi_2}\int_{\rho_1}^{\rho_2}\\&\quad f(\rho\sin\phi\cos\theta,\rho\sin\phi\sin\theta,\rho\cos\phi)\;\rho^2\sin\phi\,d\rho\,d\phi\,d\theta\end{aligned}$$
上下限不一定都是常數。例如平面 $z=2$ 是 $\rho\cos\phi=2$，寫成 $\rho=\frac2{\cos\phi}$。

:::predict 描述整個球，為什麼 $\phi$ 只到 $\pi$，不是 $2\pi$？
$\phi$ 從正 $z$ 軸走到負 $z$ 軸，畫出半個圓。再讓 $\theta$ 繞一圈，這半個圓就掃出整個球。如果 $\phi$ 走到 $2\pi$，每個點會被算兩次，而且 $\sin\phi$ 在後半段是負的，$\int_0^{2\pi}\sin\phi\,d\phi=0$，會算出球的體積是 $0$。
:::

:::widget triple_int_phi φ 的範圍決定立體的形狀
立體在半徑 $3$ 的球裡，夾在圓錐 $\phi=\phi_1$ 和 $\phi=\phi_2$ 之間。右圖是固定 $\theta$ 的剖面，橫軸是到 $z$ 軸的距離 $r$。

1. 從例 2 的 $0$ 到 $45^\circ$ 開始，拉動 $\theta$ 掃過的角度。扇形切片繞 $z$ 軸轉出冰淇淋形。
2. 按「圓錐外」。立體換成 $\phi$ 從 $45^\circ$ 到 $90^\circ$，在圓錐**外面**、$xy$ 平面上方。
3. 比較兩個體積。相加剛好是半球 $18\pi\approx56.55$。
4. 按「整個球」，$\phi$ 到 $180^\circ$ 就填滿了。
:::

:::example ch14/14.7/2 圓錐與球圍成的冰淇淋形
立體 $Q$ 下方是圓錐 $z^2=x^2+y^2$ 的上半部，上方是球面 $x^2+y^2+z^2=9$。求體積。

== 步驟
- $\rho^2=9\Rightarrow\rho=3$ :: 球面方程式的左邊就是 $\rho^2$，$\rho\ge0$ 取正。
- $(x^2+y^2)+z^2=2z^2=9\Rightarrow z=\frac3{\sqrt2}$ :: 交線同時滿足兩個方程式，把 $x^2+y^2$ 換成 $z^2$；上半部取正。
- $\frac3{\sqrt2}=3\cos\phi\Rightarrow\cos\phi=\frac1{\sqrt2}\Rightarrow\phi=\frac\pi4$ :: 用 $z=\rho\cos\phi$ 求圓錐的角度。
- $0\le\rho\le3,\quad0\le\phi\le\frac\pi4,\quad0\le\theta\le2\pi$ :: 立體在圓錐**上方**，也就是包含正 $z$ 軸，所以 $\phi$ 從 $0$ 開始。
- $V=\int_0^{2\pi}\int_0^{\pi/4}\int_0^3\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ :: 體積的被積函數是 $1$，剩下的是 $dV$ 的因子。
- $\int_0^3\rho^2\,d\rho=9$ :: $\frac{27}3$。$\sin\phi$ 當常數提出來。
- $\int_0^{\pi/4}9\sin\phi\,d\phi=9\left[-\cos\phi\right]_0^{\pi/4}=9\left(1-\frac{\sqrt2}2\right)$ :: 下限代入是 $-\cos0=-1$，減掉變成 $+1$。
- $V=2\pi\cdot9\left(1-\frac{\sqrt2}2\right)=9\pi(2-\sqrt2)\approx16.563$ :: 對 $\theta$ 積分乘 $2\pi$。

== 圖形
三層積分依序掃出三種圖形：

1. $\rho$ 從 $0$ 到 $3$：從原點往外的一條線段。
2. $\phi$ 從 $0$ 到 $\frac\pi4$：線段掃成一片扇形。
3. $\theta$ 從 $0$ 到 $2\pi$：扇形繞 $z$ 軸轉成冰淇淋形。

上面的互動圖就是這個立體。

== 驗算與錯法
**用柱座標驗算。** 交線的半徑是 $r=\frac3{\sqrt2}$，圓錐是 $z=r$：
$$V=2\pi\int_0^{3/\sqrt2}\left(\sqrt{9-r^2}-r\right)r\,dr=2\pi\left[-\frac{(9-r^2)^{3/2}}3-\frac{r^3}3\right]_0^{3/\sqrt2}$$
$r=\frac3{\sqrt2}$ 時，$(9-r^2)^{3/2}$ 和 $r^3$ 都是 $\left(\frac92\right)^{3/2}=\frac{27}{2\sqrt2}$，所以
$$V=\frac{2\pi}3\left(27-\frac{27}{\sqrt2}\right)=9\pi(2-\sqrt2)$$
結果相同。

**常見錯法一。** $\phi$ 寫成 $\frac\pi4$ 到 $\frac\pi2$。那是圓錐外面的部分，體積 $9\pi\sqrt2\approx39.99$。

**常見錯法二。** 因子只寫 $\rho^2$，漏掉 $\sin\phi$。會得到 $2\pi\cdot\frac\pi4\cdot9\approx44.41$，已經快要是半球的體積 $18\pi\approx56.55$，太大了。
:::

### 什麼時候選哪一種

| 題目的特徵 | 選 | $dV$ |
|---|---|---|
| 平面圍成，投影是三角形或長方形 | 直角座標 | $dz\,dy\,dx$ |
| 有對稱軸，出現 $x^2+y^2$，邊界是圓柱、拋物面 | 柱座標 | $r\,dz\,dr\,d\theta$ |
| 邊界是以原點為心的球面或頂點在原點的圓錐，出現 $x^2+y^2+z^2$ | 球座標 | $\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ |

常見的面在各座標中的樣子：

| 面 | 直角座標 | 柱座標 | 球座標 |
|---|---|---|---|
| 圓柱 | $x^2+y^2=a^2$ | $r=a$ | $\rho\sin\phi=a$ |
| 球 | $x^2+y^2+z^2=a^2$ | $r^2+z^2=a^2$ | $\rho=a$ |
| 圓錐 | $z=\sqrt{x^2+y^2}$ | $z=r$ | $\phi=\frac\pi4$ |
| 拋物面 | $z=x^2+y^2$ | $z=r^2$ | $\rho\cos\phi=\rho^2\sin^2\phi$ |

最後一列說明拋物面不適合用球座標。目標是讓上下限簡單，最好是常數。猶豫時先試柱座標，球與圓錐用它也做得出來。

:::supp 半球的質心在高度 $\frac38R$
均勻半球 $\rho\le R$、$z\ge0$。由對稱，$\bar x=\bar y=0$，只要算 $\bar z$。取密度 $\delta=1$：
$$\begin{aligned}M_{xy}&=\int_0^{2\pi}\int_0^{\pi/2}\int_0^R(\rho\cos\phi)\,\rho^2\sin\phi\,d\rho\,d\phi\,d\theta\\&=2\pi\cdot\frac{R^4}4\cdot\int_0^{\pi/2}\sin\phi\cos\phi\,d\phi\end{aligned}$$
最後的積分是 $\left[\frac{\sin^2\phi}2\right]_0^{\pi/2}=\frac12$，所以 $M_{xy}=\frac{\pi R^4}4$。體積是 $\frac23\pi R^3$，因此
$$\bar z=\frac{\pi R^4/4}{2\pi R^3/3}=\frac38R$$
比一半低，因為半球下面寬、上面窄，下半部的質量比較多。
:::

:::warn 14.7 最常見的錯
- $dV$ 漏掉 $r$ 或 $\rho^2\sin\phi$。寫式子時先寫 $dV$，再填上下限。
- 分不清 $r$ 和 $\rho$。$r$ 量到 $z$ 軸，$\rho$ 量到原點，$r=\rho\sin\phi$。
- $\phi$ 寫到 $2\pi$，或在圓錐上方的立體從 $\frac\pi4$ 開始。
- 被積函數忘了改寫。$x^2+y^2$ 在球座標是 $\rho^2\sin^2\phi$，不是 $\rho^2$。
- 圓錐角度算反。$z=\sqrt3\,r$ 比較陡，$\tan\phi=\frac rz=\frac1{\sqrt3}$，$\phi=\frac\pi6$，不是 $\frac\pi3$。
:::

:::quiz 14.7
$z=4-x^2-y^2$ 與 $z=0$ 圍成的立體，體積用柱座標怎麼寫？
- [ ] $\displaystyle\int_0^{2\pi}\int_0^2\int_0^{4-r^2}dz\,dr\,d\theta$ :: 上下限都對，但 $dV$ 漏掉 $r$。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^4\int_0^{4-r^2}r\,dz\,dr\,d\theta$ :: $4-r^2=0$ 得 $r=2$，不是 $4$。
- [x] $\displaystyle\int_0^{2\pi}\int_0^2\int_0^{4-r^2}r\,dz\,dr\,d\theta$ :: 對。值是 $2\pi(8-4)=8\pi$。
- [ ] $\displaystyle\int_0^{\pi}\int_0^2\int_0^{4-r^2}r\,dz\,dr\,d\theta$ :: 投影是整個圓盤，$\theta$ 要走 $2\pi$。
:::

:::quiz 14.7
在球座標中，$x^2+y^2$ 等於？
- [ ] $\rho^2$ :: 那是 $x^2+y^2+z^2$。
- [x] $\rho^2\sin^2\phi$ :: 對。到 $z$ 軸的距離是 $r=\rho\sin\phi$，平方就是 $x^2+y^2$。
- [ ] $\rho^2\cos^2\phi$ :: 那是 $z^2$。
- [ ] $\rho^2\sin\phi$ :: 這是 $dV$ 的因子，和 $x^2+y^2$ 無關。
:::

:::quiz 14.7
半徑 $2$ 的球在 $xy$ 平面**下方**的那一半，$\phi$ 的範圍是？
- [ ] $0\le\phi\le\frac\pi2$ :: 這是上半球。$\phi$ 從正 $z$ 軸量起。
- [ ] $-\frac\pi2\le\phi\le0$ :: $\phi$ 不取負值。這是把 $\phi$ 當成從 $xy$ 平面量的仰角。
- [ ] $\pi\le\phi\le2\pi$ :: $\phi$ 最大只到 $\pi$，也就是負 $z$ 軸。
- [x] $\frac\pi2\le\phi\le\pi$ :: 對。從 $xy$ 平面走到負 $z$ 軸。
:::

:::quiz 14.7
計算 $\displaystyle\iiint_Q\sqrt{x^2+y^2+z^2}\,dV$，$Q$ 是單位球。正確的式子是？
- [x] $\displaystyle\int_0^{2\pi}\int_0^\pi\int_0^1\rho^3\sin\phi\,d\rho\,d\phi\,d\theta$ :: 對。被積函數是 $\rho$，乘上 $\rho^2\sin\phi$。值是 $2\pi\cdot2\cdot\frac14=\pi$。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^\pi\int_0^1\rho\,d\rho\,d\phi\,d\theta$ :: 只換了被積函數，$dV$ 的因子不見了。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^\pi\int_0^1\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ :: 這是球的體積，被積函數的 $\rho$ 沒有寫進去。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^{2\pi}\int_0^1\rho^3\sin\phi\,d\rho\,d\phi\,d\theta$ :: $\phi$ 只到 $\pi$。走到 $2\pi$ 會得到 $0$。
:::

:::quiz 14.7
半徑加倍、質量不變的實心圓盤，繞中心軸的轉動慣量變成幾倍？
- [ ] $2$ 倍 :: 距離在積分裡是平方。
- [ ] $16$ 倍 :: 這是**密度**不變的情形，$I_z=\frac{\pi\delta hR^4}2$，此時質量也變成 $4$ 倍。
- [x] $4$ 倍 :: 對。$I_z=\frac12MR^2$，$M$ 固定時和 $R^2$ 成正比。
- [ ] 不變 :: 質量不變，但離軸變遠，轉起來更費力。
:::

## 變數變換與 Jacobian {#s148 14.8}

:::why
斜的平行四邊形區域用 $x$、$y$ 積分，要切成好幾塊。如果能換成新變數 $u$、$v$，讓區域變成矩形，上下限就全部是常數。

有限元素分析的軟體天天在做這件事。零件被切成很多形狀不規則的小元素，軟體把每個元素對應到一個標準正方形，在正方形上積分，再乘上面積的換算倍率。那個倍率就是 Jacobian。
:::

:::video 14.8
:::

### 從單變數的代換看起

單變數積分令 $x=g(u)$，$dx=g'(u)\,du$：
$$\int_a^bf(x)\,dx=\int_c^df(g(u))\,g'(u)\,du,\qquad a=g(c),\ b=g(d)$$
$g'(u)$ 是長度的換算倍率：$u$ 走一小步 $du$，$x$ 走 $g'(u)\,du$。兩個變數時，要找的是**面積**的換算倍率。

設變換 $T$ 把 $uv$ 平面的區域 $S$ 送到 $xy$ 平面的區域 $R$：
$$T(u,v)=(x,y)=(g(u,v),h(u,v))$$
$(u,v)$ 在 $S$ 裡，$(x,y)$ 在 $R$ 裡，$g$、$h$ 有連續的一階偏導數。

$uv$ 平面上的小矩形邊長是 $\Delta u$、$\Delta v$。沿 $u$ 走 $\Delta u$，$(x,y)$ 大約移動 $\left\langle\frac{\partial x}{\partial u},\frac{\partial y}{\partial u}\right\rangle\Delta u$；沿 $v$ 走 $\Delta v$，大約移動 $\left\langle\frac{\partial x}{\partial v},\frac{\partial y}{\partial v}\right\rangle\Delta v$。小矩形變成近似的平行四邊形，面積是這兩個向量的行列式取絕對值。

:::definition 14.5（Jacobian 雅可比）
若 $x=g(u,v)$、$y=h(u,v)$，則 $x$、$y$ 對 $u$、$v$ 的 Jacobian 是
$$\frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}\dfrac{\partial x}{\partial u}&\dfrac{\partial x}{\partial v}\\[2mm]\dfrac{\partial y}{\partial u}&\dfrac{\partial y}{\partial v}\end{vmatrix}=\frac{\partial x}{\partial u}\frac{\partial y}{\partial v}-\frac{\partial y}{\partial u}\frac{\partial x}{\partial v}$$
:::

第一列放 $x$ 的偏導數，第二列放 $y$ 的偏導數；每一行對應一個新變數。

:::predict 變換 $x=2u$、$y=3v$ 把單位正方形變成什麼？面積變成幾倍？
變成寬 $2$、高 $3$ 的長方形，面積是 $6$ 倍。Jacobian 是 $\begin{vmatrix}2&0\\0&3\end{vmatrix}=6$，一致。換成 $x=2u$、$y=-3v$，Jacobian 是 $-6$，圖形上下翻面，面積還是 $6$ 倍。所以算面積要取絕對值。
:::

:::widget triple_int_jac 格子經過變換後的面積比
左邊是 $uv$ 平面的矩形，右邊是變換後的區域。黃色小格一一對應，綠色虛線是用偏導數算出的平行四邊形。左圖可以直接拖曳小格。

1. 例 2、3 的變換是線性的。不管小格在哪裡，面積比都是 $\frac13$。
2. 看紅、紫兩個箭頭。左邊從紅轉到紫是逆時針，右邊變成順時針。這就是 Jacobian 為負的意思。
3. 換成極座標。小格離原點越遠，面積比越大，因為 $\lvert J\rvert=r$。
4. 換成 $u=xy$、$v=x$，把小格邊長縮小，實際面積比會靠近角點的 $\lvert J\rvert=\frac1v$。
:::

:::theorem 14.5（二重積分的變數變換 Change of variables for double integrals）
設 $R$ 是 $xy$ 平面、$S$ 是 $uv$ 平面的鉛直或水平單純區域。$T(u,v)=(g(u,v),h(u,v))$ 把 $S$ 送到 $R$，$g$、$h$ 有連續的一階偏導數，$T$ 除了 $S$ 的邊界外是一對一。若 $f$ 在 $R$ 上連續，$\frac{\partial(x,y)}{\partial(u,v)}$ 在 $S$ 上不為 $0$，則
$$\iint_R f(x,y)\,dx\,dy=\iint_S f(g(u,v),h(u,v))\left\lvert\frac{\partial(x,y)}{\partial(u,v)}\right\rvert du\,dv$$
:::

條件少了會怎樣：

- **一對一。** 如果 $S$ 的兩塊蓋到 $R$ 的同一塊，面積會重複計算。極座標讓 $\theta$ 走 $4\pi$ 就是這種錯。
- **Jacobian 不為 $0$。** 等於 $0$ 表示在那一點附近的線性近似，把小格壓扁成線段或一點，面積倍率的說法就失效了。只在邊界上為 $0$ 不影響積分，例如極座標的 $r=0$。
- **絕對值。** $du\,dv$ 和 $dx\,dy$ 都是正的面積，倍率也必須是正的。單變數不必取絕對值，是因為 $g'\lt0$ 時上下限會跟著顛倒，把負號抵消。

:::strategy 換變數的流程
1. **選 $u$、$v$。** 看邊界：成對的平行線 $ax+by=c_1$、$ax+by=c_2$，就令 $u=ax+by$。或看被積函數中重複出現的式子。
2. **反解** $x$、$y$，用 $u$、$v$ 表示。
3. **算 Jacobian** $\frac{\partial(x,y)}{\partial(u,v)}$，取絕對值。
4. **換邊界。** $R$ 的每一條邊界代入，得到 $S$ 的邊界。
5. **換被積函數**，寫出新的積分。
:::

:::warn 給的是 $u$、$v$ 對 $x$、$y$ 時
題目常常寫 $u=x+y$、$v=x-2y$，直接微分得到的是 $\frac{\partial(u,v)}{\partial(x,y)}$，方向相反。兩種處理方式：

- 先反解出 $x$、$y$，再微分。
- 用倒數：$\displaystyle\frac{\partial(x,y)}{\partial(u,v)}=\frac1{\;\dfrac{\partial(u,v)}{\partial(x,y)}\;}$，最後把 $x$、$y$ 換成 $u$、$v$。

倒數成立的理由很直接：面積從 $xy$ 到 $uv$ 放大 $3$ 倍，反過來就是縮成 $\frac13$。
:::

:::example ch14/14.8/1 極座標的 $r$ 從哪裡來
求變換 $x=r\cos\theta$、$y=r\sin\theta$ 的 Jacobian。

== 步驟
- $\frac{\partial x}{\partial r}=\cos\theta,\quad\frac{\partial x}{\partial\theta}=-r\sin\theta$ :: 新變數是 $r$、$\theta$，扮演 $u$、$v$。對 $r$ 微分時 $\theta$ 當常數。
- $\frac{\partial y}{\partial r}=\sin\theta,\quad\frac{\partial y}{\partial\theta}=r\cos\theta$ :: $\sin\theta$ 的導數是 $\cos\theta$。
- $\frac{\partial(x,y)}{\partial(r,\theta)}=\begin{vmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{vmatrix}$ :: 第一列放 $x$，第二列放 $y$。
- $=r\cos^2\theta-(\sin\theta)(-r\sin\theta)$ :: 主對角線相乘，減去另一條對角線。
- $=r\cos^2\theta+r\sin^2\theta=r$ :: 負負得正，再用 $\cos^2\theta+\sin^2\theta=1$。

== 圖形
$r\theta$ 平面的矩形 $a\le r\le b$、$\alpha\le\theta\le\beta$，變成 $xy$ 平面的扇環。因為 $r\ge0$，$\lvert r\rvert=r$，所以
$$\iint_R f(x,y)\,dA=\iint_S f(r\cos\theta,r\sin\theta)\;r\,dr\,d\theta$$
14.3 用扇環面積得到的 $r$，在這裡是同一個公式的特例。

== 驗算與錯法
**用面積驗算。** 取 $1\le r\le2$、$0\le\theta\le\frac\pi2$。左邊矩形面積是 $\frac\pi2$。右邊四分之一圓環面積是 $\frac14\pi(4-1)=\frac{3\pi}4$。比值 $1.5$ 正好是 $r$ 的平均值，而 $\int_0^{\pi/2}\int_1^2r\,dr\,d\theta=\frac{3\pi}4$。

**常見錯法。** 展開行列式時忘了 $-r\sin\theta$ 的負號，得到 $r\cos^2\theta-r\sin^2\theta=r\cos2\theta$。倍率不可能在 $\theta=\frac\pi4$ 變成 $0$。
:::

:::example ch14/14.8/2 找變換，把平行四邊形變成矩形
$R$ 由 $x-2y=0$、$x-2y=-4$、$x+y=4$、$x+y=1$ 圍成。找一個變換 $T$，把 $uv$ 平面上邊平行座標軸的矩形 $S$ 送到 $R$。

== 步驟
- $u=x+y,\quad v=x-2y$ :: 四條邊界是兩組平行線，各組左邊的式子當一個新變數。
- $u-v=3y\Rightarrow y=\frac13(u-v)$ :: 兩式相減消去 $x$：$(x+y)-(x-2y)=3y$。
- $x=u-y=\frac13(2u+v)$ :: 代回 $x=u-y=u-\frac13u+\frac13v$。
- $T(u,v)=\left(\frac13(2u+v),\ \frac13(u-v)\right)$ :: 題目要的是從 $S$ 到 $R$ 的變換，所以要寫成 $x$、$y$ 用 $u$、$v$ 表示。
- $x+y=1\Rightarrow u=1,\quad x+y=4\Rightarrow u=4$ :: 換邊界。
- $x-2y=0\Rightarrow v=0,\quad x-2y=-4\Rightarrow v=-4$ :: 換邊界。
- $S$：$1\le u\le4,\ -4\le v\le0$ :: 邊平行座標軸的矩形。

== 圖形
四個角點一一對應：

| $(u,v)$ | $(x,y)$ |
|---|---|
| $(1,0)$ | $\left(\frac23,\frac13\right)$ |
| $(4,0)$ | $\left(\frac83,\frac43\right)$ |
| $(4,-4)$ | $\left(\frac43,\frac83\right)$ |
| $(1,-4)$ | $\left(-\frac23,\frac53\right)$ |

線性變換把直線變成直線，所以矩形的邊對應到平行四邊形的邊。上面的互動圖選「例 2、3」就是這個變換。

== 驗算與錯法
**代回驗算。** 取 $(4,-4)$：$x=\frac13(8-4)=\frac43$，$y=\frac13(4+4)=\frac83$。檢查 $x+y=4$、$x-2y=\frac43-\frac{16}3=-4$，都對。

**答案不只一個。** 令 $u=x-2y$、$v=x+y$ 也可以，矩形的兩軸對調而已。

**常見錯法。** 只寫 $u=x+y$、$v=x-2y$ 就停。那是從 $R$ 到 $S$ 的方向，還要反解。
:::

:::example ch14/14.8/3 用變換算二重積分
$R$ 和例題 2 相同。求 $\displaystyle\iint_R3xy\,dA$。

== 步驟
- $x=\frac13(2u+v),\quad y=\frac13(u-v)$ :: 例題 2 的結果。
- $\frac{\partial x}{\partial u}=\frac23,\ \frac{\partial x}{\partial v}=\frac13,\ \frac{\partial y}{\partial u}=\frac13,\ \frac{\partial y}{\partial v}=-\frac13$ :: 都是常數。
- $\frac{\partial(x,y)}{\partial(u,v)}=\left(\frac23\right)\left(-\frac13\right)-\left(\frac13\right)\left(\frac13\right)=-\frac13$ :: 負的，表示圖形翻面。
- $\left\lvert\frac{\partial(x,y)}{\partial(u,v)}\right\rvert=\frac13$ :: 積分用絕對值。
- $3xy=3\cdot\frac{2u+v}3\cdot\frac{u-v}3=\frac{(2u+v)(u-v)}3$ :: 換被積函數。
- $\iint_R3xy\,dA=\int_1^4\int_{-4}^0\frac19\left(2u^2-uv-v^2\right)dv\,du$ :: 乘上 $\frac13$，再展開：$2u^2-2uv+uv-v^2$。
- $=\frac19\int_1^4\left[2u^2v-\frac{uv^2}2-\frac{v^3}3\right]_{-4}^0du$ :: 先對 $v$ 積分，$u$ 當常數。
- $=\frac19\int_1^4\left(8u^2+8u-\frac{64}3\right)du$ :: 上限是 $0$。下限 $v=-4$ 得 $-8u^2-8u+\frac{64}3$，減掉後全部變號。
- $=\frac19\left[\frac83u^3+4u^2-\frac{64}3u\right]_1^4$ :: 逐項積分。
- $=\frac19(168+60-64)=\frac{164}9\approx18.222$ :: $\frac83(64-1)=168$，$4(16-1)=60$，$\frac{64}3(4-1)=64$。

== 不換變數要怎麼做
平行四邊形的左右頂點是 $x=-\frac23$ 和 $x=\frac83$，中間兩個頂點在 $x=\frac23$ 和 $x=\frac43$。用 $dy\,dx$ 要拆成三個積分，上下限分別換三次。換變數之後只剩一個矩形。

$S$ 的面積是 $3\times4=12$，乘上 $\frac13$ 得 $R$ 的面積 $4$。

== 驗算與錯法
**平均值檢查。** $R$ 的面積是 $4$，所以 $3xy$ 的平均值是 $\frac{164}{36}\approx4.556$。中心點對應 $u=2.5$、$v=-2$，也就是 $(x,y)=(1,1.5)$，那裡 $3xy=4.5$，很接近。

**常見錯法一。** 用 $-\frac13$ 沒取絕對值，得到 $-\frac{164}9$。$R$ 大部分在第一象限，$3xy$ 幾乎都是正的，積分不會是負的。

**常見錯法二。** 用 $\frac{\partial(u,v)}{\partial(x,y)}=-3$ 的絕對值 $3$ 當倍率，答案大 $9$ 倍。先確認自己算的是哪一個方向。
:::

:::example ch14/14.8/4 讓被積函數變簡單 [fold]
$R$ 是頂點為 $(0,1)$、$(1,2)$、$(2,1)$、$(1,0)$ 的正方形。求 $\displaystyle\iint_R(x+y)^2\sin^2(x-y)\,dA$。

== 步驟
**換變數**

- $u=x+y,\quad v=x-y$ :: 被積函數只含這兩個組合，而且 $R$ 的邊也剛好和它們平行。
- $x=\frac12(u+v),\quad y=\frac12(u-v)$ :: 兩式相加除以 $2$，相減除以 $2$。
- $\frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}\frac12&\frac12\\\frac12&-\frac12\end{vmatrix}=-\frac14-\frac14=-\frac12$ :: 絕對值是 $\frac12$。

**換邊界**

- $(0,1)$ 到 $(1,2)$：$x-y=-1$ :: 兩個端點的 $x-y$ 都是 $-1$。
- $(1,0)$ 到 $(2,1)$：$x-y=1$ :: 對邊。
- $(0,1)$ 到 $(1,0)$：$x+y=1$ :: 兩個端點的和都是 $1$。
- $(1,2)$ 到 $(2,1)$：$x+y=3$ :: 所以 $1\le u\le3$、$-1\le v\le1$。

**積分**

- $\iint_R(x+y)^2\sin^2(x-y)\,dA=\int_{-1}^1\int_1^3u^2\sin^2v\cdot\frac12\,du\,dv$ :: 上下限都是常數，被積函數是 $u$ 的函數乘 $v$ 的函數。
- $=\frac12\left(\int_1^3u^2\,du\right)\left(\int_{-1}^1\sin^2v\,dv\right)$ :: 矩形上可以拆成兩個單變數積分相乘。
- $\int_1^3u^2\,du=\frac{27-1}3=\frac{26}3$ :: 冪次公式。
- $\int_{-1}^1\sin^2v\,dv=\left[\frac v2-\frac{\sin2v}4\right]_{-1}^1=1-\frac12\sin2$ :: $\sin^2v=\frac{1-\cos2v}2$。上限減下限時兩項都加倍。
- $\frac12\cdot\frac{26}3\left(1-\frac12\sin2\right)=\frac{13}6(2-\sin2)\approx2.363$ :: $\sin2$ 的 $2$ 是弧度，$\sin2\approx0.9093$。

== 圖形
$R$ 是轉了 $45^\circ$ 的正方形，邊長 $\sqrt2$，面積 $2$。$S$ 是邊長 $2$ 的正方形，面積 $4$。面積比 $\frac24=\frac12$，和 Jacobian 的絕對值相同。

例題 3 換變數是為了區域，這一題換變數也幫了被積函數。直接用 $x$、$y$ 展開 $\sin^2(x-y)$ 會非常長。

== 驗算與錯法
**平均值檢查。** $(x+y)^2$ 在 $1$ 到 $9$ 之間，平均 $\frac{13}3\approx4.33$。$\sin^2v$ 在 $-1\le v\le1$ 的平均是 $\frac12\left(1-\frac12\sin2\right)\approx0.273$。乘上面積 $2$：$4.333\times0.2727\times2\approx2.363$，一致。

**常見錯法一。** 把 $S$ 的面積當成和 $R$ 一樣，漏掉 $\frac12$，答案變成 $4.726$。

**常見錯法二。** 計算機用角度模式，$\sin2^\circ\approx0.035$，得到 $4.258$。微積分裡的角一律是弧度。
:::

:::supp 三個變數的 Jacobian，得到 $\rho^2\sin\phi$
三重積分換變數時，倍率是 $3\times3$ 的行列式
$$\frac{\partial(x,y,z)}{\partial(u,v,w)}=\begin{vmatrix}x_u&x_v&x_w\\y_u&y_v&y_w\\z_u&z_v&z_w\end{vmatrix}$$
球座標取 $(u,v,w)=(\rho,\phi,\theta)$，三行分別是

- 對 $\rho$：$\langle\sin\phi\cos\theta,\ \sin\phi\sin\theta,\ \cos\phi\rangle$，長度 $1$。
- 對 $\phi$：$\rho\,\langle\cos\phi\cos\theta,\ \cos\phi\sin\theta,\ -\sin\phi\rangle$，長度 $\rho$。
- 對 $\theta$：$\rho\sin\phi\,\langle-\sin\theta,\ \cos\theta,\ 0\rangle$，長度 $\rho\sin\phi$。

三個向量兩兩垂直，平行六面體就是長方體，體積是三個長度相乘：$1\cdot\rho\cdot\rho\sin\phi=\rho^2\sin\phi$。這正是 14.7 小塊的三個邊長。

柱座標取 $(r,\theta,z)$，$z$ 那一行是 $\langle0,0,1\rangle$，行列式降成例題 1，得到 $r$。
:::

:::warn 14.8 最常見的錯
- 沒有取絕對值，得到負的面積或體積。
- 算成 $\frac{\partial(u,v)}{\partial(x,y)}$，忘了取倒數。
- 只換了被積函數，邊界還是 $x$、$y$ 的。
- 取倒數後留下 $x$、$y$ 沒換掉。新的積分裡只能有 $u$、$v$。
:::

:::quiz 14.8
$x=3u+v$、$y=u-2v$。面積換算倍率是多少？
- [ ] $-7$ :: 行列式是 $-7$，但面積倍率要取絕對值。
- [ ] $\frac17$ :: 這是反方向的倍率。題目已經把 $x$、$y$ 寫成 $u$、$v$ 的函數，不用取倒數。
- [ ] $5$ :: 把行列式寫成 $\lvert3(-2)+1\cdot1\rvert$ 了，中間應該是減號。
- [x] $7$ :: 對。$3\cdot(-2)-1\cdot1=-7$，絕對值 $7$。
:::

:::quiz 14.8
令 $u=x+2y$、$v=x-y$。$\left\lvert\frac{\partial(x,y)}{\partial(u,v)}\right\rvert$ 是？
- [ ] $3$ :: 這是 $\left\lvert\frac{\partial(u,v)}{\partial(x,y)}\right\rvert$，還要取倒數。
- [x] $\frac13$ :: 對。$\frac{\partial(u,v)}{\partial(x,y)}=1\cdot(-1)-1\cdot2=-3$，倒數的絕對值是 $\frac13$。
- [ ] $-\frac13$ :: 絕對值不會是負的。
- [ ] $1$ :: 把行列式算成 $-1+2$。第二項是減去 $1\cdot2$。
:::

:::quiz 14.8
區域由 $xy=1$、$xy=4$、$y=x$、$y=4x$ 在第一象限圍成。哪一組變數能把它變成矩形？
- [ ] $u=x+y,\ v=x-y$ :: 邊界裡沒有這兩個組合，換完還是曲線。
- [ ] $u=x,\ v=y$ :: 等於沒有換。
- [x] $u=xy,\ v=\frac yx$ :: 對。邊界變成 $u=1$、$u=4$、$v=1$、$v=4$。
- [ ] $u=x^2+y^2,\ v=\frac yx$ :: $v$ 可以，但 $xy=1$ 不是 $u$ 的常數曲線。
:::

## 考古題練習 {#exams}

下面是公開考卷裡這四節的題目。考得最多的是曲面面積，以及圓錐、球、拋物面圍成的體積。先自己畫圖、寫上下限，再看解答。

### 曲面面積

:::exam c2-2026-q2-8 平面在長方形上方

== 步驟
- $f_x=2,\quad f_y=3$ :: 平面的偏導數是常數。
- $\sqrt{1+2^2+3^2}=\sqrt{14}$ :: 面積放大倍率。
- $S=\int_0^1\int_0^2\sqrt{14}\,dy\,dx$ :: 題目要求列式：$x$ 從 $0$ 到 $1$，$y$ 從 $0$ 到 $2$。
- $=\sqrt{14}\cdot2=2\sqrt{14}\approx7.483$ :: 常數乘上長方形面積 $1\times2$。

== 驗算與錯法
**驗算。** 這塊平面是由 $\langle1,0,2\rangle$、$\langle0,2,6\rangle$ 張出的平行四邊形。外積是 $\langle0\cdot6-2\cdot2,\ 2\cdot0-1\cdot6,\ 1\cdot2-0\rangle=\langle-4,-6,2\rangle$，長度 $\sqrt{16+36+4}=\sqrt{56}=2\sqrt{14}$。

**常見錯法。** 算成 $\int_0^1\int_0^2(2x+3y)\,dy\,dx=8$。那是平面底下的體積。
:::

:::exam c2-2026-final-8 平面在第一卦限的部分

== 步驟
- $z=6-2x-3y,\quad z_x=-2,\quad z_y=-3$ :: 先解出 $z$，才能套公式。
- $\sqrt{1+(-2)^2+(-3)^2}=\sqrt{14}$ :: 負號平方後消失。
- 投影：$x\ge0,\ y\ge0,\ 2x+3y\le6$ :: 第一卦限還要 $z\ge0$，由 $6-2x-3y\ge0$ 得到斜邊。
- 三角形頂點 $(0,0)$、$(3,0)$、$(0,2)$，面積 $\frac12\cdot3\cdot2=3$ :: 截距由 $2x=6$、$3y=6$ 得到。
- $S=3\sqrt{14}\approx11.225$ :: 倍率乘底面積。

== 驗算與錯法
**驗算。** 空間中的三角形頂點是 $(3,0,0)$、$(0,2,0)$、$(0,0,6)$。兩邊 $\langle-3,2,0\rangle$、$\langle-3,0,6\rangle$，外積 $\langle12,18,6\rangle$，長度 $\sqrt{504}=6\sqrt{14}$，三角形取一半得 $3\sqrt{14}$。

**常見錯法。** 把方程式的係數 $2$、$3$、$1$ 當成 $f_x$、$f_y$ 之外又多加一個 $1$，寫成 $\sqrt{1+4+9+1}$。解出 $z$ 之後，公式裡只有 $1$、$f_x^2$、$f_y^2$。
:::

:::exam c2-2025-q2-7 又見 $\sec^3\theta$

== 步驟
- $f_x=0,\quad f_y=y$ :: $f$ 沒有 $x$。
- $S=\int_0^3\int_0^3\sqrt{1+y^2}\,dx\,dy$ :: 正方形，先對 $x$ 積分，因為被積函數沒有 $x$。
- $=3\int_0^3\sqrt{1+y^2}\,dy$ :: 內層乘上長度 $3$。
- $y=\tan\theta,\ dy=\sec^2\theta\,d\theta$，$\int\sqrt{1+y^2}\,dy=\int\sec^3\theta\,d\theta$ :: $\sqrt{1+\tan^2\theta}=\sec\theta$。
- $=\frac12\left(\sec\theta\tan\theta+\ln\lvert\sec\theta+\tan\theta\rvert\right)+C$ :: 推導見 14.5 例題 2。考試時要寫出分部積分。
- $=\frac12\left(y\sqrt{1+y^2}+\ln(\sqrt{1+y^2}+y)\right)+C$ :: $\tan\theta=y$，$\sec\theta=\sqrt{1+y^2}$。
- $S=\frac32\left[3\sqrt{10}+\ln(\sqrt{10}+3)\right]\approx16.958$ :: 代入 $y=3$；$y=0$ 時是 $0+\ln1=0$。

== 驗算與錯法
**驗算。** $f$ 不含 $x$，曲面是拋物線 $z=\frac12y^2$ 沿 $x$ 方向拉長 $3$，面積等於弧長乘 $3$。弧長至少是端點 $(0,0)$ 到 $(3,4.5)$ 的直線距離 $\sqrt{29.25}\approx5.408$，乘 $3$ 是 $16.22$，答案比它大一點，合理。

**常見錯法。** 令 $u=1+y^2$。外面沒有 $y$ 可以湊 $du=2y\,dy$，這條路走不通，要用三角代換。
:::

:::exam c2-2025-final-7 積分次序選對，就不必三角代換

== 步驟
- $f_x=2x,\quad f_y=1$ :: 對 $y$ 微分只剩 $1$。
- $\sqrt{1+4x^2+1}=\sqrt{2+4x^2}$ :: 和 14.5 例題 2 相同的倍率。
- $0\le x\le2,\quad0\le y\le x$ :: 三角形的三邊是 $y=0$、$x=2$、$y=x$。
- $S=\int_0^2\int_0^x\sqrt{2+4x^2}\,dy\,dx=\int_0^2x\sqrt{2+4x^2}\,dx$ :: 先對 $y$ 積分，得到一個 $x$，正好拿來湊。
- $u=2+4x^2,\ du=8x\,dx$，$u$ 從 $2$ 到 $18$ :: 上下限一起換。
- $S=\frac18\int_2^{18}\sqrt u\,du=\frac1{12}\left(18^{3/2}-2^{3/2}\right)$ :: $\frac18\cdot\frac23=\frac1{12}$。
- $=\frac1{12}\left(54\sqrt2-2\sqrt2\right)=\frac{52\sqrt2}{12}=\frac{13\sqrt2}3\approx6.128$ :: $18^{3/2}=18\cdot3\sqrt2$，$2^{3/2}=2\sqrt2$。

== 驗算與錯法
**驗算。** 三角形面積是 $2$，平均倍率 $\frac{6.128}2\approx3.06$。倍率在 $x=0$ 是 $1.41$，在 $x=2$ 是 $4.24$，$3.06$ 在中間偏大，因為三角形右側比較寬。

**常見錯法。** 改成先對 $x$ 積分，內層變成 $\int_y^2\sqrt{2+4x^2}\,dx$，又回到 $\sec^3\theta$。先看哪個次序能產生需要的因子。
:::

:::exam c2-2024-q2-6 馬鞍面

== 步驟
- $f_x=y,\quad f_y=x$ :: $xy$ 對 $x$ 微分得 $y$。
- $\sqrt{1+y^2+x^2}=\sqrt{1+r^2}$ :: 剛好是 $x^2+y^2$，區域又是圓盤，用極座標。
- $S=\int_0^{2\pi}\int_0^3\sqrt{1+r^2}\;r\,dr\,d\theta$ :: 半徑 $3$，別忘了 $r$。
- $\int_0^3r\sqrt{1+r^2}\,dr=\left[\frac13(1+r^2)^{3/2}\right]_0^3=\frac{10\sqrt{10}-1}3$ :: 令 $u=1+r^2$，$r\,dr=\frac12du$，$\frac12\cdot\frac23=\frac13$。
- $S=\frac{2\pi}3\left(10\sqrt{10}-1\right)\approx64.14$ :: 乘 $2\pi$。

== 驗算與錯法
**驗算。** 底面積 $9\pi\approx28.27$，平均倍率 $\frac{64.14}{28.27}\approx2.27$，在 $1$（中心）和 $\sqrt{10}\approx3.16$（邊緣）之間。

**常見錯法。** 把 $f=xy$ 先換成 $r^2\sin\theta\cos\theta$，再用 $\sqrt{1+f_r^2+f_\theta^2}$。公式裡的偏導數是對 $x$、$y$，要先微分再換座標。
:::

:::exam c2-2024-final-7 開口向下的拋物面

== 步驟
- $f_x=-2x,\quad f_y=-2y$ :: 常數 $25$ 消失。
- $\sqrt{1+4x^2+4y^2}=\sqrt{1+4r^2}$ :: 和 14.5 例題 3 相同，只是區域變大。
- $S=\int_0^{2\pi}\int_0^5\sqrt{1+4r^2}\;r\,dr\,d\theta$ :: $x^2+y^2\le25$ 的半徑是 $5$。
- $\int_0^5r\sqrt{1+4r^2}\,dr=\frac1{12}\left[(1+4r^2)^{3/2}\right]_0^5=\frac{101\sqrt{101}-1}{12}$ :: $u=1+4r^2$，$r\,dr=\frac18du$；$r=5$ 時 $u=101$。
- $S=\frac\pi6\left(101\sqrt{101}-1\right)\approx530.95$ :: $\frac{2\pi}{12}=\frac\pi6$。

== 驗算與錯法
**驗算。** 山頂高度 $25$，底部半徑 $5$。換成同樣頂點與底圓的直圓錐，側面積是 $\pi\cdot5\cdot\sqrt{5^2+25^2}\approx400.5$。拋物面比圓錐鼓，面積較大，$530.95$ 合理。

**常見錯法。** 看到 $25$ 和球面例題混在一起，用了 $\frac5{\sqrt{25-r^2}}$。先確認 $f$ 有沒有根號。
:::

### 三重積分

:::exam c2-2026-final-9 先找投影

== 步驟
- $0\le z\le2-y$ :: 沿 $z$ 方向，從 $z=0$ 進去，從斜平面 $z=2-y$ 出來。
- 投影的邊界：$y=2x^2$ 和 $y=2$ :: 柱面 $y=2x^2$ 是鉛直面，直接投影成拋物線。頂面碰到底面：$2-y=0$ 得 $y=2$。
- $2x^2=2\Rightarrow x=\pm1$ :: 拋物線和直線的交點。
- $V=\int_{-1}^1\int_{2x^2}^2\int_0^{2-y}dz\,dy\,dx$ :: 固定 $x$，$y$ 從拋物線走到直線。
- $\int_{2x^2}^2(2-y)\,dy=\left[2y-\frac{y^2}2\right]_{2x^2}^2=2-4x^2+2x^4$ :: 上限 $4-2=2$；下限 $4x^2-2x^4$。
- $V=\int_{-1}^1\left(2-4x^2+2x^4\right)dx=2\left(2-\frac43+\frac25\right)$ :: 偶函數，算一半乘 $2$。
- $=\frac{32}{15}\approx2.133$ :: $\frac{30-20+6}{15}=\frac{16}{15}$，乘 $2$。

== 驗算與錯法
**換次序驗算。** 用 $dz\,dx\,dy$：$V=\int_0^2 2\sqrt{\frac y2}\,(2-y)\,dy=\sqrt2\int_0^2\left(2y^{1/2}-y^{3/2}\right)dy$。$\int_0^2 2y^{1/2}dy=\frac{8\sqrt2}3$，$\int_0^2y^{3/2}dy=\frac{8\sqrt2}5$，差是 $\frac{16\sqrt2}{15}$，乘 $\sqrt2$ 得 $\frac{32}{15}$。14.6 的互動圖就是這個立體。

**常見錯法。** 漏掉 $y=2$，以為 $y$ 沒有上限。題目沒有直接寫 $y=2$，它來自斜平面碰到 $z=0$。
:::

:::exam c2-2025-final-8 圓柱被斜平面切出的楔形

== 步驟
- $0\le z\le y$ :: 從 $z=0$ 進去，從平面 $z=y$ 出來。第一卦限 $y\ge0$，所以上限不小於下限。
- 投影：$0\le x\le1,\ 0\le y\le\sqrt{1-x^2}$ :: 圓柱是鉛直面，投影是第一象限的四分之一單位圓。
- $V=\int_0^1\int_0^{\sqrt{1-x^2}}\int_0^ydz\,dy\,dx$ :: 列式。
- $=\int_0^1\int_0^{\sqrt{1-x^2}}y\,dy\,dx=\int_0^1\frac{1-x^2}2\,dx$ :: $\frac{y^2}2$ 代入上限，根號消失。
- $=\frac12\left(1-\frac13\right)=\frac13$ :: 逐項積分。

== 驗算與錯法
**用柱座標驗算。** $V=\int_0^{\pi/2}\int_0^1(r\sin\theta)\,r\,dr\,d\theta=\frac13\left[-\cos\theta\right]_0^{\pi/2}=\frac13$。

**常見錯法。** 把 $z=y$ 當成 $z$ 的下限。取點 $(0,\frac12,\frac14)$，它在底面上方、斜面下方，在立體裡面，所以 $z\le y$。
:::

:::exam c2-2024-final-5b 照次序積就會消掉

== 步驟
- $\int_0^{1/y}\sin y\,dz=\frac{\sin y}y$ :: 對 $z$ 積分時 $\sin y$ 是常數，乘上長度 $\frac1y$。
- $\int_0^{y/2}\frac{\sin y}y\,dx=\frac{\sin y}y\cdot\frac y2=\frac12\sin y$ :: 被積函數沒有 $x$，乘上長度 $\frac y2$，$y$ 剛好約掉。
- $\int_0^{\pi/4}\frac12\sin y\,dy=\frac12\left[-\cos y\right]_0^{\pi/4}$ :: 最外層。
- $=\frac12\left(1-\frac{\sqrt2}2\right)=\frac12-\frac{\sqrt2}4\approx0.146$ :: $\cos\frac\pi4=\frac{\sqrt2}2$。

== 驗算與錯法
**驗算。** $\frac12\sin y$ 從 $0$ 增加到 $\frac{\sqrt2}4\approx0.354$，區間長 $0.785$。用三角形估計，$\frac12\times0.785\times0.354\approx0.139$。$\sin y$ 的曲線往上凸，實際值稍大，$0.146$ 合理。

**補充。** $y\to0^+$ 時 $\frac1y\to\infty$，立體往上無限延伸。但同時 $x$ 的寬度縮成 $0$，被積函數也趨近 $0$，所以積分是有限值。

**常見錯法。** 卡在 $\int\frac{\sin y}y\,dy$。這個次序是先對 $x$ 積分，還沒輪到 $y$。
:::

:::exam c2-2024-final-8 換次序，讓 $\cos(x^3-1)$ 積得出來

== 步驟
- 對 $z$：$\int_0^1z\,dz=\frac12$ :: $z$ 的範圍是常數，可以先單獨處理。
- $\int\cos(x^3-1)\,dx$ 沒有初等的反導函數 :: 所以不能先對 $x$ 積分，要讓 $y$ 先積。
- 原來的範圍：$0\le y\le2,\ \frac y2\le x\le1$ :: 三角形，三條邊是 $y=0$、$x=1$、$y=2x$。
- 改寫：$0\le x\le1,\ 0\le y\le2x$ :: 固定 $x$，$y$ 從 $0$ 走到直線 $y=2x$。
- $\int_0^{2x}y\cos(x^3-1)\,dy=2x^2\cos(x^3-1)$ :: $\frac{y^2}2$ 代入 $2x$ 得 $2x^2$。
- $\frac12\int_0^12x^2\cos(x^3-1)\,dx=\frac13\left[\sin(x^3-1)\right]_0^1$ :: 令 $u=x^3-1$，$du=3x^2dx$，$x^2dx=\frac13du$。
- $=\frac13\left(0-\sin(-1)\right)=\frac13\sin1\approx0.280$ :: 正弦是奇函數，$-\sin(-1)=\sin1$。

== 驗算與錯法
**大小檢查。** 在 $0\le x\le1$，$-1\le x^3-1\le0$，$\cos$ 介於 $\cos1\approx0.540$ 和 $1$ 之間。若把 $\cos$ 換成 $1$，積分是 $\frac12\int_0^12x^2dx=\frac13$。答案應該在 $0.180$ 和 $0.333$ 之間，$0.280$ 符合。

**常見錯法。** 下限代入時寫 $\sin(0-1)=0$。$x=0$ 時 $u=-1$，不是 $0$。
:::

### 柱座標與球座標

:::exam c2-2026-q2-10 拋物面下方

== 步驟
- $9-r^2=0\Rightarrow r=3$ :: 拋物面碰到 $xy$ 平面的圓，就是投影的邊緣。
- $V=\int_0^{2\pi}\int_0^3\int_0^{9-r^2}r\,dz\,dr\,d\theta$ :: $dV=r\,dz\,dr\,d\theta$。
- $\int_0^{9-r^2}r\,dz=9r-r^3$ :: $r$ 對 $z$ 是常數。
- $\int_0^3(9r-r^3)\,dr=\frac{81}2-\frac{81}4=\frac{81}4$ :: $\frac{9r^2}2$ 和 $\frac{r^4}4$ 代入 $3$。
- $V=2\pi\cdot\frac{81}4=\frac{81\pi}2\approx127.23$ :: 對 $\theta$ 積分。

== 驗算與錯法
**驗算。** 拋物面體的體積是外接圓柱的一半：$\frac12\cdot\pi(3)^2\cdot9=\frac{81\pi}2$。

**常見錯法。** 漏掉 $r$，得到 $2\pi\int_0^3(9-r^2)\,dr=36\pi\approx113.1$。數字看起來也合理，所以要靠寫 $dV$ 的習慣來避免。
:::

:::exam c2-2026-final-7d 斜平面當頂

== 步驟
- $y=2z\Rightarrow z=\frac y2=\frac{r\sin\theta}2$ :: 頂面是斜平面，換成柱座標。
- $0\le\theta\le\frac\pi2,\ 0\le r\le2,\ 0\le z\le\frac{r\sin\theta}2$ :: 第一卦限，圓柱半徑 $2$。
- $V=\int_0^{\pi/2}\int_0^2\frac{r\sin\theta}2\cdot r\,dr\,d\theta$ :: 內層的高度乘上 $dV$ 的 $r$。
- $\int_0^2\frac{r^2}2\,dr=\frac43$ :: $\frac12\cdot\frac83$。
- $V=\frac43\int_0^{\pi/2}\sin\theta\,d\theta=\frac43$ :: $\int_0^{\pi/2}\sin\theta\,d\theta=1$。

== 驗算與錯法
**用直角座標驗算。** $V=\int_0^2\int_0^{\sqrt{4-x^2}}\frac y2\,dy\,dx=\int_0^2\frac{4-x^2}4\,dx=2-\frac23=\frac43$。

**常見錯法。** 把 $y=2z$ 解成 $z=2y$，答案變成 $4$ 倍。代一點檢查：$y=2$ 時 $z=1$。
:::

:::exam c2-2026-final-10 先把圓錐換成角度

== 步驟
- $\rho=4$ :: 球面 $x^2+y^2+z^2=16$。
- $3z^2=x^2+y^2\Rightarrow3\rho^2\cos^2\phi=\rho^2\sin^2\phi$ :: 代入 $z=\rho\cos\phi$、$x^2+y^2=\rho^2\sin^2\phi$。
- $\tan^2\phi=3\Rightarrow\tan\phi=\sqrt3\Rightarrow\phi=\frac\pi3$ :: 上半部 $0\le\phi\le\frac\pi2$，正切取正。
- $0\le\rho\le4,\ 0\le\phi\le\frac\pi3,\ 0\le\theta\le2\pi$ :: 在圓錐上方，包含正 $z$ 軸，$\phi$ 從 $0$ 開始。
- $V=\int_0^{2\pi}\int_0^{\pi/3}\int_0^4\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ :: 三層都是常數，可以拆成三個積分相乘。
- $=2\pi\cdot\left[-\cos\phi\right]_0^{\pi/3}\cdot\frac{64}3$ :: $-\frac12+1=\frac12$。
- $=2\pi\cdot\frac12\cdot\frac{64}3=\frac{64\pi}3\approx67.02$ :: 完成。

== 驗算與錯法
**用柱座標驗算。** 圓錐是 $z=\frac r{\sqrt3}$，交線在 $r=4\sin\frac\pi3=2\sqrt3$：
$$V=2\pi\int_0^{2\sqrt3}\left(\sqrt{16-r^2}-\frac r{\sqrt3}\right)r\,dr=2\pi\left(\frac{56}3-8\right)=\frac{64\pi}3$$

**常見錯法。** 把 $\tan\phi$ 寫成 $\frac zr=\frac1{\sqrt3}$，得到 $\frac\pi6$。$\phi$ 從 $z$ 軸量起，$\tan\phi=\frac rz$。這個圓錐比 $45^\circ$ 扁，角度要大於 $\frac\pi4$。
:::

:::exam c2-2025-q2-6c 直接計算（2024 年小考二 5(c) 同題）

== 步驟
- $\int_0^{6-r}rz\,dz=\frac r2(6-r)^2$ :: $r$ 對 $z$ 是常數，$\frac{z^2}2$ 代入上限。
- $=\frac12\left(r^3-12r^2+36r\right)$ :: $(6-r)^2=36-12r+r^2$，再乘 $r$。
- $\int_0^6\frac12\left(r^3-12r^2+36r\right)dr=\frac12\left[\frac{r^4}4-4r^3+18r^2\right]_0^6$ :: 逐項積分。
- $=\frac12(324-864+648)=54$ :: $\frac{6^4}4=324$，$4\cdot216=864$，$18\cdot36=648$。
- $54\cdot\frac\pi4=\frac{27\pi}2\approx42.41$ :: 沒有 $\theta$，乘上區間長度 $\frac\pi4$。

== 驗算與錯法
**驗算。** 換一種展開。令 $s=6-r$，$\int_0^6\frac12(6-s)s^2ds=\frac12\left(2\cdot216-\frac{1296}4\right)=\frac12(432-324)=54$。

**常見錯法。** 被積函數已經有一個 $r$，又再乘一個 $r$。題目給的是寫好的逐次積分，$rz$ 裡的 $r$ 就是 $dV$ 的那個，對應的函數是 $f=z$。
:::

:::exam c2-2025-q2-8 圓錐上方、球面下方

== 步驟
- $\rho=6$ :: 球面。
- $z=\sqrt{x^2+y^2}\Rightarrow\cos\phi=\sin\phi\Rightarrow\phi=\frac\pi4$ :: 兩邊除以 $\rho$。
- $V=\int_0^{2\pi}\int_0^{\pi/4}\int_0^6\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ :: 立體包含正 $z$ 軸。
- $\int_0^6\rho^2d\rho=72$ :: $\frac{216}3$。
- $\int_0^{\pi/4}\sin\phi\,d\phi=1-\frac{\sqrt2}2$ :: $-\cos\frac\pi4+\cos0$。
- $V=2\pi\cdot72\left(1-\frac{\sqrt2}2\right)=72\pi(2-\sqrt2)\approx132.50$ :: $144\pi\left(1-\frac{\sqrt2}2\right)$。

== 驗算與錯法
**用柱座標驗算。** 交線：$r=\sqrt{36-r^2}\Rightarrow r=3\sqrt2$。
$$\begin{aligned}V&=2\pi\int_0^{3\sqrt2}r\left(\sqrt{36-r^2}-r\right)dr\\&=2\pi\left[(72-18\sqrt2)-18\sqrt2\right]\\&=72\pi(2-\sqrt2)\end{aligned}$$

**用比例驗算。** 和 14.7 例題 2 形狀相同，半徑從 $3$ 變成 $6$，體積變 $8$ 倍：$8\times9\pi(2-\sqrt2)=72\pi(2-\sqrt2)$。

**常見錯法。** 柱座標把 $r$ 的上限寫成 $6$。圓錐和球在 $r=3\sqrt2$ 就碰在一起，再往外圓錐比球還高。
:::

:::exam c2-2025-final-9 橢球的上半

== 步驟
- $z=\sqrt{27-3x^2-3y^2}=\sqrt{27-3r^2}$ :: 解出 $z$，取上半。
- $27-3r^2=0\Rightarrow r=3$ :: 碰到 $xy$ 平面的圓。
- $V=\int_0^{2\pi}\int_0^3\int_0^{\sqrt{27-3r^2}}r\,dz\,dr\,d\theta$ :: 有對稱軸但不是球，用柱座標。
- $\int_0^3r\sqrt{27-3r^2}\,dr=\left[-\frac19(27-3r^2)^{3/2}\right]_0^3$ :: $u=27-3r^2$，$r\,dr=-\frac16du$，$\frac16\cdot\frac23=\frac19$。
- $=\frac19\cdot27^{3/2}=\frac19\cdot81\sqrt3=9\sqrt3$ :: $27^{3/2}=27\cdot3\sqrt3$。
- $V=18\sqrt3\,\pi\approx97.95$ :: 乘 $2\pi$。

== 驗算與錯法
**驗算。** 橢球半軸是 $3$、$3$、$3\sqrt3$，半個橢球 $\frac23\pi\cdot3\cdot3\cdot3\sqrt3=18\sqrt3\,\pi$。

**常見錯法。** 以為是球，用 $\rho=\sqrt{27}$。$z^2$ 的係數是 $1$，$x^2$、$y^2$ 的係數是 $3$，左邊不是 $3\rho^2$。
:::

:::exam c2-2024-q2-7 從直角座標的範圍認出圓錐

== 步驟
- $-1\le x\le1,\ -\sqrt{1-x^2}\le y\le\sqrt{1-x^2}$ :: 這是單位圓盤，寫成 $0\le r\le1$、$0\le\theta\le2\pi$。
- $\sqrt{x^2+y^2}\le z\le1\Rightarrow r\le z\le1$ :: 圓錐面在下，水平面 $z=1$ 在上。
- $\iiint_Q(x^2+y^2)\,dV=\int_0^{2\pi}\int_0^1\int_r^1r^2\cdot r\,dz\,dr\,d\theta$ :: 被積函數給 $r^2$，$dV$ 給 $r$，合起來 $r^3$。
- $\int_r^1r^3\,dz=r^3(1-r)=r^3-r^4$ :: 乘上長度 $1-r$。
- $\int_0^1(r^3-r^4)\,dr=\frac14-\frac15=\frac1{20}$ :: 逐項積分。
- $2\pi\cdot\frac1{20}=\frac\pi{10}\approx0.314$ :: 對 $\theta$ 積分。

== 驗算與錯法
**換次序驗算。** 先對 $r$ 積分：$0\le z\le1$、$0\le r\le z$，$2\pi\int_0^1\frac{z^4}4dz=\frac{2\pi}{20}=\frac\pi{10}$。

**物理意義。** 這是密度 $1$ 的實心圓錐繞 $z$ 軸的轉動慣量。圓錐質量是體積 $\frac\pi3$，圓錐的公式 $\frac3{10}MR^2=\frac3{10}\cdot\frac\pi3=\frac\pi{10}$，一致。

**常見錯法。** 寫成 $r^2\,dz\,dr\,d\theta$，漏掉 $dV$ 的 $r$，得到 $2\pi\left(\frac13-\frac14\right)=\frac\pi6$。
:::

### 變數變換

:::exam c2-2025-q2-9 給的是 $u$、$v$ 對 $x$、$y$

== 步驟
**換變數**

- $u=xy,\quad v=x$ :: 邊界是 $xy=1$、$xy=3$、$x=1$、$x=e$，正好兩組。
- $x=v,\quad y=\frac uv$ :: 反解：$y=\frac ux=\frac uv$。
- $\frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}0&1\\\frac1v&-\frac u{v^2}\end{vmatrix}=-\frac1v$ :: $0\cdot\left(-\frac u{v^2}\right)-\frac1v\cdot1$。
- $\left\lvert-\frac1v\right\rvert=\frac1v$ :: $1\le v\le e$，$v$ 是正的。
- $1\le u\le3,\quad1\le v\le e$ :: 矩形。
- $\ln(x^2y+x)=\ln\left(x(xy+1)\right)=\ln v+\ln(u+1)$ :: 先提出 $x$，再用對數律拆開。

**積分**

- $V=\int_1^e\int_1^3\frac{\ln(u+1)+\ln v}v\,du\,dv$ :: 被積函數是正的，所以積分就是體積。
- $\int_1^3\ln(u+1)\,du=\left[(u+1)\ln(u+1)-u\right]_1^3$ :: 分部積分，微分右邊可以檢查。
- $=(4\ln4-3)-(2\ln2-1)=6\ln2-2$ :: $4\ln4=8\ln2$。
- $\int_1^3\ln v\,du=2\ln v$ :: $\ln v$ 對 $u$ 是常數。
- $V=\int_1^e\frac{6\ln2-2+2\ln v}v\,dv$ :: 內層的兩項合併。
- $=\left[(6\ln2-2)\ln v+(\ln v)^2\right]_1^e$ :: $\int\frac{dv}v=\ln v$，$\int\frac{2\ln v}v\,dv=(\ln v)^2$。
- $=6\ln2-2+1=6\ln2-1\approx3.159$ :: $\ln e=1$，$\ln1=0$。

== 用倒數求 Jacobian
不反解，直接微分 $u=xy$、$v=x$：
$$\frac{\partial(u,v)}{\partial(x,y)}=\begin{vmatrix}y&x\\1&0\end{vmatrix}=-x$$
取倒數得 $-\frac1x$，再把 $x$ 換成 $v$，是 $-\frac1v$，和反解的結果相同。兩種方法最後都要取絕對值。

== 驗算與錯法
**不用 Jacobian 驗算。** 直接寫 $\int_1^e\int_{1/x}^{3/x}\ln(x^2y+x)\,dy\,dx$。固定 $x$，令 $t=xy$，$dy=\frac{dt}x$，得 $\int_1^e\frac1x\int_1^3\left[\ln x+\ln(t+1)\right]dt\,dx$，就是同一個積分。

**常見錯法一。** 沒取絕對值，體積變成 $1-6\ln2\lt0$。

**常見錯法二。** 把 $\frac{\partial(u,v)}{\partial(x,y)}$ 的絕對值 $x=v$ 當成倍率，寫成乘 $v$ 而不是除以 $v$。
:::

## 建議習題 {#homework}

課本：Larson《Calculus》。題目請看課本，這裡只列老師指定的題號。

| 節 | 題號 | 主要練習 |
|---|---|---|
| 14.5 | 5, 11, 13, 19, 35 | 曲面面積 |
| 14.6 | 3, 9, 15, 21, 23, 27, 35, 65 | 逐次積分、上下限、體積 |
| 14.7 | 5, 7, 11, 13, 17, 31, 41, 43 | 柱座標與球座標 |
| 14.8 | 7, 11, 19, 21, 27, 29, 37, 39 | Jacobian 與變數變換 |

第 11 版課本的 14.5 最後一題是 37，不是 35。

## 速查表 {#cheat}

| 題目問什麼 | 做法 | 別忘了 |
|---|---|---|
| 曲面 $z=f(x,y)$ 的面積 | $\displaystyle\iint_R\sqrt{1+f_x^2+f_y^2}\,dA$ | 根號裡的 $1$；答案不小於 $R$ 的面積 |
| 體積 | $\displaystyle\iiint_Q dV$ | 內層看進出的面，外兩層看投影 |
| 質量 | $\displaystyle\iiint_Q\delta\,dV$ | $\delta$ 可以是位置的函數 |
| 質心高度 | $\bar z=\frac{M_{xy}}m$，$M_{xy}=\displaystyle\iiint_Q z\,\delta\,dV$ | 除以質量 |
| 繞 $z$ 軸的轉動慣量 | $\displaystyle\iiint_Q(x^2+y^2)\,\delta\,dV$ | 不出現 $z$ |
| 換變數 | $\displaystyle\iint_S f\left\lvert\frac{\partial(x,y)}{\partial(u,v)}\right\rvert du\,dv$ | 絕對值；方向對不對；邊界要換 |

| 座標 | 換算 | $dV$ | 全範圍 |
|---|---|---|---|
| 直角 | $x$、$y$、$z$ | $dz\,dy\,dx$ | 任意實數 |
| 柱 | $x=r\cos\theta$、$y=r\sin\theta$、$z=z$ | $r\,dz\,dr\,d\theta$ | $r\ge0$、$0\le\theta\le2\pi$ |
| 球 | $x=\rho\sin\phi\cos\theta$、$y=\rho\sin\phi\sin\theta$、$z=\rho\cos\phi$ | $\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ | $\rho\ge0$、$0\le\phi\le\pi$、$0\le\theta\le2\pi$ |

:::quiz 綜合
圓錐 $z=\sqrt{x^2+y^2}$ 與平面 $z=2$ 圍成的實心圓錐，求體積時哪個式子正確？
- [x] $\displaystyle\int_0^{2\pi}\int_0^2\int_r^2r\,dz\,dr\,d\theta$ :: 對。值是 $2\pi\left(4-\frac83\right)=\frac{8\pi}3$，和 $\frac13\pi(2)^2(2)$ 相同。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^2\int_0^rr\,dz\,dr\,d\theta$ :: 這是圓錐**下方**的部分，體積 $\frac{16\pi}3$。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^{\pi/4}\int_0^2\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$ :: 這是球面 $\rho=2$ 當頂的冰淇淋形。平面 $z=2$ 是 $\rho=\frac2{\cos\phi}$。
- [ ] $\displaystyle\int_0^{2\pi}\int_0^2\int_r^2dz\,dr\,d\theta$ :: 漏掉 $dV$ 的 $r$。
:::

:::quiz 綜合
計算 $\displaystyle\iiint_Q z\,dV$，$Q$ 在 $z=0$ 與 $z=\sqrt{9-x^2-y^2}$ 之間。被積函數與 $dV$ 合起來在球座標是？
- [ ] $\rho\cos\phi$ :: 只換了 $z$，沒有乘 $dV$ 的因子。
- [ ] $\rho^3\cos\phi$ :: 少了 $\sin\phi$。
- [ ] $\rho^3\sin^2\phi$ :: 把 $z$ 寫成 $\rho\sin\phi$ 了，那是到 $z$ 軸的距離。
- [x] $\rho^3\sin\phi\cos\phi$ :: 對。$\rho\cos\phi$ 乘上 $\rho^2\sin\phi$。積分值是 $2\pi\cdot\frac{81}4\cdot\frac12=\frac{81\pi}4$。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。

:::cards
- 曲面面積 surface area :: $\iint_R\sqrt{1+f_x^2+f_y^2}\,dA$
- $\sqrt{1+f_x^2+f_y^2}$ 的意義 :: 底面積換成曲面面積的放大倍率，永遠 $\ge1$
- 三重積分 triple integral :: 把 $f$ 乘上小塊體積，全部加起來再取極限
- 內層上下限怎麼找？ :: 沿該方向穿過立體，看從哪個面進、從哪個面出
- 投影怎麼找？ :: 上下兩面相等，消去內層變數；鉛直面直接投影
- 上下限可以含哪些變數？ :: 只能含還沒積掉的變數，最外層一定是常數
- 柱座標的 $dV$ :: $r\,dz\,dr\,d\theta$
- 球座標的 $dV$ :: $\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$
- 球座標的 $\phi$ :: 從正 $z$ 軸量起，$0\le\phi\le\pi$
- $r$ 和 $\rho$ 的關係 :: $r=\rho\sin\phi$；$r$ 量到 $z$ 軸，$\rho$ 量到原點
- 圓錐 $z=\sqrt{x^2+y^2}$ 的球座標 :: $\phi=\frac\pi4$
- 質心 center of mass :: 位置的質量加權平均，$\bar z=M_{xy}/m$
- 轉動慣量 moment of inertia :: 離軸距離平方乘質量的總和，$\tau=I\alpha$
- 實心圓柱繞中心軸 :: $I=\frac12MR^2$
- Jacobian 雅可比 :: 面積換算倍率（帶正負號）的行列式
- 為什麼取絕對值？ :: 負號只表示圖形翻面，面積倍率一定是正的
- 已知 $u,v$ 對 $x,y$ 的式子 :: 先反解，或把 $\frac{\partial(u,v)}{\partial(x,y)}$ 取倒數
- 極座標的 Jacobian :: $r$
:::
