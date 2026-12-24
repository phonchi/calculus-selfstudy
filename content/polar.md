# 參數方程式與極座標

**這一頁讀完，你要能做到**

- 看到 $x=f(t)$、$y=g(t)$，畫得出曲線和它的方向；消去參數之後，補上正確的範圍。
- 由參數方程式算斜率、二階導數、弧長、旋轉曲面面積，找出水平與鉛直切線。
- 在極座標和直角座標之間換點、換方程式，並且知道同一點有很多種寫法。
- 畫出玫瑰線、蚶線、心臟線，包括 $r\lt0$ 的部分。
- 用 $\frac12\int r^2\,d\theta$ 算面積，用正確的上下限，不重算也不漏算。

**怎麼讀。** 這一章的錯誤多半不是積分積錯，而是沒有想清楚「參數從哪裡走到哪裡，曲線被畫了幾次」。每題先把參數走一遍，再套公式。

**先檢查先備知識。** 下面五題卡住的話，先補起來再往下讀。

:::qa 1. $x^2+y^2=2x$ 是什麼圖形？
配方：$x^2-2x+1+y^2=1$，也就是 $(x-1)^2+y^2=1$。圓心 $(1,0)$、半徑 $1$ 的圓。10.4 換完座標常常要做這一步。
:::
:::qa 2. $\sqrt{1-\cos\theta}$ 怎麼去掉根號？
半角公式 $1-\cos\theta=2\sin^2\frac\theta2$，所以 $\sqrt{1-\cos\theta}=\sqrt2\left\lvert\sin\frac\theta2\right\rvert$。絕對值不能省。心臟線和擺線的弧長都靠這一步。同樣地，$1+\cos\theta=2\cos^2\frac\theta2$。
:::
:::qa 3. $\int_0^{2\pi}\cos^2\theta\,d\theta$ 等於多少？
$\cos^2\theta=\frac{1+\cos2\theta}2$，積分是 $\left[\frac\theta2+\frac{\sin2\theta}4\right]_0^{2\pi}=\pi$。同理 $\int_0^{2\pi}\sin^2\theta\,d\theta=\pi$。不熟的話回去讀 8.3。
:::
:::qa 4. $\sqrt t=x-1$ 平方得到 $t=(x-1)^2$。資訊有沒有遺失？
有。原式左邊 $\ge0$，所以 $x\ge1$。平方之後，$x=-2$ 也能算出 $t=9$，但它不滿足原式。平方之前要先把範圍記下來。
:::
:::qa 5. 曲線 $y=h(x)$ 在 $[a,b]$ 上的弧長公式是什麼？
$s=\int_a^b\sqrt{1+[h'(x)]^2}\,dx$（7.4）。想法是把曲線切成小段，每段用畢氏定理算 $\sqrt{(\Delta x)^2+(\Delta y)^2}$。10.3 的公式從它推出來。
:::

## 平面曲線與參數方程式 {#s102 10.2}

:::why
CNC 銑床用一顆馬達控制 $x$ 方向，另一顆控制 $y$ 方向。要讓刀具切出一個圓，控制器需要的不是 $x^2+y^2=25$，而是每個時刻兩顆馬達各在哪裡：
$$x=5\cos t,\quad y=5\sin t$$
$x^2+y^2=25$ 只說刀具走過哪些點，沒有說從哪裡開始、往哪個方向、什麼時候到。參數方程式把這些都寫進去。
:::

:::video 10.2
:::

### 第三個變數：時間

一個物體以 $45^\circ$ 角射出，初速 $29.4$ m/s，取 $g=9.8$ m/s²，不計空氣阻力。它的路徑是拋物線
$$y=-\frac{x^2}{88.2}+x$$
這個式子只給出路徑的形狀。想知道「什麼時候在哪裡」，要引進第三個變數 $t$。初速的水平和鉛直分量都是 $29.4\cos45^\circ=14.7\sqrt2$，所以
$$x=14.7\sqrt2\,t,\qquad y=-4.9t^2+14.7\sqrt2\,t$$

<figure data-fig="proj" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:480px;text-align:center"><svg viewBox="0 0 440 158" role="img" aria-label="拋射體的路徑，點上標的是時間（公尺、秒）" style="width:100%;max-width:480px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 122.6H418.0M42.1 136.0V22.0" stroke="#77716a" fill="none"/><path d="M42.1 122.6L44.0 120.8L45.8 118.9L47.7 117.1L49.5 115.4L51.4 113.6L53.2 111.9L55.1 110.2L56.9 108.5L58.8 106.9L60.6 105.3L62.5 103.7L64.3 102.1L66.2 100.5L68.0 99.0L69.9 97.5L71.7 96.0L73.6 94.5L75.4 93.1L77.3 91.6L79.1 90.2L81.0 88.9L82.8 87.5L84.7 86.2L86.5 84.9L88.4 83.6L90.2 82.3L92.1 81.1L93.9 79.9L95.8 78.7L97.6 77.5L99.5 76.4L101.3 75.3L103.2 74.2L105.0 73.1L106.9 72.0L108.7 71.0L110.6 70.0L112.4 69.0L114.3 68.1L116.1 67.1L118.0 66.2L119.8 65.3L121.7 64.5L123.5 63.6L125.4 62.8L127.2 62.0L129.1 61.2L130.9 60.5L132.8 59.8L134.6 59.1L136.5 58.4L138.3 57.7L140.2 57.1L142.0 56.5L143.9 55.9L145.7 55.3L147.6 54.8L149.4 54.2L151.3 53.8L153.1 53.3L155.0 52.8L156.8 52.4L158.7 52.0L160.5 51.6L162.4 51.3L164.2 50.9L166.1 50.6L167.9 50.3L169.8 50.1L171.6 49.8L173.5 49.6L175.3 49.4L177.2 49.2L179.0 49.1L180.9 48.9L182.7 48.8L184.6 48.8L186.4 48.7L188.3 48.7L190.1 48.7L192.0 48.7L193.8 48.7L195.7 48.8L197.5 48.8L199.4 48.9L201.2 49.1L203.1 49.2L204.9 49.4L206.8 49.6L208.6 49.8L210.5 50.1L212.3 50.3L214.2 50.6L216.0 50.9L217.9 51.3L219.7 51.6L221.6 52.0L223.4 52.4L225.3 52.8L227.1 53.3L229.0 53.8L230.8 54.2L232.7 54.8L234.5 55.3L236.4 55.9L238.2 56.5L240.1 57.1L241.9 57.7L243.8 58.4L245.6 59.1L247.5 59.8L249.3 60.5L251.2 61.2L253.0 62.0L254.9 62.8L256.7 63.6L258.6 64.5L260.4 65.3L262.3 66.2L264.1 67.1L266.0 68.1L267.8 69.0L269.7 70.0L271.5 71.0L273.4 72.0L275.2 73.1L277.1 74.2L278.9 75.3L280.8 76.4L282.6 77.5L284.5 78.7L286.3 79.9L288.2 81.1L290.0 82.3L291.9 83.6L293.7 84.9L295.6 86.2L297.4 87.5L299.3 88.9L301.1 90.2L303.0 91.6L304.8 93.1L306.7 94.5L308.5 96.0L310.4 97.5L312.2 99.0L314.1 100.5L315.9 102.1L317.8 103.7L319.6 105.3L321.5 106.9L323.3 108.5L325.2 110.2L327.0 111.9L328.9 113.6L330.7 115.4L332.6 117.1L334.4 118.9L336.3 120.8L338.1 122.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M83.4 87.0L69.0 91.5L75.2 99.6Z" fill="#2c3e7a"/><path d="M245.1 58.7L233.2 49.5L230.1 59.2Z" fill="#2c3e7a"/><circle cx="42.1" cy="122.6" r="4.6" fill="#c0392b"/><circle cx="111.9" cy="69.3" r="4.6" fill="#c0392b"/><circle cx="190.1" cy="48.7" r="4.6" fill="#c0392b"/><circle cx="338.1" cy="122.6" r="4.6" fill="#c0392b"/><text x="112" y="139" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">20.8</text><text x="338" y="139" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">88.2</text><text x="428" y="117" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="49" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="104" y="63" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t = 1</text><text x="190" y="39" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">t ≈ 2.12，最高點</text><text x="342" y="113" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t ≈ 4.24</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">拋射體的路徑，點上標的是時間（公尺、秒）</div></div></div></figure>

兩種寫法說的是同一條路徑。把 $t=\frac x{14.7\sqrt2}$ 代進 $y$，$t^2=\frac{x^2}{432.18}$，而 $\frac{4.9}{432.18}=\frac1{88.2}$，就得到上面的拋物線。

| | 直角座標方程式 | 參數方程式 |
|---|---|---|
| $t=0$ 的位置 | 看不出來 | $(0,0)$ |
| $t=1$ 的位置 | 看不出來 | $(14.7\sqrt2,\ 14.7\sqrt2-4.9)\approx(20.8,15.9)$ |
| 落地時間 | 看不出來 | $y=0$ 解得 $t=3\sqrt2\approx4.24$ 秒 |
| 落地位置 | $x=88.2$ | $x=88.2$ |

:::definition 10.1（平面曲線 Plane curve）
設 $f$、$g$ 是區間 $I$ 上 $t$ 的連續函數。方程式
$$x=f(t),\qquad y=g(t)$$
叫**參數方程式**（parametric equations），$t$ 叫**參數**（parameter）。$t$ 走遍 $I$ 時得到的所有點 $(x,y)$ 叫參數方程式的**圖形**（graph）。參數方程式和圖形合在一起叫**平面曲線**，記作 $C$。
:::

- **連續**讓曲線不會斷開。沒有這個條件，$t$ 變一點點，點可能跳到很遠的地方。
- **區間 $I$ 是曲線的一部分。** 同一組式子，$I$ 不同，曲線就不同。
- 「合在一起」的意思是：兩組不同的參數方程式就算畫出同樣的點，仍然當作不同的曲線。它們的速度、方向、走的圈數可能都不一樣。

依 $t$ 增加的順序描點，曲線會沿著固定的方向畫出來。這個方向叫曲線的**定向**（orientation），用箭頭標在圖上。

:::widget polar_trace 兩個座標各走各的，合起來是曲線
右邊兩張小圖是 $x(t)$ 和 $y(t)$，左邊的紅點由它們決定。

1. 選例題 1，按播放。$x(t)$ 先減後增，$y(t)$ 一直增加，所以點先往左，再往右。
2. 打開「完整的直角座標圖形」。虛線是消去參數後的方程式畫出的全部，實線是真正走過的部分。例題 2 只有右半邊。
3. 比較「圓，走一圈」和「圓，反方向走兩圈」。畫出的點一樣，曲線不一樣。
:::

:::example ch10/10.2/1 描點畫曲線
畫出參數方程式 $x=t^2-4$、$y=\frac t2$（$-2\le t\le3$）描述的曲線。

== 步驟
- 代 $t=-2$：$x=(-2)^2-4=0,\ y=-1$ :: 起點是 $(0,-1)$。每個 $t$ 同時代進兩個式子，得到一個點。
- 代 $t=-1$ 和 $t=0$：$\left(-3,-\frac12\right),\ (-4,0)$ :: $x=1-4=-3$；$x=0-4=-4$。
- 代 $t=1$ 和 $t=2$：$\left(-3,\frac12\right),\ (0,1)$ :: $x$ 和 $t=-1$、$t=-2$ 時相同，因為 $t^2$ 不分正負。$y$ 不同。
- 代 $t=3$：$\left(5,\frac32\right)$ :: 終點。
- 依 $t=-2,-1,0,1,2,3$ 的順序連起來 :: $f$、$g$ 都連續，所以相鄰的點之間是一條不斷的曲線。
- 標箭頭：從 $(0,-1)$ 向左到 $(-4,0)$，再向右到 $\left(5,\frac32\right)$ :: 箭頭指向 $t$ 增加的方向。

== 圖形
| $t$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|---|---|
| $x$ | $0$ | $-3$ | $-4$ | $-3$ | $0$ | $5$ |
| $y$ | $-1$ | $-\frac12$ | $0$ | $\frac12$ | $1$ | $\frac32$ |

<figure data-fig="ex1" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:460px;text-align:center"><svg viewBox="0 0 420 193" role="img" aria-label="實線是曲線 C，虛線是整條拋物線 x = 4y² − 4" style="width:100%;max-width:460px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 103.0H398.0M190.6 171.0V22.0" stroke="#77716a" fill="none"/><path d="M372.4 153.2L364.5 152.5L356.7 151.9L349.0 151.3L341.4 150.6L333.8 150.0L326.4 149.3L319.1 148.7L311.9 148.1L304.8 147.4L297.8 146.8L291.0 146.1L284.2 145.5L277.5 144.8L270.9 144.2L264.4 143.6L258.0 142.9L251.7 142.3L245.5 141.6L239.5 141.0L233.5 140.3L227.6 139.7L221.8 139.1L216.2 138.4L210.6 137.8L205.1 137.1L199.8 136.5L194.5 135.9L189.3 135.2L184.3 134.6L179.3 133.9L174.4 133.3L169.7 132.6L165.0 132.0L160.5 131.4L156.0 130.7L151.7 130.1L147.4 129.4L143.3 128.8L139.2 128.2L135.3 127.5L131.5 126.9L127.7 126.2L124.1 125.6L120.5 124.9L117.1 124.3L113.8 123.7L110.5 123.0L107.4 122.4L104.4 121.7L101.5 121.1L98.6 120.5L95.9 119.8L93.3 119.2L90.8 118.5L88.4 117.9L86.1 117.2L83.8 116.6L81.7 116.0L79.7 115.3L77.8 114.7L76.0 114.0L74.3 113.4L72.7 112.8L71.2 112.1L69.8 111.5L68.5 110.8L67.3 110.2L66.2 109.5L65.2 108.9L64.3 108.3L63.6 107.6L62.9 107.0L62.3 106.3L61.8 105.7L61.4 105.1L61.2 104.4L61.0 103.8L60.9 103.1L60.9 102.5L61.1 101.8L61.3 101.2L61.6 100.6L62.1 99.9L62.6 99.3L63.2 98.6L64.0 98.0L64.8 97.4L65.8 96.7L66.8 96.1L67.9 95.4L69.2 94.8L70.5 94.1L72.0 93.5L73.5 92.9L75.2 92.2L77.0 91.6L78.8 90.9L80.8 90.3L82.8 89.7L85.0 89.0L87.3 88.4L89.6 87.7L92.1 87.1L94.7 86.4L97.4 85.8L100.1 85.2L103.0 84.5L106.0 83.9L109.1 83.2L112.3 82.6L115.5 82.0L118.9 81.3L122.4 80.7L126.0 80.0L129.7 79.4L133.5 78.7L137.4 78.1L141.4 77.5L145.5 76.8L149.7 76.2L154.0 75.5L158.4 74.9L162.9 74.2L167.5 73.6L172.2 73.0L177.0 72.3L181.9 71.7L186.9 71.0L192.1 70.4L197.3 69.8L202.6 69.1L208.0 68.5L213.5 67.8L219.2 67.2L224.9 66.5L230.7 65.9L236.7 65.3L242.7 64.6L248.8 64.0L255.1 63.3L261.4 62.7L267.8 62.1L274.4 61.4L281.0 60.8L287.8 60.1L294.6 59.5L301.6 58.8L308.6 58.2L315.8 57.6L323.0 56.9L330.4 56.3L337.8 55.6L345.4 55.0L353.1 54.4L360.8 53.7L368.7 53.1L376.7 52.4L384.7 51.8L392.9 51.1L401.2 50.5" stroke="#8d877c" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M190.6 135.4L186.5 134.9L182.6 134.4L178.7 133.9L174.9 133.3L171.1 132.8L167.4 132.3L163.7 131.8L160.2 131.3L156.7 130.8L153.2 130.3L149.8 129.8L146.5 129.3L143.2 128.8L140.0 128.3L136.9 127.8L133.8 127.3L130.8 126.8L127.9 126.3L125.0 125.8L122.2 125.2L119.4 124.7L116.7 124.2L114.1 123.7L111.5 123.2L109.0 122.7L106.6 122.2L104.2 121.7L101.9 121.2L99.7 120.7L97.5 120.2L95.4 119.7L93.3 119.2L91.3 118.7L89.4 118.2L87.5 117.7L85.7 117.1L84.0 116.6L82.3 116.1L80.7 115.6L79.1 115.1L77.6 114.6L76.2 114.1L74.9 113.6L73.6 113.1L72.3 112.6L71.2 112.1L70.0 111.6L69.0 111.1L68.0 110.6L67.1 110.1L66.2 109.6L65.5 109.1L64.7 108.5L64.1 108.0L63.5 107.5L62.9 107.0L62.4 106.5L62.0 106.0L61.7 105.5L61.4 105.0L61.2 104.5L61.0 104.0L60.9 103.5L60.9 103.0L60.9 102.5L61.0 102.0L61.2 101.5L61.4 101.0L61.7 100.4L62.0 99.9L62.4 99.4L62.9 98.9L63.5 98.4L64.1 97.9L64.7 97.4L65.5 96.9L66.2 96.4L67.1 95.9L68.0 95.4L69.0 94.9L70.0 94.4L71.2 93.9L72.3 93.4L73.6 92.9L74.9 92.3L76.2 91.8L77.6 91.3L79.1 90.8L80.7 90.3L82.3 89.8L84.0 89.3L85.7 88.8L87.5 88.3L89.4 87.8L91.3 87.3L93.3 86.8L95.4 86.3L97.5 85.8L99.7 85.3L101.9 84.8L104.2 84.3L106.6 83.7L109.0 83.2L111.5 82.7L114.1 82.2L116.7 81.7L119.4 81.2L122.2 80.7L125.0 80.2L127.9 79.7L130.8 79.2L133.8 78.7L136.9 78.2L140.0 77.7L143.2 77.2L146.5 76.7L149.8 76.2L153.2 75.6L156.7 75.1L160.2 74.6L163.7 74.1L167.4 73.6L171.1 73.1L174.9 72.6L178.7 72.1L182.6 71.6L186.5 71.1L190.6 70.6L194.6 70.1L198.8 69.6L203.0 69.1L207.3 68.6L211.6 68.1L216.0 67.6L220.5 67.0L225.0 66.5L229.6 66.0L234.2 65.5L239.0 65.0L243.7 64.5L248.6 64.0L253.5 63.5L258.4 63.0L263.5 62.5L268.6 62.0L273.7 61.5L279.0 61.0L284.2 60.5L289.6 60.0L295.0 59.5L300.5 58.9L306.0 58.4L311.6 57.9L317.3 57.4L323.0 56.9L328.8 56.4L334.7 55.9L340.6 55.4L346.6 54.9L352.6 54.4" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M121.2 125.1L134.3 132.5L136.0 122.5Z" fill="#2c3e7a"/><path d="M76.2 91.3L61.2 93.1L65.8 102.2Z" fill="#2c3e7a"/><path d="M271.4 61.7L256.8 58.0L257.9 68.2Z" fill="#2c3e7a"/><circle cx="190.6" cy="135.4" r="4.6" fill="#c0392b"/><circle cx="93.3" cy="119.2" r="4.6" fill="#c0392b"/><circle cx="60.9" cy="103.0" r="4.6" fill="#c0392b"/><circle cx="93.3" cy="86.8" r="4.6" fill="#c0392b"/><circle cx="190.6" cy="70.6" r="4.6" fill="#c0392b"/><circle cx="352.6" cy="54.4" r="4.6" fill="#c0392b"/><text x="408" y="97" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="198" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="195" y="154" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = −2</text><text x="93" y="137" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><text x="54" y="98" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">0</text><text x="93" y="78" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="198" y="86" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="353" y="44" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">t = 3</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">實線是曲線 C，虛線是整條拋物線 x = 4y² − 4</div></div></div></figure>

== 消去參數
由 $y=\frac t2$ 得 $t=2y$，代入 $x$：
$$x=(2y)^2-4=4y^2-4$$
這是開口向右、頂點 $(-4,0)$ 的拋物線。$-2\le t\le3$ 換成 $-1\le y\le\frac32$，所以曲線 $C$ 只是拋物線的一段。

== 驗算與錯法
**代回驗算。** 用 $x=4y^2-4$ 檢查：$y=\frac32$ 時 $4\cdot\frac94-4=5$；$y=-1$ 時 $4-4=0$。和表格一致。

**常見錯法一。** 依 $x$ 由小到大連點。$x=-3$ 有兩個點，會連成鋸齒。順序由 $t$ 決定，不是由 $x$ 決定。

**常見錯法二。** 畫出整條拋物線。$t=4$ 不在範圍內，所以 $(12,2)$ 不在曲線上。
:::

### 消去參數

找出圖形的直角座標方程式，叫**消去參數**（eliminating the parameter）。例題 1 的流程是：

1. 從其中一個式子解出 $t$：$t=2y$。
2. 代入另一個式子：$x=(2y)^2-4$。
3. 整理成直角座標方程式：$x=4y^2-4$。

:::warn 消去參數會讓範圍變大
直角座標方程式的圖形可能比原來的曲線大。最後一定要回到參數方程式，問兩個問題：$x$ 能取哪些值？$y$ 能取哪些值？然後把限制寫在答案裡。
:::

:::example ch10/10.2/2 消去參數後調整定義域
消去參數，畫出 $x=\frac1{\sqrt{t+1}}$、$y=\frac t{t+1}$（$t\gt-1$）的曲線，並調整直角座標方程式的定義域。

== 步驟
- $x=\frac1{\sqrt{t+1}}\Rightarrow x^2=\frac1{t+1}$ :: 選比較容易解出 $t$ 的式子。兩邊平方，先記住 $x\gt0$，因為正的平方根的倒數是正的。
- $t+1=\frac1{x^2}\Rightarrow t=\frac1{x^2}-1=\frac{1-x^2}{x^2}$ :: 兩邊取倒數，再減 $1$。
- $y=\frac t{t+1}=\frac{(1-x^2)/x^2}{1/x^2}$ :: 分子代 $t$，分母代 $t+1=\frac1{x^2}$。
- $y=1-x^2$ :: 分子分母同乘 $x^2$。
- $t\gt-1$ 時 $t+1$ 取遍 $(0,\infty)$，所以 $x$ 取遍 $(0,\infty)$ :: 回到參數方程式看 $x$ 的範圍。$t\to-1^+$ 時 $x\to\infty$，$t\to\infty$ 時 $x\to0^+$，但不會等於 $0$。
- $y=1-x^2,\quad x\gt0$ :: 答案。只有拋物線的右半邊，不含頂點 $(0,1)$。

== 圖形
<figure data-fig="ex2" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 320 338" role="img" aria-label="只有 x &gt; 0 的右半邊（實線）" style="width:100%;max-width:360px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 118.0H298.0M154.0 316.0V22.0" stroke="#77716a" fill="none"/><path d="M31.0 310.1L33.1 301.8L35.1 293.6L37.2 285.6L39.2 277.7L41.3 269.9L43.3 262.2L45.4 254.7L47.4 247.4L49.5 240.2L51.5 233.1L53.6 226.2L55.6 219.4L57.7 212.7L59.7 206.2L61.8 199.8L63.8 193.6L65.9 187.5L67.9 181.6L70.0 175.7L72.0 170.1L74.1 164.5L76.1 159.1L78.2 153.9L80.2 148.8L82.3 143.8L84.3 139.0L86.4 134.3L88.4 129.7L90.5 125.3L92.5 121.0L94.6 116.9L96.6 112.9L98.7 109.1L100.7 105.3L102.8 101.8L104.8 98.3L106.9 95.1L108.9 91.9L111.0 88.9L113.0 86.0L115.1 83.3L117.1 80.7L119.2 78.2L121.2 75.9L123.3 73.8L125.3 71.7L127.4 69.8L129.4 68.1L131.5 66.5L133.5 65.0L135.6 63.7L137.6 62.5L139.7 61.4L141.7 60.5L143.8 59.8L145.8 59.1L147.9 58.6L149.9 58.3L152.0 58.1L154.0 58.0" stroke="#8d877c" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M154.7 58.0L156.8 58.1L158.8 58.4L160.8 58.8L162.9 59.3L164.9 60.0L166.9 60.8L169.0 61.7L171.0 62.8L173.1 64.1L175.1 65.4L177.1 66.9L179.2 68.6L181.2 70.3L183.3 72.3L185.3 74.3L187.3 76.5L189.4 78.8L191.4 81.3L193.4 83.9L195.5 86.7L197.5 89.6L199.6 92.6L201.6 95.8L203.6 99.1L205.7 102.5L207.7 106.1L209.7 109.8L211.8 113.6L213.8 117.6L215.9 121.8L217.9 126.0L219.9 130.5L222.0 135.0L224.0 139.7L226.1 144.5L228.1 149.5L230.1 154.6L232.2 159.8L234.2 165.2L236.2 170.7L238.3 176.4L240.3 182.2L242.4 188.1L244.4 194.2L246.4 200.4L248.5 206.7L250.5 213.2L252.5 219.8L254.6 226.6L256.6 233.5L258.7 240.6L260.7 247.7L262.7 255.1L264.8 262.5L266.8 270.1L268.8 277.8L270.9 285.7L272.9 293.7L275.0 301.9L277.0 310.1" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M246.5 200.4L245.9 215.4L255.6 212.3Z" fill="#2c3e7a"/><path d="M194.3 84.7L197.9 99.3L206.4 93.6Z" fill="#2c3e7a"/><circle cx="214.0" cy="118.0" r="4.6" fill="#c0392b"/><circle cx="274.0" cy="298.0" r="4.6" fill="#c0392b"/><circle cx="184.0" cy="73.0" r="4.6" fill="#c0392b"/><text x="94" y="134" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−1</text><text x="308" y="112" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="161" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="222" y="110" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = 0</text><text x="266" y="302" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t = −3/4</text><text x="193" y="70" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = 3</text><text x="145" y="52" font-size="13" font-weight="600" fill="#a86b07" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">取不到</text><circle cx="154.0" cy="58.0" r="4.6" fill="#fff" stroke="#2c3e7a" stroke-width="2"/></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">只有 x &gt; 0 的右半邊（實線）</div></div></div></figure>

$t$ 增加時 $x$ 變小、$y$ 變大，所以箭頭沿著拋物線往左上走，靠近 $(0,1)$ 但到不了。

== 驗算與錯法
**代點驗算。** $t=0$：$x=1$、$y=0$，$1-1^2=0$ 正確。$t=3$：$x=\frac12$、$y=\frac34$，$1-\frac14=\frac34$ 正確。$t=-\frac34$：$x=2$、$y=\frac{-3/4}{1/4}=-3$，$1-4=-3$ 正確。

**常見錯法。** 只寫 $y=1-x^2$。它的定義域是所有實數，會多出左半邊。例如 $(-1,0)$ 滿足 $y=1-x^2$，但 $\frac1{\sqrt{t+1}}=-1$ 無解。
:::

參數不一定是時間，也可以是角度。遇到 $\cos$ 和 $\sin$，不用解出 $\theta$，直接用恆等式消掉。

:::example ch10/10.2/3 用三角恆等式消去參數 [fold]
消去參數，畫出 $x=3\cos\theta$、$y=4\sin\theta$（$0\le\theta\le2\pi$）的曲線。

== 步驟
- $\cos\theta=\frac x3,\quad\sin\theta=\frac y4$ :: 各自解出 $\cos\theta$ 和 $\sin\theta$，不必解出 $\theta$。
- $\cos^2\theta+\sin^2\theta=1$ :: 這個恆等式同時含有兩者，而且不含別的東西。
- $\frac{x^2}9+\frac{y^2}{16}=1$ :: 代入，$\theta$ 就消失了。這是中心在原點的橢圓。
- 頂點 $(0,\pm4)$，短軸端點 $(\pm3,0)$ :: $16\gt9$，長軸在 $y$ 方向。
- $\theta=0:(3,0)$；$\theta=\frac\pi2:(0,4)$ :: 看方向。從正 $x$ 軸往上走，是逆時針。
- $\theta$ 從 $0$ 到 $2\pi$，剛好走一圈 :: $x$ 走遍 $[-3,3]$、$y$ 走遍 $[-4,4]$，所以橢圓不用再加限制。

== 圖形
<figure data-fig="ex3" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 340" role="img" aria-label="逆時針走一圈" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 171.5H278.0M143.9 318.0V22.0" stroke="#77716a" fill="none"/><path d="M235.3 171.5L235.3 166.7L235.1 161.9L234.7 157.2L234.2 152.4L233.6 147.7L232.8 143.0L231.9 138.4L230.9 133.8L229.7 129.3L228.4 124.8L226.9 120.4L225.4 116.1L223.7 111.9L221.9 107.7L219.9 103.7L217.9 99.8L215.7 96.0L213.4 92.3L211.0 88.7L208.6 85.2L206.0 81.9L203.3 78.7L200.5 75.7L197.6 72.8L194.7 70.0L191.7 67.5L188.6 65.0L185.4 62.8L182.2 60.7L178.9 58.8L175.5 57.0L172.2 55.4L168.7 54.0L165.2 52.8L161.7 51.8L158.2 51.0L154.7 50.3L151.1 49.8L147.5 49.6L143.9 49.5L140.3 49.6L136.7 49.8L133.2 50.3L129.6 51.0L126.1 51.8L122.6 52.8L119.1 54.0L115.7 55.4L112.3 57.0L108.9 58.8L105.6 60.7L102.4 62.8L99.2 65.0L96.1 67.5L93.1 70.0L90.2 72.8L87.3 75.7L84.5 78.7L81.8 81.9L79.3 85.2L76.8 88.7L74.4 92.3L72.1 96.0L69.9 99.8L67.9 103.7L65.9 107.7L64.1 111.9L62.4 116.1L60.9 120.4L59.4 124.8L58.1 129.3L57.0 133.8L55.9 138.4L55.0 143.0L54.2 147.7L53.6 152.4L53.1 157.2L52.8 161.9L52.5 166.7L52.5 171.5L52.5 176.3L52.8 181.1L53.1 185.9L53.6 190.6L54.2 195.3L55.0 200.0L55.9 204.7L57.0 209.2L58.1 213.8L59.4 218.2L60.9 222.6L62.4 226.9L64.1 231.2L65.9 235.3L67.9 239.3L69.9 243.3L72.1 247.1L74.4 250.8L76.8 254.4L79.3 257.8L81.8 261.2L84.5 264.3L87.3 267.4L90.2 270.3L93.1 273.0L96.1 275.6L99.2 278.0L102.4 280.3L105.6 282.4L108.9 284.3L112.3 286.0L115.7 287.6L119.1 289.0L122.6 290.2L126.1 291.2L129.6 292.1L133.2 292.7L136.7 293.2L140.3 293.5L143.9 293.6L147.5 293.5L151.1 293.2L154.7 292.7L158.2 292.1L161.7 291.2L165.2 290.2L168.7 289.0L172.2 287.6L175.5 286.0L178.9 284.3L182.2 282.4L185.4 280.3L188.6 278.0L191.7 275.6L194.7 273.0L197.6 270.3L200.5 267.4L203.3 264.3L206.0 261.2L208.6 257.8L211.0 254.4L213.4 250.8L215.7 247.1L217.9 243.3L219.9 239.3L221.9 235.3L223.7 231.2L225.4 226.9L226.9 222.6L228.4 218.2L229.7 213.8L230.9 209.2L231.9 204.7L232.8 200.0L233.6 195.3L234.2 190.6L234.7 185.9L235.1 181.1L235.3 176.3L235.3 171.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M202.7 77.6L207.3 92.0L215.4 85.7Z" fill="#2c3e7a"/><path d="M66.8 105.5L78.1 95.6L69.2 90.6Z" fill="#2c3e7a"/><path d="M97.2 276.9L90.3 263.5L83.4 270.9Z" fill="#2c3e7a"/><path d="M219.0 241.7L207.2 251.2L216.0 256.5Z" fill="#2c3e7a"/><circle cx="235.3" cy="171.5" r="4.6" fill="#c0392b"/><circle cx="143.9" cy="49.5" r="4.6" fill="#c0392b"/><text x="52" y="188" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−3</text><text x="235" y="188" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="138" y="298" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">−4</text><text x="138" y="53" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="288" y="166" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="151" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="240" y="164" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = 0</text><text x="153" y="42" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/2</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">逆時針走一圈</div></div></div></figure>

== 驗算與錯法
**代點驗算。** 取 $\theta=\frac\pi4$：$x=\frac{3}{\sqrt2}$、$y=\frac4{\sqrt2}$。$\frac{x^2}9+\frac{y^2}{16}=\frac12+\frac12=1$，正確。

**常見錯法一。** 直接寫 $x^2+y^2=3^2+4^2$。兩個係數不同，要先除掉再平方相加。

**常見錯法二。** 把 $\theta$ 當成點的方向角。$\theta=\frac\pi4$ 的點是 $\left(\frac3{\sqrt2},\frac4{\sqrt2}\right)$，斜率 $\frac43$，方向角約 $53^\circ$，不是 $45^\circ$。只有圓才會相等。
:::

:::note 同一個圖形，很多種參數式
$x=3\cos2t$、$y=4\sin2t$（$0\le t\le\pi$）畫出同一個橢圓，速度是兩倍。$x=3\sin t$、$y=4\cos t$（$0\le t\le2\pi$）也是同一個橢圓，但從 $(0,4)$ 開始順時針走。圖形不能決定唯一的參數式。
:::

### 由圖形找參數式

:::example ch10/10.2/4 同一條拋物線的兩種參數 [fold]
用下列參數各寫一組表示 $y=1-x^2$ 的參數方程式：**a.** $t=x$　**b.** 點 $(x,y)$ 處的斜率 $m=\frac{dy}{dx}$。

== 步驟
**a. $t=x$**

- $x=t$ :: 題目指定的。
- $y=1-x^2=1-t^2$ :: 代入原方程式。$t$ 可以是任何實數。

**b. $m=\frac{dy}{dx}$**

- $m=\frac{dy}{dx}=-2x$ :: 對 $y=1-x^2$ 微分。這條式子把 $m$ 和 $x$ 連起來。
- $x=-\frac m2$ :: 解出 $x$，寫成 $m$ 的函數。
- $y=1-\left(-\frac m2\right)^2=1-\frac{m^2}4$ :: 代入原方程式。平方後負號消失。

== 圖形
<figure data-fig="ex4" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 287" role="img" aria-label="a. t = x，由左往右" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 103.0H278.0M147.8 265.0V22.0" stroke="#77716a" fill="none"/><path d="M53.4 256.4L54.6 251.5L55.8 246.7L57.0 241.8L58.2 237.1L59.3 232.4L60.5 227.8L61.7 223.2L62.9 218.7L64.0 214.3L65.2 209.9L66.4 205.6L67.6 201.4L68.8 197.2L69.9 193.1L71.1 189.0L72.3 185.0L73.5 181.1L74.7 177.2L75.8 173.4L77.0 169.6L78.2 165.9L79.4 162.3L80.6 158.7L81.7 155.2L82.9 151.8L84.1 148.4L85.3 145.1L86.4 141.8L87.6 138.7L88.8 135.5L90.0 132.4L91.2 129.4L92.3 126.5L93.5 123.6L94.7 120.8L95.9 118.0L97.1 115.3L98.2 112.7L99.4 110.1L100.6 107.6L101.8 105.2L103.0 102.8L104.1 100.4L105.3 98.2L106.5 96.0L107.7 93.8L108.8 91.8L110.0 89.8L111.2 87.8L112.4 85.9L113.6 84.1L114.7 82.3L115.9 80.6L117.1 79.0L118.3 77.4L119.5 75.9L120.6 74.4L121.8 73.0L123.0 71.7L124.2 70.4L125.4 69.2L126.5 68.0L127.7 67.0L128.9 65.9L130.1 65.0L131.2 64.1L132.4 63.2L133.6 62.5L134.8 61.8L136.0 61.1L137.1 60.5L138.3 60.0L139.5 59.5L140.7 59.1L141.9 58.8L143.0 58.5L144.2 58.3L145.4 58.1L146.6 58.0L147.8 58.0L148.9 58.0L150.1 58.1L151.3 58.3L152.5 58.5L153.6 58.8L154.8 59.1L156.0 59.5L157.2 60.0L158.4 60.5L159.5 61.1L160.7 61.8L161.9 62.5L163.1 63.2L164.3 64.1L165.4 65.0L166.6 65.9L167.8 67.0L169.0 68.0L170.2 69.2L171.3 70.4L172.5 71.7L173.7 73.0L174.9 74.4L176.0 75.9L177.2 77.4L178.4 79.0L179.6 80.6L180.8 82.3L181.9 84.1L183.1 85.9L184.3 87.8L185.5 89.8L186.7 91.8L187.8 93.8L189.0 96.0L190.2 98.2L191.4 100.4L192.6 102.8L193.7 105.2L194.9 107.6L196.1 110.1L197.3 112.7L198.4 115.3L199.6 118.0L200.8 120.8L202.0 123.6L203.2 126.5L204.3 129.4L205.5 132.4L206.7 135.5L207.9 138.7L209.1 141.8L210.2 145.1L211.4 148.4L212.6 151.8L213.8 155.2L215.0 158.7L216.1 162.3L217.3 165.9L218.5 169.6L219.7 173.4L220.8 177.2L222.0 181.1L223.2 185.0L224.4 189.0L225.6 193.1L226.7 197.2L227.9 201.4L229.1 205.6L230.3 209.9L231.5 214.3L232.6 218.7L233.8 223.2L235.0 227.8L236.2 232.4L237.4 237.1L238.5 241.8L239.7 246.7L240.9 251.5L242.1 256.4" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M82.9 151.7L73.6 163.5L83.3 166.7Z" fill="#2c3e7a"/><path d="M217.6 166.8L218.0 151.8L208.3 155.0Z" fill="#2c3e7a"/><circle cx="57.9" cy="238.0" r="4.6" fill="#c0392b"/><circle cx="102.8" cy="103.0" r="4.6" fill="#c0392b"/><circle cx="147.8" cy="58.0" r="4.6" fill="#c0392b"/><circle cx="192.7" cy="103.0" r="4.6" fill="#c0392b"/><circle cx="237.6" cy="238.0" r="4.6" fill="#c0392b"/><text x="288" y="97" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="155" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="66" y="242" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = −2</text><text x="156" y="51" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = 0</text><text x="230" y="242" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t = 2</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">a. t = x，由左往右</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 287" role="img" aria-label="b. m 增加時由右往左" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 103.0H278.0M147.8 265.0V22.0" stroke="#77716a" fill="none"/><path d="M242.1 256.4L240.9 251.5L239.7 246.7L238.5 241.8L237.4 237.1L236.2 232.4L235.0 227.8L233.8 223.2L232.6 218.7L231.5 214.3L230.3 209.9L229.1 205.6L227.9 201.4L226.7 197.2L225.6 193.1L224.4 189.0L223.2 185.0L222.0 181.1L220.8 177.2L219.7 173.4L218.5 169.6L217.3 165.9L216.1 162.3L215.0 158.7L213.8 155.2L212.6 151.8L211.4 148.4L210.2 145.1L209.1 141.8L207.9 138.7L206.7 135.5L205.5 132.4L204.3 129.4L203.2 126.5L202.0 123.6L200.8 120.8L199.6 118.0L198.4 115.3L197.3 112.7L196.1 110.1L194.9 107.6L193.7 105.2L192.6 102.8L191.4 100.4L190.2 98.2L189.0 96.0L187.8 93.8L186.7 91.8L185.5 89.8L184.3 87.8L183.1 85.9L181.9 84.1L180.8 82.3L179.6 80.6L178.4 79.0L177.2 77.4L176.0 75.9L174.9 74.4L173.7 73.0L172.5 71.7L171.3 70.4L170.2 69.2L169.0 68.0L167.8 67.0L166.6 65.9L165.4 65.0L164.3 64.1L163.1 63.2L161.9 62.5L160.7 61.8L159.5 61.1L158.4 60.5L157.2 60.0L156.0 59.5L154.8 59.1L153.6 58.8L152.5 58.5L151.3 58.3L150.1 58.1L148.9 58.0L147.8 58.0L146.6 58.0L145.4 58.1L144.2 58.3L143.0 58.5L141.9 58.8L140.7 59.1L139.5 59.5L138.3 60.0L137.1 60.5L136.0 61.1L134.8 61.8L133.6 62.5L132.4 63.2L131.2 64.1L130.1 65.0L128.9 65.9L127.7 67.0L126.5 68.0L125.4 69.2L124.2 70.4L123.0 71.7L121.8 73.0L120.6 74.4L119.5 75.9L118.3 77.4L117.1 79.0L115.9 80.6L114.7 82.3L113.6 84.1L112.4 85.9L111.2 87.8L110.0 89.8L108.8 91.8L107.7 93.8L106.5 96.0L105.3 98.2L104.1 100.4L103.0 102.8L101.8 105.2L100.6 107.6L99.4 110.1L98.2 112.7L97.1 115.3L95.9 118.0L94.7 120.8L93.5 123.6L92.3 126.5L91.2 129.4L90.0 132.4L88.8 135.5L87.6 138.7L86.4 141.8L85.3 145.1L84.1 148.4L82.9 151.8L81.7 155.2L80.6 158.7L79.4 162.3L78.2 165.9L77.0 169.6L75.8 173.4L74.7 177.2L73.5 181.1L72.3 185.0L71.1 189.0L69.9 193.1L68.8 197.2L67.6 201.4L66.4 205.6L65.2 209.9L64.0 214.3L62.9 218.7L61.7 223.2L60.5 227.8L59.3 232.4L58.2 237.1L57.0 241.8L55.8 246.7L54.6 251.5L53.4 256.4" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M212.6 151.7L212.2 166.7L221.9 163.5Z" fill="#2c3e7a"/><path d="M77.9 166.8L87.2 155.0L77.5 151.8Z" fill="#2c3e7a"/><circle cx="237.6" cy="238.0" r="4.6" fill="#c0392b"/><circle cx="192.7" cy="103.0" r="4.6" fill="#c0392b"/><circle cx="147.8" cy="58.0" r="4.6" fill="#c0392b"/><circle cx="102.8" cy="103.0" r="4.6" fill="#c0392b"/><circle cx="57.9" cy="238.0" r="4.6" fill="#c0392b"/><text x="288" y="97" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="155" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="66" y="242" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">m = 4</text><text x="96" y="96" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">m = 2</text><text x="156" y="51" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">m = 0</text><text x="200" y="96" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">m = −2</text><text x="230" y="242" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">m = −4</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">b. m 增加時由右往左</div></div></div></figure>

兩組畫出相同的點，方向卻相反。a 的 $t$ 增加時 $x$ 增加；b 的 $m$ 增加時 $x=-\frac m2$ 減少。

== 驗算與錯法
**代點驗算 b。** $m=4$：$x=-2$、$y=1-4=-3$。$(-2,-3)$ 在 $y=1-x^2$ 上，而且那裡的斜率是 $-2(-2)=4$，正是 $m$。

**常見錯法。** b 寫成 $x=m$、$y=1-m^2$。這組式子畫出的圖形沒錯，但 $m$ 不是斜率，沒有照題目的指定。
:::

### 擺線

:::predict 腳踏車輪胎上黏一顆小石子，車子直線前進。小石子的軌跡會不會出現往後退的部分？
不會。小石子隨輪子轉，也隨車子前進。它碰到地面那一瞬間，兩個速度剛好抵消，速度是 $0$，但不會變成負的。軌跡會在地面留下尖點。火車輪的凸緣超出鐵軌，那裡的點才會往後走，見下面的互動。
:::

:::example ch10/10.2/5 擺線的參數方程式
半徑 $a$ 的圓沿直線滾動，圓周上一點 $P$ 畫出的曲線叫**擺線**（cycloid）。求它的參數方程式。

<figure data-fig="cyc" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:520px;text-align:center"><svg viewBox="0 0 460 213" role="img" aria-label="綠色線段 OD 的長度等於滾過的弧長 aθ" style="width:100%;max-width:500px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 166.1H438.0M49.7 191.0V22.0" stroke="#77716a" fill="none"/><path d="M49.7 166.1L49.7 166.0L49.7 165.9L49.8 165.6L49.8 165.3L49.8 164.9L49.9 164.4L50.0 163.7L50.1 163.0L50.2 162.3L50.4 161.4L50.6 160.4L50.9 159.3L51.2 158.2L51.5 157.0L51.9 155.7L52.4 154.3L52.9 152.9L53.5 151.3L54.1 149.7L54.8 148.1L55.6 146.4L56.5 144.6L57.4 142.7L58.4 140.8L59.5 138.9L60.7 136.9L61.9 134.8L63.2 132.7L64.7 130.6L66.2 128.5L67.8 126.3L69.5 124.1L71.3 121.8L73.2 119.6L75.1 117.3L77.2 115.0L79.4 112.7L81.6 110.4L84.0 108.1L86.5 105.8L89.0 103.5L91.6 101.3L94.4 99.0L97.2 96.8L100.1 94.6L103.1 92.4L106.3 90.2L109.4 88.1L112.7 86.0L116.1 84.0L119.5 82.0L123.1 80.1L126.7 78.2L130.4 76.3L134.1 74.6L138.0 72.9L141.9 71.2L145.8 69.6L149.9 68.1L154.0 66.7L158.1 65.3L162.3 64.0L166.6 62.8L170.9 61.7L175.2 60.7L179.6 59.7L184.1 58.9L188.5 58.1L193.0 57.4L197.5 56.8L202.1 56.3L206.6 55.9L211.2 55.6L215.8 55.4L220.4 55.3L225.0 55.2L229.6 55.3L234.2 55.5L238.8 55.7L243.4 56.1L247.9 56.5L252.4 57.1L257.0 57.7L261.4 58.4L265.9 59.2L270.3 60.1L274.7 61.1L279.0 62.2L283.3 63.4L287.5 64.6L291.7 65.9L295.8 67.3L299.9 68.8L303.9 70.3L307.9 71.9L311.7 73.6L315.5 75.3L319.3 77.1L322.9 79.0L326.5 80.9L330.0 82.9L333.4 84.9L336.7 86.9L340.0 89.0L343.1 91.2L346.2 93.3L349.1 95.5L352.0 97.8L354.8 100.0L357.5 102.3L360.1 104.5L362.6 106.8L365.0 109.1L367.3 111.4L369.6 113.7L371.7 116.0L373.7 118.3L375.6 120.6L377.5 122.8L379.2 125.0L380.9 127.2L382.5 129.4L383.9 131.6L385.3 133.7L386.6 135.7L387.8 137.8L389.0 139.7L390.0 141.7L391.0 143.6L391.9 145.4L392.7 147.1L393.5 148.8L394.2 150.5L394.8 152.0L395.3 153.5L395.8 154.9L396.2 156.3L396.6 157.5L397.0 158.7L397.2 159.8L397.5 160.8L397.7 161.8L397.8 162.6L398.0 163.4L398.1 164.0L398.1 164.6L398.2 165.1L398.2 165.5L398.2 165.8L398.2 166.0L398.2 166.1L398.2 166.1L398.2 166.0L398.3 165.8L398.3 165.5L398.3 165.1L398.3 164.7L398.4 164.1L398.5 163.4L398.6 162.7" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M216.1 110.7L216.0 106.8L215.6 102.9L214.9 99.1L214.0 95.4L212.8 91.7L211.3 88.1L209.6 84.6L207.7 81.3L205.5 78.1L203.2 75.0L200.6 72.2L197.8 69.5L194.8 67.0L191.7 64.7L188.4 62.7L185.0 60.9L181.4 59.3L177.8 58.0L174.1 56.9L170.3 56.1L166.5 55.5L162.6 55.3L158.7 55.3L154.9 55.5L151.0 56.1L147.2 56.9L143.5 58.0L139.9 59.3L136.4 60.9L132.9 62.7L129.7 64.7L126.5 67.0L123.6 69.5L120.8 72.2L118.2 75.0L115.8 78.1L113.6 81.3L111.7 84.6L110.0 88.1L108.5 91.7L107.3 95.4L106.4 99.1L105.7 102.9L105.3 106.8L105.2 110.7L105.3 114.5L105.7 118.4L106.4 122.2L107.3 125.9L108.5 129.6L110.0 133.2L111.7 136.7L113.6 140.0L115.8 143.2L118.2 146.3L120.8 149.1L123.6 151.8L126.5 154.3L129.7 156.6L132.9 158.6L136.4 160.5L139.9 162.0L143.5 163.4L147.2 164.4L151.0 165.2L154.9 165.8L158.7 166.0L162.6 166.0L166.5 165.8L170.3 165.2L174.1 164.4L177.8 163.4L181.4 162.0L185.0 160.5L188.4 158.6L191.7 156.6L194.8 154.3L197.8 151.8L200.6 149.1L203.2 146.3L205.5 143.2L207.7 140.0L209.6 136.7L211.3 133.2L212.8 129.6L214.0 125.9L214.9 122.2L215.6 118.4L216.0 114.5L216.1 110.7" stroke="#8d877c" stroke-width="1.8" fill="none"/><path d="M110.2 110.7L160.7 110.7" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M110.2 87.6L110.2 110.7" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M110.2 110.7L110.2 166.1" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M160.7 110.7L160.7 166.1" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M49.7 166.1L160.7 166.1" stroke="#1a6b4a" stroke-width="5" fill="none"/><path d="M110.2 87.6L160.7 110.7" stroke="#1a1a2e" stroke-width="1.6" fill="none"/><circle cx="110.2" cy="87.6" r="4.6" fill="#c0392b"/><circle cx="160.7" cy="110.7" r="4.6" fill="#1a1a2e"/><text x="448" y="160" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="57" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="103" y="83" font-size="15" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">P</text><text x="169" y="116" font-size="15" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">C</text><text x="103" y="116" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">A</text><text x="110" y="183" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">B</text><text x="161" y="183" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">D</text><text x="45" y="182" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">O</text><text x="82" y="157" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">OD = aθ</text><text x="230" y="47" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(πa, 2a)</text><text x="398" y="183" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2πa</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">綠色線段 OD 的長度等於滾過的弧長 aθ</div></div></div></figure>

== 步驟
**設定**

- 參數 $\theta$：圓轉過的角度。$\theta=0$ 時 $P$ 在原點 :: 用角度當參數最自然，因為圓心的位置和 $P$ 的方向都由它決定。
- $C$ 是圓心，$D$ 是圓和地面的接觸點，$A$ 是 $P$ 正下方（或正上方）高度為 $a$ 的點，$B$ 是 $P$ 在地面上的投影 :: 也就是圖上的四個字母。要找的是 $x=\overline{OB}$、$y=\overline{BA}+\overline{AP}$。
- $\angle APC=180^\circ-\theta$ :: 圖中 $\theta$ 在 $90^\circ$ 和 $180^\circ$ 之間。$\angle PCD=\theta$，而 $PA$ 平行 $CD$，同側內角互補。

**三角形 $APC$**

- $\sin\theta=\sin(180^\circ-\theta)=\frac{\overline{AC}}a=\frac{\overline{BD}}a$ :: $\overline{PC}=a$ 是斜邊，$\overline{AC}$ 是 $\angle APC$ 的對邊，而且 $\overline{AC}=\overline{BD}$。
- $\overline{BD}=a\sin\theta$ :: 移項。
- $\cos\theta=-\cos(180^\circ-\theta)=-\frac{\overline{AP}}a$ :: $\overline{AP}$ 是鄰邊。
- $\overline{AP}=-a\cos\theta$ :: 這時 $\cos\theta\lt0$，所以長度是正的。

**滾動不打滑**

- $\overline{OD}=\overset{\frown}{PD}=a\theta$ :: 滾過的地面長度等於滾過的弧長。這是整題的關鍵條件，$\theta$ 要用弧度。

**組合**

- $x=\overline{OD}-\overline{BD}=a\theta-a\sin\theta$ :: $B$ 在 $D$ 的左邊。
- $y=\overline{BA}+\overline{AP}=a-a\cos\theta$ :: $\overline{BA}=\overline{DC}=a$。
- $x=a(\theta-\sin\theta),\quad y=a(1-\cos\theta)$ :: 圖中只畫了一種位置，但用向量推導可以得到所有 $\theta$ 都成立（見下一個分頁）。

== 用向量再推一次
不靠圖的位置：圓心在 $(a\theta,\ a)$。從圓心看 $P$，一開始在正下方，也就是 $(0,-a)$。圓往右滾，$P$ 相對圓心順時針轉 $\theta$，變成 $(-a\sin\theta,\ -a\cos\theta)$。相加：
$$(x,y)=(a\theta-a\sin\theta,\ a-a\cos\theta)$$
每個 $\theta$ 都成立，結果相同。

== 驗算與錯法
**代特殊角。** $\theta=0$：$(0,0)$，在原點。$\theta=\pi$：$(\pi a,2a)$，在最高點。$\theta=2\pi$：$(2\pi a,0)$，回到地面，前進的距離正好是一個圓周。

**常見錯法。** 把 $x$ 寫成 $a\theta$。那是圓心的 $x$ 座標。$P$ 還要加上相對圓心的 $-a\sin\theta$。
:::

:::widget polar_cycloid 讓輪子滾起來
$b$ 是畫線的點到圓心的距離，$a=1$ 是輪子的半徑。

1. $b=a$ 時是擺線。拉到 $\theta=2\pi$，看 $\frac{dx}{d\theta}$ 和 $\frac{dy}{d\theta}$ 同時變成 $0$，曲線出現尖點。
2. $b\lt a$（輪輻上的點）：$\frac{dx}{d\theta}$ 永遠是正的，曲線沒有尖點。
3. $b\gt a$（火車輪的凸緣）：輪子最低處 $\frac{dx}{d\theta}\lt0$，點往後走，曲線會打圈。10.3 的例題 3 就是這種。
:::

### 平滑曲線

擺線在 $x=2n\pi a$ 有**尖點**（cusp）。對擺線微分：
$$x'(\theta)=a-a\cos\theta,\qquad y'(\theta)=a\sin\theta$$
在 $\theta=2n\pi$，$x'=0$ 而且 $y'=0$。把 $\theta$ 當時間，兩個導數就是兩個方向的速度。兩個都是 $0$，表示點暫時停下來，之後可以突然朝另一個方向走，尖點就是這樣產生的。

:::definition 10.2（平滑曲線 Smooth curve）
設曲線 $C$ 由 $x=f(t)$、$y=g(t)$ 在區間 $I$ 上表示。若 $f'$ 和 $g'$ 在 $I$ 上連續，而且不同時為 $0$（$I$ 的端點可以例外），就說 $C$ 是**平滑**的（smooth）。若可以把 $I$ 分成有限個子區間，$C$ 在每個子區間上平滑，就說 $C$ 是**分段平滑**的（piecewise smooth）。
:::

- 擺線在 $[0,2\pi]$ 上平滑，因為停下來的地方只有端點。在 $[0,4\pi]$ 上不平滑，中間的 $2\pi$ 出了問題，但它是分段平滑的。
- **「不同時為 $0$」少了，可能有尖點。** 但不是一定有。$x=t^3$、$y=t^3$ 在 $t=0$ 兩個導數都是 $0$，圖形卻是直線 $y=x$，沒有尖點。這個條件保證平滑，不滿足時要另外檢查。

:::quiz 10.2 方向
$x=\sin t$、$y=\cos t$（$0\le t\le2\pi$）怎麼走？
- [ ] 從 $(1,0)$ 開始，逆時針一圈 :: 這是 $x=\cos t$、$y=\sin t$。這題的 $\sin$ 和 $\cos$ 對調了。
- [x] 從 $(0,1)$ 開始，順時針一圈 :: 對。$t=0$ 在 $(0,1)$，$t=\frac\pi2$ 在 $(1,0)$，從頂端往右走，是順時針。
- [ ] 從 $(0,1)$ 開始，逆時針一圈 :: 起點對了。再代 $t=\frac\pi2$ 得 $(1,0)$，在右邊，所以是順時針。
- [ ] 從 $(1,0)$ 開始，順時針一圈 :: 代 $t=0$：$x=0$、$y=1$，起點不是 $(1,0)$。
:::

:::quiz 10.2 範圍
$x=e^t$、$y=e^{2t}$（$t$ 為任意實數）消去參數，正確答案是哪一個？
- [ ] $y=x^2$ :: 式子對，但漏了範圍。$e^t$ 永遠是正的，左半邊取不到。
- [ ] $y=x^2,\ x\ge0$ :: 差一點。$e^t$ 不會等於 $0$，所以 $(0,0)$ 不在曲線上。
- [x] $y=x^2,\ x\gt0$ :: 對。$y=(e^t)^2=x^2$，而且 $x=e^t$ 取遍所有正數。
- [ ] $y=2x$ :: $e^{2t}$ 是 $e^t$ 的平方，不是兩倍。
:::

:::quiz 10.2 畫幾次
$x=\cos t$、$y=\cos^2t$（$0\le t\le2\pi$）的圖形是什麼？
- [x] $y=x^2$ 在 $-1\le x\le1$ 的一段，走過去再走回來 :: 對。$x=\cos t$ 從 $1$ 到 $-1$ 再回到 $1$，同一段走兩次。
- [ ] 整條拋物線 $y=x^2$ :: $\cos t$ 只在 $-1$ 和 $1$ 之間，拋物線走不完。
- [ ] $y=x^2$ 在 $0\le x\le1$ 的一段 :: $\cos t$ 可以是負的，$t=\pi$ 時 $x=-1$。
- [ ] 圓 $x^2+y^2=1$ :: 第二個式子是 $\cos^2t$，不是 $\sin t$，不能用平方和。
:::

:::quiz 10.2 平滑
$x=t^2$、$y=t^3$（$-1\le t\le1$）平滑嗎？
- [ ] 平滑，因為兩個函數都可以微分 :: 可以微分還不夠，還要兩個導數不同時為 $0$。
- [ ] 平滑，因為 $y'=3t^2$ 只在一點是 $0$ :: 只要有一個內部的點讓兩個導數同時是 $0$，就不符合定義。
- [ ] 不平滑，因為 $x'=2t$ 有時是負的 :: 負的導數只表示往左走，和平滑無關。
- [x] 不平滑，$t=0$ 時 $x'=0$ 而且 $y'=0$ :: 對。曲線在原點有尖點：先往左走到原點，再折回右邊。
:::

## 參數方程式的微積分 {#s103 10.3}

:::why
五軸水刀切割曲線時，噴嘴要一直對準前進方向，否則切面會斜。控制器知道的是 $x(t)$ 和 $y(t)$，要即時算出每個時刻的切線方向。它沒有 $y=f(x)$ 可以微分，曲線甚至可能繞回來和自己交叉。

同樣的資料還能算出切割路徑多長，也就知道要花多少時間、多少磨料。這一節把第 2 章的斜率和第 7 章的弧長、旋轉曲面面積，改寫成只用 $x(t)$、$y(t)$ 的公式。
:::

:::video 10.3
:::

### 斜率

拋射體 $x=24\sqrt2\,t$、$y=-16t^2+24\sqrt2\,t$（英尺、秒）以 $45^\circ$ 射出。飛了 $t$ 秒之後，它朝哪個方向？設方向角是 $\theta$，要求的是 $\tan\theta=\frac{dy}{dx}$，但手上只有 $\frac{dx}{dt}$ 和 $\frac{dy}{dt}$。

很短的時間 $\Delta t$ 內，水平走 $\Delta x$，鉛直走 $\Delta y$。割線斜率可以寫成
$$\frac{\Delta y}{\Delta x}=\frac{\Delta y/\Delta t}{\Delta x/\Delta t}$$
讓 $\Delta t\to0$，右邊變成兩個速度的比。

:::theorem 10.7（參數式的導數 Parametric form of the derivative）
若平滑曲線 $C$ 由 $x=f(t)$、$y=g(t)$ 表示，則 $C$ 在 $(x,y)$ 的斜率是
$$\frac{dy}{dx}=\frac{dy/dt}{dx/dt},\qquad\frac{dx}{dt}\ne0$$
:::

:::proof 為什麼需要 $\frac{dx}{dt}\ne0$
$f'(t)\ne0$ 而且 $f'$ 連續，所以在 $t$ 附近 $f'$ 不變號，$f$ 嚴格遞增或嚴格遞減。因此 $\Delta t\ne0$ 時 $\Delta x=f(t+\Delta t)-f(t)\ne0$，可以放心除。又因為 $f$ 連續，$\Delta t\to0$ 時 $\Delta x\to0$，所以
$$\frac{dy}{dx}=\lim_{\Delta x\to0}\frac{\Delta y}{\Delta x}=\lim_{\Delta t\to0}\frac{[g(t+\Delta t)-g(t)]/\Delta t}{[f(t+\Delta t)-f(t)]/\Delta t}=\frac{g'(t)}{f'(t)}$$
也可以看成連鎖律 $\frac{dy}{dt}=\frac{dy}{dx}\cdot\frac{dx}{dt}$，兩邊除以 $\frac{dx}{dt}$。
:::

回到拋射體：
$$\tan\theta=\frac{dy}{dx}=\frac{24\sqrt2-32t}{24\sqrt2}=1-\frac{2\sqrt2}3t$$
$t=0$ 時斜率是 $1$，方向角 $45^\circ$，和題目一致。$t=1$ 時斜率約 $0.057$，方向角約 $3.3^\circ$，幾乎水平。

:::example ch10/10.3/1 圓的斜率 [fold]
曲線 $x=\sin t$、$y=\cos t$，求 $\frac{dy}{dx}$。

== 步驟
- $\frac{dx}{dt}=\cos t,\quad\frac{dy}{dt}=-\sin t$ :: 兩個式子分別對 $t$ 微分。
- $\frac{dy}{dx}=\frac{dy/dt}{dx/dt}=\frac{-\sin t}{\cos t}$ :: 定理 10.7。$y$ 的導數在分子。
- $=-\tan t,\quad\cos t\ne0$ :: 化簡，並記下分母不能是 $0$。

== 改用直角座標
$x^2+y^2=1$ 是單位圓。隱微分：$2x+2y\frac{dy}{dx}=0$，$\frac{dy}{dx}=-\frac xy=-\frac{\sin t}{\cos t}=-\tan t$，相同。

$\cos t=0$ 時點在 $(\pm1,0)$，圓在那裡的切線是鉛直的，斜率本來就不存在。

== 驗算與錯法
**代點驗算。** $t=\frac\pi4$ 是點 $\left(\frac{\sqrt2}2,\frac{\sqrt2}2\right)$。半徑的斜率是 $1$，切線和半徑垂直，斜率應該是 $-1$。$-\tan\frac\pi4=-1$，正確。

**常見錯法。** 上下顛倒，寫成 $\frac{dx/dt}{dy/dt}=-\cot t$。把 $\frac{dy}{dx}$ 念成「$y$ 對 $x$」，$y$ 在上面。
:::

### 二階導數

$\frac{dy}{dx}$ 也是 $t$ 的函數，所以可以把定理 10.7 再用一次，把 $y$ 換成 $\frac{dy}{dx}$：
$$\frac{d^2y}{dx^2}=\frac d{dx}\left[\frac{dy}{dx}\right]=\frac{\dfrac d{dt}\left[\dfrac{dy}{dx}\right]}{dx/dt}$$

三階也一樣，對 $\frac{d^2y}{dx^2}$ 再做一次。以例題 1 的曲線為例：
$$\frac{d^2y}{dx^2}=\frac{\frac d{dt}(-\tan t)}{\cos t}=\frac{-\sec^2t}{\cos t}=-\sec^3t$$
$$\frac{d^3y}{dx^3}=\frac{\frac d{dt}(-\sec^3t)}{\cos t}=\frac{-3\sec^2t\,(\sec t\tan t)}{\cos t}=-3\sec^4t\tan t$$

:::warn 二階導數不是 $\frac{d^2y/dt^2}{d^2x/dt^2}$
同一條曲線，$\frac{d^2y/dt^2}{d^2x/dt^2}=\frac{-\cos t}{-\sin t}=\cot t$，和 $-\sec^3t$ 完全不同。在圓的上半部（$\cos t\gt0$）曲線凹向下，$-\sec^3t\lt0$ 符合；$\cot t$ 卻有正有負。

記法：**先算出 $\frac{dy}{dx}$，對 $t$ 微分，再除以一次 $\frac{dx}{dt}$。** 最後那一次除法最容易忘。
:::

:::example ch10/10.3/2 斜率與凹向
曲線 $x=\sqrt t$、$y=\frac14(t^2-4)$（$t\ge0$），求在點 $(2,3)$ 的斜率與凹向。

== 步驟
**找 $t$**

- $\sqrt t=2\Rightarrow t=4$ :: 題目給的是點，公式要的是 $t$。
- $y=\frac14(16-4)=3$ :: 用 $y$ 確認，$t=4$ 真的是 $(2,3)$。

**斜率**

- $\frac{dx}{dt}=\frac12t^{-1/2},\quad\frac{dy}{dt}=\frac14\cdot2t=\frac12t$ :: 冪次法則。
- $\frac{dy}{dx}=\frac{\frac12t}{\frac12t^{-1/2}}=t^{1-(-1/2)}=t^{3/2}$ :: 定理 10.7。相除時指數相減。
- 在 $t=4$：$4^{3/2}=(\sqrt4)^3=8$ :: 斜率是 $8$。

**凹向**

- $\frac d{dt}\left[\frac{dy}{dx}\right]=\frac d{dt}\left[t^{3/2}\right]=\frac32t^{1/2}$ :: 先對 $t$ 微分。
- $\frac{d^2y}{dx^2}=\frac{\frac32t^{1/2}}{\frac12t^{-1/2}}=3t$ :: 再除以 $\frac{dx}{dt}$。$t^{1/2}\cdot t^{1/2}=t$。
- 在 $t=4$：$\frac{d^2y}{dx^2}=12\gt0$ :: 二階導數是正的，在 $(2,3)$ 凹向上。

== 圖形
<figure data-fig="ex32" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 300 300" role="img" aria-label="切線（綠）在曲線下方，凹向上（兩軸單位不同）" style="width:100%;max-width:340px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 206.7H278.0M81.1 278.0V22.0" stroke="#77716a" fill="none"/><path d="M81.1 248.6L83.4 248.6L85.7 248.6L88.1 248.6L90.4 248.6L92.7 248.6L95.1 248.6L97.4 248.6L99.7 248.6L102.0 248.5L104.4 248.5L106.7 248.4L109.0 248.3L111.4 248.1L113.7 248.0L116.0 247.8L118.4 247.5L120.7 247.2L123.0 246.9L125.4 246.5L127.7 246.0L130.0 245.4L132.3 244.7L134.7 244.0L137.0 243.1L139.3 242.1L141.7 241.0L144.0 239.8L146.3 238.4L148.7 236.8L151.0 235.1L153.3 233.2L155.6 231.2L158.0 228.9L160.3 226.4L162.6 223.6L165.0 220.6L167.3 217.4L169.6 213.9L172.0 210.1L174.3 206.0L176.6 201.5L178.9 196.8L181.3 191.7L183.6 186.2L185.9 180.3L188.3 174.0L190.6 167.3L192.9 160.2L195.3 152.6L197.6 144.5L199.9 135.9L202.3 126.8L204.6 117.1L206.9 106.9L209.2 96.1L211.6 84.7L213.9 72.7L216.2 60.1L218.6 46.7L220.9 32.7" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M176.3 265.4L222.2 30.4" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><circle cx="212.4" cy="80.8" r="4.6" fill="#c0392b"/><circle cx="81.1" cy="248.6" r="4.6" fill="#c0392b"/><text x="147" y="223" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="75" y="169" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="75" y="85" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="288" y="201" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="88" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="203" y="79" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">(2, 3)，t = 4</text><text x="196" y="221" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">斜率 8</text><text x="74" y="253" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t = 0</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">切線（綠）在曲線下方，凹向上（兩軸單位不同）</div></div></div></figure>

== 驗算與錯法
**換方法驗算。** $x=\sqrt t$ 給出 $t=x^2$，所以 $y=\frac14(x^4-4)$，$x\ge0$。$y'=x^3$，$y''=3x^2$。在 $x=2$，$y'=8$、$y''=12$，相同。

**常見錯法一。** 用 $\frac{d^2y/dt^2}{d^2x/dt^2}$：分子 $\frac12$，分母 $-\frac14t^{-3/2}=-\frac1{32}$，得到 $-16$。連正負號都錯，會判斷成凹向下。

**常見錯法二。** 忘記最後除以 $\frac{dx}{dt}$，得到 $\frac32\cdot2=3$。這次符號對，是因為 $\frac{dx}{dt}\gt0$，數值還是錯的。

**常見錯法三。** 把 $x=2$ 當成 $t=2$ 代入。
:::

### 水平切線、鉛直切線、兩者都是 0

:::note 三種情況
設在 $t=t_0$：

1. $\frac{dy}{dt}=0$ 而 $\frac{dx}{dt}\ne0$：曲線在 $(f(t_0),g(t_0))$ 有**水平切線**。只剩水平方向的速度。
2. $\frac{dx}{dt}=0$ 而 $\frac{dy}{dt}\ne0$：有**鉛直切線**。只剩鉛直方向的速度。
3. **兩個都是 $0$：不能下結論。** 要另外算 $\lim_{t\to t_0}\frac{dy}{dx}$，或直接看圖。
:::

第三種情況什麼都可能發生，三條曲線在 $t=0$ 的兩個導數都是 $0$：

| 曲線 | $\frac{dy}{dx}$ | $t\to0$ 時 | 圖形 |
|---|---|---|---|
| $x=t^3,\ y=t^3$ | $\frac{3t^2}{3t^2}=1$ | $1$ | 直線 $y=x$，沒有尖點 |
| $x=t^2,\ y=t^3$ | $\frac{3t^2}{2t}=\frac32t$ | $0$ | 尖點，切線水平 |
| 擺線 | $\frac{\sin t}{1-\cos t}=\cot\frac t2$ | $\pm\infty$ | 尖點，切線鉛直 |

擺線那一格用了 $\sin t=2\sin\frac t2\cos\frac t2$ 和 $1-\cos t=2\sin^2\frac t2$。

:::widget polar_tangent 兩個速度決定切線方向
藍箭頭是 $\frac{dx}{dt}$，棕箭頭是 $\frac{dy}{dt}$，合起來的方向就是綠色切線。

1. 選「長幅擺線」，按「跳到水平切線」和「跳到鉛直切線」，看哪一支箭頭消失。
2. 同一條曲線，拉到 $t=\pm\frac\pi2$，點都在 $(0,2)$，切線不同。這就是例題 3。
3. 選擺線或心臟線，按「跳到兩個都是 0」。兩支箭頭都不見，公式是 $\frac00$，要改看左右兩側的斜率往哪裡去。
4. 注意 $\frac{d^2y}{dx^2}$ 的正負和曲線彎的方向。
:::

:::example ch10/10.3/3 同一點有兩條切線
長幅擺線（prolate cycloid）$x=2t-\pi\sin t$、$y=2-\pi\cos t$ 在 $(0,2)$ 和自己相交。求這一點的兩條切線方程式。

== 步驟
**找出通過 $(0,2)$ 的 $t$**

- $2-\pi\cos t=2\Rightarrow\cos t=0$ :: 先用 $y=2$，因為它比較容易解。得 $t=\pm\frac\pi2,\pm\frac{3\pi}2,\dots$
- $t=\frac\pi2$：$x=\pi-\pi\cdot1=0$ :: 代入 $x=2t-\pi\sin t$，符合。
- $t=-\frac\pi2$：$x=-\pi-\pi\cdot(-1)=0$ :: 也符合。
- $t=\frac{3\pi}2$：$x=3\pi+\pi=4\pi\ne0$ :: 其他解的 $x$ 都不是 $0$，所以只有 $t=\pm\frac\pi2$。

**斜率**

- $\frac{dx}{dt}=2-\pi\cos t,\quad\frac{dy}{dt}=\pi\sin t$ :: 分別微分。$-\pi\cos t$ 的導數是 $+\pi\sin t$。
- $\frac{dy}{dx}=\frac{\pi\sin t}{2-\pi\cos t}$ :: 定理 10.7。
- $t=\frac\pi2$：$\frac{\pi\cdot1}{2-0}=\frac\pi2$ :: 第一次通過的方向。
- $t=-\frac\pi2$：$\frac{\pi\cdot(-1)}{2-0}=-\frac\pi2$ :: 另一次通過的方向。

**切線方程式**

- $y-2=\frac\pi2x$ :: 點斜式，點是 $(0,2)$。對應 $t=\frac\pi2$。
- $y-2=-\frac\pi2x$ :: 對應 $t=-\frac\pi2$。

== 圖形
<figure data-fig="ex33" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 340 273" role="img" aria-label="同一點通過兩次，各有一條切線" style="width:100%;max-width:380px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 195.1H318.0M167.2 251.0V22.0" stroke="#77716a" fill="none"/><path d="M-45.1 54.5L-39.1 53.6L-33.1 52.9L-27.0 52.3L-20.9 51.9L-14.8 51.7L-8.7 51.6L-2.6 51.6L3.5 51.8L9.5 52.2L15.6 52.8L21.6 53.5L27.6 54.3L33.6 55.3L39.5 56.5L45.4 57.8L51.2 59.2L56.9 60.8L62.6 62.6L68.2 64.5L73.7 66.5L79.1 68.6L84.5 70.9L89.7 73.3L94.8 75.8L99.8 78.4L104.7 81.2L109.5 84.0L114.2 87.0L118.7 90.0L123.1 93.1L127.4 96.3L131.5 99.6L135.5 103.0L139.4 106.4L143.1 109.9L146.6 113.4L150.0 117.0L153.2 120.6L156.3 124.3L159.3 128.0L162.0 131.7L164.7 135.4L167.1 139.1L169.4 142.9L171.6 146.6L173.5 150.3L175.4 154.0L177.0 157.7L178.6 161.3L179.9 164.9L181.1 168.4L182.2 171.9L183.1 175.3L183.9 178.7L184.5 182.0L185.0 185.2L185.4 188.3L185.6 191.4L185.7 194.3L185.6 197.2L185.5 199.9L185.2 202.6L184.9 205.1L184.4 207.5L183.8 209.8L183.1 212.0L182.4 214.0L181.6 215.9L180.6 217.6L179.6 219.2L178.6 220.7L177.5 222.0L176.3 223.2L175.1 224.2L173.8 225.1L172.6 225.8L171.2 226.3L169.9 226.7L168.6 226.9L167.2 227.0L165.9 226.9L164.5 226.7L163.2 226.3L161.9 225.8L160.6 225.1L159.3 224.2L158.1 223.2L156.9 222.0L155.8 220.7L154.8 219.2L153.8 217.6L152.9 215.9L152.0 214.0L151.3 212.0L150.6 209.8L150.0 207.5L149.5 205.1L149.2 202.6L148.9 199.9L148.8 197.2L148.7 194.3L148.8 191.4L149.1 188.3L149.4 185.2L149.9 182.0L150.5 178.7L151.3 175.3L152.2 171.9L153.3 168.4L154.5 164.9L155.9 161.3L157.4 157.7L159.0 154.0L160.9 150.3L162.9 146.6L165.0 142.9L167.3 139.1L169.8 135.4L172.4 131.7L175.2 128.0L178.1 124.3L181.2 120.6L184.4 117.0L187.8 113.4L191.4 109.9L195.1 106.4L198.9 103.0L202.9 99.6L207.0 96.3L211.3 93.1L215.7 90.0L220.2 87.0L224.9 84.0L229.7 81.2L234.6 78.4L239.6 75.8L244.7 73.3L249.9 70.9L255.3 68.6L260.7 66.5L266.2 64.5L271.8 62.6L277.5 60.8L283.2 59.2L289.0 57.8L294.9 56.5L300.8 55.3L306.8 54.3L312.8 53.5L318.8 52.8L324.9 52.2L331.0 51.8L337.1 51.6L343.2 51.6L349.3 51.7L355.3 51.9L361.4 52.3L367.5 52.9L373.5 53.6L379.5 54.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M97.4 249.0L239.8 25.2" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M237.0 249.0L94.6 25.2" stroke="#8e44ad" stroke-width="2.4" fill="none"/><path d="M74.8 66.7L63.1 57.3L59.7 66.9Z" fill="#2c3e7a"/><path d="M158.6 226.6L172.4 232.4L173.0 222.3Z" fill="#2c3e7a"/><path d="M274.8 61.5L259.7 61.3L263.0 70.9Z" fill="#2c3e7a"/><circle cx="167.2" cy="139.3" r="4.6" fill="#c0392b"/><text x="328" y="189" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="174" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="181" y="144" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(0, 2)</text><text x="227" y="30" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t = π/2</text><text x="107" y="30" font-size="13" font-weight="600" fill="#8e44ad" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = −π/2</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">同一點通過兩次，各有一條切線</div></div></div></figure>

== 驗算與錯法
**對稱性驗算。** $t$ 換成 $-t$，$x$ 變號、$y$ 不變，所以曲線對 $y$ 軸對稱。兩條切線的斜率應該互為相反數，符合。

**常見錯法。** 找到 $t=\frac\pi2$ 就停下來，只寫一條切線。題目說「和自己相交」，就是告訴你有兩個 $t$。用直角座標很難處理這件事，因為在 $(0,2)$ 附近，$y$ 不是 $x$ 的函數；參數把兩次通過分開了。
:::

### 弧長

7.4 的公式是 $s=\int_{x_0}^{x_1}\sqrt{1+\left(\frac{dy}{dx}\right)^2}\,dx$。把 $\frac{dy}{dx}$ 和 $dx$ 都換成 $t$：

:::theorem 10.8（參數式的弧長 Arc length in parametric form）
設平滑曲線 $C$ 由 $x=f(t)$、$y=g(t)$ 表示，在 $a\le t\le b$ 上不和自己相交（端點可以例外），則 $C$ 在這個區間上的弧長是
$$\begin{aligned}s&=\int_a^b\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt\\&=\int_a^b\sqrt{[f'(t)]^2+[g'(t)]^2}\,dt\end{aligned}$$
:::

:::proof 從 $y=h(x)$ 的公式推出來
設 $\frac{dx}{dt}=f'(t)\gt0$，這樣 $x$ 由 $x_0$ 增加到 $x_1$ 對應 $t$ 由 $a$ 到 $b$。
$$\begin{aligned}s&=\int_{x_0}^{x_1}\sqrt{1+\left(\frac{dy/dt}{dx/dt}\right)^2}\,dx\\&=\int_a^b\sqrt{\frac{(dx/dt)^2+(dy/dt)^2}{(dx/dt)^2}}\;\frac{dx}{dt}\,dt\\&=\int_a^b\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt\end{aligned}$$
最後一步用了 $\sqrt{(dx/dt)^2}=\frac{dx}{dt}$，因為它是正的。$\frac{dx}{dt}$ 會變號的曲線，直接用折線推：每一小段長 $\sqrt{(\Delta x)^2+(\Delta y)^2}$，提出 $\Delta t$ 得到

$$\sqrt{\left(\frac{\Delta x}{\Delta t}\right)^2+\left(\frac{\Delta y}{\Delta t}\right)^2}\,\Delta t$$

加總取極限，結果相同。
:::

看成運動：根號裡是速率的平方，開根號得到速率，速率乘時間再加總就是走過的距離。所以**曲線重複描兩次，積分就算出兩倍**。定理要求「不和自己相交」，就是為了讓距離等於曲線的長度。只在幾個點交叉不會影響積分的值；整段重描才會。

:::widget polar_arc 用折線逼近弧長
1. 選外擺線，增加折線段數。折線總長一直小於 $40$，而且越來越接近。
2. 段數用 $4$：每個折點都落在尖點上，折線只剩一個正方形，嚴重低估。
3. 選「$r=\cos\theta$，$\theta$ 從 $0$ 到 $2\pi$」。圓周長是 $\pi$，折線卻逼近 $2\pi$。把終點拉回一半，就知道圓早就畫完了。
:::

圓沿直線滾動，圓周上的點畫出**擺線**（cycloid）。圓沿另一個圓的外側滾動，圓周上的點畫出**外擺線**（epicycloid）。

:::example ch10/10.3/4 外擺線的弧長
半徑 $1$ 的圓繞著半徑 $4$ 的圓外側滾動，小圓圓周上一點的軌跡是 $x=5\cos t-\cos5t$、$y=5\sin t-\sin5t$。求這一點繞大圓一圈走過的距離。

<figure data-fig="epi" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 330 320" role="img" aria-label="四個尖點把曲線分成相同的四段" style="width:100%;max-width:370px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M245.8 161.0L245.6 155.2L245.0 149.5L244.0 143.8L242.6 138.2L240.8 132.6L238.7 127.3L236.1 122.1L233.2 117.1L230.0 112.2L226.4 107.7L222.6 103.4L218.4 99.4L214.0 95.6L209.3 92.2L204.4 89.2L199.3 86.4L194.0 84.1L188.5 82.1L183.0 80.5L177.3 79.3L171.6 78.5L165.8 78.1L160.0 78.1L154.3 78.5L148.5 79.3L142.9 80.5L137.3 82.1L131.9 84.1L126.6 86.4L121.5 89.2L116.6 92.2L111.9 95.6L107.5 99.4L103.3 103.4L99.4 107.7L95.9 112.2L92.6 117.1L89.7 122.1L87.2 127.3L85.0 132.6L83.2 138.2L81.8 143.8L80.8 149.5L80.2 155.2L80.0 161.0L80.2 166.8L80.8 172.6L81.8 178.3L83.2 183.9L85.0 189.4L87.2 194.8L89.7 200.0L92.6 205.0L95.9 209.8L99.4 214.4L103.3 218.7L107.5 222.7L111.9 226.4L116.6 229.9L121.5 232.9L126.6 235.6L131.9 238.0L137.3 240.0L142.9 241.6L148.5 242.8L154.3 243.6L160.0 244.0L165.8 244.0L171.6 243.6L177.3 242.8L183.0 241.6L188.5 240.0L194.0 238.0L199.3 235.6L204.4 232.9L209.3 229.9L214.0 226.4L218.4 222.7L222.6 218.7L226.4 214.4L230.0 209.8L233.2 205.0L236.1 200.0L238.7 194.8L240.8 189.4L242.6 183.9L244.0 178.3L245.0 172.6L245.6 166.8L245.8 161.0Z" fill="#f3f0e8"/><path d="M22.0 161.0H308.0M162.9 298.0V22.0" stroke="#77716a" fill="none"/><path d="M245.8 161.0L245.6 155.2L245.0 149.5L244.0 143.8L242.6 138.2L240.8 132.6L238.7 127.3L236.1 122.1L233.2 117.1L230.0 112.2L226.4 107.7L222.6 103.4L218.4 99.4L214.0 95.6L209.3 92.2L204.4 89.2L199.3 86.4L194.0 84.1L188.5 82.1L183.0 80.5L177.3 79.3L171.6 78.5L165.8 78.1L160.0 78.1L154.3 78.5L148.5 79.3L142.9 80.5L137.3 82.1L131.9 84.1L126.6 86.4L121.5 89.2L116.6 92.2L111.9 95.6L107.5 99.4L103.3 103.4L99.4 107.7L95.9 112.2L92.6 117.1L89.7 122.1L87.2 127.3L85.0 132.6L83.2 138.2L81.8 143.8L80.8 149.5L80.2 155.2L80.0 161.0L80.2 166.8L80.8 172.6L81.8 178.3L83.2 183.9L85.0 189.4L87.2 194.8L89.7 200.0L92.6 205.0L95.9 209.8L99.4 214.4L103.3 218.7L107.5 222.7L111.9 226.4L116.6 229.9L121.5 232.9L126.6 235.6L131.9 238.0L137.3 240.0L142.9 241.6L148.5 242.8L154.3 243.6L160.0 244.0L165.8 244.0L171.6 243.6L177.3 242.8L183.0 241.6L188.5 240.0L194.0 238.0L199.3 235.6L204.4 232.9L209.3 229.9L214.0 226.4L218.4 222.7L222.6 218.7L226.4 214.4L230.0 209.8L233.2 205.0L236.1 200.0L238.7 194.8L240.8 189.4L242.6 183.9L244.0 178.3L245.0 172.6L245.6 166.8L245.8 161.0" stroke="#8d877c" stroke-width="1.5" fill="none"/><path d="M268.0 100.7L267.9 99.3L267.8 97.9L267.5 96.4L267.2 95.0L266.7 93.7L266.2 92.3L265.6 91.0L264.8 89.8L264.0 88.6L263.1 87.4L262.2 86.3L261.1 85.3L260.0 84.4L258.9 83.5L257.6 82.8L256.3 82.1L255.0 81.5L253.7 81.0L252.3 80.6L250.9 80.3L249.4 80.1L248.0 80.0L246.5 80.0L245.1 80.1L243.7 80.3L242.3 80.6L240.9 81.0L239.5 81.5L238.2 82.1L236.9 82.8L235.7 83.5L234.5 84.4L233.4 85.3L232.4 86.3L231.4 87.4L230.5 88.6L229.7 89.8L229.0 91.0L228.3 92.3L227.8 93.7L227.3 95.0L227.0 96.4L226.7 97.9L226.6 99.3L226.5 100.7L226.6 102.2L226.7 103.6L227.0 105.1L227.3 106.5L227.8 107.8L228.3 109.2L229.0 110.5L229.7 111.7L230.5 112.9L231.4 114.1L232.4 115.2L233.4 116.2L234.5 117.1L235.7 118.0L236.9 118.7L238.2 119.4L239.5 120.0L240.9 120.5L242.3 120.9L243.7 121.2L245.1 121.4L246.5 121.5L248.0 121.5L249.4 121.4L250.9 121.2L252.3 120.9L253.7 120.5L255.0 120.0L256.3 119.4L257.6 118.7L258.9 118.0L260.0 117.1L261.1 116.2L262.2 115.2L263.1 114.1L264.0 112.9L264.8 111.7L265.6 110.5L266.2 109.2L266.7 107.8L267.2 106.5L267.5 105.1L267.8 103.6L267.9 102.2L268.0 100.7" stroke="#a86b07" stroke-width="1.8" fill="none"/><path d="M245.8 161.0L245.9 161.0L246.0 161.0L246.3 161.0L246.6 160.9L247.1 160.8L247.6 160.7L248.3 160.5L249.0 160.2L249.8 159.9L250.6 159.5L251.5 159.0L252.5 158.4L253.6 157.7L254.6 156.9L255.8 156.0L256.9 155.0L258.0 153.8L259.2 152.6L260.3 151.2L261.5 149.7L262.6 148.1L263.7 146.4L264.7 144.5L265.7 142.6L266.6 140.5L267.4 138.3L268.2 136.0L268.9 133.6L269.4 131.2L269.9 128.6L270.3 126.0L270.5 123.2L270.6 120.5L270.6 117.6L270.4 114.8L270.1 111.9L269.7 108.9L269.1 106.0L268.4 103.0L267.5 100.0L266.5 97.1L265.3 94.2L264.0 91.3L262.5 88.5L260.9 85.7L259.1 83.0L257.2 80.4L255.2 77.8L253.1 75.4L250.9 73.0L248.5 70.7L246.0 68.6L243.5 66.6L240.9 64.7L238.2 63.0L235.4 61.4L232.6 59.9L229.7 58.6L226.8 57.4L223.8 56.3L220.9 55.5L217.9 54.7L215.0 54.1L212.0 53.7L209.1 53.4L206.3 53.2L203.4 53.2L200.7 53.3L198.0 53.6L195.3 53.9L192.8 54.4L190.3 55.0L187.9 55.6L185.6 56.4L183.4 57.2L181.4 58.2L179.4 59.1L177.6 60.2L175.8 61.2L174.2 62.4L172.7 63.5L171.4 64.6L170.1 65.8L169.0 67.0L168.0 68.1L167.1 69.2L166.3 70.3L165.6 71.3L165.0 72.3L164.5 73.2L164.1 74.1L163.7 74.9L163.5 75.6L163.3 76.2L163.1 76.8L163.0 77.2L163.0 77.6L162.9 77.8L162.9 78.0L162.9 78.0L162.9 78.0L162.9 77.8L162.9 77.6L162.8 77.2L162.7 76.8L162.6 76.2L162.4 75.6L162.1 74.9L161.8 74.1L161.4 73.2L160.9 72.3L160.3 71.3L159.6 70.3L158.8 69.2L157.9 68.1L156.9 67.0L155.7 65.8L154.5 64.6L153.1 63.5L151.6 62.4L150.0 61.2L148.3 60.2L146.5 59.1L144.5 58.2L142.4 57.2L140.2 56.4L138.0 55.6L135.6 55.0L133.1 54.4L130.5 53.9L127.9 53.6L125.2 53.3L122.4 53.2L119.6 53.2L116.7 53.4L113.8 53.7L110.9 54.1L107.9 54.7L105.0 55.5L102.0 56.3L99.1 57.4L96.2 58.6L93.3 59.9L90.5 61.4L87.7 63.0L85.0 64.7L82.4 66.6L79.8 68.6L77.4 70.7L75.0 73.0L72.8 75.4L70.6 77.8L68.6 80.4L66.7 83.0L65.0 85.7L63.4 88.5L61.9 91.3L60.6 94.2L59.4 97.1L58.4 100.0L57.5 103.0L56.8 106.0L56.2 108.9L55.7 111.9L55.4 114.8L55.3 117.6L55.2 120.5L55.4 123.2L55.6 126.0L55.9 128.6L56.4 131.2L57.0 133.6L57.7 136.0L58.4 138.3L59.3 140.5L60.2 142.6L61.2 144.5L62.2 146.4L63.3 148.1L64.4 149.7L65.5 151.2L66.7 152.6L67.8 153.8L69.0 155.0L70.1 156.0L71.2 156.9L72.3 157.7L73.3 158.4L74.3 159.0L75.2 159.5L76.1 159.9L76.9 160.2L77.6 160.5L78.2 160.7L78.8 160.8L79.2 160.9L79.6 161.0L79.8 161.0L80.0 161.0L80.0 161.0L80.0 161.0L79.8 161.1L79.6 161.1L79.2 161.1L78.8 161.2L78.2 161.4L77.6 161.6L76.9 161.8L76.1 162.2L75.2 162.6L74.3 163.1L73.3 163.7L72.3 164.4L71.2 165.2L70.1 166.1L69.0 167.1L67.8 168.2L66.7 169.5L65.5 170.9L64.4 172.3L63.3 174.0L62.2 175.7L61.2 177.5L60.2 179.5L59.3 181.6L58.4 183.8L57.7 186.0L57.0 188.4L56.4 190.9L55.9 193.5L55.6 196.1L55.4 198.8L55.2 201.6L55.3 204.4L55.4 207.3L55.7 210.2L56.2 213.2L56.8 216.1L57.5 219.1L58.4 222.0L59.4 225.0L60.6 227.9L61.9 230.8L63.4 233.6L65.0 236.4L66.7 239.1L68.6 241.7L70.6 244.3L72.8 246.7L75.0 249.1L77.4 251.3L79.8 253.5L82.4 255.5L85.0 257.4L87.7 259.1L90.5 260.7L93.3 262.2L96.2 263.5L99.1 264.7L102.0 265.7L105.0 266.6L107.9 267.4L110.9 267.9L113.8 268.4L116.7 268.7L119.6 268.8L122.4 268.9L125.2 268.8L127.9 268.5L130.5 268.2L133.1 267.7L135.6 267.1L138.0 266.4L140.2 265.7L142.4 264.8L144.5 263.9L146.5 262.9L148.3 261.9L150.0 260.8L151.6 259.7L153.1 258.6L154.5 257.4L155.7 256.3L156.9 255.1L157.9 254.0L158.8 252.9L159.6 251.8L160.3 250.8L160.9 249.8L161.4 248.8L161.8 248.0L162.1 247.2L162.4 246.5L162.6 245.8L162.7 245.3L162.8 244.9L162.9 244.5L162.9 244.2L162.9 244.1L162.9 244.0L162.9 244.1L162.9 244.2L163.0 244.5L163.0 244.9L163.1 245.3L163.3 245.8L163.5 246.5L163.7 247.2L164.1 248.0L164.5 248.8L165.0 249.8L165.6 250.8L166.3 251.8L167.1 252.9L168.0 254.0L169.0 255.1L170.1 256.3L171.4 257.4L172.7 258.6L174.2 259.7L175.8 260.8L177.6 261.9L179.4 262.9L181.4 263.9L183.4 264.8L185.6 265.7L187.9 266.4L190.3 267.1L192.8 267.7L195.3 268.2L198.0 268.5L200.7 268.8L203.4 268.9L206.3 268.8L209.1 268.7L212.0 268.4L215.0 267.9L217.9 267.4L220.9 266.6L223.8 265.7L226.8 264.7L229.7 263.5L232.6 262.2L235.4 260.7L238.2 259.1L240.9 257.4L243.5 255.5L246.0 253.5L248.5 251.3L250.9 249.1L253.1 246.7L255.2 244.3L257.2 241.7L259.1 239.1L260.9 236.4L262.5 233.6L264.0 230.8L265.3 227.9L266.5 225.0L267.5 222.0L268.4 219.1L269.1 216.1L269.7 213.2L270.1 210.2L270.4 207.3L270.6 204.4L270.6 201.6L270.5 198.8L270.3 196.1L269.9 193.5L269.4 190.9L268.9 188.4L268.2 186.0L267.4 183.8L266.6 181.6L265.7 179.5L264.7 177.5L263.7 175.7L262.6 174.0L261.5 172.3L260.3 170.9L259.2 169.5L258.0 168.2L256.9 167.1L255.8 166.1L254.6 165.2L253.6 164.4L252.5 163.7L251.5 163.1L250.6 162.6L249.8 162.2L249.0 161.8L248.3 161.6L247.6 161.4L247.1 161.2L246.6 161.1L246.3 161.1L246.0 161.1L245.9 161.0L245.8 161.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M247.3 100.7L268.0 101.6" stroke="#a86b07" stroke-width="2.4" fill="none"/><path d="M187.3 55.2L202.1 58.0L200.5 47.9Z" fill="#2c3e7a"/><path d="M54.9 124.3L60.8 110.4L50.6 109.8Z" fill="#2c3e7a"/><circle cx="268.0" cy="101.6" r="4.6" fill="#c0392b"/><circle cx="245.8" cy="161.0" r="4.6" fill="#1a1a2e"/><circle cx="162.9" cy="78.0" r="4.6" fill="#1a1a2e"/><circle cx="80.0" cy="161.0" r="4.6" fill="#1a1a2e"/><circle cx="162.9" cy="244.0" r="4.6" fill="#1a1a2e"/><text x="318" y="155" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="170" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="238" y="154" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">t = 0</text><text x="163" y="97" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">t = π/2</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">四個尖點把曲線分成相同的四段</div></div></div></figure>

== 步驟
**確認範圍**

- 尖點在 $t=0,\frac\pi2,\pi,\frac{3\pi}2$ :: 看圖。尖點碰到大圓，那裡兩個導數同時是 $0$。
- 只算 $0\le t\le\frac\pi2$，再乘 $4$ :: 這一段內部兩個導數不同時為 $0$，是平滑的。四段形狀相同。

**算根號裡面**

- $\frac{dx}{dt}=-5\sin t+5\sin5t$ :: $-\cos5t$ 的導數是 $+5\sin5t$。
- $\frac{dy}{dt}=5\cos t-5\cos5t$ :: 同樣用連鎖律。
- $\left(\frac{dx}{dt}\right)^2=25(\sin^2t-2\sin t\sin5t+\sin^25t)$ :: 提出 $5$，展開平方。
- $\left(\frac{dy}{dt}\right)^2=25(\cos^2t-2\cos t\cos5t+\cos^25t)$ :: 同上。
- 相加：$25\left[2-2(\cos t\cos5t+\sin t\sin5t)\right]$ :: $\sin^2+\cos^2=1$ 用了兩次，一次是 $t$，一次是 $5t$。
- $=25(2-2\cos4t)$ :: 差角公式：小括號內就是 $\cos(5t-t)$。
- $=25\cdot4\sin^22t=100\sin^22t$ :: 半角公式 $1-\cos4t=2\sin^22t$。

**積分**

- $s=4\int_0^{\pi/2}\sqrt{100\sin^22t}\,dt=4\int_0^{\pi/2}10\sin2t\,dt$ :: $0\le t\le\frac\pi2$ 時 $0\le2t\le\pi$，$\sin2t\ge0$，所以根號直接去掉。
- $=40\left[-\frac{\cos2t}2\right]_0^{\pi/2}$ :: 反導函數。
- $=40\left(\frac12+\frac12\right)=40$ :: $-\cos\pi=1$，$-\cos0=-1$。

== 為什麼先切成一段
整圈的根號是 $\sqrt{100\sin^22t}=10\lvert\sin2t\rvert$。$\sin2t$ 在第二、第四象限是負的，所以一定要有絕對值。先切成 $\left[0,\frac\pi2\right]$ 再乘 $4$，就避開了這個問題。

== 驗算與錯法
**合理性檢查。** 曲線最遠離原點 $6$。半徑 $6$ 的圓周長 $12\pi\approx37.7$。外擺線在那個圓裡面，但會凹進去再出來，$40$ 是合理的大小。大圓周長 $8\pi\approx25.1$，$40$ 比它長，也合理。

**數值驗算。** 一段用辛普森法，$n=4$，$h=\frac\pi8$：$\frac\pi{24}\left[0+4(7.071)+2(10)+4(7.071)+0\right]\approx10.02$，乘 $4$ 約 $40.1$。

**常見錯法。** 忘記絕對值，直接算 $\int_0^{2\pi}10\sin2t\,dt=0$。弧長不可能是 $0$。
:::

### 旋轉曲面的面積

:::theorem 10.9（旋轉曲面的面積 Area of a surface of revolution）
設平滑曲線 $C$ 由 $x=f(t)$、$y=g(t)$ 表示，在 $a\le t\le b$ 上不和自己相交，則 $C$ 繞座標軸旋轉所得曲面的面積 $S$ 是
1. 繞 $x$ 軸，$g(t)\ge0$：$\ S=2\pi\displaystyle\int_a^bg(t)\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt$
2. 繞 $y$ 軸，$f(t)\ge0$：$\ S=2\pi\displaystyle\int_a^bf(t)\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt$
:::

不用硬背。把根號連同 $dt$ 叫做弧長微分：
$$ds=\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt$$
曲線上長 $ds$ 的一小段繞軸轉一圈，掃出一條帶子，面積是「圓周長乘寬度」$=2\pi(\text{到軸的距離})\,ds$。繞 $x$ 軸，距離是 $y=g(t)$；繞 $y$ 軸，距離是 $x=f(t)$：
$$S=2\pi\int_a^bg(t)\,ds,\qquad S=2\pi\int_a^bf(t)\,ds$$
$g(t)\ge0$、$f(t)\ge0$ 的條件是因為距離不能是負的。

:::example ch10/10.3/5 球面的一塊 [fold]
$C$ 是圓 $x^2+y^2=9$ 上從 $(3,0)$ 到 $\left(\frac32,\frac{3\sqrt3}2\right)$ 的圓弧。求 $C$ 繞 $x$ 軸旋轉所得曲面的面積。

<figure data-fig="cap" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 280 378" role="img" aria-label="圓弧繞 x 軸轉，形成球面的一塊" style="width:100%;max-width:320px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M135.1 321.5L136.7 320.5L138.4 319.6L140.0 318.5L141.7 317.5L143.3 316.4L144.9 315.3L146.5 314.2L148.0 313.1L149.6 312.0L151.1 310.8L152.6 309.6L154.2 308.4L155.7 307.2L157.1 306.0L158.6 304.7L160.0 303.4L161.5 302.1L162.9 300.8L164.3 299.5L165.6 298.1L167.0 296.7L168.3 295.3L169.6 293.9L170.9 292.5L172.2 291.1L173.5 289.6L174.7 288.1L176.0 286.6L177.2 285.1L178.4 283.6L179.5 282.1L180.7 280.5L181.8 279.0L182.9 277.4L184.0 275.8L185.0 274.2L186.1 272.5L187.1 270.9L188.1 269.3L189.1 267.6L190.0 265.9L191.0 264.2L191.9 262.5L192.8 260.8L193.6 259.1L194.5 257.3L195.3 255.6L196.1 253.8L196.9 252.1L197.6 250.3L198.3 248.5L199.0 246.7L199.7 244.9L200.4 243.1L201.0 241.3L201.6 239.4L202.2 237.6L202.8 235.8L203.3 233.9L203.8 232.0L204.3 230.2L204.8 228.3L205.2 226.4L205.6 224.5L206.0 222.7L206.4 220.8L206.7 218.9L207.0 217.0L207.3 215.1L207.6 213.1L207.8 211.2L208.0 209.3L208.2 207.4L208.4 205.5L208.5 203.5L208.6 201.6L208.7 199.7L208.8 197.8L208.8 195.8L208.8 193.9L208.8 192.0L208.8 190.1L208.7 188.1L208.6 186.2L208.5 184.3L208.4 182.4L208.2 180.4L208.0 178.5L207.8 176.6L207.6 174.7L207.3 172.8L207.0 170.9L206.7 169.0L206.4 167.1L206.0 165.2L205.6 163.3L205.2 161.4L204.8 159.5L204.3 157.6L203.8 155.8L203.3 153.9L202.8 152.1L202.2 150.2L201.6 148.4L201.0 146.5L200.4 144.7L199.7 142.9L199.0 141.1L198.3 139.3L197.6 137.5L196.9 135.7L196.1 134.0L195.3 132.2L194.5 130.5L193.6 128.7L192.8 127.0L191.9 125.3L191.0 123.6L190.0 121.9L189.1 120.2L188.1 118.6L187.1 116.9L186.1 115.3L185.0 113.7L184.0 112.0L182.9 110.5L181.8 108.9L180.7 107.3L179.5 105.7L178.4 104.2L177.2 102.7L176.0 101.2L174.7 99.7L173.5 98.2L172.2 96.8L170.9 95.3L169.6 93.9L168.3 92.5L167.0 91.1L165.6 89.7L164.3 88.4L162.9 87.0L161.5 85.7L160.0 84.4L158.6 83.1L157.1 81.9L155.7 80.6L154.2 79.4L152.6 78.2L151.1 77.0L149.6 75.8L148.0 74.7L146.5 73.6L144.9 72.5L143.3 71.4L141.7 70.3L140.0 69.3L138.4 68.3L136.7 67.3L135.1 66.3Z" fill="#cfe5ea"/><path d="M22.0 193.9H258.0M61.3 356.0V22.0" stroke="#77716a" fill="none"/><path d="M135.1 321.5L135.9 321.0L136.7 320.5L137.6 320.1L138.4 319.6L139.2 319.0L140.0 318.5L140.9 318.0L141.7 317.5L142.5 317.0L143.3 316.4L144.1 315.9L144.9 315.3L145.7 314.8L146.5 314.2L147.2 313.7L148.0 313.1L148.8 312.6L149.6 312.0L150.4 311.4L151.1 310.8L151.9 310.2L152.6 309.6L153.4 309.0L154.2 308.4L154.9 307.8L155.7 307.2L156.4 306.6L157.1 306.0L157.9 305.3L158.6 304.7L159.3 304.1L160.0 303.4L160.7 302.8L161.5 302.1L162.2 301.5L162.9 300.8L163.6 300.1L164.3 299.5L164.9 298.8L165.6 298.1L166.3 297.4L167.0 296.7L167.7 296.0L168.3 295.3L169.0 294.6L169.6 293.9L170.3 293.2L170.9 292.5L171.6 291.8L172.2 291.1L172.9 290.3L173.5 289.6L174.1 288.9L174.7 288.1L175.4 287.4L176.0 286.6L176.6 285.9L177.2 285.1L177.8 284.4L178.4 283.6L178.9 282.8L179.5 282.1L180.1 281.3L180.7 280.5L181.2 279.7L181.8 279.0L182.3 278.2L182.9 277.4L183.4 276.6L184.0 275.8L184.5 275.0L185.0 274.2L185.6 273.4L186.1 272.5L186.6 271.7L187.1 270.9L187.6 270.1L188.1 269.3L188.6 268.4L189.1 267.6L189.6 266.8L190.0 265.9L190.5 265.1L191.0 264.2L191.4 263.4L191.9 262.5L192.3 261.7L192.8 260.8L193.2 259.9L193.6 259.1L194.0 258.2L194.5 257.3L194.9 256.5L195.3 255.6L195.7 254.7L196.1 253.8L196.5 253.0L196.9 252.1L197.2 251.2L197.6 250.3L198.0 249.4L198.3 248.5L198.7 247.6L199.0 246.7L199.4 245.8L199.7 244.9L200.0 244.0L200.4 243.1L200.7 242.2L201.0 241.3L201.3 240.4L201.6 239.4L201.9 238.5L202.2 237.6L202.5 236.7L202.8 235.8L203.0 234.8L203.3 233.9L203.6 233.0L203.8 232.0L204.1 231.1L204.3 230.2L204.5 229.2L204.8 228.3L205.0 227.4L205.2 226.4L205.4 225.5L205.6 224.5L205.8 223.6L206.0 222.7L206.2 221.7L206.4 220.8L206.5 219.8L206.7 218.9L206.9 217.9L207.0 217.0L207.2 216.0L207.3 215.1L207.4 214.1L207.6 213.1L207.7 212.2L207.8 211.2L207.9 210.3L208.0 209.3L208.1 208.4L208.2 207.4L208.3 206.4L208.4 205.5L208.5 204.5L208.5 203.5L208.6 202.6L208.6 201.6L208.7 200.7L208.7 199.7L208.8 198.7L208.8 197.8L208.8 196.8L208.8 195.8L208.8 194.9L208.8 193.9" stroke="#5a8f99" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M152.3 193.9L152.2 180.6L151.9 167.4L151.4 154.5L150.8 142.0L150.0 130.1L149.0 118.9L147.9 108.5L146.6 99.1L145.2 90.7L143.7 83.4L142.1 77.3L140.4 72.5L138.7 69.1L136.9 67.0L135.1 66.3L133.3 67.0L131.5 69.1L129.8 72.5L128.1 77.3L126.5 83.4L125.0 90.7L123.6 99.1L122.3 108.5L121.2 118.9L120.2 130.1L119.4 142.0L118.7 154.5L118.3 167.4L118.0 180.6L117.9 193.9L118.0 207.3L118.3 220.4L118.7 233.3L119.4 245.8L120.2 257.7L121.2 268.9L122.3 279.3L123.6 288.7L125.0 297.2L126.5 304.4L128.1 310.5L129.8 315.3L131.5 318.7L133.3 320.8L135.1 321.5L136.9 320.8L138.7 318.7L140.4 315.3L142.1 310.5L143.7 304.4L145.2 297.2L146.6 288.7L147.9 279.3L149.0 268.9L150.0 257.7L150.8 245.8L151.4 233.3L151.9 220.4L152.2 207.3L152.3 193.9" stroke="#5a8f99" stroke-width="1.6" fill="none"/><path d="M208.8 193.9L208.8 192.9L208.8 192.0L208.8 191.0L208.8 190.1L208.8 189.1L208.7 188.1L208.7 187.2L208.6 186.2L208.6 185.2L208.5 184.3L208.5 183.3L208.4 182.4L208.3 181.4L208.2 180.4L208.1 179.5L208.0 178.5L207.9 177.6L207.8 176.6L207.7 175.6L207.6 174.7L207.4 173.7L207.3 172.8L207.2 171.8L207.0 170.9L206.9 169.9L206.7 169.0L206.5 168.0L206.4 167.1L206.2 166.1L206.0 165.2L205.8 164.2L205.6 163.3L205.4 162.3L205.2 161.4L205.0 160.5L204.8 159.5L204.5 158.6L204.3 157.6L204.1 156.7L203.8 155.8L203.6 154.8L203.3 153.9L203.0 153.0L202.8 152.1L202.5 151.1L202.2 150.2L201.9 149.3L201.6 148.4L201.3 147.5L201.0 146.5L200.7 145.6L200.4 144.7L200.0 143.8L199.7 142.9L199.4 142.0L199.0 141.1L198.7 140.2L198.3 139.3L198.0 138.4L197.6 137.5L197.2 136.6L196.9 135.7L196.5 134.9L196.1 134.0L195.7 133.1L195.3 132.2L194.9 131.3L194.5 130.5L194.0 129.6L193.6 128.7L193.2 127.9L192.8 127.0L192.3 126.2L191.9 125.3L191.4 124.5L191.0 123.6L190.5 122.8L190.0 121.9L189.6 121.1L189.1 120.2L188.6 119.4L188.1 118.6L187.6 117.7L187.1 116.9L186.6 116.1L186.1 115.3L185.6 114.5L185.0 113.7L184.5 112.9L184.0 112.0L183.4 111.2L182.9 110.5L182.3 109.7L181.8 108.9L181.2 108.1L180.7 107.3L180.1 106.5L179.5 105.7L178.9 105.0L178.4 104.2L177.8 103.4L177.2 102.7L176.6 101.9L176.0 101.2L175.4 100.4L174.7 99.7L174.1 98.9L173.5 98.2L172.9 97.5L172.2 96.8L171.6 96.0L170.9 95.3L170.3 94.6L169.6 93.9L169.0 93.2L168.3 92.5L167.7 91.8L167.0 91.1L166.3 90.4L165.6 89.7L164.9 89.0L164.3 88.4L163.6 87.7L162.9 87.0L162.2 86.4L161.5 85.7L160.7 85.1L160.0 84.4L159.3 83.8L158.6 83.1L157.9 82.5L157.1 81.9L156.4 81.2L155.7 80.6L154.9 80.0L154.2 79.4L153.4 78.8L152.6 78.2L151.9 77.6L151.1 77.0L150.4 76.4L149.6 75.8L148.8 75.3L148.0 74.7L147.2 74.1L146.5 73.6L145.7 73.0L144.9 72.5L144.1 71.9L143.3 71.4L142.5 70.9L141.7 70.3L140.9 69.8L140.0 69.3L139.2 68.8L138.4 68.3L137.6 67.8L136.7 67.3L135.9 66.8L135.1 66.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M186.9 116.2L189.3 131.1L198.2 126.2Z" fill="#2c3e7a"/><circle cx="208.8" cy="193.9" r="4.6" fill="#c0392b"/><circle cx="135.1" cy="66.3" r="4.6" fill="#c0392b"/><text x="135" y="210" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3/2</text><text x="268" y="188" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="68" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="215" y="186" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = 0</text><text x="143" y="62" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = π/3</text><text x="199" y="111" font-size="15" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">C</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">圓弧繞 x 軸轉，形成球面的一塊</div></div></div></figure>

== 步驟
**參數化**

- $x=3\cos t,\quad y=3\sin t$ :: 半徑 $3$ 的圓。
- 起點 $3\cos t=3\Rightarrow t=0$ :: 對應 $(3,0)$。
- 終點 $\cos t=\frac12,\ \sin t=\frac{\sqrt3}2\Rightarrow t=\frac\pi3$ :: 兩個座標都要符合，才能確定角度。
- $0\le t\le\frac\pi3$，這時 $y=3\sin t\ge0$ :: 滿足定理 10.9 的條件。

**算 $ds$**

- $\frac{dx}{dt}=-3\sin t,\quad\frac{dy}{dt}=3\cos t$ :: 分別微分。
- $ds=\sqrt{9\sin^2t+9\cos^2t}\,dt=3\,dt$ :: 半徑 $3$ 的圓，每轉 $1$ 弧度走 $3$ 的長度，合理。

**積分**

- $S=2\pi\int_0^{\pi/3}3\sin t\cdot3\,dt$ :: 繞 $x$ 軸，到軸的距離是 $y=3\sin t$。
- $=18\pi\left[-\cos t\right]_0^{\pi/3}$ :: 提出常數 $2\pi\cdot9$。
- $=18\pi\left(-\frac12+1\right)=9\pi$ :: 約 $28.3$。

== 驗算與錯法
**換方法驗算。** 球面上夾在兩個平行平面之間的面積是 $2\pi Rh$，$h$ 是兩平面的距離。這裡 $R=3$、$h=3-\frac32=\frac32$，面積 $2\pi\cdot3\cdot\frac32=9\pi$，相同。

**常見錯法。** 用錯距離，寫成 $2\pi\int_0^{\pi/3}3\cos t\cdot3\,dt=9\sqrt3\,\pi$。那是繞 $y$ 軸的面積。先問「轉軸是誰」，再問「點到轉軸多遠」。
:::

### 參數曲線與 $x$ 軸之間的面積

:::supp 用參數式算面積（講義黃框）
設曲線 $y=F(x)\ge0$ 在 $a\le x\le b$ 下方的面積是 $A=\int_a^bF(x)\,dx$。若曲線由
$$x=f(t),\quad y=g(t),\quad t_1\le t\le t_2$$
**剛好描一次**，其中 $f(t_1)=a$、$f(t_2)=b$，那麼 $dx=f'(t)\,dt$，由定積分的代換法則得到
$$A=\int_a^by\,dx=\int_{t_1}^{t_2}g(t)f'(t)\,dt$$

**用在擺線的一拱。** $x=a(\theta-\sin\theta)$、$y=a(1-\cos\theta)$，$0\le\theta\le2\pi$：
$$\begin{aligned}A&=\int_0^{2\pi}a(1-\cos\theta)\cdot a(1-\cos\theta)\,d\theta\\&=a^2\int_0^{2\pi}(1-2\cos\theta+\cos^2\theta)\,d\theta\\&=a^2(2\pi-0+\pi)=3\pi a^2\end{aligned}$$
一拱底下的面積正好是滾動圓的三倍。

**注意方向。** 條件要求 $t$ 增加時 $x$ 由 $a$ 走到 $b$，也就是由左往右。例如上半橢圓 $x=3\cos\theta$、$y=4\sin\theta$，$\theta$ 從 $0$ 到 $\pi$ 是由右往左走：
$$\int_0^\pi4\sin\theta\cdot(-3\sin\theta)\,d\theta=-12\cdot\frac\pi2=-6\pi$$
積分是負的，面積是 $6\pi$。遇到這種情況，把上下限寫成 $\theta$ 從 $\pi$ 到 $0$。
:::

:::quiz 10.3 斜率
$x=t^2+1$、$y=t^3-3t$ 在哪些點有水平切線？
- [ ] 只有 $t=0$ :: $t=0$ 時 $\frac{dx}{dt}=0$、$\frac{dy}{dt}=-3$，那是鉛直切線。
- [x] $t=1$ 和 $t=-1$ :: 對。$\frac{dy}{dt}=3t^2-3=0$ 得 $t=\pm1$，那裡 $\frac{dx}{dt}=\pm2\ne0$。
- [ ] $t=0,1,-1$ :: $t=0$ 不能算，那裡分子不是 $0$，是分母為 $0$。
- [ ] $t=\sqrt3$ 和 $t=-\sqrt3$ :: 這是 $y=0$ 的解，不是 $\frac{dy}{dt}=0$ 的解。
:::

:::quiz 10.3 二階導數
已知 $\frac{dy}{dx}=2t$，$\frac{dx}{dt}=3t^2$。$\frac{d^2y}{dx^2}$ 是什麼？
- [ ] $2$ :: 這只是 $\frac d{dt}\left[\frac{dy}{dx}\right]$，還沒有除以 $\frac{dx}{dt}$。
- [ ] $\frac{2t}{3t^2}=\frac2{3t}$ :: 忘了先對 $\frac{dy}{dx}$ 微分。
- [x] $\frac2{3t^2}$ :: 對。先對 $t$ 微分得 $2$，再除以 $\frac{dx}{dt}=3t^2$。
- [ ] $\frac2{6t}=\frac1{3t}$ :: 分母用了 $\frac{d^2x}{dt^2}$。二階導數不是兩個二階導數的比。
:::

:::quiz 10.3 兩個都是 0
在 $t=t_0$，$\frac{dx}{dt}=0$ 而且 $\frac{dy}{dt}=0$。可以確定什麼？
- [ ] 有尖點 :: 不一定。$x=y=t^3$ 在 $t=0$ 是平直的直線。
- [ ] 切線不存在 :: 不一定。$x=y=t^3$ 的切線就是 $y=x$。
- [ ] 斜率是 $0$ :: $\frac00$ 不是 $0$。擺線在尖點的斜率趨近 $\pm\infty$。
- [x] 光看這個條件，什麼都不能確定 :: 對。要算 $t\to t_0$ 時 $\frac{dy}{dx}$ 的極限，或看圖。
:::

:::quiz 10.3 弧長
$x=\cos2t$、$y=\sin2t$，$0\le t\le2\pi$，$\int_0^{2\pi}\sqrt{(x')^2+(y')^2}\,dt$ 等於多少？它是圓的周長嗎？
- [x] $4\pi$，不是周長，因為圓被走了兩圈 :: 對。速率是 $2$，乘 $2\pi$ 得 $4\pi$。單位圓周長是 $2\pi$，取 $0\le t\le\pi$ 才對。
- [ ] $2\pi$，是周長 :: 速率是 $\sqrt{4\sin^22t+4\cos^22t}=2$，不是 $1$。
- [ ] $4\pi$，是周長 :: 單位圓的周長是 $2\pi$。積分算的是走過的距離。
- [ ] $8\pi$，不是周長 :: 根號內是 $4$，開根號後是 $2$，不是 $4$。
:::

:::quiz 10.3 旋轉曲面
曲線 $x=t$、$y=t^2$（$0\le t\le1$）繞 $y$ 軸旋轉，面積是哪一個？
- [ ] $2\pi\int_0^1t^2\sqrt{1+4t^2}\,dt$ :: 這是繞 $x$ 軸。繞 $y$ 軸的半徑是 $x$。
- [ ] $\pi\int_0^1t^2\,dt$ :: 這是體積的圓盤法，不是表面積。
- [ ] $2\pi\int_0^1t(1+4t^2)\,dt$ :: 漏了根號，$ds=\sqrt{1+4t^2}\,dt$，不是 $(1+4t^2)\,dt$。
- [x] $2\pi\int_0^1t\sqrt{1+4t^2}\,dt$ :: 對。到 $y$ 軸的距離是 $x=t$，$ds=\sqrt{1+4t^2}\,dt$。
:::

## 極座標與極座標圖形 {#s104 10.4}

:::why
自走車頂上的光達（LiDAR）一邊旋轉一邊發射雷射。它量到的資料不是 $(x,y)$，而是「現在轉到幾度、這個方向的障礙物有多遠」，也就是 $(r,\theta)$。要避障就得把這些資料換成地圖上的 $x$、$y$。

凸輪、齒輪、葉輪這類繞著軸轉的零件也一樣：設計時給的是每個角度的半徑 $r=f(\theta)$。用 $x$、$y$ 寫，式子會變得很長；用 $r$、$\theta$ 寫，往往只有一行。
:::

:::video 10.4
:::

### 用距離和角度定位

在平面上固定一點 $O$，叫**極點**（pole，就是原點）。從 $O$ 畫一條射線，叫**極軸**（polar axis）。平面上的點 $P$ 用**極座標**（polar coordinates）$(r,\theta)$ 表示：

- $r$：從 $O$ 到 $P$ 的**有向距離**（directed distance）。
- $\theta$：從極軸逆時針轉到線段 $\overline{OP}$ 的**有向角**（directed angle）。

<figure data-fig="pts" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 170px;max-width:250px;text-align:center"><svg viewBox="0 0 195 191" role="img" aria-label="θ 逆時針量" style="width:100%;max-width:235px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><circle cx="94.3" cy="96.6" r="21.3" fill="none" stroke="#e3ddd0"/><circle cx="94.3" cy="96.6" r="42.5" fill="none" stroke="#e3ddd0"/><circle cx="94.3" cy="96.6" r="63.8" fill="none" stroke="#e3ddd0"/><path d="M22.0 96.6H173.0M94.3 169.0V22.0" stroke="#77716a" fill="none"/><path d="M94.3 96.6L115.6 59.7" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M94.3 96.6L129.4 35.7" stroke="#8d877c" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><circle cx="115.6" cy="59.7" r="4.6" fill="#c0392b"/><text x="116" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="137" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="158" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="183" y="91" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="101" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="125" y="66" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(2, π/3)</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">θ 逆時針量</div></div><div style="flex:1 1 170px;max-width:250px;text-align:center"><svg viewBox="0 0 195 191" role="img" aria-label="θ 是負的，順時針量" style="width:100%;max-width:235px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><circle cx="94.3" cy="96.6" r="21.3" fill="none" stroke="#e3ddd0"/><circle cx="94.3" cy="96.6" r="42.5" fill="none" stroke="#e3ddd0"/><circle cx="94.3" cy="96.6" r="63.8" fill="none" stroke="#e3ddd0"/><path d="M22.0 96.6H173.0M94.3 169.0V22.0" stroke="#77716a" fill="none"/><path d="M94.3 96.6L149.6 128.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M94.3 96.6L155.1 131.7" stroke="#8d877c" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><circle cx="149.6" cy="128.5" r="4.6" fill="#c0392b"/><text x="116" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="137" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="158" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="183" y="91" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="101" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="148" y="151" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">(3, −π/6)</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">θ 是負的，順時針量</div></div><div style="flex:1 1 170px;max-width:250px;text-align:center"><svg viewBox="0 0 195 191" role="img" aria-label="和 (3, −π/6) 是同一點" style="width:100%;max-width:235px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><circle cx="94.3" cy="96.6" r="21.3" fill="none" stroke="#e3ddd0"/><circle cx="94.3" cy="96.6" r="42.5" fill="none" stroke="#e3ddd0"/><circle cx="94.3" cy="96.6" r="63.8" fill="none" stroke="#e3ddd0"/><path d="M22.0 96.6H173.0M94.3 169.0V22.0" stroke="#77716a" fill="none"/><path d="M94.3 96.6L149.6 128.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M94.3 96.6L155.1 131.7" stroke="#8d877c" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><circle cx="149.6" cy="128.5" r="4.6" fill="#c0392b"/><text x="116" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="137" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="158" y="113" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="183" y="91" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="101" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="148" y="151" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">(3, 11π/6)</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">和 (3, −π/6) 是同一點</div></div></div></figure>

找點的位置可以想成在一張同心圓加上放射線的格子紙上找：先轉 $\theta$，再沿那個方向走 $r$。

**$r$ 可以是負的。** 先面向 $\theta$ 的方向，再**倒退** $\lvert r\rvert$。例如 $\left(-2,\frac\pi3\right)$ 是面向 $60^\circ$、倒退 $2$，落在 $240^\circ$ 的方向，也就是 $\left(2,\frac{4\pi}3\right)$。

:::predict 直角座標的每個點只有一組 $(x,y)$。極座標的每個點有幾組 $(r,\theta)$？
無限多組。多轉一圈回到同一個方向；轉半圈再倒退，也到同一點。講義圖上的 $\left(3,-\frac\pi6\right)$ 和 $\left(3,\frac{11\pi}6\right)$ 就是同一點。
:::

:::key 同一點的所有寫法
設 $n$ 是任意整數，
$$(r,\theta)=(r,\ \theta+2n\pi)\qquad\text{或}\qquad(r,\theta)=(-r,\ \theta+(2n+1)\pi)$$
極點是 $(0,\theta)$，$\theta$ 可以是任何角度。

這不只是符號問題。10.5 求交點時會漏解，原因就在這裡。
:::

### 座標互換

讓極軸和正 $x$ 軸重合，極點和原點重合。$r\gt0$ 時，點 $(x,y)$ 在半徑 $r$ 的圓上，由三角函數的定義得到 $\cos\theta=\frac xr$、$\sin\theta=\frac yr$、$\tan\theta=\frac yx$。

:::theorem 10.10（極座標與直角座標的換算 Polar-to-rectangular conversion）
點的極座標 $(r,\theta)$ 和直角座標 $(x,y)$ 有以下關係：
1. $x=r\cos\theta,\quad y=r\sin\theta$
2. $\tan\theta=\dfrac yx,\quad r^2=x^2+y^2$
:::

$r\lt0$ 時同樣成立。$(r,\theta)$ 和 $(-r,\theta+\pi)$ 是同一點，後者的距離是正的，所以 $x=(-r)\cos(\theta+\pi)=(-r)(-\cos\theta)=r\cos\theta$，$y$ 也一樣。

兩組公式的地位不同：

- **第 1 組直接代入就好**，每個 $(r,\theta)$ 給出唯一的 $(x,y)$。
- **第 2 組要自己選象限。** $\tan\theta=\frac yx$ 在 $0\le\theta\lt2\pi$ 有兩個解，相差 $\pi$，要看點在哪裡。$x=0$ 時 $\frac yx$ 沒有定義，直接看圖。

:::example ch10/10.4/1 極座標換直角座標 [fold]
把 **a.** $(r,\theta)=(2,\pi)$、**b.** $(r,\theta)=\left(\sqrt3,\frac\pi6\right)$ 換成直角座標。

== 步驟
**a. $(2,\pi)$**

- $x=r\cos\theta=2\cos\pi=-2$ :: $\cos\pi=-1$。
- $y=r\sin\theta=2\sin\pi=0$ :: $\sin\pi=0$。
- $(x,y)=(-2,0)$ :: 在負 $x$ 軸上。

**b. $\left(\sqrt3,\frac\pi6\right)$**

- $x=\sqrt3\cos\frac\pi6=\sqrt3\cdot\frac{\sqrt3}2=\frac32$ :: $\cos30^\circ=\frac{\sqrt3}2$。
- $y=\sqrt3\sin\frac\pi6=\sqrt3\cdot\frac12=\frac{\sqrt3}2$ :: $\sin30^\circ=\frac12$。
- $(x,y)=\left(\frac32,\frac{\sqrt3}2\right)$ :: 在第一象限。

== 圖形
<figure data-fig="ex41" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 360 188" role="img" aria-label="兩個點的位置" style="width:100%;max-width:400px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 110.6H338.0M177.2 166.0V22.0" stroke="#77716a" fill="none"/><path d="M177.2 110.6L66.4 110.6" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M177.2 110.6L260.4 62.7" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><circle cx="66.4" cy="110.6" r="4.6" fill="#c0392b"/><circle cx="260.4" cy="62.7" r="4.6" fill="#c0392b"/><text x="233" y="127" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="288" y="127" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="348" y="105" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="184" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="72" y="100" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a. (−2, 0)</text><text x="264" y="53" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">b. (3/2, √3/2)</text><text x="210" y="84" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">r = √3</text><text x="128" y="129" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">r = 2</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">兩個點的位置</div></div></div></figure>

== 驗算與錯法
**用 $r^2=x^2+y^2$ 驗算。** a：$(-2)^2+0=4=2^2$。b：$\frac94+\frac34=3=(\sqrt3)^2$。再看方向，b 的 $\frac yx=\frac{\sqrt3}3=\tan\frac\pi6$，正確。

**常見錯法。** 把 $(2,\pi)$ 當成 $x=2$、$y=\pi$ 去描點。題目寫的是 $(r,\theta)$，第一個數是距離。
:::

:::example ch10/10.4/2 直角座標換極座標
把 **a.** $(x,y)=(-1,1)$、**b.** $(x,y)=(0,2)$ 換成極座標。

== 步驟
**a. $(-1,1)$**

- $\tan\theta=\frac yx=\frac1{-1}=-1$ :: 在 $0\le\theta\lt2\pi$ 有兩個解：$\frac{3\pi}4$ 和 $\frac{7\pi}4$。
- 點在第二象限，選 $\theta=\frac{3\pi}4$ :: $x\lt0$、$y\gt0$。選了和點同一象限的角，$r$ 就要取正的。
- $r=\sqrt{(-1)^2+1^2}=\sqrt2$ :: $r^2=x^2+y^2$。
- $(r,\theta)=\left(\sqrt2,\frac{3\pi}4\right)$ :: 其中一種寫法。

**b. $(0,2)$**

- $x=0$，$\frac yx$ 沒有定義 :: 公式不能用，直接看圖。
- 點在正 $y$ 軸上，$\theta=\frac\pi2,\ r=2$ :: 正上方，距離 $2$。
- $(r,\theta)=\left(2,\frac\pi2\right)$ :: 其中一種寫法。

== 圖形
<figure data-fig="ex42" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 330 284" role="img" aria-label="橘色方向差了 π" style="width:100%;max-width:370px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 184.2H308.0M165.0 262.0V22.0" stroke="#77716a" fill="none"/><path d="M165.0 184.2L100.0 119.3" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M165.0 184.2L165.0 54.4" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M165.0 184.2L233.2 252.3" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><circle cx="100.0" cy="119.3" r="4.6" fill="#c0392b"/><circle cx="165.0" cy="54.4" r="4.6" fill="#c0392b"/><circle cx="230.0" cy="249.0" r="4.6" fill="#a86b07"/><text x="318" y="178" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="172" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="94" y="109" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a. (−1, 1)</text><text x="174" y="58" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">b. (0, 2)</text><text x="224" y="239" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">arctan 給的方向</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">橘色方向差了 π</div></div></div></figure>

== 同一點的其他寫法
$\left(\sqrt2,\frac{3\pi}4\right)=\left(\sqrt2,-\frac{5\pi}4\right)=\left(-\sqrt2,\frac{7\pi}4\right)=\left(-\sqrt2,-\frac\pi4\right)$。最後兩個用了負的 $r$：面向第四象限，倒退 $\sqrt2$，落在第二象限。

== 驗算與錯法
**代回驗算。** $\sqrt2\cos\frac{3\pi}4=\sqrt2\cdot\left(-\frac{\sqrt2}2\right)=-1$，$\sqrt2\sin\frac{3\pi}4=1$，正確。

**常見錯法。** 用計算機算 $\arctan(-1)=-\frac\pi4$，寫成 $\left(\sqrt2,-\frac\pi4\right)$。那是 $(1,-1)$，在第四象限。$\arctan$ 只會回傳 $-\frac\pi2$ 到 $\frac\pi2$ 之間的角，$x\lt0$ 時要加 $\pi$。程式裡的 `atan2(y, x)` 會自動處理象限。
:::

### 畫極座標方程式

極座標方程式 $r=f(\theta)$ 的圖形，是所有滿足方程式的點。畫圖有兩條路：

1. **換成直角座標**，看是不是認得的圖形。
2. **讓 $\theta$ 轉動**，看 $r$ 怎麼變，邊轉邊畫。

換座標時的常用手法是湊出 $r\cos\theta$、$r\sin\theta$ 和 $r^2$。

:::example ch10/10.4/3 三個基本圖形 [fold]
描述每個極座標方程式的圖形，並換成直角座標確認：**a.** $r=2$　**b.** $\theta=\frac\pi3$　**c.** $r=\sec\theta$。

== 步驟
**a. $r=2$**

- 所有離極點 $2$ 單位的點 :: $\theta$ 沒有出現，表示它可以是任何角度。這是圓心在原點、半徑 $2$ 的圓。
- $r^2=4\Rightarrow x^2+y^2=4$ :: 兩邊平方，用 $r^2=x^2+y^2$ 確認。

**b. $\theta=\frac\pi3$**

- 所有方向角是 $\frac\pi3$ 的點 :: $r$ 沒有出現，可以是任何實數，**包括負數**，所以是整條直線，不只是射線。
- $\tan\theta=\tan\frac\pi3=\sqrt3$ :: 兩邊取正切。
- $\frac yx=\sqrt3\Rightarrow y=\sqrt3\,x$ :: 通過原點、斜率 $\sqrt3$ 的直線。乘開後也包含 $x=0$ 的原點，也就是 $r=0$。

**c. $r=\sec\theta$**

- $r=\frac1{\cos\theta}$ :: 直接看不出圖形，先換掉 $\sec$。
- $r\cos\theta=1$ :: 兩邊同乘 $\cos\theta$，湊出 $r\cos\theta$。
- $x=1$ :: 鉛直線。

== 圖形
<figure data-fig="ex43" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 170px;max-width:250px;text-align:center"><svg viewBox="0 0 230 227" role="img" aria-label="a. r = 2" style="width:100%;max-width:270px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 115.0H208.0M112.0 205.0V22.0" stroke="#77716a" fill="none"/><path d="M172.0 115.0L171.9 110.8L171.4 106.6L170.7 102.5L169.7 98.5L168.4 94.5L166.8 90.6L165.0 86.8L162.9 83.2L160.5 79.7L158.0 76.4L155.2 73.3L152.1 70.4L148.9 67.7L145.6 65.3L142.0 63.0L138.3 61.1L134.5 59.4L130.5 57.9L126.5 56.8L122.4 55.9L118.3 55.3L114.1 55.0L109.9 55.0L105.7 55.3L101.6 55.9L97.5 56.8L93.5 57.9L89.5 59.4L85.7 61.1L82.0 63.0L78.4 65.3L75.1 67.7L71.9 70.4L68.8 73.3L66.0 76.4L63.5 79.7L61.1 83.2L59.0 86.8L57.2 90.6L55.6 94.5L54.3 98.5L53.3 102.5L52.6 106.6L52.1 110.8L52.0 115.0L52.1 119.2L52.6 123.4L53.3 127.5L54.3 131.5L55.6 135.5L57.2 139.4L59.0 143.2L61.1 146.8L63.5 150.3L66.0 153.6L68.8 156.7L71.9 159.6L75.1 162.3L78.4 164.7L82.0 167.0L85.7 168.9L89.5 170.6L93.5 172.1L97.5 173.2L101.6 174.1L105.7 174.7L109.9 175.0L114.1 175.0L118.3 174.7L122.4 174.1L126.5 173.2L130.5 172.1L134.5 170.6L138.3 168.9L142.0 167.0L145.6 164.7L148.9 162.3L152.1 159.6L155.2 156.7L158.0 153.6L160.5 150.3L162.9 146.8L165.0 143.2L166.8 139.4L168.4 135.5L169.7 131.5L170.7 127.5L171.4 123.4L171.9 119.2L172.0 115.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="172" y="131" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="218" y="109" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="119" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">a. r = 2</div></div><div style="flex:1 1 170px;max-width:250px;text-align:center"><svg viewBox="0 0 230 227" role="img" aria-label="b. θ = π/3" style="width:100%;max-width:270px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 115.0H208.0M112.0 205.0V22.0" stroke="#77716a" fill="none"/><path d="M67.0 192.9L157.0 37.1" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="218" y="109" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="119" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="132" y="63" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">r &gt; 0</text><text x="92" y="175" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">r &lt; 0</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">b. θ = π/3</div></div><div style="flex:1 1 170px;max-width:250px;text-align:center"><svg viewBox="0 0 230 227" role="img" aria-label="c. r = sec θ" style="width:100%;max-width:270px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 115.0H208.0M112.0 205.0V22.0" stroke="#77716a" fill="none"/><path d="M142.0 202.0L142.0 28.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="142" y="131" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="218" y="109" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="119" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">c. r = sec θ</div></div></div></figure>

== 驗算與錯法
**代點驗算 c。** $\theta=\frac\pi3$：$r=2$，$x=2\cos\frac\pi3=1$，$y=\sqrt3$，在 $x=1$ 上。$\theta=\pi$：$r=-1$，$x=(-1)(-1)=1$，也在同一條線上。

**常見錯法。** b 只畫第一象限的射線。題目沒有限制 $r\ge0$，$r=-2$ 的點在第三象限，也滿足 $\theta=\frac\pi3$。
:::

:::supp 阿基米德螺線（2022 年講義）
$r=a\theta$ 的圖形叫**阿基米德螺線**（spiral of Archimedes）。寫成參數式 $x=a\theta\cos\theta$、$y=a\theta\sin\theta$ 就能用電腦畫。每轉一圈，$r$ 增加固定的 $2\pi a$，所以相鄰兩圈的間隔相同。渦卷式壓縮機的渦卷、唱片的溝槽都接近這種曲線。在下面的描圖互動裡可以選到它。
:::

### 邊轉邊畫

:::widget polar_draw 左邊看 $r$ 怎麼變，右邊看點怎麼走
左圖是 $r$ 對 $\theta$ 的一般函數圖形，右圖是極座標圖形。兩個紅點對應同一個 $\theta$。$r\ge0$ 的部分是藍色，$r\lt0$ 的部分是紅色。

1. 選玫瑰線、$n=3$（例題 4），慢慢拉 $\theta$。左圖降到橫軸下方時，右圖的點出現在射線的**反方向**。
2. 拉到 $\theta=\pi$，整朵花已經畫完。再拉到 $2\pi$，每一瓣都重描一次。
3. 把 $n$ 改成 $2$、$4$。這次要到 $2\pi$ 才畫完，而且有 $2n$ 瓣。
4. 選蚶線，改變 $a/b$。小於 $1$ 時左圖有一段在橫軸下方，右圖就多一個內圈。
:::

:::example ch10/10.4/4 三瓣玫瑰線
畫出 $r=2\cos3\theta$ 的圖形。

== 步驟
- $x=2\cos3\theta\cos\theta,\quad y=2\cos3\theta\sin\theta$ :: 先寫成參數式，可以拿來算任何一點。
- $r=0$：$3\theta=\frac\pi2,\frac{3\pi}2,\frac{5\pi}2$，即 $\theta=\frac\pi6,\frac\pi2,\frac{5\pi}6$ :: 曲線在這些角度通過極點，把 $0\le\theta\le\pi$ 切成四段。
- $\lvert r\rvert=2$：$\theta=0,\frac\pi3,\frac{2\pi}3,\pi$ :: $3\theta$ 是 $\pi$ 的整數倍。這些是花瓣的尖端。
- $0\le\theta\le\frac\pi6$：$r$ 從 $2$ 降到 $0$ :: 從 $(2,0)$ 走回極點，畫出右邊花瓣的上半。
- $\frac\pi6\le\theta\le\frac\pi2$：$r$ 從 $0$ 到 $-2$ 再回到 $0$ :: $r\lt0$，點在反方向，也就是第三象限。畫出左下的一整瓣。
- $\frac\pi2\le\theta\le\frac{5\pi}6$：$r$ 從 $0$ 到 $2$ 再回到 $0$ :: $r\gt0$，畫出左上的一整瓣，尖端在 $\theta=\frac{2\pi}3$。
- $\frac{5\pi}6\le\theta\le\pi$：$r$ 從 $0$ 到 $-2$ :: $r\lt0$，方向在第二象限，點畫在第四象限。補完右邊花瓣的下半。
- $\theta$ 從 $0$ 到 $\pi$ 就畫完整條曲線 :: 在 $\theta+\pi$，$\cos3(\theta+\pi)=-\cos3\theta$，$r$ 變號、方向也反過來，是同一點。所以到 $2\pi$ 會整條再描一次。

== 圖形
每多轉 $\frac\pi6$ 畫出的部分。紅色是 $r\lt0$ 畫出來的。

<figure data-fig="rose6" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto;max-width:560px"><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 190 178" role="img" aria-label="0 ≤ θ ≤ π/6" style="width:100%;max-width:230px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 89.0H168.0M92.0 156.0V22.0" stroke="#77716a" fill="none"/><path d="M152.8 89.0L152.7 88.2L152.6 87.4L152.3 86.6L152.0 85.9L151.5 85.1L150.9 84.4L150.3 83.6L149.5 82.9L148.6 82.3L147.7 81.7L146.6 81.1L145.5 80.5L144.3 80.0L143.0 79.5L141.6 79.1L140.1 78.8L138.6 78.4L136.9 78.2L135.3 78.0L133.5 77.9L131.7 77.8L129.8 77.8L127.9 77.8L126.0 77.9L124.0 78.1L121.9 78.4L119.8 78.7L117.7 79.1L115.6 79.6L113.5 80.1L111.3 80.7L109.1 81.3L107.0 82.1L104.8 82.9L102.6 83.7L100.4 84.7L98.3 85.7L96.2 86.7L94.0 87.8L92.0 89.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M110.4 80.5L125.2 82.8L123.3 72.8Z" fill="#2c3e7a"/><text x="153" y="105" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="178" y="83" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="99" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">0 ≤ θ ≤ π/6</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 190 178" role="img" aria-label="0 ≤ θ ≤ π/3" style="width:100%;max-width:230px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 89.0H168.0M92.0 156.0V22.0" stroke="#77716a" fill="none"/><path d="M152.8 89.0L152.7 88.2L152.6 87.4L152.3 86.6L152.0 85.9L151.5 85.1L150.9 84.4L150.3 83.6L149.5 82.9L148.6 82.3L147.7 81.7L146.6 81.1L145.5 80.5L144.3 80.0L143.0 79.5L141.6 79.1L140.1 78.8L138.6 78.4L136.9 78.2L135.3 78.0L133.5 77.9L131.7 77.8L129.8 77.8L127.9 77.8L126.0 77.9L124.0 78.1L121.9 78.4L119.8 78.7L117.7 79.1L115.6 79.6L113.5 80.1L111.3 80.7L109.1 81.3L107.0 82.1L104.8 82.9L102.6 83.7L100.4 84.7L98.3 85.7L96.2 86.7L94.0 87.8L92.0 89.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L89.9 90.2L87.9 91.5L85.9 92.8L84.0 94.2L82.1 95.6L80.3 97.1L78.5 98.5L76.8 100.1L75.1 101.6L73.5 103.2L72.0 104.8L70.5 106.4L69.1 108.0L67.8 109.7L66.5 111.3L65.4 113.0L64.3 114.6L63.3 116.2L62.4 117.9L61.5 119.5L60.8 121.0L60.1 122.6L59.5 124.1L59.0 125.6L58.6 127.1L58.3 128.5L58.0 129.9L57.8 131.2L57.8 132.4L57.7 133.6L57.8 134.8L58.0 135.9L58.2 136.9L58.5 137.8L58.8 138.7L59.2 139.5L59.7 140.2L60.3 140.8L60.9 141.3L61.5 141.7" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M57.0 138.8L63.6 125.3L53.5 124.2Z" fill="#c0392b"/><text x="153" y="105" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="178" y="83" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="99" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">0 ≤ θ ≤ π/3</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 190 178" role="img" aria-label="0 ≤ θ ≤ π/2" style="width:100%;max-width:230px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 89.0H168.0M92.0 156.0V22.0" stroke="#77716a" fill="none"/><path d="M152.8 89.0L152.7 88.2L152.6 87.4L152.3 86.6L152.0 85.9L151.5 85.1L150.9 84.4L150.3 83.6L149.5 82.9L148.6 82.3L147.7 81.7L146.6 81.1L145.5 80.5L144.3 80.0L143.0 79.5L141.6 79.1L140.1 78.8L138.6 78.4L136.9 78.2L135.3 78.0L133.5 77.9L131.7 77.8L129.8 77.8L127.9 77.8L126.0 77.9L124.0 78.1L121.9 78.4L119.8 78.7L117.7 79.1L115.6 79.6L113.5 80.1L111.3 80.7L109.1 81.3L107.0 82.1L104.8 82.9L102.6 83.7L100.4 84.7L98.3 85.7L96.2 86.7L94.0 87.8L92.0 89.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L89.9 90.2L87.9 91.5L85.9 92.8L84.0 94.2L82.1 95.6L80.3 97.1L78.5 98.5L76.8 100.1L75.1 101.6L73.5 103.2L72.0 104.8L70.5 106.4L69.1 108.0L67.8 109.7L66.5 111.3L65.4 113.0L64.3 114.6L63.3 116.2L62.4 117.9L61.5 119.5L60.8 121.0L60.1 122.6L59.5 124.1L59.0 125.6L58.6 127.1L58.3 128.5L58.0 129.9L57.8 131.2L57.8 132.4L57.7 133.6L57.8 134.8L58.0 135.9L58.2 136.9L58.5 137.8L58.8 138.7L59.2 139.5L59.7 140.2L60.3 140.8L60.9 141.3L61.5 141.7" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M61.5 141.7L62.3 142.1L63.0 142.4L63.8 142.5L64.7 142.6L65.6 142.6L66.5 142.5L67.4 142.2L68.4 141.9L69.4 141.5L70.5 141.0L71.5 140.4L72.5 139.7L73.6 138.9L74.6 138.0L75.7 137.0L76.8 135.9L77.8 134.7L78.8 133.4L79.8 132.0L80.8 130.6L81.8 129.1L82.7 127.5L83.6 125.8L84.5 124.0L85.4 122.2L86.2 120.3L86.9 118.3L87.6 116.3L88.3 114.2L88.9 112.1L89.5 109.9L90.0 107.7L90.4 105.5L90.8 103.2L91.2 100.9L91.5 98.5L91.7 96.2L91.8 93.8L91.9 91.4L92.0 89.0" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M90.1 109.2L80.7 120.9L90.3 124.3Z" fill="#c0392b"/><text x="153" y="105" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="178" y="83" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="99" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">0 ≤ θ ≤ π/2</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 190 178" role="img" aria-label="0 ≤ θ ≤ 2π/3" style="width:100%;max-width:230px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 89.0H168.0M92.0 156.0V22.0" stroke="#77716a" fill="none"/><path d="M152.8 89.0L152.7 88.2L152.6 87.4L152.3 86.6L152.0 85.9L151.5 85.1L150.9 84.4L150.3 83.6L149.5 82.9L148.6 82.3L147.7 81.7L146.6 81.1L145.5 80.5L144.3 80.0L143.0 79.5L141.6 79.1L140.1 78.8L138.6 78.4L136.9 78.2L135.3 78.0L133.5 77.9L131.7 77.8L129.8 77.8L127.9 77.8L126.0 77.9L124.0 78.1L121.9 78.4L119.8 78.7L117.7 79.1L115.6 79.6L113.5 80.1L111.3 80.7L109.1 81.3L107.0 82.1L104.8 82.9L102.6 83.7L100.4 84.7L98.3 85.7L96.2 86.7L94.0 87.8L92.0 89.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L89.9 90.2L87.9 91.5L85.9 92.8L84.0 94.2L82.1 95.6L80.3 97.1L78.5 98.5L76.8 100.1L75.1 101.6L73.5 103.2L72.0 104.8L70.5 106.4L69.1 108.0L67.8 109.7L66.5 111.3L65.4 113.0L64.3 114.6L63.3 116.2L62.4 117.9L61.5 119.5L60.8 121.0L60.1 122.6L59.5 124.1L59.0 125.6L58.6 127.1L58.3 128.5L58.0 129.9L57.8 131.2L57.8 132.4L57.7 133.6L57.8 134.8L58.0 135.9L58.2 136.9L58.5 137.8L58.8 138.7L59.2 139.5L59.7 140.2L60.3 140.8L60.9 141.3L61.5 141.7" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M61.5 141.7L62.3 142.1L63.0 142.4L63.8 142.5L64.7 142.6L65.6 142.6L66.5 142.5L67.4 142.2L68.4 141.9L69.4 141.5L70.5 141.0L71.5 140.4L72.5 139.7L73.6 138.9L74.6 138.0L75.7 137.0L76.8 135.9L77.8 134.7L78.8 133.4L79.8 132.0L80.8 130.6L81.8 129.1L82.7 127.5L83.6 125.8L84.5 124.0L85.4 122.2L86.2 120.3L86.9 118.3L87.6 116.3L88.3 114.2L88.9 112.1L89.5 109.9L90.0 107.7L90.4 105.5L90.8 103.2L91.2 100.9L91.5 98.5L91.7 96.2L91.8 93.8L91.9 91.4L92.0 89.0" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L91.9 86.6L91.8 84.2L91.7 81.8L91.5 79.5L91.2 77.1L90.8 74.8L90.4 72.5L90.0 70.3L89.5 68.1L88.9 65.9L88.3 63.8L87.6 61.7L86.9 59.7L86.2 57.7L85.4 55.8L84.5 54.0L83.6 52.2L82.7 50.5L81.8 48.9L80.8 47.4L79.8 46.0L78.8 44.6L77.8 43.3L76.8 42.1L75.7 41.0L74.6 40.0L73.6 39.1L72.5 38.3L71.5 37.6L70.5 37.0L69.4 36.5L68.4 36.1L67.4 35.8L66.5 35.5L65.6 35.4L64.7 35.4L63.8 35.5L63.0 35.6L62.3 35.9L61.5 36.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M66.3 33.7L74.7 46.3L80.8 38.1Z" fill="#2c3e7a"/><text x="153" y="105" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="178" y="83" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="99" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">0 ≤ θ ≤ 2π/3</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 190 178" role="img" aria-label="0 ≤ θ ≤ 5π/6" style="width:100%;max-width:230px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 89.0H168.0M92.0 156.0V22.0" stroke="#77716a" fill="none"/><path d="M152.8 89.0L152.7 88.2L152.6 87.4L152.3 86.6L152.0 85.9L151.5 85.1L150.9 84.4L150.3 83.6L149.5 82.9L148.6 82.3L147.7 81.7L146.6 81.1L145.5 80.5L144.3 80.0L143.0 79.5L141.6 79.1L140.1 78.8L138.6 78.4L136.9 78.2L135.3 78.0L133.5 77.9L131.7 77.8L129.8 77.8L127.9 77.8L126.0 77.9L124.0 78.1L121.9 78.4L119.8 78.7L117.7 79.1L115.6 79.6L113.5 80.1L111.3 80.7L109.1 81.3L107.0 82.1L104.8 82.9L102.6 83.7L100.4 84.7L98.3 85.7L96.2 86.7L94.0 87.8L92.0 89.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L89.9 90.2L87.9 91.5L85.9 92.8L84.0 94.2L82.1 95.6L80.3 97.1L78.5 98.5L76.8 100.1L75.1 101.6L73.5 103.2L72.0 104.8L70.5 106.4L69.1 108.0L67.8 109.7L66.5 111.3L65.4 113.0L64.3 114.6L63.3 116.2L62.4 117.9L61.5 119.5L60.8 121.0L60.1 122.6L59.5 124.1L59.0 125.6L58.6 127.1L58.3 128.5L58.0 129.9L57.8 131.2L57.8 132.4L57.7 133.6L57.8 134.8L58.0 135.9L58.2 136.9L58.5 137.8L58.8 138.7L59.2 139.5L59.7 140.2L60.3 140.8L60.9 141.3L61.5 141.7" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M61.5 141.7L62.3 142.1L63.0 142.4L63.8 142.5L64.7 142.6L65.6 142.6L66.5 142.5L67.4 142.2L68.4 141.9L69.4 141.5L70.5 141.0L71.5 140.4L72.5 139.7L73.6 138.9L74.6 138.0L75.7 137.0L76.8 135.9L77.8 134.7L78.8 133.4L79.8 132.0L80.8 130.6L81.8 129.1L82.7 127.5L83.6 125.8L84.5 124.0L85.4 122.2L86.2 120.3L86.9 118.3L87.6 116.3L88.3 114.2L88.9 112.1L89.5 109.9L90.0 107.7L90.4 105.5L90.8 103.2L91.2 100.9L91.5 98.5L91.7 96.2L91.8 93.8L91.9 91.4L92.0 89.0" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L91.9 86.6L91.8 84.2L91.7 81.8L91.5 79.5L91.2 77.1L90.8 74.8L90.4 72.5L90.0 70.3L89.5 68.1L88.9 65.9L88.3 63.8L87.6 61.7L86.9 59.7L86.2 57.7L85.4 55.8L84.5 54.0L83.6 52.2L82.7 50.5L81.8 48.9L80.8 47.4L79.8 46.0L78.8 44.6L77.8 43.3L76.8 42.1L75.7 41.0L74.6 40.0L73.6 39.1L72.5 38.3L71.5 37.6L70.5 37.0L69.4 36.5L68.4 36.1L67.4 35.8L66.5 35.5L65.6 35.4L64.7 35.4L63.8 35.5L63.0 35.6L62.3 35.9L61.5 36.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M61.5 36.3L60.9 36.7L60.3 37.2L59.7 37.8L59.2 38.5L58.8 39.3L58.5 40.2L58.2 41.1L58.0 42.1L57.8 43.2L57.7 44.4L57.8 45.6L57.8 46.8L58.0 48.1L58.3 49.5L58.6 50.9L59.0 52.4L59.5 53.9L60.1 55.4L60.8 57.0L61.5 58.5L62.4 60.1L63.3 61.8L64.3 63.4L65.4 65.0L66.5 66.7L67.8 68.3L69.1 70.0L70.5 71.6L72.0 73.2L73.5 74.8L75.1 76.4L76.7 77.9L78.5 79.5L80.3 80.9L82.1 82.4L84.0 83.8L85.9 85.2L87.9 86.5L89.9 87.8L92.0 89.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M75.4 77.3L70.0 63.2L62.3 69.9Z" fill="#2c3e7a"/><text x="153" y="105" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="178" y="83" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="99" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">0 ≤ θ ≤ 5π/6</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 190 178" role="img" aria-label="0 ≤ θ ≤ π" style="width:100%;max-width:230px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 89.0H168.0M92.0 156.0V22.0" stroke="#77716a" fill="none"/><path d="M152.8 89.0L152.7 88.2L152.6 87.4L152.3 86.6L152.0 85.9L151.5 85.1L150.9 84.4L150.3 83.6L149.5 82.9L148.6 82.3L147.7 81.7L146.6 81.1L145.5 80.5L144.3 80.0L143.0 79.5L141.6 79.1L140.1 78.8L138.6 78.4L136.9 78.2L135.3 78.0L133.5 77.9L131.7 77.8L129.8 77.8L127.9 77.8L126.0 77.9L124.0 78.1L121.9 78.4L119.8 78.7L117.7 79.1L115.6 79.6L113.5 80.1L111.3 80.7L109.1 81.3L107.0 82.1L104.8 82.9L102.6 83.7L100.4 84.7L98.3 85.7L96.2 86.7L94.0 87.8L92.0 89.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L89.9 90.2L87.9 91.5L85.9 92.8L84.0 94.2L82.1 95.6L80.3 97.1L78.5 98.5L76.8 100.1L75.1 101.6L73.5 103.2L72.0 104.8L70.5 106.4L69.1 108.0L67.8 109.7L66.5 111.3L65.4 113.0L64.3 114.6L63.3 116.2L62.4 117.9L61.5 119.5L60.8 121.0L60.1 122.6L59.5 124.1L59.0 125.6L58.6 127.1L58.3 128.5L58.0 129.9L57.8 131.2L57.8 132.4L57.7 133.6L57.8 134.8L58.0 135.9L58.2 136.9L58.5 137.8L58.8 138.7L59.2 139.5L59.7 140.2L60.3 140.8L60.9 141.3L61.5 141.7" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M61.5 141.7L62.3 142.1L63.0 142.4L63.8 142.5L64.7 142.6L65.6 142.6L66.5 142.5L67.4 142.2L68.4 141.9L69.4 141.5L70.5 141.0L71.5 140.4L72.5 139.7L73.6 138.9L74.6 138.0L75.7 137.0L76.8 135.9L77.8 134.7L78.8 133.4L79.8 132.0L80.8 130.6L81.8 129.1L82.7 127.5L83.6 125.8L84.5 124.0L85.4 122.2L86.2 120.3L86.9 118.3L87.6 116.3L88.3 114.2L88.9 112.1L89.5 109.9L90.0 107.7L90.4 105.5L90.8 103.2L91.2 100.9L91.5 98.5L91.7 96.2L91.8 93.8L91.9 91.4L92.0 89.0" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L91.9 86.6L91.8 84.2L91.7 81.8L91.5 79.5L91.2 77.1L90.8 74.8L90.4 72.5L90.0 70.3L89.5 68.1L88.9 65.9L88.3 63.8L87.6 61.7L86.9 59.7L86.2 57.7L85.4 55.8L84.5 54.0L83.6 52.2L82.7 50.5L81.8 48.9L80.8 47.4L79.8 46.0L78.8 44.6L77.8 43.3L76.8 42.1L75.7 41.0L74.6 40.0L73.6 39.1L72.5 38.3L71.5 37.6L70.5 37.0L69.4 36.5L68.4 36.1L67.4 35.8L66.5 35.5L65.6 35.4L64.7 35.4L63.8 35.5L63.0 35.6L62.3 35.9L61.5 36.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M61.5 36.3L60.9 36.7L60.3 37.2L59.7 37.8L59.2 38.5L58.8 39.3L58.5 40.2L58.2 41.1L58.0 42.1L57.8 43.2L57.7 44.4L57.8 45.6L57.8 46.8L58.0 48.1L58.3 49.5L58.6 50.9L59.0 52.4L59.5 53.9L60.1 55.4L60.8 57.0L61.5 58.5L62.4 60.1L63.3 61.8L64.3 63.4L65.4 65.0L66.5 66.7L67.8 68.3L69.1 70.0L70.5 71.6L72.0 73.2L73.5 74.8L75.1 76.4L76.7 77.9L78.5 79.5L80.3 80.9L82.1 82.4L84.0 83.8L85.9 85.2L87.9 86.5L89.9 87.8L92.0 89.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M92.0 89.0L94.0 90.2L96.2 91.3L98.3 92.3L100.4 93.3L102.6 94.3L104.8 95.1L107.0 95.9L109.1 96.7L111.3 97.3L113.5 97.9L115.6 98.4L117.7 98.9L119.8 99.3L121.9 99.6L124.0 99.9L126.0 100.1L127.9 100.2L129.8 100.2L131.7 100.2L133.5 100.1L135.3 100.0L136.9 99.8L138.6 99.6L140.1 99.2L141.6 98.9L143.0 98.5L144.3 98.0L145.5 97.5L146.6 96.9L147.7 96.3L148.6 95.7L149.5 95.1L150.3 94.4L150.9 93.6L151.5 92.9L152.0 92.1L152.3 91.4L152.6 90.6L152.7 89.8L152.8 89.0" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M152.6 94.4L137.5 95.4L141.6 104.7Z" fill="#c0392b"/><text x="153" y="105" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="178" y="83" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="99" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">0 ≤ θ ≤ π</div></div></div></figure>

== 驗算與錯法
**代點驗算。** $\theta=\frac\pi3$：$r=2\cos\pi=-2$，$x=-2\cos\frac\pi3=-1$，$y=-2\sin\frac\pi3=-\sqrt3$。點在第三象限，方向角 $\frac{4\pi}3$，是左下花瓣的尖端。三個尖端的方向是 $0$、$\frac{2\pi}3$、$\frac{4\pi}3$，平均分布，合理。

**常見錯法。** 看到 $r\lt0$ 就跳過不畫，或畫在 $\theta$ 的方向。在 $0\le\theta\le\pi$ 跳過這些點，會少掉一瓣半；畫在 $\theta$ 的方向，轉完 $2\pi$ 會出現六瓣。
:::

:::note 用對稱性少描一半
把 $\theta$ 換成 $-\theta$ 方程式不變，圖形對極軸（$x$ 軸）對稱。$r=f(\cos\theta)$ 都是這樣，例如 $r=2-2\cos\theta$。把 $\theta$ 換成 $\pi-\theta$ 方程式不變，圖形對 $\theta=\frac\pi2$（$y$ 軸）對稱。$r=f(\sin\theta)$ 都是這樣。
:::

### 極座標曲線的切線

極座標曲線就是參數曲線，參數是 $\theta$：
$$x=f(\theta)\cos\theta,\qquad y=f(\theta)\sin\theta$$
所以斜率用定理 10.7，再加上乘法法則。

:::theorem 10.11（極座標形式的斜率 Slope in polar form）
若 $f$ 是 $\theta$ 的可微函數，則 $r=f(\theta)$ 的圖形在點 $(r,\theta)$ 的切線斜率是
$$\frac{dy}{dx}=\frac{dy/d\theta}{dx/d\theta}=\frac{f(\theta)\cos\theta+f'(\theta)\sin\theta}{-f(\theta)\sin\theta+f'(\theta)\cos\theta}$$
其中 $\frac{dx}{d\theta}\ne0$。
:::

- **$\frac{dy}{dx}$ 不是 $f'(\theta)$。** $f'(\theta)=\frac{dr}{d\theta}$ 是「轉動時半徑變化多快」。圓 $r=2$ 的 $f'=0$，但圓的切線不會處處水平。
- 不用背右邊那個分式。記得 $x=r\cos\theta$、$y=r\sin\theta$，當場微分就有了。

由定理 10.11 得到三個觀察，和 10.3 相同：

1. $\frac{dy}{d\theta}=0$ 而 $\frac{dx}{d\theta}\ne0$：水平切線。
2. $\frac{dx}{d\theta}=0$ 而 $\frac{dy}{d\theta}\ne0$：鉛直切線。
3. 兩個同時是 $0$：不能下結論。

:::example ee10/10.4/5 圓的水平與鉛直切線 [fold]
求 $r=\sin\theta$（$0\le\theta\le\pi$）的水平切線與鉛直切線。

== 步驟
**寫成參數式**

- $x=r\cos\theta=\sin\theta\cos\theta$ :: 代入 $r=\sin\theta$。
- $y=r\sin\theta=\sin^2\theta$ :: 同上。

**微分**

- $\frac{dx}{d\theta}=\cos^2\theta-\sin^2\theta=\cos2\theta$ :: 乘法法則，再用倍角公式。
- $\frac{dy}{d\theta}=2\sin\theta\cos\theta=\sin2\theta$ :: 連鎖律，再用倍角公式。

**鉛直切線**

- $\cos2\theta=0\Rightarrow\theta=\frac\pi4,\frac{3\pi}4$ :: $0\le2\theta\le2\pi$，所以 $2\theta=\frac\pi2,\frac{3\pi}2$。
- 這時 $\sin2\theta=\pm1\ne0$ :: 確認另一個導數不是 $0$。
- $(r,\theta)=\left(\frac{\sqrt2}2,\frac\pi4\right),\ \left(\frac{\sqrt2}2,\frac{3\pi}4\right)$ :: 直角座標是 $\left(\pm\frac12,\frac12\right)$，切線 $x=\frac12$ 和 $x=-\frac12$。

**水平切線**

- $\sin2\theta=0\Rightarrow\theta=0,\frac\pi2,\pi$ :: $2\theta=0,\pi,2\pi$。
- 這時 $\cos2\theta=\pm1\ne0$ :: 都是真的水平切線。
- $\theta=0$ 和 $\theta=\pi$ 都是極點 $(0,0)$ :: $\sin0=\sin\pi=0$，是同一點。切線 $y=0$。
- $\theta=\frac\pi2$：$(r,\theta)=\left(1,\frac\pi2\right)$ :: 直角座標 $(0,1)$，切線 $y=1$。

== 圖形
<figure data-fig="ee5" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 330 265" role="img" aria-label="兩條水平切線（綠）、兩條鉛直切線（紫）" style="width:100%;max-width:370px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 209.9H308.0M165.0 243.0V22.0" stroke="#77716a" fill="none"/><path d="M165.0 209.9L168.0 209.9L170.9 209.7L173.8 209.4L176.8 209.0L179.7 208.5L182.6 207.8L185.4 207.1L188.3 206.2L191.0 205.3L193.8 204.2L196.5 203.0L199.2 201.7L201.8 200.3L204.3 198.8L206.8 197.3L209.2 195.6L211.6 193.8L213.9 191.9L216.1 190.0L218.2 187.9L220.3 185.8L222.2 183.6L224.1 181.3L225.9 178.9L227.6 176.5L229.2 174.0L230.7 171.5L232.1 168.9L233.3 166.2L234.5 163.5L235.6 160.8L236.6 158.0L237.4 155.2L238.2 152.3L238.8 149.4L239.3 146.5L239.7 143.6L240.0 140.7L240.2 137.7L240.3 134.8L240.2 131.8L240.0 128.9L239.7 125.9L239.3 123.0L238.8 120.1L238.2 117.2L237.4 114.4L236.6 111.5L235.6 108.7L234.5 106.0L233.3 103.3L232.1 100.6L230.7 98.0L229.2 95.5L227.6 93.0L225.9 90.6L224.1 88.2L222.2 85.9L220.3 83.7L218.2 81.6L216.1 79.6L213.9 77.6L211.6 75.7L209.2 73.9L206.8 72.3L204.3 70.7L201.8 69.2L199.2 67.8L196.5 66.5L193.8 65.3L191.0 64.2L188.3 63.3L185.4 62.4L182.6 61.7L179.7 61.0L176.8 60.5L173.8 60.1L170.9 59.8L168.0 59.6L165.0 59.6L162.0 59.6L159.1 59.8L156.2 60.1L153.2 60.5L150.3 61.0L147.4 61.7L144.6 62.4L141.7 63.3L139.0 64.2L136.2 65.3L133.5 66.5L130.8 67.8L128.2 69.2L125.7 70.7L123.2 72.3L120.8 73.9L118.4 75.7L116.1 77.6L113.9 79.6L111.8 81.6L109.7 83.7L107.8 85.9L105.9 88.2L104.1 90.6L102.4 93.0L100.8 95.5L99.3 98.0L97.9 100.6L96.7 103.3L95.5 106.0L94.4 108.7L93.4 111.5L92.6 114.4L91.8 117.2L91.2 120.1L90.7 123.0L90.3 125.9L90.0 128.9L89.8 131.8L89.7 134.8L89.8 137.7L90.0 140.7L90.3 143.6L90.7 146.5L91.2 149.4L91.8 152.3L92.6 155.2L93.4 158.0L94.4 160.8L95.5 163.5L96.7 166.2L97.9 168.9L99.3 171.5L100.8 174.0L102.4 176.5L104.1 178.9L105.9 181.3L107.8 183.6L109.7 185.8L111.8 187.9L113.9 190.0L116.1 191.9L118.4 193.8L120.8 195.6L123.2 197.3L125.7 198.8L128.2 200.3L130.8 201.7L133.5 203.0L136.2 204.2L139.0 205.3L141.7 206.2L144.6 207.1L147.4 207.8L150.3 208.5L153.2 209.0L156.2 209.4L159.1 209.7L162.0 209.9L165.0 209.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M89.7 59.6L240.3 59.6" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M74.7 209.9L255.3 209.9" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M240.3 194.9L240.3 74.6" stroke="#8e44ad" stroke-width="2.4" fill="none"/><path d="M89.7 194.9L89.7 74.6" stroke="#8e44ad" stroke-width="2.4" fill="none"/><path d="M224.6 181.4L211.0 188.0L218.4 195.1Z" fill="#2c3e7a"/><path d="M95.5 104.9L106.9 95.0L98.0 90.0Z" fill="#2c3e7a"/><circle cx="165.0" cy="209.9" r="4.6" fill="#c0392b"/><circle cx="165.0" cy="59.6" r="4.6" fill="#c0392b"/><circle cx="240.3" cy="134.8" r="4.6" fill="#c0392b"/><circle cx="89.7" cy="134.8" r="4.6" fill="#c0392b"/><text x="318" y="204" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="172" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="173" y="52" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/2</text><text x="248" y="139" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/4</text><text x="82" y="139" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">θ = 3π/4</text><text x="165" y="229" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = 0、π</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">兩條水平切線（綠）、兩條鉛直切線（紫）</div></div></div></figure>

== 驗算與錯法
**換成直角座標驗算。** 兩邊乘 $r$：$r^2=r\sin\theta$，$x^2+y^2=y$，配方得 $x^2+\left(y-\frac12\right)^2=\frac14$。圓心 $\left(0,\frac12\right)$、半徑 $\frac12$，最高點 $(0,1)$、最低點 $(0,0)$、最左最右 $\left(\pm\frac12,\frac12\right)$，完全一致。

**常見錯法。** 令 $\frac{dr}{d\theta}=\cos\theta=0$，以為只有 $\theta=\frac\pi2$ 有水平切線。$\frac{dr}{d\theta}=0$ 是 $r$ 的極值，不是水平切線。
:::

:::example ch10/10.4/6 心臟線的水平與鉛直切線
求 $r=2(1-\cos\theta)$ 圖形的水平切線與鉛直切線。

== 步驟
**$\frac{dy}{d\theta}=0$**

- $y=r\sin\theta=2(1-\cos\theta)\sin\theta$ :: 用 $y=r\sin\theta$。
- $\frac{dy}{d\theta}=2\left[\sin\theta\cdot\sin\theta+(1-\cos\theta)\cos\theta\right]$ :: 乘法法則，$(1-\cos\theta)'=\sin\theta$。
- $=2\left[(1-\cos^2\theta)+\cos\theta-\cos^2\theta\right]$ :: $\sin^2\theta$ 換成 $1-\cos^2\theta$，全部變成 $\cos\theta$。
- $=-2(2\cos^2\theta-\cos\theta-1)$ :: 整理成 $\cos\theta$ 的二次式。
- $=-2(2\cos\theta+1)(\cos\theta-1)$ :: 分解因式。
- $\cos\theta=-\frac12$ 或 $\cos\theta=1$，得 $\theta=\frac{2\pi}3,\frac{4\pi}3,0$ :: 在 $0\le\theta\lt2\pi$ 的解。

**$\frac{dx}{d\theta}=0$**

- $x=r\cos\theta=2\cos\theta-2\cos^2\theta$ :: 用 $x=r\cos\theta$ 並展開。
- $\frac{dx}{d\theta}=-2\sin\theta+4\cos\theta\sin\theta=2\sin\theta(2\cos\theta-1)$ :: $\cos^2\theta$ 的導數是 $-2\cos\theta\sin\theta$，乘 $-2$ 變正。
- $\sin\theta=0$ 或 $\cos\theta=\frac12$，得 $\theta=0,\pi,\frac\pi3,\frac{5\pi}3$ :: 在 $0\le\theta\lt2\pi$ 的解。

**比對兩張清單**

- 水平切線：$\left(3,\frac{2\pi}3\right),\ \left(3,\frac{4\pi}3\right)$ :: 只在第一張清單。$r=2\left(1+\frac12\right)=3$。
- 鉛直切線：$\left(1,\frac\pi3\right),\ \left(1,\frac{5\pi}3\right),\ (4,\pi)$ :: 只在第二張清單。$r=2\left(1-\frac12\right)=1$；$r=2(1+1)=4$。
- $\theta=0$ 兩張清單都有，不能下結論 :: 看圖：曲線在極點有尖點。

== 圖形
<figure data-fig="ex46" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:400px;text-align:center"><svg viewBox="0 0 360 355" role="img" aria-label="水平切線綠色，鉛直切線紫色" style="width:100%;max-width:400px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 179.9H338.0M247.0 333.0V22.0" stroke="#77716a" fill="none"/><path d="M247.0 179.9L247.1 179.9L247.2 179.9L247.3 179.9L247.6 179.8L247.8 179.8L248.2 179.7L248.6 179.6L249.1 179.5L249.6 179.3L250.2 179.0L250.8 178.8L251.5 178.4L252.2 178.1L253.0 177.6L253.8 177.1L254.6 176.5L255.4 175.9L256.3 175.2L257.2 174.4L258.1 173.5L259.1 172.5L260.0 171.5L260.9 170.4L261.8 169.2L262.7 167.9L263.6 166.5L264.5 165.0L265.3 163.4L266.1 161.8L266.9 160.1L267.6 158.3L268.2 156.4L268.8 154.4L269.4 152.3L269.8 150.2L270.2 148.0L270.5 145.7L270.8 143.3L270.9 140.9L271.0 138.5L270.9 135.9L270.8 133.3L270.5 130.7L270.1 128.0L269.7 125.3L269.0 122.6L268.3 119.8L267.5 117.0L266.5 114.2L265.4 111.4L264.2 108.6L262.8 105.8L261.3 102.9L259.7 100.2L257.9 97.4L256.0 94.7L254.0 92.0L251.8 89.3L249.5 86.7L247.0 84.2L244.5 81.7L241.8 79.3L238.9 77.0L236.0 74.8L232.9 72.6L229.7 70.6L226.4 68.7L223.0 66.8L219.5 65.1L215.8 63.5L212.1 62.1L208.3 60.8L204.4 59.6L200.4 58.5L196.4 57.7L192.2 56.9L188.1 56.3L183.8 55.9L179.5 55.7L175.2 55.6L170.9 55.7L166.5 55.9L162.1 56.4L157.7 57.0L153.2 57.8L148.8 58.7L144.5 59.9L140.1 61.2L135.7 62.7L131.4 64.4L127.2 66.2L123.0 68.3L118.8 70.5L114.8 72.9L110.8 75.4L106.9 78.1L103.1 81.0L99.4 84.1L95.8 87.3L92.3 90.6L88.9 94.1L85.7 97.7L82.6 101.5L79.6 105.4L76.8 109.4L74.2 113.6L71.7 117.8L69.3 122.2L67.2 126.7L65.2 131.2L63.4 135.8L61.7 140.5L60.3 145.3L59.0 150.1L58.0 155.0L57.1 159.9L56.4 164.9L55.9 169.9L55.6 174.9L55.5 179.9L55.6 184.9L55.9 189.9L56.4 194.9L57.1 199.8L58.0 204.8L59.0 209.6L60.3 214.5L61.7 219.2L63.4 224.0L65.2 228.6L67.2 233.1L69.3 237.6L71.7 241.9L74.2 246.2L76.8 250.3L79.6 254.4L82.6 258.3L85.7 262.0L88.9 265.7L92.3 269.2L95.8 272.5L99.4 275.7L103.1 278.8L106.9 281.6L110.8 284.4L114.8 286.9L118.8 289.3L123.0 291.5L127.2 293.5L131.4 295.4L135.7 297.1L140.1 298.6L144.5 299.9L148.8 301.1L153.2 302.0L157.7 302.8L162.1 303.4L166.5 303.9L170.9 304.1L175.2 304.2L179.5 304.1L183.8 303.9L188.1 303.4L192.2 302.9L196.4 302.1L200.4 301.2L204.4 300.2L208.3 299.0L212.1 297.7L215.8 296.2L219.5 294.7L223.0 293.0L226.4 291.1L229.7 289.2L232.9 287.1L236.0 285.0L238.9 282.8L241.8 280.5L244.5 278.1L247.0 275.6L249.5 273.0L251.8 270.5L254.0 267.8L256.0 265.1L257.9 262.4L259.7 259.6L261.3 256.8L262.8 254.0L264.2 251.2L265.4 248.4L266.5 245.6L267.5 242.8L268.3 240.0L269.0 237.2L269.7 234.5L270.1 231.8L270.5 229.1L270.8 226.4L270.9 223.9L271.0 221.3L270.9 218.9L270.8 216.4L270.5 214.1L270.2 211.8L269.8 209.6L269.4 207.5L268.8 205.4L268.2 203.4L267.6 201.5L266.9 199.7L266.1 198.0L265.3 196.3L264.5 194.8L263.6 193.3L262.7 191.9L261.8 190.6L260.9 189.4L260.0 188.3L259.1 187.3L258.1 186.3L257.2 185.4L256.3 184.6L255.4 183.9L254.6 183.3L253.8 182.7L253.0 182.2L252.2 181.7L251.5 181.3L250.8 181.0L250.2 180.7L249.6 180.5L249.1 180.3L248.6 180.2L248.2 180.1L247.8 180.0L247.6 179.9L247.3 179.9L247.2 179.9L247.1 179.9L247.0 179.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M132.1 55.6L218.3 55.6" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M132.1 304.2L218.3 304.2" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M271.0 171.9L271.0 105.0" stroke="#8e44ad" stroke-width="2.4" fill="none"/><path d="M55.5 213.4L55.5 146.4" stroke="#8e44ad" stroke-width="2.4" fill="none"/><path d="M271.0 254.8L271.0 187.8" stroke="#8e44ad" stroke-width="2.4" fill="none"/><path d="M248.3 85.0L253.2 99.2L261.2 92.8Z" fill="#2c3e7a"/><circle cx="271.0" cy="138.5" r="4.6" fill="#c0392b"/><circle cx="175.2" cy="55.6" r="4.6" fill="#c0392b"/><circle cx="55.5" cy="179.9" r="4.6" fill="#c0392b"/><circle cx="175.2" cy="304.2" r="4.6" fill="#c0392b"/><circle cx="271.0" cy="221.3" r="4.6" fill="#c0392b"/><circle cx="247.0" cy="179.9" r="4.6" fill="#a86b07"/><text x="348" y="174" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="254" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="279" y="132" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(1, π/3)</text><text x="175" y="47" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">(3, 2π/3)</text><text x="65" y="171" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(4, π)</text><text x="175" y="324" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">(3, 4π/3)</text><text x="279" y="235" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">(1, 5π/3)</text><text x="238" y="173" font-size="13" font-weight="600" fill="#a86b07" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">尖點</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">水平切線綠色，鉛直切線紫色</div></div></div></figure>

== 極點的切線方向
$\theta=0$ 時兩個導數都是 $0$，改算極限。把上面兩個導數相除，用和差化積整理：
$$\frac{dy}{dx}=\frac{\cos\theta-\cos2\theta}{\sin2\theta-\sin\theta}=\frac{2\sin\frac{3\theta}2\sin\frac\theta2}{2\cos\frac{3\theta}2\sin\frac\theta2}=\tan\frac{3\theta}2$$
$\theta\to0$ 時斜率趨近 $0$。兩側都貼著 $x$ 軸進入極點，所以尖點的切線方向是水平的。這個式子也重新給出其他答案：$\tan\frac{3\theta}2=0$ 在 $\theta=\frac{2\pi}3,\frac{4\pi}3$，沒有定義在 $\theta=\frac\pi3,\pi,\frac{5\pi}3$。

== 驗算與錯法
**換成直角座標看位置。** $\left(3,\frac{2\pi}3\right)$ 是 $\left(-\frac32,\frac{3\sqrt3}2\right)\approx(-1.5,2.60)$，附近的 $y$ 值：$\theta=2.0$ 時 $y\approx2.575$，$\theta=2.2$ 時 $y\approx2.569$，都比 $2.598$ 小，真的是最高點。

**常見錯法一。** 把 $\theta=0$ 同時列為水平切線和鉛直切線。兩個導數同時是 $0$，公式沒有給出資訊。

**常見錯法二。** 解 $\frac{dy}{d\theta}=0$ 時兩邊除以 $(\cos\theta-1)$，漏掉 $\theta=0$，就不會發現它需要特別處理。
:::

:::theorem 10.12（極點的切線 Tangent lines at the pole）
若 $f(\alpha)=0$ 而且 $f'(\alpha)\ne0$，則直線 $\theta=\alpha$ 是 $r=f(\theta)$ 的圖形在極點的切線。
:::

:::proof 代入定理 10.11
在 $\theta=\alpha$，$f(\alpha)=0$，有 $f(\alpha)$ 的項都消失：
$$\frac{dy}{dx}=\frac{0+f'(\alpha)\sin\alpha}{0+f'(\alpha)\cos\alpha}=\tan\alpha$$
斜率 $\tan\alpha$、通過極點的直線就是 $\theta=\alpha$。約掉 $f'(\alpha)$ 需要它不是 $0$。$\cos\alpha=0$ 時分母是 $0$、分子不是 $0$，是鉛直切線，也就是直線 $\theta=\frac\pi2$，結論仍然成立。
:::

例題 4 的 $r=2\cos3\theta$ 在 $\theta=\frac\pi6,\frac\pi2,\frac{5\pi}6$ 時 $r=0$，而 $f'(\theta)=-6\sin3\theta$ 在這三個角度是 $\pm6$，不是 $0$。所以它在極點有三條切線，正好是花瓣之間的分界線。

例題 6 的心臟線 $f(0)=0$，但 $f'(0)=2\sin0=0$，**不能用這個定理**，所以才要另外算極限。

### 常見的極座標圖形

有些圖形用極座標寫，比直角座標簡單得多。圓心在原點、半徑 $a$ 的圓只要寫 $r=a$。以下 $a\gt0$、$b\gt0$。

**蚶線**（limaçon）$r=a\pm b\cos\theta$、$r=a\pm b\sin\theta$，由 $\frac ab$ 決定形狀：

<figure data-fig="lima" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="a/b &lt; 1：有內圈" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M62.3 148.0V22.0" stroke="#77716a" fill="none"/><path d="M137.9 85.0L137.9 83.7L137.8 82.4L137.7 81.0L137.6 79.7L137.4 78.4L137.2 77.1L137.0 75.8L136.7 74.5L136.4 73.3L136.0 72.0L135.6 70.8L135.2 69.5L134.7 68.3L134.2 67.1L133.7 65.9L133.1 64.7L132.5 63.5L131.9 62.4L131.2 61.3L130.5 60.2L129.8 59.1L129.0 58.1L128.2 57.0L127.4 56.0L126.6 55.0L125.7 54.1L124.8 53.2L123.9 52.3L122.9 51.4L121.9 50.6L121.0 49.8L119.9 49.0L118.9 48.3L117.9 47.5L116.8 46.9L115.7 46.2L114.6 45.6L113.5 45.0L112.3 44.5L111.2 44.0L110.0 43.5L108.9 43.1L107.7 42.7L106.5 42.3L105.3 42.0L104.1 41.7L102.9 41.4L101.7 41.2L100.5 41.0L99.3 40.9L98.1 40.8L96.9 40.7L95.7 40.7L94.5 40.6L93.4 40.7L92.2 40.7L91.0 40.8L89.8 41.0L88.7 41.1L87.5 41.4L86.4 41.6L85.3 41.9L84.1 42.2L83.1 42.5L82.0 42.9L80.9 43.3L79.9 43.7L78.8 44.1L77.8 44.6L76.8 45.1L75.9 45.7L74.9 46.2L74.0 46.8L73.1 47.4L72.2 48.1L71.4 48.7L70.5 49.4L69.7 50.1L69.0 50.8L68.2 51.6L67.5 52.3L66.8 53.1L66.1 53.9L65.5 54.7L64.9 55.5L64.3 56.4L63.8 57.2L63.3 58.1L62.8 58.9L62.3 59.8L61.9 60.7L61.5 61.6L61.1 62.5L60.8 63.4L60.5 64.3L60.2 65.2L60.0 66.1L59.8 67.0L59.6 67.9L59.5 68.8L59.3 69.7L59.3 70.6L59.2 71.5L59.2 72.4L59.2 73.3L59.2 74.1L59.3 75.0L59.3 75.8L59.5 76.7L59.6 77.5L59.8 78.3L60.0 79.1L60.2 79.9L60.4 80.7L60.7 81.5L61.0 82.2L61.3 82.9L61.6 83.6L61.9 84.3L62.3 85.0L62.7 85.6L63.1 86.3L63.5 86.9L64.0 87.5L64.4 88.0L64.9 88.6L65.4 89.1L65.9 89.6L66.4 90.1L66.9 90.5L67.5 90.9L68.0 91.3L68.6 91.7L69.1 92.1L69.7 92.4L70.3 92.7L70.8 93.0L71.4 93.2L72.0 93.4L72.6 93.6L73.2 93.8L73.8 93.9L74.3 94.1L74.9 94.2L75.5 94.2L76.1 94.3L76.6 94.3L77.2 94.3L77.8 94.3L78.3 94.2L78.8 94.2L79.4 94.1L79.9 93.9L80.4 93.8L80.9 93.7L81.4 93.5L81.8 93.3L82.3 93.1L82.7 92.8L83.1 92.6L83.6 92.3L83.9 92.0L84.3 91.7L84.7 91.4L85.0 91.1L85.3 90.7L85.6 90.4L85.9 90.0L86.1 89.6L86.4 89.2L86.6 88.8L86.8 88.4L87.0 88.0L87.1 87.6L87.2 87.2L87.3 86.7L87.4 86.3L87.5 85.9L87.5 85.4L87.5 85.0L87.5 84.6L87.5 84.1L87.4 83.7L87.3 83.3L87.2 82.8L87.1 82.4L87.0 82.0L86.8 81.6L86.6 81.2L86.4 80.8L86.1 80.4L85.9 80.0L85.6 79.6L85.3 79.3L85.0 78.9L84.7 78.6L84.3 78.3L83.9 78.0L83.6 77.7L83.1 77.4L82.7 77.2L82.3 76.9L81.8 76.7L81.4 76.5L80.9 76.3L80.4 76.2L79.9 76.1L79.4 75.9L78.8 75.8L78.3 75.8L77.8 75.7L77.2 75.7L76.6 75.7L76.1 75.7L75.5 75.8L74.9 75.8L74.3 75.9L73.8 76.1L73.2 76.2L72.6 76.4L72.0 76.6L71.4 76.8L70.8 77.0L70.3 77.3L69.7 77.6L69.1 77.9L68.6 78.3L68.0 78.7L67.5 79.1L66.9 79.5L66.4 79.9L65.9 80.4L65.4 80.9L64.9 81.4L64.4 82.0L64.0 82.5L63.5 83.1L63.1 83.7L62.7 84.4L62.3 85.0L61.9 85.7L61.6 86.4L61.3 87.1L61.0 87.8L60.7 88.5L60.4 89.3L60.2 90.1L60.0 90.9L59.8 91.7L59.6 92.5L59.5 93.3L59.3 94.2L59.3 95.0L59.2 95.9L59.2 96.7L59.2 97.6L59.2 98.5L59.3 99.4L59.3 100.3L59.5 101.2L59.6 102.1L59.8 103.0L60.0 103.9L60.2 104.8L60.5 105.7L60.8 106.6L61.1 107.5L61.5 108.4L61.9 109.3L62.3 110.2L62.8 111.1L63.3 111.9L63.8 112.8L64.3 113.6L64.9 114.5L65.5 115.3L66.1 116.1L66.8 116.9L67.5 117.7L68.2 118.4L69.0 119.2L69.7 119.9L70.5 120.6L71.4 121.3L72.2 121.9L73.1 122.6L74.0 123.2L74.9 123.8L75.9 124.3L76.8 124.9L77.8 125.4L78.8 125.9L79.9 126.3L80.9 126.7L82.0 127.1L83.1 127.5L84.1 127.8L85.3 128.1L86.4 128.4L87.5 128.6L88.7 128.9L89.8 129.0L91.0 129.2L92.2 129.3L93.4 129.3L94.5 129.4L95.7 129.3L96.9 129.3L98.1 129.2L99.3 129.1L100.5 129.0L101.7 128.8L102.9 128.6L104.1 128.3L105.3 128.0L106.5 127.7L107.7 127.3L108.9 126.9L110.0 126.5L111.2 126.0L112.3 125.5L113.5 125.0L114.6 124.4L115.7 123.8L116.8 123.1L117.9 122.5L118.9 121.7L119.9 121.0L121.0 120.2L121.9 119.4L122.9 118.6L123.9 117.7L124.8 116.8L125.7 115.9L126.6 115.0L127.4 114.0L128.2 113.0L129.0 111.9L129.8 110.9L130.5 109.8L131.2 108.7L131.9 107.6L132.5 106.5L133.1 105.3L133.7 104.1L134.2 102.9L134.7 101.7L135.2 100.5L135.6 99.2L136.0 98.0L136.4 96.7L136.7 95.5L137.0 94.2L137.2 92.9L137.4 91.6L137.6 90.3L137.7 89.0L137.8 87.6L137.9 86.3L137.9 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="69" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">a/b &lt; 1：有內圈</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="a/b = 1：心臟線" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M62.3 148.0V22.0" stroke="#77716a" fill="none"/><path d="M137.9 85.0L137.9 83.7L137.9 82.4L137.8 81.0L137.6 79.7L137.5 78.4L137.3 77.1L137.1 75.8L136.8 74.5L136.5 73.2L136.2 72.0L135.8 70.7L135.5 69.5L135.0 68.2L134.6 67.0L134.1 65.8L133.6 64.6L133.0 63.4L132.5 62.2L131.9 61.1L131.2 59.9L130.6 58.8L129.9 57.7L129.1 56.6L128.4 55.6L127.6 54.5L126.8 53.5L126.0 52.5L125.2 51.6L124.3 50.6L123.4 49.7L122.5 48.8L121.6 48.0L120.6 47.1L119.6 46.3L118.6 45.6L117.6 44.8L116.6 44.1L115.6 43.4L114.5 42.7L113.5 42.1L112.4 41.5L111.3 40.9L110.2 40.4L109.1 39.9L107.9 39.4L106.8 38.9L105.7 38.5L104.5 38.1L103.4 37.8L102.2 37.4L101.1 37.1L99.9 36.9L98.8 36.6L97.6 36.4L96.4 36.3L95.3 36.1L94.1 36.0L93.0 36.0L91.8 35.9L90.7 35.9L89.5 35.9L88.4 36.0L87.3 36.0L86.2 36.1L85.0 36.3L83.9 36.4L82.9 36.6L81.8 36.8L80.7 37.1L79.7 37.3L78.6 37.6L77.6 37.9L76.6 38.3L75.6 38.6L74.6 39.0L73.7 39.4L72.7 39.9L71.8 40.3L70.9 40.8L70.0 41.3L69.2 41.8L68.3 42.4L67.5 42.9L66.7 43.5L65.9 44.1L65.1 44.7L64.4 45.3L63.7 45.9L63.0 46.5L62.3 47.2L61.7 47.9L61.0 48.5L60.4 49.2L59.9 49.9L59.3 50.6L58.8 51.3L58.3 52.1L57.8 52.8L57.3 53.5L56.9 54.2L56.5 55.0L56.1 55.7L55.7 56.5L55.4 57.2L55.1 57.9L54.8 58.7L54.5 59.4L54.2 60.2L54.0 60.9L53.8 61.6L53.6 62.4L53.5 63.1L53.3 63.8L53.2 64.5L53.1 65.2L53.0 65.9L53.0 66.6L52.9 67.3L52.9 68.0L52.9 68.6L52.9 69.3L52.9 69.9L52.9 70.6L53.0 71.2L53.1 71.8L53.2 72.4L53.3 73.0L53.4 73.6L53.5 74.1L53.6 74.7L53.8 75.2L54.0 75.7L54.1 76.2L54.3 76.7L54.5 77.2L54.7 77.6L54.9 78.1L55.1 78.5L55.3 78.9L55.5 79.3L55.8 79.7L56.0 80.1L56.2 80.4L56.5 80.8L56.7 81.1L57.0 81.4L57.2 81.7L57.4 82.0L57.7 82.2L57.9 82.5L58.2 82.7L58.4 82.9L58.6 83.1L58.9 83.3L59.1 83.5L59.3 83.7L59.6 83.8L59.8 84.0L60.0 84.1L60.2 84.2L60.4 84.3L60.6 84.4L60.7 84.5L60.9 84.6L61.1 84.7L61.2 84.7L61.4 84.8L61.5 84.8L61.6 84.9L61.8 84.9L61.9 84.9L62.0 84.9L62.0 85.0L62.1 85.0L62.2 85.0L62.2 85.0L62.3 85.0L62.3 85.0L62.3 85.0L62.3 85.0L62.3 85.0L62.3 85.0L62.3 85.0L62.2 85.0L62.2 85.0L62.1 85.0L62.0 85.0L62.0 85.1L61.9 85.1L61.8 85.1L61.6 85.1L61.5 85.2L61.4 85.2L61.2 85.3L61.1 85.3L60.9 85.4L60.7 85.5L60.6 85.6L60.4 85.7L60.2 85.8L60.0 85.9L59.8 86.0L59.6 86.2L59.3 86.3L59.1 86.5L58.9 86.7L58.6 86.9L58.4 87.1L58.2 87.3L57.9 87.5L57.7 87.8L57.4 88.0L57.2 88.3L57.0 88.6L56.7 88.9L56.5 89.2L56.2 89.6L56.0 89.9L55.8 90.3L55.5 90.7L55.3 91.1L55.1 91.5L54.9 91.9L54.7 92.4L54.5 92.8L54.3 93.3L54.1 93.8L54.0 94.3L53.8 94.8L53.6 95.3L53.5 95.9L53.4 96.4L53.3 97.0L53.2 97.6L53.1 98.2L53.0 98.8L52.9 99.4L52.9 100.1L52.9 100.7L52.9 101.4L52.9 102.0L52.9 102.7L53.0 103.4L53.0 104.1L53.1 104.8L53.2 105.5L53.3 106.2L53.5 106.9L53.6 107.6L53.8 108.4L54.0 109.1L54.2 109.8L54.5 110.6L54.8 111.3L55.1 112.1L55.4 112.8L55.7 113.5L56.1 114.3L56.5 115.0L56.9 115.8L57.3 116.5L57.8 117.2L58.3 117.9L58.8 118.7L59.3 119.4L59.9 120.1L60.4 120.8L61.0 121.5L61.7 122.1L62.3 122.8L63.0 123.5L63.7 124.1L64.4 124.7L65.1 125.3L65.9 125.9L66.7 126.5L67.5 127.1L68.3 127.6L69.2 128.2L70.0 128.7L70.9 129.2L71.8 129.7L72.7 130.1L73.7 130.6L74.6 131.0L75.6 131.4L76.6 131.7L77.6 132.1L78.6 132.4L79.7 132.7L80.7 132.9L81.8 133.2L82.9 133.4L83.9 133.6L85.0 133.7L86.2 133.9L87.3 134.0L88.4 134.0L89.5 134.1L90.7 134.1L91.8 134.1L93.0 134.0L94.1 134.0L95.3 133.9L96.4 133.7L97.6 133.6L98.8 133.4L99.9 133.1L101.1 132.9L102.2 132.6L103.4 132.2L104.5 131.9L105.7 131.5L106.8 131.1L107.9 130.6L109.1 130.1L110.2 129.6L111.3 129.1L112.4 128.5L113.5 127.9L114.5 127.3L115.6 126.6L116.6 125.9L117.6 125.2L118.6 124.4L119.6 123.7L120.6 122.9L121.6 122.0L122.5 121.2L123.4 120.3L124.3 119.4L125.2 118.4L126.0 117.5L126.8 116.5L127.6 115.5L128.4 114.4L129.1 113.4L129.9 112.3L130.6 111.2L131.2 110.1L131.9 108.9L132.5 107.8L133.0 106.6L133.6 105.4L134.1 104.2L134.6 103.0L135.0 101.8L135.5 100.5L135.8 99.3L136.2 98.0L136.5 96.8L136.8 95.5L137.1 94.2L137.3 92.9L137.5 91.6L137.6 90.3L137.8 89.0L137.9 87.6L137.9 86.3L137.9 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="69" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">a/b = 1：心臟線</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="1 &lt; a/b &lt; 2：凹陷" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M62.3 148.0V22.0" stroke="#77716a" fill="none"/><path d="M137.9 85.0L137.9 83.7L137.9 82.4L137.8 81.0L137.7 79.7L137.5 78.4L137.3 77.1L137.1 75.8L136.9 74.5L136.6 73.2L136.3 72.0L136.0 70.7L135.6 69.4L135.2 68.2L134.8 66.9L134.3 65.7L133.9 64.5L133.4 63.3L132.8 62.1L132.2 60.9L131.6 59.8L131.0 58.6L130.4 57.5L129.7 56.4L129.0 55.3L128.3 54.2L127.5 53.2L126.7 52.2L125.9 51.2L125.1 50.2L124.3 49.2L123.4 48.3L122.5 47.4L121.6 46.5L120.7 45.6L119.8 44.8L118.8 44.0L117.8 43.2L116.8 42.4L115.8 41.7L114.8 41.0L113.8 40.3L112.7 39.6L111.7 39.0L110.6 38.4L109.5 37.8L108.4 37.3L107.3 36.7L106.2 36.3L105.1 35.8L104.0 35.4L102.8 35.0L101.7 34.6L100.6 34.2L99.4 33.9L98.3 33.6L97.1 33.4L96.0 33.1L94.8 32.9L93.7 32.8L92.6 32.6L91.4 32.5L90.3 32.4L89.1 32.4L88.0 32.3L86.9 32.3L85.8 32.3L84.7 32.4L83.6 32.4L82.5 32.5L81.4 32.7L80.3 32.8L79.2 33.0L78.2 33.2L77.1 33.4L76.1 33.6L75.1 33.9L74.1 34.2L73.1 34.5L72.1 34.8L71.1 35.2L70.2 35.5L69.2 35.9L68.3 36.3L67.4 36.7L66.5 37.2L65.6 37.6L64.8 38.1L63.9 38.6L63.1 39.1L62.3 39.6L61.5 40.2L60.8 40.7L60.0 41.3L59.3 41.9L58.6 42.4L57.9 43.0L57.2 43.6L56.6 44.2L56.0 44.9L55.4 45.5L54.8 46.1L54.2 46.8L53.6 47.4L53.1 48.1L52.6 48.7L52.1 49.4L51.6 50.1L51.2 50.7L50.8 51.4L50.3 52.1L49.9 52.8L49.6 53.4L49.2 54.1L48.9 54.8L48.6 55.5L48.2 56.1L48.0 56.8L47.7 57.5L47.4 58.1L47.2 58.8L47.0 59.5L46.8 60.1L46.6 60.8L46.4 61.4L46.3 62.1L46.1 62.7L46.0 63.3L45.9 63.9L45.8 64.5L45.7 65.1L45.6 65.7L45.5 66.3L45.4 66.9L45.4 67.5L45.4 68.0L45.3 68.6L45.3 69.1L45.3 69.7L45.3 70.2L45.3 70.7L45.3 71.2L45.4 71.7L45.4 72.2L45.4 72.7L45.5 73.2L45.5 73.7L45.5 74.1L45.6 74.6L45.7 75.0L45.7 75.4L45.8 75.8L45.8 76.2L45.9 76.6L46.0 77.0L46.0 77.4L46.1 77.8L46.2 78.2L46.3 78.5L46.3 78.9L46.4 79.2L46.5 79.5L46.5 79.9L46.6 80.2L46.7 80.5L46.7 80.8L46.8 81.1L46.8 81.4L46.9 81.7L46.9 82.0L47.0 82.3L47.0 82.6L47.1 82.9L47.1 83.1L47.1 83.4L47.1 83.7L47.2 83.9L47.2 84.2L47.2 84.5L47.2 84.7L47.2 85.0L47.2 85.3L47.2 85.5L47.2 85.8L47.2 86.1L47.1 86.3L47.1 86.6L47.1 86.9L47.1 87.1L47.0 87.4L47.0 87.7L46.9 88.0L46.9 88.3L46.8 88.6L46.8 88.9L46.7 89.2L46.7 89.5L46.6 89.8L46.5 90.1L46.5 90.5L46.4 90.8L46.3 91.1L46.3 91.5L46.2 91.8L46.1 92.2L46.0 92.6L46.0 93.0L45.9 93.4L45.8 93.8L45.8 94.2L45.7 94.6L45.7 95.0L45.6 95.4L45.5 95.9L45.5 96.3L45.5 96.8L45.4 97.3L45.4 97.8L45.4 98.3L45.3 98.8L45.3 99.3L45.3 99.8L45.3 100.3L45.3 100.9L45.3 101.4L45.4 102.0L45.4 102.5L45.4 103.1L45.5 103.7L45.6 104.3L45.7 104.9L45.8 105.5L45.9 106.1L46.0 106.7L46.1 107.3L46.3 107.9L46.4 108.6L46.6 109.2L46.8 109.9L47.0 110.5L47.2 111.2L47.4 111.9L47.7 112.5L48.0 113.2L48.2 113.9L48.6 114.5L48.9 115.2L49.2 115.9L49.6 116.6L49.9 117.2L50.3 117.9L50.8 118.6L51.2 119.3L51.6 119.9L52.1 120.6L52.6 121.3L53.1 121.9L53.6 122.6L54.2 123.2L54.8 123.9L55.4 124.5L56.0 125.1L56.6 125.8L57.2 126.4L57.9 127.0L58.6 127.6L59.3 128.1L60.0 128.7L60.8 129.3L61.5 129.8L62.3 130.4L63.1 130.9L63.9 131.4L64.8 131.9L65.6 132.4L66.5 132.8L67.4 133.3L68.3 133.7L69.2 134.1L70.2 134.5L71.1 134.8L72.1 135.2L73.1 135.5L74.1 135.8L75.1 136.1L76.1 136.4L77.1 136.6L78.2 136.8L79.2 137.0L80.3 137.2L81.4 137.3L82.5 137.5L83.6 137.6L84.7 137.6L85.8 137.7L86.9 137.7L88.0 137.7L89.1 137.6L90.3 137.6L91.4 137.5L92.6 137.4L93.7 137.2L94.8 137.1L96.0 136.9L97.1 136.6L98.3 136.4L99.4 136.1L100.6 135.8L101.7 135.4L102.8 135.0L104.0 134.6L105.1 134.2L106.2 133.7L107.3 133.3L108.4 132.7L109.5 132.2L110.6 131.6L111.7 131.0L112.7 130.4L113.8 129.7L114.8 129.0L115.8 128.3L116.8 127.6L117.8 126.8L118.8 126.0L119.8 125.2L120.7 124.4L121.6 123.5L122.5 122.6L123.4 121.7L124.3 120.8L125.1 119.8L125.9 118.8L126.7 117.8L127.5 116.8L128.3 115.8L129.0 114.7L129.7 113.6L130.4 112.5L131.0 111.4L131.6 110.2L132.2 109.1L132.8 107.9L133.4 106.7L133.9 105.5L134.3 104.3L134.8 103.1L135.2 101.8L135.6 100.6L136.0 99.3L136.3 98.0L136.6 96.8L136.9 95.5L137.1 94.2L137.3 92.9L137.5 91.6L137.7 90.3L137.8 89.0L137.9 87.6L137.9 86.3L137.9 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="69" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">1 &lt; a/b &lt; 2：凹陷</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="a/b ≥ 2：凸" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M62.3 148.0V22.0" stroke="#77716a" fill="none"/><path d="M137.9 85.0L137.9 83.7L137.9 82.4L137.8 81.0L137.7 79.7L137.5 78.4L137.4 77.1L137.2 75.8L137.0 74.5L136.7 73.2L136.4 71.9L136.1 70.7L135.8 69.4L135.4 68.1L135.0 66.9L134.6 65.6L134.1 64.4L133.7 63.2L133.2 62.0L132.6 60.8L132.1 59.6L131.5 58.4L130.9 57.3L130.3 56.2L129.6 55.0L128.9 53.9L128.2 52.9L127.5 51.8L126.7 50.8L126.0 49.7L125.2 48.7L124.3 47.7L123.5 46.8L122.7 45.8L121.8 44.9L120.9 44.0L120.0 43.1L119.0 42.3L118.1 41.4L117.1 40.6L116.2 39.8L115.2 39.1L114.2 38.3L113.2 37.6L112.1 36.9L111.1 36.2L110.0 35.6L109.0 35.0L107.9 34.4L106.8 33.8L105.7 33.3L104.6 32.8L103.5 32.3L102.4 31.8L101.3 31.4L100.1 31.0L99.0 30.6L97.9 30.3L96.7 29.9L95.6 29.6L94.5 29.3L93.3 29.1L92.2 28.9L91.0 28.7L89.9 28.5L88.7 28.4L87.6 28.2L86.5 28.1L85.3 28.1L84.2 28.0L83.1 28.0L82.0 28.0L80.8 28.0L79.7 28.1L78.6 28.1L77.5 28.2L76.4 28.3L75.4 28.5L74.3 28.6L73.2 28.8L72.2 29.0L71.2 29.2L70.1 29.5L69.1 29.7L68.1 30.0L67.1 30.3L66.1 30.6L65.2 31.0L64.2 31.3L63.3 31.7L62.3 32.1L61.4 32.5L60.5 32.9L59.6 33.3L58.7 33.8L57.9 34.3L57.0 34.7L56.2 35.2L55.4 35.7L54.6 36.2L53.8 36.8L53.0 37.3L52.3 37.8L51.6 38.4L50.8 39.0L50.1 39.6L49.5 40.1L48.8 40.7L48.1 41.3L47.5 41.9L46.9 42.6L46.3 43.2L45.7 43.8L45.1 44.4L44.5 45.1L44.0 45.7L43.5 46.4L43.0 47.0L42.5 47.7L42.0 48.3L41.5 49.0L41.1 49.7L40.6 50.3L40.2 51.0L39.8 51.6L39.4 52.3L39.1 53.0L38.7 53.6L38.3 54.3L38.0 55.0L37.7 55.6L37.4 56.3L37.1 57.0L36.8 57.6L36.5 58.3L36.2 58.9L36.0 59.6L35.7 60.2L35.5 60.9L35.3 61.5L35.1 62.2L34.9 62.8L34.7 63.4L34.5 64.1L34.4 64.7L34.2 65.3L34.0 65.9L33.9 66.5L33.8 67.1L33.6 67.8L33.5 68.4L33.4 69.0L33.3 69.6L33.2 70.1L33.1 70.7L33.0 71.3L32.9 71.9L32.8 72.5L32.8 73.1L32.7 73.6L32.6 74.2L32.6 74.8L32.5 75.3L32.5 75.9L32.4 76.4L32.4 77.0L32.3 77.5L32.3 78.1L32.3 78.6L32.2 79.2L32.2 79.7L32.2 80.2L32.2 80.8L32.1 81.3L32.1 81.8L32.1 82.4L32.1 82.9L32.1 83.4L32.1 83.9L32.1 84.5L32.1 85.0L32.1 85.5L32.1 86.1L32.1 86.6L32.1 87.1L32.1 87.6L32.1 88.2L32.1 88.7L32.2 89.2L32.2 89.8L32.2 90.3L32.2 90.8L32.3 91.4L32.3 91.9L32.3 92.5L32.4 93.0L32.4 93.6L32.5 94.1L32.5 94.7L32.6 95.2L32.6 95.8L32.7 96.4L32.8 96.9L32.8 97.5L32.9 98.1L33.0 98.7L33.1 99.3L33.2 99.9L33.3 100.4L33.4 101.0L33.5 101.6L33.6 102.2L33.8 102.9L33.9 103.5L34.0 104.1L34.2 104.7L34.4 105.3L34.5 105.9L34.7 106.6L34.9 107.2L35.1 107.8L35.3 108.5L35.5 109.1L35.7 109.8L36.0 110.4L36.2 111.1L36.5 111.7L36.8 112.4L37.1 113.0L37.4 113.7L37.7 114.4L38.0 115.0L38.3 115.7L38.7 116.4L39.1 117.0L39.4 117.7L39.8 118.4L40.2 119.0L40.6 119.7L41.1 120.3L41.5 121.0L42.0 121.7L42.5 122.3L43.0 123.0L43.5 123.6L44.0 124.3L44.5 124.9L45.1 125.6L45.7 126.2L46.3 126.8L46.9 127.4L47.5 128.1L48.1 128.7L48.8 129.3L49.5 129.9L50.1 130.4L50.8 131.0L51.6 131.6L52.3 132.2L53.0 132.7L53.8 133.2L54.6 133.8L55.4 134.3L56.2 134.8L57.0 135.3L57.9 135.7L58.7 136.2L59.6 136.7L60.5 137.1L61.4 137.5L62.3 137.9L63.3 138.3L64.2 138.7L65.2 139.0L66.1 139.4L67.1 139.7L68.1 140.0L69.1 140.3L70.1 140.5L71.2 140.8L72.2 141.0L73.2 141.2L74.3 141.4L75.4 141.5L76.4 141.7L77.5 141.8L78.6 141.9L79.7 141.9L80.8 142.0L82.0 142.0L83.1 142.0L84.2 142.0L85.3 141.9L86.5 141.9L87.6 141.8L88.7 141.6L89.9 141.5L91.0 141.3L92.2 141.1L93.3 140.9L94.5 140.7L95.6 140.4L96.7 140.1L97.9 139.7L99.0 139.4L100.1 139.0L101.3 138.6L102.4 138.2L103.5 137.7L104.6 137.2L105.7 136.7L106.8 136.2L107.9 135.6L109.0 135.0L110.0 134.4L111.1 133.8L112.1 133.1L113.2 132.4L114.2 131.7L115.2 130.9L116.2 130.2L117.1 129.4L118.1 128.6L119.0 127.7L120.0 126.9L120.9 126.0L121.8 125.1L122.7 124.2L123.5 123.2L124.3 122.3L125.2 121.3L126.0 120.3L126.7 119.2L127.5 118.2L128.2 117.1L128.9 116.1L129.6 115.0L130.3 113.8L130.9 112.7L131.5 111.6L132.1 110.4L132.6 109.2L133.2 108.0L133.7 106.8L134.1 105.6L134.6 104.4L135.0 103.1L135.4 101.9L135.8 100.6L136.1 99.3L136.4 98.1L136.7 96.8L137.0 95.5L137.2 94.2L137.4 92.9L137.5 91.6L137.7 90.3L137.8 89.0L137.9 87.6L137.9 86.3L137.9 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="69" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">a/b ≥ 2：凸</div></div></div></figure>

- $\frac ab\lt1$：$r$ 會變成負的，多出一個內圈。
- $\frac ab=1$：$r$ 剛好碰到 $0$，出現尖點，叫**心臟線**（cardioid）。
- $1\lt\frac ab\lt2$：$r$ 永遠是正的，但有一側凹進去。
- $\frac ab\ge2$：整條是凸的。

$\pm$ 和 $\cos$、$\sin$ 只決定朝向。圖上畫的是 $+\cos$，最遠點在右邊；$-\cos$ 在左邊，$+\sin$ 在上面，$-\sin$ 在下面。

**玫瑰線**（rose curve）$r=a\cos n\theta$、$r=a\sin n\theta$（$n\ge2$）：

<figure data-fig="roses" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="r = a cos 3θ：3 瓣" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M85.0 148.0V22.0" stroke="#77716a" fill="none"/><path d="M137.5 85.0L137.5 84.5L137.4 84.1L137.3 83.6L137.2 83.2L137.0 82.7L136.8 82.3L136.5 81.8L136.2 81.4L135.9 81.0L135.5 80.6L135.1 80.2L134.7 79.8L134.2 79.4L133.6 79.0L133.1 78.7L132.5 78.3L131.9 78.0L131.2 77.7L130.5 77.4L129.8 77.1L129.0 76.8L128.2 76.6L127.4 76.4L126.5 76.2L125.7 76.0L124.8 75.8L123.8 75.7L122.9 75.6L121.9 75.5L120.9 75.4L119.8 75.3L118.8 75.3L117.7 75.3L116.6 75.3L115.5 75.4L114.3 75.5L113.2 75.6L112.0 75.7L110.9 75.8L109.7 76.0L108.5 76.2L107.3 76.5L106.0 76.7L104.8 77.0L103.6 77.3L102.3 77.6L101.1 78.0L99.8 78.4L98.6 78.8L97.3 79.3L96.1 79.7L94.8 80.2L93.6 80.7L92.3 81.3L91.1 81.8L89.8 82.4L88.6 83.0L87.4 83.7L86.2 84.3L85.0 85.0L83.8 85.7L82.6 86.4L81.5 87.2L80.3 87.9L79.2 88.7L78.1 89.5L77.0 90.3L76.0 91.1L74.9 91.9L73.9 92.8L72.9 93.7L71.9 94.5L70.9 95.4L70.0 96.3L69.1 97.2L68.2 98.1L67.3 99.1L66.5 100.0L65.7 100.9L64.9 101.9L64.1 102.8L63.4 103.8L62.7 104.7L62.1 105.6L61.4 106.6L60.8 107.5L60.3 108.5L59.7 109.4L59.2 110.3L58.8 111.2L58.3 112.2L57.9 113.1L57.5 114.0L57.2 114.8L56.9 115.7L56.6 116.6L56.3 117.4L56.1 118.2L55.9 119.0L55.8 119.8L55.7 120.6L55.6 121.4L55.5 122.1L55.5 122.8L55.5 123.5L55.5 124.1L55.6 124.8L55.7 125.4L55.8 126.0L55.9 126.5L56.1 127.1L56.3 127.6L56.5 128.0L56.8 128.5L57.0 128.9L57.3 129.3L57.7 129.6L58.0 129.9L58.4 130.2L58.7 130.5L59.2 130.7L59.6 130.9L60.0 131.0L60.5 131.1L61.0 131.2L61.5 131.2L62.0 131.2L62.5 131.2L63.0 131.1L63.6 131.0L64.1 130.8L64.7 130.6L65.3 130.4L65.8 130.1L66.4 129.8L67.0 129.5L67.6 129.1L68.2 128.7L68.8 128.2L69.4 127.7L70.1 127.2L70.7 126.6L71.3 126.0L71.9 125.4L72.5 124.7L73.1 124.0L73.7 123.3L74.2 122.5L74.8 121.7L75.4 120.9L76.0 120.0L76.5 119.1L77.0 118.2L77.6 117.2L78.1 116.2L78.6 115.2L79.1 114.1L79.5 113.1L80.0 112.0L80.4 110.9L80.9 109.7L81.3 108.5L81.7 107.4L82.0 106.1L82.4 104.9L82.7 103.7L83.0 102.4L83.3 101.1L83.6 99.8L83.8 98.5L84.0 97.2L84.2 95.9L84.4 94.5L84.6 93.2L84.7 91.8L84.8 90.5L84.9 89.1L85.0 87.7L85.0 86.4L85.0 85.0L85.0 83.6L85.0 82.3L84.9 80.9L84.8 79.5L84.7 78.2L84.6 76.8L84.4 75.5L84.2 74.1L84.0 72.8L83.8 71.5L83.6 70.2L83.3 68.9L83.0 67.6L82.7 66.3L82.4 65.1L82.0 63.9L81.7 62.6L81.3 61.5L80.9 60.3L80.4 59.1L80.0 58.0L79.5 56.9L79.1 55.9L78.6 54.8L78.1 53.8L77.6 52.8L77.0 51.8L76.5 50.9L76.0 50.0L75.4 49.1L74.8 48.3L74.2 47.5L73.7 46.7L73.1 46.0L72.5 45.3L71.9 44.6L71.3 44.0L70.7 43.4L70.1 42.8L69.4 42.3L68.8 41.8L68.2 41.3L67.6 40.9L67.0 40.5L66.4 40.2L65.8 39.9L65.3 39.6L64.7 39.4L64.1 39.2L63.6 39.0L63.0 38.9L62.5 38.8L62.0 38.8L61.5 38.8L61.0 38.8L60.5 38.9L60.0 39.0L59.6 39.1L59.2 39.3L58.8 39.5L58.4 39.8L58.0 40.1L57.7 40.4L57.3 40.7L57.0 41.1L56.8 41.5L56.5 42.0L56.3 42.4L56.1 42.9L55.9 43.5L55.8 44.0L55.7 44.6L55.6 45.2L55.5 45.9L55.5 46.5L55.5 47.2L55.5 47.9L55.6 48.6L55.7 49.4L55.8 50.2L55.9 51.0L56.1 51.8L56.3 52.6L56.6 53.4L56.9 54.3L57.2 55.2L57.5 56.0L57.9 56.9L58.3 57.8L58.7 58.7L59.2 59.7L59.7 60.6L60.3 61.5L60.8 62.5L61.4 63.4L62.1 64.4L62.7 65.3L63.4 66.2L64.1 67.2L64.9 68.1L65.7 69.1L66.5 70.0L67.3 70.9L68.2 71.9L69.1 72.8L70.0 73.7L70.9 74.6L71.9 75.5L72.9 76.3L73.9 77.2L74.9 78.1L76.0 78.9L77.0 79.7L78.1 80.5L79.2 81.3L80.3 82.1L81.5 82.8L82.6 83.6L83.8 84.3L85.0 85.0L86.2 85.7L87.4 86.3L88.6 87.0L89.8 87.6L91.1 88.2L92.3 88.7L93.6 89.3L94.8 89.8L96.1 90.3L97.3 90.7L98.6 91.2L99.8 91.6L101.1 92.0L102.3 92.4L103.6 92.7L104.8 93.0L106.0 93.3L107.3 93.5L108.5 93.8L109.7 94.0L110.9 94.2L112.0 94.3L113.2 94.4L114.3 94.5L115.5 94.6L116.6 94.7L117.7 94.7L118.8 94.7L119.8 94.7L120.9 94.6L121.9 94.5L122.9 94.4L123.8 94.3L124.8 94.2L125.7 94.0L126.5 93.8L127.4 93.6L128.2 93.4L129.0 93.2L129.8 92.9L130.5 92.6L131.2 92.3L131.9 92.0L132.5 91.7L133.1 91.3L133.6 91.0L134.2 90.6L134.7 90.2L135.1 89.8L135.5 89.4L135.9 89.0L136.2 88.6L136.5 88.2L136.8 87.7L137.0 87.3L137.2 86.8L137.3 86.4L137.4 85.9L137.5 85.5L137.5 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="92" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r = a cos 3θ：3 瓣</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="r = a cos 4θ：8 瓣" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M85.0 148.0V22.0" stroke="#77716a" fill="none"/><path d="M137.5 85.0L137.4 84.1L137.0 83.2L136.3 82.3L135.3 81.5L134.1 80.7L132.7 80.0L131.0 79.4L129.1 78.8L127.0 78.4L124.6 78.0L122.1 77.8L119.4 77.7L116.5 77.7L113.5 77.9L110.4 78.2L107.1 78.7L103.8 79.2L100.4 80.0L97.0 80.9L93.6 81.9L90.1 83.0L86.7 84.3L83.3 85.7L80.0 87.2L76.7 88.9L73.6 90.6L70.5 92.4L67.6 94.2L64.9 96.2L62.3 98.1L59.8 100.1L57.6 102.1L55.5 104.1L53.7 106.1L52.1 108.1L50.6 110.0L49.4 111.8L48.5 113.5L47.7 115.2L47.2 116.7L46.9 118.1L46.8 119.4L47.0 120.5L47.3 121.4L47.9 122.1L48.6 122.7L49.5 123.0L50.6 123.2L51.9 123.1L53.3 122.8L54.8 122.3L56.5 121.5L58.2 120.6L60.0 119.4L61.9 117.9L63.9 116.3L65.9 114.5L67.9 112.4L69.9 110.2L71.9 107.7L73.8 105.1L75.8 102.4L77.6 99.5L79.4 96.4L81.1 93.3L82.8 90.0L84.3 86.7L85.7 83.3L87.0 79.9L88.1 76.4L89.1 73.0L90.0 69.6L90.8 66.2L91.3 62.9L91.8 59.6L92.1 56.5L92.3 53.5L92.3 50.6L92.2 47.9L92.0 45.4L91.6 43.0L91.2 40.9L90.6 39.0L90.0 37.3L89.3 35.9L88.5 34.7L87.7 33.7L86.8 33.0L85.9 32.6L85.0 32.5L84.1 32.6L83.2 33.0L82.3 33.7L81.5 34.7L80.7 35.9L80.0 37.3L79.4 39.0L78.8 40.9L78.4 43.0L78.0 45.4L77.8 47.9L77.7 50.6L77.7 53.5L77.9 56.5L78.2 59.6L78.7 62.9L79.2 66.2L80.0 69.6L80.9 73.0L81.9 76.4L83.0 79.9L84.3 83.3L85.7 86.7L87.2 90.0L88.9 93.3L90.6 96.4L92.4 99.5L94.2 102.4L96.2 105.1L98.1 107.7L100.1 110.2L102.1 112.4L104.1 114.5L106.1 116.3L108.1 117.9L110.0 119.4L111.8 120.6L113.5 121.5L115.2 122.3L116.7 122.8L118.1 123.1L119.4 123.2L120.5 123.0L121.4 122.7L122.1 122.1L122.7 121.4L123.0 120.5L123.2 119.4L123.1 118.1L122.8 116.7L122.3 115.2L121.5 113.5L120.6 111.8L119.4 110.0L117.9 108.1L116.3 106.1L114.5 104.1L112.4 102.1L110.2 100.1L107.7 98.1L105.1 96.2L102.4 94.2L99.5 92.4L96.4 90.6L93.3 88.9L90.0 87.2L86.7 85.7L83.3 84.3L79.9 83.0L76.4 81.9L73.0 80.9L69.6 80.0L66.2 79.2L62.9 78.7L59.6 78.2L56.5 77.9L53.5 77.7L50.6 77.7L47.9 77.8L45.4 78.0L43.0 78.4L40.9 78.8L39.0 79.4L37.3 80.0L35.9 80.7L34.7 81.5L33.7 82.3L33.0 83.2L32.6 84.1L32.5 85.0L32.6 85.9L33.0 86.8L33.7 87.7L34.7 88.5L35.9 89.3L37.3 90.0L39.0 90.6L40.9 91.2L43.0 91.6L45.4 92.0L47.9 92.2L50.6 92.3L53.5 92.3L56.5 92.1L59.6 91.8L62.9 91.3L66.2 90.8L69.6 90.0L73.0 89.1L76.4 88.1L79.9 87.0L83.3 85.7L86.7 84.3L90.0 82.8L93.3 81.1L96.4 79.4L99.5 77.6L102.4 75.8L105.1 73.8L107.7 71.9L110.2 69.9L112.4 67.9L114.5 65.9L116.3 63.9L117.9 61.9L119.4 60.0L120.6 58.2L121.5 56.5L122.3 54.8L122.8 53.3L123.1 51.9L123.2 50.6L123.0 49.5L122.7 48.6L122.1 47.9L121.4 47.3L120.5 47.0L119.4 46.8L118.1 46.9L116.7 47.2L115.2 47.7L113.5 48.5L111.8 49.4L110.0 50.6L108.1 52.1L106.1 53.7L104.1 55.5L102.1 57.6L100.1 59.8L98.1 62.3L96.2 64.9L94.2 67.6L92.4 70.5L90.6 73.6L88.9 76.7L87.2 80.0L85.7 83.3L84.3 86.7L83.0 90.1L81.9 93.6L80.9 97.0L80.0 100.4L79.2 103.8L78.7 107.1L78.2 110.4L77.9 113.5L77.7 116.5L77.7 119.4L77.8 122.1L78.0 124.6L78.4 127.0L78.8 129.1L79.4 131.0L80.0 132.7L80.7 134.1L81.5 135.3L82.3 136.3L83.2 137.0L84.1 137.4L85.0 137.5L85.9 137.4L86.8 137.0L87.7 136.3L88.5 135.3L89.3 134.1L90.0 132.7L90.6 131.0L91.2 129.1L91.6 127.0L92.0 124.6L92.2 122.1L92.3 119.4L92.3 116.5L92.1 113.5L91.8 110.4L91.3 107.1L90.8 103.8L90.0 100.4L89.1 97.0L88.1 93.6L87.0 90.1L85.7 86.7L84.3 83.3L82.8 80.0L81.1 76.7L79.4 73.6L77.6 70.5L75.8 67.6L73.8 64.9L71.9 62.3L69.9 59.8L67.9 57.6L65.9 55.5L63.9 53.7L61.9 52.1L60.0 50.6L58.2 49.4L56.5 48.5L54.8 47.7L53.3 47.2L51.9 46.9L50.6 46.8L49.5 47.0L48.6 47.3L47.9 47.9L47.3 48.6L47.0 49.5L46.8 50.6L46.9 51.9L47.2 53.3L47.7 54.8L48.5 56.5L49.4 58.2L50.6 60.0L52.1 61.9L53.7 63.9L55.5 65.9L57.6 67.9L59.8 69.9L62.3 71.9L64.9 73.8L67.6 75.8L70.5 77.6L73.6 79.4L76.7 81.1L80.0 82.8L83.3 84.3L86.7 85.7L90.1 87.0L93.6 88.1L97.0 89.1L100.4 90.0L103.8 90.8L107.1 91.3L110.4 91.8L113.5 92.1L116.5 92.3L119.4 92.3L122.1 92.2L124.6 92.0L127.0 91.6L129.1 91.2L131.0 90.6L132.7 90.0L134.1 89.3L135.3 88.5L136.3 87.7L137.0 86.8L137.4 85.9L137.5 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="92" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r = a cos 4θ：8 瓣</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="r = a sin 5θ：5 瓣" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M85.0 148.0V22.0" stroke="#77716a" fill="none"/><path d="M85.0 85.0L87.3 85.0L89.6 84.9L91.9 84.8L94.1 84.7L96.4 84.5L98.6 84.3L100.8 84.0L102.9 83.7L105.0 83.4L107.1 83.1L109.1 82.7L111.1 82.3L113.0 81.8L114.9 81.3L116.7 80.8L118.4 80.3L120.1 79.8L121.7 79.2L123.2 78.6L124.6 78.0L126.0 77.4L127.2 76.8L128.4 76.2L129.5 75.5L130.5 74.9L131.4 74.3L132.2 73.7L132.9 73.1L133.5 72.5L134.0 71.9L134.4 71.3L134.7 70.7L134.9 70.2L135.0 69.7L135.0 69.2L134.9 68.8L134.7 68.4L134.5 68.0L134.1 67.6L133.6 67.3L133.0 67.0L132.3 66.8L131.6 66.6L130.7 66.5L129.8 66.4L128.8 66.4L127.7 66.4L126.5 66.5L125.3 66.6L124.0 66.8L122.6 67.1L121.1 67.4L119.6 67.7L118.1 68.1L116.5 68.6L114.8 69.2L113.1 69.8L111.3 70.4L109.6 71.1L107.7 71.9L105.9 72.7L104.0 73.6L102.1 74.5L100.2 75.5L98.3 76.5L96.4 77.6L94.5 78.7L92.6 79.9L90.6 81.1L88.7 82.4L86.9 83.7L85.0 85.0L83.2 86.4L81.3 87.8L79.6 89.2L77.8 90.6L76.1 92.1L74.4 93.6L72.8 95.0L71.2 96.5L69.7 98.0L68.3 99.6L66.8 101.1L65.5 102.6L64.2 104.1L63.0 105.5L61.8 107.0L60.7 108.4L59.7 109.9L58.8 111.2L57.9 112.6L57.1 113.9L56.3 115.2L55.7 116.5L55.1 117.6L54.6 118.8L54.1 119.9L53.8 120.9L53.5 121.9L53.3 122.8L53.2 123.6L53.1 124.4L53.1 125.1L53.2 125.7L53.3 126.3L53.5 126.8L53.8 127.2L54.1 127.5L54.5 127.7L55.0 127.8L55.5 127.9L56.1 127.9L56.7 127.7L57.4 127.5L58.1 127.2L58.9 126.8L59.7 126.4L60.5 125.8L61.4 125.1L62.3 124.4L63.2 123.5L64.2 122.6L65.1 121.6L66.1 120.5L67.1 119.3L68.1 118.1L69.2 116.7L70.2 115.3L71.2 113.8L72.3 112.3L73.3 110.7L74.3 109.0L75.3 107.2L76.3 105.4L77.3 103.6L78.3 101.6L79.2 99.7L80.1 97.7L81.0 95.6L81.9 93.6L82.7 91.5L83.5 89.3L84.3 87.2L85.0 85.0L85.7 82.8L86.3 80.6L86.9 78.4L87.5 76.2L88.0 74.1L88.5 71.9L89.0 69.7L89.3 67.6L89.7 65.5L90.0 63.4L90.2 61.3L90.5 59.3L90.6 57.4L90.7 55.4L90.8 53.6L90.9 51.8L90.9 50.0L90.8 48.3L90.7 46.7L90.6 45.2L90.4 43.7L90.2 42.3L90.0 41.0L89.8 39.8L89.5 38.6L89.1 37.6L88.8 36.6L88.4 35.8L88.1 35.0L87.7 34.4L87.2 33.8L86.8 33.3L86.4 33.0L85.9 32.7L85.5 32.6L85.0 32.5L84.5 32.6L84.1 32.7L83.6 33.0L83.2 33.3L82.8 33.8L82.3 34.4L81.9 35.0L81.6 35.8L81.2 36.6L80.9 37.6L80.5 38.6L80.2 39.8L80.0 41.0L79.8 42.3L79.6 43.7L79.4 45.2L79.3 46.7L79.2 48.3L79.1 50.0L79.1 51.8L79.2 53.6L79.3 55.4L79.4 57.4L79.5 59.3L79.8 61.3L80.0 63.4L80.3 65.5L80.7 67.6L81.0 69.7L81.5 71.9L82.0 74.1L82.5 76.2L83.1 78.4L83.7 80.6L84.3 82.8L85.0 85.0L85.7 87.2L86.5 89.3L87.3 91.5L88.1 93.6L89.0 95.6L89.9 97.7L90.8 99.7L91.7 101.6L92.7 103.6L93.7 105.4L94.7 107.2L95.7 109.0L96.7 110.7L97.7 112.3L98.8 113.8L99.8 115.3L100.8 116.7L101.9 118.1L102.9 119.3L103.9 120.5L104.9 121.6L105.8 122.6L106.8 123.5L107.7 124.4L108.6 125.1L109.5 125.8L110.3 126.4L111.1 126.8L111.9 127.2L112.6 127.5L113.3 127.7L113.9 127.9L114.5 127.9L115.0 127.8L115.5 127.7L115.9 127.5L116.2 127.2L116.5 126.8L116.7 126.3L116.8 125.7L116.9 125.1L116.9 124.4L116.8 123.6L116.7 122.8L116.5 121.9L116.2 120.9L115.9 119.9L115.4 118.8L114.9 117.6L114.3 116.5L113.7 115.2L112.9 113.9L112.1 112.6L111.3 111.3L110.3 109.9L109.3 108.4L108.2 107.0L107.0 105.5L105.8 104.1L104.5 102.6L103.2 101.1L101.7 99.6L100.3 98.0L98.8 96.5L97.2 95.0L95.6 93.6L93.9 92.1L92.2 90.6L90.4 89.2L88.7 87.8L86.8 86.4L85.0 85.0L83.1 83.7L81.3 82.4L79.4 81.1L77.4 79.9L75.5 78.7L73.6 77.6L71.7 76.5L69.8 75.5L67.9 74.5L66.0 73.6L64.1 72.7L62.3 71.9L60.4 71.1L58.7 70.4L56.9 69.8L55.2 69.2L53.5 68.6L51.9 68.1L50.4 67.7L48.9 67.4L47.4 67.1L46.0 66.8L44.7 66.6L43.5 66.5L42.3 66.4L41.2 66.4L40.2 66.4L39.3 66.5L38.4 66.6L37.7 66.8L37.0 67.0L36.4 67.3L35.9 67.6L35.5 68.0L35.3 68.4L35.1 68.8L35.0 69.2L35.0 69.7L35.1 70.2L35.3 70.7L35.6 71.3L36.0 71.9L36.5 72.5L37.1 73.1L37.8 73.7L38.6 74.3L39.5 74.9L40.5 75.5L41.6 76.2L42.8 76.8L44.0 77.4L45.4 78.0L46.8 78.6L48.3 79.2L49.9 79.8L51.6 80.3L53.3 80.8L55.1 81.3L57.0 81.8L58.9 82.3L60.9 82.7L62.9 83.1L65.0 83.4L67.1 83.7L69.2 84.0L71.4 84.3L73.6 84.5L75.9 84.7L78.1 84.8L80.4 84.9L82.7 85.0L85.0 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="92" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r = a sin 5θ：5 瓣</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="r = a sin 2θ：4 瓣" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M85.0 148.0V22.0" stroke="#77716a" fill="none"/><path d="M85.0 85.0L86.8 85.0L88.7 84.9L90.5 84.7L92.3 84.5L94.1 84.2L95.9 83.9L97.6 83.5L99.3 83.0L101.0 82.5L102.7 81.9L104.3 81.2L105.9 80.6L107.4 79.8L108.9 79.0L110.4 78.2L111.7 77.3L113.1 76.4L114.3 75.5L115.6 74.5L116.7 73.5L117.8 72.4L118.8 71.3L119.8 70.2L120.6 69.1L121.4 68.0L122.2 66.9L122.8 65.7L123.4 64.6L123.9 63.4L124.4 62.3L124.7 61.1L125.0 60.0L125.2 58.9L125.4 57.8L125.4 56.7L125.4 55.7L125.3 54.6L125.1 53.6L124.9 52.7L124.6 51.8L124.2 50.9L123.8 50.1L123.3 49.3L122.7 48.6L122.1 47.9L121.4 47.3L120.7 46.7L119.9 46.2L119.1 45.8L118.2 45.4L117.3 45.1L116.4 44.9L115.4 44.7L114.3 44.6L113.3 44.6L112.2 44.6L111.1 44.8L110.0 45.0L108.9 45.3L107.7 45.6L106.6 46.1L105.4 46.6L104.3 47.2L103.1 47.8L102.0 48.6L100.9 49.4L99.8 50.2L98.7 51.2L97.6 52.2L96.5 53.3L95.5 54.4L94.5 55.7L93.6 56.9L92.7 58.3L91.8 59.6L91.0 61.1L90.2 62.6L89.4 64.1L88.8 65.7L88.1 67.3L87.5 69.0L87.0 70.7L86.5 72.4L86.1 74.1L85.8 75.9L85.5 77.7L85.3 79.5L85.1 81.3L85.0 83.2L85.0 85.0L85.0 86.8L85.1 88.7L85.3 90.5L85.5 92.3L85.8 94.1L86.1 95.9L86.5 97.6L87.0 99.3L87.5 101.0L88.1 102.7L88.8 104.3L89.4 105.9L90.2 107.4L91.0 108.9L91.8 110.4L92.7 111.7L93.6 113.1L94.5 114.3L95.5 115.6L96.5 116.7L97.6 117.8L98.7 118.8L99.8 119.8L100.9 120.6L102.0 121.4L103.1 122.2L104.3 122.8L105.4 123.4L106.6 123.9L107.7 124.4L108.9 124.7L110.0 125.0L111.1 125.2L112.2 125.4L113.3 125.4L114.3 125.4L115.4 125.3L116.4 125.1L117.3 124.9L118.2 124.6L119.1 124.2L119.9 123.8L120.7 123.3L121.4 122.7L122.1 122.1L122.7 121.4L123.3 120.7L123.8 119.9L124.2 119.1L124.6 118.2L124.9 117.3L125.1 116.4L125.3 115.4L125.4 114.3L125.4 113.3L125.4 112.2L125.2 111.1L125.0 110.0L124.7 108.9L124.4 107.7L123.9 106.6L123.4 105.4L122.8 104.3L122.2 103.1L121.4 102.0L120.6 100.9L119.8 99.8L118.8 98.7L117.8 97.6L116.7 96.5L115.6 95.5L114.3 94.5L113.1 93.6L111.7 92.7L110.4 91.8L108.9 91.0L107.4 90.2L105.9 89.4L104.3 88.8L102.7 88.1L101.0 87.5L99.3 87.0L97.6 86.5L95.9 86.1L94.1 85.8L92.3 85.5L90.5 85.3L88.7 85.1L86.8 85.0L85.0 85.0L83.2 85.0L81.3 85.1L79.5 85.3L77.7 85.5L75.9 85.8L74.1 86.1L72.4 86.5L70.7 87.0L69.0 87.5L67.3 88.1L65.7 88.8L64.1 89.4L62.6 90.2L61.1 91.0L59.6 91.8L58.3 92.7L56.9 93.6L55.7 94.5L54.4 95.5L53.3 96.5L52.2 97.6L51.2 98.7L50.2 99.8L49.4 100.9L48.6 102.0L47.8 103.1L47.2 104.3L46.6 105.4L46.1 106.6L45.6 107.7L45.3 108.9L45.0 110.0L44.8 111.1L44.6 112.2L44.6 113.3L44.6 114.3L44.7 115.4L44.9 116.4L45.1 117.3L45.4 118.2L45.8 119.1L46.2 119.9L46.7 120.7L47.3 121.4L47.9 122.1L48.6 122.7L49.3 123.3L50.1 123.8L50.9 124.2L51.8 124.6L52.7 124.9L53.6 125.1L54.6 125.3L55.7 125.4L56.7 125.4L57.8 125.4L58.9 125.2L60.0 125.0L61.1 124.7L62.3 124.4L63.4 123.9L64.6 123.4L65.7 122.8L66.9 122.2L68.0 121.4L69.1 120.6L70.2 119.8L71.3 118.8L72.4 117.8L73.5 116.7L74.5 115.6L75.5 114.3L76.4 113.1L77.3 111.7L78.2 110.4L79.0 108.9L79.8 107.4L80.6 105.9L81.2 104.3L81.9 102.7L82.5 101.0L83.0 99.3L83.5 97.6L83.9 95.9L84.2 94.1L84.5 92.3L84.7 90.5L84.9 88.7L85.0 86.8L85.0 85.0L85.0 83.2L84.9 81.3L84.7 79.5L84.5 77.7L84.2 75.9L83.9 74.1L83.5 72.4L83.0 70.7L82.5 69.0L81.9 67.3L81.2 65.7L80.6 64.1L79.8 62.6L79.0 61.1L78.2 59.6L77.3 58.3L76.4 56.9L75.5 55.7L74.5 54.4L73.5 53.3L72.4 52.2L71.3 51.2L70.2 50.2L69.1 49.4L68.0 48.6L66.9 47.8L65.7 47.2L64.6 46.6L63.4 46.1L62.3 45.6L61.1 45.3L60.0 45.0L58.9 44.8L57.8 44.6L56.7 44.6L55.7 44.6L54.6 44.7L53.6 44.9L52.7 45.1L51.8 45.4L50.9 45.8L50.1 46.2L49.3 46.7L48.6 47.3L47.9 47.9L47.3 48.6L46.7 49.3L46.2 50.1L45.8 50.9L45.4 51.8L45.1 52.7L44.9 53.6L44.7 54.6L44.6 55.7L44.6 56.7L44.6 57.8L44.8 58.9L45.0 60.0L45.3 61.1L45.6 62.3L46.1 63.4L46.6 64.6L47.2 65.7L47.8 66.9L48.6 68.0L49.4 69.1L50.2 70.2L51.2 71.3L52.2 72.4L53.3 73.5L54.4 74.5L55.7 75.5L56.9 76.4L58.3 77.3L59.6 78.2L61.1 79.0L62.6 79.8L64.1 80.6L65.7 81.2L67.3 81.9L69.0 82.5L70.7 83.0L72.4 83.5L74.1 83.9L75.9 84.2L77.7 84.5L79.5 84.7L81.3 84.9L83.2 85.0L85.0 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="92" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r = a sin 2θ：4 瓣</div></div></div></figure>

- $n$ 是奇數：$n$ 瓣，$\theta$ 從 $0$ 到 $\pi$ 就畫完。
- $n$ 是偶數：$2n$ 瓣，要到 $2\pi$ 才畫完。

為什麼差這麼多？$r=\cos n\theta$ 在 $[0,2\pi]$ 有 $n$ 段正、$n$ 段負，一共 $2n$ 個花瓣。$n$ 是奇數時，負的那 $n$ 瓣剛好疊在正的上面；$n$ 是偶數時，落在正的之間。

**圓與雙紐線**（lemniscate）：

<figure data-fig="circ" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="r = a cos θ" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M85.0 148.0V22.0" stroke="#77716a" fill="none"/><path d="M137.5 85.0L137.5 84.5L137.5 84.1L137.5 83.6L137.4 83.2L137.4 82.7L137.4 82.3L137.3 81.8L137.2 81.3L137.2 80.9L137.1 80.4L137.0 80.0L136.9 79.5L136.8 79.1L136.7 78.6L136.6 78.2L136.5 77.8L136.4 77.3L136.2 76.9L136.1 76.5L135.9 76.0L135.8 75.6L135.6 75.2L135.4 74.7L135.2 74.3L135.0 73.9L134.8 73.5L134.6 73.1L134.4 72.7L134.2 72.3L134.0 71.9L133.8 71.5L133.5 71.1L133.3 70.7L133.0 70.3L132.8 69.9L132.5 69.6L132.2 69.2L131.9 68.8L131.7 68.5L131.4 68.1L131.1 67.8L130.8 67.4L130.4 67.1L130.1 66.8L129.8 66.4L129.5 66.1L129.2 65.8L128.8 65.5L128.5 65.2L128.1 64.9L127.8 64.6L127.4 64.3L127.0 64.0L126.7 63.8L126.3 63.5L125.9 63.2L125.5 63.0L125.2 62.7L124.8 62.5L124.4 62.3L124.0 62.0L123.6 61.8L123.2 61.6L122.8 61.4L122.3 61.2L121.9 61.0L121.5 60.8L121.1 60.7L120.7 60.5L120.2 60.3L119.8 60.2L119.4 60.0L118.9 59.9L118.5 59.8L118.0 59.6L117.6 59.5L117.2 59.4L116.7 59.3L116.3 59.2L115.8 59.1L115.4 59.1L114.9 59.0L114.4 58.9L114.0 58.9L113.5 58.8L113.1 58.8L112.6 58.8L112.2 58.8L111.7 58.8L111.3 58.8L110.8 58.8L110.3 58.8L109.9 58.8L109.4 58.8L109.0 58.8L108.5 58.9L108.1 58.9L107.6 59.0L107.1 59.1L106.7 59.1L106.2 59.2L105.8 59.3L105.3 59.4L104.9 59.5L104.5 59.6L104.0 59.8L103.6 59.9L103.1 60.0L102.7 60.2L102.3 60.3L101.8 60.5L101.4 60.7L101.0 60.8L100.6 61.0L100.2 61.2L99.7 61.4L99.3 61.6L98.9 61.8L98.5 62.0L98.1 62.3L97.7 62.5L97.3 62.7L97.0 63.0L96.6 63.2L96.2 63.5L95.8 63.8L95.5 64.0L95.1 64.3L94.7 64.6L94.4 64.9L94.0 65.2L93.7 65.5L93.3 65.8L93.0 66.1L92.7 66.4L92.4 66.8L92.1 67.1L91.7 67.4L91.4 67.8L91.1 68.1L90.8 68.5L90.6 68.8L90.3 69.2L90.0 69.6L89.7 69.9L89.5 70.3L89.2 70.7L89.0 71.1L88.7 71.5L88.5 71.9L88.3 72.3L88.1 72.7L87.9 73.1L87.7 73.5L87.5 73.9L87.3 74.3L87.1 74.7L86.9 75.2L86.7 75.6L86.6 76.0L86.4 76.5L86.3 76.9L86.1 77.3L86.0 77.8L85.9 78.2L85.8 78.6L85.7 79.1L85.6 79.5L85.5 80.0L85.4 80.4L85.3 80.9L85.3 81.3L85.2 81.8L85.1 82.3L85.1 82.7L85.1 83.2L85.0 83.6L85.0 84.1L85.0 84.5L85.0 85.0L85.0 85.5L85.0 85.9L85.0 86.4L85.1 86.8L85.1 87.3L85.1 87.7L85.2 88.2L85.3 88.7L85.3 89.1L85.4 89.6L85.5 90.0L85.6 90.5L85.7 90.9L85.8 91.4L85.9 91.8L86.0 92.2L86.1 92.7L86.3 93.1L86.4 93.5L86.6 94.0L86.7 94.4L86.9 94.8L87.1 95.3L87.3 95.7L87.5 96.1L87.7 96.5L87.9 96.9L88.1 97.3L88.3 97.7L88.5 98.1L88.7 98.5L89.0 98.9L89.2 99.3L89.5 99.7L89.7 100.1L90.0 100.4L90.3 100.8L90.6 101.2L90.8 101.5L91.1 101.9L91.4 102.2L91.7 102.6L92.1 102.9L92.4 103.2L92.7 103.6L93.0 103.9L93.3 104.2L93.7 104.5L94.0 104.8L94.4 105.1L94.7 105.4L95.1 105.7L95.5 106.0L95.8 106.2L96.2 106.5L96.6 106.8L97.0 107.0L97.3 107.3L97.7 107.5L98.1 107.7L98.5 108.0L98.9 108.2L99.3 108.4L99.7 108.6L100.2 108.8L100.6 109.0L101.0 109.2L101.4 109.3L101.8 109.5L102.3 109.7L102.7 109.8L103.1 110.0L103.6 110.1L104.0 110.2L104.5 110.4L104.9 110.5L105.3 110.6L105.8 110.7L106.2 110.8L106.7 110.9L107.1 110.9L107.6 111.0L108.1 111.1L108.5 111.1L109.0 111.2L109.4 111.2L109.9 111.2L110.3 111.2L110.8 111.2L111.2 111.2L111.7 111.2L112.2 111.2L112.6 111.2L113.1 111.2L113.5 111.2L114.0 111.1L114.4 111.1L114.9 111.0L115.4 110.9L115.8 110.9L116.3 110.8L116.7 110.7L117.2 110.6L117.6 110.5L118.0 110.4L118.5 110.2L118.9 110.1L119.4 110.0L119.8 109.8L120.2 109.7L120.7 109.5L121.1 109.3L121.5 109.2L121.9 109.0L122.3 108.8L122.8 108.6L123.2 108.4L123.6 108.2L124.0 108.0L124.4 107.7L124.8 107.5L125.2 107.3L125.5 107.0L125.9 106.8L126.3 106.5L126.7 106.2L127.0 106.0L127.4 105.7L127.8 105.4L128.1 105.1L128.5 104.8L128.8 104.5L129.2 104.2L129.5 103.9L129.8 103.6L130.1 103.2L130.4 102.9L130.8 102.6L131.1 102.2L131.4 101.9L131.7 101.5L131.9 101.2L132.2 100.8L132.5 100.4L132.8 100.1L133.0 99.7L133.3 99.3L133.5 98.9L133.8 98.5L134.0 98.1L134.2 97.7L134.4 97.3L134.6 96.9L134.8 96.5L135.0 96.1L135.2 95.7L135.4 95.3L135.6 94.8L135.8 94.4L135.9 94.0L136.1 93.5L136.2 93.1L136.4 92.7L136.5 92.2L136.6 91.8L136.7 91.4L136.8 90.9L136.9 90.5L137.0 90.0L137.1 89.6L137.2 89.1L137.2 88.7L137.3 88.2L137.4 87.7L137.4 87.3L137.4 86.8L137.5 86.4L137.5 85.9L137.5 85.5L137.5 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="92" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r = a cos θ</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="r = a sin θ" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M85.0 148.0V22.0" stroke="#77716a" fill="none"/><path d="M85.0 85.0L85.5 85.0L85.9 85.0L86.4 85.0L86.8 84.9L87.3 84.9L87.7 84.9L88.2 84.8L88.7 84.7L89.1 84.7L89.6 84.6L90.0 84.5L90.5 84.4L90.9 84.3L91.4 84.2L91.8 84.1L92.2 84.0L92.7 83.9L93.1 83.7L93.5 83.6L94.0 83.4L94.4 83.3L94.8 83.1L95.3 82.9L95.7 82.7L96.1 82.5L96.5 82.3L96.9 82.1L97.3 81.9L97.7 81.7L98.1 81.5L98.5 81.3L98.9 81.0L99.3 80.8L99.7 80.5L100.1 80.3L100.4 80.0L100.8 79.7L101.2 79.4L101.5 79.2L101.9 78.9L102.2 78.6L102.6 78.3L102.9 77.9L103.2 77.6L103.6 77.3L103.9 77.0L104.2 76.7L104.5 76.3L104.8 76.0L105.1 75.6L105.4 75.3L105.7 74.9L106.0 74.5L106.2 74.2L106.5 73.8L106.8 73.4L107.0 73.0L107.3 72.7L107.5 72.3L107.7 71.9L108.0 71.5L108.2 71.1L108.4 70.7L108.6 70.3L108.8 69.8L109.0 69.4L109.2 69.0L109.3 68.6L109.5 68.2L109.7 67.7L109.8 67.3L110.0 66.9L110.1 66.4L110.2 66.0L110.4 65.5L110.5 65.1L110.6 64.7L110.7 64.2L110.8 63.8L110.9 63.3L110.9 62.9L111.0 62.4L111.1 61.9L111.1 61.5L111.2 61.0L111.2 60.6L111.2 60.1L111.2 59.7L111.2 59.2L111.2 58.8L111.2 58.3L111.2 57.8L111.2 57.4L111.2 56.9L111.2 56.5L111.1 56.0L111.1 55.6L111.0 55.1L110.9 54.6L110.9 54.2L110.8 53.7L110.7 53.3L110.6 52.8L110.5 52.4L110.4 52.0L110.2 51.5L110.1 51.1L110.0 50.6L109.8 50.2L109.7 49.8L109.5 49.3L109.3 48.9L109.2 48.5L109.0 48.1L108.8 47.7L108.6 47.2L108.4 46.8L108.2 46.4L108.0 46.0L107.7 45.6L107.5 45.2L107.3 44.8L107.0 44.5L106.8 44.1L106.5 43.7L106.2 43.3L106.0 43.0L105.7 42.6L105.4 42.2L105.1 41.9L104.8 41.5L104.5 41.2L104.2 40.8L103.9 40.5L103.6 40.2L103.2 39.9L102.9 39.6L102.6 39.2L102.2 38.9L101.9 38.6L101.5 38.3L101.2 38.1L100.8 37.8L100.4 37.5L100.1 37.2L99.7 37.0L99.3 36.7L98.9 36.5L98.5 36.2L98.1 36.0L97.7 35.8L97.3 35.6L96.9 35.4L96.5 35.2L96.1 35.0L95.7 34.8L95.3 34.6L94.8 34.4L94.4 34.2L94.0 34.1L93.5 33.9L93.1 33.8L92.7 33.6L92.2 33.5L91.8 33.4L91.4 33.3L90.9 33.2L90.5 33.1L90.0 33.0L89.6 32.9L89.1 32.8L88.7 32.8L88.2 32.7L87.7 32.6L87.3 32.6L86.8 32.6L86.4 32.5L85.9 32.5L85.5 32.5L85.0 32.5L84.5 32.5L84.1 32.5L83.6 32.5L83.2 32.6L82.7 32.6L82.3 32.6L81.8 32.7L81.3 32.8L80.9 32.8L80.4 32.9L80.0 33.0L79.5 33.1L79.1 33.2L78.6 33.3L78.2 33.4L77.8 33.5L77.3 33.6L76.9 33.8L76.5 33.9L76.0 34.1L75.6 34.2L75.2 34.4L74.7 34.6L74.3 34.8L73.9 35.0L73.5 35.2L73.1 35.4L72.7 35.6L72.3 35.8L71.9 36.0L71.5 36.2L71.1 36.5L70.7 36.7L70.3 37.0L69.9 37.2L69.6 37.5L69.2 37.8L68.8 38.1L68.5 38.3L68.1 38.6L67.8 38.9L67.4 39.2L67.1 39.6L66.8 39.9L66.4 40.2L66.1 40.5L65.8 40.8L65.5 41.2L65.2 41.5L64.9 41.9L64.6 42.2L64.3 42.6L64.0 43.0L63.8 43.3L63.5 43.7L63.2 44.1L63.0 44.5L62.7 44.8L62.5 45.2L62.3 45.6L62.0 46.0L61.8 46.4L61.6 46.8L61.4 47.2L61.2 47.7L61.0 48.1L60.8 48.5L60.7 48.9L60.5 49.3L60.3 49.8L60.2 50.2L60.0 50.6L59.9 51.1L59.8 51.5L59.6 52.0L59.5 52.4L59.4 52.8L59.3 53.3L59.2 53.7L59.1 54.2L59.1 54.6L59.0 55.1L58.9 55.6L58.9 56.0L58.8 56.5L58.8 56.9L58.8 57.4L58.8 57.8L58.8 58.3L58.8 58.7L58.8 59.2L58.8 59.7L58.8 60.1L58.8 60.6L58.8 61.0L58.9 61.5L58.9 61.9L59.0 62.4L59.1 62.9L59.1 63.3L59.2 63.8L59.3 64.2L59.4 64.7L59.5 65.1L59.6 65.5L59.8 66.0L59.9 66.4L60.0 66.9L60.2 67.3L60.3 67.7L60.5 68.2L60.7 68.6L60.8 69.0L61.0 69.4L61.2 69.8L61.4 70.3L61.6 70.7L61.8 71.1L62.0 71.5L62.3 71.9L62.5 72.3L62.7 72.7L63.0 73.0L63.2 73.4L63.5 73.8L63.8 74.2L64.0 74.5L64.3 74.9L64.6 75.3L64.9 75.6L65.2 76.0L65.5 76.3L65.8 76.7L66.1 77.0L66.4 77.3L66.8 77.6L67.1 77.9L67.4 78.3L67.8 78.6L68.1 78.9L68.5 79.2L68.8 79.4L69.2 79.7L69.6 80.0L69.9 80.3L70.3 80.5L70.7 80.8L71.1 81.0L71.5 81.3L71.9 81.5L72.3 81.7L72.7 81.9L73.1 82.1L73.5 82.3L73.9 82.5L74.3 82.7L74.7 82.9L75.2 83.1L75.6 83.3L76.0 83.4L76.5 83.6L76.9 83.7L77.3 83.9L77.8 84.0L78.2 84.1L78.6 84.2L79.1 84.3L79.5 84.4L80.0 84.5L80.4 84.6L80.9 84.7L81.3 84.7L81.8 84.8L82.3 84.9L82.7 84.9L83.2 84.9L83.6 85.0L84.1 85.0L84.5 85.0L85.0 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="92" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r = a sin θ</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="r² = a² sin 2θ" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M85.0 148.0V22.0" stroke="#77716a" fill="none"/><path d="M85.0 85.0L90.4 85.0L92.6 84.9L94.3 84.9L95.7 84.8L97.0 84.7L98.1 84.6L99.2 84.5L100.2 84.4L101.1 84.2L102.0 84.1L102.8 84.0L103.5 83.8L104.3 83.7L105.0 83.5L105.7 83.4L106.4 83.2L107.0 83.0L107.6 82.9L108.2 82.7L108.8 82.5L109.4 82.3L109.9 82.1L110.5 81.9L111.0 81.7L111.5 81.5L112.0 81.3L112.5 81.1L112.9 80.9L113.4 80.7L113.8 80.4L114.3 80.2L114.7 80.0L115.1 79.7L115.5 79.5L115.9 79.3L116.3 79.0L116.7 78.8L117.0 78.5L117.4 78.3L117.8 78.0L118.1 77.8L118.4 77.5L118.8 77.3L119.1 77.0L119.4 76.7L119.7 76.5L120.0 76.2L120.3 75.9L120.6 75.7L120.9 75.4L121.1 75.1L121.4 74.8L121.7 74.6L121.9 74.3L122.1 74.0L122.4 73.7L122.6 73.4L122.8 73.1L123.1 72.9L123.3 72.6L123.5 72.3L123.7 72.0L123.9 71.7L124.1 71.4L124.3 71.1L124.4 70.8L124.6 70.5L124.8 70.2L124.9 69.9L125.1 69.6L125.2 69.3L125.4 69.0L125.5 68.7L125.7 68.4L125.8 68.1L125.9 67.8L126.0 67.5L126.1 67.2L126.2 66.9L126.3 66.6L126.4 66.3L126.5 66.0L126.6 65.7L126.7 65.4L126.8 65.1L126.8 64.8L126.9 64.5L127.0 64.2L127.0 63.9L127.1 63.6L127.1 63.3L127.2 63.0L127.2 62.7L127.2 62.4L127.3 62.1L127.3 61.8L127.3 61.5L127.3 61.2L127.3 60.9L127.3 60.6L127.3 60.3L127.3 60.0L127.3 59.7L127.3 59.4L127.3 59.1L127.2 58.8L127.2 58.5L127.2 58.2L127.1 58.0L127.1 57.7L127.0 57.4L127.0 57.1L126.9 56.8L126.9 56.5L126.8 56.3L126.7 56.0L126.7 55.7L126.6 55.4L126.5 55.2L126.4 54.9L126.3 54.6L126.2 54.4L126.1 54.1L126.0 53.8L125.9 53.6L125.8 53.3L125.7 53.1L125.6 52.8L125.5 52.6L125.4 52.3L125.2 52.1L125.1 51.8L125.0 51.6L124.8 51.4L124.7 51.1L124.5 50.9L124.4 50.6L124.2 50.4L124.1 50.2L123.9 50.0L123.7 49.7L123.6 49.5L123.4 49.3L123.2 49.1L123.1 48.9L122.9 48.7L122.7 48.5L122.5 48.3L122.3 48.1L122.1 47.9L121.9 47.7L121.7 47.5L121.5 47.3L121.3 47.1L121.1 46.9L120.9 46.8L120.7 46.6L120.5 46.4L120.3 46.3L120.0 46.1L119.8 45.9L119.6 45.8L119.4 45.6L119.1 45.5L118.9 45.3L118.6 45.2L118.4 45.0L118.2 44.9L117.9 44.8L117.7 44.6L117.4 44.5L117.2 44.4L116.9 44.3L116.7 44.2L116.4 44.1L116.2 44.0L115.9 43.9L115.6 43.8L115.4 43.7L115.1 43.6L114.8 43.5L114.6 43.4L114.3 43.3L114.0 43.3L113.7 43.2L113.5 43.1L113.2 43.1L112.9 43.0L112.6 43.0L112.3 42.9L112.0 42.9L111.8 42.8L111.5 42.8L111.2 42.8L110.9 42.7L110.6 42.7L110.3 42.7L110.0 42.7L109.7 42.7L109.4 42.7L109.1 42.7L108.8 42.7L108.5 42.7L108.2 42.7L107.9 42.7L107.6 42.8L107.3 42.8L107.0 42.8L106.7 42.9L106.4 42.9L106.1 43.0L105.8 43.0L105.5 43.1L105.2 43.2L104.9 43.2L104.6 43.3L104.3 43.4L104.0 43.5L103.7 43.6L103.4 43.7L103.1 43.8L102.8 43.9L102.5 44.0L102.2 44.1L101.9 44.2L101.6 44.3L101.3 44.5L101.0 44.6L100.7 44.8L100.4 44.9L100.1 45.1L99.8 45.2L99.5 45.4L99.2 45.6L98.9 45.7L98.6 45.9L98.3 46.1L98.0 46.3L97.7 46.5L97.4 46.7L97.1 46.9L96.9 47.2L96.6 47.4L96.3 47.6L96.0 47.9L95.7 48.1L95.4 48.3L95.2 48.6L94.9 48.9L94.6 49.1L94.3 49.4L94.1 49.7L93.8 50.0L93.5 50.3L93.3 50.6L93.0 50.9L92.7 51.2L92.5 51.6L92.2 51.9L92.0 52.2L91.7 52.6L91.5 53.0L91.2 53.3L91.0 53.7L90.7 54.1L90.5 54.5L90.3 54.9L90.0 55.3L89.8 55.7L89.6 56.2L89.3 56.6L89.1 57.1L88.9 57.5L88.7 58.0L88.5 58.5L88.3 59.0L88.1 59.5L87.9 60.1L87.7 60.6L87.5 61.2L87.3 61.8L87.1 62.4L87.0 63.0L86.8 63.6L86.6 64.3L86.5 65.0L86.3 65.7L86.2 66.5L86.0 67.2L85.9 68.0L85.8 68.9L85.6 69.8L85.5 70.8L85.4 71.9L85.3 73.0L85.2 74.3L85.1 75.7L85.1 77.4L85.0 79.6L85.0 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M85.0 85.0L79.6 85.0L77.4 85.1L75.7 85.1L74.3 85.2L73.0 85.3L71.9 85.4L70.8 85.5L69.8 85.6L68.9 85.8L68.0 85.9L67.2 86.0L66.5 86.2L65.7 86.3L65.0 86.5L64.3 86.6L63.6 86.8L63.0 87.0L62.4 87.1L61.8 87.3L61.2 87.5L60.6 87.7L60.1 87.9L59.5 88.1L59.0 88.3L58.5 88.5L58.0 88.7L57.5 88.9L57.1 89.1L56.6 89.3L56.2 89.6L55.7 89.8L55.3 90.0L54.9 90.3L54.5 90.5L54.1 90.7L53.7 91.0L53.3 91.2L53.0 91.5L52.6 91.7L52.2 92.0L51.9 92.2L51.6 92.5L51.2 92.7L50.9 93.0L50.6 93.3L50.3 93.5L50.0 93.8L49.7 94.1L49.4 94.3L49.1 94.6L48.9 94.9L48.6 95.2L48.3 95.4L48.1 95.7L47.9 96.0L47.6 96.3L47.4 96.6L47.2 96.9L46.9 97.1L46.7 97.4L46.5 97.7L46.3 98.0L46.1 98.3L45.9 98.6L45.7 98.9L45.6 99.2L45.4 99.5L45.2 99.8L45.1 100.1L44.9 100.4L44.8 100.7L44.6 101.0L44.5 101.3L44.3 101.6L44.2 101.9L44.1 102.2L44.0 102.5L43.9 102.8L43.8 103.1L43.7 103.4L43.6 103.7L43.5 104.0L43.4 104.3L43.3 104.6L43.2 104.9L43.2 105.2L43.1 105.5L43.0 105.8L43.0 106.1L42.9 106.4L42.9 106.7L42.8 107.0L42.8 107.3L42.8 107.6L42.7 107.9L42.7 108.2L42.7 108.5L42.7 108.8L42.7 109.1L42.7 109.4L42.7 109.7L42.7 110.0L42.7 110.3L42.7 110.6L42.7 110.9L42.8 111.2L42.8 111.5L42.8 111.8L42.9 112.0L42.9 112.3L43.0 112.6L43.0 112.9L43.1 113.2L43.1 113.5L43.2 113.7L43.3 114.0L43.3 114.3L43.4 114.6L43.5 114.8L43.6 115.1L43.7 115.4L43.8 115.6L43.9 115.9L44.0 116.2L44.1 116.4L44.2 116.7L44.3 116.9L44.4 117.2L44.5 117.4L44.6 117.7L44.8 117.9L44.9 118.2L45.0 118.4L45.2 118.6L45.3 118.9L45.5 119.1L45.6 119.4L45.8 119.6L45.9 119.8L46.1 120.0L46.3 120.3L46.4 120.5L46.6 120.7L46.8 120.9L46.9 121.1L47.1 121.3L47.3 121.5L47.5 121.7L47.7 121.9L47.9 122.1L48.1 122.3L48.3 122.5L48.5 122.7L48.7 122.9L48.9 123.1L49.1 123.2L49.3 123.4L49.5 123.6L49.7 123.7L50.0 123.9L50.2 124.1L50.4 124.2L50.6 124.4L50.9 124.5L51.1 124.7L51.4 124.8L51.6 125.0L51.8 125.1L52.1 125.2L52.3 125.4L52.6 125.5L52.8 125.6L53.1 125.7L53.3 125.8L53.6 125.9L53.8 126.0L54.1 126.1L54.4 126.2L54.6 126.3L54.9 126.4L55.2 126.5L55.4 126.6L55.7 126.7L56.0 126.7L56.3 126.8L56.5 126.9L56.8 126.9L57.1 127.0L57.4 127.0L57.7 127.1L58.0 127.1L58.2 127.2L58.5 127.2L58.8 127.2L59.1 127.3L59.4 127.3L59.7 127.3L60.0 127.3L60.3 127.3L60.6 127.3L60.9 127.3L61.2 127.3L61.5 127.3L61.8 127.3L62.1 127.3L62.4 127.2L62.7 127.2L63.0 127.2L63.3 127.1L63.6 127.1L63.9 127.0L64.2 127.0L64.5 126.9L64.8 126.8L65.1 126.8L65.4 126.7L65.7 126.6L66.0 126.5L66.3 126.4L66.6 126.3L66.9 126.2L67.2 126.1L67.5 126.0L67.8 125.9L68.1 125.8L68.4 125.7L68.7 125.5L69.0 125.4L69.3 125.2L69.6 125.1L69.9 124.9L70.2 124.8L70.5 124.6L70.8 124.4L71.1 124.3L71.4 124.1L71.7 123.9L72.0 123.7L72.3 123.5L72.6 123.3L72.9 123.1L73.1 122.8L73.4 122.6L73.7 122.4L74.0 122.1L74.3 121.9L74.6 121.7L74.8 121.4L75.1 121.1L75.4 120.9L75.7 120.6L75.9 120.3L76.2 120.0L76.5 119.7L76.7 119.4L77.0 119.1L77.3 118.8L77.5 118.4L77.8 118.1L78.0 117.8L78.3 117.4L78.5 117.0L78.8 116.7L79.0 116.3L79.3 115.9L79.5 115.5L79.7 115.1L80.0 114.7L80.2 114.3L80.4 113.8L80.7 113.4L80.9 112.9L81.1 112.5L81.3 112.0L81.5 111.5L81.7 111.0L81.9 110.5L82.1 109.9L82.3 109.4L82.5 108.8L82.7 108.2L82.9 107.6L83.0 107.0L83.2 106.4L83.4 105.7L83.5 105.0L83.7 104.3L83.8 103.5L84.0 102.8L84.1 102.0L84.2 101.1L84.4 100.2L84.5 99.2L84.6 98.1L84.7 97.0L84.8 95.7L84.9 94.3L84.9 92.6L85.0 90.4L85.0 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="92" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r² = a² sin 2θ</div></div><div style="flex:1 1 135px;max-width:205px;text-align:center"><svg viewBox="0 0 170 170" role="img" aria-label="r² = a² cos 2θ" style="width:100%;max-width:210px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 85.0H148.0M85.0 148.0V22.0" stroke="#77716a" fill="none"/><path d="M85.0 85.0L88.8 88.8L90.4 90.3L91.7 91.5L92.8 92.4L93.7 93.3L94.6 94.0L95.4 94.7L96.2 95.3L96.9 95.8L97.6 96.4L98.3 96.8L98.9 97.3L99.6 97.7L100.2 98.1L100.8 98.5L101.4 98.8L101.9 99.2L102.5 99.5L103.1 99.8L103.6 100.1L104.1 100.3L104.7 100.6L105.2 100.8L105.7 101.0L106.2 101.3L106.7 101.5L107.2 101.6L107.7 101.8L108.1 102.0L108.6 102.2L109.1 102.3L109.5 102.4L110.0 102.6L110.5 102.7L110.9 102.8L111.3 102.9L111.8 103.0L112.2 103.1L112.7 103.2L113.1 103.2L113.5 103.3L113.9 103.4L114.3 103.4L114.8 103.4L115.2 103.5L115.6 103.5L116.0 103.5L116.4 103.5L116.8 103.6L117.1 103.6L117.5 103.6L117.9 103.5L118.3 103.5L118.7 103.5L119.0 103.5L119.4 103.5L119.8 103.4L120.1 103.4L120.5 103.3L120.9 103.3L121.2 103.2L121.6 103.2L121.9 103.1L122.3 103.0L122.6 102.9L122.9 102.8L123.3 102.8L123.6 102.7L123.9 102.6L124.2 102.5L124.6 102.4L124.9 102.3L125.2 102.1L125.5 102.0L125.8 101.9L126.1 101.8L126.4 101.6L126.7 101.5L127.0 101.4L127.3 101.2L127.5 101.1L127.8 100.9L128.1 100.8L128.4 100.6L128.6 100.4L128.9 100.3L129.2 100.1L129.4 99.9L129.7 99.8L129.9 99.6L130.2 99.4L130.4 99.2L130.6 99.0L130.9 98.8L131.1 98.7L131.3 98.5L131.5 98.3L131.8 98.1L132.0 97.9L132.2 97.6L132.4 97.4L132.6 97.2L132.8 97.0L133.0 96.8L133.2 96.6L133.4 96.3L133.6 96.1L133.7 95.9L133.9 95.7L134.1 95.4L134.2 95.2L134.4 95.0L134.6 94.7L134.7 94.5L134.9 94.2L135.0 94.0L135.2 93.8L135.3 93.5L135.4 93.3L135.6 93.0L135.7 92.8L135.8 92.5L135.9 92.2L136.0 92.0L136.2 91.7L136.3 91.5L136.4 91.2L136.5 91.0L136.6 90.7L136.6 90.4L136.7 90.2L136.8 89.9L136.9 89.6L136.9 89.4L137.0 89.1L137.1 88.8L137.1 88.6L137.2 88.3L137.2 88.0L137.3 87.7L137.3 87.5L137.4 87.2L137.4 86.9L137.4 86.6L137.4 86.4L137.5 86.1L137.5 85.8L137.5 85.5L137.5 85.3L137.5 85.0L137.5 84.7L137.5 84.5L137.5 84.2L137.5 83.9L137.4 83.6L137.4 83.4L137.4 83.1L137.4 82.8L137.3 82.5L137.3 82.3L137.2 82.0L137.2 81.7L137.1 81.4L137.1 81.2L137.0 80.9L136.9 80.6L136.9 80.4L136.8 80.1L136.7 79.8L136.6 79.6L136.6 79.3L136.5 79.0L136.4 78.8L136.3 78.5L136.2 78.3L136.0 78.0L135.9 77.8L135.8 77.5L135.7 77.2L135.6 77.0L135.4 76.7L135.3 76.5L135.2 76.2L135.0 76.0L134.9 75.8L134.7 75.5L134.6 75.3L134.4 75.0L134.2 74.8L134.1 74.6L133.9 74.3L133.7 74.1L133.6 73.9L133.4 73.7L133.2 73.4L133.0 73.2L132.8 73.0L132.6 72.8L132.4 72.6L132.2 72.4L132.0 72.1L131.8 71.9L131.5 71.7L131.3 71.5L131.1 71.3L130.9 71.2L130.6 71.0L130.4 70.8L130.2 70.6L129.9 70.4L129.7 70.2L129.4 70.1L129.2 69.9L128.9 69.7L128.6 69.6L128.4 69.4L128.1 69.2L127.8 69.1L127.5 68.9L127.3 68.8L127.0 68.6L126.7 68.5L126.4 68.4L126.1 68.2L125.8 68.1L125.5 68.0L125.2 67.9L124.9 67.7L124.6 67.6L124.2 67.5L123.9 67.4L123.6 67.3L123.3 67.2L122.9 67.2L122.6 67.1L122.3 67.0L121.9 66.9L121.6 66.8L121.2 66.8L120.9 66.7L120.5 66.7L120.1 66.6L119.8 66.6L119.4 66.5L119.0 66.5L118.7 66.5L118.3 66.5L117.9 66.5L117.5 66.4L117.1 66.4L116.8 66.4L116.4 66.5L116.0 66.5L115.6 66.5L115.2 66.5L114.8 66.6L114.3 66.6L113.9 66.6L113.5 66.7L113.1 66.8L112.7 66.8L112.2 66.9L111.8 67.0L111.3 67.1L110.9 67.2L110.5 67.3L110.0 67.4L109.5 67.6L109.1 67.7L108.6 67.8L108.1 68.0L107.7 68.2L107.2 68.4L106.7 68.5L106.2 68.7L105.7 69.0L105.2 69.2L104.7 69.4L104.1 69.7L103.6 69.9L103.1 70.2L102.5 70.5L101.9 70.8L101.4 71.2L100.8 71.5L100.2 71.9L99.6 72.3L98.9 72.7L98.3 73.2L97.6 73.6L96.9 74.2L96.2 74.7L95.4 75.3L94.6 76.0L93.7 76.7L92.8 77.6L91.7 78.5L90.4 79.7L88.8 81.2L85.0 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M85.0 85.0L81.2 81.2L79.6 79.7L78.3 78.5L77.2 77.6L76.3 76.7L75.4 76.0L74.6 75.3L73.8 74.7L73.1 74.2L72.4 73.6L71.7 73.2L71.1 72.7L70.4 72.3L69.8 71.9L69.2 71.5L68.6 71.2L68.1 70.8L67.5 70.5L66.9 70.2L66.4 69.9L65.9 69.7L65.3 69.4L64.8 69.2L64.3 69.0L63.8 68.7L63.3 68.5L62.8 68.4L62.3 68.2L61.9 68.0L61.4 67.8L60.9 67.7L60.5 67.6L60.0 67.4L59.5 67.3L59.1 67.2L58.7 67.1L58.2 67.0L57.8 66.9L57.3 66.8L56.9 66.8L56.5 66.7L56.1 66.6L55.7 66.6L55.2 66.6L54.8 66.5L54.4 66.5L54.0 66.5L53.6 66.5L53.2 66.4L52.9 66.4L52.5 66.4L52.1 66.5L51.7 66.5L51.3 66.5L51.0 66.5L50.6 66.5L50.2 66.6L49.9 66.6L49.5 66.7L49.1 66.7L48.8 66.8L48.4 66.8L48.1 66.9L47.7 67.0L47.4 67.1L47.1 67.2L46.7 67.2L46.4 67.3L46.1 67.4L45.8 67.5L45.4 67.6L45.1 67.7L44.8 67.9L44.5 68.0L44.2 68.1L43.9 68.2L43.6 68.4L43.3 68.5L43.0 68.6L42.7 68.8L42.5 68.9L42.2 69.1L41.9 69.2L41.6 69.4L41.4 69.6L41.1 69.7L40.8 69.9L40.6 70.1L40.3 70.2L40.1 70.4L39.8 70.6L39.6 70.8L39.4 71.0L39.1 71.2L38.9 71.3L38.7 71.5L38.5 71.7L38.2 71.9L38.0 72.1L37.8 72.4L37.6 72.6L37.4 72.8L37.2 73.0L37.0 73.2L36.8 73.4L36.6 73.7L36.4 73.9L36.3 74.1L36.1 74.3L35.9 74.6L35.8 74.8L35.6 75.0L35.4 75.3L35.3 75.5L35.1 75.8L35.0 76.0L34.8 76.2L34.7 76.5L34.6 76.7L34.4 77.0L34.3 77.2L34.2 77.5L34.1 77.8L34.0 78.0L33.8 78.3L33.7 78.5L33.6 78.8L33.5 79.0L33.4 79.3L33.4 79.6L33.3 79.8L33.2 80.1L33.1 80.4L33.1 80.6L33.0 80.9L32.9 81.2L32.9 81.4L32.8 81.7L32.8 82.0L32.7 82.3L32.7 82.5L32.6 82.8L32.6 83.1L32.6 83.4L32.6 83.6L32.5 83.9L32.5 84.2L32.5 84.5L32.5 84.7L32.5 85.0L32.5 85.3L32.5 85.5L32.5 85.8L32.5 86.1L32.6 86.4L32.6 86.6L32.6 86.9L32.6 87.2L32.7 87.5L32.7 87.7L32.8 88.0L32.8 88.3L32.9 88.6L32.9 88.8L33.0 89.1L33.1 89.4L33.1 89.6L33.2 89.9L33.3 90.2L33.4 90.4L33.4 90.7L33.5 91.0L33.6 91.2L33.7 91.5L33.8 91.7L34.0 92.0L34.1 92.2L34.2 92.5L34.3 92.8L34.4 93.0L34.6 93.3L34.7 93.5L34.8 93.8L35.0 94.0L35.1 94.2L35.3 94.5L35.4 94.7L35.6 95.0L35.8 95.2L35.9 95.4L36.1 95.7L36.3 95.9L36.4 96.1L36.6 96.3L36.8 96.6L37.0 96.8L37.2 97.0L37.4 97.2L37.6 97.4L37.8 97.6L38.0 97.9L38.2 98.1L38.5 98.3L38.7 98.5L38.9 98.7L39.1 98.8L39.4 99.0L39.6 99.2L39.8 99.4L40.1 99.6L40.3 99.8L40.6 99.9L40.8 100.1L41.1 100.3L41.4 100.4L41.6 100.6L41.9 100.8L42.2 100.9L42.5 101.1L42.7 101.2L43.0 101.4L43.3 101.5L43.6 101.6L43.9 101.8L44.2 101.9L44.5 102.0L44.8 102.1L45.1 102.3L45.4 102.4L45.8 102.5L46.1 102.6L46.4 102.7L46.7 102.8L47.1 102.8L47.4 102.9L47.7 103.0L48.1 103.1L48.4 103.2L48.8 103.2L49.1 103.3L49.5 103.3L49.9 103.4L50.2 103.4L50.6 103.5L51.0 103.5L51.3 103.5L51.7 103.5L52.1 103.5L52.5 103.6L52.9 103.6L53.2 103.6L53.6 103.5L54.0 103.5L54.4 103.5L54.8 103.5L55.2 103.4L55.7 103.4L56.1 103.4L56.5 103.3L56.9 103.2L57.3 103.2L57.8 103.1L58.2 103.0L58.7 102.9L59.1 102.8L59.5 102.7L60.0 102.6L60.5 102.4L60.9 102.3L61.4 102.2L61.9 102.0L62.3 101.8L62.8 101.6L63.3 101.5L63.8 101.3L64.3 101.0L64.8 100.8L65.3 100.6L65.9 100.3L66.4 100.1L66.9 99.8L67.5 99.5L68.1 99.2L68.6 98.8L69.2 98.5L69.8 98.1L70.4 97.7L71.1 97.3L71.7 96.8L72.4 96.4L73.1 95.8L73.8 95.3L74.6 94.7L75.4 94.0L76.3 93.3L77.2 92.4L78.3 91.5L79.6 90.3L81.2 88.8L85.0 85.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><text x="158" y="79" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4"></text><text x="92" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4"></text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r² = a² cos 2θ</div></div></div></figure>

- $r=a\cos\theta$、$r=a\sin\theta$：通過極點、**直徑**是 $a$ 的圓。$\theta$ 只要轉 $\pi$ 就畫完。
- $r^2=a^2\sin2\theta$、$r^2=a^2\cos2\theta$：雙紐線。右邊必須 $\ge0$，所以有些角度沒有點。例如 $r^2=a^2\cos2\theta$ 在 $\frac\pi4\lt\theta\lt\frac{3\pi}4$ 沒有圖形。

:::warn 10.4 最常見的錯
- 用 $\arctan\frac yx$ 決定角度，沒有檢查象限。
- $r\lt0$ 的點畫在 $\theta$ 的方向，或直接不畫。
- 把 $\frac{dr}{d\theta}$ 當成切線斜率。
- 把 $r=a\cos\theta$ 的 $a$ 當成半徑。它是直徑。
:::

:::quiz 10.4 同一點
哪一個和 $\left(2,\frac\pi6\right)$ 不是同一點？
- [ ] $\left(2,\frac{13\pi}6\right)$ :: 多轉一圈，$\frac{13\pi}6=\frac\pi6+2\pi$，是同一點。
- [ ] $\left(-2,\frac{7\pi}6\right)$ :: $r$ 變號、角度加 $\pi$，是同一點。
- [x] $\left(-2,\frac{13\pi}6\right)$ :: 對，這個不同。只多轉一圈，$r$ 卻變號，落在正對面的 $\left(2,\frac{7\pi}6\right)$。
- [ ] $\left(-2,-\frac{5\pi}6\right)$ :: $-\frac{5\pi}6=\frac\pi6-\pi$，$r$ 也變號，是同一點。
:::

:::quiz 10.4 選象限
$(x,y)=(-\sqrt3,-1)$ 的極座標是哪一個？
- [ ] $\left(2,\frac\pi6\right)$ :: $\tan\theta=\frac1{\sqrt3}$ 對，但這個角在第一象限，點在第三象限。
- [x] $\left(2,\frac{7\pi}6\right)$ :: 對。$r=\sqrt{3+1}=2$，第三象限的角是 $\frac\pi6+\pi$。
- [ ] $\left(-2,\frac{7\pi}6\right)$ :: 角度已經指向第三象限，$r$ 再取負就跑到第一象限。
- [ ] $\left(2,\frac{5\pi}6\right)$ :: 這是第二象限的 $(-\sqrt3,1)$。
:::

:::quiz 10.4 瓣數
$r=5\sin4\theta$ 有幾瓣，每瓣多長？
- [ ] $4$ 瓣，長 $5$ :: $n=4$ 是偶數，瓣數是 $2n$。
- [ ] $5$ 瓣，長 $4$ :: 把 $a$ 和 $n$ 弄反了。
- [ ] $8$ 瓣，長 $4$ :: 瓣數對，但長度是 $\lvert r\rvert$ 的最大值 $5$。
- [x] $8$ 瓣，長 $5$ :: 對。$n=4$ 是偶數，$2n=8$ 瓣，$\lvert r\rvert$ 最大是 $5$。
:::

:::quiz 10.4 蚶線
$r=3-2\sin\theta$ 是哪一種蚶線？
- [ ] 有內圈 :: 內圈需要 $\frac ab\lt1$。這裡 $r$ 最小是 $3-2=1$，不會變負。
- [ ] 心臟線 :: 需要 $a=b$。
- [x] 凹陷，沒有內圈 :: 對。$\frac ab=\frac32$，在 $1$ 和 $2$ 之間。凹陷在上方，因為 $\theta=\frac\pi2$ 時 $r$ 最小。
- [ ] 凸的 :: 需要 $\frac ab\ge2$。
:::

:::quiz 10.4 斜率
$r=\theta$ 在 $\theta=\pi$ 的切線斜率是多少？
- [ ] $1$ :: 這是 $\frac{dr}{d\theta}$，不是 $\frac{dy}{dx}$。
- [x] $\pi$ :: 對。$\frac{dy}{d\theta}=\sin\pi+\pi\cos\pi=-\pi$，$\frac{dx}{d\theta}=\cos\pi-\pi\sin\pi=-1$，相除得 $\pi$。
- [ ] $\tan\pi=0$ :: 這是射線的方向，只有在極點才等於切線方向。
- [ ] $-\pi$ :: 分母 $\frac{dx}{d\theta}=-1$，負負得正。
:::

## 極座標的面積與弧長 {#s105 10.5}

:::why
凸輪的輪廓由 $r=f(\theta)$ 給定，$r$ 是軸心到輪廓的距離。要估計凸輪的重量，需要截面積；要規劃線切割加工的時間，需要輪廓的總長。從軸心把凸輪切成很多細扇形，加總就是面積；沿著輪廓把小段加總，就是長度。
:::

:::video 10.5
:::

### 面積：用扇形取代長方形

直角座標用長方形逼近面積。極座標的 $r$ 從極點量起，自然的小塊是**圓扇形**。半徑 $r$、圓心角 $\theta$（弧度）的扇形佔全圓的 $\frac\theta{2\pi}$，面積是
$$\frac\theta{2\pi}\cdot\pi r^2=\frac12r^2\theta$$

<figure data-fig="sector" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 270 264" role="img" aria-label="區域：曲線與兩條射線之間" style="width:100%;max-width:310px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M47.8 216.1L191.5 171.6L191.6 170.6L191.7 169.7L191.7 168.7L191.7 167.8L191.7 166.9L191.8 165.9L191.7 165.0L191.7 164.0L191.7 163.1L191.7 162.1L191.6 161.2L191.6 160.2L191.5 159.3L191.4 158.4L191.4 157.4L191.3 156.5L191.2 155.5L191.0 154.6L190.9 153.7L190.8 152.7L190.6 151.8L190.5 150.9L190.3 149.9L190.1 149.0L189.9 148.1L189.7 147.2L189.5 146.2L189.3 145.3L189.0 144.4L188.8 143.5L188.5 142.6L188.2 141.7L187.9 140.8L187.7 139.9L187.4 139.0L187.0 138.1L186.7 137.2L186.4 136.3L186.0 135.4L185.7 134.6L185.3 133.7L184.9 132.8L184.5 132.0L184.1 131.1L183.7 130.3L183.3 129.4L182.9 128.6L182.4 127.7L182.0 126.9L181.5 126.1L181.0 125.3L180.6 124.5L180.1 123.7L179.6 122.9L179.0 122.1L178.5 121.3L178.0 120.5L177.5 119.7L176.9 119.0L176.3 118.2L175.8 117.5L175.2 116.7L174.6 116.0L174.0 115.3L173.4 114.5L172.8 113.8L172.1 113.1L171.5 112.4L170.9 111.7L170.2 111.1L169.6 110.4L168.9 109.7L168.2 109.1L167.5 108.4L166.8 107.8L166.1 107.1L165.4 106.5L164.7 105.9L164.0 105.3L163.3 104.7L162.5 104.1L161.8 103.5L161.0 103.0L160.3 102.4L159.5 101.9L158.7 101.3L157.9 100.8L157.2 100.3L156.4 99.8L155.6 99.3L154.8 98.8L153.9 98.3L153.1 97.8L152.3 97.3L151.5 96.9L150.6 96.4L149.8 96.0L149.0 95.6L148.1 95.2L147.3 94.8L146.4 94.4L145.5 94.0L144.7 93.6L143.8 93.3L142.9 92.9L142.0 92.6L141.2 92.2L140.3 91.9L139.4 91.6L138.5 91.3L137.6 91.0L136.7 90.7L135.8 90.4L134.9 90.2L134.0 89.9L133.1 89.7L132.1 89.5L131.2 89.2L130.3 89.0L129.4 88.8L128.5 88.6L127.5 88.5L126.6 88.3L125.7 88.1L124.8 88.0L123.8 87.8L122.9 87.7L122.0 87.6L121.0 87.5L120.1 87.4L119.2 87.3L118.2 87.2L117.3 87.1L116.4 87.1L115.4 87.0L114.5 87.0L113.6 86.9L112.7 86.9L111.7 86.9L110.8 86.9L109.9 86.9L108.9 86.9L108.0 86.9L107.1 86.9L106.2 87.0L105.2 87.0L104.3 87.1L103.4 87.1L102.5 87.2L101.6 87.3L100.6 87.4L99.7 87.5L98.8 87.6L97.9 87.7L97.0 87.8L96.1 87.9L95.2 88.0L94.3 88.2L93.4 88.3L92.5 88.5L91.6 88.7L90.7 88.8L89.9 89.0L89.0 89.2L88.1 89.4L87.2 89.6L86.4 89.8L85.5 90.0L84.6 90.2L83.8 90.4L82.9 90.6L82.1 90.9L81.2 91.1L80.4 91.4L79.5 91.6L78.7 91.9L77.9 92.1L77.1 92.4L76.2 92.7L75.4 92.9Z" fill="#dfe7f5"/><path d="M22.0 216.1H248.0M47.8 242.0V22.0" stroke="#77716a" fill="none"/><path d="M191.5 171.6L191.6 170.6L191.7 169.7L191.7 168.7L191.7 167.8L191.7 166.9L191.8 165.9L191.7 165.0L191.7 164.0L191.7 163.1L191.7 162.1L191.6 161.2L191.6 160.2L191.5 159.3L191.4 158.4L191.4 157.4L191.3 156.5L191.2 155.5L191.0 154.6L190.9 153.7L190.8 152.7L190.6 151.8L190.5 150.9L190.3 149.9L190.1 149.0L189.9 148.1L189.7 147.2L189.5 146.2L189.3 145.3L189.0 144.4L188.8 143.5L188.5 142.6L188.2 141.7L187.9 140.8L187.7 139.9L187.4 139.0L187.0 138.1L186.7 137.2L186.4 136.3L186.0 135.4L185.7 134.6L185.3 133.7L184.9 132.8L184.5 132.0L184.1 131.1L183.7 130.3L183.3 129.4L182.9 128.6L182.4 127.7L182.0 126.9L181.5 126.1L181.0 125.3L180.6 124.5L180.1 123.7L179.6 122.9L179.0 122.1L178.5 121.3L178.0 120.5L177.5 119.7L176.9 119.0L176.3 118.2L175.8 117.5L175.2 116.7L174.6 116.0L174.0 115.3L173.4 114.5L172.8 113.8L172.1 113.1L171.5 112.4L170.9 111.7L170.2 111.1L169.6 110.4L168.9 109.7L168.2 109.1L167.5 108.4L166.8 107.8L166.1 107.1L165.4 106.5L164.7 105.9L164.0 105.3L163.3 104.7L162.5 104.1L161.8 103.5L161.0 103.0L160.3 102.4L159.5 101.9L158.7 101.3L157.9 100.8L157.2 100.3L156.4 99.8L155.6 99.3L154.8 98.8L153.9 98.3L153.1 97.8L152.3 97.3L151.5 96.9L150.6 96.4L149.8 96.0L149.0 95.6L148.1 95.2L147.3 94.8L146.4 94.4L145.5 94.0L144.7 93.6L143.8 93.3L142.9 92.9L142.0 92.6L141.2 92.2L140.3 91.9L139.4 91.6L138.5 91.3L137.6 91.0L136.7 90.7L135.8 90.4L134.9 90.2L134.0 89.9L133.1 89.7L132.1 89.5L131.2 89.2L130.3 89.0L129.4 88.8L128.5 88.6L127.5 88.5L126.6 88.3L125.7 88.1L124.8 88.0L123.8 87.8L122.9 87.7L122.0 87.6L121.0 87.5L120.1 87.4L119.2 87.3L118.2 87.2L117.3 87.1L116.4 87.1L115.4 87.0L114.5 87.0L113.6 86.9L112.7 86.9L111.7 86.9L110.8 86.9L109.9 86.9L108.9 86.9L108.0 86.9L107.1 86.9L106.2 87.0L105.2 87.0L104.3 87.1L103.4 87.1L102.5 87.2L101.6 87.3L100.6 87.4L99.7 87.5L98.8 87.6L97.9 87.7L97.0 87.8L96.1 87.9L95.2 88.0L94.3 88.2L93.4 88.3L92.5 88.5L91.6 88.7L90.7 88.8L89.9 89.0L89.0 89.2L88.1 89.4L87.2 89.6L86.4 89.8L85.5 90.0L84.6 90.2L83.8 90.4L82.9 90.6L82.1 90.9L81.2 91.1L80.4 91.4L79.5 91.6L78.7 91.9L77.9 92.1L77.1 92.4L76.2 92.7L75.4 92.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M47.8 216.1L217.5 163.5" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M47.8 216.1L86.7 42.5" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><text x="258" y="210" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="55" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="93" y="46" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = β</text><text x="217" y="182" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = α</text><text x="102" y="170" font-size="17" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">A</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">區域：曲線與兩條射線之間</div></div><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 270 264" role="img" aria-label="用 5 個圓扇形近似" style="width:100%;max-width:310px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M47.8 216.1L196.7 170.0L195.9 167.4L195.0 164.8L194.1 162.2L193.1 159.7L192.1 157.1L191.0 154.6L189.9 152.1L188.8 149.6L187.6 147.2L186.4 144.7L185.1 142.3L183.8 139.9Z" fill="#f7e3bd"/><path d="M47.8 216.1L188.6 137.2L187.2 134.8L185.7 132.3L184.3 129.9L182.7 127.5L181.2 125.2L179.6 122.9L177.9 120.6L176.2 118.3L174.5 116.1L172.7 113.9L170.9 111.7L169.1 109.5Z" fill="#dfe7f5"/><path d="M47.8 216.1L167.2 111.2L165.3 109.1L163.5 107.1L161.5 105.1L159.6 103.1L157.6 101.2L155.6 99.3L153.5 97.4L151.4 95.5L149.3 93.8L147.1 92.0L145.0 90.3L142.7 88.6Z" fill="#f7e3bd"/><path d="M47.8 216.1L136.8 96.5L134.7 95.0L132.6 93.5L130.4 92.0L128.3 90.6L126.1 89.2L123.8 87.8L121.6 86.5L119.3 85.3L117.0 84.0L114.7 82.8L112.4 81.7L110.0 80.6Z" fill="#dfe7f5"/><path d="M47.8 216.1L103.8 94.0L101.7 93.1L99.5 92.1L97.4 91.3L95.2 90.4L93.0 89.6L90.7 88.8L88.5 88.1L86.3 87.4L84.0 86.7L81.8 86.1L79.5 85.6L77.2 85.0Z" fill="#f7e3bd"/><path d="M22.0 216.1H248.0M47.8 242.0V22.0" stroke="#77716a" fill="none"/><path d="M191.5 171.6L191.6 170.6L191.7 169.7L191.7 168.7L191.7 167.8L191.7 166.9L191.8 165.9L191.7 165.0L191.7 164.0L191.7 163.1L191.7 162.1L191.6 161.2L191.6 160.2L191.5 159.3L191.4 158.4L191.4 157.4L191.3 156.5L191.2 155.5L191.0 154.6L190.9 153.7L190.8 152.7L190.6 151.8L190.5 150.9L190.3 149.9L190.1 149.0L189.9 148.1L189.7 147.2L189.5 146.2L189.3 145.3L189.0 144.4L188.8 143.5L188.5 142.6L188.2 141.7L187.9 140.8L187.7 139.9L187.4 139.0L187.0 138.1L186.7 137.2L186.4 136.3L186.0 135.4L185.7 134.6L185.3 133.7L184.9 132.8L184.5 132.0L184.1 131.1L183.7 130.3L183.3 129.4L182.9 128.6L182.4 127.7L182.0 126.9L181.5 126.1L181.0 125.3L180.6 124.5L180.1 123.7L179.6 122.9L179.0 122.1L178.5 121.3L178.0 120.5L177.5 119.7L176.9 119.0L176.3 118.2L175.8 117.5L175.2 116.7L174.6 116.0L174.0 115.3L173.4 114.5L172.8 113.8L172.1 113.1L171.5 112.4L170.9 111.7L170.2 111.1L169.6 110.4L168.9 109.7L168.2 109.1L167.5 108.4L166.8 107.8L166.1 107.1L165.4 106.5L164.7 105.9L164.0 105.3L163.3 104.7L162.5 104.1L161.8 103.5L161.0 103.0L160.3 102.4L159.5 101.9L158.7 101.3L157.9 100.8L157.2 100.3L156.4 99.8L155.6 99.3L154.8 98.8L153.9 98.3L153.1 97.8L152.3 97.3L151.5 96.9L150.6 96.4L149.8 96.0L149.0 95.6L148.1 95.2L147.3 94.8L146.4 94.4L145.5 94.0L144.7 93.6L143.8 93.3L142.9 92.9L142.0 92.6L141.2 92.2L140.3 91.9L139.4 91.6L138.5 91.3L137.6 91.0L136.7 90.7L135.8 90.4L134.9 90.2L134.0 89.9L133.1 89.7L132.1 89.5L131.2 89.2L130.3 89.0L129.4 88.8L128.5 88.6L127.5 88.5L126.6 88.3L125.7 88.1L124.8 88.0L123.8 87.8L122.9 87.7L122.0 87.6L121.0 87.5L120.1 87.4L119.2 87.3L118.2 87.2L117.3 87.1L116.4 87.1L115.4 87.0L114.5 87.0L113.6 86.9L112.7 86.9L111.7 86.9L110.8 86.9L109.9 86.9L108.9 86.9L108.0 86.9L107.1 86.9L106.2 87.0L105.2 87.0L104.3 87.1L103.4 87.1L102.5 87.2L101.6 87.3L100.6 87.4L99.7 87.5L98.8 87.6L97.9 87.7L97.0 87.8L96.1 87.9L95.2 88.0L94.3 88.2L93.4 88.3L92.5 88.5L91.6 88.7L90.7 88.8L89.9 89.0L89.0 89.2L88.1 89.4L87.2 89.6L86.4 89.8L85.5 90.0L84.6 90.2L83.8 90.4L82.9 90.6L82.1 90.9L81.2 91.1L80.4 91.4L79.5 91.6L78.7 91.9L77.9 92.1L77.1 92.4L76.2 92.7L75.4 92.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M47.8 216.1L217.5 163.5" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M47.8 216.1L86.7 42.5" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><text x="258" y="210" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="55" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="93" y="46" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = β</text><text x="217" y="182" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = α</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">用 5 個圓扇形近似</div></div></div></figure>

設 $f$ 連續而且 $\ge0$，區域由 $r=f(\theta)$ 和射線 $\theta=\alpha$、$\theta=\beta$ 圍成。

1. 把 $[\alpha,\beta]$ 分成 $n$ 等分：$\alpha=\theta_0\lt\theta_1\lt\cdots\lt\theta_n=\beta$，每份 $\Delta\theta=\frac{\beta-\alpha}n$。
2. 第 $i$ 個扇形的半徑是 $f(\theta_i)$，圓心角是 $\Delta\theta$，面積 $\frac12[f(\theta_i)]^2\Delta\theta$。
3. 加總：$A\approx\displaystyle\sum_{i=1}^n\frac12[f(\theta_i)]^2\Delta\theta$。
4. 取極限：$A=\displaystyle\lim_{n\to\infty}\frac12\sum_{i=1}^n[f(\theta_i)]^2\Delta\theta=\frac12\int_\alpha^\beta[f(\theta)]^2\,d\theta$。

:::theorem 10.13（極座標的面積 Area in polar coordinates）
若 $f$ 在 $[\alpha,\beta]$ 上連續而且非負，$0\lt\beta-\alpha\le2\pi$，則 $r=f(\theta)$ 的圖形與射線 $\theta=\alpha$、$\theta=\beta$ 圍成的區域面積是
$$A=\frac12\int_\alpha^\beta[f(\theta)]^2\,d\theta=\frac12\int_\alpha^\beta r^2\,d\theta$$
:::

- **$\frac12$ 從扇形面積來。** 小塊不是 $r\,d\theta$（那是弧長），也不是 $r^2\,d\theta$。
- **非負。** $r\lt0$ 時平方照樣是正的，算出來的是**反方向**那一塊的面積。值不會變成負的，但你可能以為自己在算別的區域。
- **$\beta-\alpha\le2\pi$。** 超過一圈一定重複。但**不超過也可能重複**：$r=\cos\theta$ 轉 $\pi$ 就畫完了。真正的原則是每一塊只掃一次。

:::widget polar_area 掃出面積
色塊是把掃過的範圍切成 $n$ 個扇形，紅線是目前射線上的 $r$。

1. 選例題 1 的一瓣，停在 60%，$n$ 從 $3$ 加到 $60$，看扇形總和逼近精確值。再拉到 100%，精確值是 $\frac{3\pi}4$。
2. 選「一瓣，上下限錯寫成 0 到 π/3」，看它掃到哪裡。
3. 選「玫瑰線，$\theta$ 從 0 到 2π」，拉到底，得到真正面積的兩倍。
4. 選例題 3。射線先碰到圓，過了 $\frac{2\pi}3$ 換成心臟線，所以要拆成兩個積分。
5. 選兩曲線之間的題目，掃過的是兩個扇形的差，內側留空。
:::

:::strategy 求極座標面積的步驟
1. **畫圖**，塗上要求的區域。
2. **找角度。** 單一花瓣或內圈：解 $r=0$，取相鄰的兩個解。兩曲線之間：解兩個 $r$ 相等，再從圖上確認。
3. **從極點射出一條射線**，看它先碰到誰、最後碰到誰。碰到的邊界換人，就拆開。
4. **寫積分。** 單一邊界用 $\frac12\int r^2\,d\theta$；中間挖空用 $\frac12\int(r_{\text{外}}^2-r_{\text{內}}^2)\,d\theta$。
5. **用對稱性**減少計算，記得乘回倍數。
:::

:::example ch10/10.5/1 玫瑰線的一瓣
求玫瑰線 $r=3\cos3\theta$ 一瓣的面積。

<figure data-fig="petal" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 320 307" role="img" aria-label="一瓣夾在兩條射線之間" style="width:100%;max-width:360px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M138.4 155.7L140.4 156.8L142.4 157.9L144.4 158.9L146.4 160.0L148.4 161.0L150.4 162.0L152.4 163.0L154.4 163.9L156.5 164.8L158.5 165.7L160.6 166.6L162.6 167.4L164.7 168.3L166.7 169.0L168.8 169.8L170.8 170.5L172.9 171.2L175.0 171.9L177.0 172.6L179.1 173.2L181.1 173.8L183.2 174.3L185.2 174.9L187.2 175.4L189.3 175.8L191.3 176.3L193.3 176.7L195.3 177.1L197.3 177.4L199.2 177.8L201.2 178.1L203.1 178.3L205.1 178.6L207.0 178.8L208.9 179.0L210.8 179.1L212.6 179.3L214.5 179.4L216.3 179.5L218.1 179.5L219.9 179.5L221.7 179.5L223.4 179.5L225.1 179.4L226.8 179.3L228.5 179.2L230.1 179.1L231.7 178.9L233.3 178.7L234.9 178.5L236.4 178.3L237.9 178.0L239.4 177.7L240.8 177.4L242.2 177.1L243.6 176.7L244.9 176.4L246.3 176.0L247.5 175.5L248.8 175.1L250.0 174.7L251.2 174.2L252.3 173.7L253.4 173.2L254.5 172.6L255.5 172.1L256.5 171.5L257.4 171.0L258.3 170.4L259.2 169.8L260.0 169.1L260.8 168.5L261.6 167.9L262.3 167.2L262.9 166.5L263.6 165.9L264.1 165.2L264.7 164.5L265.2 163.8L265.6 163.1L266.0 162.3L266.4 161.6L266.7 160.9L267.0 160.1L267.3 159.4L267.5 158.7L267.6 157.9L267.7 157.2L267.8 156.4L267.8 155.7L267.8 154.9L267.7 154.2L267.6 153.4L267.5 152.7L267.3 151.9L267.0 151.2L266.7 150.4L266.4 149.7L266.0 149.0L265.6 148.2L265.2 147.5L264.7 146.8L264.1 146.1L263.6 145.4L262.9 144.8L262.3 144.1L261.6 143.4L260.8 142.8L260.0 142.2L259.2 141.5L258.3 140.9L257.4 140.3L256.5 139.8L255.5 139.2L254.5 138.7L253.4 138.1L252.3 137.6L251.2 137.1L250.0 136.7L248.8 136.2L247.5 135.8L246.3 135.4L244.9 135.0L243.6 134.6L242.2 134.2L240.8 133.9L239.4 133.6L237.9 133.3L236.4 133.0L234.9 132.8L233.3 132.6L231.7 132.4L230.1 132.2L228.5 132.1L226.8 132.0L225.1 131.9L223.4 131.8L221.7 131.8L219.9 131.8L218.1 131.8L216.3 131.9L214.5 131.9L212.6 132.0L210.8 132.2L208.9 132.3L207.0 132.5L205.1 132.7L203.1 133.0L201.2 133.2L199.2 133.5L197.3 133.9L195.3 134.2L193.3 134.6L191.3 135.0L189.3 135.5L187.2 135.9L185.2 136.5L183.2 137.0L181.1 137.5L179.1 138.1L177.0 138.8L175.0 139.4L172.9 140.1L170.8 140.8L168.8 141.5L166.7 142.3L164.7 143.1L162.6 143.9L160.6 144.7L158.5 145.6L156.5 146.5L154.4 147.4L152.4 148.3L150.4 149.3L148.4 150.3L146.4 151.3L144.4 152.4L142.4 153.4L140.4 154.5L138.4 155.7Z" fill="#dfe7f5"/><path d="M22.0 155.7H298.0M138.4 285.0V22.0" stroke="#77716a" fill="none"/><path d="M267.8 155.7L267.7 154.0L267.4 152.3L266.8 150.6L266.0 149.0L265.1 147.4L263.9 145.8L262.4 144.3L260.8 142.8L259.0 141.4L256.9 140.1L254.7 138.8L252.3 137.6L249.7 136.5L246.9 135.6L243.9 134.7L240.8 133.9L237.5 133.2L234.1 132.7L230.5 132.3L226.8 132.0L223.0 131.8L219.0 131.8L214.9 131.9L210.8 132.2L206.5 132.6L202.2 133.1L197.7 133.8L193.3 134.6L188.7 135.6L184.2 136.7L179.6 138.0L175.0 139.4L170.3 141.0L165.7 142.7L161.1 144.5L156.5 146.5L151.9 148.6L147.4 150.8L142.9 153.2L138.4 155.7L134.1 158.3L129.8 161.0L125.6 163.8L121.5 166.7L117.5 169.7L113.5 172.8L109.8 175.9L106.1 179.1L102.6 182.4L99.2 185.8L95.9 189.2L92.8 192.6L89.8 196.1L87.0 199.5L84.4 203.0L81.9 206.5L79.6 210.0L77.5 213.5L75.5 216.9L73.8 220.3L72.1 223.7L70.7 227.0L69.5 230.2L68.4 233.4L67.5 236.5L66.8 239.5L66.3 242.4L65.9 245.2L65.7 247.9L65.7 250.5L65.8 252.9L66.1 255.2L66.6 257.3L67.2 259.3L67.9 261.1L68.8 262.8L69.9 264.3L71.0 265.6L72.3 266.7L73.7 267.7L75.3 268.4L76.9 269.0L78.6 269.3L80.4 269.5L82.3 269.4L84.3 269.2L86.3 268.7L88.4 268.0L90.5 267.2L92.7 266.1L94.9 264.8L97.1 263.2L99.4 261.5L101.6 259.6L103.9 257.5L106.1 255.2L108.3 252.7L110.5 250.0L112.6 247.1L114.8 244.0L116.8 240.8L118.8 237.3L120.8 233.8L122.6 230.0L124.4 226.1L126.1 222.1L127.7 217.9L129.2 213.7L130.7 209.2L132.0 204.7L133.2 200.1L134.3 195.4L135.2 190.6L136.1 185.8L136.8 180.8L137.4 175.9L137.8 170.8L138.2 165.8L138.4 160.7L138.4 155.7L138.4 150.6L138.2 145.5L137.8 140.5L137.4 135.4L136.8 130.5L136.1 125.6L135.2 120.7L134.3 115.9L133.2 111.2L132.0 106.6L130.7 102.1L129.2 97.7L127.7 93.4L126.1 89.2L124.4 85.2L122.6 81.3L120.8 77.6L118.8 74.0L116.8 70.6L114.8 67.3L112.6 64.2L110.5 61.4L108.3 58.6L106.1 56.1L103.9 53.8L101.6 51.7L99.4 49.8L97.1 48.1L94.9 46.6L92.7 45.3L90.5 44.2L88.4 43.3L86.3 42.6L84.3 42.1L82.3 41.9L80.4 41.8L78.6 42.0L76.9 42.3L75.3 42.9L73.8 43.6L72.3 44.6L71.0 45.7L69.9 47.0L68.8 48.5L67.9 50.2L67.2 52.0L66.6 54.0L66.1 56.1L65.8 58.4L65.7 60.9L65.7 63.4L65.9 66.1L66.3 68.9L66.8 71.8L67.5 74.8L68.4 77.9L69.5 81.1L70.7 84.3L72.1 87.6L73.8 91.0L75.5 94.4L77.5 97.8L79.6 101.3L81.9 104.8L84.4 108.3L87.0 111.8L89.8 115.2L92.8 118.7L95.9 122.1L99.2 125.5L102.6 128.9L106.1 132.2L109.8 135.4L113.5 138.6L117.5 141.6L121.5 144.6L125.6 147.5L129.8 150.4L134.1 153.1L138.4 155.7L142.9 158.1L147.4 160.5L151.9 162.7L156.5 164.8L161.1 166.8L165.7 168.7L170.3 170.4L175.0 171.9L179.6 173.3L184.2 174.6L188.7 175.7L193.3 176.7L197.7 177.5L202.2 178.2L206.5 178.8L210.8 179.1L214.9 179.4L219.0 179.5L223.0 179.5L226.8 179.3L230.5 179.0L234.1 178.6L237.5 178.1L240.8 177.4L243.9 176.6L246.9 175.8L249.7 174.8L252.3 173.7L254.7 172.5L256.9 171.3L259.0 169.9L260.8 168.5L262.4 167.0L263.9 165.5L265.1 164.0L266.0 162.3L266.8 160.7L267.4 159.0L267.7 157.3L267.8 155.7" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M138.4 155.7L257.9 86.7" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M138.4 155.7L257.9 224.6" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><text x="268" y="172" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="308" y="150" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="145" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="262" y="79" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/6</text><text x="258" y="244" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = −π/6</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">一瓣夾在兩條射線之間</div></div></div></figure>

== 步驟
- $3\cos3\theta=0\Rightarrow3\theta=\pm\frac\pi2\Rightarrow\theta=\pm\frac\pi6$ :: 花瓣從極點出發，回到極點。包含 $\theta=0$ 的那一瓣，由相鄰的兩個零點決定。
- $-\frac\pi6\le\theta\le\frac\pi6$ 時 $3\cos3\theta\ge0$ :: 符合定理 10.13 的非負條件。
- $A=\frac12\int_{-\pi/6}^{\pi/6}(3\cos3\theta)^2\,d\theta=\frac92\int_{-\pi/6}^{\pi/6}\cos^23\theta\,d\theta$ :: 代入公式，$3$ 要一起平方。
- $=\frac92\int_{-\pi/6}^{\pi/6}\frac{1+\cos6\theta}2\,d\theta$ :: 半角公式，$3\theta$ 變成 $6\theta$。
- $=\frac94\left[\theta+\frac{\sin6\theta}6\right]_{-\pi/6}^{\pi/6}$ :: 逐項積分。
- $=\frac94\left(\frac\pi6+\frac\pi6\right)=\frac{3\pi}4$ :: $\sin(\pm\pi)=0$。約 $2.36$。

== 驗算與錯法
**合理性檢查。** 花瓣裝在半徑 $3$、圓心角 $\frac\pi3$ 的扇形裡，扇形面積 $\frac12\cdot9\cdot\frac\pi3=\frac{3\pi}2$。花瓣剛好佔一半，看圖是合理的。

**常見錯法一。** 積分從 $0$ 到 $\frac\pi3$。這個範圍的值剛好也是 $\frac{3\pi}4$，但掃到的是右瓣的上半，加上左下瓣的一半，不是同一瓣。換成別的題目，這種巧合不一定會發生。

**常見錯法二。** 漏掉 $\frac12$，得到 $\frac{3\pi}2$，和整個扇形一樣大，不可能。

**常見錯法三。** 三瓣的總面積寫成 $\frac12\int_0^{2\pi}r^2\,d\theta=\frac{9\pi}2$。整朵花轉 $\pi$ 就畫完，轉 $2\pi$ 會算兩次。正確是 $3\cdot\frac{3\pi}4=\frac{9\pi}4$。
:::

:::example ch10/10.5/2 內圈與外圈之間
求蚶線 $r=1-2\sin\theta$ 的內圈與外圈之間的區域面積。

<figure data-fig="lim2" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 320 304" role="img" aria-label="要算的是藍色區域" style="width:100%;max-width:360px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M154.7 101.6L152.8 100.6L150.8 99.6L148.8 98.7L146.7 97.9L144.6 97.2L142.4 96.6L140.1 96.1L137.8 95.7L135.4 95.3L133.0 95.1L130.6 95.0L128.1 95.0L125.6 95.1L123.1 95.3L120.6 95.6L118.0 96.0L115.5 96.5L112.9 97.2L110.4 98.0L107.9 98.9L105.4 99.9L102.9 101.0L100.4 102.2L97.9 103.6L95.5 105.0L93.2 106.6L90.9 108.3L88.6 110.1L86.4 112.0L84.3 114.0L82.2 116.1L80.2 118.3L78.3 120.6L76.4 123.0L74.7 125.5L73.0 128.1L71.4 130.8L70.0 133.5L68.6 136.4L67.3 139.3L66.2 142.2L65.2 145.2L64.2 148.3L63.4 151.5L62.8 154.7L62.2 157.9L61.8 161.1L61.5 164.4L61.3 167.8L61.3 171.1L61.4 174.5L61.6 177.9L62.0 181.2L62.5 184.6L63.1 188.0L63.9 191.3L64.8 194.7L65.8 198.0L67.0 201.3L68.3 204.5L69.7 207.7L71.3 210.9L73.0 214.0L74.8 217.0L76.8 220.0L78.9 222.9L81.0 225.7L83.4 228.5L85.8 231.2L88.3 233.8L90.9 236.2L93.7 238.6L96.5 240.9L99.4 243.1L102.4 245.2L105.5 247.1L108.7 248.9L111.9 250.7L115.3 252.2L118.6 253.7L122.1 255.0L125.6 256.2L129.1 257.3L132.7 258.2L136.3 259.0L139.9 259.6L143.6 260.1L147.3 260.5L151.0 260.7L154.7 260.8L158.4 260.7L162.1 260.5L165.8 260.1L169.5 259.6L173.1 259.0L176.7 258.2L180.3 257.3L183.8 256.2L187.3 255.0L190.8 253.7L194.1 252.2L197.4 250.7L200.7 248.9L203.9 247.1L207.0 245.2L210.0 243.1L212.9 240.9L215.7 238.6L218.5 236.2L221.1 233.8L223.6 231.2L226.0 228.5L228.3 225.7L230.5 222.9L232.6 220.0L234.5 217.0L236.4 214.0L238.1 210.9L239.6 207.7L241.1 204.5L242.4 201.3L243.6 198.0L244.6 194.7L245.5 191.3L246.3 188.0L246.9 184.6L247.4 181.2L247.8 177.9L248.0 174.5L248.1 171.1L248.1 167.8L247.9 164.4L247.6 161.1L247.2 157.9L246.6 154.7L245.9 151.5L245.1 148.3L244.2 145.2L243.2 142.2L242.0 139.3L240.8 136.4L239.4 133.5L237.9 130.8L236.4 128.1L234.7 125.5L233.0 123.0L231.1 120.6L229.2 118.3L227.2 116.1L225.1 114.0L223.0 112.0L220.8 110.1L218.5 108.3L216.2 106.6L213.8 105.0L211.4 103.6L209.0 102.2L206.5 101.0L204.0 99.9L201.5 98.9L199.0 98.0L196.4 97.2L193.9 96.5L191.3 96.0L188.8 95.6L186.3 95.3L183.8 95.1L181.3 95.0L178.8 95.0L176.4 95.1L174.0 95.3L171.6 95.7L169.3 96.1L167.0 96.6L164.8 97.2L162.7 97.9L160.6 98.7L158.5 99.6L156.6 100.6L154.7 101.6Z" fill="#dfe7f5"/><path d="M154.7 101.6L153.8 102.1L152.9 102.7L152.0 103.3L151.1 103.9L150.3 104.5L149.5 105.1L148.7 105.7L147.9 106.4L147.2 107.1L146.4 107.7L145.7 108.4L145.0 109.1L144.3 109.9L143.7 110.6L143.1 111.3L142.5 112.1L141.9 112.8L141.3 113.6L140.8 114.4L140.3 115.2L139.8 115.9L139.4 116.7L138.9 117.5L138.5 118.3L138.1 119.1L137.8 120.0L137.4 120.8L137.1 121.6L136.8 122.4L136.5 123.2L136.3 124.0L136.1 124.9L135.9 125.7L135.7 126.5L135.5 127.3L135.4 128.1L135.3 128.9L135.2 129.7L135.2 130.5L135.1 131.3L135.1 132.1L135.1 132.9L135.1 133.7L135.2 134.5L135.3 135.2L135.4 136.0L135.5 136.7L135.6 137.5L135.8 138.2L135.9 138.9L136.1 139.6L136.3 140.3L136.6 141.0L136.8 141.7L137.1 142.3L137.4 143.0L137.7 143.6L138.0 144.2L138.4 144.8L138.7 145.4L139.1 146.0L139.5 146.6L139.9 147.1L140.3 147.6L140.7 148.2L141.2 148.6L141.7 149.1L142.1 149.6L142.6 150.0L143.1 150.4L143.6 150.8L144.1 151.2L144.7 151.6L145.2 151.9L145.8 152.3L146.3 152.6L146.9 152.8L147.4 153.1L148.0 153.4L148.6 153.6L149.2 153.8L149.8 154.0L150.4 154.1L151.0 154.3L151.6 154.4L152.2 154.5L152.8 154.6L153.5 154.6L154.1 154.6L154.7 154.7L155.3 154.6L155.9 154.6L156.5 154.6L157.2 154.5L157.8 154.4L158.4 154.3L159.0 154.1L159.6 154.0L160.2 153.8L160.8 153.6L161.4 153.4L161.9 153.1L162.5 152.8L163.1 152.6L163.6 152.3L164.2 151.9L164.7 151.6L165.2 151.2L165.8 150.8L166.3 150.4L166.8 150.0L167.3 149.6L167.7 149.1L168.2 148.6L168.6 148.2L169.1 147.6L169.5 147.1L169.9 146.6L170.3 146.0L170.7 145.4L171.0 144.8L171.4 144.2L171.7 143.6L172.0 143.0L172.3 142.3L172.5 141.7L172.8 141.0L173.0 140.3L173.3 139.6L173.4 138.9L173.6 138.2L173.8 137.5L173.9 136.7L174.0 136.0L174.1 135.2L174.2 134.5L174.2 133.7L174.3 132.9L174.3 132.1L174.3 131.3L174.2 130.5L174.2 129.7L174.1 128.9L174.0 128.1L173.8 127.3L173.7 126.5L173.5 125.7L173.3 124.9L173.1 124.0L172.8 123.2L172.6 122.4L172.3 121.6L172.0 120.8L171.6 120.0L171.3 119.1L170.9 118.3L170.5 117.5L170.0 116.7L169.6 115.9L169.1 115.2L168.6 114.4L168.0 113.6L167.5 112.8L166.9 112.1L166.3 111.3L165.7 110.6L165.0 109.9L164.4 109.1L163.7 108.4L163.0 107.7L162.2 107.1L161.5 106.4L160.7 105.7L159.9 105.1L159.1 104.5L158.2 103.9L157.4 103.3L156.5 102.7L155.6 102.1L154.7 101.6Z" fill="#fff"/><path d="M22.0 101.6H298.0M154.7 282.0V22.0" stroke="#77716a" fill="none"/><path d="M154.7 101.6L152.8 100.6L150.8 99.6L148.8 98.7L146.7 97.9L144.6 97.2L142.4 96.6L140.1 96.1L137.8 95.7L135.4 95.3L133.0 95.1L130.6 95.0L128.1 95.0L125.6 95.1L123.1 95.3L120.6 95.6L118.0 96.0L115.5 96.5L112.9 97.2L110.4 98.0L107.9 98.9L105.4 99.9L102.9 101.0L100.4 102.2L97.9 103.6L95.5 105.0L93.2 106.6L90.9 108.3L88.6 110.1L86.4 112.0L84.3 114.0L82.2 116.1L80.2 118.3L78.3 120.6L76.4 123.0L74.7 125.5L73.0 128.1L71.4 130.8L70.0 133.5L68.6 136.4L67.3 139.3L66.2 142.2L65.2 145.2L64.2 148.3L63.4 151.5L62.8 154.7L62.2 157.9L61.8 161.1L61.5 164.4L61.3 167.8L61.3 171.1L61.4 174.5L61.6 177.9L62.0 181.2L62.5 184.6L63.1 188.0L63.9 191.3L64.8 194.7L65.8 198.0L67.0 201.3L68.3 204.5L69.7 207.7L71.3 210.9L73.0 214.0L74.8 217.0L76.8 220.0L78.9 222.9L81.0 225.7L83.4 228.5L85.8 231.2L88.3 233.8L90.9 236.2L93.7 238.6L96.5 240.9L99.4 243.1L102.4 245.2L105.5 247.1L108.7 248.9L111.9 250.7L115.3 252.2L118.6 253.7L122.1 255.0L125.6 256.2L129.1 257.3L132.7 258.2L136.3 259.0L139.9 259.6L143.6 260.1L147.3 260.5L151.0 260.7L154.7 260.8L158.4 260.7L162.1 260.5L165.8 260.1L169.5 259.6L173.1 259.0L176.7 258.2L180.3 257.3L183.8 256.2L187.3 255.0L190.8 253.7L194.1 252.2L197.4 250.7L200.7 248.9L203.9 247.1L207.0 245.2L210.0 243.1L212.9 240.9L215.7 238.6L218.5 236.2L221.1 233.8L223.6 231.2L226.0 228.5L228.3 225.7L230.5 222.9L232.6 220.0L234.5 217.0L236.4 214.0L238.1 210.9L239.6 207.7L241.1 204.5L242.4 201.3L243.6 198.0L244.6 194.7L245.5 191.3L246.3 188.0L246.9 184.6L247.4 181.2L247.8 177.9L248.0 174.5L248.1 171.1L248.1 167.8L247.9 164.4L247.6 161.1L247.2 157.9L246.6 154.7L245.9 151.5L245.1 148.3L244.2 145.2L243.2 142.2L242.0 139.3L240.8 136.4L239.4 133.5L237.9 130.8L236.4 128.1L234.7 125.5L233.0 123.0L231.1 120.6L229.2 118.3L227.2 116.1L225.1 114.0L223.0 112.0L220.8 110.1L218.5 108.3L216.2 106.6L213.8 105.0L211.4 103.6L209.0 102.2L206.5 101.0L204.0 99.9L201.5 98.9L199.0 98.0L196.4 97.2L193.9 96.5L191.3 96.0L188.8 95.6L186.3 95.3L183.8 95.1L181.3 95.0L178.8 95.0L176.4 95.1L174.0 95.3L171.6 95.7L169.3 96.1L167.0 96.6L164.8 97.2L162.7 97.9L160.6 98.7L158.5 99.6L156.6 100.6L154.7 101.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M154.7 101.6L153.8 102.1L152.9 102.7L152.0 103.3L151.1 103.9L150.3 104.5L149.5 105.1L148.7 105.7L147.9 106.4L147.2 107.1L146.4 107.7L145.7 108.4L145.0 109.1L144.3 109.9L143.7 110.6L143.1 111.3L142.5 112.1L141.9 112.8L141.3 113.6L140.8 114.4L140.3 115.2L139.8 115.9L139.4 116.7L138.9 117.5L138.5 118.3L138.1 119.1L137.8 120.0L137.4 120.8L137.1 121.6L136.8 122.4L136.5 123.2L136.3 124.0L136.1 124.9L135.9 125.7L135.7 126.5L135.5 127.3L135.4 128.1L135.3 128.9L135.2 129.7L135.2 130.5L135.1 131.3L135.1 132.1L135.1 132.9L135.1 133.7L135.2 134.5L135.3 135.2L135.4 136.0L135.5 136.7L135.6 137.5L135.8 138.2L135.9 138.9L136.1 139.6L136.3 140.3L136.6 141.0L136.8 141.7L137.1 142.3L137.4 143.0L137.7 143.6L138.0 144.2L138.4 144.8L138.7 145.4L139.1 146.0L139.5 146.6L139.9 147.1L140.3 147.6L140.7 148.2L141.2 148.6L141.7 149.1L142.1 149.6L142.6 150.0L143.1 150.4L143.6 150.8L144.1 151.2L144.7 151.6L145.2 151.9L145.8 152.3L146.3 152.6L146.9 152.8L147.4 153.1L148.0 153.4L148.6 153.6L149.2 153.8L149.8 154.0L150.4 154.1L151.0 154.3L151.6 154.4L152.2 154.5L152.8 154.6L153.5 154.6L154.1 154.6L154.7 154.7L155.3 154.6L155.9 154.6L156.5 154.6L157.2 154.5L157.8 154.4L158.4 154.3L159.0 154.1L159.6 154.0L160.2 153.8L160.8 153.6L161.4 153.4L161.9 153.1L162.5 152.8L163.1 152.6L163.6 152.3L164.2 151.9L164.7 151.6L165.2 151.2L165.8 150.8L166.3 150.4L166.8 150.0L167.3 149.6L167.7 149.1L168.2 148.6L168.6 148.2L169.1 147.6L169.5 147.1L169.9 146.6L170.3 146.0L170.7 145.4L171.0 144.8L171.4 144.2L171.7 143.6L172.0 143.0L172.3 142.3L172.5 141.7L172.8 141.0L173.0 140.3L173.3 139.6L173.4 138.9L173.6 138.2L173.8 137.5L173.9 136.7L174.0 136.0L174.1 135.2L174.2 134.5L174.2 133.7L174.3 132.9L174.3 132.1L174.3 131.3L174.2 130.5L174.2 129.7L174.1 128.9L174.0 128.1L173.8 127.3L173.7 126.5L173.5 125.7L173.3 124.9L173.1 124.0L172.8 123.2L172.6 122.4L172.3 121.6L172.0 120.8L171.6 120.0L171.3 119.1L170.9 118.3L170.5 117.5L170.0 116.7L169.6 115.9L169.1 115.2L168.6 114.4L168.0 113.6L167.5 112.8L166.9 112.1L166.3 111.3L165.7 110.6L165.0 109.9L164.4 109.1L163.7 108.4L163.0 107.7L162.2 107.1L161.5 106.4L160.7 105.7L159.9 105.1L159.1 104.5L158.2 103.9L157.4 103.3L156.5 102.7L155.6 102.1L154.7 101.6" stroke="#c0392b" stroke-width="2.4" fill="none"/><path d="M154.7 101.6L255.8 43.2" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M154.7 101.6L53.6 43.2" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><text x="308" y="96" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="162" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="256" y="35" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/6</text><text x="54" y="35" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = 5π/6</text><text x="155" y="214" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">內圈（紅）r &lt; 0</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">要算的是藍色區域</div></div></div></figure>

== 步驟
**找內圈和外圈的角度**

- $1-2\sin\theta=0\Rightarrow\sin\theta=\frac12\Rightarrow\theta=\frac\pi6,\frac{5\pi}6$ :: 曲線在這兩個角度通過極點，內圈和外圈在這裡交接。
- $\frac\pi6\lt\theta\lt\frac{5\pi}6$：$\sin\theta\gt\frac12$，$r\lt0$，是**內圈** :: 例如 $\theta=\frac\pi2$，$r=-1$，點在 $(0,-1)$。
- $\frac{5\pi}6\lt\theta\lt\frac{13\pi}6$：$r\gt0$，是**外圈** :: 例如 $\theta=\frac{3\pi}2$，$r=3$，點在 $(0,-3)$。

**內圈面積 $A_1$**

- $r^2=(1-2\sin\theta)^2=1-4\sin\theta+4\sin^2\theta$ :: 展開。$r$ 是負的沒關係，平方後是反方向那一塊扇形的面積，正是內圈。
- $=3-4\sin\theta-2\cos2\theta$ :: 半角公式 $\sin^2\theta=\frac{1-\cos2\theta}2$。
- $A_1=\frac12\left[3\theta+4\cos\theta-\sin2\theta\right]_{\pi/6}^{5\pi/6}$ :: 逐項積分。
- 上限：$\frac{5\pi}2-2\sqrt3+\frac{\sqrt3}2=\frac{5\pi}2-\frac{3\sqrt3}2$ :: $\cos\frac{5\pi}6=-\frac{\sqrt3}2$，$\sin\frac{5\pi}3=-\frac{\sqrt3}2$。
- 下限：$\frac\pi2+2\sqrt3-\frac{\sqrt3}2=\frac\pi2+\frac{3\sqrt3}2$ :: $\cos\frac\pi6=\frac{\sqrt3}2$，$\sin\frac\pi3=\frac{\sqrt3}2$。
- $A_1=\frac12(2\pi-3\sqrt3)=\pi-\frac{3\sqrt3}2$ :: 約 $0.54$。

**外圈內部的面積 $A_2$**

- $A_2=\frac12\left[3\theta+4\cos\theta-\sin2\theta\right]_{5\pi/6}^{13\pi/6}$ :: 同一個反導函數，只換上下限。
- 上限：$\frac{13\pi}2+\frac{3\sqrt3}2$ :: $\frac{13\pi}6=\frac\pi6+2\pi$，三角函數值和 $\frac\pi6$ 相同。
- $A_2=\frac12\left(4\pi+3\sqrt3\right)=2\pi+\frac{3\sqrt3}2$ :: 減掉下限 $\frac{5\pi}2-\frac{3\sqrt3}2$（前面算過）。約 $8.88$。

**相減**

- $A=A_2-A_1=\pi+3\sqrt3$ :: 內圈在外圈裡面，挖掉。約 $8.34$。

== 驗算與錯法
**合理性檢查。** 從 $0$ 到 $2\pi$ 直接積分得 $\frac12\int_0^{2\pi}(3-4\sin\theta-2\cos2\theta)\,d\theta=3\pi\approx9.42$。它應該等於 $A_1+A_2$：$0.54+8.88=9.42$，符合。

**常見錯法一。** 直接用 $3\pi$ 當答案。那把內圈算了兩次：外圈內部已經包含內圈，又再加一次。

**常見錯法二。** $3\pi$ 只減一次 $A_1$，得到 $A_2$。那是外圈內部的全部，內圈還沒挖掉。要減兩次：$3\pi-2A_1=\pi+3\sqrt3$。
:::

### 交點：聯立不一定找得全

:::predict $r=1-2\cos\theta$ 和 $r=1$ 有幾個交點？
聯立：$1=1-2\cos\theta$，$\cos\theta=0$，$\theta=\frac\pi2,\frac{3\pi}2$，得到兩個。但畫圖會看到三個。少掉的那一個是 $(-1,0)$。
:::

在圓 $r=1$ 上，$(-1,0)$ 的極座標是 $(1,\pi)$。在蚶線上，同一點是 $\theta=0$ 時的 $(r,\theta)=(-1,0)$。兩條曲線都通過它，但**用的是不同的 $\theta$**，所以聯立方程式看不到。

想像兩顆衛星的軌道在空中交叉。軌道有交點，不代表會相撞，因為它們到達交點的時間不同。聯立 $r_1(\theta)=r_2(\theta)$ 找的是「相撞」；面積問題要的是「軌道的交點」。

:::widget polar_meet 同一個 θ，兩個點各走各的
兩個點分別在兩條曲線上，用同一個 $\theta$。空心圈是圖形上的交點。

1. 選蚶線和圓。$\theta=\frac\pi2$ 時兩點重合，這是聯立找得到的交點。
2. 看 $(-1,0)$：蚶線的點在 $\theta=0$ 到達，圓的點在 $\theta=\pi$ 才到。永遠不會同時在那裡。
3. 選例題 3，注意極點。心臟線在 $\theta=0$ 通過，圓在 $\theta=\frac\pi2$ 通過。
:::

:::strategy 找出所有交點
1. 聯立 $f(\theta)=g(\theta)$。
2. 把其中一條改寫成同一條曲線的另一種式子再聯立一次，也就是解 $f(\theta)=-g(\theta+\pi)$。
3. 檢查極點：$f(\theta)=0$ 和 $g(\theta)=0$ 是不是各自有解。角度不同也算交點。
   （第 1、2 步適用於 $f$、$g$ 都以 $2\pi$ 為週期的曲線，本頁例題都是。螺線這種不重複的曲線，角度差 $2\pi$ 的其他倍數也要試。）
4. **畫圖核對個數。**
:::

用第 2 步檢查上面的例子：$r=1$ 的另一種寫法是 $r=-1$。$1-2\cos\theta=-1$ 得 $\cos\theta=1$、$\theta=0$，正是漏掉的那一點。

:::example ch10/10.5/3 兩個區域的共同部分
求兩條曲線內部的共同區域面積：圓 $r=-6\cos\theta$ 和心臟線 $r=2-2\cos\theta$。

<figure data-fig="ex53" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:430px;text-align:center"><svg viewBox="0 0 390 344" role="img" aria-label="上半：橘色用圓，藍色用心臟線" style="width:100%;max-width:430px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M297.1 180.3L297.1 179.6L297.1 178.9L297.1 178.2L297.1 177.4L297.1 176.7L297.1 176.0L297.0 175.2L297.0 174.5L297.0 173.8L296.9 173.1L296.9 172.3L296.8 171.6L296.8 170.9L296.7 170.2L296.7 169.4L296.6 168.7L296.5 168.0L296.4 167.3L296.4 166.5L296.3 165.8L296.2 165.1L296.1 164.4L296.0 163.7L295.9 162.9L295.8 162.2L295.7 161.5L295.6 160.8L295.5 160.1L295.4 159.3L295.2 158.6L295.1 157.9L295.0 157.2L294.8 156.5L294.7 155.8L294.5 155.1L294.4 154.3L294.2 153.6L294.1 152.9L293.9 152.2L293.8 151.5L293.6 150.8L293.4 150.1L293.2 149.4L293.1 148.7L292.9 148.0L292.7 147.3L292.5 146.6L292.3 145.9L292.1 145.2L291.9 144.5L291.7 143.8L291.5 143.1L291.2 142.4L291.0 141.7L290.8 141.0L290.6 140.3L290.3 139.6L290.1 139.0L289.8 138.3L289.6 137.6L289.3 136.9L289.1 136.2L288.8 135.5L288.6 134.9L288.3 134.2L288.0 133.5L287.8 132.8L287.5 132.2L287.2 131.5L286.9 130.8L286.6 130.2L286.3 129.5L286.0 128.8L285.7 128.2L285.4 127.5L285.1 126.8L284.8 126.2L284.5 125.5L284.2 124.9L283.8 124.2L283.5 123.6L283.2 122.9L282.8 122.3L282.5 121.6L282.2 121.0L281.8 120.4L281.5 119.7L281.1 119.1L280.7 118.5L280.4 117.8L280.0 117.2L279.6 116.6L279.3 116.0L278.9 115.3L278.5 114.7L278.1 114.1L277.7 113.5L277.4 112.9L277.0 112.3L276.6 111.6L276.2 111.0L275.8 110.4L275.3 109.8L274.9 109.2L274.5 108.6L274.1 108.0L273.7 107.4L273.2 106.9L272.8 106.3L272.4 105.7L271.9 105.1L271.5 104.5L271.1 104.0L270.6 103.4L270.2 102.8L269.7 102.2L269.3 101.7L268.8 101.1L268.3 100.5L267.9 100.0L267.4 99.4L266.9 98.9L266.5 98.3L266.0 97.8L265.5 97.2L265.0 96.7L264.5 96.2L264.0 95.6L263.5 95.1L263.0 94.6L262.5 94.0L262.0 93.5L261.5 93.0L261.0 92.5L260.5 91.9L260.0 91.4L259.5 90.9L258.9 90.4L258.4 89.9L257.9 89.4L257.4 88.9L256.8 88.4L256.3 87.9L255.8 87.4L255.2 87.0L254.7 86.5L254.1 86.0L253.6 85.5L253.0 85.0L252.5 84.6L251.9 84.1L251.3 83.6L250.8 83.2L250.2 82.7L249.6 82.3L249.1 81.8L248.5 81.4L247.9 80.9L247.3 80.5L246.8 80.1L246.2 79.6L245.6 79.2L245.0 78.8L244.4 78.4L243.8 77.9L243.2 77.5L242.6 77.1L242.0 76.7L241.4 76.3L240.8 75.9L240.2 75.5L239.6 75.1L239.0 74.7L238.3 74.3L237.7 73.9L237.1 73.6L236.5 73.2L235.9 72.8L235.2 72.4L234.6 72.1Z" fill="#f7e3bd"/><path d="M297.1 180.3L234.6 72.1L233.8 72.1L232.9 72.1L232.1 72.1L231.2 72.1L230.4 72.2L229.5 72.2L228.7 72.3L227.8 72.3L227.0 72.4L226.1 72.5L225.3 72.5L224.4 72.6L223.6 72.7L222.7 72.8L221.9 72.9L221.0 73.0L220.2 73.2L219.3 73.3L218.5 73.4L217.6 73.6L216.8 73.7L215.9 73.9L215.1 74.1L214.2 74.2L213.3 74.4L212.5 74.6L211.6 74.8L210.8 75.0L209.9 75.2L209.1 75.5L208.2 75.7L207.4 75.9L206.5 76.2L205.7 76.4L204.9 76.7L204.0 77.0L203.2 77.2L202.3 77.5L201.5 77.8L200.7 78.1L199.8 78.4L199.0 78.7L198.2 79.1L197.3 79.4L196.5 79.7L195.7 80.1L194.8 80.4L194.0 80.8L193.2 81.2L192.4 81.6L191.6 81.9L190.7 82.3L189.9 82.7L189.1 83.1L188.3 83.5L187.5 84.0L186.7 84.4L185.9 84.8L185.1 85.3L184.3 85.7L183.6 86.2L182.8 86.7L182.0 87.1L181.2 87.6L180.4 88.1L179.7 88.6L178.9 89.1L178.1 89.6L177.4 90.1L176.6 90.7L175.9 91.2L175.1 91.7L174.4 92.3L173.6 92.8L172.9 93.4L172.2 93.9L171.4 94.5L170.7 95.1L170.0 95.7L169.3 96.3L168.6 96.9L167.9 97.5L167.2 98.1L166.5 98.7L165.8 99.4L165.1 100.0L164.4 100.6L163.7 101.3L163.1 101.9L162.4 102.6L161.7 103.2L161.1 103.9L160.4 104.6L159.8 105.3L159.2 106.0L158.5 106.7L157.9 107.4L157.3 108.1L156.7 108.8L156.0 109.5L155.4 110.2L154.8 111.0L154.3 111.7L153.7 112.4L153.1 113.2L152.5 114.0L151.9 114.7L151.4 115.5L150.8 116.2L150.3 117.0L149.7 117.8L149.2 118.6L148.7 119.4L148.2 120.2L147.6 121.0L147.1 121.8L146.6 122.6L146.1 123.4L145.6 124.2L145.2 125.0L144.7 125.9L144.2 126.7L143.8 127.6L143.3 128.4L142.9 129.2L142.4 130.1L142.0 130.9L141.6 131.8L141.2 132.7L140.7 133.5L140.3 134.4L139.9 135.3L139.6 136.2L139.2 137.0L138.8 137.9L138.4 138.8L138.1 139.7L137.7 140.6L137.4 141.5L137.1 142.4L136.7 143.3L136.4 144.2L136.1 145.1L135.8 146.1L135.5 147.0L135.2 147.9L135.0 148.8L134.7 149.8L134.4 150.7L134.2 151.6L133.9 152.5L133.7 153.5L133.5 154.4L133.2 155.4L133.0 156.3L132.8 157.3L132.6 158.2L132.4 159.1L132.2 160.1L132.1 161.0L131.9 162.0L131.8 163.0L131.6 163.9L131.5 164.9L131.3 165.8L131.2 166.8L131.1 167.8L131.0 168.7L130.9 169.7L130.8 170.7L130.7 171.6L130.7 172.6L130.6 173.6L130.5 174.5L130.5 175.5L130.5 176.5L130.4 177.4L130.4 178.4L130.4 179.4L130.4 180.3Z" fill="#dfe7f5"/><path d="M22.0 180.3H368.0M297.1 322.0V22.0" stroke="#77716a" fill="none"/><path d="M297.1 180.3L297.1 176.0L296.8 171.6L296.4 167.3L295.9 162.9L295.2 158.6L294.4 154.3L293.4 150.1L292.3 145.9L291.0 141.7L289.6 137.6L288.0 133.5L286.3 129.5L284.5 125.5L282.5 121.6L280.4 117.8L278.1 114.1L275.8 110.4L273.2 106.9L270.6 103.4L267.9 100.0L265.0 96.7L262.0 93.5L258.9 90.4L255.8 87.4L252.5 84.6L249.1 81.8L245.6 79.2L242.0 76.7L238.3 74.3L234.6 72.1L230.8 70.0L226.9 68.0L222.9 66.1L218.9 64.4L214.8 62.9L210.7 61.5L206.5 60.2L202.3 59.0L198.1 58.1L193.8 57.2L189.5 56.5L185.1 56.0L180.8 55.6L176.4 55.4L172.1 55.3L167.7 55.4L163.3 55.6L159.0 56.0L154.7 56.5L150.4 57.2L146.1 58.1L141.8 59.0L137.6 60.2L133.4 61.5L129.3 62.9L125.2 64.4L121.2 66.1L117.2 68.0L113.4 70.0L109.5 72.1L105.8 74.3L102.1 76.7L98.6 79.2L95.1 81.8L91.7 84.6L88.4 87.4L85.2 90.4L82.1 93.5L79.1 96.7L76.3 100.0L73.5 103.4L70.9 106.9L68.4 110.4L66.0 114.1L63.8 117.8L61.7 121.6L59.7 125.5L57.8 129.5L56.1 133.5L54.6 137.6L53.1 141.7L51.9 145.9L50.7 150.1L49.7 154.3L48.9 158.6L48.2 162.9L47.7 167.3L47.3 171.6L47.1 176.0L47.0 180.3L47.1 184.7L47.3 189.1L47.7 193.4L48.2 197.7L48.9 202.0L49.7 206.3L50.7 210.6L51.9 214.8L53.1 219.0L54.6 223.1L56.1 227.2L57.8 231.2L59.7 235.1L61.7 239.0L63.8 242.8L66.0 246.6L68.4 250.2L70.9 253.8L73.5 257.3L76.3 260.7L79.1 264.0L82.1 267.2L85.2 270.3L88.4 273.2L91.7 276.1L95.1 278.8L98.6 281.5L102.1 284.0L105.8 286.3L109.5 288.6L113.4 290.7L117.2 292.7L121.2 294.5L125.2 296.2L129.3 297.8L133.4 299.2L137.6 300.5L141.8 301.6L146.1 302.6L150.4 303.4L154.7 304.1L159.0 304.6L163.3 305.0L167.7 305.3L172.1 305.3L176.4 305.3L180.8 305.0L185.1 304.6L189.5 304.1L193.8 303.4L198.1 302.6L202.3 301.6L206.5 300.5L210.7 299.2L214.8 297.8L218.9 296.2L222.9 294.5L226.9 292.7L230.8 290.7L234.6 288.6L238.3 286.3L242.0 284.0L245.6 281.5L249.1 278.8L252.5 276.1L255.8 273.2L258.9 270.3L262.0 267.2L265.0 264.0L267.9 260.7L270.6 257.3L273.2 253.8L275.8 250.2L278.1 246.6L280.4 242.8L282.5 239.0L284.5 235.1L286.3 231.2L288.0 227.2L289.6 223.1L291.0 219.0L292.3 214.8L293.4 210.6L294.4 206.3L295.2 202.0L295.9 197.7L296.4 193.4L296.8 189.1L297.1 184.7L297.1 180.3" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M297.1 180.3L297.2 180.3L297.2 180.3L297.4 180.3L297.6 180.3L297.8 180.2L298.1 180.2L298.5 180.1L298.9 180.0L299.4 179.8L299.9 179.6L300.4 179.4L301.0 179.1L301.6 178.7L302.3 178.3L303.0 177.9L303.7 177.4L304.5 176.8L305.2 176.2L306.0 175.5L306.8 174.8L307.6 173.9L308.4 173.0L309.2 172.0L310.0 171.0L310.8 169.9L311.6 168.6L312.3 167.4L313.0 166.0L313.7 164.6L314.4 163.1L315.0 161.5L315.6 159.8L316.1 158.1L316.6 156.3L317.0 154.5L317.3 152.5L317.6 150.6L317.8 148.5L317.9 146.4L318.0 144.2L317.9 142.0L317.8 139.8L317.6 137.5L317.3 135.2L316.8 132.8L316.3 130.4L315.7 128.0L314.9 125.6L314.1 123.1L313.1 120.7L312.1 118.2L310.9 115.8L309.6 113.3L308.1 110.9L306.6 108.5L304.9 106.1L303.2 103.8L301.3 101.5L299.3 99.2L297.1 97.0L294.9 94.8L292.5 92.8L290.1 90.7L287.5 88.8L284.8 86.9L282.0 85.2L279.2 83.5L276.2 81.9L273.1 80.4L270.0 79.0L266.7 77.7L263.4 76.6L260.0 75.6L256.5 74.7L253.0 73.9L249.4 73.2L245.8 72.7L242.1 72.4L238.4 72.2L234.6 72.1L230.8 72.2L227.0 72.4L223.2 72.8L219.3 73.3L215.5 74.0L211.6 74.8L207.8 75.8L204.0 77.0L200.2 78.3L196.5 79.7L192.8 81.4L189.1 83.1L185.5 85.1L182.0 87.1L178.5 89.4L175.1 91.7L171.8 94.2L168.6 96.9L165.4 99.7L162.4 102.6L159.5 105.6L156.7 108.8L154.0 112.1L151.4 115.5L148.9 119.0L146.6 122.6L144.5 126.3L142.4 130.1L140.5 134.0L138.8 137.9L137.2 142.0L135.8 146.1L134.6 150.2L133.5 154.4L132.5 158.7L131.8 163.0L131.2 167.3L130.7 171.6L130.5 176.0L130.4 180.3L130.5 184.7L130.7 189.1L131.2 193.4L131.8 197.7L132.5 202.0L133.5 206.2L134.6 210.5L135.8 214.6L137.2 218.7L138.8 222.7L140.5 226.7L142.4 230.6L144.5 234.4L146.6 238.1L148.9 241.7L151.4 245.2L154.0 248.6L156.7 251.9L159.5 255.0L162.4 258.1L165.4 261.0L168.6 263.8L171.8 266.4L175.1 268.9L178.5 271.3L182.0 273.5L185.5 275.6L189.1 277.5L192.8 279.3L196.5 280.9L200.2 282.4L204.0 283.7L207.8 284.9L211.6 285.9L215.5 286.7L219.3 287.4L223.2 287.9L227.0 288.3L230.8 288.5L234.6 288.6L238.4 288.5L242.1 288.3L245.8 287.9L249.4 287.4L253.0 286.8L256.5 286.0L260.0 285.1L263.4 284.1L266.7 282.9L270.0 281.7L273.1 280.3L276.2 278.8L279.2 277.2L282.0 275.5L284.8 273.7L287.5 271.9L290.1 269.9L292.5 267.9L294.9 265.8L297.1 263.7L299.3 261.5L301.3 259.2L303.2 256.9L304.9 254.5L306.6 252.2L308.1 249.8L309.6 247.3L310.9 244.9L312.1 242.4L313.1 240.0L314.1 237.5L314.9 235.1L315.7 232.7L316.3 230.3L316.8 227.9L317.3 225.5L317.6 223.2L317.8 220.9L317.9 218.6L318.0 216.4L317.9 214.3L317.8 212.2L317.6 210.1L317.3 208.1L317.0 206.2L316.6 204.3L316.1 202.5L315.6 200.8L315.0 199.2L314.4 197.6L313.7 196.1L313.0 194.7L312.3 193.3L311.6 192.0L310.8 190.8L310.0 189.7L309.2 188.6L308.4 187.7L307.6 186.7L306.8 185.9L306.0 185.2L305.2 184.5L304.5 183.8L303.7 183.3L303.0 182.8L302.3 182.3L301.6 181.9L301.0 181.6L300.4 181.3L299.9 181.1L299.4 180.9L298.9 180.7L298.5 180.6L298.1 180.5L297.8 180.4L297.6 180.4L297.4 180.4L297.2 180.3L297.2 180.3L297.1 180.3" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M297.1 180.3L215.8 39.6" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><circle cx="234.6" cy="72.1" r="4.6" fill="#c0392b"/><circle cx="234.6" cy="288.6" r="4.6" fill="#c0392b"/><circle cx="297.1" cy="180.3" r="4.6" fill="#c0392b"/><text x="130" y="196" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">−4</text><text x="378" y="174" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="304" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="222" y="34" font-size="13" font-weight="600" fill="#a86b07" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = 2π/3</text><text x="57" y="164" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">圓</text><text x="324" y="135" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">心臟線</text><text x="305" y="197" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">極點</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">上半：橘色用圓，藍色用心臟線</div></div></div></figure>

== 步驟
**交點**

- $-6\cos\theta=2-2\cos\theta\Rightarrow\cos\theta=-\frac12$ :: 聯立。
- $\theta=\frac{2\pi}3,\frac{4\pi}3$，這時 $r=3$ :: 兩個交點。
- 極點也是交點：圓在 $\theta=\frac\pi2$ 時 $r=0$，心臟線在 $\theta=0$ 時 $r=0$ :: 聯立看不到，要從圖或 $r=0$ 找。

**拆區域**

- 兩條曲線都對 $x$ 軸對稱，只算上半再乘 $2$ :: 把 $\theta$ 換成 $-\theta$，兩個式子都不變。
- $\frac\pi2\le\theta\le\frac{2\pi}3$：射線先碰到圓，用 $r=-6\cos\theta$ :: 例如 $\theta=100^\circ$，圓 $r\approx1.04$，心臟線 $r\approx2.35$。共同部分只到比較近的那條。
- $\frac{2\pi}3\le\theta\le\pi$：射線先碰到心臟線，用 $r=2-2\cos\theta$ :: 例如 $\theta=\pi$，心臟線 $r=4$，圓 $r=6$。
- $0\le\theta\lt\frac\pi2$：這個方向沒有共同部分 :: 圓整個在 $y$ 軸左邊。

**積分**

- $\frac A2=$ 第一段 $\frac12\int_{\pi/2}^{2\pi/3}(-6\cos\theta)^2\,d\theta$ 加第二段 $\frac12\int_{2\pi/3}^\pi(2-2\cos\theta)^2\,d\theta$ :: 兩段各用自己的邊界。
- 第一段 $=18\int_{\pi/2}^{2\pi/3}\cos^2\theta\,d\theta=9\left[\theta+\frac{\sin2\theta}2\right]_{\pi/2}^{2\pi/3}$ :: $\frac{36}2=18$，再用半角公式。
- $=9\left(\frac{2\pi}3-\frac{\sqrt3}4-\frac\pi2\right)=\frac{3\pi}2-\frac{9\sqrt3}4$ :: $\sin\frac{4\pi}3=-\frac{\sqrt3}2$，$\sin\pi=0$。
- 第二段 $=\frac12\int_{2\pi/3}^\pi(4-8\cos\theta+4\cos^2\theta)\,d\theta$ :: 展開平方。
- $=\int_{2\pi/3}^\pi(3-4\cos\theta+\cos2\theta)\,d\theta$ :: 乘進 $\frac12$，$2\cos^2\theta=1+\cos2\theta$。
- $=\left[3\theta-4\sin\theta+\frac{\sin2\theta}2\right]_{2\pi/3}^\pi$ :: 逐項積分。
- $=3\pi-\left(2\pi-2\sqrt3-\frac{\sqrt3}4\right)=\pi+\frac{9\sqrt3}4$ :: $\sin\frac{2\pi}3=\frac{\sqrt3}2$。
- $\frac A2=\frac{3\pi}2-\frac{9\sqrt3}4+\pi+\frac{9\sqrt3}4=\frac{5\pi}2$ :: 根號項抵消。
- $A=5\pi$ :: 乘 $2$。約 $15.7$。

== 驗算與錯法
**換方法驗算。** 心臟線的總面積是 $\frac12\int_0^{2\pi}(2-2\cos\theta)^2\,d\theta=6\pi$。扣掉在圓外面的部分。上半的這部分是
$$\begin{aligned}&\frac12\int_0^{2\pi/3}(2-2\cos\theta)^2d\theta-\frac12\int_{\pi/2}^{2\pi/3}36\cos^2\theta\,d\theta\\&=\left(2\pi-\frac{9\sqrt3}4\right)-\left(\frac{3\pi}2-\frac{9\sqrt3}4\right)\\&=\frac\pi2\end{aligned}$$
兩半合計 $\pi$，$6\pi-\pi=5\pi$，相同。

**常見錯法一。** 圓的那一段從 $\theta=0$ 開始積。$0\le\theta\le\frac\pi2$ 時 $-6\cos\theta\le0$，畫的是圓的**下半部**，光是上半的算式就多出 $\frac{9\pi}2$。

**常見錯法二。** 看到兩條曲線就寫 $\frac12\int(r_1^2-r_2^2)\,d\theta$。那是夾在中間的區域。這題要的是共同部分，每個方向只有一條外邊界，不用相減。
:::

:::warn 兩曲線之間：先平方再相減
外減內的面積是
$$\frac12\int(r_{\text{外}}^2-r_{\text{內}}^2)\,d\theta,\qquad\text{不是 }\ \frac12\int(r_{\text{外}}-r_{\text{內}})^2\,d\theta$$
用兩個同心圓檢查：半徑 $3$ 和 $1$ 之間是 $9\pi-\pi=8\pi$。先平方再相減得 $\frac12\cdot2\pi\cdot(9-1)=8\pi$，正確；先相減再平方得 $\frac12\cdot2\pi\cdot2^2=4\pi$，錯。
:::

### 弧長

:::theorem 10.14（極座標曲線的弧長 Arc length of a polar curve）
設 $f'$ 在 $\alpha\le\theta\le\beta$ 上連續。$r=f(\theta)$ 的圖形從 $\theta=\alpha$ 到 $\theta=\beta$ 的長度是
$$\begin{aligned}s&=\int_\alpha^\beta\sqrt{[f(\theta)]^2+[f'(\theta)]^2}\,d\theta\\&=\int_\alpha^\beta\sqrt{r^2+\left(\frac{dr}{d\theta}\right)^2}\,d\theta\end{aligned}$$
:::

:::proof 從參數式的弧長推出來
$x=f(\theta)\cos\theta$、$y=f(\theta)\sin\theta$，由乘法法則
$$\frac{dx}{d\theta}=f'\cos\theta-f\sin\theta,\qquad\frac{dy}{d\theta}=f'\sin\theta+f\cos\theta$$
平方相加時，交叉項 $-2ff'\sin\theta\cos\theta$ 和 $+2ff'\sin\theta\cos\theta$ 抵消：
$$\begin{aligned}\left(\frac{dx}{d\theta}\right)^2+\left(\frac{dy}{d\theta}\right)^2&=(f'^2+f^2)(\cos^2\theta+\sin^2\theta)\\&=f^2+f'^2\end{aligned}$$
代入定理 10.8 就得到公式。
:::

兩項各有意義：$r\,d\theta$ 是繞著極點轉的距離，$dr$ 是往外走的距離，兩個方向垂直，所以用畢氏定理。只寫 $\int r\,d\theta$ 會漏掉往外走的部分。和 10.3 一樣，**曲線重描，長度就重算**。

:::example ch10/10.5/4 心臟線的長度 [fold]
求心臟線 $r=f(\theta)=2-2\cos\theta$ 從 $\theta=0$ 到 $\theta=2\pi$ 的弧長。

<figure data-fig="card16" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 310 306" role="img" aria-label="r = 2 − 2 cos θ，走一圈" style="width:100%;max-width:350px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 155.2H288.0M225.9 284.0V22.0" stroke="#77716a" fill="none"/><path d="M225.9 155.2L226.0 155.2L226.1 155.2L226.2 155.2L226.4 155.2L226.7 155.1L227.0 155.0L227.4 154.9L227.8 154.8L228.3 154.6L228.9 154.4L229.4 154.2L230.1 153.9L230.7 153.5L231.4 153.1L232.2 152.6L232.9 152.1L233.7 151.5L234.5 150.8L235.4 150.1L236.2 149.3L237.1 148.4L237.9 147.4L238.8 146.4L239.6 145.3L240.5 144.0L241.3 142.8L242.1 141.4L242.9 140.0L243.6 138.4L244.3 136.8L245.0 135.1L245.6 133.4L246.1 131.5L246.6 129.6L247.1 127.7L247.4 125.6L247.7 123.5L247.9 121.3L248.1 119.1L248.1 116.8L248.1 114.4L247.9 112.0L247.7 109.6L247.3 107.1L246.9 104.6L246.3 102.0L245.7 99.4L244.9 96.9L244.0 94.2L242.9 91.6L241.8 89.0L240.5 86.4L239.1 83.8L237.6 81.2L236.0 78.7L234.2 76.1L232.3 73.6L230.3 71.2L228.2 68.8L225.9 66.4L223.6 64.1L221.1 61.9L218.4 59.7L215.7 57.7L212.8 55.7L209.9 53.8L206.8 52.0L203.7 50.3L200.4 48.7L197.0 47.2L193.6 45.9L190.1 44.7L186.5 43.6L182.8 42.6L179.0 41.8L175.2 41.1L171.3 40.5L167.4 40.2L163.4 39.9L159.4 39.8L155.4 39.9L151.3 40.2L147.3 40.6L143.2 41.1L139.1 41.9L135.0 42.8L131.0 43.8L126.9 45.1L122.9 46.5L118.9 48.0L115.0 49.7L111.1 51.6L107.2 53.7L103.5 55.9L99.8 58.3L96.2 60.8L92.6 63.5L89.2 66.3L85.9 69.2L82.6 72.4L79.5 75.6L76.5 79.0L73.7 82.5L70.9 86.1L68.3 89.8L65.9 93.7L63.6 97.6L61.4 101.7L59.4 105.8L57.6 110.0L55.9 114.3L54.4 118.7L53.0 123.1L51.9 127.6L50.9 132.1L50.1 136.7L49.4 141.3L49.0 145.9L48.7 150.6L48.6 155.2L48.7 159.9L49.0 164.5L49.4 169.1L50.1 173.7L50.9 178.3L51.9 182.8L53.0 187.3L54.4 191.7L55.9 196.1L57.6 200.4L59.4 204.6L61.4 208.8L63.6 212.8L65.9 216.8L68.3 220.6L70.9 224.3L73.7 228.0L76.5 231.5L79.5 234.8L82.6 238.1L85.9 241.2L89.2 244.2L92.6 247.0L96.2 249.7L99.8 252.2L103.5 254.5L107.2 256.8L111.1 258.8L115.0 260.7L118.9 262.4L122.9 264.0L126.9 265.4L131.0 266.6L135.0 267.7L139.1 268.6L143.2 269.3L147.3 269.9L151.3 270.3L155.4 270.5L159.4 270.6L163.4 270.5L167.4 270.3L171.3 269.9L175.2 269.4L179.0 268.7L182.8 267.8L186.5 266.9L190.1 265.8L193.6 264.6L197.0 263.2L200.4 261.7L203.7 260.2L206.8 258.5L209.9 256.7L212.8 254.8L215.7 252.8L218.4 250.7L221.1 248.6L223.6 246.3L225.9 244.0L228.2 241.7L230.3 239.3L232.3 236.8L234.2 234.3L236.0 231.8L237.6 229.2L239.1 226.6L240.5 224.0L241.8 221.4L242.9 218.8L244.0 216.2L244.9 213.6L245.7 211.0L246.3 208.4L246.9 205.9L247.3 203.4L247.7 200.9L247.9 198.4L248.1 196.0L248.1 193.7L248.1 191.4L247.9 189.1L247.7 187.0L247.4 184.8L247.1 182.8L246.6 180.8L246.1 178.9L245.6 177.1L245.0 175.3L244.3 173.6L243.6 172.0L242.9 170.5L242.1 169.0L241.3 167.7L240.5 166.4L239.6 165.2L238.8 164.1L237.9 163.0L237.1 162.1L236.2 161.2L235.4 160.4L234.5 159.6L233.7 158.9L232.9 158.3L232.2 157.8L231.4 157.3L230.7 156.9L230.1 156.6L229.4 156.3L228.9 156.0L228.3 155.8L227.8 155.6L227.4 155.5L227.0 155.4L226.7 155.3L226.4 155.3L226.2 155.2L226.1 155.2L226.0 155.2L225.9 155.2" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M217.4 58.4L224.4 71.8L231.3 64.3Z" fill="#2c3e7a"/><path d="M197.9 263.2L182.9 262.8L186.0 272.5Z" fill="#2c3e7a"/><circle cx="225.9" cy="155.2" r="4.6" fill="#c0392b"/><circle cx="48.6" cy="155.2" r="4.6" fill="#c0392b"/><text x="298" y="149" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="233" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="57" y="147" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π</text><text x="192" y="173" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">θ = 0、2π</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">r = 2 − 2 cos θ，走一圈</div></div></div></figure>

== 步驟
- $f'(\theta)=2\sin\theta$ :: $-2\cos\theta$ 的導數。
- $f^2+f'^2=(2-2\cos\theta)^2+(2\sin\theta)^2$ :: 代入定理 10.14 根號裡面。
- $=4-8\cos\theta+4\cos^2\theta+4\sin^2\theta=8-8\cos\theta$ :: 展開，$4\cos^2\theta+4\sin^2\theta=4$。
- $=8(1-\cos\theta)=16\sin^2\frac\theta2$ :: 半角公式 $1-\cos\theta=2\sin^2\frac\theta2$。目的是把根號開掉。
- $\sqrt{16\sin^2\frac\theta2}=4\left\lvert\sin\frac\theta2\right\rvert=4\sin\frac\theta2$ :: $0\le\theta\le2\pi$ 時 $0\le\frac\theta2\le\pi$，正弦不是負的，絕對值才可以拿掉。
- $s=\int_0^{2\pi}4\sin\frac\theta2\,d\theta=\left[-8\cos\frac\theta2\right]_0^{2\pi}$ :: $\sin\frac\theta2$ 的反導函數是 $-2\cos\frac\theta2$。
- $=-8\cos\pi+8\cos0=8+8=16$ :: 答案是 $16$。

== 驗算與錯法
**數值驗算。** 辛普森法，$n=4$，$h=\frac\pi2$，函數 $4\sin\frac\theta2$：$\frac\pi6\left[0+4(2.828)+2(4)+4(2.828)+0\right]\approx16.04$，接近 $16$。

**合理性檢查。** 心臟線寬 $4$ 多一點、高 $3\sqrt3\approx5.2$，圍住它的長方形周長約 $19.4$，$16$ 比它小，合理。

**常見錯法一。** 寫成 $\int_0^{2\pi}r\,d\theta=4\pi\approx12.6$，漏掉 $f'$。

**常見錯法二。** 換成 $r=2+2\cos\theta$ 時照抄同樣的做法。那時根號是 $4\left\lvert\cos\frac\theta2\right\rvert$，在 $\pi\lt\theta\le2\pi$ 餘弦是負的，要拆開。直接積分會得到 $0$。
:::

### 旋轉曲面的面積

:::theorem 10.15（旋轉曲面的面積 Area of a surface of revolution）
設 $f'$ 在 $\alpha\le\theta\le\beta$ 上連續。$r=f(\theta)$ 的圖形從 $\theta=\alpha$ 到 $\theta=\beta$ 繞指定直線旋轉，曲面面積是
1. 繞極軸：$\ S=2\pi\displaystyle\int_\alpha^\beta f(\theta)\sin\theta\sqrt{[f(\theta)]^2+[f'(\theta)]^2}\,d\theta$
2. 繞直線 $\theta=\frac\pi2$：$\ S=2\pi\displaystyle\int_\alpha^\beta f(\theta)\cos\theta\sqrt{[f(\theta)]^2+[f'(\theta)]^2}\,d\theta$
:::

和 10.3 是同一個公式 $S=2\pi\int(\text{到軸的距離})\,ds$。繞極軸，距離是 $y=r\sin\theta$；繞 $\theta=\frac\pi2$（$y$ 軸），距離是 $x=r\cos\theta$。同樣要求距離在整段範圍內 $\ge0$，而且曲線只描一次。

:::example ch10/10.5/5 收口的環面 [fold]
求圓 $r=f(\theta)=\cos\theta$ 繞直線 $\theta=\frac\pi2$ 旋轉所得曲面的面積。

<figure data-fig="torus" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 340 230" role="img" aria-label="圓繞 y 軸轉一圈，中間的洞縮成一點" style="width:100%;max-width:380px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M274.1 120.5L274.0 116.7L273.6 112.9L273.0 109.1L272.0 105.4L270.8 101.8L269.4 98.2L267.7 94.8L265.8 91.5L263.7 88.3L261.3 85.3L258.8 82.5L256.0 79.8L253.1 77.4L250.0 75.1L246.7 73.1L243.4 71.3L239.9 69.7L236.3 68.4L232.6 67.4L228.9 66.6L225.1 66.1L221.2 65.8L217.4 65.8L213.6 66.1L209.8 66.6L206.1 67.4L202.4 68.4L198.8 69.7L195.3 71.3L191.9 73.1L188.7 75.1L185.6 77.4L182.7 79.8L179.9 82.5L177.3 85.3L175.0 88.3L172.8 91.5L170.9 94.8L169.3 98.2L167.8 101.8L166.6 105.4L165.7 109.1L165.1 112.9L164.7 116.7L164.5 120.5L164.7 124.3L165.1 128.1L165.7 131.8L166.6 135.5L167.8 139.2L169.3 142.7L170.9 146.2L172.8 149.5L175.0 152.6L177.3 155.6L179.9 158.5L182.7 161.1L185.6 163.6L188.7 165.8L191.9 167.8L195.3 169.6L198.8 171.2L202.4 172.5L206.1 173.6L209.8 174.3L213.6 174.9L217.4 175.1L221.2 175.1L225.1 174.9L228.9 174.3L232.6 173.6L236.3 172.5L239.9 171.2L243.4 169.6L246.7 167.8L250.0 165.8L253.1 163.6L256.0 161.1L258.8 158.5L261.3 155.6L263.7 152.6L265.8 149.5L267.7 146.2L269.4 142.7L270.8 139.2L272.0 135.5L273.0 131.8L273.6 128.1L274.0 124.3L274.1 120.5Z" fill="#dfe7f5"/><path d="M164.5 120.5L164.4 116.7L164.0 112.9L163.3 109.1L162.4 105.4L161.2 101.8L159.8 98.2L158.1 94.8L156.2 91.5L154.0 88.3L151.7 85.3L149.1 82.5L146.4 79.8L143.5 77.4L140.4 75.1L137.1 73.1L133.7 71.3L130.2 69.7L126.6 68.4L123.0 67.4L119.2 66.6L115.4 66.1L111.6 65.8L107.8 65.8L104.0 66.1L100.2 66.6L96.4 67.4L92.8 68.4L89.2 69.7L85.7 71.3L82.3 73.1L79.1 75.1L76.0 77.4L73.0 79.8L70.3 82.5L67.7 85.3L65.4 88.3L63.2 91.5L61.3 94.8L59.6 98.2L58.2 101.8L57.0 105.4L56.1 109.1L55.4 112.9L55.0 116.7L54.9 120.5L55.0 124.3L55.4 128.1L56.1 131.8L57.0 135.5L58.2 139.2L59.6 142.7L61.3 146.2L63.2 149.5L65.4 152.6L67.7 155.6L70.3 158.5L73.0 161.1L76.0 163.6L79.1 165.8L82.3 167.8L85.7 169.6L89.2 171.2L92.8 172.5L96.4 173.6L100.2 174.3L104.0 174.9L107.8 175.1L111.6 175.1L115.4 174.9L119.2 174.3L123.0 173.6L126.6 172.5L130.2 171.2L133.7 169.6L137.1 167.8L140.4 165.8L143.5 163.6L146.4 161.1L149.1 158.5L151.7 155.6L154.0 152.6L156.2 149.5L158.1 146.2L159.8 142.7L161.2 139.2L162.4 135.5L163.3 131.8L164.0 128.1L164.4 124.3L164.5 120.5Z" fill="#efece4"/><path d="M22.0 120.5H318.0M164.5 208.0V22.0" stroke="#77716a" fill="none"/><path d="M274.1 120.5L274.0 116.7L273.6 112.9L273.0 109.1L272.0 105.4L270.8 101.8L269.4 98.2L267.7 94.8L265.8 91.5L263.7 88.3L261.3 85.3L258.8 82.5L256.0 79.8L253.1 77.4L250.0 75.1L246.7 73.1L243.4 71.3L239.9 69.7L236.3 68.4L232.6 67.4L228.9 66.6L225.1 66.1L221.2 65.8L217.4 65.8L213.6 66.1L209.8 66.6L206.1 67.4L202.4 68.4L198.8 69.7L195.3 71.3L191.9 73.1L188.7 75.1L185.6 77.4L182.7 79.8L179.9 82.5L177.3 85.3L175.0 88.3L172.8 91.5L170.9 94.8L169.3 98.2L167.8 101.8L166.6 105.4L165.7 109.1L165.1 112.9L164.7 116.7L164.5 120.5L164.7 124.3L165.1 128.1L165.7 131.8L166.6 135.5L167.8 139.2L169.3 142.7L170.9 146.2L172.8 149.5L175.0 152.6L177.3 155.6L179.9 158.5L182.7 161.1L185.6 163.6L188.7 165.8L191.9 167.8L195.3 169.6L198.8 171.2L202.4 172.5L206.1 173.6L209.8 174.3L213.6 174.9L217.4 175.1L221.2 175.1L225.1 174.9L228.9 174.3L232.6 173.6L236.3 172.5L239.9 171.2L243.4 169.6L246.7 167.8L250.0 165.8L253.1 163.6L256.0 161.1L258.8 158.5L261.3 155.6L263.7 152.6L265.8 149.5L267.7 146.2L269.4 142.7L270.8 139.2L272.0 135.5L273.0 131.8L273.6 128.1L274.0 124.3L274.1 120.5" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M164.5 120.5L164.4 116.7L164.0 112.9L163.3 109.1L162.4 105.4L161.2 101.8L159.8 98.2L158.1 94.8L156.2 91.5L154.0 88.3L151.7 85.3L149.1 82.5L146.4 79.8L143.5 77.4L140.4 75.1L137.1 73.1L133.7 71.3L130.2 69.7L126.6 68.4L123.0 67.4L119.2 66.6L115.4 66.1L111.6 65.8L107.8 65.8L104.0 66.1L100.2 66.6L96.4 67.4L92.8 68.4L89.2 69.7L85.7 71.3L82.3 73.1L79.1 75.1L76.0 77.4L73.0 79.8L70.3 82.5L67.7 85.3L65.4 88.3L63.2 91.5L61.3 94.8L59.6 98.2L58.2 101.8L57.0 105.4L56.1 109.1L55.4 112.9L55.0 116.7L54.9 120.5L55.0 124.3L55.4 128.1L56.1 131.8L57.0 135.5L58.2 139.2L59.6 142.7L61.3 146.2L63.2 149.5L65.4 152.6L67.7 155.6L70.3 158.5L73.0 161.1L76.0 163.6L79.1 165.8L82.3 167.8L85.7 169.6L89.2 171.2L92.8 172.5L96.4 173.6L100.2 174.3L104.0 174.9L107.8 175.1L111.6 175.1L115.4 174.9L119.2 174.3L123.0 173.6L126.6 172.5L130.2 171.2L133.7 169.6L137.1 167.8L140.4 165.8L143.5 163.6L146.4 161.1L149.1 158.5L151.7 155.6L154.0 152.6L156.2 149.5L158.1 146.2L159.8 142.7L161.2 139.2L162.4 135.5L163.3 131.8L164.0 128.1L164.4 124.3L164.5 120.5" stroke="#8d877c" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M164.5 202.5L164.5 30.8" stroke="#a86b07" stroke-width="2" fill="none" stroke-dasharray="5 4"/><circle cx="219.3" cy="120.5" r="4.6" fill="#c0392b"/><text x="274" y="136" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="328" y="114" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="172" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="219" y="111" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">圓心</text><text x="175" y="199" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">旋轉軸 θ = π/2</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">圓繞 y 軸轉一圈，中間的洞縮成一點</div></div></div></figure>

== 步驟
- $r=\cos\theta$ 是圓心 $\left(\frac12,0\right)$、直徑 $1$ 的圓，$0\le\theta\le\pi$ 剛好走一圈 :: 先決定上下限。$\theta$ 從 $0$ 到 $\frac\pi2$ 畫上半，從 $\frac\pi2$ 到 $\pi$（$r\lt0$）畫下半。
- $f'(\theta)=-\sin\theta$ :: 微分。
- $\sqrt{f^2+f'^2}=\sqrt{\cos^2\theta+\sin^2\theta}=1$ :: 根號很乾淨。
- 到轉軸的距離：$x=r\cos\theta=\cos^2\theta\ge0$ :: 繞 $y$ 軸，用第 2 式。$r$ 有正有負，但 $x$ 永遠不是負的。
- $S=2\pi\int_0^\pi\cos\theta\cdot\cos\theta\cdot1\,d\theta=2\pi\int_0^\pi\cos^2\theta\,d\theta$ :: 代入定理 10.15。
- $=\pi\int_0^\pi(1+\cos2\theta)\,d\theta=\pi\left[\theta+\frac{\sin2\theta}2\right]_0^\pi$ :: 半角公式，$2\pi\cdot\frac12=\pi$。
- $=\pi\cdot\pi=\pi^2$ :: 約 $9.87$。

== 驗算與錯法
**換方法驗算。** 帕普斯定理：曲線繞不穿過它的軸旋轉，面積等於「曲線長」乘「形心走過的距離」。圓周長 $\pi$，圓心離軸 $\frac12$，走過 $2\pi\cdot\frac12=\pi$，面積 $\pi\cdot\pi=\pi^2$，相同。

**常見錯法。** 上下限寫 $0$ 到 $2\pi$，得到 $2\pi^2$。圓被描了兩次。遇到 $r=a\cos\theta$ 或 $r=a\sin\theta$，先想到「轉 $\pi$ 就畫完」。
:::

:::warn 10.5 最常見的錯
- 面積漏掉 $\frac12$，或把 $(r_{\text{外}}-r_{\text{內}})^2$ 當成平方差。
- 沒有畫圖，整條曲線一律從 $0$ 積到 $2\pi$。
- 只靠聯立找交點，漏掉極點和 $r$ 取負的交點。
- 弧長開根號時忘了絕對值。
:::

:::quiz 10.5 一瓣的上下限
$r=4\sin2\theta$ 在第一象限那一瓣的面積是哪一個積分？
- [ ] $\frac12\int_0^{2\pi}16\sin^22\theta\,d\theta$ :: 這是四瓣的總面積。
- [ ] $\frac12\int_0^{\pi/4}16\sin^22\theta\,d\theta$ :: 只掃了半瓣。$\theta=\frac\pi4$ 是花瓣的尖端。
- [x] $\frac12\int_0^{\pi/2}16\sin^22\theta\,d\theta$ :: 對。$\sin2\theta=0$ 的相鄰兩個解是 $0$ 和 $\frac\pi2$。
- [ ] $\int_0^{\pi/2}4\sin2\theta\,d\theta$ :: 沒有平方，也沒有 $\frac12$。這不是面積。
:::

:::quiz 10.5 兩曲線之間
$r=2\sin\theta$ 之內、$r=1$ 之外的面積是哪一個？
- [x] $\frac12\int_{\pi/6}^{5\pi/6}(4\sin^2\theta-1)\,d\theta$ :: 對。$2\sin\theta=1$ 得 $\frac\pi6,\frac{5\pi}6$，中間 $2\sin\theta\gt1$，外平方減內平方。
- [ ] $\frac12\int_{\pi/6}^{5\pi/6}(2\sin\theta-1)^2\,d\theta$ :: 要先平方再相減。
- [ ] $\frac12\int_0^\pi(4\sin^2\theta-1)\,d\theta$ :: $0\lt\theta\lt\frac\pi6$ 時圓 $r=1$ 在外面，被積函數是負的，會扣掉不該扣的。
- [ ] $\frac12\int_{\pi/6}^{5\pi/6}(1-4\sin^2\theta)\,d\theta$ :: 內外顛倒，得到負的面積。
:::

:::quiz 10.5 交點
$r=\sin\theta$ 和 $r=\cos\theta$ 的圖形有幾個交點？
- [ ] $1$ 個，$\left(\frac{\sqrt2}2,\frac\pi4\right)$ :: 聯立只找到這一個。再檢查極點。
- [x] $2$ 個 :: 對。除了 $\theta=\frac\pi4$ 的點，兩個圓都通過極點：一個在 $\theta=0$，一個在 $\theta=\frac\pi2$。
- [ ] $3$ 個 :: 聯立得到的 $\theta=\frac{5\pi}4$ 的 $r=-\frac{\sqrt2}2$，和 $\theta=\frac\pi4$ 是同一點。
- [ ] $0$ 個 :: $\tan\theta=1$ 有解。
:::

:::quiz 10.5 弧長
$r=6\cos\theta$ 的圓周長，用弧長公式應該怎麼寫？
- [ ] $\int_0^{2\pi}6\,d\theta=12\pi$ :: 圓走了兩圈。直徑 $6$ 的圓，周長是 $6\pi$。
- [ ] $\int_0^\pi6\cos\theta\,d\theta=0$ :: 漏掉 $f'$，而且長度不可能是 $0$。
- [ ] $\int_0^\pi36\,d\theta=36\pi$ :: 忘了開根號。
- [x] $\int_0^\pi6\,d\theta=6\pi$ :: 對。$\sqrt{36\cos^2\theta+36\sin^2\theta}=6$，$\theta$ 轉 $\pi$ 就走完一圈。
:::

:::quiz 10.5 旋轉
曲線 $r=f(\theta)$ 繞極軸旋轉，公式裡「到軸的距離」是哪一個？
- [ ] $f(\theta)$ :: 這是到極點的距離，不是到極軸的距離。
- [ ] $f(\theta)\cos\theta$ :: 這是 $x$，到 $y$ 軸的距離，用在繞 $\theta=\frac\pi2$。
- [ ] $\theta$ :: 這是角度，不是長度。
- [x] $f(\theta)\sin\theta$ :: 對。極軸就是 $x$ 軸，點到它的距離是 $y=r\sin\theta$（要 $\ge0$）。
:::

## 考古題練習 {#exams}

下面選自公開考卷，涵蓋這四節出現過的題型：消去參數、斜率與二階導數、弧長、旋轉曲面、換座標、極座標面積。

### 消去參數

:::exam c2-2026-mid-4a 平方之後要補範圍

$t$ 在根號裡，所以 $t\ge0$。

== 步驟
- $t\ge0\Rightarrow x=t+2\ge2,\quad y=2\sqrt t-1\ge-1$ :: 先記下兩個變數的範圍，等一下平方會遺失資訊。
- $t=x-2$ :: 從 $x=t+2$ 解出 $t$。
- $y=2\sqrt{x-2}-1$ :: 代入 $y$。到這裡已經是正確答案，定義域自動是 $x\ge2$。
- $y+1=2\sqrt{x-2}\Rightarrow(y+1)^2=4(x-2)$ :: 移項再平方，可以看出是拋物線。
- $(y+1)^2=4(x-2),\quad y\ge-1$ :: 平方會多出 $y+1=-2\sqrt{x-2}$ 的下半支，要用 $y\ge-1$ 排除。

答案是頂點 $(2,-1)$、開口向右的拋物線的**上半支**，$t$ 增加時往右上走。

== 驗算與錯法
**代點驗算。** $t=4$：$x=6$、$y=3$。$(3+1)^2=16=4(6-2)$，而且 $3\ge-1$，正確。

**常見錯法。** 只寫 $(y+1)^2=4(x-2)$、$x\ge2$。$(6,-5)$ 滿足這兩個條件，因為 $(-4)^2=16$。但 $2\sqrt t-1=-5$ 無解，這一點不在曲線上。$x\ge2$ 沒有排除掉任何東西，拋物線本來就在 $x\ge2$。
:::

:::exam c2-2025-mid-8 畫圖並標方向

<figure data-fig="m8" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 290 349" role="img" aria-label="從 (1, −3) 出發往右上（實線）" style="width:100%;max-width:330px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 166.0H268.0M98.3 327.0V22.0" stroke="#77716a" fill="none"/><path d="M39.0 49.1L40.7 57.2L42.4 65.1L44.1 72.9L45.8 80.6L47.4 88.1L49.1 95.5L50.8 102.7L52.5 109.8L54.2 116.8L55.9 123.7L57.6 130.4L59.3 137.0L61.0 143.4L62.7 149.7L64.4 155.9L66.1 161.9L67.8 167.8L69.5 173.6L71.2 179.2L72.9 184.7L74.6 190.0L76.3 195.2L78.0 200.3L79.7 205.3L81.4 210.1L83.1 214.8L84.8 219.3L86.5 223.7L88.2 228.0L89.9 232.1L91.6 236.1L93.3 240.0L95.0 243.7L96.6 247.3L98.3 250.8L100.0 254.1L101.7 257.3L103.4 260.3L105.1 263.2L106.8 266.0L108.5 268.6L110.2 271.2L111.9 273.5L113.6 275.8L115.3 277.9L117.0 279.8L118.7 281.7L120.4 283.4L122.1 284.9L123.8 286.3L125.5 287.6L127.2 288.8L128.9 289.8L130.6 290.7L132.3 291.4L134.0 292.0L135.7 292.5L137.4 292.8L139.1 293.0L140.8 293.1" stroke="#8d877c" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M140.8 293.1L142.5 293.0L144.2 292.8L146.0 292.5L147.7 292.0L149.4 291.3L151.2 290.6L152.9 289.7L154.6 288.6L156.3 287.4L158.1 286.0L159.8 284.6L161.5 282.9L163.3 281.2L165.0 279.3L166.7 277.2L168.5 275.0L170.2 272.7L171.9 270.2L173.7 267.6L175.4 264.9L177.1 262.0L178.9 258.9L180.6 255.7L182.3 252.4L184.1 249.0L185.8 245.4L187.5 241.6L189.3 237.7L191.0 233.7L192.7 229.5L194.4 225.2L196.2 220.8L197.9 216.2L199.6 211.5L201.4 206.6L203.1 201.6L204.8 196.4L206.6 191.1L208.3 185.7L210.0 180.1L211.8 174.4L213.5 168.5L215.2 162.5L217.0 156.4L218.7 150.1L220.4 143.7L222.2 137.1L223.9 130.4L225.6 123.5L227.4 116.5L229.1 109.4L230.8 102.1L232.5 94.7L234.3 87.2L236.0 79.5L237.7 71.6L239.5 63.6L241.2 55.5L242.9 47.2L244.7 38.8" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M182.6 252.2L171.2 262.1L180.1 267.1Z" fill="#2c3e7a"/><path d="M218.8 149.9L210.1 162.1L219.9 164.9Z" fill="#2c3e7a"/><circle cx="140.8" cy="293.1" r="4.6" fill="#c0392b"/><circle cx="183.2" cy="250.8" r="4.6" fill="#c0392b"/><circle cx="225.6" cy="123.7" r="4.6" fill="#c0392b"/><text x="141" y="182" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1</text><text x="226" y="182" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">3</text><text x="278" y="160" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="105" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="141" y="311" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">t = 0</text><text x="191" y="257" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = 1</text><text x="234" y="130" font-size="13" font-weight="600" fill="#c0392b" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">t = 4</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">從 (1, −3) 出發往右上（實線）</div></div></div></figure>

== 步驟
- $t=0,1,4,9$：$(1,-3),\ (2,-2),\ (3,1),\ (4,6)$ :: 挑完全平方數，$\sqrt t$ 才好算。
- 依序連起來，箭頭由 $(1,-3)$ 指向右上 :: $t$ 增加時，$x$ 和 $y$ 都增加。
- $\sqrt t=x-1$，而 $\sqrt t\ge0\Rightarrow x\ge1$ :: 平方之前先記範圍。
- $t=(x-1)^2$ :: 兩邊平方。
- $y=(x-1)^2-3,\quad x\ge1$ :: 代入 $y=t-3$。拋物線的右半邊，從頂點 $(1,-3)$ 開始。

== 驗算與錯法
**代點驗算。** $(4,6)$：$(4-1)^2-3=6$，正確。

**常見錯法。** 畫出整條拋物線，或忘記標箭頭。題目明確要求 orientation，箭頭要畫在圖上。
:::

### 斜率與凹向

:::exam c2-2026-q1-7a 擺線的水平切線

== 步驟
**(i) 斜率**

- $\frac{dx}{d\theta}=1-\cos\theta,\quad\frac{dy}{d\theta}=\sin\theta$ :: 分別對 $\theta$ 微分。
- $\frac{dy}{dx}=\frac{\sin\theta}{1-\cos\theta}$ :: 定理 10.7。

**(ii) 水平切線**

- $\sin\theta=0,\ 0\lt\theta\lt2\pi\Rightarrow\theta=\pi$ :: 水平切線要分子是 $0$。開區間不含 $0$ 和 $2\pi$。
- $\theta=\pi$：$1-\cos\pi=2\ne0$ :: 確認分母不是 $0$，是真的水平切線。
- 切點 $(\pi-0,\ 1+1)=(\pi,2)$ :: 切線是 $y=2$。

== 驗算與錯法
**幾何驗算。** $a=1$ 的擺線最高點就是 $(\pi,2)$，高度等於滾動圓的直徑，切線應該是水平的。

**常見錯法。** 把 $\theta=0,2\pi$ 也列進來。題目的區間不包含它們，而且那裡分母也是 $0$，是尖點。
:::

:::exam c2-2025-mid-10 一階和二階導數

== 步驟
- $\frac{dx}{d\theta}=-\sin\theta,\quad\frac{dy}{d\theta}=4\cos\theta$ :: 常數 $3$ 和 $2$ 微分後消失。
- $\frac{dy}{dx}=\frac{4\cos\theta}{-\sin\theta}=-4\cot\theta$ :: 定理 10.7。
- $\frac d{d\theta}(-4\cot\theta)=4\csc^2\theta$ :: $\cot\theta$ 的導數是 $-\csc^2\theta$。
- $\frac{d^2y}{dx^2}=\frac{4\csc^2\theta}{-\sin\theta}=-4\csc^3\theta$ :: 再除以 $\frac{dx}{d\theta}$，$\frac1{\sin\theta}=\csc\theta$。
- $\theta=\frac\pi6$：$\frac{dy}{dx}=-4\cot\frac\pi6=-4\sqrt3$ :: 斜率，約 $-6.93$。
- $\theta=\frac\pi6$：$\frac{d^2y}{dx^2}=-4\cdot2^3=-32\lt0$ :: $\csc\frac\pi6=2$。凹向下。

== 驗算與錯法
**換成直角座標驗算。** 曲線是橢圓 $(x-3)^2+\frac{(y-2)^2}{16}=1$。令 $u=x-3$，上半是 $y=2+4\sqrt{1-u^2}$，$y'=\frac{-4u}{\sqrt{1-u^2}}$，$y''=\frac{-4}{(1-u^2)^{3/2}}$。代 $u=\cos\frac\pi6=\frac{\sqrt3}2$：$y'=-4\sqrt3$，$y''=-32$，相同。橢圓的上半本來就凹向下。

**常見錯法。** 二階導數寫成 $4\csc^2\theta$，忘了再除以 $-\sin\theta$。符號會變成正的，凹向整個判斷錯。
:::

### 參數曲線的弧長與旋轉曲面

:::exam c2-2026-q1-7b 指數螺線的長度

== 步驟
- $\frac{dx}{dt}=e^t\cos t-e^t\sin t=e^t(\cos t-\sin t)$ :: 乘法法則。
- $\frac{dy}{dt}=e^t\sin t+e^t\cos t=e^t(\sin t+\cos t)$ :: 乘法法則。
- 平方和 $=e^{2t}\left[(\cos t-\sin t)^2+(\sin t+\cos t)^2\right]$ :: 提出 $e^{2t}$。
- $=e^{2t}(1-2\sin t\cos t+1+2\sin t\cos t)=2e^{2t}$ :: 交叉項抵消。
- $s=\int_0^\pi\sqrt{2e^{2t}}\,dt=\sqrt2\int_0^\pi e^t\,dt$ :: $e^t\gt0$，開根號不用絕對值。
- $=\sqrt2(e^\pi-1)$ :: 約 $31.3$。

== 驗算與錯法
**用極座標驗算。** $x=e^t\cos t$、$y=e^t\sin t$ 就是 $r=e^\theta$。定理 10.14：$\sqrt{r^2+r'^2}=\sqrt{2e^{2\theta}}=\sqrt2e^\theta$，積分相同。

**下界。** 起點 $(1,0)$，終點 $(-e^\pi,0)$，直線距離約 $24.1$。弧長 $31.3$ 比它大，合理。

**常見錯法。** 寫成 $\int\sqrt2e^{2t}\,dt$。$\sqrt{e^{2t}}=e^t$，指數要減半。
:::

:::exam c2-2025-q1-6 提出 $2t$ 再代換

== 步驟
- $\frac{dx}{dt}=2t,\quad\frac{dy}{dt}=12t^2$ :: 冪次法則。
- $\sqrt{(2t)^2+(12t^2)^2}=\sqrt{4t^2+144t^4}$ :: 代入定理 10.8。
- $=\sqrt{4t^2(1+36t^2)}=2t\sqrt{1+36t^2}$ :: 提出 $4t^2$。$0\le t\le1$，所以 $\sqrt{t^2}=t$。
- $u=1+36t^2,\ du=72t\,dt$ :: 外面的 $t$ 剛好可以代換。$t=0\to u=1$，$t=1\to u=37$。
- $s=\int_0^12t\sqrt{1+36t^2}\,dt=\frac1{36}\int_1^{37}\sqrt u\,du$ :: $2t\,dt=\frac{du}{36}$。
- $=\frac1{36}\cdot\frac23\left[u^{3/2}\right]_1^{37}=\frac1{54}\left(37^{3/2}-1\right)$ :: 約 $4.149$。

== 驗算與錯法
**下界。** 從 $(1,3)$ 到 $(2,7)$ 的直線距離是 $\sqrt{1+16}\approx4.123$。弧長 $4.149$ 稍微大一點，合理。

**常見錯法。** 把 $\sqrt{4t^2+144t^4}$ 拆成 $2t+12t^2$，積分得 $1+4=5$。平方根不能逐項拆開。
:::

:::exam c2-2026-mid-4b 繞 $y$ 軸的旋轉曲面

== 步驟
- $\frac{dx}{dt}=t^2,\quad\frac{dy}{dt}=2$ :: 分別微分。
- $ds=\sqrt{t^4+4}\,dt$ :: 弧長微分。
- 到 $y$ 軸的距離是 $x=\frac{t^3}3\ge0$ :: 繞 $y$ 軸，用 $x$。$0\le t\le1$ 時不是負的。
- $S=2\pi\int_0^1\frac{t^3}3\sqrt{t^4+4}\,dt$ :: 定理 10.9 第 2 式。
- $u=t^4+4,\ du=4t^3\,dt$ :: 根號裡微分後正好給 $t^3$。上下限變成 $4$ 和 $5$。
- $S=\frac{2\pi}3\cdot\frac14\int_4^5\sqrt u\,du=\frac\pi6\cdot\frac23\left[u^{3/2}\right]_4^5$ :: $t^3\,dt=\frac{du}4$。
- $=\frac\pi9\left(5\sqrt5-8\right)$ :: $5^{3/2}=5\sqrt5$，$4^{3/2}=8$。約 $1.11$。

== 驗算與錯法
**上下界。** $0\le t\le1$ 時 $2\le\sqrt{t^4+4}\le\sqrt5$，而 $2\pi\int_0^1\frac{t^3}3\,dt=\frac\pi6$。所以 $\frac\pi3\approx1.05\le S\le\frac{\sqrt5\,\pi}6\approx1.17$，$1.11$ 在範圍內。

**常見錯法。** 用 $y=2t+1$ 當距離。那是繞 $x$ 軸，而且積分 $\int(2t+1)\sqrt{t^4+4}\,dt$ 沒有好的代換。
:::

:::exam c2-2025-mid-9 直線繞 $x$ 軸，形成圓錐台

== 步驟
- $\frac{dx}{dt}=4,\quad\frac{dy}{dt}=3$ :: 兩個都是常數，曲線是直線段。
- $ds=\sqrt{16+9}\,dt=5\,dt$ :: 弧長微分。
- 到 $x$ 軸的距離 $y=3t+1\gt0$ :: 繞 $x$ 軸，用 $y$。
- $S=2\pi\int_0^2(3t+1)\cdot5\,dt=10\pi\left[\frac{3t^2}2+t\right]_0^2$ :: 定理 10.9 第 1 式。
- $=10\pi(6+2)=80\pi$ :: 代入上下限。

== 驗算與錯法
**幾何驗算。** 圓錐台的側面積是 $\pi(r_1+r_2)\ell$。$t=0$ 時半徑 $1$，$t=2$ 時半徑 $7$，斜高 $\ell=5\cdot2=10$，得 $\pi\cdot8\cdot10=80\pi$，相同。

**常見錯法。** 把兩端的圓面也加進去。題目問的是曲線旋轉出來的曲面，不含底面。
:::

### 換座標與極座標斜率

:::exam c2-2026-q1-8a 雙紐線換成直角座標

== 步驟
- $r^2=\cos2\theta=\cos^2\theta-\sin^2\theta$ :: 倍角公式，把 $2\theta$ 換成 $\theta$。
- $r^2\cdot r^2=r^2\cos^2\theta-r^2\sin^2\theta$ :: 兩邊同乘 $r^2$，湊出 $r\cos\theta$ 和 $r\sin\theta$。
- $(x^2+y^2)^2=x^2-y^2$ :: 代入 $r^2=x^2+y^2$、$x=r\cos\theta$、$y=r\sin\theta$。

乘 $r^2$ 可能多出 $r=0$ 這一點。原方程式在 $\theta=\frac\pi4$ 時就有 $r=0$，極點本來就在圖形上，所以沒有多出東西。

== 驗算與錯法
**代點驗算。** $\theta=0$：$r=\pm1$，點 $(\pm1,0)$，$(1)^2=1-0$ 正確。$\theta=\frac\pi6$：$r^2=\frac12$，$x^2=\frac12\cdot\frac34=\frac38$，$y^2=\frac12\cdot\frac14=\frac18$。左邊 $\frac14$，右邊 $\frac38-\frac18=\frac14$，正確。

**常見錯法。** 直接寫 $x^2+y^2=\cos2\theta$，或把 $\cos2\theta$ 當成 $2x$。答案裡不能留下 $\theta$，而且 $\cos2\theta\ne2\cos\theta$。
:::

:::exam c2-2026-mid-5a 不在原點的圓

<figure data-fig="q5a" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 270 264" role="img" aria-label="通過極點的圓" style="width:100%;max-width:310px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M22.0 189.9H248.0M74.2 242.0V22.0" stroke="#77716a" fill="none"/><path d="M214.1 132.0L213.9 127.7L213.6 123.4L213.0 119.2L212.3 115.0L211.3 110.8L210.0 106.7L208.6 102.7L207.0 98.7L205.1 94.8L203.1 91.1L200.8 87.4L198.4 83.9L195.8 80.5L193.0 77.2L190.1 74.1L186.9 71.2L183.7 68.4L180.3 65.8L176.7 63.3L173.1 61.1L169.3 59.0L165.4 57.2L161.5 55.6L157.4 54.1L153.3 52.9L149.1 51.9L144.9 51.1L140.7 50.6L136.4 50.2L132.1 50.1L127.8 50.2L123.5 50.6L119.3 51.1L115.1 51.9L110.9 52.9L106.8 54.1L102.7 55.6L98.8 57.2L94.9 59.0L91.1 61.1L87.5 63.3L83.9 65.8L80.5 68.4L77.3 71.2L74.2 74.1L71.2 77.2L68.4 80.5L65.8 83.9L63.4 87.4L61.1 91.1L59.1 94.8L57.2 98.7L55.6 102.7L54.2 106.7L52.9 110.8L51.9 115.0L51.2 119.2L50.6 123.4L50.3 127.7L50.2 132.0L50.3 136.3L50.6 140.6L51.2 144.8L51.9 149.0L52.9 153.2L54.2 157.3L55.6 161.3L57.2 165.3L59.1 169.2L61.1 172.9L63.4 176.6L65.8 180.1L68.4 183.5L71.2 186.8L74.2 189.9L77.3 192.8L80.5 195.6L83.9 198.2L87.5 200.7L91.1 202.9L94.9 205.0L98.8 206.8L102.7 208.4L106.8 209.9L110.9 211.1L115.1 212.1L119.3 212.9L123.5 213.4L127.8 213.8L132.1 213.9L136.4 213.8L140.7 213.4L144.9 212.9L149.1 212.1L153.3 211.1L157.4 209.9L161.5 208.4L165.4 206.8L169.3 205.0L173.1 202.9L176.7 200.7L180.3 198.2L183.7 195.6L186.9 192.8L190.1 189.9L193.0 186.8L195.8 183.5L198.4 180.1L200.8 176.6L203.1 172.9L205.1 169.2L207.0 165.3L208.6 161.3L210.0 157.3L211.3 153.2L212.3 149.0L213.0 144.8L213.6 140.6L213.9 136.3L214.1 132.0" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><circle cx="132.1" cy="132.0" r="4.6" fill="#c0392b"/><circle cx="74.2" cy="189.9" r="4.6" fill="#a86b07"/><circle cx="190.1" cy="189.9" r="4.6" fill="#a86b07"/><circle cx="74.2" cy="74.1" r="4.6" fill="#a86b07"/><text x="190" y="206" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="68" y="78" font-size="12" font-weight="600" fill="#6d685d" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="258" y="184" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="81" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="132" y="123" font-size="13" font-weight="600" fill="#c0392b" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">圓心 (1, 1)</text><text x="82" y="184" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">極點</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">通過極點的圓</div></div></div></figure>

== 步驟
- $r^2=2r\cos\theta+2r\sin\theta$ :: 兩邊同乘 $r$，湊出 $r\cos\theta$ 和 $r\sin\theta$。
- $x^2+y^2=2x+2y$ :: 代入換算公式。
- $(x^2-2x+1)+(y^2-2y+1)=2$ :: 移項，兩邊各加 $1+1$ 配方。
- $(x-1)^2+(y-1)^2=2$ :: 圓心 $(1,1)$、半徑 $\sqrt2$。

乘 $r$ 會加入 $r=0$，但 $\theta=\frac{3\pi}4$ 時原式就給出 $r=0$，所以沒有多出點。

== 驗算與錯法
**代點驗算。** $\theta=0$：$r=2$，點 $(2,0)$，$1+1=2$ 正確。$\theta=\frac\pi4$：$r=2\sqrt2$，點 $(2,2)$，$1+1=2$ 正確。

**常見錯法。** 半徑寫成 $2$。標準式右邊是半徑的平方。
:::

:::exam c2-2026-mid-5b 極座標曲線的斜率

== 步驟
- $x=(2+\cos\theta)\cos\theta=2\cos\theta+\cos^2\theta$ :: $x=r\cos\theta$。
- $y=(2+\cos\theta)\sin\theta=2\sin\theta+\sin\theta\cos\theta$ :: $y=r\sin\theta$。
- $\frac{dx}{d\theta}=-2\sin\theta-2\cos\theta\sin\theta=-2\sin\theta(1+\cos\theta)$ :: 連鎖律，再提公因式。
- $\frac{dy}{d\theta}=2\cos\theta+\cos^2\theta-\sin^2\theta=2\cos\theta+\cos2\theta$ :: 乘法法則，再用倍角公式。
- $\theta=\frac\pi3$：$\frac{dx}{d\theta}=-2\cdot\frac{\sqrt3}2\cdot\frac32=-\frac{3\sqrt3}2$ :: 代入數值。
- $\theta=\frac\pi3$：$\frac{dy}{d\theta}=1-\frac12=\frac12$ :: $\cos\frac{2\pi}3=-\frac12$。
- $\frac{dy}{dx}=\frac{1/2}{-3\sqrt3/2}=-\frac1{3\sqrt3}=-\frac{\sqrt3}9$ :: 相除並有理化。約 $-0.192$。

== 驗算與錯法
**直接用定理 10.11。** $f=\frac52$、$f'=-\sin\frac\pi3=-\frac{\sqrt3}2$。分子 $\frac52\cdot\frac12-\frac{\sqrt3}2\cdot\frac{\sqrt3}2=\frac12$，分母 $-\frac52\cdot\frac{\sqrt3}2-\frac{\sqrt3}2\cdot\frac12=-\frac{3\sqrt3}2$，相同。

**常見錯法。** 直接對 $r$ 微分，回答 $\frac{dr}{d\theta}=-\frac{\sqrt3}2$。那是半徑的變化率，不是切線斜率。
:::

### 極座標的面積

:::exam c2-2026-q1-8c 圓內、圓外

<figure data-fig="q8c" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 350 265" role="img" aria-label="圓 4 cos θ 之內、圓 r = 2 之外" style="width:100%;max-width:390px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M170.8 210.4L172.5 211.3L174.2 212.3L176.0 213.1L177.8 214.0L179.6 214.8L181.4 215.6L183.3 216.3L185.1 217.0L187.0 217.6L188.9 218.2L190.8 218.7L192.7 219.2L194.6 219.7L196.5 220.1L198.5 220.5L200.4 220.8L202.4 221.1L204.4 221.3L206.3 221.5L208.3 221.6L210.3 221.7L212.3 221.7L214.2 221.7L216.2 221.7L218.2 221.6L220.2 221.5L222.1 221.3L224.1 221.1L226.1 220.8L228.0 220.5L230.0 220.1L231.9 219.7L233.8 219.2L235.7 218.7L237.6 218.2L239.5 217.6L241.4 217.0L243.2 216.3L245.1 215.6L246.9 214.8L248.7 214.0L250.5 213.1L252.3 212.3L254.0 211.3L255.7 210.4L257.5 209.4L259.1 208.3L260.8 207.2L262.4 206.1L264.0 204.9L265.6 203.7L267.1 202.5L268.6 201.2L270.1 199.9L271.6 198.6L273.0 197.2L274.4 195.8L275.8 194.4L277.1 192.9L278.4 191.4L279.6 189.9L280.8 188.3L282.0 186.7L283.2 185.1L284.3 183.5L285.3 181.8L286.4 180.1L287.4 178.4L288.3 176.7L289.2 174.9L290.1 173.1L290.9 171.3L291.7 169.5L292.4 167.7L293.1 165.8L293.8 164.0L294.4 162.1L295.0 160.2L295.5 158.3L296.0 156.4L296.4 154.4L296.8 152.5L297.1 150.5L297.4 148.6L297.7 146.6L297.9 144.7L298.0 142.7L298.2 140.7L298.2 138.7L298.2 136.8L298.2 134.8L298.2 132.8L298.0 130.8L297.9 128.8L297.7 126.9L297.4 124.9L297.1 123.0L296.8 121.0L296.4 119.1L296.0 117.1L295.5 115.2L295.0 113.3L294.4 111.4L293.8 109.5L293.1 107.7L292.4 105.8L291.7 104.0L290.9 102.2L290.1 100.4L289.2 98.6L288.3 96.8L287.4 95.1L286.4 93.4L285.3 91.7L284.3 90.0L283.2 88.4L282.0 86.8L280.8 85.2L279.6 83.6L278.4 82.1L277.1 80.6L275.8 79.1L274.4 77.7L273.0 76.3L271.6 74.9L270.1 73.6L268.6 72.3L267.1 71.0L265.6 69.8L264.0 68.6L262.4 67.4L260.8 66.3L259.1 65.2L257.5 64.1L255.7 63.1L254.0 62.2L252.3 61.2L250.5 60.4L248.7 59.5L246.9 58.7L245.1 57.9L243.2 57.2L241.4 56.5L239.5 55.9L237.6 55.3L235.7 54.8L233.8 54.3L231.9 53.8L230.0 53.4L228.0 53.0L226.1 52.7L224.1 52.4L222.1 52.2L220.2 52.0L218.2 51.9L216.2 51.8L214.2 51.8L212.3 51.8L210.3 51.8L208.3 51.9L206.3 52.0L204.4 52.2L202.4 52.4L200.4 52.7L198.5 53.0L196.5 53.4L194.6 53.8L192.7 54.3L190.8 54.8L188.9 55.3L187.0 55.9L185.1 56.5L183.3 57.2L181.4 57.9L179.6 58.7L177.8 59.5L176.0 60.4L174.2 61.2L172.5 62.2L170.8 63.1L170.8 63.1L171.6 63.6L172.5 64.1L173.3 64.7L174.1 65.2L175.0 65.7L175.8 66.3L176.6 66.8L177.4 67.4L178.2 68.0L179.0 68.6L179.8 69.2L180.6 69.8L181.4 70.4L182.1 71.0L182.9 71.6L183.6 72.3L184.4 72.9L185.1 73.6L185.9 74.2L186.6 74.9L187.3 75.6L188.0 76.3L188.7 77.0L189.4 77.7L190.1 78.4L190.8 79.1L191.4 79.9L192.1 80.6L192.7 81.4L193.4 82.1L194.0 82.9L194.6 83.6L195.2 84.4L195.8 85.2L196.4 86.0L197.0 86.8L197.6 87.6L198.2 88.4L198.7 89.2L199.3 90.0L199.8 90.9L200.3 91.7L200.9 92.5L201.4 93.4L201.9 94.2L202.4 95.1L202.8 96.0L203.3 96.8L203.8 97.7L204.2 98.6L204.6 99.5L205.1 100.4L205.5 101.3L205.9 102.2L206.3 103.1L206.7 104.0L207.1 104.9L207.4 105.8L207.8 106.8L208.1 107.7L208.5 108.6L208.8 109.5L209.1 110.5L209.4 111.4L209.7 112.4L210.0 113.3L210.2 114.3L210.5 115.2L210.7 116.2L211.0 117.1L211.2 118.1L211.4 119.1L211.6 120.0L211.8 121.0L212.0 122.0L212.1 123.0L212.3 123.9L212.4 124.9L212.6 125.9L212.7 126.9L212.8 127.9L212.9 128.8L213.0 129.8L213.0 130.8L213.1 131.8L213.2 132.8L213.2 133.8L213.2 134.8L213.2 135.8L213.2 136.8L213.2 137.7L213.2 138.7L213.2 139.7L213.2 140.7L213.1 141.7L213.0 142.7L213.0 143.7L212.9 144.7L212.8 145.6L212.7 146.6L212.6 147.6L212.4 148.6L212.3 149.6L212.1 150.5L212.0 151.5L211.8 152.5L211.6 153.5L211.4 154.4L211.2 155.4L211.0 156.4L210.7 157.3L210.5 158.3L210.2 159.2L210.0 160.2L209.7 161.1L209.4 162.1L209.1 163.0L208.8 164.0L208.5 164.9L208.1 165.8L207.8 166.7L207.4 167.7L207.1 168.6L206.7 169.5L206.3 170.4L205.9 171.3L205.5 172.2L205.1 173.1L204.6 174.0L204.2 174.9L203.8 175.8L203.3 176.7L202.8 177.5L202.4 178.4L201.9 179.2L201.4 180.1L200.9 181.0L200.3 181.8L199.8 182.6L199.3 183.5L198.7 184.3L198.2 185.1L197.6 185.9L197.0 186.7L196.4 187.5L195.8 188.3L195.2 189.1L194.6 189.9L194.0 190.6L193.4 191.4L192.7 192.1L192.1 192.9L191.4 193.6L190.8 194.4L190.1 195.1L189.4 195.8L188.7 196.5L188.0 197.2L187.3 197.9L186.6 198.6L185.9 199.3L185.1 199.9L184.4 200.6L183.6 201.2L182.9 201.9L182.1 202.5L181.4 203.1L180.6 203.7L179.8 204.3L179.0 204.9L178.2 205.5L177.4 206.1L176.6 206.7L175.8 207.2L175.0 207.8L174.1 208.3L173.3 208.8L172.5 209.4L171.6 209.9L170.8 210.4Z" fill="#dfe7f5"/><path d="M22.0 136.8H328.0M128.2 243.0V22.0" stroke="#77716a" fill="none"/><path d="M213.2 136.8L213.0 130.8L212.4 124.9L211.4 119.1L210.0 113.3L208.1 107.7L205.9 102.2L203.3 96.8L200.3 91.7L197.0 86.8L193.4 82.1L189.4 77.7L185.1 73.6L180.6 69.8L175.8 66.3L170.8 63.1L165.5 60.4L160.1 57.9L154.5 55.9L148.8 54.3L143.0 53.0L137.1 52.2L131.2 51.8L125.3 51.8L119.4 52.2L113.5 53.0L107.7 54.3L102.0 55.9L96.4 57.9L91.0 60.4L85.8 63.1L80.7 66.3L75.9 69.8L71.4 73.6L67.1 77.7L63.1 82.1L59.5 86.8L56.2 91.7L53.2 96.8L50.6 102.2L48.4 107.7L46.5 113.3L45.1 119.1L44.1 124.9L43.5 130.8L43.2 136.8L43.5 142.7L44.1 148.6L45.1 154.4L46.5 160.2L48.4 165.8L50.6 171.3L53.2 176.7L56.2 181.8L59.5 186.7L63.1 191.4L67.1 195.8L71.4 199.9L75.9 203.7L80.7 207.2L85.7 210.4L91.0 213.1L96.4 215.6L102.0 217.6L107.7 219.2L113.5 220.5L119.4 221.3L125.3 221.7L131.2 221.7L137.1 221.3L143.0 220.5L148.8 219.2L154.5 217.6L160.1 215.6L165.5 213.1L170.8 210.4L175.8 207.2L180.6 203.7L185.1 199.9L189.4 195.8L193.4 191.4L197.0 186.7L200.3 181.8L203.3 176.7L205.9 171.3L208.1 165.8L210.0 160.2L211.4 154.4L212.4 148.6L213.0 142.7L213.2 136.8" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M298.2 136.8L298.2 133.8L298.0 130.8L297.8 127.9L297.4 124.9L297.0 122.0L296.4 119.1L295.7 116.2L295.0 113.3L294.1 110.5L293.1 107.7L292.1 104.9L290.9 102.2L289.6 99.5L288.3 96.8L286.9 94.2L285.3 91.7L283.7 89.2L282.0 86.8L280.2 84.4L278.4 82.1L276.4 79.9L274.4 77.7L272.3 75.6L270.1 73.6L267.9 71.6L265.6 69.8L263.2 68.0L260.8 66.3L258.3 64.7L255.7 63.1L253.2 61.7L250.5 60.4L247.8 59.1L245.1 57.9L242.3 56.9L239.5 55.9L236.7 55.0L233.8 54.3L230.9 53.6L228.0 53.0L225.1 52.6L222.1 52.2L219.2 52.0L216.2 51.8L213.2 51.8L210.3 51.8L207.3 52.0L204.4 52.2L201.4 52.6L198.5 53.0L195.6 53.6L192.7 54.3L189.8 55.0L187.0 55.9L184.2 56.9L181.4 57.9L178.7 59.1L176.0 60.4L173.3 61.7L170.8 63.1L168.2 64.7L165.7 66.3L163.3 68.0L160.9 69.8L158.6 71.6L156.4 73.6L154.2 75.6L152.1 77.7L150.1 79.9L148.1 82.1L146.3 84.4L144.5 86.8L142.8 89.2L141.2 91.7L139.6 94.2L138.2 96.8L136.9 99.5L135.6 102.2L134.4 104.9L133.4 107.7L132.4 110.5L131.5 113.3L130.8 116.2L130.1 119.1L129.5 122.0L129.1 124.9L128.7 127.9L128.5 130.8L128.3 133.8L128.2 136.8L128.3 139.7L128.5 142.7L128.7 145.6L129.1 148.6L129.5 151.5L130.1 154.4L130.8 157.3L131.5 160.2L132.4 163.0L133.4 165.8L134.4 168.6L135.6 171.3L136.9 174.0L138.2 176.7L139.6 179.3L141.2 181.8L142.8 184.3L144.5 186.7L146.3 189.1L148.1 191.4L150.1 193.6L152.1 195.8L154.2 197.9L156.4 199.9L158.6 201.9L160.9 203.7L163.3 205.5L165.7 207.2L168.2 208.8L170.7 210.4L173.3 211.8L176.0 213.1L178.7 214.4L181.4 215.6L184.2 216.6L187.0 217.6L189.8 218.5L192.7 219.2L195.6 219.9L198.5 220.5L201.4 220.9L204.4 221.3L207.3 221.5L210.3 221.7L213.2 221.8L216.2 221.7L219.2 221.5L222.1 221.3L225.1 220.9L228.0 220.5L230.9 219.9L233.8 219.2L236.7 218.5L239.5 217.6L242.3 216.6L245.1 215.6L247.8 214.4L250.5 213.1L253.2 211.8L255.7 210.4L258.3 208.8L260.8 207.2L263.2 205.5L265.6 203.7L267.9 201.9L270.1 199.9L272.3 197.9L274.4 195.8L276.4 193.6L278.4 191.4L280.2 189.1L282.0 186.7L283.7 184.3L285.3 181.8L286.9 179.3L288.3 176.7L289.6 174.0L290.9 171.3L292.1 168.6L293.1 165.8L294.1 163.0L295.0 160.2L295.7 157.3L296.4 154.4L297.0 151.5L297.4 148.6L297.8 145.6L298.0 142.7L298.2 139.7L298.2 136.8" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M128.2 136.8L189.9 30.0" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M128.2 136.8L189.9 243.5" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><circle cx="170.8" cy="63.1" r="4.6" fill="#c0392b"/><circle cx="170.8" cy="210.4" r="4.6" fill="#c0392b"/><text x="213" y="153" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2</text><text x="298" y="153" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">4</text><text x="338" y="131" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="135" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="196" y="36" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/3</text><text x="196" y="245" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">θ = −π/3</text><text x="280" y="69" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">4 cos θ</text><text x="65" y="73" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">r = 2</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">圓 4 cos θ 之內、圓 r = 2 之外</div></div></div></figure>

== 步驟
- $4\cos\theta=2\Rightarrow\cos\theta=\frac12\Rightarrow\theta=\pm\frac\pi3$ :: 交點。
- $-\frac\pi3\le\theta\le\frac\pi3$ 時 $4\cos\theta\ge2$ :: 射線先碰到 $r=2$，後碰到 $r=4\cos\theta$。
- $A=\frac12\int_{-\pi/3}^{\pi/3}\left[(4\cos\theta)^2-2^2\right]d\theta$ :: 外平方減內平方。
- $=\int_0^{\pi/3}(16\cos^2\theta-4)\,d\theta$ :: 被積函數是偶函數，取一半乘 $2$，和 $\frac12$ 抵消。
- $=\int_0^{\pi/3}(4+8\cos2\theta)\,d\theta$ :: $16\cos^2\theta=8+8\cos2\theta$。
- $=\left[4\theta+4\sin2\theta\right]_0^{\pi/3}=\frac{4\pi}3+2\sqrt3$ :: $\sin\frac{2\pi}3=\frac{\sqrt3}2$。約 $7.65$。

== 驗算與錯法
**幾何驗算。** 兩個半徑 $2$、圓心距離 $2$ 的圓，重疊面積是 $\frac{8\pi}3-2\sqrt3$。$r=4\cos\theta$ 的面積 $4\pi$ 減掉它：$4\pi-\frac{8\pi}3+2\sqrt3=\frac{4\pi}3+2\sqrt3$，相同。

**常見錯法。** 寫成 $\frac12\int(4\cos\theta-2)^2\,d\theta$，得到 $4\pi-6\sqrt3\approx2.17$。圖上的月牙形超過圓的一半（$2\pi\approx6.28$），$2.17$ 太小。
:::

:::exam c2-2025-q1-7 兩條曲線繞的圈數不同

陰影是心臟線之內、圓之外。設 $a\gt0$。

<figure data-fig="q7" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 310 306" role="img" aria-label="心臟線之內、圓之外" style="width:100%;max-width:350px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M246.4 155.1L246.3 149.3L245.8 143.5L245.1 137.7L244.0 132.0L242.7 126.4L241.0 120.9L239.1 115.4L236.9 110.1L234.4 104.9L231.7 99.9L228.7 95.0L225.5 90.3L222.1 85.8L218.4 81.6L214.5 77.5L210.5 73.6L206.2 70.0L201.8 66.6L197.3 63.5L192.6 60.7L187.9 58.1L183.0 55.7L178.0 53.7L173.0 51.9L168.0 50.4L162.9 49.2L157.8 48.2L152.7 47.6L147.6 47.2L142.5 47.0L137.5 47.2L132.6 47.6L127.7 48.2L123.0 49.1L118.3 50.2L113.8 51.5L109.4 53.1L105.2 54.9L101.1 56.8L97.1 58.9L93.4 61.3L89.8 63.7L86.4 66.3L83.2 69.1L80.2 71.9L77.4 74.9L74.8 77.9L72.4 81.0L70.2 84.2L68.3 87.4L66.5 90.6L64.9 93.9L63.6 97.2L62.4 100.4L61.5 103.7L60.7 106.9L60.1 110.0L59.7 113.1L59.5 116.1L59.4 119.1L59.5 121.9L59.7 124.7L60.0 127.3L60.5 129.9L61.1 132.3L61.8 134.6L62.6 136.8L63.4 138.9L64.3 140.8L65.3 142.6L66.3 144.2L67.3 145.7L68.4 147.1L69.5 148.4L70.5 149.5L71.6 150.5L72.6 151.4L73.6 152.2L74.6 152.8L75.5 153.4L76.3 153.8L77.1 154.2L77.8 154.5L78.4 154.7L78.9 154.9L79.4 155.0L79.7 155.0L80.0 155.1L80.1 155.1L80.2 155.1L80.1 155.1L80.0 155.1L79.7 155.1L79.4 155.2L78.9 155.3L78.4 155.5L77.8 155.7L77.1 156.0L76.3 156.3L75.5 156.8L74.6 157.3L73.6 158.0L72.6 158.8L71.6 159.7L70.5 160.7L69.5 161.8L68.4 163.0L67.3 164.4L66.3 165.9L65.3 167.6L64.3 169.4L63.4 171.3L62.6 173.3L61.8 175.5L61.1 177.8L60.5 180.3L60.0 182.8L59.7 185.5L59.5 188.2L59.4 191.1L59.5 194.0L59.7 197.1L60.1 200.2L60.7 203.3L61.5 206.5L62.4 209.7L63.6 213.0L64.9 216.3L66.5 219.5L68.3 222.8L70.2 226.0L72.4 229.2L74.8 232.3L77.4 235.3L80.2 238.3L83.2 241.1L86.4 243.8L89.8 246.4L93.4 248.9L97.1 251.2L101.1 253.4L105.2 255.3L109.4 257.1L113.8 258.6L118.3 260.0L123.0 261.1L127.7 262.0L132.6 262.6L137.5 263.0L142.5 263.1L147.6 263.0L152.7 262.6L157.8 261.9L162.9 261.0L168.0 259.8L173.0 258.2L178.0 256.5L183.0 254.4L187.9 252.1L192.6 249.5L197.3 246.6L201.8 243.5L206.2 240.1L210.5 236.5L214.5 232.7L218.4 228.6L222.1 224.3L225.5 219.8L228.7 215.1L231.7 210.3L234.4 205.2L236.9 200.0L239.1 194.7L241.0 189.3L242.7 183.7L244.0 178.1L245.1 172.4L245.8 166.7L246.3 160.9L246.4 155.1Z" fill="#dfe7f5"/><path d="M163.3 155.1L163.3 153.6L163.2 152.2L163.1 150.7L162.9 149.3L162.7 147.9L162.4 146.4L162.1 145.0L161.7 143.6L161.3 142.2L160.8 140.9L160.3 139.5L159.7 138.2L159.1 136.8L158.4 135.6L157.7 134.3L157.0 133.0L156.2 131.8L155.4 130.6L154.5 129.5L153.6 128.3L152.6 127.3L151.6 126.2L150.6 125.2L149.6 124.2L148.5 123.2L147.3 122.3L146.2 121.4L145.0 120.6L143.8 119.8L142.5 119.1L141.3 118.4L140.0 117.7L138.7 117.1L137.3 116.5L136.0 116.0L134.6 115.5L133.2 115.1L131.8 114.7L130.4 114.4L129.0 114.1L127.5 113.9L126.1 113.7L124.6 113.6L123.2 113.5L121.8 113.5L120.3 113.5L118.9 113.6L117.4 113.7L116.0 113.9L114.5 114.1L113.1 114.4L111.7 114.7L110.3 115.1L108.9 115.5L107.5 116.0L106.2 116.5L104.8 117.1L103.5 117.7L102.2 118.4L101.0 119.1L99.7 119.8L98.5 120.6L97.3 121.4L96.2 122.3L95.0 123.2L93.9 124.2L92.9 125.2L91.9 126.2L90.9 127.3L89.9 128.3L89.0 129.5L88.1 130.6L87.3 131.8L86.5 133.0L85.8 134.3L85.1 135.6L84.4 136.8L83.8 138.2L83.2 139.5L82.7 140.9L82.2 142.2L81.8 143.6L81.4 145.0L81.1 146.4L80.8 147.9L80.6 149.3L80.4 150.7L80.3 152.2L80.2 153.6L80.2 155.1L80.2 156.5L80.3 158.0L80.4 159.4L80.6 160.9L80.8 162.3L81.1 163.7L81.4 165.1L81.8 166.5L82.2 167.9L82.7 169.3L83.2 170.7L83.8 172.0L84.4 173.3L85.1 174.6L85.8 175.9L86.5 177.1L87.3 178.3L88.1 179.5L89.0 180.7L89.9 181.8L90.9 182.9L91.9 184.0L92.9 185.0L93.9 186.0L95.0 186.9L96.2 187.9L97.3 188.7L98.5 189.6L99.7 190.3L101.0 191.1L102.2 191.8L103.5 192.5L104.8 193.1L106.2 193.6L107.5 194.2L108.9 194.6L110.3 195.1L111.7 195.4L113.1 195.8L114.5 196.0L116.0 196.3L117.4 196.4L118.9 196.6L120.3 196.6L121.7 196.7L123.2 196.6L124.6 196.6L126.1 196.4L127.5 196.3L129.0 196.0L130.4 195.8L131.8 195.4L133.2 195.1L134.6 194.6L136.0 194.2L137.3 193.6L138.7 193.1L140.0 192.5L141.3 191.8L142.5 191.1L143.8 190.3L145.0 189.6L146.2 188.7L147.3 187.9L148.5 186.9L149.6 186.0L150.6 185.0L151.6 184.0L152.6 182.9L153.6 181.8L154.5 180.7L155.4 179.5L156.2 178.3L157.0 177.1L157.7 175.9L158.4 174.6L159.1 173.3L159.7 172.0L160.3 170.7L160.8 169.3L161.3 167.9L161.7 166.5L162.1 165.1L162.4 163.7L162.7 162.3L162.9 160.9L163.1 159.4L163.2 158.0L163.3 156.5L163.3 155.1Z" fill="#fff"/><path d="M22.0 155.1H288.0M80.2 284.0V22.0" stroke="#77716a" fill="none"/><path d="M246.4 155.1L246.4 150.7L246.1 146.4L245.7 142.0L245.1 137.7L244.3 133.5L243.4 129.2L242.3 125.0L241.0 120.9L239.6 116.8L238.0 112.8L236.3 108.8L234.4 104.9L232.4 101.1L230.2 97.4L227.9 93.8L225.5 90.3L222.9 87.0L220.2 83.7L217.4 80.5L214.5 77.5L211.5 74.6L208.4 71.8L205.2 69.1L201.8 66.6L198.5 64.3L195.0 62.1L191.5 60.0L187.9 58.1L184.2 56.3L180.5 54.7L176.8 53.2L173.0 51.9L169.2 50.8L165.4 49.8L161.6 48.9L157.8 48.2L153.9 47.7L150.1 47.3L146.3 47.1L142.5 47.0L138.8 47.1L135.1 47.3L131.4 47.7L127.7 48.2L124.2 48.8L120.7 49.6L117.2 50.5L113.8 51.5L110.5 52.7L107.3 53.9L104.1 55.3L101.1 56.8L98.1 58.4L95.2 60.1L92.5 61.9L89.8 63.7L87.2 65.7L84.8 67.7L82.4 69.8L80.2 71.9L78.1 74.1L76.1 76.4L74.2 78.7L72.4 81.0L70.8 83.4L69.2 85.8L67.8 88.2L66.5 90.6L65.3 93.1L64.2 95.5L63.3 98.0L62.4 100.4L61.7 102.8L61.1 105.3L60.6 107.6L60.1 110.0L59.8 112.3L59.6 114.6L59.4 116.9L59.4 119.1L59.4 121.2L59.6 123.3L59.8 125.4L60.0 127.3L60.4 129.3L60.8 131.1L61.3 132.9L61.8 134.6L62.4 136.3L63.0 137.9L63.6 139.4L64.3 140.8L65.0 142.1L65.8 143.4L66.6 144.6L67.3 145.7L68.1 146.8L68.9 147.8L69.7 148.7L70.5 149.5L71.3 150.3L72.1 151.0L72.9 151.6L73.6 152.2L74.3 152.7L75.0 153.1L75.7 153.5L76.3 153.8L76.9 154.1L77.5 154.3L78.0 154.5L78.4 154.7L78.8 154.8L79.2 154.9L79.5 155.0L79.7 155.0L79.9 155.1L80.1 155.1L80.2 155.1L80.2 155.1L80.2 155.1L80.1 155.1L79.9 155.1L79.7 155.1L79.5 155.2L79.2 155.2L78.8 155.3L78.4 155.5L78.0 155.6L77.5 155.8L76.9 156.1L76.3 156.3L75.7 156.7L75.0 157.1L74.3 157.5L73.6 158.0L72.9 158.6L72.1 159.2L71.3 159.9L70.5 160.7L69.7 161.5L68.9 162.4L68.1 163.4L67.3 164.4L66.6 165.5L65.8 166.7L65.0 168.0L64.3 169.4L63.6 170.8L63.0 172.3L62.4 173.9L61.8 175.5L61.3 177.3L60.8 179.0L60.4 180.9L60.0 182.8L59.8 184.8L59.6 186.8L59.4 188.9L59.4 191.1L59.4 193.3L59.6 195.5L59.8 197.8L60.1 200.2L60.6 202.5L61.1 204.9L61.7 207.3L62.4 209.7L63.3 212.2L64.2 214.6L65.3 217.1L66.5 219.5L67.8 222.0L69.2 224.4L70.8 226.8L72.4 229.2L74.2 231.5L76.1 233.8L78.1 236.0L80.2 238.3L82.4 240.4L84.8 242.5L87.2 244.5L89.8 246.4L92.5 248.3L95.2 250.1L98.1 251.8L101.1 253.4L104.1 254.8L107.3 256.2L110.5 257.5L113.8 258.6L117.2 259.7L120.7 260.6L124.2 261.3L127.7 262.0L131.4 262.5L135.1 262.8L138.8 263.1L142.5 263.1L146.3 263.1L150.1 262.8L153.9 262.5L157.8 261.9L161.6 261.2L165.4 260.4L169.2 259.4L173.0 258.2L176.8 256.9L180.5 255.5L184.2 253.9L187.9 252.1L191.5 250.2L195.0 248.1L198.5 245.9L201.8 243.5L205.2 241.0L208.4 238.4L211.5 235.6L214.5 232.7L217.4 229.6L220.2 226.5L222.9 223.2L225.5 219.8L227.9 216.3L230.2 212.7L232.4 209.0L234.4 205.2L236.3 201.4L238.0 197.4L239.6 193.4L241.0 189.3L242.3 185.1L243.4 180.9L244.3 176.7L245.1 172.4L245.7 168.1L246.1 163.8L246.4 159.4L246.4 155.1" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M163.3 155.1L163.3 153.6L163.2 152.2L163.1 150.7L162.9 149.3L162.7 147.9L162.4 146.4L162.1 145.0L161.7 143.6L161.3 142.2L160.8 140.9L160.3 139.5L159.7 138.2L159.1 136.8L158.4 135.6L157.7 134.3L157.0 133.0L156.2 131.8L155.4 130.6L154.5 129.5L153.6 128.3L152.6 127.3L151.6 126.2L150.6 125.2L149.6 124.2L148.5 123.2L147.3 122.3L146.2 121.4L145.0 120.6L143.8 119.8L142.5 119.1L141.3 118.4L140.0 117.7L138.7 117.1L137.3 116.5L136.0 116.0L134.6 115.5L133.2 115.1L131.8 114.7L130.4 114.4L129.0 114.1L127.5 113.9L126.1 113.7L124.6 113.6L123.2 113.5L121.8 113.5L120.3 113.5L118.9 113.6L117.4 113.7L116.0 113.9L114.5 114.1L113.1 114.4L111.7 114.7L110.3 115.1L108.9 115.5L107.5 116.0L106.2 116.5L104.8 117.1L103.5 117.7L102.2 118.4L101.0 119.1L99.7 119.8L98.5 120.6L97.3 121.4L96.2 122.3L95.0 123.2L93.9 124.2L92.9 125.2L91.9 126.2L90.9 127.3L89.9 128.3L89.0 129.5L88.1 130.6L87.3 131.8L86.5 133.0L85.8 134.3L85.1 135.6L84.4 136.8L83.8 138.2L83.2 139.5L82.7 140.9L82.2 142.2L81.8 143.6L81.4 145.0L81.1 146.4L80.8 147.9L80.6 149.3L80.4 150.7L80.3 152.2L80.2 153.6L80.2 155.1L80.2 156.5L80.3 158.0L80.4 159.4L80.6 160.9L80.8 162.3L81.1 163.7L81.4 165.1L81.8 166.5L82.2 167.9L82.7 169.3L83.2 170.7L83.8 172.0L84.4 173.3L85.1 174.6L85.8 175.9L86.5 177.1L87.3 178.3L88.1 179.5L89.0 180.7L89.9 181.8L90.9 182.9L91.9 184.0L92.9 185.0L93.9 186.0L95.0 186.9L96.2 187.9L97.3 188.7L98.5 189.6L99.7 190.3L101.0 191.1L102.2 191.8L103.5 192.5L104.8 193.1L106.2 193.6L107.5 194.2L108.9 194.6L110.3 195.1L111.7 195.4L113.1 195.8L114.5 196.0L116.0 196.3L117.4 196.4L118.9 196.6L120.3 196.6L121.7 196.7L123.2 196.6L124.6 196.6L126.1 196.4L127.5 196.3L129.0 196.0L130.4 195.8L131.8 195.4L133.2 195.1L134.6 194.6L136.0 194.2L137.3 193.6L138.7 193.1L140.0 192.5L141.3 191.8L142.5 191.1L143.8 190.3L145.0 189.6L146.2 188.7L147.3 187.9L148.5 186.9L149.6 186.0L150.6 185.0L151.6 184.0L152.6 182.9L153.6 181.8L154.5 180.7L155.4 179.5L156.2 178.3L157.0 177.1L157.7 175.9L158.4 174.6L159.1 173.3L159.7 172.0L160.3 170.7L160.8 169.3L161.3 167.9L161.7 166.5L162.1 165.1L162.4 163.7L162.7 162.3L162.9 160.9L163.1 159.4L163.2 158.0L163.3 156.5L163.3 155.1" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><text x="163" y="171" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a</text><text x="246" y="171" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2a</text><text x="298" y="149" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="87" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="215" y="47" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a(1 + cos θ)</text><text x="122" y="147" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a cos θ</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">心臟線之內、圓之外</div></div></div></figure>

== 步驟
- 心臟線 $r=a(1+\cos\theta)$：$\theta$ 從 $0$ 到 $2\pi$ 描一次 :: $r\ge0$，轉一圈剛好走完。
- 圓 $r=a\cos\theta$：$\theta$ 從 $0$ 到 $\pi$ 描一次 :: 直徑是 $a$ 的圓，轉半圈就走完。兩條的範圍不同，所以分開算再相減。
- 圓在心臟線裡面 :: $a\cos\theta\lt a(1+\cos\theta)$，而且從圖上確認。
- $A_1=\frac12\int_0^{2\pi}a^2(1+\cos\theta)^2\,d\theta$ :: 心臟線的面積。
- $=\frac{a^2}2\int_0^{2\pi}(1+2\cos\theta+\cos^2\theta)\,d\theta$ :: 展開平方。
- $=\frac{a^2}2(2\pi+0+\pi)=\frac{3\pi a^2}2$ :: $\cos\theta$ 轉一圈積分是 $0$，$\cos^2\theta$ 是 $\pi$。
- $A_2=\pi\left(\frac a2\right)^2=\frac{\pi a^2}4$ :: 半徑是 $\frac a2$ 的圓。
- $A=A_1-A_2=\frac{6\pi a^2}4-\frac{\pi a^2}4=\frac{5\pi a^2}4$ :: 相減。

== 驗算與錯法
**逐段驗算。** 上半平面：$0\le\theta\le\frac\pi2$ 兩條都在，$\frac\pi2\le\theta\le\pi$ 只有心臟線。
$$\begin{aligned}&\frac12\int_0^{\pi/2}a^2(1+2\cos\theta)\,d\theta+\frac12\int_{\pi/2}^\pi a^2(1+\cos\theta)^2\,d\theta\\&=a^2\left(\frac\pi4+1\right)+a^2\left(\frac{3\pi}8-1\right)\\&=\frac{5\pi a^2}8\end{aligned}$$
乘 $2$ 得 $\frac{5\pi a^2}4$，相同。第一個積分用了 $(1+\cos\theta)^2-\cos^2\theta=1+2\cos\theta$。

**常見錯法。** 一律從 $0$ 到 $2\pi$：$\frac12\int_0^{2\pi}\left[a^2(1+\cos\theta)^2-a^2\cos^2\theta\right]d\theta=\pi a^2$。圓被掃了兩次，多扣了一個 $\frac{\pi a^2}4$。
:::

:::exam c2-2024-q1-6 圓之內、心臟線之外

<figure data-fig="q16" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 310 245" role="img" aria-label="圓之內、心臟線之外" style="width:100%;max-width:350px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M217.7 155.2L218.5 153.6L219.4 152.1L220.2 150.5L220.9 148.9L221.6 147.3L222.3 145.7L222.9 144.1L223.5 142.4L224.1 140.8L224.6 139.1L225.1 137.4L225.5 135.7L225.9 134.0L226.3 132.3L226.6 130.6L226.9 128.8L227.2 127.1L227.4 125.4L227.5 123.6L227.6 121.9L227.7 120.1L227.8 118.4L227.8 116.6L227.7 114.8L227.6 113.1L227.5 111.3L227.4 109.6L227.2 107.9L226.9 106.1L226.6 104.4L226.3 102.7L225.9 100.9L225.5 99.2L225.1 97.5L224.6 95.9L224.1 94.2L223.5 92.5L222.9 90.9L222.3 89.2L221.6 87.6L220.9 86.0L220.2 84.4L219.4 82.9L218.5 81.3L217.7 79.8L216.8 78.3L215.9 76.8L214.9 75.3L213.9 73.9L212.9 72.5L211.8 71.1L210.7 69.7L209.6 68.4L208.4 67.0L207.2 65.7L206.0 64.5L204.8 63.3L203.5 62.1L202.2 60.9L200.9 59.7L199.5 58.6L198.1 57.5L196.7 56.5L195.3 55.5L193.9 54.5L192.4 53.6L190.9 52.6L189.4 51.8L187.8 50.9L186.3 50.1L184.7 49.3L183.1 48.6L181.5 47.9L179.9 47.3L178.2 46.6L176.6 46.1L174.9 45.5L173.2 45.0L171.6 44.6L169.9 44.1L168.1 43.7L166.4 43.4L164.7 43.1L163.0 42.8L161.2 42.6L159.5 42.4L157.7 42.3L156.0 42.2L154.2 42.1L152.5 42.1L150.7 42.1L149.0 42.2L147.2 42.3L145.5 42.4L143.8 42.6L142.0 42.8L140.3 43.1L138.6 43.4L136.8 43.7L135.1 44.1L133.4 44.6L131.7 45.0L130.1 45.5L128.4 46.1L126.7 46.6L125.1 47.3L123.5 47.9L121.9 48.6L120.3 49.3L118.7 50.1L117.1 50.9L115.6 51.8L114.1 52.6L112.6 53.6L111.1 54.5L109.7 55.5L108.2 56.5L106.8 57.5L105.5 58.6L104.1 59.7L102.8 60.9L101.5 62.1L100.2 63.3L98.9 64.5L97.7 65.7L96.5 67.0L95.4 68.4L94.3 69.7L93.2 71.1L92.1 72.5L91.1 73.9L90.1 75.3L89.1 76.8L88.2 78.3L87.3 79.8L86.4 81.3L85.6 82.9L84.8 84.4L84.1 86.0L83.4 87.6L82.7 89.2L82.1 90.9L81.5 92.5L80.9 94.2L80.4 95.9L79.9 97.5L79.4 99.2L79.0 100.9L78.7 102.7L78.4 104.4L78.1 106.1L77.8 107.9L77.6 109.6L77.5 111.3L77.3 113.1L77.3 114.8L77.2 116.6L77.2 118.4L77.3 120.1L77.3 121.9L77.5 123.6L77.6 125.4L77.8 127.1L78.1 128.8L78.4 130.6L78.7 132.3L79.0 134.0L79.4 135.7L79.9 137.4L80.4 139.1L80.9 140.8L81.5 142.4L82.1 144.1L82.7 145.7L83.4 147.3L84.1 148.9L84.8 150.5L85.6 152.1L86.4 153.6L87.3 155.2L87.3 155.2L87.3 154.1L87.3 153.1L87.4 152.1L87.4 151.1L87.5 150.1L87.6 149.0L87.7 148.0L87.9 147.0L88.0 146.0L88.2 144.9L88.4 143.9L88.6 142.9L88.8 141.8L89.1 140.8L89.3 139.8L89.6 138.8L89.9 137.7L90.2 136.7L90.6 135.7L90.9 134.7L91.3 133.7L91.7 132.7L92.1 131.7L92.5 130.7L93.0 129.7L93.5 128.7L94.0 127.8L94.5 126.8L95.0 125.8L95.5 124.9L96.1 123.9L96.6 123.0L97.2 122.0L97.9 121.1L98.5 120.2L99.1 119.3L99.8 118.4L100.5 117.5L101.2 116.7L101.9 115.8L102.6 114.9L103.3 114.1L104.1 113.3L104.9 112.4L105.7 111.6L106.5 110.9L107.3 110.1L108.1 109.3L109.0 108.6L109.8 107.8L110.7 107.1L111.6 106.4L112.5 105.7L113.4 105.0L114.4 104.3L115.3 103.7L116.3 103.1L117.2 102.4L118.2 101.8L119.2 101.3L120.2 100.7L121.2 100.1L122.2 99.6L123.3 99.1L124.3 98.6L125.4 98.1L126.4 97.7L127.5 97.2L128.6 96.8L129.7 96.4L130.7 96.0L131.8 95.6L133.0 95.3L134.1 94.9L135.2 94.6L136.3 94.3L137.5 94.1L138.6 93.8L139.7 93.6L140.9 93.4L142.0 93.2L143.2 93.0L144.3 92.8L145.5 92.7L146.7 92.6L147.8 92.5L149.0 92.4L150.2 92.4L151.3 92.4L152.5 92.3L153.7 92.4L154.8 92.4L156.0 92.4L157.2 92.5L158.3 92.6L159.5 92.7L160.6 92.8L161.8 93.0L163.0 93.2L164.1 93.4L165.3 93.6L166.4 93.8L167.5 94.1L168.7 94.3L169.8 94.6L170.9 94.9L172.0 95.3L173.1 95.6L174.2 96.0L175.3 96.4L176.4 96.8L177.5 97.2L178.6 97.7L179.6 98.1L180.7 98.6L181.7 99.1L182.7 99.6L183.8 100.1L184.8 100.7L185.8 101.3L186.8 101.8L187.8 102.4L188.7 103.1L189.7 103.7L190.6 104.3L191.6 105.0L192.5 105.7L193.4 106.4L194.3 107.1L195.1 107.8L196.0 108.6L196.9 109.3L197.7 110.1L198.5 110.9L199.3 111.6L200.1 112.4L200.9 113.3L201.6 114.1L202.4 114.9L203.1 115.8L203.8 116.7L204.5 117.5L205.2 118.4L205.9 119.3L206.5 120.2L207.1 121.1L207.7 122.0L208.3 123.0L208.9 123.9L209.5 124.9L210.0 125.8L210.5 126.8L211.0 127.8L211.5 128.7L212.0 129.7L212.4 130.7L212.9 131.7L213.3 132.7L213.7 133.7L214.0 134.7L214.4 135.7L214.7 136.7L215.1 137.7L215.4 138.8L215.7 139.8L215.9 140.8L216.2 141.8L216.4 142.9L216.6 143.9L216.8 144.9L217.0 146.0L217.1 147.0L217.2 148.0L217.4 149.0L217.5 150.1L217.5 151.1L217.6 152.1L217.7 153.1L217.7 154.1L217.7 155.2Z" fill="#dfe7f5"/><path d="M22.0 192.8H288.0M152.5 223.0V22.0" stroke="#77716a" fill="none"/><path d="M152.5 192.8L155.1 192.8L157.7 192.7L160.4 192.4L163.0 192.1L165.6 191.7L168.1 191.2L170.7 190.6L173.2 189.9L175.8 189.2L178.2 188.3L180.7 187.4L183.1 186.3L185.5 185.2L187.8 184.0L190.1 182.8L192.4 181.4L194.6 180.0L196.7 178.5L198.8 176.9L200.9 175.2L202.9 173.5L204.8 171.7L206.6 169.8L208.4 167.9L210.2 165.9L211.8 163.9L213.4 161.8L214.9 159.6L216.3 157.4L217.7 155.2L219.0 152.9L220.2 150.5L221.3 148.1L222.3 145.7L223.2 143.3L224.1 140.8L224.9 138.3L225.5 135.7L226.1 133.1L226.6 130.6L227.0 128.0L227.4 125.4L227.6 122.7L227.7 120.1L227.8 117.5L227.7 114.8L227.6 112.2L227.4 109.6L227.0 107.0L226.6 104.4L226.1 101.8L225.5 99.2L224.9 96.7L224.1 94.2L223.2 91.7L222.3 89.2L221.3 86.8L220.2 84.4L219.0 82.1L217.7 79.8L216.3 77.5L214.9 75.3L213.4 73.2L211.8 71.1L210.2 69.0L208.4 67.0L206.6 65.1L204.8 63.3L202.9 61.5L200.9 59.7L198.8 58.1L196.7 56.5L194.6 55.0L192.4 53.6L190.1 52.2L187.8 50.9L185.5 49.7L183.1 48.6L180.7 47.6L178.2 46.6L175.8 45.8L173.2 45.0L170.7 44.3L168.1 43.7L165.6 43.2L163.0 42.8L160.4 42.5L157.7 42.3L155.1 42.1L152.5 42.1L149.9 42.1L147.2 42.3L144.6 42.5L142.0 42.8L139.4 43.2L136.8 43.7L134.3 44.3L131.7 45.0L129.2 45.8L126.7 46.6L124.3 47.6L121.9 48.6L119.5 49.7L117.1 50.9L114.8 52.2L112.6 53.6L110.4 55.0L108.2 56.5L106.1 58.1L104.1 59.7L102.1 61.5L100.2 63.3L98.3 65.1L96.5 67.0L94.8 69.0L93.2 71.1L91.6 73.2L90.1 75.3L88.6 77.5L87.3 79.8L86.0 82.1L84.8 84.4L83.7 86.8L82.7 89.2L81.7 91.7L80.9 94.2L80.1 96.7L79.4 99.2L78.9 101.8L78.4 104.4L77.9 107.0L77.6 109.6L77.4 112.2L77.3 114.8L77.2 117.5L77.3 120.1L77.4 122.7L77.6 125.4L77.9 128.0L78.4 130.6L78.9 133.1L79.4 135.7L80.1 138.3L80.9 140.8L81.7 143.3L82.7 145.7L83.7 148.1L84.8 150.5L86.0 152.9L87.3 155.2L88.6 157.4L90.1 159.6L91.6 161.8L93.2 163.9L94.8 165.9L96.5 167.9L98.3 169.8L100.2 171.7L102.1 173.5L104.1 175.2L106.1 176.9L108.2 178.5L110.4 180.0L112.6 181.4L114.8 182.8L117.1 184.0L119.5 185.2L121.9 186.3L124.3 187.4L126.7 188.3L129.2 189.2L131.7 189.9L134.3 190.6L136.8 191.2L139.4 191.7L142.0 192.1L144.6 192.4L147.2 192.7L149.9 192.8L152.5 192.8" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><path d="M202.7 192.8L204.0 191.5L205.2 190.1L206.5 188.6L207.6 187.0L208.7 185.4L209.8 183.8L210.8 182.0L211.8 180.2L212.7 178.4L213.5 176.5L214.3 174.5L215.0 172.5L215.6 170.5L216.1 168.4L216.6 166.3L217.0 164.1L217.3 161.9L217.5 159.7L217.6 157.4L217.7 155.2L217.6 152.9L217.5 150.6L217.3 148.3L217.0 146.0L216.5 143.6L216.0 141.3L215.4 139.0L214.7 136.7L214.0 134.5L213.1 132.2L212.1 130.0L211.0 127.8L209.9 125.6L208.6 123.4L207.3 121.4L205.9 119.3L204.3 117.3L202.8 115.4L201.1 113.5L199.3 111.6L197.5 109.9L195.6 108.2L193.6 106.6L191.6 105.0L189.4 103.5L187.3 102.1L185.0 100.8L182.7 99.6L180.4 98.5L178.0 97.4L175.6 96.5L173.1 95.6L170.6 94.9L168.1 94.2L165.5 93.6L163.0 93.2L160.4 92.8L157.7 92.6L155.1 92.4L152.5 92.3L149.9 92.4L147.2 92.6L144.6 92.8L142.0 93.2L139.4 93.6L136.9 94.2L134.4 94.9L131.8 95.6L129.4 96.5L127.0 97.4L124.6 98.5L122.2 99.6L119.9 100.8L117.7 102.1L115.5 103.5L113.4 105.0L111.4 106.6L109.4 108.2L107.5 109.9L105.7 111.6L103.9 113.5L102.2 115.4L100.6 117.3L99.1 119.3L97.7 121.4L96.4 123.4L95.1 125.6L94.0 127.8L92.9 130.0L91.9 132.2L91.0 134.5L90.2 136.7L89.5 139.0L88.9 141.3L88.4 143.6L88.0 146.0L87.7 148.3L87.5 150.6L87.3 152.9L87.3 155.2L87.3 157.4L87.5 159.7L87.7 161.9L88.0 164.1L88.4 166.3L88.8 168.4L89.4 170.5L90.0 172.5L90.7 174.5L91.5 176.5L92.3 178.4L93.2 180.2L94.1 182.0L95.2 183.8L96.2 185.4L97.4 187.0L98.5 188.6L99.7 190.1L101.0 191.5L102.3 192.8L103.6 194.1L105.0 195.3L106.4 196.5L107.8 197.6L109.2 198.6L110.7 199.5L112.1 200.3L113.6 201.1L115.1 201.8L116.6 202.5L118.0 203.1L119.5 203.6L121.0 204.0L122.4 204.4L123.9 204.7L125.3 205.0L126.7 205.2L128.1 205.3L129.4 205.4L130.8 205.4L132.1 205.4L133.3 205.3L134.6 205.2L135.8 205.0L136.9 204.8L138.0 204.6L139.1 204.3L140.1 204.0L141.1 203.6L142.1 203.3L143.0 202.9L143.9 202.4L144.7 202.0L145.5 201.6L146.2 201.1L146.9 200.6L147.5 200.1L148.1 199.6L148.6 199.2L149.1 198.7L149.6 198.2L150.0 197.7L150.4 197.3L150.7 196.8L151.0 196.4L151.3 196.0L151.5 195.6L151.7 195.2L151.9 194.8L152.0 194.5L152.2 194.2L152.3 193.9L152.3 193.7L152.4 193.5L152.4 193.3L152.5 193.1L152.5 193.0L152.5 192.9L152.5 192.9L152.5 192.8L152.5 192.9L152.5 192.9L152.5 193.0L152.5 193.1L152.5 193.3L152.6 193.5L152.6 193.7L152.7 193.9L152.8 194.2L152.9 194.5L153.1 194.8L153.2 195.2L153.5 195.6L153.7 196.0L154.0 196.4L154.3 196.8L154.6 197.3L155.0 197.7L155.4 198.2L155.9 198.7L156.4 199.2L156.9 199.6L157.5 200.1L158.1 200.6L158.8 201.1L159.5 201.6L160.3 202.0L161.1 202.4L162.0 202.9L162.9 203.3L163.8 203.6L164.8 204.0L165.9 204.3L166.9 204.6L168.1 204.8L169.2 205.0L170.4 205.2L171.7 205.3L172.9 205.4L174.2 205.4L175.6 205.4L176.9 205.3L178.3 205.2L179.7 205.0L181.1 204.7L182.6 204.4L184.0 204.0L185.5 203.6L186.9 203.1L188.4 202.5L189.9 201.8L191.4 201.1L192.8 200.3L194.3 199.5L195.8 198.6L197.2 197.6L198.6 196.5L200.0 195.3L201.3 194.1L202.7 192.9" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M152.5 192.8L248.1 137.6" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><path d="M152.5 192.8L56.9 137.6" stroke="#a86b07" stroke-width="1.5" fill="none" stroke-dasharray="5 4"/><circle cx="217.7" cy="155.2" r="4.6" fill="#c0392b"/><circle cx="87.3" cy="155.2" r="4.6" fill="#c0392b"/><text x="298" y="187" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="159" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="251" y="134" font-size="13" font-weight="600" fill="#a86b07" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">π/6</text><text x="54" y="134" font-size="13" font-weight="600" fill="#a86b07" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">5π/6</text><text x="219" y="67" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">3 sin θ</text><text x="152" y="119" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">1 + sin θ</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">圓之內、心臟線之外</div></div></div></figure>

== 步驟
- $3\sin\theta=1+\sin\theta\Rightarrow\sin\theta=\frac12\Rightarrow\theta=\frac\pi6,\frac{5\pi}6$ :: 交點。
- $\frac\pi6\le\theta\le\frac{5\pi}6$ 時 $3\sin\theta\ge1+\sin\theta$ :: 圓在外、心臟線在內，和圖一致。
- $A=2\cdot\frac12\int_{\pi/6}^{\pi/2}\left[(3\sin\theta)^2-(1+\sin\theta)^2\right]d\theta$ :: 對 $\theta=\frac\pi2$ 對稱，算一半乘 $2$。
- $=\int_{\pi/6}^{\pi/2}(8\sin^2\theta-2\sin\theta-1)\,d\theta$ :: 展開：$9\sin^2\theta-1-2\sin\theta-\sin^2\theta$。
- $=\int_{\pi/6}^{\pi/2}(3-4\cos2\theta-2\sin\theta)\,d\theta$ :: $8\sin^2\theta=4-4\cos2\theta$。
- $=\left[3\theta-2\sin2\theta+2\cos\theta\right]_{\pi/6}^{\pi/2}$ :: 逐項積分。
- $=\frac{3\pi}2-\left(\frac\pi2-\sqrt3+\sqrt3\right)=\pi$ :: $2\sin\frac\pi3=\sqrt3$，$2\cos\frac\pi6=\sqrt3$。

== 驗算與錯法
**合理性檢查。** 圓 $r=3\sin\theta$ 的半徑是 $\frac32$，面積 $\frac{9\pi}4\approx7.07$。月牙形 $\pi\approx3.14$ 不到一半，和圖相符。

**常見錯法。** $-(1+\sin\theta)^2$ 展開時只有第一項變號，寫成 $-1+2\sin\theta+\sin^2\theta$。減號要分配給每一項。
:::

:::exam c2-2024-mid-6 兩條曲線的共同部分

陰影是兩條曲線內部的共同區域。設 $a\gt0$。

<figure data-fig="m6" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 310 289" role="img" aria-label="右半用圓（橘），左半用心臟線（藍）" style="width:100%;max-width:350px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M92.7 146.6L93.4 146.6L94.1 146.6L94.8 146.5L95.6 146.5L96.3 146.4L97.0 146.3L97.7 146.3L98.4 146.2L99.2 146.1L99.9 145.9L100.6 145.8L101.3 145.7L102.0 145.5L102.7 145.3L103.4 145.2L104.1 145.0L104.8 144.8L105.5 144.5L106.2 144.3L106.9 144.1L107.6 143.8L108.2 143.6L108.9 143.3L109.6 143.0L110.2 142.7L110.9 142.4L111.5 142.1L112.2 141.7L112.8 141.4L113.4 141.0L114.1 140.6L114.7 140.3L115.3 139.9L115.9 139.5L116.5 139.1L117.1 138.6L117.7 138.2L118.2 137.8L118.8 137.3L119.4 136.9L119.9 136.4L120.5 135.9L121.0 135.4L121.5 134.9L122.0 134.4L122.6 133.9L123.1 133.4L123.5 132.8L124.0 132.3L124.5 131.7L125.0 131.2L125.4 130.6L125.8 130.0L126.3 129.5L126.7 128.9L127.1 128.3L127.5 127.7L127.9 127.1L128.3 126.4L128.7 125.8L129.0 125.2L129.4 124.5L129.7 123.9L130.0 123.3L130.3 122.6L130.6 121.9L130.9 121.3L131.2 120.6L131.5 119.9L131.7 119.3L132.0 118.6L132.2 117.9L132.4 117.2L132.6 116.5L132.8 115.8L133.0 115.1L133.2 114.4L133.3 113.7L133.5 113.0L133.6 112.3L133.7 111.5L133.8 110.8L133.9 110.1L134.0 109.4L134.1 108.7L134.1 107.9L134.2 107.2L134.2 106.5L134.2 105.8L134.2 105.1L134.2 104.3L134.2 103.6L134.2 102.9L134.1 102.2L134.1 101.4L134.0 100.7L133.9 100.0L133.8 99.3L133.7 98.6L133.6 97.8L133.5 97.1L133.3 96.4L133.2 95.7L133.0 95.0L132.8 94.3L132.6 93.6L132.4 92.9L132.2 92.2L132.0 91.5L131.7 90.8L131.5 90.2L131.2 89.5L130.9 88.8L130.6 88.2L130.3 87.5L130.0 86.8L129.7 86.2L129.4 85.6L129.0 84.9L128.7 84.3L128.3 83.7L127.9 83.0L127.5 82.4L127.1 81.8L126.7 81.2L126.3 80.6L125.8 80.1L125.4 79.5L125.0 78.9L124.5 78.4L124.0 77.8L123.5 77.3L123.1 76.7L122.6 76.2L122.0 75.7L121.5 75.2L121.0 74.7L120.5 74.2L119.9 73.7L119.4 73.2L118.8 72.8L118.2 72.3L117.7 71.9L117.1 71.5L116.5 71.0L115.9 70.6L115.3 70.2L114.7 69.8L114.1 69.5L113.4 69.1L112.8 68.7L112.2 68.4L111.5 68.1L110.9 67.7L110.2 67.4L109.6 67.1L108.9 66.8L108.2 66.5L107.6 66.3L106.9 66.0L106.2 65.8L105.5 65.6L104.8 65.3L104.1 65.1L103.4 64.9L102.7 64.8L102.0 64.6L101.3 64.4L100.6 64.3L99.9 64.2L99.2 64.0L98.4 63.9L97.7 63.8L97.0 63.8L96.3 63.7L95.6 63.6L94.8 63.6L94.1 63.6L93.4 63.5L92.7 63.5Z" fill="#f7e3bd"/><path d="M92.7 146.6L92.7 63.5L91.9 64.3L91.2 65.0L90.5 65.7L89.9 66.5L89.2 67.2L88.5 68.0L87.9 68.7L87.3 69.5L86.6 70.3L86.0 71.1L85.5 71.8L84.9 72.6L84.3 73.4L83.8 74.2L83.2 75.0L82.7 75.8L82.2 76.6L81.7 77.4L81.2 78.2L80.7 79.0L80.3 79.8L79.8 80.6L79.4 81.4L79.0 82.2L78.6 83.0L78.2 83.9L77.8 84.7L77.4 85.5L77.1 86.3L76.7 87.1L76.4 87.9L76.1 88.7L75.8 89.6L75.5 90.4L75.2 91.2L74.9 92.0L74.6 92.8L74.4 93.6L74.2 94.4L73.9 95.2L73.7 96.0L73.5 96.8L73.4 97.6L73.2 98.4L73.0 99.2L72.9 100.0L72.7 100.8L72.6 101.6L72.5 102.3L72.4 103.1L72.3 103.9L72.2 104.7L72.1 105.4L72.1 106.2L72.0 106.9L72.0 107.7L71.9 108.4L71.9 109.2L71.9 109.9L71.9 110.6L71.9 111.3L71.9 112.1L71.9 112.8L71.9 113.5L72.0 114.2L72.0 114.9L72.1 115.5L72.2 116.2L72.2 116.9L72.3 117.6L72.4 118.2L72.5 118.9L72.6 119.5L72.7 120.2L72.9 120.8L73.0 121.4L73.1 122.0L73.3 122.7L73.4 123.3L73.6 123.9L73.7 124.4L73.9 125.0L74.1 125.6L74.3 126.2L74.4 126.7L74.6 127.3L74.8 127.8L75.0 128.3L75.2 128.9L75.4 129.4L75.7 129.9L75.9 130.4L76.1 130.9L76.3 131.4L76.6 131.8L76.8 132.3L77.0 132.8L77.3 133.2L77.5 133.7L77.8 134.1L78.0 134.5L78.3 134.9L78.5 135.3L78.8 135.7L79.0 136.1L79.3 136.5L79.5 136.9L79.8 137.3L80.1 137.6L80.3 138.0L80.6 138.3L80.9 138.6L81.1 139.0L81.4 139.3L81.7 139.6L81.9 139.9L82.2 140.2L82.5 140.5L82.7 140.7L83.0 141.0L83.3 141.3L83.5 141.5L83.8 141.8L84.1 142.0L84.3 142.2L84.6 142.5L84.8 142.7L85.1 142.9L85.3 143.1L85.6 143.3L85.8 143.5L86.1 143.7L86.3 143.8L86.6 144.0L86.8 144.2L87.0 144.3L87.3 144.5L87.5 144.6L87.7 144.7L87.9 144.9L88.2 145.0L88.4 145.1L88.6 145.2L88.8 145.3L89.0 145.4L89.2 145.5L89.4 145.6L89.6 145.7L89.7 145.8L89.9 145.8L90.1 145.9L90.3 146.0L90.4 146.0L90.6 146.1L90.7 146.2L90.9 146.2L91.0 146.2L91.2 146.3L91.3 146.3L91.4 146.4L91.5 146.4L91.6 146.4L91.8 146.4L91.9 146.5L92.0 146.5L92.0 146.5L92.1 146.5L92.2 146.5L92.3 146.5L92.3 146.5L92.4 146.6L92.5 146.6L92.5 146.6L92.5 146.6L92.6 146.6L92.6 146.6L92.6 146.6L92.6 146.6L92.7 146.6L92.7 146.6Z" fill="#dfe7f5"/><path d="M22.0 146.6H288.0M92.7 267.0V22.0" stroke="#77716a" fill="none"/><path d="M258.9 146.6L258.8 142.2L258.6 137.9L258.1 133.6L257.5 129.3L256.8 125.0L255.8 120.8L254.8 116.6L253.5 112.4L252.1 108.3L250.5 104.3L248.8 100.4L246.9 96.5L244.9 92.7L242.7 89.0L240.4 85.4L238.0 81.9L235.4 78.6L232.7 75.3L229.9 72.1L227.0 69.1L224.0 66.2L220.8 63.4L217.6 60.8L214.3 58.3L210.9 55.9L207.5 53.7L203.9 51.6L200.3 49.7L196.7 47.9L193.0 46.3L189.3 44.9L185.5 43.6L181.7 42.4L177.9 41.4L174.1 40.6L170.2 39.9L166.4 39.4L162.6 39.0L158.8 38.8L155.0 38.7L151.2 38.8L147.5 39.0L143.8 39.3L140.2 39.8L136.6 40.5L133.1 41.3L129.7 42.2L126.3 43.2L123.0 44.3L119.7 45.6L116.6 47.0L113.5 48.5L110.6 50.0L107.7 51.7L104.9 53.5L102.3 55.3L99.7 57.3L97.2 59.3L94.9 61.4L92.7 63.5L90.5 65.7L88.5 68.0L86.6 70.3L84.9 72.6L83.2 75.0L81.7 77.4L80.3 79.8L79.0 82.2L77.8 84.7L76.7 87.1L75.8 89.6L74.9 92.0L74.2 94.4L73.5 96.8L73.0 99.2L72.6 101.6L72.3 103.9L72.1 106.2L71.9 108.4L71.9 110.6L71.9 112.8L72.0 114.9L72.2 116.9L72.5 118.9L72.9 120.8L73.3 122.7L73.7 124.4L74.3 126.2L74.8 127.8L75.4 129.4L76.1 130.9L76.8 132.3L77.5 133.7L78.3 134.9L79.0 136.1L79.8 137.3L80.6 138.3L81.4 139.3L82.2 140.2L83.0 141.0L83.8 141.8L84.6 142.5L85.3 143.1L86.1 143.7L86.8 144.2L87.5 144.6L88.2 145.0L88.8 145.3L89.4 145.6L89.9 145.8L90.4 146.0L90.9 146.2L91.3 146.3L91.6 146.4L92.0 146.5L92.2 146.5L92.4 146.6L92.5 146.6L92.6 146.6L92.7 146.6L92.6 146.6L92.5 146.6L92.4 146.6L92.2 146.6L92.0 146.7L91.6 146.7L91.3 146.8L90.9 147.0L90.4 147.1L89.9 147.3L89.4 147.5L88.8 147.8L88.2 148.2L87.5 148.6L86.8 149.0L86.1 149.5L85.3 150.1L84.6 150.7L83.8 151.4L83.0 152.1L82.2 153.0L81.4 153.9L80.6 154.8L79.8 155.9L79.0 157.0L78.3 158.2L77.5 159.5L76.8 160.9L76.1 162.3L75.4 163.8L74.8 165.4L74.3 167.0L73.7 168.7L73.3 170.5L72.9 172.4L72.5 174.3L72.2 176.3L72.0 178.3L71.9 180.4L71.9 182.5L71.9 184.7L72.1 187.0L72.3 189.3L72.6 191.6L73.0 193.9L73.5 196.3L74.2 198.7L74.9 201.2L75.8 203.6L76.7 206.0L77.8 208.5L79.0 210.9L80.3 213.4L81.7 215.8L83.2 218.2L84.9 220.5L86.6 222.9L88.5 225.2L90.5 227.4L92.7 229.6L94.9 231.8L97.2 233.9L99.7 235.9L102.3 237.8L104.9 239.7L107.7 241.4L110.6 243.1L113.5 244.7L116.6 246.2L119.7 247.6L123.0 248.8L126.3 250.0L129.7 251.0L133.1 251.9L136.6 252.7L140.2 253.3L143.8 253.8L147.5 254.2L151.2 254.4L155.0 254.5L158.8 254.4L162.6 254.2L166.4 253.8L170.2 253.3L174.1 252.6L177.9 251.7L181.7 250.7L185.5 249.6L189.3 248.3L193.0 246.8L196.7 245.2L200.3 243.4L203.9 241.5L207.5 239.5L210.9 237.2L214.3 234.9L217.6 232.4L220.8 229.7L224.0 227.0L227.0 224.1L229.9 221.0L232.7 217.9L235.4 214.6L238.0 211.2L240.4 207.7L242.7 204.1L244.9 200.4L246.9 196.6L248.8 192.8L250.5 188.8L252.1 184.8L253.5 180.7L254.8 176.6L255.8 172.4L256.8 168.2L257.5 163.9L258.1 159.6L258.6 155.3L258.8 150.9L258.9 146.6" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M92.7 146.6L94.1 146.6L95.6 146.5L97.0 146.3L98.4 146.2L99.9 145.9L101.3 145.7L102.7 145.3L104.1 145.0L105.5 144.5L106.9 144.1L108.2 143.6L109.6 143.0L110.9 142.4L112.2 141.7L113.4 141.0L114.7 140.3L115.9 139.5L117.1 138.6L118.2 137.8L119.4 136.9L120.5 135.9L121.5 134.9L122.6 133.9L123.5 132.8L124.5 131.7L125.4 130.6L126.3 129.5L127.1 128.3L127.9 127.1L128.7 125.8L129.4 124.5L130.0 123.3L130.6 121.9L131.2 120.6L131.7 119.3L132.2 117.9L132.6 116.5L133.0 115.1L133.3 113.7L133.6 112.3L133.8 110.8L134.0 109.4L134.1 107.9L134.2 106.5L134.2 105.1L134.2 103.6L134.1 102.2L134.0 100.7L133.8 99.3L133.6 97.8L133.3 96.4L133.0 95.0L132.6 93.6L132.2 92.2L131.7 90.8L131.2 89.5L130.6 88.2L130.0 86.8L129.4 85.6L128.7 84.3L127.9 83.0L127.1 81.8L126.3 80.6L125.4 79.5L124.5 78.4L123.5 77.3L122.6 76.2L121.5 75.2L120.5 74.2L119.4 73.2L118.2 72.3L117.1 71.5L115.9 70.6L114.7 69.8L113.4 69.1L112.2 68.4L110.9 67.7L109.6 67.1L108.2 66.5L106.9 66.0L105.5 65.6L104.1 65.1L102.7 64.8L101.3 64.4L99.9 64.2L98.4 63.9L97.0 63.8L95.6 63.6L94.1 63.6L92.7 63.5L91.2 63.6L89.8 63.6L88.3 63.8L86.9 63.9L85.4 64.2L84.0 64.4L82.6 64.8L81.2 65.1L79.8 65.6L78.4 66.0L77.1 66.5L75.8 67.1L74.4 67.7L73.1 68.4L71.9 69.1L70.6 69.8L69.4 70.6L68.2 71.5L67.1 72.3L65.9 73.2L64.8 74.2L63.8 75.2L62.8 76.2L61.8 77.3L60.8 78.4L59.9 79.5L59.0 80.6L58.2 81.8L57.4 83.0L56.7 84.3L56.0 85.6L55.3 86.8L54.7 88.2L54.1 89.5L53.6 90.8L53.1 92.2L52.7 93.6L52.3 95.0L52.0 96.4L51.7 97.8L51.5 99.3L51.3 100.7L51.2 102.2L51.1 103.6L51.1 105.1L51.1 106.5L51.2 107.9L51.3 109.4L51.5 110.8L51.7 112.3L52.0 113.7L52.3 115.1L52.7 116.5L53.1 117.9L53.6 119.3L54.1 120.6L54.7 121.9L55.3 123.3L56.0 124.5L56.7 125.8L57.4 127.1L58.2 128.3L59.0 129.5L59.9 130.6L60.8 131.7L61.8 132.8L62.8 133.9L63.8 134.9L64.8 135.9L65.9 136.9L67.1 137.8L68.2 138.6L69.4 139.5L70.6 140.3L71.9 141.0L73.1 141.7L74.4 142.4L75.8 143.0L77.1 143.6L78.4 144.1L79.8 144.5L81.2 145.0L82.6 145.3L84.0 145.7L85.4 145.9L86.9 146.2L88.3 146.3L89.8 146.5L91.2 146.6L92.7 146.6" stroke="#1a6b4a" stroke-width="2.4" fill="none"/><circle cx="92.7" cy="63.5" r="4.6" fill="#c0392b"/><circle cx="92.7" cy="146.6" r="4.6" fill="#c0392b"/><text x="259" y="163" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">2a</text><text x="298" y="141" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="100" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="86" y="57" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/2</text><text x="217" y="37" font-size="13" font-weight="600" fill="#2c3e7a" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">a(1 + cos θ)</text><text x="142" y="109" font-size="13" font-weight="600" fill="#1a6b4a" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">a sin θ</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">右半用圓（橘），左半用心臟線（藍）</div></div></div></figure>

== 步驟
**找交點和邊界**

- $1+\cos\theta=\sin\theta$ :: 聯立，$a$ 約掉。
- $\theta=\frac\pi2$：$1+0=1$；$\theta=\pi$：$1-1=0$ :: 兩個都成立。兩邊平方可得 $2\cos\theta(1+\cos\theta)=0$，在 $[0,\pi]$ 只有這兩個解。$\theta=\pi$ 是極點。
- $0\le\theta\le\frac\pi2$：$\sin\theta\le1\le1+\cos\theta$，用圓 :: 共同部分到比較近的那條。
- $\frac\pi2\le\theta\le\pi$：$1+\cos\theta\le\sin\theta$，用心臟線 :: 例如 $\theta=\frac{3\pi}4$，$0.29\lt0.71$。

**積分**

- 第一段 $=\frac12\int_0^{\pi/2}a^2\sin^2\theta\,d\theta=\frac{a^2}2\cdot\frac\pi4=\frac{\pi a^2}8$ :: 也就是半徑 $\frac a2$ 的半圓。
- 第二段 $=\frac{a^2}2\int_{\pi/2}^\pi(1+2\cos\theta+\cos^2\theta)\,d\theta$ :: 展開平方。
- $=\frac{a^2}2\left(\frac\pi2-2+\frac\pi4\right)=\frac{3\pi a^2}8-a^2$ :: $\int_{\pi/2}^\pi\cos\theta\,d\theta=-1$，$\int_{\pi/2}^\pi\cos^2\theta\,d\theta=\frac\pi4$。
- $A=\frac{\pi a^2}8+\frac{3\pi a^2}8-a^2=\frac{a^2}2(\pi-2)$ :: 相加。約 $0.571a^2$。

== 驗算與錯法
**上下界。** 共同部分比右半圓 $\frac{\pi a^2}8\approx0.393a^2$ 大，比整個圓 $\frac{\pi a^2}4\approx0.785a^2$ 小，$0.571a^2$ 合理。

**常見錯法。** 整段用同一條曲線，或把兩段的曲線對調。$0\le\theta\le\frac\pi2$ 用心臟線，算出來是 $\left(\frac{3\pi}8+1\right)a^2\approx2.18a^2$，比整個圓還大，不可能。
:::

### 極座標的弧長與旋轉曲面

:::exam c2-2025-mid-11 畫圖、弧長、面積

<figure data-fig="m11" style="margin:0"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;margin:1rem auto"><div style="flex:1 1 240px;max-width:340px;text-align:center"><svg viewBox="0 0 320 332" role="img" aria-label="心臟線 r = 8(1 + cos θ)" style="width:100%;max-width:360px;background:#fff;border:1px solid #e8e2d6;border-radius:8px"><path d="M267.3 169.1L267.2 162.2L266.6 155.4L265.7 148.6L264.5 141.9L262.9 135.3L260.9 128.7L258.7 122.3L256.1 116.1L253.2 110.0L249.9 104.0L246.4 98.3L242.6 92.8L238.5 87.5L234.2 82.4L229.7 77.6L224.9 73.0L219.9 68.8L214.7 64.8L209.3 61.1L203.8 57.8L198.2 54.7L192.4 52.0L186.6 49.5L180.7 47.5L174.7 45.7L168.7 44.2L162.7 43.1L156.6 42.3L150.6 41.9L144.7 41.7L138.8 41.9L132.9 42.3L127.2 43.1L121.6 44.1L116.1 45.4L110.8 47.0L105.6 48.8L100.6 50.9L95.7 53.2L91.1 55.7L86.6 58.5L82.4 61.4L78.4 64.4L74.6 67.7L71.1 71.0L67.8 74.5L64.7 78.1L61.9 81.8L59.3 85.5L57.0 89.3L54.9 93.1L53.1 96.9L51.5 100.8L50.1 104.6L49.0 108.4L48.1 112.2L47.4 115.9L46.9 119.6L46.6 123.1L46.5 126.6L46.6 130.0L46.9 133.2L47.3 136.4L47.8 139.4L48.5 142.2L49.3 145.0L50.3 147.5L51.3 149.9L52.3 152.2L53.5 154.3L54.7 156.3L55.9 158.1L57.2 159.7L58.4 161.2L59.7 162.5L60.9 163.7L62.1 164.7L63.3 165.6L64.4 166.4L65.5 167.0L66.5 167.6L67.4 168.0L68.2 168.4L69.0 168.6L69.6 168.8L70.1 168.9L70.5 169.0L70.8 169.0L71.0 169.1L71.1 169.1L71.0 169.1L70.8 169.1L70.5 169.1L70.1 169.2L69.6 169.3L69.0 169.5L68.2 169.8L67.4 170.1L66.5 170.5L65.5 171.1L64.4 171.7L63.3 172.5L62.1 173.4L60.9 174.5L59.7 175.6L58.4 177.0L57.2 178.4L55.9 180.1L54.7 181.9L53.5 183.8L52.3 185.9L51.3 188.2L50.3 190.6L49.3 193.2L48.5 195.9L47.8 198.8L47.3 201.8L46.9 204.9L46.6 208.1L46.5 211.5L46.6 215.0L46.9 218.6L47.4 222.2L48.1 225.9L49.0 229.7L50.1 233.5L51.5 237.3L53.1 241.2L54.9 245.0L57.0 248.9L59.3 252.6L61.9 256.4L64.7 260.0L67.8 263.6L71.1 267.1L74.6 270.5L78.4 273.7L82.4 276.8L86.6 279.7L91.1 282.4L95.7 284.9L100.6 287.2L105.6 289.3L110.8 291.1L116.1 292.7L121.6 294.0L127.2 295.1L132.9 295.8L138.8 296.3L144.7 296.4L150.6 296.3L156.6 295.8L162.7 295.0L168.7 293.9L174.7 292.4L180.7 290.7L186.6 288.6L192.4 286.2L198.2 283.4L203.8 280.4L209.3 277.0L214.7 273.3L219.9 269.3L224.9 265.1L229.7 260.5L234.2 255.7L238.5 250.7L242.6 245.4L246.4 239.8L249.9 234.1L253.2 228.2L256.1 222.1L258.7 215.8L260.9 209.4L262.9 202.9L264.5 196.2L265.7 189.5L266.6 182.7L267.2 175.9L267.3 169.1Z" fill="#dfe7f5"/><path d="M22.0 169.1H298.0M71.1 310.0V22.0" stroke="#77716a" fill="none"/><path d="M267.3 169.1L267.2 163.9L266.9 158.8L266.4 153.7L265.7 148.6L264.8 143.6L263.7 138.6L262.4 133.6L260.9 128.7L259.3 123.9L257.4 119.2L255.4 114.5L253.2 110.0L250.8 105.5L248.2 101.1L245.5 96.9L242.6 92.8L239.6 88.8L236.4 84.9L233.1 81.2L229.7 77.6L226.1 74.2L222.4 70.9L218.6 67.8L214.7 64.8L210.7 62.0L206.6 59.4L202.4 57.0L198.2 54.7L193.9 52.6L189.5 50.7L185.1 49.0L180.7 47.5L176.2 46.1L171.7 44.9L167.2 43.9L162.7 43.1L158.1 42.5L153.6 42.1L149.1 41.8L144.7 41.7L140.2 41.8L135.8 42.0L131.5 42.5L127.2 43.1L123.0 43.8L118.8 44.7L114.8 45.8L110.8 47.0L106.9 48.4L103.0 49.9L99.3 51.5L95.7 53.2L92.2 55.1L88.8 57.1L85.5 59.2L82.4 61.4L79.4 63.7L76.5 66.0L73.7 68.5L71.1 71.0L68.6 73.6L66.2 76.3L64.0 79.0L61.9 81.8L59.9 84.5L58.1 87.4L56.4 90.2L54.9 93.1L53.5 96.0L52.2 98.9L51.1 101.8L50.1 104.6L49.2 107.5L48.5 110.3L47.9 113.1L47.4 115.9L47.0 118.7L46.7 121.4L46.6 124.0L46.5 126.6L46.6 129.1L46.7 131.6L47.0 134.0L47.3 136.4L47.7 138.6L48.2 140.8L48.7 142.9L49.3 145.0L50.0 146.9L50.7 148.8L51.5 150.5L52.3 152.2L53.2 153.8L54.1 155.3L55.0 156.7L55.9 158.1L56.8 159.3L57.8 160.4L58.7 161.5L59.7 162.5L60.6 163.4L61.5 164.2L62.4 165.0L63.3 165.6L64.2 166.2L65.0 166.7L65.8 167.2L66.5 167.6L67.2 167.9L67.8 168.2L68.4 168.4L69.0 168.6L69.5 168.8L69.9 168.9L70.2 169.0L70.5 169.0L70.8 169.0L70.9 169.1L71.0 169.1L71.1 169.1L71.0 169.1L70.9 169.1L70.8 169.1L70.5 169.1L70.2 169.2L69.9 169.3L69.5 169.4L69.0 169.5L68.4 169.7L67.8 169.9L67.2 170.2L66.5 170.5L65.8 170.9L65.0 171.4L64.2 171.9L63.3 172.5L62.4 173.2L61.5 173.9L60.6 174.7L59.7 175.6L58.7 176.6L57.8 177.7L56.8 178.8L55.9 180.1L55.0 181.4L54.1 182.8L53.2 184.3L52.3 185.9L51.5 187.6L50.7 189.4L50.0 191.2L49.3 193.2L48.7 195.2L48.2 197.3L47.7 199.5L47.3 201.8L47.0 204.1L46.7 206.5L46.6 209.0L46.5 211.5L46.6 214.1L46.7 216.8L47.0 219.5L47.4 222.2L47.9 225.0L48.5 227.8L49.2 230.6L50.1 233.5L51.1 236.4L52.2 239.3L53.5 242.1L54.9 245.0L56.4 247.9L58.1 250.8L59.9 253.6L61.9 256.4L64.0 259.1L66.2 261.8L68.6 264.5L71.1 267.1L73.7 269.6L76.5 272.1L79.4 274.5L82.4 276.8L85.5 279.0L88.8 281.0L92.2 283.0L95.7 284.9L99.3 286.7L103.0 288.3L106.9 289.8L110.8 291.1L114.8 292.3L118.8 293.4L123.0 294.3L127.2 295.1L131.5 295.7L135.8 296.1L140.2 296.3L144.7 296.4L149.1 296.3L153.6 296.1L158.1 295.6L162.7 295.0L167.2 294.2L171.7 293.2L176.2 292.0L180.7 290.7L185.1 289.1L189.5 287.4L193.9 285.5L198.2 283.4L202.4 281.2L206.6 278.7L210.7 276.1L214.7 273.3L218.6 270.4L222.4 267.2L226.1 264.0L229.7 260.5L233.1 257.0L236.4 253.2L239.6 249.4L242.6 245.4L245.5 241.2L248.2 237.0L250.8 232.6L253.2 228.2L255.4 223.6L257.4 218.9L259.3 214.2L260.9 209.4L262.4 204.5L263.7 199.5L264.8 194.5L265.7 189.5L266.4 184.4L266.9 179.3L267.2 174.2L267.3 169.1" stroke="#2c3e7a" stroke-width="2.4" fill="none"/><path d="M162.2 42.8L174.9 50.9L177.1 40.9Z" fill="#2c3e7a"/><circle cx="267.3" cy="169.1" r="4.6" fill="#c0392b"/><circle cx="71.1" cy="71.0" r="4.6" fill="#c0392b"/><circle cx="71.1" cy="267.1" r="4.6" fill="#c0392b"/><circle cx="71.1" cy="169.1" r="4.6" fill="#c0392b"/><text x="267" y="185" font-size="12" font-weight="600" fill="#6d685d" text-anchor="middle" paint-order="stroke" stroke="#fff" stroke-width="4">16</text><text x="308" y="163" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">x</text><text x="78" y="26" font-size="13" font-weight="600" fill="#1a1a2e" text-anchor="start" paint-order="stroke" stroke="#fff" stroke-width="4">y</text><text x="259" y="161" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">θ = 0</text><text x="65" y="65" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">θ = π/2</text><text x="67" y="285" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">θ = 3π/2</text><text x="63" y="163" font-size="13" font-weight="600" fill="#c0392b" text-anchor="end" paint-order="stroke" stroke="#fff" stroke-width="4">π</text></svg><div style="font-size:.88rem;color:#55504a;margin-top:.3rem">心臟線 r = 8(1 + cos θ)</div></div></div></figure>

== 步驟
**畫圖**

- $\theta=0,\frac\pi2,\pi,\frac{3\pi}2$：$r=16,8,0,8$ :: 四個方向的點。$r\ge0$，轉一圈描一次。
- 對極軸對稱，尖點在極點，開口朝右 :: $\cos(-\theta)=\cos\theta$；$\theta=\pi$ 時 $r=0$。這是心臟線。

**弧長**

- $r'=-8\sin\theta$ :: 微分。
- $r^2+r'^2=64\left[(1+\cos\theta)^2+\sin^2\theta\right]$ :: 提出 $64$。
- $=64(2+2\cos\theta)=128(1+\cos\theta)$ :: $\cos^2\theta+\sin^2\theta=1$。
- $=256\cos^2\frac\theta2$ :: $1+\cos\theta=2\cos^2\frac\theta2$。
- $s=\int_0^{2\pi}16\left\lvert\cos\frac\theta2\right\rvert d\theta$ :: 開根號留下絕對值。$\pi\lt\theta\le2\pi$ 時 $\cos\frac\theta2\lt0$。
- $=2\int_0^\pi16\cos\frac\theta2\,d\theta=64\left[\sin\frac\theta2\right]_0^\pi=64$ :: 上下對稱，只算 $[0,\pi]$ 再乘 $2$，絕對值就可以拿掉。

**面積**

- $A=\frac12\int_0^{2\pi}64(1+\cos\theta)^2\,d\theta$ :: 定理 10.13。
- $=32\int_0^{2\pi}(1+2\cos\theta+\cos^2\theta)\,d\theta$ :: 展開平方。
- $=32(2\pi+0+\pi)=96\pi$ :: 約 $302$。

== 驗算與錯法
**和例題 4 比較。** $r=2-2\cos\theta$ 的長度是 $16$、面積是 $6\pi$。這題的形狀相同，放大 $4$ 倍（再左右翻轉），所以長度乘 $4$ 得 $64$，面積乘 $16$ 得 $96\pi$，都符合。

**常見錯法。** 漏掉絕對值：$\int_0^{2\pi}16\cos\frac\theta2\,d\theta=\left[32\sin\frac\theta2\right]_0^{2\pi}=0$。得到 $0$ 就是忘了拆開。
:::

:::exam c2-2024-q1-7 心臟線的右半邊繞 $y$ 軸

== 步驟
- $r'=2\cos\theta$ :: 微分。
- $r^2+r'^2=4\left[(1+\sin\theta)^2+\cos^2\theta\right]$ :: 提出 $4$。
- $=4(2+2\sin\theta)=8(1+\sin\theta)$ :: 展開並用 $\sin^2\theta+\cos^2\theta=1$。
- 到 $\theta=\frac\pi2$ 的距離：$x=r\cos\theta=2(1+\sin\theta)\cos\theta\ge0$ :: $-\frac\pi2\le\theta\le\frac\pi2$ 時 $\cos\theta\ge0$，是心臟線的右半邊。
- $S=2\pi\int_{-\pi/2}^{\pi/2}x\sqrt{8(1+\sin\theta)}\,d\theta$ :: 定理 10.15 第 2 式。$\sqrt8=2\sqrt2$，$x$ 用上一步代入。
- $=8\sqrt2\,\pi\int_{-\pi/2}^{\pi/2}(1+\sin\theta)^{3/2}\cos\theta\,d\theta$ :: 整理次方：$1+\frac12=\frac32$。
- $u=1+\sin\theta,\ du=\cos\theta\,d\theta$ :: 上下限變成 $0$ 和 $2$。
- $S=8\sqrt2\,\pi\int_0^2u^{3/2}\,du=8\sqrt2\,\pi\cdot\frac25\cdot2^{5/2}$ :: 反導函數是 $\frac25u^{5/2}$。
- $=8\sqrt2\,\pi\cdot\frac25\cdot4\sqrt2=\frac{128\pi}5$ :: $\sqrt2\cdot\sqrt2=2$。約 $80.4$。

== 驗算與錯法
**換變數驗算。** 令 $\varphi=\frac\pi2-\theta$，$1+\sin\theta=1+\cos\varphi=2\cos^2\frac\varphi2$。於是 $r=4\cos^2\frac\varphi2$，$ds=4\cos\frac\varphi2\,d\varphi$，$x=r\sin\varphi=8\sin\frac\varphi2\cos^3\frac\varphi2$。
$$S=2\pi\int_0^\pi32\sin\frac\varphi2\cos^4\frac\varphi2\,d\varphi=64\pi\left[-\frac25\cos^5\frac\varphi2\right]_0^\pi=\frac{128\pi}5$$

**常見錯法。** 距離用 $y=r\sin\theta$。轉軸是 $\theta=\frac\pi2$，也就是 $y$ 軸，要用 $x$。
:::

:::exam c2-2024-mid-7 對數螺線繞 $y$ 軸

$a$ 是常數。

== 步驟
**列式**

- $r'=ae^{a\theta}$ :: 連鎖律。
- $\sqrt{r^2+r'^2}=\sqrt{e^{2a\theta}(1+a^2)}=\sqrt{1+a^2}\,e^{a\theta}$ :: 提出 $e^{2a\theta}$，它的平方根是 $e^{a\theta}$。
- $S=2\pi\int_0^{\pi/2}e^{a\theta}\cos\theta\cdot\sqrt{1+a^2}\,e^{a\theta}\,d\theta$ :: 定理 10.15 第 2 式。$0\le\theta\le\frac\pi2$ 時 $\cos\theta\ge0$。
- $=2\pi\sqrt{1+a^2}\int_0^{\pi/2}e^{2a\theta}\cos\theta\,d\theta$ :: 合併指數，提出常數。

**分部積分兩次**，令 $I=\int e^{2a\theta}\cos\theta\,d\theta$

- $I=e^{2a\theta}\sin\theta-2a\int e^{2a\theta}\sin\theta\,d\theta$ :: $u=e^{2a\theta}$，$dv=\cos\theta\,d\theta$。
- $\int e^{2a\theta}\sin\theta\,d\theta=-e^{2a\theta}\cos\theta+2aI$ :: 再做一次，$dv=\sin\theta\,d\theta$。原來的 $I$ 又出現了。
- $I=e^{2a\theta}\sin\theta+2ae^{2a\theta}\cos\theta-4a^2I$ :: 代回去。
- $I=\frac{e^{2a\theta}}{4a^2+1}(\sin\theta+2a\cos\theta)$ :: 把 $4a^2I$ 移到左邊，再除以 $1+4a^2$。

**代上下限**

- $\left[\frac{e^{2a\theta}(\sin\theta+2a\cos\theta)}{4a^2+1}\right]_0^{\pi/2}=\frac{e^{\pi a}-2a}{4a^2+1}$ :: 上限剩 $\sin\frac\pi2=1$，下限剩 $2a\cos0=2a$。
- $S=\frac{2\pi\sqrt{1+a^2}}{4a^2+1}\left(e^{\pi a}-2a\right)$ :: 乘回前面的常數。

== 驗算與錯法
**特殊值驗算。** $a=0$ 時 $r=1$，曲線是四分之一圓，繞 $y$ 軸得到半徑 $1$ 的半球面，面積 $2\pi$。公式給 $\frac{2\pi\cdot1}1(1-0)=2\pi$，正確。

**常見錯法。** 把 $e^{a\theta}\cdot e^{a\theta}$ 寫成 $e^{a^2\theta^2}$。同底相乘，指數相加，是 $e^{2a\theta}$。
:::

## 建議習題 {#homework}

課本：Larson《Calculus》第 12 版，這四節的題號和第 11 版相同。題目請看課本，這裡只列老師指定的題號。

| 節 | 題號 | 主要練習 |
|---|---|---|
| 10.2 | 13, 21, 25, 37, 53, 55 | 消去參數、方向、找參數式 |
| 10.3 | 5, 11, 13, 29, 31, 35, 39, 43, 45, 51, 63, 65 | 斜率與凹向、切線、弧長、旋轉曲面 |
| 10.4 | 7, 9, 17, 25, 31, 35, 37, 63, 69, 77 | 座標互換、換方程式、切線、描圖 |
| 10.5 | 5, 9, 15, 27, 39, 43, 55, 65 | 面積、交點、弧長、旋轉曲面 |

每題動筆前先寫一行：「參數從＿走到＿，曲線剛好描＿次」。

## 速查表 {#cheat}

| 要求什麼 | 參數式 $x=f(t),\ y=g(t)$ | 極座標 $r=f(\theta)$ |
|---|---|---|
| 斜率 $\frac{dy}{dx}$ | $\frac{dy/dt}{dx/dt}$ | $x=r\cos\theta$、$y=r\sin\theta$ 後照左邊做 |
| 二階導數 | $\frac{d}{dt}\left[\frac{dy}{dx}\right]\div\frac{dx}{dt}$ | 同左 |
| $ds$ | $\sqrt{(x')^2+(y')^2}\,dt$ | $\sqrt{r^2+(r')^2}\,d\theta$ |
| 面積 | $\int_{t_1}^{t_2}g(t)f'(t)\,dt$（由左往右，$y\ge0$） | $\frac12\int r^2\,d\theta$ |
| 繞 $x$ 軸（極軸） | $2\pi\int y\,ds$ | $2\pi\int r\sin\theta\,ds$ |
| 繞 $y$ 軸（$\theta=\frac\pi2$） | $2\pi\int x\,ds$ | $2\pi\int r\cos\theta\,ds$ |

| 曲線 | 描一次的範圍 | 提醒 |
|---|---|---|
| $r=a\cos\theta$、$r=a\sin\theta$ | $\pi$ | 直徑是 $a$ |
| 玫瑰線，$n$ 奇數 | $\pi$ | $n$ 瓣 |
| 玫瑰線，$n$ 偶數 | $2\pi$ | $2n$ 瓣 |
| 蚶線、心臟線 | $2\pi$ | $a\lt b$ 時有內圈，$r$ 會變負 |
| 擺線一拱 | $2\pi$ | 端點是尖點 |

| 切線 | 條件 |
|---|---|
| 水平 | $\frac{dy}{dt}=0$ 而 $\frac{dx}{dt}\ne0$ |
| 鉛直 | $\frac{dx}{dt}=0$ 而 $\frac{dy}{dt}\ne0$ |
| 要另外算極限 | 兩個同時是 $0$ |
| 極點的切線 $\theta=\alpha$ | $f(\alpha)=0$ 而且 $f'(\alpha)\ne0$ |

:::quiz 綜合
$\int_0^{2\pi}\sqrt{r^2+(r')^2}\,d\theta$ 對哪一條曲線**不是**圖形的長度？
- [ ] $r=1+\cos\theta$ :: 心臟線轉 $2\pi$ 描一次，是它的長度。
- [ ] $r=\cos2\theta$ :: $n=2$ 是偶數，四瓣玫瑰線要 $2\pi$ 才描完一次，是它的長度。
- [x] $r=\cos3\theta$ :: 對。$n=3$ 是奇數，轉 $\pi$ 就描完，積到 $2\pi$ 得到兩倍。
- [ ] $r=2+\sin\theta$ :: 蚶線轉 $2\pi$ 描一次。
:::

:::quiz 綜合
$r=1+\cos\theta$ 在 $\theta=\pi$ 的切線，下列哪一個說法正確？
- [ ] 用定理 10.12，切線是 $\theta=\pi$ :: 定理需要 $f'(\pi)\ne0$，但 $f'(\pi)=-\sin\pi=0$，條件不成立。
- [x] $\frac{dx}{d\theta}$ 和 $\frac{dy}{d\theta}$ 同時是 $0$，要另外算極限 :: 對。這裡是尖點，公式變成 $\frac00$。
- [ ] $f'(\pi)=0$，所以切線水平 :: $f'=\frac{dr}{d\theta}$ 不是切線斜率。
- [ ] $r=0$，所以沒有這一點 :: $r=0$ 就是極點，它在曲線上。
:::

## 詞彙卡 {#cards}

正面是概念或問題，背面是一句話答案。

:::cards
- 參數方程式 parametric equations :: $x=f(t)$、$y=g(t)$，$t$ 在區間 $I$ 上
- 定向 orientation :: $t$ 增加時曲線被描出的方向
- 消去參數之後要做什麼？ :: 回到參數式，補上 $x$ 和 $y$ 的範圍
- 擺線 cycloid :: $x=a(\theta-\sin\theta)$，$y=a(1-\cos\theta)$
- 外擺線 epicycloid :: 圓在另一個圓外側滾動時，圓周上一點的軌跡
- 平滑 smooth :: $f'$、$g'$ 連續，而且不同時為 $0$（端點可以例外）
- 尖點 cusp :: 曲線突然轉向的點；那裡兩個導數同時是 $0$
- 參數式的斜率 :: $\frac{dy}{dx}=\frac{dy/dt}{dx/dt}$，$\frac{dx}{dt}\ne0$
- 參數式的二階導數 :: 先對 $t$ 微分 $\frac{dy}{dx}$，再除以 $\frac{dx}{dt}$
- 弧長微分 $ds$ :: $\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt$
- 旋轉曲面面積 :: $S=2\pi\int(\text{到軸的距離})\,ds$
- 極點與極軸 pole, polar axis :: 原點，以及從原點出發的起始射線
- $r\lt0$ 的點在哪裡？ :: 在 $\theta$ 的反方向，距離 $\lvert r\rvert$
- 同一點的極座標 :: $(r,\theta+2n\pi)$ 或 $(-r,\theta+(2n+1)\pi)$
- 極座標換直角座標 :: $x=r\cos\theta$，$y=r\sin\theta$
- $x\lt0$ 時怎麼求 $\theta$？ :: $\arctan\frac yx+\pi$
- 玫瑰線 $r=a\cos n\theta$ 的瓣數 :: $n$ 奇數有 $n$ 瓣，偶數有 $2n$ 瓣
- 蚶線 limaçon :: $r=a\pm b\cos\theta$；$a\lt b$ 有內圈，$a=b$ 是心臟線
- 雙紐線 lemniscate :: $r^2=a^2\cos2\theta$ 或 $r^2=a^2\sin2\theta$
- 極座標面積 :: $\frac12\int_\alpha^\beta r^2\,d\theta$
- 面積公式的 $\frac12$ 從哪裡來？ :: 圓扇形面積是 $\frac12r^2\theta$
- 兩曲線之間的面積 :: $\frac12\int(r_{\text{外}}^2-r_{\text{內}}^2)\,d\theta$，先平方再相減
- 聯立會漏掉哪些交點？ :: 極點，以及一條用 $r$、另一條用 $-r$ 表示的點
- 極座標弧長 :: $\int_\alpha^\beta\sqrt{r^2+(r')^2}\,d\theta$，只描一次
:::
