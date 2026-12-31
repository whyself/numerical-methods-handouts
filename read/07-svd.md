# 奇异值分解、条件数与低秩逼近

回到三点路径图的关联矩阵 $B = \begin{bmatrix} 1 & 0 \\ -1 & 1 \\ 0 & -1 \end{bmatrix} \in \mathbb{R}^{3\times 2}$。它把二维输入向量 $v \in \mathbb{R}^2$ 送到三维输出空间 $\mathbb{R}^3$。因为输入与输出维数不同，无法像方阵那样写下 $Bv = \lambda v$。

不过，我们依然可以比较输出的长度。取遍二维平面上的所有单位向量 $\|v\|_2 = 1$，哪一个输入方向能让输出向量 $Bv$ 拉得最长，哪一个方向又压得最短？把输出长度取平方，立即出现熟悉的对称矩阵

$$
\|Bv\|_2^2 = (Bv)^\top(Bv) = v^\top (B^\top B) v = v^\top G v.
$$

上一章已经彻底解出了实对称正定矩阵 $G = B^\top B = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ 的特征对。这就把长方形矩阵的伸缩问题直接拉回了对称谱分解。

## 从输出长度构造奇异值分解

记 $G$ 的特征值按降序排为 $\lambda_1(G) = 3$ 与 $\lambda_2(G) = 1$，对应标准正交特征向量为 $v_1 = \frac{1}{\sqrt{2}}(1, -1)^\top$ 与 $v_2 = \frac{1}{\sqrt{2}}(1, 1)^\top$。由此立刻读出 $B$ 在两个正交输入方向上的拉伸倍率，即奇异值 $\sigma_1 = \sqrt{3}$ 与 $\sigma_2 = 1$。再把输出方向归一化，令 $u_i = Bv_i / \sigma_i$，手算得

$$
Bv_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix} \implies u_1 = \frac{1}{\sqrt{6}}\begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix}, \qquad Bv_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix} \implies u_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix}.
$$

检查内积 $u_1^\top u_2 = \frac{1}{\sqrt{12}}(1 + 0 - 1) = 0$，这两个三维输出向量竟然自动正交。再补上垂直于 $u_1, u_2$ 的单位向量 $u_3 = \frac{1}{\sqrt{3}}(1, 1, 1)^\top$ 构成正交阵 $U = [u_1, u_2, u_3]$，以及 $V = [v_1, v_2]$ 和对角块矩阵 $\Sigma = \begin{bmatrix} \sqrt{3} & 0 \\ 0 & 1 \\ 0 & 0 \end{bmatrix}$，验算 $BV = U\Sigma$，得到 $B = U\Sigma V^\top = \sqrt{3}\, u_1 v_1^\top + 1\, u_2 v_2^\top$。

这套构造对任意实矩阵 $A \in \mathbb{R}^{m\times n}$ 完全适用。因为 $A^\top A \in \mathbb{R}^{n\times n}$ 永远实对称半正定，设其秩为 $r = \mathrm{rank}(A)$，正特征值为 $\sigma_1^2 \ge \dots \ge \sigma_r^2 > 0$，对应标准正交特征向量为 $v_1, \dots, v_r$（称为右奇异向量）。对 $1 \le i \le r$ 定义左奇异向量 $u_i = Av_i / \sigma_i$，利用 $A^\top A v_j = \sigma_j^2 v_j$ 算内积

$$
u_i^\top u_j = \frac{v_i^\top A^\top A v_j}{\sigma_i \sigma_j} = \frac{\sigma_j^2}{\sigma_i \sigma_j} v_i^\top v_j = \delta_{ij}.
$$

因此 $u_1, \dots, u_r$ 自动在 $\mathbb{R}^m$ 中标准正交。零特征值方面，由于 $A^\top A v = 0 \iff \|Av\|_2^2 = 0 \iff Av = 0$，所以 $\ker(A^\top A) = \ker(A)$。取 $v_{r+1}, \dots, v_n$ 为 $\ker(A)$ 的标准正交基，同时把 $\{u_1, \dots, u_r\}$ 扩充为 $\mathbb{R}^m$ 的标准正交基 $\{u_1, \dots, u_m\}$（注意 $\sigma_i = 0$ 时不可再写 $Av_i / \sigma_i$），便有奇异值分解（SVD）

