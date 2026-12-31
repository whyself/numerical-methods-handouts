# 大规模线性迭代与共轭梯度

把前面三点路径图产生的矩阵 $G = B^\top B = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ 沿一条有 $n = 10^6$ 个节点的长路径拉长，就得到一个百万阶三对角稀疏矩阵，主对角元全是 $2$，相邻上下次对角元全是 $-1$，其余将近 $10^{12}$ 个位置全是零。

对这样的稀疏矩阵，只存非零元仅占少量内存，算一次矩阵乘向量约需 $3n$ 次运算。放到二维或三维网格上，直接跑 $LU$ 或 Cholesky 分解既耗时又会在消元途中产生大量非零填充撑爆内存。面对大型稀疏线性系统 $Ax = b$，只靠矩阵乘向量逐步修正解的迭代法成了主力。

## Jacobi、Gauss-Seidel 与谱半径收敛

把方阵 $A \in \mathbb{R}^{n\times n}$ 按对角线拆成 $A = L + D + U$（严格下三角 $L$、可逆对角阵 $D$、严格上三角 $U$），导出两种经典不动点迭代。Jacobi 迭代每轮全用上一轮旧值同时更新

$$
x^{(k+1)} = B_J x^{(k)} + D^{-1}b, \qquad B_J = -D^{-1}(L + U).
$$

Gauss-Seidel 迭代在计算第 $i$ 个分量时立刻代进本轮刚算出的前 $i - 1$ 个新值（前代直接可解）

$$
x^{(k+1)} = B_{GS} x^{(k)} + (L + D)^{-1}b, \qquad B_{GS} = -(L + D)^{-1}U.
$$

拿 $G x = (1, 1)^\top$（真解 $x^* = (1, 1)^\top$）从 $(0, 0)^\top$ 手算两步。Jacobi 按 $u_{k+1} = (1+v_k)/2$、$v_{k+1} = (1+u_k)/2$ 依次得 $(\frac{1}{2}, \frac{1}{2})^\top$ 与 $(\frac{3}{4}, \frac{3}{4})^\top$，每轮误差折半。Gauss-Seidel 算 $v_1$ 时立刻用 $u_1 = \frac{1}{2}$，得 $(\frac{1}{2}, \frac{3}{4})^\top$ 与 $(\frac{7}{8}, \frac{15}{16})^\top$，速度翻倍。

<Fig src="/img/m3/l06-p15-jacobi-conv.jpg" cap="图中展示了严格对角占优方程组的 Jacobi 逐轮代入计算，每步只依赖上一轮向量，逼近真解 (1, 2)" p="L6 P15" />

两者同属一般线性迭代 $x^{(k+1)} = M x^{(k)} + c$。减去不动点 $x^* = M x^* + c$，误差 $e^{(k)} = x^{(k)} - x^*$ 满足 $e^{(k)} = M^k e^{(0)}$。定义谱半径 $\rho(M) = \max_i |\lambda_i(M)|$。对任意初值收敛到唯一解，等价于 $\lim_{k\to\infty} M^k = 0$，且当且仅当 $\rho(M) < 1$。必要性由特征对 $M^k v = \lambda^k v \to 0$ 立得 $|\lambda| < 1$。可对角化情形把 $e^{(0)} = \sum \alpha_i v_i$ 展开成 $\sum \alpha_i \lambda_i^k v_i$，因 $|\lambda_i| < 1$ 故各项归零（一般矩阵借 Jordan 形同理）。验算 $G$ 得 $B_J = \begin{bmatrix} 0 & 1/2 \\ 1/2 & 0 \end{bmatrix}$ 与 $B_{GS} = \begin{bmatrix} 0 & 1/2 \\ 0 & 1/4 \end{bmatrix}$，谱半径分别为 $\frac{1}{2}$ 与 $\frac{1}{4} = \rho(B_J)^2$。

实战中常用严格对角占优（每行 $|a_{ii}| > \sum_{j \neq i}|a_{ij}|$）作充分判据。对 $B_J$ 任取特征对 $-(L+U)v = \lambda D v$ 并令 $|v_m| = \|v\|_\infty = 1$，看第 $m$ 行

