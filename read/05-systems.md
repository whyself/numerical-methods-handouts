# 线性方程组与正交分解

考虑一条由三个节点依次相连的路径图 $1 - 2 - 3$，其中第一条有向边从节点 $1$ 指向节点 $2$，第二条有向边从节点 $2$ 指向节点 $3$。把每条边的起点记为 $+1$、终点记为 $-1$、无关节点记为 $0$，就得到这个三点路径图的关联矩阵 $B \in \mathbb{R}^{3\times 2}$

$$
B = \begin{bmatrix} 1 & 0 \\ -1 & 1 \\ 0 & -1 \end{bmatrix}.
$$

设未知向量 $x = (x_1, x_2)^\top \in \mathbb{R}^2$ 表示两条边上的流量，那么乘积 $Bx = (x_1, x_2 - x_1, -x_2)^\top$ 给出三个节点各自的净流出量。注意 $Bx$ 的三个分量相加恒等于 $0$，所有可能生成的净流出量全落在三维空间里满足 $y_1 + y_2 + y_3 = 0$ 的那张平面上。

现在假设我们在三个节点实际测得净流出量 $b = (3, -1, 1)^\top$。三个读数之和等于 $3$，不在列空间 $\mathrm{col}(B) = \{Bx \mid x \in \mathbb{R}^2\}$ 中，精确方程 $Bx = b$ 无解。面对这种方程个数大于未知数个数的超定系统，我们退一步寻找使欧氏残差平方 $\|Bx - b\|_2^2$ 最小的近似解 $\hat{x}$。

## 从正交投影到法线方程

在列空间 $V = \mathrm{col}(B)$ 中寻找离目标向量 $b$ 最近的点 $\hat{b} = B\hat{x}$，在几何上就是从 $b$ 向平面 $V$ 作垂线。记残差向量 $r = b - B\hat{x}$，只要 $r$ 垂直于整个 $V$（即对一切 $v \in V$ 满足欧氏内积 $r^\top v = 0$），任取平面上另一点 $y \in V$，因为 $\hat{b} - y \in V$ 与 $r$ 正交，勾股定理给出

$$
\|b - y\|_2^2 = \|r + (\hat{b} - y)\|_2^2 = \|r\|_2^2 + \|\hat{b} - y\|_2^2 \ge \|r\|_2^2.
$$

反之，若存在某个 $v \in V$ 使得 $r^\top v \neq 0$，把 $\hat{b}$ 沿 $v$ 移动步长 $t = (r^\top v)/\|v\|_2^2$ 就会严格压低误差平方。由于 $V$ 由 $B$ 的两列张成，$r \perp V$ 等价于 $B^\top(b - B\hat{x}) = 0$。如果换用微积分视角，对二次函数 $F(x) = \|Bx - b\|_2^2 = x^\top B^\top B x - 2b^\top B x + b^\top b$ 求梯度并令 $\nabla F(\hat{x}) = 2B^\top(B\hat{x} - b) = 0$，同样导出这条法线方程

$$
B^\top B \hat{x} = B^\top b.
$$

代入三点路径图的关联矩阵 $B$ 与观测值 $b = (3, -1, 1)^\top$，记 $G = B^\top B$，算出

$$
G = B^\top B = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}, \qquad B^\top b = \begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \end{bmatrix}\begin{bmatrix} 3 \\ -1 \\ 1 \end{bmatrix} = \begin{bmatrix} 4 \\ -2 \end{bmatrix}.
$$

这样一来，三维空间里的投影问题就转化成了一个 $2\times 2$ 线性方程组 $G\hat{x} = (4, -2)^\top$。

<Fig src="/img/m3/l04-p04-lsq-proj.jpg" cap="图中应当关注目标向量 b 与列空间平面 V 之间的垂直残差 r，只有当 r 与平面内任意向量正交时投影点才是唯一最近点" p="L4 P4" />

可以在下面的交互实验室里直接验证这一几何条件。先停留在第一个标签页，左右拖动截距 $c$ 和斜率 $m$ 两个滑块，观察上方三项读数如何随直线偏离而增大。点击一键吸附回到最优直线，残差平方和落到谷底，两个内积读数同时归零。

<M3LeastSquaresGSLab />