$$
A = U \Sigma V^\top = \sum_{i=1}^r \sigma_i u_i v_i^\top.
$$

其中正交矩阵 $V^\top$ 先把输入旋转到右奇异基，对角阵 $\Sigma$ 沿坐标轴做非负伸缩并在零奇异值处降维，正交矩阵 $U$ 再旋转到输出方向。

<Fig src="/img/m4/l08-p16-svd-geom.jpg" cap="图中把任意矩阵作用拆成三帧，正交阵 V^T 与 U 保持长度与直角不变，唯有对角块矩阵 Sigma 沿正交主轴改变长度" p="L8 P16" />

## 对称阵的奇异值与一般阵反例

把实对称矩阵放进 SVD 框架，奇异值与特征值立刻建立直接联系。设 $A \in \mathbb{R}^{n\times n}$ 为实对称矩阵，按谱分解写作 $A = V\Lambda V^\top$，其中 $\Lambda = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$。因为 $A^\top = A$，直接算出

$$
A^\top A = A^2 = V \Lambda^2 V^\top = V\,\mathrm{diag}(\lambda_1^2, \dots, \lambda_n^2)\,V^\top.
$$

于是 $A^\top A$ 的特征值就是 $\lambda_1^2, \dots, \lambda_n^2$，开非负平方根即得实对称矩阵的奇异值恰好等于其特征值的绝对值（按降序重排，计入重数），即 $\sigma_i(A) = |\lambda_i(A)|$。负特征值的符号被吸收到了左奇异向量里，令 $u_i = \mathrm{sgn}(\lambda_i) v_i$ 即可拼出合法 SVD。

对于一般非对称方阵，这一等式不再成立。最简反例是幂零阵 $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$，它把第二坐标轴送往第一坐标轴，再作用一次便全归零。它的特征多项式为 $t^2 = 0$，特征值全是 $0$，而 $N^\top N = \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$ 的特征值为 $1$ 与 $0$，故奇异值为 $\sigma_1 = 1, \sigma_2 = 0$，与特征值绝对值截然不同。另一个可逆反例是上三角剪切阵 $S = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$，两个特征值都是 $1$，而 $S^\top S = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix}$ 给出特征值 $3 \pm 2\sqrt{2}$，奇异值为 $\sqrt{2} + 1 \approx 2.414$ 与 $\sqrt{2} - 1 \approx 0.414$。

在下面的交互实验室里先操作第一个标签页。先后点击“对称含负特征值”与“剪切阵 (H5 Q1反例)”，再把分解阶段滑块从 $0$ 拖到 $3$，观察对称阵里特征值绝对值与奇异值逐一吻合，而剪切阵特征值全为 $1$ 却把单位圆斜拉成偏心椭圆。

<M4SvdLab />

<ManimPlayer src="/media/m4/m4-svd-geometry.mp4" title="圆经过两次旋转和伸缩变成椭圆" caption="右奇异向量给出输入方向，奇异值给出半轴长度，左奇异向量给出输出方向。" poster="/media/m4/m4-svd-geometry-poster.jpg" />

切到第二个标签页拖动保留秩 $k$，对比“字母 H”与“近单位阵”的保留能量比例、2-范数截断误差 $\sigma_{k+1}$ 与稳定秩的变化，可以直观看出奇异值衰减越快越适合低秩压缩。

## 算子范数、条件数与求根敏感性比较

有了 SVD，衡量矩阵对向量放大能力的算子范数也变得直观。给定向量范数 $\|\cdot\|_p$，诱导出的矩阵算子范数定义为单位球面上的最大拉伸倍率

