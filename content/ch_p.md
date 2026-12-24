**這一頁讀完，你要能做到**

- 讀懂課堂上的符號：區間、集合、$f(x)$、$\Delta x$、$f\circ g$、$f^{-1}$、弧度。
- 求直線方程式，畫基本圖形，檢查截距與對稱。
- 求函數的定義域與值域，做合成，求反函數。
- 用單位圓說出特殊角的三角函數值，會用和角、倍角公式，會解簡單的三角方程式。
- 避開五個最常見的代數錯誤。

**這一頁給誰。** 高中數學放了一陣子、有點生疏的人。這章是先備複習，幫你在開始第 1 章之前把基礎補齊，沒有課堂錄影。內容從高中程度寫起，不會用到微分和積分。

**怎麼讀。** 不用從頭讀到尾。先做下面的[診斷](#diagnose)，十題大約五到十分鐘。錯哪一題，就去讀那一題指到的小節。全對的話，直接去[極限頁](limits.html)開始第 1 章。

**題號。** 這份講義大部分例題沒有編號。標籤上的 u1、u2 是本站依出現順序加的流水號，旁邊的頁碼可以連到講義原頁。

## 先做診斷 {#diagnose 診斷}

拿一張紙，不要用計算機。每題選一個答案，看回饋。答錯沒有關係，這一節的用途就是找出要補哪裡。

:::quiz 診斷 1：展開
$(3+h)^2-9$ 化簡後是多少？
- [ ] $h^2$ :: 把 $(3+h)^2$ 當成 $9+h^2$，漏掉中間的 $6h$。請讀[五個代數陷阱](#algebra)。2.1 用定義求導數時，每一題都要做這種展開。
- [x] $6h+h^2$ :: 對。$(3+h)^2=9+6h+h^2$，減掉 $9$ 剩 $6h+h^2$。2.1 會一直用到。
- [ ] $6h+h^2-9$ :: 展開後的 $9$ 和後面的 $-9$ 會抵消。請讀[五個代數陷阱](#algebra)，2.1 會用到。
:::

:::quiz 診斷 2：根號與平方
$x=-5$ 時，$\sqrt{x^2}$ 是多少？
- [ ] $-5$ :: 根號代表不是負的那個平方根，答案不會是負數。請讀[陷阱三](#algebra)。3.5 求 $x$ 趨近負無限大的極限時，很容易錯在這裡。
- [ ] $\pm5$ :: $x^2=25$ 有兩個解，可是 $\sqrt{25}$ 是一個數，只有 $5$。請讀[陷阱三](#algebra)，1.3 和 3.5 會用到。
- [x] $5$ :: 對。$\sqrt{(-5)^2}=\sqrt{25}=5$，也就是 $\sqrt{x^2}=|x|$。1.3 和 3.5 會用到。
:::

:::quiz 診斷 3：不等式
$-2x\lt6$ 的解是？
- [x] $x\gt-3$ :: 對。兩邊除以 $-2$，不等號要轉向。代 $x=0$ 檢查：$0\lt6$ 成立，而 $0\gt-3$。3.3 判斷函數遞增遞減時會用到。
- [ ] $x\lt-3$ :: 除以負數時忘了轉向。代 $x=-4$：$-2(-4)=8$，沒有小於 $6$。請讀[陷阱四](#algebra)，3.3 會用到。
- [ ] $x\gt3$ :: $6$ 除以 $-2$ 是 $-3$，負號不見了。請讀[陷阱四](#algebra)，3.3 會用到。
:::

:::quiz 診斷 4：直線
通過 $(1,3)$、斜率是 $2$ 的直線是哪一條？
- [ ] $y=2x+3$ :: 這條通過 $(0,3)$。$3$ 是 $x=1$ 時的高度，不是 $x=0$ 時的。請讀 [P.2](#p2)。2.1 的切線題，最後一步都是寫直線方程式。
- [x] $y=2x+1$ :: 對。$y-3=2(x-1)$，整理得 $y=2x+1$。代 $x=1$ 得 $3$。2.1 的切線題會用到。
- [ ] $y=2x-1$ :: 代 $x=1$ 得 $1$，不是 $3$。大概是移項時正負號弄錯。請讀 [P.2](#p2)，2.1 會用到。
:::

:::quiz 診斷 5：函數記號
$f(x)=x^2-1$，則 $f(x+2)$ 是多少？
- [ ] $x^2+1$ :: 這是 $f(x)+2$。題目是先把 $x$ 加 $2$，再放進 $f$。請讀 [P.3 函數記號](#p3)，2.1 會用到。
- [ ] $x^3+2x^2-x-2$ :: 這是 $f$ 乘上 $(x+2)$。$f(x+2)$ 不是乘法。請讀 [P.3 函數記號](#p3)，2.1 會用到。
- [x] $x^2+4x+3$ :: 對。$(x+2)^2-1=x^2+4x+4-1$。2.1 的差商會用到。
:::

:::quiz 診斷 6：定義域
$f(x)=\frac1{\sqrt{x-2}}$ 的定義域是？
- [ ] $x\ge2$ :: $x=2$ 時分母是 $\sqrt0=0$，不能除。請讀 [P.3 定義域](#p3)。3.6 畫函數圖形，第一步就是定義域。
- [x] $x\gt2$ :: 對。根號裡不能是負的，分母又不能是 $0$，所以 $x-2$ 要大於 $0$。1.4 和 3.6 會用到。
- [ ] $x\ne2$ :: $x=0$ 時根號裡是 $-2$，沒有實數值。請讀 [P.3 定義域](#p3)，3.6 會用到。
:::

:::quiz 診斷 7：合成函數
$f(x)=x+1$，$g(x)=x^2$，則 $f(g(3))$ 是多少？
- [x] $10$ :: 對。從裡面開始：$g(3)=9$，再算 $f(9)=10$。2.4 的連鎖律就是在處理這種一層包一層的函數。
- [ ] $16$ :: 順序反了，這是 $g(f(3))=4^2$。請讀 [P.3 合成函數](#p3comp)，2.4 會用到。
- [ ] $36$ :: 這是 $f(3)\cdot g(3)=4\cdot9$。合成不是相乘。請讀 [P.3 合成函數](#p3comp)，2.4 會用到。
:::

:::quiz 診斷 8：反函數
$f(x)=2x-6$，則 $f^{-1}(x)$ 是？
- [ ] $\frac1{2x-6}$ :: 這是倒數 $\frac1{f(x)}$。右上角的 $-1$ 在這裡表示「反過來做」，不是次方。請讀 [P.3 反函數](#p3inv)，5.3 會用到。
- [ ] $\frac x2+6$ :: 原來是先乘 $2$ 再減 $6$，倒回去要先加 $6$，再把整個除以 $2$。請讀 [P.3 反函數](#p3inv)，5.3 會用到。
- [x] $\frac{x+6}2$ :: 對。$f(5)=4$，而 $\frac{4+6}2=5$，走得回來。5.3 和 5.7 會用到。
:::

:::quiz 診斷 9：特殊角
$\cos\frac{2\pi}3$ 是多少？
- [ ] $\frac12$ :: 這是 $\cos\frac\pi3$。$\frac{2\pi}3$ 是 $120^\circ$，在第二象限，那裡的 $x$ 座標是負的。請讀 [P.4](#p4)，1.3、2.3、4.4 都會用到。
- [x] $-\frac12$ :: 對。$120^\circ$ 和 $x$ 軸夾 $60^\circ$，落在第二象限，所以是 $-\cos60^\circ$。4.4 以後代上下限時天天用。
- [ ] $-\frac{\sqrt3}2$ :: $\frac{\sqrt3}2$ 是 $\sin\frac{2\pi}3$ 的大小，$\sin$ 和 $\cos$ 弄混了。請讀 [P.4](#p4)，4.4 會用到。
:::

:::quiz 診斷 10：三角恆等式
下列哪一個等於 $\sin^2x$？
- [ ] $\sin(x^2)$ :: $\sin^2x$ 是 $(\sin x)^2$，先取 $\sin$ 再平方。請讀 [P.4 公式](#p4id)，2.4 會用到。
- [ ] $1+\cos^2x$ :: 應該是 $1-\cos^2x$，因為 $\sin^2x+\cos^2x=1$。請讀 [P.4 公式](#p4id)，8.3 會用到。
- [x] $\frac{1-\cos2x}2$ :: 對。由 $\cos2x=1-2\sin^2x$ 移項得到。8.3 和 14.3 會一直用到。
- [ ] $\frac{1+\cos2x}2$ :: 這是 $\cos^2x$。代 $x=0$ 檢查：$\sin^20=0$，這個式子卻是 $1$。請讀 [P.4 公式](#p4id)，8.3 會用到。
:::

**看結果。** 錯三題以內，讀對應的小節就好。錯超過一半，建議照順序讀完這一頁，花一個週末，後面會省下很多時間。

| 錯了這題 | 讀這裡 | 後面哪裡會用 |
|---|---|---|
| 1、2、3 | [五個代數陷阱](#algebra) | 1.3、2.1、3.3、3.5 |
| 4 | [P.2 直線](#p2) | [2.1 切線](derivatives.html#tangent)、[3.9 線性近似](optimization.html#differential) |
| 5、6 | [P.3 函數](#p3) | [2.1 差商](derivatives.html#tangent)、[3.6 作圖](optimization.html#sketch) |
| 7 | [P.3 合成函數](#p3comp) | [2.4 連鎖律](derivatives.html#chain)、[4.5 代換積分](integration.html#s45) |
| 8 | [P.3 反函數](#p3inv) | [5.3 反函數](logs_exp.html#inverse)、5.7 反三角函數 |
| 9 | [P.4 三角函數](#p4) | [1.3 三角極限](limits.html#analytic)、[4.4 基本定理](integration.html#s44) |
| 10 | [P.4 三角公式](#p4id) | [8.3 三角積分](techniques.html#trig)、[14.3 極座標積分](double_int.html) |

## 符號與區間 {#notation 先備}

:::why
同學常說「老師講的我懂，黑板上寫的看不懂」。黑板上的符號是縮寫，學會讀就好，沒有新的數學。
:::

### 數的種類

| 記號 | 名稱 | 例子 |
|---|---|---|
| $\mathbb N$ | 正整數（positive integers），也叫自然數 | $1,2,3,\dots$ |
| $\mathbb Z$ | 整數（integers） | $0,\pm1,\pm2,\dots$ |
| $\mathbb Q$ | 有理數（rational numbers），能寫成 $\frac qp$，$p$、$q$ 是整數且 $p\ne0$ | $\frac12$、$-3$、$0.25$ |
| $\mathbb R$ | 實數（real numbers），有理數加上無理數 | $\sqrt2$、$\pi$ 也在裡面 |

每一種都包含前一種：$\mathbb N\subsetneq\mathbb Z\subsetneq\mathbb Q\subsetneq\mathbb R$。這個符號讀作「包含於，而且不相等」。微積分 1 裡，沒有特別說明的數都是實數。

### 集合與常用縮寫

:::definition 集合（Set）
把一些東西收集在一起，就是**集合**。裡面的每一個東西叫**元素**（element）。習慣上集合用大寫 $A,B$，元素用小寫 $a,b$。
:::

集合有三種寫法：

- 直接用文字說：「$A$ 是所有整數的集合」。
- 列出全部成員：$A=\{1,2,3\}$。
- 寫出條件：$A=\{x\mid x\gt2\}$。直線 $\mid$ 讀作「使得」，左邊是東西，右邊是條件。也有人把直線寫成冒號。

| 符號 | 讀法 | 例子 |
|---|---|---|
| $\in$、$\notin$ | 屬於、不屬於 | $2\in\mathbb Z$，$\frac12\notin\mathbb Z$ |
| $\subseteq$、$\supseteq$ | 包含於、包含 | $\mathbb Z\subseteq\mathbb R$ |
| $\not\subseteq$、$\subsetneq$ | 不包含於、包含於但不相等 | $\mathbb Z\subsetneq\mathbb Q$ |
| $\cup$、$\cap$ | 聯集（至少在一個裡）、交集（兩個都在） | $[0,1]\cup[1,2]$ 就是 $[0,2]$ |
| $\because$、$\therefore$ | 因為、所以 | |
| $\forall$ | 對所有 | $\forall x\in\mathbb R,\ x^2\ge0$ |
| $\exists$、$\exists!$ | 存在、恰好存在一個 | $\exists!\,x$ 使 $x+1=0$ |
| s.t. | such that，使得 | |
| $\Rightarrow$、$\iff$ | 推得、互相推得 | $x=2\Rightarrow x^2=4$ |

最後一行要注意方向。$x=2$ 可以推得 $x^2=4$，反過來不行，因為 $x$ 也可能是 $-2$。

:::supp 希臘字母怎麼唸
| 字母 | 唸法 | 字母 | 唸法 | 字母 | 唸法 |
|---|---|---|---|---|---|
| $\alpha$ | alpha | $\theta$ | theta | $\omega$ | omega |
| $\beta$ | beta | $\lambda$ | lambda | $\Gamma$ | 大寫 gamma |
| $\gamma$ | gamma | $\varphi$、$\phi$ | phi | $\Lambda$ | 大寫 lambda |
| $\delta$ | delta | $\psi$ | psi | $\Sigma$ | 大寫 sigma |
| $\varepsilon$ | epsilon | $\sigma$ | sigma | $\Omega$ | 大寫 omega |

本課程最常見的是 $\theta$（角度）、$\Delta$（大寫 delta，表示變化量）、$\varepsilon$ 和 $\delta$（1.2 的極限定義）、$\Sigma$（連加）。
:::

### 區間

**區間**（interval）是數線上連續的一段。圓括號表示端點不算，方括號表示端點算在內。

| 寫法 | 意思 | 名稱 |
|---|---|---|
| $(a,b)$ | $a\lt x\lt b$ | 開區間（open） |
| $[a,b]$ | $a\le x\le b$ | 閉區間（closed） |
| $(a,b]$ | $a\lt x\le b$ | 半開區間（half-open） |
| $[a,b)$ | $a\le x\lt b$ | 半開區間 |
| $(a,\infty)$、$[a,\infty)$ | $x\gt a$、$x\ge a$ | 往右沒有盡頭 |
| $(-\infty,a)$、$(-\infty,a]$ | $x\lt a$、$x\le a$ | 往左沒有盡頭 |
| $(-\infty,\infty)$ | 所有實數 | 就是 $\mathbb R$ |

$\infty$ 讀作無限大。它不是一個數，只表示「沒有盡頭」，所以旁邊一律用圓括號。

:::warn 記號會撞在一起
$(2,5)$ 可以是開區間，也可以是平面上的點。看上下文：「$x\in(2,5)$」是區間，「通過 $(2,5)$」是點。
:::

:::quiz 區間
「$x\le-1$ 或 $x\gt3$」用區間寫是哪一個？
- [ ] $[-1,3)$ :: 這是夾在中間的那一段，大致是題目不要的部分，而且兩個端點的開閉也反了。
- [ ] $(-\infty,-1)\cup[3,\infty)$ :: 端點反了。$-1$ 要算在內，$3$ 不算。
- [x] $(-\infty,-1]\cup(3,\infty)$ :: 對。$-1$ 算在內用方括號，$3$ 不算用圓括號，「或」用聯集 $\cup$。
:::

## 五個代數陷阱 {#algebra 先備}

:::why
微積分算錯，常常不是錯在微積分，是錯在代數。下面五個錯誤有一個共同點：把不能拆的東西拆開了。檢查方法也一樣：**代兩個小數字進去**，兩邊不相等，就不是恆等式。
:::

:::widget ch_p_algebra 代數字抓錯誤
選一組「看起來對」的等式，移動 $a$ 和 $b$，看左右兩邊差多少。每一組都有少數特別的 $a,b$ 會剛好相等，試著找出來。只有在特殊情形才相等的式子，不能拿來化簡。
:::

### 陷阱一：平方不能拆到加號兩邊

$$(a+b)^2=a^2+2ab+b^2\quad\text{不是}\quad a^2+b^2$$

用圖看最清楚。邊長 $a+b$ 的正方形，切成一個 $a\times a$、一個 $b\times b$，還有**兩塊** $a\times b$ 的長方形。忘記的就是那兩塊。

用同樣的方法記住這幾條，由左到右叫展開，由右到左叫**因式分解**（factoring）：

| 公式 | 例子 |
|---|---|
| $(a+b)^2=a^2+2ab+b^2$ | $(x+3)^2=x^2+6x+9$ |
| $(a-b)^2=a^2-2ab+b^2$ | $(x-3)^2=x^2-6x+9$ |
| $a^2-b^2=(a-b)(a+b)$ | $x^2-9=(x-3)(x+3)$ |
| $a^3-b^3=(a-b)(a^2+ab+b^2)$ | $x^3-8=(x-2)(x^2+2x+4)$ |
| $a^3+b^3=(a+b)(a^2-ab+b^2)$ | $x^3+8=(x+2)(x^2-2x+4)$ |

### 陷阱二：根號和分母也不能拆

$$\sqrt{a^2+b^2}\ne a+b,\qquad \frac1{a+b}\ne\frac1a+\frac1b$$

代 $a=3$、$b=4$：$\sqrt{9+16}=5$，可是 $3+4=7$。這就是直角三角形，走斜邊比走兩個直角邊近。再代 $a=b=1$：$\frac1{1+1}=\frac12$，可是 $1+1=2$。

可以拆的是乘法和除法：$a,b\ge0$ 時 $\sqrt{ab}=\sqrt a\sqrt b$。分子也可以拆：$\frac{a+b}c=\frac ac+\frac bc$。

約分只能約**整個分子和整個分母共同的因式**：

| 寫法 | 對不對 | 說明 |
|---|---|---|
| $\frac{x(x+1)}{x}=x+1$ | 對，$x\ne0$ | $x$ 是整個分子的因式 |
| $\frac{x+1}{x}=1$ | 錯 | 分子的 $x$ 後面還有加法。正確是 $1+\frac1x$ |

### 陷阱三：$\sqrt{x^2}=|x|$

**絕對值**（absolute value）$|x|$ 是 $x$ 到 $0$ 的距離，不會是負的：

$$|x|=\begin{cases}x,&x\ge0\\-x,&x\lt0\end{cases}$$

第二行看起來像負的，其實不是。$x=-3$ 時 $-x=3$。

根號 $\sqrt{\ }$ 規定取**不是負的**那個平方根，所以 $\sqrt{(-3)^2}=\sqrt9=3$，不是 $-3$。不管 $x$ 正負都成立的寫法是 $\sqrt{x^2}=|x|$。

另外分清楚兩件事：「$\sqrt9$」是一個數 $3$；「解 $x^2=9$」是找所有平方後等於 $9$ 的數，有兩個，$x=\pm3$。

### 陷阱四：乘或除以負數，不等號要轉向

$2\lt5$，兩邊乘 $-1$ 得到 $-2$ 和 $-5$。$-2$ 在右邊，比較大，所以 $-2\gt-5$。乘以負數等於把數線左右翻過來，大小順序跟著反過來。

$$-2x\lt6\quad\Longrightarrow\quad x\gt-3$$

兩邊同加、同減任何數，或乘除**正數**，方向都不變。不知道正負的東西不能直接乘過去。例如 $\frac1x\lt2$ 不能直接變成 $1\lt2x$，因為 $x$ 可能是負的。

:::predict 解 $x^2\ge1$，答案是 $x\ge1$ 嗎？
不完整。$x=-2$ 時 $x^2=4\ge1$ 也成立。正確是 $x\ge1$ 或 $x\le-1$。

可以這樣想：$x^2\ge1$ 就是 $|x|\ge1$，也就是「離 $0$ 的距離至少是 $1$」。左右兩邊都算。
:::

兩個常用的讀法（$k\gt0$）：

- $|x|\le k$ 就是 $-k\le x\le k$，一段。
- $|x|\ge k$ 就是 $x\le-k$ 或 $x\ge k$，兩段。

二次不等式也可以用**符號表**。以 $(x-1)(x+3)\gt0$ 為例，先找讓每個因式等於 $0$ 的地方，$x=1$ 和 $x=-3$，把數線切成三段，每段看正負：

| 範圍 | $x+3$ | $x-1$ | 相乘 |
|---|---|---|---|
| $x\lt-3$ | 負 | 負 | 正 |
| $-3\lt x\lt1$ | 正 | 負 | 負 |
| $x\gt1$ | 正 | 正 | 正 |

所以解是 $x\lt-3$ 或 $x\gt1$。3.3 用導數判斷遞增遞減，用的就是同一張表。

### 陷阱五：兩邊不能隨便除以含 $x$ 的式子

解 $x^2=4x$。兩邊除以 $x$ 得 $x=4$，可是 $x=0$ 也是解，被除掉了。安全的做法是全部移到一邊再分解：

$$x^2-4x=0\ \Rightarrow\ x(x-4)=0\ \Rightarrow\ x=0\ \text{或}\ x=4$$

這裡用到：兩數相乘等於 $0$，至少有一個是 $0$。右邊一定要是 $0$，這句話才能用。

:::supp 指數律一次整理
$a^n$ 是 $n$ 個 $a$ 相乘。底數 $a\gt0$ 時，下面對所有有理數次方都成立。

| 規則 | 例子 |
|---|---|
| $a^ma^n=a^{m+n}$ | $x^2\cdot x^3=x^5$ |
| $\frac{a^m}{a^n}=a^{m-n}$ | $\frac{x^5}{x^2}=x^3$ |
| $(a^m)^n=a^{mn}$ | $(x^2)^3=x^6$ |
| $a^{-n}=\frac1{a^n}$ | $x^{-2}=\frac1{x^2}$ |
| $a^{m/n}=\sqrt[n]{a^m}$ | $x^{1/2}=\sqrt x$，$x^{2/3}=\sqrt[3]{x^2}$ |
| $a^0=1$ | $5^0=1$ |

容易混淆的一對：$-3^2=-9$，$(-3)^2=9$。沒有括號時，先算平方再加負號。

2.2 的第一個動作，就是把 $\frac1{x^2}$、$\sqrt x$ 改寫成 $x^{-2}$、$x^{1/2}$。
:::

:::supp 一元二次方程式與配方
$ax^2+bx+c=0$（$a\ne0$）的解是
$$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$$
根號裡的 $b^2-4ac$ 叫**判別式**。正的有兩個實數解，$0$ 有一個，負的沒有實數解。

**配方**（completing the square）是把 $x^2+bx$ 湊成完全平方，做法是加上再減去「一次項係數的一半」的平方：
$$\begin{aligned}x^2+6x+5&=(x^2+6x+9)-9+5\\&=(x+3)^2-4\end{aligned}$$
$6$ 的一半是 $3$，$3^2=9$。看得出來最小值是 $-4$，出現在 $x=-3$。5.8 和 8.5 的積分會用到。
:::

:::quiz 代數
下列哪一個對所有 $x\ne0$ 都成立？
- [ ] $\sqrt{x^2+9}=x+3$ :: 根號不能拆到加號兩邊。$x=4$ 時左邊是 $5$，右邊是 $7$。
- [x] $\frac{x^2+3x}{x}=x+3$ :: 對。分子是 $x(x+3)$，$x$ 是整個分子的因式，可以約掉。
- [ ] $\frac{x+3}{x}=3$ :: 分子的 $x$ 後面還有加法，不能只約它。正確是 $1+\frac3x$。
- [ ] $(x+3)^2=x^2+9$ :: 漏了中間項 $6x$。$x=1$ 時左邊是 $16$，右邊是 $10$。
:::

:::quiz 不等式
$|x-2|\lt3$ 的解是？
- [x] $-1\lt x\lt5$ :: 對。到 $2$ 的距離小於 $3$，所以從 $2-3$ 到 $2+3$。1.2 的極限定義會用這個讀法。
- [ ] $x\lt5$ :: 只看了右邊。$x=-10$ 離 $2$ 有 $12$，不合。
- [ ] $x\lt-1$ 或 $x\gt5$ :: 這是距離**大於** $3$ 的部分。
:::

:::quiz 解方程式
$x^3=9x$ 的實數解有哪些？
- [ ] 只有 $x=3$ :: 兩邊除以 $x$ 丟掉了 $0$，開平方又丟掉了 $-3$。
- [ ] $x=\pm3$ :: 兩邊除以 $x$ 時，$x=0$ 這個解被丟掉了。代 $x=0$：$0=0$，成立。
- [ ] $x=0$ 或 $x=9$ :: 這是 $x^2=9x$ 的解。請檢查次方。
- [x] $x=0$、$3$、$-3$ :: 對。$x^3-9x=x(x-3)(x+3)=0$，三個因式各給一個解。
:::

## 圖形與模型 {#p1 P.1}

:::why
彈簧掛上不同重量，量伸長量，把數據畫在方格紙上，會看到幾乎一直線。一張圖就告訴你「重量加倍，伸長加倍」，表格看半天也不一定看得出來。這一節就是在做這件事：把式子變成圖，再從圖上讀出有用的資訊。
:::

### 直角座標、距離與中點

:::definition 直角座標平面（Cartesian plane）
兩條互相垂直的實數線交在一起，用來表示有順序的一對實數。水平的叫 $x$ 軸，鉛直的叫 $y$ 軸，交點 $O$ 是**原點**（origin），座標 $(0,0)$。
:::

點 $(a,b)$ 的意思是：從原點往右 $a$，往上 $b$。負數就往左、往下。順序不能換，$(2,5)$ 和 $(5,2)$ 是不同的點。兩條軸把平面分成四個**象限**（quadrant）：

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:380px"><svg viewBox="0 0 340 260" role="img" aria-label="四個象限" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 130.0L322.4 130.0" stroke="#55504a" stroke-width="1.2"/><path d="M328.0 130.0L321.0 133.5L321.0 126.5Z" fill="#55504a"/><path d="M170.0 248.0L170.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M170.0 12.0L173.5 19.0L166.5 19.0Z" fill="#55504a"/><path d="M51.5 130.0L51.5 90.7" fill="none" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M51.5 90.7L170.0 90.7" fill="none" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="4 3" stroke-linejoin="round"/><circle cx="51.5" cy="90.7" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><path d="M51.5 133.0L51.5 127.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M167.0 90.7L173.0 90.7" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><text x="323.0" y="144.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="177.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="256.9" y="39.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">第一象限</text><text x="256.9" y="57.5" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(+, +)</text><text x="83.1" y="39.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">第二象限</text><text x="83.1" y="57.5" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−, +)</text><text x="83.1" y="196.9" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">第三象限</text><text x="83.1" y="214.9" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−, −)</text><text x="256.9" y="196.9" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">第四象限</text><text x="256.9" y="214.9" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(+, −)</text><text x="51.5" y="82.7" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−3, 1)</text><text x="179.0" y="145.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">O</text><text x="51.5" y="146.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−3</text><text x="163.0" y="94.7" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">兩個正負號依序是 $x$、$y$ 的符號。由右上開始，逆時針編號。軸上的點不屬於任何象限。</figcaption></figure></div>
:::

:::definition 距離公式（The Distance Formula）
$(x_1,y_1)$ 和 $(x_2,y_2)$ 的距離是
$$d=\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$$
:::

小寫的 $1$、$2$ 叫下標，只是編號，表示第一個點、第二個點，不是乘法也不是次方。

這條公式就是畢氏定理。水平邊長 $|x_2-x_1|$，鉛直邊長 $|y_2-y_1|$，斜邊就是距離。平方之後正負號不見了，所以誰減誰都可以。

:::definition 中點公式（The Midpoint Formula）
$(x_1,y_1)$ 和 $(x_2,y_2)$ 連線的中點是
$$\left(\frac{x_1+x_2}2,\ \frac{y_1+y_2}2\right)$$
:::

就是兩個座標各自取平均。講義的例子是 $(9,3)$ 和 $(-5,-3)$：$\frac{9+(-5)}2=2$，$\frac{3+(-3)}2=0$，中點是 $(2,0)$。它們的距離是 $\sqrt{14^2+6^2}=\sqrt{232}\approx15.2$。

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:330px"><svg viewBox="0 0 260 224" role="img" aria-label="距離公式的直角三角形" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 190.6L242.4 190.6" stroke="#55504a" stroke-width="1.2"/><path d="M248.0 190.6L241.0 194.1L241.0 187.1Z" fill="#55504a"/><path d="M33.5 212.0L33.5 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M33.5 12.0L37.0 19.0L30.0 19.0Z" fill="#55504a"/><path d="M69.2 47.7L69.2 154.9L212.2 154.9" fill="none" stroke="#c0392b" stroke-width="1.8" stroke-dasharray="5 3" stroke-linejoin="round"/><path d="M69.2 47.7L212.2 154.9" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="69.2" cy="47.7" r="4" fill="#2c3e7a" stroke="#2c3e7a" stroke-width="1.8"/><circle cx="212.2" cy="154.9" r="4" fill="#2c3e7a" stroke="#2c3e7a" stroke-width="1.8"/><text x="243.0" y="204.6" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="40.5" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="77.2" y="39.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(x₁, y₁)</text><text x="206.2" y="170.9" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(x₂, y₂)</text><text x="155.9" y="94.1" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">d</text><text x="140.7" y="148.9" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">|x₂ − x₁|</text><text x="65.2" y="101.3" text-anchor="end" font-size="11" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">|y₂ − y₁|</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">兩股平方相加，開根號就是 $d$。</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:330px"><svg viewBox="0 0 300 186" role="img" aria-label="中點" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 93.0L282.4 93.0" stroke="#55504a" stroke-width="1.2"/><path d="M288.0 93.0L281.0 96.5L281.0 89.5Z" fill="#55504a"/><path d="M117.5 174.0L117.5 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M117.5 12.0L121.0 19.0L114.0 19.0Z" fill="#55504a"/><path d="M263.6 44.4L36.4 141.6" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="263.6" cy="44.4" r="4" fill="#2c3e7a" stroke="#2c3e7a" stroke-width="1.8"/><circle cx="36.4" cy="141.6" r="4" fill="#2c3e7a" stroke="#2c3e7a" stroke-width="1.8"/><circle cx="150.0" cy="93.0" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="283.0" y="107.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="124.5" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="257.6" y="36.4" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(9, 3)</text><text x="44.4" y="158.6" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−5, −3)</text><text x="172.0" y="111.0" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">中點 (2, 0)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">中點到兩端一樣遠。</figcaption></figure></div>
:::

### 方程式的圖形

$y=x^2-2$ 這種式子，每代一個 $x$ 就得到一個 $y$，所以解有無限多組。把每一組解 $(x,y)$ 當成一個點畫出來，全部合起來就是它的**圖形**（graph）。所以有一句話要記住：

**點在圖形上，就是把座標代進去等式會成立。** 後面的截距、對稱、交點，都是在用這句話。

:::strategy 描點作圖
1. 挑幾個好算的 $x$，做數值表（都要在定義域裡；定義域允許的話，正的、負的、$0$ 都要有）。
2. 把點畫上去。
3. 用平滑的線連起來。定義域斷開的地方不要連，尖角要保留。
:::

::::example chP/P.1/u1 直線的圖形
畫出方程式 $y=3-0.5x$ 的圖形。

== 步驟
- $x=-4:\ y=3-0.5(-4)=3+2=5$ :: 挑偶數，乘 $0.5$ 才會是整數。負負得正，這一格最容易算錯。
- $x=-2:\ y=3+1=4$ :: 同樣的方法。
- $x=0:\ y=3$ :: $x=0$ 一定要挑，算出來的點在 $y$ 軸上。
- $x=2:\ y=3-1=2$ :: $x$ 每增加 $2$，$y$ 就少 $1$。
- $x=4:\ y=3-2=1$ :: 規律一樣，表示這些點在一條直線上。
- 描出 $(-4,5),(-2,4),(0,3),(2,2),(4,1)$，連成直線 :: $x$ 只有一次方，圖形是直線，兩點就能決定。多畫幾點是為了檢查。

== 圖形
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:360px"><svg viewBox="0 0 300 200" role="img" aria-label="y = 3 − 0.5x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 162.9L282.4 162.9" stroke="#55504a" stroke-width="1.2"/><path d="M288.0 162.9L281.0 166.4L281.0 159.4Z" fill="#55504a"/><path d="M127.0 188.0L127.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M127.0 12.0L130.5 19.0L123.5 19.0Z" fill="#55504a"/><path d="M35.0 165.9L35.0 159.9" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M81.0 165.9L81.0 159.9" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M173.0 165.9L173.0 159.9" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M219.0 165.9L219.0 159.9" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M265.0 165.9L265.0 159.9" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M124.0 137.7L130.0 137.7" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M124.0 87.4L130.0 87.4" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M124.0 37.1L130.0 37.1" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M12.0 24.6L13.7 25.5L15.5 26.5L17.2 27.4L18.9 28.3L20.6 29.3L22.4 30.2L24.1 31.2L25.8 32.1L27.5 33.1L29.2 34.0L31.0 34.9L32.7 35.9L34.4 36.8L36.1 37.8L37.9 38.7L39.6 39.7L41.3 40.6L43.0 41.5L44.8 42.5L46.5 43.4L48.2 44.4L49.9 45.3L51.7 46.3L53.4 47.2L55.1 48.1L56.9 49.1L58.6 50.0L60.3 51.0L62.0 51.9L63.8 52.9L65.5 53.8L67.2 54.7L68.9 55.7L70.7 56.6L72.4 57.6L74.1 58.5L75.8 59.5L77.6 60.4L79.3 61.3L81.0 62.3L82.7 63.2L84.5 64.2L86.2 65.1L87.9 66.1L89.6 67.0L91.4 67.9L93.1 68.9L94.8 69.8L96.5 70.8L98.2 71.7L100.0 72.7L101.7 73.6L103.4 74.5L105.1 75.5L106.9 76.4L108.6 77.4L110.3 78.3L112.0 79.3L113.8 80.2L115.5 81.1L117.2 82.1L119.0 83.0L120.7 84.0L122.4 84.9L124.1 85.9L125.9 86.8L127.6 87.7L129.3 88.7L131.0 89.6L132.8 90.6L134.5 91.5L136.2 92.5L137.9 93.4L139.6 94.3L141.4 95.3L143.1 96.2L144.8 97.2L146.5 98.1L148.3 99.1L150.0 100.0L151.7 100.9L153.5 101.9L155.2 102.8L156.9 103.8L158.6 104.7L160.3 105.7L162.1 106.6L163.8 107.5L165.5 108.5L167.2 109.4L169.0 110.4L170.7 111.3L172.4 112.3L174.2 113.2L175.9 114.1L177.6 115.1L179.3 116.0L181.0 117.0L182.8 117.9L184.5 118.9L186.2 119.8L188.0 120.7L189.7 121.7L191.4 122.6L193.1 123.6L194.8 124.5L196.6 125.5L198.3 126.4L200.0 127.3L201.8 128.3L203.5 129.2L205.2 130.2L206.9 131.1L208.7 132.1L210.4 133.0L212.1 133.9L213.8 134.9L215.5 135.8L217.3 136.8L219.0 137.7L220.7 138.7L222.5 139.6L224.2 140.5L225.9 141.5L227.6 142.4L229.3 143.4L231.1 144.3L232.8 145.3L234.5 146.2L236.2 147.1L238.0 148.1L239.7 149.0L241.4 150.0L243.2 150.9L244.9 151.9L246.6 152.8L248.3 153.7L250.0 154.7L251.8 155.6L253.5 156.6L255.2 157.5L257.0 158.5L258.7 159.4L260.4 160.3L262.1 161.3L263.9 162.2L265.6 163.2L267.3 164.1L269.0 165.1L270.8 166.0L272.5 166.9L274.2 167.9L275.9 168.8L277.7 169.8L279.4 170.7L281.1 171.7L282.8 172.6L284.5 173.5L286.3 174.5L288.0 175.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="35.0" cy="37.1" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="81.0" cy="62.3" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="127.0" cy="87.4" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="173.0" cy="112.6" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="219.0" cy="137.7" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="283.0" y="176.9" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="134.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="35.0" y="178.9" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−4</text><text x="81.0" y="178.9" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−2</text><text x="173.0" y="178.9" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="219.0" y="178.9" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">4</text><text x="265.0" y="178.9" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">6</text><text x="120.0" y="141.7" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="120.0" y="91.4" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><text x="120.0" y="41.1" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">5</text><text x="151.0" y="81.4" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(0, 3)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">紅點是數值表的五個點。</figcaption></figure></div>
:::
由左到右一直往下，因為 $x$ 前面的係數 $-0.5$ 是負的。這個係數叫斜率，下一節會講。

== 驗算與錯法
**驗算。** 挑一個沒用過的點。圖上 $x=6$ 時高度看起來是 $0$，代入 $3-0.5(6)=0$，吻合。

**常見錯法。** $x=-4$ 時寫成 $3-0.5\cdot4=1$，把負號丟掉。描出來的點 $(-4,1)$ 不在其他四點的直線上，一看就知道算錯了。
::::

::::example chP/P.1/u2 拋物線的圖形
畫出 $y=x^2-2$ 的圖形。

== 步驟
- $x=-2:\ y=(-2)^2-2=4-2=2$ :: 負數代入時加括號，$(-2)^2=4$。
- $x=-1:\ y=(-1)^2-2=1-2=-1$ :: 先平方再減 $2$。
- $x=0:\ y=0-2=-2$ :: 這是最低點，因為 $x^2$ 最小就是 $0$。
- $x=1:\ y=1-2=-1$ :: 和 $x=-1$ 一樣。
- $x=2:\ y=4-2=2$ :: 和 $x=-2$ 一樣。左右對稱。
- 描出 $(-2,2),(-1,-1),(0,-2),(1,-1),(2,2)$，用平滑曲線連起來 :: 有平方，圖形是拋物線，不能用直線段接。

== 圖形
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:300px"><svg viewBox="0 0 260 230" role="img" aria-label="y = x² − 2" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 125.0L242.4 125.0" stroke="#55504a" stroke-width="1.2"/><path d="M248.0 125.0L241.0 128.5L241.0 121.5Z" fill="#55504a"/><path d="M130.0 218.0L130.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M130.0 12.0L133.5 19.0L126.5 19.0Z" fill="#55504a"/><path d="M56.3 128.0L56.3 122.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M93.1 128.0L93.1 122.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M166.9 128.0L166.9 122.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M203.8 128.0L203.8 122.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M127.0 191.4L133.0 191.4" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M127.0 58.5L133.0 58.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M44.4 12.6L45.9 18.7L47.4 24.7L48.9 30.6L50.4 36.4L51.8 42.1L53.3 47.7L54.8 53.1L56.3 58.5L57.7 63.8L59.2 68.9L60.7 74.0L62.1 78.9L63.6 83.8L65.1 88.5L66.6 93.1L68.0 97.6L69.5 102.1L71.0 106.4L72.5 110.6L74.0 114.7L75.4 118.6L76.9 122.5L78.4 126.3L79.9 130.0L81.3 133.5L82.8 137.0L84.3 140.3L85.8 143.6L87.2 146.7L88.7 149.7L90.2 152.7L91.7 155.5L93.1 158.2L94.6 160.8L96.1 163.3L97.6 165.7L99.0 168.0L100.5 170.2L102.0 172.2L103.4 174.2L104.9 176.1L106.4 177.8L107.9 179.5L109.3 181.0L110.8 182.4L112.3 183.8L113.8 185.0L115.2 186.1L116.7 187.1L118.2 188.0L119.7 188.8L121.1 189.5L122.6 190.1L124.1 190.6L125.6 190.9L127.0 191.2L128.5 191.4L130.0 191.4L131.5 191.4L132.9 191.2L134.4 190.9L135.9 190.6L137.4 190.1L138.8 189.5L140.3 188.8L141.8 188.0L143.3 187.1L144.8 186.1L146.2 185.0L147.7 183.8L149.2 182.4L150.7 181.0L152.1 179.5L153.6 177.8L155.1 176.1L156.6 174.2L158.0 172.2L159.5 170.2L161.0 168.0L162.4 165.7L163.9 163.3L165.4 160.8L166.9 158.2L168.3 155.5L169.8 152.7L171.3 149.7L172.8 146.7L174.2 143.6L175.7 140.3L177.2 137.0L178.7 133.5L180.2 130.0L181.6 126.3L183.1 122.5L184.6 118.6L186.1 114.7L187.5 110.6L189.0 106.4L190.5 102.1L192.0 97.6L193.4 93.1L194.9 88.5L196.4 83.8L197.9 78.9L199.3 74.0L200.8 68.9L202.3 63.8L203.8 58.5L205.2 53.1L206.7 47.7L208.2 42.1L209.7 36.4L211.1 30.6L212.6 24.7L214.1 18.7L215.6 12.6" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="56.3" cy="58.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="93.1" cy="158.2" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="130.0" cy="191.4" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="166.9" cy="158.2" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="203.8" cy="58.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="243.0" y="139.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="137.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="56.3" y="141.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−2</text><text x="93.1" y="141.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="166.9" y="141.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="203.8" y="141.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="123.0" y="195.4" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−2</text><text x="123.0" y="62.5" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">最低點在 $(0,-2)$，左右對稱。</figcaption></figure></div>
:::
把 $y=x^2$ 整個往下移 $2$ 單位，就是這張圖。後面的「圖形變換」會把這件事說清楚。

== 驗算與錯法
**驗算。** 再代 $x=1.5$：$2.25-2=0.25$。它在 $(1,-1)$ 和 $(2,2)$ 之間，高度也介於兩者之間，合理。

**常見錯法一。** 按計算機輸入 `-2^2` 得到 $-4$，寫成 $y=-6$。要輸入 `(-2)^2`。

**常見錯法二。** 用尺把點連成 V 字形。在 $(0,-2)$ 附近多代一點，$x=0.5$ 時 $y=-1.75$，可以看出底部是圓的。
::::

### 截距

:::definition 截距（Intercepts）
圖形碰到 $x$ 軸的點 $(a,0)$，$a$ 叫 **$x$ 截距**（$x$-intercept）。圖形碰到 $y$ 軸的點 $(0,b)$，$b$ 叫 **$y$ 截距**（$y$-intercept）。講義有時寫數字 $a$，有時寫點 $(a,0)$，意思一樣。
:::

:::strategy 怎麼找截距
- 找 $x$ 截距：令 $y=0$，解 $x$。因為 $x$ 軸上的點高度是 $0$。
- 找 $y$ 截距：令 $x=0$，解 $y$。
:::

很多人記反。記住「碰到 $x$ 軸時，$y$ 是 $0$」就不會錯。截距的個數不固定，可能沒有，也可能好幾個：

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 140px;max-width:190px"><svg viewBox="0 0 230 170" role="img" aria-label="" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 128.8L212.4 128.8" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 128.8L211.0 132.3L211.0 125.3Z" fill="#55504a"/><path d="M94.4 158.0L94.4 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M94.4 12.0L97.9 19.0L90.9 19.0Z" fill="#55504a"/><path d="M42.9 13.1L44.2 16.1L45.5 19.0L46.8 21.9L48.0 24.7L49.3 27.5L50.6 30.2L51.9 32.9L53.2 35.6L54.5 38.2L55.8 40.8L57.1 43.3L58.4 45.7L59.6 48.2L60.9 50.5L62.2 52.9L63.5 55.2L64.8 57.4L66.1 59.6L67.4 61.7L68.7 63.8L69.9 65.9L71.2 67.9L72.5 69.9L73.8 71.8L75.1 73.7L76.4 75.5L77.7 77.3L79.0 79.0L80.2 80.7L81.5 82.4L82.8 84.0L84.1 85.5L85.4 87.0L86.7 88.5L88.0 89.9L89.2 91.3L90.5 92.6L91.8 93.9L93.1 95.1L94.4 96.3L95.7 97.5L97.0 98.6L98.3 99.6L99.5 100.6L100.8 101.6L102.1 102.5L103.4 103.4L104.7 104.2L106.0 105.0L107.3 105.7L108.6 106.4L109.8 107.1L111.1 107.7L112.4 108.2L113.7 108.7L115.0 109.2L116.3 109.6L117.6 110.0L118.9 110.3L120.2 110.6L121.4 110.8L122.7 111.0L124.0 111.1L125.3 111.2L126.6 111.3L127.9 111.3L129.2 111.2L130.4 111.1L131.7 111.0L133.0 110.8L134.3 110.6L135.6 110.3L136.9 110.0L138.2 109.7L139.5 109.3L140.8 108.8L142.0 108.3L143.3 107.8L144.6 107.2L145.9 106.5L147.2 105.9L148.5 105.1L149.8 104.4L151.1 103.6L152.3 102.7L153.6 101.8L154.9 100.8L156.2 99.8L157.5 98.8L158.8 97.7L160.1 96.6L161.3 95.4L162.6 94.2L163.9 92.9L165.2 91.6L166.5 90.2L167.8 88.8L169.1 87.3L170.4 85.8L171.7 84.3L172.9 82.7L174.2 81.1L175.5 79.4L176.8 77.6L178.1 75.9L179.4 74.0L180.7 72.2L181.9 70.3L183.2 68.3L184.5 66.3L185.8 64.3L187.1 62.2L188.4 60.0L189.7 57.8L191.0 55.6L192.2 53.3L193.5 51.0L194.8 48.6L196.1 46.2L197.4 43.8L198.7 41.3L200.0 38.7L201.3 36.1L202.6 33.5L203.8 30.8L205.1 28.1L206.4 25.3L207.7 22.5L209.0 19.6L210.3 16.7L211.6 13.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="94.4" cy="96.3" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="213.0" y="142.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="101.4" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">沒有 $x$ 截距，一個 $y$ 截距</figcaption></figure><figure style="margin:0;flex:1 1 140px;max-width:190px"><svg viewBox="0 0 230 170" role="img" aria-label="" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 91.1L212.4 91.1" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 91.1L211.0 94.6L211.0 87.6Z" fill="#55504a"/><path d="M115.0 158.0L115.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M115.0 12.0L118.5 19.0L111.5 19.0Z" fill="#55504a"/><path d="M42.9 152.7L44.2 145.2L45.5 138.1L46.8 131.3L48.0 124.8L49.3 118.7L50.6 112.9L51.9 107.4L53.2 102.2L54.5 97.3L55.8 92.7L57.1 88.4L58.4 84.3L59.6 80.6L60.9 77.1L62.2 73.9L63.5 70.9L64.8 68.2L66.1 65.7L67.4 63.5L68.7 61.5L69.9 59.7L71.2 58.2L72.5 56.8L73.8 55.7L75.1 54.8L76.4 54.0L77.7 53.5L79.0 53.1L80.2 52.9L81.5 52.9L82.8 53.0L84.1 53.3L85.4 53.8L86.7 54.4L88.0 55.1L89.2 55.9L90.5 56.9L91.8 58.0L93.1 59.2L94.4 60.6L95.7 62.0L97.0 63.5L98.3 65.1L99.5 66.8L100.8 68.6L102.1 70.4L103.4 72.3L104.7 74.2L106.0 76.2L107.3 78.3L108.6 80.3L109.8 82.5L111.1 84.6L112.4 86.7L113.7 88.9L115.0 91.1L116.3 93.3L117.6 95.4L118.9 97.6L120.2 99.7L121.4 101.8L122.7 103.9L124.0 105.9L125.3 107.9L126.6 109.9L127.9 111.8L129.2 113.6L130.5 115.4L131.7 117.1L133.0 118.7L134.3 120.2L135.6 121.6L136.9 122.9L138.2 124.1L139.5 125.2L140.8 126.2L142.0 127.1L143.3 127.8L144.6 128.4L145.9 128.8L147.2 129.1L148.5 129.3L149.8 129.3L151.1 129.1L152.3 128.7L153.6 128.1L154.9 127.4L156.2 126.5L157.5 125.3L158.8 124.0L160.1 122.4L161.4 120.7L162.6 118.7L163.9 116.4L165.2 114.0L166.5 111.2L167.8 108.3L169.1 105.1L170.4 101.6L171.7 97.8L172.9 93.8L174.2 89.5L175.5 84.9L176.8 80.0L178.1 74.8L179.4 69.3L180.7 63.5L181.9 57.4L183.2 50.9L184.5 44.1L185.8 37.0L187.1 29.5L188.4 21.7L189.7 13.5" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="56.2" cy="91.1" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="115.0" cy="91.1" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="173.8" cy="91.1" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="213.0" y="105.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="122.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">三個 $x$ 截距，一個 $y$ 截距</figcaption></figure><figure style="margin:0;flex:1 1 140px;max-width:190px"><svg viewBox="0 0 230 170" role="img" aria-label="" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 107.2L212.4 107.2" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 107.2L211.0 110.7L211.0 103.7Z" fill="#55504a"/><path d="M70.9 158.0L70.9 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M70.9 12.0L74.4 19.0L67.4 19.0Z" fill="#55504a"/><path d="M236.4 145.3L230.8 144.2L225.3 143.1L219.8 142.1L214.5 141.0L209.2 139.9L204.0 138.8L198.9 137.7L193.9 136.6L189.0 135.5L184.1 134.5L179.4 133.4L174.7 132.3L170.1 131.2L165.6 130.1L161.2 129.0L156.9 128.0L152.7 126.9L148.5 125.8L144.4 124.7L140.5 123.6L136.6 122.5L132.7 121.4L129.0 120.4L125.4 119.3L121.8 118.2L118.4 117.1L115.0 116.0L111.7 114.9L108.5 113.9L105.4 112.8L102.3 111.7L99.4 110.6L96.5 109.5L93.7 108.4L91.0 107.3L88.4 106.3L85.9 105.2L83.5 104.1L81.1 103.0L78.9 101.9L76.7 100.8L74.6 99.8L72.6 98.7L70.7 97.6L68.8 96.5L67.1 95.4L65.4 94.3L63.9 93.3L62.4 92.2L61.0 91.1L59.6 90.0L58.4 88.9L57.3 87.8L56.2 86.7L55.2 85.7L54.3 84.6L53.5 83.5L52.8 82.4L52.2 81.3L51.6 80.2L51.2 79.2L50.8 78.1L50.5 77.0L50.3 75.9L50.2 74.8L50.2 73.7L50.2 72.6L50.4 71.6L50.6 70.5L50.9 69.4L51.3 68.3L51.8 67.2L52.4 66.1L53.0 65.1L53.8 64.0L54.6 62.9L55.5 61.8L56.5 60.7L57.6 59.6L58.8 58.6L60.0 57.5L61.4 56.4L62.8 55.3L64.3 54.2L65.9 53.1L67.6 52.0L69.4 51.0L71.2 49.9L73.2 48.8L75.2 47.7L77.3 46.6L79.5 45.5L81.8 44.5L84.2 43.4L86.6 42.3L89.2 41.2L91.8 40.1L94.5 39.0L97.3 37.9L100.2 36.9L103.2 35.8L106.3 34.7L109.4 33.6L112.7 32.5L116.0 31.4L119.4 30.4L122.9 29.3L126.4 28.2L130.1 27.1L133.9 26.0L137.7 24.9L141.6 23.8L145.6 22.8L149.7 21.7L153.9 20.6L158.2 19.5L162.5 18.4L166.9 17.3L171.5 16.3L176.1 15.2" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="70.9" cy="97.7" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="70.9" cy="50.1" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="90.7" cy="107.2" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="213.0" y="121.2" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="77.9" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">一個 $x$ 截距，兩個 $y$ 截距</figcaption></figure><figure style="margin:0;flex:1 1 140px;max-width:190px"><svg viewBox="0 0 230 190" role="img" aria-label="" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 130.6L212.4 130.6" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 130.6L211.0 134.1L211.0 127.1Z" fill="#55504a"/><path d="M154.6 178.0L154.6 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M154.6 12.0L158.1 19.0L151.1 19.0Z" fill="#55504a"/><path d="M122.9 75.2L122.9 73.2L122.7 71.1L122.4 69.1L122.1 67.0L121.6 65.0L121.0 63.0L120.3 61.1L119.5 59.2L118.6 57.3L117.6 55.5L116.5 53.7L115.4 52.0L114.1 50.4L112.7 48.8L111.3 47.3L109.8 45.9L108.2 44.5L106.6 43.3L104.9 42.1L103.1 41.0L101.3 40.0L99.4 39.1L97.5 38.3L95.5 37.6L93.6 37.1L91.5 36.6L89.5 36.2L87.4 35.9L85.4 35.8L83.3 35.7L81.2 35.8L79.2 35.9L77.1 36.2L75.1 36.6L73.1 37.1L71.1 37.6L69.1 38.3L67.2 39.1L65.3 40.0L63.5 41.0L61.7 42.1L60.0 43.3L58.4 44.5L56.8 45.9L55.3 47.3L53.9 48.8L52.5 50.4L51.3 52.0L50.1 53.7L49.0 55.5L48.0 57.3L47.1 59.2L46.3 61.1L45.6 63.0L45.0 65.0L44.6 67.0L44.2 69.1L43.9 71.1L43.7 73.2L43.7 75.2L43.7 77.3L43.9 79.4L44.2 81.4L44.6 83.5L45.0 85.5L45.6 87.5L46.3 89.4L47.1 91.3L48.0 93.2L49.0 95.0L50.1 96.8L51.3 98.5L52.5 100.1L53.9 101.7L55.3 103.2L56.8 104.6L58.4 106.0L60.0 107.2L61.7 108.4L63.5 109.5L65.3 110.5L67.2 111.3L69.1 112.1L71.1 112.8L73.1 113.4L75.1 113.9L77.1 114.3L79.2 114.5L81.2 114.7L83.3 114.8L85.4 114.7L87.4 114.5L89.5 114.3L91.5 113.9L93.6 113.4L95.5 112.8L97.5 112.1L99.4 111.3L101.3 110.5L103.1 109.5L104.9 108.4L106.6 107.2L108.2 106.0L109.8 104.6L111.3 103.2L112.7 101.7L114.1 100.1L115.4 98.5L116.5 96.8L117.6 95.0L118.6 93.2L119.5 91.3L120.3 89.4L121.0 87.5L121.6 85.5L122.1 83.5L122.4 81.4L122.7 79.4L122.9 77.3L122.9 75.2" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="213.0" y="144.6" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="161.6" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">都沒有</figcaption></figure></div>
:::

::::example chP/P.1/u3 求截距
求 $y=x^3-4x$ 圖形的 $x$ 截距與 $y$ 截距。

== 步驟
- 令 $y=0:\quad 0=x^3-4x$ :: $x$ 軸上的點，高度是 $0$。
- $0=x(x^2-4)$ :: 每一項都有 $x$，提出來。不要兩邊除以 $x$，會漏掉 $x=0$。
- $0=x(x+2)(x-2)$ :: 平方差 $x^2-2^2=(x+2)(x-2)$。
- $x=0,\ -2,\ 2$ :: 三個因式相乘等於 $0$，至少一個是 $0$，每個因式給一個解。
- $x$ 截距：$(0,0),\ (-2,0),\ (2,0)$ :: 有三個。
- 令 $x=0:\quad y=0^3-4\cdot0=0$ :: $y$ 軸上的點，$x$ 是 $0$。
- $y$ 截距：$(0,0)$ :: 只有一個，剛好也是原點。

== 圖形
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:300px"><svg viewBox="0 0 260 230" role="img" aria-label="y = x³ − 4x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 115.0L242.4 115.0" stroke="#55504a" stroke-width="1.2"/><path d="M248.0 115.0L241.0 118.5L241.0 111.5Z" fill="#55504a"/><path d="M130.0 218.0L130.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M130.0 12.0L133.5 19.0L126.5 19.0Z" fill="#55504a"/><path d="M51.3 118.0L51.3 112.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M208.7 118.0L208.7 112.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M127.0 192.2L133.0 192.2" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M127.0 37.8L133.0 37.8" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M37.1 211.2L38.5 199.2L40.0 187.6L41.5 176.6L43.0 166.0L44.5 155.9L45.9 146.3L47.4 137.2L48.9 128.5L50.4 120.2L51.8 112.4L53.3 105.1L54.8 98.1L56.2 91.6L57.7 85.5L59.2 79.8L60.7 74.4L62.1 69.5L63.6 64.9L65.1 60.7L66.6 56.9L68.1 53.4L69.5 50.2L71.0 47.4L72.5 44.9L74.0 42.7L75.4 40.9L76.9 39.3L78.4 38.0L79.9 37.0L81.3 36.3L82.8 35.9L84.3 35.7L85.8 35.8L87.2 36.1L88.7 36.7L90.2 37.4L91.6 38.4L93.1 39.7L94.6 41.1L96.1 42.7L97.5 44.5L99.0 46.5L100.5 48.6L102.0 50.9L103.5 53.4L104.9 56.0L106.4 58.8L107.9 61.6L109.4 64.7L110.8 67.8L112.3 71.0L113.8 74.3L115.2 77.7L116.7 81.2L118.2 84.8L119.7 88.4L121.1 92.1L122.6 95.9L124.1 99.6L125.6 103.4L127.0 107.3L128.5 111.1L130.0 115.0L131.5 118.9L133.0 122.7L134.4 126.6L135.9 130.4L137.4 134.1L138.8 137.9L140.3 141.6L141.8 145.2L143.3 148.8L144.8 152.3L146.2 155.7L147.7 159.0L149.2 162.2L150.7 165.3L152.1 168.4L153.6 171.2L155.1 174.0L156.5 176.6L158.0 179.1L159.5 181.4L161.0 183.5L162.5 185.5L163.9 187.3L165.4 188.9L166.9 190.3L168.3 191.6L169.8 192.6L171.3 193.3L172.8 193.9L174.2 194.2L175.7 194.3L177.2 194.1L178.7 193.7L180.2 193.0L181.6 192.0L183.1 190.7L184.6 189.1L186.0 187.3L187.5 185.1L189.0 182.6L190.5 179.8L192.0 176.6L193.4 173.1L194.9 169.3L196.4 165.1L197.8 160.5L199.3 155.6L200.8 150.2L202.3 144.5L203.8 138.4L205.2 131.9L206.7 124.9L208.2 117.6L209.7 109.8L211.1 101.5L212.6 92.8L214.1 83.7L215.5 74.1L217.0 64.0L218.5 53.4L220.0 42.4L221.5 30.8L222.9 18.8" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="51.3" cy="115.0" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="130.0" cy="115.0" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="208.7" cy="115.0" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="243.0" y="129.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="137.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="51.3" y="131.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−2</text><text x="208.7" y="131.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="123.0" y="196.2" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−3</text><text x="123.0" y="41.8" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">三個紅點是 $x$ 截距，原點同時是 $y$ 截距。</figcaption></figure></div>
:::
圖形是一條 S 形的曲線，穿過 $x$ 軸三次。

== 驗算與錯法
**驗算。** 代回去：$2^3-4\cdot2=8-8=0$，$(-2)^3-4(-2)=-8+8=0$，$0-0=0$。

**常見錯法。** 把 $x^3=4x$ 兩邊除以 $x$，得 $x^2=4$，$x=\pm2$，少了 $x=0$。這就是前面說的陷阱五。
::::

### 對稱

知道圖形對稱，只要畫一半，另一半照著翻過去。

:::definition 圖形的對稱（Symmetry of a graph）
1. 對稱於 **$y$ 軸**：$(x,y)$ 在圖形上時，$(-x,y)$ 也在。左右對摺會重合。
2. 對稱於 **$x$ 軸**：$(x,y)$ 在圖形上時，$(x,-y)$ 也在。上下對摺會重合。
3. 對稱於**原點**：$(x,y)$ 在圖形上時，$(-x,-y)$ 也在。繞原點轉 $180^\circ$ 會重合。
:::

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 170" role="img" aria-label="" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 128.8L212.4 128.8" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 128.8L211.0 132.3L211.0 125.3Z" fill="#55504a"/><path d="M115.0 158.0L115.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M115.0 12.0L118.5 19.0L111.5 19.0Z" fill="#55504a"/><path d="M12.0 28.1L13.3 30.3L14.6 32.6L15.9 34.8L17.1 37.0L18.4 39.2L19.7 41.3L21.0 43.5L22.3 45.5L23.6 47.6L24.9 49.6L26.2 51.6L27.5 53.6L28.7 55.5L30.0 57.4L31.3 59.3L32.6 61.2L33.9 63.0L35.2 64.8L36.5 66.6L37.8 68.3L39.0 70.0L40.3 71.7L41.6 73.3L42.9 75.0L44.2 76.6L45.5 78.1L46.8 79.7L48.1 81.2L49.3 82.7L50.6 84.1L51.9 85.5L53.2 86.9L54.5 88.3L55.8 89.6L57.1 90.9L58.4 92.2L59.6 93.5L60.9 94.7L62.2 95.9L63.5 97.0L64.8 98.2L66.1 99.3L67.4 100.4L68.6 101.4L69.9 102.4L71.2 103.4L72.5 104.4L73.8 105.3L75.1 106.2L76.4 107.1L77.7 108.0L79.0 108.8L80.2 109.6L81.5 110.3L82.8 111.1L84.1 111.8L85.4 112.4L86.7 113.1L88.0 113.7L89.2 114.3L90.5 114.9L91.8 115.4L93.1 115.9L94.4 116.4L95.7 116.8L97.0 117.2L98.3 117.6L99.5 118.0L100.8 118.3L102.1 118.6L103.4 118.9L104.7 119.1L106.0 119.3L107.3 119.5L108.6 119.7L109.9 119.8L111.1 119.9L112.4 120.0L113.7 120.0L115.0 120.0L116.3 120.0L117.6 120.0L118.9 119.9L120.2 119.8L121.4 119.7L122.7 119.5L124.0 119.3L125.3 119.1L126.6 118.9L127.9 118.6L129.2 118.3L130.5 118.0L131.7 117.6L133.0 117.2L134.3 116.8L135.6 116.4L136.9 115.9L138.2 115.4L139.5 114.9L140.8 114.3L142.0 113.7L143.3 113.1L144.6 112.4L145.9 111.8L147.2 111.1L148.5 110.3L149.8 109.6L151.0 108.8L152.3 108.0L153.6 107.1L154.9 106.2L156.2 105.3L157.5 104.4L158.8 103.4L160.1 102.4L161.3 101.4L162.6 100.4L163.9 99.3L165.2 98.2L166.5 97.0L167.8 95.9L169.1 94.7L170.4 93.5L171.7 92.2L172.9 90.9L174.2 89.6L175.5 88.3L176.8 86.9L178.1 85.5L179.4 84.1L180.7 82.7L182.0 81.2L183.2 79.7L184.5 78.1L185.8 76.6L187.1 75.0L188.4 73.3L189.7 71.7L191.0 70.0L192.2 68.3L193.5 66.6L194.8 64.8L196.1 63.0L197.4 61.2L198.7 59.3L200.0 57.4L201.3 55.5L202.5 53.6L203.8 51.6L205.1 49.6L206.4 47.6L207.7 45.5L209.0 43.5L210.3 41.3L211.6 39.2L212.8 37.0L214.1 34.8L215.4 32.6L216.7 30.3L218.0 28.1" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="183.7" cy="79.2" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="46.3" cy="79.2" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><path d="M46.3 79.2L183.7 79.2" fill="none" stroke="#c0392b" stroke-width="1.4" stroke-dasharray="4 3" stroke-linejoin="round"/><text x="213.0" y="142.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="122.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="191.7" y="96.2" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(x, y)</text><text x="44.3" y="96.2" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−x, y)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">對稱於 $y$ 軸</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 170" role="img" aria-label="" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 85.0L212.4 85.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 85.0L211.0 88.5L211.0 81.5Z" fill="#55504a"/><path d="M59.5 158.0L59.5 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M59.5 12.0L63.0 19.0L56.0 19.0Z" fill="#55504a"/><path d="M206.2 149.6L201.4 148.5L196.6 147.4L191.9 146.3L187.3 145.3L182.8 144.2L178.4 143.1L174.0 142.0L169.7 141.0L165.5 139.9L161.4 138.8L157.4 137.7L153.4 136.7L149.6 135.6L145.8 134.5L142.1 133.4L138.4 132.4L134.9 131.3L131.4 130.2L128.0 129.1L124.7 128.1L121.5 127.0L118.4 125.9L115.3 124.8L112.3 123.7L109.5 122.7L106.6 121.6L103.9 120.5L101.3 119.4L98.7 118.4L96.2 117.3L93.8 116.2L91.5 115.1L89.2 114.1L87.1 113.0L85.0 111.9L83.0 110.8L81.1 109.8L79.3 108.7L77.5 107.6L75.8 106.5L74.2 105.4L72.7 104.4L71.3 103.3L70.0 102.2L68.7 101.1L67.5 100.1L66.4 99.0L65.4 97.9L64.5 96.8L63.6 95.8L62.8 94.7L62.1 93.6L61.5 92.5L61.0 91.5L60.6 90.4L60.2 89.3L59.9 88.2L59.7 87.2L59.6 86.1L59.5 85.0L59.6 83.9L59.7 82.8L59.9 81.8L60.2 80.7L60.6 79.6L61.0 78.5L61.5 77.5L62.1 76.4L62.8 75.3L63.6 74.2L64.5 73.2L65.4 72.1L66.4 71.0L67.5 69.9L68.7 68.9L70.0 67.8L71.3 66.7L72.7 65.6L74.2 64.6L75.8 63.5L77.5 62.4L79.3 61.3L81.1 60.2L83.0 59.2L85.0 58.1L87.1 57.0L89.2 55.9L91.5 54.9L93.8 53.8L96.2 52.7L98.7 51.6L101.3 50.6L103.9 49.5L106.6 48.4L109.5 47.3L112.3 46.3L115.3 45.2L118.4 44.1L121.5 43.0L124.7 41.9L128.0 40.9L131.4 39.8L134.9 38.7L138.4 37.6L142.1 36.6L145.8 35.5L149.6 34.4L153.4 33.3L157.4 32.3L161.4 31.2L165.5 30.1L169.7 29.0L174.0 28.0L178.4 26.9L182.8 25.8L187.3 24.7L191.9 23.7L196.6 22.6L201.4 21.5L206.2 20.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="121.9" cy="42.9" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="121.9" cy="127.1" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><path d="M121.9 42.9L121.9 127.1" fill="none" stroke="#c0392b" stroke-width="1.4" stroke-dasharray="4 3" stroke-linejoin="round"/><text x="213.0" y="99.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="66.5" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="107.9" y="33.9" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(x, y)</text><text x="105.9" y="146.1" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(x, −y)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">對稱於 $x$ 軸</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 170" role="img" aria-label="" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 85.0L212.4 85.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 85.0L211.0 88.5L211.0 81.5Z" fill="#55504a"/><path d="M115.0 158.0L115.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M115.0 12.0L118.5 19.0L111.5 19.0Z" fill="#55504a"/><path d="M37.8 156.0L39.0 152.5L40.3 149.1L41.6 145.8L42.9 142.7L44.2 139.7L45.5 136.7L46.8 133.9L48.1 131.2L49.3 128.6L50.6 126.1L51.9 123.6L53.2 121.3L54.5 119.1L55.8 117.0L57.1 114.9L58.3 113.0L59.6 111.1L60.9 109.3L62.2 107.6L63.5 106.0L64.8 104.5L66.1 103.0L67.4 101.6L68.6 100.3L69.9 99.1L71.2 97.9L72.5 96.8L73.8 95.8L75.1 94.8L76.4 93.9L77.7 93.0L79.0 92.2L80.2 91.5L81.5 90.8L82.8 90.1L84.1 89.5L85.4 89.0L86.7 88.5L88.0 88.0L89.2 87.6L90.5 87.3L91.8 86.9L93.1 86.6L94.4 86.3L95.7 86.1L97.0 85.9L98.3 85.7L99.6 85.6L100.8 85.4L102.1 85.3L103.4 85.2L104.7 85.2L106.0 85.1L107.3 85.1L108.6 85.0L109.9 85.0L111.1 85.0L112.4 85.0L113.7 85.0L115.0 85.0L116.3 85.0L117.6 85.0L118.9 85.0L120.2 85.0L121.4 85.0L122.7 84.9L124.0 84.9L125.3 84.8L126.6 84.8L127.9 84.7L129.2 84.6L130.4 84.4L131.7 84.3L133.0 84.1L134.3 83.9L135.6 83.7L136.9 83.4L138.2 83.1L139.5 82.7L140.8 82.4L142.0 82.0L143.3 81.5L144.6 81.0L145.9 80.5L147.2 79.9L148.5 79.2L149.8 78.5L151.0 77.8L152.3 77.0L153.6 76.1L154.9 75.2L156.2 74.2L157.5 73.2L158.8 72.1L160.1 70.9L161.3 69.7L162.6 68.4L163.9 67.0L165.2 65.5L166.5 64.0L167.8 62.4L169.1 60.7L170.4 58.9L171.7 57.0L172.9 55.1L174.2 53.0L175.5 50.9L176.8 48.7L178.1 46.4L179.4 43.9L180.7 41.4L182.0 38.8L183.2 36.1L184.5 33.3L185.8 30.3L187.1 27.3L188.4 24.2L189.7 20.9L191.0 17.5L192.3 14.0" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="179.4" cy="43.9" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="50.6" cy="126.1" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><path d="M179.4 43.9L50.6 126.1" fill="none" stroke="#c0392b" stroke-width="1.4" stroke-dasharray="4 3" stroke-linejoin="round"/><text x="213.0" y="99.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="122.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="151.4" y="41.9" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(x, y)</text><text x="84.6" y="138.1" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−x, −y)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">對稱於原點</figcaption></figure></div>
:::

:::strategy 用代數檢查對稱
把式子裡的字母換掉，化簡後和原來的方程式比。**一樣**，就有那種對稱。

| 檢查 | 換成 |
|---|---|
| 對 $y$ 軸 | $x$ 換成 $-x$ |
| 對 $x$ 軸 | $y$ 換成 $-y$ |
| 對原點 | $x$ 換成 $-x$，而且 $y$ 換成 $-y$ |

負數的偶數次方變正，奇數次方留下負號：$(-x)^2=x^2$，$(-x)^3=-x^3$。
:::

:::predict $y=x^4-2x^2$ 有哪一種對稱？
$x$ 換成 $-x$：$(-x)^4-2(-x)^2=x^4-2x^2$，和原來一樣，所以對稱於 $y$ 軸。每一項都是偶數次方，就會這樣。
:::

:::example chP/P.1/u4 檢查對稱
檢查 $y=x^3-3x$ 的圖形是否 (a) 對稱於 $y$ 軸；(b) 對稱於原點。

== 步驟
**(a) $y$ 軸**

- $y=(-x)^3-3(-x)$ :: 只把 $x$ 換成 $-x$，$y$ 不動。每個 $x$ 都要加括號。
- $y=-x^3+3x$ :: $(-x)^3=-x^3$，$-3(-x)=+3x$。
- 和 $y=x^3-3x$ 不同，所以不對稱於 $y$ 軸 :: 例如 $x=1$ 時，原式給 $-2$，新式給 $2$。

**(b) 原點**

- $-y=(-x)^3-3(-x)$ :: $x$ 和 $y$ 都換。
- $-y=-x^3+3x$ :: 右邊的化簡和 (a) 相同。
- $y=x^3-3x$ :: 兩邊同乘 $-1$，每一項都要變號。
- 和原來的方程式一樣，所以對稱於原點 :: 每一項都是奇數次方，就會這樣。

== 換成點來看
$x=2$ 時 $y=8-6=2$，所以 $(2,2)$ 在圖形上。

- 對稱於 $y$ 軸的話，$(-2,2)$ 也要在圖形上。可是 $x=-2$ 時 $y=-8+6=-2$，不在。
- 對稱於原點的話，$(-2,-2)$ 要在圖形上。剛剛算出來就是 $-2$，在。

一個不合的點就足以說「不對稱」。要說「對稱」，一個點不夠，要像步驟那樣對所有 $x$ 檢查。

== 驗算與錯法
**驗算。** 再取 $x=3$：$27-9=18$，$x=-3$：$-27+9=-18$。高度差一個負號，符合對原點對稱。

**常見錯法。** (b) 算到 $-y=-x^3+3x$ 就說「和原來不一樣，不對稱」。左邊還是 $-y$，要先整理成 $y=\cdots$ 才能比。
:::

:::widget ch_p_sym 翻過去會不會重合
選一個函數，再拉「翻轉」滑桿。選「對 $y$ 軸」時，圖形像翻書一樣翻到另一邊；選「對原點」時，圖形繞原點轉 $180^\circ$。看紅色的線最後有沒有和藍色的線重合。再拉 $x$，比較 $f(x)$ 和 $f(-x)$。
:::

### 兩個圖形的交點

交點同時在兩個圖形上，所以座標要讓兩個方程式**同時**成立。做法是令兩個 $y$ 相等。

::::example chP/P.1/1 求交點
說明 $y=x^2-3$ 與 $y=x-1$ 的圖形有兩個交點 $(2,1)$ 和 $(-1,-2)$。

== 步驟
- $x^2-3=x-1$ :: 在交點上，兩個式子的 $y$ 是同一個數，所以令它們相等。
- $x^2-x-2=0$ :: 全部移到左邊，右邊留 $0$，才能用因式分解。
- $(x-2)(x+1)=0$ :: 找兩個數，相乘 $-2$、相加 $-1$，是 $-2$ 和 $1$。
- $x=2$ 或 $x=-1$ :: 每個因式各給一個解。
- $x=2:\ y=2-1=1$，交點 $(2,1)$ :: 代回比較簡單的直線求 $y$。只有 $x$ 還不是一個點。
- $x=-1:\ y=-1-1=-2$，交點 $(-1,-2)$ :: 同樣代回直線。

== 圖形
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:310px"><svg viewBox="0 0 270 240" role="img" aria-label="拋物線與直線的交點" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 132.0L252.4 132.0" stroke="#55504a" stroke-width="1.2"/><path d="M258.0 132.0L251.0 135.5L251.0 128.5Z" fill="#55504a"/><path d="M124.5 228.0L124.5 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M124.5 12.0L128.0 19.0L121.0 19.0Z" fill="#55504a"/><path d="M89.3 135.0L89.3 129.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M194.7 135.0L194.7 129.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M121.5 204.0L127.5 204.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M25.8 15.0L27.4 20.8L28.9 26.6L30.4 32.3L32.0 37.8L33.5 43.3L35.1 48.7L36.6 54.0L38.1 59.2L39.7 64.3L41.2 69.3L42.8 74.3L44.3 79.1L45.8 83.8L47.4 88.5L48.9 93.1L50.4 97.5L52.0 101.9L53.5 106.2L55.1 110.4L56.6 114.5L58.1 118.5L59.7 122.4L61.2 126.2L62.7 130.0L64.3 133.6L65.8 137.2L67.3 140.6L68.9 144.0L70.4 147.3L72.0 150.4L73.5 153.5L75.0 156.5L76.6 159.4L78.1 162.3L79.7 165.0L81.2 167.6L82.7 170.2L84.3 172.6L85.8 175.0L87.3 177.2L88.9 179.4L90.4 181.5L92.0 183.5L93.5 185.4L95.0 187.2L96.6 188.9L98.1 190.5L99.6 192.0L101.2 193.5L102.7 194.8L104.2 196.1L105.8 197.2L107.3 198.3L108.9 199.3L110.4 200.2L111.9 201.0L113.5 201.7L115.0 202.3L116.5 202.8L118.1 203.2L119.6 203.5L121.2 203.8L122.7 203.9L124.2 204.0L125.8 204.0L127.3 203.8L128.9 203.6L130.4 203.3L131.9 202.9L133.5 202.4L135.0 201.8L136.5 201.2L138.1 200.4L139.6 199.5L141.2 198.6L142.7 197.5L144.2 196.4L145.8 195.2L147.3 193.9L148.8 192.4L150.4 190.9L151.9 189.4L153.5 187.7L155.0 185.9L156.5 184.0L158.1 182.1L159.6 180.0L161.1 177.9L162.7 175.6L164.2 173.3L165.8 170.9L167.3 168.4L168.8 165.7L170.4 163.0L171.9 160.3L173.4 157.4L175.0 154.4L176.5 151.3L178.0 148.2L179.6 144.9L181.1 141.6L182.7 138.2L184.2 134.6L185.7 131.0L187.3 127.3L188.8 123.5L190.3 119.6L191.9 115.6L193.4 111.6L195.0 107.4L196.5 103.1L198.0 98.8L199.6 94.3L201.1 89.8L202.7 85.2L204.2 80.5L205.7 75.7L207.3 70.8L208.8 65.8L210.3 60.7L211.9 55.5L213.4 50.2L215.0 44.9L216.5 39.4L218.0 33.9L219.6 28.2L221.1 22.5L222.6 16.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M19.7 227.6L21.2 226.5L22.8 225.5L24.3 224.4L25.8 223.4L27.4 222.3L28.9 221.2L30.4 220.2L32.0 219.2L33.5 218.1L35.1 217.1L36.6 216.0L38.1 215.0L39.7 213.9L41.2 212.9L42.8 211.8L44.3 210.8L45.8 209.7L47.4 208.7L48.9 207.6L50.4 206.6L52.0 205.5L53.5 204.5L55.1 203.4L56.6 202.4L58.1 201.3L59.7 200.2L61.2 199.2L62.7 198.2L64.3 197.1L65.8 196.1L67.3 195.0L68.9 194.0L70.4 192.9L72.0 191.9L73.5 190.8L75.0 189.8L76.6 188.7L78.1 187.7L79.7 186.6L81.2 185.6L82.7 184.5L84.3 183.5L85.8 182.4L87.3 181.4L88.9 180.3L90.4 179.2L92.0 178.2L93.5 177.2L95.0 176.1L96.6 175.1L98.1 174.0L99.6 172.9L101.2 171.9L102.7 170.9L104.2 169.8L105.8 168.8L107.3 167.7L108.9 166.7L110.4 165.6L111.9 164.6L113.5 163.5L115.0 162.4L116.5 161.4L118.1 160.4L119.6 159.3L121.2 158.2L122.7 157.2L124.2 156.2L125.8 155.1L127.3 154.1L128.9 153.0L130.4 151.9L131.9 150.9L133.5 149.9L135.0 148.8L136.5 147.8L138.1 146.7L139.6 145.7L141.2 144.6L142.7 143.6L144.2 142.5L145.8 141.4L147.3 140.4L148.8 139.4L150.4 138.3L151.9 137.2L153.5 136.2L155.0 135.2L156.5 134.1L158.1 133.1L159.6 132.0L161.1 130.9L162.7 129.9L164.2 128.9L165.8 127.8L167.3 126.8L168.8 125.7L170.4 124.7L171.9 123.6L173.4 122.5L175.0 121.5L176.5 120.5L178.0 119.4L179.6 118.4L181.1 117.3L182.7 116.2L184.2 115.2L185.7 114.2L187.3 113.1L188.8 112.1L190.3 111.0L191.9 109.9L193.4 108.9L195.0 107.9L196.5 106.8L198.0 105.8L199.6 104.7L201.1 103.7L202.7 102.6L204.2 101.5L205.7 100.5L207.3 99.4L208.8 98.4L210.3 97.4L211.9 96.3L213.4 95.2L215.0 94.2L216.5 93.2L218.0 92.1L219.6 91.1L221.1 90.0L222.6 88.9L224.2 87.9L225.7 86.8L227.2 85.8L228.8 84.8L230.3 83.7L231.9 82.7L233.4 81.6L234.9 80.5L236.5 79.5L238.0 78.5L239.5 77.4L241.1 76.4L242.6 75.3L244.2 74.2L245.7 73.2L247.2 72.2L248.8 71.1L250.3 70.1L251.8 69.0L253.4 67.9L254.9 66.9L256.5 65.8L258.0 64.8" fill="none" stroke="#1a6b4a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="194.7" cy="108.0" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="89.3" cy="180.0" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="253.0" y="146.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="131.5" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="89.3" y="148.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="194.7" y="148.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="117.5" y="208.0" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−3</text><text x="220.7" y="116.0" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(2, 1)</text><text x="51.3" y="186.0" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−1, −2)</text><text x="88.1" y="55.2" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">y = x² − 3</text><text x="226.4" y="62.8" text-anchor="middle" font-size="13" fill="#1a6b4a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">y = x − 1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">兩個紅點同時在兩個圖形上。</figcaption></figure></div>
:::
直線從拋物線中間穿過去，剛好碰到兩次。7.1 求兩條曲線之間的面積，第一步就是這樣找交點。

== 驗算與錯法
**驗算。** 用另一個方程式：$2^2-3=1$，$(-1)^2-3=-2$，兩點也都在拋物線上。

**常見錯法一。** 只寫 $x=2,-1$ 就停下來。題目要的是點，要把 $y$ 也算出來。

**常見錯法二。** 分解成 $(x+2)(x-1)$。乘開是 $x^2+x-2$，中間項的符號不對。分解完花三秒乘回去檢查。
::::

:::quiz P.1 截距
$y=x^2-9$ 的 $x$ 截距是？
- [ ] $-9$ :: 這是令 $x=0$ 得到的，是 $y$ 截距。
- [ ] 只有 $3$ :: $x^2=9$ 有兩個解。$(-3)^2-9=0$，$-3$ 也是。
- [x] $3$ 和 $-3$ :: 對。令 $y=0$，$x^2=9$，$x=\pm3$。
- [ ] 沒有 :: 沒有實數解的是 $x^2+9=0$。
:::

:::quiz P.1 對稱
$x=y^2$ 的圖形有哪一種對稱？
- [x] 對稱於 $x$ 軸 :: 對。$y$ 換成 $-y$：$(-y)^2=y^2$，方程式不變。它是一條躺著的拋物線，開口向右。
- [ ] 對稱於 $y$ 軸 :: $x$ 換成 $-x$ 得 $-x=y^2$，方程式變了。
- [ ] 對稱於原點 :: 兩個都換得 $-x=y^2$，方程式變了。例如 $(1,1)$ 在圖形上，$(-1,-1)$ 不在。
:::

## 線性模型與變化率 {#p2 P.2}

:::why
LM35 這種溫度感測器，溫度每升高 $1\,^\circ\text C$，輸出電壓增加 $10$ 毫伏。這個「每一單位輸入，換來多少輸出」就是斜率，資料表上叫靈敏度。量到 $250$ 毫伏，就知道是 $25\,^\circ\text C$。整個 2.1 到 2.5 都在問同一件事：曲線上每一點的斜率是多少。
:::

### 斜率

:::definition 直線的斜率（Slope of a line）
通過 $(x_1,y_1)$ 和 $(x_2,y_2)$ 的直線，$x_1\ne x_2$ 時，斜率是
$$m=\frac{y_2-y_1}{x_2-x_1}=\frac{\Delta y}{\Delta x}$$
:::

$\Delta$ 是希臘字母 delta，讀作「變化量」。$\Delta x=x_2-x_1$ 是水平走了多少，$\Delta y=y_2-y_1$ 是鉛直走了多少。注意 $\Delta x$ 是**一個**數，不是 $\Delta$ 乘 $x$。

斜率的意思是：**往右走 $1$，高度變化多少**。$m=3$ 表示往右 $1$、往上 $3$；$m=-2$ 表示往右 $1$、往下 $2$。

| 直線的樣子（由左往右看） | 斜率 |
|---|---|
| 往上 | $m\gt0$ |
| 往下 | $m\lt0$ |
| 水平 | $m=0$ |
| 鉛直 | 沒有定義（分母 $x_2-x_1=0$） |

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 190px;max-width:190px"><svg viewBox="0 0 230 170" role="img" aria-label="往上的直線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 128.8L212.4 128.8" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 128.8L211.0 132.3L211.0 125.3Z" fill="#55504a"/><path d="M46.3 158.0L46.3 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M46.3 12.0L49.8 19.0L42.8 19.0Z" fill="#55504a"/><path d="M12.0 137.6L13.3 136.9L14.6 136.2L15.9 135.6L17.2 134.9L18.4 134.3L19.7 133.6L21.0 133.0L22.3 132.3L23.6 131.6L24.9 131.0L26.2 130.3L27.4 129.7L28.7 129.0L30.0 128.4L31.3 127.7L32.6 127.0L33.9 126.4L35.2 125.7L36.5 125.1L37.8 124.4L39.0 123.8L40.3 123.1L41.6 122.4L42.9 121.8L44.2 121.1L45.5 120.5L46.8 119.8L48.1 119.2L49.3 118.5L50.6 117.8L51.9 117.2L53.2 116.5L54.5 115.9L55.8 115.2L57.1 114.6L58.4 113.9L59.6 113.3L60.9 112.6L62.2 111.9L63.5 111.3L64.8 110.6L66.1 110.0L67.4 109.3L68.6 108.7L69.9 108.0L71.2 107.3L72.5 106.7L73.8 106.0L75.1 105.4L76.4 104.7L77.7 104.1L79.0 103.4L80.2 102.7L81.5 102.1L82.8 101.4L84.1 100.8L85.4 100.1L86.7 99.5L88.0 98.8L89.2 98.1L90.5 97.5L91.8 96.8L93.1 96.2L94.4 95.5L95.7 94.9L97.0 94.2L98.3 93.5L99.5 92.9L100.8 92.2L102.1 91.6L103.4 90.9L104.7 90.3L106.0 89.6L107.3 88.9L108.6 88.3L109.9 87.6L111.1 87.0L112.4 86.3L113.7 85.7L115.0 85.0L116.3 84.3L117.6 83.7L118.9 83.0L120.2 82.4L121.4 81.7L122.7 81.1L124.0 80.4L125.3 79.7L126.6 79.1L127.9 78.4L129.2 77.8L130.5 77.1L131.7 76.5L133.0 75.8L134.3 75.1L135.6 74.5L136.9 73.8L138.2 73.2L139.5 72.5L140.8 71.9L142.0 71.2L143.3 70.5L144.6 69.9L145.9 69.2L147.2 68.6L148.5 67.9L149.8 67.3L151.0 66.6L152.3 65.9L153.6 65.3L154.9 64.6L156.2 64.0L157.5 63.3L158.8 62.7L160.1 62.0L161.3 61.3L162.6 60.7L163.9 60.0L165.2 59.4L166.5 58.7L167.8 58.1L169.1 57.4L170.4 56.7L171.7 56.1L172.9 55.4L174.2 54.8L175.5 54.1L176.8 53.5L178.1 52.8L179.4 52.2L180.7 51.5L182.0 50.8L183.2 50.2L184.5 49.5L185.8 48.9L187.1 48.2L188.4 47.6L189.7 46.9L191.0 46.2L192.2 45.6L193.5 44.9L194.8 44.3L196.1 43.6L197.4 43.0L198.7 42.3L200.0 41.6L201.3 41.0L202.5 40.3L203.8 39.7L205.1 39.0L206.4 38.4L207.7 37.7L209.0 37.0L210.3 36.4L211.6 35.7L212.8 35.1L214.1 34.4L215.4 33.8L216.7 33.1L218.0 32.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="80.7" cy="102.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="183.7" cy="50.0" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><path d="M80.7 102.5L183.7 102.5L183.7 50.0" fill="none" stroke="#a86b07" stroke-width="1.6" stroke-dasharray="4 3" stroke-linejoin="round"/><text x="213.0" y="142.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="53.3" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="135.6" y="118.5" text-anchor="middle" font-size="13" fill="#a86b07" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Δx &gt; 0</text><text x="179.7" y="84.2" text-anchor="end" font-size="11" fill="#a86b07" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Δy &gt; 0</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">往上，$m\gt0$</figcaption></figure><figure style="margin:0;flex:1 1 190px;max-width:190px"><svg viewBox="0 0 230 170" role="img" aria-label="往下的直線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 128.8L212.4 128.8" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 128.8L211.0 132.3L211.0 125.3Z" fill="#55504a"/><path d="M46.3 158.0L46.3 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M46.3 12.0L49.8 19.0L42.8 19.0Z" fill="#55504a"/><path d="M12.0 14.9L13.3 15.6L14.6 16.2L15.9 16.9L17.2 17.5L18.4 18.2L19.7 18.9L21.0 19.5L22.3 20.2L23.6 20.8L24.9 21.5L26.2 22.1L27.4 22.8L28.7 23.5L30.0 24.1L31.3 24.8L32.6 25.4L33.9 26.1L35.2 26.7L36.5 27.4L37.8 28.1L39.0 28.7L40.3 29.4L41.6 30.0L42.9 30.7L44.2 31.3L45.5 32.0L46.8 32.7L48.1 33.3L49.3 34.0L50.6 34.6L51.9 35.3L53.2 35.9L54.5 36.6L55.8 37.3L57.1 37.9L58.4 38.6L59.6 39.2L60.9 39.9L62.2 40.5L63.5 41.2L64.8 41.9L66.1 42.5L67.4 43.2L68.6 43.8L69.9 44.5L71.2 45.1L72.5 45.8L73.8 46.5L75.1 47.1L76.4 47.8L77.7 48.4L79.0 49.1L80.2 49.7L81.5 50.4L82.8 51.1L84.1 51.7L85.4 52.4L86.7 53.0L88.0 53.7L89.2 54.3L90.5 55.0L91.8 55.7L93.1 56.3L94.4 57.0L95.7 57.6L97.0 58.3L98.3 58.9L99.5 59.6L100.8 60.3L102.1 60.9L103.4 61.6L104.7 62.2L106.0 62.9L107.3 63.5L108.6 64.2L109.9 64.9L111.1 65.5L112.4 66.2L113.7 66.8L115.0 67.5L116.3 68.1L117.6 68.8L118.9 69.5L120.2 70.1L121.4 70.8L122.7 71.4L124.0 72.1L125.3 72.7L126.6 73.4L127.9 74.1L129.2 74.7L130.5 75.4L131.7 76.0L133.0 76.7L134.3 77.3L135.6 78.0L136.9 78.6L138.2 79.3L139.5 80.0L140.8 80.6L142.0 81.3L143.3 81.9L144.6 82.6L145.9 83.2L147.2 83.9L148.5 84.6L149.8 85.2L151.0 85.9L152.3 86.5L153.6 87.2L154.9 87.8L156.2 88.5L157.5 89.2L158.8 89.8L160.1 90.5L161.3 91.1L162.6 91.8L163.9 92.4L165.2 93.1L166.5 93.8L167.8 94.4L169.1 95.1L170.4 95.7L171.7 96.4L172.9 97.0L174.2 97.7L175.5 98.4L176.8 99.0L178.1 99.7L179.4 100.3L180.7 101.0L182.0 101.6L183.2 102.3L184.5 103.0L185.8 103.6L187.1 104.3L188.4 104.9L189.7 105.6L191.0 106.2L192.2 106.9L193.5 107.6L194.8 108.2L196.1 108.9L197.4 109.5L198.7 110.2L200.0 110.8L201.3 111.5L202.5 112.2L203.8 112.8L205.1 113.5L206.4 114.1L207.7 114.8L209.0 115.4L210.3 116.1L211.6 116.8L212.8 117.4L214.1 118.1L215.4 118.7L216.7 119.4L218.0 120.0" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="80.7" cy="50.0" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="183.7" cy="102.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><path d="M80.7 50.0L80.7 102.5L183.7 102.5" fill="none" stroke="#a86b07" stroke-width="1.6" stroke-dasharray="4 3" stroke-linejoin="round"/><text x="213.0" y="142.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="53.3" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="132.2" y="118.5" text-anchor="middle" font-size="13" fill="#a86b07" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Δx &gt; 0</text><text x="85.7" y="79.2" text-anchor="start" font-size="11" fill="#a86b07" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Δy &lt; 0</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">往下，$m\lt0$</figcaption></figure><figure style="margin:0;flex:1 1 190px;max-width:190px"><svg viewBox="0 0 230 170" role="img" aria-label="水平線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 128.8L212.4 128.8" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 128.8L211.0 132.3L211.0 125.3Z" fill="#55504a"/><path d="M46.3 158.0L46.3 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M46.3 12.0L49.8 19.0L42.8 19.0Z" fill="#55504a"/><path d="M12.0 70.4L13.3 70.4L14.6 70.4L15.9 70.4L17.2 70.4L18.4 70.4L19.7 70.4L21.0 70.4L22.3 70.4L23.6 70.4L24.9 70.4L26.2 70.4L27.4 70.4L28.7 70.4L30.0 70.4L31.3 70.4L32.6 70.4L33.9 70.4L35.2 70.4L36.5 70.4L37.8 70.4L39.0 70.4L40.3 70.4L41.6 70.4L42.9 70.4L44.2 70.4L45.5 70.4L46.8 70.4L48.1 70.4L49.3 70.4L50.6 70.4L51.9 70.4L53.2 70.4L54.5 70.4L55.8 70.4L57.1 70.4L58.4 70.4L59.6 70.4L60.9 70.4L62.2 70.4L63.5 70.4L64.8 70.4L66.1 70.4L67.4 70.4L68.6 70.4L69.9 70.4L71.2 70.4L72.5 70.4L73.8 70.4L75.1 70.4L76.4 70.4L77.7 70.4L79.0 70.4L80.2 70.4L81.5 70.4L82.8 70.4L84.1 70.4L85.4 70.4L86.7 70.4L88.0 70.4L89.2 70.4L90.5 70.4L91.8 70.4L93.1 70.4L94.4 70.4L95.7 70.4L97.0 70.4L98.3 70.4L99.5 70.4L100.8 70.4L102.1 70.4L103.4 70.4L104.7 70.4L106.0 70.4L107.3 70.4L108.6 70.4L109.9 70.4L111.1 70.4L112.4 70.4L113.7 70.4L115.0 70.4L116.3 70.4L117.6 70.4L118.9 70.4L120.2 70.4L121.4 70.4L122.7 70.4L124.0 70.4L125.3 70.4L126.6 70.4L127.9 70.4L129.2 70.4L130.5 70.4L131.7 70.4L133.0 70.4L134.3 70.4L135.6 70.4L136.9 70.4L138.2 70.4L139.5 70.4L140.8 70.4L142.0 70.4L143.3 70.4L144.6 70.4L145.9 70.4L147.2 70.4L148.5 70.4L149.8 70.4L151.0 70.4L152.3 70.4L153.6 70.4L154.9 70.4L156.2 70.4L157.5 70.4L158.8 70.4L160.1 70.4L161.3 70.4L162.6 70.4L163.9 70.4L165.2 70.4L166.5 70.4L167.8 70.4L169.1 70.4L170.4 70.4L171.7 70.4L172.9 70.4L174.2 70.4L175.5 70.4L176.8 70.4L178.1 70.4L179.4 70.4L180.7 70.4L182.0 70.4L183.2 70.4L184.5 70.4L185.8 70.4L187.1 70.4L188.4 70.4L189.7 70.4L191.0 70.4L192.2 70.4L193.5 70.4L194.8 70.4L196.1 70.4L197.4 70.4L198.7 70.4L200.0 70.4L201.3 70.4L202.5 70.4L203.8 70.4L205.1 70.4L206.4 70.4L207.7 70.4L209.0 70.4L210.3 70.4L211.6 70.4L212.8 70.4L214.1 70.4L215.4 70.4L216.7 70.4L218.0 70.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="80.7" cy="70.4" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="183.7" cy="70.4" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="213.0" y="142.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="53.3" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="132.2" y="61.4" text-anchor="middle" font-size="13" fill="#a86b07" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Δy = 0</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">水平，$m=0$</figcaption></figure><figure style="margin:0;flex:1 1 190px;max-width:190px"><svg viewBox="0 0 230 170" role="img" aria-label="鉛直線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 128.8L212.4 128.8" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 128.8L211.0 132.3L211.0 125.3Z" fill="#55504a"/><path d="M46.3 158.0L46.3 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M46.3 12.0L49.8 19.0L42.8 19.0Z" fill="#55504a"/><path d="M132.2 152.2L132.2 23.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="132.2" cy="105.4" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="132.2" cy="41.2" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="213.0" y="142.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="53.3" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="140.2" y="73.3" text-anchor="start" font-size="13" fill="#a86b07" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Δx = 0</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">鉛直，$m$ 沒有定義</figcaption></figure></div>
:::

「斜率是 $0$」和「斜率沒有定義」是兩回事。水平線有斜率，就是 $0$。鉛直線沒有斜率。

:::widget ch_p_line 拖兩個點，看直線怎麼變
直接在圖上拖 $P$ 或 $Q$，或用滑桿。看 $\Delta x$、$\Delta y$ 和斜率，再看下面的方程式怎麼寫出來。按「鉛直」，看分母變成 $0$ 會發生什麼事。綠線是通過原點的平行線，橘線是通過原點的垂直線，比較它們的斜率。
:::

:::example chP/P.2/1 兩點求斜率
求通過 $(-1,1)$ 和 $(5,3)$ 的直線斜率。

== 步驟
- $(x_1,y_1)=(-1,1),\quad(x_2,y_2)=(5,3)$ :: 先寫清楚誰是第一點、誰是第二點，後面就不會混。
- $\Delta y=3-1=2$ :: 鉛直方向上升 $2$。
- $\Delta x=5-(-1)=5+1=6$ :: 減去負數等於加。括號要寫出來。
- $m=\frac{\Delta y}{\Delta x}=\frac26=\frac13$ :: $y$ 的變化在分子，$x$ 的變化在分母。

== 換個順序
把兩點對調：$m=\frac{1-3}{-1-5}=\frac{-2}{-6}=\frac13$。上下同時變號，結果一樣。重點是分子、分母要用**同一個順序**。

== 驗算與錯法
**驗算。** 從 $(-1,1)$ 往右 $3$、往上 $1$ 到 $(2,2)$，再往右 $3$、往上 $1$ 到 $(5,3)$，剛好走到第二點。

**常見錯法一。** $\frac{5-(-1)}{3-1}=3$，上下顛倒。

**常見錯法二。** $\frac{3-1}{-1-5}=-\frac13$，分子和分母的順序不同。圖上第二點比較右邊也比較高，直線往上，斜率不可能是負的。
:::

:::example chP/P.2/2 水平線的斜率 [fold]
求通過 $(-2,5)$ 和 $(3,5)$ 的直線斜率。

== 步驟
- $\Delta y=5-5=0$ :: 兩點一樣高。
- $\Delta x=3-(-2)=5$ :: 水平方向走了 $5$。
- $m=\frac05=0$ :: $0$ 除以不是 $0$ 的數，等於 $0$。

== 圖形
兩點高度都是 $5$，直線是水平線 $y=5$。往右走多少都不會升高，所以斜率是 $0$。

== 驗算與錯法
**驗算。** 直線上再取一點 $(0,5)$，和 $(-2,5)$ 算斜率：$\frac{5-5}{0-(-2)}=0$，一致。

**常見錯法。** 寫「斜率不存在」。不存在的是分母為 $0$ 的情形，例如 $(5,-2)$ 和 $(5,3)$，$\frac{3-(-2)}{5-5}=\frac50$，那是鉛直線。$\frac05=0$，$\frac50$ 沒有定義。
:::

::::example chP/P.2/3 內插與外插
已知 $(1,-3),(3,5),(5,b),(a,1)$ 在同一條直線上，求 $a$、$b$。

== 步驟
- $m=\frac{5-(-3)}{3-1}=\frac82=4$ :: 用兩個已知點求斜率。同一條直線上，任兩點算出來的斜率都相同，這是整題的關鍵。
- $\frac{b-5}{5-3}=4$ :: 用 $(3,5)$ 和 $(5,b)$ 再算一次斜率，令它等於 $4$。
- $b-5=8\ \Rightarrow\ b=13$ :: 兩邊同乘 $2$，再加 $5$。
- $\frac{1-(-3)}{a-1}=4$ :: 用 $(1,-3)$ 和 $(a,1)$。
- $4=4(a-1)$ :: 分子是 $1+3=4$，兩邊同乘 $a-1$。$a\ne1$，因為 $x=1$ 時高度是 $-3$，不是 $1$。
- $a-1=1\ \Rightarrow\ a=2$ :: 兩邊除以 $4$。

== 內插與外插
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:320px"><svg viewBox="0 0 250 200" role="img" aria-label="內插" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 144.0L232.4 144.0" stroke="#55504a" stroke-width="1.2"/><path d="M238.0 144.0L231.0 147.5L231.0 140.5Z" fill="#55504a"/><path d="M29.4 188.0L29.4 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M29.4 12.0L32.9 19.0L25.9 19.0Z" fill="#55504a"/><path d="M64.2 147.0L64.2 141.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M133.7 147.0L133.7 141.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M203.2 147.0L203.2 141.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M26.4 100.0L32.4 100.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M26.4 29.6L32.4 29.6" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M48.5 186.2L49.6 185.2L50.6 184.1L51.7 183.0L52.7 182.0L53.8 180.9L54.8 179.8L55.9 178.8L56.9 177.7L58.0 176.6L59.0 175.6L60.1 174.5L61.2 173.4L62.2 172.4L63.3 171.3L64.3 170.2L65.4 169.2L66.4 168.1L67.5 167.0L68.5 166.0L69.6 164.9L70.6 163.8L71.7 162.8L72.7 161.7L73.8 160.6L74.9 159.6L75.9 158.5L77.0 157.4L78.0 156.4L79.1 155.3L80.1 154.2L81.2 153.2L82.2 152.1L83.3 151.0L84.3 150.0L85.4 148.9L86.4 147.8L87.5 146.8L88.6 145.7L89.6 144.6L90.7 143.6L91.7 142.5L92.8 141.4L93.8 140.4L94.9 139.3L95.9 138.2L97.0 137.2L98.0 136.1L99.1 135.0L100.2 134.0L101.2 132.9L102.3 131.8L103.3 130.8L104.4 129.7L105.4 128.6L106.5 127.6L107.5 126.5L108.6 125.4L109.6 124.4L110.7 123.3L111.7 122.2L112.8 121.2L113.9 120.1L114.9 119.0L116.0 118.0L117.0 116.9L118.1 115.8L119.1 114.8L120.2 113.7L121.2 112.6L122.3 111.5L123.3 110.5L124.4 109.4L125.4 108.3L126.5 107.3L127.6 106.2L128.6 105.1L129.7 104.1L130.7 103.0L131.8 101.9L132.8 100.9L133.9 99.8L134.9 98.7L136.0 97.7L137.0 96.6L138.1 95.5L139.1 94.5L140.2 93.4L141.3 92.3L142.3 91.3L143.4 90.2L144.4 89.1L145.5 88.1L146.5 87.0L147.6 85.9L148.6 84.9L149.7 83.8L150.7 82.7L151.8 81.7L152.8 80.6L153.9 79.5L155.0 78.5L156.0 77.4L157.1 76.3L158.1 75.3L159.2 74.2L160.2 73.1L161.3 72.1L162.3 71.0L163.4 69.9L164.4 68.9L165.5 67.8L166.5 66.7L167.6 65.7L168.7 64.6L169.7 63.5L170.8 62.5L171.8 61.4L172.9 60.3L173.9 59.3L175.0 58.2L176.0 57.1L177.1 56.1L178.1 55.0L179.2 53.9L180.3 52.9L181.3 51.8L182.4 50.7L183.4 49.7L184.5 48.6L185.5 47.5L186.6 46.5L187.6 45.4L188.7 44.3L189.7 43.3L190.8 42.2L191.8 41.1L192.9 40.1L194.0 39.0L195.0 37.9L196.1 36.9L197.1 35.8L198.2 34.7L199.2 33.7L200.3 32.6L201.3 31.5L202.4 30.5L203.4 29.4L204.5 28.3L205.5 27.3L206.6 26.2L207.7 25.1L208.7 24.1L209.8 23.0L210.8 21.9L211.9 20.9L212.9 19.8L214.0 18.7L215.0 17.7L216.1 16.6L217.1 15.5" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="64.2" cy="170.4" r="4" fill="#2c3e7a" stroke="#2c3e7a" stroke-width="1.8"/><circle cx="133.7" cy="100.0" r="4" fill="#2c3e7a" stroke="#2c3e7a" stroke-width="1.8"/><circle cx="98.9" cy="135.2" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="203.2" cy="29.6" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="233.0" y="158.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="36.4" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="64.2" y="160.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="133.7" y="160.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><text x="203.2" y="160.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">5</text><text x="22.4" y="104.0" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">5</text><text x="22.4" y="33.6" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">13</text><text x="90.9" y="130.2" text-anchor="end" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">內插 (2, 1)</text><text x="194.2" y="31.6" text-anchor="end" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">外插 (5, 13)</text><text x="141.7" y="108.0" text-anchor="start" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(3, 5)</text><text x="73.2" y="178.4" text-anchor="start" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(1, −3)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">藍點已知，紅點是推算出來的。$y$ 軸的刻度壓縮過，真正的斜率是 $4$。</figcaption></figure></div>
:::
$a=2$ 在已知的 $1$ 和 $3$ **之間**，叫**內插**（interpolation）。$b$ 對應的 $x=5$ 在已知範圍**外面**，叫**外插**（extrapolation）。

工程上兩者的風險不同。感測器只在 $0$ 到 $100$ 度校正過，用直線估 $50$ 度通常沒問題，估 $300$ 度就可能差很多，因為那裡不一定還是直線。

== 驗算與錯法
**驗算。** 直線是 $y=4x-7$（下一小節會學怎麼寫）。代 $x=1,2,3,5$ 得 $-3,1,5,13$，四點全部在上面。

**常見錯法。** 看到 $(a,1)$ 就把 $1$ 當成 $x$。括號裡第一個是 $x$，第二個是 $y$。
::::

### 直線方程式的寫法

一條直線需要「一個點」和「斜率」。給的資料不同，用的寫法不同，但是都來自同一個想法：直線上任何一點 $(x,y)$ 和已知點 $(x_1,y_1)$ 算出來的斜率都是 $m$，也就是 $\frac{y-y_1}{x-x_1}=m$。

| 名稱 | 方程式 | 什麼時候用 |
|---|---|---|
| **點斜式**（point-slope form） | $y-y_1=m(x-x_1)$ | 知道一點和斜率。微積分最常用 |
| **兩點式**（two-point form） | $y-y_1=\left(\frac{y_2-y_1}{x_2-x_1}\right)(x-x_1)$ | 知道兩點，$x_1\ne x_2$ |
| **斜截式**（slope-intercept form） | $y=mx+b$ | 知道斜率和 $y$ 截距 $b$ |
| **一般式**（general form） | $ax+by+c=0$，$a$、$b$ 不同時為 $0$ | 所有直線都能寫，包含鉛直線 |
| 鉛直線 | $x=a$ | 斜率沒有定義 |
| 水平線 | $y=b$ | 斜率 $0$ |

兩點式就是點斜式，只是斜率要先自己算。斜截式也是點斜式，點取 $(0,b)$：$y-b=m(x-0)$。所以真正要記的只有**點斜式**。

一般式 $ax+by+c=0$ 在 $b\ne0$ 時可以解出 $y=-\frac abx-\frac cb$，所以斜率是 $-\frac ab$。因為圖形是直線，這種方程式叫**線性方程式**（linear equation）。

:::example chP/P.2/u1 點斜式
求通過 $(1,3)$、斜率 $m=2$ 的直線方程式。

== 步驟
- $\frac{y-3}{x-1}=2$ :: 直線上任何一點 $(x,y)$ 和 $(1,3)$ 算斜率，都是 $2$。
- $y-3=2(x-1)$ :: 兩邊同乘 $x-1$，這就是點斜式。寫成這樣之後，$x=1$ 也可以代了。
- $y=2(x-1)+3$ :: 移項。講義的答案停在這裡，已經是正確的直線方程式。
- $y=2x+1$ :: 展開整理成斜截式，$2x-2+3$。兩種寫法是同一條直線。

== 為什麼留著括號有用
$y=2(x-1)+3$ 一眼就看得出通過 $(1,3)$、斜率 $2$。它還可以這樣讀：從 $(1,3)$ 出發，$x$ 每離開 $1$ 一單位，$y$ 就離開 $3$ 兩單位。[3.9 的線性近似](optimization.html#differential)就是用這種寫法。

== 驗算與錯法
**驗算。** 代 $x=1$：$2(0)+3=3$，通過 $(1,3)$。代 $x=2$：$2(1)+3=5$，從 $3$ 到 $5$ 上升 $2$，斜率對。

**常見錯法。** $y+3=2(x+1)$，把座標的正負號弄反。公式裡是**減去**座標。點是 $(1,3)$，寫 $y-3$、$x-1$；點是 $(-1,-3)$，才寫 $y+3$、$x+1$。
:::

:::example chP/P.2/u2 兩點式
求通過 $(1,5)$ 和 $(-3,7)$ 的直線方程式，並寫成斜截式。

== 步驟
- $m=\frac{7-5}{-3-1}=\frac2{-4}=-\frac12$ :: 先求斜率。順序都是第二點減第一點。
- $y-5=-\frac12(x-1)$ :: 用點 $(1,5)$ 寫點斜式。
- $y=-\frac12x+\frac12+5$ :: 把 $-\frac12$ 乘進括號，$-\frac12\cdot(-1)=+\frac12$。
- $y=-\frac12x+\frac{11}2$ :: $\frac12+5=\frac12+\frac{10}2=\frac{11}2$。這是斜截式。

== 用另一點也可以
改用 $(-3,7)$：$y-7=-\frac12(x+3)$，$y=-\frac12x-\frac32+7=-\frac12x+\frac{11}2$。答案一樣。考試時可以用一點寫、另一點檢查。

== 驗算與錯法
**驗算。** $x=1$：$-\frac12+\frac{11}2=5$。$x=-3$：$\frac32+\frac{11}2=7$。兩點都對。

**常見錯法。** 展開時寫成 $-\frac12x-\frac12+5$，負號沒有乘到第二項。代 $x=1$ 得 $4$，不是 $5$，馬上看得出錯。
:::

:::example chP/P.2/u3 斜截式 [fold]
求斜率 $3$、$y$ 截距 $-4$ 的直線方程式。

== 步驟
- $m=3,\quad b=-4$ :: $y$ 截距就是斜截式 $y=mx+b$ 裡的 $b$。
- $y=3x+(-4)=3x-4$ :: 直接代入，加負數等於減。

== 從點斜式來看
$y$ 截距 $-4$ 就是通過 $(0,-4)$。點斜式：$y-(-4)=3(x-0)$，$y+4=3x$，$y=3x-4$。

== 驗算與錯法
**驗算。** $x=0$ 時 $y=-4$，碰到 $y$ 軸的高度正確。$x=1$ 時 $y=-1$，上升 $3$，斜率正確。

**常見錯法。** 把 $-4$ 當成 $x$ 截距，寫 $y=3(x+4)$。那條線通過 $(-4,0)$，$y$ 截距是 $12$。
:::

### 平行與垂直

:::theorem 平行與垂直的斜率條件（Parallel and perpendicular lines）
設兩條都不是鉛直線，斜率是 $m_1$、$m_2$。
1. 平行：$m_1=m_2$。平移一條直線，斜率不變。
2. 垂直：$m_1m_2=-1$。也就是 $m_2=-\frac1{m_1}$，取倒數再加負號。
:::

「都不是鉛直線」這個條件要有。水平線（斜率 $0$）和鉛直線（沒有斜率）互相垂直，可是沒辦法相乘。

:::proof 為什麼垂直時 $m_1m_2=-1$
平移不影響斜率，所以讓兩條線都通過原點 $O$。往右走 $1$，第一條線上的點是 $A(1,m_1)$，第二條線上的點是 $B(1,m_2)$。

兩線垂直時，$OAB$ 是直角三角形，直角在 $O$，畢氏定理說 $\overline{OA}^2+\overline{OB}^2=\overline{AB}^2$。用距離公式：
$$(1+m_1^2)+(1+m_2^2)=(m_1-m_2)^2$$
右邊展開是 $m_1^2-2m_1m_2+m_2^2$。兩邊消去 $m_1^2$ 和 $m_2^2$，剩 $2=-2m_1m_2$，所以 $m_1m_2=-1$。
:::

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:290px"><svg viewBox="0 0 250 210" role="img" aria-label="平行線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 160.8L232.4 160.8" stroke="#55504a" stroke-width="1.2"/><path d="M238.0 160.8L231.0 164.3L231.0 157.3Z" fill="#55504a"/><path d="M49.7 198.0L49.7 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M49.7 12.0L53.2 19.0L46.2 19.0Z" fill="#55504a"/><path d="M12.0 142.2L13.4 141.2L14.8 140.2L16.2 139.3L17.7 138.3L19.1 137.3L20.5 136.3L21.9 135.4L23.3 134.4L24.7 133.4L26.1 132.4L27.5 131.5L28.9 130.5L30.4 129.5L31.8 128.5L33.2 127.6L34.6 126.6L36.0 125.6L37.4 124.6L38.8 123.6L40.2 122.7L41.7 121.7L43.1 120.7L44.5 119.7L45.9 118.8L47.3 117.8L48.7 116.8L50.1 115.8L51.6 114.9L53.0 113.9L54.4 112.9L55.8 111.9L57.2 111.0L58.6 110.0L60.0 109.0L61.4 108.0L62.9 107.0L64.3 106.1L65.7 105.1L67.1 104.1L68.5 103.1L69.9 102.2L71.3 101.2L72.7 100.2L74.1 99.2L75.6 98.3L77.0 97.3L78.4 96.3L79.8 95.3L81.2 94.4L82.6 93.4L84.0 92.4L85.5 91.4L86.9 90.4L88.3 89.5L89.7 88.5L91.1 87.5L92.5 86.5L93.9 85.6L95.3 84.6L96.8 83.6L98.2 82.6L99.6 81.7L101.0 80.7L102.4 79.7L103.8 78.7L105.2 77.8L106.6 76.8L108.0 75.8L109.5 74.8L110.9 73.8L112.3 72.9L113.7 71.9L115.1 70.9L116.5 69.9L117.9 69.0L119.4 68.0L120.8 67.0L122.2 66.0L123.6 65.1L125.0 64.1L126.4 63.1L127.8 62.1L129.2 61.2L130.7 60.2L132.1 59.2L133.5 58.2L134.9 57.2L136.3 56.3L137.7 55.3L139.1 54.3L140.5 53.3L142.0 52.4L143.4 51.4L144.8 50.4L146.2 49.4L147.6 48.5L149.0 47.5L150.4 46.5L151.8 45.5L153.2 44.6L154.7 43.6L156.1 42.6L157.5 41.6L158.9 40.6L160.3 39.7L161.7 38.7L163.1 37.7L164.5 36.7L166.0 35.8L167.4 34.8L168.8 33.8L170.2 32.8L171.6 31.9L173.0 30.9L174.4 29.9L175.8 28.9L177.3 27.9L178.7 27.0L180.1 26.0L181.5 25.0L182.9 24.0L184.3 23.1L185.7 22.1L187.2 21.1L188.6 20.1L190.0 19.2L191.4 18.2L192.8 17.2L194.2 16.2L195.6 15.3L197.0 14.3L198.5 13.3L199.9 12.3" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M50.1 197.7L51.6 196.7L53.0 195.7L54.4 194.7L55.8 193.8L57.2 192.8L58.6 191.8L60.0 190.8L61.4 189.9L62.9 188.9L64.3 187.9L65.7 186.9L67.1 186.0L68.5 185.0L69.9 184.0L71.3 183.0L72.7 182.1L74.1 181.1L75.6 180.1L77.0 179.1L78.4 178.1L79.8 177.2L81.2 176.2L82.6 175.2L84.0 174.2L85.5 173.3L86.9 172.3L88.3 171.3L89.7 170.3L91.1 169.4L92.5 168.4L93.9 167.4L95.3 166.4L96.8 165.4L98.2 164.5L99.6 163.5L101.0 162.5L102.4 161.5L103.8 160.6L105.2 159.6L106.6 158.6L108.0 157.6L109.5 156.7L110.9 155.7L112.3 154.7L113.7 153.7L115.1 152.8L116.5 151.8L117.9 150.8L119.4 149.8L120.8 148.8L122.2 147.9L123.6 146.9L125.0 145.9L126.4 144.9L127.8 144.0L129.2 143.0L130.7 142.0L132.1 141.0L133.5 140.1L134.9 139.1L136.3 138.1L137.7 137.1L139.1 136.2L140.5 135.2L142.0 134.2L143.4 133.2L144.8 132.2L146.2 131.3L147.6 130.3L149.0 129.3L150.4 128.3L151.8 127.4L153.2 126.4L154.7 125.4L156.1 124.4L157.5 123.5L158.9 122.5L160.3 121.5L161.7 120.5L163.1 119.6L164.5 118.6L166.0 117.6L167.4 116.6L168.8 115.6L170.2 114.7L171.6 113.7L173.0 112.7L174.4 111.7L175.8 110.8L177.3 109.8L178.7 108.8L180.1 107.8L181.5 106.9L182.9 105.9L184.3 104.9L185.7 103.9L187.2 103.0L188.6 102.0L190.0 101.0L191.4 100.0L192.8 99.0L194.2 98.1L195.6 97.1L197.0 96.1L198.5 95.1L199.9 94.2L201.3 93.2L202.7 92.2L204.1 91.2L205.5 90.3L206.9 89.3L208.3 88.3L209.8 87.3L211.2 86.4L212.6 85.4L214.0 84.4L215.4 83.4L216.8 82.4L218.2 81.5L219.6 80.5L221.0 79.5L222.5 78.5L223.9 77.6L225.3 76.6L226.7 75.6L228.1 74.6L229.5 73.7L230.9 72.7L232.3 71.7L233.8 70.7L235.2 69.8L236.6 68.8L238.0 67.8" fill="none" stroke="#1a6b4a" stroke-width="2.4" stroke-linejoin="round"/><path d="M143.8 56.6L143.8 119.9" stroke="#a86b07" stroke-width="2"/><path d="M143.8 125.5L140.3 118.5L147.3 118.5Z" fill="#a86b07"/><text x="233.0" y="174.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="56.7" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="150.8" y="90.1" text-anchor="start" font-size="13" fill="#a86b07" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">平移</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">平行：往下平移，傾斜程度不變，$m_1=m_2$</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:290px"><svg viewBox="0 0 250 239" role="img" aria-label="垂直兩線的證明" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 151.8L232.4 151.8" stroke="#55504a" stroke-width="1.2"/><path d="M238.0 151.8L231.0 155.2L231.0 148.2Z" fill="#55504a"/><path d="M119.6 227.0L119.6 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M119.6 12.0L123.1 19.0L116.1 19.0Z" fill="#55504a"/><path d="M119.6 151.8L173.4 178.6L173.4 44.2Z" fill="#fdf0ec" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M12.0 98.0L13.4 98.7L14.8 99.4L16.2 100.1L17.6 100.8L19.1 101.5L20.5 102.2L21.9 102.9L23.3 103.6L24.7 104.3L26.1 105.1L27.5 105.8L28.9 106.5L30.4 107.2L31.8 107.9L33.2 108.6L34.6 109.3L36.0 110.0L37.4 110.7L38.8 111.4L40.2 112.1L41.7 112.8L43.1 113.5L44.5 114.2L45.9 114.9L47.3 115.6L48.7 116.3L50.1 117.0L51.6 117.8L53.0 118.5L54.4 119.2L55.8 119.9L57.2 120.6L58.6 121.3L60.0 122.0L61.4 122.7L62.9 123.4L64.3 124.1L65.7 124.8L67.1 125.5L68.5 126.2L69.9 126.9L71.3 127.6L72.7 128.3L74.2 129.0L75.6 129.7L77.0 130.5L78.4 131.2L79.8 131.9L81.2 132.6L82.6 133.3L84.0 134.0L85.5 134.7L86.9 135.4L88.3 136.1L89.7 136.8L91.1 137.5L92.5 138.2L93.9 138.9L95.3 139.6L96.8 140.3L98.2 141.0L99.6 141.7L101.0 142.4L102.4 143.2L103.8 143.9L105.2 144.6L106.6 145.3L108.0 146.0L109.5 146.7L110.9 147.4L112.3 148.1L113.7 148.8L115.1 149.5L116.5 150.2L117.9 150.9L119.3 151.6L120.8 152.3L122.2 153.0L123.6 153.7L125.0 154.4L126.4 155.1L127.8 155.8L129.2 156.6L130.7 157.3L132.1 158.0L133.5 158.7L134.9 159.4L136.3 160.1L137.7 160.8L139.1 161.5L140.5 162.2L141.9 162.9L143.4 163.6L144.8 164.3L146.2 165.0L147.6 165.7L149.0 166.4L150.4 167.1L151.8 167.8L153.2 168.5L154.7 169.3L156.1 170.0L157.5 170.7L158.9 171.4L160.3 172.1L161.7 172.8L163.1 173.5L164.5 174.2L166.0 174.9L167.4 175.6L168.8 176.3L170.2 177.0L171.6 177.7L173.0 178.4L174.4 179.1L175.9 179.8L177.3 180.5L178.7 181.2L180.1 182.0L181.5 182.7L182.9 183.4L184.3 184.1L185.7 184.8L187.2 185.5L188.6 186.2L190.0 186.9L191.4 187.6L192.8 188.3L194.2 189.0L195.6 189.7L197.0 190.4L198.4 191.1L199.9 191.8L201.3 192.5L202.7 193.2L204.1 193.9L205.5 194.6L206.9 195.4L208.3 196.1L209.7 196.8L211.2 197.5L212.6 198.2L214.0 198.9L215.4 199.6L216.8 200.3L218.2 201.0L219.6 201.7L221.1 202.4L222.5 203.1L223.9 203.8L225.3 204.5L226.7 205.2L228.1 205.9L229.5 206.6L230.9 207.3L232.4 208.1L233.8 208.8L235.2 209.5L236.6 210.2L238.0 210.9" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M82.6 225.7L84.0 222.8L85.5 220.0L86.9 217.2L88.3 214.4L89.7 211.5L91.1 208.7L92.5 205.9L93.9 203.1L95.3 200.3L96.8 197.4L98.2 194.6L99.6 191.8L101.0 189.0L102.4 186.1L103.8 183.3L105.2 180.5L106.6 177.7L108.0 174.9L109.5 172.0L110.9 169.2L112.3 166.4L113.7 163.6L115.1 160.8L116.5 157.9L117.9 155.1L119.3 152.3L120.8 149.5L122.2 146.6L123.6 143.8L125.0 141.0L126.4 138.2L127.8 135.4L129.2 132.5L130.7 129.7L132.1 126.9L133.5 124.1L134.9 121.2L136.3 118.4L137.7 115.6L139.1 112.8L140.5 110.0L141.9 107.1L143.4 104.3L144.8 101.5L146.2 98.7L147.6 95.8L149.0 93.0L150.4 90.2L151.8 87.4L153.2 84.6L154.7 81.7L156.1 78.9L157.5 76.1L158.9 73.3L160.3 70.5L161.7 67.6L163.1 64.8L164.5 62.0L166.0 59.2L167.4 56.3L168.8 53.5L170.2 50.7L171.6 47.9L173.0 45.1L174.4 42.2L175.9 39.4L177.3 36.6L178.7 33.8L180.1 30.9L181.5 28.1L182.9 25.3L184.3 22.5L185.7 19.7L187.2 16.8L188.6 14.0" fill="none" stroke="#1a6b4a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="173.4" cy="178.6" r="4" fill="#2c3e7a" stroke="#2c3e7a" stroke-width="1.8"/><circle cx="173.4" cy="44.2" r="4" fill="#1a6b4a" stroke="#1a6b4a" stroke-width="1.8"/><text x="233.0" y="165.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="126.6" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="175.4" y="197.6" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">A(1, m₁)</text><text x="181.4" y="54.2" text-anchor="start" font-size="13" fill="#1a6b4a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">B(1, m₂)</text><text x="108.6" y="166.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">O</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">垂直：$OAB$ 是直角三角形，圖中 $m_1=-\frac12$、$m_2=2$</figcaption></figure></div>
:::

用一般式寫更快。直線 $L$ 是 $ax+by=c$，斜率 $-\frac ab$：

:::strategy 平行線與垂直線的快速寫法
- 和 $L$ 平行：設成 $ax+by=d$。左邊照抄，右邊換一個待定的數。
- 和 $L$ 垂直：設成 $bx-ay=d$。係數對調，其中一個變號，斜率變成 $\frac ba$。

再把要通過的點代進去求 $d$。
:::

:::example chP/P.2/u4 平行線與垂直線
求通過 $(2,-1)$，且 (a) 平行於、(b) 垂直於直線 $3x-y=-1$ 的直線方程式。

== 步驟
**(a) 平行**

- 設 $3x-y=d$ :: 左邊的係數不變，斜率就不變。只有 $d$ 還不知道。
- $d=3\cdot2-(-1)=6+1=7$ :: 直線要通過 $(2,-1)$，代進去等式要成立。減負一等於加一。
- $3x-y=7$ :: 也就是 $y=3x-7$。

**(b) 垂直**

- 設 $x+3y=d$ :: 原來的係數是 $3$ 和 $-1$。對調並改一個符號，變成 $1$ 和 $3$。
- $d=2+3\cdot(-1)=-1$ :: 代入 $(2,-1)$。
- $x+3y=-1$ :: 也就是 $y=-\frac13x-\frac13$。

== 用斜率做
原直線改寫成 $y=3x+1$，斜率 $3$。

(a) 平行線斜率也是 $3$：$y-(-1)=3(x-2)$，$y=3x-7$。

(b) 垂直線斜率是 $-\frac13$：$y+1=-\frac13(x-2)$，兩邊乘 $3$ 得 $3y+3=-x+2$，即 $x+3y=-1$。兩種方法答案相同。

== 驗算與錯法
**驗算。** 斜率相乘：$3\cdot\left(-\frac13\right)=-1$，垂直。兩條線都代 $(2,-1)$：$3\cdot2+1=7$，$2-3=-1$，都成立。

**常見錯法一。** 垂直線的斜率只取倒數 $\frac13$，或只變號 $-3$。兩個動作都要做。

**常見錯法二。** 直接從 $3x-y=-1$ 讀出斜率 $-1$ 或 $-3$。要先寫成 $y=\cdots$，$-y=-3x-1$，再乘 $-1$ 得 $y=3x+1$。
:::

:::quiz P.2 斜率
馬達通電後，$t=2$ 秒時轉速 $300$ rpm，$t=5$ 秒時 $1200$ rpm。這段時間轉速的平均變化率是多少？
- [ ] $400$ rpm／秒 :: 只算了 $1200\div3$，忘了減掉開頭的 $300$。
- [ ] $240$ rpm／秒 :: 這是 $1200\div5$，當成從 $t=0$、轉速 $0$ 開始。
- [x] $300$ rpm／秒 :: 對。$\frac{1200-300}{5-2}=\frac{900}3=300$。斜率就是平均變化率，單位是「$y$ 的單位／$x$ 的單位」。
:::

:::quiz P.2 垂直
和 $y=-2x+5$ 垂直的直線，斜率是多少？
- [x] $\frac12$ :: 對。$-2\cdot\frac12=-1$。
- [ ] $2$ :: 只變了號，沒有取倒數。$-2\cdot2=-4$。
- [ ] $-\frac12$ :: 只取倒數，沒有變號。$-2\cdot\left(-\frac12\right)=1$。
- [ ] $-2$ :: 這是平行線的斜率。
:::

## 函數與定義域 {#p3 P.3}

:::why
車上的電腦讀到油門開度，要決定噴多少油。同一個開度，每次都要得到同一個答案，機器才控制得了。「給一個輸入，得到唯一一個輸出」就是函數。這一節要會兩件事：看懂函數的寫法，知道哪些輸入可以放進去。
:::

### 函數是一台機器

:::definition 函數（Function）
**函數** $f$ 是一個規則：對集合 $X$ 裡的每一個 $x$，都指定集合 $Y$ 裡**恰好一個** $y$。寫成 $f:X\to Y$，$y=f(x)$。

- $X$ 叫**定義域**（domain），記作 $D(f)$，是所有可以放進去的輸入。
- $Y$ 叫**對應域**（codomain），是輸出所在的集合。
- 真正跑得出來的輸出，全部收集起來叫**值域**（range），記作 $R(f)$。值域包含於對應域，不一定相等。
:::

「恰好一個」有兩個意思：每個 $x$ 都要有輸出，而且不能有兩個。兩個不同的 $x$ 得到同一個 $y$ 是可以的。

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 176" role="img" aria-label="是函數" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><ellipse cx="61" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><ellipse cx="169" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><path d="M71.7 53.3L152.7 53.3" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 53.3L151.3 56.8L151.3 49.8Z" fill="#2c3e7a"/><path d="M71.7 96.7L152.7 96.7" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 96.7L151.3 100.2L151.3 93.2Z" fill="#2c3e7a"/><path d="M71.7 140.1L153.3 99.2" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 96.7L153.6 103.0L150.4 96.7Z" fill="#2c3e7a"/><text x="55.3" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="55.3" y="101.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="55.3" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><text x="174.7" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">a</text><text x="174.7" y="101.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">b</text><text x="174.7" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">c</text><text x="61.4" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">X</text><text x="168.6" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">是函數。$2$ 和 $3$ 共用 $b$ 沒關係。值域是 $\{a,b\}$</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 176" role="img" aria-label="不是函數" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><ellipse cx="61" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><ellipse cx="169" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><path d="M71.7 53.3L152.7 53.3" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 53.3L151.3 56.8L151.3 49.8Z" fill="#2c3e7a"/><path d="M71.7 96.7L152.7 96.7" stroke="#c0392b" stroke-width="1.8"/><path d="M158.3 96.7L151.3 100.2L151.3 93.2Z" fill="#c0392b"/><path d="M71.7 96.7L153.3 137.6" stroke="#c0392b" stroke-width="1.8"/><path d="M158.3 140.1L150.4 140.1L153.6 133.8Z" fill="#c0392b"/><path d="M71.7 140.1L152.7 140.1" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 140.1L151.3 143.6L151.3 136.6Z" fill="#2c3e7a"/><text x="55.3" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="55.3" y="101.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="55.3" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><text x="174.7" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">a</text><text x="174.7" y="101.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">b</text><text x="174.7" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">c</text><text x="61.4" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">X</text><text x="168.6" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">不是函數。$2$ 有兩個輸出</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 176" role="img" aria-label="不是函數，2 沒有輸出" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><ellipse cx="61" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><ellipse cx="169" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><path d="M71.7 53.3L152.7 53.3" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 53.3L151.3 56.8L151.3 49.8Z" fill="#2c3e7a"/><path d="M71.7 140.1L152.7 140.1" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 140.1L151.3 143.6L151.3 136.6Z" fill="#2c3e7a"/><text x="55.3" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="55.3" y="101.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="55.3" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><text x="174.7" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">a</text><text x="174.7" y="101.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">b</text><text x="174.7" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">c</text><text x="61.4" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">X</text><text x="168.6" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">不是從 $X$ 出發的函數。$2$ 沒有輸出</figcaption></figure></div>
:::

例如 $f(x)=x^2$，對應域可以寫 $\mathbb R$，可是平方不會是負的，值域只有 $[0,\infty)$。

:::example chP/P.3/u1 自變數與應變數
在 $y=2+8x-3x^2$ 中，指出自變數與應變數。

== 步驟
- 自變數（independent variable）：$x$ :: 我們可以自由挑選的那個數，也就是機器的輸入。
- 應變數（dependent variable）：$y$ :: $x$ 決定之後，$y$ 就跟著決定，它「依賴」$x$。
- $x=1:\ y=2+8-3=7$ :: 挑 $x=1$，$y$ 只能是 $7$，沒有選擇的餘地。

== 用機器想
輸入 $x$ → 平方乘 $-3$、本身乘 $8$、加 $2$ → 輸出 $y$。實驗課裡，你轉旋鈕控制的是自變數，儀表顯示的是應變數。

字母不重要。$s=2+8t-3t^2$ 是同一個函數，自變數改叫 $t$，應變數改叫 $s$。

== 驗算與錯法
**驗算。** 反過來挑 $y=2$：$8x-3x^2=0$，$x=0$ 或 $x=\frac83$，有兩個 $x$。所以在這個式子裡，$y$ 沒辦法唯一決定 $x$，不適合把 $y$ 當自變數。

**常見錯法。** 以為自變數一定叫 $x$。要看誰是輸入，不是看字母。
:::

### $f(x)$ 不是 $f$ 乘 $x$

$f$ 是函數的名字，括號裡放輸入，$f(x)$ 整個代表輸出。讀作「$f$ of $x$」。括號在這裡表示「放進去」，不是乘法。

最好用的讀法是把 $x$ 看成**空格**：

$$f(x)=x^2-2x\quad\text{就是}\quad f(\square)=(\square)^2-2(\square)$$

不管要代什麼，數字或一整串式子，都整包放進每一個空格，外面加括號。

:::example chP/P.3/u2 函數記號
把 $y=\frac{1-x}2$ 用函數記號寫出來，並求 $x=3$ 時的函數值。

== 步驟
- $f(x)=\frac{1-x}2$ :: 替這個規則取名 $f$，$y$ 改寫成 $f(x)$。
- $f(3)=\frac{1-3}2$ :: 每一個 $x$ 都換成 $3$。
- $f(3)=\frac{-2}2=-1$ :: 這個 $-1$ 叫**函數值**（function value）。

== 記號的好處
$f(3)=-1$ 一句話就說完「輸入 $3$，輸出 $-1$」，圖上就是點 $(3,-1)$。用 $y$ 的話要說「當 $x=3$ 時 $y=-1$」。同時有好幾個函數時，也可以叫 $f$、$g$、$h$ 來區分。

== 驗算與錯法
**驗算。** 反推：$\frac{1-x}2=-1$，$1-x=-2$，$x=3$，走得回來。

**常見錯法。** 把 $f(3)$ 看成 $f\cdot3=\frac{1-x}2\cdot3$。$f(3)$ 是把 $3$ 放進去，不是乘。
:::

:::example chP/P.3/u3 代入一整串式子
$f(x)=x^2-2x$。求 $f(2)$、$f(x+\Delta x)$ 與 $\frac{f(x+\Delta x)-f(x)}{\Delta x}$。

== 步驟
**$f(2)$**

- $f(2)=2^2-2\cdot2=4-4=0$ :: 空格裡放 $2$。

**$f(x+\Delta x)$**

- $f(x+\Delta x)=(x+\Delta x)^2-2(x+\Delta x)$ :: 空格裡放一整串 $x+\Delta x$，兩個地方都要換，而且加括號。
- $(x+\Delta x)^2=x^2+2x\Delta x+(\Delta x)^2$ :: 完全平方公式，把 $\Delta x$ 當成一個字母。
- $-2(x+\Delta x)=-2x-2\Delta x$ :: 負號要乘到兩項。
- $f(x+\Delta x)=x^2+2x\Delta x+(\Delta x)^2$
  $-2x-2\Delta x$ :: 合起來，沒有同類項可以併。

**差商**

- $f(x+\Delta x)-f(x)=f(x+\Delta x)-x^2+2x$ :: 減去整個 $f(x)$，$-(x^2-2x)=-x^2+2x$，第二項變正。
- $=2x\Delta x+(\Delta x)^2-2\Delta x$ :: $x^2$ 抵消，$-2x$ 和 $+2x$ 抵消。剩下的每一項都有 $\Delta x$，這是算對的訊號。
- $=\Delta x\,(2x+\Delta x-2)$ :: 提出公因式 $\Delta x$。
- $\frac{f(x+\Delta x)-f(x)}{\Delta x}=2x+\Delta x-2$ :: $\Delta x\ne0$，可以約掉。

== 這個分式是什麼
$\frac{f(x+\Delta x)-f(x)}{\Delta x}$ 叫**差商**（difference quotient）。它就是斜率公式：兩點是 $(x,f(x))$ 和 $(x+\Delta x,f(x+\Delta x))$，分子是高度差，分母是水平差。

這一題幫你把 [2.1](derivatives.html#tangent) 最花時間的代數先做完。2.1 只多問一句：$\Delta x$ 越來越靠近 $0$ 時，這個斜率靠近多少？

== 驗算與錯法
**驗算。** 取 $x=3$、$\Delta x=1$。直接算：$f(4)-f(3)=8-3=5$，除以 $1$ 是 $5$。用公式：$2\cdot3+1-2=5$。

**常見錯法一。** $f(x+\Delta x)=x^2-2x+\Delta x$。這是 $f(x)+\Delta x$，只把 $\Delta x$ 接在後面，沒有放進空格。

**常見錯法二。** 減 $f(x)$ 時沒加括號，寫成 $\cdots-x^2-2x$。結果 $x$ 的一次項消不掉，約不了 $\Delta x$。消不掉就回頭檢查這裡。
:::

### 定義域：哪些數可以放進去

題目沒有另外說明時，定義域是**所有讓式子算得出來的實數**。到目前為止，只有兩件事會讓式子算不出來：

:::strategy 找定義域
1. **分母不能是 $0$**：令分母 $\ne0$。
2. **偶次方根裡面不能是負的**：$\sqrt{\ \ }$ 裡面 $\ge0$。立方根沒有這個限制，$\sqrt[3]{-8}=-2$。

兩種都有時，兩個條件要同時成立。5.1 學對數時會再加第三條：$\ln$ 裡面要是正的。
:::

:::widget ch_p_domain 定義域、值域與鉛直線
拉鉛直線掃過圖形。底下的綠帶是**定義域**，也就是圖形投影到 $x$ 軸的影子；左邊的紫帶是**值域**，投影到 $y$ 軸的影子。看鉛直線和圖形交幾次：$0$ 次表示這個 $x$ 不在定義域，$2$ 次表示它不是 $y$ 對 $x$ 的函數。
:::

::::example chP/P.3/u4 求定義域與值域
求下列函數的定義域與值域。
a. $f(x)=\sqrt{x-1}$　　b. $f(x)=\begin{cases}1-x,&x\lt1\\\sqrt{x-1},&x\ge1\end{cases}$

== 步驟
**a.**

- $x-1\ge0\ \Rightarrow\ x\ge1$ :: 根號裡面不能是負的。兩邊加 $1$，不等號方向不變。
- 定義域 $[1,\infty)$ :: $x=1$ 時 $\sqrt0=0$，算得出來，所以包含 $1$。
- $\sqrt{x-1}\ge0$ :: 根號的值不會是負的，所以值域裡沒有負數。
- 任給 $k\ge0$，取 $x=k^2+1$，則 $\sqrt{x-1}=\sqrt{k^2}=k$ :: 反過來確認每一個 $k\ge0$ 都真的跑得出來。$k\ge0$，所以 $\sqrt{k^2}=k$。
- 值域 $[0,\infty)$ :: 上面兩步合起來。

**b.**

- $x\lt1$ 用 $1-x$，$x\ge1$ 用 $\sqrt{x-1}$ :: 用兩條以上的式子定義、各管一段的函數，叫**分段定義函數**（piecewise-defined function）。先看 $x$ 落在哪一段，再選式子。
- 定義域 $\mathbb R$ :: 兩段合起來蓋住所有實數。第一段是多項式，沒有限制；第二段只用在 $x\ge1$，根號裡不會是負的。
- $x\lt1$ 時 $1-x\gt0$ :: 這一段的輸出是所有正數，不含 $0$。
- $x\ge1$ 時 $\sqrt{x-1}\ge0$ :: 由 a. 知道這一段的輸出是 $[0,\infty)$，含 $0$。
- 值域 $[0,\infty)$ :: 兩段的輸出取聯集。

== 圖形
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:360px"><svg viewBox="0 0 300 184" role="img" aria-label="分段函數" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 138.5L282.4 138.5" stroke="#55504a" stroke-width="1.2"/><path d="M288.0 138.5L281.0 142.0L281.0 135.0Z" fill="#55504a"/><path d="M86.6 172.0L86.6 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M86.6 12.0L90.1 19.0L83.1 19.0Z" fill="#55504a"/><path d="M123.9 141.5L123.9 135.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M198.5 141.5L198.5 135.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M273.1 141.5L273.1 135.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M83.6 101.3L89.6 101.3" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M83.6 64.1L89.6 64.1" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M12.0 26.9L12.7 27.6L13.4 28.3L14.1 29.0L14.8 29.7L15.5 30.4L16.2 31.1L16.9 31.8L17.6 32.5L18.3 33.2L19.0 33.9L19.7 34.6L20.4 35.3L21.1 36.0L21.8 36.7L22.5 37.3L23.2 38.0L23.9 38.7L24.6 39.4L25.3 40.1L26.0 40.8L26.7 41.5L27.4 42.2L28.1 42.9L28.8 43.6L29.5 44.3L30.2 45.0L30.9 45.7L31.6 46.4L32.3 47.1L33.0 47.8L33.7 48.5L34.4 49.2L35.1 49.9L35.8 50.6L36.5 51.3L37.2 52.0L37.9 52.7L38.6 53.4L39.3 54.1L40.0 54.8L40.7 55.5L41.4 56.2L42.1 56.9L42.8 57.6L43.5 58.3L44.2 59.0L44.9 59.7L45.6 60.4L46.3 61.1L47.0 61.8L47.7 62.5L48.4 63.2L49.1 63.9L49.8 64.6L50.5 65.3L51.2 66.0L51.9 66.7L52.6 67.3L53.3 68.0L54.0 68.7L54.7 69.4L55.4 70.1L56.1 70.8L56.8 71.5L57.5 72.2L58.2 72.9L58.9 73.6L59.6 74.3L60.3 75.0L61.0 75.7L61.7 76.4L62.4 77.1L63.1 77.8L63.7 78.5L64.4 79.2L65.1 79.9L65.8 80.6L66.5 81.3L67.2 82.0L67.9 82.7L68.6 83.4L69.3 84.1L70.0 84.8L70.7 85.5L71.4 86.2L72.1 86.9L72.8 87.6L73.5 88.3L74.2 89.0L74.9 89.7L75.6 90.4L76.3 91.1L77.0 91.8L77.7 92.5L78.4 93.2L79.1 93.9L79.8 94.6L80.5 95.3L81.2 96.0L81.9 96.7L82.6 97.3L83.3 98.0L84.0 98.7L84.7 99.4L85.4 100.1L86.1 100.8L86.8 101.5L87.5 102.2L88.2 102.9L88.9 103.6L89.6 104.3L90.3 105.0L91.0 105.7L91.7 106.4L92.4 107.1L93.1 107.8L93.8 108.5L94.5 109.2L95.2 109.9L95.9 110.6L96.6 111.3L97.3 112.0L98.0 112.7L98.7 113.4L99.4 114.1L100.1 114.8L100.8 115.5L101.5 116.2L102.2 116.9L102.9 117.6L103.6 118.3L104.3 119.0L105.0 119.7L105.7 120.4L106.4 121.1L107.1 121.8L107.8 122.5L108.5 123.2L109.2 123.9L109.9 124.6L110.6 125.3L111.3 126.0L112.0 126.7L112.7 127.3L113.4 128.0L114.1 128.7L114.8 129.4L115.5 130.1L116.2 130.8L116.9 131.5L117.6 132.2L118.3 132.9L119.0 133.6L119.7 134.3L120.4 135.0L121.1 135.7L121.8 136.4L122.5 137.1L123.2 137.8L123.9 138.5" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M123.9 138.5L124.9 132.3L125.9 129.8L127.0 127.8L128.0 126.2L129.0 124.7L130.0 123.4L131.1 122.2L132.1 121.1L133.1 120.0L134.1 119.0L135.2 118.0L136.2 117.1L137.2 116.3L138.3 115.4L139.3 114.6L140.3 113.8L141.3 113.1L142.4 112.3L143.4 111.6L144.4 110.9L145.4 110.2L146.5 109.6L147.5 108.9L148.5 108.3L149.5 107.7L150.6 107.0L151.6 106.4L152.6 105.9L153.6 105.3L154.7 104.7L155.7 104.2L156.7 103.6L157.7 103.1L158.8 102.5L159.8 102.0L160.8 101.5L161.8 101.0L162.9 100.5L163.9 100.0L164.9 99.5L165.9 99.0L167.0 98.5L168.0 98.0L169.0 97.6L170.0 97.1L171.1 96.7L172.1 96.2L173.1 95.8L174.2 95.3L175.2 94.9L176.2 94.4L177.2 94.0L178.3 93.6L179.3 93.2L180.3 92.8L181.3 92.3L182.4 91.9L183.4 91.5L184.4 91.1L185.4 90.7L186.5 90.3L187.5 89.9L188.5 89.5L189.5 89.1L190.6 88.8L191.6 88.4L192.6 88.0L193.6 87.6L194.7 87.3L195.7 86.9L196.7 86.5L197.7 86.2L198.8 85.8L199.8 85.4L200.8 85.1L201.8 84.7L202.9 84.4L203.9 84.0L204.9 83.7L205.9 83.3L207.0 83.0L208.0 82.6L209.0 82.3L210.0 82.0L211.1 81.6L212.1 81.3L213.1 81.0L214.2 80.6L215.2 80.3L216.2 80.0L217.2 79.6L218.3 79.3L219.3 79.0L220.3 78.7L221.3 78.4L222.4 78.1L223.4 77.7L224.4 77.4L225.4 77.1L226.5 76.8L227.5 76.5L228.5 76.2L229.5 75.9L230.6 75.6L231.6 75.3L232.6 75.0L233.6 74.7L234.7 74.4L235.7 74.1L236.7 73.8L237.7 73.5L238.8 73.2L239.8 72.9L240.8 72.6L241.8 72.3L242.9 72.1L243.9 71.8L244.9 71.5L245.9 71.2L247.0 70.9L248.0 70.6L249.0 70.4L250.1 70.1L251.1 69.8L252.1 69.5L253.1 69.2L254.2 69.0L255.2 68.7L256.2 68.4L257.2 68.2L258.3 67.9L259.3 67.6L260.3 67.4L261.3 67.1L262.4 66.8L263.4 66.6L264.4 66.3L265.4 66.0L266.5 65.8L267.5 65.5L268.5 65.2L269.5 65.0L270.6 64.7L271.6 64.5L272.6 64.2L273.6 64.0L274.7 63.7L275.7 63.4L276.7 63.2L277.7 62.9L278.8 62.7L279.8 62.4L280.8 62.2L281.8 61.9L282.9 61.7L283.9 61.4L284.9 61.2L285.9 61.0L287.0 60.7L288.0 60.5" fill="none" stroke="#1a6b4a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="123.9" cy="138.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><path d="M82 139V16" stroke="#8e44ad" stroke-width="4" opacity=".55"/><text x="283.0" y="152.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="93.6" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="123.9" y="154.5" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="198.5" y="154.5" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><text x="273.1" y="154.5" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">5</text><text x="79.6" y="105.3" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="79.6" y="68.1" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="15.7" y="112.5" text-anchor="start" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">y = 1 − x</text><text x="220.9" y="59.8" text-anchor="middle" font-size="13" fill="#1a6b4a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">y = √(x − 1)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">b 的圖形。$y$ 軸旁的紫線是值域 $[0,\infty)$。a 只有右邊綠色那一段。</figcaption></figure></div>
:::
左邊是往下的直線，右邊是往上彎的根號曲線，在 $(1,0)$ 接起來。影子落在 $y$ 軸上的部分，從 $0$ 開始往上，就是值域。

== 驗算與錯法
**驗算。** a. 試 $x=0$：$\sqrt{-1}$ 不是實數，$0$ 確實不在定義域。b. $f(0)=1-0=1$，$f(1)=\sqrt0=0$，$f(5)=\sqrt4=2$。

**常見錯法一。** a. 寫 $x\gt1$，漏掉端點。$x-1=0$ 是允許的，$\sqrt0=0$。

**常見錯法二。** b. 算 $f(0)$ 時兩條式子都用，寫出兩個答案。$0\lt1$，只用第一條。

**常見錯法三。** b. 只看第二條，說定義域是 $[1,\infty)$。
::::

### 怎麼判斷是不是函數

:::example chP/P.3/u5 從方程式判斷
判斷 $y$ 是不是 $x$ 的函數：(a) $x^2+y=1$；(b) $x+y^2=1$；(c) $x^2+y^2=1$；(d) $x^2y+xy=1$。

== 步驟
判斷的方法是解出 $y$，看每個 $x$ 是不是只得到一個 $y$。

**(a)**

- $y=1-x^2$ :: 移項。每個 $x$ 算出唯一一個 $y$，**是**函數。

**(b)**

- $y^2=1-x$ :: 移項。
- $y=\pm\sqrt{1-x}$ :: 開平方有正負兩個。例如 $x=0$ 時 $y=1$ 或 $-1$，**不是**函數。

**(c)**

- $y=\pm\sqrt{1-x^2}$ :: 也有兩個值。$x=0$ 時 $y=\pm1$，**不是**函數。它是單位圓。

**(d)**

- $y(x^2+x)=1$ :: 兩項都有 $y$，提出來。
- $y=\frac1{x^2+x}=\frac1{x(x+1)}$ :: 除以 $x^2+x$，要求 $x^2+x\ne0$。只有一個值，**是**函數。
- 定義域：$x\ne0$ 且 $x\ne-1$ :: $x(x+1)=0$ 時不能除。這兩個 $x$ 代回原式是 $0=1$，沒有任何 $y$ 可以成立。

== 看次方
一個快速的觀察：(a)、(d) 裡 $y$ 只有一次方，解出來只有一個。(b)、(c) 裡有 $y^2$，開方就跑出 $\pm$。不過這只是提示，$y^3=x$ 有三次方，每個 $x$ 還是只有一個 $y=\sqrt[3]x$，是函數。

== 驗算與錯法
**驗算。** (d) 取 $x=1$：$y=\frac12$，代回 $1\cdot\frac12+1\cdot\frac12=1$。(b) 取 $x=-3$：$y=\pm2$，代回 $-3+4=1$，兩個都對，所以真的有兩個 $y$。

**常見錯法一。** (b) 開方只寫 $y=\sqrt{1-x}$，就說是函數。漏掉負的那一個。

**常見錯法二。** (d) 只排除 $x=0$。分母是 $x(x+1)$，$x=-1$ 也會讓它變成 $0$。
:::

:::theorem 鉛直線檢定（Vertical Line Test）
曲線代表 $y$ 是 $x$ 的函數，條件是每一條鉛直線和它**最多交一次**。
:::

理由很直接。鉛直線 $x=a$ 上所有的點，$x$ 都是 $a$。交兩次，表示同一個輸入 $a$ 有兩個輸出。「最多」一次包含不相交，那只表示 $a$ 不在定義域。

::::example chP/P.3/u6 用鉛直線檢定 [fold]
$x+y^2=1$ 是否表示 $y$ 是 $x$ 的函數？用圖形回答。

== 步驟
- 圖形是開口向左的拋物線，頂點 $(1,0)$ :: 改寫成 $x=1-y^2$。$y^2$ 最小是 $0$，所以 $x$ 最大是 $1$。
- 取鉛直線 $x=-1$ :: 挑一條會穿過圖形的線。講義也是用這一條。
- $-1+y^2=1\ \Rightarrow\ y^2=2\ \Rightarrow\ y=\pm\sqrt2$ :: 代入求交點。
- 交點 $(-1,\sqrt2)$ 和 $(-1,-\sqrt2)$，共兩個 :: 同一個 $x$ 有兩個 $y$。
- 不是函數 :: 只要有**一條**鉛直線交兩次，就不通過檢定。

== 圖形
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:300px"><svg viewBox="0 0 260 234" role="img" aria-label="x + y² = 1 與鉛直線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 117.0L242.4 117.0" stroke="#55504a" stroke-width="1.2"/><path d="M248.0 117.0L241.0 120.5L241.0 113.5Z" fill="#55504a"/><path d="M143.1 222.0L143.1 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M143.1 12.0L146.6 19.0L139.6 19.0Z" fill="#55504a"/><path d="M55.7 120.0L55.7 114.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M99.4 120.0L99.4 114.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M186.8 120.0L186.8 114.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M140.1 73.2L146.1 73.2" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M12.0 204.5L17.8 203.0L23.5 201.6L29.0 200.1L34.5 198.7L39.9 197.2L45.2 195.8L50.4 194.3L55.5 192.8L60.5 191.4L65.4 189.9L70.2 188.5L74.9 187.0L79.5 185.5L84.1 184.1L88.5 182.6L92.8 181.2L97.0 179.7L101.2 178.2L105.2 176.8L109.1 175.3L113.0 173.9L116.7 172.4L120.3 171.0L123.9 169.5L127.3 168.0L130.7 166.6L133.9 165.1L137.1 163.7L140.1 162.2L143.1 160.8L146.0 159.3L148.7 157.8L151.4 156.4L154.0 154.9L156.5 153.5L158.8 152.0L161.1 150.5L163.3 149.1L165.4 147.6L167.4 146.2L169.3 144.7L171.1 143.2L172.8 141.8L174.4 140.3L175.9 138.9L177.3 137.4L178.6 136.0L179.8 134.5L180.9 133.0L182.0 131.6L182.9 130.1L183.7 128.7L184.4 127.2L185.1 125.7L185.6 124.3L186.0 122.8L186.4 121.4L186.6 119.9L186.8 118.5L186.8 117.0L186.8 115.5L186.6 114.1L186.4 112.6L186.0 111.2L185.6 109.7L185.1 108.2L184.4 106.8L183.7 105.3L182.9 103.9L182.0 102.4L180.9 101.0L179.8 99.5L178.6 98.0L177.3 96.6L175.9 95.1L174.4 93.7L172.8 92.2L171.1 90.8L169.3 89.3L167.4 87.8L165.4 86.4L163.3 84.9L161.1 83.5L158.8 82.0L156.5 80.5L154.0 79.1L151.4 77.6L148.7 76.2L146.0 74.7L143.1 73.2L140.1 71.8L137.1 70.3L133.9 68.9L130.7 67.4L127.3 66.0L123.9 64.5L120.3 63.0L116.7 61.6L113.0 60.1L109.1 58.7L105.2 57.2L101.2 55.8L97.0 54.3L92.8 52.8L88.5 51.4L84.1 49.9L79.5 48.5L74.9 47.0L70.2 45.5L65.4 44.1L60.5 42.6L55.5 41.2L50.4 39.7L45.2 38.3L39.9 36.8L34.5 35.3L29.0 33.9L23.5 32.4L17.8 31.0L12.0 29.5" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M99.4 217.6L99.4 16.4" fill="none" stroke="#c0392b" stroke-width="2" stroke-linejoin="round"/><circle cx="99.4" cy="55.1" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="99.4" cy="178.9" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="243.0" y="131.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="150.1" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="55.7" y="133.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−2</text><text x="99.4" y="133.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="186.8" y="133.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="136.1" y="77.2" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="93.4" y="75.1" text-anchor="end" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−1, √2)</text><text x="93.4" y="168.9" text-anchor="end" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−1, −√2)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">紅線 $x=-1$ 和圖形交兩次。</figcaption></figure></div>
:::

== 驗算與錯法
**驗算。** $-1+(\sqrt2)^2=1$，$-1+(-\sqrt2)^2=1$，兩點都在圖形上。

**常見錯法。** 挑 $x=1$，發現只交一次，就說是函數。要**每一條**都最多交一次才行，不能只挑一條剛好合格的。
::::

::::example chP/P.3/u7 看圖判斷 [fold]
判斷下列三張圖是否表示 $y$ 是 $x$ 的函數。
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 170" role="img" aria-label="a 三次型曲線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 85.0L212.4 85.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 85.0L211.0 88.5L211.0 81.5Z" fill="#55504a"/><path d="M115.0 158.0L115.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M115.0 12.0L118.5 19.0L111.5 19.0Z" fill="#55504a"/><path d="M20.8 14.6L21.9 21.2L23.1 27.6L24.3 33.8L25.5 39.8L26.7 45.6L27.9 51.2L29.0 56.5L30.2 61.7L31.4 66.7L32.6 71.5L33.8 76.1L35.0 80.5L36.1 84.7L37.3 88.7L38.5 92.6L39.7 96.2L40.9 99.7L42.1 103.0L43.2 106.2L44.4 109.2L45.6 112.0L46.8 114.7L48.0 117.2L49.2 119.5L50.3 121.7L51.5 123.8L52.7 125.7L53.9 127.4L55.1 129.1L56.3 130.5L57.4 131.9L58.6 133.1L59.8 134.2L61.0 135.1L62.2 135.9L63.4 136.6L64.5 137.2L65.7 137.7L66.9 138.1L68.1 138.3L69.3 138.4L70.5 138.5L71.6 138.4L72.8 138.2L74.0 138.0L75.2 137.6L76.4 137.1L77.6 136.6L78.7 136.0L79.9 135.3L81.1 134.5L82.3 133.6L83.5 132.7L84.7 131.6L85.8 130.6L87.0 129.4L88.2 128.2L89.4 126.9L90.6 125.6L91.8 124.2L92.9 122.8L94.1 121.3L95.3 119.7L96.5 118.2L97.7 116.5L98.9 114.9L100.0 113.2L101.2 111.5L102.4 109.7L103.6 107.9L104.8 106.1L106.0 104.3L107.1 102.4L108.3 100.6L109.5 98.7L110.7 96.8L111.9 94.9L113.1 93.0L114.2 91.1L115.4 89.2L116.6 87.3L117.8 85.4L119.0 83.5L120.2 81.6L121.3 79.8L122.5 77.9L123.7 76.1L124.9 74.3L126.1 72.5L127.3 70.8L128.4 69.1L129.6 67.4L130.8 65.7L132.0 64.1L133.2 62.6L134.4 61.1L135.5 59.6L136.7 58.2L137.9 56.8L139.1 55.5L140.3 54.3L141.5 53.1L142.6 51.9L143.8 50.9L145.0 49.9L146.2 49.0L147.4 48.2L148.6 47.4L149.7 46.7L150.9 46.1L152.1 45.6L153.3 45.2L154.5 44.9L155.7 44.7L156.8 44.5L158.0 44.5L159.2 44.6L160.4 44.8L161.6 45.1L162.8 45.5L163.9 46.0L165.1 46.6L166.3 47.4L167.5 48.2L168.7 49.3L169.9 50.4L171.0 51.6L172.2 53.0L173.4 54.6L174.6 56.3L175.8 58.1L177.0 60.0L178.1 62.2L179.3 64.4L180.5 66.8L181.7 69.4L182.9 72.1L184.1 75.0L185.2 78.1L186.4 81.3L187.6 84.7L188.8 88.3L190.0 92.0L191.2 96.0L192.3 100.1L193.5 104.4L194.7 108.8L195.9 113.5L197.1 118.4L198.3 123.4L199.4 128.7L200.6 134.1L201.8 139.8L203.0 145.7L204.2 151.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="213.0" y="99.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="122.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">(a)</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 170" role="img" aria-label="b 橢圓" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 85.0L212.4 85.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 85.0L211.0 88.5L211.0 81.5Z" fill="#55504a"/><path d="M115.0 158.0L115.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M115.0 12.0L118.5 19.0L111.5 19.0Z" fill="#55504a"/><path d="M187.7 85.0L187.6 83.6L187.3 82.2L186.8 80.8L186.1 79.4L185.2 78.1L184.1 76.7L182.9 75.4L181.4 74.1L179.8 72.8L178.0 71.6L176.0 70.4L173.8 69.3L171.5 68.2L169.0 67.1L166.4 66.1L163.6 65.1L160.8 64.2L157.7 63.3L154.6 62.6L151.4 61.8L148.0 61.2L144.6 60.5L141.1 60.0L137.5 59.5L133.8 59.1L130.1 58.8L126.4 58.6L122.6 58.4L118.8 58.3L115.0 58.2L111.2 58.3L107.4 58.4L103.6 58.6L99.9 58.8L96.2 59.1L92.5 59.5L88.9 60.0L85.4 60.5L82.0 61.2L78.6 61.8L75.4 62.6L72.3 63.3L69.2 64.2L66.4 65.1L63.6 66.1L61.0 67.1L58.5 68.2L56.2 69.3L54.0 70.4L52.0 71.6L50.2 72.8L48.6 74.1L47.1 75.4L45.9 76.7L44.8 78.1L43.9 79.4L43.2 80.8L42.7 82.2L42.4 83.6L42.3 85.0L42.4 86.4L42.7 87.8L43.2 89.2L43.9 90.6L44.8 91.9L45.9 93.3L47.1 94.6L48.6 95.9L50.2 97.2L52.0 98.4L54.0 99.6L56.2 100.7L58.5 101.8L61.0 102.9L63.6 103.9L66.4 104.9L69.2 105.8L72.3 106.7L75.4 107.4L78.6 108.2L82.0 108.8L85.4 109.5L88.9 110.0L92.5 110.5L96.2 110.9L99.9 111.2L103.6 111.4L107.4 111.6L111.2 111.7L115.0 111.8L118.8 111.7L122.6 111.6L126.4 111.4L130.1 111.2L133.8 110.9L137.5 110.5L141.1 110.0L144.6 109.5L148.0 108.8L151.4 108.2L154.6 107.4L157.7 106.7L160.8 105.8L163.6 104.9L166.4 103.9L169.0 102.9L171.5 101.8L173.8 100.7L176.0 99.6L178.0 98.4L179.8 97.2L181.4 95.9L182.9 94.6L184.1 93.3L185.2 91.9L186.1 90.6L186.8 89.2L187.3 87.8L187.6 86.4L187.7 85.0" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="213.0" y="99.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="122.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">(b)</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 170" role="img" aria-label="c 開口向下拋物線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 85.0L212.4 85.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 85.0L211.0 88.5L211.0 81.5Z" fill="#55504a"/><path d="M115.0 158.0L115.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M115.0 12.0L118.5 19.0L111.5 19.0Z" fill="#55504a"/><path d="M41.6 157.6L42.9 153.1L44.2 148.7L45.5 144.4L46.8 140.1L48.0 136.0L49.3 131.9L50.6 127.9L51.9 124.0L53.2 120.2L54.5 116.4L55.8 112.7L57.1 109.1L58.3 105.6L59.6 102.2L60.9 98.8L62.2 95.5L63.5 92.3L64.8 89.2L66.1 86.2L67.4 83.2L68.6 80.3L69.9 77.5L71.2 74.8L72.5 72.1L73.8 69.5L75.1 67.0L76.4 64.6L77.7 62.3L79.0 60.0L80.2 57.9L81.5 55.8L82.8 53.8L84.1 51.8L85.4 50.0L86.7 48.2L88.0 46.5L89.2 44.9L90.5 43.3L91.8 41.8L93.1 40.5L94.4 39.2L95.7 37.9L97.0 36.8L98.3 35.7L99.5 34.7L100.8 33.8L102.1 33.0L103.4 32.2L104.7 31.6L106.0 31.0L107.3 30.5L108.6 30.0L109.8 29.7L111.1 29.4L112.4 29.2L113.7 29.1L115.0 29.0L116.3 29.1L117.6 29.2L118.9 29.4L120.1 29.7L121.4 30.0L122.7 30.5L124.0 31.0L125.3 31.6L126.6 32.2L127.9 33.0L129.2 33.8L130.5 34.7L131.7 35.7L133.0 36.8L134.3 37.9L135.6 39.2L136.9 40.5L138.2 41.8L139.5 43.3L140.8 44.9L142.0 46.5L143.3 48.2L144.6 50.0L145.9 51.8L147.2 53.8L148.5 55.8L149.8 57.9L151.1 60.0L152.3 62.3L153.6 64.6L154.9 67.0L156.2 69.5L157.5 72.1L158.8 74.8L160.1 77.5L161.3 80.3L162.6 83.2L163.9 86.2L165.2 89.2L166.5 92.3L167.8 95.5L169.1 98.8L170.4 102.2L171.6 105.6L172.9 109.1L174.2 112.7L175.5 116.4L176.8 120.2L178.1 124.0L179.4 127.9L180.7 131.9L182.0 136.0L183.2 140.1L184.5 144.4L185.8 148.7L187.1 153.1L188.4 157.6" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="213.0" y="99.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="122.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">(c)</figcaption></figure></div>
:::

== 步驟
- (a) 每一條鉛直線都只交一次，**是**函數 :: 曲線上上下下沒關係。同一個高度出現好幾次，也沒關係。
- (b) 通過橢圓內部的鉛直線交兩次，**不是**函數 :: 上半、下半各一個交點。
- (c) 每一條鉛直線都只交一次，**是**函數 :: 開口向下的拋物線，和 $y=1-x^2$ 同類。

== 橢圓怎麼救
把橢圓切成上半和下半，每一半單獨看都通過檢定，各是一個函數。單位圓 $x^2+y^2=1$ 就是 $y=\sqrt{1-x^2}$ 和 $y=-\sqrt{1-x^2}$ 兩個函數合起來的。[2.5 的隱微分法](derivatives.html#implicit)會處理這種圖形。

== 驗算與錯法
**驗算。** 用尺或筆，鉛直地從左掃到右，數每個位置碰到幾次。(b) 只有最左和最右兩個端點碰一次，中間都是兩次。

**常見錯法。** 拿**水平線**去檢查，(a) 和 (c) 都交了兩次以上，就說不是函數。水平線是用來檢查另一件事，叫一對一，後面會講。
::::

:::quiz P.3 函數記號
$f(x)=x^2+3$，$f(-x)$ 是多少？
- [ ] $-x^2-3$ :: 這是 $-f(x)$，把整個輸出變號。題目是輸入變號。
- [ ] $-x^2+3$ :: 代入沒加括號。$(-x)^2=x^2$，不是 $-x^2$。
- [ ] $x^2-3$ :: $3$ 旁邊沒有 $x$，不會受影響。
- [x] $x^2+3$ :: 對。$(-x)^2+3=x^2+3$，和 $f(x)$ 相同。
:::

:::quiz P.3 定義域
$f(x)=\frac{\sqrt{x+4}}{x-1}$ 的定義域是？
- [ ] $x\ne1$ :: 只看了分母。$x=-5$ 時根號裡是 $-1$，算不出來。
- [x] $[-4,1)\cup(1,\infty)$ :: 對。$x\ge-4$ 而且 $x\ne1$，兩個條件同時成立。
- [ ] $[-4,\infty)$ :: 只看了根號。$x=1$ 時分母是 $0$。
- [ ] $(-4,\infty)$，扣掉 $1$ :: $x=-4$ 時分子是 $\sqrt0=0$，值是 $0$，算得出來，要包含。
:::

## 函數的圖形與變換 {#p3graph P.3}

:::why
示波器上有一個波形。訊號晚 $2$ 毫秒到，整條曲線往右移；放大器把電壓放大三倍，曲線被拉高；接線接反，曲線上下顛倒。形狀沒有換，只是被搬動。看得懂式子裡的 $a,b,h,k$，就不用每次重新描點。
:::

### 幾個要認得的基本圖形

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 165px;max-width:165px"><svg viewBox="0 0 180 180" role="img" aria-label="y=x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 90.0L162.4 90.0" stroke="#55504a" stroke-width="1.2"/><path d="M168.0 90.0L161.0 93.5L161.0 86.5Z" fill="#55504a"/><path d="M90.0 168.0L90.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M90.0 12.0L93.5 19.0L86.5 19.0Z" fill="#55504a"/><path d="M122.5 93.0L122.5 87.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M87.0 57.5L93.0 57.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M12.0 168.0L13.0 167.0L14.0 166.1L14.9 165.1L15.9 164.1L16.9 163.1L17.9 162.2L18.8 161.2L19.8 160.2L20.8 159.2L21.7 158.2L22.7 157.3L23.7 156.3L24.7 155.3L25.6 154.3L26.6 153.4L27.6 152.4L28.6 151.4L29.6 150.4L30.5 149.5L31.5 148.5L32.5 147.5L33.4 146.6L34.4 145.6L35.4 144.6L36.4 143.6L37.4 142.7L38.3 141.7L39.3 140.7L40.3 139.7L41.2 138.8L42.2 137.8L43.2 136.8L44.2 135.8L45.2 134.8L46.1 133.9L47.1 132.9L48.1 131.9L49.1 130.9L50.0 130.0L51.0 129.0L52.0 128.0L53.0 127.0L53.9 126.1L54.9 125.1L55.9 124.1L56.8 123.2L57.8 122.2L58.8 121.2L59.8 120.2L60.8 119.2L61.7 118.3L62.7 117.3L63.7 116.3L64.6 115.4L65.6 114.4L66.6 113.4L67.6 112.4L68.5 111.5L69.5 110.5L70.5 109.5L71.5 108.5L72.5 107.5L73.4 106.6L74.4 105.6L75.4 104.6L76.4 103.6L77.3 102.7L78.3 101.7L79.3 100.7L80.3 99.7L81.2 98.8L82.2 97.8L83.2 96.8L84.1 95.9L85.1 94.9L86.1 93.9L87.1 92.9L88.0 92.0L89.0 91.0L90.0 90.0L91.0 89.0L92.0 88.0L92.9 87.1L93.9 86.1L94.9 85.1L95.9 84.1L96.8 83.2L97.8 82.2L98.8 81.2L99.8 80.2L100.7 79.3L101.7 78.3L102.7 77.3L103.7 76.3L104.6 75.4L105.6 74.4L106.6 73.4L107.6 72.4L108.5 71.5L109.5 70.5L110.5 69.5L111.4 68.6L112.4 67.6L113.4 66.6L114.4 65.6L115.3 64.7L116.3 63.7L117.3 62.7L118.3 61.7L119.2 60.8L120.2 59.8L121.2 58.8L122.2 57.8L123.1 56.9L124.1 55.9L125.1 54.9L126.1 53.9L127.1 52.9L128.0 52.0L129.0 51.0L130.0 50.0L131.0 49.0L131.9 48.1L132.9 47.1L133.9 46.1L134.8 45.2L135.8 44.2L136.8 43.2L137.8 42.2L138.8 41.2L139.7 40.3L140.7 39.3L141.7 38.3L142.6 37.4L143.6 36.4L144.6 35.4L145.6 34.4L146.5 33.5L147.5 32.5L148.5 31.5L149.5 30.5L150.4 29.6L151.4 28.6L152.4 27.6L153.4 26.6L154.3 25.7L155.3 24.7L156.3 23.7L157.3 22.7L158.2 21.8L159.2 20.8L160.2 19.8L161.2 18.8L162.1 17.9L163.1 16.9L164.1 15.9L165.1 14.9L166.1 13.9L167.0 13.0L168.0 12.0" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="163.0" y="104.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="97.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="122.5" y="106.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="83.0" y="61.5" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=x$</figcaption></figure><figure style="margin:0;flex:1 1 165px;max-width:165px"><svg viewBox="0 0 180 180" role="img" aria-label="y=x^2，拋物線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 90.0L162.4 90.0" stroke="#55504a" stroke-width="1.2"/><path d="M168.0 90.0L161.0 93.5L161.0 86.5Z" fill="#55504a"/><path d="M90.0 168.0L90.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M90.0 12.0L93.5 19.0L86.5 19.0Z" fill="#55504a"/><path d="M122.5 93.0L122.5 87.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M87.0 57.5L93.0 57.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M40.3 13.9L41.2 16.9L42.2 19.8L43.2 22.6L44.2 25.4L45.2 28.1L46.1 30.8L47.1 33.4L48.1 35.9L49.1 38.4L50.0 40.8L51.0 43.2L52.0 45.5L53.0 47.8L53.9 50.0L54.9 52.1L55.9 54.2L56.8 56.2L57.8 58.1L58.8 60.0L59.8 61.9L60.8 63.7L61.7 65.4L62.7 67.1L63.7 68.7L64.6 70.2L65.6 71.7L66.6 73.2L67.6 74.5L68.5 75.8L69.5 77.1L70.5 78.3L71.5 79.4L72.5 80.5L73.4 81.5L74.4 82.5L75.4 83.4L76.4 84.3L77.3 85.1L78.3 85.8L79.3 86.5L80.3 87.1L81.2 87.6L82.2 88.1L83.2 88.6L84.1 88.9L85.1 89.3L86.1 89.5L87.1 89.7L88.0 89.9L89.0 90.0L90.0 90.0L91.0 90.0L92.0 89.9L92.9 89.7L93.9 89.5L94.9 89.3L95.9 88.9L96.8 88.6L97.8 88.1L98.8 87.6L99.8 87.1L100.7 86.5L101.7 85.8L102.7 85.1L103.7 84.3L104.6 83.4L105.6 82.5L106.6 81.5L107.6 80.5L108.5 79.4L109.5 78.3L110.5 77.1L111.4 75.8L112.4 74.5L113.4 73.2L114.4 71.7L115.3 70.2L116.3 68.7L117.3 67.1L118.3 65.4L119.2 63.7L120.2 61.9L121.2 60.0L122.2 58.1L123.1 56.2L124.1 54.2L125.1 52.1L126.1 50.0L127.1 47.8L128.0 45.5L129.0 43.2L130.0 40.8L131.0 38.4L131.9 35.9L132.9 33.4L133.9 30.8L134.8 28.1L135.8 25.4L136.8 22.6L137.8 19.8L138.8 16.9L139.7 13.9" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="163.0" y="104.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="97.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="122.5" y="106.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="83.0" y="61.5" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=x^2$，拋物線</figcaption></figure><figure style="margin:0;flex:1 1 165px;max-width:165px"><svg viewBox="0 0 180 180" role="img" aria-label="y=x^3" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 90.0L162.4 90.0" stroke="#55504a" stroke-width="1.2"/><path d="M168.0 90.0L161.0 93.5L161.0 86.5Z" fill="#55504a"/><path d="M90.0 168.0L90.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M90.0 12.0L93.5 19.0L86.5 19.0Z" fill="#55504a"/><path d="M122.5 93.0L122.5 87.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M87.0 57.5L93.0 57.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M47.1 164.7L48.1 159.8L49.1 155.0L50.0 150.5L51.0 146.2L52.0 142.1L53.0 138.2L53.9 134.4L54.9 130.9L55.9 127.6L56.8 124.5L57.8 121.5L58.8 118.8L59.8 116.1L60.8 113.7L61.7 111.4L62.7 109.3L63.7 107.3L64.6 105.4L65.6 103.7L66.6 102.1L67.6 100.7L68.5 99.3L69.5 98.1L70.5 97.0L71.5 96.0L72.5 95.1L73.4 94.3L74.4 93.6L75.4 93.0L76.4 92.4L77.3 91.9L78.3 91.5L79.3 91.2L80.3 90.9L81.2 90.6L82.2 90.4L83.2 90.3L84.1 90.2L85.1 90.1L86.1 90.1L87.1 90.0L88.0 90.0L89.0 90.0L90.0 90.0L91.0 90.0L92.0 90.0L92.9 90.0L93.9 89.9L94.9 89.9L95.9 89.8L96.8 89.7L97.8 89.6L98.8 89.4L99.8 89.1L100.7 88.8L101.7 88.5L102.7 88.1L103.7 87.6L104.6 87.0L105.6 86.4L106.6 85.7L107.6 84.9L108.5 84.0L109.5 83.0L110.5 81.9L111.4 80.7L112.4 79.3L113.4 77.9L114.4 76.3L115.3 74.6L116.3 72.7L117.3 70.7L118.3 68.6L119.2 66.3L120.2 63.9L121.2 61.2L122.2 58.5L123.1 55.5L124.1 52.4L125.1 49.1L126.1 45.6L127.1 41.8L128.0 37.9L129.0 33.8L130.0 29.5L131.0 25.0L131.9 20.2L132.9 15.3" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="163.0" y="104.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="97.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="122.5" y="106.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="83.0" y="61.5" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=x^3$</figcaption></figure><figure style="margin:0;flex:1 1 165px;max-width:165px"><svg viewBox="0 0 180 180" role="img" aria-label="y=sqrt x，只有 xge0" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 90.0L162.4 90.0" stroke="#55504a" stroke-width="1.2"/><path d="M168.0 90.0L161.0 93.5L161.0 86.5Z" fill="#55504a"/><path d="M90.0 168.0L90.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M90.0 12.0L93.5 19.0L86.5 19.0Z" fill="#55504a"/><path d="M122.5 93.0L122.5 87.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M87.0 57.5L93.0 57.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M90.0 90.0L91.0 84.4L92.0 82.0L92.9 80.2L93.9 78.7L94.9 77.4L95.9 76.2L96.8 75.1L97.8 74.1L98.8 73.1L99.8 72.2L100.7 71.3L101.7 70.5L102.7 69.7L103.7 68.9L104.6 68.2L105.6 67.5L106.6 66.8L107.6 66.1L108.5 65.5L109.5 64.8L110.5 64.2L111.4 63.6L112.4 63.0L113.4 62.4L114.4 61.9L115.3 61.3L116.3 60.8L117.3 60.2L118.3 59.7L119.2 59.2L120.2 58.7L121.2 58.2L122.2 57.7L123.1 57.2L124.1 56.7L125.1 56.2L126.1 55.8L127.1 55.3L128.0 54.8L129.0 54.4L130.0 54.0L131.0 53.5L131.9 53.1L132.9 52.7L133.9 52.2L134.8 51.8L135.8 51.4L136.8 51.0L137.8 50.6L138.8 50.2L139.7 49.8L140.7 49.4L141.7 49.0L142.6 48.6L143.6 48.3L144.6 47.9L145.6 47.5L146.5 47.1L147.5 46.8L148.5 46.4L149.5 46.0L150.4 45.7L151.4 45.3L152.4 45.0L153.4 44.6L154.3 44.3L155.3 43.9L156.3 43.6L157.3 43.2L158.2 42.9L159.2 42.6L160.2 42.2L161.2 41.9L162.1 41.6L163.1 41.2L164.1 40.9L165.1 40.6L166.1 40.3L167.0 40.0L168.0 39.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="163.0" y="104.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="97.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="122.5" y="106.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="83.0" y="61.5" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=\sqrt x$，只有 $x\ge0$</figcaption></figure><figure style="margin:0;flex:1 1 165px;max-width:165px"><svg viewBox="0 0 180 180" role="img" aria-label="y=|x|，V 字形" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 90.0L162.4 90.0" stroke="#55504a" stroke-width="1.2"/><path d="M168.0 90.0L161.0 93.5L161.0 86.5Z" fill="#55504a"/><path d="M90.0 168.0L90.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M90.0 12.0L93.5 19.0L86.5 19.0Z" fill="#55504a"/><path d="M122.5 93.0L122.5 87.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M87.0 57.5L93.0 57.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M12.0 12.0L13.0 13.0L14.0 13.9L14.9 14.9L15.9 15.9L16.9 16.9L17.9 17.9L18.8 18.8L19.8 19.8L20.8 20.8L21.7 21.8L22.7 22.7L23.7 23.7L24.7 24.7L25.6 25.7L26.6 26.6L27.6 27.6L28.6 28.6L29.6 29.6L30.5 30.5L31.5 31.5L32.5 32.5L33.4 33.5L34.4 34.4L35.4 35.4L36.4 36.4L37.4 37.4L38.3 38.3L39.3 39.3L40.3 40.3L41.2 41.2L42.2 42.2L43.2 43.2L44.2 44.2L45.2 45.2L46.1 46.1L47.1 47.1L48.1 48.1L49.1 49.1L50.0 50.0L51.0 51.0L52.0 52.0L53.0 52.9L53.9 53.9L54.9 54.9L55.9 55.9L56.8 56.8L57.8 57.8L58.8 58.8L59.8 59.8L60.8 60.8L61.7 61.7L62.7 62.7L63.7 63.7L64.6 64.7L65.6 65.6L66.6 66.6L67.6 67.6L68.5 68.5L69.5 69.5L70.5 70.5L71.5 71.5L72.5 72.4L73.4 73.4L74.4 74.4L75.4 75.4L76.4 76.3L77.3 77.3L78.3 78.3L79.3 79.3L80.3 80.2L81.2 81.2L82.2 82.2L83.2 83.2L84.1 84.1L85.1 85.1L86.1 86.1L87.1 87.1L88.0 88.0L89.0 89.0L90.0 90.0L91.0 89.0L92.0 88.0L92.9 87.1L93.9 86.1L94.9 85.1L95.9 84.1L96.8 83.2L97.8 82.2L98.8 81.2L99.8 80.2L100.7 79.3L101.7 78.3L102.7 77.3L103.7 76.3L104.6 75.4L105.6 74.4L106.6 73.4L107.6 72.4L108.5 71.5L109.5 70.5L110.5 69.5L111.4 68.6L112.4 67.6L113.4 66.6L114.4 65.6L115.3 64.7L116.3 63.7L117.3 62.7L118.3 61.7L119.2 60.8L120.2 59.8L121.2 58.8L122.2 57.8L123.1 56.9L124.1 55.9L125.1 54.9L126.1 53.9L127.1 52.9L128.0 52.0L129.0 51.0L130.0 50.0L131.0 49.0L131.9 48.1L132.9 47.1L133.9 46.1L134.8 45.2L135.8 44.2L136.8 43.2L137.8 42.2L138.8 41.2L139.7 40.3L140.7 39.3L141.7 38.3L142.6 37.4L143.6 36.4L144.6 35.4L145.6 34.4L146.5 33.5L147.5 32.5L148.5 31.5L149.5 30.5L150.4 29.6L151.4 28.6L152.4 27.6L153.4 26.6L154.3 25.7L155.3 24.7L156.3 23.7L157.3 22.7L158.2 21.8L159.2 20.8L160.2 19.8L161.2 18.8L162.1 17.9L163.1 16.9L164.1 15.9L165.1 14.9L166.1 13.9L167.0 13.0L168.0 12.0" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="163.0" y="104.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="97.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="122.5" y="106.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="83.0" y="61.5" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=|x|$，V 字形</figcaption></figure><figure style="margin:0;flex:1 1 165px;max-width:165px"><svg viewBox="0 0 180 180" role="img" aria-label="y = 1/x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 90.0L162.4 90.0" stroke="#55504a" stroke-width="1.2"/><path d="M168.0 90.0L161.0 93.5L161.0 86.5Z" fill="#55504a"/><path d="M90.0 168.0L90.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M90.0 12.0L93.5 19.0L86.5 19.0Z" fill="#55504a"/><path d="M122.5 93.0L122.5 87.0" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M87.0 57.5L93.0 57.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M12.0 103.5L12.4 103.6L12.9 103.7L13.3 103.8L13.7 103.8L14.1 103.9L14.6 104.0L15.0 104.1L15.4 104.2L15.8 104.2L16.3 104.3L16.7 104.4L17.1 104.5L17.5 104.6L18.0 104.7L18.4 104.8L18.8 104.8L19.3 104.9L19.7 105.0L20.1 105.1L20.5 105.2L21.0 105.3L21.4 105.4L21.8 105.5L22.2 105.6L22.7 105.7L23.1 105.8L23.5 105.9L23.9 106.0L24.4 106.1L24.8 106.2L25.2 106.3L25.6 106.4L26.1 106.5L26.5 106.6L26.9 106.7L27.4 106.9L27.8 107.0L28.2 107.1L28.6 107.2L29.1 107.3L29.5 107.5L29.9 107.6L30.3 107.7L30.8 107.8L31.2 108.0L31.6 108.1L32.0 108.2L32.5 108.4L32.9 108.5L33.3 108.6L33.8 108.8L34.2 108.9L34.6 109.1L35.0 109.2L35.5 109.4L35.9 109.5L36.3 109.7L36.7 109.8L37.2 110.0L37.6 110.2L38.0 110.3L38.4 110.5L38.9 110.7L39.3 110.8L39.7 111.0L40.2 111.2L40.6 111.4L41.0 111.6L41.4 111.7L41.9 111.9L42.3 112.1L42.7 112.3L43.1 112.5L43.6 112.7L44.0 113.0L44.4 113.2L44.8 113.4L45.3 113.6L45.7 113.8L46.1 114.1L46.6 114.3L47.0 114.6L47.4 114.8L47.8 115.0L48.3 115.3L48.7 115.6L49.1 115.8L49.5 116.1L50.0 116.4L50.4 116.7L50.8 117.0L51.2 117.3L51.7 117.6L52.1 117.9L52.5 118.2L53.0 118.5L53.4 118.8L53.8 119.2L54.2 119.5L54.7 119.9L55.1 120.3L55.5 120.6L55.9 121.0L56.4 121.4L56.8 121.8L57.2 122.2L57.6 122.6L58.1 123.1L58.5 123.5L58.9 124.0L59.3 124.5L59.8 124.9L60.2 125.4L60.6 126.0L61.1 126.5L61.5 127.0L61.9 127.6L62.3 128.2L62.8 128.8L63.2 129.4L63.6 130.0L64.0 130.7L64.5 131.4L64.9 132.1L65.3 132.8L65.7 133.6L66.2 134.3L66.6 135.1L67.0 136.0L67.5 136.8L67.9 137.8L68.3 138.7L68.7 139.7L69.2 140.7L69.6 141.7L70.0 142.8L70.4 144.0L70.9 145.2L71.3 146.5L71.7 147.8L72.1 149.2L72.6 150.6L73.0 152.1L73.4 153.7L73.9 155.4L74.3 157.2L74.7 159.1L75.1 161.0L75.6 163.1L76.0 165.4L76.4 167.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M103.6 12.3L104.0 14.6L104.4 16.9L104.9 19.0L105.3 20.9L105.7 22.8L106.1 24.6L106.6 26.3L107.0 27.9L107.4 29.4L107.9 30.8L108.3 32.2L108.7 33.5L109.1 34.8L109.6 36.0L110.0 37.2L110.4 38.3L110.8 39.3L111.3 40.3L111.7 41.3L112.1 42.2L112.5 43.2L113.0 44.0L113.4 44.9L113.8 45.7L114.3 46.4L114.7 47.2L115.1 47.9L115.5 48.6L116.0 49.3L116.4 50.0L116.8 50.6L117.2 51.2L117.7 51.8L118.1 52.4L118.5 53.0L118.9 53.5L119.4 54.0L119.8 54.6L120.2 55.1L120.7 55.5L121.1 56.0L121.5 56.5L121.9 56.9L122.4 57.4L122.8 57.8L123.2 58.2L123.6 58.6L124.1 59.0L124.5 59.4L124.9 59.7L125.3 60.1L125.8 60.5L126.2 60.8L126.6 61.2L127.1 61.5L127.5 61.8L127.9 62.1L128.3 62.4L128.8 62.7L129.2 63.0L129.6 63.3L130.0 63.6L130.5 63.9L130.9 64.2L131.3 64.4L131.7 64.7L132.2 65.0L132.6 65.2L133.0 65.4L133.4 65.7L133.9 65.9L134.3 66.2L134.7 66.4L135.2 66.6L135.6 66.8L136.0 67.0L136.4 67.3L136.9 67.5L137.3 67.7L137.7 67.9L138.1 68.1L138.6 68.3L139.0 68.4L139.4 68.6L139.8 68.8L140.3 69.0L140.7 69.2L141.1 69.3L141.6 69.5L142.0 69.7L142.4 69.8L142.8 70.0L143.3 70.2L143.7 70.3L144.1 70.5L144.5 70.6L145.0 70.8L145.4 70.9L145.8 71.1L146.2 71.2L146.7 71.4L147.1 71.5L147.5 71.6L148.0 71.8L148.4 71.9L148.8 72.0L149.2 72.2L149.7 72.3L150.1 72.4L150.5 72.5L150.9 72.7L151.4 72.8L151.8 72.9L152.2 73.0L152.6 73.1L153.1 73.3L153.5 73.4L153.9 73.5L154.3 73.6L154.8 73.7L155.2 73.8L155.6 73.9L156.1 74.0L156.5 74.1L156.9 74.2L157.3 74.3L157.8 74.4L158.2 74.5L158.6 74.6L159.0 74.7L159.5 74.8L159.9 74.9L160.3 75.0L160.7 75.1L161.2 75.2L161.6 75.2L162.0 75.3L162.5 75.4L162.9 75.5L163.3 75.6L163.7 75.7L164.2 75.8L164.6 75.8L165.0 75.9L165.4 76.0L165.9 76.1L166.3 76.2L166.7 76.2L167.1 76.3L167.6 76.4L168.0 76.5" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><text x="163.0" y="104.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="97.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="122.5" y="106.0" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="83.0" y="61.5" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=\frac1x$，$x\ne0$</figcaption></figure></div>
:::

這六張圖要能直接畫出來。後面很多函數，都是它們平移、伸縮、翻轉得到的。

### 基本變換

設 $c\gt0$，從 $y=f(x)$ 的圖形出發：

| 新的式子 | 圖形怎麼動 | 以 $f(x)=x^2$ 為例 |
|---|---|---|
| $y=f(x)+c$ | 往上移 $c$ | $x^2+1$，頂點 $(0,1)$ |
| $y=f(x)-c$ | 往下移 $c$ | $x^2-1$，頂點 $(0,-1)$ |
| $y=f(x-c)$ | 往**右**移 $c$ | $(x-1)^2$，頂點 $(1,0)$ |
| $y=f(x+c)$ | 往**左**移 $c$ | $(x+1)^2$，頂點 $(-1,0)$ |
| $y=-f(x)$ | 對 $x$ 軸翻轉（上下顛倒） | $-x^2$ |
| $y=f(-x)$ | 對 $y$ 軸翻轉（左右對調） | $(-x)^2=x^2$，看不出變化 |
| $y=-f(-x)$ | 對原點轉 $180^\circ$ | $-x^2$ |

:::predict $y=(x-3)^2$ 的頂點在 $x=3$ 還是 $x=-3$？
在 $x=3$。$x^2$ 最小發生在空格等於 $0$ 的時候。現在空格裡是 $x-3$，它等於 $0$ 時 $x=3$。

直覺的說法：$f(x-3)$ 在 $x=3$ 做的事，是 $f$ 原來在 $0$ 做的事，晚了 $3$ 才發生，所以往右移。
:::

規律是：**寫在 $f$ 外面的改變上下，照字面走；寫在括號裡面的改變左右，和直覺相反。**

### 全部合在一起

$$y=a\,f\big(b(x-h)\big)+k$$

| 參數 | 作用 |
|---|---|
| $a$ | 上下伸縮 $\lvert a\rvert$ 倍；$a\lt0$ 再上下翻轉 |
| $b$ | 左右伸縮成 $\frac1{\lvert b\rvert}$ 倍；$b\lt0$ 再左右翻轉。$b=2$ 是**壓窄**一半 |
| $h$ | 往右移 $h$（$h\lt0$ 就往左） |
| $k$ | 往上移 $k$（$k\lt0$ 就往下） |

$b\ne0$ 時，原來的點 $(p,q)$ 會搬到 $\left(\frac pb+h,\ aq+k\right)$。先伸縮和翻轉，最後才平移。

:::widget ch_p_transform 平移、伸縮、翻轉
灰色虛線是原來的 $f$，藍線是變換後的。先一次只動一個滑桿，看清楚每個字母管什麼。紅點是原圖上的一個點搬過去的位置。試試兩件事：讓 $x^2$ 的頂點落在 $(2,-1)$；讓 $|x|$ 變成倒過來的 V。
:::

:::warn $f(2x-6)$ 是往右移 $3$，不是 $6$
要先把 $b$ 提出來：$f(2x-6)=f(2(x-3))$，所以 $b=2$、$h=3$。用空格想：$2x-6=0$ 時 $x=3$。
:::

:::quiz P.3 變換
把 $y=\sqrt x$ 往左移 $4$、再上下顛倒，得到哪一個？
- [ ] $y=\sqrt{-x+4}$ :: 負號放在根號裡面，是左右翻轉，不是上下顛倒。
- [x] $y=-\sqrt{x+4}$ :: 對。往左 $4$ 是把 $x$ 換成 $x+4$，上下顛倒是在整個函數前面加負號。
- [ ] $y=-\sqrt{x-4}$ :: $x-4$ 是往右移。起點要在 $x=-4$，代入 $x+4$ 才會得到 $0$。
- [ ] $y=-\sqrt x-4$ :: 這是顛倒後往**下**移 $4$。
:::

:::quiz P.3 變換
$f$ 的圖形通過 $(2,5)$。$y=f(x-1)+3$ 的圖形一定通過哪一點？
- [ ] $(1,8)$ :: $f(x-1)$ 是往右移，$x$ 要變大。代 $x=1$ 得到的是 $f(0)+3$，不知道是多少。
- [ ] $(3,2)$ :: 外面的 $+3$ 是往上，高度要加 $3$，不是減。
- [x] $(3,8)$ :: 對。$x=3$ 時 $f(3-1)+3=f(2)+3=5+3=8$。
:::

## 合成函數與奇偶性 {#p3comp P.3}

:::why
感測器把溫度變成電壓，放大電路把電壓變成 $0$ 到 $5$ 伏的訊號，顯示器再把訊號變成數字。前一台的輸出就是下一台的輸入，這叫合成。第一台輸出的電壓如果超出第二台能接受的範圍，整條線就不能用。合成函數的定義域，問的就是這件事。
:::

### 函數的加減乘除

兩個函數可以相加、相減、相乘、相除：$f(x)\pm g(x)$、$f(x)g(x)$、$\frac{f(x)}{g(x)}$。同一個 $x$ 各算一次，再把結果做運算。定義域是兩個都算得出來的 $x$，相除時還要 $g(x)\ne0$。

用這些運算可以造出常見的函數種類：

:::definition 代數函數與超越函數（Algebraic and transcendental functions）
能用 $x$ 的次方，經過有限次加、減、乘、除、開根號寫出來的，叫**代數函數**。寫不出來的叫**超越函數**，例如 $\sin x$、$\cos x$，還有第 5 章的指數函數和對數函數。
:::

:::example chP/P.3/u11 多項式函數與有理函數 [fold]
說明什麼是多項式函數與有理函數。

== 步驟
**(1) 多項式函數（polynomial function）**

- $f(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$ :: 每一項都是「數字乘 $x$ 的次方」。$a_n,\dots,a_0$ 是固定的數，叫係數。中間的點表示照規律寫下去。
- $n$ 是 $0$ 或正整數，$a_n\ne0$ :: 次方不能是負的，也不能是分數。$a_n\ne0$ 保證最高次方真的存在。
- $n=\deg f(x)$ :: 最高的次方 $n$ 叫**次數**（degree）。

**(2) 有理函數（rational function）**

- $f(x)=\frac{p(x)}{q(x)}$，$p$、$q$ 是多項式，$q(x)\ne0$ :: 多項式除以多項式，就像有理數是整數除以整數。定義域要排除讓 $q(x)=0$ 的 $x$。

== 例子與反例
| 函數 | 是什麼 | 理由 |
|---|---|---|
| $3x^4-x+7$ | 多項式，$4$ 次 | 次方都是非負整數 |
| $5$ | 多項式，$0$ 次 | 常數也算，$5=5x^0$ |
| $\frac{x+1}{x^2-4}$ | 有理函數 | 定義域 $x\ne\pm2$ |
| $\sqrt x$ | 都不是 | 次方是 $\frac12$。它是代數函數 |
| $\sin x$ | 都不是 | 超越函數 |

== 驗算與錯法
**驗算。** 多項式也是有理函數，因為 $p(x)=\frac{p(x)}1$，分母取 $1$。

**常見錯法一。** 把 $x^{-2}+1$ 當成多項式。次方是負的，它是有理函數 $\frac{1+x^2}{x^2}$。

**常見錯法二。** $(x^2+1)(x^3-x)$ 說是 $3$ 次。相乘時次數相加，展開後最高項是 $x^5$，是 $5$ 次。
:::

### 合成函數

:::definition 合成函數（Composite function）
先做 $g$，再把結果放進 $f$，得到的新函數叫 $f$ 與 $g$ 的**合成函數**：
$$(f\circ g)(x)=f(g(x))$$
:::

小圈 $\circ$ 讀作「合成」，不是乘號。順序是**從右到左**，靠近 $x$ 的先做：$x\to g\to g(x)\to f\to f(g(x))$。

:::example chP/P.3/u12 相減與合成
$f(x)=x-1$，$g(x)=x^2$。求 $h(x)=f(x)-g(x)$ 與 $k(x)=f(g(x))$。

== 步驟
**$h(x)$**

- $h(x)=(x-1)-x^2$ :: 兩個函數各自算，再相減。
- $h(x)=-x^2+x-1$ :: 照次方由高到低排好。

**$k(x)$**

- $f(\square)=\square-1$ :: 先把外層 $f$ 寫成空格的樣子。
- $k(x)=f(g(x))=g(x)-1$ :: 空格裡放整個 $g(x)$。
- $k(x)=x^2-1$ :: 把 $g(x)=x^2$ 寫進去。

== 換順序就不同
$g(f(x))=(x-1)^2=x^2-2x+1$，和 $x^2-1$ 不同。先平方再減 $1$，和先減 $1$ 再平方，是兩回事。一般來說 $f\circ g\ne g\circ f$，就像先穿襪子再穿鞋，不能倒過來。

== 驗算與錯法
**驗算。** 取 $x=3$：$g(3)=9$，$f(9)=8$，公式 $3^2-1=8$。$h(3)=2-9=-7$，公式 $-9+3-1=-7$。

**常見錯法一。** 把 $f(g(x))$ 當成 $f(x)\cdot g(x)=(x-1)x^2$。$x=3$ 時是 $18$，不是 $8$。

**常見錯法二。** 把 $f(g(x))$ 算成 $(x-1)^2$。那是 $g(f(x))$，順序反了。
:::

### 合成函數的定義域

$x$ 要一路走到底，需要過兩關：

1. $x$ 能放進第一台 $g$，也就是 $x\in D(g)$。
2. $g(x)$ 能放進第二台 $f$，也就是 $g(x)\in D(f)$。

$g$ 的輸出全部都在 $f$ 能接受的範圍內（$R(g)\subseteq D(f)$）時，第二關自動通過，定義域就是 $D(g)$。否則要把不合格的 $x$ 刪掉。

:::warn 不能只看化簡後的式子
$f(x)=x^2$、$g(x)=\sqrt x$，合成後 $f(g(x))=(\sqrt x)^2=x$。看起來所有實數都能代，可是 $x=-4$ 在第一關 $\sqrt{-4}$ 就卡住了。定義域是 $[0,\infty)$，要從**還沒化簡**的式子找。
:::

:::widget ch_p_comp 三段機器：$x\to$ 第一台 $\to$ 第二台
拉 $x$，看它一路往下走。綠色是那一台能接受的範圍，掉到綠色外面就停住。最上面的藍色線段是「能走到底」的 $x$，也就是合成函數的定義域。先看講義的兩題，再看最後一組，它化簡後看不出限制。
:::

:::example chP/P.3/u13 合成函數與定義域
$f(x)=3x+4$，$g(x)=\sqrt{x^2-1}$。求 (a) $D(f\circ g)$ 與 $(f\circ g)(x)$；(b) $D(g\circ f)$ 與 $(g\circ f)(x)$。

== 步驟
**先查兩台機器各自的範圍**

- $D(f)=\mathbb R,\quad R(f)=\mathbb R$ :: $3x+4$ 什麼數都能代，也什麼數都跑得出來。
- $x^2-1\ge0\ \Rightarrow\ x^2\ge1\ \Rightarrow\ x\le-1$ 或 $x\ge1$ :: 根號裡不能是負的。$|x|\ge1$ 是左右兩段，不要漏掉左邊。
- $D(g)=(-\infty,-1]\cup[1,\infty),\quad R(g)=[0,\infty)$ :: 根號的輸出不會是負的。

**(a) 先 $g$ 再 $f$**

- $R(g)=[0,\infty)\subseteq\mathbb R=D(f)$ :: $g$ 吐出來的數，$f$ 全部接受，第二關自動通過。
- $D(f\circ g)=D(g)=(-\infty,-1]\cup[1,\infty)$ :: 只剩第一關的限制。
- $(f\circ g)(x)=3g(x)+4=3\sqrt{x^2-1}+4$ :: $f$ 的空格裡放 $g(x)$。

**(b) 先 $f$ 再 $g$**

- $R(f)=\mathbb R\not\subseteq D(g)$ :: $f$ 會吐出像 $0$ 這種 $g$ 不接受的數，所以要刪掉一些 $x$。
- 需要 $3x+4\ge1$ 或 $3x+4\le-1$ :: $f(x)$ 必須落在 $D(g)$ 裡。注意條件是放在 $3x+4$ 上，不是 $x$ 上。
- $3x\ge-3\ \Rightarrow\ x\ge-1$ :: 第一種情形，減 $4$ 再除以正數 $3$。
- $3x\le-5\ \Rightarrow\ x\le-\frac53$ :: 第二種情形。
- $D(g\circ f)=\left(-\infty,-\tfrac53\right]\cup[-1,\infty)$ :: 兩種情形取聯集。
- $(g\circ f)(x)=\sqrt{(3x+4)^2-1}$ :: $g$ 的空格裡放 $3x+4$，整包加括號再平方。
- $=\sqrt{9x^2+24x+15}$ :: $(3x+4)^2=9x^2+24x+16$，減 $1$。

== 用因式分解對答案
$9x^2+24x+15=3(3x^2+8x+5)=3(3x+5)(x+1)$。它 $\ge0$ 的範圍是 $x\le-\frac53$ 或 $x\ge-1$，和上面一樣。

在上面的互動選 (b)，把 $x$ 拉到 $-1.3$：第一台輸出 $0.1$，掉在 $(-1,1)$ 裡，第二台不接受。

== 驗算與錯法
**驗算。** (b) 取 $x=0$：$f(0)=4$，$g(4)=\sqrt{15}$，公式也是 $\sqrt{15}$。取 $x=-1.5$：$9(2.25)-36+15=-0.75\lt0$，算不出來，而 $-1.5$ 確實不在定義域。

**常見錯法一。** 解 $x^2\ge1$ 只寫 $x\ge1$。

**常見錯法二。** (b) 直接說定義域是 $D(g)$，也就是 $x\le-1$ 或 $x\ge1$。那是放在第二台的限制。$x=0$ 不在 $D(g)$ 裡，可是 $g(f(0))$ 算得出來。
:::

### 偶函數與奇函數

這是把 P.1 的對稱用函數記號再說一次。

:::definition 偶函數與奇函數（Even and odd functions）
- **偶函數**：$f(-x)=f(x)$。$(x,y)$ 在圖形上，$(-x,y)$ 也在，所以圖形對稱於 $y$ 軸。
- **奇函數**：$f(-x)=-f(x)$。$(x,y)$ 在圖形上，$(-x,-y)$ 也在，所以圖形對稱於原點。
:::

兩個都要對定義域裡**每一個** $x$ 成立。名字來自次方：$x^2,x^4$ 是偶函數，$x,x^3,x^5$ 是奇函數。

大部分的函數兩種都不是。這和整數不同，整數不是偶數就是奇數，函數沒有這種規定。

:::example chP/P.3/u14 判斷奇偶
判斷下列函數是偶函數、奇函數，或都不是：(1) $f(x)=x^2$；(2) $f(x)=x^3$；(3) $f(x)=x^3+x^2$。

== 步驟
做法固定：算 $f(-x)$，再和 $f(x)$、$-f(x)$ 比。

**(1)**

- $f(-x)=(-x)^2=x^2$ :: 負負得正。
- $f(-x)=f(x)$，**偶函數** :: 和原來一樣。

**(2)**

- $f(-x)=(-x)^3=-x^3$ :: 三個負號相乘還是負。
- $f(-x)=-f(x)$，**奇函數** :: 和原來差一個負號。

**(3)**

- $f(-x)=(-x)^3+(-x)^2=-x^3+x^2$ :: 第一項變號，第二項不變。
- $f(x)=x^3+x^2,\quad -f(x)=-x^3-x^2$ :: 把要比的兩個都寫出來。
- $f(-x)$ 和兩個都不同，**都不是** :: 用一個數就能確定：$f(1)=2$，$f(-1)=0$，既不相等，也不差一個負號。

== 圖形
在前面「翻過去會不會重合」的互動裡，選 $x^3+x^2$，兩種翻法都不會重合。

知道奇偶有實際的好處：[4.5](integration.html#s45) 算左右對稱區間的積分時，奇函數只要可積（例如連續），答案直接是 $0$。

== 驗算與錯法
**驗算。** (1) $f(3)=9=f(-3)$。(2) $f(2)=8$，$f(-2)=-8$。

**常見錯法一。** (3) 因為「有 $x^3$ 所以是奇函數」。每一項都是奇次才是奇函數，混在一起通常都不是。

**常見錯法二。** 只代一個數就說「是」。$f(x)=x^3-x+1$ 有 $f(1)=1=f(-1)$，可是 $f(2)=7$、$f(-2)=-5$，不是偶函數。代數字可以推翻，不能證明。
:::

:::quiz P.3 合成
$f(x)=\frac1x$，$g(x)=x-3$，$f(g(x))$ 的定義域是？
- [ ] $x\ne0$ :: 這是 $f$ 自己的限制。放進 $f$ 的是 $x-3$，不是 $x$。
- [x] $x\ne3$ :: 對。$f(g(x))=\frac1{x-3}$。第二台不接受 $0$，而 $x-3=0$ 發生在 $x=3$。
- [ ] $x\ne0$ 且 $x\ne3$ :: $x=0$ 時 $g(0)=-3$，$f(-3)=-\frac13$，走得到底。
- [ ] 所有實數 :: $x=3$ 時第二台要算 $\frac10$。
:::

:::quiz P.3 奇偶
$f(x)=x^4-3x^2+5$ 是？
- [ ] 奇函數 :: $f(-1)=1-3+5=3=f(1)$，沒有差負號。
- [ ] 都不是 :: 常數 $5=5x^0$，也是偶數次方，不會破壞對稱。
- [x] 偶函數 :: 對。每一項都是偶數次方，$f(-x)=f(x)$。
:::

## 一對一與反函數 {#p3inv P.3}

:::why
溫度感測器給你的是電壓，你真正想知道的是溫度。校正曲線告訴你「溫度 → 電壓」，使用時要倒過來「電壓 → 溫度」。倒得回來的條件是：一個電壓只能對應一個溫度。
:::

### 一對一

:::definition 一對一（One-to-one，$1-1$）
不同的輸入，一定得到不同的輸出，就說 $f$ 是**一對一**。用式子寫：
$$x_1\ne x_2\ \Rightarrow\ f(x_1)\ne f(x_2)$$
或反過來說：$f(x_1)=f(x_2)\ \Rightarrow\ x_1=x_2$。兩句話意思相同，證明時第二句比較好用。
:::

要說「不是一對一」，只要找到兩個不同的 $x$，得到相同的輸出。

::::example chP/P.3/u8 看箭頭圖 [fold]
下面兩張箭頭圖，哪一個是一對一？
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 176" role="img" aria-label="左圖：1 到 A，2 到 B，3 到 D" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><ellipse cx="61" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><ellipse cx="169" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><path d="M71.7 53.3L152.7 53.3" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 53.3L151.3 56.8L151.3 49.8Z" fill="#2c3e7a"/><path d="M71.7 96.7L152.7 83.1" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 82.2L151.9 86.8L150.8 79.9Z" fill="#2c3e7a"/><path d="M71.7 140.1L152.7 140.1" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 140.1L151.3 143.6L151.3 136.6Z" fill="#2c3e7a"/><text x="55.3" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="55.3" y="101.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="55.3" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><text x="174.7" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">A</text><text x="174.7" y="87.2" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">B</text><text x="174.7" y="116.2" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">C</text><text x="174.7" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">D</text><text x="61.4" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">X</text><text x="168.6" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">左圖</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 176" role="img" aria-label="右圖：1 到 A，2 到 A，3 到 D" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><ellipse cx="61" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><ellipse cx="169" cy="97" rx="33" ry="66" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><path d="M71.7 53.3L152.7 53.3" stroke="#c0392b" stroke-width="1.8"/><path d="M158.3 53.3L151.3 56.8L151.3 49.8Z" fill="#c0392b"/><path d="M71.7 96.7L153.3 55.8" stroke="#c0392b" stroke-width="1.8"/><path d="M158.3 53.3L153.6 59.5L150.4 53.3Z" fill="#c0392b"/><path d="M71.7 140.1L152.7 140.1" stroke="#2c3e7a" stroke-width="1.8"/><path d="M158.3 140.1L151.3 143.6L151.3 136.6Z" fill="#2c3e7a"/><text x="55.3" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="55.3" y="101.7" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="55.3" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">3</text><text x="174.7" y="58.3" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">A</text><text x="174.7" y="87.2" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">B</text><text x="174.7" y="116.2" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">C</text><text x="174.7" y="145.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">D</text><text x="61.4" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">X</text><text x="168.6" y="22.7" text-anchor="middle" font-size="13" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">Y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">右圖</figcaption></figure></div>
:::

== 步驟
- 左圖：$1\to A,\ 2\to B,\ 3\to D$ :: 三個輸入到三個不同的地方，沒有人共用終點。
- 左圖是一對一 :: $C$ 沒有箭頭指到也沒關係，那只表示 $C$ 不在值域。
- 右圖：$1\to A,\ 2\to A,\ 3\to D$ :: $1$ 和 $2$ 都到 $A$。
- 右圖不是一對一 :: $1\ne2$，可是 $f(1)=f(2)=A$。

== 兩個條件不要混
兩張圖都**是函數**，因為每個輸入都剛好射出一支箭。「函數」看的是箭尾：每個 $x$ 只射出一支。「一對一」看的是箭頭：每個 $y$ 最多被射中一次。

== 驗算與錯法
**驗算。** 試著把箭頭全部反過來。左圖：$A\to1,B\to2,D\to3$，很清楚。右圖：$A$ 要回到 $1$ 還是 $2$？不知道。所以右圖倒不回去。

**常見錯法。** 說左圖不是一對一，因為 $C$ 空著。一對一不要求每個 $y$ 都用到。
::::

:::example chP/P.3/u9 用代數判斷一對一
判斷下列函數是否為一對一：(a) $f(x)=2x-3$；(b) $f(x)=x^2+1$。

== 步驟
**(a)**

- 設 $f(x_1)=f(x_2)$，即 $2x_1-3=2x_2-3$ :: 從「輸出相同」開始，看能不能推出「輸入相同」。
- $2x_1=2x_2$ :: 兩邊加 $3$。
- $x_1=x_2$ :: 兩邊除以 $2$。所以 $f$ 是一對一。

**(b)**

- $f(-1)=(-1)^2+1=2$ :: 有平方，就試一對正負的數。
- $f(1)=1^2+1=2$ :: 輸出相同。
- $1\ne-1$，但 $f(1)=f(-1)$，不是一對一 :: 一個反例就夠了。

== 圖形
(a) 是一直往上的直線，不會回到同樣的高度。(b) 是 U 形，同一個高度左右各出現一次。這就是下面的水平線檢定。

== 驗算與錯法
**驗算。** (b) 用 (a) 的方法走一次：$x_1^2+1=x_2^2+1$，$x_1^2=x_2^2$，得到 $x_1=\pm x_2$，推不出 $x_1=x_2$。和反例一致。

**常見錯法。** (a) 代 $f(0)=-3$、$f(1)=-1$、$f(2)=1$ 都不同，就說是一對一。結論對，可是三個數不能代表所有數，要用步驟裡的推理。
:::

:::theorem 水平線檢定（Horizontal Line Test）
每一條水平線和函數的圖形**最多交一次**，函數就是一對一。
:::

水平線 $y=k$ 上的點輸出都是 $k$。交兩次，就是兩個不同的 $x$ 得到同一個 $k$。記法：鉛直線檢定問「是不是函數」，水平線檢定問「能不能倒回去」。

::::example chP/P.3/u10 用水平線檢定 [fold]
下面兩張函數圖形，哪一個是一對一？
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 170" role="img" aria-label="遞減曲線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 124.8L212.4 124.8" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 124.8L211.0 128.3L211.0 121.3Z" fill="#55504a"/><path d="M115.0 158.0L115.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M115.0 12.0L118.5 19.0L111.5 19.0Z" fill="#55504a"/><path d="M12.0 41.9L13.3 41.9L14.6 41.9L15.9 41.9L17.1 41.9L18.4 41.9L19.7 41.9L21.0 41.9L22.3 41.9L23.6 41.9L24.9 41.9L26.2 41.9L27.5 41.9L28.7 41.9L30.0 41.9L31.3 41.9L32.6 41.9L33.9 41.9L35.2 41.9L36.5 41.9L37.8 41.9L39.0 41.9L40.3 41.9L41.6 41.9L42.9 41.9L44.2 41.9L45.5 41.9L46.8 41.9L48.1 41.9L49.3 41.9L50.6 41.9L51.9 41.9L53.2 41.9L54.5 41.9L55.8 41.9L57.1 41.9L58.4 41.9L59.6 41.9L60.9 41.9L62.2 41.9L63.5 42.0L64.8 42.0L66.1 42.0L67.4 42.0L68.6 42.0L69.9 42.0L71.2 42.0L72.5 42.1L73.8 42.1L75.1 42.1L76.4 42.2L77.7 42.2L79.0 42.2L80.2 42.3L81.5 42.3L82.8 42.4L84.1 42.5L85.4 42.5L86.7 42.6L88.0 42.7L89.2 42.8L90.5 42.9L91.8 43.1L93.1 43.2L94.4 43.4L95.7 43.6L97.0 43.8L98.3 44.0L99.5 44.3L100.8 44.6L102.1 45.0L103.4 45.3L104.7 45.7L106.0 46.2L107.3 46.7L108.6 47.3L109.9 47.9L111.1 48.6L112.4 49.4L113.7 50.3L115.0 51.2L116.3 52.2L117.6 53.3L118.9 54.5L120.2 55.8L121.4 57.3L122.7 58.8L124.0 60.4L125.3 62.1L126.6 63.9L127.9 65.8L129.2 67.7L130.5 69.8L131.7 71.9L133.0 74.0L134.3 76.2L135.6 78.4L136.9 80.6L138.2 82.7L139.5 84.9L140.8 87.0L142.0 89.0L143.3 91.0L144.6 92.9L145.9 94.7L147.2 96.4L148.5 98.0L149.8 99.5L151.0 100.9L152.3 102.2L153.6 103.4L154.9 104.5L156.2 105.5L157.5 106.5L158.8 107.3L160.1 108.1L161.3 108.8L162.6 109.4L163.9 110.0L165.2 110.5L166.5 111.0L167.8 111.4L169.1 111.8L170.4 112.1L171.7 112.4L172.9 112.7L174.2 112.9L175.5 113.1L176.8 113.3L178.1 113.5L179.4 113.6L180.7 113.8L182.0 113.9L183.2 114.0L184.5 114.1L185.8 114.2L187.1 114.3L188.4 114.3L189.7 114.4L191.0 114.4L192.2 114.5L193.5 114.5L194.8 114.6L196.1 114.6L197.4 114.6L198.7 114.7L200.0 114.7L201.3 114.7L202.5 114.7L203.8 114.7L205.1 114.8L206.4 114.8L207.7 114.8L209.0 114.8L210.3 114.8L211.6 114.8L212.8 114.8L214.1 114.8L215.4 114.8L216.7 114.8L218.0 114.8" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M12.0 78.4L218.0 78.4" fill="none" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="5 3" stroke-linejoin="round"/><circle cx="135.6" cy="78.4" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="213.0" y="138.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="122.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">左圖</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:250px"><svg viewBox="0 0 230 170" role="img" aria-label="開口向下拋物線" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 99.6L212.4 99.6" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 99.6L211.0 103.1L211.0 96.1Z" fill="#55504a"/><path d="M115.0 158.0L115.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M115.0 12.0L118.5 19.0L111.5 19.0Z" fill="#55504a"/><path d="M51.9 153.7L53.2 149.2L54.5 144.9L55.8 140.6L57.1 136.5L58.4 132.4L59.6 128.4L60.9 124.4L62.2 120.6L63.5 116.8L64.8 113.1L66.1 109.5L67.4 106.0L68.6 102.6L69.9 99.2L71.2 96.0L72.5 92.8L73.8 89.7L75.1 86.6L76.4 83.7L77.7 80.8L79.0 78.1L80.2 75.4L81.5 72.8L82.8 70.2L84.1 67.8L85.4 65.4L86.7 63.1L88.0 60.9L89.2 58.8L90.5 56.8L91.8 54.8L93.1 52.9L94.4 51.1L95.7 49.4L97.0 47.8L98.3 46.2L99.5 44.8L100.8 43.4L102.1 42.1L103.4 40.9L104.7 39.7L106.0 38.7L107.3 37.7L108.6 36.8L109.9 36.0L111.1 35.3L112.4 34.6L113.7 34.1L115.0 33.6L116.3 33.2L117.6 32.9L118.9 32.7L120.2 32.5L121.4 32.4L122.7 32.5L124.0 32.6L125.3 32.7L126.6 33.0L127.9 33.3L129.2 33.8L130.5 34.3L131.7 34.9L133.0 35.5L134.3 36.3L135.6 37.1L136.9 38.0L138.2 39.0L139.5 40.1L140.8 41.3L142.0 42.5L143.3 43.8L144.6 45.3L145.9 46.7L147.2 48.3L148.5 50.0L149.8 51.7L151.0 53.5L152.3 55.4L153.6 57.4L154.9 59.5L156.2 61.6L157.5 63.9L158.8 66.2L160.1 68.6L161.3 71.1L162.6 73.6L163.9 76.3L165.2 79.0L166.5 81.8L167.8 84.7L169.1 87.6L170.4 90.7L171.7 93.8L172.9 97.0L174.2 100.3L175.5 103.7L176.8 107.2L178.1 110.7L179.4 114.4L180.7 118.1L182.0 121.9L183.2 125.7L184.5 129.7L185.8 133.7L187.1 137.9L188.4 142.1L189.7 146.3L191.0 150.7L192.2 155.2" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M12.0 67.5L218.0 67.5" fill="none" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="5 3" stroke-linejoin="round"/><circle cx="159.5" cy="67.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="84.3" cy="67.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="213.0" y="113.6" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="122.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">右圖</figcaption></figure></div>
:::

== 步驟
- 左圖一路往下，每條水平線最多交一次 :: 高度一直在變小，不會回到同樣的高度。
- 左圖是一對一 :: 通過水平線檢定。
- 右圖的虛線交兩次 :: 開口向下的拋物線，上升時經過一次，下降時又經過一次。
- 右圖不是一對一 :: 有一條水平線交兩次就夠了。

== 一直上升或一直下降
從左到右一直往上，或一直往下的函數，一定是一對一。[3.3](extrema.html#first) 會教怎麼用導數判斷一個函數是不是一直往上。

== 驗算與錯法
**驗算。** 右圖用 $y=2-x^2$ 當例子：$y=1$ 時 $x^2=1$，$x=\pm1$，兩個輸入，確實不是一對一。

**常見錯法。** 左圖的兩端有些水平線沒碰到圖形，就說不通過。「最多一次」允許零次。
::::

### 反函數

:::definition 反函數（Inverse function）
設 $f$ 的定義域是 $X$、值域是 $f(X)$。如果有一個函數 $g:f(X)\to X$，使得下面兩件事對範圍內的每一個數都成立：
$$\begin{aligned}f(g(y))&=y,\quad y\in f(X)\\g(f(x))&=x,\quad x\in X\end{aligned}$$
就說 $g$ 是 $f$ 的**反函數**，記作 $f^{-1}$。
:::

白話：$f$ 把 $x$ 送到 $y$，$f^{-1}$ 把 $y$ 送回 $x$。去了再回來，什麼都沒變。

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:300px"><svg viewBox="0 0 260 176" role="img" aria-label="f 與反函數" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><ellipse cx="69" cy="97" rx="40" ry="62" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><ellipse cx="191" cy="97" rx="40" ry="62" fill="#f7f8fc" stroke="#2c3e7a" stroke-width="1.6"/><path d="M80.4 83.7L174.0 83.7" stroke="#2c3e7a" stroke-width="2"/><path d="M179.6 83.7L172.6 87.2L172.6 80.2Z" fill="#2c3e7a"/><path d="M179.6 109.7L86.0 109.7" stroke="#1a6b4a" stroke-width="2"/><path d="M80.4 109.7L87.4 106.2L87.4 113.2Z" fill="#1a6b4a"/><text x="130.0" y="76.7" text-anchor="middle" font-size="15" fill="#2c3e7a" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">f</text><text x="130.0" y="128.7" text-anchor="middle" font-size="15" fill="#1a6b4a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">f⁻¹</text><text x="66.3" y="100.7" text-anchor="middle" font-size="15" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="193.7" y="100.7" text-anchor="middle" font-size="15" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="68.6" y="27.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">X</text><text x="191.4" y="27.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">f(X)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">去程用 $f$，回程用 $f^{-1}$。</figcaption></figure></div>
:::

有三件事要記：

1. **$f$ 有反函數，若且唯若 $f$ 是一對一。** 「若且唯若」表示兩個方向都成立。
2. **定義域和值域對調**：$D(f^{-1})=R(f)$，$R(f^{-1})=D(f)$。
3. **圖形對稱於直線 $y=x$**。$(a,b)$ 在 $f$ 上，$(b,a)$ 就在 $f^{-1}$ 上。

:::warn $f^{-1}(x)$ 不是 $\frac1{f(x)}$
數字的 $5^{-1}$ 是 $\frac15$，可是函數右上角的 $-1$ 只是「反函數」的標籤。$f(x)=2x-3$ 時，$f^{-1}(x)=\frac{x+3}2$，而 $\frac1{f(x)}=\frac1{2x-3}$。代 $x=5$：前者是 $4$，後者是 $\frac17$。
:::

:::widget ch_p_inverse 對 $y=x$ 翻過去
藍線是 $f$，綠線是把每一點 $(a,b)$ 換成 $(b,a)$ 的結果，兩者對 $y=x$ 對稱。拉點看座標怎麼交換。選 $x^2-1$，看翻過去的曲線為什麼不是函數；再選限制在 $x\ge0$ 的版本。按「加畫 1/f(x)」，確認它和 $f^{-1}$ 完全是兩回事。
:::

:::strategy 用代數求 $f^{-1}$
1. 令 $y=f^{-1}(x)$，所以 $f(y)=x$。
2. 從 $f(y)=x$ 解出 $y$。
3. 檢查定義域：$f^{-1}$ 的定義域是 $f$ 的值域。把 $y$ 換成 $f^{-1}(x)$。

第一步其實就是「把 $x$ 和 $y$ 對調」。
:::

:::example chP/P.3/u16 求線性函數的反函數
求 $f(x)=2x-3$ 的反函數。

== 步驟
- 令 $y=f^{-1}(x)$，則 $f(y)=x$ :: $f$ 作用在 $f^{-1}(x)$ 上，會回到 $x$。
- $2y-3=x$ :: 把 $y$ 放進 $f$ 的空格。
- $2y=x+3$ :: 兩邊加 $3$。
- $y=\frac{x+3}2$ :: 兩邊除以 $2$，整個右邊都要除。
- $D(f^{-1})=R(f)=\mathbb R$ :: 斜率不是 $0$ 的直線，什麼高度都到得了。
- $f^{-1}(x)=\frac{x+3}2$，$x\in\mathbb R$ :: 換回函數記號，並寫出定義域。

== 倒著做一遍
$f$ 做兩件事：先乘 $2$，再減 $3$。倒回去要**反過來的順序**：先加 $3$，再除以 $2$。就像脫鞋襪，後穿的先脫。

== 驗算與錯法
**驗算。** 兩個方向都做：
$$f\!\left(\tfrac{x+3}2\right)=2\cdot\tfrac{x+3}2-3=x,\qquad f^{-1}(2x-3)=\tfrac{(2x-3)+3}2=x$$

**常見錯法一。** $\frac x2+3$，順序沒有倒過來。代 $f(5)=7$，$\frac72+3=6.5\ne5$。

**常見錯法二。** 寫 $\frac1{2x-3}$，把反函數當成倒數。
:::

::::example chP/P.3/u17 求根號函數的反函數
求 $f(x)=\sqrt{2x-3}$ 的反函數。

== 步驟
- 令 $y=f^{-1}(x)$，則 $\sqrt{2y-3}=x$ :: 和上一題同樣的開頭。
- $2y-3=x^2$ :: 兩邊平方。左邊是根號，不會是負的，所以這裡已經要求 $x\ge0$。
- $y=\frac{x^2+3}2$ :: 加 $3$ 再除以 $2$。
- $R(f)=[0,\infty)$ :: 根號的輸出不會是負的，而且每個 $k\ge0$ 都得到，$x$ 取 $\frac{k^2+3}2$ 就行。
- $D(f^{-1})=[0,\infty)$ :: $f$ 的值域就是 $f^{-1}$ 的定義域。
- $f^{-1}(x)=\frac{x^2+3}2,\quad x\ge0$ :: 「$x\ge0$」是答案的一部分，不能省。

== 圖形
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:320px"><svg viewBox="0 0 280 280" role="img" aria-label="f 與反函數對稱於 y = x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 221.5L262.4 221.5" stroke="#55504a" stroke-width="1.2"/><path d="M268.0 221.5L261.0 225.0L261.0 218.0Z" fill="#55504a"/><path d="M58.5 268.0L58.5 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M58.5 12.0L62.0 19.0L55.0 19.0Z" fill="#55504a"/><path d="M136.1 224.5L136.1 218.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M213.7 224.5L213.7 218.5" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M55.5 143.9L61.5 143.9" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M55.5 66.3L61.5 66.3" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M12.0 268.0L13.6 266.4L15.2 264.8L16.8 263.2L18.4 261.6L20.0 260.0L21.6 258.4L23.2 256.8L24.8 255.2L26.4 253.6L28.0 252.0L29.6 250.4L31.2 248.8L32.8 247.2L34.4 245.6L36.0 244.0L37.6 242.4L39.2 240.8L40.8 239.2L42.4 237.6L44.0 236.0L45.6 234.4L47.2 232.8L48.8 231.2L50.4 229.6L52.0 228.0L53.6 226.4L55.2 224.8L56.8 223.2L58.4 221.6L60.0 220.0L61.6 218.4L63.2 216.8L64.8 215.2L66.4 213.6L68.0 212.0L69.6 210.4L71.2 208.8L72.8 207.2L74.4 205.6L76.0 204.0L77.6 202.4L79.2 200.8L80.8 199.2L82.4 197.6L84.0 196.0L85.6 194.4L87.2 192.8L88.8 191.2L90.4 189.6L92.0 188.0L93.6 186.4L95.2 184.8L96.8 183.2L98.4 181.6L100.0 180.0L101.6 178.4L103.2 176.8L104.8 175.2L106.4 173.6L108.0 172.0L109.6 170.4L111.2 168.8L112.8 167.2L114.4 165.6L116.0 164.0L117.6 162.4L119.2 160.8L120.8 159.2L122.4 157.6L124.0 156.0L125.6 154.4L127.2 152.8L128.8 151.2L130.4 149.6L132.0 148.0L133.6 146.4L135.2 144.8L136.8 143.2L138.4 141.6L140.0 140.0L141.6 138.4L143.2 136.8L144.8 135.2L146.4 133.6L148.0 132.0L149.6 130.4L151.2 128.8L152.8 127.2L154.4 125.6L156.0 124.0L157.6 122.4L159.2 120.8L160.8 119.2L162.4 117.6L164.0 116.0L165.6 114.4L167.2 112.8L168.8 111.2L170.4 109.6L172.0 108.0L173.6 106.4L175.2 104.8L176.8 103.2L178.4 101.6L180.0 100.0L181.6 98.4L183.2 96.8L184.8 95.2L186.4 93.6L188.0 92.0L189.6 90.4L191.2 88.8L192.8 87.2L194.4 85.6L196.0 84.0L197.6 82.4L199.2 80.8L200.8 79.2L202.4 77.6L204.0 76.0L205.6 74.4L207.2 72.8L208.8 71.2L210.4 69.6L212.0 68.0L213.6 66.4L215.2 64.8L216.8 63.2L218.4 61.6L220.0 60.0L221.6 58.4L223.2 56.8L224.8 55.2L226.4 53.6L228.0 52.0L229.6 50.4L231.2 48.8L232.8 47.2L234.4 45.6L236.0 44.0L237.6 42.4L239.2 40.8L240.8 39.2L242.4 37.6L244.0 36.0L245.6 34.4L247.2 32.8L248.8 31.2L250.4 29.6L252.0 28.0L253.6 26.4L255.2 24.8L256.8 23.2L258.4 21.6L260.0 20.0L261.6 18.4L263.2 16.8L264.8 15.2L266.4 13.6L268.0 12.0" fill="none" stroke="#6d685d" stroke-width="1.4" stroke-dasharray="5 4" stroke-linejoin="round"/><path d="M116.7 221.5L117.7 212.9L118.6 209.3L119.6 206.6L120.5 204.3L121.5 202.3L122.4 200.5L123.3 198.8L124.3 197.2L125.2 195.8L126.2 194.4L127.1 193.1L128.1 191.8L129.0 190.6L130.0 189.4L130.9 188.3L131.9 187.2L132.8 186.1L133.7 185.1L134.7 184.1L135.6 183.2L136.6 182.2L137.5 181.3L138.5 180.4L139.4 179.5L140.4 178.6L141.3 177.8L142.3 177.0L143.2 176.1L144.1 175.3L145.1 174.5L146.0 173.8L147.0 173.0L147.9 172.3L148.9 171.5L149.8 170.8L150.8 170.1L151.7 169.4L152.7 168.7L153.6 168.0L154.5 167.3L155.5 166.6L156.4 166.0L157.4 165.3L158.3 164.6L159.3 164.0L160.2 163.4L161.2 162.7L162.1 162.1L163.1 161.5L164.0 160.9L164.9 160.3L165.9 159.7L166.8 159.1L167.8 158.5L168.7 157.9L169.7 157.4L170.6 156.8L171.6 156.2L172.5 155.7L173.5 155.1L174.4 154.6L175.3 154.0L176.3 153.5L177.2 152.9L178.2 152.4L179.1 151.9L180.1 151.4L181.0 150.8L182.0 150.3L182.9 149.8L183.9 149.3L184.8 148.8L185.7 148.3L186.7 147.8L187.6 147.3L188.6 146.8L189.5 146.3L190.5 145.8L191.4 145.3L192.4 144.9L193.3 144.4L194.3 143.9L195.2 143.4L196.1 143.0L197.1 142.5L198.0 142.0L199.0 141.6L199.9 141.1L200.9 140.7L201.8 140.2L202.8 139.8L203.7 139.3L204.7 138.9L205.6 138.4L206.5 138.0L207.5 137.5L208.4 137.1L209.4 136.7L210.3 136.2L211.3 135.8L212.2 135.4L213.2 135.0L214.1 134.5L215.1 134.1L216.0 133.7L216.9 133.3L217.9 132.9L218.8 132.5L219.8 132.0L220.7 131.6L221.7 131.2L222.6 130.8L223.6 130.4L224.5 130.0L225.5 129.6L226.4 129.2L227.3 128.8L228.3 128.4L229.2 128.0L230.2 127.6L231.1 127.2L232.1 126.9L233.0 126.5L234.0 126.1L234.9 125.7L235.9 125.3L236.8 124.9L237.7 124.6L238.7 124.2L239.6 123.8L240.6 123.4L241.5 123.1L242.5 122.7L243.4 122.3L244.4 121.9L245.3 121.6L246.3 121.2L247.2 120.8L248.1 120.5L249.1 120.1L250.0 119.8L251.0 119.4L251.9 119.0L252.9 118.7L253.8 118.3L254.8 118.0L255.7 117.6L256.7 117.3L257.6 116.9L258.5 116.6L259.5 116.2L260.4 115.9L261.4 115.5L262.3 115.2L263.3 114.8L264.2 114.5L265.2 114.1L266.1 113.8L267.1 113.5L268.0 113.1" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M58.5 163.3L59.8 163.3L61.0 163.2L62.2 163.1L63.4 163.0L64.6 162.8L65.8 162.6L67.0 162.3L68.2 162.1L69.5 161.7L70.7 161.4L71.9 161.0L73.1 160.5L74.3 160.1L75.5 159.6L76.7 159.0L77.9 158.4L79.2 157.8L80.4 157.1L81.6 156.4L82.8 155.7L84.0 154.9L85.2 154.1L86.4 153.3L87.6 152.4L88.8 151.4L90.1 150.5L91.3 149.5L92.5 148.4L93.7 147.3L94.9 146.2L96.1 145.1L97.3 143.9L98.5 142.6L99.8 141.4L101.0 140.1L102.2 138.7L103.4 137.3L104.6 135.9L105.8 134.5L107.0 133.0L108.2 131.4L109.5 129.9L110.7 128.3L111.9 126.6L113.1 124.9L114.3 123.2L115.5 121.4L116.7 119.6L117.9 117.8L119.2 115.9L120.4 114.0L121.6 112.1L122.8 110.1L124.0 108.0L125.2 106.0L126.4 103.9L127.6 101.7L128.8 99.6L130.1 97.3L131.3 95.1L132.5 92.8L133.7 90.5L134.9 88.1L136.1 85.7L137.3 83.3L138.5 80.8L139.8 78.3L141.0 75.7L142.2 73.1L143.4 70.5L144.6 67.8L145.8 65.1L147.0 62.3L148.2 59.6L149.5 56.7L150.7 53.9L151.9 51.0L153.1 48.0L154.3 45.1L155.5 42.1L156.7 39.0L157.9 35.9L159.2 32.8L160.4 29.6L161.6 26.4L162.8 23.2L164.0 19.9L165.2 16.6L166.4 13.3" fill="none" stroke="#1a6b4a" stroke-width="2.4" stroke-linejoin="round"/><path d="M136.1 182.7L97.3 143.9" fill="none" stroke="#c0392b" stroke-width="1.4" stroke-dasharray="4 3" stroke-linejoin="round"/><circle cx="136.1" cy="182.7" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="97.3" cy="143.9" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="116.7" cy="221.5" r="4" fill="#2c3e7a" stroke="#2c3e7a" stroke-width="1.8"/><circle cx="58.5" cy="163.3" r="4" fill="#1a6b4a" stroke="#1a6b4a" stroke-width="1.8"/><text x="263.0" y="235.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="65.5" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="136.1" y="237.5" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="213.7" y="237.5" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">4</text><text x="51.5" y="147.9" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="51.5" y="70.3" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">4</text><text x="144.1" y="194.7" text-anchor="start" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(2, 1)</text><text x="91.3" y="136.9" text-anchor="end" font-size="12" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(1, 2)</text><text x="225.3" y="124.2" text-anchor="middle" font-size="15" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">f</text><text x="153.9" y="39.2" text-anchor="start" font-size="15" fill="#1a6b4a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">f⁻¹</text><text x="236.8" y="31.2" text-anchor="end" font-size="13" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">y = x</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">兩條曲線對稱於虛線 $y=x$。</figcaption></figure></div>
:::
$f$ 從 $\left(\frac32,0\right)$ 出發，$f^{-1}$ 從 $\left(0,\frac32\right)$ 出發，$(2,1)$ 和 $(1,2)$ 也互換。沒有 $x\ge0$ 的話，$\frac{x^2+3}2$ 會是一整條拋物線，左半邊在 $f$ 那裡找不到對應的部分。

== 驗算與錯法
**驗算。** $f(2)=\sqrt1=1$，$f^{-1}(1)=\frac{1+3}2=2$。一般地，$x\ge0$ 時 $f(f^{-1}(x))=\sqrt{x^2+3-3}=\sqrt{x^2}=x$。最後一步用到 $x\ge0$，否則是 $|x|$。

**常見錯法。** 漏寫 $x\ge0$。代 $x=-1$：$\frac{1+3}2=2$，可是 $f(2)=1$，回不到 $-1$。
::::

::::example chP/P.3/u15 沒有反函數（用一對一判斷）
證明 $f(x)=x^2-1$ 沒有反函數。

== 步驟
- $f(2)=2^2-1=3$ :: 有平方，試正負一對。
- $f(-2)=(-2)^2-1=3$ :: 輸出相同。
- $2\ne-2$，但 $f(2)=f(-2)$，不是一對一 :: 一個反例就足夠。
- 沒有反函數 :: 有反函數的函數一定是一對一，$f$ 不是，所以沒有。

== 圖形
:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:310px"><svg viewBox="0 0 270 230" role="img" aria-label="x² − 1 與水平線 y = 3" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 154.1L252.4 154.1" stroke="#55504a" stroke-width="1.2"/><path d="M258.0 154.1L251.0 157.6L251.0 150.6Z" fill="#55504a"/><path d="M135.0 218.0L135.0 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M135.0 12.0L138.5 19.0L131.5 19.0Z" fill="#55504a"/><path d="M58.1 157.1L58.1 151.1" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M211.9 157.1L211.9 151.1" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M132.0 189.6L138.0 189.6" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M50.4 17.7L52.0 23.9L53.5 30.0L55.1 35.9L56.6 41.8L58.1 47.5L59.7 53.1L61.2 58.7L62.7 64.1L64.3 69.3L65.8 74.5L67.3 79.6L68.9 84.5L70.4 89.3L72.0 94.1L73.5 98.7L75.0 103.2L76.6 107.5L78.1 111.8L79.7 115.9L81.2 120.0L82.7 123.9L84.3 127.7L85.8 131.4L87.3 135.0L88.9 138.4L90.4 141.8L92.0 145.0L93.5 148.2L95.0 151.2L96.6 154.1L98.1 156.9L99.6 159.5L101.2 162.1L102.7 164.5L104.2 166.9L105.8 169.1L107.3 171.2L108.9 173.2L110.4 175.0L111.9 176.8L113.5 178.4L115.0 180.0L116.5 181.4L118.1 182.7L119.6 183.9L121.2 185.0L122.7 185.9L124.2 186.8L125.8 187.5L127.3 188.2L128.8 188.7L130.4 189.1L131.9 189.4L133.5 189.5L135.0 189.6L136.5 189.5L138.1 189.4L139.6 189.1L141.2 188.7L142.7 188.2L144.2 187.5L145.8 186.8L147.3 185.9L148.8 185.0L150.4 183.9L151.9 182.7L153.5 181.4L155.0 180.0L156.5 178.4L158.1 176.8L159.6 175.0L161.1 173.2L162.7 171.2L164.2 169.1L165.8 166.9L167.3 164.5L168.8 162.1L170.4 159.5L171.9 156.9L173.4 154.1L175.0 151.2L176.5 148.2L178.1 145.0L179.6 141.8L181.1 138.4L182.7 135.0L184.2 131.4L185.7 127.7L187.3 123.9L188.8 120.0L190.4 115.9L191.9 111.8L193.4 107.5L195.0 103.2L196.5 98.7L198.0 94.1L199.6 89.3L201.1 84.5L202.6 79.6L204.2 74.5L205.7 69.3L207.3 64.1L208.8 58.7L210.3 53.1L211.9 47.5L213.4 41.8L214.9 35.9L216.5 30.0L218.0 23.9L219.6 17.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M12.0 47.5L258.0 47.5" fill="none" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="5 3" stroke-linejoin="round"/><circle cx="211.9" cy="47.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><circle cx="58.1" cy="47.5" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="253.0" y="168.1" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="142.0" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="58.1" y="170.1" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−2</text><text x="211.9" y="170.1" text-anchor="middle" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="128.0" y="193.6" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="206.9" y="64.5" text-anchor="end" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(2, 3)</text><text x="63.1" y="64.5" text-anchor="start" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(−2, 3)</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">同一個高度，兩個 $x$。</figcaption></figure></div>
:::
水平線 $y=3$ 交在 $(-2,3)$ 和 $(2,3)$ 兩點，不通過水平線檢定。

== 驗算與錯法
**驗算。** 直接想：如果有反函數 $g$，$g(3)$ 要同時等於 $2$ 和 $-2$，不可能。

**常見錯法。** 用 $f(0)=-1$、$f(1)=0$ 不相等，就說是一對一。要找的是相等的一對，不是不相等的一對。
::::

:::example chP/P.3/u18 沒有反函數（直接解解看） [fold]
同樣是 $f(x)=x^2-1$，這次照求反函數的步驟做，說明在哪裡失敗。

== 步驟
- 令 $f(y)=x$，即 $y^2-1=x$ :: 照三步法開始。
- $y^2=x+1$ :: 兩邊加 $1$。
- $y=\pm\sqrt{x+1}$ :: 開平方有正負兩個。
- $x=3$ 時 $y=2$ 或 $y=-2$ :: 一個輸入有兩個輸出。
- $y$ 不是 $x$ 的函數，所以 $f$ 沒有反函數 :: 函數的定義要求恰好一個輸出。

== 怎麼讓它有反函數
把定義域縮小成 $x\ge0$，只留 U 形的右半邊，就是一對一了。這時要選 $y\ge0$，得 $f^{-1}(x)=\sqrt{x+1}$，$x\ge-1$。

這個「縮小定義域」的方法很重要。5.7 的反三角函數就是這樣定義出來的，因為 $\sin x$ 一直重複，也不是一對一。

== 驗算與錯法
**驗算。** 縮小後：$f(2)=3$，$\sqrt{3+1}=2$，走得回來。原來的 $f(-2)=3$，$\sqrt{3+1}=2\ne-2$，走不回來。

**常見錯法。** 開平方時只寫 $y=\sqrt{x+1}$，然後說「這就是反函數」。沒有先限制 $x\ge0$ 的話，這個答案對 $-2$ 是錯的。
:::

:::quiz P.3 反函數
$f(x)=x^3+1$，$f^{-1}(9)$ 是多少？
- [ ] $730$ :: 這是 $f(9)=729+1$。反函數要倒回去。
- [ ] $\frac1{730}$ :: 這是 $\frac1{f(9)}$。反函數不是倒數。
- [x] $2$ :: 對。問的是「誰的輸出是 $9$」。$x^3+1=9$，$x^3=8$，$x=2$。
- [ ] $\sqrt[3]{10}$ :: 移項時應該減 $1$，不是加 $1$。
:::

:::quiz P.3 反函數
$f$ 的定義域是 $[0,4]$、值域是 $[1,9]$，而且一對一。$f^{-1}$ 的定義域是？
- [x] $[1,9]$ :: 對。$f^{-1}$ 吃的是 $f$ 吐出來的東西，所以定義域是 $f$ 的值域。
- [ ] $[0,4]$ :: 這是 $f^{-1}$ 的**值域**。
- [ ] $\left[\frac19,1\right]$ :: 把每個數取倒數，又把反函數當成 $\frac1f$ 了。
:::

## 角度、弧度與三角函數 {#p4 P.4}

:::why
曲柄長 $r$，繞著軸心轉。轉了角度 $\theta$ 時，銷子比軸心高 $r\sin\theta$，往右偏 $r\cos\theta$。凡是會轉的、會振動的，都離不開 $\sin$ 和 $\cos$。這一節不要背一堆表，記住一個圓，其他都從圓上讀出來。
:::

### 角

**角**（angle）有三個部分：固定不動的**始邊**（initial side）、轉過去的**終邊**（terminal side），還有兩邊共用的**頂點**（vertex）。

- **標準位置**（standard position）：頂點放在原點，始邊放在 $x$ 軸的正向。
- **逆時針**轉是正的角，**順時針**轉是負的角。
- 終邊相同的角叫**同界角**（coterminal angles）。多轉一整圈會回到同一個位置，所以同界角相差 $360^\circ$ 的整數倍：$\theta=\phi+k\cdot360^\circ$，$k$ 是整數。

:::example chP/P.4/u1 同界角
說明 (1) $750^\circ$ 與 $30^\circ$ 是同界角；(2) $-120^\circ$ 與 $600^\circ$ 是同界角。

== 步驟
**(1)**

- $750^\circ-30^\circ=720^\circ$ :: 同界角的差要是 $360^\circ$ 的整數倍，先相減。
- $720^\circ=2\cdot360^\circ$ :: 剛好兩圈，所以是同界角。

**(2)**

- $600^\circ-(-120^\circ)=720^\circ$ :: 減負數等於加。
- $720^\circ=2\cdot360^\circ$ :: 也是兩圈，$-120^\circ=600^\circ+(-2)\cdot360^\circ$。

== 停在哪裡
$750^\circ$ 是逆時針轉兩圈，再多 $30^\circ$。$-120^\circ$ 是順時針轉 $120^\circ$，停在第三象限；$600^\circ$ 是轉一圈（$360^\circ$）再 $240^\circ$，也停在同一個地方。

馬達軸轉了幾圈，和軸上的記號現在指哪裡，是兩件事。同界角只說「現在指哪裡」。

== 驗算與錯法
**驗算。** 同界角的三角函數值相同，計算機用角度制：$\sin750^\circ=0.5=\sin30^\circ$，$\cos600^\circ=-0.5=\cos(-120^\circ)$。

**常見錯法。** 用 $180^\circ$ 的倍數。$210^\circ$ 和 $30^\circ$ 相差 $180^\circ$，方向剛好相反，不是同界角。
:::

### 弧度

:::definition 弧度（Radian measure）
以角的頂點為圓心，畫半徑 $1$ 的圓。角所夾的那段**弧長**，就是這個角的**弧度**。逆時針轉取正，順時針轉取負。
:::

所以弧度就是長度，是一個普通的實數。半徑 $1$ 的圓周長 $2\pi$，轉一整圈就是 $2\pi$：

$$360^\circ=2\pi,\qquad180^\circ=\pi$$

記住 $180^\circ=\pi$ 一條就夠：

- 角度換弧度：乘 $\frac\pi{180^\circ}$。
- 弧度換角度：乘 $\frac{180^\circ}\pi$。$1$ 弧度大約是 $57.3^\circ$。

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:320px"><svg viewBox="0 0 280 249" role="img" aria-label="弧度是單位圓上的弧長" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 128.4L262.4 128.4" stroke="#55504a" stroke-width="1.2"/><path d="M268.0 128.4L261.0 131.9L261.0 124.9Z" fill="#55504a"/><path d="M128.4 237.0L128.4 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M128.4 12.0L131.9 19.0L124.9 19.0Z" fill="#55504a"/><path d="M128.4 128.4L205.9 128.4L205.9 126.4L205.8 124.5L205.7 122.6L205.6 120.6L205.3 118.7L205.1 116.8L204.8 114.9L204.4 113.0L204.0 111.1L203.5 109.2L203.0 107.3L202.5 105.5L201.9 103.6L201.2 101.8L200.5 100.0L199.8 98.2L199.0 96.4L198.2 94.6L197.4 92.9L196.4 91.2L195.5 89.5L194.5 87.8L193.5 86.2L192.4 84.6L191.3 83.0L190.1 81.4L188.9 79.9L187.7 78.4L186.4 76.9L185.1 75.5L183.8 74.1L182.4 72.7L181.0 71.4L179.6 70.1L178.1 68.8L176.6 67.6L175.1 66.4L173.5 65.3L171.9 64.2L170.3 63.1Z" fill="#e6ebf7" stroke="none" stroke-width="0" stroke-linejoin="round"/><path d="M205.9 128.4L205.8 124.3L205.5 120.3L205.0 116.2L204.2 112.2L203.3 108.3L202.1 104.4L200.8 100.6L199.2 96.8L197.5 93.2L195.5 89.6L193.4 86.1L191.1 82.8L188.7 79.6L186.0 76.5L183.2 73.5L180.3 70.7L177.2 68.1L174.0 65.6L170.6 63.3L167.2 61.2L163.6 59.2L159.9 57.5L156.2 55.9L152.3 54.6L148.4 53.4L144.5 52.5L140.5 51.7L136.5 51.2L132.4 50.9L128.4 50.8L124.3 50.9L120.3 51.2L116.2 51.7L112.2 52.5L108.3 53.4L104.4 54.6L100.6 55.9L96.8 57.5L93.1 59.2L89.6 61.2L86.1 63.3L82.8 65.6L79.5 68.1L76.5 70.7L73.5 73.5L70.7 76.5L68.1 79.6L65.6 82.8L63.3 86.1L61.2 89.6L59.2 93.2L57.5 96.8L55.9 100.6L54.6 104.4L53.4 108.3L52.5 112.2L51.7 116.2L51.2 120.3L50.9 124.3L50.8 128.4L50.9 132.4L51.2 136.5L51.7 140.5L52.5 144.5L53.4 148.5L54.6 152.4L55.9 156.2L57.5 159.9L59.2 163.6L61.2 167.2L63.3 170.6L65.6 174.0L68.1 177.2L70.7 180.3L73.5 183.2L76.5 186.0L79.5 188.7L82.8 191.1L86.1 193.4L89.6 195.6L93.1 197.5L96.8 199.3L100.6 200.8L104.4 202.2L108.3 203.3L112.2 204.3L116.2 205.0L120.3 205.5L124.3 205.9L128.4 206.0L132.4 205.9L136.5 205.5L140.5 205.0L144.5 204.3L148.4 203.3L152.3 202.2L156.2 200.8L159.9 199.3L163.6 197.5L167.2 195.6L170.6 193.4L174.0 191.1L177.2 188.7L180.3 186.0L183.2 183.2L186.0 180.3L188.7 177.2L191.1 174.0L193.4 170.6L195.5 167.2L197.5 163.6L199.2 159.9L200.8 156.2L202.1 152.4L203.3 148.5L204.2 144.5L205.0 140.5L205.5 136.5L205.8 132.4L205.9 128.4" fill="none" stroke="#6d685d" stroke-width="1.3" stroke-linejoin="round"/><path d="M128.4 128.4L205.9 128.4" fill="none" stroke="#1a1a2e" stroke-width="2" stroke-linejoin="round"/><path d="M128.4 128.4L170.3 63.1" fill="none" stroke="#1a1a2e" stroke-width="2" stroke-linejoin="round"/><path d="M205.9 128.4L205.9 127.7L205.9 127.1L205.9 126.4L205.9 125.8L205.9 125.1L205.8 124.5L205.8 123.9L205.8 123.2L205.7 122.6L205.7 121.9L205.6 121.3L205.6 120.6L205.5 120.0L205.4 119.3L205.3 118.7L205.3 118.1L205.2 117.4L205.1 116.8L205.0 116.1L204.9 115.5L204.8 114.9L204.6 114.2L204.5 113.6L204.4 113.0L204.3 112.3L204.1 111.7L204.0 111.1L203.8 110.4L203.7 109.8L203.5 109.2L203.4 108.6L203.2 107.9L203.0 107.3L202.8 106.7L202.7 106.1L202.5 105.5L202.3 104.8L202.1 104.2L201.9 103.6L201.7 103.0L201.5 102.4L201.2 101.8L201.0 101.2L200.8 100.6L200.5 100.0L200.3 99.4L200.1 98.8L199.8 98.2L199.6 97.6L199.3 97.0L199.0 96.4L198.8 95.8L198.5 95.2L198.2 94.6L197.9 94.1L197.6 93.5L197.4 92.9L197.1 92.3L196.8 91.8L196.4 91.2L196.1 90.6L195.8 90.1L195.5 89.5L195.2 88.9L194.8 88.4L194.5 87.8L194.2 87.3L193.8 86.7L193.5 86.2L193.1 85.6L192.8 85.1L192.4 84.6L192.0 84.0L191.7 83.5L191.3 83.0L190.9 82.5L190.5 81.9L190.1 81.4L189.7 80.9L189.3 80.4L188.9 79.9L188.5 79.4L188.1 78.9L187.7 78.4L187.3 77.9L186.9 77.4L186.4 76.9L186.0 76.4L185.6 76.0L185.1 75.5L184.7 75.0L184.2 74.6L183.8 74.1L183.3 73.6L182.9 73.2L182.4 72.7L181.9 72.3L181.5 71.8L181.0 71.4L180.5 71.0L180.0 70.5L179.6 70.1L179.1 69.7L178.6 69.2L178.1 68.8L177.6 68.4L177.1 68.0L176.6 67.6L176.1 67.2L175.6 66.8L175.1 66.4L174.5 66.0L174.0 65.6L173.5 65.3L173.0 64.9L172.4 64.5L171.9 64.2L171.4 63.8L170.8 63.4L170.3 63.1" fill="none" stroke="#c0392b" stroke-width="4" stroke-linejoin="round"/><path d="M147.8 128.4L147.8 128.2L147.8 128.1L147.8 127.9L147.7 127.7L147.7 127.6L147.7 127.4L147.7 127.2L147.7 127.1L147.7 126.9L147.7 126.8L147.7 126.6L147.7 126.4L147.6 126.3L147.6 126.1L147.6 126.0L147.6 125.8L147.6 125.6L147.5 125.5L147.5 125.3L147.5 125.2L147.5 125.0L147.4 124.8L147.4 124.7L147.4 124.5L147.3 124.4L147.3 124.2L147.3 124.1L147.2 123.9L147.2 123.7L147.2 123.6L147.1 123.4L147.1 123.3L147.0 123.1L147.0 123.0L146.9 122.8L146.9 122.6L146.8 122.5L146.8 122.3L146.7 122.2L146.7 122.0L146.6 121.9L146.6 121.7L146.5 121.6L146.5 121.4L146.4 121.3L146.4 121.1L146.3 121.0L146.2 120.8L146.2 120.7L146.1 120.5L146.0 120.4L146.0 120.2L145.9 120.1L145.8 119.9L145.8 119.8L145.7 119.7L145.6 119.5L145.5 119.4L145.5 119.2L145.4 119.1L145.3 118.9L145.2 118.8L145.1 118.7L145.1 118.5L145.0 118.4L144.9 118.2L144.8 118.1L144.7 118.0L144.6 117.8L144.6 117.7L144.5 117.6L144.4 117.4L144.3 117.3L144.2 117.2L144.1 117.0L144.0 116.9L143.9 116.8L143.8 116.6L143.7 116.5L143.6 116.4L143.5 116.3L143.4 116.1L143.3 116.0L143.2 115.9L143.1 115.8L143.0 115.6L142.9 115.5L142.8 115.4L142.7 115.3L142.6 115.2L142.4 115.0L142.3 114.9L142.2 114.8L142.1 114.7L142.0 114.6L141.9 114.5L141.8 114.4L141.6 114.2L141.5 114.1L141.4 114.0L141.3 113.9L141.2 113.8L141.0 113.7L140.9 113.6L140.8 113.5L140.7 113.4L140.5 113.3L140.4 113.2L140.3 113.1L140.2 113.0L140.0 112.9L139.9 112.8L139.8 112.7L139.6 112.6L139.5 112.5L139.4 112.4L139.2 112.3L139.1 112.2L139.0 112.1L138.8 112.1" fill="none" stroke="#2c3e7a" stroke-width="1.6" stroke-linejoin="round"/><text x="263.0" y="142.4" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="135.4" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="161.6" y="117.3" text-anchor="middle" font-size="15" fill="#2c3e7a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">θ</text><text x="205.4" y="88.2" text-anchor="start" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">弧長 = θ</text><text x="167.2" y="145.4" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">半徑 1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">紅色弧長就是 $\theta$ 的弧度。圖中弧長剛好等於半徑，$\theta=1$ 弧度，約 $57.3^\circ$。</figcaption></figure></div>
:::

:::warn 微積分一律用弧度
題目寫 $\sin2$，意思是 $2$ 弧度，大約 $115^\circ$，不是 $2^\circ$。計算機要切到 RAD。角度制下 $\sin2^\circ\approx0.035$，弧度制下 $\sin2\approx0.909$，差很多。[1.3 的 $\frac{\sin x}x\to1$](limits.html#analytic) 只有弧度才成立。
:::

弧度的好處馬上看得到。半徑 $r$ 的圓，角 $\theta\ge0$（弧度）對應的弧長是 $s=r\theta$，扇形面積是 $\frac12r^2\theta$，不用再乘 $\frac\pi{180}$。例如半徑 $5$ 公分的皮帶輪轉 $2$ 弧度，皮帶就走 $10$ 公分。

:::example chP/P.4/u2 角度與弧度互換
(1) 把 $135^\circ$、$-90^\circ$ 換成弧度。(2) 把 $\frac{11\pi}6$、$-\frac{5\pi}4$ 換成角度。

== 步驟
**(1)**

- $135^\circ=135\cdot\frac\pi{180}=\frac{3\pi}4$ :: 約分，$135=3\cdot45$，$180=4\cdot45$。
- $-90^\circ=-90\cdot\frac\pi{180}=-\frac\pi2$ :: 負號留著，表示順時針。

**(2)**

- $\frac{11\pi}6=\frac{11\cdot180^\circ}6=330^\circ$ :: 把 $\pi$ 換成 $180^\circ$ 最快，$180\div6=30$，乘 $11$。
- $-\frac{5\pi}4=-\frac{5\cdot180^\circ}4=-225^\circ$ :: $180\div4=45$，乘 $5$。

== 用份數想
$\frac\pi6=30^\circ$、$\frac\pi4=45^\circ$、$\frac\pi3=60^\circ$、$\frac\pi2=90^\circ$。記住這四個，其他就是幾份的問題：$\frac{3\pi}4$ 是三份 $45^\circ$，$\frac{11\pi}6$ 是十一份 $30^\circ$，也就是一圈少 $30^\circ$。

== 驗算與錯法
**驗算。** $\frac{3\pi}4\approx2.356$，換回 $2.356\times57.3\approx135$。$\frac{11\pi}6$ 比 $2\pi$ 少一點，$330^\circ$ 也比 $360^\circ$ 少一點，合理。

**常見錯法。** 乘錯方向：$135\cdot\frac{180}\pi\approx7735$。弧度的數字應該比角度小很多，看到幾千就知道乘反了。
:::

### 六個三角函數

銳角可以用直角三角形定義。斜邊（hypotenuse）是最長的邊，對邊（opposite）在角的對面，鄰邊（adjacent）緊鄰著角。

:::definition 直角三角形的定義（$0\lt\theta\lt\frac\pi2$）
$$\sin\theta=\frac{\text{對邊}}{\text{斜邊}},\quad\cos\theta=\frac{\text{鄰邊}}{\text{斜邊}},\quad\tan\theta=\frac{\text{對邊}}{\text{鄰邊}}$$
$$\csc\theta=\frac{\text{斜邊}}{\text{對邊}},\quad\sec\theta=\frac{\text{斜邊}}{\text{鄰邊}},\quad\cot\theta=\frac{\text{鄰邊}}{\text{對邊}}$$
:::

由左到右、由上到下，名稱是正弦、餘弦、正切、餘割、正割、餘切。下面三個是上面三個的倒數。配對時注意：$\csc$ 配 $\sin$，$\sec$ 配 $\cos$。

三角形裡沒有 $120^\circ$ 的銳角，也沒有負的角。所以要換成圓的定義：

:::definition 圓的定義（任何角 $\theta$）
角放在標準位置，在終邊上取一點 $(x,y)$（不是原點），$r=\sqrt{x^2+y^2}$ 是它到原點的距離。
$$\sin\theta=\frac yr,\quad\cos\theta=\frac xr,\quad\tan\theta=\frac yx$$
$$\csc\theta=\frac ry,\quad\sec\theta=\frac rx,\quad\cot\theta=\frac xy$$
分母是 $0$ 時，那個函數沒有定義。
:::

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:290px"><svg viewBox="0 0 250 213" role="img" aria-label="直角三角形" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M32.5 164.0L196.9 164.0L196.9 40.8L32.5 164.0Z" fill="#f2f5fb" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M184.6 164.0L184.6 151.7L196.9 151.7" fill="none" stroke="#1a1a2e" stroke-width="1.3" stroke-linejoin="round"/><path d="M65.4 164.0L65.4 163.8L65.4 163.7L65.4 163.5L65.4 163.3L65.4 163.1L65.4 163.0L65.4 162.8L65.4 162.6L65.4 162.4L65.4 162.3L65.4 162.1L65.4 161.9L65.3 161.7L65.3 161.6L65.3 161.4L65.3 161.2L65.3 161.0L65.3 160.9L65.2 160.7L65.2 160.5L65.2 160.3L65.2 160.2L65.2 160.0L65.1 159.8L65.1 159.6L65.1 159.5L65.1 159.3L65.0 159.1L65.0 158.9L65.0 158.8L65.0 158.6L64.9 158.4L64.9 158.2L64.9 158.1L64.8 157.9L64.8 157.7L64.8 157.5L64.7 157.4L64.7 157.2L64.7 157.0L64.6 156.9L64.6 156.7L64.5 156.5L64.5 156.3L64.5 156.2L64.4 156.0L64.4 155.8L64.3 155.7L64.3 155.5L64.2 155.3L64.2 155.1L64.1 155.0L64.1 154.8L64.0 154.6L64.0 154.5L63.9 154.3L63.9 154.1L63.8 154.0L63.8 153.8L63.7 153.6L63.7 153.5L63.6 153.3L63.6 153.1L63.5 153.0L63.4 152.8L63.4 152.6L63.3 152.5L63.3 152.3L63.2 152.1L63.1 152.0L63.1 151.8L63.0 151.6L62.9 151.5L62.9 151.3L62.8 151.2L62.7 151.0L62.7 150.8L62.6 150.7L62.5 150.5L62.4 150.3L62.4 150.2L62.3 150.0L62.2 149.9L62.1 149.7L62.1 149.6L62.0 149.4L61.9 149.2L61.8 149.1L61.7 148.9L61.7 148.8L61.6 148.6L61.5 148.5L61.4 148.3L61.3 148.1L61.2 148.0L61.2 147.8L61.1 147.7L61.0 147.5L60.9 147.4L60.8 147.2L60.7 147.1L60.6 146.9L60.5 146.8L60.4 146.6L60.3 146.5L60.2 146.3L60.2 146.2L60.1 146.0L60.0 145.9L59.9 145.7L59.8 145.6L59.7 145.4L59.6 145.3L59.5 145.2L59.4 145.0L59.3 144.9L59.2 144.7L59.1 144.6L58.9 144.4L58.8 144.3" fill="none" stroke="#c0392b" stroke-width="1.8" stroke-linejoin="round"/><text x="79.8" y="155.0" text-anchor="middle" font-size="15" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">θ</text><text x="114.7" y="181.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">鄰邊</text><text x="202.9" y="102.4" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">對邊</text><text x="104.6" y="95.4" text-anchor="end" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">斜邊</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">銳角：用三角形的邊</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:290px"><svg viewBox="0 0 250 231" role="img" aria-label="圓的定義" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 121.4L232.4 121.4" stroke="#55504a" stroke-width="1.2"/><path d="M238.0 121.4L231.0 124.9L231.0 117.9Z" fill="#55504a"/><path d="M121.1 219.0L121.1 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M121.1 12.0L124.6 19.0L117.6 19.0Z" fill="#55504a"/><path d="M199.0 121.4L198.9 117.3L198.6 113.2L198.1 109.1L197.3 105.1L196.4 101.1L195.2 97.2L193.9 93.4L192.3 89.6L190.5 85.9L188.6 82.3L186.5 78.8L184.2 75.4L181.7 72.2L179.0 69.1L176.2 66.1L173.2 63.3L170.1 60.7L166.9 58.2L163.5 55.8L160.1 53.7L156.5 51.8L152.8 50.0L149.0 48.4L145.2 47.1L141.3 45.9L137.3 45.0L133.3 44.2L129.2 43.7L125.2 43.4L121.1 43.2L117.0 43.4L113.0 43.7L108.9 44.2L104.9 45.0L100.9 45.9L97.0 47.1L93.2 48.4L89.4 50.0L85.7 51.8L82.1 53.7L78.7 55.8L75.3 58.2L72.1 60.7L69.0 63.3L66.0 66.1L63.2 69.1L60.5 72.2L58.1 75.4L55.7 78.8L53.6 82.3L51.7 85.9L49.9 89.6L48.3 93.4L47.0 97.2L45.8 101.1L44.9 105.1L44.1 109.1L43.6 113.2L43.3 117.3L43.2 121.4L43.3 125.4L43.6 129.5L44.1 133.6L44.9 137.6L45.8 141.6L47.0 145.5L48.3 149.4L49.9 153.1L51.7 156.8L53.6 160.4L55.7 163.9L58.1 167.3L60.5 170.5L63.2 173.6L66.0 176.6L69.0 179.4L72.1 182.1L75.3 184.6L78.7 186.9L82.1 189.0L85.7 191.0L89.4 192.7L93.2 194.3L97.0 195.6L100.9 196.8L104.9 197.8L108.9 198.5L113.0 199.0L117.0 199.4L121.1 199.5L125.2 199.4L129.2 199.0L133.3 198.5L137.3 197.8L141.3 196.8L145.2 195.6L149.0 194.3L152.8 192.7L156.5 191.0L160.1 189.0L163.5 186.9L166.9 184.6L170.1 182.1L173.2 179.4L176.2 176.6L179.0 173.6L181.7 170.5L184.2 167.3L186.5 163.9L188.6 160.4L190.5 156.8L192.3 153.1L193.9 149.4L195.2 145.5L196.4 141.6L197.3 137.6L198.1 133.6L198.6 129.5L198.9 125.4L199.0 121.4" fill="none" stroke="#6d685d" stroke-width="1.3" stroke-linejoin="round"/><path d="M121.1 121.4L75.2 58.2" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M75.2 58.2L75.2 121.4" fill="none" stroke="#c0392b" stroke-width="2" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M75.2 121.4L121.1 121.4" fill="none" stroke="#1a6b4a" stroke-width="3" stroke-linejoin="round"/><path d="M144.5 121.4L144.5 120.9L144.5 120.5L144.4 120.1L144.4 119.6L144.4 119.2L144.3 118.8L144.3 118.4L144.2 117.9L144.2 117.5L144.1 117.1L144.0 116.7L143.9 116.2L143.8 115.8L143.7 115.4L143.6 115.0L143.5 114.6L143.4 114.2L143.2 113.8L143.1 113.4L142.9 113.0L142.8 112.6L142.6 112.2L142.4 111.8L142.3 111.4L142.1 111.0L141.9 110.6L141.7 110.2L141.5 109.9L141.3 109.5L141.0 109.1L140.8 108.7L140.6 108.4L140.3 108.0L140.1 107.7L139.8 107.3L139.6 107.0L139.3 106.7L139.0 106.3L138.8 106.0L138.5 105.7L138.2 105.4L137.9 105.0L137.6 104.7L137.3 104.4L137.0 104.1L136.7 103.9L136.3 103.6L136.0 103.3L135.7 103.0L135.3 102.8L135.0 102.5L134.6 102.3L134.3 102.0L133.9 101.8L133.6 101.5L133.2 101.3L132.8 101.1L132.5 100.9L132.1 100.7L131.7 100.5L131.3 100.3L130.9 100.1L130.5 99.9L130.2 99.8L129.8 99.6L129.4 99.4L129.0 99.3L128.5 99.1L128.1 99.0L127.7 98.9L127.3 98.8L126.9 98.7L126.5 98.6L126.1 98.5L125.7 98.4L125.2 98.3L124.8 98.2L124.4 98.2L124.0 98.1L123.5 98.1L123.1 98.0L122.7 98.0L122.3 98.0L121.8 97.9L121.4 97.9L121.0 97.9L120.5 97.9L120.1 97.9L119.7 98.0L119.3 98.0L118.8 98.0L118.4 98.1L118.0 98.1L117.6 98.2L117.1 98.3L116.7 98.3L116.3 98.4L115.9 98.5L115.5 98.6L115.0 98.7L114.6 98.8L114.2 99.0L113.8 99.1L113.4 99.2L113.0 99.4L112.6 99.5L112.2 99.7L111.8 99.9L111.4 100.0L111.0 100.2L110.6 100.4L110.3 100.6L109.9 100.8L109.5 101.0L109.1 101.2L108.8 101.5L108.4 101.7L108.0 101.9L107.7 102.2L107.3 102.4" fill="none" stroke="#a86b07" stroke-width="1.8" stroke-linejoin="round"/><circle cx="75.2" cy="58.2" r="4" fill="#c0392b" stroke="#c0392b" stroke-width="1.8"/><text x="233.0" y="135.4" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="128.1" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="73.2" y="50.2" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">(x, y)</text><text x="67.2" y="89.8" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="98.2" y="137.4" text-anchor="middle" font-size="13" fill="#1a6b4a" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="107.2" y="85.8" text-anchor="middle" font-size="15" fill="#2c3e7a" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">r</text><text x="147.1" y="99.9" text-anchor="middle" font-size="15" fill="#a86b07" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">θ</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">任何角：用終邊上的點。圖中 $x\lt0$，所以 $\cos\theta\lt0$</figcaption></figure></div>
:::

取 $r=1$ 最簡單，這個圓叫**單位圓**（unit circle）。這時

$$\text{點的座標}=(\cos\theta,\ \sin\theta)$$

**橫座標是 $\cos$，縱座標是 $\sin$。** 記住這一句，象限的正負號就不用背：右半邊 $x\gt0$，$\cos$ 正；上半邊 $y\gt0$，$\sin$ 正；$\tan=\frac yx$，同號時正，在第一、三象限。

:::widget ch_p_circle 單位圓與波形同步
轉動角度。左邊紅點在圓上走，右邊把它的高度（或橫座標）記錄成曲線。看三件事：轉過的弧長就是弧度；轉過 $2\pi$ 之後曲線開始重複；換成 $\tan$，靠近 $\frac\pi2$ 時會衝出圖外，因為分母 $x$ 靠近 $0$。
:::

### 特殊角

兩個三角形就能推出全部的值：正方形切一半，得到 $45^\circ$；正三角形切一半，得到 $30^\circ$ 和 $60^\circ$。

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 200px;max-width:290px"><svg viewBox="0 0 220 197" role="img" aria-label="45 度三角形" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M40.8 156.2L156.1 156.2L156.1 40.8L40.8 156.2Z" fill="#f2f5fb" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M144.6 156.2L144.6 144.6L156.1 144.6" fill="none" stroke="#1a1a2e" stroke-width="1.2" stroke-linejoin="round"/><text x="98.5" y="173.2" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="166.1" y="102.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="86.5" y="93.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">√2</text><text x="70.8" y="148.1" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">45°</text><text x="143.0" y="75.1" text-anchor="middle" font-size="12" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">45°</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">正方形沿對角線切開，斜邊 $\sqrt{1+1}=\sqrt2$</figcaption></figure><figure style="margin:0;flex:1 1 200px;max-width:290px"><svg viewBox="0 0 260 166" role="img" aria-label="30 60 度三角形" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M38.7 131.8L193.0 131.8L193.0 43.1L38.7 131.8Z" fill="#f2f5fb" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M184.1 131.8L184.1 122.9L193.0 122.9" fill="none" stroke="#1a1a2e" stroke-width="1.2" stroke-linejoin="round"/><text x="115.8" y="148.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">√3</text><text x="203.0" y="91.4" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="109.8" y="79.4" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2</text><text x="77.9" y="126.5" text-anchor="middle" font-size="13" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">30°</text><text x="177.4" y="71.7" text-anchor="middle" font-size="12" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">60°</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">邊長 $2$ 的正三角形切半，高 $\sqrt{4-1}=\sqrt3$</figcaption></figure></div>
:::

| $\theta$ | $0$ | $\frac\pi6$ | $\frac\pi4$ | $\frac\pi3$ | $\frac\pi2$ | $\pi$ | $\frac{3\pi}2$ |
|---|---|---|---|---|---|---|---|
| 角度 | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $180^\circ$ | $270^\circ$ |
| $\sin\theta$ | $0$ | $\frac12$ | $\frac{\sqrt2}2$ | $\frac{\sqrt3}2$ | $1$ | $0$ | $-1$ |
| $\cos\theta$ | $1$ | $\frac{\sqrt3}2$ | $\frac{\sqrt2}2$ | $\frac12$ | $0$ | $-1$ | $0$ |
| $\tan\theta$ | $0$ | $\frac1{\sqrt3}$ | $1$ | $\sqrt3$ | 無定義 | $0$ | 無定義 |

記憶法：$\sin$ 那一列從 $0^\circ$ 到 $90^\circ$ 是 $\frac{\sqrt0}2,\frac{\sqrt1}2,\frac{\sqrt2}2,\frac{\sqrt3}2,\frac{\sqrt4}2$。$\cos$ 倒過來寫。$\tan$ 是上面除以下面。

:::strategy 任何特殊角，三步
1. **畫出來**，看終邊在第幾象限。
2. 找**參考角**：終邊和 $x$ 軸夾的銳角，查上表得到大小。
3. 由象限決定**正負號**：$\sin$ 看上下，$\cos$ 看左右。
:::

:::example chP/P.4/u3 由終邊上的點求值
(1) 點 $(1,-\sqrt3)$ 在 $\theta$ 的終邊上，求 $\sin\theta$、$\cos\theta$、$\tan\theta$。(2) 列出 $0$、$\frac\pi6$、$\frac\pi4$、$\frac\pi3$、$\frac\pi2$、$\pi$、$\frac{3\pi}2$ 的三角函數值。

== 步驟
**(1)**

- $x=1,\quad y=-\sqrt3$ :: 右邊、下面，第四象限。先預期 $\cos$ 正、$\sin$ 負、$\tan$ 負。
- $r=\sqrt{1^2+(-\sqrt3)^2}=\sqrt{1+3}=2$ :: 到原點的距離，一定是正的。$(-\sqrt3)^2=3$。
- $\sin\theta=\frac yr=-\frac{\sqrt3}2$ :: 縱座標除以 $r$。
- $\cos\theta=\frac xr=\frac12$ :: 橫座標除以 $r$。
- $\tan\theta=\frac yx=-\sqrt3$ :: 縱除以橫。三個符號都和預期一樣。

**(2)**

- $\frac\pi6$：$\sin=\frac12,\ \cos=\frac{\sqrt3}2,\ \tan=\frac1{\sqrt3}$ :: 邊長 $1,\sqrt3,2$ 的三角形，$30^\circ$ 的對邊是最短的 $1$。
- $\frac\pi4$：$\sin=\cos=\frac{\sqrt2}2,\ \tan=1$ :: 邊長 $1,1,\sqrt2$ 的三角形，$\frac1{\sqrt2}=\frac{\sqrt2}2$。
- $\frac\pi3$：$\sin=\frac{\sqrt3}2,\ \cos=\frac12,\ \tan=\sqrt3$ :: 同一個 $1,\sqrt3,2$ 三角形，從另一個角看，$\sin$ 和 $\cos$ 對調。
- $0$：$(\cos,\sin)=(1,0)$，$\tan=0$ :: 單位圓最右邊的點。
- $\frac\pi2$：$(\cos,\sin)=(0,1)$，$\tan$ 無定義 :: 最上面的點，$\frac10$ 不能算。
- $\pi$：$(\cos,\sin)=(-1,0)$，$\tan=0$ :: 最左邊的點，$\frac0{-1}=0$。
- $\frac{3\pi}2$：$(\cos,\sin)=(0,-1)$，$\tan$ 無定義 :: 最下面的點。

== 這個角是幾度
(1) 的參考角：$\frac{|y|}{|x|}=\sqrt3$，是 $60^\circ$。第四象限，所以 $\theta=360^\circ-60^\circ=300^\circ=\frac{5\pi}3$，或說 $-\frac\pi3$，再加任意圈數。

== 驗算與錯法
**驗算。** (1) $\sin^2\theta+\cos^2\theta=\frac34+\frac14=1$。表中每一欄也都可以這樣檢查，例如 $\frac\pi6$：$\frac14+\frac34=1$。

**常見錯法一。** $r=\sqrt{1-3}$，忘記負數平方後變正。$r$ 是距離，根號裡不會出現負數。

**常見錯法二。** 忘了除以 $r$，寫 $\sin\theta=-\sqrt3$。$\sin$ 和 $\cos$ 的值永遠在 $-1$ 和 $1$ 之間，$-\sqrt3\approx-1.73$ 超出範圍，一定錯。
:::

:::quiz P.4 弧度
半徑 $3$ 的圓上，圓心角 $60^\circ$ 對應的弧長是？
- [ ] $180$ :: 用了 $r\theta=3\cdot60$。$s=r\theta$ 裡的 $\theta$ 要用弧度。
- [ ] $\frac\pi3$ :: 這是半徑 $1$ 的弧長，也就是弧度本身。半徑 $3$ 要再乘 $3$。
- [ ] $\frac{3\pi}2$ :: 這是 $s=\frac12r^2\theta$，扇形的面積。
- [x] $\pi$ :: 對。$60^\circ=\frac\pi3$，$s=3\cdot\frac\pi3=\pi$。
:::

:::quiz P.4 象限
$\sin\theta\lt0$ 而且 $\cos\theta\gt0$，$\theta$ 的終邊在第幾象限？
- [ ] 第二 :: 第二象限在左上，$\cos\lt0$、$\sin\gt0$，剛好相反。
- [ ] 第三 :: 第三象限在左下，兩個都是負的。
- [x] 第四 :: 對。$\sin$ 是高度，負的在下面；$\cos$ 是橫座標，正的在右邊。右下角是第四象限。
:::

## 三角公式與方程式 {#p4id P.4}

:::why
$\sin^2x$ 沒辦法直接積分，改寫成 $\frac{1-\cos2x}2$ 就可以。後面用三角公式，大多是為了這種改寫。不需要全部死背，記住幾條，其他推得出來。
:::

### 第一組：基本關係

- **倒數**：$\sin\theta\csc\theta=1$，$\cos\theta\sec\theta=1$，$\tan\theta\cot\theta=1$。
- **商**：$\tan\theta=\frac{\sin\theta}{\cos\theta}$，$\cot\theta=\frac{\cos\theta}{\sin\theta}$。
- 商也能寫成乘積：$\tan\theta=\sin\theta\sec\theta$，$\cot\theta=\cos\theta\csc\theta$。
- **平方關係**（Pythagorean identities）：

$$\sin^2\theta+\cos^2\theta=1$$
$$\tan^2\theta+1=\sec^2\theta$$
$$\cot^2\theta+1=\csc^2\theta$$

第一條就是單位圓 $x^2+y^2=1$。把它整條除以 $\cos^2\theta$ 得到第二條，除以 $\sin^2\theta$ 得到第三條。所以只要記一條。

寫法上，$\sin^2\theta$ 是 $(\sin\theta)^2$ 的縮寫。唯一的例外是 $-1$：$\sin^{-1}x$ 是反函數，不是 $\frac1{\sin x}$。

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:360px"><svg viewBox="0 0 300 229" role="img" aria-label="六角形記憶圖" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M150.0 114.5L106.6 46.2L193.4 46.2Z" fill="#c9d5f0" stroke="#2c3e7a" stroke-width="1" stroke-linejoin="round"/><path d="M150.0 114.5L63.3 114.5L106.6 182.8Z" fill="#c9d5f0" stroke="#2c3e7a" stroke-width="1" stroke-linejoin="round"/><path d="M150.0 114.5L236.7 114.5L193.4 182.8Z" fill="#c9d5f0" stroke="#2c3e7a" stroke-width="1" stroke-linejoin="round"/><path d="M106.6 46.2L193.4 46.2L236.7 114.5L193.4 182.8L106.6 182.8L63.3 114.5L106.6 46.2" fill="none" stroke="#2c3e7a" stroke-width="1.6" stroke-linejoin="round"/><circle cx="106.6" cy="46.2" r="17" fill="#fff" stroke="#2c3e7a" stroke-width="1.6"/><circle cx="193.4" cy="46.2" r="17" fill="#fff" stroke="#2c3e7a" stroke-width="1.6"/><circle cx="236.7" cy="114.5" r="17" fill="#fff" stroke="#2c3e7a" stroke-width="1.6"/><circle cx="193.4" cy="182.8" r="17" fill="#fff" stroke="#2c3e7a" stroke-width="1.6"/><circle cx="106.6" cy="182.8" r="17" fill="#fff" stroke="#2c3e7a" stroke-width="1.6"/><circle cx="63.3" cy="114.5" r="17" fill="#fff" stroke="#2c3e7a" stroke-width="1.6"/><circle cx="150.0" cy="114.5" r="17" fill="#fff" stroke="#2c3e7a" stroke-width="1.6"/><text x="106.6" y="51.2" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">sin</text><text x="193.4" y="51.2" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">cos</text><text x="236.7" y="119.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">cot</text><text x="193.4" y="187.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">csc</text><text x="106.6" y="187.8" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">sec</text><text x="63.3" y="119.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">tan</text><text x="150.0" y="119.5" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">講義的六角形。通過中心對角的兩個相乘等於 $1$：$\sin\cdot\csc=1$。每個塗色三角形，上面兩個頂點的平方相加，等於下面頂點的平方：$\tan^2\theta+1=\sec^2\theta$。每個頂點等於它兩個鄰居的乘積：$\tan=\sin\cdot\sec$。</figcaption></figure></div>
:::

### 第二組：轉個角度

| 公式 | 圓上的意思 |
|---|---|
| $\sin(-\theta)=\sin(2\pi-\theta)=-\sin\theta$ | 上下翻，高度變號 |
| $\cos(-\theta)=\cos(2\pi-\theta)=\cos\theta$ | 上下翻，橫座標不變 |
| $\tan(-\theta)=\tan(2\pi-\theta)=-\tan\theta$ | |
| $\sin(\pi\pm\theta)=\mp\sin\theta$ | 轉半圈附近 |
| $\cos(\pi\pm\theta)=-\cos\theta$ | |
| $\tan(\pi\pm\theta)=\pm\tan\theta$ | |

前三列也說明 $\sin$、$\tan$ 是奇函數，$\cos$ 是偶函數。

$\pm$ 和 $\mp$ 出現在同一條式子時，**一起取上面，或一起取下面**。例如 $\sin(\pi\pm\theta)=\mp\sin\theta$ 是兩條：$\sin(\pi+\theta)=-\sin\theta$ 和 $\sin(\pi-\theta)=+\sin\theta$。

加減 $\frac\pi2$ 或 $\frac{3\pi}2$ 時，$\sin$ 和 $\cos$ 會互換，$\tan$ 會變成 $\cot$：

| 公式 | |
|---|---|
| $\sin\left(\frac\pi2\pm\theta\right)=\cos\theta$ | $\sin\left(\frac{3\pi}2\pm\theta\right)=-\cos\theta$ |
| $\cos\left(\frac\pi2\pm\theta\right)=\mp\sin\theta$ | $\cos\left(\frac{3\pi}2\pm\theta\right)=\pm\sin\theta$ |
| $\tan\left(\frac\pi2\pm\theta\right)=\mp\cot\theta$ | $\tan\left(\frac{3\pi}2\pm\theta\right)=\mp\cot\theta$ |

:::supp 不背這張表的方法
任何一條都分兩步：

1. **換不換名字？** 加減 $\pi$、$2\pi$（水平方向）不換。加減 $\frac\pi2$、$\frac{3\pi}2$（鉛直方向）要換，$\sin\leftrightarrow\cos$，$\tan\leftrightarrow\cot$。
2. **正負號？** 把 $\theta$ 當成很小的銳角，看左邊整個角落在第幾象限，左邊的函數在那裡是正是負。

例如 $\cos\left(\frac{3\pi}2+\theta\right)$：有 $\frac{3\pi}2$，換成 $\sin\theta$。$270^\circ$ 再多一點是第四象限，$\cos$ 是正的。所以等於 $+\sin\theta$。
:::

### 第三組：和角、倍角、半角

| 名稱 | 公式 |
|---|---|
| 和差角 | $\sin(\theta\pm\phi)=\sin\theta\cos\phi\pm\cos\theta\sin\phi$ |
| | $\cos(\theta\pm\phi)=\cos\theta\cos\phi\mp\sin\theta\sin\phi$ |
| | $\tan(\theta\pm\phi)=\frac{\tan\theta\pm\tan\phi}{1\mp\tan\theta\tan\phi}$ |
| 二倍角 | $\sin2\theta=2\sin\theta\cos\theta$ |
| | $\cos2\theta=\cos^2\theta-\sin^2\theta$ |
| | $\cos2\theta=2\cos^2\theta-1$ |
| | $\cos2\theta=1-2\sin^2\theta$ |
| 三倍角 | $\sin3\theta=3\sin\theta-4\sin^3\theta$ |
| | $\cos3\theta=4\cos^3\theta-3\cos\theta$ |
| 半角 | $\sin^2\frac\theta2=\frac{1-\cos\theta}2$ |
| | $\cos^2\frac\theta2=\frac{1+\cos\theta}2$ |

要背的只有 $\sin(\theta+\phi)$ 和 $\cos(\theta+\phi)$。令 $\phi=\theta$ 就得到二倍角。把 $\cos2\theta=1-2\sin^2\theta$ 移項，得

$$\sin^2\theta=\frac{1-\cos2\theta}2,\qquad\cos^2\theta=\frac{1+\cos2\theta}2$$

這就是半角公式換個寫法，[8.3](techniques.html#trig) 最常用這兩條。

:::warn $\sin(a+b)\ne\sin a+\sin b$
$\sin$ 不能像乘法一樣分配進去。取 $a=b=\frac\pi2$：左邊 $\sin\pi=0$，右邊 $1+1=2$。同樣地，$\sin2x\ne2\sin x$，$\frac{\sin2x}{2}\ne\sin x$，也不能把 $\frac{\sin x}{x}$ 的 $x$ 約掉。
:::

:::example chP/P.4/u4 用公式求非特殊角的值
(1) 求 $\sin\frac{4\pi}3$、$\cos\frac{5\pi}6$、$\tan\frac{7\pi}4$。(2) 求 $\sin15^\circ$、$\tan\frac{5\pi}{12}$。

== 步驟
**(1) 拆成 $\pi$ 或 $2\pi$ 加減一個銳角**

- $\sin\frac{4\pi}3=\sin\left(\pi+\frac\pi3\right)=-\sin\frac\pi3$ :: $\sin(\pi+\theta)=-\sin\theta$。第三象限，高度是負的。
- $\sin\frac{4\pi}3=-\frac{\sqrt3}2$ :: 查表 $\sin\frac\pi3=\frac{\sqrt3}2$。
- $\cos\frac{5\pi}6=\cos\left(\pi-\frac\pi6\right)=-\cos\frac\pi6=-\frac{\sqrt3}2$ :: 第二象限在左邊，$\cos$ 是負的。
- $\tan\frac{7\pi}4=\tan\left(2\pi-\frac\pi4\right)=-\tan\frac\pi4=-1$ :: 第四象限，$\frac yx$ 一正一負。

**(2) 拆成兩個特殊角**

- $\sin15^\circ=\sin(45^\circ-30^\circ)$ :: $15$ 不在表上，$45$ 和 $30$ 都在。
- $=\sin45^\circ\cos30^\circ-\cos45^\circ\sin30^\circ$ :: 差角公式，$\sin$ 的公式中間符號不變。
- $=\frac{\sqrt2}2\cdot\frac{\sqrt3}2-\frac{\sqrt2}2\cdot\frac12$ :: 代入四個值。
- $=\frac{\sqrt6-\sqrt2}4$ :: $\sqrt2\cdot\sqrt3=\sqrt6$，分母都是 $4$。
- $\tan\frac{5\pi}{12}=\tan\left(\frac\pi4+\frac\pi6\right)$ :: $\frac\pi4=\frac{3\pi}{12}$，$\frac\pi6=\frac{2\pi}{12}$，加起來是 $\frac{5\pi}{12}$。
- $=\frac{1+\frac1{\sqrt3}}{1-1\cdot\frac1{\sqrt3}}$ :: 和角公式，$\tan\frac\pi4=1$，$\tan\frac\pi6=\frac1{\sqrt3}$。分母的符號和分子相反。
- $=\frac{\sqrt3+1}{\sqrt3-1}$ :: 分子分母同乘 $\sqrt3$，去掉小分數。
- $=\frac{(\sqrt3+1)^2}{(\sqrt3-1)(\sqrt3+1)}$ :: 同乘 $\sqrt3+1$，讓分母的根號消失。這叫有理化，1.3 會再用。
- $=\frac{4+2\sqrt3}2=2+\sqrt3$ :: 分子 $3+2\sqrt3+1$，分母是平方差 $3-1=2$。

== 用參考角看 (1)
$\frac{4\pi}3=240^\circ$，在第三象限，和 $x$ 軸夾 $60^\circ$。大小是 $\sin60^\circ=\frac{\sqrt3}2$，在下面所以是負的。$\frac{5\pi}6=150^\circ$，夾 $30^\circ$，在左邊。$\frac{7\pi}4=315^\circ$，夾 $45^\circ$，在右下。和公式的結果都一樣。

== 驗算與錯法
**驗算。** 計算機切到 RAD：$\sin\frac{4\pi}3\approx-0.866=-\frac{\sqrt3}2$。$\sin15^\circ\approx0.2588$，$\frac{2.4495-1.4142}4\approx0.2588$。$\tan75^\circ\approx3.732=2+1.732$。

**常見錯法一。** 寫成 $\sin\frac{4\pi}3=-\sqrt3$，漏了分母 $2$。$\sin$ 的值不會小於 $-1$，一看就知道不對。

**常見錯法二。** $\sin15^\circ=\sin45^\circ-\sin30^\circ\approx0.207$。$\sin$ 不能拆開。
:::

:::widget ch_p_trig 速查練習台
選「特殊角」或「恆等式」，逐題作答。答錯會說明象限、參考角，或用一個角代進去給你看為什麼不對。題目順序固定，練到不用想就能答。
:::

### 解三角方程式

$\sin\theta=\frac12$ 問的是「哪些角的高度是 $\frac12$」。圓一直繞，所以沒有限制範圍時，答案有無限多個，用「$+2k\pi$，$k\in\mathbb Z$」一次寫完。

:::example chP/P.4/u5 解三角方程式
(1) 求滿足 $\sin\theta=\frac12$ 的 $\theta$。(2) 在 $0\le\theta\lt2\pi$ 中，解 $\cos2\theta=2-3\sin\theta$。

== 步驟
**(1)**

- $\sin\theta=\frac12\gt0$，終邊在第一或第二象限 :: 高度是正的，在上半圓。同一個高度左右各一點。
- 參考角 $\frac\pi6$ :: 查表，$\sin\frac\pi6=\frac12$。
- 一圈內：$\theta=\frac\pi6$ 或 $\theta=\pi-\frac\pi6=\frac{5\pi}6$ :: 第二象限的角是 $\pi$ 減參考角。
- $\theta=\frac\pi6+2k\pi$ 或 $\frac{5\pi}6+2k\pi,\ k\in\mathbb Z$ :: 每多轉一圈，又回到同一點。

**(2)**

- $1-2\sin^2\theta=2-3\sin\theta$ :: $\cos2\theta$ 有三種寫法。方程式另一邊是 $\sin\theta$，所以選只有 $\sin$ 的那一種。
- $2\sin^2\theta-3\sin\theta+1=0$ :: 全部移到右邊再對調，讓平方項是正的。
- $2u^2-3u+1=0,\quad u=\sin\theta$ :: 把 $\sin\theta$ 看成一個字母，就是普通的一元二次方程式。
- $(2u-1)(u-1)=0$ :: 乘開檢查：$2u^2-2u-u+1$。
- $\sin\theta=\frac12$ 或 $\sin\theta=1$ :: 換回來。兩個值都在 $-1$ 到 $1$ 之間，都可能發生。
- $\sin\theta=\frac12:\ \theta=\frac\pi6,\ \frac{5\pi}6$ :: 用 (1) 的結果，只留一圈內的。
- $\sin\theta=1:\ \theta=\frac\pi2$ :: 單位圓最高點，只有一個。
- $\theta=\frac\pi6,\ \frac\pi2,\ \frac{5\pi}6$ :: 合起來三個解。

== 圖形
(1) 就是水平線 $y=\frac12$ 和曲線 $y=\sin\theta$ 的交點。在單位圓的互動裡選 $\sin$，轉到 $30^\circ$ 和 $150^\circ$，紅點一樣高。

== 驗算與錯法
**驗算。** 三個都代回 (2)：

| $\theta$ | $\cos2\theta$ | $2-3\sin\theta$ |
|---|---|---|
| $\frac\pi6$ | $\cos\frac\pi3=\frac12$ | $2-\frac32=\frac12$ |
| $\frac\pi2$ | $\cos\pi=-1$ | $2-3=-1$ |
| $\frac{5\pi}6$ | $\cos\frac{5\pi}3=\frac12$ | $2-\frac32=\frac12$ |

**常見錯法一。** (1) 只寫 $\frac\pi6$。計算機的 $\sin^{-1}$ 只給一個答案，第二象限的那個要自己補。

**常見錯法二。** (2) 寫 $\cos2\theta=2\cos\theta$。取 $\theta=0$：$\cos0=1$，$2\cos0=2$。
:::

:::quiz P.4 平方關係
$\frac\pi2\lt\theta\lt\pi$ 且 $\sin\theta=\frac35$，$\cos\theta$ 是多少？
- [ ] $\frac45$ :: 大小對，符號錯。第二象限在左邊，$\cos$ 是負的。
- [x] $-\frac45$ :: 對。$\cos^2\theta=1-\frac9{25}=\frac{16}{25}$，$\cos\theta=\pm\frac45$，第二象限取負。
- [ ] $\frac25$ :: 用了 $1-\frac35$。平方關係要平方，$\sin+\cos$ 並不等於 $1$。
- [ ] $-\frac{16}{25}$ :: 忘了開平方。
:::

## 三角函數的圖形 {#p4graph P.4}

:::why
家裡的插座電壓是 $v=155.6\sin(120\pi t)$，每秒來回 $60$ 次。$155.6$ 決定最高多少伏，$120\pi$ 決定來回多快。這一節學會從式子直接讀出這兩件事。
:::

:::definition 週期函數（Periodic function）
如果有一個正數 $p$，使得 $f(x+p)=f(x)$ 對定義域裡所有 $x$ 都成立，$f$ 就是**週期函數**。最小的那個正數 $p$ 叫**週期**（period）。常數函數沒有最小的，是例外。
:::

意思是往右移 $p$，圖形和自己重合。$\sin x$ 移 $2\pi$ 重合，移 $4\pi$ 也重合，週期取最小的 $2\pi$。

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 240px;max-width:560px"><svg viewBox="0 0 460 190" role="img" aria-label="y = sin x 的週期與振幅" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 95.0L442.4 95.0" stroke="#55504a" stroke-width="1.2"/><path d="M448.0 95.0L441.0 98.5L441.0 91.5Z" fill="#55504a"/><path d="M142.8 178.0L142.8 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M142.8 12.0L146.3 19.0L139.3 19.0Z" fill="#55504a"/><path d="M12.0 75.7L14.7 78.7L17.4 81.7L20.2 84.9L22.9 88.1L25.6 91.4L28.4 94.6L31.1 97.9L33.8 101.2L36.5 104.4L39.2 107.6L42.0 110.7L44.7 113.7L47.4 116.6L50.2 119.4L52.9 122.0L55.6 124.5L58.3 126.8L61.1 129.0L63.8 131.0L66.5 132.7L69.2 134.3L71.9 135.6L74.7 136.7L77.4 137.5L80.1 138.2L82.9 138.5L85.6 138.7L88.3 138.6L91.0 138.2L93.8 137.6L96.5 136.8L99.2 135.7L101.9 134.4L104.6 132.9L107.4 131.2L110.1 129.2L112.8 127.1L115.6 124.8L118.3 122.3L121.0 119.7L123.7 116.9L126.5 114.0L129.2 111.0L131.9 107.9L134.6 104.7L137.4 101.5L140.1 98.3L142.8 95.0L145.5 91.7L148.2 88.5L151.0 85.3L153.7 82.1L156.4 79.0L159.1 76.0L161.9 73.1L164.6 70.3L167.3 67.7L170.0 65.2L172.8 62.9L175.5 60.8L178.2 58.8L181.0 57.1L183.7 55.6L186.4 54.3L189.1 53.2L191.9 52.4L194.6 51.8L197.3 51.4L200.0 51.3L202.8 51.5L205.5 51.8L208.2 52.5L210.9 53.3L213.6 54.4L216.4 55.7L219.1 57.3L221.8 59.0L224.5 61.0L227.3 63.2L230.0 65.5L232.7 68.0L235.5 70.6L238.2 73.4L240.9 76.3L243.6 79.3L246.3 82.4L249.1 85.6L251.8 88.8L254.5 92.1L257.2 95.4L260.0 98.6L262.7 101.9L265.4 105.1L268.2 108.3L270.9 111.3L273.6 114.3L276.3 117.2L279.0 120.0L281.8 122.6L284.5 125.0L287.2 127.3L290.0 129.4L292.7 131.4L295.4 133.1L298.1 134.6L300.8 135.8L303.6 136.9L306.3 137.7L309.0 138.3L311.8 138.6L314.5 138.7L317.2 138.5L319.9 138.1L322.7 137.5L325.4 136.6L328.1 135.4L330.8 134.1L333.5 132.5L336.3 130.7L339.0 128.8L341.7 126.6L344.5 124.2L347.2 121.7L349.9 119.1L352.6 116.3L355.3 113.3L358.1 110.3L360.8 107.2L363.5 104.0L366.2 100.8L369.0 97.5L371.7 94.3L374.4 91.0L377.2 87.7L379.9 84.5L382.6 81.4L385.3 78.3L388.0 75.3L390.8 72.5L393.5 69.7L396.2 67.1L399.0 64.7L401.7 62.4L404.4 60.3L407.1 58.4L409.8 56.7L412.6 55.3L415.3 54.0L418.0 53.0L420.8 52.2L423.5 51.7L426.2 51.4L428.9 51.3L431.7 51.5L434.4 52.0L437.1 52.6L439.8 53.5L442.5 54.7L445.3 56.1L448.0 57.7" fill="none" stroke="#6d685d" stroke-width="1.8" stroke-linejoin="round"/><path d="M142.8 95.0L144.2 93.3L145.7 91.6L147.1 89.9L148.5 88.2L149.9 86.5L151.4 84.8L152.8 83.1L154.2 81.5L155.6 79.9L157.1 78.3L158.5 76.7L159.9 75.2L161.3 73.7L162.8 72.2L164.2 70.7L165.6 69.3L167.1 68.0L168.5 66.6L169.9 65.3L171.3 64.1L172.8 62.9L174.2 61.8L175.6 60.7L177.0 59.7L178.5 58.7L179.9 57.8L181.3 56.9L182.8 56.1L184.2 55.3L185.6 54.6L187.0 54.0L188.5 53.5L189.9 53.0L191.3 52.5L192.7 52.2L194.2 51.9L195.6 51.6L197.0 51.5L198.4 51.3L199.9 51.3L201.3 51.3L202.7 51.5L204.2 51.6L205.6 51.9L207.0 52.2L208.4 52.5L209.9 53.0L211.3 53.5L212.7 54.0L214.1 54.6L215.6 55.3L217.0 56.1L218.4 56.9L219.8 57.8L221.3 58.7L222.7 59.7L224.1 60.7L225.6 61.8L227.0 62.9L228.4 64.1L229.8 65.3L231.3 66.6L232.7 68.0L234.1 69.3L235.5 70.7L237.0 72.2L238.4 73.7L239.8 75.2L241.2 76.7L242.7 78.3L244.1 79.9L245.5 81.5L247.0 83.1L248.4 84.8L249.8 86.5L251.2 88.2L252.7 89.9L254.1 91.6L255.5 93.3L256.9 95.0L258.4 96.7L259.8 98.4L261.2 100.1L262.7 101.8L264.1 103.5L265.5 105.2L266.9 106.9L268.4 108.5L269.8 110.1L271.2 111.7L272.6 113.3L274.1 114.8L275.5 116.3L276.9 117.8L278.3 119.3L279.8 120.7L281.2 122.0L282.6 123.4L284.1 124.7L285.5 125.9L286.9 127.1L288.3 128.2L289.8 129.3L291.2 130.3L292.6 131.3L294.0 132.2L295.5 133.1L296.9 133.9L298.3 134.7L299.7 135.4L301.2 136.0L302.6 136.5L304.0 137.0L305.5 137.5L306.9 137.8L308.3 138.1L309.7 138.4L311.2 138.5L312.6 138.7L314.0 138.7L315.4 138.7L316.9 138.5L318.3 138.4L319.7 138.1L321.2 137.8L322.6 137.5L324.0 137.0L325.4 136.5L326.9 136.0L328.3 135.4L329.7 134.7L331.1 133.9L332.6 133.1L334.0 132.2L335.4 131.3L336.8 130.3L338.3 129.3L339.7 128.2L341.1 127.1L342.6 125.9L344.0 124.7L345.4 123.4L346.8 122.0L348.3 120.7L349.7 119.3L351.1 117.8L352.5 116.3L354.0 114.8L355.4 113.3L356.8 111.7L358.2 110.1L359.7 108.5L361.1 106.9L362.5 105.2L364.0 103.5L365.4 101.8L366.8 100.1L368.2 98.4L369.7 96.7L371.1 95.0" fill="none" stroke="#2c3e7a" stroke-width="3.2" stroke-linejoin="round"/><path d="M199.9 95.0L199.9 51.3" fill="none" stroke="#c0392b" stroke-width="1.8" stroke-linejoin="round"/><path d="M142.8 156.2L371.1 156.2" fill="none" stroke="#1a6b4a" stroke-width="2" stroke-linejoin="round"/><path d="M142.8 162.7L142.8 149.6" fill="none" stroke="#1a6b4a" stroke-width="2" stroke-linejoin="round"/><path d="M371.1 162.7L371.1 149.6" fill="none" stroke="#1a6b4a" stroke-width="2" stroke-linejoin="round"/><path d="M139.8 138.7L145.8 138.7" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M139.8 51.3L145.8 51.3" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><text x="443.0" y="109.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="149.8" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="16.7" y="111.0" text-anchor="middle" font-size="13" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−π</text><text x="265.9" y="111.0" text-anchor="middle" font-size="13" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">π</text><text x="380.1" y="111.0" text-anchor="middle" font-size="13" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">2π</text><text x="203.9" y="89.2" text-anchor="start" font-size="11" fill="#c0392b" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">振幅 1</text><text x="256.9" y="172.2" text-anchor="middle" font-size="13" fill="#1a6b4a" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">一個週期 2π</text><text x="135.8" y="142.7" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="135.8" y="55.3" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">深色那一段是一個週期，往左右一直重複。</figcaption></figure></div>
:::

$y=\sin x$ 最高 $1$、最低 $-1$。離中線最遠的距離叫**振幅**（amplitude），這裡是 $1$。

| 函數 | 定義域 | 值域 | 週期 |
|---|---|---|---|
| $\sin x$ | $\mathbb R$ | $[-1,1]$ | $2\pi$ |
| $\cos x$ | $\mathbb R$ | $[-1,1]$ | $2\pi$ |
| $\tan x$ | $x\ne\frac\pi2+n\pi$ | $\mathbb R$ | $\pi$ |
| $\cot x$ | $x\ne n\pi$ | $\mathbb R$ | $\pi$ |
| $\sec x$ | $x\ne\frac\pi2+n\pi$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ |
| $\csc x$ | $x\ne n\pi$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ |

表中 $n$ 是任何整數。這張表不用硬背：

- 定義域：$\tan$ 和 $\sec$ 的分母是 $\cos x$，$\cos x=0$ 發生在 $\frac\pi2+n\pi$。$\cot$ 和 $\csc$ 的分母是 $\sin x$，$\sin x=0$ 發生在 $n\pi$。
- 值域：$\sec x=\frac1{\cos x}$，而 $|\cos x|\le1$，倒數的大小就至少是 $1$。
- $\tan$ 的週期是 $\pi$：轉半圈後 $x$、$y$ 都變號，$\frac yx$ 不變。

:::html
<div style="display:flex;flex-wrap:wrap;gap:.8rem;margin:.9rem 0"><figure style="margin:0;flex:1 1 190px;max-width:190px"><svg viewBox="0 0 230 190" role="img" aria-label="tan x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 95.0L212.4 95.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 95.0L211.0 98.5L211.0 91.5Z" fill="#55504a"/><path d="M67.9 178.0L67.9 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M67.9 12.0L71.4 19.0L64.4 19.0Z" fill="#55504a"/><path d="M21.7 178.0L21.7 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M114.1 178.0L114.1 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M206.6 178.0L206.6 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M12.1 33.5L12.1 33.3L12.2 33.1L12.2 33.0L12.2 32.8L12.2 32.6L12.3 32.5L12.3 32.3L12.3 32.1L12.3 32.0L12.4 31.8L12.4 31.6L12.4 31.4L12.4 31.3L12.4 31.1L12.5 30.9L12.5 30.7L12.5 30.6L12.5 30.4L12.6 30.2L12.6 30.0L12.6 29.9L12.6 29.7L12.7 29.5L12.7 29.3L12.7 29.1L12.7 28.9L12.8 28.7L12.8 28.6L12.8 28.4L12.8 28.2L12.9 28.0L12.9 27.8L12.9 27.6L12.9 27.4L12.9 27.2L13.0 27.0L13.0 26.8L13.0 26.6L13.0 26.4L13.1 26.2L13.1 26.0L13.1 25.8L13.1 25.6L13.2 25.4L13.2 25.2L13.2 25.0L13.2 24.8L13.3 24.6L13.3 24.4L13.3 24.2L13.3 24.0L13.3 23.8L13.4 23.6L13.4 23.3L13.4 23.1L13.4 22.9L13.5 22.7L13.5 22.5L13.5 22.2L13.5 22.0L13.6 21.8L13.6 21.6L13.6 21.3L13.6 21.1L13.7 20.9L13.7 20.7L13.7 20.4L13.7 20.2L13.7 20.0L13.8 19.7L13.8 19.5L13.8 19.3L13.8 19.0L13.9 18.8L13.9 18.5L13.9 18.3L13.9 18.0L14.0 17.8L14.0 17.5L14.0 17.3L14.0 17.0L14.1 16.8L14.1 16.5L14.1 16.3L14.1 16.0L14.2 15.8L14.2 15.5L14.2 15.2L14.2 15.0L14.2 14.7L14.3 14.5L14.3 14.2L14.3 13.9L14.3 13.6L14.4 13.4L14.4 13.1L14.4 12.8L14.4 12.5L14.5 12.3" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M29.0 177.3L29.2 174.7L29.4 172.2L29.6 169.9L29.9 167.7L30.1 165.6L30.3 163.6L30.6 161.7L30.8 159.9L31.0 158.2L31.3 156.5L31.5 155.0L31.7 153.5L31.9 152.1L32.2 150.7L32.4 149.4L32.6 148.2L32.9 146.9L33.1 145.8L33.3 144.7L33.6 143.6L33.8 142.6L34.0 141.6L34.3 140.6L34.5 139.7L34.7 138.8L34.9 137.9L35.2 137.1L35.4 136.2L35.6 135.4L35.9 134.7L36.1 133.9L36.3 133.2L36.6 132.5L36.8 131.8L37.0 131.2L37.3 130.5L37.5 129.9L37.7 129.3L37.9 128.7L38.2 128.1L38.4 127.5L38.6 127.0L38.9 126.4L39.1 125.9L39.3 125.4L39.6 124.9L39.8 124.4L40.0 123.9L40.2 123.4L40.5 123.0L40.7 122.5L40.9 122.1L41.2 121.6L41.4 121.2L41.6 120.8L41.9 120.4L42.1 120.0L42.3 119.6L42.6 119.2L42.8 118.8L43.0 118.4L43.2 118.1L43.5 117.7L43.7 117.4L43.9 117.0L44.2 116.7L44.4 116.3L44.6 116.0L44.9 115.7L45.1 115.3L45.3 115.0L45.6 114.7L45.8 114.4L46.0 114.1L46.2 113.8L46.5 113.5L46.7 113.2L46.9 112.9L47.2 112.7L47.4 112.4L47.6 112.1L47.9 111.8L48.1 111.6L48.3 111.3L48.5 111.0L48.8 110.8L49.0 110.5L49.2 110.3L49.5 110.0L49.7 109.8L49.9 109.5L50.2 109.3L50.4 109.1L50.6 108.8L50.9 108.6L51.1 108.4L51.3 108.1L51.5 107.9L51.8 107.7L52.0 107.5L52.2 107.2L52.5 107.0L52.7 106.8L52.9 106.6L53.2 106.4L53.4 106.2L53.6 106.0L53.9 105.7L54.1 105.5L54.3 105.3L54.5 105.1L54.8 104.9L55.0 104.7L55.2 104.5L55.5 104.3L55.7 104.1L55.9 104.0L56.2 103.8L56.4 103.6L56.6 103.4L56.8 103.2L57.1 103.0L57.3 102.8L57.5 102.6L57.8 102.4L58.0 102.3L58.2 102.1L58.5 101.9L58.7 101.7L58.9 101.5L59.2 101.4L59.4 101.2L59.6 101.0L59.8 100.8L60.1 100.7L60.3 100.5L60.5 100.3L60.8 100.1L61.0 100.0L61.2 99.8L61.5 99.6L61.7 99.5L61.9 99.3L62.2 99.1L62.4 98.9L62.6 98.8L62.8 98.6L63.1 98.4L63.3 98.3L63.5 98.1L63.8 97.9L64.0 97.8L64.2 97.6L64.5 97.4L64.7 97.3L64.9 97.1L65.1 97.0L65.4 96.8L65.6 96.6L65.8 96.5L66.1 96.3L66.3 96.1L66.5 96.0L66.8 95.8L67.0 95.7L67.2 95.5L67.5 95.3L67.7 95.2L67.9 95.0L68.1 94.8L68.4 94.7L68.6 94.5L68.8 94.3L69.1 94.2L69.3 94.0L69.5 93.9L69.8 93.7L70.0 93.5L70.2 93.4L70.5 93.2L70.7 93.0L70.9 92.9L71.1 92.7L71.4 92.6L71.6 92.4L71.8 92.2L72.1 92.1L72.3 91.9L72.5 91.7L72.8 91.6L73.0 91.4L73.2 91.2L73.4 91.1L73.7 90.9L73.9 90.7L74.1 90.5L74.4 90.4L74.6 90.2L74.8 90.0L75.1 89.9L75.3 89.7L75.5 89.5L75.8 89.3L76.0 89.2L76.2 89.0L76.4 88.8L76.7 88.6L76.9 88.5L77.1 88.3L77.4 88.1L77.6 87.9L77.8 87.7L78.1 87.6L78.3 87.4L78.5 87.2L78.7 87.0L79.0 86.8L79.2 86.6L79.4 86.4L79.7 86.2L79.9 86.0L80.1 85.9L80.4 85.7L80.6 85.5L80.8 85.3L81.1 85.1L81.3 84.9L81.5 84.7L81.7 84.5L82.0 84.3L82.2 84.0L82.4 83.8L82.7 83.6L82.9 83.4L83.1 83.2L83.4 83.0L83.6 82.8L83.8 82.5L84.1 82.3L84.3 82.1L84.5 81.9L84.7 81.6L85.0 81.4L85.2 81.2L85.4 80.9L85.7 80.7L85.9 80.5L86.1 80.2L86.4 80.0L86.6 79.7L86.8 79.5L87.0 79.2L87.3 79.0L87.5 78.7L87.7 78.4L88.0 78.2L88.2 77.9L88.4 77.6L88.7 77.3L88.9 77.1L89.1 76.8L89.4 76.5L89.6 76.2L89.8 75.9L90.0 75.6L90.3 75.3L90.5 75.0L90.7 74.7L91.0 74.3L91.2 74.0L91.4 73.7L91.7 73.3L91.9 73.0L92.1 72.6L92.4 72.3L92.6 71.9L92.8 71.6L93.0 71.2L93.3 70.8L93.5 70.4L93.7 70.0L94.0 69.6L94.2 69.2L94.4 68.8L94.7 68.4L94.9 67.9L95.1 67.5L95.3 67.0L95.6 66.6L95.8 66.1L96.0 65.6L96.3 65.1L96.5 64.6L96.7 64.1L97.0 63.6L97.2 63.0L97.4 62.5L97.7 61.9L97.9 61.3L98.1 60.7L98.3 60.1L98.6 59.5L98.8 58.8L99.0 58.2L99.3 57.5L99.5 56.8L99.7 56.1L100.0 55.3L100.2 54.6L100.4 53.8L100.7 52.9L100.9 52.1L101.1 51.2L101.3 50.3L101.6 49.4L101.8 48.4L102.0 47.4L102.3 46.4L102.5 45.3L102.7 44.2L103.0 43.1L103.2 41.8L103.4 40.6L103.6 39.3L103.9 37.9L104.1 36.5L104.3 35.0L104.6 33.5L104.8 31.8L105.0 30.1L105.3 28.3L105.5 26.4L105.7 24.4L106.0 22.3L106.2 20.1L106.4 17.8L106.6 15.3L106.9 12.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M121.4 177.3L121.6 174.7L121.9 172.2L122.1 169.9L122.3 167.7L122.6 165.6L122.8 163.6L123.0 161.7L123.2 159.9L123.5 158.2L123.7 156.5L123.9 155.0L124.2 153.5L124.4 152.1L124.6 150.7L124.9 149.4L125.1 148.2L125.3 146.9L125.6 145.8L125.8 144.7L126.0 143.6L126.2 142.6L126.5 141.6L126.7 140.6L126.9 139.7L127.2 138.8L127.4 137.9L127.6 137.1L127.9 136.2L128.1 135.4L128.3 134.7L128.6 133.9L128.8 133.2L129.0 132.5L129.2 131.8L129.5 131.2L129.7 130.5L129.9 129.9L130.2 129.3L130.4 128.7L130.6 128.1L130.9 127.5L131.1 127.0L131.3 126.4L131.5 125.9L131.8 125.4L132.0 124.9L132.2 124.4L132.5 123.9L132.7 123.4L132.9 123.0L133.2 122.5L133.4 122.1L133.6 121.6L133.9 121.2L134.1 120.8L134.3 120.4L134.5 120.0L134.8 119.6L135.0 119.2L135.2 118.8L135.5 118.4L135.7 118.1L135.9 117.7L136.2 117.4L136.4 117.0L136.6 116.7L136.9 116.3L137.1 116.0L137.3 115.7L137.5 115.3L137.8 115.0L138.0 114.7L138.2 114.4L138.5 114.1L138.7 113.8L138.9 113.5L139.2 113.2L139.4 112.9L139.6 112.7L139.8 112.4L140.1 112.1L140.3 111.8L140.5 111.6L140.8 111.3L141.0 111.0L141.2 110.8L141.5 110.5L141.7 110.3L141.9 110.0L142.2 109.8L142.4 109.5L142.6 109.3L142.8 109.1L143.1 108.8L143.3 108.6L143.5 108.4L143.8 108.1L144.0 107.9L144.2 107.7L144.5 107.5L144.7 107.2L144.9 107.0L145.2 106.8L145.4 106.6L145.6 106.4L145.8 106.2L146.1 106.0L146.3 105.7L146.5 105.5L146.8 105.3L147.0 105.1L147.2 104.9L147.5 104.7L147.7 104.5L147.9 104.3L148.1 104.1L148.4 104.0L148.6 103.8L148.8 103.6L149.1 103.4L149.3 103.2L149.5 103.0L149.8 102.8L150.0 102.6L150.2 102.4L150.5 102.3L150.7 102.1L150.9 101.9L151.1 101.7L151.4 101.5L151.6 101.4L151.8 101.2L152.1 101.0L152.3 100.8L152.5 100.7L152.8 100.5L153.0 100.3L153.2 100.1L153.5 100.0L153.7 99.8L153.9 99.6L154.1 99.5L154.4 99.3L154.6 99.1L154.8 98.9L155.1 98.8L155.3 98.6L155.5 98.4L155.8 98.3L156.0 98.1L156.2 97.9L156.4 97.8L156.7 97.6L156.9 97.4L157.1 97.3L157.4 97.1L157.6 97.0L157.8 96.8L158.1 96.6L158.3 96.5L158.5 96.3L158.8 96.1L159.0 96.0L159.2 95.8L159.4 95.7L159.7 95.5L159.9 95.3L160.1 95.2L160.4 95.0L160.6 94.8L160.8 94.7L161.1 94.5L161.3 94.3L161.5 94.2L161.8 94.0L162.0 93.9L162.2 93.7L162.4 93.5L162.7 93.4L162.9 93.2L163.1 93.0L163.4 92.9L163.6 92.7L163.8 92.6L164.1 92.4L164.3 92.2L164.5 92.1L164.7 91.9L165.0 91.7L165.2 91.6L165.4 91.4L165.7 91.2L165.9 91.1L166.1 90.9L166.4 90.7L166.6 90.5L166.8 90.4L167.1 90.2L167.3 90.0L167.5 89.9L167.7 89.7L168.0 89.5L168.2 89.3L168.4 89.2L168.7 89.0L168.9 88.8L169.1 88.6L169.4 88.5L169.6 88.3L169.8 88.1L170.0 87.9L170.3 87.7L170.5 87.6L170.7 87.4L171.0 87.2L171.2 87.0L171.4 86.8L171.7 86.6L171.9 86.4L172.1 86.2L172.4 86.0L172.6 85.9L172.8 85.7L173.0 85.5L173.3 85.3L173.5 85.1L173.7 84.9L174.0 84.7L174.2 84.5L174.4 84.3L174.7 84.0L174.9 83.8L175.1 83.6L175.4 83.4L175.6 83.2L175.8 83.0L176.0 82.8L176.3 82.5L176.5 82.3L176.7 82.1L177.0 81.9L177.2 81.6L177.4 81.4L177.7 81.2L177.9 80.9L178.1 80.7L178.3 80.5L178.6 80.2L178.8 80.0L179.0 79.7L179.3 79.5L179.5 79.2L179.7 79.0L180.0 78.7L180.2 78.4L180.4 78.2L180.7 77.9L180.9 77.6L181.1 77.3L181.3 77.1L181.6 76.8L181.8 76.5L182.0 76.2L182.3 75.9L182.5 75.6L182.7 75.3L183.0 75.0L183.2 74.7L183.4 74.3L183.7 74.0L183.9 73.7L184.1 73.3L184.3 73.0L184.6 72.6L184.8 72.3L185.0 71.9L185.3 71.6L185.5 71.2L185.7 70.8L186.0 70.4L186.2 70.0L186.4 69.6L186.6 69.2L186.9 68.8L187.1 68.4L187.3 67.9L187.6 67.5L187.8 67.0L188.0 66.6L188.3 66.1L188.5 65.6L188.7 65.1L189.0 64.6L189.2 64.1L189.4 63.6L189.6 63.0L189.9 62.5L190.1 61.9L190.3 61.3L190.6 60.7L190.8 60.1L191.0 59.5L191.3 58.8L191.5 58.2L191.7 57.5L192.0 56.8L192.2 56.1L192.4 55.3L192.6 54.6L192.9 53.8L193.1 52.9L193.3 52.1L193.6 51.2L193.8 50.3L194.0 49.4L194.3 48.4L194.5 47.4L194.7 46.4L194.9 45.3L195.2 44.2L195.4 43.1L195.6 41.8L195.9 40.6L196.1 39.3L196.3 37.9L196.6 36.5L196.8 35.0L197.0 33.5L197.3 31.8L197.5 30.1L197.7 28.3L197.9 26.4L198.2 24.4L198.4 22.3L198.6 20.1L198.9 17.8L199.1 15.3L199.3 12.7" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M213.8 178.0L213.8 177.6L213.9 177.3L213.9 177.0L213.9 176.7L213.9 176.3L214.0 176.0L214.0 175.7L214.0 175.4L214.1 175.1L214.1 174.8L214.1 174.4L214.1 174.1L214.2 173.8L214.2 173.5L214.2 173.2L214.3 172.9L214.3 172.6L214.3 172.3L214.3 172.0L214.4 171.8L214.4 171.5L214.4 171.2L214.4 170.9L214.5 170.6L214.5 170.3L214.5 170.1L214.6 169.8L214.6 169.5L214.6 169.2L214.6 169.0L214.7 168.7L214.7 168.4L214.7 168.2L214.8 167.9L214.8 167.6L214.8 167.4L214.8 167.1L214.9 166.9L214.9 166.6L214.9 166.3L214.9 166.1L215.0 165.8L215.0 165.6L215.0 165.4L215.1 165.1L215.1 164.9L215.1 164.6L215.1 164.4L215.2 164.1L215.2 163.9L215.2 163.7L215.3 163.4L215.3 163.2L215.3 163.0L215.3 162.7L215.4 162.5L215.4 162.3L215.4 162.1L215.5 161.8L215.5 161.6L215.5 161.4L215.5 161.2L215.6 160.9L215.6 160.7L215.6 160.5L215.6 160.3L215.7 160.1L215.7 159.9L215.7 159.7L215.8 159.4L215.8 159.2L215.8 159.0L215.8 158.8L215.9 158.6L215.9 158.4L215.9 158.2L216.0 158.0L216.0 157.8L216.0 157.6L216.0 157.4L216.1 157.2L216.1 157.0L216.1 156.8L216.2 156.6L216.2 156.4L216.2 156.2L216.2 156.1L216.3 155.9L216.3 155.7L216.3 155.5L216.3 155.3L216.4 155.1L216.4 154.9L216.4 154.7L216.5 154.6L216.5 154.4L216.5 154.2L216.5 154.0L216.6 153.8L216.6 153.7L216.6 153.5L216.7 153.3L216.7 153.1L216.7 153.0L216.7 152.8L216.8 152.6L216.8 152.5L216.8 152.3L216.8 152.1L216.9 151.9L216.9 151.8L216.9 151.6L217.0 151.4L217.0 151.3L217.0 151.1L217.0 151.0L217.1 150.8L217.1 150.6L217.1 150.5L217.2 150.3L217.2 150.1L217.2 150.0L217.2 149.8L217.3 149.7L217.3 149.5L217.3 149.4L217.4 149.2L217.4 149.1L217.4 148.9L217.4 148.7L217.5 148.6L217.5 148.4L217.5 148.3L217.5 148.1L217.6 148.0L217.6 147.9L217.6 147.7L217.7 147.6L217.7 147.4L217.7 147.3L217.7 147.1L217.8 147.0L217.8 146.8L217.8 146.7L217.9 146.6L217.9 146.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M64.9 115.8L70.9 115.8" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M64.9 74.2L70.9 74.2" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><text x="213.0" y="109.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="74.9" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="60.9" y="119.8" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="60.9" y="78.2" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="169.4" y="111.0" text-anchor="middle" font-size="13" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">π</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=\tan x$</figcaption></figure><figure style="margin:0;flex:1 1 190px;max-width:190px"><svg viewBox="0 0 230 190" role="img" aria-label="sec x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 95.0L212.4 95.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 95.0L211.0 98.5L211.0 91.5Z" fill="#55504a"/><path d="M67.9 178.0L67.9 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M67.9 12.0L71.4 19.0L64.4 19.0Z" fill="#55504a"/><path d="M21.7 178.0L21.7 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M114.1 178.0L114.1 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M206.6 178.0L206.6 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M12.1 159.9L12.1 160.1L12.2 160.3L12.2 160.4L12.2 160.6L12.2 160.7L12.3 160.9L12.3 161.0L12.3 161.2L12.3 161.4L12.4 161.5L12.4 161.7L12.4 161.9L12.4 162.0L12.4 162.2L12.5 162.4L12.5 162.5L12.5 162.7L12.5 162.9L12.6 163.0L12.6 163.2L12.6 163.4L12.6 163.5L12.7 163.7L12.7 163.9L12.7 164.1L12.7 164.2L12.8 164.4L12.8 164.6L12.8 164.8L12.8 165.0L12.9 165.1L12.9 165.3L12.9 165.5L12.9 165.7L12.9 165.9L13.0 166.1L13.0 166.3L13.0 166.4L13.0 166.6L13.1 166.8L13.1 167.0L13.1 167.2L13.1 167.4L13.2 167.6L13.2 167.8L13.2 168.0L13.2 168.2L13.3 168.4L13.3 168.6L13.3 168.8L13.3 169.0L13.3 169.2L13.4 169.4L13.4 169.6L13.4 169.8L13.4 170.0L13.5 170.2L13.5 170.4L13.5 170.7L13.5 170.9L13.6 171.1L13.6 171.3L13.6 171.5L13.6 171.7L13.7 172.0L13.7 172.2L13.7 172.4L13.7 172.6L13.7 172.9L13.8 173.1L13.8 173.3L13.8 173.5L13.8 173.8L13.9 174.0L13.9 174.2L13.9 174.5L13.9 174.7L14.0 174.9L14.0 175.2L14.0 175.4L14.0 175.7L14.1 175.9L14.1 176.2L14.1 176.4L14.1 176.7L14.2 176.9L14.2 177.2L14.2 177.4L14.2 177.7L14.2 177.9" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M29.2 12.6L29.4 15.0L29.6 17.3L29.9 19.4L30.1 21.5L30.3 23.4L30.6 25.2L30.8 26.9L31.0 28.5L31.3 30.1L31.5 31.5L31.7 32.9L31.9 34.3L32.2 35.5L32.4 36.8L32.6 37.9L32.9 39.1L33.1 40.1L33.3 41.2L33.6 42.2L33.8 43.1L34.0 44.0L34.3 44.9L34.5 45.7L34.7 46.6L34.9 47.3L35.2 48.1L35.4 48.8L35.6 49.5L35.9 50.2L36.1 50.9L36.3 51.5L36.6 52.1L36.8 52.7L37.0 53.3L37.3 53.9L37.5 54.4L37.7 54.9L37.9 55.5L38.2 55.9L38.4 56.4L38.6 56.9L38.9 57.3L39.1 57.8L39.3 58.2L39.6 58.6L39.8 59.0L40.0 59.4L40.2 59.8L40.5 60.2L40.7 60.5L40.9 60.9L41.2 61.2L41.4 61.6L41.6 61.9L41.9 62.2L42.1 62.5L42.3 62.8L42.6 63.1L42.8 63.4L43.0 63.7L43.2 64.0L43.5 64.2L43.7 64.5L43.9 64.8L44.2 65.0L44.4 65.2L44.6 65.5L44.9 65.7L45.1 65.9L45.3 66.2L45.6 66.4L45.8 66.6L46.0 66.8L46.2 67.0L46.5 67.2L46.7 67.4L46.9 67.6L47.2 67.8L47.4 67.9L47.6 68.1L47.9 68.3L48.1 68.4L48.3 68.6L48.5 68.8L48.8 68.9L49.0 69.1L49.2 69.2L49.5 69.4L49.7 69.5L49.9 69.7L50.2 69.8L50.4 69.9L50.6 70.1L50.9 70.2L51.1 70.3L51.3 70.4L51.5 70.6L51.8 70.7L52.0 70.8L52.2 70.9L52.5 71.0L52.7 71.1L52.9 71.2L53.2 71.3L53.4 71.4L53.6 71.5L53.9 71.6L54.1 71.7L54.3 71.8L54.5 71.9L54.8 72.0L55.0 72.1L55.2 72.2L55.5 72.2L55.7 72.3L55.9 72.4L56.2 72.5L56.4 72.5L56.6 72.6L56.8 72.7L57.1 72.8L57.3 72.8L57.5 72.9L57.8 73.0L58.0 73.0L58.2 73.1L58.5 73.1L58.7 73.2L58.9 73.2L59.2 73.3L59.4 73.3L59.6 73.4L59.8 73.4L60.1 73.5L60.3 73.5L60.5 73.6L60.8 73.6L61.0 73.7L61.2 73.7L61.5 73.7L61.7 73.8L61.9 73.8L62.2 73.8L62.4 73.9L62.6 73.9L62.8 73.9L63.1 74.0L63.3 74.0L63.5 74.0L63.8 74.0L64.0 74.1L64.2 74.1L64.5 74.1L64.7 74.1L64.9 74.1L65.1 74.2L65.4 74.2L65.6 74.2L65.8 74.2L66.1 74.2L66.3 74.2L66.5 74.2L66.8 74.2L67.0 74.2L67.2 74.2L67.5 74.2L67.7 74.2L67.9 74.2L68.1 74.2L68.4 74.2L68.6 74.2L68.8 74.2L69.1 74.2L69.3 74.2L69.5 74.2L69.8 74.2L70.0 74.2L70.2 74.2L70.5 74.2L70.7 74.2L70.9 74.1L71.1 74.1L71.4 74.1L71.6 74.1L71.8 74.1L72.1 74.0L72.3 74.0L72.5 74.0L72.8 74.0L73.0 73.9L73.2 73.9L73.4 73.9L73.7 73.8L73.9 73.8L74.1 73.8L74.4 73.7L74.6 73.7L74.8 73.7L75.1 73.6L75.3 73.6L75.5 73.5L75.8 73.5L76.0 73.4L76.2 73.4L76.4 73.3L76.7 73.3L76.9 73.2L77.1 73.2L77.4 73.1L77.6 73.1L77.8 73.0L78.1 73.0L78.3 72.9L78.5 72.8L78.7 72.8L79.0 72.7L79.2 72.6L79.4 72.5L79.7 72.5L79.9 72.4L80.1 72.3L80.4 72.2L80.6 72.2L80.8 72.1L81.1 72.0L81.3 71.9L81.5 71.8L81.7 71.7L82.0 71.6L82.2 71.5L82.4 71.4L82.7 71.3L82.9 71.2L83.1 71.1L83.4 71.0L83.6 70.9L83.8 70.8L84.1 70.7L84.3 70.6L84.5 70.4L84.7 70.3L85.0 70.2L85.2 70.1L85.4 69.9L85.7 69.8L85.9 69.7L86.1 69.5L86.4 69.4L86.6 69.2L86.8 69.1L87.0 68.9L87.3 68.8L87.5 68.6L87.7 68.4L88.0 68.3L88.2 68.1L88.4 67.9L88.7 67.8L88.9 67.6L89.1 67.4L89.4 67.2L89.6 67.0L89.8 66.8L90.0 66.6L90.3 66.4L90.5 66.2L90.7 65.9L91.0 65.7L91.2 65.5L91.4 65.2L91.7 65.0L91.9 64.8L92.1 64.5L92.4 64.2L92.6 64.0L92.8 63.7L93.0 63.4L93.3 63.1L93.5 62.8L93.7 62.5L94.0 62.2L94.2 61.9L94.4 61.6L94.7 61.2L94.9 60.9L95.1 60.5L95.3 60.2L95.6 59.8L95.8 59.4L96.0 59.0L96.3 58.6L96.5 58.2L96.7 57.8L97.0 57.3L97.2 56.9L97.4 56.4L97.7 55.9L97.9 55.5L98.1 54.9L98.3 54.4L98.6 53.9L98.8 53.3L99.0 52.7L99.3 52.1L99.5 51.5L99.7 50.9L100.0 50.2L100.2 49.5L100.4 48.8L100.7 48.1L100.9 47.3L101.1 46.6L101.3 45.7L101.6 44.9L101.8 44.0L102.0 43.1L102.3 42.2L102.5 41.2L102.7 40.1L103.0 39.1L103.2 37.9L103.4 36.8L103.6 35.5L103.9 34.3L104.1 32.9L104.3 31.5L104.6 30.1L104.8 28.5L105.0 26.9L105.3 25.2L105.5 23.4L105.7 21.5L106.0 19.4L106.2 17.3L106.4 15.0L106.6 12.6" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M121.6 177.4L121.9 175.0L122.1 172.7L122.3 170.6L122.6 168.5L122.8 166.6L123.0 164.8L123.2 163.1L123.5 161.5L123.7 159.9L123.9 158.5L124.2 157.1L124.4 155.7L124.6 154.5L124.9 153.2L125.1 152.1L125.3 150.9L125.6 149.9L125.8 148.8L126.0 147.8L126.2 146.9L126.5 146.0L126.7 145.1L126.9 144.3L127.2 143.4L127.4 142.7L127.6 141.9L127.9 141.2L128.1 140.5L128.3 139.8L128.6 139.1L128.8 138.5L129.0 137.9L129.2 137.3L129.5 136.7L129.7 136.1L129.9 135.6L130.2 135.1L130.4 134.5L130.6 134.1L130.9 133.6L131.1 133.1L131.3 132.7L131.5 132.2L131.8 131.8L132.0 131.4L132.2 131.0L132.5 130.6L132.7 130.2L132.9 129.8L133.2 129.5L133.4 129.1L133.6 128.8L133.9 128.4L134.1 128.1L134.3 127.8L134.5 127.5L134.8 127.2L135.0 126.9L135.2 126.6L135.5 126.3L135.7 126.0L135.9 125.8L136.2 125.5L136.4 125.2L136.6 125.0L136.9 124.8L137.1 124.5L137.3 124.3L137.5 124.1L137.8 123.8L138.0 123.6L138.2 123.4L138.5 123.2L138.7 123.0L138.9 122.8L139.2 122.6L139.4 122.4L139.6 122.2L139.8 122.1L140.1 121.9L140.3 121.7L140.5 121.6L140.8 121.4L141.0 121.2L141.2 121.1L141.5 120.9L141.7 120.8L141.9 120.6L142.2 120.5L142.4 120.3L142.6 120.2L142.8 120.1L143.1 119.9L143.3 119.8L143.5 119.7L143.8 119.6L144.0 119.4L144.2 119.3L144.5 119.2L144.7 119.1L144.9 119.0L145.2 118.9L145.4 118.8L145.6 118.7L145.8 118.6L146.1 118.5L146.3 118.4L146.5 118.3L146.8 118.2L147.0 118.1L147.2 118.0L147.5 117.9L147.7 117.8L147.9 117.8L148.1 117.7L148.4 117.6L148.6 117.5L148.8 117.5L149.1 117.4L149.3 117.3L149.5 117.2L149.8 117.2L150.0 117.1L150.2 117.0L150.5 117.0L150.7 116.9L150.9 116.9L151.1 116.8L151.4 116.8L151.6 116.7L151.8 116.7L152.1 116.6L152.3 116.6L152.5 116.5L152.8 116.5L153.0 116.4L153.2 116.4L153.5 116.3L153.7 116.3L153.9 116.3L154.1 116.2L154.4 116.2L154.6 116.2L154.8 116.1L155.1 116.1L155.3 116.1L155.5 116.0L155.8 116.0L156.0 116.0L156.2 116.0L156.4 115.9L156.7 115.9L156.9 115.9L157.1 115.9L157.4 115.9L157.6 115.8L157.8 115.8L158.1 115.8L158.3 115.8L158.5 115.8L158.8 115.8L159.0 115.8L159.2 115.8L159.4 115.8L159.7 115.8L159.9 115.8L160.1 115.8L160.4 115.8L160.6 115.8L160.8 115.8L161.1 115.8L161.3 115.8L161.5 115.8L161.8 115.8L162.0 115.8L162.2 115.8L162.4 115.8L162.7 115.8L162.9 115.8L163.1 115.8L163.4 115.9L163.6 115.9L163.8 115.9L164.1 115.9L164.3 115.9L164.5 116.0L164.7 116.0L165.0 116.0L165.2 116.0L165.4 116.1L165.7 116.1L165.9 116.1L166.1 116.2L166.4 116.2L166.6 116.2L166.8 116.3L167.1 116.3L167.3 116.3L167.5 116.4L167.7 116.4L168.0 116.5L168.2 116.5L168.4 116.6L168.7 116.6L168.9 116.7L169.1 116.7L169.4 116.8L169.6 116.8L169.8 116.9L170.0 116.9L170.3 117.0L170.5 117.0L170.7 117.1L171.0 117.2L171.2 117.2L171.4 117.3L171.7 117.4L171.9 117.5L172.1 117.5L172.4 117.6L172.6 117.7L172.8 117.8L173.0 117.8L173.3 117.9L173.5 118.0L173.7 118.1L174.0 118.2L174.2 118.3L174.4 118.4L174.7 118.5L174.9 118.6L175.1 118.7L175.4 118.8L175.6 118.9L175.8 119.0L176.0 119.1L176.3 119.2L176.5 119.3L176.7 119.4L177.0 119.6L177.2 119.7L177.4 119.8L177.7 119.9L177.9 120.1L178.1 120.2L178.3 120.3L178.6 120.5L178.8 120.6L179.0 120.8L179.3 120.9L179.5 121.1L179.7 121.2L180.0 121.4L180.2 121.6L180.4 121.7L180.7 121.9L180.9 122.1L181.1 122.2L181.3 122.4L181.6 122.6L181.8 122.8L182.0 123.0L182.3 123.2L182.5 123.4L182.7 123.6L183.0 123.8L183.2 124.1L183.4 124.3L183.7 124.5L183.9 124.8L184.1 125.0L184.3 125.2L184.6 125.5L184.8 125.8L185.0 126.0L185.3 126.3L185.5 126.6L185.7 126.9L186.0 127.2L186.2 127.5L186.4 127.8L186.6 128.1L186.9 128.4L187.1 128.8L187.3 129.1L187.6 129.5L187.8 129.8L188.0 130.2L188.3 130.6L188.5 131.0L188.7 131.4L189.0 131.8L189.2 132.2L189.4 132.7L189.6 133.1L189.9 133.6L190.1 134.1L190.3 134.5L190.6 135.1L190.8 135.6L191.0 136.1L191.3 136.7L191.5 137.3L191.7 137.9L192.0 138.5L192.2 139.1L192.4 139.8L192.6 140.5L192.9 141.2L193.1 141.9L193.3 142.7L193.6 143.4L193.8 144.3L194.0 145.1L194.3 146.0L194.5 146.9L194.7 147.8L194.9 148.8L195.2 149.9L195.4 150.9L195.6 152.1L195.9 153.2L196.1 154.5L196.3 155.7L196.6 157.1L196.8 158.5L197.0 159.9L197.3 161.5L197.5 163.1L197.7 164.8L197.9 166.6L198.2 168.5L198.4 170.6L198.6 172.7L198.9 175.0L199.1 177.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M214.1 12.3L214.1 12.6L214.1 12.9L214.1 13.2L214.2 13.5L214.2 13.8L214.2 14.1L214.3 14.4L214.3 14.6L214.3 14.9L214.3 15.2L214.4 15.5L214.4 15.8L214.4 16.0L214.4 16.3L214.5 16.6L214.5 16.9L214.5 17.1L214.6 17.4L214.6 17.7L214.6 17.9L214.6 18.2L214.7 18.4L214.7 18.7L214.7 19.0L214.8 19.2L214.8 19.5L214.8 19.7L214.8 20.0L214.9 20.2L214.9 20.5L214.9 20.7L214.9 20.9L215.0 21.2L215.0 21.4L215.0 21.7L215.1 21.9L215.1 22.1L215.1 22.4L215.1 22.6L215.2 22.8L215.2 23.0L215.2 23.3L215.3 23.5L215.3 23.7L215.3 23.9L215.3 24.2L215.4 24.4L215.4 24.6L215.4 24.8L215.5 25.0L215.5 25.2L215.5 25.4L215.5 25.7L215.6 25.9L215.6 26.1L215.6 26.3L215.6 26.5L215.7 26.7L215.7 26.9L215.7 27.1L215.8 27.3L215.8 27.5L215.8 27.7L215.8 27.9L215.9 28.1L215.9 28.3L215.9 28.5L216.0 28.7L216.0 28.9L216.0 29.0L216.0 29.2L216.1 29.4L216.1 29.6L216.1 29.8L216.2 30.0L216.2 30.2L216.2 30.3L216.2 30.5L216.3 30.7L216.3 30.9L216.3 31.1L216.3 31.2L216.4 31.4L216.4 31.6L216.4 31.8L216.5 31.9L216.5 32.1L216.5 32.3L216.5 32.4L216.6 32.6L216.6 32.8L216.6 32.9L216.7 33.1L216.7 33.3L216.7 33.4L216.7 33.6L216.8 33.8L216.8 33.9L216.8 34.1L216.8 34.2L216.9 34.4L216.9 34.6L216.9 34.7L217.0 34.9L217.0 35.0L217.0 35.2L217.0 35.3L217.1 35.5L217.1 35.6L217.1 35.8L217.2 35.9L217.2 36.1L217.2 36.2L217.2 36.4L217.3 36.5L217.3 36.7L217.3 36.8L217.4 37.0L217.4 37.1L217.4 37.2L217.4 37.4L217.5 37.5L217.5 37.7L217.5 37.8L217.5 37.9L217.6 38.1L217.6 38.2L217.6 38.4L217.7 38.5L217.7 38.6L217.7 38.8L217.7 38.9L217.8 39.0L217.8 39.2L217.8 39.3L217.9 39.4L217.9 39.6" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M64.9 115.8L70.9 115.8" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M64.9 74.2L70.9 74.2" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><text x="213.0" y="109.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="74.9" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="60.9" y="119.8" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="60.9" y="78.2" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="169.4" y="111.0" text-anchor="middle" font-size="13" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">π</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=\sec x$，$-1$ 到 $1$ 之間沒有圖形</figcaption></figure><figure style="margin:0;flex:1 1 190px;max-width:190px"><svg viewBox="0 0 230 190" role="img" aria-label="cot x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 95.0L212.4 95.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 95.0L211.0 98.5L211.0 91.5Z" fill="#55504a"/><path d="M67.9 178.0L67.9 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M67.9 12.0L71.4 19.0L64.4 19.0Z" fill="#55504a"/><path d="M67.9 178.0L67.9 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M160.4 178.0L160.4 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M12.1 88.0L12.3 88.1L12.4 88.2L12.5 88.3L12.7 88.4L12.8 88.5L13.0 88.7L13.1 88.8L13.2 88.9L13.4 89.0L13.5 89.1L13.6 89.2L13.8 89.3L13.9 89.4L14.1 89.5L14.2 89.6L14.3 89.7L14.5 89.8L14.6 89.9L14.8 90.0L14.9 90.1L15.0 90.2L15.2 90.3L15.3 90.4L15.5 90.5L15.6 90.6L15.7 90.7L15.9 90.8L16.0 90.9L16.2 91.1L16.3 91.2L16.4 91.3L16.6 91.4L16.7 91.5L16.9 91.6L17.0 91.7L17.1 91.8L17.3 91.9L17.4 92.0L17.5 92.1L17.7 92.2L17.8 92.3L18.0 92.4L18.1 92.5L18.2 92.6L18.4 92.7L18.5 92.8L18.7 92.9L18.8 93.0L18.9 93.1L19.1 93.2L19.2 93.3L19.4 93.4L19.5 93.5L19.6 93.5L19.8 93.6L19.9 93.7L20.1 93.8L20.2 93.9L20.3 94.0L20.5 94.1L20.6 94.2L20.7 94.3L20.9 94.4L21.0 94.5L21.2 94.6L21.3 94.7L21.4 94.8L21.6 94.9L21.7 95.0L21.9 95.1L22.0 95.2L22.1 95.3L22.3 95.4L22.4 95.5L22.6 95.6L22.7 95.7L22.8 95.8L23.0 95.9L23.1 96.0L23.3 96.1L23.4 96.2L23.5 96.3L23.7 96.4L23.8 96.5L23.9 96.6L24.1 96.7L24.2 96.8L24.4 96.9L24.5 97.0L24.6 97.1L24.8 97.2L24.9 97.3L25.1 97.4L25.2 97.5L25.3 97.6L25.5 97.7L25.6 97.8L25.8 97.9L25.9 98.0L26.0 98.1L26.2 98.2L26.3 98.3L26.5 98.4L26.6 98.5L26.7 98.6L26.9 98.7L27.0 98.8L27.2 98.9L27.3 99.0L27.4 99.1L27.6 99.2L27.7 99.3L27.8 99.4L28.0 99.5L28.1 99.6L28.3 99.7L28.4 99.8L28.5 99.9L28.7 100.0L28.8 100.1L29.0 100.2L29.1 100.3L29.2 100.4L29.4 100.5L29.5 100.7L29.7 100.8L29.8 100.9L29.9 101.0L30.1 101.1L30.2 101.2L30.4 101.3L30.5 101.4L30.6 101.5L30.8 101.6L30.9 101.7L31.0 101.8L31.2 101.9L31.3 102.1L31.5 102.2L31.6 102.3L31.7 102.4L31.9 102.5L32.0 102.6L32.2 102.7L32.3 102.8L32.4 102.9L32.6 103.1L32.7 103.2L32.9 103.3L33.0 103.4L33.1 103.5L33.3 103.6L33.4 103.7L33.6 103.9L33.7 104.0L33.8 104.1L34.0 104.2L34.1 104.3L34.3 104.4L34.4 104.6L34.5 104.7L34.7 104.8L34.8 104.9L34.9 105.0L35.1 105.2L35.2 105.3L35.4 105.4L35.5 105.5L35.6 105.6L35.8 105.8L35.9 105.9L36.1 106.0L36.2 106.2L36.3 106.3L36.5 106.4L36.6 106.5L36.8 106.7L36.9 106.8L37.0 106.9L37.2 107.1L37.3 107.2L37.5 107.3L37.6 107.4L37.7 107.6L37.9 107.7L38.0 107.9L38.1 108.0L38.3 108.1L38.4 108.3L38.6 108.4L38.7 108.5L38.8 108.7L39.0 108.8L39.1 109.0L39.3 109.1L39.4 109.3L39.5 109.4L39.7 109.5L39.8 109.7L40.0 109.8L40.1 110.0L40.2 110.1L40.4 110.3L40.5 110.4L40.7 110.6L40.8 110.7L40.9 110.9L41.1 111.1L41.2 111.2L41.3 111.4L41.5 111.5L41.6 111.7L41.8 111.9L41.9 112.0L42.0 112.2L42.2 112.4L42.3 112.5L42.5 112.7L42.6 112.9L42.7 113.0L42.9 113.2L43.0 113.4L43.2 113.6L43.3 113.7L43.4 113.9L43.6 114.1L43.7 114.3L43.9 114.5L44.0 114.6L44.1 114.8L44.3 115.0L44.4 115.2L44.6 115.4L44.7 115.6L44.8 115.8L45.0 116.0L45.1 116.2L45.2 116.4L45.4 116.6L45.5 116.8L45.7 117.0L45.8 117.2L45.9 117.4L46.1 117.6L46.2 117.9L46.4 118.1L46.5 118.3L46.6 118.5L46.8 118.7L46.9 119.0L47.1 119.2L47.2 119.4L47.3 119.7L47.5 119.9L47.6 120.1L47.8 120.4L47.9 120.6L48.0 120.9L48.2 121.1L48.3 121.4L48.4 121.7L48.6 121.9L48.7 122.2L48.9 122.4L49.0 122.7L49.1 123.0L49.3 123.3L49.4 123.6L49.6 123.8L49.7 124.1L49.8 124.4L50.0 124.7L50.1 125.0L50.3 125.3L50.4 125.6L50.5 126.0L50.7 126.3L50.8 126.6L51.0 126.9L51.1 127.3L51.2 127.6L51.4 127.9L51.5 128.3L51.6 128.6L51.8 129.0L51.9 129.4L52.1 129.7L52.2 130.1L52.3 130.5L52.5 130.9L52.6 131.3L52.8 131.7L52.9 132.1L53.0 132.5L53.2 132.9L53.3 133.4L53.5 133.8L53.6 134.2L53.7 134.7L53.9 135.2L54.0 135.6L54.2 136.1L54.3 136.6L54.4 137.1L54.6 137.6L54.7 138.1L54.9 138.6L55.0 139.2L55.1 139.7L55.3 140.3L55.4 140.9L55.5 141.4L55.7 142.0L55.8 142.6L56.0 143.3L56.1 143.9L56.2 144.5L56.4 145.2L56.5 145.9L56.7 146.6L56.8 147.3L56.9 148.0L57.1 148.8L57.2 149.6L57.4 150.3L57.5 151.1L57.6 152.0L57.8 152.8L57.9 153.7L58.1 154.6L58.2 155.5L58.3 156.5L58.5 157.4L58.6 158.4L58.7 159.5L58.9 160.5L59.0 161.6L59.2 162.7L59.3 163.9L59.4 165.1L59.6 166.3L59.7 167.6L59.9 168.9L60.0 170.3L60.1 171.7L60.3 173.2L60.4 174.7L60.6 176.3L60.7 177.9" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M75.2 12.7L75.4 15.3L75.6 17.8L75.9 20.1L76.1 22.3L76.3 24.4L76.6 26.4L76.8 28.3L77.0 30.1L77.3 31.8L77.5 33.5L77.7 35.0L77.9 36.5L78.2 37.9L78.4 39.3L78.6 40.6L78.9 41.8L79.1 43.1L79.3 44.2L79.6 45.3L79.8 46.4L80.0 47.4L80.3 48.4L80.5 49.4L80.7 50.3L80.9 51.2L81.2 52.1L81.4 52.9L81.6 53.8L81.9 54.6L82.1 55.3L82.3 56.1L82.6 56.8L82.8 57.5L83.0 58.2L83.2 58.8L83.5 59.5L83.7 60.1L83.9 60.7L84.2 61.3L84.4 61.9L84.6 62.5L84.9 63.0L85.1 63.6L85.3 64.1L85.6 64.6L85.8 65.1L86.0 65.6L86.2 66.1L86.5 66.6L86.7 67.0L86.9 67.5L87.2 67.9L87.4 68.4L87.6 68.8L87.9 69.2L88.1 69.6L88.3 70.0L88.6 70.4L88.8 70.8L89.0 71.2L89.2 71.6L89.5 71.9L89.7 72.3L89.9 72.6L90.2 73.0L90.4 73.3L90.6 73.7L90.9 74.0L91.1 74.3L91.3 74.7L91.5 75.0L91.8 75.3L92.0 75.6L92.2 75.9L92.5 76.2L92.7 76.5L92.9 76.8L93.2 77.1L93.4 77.3L93.6 77.6L93.9 77.9L94.1 78.2L94.3 78.4L94.5 78.7L94.8 79.0L95.0 79.2L95.2 79.5L95.5 79.7L95.7 80.0L95.9 80.2L96.2 80.5L96.4 80.7L96.6 80.9L96.8 81.2L97.1 81.4L97.3 81.6L97.5 81.9L97.8 82.1L98.0 82.3L98.2 82.5L98.5 82.8L98.7 83.0L98.9 83.2L99.2 83.4L99.4 83.6L99.6 83.8L99.8 84.0L100.1 84.3L100.3 84.5L100.5 84.7L100.8 84.9L101.0 85.1L101.2 85.3L101.5 85.5L101.7 85.7L101.9 85.9L102.2 86.0L102.4 86.2L102.6 86.4L102.8 86.6L103.1 86.8L103.3 87.0L103.5 87.2L103.8 87.4L104.0 87.6L104.2 87.7L104.5 87.9L104.7 88.1L104.9 88.3L105.1 88.5L105.4 88.6L105.6 88.8L105.8 89.0L106.1 89.2L106.3 89.3L106.5 89.5L106.8 89.7L107.0 89.9L107.2 90.0L107.5 90.2L107.7 90.4L107.9 90.5L108.1 90.7L108.4 90.9L108.6 91.1L108.8 91.2L109.1 91.4L109.3 91.6L109.5 91.7L109.8 91.9L110.0 92.1L110.2 92.2L110.5 92.4L110.7 92.6L110.9 92.7L111.1 92.9L111.4 93.0L111.6 93.2L111.8 93.4L112.1 93.5L112.3 93.7L112.5 93.9L112.8 94.0L113.0 94.2L113.2 94.3L113.4 94.5L113.7 94.7L113.9 94.8L114.1 95.0L114.4 95.2L114.6 95.3L114.8 95.5L115.1 95.7L115.3 95.8L115.5 96.0L115.8 96.1L116.0 96.3L116.2 96.5L116.4 96.6L116.7 96.8L116.9 97.0L117.1 97.1L117.4 97.3L117.6 97.4L117.8 97.6L118.1 97.8L118.3 97.9L118.5 98.1L118.8 98.3L119.0 98.4L119.2 98.6L119.4 98.8L119.7 98.9L119.9 99.1L120.1 99.3L120.4 99.5L120.6 99.6L120.8 99.8L121.1 100.0L121.3 100.1L121.5 100.3L121.7 100.5L122.0 100.7L122.2 100.8L122.4 101.0L122.7 101.2L122.9 101.4L123.1 101.5L123.4 101.7L123.6 101.9L123.8 102.1L124.1 102.3L124.3 102.4L124.5 102.6L124.7 102.8L125.0 103.0L125.2 103.2L125.4 103.4L125.7 103.6L125.9 103.8L126.1 104.0L126.4 104.1L126.6 104.3L126.8 104.5L127.1 104.7L127.3 104.9L127.5 105.1L127.7 105.3L128.0 105.5L128.2 105.7L128.4 106.0L128.7 106.2L128.9 106.4L129.1 106.6L129.4 106.8L129.6 107.0L129.8 107.2L130.0 107.5L130.3 107.7L130.5 107.9L130.7 108.1L131.0 108.4L131.2 108.6L131.4 108.8L131.7 109.1L131.9 109.3L132.1 109.5L132.4 109.8L132.6 110.0L132.8 110.3L133.0 110.5L133.3 110.8L133.5 111.0L133.7 111.3L134.0 111.6L134.2 111.8L134.4 112.1L134.7 112.4L134.9 112.7L135.1 112.9L135.4 113.2L135.6 113.5L135.8 113.8L136.0 114.1L136.3 114.4L136.5 114.7L136.7 115.0L137.0 115.3L137.2 115.7L137.4 116.0L137.7 116.3L137.9 116.7L138.1 117.0L138.3 117.4L138.6 117.7L138.8 118.1L139.0 118.4L139.3 118.8L139.5 119.2L139.7 119.6L140.0 120.0L140.2 120.4L140.4 120.8L140.7 121.2L140.9 121.6L141.1 122.1L141.3 122.5L141.6 123.0L141.8 123.4L142.0 123.9L142.3 124.4L142.5 124.9L142.7 125.4L143.0 125.9L143.2 126.4L143.4 127.0L143.7 127.5L143.9 128.1L144.1 128.7L144.3 129.3L144.6 129.9L144.8 130.5L145.0 131.2L145.3 131.8L145.5 132.5L145.7 133.2L146.0 133.9L146.2 134.7L146.4 135.4L146.6 136.2L146.9 137.1L147.1 137.9L147.3 138.8L147.6 139.7L147.8 140.6L148.0 141.6L148.3 142.6L148.5 143.6L148.7 144.7L149.0 145.8L149.2 146.9L149.4 148.2L149.6 149.4L149.9 150.7L150.1 152.1L150.3 153.5L150.6 155.0L150.8 156.5L151.0 158.2L151.3 159.9L151.5 161.7L151.7 163.6L151.9 165.6L152.2 167.7L152.4 169.9L152.6 172.2L152.9 174.7L153.1 177.3" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M167.7 13.0L167.8 14.6L167.9 16.2L168.1 17.8L168.2 19.2L168.4 20.7L168.5 22.0L168.7 23.4L168.8 24.6L169.0 25.9L169.1 27.1L169.2 28.3L169.4 29.4L169.5 30.5L169.7 31.5L169.8 32.6L170.0 33.6L170.1 34.6L170.2 35.5L170.4 36.4L170.5 37.3L170.7 38.2L170.8 39.0L171.0 39.9L171.1 40.7L171.2 41.5L171.4 42.2L171.5 43.0L171.7 43.7L171.8 44.4L172.0 45.1L172.1 45.8L172.3 46.4L172.4 47.1L172.5 47.7L172.7 48.3L172.8 48.9L173.0 49.5L173.1 50.1L173.3 50.7L173.4 51.2L173.5 51.8L173.7 52.3L173.8 52.9L174.0 53.4L174.1 53.9L174.3 54.4L174.4 54.8L174.5 55.3L174.7 55.8L174.8 56.2L175.0 56.7L175.1 57.1L175.3 57.6L175.4 58.0L175.6 58.4L175.7 58.8L175.8 59.2L176.0 59.6L176.1 60.0L176.3 60.4L176.4 60.8L176.6 61.2L176.7 61.5L176.8 61.9L177.0 62.2L177.1 62.6L177.3 62.9L177.4 63.3L177.6 63.6L177.7 64.0L177.8 64.3L178.0 64.6L178.1 64.9L178.3 65.2L178.4 65.5L178.6 65.8L178.7 66.1L178.9 66.4L179.0 66.7L179.1 67.0L179.3 67.3L179.4 67.6L179.6 67.8L179.7 68.1L179.9 68.4L180.0 68.7L180.1 68.9L180.3 69.2L180.4 69.4L180.6 69.7L180.7 69.9L180.9 70.2L181.0 70.4L181.1 70.7L181.3 70.9L181.4 71.1L181.6 71.4L181.7 71.6L181.9 71.8L182.0 72.1L182.2 72.3L182.3 72.5L182.4 72.7L182.6 72.9L182.7 73.2L182.9 73.4L183.0 73.6L183.2 73.8L183.3 74.0L183.4 74.2L183.6 74.4L183.7 74.6L183.9 74.8L184.0 75.0L184.2 75.2L184.3 75.4L184.4 75.6L184.6 75.8L184.7 75.9L184.9 76.1L185.0 76.3L185.2 76.5L185.3 76.7L185.5 76.9L185.6 77.0L185.7 77.2L185.9 77.4L186.0 77.6L186.2 77.7L186.3 77.9L186.5 78.1L186.6 78.2L186.7 78.4L186.9 78.6L187.0 78.7L187.2 78.9L187.3 79.1L187.5 79.2L187.6 79.4L187.7 79.5L187.9 79.7L188.0 79.9L188.2 80.0L188.3 80.2L188.5 80.3L188.6 80.5L188.8 80.6L188.9 80.8L189.0 80.9L189.2 81.1L189.3 81.2L189.5 81.4L189.6 81.5L189.8 81.6L189.9 81.8L190.0 81.9L190.2 82.1L190.3 82.2L190.5 82.3L190.6 82.5L190.8 82.6L190.9 82.8L191.0 82.9L191.2 83.0L191.3 83.2L191.5 83.3L191.6 83.4L191.8 83.6L191.9 83.7L192.1 83.8L192.2 84.0L192.3 84.1L192.5 84.2L192.6 84.3L192.8 84.5L192.9 84.6L193.1 84.7L193.2 84.8L193.3 85.0L193.5 85.1L193.6 85.2L193.8 85.3L193.9 85.5L194.1 85.6L194.2 85.7L194.3 85.8L194.5 86.0L194.6 86.1L194.8 86.2L194.9 86.3L195.1 86.4L195.2 86.5L195.4 86.7L195.5 86.8L195.6 86.9L195.8 87.0L195.9 87.1L196.1 87.2L196.2 87.4L196.4 87.5L196.5 87.6L196.6 87.7L196.8 87.8L196.9 87.9L197.1 88.0L197.2 88.2L197.4 88.3L197.5 88.4L197.6 88.5L197.8 88.6L197.9 88.7L198.1 88.8L198.2 88.9L198.4 89.0L198.5 89.2L198.7 89.3L198.8 89.4L198.9 89.5L199.1 89.6L199.2 89.7L199.4 89.8L199.5 89.9L199.7 90.0L199.8 90.1L199.9 90.2L200.1 90.3L200.2 90.4L200.4 90.5L200.5 90.7L200.7 90.8L200.8 90.9L200.9 91.0L201.1 91.1L201.2 91.2L201.4 91.3L201.5 91.4L201.7 91.5L201.8 91.6L202.0 91.7L202.1 91.8L202.2 91.9L202.4 92.0L202.5 92.1L202.7 92.2L202.8 92.3L203.0 92.4L203.1 92.5L203.2 92.6L203.4 92.7L203.5 92.8L203.7 92.9L203.8 93.0L204.0 93.1L204.1 93.2L204.3 93.3L204.4 93.4L204.5 93.5L204.7 93.6L204.8 93.8L205.0 93.9L205.1 94.0L205.3 94.1L205.4 94.2L205.5 94.3L205.7 94.4L205.8 94.5L206.0 94.6L206.1 94.7L206.3 94.8L206.4 94.9L206.5 95.0L206.7 95.1L206.8 95.2L207.0 95.3L207.1 95.4L207.3 95.5L207.4 95.6L207.6 95.7L207.7 95.8L207.8 95.9L208.0 96.0L208.1 96.1L208.3 96.2L208.4 96.3L208.6 96.4L208.7 96.5L208.8 96.6L209.0 96.7L209.1 96.8L209.3 96.9L209.4 97.0L209.6 97.1L209.7 97.2L209.8 97.3L210.0 97.4L210.1 97.5L210.3 97.6L210.4 97.7L210.6 97.8L210.7 97.9L210.9 98.0L211.0 98.1L211.1 98.2L211.3 98.3L211.4 98.4L211.6 98.5L211.7 98.6L211.9 98.8L212.0 98.9L212.1 99.0L212.3 99.1L212.4 99.2L212.6 99.3L212.7 99.4L212.9 99.5L213.0 99.6L213.1 99.7L213.3 99.8L213.4 99.9L213.6 100.0L213.7 100.1L213.9 100.2L214.0 100.3L214.2 100.4L214.3 100.6L214.4 100.7L214.6 100.8L214.7 100.9L214.9 101.0L215.0 101.1L215.2 101.2L215.3 101.3L215.4 101.4L215.6 101.5L215.7 101.7L215.9 101.8L216.0 101.9L216.2 102.0L216.3 102.1L216.4 102.2L216.6 102.3L216.7 102.4L216.9 102.6L217.0 102.7L217.2 102.8L217.3 102.9L217.5 103.0L217.6 103.1L217.7 103.3L217.9 103.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M64.9 115.8L70.9 115.8" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M64.9 74.2L70.9 74.2" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><text x="213.0" y="109.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="74.9" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="60.9" y="119.8" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="60.9" y="78.2" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="169.4" y="111.0" text-anchor="middle" font-size="13" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">π</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=\cot x$</figcaption></figure><figure style="margin:0;flex:1 1 190px;max-width:190px"><svg viewBox="0 0 230 190" role="img" aria-label="csc x" style="display:block;width:100%;height:auto;background:#fff;border:1px solid var(--card-border);border-radius:8px"><path d="M12.0 95.0L212.4 95.0" stroke="#55504a" stroke-width="1.2"/><path d="M218.0 95.0L211.0 98.5L211.0 91.5Z" fill="#55504a"/><path d="M67.9 178.0L67.9 17.6" stroke="#55504a" stroke-width="1.2"/><path d="M67.9 12.0L71.4 19.0L64.4 19.0Z" fill="#55504a"/><path d="M67.9 178.0L67.9 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M160.4 178.0L160.4 12.0" fill="none" stroke="#c0392b" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/><path d="M12.1 116.9L12.3 116.9L12.4 116.8L12.5 116.8L12.7 116.8L12.8 116.7L13.0 116.7L13.1 116.7L13.2 116.6L13.4 116.6L13.5 116.6L13.6 116.5L13.8 116.5L13.9 116.5L14.1 116.5L14.2 116.4L14.3 116.4L14.5 116.4L14.6 116.4L14.8 116.3L14.9 116.3L15.0 116.3L15.2 116.3L15.3 116.2L15.5 116.2L15.6 116.2L15.7 116.2L15.9 116.2L16.0 116.1L16.2 116.1L16.3 116.1L16.4 116.1L16.6 116.1L16.7 116.1L16.9 116.0L17.0 116.0L17.1 116.0L17.3 116.0L17.4 116.0L17.5 116.0L17.7 115.9L17.8 115.9L18.0 115.9L18.1 115.9L18.2 115.9L18.4 115.9L18.5 115.9L18.7 115.9L18.8 115.9L18.9 115.8L19.1 115.8L19.2 115.8L19.4 115.8L19.5 115.8L19.6 115.8L19.8 115.8L19.9 115.8L20.1 115.8L20.2 115.8L20.3 115.8L20.5 115.8L20.6 115.8L20.7 115.8L20.9 115.8L21.0 115.8L21.2 115.8L21.3 115.8L21.4 115.8L21.6 115.8L21.7 115.8L21.9 115.8L22.0 115.8L22.1 115.8L22.3 115.8L22.4 115.8L22.6 115.8L22.7 115.8L22.8 115.8L23.0 115.8L23.1 115.8L23.3 115.8L23.4 115.8L23.5 115.8L23.7 115.8L23.8 115.8L23.9 115.8L24.1 115.8L24.2 115.8L24.4 115.8L24.5 115.8L24.6 115.9L24.8 115.9L24.9 115.9L25.1 115.9L25.2 115.9L25.3 115.9L25.5 115.9L25.6 115.9L25.8 116.0L25.9 116.0L26.0 116.0L26.2 116.0L26.3 116.0L26.5 116.0L26.6 116.0L26.7 116.1L26.9 116.1L27.0 116.1L27.2 116.1L27.3 116.1L27.4 116.2L27.6 116.2L27.7 116.2L27.8 116.2L28.0 116.2L28.1 116.3L28.3 116.3L28.4 116.3L28.5 116.3L28.7 116.4L28.8 116.4L29.0 116.4L29.1 116.4L29.2 116.5L29.4 116.5L29.5 116.5L29.7 116.5L29.8 116.6L29.9 116.6L30.1 116.6L30.2 116.7L30.4 116.7L30.5 116.7L30.6 116.7L30.8 116.8L30.9 116.8L31.0 116.8L31.2 116.9L31.3 116.9L31.5 117.0L31.6 117.0L31.7 117.0L31.9 117.1L32.0 117.1L32.2 117.1L32.3 117.2L32.4 117.2L32.6 117.3L32.7 117.3L32.9 117.3L33.0 117.4L33.1 117.4L33.3 117.5L33.4 117.5L33.6 117.6L33.7 117.6L33.8 117.7L34.0 117.7L34.1 117.7L34.3 117.8L34.4 117.8L34.5 117.9L34.7 117.9L34.8 118.0L34.9 118.0L35.1 118.1L35.2 118.2L35.4 118.2L35.5 118.3L35.6 118.3L35.8 118.4L35.9 118.4L36.1 118.5L36.2 118.6L36.3 118.6L36.5 118.7L36.6 118.7L36.8 118.8L36.9 118.9L37.0 118.9L37.2 119.0L37.3 119.1L37.5 119.1L37.6 119.2L37.7 119.3L37.9 119.3L38.0 119.4L38.1 119.5L38.3 119.6L38.4 119.6L38.6 119.7L38.7 119.8L38.8 119.9L39.0 119.9L39.1 120.0L39.3 120.1L39.4 120.2L39.5 120.3L39.7 120.3L39.8 120.4L40.0 120.5L40.1 120.6L40.2 120.7L40.4 120.8L40.5 120.9L40.7 121.0L40.8 121.0L40.9 121.1L41.1 121.2L41.2 121.3L41.3 121.4L41.5 121.5L41.6 121.6L41.8 121.7L41.9 121.8L42.0 121.9L42.2 122.0L42.3 122.2L42.5 122.3L42.6 122.4L42.7 122.5L42.9 122.6L43.0 122.7L43.2 122.8L43.3 123.0L43.4 123.1L43.6 123.2L43.7 123.3L43.9 123.4L44.0 123.6L44.1 123.7L44.3 123.8L44.4 124.0L44.6 124.1L44.7 124.2L44.8 124.4L45.0 124.5L45.1 124.7L45.2 124.8L45.4 124.9L45.5 125.1L45.7 125.2L45.8 125.4L45.9 125.6L46.1 125.7L46.2 125.9L46.4 126.0L46.5 126.2L46.6 126.4L46.8 126.5L46.9 126.7L47.1 126.9L47.2 127.1L47.3 127.2L47.5 127.4L47.6 127.6L47.8 127.8L47.9 128.0L48.0 128.2L48.2 128.4L48.3 128.6L48.4 128.8L48.6 129.0L48.7 129.2L48.9 129.4L49.0 129.6L49.1 129.8L49.3 130.1L49.4 130.3L49.6 130.5L49.7 130.8L49.8 131.0L50.0 131.3L50.1 131.5L50.3 131.7L50.4 132.0L50.5 132.3L50.7 132.5L50.8 132.8L51.0 133.1L51.1 133.4L51.2 133.6L51.4 133.9L51.5 134.2L51.6 134.5L51.8 134.8L51.9 135.1L52.1 135.5L52.2 135.8L52.3 136.1L52.5 136.4L52.6 136.8L52.8 137.1L52.9 137.5L53.0 137.9L53.2 138.2L53.3 138.6L53.5 139.0L53.6 139.4L53.7 139.8L53.9 140.2L54.0 140.6L54.2 141.0L54.3 141.5L54.4 141.9L54.6 142.4L54.7 142.8L54.9 143.3L55.0 143.8L55.1 144.3L55.3 144.8L55.4 145.3L55.5 145.9L55.7 146.4L55.8 147.0L56.0 147.5L56.1 148.1L56.2 148.7L56.4 149.3L56.5 150.0L56.7 150.6L56.8 151.3L56.9 151.9L57.1 152.6L57.2 153.4L57.4 154.1L57.5 154.9L57.6 155.6L57.8 156.4L57.9 157.3L58.1 158.1L58.2 159.0L58.3 159.9L58.5 160.8L58.6 161.7L58.7 162.7L58.9 163.7L59.0 164.8L59.2 165.8L59.3 167.0L59.4 168.1L59.6 169.3L59.7 170.5L59.9 171.8L60.0 173.1L60.1 174.5L60.3 175.9L60.4 177.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M75.4 12.6L75.6 15.0L75.9 17.3L76.1 19.4L76.3 21.5L76.6 23.4L76.8 25.2L77.0 26.9L77.3 28.5L77.5 30.1L77.7 31.5L77.9 32.9L78.2 34.3L78.4 35.5L78.6 36.8L78.9 37.9L79.1 39.1L79.3 40.1L79.6 41.2L79.8 42.2L80.0 43.1L80.3 44.0L80.5 44.9L80.7 45.7L80.9 46.6L81.2 47.3L81.4 48.1L81.6 48.8L81.9 49.5L82.1 50.2L82.3 50.9L82.6 51.5L82.8 52.1L83.0 52.7L83.2 53.3L83.5 53.9L83.7 54.4L83.9 54.9L84.2 55.5L84.4 55.9L84.6 56.4L84.9 56.9L85.1 57.3L85.3 57.8L85.6 58.2L85.8 58.6L86.0 59.0L86.2 59.4L86.5 59.8L86.7 60.2L86.9 60.5L87.2 60.9L87.4 61.2L87.6 61.6L87.9 61.9L88.1 62.2L88.3 62.5L88.6 62.8L88.8 63.1L89.0 63.4L89.2 63.7L89.5 64.0L89.7 64.2L89.9 64.5L90.2 64.8L90.4 65.0L90.6 65.2L90.9 65.5L91.1 65.7L91.3 65.9L91.5 66.2L91.8 66.4L92.0 66.6L92.2 66.8L92.5 67.0L92.7 67.2L92.9 67.4L93.2 67.6L93.4 67.8L93.6 67.9L93.9 68.1L94.1 68.3L94.3 68.4L94.5 68.6L94.8 68.8L95.0 68.9L95.2 69.1L95.5 69.2L95.7 69.4L95.9 69.5L96.2 69.7L96.4 69.8L96.6 69.9L96.8 70.1L97.1 70.2L97.3 70.3L97.5 70.4L97.8 70.6L98.0 70.7L98.2 70.8L98.5 70.9L98.7 71.0L98.9 71.1L99.2 71.2L99.4 71.3L99.6 71.4L99.8 71.5L100.1 71.6L100.3 71.7L100.5 71.8L100.8 71.9L101.0 72.0L101.2 72.1L101.5 72.2L101.7 72.2L101.9 72.3L102.2 72.4L102.4 72.5L102.6 72.5L102.8 72.6L103.1 72.7L103.3 72.8L103.5 72.8L103.8 72.9L104.0 73.0L104.2 73.0L104.5 73.1L104.7 73.1L104.9 73.2L105.1 73.2L105.4 73.3L105.6 73.3L105.8 73.4L106.1 73.4L106.3 73.5L106.5 73.5L106.8 73.6L107.0 73.6L107.2 73.7L107.5 73.7L107.7 73.7L107.9 73.8L108.1 73.8L108.4 73.8L108.6 73.9L108.8 73.9L109.1 73.9L109.3 74.0L109.5 74.0L109.8 74.0L110.0 74.0L110.2 74.1L110.5 74.1L110.7 74.1L110.9 74.1L111.1 74.1L111.4 74.2L111.6 74.2L111.8 74.2L112.1 74.2L112.3 74.2L112.5 74.2L112.8 74.2L113.0 74.2L113.2 74.2L113.4 74.2L113.7 74.2L113.9 74.2L114.1 74.2L114.4 74.2L114.6 74.2L114.8 74.2L115.1 74.2L115.3 74.2L115.5 74.2L115.8 74.2L116.0 74.2L116.2 74.2L116.4 74.2L116.7 74.2L116.9 74.2L117.1 74.1L117.4 74.1L117.6 74.1L117.8 74.1L118.1 74.1L118.3 74.0L118.5 74.0L118.8 74.0L119.0 74.0L119.2 73.9L119.4 73.9L119.7 73.9L119.9 73.8L120.1 73.8L120.4 73.8L120.6 73.7L120.8 73.7L121.1 73.7L121.3 73.6L121.5 73.6L121.7 73.5L122.0 73.5L122.2 73.4L122.4 73.4L122.7 73.3L122.9 73.3L123.1 73.2L123.4 73.2L123.6 73.1L123.8 73.1L124.1 73.0L124.3 73.0L124.5 72.9L124.7 72.8L125.0 72.8L125.2 72.7L125.4 72.6L125.7 72.5L125.9 72.5L126.1 72.4L126.4 72.3L126.6 72.2L126.8 72.2L127.1 72.1L127.3 72.0L127.5 71.9L127.7 71.8L128.0 71.7L128.2 71.6L128.4 71.5L128.7 71.4L128.9 71.3L129.1 71.2L129.4 71.1L129.6 71.0L129.8 70.9L130.0 70.8L130.3 70.7L130.5 70.6L130.7 70.4L131.0 70.3L131.2 70.2L131.4 70.1L131.7 69.9L131.9 69.8L132.1 69.7L132.4 69.5L132.6 69.4L132.8 69.2L133.0 69.1L133.3 68.9L133.5 68.8L133.7 68.6L134.0 68.4L134.2 68.3L134.4 68.1L134.7 67.9L134.9 67.8L135.1 67.6L135.4 67.4L135.6 67.2L135.8 67.0L136.0 66.8L136.3 66.6L136.5 66.4L136.7 66.2L137.0 65.9L137.2 65.7L137.4 65.5L137.7 65.2L137.9 65.0L138.1 64.8L138.3 64.5L138.6 64.2L138.8 64.0L139.0 63.7L139.3 63.4L139.5 63.1L139.7 62.8L140.0 62.5L140.2 62.2L140.4 61.9L140.7 61.6L140.9 61.2L141.1 60.9L141.3 60.5L141.6 60.2L141.8 59.8L142.0 59.4L142.3 59.0L142.5 58.6L142.7 58.2L143.0 57.8L143.2 57.3L143.4 56.9L143.7 56.4L143.9 55.9L144.1 55.5L144.3 54.9L144.6 54.4L144.8 53.9L145.0 53.3L145.3 52.7L145.5 52.1L145.7 51.5L146.0 50.9L146.2 50.2L146.4 49.5L146.6 48.8L146.9 48.1L147.1 47.3L147.3 46.6L147.6 45.7L147.8 44.9L148.0 44.0L148.3 43.1L148.5 42.2L148.7 41.2L149.0 40.1L149.2 39.1L149.4 37.9L149.6 36.8L149.9 35.5L150.1 34.3L150.3 32.9L150.6 31.5L150.8 30.1L151.0 28.5L151.3 26.9L151.5 25.2L151.7 23.4L151.9 21.5L152.2 19.4L152.4 17.3L152.6 15.0L152.9 12.6" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M167.9 176.5L168.1 175.0L168.2 173.6L168.4 172.2L168.5 170.9L168.7 169.6L168.8 168.3L169.0 167.2L169.1 166.0L169.2 164.9L169.4 163.8L169.5 162.8L169.7 161.8L169.8 160.8L170.0 159.8L170.1 158.9L170.2 158.0L170.4 157.1L170.5 156.3L170.7 155.5L170.8 154.7L171.0 153.9L171.1 153.2L171.2 152.4L171.4 151.7L171.5 151.0L171.7 150.3L171.8 149.7L172.0 149.0L172.1 148.4L172.3 147.8L172.4 147.2L172.5 146.6L172.7 146.1L172.8 145.5L173.0 145.0L173.1 144.4L173.3 143.9L173.4 143.4L173.5 142.9L173.7 142.5L173.8 142.0L174.0 141.5L174.1 141.1L174.3 140.6L174.4 140.2L174.5 139.8L174.7 139.4L174.8 139.0L175.0 138.6L175.1 138.2L175.3 137.8L175.4 137.4L175.6 137.1L175.7 136.7L175.8 136.3L176.0 136.0L176.1 135.7L176.3 135.3L176.4 135.0L176.6 134.7L176.7 134.4L176.8 134.1L177.0 133.8L177.1 133.5L177.3 133.2L177.4 132.9L177.6 132.6L177.7 132.3L177.8 132.1L178.0 131.8L178.1 131.5L178.3 131.3L178.4 131.0L178.6 130.8L178.7 130.6L178.9 130.3L179.0 130.1L179.1 129.8L179.3 129.6L179.4 129.4L179.6 129.2L179.7 129.0L179.9 128.7L180.0 128.5L180.1 128.3L180.3 128.1L180.4 127.9L180.6 127.7L180.7 127.5L180.9 127.3L181.0 127.2L181.1 127.0L181.3 126.8L181.4 126.6L181.6 126.4L181.7 126.3L181.9 126.1L182.0 125.9L182.2 125.8L182.3 125.6L182.4 125.4L182.6 125.3L182.7 125.1L182.9 125.0L183.0 124.8L183.2 124.7L183.3 124.5L183.4 124.4L183.6 124.2L183.7 124.1L183.9 124.0L184.0 123.8L184.2 123.7L184.3 123.6L184.4 123.4L184.6 123.3L184.7 123.2L184.9 123.0L185.0 122.9L185.2 122.8L185.3 122.7L185.5 122.6L185.6 122.4L185.7 122.3L185.9 122.2L186.0 122.1L186.2 122.0L186.3 121.9L186.5 121.8L186.6 121.7L186.7 121.6L186.9 121.5L187.0 121.4L187.2 121.3L187.3 121.2L187.5 121.1L187.6 121.0L187.7 120.9L187.9 120.8L188.0 120.7L188.2 120.6L188.3 120.5L188.5 120.4L188.6 120.3L188.8 120.2L188.9 120.2L189.0 120.1L189.2 120.0L189.3 119.9L189.5 119.8L189.6 119.8L189.8 119.7L189.9 119.6L190.0 119.5L190.2 119.5L190.3 119.4L190.5 119.3L190.6 119.2L190.8 119.2L190.9 119.1L191.0 119.0L191.2 119.0L191.3 118.9L191.5 118.8L191.6 118.8L191.8 118.7L191.9 118.6L192.1 118.6L192.2 118.5L192.3 118.4L192.5 118.4L192.6 118.3L192.8 118.3L192.9 118.2L193.1 118.2L193.2 118.1L193.3 118.0L193.5 118.0L193.6 117.9L193.8 117.9L193.9 117.8L194.1 117.8L194.2 117.7L194.3 117.7L194.5 117.6L194.6 117.6L194.8 117.5L194.9 117.5L195.1 117.5L195.2 117.4L195.4 117.4L195.5 117.3L195.6 117.3L195.8 117.2L195.9 117.2L196.1 117.2L196.2 117.1L196.4 117.1L196.5 117.0L196.6 117.0L196.8 117.0L196.9 116.9L197.1 116.9L197.2 116.8L197.4 116.8L197.5 116.8L197.6 116.7L197.8 116.7L197.9 116.7L198.1 116.6L198.2 116.6L198.4 116.6L198.5 116.6L198.7 116.5L198.8 116.5L198.9 116.5L199.1 116.4L199.2 116.4L199.4 116.4L199.5 116.4L199.7 116.3L199.8 116.3L199.9 116.3L200.1 116.3L200.2 116.2L200.4 116.2L200.5 116.2L200.7 116.2L200.8 116.2L200.9 116.1L201.1 116.1L201.2 116.1L201.4 116.1L201.5 116.1L201.7 116.0L201.8 116.0L202.0 116.0L202.1 116.0L202.2 116.0L202.4 116.0L202.5 115.9L202.7 115.9L202.8 115.9L203.0 115.9L203.1 115.9L203.2 115.9L203.4 115.9L203.5 115.9L203.7 115.9L203.8 115.8L204.0 115.8L204.1 115.8L204.3 115.8L204.4 115.8L204.5 115.8L204.7 115.8L204.8 115.8L205.0 115.8L205.1 115.8L205.3 115.8L205.4 115.8L205.5 115.8L205.7 115.8L205.8 115.8L206.0 115.8L206.1 115.8L206.3 115.8L206.4 115.8L206.5 115.8L206.7 115.8L206.8 115.8L207.0 115.8L207.1 115.8L207.3 115.8L207.4 115.8L207.6 115.8L207.7 115.8L207.8 115.8L208.0 115.8L208.1 115.8L208.3 115.8L208.4 115.8L208.6 115.8L208.7 115.8L208.8 115.8L209.0 115.8L209.1 115.8L209.3 115.8L209.4 115.8L209.6 115.9L209.7 115.9L209.8 115.9L210.0 115.9L210.1 115.9L210.3 115.9L210.4 115.9L210.6 115.9L210.7 116.0L210.9 116.0L211.0 116.0L211.1 116.0L211.3 116.0L211.4 116.0L211.6 116.1L211.7 116.1L211.9 116.1L212.0 116.1L212.1 116.1L212.3 116.1L212.4 116.2L212.6 116.2L212.7 116.2L212.9 116.2L213.0 116.3L213.1 116.3L213.3 116.3L213.4 116.3L213.6 116.3L213.7 116.4L213.9 116.4L214.0 116.4L214.2 116.5L214.3 116.5L214.4 116.5L214.6 116.5L214.7 116.6L214.9 116.6L215.0 116.6L215.2 116.7L215.3 116.7L215.4 116.7L215.6 116.8L215.7 116.8L215.9 116.8L216.0 116.9L216.2 116.9L216.3 116.9L216.4 117.0L216.6 117.0L216.7 117.0L216.9 117.1L217.0 117.1L217.2 117.2L217.3 117.2L217.5 117.2L217.6 117.3L217.7 117.3L217.9 117.4" fill="none" stroke="#2c3e7a" stroke-width="2.4" stroke-linejoin="round"/><path d="M64.9 115.8L70.9 115.8" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><path d="M64.9 74.2L70.9 74.2" fill="none" stroke="#55504a" stroke-width="1" stroke-linejoin="round"/><text x="213.0" y="109.0" text-anchor="middle" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">x</text><text x="74.9" y="21.0" text-anchor="start" font-size="13" fill="#1a1a2e" font-weight="600" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">y</text><text x="60.9" y="119.8" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">−1</text><text x="60.9" y="78.2" text-anchor="end" font-size="11" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">1</text><text x="169.4" y="111.0" text-anchor="middle" font-size="13" fill="#6d685d" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="3">π</text></svg><figcaption style="font-size:.88rem;line-height:1.6;color:#5e5a50;margin-top:.3rem">$y=\csc x$</figcaption></figure></div>
:::

紅色虛線是沒有定義的地方，圖形會靠近它但碰不到，叫垂直漸近線。1.5 會正式討論。

### 振幅與週期

| 函數（$a\ne0$，$b\ne0$） | 週期 | 振幅 |
|---|---|---|
| $y=a\sin bx$、$y=a\cos bx$ | $\frac{2\pi}{\lvert b\rvert}$ | $\lvert a\rvert$ |
| $y=a\tan bx$、$y=a\cot bx$ | $\frac\pi{\lvert b\rvert}$ | 沒有 |
| $y=a\sec bx$、$y=a\csc bx$ | $\frac{2\pi}{\lvert b\rvert}$ | 沒有 |

$b$ 在分母，因為 $|b|$ 越大，轉得越快，走完一圈花的時間越短。這就是前面「$b=2$ 會壓窄一半」。$\tan$ 沒有最高點，所以沒有振幅。

回到插座電壓 $v=155.6\sin(120\pi t)$：振幅 $155.6$ 伏，週期 $\frac{2\pi}{120\pi}=\frac1{60}$ 秒，每秒 $60$ 次，也就是 $60$ Hz。

:::predict $y=-3\sin\frac x2$ 的振幅和週期是多少？
振幅 $|-3|=3$，負號只是上下顛倒，振幅不會是負的。$b=\frac12$，週期 $\frac{2\pi}{1/2}=4\pi$，比原來寬一倍。回到「平移、伸縮、翻轉」互動，選 $\sin x$，設 $a=-3$、$b=0.5$，看波形怎麼變。
:::

:::quiz P.4 週期
$y=5\cos(4x)$ 的週期是？
- [x] $\frac\pi2$ :: 對。$\frac{2\pi}4=\frac\pi2$。$x$ 走 $\frac\pi2$，$4x$ 就走了一整圈。
- [ ] $8\pi$ :: 用乘的了。$b$ 變大時波形變擠，週期要變小。
- [ ] $\frac{2\pi}5$ :: $5$ 是振幅，和週期無關。
- [ ] $4$ :: $4$ 是 $b$，要用 $\frac{2\pi}b$ 換算。
:::

:::quiz P.4 值域
下列哪個方程式**沒有**解？
- [ ] $\tan x=100$ :: $\tan x$ 的值域是所有實數，靠近 $\frac\pi2$ 時可以任意大。
- [ ] $\cos x=-1$ :: $x=\pi$ 就是解。
- [ ] $\sec x=-3$ :: 就是 $\cos x=-\frac13$，在 $-1$ 和 $1$ 之間，有解。
- [x] $\sin x=\frac32$ :: 對。$\sin x$ 是單位圓上的高度，最大只有 $1$。
:::

## 建議習題 {#homework}

老師的題號表從 1.2 開始，沒有列第 P 章。這一章請用下面的方法練習：

1. 重做上面的[診斷](#diagnose)，每題都要說得出理由，不是只記得選項。
2. 把下表的講義例題按「遮住，自己先算」再做一次。

| 節 | 建議重做的講義例題 | 主要練習 |
|---|---|---|
| P.1 | u3, u4, 1 | 截距、對稱、交點 |
| P.2 | 3, u2, u4 | 斜率、兩點式、平行與垂直 |
| P.3 | u3, u4, u5, u13, u17 | 代入、定義域、合成、反函數 |
| P.4 | u3, u4, u5 | 特殊角、和角公式、三角方程式 |

其中 P.3 的 u3（差商）和 u13（合成的定義域）最重要，第 2 章馬上會用到。

本站收錄的考古題裡，沒有專門考第 P 章的題目，可是後面各章的考古題都會用到這裡的代數。例如[極限頁](limits.html#exams)和[導數頁](derivatives.html#exams)的考古題，可以先挑一題，只看解答裡的代數，確認每一步你都說得出理由。

## 速查表 {#cheat}

| 想做的事 | 怎麼做 |
|---|---|
| 檢查一個等式是不是恆等式 | 代兩個小數字，不相等就不是 |
| 求 $x$ 截距／$y$ 截距 | 令 $y=0$／令 $x=0$ |
| 檢查對 $y$ 軸／對原點對稱 | $x$ 換 $-x$／$x$、$y$ 都變號，看方程式變不變 |
| 求交點 | 令兩個 $y$ 相等，再代回求 $y$ |
| 寫直線方程式 | 先求斜率，再用點斜式 |
| 求定義域 | 分母 $\ne0$，偶次根號裡 $\ge0$ |
| 判斷是不是函數 | 鉛直線最多交一次 |
| 判斷有沒有反函數 | 水平線最多交一次 |
| 求 $f^{-1}$ | 寫 $f(y)=x$，解 $y$，補上定義域 |
| 求合成的定義域 | 過兩關，從還沒化簡的式子找 |
| 求特殊角的值 | 象限定正負，參考角定大小 |

| 主題 | 公式 |
|---|---|
| 距離 | $d=\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$ |
| 中點 | $\left(\frac{x_1+x_2}2,\frac{y_1+y_2}2\right)$ |
| 斜率 | $m=\frac{y_2-y_1}{x_2-x_1}$ |
| 點斜式 | $y-y_1=m(x-x_1)$ |
| 垂直 | $m_1m_2=-1$ |
| 變換 | $y=a\,f(b(x-h))+k$ |
| 弧長 | $s=r\theta$，$\theta\ge0$，用弧度 |
| 平方關係 | $\sin^2\theta+\cos^2\theta=1$ |
| | $\tan^2\theta+1=\sec^2\theta$ |
| 降次 | $\sin^2\theta=\frac{1-\cos2\theta}2$ |
| | $\cos^2\theta=\frac{1+\cos2\theta}2$ |

:::quiz 綜合
下列哪一個寫法是**對的**？
- [ ] $f(x+h)=f(x)+f(h)$ :: 函數不能這樣拆。取 $f(x)=x^2$，$(x+h)^2\ne x^2+h^2$。
- [x] $\sqrt{(x-1)^2}=|x-1|$ :: 對。$x=0$ 時兩邊都是 $1$。寫成 $x-1$ 就會變成 $-1$。
- [ ] $\sin(2x)=2\sin x$ :: 取 $x=\frac\pi2$：左邊 $0$，右邊 $2$。正確是 $2\sin x\cos x$。
- [ ] $\frac1{x+2}=\frac1x+\frac12$ :: 取 $x=2$：左邊 $\frac14$，右邊 $1$。分母不能拆。
:::

:::quiz 綜合
$f(x)=x^2$，$\frac{f(3+h)-f(3)}h$（$h\ne0$）化簡後是？
- [ ] $h$ :: 把 $(3+h)^2$ 寫成 $9+h^2$，漏了 $6h$。
- [ ] $1$ :: 這是把 $f(3+h)$ 當成 $f(3)+h$。
- [x] $6+h$ :: 對。$\frac{9+6h+h^2-9}h=\frac{h(6+h)}h=6+h$。看得懂這一題，第 2 章的開頭就不難。
- [ ] $6h+h^2$ :: 分子對了，還要除以 $h$。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。

:::cards
- 開區間 $(a,b)$ 與閉區間 $[a,b]$ :: 圓括號不含端點，方括號含端點；$\infty$ 旁邊一律用圓括號
- $\sqrt{x^2}$ :: $\lvert x\rvert$，不是 $x$
- $(a+b)^2$ :: $a^2+2ab+b^2$，不要漏掉 $2ab$
- 不等式兩邊乘負數 :: 不等號要轉向
- 截距 intercepts :: $x$ 截距令 $y=0$；$y$ 截距令 $x=0$
- 斜率 slope :: $\frac{\Delta y}{\Delta x}$，往右走 $1$，高度變化多少
- 點斜式 point-slope form :: $y-y_1=m(x-x_1)$，切線題的最後一步
- 垂直的斜率 :: $m_1m_2=-1$，倒數再變號
- 函數 function :: 每個輸入恰好一個輸出；鉛直線檢定
- $f(x+\Delta x)$ :: 把整包 $x+\Delta x$ 放進每個空格，不是 $f(x)+\Delta x$
- 定義域 domain :: 可以放進去的輸入；分母 $\ne0$，偶次根號裡 $\ge0$
- 值域 range :: 真的跑得出來的輸出
- $f(x-3)$ 往哪邊移？ :: 往右 $3$。括號裡 $x-3=0$ 時 $x=3$
- 合成函數 $f\circ g$ :: $f(g(x))$，先做 $g$；定義域要過兩關
- 偶函數 even :: $f(-x)=f(x)$，對稱於 $y$ 軸
- 奇函數 odd :: $f(-x)=-f(x)$，對稱於原點
- 一對一 one-to-one :: 不同輸入得到不同輸出；水平線檢定；才有反函數
- $f^{-1}(x)$ :: 反函數，倒回去；不是 $\frac1{f(x)}$
- 弧度 radian :: 單位圓上的弧長，逆時針為正；$180^\circ=\pi$
- 單位圓上的點 :: $(\cos\theta,\sin\theta)$，橫是 $\cos$，縱是 $\sin$
- $\sin^2\theta$ 降次 :: $\frac{1-\cos2\theta}2$
- $y=a\sin bx$ :: 振幅 $\lvert a\rvert$，週期 $\frac{2\pi}{\lvert b\rvert}$
:::