<ManimPlayer src="/media/m3/m3-householder-reflection.mp4" title="用一个正交反射把矩阵化成三角形" caption="Householder 反射矩阵同时保持长度和内积，可用来稳定构造 QR 分解。留意反射之后零元素出现的位置。" poster="/media/m3/m3-householder-reflection-poster.jpg" />

<ManimPlayer src="/media/m3/m3-lsq-projection.mp4" title="从观测点向列空间作垂线" caption="图中把观测向量投影到列空间。垂线留下的残差与每一列都正交。" poster="/media/m3/m3-lsq-projection-poster.jpg" />

如果把上方预设切换到“含离群点”，最右侧偏远点借平方放大把整条直线向上拉偏，但法线方程 $A^\top r = 0$ 依然精确成立。切换到“对称节点数据”时，常数列与一次列天然正交，调节截距不再影响最优斜率。

## 高斯消元、选主元与 LU 分解

求解一般方阵方程组 $Ax = b$（$A \in \mathbb{R}^{n\times n}$）的通用直接算法是高斯消元法，它用一连串可逆初等行变换把 $A$ 化成上三角矩阵 $U$，从而在不改变解向量 $x$ 的前提下把方程变成易于回代的三角形。

对上面的 $G\hat{x} = (4, -2)^\top$ 动手消元。第一行主元为 $2$，要消去第二行第一列的 $-1$，只需把第二行减去第一行的 $\ell_{21} = -\frac{1}{2}$ 倍，这一步对应左乘初等下三角矩阵 $E = \begin{bmatrix} 1 & 0 \\ 1/2 & 1 \end{bmatrix}$。把所有消元乘子按原位置记入单位下三角矩阵 $L = E^{-1}$，就得到矩阵分解 $G = LU$

$$
G = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -\frac{1}{2} & 1 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ 0 & \frac{3}{2} \end{bmatrix} = LU.
$$

有了 $LU$ 分解，解方程分成两步三角代换。先通过前代解 $Lc = (4, -2)^\top$，依次读出 $c_1 = 4$ 与 $c_2 = -2 + \frac{1}{2}\times 4 = 0$。再通过回代解 $U\hat{x} = (4, 0)^\top$，依次算出 $\hat{x}_2 = 0$ 与 $\hat{x}_1 = 2$。把 $\hat{x} = (2, 0)^\top$ 代回原超定问题，预测净流出量为 $B\hat{x} = (2, -2, 0)^\top$，残差为 $r = b - B\hat{x} = (1, 1, 1)^\top$，立刻验证 $B^\top r = (0, 0)^\top$ 严格正交。

在计算机上，求解 $Ax = b$ 通常保留 $LU$ 因子而避免显式计算 $A^{-1}$。消元分解本身消耗约 $\frac{2}{3}n^3$ 次浮点运算，一旦存下 $L$ 和 $U$，之后右端项 $b$ 每次更换只需要 $O(n^2)$ 运算量的前代和回代。

不过，无换行的高斯消元并不总是可行，即使主元不为零也可能引发严重舍入误差。考虑小例子

$$
\begin{bmatrix} \varepsilon & 1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}, \qquad \varepsilon = 10^{-16}.
$$

其真解非常接近 $(1, 1)^\top$。如果硬拿极小元 $\varepsilon$ 当主元，乘子 $\ell_{21} = 1/\varepsilon = 10^{16}$，更新第二行得到 $(1 - 10^{16})x_2 = 2 - 10^{16}$。在双精度浮点下，$1$ 和 $2$ 相对 $10^{16}$ 都会在加法中被舍入吞没，算出 $x_2 = 1$ 后代回第一行得到 $\varepsilon x_1 = 1 - 1 = 0$，于是 $x_1 = 0$，与真解相差整整 $100\%$。

解决办法是部分选主元，即每处理一列之前，都在主元及其下方挑出绝对值最大的元素所在行换到当前主元行。把全部行交换记录进置换矩阵 $P$，消元分解就改写为 $PA = LU$。在上例中先交换两行，消元乘子缩小为 $\varepsilon$，再做回代即可精准算出 $(1, 1)^\top$。若某列主元位置及下方全是零，说明矩阵奇异，无法给出唯一解。

## Gram-Schmidt、Householder 与 QR 分解

