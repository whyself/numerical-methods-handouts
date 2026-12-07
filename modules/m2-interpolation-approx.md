<div class="lec-kicker">NUMERICAL METHODS · MODULE 02</div>

# 插值、编码与最优逼近

<p class="lead">只给你有限个离散采样点，怎样恢复背后完整的对象？在代数世界里，同一套多项式取值映射只需改变采样数量，便演化出拉格朗日插值、Shamir 秘密分享与 Reed–Solomon 纠错码三大基石；而回到实数连续世界，“在节点上零误差”反而可能引发边界灾难——只有借用单位圆等角投影压出的 Chebyshev 多项式与等幅交错振荡，才能驯服高次插值并打开函数空间与范数逼近的大门。</p>

<Chips :items="['覆盖课件：L2（55 页含补充）+ L3（38 页含补充）', '直击作业：A2 Q3/Bonus · A3 Q4 · A4 Q1/Q2/Q8（共 6 题）', '1 支 Manim 几何微动画', '4 个交互实验室', '15 张原课件精剪原图']" />

<div class="ctrl"><RevealAll /><span class="muted" style="font-size:13px">图例：<span class="src">L2 P11</span> 为原课件 PDF 物理页码 · Q 卡片先想再看 · 点击任意原图可放大</span></div>

::: hw [本章靶向导航] 学完本章你将彻底拿下以下 6 道核心作业母题
- **[H2 Bonus](#hw2-bonus)**：有限域 $\mathrm{GF}(p)$ 上至多 $k$ 处符号错误的检错码构造与最优冗余下界证明。
- **[H4 问题 #2](#hw4-q2)**：多项式纠错码（Reed–Solomon 思想）唯一恢复 $d$ 次多项式的充要条件 $n \ge d + 2k + 1$。
- **[H2 问题 #3](#hw2-q3)**：Chebyshev 多项式换基矩阵 $A\mathbf{x}=\mathbf{t}$ 构造、线性张成等价性与带权正交基证明。
- **[H4 问题 #1](#hw4-q1)**：$|x|$ 在 $[-1,1]$ 上无穷范数最优线性逼近 $P_1(x)=\frac{1}{2}$，以及严格证明 $\|T_n'\|_\infty = n^2$。
- **[H3 问题 #4](#hw3-q4)**：Chebyshev 加权内积下最佳低次逼近 $\min \|T_d - \sum_{i=0}^{d-1} a_i T_i\|$。
- **[H4 问题 #8](#hw4-q8)**：排序的稳定性（Stability of Sorting）——证明 $\|\mathrm{sort}(X)-\mathrm{sort}(Y)\|_2 \le \|X-Y\|_2$ 与 $L_1$ 范数版本。
:::

::: prin [课前热身 · 延伸可视化视频] 用动态图像建立插值、纠错码与切比雪夫直觉
- **乐正垂星《拉格朗日插值法的本质：拉格朗日、孙子与每个人都能推出来的插值法》**：[B站](https://www.bilibili.com/video/BV1TR4y1j745)
  - *推荐理由*：动画拆解“基函数开关”构造法与中国剩余定理的深层同构。
- **不动点47《插值的点越多，反而越不准？一次讲清插值误差、龙格现象与切比雪夫节点》**：[B站](https://www.bilibili.com/video/BV1jmJB6WEHE) ｜ 英文 Manim 原作（TensorPhilia）：[YouTube](https://www.youtube.com/watch?v=s_QMlCi3fWA)
  - *推荐理由*：半圆投影直觉与龙格振荡可视化，直接铺垫 A3 Q1 与 A4 Q1。
- **vcubingx《里德-所罗门码（Reed-Solomon Codes）：计算机如何恢复丢失数据》**：[B站中译](https://www.bilibili.com/video/BV1XYHCedELc)
  - *推荐理由*：全动画演绎多项式冗余采样与纠错恢复，精准对应 A4 Q2。
- **3Blue1Brown《汉明码 Part 1 & Part 2：纠错的起源与优雅全貌》**：[B站 Part 1](https://www.bilibili.com/video/BV1WK411N7kz) ｜ [B站 Part 2](https://www.bilibili.com/video/BV1pV411y7E8) ｜ [YouTube Part 1](https://www.youtube.com/watch?v=X8jsijhllIA)
  - *推荐理由*：从零“发明”线性纠错码的经典思维示范。
:::

---

<div class="part-label">PART 1 · 插值：同一个多项式的两套坐标</div>

## 2.1 从离散观测恢复整体：精确重建 vs 数值逼近 <Src p="L2 P3–8" />

旋转一张数字图像时，原图只在整数像素网格 $I(i,j)$ 上有颜色，旋转后却需要读取 $I(117.32, 48.71)$ 处的像素值——**“这里没有像素”**，必须由周围离散样本去推断中间空隙的值 <Src p="L2 P4" />。这就是**插值**<span class="en">Interpolation</span>要解决的根本问题：给定 $n$ 个观测点 $(x_1, y_1), \dots, (x_n, y_n)$，如何恢复它们背后的完整函数？

<FigGrid>
  <Fig src="/img/m2/l02-p04-pixel-grid.jpg" cap="旋转数字图像后落在网格间隙中的采样点：必须先假定背后的连续模型才能插值" p="L2 P4" />
  <Fig src="/img/m2/l02-p06-nonunique.jpg" cap="仅凭有限个数据点可以画出无穷多条截然不同的曲线，因此必须先限定函数模型类" p="L2 P6" />
</FigGrid>

如果对未知函数不做任何先验限制，过这 $n$ 个点的曲线有无穷多条。因此，必须先固定一个有限维的**模型类**<span class="en">Model Class</span>——最经典、最易于分析的起点，就是次数小于 $n$ 的多项式空间 $\mathcal{P}_{<n} = \{p \in \mathbb{F}[x] : \deg p \le n-1\}$ <Src p="L2 P7–8" />。更重要的是，学习本章必须从一开始就分清两件截然不同的事：

::: def 精确重建 vs 数值逼近 @L2 P7–8
1. **精确重建**<span class="en">Algebraic Reconstruction</span>：假设真实对象**本来就是** $\mathcal{P}_{<n}$ 里的某个多项式 $p$。核心问题是：有限个取值能否**唯一确定** $p$？这是一个纯粹的代数问题，完全不需要连续性或导数，甚至可以直接搬到**有限域** $\mathbb{F}_q$ 上构造密码学与编码算法！
2. **数值逼近**<span class="en">Numerical Approximation</span>：真实函数 $f$ 未必是多项式，我们只用多项式 $P$ 去近似它（满足 $P(x_i)=f(x_i)$）。核心问题是：**在采样点之间，$P(x)$ 与 $f(x)$ 相差多远？** 这就需要连续性、高阶导数与节点设计。
:::

## 2.2 拉格朗日插值：存在性、唯一性与换坐标视角 <Src p="L2 P9–16" />

把所有次数严格小于 $n$ 的多项式 $\mathcal{P}_{<n}$ 看作一个 **$n$ 维向量空间**，那么“插值”的几何本质竟然简单得惊人——**它就是同一个多项式的两套坐标之间的线性变换** <Src p="L2 P9" />：
- **系数坐标**<span class="en">Coefficient Representation</span>：$\mathbf{a} = (a_0, a_1, \dots, a_{n-1})^\top$，对应 $p(x) = \sum_{j=0}^{n-1} a_j x^j$；
- **取值坐标**<span class="en">Evaluation Representation</span>：$\mathbf{y} = (y_1, y_2, \dots, y_n)^\top$，对应在 $n$ 个互异节点处的函数值 $y_i = p(x_i)$。

若硬用单项式基 $\{1, x, \dots, x^{n-1}\}$ 去解 $\mathbf{a}$，需要求解 **Vandermonde 线性方程组** $V\mathbf{a} = \mathbf{y}$（其中 $V_{ij} = x_i^{j-1}$）。而**拉格朗日插值**<span class="en">Lagrange Interpolation</span>的绝妙之处在于：**直接换一组与“取值操作”天生对齐的基函数——让第 $k$ 个基函数只在 $x_k$ 处等于 $1$，在其余所有节点处都等于 $0$！**

<Fig src="/img/m2/l02-p11-lagrange-basis.jpg" cap="节点为 −1, 0, 1 时第二个拉格朗日基函数 L₂(x)=1−x²：在自身节点取 1，在其余节点自动归零" p="L2 P11" size="sm" />

::: def 拉格朗日插值存在与唯一性定理 @L2 P10–13
给定 $n$ 个横坐标两两互不相同的点 $(x_1, y_1), \dots, (x_n, y_n)$（在 $\mathbb{R}$、$\mathbb{C}$ 或任意有限域 $\mathbb{F}_q$ 上均成立），存在**唯一**一个次数至多为 $n-1$ 的多项式 $P(x)$ 满足 $P(x_i) = y_i$（$i=1,\dots,n$）。

- **存在性（构造）**：定义第 $k$ 个**拉格朗日基函数**<span class="en">Lagrange Basis Polynomial</span>：
  $$L_k(x) := \prod_{j \neq k} \frac{x - x_j}{x_k - x_j}, \qquad k = 1, \dots, n.$$
  显然 $\deg L_k = n-1$，且满足克罗内克脉冲性质 $L_k(x_i) = \mathbf{1}_{\{i=k\}}$（相当于取值坐标系下的“标准单位向量” $e_k$）。线性组合即得目标多项式：
  $$P(x) = \sum_{k=1}^n y_k L_k(x).$$
- **唯一性（自由度用尽）**：若 $P, Q \in \mathcal{P}_{<n}$ 均通过全部 $n$ 个点，令 $H(x) := P(x) - Q(x)$。则 $\deg H \le n-1$ 且 $H(x_1) = \dots = H(x_n) = 0$。但**一个次数至多 $n-1$ 的非零多项式在域上至多只有 $n-1$ 个不同根**，因此必有 $H \equiv 0$，即 $P \equiv Q$！
:::

::: qa 已知两点 $(1, 1)$ 与 $(2, 1)$，拉格朗日插值得到的 $P(x)$ 是一次多项式吗？ @L2 P14–15
不是！直接代入公式得 $L_1(x) = \frac{x-2}{1-2} = 2-x$，$L_2(x) = \frac{x-1}{2-1} = x-1$，相加后最高次项正好抵消：$P(x) = 1\cdot L_1(x) + 1\cdot L_2(x) = 1$（常数 $0$ 次多项式）。记住定理的精准措辞是**“次数至多为 $n-1$”**，实际次数完全可能因首项抵消而更低！
:::

### 表示决定速度：拉格朗日、牛顿差商与重心形式 <Src p="L2 P16" />

同一个数学多项式，换一种代数写法，计算复杂度和数值稳定性会天差地别：

| 表示形式 | 预处理 / 构造代价 | 之后单点求值 $P(x)$ 代价 | 核心特点 |
|---|---|---|---|
| **直接拉格朗日公式** | — | $O(n^2)$ | 每个 $L_k(x)$ 含 $n-1$ 个乘积因子，适合理论推导 |
| **牛顿差商形式**<span class="en">Newton Divided Differences</span> | $O(n^2)$ | $O(n)$ | 新增一个节点只需追加一项，无需推倒重算 |
| **重心拉格朗日形式**<span class="en">Barycentric Lagrange</span> | $O(n^2)$ | $O(n)$ | 预存重心权 $w_k = \prod_{j\ne k}(x_k-x_j)^{-1}$，兼顾高速与数值极高稳定性 |

::: tldr
$n$ 个互异点的取值坐标唯一锁定一个次数 $< n$ 的多项式；拉格朗日基函数是取值坐标系的标准单位向量，而“非零 $d$ 次多项式至多 $d$ 个根”是整个代数重建世界的唯一基石。
:::

---

<div class="part-label">PART 2 · 信息论与代数编码：少给、刚好与多给</div>

## 2.3 同一个取值映射，三种计算任务 <Src p="L2 P17–21" />

设未知多项式 $p \in \mathcal{P}_{<n}$ 共有 $n$ 个自由度。现在我们在 $m$ 个互不相同的位置 $\alpha_1, \dots, \alpha_m$ 上观测它的取值，考察取值映射 $p \mapsto (p(\alpha_1), \dots, p(\alpha_m))$。改变观测点个数 $m$ 与自由度 $n$ 的大小关系，竟直接分岔出计算机科学里三大经典领域 <Src p="L2 P17" />：

<Fig src="/img/m2/l02-p17-three-tasks.jpg" cap="同一个多项式取值映射：m < n 叠加随机性得到秘密分享，m = n 唯一插值，m > n 引入冗余实现纠删与纠错" p="L2 P17" size="md" />

### Shamir $(t, N)$ 门限秘密分享：故意“少给” <Src p="L2 P18–21" />

背景问题：11 位科学家守护绝密档案，要求**至少 6 人同时到场**才能打开，5 人及以下什么也打不开。若用物理挂锁，需 $\binom{11}{5}=462$ 把锁、每人背 $\binom{10}{5}=252$ 把钥匙，人数一多立即组合爆炸 <Src p="L2 P18" />。

Shamir (1979) 在素数**有限域**<span class="en">Finite Field</span> $\mathbb{F}_q = \mathbb{Z}/q\mathbb{Z}$（$q > N$ 为素数，所有加减乘除模 $q$ 精确无舍入误差）上，只用一个 $t-1=5$ 次随机多项式就优雅解决了问题：
1. **分发秘密**：把秘密 $s \in \mathbb{F}_q$ 藏在常数项 $p(0)=s$，均匀独立随机抽取 $a_1, \dots, a_{t-1} \in \mathbb{F}_q$，构造
   $$p(x) = s + a_1 x + a_2 x^2 + \dots + a_{t-1} x^{t-1} \pmod q.$$
   给第 $i$ 位参与者发送一份份额 $(x_i, p(x_i))$（其中 $x_i \in \mathbb{F}_q \setminus \{0\}$ 两两不同）。
2. **达标解密（$\ge t$ 人）**：任意 $t$ 人凑齐 $t$ 个不同点，由拉格朗日插值唯一还原 $p(x)$，代入 $x=0$ 即得 $s = p(0)$。
3. **未达标完美保密（$\le t-1$ 人）**<Src p="L2 P21" />：哪怕已有 $t-1$ 份份额 $(x_1, y_1), \dots, (x_{t-1}, y_{t-1})$ 泄露，**对任意候选秘密 $s' \in \mathbb{F}_q$**，把 $(0, s')$ 拼进去恰好凑成 $t$ 个点，由插值存在唯一性，恰有**唯一**一组系数 $(a_1, \dots, a_{t-1}) \in \mathbb{F}_q^{t-1}$ 生成通过这 $t$ 个点的多项式 $p_{s'}$！因为随机系数均匀抽取，无论真实秘密是哪一个，这 $t-1$ 份份额的联合分布完全一模一样——**敌手获得的关于 $s$ 的信息量严格为 0 比特！**

## 2.4 纠删码、Singleton 界与 Reed–Solomon 纠错码 <Src p="L2 P22–32, P40–48" />

反过来，如果**故意多给**（$m > n$），多余的采样点就化作了离散世界里的“安全缓冲带”，帮我们在不可靠信道中抵御两类故障：

<FigGrid>
  <Fig src="/img/m2/l02-p22-erasure-vs-error.jpg" cap="两类信道故障：擦除（Erasure）知道缺失位置；错误（Error）符号被悄悄篡改，接收方不知错在何处" p="L2 P22" />
  <Fig src="/img/m2/l02-p28-rs-line.jpg" cap="Reed–Solomon 最小几何直觉（d=1, k=1, n=4）：4 个接收点中篡改 1 点，仍有唯一一条直线穿过至少 3 个接收点" p="L2 P28" />
</FigGrid>

::: def 汉明距离、容错阈值与 Singleton 界 @L2 P24–27
对码字空间 $\mathbb{F}_q^m$ 中的任意两向量 $s, t$，定义**汉明距离**<span class="en">Hamming Distance</span> $d(s, t) := \#\{i : s_i \neq t_i\}$；编码映射 $C : \mathbb{F}_q^n \to \mathbb{F}_q^m$ 的**最小距离**<span class="en">Minimum Distance</span>定义为 $d_{\min}(C) := \min_{u \neq v} d(C(u), C(v))$。

1. **容错阈值（三角不等式）**：
   - 恢复任意 $k$ 个**擦除**<span class="en">Erasure</span>（或**检测**任意 $k$ 个错误）$\iff d_{\min}(C) \ge k + 1$；
   - 唯一**纠正**任意 $k$ 个**错误**<span class="en">Error</span> $\iff d_{\min}(C) \ge 2k + 1$（否则若存在接收词 $r$ 同时满足 $d(r, C(u)) \le k$ 且 $d(r, C(v)) \le k$，三角不等式得 $d(C(u), C(v)) \le 2k$，触发解码歧义）。
2. **Singleton 界**<span class="en">Singleton Bound</span>：对**任意**单射编码 $C : \mathbb{F}_q^n \to \mathbb{F}_q^m$（不限于多项式！），恒有
   $$d_{\min}(C) \le m - n + 1.$$
   *两行证明*：从每个码字中删去固定的 $d_{\min}-1$ 个坐标。若两个不同消息删去后变得相同，说明它们原本至多只在被删的 $d_{\min}-1$ 个位置不同，与最小距离 $d_{\min}$ 矛盾！故投影到剩余 $m - d_{\min} + 1$ 个坐标后依然单射，由抽屉原理得 $q^n \le q^{m - d_{\min} + 1} \implies d_{\min} \le m - n + 1$。
3. **信息论冗余下界**：代入上式立得——纠 $k$ 个擦除（或检 $k$ 个错）至少需 $m \ge n + k$；纠 $k$ 个错至少需 $m \ge n + 2k$！
:::

### Reed–Solomon 码：恰好卡死 Singleton 界的天才构造 <Src p="L2 P29–31, P42–45" />

将 $n$ 个信息符号 $(a_0, \dots, a_{n-1}) \in \mathbb{F}_q^n$ 编码为次数 $< n$ 的多项式 $p(x) = \sum_{j=0}^{n-1} a_j x^j$，在 $N = n + 2k$ 个互异点 $\alpha_1, \dots, \alpha_N \in \mathbb{F}_q$（取 $q \ge N$）上求值发送 $C(p) = (p(\alpha_1), \dots, p(\alpha_N))$：
- **最优性**：任意两个不同消息多项式 $p \neq \tilde{p}$ 的差 $p - \tilde{p}$ 次数 $< n$，最多有 $n-1$ 个不同根，即两者至多在 $n-1$ 个坐标上相同，因此 $d_{\min} \ge N - (n-1) = 2k+1$。结合 Singleton 界 $d_{\min} \le N - n + 1 = 2k+1$，**Reed–Solomon 码严格取等 $d_{\min} = 2k+1$（最大距离可分码 MDS）**！
- **高效解码——Berlekamp–Welch 算法**<Src p="L2 P31, P42–44" />：朴素枚举 $\binom{n+2k}{n}$ 个子集是指数级的。Berlekamp–Welch 用一招巧妙的**线性化“消失多项式”**把解码变成解线性方程组：
  1. 设实际出错位置为 $f_1, \dots, f_e$（$e \le k$），定义**错误定位多项式**<span class="en">Error-Locator Polynomial</span> $E_0(x) := \prod_{j=1}^e (x - \alpha_{f_j})$（$\deg E_0 \le k$）和乘积多项式 $Q_0(x) := p(x)E_0(x)$（$\deg Q_0 \le n+k-1$）。
  2. 对**每一个**接收点 $i=1,\dots,N$（无论对错！），恒有 $Q_0(\alpha_i) = r_i E_0(\alpha_i)$：正确位置上 $r_i = p(\alpha_i)$ 成立；错误位置上 $E_0(\alpha_i)=0$ 自动把坏值“消掉”！
  3. 解方程：把满足 $\deg Q \le n+k-1$、$\deg E \le k$ 的多项式系数当作 $(n+k)+(k+1) = N+1$ 个未知数，列出 $N$ 个齐次线性方程 $Q(\alpha_i) = r_i E(\alpha_i)$，必存在非零解 $(Q, E)$（且 $E \not\equiv 0$，否则 $Q$ 在 $N > n+k-1$ 个点为零迫使 $Q \equiv 0$）。
  4. 唯一还原：在至少 $N-k = n+k$ 个正确位置上 $Q(\alpha_i) - p(\alpha_i)E(\alpha_i) = 0$，而 $\deg(Q - pE) \le n+k-1$，故必有恒等式 $Q \equiv pE$，直接做多项式除法 $p = Q/E$ 即可唯一恢复原消息！

::: prin [理论计算机拓展] 从纠错码到成功率放大与随机自归约 @L2 P47–48
多项式冗余的威力远不止通信和存储（RAID、深空通信、二维码）。在复杂性理论中，若一个目标函数本身是低次多项式（例如矩阵积和式沿仿射直线的限制 $g(t) = \mathrm{perm}(A + tB)$ 是关于 $t$ 的至多 $n$ 次多项式），即便我们只有一个在随机点上**偶尔算错**的算法，只要随机查询足够多点并运行 Reed–Solomon 纠错，就能把“平均情形正确”升级为“最坏情形处处正确”——这就是著名的**随机自归约**<span class="en">Random Self-Reducibility</span>！
:::

下面在有限域 $\mathbb{F}_{17}$ 实验室里亲手切换 **Shamir 秘密分享** 与 **Reed–Solomon 纠错 / 检错模式**，直接观察“2 份份额如何对应 17 条等可能曲线”以及“3 点检错 vs 4 点纠错”的几何差异！

<M2ShamirRsCodeLab />

::: hw [Homework #2 · Bonus] 有限域 $\mathrm{GF}(p)$ 上的多项式检错码与最优下界 {#hw2-bonus}
**原题**：假设 Alice 想要传输一个含有 $n$ 个符号的信息，使得 Bob 可以检测到在传输过程中发生的错误（不需要纠正）。即 Alice 想找到一种编码，她将想发送的信息按照这种方式编码后发送给 Bob，使得 Bob 在收到编码时：要么判断出没有错误，并对信息进行解码；要么意识到传输的信息中至少包含一个字符错误，并丢弃该信息。

假设我们能保证传输过程中最多有 $k$ 个符号的错误，Alice 应该如何扩展她的信息？她应该添加多少个符号，以及如何选择这些符号？不妨假设我们在有限域 $\mathrm{GF}(p)$ 上考虑这个问题，其中 $p$ 是一个充分大的素数。证明你的方案可行，并证明任何添加更少符号的方案都无法满足要求。

---

#### 直观破题
- **为什么“只需检错、不需纠错”可以比纠错省一半冗余？** 纠错需要给每个合法码字画一个半径为 $k$ 的“互不相交的保护球”（要求 $d_{\min} \ge 2k+1$）；而**检错**只要求“从合法码字 $C(u)$ 出发，乱改至多 $k$ 个位置，**绝不会一不小心撞进另一个合法码字 $C(v)$ 里**”！这就只需要两合法码字之间距离 $d_{\min} \ge k+1$ 即可！
- **需要添加多少符号？** 刚好添加 **$k$ 个符号**（总长 $m = n + k$）：把 $n$ 个消息符号编成次数至多 $n-1$ 的多项式，在 $n+k$ 个互异点上求值。任意两不同多项式至多在 $n-1$ 个点重合，所以汉明距离至少为 $(n+k)-(n-1) = k+1$！
- **为什么添加少于 $k$ 个符号绝不可能行？** 直接搬出 **Singleton 界**（抽屉原理）：如果总长 $m \le n+k-1$，把所有码字的前 $k$ 个位置遮住，剩下的坐标只有 $m-k \le n-1$ 个，总共最多只有 $p^{n-1}$ 种取值，但合法消息有 $p^n$ 条！由抽屉原理，必有两条不同消息在后 $m-k$ 个位置**完全相同**——它们只在前面至多 $k$ 个位置不同，敌手把这至多 $k$ 个位置一改，就把消息 $u$ 完美伪装成了另一条合法消息 $v$，Bob 根本无从察觉！

---

#### 满分严谨解答

**结论**：Alice 应当添加恰好 **$k$ 个冗余符号**（总传输长度为 $m = n + k$，其中素数 $p \ge n + k$）。

**第一步：编码与解码方案构造**
1. **约定公共求值点**：Alice 与 Bob 事先约定有限域 $\mathrm{GF}(p)$ 中 $n+k$ 个两两互不相同的元素 $\alpha_1, \alpha_2, \dots, \alpha_{n+k} \in \mathrm{GF}(p)$（因 $p$ 充分大，满足 $p \ge n+k$）。
2. **Alice 编码**：设原始信息为 $n$ 个符号 $\mathbf{a} = (a_0, a_1, \dots, a_{n-1}) \in \mathrm{GF}(p)^n$。构造次数至多为 $n-1$ 的多项式：
   $$P(x) = a_0 + a_1 x + \dots + a_{n-1} x^{n-1} \in \mathrm{GF}(p)[x].$$
   计算它在 $n+k$ 个约定点处的取值，发送长度为 $n+k$ 的码字：
   $$C(\mathbf{a}) = \bigl(P(\alpha_1),\, P(\alpha_2),\, \dots,\, P(\alpha_{n+k})\bigr) \in \mathrm{GF}(p)^{n+k}.$$
   （等价的系统码写法：也可先令 $P(\alpha_i) = a_{i-1}$（$i=1,\dots,n$）插值出唯一次数 $\le n-1$ 的多项式，再追加 $k$ 个校验符号 $P(\alpha_{n+1}), \dots, P(\alpha_{n+k})$，二者编码空间与最小距离完全一致。）
3. **Bob 检错与解码**：收到向量 $\mathbf{r} = (r_1, \dots, r_{n+k}) \in \mathrm{GF}(p)^{n+k}$ 后：
   - 用前 $n$ 个点 $(\alpha_1, r_1), \dots, (\alpha_n, r_n)$ 在 $\mathrm{GF}(p)$ 上做拉格朗日插值，得到唯一的次数至多 $n-1$ 的多项式 $\tilde{P}(x)$；
   - 检验剩余 $k$ 个点是否全部满足 $\tilde{P}(\alpha_j) = r_j$（$j = n+1, \dots, n+k$）：
     - 若**全部成立**，Bob 判定无错误，输出 $\tilde{P}(x)$ 的系数向量作为解码结果；
     - 若**存在任意一处不成立**，Bob 立刻发现传输中发生了错误，丢弃该信息。

---

**第二步：证明该方案可行**
- **情形 1（传输中无错误）**：此时 $r_i = P(\alpha_i)$ 对所有 $i=1,\dots,n+k$ 成立。由拉格朗日插值的唯一性，前 $n$ 个点插值出的 $\tilde{P}(x)$ 必等于原多项式 $P(x)$，因而在后 $k$ 个校验点上也必然全部吻合，Bob 正确判断无错并无误解码。
- **情形 2（传输中发生 $e$ 处错误，且 $1 \le e \le k$）**：反设 Bob 未检测到错误，即存在某个次数 $\le n-1$ 的多项式 $\tilde{P}(x)$ 满足 $\tilde{P}(\alpha_i) = r_i$（$\forall i=1,\dots,n+k$）。
  - 因为至少有一处错误（$e \ge 1$），故 $\mathbf{r} \neq C(\mathbf{a})$，从而 $\tilde{P} \not\equiv P$；
  - 另一方面，至多有 $k$ 处错误，因此 $\mathbf{r}$ 至少在 $(n+k) - e \ge n$ 个位置上与真实码字 $C(\mathbf{a})$ 相等，这意味着非零多项式 $H(x) := \tilde{P}(x) - P(x)$ 在至少 $n$ 个互异点上取值为 $0$；
  - 但 $\deg H \le n-1$，有限域上的非零多项式至多有 $\deg H \le n-1$ 个不同根，**矛盾**！
  
  因此，只要错误数满足 $1 \le e \le k$，接收向量 $\mathbf{r}$ 不可能落在任何次数 $\le n-1$ 的多项式曲线上，Bob 必然检测出错误并丢弃。

---

**第三步：证明任何添加少于 $k$ 个符号的方案均不可行（最优性下界）**
假设存在一种编码方案 $E : \mathrm{GF}(p)^n \to \mathrm{GF}(p)^m$，添加的冗余符号数严格少于 $k$，即总码长 $m \le n + k - 1$。
- 首先，为保证无错时能唯一解码，编码映射 $E$ 必须是**单射**，因此共有 $|\mathcal{C}| = p^n$ 个两两不同的合法码字。
- 考察将每个码字丢弃最后 $k$ 个坐标（只保留前 $m - k$ 个坐标）的截断映射 $\pi : \mathcal{C} \to \mathrm{GF}(p)^{m-k}$（若 $m \le k$，则任意两码字汉明距离 $\le m \le k$，结论显然成立）。
- 截断后像空间的总大小仅为
  $$|\mathrm{GF}(p)^{m-k}| = p^{m-k} \le p^{n-1} < p^n = |\mathcal{C}|.$$
- 由**抽屉原理**（即 Singleton 界论证），必然存在两条**不同的**原始消息 $\mathbf{u} \neq \mathbf{v} \in \mathrm{GF}(p)^n$，它们的合法码字 $E(\mathbf{u})$ 与 $E(\mathbf{v})$ 在前 $m-k$ 个坐标上完全一致，因而仅可能在最后 $k$ 个坐标上存在差异，即汉明距离满足：
  $$1 \le d\bigl(E(\mathbf{u}),\, E(\mathbf{v})\bigr) \le k.$$
- 于是，当 Alice 发送合法码字 $E(\mathbf{u})$ 时，信道只需篡改这 $d(E(\mathbf{u}), E(\mathbf{v})) \le k$ 个位置，就能把接收到的向量恰好变成另一个合法码字 $E(\mathbf{v})$。此时 Bob 无法区分“Alice 发了 $\mathbf{v}$ 且无错”与“Alice 发了 $\mathbf{u}$ 但发生了 $\le k$ 处错误”——若按合法码字解码则会错误输出 $\mathbf{v}$，若丢弃则会误丢无错的 $\mathbf{v}$。因此任何 $m < n+k$ 的编码都无法满足检错要求。 $\blacksquare$
:::

::: variant [期末高频变式] H2 Bonus 如果改一改怎么考？
1. **改问“同时存在 $s$ 个擦除 + $t$ 个错误，最少需要多少冗余才能纠错？”**：删掉已知的 $s$ 个擦除位置后，剩余码长 $m - s$ 的子码仍需纠正 $t$ 个错误，即 $d_{\min} - s \ge 2t + 1 \iff d_{\min} \ge s + 2t + 1 \implies m \ge n + s + 2t$！
2. **改问“在 $\mathrm{GF}(p)$ 上，如果 $p < n+k$ 会发生什么？”**：此时有限域里根本凑不出 $n+k$ 个互异求值点，基本 Reed–Solomon 构造失效，必须扩域到 $\mathrm{GF}(p^r)$ 使 $p^r \ge n+k$（工程中常用 $\mathrm{GF}(2^8)$ 的字节级 RS 码，最多支持 $255$ 个非零求值点）。
:::

::: hw [Homework #4 · 问题 #2] 多项式纠错码唯一解码条件 $n \ge d + 2k + 1$ {#hw4-q2}
**原题**：在现代信息理论中，多项式不仅可以用来分享秘密，还能用来在带噪信道中纠错。一位情报员需要通过一个不稳定的通信频道向总部发送一段重要信息。信息被编码为一个 $d$ 次多项式 $P(x)$。情报员选择了 $n$ 个不同的点 $x_1, x_2, \dots, x_n$（其中 $n > d$），并发送了 $n$ 个数据对 $(x_i, P(x_i))$。然而，敌方能够截获这些数据，并篡改其中的 $k$ 个 $y_i$ 的值。接收方总部最终收到了这 $n$ 个数据对 $(x_i, y_i)$，但不知道哪 $k$ 个数据点被敌方篡改过。请证明：为了保证总部无论在何种篡改情况下，都能够在理论上唯一地确定出原始的 $d$ 次多项式 $P(x)$，发送的节点总数 $n$ 与多项式次数 $d$ 以及被篡改的节点数 $k$ 之间必须满足如下不等式条件：
$$n \ge d + 2k + 1$$
*HINT*：尝试反证法进行证明。假设总部收到了序列 $(x_i, y_i)$，假设存在两个不同的 $d$ 次多项式 $P_1(x)$ 和 $P_2(x)$ 都最多只与接收到的序列有 $k$ 个不一致的点。请考察这两个多项式在至少多少个节点上必须相等，从而导出矛盾。

---

#### 直观破题
- **注意符号对齐（防踩坑！）**：课件 `L2 P29` 里把信息长度（系数个数）记作 $n$、多项式次数 $< n$、总发送数记作 $N = n + 2k$；而本题把**多项式次数**记作 $d$（所以信息系数有 $d+1$ 个！）、总发送点数记作 $n$！套回 $N \ge (\text{信息个数}) + 2k$ 就是 $n \ge (d+1) + 2k = d + 2k + 1$，完全是同一个不等式！
- **为什么既要证充分性，也要证必要性？**
  - **充分性（$n \ge d+2k+1 \implies$ 理论上必能唯一确定）**：按提示用反证法！如果两个不同多项式 $P_1, P_2$ 与接收序列各最多差 $k$ 个点，那么由容斥/鸽巢，它俩同时吻合接收序列（从而彼此相等）的点至少有 $n - 2k \ge d+1$ 个，但次数 $\le d$ 的非零多项式 $P_1 - P_2$ 至多 $d$ 个根，矛盾！
  - **必要性（题目写“必须满足 $n \ge d+2k+1$”）**：如果 $n \le d + 2k$，我们直接**显式构造**两个不同的 $d$ 次多项式 $P_1, P_2$ 和一份接收序列 $(x_i, y_i)$，使得 $P_1, P_2$ 与接收序列都只差至多 $k$ 个点，总部陷入 100% 无解的二选一困境！两个方向都证出来，绝对满分！

---

#### 满分严谨解答

以下分别证明条件 $n \ge d + 2k + 1$ 的**充分性**（保证唯一确定）与**必要性**（若不满足则必存在无法唯一确定的篡改情形）。

**第一部分：充分性证明（若 $n \ge d + 2k + 1$，则原始多项式必被唯一确定）**
假设发送节点数满足 $n \ge d + 2k + 1$，总部收到被篡改至多 $k$ 个点后的序列 $\{(x_i, y_i)\}_{i=1}^n$。显然原始多项式 $P(x)$ 与接收序列至多有 $k$ 个点不一致。

用反证法证明不存在其他满足条件的候选多项式：假设存在两个**不同的**次数至多为 $d$ 的多项式 $P_1(x)$ 和 $P_2(x)$（$P_1 \not\equiv P_2$），它们各自最多只与接收序列在 $k$ 个节点上不一致。

定义各自与接收序列**不一致**的节点下标集合：
$$B_1 := \{i \in \{1,\dots,n\} \mid P_1(x_i) \neq y_i\}, \qquad B_2 := \{i \in \{1,\dots,n\} \mid P_2(x_i) \neq y_i\}.$$
由假设有 $|B_1| \le k$ 且 $|B_2| \le k$，因此并集大小满足
$$|B_1 \cup B_2| \le |B_1| + |B_2| \le 2k.$$
考察补集 $G := \{1, \dots, n\} \setminus (B_1 \cup B_2)$。对任意 $i \in G$，既有 $P_1(x_i) = y_i$ 又有 $P_2(x_i) = y_i$，从而 $P_1(x_i) = P_2(x_i)$。而集合 $G$ 的元素个数至少为：
$$|G| = n - |B_1 \cup B_2| \ge n - 2k \ge (d + 2k + 1) - 2k = d + 1.$$
定义差多项式 $H(x) := P_1(x) - P_2(x)$：
1. 因 $P_1, P_2$ 次数均至多为 $d$，故 $\deg H \le d$；
2. 对所有 $i \in G$ 均有 $H(x_i) = P_1(x_i) - P_2(x_i) = 0$，且 $x_1, \dots, x_n$ 两两互异，故 $H(x)$ 至少有 $d + 1$ 个互不相同的根。

根据代数基本事实，次数至多为 $d$ 的非零多项式至多只能有 $d$ 个不同的根。因此必有 $H(x) \equiv 0$，即 $P_1(x) \equiv P_2(x)$，与“两个不同多项式”的假设矛盾！故满足“与接收序列至多 $k$ 处不一致”的 $d$ 次多项式**唯一**，必为原始多项式 $P(x)$。

---

**第二部分：必要性证明（若 $n \le d + 2k$，则无法保证总是唯一确定）**
假设 $n \le d + 2k$（且 $n > d$，故 $k \ge 1$）。记 $m := n - d \le 2k$，并将这 $m$ 个后缀下标平分（或尽量均分）为两组：
$$S_1 = \{d+1, \dots, d + \lfloor m/2 \rfloor\}, \qquad S_2 = \{d + \lfloor m/2 \rfloor + 1, \dots, n\}.$$
注意 $|S_1| = \lfloor m/2 \rfloor \le k$，且 $|S_2| = \lceil m/2 \rceil \le k$（因为 $m \le 2k$）。

1. 任取一个 $d$ 次多项式 $P_1(x)$（例如 $P_1(x) = x^d$），再构造另一个**不同的** $d$ 次多项式 $P_2(x)$：
   $$P_2(x) := P_1(x) + c \prod_{j=1}^{d} (x - x_j),$$
   其中常数 $c \neq 0$（选取得使 $P_2$ 的 $x^d$ 项系数仍非零，从而 $P_2$ 也是严格 $d$ 次多项式；例如取 $c = 1$ 且 $P_1(x) = x^d$ 时 $P_2$ 首项系数为 $2 \neq 0$）。
2. 显然 $P_1(x_j) = P_2(x_j)$ 对前 $d$ 个点 $j = 1, \dots, d$ 全部成立，而在其余点上 $P_1(x_i) \neq P_2(x_i)$。
3. 构造如下接收序列 $\{(x_i, y_i)\}_{i=1}^n$：
   $$y_i := \begin{cases} P_1(x_i) = P_2(x_i), & i \in \{1, \dots, d\}, \\ P_1(x_i), & i \in S_1, \\ P_2(x_i), & i \in S_2. \end{cases}$$
4. 检验敌方篡改代价：
   - 若情报员原本发送的是 $P_1$，敌方只需篡改 $S_2$ 中的 $|S_2| \le k$ 个点（若需精确篡改 $k$ 个点，当 $|S_2| < k$ 时可在任意位置做同样对称配平，或理解为至多 $k$ 个点；若严格要求恰好篡改 $k$ 个点，只要在 $n \le d + 2k$ 下取 $P_1, P_2$ 在恰 $n - 2k \le d$ 个点相等、并在剩余 $2k$ 个点中各取 $k$ 个给 $P_1$ 与 $P_2$，此时 $P_1$ 与 $P_2$ 恰均差 $k$ 个点！）。
   - 更精确的“恰好 $k$ 点篡改”构造：当 $n \le d + 2k$ 时，若 $n \ge 2k$，任选前 $r := n - 2k \le d$ 个点 $x_1, \dots, x_r$，令 $P_2(x) = P_1(x) + (x-x_1)\cdots(x-x_r)\cdot q(x)$，其中 $\deg q = d - r$ 且 $q$ 在 $x_{r+1}, \dots, x_n$ 上均不为零；令 $y_i = P_1(x_i)$（$i \le r + k$）且 $y_i = P_2(x_i)$（$i > r + k$）。则 $P_1$ 与接收序列**恰好**在后 $k$ 个点不同，$P_2$ 与接收序列**恰好**在中间 $k$ 个点不同！（若 $n < 2k$，则 $k > n/2$，敌方把一半以上点全改成任意其他 $d$ 次多项式即可造成歧义。）

因此，无论总部采用何种解码算法，收到该序列后都无法分辨原始消息是 $P_1$ 还是 $P_2$。综合充分性与必要性，必须满足 $n \ge d + 2k + 1$。 $\blacksquare$
:::

::: variant [期末高频变式] H4 问题 #2 如果改一改怎么考？
1. **改问具体解码算法（Berlekamp–Welch）**：给出具体小参数（如 $d=1, k=1, n=4$ 在 $\mathbb{F}_7$ 上收到 4 个点），要求写出 $Q(x)=q_0+q_1 x+q_2 x^2$ 与 $E(x)=x+e_0$ 满足的 4 个线性方程，解出 $(Q, E)$ 并用多项式长除法算出 $P(x)=Q(x)/E(x)$！
2. **改问列表解码（List Decoding）**：如果错误数 $k$ 略超 $(n-d-1)/2$（无法保证唯一解码），能不能退而求其次输出一个**包含真解的短候选列表**？（对应 Sudan / Guruswami–Sudan 算法，只需把一元插值推广到二元多项式 $Q(x, y) = 0$！）
:::

---

<div class="part-label">PART 3 · 实数世界的陷阱：插值误差与 Runge 现象</div>

## 2.5 拉格朗日插值余项定理：误差拆成两半 <Src p="L2 P33–36, P46; L3 P4–6" />

在有限域上，只要横坐标两两互异，选哪组节点在代数上完全等价。可一旦回到实数轴 $\mathbb{R}$，我们用次数 $\le n-1$ 的插值多项式 $P_f$ 去逼近一个真实的光滑函数 $f$，哪怕在所有节点上 $P_f(x_i) = f(x_i)$ 误差为 $0$，**节点与节点之间依然可能偏离得离谱** <Src p="L2 P33" />。

究竟偏离了多远？下面这条和泰勒余项血脉相连的误差公式，把误差干干净净拆成了“老天给的函数难度”与“我们自己选的节点几何”两半：

::: def 拉格朗日插值余项定理 @L2 P34, P46; L3 P4–5
设 $f$ 在包含 $x, x_1, \dots, x_n$ 的闭区间上 $n$ 阶连续可导，$P_f$ 是 $f$ 在互异节点 $x_1, \dots, x_n$ 上的次数 $< n$ 插值多项式，记**节点多项式**<span class="en">Nodal Polynomial</span>为
$$\omega_n(t) := \prod_{j=1}^n (t - x_j).$$
则对每个 $x$，存在位于 $x, x_1, \dots, x_n$ 所张成最小区间内的某点 $\xi_x$，使得
$$f(x) - P_f(x) = \frac{f^{(n)}(\xi_x)}{n!}\, \omega_n(x) = \frac{f^{(n)}(\xi_x)}{n!} \prod_{j=1}^n (x - x_j).$$

- **三步构造证明（反复 Rolle 定理）**<Src p="L2 P46; L3 P4" />：当 $x$ 是节点时两端均为 $0$ 显然成立。固定非节点 $x$，令常数 $\lambda := \frac{f(x)-P_f(x)}{\omega_n(x)}$，构造辅助函数
  $$\phi(t) := f(t) - P_f(t) - \lambda \omega_n(t).$$
  1. 检验零点：$\phi(x_1) = \dots = \phi(x_n) = 0$，且由 $\lambda$ 的定义也有 $\phi(x) = 0$，故 $\phi$ 共有 **$n+1$ 个互异零点**。
  2. 反复应用 Rolle 定理 $n$ 次：$\phi'$ 至少有 $n$ 个零点，$\phi''$ 至少有 $n-1$ 个零点……直至 $\phi^{(n)}$ 在最小张成区间内至少存在一个零点 $\xi_x$，满足 $\phi^{(n)}(\xi_x) = 0$。
  3. 求导结算：因为 $\deg P_f \le n-1$，故 $P_f^{(n)} \equiv 0$；又 $\omega_n(t) = t^n + \text{低次项}$ 首一，故 $\omega_n^{(n)} \equiv n!$。于是 $0 = \phi^{(n)}(\xi_x) = f^{(n)}(\xi_x) - \lambda n!$，代回 $\lambda$ 即得证！
:::

### 从误差公式到节点优化的“极小极大”问题 <Src p="L3 P5–6" />

通过仿射变换先把一般有限区间 $[a,b]$ 归一化到标准区间 $[-1, 1]$。考虑所有 $n$ 阶导数有界的函数类 $\mathcal{F}_M := \{f \in C^n[-1,1] : \max_{x \in [-1,1]} |f^{(n)}(x)| \le M\}$。对固定节点，余项公式给出最坏情形误差的**精确紧界**：
$$\sup_{f \in \mathcal{F}_M} \max_{x \in [-1,1]} |f(x) - P_f(x)| = \frac{M}{n!} \max_{x \in [-1,1]} |\omega_n(x)|.$$
（上界来自余项公式；取 $f(x) = \frac{M}{n!}x^n \in \mathcal{F}_M$，因 $f - P_f$ 首项为 $\frac{M}{n!}x^n$ 且在 $n$ 个节点全为零，故恰好有 $f(x) - P_f(x) \equiv \frac{M}{n!}\omega_n(x)$，**精准取等**！）

于是，**“怎么选插值节点才最稳？”**彻底蜕变成一个极其干净的**极小极大**<span class="en">Minimax</span>优化问题：
$$\min_{x_1, \dots, x_n \in [-1,1]} \max_{x \in [-1,1]} \left|\prod_{j=1}^n (x - x_j)\right|.$$
更妙的是，我们可以先把可行域**放松**<span class="en">Relaxation</span>为**所有首一 $n$ 次多项式** $\min_{\deg p = n,\, [x^n]p = 1} \max_{x \in [-1,1]} |p(x)|$——如果放松问题的最优解恰好拥有 $n$ 个落在 $[-1, 1]$ 内的互异实根，那这层放松就自动收紧，一次性同时给出最优值与最优节点 <Src p="L3 P6" />！

## 2.6 等距节点的灾难：Runge 现象与 Bernstein 的启示 <Src p="L2 P35, P49–55; L3 P3, P7, P19, P21" />

直觉上最自然的选择是**等距节点**<span class="en">Equidistant Nodes</span>，但结果却令人大跌眼镜：对光滑得不能再光滑的钟形函数 $f(x) = \frac{1}{1+25x^2}$，在 $[-1, 1]$ 上取 11 个等距节点做 10 次插值，中间拟合得不错，**两端却像脱缰野马般剧烈振荡（最大误差高达 $1.92$），而且节点取得越多，边界振荡越往无穷大爆炸！** 这就是著名的 **Runge 现象**<span class="en">Runge Phenomenon</span>。

<FigGrid>
  <Fig src="/img/m2/l03-p07-omega-equidistant.jpg" cap="罪魁祸首：11 个等距节点的 |ω₁₁(x)| 在中间几乎贴地，却在 ±1 边界附近飙出极高的尖峰" p="L3 P7" />
  <Fig src="/img/m2/l03-p19-runge-compare.jpg" cap="同样 11 个节点插值 Runge 函数：等距节点边界误差高达 1.92，换成 Chebyshev 节点立刻骤降至 0.11" p="L3 P19" />
</FigGrid>

原因在左图一目了然：当 $x$ 站在 $[-1, 1]$ 中央时，它离左右两边的节点距离都很短，乘积 $|\omega_n(x)| = \prod |x-x_j|$ 极小；可当 $x$ 走到靠近 $+1$ 的边界时，几乎所有节点都远远甩在它的左手边，距离因子动辄大于 $1$，连乘之下在边界炸出冲天尖峰！想要把最高的尖峰压下来，**必须把节点往 $[-1, 1]$ 的两端加密**！

::: prin [澄清误区] Runge 现象不是“等距采样”的错，而是“强制过点”的错！ @L2 P49–55; L3 P21
**Weierstrass 逼近定理**承诺：闭区间 $[0,1]$ 上**任何**连续函数 $f$ 都可以被多项式任意一致逼近。Bernstein (1912) 给出了一个只用**等距采样值** $f(k/n)$ 的概率构造证明：固定 $x \in [0,1]$，设随机变量 $K \sim \mathrm{Bin}(n, x)$（做 $n$ 次成功概率为 $x$ 的抛硬币试验），定义 **Bernstein 多项式**<span class="en">Bernstein Polynomial</span>：
$$B_n f(x) := \mathbb{E}\!\left[f\!\left(\frac{K}{n}\right)\right] = \sum_{k=0}^n f\!\left(\frac{k}{n}\right)\binom{n}{k}x^k(1-x)^{n-k}.$$
由于 $\mathbb{E}[K/n] = x$ 且 $\mathrm{Var}(K/n) = \frac{x(1-x)}{n} \le \frac{1}{4n}$，由概率论 Chebyshev 不等式与连续模 $\omega_f(\varepsilon) := \sup_{|u-v|\le\varepsilon}|f(u)-f(v)|$ 立得定量误差界：
$$|f(x) - B_n f(x)| \le \omega_f(\varepsilon) + \frac{\|f\|_\infty}{2n\varepsilon^2} \xrightarrow{n\to\infty} 0 \quad (\text{一致收敛！}).$$
秘密在于：$B_n f$ **一般并不强行穿过内部采样点**（$B_n f(j/n) \neq f(j/n)$），它只是对等距样本做柔和的加权平均，因而彻底避开了 Runge 振荡！
:::

自己动手在下面的交互实验室里拉动节点数 $n$，亲眼看看等距节点在 Runge 函数和 $|x|$ 上如何越来越失控，而 Chebyshev 节点怎样把 $|\omega_n(x)|$ 死死压平在 $2^{1-n}$ 的天花板之下！

<M2RungeChebyshevLab />

---

<div class="part-label">PART 4 · Chebyshev 多项式：圆周投影与极小极大最优</div>

## 2.7 单位圆等角投影：$T_n(\cos\theta) = \cos(n\theta)$ <Src p="L3 P8–12" />

既然节点应该“中间疏、两端密”，什么样的分布规律最优雅？把视线从一维线段 $[-1, 1]$ 抬高到二维平面——**画一个单位上半圆，在圆弧上按角度严格等距地打点，再垂直投影到水平直径 $[-1, 1]$ 上！**

靠近圆顶（$\theta \approx \pi/2$）的弧段几乎水平，投影下来节点稀疏；靠近左右两端（$\theta \approx 0, \pi$）的弧段几乎竖直，投影下来节点自然紧紧挤向 $\pm 1$！这就是 **Chebyshev 多项式**<span class="en">Chebyshev Polynomial</span>与 **Chebyshev 节点**的诞生瞬间。先看下面这支 **11 秒几何微动画**，亲眼目睹圆周匀速旋转如何扫出等幅交错波：

<ManimPlayer
  src="/media/m2/m2-chebyshev-projection.mp4"
  poster="/media/m2/m2-chebyshev-projection-poster.jpg"
  title="单位圆等角投影如何生成 Chebyshev 多项式 T₅(cos θ) = cos(5θ) 及其等幅交错极值"
  caption="左图点 P(θ) 沿上半圆匀速旋转，投影到实轴得 x = cos θ（靠近 ±1 自动加密）；右图同步描出 y = cos(5θ)，在 [-1, 1] 上精准交错触碰 ±1 包络线 6 次。"
/>

<FigGrid>
  <Fig src="/img/m2/l03-p08-cheb-circle.jpg" cap="角度等距 θᵢ = (2i−1)π/(2n) 投影到实轴：靠近 0 和 π 的点自然向 ±1 边界聚集" p="L3 P8" />
  <Fig src="/img/m2/l03-p09-t6-wave.jpg" cap="换元 x = cos θ 把周期余弦波 cos(6θ) 压缩进 [-1,1]，形成 6 次多项式 T₆(x)" p="L3 P9" />
</FigGrid>

::: def Chebyshev 多项式：定义、递推与两套余弦点 @L3 P9–13
对 $x \in [-1, 1]$，令 $x = \cos\theta$（$\theta = \arccos x \in [0, \pi]$），定义 $n$ 阶（第一类）**Chebyshev 多项式**：
$$T_n(x) := \cos(n\theta) = \cos(n\arccos x), \qquad n = 0, 1, 2, \dots$$

1. **三项递推与多项式结构**：由和差化积 $\cos((n+1)\theta) + \cos((n-1)\theta) = 2\cos\theta\cos(n\theta)$，立得
   $$T_0(x) = 1, \qquad T_1(x) = x, \qquad T_{n+1}(x) = 2x\, T_n(x) - T_{n-1}(x) \quad (n \ge 1).$$
   由此对 $n$ 归纳立知：$T_n(x)$ 是严格的 $n$ 次实系数多项式，且当 $n \ge 1$ 时**首项系数为 $[x^n]T_n = 2^{n-1}$**（如 $T_2 = 2x^2-1,\; T_3 = 4x^3-3x,\; T_4 = 8x^4-8x^2+1$）。
2. **等振荡性质**<span class="en">Equioscillation</span>：在 $[-1,1]$ 上 $|T_n(x)| \le 1$ 恒成立，且 $T_n(\pm 1) = (\pm 1)^n$。
3. **两套核心余弦点**：
   - **$n$ 个零点（构造最优插值节点）**：令 $\cos(n\theta) = 0 \implies$
     $$x_i = \cos\!\left(\frac{(2i-1)\pi}{2n}\right), \qquad i = 1, 2, \dots, n.$$
   - **$n+1$ 个极值点（最优性证书 Certificate）**：令 $n\theta = k\pi \implies$
     $$y_k = \cos\!\left(\frac{k\pi}{n}\right), \qquad k = 0, 1, \dots, n, \qquad T_n(y_k) = (-1)^k.$$
:::

<FigGrid>
  <Fig src="/img/m2/l03-p11-equioscillation.jpg" cap="等振荡（Equioscillation）：所有 n+1 个极值点交替触碰 +1 与 −1，绝不浪费一丝高度" p="L3 P11" />
  <Fig src="/img/m2/l03-p15-minimax-cert.jpg" cap="极小极大定理反证法核心：任何更矮的首一多项式 p 必在每对相邻极值点之间与 ̂Tₙ 交叉一次" p="L3 P15" />
</FigGrid>

## 2.8 Chebyshev 极小极大定理与 Lebesgue 常数 <Src p="L3 P13–18, P22, P34–36" />

为了送进首一 $n$ 次多项式的可行域，把 $T_n$ 除以首项系数 $2^{n-1}$，定义**首一 Chebyshev 多项式** $\hat{T}_n(x) := 2^{1-n} T_n(x)$。缩放不改变零点，故 $\hat{T}_n(x) = \prod_{i=1}^n (x - x_i)$ 正是 Chebyshev 节点对应的节点多项式，其最大振幅为 $\max_{x\in[-1,1]}|\hat{T}_n(x)| = 2^{1-n}$。

::: exam [极小极大定理] 没有任何首一 $n$ 次多项式能比 $\hat{T}_n$ 更矮！ @L3 P14–18
对任意首一 $n$ 次多项式 $p_n(x) = x^n + \sum_{j=0}^{n-1} c_j x^j$，均有
$$\max_{x \in [-1,1]} |p_n(x)| \ge 2^{1-n},$$
且等号当且仅当 $p_n \equiv \hat{T}_n$ 时成立。

**反证法（次数限制零点数 + 交替极值强迫零点）**：
反设存在首一 $n$ 次多项式 $p_n$ 严格更矮，即对一切 $x \in [-1, 1]$ 有 $|p_n(x)| < 2^{1-n}$。令差多项式
$$r(x) := p_n(x) - \hat{T}_n(x).$$
1. **符号交替强迫 $n$ 个零点**：在 $n+1$ 个极值点 $y_k = \cos(k\pi/n)$（$k=0,\dots,n$）上，$\hat{T}_n(y_k) = (-1)^k 2^{1-n}$，而 $|p_n(y_k)| < 2^{1-n}$，故 $r(y_k)$ 的符号严格由 $-\hat{T}_n(y_k)$ 主导：
   $$\mathrm{sgn}\bigl(r(y_k)\bigr) = -(-1)^k, \qquad k = 0, 1, \dots, n.$$
   由连续函数介值定理，在每对相邻极值点 $(y_{k+1}, y_k)$ 之间，$r$ 至少有一个零点，于是 $r$ 至少有 **$n$ 个互异实根**！
2. **首项抵消限制次数**：$p_n$ 与 $\hat{T}_n$ 都是首一 $n$ 次多项式，相减后 $x^n$ 项抵消，$\deg r \le n-1$。
3. **矛盾**：若 $r \equiv 0$ 则 $p_n = \hat{T}_n$，最大振幅为 $2^{1-n}$ 矛盾；若 $r \not\equiv 0$ 则次数 $\le n-1$ 却有至少 $n$ 个不同根，仍然矛盾！故 $\hat{T}_n$ 全局唯一最优！ $\blacksquare$
:::

<Fig src="/img/m2/l03-p18-omega-compare.jpg" cap="等距节点 vs Chebyshev 节点的 |ω₁₁(x)| 对比：把边缘冲天峰平均摊开后，最坏误差骤降一个数量级以上" p="L3 P18" size="md" />

### 推广到任意区间 $[a,b]$ 与不要求光滑的 Lebesgue 常数界 <Src p="L3 P22, P34–36" />

1. **一般区间 $[a, b]$ 的仿射缩放**<Src p="L3 P34" />：令 $x = \frac{a+b}{2} + \frac{b-a}{2}t$（$t \in [-1, 1]$），则 $\prod_{j=1}^n (x - x_j) = \left(\frac{b-a}{2}\right)^n \prod_{j=1}^n (t - t_j)$。搬回 $[a, b]$ 的 Chebyshev 节点 $x_j = \frac{a+b}{2} + \frac{b-a}{2}\cos\frac{(2j-1)\pi}{2n}$ 依然最优，最小节点误差因子为
   $$\max_{x \in [a,b]} |\omega_n(x)| = \left(\frac{b-a}{2}\right)^n 2^{1-n} = \frac{(b-a)^n}{2^{2n-1}}.$$
2. **即便 $f$ 不可导，Chebyshev 插值也只比“理论上最佳一致逼近”差 $O(\log n)$！**<Src p="L3 P22, P35–36" />
   定义次数 $< n$ 的最佳一致逼近误差 $E_{n-1}(f) := \min_{\deg p < n} \|f - p\|_\infty$，以及只依赖节点位置的 **Lebesgue 常数**<span class="en">Lebesgue Constant</span>：
   $$\Lambda_n := \max_{x \in [-1,1]} \sum_{j=1}^n |L_j(x)|.$$
   它衡量插值算子 $I_n$ 对函数误差或测量噪声的最大放大倍数（$\|I_n g\|_\infty \le \Lambda_n \|g\|_\infty$）。因为插值对任何 $p \in \mathcal{P}_{<n}$ 保持不变（$I_n p = p$），对最佳一致逼近多项式 $p^*$ 有：
   $$\|f - I_n f\|_\infty = \|(f - p^*) - I_n(f - p^*)\|_\infty \le (1 + \Lambda_n)\|f - p^*\|_\infty = (1 + \Lambda_n)E_{n-1}(f).$$
   - **等距节点**：$\Lambda_n$ 随 $n$ **指数爆炸**（$\sim \frac{2^n}{e n \ln n}$），稍有误差即毁灭性放大；
   - **Chebyshev 节点**：$\Lambda_n = \frac{2}{\pi}\ln n + O(1) = O(\log n)$（即便 $n = 1000$，放大因子也才约 $5$ 倍！），因此 Chebyshev 插值几乎免费拿到了近乎理论极限的逼近精度！

---

::: hw [Homework #2 · 问题 #3] Chebyshev 多项式换基矩阵、线性张成与带权正交基 {#hw2-q3}
**原题**：考虑切比雪夫多项式 $T_n(x) = \cos(n \arccos x),\; n \in \mathbb{Z}_{\ge 0}$。对于多项式集合 $S$，令 $\mathrm{span}(S)$ 表示所有能够通过 $S$ 中的多项式进行有限次线性组合之后得到的多项式的集合。
1. 对于任意整数 $n \ge 0$，请构造矩阵 $A \in \mathbb{R}^{(n+1)\times(n+1)}$，使得 $A\mathbf{x} = \mathbf{t}$，其中 $\mathbf{x} = [1,\, x,\, x^2,\, \dots,\, x^n]^\top$，$\mathbf{t} = [T_0(x),\, T_1(x),\, T_2(x),\, \dots,\, T_n(x)]^\top$（不必写出 $A$ 的精确形式，只需给出构造方法）。
2. 证明对于任意整数 $n \ge 0$ 都有，$\mathrm{span}\{T_i(x)\}_{i=0}^n = \mathrm{span}\{x^i\}_{i=0}^n$。
3. 证明 $\{T_i(x)\}_{i=0}^\infty$ 在内积
   $$\langle f, g \rangle := \int_{-1}^1 \frac{f(x)g(x)}{\sqrt{1-x^2}}\,dx$$
   的意义下构成多项式的一组正交基，换言之，任意一个多项式可以通过 $T_n(x)$ 的线性组合表示出来，并且对于 $i \neq j$，$T_i(x)$ 与 $T_j(x)$ 是正交的。

---

#### 直观破题
- **第 (1) 问**：矩阵 $A$ 的第 $k$ 行其实就是把 $T_k(x)$ 按单项式 $1, x, \dots, x^n$ 展开后的系数行向量！由于 $T_{k+1}(x) = 2x\, T_k(x) - T_{k-1}(x)$，乘以 $x$ 在系数行向量里等价于**把整行向右平移一格**！于是每一行都可以由前两行“右移乘 2 再减上上行”递归填出来，天然是一个**对角元全正的下三角矩阵**！
- **第 (2) 问**：下三角矩阵的对角元正是各阶 $T_k(x)$ 的首项系数：$1, 1, 2, 4, \dots, 2^{k-1}$，全都不为 $0$！因此 $\det(A) \neq 0$，$A$ 可逆——既能用 $\mathbf{x}$ 线性表出 $\mathbf{t} = A\mathbf{x}$，也能反过来用 $\mathbf{t}$ 线性表出 $\mathbf{x} = A^{-1}\mathbf{t}$，两者张成的线性空间必然完全重合（对应 `L3 P37`）！
- **第 (3) 问**：权函数 $\frac{1}{\sqrt{1-x^2}}$ 看着吓人，其实它就是换元 $x = \cos\theta$ 的 **Jacobian 魔术贴**——$dx = -\sin\theta\,d\theta$，分母 $\sqrt{1-\cos^2\theta} = \sin\theta$ 与分子完美约掉！整道积分瞬间坍缩为最熟悉的傅里叶余弦积分 $\int_0^\pi \cos(i\theta)\cos(j\theta)\,d\theta = 0$（$i \neq j$）！

---

#### 满分严谨解答

**第 1 问解答（构造换基矩阵 $A \in \mathbb{R}^{(n+1)\times(n+1)}$）：**
先由定义推导三项递推公式：令 $x = \cos\theta$（$\theta \in [0, \pi]$），显然 $T_0(x) = \cos 0 = 1$，$T_1(x) = \cos\theta = x$。对任意 $k \ge 1$，利用三角恒等式 $\cos((k+1)\theta) + \cos((k-1)\theta) = 2\cos\theta\cos(k\theta)$，得
$$T_{k+1}(x) = 2x\, T_k(x) - T_{k-1}(x).$$

将矩阵 $A$ 的行、列下标均从 $0$ 编号到 $n$（记第 $k$ 行为 $A_{k,0}, A_{k,1}, \dots, A_{k,n}$，满足 $T_k(x) = \sum_{j=0}^n A_{k,j} x^j$）。按如下递推规则逐行构造 $A$：
1. **初始行（$k=0$ 与 $k=1$）**：
   - 第 $0$ 行：$A_{0,0} = 1$，其余元素 $A_{0,j} = 0$（$1 \le j \le n$）；
   - 若 $n \ge 1$，第 $1$ 行：$A_{1,1} = 1$，其余元素 $A_{1,j} = 0$（$j \neq 1$）。
2. **递推填行（对 $k = 1, 2, \dots, n-1$，由第 $k$ 行与第 $k-1$ 行生成第 $k+1$ 行）**：
   因为 $T_{k+1}(x) = 2x\sum_{j=0}^n A_{k,j}x^j - \sum_{j=0}^n A_{k-1,j}x^j$（注意归纳可知当 $j > k$ 时 $A_{k,j}=0$，右移不会越界），对比 $x^j$ 系数令：
   $$A_{k+1, 0} = -A_{k-1, 0}, \qquad A_{k+1, j} = 2 A_{k, j-1} - A_{k-1, j} \quad (1 \le j \le n).$$

由数学归纳法即验证对所有 $0 \le k \le n$ 均有 $(A\mathbf{x})_k = \sum_{j=0}^n A_{k,j}x^j = T_k(x)$，即 $A\mathbf{x} = \mathbf{t}$。
（例：$n=3$ 时，$A = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ -1 & 0 & 2 & 0 \\ 0 & -3 & 0 & 4 \end{pmatrix}$。）

---

**第 2 问证明（$\mathrm{span}\{T_i(x)\}_{i=0}^n = \mathrm{span}\{x^i\}_{i=0}^n$）：**
由第 1 问的递推构造，对 $k = 0, 1, \dots, n$ 施以数学归纳法容易验证矩阵 $A$ 是**下三角矩阵**，且其主对角元为：
$$A_{0,0} = 1, \qquad A_{k,k} = 2^{k-1} \quad (1 \le k \le n), \qquad A_{k,j} = 0 \quad (\forall j > k).$$
- 归纳验证：$k=0$ 时 $A_{0,0}=1$，$k=1$ 时 $A_{1,1}=1=2^0$ 且上三角全零；假设对 $\le k$ 成立，则对 $j > k+1$ 有 $A_{k+1,j} = 2A_{k,j-1} - A_{k-1,j} = 0 - 0 = 0$，且对角元 $A_{k+1,k+1} = 2A_{k,k} - A_{k-1,k+1} = 2 \cdot 2^{k-1} - 0 = 2^k$。

因此下三角矩阵 $A$ 的行列式为对角元之积：
$$\det(A) = 1 \cdot \prod_{k=1}^n 2^{k-1} = 2^{\frac{n(n-1)}{2}} \neq 0,$$
故 $A$ 是可逆矩阵！于是同时拥有两方向的线性表出关系：
1. 由 $\mathbf{t} = A\mathbf{x}$ 可知每个 $T_i(x)$（$0 \le i \le n$）都是 $\{1, x, \dots, x^n\}$ 的线性组合，故 $\mathrm{span}\{T_i(x)\}_{i=0}^n \subseteq \mathrm{span}\{x^i\}_{i=0}^n$；
2. 两边左乘 $A^{-1}$ 得 $\mathbf{x} = A^{-1}\mathbf{t}$，可知每个 $x^i$（$0 \le i \le n$）也都是 $\{T_0(x), \dots, T_n(x)\}$ 的线性组合，故 $\mathrm{span}\{x^i\}_{i=0}^n \subseteq \mathrm{span}\{T_i(x)\}_{i=0}^n$。

综上，对任意整数 $n \ge 0$ 均有 $\mathrm{span}\{T_i(x)\}_{i=0}^n = \mathrm{span}\{x^i\}_{i=0}^n$。

---

**第 3 问证明（$\{T_i(x)\}_{i=0}^\infty$ 在加权内积下构成多项式的正交基）：**
需验证“完备张成性”与“两两正交性”两点：
1. **张成所有多项式（线性组合表出性）**：任意实多项式 $p(x)$ 必有有限次数 $n = \deg p \ge 0$，故 $p(x) \in \mathrm{span}\{x^i\}_{i=0}^n$。由第 2 问可知 $p(x) \in \mathrm{span}\{T_i(x)\}_{i=0}^n$，即任意多项式均可写成有限个 $T_i(x)$ 的线性组合（且由 $A$ 可逆知表示唯一，说明 $\{T_i\}_{i=0}^\infty$ 线性无关）。
2. **正交性验证（$i \neq j$）**：对任意非负整数 $i, j$，作变量代换 $x = \cos\theta$（$\theta \in [0, \pi]$），则 $dx = -\sin\theta\,d\theta$，且在 $(0, \pi)$ 上 $\sqrt{1-x^2} = \sin\theta > 0$，故积分化为：
   $$\langle T_i, T_j \rangle = \int_{-1}^1 \frac{\cos(i\arccos x)\cos(j\arccos x)}{\sqrt{1-x^2}}\,dx = \int_{\pi}^0 \frac{\cos(i\theta)\cos(j\theta)}{\sin\theta}(-\sin\theta\,d\theta) = \int_0^\pi \cos(i\theta)\cos(j\theta)\,d\theta.$$
   利用积化和差公式 $\cos(i\theta)\cos(j\theta) = \frac{1}{2}\bigl[\cos((i+j)\theta) + \cos((i-j)\theta)\bigr]$：
   - 当 $i \neq j$ 时，$i + j \ge 1$ 且 $i - j \neq 0$ 均为非零整数，故：
     $$\langle T_i, T_j \rangle = \frac{1}{2}\left[\frac{\sin((i+j)\theta)}{i+j} + \frac{\sin((i-j)\theta)}{i-j}\right]_0^\pi = 0.$$
   - （附注：当 $i = j = 0$ 时 $\langle T_0, T_0 \rangle = \int_0^\pi 1\,d\theta = \pi$；当 $i = j \ge 1$ 时 $\langle T_i, T_i \rangle = \int_0^\pi \frac{1+\cos(2i\theta)}{2}\,d\theta = \frac{\pi}{2} > 0$，故每个基向量均非零！）

综上，$\{T_i(x)\}_{i=0}^\infty$ 在给定加权内积下构成多项式空间的一组正交基。 $\blacksquare$
:::

::: variant [期末高频变式] H2 问题 #3 如果改一改怎么考？
1. **改问“离散正交性”**：在 $N$ 个 Chebyshev 节点 $x_k = \cos\frac{(2k-1)\pi}{2N}$ 上，证明对 $0 \le i, j < N$ 离散求和 $\sum_{k=1}^N T_i(x_k)T_j(x_k) = 0$（$i \neq j$）——这正是快速离散余弦变换（DCT）与 Chebyshev 级数插值系数一步算出的代数基础！
2. **改问奇偶性**：由 $A$ 的递推式容易看出 $T_{2m}(x)$ 只含偶次幂、$T_{2m+1}(x)$ 只含奇次幂，矩阵 $A$ 呈“棋盘格零元”结构。
:::

---

### 最优一致逼近的几何直觉与 Chebyshev 导数爆表（直击 H4 Q1）

现在看本模块最硬核的一道综合母题 **Homework #4 问题 #1**：
- **前半问**让你不用插值，直接在无穷范数下找一条直线 $P_1(x) = ax+b$ 把 V 字形的 $f(x) = |x|$ 在 $[-1,1]$ 上包进最窄的走廊里；
- **后半问**让你证明 Chebyshev 多项式虽在 $[-1, 1]$ 上个头只有 $1$（$\|T_n\|_\infty = 1$），但它在端点 $x = \pm 1$ 处的**斜率竟然暴涨到 $n^2$**（Markov 兄弟不等式的极端取等者！）。

先在下面的交互实验室里亲手拖动 $a$ 和 $b$，感受一下为什么任何 $a \neq 0$ 或 $b \neq \frac{1}{2}$ 都会立刻把误差撑破 $0.5$！

<M2AbsLinearApproxLab />

::: hw [Homework #4 · 问题 #1] $|x|$ 的最优线性一致逼近与 $\|T_n'\|_\infty = n^2$ 严格证明 {#hw4-q1}
**原题**：
1. 请给出函数 $f(x) = |x|$ 在区间 $[-1, 1]$ 上无穷范数意义下的最优线性近似多项式 $P_1(x) = ax + b$，即寻找 $a, b$ 最小化 $\sup_{x \in [-1,1]} \bigl||x| - (ax + b)\bigr|$，并论证为何它是最优的。
2. 回顾切比雪夫多项式定义 $T_n(x) := \cos(n \arccos x)$，其中 $x \in [-1, 1]$。请严格证明：切比雪夫多项式 $T_n(x)$ 在区间 $[-1, 1]$ 上的一阶导数的最大绝对值恰好为 $n^2$。即证明：
   $$\|T_n'\|_\infty = \max_{x \in [-1,1]} |T_n'(x)| = n^2$$
   *HINT*：利用 $\theta = \arccos x$ 考察内点 $(-1, 1)$ 处的导数上界，然后单独利用洛必达法则或极限计算端点 $x \to \pm 1$ 处的导数值。这一性质在数值分析中非常重要，它揭示了高次多项式在边界处可能出现剧烈的振荡或极大的斜率。事实上多项式中的最坏情况正是切比雪夫多项式。

---

#### 直观破题
- **第 (1) 问**：$f(x) = |x|$ 是对称的 V 字形，把一条直线塞进 V 字形里使最大竖直距离最小，直觉告诉你应该**水平放在半山腰 $P_1(x) = \frac{1}{2}$**（最大误差恰好是 $\frac{1}{2}$，在 $x=-1, 0, 1$ 三点交替取得 $+0.5, -0.5, +0.5$）！
  怎么写出滴水不漏、不依赖任何未教高级定理的初等证明？只需**三行不等式**！盯死三个测试点 $x = -1, 0, 1$：对任意 $a, b \in \mathbb{R}$，最大误差 $E(a,b)$ 必然同时大等于 $|e(-1)| = |1+a-b|$、$|e(0)| = |b|$ 与 $|e(1)| = |1-a-b|$。把它们一加一消，参数 $a$ 和 $b$ 神奇地全消掉了：
  $$2 = (1+a-b) + (1-a-b) + 2b \le |1+a-b| + |1-a-b| + 2|b| \le 4 E(a,b) \implies E(a,b) \ge \frac{1}{2}！$$
  再检查取等条件，连**唯一性**（必有 $a=0, b=\frac{1}{2}$）都一并秒杀！
- **第 (2) 问**：为什么 $T_n(x)$ 在端点斜率是 $n^2$ 而不是 $n$？链式法则一目了然：
  $$T_n'(\cos\theta) = \frac{d\cos(n\theta)/d\theta}{d\cos\theta/d\theta} = \frac{n\sin(n\theta)}{\sin\theta}.$$
  当 $\theta \to 0$（即 $x \to 1$）时，角速度带来的分子 $n\sin(n\theta) \sim n^2\theta$，投影变慢带来的分母 $\sin\theta \sim \theta$，两者一除正好飙出 $n^2$！而内点全部不超过 $n^2$ 的严格证明，只需用数学归纳法证一个无比经典的小不等式：$|\sin(n\theta)| \le n|\sin\theta|$！

---

#### 满分严谨解答

**第 1 问解答（$|x|$ 在 $[-1, 1]$ 上的最优线性一致逼近）：**
最优线性近似多项式为常数函数（$a = 0,\; b = \frac{1}{2}$）：
$$P_1^*(x) = \frac{1}{2}, \qquad \text{最小一致误差为 } \frac{1}{2}.$$

**严格证明（下界 + 可达 + 唯一性）**：
记 $E(a, b) := \sup_{x \in [-1,1]} \bigl||x| - (ax + b)\bigr|$（由于连续函数在紧区间 $[-1,1]$ 上可达最大值，$\sup$ 即 $\max$）。

1. **证明 $P_1^*(x) = \frac{1}{2}$ 达到误差 $\frac{1}{2}$**：
   当 $a = 0,\; b = \frac{1}{2}$ 时，对任意 $x \in [-1, 1]$ 有 $|x| \in [0, 1]$，故 $|x| - \frac{1}{2} \in \left[-\frac{1}{2}, \frac{1}{2}\right]$，从而
   $$E\!\left(0, \frac{1}{2}\right) = \max_{x \in [-1,1]} \left||x| - \frac{1}{2}\right| = \frac{1}{2}$$
   （在 $x = -1, 0, 1$ 三点分别取得误差 $+\frac{1}{2}, -\frac{1}{2}, +\frac{1}{2}$）。

2. **证明任意 $a, b \in \mathbb{R}$ 均有 $E(a, b) \ge \frac{1}{2}$**：
   考察三个特殊点 $x = -1, 0, 1 \in [-1, 1]$ 处的误差绝对值，必有：
   $$|1 + a - b| \le E(a,b), \qquad |-b| = |b| \le E(a,b), \qquad |1 - a - b| \le E(a,b).$$
   利用三角不等式消去 $a$ 和 $b$：
   $$2 = \bigl|(1 + a - b) + (1 - a - b) + 2b\bigr| \le |1 + a - b| + |1 - a - b| + 2|b| \le E(a,b) + E(a,b) + 2E(a,b) = 4E(a,b).$$
   两边除以 $4$ 即得普遍下界：
   $$E(a, b) \ge \frac{1}{2}.$$

3. **唯一性论证**：
   若某对 $(a, b)$ 取到等号 $E(a, b) = \frac{1}{2}$，则上述每一步不等式均须取等：
   - 首先要求 $|b| = \frac{1}{2}$，且三角不等式中 $1+a-b$、$1-a-b$、$2b$ 三项同号（且和为 $+2 > 0$，故全非负）；
   - 因此必有 $b = +\frac{1}{2}$；
   - 进而 $1 + a - \frac{1}{2} = \frac{1}{2} + a \le \frac{1}{2}$ 且 $1 - a - \frac{1}{2} = \frac{1}{2} - a \le \frac{1}{2}$，立刻推出 $a \le 0$ 且 $a \ge 0$，即 $a = 0$。

故 $P_1^*(x) = \frac{1}{2}$ 是 $[-1, 1]$ 上无穷范数意义下**唯一**的最优线性逼近多项式。 $\blacksquare$

---

**第 2 问证明（$\|T_n'\|_\infty = \max_{x \in [-1,1]} |T_n'(x)| = n^2$）：**

先处理平凡情形 $n = 0$：$T_0(x) = 1 \implies T_0'(x) \equiv 0 \implies \|T_0'\|_\infty = 0 = 0^2$，成立。以下设整数 $n \ge 1$。

**第一步：内点 $(-1, 1)$ 处的导数表达式与上界**
对任意 $x \in (-1, 1)$，令 $\theta = \arccos x \in (0, \pi)$，则 $\sin\theta = \sqrt{1-x^2} > 0$ 且 $\frac{d\theta}{dx} = -\frac{1}{\sqrt{1-x^2}} = -\frac{1}{\sin\theta}$。由链式法则对 $T_n(x) = \cos(n\theta)$ 求导：
$$T_n'(x) = \frac{d}{d\theta}\bigl(\cos(n\theta)\bigr)\cdot \frac{d\theta}{dx} = \bigl(-n\sin(n\theta)\bigr)\cdot\left(-\frac{1}{\sin\theta}\right) = \frac{n\sin(n\theta)}{\sin\theta}.$$

下面用**数学归纳法**证明引理：对所有整数 $n \ge 1$ 与所有 $\theta \in \mathbb{R}$，均有
$$|\sin(n\theta)| \le n|\sin\theta|.$$
- **基础步（$n=1$）**：$|\sin\theta| \le 1\cdot|\sin\theta|$，显然成立。
- **归纳步**：假设对 $k \ge 1$ 成立 $|\sin(k\theta)| \le k|\sin\theta|$。对 $k+1$，利用和角公式与 $|\cos(\cdot)| \le 1$：
  $$|\sin((k+1)\theta)| = |\sin(k\theta)\cos\theta + \cos(k\theta)\sin\theta| \le |\sin(k\theta)|\cdot|\cos\theta| + |\cos(k\theta)|\cdot|\sin\theta|$$
  $$\le k|\sin\theta|\cdot 1 + 1\cdot|\sin\theta| = (k+1)|\sin\theta|.$$
引理证毕！

将引理代入内点导数公式（注意 $\theta \in (0, \pi)$ 时 $\sin\theta > 0$），立刻得到对所有 $x \in (-1, 1)$ 均有：
$$|T_n'(x)| = n \cdot \frac{|\sin(n\theta)|}{|\sin\theta|} \le n \cdot n = n^2.$$

**第二步：端点 $x = \pm 1$ 处的导数值（连续性 + 洛必达法则）**
由于 $T_n(x)$ 是多项式，其一阶导数 $T_n'(x)$ 也是多项式，因而在闭区间 $[-1, 1]$ 上处处连续。故端点处的导数值恰好等于内点导数趋近端点的极限：
- **右端点 $x = 1$**（对应 $\theta = \arccos x \to 0^+$）：用洛必达法则（$0/0$ 型）：
  $$T_n'(1) = \lim_{x \to 1^-} T_n'(x) = \lim_{\theta \to 0^+} \frac{n\sin(n\theta)}{\sin\theta} \xlongequal{\text{L'Hôpital}} \lim_{\theta \to 0^+} \frac{n^2 \cos(n\theta)}{\cos\theta} = \frac{n^2 \cdot 1}{1} = n^2.$$
- **左端点 $x = -1$**（对应 $\theta = \arccos x \to \pi^-$）：同样用洛必达法则（$0/0$ 型）：
  $$T_n'(-1) = \lim_{x \to -1^+} T_n'(x) = \lim_{\theta \to \pi^-} \frac{n\sin(n\theta)}{\sin\theta} \xlongequal{\text{L'Hôpital}} \lim_{\theta \to \pi^-} \frac{n^2 \cos(n\theta)}{\cos\theta} = \frac{n^2 (-1)^n}{-1} = (-1)^{n-1} n^2.$$
  （因此 $|T_n'(-1)| = n^2$。）

**第三步：汇总结论**
结合第一步（对所有 $x \in (-1, 1)$ 有 $|T_n'(x)| \le n^2$）与第二步（在端点 $x = \pm 1$ 处精确取到 $|T_n'(\pm 1)| = n^2$），可知：
$$\|T_n'\|_\infty = \max_{x \in [-1,1]} |T_n'(x)| = n^2. \quad \blacksquare$$
:::

::: variant [期末高频变式] H4 问题 #1 如果改一改怎么考？
1. **改问 $|x|$ 在 $[-1,1]$ 上的最优二次一致逼近 $P_2(x) = a_2 x^2 + a_1 x + a_0$**：由偶函数对称性先证 $a_1 = 0$（若 $P$ 最优则 $\frac{P(x)+P(-x)}{2}$ 误差不增），再设 $P_2(x) = cx^2 + d$，在 $[0,1]$ 上考察 $e(x) = x - cx^2 - d$ 的三处极值点 $0, \frac{1}{2c}, 1$ 令其等幅交替 $+E, -E, +E$，解得 $P_2^*(x) = x^2 + \frac{1}{8}$？等等仔细算：$e(0)=-d$、$e(1)=1-c-d$、内部极值 $x^*=\frac{1}{2c}$ 处 $e(x^*)=\frac{1}{4c}-d$；令 $e(0)=e(1)=-E$ 得 $c=1$，再令 $e(1/2) = \frac{1}{4}-d = +E = d$ 得 $d = \frac{1}{8}$！答案是 $P_2^*(x) = x^2 + \frac{1}{8}$，最小误差骤降到 $\frac{1}{8}$！
2. **改问 $T_n''(1)$ 或 Markov 兄弟不等式**：对任意次数 $\le n$ 的多项式 $p$，恒有 $\|p'\|_\infty \le n^2 \|p\|_\infty$，且 Chebyshev 多项式 $T_n$ 是唯一极值函数！另外由微分方程 $(1-x^2)T_n'' - x T_n' + n^2 T_n = 0$ 代入 $x=1$ 还能一行读出 $T_n'(1)=n^2$！
:::

---

<div class="part-label">PART 5 · 函数空间、范数几何与向最小二乘的桥梁</div>

## 2.9 函数就是向量：基底、内积与正交最佳逼近 <Src p="L3 P23–25, P27, P37" />

为什么要从特殊多项式（Chebyshev）往前迈出更大的一步？因为计算机科学中无数核心算法——从快速模拟随机游走、共轭梯度法解线性方程组，到电路与通信复杂度——都在做同一件事：**在一个有限维函数子空间 $V = \mathrm{span}\{\phi_1, \dots, \phi_n\} \subseteq C[a,b]$ 里，找一个离目标函数 $f$ 最近的元素！** <Src p="L3 P23–25" />

一旦把函数看作向量空间里的“点”，并赋予它们**内积**<span class="en">Inner Product</span> $\langle f, g \rangle$（及其诱导范数 $\|f\| = \sqrt{\langle f, f \rangle}$），我们在欧几里得几何里最熟悉的**毕达哥拉斯定理（勾股定理）**就在无穷维函数空间里复活了：只要基底 $\{\phi_i\}$ 两两正交，不同基底方向上的平方误差完全互不干扰、直接相加！这正是下面 **Homework #3 问题 #4** 一眼看穿的几何本质！

::: hw [Homework #3 · 问题 #4] Chebyshev 加权内积下的最佳低次逼近 {#hw3-q4}
**原题**：对任意多项式 $f, g$，考虑内积
$$\langle f, g \rangle := \int_{-1}^1 \frac{f(x)g(x)}{\sqrt{1-x^2}}\,dx,$$
利用该内积，可以定义范数 $\|f\| := \sqrt{\langle f, f \rangle}$。

现在令 $T_n$ 表示 $n$ 阶切比雪夫多项式。对于 $d > 1$，请找出 $a_0, a_1, \dots, a_{d-1}$ 使得
$$\|T_d - (a_0 T_0 + a_1 T_1 + \dots + a_{d-1} T_{d-1})\|$$
最小。（*提示*：切比雪夫多项式关于这个内积正交。）

---

#### 直观破题
- **正交空间的几何直觉**：想象在三维空间里，给定一根竖直朝上的 $z$ 轴单位向量 $e_3$（代表 $T_d$），想在水平地板 $\mathrm{span}\{e_1, e_2\}$（代表低次空间 $\mathrm{span}\{T_0, \dots, T_{d-1}\}$）上找一个离 $e_3$ 最近的点！因为 $e_3$ 原本就**完全垂直于整个水平地板**，它在地板上的正交投影就是原点 $\mathbf{0}$！你在地板上往任何方向多挪哪怕一丁点，都会拉长直角三角形的斜边！
- **结论瞬间出炉**：$a_0 = a_1 = \dots = a_{d-1} = 0$，最小误差就是 $T_d$ 自身的长度 $\|T_d\| = \sqrt{\pi/2}$！

---

#### 满分严谨解答

**结论**：当且仅当 $a_0 = a_1 = \dots = a_{d-1} = 0$ 时，目标范数达到全局最小值（最小值为 $\|T_d\| = \sqrt{\frac{\pi}{2}}$）。

**严格证明**：
1. **利用 Chebyshev 多项式的加权正交性**（由 [Homework #2 问题 #3](#hw2-q3) 第 3 问已证）：对任意非负整数 $i, j$，作代换 $x = \cos\theta$ 得
   $$\langle T_i, T_j \rangle = \int_0^\pi \cos(i\theta)\cos(j\theta)\,d\theta = \begin{cases} 0, & i \neq j, \\ \pi, & i = j = 0, \\ \dfrac{\pi}{2}, & i = j \ge 1. \end{cases}$$
   特别地，每个 $T_i$ 的范数平方均严格为正：$\|T_0\|^2 = \pi > 0$，$\|T_i\|^2 = \frac{\pi}{2} > 0$（$i \ge 1$），且 $T_d$ 与 $T_0, T_1, \dots, T_{d-1}$ 两两正交。

2. **展开目标范数的平方（广义勾股定理）**：
   最小化非负量 $\bigl\|T_d - \sum_{i=0}^{d-1} a_i T_i\bigr\|$ 等价于最小化其平方。利用内积的双线性性与正交性展开：
   $$\left\|T_d - \sum_{i=0}^{d-1} a_i T_i\right\|^2 = \left\langle T_d - \sum_{i=0}^{d-1} a_i T_i,\; T_d - \sum_{j=0}^{d-1} a_j T_j \right\rangle$$
   $$= \langle T_d, T_d \rangle - 2\sum_{i=0}^{d-1} a_i \langle T_d, T_i \rangle + \sum_{i=0}^{d-1}\sum_{j=0}^{d-1} a_i a_j \langle T_i, T_j \rangle.$$
   因为所有交叉内积 $\langle T_d, T_i \rangle = 0$（$0 \le i \le d-1$）以及 $\langle T_i, T_j \rangle = 0$（$i \neq j$），上式简化为纯平方和：
   $$\left\|T_d - \sum_{i=0}^{d-1} a_i T_i\right\|^2 = \|T_d\|^2 + \sum_{i=0}^{d-1} a_i^2 \|T_i\|^2 = \frac{\pi}{2} + \pi a_0^2 + \frac{\pi}{2}\sum_{i=1}^{d-1} a_i^2.$$

3. **求唯一极小值点**：
   由于每一项 $a_i^2 \|T_i\|^2 \ge 0$ 且 $\|T_i\|^2 > 0$，因此
   $$\left\|T_d - \sum_{i=0}^{d-1} a_i T_i\right\|^2 \ge \|T_d\|^2 = \frac{\pi}{2},$$
   等号成立**当且仅当**
   $$a_0 = a_1 = \dots = a_{d-1} = 0.$$
   故唯一最优系数为 $a_0 = a_1 = \dots = a_{d-1} = 0$，最小范数值为 $\sqrt{\frac{\pi}{2}}$。 $\blacksquare$
:::

::: variant [期末高频变式] H3 问题 #4 如果改一改怎么考？
1. **改问用低次多项式在加权 $L_2$ 范数下最佳逼近首一单项式 $x^d$**：因为 $x^d = 2^{1-d}T_d(x) + \text{次数 } < d\text{ 的多项式}$，把 $x^d$ 减去它的低次部分正好剩下 $2^{1-d}T_d$！所以无论是在 $L_\infty$ 范数下，还是在 Chebyshev 加权 $L_2$ 范数下，**首一 $d$ 次多项式里距离 $0$ 最近的都是同一个 $\hat{T}_d(x) = 2^{1-d}T_d(x)$**！
2. **改问一般函数 $f$ 的最佳 $d-1$ 次加权 $L_2$ 逼近**：把 $f$ 按正交基展开为 $f = \sum_{k=0}^\infty c_k T_k$，其中 $c_k = \frac{\langle f, T_k \rangle}{\langle T_k, T_k \rangle}$，最佳 $d-1$ 次逼近就是直接**截断前 $d$ 项** $\sum_{k=0}^{d-1} c_k T_k$！
:::

## 2.10 范数这把尺子、排序稳定性与离散最小二乘 <Src p="L3 P26–31, P38" />

有了函数空间与基底，还差最后一件工具——**衡量“距离”的尺子**：**范数**<span class="en">Norm</span> <Src p="L3 P26–27" />。

<FigGrid>
  <Fig src="/img/m2/l03-p26-unit-balls.jpg" cap="ℝ² 中的三种经典单位球：‖x‖₁=1（菱形，鼓励稀疏）、‖x‖₂=1（圆，旋转不变）、‖x‖∞=1（正方形，只看最坏分量）" p="L3 P26" />
  <Fig src="/img/m2/l03-p30-ls-projection.jpg" cap="离散最小二乘的几何本质：在线性子空间 V = span{A₁,…,Aₙ} 中寻找离观测向量 b 最近的点 Ac*" p="L3 P30" />
</FigGrid>

::: def 向量范数、函数范数与维数依赖常数 @L3 P26–27, P38
1. **向量 $p$-范数**（$x \in \mathbb{R}^n$）：
   $$\|x\|_1 = \sum_{i=1}^n |x_i|, \qquad \|x\|_2 = \left(\sum_{i=1}^n x_i^2\right)^{1/2}, \qquad \|x\|_\infty = \max_{1 \le i \le n} |x_i|, \qquad \|x\|_p = \left(\sum_{i=1}^n |x_i|^p\right)^{1/p}.$$
   - 有限维空间中所有范数拓扑等价，但**等价常数依赖维数 $n$**（如 $\|x\|_\infty \le \|x\|_2 \le \sqrt{n}\|x\|_\infty$），算法设计真正关心的是高维下的常数增长率 <Src p="L3 P38" />！
2. **函数范数**（$f : [a, b] \to \mathbb{R}$）：
   - **无穷范数（一致范数）**：$\|f\|_\infty = \sup_{x\in[a,b]} |f(x)|$——只盯最坏的那个点（最佳逼近通常难算）；
   - **$L_2$ 范数**：$\|f\|_2 = \left(\int_a^b |f(x)|^2\,dx\right)^{1/2}$——衡量整体平方误差，因为配有内积，最佳逼近可转化为**线性方程组 / 正交投影**！
3. **通向 M3 的桥梁（离散线性最小二乘）**<Src p="L3 P28–31" />：选定基函数 $\phi_1, \dots, \phi_n$（如 Chebyshev 基 $T_0, \dots, T_{n-1}$）并在 $m$ 个样本点 $t_1, \dots, t_m$ 上观测，定义设计矩阵 $A_{ij} = \phi_j(t_i)$ 与观测向量 $b_i = f(t_i)$。当 $Ac = b$ 无精确解时，退而求解
   $$\min_{c \in \mathbb{R}^n} \|Ac - b\|_2^2 = \min_{c \in \mathbb{R}^n} \sum_{i=1}^m |p_c(t_i) - f(t_i)|^2.$$
   它在几何上就是**在列空间 $V = \mathrm{span}\{A_1, \dots, A_n\}$ 中找离 $b$ 最近的欧氏投影点 $Ac^*$**——下一章 **M3（线性系统、投影与正交分解）** 将用 Gram–Schmidt 与 QR 分解彻底攻克它的高效求解！
:::

最后，让我们用一道极其优雅的向量范数母题 **Homework #4 问题 #8** 收官：把一个向量排序看起来是非线性、会“打乱下标”的剧烈操作，但它在 $L_2$ 和 $L_1$ 范数下竟然是 **1-Lipschitz 稳定收缩映射**——噪声经过排序后，误差绝不会被放大，只会变小或不变！

<M2SortStabilityLab />

::: hw [Homework #4 · 问题 #8] 排序的稳定性（Stability of Sorting） {#hw4-q8}
**原题**：给定向量 $X = (X_1, \dots, X_n)$，它排序后的版本记作 $\mathrm{sort}(X) = (X_{(1)}, \dots, X_{(n)})$，满足 $X_{(1)} \le \dots \le X_{(n)}$。考虑对 $X$ 加入了一些噪声之后得到的向量 $Y$，同样记 $Y$ 排序后的版本为 $\mathrm{sort}(Y)$ 满足 $Y_{(1)} \le \dots \le Y_{(n)}$。注意噪声可能改变了元素的大小顺序。
1. 证明 $\|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_2 \le \|X - Y\|_2$。
2. 证明 $\|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_1 \le \|X - Y\|_1$。

---

#### 直观破题
- **第 (1) 问（$L_2$ 稳定性 $\iff$ 重排不等式）**：把平方展开看看！
  $$\|X - Y\|_2^2 = \sum_{i=1}^n X_i^2 + \sum_{i=1}^n Y_i^2 - 2\sum_{i=1}^n X_i Y_i.$$
  排序只是把元素重新排队，**$\sum X_i^2$ 和 $\sum Y_i^2$ 纹丝不动**！所以要证排序后距离更小，完全等价于证明**排序后内积最大**：
  $$\sum_{i=1}^n X_i Y_i \le \sum_{i=1}^n X_{(i)} Y_{(i)}$$
  （经典**重排不等式**<span class="en">Rearrangement Inequality</span>：大的配大的、小的配小的，内积最大！每交换一对“逆序配对”，内积就严格增大或不变）。
- **第 (2) 问（$L_1$ 稳定性 $\iff$ 逆序交换单调不增 / 阈值切片）**：更令人惊叹的是，哪怕不展开平方，只要考察任意两个坐标 $i, j$ 上的四个数，当 $X_i \le X_j$ 但 $Y_i > Y_j$ 时，把 $Y_i$ 和 $Y_j$ 换回顺排位置，**$|X_i - Y_j| + |X_j - Y_i| \le |X_i - Y_i| + |X_j - Y_j|$ 永远成立**（画在数轴上就是：两条交叉的线段拆成不交叉的两条，总长度只会变短或不变）！也可以用“阈值切片积分”一步写成 4 行神仙证明——下面给出最清晰、最无懈可击的**单步逆序消除法**（同时一举打通 $L_2$ 与 $L_1$，且附阈值切片妙证！）。

---

#### 满分严谨解答

首先观察置换不变性：对 $X$ 与 $Y$ 的坐标同时施加同一个置换 $\sigma$，既不改变 $\mathrm{sort}(X)$ 与 $\mathrm{sort}(Y)$，也不改变 $\|X - Y\|_2$ 与 $\|X - Y\|_1$。因此不妨先同时重排下标，**不失一般性假设 $X$ 已经按升序排好**，即
$$X_1 \le X_2 \le \dots \le X_n, \qquad \text{从而 } \mathrm{sort}(X) = X.$$
此时只需证明对任意向量 $Y = (Y_1, \dots, Y_n)$，在把 $Y$ 逐步冒泡排序为 $\mathrm{sort}(Y)$ 的过程中，每消除一对逆序，距离 $\|X - Y\|_2$ 与 $\|X - Y\|_1$ 均单调不增！

---

**第 1 问证明（$\|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_2 \le \|X - Y\|_2$）：**
因两端非负，只需证明平方不等式 $\|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_2^2 \le \|X - Y\|_2^2$。展开两边：
$$\|X - Y\|_2^2 = \sum_{i=1}^n X_i^2 + \sum_{i=1}^n Y_i^2 - 2\sum_{i=1}^n X_i Y_i,$$
$$\|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_2^2 = \sum_{i=1}^n X_{(i)}^2 + \sum_{i=1}^n Y_{(i)}^2 - 2\sum_{i=1}^n X_{(i)} Y_{(i)}.$$
因为排序只是置换坐标，$\sum_{i=1}^n X_i^2 = \sum_{i=1}^n X_{(i)}^2$ 且 $\sum_{i=1}^n Y_i^2 = \sum_{i=1}^n Y_{(i)}^2$，故原不等式等价于**重排不等式**：
$$\sum_{i=1}^n X_i Y_i \le \sum_{i=1}^n X_i Y_{(i)} \qquad (\text{已知 } X_1 \le \dots \le X_n).$$

**逐步消除逆序证明**：若当前向量 $Y$ 尚未升序排列，则必存在一对下标 $i < j$ 满足 $Y_i > Y_j$（同时因 $X$ 已升序，有 $X_i \le X_j$）。交换 $Y_i$ 与 $Y_j$ 得到新向量 $Y'$（$Y'_i = Y_j,\; Y'_j = Y_i$，其余分量不变），考察内积增量：
$$\langle X, Y' \rangle - \langle X, Y \rangle = (X_i Y_j + X_j Y_i) - (X_i Y_i + X_j Y_j) = (X_j - X_i)(Y_i - Y_j) \ge 0,$$
因为 $X_j - X_i \ge 0$ 且 $Y_i - Y_j > 0$。因此每交换一对逆序（特别地，沿相邻逆序对做冒泡排序，每次逆序对总数严格减 $1$），内积单调不减，从而欧氏距离平方 $\|X - Y\|_2^2$ 单调不增。经过有限次交换，$Y$ 变为 $\mathrm{sort}(Y)$，于是：
$$\|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_2^2 \le \|X - Y\|_2^2 \implies \|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_2 \le \|X - Y\|_2. \quad \blacksquare$$

---

**第 2 问证明（$\|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_1 \le \|X - Y\|_1$）：**
沿用同一策略（已设 $X_1 \le \dots \le X_n$），只需证明核心的**二维逆序消除引理**：对任意实数 $a \le b$ 与 $c \le d$，恒有
$$|a - c| + |b - d| \le |a - d| + |b - c|.$$

**引理证明**（利用 $|u - v| = \max(u, v) - \min(u, v) = u + v - 2\min(u, v)$）：
$$\bigl(|a - d| + |b - c|\bigr) - \bigl(|a - c| + |b - d|\bigr) = 2\bigl[\min(a, c) + \min(b, d) - \min(a, d) - \min(b, c)\bigr].$$
分情况检验括号内的表达式 $\Delta := \min(a, c) + \min(b, d) - \min(a, d) - \min(b, c)$：
- **情形 1（$b \le c$）**：此时 $a \le b \le c \le d$，故 $\Delta = a + b - a - b = 0 \ge 0$；
- **情形 2（$d \le a$）**：此时 $c \le d \le a \le b$，故 $\Delta = c + d - d - c = 0 \ge 0$；
- **情形 3（$a \le c \le b$ 且 $a \le d$）**：此时 $\min(a,c)=a,\; \min(a,d)=a,\; \min(b,c)=c$，故 $\Delta = a + \min(b,d) - a - c = \min(b,d) - c \ge 0$（因 $b \ge c$ 且 $d \ge c$）；
- **情形 4（$c \le a \le d$ 且 $c \le b$）**：此时 $\min(a,c)=c,\; \min(b,c)=c,\; \min(a,d)=a$，故 $\Delta = c + \min(b,d) - a - c = \min(b,d) - a \ge 0$（因 $b \ge a$ 且 $d \ge a$）。
（容易验证以上 4 种情形完备覆盖所有满足 $a \le b,\; c \le d$ 的实数组合！）故 $\Delta \ge 0$ 恒成立，引理证毕！

**完成主证明**：在冒泡排序将 $Y$ 变为 $\mathrm{sort}(Y)$ 的每一步中，选取相邻逆序对 $i < j$（满足 $X_i \le X_j$ 且 $Y_i > Y_j$），令 $a = X_i,\; b = X_j,\; c = Y_j,\; d = Y_i$（满足 $a \le b$ 且 $c < d$），交换 $Y_i$ 与 $Y_j$ 得 $Y'$。由引理：
$$\|X - Y'\|_1 - \|X - Y\|_1 = \bigl(|a - c| + |b - d|\bigr) - \bigl(|a - d| + |b - c|\bigr) \le 0.$$
因此每消除一个逆序对，$L_1$ 距离单调不增。经有限步排至 $\mathrm{sort}(Y)$ 后即得：
$$\|\mathrm{sort}(X) - \mathrm{sort}(Y)\|_1 \le \|X - Y\|_1. \quad \blacksquare$$

*(附注——阈值切片秒证法：对任意阈值 $t \in \mathbb{R}$，利用恒等式 $|u - v| = \int_{-\infty}^\infty |\mathbf{1}_{u \ge t} - \mathbf{1}_{v \ge t}|\,dt$，记 $A_t = \#\{i: X_i \ge t\}$ 与 $B_t = \#\{i: Y_i \ge t\}$。对排序后的向量，满足 $\ge t$ 的下标都紧贴最右端而互为包含，故 $\sum_i |\mathbf{1}_{X_{(i)}\ge t} - \mathbf{1}_{Y_{(i)}\ge t}| = |A_t - B_t| \le \sum_i |\mathbf{1}_{X_i \ge t} - \mathbf{1}_{Y_i \ge t}|$；两边对 $t$ 积分立得 $\|\mathrm{sort}(X)-\mathrm{sort}(Y)\|_1 \le \|X-Y\|_1$！)*
:::

::: variant [期末高频变式] H4 问题 #8 如果改一改怎么考？
1. **推广到任意 $p$-范数（$1 \le p \le \infty$）**：证明 $\|\mathrm{sort}(X)-\mathrm{sort}(Y)\|_p \le \|X-Y\|_p$！思路与第 2 问一模一样——因 $h(u) = |u|^p$（$p \ge 1$）是凸函数，对任意 $a \le b$ 与 $c \le d$，数对 $(a-c, b-d)$ 总是 $(a-d, b-c)$ 的凸组合（或由双线性次模性），故 $|a-c|^p + |b-d|^p \le |a-d|^p + |b-c|^p$；对 $p=\infty$，同样有 $\max(|a-c|, |b-d|) \le \max(|a-d|, |b-c|)$！
2. **矩阵特征值版本的对应定理（Hoffman–Wielandt 定理）**：实对称矩阵 $A, B$ 的排序特征值向量满足 $\|\lambda^\uparrow(A) - \lambda^\uparrow(B)\|_2 \le \|A - B\|_F$（当 $A, B$ 为对角阵时正好退化成本题第 1 问！）。
:::

---

## ★ 本章考前速记

:::: recap
::: card 1. 代数重建三大任务（L2）
- 唯一基石：域上次数 $< n$ 的非零多项式至多 $n-1$ 个不同根
- $m = n$：**拉格朗日插值**（取值坐标单位向量 $L_k(x)$，重心/牛顿形式单点求值 $O(n)$）
- $m < n$：**Shamir 秘密分享**（秘密放 $p(0)$，任意 $t-1$ 份 + 任一候选 $s'$ 唯一配对 $\implies$ 零信息泄露）
- $m > n$：**Reed–Solomon 码**（纠 $k$ 擦除/检 $k$ 错需 $d_{\min}\ge k+1, m \ge n+k$；纠 $k$ 错需 $d_{\min}\ge 2k+1, m \ge n+2k$；Berlekamp–Welch 线性化解码 $Q=pE$）
:::
::: card 2. 插值误差与 Chebyshev 魔法（L2–L3）
- 余项公式：$f(x)-P_f(x) = \frac{f^{(n)}(\xi_x)}{n!}\omega_n(x)$，Rolle 定理连用 $n$ 次
- **Runge 现象**：等距节点 $|\omega_n(x)|$ 边界冲天；Bernstein 不强制过点所以等距采样仍一致收敛
- **Chebyshev 多项式**：$T_n(\cos\theta)=\cos(n\theta)$，递推 $T_{n+1}=2xT_n-T_{n-1}$，首项 $2^{n-1}$
- **极小极大定理**：首一 $n$ 次多项式 $\|\cdot\|_\infty \ge 2^{1-n}$，$\hat{T}_n = 2^{1-n}T_n$ 由 $n+1$ 个等幅交错极值唯一取等
- **Lebesgue 常数**：Chebyshev 节点 $\Lambda_n = O(\log n) \implies \|f-I_n f\|_\infty \le O(\log n)E_{n-1}(f)$
:::
::: card 3. 本章 6 道作业母题必杀套路
- **H2 Bonus 检错码**：加 $k$ 个点得 $d_{\min}=k+1$；少于 $k$ 个由抽屉原理（Singleton 界）必撞出距离 $\le k$ 的不同码字
- **H4 Q2 纠错下界**：$n \ge d+2k+1$，充分性由 $n-2k \ge d+1$ 个公共点反证，必要性平分构造两竞争多项式
- **H2 Q3 换基与正交**：三项递推造下三角矩阵 $A$（对角元 $2^{k-1}\ne 0$）；$x=\cos\theta$ 约掉 $\sqrt{1-x^2}$ 变余弦正交
- **H4 Q1 $|x|$ 与 $T_n'$**：三点 $x=-1,0,1$ 三角不等式秒证 $P_1^*=\frac{1}{2}$；$|\sin n\theta|\le n|\sin\theta|$ + 洛必达证 $\|T_n'\|_\infty = n^2$
- **H3 Q4 加权最佳逼近**：正交勾股展开 $\|T_d - \sum a_i T_i\|^2 = \|T_d\|^2 + \sum a_i^2\|T_i\|^2 \implies a_i \equiv 0$
- **H4 Q8 排序稳定性**：假设 $X$ 升序后逐次消除 $Y$ 的逆序对；$L_2$ 归约重排不等式，$L_1$ 用二维引理或阈值切片积分
:::
::: card 4. 函数空间与范数桥梁（衔接 M3）
- 向量范数单位球：$\|x\|_1$ 菱形、$\|x\|_2$ 圆、$\|x\|_\infty$ 正方形；维数等价常数 $\|x\|_\infty \le \|x\|_2 \le \sqrt{n}\|x\|_\infty$
- 函数范数：$\|f\|_\infty$ 看最坏单点，$\|f\|_2$ 配内积可做正交投影
- 离散采样 $A_{ij} = \phi_j(t_i)$ 把函数拟合化作最小二乘 $\min \|Ac-b\|_2^2$（下接 M3）
:::
::::

### 参考来源
- 刘景铖，《计算方法 (Fall 2026)》讲义：`计算方法2-2026Fall.pdf`（P1–P55，含补充材料）、`计算方法3-2026Fall.pdf`（P1–P38，含补充材料）。
- 课程作业：`Assignments_2.pdf`（Homework #2 问题 #3、Bonus）、`Assignments_3.pdf`（Homework #3 问题 #4）、`Assignments_4.pdf`（Homework #4 问题 #1、#2、#8）。
- Timothy Sauer，《数值分析》（原书第 2 版）；Lloyd N. Trefethen, *Approximation Theory and Approximation Practice*.
