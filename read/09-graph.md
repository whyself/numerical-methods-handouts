# 图的谱结构与拉普拉斯矩阵

沿一条路在位置 $0, 1, 2$ 放三个传感器，编号为顶点 $1, 2, 3$，测得读数 $x = (1, 4, 3)^\top$。如果把相邻传感器用无向边连起来，就得到三点路径图 $P_3$，边为 $\{1,2\}$ 与 $\{2,3\}$。

怎样用一个数衡量读数沿边起伏的剧烈程度？把每条边两端差值的平方相加，得到

$$(x_1 - x_2)^2 + (x_2 - x_3)^2 = (1 - 4)^2 + (4 - 3)^2 = 10.$$

若所有读数一起加 $100$，这个量仍是 $10$。从这个二次型出发，矩阵特征值能直接读出图的连通性、画法与分割瓶颈。

## 邻接矩阵的谱、二分图与独立集下界

对 $n$ 点简单无向图 $G = (V, E)$，邻接矩阵 $A \in \mathbb{R}^{n \times n}$ 在 $u, v$ 相邻时取 $A_{uv} = 1$，否则取 $0$。度数矩阵 $D = \mathrm{diag}(d_1, \dots, d_n)$ 记录各点度数 $d_i = \sum_j A_{ij}$。在 $P_3$ 上有

$$A = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

无向图的 $A$ 实对称，特征值全为实数 $\alpha_1 \ge \dots \ge \alpha_n$。对 $P_3$ 解 $-\alpha(\alpha^2 - 2) = 0$ 得 $\sqrt{2}, 0, -\sqrt{2}$。

这个小例子展现了两条一般规律。第一，图是二分图当且仅当邻接谱关于零对称（含重数）。若图是二分图，把两部顶点分块后 $A = \begin{pmatrix} 0 & B \\ B^\top & 0 \end{pmatrix}$，任一特征向量 $(x^\top, y^\top)^\top$ 对应特征值 $\alpha$ 时，$(x^\top, -y^\top)^\top$ 对应 $-\alpha$ 且保持线性无关。反之，若谱关于零对称，则任意奇数 $k$ 满足 $\mathrm{tr}(A^k) = \sum_i \alpha_i^k = 0$。因对角元 $(A^k)_{ii} \ge 0$ 计数长 $k$ 的闭路条数，迹为零说明图中无奇环，必为二分图。完全图 $K_n$（$A = \mathbf{1}\mathbf{1}^\top - I$）的特征值为 $n - 1$ 和 $n - 1$ 重的 $-1$，在 $n \ge 3$ 时谱不对称，正对应三角形存在。

第二，记平均度 $d_{\mathrm{avg}} = \frac{2|E|}{|V|}$、最大度 $d_{\max}$，任意无向图都满足 $d_{\mathrm{avg}} \le \alpha_1 \le d_{\max}$（$P_3$ 上为 $\frac{4}{3} < \sqrt{2} < 2$）。右半边取 $Av = \alpha_1 v$ 中绝对值最大的正分量 $v_j$，得 $\alpha_1 v_j = \sum_{i:\, ij\in E} v_i \le d_j v_j \le d_{\max} v_j$，连通图取等当且仅当图正则。左半边在瑞利商 $\alpha_1 = \max_{x \neq 0}\frac{x^\top A x}{x^\top x}$ 中代入全 $1$ 向量 $\mathbf{1}$，立刻得 $\frac{\mathbf{1}^\top A \mathbf{1}}{\mathbf{1}^\top \mathbf{1}} = \frac{2|E|}{|V|} = d_{\mathrm{avg}}$。

由此还能导出独立数下界。图的独立数 $\mathrm{ind}(G)$ 是最大两两不相邻点集的大小。对任意非空诱导子图 $H$，将其主特征向量在其余点补零代入原图瑞利商，立得单调性 $\alpha_1(H) \le \alpha_1(G)$。构造贪心算法，初始令 $H = G, I = \varnothing$，只要 $H$ 非空，就选当前最小度点 $u$ 加入 $I$ 并删去 $u$ 及其在 $H$ 中的全部邻居。每轮选出的点满足

$$d_{\min}(H) \le d_{\mathrm{avg}}(H) \le \alpha_1(H) \le \alpha_1(G).$$

因度数是整数，每轮至多删去 $\lfloor \alpha_1 \rfloor + 1$ 个点，总计 $|I|$ 轮删完 $|V|$ 个点，故 $\mathrm{ind}(G) \ge |I| \ge \frac{|V|}{\lfloor \alpha_1 \rfloor + 1}$。算法运行中只需维护最小度，不必先求 $\alpha_1$。