虽然前面用 $G = B^\top B$ 算出了 $\hat{x}$，但在一般最小二乘问题中，显式构造 $A^\top A$ 存在隐患。回到上面的交互实验室，切到第二个标签页的“二维向量正交化与近共线陷阱”，把夹角 $\theta$ 往 $5^\circ$ 调小，上方读数显示 $\kappa_2(A^\top A)$ 始终等于 $\kappa_2(A)^2$。两列几乎平行时，原矩阵 $A$ 还能区分两个方向，$A^\top A$ 在有限精度下却可能提前塌成数值奇异。

规避 $A^\top A$ 的思路是先把 $A \in \mathbb{R}^{m\times n}$（设列满秩）的各列换成标准正交基，写成 $A = QR$，其中 $Q \in \mathbb{R}^{m\times n}$ 满足 $Q^\top Q = I_n$，$R \in \mathbb{R}^{n\times n}$ 为对角元为正的上三角阵。代入最小二乘问题后，由于 $Q$ 的列标准正交，法线方程 $R^\top Q^\top Q R \hat{x} = R^\top Q^\top b$ 立刻消去 $R^\top$ 与 $Q^\top Q$，化简为直接解上三角系统

$$
R\hat{x} = Q^\top b.
$$

构造方法之一是 Gram-Schmidt 正交化，每次从新一列中减去它在前面所有已得单位正交向量上的投影，再把非零余量归一化。对 $B$ 的两列 $a_1 = (1, -1, 0)^\top$ 和 $a_2 = (0, 1, -1)^\top$ 逐步计算。第一步取 $r_{11} = \|a_1\|_2 = \sqrt{2}$，$q_1 = \frac{1}{\sqrt{2}}(1, -1, 0)^\top$。第二步算出投影系数 $r_{12} = q_1^\top a_2 = -\frac{1}{\sqrt{2}}$，扣去投影得到余量

$$
y_2 = a_2 - r_{12}q_1 = \begin{bmatrix} 0 \\ 1 \\ -1 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} = \begin{bmatrix} \frac{1}{2} \\ \frac{1}{2} \\ -1 \end{bmatrix}.
$$

算得 $r_{22} = \|y_2\|_2 = \sqrt{\frac{3}{2}} = \frac{\sqrt{6}}{2}$，归一化得 $q_2 = \frac{1}{\sqrt{6}}(1, 1, -2)^\top$。合并即得

$$
Q = \begin{bmatrix} \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} \\ -\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} \\ 0 & -\frac{2}{\sqrt{6}} \end{bmatrix}, \qquad R = \begin{bmatrix} \sqrt{2} & -\frac{1}{\sqrt{2}} \\ 0 & \frac{\sqrt{6}}{2} \end{bmatrix}.
$$

不构造 $B^\top B$，直接算 $Q^\top b = (2\sqrt{2}, 0)^\top$，回代 $R\hat{x} = (2\sqrt{2}, 0)^\top$ 同样得到 $\hat{x} = (2, 0)^\top$。

<Fig src="/img/m3/l04-p17-gram-schmidt.jpg" cap="图中展示了 Gram-Schmidt 正交化的核心一步，减去 A2 在 q1 上的投影后，残余向量 y2 与 q1 保持直角" p="L4 P17" />

在浮点实现时，经典 Gram-Schmidt（CGS）用原始列 $a_j$ 一次性算出全部内积 $q_i^\top a_j$ 再相减，列向量接近相关时正交性会迅速流失。改进 Gram-Schmidt（MGS）每减去一个方向后立刻用更新后的余量 $y$ 去算下一个内积，精确算术下两者等价，有限精度下 MGS 的正交保持明显更稳。

如果追求更高的数值稳定性，稠密 QR 常采用 Householder 反射。给定单位向量 $v \in \mathbb{R}^m$，定义反射阵 $H = I - 2vv^\top$，满足 $H^\top = H$ 且 $H^\top H = I$，保欧氏长度不变而把沿 $v$ 的分量反号。要把列向量 $x$ 一次映到 $\mp \|x\|_2 e_1$ 从而消去首元下方分量，取 $u = x \pm \|x\|_2 e_1$（选与 $x_1$ 同号避免相近数相减抵消）并令 $v = u/\|u\|_2$。对 $B$ 的第一列 $x = (1, -1, 0)^\top$，因 $x_1 = 1 > 0$，取 $u = (1 + \sqrt{2}, -1, 0)^\top$，左乘 $H_1$ 便一步把第一列映到 $(-\sqrt{2}, 0, 0)^\top$。依次对右侧子块左乘反射阵，每步保长度，即可化出上三角阵 $R$。