$$
|\lambda|\,|a_{mm}| = \left|\sum_{j \neq m} a_{mj} v_j\right| \le \sum_{j \neq m} |a_{mj}| < |a_{mm}|,
$$

故 $|\lambda| < 1$ 即 $\rho(B_J) < 1$（Gauss-Seidel 同理）。一旦打破对角占优，迭代随时发散，例如把 $3u+v=5$ 与 $u+2v=5$ 交换两行，真解不变，但 $\rho(B_J) = \sqrt{6} > 1$ 导致轨迹爆炸。

在下面的交互实验室里点击顶部第二个标签“② Jacobi vs Gauss–Seidel 谱半径实验”，切换三个预设并拖动步数滑块 $k$。

<M3CondIterLab />

观察实线 Gauss-Seidel 比虚线 Jacobi 更快收拢到真解，而切到“交换行（发散反例）”时谱半径破 $1$，两条轨迹同时向外螺旋发散。

## Richardson 迭代与梯度下降的瓶颈

第 6 章的 Cayley-Hamilton 指出逆矩阵是 $A$ 的多项式。模仿几何级数构造低次多项式迭代，对对称正定阵 $A$ 取步长 $\alpha > 0$ 得 Richardson 迭代

$$
x^{(k+1)} = (I - \alpha A)x^{(k)} + \alpha b = x^{(k)} - \alpha(Ax^{(k)} - b).
$$

换到优化视角，对实对称正定阵 $A$ 定义凸二次能量 $f(x) = \frac{1}{2}x^\top A x - b^\top x$，其梯度 $\nabla f(x) = Ax - b$，驻点即方程解，因此 Richardson 迭代正是 $f(x)$ 的固定步长梯度下降。

设 $A$ 特征值为 $0 < \lambda_1 \le \dots \le \lambda_n$，条件数 $\kappa = \lambda_n / \lambda_1$。因 $e^{(k)} = (I - \alpha A)^k e^{(0)}$，收敛需 $0 < \alpha < 2/\lambda_n$。令两端衰减率相等解出最优步长 $\alpha^* = \frac{2}{\lambda_1 + \lambda_n}$，得

$$
\rho^*(I - \alpha^* A) = \frac{\lambda_n - \lambda_1}{\lambda_n + \lambda_1} = \frac{\kappa - 1}{\kappa + 1}.
$$

代入 $G$（特征值 $1, 3$）得 $\alpha^* = \frac{1}{2}$，此时迭代阵恰好与 Jacobi 重合。然而当 $\kappa \gg 1$ 时（如长路径矩阵 $\kappa$ 随 $n^2$ 增长），达到精度 $\varepsilon$ 需 $O(\kappa \log(1/\varepsilon))$ 步。即便每步做精确一维线搜索（最速下降），因相邻梯度欧氏正交，在狭长椭球里仍会锯齿折返，步数同样卡在 $O(\kappa)$。

<Fig src="/img/m5/l09-p20-richardson.jpg" cap="图中展示了 Richardson 迭代的最优步长与收缩率推导，最大与最小特征值之比决定收敛所需步数按条件数线性增长" p="L9 P20" />

## 能量几何与第一步的两种范数

要想走出最速下降的锯齿困局，关键在于把垂直的定义从欧氏空间换到与矩阵 $A$ 匹配的能量空间。对对称正定阵 $A$，定义 $A$-内积 $\langle x, y \rangle_A = x^\top A y$ 以及它诱导出的 $A$-范数 $\|x\|_A = \sqrt{x^\top A x}$。若非零向量满足 $x^\top A y = 0$，称它们关于 $A$ 共轭。容易验证，两两 $A$-共轭的非零向量必然线性无关（把线性组合与自身作 $A$-内积，交叉项全消，平方和为零必推系数全零）。

利用真解 $Ax^* = b$ 对二次目标函数作配方，立刻出现核心恒等式