在下面实验中切换星图、不规则图与 3-正则图，反复点「贪心选下一点」或「一键跑完」。观察三明治数轴上 $\alpha_1$ 的位置，星图 $S_6$ 中 $1.67 < \sqrt{5} < 5$ 差距明显，3-正则图上三点重合。

<M6AdjBoundGreedyLab />

## 拉普拉斯矩阵、连通分量与多项式伪逆

对边 $e = \{u, v\}$，定义向量 $b_e \in \mathbb{R}^n$ 在第 $u$ 维取 $1$、第 $v$ 维取 $-1$、其余取 $0$，单边矩阵 $L_e = b_e b_e^\top$。全图拉普拉斯矩阵定义为

$$L = D - A = \sum_{e \in E} L_e = \sum_{e \in E} b_e b_e^\top.$$

对 $d$-正则图有 $L = dI - A$，两者特征空间相同，但非正则图一般不同。

<Fig src="/img/m6/l11-p10-le.jpg" cap="图中给出单条边的拉普拉斯矩阵，仅在两端对角位取 1、交叉位取 -1，把全部边相加即得全图拉普拉斯矩阵" p="L11 P10" />

对任意 $x \in \mathbb{R}^n$，展开得 $x^\top L x = \sum_{\{u,v\} \in E} (x_u - x_v)^2 \ge 0$，故 $L$ 半正定且 $L\mathbf{1} = 0$，特征值记为 $0 = \lambda_1 \le \dots \le \lambda_n$。在 $P_3$ 上，

$$L = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{pmatrix},$$

其特征值为 $0, 1, 3$，对应单位特征向量为 $\frac{1}{\sqrt{3}}(1,1,1)^\top$、$\frac{1}{\sqrt{2}}(1,0,-1)^\top$ 与 $\frac{1}{\sqrt{6}}(1,-2,1)^\top$。

若 $Lw = 0$，则 $w^\top L w = 0$，每条边两端取值相等，沿路径传递知每个连通分量内部必取常数。设图有 $m$ 个连通分量 $C_1, \dots, C_m$，则各分量指示向量 $\mathbf{1}_{C_1}, \dots, \mathbf{1}_{C_m}$ 构成零空间 $\ker(L)$ 的正交基。因此零特征值重数恰好等于连通分量个数，图连通当且仅当 $\lambda_2 > 0$。

已知 $\ker(L)$ 的任意一组基 $u_1, \dots, u_m$，怎样还原所有连通分量？把列向量拼成 $n \times m$ 矩阵 $U = [u_1, \dots, u_m]$，记顶点 $i$ 的第 $i$ 行为 $r_i$。两顶点 $i, j$ 同分量当且仅当 $r_i = r_j$。若同分量，每个 $u_t \in \ker(L)$ 在两点等值，故 $r_i = r_j$。反之，若 $i \in C_a, j \notin C_a$，因 $\mathbf{1}_{C_a} \in \ker(L)$ 可写作 $Uc$，比较第 $i, j$ 维得 $r_i c = 1 \neq 0 = r_j c$，必有 $r_i \neq r_j$。于是只需把 $U$ 的 $n$ 行按字典序排序或哈希归类，相等行归为一组，即输出全部 $m$ 个分量。

虽然 $L$ 不可逆，但可在 $(\ker L)^\perp$ 上构造多项式伪逆。设 $L$ 有 $k$ 个互异非零特征值 $\mu_1, \dots, \mu_k$。由拉格朗日插值存在唯一的次数不超过 $k - 1$ 的多项式 $p(t)$ 使 $\mu_i p(\mu_i) = 1$。将 $L$ 的标准正交特征基分为零特征基 $B_0$ 与非零特征基 $B_+$。因矩阵多项式仅把特征值 $\lambda$ 映为 $p(\lambda)$，对任意 $v \in B_+$ 有 $Lp(L)v = \mu p(\mu)v = v$（对 $v \in B_0$ 则得 $0$）。任取 $\vec{x} \in (\ker L)^\perp$ 展开为 $\vec{x} = \sum_{v \in B_+} c_v v$，立刻得 $Lp(L)\vec{x} = \vec{x}$。