<Fig src="/img/m3/l04-p25-householder.jpg" cap="图上方展示镜像反射把向量 x 翻转对齐到 e1 轴且长度不变，下方示意逐列左乘正交反射矩阵消出上三角阵 R" p="L4 P25" />

## Cholesky 分解与 QR 的对应关系

对于实对称正定矩阵（任意非零 $x$ 满足 $x^\top M x > 0$），高斯消元可以免去选主元，并写成对称的 Cholesky 分解 $M = L_C L_C^\top$，其中 $L_C$ 是对角元全正的下三角矩阵。之所以无需换行，是因为按首元分块消元后，右下角的 Schur 补自动继承对称正定性，主元开方始终为正实数。

拿 $G = B^\top B = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ 试算。设 $L_C = \begin{bmatrix} \ell_{11} & 0 \\ \ell_{21} & \ell_{22} \end{bmatrix}$，对比 $L_C L_C^\top = G$ 的逐项元素，依次解出 $\ell_{11} = \sqrt{2}$，$\ell_{21} = -1/\sqrt{2}$，以及 $\ell_{22} = \sqrt{2 - 1/2} = \frac{\sqrt{6}}{2}$。把这个 $L_C$ 与上一节算出的 $R$ 并排对照，会发现 $L_C$ 与 $R^\top$ 完全相等。

这不是巧合。对任意列满秩矩阵 $A \in \mathbb{R}^{m\times n}$，假设 $A^\top A$ 的 Cholesky 分解为 $A^\top A = L_C L_C^\top$（$L_C$ 对角元为正且可逆），构造矩阵 $Q = A(L_C^\top)^{-1}$。因为 $(L_C^\top)^{-1} = (L_C^{-1})^\top$，直接计算内积矩阵

$$
Q^\top Q = L_C^{-1}(A^\top A)(L_C^\top)^{-1} = L_C^{-1}(L_C L_C^\top)(L_C^\top)^{-1} = I_n.
$$

这证明 $Q$ 的各列标准正交。再把 $Q = A(L_C^\top)^{-1}$ 两边右乘 $L_C^\top$，立即得到 $A = Q L_C^\top$。因为 $L_C^\top$ 是对角元为正的上三角矩阵，由列满秩矩阵约化 QR 分解在正对角线约定下的唯一性，必然有 $R = L_C^\top$ 与 $L_C = R^\top$。反过来，若已知 $A = QR$，则 $A^\top A = R^\top Q^\top Q R = R^\top R$，直接还原出 $A^\top A$ 的 Cholesky 因子。尽管代数上两者一一对应，实际做最小二乘时仍应先算 $A = QR$，以免构造 $A^\top A$ 带来条件数平方恶化。

## 逆序行正交化与 RQ 分解

有时遇到行数不超过列数的矩阵 $A \in \mathbb{R}^{m\times n}$（$m \le n$），希望把它写成 $A = RQ$，其中 $R \in \mathbb{R}^{m\times m}$ 为上三角矩阵，$Q \in \mathbb{R}^{m\times n}$ 满足行标准正交 $QQ^\top = I_m$。把矩阵乘积按行展开，记 $A$ 的各行为 $a_1^\top, \dots, a_m^\top$，$Q$ 的各行为 $q_1^\top, \dots, q_m^\top$。因为 $R$ 的下三角元素全为零，第 $i$ 行满足

$$
a_i = \sum_{j=i}^m r_{ij} q_j.
$$

这个式子透露出构造方向。第 $m$ 行只依赖 $q_m$，第 $m-1$ 行只依赖 $q_{m-1}$ 和 $q_m$，越靠前的行用到的正交向量越多。因此只需修改 Gram-Schmidt 的顺序，把对象从“按列从左到右”改为“按行从最后一行倒序向上”。