$$
\|A\|_p = \max_{x \neq 0} \frac{\|Ax\|_p}{\|x\|_p} = \max_{\|x\|_p = 1} \|Ax\|_p.
$$

常用的三个算子范数分别为最大列绝对值和 $\|A\|_1 = \max_j \sum_i |a_{ij}|$、最大行绝对值和 $\|A\|_\infty = \max_i \sum_j |a_{ij}|$，以及谱范数 $\|A\|_2 = \sigma_1$。把所有元素平方求和开根得到 Frobenius 范数 $\|A\|_F = \sqrt{\sum_{i=1}^r \sigma_i^2}$，它满足 $\|A\|_2 \le \|A\|_F \le \sqrt{r}\,\|A\|_2$。

对可逆方阵 $A$，当右端观测值 $b$ 出现扰动 $\Delta b$ 时，真解偏移 $\Delta x = A^{-1}\Delta b$。因为 $\|\Delta x\| \le \|A^{-1}\|\,\|\Delta b\|$ 且 $\|b\| \le \|A\|\,\|x\|$，两式相乘得出相对误差放大上界

$$
\frac{\|\Delta x\|}{\|x\|} \le \|A\|\,\|A^{-1}\| \frac{\|\Delta b\|}{\|b\|} = \kappa(A) \frac{\|\Delta b\|}{\|b\|}.
$$

这里的 $\kappa(A) = \|A\|\,\|A^{-1}\| \ge 1$ 就是条件数，在 2-范数下等于最长轴与最短轴的比值 $\kappa_2(A) = \sigma_1 / \sigma_n$。回头看第 5 章的 $B$ 与正规方程矩阵 $G = B^\top B$，有 $\kappa_2(B) = \sqrt{3}$ 而 $\kappa_2(G) = 3 = \kappa_2(B)^2$，这从奇异值层面定量解释了正规方程为何把病态程度平方放大。此外切忌把行列式极小误认成条件数极大。取 $A = \varepsilon I_2$（$\varepsilon = 10^{-6}$），行列式 $\det(A) = 10^{-12}$ 极接近零，但条件数 $\kappa(A) = \varepsilon \cdot \varepsilon^{-1} = 1$ 处于最良态位置。

把线性方程组 $Ax = b$ 改写成求向量函数 $F(x) = Ax - b = 0$ 的零点，就能直接和一维方程求根的敏感性对照。在一维简单根 $f(r) = 0$ 附近，若函数值残留小误差 $f(r + \Delta r) = \eta$，局部线性化给出 $|\Delta r| \approx |\eta| / |f'(r)|$。导数 $|f'(r)|$ 越接近零，曲线越扁平，同样大小的函数残差就会引发越大的横向根位移。进入多维线性系统，导数矩阵正是 $A$ 本身，当 $\Delta b$ 落在最小奇异向量 $u_n$ 方向时，解误差被放大 $1/\sigma_n$ 倍。最小奇异值 $\sigma_n$ 在高维空间里所扮演的角色，与一维求根里平缓处的斜率 $|f'(r)|$ 如出一辙。

<Fig src="/img/m1/l01-ai-p20-root-cond.jpg" cap="图中左右对比了陡峭与平缓两条直线在相同纵向残差 0.3 下的水平位移，斜率越小根的位置越敏感，正如线性系统中极小奇异值会猛烈放大逆向误差" p="L1-AI P20" />

## 伪逆、低秩逼近与主成分分析

同一张奇异值表还能顺手解决广义求逆与数据压缩两类任务。把紧致 SVD 中全部非零奇异值取倒数，定义 Moore-Penrose 伪逆

$$
A^+ = V \Sigma^+ U^\top = \sum_{i=1}^r \frac{1}{\sigma_i} v_i u_i^\top.
$$

