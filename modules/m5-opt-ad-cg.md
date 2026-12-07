<div class="lec-kicker">NUMERICAL METHODS · MODULE 05</div>

# 优化视角：多元微分、自动微分与共轭梯度

<p class="lead">数值计算里有两把锋利的手术刀：一把负责把成千上万步程序自动拆成有向无环图，只花一次前向加一次反向的代价就算出百万维梯度；另一把则把线性方程组 $Ax=b$ 翻面看作二次能量的极小化问题，告别最速下降在狭长山谷里反复撞壁的锯齿，沿着 $A$-共轭方向直抵谷底。</p>

<Chips :items="['覆盖课件：L10(Fall)（42 页）+ L9（33 页）', '直击作业：H4 Q7 · H4 Q10 · H5 Q2', '1 支 Manim 几何微动画', '4 个交互实验室', '13 张原课件精剪原图']" />

<div class="ctrl"><RevealAll /><span class="muted" style="font-size:13px">图例：<span class="src">L10(Fall) P9</span> / <span class="src">L9 P27</span> 为原课件 PDF 页码 · Q 卡片先想再看 · 点击任意原图可放大</span></div>

::: hw [本章靶向导航] 学完本章你将彻底拿下以下 3 道作业母题
- **[H4 问题 #7](#hw4-q7)**：$L_1$ 范数软阈值算子与非平方 $L_2$ 范数正则化 $\min_{x\in\mathbb{R}^n}\frac{1}{2}\|x-v\|_2^2+\lambda\|x\|_2$ 的极坐标分解、最优方向证明与分段闭式解。
- **[H4 问题 #10](#hw4-q10)**：Schulz 矩阵求逆迭代 $X_{k+1} = X_k(2I - AX_k)$ 的残差二次递推 $R_{k+1} = R_k^2$、$\|R_0\|_2 < 1$ 收敛证明及规避直接分解的计算优势。
- **[H5 问题 #2](#hw5-q2)**：共轭梯度法第一步在 $\mathrm{span}\{b\}$ 上最小化 $A$-范数误差 vs $2$-范数误差的精确推导，以及为何 $A$-范数可算而 $2$-范数不可算。
:::

::: prin [课前热身 · 延伸可视化视频] 自动微分与共轭梯度几何直觉
- **3Blue1Brown《深度学习之反向传播算法（直观篇 + 微积分篇）》**：[B站官方双语](https://www.bilibili.com/video/BV16x411V7Qg) ｜ YouTube 原片：[直观篇 Ch.3](https://www.youtube.com/watch?v=Ilg3gGewQ5U) / [微积分篇 Ch.4](https://www.youtube.com/watch?v=tIeHLnjs5U8)
  - *推荐理由*：链式法则沿计算图反向回传梯度的最佳视觉入门。
- **共轭梯度法可视化与推导**：[YouTube《Conjugate Gradient Method Explained Visually》](https://www.youtube.com/watch?v=KmPgR3Ns0aI) ｜ [B站《最优化方法：共轭梯度法》](https://www.bilibili.com/video/BV1mT4m1S7S6) ｜ [B站《梯度下降 3D 可视化（峡谷锯齿铺垫）》](https://www.bilibili.com/video/BV18P4y1j7uH)
  - *推荐理由*：对比最速下降之字形震荡与 $A$-共轭方向两步收敛，衔接 A5 Q2。
:::

---

<div class="part-label">PART 1 · 把微分看作局部线性映射，把链式法则变成图算法</div>

## 5.1 多元微分、Jacobian 与梯度 <Src p="L10(Fall) P3–8, P39" />

回顾前几讲，导数反复出现在我们的核心算法里：第 1 讲 Newton 法用切线 $f(x+h)\approx f(x)+f'(x)h$ 逼近非线性方程的根；第 4 讲最小二乘用一阶展开得到 $\nabla\|Ax-b\|_2^2 = 2A^\top(Ax-b)$ <Src p="L10(Fall) P3" />。

但到了大规模计算与机器学习场景，一个函数 $F:\mathbb{R}^n \to \mathbb{R}$ 往往不是一行解析公式，而是由几千上万步线性变换、非线性激活拼成的**计算程序**。于是本讲直击一个极其实用的算法问题：**如果算一次 $F(x)$ 的代价可以接受，那么求全部 $n$ 个偏导数，是否非得把程序重跑 $n$ 遍不可？** <Src p="L10(Fall) P4" />

要回答这个问题，先把多元微分的几何图像擦亮：**微分不是背偏导数表，而是用最贴合的线性变换去逼近函数在一点附近的局部扭曲。**

::: def 多元可微、Jacobian 矩阵与梯度 @L10(Fall) P5–8
1. **可微性与 Jacobian 矩阵**<span class="en">Jacobian Matrix</span>：对映射 $f:\mathbb{R}^n \to \mathbb{R}^m$，若在 $x\in\mathbb{R}^n$ 处存在线性映射 $J_f(x):\mathbb{R}^n\to\mathbb{R}^m$ 使得
   $$f(x+h) = f(x) + J_f(x)\,h + o(\|h\|_2)$$
   则称 $f$ 在 $x$ 处可微。在标准基下，$J_f(x) \in \mathbb{R}^{m\times n}$ 的第 $(i,j)$ 元就是 $\frac{\partial f_i}{\partial x_j}(x)$：
   $$J_f(x) = \begin{pmatrix} \frac{\partial f_1}{\partial x_1} & \cdots & \frac{\partial f_1}{\partial x_n} \\ \vdots & \ddots & \vdots \\ \frac{\partial f_m}{\partial x_1} & \cdots & \frac{\partial f_m}{\partial x_n} \end{pmatrix} \in \mathbb{R}^{m\times n}.$$
   - **列视角**：输入扰动 $h \in \mathbb{R}^n$ 经过 $J_f(x)$ 变成一阶输出扰动 $J_f(x)h \in \mathbb{R}^m$；特别地，第 $j$ 列 $J_f(x)e_j$ 就是沿第 $j$ 个坐标方向 $e_j$ 的变化率 <Src p="L10(Fall) P7" />。
2. **标量输出时的梯度**<span class="en">Gradient</span>：当 $m=1$（即标量函数 $F:\mathbb{R}^n\to\mathbb{R}$）时，按欧氏内积定义 $F(x+h) = F(x) + \langle \nabla F(x), h\rangle + o(\|h\|_2)$，因此：
   $$J_F(x) \in \mathbb{R}^{1\times n}, \qquad \nabla F(x) = J_F(x)^\top \in \mathbb{R}^n.$$
   记住维度防踩坑：**梯度是列向量，Jacobian 是行矩阵** <Src p="L10(Fall) P6" />。
3. **多元链式法则**<span class="en">Multivariable Chain Rule</span>：若 $g:\mathbb{R}^n\to\mathbb{R}^p$ 与 $f:\mathbb{R}^p\to\mathbb{R}^m$ 可微，$F = f \circ g$，则两次局部线性化复合直接给出矩阵乘法：
   $$J_F(x) = \underbrace{J_f(g(x))}_{m\times p}\,\underbrace{J_g(x)}_{p\times n}.$$
   **顺序绝不能反**：扰动先穿过内层 $J_g$，再穿过外层 $J_f$ <Src p="L10(Fall) P8" />。
:::

::: warn [严密性辨析] 所有方向导数都存在，就一定可微吗？ @L10(Fall) P39
**不一定！** 可微要求存在**同一个线性映射** $J_f(x)$ 统一描述所有方向的一阶变化。看课件补充反例：
$$f(x,y) = \begin{cases} \dfrac{x^3}{x^2+y^2}, & (x,y)\neq (0,0), \\[6pt] 0, & (x,y)=(0,0). \end{cases}$$
在原点沿任意非零方向 $(a,b)$ 的方向导数为 $\lim_{t\to 0}\frac{f(ta,tb)-f(0,0)}{t} = \frac{a^3}{a^2+b^2}$——每个方向的方向导数都存在，但它是关于 $(a,b)$ 的**非线性**函数，不可能写成 $c_1 a + c_2 b$，因此 $f$ 在原点**不可微**！
:::

::: qa 维度快检：若 $g:\mathbb{R}^{1000}\to\mathbb{R}^{20}$，$f:\mathbb{R}^{20}\to\mathbb{R}$，复合后 $J_F = J_f J_g$，三个 Jacobian 各自几行几列？ @L10(Fall) P8
$J_g$ 是 $20\times 1000$，$J_f$ 是 $1\times 20$，乘积 $J_F = J_f J_g$ 是 $1\times 1000$。注意：如果我们从左往右先用 $1\times 20$ 的行向量去乘 $20\times 1000$，每一步都只是**向量乘矩阵**；这正是后面反向模式自动微分暴击前向模式的数学伏笔！
:::

---

## 5.2 计算图与两种自动微分：前向 JVP vs 反向 VJP <Src p="L10(Fall) P9–29, P36, P42" />

把表达式 $F(a,b,c) = (ab+c)^2$ 拆成三步原子运算：$u = ab$、$v = u+c$、$F = v^2$，画成一张**计算图**<span class="en">Computational Graph</span>——一个**有向无环图**<span class="en">DAG, Directed Acyclic Graph</span>。每个节点执行一个简单操作，箭头指明数据依赖，公共子表达式只算一次、全图共享 <Src p="L10(Fall) P9–10" />。

<Fig src="/img/m5/l10f-p09-comp-graph.jpg" cap="计算图直观：输入 (a,b,c) 按拓扑顺序依次流过 u=ab、v=u+c、F=v²，公共中间量只计算一次" p="L10(Fall) P9" size="md" />

既然整段程序都是由极少数基本运算拼装而成，我们就只需要为每个基本运算备好一套**局部求导规则** <Src p="L10(Fall) P11, P18" />：

| 基本操作 | 前向求值 | 前向模式（传播切向量 $\dot x$，JVP） | 反向模式（累加伴随量 $\bar x$，VJP） |
|---|---|---|---|
| 线性映射 | $y = Ax$ | $\dot y = A\dot x$ | $\bar x \mathrel{+}= A^\top \bar y$（若 $A$ 为参数：$\nabla_A L \mathrel{+}= \bar y x^\top$） |
| 标量加法 | $z = x + y$ | $\dot z = \dot x + \dot y$ | $\bar x \mathrel{+}= \bar z, \quad \bar y \mathrel{+}= \bar z$ |
| 标量乘法 | $z = xy$ | $\dot z = y\dot x + x\dot y$ | $\bar x \mathrel{+}= y\bar z, \quad \bar y \mathrel{+}= x\bar z$ |
| 单变量函数 | $z = \phi(x)$ | $\dot z = \phi'(x)\dot x$ | $\bar x \mathrel{+}= \phi'(x)\bar z$ |

### 5.2.1 为什么会有“前向”与“反向”两种自动微分？ <Src p="L10(Fall) P12–24" />

设复合程序 $F = f_k \circ \dots \circ f_2 \circ f_1$，各步局部 Jacobian 为 $J_1, \dots, J_k$。链式法则给出长连乘：
$$J_F = J_k \cdots J_2 J_1.$$
矩阵乘法**不能交换顺序，却完全满足结合律**！正是结合括号的两种打法，生出了**自动微分**<span class="en">Automatic Differentiation, AD</span>的两大流派：

1. **前向模式**<span class="en">Forward Mode</span>——计算**Jacobian–向量积**<span class="en">Jacobian–Vector Product, JVP</span> <Src p="L10(Fall) P12–15" />：
   给输入选定一个扰动方向 $p \in \mathbb{R}^n$（参数曲线 $x(t)=x+tp$，$\dot x = p$），**从右往左加括号**：
   $$\dot y = J_k\bigl(\cdots (J_2(J_1 p))\cdots\bigr) = J_F(x)\,p.$$
   按计算图**拓扑顺序**一边算原值、一边算导数（$\dot u = b\dot a + a\dot b \to \dot v = \dot u + \dot c \to \dot F = 2v\dot v$）。例如在 $(a,b,c)=(2,3,1)$ 处：
   - 取 $p = e_1 = (1,0,0)^\top$，得 $(u,\dot u)=(6,3)\to(v,\dot v)=(7,3)\to(F,\dot F)=(49,42)$，即 $\frac{\partial F}{\partial a}=42$；
   - 取斜方向 $p=(1,1,-1)^\top$，一次扫描得 $\dot u=5,\dot v=4,\dot F=56$（方向导数 $\nabla F\cdot p = 42+28-14=56$）。
   - **局限**：每次前向只得 Jacobian 的**一列**（一个方向）。要拿全 $n$ 个偏导数，必须分别以 $e_1,\dots,e_n$ 跑 **$n$ 遍**！适合输入维数极少、输出维数极大的情形（$n \ll m$）。

2. **反向模式**<span class="en">Reverse Mode</span>——计算**向量–Jacobian 积**<span class="en">Vector–Jacobian Product, VJP</span> <Src p="L10(Fall) P16–24, P42" />：
   给定标量目标 $L$，为每个中间变量 $z$ 定义其**伴随量**<span class="en">Adjoint</span> $\bar z := \nabla_z L$，度量最终目标 $L$ 对中间变量 $z$ 的敏感度。
   若 $z = f(x)$，对任意扰动 $h$，由内积转置立刻推得核心公式 <Src p="L10(Fall) P17" />：
   $$\mathrm{d}L = \langle \bar z, \mathrm{d}z \rangle = \langle \bar z, J_f(x)h \rangle = \langle J_f(x)^\top \bar z, h \rangle \implies \bar x = J_f(x)^\top \bar z.$$
   于是对整条链，**从左往右加括号**（转置为列向量形式）：
   $$\nabla F(x) = J_1^\top\bigl(\cdots (J_k^\top w)\cdots\bigr), \qquad \text{标量输出取 } w = \bar L = 1.$$
   在 $(a,b,c)=(2,3,1)$ 处，先做一遍前向记住 $u=6,v=7,F=49$；再从 $\bar F = 1$ 出发按**逆拓扑序**扫一遍：
   $$\bar v = 2v\bar F = 14 \implies (\bar u, \bar c) = (14, 14) \implies (\bar a, \bar b) = (b\bar u, a\bar u) = (42, 28).$$
   **只扫一次反向，全部 3 个偏导数 $(42, 28, 14)^\top$ 一次性全部出锅！**

<FigGrid>
  <Fig src="/img/m5/l10f-p20-dag-branch.jpg" cap="计算图分叉时的黄金铁律：x 同时影响多条路径，反向传播必须用 += 累加所有后继贡献，绝不能覆盖" p="L10(Fall) P20" />
  <Fig src="/img/m5/l10f-p24-chain-modes.jpg" cap="结合律的分岔口：前向模式逐层右乘方向 p（JVP），反向模式逐层左乘敏感度 w（VJP），均无需显式拼出完整 Jacobian" p="L10(Fall) P24" />
</FigGrid>

::: prin [本质洞察] 为什么说反向传播就是 DAG 上的动态规划？ @L10(Fall) P21, P42
计算图是一张一般 DAG，不是单链。当某个结点 $z_i$ 被多个后继结点 $z_j$ 使用时，多元链式法则给出
$$\bar z_i = \sum_{j:\, i \to j} \left(\frac{\partial z_j}{\partial z_i}\right)^\top \bar z_j.$$
1. **前向按拓扑序**算出所有结点值并缓存，共享公共子表达式；
2. **初始化** $\bar L = 1$，其余所有伴随量清零；
3. **反向按逆拓扑序**遍历：轮到结点 $z_i$ 时，它的全部后继 $z_j$ 必然都已经算好，只需把局部贡献用 `+=` 累加进每个前驱的伴随量。按逆拓扑序归纳立证正确性——**这根本不是神经网络的专利，它就是“链式法则 + DAG 动态规划”！**
:::

动手在下面的交互计算图里亲手步进一遍原课件的两大经典案例——尤其是例 2 $F(x,y)=\sin(xy)+x^2$（`L10(Fall) P22–23`）中 $x$ 在分叉口如何把两条路径的梯度相加！

<M5AutoDiffGraphLab />

### 5.2.2 矩阵乘法与矩阵参数的梯度：秩-1 外积的惊艳回归 <Src p="L10(Fall) P25–29, P36" />

实际计算中基本节点常常不是标量，而是矩阵向量乘法 $y = Ax$（$A\in\mathbb{R}^{m\times n}$）。把刚才的法则无缝升级：
1. **固定矩阵 $A$，对向量 $x$ 求导**<Src p="L10(Fall) P25" />：前向 $\dot y = Ap$；反向 $\bar x = A^\top \bar y$。哪怕 $A$ 是百万阶稀疏矩阵，也只需一次稀疏矩阵乘向量，绝不展开 Jacobian！
2. **矩阵 $A$ 本身也是参数时**<Src p="L10(Fall) P26" />：把联合扰动 $(A+\Delta A)(x+\Delta x) - Ax = (\Delta A)x + A\Delta x + (\Delta A)(\Delta x)$ 的二阶小量略去，标量损失 $L(y)$ 的一阶变化为
   $$\mathrm{d}L = \bar y^\top (\mathrm{d}A) x + (A^\top \bar y)^\top \mathrm{d}x = \langle \bar y x^\top, \mathrm{d}A \rangle_F + \langle A^\top \bar y, \mathrm{d}x \rangle.$$
   在 Frobenius 内积 $\langle B, C\rangle_F = \sum_{i,j} B_{ij} C_{ij}$ 下，立刻读出矩阵梯度：
   $$\nabla_A L = \bar y x^\top \in \mathbb{R}^{m\times n} \quad \text{（逐元为 }\frac{\partial L}{\partial A_{ij}} = \bar y_i x_j\text{，秩至多为 1 的外积！）}$$
3. **两行秒杀最小二乘与两层网络**<Src p="L10(Fall) P27, P29, P36" />：
   - **最小二乘**：把 $F(x) = \frac{1}{2}\|Ax-b\|_2^2$ 拆成 $x \xrightarrow{r=Ax-b} r \xrightarrow{F=\frac{1}{2}r^\top r} F$，反向两行：$\bar r = r$，$\bar x = A^\top \bar r = A^\top(Ax-b)$，一秒回扣第 4 讲正规方程 $A^\top(Ax-b)=0$！
   - **线性层 + 逐坐标非线性**（$h = \phi(W_1 x),\, y = W_2 h,\, L = \frac{1}{2}\|y-t\|_2^2$）：因为逐坐标映射 $\phi$ 的 Jacobian 是对角阵 $\mathrm{diag}(\phi'(z_i))$，反向就是逐坐标哈达玛积 $\odot$：
     $$\bar y = y-t, \quad \bar h = W_2^\top \bar y, \quad \bar z_1 = \bar h \odot \phi'(W_1 x), \quad \nabla_{W_2} L = \bar y h^\top, \quad \nabla_{W_1} L = \bar z_1 x^\top, \quad \nabla_x L = W_1^\top \bar z_1.$$
     深度学习里大名鼎鼎的**反向传播**<span class="en">Backpropagation</span>，只不过是把 VJP 规则逐层贴在计算图上，根本无需另立理论 <Src p="L10(Fall) P36" />。

---

## 5.3 复杂度、数值稳定性、不可微点与进阶求导 <Src p="L10(Fall) P30–35, P37–38, P40–41" />

很多人第一次听说自动微分，容易把它和**有限差分**<span class="en">Finite Difference</span>或**符号微分**<span class="en">Symbolic Differentiation</span>混为一谈。三者的本质分野一眼看清 <Src p="L10(Fall) P30" />：

| 求导范式 | 工作原理 | 精度特性 | 标量输出 $F:\mathbb{R}^n\to\mathbb{R}$ 全梯度代价 |
|---|---|---|---|
| **有限差分** | $\frac{F(x+he_i)-F(x)}{h}$ | 同时受截断误差 $O(h)$ 与舍入误差 $O(u/h)$ 夹击 | 至少需 $n+1$ 次函数求值，$O(nT)$ |
| **符号微分** | 对公式做代数改写生成导数表达式 | 解析精确，但容易“表达式膨胀”且难处理程序控制流 | 未复用公共子式时可能指数膨胀 |
| **自动微分（反向）** | 沿程序执行图传递局部导数（VJP） | **无截断误差**，保持机器浮点精度（但仍受稳定性与条件数制约） | **仅 $O(T)$（常数倍于一次前向求值）**，需 $O(T)$ 缓存 |

<FigGrid>
  <Fig src="/img/m5/l10f-p31-fd-error.jpg" cap="有限差分的 V 型误差陷阱：h 太大截断误差主导，h 太小相近数相减被 1/h 放大，最优折中仅达 h ≍ √u ≈ 10⁻⁸（精度白白折损一半！）" p="L10(Fall) P31" />
  <Fig src="/img/m5/l10f-p32-cost-compare.jpg" cap="复杂度对比：当输入维数 n 巨大、输出为标量时，反向模式以 O(T) 时间完胜前向模式 O(nT)，代价是需保存前向中间结果（O(T) 空间）" p="L10(Fall) P32" />
</FigGrid>

::: warn [高能避坑] 自动微分 ≠ 自动数值稳定！ @L10(Fall) P33–34
自动微分只是忠实地沿着你的代码执行链式法则，它**无法修复**不稳定的前向实现！看 Softplus 函数：
$$s(x) = \log(1 + e^x) = x + \log(1 + e^{-x}) \qquad (x > 0).$$
若直接按左式写程序并在双精度下代入 $x=1000$：$e^{1000}$ 立刻溢出成 `Inf`，反向传播计算 $e^x \cdot \frac{1}{1+e^x}$ 时变成 `Inf * 0 = NaN`！而改写为等价的稳定形式 $x + \log(1+e^{-x})$ 后，$e^{-1000}$ 下溢为 $0$，函数值与导数 $s'(x) = 1 - \frac{e^{-x}}{1+e^{-x}} \approx 1$ 全程稳定！
:::

<Fig src="/img/m5/l10f-p33-softplus-stability.jpg" cap="等价的数学公式，截然不同的浮点命运：AD 不能替代数值稳定性分析" p="L10(Fall) P33" size="md" />

### 工程实战中的四大进阶技巧 <Src p="L10(Fall) P37–38, P40–41" />

1. **检查点技术**<span class="en">Checkpointing</span>（时间换空间，<Src p="L10(Fall) P37" />）：当计算链极长（如深层网络或展开多步幂迭代）存不下全部 $O(T)$ 中间结果时，只保存少量关键检查点，反向扫描到缺失段时临时重算前向。
2. **Hessian–向量积**<span class="en">Hessian–Vector Product, HVP</span>（<Src p="L10(Fall) P38" />）：若需计算二阶导与方向之积 $H_F(x)p = \nabla^2 F(x)p$，无需构造庞大的 $n\times n$ Hessian 矩阵——只需先用**反向模式**定义梯度算子 $g(x)=\nabla F(x)$，再对 $g$ 做一次**前向模式**（Forward-over-Reverse）：$J_g(x)p = \nabla^2 F(x)p$！代价仍与单次前向同阶！
3. **不可微结点**<Src p="L10(Fall) P40" />：例如 ReLU 激活 $r(x)=\max\{0,x\}$ 或绝对值 $|x|$ 在 $x=0$ 处经典导数不存在。软件框架在 $x=0$ 处会按约定赋一个次导数值（如 $0$），但这只是规则约定，不可与经典链式法则混为一谈——面对非光滑优化问题，必须用专门的分析工具（见下方 **5.5 节 H4 问题 #7**）。
4. **隐式求导**<span class="en">Implicit Differentiation</span>（<Src p="L10(Fall) P41" />）：若 $x(\theta)$ 由方程 $G(x,\theta)=0$ 隐式定义且 $J_x G$ 可逆，直接微分得 $\frac{\mathrm{d}x}{\mathrm{d}\theta} = -(J_x G)^{-1} J_\theta G$。例如对线性系统 $A(\theta)x(\theta)=b(\theta)$ 求导，只需解同一个系数矩阵的线性方程 $A\dot x = \dot b - \dot A x$，而不必把求解器的几百步迭代全部展开进计算图！

::: tldr
自动微分不是有限差分也不是符号展开，而是把链式法则写成 DAG 上的局部传递：前向算 JVP 适合少量输入方向，反向算 VJP 以一次扫描 $O(T)$ 拿下全部标量梯度，但分叉处必须 `+=` 累加，且永远离不开数值稳定性审查。
:::

---

<div class="part-label">PART 2 · 优化视角：极值条件、凸性与非光滑正则化</div>

## 5.4 无约束优化：驻点、Hessian 与凸性 <Src p="L9 P10–18" />

自动微分让我们能以极低代价算出梯度 $\nabla f(x)$。但**梯度算得快，不代表沿着负梯度走就能快步到达谷底！** 现在我们切换视角，进入第 9 讲的核心主题——**把数值线性代数与科学计算统一放进最优化框架** <Src p="L9 P10" />：最小二乘、向量投影、最小范数伪逆、对称矩阵特征值（Rayleigh 商）、主成分分析（PCA）、线性规划乃至组合优化，全都是最小化某个目标函数 $f(x)$。

::: def 全局/局部最优解与微积分极值条件 @L9 P11–14
给定光滑函数 $f:\mathbb{R}^n \to \mathbb{R}$：
1. **全局极小值**<span class="en">Global Minimum</span>：$f(x) \ge f(x^*),\;\forall x\in\mathbb{R}^n$；**局部极小值**<span class="en">Local Minimum</span>：$\exists \delta>0$ 使对所有 $\|x-x^*\|<\delta$ 有 $f(x)\ge f(x^*)$。
2. **一阶必要条件**：由一阶展开 $f(x_0 + \alpha \nabla f(x_0)) \approx f(x_0) + \alpha \|\nabla f(x_0)\|_2^2$，只要 $\nabla f(x_0) \neq 0$，取微小负步长 $\alpha < 0$ 就能让函数值严格下降。因此任何极值点必为**驻点**<span class="en">Stationary Point</span>：$\nabla f(x_0) = 0$。
3. **二阶泰勒展开与 Hessian 判别**<span class="en">Hessian Matrix</span>：记 $H_f(x) = \nabla^2 f(x)$（第 $(i,j)$ 元为 $\frac{\partial^2 f}{\partial x_i \partial x_j}$），则
   $$f(x) \approx f(x_0) + \nabla f(x_0)^\top (x-x_0) + \frac{1}{2}(x-x_0)^\top H_f(x_0)(x-x_0).$$
   在驻点 $\nabla f(x_0)=0$ 处：
   - $H_f(x_0) \succ 0$（正定）$\implies$ **严格局部极小**；
   - $H_f(x_0) \prec 0$（负定）$\implies$ **严格局部极大**；
   - $H_f(x_0)$ 同时拥有正、负特征值 $\implies$ **鞍点**<span class="en">Saddle Point</span>（沿正特征方向向上弯，沿负特征方向向下弯，像马鞍！）；
   - $H_f(x_0)$ 奇异不可逆 $\implies$ 二阶信息不足以判定（需看更高阶项或 Morse 理论）。
:::

<FigGrid>
  <Fig src="/img/m5/l09-p13-hessian.jpg" cap="Hessian 矩阵 H_f = ∇²f 收集全部二阶偏导数，刻画函数曲面在各方向上的弯曲曲率" p="L9 P13" />
  <Fig src="/img/m5/l09-p14-saddle.jpg" cap="二阶最优性判别：正定出谷底，负定出山顶，正负特征值兼有则出现马鞍状的鞍点" p="L9 P14" />
</FigGrid>

### 凸函数：局部最优直接升级为全局最优 <Src p="L9 P15–16" />

一般非凸函数山峰沟壑密布，找局部极小容易、找全局极小难如登天。但一旦目标函数是**凸函数**<span class="en">Convex Function</span>，整个地形就变成一只光滑的“大碗”——**任何驻点/局部极小自动就是全局极小！**

<Fig src="/img/m5/l09-p15-convexity.jpg" cap="凸函数几何图像：任意两点连成的弦（割线）永远在曲线上方，任意一点的切线永远在曲线下方" p="L9 P15" size="md" />

::: def 凸函数的三大等价刻画 @L9 P16
1. **零阶刻画（Jensen 不等式 / 割线在上方）**：$\forall t\in[0,1],\; \forall x,y\in\mathbb{R}^n$，
   $$f\bigl(tx + (1-t)y\bigr) \le t f(x) + (1-t) f(y).$$
2. **一阶刻画（切平面全局托底，适用于可微函数）**：$\forall x,y\in\mathbb{R}^n$，
   $$f(x) \ge f(y) + \nabla f(y)^\top (x - y).$$
   （一眼推出：若 $\nabla f(y)=0$，则立刻有 $f(x) \ge f(y)$ 对**所有** $x$ 成立，全局最优性瞬间证明！）
3. **二阶刻画（曲率处处非负，适用于二阶可微函数）**：$\forall x\in\mathbb{R}^n$，
   $$H_f(x) \succeq 0 \quad \text{（Hessian 处处半正定）}.$$
:::

### 最速下降方向与病态椭球的隐忧 <Src p="L9 P17–18; L10(Fall) P28" />

在当前点 $x_0$，沿着哪个单位方向 $y$（$\|y\|_2 = 1$）迈出一小步能让函数值降得最快？看一阶线性近似 $f(x_0 + \epsilon y) - f(x_0) \approx \epsilon \langle \nabla f(x_0), y\rangle$。由 **Cauchy–Schwarz 不等式**<Src p="L9 P18" />：
$$|\langle \nabla f(x_0), y \rangle| \le \|\nabla f(x_0)\|_2 \|y\|_2 = \|\nabla f(x_0)\|_2,$$
等号取负值当且仅当 $y = -\frac{\nabla f(x_0)}{\|\nabla f(x_0)\|_2}$！这就是**最速下降法**<span class="en">Steepest Descent</span>沿负梯度 $-\nabla f(x_0)$ 行走的由来。

**但是小心！“局部最速”绝不等于“全局最快”！** 看看第 10 讲专门埋下的伏笔 <Src p="L10(Fall) P28" />：对二维最小二乘 $A = \mathrm{diag}(1, \varepsilon)$（$0 < \varepsilon \ll 1$），$b = 0$，目标函数 $F(x) = \frac{1}{2}(x_1^2 + \varepsilon^2 x_2^2)$ 的梯度是 $\nabla F(x) = (x_1, \varepsilon^2 x_2)^\top$。当 $\varepsilon = \frac{1}{4}$、$x=(1,1)^\top$ 时，$\nabla F(x) = (1, \frac{1}{16})^\top$——负梯度几乎直指陡峭的 $x_1$ 谷壁，而不是指向真正的原点谷底！这埋下了 PART 4 共轭梯度登场的全部动机。

<Fig src="/img/m5/l10f-p28-ellipsoid-grad.jpg" cap="奇异值悬殊（病态）导致的细长椭球等高线：沿平缓方向 x₂ 的梯度分量被 ε² 压缩，负梯度不再指向极小值" p="L10(Fall) P28" size="sm" />

---

## 5.5 不可微点的精确优化：$L_1$ 与 $L_2$ 正则化（直击 H4 Q7） <Src p="L10(Fall) P40; L9 P11–16" />

刚才我们提到，带绝对值或非平方范数的目标函数在原点处**不可微**，不能直接盲目套用 $\nabla f(x)=0$。但在信号降噪与稀疏机器学习中，最经典的正是下面这两类**近端算子**<span class="en">Proximal Operator</span>问题——它们虽然在零点有尖角，却因为是**严格凸函数**而拥有唯一且无比优雅的闭式解！

<M5ProximalShrinkLab />

::: hw [Homework #4 · 问题 #7] L₁ 软阈值与非平方 L₂ 正则化的精确闭式解 {#hw4-q7}
**原题**：在信号降噪和机器学习中，我们常常遇到带有 $L_1$ 或 $L_2$ 范数（注意不是范数的平方）的无约束正则化问题。给定一个观测向量 $v \in \mathbb{R}^n$（$v \neq 0$）以及正则化参数 $\lambda > 0$。
1. 对于 $L_1$ 正则化，试找出最小化 $\frac{1}{2}\|x - v\|_2^2 + \lambda\|x\|_1$ 的向量 $x$。*HINT：可以先尝试求解 $n=1$ 的情况。*
2. 下面讨论 $L_2$ 正则化，我们需要求解以下最小化问题：
   $$\min_{x\in\mathbb{R}^n} J(x) = \frac{1}{2}\|x - v\|_2^2 + \lambda\|x\|_2.$$
   设 $x = ru$，其中 $r = \|x\|_2 \ge 0$ 是向量的模长，$u$ 是单位方向向量（即 $\|u\|_2 = 1$）。请将目标函数 $J(x)$ 展开，用 $r, u, v$ 表示。并证明：对于任意固定的模长 $r > 0$，当且仅当方向向量 $u = \frac{v}{\|v\|_2}$ 时，目标函数取得最小值。*HINT：可以考虑往该方向的投影，或利用 Cauchy–Schwarz 不等式。*
3. 将上述最优的 $u$ 代回目标函数中，此时原问题退化为一个仅关于标量 $r$ 的一元最优化问题。请写出这个关于 $r$ 的函数 $f(r)$。
4. 求解函数 $f(r)$ 在区间 $r \in [0, +\infty)$ 上的最小值点 $r^*$。*HINT：需要分两种情况进行讨论：$\|v\|_2 \le \lambda$ 和 $\|v\|_2 > \lambda$。*
5. 写出最优解向量 $x^*$ 关于 $v$ 和 $\lambda$ 的最终分段表达式。

---

#### 直观破题
把 $\frac{1}{2}\|x-v\|_2^2$ 想象成一根把 $x$ 拉向观测值 $v$ 的弹簧（劲度系数为 1），把 $\lambda\|x\|$ 想象成一股恒定大小的“静摩擦力”把 $x$ 往原点拉：
- **对 $L_1$ 正则化（第 1 问）**：平方项与绝对值项全部按坐标**完全解耦**，可逐维独立求极值！在一维数轴上，只有当观测拉力 $|v_i|$ 超过静摩擦门槛 $\lambda$ 时，解才脱离原点并缩水 $\lambda$；否则死死吸在 $0$ 上——这就是著名的**软阈值算子**<span class="en">Soft-Thresholding Operator</span>，也是 LASSO 产生稀疏解的根本原因！
- **对非平方 $L_2$ 正则化（第 2–5 问）**：各坐标通过 $\sqrt{\sum x_i^2}$ 耦合在一起，但惩罚项只看**长度** $r=\|x\|_2$、完全不挑**方向** $u$！既然长度定死为 $r$ 时惩罚项 $\lambda r$ 是常数，要让 $\|ru - v\|_2^2$ 最小，当然是把 $x$ 径直对准 $v$ 的方向 $u = v/\|v\|_2$（由 Cauchy–Schwarz 一锤定音）！方向锁定后，整个 $n$ 维问题坍缩成一维半径问题，若整根向量模长 $\|v\|_2 \le \lambda$ 则整根向量一次性清零（**群稀疏 / 向量块收缩**<span class="en">Block Soft-Thresholding</span>）！

---

#### 满分严谨解答

**第 1 问解答（$L_1$ 正则化与软阈值闭式解）：**

将目标函数按坐标完全分解为 $n$ 个相互独立的一元函数之和：
$$\frac{1}{2}\|x - v\|_2^2 + \lambda\|x\|_1 = \sum_{i=1}^n \left(\frac{1}{2}(x_i - v_i)^2 + \lambda |x_i|\right).$$
因此最小化原问题等价于对每个 $i \in \{1,\dots,n\}$ 独立求解一元严格凸优化问题：
$$\min_{t \in \mathbb{R}} g_i(t) := \frac{1}{2}(t - v_i)^2 + \lambda |t|.$$
由于 $g_i(t)$ 在 $t \neq 0$ 处光滑、在 $t = 0$ 处连续但不可微，分区域讨论其导数：
- **当 $t > 0$ 时**：$g_i(t) = \frac{1}{2}(t - v_i)^2 + \lambda t$，$g_i'(t) = t - (v_i - \lambda)$。
  - 若 $v_i > \lambda$，则 $g_i(t)$ 在 $(0, v_i-\lambda)$ 严格递减、在 $(v_i-\lambda, +\infty)$ 严格递增，且对一切 $t \le 0$ 均有 $g_i(t) = \frac{1}{2}(t-v_i)^2 - \lambda t > \frac{1}{2}v_i^2 = g_i(0) > g_i(v_i-\lambda)$，故全局唯一极小点为 $t^* = v_i - \lambda$。
  - 若 $v_i \le \lambda$，则在 $(0,+\infty)$ 上恒有 $g_i'(t) > 0$，即 $g_i$ 在 $[0,+\infty)$ 上严格递增，极小值点不可能在 $(0,+\infty)$ 中。
- **当 $t < 0$ 时**：$g_i(t) = \frac{1}{2}(t - v_i)^2 - \lambda t$，$g_i'(t) = t - (v_i + \lambda)$。
  - 若 $v_i < -\lambda$，则 $g_i(t)$ 在 $(-\infty, v_i+\lambda)$ 严格递减、在 $(v_i+\lambda, 0)$ 严格递增，且在 $[0,+\infty)$ 严格递增，故全局唯一极小点为 $t^* = v_i + \lambda$。
  - 若 $v_i \ge -\lambda$，则在 $(-\infty,0)$ 上恒有 $g_i'(t) < 0$，即 $g_i$ 在 $(-\infty,0]$ 上严格递减，极小值点不可能在 $(-\infty,0)$ 中。
- **当 $|v_i| \le \lambda$ 时**：综合上面两条，$g_i(t)$ 在 $(-\infty, 0]$ 严格递减且在 $[0, +\infty)$ 严格递增，故全局唯一极小点恰为不可微的尖点 $t^* = 0$。

综上，最优解 $x^* \in \mathbb{R}^n$ 的各分量为（软阈值算子 $S_\lambda(v_i)$）：
$$x_i^* = \begin{cases} v_i - \lambda, & v_i > \lambda, \\ 0, & |v_i| \le \lambda, \\ v_i + \lambda, & v_i < -\lambda, \end{cases} \qquad \text{亦可紧凑记作 } x_i^* = \mathrm{sign}(v_i)\max\{|v_i| - \lambda,\, 0\}.$$

---

**第 2 问解答（极坐标展开与最优方向证明）：**

将 $x = ru$（$r = \|x\|_2 \ge 0,\; \|u\|_2 = 1$）代入 $J(x)$ 并利用 $\|u\|_2^2 = 1$ 展开：
$$J(ru) = \frac{1}{2}\|ru - v\|_2^2 + \lambda\|ru\|_2 = \frac{1}{2}\bigl(r^2\|u\|_2^2 - 2r\langle u, v\rangle + \|v\|_2^2\bigr) + \lambda r$$
$$= \frac{1}{2}r^2 - r\langle u, v\rangle + \frac{1}{2}\|v\|_2^2 + \lambda r.$$
固定任意 $r > 0$，上式中仅有 $-r\langle u, v\rangle$ 依赖于单位方向向量 $u$。因为 $r > 0$，最小化 $J(ru)$ 等价于**最大化内积 $\langle u, v\rangle$**。
由 Cauchy–Schwarz 不等式及 $\|u\|_2 = 1$：
$$\langle u, v\rangle \le \|u\|_2 \|v\|_2 = \|v\|_2.$$
由于 $v \neq 0$，Cauchy–Schwarz 不等式取得等号（且同向取正号）**当且仅当**存在正标量 $c > 0$ 使得 $u = c v$；再结合 $\|u\|_2 = 1$ 唯一确定 $c = \frac{1}{\|v\|_2}$，即
$$u^* = \frac{v}{\|v\|_2}.$$
因此对任意固定 $r > 0$，当且仅当 $u = \frac{v}{\|v\|_2}$ 时 $J(ru)$ 取得严格最小值。

---

**第 3 问解答（退化为一元标量函数 $f(r)$）：**

将 $u^* = \frac{v}{\|v\|_2}$ 代入 $J(ru)$（此时 $\langle u^*, v\rangle = \|v\|_2$；且注意到当 $r=0$ 时 $x=0$，不论 $u$ 为何值均有 $J(0)=\frac{1}{2}\|v\|_2^2$，与下式在 $r=0$ 处的值完全吻合），得仅关于 $r \ge 0$ 的一元二次函数：
$$f(r) = \frac{1}{2}r^2 - r\|v\|_2 + \frac{1}{2}\|v\|_2^2 + \lambda r = \frac{1}{2}r^2 + \bigl(\lambda - \|v\|_2\bigr)r + \frac{1}{2}\|v\|_2^2, \qquad r \in [0, +\infty).$$

---

**第 4 问解答（求解 $r \in [0,+\infty)$ 上的最小值点 $r^*$）：**

$f(r)$ 是开口向上的二次函数，其一阶导数为
$$f'(r) = r + \lambda - \|v\|_2, \qquad \text{对称轴位于 } r_0 = \|v\|_2 - \lambda.$$
分两种情况讨论约束区间 $[0,+\infty)$ 上的最小值点：
1. **情形一：$\|v\|_2 \le \lambda$**。此时对称轴 $r_0 = \|v\|_2 - \lambda \le 0$，对所有 $r > 0$ 均有 $f'(r) = r + (\lambda - \|v\|_2) > 0$，故 $f(r)$ 在 $[0, +\infty)$ 上严格单调递增，在左端点取得唯一最小值：
   $$r^* = 0.$$
2. **情形二：$\|v\|_2 > \lambda$**。此时对称轴 $r_0 = \|v\|_2 - \lambda > 0$ 落在区间 $(0, +\infty)$ 内部：$f(r)$ 在 $[0, r_0)$ 严格递减、在 $(r_0, +\infty)$ 严格递增，故在驻点取得唯一最小值：
   $$r^* = \|v\|_2 - \lambda.$$

综上可统一写作 $r^* = \max\{\|v\|_2 - \lambda,\, 0\}$。

---

**第 5 问解答（最优解向量 $x^*$ 的最终分段表达式）：**

将最优模长 $r^*$ 与最优方向 $u^* = \frac{v}{\|v\|_2}$ 拼回 $x^* = r^* u^*$，得到唯一全局最优解：
$$x^* = \begin{cases} \vec{0}, & \|v\|_2 \le \lambda, \\[8pt] \left(1 - \dfrac{\lambda}{\|v\|_2}\right) v, & \|v\|_2 > \lambda, \end{cases} \qquad \text{等价紧凑写法：} x^* = \max\!\left\{0,\; 1 - \frac{\lambda}{\|v\|_2}\right\} v. \quad \blacksquare$$
:::

::: variant [期末高频变式] 问题 #7 如果改一改怎么考？
1. **把非平方 $\|x\|_2$ 换成平方 $\frac{\lambda}{2}\|x\|_2^2$（岭回归 / Tikhonov 正则化）**：此时目标函数处处光滑可微！直接令梯度 $(x-v) + \lambda x = 0 \implies x^* = \frac{1}{1+\lambda}v$——只做按比例缩放，**永远不会把非零向量压成精确的 0**（对比揭示了为何 $\|x\|_1$ 与非平方 $\|x\|_2$ 在原点处的“尖角”才是产生稀疏性的灵魂！）。
2. **加约束球投影（Dual 问题）**：证明 $\min_x \frac{1}{2}\|x-v\|_2^2 + \lambda\|x\|_2$ 的解恰好等于 $v - \mathrm{proj}_{B_2(0,\lambda)}(v)$（Moreau 分解恒等式：从 $v$ 中减去它在半径 $\lambda$ 欧氏球上的投影！）。
:::

---

<div class="part-label">PART 3 · 矩阵多项式求逆：Cayley–Hamilton、Richardson 与 Schulz 迭代</div>

## 5.6 矩阵多项式、Cayley–Hamilton 与 Krylov 子空间视角 <Src p="L9 P2–7, P22" />

现在回到求解大型线性方程组 $Ax = b$（设 $A \in \mathbb{R}^{n\times n}$ 可逆）。如果不做 $O(n^3)$ 的高斯消元或 LU 分解，而是想**只靠矩阵乘向量** $v \mapsto Av$ 迭代逼近 $x^* = A^{-1}b$，背后的代数基石是什么？

回忆第 7 讲的矩阵多项式魔法：对任意多项式 $p(x) = c_0 + c_1 x + \dots + c_k x^k$，只要 $Av = \lambda v$，就有 $p(A)v = p(\lambda)v$——**$p(A)$ 保持所有特征方向纹丝不动，只把每个特征值 $\lambda_i$ 涂改成 $p(\lambda_i)$！** <Src p="L9 P2" />

先问一个令人吃惊的理论问题：**是否总存在一个多项式 $p$，使得 $A^{-1} = p(A)$ 精确成立？**

::: def Cayley–Hamilton 定理与多项式求逆存在性 @L9 P3–7
记 $A$ 的 $n$ 次特征多项式为 $q_A(x) := \det(A - xI) = c_0 + c_1 x + \dots + c_n x^n$（其中 $c_0 = q_A(0) = \det(A)$，$c_n = (-1)^n$）。
- **Cayley–Hamilton 定理**：矩阵满足自身的特征方程，即 $q_A(A) = 0$（全零矩阵）。
  - **可对角化情形证明**<Src p="L9 P5" />：若 $A$ 可对角化，则 $q_A(A)$ 也可在同一特征基下对角化；对任意特征对 $(\lambda, v)$，$q_A(A)v = q_A(\lambda)v = 0 \cdot v = 0$，故所有特征值全为 $0$，从而 $q_A(A) = 0$。
  - **一般矩阵推广**<Src p="L9 P6" />：利用 Jordan 标准形，或利用**可对角化矩阵在 $\mathbb{C}^{n\times n}$ 中的稠密性**（任意矩阵是可对角化矩阵序列的极限，而 $A \mapsto q_A(A)$ 连续）。
- **逆矩阵的精确多项式表达**<Src p="L9 P7" />：若 $A$ 可逆，则 $c_0 = \det(A) \neq 0$。将 $c_0 I + c_1 A + \dots + c_n A^n = 0$ 两边乘 $A^{-1}$ 整理即得：
  $$A^{-1} = -\frac{1}{\det(A)}\bigl(c_1 I + c_2 A + \dots + c_n A^{n-1}\bigr) =: p(A), \qquad \deg(p) \le n-1.$$
:::

既然真解 $x^* = A^{-1}b = p(A)b$ 一定落在由 $b, Ab, A^2 b, \dots, A^{n-1}b$ 张成的子空间里，但直接算特征多项式 $\det(A-xI)$ 代价太高，**迭代法的终极哲学**就呼之欲出了 <Src p="L9 P20, P22" />：
- 退一步，用**低次多项式 $p_k(A)$ 去近似 $A^{-1}$**，生成迭代点 $x_k = p_k(A)b \in \mathcal{K}_k := \mathrm{span}\{b, Ab, \dots, A^{k-1}b\}$（称为第 $k$ 阶 **Krylov 子空间**<span class="en">Krylov Subspace</span>）；
- 记**残差多项式** $q_k(x) := 1 - x p_k(x)$，它天然满足归一化条件 $q_k(0) = 1$！于是误差向量 $e_k := x_k - x^*$ 与残差 $r_k := b - Ax_k$ 满足无比简洁的谱压缩关系：
  $$-e_k = x^* - x_k = \bigl(I - p_k(A)A\bigr)x^* = q_k(A)x^*, \qquad r_k = b - Ax_k = q_k(A)b.$$
- **一句话总结所有 Krylov 迭代法**：它们全部都在比赛谁能用最低次的多项式 $q_k(x)$（满足 $q_k(0)=1$），把 $A$ 的全部特征值 $\lambda_1, \dots, \lambda_n$ 压得最贴近 $0$！

---

## 5.7 Richardson 迭代的双重视角与条件数瓶颈 <Src p="L9 P8–9, P19–23" />

怎么构造最简单的逼近多项式？从实数几何级数找灵感！对 $0 < a < 1$，有 $a^{-1}b = \frac{b}{1-(1-a)} = \sum_{k=0}^\infty (1-a)^k b$，写成递推就是 $x_0=0,\; x_{k+1}=(1-a)x_k + b$。把实数 $a$ 换成对称正定矩阵 $A$（加上缩放步长 $\alpha > 0$ 把特征值缩进 $(0,2)$），立刻得到 **Richardson 迭代**<span class="en">Richardson Iteration</span> <Src p="L9 P8–9" />：
$$x_0 = 0, \qquad x_{k+1} = (I - \alpha A)x_k + \alpha b = x_k - \alpha(Ax_k - b).$$

停下来欣赏这个公式的**双重灵魂** <Src p="L9 P9, P19, P21" />：
1. **矩阵多项式视角**：误差满足 $e_k = (I - \alpha A)^k e_0$，对应的残差多项式是最朴素的幂函数 $q_k(x) = (1 - \alpha x)^k$（满足 $q_k(0)=1$）！
2. **最优化视角**：因为 $A$ 对称正定，构造凸二次能量函数
   $$f(x) := \frac{1}{2}x^\top A x - b^\top x, \qquad \nabla f(x) = \frac{1}{2}(A + A^\top)x - b = Ax - b.$$
   于是 $x_{k+1} = x_k - \alpha(Ax_k - b) = x_k - \alpha\nabla f(x_k)$——**Richardson 迭代原封不动地就是二次目标函数 $f(x)$ 的固定步长梯度下降法！**

### 最佳步长与收敛速度为何卡死在条件数 $\kappa$？ <Src p="L9 P20–23" />

设 SPD 矩阵 $A$ 的特征值为 $0 < \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$，条件数 $\kappa = \mathrm{cond}_2(A) = \frac{\lambda_n}{\lambda_1}$。迭代矩阵 $I - \alpha A$ 的谱半径为 $\rho(I - \alpha A) = \max\bigl\{|1-\alpha\lambda_1|,\, |1-\alpha\lambda_n|\bigr\}$。
- **收敛充要条件**：$\rho(I - \alpha A) < 1 \iff 0 < \alpha < \frac{2}{\lambda_n}$。
- **最优固定步长**：让左右两端误差放大率打平，令 $1 - \alpha\lambda_1 = -(1 - \alpha\lambda_n)$，解得：
  $$\alpha^* = \frac{2}{\lambda_1 + \lambda_n} \implies \rho^*(I - \alpha^* A) = \frac{\lambda_n - \lambda_1}{\lambda_n + \lambda_1} = \frac{\kappa - 1}{\kappa + 1} = 1 - \frac{2}{\kappa + 1}.$$
- **迭代步数瓶颈**：要让误差缩小到 $\varepsilon$（即 $\rho^k \le \varepsilon$），利用 $1 - \frac{2}{\kappa+1} \le e^{-\frac{2}{\kappa+1}}$ 可得所需步数为：
  $$k = O\!\left(\kappa \log\frac{1}{\varepsilon}\right) = O\!\left(\frac{\lambda_n}{\lambda_1}\log\frac{1}{\varepsilon}\right).$$

<Fig src="/img/m5/l09-p20-richardson.jpg" cap="Richardson 迭代最优步长推导：条件数 κ = λₙ/λ₁ 越大，谱半径越贴近 1，收敛步数线性正比于 κ" p="L9 P20" size="md" />

::: prin [选讲衔接] 如果每一步允许换不同的步长 $\alpha_k$？——Chebyshev 迭代 @L9 P23
在 Richardson 迭代中每步都用死步长 $\alpha$，导致 $q_k(x) = (1-\alpha x)^k$ 把所有根全堆在同一点 $1/\alpha$，浪费了多项式的自由度！如果允许每步动态选步长 $\alpha_k$：
$$x_{k+1} = (I - \alpha_k A)x_k + \alpha_k b \implies e_k = \prod_{i=0}^{k-1}(I - \alpha_i A)\,e_0,$$
那么在区间 $[\lambda_1, \lambda_n]$ 上使 $\max_{\lambda\in[\lambda_1,\lambda_n]} |q_k(\lambda)|$ 最小化的正是第 3 讲平移缩放后的 **Chebyshev 多项式**！步数瞬间从 $O(\kappa\log\frac{1}{\varepsilon})$ 锐减到 $O(\sqrt{\kappa}\log\frac{1}{\varepsilon})$——但 Chebyshev 迭代有个遗憾：**它必须提前知道 $\lambda_1, \lambda_n$！** 而稍后 PART 4 的**共轭梯度法**，无需任何特征值先验，就能自动打出甚至比 Chebyshev 还要优的多项式！
:::

---

## 5.8 矩阵求逆的二次收敛加速：Schulz 迭代法（直击 H4 Q10） <Src p="L1; L9 P2–8" />

在转向共轭梯度前，先看一个把“多项式求逆”与“第 1 讲牛顿法求 $1/a$”结合到极致的高速矩阵迭代法——**Schulz 迭代**。
刚才 Richardson 迭代每一步只把残差矩阵乘一次 $R_0$，误差按线性收敛 $R_k = R_0^k$ 衰减；但如果把牛顿法 $x_{k+1} = x_k(2 - a x_k)$ 搬到矩阵世界，写下 $X_{k+1} = X_k(2I - AX_k)$，每一步残差矩阵竟然**直接平方**——$R_{k+1} = R_k^2 = R_0^{2^{k+1}}$！迭代 10 步就相当于做了 $2^{10} = 1024$ 阶多项式逼近！

::: hw [Homework #4 · 问题 #10] Schulz 矩阵求逆迭代法：残差递推、收敛性与计算优势 {#hw4-q10}
**原题**：在作业中我们看到了如何用牛顿法迭代计算 $\frac{1}{a}$。这里我们考察它的矩阵版本：Schulz 迭代法，可用于求解矩阵的逆或正交投影。设 $X_0 = \alpha A^\top$，我们用迭代法求解 $A^{-1}$：
$$X_{k+1} = X_k(2I - AX_k).$$
1. 令残差矩阵 $R_k = I - AX_k$。请推导 $R_{k+1}$ 与 $R_k$ 之间的递推关系式。
2. 证明：如果初始取值使得 $\|R_0\|_2 < 1$，那么当 $k \to \infty$ 时，$X_k$ 会收敛到 $A^{-1}$。
3. 请说明这种迭代方法在规避直接矩阵分解（如 LU 分解）时有什么计算上的优势？

---

#### 直观破题
- **第 (1) 问**：回忆标量牛顿除法（H2 Q1）的残差 $e_{k+1} = 1 - ax_{k+1} = (1 - ax_k)^2 = e_k^2$。矩阵版本唯一要注意的是**矩阵乘法不满足交换律**，展开 $I - AX_{k+1}$ 时小心保持 $A$ 在左、$X_k$ 在右，立刻看出它恰好凑成 $(I - AX_k)^2 = R_k^2$！
- **第 (2) 问**：由 $R_k = R_0^{2^k}$ 与算子 2-范数的**次乘性**<span class="en">Submultiplicativity</span> $\|BC\|_2 \le \|B\|_2 \|C\|_2$，立刻压出 $\|R_k\|_2 \le \|R_0\|_2^{2^k} \to 0$！注意题面只给了 $\|R_0\|_2 < 1$，还要补一句严密逻辑：由 $\|I - AX_0\|_2 < 1$ 保证 $AX_0$ 可逆，从而 $A$ 本身必可逆，最后用 $\|X_k - A^{-1}\|_2 = \|-A^{-1}R_k\|_2 \le \|A^{-1}\|_2 \|R_k\|_2 \to 0$ 严丝合缝收尾！
- **第 (3) 问**：从**并行计算（纯 GEMM 矩阵乘法，无数据依赖瓶颈）**、**规避主元选取与数值串行回代**、**二次极速收敛 & 热启动复用近似逆**、以及**可扩展至伪逆/GPU 硬件加速**等维度切入，直击现代数值线性代数工程痛点！

---

#### 满分严谨解答

**第 1 问解答（残差矩阵递推关系）：**

由定义 $R_k = I - AX_k$ 及迭代公式 $X_{k+1} = X_k(2I - AX_k)$，直接代入计算 $R_{k+1}$：
$$R_{k+1} = I - A X_{k+1} = I - A X_k (2I - A X_k) = I - 2AX_k + (AX_k)^2.$$
将其按完全平方因式分解（注意 $I$ 与 $AX_k$ 可交换）：
$$R_{k+1} = (I - AX_k)^2 = R_k^2.$$
（进一步地，由数学归纳法立得 $R_k = R_0^{2^k}$，对所有整数 $k \ge 0$ 成立。）

---

**第 2 问证明（当 $\|R_0\|_2 < 1$ 时 $X_k \to A^{-1}$）：**

**第一步（验证 $A$ 的可逆性）**：
由 $\|I - AX_0\|_2 = \|R_0\|_2 < 1$，根据 Neumann 级数定理（或反证：若存在非零向量 $v$ 使 $AX_0 v = 0$，则 $\|R_0 v\|_2 = \|v\|_2$，与 $\|R_0\|_2 < 1$ 矛盾），矩阵 $AX_0 = I - R_0$ 必为可逆方阵。由于 $A, X_0$ 均为方阵，乘积 $AX_0$ 可逆蕴含 $A$ 可逆（即 $A^{-1}$ 存在且 $\|A^{-1}\|_2 < +\infty$）。

**第二步（证明残差矩阵二次收敛至零矩阵）**：
利用第 1 问结论 $R_k = R_0^{2^k}$ 以及算子 2-范数的次乘性（$\|BC\|_2 \le \|B\|_2 \|C\|_2$），对任意 $k \ge 0$ 有：
$$\|R_k\|_2 = \|R_0^{2^k}\|_2 \le \|R_0\|_2^{2^k}.$$
因为题设 $0 \le \|R_0\|_2 < 1$，当 $k \to \infty$ 时 $2^k \to \infty$，故
$$\lim_{k \to \infty} \|R_k\|_2 = 0.$$

**第三步（由残差趋于零推出 $X_k \to A^{-1}$）**：
将误差矩阵 $X_k - A^{-1}$ 用 $R_k$ 表示：
$$A^{-1} - X_k = A^{-1}(I - AX_k) = A^{-1} R_k.$$
两边取算子 2-范数并再次使用次乘性：
$$\|X_k - A^{-1}\|_2 = \|A^{-1} R_k\|_2 \le \|A^{-1}\|_2 \|R_k\|_2 \le \|A^{-1}\|_2 \|R_0\|_2^{2^k}.$$
由于 $\|A^{-1}\|_2$ 为有限常数且 $\|R_0\|_2^{2^k} \to 0$，根据夹逼准则得
$$\lim_{k \to \infty} \|X_k - A^{-1}\|_2 = 0 \implies \lim_{k \to \infty} X_k = A^{-1}. \quad \blacksquare$$

*(附注：何时能满足 $\|R_0\|_2 < 1$？取 $X_0 = \alpha A^\top$，则 $R_0 = I - \alpha AA^\top$ 为实对称矩阵，其特征值为 $1 - \alpha \sigma_i^2(A)$。只要选取 $0 < \alpha < \frac{2}{\|A\|_2^2} = \frac{2}{\sigma_{\max}^2(A)}$，就有 $\|R_0\|_2 = \max_i |1 - \alpha\sigma_i^2| < 1$！)*

---

**第 3 问解答（规避 LU 等直接分解的计算优势）：**

1. **高度并行化与硬件友好（纯矩阵乘法驱动）**：LU 分解包含强串行的数据依赖（逐列消元、三角矩阵前代/回代）以及频繁的选主元（pivoting）访存通信；而 Schulz 迭代每一步**仅需两次标准矩阵乘法**（$AX_k$ 与 $X_k(2I - AX_k)$），完全没有除法和主元交换，能够 100% 跑满现代 GPU/TPU/多核处理器的 BLAS-3（GEMM）并行吞吐量。
2. **二次收敛与“热启动”天然优势**：一旦初值 $X_0$ 足够好（例如矩阵随时间步微弱扰动 $A(t+\Delta t) \approx A(t)$，直接复用上一时刻的 $A(t)^{-1}$ 作为初值），或配合廉价近似逆作为初值时，因为误差按 $\|R_0\|_2^{2^k}$ 呈**双指数（二次）衰减**，往往只需 3–5 步即可达到双精度机器极限，远快于每次从头做 $O(n^3)$ LU 分解。
3. **易于按需控制精度与保持结构（如稀疏/低秩/带状）**：LU 分解往往导致严重的非零元填充（fill-in），且必须完整跑完才得到结果；Schulz 迭代可随时按所需容差 $\varepsilon$ 提前终止，并可结合稀疏截断或结构矩阵快速乘法降低实际计算与存储成本。
4. **天然数值自校正与推广性**：由于 $X_{k+1} = X_k(2I - AX_k)$ 每步都会根据当前真实残差 $I - AX_k$ 自我修正，对单步舍入误差不敏感（只要残差仍满足 $<1$ 就会被自动拍平），且同样的公式在选取 $X_0 = \alpha A^\top$ 时甚至可直接推广用于计算奇异或长方矩阵的 **Moore–Penrose 伪逆 $A^+$** 与正交投影矩阵（而 LU 分解对奇异/长方矩阵直接失效）。 $\blacksquare$
:::

::: variant [期末高频变式] 问题 #10 如果改一改怎么考？
1. **改问最优初始缩放系数 $\alpha^*$**：已知 $A$ 的最大、最小奇异值 $\sigma_{\max}, \sigma_{\min}$，对 $X_0 = \alpha A^\top$，求使 $\|R_0\|_2 = \|I - \alpha AA^\top\|_2$ 最小的 $\alpha^*$。答案与 Richardson 完全同构：令 $1 - \alpha \sigma_{\min}^2 = -(1 - \alpha \sigma_{\max}^2) \implies \alpha^* = \frac{2}{\sigma_{\max}^2 + \sigma_{\min}^2}$，此时 $\|R_0\|_2 = \frac{\kappa^2 - 1}{\kappa^2 + 1}$，需要约 $O(\log \kappa + \log\log\frac{1}{\varepsilon})$ 步收敛！
2. **改问单步误差与 $X_0 = \alpha A^\top$ 下的多步矩阵多项式形式**：证明若 $X_0 = \alpha A^\top$，则每步 $X_k$ 均可写成 $p_k(A^\top A)A^\top$，且在 $A$ 非方阵（行/列满秩）时 $X_k$ 仍二次收敛到伪逆 $A^+$！
:::

---

<div class="part-label">PART 4 · 共轭梯度法：把最速下降的锯齿拉直成 A-共轭捷径</div>

## 5.9 $A$-内积、$A$-共轭方向与误差几何 <Src p="L9 P24–25" />

回到求解大型对称正定（SPD）线性方程组 $Ax = b$（$A = A^\top \succ 0$）。在 5.7 节中，我们发现无论是固定步长 Richardson 还是每步做精确一维线搜索的**最速下降法**，在狭长病态椭球山谷上都会遭遇惨痛的**锯齿效应**：因为相邻两步的搜索方向必须满足欧氏正交（$g_{k+1}^\top g_k = 0$），每次前进到等高线相切点后只能拐 90° 撞向对面山壁，白白重复修正之前已经走过的方向！

**怎么彻底告别锯齿？答案是换一把尺子——用矩阵 $A$ 自己来重新定义“垂直”！**

::: def A-内积、A-范数与 A-共轭 @L9 P24–25
给定对称正定矩阵 $A \in \mathbb{R}^{n\times n}$（$A = A^\top \succ 0$）：
1. **$A$-内积**<span class="en">$A$-inner product</span>：定义 $\langle x, y \rangle_A := x^\top A y$。容易验证它严格满足内积三大公理：双线性、对称性（$A=A^\top$）与正定性（$x^\top Ax > 0,\;\forall x\neq 0$）。
2. **$A$-范数（能量范数）**<span class="en">$A$-norm</span>：由 $A$-内积自然诱导的范数为
   $$\|x\|_A := \sqrt{x^\top A x}.$$
3. **$A$-共轭（$A$-正交）**<span class="en">$A$-conjugate</span>：若 $\langle x, y \rangle_A = x^\top A y = 0$，则称非零向量 $x, y$ 关于 $A$ 共轭。
4. **核心配方恒等式**：设真解 $x^*$ 满足 $Ax^* = b$，则二次目标函数与到真解的 $A$-范数距离平方**只差一个常数**！
   $$f(x) = \frac{1}{2}x^\top A x - b^\top x = \frac{1}{2}x^\top A x - (x^*)^\top A x = \frac{1}{2}(x - x^*)^\top A(x - x^*) - \frac{1}{2}(x^*)^\top A x^* = \frac{1}{2}\|x - x^*\|_A^2 + \mathrm{const}.$$
   **几何意义**：在 $A$-内积的“变形眼镜”下（相当于坐标变换 $y = A^{1/2}x$），原本歪斜细长的椭球等高线**瞬间被拉伸成完美的同心正圆！** 而在正圆上，只要沿着任意一组互相垂直（即原空间里两两 $A$-共轭）的方向各做一次精确线搜索，**每走一步就彻底消灭一个坐标轴上的误差、以后再也不会破坏它，至多 $n$ 步精确命中圆心 $x^*$！**
:::

::: prin [关键性质] 两两 $A$-共轭的非零向量必然线性无关 @L9 P25
**证明**：设非零向量 $p_1, \dots, p_k$ 两两 $A$-共轭（$p_i^\top A p_j = 0,\;\forall i\neq j$）。若存在不全为零的系数使 $\alpha_1 p_1 + \dots + \alpha_k p_k = 0$，则用它与自身做 $A$-内积，所有交叉项全消为零，得到
$$0 = \left(\sum_{i=1}^k \alpha_i p_i\right)^\top A \left(\sum_{j=1}^k \alpha_j p_j\right) = \sum_{i=1}^k \alpha_i^2 \|p_i\|_A^2 > 0,$$
矛盾！因此 $n$ 个两两 $A$-共轭的非零向量必构成 $\mathbb{R}^n$ 的一组基。
:::

先看下面这支 **11 秒 Manim 几何微动画**，亲眼目睹在 $\kappa = 16$ 的狭长椭球峡谷里，最速下降如何像弹球一样来回折返 10 步仍离谷底甚远，而共轭梯度如何仅用第 2 步的 $A$-共轭方向一剑贯穿所有锯齿、精准锁死 $x^*$！

<ManimPlayer
  src="/media/m5/m5-gd-vs-cg.mp4"
  poster="/media/m5/m5-gd-vs-cg-poster.jpg"
  title="病态二次型峡谷（κ = 16）：最速下降 10 步锯齿 vs 共轭梯度 2 步直达极小值"
  caption="第 1 步两者从 x₀ 走到完全相同的公共点 x₁；此后最速下降沿欧氏正交方向反复反弹，而共轭梯度沿 A-共轭方向 d₁（d₁ᵀAd₀=0）直接命中谷底 x*。"
/>

再在下面的交互实验室里自己动手拉大条件数 $\kappa$、旋转椭圆倾角、切换起点方位，实时对比 **Richardson、最速下降与共轭梯度** 三者的轨迹与理论收敛率！

<M5GdVsCgLab />

---

## 5.10 共轭梯度第一步：$A$-范数 vs $2$-范数（直击 H5 Q2） <Src p="L9 P24, P26" />

刚才我们说，共轭梯度法在第 $i$ 步是在第 $i$ 阶 Krylov 子空间 $\mathcal{K}_i = \mathrm{span}\{b, Ab, \dots, A^{i-1}b\}$ 中寻找离真解 $x^*$ 最近的近似解：
$$x_i = \arg\min_{x \in \mathcal{K}_i} \|x - x^*\|_A^2.$$
新手学到这里一定会冒出一个直击灵魂的疑问：**为什么非要大费周章定义奇怪的 $A$-范数 $\|x - x^*\|_A$？直接用最熟悉的欧氏 $2$-范数 $\|x - x^*\|_2$ 不香吗？**

把问题放到最简单的**第一步**（$\mathcal{K}_1 = \mathrm{span}\{b\}$，设初值 $x_0 = 0$），真相瞬间大白！先在下面的交互对比器里拖动步长 $\alpha$，亲眼看看两种范数的相切点长什么样，再完整拿下 **Homework #5 问题 #2**！

<M5CgFirstStepNormLab />

::: hw [Homework #5 · 问题 #2] 共轭梯度法第一步：A-范数 vs 2-范数最优解与可计算性 {#hw5-q2}
**原题**：考虑共轭梯度法解 $Ax = b$（$A$ 是正定矩阵）。共轭梯度法使用的是 $A$-norm，定义为 $\|x\|_A := \sqrt{x^\top A x}$。
1. 考虑共轭梯度法的第一步，请找出 $x_1 \in \mathrm{span}\{b\}$，使得 $\|x_1 - x^*\|_A$ 最小。
2. 如果将共轭梯度法中的 $A$-norm 换成 $2$-norm，推导出来的 $x_1$ 是什么（用 $b$ 和 $x^*$ 表示即可）？为什么 $2$-norm 下面的 $x_1$ 不好计算而 $A$-norm 下的 $x_1$ 容易计算？

---

#### 直观破题
在一条穿过原点的直线 $\mathrm{span}\{b\} = \{\alpha b \mid \alpha \in \mathbb{R}\}$ 上找距离未知真解 $x^*$ 最近的点，本质上就是把 $x^*$ 往向量 $b$ 上做**正交投影**：
- 在普通 **2-范数**下，投影系数分子是标准内积 $\langle b, x^* \rangle = b^\top x^*$——里面赤裸裸地藏着**我们根本不知道的真解 $x^*$**！要求它，你得先知道 $x^*$，陷入死循环！
- 在 **$A$-范数**下，投影系数分子是 $A$-内积 $\langle b, x^* \rangle_A = b^\top A x^*$——奇迹发生了！因为 $Ax^* = b$，**未知的 $x^*$ 被矩阵 $A$ 一口吃掉，直接变成了已知的右端项 $b$**，分子化为 $b^\top b$！这就是共轭梯度法选择 $A$-范数的全部神机妙算！

---

#### 满分严谨解答

*(注：若 $b = 0$，则真解 $x^* = 0$，且 $\mathrm{span}\{b\} = \{0\}$，两种范数下均有平凡解 $x_1 = 0$。下面假设 $b \neq 0$。因 $A$ 为对称正定矩阵，故 $b^\top b > 0$ 且 $b^\top A b > 0$。)*

**第 1 问解答（$A$-范数下的最优 $x_1 \in \mathrm{span}\{b\}$）：**

任意 $x_1 \in \mathrm{span}\{b\}$ 可参数化写作 $x_1 = \alpha b$（$\alpha \in \mathbb{R}$）。由于平方函数在 $[0,+\infty)$ 上严格单调递增，最小化 $\|x_1 - x^*\|_A$ 等价于最小化关于标量 $\alpha$ 的二次函数：
$$\phi_A(\alpha) := \|\alpha b - x^*\|_A^2 = (\alpha b - x^*)^\top A (\alpha b - x^*).$$
展开并利用 $A$ 的对称性（$(x^*)^\top A b = b^\top A x^*$）以及核心关系 $A x^* = b$：
$$\phi_A(\alpha) = \alpha^2 (b^\top A b) - 2\alpha (b^\top A x^*) + (x^*)^\top A x^* = (b^\top A b)\,\alpha^2 - 2(b^\top b)\,\alpha + (x^*)^\top A x^*.$$
因为 $A$ 正定且 $b \neq 0$，二次项系数 $b^\top A b > 0$，故 $\phi_A(\alpha)$ 为开口向上的严格凸抛物线。令导数为零求唯一全局最小值点：
$$\phi_A'(\alpha) = 2(b^\top A b)\,\alpha - 2(b^\top b) = 0 \implies \alpha_A^* = \frac{b^\top b}{b^\top A b} = \frac{\|b\|_2^2}{b^\top A b}.$$
代回 $x_1 = \alpha_A^* b$，得到 $A$-范数下最优的第一步近似解：
$$x_1^{(A)} = \frac{b^\top b}{b^\top A b}\, b = \frac{\|b\|_2^2}{\|b\|_A^2}\, b.$$

*(等价的 $A$-正交投影推导：误差 $x_1 - x^*$ 须与 $\mathrm{span}\{b\}$ 关于 $A$-内积正交，即 $b^\top A(\alpha b - x^*) = 0 \implies \alpha (b^\top A b) = b^\top (Ax^*) = b^\top b \implies \alpha = \frac{b^\top b}{b^\top A b}$。)*

---

**第 2 问解答（$2$-范数下的最优 $x_1$ 及可计算性对比）：**

仍设 $x_1 = \alpha b$（$\alpha \in \mathbb{R}$），将优化目标换为欧氏 $2$-范数平方：
$$\phi_2(\alpha) := \|\alpha b - x^*\|_2^2 = (\alpha b - x^*)^\top (\alpha b - x^*) = (b^\top b)\,\alpha^2 - 2(b^\top x^*)\,\alpha + (x^*)^\top x^*.$$
因为 $b \neq 0$，二次项系数 $b^\top b = \|b\|_2^2 > 0$，令一阶导数为零求唯一全局最小值点：
$$\phi_2'(\alpha) = 2(b^\top b)\,\alpha - 2(b^\top x^*) = 0 \implies \alpha_2^* = \frac{b^\top x^*}{b^\top b} = \frac{b^\top x^*}{\|b\|_2^2}.$$
代回即得 $2$-范数下最优的第一步近似解（正是 $x^*$ 在直线 $\mathrm{span}\{b\}$ 上的标准欧氏正交投影）：
$$x_1^{(2)} = \frac{b^\top x^*}{b^\top b}\, b = \frac{b^\top x^*}{\|b\|_2^2}\, b.$$

**为什么 $2$-范数下的 $x_1$ 不好计算，而 $A$-范数下的 $x_1$ 容易计算？**
1. **对未知真解 $x^*$ 的依赖性截然不同**：
   - 在 **$2$-范数**表达式 $x_1^{(2)} = \frac{b^\top x^*}{b^\top b}\, b$ 中，分子 $b^\top x^* = b^\top A^{-1} b$ **显式包含待求的未知真解 $x^*$**（或等价地需要求 $A^{-1}b$）。我们的全部目标本来就是要求出 $x^*$，在求解第一步就要求出 $b^\top x^*$ 相当于先解出原方程，无法直接计算。
   - 在 **$A$-范数**表达式 $x_1^{(A)} = \frac{b^\top b}{b^\top A b}\, b$ 中，**内积里多乘出的那个矩阵 $A$ 恰好与未知解 $x^*$ 结合成已知量 $Ax^* = b$**（$b^\top A x^* = b^\top b$），彻底消去了对未知解 $x^*$ 的依赖！
2. **实际计算代价极低**：计算 $x_1^{(A)}$ 只需已知输入 $A$ 和 $b$，执行**一次矩阵-向量乘法** $Ab$ 与**两次向量内积** $b^\top b$、$b^\top(Ab)$ 即可直接算出（对含 $\mathrm{nnz}(A)$ 个非零元的稀疏矩阵仅需 $O(\mathrm{nnz}(A) + n)$ 浮点运算）；从优化角度看，最小化 $\|x - x^*\|_A^2$ 完全等价于最小化只含已知量的二次目标函数 $\frac{1}{2}x^\top Ax - b^\top x$。 $\blacksquare$
:::

::: variant [期末高频变式] 问题 #2 如果改一改怎么考？
1. **改问 $A^2$-范数（即残差 2-范数 $\|Ax - b\|_2 = \|x - x^*\|_{A^2}$）的第一步可不可算？**：**可以算！** 试试展开 $\|A(\alpha b) - b\|_2^2$，求导得 $\alpha = \frac{b^\top A b}{b^\top A^2 b} = \frac{b^\top (Ab)}{\|Ab\|_2^2}$，只含已知量 $A, b$，完全可算！这就是极小残差法（**MINRES / GMRES**）的核心思想——与 CG 的唯一差别在于最小化的是 $\|r_k\|_2$ 而非 $\|e_k\|_A$！
2. **改问从任意非零初值 $x_0 \neq 0$ 出发的第一步**：记初始残差 $r_0 = b - Ax_0 = A(x^* - x_0)$，搜索空间为 $x_0 + \mathrm{span}\{r_0\}$。同理可得最优步长 $\alpha_0 = \frac{r_0^\top r_0}{r_0^\top A r_0}$，这既恰好是 CG 的第一步，也恰好是精确最速下降的第一步！
:::

---

## 5.11 Krylov 子空间最优性、三项短递推与 $\sqrt{\kappa}$ 加速 <Src p="L9 P26–32" />

第一步搞定了，那第 $2, 3, \dots, k$ 步呢？如果要在整个 $i$ 维 Krylov 子空间 $\mathcal{K}_i = \mathrm{span}\{b, Ab, \dots, A^{i-1}b\}$ 里求全局最优解
$$x_i := \arg\min_{x \in \mathcal{K}_i} \|x - x^*\|_A^2,$$
听起来好像每一步都要把前面所有的基向量全都存下来做一次完整的 $A$-正交化（Gram–Schmidt），存储和计算都要 $O(i^2 n)$？

**共轭梯度法最震撼数学界、被评为 20 世纪十大算法之一的奇迹来了**：因为 Krylov 子空间拥有神奇的移位结构（$A\mathcal{K}_{i-1} \subseteq \mathcal{K}_i$），加上 $A$ 的对称性，**新方向自动与前 $i-2$ 个历史方向全部 $A$-共轭！我们只需要记住紧挨着的上一个方向 $d_{i-1}$，做一次 $O(n)$ 校正就够了！**

::: def 共轭梯度两大核心引理与完整算法 @L9 P26–29
令 $\mathcal{K}_0 = \{0\}$，$\mathcal{K}_i = \mathrm{span}\{b, Ab, \dots, A^{i-1}b\}$，$x_i = \arg\min_{x\in\mathcal{K}_i}\|x - x^*\|_A^2$，步进向量 $v_i := x_i - x_{i-1}$，残差 $r_i := b - Ax_i$。

**引理 1（步进向量两两 $A$-共轭）**<Src p="L9 P27" />：对所有 $i \neq j$，有 $v_i^\top A v_j = 0$，且 $\mathcal{K}_i = \mathrm{span}\{v_1, \dots, v_i\}$。
- **核心证明**：不妨设 $i < j$。由 $x_j$ 是 $\frac{1}{2}\|x-x^*\|_A^2$ 在 $\mathcal{K}_j$ 上的极小值点，其梯度 $Ax_j - b = -r_j$ 必与整个 $\mathcal{K}_j$ 欧氏正交（否则沿梯度在 $\mathcal{K}_j$ 中的投影微调就能进一步压低目标值）。因为 $\mathcal{K}_{j-1} \subseteq \mathcal{K}_j$，故 $Ax_j - b \perp \mathcal{K}_{j-1}$；同理 $Ax_{j-1} - b \perp \mathcal{K}_{j-1}$。两式相减立得：
  $$Av_j = A(x_j - x_{j-1}) = (Ax_j - b) - (Ax_{j-1} - b) \in \mathcal{K}_{j-1}^\perp.$$
  而 $i \le j-1 \implies v_i = x_i - x_{i-1} \in \mathcal{K}_i \subseteq \mathcal{K}_{j-1}$，故立刻推出 $v_i^\top A v_j = 0$！

**引理 2（短递推奇迹：无需存储历史方向！）**<Src p="L9 P28–29" />：
因为 $r_{i-1} = b - Ax_{i-1} \in \mathcal{K}_i$ 且 $r_{i-1} \perp \mathcal{K}_{i-1}$（若 $r_{i-1}=0$ 则已收敛），故 $\mathcal{K}_i = \mathrm{span}\{v_1, \dots, v_{i-1}, r_{i-1}\}$。将 $v_i \in \mathcal{K}_i$ 写成线性组合 $v_i = c_0 r_{i-1} + \sum_{j=1}^{i-1} c_j v_j$，对每个 $j \le i-1$ 左乘 $v_j^\top A$ 并利用 $v_j^\top A v_i = 0$ 与两两共轭性：
$$0 = c_0 (v_j^\top A r_{i-1}) + c_j (v_j^\top A v_j) \implies c_j = -c_0 \frac{r_{i-1}^\top A v_j}{v_j^\top A v_j}.$$
**最精彩的一步**：对任意 $j \le i-2$，由于 $v_j \in \mathcal{K}_j \subseteq \mathcal{K}_{i-2}$，故 $Av_j \in A\mathcal{K}_{i-2} \subseteq \mathcal{K}_{i-1}$！又因为 $r_{i-1} \perp \mathcal{K}_{i-1}$，**所以 $r_{i-1}^\top (Av_j) = 0$ 对所有 $j \le i-2$ 全部自动归零！** 于是 $c_1 = c_2 = \dots = c_{i-2} = 0$，只剩 $c_{i-1}$ 一项存活！

将 $v_i$ 重新按标量缩放定义搜索方向 $d_i := \frac{\|r_{i-1}\|_2^2}{v_i^\top r_{i-1}} v_i$（并利用残差两两正交化简系数），得到极其精炼的**共轭梯度标准迭代**（下标从 $k=0$ 起，$x_0$ 为初值，$r_0 = d_0 = b - Ax_0$）：
$$\alpha_k = \frac{r_k^\top r_k}{d_k^\top A d_k}, \qquad x_{k+1} = x_k + \alpha_k d_k, \qquad r_{k+1} = r_k - \alpha_k A d_k,$$
$$\beta_k = \frac{r_{k+1}^\top r_{k+1}}{r_k^\top r_k}, \qquad d_{k+1} = r_{k+1} + \beta_k d_k.$$
每步迭代只需**1 次矩阵向量乘 $Ad_k$**、**2 次向量内积**、**常数个 $n$ 维向量内存**！
:::

<FigGrid>
  <Fig src="/img/m5/l09-p27-conjugacy-proof.jpg" cap="原课件引理 1 完整证明：由极小性推出梯度与 Krylov 子空间正交，两行推出步进向量两两 A-共轭" p="L9 P27" />
  <Fig src="/img/m5/l09-p29-cg-algo.jpg" cap="原课件共轭梯度完整算法框与极小多项式误差界：每步仅需记住上一个搜索方向 dₖ" p="L9 P29" />
</FigGrid>

### 收敛速度的代际飞跃：从 $\kappa$ 砍到 $\sqrt{\kappa}$ <Src p="L9 P29–30" />

为什么共轭梯度法既能在精确算术下至多 $n$ 步（含 $x_0$ 共 $n+1$ 个迭代点）精确终止，又在大型稀疏问题里远早于 $n$ 步就收敛到机器精度？因为 $x_k$ 是 $\mathcal{K}_k$ 中的 $A$-范数全局冠军，它的误差不超过**任何**次数 $\le k$ 且满足 $q(0)=1$ 的多项式所给出的误差 <Src p="L9 P29" />：
$$\|x_k - x^*\|_A^2 = \min_{q(0)=1,\,\deg(q)\le k} \|q(A)x^*\|_A^2 \le \left(\inf_{q(0)=1,\,\deg(q)\le k} \max_{1\le i \le n} q(\lambda_i)^2\right) \|x^*\|_A^2.$$
（注：当 $x_0=0$ 时 $\|x^*\|_A^2 = (x^*)^\top A x^* = b^\top A^{-1} b = \|b\|_{A^{-1}}^2$。）

特别地，哪怕仅仅代入经过平移缩放的 $k$ 次 **Chebyshev 多项式**作为上界试探（不必知道特征值也能自动达到！），立刻得到经典的共轭梯度收敛界：
$$\|x_k - x^*\|_A \le 2\left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k \|x_0 - x^*\|_A \implies \text{达到相对精度 }\varepsilon\text{ 仅需 } O\!\left(\sqrt{\kappa}\log\frac{1}{\varepsilon}\right)\text{ 步！}$$

对比一下当条件数 $\kappa = 10^4$ 时的惊人差距：
- **最速下降 / Richardson 迭代**：$O(\kappa) \sim 10\,000$ 步量级；
- **共轭梯度法（CG）**：$O(\sqrt{\kappa}) \sim 100$ 步量级——**直接提速 100 倍！** 而且如果特征值聚集成 $m$ 个紧致小簇，CG 往往只需 $m$ 步左右就会奇迹般地骤降收敛！

### 选讲：预条件（Preconditioning）——给病态矩阵“整容” <Src p="L9 P31–32" />

即便有 $\sqrt{\kappa}$ 加速，若 $\kappa(A) = 10^{10}$，$\sqrt{\kappa} = 10^5$ 仍然太慢。**预条件**<span class="en">Preconditioning</span>的核心想法非常直白：找一个**容易求逆且近似于 $A$ 的对称正定矩阵 $M$**（例如对角预条件、不完全 Cholesky 分解），把原方程变成条件数极小的新方程 $M^{-1}Ax = M^{-1}b$ <Src p="L9 P31" />！

::: warn [关键陷阱] 直接对 $M^{-1}Ax = M^{-1}b$ 跑 CG 会翻车！ @L9 P31–32
两个对称正定矩阵的乘积 $M^{-1}A$ **通常不再对称**（因为 $(M^{-1}A)^\top = AM^{-1} \neq M^{-1}A$），破坏了共轭梯度法赖以成立的对称正定前提！
- **优雅解法（对称分裂变换）**：因为 $M$ 对称正定，存在 Cholesky 分解 $M = EE^\top$。利用相似变换构造**对称正定**的新矩阵 $\tilde A := E^{-1} A E^{-\top}$：
  $$\tilde A y = \tilde b, \qquad \text{其中 } \tilde A = E^{-1} A E^{-\top},\quad \tilde b = E^{-1}b,\quad x = E^{-\top} y.$$
- **谱等价证明**<Src p="L9 P32" />：任取 $\tilde A$ 的特征对 $E^{-1}AE^{-\top} v = \lambda v$，两边左乘 $E^{-\top}$ 并记 $w := E^{-\top}v$，立刻得
  $$E^{-\top}E^{-1} A (E^{-\top} v) = \lambda (E^{-\top} v) \implies M^{-1} A w = \lambda w.$$
  因此对称正定矩阵 $E^{-1}AE^{-\top}$ 与 $M^{-1}A$ 拥有**完全相同的特征值**！这样我们就可以放心地对对称正定系统 $E^{-1}AE^{-\top} y = E^{-1}b$ 跑标准共轭梯度（在工程实现中即 **PCG 预条件共轭梯度**，甚至不需要显式求 $E$，每步只需解一次 $Mz_k = r_k$），将收敛步数从 $O(\sqrt{\kappa(A)})$ 狠狠压低到 $O\bigl(\sqrt{\kappa(E^{-1}AE^{-\top})}\bigr)$！
:::

::: tldr
共轭梯度把解 $Ax=b$ 转化为最小化 $\|x-x^*\|_A^2$：选择 $A$-范数靠 $Ax^*=b$ 消去了未知真解；Krylov 移位结构带来短递推，每步仅需一次 $Ad_k$，在 $O(\sqrt{\kappa}\log\frac{1}{\varepsilon})$ 步内把最速下降的锯齿拉直成直通谷底的捷径。
:::

---

## ★ 本章考前速记

:::: recap
::: card 1. 多元微分与自动微分（L10 Fall）
- **Jacobian 与梯度**：$J_f(x) \in \mathbb{R}^{m\times n}$；标量 $F:\mathbb{R}^n\to\mathbb{R}$ 有 $\nabla F(x) = J_F(x)^\top$
- **前向模式 (JVP)**：算 $J_F(x)p$，拓扑序前传，适合 $n \ll m$ 或少量输入方向，全梯度需 $O(nT)$
- **反向模式 (VJP)**：算 $J_F(x)^\top w$，逆拓扑序后传，标量输出一次扫描 **$O(T)$ 拿全梯度**，需 $O(T)$ 缓存
- **DAG 铁律与矩阵导数**：分叉点必须用 `+=` 累加；$y=Ax \implies \bar x = A^\top \bar y, \; \nabla_A L = \bar y x^\top$
- **数值警告**：有限差分最优步长 $h\asymp \sqrt{u}$；AD 不自动消除溢出（如 Softplus 需稳定重写）
:::
::: card 2. 优化条件、凸性与 H4 Q7 正则化
- **极值判别**：驻点 $\nabla f=0$；$H\succ 0$ 局部小，$H\prec 0$ 局部大，正负兼有鞍点
- **凸函数三等价**：割线在上方 $\iff$ 切线托底 $f(x)\ge f(y)+\nabla f(y)^\top(x-y) \iff H_f\succeq 0$
- **H4 Q7 $L_1$ 软阈值**：逐维解耦，$x_i^* = \mathrm{sign}(v_i)\max\{|v_i|-\lambda, 0\}$
- **H4 Q7 非平方 $L_2$**：极坐标 $x=ru$ + Cauchy–Schwarz 得最优方向 $u=v/\|v\|_2$，最优解 $x^* = \max\{0, 1-\lambda/\|v\|_2\}v$
:::
::: card 3. 矩阵多项式、Richardson 与 H4 Q10 Schulz
- **Cayley–Hamilton**：$q_A(A)=0 \implies A^{-1} = p(A)$（次数 $\le n-1$），残差多项式 $q(0)=1$
- **Richardson 迭代**：$x_{k+1}=(I-\alpha A)x_k+\alpha b$ 等价于 $\frac{1}{2}x^\top Ax - b^\top x$ 的梯度下降
- **Richardson 收敛**：最优 $\alpha^*=\frac{2}{\lambda_1+\lambda_n}$，$\rho^*=\frac{\kappa-1}{\kappa+1}$，步数 $O(\kappa\log\frac{1}{\varepsilon})$
- **H4 Q10 Schulz 迭代**：$X_{k+1}=X_k(2I-AX_k)$ 满足 **$R_{k+1}=R_k^2=R_0^{2^{k+1}}$**，只要 $\|R_0\|_2<1$ 即二次收敛到 $A^{-1}$，纯 GEMM 高度并行
:::
::: card 4. 共轭梯度与 H5 Q2 必杀套路
- **二次等价**：$\frac{1}{2}x^\top Ax - b^\top x = \frac{1}{2}\|x-x^*\|_A^2 + \mathrm{const}$
- **H5 Q2 第一步对比**：$x_1^{(A)} = \frac{b^\top b}{b^\top Ab}b$（靠 $Ax^*=b$ 消去真解，易算）；$x_1^{(2)} = \frac{b^\top x^*}{b^\top b}b$（依赖未知 $x^*$，不可算）
- **CG 短递推与复杂度**：$v_i\perp_A v_j$ 且 $r_i \perp \mathcal{K}_i \implies$ 只需记忆上一步 $d_{k-1}$；至多 $n$ 步精确收敛，误差界 $O(\sqrt{\kappa}\log\frac{1}{\varepsilon})$
- **预条件技巧**：$M=EE^\top \succ 0 \implies$ 改解对称正定系统 $E^{-1}AE^{-\top}y = E^{-1}b$
:::
::::

### 参考来源
- 刘景铖，《计算方法 (Fall 2026)》讲义：`计算方法10-2026Fall.pdf`（P1–P42）、`计算方法9-2026.pdf`（P1–P33）。
- 课程作业：`Assignments_4.pdf`（问题 #7、问题 #10）、`Assignments_5.pdf`（问题 #2）。
- Jonathan Richard Shewchuk, *An Introduction to the Conjugate Gradient Method Without the Agonizing Pain*.
- Stephen Boyd & Lieven Vandenberghe, *Convex Optimization*.