先拿关联矩阵的转置 $B^\top = \begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \end{bmatrix} \in \mathbb{R}^{2\times 3}$ 演练。先处理第 $2$ 行 $a_2 = (0, 1, -1)^\top$，得 $r_{22} = \sqrt{2}$，$q_2 = \frac{1}{\sqrt{2}}(0, 1, -1)^\top$。再处理第 $1$ 行 $a_1 = (1, -1, 0)^\top$，算出 $r_{12} = a_1^\top q_2 = -\frac{1}{\sqrt{2}}$，减去投影得 $y_1 = a_1 - r_{12}q_2 = (1, -\frac{1}{2}, -\frac{1}{2})^\top$，归一化得 $r_{11} = \frac{\sqrt{6}}{2}$，$q_1 = \frac{1}{\sqrt{6}}(2, -1, -1)^\top$。于是

$$
B^\top = \begin{bmatrix} \frac{\sqrt{6}}{2} & -\frac{1}{\sqrt{2}} \\ 0 & \sqrt{2} \end{bmatrix}\begin{bmatrix} \frac{2}{\sqrt{6}} & -\frac{1}{\sqrt{6}} & -\frac{1}{\sqrt{6}} \\ 0 & \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{2}} \end{bmatrix} = RQ.
$$

如果矩阵 $A$ 行秩亏，某一步减去靠后正交行的投影后，残余向量 $y_i = a_i - \sum_{j=i+1}^m (a_i^\top q_j) q_j$ 恰好变成零向量怎么办。此时令对角元 $r_{ii} = 0$，无需归一化。注意到这一步之前仅构造了 $m - i$ 个标准正交向量，而 $m - i < m \le n$，因此它们在 $\mathbb{R}^n$ 中的正交补维数 $n - (m - i)$ 至少为 $1$，总能在正交补里任挑一个单位向量充当 $q_i$。无论 $y_i$ 是否为零，重构等式 $a_i = r_{ii}q_i + \sum_{j=i+1}^m r_{ij}q_j$ 均严格成立，且最终所有 $q_1, \dots, q_m$ 两两标准正交。若进一步需要 $n\times n$ 完整正交方阵 $\tilde{Q}$，只需将 $\{q_1, \dots, q_m\}$ 扩充为 $\mathbb{R}^n$ 的标准正交基，同时在 $R$ 右侧补 $n - m$ 列零即可。这就对任意满足 $m \le n$ 的实矩阵（含秩亏情形）证明了 $A = RQ$ 的存在性。

::: qa 自测 试对秩亏矩阵 $A = \begin{bmatrix} 0 & 2 & -2 \\ 0 & 1 & -1 \end{bmatrix}$ 执行逆序行正交化，写出一个合法的 $A = RQ$ 分解并验证
从最后一行 $a_2 = (0, 1, -1)^\top$ 出发，取 $r_{22} = \sqrt{2}$ 与 $q_2 = \frac{1}{\sqrt{2}}(0, 1, -1)^\top$。再看第一行 $a_1 = (0, 2, -2)^\top$，投影系数 $r_{12} = a_1^\top q_2 = 2\sqrt{2}$，余量 $y_1 = a_1 - 2\sqrt{2}q_2 = (0, 0, 0)^\top$。此时置 $r_{11} = 0$，在 $q_2$ 的正交补中任选单位向量，例如 $q_1 = (1, 0, 0)^\top$。合并得到 $R = \begin{bmatrix} 0 & 2\sqrt{2} \\ 0 & \sqrt{2} \end{bmatrix}$ 与 $Q = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1/\sqrt{2} & -1/\sqrt{2} \end{bmatrix}$。直接相乘验证 $QQ^\top = I_2$ 且 $RQ = \begin{bmatrix} 0 & 2 & -2 \\ 0 & 1 & -1 \end{bmatrix} = A$。
:::

这一章里，实对称正定矩阵 $G = B^\top B$ 在法线方程、$LU$ 和 Cholesky 中反复出现。下一步我们换个角度观察 $G$，找出它在哪些特殊方向上只做纯伸缩而不改变向量方向，下一章便进入实对称矩阵的谱分解与特征值计算。

参考依据包括 L4 P3–25、P40、L5 P31–39、L6 P3–8、L7 P7–8、P32，以及 Sauer《数值分析（原书第 2 版）》2.1–2.4 节（P62–90）、2.6 节（P105–108）与 4.1、4.3 节（P168–200），关联矩阵结构可对照 Gilbert Strang《线性代数导论》与 FNC 相关章节。