$$
f(x) = \frac{1}{2}x^\top A x - (x^*)^\top A x = \frac{1}{2}(x - x^*)^\top A(x - x^*) - \frac{1}{2}(x^*)^\top A x^* = \frac{1}{2}\|x - x^*\|_A^2 + \mathrm{const}.
$$

在 $A$-内积的尺度里，歪斜狭长的等高椭球变成了一组同心正圆。只要沿着一组两两 $A$-共轭的基方向依次各做一次一维极小化，每一步就彻底清零对应坐标轴上的误差且后续步骤不会破坏它。

共轭梯度法（CG）为什么偏偏在每一步最小化 $A$-范数误差，而不直接最小化最熟悉的欧氏 $2$-范数误差？考察从零点出发的第一步，即在直线 $\mathrm{span}\{b\} = \{\alpha b \mid \alpha \in \mathbb{R}\}$ 上寻找离未知真解 $x^*$ 最近的近似解 $x_1 = \alpha b$（设 $b \neq 0$）。

先在 $A$-范数下展开平方目标，利用 $A$ 对称以及核心关系 $Ax^* = b$

$$
\phi_A(\alpha) = \|\alpha b - x^*\|_A^2 = \alpha^2(b^\top A b) - 2\alpha(b^\top A x^*) + (x^*)^\top A x^* = (b^\top A b)\alpha^2 - 2(b^\top b)\alpha + (x^*)^\top A x^*.
$$

内积里多出来的矩阵 $A$ 恰好把未知真解 $x^*$ 变成已知向量 $b$。因 $b^\top A b > 0$，令导数 $\phi_A'(\alpha) = 0$ 解出全局最优解

$$
\alpha_A^* = \frac{b^\top b}{b^\top A b}, \qquad x_1^{(A)} = \frac{b^\top b}{b^\top A b}\, b.
$$

只需对已知量作一次矩阵乘向量和两次内积即可直接算出。如果把目标换成欧氏 $2$-范数，展开得 $\phi_2(\alpha) = \|\alpha b - x^*\|_2^2 = (b^\top b)\alpha^2 - 2(b^\top x^*)\alpha + (x^*)^\top x^*$，求导置零得到

$$
\alpha_2^* = \frac{b^\top x^*}{b^\top b}, \qquad x_1^{(2)} = \frac{b^\top x^*}{b^\top b}\, b.
$$

这个式子的分子显式包含未知真解 $x^*$。我们在第一步尚未解出方程，根本无从得知 $b^\top x^*$，因此 $2$-范数投影在算法上无法直接执行，而 $A$-范数靠 $Ax^* = b$ 巧妙消去了对未知真解的依赖。

在下面的对比器里，先在“病态对角 A=diag(1,9)”下拖动步长 $\alpha$，并交替点击“跳至 A-范数最优”与“跳至 2-范数最优”。

<M5CgFirstStepNormLab />

可以看到左侧绿色能量椭圆与橙色欧氏圆在不同位置与直线 $\mathrm{span}\{b\}$ 相切，右侧两条误差曲线谷底错开。切到“特征向量特例”后，两个最优点才重合。

## Krylov 子空间、共轭梯度与短递推

把第一步自然推广到第 $k$ 步。定义第 $k$ 阶 Krylov 子空间 $\mathcal{K}_k = \mathrm{span}\{b, Ab, \dots, A^{k-1}b\}$，令共轭梯度法的第 $k$ 步近似点为子空间中的能量最优解

$$
x_k = \arg\min_{x \in \mathcal{K}_k} \|x - x^*\|_A^2.
$$

记步进向量 $v_k = x_k - x_{k-1}$ 与残差 $r_k = b - Ax_k$。两条结构引理让这个全局优化问题化成极其轻巧的短递推。第一，由于 $x_j$ 在 $\mathcal{K}_j$ 上极小化 $f(x)$，梯度 $Ax_j - b = -r_j$ 必与整个 $\mathcal{K}_j$ 欧氏正交。对任意 $i < j$，既然 $Ax_j - b$ 与 $Ax_{j-1} - b$ 都垂直于子空间 $\mathcal{K}_{j-1}$，两式相减得到 $Av_j \perp \mathcal{K}_{j-1}$。而 $v_i \in \mathcal{K}_i \subseteq \mathcal{K}_{j-1}$，于是立刻证得所有步进向量两两 $A$-共轭，即 $v_i^\top A v_j = 0$（$i \neq j$）。