在 $P_3$ 上手算验证。非零特征值为 $1$ 与 $3$，一次插值多项式为 $p(t) = \frac{t-3}{1-3}\cdot 1 + \frac{t-1}{3-1}\cdot \frac{1}{3} = \frac{4 - t}{3}$。取 $b = (1, -1, 0)^\top \perp \mathbf{1}$，由 $Lb = (2, -3, 1)^\top$ 算出 $p(L)b = \frac{4b - Lb}{3} = \frac{1}{3}(2, -1, -1)^\top$，代回恰有 $L \cdot p(L)b = b$。它在 $(\ker L)^\perp$ 上与 Moore–Penrose 伪逆 $L^\dagger = \sum_{\lambda_j > 0}\frac{1}{\lambda_j}v_j v_j^\top$ 完全一致。

在下面面板左侧，看橙色插值曲线 $p(\lambda)$ 如何在 $\lambda = 1, 2, 4$ 处钉住蓝色曲线 $1/\lambda$。右侧切换「任意混合基」与「标准 0/1 指示基」，再点「按行指纹分组」，观察基向量被混合后同分量行依然完全相同。

<M6KernelComponentsLab />

## 归一化拉普拉斯与谱图嵌入

要把连通图 $G$（$d_i > 0$）画到直线上，给各点赋坐标 $x_i$ 并最小化边起伏能量 $x^\top L x$。为避免全部塌缩到同一常数点，施加两条度数加权约束，即固定加权分散度 $\sum_i d_i x_i^2 = 1$ 与加权重心 $\sum_i d_i x_i = 0$。令 $z = D^{1/2}x$ 并定义归一化拉普拉斯矩阵

$$\mathcal{L} = D^{-1/2} L D^{-1/2} = I - D^{-1/2} A D^{-1/2}.$$

代回即得 $z^\top \mathcal{L} z = x^\top L x$ 与 $\|z\|_2^2 = x^\top D x$，故瑞利商化为

$$\frac{z^\top \mathcal{L} z}{\|z\|_2^2} = \frac{\sum_{\{i,j\}\in E} (x_i - x_j)^2}{\sum_{i=1}^n d_i x_i^2}.$$

正交约束 $z \perp D^{1/2}\mathbf{1}$ 展开正是 $\sum_i d_i x_i = 0$，表明按度数加权的质心固定在原点，消去整体平移自由度。

因 $\mathcal{L}(D^{1/2}\mathbf{1}) = 0$，连通图上 $\mathcal{L}$ 的特征值满足 $0 = \lambda_1 < \lambda_2 \le \dots \le \lambda_n \le 2$，第一标准正交特征向量为 $v_1 = D^{1/2}\mathbf{1} / \sqrt{2|E|}$。在 $\|z\|_2 = 1$ 且 $z \perp v_1$ 下展开 $z = \sum_{k=2}^n c_k v_k$（$\sum c_k^2 = 1$），有 $z^\top \mathcal{L} z = \sum_{k=2}^n \lambda_k c_k^2 \ge \lambda_2$，取 $z = \pm v_2$ 达最小，对应原坐标 $x = D^{-1/2}v_2$。

若画在二维平面，取两坐标向量 $z^{(1)}, z^{(2)} \perp D^{1/2}\mathbf{1}$，满足单位长且彼此正交，最小化 $(z^{(1)})^\top \mathcal{L} z^{(1)} + (z^{(2)})^\top \mathcal{L} z^{(2)}$。记 $w_k = \langle z^{(1)}, v_k\rangle^2 + \langle z^{(2)}, v_k\rangle^2$，它是单位向量 $v_k$ 在两向量所张二维子空间上的投影平方长，满足 $0 \le w_k \le 1$ 且 $\sum_{k=2}^n w_k = 2$。由此得

$$\sum_{k=2}^n \lambda_k w_k \ge \lambda_2 w_2 + \lambda_3(2 - w_2) = (\lambda_2 - \lambda_3)w_2 + 2\lambda_3 \ge \lambda_2 + \lambda_3.$$

取 $z^{(1)} = v_2, z^{(2)} = v_3$（或 $\{v_2, v_3\}$ 平面内任意标准正交基）达最小总能量 $\lambda_2 + \lambda_3$，原坐标为 $x^{(1)} = D^{-1/2}v_2$ 与 $x^{(2)} = D^{-1/2}v_3$。

