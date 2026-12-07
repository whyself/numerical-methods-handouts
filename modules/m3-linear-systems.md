<div class="lec-kicker">NUMERICAL METHODS · MODULE 03</div>

# 线性系统、投影与正交分解

<p class="lead">几乎所有科学与工程计算最终都会落到同一个方程上：$Ax = b$。但真实世界给我们的方程组往往“不完美”——观测数据带噪导致方程过多无解，变量过多导致解有无穷多个，或者维度高达百万级根本算不起 $O(n^3)$ 消元。打通这一整片疆域的钥匙只有一把：<strong>选对坐标系与正交表示</strong>——用正交投影驯服最小二乘，用单位根正交基把卷积变成逐点乘法（FFT），用算子范数与条件数看清数值稳定性，再用谱半径驾驭大规模线性迭代。</p>

<Chips :items="['覆盖课件：L4（42 页）+ L5（47 页）+ L6（31 页）', '直击作业：7 道大题（H2 Q4 · H3 Q1–Q3 · H4 Q5–Q6 · H5 Q3）', '2 支 Manim 几何微动画', '3 个交互实验室', '16 张原课件精剪原图']" />

<div class="ctrl"><RevealAll /><span class="muted" style="font-size:13px">图例：<span class="src">L4 P4</span> 为原课件 PDF 页码 · Q 卡片先想再看 · 点击任意原图可放大</span></div>

