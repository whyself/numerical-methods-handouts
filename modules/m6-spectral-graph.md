<div class="lec-kicker">NUMERICAL METHODS · MODULE 06 · BENCHMARK</div>

# 随机游走与谱图论

<p class="lead">如果把一张图不再只看作点与边的“数据结构”，而是看作一台由特征值驱动的线性机器——一个概率水流网络、一张发光的弹性弹簧网——那么图的连通性、二分性、稀疏割、随机游走收敛速度，甚至独立集大小，竟然全都藏在几个矩阵的特征值与特征向量里。</p>

<Chips :items="['覆盖课件：L10（25 页）+ L11（30 页）', '直击作业：Homework #6 全部 4 道大题', '2 支 Manim 几何微动画', '4 个交互实验室', '14 张原课件精剪原图']" />

<div class="ctrl"><RevealAll /><span class="muted" style="font-size:13px">图例：<span class="src">L11 P12</span> 为原课件 PDF 页码 · Q 卡片先想再看 · 点击任意原图可放大</span></div>

::: hw [本章靶向导航] 学完本章你将彻底拿下 Homework #6 全部 4 道大题
- **[H6 问题 #1](#hw6-q1)**：归一化拉普拉斯矩阵 $\mathcal{L} = I - D^{-1/2}AD^{-1/2}$ 的 1D 直线 / 2D 平面谱图嵌入与加权瑞利商。
- **[H6 问题 #2](#hw6-q2)**：无向图邻接矩阵最大特征值 $\alpha_1 \ge d_{\mathrm{avg}}$ 证明，以及独立数下界 $\mathrm{ind}(G) \ge \frac{|V|}{\lfloor \alpha_1 \rfloor + 1}$ 与构造算法。
- **[H6 问题 #3](#hw6-q3)**：环图 $C_n$ 上惰性随机游走（Lazy Random Walk）的特征值、稳态分布、$\lambda_2(P) = 1 - \Theta(1/n^2)$ 与 $\varepsilon$-混合时间上界。
- **[H6 问题 #4](#hw6-q4)**：拉普拉斯矩阵 $L = D - A$ 的拉格朗日多项式伪逆 $p(L)$ 证明，以及由 $\ker(L)$ 任意一组基还原图的所有连通分量。
:::

::: prin [课前热身 · 延伸可视化视频] 把概率水流、热扩散与图谱直觉连成一片
- **Veritasium 真理元素官方中文《这个数学模型（几乎）能预测宇宙万物（马尔可夫链）》**：[B站官方中文](https://www.bilibili.com/video/BV1Aj8DzzE42) ｜ [YouTube 原片](https://www.youtube.com/watch?v=KZeIEiBrT_w) — 建立马尔可夫链、转移矩阵与稳态分布的宏观直觉。
- **FunInCode【数之道 18】《"马尔可夫链"是什么？了解它只需5分钟！》**：[B站](https://www.bilibili.com/video/BV19b4y127oZ) — 五分钟快速建立状态转移图与稳态直觉。
- **Normalized Nerd & PageRank 动画**：[B站中配《Markov链详解 Part 1》](https://www.bilibili.com/video/BV1uT421Y79t)（[YouTube](https://www.youtube.com/watch?v=i3AkTO9HLXo)） ｜ [B站《马尔可夫链最经典应用 PageRank 动画原理解析》](https://www.bilibili.com/video/BV1HX4y1t7Vy)（[YouTube The Synthetic Mind](https://www.youtube.com/watch?v=mLiGy8KND0E)） — 从状态转移一步走到互联网 PageRank。
- **3Blue1Brown《微分方程概论第4章：什么是傅里叶级数？从热流到画圈圈》**：[B站官方双语](https://www.bilibili.com/video/BV1vt411N7Ti) ｜ [YouTube 原片](https://www.youtube.com/watch?v=r6sGWTCMz2k) — 热扩散（连续拉普拉斯算子）中高频模态快速衰减、低频模态主导慢衰减，正是 H6 Q3 环图混合时间的物理同构。
- **图拉普拉斯矩阵与谱图论**：[B站《谱聚类 Part 1：图拉普拉斯矩阵》](https://www.bilibili.com/video/BV1bc411c7Hu) ｜ [B站《一张图搞懂关联、度、邻接、拉普拉斯四大矩阵》](https://www.bilibili.com/video/BV1sWDFBeEkn) ｜ [B站《谱图理论入门》](https://www.bilibili.com/video/BV1fbrNYXE35) ｜ [YouTube《The Graph Laplacian》](https://www.youtube.com/watch?v=wUaDqEgn-GQ) — 直观打通邻接矩阵、度数矩阵与拉普拉斯矩阵的谱图含义。
:::

<Fig src="/img/m6/l11-p02-overview.jpg" cap="谱图理论全景：用线性代数（特征值 + 特征向量）刻画图结构，并连接 PageRank、采样、稀疏化、线性方程组与电阻网络" p="L11 P2" />

---

<div class="part-label">PART 1 · 把随机游走看成“概率水流的幂迭代”</div>

## 6.1 图上的随机游走与马尔可夫链 <Src p="L10 P2–15" />

想象你在校园里迷了路：每走一步，就在当前路口的几条岔路里闭眼等概率挑一条走过去。这就是图 $G=(V,E)$ 上的**随机游走**<span class="en">Random Walk</span> <Src p="L10 P2" />。

如果只盯一只随机乱逛的小蚂蚁，它的轨迹千变万化；但换个角度看：**不要盯一只蚂蚁，而是把 1 升发光的水全部倒在起点，看“概率之水”在每一步如何按边平分流向邻居！** 每一步水流重新分配，其实只做了一次**矩阵乘向量**——这就是它和前面学过的**幂迭代**<span class="en">Power Method</span>的深刻血缘 <Src p="L10 P3–5" />。

<FigGrid>
  <Fig src="/img/m6/l10-p04-3cycle.jpg" cap="3-cycle 上从顶点 1 出发：一步后概率平分给顶点 2 与 3" p="L10 P4" />
  <Fig src="/img/m6/l10-p08-irreducible.jpg" cap="不可约（Irreducible）即状态转移有向图强连通：任意两点互达" p="L10 P8" />
</FigGrid>

### 6.1.1 两种记号（行向量 vs 列向量）——考试最易混的细节 <Src p="L10 P5, P7" />

::: warn [记号对齐] 马尔可夫链用行向量，谱分析用列向量
- **一般有向图（马尔可夫链惯例）**<Src p="L10 P7" />：转移矩阵 $P_{i,j} = \Pr[X_{t+1}=j \mid X_t=i]$（行和为 1），概率分布 $\vec{p}_t$ 是**行向量**：
  $$\vec{p}_{t+1} = \vec{p}_t P, \qquad \vec{p}_t = \vec{p}_0 P^t$$
  稳态分布满足左特征方程 $\vec{\pi} = \vec{\pi} P$。注意 **H6 问题 #3** 中 $P = \frac{1}{2}I + \frac{1}{2}D^{-1}A$ 就是行和为 1 的标准马尔可夫链转移矩阵（在 2-正则环图上是对称矩阵，左右特征向量恰好完全一致！）。
- **无向图谱分析惯例**<Src p="L10 P5" />：把 $\vec{p}_t$ 写成**列向量**，转移矩阵记作 $W := A D^{-1}$（列和为 1）：
  $$\vec{p}_{t+1} = W \vec{p}_t = (A D^{-1}) \vec{p}_t, \qquad \vec{p}_t = W^t \vec{p}_0$$
  因为无向图 $A = A^\top$，所以 $W = P^\top$。为了用对称矩阵的谱定理，两边做**相似变换**得到对称的**归一化邻接矩阵**<span class="en">Normalized Adjacency Matrix</span>：
  $$\mathcal{A} := D^{-1/2} A D^{-1/2} = D^{-1/2} W D^{1/2} \implies W^t = D^{1/2} \mathcal{A}^t D^{-1/2}$$
  由于相似变换不改变特征值，研究 $W^t$ 的收敛速度就完全等价于研究实对称矩阵 $\mathcal{A}$ 的特征值幂 $\lambda_i^t$！
:::

<Fig src="/img/m6/l11-p23-spectrum.jpg" cap="转移矩阵 W=AD⁻¹ 虽不一定对称，但与对称矩阵 𝒜=D⁻¹/²AD⁻¹/² 相似，拥有完全相同的特征值" p="L11 P23" size="md" />

### 6.1.2 什么时候随机游走一定会收敛到唯一稳态？ <Src p="L10 P8–15" />

先问一个直觉问题：**如果把水倒在图上不停流，它一定能摊成一碗不动的静水吗？** 仔细想，只有两种情况会破坏“静水”：
1. **图裂开了（可约 / 不强连通）**：左右两个孤岛互不往来，水倒在左岛就永远困在左岛，极限取决于起点，不唯一！
2. **踩点卡死在节拍里（周期性）**：比如二分图（左右两组点只连跨组边），奇数步水全在右边、偶数步全在左边，像钟摆一样永不停止地左右横跳！

::: def 马尔可夫链核心概念与基本定理 @L10 P8–14
- **不可约**<span class="en">Irreducible</span>：状态转移有向图强连通（对无向图即图连通）。
- **非周期**<span class="en">Aperiodic</span>：每个状态 $i$ 的周期 $\mathrm{period}(i) := \gcd\{t \ge 1 \mid (P^t)_{i,i} > 0\} = 1$。
- **稳态分布**<span class="en">Stationary Distribution</span>：满足 $\vec{\pi} = \vec{\pi} P$（列向量记号为 $\vec{\pi} = W\vec{\pi}$）的概率分布。
- **总变差距离**<span class="en">Total Variation Distance, TV distance</span>：衡量两个分布的距离
  $$d_{\mathrm{TV}}(p, q) := \frac{1}{2}\|p - q\|_1 = \frac{1}{2}\sum_{i=1}^n |p_i - q_i| = \max_{S \subseteq [n]} |p(S) - q(S)| \in [0, 1]$$
- **回归时间**<span class="en">Return Time</span>：$H_i := \min\{t \ge 1 \mid X_t = i, X_0 = i\}$，期望回归时间 $h_i := \mathbb{E}[H_i]$。
- **马尔可夫链基本定理**：对任意**有限、不可约、非周期**的马尔可夫链：
  1. 存在**唯一**稳态分布 $\vec{\pi}$；
  2. 无论从何种初态 $\vec{p}_0$ 出发，当 $t \to \infty$ 时都有 $d_{\mathrm{TV}}(\vec{p}_t, \vec{\pi}) \to 0$；
  3. 每个状态的稳态概率恰为期望回归时间的倒数：$\pi(i) = \frac{1}{h_i}$。
:::

::: prin [耦合直觉] 为什么不可约 + 非周期就必然收敛且与初态无关？ @L10 P10, P15
由不可约且非周期可证存在有限时刻 $T$，使对所有 $t \ge T$ 和任意状态对 $(i,j)$ 均有 $(P^t)_{i,j} > 0$。想象从不同起点同时放两只蚂蚁独立游走：经过 $T$ 步后它们总有正概率在某点**相遇**；一旦相遇，让它们从此手拉手走完全相同的路径（这就是概率论中的 **Coupling 耦合论证**）。两只蚂蚁终究以概率 1 相遇，说明两者的分布距离必然缩成 0——初始位置被彻底遗忘了！
:::

### 6.1.3 经典应用：PageRank、随机采样与无向图稳态分布 <Src p="L10 P16–24" />

<FigGrid>
  <Fig src="/img/m6/l11-p02-pagerank.jpg" cap="PageRank 直观：被高分页面指向的页面获得更高稳态概率" p="L10 P25" />
  <Fig src="/img/m6/l10-p21-sampling.jpg" cap="随机采样应用：52 张扑克牌只需 7 次 Riffle Shuffle 即可接近均匀分布" p="L10 P21" />
</FigGrid>

- **PageRank**<Src p="L10 P16–19" />：把互联网看作有向图，每一步以 $1-\epsilon$ 概率沿超链接随机跳、以 $\epsilon$ 概率均匀随机传送到全网任意网页。这层小小的 $\epsilon$ 随机跳转**强制让图强连通且非周期**，于是稳态分布唯一存在且不依赖初值！
- **无向图的稳态分布定理**<Src p="L10 P22–23" />：对无向图 $G=(V,E)$（设边数 $m=|E|$，度数向量 $\vec{d}$），概率分布
  $$\vec{\pi} = \frac{\vec{d}}{2m}, \qquad \text{即 } \pi(v) = \frac{\deg(v)}{2m}$$
  **永远是一个稳态分布**！验证只需一行：
  $$(W \vec{\pi})_v = \sum_{u: uv \in E} \frac{1}{\deg(u)} \cdot \frac{\deg(u)}{2m} = \sum_{u: uv \in E} \frac{1}{2m} = \frac{\deg(v)}{2m} = \pi(v)$$
  直觉上太合理了：每条边双向承载着完全一样多的水流（各占 $\frac{1}{2m}$），于是度数越大的枢纽点汇入的水流越多，稳态概率就严格正比于它的度数！特别地，当 $G$ 是 **$d$-正则图**时，$\vec{\pi} = \frac{1}{n}\mathbf{1}$ 就是**均匀分布**！
- **无向图怎么消除二分图的周期性？——惰性随机游走**<span class="en">Lazy Random Walk</span> <Src p="L10 P24" />：
  对无向连通图，“非周期性 $\iff$ 非二分图”（二分图里所有闭路长度都是偶数，周期为 2）。解决方法简单粗暴：**每一步抛一枚硬币，以 $\frac{1}{2}$ 概率原地摸鱼不动，以 $\frac{1}{2}$ 概率均匀走到一个邻居**！这相当于给每个点加了一个权重占一半的自环，周期立刻变成 $\gcd(1, \dots) = 1$！转移矩阵变成：
  $$Z = \frac{1}{2}I + \frac{1}{2}AD^{-1} \quad (\text{列向量}) \qquad \text{或} \qquad P = \frac{1}{2}I + \frac{1}{2}D^{-1}A \quad (\text{行向量})$$

<Fig src="/img/m6/l10-p24-lazy.jpg" cap="原课件 Lazy Random Walk：只要图连通，哪怕是二分图也必收敛到 d/(2m)" p="L10 P24" size="md" />

::: qa 为什么 Lazy Random Walk 的稳态分布与普通随机游走一模一样？ @L10 P24
因为若 $\vec{\pi} = W \vec{\pi}$，则 $Z \vec{\pi} = \frac{1}{2}\vec{\pi} + \frac{1}{2}W\vec{\pi} = \frac{1}{2}\vec{\pi} + \frac{1}{2}\vec{\pi} = \vec{\pi}$。同理在行向量记号下，$\vec{\pi} P = \frac{1}{2}\vec{\pi} + \frac{1}{2}\vec{\pi}(D^{-1}A) = \vec{\pi}$。原地摸鱼只拉长了时间节拍、消除了负特征值带来的震荡，并不会改变平衡态的水量配比！
:::

::: tldr
随机游走就是概率分布上的矩阵幂迭代；无向连通图加上“$\frac{1}{2}$ 原地停留”成为 Lazy Random Walk 后，不管是不是二分图，都会从任意起点稳稳收敛到 $\pi(v) = \frac{\deg(v)}{2m}$。
:::

---

<div class="part-label">PART 2 · 邻接矩阵的谱：代数怎样“看穿”图结构</div>

## 6.2 图谱基础与二分图刻画 <Src p="L11 P3–9" />

在传统算法课里，邻接矩阵 $A$ 只是一个查边用的 0-1 二维数组；但在谱图论里，$A$ 是一个**实对称线性变换**——它的所有特征值都是实数 $\alpha_1 \ge \alpha_2 \ge \dots \ge \alpha_n$，且存在一组标准正交的特征向量基 <Src p="L11 P5–7" />。

先看两个经典例子建立手感：
1. **完全图 $K_n$**<Src p="L11 P5" />：$A = J - I = \mathbf{1}\mathbf{1}^\top - I$。由于 $J\mathbf{1} = n\mathbf{1}$ 且对一切 $v \perp \mathbf{1}$ 有 $Jv = 0$，立刻读出 $A$ 的全部特征值：最大特征值 $n-1$（重数 1），其余 $n-1$ 个特征值全为 $-1$。
2. **二分图的对称谱定理**<Src p="L11 P7–9" />：无向图 $G$ 是二分图 $\iff$ 它的邻接矩阵谱关于原点完全对称（$\alpha_i = -\alpha_{n-i+1}$，含重数）。
   - **充分性（二分 $\implies$ 谱对称）**<Src p="L11 P8" />：把顶点按左右两部排好，邻接矩阵呈块反对角形式 $A = \begin{pmatrix} 0 & B \\ B^\top & 0 \end{pmatrix}$。若 $A\begin{pmatrix}x\\y\end{pmatrix} = \alpha\begin{pmatrix}x\\y\end{pmatrix}$，则给右半边坐标全部取负号立刻得 $A\begin{pmatrix}x\\-y\end{pmatrix} = -\alpha\begin{pmatrix}x\\-y\end{pmatrix}$，且线性无关的特征向量取反后仍线性无关，故重数相等！
   - **必要性（谱对称 $\implies$ 二分）**<Src p="L11 P9" />：若谱关于 0 对称，则对任意奇数 $k$，$\mathrm{tr}(A^k) = \sum_{i=1}^n \alpha_i^k = 0$。但 $(A^k)_{i,i}$ 的组合含义是从点 $i$ 出发走 $k$ 步回到 $i$ 的闭路条数（非负整数）！总和为 0 说明每一项都为 0——图中不存在任何奇数长环，因此必为二分图！

::: qa 课件中为何强调“对可对角化矩阵，代数重数等于几何重数”？ @L11 P7
因为特征多项式根的重复次数（代数重数）一般大于等于对应特征空间的维数（几何重数），例如 Jordan 块 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ 的特征值 1 代数重数为 2、几何重数只有 1 <Src p="L11 P3" />。但无向图的邻接矩阵 $A$ 与拉普拉斯矩阵 $L$ 都是**实对称矩阵**，一定可正交对角化，因此两者严格相等——数特征空间维数就等于数特征值重数。
:::

## 6.3 邻接矩阵最大特征值上下界与独立数（直击 H6 Q2） <Src p="L11 P6" />

课堂上证明了邻接矩阵最大特征值 $\alpha_1$ 的**三明治不等式**右半边：
$$d_{\mathrm{avg}} \le \alpha_1 \le d_{\max}$$
回忆右半边 $\alpha_1 \le d_{\max}$ 的证明技巧（其实本质就是 Gershgorin 圆盘 / 最大坐标法）<Src p="L11 P6" />：取 $A v = \alpha_1 v$ 中绝对值最大（不妨设正）的坐标 $v_j = \max_i |v_i| > 0$，展开第 $j$ 行有
$$\alpha_1 v_j = \sum_{i} A_{j,i} v_i \le \sum_{i: ij \in E} v_j = \deg(j)\, v_j \le d_{\max} v_j \implies \alpha_1 \le d_{\max}$$
而且等号在连通图上成立当且仅当所有点度数相等（正则图）。

那**左半边 $\alpha_1 \ge d_{\mathrm{avg}}$** 怎么证？又怎么神奇地从最大特征值 $\alpha_1$ 变出一个**保证大小的独立集**？先玩一下下面的交互实验室，直观感受三明治数轴和贪心独立集的每一步！

<M6AdjBoundGreedyLab />

::: hw [Homework #6 · 问题 #2] 邻接矩阵最大特征值下界与独立数构造 {#hw6-q2}
**原题**：设 $A$ 是一个无向图的邻接矩阵，$\alpha_1$ 是它的最大特征值。
1. 我们在课上证明了 $\alpha_1 \le d_{\max}$。你能否证明 $\alpha_1 \ge d_{\mathrm{avg}}$？这里 $d_{\mathrm{avg}} := \frac{2|E|}{|V|}$ 表示图的平均度数。
2. 图的独立数<span class="en">independence number</span> $\mathrm{ind}(G)$，是所有两两不相邻的顶点集合中最大的大小。证明 $\mathrm{ind}(G) \ge \frac{|V|}{\lfloor \alpha_1 \rfloor + 1}$。你能否设计一个算法来产生这样的独立集？

---

#### 直观破题
- **第 (1) 问**：实对称矩阵的最大特征值 $\alpha_1$ 是 **Rayleigh 商** $R_A(x) = \frac{x^\top A x}{x^\top x}$ 在全空间能达到的天花板（`L7 P18–19`）。要证天花板 $\ge d_{\mathrm{avg}}$，根本不需要求特征向量，只要随手试探一个**最朴素的测试向量**——全 1 向量 $\mathbf{1}$！而 $\mathbf{1}^\top A \mathbf{1}$ 恰好把邻接矩阵里的 1 全部加起来（等于 $2|E|$），$\mathbf{1}^\top \mathbf{1} = |V|$，比值正好就是 $d_{\mathrm{avg}}$！
- **第 (2) 问**：为什么分母是 $\lfloor \alpha_1 \rfloor + 1$？想象我们要“捡豆子”凑独立集：每捡一个顶点 $u$ 放进独立集，就必须把 $u$ 本身和它的全部 $\deg(u)$ 个邻居一起扔掉，也就是**每拿 1 个独立点，最多消耗 $1 + \deg(u)$ 个顶点**。如果每次都能保证在剩余子图里挑出一个度数 $\le \lfloor \alpha_1 \rfloor$ 的点，那么每轮最多消耗 $\lfloor \alpha_1 \rfloor + 1$ 个点，总共至少能捡出 $\frac{|V|}{\lfloor \alpha_1 \rfloor + 1}$ 个点！关键拼图只剩一句：**删掉一些顶点后，剩余诱导子图 $H$ 的最大特征值只会变小、绝不会变大（$\alpha_1(H) \le \alpha_1(G)$）**——因为把向量补零嵌入原图，Rayleigh 商的可行域变小了！

---

#### 满分严谨解答

**第 1 问证明（$\alpha_1 \ge d_{\mathrm{avg}}$）：**
因为无向图的邻接矩阵 $A$ 是实对称矩阵，由 Rayleigh 商的变分性质（Courant–Fischer 定理，`L7 P18–19`），对任意非零向量 $x \in \mathbb{R}^{|V|}$ 均有
$$\alpha_1 = \max_{x \neq 0} \frac{x^\top A x}{x^\top x} \ge \frac{x^\top A x}{x^\top x}.$$
取测试向量 $x = \mathbf{1} = (1, 1, \dots, 1)^\top \in \mathbb{R}^{|V|}$。注意到：
- 分子为 $\mathbf{1}^\top A \mathbf{1} = \sum_{u \in V} \sum_{v \in V} A_{u,v} = \sum_{u \in V} \deg(u) = 2|E|$；
- 分母为 $\mathbf{1}^\top \mathbf{1} = |V|$。

代入即得：
$$\alpha_1 \ge \frac{\mathbf{1}^\top A \mathbf{1}}{\mathbf{1}^\top \mathbf{1}} = \frac{2|E|}{|V|} = d_{\mathrm{avg}}. \quad \blacksquare$$

---

**第 2 问证明与算法构造（$\mathrm{ind}(G) \ge \frac{|V|}{\lfloor \alpha_1 \rfloor + 1}$）：**

**第一步（关键引理：诱导子图的最大特征值单调性）**
设 $H$ 是 $G$ 的任意非空诱导子图，其邻接矩阵 $A_H$ 是 $A$ 的主子矩阵。对 $A_H$ 的任意单位特征向量 $y \in \mathbb{R}^{|V(H)|}$（满足 $A_H y = \alpha_1(H) y$ 且 $\|y\|_2 = 1$），通过将 $V \setminus V(H)$ 对应坐标补 $0$ 扩充为向量 $\tilde{y} \in \mathbb{R}^{|V|}$。显然 $\|\tilde{y}\|_2 = \|y\|_2 = 1$ 且 $\tilde{y}^\top A \tilde{y} = y^\top A_H y$，因此由 Rayleigh 商性质有：
$$\alpha_1(H) = y^\top A_H y = \tilde{y}^\top A \tilde{y} \le \max_{\|x\|_2 = 1} x^\top A x = \alpha_1(G).$$

**第二步（最小度贪心算法）**
设计如下算法构造独立集 $I$：
1. 初始化 $I \leftarrow \varnothing$，当前剩余诱导子图 $H \leftarrow G$。
2. 当 $V(H) \neq \varnothing$ 时循环：
   - 在 $H$ 中选取一个度数最小的顶点 $u \in V(H)$（即 $\deg_H(u) = d_{\min}(H)$）；
   - 将 $u$ 加入 $I$：$I \leftarrow I \cup \{u\}$；
   - 从 $H$ 中删去 $u$ 及其在 $H$ 中的所有邻居 $N_H(u)$，令 $H \leftarrow H - (\{u\} \cup N_H(u))$。
3. 循环结束后输出 $I$。

**第三步（正确性与大小下界证明）**
- **独立性**：每将一个顶点 $u$ 加入 $I$ 时，算法立即删除 $u$ 在剩余图中的所有邻居，因此此后加入 $I$ 的任何顶点都不与 $u$ 相邻，故输出的 $I$ 一定是 $G$ 的独立集。
- **单步删点数上界**：在任意一轮循环的当前非空诱导子图 $H$ 中，结合最小度、平均度、第 1 问结论以及第一步引理，有：
  $$\deg_H(u) = d_{\min}(H) \le d_{\mathrm{avg}}(H) \le \alpha_1(H) \le \alpha_1(G).$$
  由于 $\deg_H(u)$ 为整数，故必有 $\deg_H(u) \le \lfloor \alpha_1(G) \rfloor$。因此每一轮从 $V(H)$ 中删去的顶点数为：
  $$1 + \deg_H(u) \le \lfloor \alpha_1(G) \rfloor + 1.$$
- **独立集大小下界**：算法共进行了 $|I|$ 轮直到把全部 $|V|$ 个顶点删完，因此
  $$|V| = \sum_{\text{每轮选出的 } u \in I} (1 + \deg_H(u)) \le |I| \cdot (\lfloor \alpha_1 \rfloor + 1)$$
  整理即得：
  $$\mathrm{ind}(G) \ge |I| \ge \frac{|V|}{\lfloor \alpha_1 \rfloor + 1}. \quad \blacksquare$$
（复杂度说明：用桶/优先队列维护剩余顶点度数，该算法甚至可在 $O(|V|+|E|)$ 线性时间内运行，**根本不需要真的算出 $\alpha_1$！**）
:::

::: variant [期末高频变式] 问题 #2 如果改一改怎么考？
1. **改问图着色数 $\chi(G)$ 上界（Wilf 定理）**：完全同构的证明！把每轮“选最小度顶点 $u$ 删去”改为“递归给 $H-u$ 着色，再用至多 $\lfloor \alpha_1 \rfloor + 1$ 种颜色中没被 $u$ 邻居用过的颜色染 $u$”，即可一步证出 $\chi(G) \le \lfloor \alpha_1 \rfloor + 1$！
2. **改问正则图取等条件**：证明对连通无向图 $G$，$\alpha_1 = d_{\mathrm{avg}}$ 当且仅当 $G$ 是正则图（思路：Rayleigh 商取等当且仅当 $\mathbf{1}$ 是特征向量，即 $A\mathbf{1} = \alpha_1 \mathbf{1}$，各行和全相等！）。
:::

---

<div class="part-label">PART 3 · 拉普拉斯矩阵：把图看成一张“弹性弹簧网”</div>

## 6.4 拉普拉斯矩阵、谱图嵌入与 Cheeger 不等式 <Src p="L11 P10–21" />

现在进入谱图论最核心的矩阵——**拉普拉斯矩阵**<span class="en">Laplacian Matrix</span>。如果说邻接矩阵像“统计邻居数量”，那么拉普拉斯矩阵就是物理世界里的**弹簧势能算子**！

<Fig src="/img/m6/l11-p10-le.jpg" cap="单条边 e=(u,v) 对应的初等拉普拉斯矩阵 Lₑ = bₑbₑᵀ，只在 (u,u),(v,v) 处为 1，(u,v),(v,u) 处为 −1" p="L11 P10" size="sm" />

::: def 拉普拉斯矩阵与归一化拉普拉斯矩阵 @L11 P10–14, P20
对无向图 $G=(V,E)$，记 $D = \mathrm{diag}(d_1, \dots, d_n)$ 为度数矩阵，$A$ 为邻接矩阵：
1. **（未归一化）拉普拉斯矩阵**：
   $$L(G) := D - A = \sum_{e=(u,v) \in E} L_e = \sum_{e=(u,v) \in E} b_e b_e^\top$$
   其中 $b_e \in \mathbb{R}^n$ 在第 $u$ 维取 $1$、第 $v$ 维取 $-1$、其余维取 $0$。
   - **半正定性与弹簧能量公式**：对任意 $x \in \mathbb{R}^n$，
     $$x^\top L x = \sum_{e=(u,v) \in E} (b_e^\top x)^2 = \sum_{(u,v) \in E} (x_u - x_v)^2 \ge 0$$
   - **零特征值与连通性定理**<Src p="L11 P12–14" />：将 $L$ 的特征值记为 $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$。
     - $G$ 连通 $\iff$ 特征值 $0$ 的重数为 $1$（即 $\lambda_2 > 0$，唯一零特征方向是常向量 $\mathbf{1}$）；
     - 一般地，**特征值 $0$ 的重数恰好等于 $G$ 的连通分量个数**（$\lambda_k = 0 \iff G$ 至少有 $k$ 个连通分量）。
2. **归一化拉普拉斯矩阵**<Src p="L11 P20" />（设各点度数 $d_i > 0$）：
   $$\mathcal{L} := D^{-1/2} L D^{-1/2} = I - D^{-1/2} A D^{-1/2} = I - \mathcal{A}$$
   - 当 $G$ 为 $d$-正则图时，$\mathcal{L} = \frac{1}{d} L$，特征向量完全相同；但**一般非正则图上 $L$ 与 $\mathcal{L}$ 的特征空间并不相同**。
   - **谱界**：$0 = \lambda_1(\mathcal{L}) \le \lambda_2(\mathcal{L}) \le \dots \le \lambda_n(\mathcal{L}) \le 2$，最小特征值 $\lambda_1 = 0$ 对应特征向量 $D^{1/2}\mathbf{1}$（因为 $\mathcal{L}(D^{1/2}\mathbf{1}) = D^{-1/2} L \mathbf{1} = 0$）。
:::

### 几何直觉：为什么最小化 $z^\top \mathcal{L} z$ 就能把图画得最漂亮？

想象把图的每条边换成一根**自然长度为 0 的弹性弹簧**，把每个顶点 $i$ 放到实数轴上的坐标 $x_i$ 处。如果每条边 $(i,j)$ 拉长了 $|x_i - x_j|$，那么整个弹簧网的总弹性势能就是
$$E(x) = \sum_{(i,j)\in E} (x_i - x_j)^2 = x^\top L x$$
要让画面好看（有边相连的点尽量挨得近），我们想**最小化弹簧总势能**。可如果不加限制，所有弹簧会把全部顶点啪的一下缩成一个黑点 $x_1 = x_2 = \dots = x_n = c$（平凡解 $\mathbf{1}$）！

为了防止塌缩成一点，我们只加两条“防作弊”规则：
1. **总分散度固定（不许缩成原点）**：按度数加权的方差固定，$\sum_i d_i x_i^2 = 1$（换元 $z = D^{1/2}x$ 后就是 $\|z\|_2 = 1$）；
2. **重心钉死在原点（不许整体平移）**：按度数加权的重心为 $0$，即 $\sum_i d_i x_i = 0$（换元后就是 $z \perp D^{1/2}\mathbf{1}$）。

看看下面这支 **10 秒 Manim 微动画**——当弹簧松手的那一刻，一团乱麻般的图如何自动拉开两个社区、把稀疏割清清楚楚摆在你眼前！

<ManimPlayer
  src="/media/m6/m6-spectral-embedding.mp4"
  poster="/media/m6/m6-spectral-embedding-poster.jpg"
  title="弹簧能量最小化：乱麻图如何自动松弛成 2D 谱嵌入与 Fiedler 稀疏割"
  caption="观察能量比 R(x) 从 1.355 降至极小值：同社区的点被密集弹簧拉成一团，唯一的桥边被迫跨过 x=0 暴露为最稀疏的割。"
/>

再自己动手切换不同图、试一试 1D 和 2D 谱嵌入，亲眼验证非正则图上为什么是 $\sum d_i x_i = 0$ 而不是 $\sum x_i = 0$：

<M6SpectralDrawingLab />

::: hw [Homework #6 · 问题 #1] 归一化拉普拉斯与 1D / 2D 谱图嵌入 {#hw6-q1}
**原题**：设 $G=(V,E)$ 是一个连通无向图，$|V|=n$，每个点 $i$ 的度数为 $d_i > 0$。记邻接矩阵为 $A$，度数矩阵为 $D$，归一化拉普拉斯矩阵为 $\mathcal{L} = I - D^{-1/2}AD^{-1/2}$。
1. 考虑把图画在一条线上。令 $z \in \mathbb{R}^n$，并要求 $z \perp D^{1/2}\mathbf{1}$ 且 $\|z\|_2 = 1$。我们希望最小化 $z^\top \mathcal{L} z$。请用 $\mathcal{L}$ 的特征向量写出最优的 $z$。
2. 令 $x = D^{-1/2}z$。证明此时目标函数 $\frac{z^\top \mathcal{L} z}{\|z\|_2^2}$ 可以写成 $\frac{\sum_{ij \in E}(x_i - x_j)^2}{\sum_i d_i x_i^2}$ 的形式，并解释条件 $z \perp D^{1/2}\mathbf{1}$ 对 $x$ 意味着什么。（注：原题面第 2 问分母印刷为 $\|z\|_2$，结合第 1 问条件 $\|z\|_2 = 1$ 与齐次性，此处应为 $\|z\|_2^2 = z^\top z$；解答时可点明当 $\|z\|_2=1$ 时两者数值相等，一般情形下齐次比值分母为 $\|z\|_2^2$。）
3. 如果想把图画在二维平面上，用两个向量 $z^{(1)}, z^{(2)} \in \mathbb{R}^n$ 表示两个坐标，并要求 $z^{(1)}, z^{(2)} \perp D^{1/2}\mathbf{1}$，$\|z^{(1)}\|_2 = \|z^{(2)}\|_2 = 1$，且 $z^{(1)} \perp z^{(2)}$。请用 $\mathcal{L}$ 的特征向量表示（使得总能量 $(z^{(1)})^\top \mathcal{L} z^{(1)} + (z^{(2)})^\top \mathcal{L} z^{(2)}$ 最小）。

---

#### 满分严谨解答

首先整理 $\mathcal{L}$ 的谱分解基础：
因为 $A$ 实对称且 $D$ 为正对角矩阵，故 $\mathcal{L} = I - D^{-1/2}AD^{-1/2} = D^{-1/2}(D-A)D^{-1/2} = D^{-1/2} L D^{-1/2}$ 是实对称半正定矩阵。
设 $\mathcal{L}$ 的特征值为 $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$，对应的一组标准正交特征向量为 $v_1, v_2, \dots, v_n \in \mathbb{R}^n$。
由于 $L \mathbf{1} = (D-A)\mathbf{1} = 0$，有
$$\mathcal{L}(D^{1/2}\mathbf{1}) = D^{-1/2} L \mathbf{1} = 0.$$
又因为 $G$ 是连通图，$L$ 的零特征值重数为 $1$（`L11 P12–13`），且 $D^{-1/2}$ 可逆，故 $\mathcal{L}$ 的零特征值重数也为 $1$（即 $0 = \lambda_1 < \lambda_2 \le \dots \le \lambda_n$），且单位特征向量
$$v_1 = \frac{D^{1/2}\mathbf{1}}{\|D^{1/2}\mathbf{1}\|_2} = \frac{D^{1/2}\mathbf{1}}{\sqrt{2|E|}}.$$

---

**第 1 问解答（1D 直线嵌入）：**
条件 $z \perp D^{1/2}\mathbf{1}$ 等价于 $z \perp v_1$。将任意满足 $z \perp v_1$ 且 $\|z\|_2 = 1$ 的向量在标准正交基 $\{v_1, \dots, v_n\}$ 下展开为 $z = \sum_{k=2}^n c_k v_k$，其中 $\sum_{k=2}^n c_k^2 = \|z\|_2^2 = 1$。则：
$$z^\top \mathcal{L} z = \sum_{k=2}^n \lambda_k c_k^2 \ge \lambda_2 \sum_{k=2}^n c_k^2 = \lambda_2.$$
当且仅当 $z$ 取 $\lambda_2$ 对应的单位特征向量（特别地，取 **$z = \pm v_2$**；若 $\lambda_2$ 重数大于 1，则为 $\lambda_2$ 特征子空间中的任意单位向量）时等号成立，达到最小值 $\lambda_2$。

---

**第 2 问解答（瑞利商转化与正交条件的含义）：**
令 $x = D^{-1/2} z$，则 $z = D^{1/2} x$。
- **分子转化**：
  $$z^\top \mathcal{L} z = (D^{1/2}x)^\top (D^{-1/2} L D^{-1/2}) (D^{1/2}x) = x^\top L x = \sum_{(i,j)\in E} (x_i - x_j)^2.$$
- **分母转化**：
  $$\|z\|_2^2 = z^\top z = (D^{1/2}x)^\top (D^{1/2}x) = x^\top D x = \sum_{i=1}^n d_i x_i^2.$$
  （当满足第 1 问的单位范数约束 $\|z\|_2 = 1$ 时，$\|z\|_2 = \|z\|_2^2 = 1$，因此无论分母写 $\|z\|_2$ 还是 $\|z\|_2^2$ 均成立；对任意非零 $z$，标准瑞利商为 $\frac{z^\top \mathcal{L} z}{\|z\|_2^2} = \frac{\sum_{(i,j)\in E}(x_i - x_j)^2}{\sum_{i=1}^n d_i x_i^2}$。）
- **条件 $z \perp D^{1/2}\mathbf{1}$ 对 $x$ 的几何与物理含义**：
  $$0 = z^\top (D^{1/2}\mathbf{1}) = (D^{1/2}x)^\top (D^{1/2}\mathbf{1}) = x^\top D \mathbf{1} = \sum_{i=1}^n d_i x_i.$$
  这说明：在坐标向量 $x$ 下，**所有顶点以各自度数 $d_i$ 为质量的“加权质心”恰好位于原点 $0$**（等价于 $\mathbb{E}_{i \sim \pi}[x_i] = 0$，其中 $\pi_i = \frac{d_i}{2|E|}$ 是随机游走的稳态分布）。直观上，它消除了坐标整体平移的平凡自由度，防止把所有顶点都放在同一个非零常数位置上得到无意义的 $0$ 能量解。

---

**第 3 问解答（2D 平面嵌入）：**
在二维平面中，每个顶点 $i$ 的坐标由 $(z^{(1)}_i, z^{(2)}_i)$（或对应地 $(x^{(1)}_i, x^{(2)}_i)$）给出，总拉普拉斯能量为：
$$E(z^{(1)}, z^{(2)}) = (z^{(1)})^\top \mathcal{L} z^{(1)} + (z^{(2)})^\top \mathcal{L} z^{(2)}.$$
令 $U = \mathrm{span}\{z^{(1)}, z^{(2)}\}$。由条件 $z^{(1)}, z^{(2)} \perp v_1$、$\|z^{(1)}\|_2 = \|z^{(2)}\|_2 = 1$ 及 $z^{(1)} \perp z^{(2)}$，可知 $z^{(1)}, z^{(2)}$ 构成 $v_1^\perp$ 中某个二维子空间 $U$ 的一组标准正交基。

将其按特征基展开：$z^{(1)} = \sum_{k=2}^n a_k v_k$，$z^{(2)} = \sum_{k=2}^n b_k v_k$，满足 $\sum_{k=2}^n a_k^2 = 1$，$\sum_{k=2}^n b_k^2 = 1$，且对任意 $k \ge 2$，投影到单位向量 $v_k$ 上的分量平方和满足 Bessel 不等式：
$$a_k^2 + b_k^2 = \langle v_k, z^{(1)} \rangle^2 + \langle v_k, z^{(2)} \rangle^2 = \|\mathrm{proj}_U(v_k)\|_2^2 \le \|v_k\|_2^2 = 1.$$
记 $w_k := a_k^2 + b_k^2 \in [0, 1]$，则 $\sum_{k=2}^n w_k = 2$。因为 $\lambda_2 \le \lambda_3 \le \dots \le \lambda_n$，有：
$$(z^{(1)})^\top \mathcal{L} z^{(1)} + (z^{(2)})^\top \mathcal{L} z^{(2)} = \sum_{k=2}^n \lambda_k w_k = \lambda_2 w_2 + \lambda_3 w_3 + \sum_{k=4}^n \lambda_k w_k$$
$$\ge \lambda_2 w_2 + \lambda_3 (2 - w_2) = (\lambda_2 - \lambda_3) w_2 + 2\lambda_3 \ge (\lambda_2 - \lambda_3) \cdot 1 + 2\lambda_3 = \lambda_2 + \lambda_3.$$
（上述不等式用到 $w_2 \le 1$ 与 $\lambda_2 - \lambda_3 \le 0$，即 Ky Fan 极值原理。）

**最优解**：取
$$z^{(1)} = v_2, \qquad z^{(2)} = v_3$$
（更一般地，$\{v_2, v_3\}$ 所张成的二维子空间中的任意一组标准正交基，即二维平面内的任意刚体旋转/反射，均达到最小总能量 $\lambda_2 + \lambda_3$；若写成原始点坐标则是 $x^{(1)} = D^{-1/2} v_2$，$x^{(2)} = D^{-1/2} v_3$）。 $\blacksquare$
:::

### 6.4.1 鲁棒连通性、谱划分算法与 Cheeger 不等式 <Src p="L11 P16–21, P29–30" />

前面我们知道：$\lambda_2 = 0 \iff$ 图彻底不连通。那如果图**只是勉强连着一根细线**（比如上面的哑铃图），$\lambda_2$ 会怎样？它不会是 0，但会**非常非常小**！量化这个直觉的就是谱图论皇冠上的明珠——**Cheeger 不等式**。

<FigGrid>
  <Fig src="/img/m6/l11-p19-spectral-part.jpg" cap="谱划分算法：按第二特征向量排序后扫描前缀割，找最小导纳" p="L11 P19" />
  <Fig src="/img/m6/l11-p21-cheeger.jpg" cap="Cheeger 不等式：把代数指标 λ₂ 与组合瓶颈 φ(G) 死死锁在一起" p="L11 P21" />
</FigGrid>

::: def 图的导纳（Conductance）、扩张图与 Cheeger 不等式 @L11 P17–21
- **集合体积**<span class="en">Volume</span>：$\mathrm{vol}(S) := \sum_{v \in S} \deg(v)$；边界边集 $\delta(S)$ 为一端在 $S$、一端在 $V\setminus S$ 的边。
- **导纳**<span class="en">Conductance</span>：$\phi(S) := \frac{|\delta(S)|}{\mathrm{vol}(S)}$（对 $d$-正则图为 $\frac{|\delta(S)|}{d|S|}$）；全图导纳 $\phi(G) := \min_{S: \mathrm{vol}(S) \le m} \phi(S) \in [0, 1]$。
  - 若 $\phi(G)$ 为常数（无瓶颈），称为**扩张图**<span class="en">Expander Graph</span>；
  - 若存在 $\phi(S)$ 很小的集合 $S$，称为**稀疏割**<span class="en">Sparse Cut</span>（图像分割、社区发现、分治算法的核心）。
- **Cheeger 不等式**（对归一化拉普拉斯第二特征值 $\lambda_2$）：
  $$\frac{\lambda_2}{2} \le \phi(G) \le \sqrt{2\lambda_2}$$
  - **Easy direction**（$\lambda_2 \le 2\phi(G)$）：$\lambda_2$ 其实就是把寻找稀疏割的离散 0-1 指示向量松弛成连续实向量后的最小瑞利商，松弛只会让最小值更小 <Src p="L11 P21" />。
  - **Hard direction**（$\phi(G) \le \sqrt{2\lambda_2}$）：把连续最优解 $x$ 按坐标从大到小排序做阈值切分（即上方 `L11 P19` 的谱划分算法，称为 **Rounding 舍入**），一定能找到导纳不超过 $\sqrt{2\lambda_2}$ 的稀疏割！
:::

::: tldr
拉普拉斯矩阵把图变成弹簧网：最小特征值重数数出连通分量；第二、三特征向量给出 1D/2D 最优谱图画法；Cheeger 不等式保证 $\lambda_2$ 很小当且仅当图里藏着稀疏割。
:::

---

<div class="part-label">PART 4 · 谱间隔如何决定“多久洗匀”</div>

## 6.5 混合时间、谱间隔与环图 Lazy Random Walk（直击 H6 Q3） <Src p="L11 P22–28" />

回到 PART 1 留下的核心问题：**我们知道随机游走最终会收敛到 $\pi$，但到底要走多少步才算“洗匀”？** 答案几乎只取决于一个数字——**谱间隔**<span class="en">Spectral Gap</span>！

<FigGrid tall>
  <Fig src="/img/m6/l11-p24-dregular.jpg" cap="d-正则图的特征空间分析：α₂ < 1 对应连通性，αₙ > −1 对应非二分性" p="L11 P24" />
  <Fig src="/img/m6/l11-p25-lazy-eig.jpg" cap="Lazy Random Walk 把特征值整体压缩映射到 [0, 1]，彻底消灭负特征值" p="L11 P25" />
</FigGrid>

::: def ε-混合时间、谱间隔与收敛速度定理 @L11 P26–28
- **$\varepsilon$-混合时间**<span class="en">Mixing Time</span>：使最坏初始分布与稳态的 TV 距离不超过 $\varepsilon$ 的最小步数 $t$，即
  $$d_{\mathrm{TV}}(p_t, \pi) = \frac{1}{2}\|p_t - \pi\|_1 \le \varepsilon \quad (\text{等价于 } \|p_t - \pi\|_1 \le 2\varepsilon), \quad \forall p_0.$$
- **谱间隔**<span class="en">Spectral Gap</span>：设转移矩阵特征值为 $1 = \alpha_1 \ge \alpha_2 \ge \dots \ge \alpha_n \ge -1$，定义
  $$\lambda := \min\{1 - \alpha_2, \; 1 - |\alpha_n|\}.$$
  特别地，对 **Lazy Random Walk**（所有特征值非负 $\in [0,1]$），谱间隔简化为 $\lambda = 1 - \lambda_2(P) = \frac{\lambda_2(\mathcal{L})}{2}$！
- **混合时间上界定理（$d$-正则图）**<Src p="L11 P27–28" />：随机游走的 $\varepsilon$-混合时间最多为
  $$t_{\mathrm{mix}}(\varepsilon) \le \frac{1}{\lambda}\ln\left(\frac{n}{\varepsilon}\right) = O\!\left(\frac{1}{\lambda}\log\frac{n}{\varepsilon}\right).$$
  - **为什么是这个公式？（3 行核心证明）**：把初态按正交特征基展开 $p_0 = c_1 v_1 + \sum_{i=2}^n c_i v_i$（其中 $c_1 v_1 = \pi$）。$t$ 步后误差向量只剩非主分量 $p_t - \pi = \sum_{i=2}^n c_i \alpha_i^t v_i$。因 $|\alpha_i| \le 1 - \lambda$，由毕达哥拉斯定理与 $\|p_0\|_2 \le \|p_0\|_1 = 1$ 得 $\|p_t - \pi\|_2 \le (1-\lambda)^t$；再用 Cauchy–Schwarz（$\|u\|_1 \le \sqrt{n}\|u\|_2$）和 $1-\lambda \le e^{-\lambda}$ 得
    $$\|p_t - \pi\|_1 \le \sqrt{n}(1-\lambda)^t \le \sqrt{n}\, e^{-\lambda t}.$$
    令 $\sqrt{n}\,e^{-\lambda t} \le 2\varepsilon$（或保守取 $\le \varepsilon$），解得 $t \ge \frac{1}{\lambda}\ln\frac{\sqrt{n}}{2\varepsilon}$（课件统一写作上界 $\frac{1}{\lambda}\log\frac{n}{\varepsilon}$）。
  - 结合 Cheeger 不等式 $\lambda_2(\mathcal{L}) \ge \phi(G)^2/2$，可得 Lazy Random Walk 混合时间上界 $\frac{2}{\phi(G)^2}\log\frac{n}{\varepsilon}$ <Src p="L11 P28" />。
:::

<FigGrid>
  <Fig src="/img/m6/l11-p26-tv.jpg" cap="原课件 TV 距离几何图解：两分布曲线之间正负差值面积的一半" p="L11 P26" />
  <Fig src="/img/m6/l11-p28-mixing-cheeger.jpg" cap="混合时间、谱间隔与 Cheeger 导纳之间的桥梁" p="L11 P28" />
</FigGrid>

### 亲眼看环图 $C_n$ 上概率波如何慢悠悠爬过半圈

先看这支 **10 秒 Manim 微动画**，观察 $C_{12}$ 上一根孤立的概率尖峰如何摊平成绿色均匀圆环；再在下面的交互实验室里亲手切换 **普通游走 vs Lazy 游走**、改变环长 $n$，亲眼看看为什么偶环不加 Lazy 永远在震荡、以及 $n$ 越大混合为什么按 $n^2$ 变慢！

<ManimPlayer
  src="/media/m6/m6-cycle-walk-mixing.mp4"
  poster="/media/m6/m6-cycle-walk-mixing-poster.jpg"
  title="环图 C₁₂ 上的 Lazy Random Walk：概率尖峰沿环扩散至均匀稳态 π = 1/12"
  caption="每一步只有 1/4 概率顺时针走、1/4 逆时针走、1/2 原地不动，像一维热传导一样需要 Θ(n²) 步才能跨越 n/2 的半圈距离。"
/>

<M6WalkMixingLab />

::: hw [Homework #6 · 问题 #3] 环图 $C_n$ 上的 Lazy Random Walk 与混合时间 {#hw6-q3}
**原题**：设 $C_n$ 是 $n$ 个点的环图。考虑 $C_n$ 上的 lazy random walk，其转移矩阵为 $P = \frac{1}{2}I + \frac{1}{2}D^{-1}A$。由于 $C_n$ 是 2-正则图，因此 $P = \frac{1}{2}I + \frac{1}{4}A$。
*提示*：令 $\omega = \exp\!\left(\frac{2\pi i}{n}\right)$ 为一个 $n$ 次单位根，对于 $k = 0, 1, \dots, n-1$，考虑特征向量 $v_k$，其中第 $j$ 维 $v_k(j) = \omega^{kj}$。
1. 请写出 $P$ 的所有特征值。
2. 请写出该随机游走的稳态分布。
3. 证明当 $n$ 很大时，该随机游走的第二大特征值满足 $\lambda_2(P) = 1 - \Theta\!\left(\frac{1}{n^2}\right)$。
4. 使用 spectral gap 给出该随机游走的 $\varepsilon$-混合时间的上界，只需要给出关于 $n$ 和 $\varepsilon$ 的数量级即可。

---

#### 直观破题
- **为什么 DFT 傅里叶基 $v_k(j) = \omega^{kj}$ 天然就是环图 $C_n$ 的特征向量？** 把环图 $C_n$ 想成一条首尾相接的圆环琴弦，矩阵 $A$ 做的事就是“把每个点的值换成左右两个邻居之和”。复平面上的纯正弦波 $\omega^{kj}$ 无论左移一格（乘 $\omega^{-k}$）还是右移一格（乘 $\omega^{k}$），**波形完全不变，只是整体乘了一个复常数**！两者相加就是 $\omega^k + \omega^{-k} = 2\cos\frac{2\pi k}{n}$——这就是第 5 讲 FFT 单位根（`L5 P7–10`）在谱图论里的惊艳返场！
- **为什么 $\lambda_2(P)$ 离 1 只有 $\Theta(1/n^2)$？** 因为最平缓的波（$k=1$，绕一圈刚好起伏一次）相邻两点夹角只有 $\theta = \frac{2\pi}{n}$，由泰勒展开 $\cos\theta \approx 1 - \frac{\theta^2}{2}$，能量衰减慢到只有 $O(1/n^2)$，所以要混合均匀就需要它的倒数 $\Theta(n^2)$ 级别的步数！

---

#### 满分严谨解答

**第 1 问解答（$P$ 的全部特征值）：**
将 $C_n$ 的顶点按顺时针依次标号为 $0, 1, \dots, n-1$（下标均在模 $n$ 意义下计算）。对任意向量 $v \in \mathbb{C}^n$，邻接矩阵 $A$ 作用于 $v$ 的第 $j$ 维满足 $(Av)(j) = v(j-1) + v(j+1)$。

代入提示中的向量 $v_k$（$v_k(j) = \omega^{kj}$，$k = 0, 1, \dots, n-1$），计算 $(Pv_k)(j)$：
$$(Pv_k)(j) = \frac{1}{2}v_k(j) + \frac{1}{4}\bigl(v_k(j-1) + v_k(j+1)\bigr) = \frac{1}{2}\omega^{kj} + \frac{1}{4}\bigl(\omega^{k(j-1)} + \omega^{k(j+1)}\bigr)$$
$$= \left(\frac{1}{2} + \frac{\omega^k + \omega^{-k}}{4}\right) \omega^{kj}.$$
由 Euler 公式 $\omega^k + \omega^{-k} = e^{\frac{2\pi i k}{n}} + e^{-\frac{2\pi i k}{n}} = 2\cos\!\left(\frac{2\pi k}{n}\right)$，得：
$$(Pv_k)(j) = \left(\frac{1}{2} + \frac{1}{2}\cos\!\left(\frac{2\pi k}{n}\right)\right) v_k(j) = \cos^2\!\left(\frac{\pi k}{n}\right) v_k(j).$$
因为 $v_0, v_1, \dots, v_{n-1}$ 是 $n$ 阶离散傅里叶矩阵的列向量，两两正交（线性无关，`L5 P15`），故 $P$ 的全部 $n$ 个特征值（计重数）为：
$$\mu_k = \frac{1}{2} + \frac{1}{2}\cos\!\left(\frac{2\pi k}{n}\right) = \cos^2\!\left(\frac{\pi k}{n}\right), \qquad k = 0, 1, \dots, n-1.$$

---

**第 2 问解答（稳态分布）：**
$C_n$ 是连通的 $2$-正则无向图（$d_i = 2$，总边数 $m = n$）。直接验证均匀分布 $\pi = \left(\frac{1}{n}, \frac{1}{n}, \dots, \frac{1}{n}\right)$（行向量）：
$$(\pi P)(j) = \frac{1}{2}\pi(j) + \frac{1}{4}\pi(j-1) + \frac{1}{4}\pi(j+1) = \left(\frac{1}{2} + \frac{1}{4} + \frac{1}{4}\right)\frac{1}{n} = \frac{1}{n} = \pi(j).$$
又因为该 lazy random walk 是有限、不可约（$C_n$ 连通）且非周期的（每点有概率 $\frac{1}{2}$ 的自环），由马尔可夫链基本定理，其唯一稳态分布为均匀分布：
$$\vec{\pi} = \left(\frac{1}{n}, \frac{1}{n}, \dots, \frac{1}{n}\right) = \frac{1}{n}\mathbf{1}^\top.$$

---

**第 3 问证明（$\lambda_2(P) = 1 - \Theta(1/n^2)$）：**
考察 $\mu_k = \frac{1}{2} + \frac{1}{2}\cos\!\left(\frac{2\pi k}{n}\right)$（$k = 0, 1, \dots, n-1$）的大小排序：
- 当 $k = 0$ 时，$\cos(0) = 1$，取得最大特征值 $\lambda_1(P) = \mu_0 = 1$。
- 对其余 $k \in \{1, \dots, n-1\}$，由于 $\cos(\theta)$ 在 $[0, \pi]$ 上严格单调递减且满足 $\cos(2\pi - \theta) = \cos(\theta)$，距离 $0$ 或 $2\pi$ 最近的角度对应 $k = 1$ 和 $k = n-1$（当 $n \ge 3$ 时两者相等）。因此第二大特征值为：
  $$\lambda_2(P) = \mu_1 = \frac{1}{2} + \frac{1}{2}\cos\!\left(\frac{2\pi}{n}\right) = 1 - \sin^2\!\left(\frac{\pi}{n}\right).$$
当 $n \ge 3$ 时，$\theta := \frac{\pi}{n} \in \left(0, \frac{\pi}{3}\right]$。利用初等不等式（对所有 $\theta \in [0, \pi/2]$ 成立）：
$$\frac{2}{\pi}\theta \le \sin\theta \le \theta,$$
两边平方立刻得到：
$$\frac{4}{n^2} = \left(\frac{2}{\pi}\cdot\frac{\pi}{n}\right)^2 \le \sin^2\!\left(\frac{\pi}{n}\right) \le \left(\frac{\pi}{n}\right)^2 = \frac{\pi^2}{n^2}.$$
（也可由泰勒展开 $\cos\!\left(\frac{2\pi}{n}\right) = 1 - \frac{2\pi^2}{n^2} + O\!\left(\frac{1}{n^4}\right)$ 直接得 $1 - \lambda_2(P) = \frac{\pi^2}{n^2} + O\!\left(\frac{1}{n^4}\right)$。）
因此当 $n$ 很大时，严格满足：
$$1 - \lambda_2(P) = \Theta\!\left(\frac{1}{n^2}\right) \iff \lambda_2(P) = 1 - \Theta\!\left(\frac{1}{n^2}\right). \quad \blacksquare$$

---

**第 4 问解答（$\varepsilon$-混合时间上界）：**
由第 1 问，所有特征值满足 $\mu_k = \cos^2\!\left(\frac{\pi k}{n}\right) \ge 0$，因此最小特征值非负，$\lambda_n(P) \ge 0$，从而 $1 - |\lambda_n(P)| = 1 - \lambda_n(P) \ge 1 - \lambda_2(P)$。
故该 lazy random walk 的谱间隔（spectral gap）为：
$$\lambda = \min\{1 - \lambda_2(P), \; 1 - |\lambda_n(P)|\} = 1 - \lambda_2(P) = \Theta\!\left(\frac{1}{n^2}\right).$$
代入 $d$-正则图的混合时间上界定理（`L11 P27–28`）：
$$t_{\mathrm{mix}}(\varepsilon) \le \frac{1}{\lambda} \ln\!\left(\frac{n}{\varepsilon}\right)$$
即得 $\varepsilon$-混合时间的数量级上界为：
$$t_{\mathrm{mix}}(\varepsilon) = O\!\left(n^2 \log\!\left(\frac{n}{\varepsilon}\right)\right). \quad \blacksquare$$
:::

::: variant [期末高频变式] 问题 #3 如果换一张图怎么考？
1. **换完全图 $K_n$ 或完全二分图 $K_{m,m}$**：$K_n$ 的谱间隔是常数 $\Theta(1)$，所以混合时间骤降到 $O(\log(n/\varepsilon))$！
2. **换 $d$ 维超立方体 $Q_d$（$n=2^d$ 个点）**：Lazy random walk 特征值可由 $\pm 1$ 向量构造，谱间隔 $\lambda = \frac{1}{d} = \frac{1}{\log_2 n}$，混合时间仅 $O(\log n \cdot \log(n/\varepsilon))$！
3. **去掉 Lazy 问偶环 $C_{2k}$ 会发生什么**：此时 $k=n/2$ 处 $\mu_{n/2} = \cos(\pi) = -1$，谱间隔 $\lambda = \min\{1-\alpha_2, 1-|\alpha_n|\} = 0$，混合时间无穷大（永不收敛）！
:::

---

<div class="part-label">PART 5 · 多项式伪逆与零空间的“行指纹”</div>

## 6.6 拉普拉斯伪逆与连通分量算法（直击 H6 Q4） <Src p="L11 P11–14" />

为什么最后一道作业题把 **拉格朗日插值（L2）**、**矩阵多项式与伪逆（L7 / L9）** 和 **拉普拉斯零空间（L11）** 巧妙地缝到了一起？

先从直观上分别拆穿这两问的秘密：
1. **秘密 ①：矩阵多项式 $p(L)$ 干的只是“逐特征值涂色”！**
   记住第 7 讲（`L7 P23–24`）和第 9 讲（`L9 P2–7`）的核心魔法：因为实对称矩阵 $L = \sum_i \lambda_i v_i v_i^\top$，把任何多项式 $p(t)$ 作用到矩阵 $L$ 上，本质上就是把每个特征值 $\lambda_i$ 替换成 $p(\lambda_i)$，特征方向 $v_i$ 纹丝不动！
   那么 $L p(L)$ 就把每个特征值 $\lambda_i$ 变成 $\lambda_i p(\lambda_i)$：
   - 对非零特征值 $\lambda_i \ne 0$，拉格朗日插值专门保证 $\lambda_i p(\lambda_i) = 1$（完美还原为恒等变换！）；
   - 对零特征值 $\lambda = 0$，不管 $p(0)$ 是几，$0 \cdot p(0) = 0$（完美把零空间压成 0！）。
   所以对所有与零空间正交的向量 $\vec{x} \in (\ker L)^\perp$，$L p(L)\vec{x}$ 就是原封不动的 $\vec{x}$！
2. **秘密 ②：$\ker(L)$ 任意一组基的“行指纹”锁定连通分量！**
   回忆 `L11 P12–13`：对于一个有 $m$ 个连通分量 $V_1, \dots, V_m$ 的图，$L x = 0 \iff x^\top L x = \sum_{(i,j)\in E}(x_i - x_j)^2 = 0 \iff$ **$x$ 在每个连通分量内部都是常数！**
   这意味着：如果题目给你的是**任意**一组 $\ker(L)$ 的基 $u_1, \dots, u_m$（哪怕它们被做过各种旋转、线性混合，看起来全是乱七八糟的小数），把它们排成一个 $n \times m$ 矩阵 $U = [u_1, \dots, u_m]$，看它的第 $i$ 行 $r_i \in \mathbb{R}^m$：
   - **同分量的两个点 $i, j$**：每个基向量在它们上面取值都相同，所以**两行完全一模一样（$r_i = r_j$）**！
   - **不同分量的两个点 $i, j$**：若 $r_i = r_j$，那么 $\ker(L)$ 里所有向量在这两点上都只能取相同值——这与“指示向量 $\mathbf{1}_{V_a} \in \ker(L)$ 在 $i$ 处取 1、在 $j$ 处取 0”矛盾！所以**两行一定不同（$r_i \ne r_j$）**！

在下面的交互图里亲自点一下「按行指纹分组」，把这两个惊艳的直觉刻进脑子里！

<M6KernelComponentsLab />

::: hw [Homework #6 · 问题 #4] 拉普拉斯多项式伪逆与由 $\ker(L)$ 的基求连通分量 {#hw6-q4}
**原题**：对任意给定的一个 $n$ 个顶点的无向图 $G$，考虑其拉普拉斯矩阵 $L = D - A$。其中 $D$ 为对角线上是度数的矩阵，$A$ 为邻接矩阵。
假设拉普拉斯矩阵 $L$ 有 $k$ 个两两互不相同的、非零的特征值 $\lambda_1, \dots, \lambda_k$。由拉格朗日插值可知，存在唯一的次数最多为 $k-1$ 的多项式 $p$，使得对任意 $1 \le i \le k$，都有 $\lambda_i p(\lambda_i) = 1$。
1. 请证明：$p(L)$ 是 $L$ 的伪逆（pseudo-inverse）。换言之，$\forall \vec{x} \in \mathbb{R}^n$，若 $\vec{x} \in (\ker(L))^\perp$，即 $\vec{x}$ 与任意满足 $L\vec{v} = 0$ 的向量 $\vec{v}$ 正交，则有 $L p(L) \vec{x} = \vec{x}$。（提示：研究矩阵 $L p(L)$ 的特征值）
2. 回顾 $L$ 的零特征值重数等于图 $G$ 的连通分量个数。假设我们已知 $\ker(L)$ 的一组基 $u_1, \dots, u_m$。试设计一个算法，它的输入是 $u_1, \dots, u_m$，输出图 $G$ 的所有连通分量。

---

#### 满分严谨解答

**第 1 问证明（$p(L)$ 是 $L$ 的伪逆）：**
因为无向图的拉普拉斯矩阵 $L = D - A$ 是实对称矩阵，由谱定理，存在 $\mathbb{R}^n$ 的一组由 $L$ 的特征向量构成的标准正交基 $\{v_1, v_2, \dots, v_n\}$，对应的特征值记为 $\mu_1, \mu_2, \dots, \mu_n$（其中非零特征值全部取自集合 $\{\lambda_1, \dots, \lambda_k\}$，其余特征值为 $0$）。

1. **特征空间正交分解**：将标准正交基划分为两部分：
   - 对应零特征值的基向量构成 $\ker(L)$ 的一组标准正交基：$B_0 = \{v_j \mid \mu_j = 0\}$；
   - 对应非零特征值的基向量构成正交补 $(\ker(L))^\perp$ 的一组标准正交基：$B_+ = \{v_j \mid \mu_j \neq 0\}$。

2. **研究矩阵 $q(L) := L p(L)$ 在各特征向量上的作用**：
   令多项式 $q(t) := t p(t)$，则 $q(L) = L p(L)$。对 $L$ 的任意特征对 $(\mu_j, v_j)$，由矩阵多项式性质（`L7 P23`）有：
   $$L p(L) v_j = q(L) v_j = q(\mu_j) v_j = \mu_j p(\mu_j) v_j.$$
   - 若 $v_j \in B_+$，则 $\mu_j \in \{\lambda_1, \dots, \lambda_k\}$，根据题设多项式 $p$ 的性质有 $\mu_j p(\mu_j) = 1$，因此
     $$L p(L) v_j = 1 \cdot v_j = v_j.$$
   - （附注：若 $v_j \in B_0$，则 $\mu_j = 0$，有 $L p(L) v_j = 0 \cdot p(0) v_j = 0$，即 $L p(L)$ 正是到 $(\ker(L))^\perp$ 上的正交投影矩阵！）

3. **对任意 $\vec{x} \in (\ker(L))^\perp$ 验证**：
   因 $B_+$ 是 $(\ker(L))^\perp$ 的一组基，任意 $\vec{x} \in (\ker(L))^\perp$ 可唯一线性表出为
   $$\vec{x} = \sum_{v_j \in B_+} c_j v_j.$$
   两边左乘 $L p(L)$，由线性性得：
   $$L p(L) \vec{x} = \sum_{v_j \in B_+} c_j \bigl(L p(L) v_j\bigr) = \sum_{v_j \in B_+} c_j v_j = \vec{x}. \quad \blacksquare$$

*(注：若进一步要求严格满足 Moore–Penrose 伪逆在 $\ker(L)$ 上也为 $0$，则可令 $p(0)=0$ 即用 $L\tilde{p}(L)$ 插值；本题已明确定义“伪逆”意指对 $\forall \vec{x} \in (\ker(L))^\perp$ 有 $Lp(L)\vec{x} = \vec{x}$，上述证明完全充分严谨。)*

---

**第 2 问算法设计与证明（从 $\ker(L)$ 的任意基还原连通分量）：**

**关键刻画引理（行指纹定理）**：
设图 $G$ 的 $m$ 个连通分量分别为 $C_1, C_2, \dots, C_m$。构造 $n \times m$ 矩阵
$$U := [\,u_1, \; u_2, \; \dots, \; u_m\,] \in \mathbb{R}^{n \times m},$$
记 $U$ 的第 $i$ 行为行向量 $r_i := (u_1(i), u_2(i), \dots, u_m(i)) \in \mathbb{R}^m$（代表顶点 $i$ 的“行指纹”）。
**断言**：任意两顶点 $i, j \in V$ 属于同一个连通分量 $\iff r_i = r_j$。

- **证明 ($\Rightarrow$)**：假设 $i, j$ 在同一个连通分量中。对任意 $w \in \ker(L)$，由 $Lw = 0$ 得
  $$0 = w^\top L w = \sum_{(a,b)\in E} (w(a) - w(b))^2 \implies \forall (a,b) \in E, \; w(a) = w(b).$$
  沿连接 $i$ 与 $j$ 的路径递推，必有 $w(i) = w(j)$。将该结论分别应用于每个基向量 $u_1, \dots, u_m \in \ker(L)$，得 $u_t(i) = u_t(j)$（$\forall 1 \le t \le m$），即 $r_i = r_j$。
- **证明 ($\Leftarrow$，逆否命题)**：假设 $i \in C_a$、$j \in C_b$ 且 $C_a \neq C_b$。考虑连通分量 $C_a$ 的指示向量 $\mathbf{1}_{C_a} \in \mathbb{R}^n$（在 $C_a$ 内取 $1$，其余取 $0$）。显然 $\mathbf{1}_{C_a}^\top L \mathbf{1}_{C_a} = 0$，又 $L \succeq 0$，故 $\mathbf{1}_{C_a} \in \ker(L)$。
  因为 $\{u_1, \dots, u_m\}$ 是 $\ker(L)$ 的一组基，存在系数 $c_1, \dots, c_m \in \mathbb{R}$ 使得
  $$\mathbf{1}_{C_a} = \sum_{t=1}^m c_t u_t = U c.$$
  考察该向量在第 $i$ 维和第 $j$ 维的取值：
  $$r_i \cdot c = \mathbf{1}_{C_a}(i) = 1 \neq 0 = \mathbf{1}_{C_a}(j) = r_j \cdot c.$$
  既然 $r_i \cdot c \neq r_j \cdot c$，则必有 $r_i \neq r_j$！

**算法描述（行指纹聚类 / 排序分组）**：
1. **构造行指纹**：将输入的 $m$ 个基向量按列拼成矩阵 $U = [u_1, \dots, u_m] \in \mathbb{R}^{n \times m}$，读取每个顶点 $i \in \{1, \dots, n\}$ 对应的行向量 $r_i \in \mathbb{R}^m$。
2. **按行向量分组**：
   - **精确算术版本**：将所有顶点按行向量 $r_i$ 的字典序排序（耗时 $O(nm \log n)$），或者直接维护当前已发现的至多 $m$ 个不同代表行向量（对每个顶点 $i$ 顺序比对代表向量，耗时 $O(nm^2)$；哈希分组期望 $O(nm)$）。将行向量完全相等的顶点归入同一个集合。
   - **有限精度数值注记**：若基向量存在浮点舍入误差，则以阈值判定 $\|r_i - r_j\|_2 \le \epsilon$ 归为同一等价类。
3. **输出**：算法必然恰好得到 $m$ 个非空等价类，直接输出这 $m$ 个顶点集合，它们正是图 $G$ 的全部连通分量。 $\blacksquare$

*(注：另一种等价思路是对 $U^\top$ 做高斯消元化成行最简形 RREF，同样等价于比较 $U$ 的各行是否相等，而直接比较行指纹更简洁高效、仅需 $O(nm \log n)$ 或期望 $O(nm)$！)*
:::

::: variant [期末高频变式] 问题 #4 如果改一改怎么考？
1. **改问归一化拉普拉斯 $\mathcal{L}$ 的 $\ker(\mathcal{L})$ 给定基求连通分量**：**陷阱！** $\mathcal{L}$ 的零特征向量是 $D^{1/2}\mathbf{1}_{C_a}$ 而不是 $\mathbf{1}_{C_a}$，所以同一连通分量内的行向量不再相等，而是**成正比（共线）**，且比例系数为 $\sqrt{d_i} : \sqrt{d_j}$！因此算法需改为先将每个行向量 $r_i$ 归一化（$r_i / \|r_i\|_2$），再按方向相同分组（或先左乘 $D^{-1/2}$ 还原为 $\ker(L)$）！
2. **改问用 $p(L)$ 解拉普拉斯线性系统 $Lx = b$**：只要 $b \in (\ker L)^\perp$（对连通图即 $\sum b_i = 0$），$x = p(L)b$ 就是一个解；结合第 9 讲（`L9 P26–29`），共轭梯度法正是用低次 Krylov 多项式去逼近这个 $p(L)$！
:::

---

在 [A7 Q1 · 等效电阻的三角不等式](/modules/m7-resistance-lp#hw7-q1) 中，我们会把 $L^\dagger$ 用到电路里，求单位电流产生的电势差。

## ★ 本章考前速记

:::: recap
::: card 1. 矩阵字典（绝不混记号）
- 邻接矩阵 $A$：实对称，$\alpha_1 \in [d_{\mathrm{avg}}, d_{\max}]$；二分图 $\iff$ 谱关于 0 对称
- 游走转移阵：$W = AD^{-1}$（列向量），$P = D^{-1}A$（行向量），都相似于 $\mathcal{A} = D^{-1/2}AD^{-1/2}$
- 拉普拉斯：$L = D - A = \sum_e b_e b_e^\top \succeq 0$，$x^\top L x = \sum_{ij\in E}(x_i-x_j)^2$
- 归一化拉普拉斯：$\mathcal{L} = D^{-1/2}LD^{-1/2} = I - \mathcal{A}$，特征值在 $[0, 2]$，零特征向量 $D^{1/2}\mathbf{1}$
:::
::: card 2. 随机游走与混合时间
- 不可约 + 非周期 $\implies$ 唯一稳态 $\pi$ 且 $\pi_i = 1/h_i$
- 无向图稳态 $\pi_i = \frac{d_i}{2m}$；$d$-正则图为均匀分布 $\frac{1}{n}\mathbf{1}$
- Lazy 游走 $\frac{1}{2}I + \frac{1}{2}W$：特征值 $\frac{1+\alpha_i}{2} \in [0,1]$，消除二分图震荡
- 谱间隔 $\lambda = \min\{1-\alpha_2, 1-|\alpha_n|\}$，混合时间上界 $\frac{1}{\lambda}\log\frac{n}{\varepsilon}$
:::
::: card 3. H6 四大必杀套路
- **Q1 谱嵌入**：$z = D^{1/2}x$；Courant–Fischer $\implies$ 1D 取 $v_2$，2D 取 $v_2, v_3$；$z \perp D^{1/2}\mathbf{1} \iff \sum d_i x_i = 0$
- **Q2 $\alpha_1$ 与独立数**：测试向量 $\mathbf{1}$ 得 $\alpha_1 \ge d_{\mathrm{avg}}$；诱导子图 $\alpha_1$ 单调不增 + 最小度贪心得 $|I| \ge \frac{|V|}{\lfloor \alpha_1 \rfloor + 1}$
- **Q3 环图 $C_n$**：单位根基 $v_k(j)=\omega^{kj} \implies \mu_k = \frac{1+\cos(2\pi k/n)}{2}$；$1-\lambda_2 = \sin^2(\pi/n) = \Theta(1/n^2) \implies O(n^2\log(n/\varepsilon))$
- **Q4 伪逆与连通分量**：$Lp(L)v_j = \mu_j p(\mu_j) v_j$；$\ker(L)$ 任意基拼矩阵 $U$，同分量 $\iff$ 行指纹 $r_i = r_j$
:::
::: card 4. Cheeger 不等式桥梁
- 导纳 $\phi(S) = \frac{|\delta(S)|}{\mathrm{vol}(S)}$，全图 $\phi(G) = \min_{\mathrm{vol}(S)\le m} \phi(S)$
- $\frac{\lambda_2(\mathcal{L})}{2} \le \phi(G) \le \sqrt{2\lambda_2(\mathcal{L})}$
- 组合瓶颈小 $\iff \lambda_2$ 小 $\iff$ 谱间隔小 $\iff$ 随机游走混合慢
:::
::::

### 参考来源
- 刘景铖，《计算方法 (Fall 2026)》讲义：`计算方法10-2026.pdf`（P1–P25）、`计算方法11-2026.pdf`（P1–P30）、`计算方法7-2026Fall.pdf`（P11–P24）、`计算方法5-2026Fall.pdf`（P7–P15）、`计算方法9-2026.pdf`（P2–P7）。
- 课程作业：`Computational Method Fall 2026 Assignments 6.pdf`（Homework #6）。
- Nisheeth K. Vishnoi, *Lx = b: Laplacian Solvers and Their Algorithmic Applications*.
