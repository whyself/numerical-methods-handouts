<div class="lec-kicker">NUMERICAL METHODS · MODULE 04 · EIGENVALUES &amp; SVD</div>

# 特征值、SVD 与矩阵分解

<p class="lead">一个矩阵到底在对空间做什么？表面上看它是密密麻麻的 $m \times n$ 个数字，可一旦找对“主轴坐标”，实对称矩阵瞬间褪去伪装，变成沿正交轴各自独立的伸缩；而任意长方矩阵借助奇异值分解（SVD），也不过是“正交旋转 → 沿轴伸缩 → 再旋转”三步曲。掌握这套几何骨架与迭代计算引擎，你就同时拿下了谱分析、条件数、低秩压缩、主成分分析与全谱求解算法的核心钥匙。</p>

<Chips :items="['覆盖课件：L7（36 页）+ L8（37 页）+ L9(Fall)（37 页）', '直击作业：A4 Q3/Q4/Q9 + A5 Q1/Q4 共 5 道大题', '1 支 Manim 几何微动画', '4 个交互实验室', '10 张原课件精剪原图']" />

<div class="ctrl"><RevealAll /><span class="muted" style="font-size:13px">图例：<span class="src">L8 P16</span> 为原课件 PDF 页码 · Q 卡片先想再看 · 点击任意原图可放大</span></div>