::: hw [本章靶向导航] 学完本章你将彻底拿下 7 道核心作业大题
- **[H3 问题 #1](#hw3-q1)**：把切比雪夫多项式参数拟合严谨翻译为最小二乘问题 $\arg\min_x \|Ax - b\|_2$。
- **[H3 问题 #2](#hw3-q2)**：行满秩矩阵 $AA^\top$ 可逆性、右伪逆 $A^\dagger = A^\top(AA^\top)^{-1}$、欠定系统的最小 2-范数解，以及 $\|x\|_p \to \|x\|_\infty$ 与范数等价证明。
- **[H2 问题 #4](#hw2-q4)**：区间 $[-1, 1]$ 上积分内积下 $\{1, x, x^2, x^3\}$ 的 Gram–Schmidt 正交化（勒让德正交基）。
- **[H4 问题 #6](#hw4-q6)**：$A^\top A = LL^\top$ 的 Cholesky 分解与 QR 分解的深层联系，以及修改 Gram–Schmidt 构造 $A = RQ$ 分解。
- **[H3 问题 #3](#hw3-q3)**：有限域 $\bmod 5$ 意义下的快速傅里叶变换（正变换求值、逆变换插值与多项式乘法完整递归演练）。
- **[H4 问题 #5](#hw4-q5)**：Frobenius 范数与算子 2-范数的四条核心不等式（$\|A\|_2 \le \|A\|_F \le \sqrt{\mathrm{rank}(A)}\|A\|_2$、$\mathrm{cond}_2(A) \ge 1$、$\|AB\|_F \le \|A\|_F\|B\|_F$ 与 $\|AB\|_F \le \|A\|_2\|B\|_F$）。
- **[H5 问题 #3](#hw5-q3)**：经典数值陷阱辨析——行列式接近 $0$（非零）是否意味着条件数一定很大？
:::

::: prin [课前热身 · 延伸可视化视频] 配套几何直觉与算法动画推荐
- **3Blue1Brown《线性代数的本质》（重点看第 6 讲《行列式》、第 7 讲《逆矩阵、列空间与零空间》、第 8 讲《非方阵》）**：[B站官方熟肉入口](https://www.bilibili.com/video/BV1Ys411k7yQ) ｜ [B站汉语配音全集](https://www.bilibili.com/video/BV1ib411t7YR) ｜ YouTube 单集：[行列式](https://www.youtube.com/watch?v=Ip3X9LOh2dk) / [逆矩阵与列空间](https://www.youtube.com/watch?v=uQhTuRlWMxw) / [非方阵](https://www.youtube.com/watch?v=v8VSDg_WQlA)
  - *推荐理由*：直接打通 A3 列空间投影与右伪逆、A5 Q3 行列式面积缩放 vs 条件数辨析的几何底座。
- **正交投影与最小二乘法专题**：[B站中字《正交投影的公式（最小二乘里会用到）》](https://www.bilibili.com/video/BV12vL7zjEwQ) ｜ [B站《漫谈线性代数12：投影与最小二乘法》](https://www.bilibili.com/video/BV1ArUNB6E83)
- **Householder 变换与 QR 分解**：[B站《矩阵论 Householder 变换 QR 分解》](https://www.bilibili.com/video/BV1vK411R7C4) ｜ [B站《通过 QR 分解优化最小二乘法》](https://www.bilibili.com/video/BV1dajFzEEib) ｜ [YouTube QR 可视化](https://www.youtube.com/watch?v=1zJmtJjD7Qk)
- **Reducible《快速傅里叶变换（FFT）：有史以来最巧妙的算法？》**：[B站高质中配](https://www.bilibili.com/video/BV1Gi2vBBEyK) ｜ [YouTube 原片](https://www.youtube.com/watch?v=h7apO7q16V0)
  - *推荐理由*：公认全网最佳 FFT 算法动画，讲透系数表示 $\leftrightarrow$ 点值表示与单位根奇偶折半。
- **傅里叶几何直觉补充**：[3Blue1Brown 官方双语《形象展示傅里叶变换》](https://www.bilibili.com/video/BV1pW411J7s8)（[YouTube](https://www.youtube.com/watch?v=spUNpyF58BY)） ｜ [漫士沉思录《傅里叶变换，不过就是坐标分解而已》](https://www.bilibili.com/video/BV1eUHjzgEAd)
:::

---

<div class="part-label">PART 1 · 最小二乘法的几何、微积分与变分三位一体</div>

## 3.1 从“无解的超定系统”到“子空间正交投影” <Src p="L4 P3–13" />

在真实数据建模中，方程的个数 $m$ 往往远大于未知参数个数 $n$（**超定系统**<span class="en">Overdetermined System</span>，$m > n$）。例如二维图像配准 <Src p="L4 P8–9" />：我们在两张带噪照片中挑出 $N$ 对匹配点 $p_i \leftrightarrow q_i$，想用**同一个**仿射变换 $q_i \approx Mp_i + t$（6 个未知数 $\theta \in \mathbb{R}^6$）同时拟合全部 $2N$ 个坐标方程。注意建模里的**量词顺序**：我们要的是 $\exists (M, t)\;\text{s.t.}\;\forall i,\; q_i \approx Mp_i + t$，而不是给每个点单独配一个 $(M_i, t_i)$！

<FigGrid>
  <Fig src="/img/m3/l04-p08-img-reg.jpg" cap="二维图像配准：用同一组 6 参数仿射变换 (M, t) 同时拟合多对带噪对应点，形成超定线性系统" p="L4 P8" />
  <Fig src="/img/m3/l04-p04-lsq-proj.jpg" cap="最小二乘的几何本质：在列空间 V = col(A) 中找离目标向量 b 最近的点 b̂ = Ax̂，必满足 r ⊥ V" p="L4 P4" />
</FigGrid>

既然目标向量 $b \in \mathbb{R}^m$ 往往不在列空间 $V := \mathrm{col}(A) = \{Ax \mid x \in \mathbb{R}^n\}$ 里，精确方程 $Ax = b$ 无解；于是我们退一步，寻找 $V$ 中离 $b$ **欧氏距离最近**的点 $\hat{b} = A\hat{x}$ <Src p="L4 P3–4" />：
$$\min_{x \in \mathbb{R}^n} \|Ax - b\|_2^2.$$

怎样在几何上找到一片平面 $V$ 里离空中一点 $b$ 最近的点？**从点 $b$ 朝平面 $V$ 扔下一根铅垂线！** 垂足 $\hat{b} = A\hat{x}$ 就是唯一最近点，而铅垂线本身——**残差向量**<span class="en">Residual Vector</span> $r := b - A\hat{x}$——必须**垂直于整个子空间 $V$**！

先看下面这支 **11 秒 Manim 微动画**，亲眼看候选点 $Ax$ 在列空间平面 $V = \mathrm{Col}(A)$ 上滑动时，误差平方 $\|Ax-b\|_2^2$ 如何随着偏离垂足而严格变大（勾股定理：斜边永远大于直角边！）：

<ManimPlayer
  src="/media/m3/m3-lsq-projection.mp4"
  poster="/media/m3/m3-lsq-projection-poster.jpg"
  title="最小二乘的几何本质：向列空间 Col(A) 正交投影与勾股最优性"
  caption="只有当候选向量 Ax 滑到正下方垂足 b̂ = Ax̂ 时，残差 r = b − Ax̂ 垂直于整个列空间 Col(A)，误差平方 ||Ax − b||² 达到全局最小值。"
/>

::: def 欧氏内积、正交补与最近点判据 @L4 P5–7
对 $u, v \in \mathbb{R}^m$，定义标准**欧氏内积**<span class="en">Euclidean Inner Product</span> $\langle u, v \rangle := u^\top v = \sum_{i=1}^m u_i v_i$，它诱导出 2-范数 $\|u\|_2 = \sqrt{\langle u, u \rangle}$。称 $u \perp v \iff \langle u, v \rangle = 0$；子空间 $V$ 的**正交补**<span class="en">Orthogonal Complement</span>为 $V^\perp := \{u \in \mathbb{R}^m \mid \langle u, v \rangle = 0,\;\forall v \in V\}$。

**正交投影定理（最近点判据）**<Src p="L4 P6" />：令 $V = \mathrm{col}(A)$，$\hat{b} = A\hat{x} \in V$，$r = b - \hat{b}$。则
$$\hat{b} \text{ 是 } V \text{ 中离 } b \text{ 最近的点} \iff r \perp V \iff A^\top(A\hat{x} - b) = 0.$$
- **必要性（不垂直就能更近）**：若存在 $v \in V$ 使 $\langle r, v \rangle \neq 0$，沿 $\hat{b} + tv \in V$ 移动，取 $t^* = \frac{\langle r, v \rangle}{\|v\|_2^2}$ 得 $\|r - t^* v\|_2^2 = \|r\|_2^2 - \frac{\langle r, v \rangle^2}{\|v\|_2^2} < \|r\|_2^2$，矛盾！
- **充分性（垂直则勾股锁死最小）**：若 $r \perp V$，任取 $y \in V$，因 $\hat{b} - y \in V$ 与 $r$ 正交，由勾股定理
  $$\|b - y\|_2^2 = \|(b - \hat{b}) + (\hat{b} - y)\|_2^2 = \|r\|_2^2 + \|\hat{b} - y\|_2^2 \ge \|r\|_2^2,$$
  且等号成立当且仅当 $y = \hat{b}$（因此**投影点 $\hat{b}$ 永远唯一**；当且仅当 $A$ **列满秩**时，系数解 $\hat{x}$ 才唯一！）。
:::

### 3.1.1 一个条件，三种语言：几何、微积分与变分 <Src p="L4 P7, P10–13, P39" />

由于 $V = \mathrm{col}(A)$ 由 $A$ 的各列 $A_1, \dots, A_n$ 张成，$r \perp V$ 等价于 $A_j^\top(b - A\hat{x}) = 0$（$\forall j$），拼成矩阵就是著名的**法线方程**<span class="en">Normal Equations</span> <Src p="L4 P7" />：
$$A^\top A \hat{x} = A^\top b.$$
名字里的 *normal* 正是“法向 / 垂直”的意思！更妙的是，同一个方程可以从三种截然不同的数学语言一眼看穿 <Src p="L4 P10–13" />：
1. **几何语言**：残差垂直于列空间，$b - A\hat{x} \perp \mathrm{col}(A)$；
2. **微积分语言（局部线性化）**<Src p="L4 P10–11" />：记 $F(x) = \|Ax - b\|_2^2$，沿任意方向 $h$ 展开
   $$F(x + th) = \|Ax - b + tAh\|_2^2 = F(x) + 2t\langle A^\top(Ax - b), h\rangle + t^2\|Ah\|_2^2,$$
   立刻读出梯度 $\nabla F(x) = 2A^\top(Ax - b)$，驻点条件 $\nabla F(\hat{x}) = 0$ 即法线方程；
3. **变分语言（直接给出全局最优）**<Src p="L4 P12" />：对任意扰动 $h \in \mathbb{R}^n$ 有精确恒等式
   $$F(\hat{x} + h) = F(\hat{x}) + 2h^\top A^\top(A\hat{x} - b) + \|Ah\|_2^2.$$
   一旦 $A^\top(A\hat{x} - b) = 0$，一次项彻底消失，剩下 $\|Ah\|_2^2 \ge 0$——因此任何满足法线方程的 $\hat{x}$ **自动是全局最小值点**，无需再检查二阶 Hessian！

<Fig src="/img/m3/l04-p13-three-views.jpg" cap="同一个法线方程 Aᵀ(Ax̂ − b) = 0 的三种等价语言：几何正交、微积分驻点与变分全局极小" p="L4 P13" size="md" />

先在下面的交互实验室里亲手拖动直线斜率与截距，验证“唯有最优解满足 $A^\top r = 0$”，再切换到 Tab 2 体验 Gram–Schmidt 正交化与近共线陷阱！

<M3LeastSquaresGSLab />

::: hw [Homework #3 · 问题 #1] 切比雪夫多项式参数拟合与最小二乘建模 {#hw3-q1}
**原题**：给定矩阵 $A \in \mathbb{R}^{n \times n}$ 和向量 $\boldsymbol{b} \in \mathbb{R}^n$，最小二乘法可以解决如下问题：
$$\arg\min_{\boldsymbol{x} \in \mathbb{R}^n} \; \|A\boldsymbol{x} - \boldsymbol{b}\|_2.$$
现在考虑如下切比雪夫多项式的参数拟合问题：

> 令 $\boldsymbol{t}(x) = [T_0(x)\;\; T_1(x)\;\; T_2(x)\;\; \cdots\;\; T_n(x)]^\top$，其中，对于 $0 \le i \le n$，$T_i(x) = \cos(i\arccos x)$ 是切比雪夫多项式。现在，给定 $n+1$ 个点对 $\{(x_i, y_i) \in \mathbb{R}^2 \mid 0 \le i \le n\}$，请找到 $\boldsymbol{a} \in \mathbb{R}^{n+1}$，使得多项式 $p(x) = \boldsymbol{a}^\top \boldsymbol{t}(x)$ 最小化 $\sum_{i=0}^n (p(x_i) - y_i)^2$。

请将该问题翻译为最小二乘法能解决的问题（具体的，应该说明如何设置 $A, \boldsymbol{b}$，以及求解完成之后 $\boldsymbol{x}$ 的含义）。

---

#### 直观破题
把“拟合模型对未知参数 $\boldsymbol{a}$ 是线性的”这件事写成矩阵乘向量！虽然每个基函数 $T_j(x)$ 关于自变量 $x$ 是高度非线性的，但 $p(x_i) = \sum_{j=0}^n a_j T_j(x_i)$ 关于待求系数 $a_0, \dots, a_n$ 是**纯粹的线性组合**。把第 $i$ 个样本点的基函数值排成矩阵的第 $i$ 行，最小化误差平方和 $\sum_{i=0}^n (p(x_i) - y_i)^2$ 就原封不动地等价于最小化欧氏范数 $\|A\boldsymbol{x} - \boldsymbol{b}\|_2$！
*(维度小细节：原题框内有 $n+1$ 个数据点与 $n+1$ 个未知系数 $\boldsymbol{a} \in \mathbb{R}^{n+1}$，因此翻译后的方阵维数是 $(n+1) \times (n+1)$，向量维数是 $n+1$。)*

---

#### 满分严谨解答

因为函数 $s \mapsto s^2$ 在 $[0, +\infty)$ 上严格单调递增，最小化目标函数
$$\sum_{i=0}^n \bigl(p(x_i) - y_i\bigr)^2 = \sum_{i=0}^n \left(\sum_{j=0}^n a_j T_j(x_i) - y_i\right)^2$$
完全等价于最小化其平方根（欧氏 2-范数）$\|A\boldsymbol{x} - \boldsymbol{b}\|_2$。

具体设置如下（将最小二乘框架中的维数取为 $N = n+1$）：

1. **设计矩阵 $A \in \mathbb{R}^{(n+1) \times (n+1)}$**：
   矩阵的第 $i$ 行对应第 $i$ 个采样点 $x_i$，第 $j$ 列对应第 $j$ 个切比雪夫基多项式 $T_j$（下标从 $0$ 计至 $n$），即 $A_{i,j} = T_j(x_i)$：
   $$A := \begin{pmatrix} \boldsymbol{t}(x_0)^\top \\ \boldsymbol{t}(x_1)^\top \\ \vdots \\ \boldsymbol{t}(x_n)^\top \end{pmatrix} = \begin{pmatrix} T_0(x_0) & T_1(x_0) & T_2(x_0) & \cdots & T_n(x_0) \\ T_0(x_1) & T_1(x_1) & T_2(x_1) & \cdots & T_n(x_1) \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ T_0(x_n) & T_1(x_n) & T_2(x_n) & \cdots & T_n(x_n) \end{pmatrix} \in \mathbb{R}^{(n+1)\times(n+1)}.$$
2. **目标向量 $\boldsymbol{b} \in \mathbb{R}^{n+1}$**：
   由所有样本的观测函数值按对应顺序堆叠而成：
   $$\boldsymbol{b} := \begin{pmatrix} y_0 \\ y_1 \\ \vdots \\ y_n \end{pmatrix} \in \mathbb{R}^{n+1}.$$
3. **求解所得 $\boldsymbol{x} \in \mathbb{R}^{n+1}$ 的含义**：
   在该构造下，$(A\boldsymbol{x})_i = \sum_{j=0}^n x_j T_j(x_i) = \boldsymbol{x}^\top \boldsymbol{t}(x_i)$，于是
   $$\|A\boldsymbol{x} - \boldsymbol{b}\|_2^2 = \sum_{i=0}^n \bigl(\boldsymbol{x}^\top \boldsymbol{t}(x_i) - y_i\bigr)^2.$$
   因此，最小二乘法求出的最优解向量 $\hat{\boldsymbol{x}} = (\hat{x}_0, \hat{x}_1, \dots, \hat{x}_n)^\top$ 正是所求的**切比雪夫多项式展开系数向量 $\boldsymbol{a}$**，由此直接得到最优拟合多项式：
   $$p(x) = \hat{\boldsymbol{x}}^\top \boldsymbol{t}(x) = \sum_{j=0}^n \hat{x}_j T_j(x). \quad \blacksquare$$

*(补充注记：若 $x_0, \dots, x_n \in [-1, 1]$ 两两互异，由于 $\{T_0, \dots, T_n\}$ 是次数不超过 $n$ 的多项式空间 $\mathcal{P}_n$ 的一组基，矩阵 $A$ 是广义范德蒙德矩阵且可逆，此时最小残差恰为 $0$，最小二乘解退化为唯一的切比雪夫插值多项式；若样本点个数 $m > n+1$，则只需令 $A \in \mathbb{R}^{m \times (n+1)}$、$\boldsymbol{b} \in \mathbb{R}^m$，上述翻译依然完全适用。)*
:::

::: variant [期末高频变式] 问题 #1 如果改一改怎么考？
1. **改考加权最小二乘（Weighted Least Squares）**：给不同采样点赋正权重 $w_i > 0$，要求最小化 $\sum_i w_i (p(x_i) - y_i)^2$。解法只需左右同乘对角阵 $W^{1/2} = \mathrm{diag}(\sqrt{w_0}, \dots, \sqrt{w_n})$，翻译为 $\min \| (W^{1/2} A)\boldsymbol{x} - W^{1/2}\boldsymbol{b} \|_2$！
2. **改考非线性模型线性化（如指数拟合 $y \approx c_1 e^{c_2 t}$）**：先对两边取对数化成 $\ln y \approx \ln c_1 + c_2 t$，令 $x_1 = \ln c_1, x_2 = c_2$ 再套最小二乘（注意它最小化的是对数残差而非原始残差！）。
:::

---

<div class="part-label">PART 2 · 正交化、QR 分解、伪逆与函数空间投影</div>

## 3.2 为什么不能直接硬算 $(A^\top A)^{-1} A^\top b$？——Gram–Schmidt 与 QR 分解 <Src p="L4 P14–25, P40" />

既然法线方程 $A^\top A \hat{x} = A^\top b$ 已经写出了公式 $\hat{x} = (A^\top A)^{-1} A^\top b$，为什么数值算法课绝不推荐直接先算 $A^\top A$ 再求逆？

看下面原课件的几何诊断 <Src p="L4 P14–15" />：如果矩阵 $A$ 的两列非常接近（$A_1 \approx A_2$），沿着方向 $z = (1, -1)^\top$ 有 $Az = A_1 - A_2 \approx 0$——系数巨变而拟合向量几乎不动。更糟糕的是，一旦显式构造 $A^\top A$，原本的微小尺度 $\varepsilon$ 会立刻被**平方压扁成 $\varepsilon^2$**！在双精度浮点（$\epsilon_{\text{mach}} \approx 10^{-16}$）下，只要 $\varepsilon \approx 10^{-8}$，原矩阵 $A$ 明明还清晰可辨，$A^\top A$ 在机器眼里却已经彻底塌成奇异矩阵！

<FigGrid>
  <Fig src="/img/m3/l04-p14-near-dep.jpg" cap="近线性相关几何危机：A₁ ≈ A₂ 时沿 z=(1,−1)ᵀ 方向被 A 严重压扁，形成 AᵀA 会使敏感度平方恶化" p="L4 P14" />
  <Fig src="/img/m3/l04-p17-gram-schmidt.jpg" cap="Gram–Schmidt 核心一步：从 A₂ 中减去沿 q₁ 的投影分量，剩下的 y₂ 严格垂直于 q₁" p="L4 P17" />
</FigGrid>

破局之道无比干净：**如果列向量两两标准正交（$Q^\top Q = I_n$），法线方程会瞬间彻底解耦** <Src p="L4 P16" />：
$$Q^\top Q \hat{c} = Q^\top b \implies \hat{c} = Q^\top b, \qquad \hat{c}_j = q_j^\top b = \langle q_j, b \rangle.$$
不需要任何求逆，每个系数就是独立的一次内积投影！因此，我们把任意列满秩矩阵 $A \in \mathbb{R}^{m \times n}$ 分解为 **QR 分解** <Src p="L4 P17–21" />：
$$A = QR, \qquad Q \in \mathbb{R}^{m\times n}\;(Q^\top Q = I_n), \qquad R \in \mathbb{R}^{n\times n} \text{ 可逆上三角}.$$

<FigGrid>
  <Fig src="/img/m3/l04-p20-qr-commute.jpg" cap="QR 分解的交换图直觉：R 负责在系数空间换坐标 c = Rx，Q 用标准正交基张成同一个列空间 col(A) = col(Q)" p="L4 P20" />
  <Fig src="/img/m3/l04-p24-ortho-vs-gen.jpg" cap="正交变换保持长度与直角（‖Qδx‖₂ = ‖δx‖₂），绝不放大 2-范数误差，而一般线性变换可能拉伸剪切" p="L4 P24" />
</FigGrid>

用 QR 求解最小二乘只需两步（全程不构造 $A^\top A$，也不显式求逆）<Src p="L4 P21" />：
1. **正交投影**：计算 $\hat{c} = Q^\top b$；
2. **回代换坐标**：解上三角线性系统 $R\hat{x} = \hat{c}$。

### 3.2.1 三种构造 QR 的算法：CGS、MGS 与 Householder 反射 <Src p="L4 P18–19, P25, P40" />

::: def Classical vs Modified Gram–Schmidt 与 Householder 反射 @L4 P18–19, P25, P40
1. **经典 Gram–Schmidt (CGS)**：对第 $j$ 列 $A_j$，一次性对原始列做所有投影 $r_{ij} = q_i^\top A_j$（$i < j$），再相减 $y = A_j - \sum_{i<j} r_{ij} q_i$，归一化 $r_{jj} = \|y\|_2,\; q_j = y / r_{jj}$。
2. **改进 Gram–Schmidt (MGS)**：逐个减去投影后，**立刻用更新后的残差 $y$** 计算下一个投影系数 $r_{ij} = q_i^\top y$，再更新 $y \leftarrow y - r_{ij} q_i$。
   - 精确算术下 CGS 与 MGS 完全等价；但在有限精度浮点下，当 $A$ 病态时 CGS 会迅速丧失正交性，MGS 的正交保持显著更好！
3. **Householder 反射（稠密 QR 的工业黄金标准）**<Src p="L4 P25, P40" />：
   对任意单位向量 $v$，定义反射矩阵 $H = I - 2vv^\top$，满足对称且正交（$H^\top = H,\; H^\top H = I$）。
   要一次把非零向量 $x$ 映到坐标轴 $\pm\|x\|_2 e_1$（同时消掉首元以下的全部尾部！），只需取镜面法向量 $v \propto x \mp \|x\|_2 e_1$（工程上选与 $x_1$ 同号的那一支避免相近数相减抵消）。依次左乘 $H_1, H_2, \dots, H_n$ 即把 $A$ 化成上三角 $R$，且**全程每一步都是严格保长度的正交变换**！
:::

<Fig src="/img/m3/l04-p25-householder.jpg" cap="Householder 反射几何：一次正交镜面反射即可保持长度并同时消掉当前列的整段尾部，逐步构造 R" p="L4 P25" size="md" />

<ManimPlayer
  src="/media/m3/m3-householder-reflection.mp4"
  poster="/media/m3/m3-householder-reflection-poster.jpg"
  title="Householder 镜像反射：一拍把任意向量对齐坐标轴"
  caption="选定法向量 u ∝ x − ‖x‖e₁ 后，正交镜像矩阵 H = I − 2uuᵀ 保持向量长度不变，沿镜面垂直方向把 x 精准翻转到 e₁ 轴，一步消去下方所有分量。"
/>

### 3.2.2 投影矩阵、列满秩左伪逆与行满秩右伪逆 <Src p="L4 P22–23, P37–38" />

有了标准正交基 $Q$，**正交投影矩阵**<span class="en">Orthogonal Projection Matrix</span>写作 $P := QQ^\top$（满足对称 $P^\top = P$ 且幂等 $P^2 = P$）。它把任意向量 $b$ 唯一正交拆成两段：$b = Pb + (I-P)b$，前者落在 $\mathrm{col}(A)$，后者落在 $\mathrm{col}(A)^\perp$ <Src p="L4 P22" />。

而在矩阵方程的“广义求逆”——**Moore–Penrose 伪逆**<span class="en">Moore–Penrose Pseudoinverse</span>上，**超定（瘦高、列满秩）**与**欠定（矮胖、行满秩）**呈现出完美的对偶美学 <Src p="L4 P23, P37–38" />：

| 系统形态 | 几何特征 | 伪逆公式 $A^\dagger$ | 核心性质 | $x^* = A^\dagger b$ 的极值含义 |
|---|---|---|---|---|
| **超定 / 列满秩** ($m \ge n$) | 方程过多，通常无解 | $A^\dagger = (A^\top A)^{-1}A^\top = R^{-1}Q^\top$ | **左逆**：$A^\dagger A = I_n$，$AA^\dagger = P_{\mathrm{col}(A)}$ | **最小二乘解**：$\arg\min_x \|Ax - b\|_2$ |
| **欠定 / 行满秩** ($m \le n$) | 变量过多，有无穷多解 | $A^\dagger = A^\top (AA^\top)^{-1}$ | **右逆**：$AA^\dagger = I_m$，$A^\dagger A = P_{\mathrm{row}(A)}$ | **最小范数解**：$\arg\min_{Ax=b} \|x\|_2$ |

下面两道重磅作业题，分别深挖“行满秩右伪逆 + 最小范数解 + 向量范数等价”和“Cholesky/QR 关系 + $A = RQ$ 反向正交化”！

::: hw [Homework #3 · 问题 #2] 行满秩右伪逆、最小 2-范数解与向量范数等价性 {#hw3-q2}
**原题**：
1. 假设矩阵 $A \in \mathbb{R}^{n \times m}\;(n \le m)$ 的行是线性无关的，请证明 $AA^\top$ 是可逆的，并找出矩阵 $A^\dagger \in \mathbb{R}^{m \times n}$ 使得 $AA^\dagger = I_n$。（HINT：$A^\dagger$ 的表达式里面可以出现 $(AA^\top)^{-1}$）
2. 对于有无穷组解的线性方程组 $Ax = b$，如果 $A$ 的行是线性无关的，请证明 $x = A^\dagger b$ 是这些解里面 2-范数最小的。（HINT：可以尝试从几何直观中思考，长度什么时候最短）
3. 对于向量 $\boldsymbol{x} \in \mathbb{R}^n$ 和整数 $p > 0$，$\boldsymbol{x}$ 的 $p$-范数定义为 $\|\boldsymbol{x}\|_p \triangleq \left(\sum_{i=1}^n |x_i|^p\right)^{1/p}$。请证明 $\lim_{p \to \infty} \|\boldsymbol{x}\|_p = \|\boldsymbol{x}\|_\infty = \max_{1 \le i \le n} |x_i|$。
4. 对于向量 $\boldsymbol{x} \in \mathbb{R}^n$，请证明 $\|\boldsymbol{x}\|_\infty \le \|\boldsymbol{x}\|_2 \le \sqrt{n}\,\|\boldsymbol{x}\|_\infty$。

---

#### 直观破题
- **第 (1) 问**：证方阵 $AA^\top$ 可逆，最干脆的办法就是证它的零空间只有零向量！一旦 $(AA^\top)v = 0$，左边再点乘一个 $v^\top$ 立刻变成 $\|A^\top v\|_2^2 = 0 \implies A^\top v = 0$，而 $A^\top v$ 正是 $A$ 各行的线性组合！
- **第 (2) 问**：欠定方程组 $Ax = b$ 的全部解构成一条平移过的仿射子空间 $x^* + \ker(A)$。原点到这条仿射子空间的最短连线必须**垂直于整个 $\ker(A)$**，也就是落在正交补 $\ker(A)^\perp = \mathrm{row}(A) = \mathrm{col}(A^\top)$ 里！看 $x^* = A^\top \bigl((AA^\top)^{-1}b\bigr)$，它生来就是 $A^\top$ 的列线性组合，天然垂直于任意 $z \in \ker(A)$，勾股定理一锤定音！
- **第 (3) 问**：把绝对值最大的那个分量 $M = \|\boldsymbol{x}\|_\infty$ 从 $p$ 次根号里提出来，剩下的夹逼不等式就是 $M \le \|\boldsymbol{x}\|_p \le n^{1/p} M$，当 $p \to \infty$ 时 $n^{1/p} \to 1$！
- **第 (4) 问**：平方和里单独挑最大项平方就得左半边，把全部 $n$ 项都放大成最大项平方就得右半边！

---

#### 满分严谨解答

**第 1 问证明（$AA^\top$ 可逆与右伪逆 $A^\dagger$ 构造）：**
设 $v \in \mathbb{R}^n$ 满足 $(AA^\top)v = 0$。两边左乘 $v^\top$，得：
$$0 = v^\top A A^\top v = (A^\top v)^\top (A^\top v) = \|A^\top v\|_2^2 \implies A^\top v = 0.$$
将 $A$ 按行分块写作 $A = \begin{pmatrix} r_1^\top \\ \vdots \\ r_n^\top \end{pmatrix}$，则 $A^\top v = \sum_{i=1}^n v_i r_i = 0$。因为 $A$ 的行向量 $r_1, \dots, r_n$ 线性无关，必有 $v_1 = \dots = v_n = 0$，即 $v = 0$。
因此方阵 $AA^\top \in \mathbb{R}^{n \times n}$ 的零空间平凡（满秩），故 **$AA^\top$ 可逆**。

构造右伪逆矩阵：
$$A^\dagger := A^\top (AA^\top)^{-1} \in \mathbb{R}^{m \times n}.$$
直接验证：
$$AA^\dagger = A A^\top (AA^\top)^{-1} = I_n. \quad \blacksquare$$

---

**第 2 问证明（$x^* = A^\dagger b$ 是最小 2-范数解）：**
记 $x^* := A^\dagger b = A^\top (AA^\top)^{-1} b$，并记 $y := (AA^\top)^{-1} b \in \mathbb{R}^n$，则 $x^* = A^\top y$。
1. **验证是解**：$Ax^* = AA^\dagger b = I_n b = b$，故 $x^*$ 是方程组 $Ax = b$ 的一个解。
2. **验证与零空间正交**：任取方程组 $Ax = b$ 的另一个解 $x \in \mathbb{R}^m$，令 $z := x - x^*$，则
   $$Az = Ax - Ax^* = b - b = 0 \implies z \in \ker(A).$$
   计算 $x^*$ 与 $z$ 的欧氏内积：
   $$\langle x^*, z \rangle = (x^*)^\top z = (A^\top y)^\top z = y^\top (Az) = y^\top 0 = 0,$$
   即 $x^* \perp z$。
3. **勾股定理得出唯一最小性**：
   $$\|x\|_2^2 = \|x^* + z\|_2^2 = \|x^*\|_2^2 + 2\langle x^*, z \rangle + \|z\|_2^2 = \|x^*\|_2^2 + \|z\|_2^2 \ge \|x^*\|_2^2,$$
   两边开平方得 $\|x\|_2 \ge \|x^*\|_2$，且等号成立当且仅当 $z = 0$（即 $x = x^*$）。故 $x^* = A^\dagger b$ 是所有解中唯一 2-范数最小的解。 $\blacksquare$

---

**第 3 问证明（$\lim_{p \to \infty} \|\boldsymbol{x}\|_p = \|\boldsymbol{x}\|_\infty$）：**
记 $M := \|\boldsymbol{x}\|_\infty = \max_{1 \le i \le n} |x_i|$。
- **情形一（$\boldsymbol{x} = \mathbf{0}$）**：$M = 0$，且对任意 $p > 0$ 有 $\|\boldsymbol{x}\|_p = 0$，极限显然为 $0 = M$。
- **情形二（$\boldsymbol{x} \neq \mathbf{0}$，故 $M > 0$）**：存在下标 $i_0 \in \{1, \dots, n\}$ 使得 $|x_{i_0}| = M$，且对一切 $1 \le i \le n$ 有 $0 \le |x_i| \le M$。因此对任意正整数 $p > 0$：
  $$M^p = |x_{i_0}|^p \le \sum_{i=1}^n |x_i|^p \le \sum_{i=1}^n M^p = n M^p.$$
  对不等式三边同取 $1/p$ 次幂（因 $p > 0$，$t \mapsto t^{1/p}$ 在 $[0, \infty)$ 上单调递增），得：
  $$M \le \|\boldsymbol{x}\|_p \le n^{1/p} M.$$
  注意到 $\lim_{p \to \infty} n^{1/p} = \lim_{p \to \infty} e^{(\ln n)/p} = e^0 = 1$，故由**夹逼准则**<span class="en">Squeeze Theorem</span>立得：
  $$\lim_{p \to \infty} \|\boldsymbol{x}\|_p = M = \|\boldsymbol{x}\|_\infty. \quad \blacksquare$$

---

**第 4 问证明（$\|\boldsymbol{x}\|_\infty \le \|\boldsymbol{x}\|_2 \le \sqrt{n}\,\|\boldsymbol{x}\|_\infty$）：**
沿用记号 $M = \|\boldsymbol{x}\|_\infty = \max_{1 \le i \le n} |x_i|$，取 $i_0$ 使 $|x_{i_0}| = M$。由于每一项 $|x_i|^2 \ge 0$ 且 $|x_i|^2 \le M^2$，有：
$$M^2 = |x_{i_0}|^2 \le \sum_{i=1}^n |x_i|^2 = \|\boldsymbol{x}\|_2^2 \le \sum_{i=1}^n M^2 = n M^2.$$
三边同取算术平方根即得：
$$\|\boldsymbol{x}\|_\infty \le \|\boldsymbol{x}\|_2 \le \sqrt{n}\,\|\boldsymbol{x}\|_\infty. \quad \blacksquare$$
*(注：取 $x = e_1 = (1, 0, \dots, 0)^\top$ 时左端取等；取 $x = \mathbf{1} = (1, 1, \dots, 1)^\top$ 时右端取等。)*
:::

::: variant [期末高频变式] 问题 #2 如果改一改怎么考？
1. **改考 1-范数与 2-范数的等价界**：利用 Cauchy–Schwarz 不等式 $\sum_{i=1}^n 1 \cdot |x_i| \le \sqrt{n}\,\|x\|_2$ 和平方和放缩 $\|x\|_2^2 \le (\sum |x_i|)^2$，可一步证出 $\|x\|_2 \le \|x\|_1 \le \sqrt{n}\,\|x\|_2$！
2. **改考数值稳定的行满秩最小范数解算法**：工程上避免直接构造 $AA^\top$（同样会把条件数平方！），而是对 $A^\top$ 做 QR 分解 $A^\top = QR$（等价于下面 H4 Q6 的 $A = LQ$），于是 $A^\dagger b = Q(R^\top)^{-1} b$：只需前代解下三角系统 $R^\top y = b$ 再算 $x^* = Qy$！
:::

::: hw [Homework #4 · 问题 #6] Cholesky 分解与 QR 的联系及 $A = RQ$ 分解构造 {#hw4-q6}
**原题**：
1. 给定矩阵 $A \in \mathbb{R}^{m \times n}$，假设对 $A^\top A$ 的楚列斯基 (Cholesky) 分解有 $A^\top A = LL^\top$，其中 $L$ 为下三角阵。考虑 $Q := A(L^\top)^{-1}$，请证明 $Q$ 的列是正交的，并推导 $A^\top A$ 的楚列斯基 (Cholesky) 分解与 $A$ 的 QR 分解之间的关系。
2. 给定矩阵 $A \in \mathbb{R}^{m \times n}$，$m \le n$，它一定能被分解为 $A = RQ$，其中 $R$ 为上三角阵，且 $Q$ 为正交矩阵。请设计一个分解的方法，进而证明 $A = RQ$ 分解的存在性。（HINT：尝试修改 Gram-Schmidt 过程。）

---

#### 直观破题
- **第 (1) 问**：Cholesky 分解把对称正定阵 $A^\top A$ 拆成 $LL^\top$，而 QR 分解把 $A$ 拆成 $QR$ 后，一乘转置立刻得到 $A^\top A = R^\top Q^\top Q R = R^\top R$！对比两式，$L$ 就是 $R^\top$（下三角阵转置正好是上三角阵），把 $R = L^\top$ 从 $A$ 右侧“除掉”得到的 $Q = A(L^\top)^{-1}$ 自然就是列标准正交阵！
- **第 (2) 问**：把矩阵乘法 $A = RQ$ 按行展开！因为 $R$ 是**上三角矩阵**（下三角全为 $0$），第 $i$ 行 $a_i^\top = \sum_{j=i}^m r_{ij} q_j^\top$ 只用到**下标 $\ge i$ 的靠后正交行**！普通 QR 是按列“从左到右”做 Gram–Schmidt；要构造 $A = RQ$，只需**按行“从下到上”（从最后一行第 $m$ 行倒着往第 1 行）做 Gram–Schmidt 正交化**即可！遇到线性相关的行时只需令对角元 $r_{ii}=0$ 并在正交补中任补一个单位向量，就能无条件保证对**任意** $m \le n$ 矩阵（哪怕不满秩！）都严格存在！

---

#### 满分严谨解答

**第 1 问解答（$Q = A(L^\top)^{-1}$ 的正交性与 Cholesky–QR 关系）：**
*(注：题设出现 $(L^\top)^{-1}$，隐含 $L$ 可逆，即 $A^\top A = LL^\top$ 对称正定、$A$ 列满秩，且通常按 Cholesky 标准约定取 $L$ 的对角元均为正数。)*

1. **证明 $Q$ 的列两两标准正交**：
   由 $Q = A(L^\top)^{-1}$ 及 $(L^\top)^{-1} = (L^{-1})^\top$，计算 $Q^\top Q$：
   $$Q^\top Q = \bigl(A(L^\top)^{-1}\bigr)^\top \bigl(A(L^\top)^{-1}\bigr) = L^{-1} (A^\top A) (L^\top)^{-1}.$$
   将 Cholesky 分解 $A^\top A = LL^\top$ 代入上式：
   $$Q^\top Q = L^{-1} (L L^\top) (L^\top)^{-1} = (L^{-1} L)(L^\top (L^\top)^{-1}) = I_n \cdot I_n = I_n.$$
   因此 $Q$ 的各列不仅两两正交，而且都是单位向量（即**列标准正交**）。

2. **推导 Cholesky 分解与 QR 分解之间的关系**：
   将 $Q = A(L^\top)^{-1}$ 两边右乘 $L^\top$，立刻得到：
   $$A = Q L^\top.$$
   因为 $L \in \mathbb{R}^{n \times n}$ 是下三角矩阵，所以 $R := L^\top \in \mathbb{R}^{n \times n}$ 是**上三角矩阵**，且 $Q \in \mathbb{R}^{m \times n}$ 满足 $Q^\top Q = I_n$。因此，$A = Q L^\top$ **正是矩阵 $A$ 的约化 QR 分解**（其中 $R = L^\top$）。
   反之，若 $A = QR$ 是列满秩矩阵 $A$ 的约化 QR 分解（约定 $R$ 对角元为正以保证唯一性），则
   $$A^\top A = (QR)^\top (QR) = R^\top (Q^\top Q) R = R^\top R.$$
   令 $L := R^\top$（对角元为正的下三角矩阵），由对称正定矩阵 Cholesky 分解的唯一性知：
   $$R = L^\top \quad \Longleftrightarrow \quad L = R^\top, \qquad Q = A (L^\top)^{-1} = A R^{-1}.$$
   **结论**：$A$ 的 QR 分解中的上三角因子 $R$ 恰好是 $A^\top A$ 的 Cholesky 下三角因子 $L$ 的转置（$R = L^\top$）；在数值计算中，用 QR（如 Householder）直接求 $R$ 比先形成 $A^\top A$ 再做 Cholesky 稳定得多，因为它避免了条件数平方恶化。 $\blacksquare$

---

**第 2 问解答（修改 Gram–Schmidt 构造 $A = RQ$ 分解并证明存在性）：**

将 $A \in \mathbb{R}^{m \times n}\;(m \le n)$ 按行写作 $A = \begin{pmatrix} a_1^\top \\ a_2^\top \\ \vdots \\ a_m^\top \end{pmatrix}$，其中每个 $a_i \in \mathbb{R}^n$。我们希望构造上三角矩阵 $R = (r_{ij}) \in \mathbb{R}^{m \times m}$（满足 $i > j$ 时 $r_{ij} = 0$）以及行标准正交矩阵 $Q = \begin{pmatrix} q_1^\top \\ \vdots \\ q_m^\top \end{pmatrix} \in \mathbb{R}^{m \times n}$（满足 $QQ^\top = I_m$；若 $m = n$ 则 $Q$ 是 $n \times n$ 正交方阵；若要求 $Q \in \mathbb{R}^{n \times n}$ 为完整正交方阵，下文亦给出扩充方式），使得对每一行 $i = 1, \dots, m$ 均有：
$$a_i^\top = \sum_{j=i}^m r_{ij} q_j^\top \iff a_i = \sum_{j=i}^m r_{ij} q_j.$$

**算法设计（反向行 Gram–Schmidt 正交化）**：
从最后一行 $i = m$ 倒序递推至第 $1$ 行 $i = 1$：
1. **初始化**：当 $i = m$ 时，设已正交化向量集为空；令 $y_m := a_m$。
2. **倒序循环**（对 $i = m, m-1, \dots, 1$）：
   - **正交投影消去**：对所有已构造出的靠后单位正交向量 $q_{i+1}, \dots, q_m$，计算内积系数并减去对应分量：
     $$r_{ij} := \langle a_i, q_j \rangle = a_i^\top q_j \quad (j = i+1, \dots, m), \qquad y_i := a_i - \sum_{j=i+1}^m r_{ij} q_j.$$
     （实际实现可采用 MGS 风格逐项更新 $y_i$ 以提升数值稳定性。）
   - **归一化（兼顾秩亏情形）**：
     - **情形 A（$y_i \neq \mathbf{0}$）**：令 $r_{ii} := \|y_i\|_2 > 0$，取单位向量 $q_i := \frac{y_i}{r_{ii}}$；
     - **情形 B（$y_i = \mathbf{0}$，即 $a_i$ 已落在 $\mathrm{span}\{q_{i+1}, \dots, q_m\}$ 内）**：令 $r_{ii} := 0$。由于已构造的向量共有 $m - i < m \le n$ 个，其正交补 $\mathrm{span}\{q_{i+1}, \dots, q_m\}^\perp \subseteq \mathbb{R}^n$ 的维数为 $n - (m-i) \ge 1$，故必可在其中任选一个单位向量作为 $q_i$！
   - 对所有 $j < i$，置 $r_{ij} := 0$。

**正确性与存在性证明**：
1. **$Q$ 的正交性**：由归纳法，假设 $q_{i+1}, \dots, q_m$ 两两标准正交。在情形 A 中，对任意 $k \in \{i+1, \dots, m\}$ 有
   $$\langle y_i, q_k \rangle = \langle a_i, q_k \rangle - \sum_{j=i+1}^m r_{ij} \langle q_j, q_k \rangle = r_{ik} - r_{ik} = 0,$$
   故 $q_i = y_i / \|y_i\|_2$ 是单位向量且与 $q_{i+1}, \dots, q_m$ 全部正交；在情形 B 中，$q_i$ 直接选自它们的正交补中的单位向量。因此循环结束时，$q_1, \dots, q_m \in \mathbb{R}^n$ 构成一组标准正交向量，即 $Q \in \mathbb{R}^{m \times n}$ 满足 $QQ^\top = I_m$。
2. **$R$ 的上三角性**：算法显式定义当 $i > j$ 时 $r_{ij} = 0$，故 $R \in \mathbb{R}^{m \times m}$ 为上三角矩阵。
3. **重构等式 $A = RQ$ 精确成立**：对每个 $i \in \{1, \dots, m\}$，无论处于情形 A（$y_i = r_{ii} q_i$）还是情形 B（$y_i = 0 = 0 \cdot q_i = r_{ii} q_i$），总有
   $$a_i = y_i + \sum_{j=i+1}^m r_{ij} q_j = r_{ii} q_i + \sum_{j=i+1}^m r_{ij} q_j = \sum_{j=i}^m r_{ij} q_j.$$
   两边取转置并按行堆叠，即得 $A = RQ$。
4. **（若要求 $Q \in \mathbb{R}^{n \times n}$ 为完整正交方阵的扩充说明）**：当 $m < n$ 时，可将标准正交向量组 $\{q_1, \dots, q_m\}$ 任意扩充为 $\mathbb{R}^n$ 的一组标准正交基 $\{q_1, \dots, q_m, \tilde{q}_{m+1}, \dots, \tilde{q}_n\}$ 拼成 $n \times n$ 正交矩阵 $\tilde{Q}$，同时将上三角阵 $R$ 右侧补 $n - m$ 列零成为 $m \times n$ 矩阵 $\tilde{R} = [R \;\; \mathbf{0}_{m \times (n-m)}]$（或将新增行置前、$\tilde{R} = [\mathbf{0}\;\; R]$），依然精确满足 $A = \tilde{R}\tilde{Q}$。

上述构造对任意满足 $m \le n$ 的实矩阵 $A$ 均可行，从而证明了 $A = RQ$ 分解的存在性。 $\blacksquare$
:::

::: variant [期末高频变式] 问题 #6 如果改一改怎么考？
1. **改考用置换矩阵 $J$ 由标准 QR 一步导出 $RQ$**：令反序置换矩阵 $J = \begin{pmatrix} & & 1 \\ & \reflectbox{$\ddots$} & \\ 1 & & \end{pmatrix}$（满足 $J^\top = J, J^2 = I$）。对 $A^\top J$ 做标准 QR 分解 $A^\top J = \hat{Q}\hat{R}$，两边转置再左乘 $J$ 即得 $A = (J\hat{R}^\top J)(J\hat{Q}^\top)$——其中 $J\hat{R}^\top J$ 恰好把下三角转成上三角！
2. **改考 $A = LQ$ 分解与欠定最小范数解**：对 $A \in \mathbb{R}^{m\times n}\;(m \le n)$ 行满秩，直接对行从上到下做 Gram–Schmidt 得 $A = LQ$（$L$ 下三角可逆，$QQ^\top=I_m$），则最小范数解 $x^* = A^\dagger b = Q^\top L^{-1} b$！
:::

## 3.3 把正交投影搬到函数空间：勒让德、切比雪夫与傅里叶级数 <Src p="L4 P26–35, P41–42" />

前半讲所有关于最小二乘和正交投影的证明，其实根本没有用到“矩阵”或“有限维”——它只依赖一件事：**带内积的向量空间** <Src p="L4 P26" />！

在连续函数空间 $C[a, b]$ 上，给定正权函数 $w(x) > 0$，把求和换成积分就得到**加权 $L^2$ 内积**<span class="en">Weighted $L^2$ Inner Product</span> <Src p="L4 P27" />：
$$\langle f, g \rangle_w := \int_a^b f(x) g(x) w(x)\,dx, \qquad \|f\|_{2,w} := \sqrt{\langle f, f \rangle_w}.$$

::: warn [核心辨析] 为什么 $L^2$ 逼近有正交投影，而 $L^\infty$ 一致逼近没有？ @L4 P26, P41
任何由内积诱导出的范数都必然满足**平行四边形恒等式**<span class="en">Parallelogram Law</span>：
$$\|x + y\|^2 + \|x - y\|^2 = 2\|x\|^2 + 2\|y\|^2.$$
但在 $\mathbb{R}^2$ 的 $\infty$-范数下，取 $x = (1, 1)$、$y = (1, -1)$，左边 $= 2^2 + 2^2 = 8$，右边 $= 2\cdot 1 + 2\cdot 1 = 4 \neq 8$！因此 $\|\cdot\|_\infty$ **不可能由任何内积诱导**——所以最佳一致逼近（$L^\infty$ 极小极大）只能靠等波纹定理，而最佳平方逼近（$L^2$）却可以把有限维正交投影原封不动搬过来！
:::

只要子空间 $V = \mathrm{span}\{\phi_1, \dots, \phi_n\}$ 的基函数关于 $\langle \cdot, \cdot \rangle_w$ 两两正交，则函数 $f$ 在 $V$ 中的**最佳加权平方逼近** $g = \sum_{k=1}^n c_k \phi_k$ 立刻由投影条件 $f - g \perp V$ 独立解耦给出 <Src p="L4 P29–30" />：
$$c_j = \frac{\langle f, \phi_j \rangle_w}{\langle \phi_j, \phi_j \rangle_w}.$$

课程给出三大黄金正交函数族，全都是这同一套正交投影原则的特例：
1. **勒让德多项式**<span class="en">Legendre Polynomials</span>（区间 $[-1, 1]$，权重 $w(x) \equiv 1$）：对 $\{1, x, x^2, x^3, \dots\}$ 直接做 Gram–Schmidt 即得（见下方 **H2 问题 #4**）！
2. **切比雪夫多项式**<span class="en">Chebyshev Polynomials</span>（区间 $[-1, 1]$，权重 $w(x) = \frac{1}{\sqrt{1-x^2}}$）<Src p="L4 P28" />：权重 $\frac{1}{\sqrt{1-x^2}}$ 其实是坐标换元 $x = \cos\theta$ 的雅可比因子（$\frac{dx}{\sqrt{1-x^2}} = -d\theta$），瞬间把切比雪夫内积变成余弦内积 $\int_0^\pi \cos(i\theta)\cos(j\theta)\,d\theta = 0\;(i \neq j)$！
3. **傅里叶三角正交族**（区间 $[-\pi, \pi]$，权重 $w(x) \equiv 1$）<Src p="L4 P31–32, P42" />：$\{1, \cos kx, \sin kx\}$ 两两正交，且 $\langle 1, 1 \rangle = 2\pi$，$\langle \cos kx, \cos kx \rangle = \langle \sin kx, \sin kx \rangle = \pi$。因此傅里叶级数系数
   $$a_0 = \frac{1}{\pi}\int_{-\pi}^\pi f(x)\,dx, \qquad a_k = \frac{1}{\pi}\int_{-\pi}^\pi f(x)\cos(kx)\,dx, \qquad b_k = \frac{1}{\pi}\int_{-\pi}^\pi f(x)\sin(kx)\,dx$$
   **本质就是 $f$ 向三角函数子空间做正交投影的坐标**！（把常数项写成 $a_0/2$ 恰好统一了分母 $\pi$。）

::: hw [Homework #2 · 问题 #4] 区间 $[-1, 1]$ 上多项式族的 Gram–Schmidt 正交化 {#hw2-q4}
**原题**：对任意函数 $f, g : [-1, 1] \to \mathbb{R}$，考虑内积
$$\langle f, g \rangle = \int_{-1}^1 f(x) g(x)\,dx.$$
请对多项式族 $\{1, x, x^2, x^3\}$ 在内积 $\langle \cdot, \cdot \rangle$ 下做 Gram–Schmidt 正交化，并写出在该内积下，该多项式族张成的线性空间的一组正交基。

---

#### 直观破题
在对称区间 $[-1, 1]$ 上，**任何奇函数的积分都等于 $0$**！利用这一点能省掉一半算力：偶次多项式（$1, x^2$）和奇次多项式（$x, x^3$）天生互相垂直！所以 $x^2$ 只需要减去常数 $1$ 的分量，$x^3$ 只需要减去一次项 $x$ 的分量！算出来的四个多项式正是鼎鼎大名的前四阶（首一）勒让德多项式。

---

#### 满分严谨解答

记原始基为 $v_0(x) = 1,\; v_1(x) = x,\; v_2(x) = x^2,\; v_3(x) = x^3$。利用对称区间积分公式
$$\int_{-1}^1 x^k\,dx = \begin{cases} \dfrac{2}{k+1}, & k \text{ 为偶数}, \\[6pt] 0, & k \text{ 为奇数}, \end{cases}$$
按 Gram–Schmidt 递推公式 $\phi_k = v_k - \sum_{j=0}^{k-1} \frac{\langle v_k, \phi_j \rangle}{\langle \phi_j, \phi_j \rangle} \phi_j$ 逐步正交化：

1. **第 0 步（$k=0$）**：
   $$\phi_0(x) = v_0(x) = 1, \qquad \langle \phi_0, \phi_0 \rangle = \int_{-1}^1 1^2\,dx = 2.$$

2. **第 1 步（$k=1$）**：
   计算 $\langle x, 1 \rangle = \int_{-1}^1 x\,dx = 0$，因此
   $$\phi_1(x) = x - \frac{0}{2}\cdot 1 = x, \qquad \langle \phi_1, \phi_1 \rangle = \int_{-1}^1 x^2\,dx = \frac{2}{3}.$$

3. **第 2 步（$k=2$）**：
   计算内积：
   $$\langle x^2, \phi_0 \rangle = \int_{-1}^1 x^2\,dx = \frac{2}{3}, \qquad \langle x^2, \phi_1 \rangle = \int_{-1}^1 x^3\,dx = 0.$$
   因此
   $$\phi_2(x) = x^2 - \frac{2/3}{2}\cdot 1 - \frac{0}{2/3}\cdot x = x^2 - \frac{1}{3}.$$
   计算其范数平方以备下一步使用：
   $$\langle \phi_2, \phi_2 \rangle = \int_{-1}^1 \left(x^4 - \frac{2}{3}x^2 + \frac{1}{9}\right)dx = \frac{2}{5} - \frac{2}{3}\cdot\frac{2}{3} + \frac{2}{9} = \frac{2}{5} - \frac{2}{9} = \frac{8}{45}.$$

4. **第 3 步（$k=3$）**：
   利用奇偶性立刻得 $\langle x^3, \phi_0 \rangle = \int_{-1}^1 x^3\,dx = 0$，以及 $\langle x^3, \phi_2 \rangle = \int_{-1}^1 \left(x^5 - \frac{1}{3}x^3\right)dx = 0$。
   仅剩一项非零内积：
   $$\langle x^3, \phi_1 \rangle = \int_{-1}^1 x^4\,dx = \frac{2}{5}.$$
   因此
   $$\phi_3(x) = x^3 - \frac{2/5}{2/3}\cdot x = x^3 - \frac{3}{5}x,$$
   （其范数平方为 $\langle \phi_3, \phi_3 \rangle = \int_{-1}^1 (x^6 - \frac{6}{5}x^4 + \frac{9}{25}x^2)\,dx = \frac{2}{7} - \frac{12}{25} + \frac{6}{25} = \frac{2}{7} - \frac{6}{25} = \frac{8}{175}$。）

**最终答案**：
所张成线性空间 $\mathcal{P}_3$ 在内积 $\langle f, g \rangle = \int_{-1}^1 f(x)g(x)\,dx$ 下的一组**正交基**为：
$$\left\{1, \quad x, \quad x^2 - \frac{1}{3}, \quad x^3 - \frac{3}{5}x\right\}.$$
（若进一步单位化，则对应**标准正交基**为 $\left\{\frac{1}{\sqrt{2}},\; \sqrt{\frac{3}{2}}\,x,\; \sqrt{\frac{45}{8}}\left(x^2 - \frac{1}{3}\right),\; \sqrt{\frac{175}{8}}\left(x^3 - \frac{3}{5}x\right)\right\}$；按标准勒让德多项式归一化 $P_k(1) = 1$ 则为 $\left\{1,\; x,\; \frac{1}{2}(3x^2 - 1),\; \frac{1}{2}(5x^3 - 3x)\right\}$。） $\blacksquare$
:::

::: variant [期末高频变式] 问题 #4 如果改一改怎么考？
1. **改换区间或加权函数**：例如区间 $[0, 1]$ 上 $w(x) = 1$（不再有奇偶对称性，需老实算 $\int_0^1 x^k dx = \frac{1}{k+1}$），或区间 $[0, +\infty)$ 上 $w(x) = e^{-x}$（导出 Laguerre 多项式，利用 $\int_0^\infty x^k e^{-x} dx = k!$）。
2. **追问最佳平方逼近**：紧接着问“用次数不超过 2 的多项式在 $L^2[-1,1]$ 意义下最佳逼近 $f(x) = x^3$”，直接利用上面正交化结果一行写出答案：$p_2^*(x) = x^3 - \phi_3(x) = \frac{3}{5}x$！
:::

::: tldr
最小二乘的本质是向列空间正交投影；Gram–Schmidt 与 Householder 通过正交分解 $A=QR$ 避开了 $A^\top A$ 的条件数平方陷阱；把同一套内积投影搬到函数空间，就统一了勒让德、切比雪夫与傅里叶逼近。
:::

---

<div class="part-label">PART 3 · 离散傅里叶变换（DFT）与快速傅里叶变换（FFT）</div>

## 3.4 同一组单位根，解锁两种超能力：离散正交与分治折半 <Src p="L5 P3–30" />

当第 4 讲从连续三角逼近跨到**等距采样三角插值**（$M = 2m+1$ 个等距节点 $x_j = \frac{2\pi j}{M}$）时，留下了一个 $M \times M$ 的结构化线性系统 <Src p="L4 P33–34" /> <Src p="L5 P3" />。另一方面，两个 $n-1$ 次多项式相乘，在**系数表示**下做卷积需要 $O(n^2)$，而在**取值表示**下只需逐点相乘 $O(N)$ <Src p="L5 P4–6" />！

<Fig src="/img/m3/l05-p06-poly-flow.jpg" cap="多项式乘法的换表示蓝图：只要把“系数 ↔ 取值”的双向变换都做到 O(N log N)，整条流水线就能从 O(n²) 提速到 O(n log n)" p="L5 P6" size="lg" />

瓶颈只有一个：**能否挑出一组神奇的采样节点，让“系数 $\leftrightarrow$ 取值”既容易求逆，又算得飞快？** 答案就是复平面单位圆上的 **$N$ 次单位根**<span class="en">Roots of Unity</span> $\omega_N := e^{2\pi i / N}$ <Src p="L5 P7–9" />！

<FigGrid>
  <Fig src="/img/m3/l05-p08-roots-unity.jpg" cap="复平面单位圆上的 8 次单位根等距分布：z 与 −z 成对出现，平方后合并减半" p="L5 P8" />
  <Fig src="/img/m3/l05-p22-butterfly.jpg" cap="单次 FFT 蝶形操作：用一次乘法与两次加减同时算出对称点对 p(z) 与 p(−z)" p="L5 P22" />
</FigGrid>

::: def DFT 矩阵、离散正交性与逆 DFT @L5 P10–18
对向量 $a = (a_0, \dots, a_{N-1})^\top$，对应多项式 $p(z) = \sum_{j=0}^{N-1} a_j z^j$。**离散傅里叶变换**<span class="en">Discrete Fourier Transform, DFT</span>就是在 $N$ 次单位根上求值：
$$\hat{a}_k := p(\omega_N^k) = \sum_{j=0}^{N-1} a_j \omega_N^{kj}, \qquad k = 0, \dots, N-1.$$
写成矩阵即 $\hat{a} = F_N a$，其中 $(F_N)_{kj} = \omega_N^{kj}$。

1. **单位根几何级数抵消引理**<Src p="L5 P14" />：对任意整数 $r$，
   $$\sum_{k=0}^{N-1} \omega_N^{kr} = \begin{cases} N, & N \mid r, \\ 0, & N \nmid r. \end{cases}$$
   *(证明：$N \nmid r$ 时 $\omega_N^r \neq 1$，由等比求和 $\frac{1 - (\omega_N^r)^N}{1 - \omega_N^r} = \frac{1 - 1}{1 - \omega_N^r} = 0$。)*
2. **傅里叶矩阵的酉正交性**<Src p="L5 P13, P15" />：在复数内积 $\langle u, v \rangle = u^* v$（$A^* := \overline{A}^\top$ 为共轭转置）下，$(F_N^* F_N)_{ij} = \sum_{k=0}^{N-1} \overline{\omega_N^{ki}} \omega_N^{kj} = \sum_{k=0}^{N-1} \omega_N^{k(j-i)} = N \delta_{ij}$，即
   $$F_N^* F_N = N I_N \implies \frac{1}{\sqrt{N}} F_N \text{ 是酉矩阵 (Unitary Matrix)}.$$
3. **逆 DFT 公式**<Src p="L5 P16" />：正交性立刻给出显式逆矩阵 $F_N^{-1} = \frac{1}{N} F_N^*$，即
   $$a_\ell = \frac{1}{N} \sum_{k=0}^{N-1} \hat{a}_k \omega_N^{-k\ell}, \qquad \ell = 0, \dots, N-1.$$
   正、逆变换结构几乎一模一样：**只需把 $\omega_N$ 换成 $\omega_N^{-1}$，最后整体除以 $N$**！
:::

::: qa 这如何同时解释了第 4 讲的“等距实三角插值唯一可解”与“离散三角最小二乘解耦”？ @L5 P17–18, P42–45
对奇数 $M = 2m+1$ 个等距节点 $x_j = \frac{2\pi j}{M}$，由 Euler 公式，实三角基 $\{1, \cos kx, \sin kx\}$ 与复指数基 $\{e^{ikx}\}_{k=-m}^m$ 之间只是可逆线性换基，而 $e^{ikx_j} = \omega_M^{jk}$ 正是 $F_M$ 的列重排！因此实三角采样矩阵必可逆、列向量两两离散正交；做低频截断拟合（$r < m$）时，实三角最小二乘系数彻底解耦，其实就是截断保留 DFT 的低频分量！
:::

### 3.4.1 FFT 分治算法、蝶形合并与卷积定理 <Src p="L5 P19–29, P46–47" />

离散正交性解决了“怎么求逆”，但直接乘矩阵 $F_N a$ 仍需 $O(N^2)$。**快速傅里叶变换**<span class="en">Fast Fourier Transform, FFT</span>（以 $N = 2^s$ 为例）利用了单位根的第二条魔力——**成对折半性质**：
$$(\omega_N^k)^2 = \omega_{N/2}^k, \qquad -\omega_N^k = \omega_N^{k + N/2}.$$
把多项式 $p(z)$ 拆成偶数次和奇数次两半 <Src p="L5 P20–24" />：
$$p(z) = E(z^2) + z\,O(z^2), \qquad E(w) = a_0 + a_2 w + \dots,\quad O(w) = a_1 + a_3 w + \dots$$
当 $z$ 遍历全部 $N$ 次单位根时，$z^2$ 只遍历一半规模的 $N/2$ 次单位根！递归算出 $E_k = E(\omega_{N/2}^k)$ 和 $O_k = O(\omega_{N/2}^k)$（$k = 0, \dots, N/2 - 1$）后，一次**蝶形操作**<span class="en">Butterfly Operation</span>同时吐出一对输出：
$$\hat{a}_k = E_k + \omega_N^k O_k, \qquad \hat{a}_{k + N/2} = E_k - \omega_N^k O_k.$$
递推时间复杂度满足 $T(N) = 2T(N/2) + cN \implies T(N) = O(N \log N)$ <Src p="L5 P25" />！同样这套递归只需把 $\omega_N$ 换成 $\omega_N^{-1}$ 再除以 $N$，就得到 $O(N \log N)$ 的**逆 FFT** <Src p="L5 P26" />。

<FigGrid>
  <Fig src="/img/m3/l05-p23-fft8-tree.jpg" cap="8 点 FFT 分治架构：奇偶拆成两个 4 点 FFT，再用四个独立蝶形在线性时间内拼回 8 个频率值" p="L5 P23" />
  <Fig src="/img/m3/l05-p28-conv-pointwise.jpg" cap="卷积定理与补零规则：DFT 严格对应循环卷积，补零到 N ≥ n_a + n_b − 1 消除回绕即得线性卷积" p="L5 P28" />
</FigGrid>

在下面的交互实验室里，既可以在复平面上拖动体验 $z$ 与 $-z$ 平方合一的几何对称性，又可以一步步验算 **Homework #3 问题 #3** 的模 5 有限域 FFT！

<M3FftRootsButterflyLab />

::: hw [Homework #3 · 问题 #3] 模 5 有限域上的快速傅里叶变换与多项式乘法 {#hw3-q3}
**原题**：在这个题目中，我们考虑快速傅里叶变换 (FFT)。
*回顾*：对于多项式 $p(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_n x^n$，快速傅里叶变换选取 $\omega \in \mathbb{C}$ 为 $n+1$ 次单位根，计算结束之后得到 $\forall 0 \le j \le n,\; p(\omega^j) = \sum_{i=0}^n a_i \omega^{ij}$；快速傅里叶变换的逆变换选取 $\omega^{-1}$，计算结束之后得到 $\forall 0 \le i \le n,\; a_i = \frac{1}{n+1} \sum_{j=0}^n p(\omega^j) \omega^{-ij}$，其中逆变换要成立需要满足 $\sum_{i=0}^n \omega^i = 0$。

快速傅里叶变换 (FFT) 在实现的时候需要处理复数，这会带来一些困难。为了处理这个困难，在这个问题中，我们将展示如何在模运算的意义下进行快速傅里叶变换。简单起见，我们只考虑 $\bmod 5$。
1. 首先，我们来验证一些简单的事实：
   - (a) 对于 $z \in \{1, 2, 3, 4\}$，计算 $z^4 \equiv ? \pmod 5$。
   - (b) 计算，对于 $\omega = 3$：
     $$\{\omega^0, \omega^1, \omega^2, \omega^3\} \equiv ? \pmod 5, \qquad \{\omega^0, \omega^2, \omega^4, \omega^6\} \equiv ? \pmod 5, \qquad \{\omega^0, \omega^4, \omega^8, \omega^{12}\} \equiv ? \pmod 5.$$
   - (c) 对于 $\omega = 3$，计算 $1 + \omega + \omega^2 + \omega^3 \equiv ? \pmod 5$。
2. 令 $\omega = 3$，用 FFT 求出多项式 $3x + 2x^2$ 在 $\{1, 3, 4, 2\}$ 的值 ($\bmod 5$)，写出递归算法运行的大致过程。
3. 某个多项式在 $\{1, 3, 4, 2\}$ 上求出的值分别是 $\{0, 0, 1, 4\} \pmod 5$，请通过 FFT 的逆变换求出这个多项式，写出递归算法运行的大致过程。
   *(提示：FFT 的逆和 FFT 过程几乎一样，但是需要使用 $\omega^{-1} \equiv 2 \pmod 5$，而不是 $\omega = 3$。并且我们需要在执行完算法之后乘上 $4^{-1} \pmod 5$ 进行归一化。)*
4. 利用 ($\bmod 5$) 意义下的 FFT 来计算 $3x + 2x^2$ 和 $3 - x$ 的乘积 ($\bmod 5$)。

---

#### 直观破题
这道题就是现代密码学与大整数乘法的核心算法——**数论变换**<span class="en">Number Theoretic Transform, NTT</span>的迷你原型！FFT 真正依赖的从来不是“复数”，而是**单位根的两条代数性质**：① $\omega^N = 1$ 且幂次遍取 $N$ 个不同值（$\omega^2 \equiv -1$ 保证折半）；② $\sum_{k=0}^{N-1} \omega^k = 0$（保证正交可逆）。在 $\mathbb{Z}_5$ 中，$\omega = 3$ 恰好完美复刻了复数 $i$ 的全部代数行为：$3^2 = 9 \equiv 4 \equiv -1 \pmod 5$，$3^4 \equiv 1$，而且全程纯整数算术、**零浮点舍入误差**！
更妙的是第 (4) 问：算完两个多项式的点值并逐点相乘后，你会惊喜地发现乘积点值恰好就是第 (3) 问的输入 $\{0, 0, 1, 4\}$！

---

#### 满分严谨解答

**第 1 问解答（验证 $\mathbb{Z}_5$ 上的 4 次本原单位根性质）：**
- **(a)** 逐一计算（也可直接由费马小定理 $z^{5-1} \equiv 1 \pmod 5$ 得）：
  $$1^4 = 1 \equiv 1, \quad 2^4 = 16 \equiv 1, \quad 3^4 = 81 \equiv 1, \quad 4^4 = 256 \equiv 1 \pmod 5.$$
  故对所有 $z \in \{1, 2, 3, 4\}$，均有 $z^4 \equiv 1 \pmod 5$。
- **(b)** 对 $\omega = 3$，注意到 $\omega^2 = 9 \equiv 4 \equiv -1 \pmod 5$，$\omega^3 \equiv 4 \times 3 = 12 \equiv 2 \pmod 5$，$\omega^4 \equiv 1 \pmod 5$：
  - $\{\omega^0, \omega^1, \omega^2, \omega^3\} \equiv \{1, 3, 4, 2\} \pmod 5$；
  - $\{\omega^0, \omega^2, \omega^4, \omega^6\} \equiv \{1, 4, 1, 4\} \pmod 5$；
  - $\{\omega^0, \omega^4, \omega^8, \omega^{12}\} \equiv \{1, 1, 1, 1\} \pmod 5$。
- **(c)** 求和：
  $$1 + \omega + \omega^2 + \omega^3 \equiv 1 + 3 + 4 + 2 = 10 \equiv 0 \pmod 5.$$

---

**第 2 问解答（用 $\bmod 5$ FFT 求 $p(x) = 3x + 2x^2$ 在 $\{1, 3, 4, 2\}$ 的值）：**
将多项式补齐为 4 项系数向量 $a = (a_0, a_1, a_2, a_3) = (0, 3, 2, 0)$，节点序列对应 $(\omega^0, \omega^1, \omega^2, \omega^3) \equiv (1, 3, 4, 2) \pmod 5$。调用递归过程 $\mathrm{FFT}(a, \omega=3)$：

1. **偶奇拆分**（$N = 4 \to$ 两个 $N = 2$ 子问题，传入 $\omega^2 \equiv 4 \equiv -1 \pmod 5$）：
   - 偶下标子序列 $a^{(e)} = (a_0, a_2) = (0, 2)$，对应 $E(w) = 0 + 2w$；
   - 奇下标子序列 $a^{(o)} = (a_1, a_3) = (3, 0)$，对应 $O(w) = 3 + 0w$。
2. **2 点子问题递归**（在 $\{1, 4\}$ 即 $\{1, -1\}$ 上求值，底层长度 1 直接返回自身）：
   - $\mathrm{FFT}((0, 2), 4)$：
     - $E_0 = 0 + 1 \cdot 2 \equiv 2 \pmod 5$；
     - $E_1 = 0 + 4 \cdot 2 = 8 \equiv 3 \pmod 5$。
     得 $E = (2, 3)$。
   - $\mathrm{FFT}((3, 0), 4)$：
     - $O_0 = 3 + 1 \cdot 0 \equiv 3 \pmod 5$；
     - $O_1 = 3 + 4 \cdot 0 \equiv 3 \pmod 5$。
     得 $O = (3, 3)$。
3. **4 点蝶形合并**（公式 $\hat{a}_k = E_k + \omega^k O_k$，$\hat{a}_{k+2} = E_k - \omega^k O_k \pmod 5$）：
   - $k = 0$（$\omega^0 = 1$）：
     $$\hat{a}_0 = p(1) \equiv E_0 + 1 \cdot O_0 = 2 + 3 = 5 \equiv 0 \pmod 5,$$
     $$\hat{a}_2 = p(4) \equiv E_0 - 1 \cdot O_0 = 2 - 3 = -1 \equiv 4 \pmod 5.$$
   - $k = 1$（$\omega^1 = 3$）：
     $$\hat{a}_1 = p(3) \equiv E_1 + 3 \cdot O_1 = 3 + 9 = 12 \equiv 2 \pmod 5,$$
     $$\hat{a}_3 = p(2) \equiv E_1 - 3 \cdot O_1 = 3 - 9 = -6 \equiv 4 \pmod 5.$$

故 $3x + 2x^2$ 在 $\{1, 3, 4, 2\}$ 上的取值依次为 **$\{0, 2, 4, 4\} \pmod 5$**。

---

**第 3 问解答（用 $\bmod 5$ 逆 FFT 从点值 $\{0, 0, 1, 4\}$ 还原多项式）：**
输入点值向量 $y = (y_0, y_1, y_2, y_3) = (0, 0, 1, 4)$。因为 $3 \times 2 = 6 \equiv 1 \pmod 5$，逆单位根为 $\omega^{-1} \equiv 2 \pmod 5$，且 $(\omega^{-1})^2 = 4 \equiv -1 \pmod 5$；又 $4 \times 4 = 16 \equiv 1 \pmod 5$，归一化因子为 $4^{-1} \equiv 4 \pmod 5$。

调用 $\mathrm{FFT}(y, \omega^{-1} = 2)$：
1. **偶奇拆分**：
   - 偶部 $y^{(e)} = (y_0, y_2) = (0, 1)$；
   - 奇部 $y^{(o)} = (y_1, y_3) = (0, 4)$。
2. **2 点子问题递归**（传入 $(\omega^{-1})^2 = 4 \equiv -1 \pmod 5$）：
   - $E = \mathrm{FFT}((0, 1), 4) = (0 + 1,\; 0 + 4\cdot 1) = (1, 4) \pmod 5$；
   - $O = \mathrm{FFT}((0, 4), 4) = (0 + 4,\; 0 + 4\cdot 4) = (4, 16) \equiv (4, 1) \pmod 5$。
3. **4 点蝶形合并**（使用 $\omega^{-1} = 2$）：
   - $k = 0$（$2^0 = 1$）：
     $$u_0 \equiv E_0 + 1 \cdot O_0 = 1 + 4 \equiv 0 \pmod 5, \qquad u_2 \equiv E_0 - 1 \cdot O_0 = 1 - 4 \equiv 2 \pmod 5.$$
   - $k = 1$（$2^1 = 2$）：
     $$u_1 \equiv E_1 + 2 \cdot O_1 = 4 + 2 \equiv 1 \pmod 5, \qquad u_3 \equiv E_1 - 2 \cdot O_1 = 4 - 2 \equiv 2 \pmod 5.$$
   得未归一化向量 $u = (0, 1, 2, 2)$。
4. **乘以 $4^{-1} \equiv 4 \pmod 5$ 归一化**：
   $$(a_0, a_1, a_2, a_3) \equiv 4 \cdot (0, 1, 2, 2) = (0, 4, 8, 8) \equiv (0, 4, 3, 3) \pmod 5.$$

故所求多项式为：
$$f(x) = 4x + 3x^2 + 3x^3 \pmod 5.$$
*(验算：$f(1)=10\equiv 0$，$f(3)=12+27+81=120\equiv 0$，$f(4)=16+48+192=256\equiv 1$，$f(2)=8+12+24=44\equiv 4 \pmod 5$，全部吻合！)*

---

**第 4 问解答（利用 $\bmod 5$ FFT 计算 $(3x + 2x^2)(3 - x) \pmod 5$）：**
设 $p(x) = 3x + 2x^2$（2 次），$q(x) = 3 - x \equiv 3 + 4x \pmod 5$（1 次）。乘积 $r(x) = p(x)q(x)$ 的次数为 $2 + 1 = 3 < 4$，故 $N = 4$ 个单位根节点足以唯一确定 $r(x)$ 且无循环回绕！

1. **正变换求 $p$ 与 $q$ 的点值**：
   - 由第 2 问，已有 $\mathrm{FFT}(p) = (0, 2, 4, 4) \pmod 5$。
   - 对 $q$ 的系数向量 $b = (3, 4, 0, 0)$ 执行 $\mathrm{FFT}(b, 3)$：
     - 偶部 $b^{(e)} = (3, 0) \implies E_q = (3, 3)$；奇部 $b^{(o)} = (4, 0) \implies O_q = (4, 4)$；
     - 蝶形合并：
       - $q(1) \equiv 3 + 1\cdot 4 \equiv 2$，$q(4) \equiv 3 - 1\cdot 4 \equiv 4$；
       - $q(3) \equiv 3 + 3\cdot 4 = 15 \equiv 0$，$q(2) \equiv 3 - 3\cdot 4 = -9 \equiv 1$。
     得 $\mathrm{FFT}(q) = (2, 0, 4, 1) \pmod 5$。
2. **逐点相乘 ($\bmod 5$)**：
   $$\mathrm{FFT}(r) = \bigl(0\cdot 2,\; 2\cdot 0,\; 4\cdot 4,\; 4\cdot 1\bigr) = (0, 0, 16, 4) \equiv (0, 0, 1, 4) \pmod 5.$$
3. **逆变换还原系数**：
   该点值序列恰好与第 3 问完全一致！直接由第 3 问的逆 FFT 结果得乘积系数为 $(0, 4, 3, 3)$，因此：
   $$(3x + 2x^2)(3 - x) \equiv 4x + 3x^2 + 3x^3 \pmod 5. \quad \blacksquare$$
   *(校验：直接展开 $(3x+2x^2)(3-x) = 9x + 3x^2 - 2x^3 \equiv 4x + 3x^2 + 3x^3 \pmod 5$。)*
:::

::: variant [期末高频变式] 问题 #3 如果改一改怎么考？
1. **改换模数 $p = 17$ 做 4 点或 8 点 NTT**：找 $\bmod 17$ 的 4 次单位根（如 $\omega = 4$，因 $4^2 = 16 \equiv -1$，$4^4 \equiv 1$）或 8 次单位根（$\omega = 2$，因 $2^4 = 16 \equiv -1$，$2^8 \equiv 1$），步骤与本题 100% 相同！
2. **忘记补零触发循环卷积陷阱**：如果问两个 2 次多项式相乘还硬用 $N=4$ 点 FFT，乘积次数为 $4$，那么 $x^4$ 项会因为 $\omega^4 = 1$ **回绕叠加到常数项 $x^0$ 上**（算出 $r(x) \bmod (x^4 - 1)$）！必须满足 $N \ge \deg p + \deg q + 1$。
:::

---

<div class="part-label">PART 4 · 一般线性系统的直接法：高斯消元与 LU 分解</div>

## 3.5 把消元的“动作历史”存进下三角矩阵 $L$ <Src p="L5 P31–39" /> <Src p="L6 P3–8" />

傅里叶矩阵之所以能 $O(N\log N)$ 求解，靠的是离散正交与递归对称；但面对没有特殊结构的**一般方阵线性系统** $Ax = b$（$A \in \mathbb{R}^{n\times n}$），最通用的直接解法就是**高斯消元法**<span class="en">Gaussian Elimination</span>与 **$LU$ 分解** <Src p="L5 P31–39" /> <Src p="L6 P3–8" />。

高斯消元的本质，是用一连串**可逆初等行变换**（左乘初等矩阵 $E$，从而不改变解向量 $x$：$Ax = b \iff EAx = Eb$）把 $A$ 逐步化为上三角矩阵 $U$ <Src p="L5 P33–36" /> <Src p="L6 P4–6" />：
1. **交换两行**：左乘**置换矩阵**<span class="en">Permutation Matrix</span> $P_\sigma$（标准基行向量按置换 $\sigma$ 重排；交换列则对应右乘）；
2. **数乘某行**：左乘可逆对角矩阵 $D = \mathrm{diag}(c_1, \dots, c_n)$；
3. **行倍加消元（第 $j$ 行减去第 $i$ 行的 $c$ 倍）**：左乘**初等消元矩阵** $E = I - c\,e_j e_i^\top$，其逆矩阵极其简单，只需把减号改加号：
   $$(I + c\,e_j e_i^\top)(I - c\,e_j e_i^\top) = I \qquad (i \neq j).$$

::: def LU 分解、选主元（Pivoting）与复杂度复用 @L5 P37–39 @L6 P7–8
- **无换行消元 $\implies A = LU$**：若消元全过程由下三角初等矩阵 $E_1, \dots, E_k$ 把 $A$ 化为上三角 $U = E_k \cdots E_1 A$，则令 $L := (E_k \cdots E_1)^{-1}$。因为各步按列从左到右消元，**所有消元乘子 $\ell_{ji}$ 竟然原封不动地记录在单位下三角矩阵 $L$ 的 $(j, i)$ 位置上**（无交叉污染！），即 $A = LU$！
- **选主元**<span class="en">Pivoting</span>：遇到零主元（如 $A = \begin{pmatrix}0 & 1 \\ 1 & 1\end{pmatrix}$）或极小主元导致大乘子放大舍入误差时，必须交换行（**部分选主元** $PA = LU$，最常用）或同时交换行列（**完全选主元** $PAQ = LU$）。若某列下方再无非零候选主元，则方阵 $A$ 必为**奇异矩阵**<span class="en">Singular Matrix</span>。
- **为什么说“解 $Ax=b$ 与显式求 $A^{-1}$ 是两回事”？**<Src p="L5 P37, P39" />
  1. 分解 $PA = LU$ 耗费 $\sum_{r=1}^{n-1} O(r^2) = O(n^3)$（精确约 $\frac{2}{3}n^3$ 次浮点运算，工程上由 BLAS / LAPACK 分块优化实现）；
  2. 一旦算出 $PA = LU$，之后每来一个新的右端项 $b$，只需解两个三角系统——**前代** $Ly = Pb$ 与**回代** $Ux = y$，耗时仅 **$O(n^2)$**，既快又比显式求逆 $A^{-1}$ 稳定得多！
:::

---

<div class="part-label">PART 5 · 矩阵算子范数与条件数：谁在放大误差？</div>

## 3.6 从“把矩阵看成向量”到“把矩阵看成线性映射” <Src p="L6 P9–13" />

现在算法能算出一个解了，但一个更致命的问题来了：**如果右端观测数据 $b$ 带有一点点微小测量误差 $e$（变成 $b + e$），解 $x = A^{-1}b$ 会被放大偏离多远？** <Src p="L6 P10" />

要刻画矩阵对向量的放大能力，单纯把矩阵拍扁成向量算 **Frobenius 范数** $\|A\|_F := \sqrt{\sum_{i,j} a_{ij}^2}$ 还不够，因为它忽略了矩阵作为**线性映射** $A : \mathbb{R}^n \to \mathbb{R}^m$ 的方向结构 <Src p="L6 P9" />。真正的主角是由向量范数诱导出的**矩阵算子范数**<span class="en">Operator Norm</span>！

::: def 矩阵算子范数、三种常用算子范数与条件数 @L6 P9–13
给定向量范数 $\|\cdot\|$，诱导出的**矩阵算子范数**定义为单位球面上的最大拉伸倍率：
$$\|A\| := \max_{x \neq 0} \frac{\|Ax\|}{\|x\|} = \max_{\|x\|=1} \|Ax\| \qquad \bigl(\text{立刻有相容不等式 } \|Ax\| \le \|A\|\,\|x\|\bigr).$$

三大必考算子范数闭式公式 <Src p="L6 P12–13" />：
1. **1-范数（最大列绝对值和）**：$\|A\|_1 = \max_{1 \le j \le n} \sum_{i=1}^m |a_{ij}|$（按列展开 $Ax = \sum_j x_j A_j$，三角不等式即证，取最大列对应 $e_{j^*}$ 取等）。
2. **$\infty$-范数（最大行绝对值和）**：$\|A\|_\infty = \max_{1 \le i \le m} \sum_{j=1}^n |a_{ij}|$（取最大行对应符号向量 $x_j = \mathrm{sgn}(a_{i^* j})$ 取等）。
3. **2-范数（谱范数）**：$\|A\|_2 = \max_{\|x\|_2 = 1} \sqrt{x^\top A^\top A x} = \sqrt{\lambda_{\max}(A^\top A)} = \sigma_{\max}(A)$（由 Courant–Fischer 定理即得）。

**线性系统条件数**<span class="en">Condition Number</span> <Src p="L6 P10–11" />：衡量 $b$ 的相对误差传到 $x$ 的**最坏相对放大倍数**：
$$\mathrm{cond}(A) = \kappa(A) := \max_{e, b \neq 0} \frac{\|A^{-1}e\| / \|A^{-1}b\|}{\|e\| / \|b\|} = \left(\max_{e \neq 0} \frac{\|A^{-1}e\|}{\|e\|}\right) \left(\max_{x \neq 0} \frac{\|Ax\|}{\|x\|}\right) = \|A\|\,\|A^{-1}\|.$$
- **两条硬性质**：① **恒 $\ge 1$**（因 $1 = \|I\| = \|AA^{-1}\| \le \|A\|\,\|A^{-1}\|$）；② **尺度不变性**（对任意非零标量 $c$，$\mathrm{cond}(cA) = \|cA\|\,\|(cA)^{-1}\| = |c|\|A\| \cdot |c|^{-1}\|A^{-1}\| = \mathrm{cond}(A)$！）。
:::

先玩一下下面的交互实验室，直观感受：
1. 为什么把矩阵整体乘 $\varepsilon$ 让 $\det(A) \to 0$，圆还是圆、条件数纹丝不动等于 $1$；
2. 为什么行列式恒为 $1$ 的拉伸/剪切矩阵，却能把单位圆压成细针、条件数直冲天际！

<M3CondIterLab />

::: hw [Homework #4 · 问题 #5] Frobenius 范数与算子 2-范数的核心不等式链 {#hw4-q5}
**原题**：给定矩阵 $A \in \mathbb{R}^{m \times n}$。我们通常使用不同的矩阵范数来衡量矩阵的尺度。
1. 请证明弗罗贝尼乌斯范数 (Frobenius norm) 和算子 2-范数之间满足如下不等式关系：
   $$\|A\|_2 \le \|A\|_F \le \sqrt{\mathrm{rank}(A)}\,\|A\|_2.$$
2. 设 $A$ 为可逆方阵 ($m = n$)。证明由 2-范数诱导的矩阵条件数满足 $\mathrm{cond}_2(A) = \|A\|_2\|A^{-1}\|_2 \ge 1$。
3. 请证明对于任意矩阵 $A \in \mathbb{R}^{m \times n}$ 和 $B \in \mathbb{R}^{n \times p}$，下面的不等式成立：
   $$\|AB\|_F \le \|A\|_F \|B\|_F.$$
   *(HINT：可能需要用到 Cauchy-Schwarz 不等式)*
4. 请证明对于任意矩阵 $A \in \mathbb{R}^{m \times n}$ 和 $B \in \mathbb{R}^{n \times p}$，下面的不等式成立：
   $$\|AB\|_F \le \|A\|_2 \|B\|_F.$$
   *(HINT：可以考虑将矩阵 $B$ 按列分块 $B = [b_1, b_2, \dots, b_p]$，并利用算子 2-范数的定义 $\|Ax\|_2 \le \|A\|_2 \|x\|_2$。)*

---

#### 直观破题
- **第 (1) 问**：记住一条极其好用的恒等式——$\|A\|_F^2 = \mathrm{tr}(A^\top A) = \sum_{i=1}^r \sigma_i^2$（全部非零奇异值的平方和，或对称半正定矩阵 $A^\top A$ 的全部非零特征值之和！），而 $\|A\|_2^2 = \lambda_{\max}(A^\top A) = \sigma_1^2$ 只是其中**最大那一项**！总共只有 $r = \mathrm{rank}(A)$ 个非零项，于是 $\sigma_1^2 \le \sum_{i=1}^r \sigma_i^2 \le r\,\sigma_1^2$——开方瞬间得证！（甚至不用 SVD，只用 $A^\top A$ 的实对称谱分解即可完全严谨证明！）
- **第 (2) 问**：利用算子范数的次乘性 $\|XY\|_2 \le \|X\|_2 \|Y\|_2$，把 $I = AA^{-1}$ 放进去，$1 = \|I\|_2 \le \|A\|_2\|A^{-1}\|_2$！
- **第 (3) 问**：展开 $(AB)_{ij} = \sum_k a_{ik} b_{kj}$，逐项套 Cauchy–Schwarz，求和立刻因式分解成 $\|A\|_F^2 \|B\|_F^2$！
- **第 (4) 问**：比第 (3) 问**更紧**（因为 $\|A\|_2 \le \|A\|_F$）！把 $AB$ 按列写成 $[Ab_1, \dots, Ab_p]$，Frobenius 范数平方就是各列 2-范数平方之和，对每一列用 $\|Ab_j\|_2 \le \|A\|_2 \|b_j\|_2$ 即可！

---

#### 满分严谨解答

**第 1 问证明（$\|A\|_2 \le \|A\|_F \le \sqrt{\mathrm{rank}(A)}\,\|A\|_2$）：**
考虑实对称半正定矩阵 $M := A^\top A \in \mathbb{R}^{n \times n}$。记 $r := \mathrm{rank}(A) = \mathrm{rank}(A^\top A)$。
由实对称矩阵的谱定理，$M$ 的全部特征值非负，记为 $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_r > 0 = \lambda_{r+1} = \dots = \lambda_n$（若 $A = 0$ 则 $r = 0$，不等式两端均为 $0$，平凡成立；下设 $r \ge 1$）。

一方面，由算子 2-范数的谱刻画（`L6 P13`）：
$$\|A\|_2^2 = \max_{\|x\|_2 = 1} x^\top A^\top A x = \lambda_{\max}(A^\top A) = \lambda_1.$$
另一方面，Frobenius 范数的平方等于矩阵 $A^\top A$ 的迹（对角元素之和），也等于其特征值之和：
$$\|A\|_F^2 = \sum_{i=1}^m \sum_{j=1}^n a_{ij}^2 = \sum_{j=1}^n (A^\top A)_{jj} = \mathrm{tr}(A^\top A) = \sum_{k=1}^n \lambda_k = \sum_{k=1}^r \lambda_k.$$
由于 $0 < \lambda_k \le \lambda_1$ 对所有 $1 \le k \le r$ 成立，立刻有：
$$\lambda_1 \le \sum_{k=1}^r \lambda_k \le \sum_{k=1}^r \lambda_1 = r\,\lambda_1,$$
即
$$\|A\|_2^2 \le \|A\|_F^2 \le \mathrm{rank}(A)\,\|A\|_2^2.$$
三边同取算术平方根，即得：
$$\|A\|_2 \le \|A\|_F \le \sqrt{\mathrm{rank}(A)}\,\|A\|_2. \quad \blacksquare$$

---

**第 2 问证明（$\mathrm{cond}_2(A) \ge 1$）：**
对任意非零向量 $x \in \mathbb{R}^n$，利用算子 2-范数的相容性（$\|Mv\|_2 \le \|M\|_2 \|v\|_2$）：
$$\|x\|_2 = \|I x\|_2 = \|A (A^{-1} x)\|_2 \le \|A\|_2 \|A^{-1} x\|_2 \le \|A\|_2 \|A^{-1}\|_2 \|x\|_2.$$
因为 $x \neq 0$，故 $\|x\|_2 > 0$，两边同除以 $\|x\|_2$ 即得：
$$1 \le \|A\|_2 \|A^{-1}\|_2 = \mathrm{cond}_2(A). \quad \blacksquare$$

---

**第 3 问证明（$\|AB\|_F \le \|A\|_F \|B\|_F$）：**
由矩阵乘法定义，$(AB)_{ij} = \sum_{k=1}^n a_{ik} b_{kj}$。对每一项 $(i, j)$ 应用 Cauchy–Schwarz 不等式：
$$\bigl|(AB)_{ij}\bigr|^2 = \left(\sum_{k=1}^n a_{ik} b_{kj}\right)^2 \le \left(\sum_{k=1}^n a_{ik}^2\right)\left(\sum_{\ell=1}^n b_{\ell j}^2\right).$$
对所有 $1 \le i \le m$ 与 $1 \le j \le p$ 求和，并将双重求和因式分解：
$$\|AB\|_F^2 = \sum_{i=1}^m \sum_{j=1}^p \bigl|(AB)_{ij}\bigr|^2 \le \sum_{i=1}^m \sum_{j=1}^p \left(\sum_{k=1}^n a_{ik}^2\right)\left(\sum_{\ell=1}^n b_{\ell j}^2\right) = \left(\sum_{i=1}^m \sum_{k=1}^n a_{ik}^2\right)\left(\sum_{\ell=1}^n \sum_{j=1}^p b_{\ell j}^2\right) = \|A\|_F^2 \|B\|_F^2.$$
两边开平方即得 $\|AB\|_F \le \|A\|_F \|B\|_F$。 $\blacksquare$

---

**第 4 问证明（$\|AB\|_F \le \|A\|_2 \|B\|_F$）：**
将矩阵 $B \in \mathbb{R}^{n \times p}$ 按列分块为 $B = [b_1, b_2, \dots, b_p]$，则乘积 $AB = [Ab_1, Ab_2, \dots, Ab_p]$。
注意到任何矩阵的 Frobenius 范数平方都等于其各列向量 2-范数的平方和，再对每一列应用算子 2-范数定义 $\|Ab_j\|_2 \le \|A\|_2 \|b_j\|_2$：
$$\|AB\|_F^2 = \sum_{j=1}^p \|Ab_j\|_2^2 \le \sum_{j=1}^p \bigl(\|A\|_2 \|b_j\|_2\bigr)^2 = \|A\|_2^2 \sum_{j=1}^p \|b_j\|_2^2 = \|A\|_2^2 \|B\|_F^2.$$
两边开平方即得：
$$\|AB\|_F \le \|A\|_2 \|B\|_F. \quad \blacksquare$$
*(注：结合第 1 问 $\|A\|_2 \le \|A\|_F$，第 4 问实际上立即蕴含了第 3 问！同时对称地也有 $\|AB\|_F \le \|A\|_F \|B\|_2$，且当 $Q$ 为正交阵时 $\|QB\|_F = \|B\|_F$、$\|AQ\|_F = \|A\|_F$，即 Frobenius 范数具有正交不变性！)*
:::

::: variant [期末高频变式] 问题 #5 如果改一改怎么考？
1. **改考正交不变性证明**：证明对任意正交矩阵 $U \in \mathbb{R}^{m\times m}, V \in \mathbb{R}^{n\times n}$，均有 $\|UAV\|_2 = \|A\|_2$ 且 $\|UAV\|_F = \|A\|_F$（利用第 4 问与 $\|U\|_2 = \|U^{-1}\|_2 = 1$ 夹逼即可一行证毕！）。
2. **改考由任意诱导范数条件数下界**：证明对任意向量范数诱导的算子范数，都有 $\mathrm{cond}_p(A) \ge 1$，且 $\mathrm{cond}_2(Q) = 1$ 当且仅当 $Q$ 是正交矩阵的非零常数倍！
:::

::: hw [Homework #5 · 问题 #3] 行列式接近 0 是否意味着条件数一定很大？ {#hw5-q3}
**原题**：证明或证伪，若一个矩阵的行列式接近 $0$（但是不等于 $0$），则它的条件数一定非常大（即，矩阵接近于不可逆）。
*(HINT：可以从 $2 \times 2$ 的对角矩阵开始研究，它的行列式和条件数分别是什么？)*

---

#### 直观破题
**绝对是假命题（证伪）！** 这是数值线性代数最经典的认知误区：把**体积缩放率（行列式）**错当成了**各向异性畸变率（条件数）**！
- 行列式 $\det(A) = \pm \prod_{i=1}^n \sigma_i$ 度量的是线性变换把单位超立方体体积放大了多少倍——**它对整体尺度极度敏感**（把整个空间均匀缩小到 $10^{-10}$ 倍，行列式就变成 $10^{-10n}$，极其接近 $0$！）；
- 条件数 $\kappa(A) = \|A\|\,\|A^{-1}\|$（在 2-范数下是 $\sigma_{\max} / \sigma_{\min}$）度量的是**不同方向之间的拉伸比例失衡程度**——它满足**尺度不变性** $\kappa(cA) = \kappa(A)$！
因此，只要取 $A = \varepsilon I_2$（整体均匀缩小），行列式可以任意逼近 $0$，条件数却始终是完美的 $1$！

---

#### 满分严谨解答

**结论：该命题为假（证伪）。**

**构造反例**：
任取极小的正实数 $\varepsilon > 0$（例如 $\varepsilon = 10^{-6}$），考虑 $2 \times 2$ 对角矩阵（更一般地，对任意维数 $n \ge 1$ 取 $A = \varepsilon I_n$）：
$$A = \begin{pmatrix} \varepsilon & 0 \\ 0 & \varepsilon \end{pmatrix} = \varepsilon I_2.$$

1. **计算行列式**：
   $$\det(A) = \varepsilon^2 > 0.$$
   当 $\varepsilon \to 0^+$ 时，$\det(A) = \varepsilon^2$ 可以任意接近 $0$（例如 $\varepsilon = 10^{-6}$ 时 $\det(A) = 10^{-12} \neq 0$）。
2. **计算条件数**：
   $A$ 的逆矩阵为 $A^{-1} = \varepsilon^{-1} I_2$。对**任意**由向量范数诱导的矩阵算子范数 $\|\cdot\|$（包括 1-范数、2-范数、$\infty$-范数），因为 $\|I_2\| = 1$，由范数的齐次性有：
   $$\|A\| = \|\varepsilon I_2\| = \varepsilon \|I_2\| = \varepsilon, \qquad \|A^{-1}\| = \|\varepsilon^{-1} I_2\| = \varepsilon^{-1} \|I_2\| = \varepsilon^{-1}.$$
   因此条件数为：
   $$\mathrm{cond}(A) = \|A\|\,\|A^{-1}\| = \varepsilon \cdot \varepsilon^{-1} = 1.$$
   这不仅是有限常数，而且达到了所有可逆矩阵条件数的**理论最小值 $1$**（绝对良态，对右端相对误差完全不放大！）。

更直观地，在求解线性方程组 $(\varepsilon I_2)x = b$ 时，相对误差完全等于右端项的相对误差：$\frac{\|\Delta x\|}{\|x\|} = \frac{\|\varepsilon^{-1} e\|}{\|\varepsilon^{-1} b\|} = \frac{\|e\|}{\|b\|}$，绝不病态。故原命题不成立。 $\blacksquare$
:::

::: variant [期末高频变式] 问题 #3 如果改一改怎么考？
1. **考逆命题（行列式远离 $0$ 甚至等于 $1$，矩阵就一定良态吗？）**：同样为**假**！反例 ① $A = \mathrm{diag}(M, 1/M)$（$\det(A) = 1$，但 $\kappa_2(A) = M^2 \to \infty$）；反例 ② 上三角剪切矩阵 $A = \begin{pmatrix}1 & M \\ 0 & 1\end{pmatrix}$（$\det(A) = 1$，但 $\|A\|_1 = \|A^{-1}\|_1 = 1+M \implies \kappa_1(A) = (1+M)^2 \to \infty$）！
2. **高维隐藏反例（Kahan / 上三角单位对角阵）**：$n$ 阶上三角矩阵主对角全为 $1$、上三角全为 $-1$（如 $A_{ii}=1,\; A_{ij}=-1\;(i<j)$），行列式恒等于 $1$，条件数却以 $2^n$ 指数爆炸！
:::

---

<div class="part-label">PART 6 · 线性迭代法：Jacobi、Gauss–Seidel 与谱半径收敛定理</div>

## 3.7 当矩阵高达百万维且稀疏：不动点迭代与谱半径 <Src p="L6 P14–30" />

面对大规模实际系统（如有限元网格、网页链接矩阵、图拉普拉斯方程），矩阵往往非常**稀疏**<span class="en">Sparse</span>——只有 $O(n)$ 个非零元 <Src p="L6 P14" />。此时直接做高斯消元不仅代价高达 $O(n^3)$，更致命的是**消元过程会产生大量新非零元（Fill-in）从而彻底破坏稀疏性**！如果只需要近似解，或者已有不错的初值估计，**迭代法**<span class="en">Iterative Methods</span>就是绝对主力——每步只做一次 $O(\text{nnz})$ 稀疏矩阵向量乘！

把矩阵按对角线拆成三块：$A = L + D + U$（严格下三角 $L$、对角阵 $D$、严格上三角 $U$）<Src p="L6 P18–20" />：

<FigGrid>
  <Fig src="/img/m3/l06-p15-jacobi-conv.jpg" cap="Jacobi 收敛算例：3u+v=5, u+2v=5（严格对角占优），从 (0,0) 出发稳步逼近真解 (1,2)" p="L6 P15" />
  <Fig src="/img/m3/l06-p16-jacobi-div.jpg" cap="Jacobi 发散反例：仅仅交换两个方程顺序破坏对角占优，迭代立刻爆炸发散！" p="L6 P16" />
</FigGrid>

1. **Jacobi 迭代**<Src p="L6 P15–18" />：把 $Dx = b - (L+U)x$ 写成不动点迭代，**全部使用上一轮旧值 $x_k$ 同时更新**（天然高度可并行）：
   $$x_{k+1} = D^{-1}\bigl(b - (L+U)x_k\bigr) = \underbrace{-D^{-1}(L+U)}_{B_J} x_k + D^{-1}b.$$
2. **Gauss–Seidel 迭代**<Src p="L6 P19–20" />：写为 $(L+D)x = b - Ux$，算第 $i$ 个分量时**立刻使用本轮刚算出的最新分量 $x_{k+1, 1}, \dots, x_{k+1, i-1}$**（因为 $L+D$ 是下三角阵，前代即可直接逐个更新！）：
   $$x_{k+1} = (L+D)^{-1}(b - U x_k) = \underbrace{-(L+D)^{-1} U}_{B_{GS}} x_k + (L+D)^{-1} b.$$

<Fig src="/img/m3/l06-p19-gauss-seidel.jpg" cap="Gauss–Seidel 迭代：计算 v₁ 时立刻使用刚算出的新值 u₁（而非旧值 u₀），收敛明显快于 Jacobi" p="L6 P19" size="md" />

### 3.7.1 线性迭代收敛的充要条件：谱半径定理 <Src p="L6 P21–30" />

无论 Jacobi 还是 Gauss–Seidel，统一抽象成一般线性不动点迭代 $x_{k+1} = M x_k + c$（课件记作 $x_{k+1} = Ax_k + b$）。设不动点为 $x^* = M x^* + c$，作差即得**误差演化方程** <Src p="L6 P21–23" />：
$$x_k - x^* = M^k (x_0 - x^*).$$

::: def 谱半径（Spectral Radius）与线性迭代充要收敛定理 @L6 P24–28
定义方阵 $M \in \mathbb{C}^{n \times n}$ 的**谱半径**<span class="en">Spectral Radius</span>为所有复特征值模长的最大值：
$$\rho(M) := \max\bigl\{|\lambda_1|, |\lambda_2|, \dots, |\lambda_n|\bigr\}.$$

**线性迭代基本收敛定理**<Src p="L6 P25–28" />：下列三个命题等价：
1. 对**任意初始值 $x_0$**，迭代 $x_{k+1} = Mx_k + c$ 都收敛到唯一不动点 $x^* = (I-M)^{-1}c$；
2. 矩阵幂趋于零：$\lim_{k \to \infty} M^k = 0$；
3. 谱半径严格小于 1：**$\rho(M) < 1$**。

- **($2 \Rightarrow 3$) 精简证明**<Src p="L6 P26" />：任取 $M$ 的特征对 $(\lambda, v)$（$v \neq 0$），由 $M^k v = \lambda^k v$，令 $k \to \infty$ 得 $0 = (\lim M^k)v = (\lim \lambda^k) v \implies \lim \lambda^k = 0 \implies |\lambda| < 1$，故 $\rho(M) < 1$。
- **($3 \Rightarrow 2$) 核心证明（可对角化情形）**<Src p="L6 P27" />：若 $M$ 的特征向量 $v_1, \dots, v_n$ 张成全空间，任取向量 $u = \sum_i \alpha_i v_i$，则 $M^k u = \sum_i \alpha_i \lambda_i^k v_i \to 0$（因为所有 $|\lambda_i| \le \rho(M) < 1$）。对一般不可对角化矩阵，利用 Jordan 标准形（$J_r(\lambda)^k$ 非对角项形如 $\binom{k}{j}\lambda^{k-j}$，在 $|\lambda| < 1$ 时同样指数衰减至 $0$）即可完整证明。
:::

### 3.7.2 严格对角占优定理：为什么“对角够大”就能保证 $\rho < 1$？ <Src p="L6 P17, P29–30" />

在实战中，我们不可能先算出迭代矩阵的全部特征值再去决定用不用迭代法！因此需要一个**肉眼一扫矩阵就能立刻判断的充分条件**——**严格对角占优**<span class="en">Strictly Diagonally Dominant</span>：
$$\forall 1 \le i \le n, \qquad |a_{ii}| > \sum_{j \neq i} |a_{ij}|.$$

::: prin [L6 P29 经典满分证明] 严格对角占优 $\implies \rho(B_J) < 1$ 且 $\rho(B_{GS}) < 1$ @L6 P29–30
- **Jacobi 迭代矩阵 $B_J = -D^{-1}(L+U)$**：设 $\lambda$ 是 $D^{-1}(L+U)$ 的任意特征值，$v \neq 0$ 为对应特征向量，即 $(L+U)v = \lambda D v$。不妨归一化使 $\|v\|_\infty = 1$，并取达到最大模长的分量下标 $m$（即 $|v_m| = 1$ 且 $|v_j| \le 1,\;\forall j$）。考察等式第 $m$ 行取绝对值：
  $$|\lambda|\,|a_{mm}| = |\lambda\, a_{mm} v_m| = \left|\sum_{j \neq m} a_{mj} v_j\right| \le \sum_{j \neq m} |a_{mj}|\,|v_j| \le \sum_{j \neq m} |a_{mj}| < |a_{mm}|.$$
  两边同除以 $|a_{mm}| > 0$ 立得 $|\lambda| < 1$！因 $\lambda$ 任意，故 $\rho(B_J) < 1$（且顺带立刻证明了 $A$ 本身可逆：若 $Av = 0$，同样取 $|v_m| = \|v\|_\infty = 1$ 会导出 $|a_{mm}| \le \sum_{j\neq m}|a_{mj}|$，矛盾！）。
- **Gauss–Seidel 迭代矩阵 $B_{GS} = -(L+D)^{-1}U$**：完全同构的最大坐标论证！设 $-Uv = \lambda(L+D)v$，取 $|v_m| = \|v\|_\infty = 1$，移项后利用三角不等式：
  $$|\lambda|\,|a_{mm}| - |\lambda|\sum_{j < m} |a_{mj}| \le \left|\lambda a_{mm} v_m + \lambda \sum_{j < m} a_{mj} v_j\right| = \left|-\sum_{j > m} a_{mj} v_j\right| \le \sum_{j > m} |a_{mj}|,$$
  于是 $|\lambda| \le \frac{\sum_{j > m}|a_{mj}|}{|a_{mm}| - \sum_{j < m}|a_{mj}|} < 1$（最后一步严格小于 1 正是因为 $|a_{mm}| > \sum_{j < m}|a_{mj}| + \sum_{j > m}|a_{mj}|$！）。故 $\rho(B_{GS}) < 1$！
:::

::: qa 如果矩阵算子范数 $\|M\| < 1$，是否一定有 $\rho(M) < 1$？反过来呢？ @L6 P11, P25
- **正方向永远成立**：对任意诱导算子范数与任意特征对 $Mv = \lambda v$，有 $|\lambda|\|v\| = \|Mv\| \le \|M\|\|v\| \implies \rho(M) \le \|M\|$。因此只要找到**某一种**诱导范数使 $\|M\| < 1$，就一定收敛！
- **反方向不成立（大坑！）**：即使 $\rho(M) < 1$，某个具体范数（比如 $\|M\|_2$）完全可能 $> 1$！例如 $M = \begin{pmatrix}0 & 10 \\ 0 & 0\end{pmatrix}$，$\rho(M) = 0 < 1$（两步精确归零！），但 $\|M\|_2 = 10 > 1$。真正与 $\rho(M)$ 精确挂钩的是 **Gelfand 公式** $\rho(M) = \lim_{k\to\infty} \|M^k\|^{1/k}$！
:::

---

## ★ 本章考前速记

:::: recap
::: card 1. 最小二乘、QR 与伪逆对偶
- 正交投影：$\hat{b} = A\hat{x}$ 最近 $\iff r = b - A\hat{x} \perp \mathrm{col}(A) \iff A^\top A\hat{x} = A^\top b$
- $A = QR$ 求解：先算 $\hat{c} = Q^\top b$，再回代 $R\hat{x} = \hat{c}$（避开 $A^\top A$ 条件数平方恶化）
- 超定列满秩左伪逆：$A^\dagger = (A^\top A)^{-1}A^\top = R^{-1}Q^\top$（最小二乘解）
- 欠定行满秩右伪逆：$A^\dagger = A^\top(AA^\top)^{-1}$（最小 2-范数解，$x^* \in \mathrm{row}(A) = \ker(A)^\perp$）
- Cholesky–QR 关系：$A^\top A = LL^\top \iff R = L^\top,\; Q = A(L^\top)^{-1}$；$A=RQ$ 用**反向行 Gram–Schmidt** 构造
:::
::: card 2. 正交函数族与 DFT / FFT
- $L^2$ 最佳逼近系数：$c_j = \langle f, \phi_j \rangle_w / \langle \phi_j, \phi_j \rangle_w$（$L^\infty$ 不满足平行四边形恒等式，非内积范数）
- 勒让德基（$[-1,1], w=1$）：$\{1, x, x^2 - \frac{1}{3}, x^3 - \frac{3}{5}x\}$
- 单位根求和：$\sum_{k=0}^{N-1} \omega_N^{kr} = N\,[N\mid r] \implies F_N^* F_N = N I_N \implies F_N^{-1} = \frac{1}{N} F_N^*$
- FFT 蝶形：$\hat{a}_k = E_k + \omega_N^k O_k,\; \hat{a}_{k+N/2} = E_k - \omega_N^k O_k$，复杂度 $O(N\log N)$
- 补零防回绕：$N \ge \deg p + \deg q + 1$；$\bmod 5$ NTT 用 $\omega = 3, \omega^{-1} \equiv 2, 4^{-1} \equiv 4$
:::
::: card 3. 高斯消元、范数与条件数
- 初等行消元 $E = I - ce_je_i^\top$，逆为 $I + ce_je_i^\top$；部分选主元 $PA = LU$，分解 $O(n^3)$，后续求解 $O(n^2)$
- 向量范数：$\|x\|_\infty \le \|x\|_2 \le \sqrt{n}\|x\|_\infty$，$\lim_{p\to\infty}\|x\|_p = \|x\|_\infty$
- 算子范数：$\|A\|_1$ 最大列和，$\|A\|_\infty$ 最大行和，$\|A\|_2 = \sqrt{\lambda_{\max}(A^\top A)}$
- 矩阵范数链：$\|A\|_2 \le \|A\|_F \le \sqrt{\mathrm{rank}(A)}\|A\|_2$；$\|AB\|_F \le \|A\|_2\|B\|_F \le \|A\|_F\|B\|_F$
- 条件数：$\kappa(A) = \|A\|\,\|A^{-1}\| \ge 1$，尺度不变 $\kappa(cA) = \kappa(A)$；**$\det(A) \approx 0 \not\Rightarrow \kappa(A)$ 大**（反例 $\varepsilon I_2$）
:::
::: card 4. 线性迭代法与谱半径
- 拆分 $A = L + D + U$：Jacobi 用 $B_J = -D^{-1}(L+U)$；Gauss–Seidel 用 $B_{GS} = -(L+D)^{-1}U$
- 任意初值收敛 $\iff M^k \to 0 \iff \rho(M) := \max_i |\lambda_i(M)| < 1$
- 严格对角占优 $|a_{ii}| > \sum_{j \neq i} |a_{ij}| \implies A$ 可逆且 $\rho(B_J) < 1$、$\rho(B_{GS}) < 1$（最大坐标 $|v_m| = \|v\|_\infty = 1$ 必背证明！）
- 关系提醒：$\rho(M) \le \|M\|$（任一诱导范数），但 $\rho(M) < 1$ 不保证 $\|M\|_2 < 1$
:::
::::

### 参考来源
- 刘景铖，《计算方法 (Fall 2026)》讲义：`计算方法4-2026Fall.pdf`（P1–P42）、`计算方法5-2026Fall.pdf`（P1–P47）、`计算方法6-2026Fall.pdf`（P1–P31）。
- 课程作业：`Assignments_2.pdf`（问题 #4）、`Assignments_3.pdf`（问题 #1–#3）、`Assignments_4.pdf`（问题 #5–#6）、`Assignments_5.pdf`（问题 #3）。
- Timothy Sauer，《数值分析》（原书第 2 版）；Lloyd N. Trefethen & David Bau, *Numerical Linear Algebra*。