<Fig src="/img/m5/l09-p27-conjugacy-proof.jpg" cap="图中用四行推导出步进向量两两 A-共轭的核心性质，关键在于梯度与递增 Krylov 子空间的正交嵌套关系" p="L9 P27" />

第二，因为 $r_{i-1} \in \mathcal{K}_i$ 且 $r_{i-1} \perp \mathcal{K}_{i-1}$，可把 $v_i$ 写成 $r_{i-1}$ 与 $v_1, \dots, v_{i-1}$ 的线性组合。左乘 $v_j^\top A$ 并利用共轭性求解系数时，分子中出现 $r_{i-1}^\top A v_j$。对于一切 $j \le i - 2$，由于 $v_j \in \mathcal{K}_{i-2}$，乘以 $A$ 后 $Av_j$ 仍落在 $\mathcal{K}_{i-1}$ 内部，再与正交于 $\mathcal{K}_{i-1}$ 的 $r_{i-1}$ 作内积全部自动归零。也就是说，构造新的共轭方向无需存储全部历史向量，只需扣掉紧邻的上一个搜索方向 $d_{k-1}$。按标量整理后，从初值 $x_0$、$r_0 = d_0 = b - Ax_0$ 出发的标准共轭梯度迭代为

$$
\alpha_k = \frac{r_k^\top r_k}{d_k^\top A d_k}, \qquad x_{k+1} = x_k + \alpha_k d_k, \qquad r_{k+1} = r_k - \alpha_k A d_k,
$$

$$
\beta_k = \frac{r_{k+1}^\top r_{k+1}}{r_k^\top r_k}, \qquad d_{k+1} = r_{k+1} + \beta_k d_k.
$$

拿第 5 章的法线方程 $G x = (4, -2)^\top$（真解 $x^* = (2, 0)^\top$）手算完整两步。取 $x_0 = (0, 0)^\top$，$r_0 = d_0 = (4, -2)^\top$。第一步算 $Gd_0 = (10, -8)^\top$，得 $\alpha_0 = \frac{4^2 + (-2)^2}{4\times 10 + (-2)\times(-8)} = \frac{20}{56} = \frac{5}{14}$，于是 $x_1 = (\frac{10}{7}, -\frac{5}{7})^\top$（对比 $2$-范数最优步长 $\frac{b^\top x^*}{b^\top b} = \frac{8}{20} = \frac{2}{5}$，两者确实不同），新残差 $r_1 = r_0 - \alpha_0 Gd_0 = (\frac{3}{7}, \frac{6}{7})^\top$，立刻验得 $r_1^\top r_0 = 0$。第二步算 $\beta_0 = \frac{45/49}{20} = \frac{9}{196}$，得共轭方向 $d_1 = r_1 + \beta_0 d_0 = \frac{15}{98}(4, 5)^\top$，检验 $d_0^\top G d_1 = \frac{15}{98}(10\times 4 - 8\times 5) = 0$ 严格 $G$-共轭。再算 $Gd_1 = \frac{45}{98}(1, 2)^\top$ 与 $\alpha_1 = \frac{14}{15}$，更新得 $x_2 = (\frac{10}{7}, -\frac{5}{7})^\top + (\frac{4}{7}, \frac{5}{7})^\top = (2, 0)^\top$，精确算术下两步直接命中真解。

在大型稀疏问题中，CG 通常远在 $n$ 步之前就已达到极高精度。因为 $x_k$ 在 $\mathcal{K}_k$ 中最小化 $A$-范数误差，它的误差不超过任何次数不大于 $k$ 且满足 $q(0) = 1$ 的残差多项式给出的误差 $\|q(A)(x_0 - x^*)\|_A$。代入平移缩放后的切比雪夫多项式作上界，即得经典收敛界