在非正则图 $P_3$ 上手算，$\mathcal{L}$ 特征值为 $0, 1, 2$，单位特征向量是 $\frac{1}{2}(1, \sqrt{2}, 1)^\top$、$\frac{1}{\sqrt{2}}(1, 0, -1)^\top$ 和 $\frac{1}{2}(1, -\sqrt{2}, 1)^\top$。一维嵌入 $x^{(1)} = \frac{1}{\sqrt{2}}(1, 0, -1)^\top$ 把三点依次排开。而 $x^{(2)} = D^{-1/2}v_3 = \frac{1}{2}(1, -1, 1)^\top$ 的加权和为 $1\cdot\frac{1}{2} + 2\cdot(-\frac{1}{2}) + 1\cdot\frac{1}{2} = 0$，普通均值却是 $\frac{1}{6} \neq 0$。

下面实验中，先在「哑铃图」拖动「连续扰动对比」滑块观察瑞利商升高。再切到「非正则图（检验重心）」，对比加权和恒为 $0$ 而普通均值非零。最后切到「环图 $C_6$」并选「2D 平面嵌入」，看 $(v_2, v_3)$ 自动还原出正六边形。

<M6SpectralDrawingLab />

<ManimPlayer src="/media/m6/m6-spectral-embedding.mp4" title="从特征向量坐标画出一张图" caption="第二和第三小特征方向分别给出一维、二维谱嵌入坐标。" poster="/media/m6/m6-spectral-embedding-poster.jpg" />

## 从精确连通到稀疏割与 Cheeger 直观

当哑铃图左右两团只靠一条桥边相连时，$\lambda_2(\mathcal{L}) \approx 0.0965$ 非常靠近零。为量化“几乎断开”，对顶点集 $S \subseteq V$ 定义体积 $\mathrm{vol}(S) = \sum_{v \in S} d_v$，边界边集 $\delta(S)$ 为跨出 $S$ 的边，导纳与全图导纳定义为

$$\phi(S) = \frac{|\delta(S)|}{\mathrm{vol}(S)}, \qquad \phi(G) = \min_{S:\, \mathrm{vol}(S) \le m} \phi(S) \in [0, 1].$$

$\phi(G)$ 很小表示存在稀疏割，$\phi(G)$ 有正常数下界时称为扩张图。Cheeger 不等式将 $\lambda_2 = \lambda_2(\mathcal{L})$ 与 $\phi(G)$ 双向夹紧

$$\frac{\lambda_2}{2} \le \phi(G) \le \sqrt{2\lambda_2}.$$

<Fig src="/img/m6/l11-p19-spectral-part.jpg" cap="图中列出谱划分算法步骤，先求归一化拉普拉斯第二特征向量，再按坐标排序扫描前缀割找出最小导纳" p="L11 P19" />

<Fig src="/img/m6/l11-p21-cheeger.jpg" cap="图中公式给出 Cheeger 不等式，左侧来自连续松弛，右侧开平方对应将连续向量排序舍入为离散集合的损失" p="L11 P21" />

在 $d$-正则图上最易看出两端的直觉。左侧容易方向因为 $\lambda_2$ 把稀疏割的 $0\text{—}1$ 指示向量松弛为任意实向量，放宽限制后极小值更小，立得 $\lambda_2 \le 2\phi(G)$。右侧困难方向把连续解 $v_2$ 按坐标从大到小排开做阈值切分（即上图谱划分算法），必在 $n - 1$ 个前缀割里找到导纳不超过 $\sqrt{2\lambda_2}$ 的切口。

::: qa 给定非正则图归一化拉普拉斯零空间 $\ker(\mathcal{L})$ 的一组基 $w_1, \dots, w_m$，还能直接把行向量完全相等的顶点归入同一连通分量吗？
不能。$\ker(\mathcal{L})$ 由各连通分量对应的向量 $D^{1/2}\mathbf{1}_{C_a}$ 张成。设 $W = [w_1, \dots, w_m]$ 的第 $i$ 行为 $q_i$，同分量内两顶点 $i, j$ 满足 $q_i / \sqrt{d_i} = q_j / \sqrt{d_j}$，两行按度数平方根成正比。若度数不同，两行数值并不相等。必须先把各基向量左乘 $D^{-1/2}$ 还原为 $\ker(L)$ 的基，或把 $W$ 的每行单位化后再比较归类。
:::

这一章对图矩阵只作用了一次，就读出了连通性、画法与瓶颈割。如果把图变成道路、每步随机迈向邻居并反复作用矩阵，画图时最平缓的那个特征方向在漫步时会表现如何？下一章转向图上随机游走与混合时间。

*参考依据*　刘景铖《计算方法》第 11 讲 PDF 第 5–21 页，作业 6 第 1、2、4 题，Daniel A. Spielman《Spectral and Algebraic Graph Theory》拉普拉斯矩阵、谱嵌入与 Cheeger 不等式相关章节。