不论方程组超定、欠定还是秩亏，$x^+ = A^+ b$ 都统一给出所有最小二乘解里 2-范数最小的那一个。代入三点路径图的 $B$ 与第 5 章观测向量 $b = (3, -1, 1)^\top$ 验算，算得 $u_1^\top b = \sqrt{6}$ 与 $u_2^\top b = \sqrt{2}$，于是 $B^+ b = \frac{\sqrt{6}}{\sqrt{3}} v_1 + \frac{\sqrt{2}}{1} v_2 = (1, -1)^\top + (1, 1)^\top = (2, 0)^\top$，与高斯消元和 QR 算出的结果完全一致。使用伪逆时须警惕微小的非零奇异值，一旦 $\sigma_r$ 远小于噪声水平，取倒数 $1/\sigma_r$ 会把噪声放大到淹没真实信号，工程中常把低于阈值的极小奇异值直接截断归零。

若目标转向压缩矩阵存储，只保留前 $k$ 个最大奇异项得到截断矩阵 $A_k = \sum_{i=1}^k \sigma_i u_i v_i^\top$。Eckart-Young-Mirsky 定理保证，在所有秩不超过 $k$ 的同型矩阵 $B$ 中，$A_k$ 同时在 2-范数和 Frobenius 范数下取得全局最小误差

$$
\|A - B\|_2 \ge \|A - A_k\|_2 = \sigma_{k+1}, \qquad \|A - B\|_F \ge \|A - A_k\|_F = \sqrt{\sum_{i=k+1}^r \sigma_i^2}.
$$

2-范数最优性的证明非常凝练。取前 $k+1$ 个右奇异向量张成的子空间 $S = \mathrm{span}\{v_1, \dots, v_{k+1}\}$。因 $\mathrm{rank}(B) \le k$，线性映射 $B$ 限制在 $k+1$ 维空间 $S$ 上必有非平凡零空间，故存在单位向量 $x = \sum_{i=1}^{k+1}\alpha_i v_i \in S$ 满足 $Bx = 0$。于是

$$
\|A - B\|_2^2 \ge \|(A - B)x\|_2^2 = \|Ax\|_2^2 = \sum_{i=1}^{k+1} \sigma_i^2 \alpha_i^2 \ge \sigma_{k+1}^2 \sum_{i=1}^{k+1} \alpha_i^2 = \sigma_{k+1}^2.
$$

对 $B$ 只取秩一近似 $B_1 = \sqrt{3}\, u_1 v_1^\top$ 时，2-范数误差等于 $\sigma_2 = 1$，保留了 $3/(3+1) = 75\%$ 的总平方能量。

把这一结论搬到数据分析就得到主成分分析（PCA）。将 $N$ 个已中心化（每列均值为零）的 $d$ 维样本按行排成矩阵 $X \in \mathbb{R}^{N\times d}$，对其做 SVD 得 $X = U\Sigma V^\top$，则样本协方差矩阵化为 $\frac{1}{N-1}X^\top X = V \frac{\Sigma^\top \Sigma}{N-1} V^\top$。前 $k$ 个右奇异向量就是数据方差最大的主成分方向，把样本投影到这 $k$ 维子空间上的重构误差最小，正好等价于截断 SVD。实际应用要留意两点前提，未做中心化会让第一主轴偏往数据重心位置，而面对含有大量缺失值的评分矩阵时，把缺失处硬填为零再做截断 SVD 会严重扭曲原数据语义。

<Fig src="/img/m4/l08-p29-pca-proj.jpg" cap="图中四个均值为零的二维点沿水平第一主轴投影只损失平方误差 2，沿竖直方向投影损失 8，最佳一维降维恰好对应最大奇异方向" p="L8 P29" />

## 总体最小二乘与双侧含噪拟合

第 5 章的普通最小二乘（OLS）假定矩阵 $A$ 精确无误，误差全部来自右端观测向量 $b$。倘若系数矩阵 $A$ 同样沾染测量噪声，就需要允许左右两侧同时微调，寻找扰动矩阵 $E \in \mathbb{R}^{m\times n}$ 和扰动向量 $r \in \mathbb{R}^m$，使总扰动能量 $\|[E, r]\|_F$ 最小且满足 $(A + E)x = b + r$，这就是总体最小二乘（TLS）。