$$
\|x_k - x^*\|_A \le 2\left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k \|x_0 - x^*\|_A.
$$

达到精度 $\varepsilon$ 只需 $O(\sqrt{\kappa}\log(1/\varepsilon))$ 步。当条件数 $\kappa = 10^4$ 时，最速下降动辄上万步，CG 只需百步量级。若 $\kappa$ 依然过大，可以选用易求逆且近似于 $A$ 的对称正定预条件阵 $M = EE^\top$，改解与 $M^{-1}A$ 同谱的对称正定系统 $E^{-1}AE^{-\top} y = E^{-1}b$（避免直接对非对称的 $M^{-1}A$ 运行 CG）。同时牢记标准 CG 的前提是矩阵对称正定，一旦矩阵非对称或存在负特征值，分母 $d_k^\top A d_k$ 可能触零或变负导致失稳，此时须改用 GMRES 或 MINRES。

在下面的山谷实验室里把条件数 $\kappa$ 拉到 $20$，勾选“显示最优 Richardson”并增大步数 $k$。

<M5GdVsCgLab />

<ManimPlayer src="/media/m5/m5-gd-vs-cg.mp4" title="梯度下降与共轭梯度走过二次曲面" caption="在细长的等高线上对照逐步下降与共轭方向。共轭梯度在精确算术下至多用 n 个独立方向解 n 维正定系统。" poster="/media/m5/m5-gd-vs-cg-poster.jpg" />

橙红最速下降与紫色虚线 Richardson 在谷壁间锯齿徘徊，而翡翠绿 CG 轨迹仅用两步便精准直达谷底 $x^*$，底部归一化共轭检验 $|d_0^\top A d_1|$ 贴近浮点零。

::: qa 自测 在第一步 $x_1 = \alpha b$ 上，如果把共轭梯度的 $A$-范数换成 $A^2$-范数（即最小化残差二范数 $\|Ax_1 - b\|_2$），最优步长 $\alpha$ 能否在不预知真解 $x^*$ 的情况下直接算出
可以算出。展开残差二范数平方 $\phi(\alpha) = \|\alpha Ab - b\|_2^2 = \alpha^2(Ab)^\top(Ab) - 2\alpha b^\top(Ab) + b^\top b$。令一阶导数为零得到 $\alpha^* = \frac{b^\top(Ab)}{\|Ab\|_2^2}$。分子和分母全由已知的 $A$ 与 $b$ 经一次矩阵乘向量即可算得，完全不依赖未知真解 $x^*$。这正是极小残差类 Krylov 方法（如 MINRES 与 GMRES）的基本思路，它最小化残差二范数，适用于不定对称阵乃至一般非对称方阵。
:::

回顾这四章，三点路径图关联矩阵 $B = \begin{bmatrix} 1 & 0 \\ -1 & 1 \\ 0 & -1 \end{bmatrix}$ 一直串联着我们的计算，前四章都在分析边空间上的对称正定矩阵 $G = B^\top B$。如果把乘积顺序反过来，考察顶点空间上的 $3\times 3$ 对称矩阵

$$
L = BB^\top = \begin{bmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{bmatrix},
$$

那么对任意顶点高度向量 $v = (v_1, v_2, v_3)^\top$，二次型 $v^\top L v = \|B^\top v\|_2^2 = (v_1 - v_2)^2 + (v_2 - v_3)^2$ 恰好度量读数沿边的总起伏能量。这个矩阵就是图拉普拉斯矩阵。它半正定而非正定，常向量 $(1, 1, 1)^\top$ 落在零空间里，前面建立的对称谱分解、Rayleigh 商、SVD 与线性迭代全部可以直接搬上这张图，下一章就从图拉普拉斯出发，看矩阵特征值如何直接读出图的连通结构与随机游走速度。

参考依据包括 L6 P14–30、L9 P8–32，以及 Sauer《数值分析（原书第 2 版）》2.5 节（P94–104）、2.6.3–2.6.4 节（P109–117）、4.4.1 节（P201）与 13.2 节（P507–509），并可对照 Gilbert Strang《线性代数导论》与 FNC 迭代法章节。