::: hw [本章靶向导航] 学完本章你将彻底拿下 5 道特征值与 SVD 核心大题
- **[H4 问题 #3](#hw4-q3)**：幂迭代（Power Method）收敛速率界 $\min_{\pm}\|x_k - (\pm v_1)\|_2 \le C|\lambda_2/\lambda_1|^k$ 严格证明，以及带位移反幂法求次主特征向量 $v_2$ 的位移选取区间。
- **[H5 问题 #4](#hw5-q4)**：双最大模特征值（$\lambda_1 = \lambda_2$ vs $\lambda_1 = -\lambda_2$）时，幂迭代的收敛性与震荡行为分析。
- **[H5 问题 #1](#hw5-q1)**：实对称矩阵奇异值与特征值的精确关系（$\sigma_i = |\lambda_i|$），以及一般矩阵为何不成立的经典反例。
- **[H4 问题 #9](#hw4-q9)**：稳定秩 $\mathrm{STABLE\text{-}RANK}(A) = \|A\|_F^2 / \|A\|_2^2$ 的四个核心性质及 $\le \mathrm{rank}(A)$ 证明。
- **[H4 问题 #4](#hw4-q4)**：总体最小二乘法（Total Least Squares, TLS）的低秩矩阵逼近等价转化，及用 SVD 与 Eckart–Young–Mirsky 定理导出闭式解 $x_{\mathrm{TLS}}$。
:::

::: prin [课前热身 · 延伸可视化视频] 几何直觉辅助
- **3Blue1Brown《线性代数的本质：特征向量与特征值》**：[B站官方熟肉](https://www.bilibili.com/video/BV1Ls411b7oL) ｜ [YouTube 原片](https://www.youtube.com/watch?v=PFDu9oVAE-g) ｜ [YouTube《基变换》](https://www.youtube.com/watch?v=P2LTAUO1TdA)
  - *推荐理由*：看清特征方向如何只伸缩不旋转，直通 A5 Q4 幂迭代行为与正交基变换视角。
- **漫士沉思录《无痛线代：彻底搞懂 SVD！矩阵究竟怎么就奇异了？》**：[B站](https://www.bilibili.com/video/BV1XcfiBeEwQ)
  - *推荐理由*：从单位圆变椭圆的几何图像讲透 $A=U\Sigma V^\top$，铺垫 A5 Q1 对称阵 $\sigma_i=|\lambda_i|$ 与剪切阵反例。
- **Visual Kernel（SoME2 佳作）《SVD Visualized, Singular Value Decomposition explained》**：[YouTube 原片](https://www.youtube.com/watch?v=vSczTbgc8Rc)
  - *推荐理由*：动画演绎“旋转 $V^\top \to$ 拉伸 $\Sigma \to$ 旋转 $U$”全过程。
- **谱定理与幂迭代补充**：[YouTube SoME1 Manim《Spectral Theorem For Dummies》](https://www.youtube.com/watch?v=4zD8Kd3HgJA) ｜ [B站《特征分解（幂迭代）》](https://www.bilibili.com/video/BV1MG4y1b7CB)
:::

---

<div class="part-label">PART 1 · 实对称矩阵的几何骨架：正定性、谱分解与特征值定位</div>

## 4.1 正定矩阵、Cholesky 分解与 Loewner 偏序 <Src p="L7 P3–10, P32" />

在线性迭代法解 $Ax = b$ 时，我们看到误差按 $e^{(k)} = B^k e^{(0)}$ 演化，谱半径 $\rho(B) < 1$ 决定了全局收敛性 <Src p="L7 P3" />。现在把镜头转回矩阵本身：**如果沿着某些特殊方向，矩阵乘法只会拉伸或翻转向量、绝不扭转它的方向（$Av = \lambda v$），那么这些特征方向就是解开一切矩阵行为的密码。**

在数值计算里，最友好、最常现身的一类矩阵是**实对称正定矩阵**<span class="en">Symmetric Positive Definite, SPD</span> <Src p="L7 P4" />。

::: def 正定矩阵、半正定矩阵与 Loewner 偏序 @L7 P4, P9–10
对实对称矩阵 $A = A^\top \in \mathbb{R}^{n\times n}$，考察二次型能量 $x^\top A x$：
1. **正定**<span class="en">Positive Definite</span>：$A \succ 0 \iff \forall x \neq 0,\; x^\top A x > 0 \iff$ 所有特征值 $\lambda_i(A) > 0$。
2. **半正定**<span class="en">Positive Semidefinite, PSD</span>：$A \succeq 0 \iff \forall x \in \mathbb{R}^n,\; x^\top A x \ge 0 \iff$ 所有特征值 $\lambda_i(A) \ge 0$。
3. **Loewner 偏序**<span class="en">Loewner Partial Order</span>：对同阶实对称矩阵 $A, B$，定义
   $$A \succeq B \iff A - B \succeq 0 \iff \forall x \in \mathbb{R}^n,\; x^\top A x \ge x^\top B x.$$
   常见夹逼写法 $\alpha I \preceq A \preceq \beta I$ 精确等价于 $A$ 的所有特征值都落在闭区间 $[\alpha, \beta]$ 内。
:::

::: warn [易错提醒] Loewner 偏序是“偏序”而非“全序” @L7 P10
仅比较各自排序后的特征值大小，**不能**推出 $A \succeq B$！例如 $A = \mathrm{diag}(2, 1)$ 与 $B = \mathrm{diag}(1, 2)$ 特征值完全相同，但 $A - B = \mathrm{diag}(1, -1)$ 既非半正定也非半负定，两者在 Loewner 偏序下不可比较。只有在以下两种情况下可直接比较：
- 强充分条件：$\lambda_{\min}(A) \ge \lambda_{\max}(B) \implies A \succeq B$；
- 共同正交基条件：若 $A, B$ 共享一组标准正交特征向量基，则 $A \succeq B \iff$ 在每个共同方向上 $\lambda_i(A) \ge \lambda_i(B)$。
:::

### 4.1.1 为什么正定矩阵可以无主元交换地做 Cholesky 分解？ <Src p="L7 P7–8, P32" />

普通方阵做高斯消元可能需要行交换（$PA = LU$）；但只要 $A$ 对称正定，不仅可以**永远免选主元**，还能把 $A$ 写成对称平方根形式——**Cholesky 分解**<span class="en">Cholesky Factorization</span>：
$$A = R^\top R, \qquad R \text{ 为上三角矩阵且对角元 } r_{ii} > 0.$$
从几何与二次型看，这意味着 $x^\top A x = \|Rx\|_2^2$：**任何正定二次型，本质上不过是换个线性坐标后的普通欧氏长度平方！**

为什么逐步消元永远不会碰到 $0$ 主元或负主元？将 $A$ 按首行首列分块（由 $e_1^\top A e_1 = a > 0$ 知左上角主元必为正）<Src p="L7 P8" />：
$$A = \begin{pmatrix} a & r^\top \\ r & B \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ r/a & I \end{pmatrix} \begin{pmatrix} a & 0 \\ 0 & S \end{pmatrix} \begin{pmatrix} 1 & r^\top/a \\ 0 & I \end{pmatrix}, \qquad S := B - \frac{rr^\top}{a}.$$
右下角的 **Schur 补**<span class="en">Schur Complement</span> $S$ 竟然天然继承了正定性！对任意非零向量 $y \in \mathbb{R}^{n-1}$，构造块向量 $\tilde{x} = \begin{pmatrix} -r^\top y / a \\ y \end{pmatrix} \neq 0$，直接验证：
$$y^\top S y = \tilde{x}^\top A \tilde{x} > 0.$$
于是归纳成立：$A = LDL^\top$（$d_i > 0$），再把 $D^{1/2}$ 吸收进去，令 $R = D^{1/2} L^\top$ 即得 $A = R^\top R$。

::: qa 课堂机动：把 L7 P32 例题 $A = \begin{pmatrix}4 & 2 \\ 2 & 5\end{pmatrix}$ 的右下角 $5$ 改成 $1$，Cholesky 分解会发生什么？ @L7 P32
原矩阵有 $r_{11} = 2, r_{12} = 1, r_{22} = \sqrt{5 - 1^2} = 2$。若右下角改为 $1$，则第二步计算 $r_{22}^2 = 1 - r_{12}^2 = 1 - 1 = 0$，Schur 补退化为 $0$（因为矩阵 $\begin{pmatrix}4&2\\2&1\end{pmatrix}$ 仅半正定、行列式为 $0$），无法取正对角元 $r_{22} > 0$；若再改小到 $0$，则出现负数开方——这恰恰说明 **Cholesky 分解本身就是数值检验一个实对称矩阵是否正定的最快算法**！
:::

---

## 4.2 实对称矩阵的谱分解、投影、伪逆与矩阵多项式 <Src p="L7 P6, P11–14, P23–24, P35" />

回顾一般方阵：特征多项式 $\chi_A(t) = \det(tI - A)$ 的根的重数称为**代数重数**<span class="en">Algebraic Multiplicity</span>，对应特征空间 $\ker(A - \lambda I)$ 的维数称为**几何重数**<span class="en">Geometric Multiplicity</span>；一般矩阵可能不可对角化（如 Jordan 块），但实对称矩阵拥有极其干净的**谱定理**<span class="en">Spectral Theorem</span> <Src p="L7 P6, P11" />：所有特征值全为实数，且存在一组标准正交的特征向量 $v_1, \dots, v_n$ 构成 $\mathbb{R}^n$ 的基。

<Fig src="/img/m4/l07-p11-spectral.jpg" cap="实对称矩阵的谱分解：在标准正交特征向量坐标系 y = Vᵀx 下，复杂的矩阵乘法退化为各坐标独立标量相乘 Dy" p="L7 P11" size="md" />

::: def 谱分解、正交投影展开与谱不变量 @L7 P11–14
令 $V = [v_1, \dots, v_n]$（$V^\top V = VV^\top = I$），$D = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$：
1. **矩阵形式与秩一投影展开**：
   $$A = V D V^\top = \sum_{i=1}^n \lambda_i v_i v_i^\top, \qquad Ax = \sum_{i=1}^n \lambda_i (v_i^\top x) v_i.$$
   其中 $v_i v_i^\top$ 是向直线 $\mathrm{span}\{v_i\}$ 上的正交投影算子。
2. **逆矩阵与对称 Moore–Penrose 伪逆**<Src p="L7 P13" />：
   $$A^{-1} = \sum_{i=1}^n \frac{1}{\lambda_i} v_i v_i^\top \;\; (\forall \lambda_i \neq 0), \qquad A^+ := \sum_{i:\,\lambda_i \neq 0} \frac{1}{\lambda_i} v_i v_i^\top.$$
   若 $A \succeq 0$ 且 $b \in \mathrm{col}(A)$，则 $x = A^+ b$ 是 $Ax = b$ 的**最小 2-范数解**——因为所有解形如 $A^+ b + z$（$z \in \ker A$），而 $A^+ b \perp \ker A$，由勾股定理 $\|A^+ b + z\|_2^2 = \|A^+ b\|_2^2 + \|z\|_2^2$。
3. **三大谱不变量**<Src p="L7 P14" />：
   $$\mathrm{tr}(A) = \sum_{i=1}^n A_{ii} = \sum_{i=1}^n \lambda_i, \qquad \det(A) = \prod_{i=1}^n \lambda_i, \qquad \|A\|_F^2 = \mathrm{tr}(A^\top A) = \sum_{i,j} A_{ij}^2 = \sum_{i=1}^n \lambda_i^2.$$
:::

### 4.2.1 矩阵多项式：把函数直接“作用在特征值上” <Src p="L7 P23–24, P35" />

给定多项式 $p(t) = c_0 + c_1 t + \dots + c_m t^m$，定义 $p(A) := c_0 I + c_1 A + \dots + c_m A^m$。若 $Av = \lambda v$，则立刻有 $p(A)v = p(\lambda)v$。对实对称矩阵而言：
$$p(A) = V p(D) V^\top = \sum_{i=1}^n p(\lambda_i) v_i v_i^\top, \qquad p(A)x = \sum_{i=1}^n \alpha_i p(\lambda_i) v_i \quad \Bigl(x = \sum_i \alpha_i v_i\Bigr).$$
这意味着你**根本不必构造矩阵 $p(A)$**，只需理解：多项式 $p$ 把每个特征方向的缩放系数从 $\lambda_i$ 改成了 $p(\lambda_i)$。后面幂迭代就是取 $p(t) = t^k$，而共轭梯度法则是在低次多项式里挑最优的 $p(t)$ 来逼近 $1/t$。

*(细心提醒 <Src p="L7 P35" />：如果两个不同特征值被 $p$ 映到了同一个数，例如 $A = \mathrm{diag}(1, -1)$ 且 $p(t) = t^2$，则 $p(A) = I$，原来分离的特征空间会发生**合并**，因此 $p(A)$ 的特征空间可能比 $A$ 更大。)*

---

## 4.3 不求根也能“框住”特征值：Gershgorin、Rayleigh 商与 Courant–Fischer <Src p="L7 P15–22, P30, P34, P36" />

很多时候，我们还没开始算精确特征值，就急着想知道：**这个矩阵正定吗？所有特征值大概落在哪个区间？刚算出来的近似特征向量靠不靠谱？** 本节的三大定理给出了极其轻巧的解析工具。

### 4.3.1 Gershgorin 圆盘定理：一眼扫出特征值领地 <Src p="L7 P15–17" />

::: def Gershgorin 圆盘定理（Gershgorin Circle Theorem） @L7 P15–16
对任意复方阵 $A = (a_{ij}) \in \mathbb{C}^{n\times n}$，定义第 $i$ 行的非对角半径与圆盘：
$$R_i := \sum_{j \neq i} |a_{ij}|, \qquad D_i := \{z \in \mathbb{C} : |z - a_{ii}| \le R_i\}.$$
则 $A$ 的全部特征值（谱 $\mathrm{spec}(A)$）必落在这 $n$ 个圆盘的并集中：
$$\mathrm{spec}(A) \subseteq \bigcup_{i=1}^n D_i.$$
:::

**三行证明（最大坐标技巧，期末必会！）**<Src p="L7 P16" />：
任取特征对 $(\lambda, v)$（$v \neq 0$），挑出绝对值最大的坐标下标 $i$ 使 $|v_i| = \max_j |v_j| > 0$。写开 $(Av)_i = \lambda v_i$：
$$(\lambda - a_{ii}) v_i = \sum_{j \neq i} a_{ij} v_j.$$
两边同除以 $v_i$ 并取绝对值，利用三角不等式与 $|v_j / v_i| \le 1$，立刻得：
$$|\lambda - a_{ii}| = \left| \sum_{j \neq i} a_{ij} \frac{v_j}{v_i} \right| \le \sum_{j \neq i} |a_{ij}| \frac{|v_j|}{|v_i|} \le \sum_{j \neq i} |a_{ij}| = R_i \implies \lambda \in D_i. \quad \blacksquare$$

<Fig src="/img/m4/l07-p17-gershgorin.jpg" cap="原课件示例：三对角对称阵严格对角占优且对角元为正，圆盘实轴交集全在 [1,5]，一步推出 A ⪰ I ≻ 0" p="L7 P17" size="md" />

立刻得到一个无比实用的**正定性充分判据**：若实对称矩阵 $A$ 严格对角占优且对角元全正（$\forall i,\; a_{ii} > \sum_{j\neq i} |a_{ij}|$），则所有圆盘全在右半平面，于是 $\lambda_{\min}(A) > 0 \implies A \succ 0$！

### 4.3.2 Rayleigh 商、残差误差界与 Courant–Fischer 极值定理 <Src p="L7 P18–22, P30, P34, P36" />

对实对称矩阵 $A$ 与任意非零向量 $x$，定义 **Rayleigh 商**<span class="en">Rayleigh Quotient</span>：
$$R_A(x) := \frac{x^\top A x}{x^\top x}.$$
把 $x$ 沿标准正交特征基展开 $x = \sum_{i=1}^n \alpha_i v_i$，就会发现一个极其透彻的事实：
$$R_A(x) = \frac{\sum_{i=1}^n \lambda_i \alpha_i^2}{\sum_{i=1}^n \alpha_i^2} = \sum_{i=1}^n w_i \lambda_i, \qquad w_i := \frac{\alpha_i^2}{\sum_j \alpha_j^2} \ge 0,\; \sum_i w_i = 1.$$
**Rayleigh 商就是全部特征值的凸加权平均！** 它同时扮演三个重要角色：
1. **最优特征值估计**<Src p="L7 P29" />：给定近似特征向量 $x$，使残差平方 $\|Ax - \mu x\|_2^2$ 最小的标量恰好是 $\mu^* = R_A(x)$（几何上 $\mu^* x$ 正是 $Ax$ 在 $x$ 方向上的正交投影，满足 $x^\top(Ax - \mu^* x) = 0$）。用扰动法可一秒证最优性：令 $r^* = Ax - \mu^* x$，因 $x^\top r^* = 0$，对任意 $\delta \in \mathbb{R}$ 有 $\|Ax - (\mu^* + \delta)x\|_2^2 = \|r^* - \delta x\|_2^2 = \|r^*\|_2^2 + \delta^2 \|x\|_2^2 \ge \|r^*\|_2^2$。
2. **可验证的残差误差界**<Src p="L7 P30" />：对**实对称矩阵** $A$ 与任意单位向量 $x$、标量 $\mu$，记残差 $r = Ax - \mu x$，则必存在某个真特征值 $\lambda_j$ 满足
   $$\min_{1\le j\le n} |\lambda_j - \mu| \le \|r\|_2.$$
   *(证明：$\|r\|_2^2 = \sum_i \alpha_i^2 (\lambda_i - \mu)^2 \ge \min_j |\lambda_j - \mu|^2 \sum_i \alpha_i^2 = \min_j |\lambda_j - \mu|^2$。注意：这只能保证 $\mu$ 靠近**某个**特征值，不能保证它一定是最大特征值！)*
3. **Courant–Fischer 变分刻画**<Src p="L7 P19–21, P34" />：设实对称阵 $A$ 的特征值按 $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$ 升序排列，则最大与最小特征值就是 Rayleigh 商的天花板与地板，而任意第 $k$ 个特征值满足：
   $$\lambda_k = \min_{\substack{U \le \mathbb{R}^n \\ \dim U = k}} \max_{x \in U \setminus \{0\}} R_A(x) = \max_{\substack{W \le \mathbb{R}^n \\ \dim W = n-k+1}} \min_{x \in W \setminus \{0\}} R_A(x).$$

::: prin [维数交集技巧] Courant–Fischer min–max 定理的核心证明 @L7 P21, P34
固定任意 $k$ 维子空间 $U$，考察后 $n-k+1$ 个特征向量张成的子空间 $V_{\ge k} = \mathrm{span}\{v_k, \dots, v_n\}$。因为 $\dim U + \dim V_{\ge k} = k + (n - k + 1) = n + 1 > n$，两空间必存在非零交向量 $x \in U \cap V_{\ge k}$。由于 $x$ 只含 $v_k, \dots, v_n$ 分量，其加权平均 $R_A(x) \ge \lambda_k$，故 $\max_{y \in U\setminus\{0\}} R_A(y) \ge \lambda_k$。另一方面取 $U^* = \mathrm{span}\{v_1, \dots, v_k\}$ 时最大值恰等于 $\lambda_k$，min–max 得证！（max–min 只需把 $V_{\ge k}$ 换成 $V_{\le k} = \mathrm{span}\{v_1, \dots, v_k\}$ 完全对称！）
:::

::: warn [非正规矩阵警钟] 残差极小 ≠ 靠近真特征值！ @L7 P36
上述残差误差界**严重依赖矩阵对称（或正规）**。考察非正规矩阵 $A = \begin{pmatrix} 0 & M \\ 0 & 0 \end{pmatrix}$（$M \gg 1$），它的唯一特征值是 $0$。取单位向量 $x = (1, \varepsilon)^\top / \sqrt{1+\varepsilon^2}$ 且令 $\varepsilon = M^{-1}$，算出：
$$\mu = R_A(x) = \frac{M\varepsilon}{1+\varepsilon^2} = \frac{M^2}{M^2 + 1} \to 1, \qquad \|Ax - \mu x\|_2 = \frac{M\varepsilon^2}{1+\varepsilon^2} = \frac{M}{M^2+1} \to 0.$$
残差趋近于 $0$，但 Rayleigh 商竟然停在 $1$，离唯一真特征值 $0$ 整整差了 $1$！
:::

利用 Rayleigh 商极值，立刻可证第四讲与第六讲留下的重要等式——**谱范数与正规方程条件数平方化**<Src p="L7 P5, P22" />：对任意可逆实方阵 $A$，
$$\|A\|_2^2 = \max_{\|x\|_2=1} x^\top A^\top A x = \lambda_{\max}(A^\top A), \qquad \|A^{-1}\|_2^{-2} = \min_{\|x\|_2=1} \|Ax\|_2^2 = \lambda_{\min}(A^\top A),$$
两式相除即得：
$$\kappa_2(A^\top A) = \frac{\lambda_{\max}(A^\top A)}{\lambda_{\min}(A^\top A)} = \|A\|_2^2 \|A^{-1}\|_2^2 = \kappa_2(A)^2.$$
这从根源上解释了为什么解最小二乘不能轻易形成正规方程 $A^\top A x = A^\top b$——原本 $\kappa_2(A) = 10^3$ 的问题，一乘 $A^\top A$ 条件数立刻恶化到 $10^6$！

动手玩一下下面的交互实验室，拖动非对角耦合强度 $\varepsilon$ 与试探角 $\theta$，亲眼看看 Gershgorin 圆盘、复平面谱点以及 Rayleigh 商残差界！

<M4GershgorinRayleighLab />

::: tldr
实对称矩阵通过 $A = VDV^\top$ 在正交特征基下完全解耦；Gershgorin 圆盘靠“最大坐标法”一秒框住所有特征值，而 Rayleigh 商作为特征值的加权平均，同时给出 Courant–Fischer 极值刻画与可验证的残差误差界。
:::

---

<div class="part-label">PART 2 · 幂迭代：只靠矩阵乘法“冲刷”出主特征方向</div>

## 4.4 幂迭代的原理、收敛速率与失效边界 <Src p="L7 P25–28, P33" />

先回答一个直击灵魂的问题：**既然特征值是 $\det(tI - A) = 0$ 的根，为什么数值计算绝不靠展开特征多项式再求根？** <Src p="L7 P25" />
1. **病态灾难**：高次多项式求根对系数微扰极度敏感（典型如 Wilkinson 多项式 $\prod_{j=1}^{20}(t - j)$，把 $t^{19}$ 系数微调 $10^{-7}$ 就会让多个实根炸成复数对！）；
2. **计算昂贵**：每评估一次行列式代价高达 $O(n^3)$；
3. **小行列式幻觉**：$|\det(\mu I - A)|$ 极小完全不说明 $\mu$ 靠近特征值！反例：$A = 0_{n\times n}$、$\mu = 1/2$，则 $|\det(\mu I - A)| = 2^{-n} \to 0$，但 $\mu$ 离真正特征值 $0$ 纹丝不动地差着 $1/2$。

因此，现代特征值计算的核心哲学是**迭代法**——从最朴素却最深刻的**归一化幂迭代**<span class="en">Normalized Power Iteration</span>出发 <Src p="L7 P26–27" />：
$$w^{(k+1)} = A x^{(k)}, \qquad x^{(k+1)} = \frac{w^{(k+1)}}{\|w^{(k+1)}\|_2}.$$

**直觉一眼看穿**：把任意初值按特征基拆成 $x^{(0)} = \sum_{i=1}^n \alpha_i v_i$（要求 $\alpha_1 \neq 0$）。每左乘一次 $A$，各个分量就分别乘上自己的特征值 $\lambda_i$；连乘 $k$ 次后，把模最大的 $\lambda_1^k$ 提出来：
$$A^k x^{(0)} = \lambda_1^k \left( \alpha_1 v_1 + \sum_{i=2}^n \alpha_i \left(\frac{\lambda_i}{\lambda_1}\right)^k v_i \right).$$
只要存在**严格占优特征值** $|\lambda_1| > |\lambda_2| \ge \dots \ge |\lambda_n|$，随着 $k$ 增大，所有比值 $(\lambda_i/\lambda_1)^k$ 都以指数速度被冲刷归零，唯有领头羊 $v_1$ 屹立不倒！而每步做归一化，既防止 $|\lambda_1|>1$ 时浮点上溢、$|\lambda_1|<1$ 时下溢，也不需要提前知道未知的 $\lambda_1$ <Src p="L7 P27" />。

<Fig src="/img/m4/l07-p33-power-rate.jpg" cap="原课件收敛速度对比：次大比值 |λ₂/λ₁| 从 0.975 降到 0.50，收敛速度天壤之别" p="L7 P33" size="md" />

::: qa 为什么线性方程迭代（L6）只看谱半径 $\rho(B) < 1$，而幂迭代必须看比值 $|\lambda_2/\lambda_1|$？ @L7 P33
在线性方程迭代 $e^{(k)} = B^k e^{(0)}$ 中，我们希望**所有**特征方向一起衰减到 $0$，所以只看最慢的那个——也就是最大的模 $|\lambda_1| = \rho(B) < 1$。而在幂迭代中，我们每步都做了归一化，目的是让**次大方向相对于最大方向**迅速萎缩，因此真正决定胜负的是两者的**相对倍率** $|\lambda_2 / \lambda_1|$！
:::

在看下面两道硬核作业母题之前，先在交互实验室里亲手切换 **严格占优**、**$\lambda_1 = \lambda_2$**、**$\lambda_1 = -\lambda_2$** 和 **位移逆迭代 / RQI**，把收敛、平面投影和永久震荡一次性看个通透！

<M4PowerIterationLab />

::: hw [Homework #4 · 问题 #3] 幂迭代收敛速率界与带位移反幂法求次主特征向量 {#hw4-q3}
**原题**：给定对称实矩阵 $A \in \mathbb{R}^{n\times n}$，假设其特征值满足 $|\lambda_1| > |\lambda_2| > \dots > |\lambda_n| > 0$。设 $v_1, \dots, v_n$ 为对应于这些特征值的标准正交特征向量。
1. 考虑经典的幂法<span class="en">Power Method</span>迭代公式 $x_{k+1} = \frac{Ax_k}{\|Ax_k\|_2}$。假设初始单位向量 $x_0$ 与 $v_1$ 不正交（即 $x_0^\top v_1 \neq 0$）。请证明：存在常数 $C > 0$，使得由迭代生成的向量序列收敛于主特征向量，且收敛速度满足界限：
   $$\min_{\pm} \|x_k - (\pm v_1)\|_2 \le C \left|\frac{\lambda_2}{\lambda_1}\right|^k.$$
2. 如果我们希望迭代快速收敛到第二大特征值对应的特征向量 $v_2$，我们可以采用带位移的反幂法<span class="en">Inverse Iteration with Shift</span>：$x_{k+1} = c_k (A - \mu I)^{-1} x_k$，其中 $c_k$ 为归一化常数。试分析当参数 $\mu$ 应当如何选取时该算法能够收敛到 $v_2$，并解释原因。

---

#### 直观破题
- **第 (1) 问**：由于每次迭代只乘 $A$ 并归一化，由归纳法 $x_k$ 与 $A^k x_0$ 方向完全一致（只差正负号与长度缩放）。因为实对称矩阵的 $\{v_i\}$ 是标准正交基，直接用勾股定理把 $x_k$ 拆成“沿 $\pm v_1$ 的分量”和“垂直于 $v_1$ 的残余分量 $w_k$”：只要算出 $w_k$ 的长度被 $C_0 |\lambda_2/\lambda_1|^k$ 压住，再利用简单的不等式 $1 - \sqrt{1 - \delta^2} \le \delta$（对 $\delta \in [0,1]$），就能极其优雅地同时控制住平行误差和垂直误差！
- **第 (2) 问**：矩阵 $(A - \mu I)^{-1}$ 保持特征向量 $v_i$ 不变，却把特征值改成了 $\frac{1}{\lambda_i - \mu}$！要想让 $v_2$ 成为新矩阵的绝对老大，只需让分母 $|\lambda_2 - \mu|$ **严格小于**其他所有 $|\lambda_i - \mu|$——也就是说，**在实数轴上，$\mu$ 离 $\lambda_2$ 比离任何其他特征值都更近（且 $\mu \neq \lambda_2$ 以保可逆）**，越贴近 $\lambda_2$，收敛越快！

---

#### 满分严谨解答

**第 1 问证明（幂迭代的显式指数收敛界）：**

因为 $\{v_1, \dots, v_n\}$ 是 $\mathbb{R}^n$ 的标准正交基，可将单位初值 $x_0$ 唯一展开为
$$x_0 = \sum_{i=1}^n \alpha_i v_i, \qquad \text{其中 } \alpha_i = x_0^\top v_i,\quad \sum_{i=1}^n \alpha_i^2 = \|x_0\|_2^2 = 1,$$
且由题设 $\alpha_1 = x_0^\top v_1 \neq 0$。

由归纳法，对任意 $k \ge 0$，迭代向量满足
$$x_k = \frac{A^k x_0}{\|A^k x_0\|_2}, \qquad \text{其中 } A^k x_0 = \sum_{i=1}^n \alpha_i \lambda_i^k v_i = \lambda_1^k \left( \alpha_1 v_1 + \sum_{i=2}^n \alpha_i \left(\frac{\lambda_i}{\lambda_1}\right)^k v_i \right).$$
记符号 $s_k := \mathrm{sgn}(\alpha_1 \lambda_1^k) \in \{+1, -1\}$，并令正交于 $v_1$ 的相对残余向量为
$$r_k := \frac{1}{\alpha_1} \sum_{i=2}^n \alpha_i \left(\frac{\lambda_i}{\lambda_1}\right)^k v_i \perp v_1.$$
因 $v_1, \dots, v_n$ 标准正交，利用 $|\lambda_i| \le |\lambda_2|$（$i \ge 2$）与 $\sum_{i=2}^n \alpha_i^2 = 1 - \alpha_1^2$，得
$$\|r_k\|_2 = \frac{1}{|\alpha_1|} \sqrt{ \sum_{i=2}^n \alpha_i^2 \left|\frac{\lambda_i}{\lambda_1}\right|^{2k} } \le \frac{\sqrt{1 - \alpha_1^2}}{|\alpha_1|} \left|\frac{\lambda_2}{\lambda_1}\right|^k.$$
现将 $x_k$ 用 $v_1$ 和 $r_k$ 表示：
$$x_k = s_k \frac{v_1 + r_k}{\|v_1 + r_k\|_2} = s_k \frac{v_1 + r_k}{\sqrt{1 + \|r_k\|_2^2}}.$$
于是取 $\pm = s_k$，由 $v_1 \perp r_k$ 及勾股定理计算误差平方：
$$\|x_k - s_k v_1\|_2^2 = \left(1 - \frac{1}{\sqrt{1 + \|r_k\|_2^2}}\right)^2 + \frac{\|r_k\|_2^2}{1 + \|r_k\|_2^2} = 2\left(1 - \frac{1}{\sqrt{1 + \|r_k\|_2^2}}\right).$$
利用初等不等式：对任意 $t \ge 0$，由 $\sqrt{1 + t^2} \le 1 + \frac{t^2}{2}$ 有
$$1 - \frac{1}{\sqrt{1 + t^2}} = \frac{\sqrt{1 + t^2} - 1}{\sqrt{1 + t^2}} = \frac{t^2}{\sqrt{1 + t^2}(\sqrt{1 + t^2} + 1)} \le \frac{t^2}{2}.$$
代入 $t = \|r_k\|_2$ 立即得：
$$\|x_k - s_k v_1\|_2^2 \le 2 \cdot \frac{\|r_k\|_2^2}{2} = \|r_k\|_2^2 \implies \|x_k - s_k v_1\|_2 \le \|r_k\|_2.$$
因此取显式常数 $C := \frac{\sqrt{1 - \alpha_1^2}}{|\alpha_1|} = \frac{\sqrt{1 - (x_0^\top v_1)^2}}{|x_0^\top v_1|} \ge 0$（若 $x_0 = \pm v_1$ 可取任意 $C > 0$），即对所有 $k \ge 0$ 严格有：
$$\min_{\pm} \|x_k - (\pm v_1)\|_2 \le \|x_k - s_k v_1\|_2 \le C \left|\frac{\lambda_2}{\lambda_1}\right|^k. \quad \blacksquare$$
由于 $|\lambda_2 / \lambda_1| < 1$，当 $k \to \infty$ 时右端指数趋于 $0$，从而向量方向收敛于主特征向量 $\pm v_1$。

---

**第 2 问分析（带位移反幂法收敛到 $v_2$ 的参数 $\mu$ 选取条件）：**

1. **特征值变换机制**：设 $\mu \notin \{\lambda_1, \dots, \lambda_n\}$（以保证 $A - \mu I$ 可逆）。矩阵 $B(\mu) := (A - \mu I)^{-1}$ 仍为实对称矩阵，且具有与 $A$ 完全相同的标准正交特征向量 $v_1, \dots, v_n$，对应的特征值为：
   $$\eta_i(\mu) := \frac{1}{\lambda_i - \mu} \qquad (i = 1, 2, \dots, n).$$
   因此，带位移的反幂法 $x_{k+1} = c_k (A - \mu I)^{-1} x_k$ 实质上就是对矩阵 $B(\mu)$ 执行标准幂迭代。

2. **收敛到 $v_2$ 的充要条件**：根据第 1 问的幂迭代收敛定理，只要初始向量满足 $x_0^\top v_2 \neq 0$，且 $\eta_2(\mu)$ 成为 $B(\mu)$ **唯一模最大**的特征值，迭代序列就必收敛于 $\pm v_2$。即要求：
   $$\left|\frac{1}{\lambda_2 - \mu}\right| > \left|\frac{1}{\lambda_i - \mu}\right| \quad (\forall i \neq 2) \iff |\lambda_2 - \mu| < \min_{i \neq 2} |\lambda_i - \mu| \quad (\text{且 } \mu \neq \lambda_2).$$
   **几何解释（实轴最近邻区间）**：将所有特征值按实数值从小到大标在实数轴上，记 $\lambda_2$ 左侧紧邻的特征值为 $\lambda_L$（若存在）、右侧紧邻的特征值为 $\lambda_R$（若存在），则参数 $\mu$ 必须严格落在以 $\lambda_2$ 为中心、以左右中点为端点的开区间内（挖去点 $\lambda_2$）：
   $$\mu \in \left(\frac{\lambda_L + \lambda_2}{2},\; \frac{\lambda_2 + \lambda_R}{2}\right) \setminus \{\lambda_2\}$$
   （若 $\lambda_2$ 是最小或最大实特征值，则相应一侧可延拓至 $-\infty$ 或 $+\infty$）。

3. **收敛速度与数值权衡**：在此区间内，收敛速率由衰减因子
   $$\gamma(\mu) := \max_{i \neq 2} \frac{|\lambda_2 - \mu|}{|\lambda_i - \mu|} < 1$$
   控制。**$\mu$ 越接近 $\lambda_2$，$\gamma(\mu)$ 越小，收敛越快**（特别地，当 $\mu$ 非常贴近 $\lambda_2$ 时只需极少步数即可达到机器精度）；但同时需要注意，$\mu$ 过于贴近 $\lambda_2$ 会使线性方程组 $(A - \mu I)y_{k+1} = x_k$ 的条件数 $\kappa_2(A - \mu I) = \frac{\max_i |\lambda_i - \mu|}{\min_i |\lambda_i - \mu|}$ 变大，实现时须避免 $\mu = \lambda_2$ 导致矩阵奇异并监控特征残差 $\|Ax_k - \mu_k x_k\|_2$。 $\blacksquare$
:::

::: variant [期末高频变式] 问题 #3 如果改一改怎么考？
1. **改问 Rayleigh 商的误差阶**：若已知 $\|x_k - (\pm v_1)\|_2 = O(|\lambda_2/\lambda_1|^k)$，求特征值估计 $\mu_k = R_A(x_k)$ 的收敛速率！**答案是平方加速**：$|\mu_k - \lambda_1| = O\bigl(|\lambda_2/\lambda_1|^{2k}\bigr)$！（因为对实对称阵，$R_A(x_k) - \lambda_1 = O(\sin^2\theta_k) = O(\|x_k \mp v_1\|_2^2)$，`L9(Fall) P13`！）
2. **改问“只知道近似区间、不知道精确 $\lambda_2$”时怎么自动选 $\mu$**：先用几次普通幂迭代求出 $v_1$，再在正交补 $v_1^\perp$ 里做几步投影幂迭代得到粗略的 $\tilde{v}_2$，然后把位移设成动态更新的 Rayleigh 商 $\mu_k = R_A(x_k)$——直接进化成局部**三次收敛**的 Rayleigh 商迭代！
:::

---

::: hw [Homework #5 · 问题 #4] 双最大模特征值（λ₁ = λ₂ 与 λ₁ = −λ₂）下的幂迭代行为 {#hw5-q4}
**原题**：如果矩阵 $A$ 的特征值的绝对值最大的恰有两个，分别是 $\lambda_1, \lambda_2$。
1. 如果 $\lambda_1 = \lambda_2$，幂迭代（power method）能找到某一个最大特征值对应的特征向量么？
2. 如果 $\lambda_1 = -\lambda_2$，不妨设 $\lambda_1 > 0$，幂迭代能找到 $\lambda_1$ 对应的特征向量么？

---

#### 直观破题
- **第 (1) 问（$\lambda_1 = \lambda_2$，同号双冠）**：把 $A^k x_0$ 提公因子 $\lambda_1^k$，此时 $v_1$ 和 $v_2$ 前面的倍数**完完全全同步增长**！其余 $|\lambda_i| < |\lambda_1|$ 的成分依然指数级死光，最后只剩下 $\alpha_1 v_1 + \alpha_2 v_2$。而**同一个特征值的两个特征向量的任意非零线性组合，依然是该特征值的特征向量**！所以（只要 $A$ 可对角化，且初值不在主特征空间正交补上）幂迭代**能**收敛到 $\lambda_1$ 的某一个特征向量——只不过具体落到这个二维特征平面里的哪个方向，完全由初值 $(\alpha_1, \alpha_2)$ 决定！（*满分加分项：如果 $A$ 不可对角化、在 $\lambda_1$ 处出现 $2\times 2$ Jordan 块呢？算一下 $J^k = \begin{pmatrix}\lambda_1^k & k\lambda_1^{k-1} \\ 0 & \lambda_1^k\end{pmatrix}$，右上角多乘了一个 $k$，反而以 $O(1/k)$ 的慢速照样收敛到唯一的真正特征向量 $v_1$！*）
- **第 (2) 问（$\lambda_1 = -\lambda_2 > 0$，异号双冠）**：同样提公因子 $\lambda_1^k$，但 $\lambda_2 / \lambda_1 = -1$！于是剩下的主项变成 $\alpha_1 v_1 + (-1)^k \alpha_2 v_2$：
  - **偶数步 $k = 2m$**：趋向 $\alpha_1 v_1 + \alpha_2 v_2$；
  - **奇数步 $k = 2m+1$**：趋向 $\alpha_1 v_1 - \alpha_2 v_2$！
  只要 $\alpha_1 \neq 0$ 且 $\alpha_2 \neq 0$（对一般随机初值以概率 1 成立），序列就会在两个不同方向之间**永不休止地左右来回震荡**，绝不会收敛到 $v_1$！

---

#### 满分严谨解答

设 $A \in \mathbb{R}^{n\times n}$ 的特征值按模长排列满足 $|\lambda_1| = |\lambda_2| > |\lambda_3| \ge \dots \ge |\lambda_n|$。我们首先在标准的可对角化情形（含所有实对称矩阵）下给出完整分析，并对不可对角化的 Jordan 块情形作补充说明。

**第 1 问解答（$\lambda_1 = \lambda_2 \neq 0$）：一般情形下“能”找到 $\lambda_1$ 对应的某一个特征向量。**

1. **情形 A：$A$ 可对角化（几何重数为 2）**
   设 $v_1, v_2, \dots, v_n$ 是 $A$ 的一组特征向量基，其中 $Av_1 = \lambda_1 v_1$、$Av_2 = \lambda_1 v_2$。将初值展开为
   $$x_0 = \alpha_1 v_1 + \alpha_2 v_2 + \sum_{i=3}^n \alpha_i v_i.$$
   经过 $k$ 步迭代，未经归一化的向量为：
   $$A^k x_0 = \lambda_1^k \left( \alpha_1 v_1 + \alpha_2 v_2 + \sum_{i=3}^n \alpha_i \left(\frac{\lambda_i}{\lambda_1}\right)^k v_i \right).$$
   - 若初始向量在 $\lambda_1$-特征子空间上的分量非零（即 $\alpha_1, \alpha_2$ 不全为 $0$，记 $w := \alpha_1 v_1 + \alpha_2 v_2 \neq 0$）：
     由于对所有 $i \ge 3$ 有 $|\lambda_i / \lambda_1| < 1$，当 $k \to \infty$ 时尾部误差 $\sum_{i=3}^n \alpha_i (\lambda_i/\lambda_1)^k v_i \to 0$。因此归一化迭代向量 $x_k = \frac{A^k x_0}{\|A^k x_0\|_2}$ 满足
     $$\min_{\pm} \left\| x_k - \left(\pm \frac{w}{\|w\|_2}\right) \right\|_2 = O\!\left(\left|\frac{\lambda_3}{\lambda_1}\right|^k\right) \to 0.$$
     验证 $w$ 是 $\lambda_1$ 的特征向量：$Aw = \alpha_1 Av_1 + \alpha_2 Av_2 = \lambda_1(\alpha_1 v_1 + \alpha_2 v_2) = \lambda_1 w$。故幂迭代**能够收敛**到 $\lambda_1$ 对应的某一个特征向量（方向为 $\pm w/\|w\|_2$，具体方向取决于初值比例 $\alpha_1:\alpha_2$）。
   - *(退化特例：仅当极其巧合地取到 $\alpha_1 = \alpha_2 = 0$ 时，精确算术下不会收敛到 $\lambda_1$ 的特征向量。)*

2. **情形 B（补充严谨性）：$A$ 在 $\lambda_1$ 处不可对角化（存在 $2 \times 2$ Jordan 块）**
   设 $Av_1 = \lambda_1 v_1$，广义特征向量满足 $Av_2 = \lambda_1 v_2 + v_1$。归纳可得 $A^k v_2 = \lambda_1^k v_2 + k \lambda_1^{k-1} v_1$。于是：
   $$A^k x_0 = k \lambda_1^{k-1} \left( \alpha_2 v_1 + \frac{\lambda_1}{k}(\alpha_1 v_1 + \alpha_2 v_2) + \frac{\lambda_1}{k} \sum_{i=3}^n \alpha_i \left(\frac{\lambda_i}{\lambda_1}\right)^k v_i \right).$$
   只要 $\alpha_2 \neq 0$，归一化后 $x_k$ 的方向依然收敛于 $\pm v_1 / \|v_1\|_2$（只是收敛速率从指数退化为缓慢的次线性 $O(1/k)$）；若 $\alpha_2 = 0$ 且 $\alpha_1 \neq 0$ 则直接以指数速率收敛于 $\pm v_1 / \|v_1\|_2$。综上，**在几乎所有初值下，幂迭代都能找到 $\lambda_1$ 对应的一个特征向量**。

---

**第 2 问解答（$\lambda_1 = -\lambda_2 > 0$）：一般情形下“不能”收敛到 $\lambda_1$ 对应的特征向量。**

因为 $\lambda_1 \neq \lambda_2$，它们各自的特征向量 $v_1$（对应 $+\lambda_1$）与 $v_2$（对应 $-\lambda_1$）必然线性无关。设 $A$ 可对角化（若其他特征值有 Jordan 块，因为 $|\lambda_i| < \lambda_1$ 且 $k^p |\lambda_i/\lambda_1|^k \to 0$，结论完全不变），将初值展开为
$$x_0 = \alpha_1 v_1 + \alpha_2 v_2 + \sum_{i=3}^n \alpha_i v_i.$$
经过 $k$ 步后，因为 $\lambda_2 = -\lambda_1$：
$$A^k x_0 = \lambda_1^k \left( \alpha_1 v_1 + (-1)^k \alpha_2 v_2 + \sum_{i=3}^n \alpha_i \left(\frac{\lambda_i}{\lambda_1}\right)^k v_i \right).$$
当 $k \to \infty$ 时，余项 $\sum_{i=3}^n \alpha_i (\lambda_i/\lambda_1)^k v_i \to 0$，从而分奇偶步呈现截然不同的极限：
- **偶数步（$k = 2m \to \infty$）**：
  $$x_{2m} \longrightarrow u_{\mathrm{even}} := \frac{\alpha_1 v_1 + \alpha_2 v_2}{\|\alpha_1 v_1 + \alpha_2 v_2\|_2};$$
- **奇数步（$k = 2m+1 \to \infty$）**：
  $$x_{2m+1} \longrightarrow u_{\mathrm{odd}} := \frac{\alpha_1 v_1 - \alpha_2 v_2}{\|\alpha_1 v_1 - \alpha_2 v_2\|_2}.$$

考察一般初始向量（满足 $\alpha_1 \neq 0$ 且 $\alpha_2 \neq 0$）：
1. **不收敛（周期为 2 的震荡）**：因 $v_1, v_2$ 线性无关且 $\alpha_1, \alpha_2 \neq 0$，向量 $\alpha_1 v_1 + \alpha_2 v_2$ 与 $\alpha_1 v_1 - \alpha_2 v_2$ 既不相等也不共线，故 $u_{\mathrm{even}} \neq \pm u_{\mathrm{odd}}$，迭代序列在两个方向间永久来回震荡，不收敛。
2. **两个子列极限也都不是特征向量**：$A(\alpha_1 v_1 \pm \alpha_2 v_2) = \lambda_1 (\alpha_1 v_1 \mp \alpha_2 v_2)$ 与自身不共线！
3. **特例说明**：只有当初始向量恰好满足 $\alpha_2 = 0$ 且 $\alpha_1 \neq 0$（几乎不可能靠随机初始化碰上，且在浮点误差下也会立刻激发出 $v_2$ 分量）时，才会收敛到 $v_1$。

**最简数值反例**（课件 `L7 P28`）：取 $A = \mathrm{diag}(2, -2)$、初值 $x_0 = \frac{1}{\sqrt{2}}(1, 1)^\top$，则
$$x_0 = \frac{1}{\sqrt{2}}(1, 1)^\top,\quad x_1 = \frac{1}{\sqrt{2}}(1, -1)^\top,\quad x_2 = \frac{1}{\sqrt{2}}(1, 1)^\top,\;\dots$$
永远在 $(1,1)^\top$ 与 $(1,-1)^\top$ 间震荡，永远找不到 $e_1$！

*(加分补救方案：如果真的遇到了 $\lambda_1 = -\lambda_2 > 0$，有两种立刻破局的方法——① **矩阵平移**：对 $A + \sigma I$（取任意 $\sigma > 0$）做幂迭代，特征值变为 $\lambda_1 + \sigma$ 与 $-\lambda_1 + \sigma$，前者绝对值严格胜出，立刻收敛到 $v_1$！② **奇偶相加**：由 $A^k x_0 \approx \lambda_1^k (\alpha_1 v_1 + (-1)^k \alpha_2 v_2)$，将相邻两步线性组合 $A^{2m} x_0 + \lambda_1^{-1} A^{2m+1} x_0 \approx 2\lambda_1^{2m} \alpha_1 v_1$ 即可直接提取 $v_1$！)* $\blacksquare$
:::

::: variant [期末高频变式] 问题 #4 如果改一改怎么考？
1. **改问共轭复特征值对 $\lambda_{1,2} = r e^{\pm i\theta}$（$\theta \notin \pi\mathbb{Z}$）**：实矩阵 $A$ 若有一对模最大的共轭复特征值（例如 $2\times 2$ 旋转矩阵），每次乘 $A$ 向量就在对应的实二维不变平面内旋转角度 $\theta$，同样**永不收敛**，且不会像 $\lambda_1 = -\lambda_2$ 那样仅在两个方向间震荡，而是在椭圆上不断旋转！
2. **联系第六模块（随机游走）**：为什么二分图的普通随机游走不收敛、必须改成 Lazy Random Walk $P = \frac{1}{2}I + \frac{1}{2}D^{-1}A$？正是因为二分图邻接谱对称，转移矩阵同时拥有 $\lambda_1 = +1$ 与 $\lambda_n = -1$ 这一对异号双主特征值！加上 $\frac{1}{2}I$ 本质上就是上面刚讲的**平移破局大法**！
:::

---

<div class="part-label">PART 3 · 奇异值分解（SVD）：任意矩阵的几何本质、低秩逼近与 PCA</div>

## 4.5 SVD 的构造性证明与几何直觉 <Src p="L8 P3–17" />

实对称矩阵的世界无比美好，但现实中的数据表（用户–电影评分、基因–样本矩阵、超定最小二乘矩阵）几乎全是**既非方阵也不对称**的 $A \in \mathbb{R}^{m\times n}$ <Src p="L8 P4" />。还能找到像谱分解那样清晰的正交主轴吗？

答案是肯定的，而且核心钥匙藏在一个极其聪明的“借桥术”里：**虽然 $A$ 不对称，但 $A^\top A \in \mathbb{R}^{n\times n}$ 和 $A A^\top \in \mathbb{R}^{m\times m}$ 永远是实对称半正定矩阵！** <Src p="L8 P5, P7" />

::: def 奇异值分解定理（Singular Value Decomposition, SVD） @L8 P6, P14
对任意实矩阵 $A \in \mathbb{R}^{m\times n}$（令 $p = \min(m, n)$，$r = \mathrm{rank}(A)$），都存在正交矩阵 $U \in \mathbb{R}^{m\times m}$、$V \in \mathbb{R}^{n\times n}$ 以及对角块非负矩阵 $\Sigma \in \mathbb{R}^{m\times n}$，使得
$$A = U \Sigma V^\top, \qquad \sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_p \ge 0,$$
其中 $\sigma_1, \dots, \sigma_p$ 称为 $A$ 的**奇异值**<span class="en">Singular Values</span>，$U$ 和 $V$ 的列分别称为**左、右奇异向量**<span class="en">Left / Right Singular Vectors</span>。
只保留非零奇异值，即得**紧致 SVD** 与**秩一展开**<span class="en">Rank-1 Expansion</span>：
$$A = U_r \Sigma_r V_r^\top = \sum_{i=1}^r \sigma_i u_i v_i^\top.$$
:::

### 4.5.1 SVD 存在性的四步构造证明（考试必背脉络） <Src p="L8 P7–13" />

1. **$A^\top A$ 与 $AA^\top$ 共享完全相同的正特征值（含重数）**<Src p="L8 P8–9" />：
   - 若 $AA^\top u = \lambda u$（$\lambda > 0, u \neq 0$），两边左乘 $A^\top$ 得 $A^\top A (A^\top u) = \lambda (A^\top u)$，且 $A^\top u \neq 0$（否则 $0 = A(A^\top u) = \lambda u$ 矛盾）；
   - 反过来，若 $A^\top A v = \lambda v$（$\lambda > 0, v \neq 0$），同理得 $AA^\top(Av) = \lambda(Av)$ 且 $Av \neq 0$；
   - 映射 $v \mapsto Av$ 与 $u \mapsto A^\top u$ 在两侧 $\lambda$-特征空间上的复合均等于 $\lambda I$，构成线性同构，故重数严格相同！
2. **由右奇异向量构造左奇异向量**<Src p="L8 P10–11" />：
   对 $A^\top A \succeq 0$ 做谱分解，取其全部正特征值 $\sigma_1^2 \ge \dots \ge \sigma_r^2 > 0$（$r = \mathrm{rank}(A^\top A) = \mathrm{rank}(A)$）对应的标准正交特征向量 $v_1, \dots, v_r$。定义
   $$u_i := \frac{A v_i}{\sigma_i} \qquad (1 \le i \le r).$$
   立刻得到刻画 SVD 本质的**成对映射关系**：
   $$A v_i = \sigma_i u_i, \qquad A^\top u_i = \sigma_i v_i.$$
   验证 $u_1, \dots, u_r$ 自动构成 $\mathbb{R}^m$ 的标准正交组：
   $$u_i^\top u_j = \frac{v_i^\top A^\top A v_j}{\sigma_i \sigma_j} = \frac{\sigma_j^2}{\sigma_i \sigma_j} v_i^\top v_j = \delta_{ij}.$$
3. **补全零空间与正交补**<Src p="L8 P12" />：
   因为 $A^\top A v = 0 \iff \|Av\|_2^2 = v^\top A^\top A v = 0 \iff Av = 0$，所以 $\ker(A^\top A) = \ker(A)$。取 $v_{r+1}, \dots, v_n$ 为 $\ker(A)$ 的标准正交基；将 $u_1, \dots, u_r$ 扩充为 $\mathbb{R}^m$ 的标准正交基 $u_1, \dots, u_m$。（*切记：当 $\sigma_i = 0$ 时绝不能写 $u_i = Av_i/\sigma_i$；且对宽矩阵如 $A = (2, 0) \in \mathbb{R}^{1\times 2}$，虽然仅列出一个奇异值 $\sigma_1 = 2 > 0$，但 $\ker(A) = \mathrm{span}\{(0,1)^\top\} \neq \{0\}$！*）
4. **拼装收尾**<Src p="L8 P13" />：
   令 $U = [u_1, \dots, u_m],\; V = [v_1, \dots, v_n]$，因 $Av_i = \sigma_i u_i$（$i\le r$）且 $Av_i = 0$（$i>r$），即有 $AV = U\Sigma \implies A = U\Sigma V^\top$。 $\blacksquare$

### 4.5.2 SVD 的几何本质：旋转 → 沿轴伸缩 → 再旋转 <Src p="L8 P16–17" />

把 $Ax = U \Sigma (V^\top x)$ 拆成三帧慢动作来看，任何矩阵的几何动作立刻一目了然：
1. **$V^\top$（刚体正交旋转/反射）**：把输入空间里的右奇异向量正交基 $v_1, v_2$ 旋转对齐到标准坐标轴 $e_1, e_2$，单位圆还是单位圆，直角还是直角；
2. **$\Sigma$（沿坐标轴纯伸缩）**：把 $e_1$ 拉长 $\sigma_1$ 倍、把 $e_2$ 缩放 $\sigma_2$ 倍，单位圆平滑变形成水平椭圆（若 $\sigma_2 = 0$ 则压扁降维成线段）；
3. **$U$（刚体正交旋转/反射）**：将椭圆连同两根正交主轴一起旋转到输出空间的最终方向 $\sigma_1 u_1, \sigma_2 u_2$。

看下面这支 **10 秒 Manim 微动画**，把这三步连续变形刻进脑海！

<ManimPlayer
  src="/media/m4/m4-svd-geometry.mp4"
  poster="/media/m4/m4-svd-geometry-poster.jpg"
  title="SVD 的几何本质：单位圆与正交基经 Vᵀ 旋转 → Σ 沿主轴伸缩 → U 旋转输出"
  caption="注意直角标记在整个三步变换中始终保持 90°：正交矩阵 Vᵀ 与 U 只改变方向、绝不改长度，唯有对角矩阵 Σ 负责主轴伸缩（σ₁ = 2.10, σ₂ = 0.70）。"
/>

<Fig src="/img/m4/l08-p16-svd-geom.jpg" cap="原课件 SVD 几何分解示意图：正交矩阵保持长度与角度（可能含反射），唯有 Σ 改变长度并可能降维" p="L8 P16" size="md" />

接下来亲手在交互实验室里切换**对称正定、对称含负特征值、非对称剪切反例、秩 1 矩阵**，以及第二页的**截断 SVD 压缩与 Stable Rank**，直击下面的三道作业母题！

<M4SvdLab />

::: hw [Homework #5 · 问题 #1] 实对称矩阵的奇异值与特征值关系及一般矩阵反例 {#hw5-q1}
**原题**：对于实数对称矩阵，请找出奇异值与特征值的关系。这样的关系对于一般的矩阵成立吗？

---

#### 直观破题
- **实对称矩阵**：$A^\top = A$，所以 $A^\top A = A^2$！如果 $A$ 的特征值是 $\lambda_1, \dots, \lambda_n$，那么 $A^2$ 的特征值就是 $\lambda_1^2, \dots, \lambda_n^2$，再开非负平方根立刻得到 $\sigma_i = \sqrt{\lambda_i^2} = |\lambda_i|$！几何上也非常直观：实对称矩阵的输入主轴和输出主轴是同一组正交基，只不过负特征值把方向翻了个个儿，而奇异值只管“拉伸倍率（非负）”，把负号吸收到左奇异向量 $u_i = \mathrm{sgn}(\lambda_i) v_i$ 里去了！
- **一般矩阵**：**不成立**！为什么？因为一般矩阵甚至可能有复特征值，或者虽然特征值全是 $1$，却因为**剪切**<span class="en">Shear</span>作用把单位圆斜着拉得很长！最干净的两个反例：上三角剪切阵 $\begin{pmatrix}1 & 2 \\ 0 & 1\end{pmatrix}$ 或幂零阵 $\begin{pmatrix}0 & 1 \\ 0 & 0\end{pmatrix}$。

---

#### 满分严谨解答

**第一部分：实对称矩阵的奇异值恰好等于其特征值的绝对值（含重数，按降序重排）。**

设 $A \in \mathbb{R}^{n\times n}$ 为实对称矩阵（$A^\top = A$）。由实对称矩阵的谱定理，存在正交矩阵 $V = [v_1, \dots, v_n]$ 与实对角矩阵 $\Lambda = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$，使得
$$A = V \Lambda V^\top.$$
将特征值按绝对值降序重排，不妨设 $|\lambda_1| \ge |\lambda_2| \ge \dots \ge |\lambda_n|$。考察半正定矩阵 $A^\top A$：
$$A^\top A = A^2 = (V \Lambda V^\top)(V \Lambda V^\top) = V \Lambda^2 V^\top = V \,\mathrm{diag}(\lambda_1^2, \lambda_2^2, \dots, \lambda_n^2)\, V^\top.$$
由于 $V$ 为正交矩阵，$A^\top A$ 的全部特征值（计入重数）恰好为 $\lambda_1^2 \ge \lambda_2^2 \ge \dots \ge \lambda_n^2 \ge 0$。根据奇异值的定义 $\sigma_i(A) := \sqrt{\lambda_i(A^\top A)}$，立即得到：
$$\sigma_i(A) = \sqrt{\lambda_i^2} = |\lambda_i(A)| \qquad (i = 1, 2, \dots, n).$$
*(附注：从 SVD 显式构造也能直接看出，定义符号对角阵 $S = \mathrm{diag}(s_1, \dots, s_n)$，其中当 $\lambda_i \ge 0$ 时取 $s_i = 1$、当 $\lambda_i < 0$ 时取 $s_i = -1$，令 $U := VS$（仍为正交矩阵）、$\Sigma := \mathrm{diag}(|\lambda_1|, \dots, |\lambda_n|)$，则 $A = (VS)\Sigma V^\top = U\Sigma V^\top$ 就是 $A$ 的一个合法 SVD！)*

---

**第二部分：该关系对于一般矩阵不成立（给出反例严格证伪）。**

对一般方阵（更不必说连特征值都没有定义的非方阵），奇异值与特征值绝对值**一般不相等**。以下给出两个极简反例：

- **反例 1（非零幂零阵，计算最简）**：取 $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$。
  - **特征值**：特征多项式 $\det(tI - A) = t^2 = 0$，故特征值为 $\lambda_1 = \lambda_2 = 0$，绝对值全为 $0$。
  - **奇异值**：$A^\top A = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$，特征值为 $1, 0$，故奇异值为 $\sigma_1 = 1,\; \sigma_2 = 0$。
  显然 $\{\sigma_1, \sigma_2\} = \{1, 0\} \neq \{0, 0\} = \{|\lambda_1|, |\lambda_2|\}$！

- **反例 2（可逆上三角剪切阵，展示特征值全为 $1$ 时仍失效）**：取 $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$。
  - **特征值**：上三角阵对角元即为特征值，$\lambda_1 = \lambda_2 = 1$，故 $|\lambda_1| = |\lambda_2| = 1$。
  - **奇异值**：$A^\top A = \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix}$，其特征多项式为 $t^2 - 6t + 1 = 0$，解得特征值 $3 \pm 2\sqrt{2}$，故
    $$\sigma_1 = \sqrt{3 + 2\sqrt{2}} = \sqrt{2} + 1 \approx 2.414, \qquad \sigma_2 = \sqrt{3 - 2\sqrt{2}} = \sqrt{2} - 1 \approx 0.414.$$
  显然 $\sigma_1 > |\lambda_1| = |\lambda_2| > \sigma_2$。

*(延伸说明：对任意方阵虽然不满足 $\sigma_i = |\lambda_i|$，但仍满足弱一些的通用关系——① $\sigma_n \le |\lambda_i| \le \sigma_1$，即谱半径 $\rho(A) \le \|A\|_2 = \sigma_1$；② $\prod_{i=1}^n \sigma_i = |\det(A)| = \prod_{i=1}^n |\lambda_i|$；③ **正规矩阵**<span class="en">Normal Matrix</span>（满足 $A^\top A = AA^\top$，包括实对称、反对称与正交矩阵）在复数域可酉对角化，同样满足 $\sigma_i = |\lambda_i|$！)* $\blacksquare$
:::

::: variant [期末高频变式] 问题 #1 如果改一改怎么考？
1. **改问正交矩阵 / 反对称矩阵**：实反对称矩阵（$A^\top = -A$）满足 $A^\top A = -A^2 = AA^\top$，是正规矩阵！它的非零特征值成对为 $\pm i\omega$，奇异值仍等于 $|\pm i\omega| = |\omega|$（重数成对出现）！
2. **改问 Weyl / 谱半径不等式**：证明对任意方阵 $A$ 都有 $\rho(A) \le \sigma_1(A)$ 且 $\sum_{i=1}^n |\lambda_i|^2 \le \sum_{i=1}^n \sigma_i^2 = \|A\|_F^2$（Schur 不等式，取等号当且仅当 $A$ 是正规矩阵！）。
:::

---

## 4.6 算子范数、条件数、伪逆与 Stable Rank <Src p="L8 P18–21, P34–36" />

SVD 把矩阵的所有度量性质统一成了一张极其清晰的公式表 <Src p="L8 P18–21, P34–35" />：

| 度量 / 概念 | SVD 表达式 | 几何与数值含义 |
|---|---|---|
| 算子 2-范数 $\|A\|_2$ | $\sigma_1 = \sqrt{\lambda_{\max}(A^\top A)}$ | 单位球被拉伸的最大半轴长度（`L8 P18`） |
| Frobenius 范数 $\|A\|_F$ | $\sqrt{\sum_{i=1}^r \sigma_i^2}$ | 全部主轴伸缩平方的总能量 |
| 2-范数条件数 $\kappa_2(A)$ | $\sigma_1 / \sigma_n$（满列秩 $m\ge n$） | 最长轴与最短轴的扁平比；$\sigma_n$ 极小时逆向恢复剧烈放大误差（`L8 P19`） |
| 第 $k$ 奇异值极值刻画 | $\sigma_k = \max_{\dim S = k}\min_{x\in S, \|x\|_2=1} \|Ax\|_2$ | Courant–Fischer 应用于 $A^\top A$（`L8 P21`） |
| Moore–Penrose 伪逆 $A^+$ | $V \Sigma^+ U^\top = \sum_{i=1}^r \frac{1}{\sigma_i} v_i u_i^\top$ | 对超定、欠定、秩亏问题，$x^* = A^+ b$ 统一给出最小 2-范数的最小二乘解（`L8 P34–35`） |

::: prin [拉格朗日乘数法视角] 为什么最大拉伸方向自动满足 $A^\top A x = \lambda x$？ @L8 P36
求 $\max_{x \in \mathbb{R}^n} x^\top A^\top A x$ 约束于 $x^\top x = 1$，构造拉格朗日函数 $\mathcal{L}(x, \lambda) = x^\top A^\top A x - \lambda(x^\top x - 1)$。令梯度 $\nabla_x \mathcal{L} = 2 A^\top A x - 2\lambda x = 0$，一阶必要条件竟然就是 $A^\top A x = \lambda x$！优化视角与谱分解视角在此完美合流。
:::

现在来拿下另一道极具数值直觉的作业大题——**Stable Rank（稳定秩）**！为什么普通矩阵的秩 $\mathrm{rank}(A)$ 在有噪声的数值计算里很“脆”？因为哪怕一个秩-1 矩阵加上 $10^{-12} I$，它的秩瞬间从 $1$ 暴涨到 $n$！而把 $\sum \sigma_i^2$ 除以 $\sigma_1^2$ 得到的 Stable Rank，对微小噪声几乎免疫，还能平滑地刻画“矩阵里到底有几个真正有分量的奇异方向”。

::: hw [Homework #4 · 问题 #9] Stable Rank 的四个基本性质与秩上界 {#hw4-q9}
**原题**：一般来说，一个矩阵的秩是不连续的。事实上，可逆矩阵的集合在实数矩阵里面是一个稠密集。这就意味着，一个非满秩的矩阵，可以通过一个任意小的扰动使其变得满秩。这里研究一个相对更稳定的秩的定义，这样的稳定性让 Stable rank 作为 rank 的一个替代量在低秩矩阵近似的研究中得到广泛应用。

一个实矩阵 $A \in \mathbb{R}^{n\times n}$（非零矩阵）的 stable rank 定义为
$$\mathrm{STABLE\text{-}RANK}(A) \equiv \frac{\|A\|_F^2}{\|A\|_2^2}.$$
1. 当矩阵 $A$ 的列向量都等于 $\vec{v} \in \mathbb{R}^n \setminus \{\vec{0}\}$ 时，证明 $\mathrm{STABLE\text{-}RANK}(A) = 1$。
2. 当矩阵 $A$ 的列向量是 orthonormal（标准正交）时，证明 $\mathrm{STABLE\text{-}RANK}(A) = n$。
3. 更一般的，证明 $1 \le \mathrm{STABLE\text{-}RANK}(A) \le n$。
4. 证明 $\mathrm{STABLE\text{-}RANK}(A) \le \mathrm{RANK}(A)$。

---

#### 直观破题
一看到 $\|A\|_F^2$ 和 $\|A\|_2^2$，立刻把它们翻译成**奇异值语言**！
$$\|A\|_F^2 = \sum_{i=1}^r \sigma_i^2, \qquad \|A\|_2^2 = \sigma_1^2 \quad (r = \mathrm{rank}(A)),$$
于是瞬间得到“降维打击”恒等式：
$$\mathrm{STABLE\text{-}RANK}(A) = \frac{\sigma_1^2 + \sigma_2^2 + \dots + \sigma_r^2}{\sigma_1^2} = 1 + \left(\frac{\sigma_2}{\sigma_1}\right)^2 + \dots + \left(\frac{\sigma_r}{\sigma_1}\right)^2.$$
盯着这个式子看 1 秒钟，四道小问全部不攻自破：
- 每一项 $\sigma_i^2 / \sigma_1^2$ 都在 $[0, 1]$ 之间，总共只有 $r = \mathrm{rank}(A)$ 项，第一项是 $1$，所以 $1 \le \mathrm{STABLE\text{-}RANK}(A) \le r \le n$！
- 第 1 问所有列相同，是秩-1 矩阵（只有一个非零奇异值），当然等于 $1$；也可以直接手算 $\|A\|_F^2$ 和 $\|A\|_2^2$ 验证！
- 第 2 问列标准正交即 $A$ 为正交方阵，所有奇异值全为 $1$，当然等于 $n$！

---

#### 满分严谨解答

设非零实矩阵 $A \in \mathbb{R}^{n\times n}$ 的秩为 $r = \mathrm{rank}(A) \ge 1$，奇异值为 $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0 = \sigma_{r+1} = \dots = \sigma_n$。由 SVD 与正交不变性（`L8 P18, P23`），有：
$$\|A\|_2 = \sigma_1 > 0, \qquad \|A\|_F^2 = \mathrm{tr}(A^\top A) = \sum_{i=1}^n \sigma_i^2 = \sum_{i=1}^r \sigma_i^2.$$

---

**第 1 问证明（所有列均为 $\vec{v} \neq \vec{0}$ 时 $\mathrm{STABLE\text{-}RANK}(A) = 1$）：**

此时矩阵可写成秩一外积 $A = [\vec{v}, \vec{v}, \dots, \vec{v}] = \vec{v}\mathbf{1}^\top$，其中 $\mathbf{1} = (1, \dots, 1)^\top \in \mathbb{R}^n$。
- **计算 $\|A\|_F^2$**：矩阵 $n$ 列的 2-范数平方之和为
  $$\|A\|_F^2 = \sum_{j=1}^n \|\vec{v}\|_2^2 = n \|\vec{v}\|_2^2.$$
- **计算 $\|A\|_2^2$**：对任意单位向量 $x \in \mathbb{R}^n$（$\|x\|_2 = 1$），有 $Ax = \vec{v}(\mathbf{1}^\top x)$。由 Cauchy–Schwarz 不等式，
  $$\|Ax\|_2^2 = \|\vec{v}\|_2^2 \, (\mathbf{1}^\top x)^2 \le \|\vec{v}\|_2^2 \, \|\mathbf{1}\|_2^2 \|x\|_2^2 = n \|\vec{v}\|_2^2.$$
  当取单位向量 $x = \frac{1}{\sqrt{n}}\mathbf{1}$ 时等号成立，故 $\|A\|_2^2 = \max_{\|x\|_2=1} \|Ax\|_2^2 = n \|\vec{v}\|_2^2$。

两者相除即得：
$$\mathrm{STABLE\text{-}RANK}(A) = \frac{\|A\|_F^2}{\|A\|_2^2} = \frac{n \|\vec{v}\|_2^2}{n \|\vec{v}\|_2^2} = 1. \quad \blacksquare$$

---

**第 2 问证明（列向量标准正交时 $\mathrm{STABLE\text{-}RANK}(A) = n$）：**

设 $A = [a_1, \dots, a_n]$ 的列向量两两正交且为单位向量，则 $A^\top A = I_n$（即 $A$ 为正交矩阵）。
- **计算 $\|A\|_F^2$**：
  $$\|A\|_F^2 = \sum_{j=1}^n \|a_j\|_2^2 = \sum_{j=1}^n 1 = n.$$
- **计算 $\|A\|_2^2$**：对任意 $x \in \mathbb{R}^n$，$\|Ax\|_2^2 = x^\top A^\top A x = x^\top x = \|x\|_2^2$，故
  $$\|A\|_2^2 = \max_{\|x\|_2=1} \|Ax\|_2^2 = 1.$$

两者相除即得：
$$\mathrm{STABLE\text{-}RANK}(A) = \frac{n}{1} = n. \quad \blacksquare$$

---

**第 3 问与第 4 问证明（统一证明 $1 \le \mathrm{STABLE\text{-}RANK}(A) \le \mathrm{RANK}(A) \le n$）：**

由 SVD 的奇异值表达式，因 $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$（其中 $r = \mathrm{rank}(A) \le n$），可得：
1. **下界 $\ge 1$**：由于其余项 $\sigma_2^2, \dots, \sigma_r^2 \ge 0$，有
   $$\|A\|_F^2 = \sigma_1^2 + \sum_{i=2}^r \sigma_i^2 \ge \sigma_1^2 = \|A\|_2^2 \implies \mathrm{STABLE\text{-}RANK}(A) = \frac{\|A\|_F^2}{\|A\|_2^2} \ge 1.$$
2. **秩上界 $\le \mathrm{rank}(A)$（第 4 问）**：由于对每个 $1 \le i \le r$ 均有 $\sigma_i^2 \le \sigma_1^2$，求和得
   $$\|A\|_F^2 = \sum_{i=1}^r \sigma_i^2 \le \sum_{i=1}^r \sigma_1^2 = r \cdot \sigma_1^2 = \mathrm{rank}(A) \cdot \|A\|_2^2.$$
   两边同除以 $\|A\|_2^2 = \sigma_1^2 > 0$，即证得第 4 问：
   $$\mathrm{STABLE\text{-}RANK}(A) = \frac{\|A\|_F^2}{\|A\|_2^2} \le \mathrm{rank}(A).$$
3. **维数上界 $\le n$（第 3 问右半边）**：因 $A \in \mathbb{R}^{n\times n}$ 必满足 $\mathrm{rank}(A) \le n$，立即承接上式得
   $$1 \le \mathrm{STABLE\text{-}RANK}(A) \le \mathrm{rank}(A) \le n.$$
   *(注：第 3 问也可不借助 SVD，直接由 $\|A\|_F^2 = \sum_{j=1}^n \|Ae_j\|_2^2 \le \sum_{j=1}^n \|A\|_2^2 \|e_j\|_2^2 = n \|A\|_2^2$ 得 $\le n$，由 $\|Ax\|_2 \le \|A\|_F \|x\|_2$（Cauchy–Schwarz）得 $\ge 1$；而第 4 问借助 SVD 一气呵成且给出取等条件：等号成立当且仅当所有非零奇异值全部相等 $\sigma_1 = \dots = \sigma_r$！)* $\blacksquare$
:::

::: variant [期末高频变式] 问题 #9 如果改一改怎么考？
1. **改问加微小噪声后的扰动稳定性**：设 $A$ 是秩-1 矩阵（$\|A\|_2 = 1$），对其加噪 $B = A + \varepsilon I_n$（$\varepsilon = 10^{-4}$）。虽然 $\mathrm{rank}(B)$ 从 $1$ 突变暴涨为 $n$，试算 $\mathrm{STABLE\text{-}RANK}(B)$！因为 $\sigma_1(B) = 1+\varepsilon$、其余 $n-1$ 个奇异值为 $\varepsilon$，所以 $\mathrm{STABLE\text{-}RANK}(B) = 1 + (n-1)\left(\frac{\varepsilon}{1+\varepsilon}\right)^2 \approx 1 + (n-1)\varepsilon^2$——几乎纹丝不动！这就是“Stable”的真正由来！
2. **改问长方阵 $A \in \mathbb{R}^{m\times n}$ 的上界**：完全同构，上界变为 $\mathrm{rank}(A) \le \min(m, n)$。
:::

---

## 4.7 Eckart–Young–Mirsky 最佳低秩逼近、PCA 与总体最小二乘 <Src p="L8 P22–32, P37" />

把矩阵拆成秩一积木之和 $A = \sum_{i=1}^r \sigma_i u_i v_i^\top$ 后，最诱人的想法莫过于**只留前 $k$ 块最重的积木**（截断 SVD）：
$$A_k := \sum_{i=1}^k \sigma_i u_i v_i^\top, \qquad \mathrm{rank}(A_k) = k.$$
它的截断误差美得令人屏息 <Src p="L8 P23" />：
$$\|A - A_k\|_2 = \sigma_{k+1}, \qquad \|A - A_k\|_F^2 = \sum_{i=k+1}^r \sigma_i^2.$$
并且，**Eckart–Young–Mirsky 定理**向我们打包票：在全世界所有秩不超过 $k$ 的矩阵 $B$ 里，无论你用 2-范数（看最坏方向误差）还是 Frobenius 范数（看总能量平方误差），**没有任何矩阵能比截断 SVD $A_k$ 更接近 $A$！**

::: def Eckart–Young–Mirsky 最佳低秩逼近定理 @L8 P24–26
设 $A \in \mathbb{R}^{m\times n}$ 的奇异值为 $\sigma_1 \ge \dots \ge \sigma_r > 0$，$1 \le k < r$，$A_k = \sum_{i=1}^k \sigma_i u_i v_i^\top$。则对任意满足 $\mathrm{rank}(B) \le k$ 的矩阵 $B \in \mathbb{R}^{m\times n}$，同时有：
$$\|A - B\|_2 \ge \|A - A_k\|_2 = \sigma_{k+1}, \qquad \|A - B\|_F \ge \|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}.$$
:::

**双范数满分证明（课堂核心 + 机动，全部掌握！）**<Src p="L8 P24–26" />：
- **2-范数最优性（维数核论证）**：取 $S = \mathrm{span}\{v_1, \dots, v_{k+1}\}$（维数 $k+1$）。因为 $\mathrm{rank}(B) \le k$，线性映射 $B|_S$ 的核空间维数至少为 $(k+1) - k = 1$，故必存在单位向量 $x = \sum_{i=1}^{k+1} \alpha_i v_i \in S$（$\sum \alpha_i^2 = 1$）满足 $Bx = 0$。于是：
  $$\|A - B\|_2^2 \ge \|(A - B)x\|_2^2 = \|Ax\|_2^2 = \sum_{i=1}^{k+1} \sigma_i^2 \alpha_i^2 \ge \sigma_{k+1}^2 \sum_{i=1}^{k+1} \alpha_i^2 = \sigma_{k+1}^2.$$
- **Frobenius 范数最优性（正交投影 + 迹界）**：令 $P$ 为到 $\mathrm{col}(B)$ 的正交投影矩阵（$P^\top = P = P^2$，$\mathrm{tr}(P) = \mathrm{rank}(P) \le k$）。因为 $(I-P)A$ 与 $PA - B$ 的每一列彼此正交，由勾股定理：
  $$\|A - B\|_F^2 = \|(I-P)A\|_F^2 + \|PA - B\|_F^2 \ge \|(I-P)A\|_F^2 = \|A\|_F^2 - \mathrm{tr}(P A A^\top) = \sum_{i=1}^r \sigma_i^2 (1 - \|P u_i\|_2^2).$$
  记 $p_i := \|P u_i\|_2^2$。由投影性质知 $0 \le p_i \le 1$，且 $\sum_{i=1}^r p_i = \sum_{i=1}^r u_i^\top P u_i \le \mathrm{tr}(P) \le k$。因为 $\sigma_1^2 \ge \dots \ge \sigma_r^2$，把总额至多为 $k$ 的权重 $p_i \in [0,1]$ 尽量全押在前 $k$ 项上时加权和最大，即 $\sum_{i=1}^r \sigma_i^2 p_i \le \sum_{i=1}^k \sigma_i^2$，代回即得 $\|A - B\|_F^2 \ge \sum_{i=k+1}^r \sigma_i^2 = \|A - A_k\|_F^2$！ $\blacksquare$

### 4.7.1 从最佳低秩逼近走向主成分分析（PCA） <Src p="L8 P27–32, P37" />

把 $N$ 个 $d$ 维样本按行排成**已中心化**（列均值为 0）的数据矩阵 $X \in \mathbb{R}^{N\times d}$，对其做 SVD：$X = U \Sigma V^\top$。样本协方差矩阵立刻化为：
$$C := \frac{1}{N-1} X^\top X = V \,\mathrm{diag}\!\left(\frac{\sigma_1^2}{N-1}, \dots, \frac{\sigma_r^2}{N-1}, 0, \dots, 0\right) V^\top.$$
因此，**主成分分析**<span class="en">Principal Component Analysis, PCA</span> 的前 $k$ 个主成分方向正是 $X$ 的前 $k$ 个右奇异向量 $V_k = [v_1, \dots, v_k]$；降维坐标 $T_k = X V_k$ 与正交投影重构 $X_k = T_k V_k^\top = X V_k V_k^\top$，**在数学上完完全全等价于 Eckart–Young–Mirsky 的最佳秩-$k$ 逼近！**

<FigGrid>
  <Fig src="/img/m4/l08-p29-pca-proj.jpg" cap="PCA 一维投影直觉：沿方差最大的主轴 e₁ 投影，重构误差最小（保留 80% 平方能量）" p="L8 P29" />
  <Fig src="/img/m4/l08-p32-svd-roadmap.jpg" cap="SVD 的两条核心主线：几何伸缩与条件数 vs 秩一截断与 PCA 压缩" p="L8 P32" />
</FigGrid>

<Fig src="/img/m4/l08-p30-pca-gene.jpg" cap="PCA 真实科学奇观：欧洲 28 个人群组（1,376 人）的基因前两个主成分旋转后竟几乎复现了欧洲地理地图（Novembre et al., Nature 2008）" p="L8 P30" size="md" />

::: warn [应用边界提醒] 两个高频概念坑 @L8 P28, P31, P37
1. **不做中心化就直接 SVD**：若数据均值远离原点，第一主奇异向量可能主要指向数据重心方向，而不是方差最大的波动方向！
2. **推荐系统缺失值 ≠ 补零套 Eckart–Young**：面对只观测到部分位置 $\Omega$ 的矩阵补全问题 $\min_{\mathrm{rank}(B)\le k} \sum_{(i,j)\in\Omega}(B_{ij}-A_{ij})^2$，**不能**简单把缺失评分填 $0$ 后做截断 SVD（那相当于强行假设用户给没看过的电影全打了 0 分）。
3. **不依赖数据的压缩**：除 SVD 外，高维欧氏空间还存在著名的 **Johnson–Lindenstrauss 引理**<Src p="L8 P37" />——只需将数据随机线性投影到 $k = O(\varepsilon^{-2} \log N)$ 维，就能以高概率近似保持全部 $N$ 个点之间的两两距离。
:::

现在，用刚证完的 Eckart–Young–Mirsky 定理，来解决一份极具工程美感的压轴大题——**总体最小二乘法（Total Least Squares）**！

<M4TlsVsOlsLab />

::: hw [Homework #4 · 问题 #4] 总体最小二乘（Total Least Squares）与 SVD 闭式解 {#hw4-q4}
**原题**：回顾最小二乘法，我们寻找 $x$ 来最小化 $\|Ax - b\|_2$。这本质上假设了矩阵 $A$ 是完全准确的，误差仅存在于向量 $b$ 中。但在实际应用中，如果测量矩阵 $A$ 同样含有噪声，总体最小二乘法<span class="en">Total Least Squares, TLS</span>是一种更为严谨的替代方案。它要求解：
$$\min_{E, r} \|[E, r]\|_F \qquad \text{s.t.}\quad (A + E)x = b + r$$
其中矩阵 $E \in \mathbb{R}^{m\times n}$ 为矩阵 $A$ 的扰动，$r \in \mathbb{R}^m$ 为 $b$ 的扰动。
1. 考虑扩展矩阵 $\tilde{A} = [A, b] \in \mathbb{R}^{m\times(n+1)}$，并定义扩展向量 $\tilde{x} = \begin{bmatrix} x \\ -1 \end{bmatrix}$。证明 TLS 问题等价于寻找一个秩（Rank）不超过 $n$ 的矩阵 $\tilde{B}$，使得 $\|\tilde{A} - \tilde{B}\|_F$ 最小化，且满足 $\tilde{B}\tilde{x} = \vec{0}$。
2. 假设 $m > n$，且 $\tilde{A}$ 的奇异值分解（SVD）为 $\tilde{A} = \sum_{i=1}^{n+1} \sigma_i u_i v_i^\top$。进一步假设 $\sigma_n > \sigma_{n+1} > 0$ 且右奇异向量 $v_{n+1}$ 的最后一个分量不为 $0$。请利用 Eckart–Young–Mirsky 定理推导未知向量 $x_{\mathrm{TLS}}$ 的闭式解（用 $v_{n+1}$ 的分量表达）。

---

#### 直观破题
想象平面上拟合一条直线 $y = kx$：
- **普通最小二乘（OLS）**认为横坐标 $A$ 百分百精确、只有纵坐标 $b$ 有误差，所以只最小化数据点到直线的**竖直距离**平方和；
- **总体最小二乘（TLS）**认为横纵坐标 $(A, b)$ 全都有测量误差，于是允许同时微调 $A \to A + E$、$b \to b + r$，把 $(A+E)x = b+r$ 移项改写成增广齐次方程 $[A+E,\; b+r]\begin{bmatrix}x\\-1\end{bmatrix} = 0$！
这意味着：**修改后的增广矩阵 $\tilde{B} := [A+E,\; b+r]$ 必须有一个非零零空间向量 $\tilde{x} = [x^\top, -1]^\top$，所以 $\tilde{B}$ 必然列秩亏（$\mathrm{rank}(\tilde{B}) \le n$）！**
反过来，既然要让总扰动 $\|\tilde{A} - \tilde{B}\|_F = \|[E, r]\|_F$ 最小，Eckart–Young–Mirsky 定理立刻拍板：**全宇宙离 $\tilde{A}$ 最近的秩-$n$ 矩阵，就是把最小奇异值 $\sigma_{n+1}$ 砍掉的截断 SVD $\tilde{B}^* = \tilde{A}_n$**！而 $\tilde{A}_n$ 唯一的单位零空间方向，正好就是刚被砍掉的那个右奇异向量 $v_{n+1}$！把 $v_{n+1}$ 缩放到最后一个分量为 $-1$，前面的 $n$ 个分量就是 $x_{\mathrm{TLS}}$！

---

#### 满分严谨解答

**第 1 问证明（TLS 与约束低秩矩阵逼近的双向等价性）：**

将原问题的等式约束 $(A + E)x = b + r$ 移项并写成增广分块矩阵乘积形式：
$$(A + E)x - (b + r) = \vec{0} \iff [A + E,\; b + r] \begin{bmatrix} x \\ -1 \end{bmatrix} = \vec{0}.$$
令 $\tilde{E} := [E, r] \in \mathbb{R}^{m\times(n+1)}$，并定义扰动后的增广矩阵 $\tilde{B} := \tilde{A} + \tilde{E} = [A + E,\; b + r] \in \mathbb{R}^{m\times(n+1)}$。显然：
$$\|\tilde{A} - \tilde{B}\|_F = \|-\tilde{E}\|_F = \|[E, r]\|_F.$$

下面证明两个优化问题的可行域与目标函数完全等价：
- **（$\Rightarrow$：原问题可行解 $\implies$ 低秩问题可行解）**
  若 $(E, r, x)$ 满足 $(A+E)x = b+r$，则令 $\tilde{B} = [A+E,\; b+r]$，有 $\tilde{B}\tilde{x} = \vec{0}$。由于 $\tilde{x} = \begin{bmatrix}x\\-1\end{bmatrix} \neq \vec{0}$，故 $\dim\ker(\tilde{B}) \ge 1$。由秩–零化度定理（$\tilde{B}$ 有 $n+1$ 列），必有
  $$\mathrm{rank}(\tilde{B}) = (n + 1) - \dim\ker(\tilde{B}) \le n,$$
  且目标值 $\|\tilde{A} - \tilde{B}\|_F = \|[E, r]\|_F$ 相同。
- **（$\Leftarrow$：低秩问题可行解 $\implies$ 原问题可行解）**
  反之，若 $\tilde{B} \in \mathbb{R}^{m\times(n+1)}$ 满足 $\mathrm{rank}(\tilde{B}) \le n$ 且存在形如 $\tilde{x} = \begin{bmatrix}x\\-1\end{bmatrix}$ 的向量使 $\tilde{B}\tilde{x} = \vec{0}$，则将差矩阵 $\tilde{B} - \tilde{A}$ 按列分块为前 $n$ 列与最后 $1$ 列，记作 $[E, r] := \tilde{B} - \tilde{A}$（即 $E \in \mathbb{R}^{m\times n},\; r \in \mathbb{R}^m$）。于是 $\tilde{B} = [A+E,\; b+r]$，且 $\tilde{B}\tilde{x} = \vec{0}$ 直接还原出 $(A+E)x = b+r$，目标值 $\|[E, r]\|_F = \|\tilde{A} - \tilde{B}\|_F$ 完全一致。

综上，TLS 问题与“求 $\tilde{B} \in \mathbb{R}^{m\times(n+1)}$ 使 $\mathrm{rank}(\tilde{B}) \le n$、$\tilde{B}\tilde{x} = \vec{0}$ 且最小化 $\|\tilde{A} - \tilde{B}\|_F$”完全等价。 $\blacksquare$

---

**第 2 问推导（利用 Eckart–Young–Mirsky 定理求 $x_{\mathrm{TLS}}$ 闭式解）：**

1. **求解无额外约束的最佳秩-$\le n$ 逼近**：
   已知 $m > n$ 且 $\tilde{A} \in \mathbb{R}^{m\times(n+1)}$ 的 SVD 为 $\tilde{A} = \sum_{i=1}^{n+1} \sigma_i u_i v_i^\top$，其中 $\sigma_1 \ge \dots \ge \sigma_n > \sigma_{n+1} > 0$。
   由 **Eckart–Young–Mirsky 定理**（Frobenius 范数版本，`L8 P25–26`），在所有秩不超过 $n$ 的矩阵 $\tilde{B} \in \mathbb{R}^{m\times(n+1)}$ 中，截断 SVD
   $$\tilde{B}^* := \tilde{A}_n = \sum_{i=1}^n \sigma_i u_i v_i^\top$$
   达到全局最小值 $\|\tilde{A} - \tilde{B}^*\|_F = \sigma_{n+1}$。
   更进一步，由于严格谱间隔 $\sigma_n > \sigma_{n+1}$，上述最优秩-$n$ 矩阵 $\tilde{B}^*$ **唯一**（在 Frobenius 范数证明中，任意取等的 $\tilde{B}$ 必须将列空间投影恰好覆盖 $\mathrm{span}\{u_1, \dots, u_n\}$，从而 $\tilde{B} = P\tilde{A} = \tilde{A}_n$）。

2. **确定 $\tilde{B}^*$ 的零空间并构造 $x_{\mathrm{TLS}}$**：
   因为 $\sigma_1 \ge \dots \ge \sigma_n > 0$，所以 $\mathrm{rank}(\tilde{B}^*) = n$，其零空间维数为 $(n+1) - n = 1$。
   又因为右奇异向量 $v_1, \dots, v_{n+1}$ 两两正交，直接代入验证：
   $$\tilde{B}^* v_{n+1} = \left(\sum_{i=1}^n \sigma_i u_i v_i^\top\right) v_{n+1} = \sum_{i=1}^n \sigma_i u_i (v_i^\top v_{n+1}) = \vec{0}.$$
   故 $\ker(\tilde{B}^*) = \mathrm{span}\{v_{n+1}\}$。

3. **匹配末分量 $-1$ 得出闭式解**：
   将右奇异向量 $v_{n+1} \in \mathbb{R}^{n+1}$ 按前 $n$ 个分量和最后一个分量分块记为
   $$v_{n+1} = \begin{bmatrix} v_{n+1,\,1:n} \\ v_{n+1,\,n+1} \end{bmatrix}, \qquad \text{其中 } v_{n+1,\,1:n} = \begin{bmatrix} (v_{n+1})_1 \\ \vdots \\ (v_{n+1})_n \end{bmatrix} \in \mathbb{R}^n,\; v_{n+1,\,n+1} = (v_{n+1})_{n+1} \in \mathbb{R}.$$
   由题设 $v_{n+1,\,n+1} \neq 0$，我们可以将 $v_{n+1}$ 唯一地缩放使其最后一个分量等于 $-1$：
   $$\tilde{x}^* := -\frac{1}{v_{n+1,\,n+1}} v_{n+1} = \begin{bmatrix} -\dfrac{1}{v_{n+1,\,n+1}} v_{n+1,\,1:n} \\[8pt] -1 \end{bmatrix}.$$
   此时 $\tilde{B}^* \tilde{x}^* = \vec{0}$，恰好满足第 1 问的全部约束且达到 Frobenius 误差的全局下界 $\sigma_{n+1}$（对应的最小扰动矩阵为 $[E^*, r^*] = -\sigma_{n+1} u_{n+1} v_{n+1}^\top$）。因此，总体最小二乘的唯一闭式解为：
   $$x_{\mathrm{TLS}} = -\frac{1}{v_{n+1,\,n+1}} v_{n+1,\,1:n} = -\frac{1}{(v_{n+1})_{n+1}} \begin{bmatrix} (v_{n+1})_1 \\ (v_{n+1})_2 \\ \vdots \\ (v_{n+1})_n \end{bmatrix}. \quad \blacksquare$$
:::

::: variant [期末高频变式] 问题 #4 如果改一改怎么考？
1. **为什么要假设 $v_{n+1,\,n+1} \neq 0$？如果它恰好等于 $0$ 怎么办？** 若 $v_{n+1,\,n+1} = 0$，说明在最佳秩-$n$ 逼近中 $b$ 几乎落在 $\mathrm{col}(A)$ 之外（比如直线几乎竖直、斜率趋于 $\infty$），不存在满足末分量为 $-1$ 的解，这就是所谓的 **非泛型 TLS（Nongeneric TLS）** 情形！
2. **改问多右端项 $AX = B$（$B \in \mathbb{R}^{m\times d}$）**：同样构造增广矩阵 $[A, B]$ 做 SVD，把后 $d$ 个右奇异向量拼成矩阵 $V_2 = \begin{bmatrix} V_{12} \\ V_{22} \end{bmatrix}$（$V_{22} \in \mathbb{R}^{d\times d}$ 可逆），闭式解瞬间推广为 $X_{\mathrm{TLS}} = -V_{12} V_{22}^{-1}$！
:::

---

<div class="part-label">PART 4 · 全谱计算工具箱：逆迭代、同时迭代与 QR 算法</div>

## 4.8 位移逆迭代与 Rayleigh 商迭代（局部三次收敛） <Src p="L9(Fall) P3–13, P33" />

第八讲虽然证明了 SVD 存在，但也留下了一记警钟：**实际算 SVD 绝不能贸然显式构造 $A^\top A$（条件数会平方化）**，而且我们更不能只会求唯一一个模最大特征值 <Src p="L8 P33" /> <Src p="L9(Fall) P3–4" />。如何随心所欲地狙击**任意指定位置 $q$ 附近**的特征值？

答案就是前面已在 H4 Q3 尝过甜头的**位移逆迭代**<span class="en">Shifted Inverse Iteration</span> <Src p="L9(Fall) P5–9" />：
$$(A - qI) y^{(k+1)} = x^{(k)}, \qquad x^{(k+1)} = \frac{y^{(k+1)}}{\|y^{(k+1)}\|_2}.$$
- **为什么只解方程不求逆？**<Src p="L9(Fall) P9" /> 对稠密矩阵且固定 $q$，只需先花 $O(n^3)$ 对 $A - qI$ 做**一次**带选主元的 LU 分解，以后每步迭代仅仅做 $O(n^2)$ 的前代与回代！若是大规模稀疏矩阵，则改用稀疏分解或迭代求解器。
- **离 $q$ 最近的特征值 $\lambda_j$ 成为绝对王者**，统一衰减因子为 $\gamma(q) = \max_{i \neq j} \frac{|\lambda_j - q|}{|\lambda_i - q|} < 1$。

<Fig src="/img/m4/l09f-p07-shifted-inv.jpg" cap="原课件位移逆迭代示例：A = diag(1, 3, 8) 取 q = 2.8，目标特征值从 8 切换为 3，且衰减比从 3/8 骤降至 1/9" p="L9(Fall) P7" size="md" />

### 4.8.1 看似矛盾的数值奇迹：位移越准，方程越病态，方向反而越准！ <Src p="L9(Fall) P12" />

你可能会担心：$\kappa_2(A - qI) = \frac{\max_i |\lambda_i - q|}{\min_i |\lambda_i - q|}$，当 $q \to \lambda_j$ 时系数矩阵越来越接近奇异，解方程岂不是会炸？
看课件里一个算得明明白白的例子：$A = \mathrm{diag}(1, 3),\; q = 3 - \varepsilon,\; x = (1, 1)^\top / \sqrt{2}$。方程 $(A - qI)y = x$ 的解是：
$$y = \frac{1}{\sqrt{2}} \begin{pmatrix} (-2 + \varepsilon)^{-1} \\ \varepsilon^{-1} \end{pmatrix}.$$
当 $\varepsilon \to 0^+$ 时，虽然 $\|y\|_2 \to \infty$（说明病态把**长度**吹爆了），但因为误差和主信号都被不成比例地朝目标特征方向 $e_2$ 剧烈放大了 $\varepsilon^{-1}$ 倍，**一做归一化 $y / \|y\|_2$，方向竟然精准无比地冲向 $e_2$！**（当然，若 $q$ 恰好等于 $\lambda_j$ 导致奇异，仍需先检查残差 $\|Ax - qx\|_2$ 并微调位移。）

### 4.8.2 Rayleigh 商迭代（RQI）：从线性收敛一跃进化到局部三次收敛！ <Src p="L9(Fall) P10–11, P13, P33" />

既然位移 $q$ 越接近真特征值收敛越快，干脆**每一步都把位移实时更新成当前向量的 Rayleigh 商**——这就是**Rayleigh 商迭代**<span class="en">Rayleigh Quotient Iteration, RQI</span>（设 $A = A^\top$）：
1. 计算当前最优特征值估计 $\mu_k = (x^{(k)})^\top A x^{(k)}$；
2. 解线性方程 $(A - \mu_k I) y^{(k+1)} = x^{(k)}$（注意：因 $\mu_k$ 每步都在变，通常每步须重新分解）；
3. 归一化 $x^{(k+1)} = y^{(k+1)} / \|y^{(k+1)}\|_2$。

**为什么 RQI 快得像火箭（局部三次收敛）？** <Src p="L9(Fall) P13, P33" />
把接近特征向量 $v_j$ 的单位向量写成 $x = \cos\theta\, v_j + \sin\theta\, w$（$w \perp v_j,\; \|w\|_2 = 1$）。因为 $v_j^\top A w = \lambda_j v_j^\top w = 0$，Rayleigh 商的交叉项奇迹般消掉了：
$$R_A(x) - \lambda_j = \sin^2\theta \,(w^\top A w - \lambda_j) = O(\theta^2)!$$
方向误差只有 $O(\theta)$，位移 $\mu_k$ 的误差却已经缩到了 $O(\theta^2)$！再做一次位移逆迭代，误差又乘上 $|\lambda_j - \mu_k| = O(\theta^2)$，于是总角度误差一步变成 $O(\theta) \cdot O(\theta^2) = O(\theta^3)$！

看一个能手算到小数点后一百位的精确例子（`L9(Fall) P33`）：取 $A = \mathrm{diag}(1, 3)$、$x = (\cos\theta, \sin\theta)^\top$（$0 < \theta < \pi/4$），则 $\mu = 1 + 2\sin^2\theta$，解 $(A - \mu I)y = x$ 直接算出：
$$y = \frac{1}{2} \begin{pmatrix} -\cos\theta / \sin^2\theta \\ \sin\theta / \cos^2\theta \end{pmatrix} \implies \left|\frac{y_2}{y_1}\right| = \tan^3\theta \implies \tan\theta_{\mathrm{new}} = \tan^3\theta!$$
如果初始角度误差是 $0.1$，下一秒就是 $10^{-3}$，再下一秒 $10^{-9}$，第 3 步直接击穿双精度浮点极限 $10^{-27}$！

---

## 4.9 正交投影与同时迭代：一口气抓多个特征向量 <Src p="L9(Fall) P14–19, P34" />

如果要同时求前 $r$ 个占优特征向量怎么办？
1. **逐个投影剥离**<Src p="L9(Fall) P14–15, P34" />：已知前 $j-1$ 个标准正交特征向量 $V_{j-1} = [v_1, \dots, v_{j-1}]$ 时，定义正交补投影阵 $P_{j-1} = I - V_{j-1}V_{j-1}^\top$。因 $A = A^\top$，有 $P_{j-1} A = A P_{j-1}$，每步迭代做 $y^{(k+1)} = P_{j-1} A x^{(k)}$ 再归一化，把已找到的方向强行清零（注意：浮点计算下每步都须重新投影，否则舍入误差会让 $v_1$ 死灰复燃！）。
2. **同时迭代**<span class="en">Orthogonal / Simultaneous Iteration</span> <Src p="L9(Fall) P16–18" />：与其一个一个剥离，不如把 $r$ 个标准正交初值排成列矩阵 $Q_0 \in \mathbb{R}^{n\times r}$（$Q_0^\top Q_0 = I_r$），**每一步整体乘 $A$ 再做一次薄 QR 分解维持正交**：
   $$A Q_k = Q_{k+1} R_k, \qquad Q_{k+1}^\top Q_{k+1} = I_r.$$
   - 若不做 QR 正交化，所有 $r$ 列都会挤向同一个主特征向量 $v_1$；
   - 做了 QR 正交化，$\mathrm{col}(Q_{k+1}) = \mathrm{col}(A Q_k)$ 既完整保留了幂迭代放大的 $r$ 维占优子空间，又迫使第 2 列在 $v_1^\perp$ 中寻找 $v_2$、第 3 列寻找 $v_3$……当 $r=1$ 时就是归一化幂迭代！
3. **Rayleigh–Ritz 提纯与可验证误差界**<Src p="L9(Fall) P18–19" />：
   得到正交基 $Q \in \mathbb{R}^{n\times r}$ 后，投影成 $r \times r$ 小矩阵 $T := Q^\top A Q$（对角元 $T_{ii} = q_i^\top A q_i$ 是 Rayleigh 商，非对角元 $T_{ij} = q_i^\top A q_j$）。求出小矩阵的特征对 $Tz = \theta z$（$\|z\|_2 = 1$），令 Ritz 向量 $u := Qz$，则无论子空间是否彻底收敛，都有严格可验证的误差保证：
   $$\min_{1\le i\le n} |\theta - \lambda_i| \le \|Au - \theta u\|_2 = \|(I - QQ^\top)AQz\|_2 \le \|(I - QQ^\top)AQ\|_2.$$

---

## 4.10 QR 迭代算法、对易矩阵与算法全景选型 <Src p="L9(Fall) P20–32, P35–37" />

如果干脆取 $r = n$，想把实对称矩阵的**全部 $n$ 个特征值**一次性算出来呢？我们迎来数值线性代数皇冠上最璀璨的算法——**QR 迭代算法**<span class="en">QR Algorithm</span>！

::: def QR 迭代算法（Basic QR Algorithm） @L9(Fall) P20–22
输入实对称矩阵 $A_0 = A$，对 $k = 0, 1, 2, \dots$ 反复执行两行极其简约的“拆开 → 颠倒相乘”：
$$A_k = Q_k R_k \quad (\text{QR 分解}), \qquad A_{k+1} := R_k Q_k.$$
**核心不变量**：因为 $R_k = Q_k^\top A_k$，所以
$$A_{k+1} = Q_k^\top A_k Q_k = Z_{k+1}^\top A Z_{k+1}, \qquad Z_{k+1} := Q_0 Q_1 \cdots Q_k.$$
每一步都是一次**正交相似变换**：**特征值纹丝不动、对称性完美保持**，只是矩阵在越来越贴近特征向量基的新坐标系下，非对角元越变越小！
:::

### 4.10.1 为什么“拆开再反乘”竟然暗中做完了全空间的同时迭代？ <Src p="L9(Fall) P23–26" />

这绝对是整门课最令人拍案叫绝的桥段之一！
1. **和同时迭代的惊人等价性**<Src p="L9(Fall) P25" />：把累积正交阵 $Z_k = Q_0 Q_1 \cdots Q_{k-1}$ 右乘 $A_k = Z_k^\top A Z_k$，得到：
   $$A Z_k = Z_k A_k = Z_k Q_k R_k = Z_{k+1} R_k!$$
   仔细看这个式子——在相同符号约定下，**QR 迭代的累积变换阵 $Z_k$，就是从 $Z_0 = I$ 出发做全空间同时迭代产生的正交基**！同时迭代是在外部更新向量组 $Z_k$，而 QR 迭代是在内部直接更新矩阵在这组基下的坐标表示 $A_k = Z_k^\top A Z_k$——**它们是同一种算法的一体两面！**
2. **什么时候可以放心停机读出对角元？**<Src p="L9(Fall) P23" />：将对称阵拆为 $A_k = D_k + E_k$（$D_k$ 为对角部分，$E_k$ 为非对角残余）。对任意单位向量 $x$，$|x^\top A_k x - x^\top D_k x| = |x^\top E_k x| \le \|E_k\|_2 \le \|E_k\|_F$。由 Courant–Fischer 定理（Weyl 扰动界），降序排列后的真特征值与对角元满足：
   $$\max_{1\le i\le n} |\lambda_i(A) - d_{(i)}| \le \|E_k\|_2 \le \|E_k\|_F.$$
   只要非对角元足够小，直接抄下对角线就是误差严格可控的全部特征值！

<Fig src="/img/m4/l09f-p26-qr-decay.jpg" cap="原课件 2×2 矩阵 A₀ = ((2,1),(1,2)) 的 QR 迭代：tr=4, det=3 恒不变，非对角元从 1 → 0.6 → 0.22 → … 迅速衰减至 0" p="L9(Fall) P26" size="md" />

::: warn [实用工程与失效反例] 基本 QR 迭代并不总是对角收敛！ @L9(Fall) P35, P37
考察置换对称阵 $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$（特征值 $+1, -1$ 模相等！）。因为 $A^\top A = I$，一个自然的 QR 分解就是 $Q = A,\; R = I$，于是 $A_1 = RQ = A$——**无论迭代多少次，矩阵原地踏步，非对角元永远是 1！**
工程中破解此局并大幅提速的两大杀器（`L9(Fall) P35`）：
1. **带位移 QR 迭代**：$A_k - \mu_k I = Q_k R_k,\; A_{k+1} = R_k Q_k + \mu_k I$（可立刻验证 $A_{k+1} = Q_k^\top A_k Q_k$ 仍是正交相似变换！），打破等模僵局并实现超线性/三次收敛；
2. **三对角预处理**：对实对称阵先经 Householder 正交相似化为三对角阵，把每步 QR 分解的复杂度从 $O(n^3)$ 骤降至 $O(n)$！
:::

### 4.10.2 QR 迭代定点与对易矩阵定理 <Src p="L9(Fall) P27–30, P36" />

若 QR 迭代到达定点 $A^* = Q^* R^* = R^* Q^*$，立刻发现 $A^* Q^* = (Q^* R^*) Q^* = Q^* (R^* Q^*) = Q^* A^*$——矩阵与其正交因子**对易**<span class="en">Commute</span>。由此引出一个经典线性代数定理：

::: def 对易矩阵与共同特征向量基定理 @L9(Fall) P28–30, P36
设 $A \in \mathbb{R}^{n\times n}$ 有 **$n$ 个互不相同的实特征值**，对应特征向量 $v_1, \dots, v_n$ 构成 $\mathbb{R}^n$ 的基。则对任意实方阵 $B \in \mathbb{R}^{n\times n}$：
$$AB = BA \iff v_1, \dots, v_n \text{ 同时也是 } B \text{ 的特征向量。}$$
:::

**简明双方向证明**<Src p="L9(Fall) P29–30" />：
- **（$\Leftarrow$，不需特征值互异）**：若 $Av_i = \lambda_i v_i$ 且 $Bv_i = \mu_i v_i$，则 $ABv_i = \mu_i \lambda_i v_i = BAv_i$。因 $\{v_i\}$ 是基，故 $AB = BA$。
- **（$\Rightarrow$，核心依赖一维特征空间）**：对每个 $i$，由 $A(Bv_i) = B(Av_i) = \lambda_i (Bv_i)$ 知 $Bv_i$ 仍落在 $A$ 的 $\lambda_i$-特征空间内。因为 $A$ 的特征值两两不同，每个特征空间都只有**一维**（即 $\mathrm{span}\{v_i\}$），故必存在标量 $\mu_i \in \mathbb{R}$ 使 $Bv_i = \mu_i v_i$！ $\blacksquare$

*(重特征值陷阱 <Src p="L9(Fall) P36" />：若 $A$ 有重特征值，例如 $A = I_2,\; B = \mathrm{diag}(1, 2)$，显然 $AB = BA$，但 $A$ 的特征向量 $(1,1)^\top$ 并不是 $B$ 的特征向量！一般结论是：$AB = BA$ 保证 $B$ 保持 $A$ 的每个特征空间**整体不变**。)*

### 4.10.3 全景收官：面对特征值问题，该挑哪把刀？ <Src p="L9(Fall) P31" />

<Fig src="/img/m4/l09f-p31-algo-choice.jpg" cap="原课件算法选型总表：按目标特征值数量、位置与矩阵结构选择位移逆迭代、同时迭代或 QR 迭代" p="L9(Fall) P31" size="md" />

---

## ★ 本章考前速记

:::: recap
::: card 1. 实对称谱分解与估计
- 正定性：$A \succ 0 \iff \lambda_i > 0 \iff$ 可无换元 Cholesky 分解 $A = R^\top R$（Schur 补保正定）
- 谱分解：$A = VDV^\top = \sum \lambda_i v_i v_i^\top$，$p(A)v_i = p(\lambda_i)v_i$
- Gershgorin 圆盘：$\mathrm{spec}(A) \subseteq \bigcup_i D_i$（最大坐标法证）；严格对角占优且 $a_{ii}>0 \implies$ 正定
- Rayleigh 商与残差：$\lambda_{\min} \le R_A(x) \le \lambda_{\max}$；实对称阵有 $\min_j |\lambda_j - \mu| \le \|Ax - \mu x\|_2$（非正规阵不成立！）
:::
::: card 2. 幂迭代、逆迭代与 QR
- 幂迭代：误差界 $O(|\lambda_2/\lambda_1|^k)$；$\lambda_1 = \lambda_2$ 收敛到初值决定的特征平面向量；$\lambda_1 = -\lambda_2$ 奇偶震荡（平移 $A+\sigma I$ 破局）
- 位移逆迭代：解 $(A-qI)y = x$，衰减比 $\max_{i\neq j}\frac{|\lambda_j-q|}{|\lambda_i-q|}$；固定 $q$ 复用 LU
- Rayleigh 商迭代（RQI）：$R_A(x)-\lambda_j = O(\theta^2) \implies$ 局部**三次收敛**（$\tan\theta_{\mathrm{new}} = \tan^3\theta$）
- QR 迭代：$A_k = Q_k R_k,\; A_{k+1} = R_k Q_k = Q_k^\top A_k Q_k$，等价于全空间同时迭代；$AB=BA$ 在单特征值下推出共同特征向量基
:::
::: card 3. SVD、低秩逼近与 PCA
- 构造：$A^\top A$ 与 $AA^\top$ 共享正特征值 $\sigma_i^2$；$u_i = Av_i/\sigma_i$；$\ker(A^\top A) = \ker(A)$
- 实对称阵满足 $\sigma_i = |\lambda_i|$；一般矩阵不成立（反例 $\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 或 $\begin{pmatrix}1&2\\0&1\end{pmatrix}$）
- 范数与伪逆：$\|A\|_2 = \sigma_1$，$\kappa_2(A) = \sigma_1/\sigma_n$，$\kappa_2(A^\top A) = \kappa_2(A)^2$，$A^+ = V\Sigma^+ U^\top$
- Eckart–Young–Mirsky：截断 SVD $A_k$ 在 $\|\cdot\|_2$（误差 $\sigma_{k+1}$）与 $\|\cdot\|_F$（误差 $\sqrt{\sum_{i>k}\sigma_i^2}$）下双最优；PCA = 中心化数据的截断 SVD
:::
::: card 4. 五大作业母题必杀公式
- **#hw4-q3 幂法与反幂法**：$\|x_k - s_k v_1\|_2 \le \|r_k\|_2 \le \frac{\sqrt{1-\alpha_1^2}}{|\alpha_1|}|\lambda_2/\lambda_1|^k$；$\mu$ 需比任何 $\lambda_i$ 更近 $\lambda_2$
- **#hw5-q4 双主特征值**：$\lambda_1=\lambda_2 \implies \alpha_1 v_1 + \alpha_2 v_2$（是特征向量）；$\lambda_1=-\lambda_2 \implies \alpha_1 v_1 \pm \alpha_2 v_2$ 奇偶震荡
- **#hw5-q1 奇异值 vs 特征值**：对称 $\implies A^\top A = A^2 \implies \sigma_i = |\lambda_i|$；一般阵用幂零/剪切阵秒杀
- **#hw4-q9 Stable Rank**：$\frac{\|A\|_F^2}{\|A\|_2^2} = \frac{\sum_{i=1}^r \sigma_i^2}{\sigma_1^2} \in [1, \mathrm{rank}(A)] \subseteq [1, n]$
- **#hw4-q4 TLS 闭式解**：$[A+E, b+r]\tilde{x}=0 \iff \mathrm{rank}(\tilde{B})\le n$；由 EYM 取 $\tilde{A}_n \implies x_{\mathrm{TLS}} = -\frac{1}{v_{n+1,n+1}} v_{n+1,1:n}$
:::
::::

### 参考来源
- 刘景铖，《计算方法 (Fall 2026)》讲义：`计算方法7-2026Fall.pdf`（P1–P36）、`计算方法8-2026Fall.pdf`（P1–P37）、`计算方法9-2026Fall.pdf`（P1–P37）。
- 课程作业：`Assignments_4.pdf`（问题 #3、#4、#9）、`Assignments_5.pdf`（问题 #1、#4）。
- Timothy Sauer, *Numerical Analysis* (2nd Edition); Lloyd N. Trefethen & David Bau III, *Numerical Linear Algebra*.