把约束移项并拼成增广矩阵乘积，立刻看出低秩结构

$$
[A + E,\quad b + r]\begin{bmatrix} x \\ -1 \end{bmatrix} = 0.
$$

记增广观测矩阵 $\tilde{A} = [A, b] \in \mathbb{R}^{m\times(n+1)}$，扰动后的增广矩阵 $\tilde{B} = [A+E, b+r]$ 拥有非零零空间向量 $\tilde{x} = (x^\top, -1)^\top$，必然满足 $\mathrm{rank}(\tilde{B}) \le n$，且目标函数恰为 $\|\tilde{A} - \tilde{B}\|_F$。设 $m > n$ 且 $\tilde{A}$ 的 SVD 满足 $\sigma_n > \sigma_{n+1} > 0$，由 Eckart-Young-Mirsky 定理，唯一离 $\tilde{A}$ 最近的秩-$n$ 矩阵就是砍掉末项的 $\tilde{B}^* = \tilde{A}_n = \sum_{i=1}^n \sigma_i u_i v_i^\top$。

因右奇异向量正交，$\tilde{A}_n$ 的一维零空间由末右奇异向量 $v_{n+1}$ 张成。把 $v_{n+1}$ 按前 $n$ 个分量与末分量分块记作 $v_{n+1} = \begin{bmatrix} w \\ \gamma \end{bmatrix}$（$w \in \mathbb{R}^n$，$\gamma \in \mathbb{R}$）。只要 $\gamma \neq 0$，缩放使末分量等于 $-1$ 便读出闭式解

$$
x_{\mathrm{TLS}} = -\frac{1}{\gamma} w.
$$

若 $\gamma = 0$，则无法把末分量归一化为 $-1$（几何上拟合直线趋近竖直），标准 TLS 解不存在。

下面的交互对比器直观展示两种最小二乘的几何区别。拖动直线倾角滑块，或点击“跳至 TLS 最优（SVD）”与“跳至 OLS 最优”按钮，对照两处误差极小值。

<M4TlsVsOlsLab />

可以看到橙色垂直垂距与绿色竖直残差在不同倾角达到极小，当横纵坐标都带噪声时，TLS 给出的斜率比 OLS 略陡，反映了双侧扰动下的最优拟合方向。

::: qa 自测 利用本章算出的关联矩阵 $B = U\Sigma V^\top$，能否不重新解特征方程，直接写出 $3\times 3$ 矩阵 $L = BB^\top$ 的全部特征值与单位特征向量
直接把 $B = U\Sigma V^\top$ 代入 $BB^\top$，利用 $V^\top V = I_2$ 得到 $BB^\top = U(\Sigma \Sigma^\top)U^\top$。其中 $\Sigma \Sigma^\top = \mathrm{diag}(3, 1, 0)$，而 $U$ 是 $3\times 3$ 正交矩阵。因此 $L = BB^\top$ 的特征值立即可读为 $3, 1, 0$，对应的标准正交特征向量正是左奇异向量 $u_1 = \frac{1}{\sqrt{6}}(1, -2, 1)^\top$、$u_2 = \frac{1}{\sqrt{2}}(1, 0, -1)^\top$ 与 $u_3 = \frac{1}{\sqrt{3}}(1, 1, 1)^\top$。
:::

至此，无论是 $LU$、$QR$、Cholesky 还是谱分解与 SVD，我们都在处理可以直接分解的稠密矩阵。然而当路径图或网格扩展到百万个节点时，矩阵变得极度稀疏，做一次 $O(n^3)$ 分解既耗尽时间又破坏稀疏存储。怎样只凭矩阵乘向量就高效解出大型线性系统，下一章便进入线性迭代法与共轭梯度。

参考依据包括 L1-AI P16–20、L6 P9–13、L8 P4–36，以及 Sauer《数值分析（原书第 2 版）》1.3 节（P39–45）、2.3 节（P75–82）与 12.3–12.4 节（P484–494），并可对照 Gilbert Strang《线性代数导论》与 FNC 相关章节。
