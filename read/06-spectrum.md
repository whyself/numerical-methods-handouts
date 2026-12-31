# 对称谱分解与特征值迭代

拿上一章三点路径图留下的矩阵 $G = B^\top B = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ 做一次简单实验。从初值 $x^{(0)} = (1, 0)^\top$ 出发，反复左乘 $G$，依次得到 $Gx^{(0)} = (2, -1)^\top$，$G^2 x^{(0)} = (5, -4)^\top$，$G^3 x^{(0)} = (14, -13)^\top$。每次把向量按长度归一化，会发现它迅速靠向直线方向 $\frac{1}{\sqrt{2}}(1, -1)^\top$。

换一个初值 $(1, 1)^\top$ 再乘 $G$，结果恰好还是 $(1, 1)^\top$，连长度都纹丝不动。为什么任意向量连乘 $G$ 之后都会倒向同一个方向，而另一些特定方向乘完后原地保持不变？只要找到这些只伸缩不偏转的特征方向，矩阵的作用就会彻底清晰。

## 对称谱分解与特征值定位

对于实方阵 $A \in \mathbb{R}^{n\times n}$，若标量 $\lambda$ 与非零向量 $v$ 满足 $Av = \lambda v$，称 $\lambda$ 为特征值，$v$ 为特征向量。一般矩阵可能有复特征值，甚至缺少足够的线性无关特征向量。实对称矩阵（$A^\top = A$）的谱定理保证其全部特征值为实数，且存在两两标准正交的特征向量 $v_1, \dots, v_n$ 构成 $\mathbb{R}^n$ 的基。排成正交阵 $V = [v_1, \dots, v_n]$（$V^\top V = VV^\top = I$）与对角阵 $D = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$，便有谱分解

$$
A = VDV^\top = \sum_{i=1}^n \lambda_i v_i v_i^\top.
$$

其中 $v_i v_i^\top$ 是向直线 $\mathrm{span}\{v_i\}$ 的正交投影算子。把 $G = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ 代入特征方程 $\det(tI - G) = (t-2)^2 - 1 = (t-1)(t-3) = 0$，立即解出两个实特征值 $\lambda_1 = 1$ 与 $\lambda_2 = 3$，对应标准正交特征向量为

$$
v_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \end{bmatrix}, \qquad v_2 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ -1 \end{bmatrix}.
$$

把开篇的初值拆成 $x^{(0)} = (1, 0)^\top = \frac{1}{\sqrt{2}}v_1 + \frac{1}{\sqrt{2}}v_2$，连乘 $k$ 次就化为 $G^k x^{(0)} = \frac{1}{\sqrt{2}}(1^k v_1 + 3^k v_2)$。随着 $k$ 增大，$3^k$ 远远压过 $1^k$，向量自然贴紧 $v_2$ 方向。

<Fig src="/img/m4/l07-p11-spectral.jpg" cap="图中展示了正交基变换 y = V^T x 如何把原坐标系里耦合的矩阵乘法变成特征坐标系中各分量独立的标量伸缩" p="L7 P11" />

在计算精确特征值之前，Gershgorin 圆盘定理可先快速框定谱的范围。对复方阵 $A = (a_{ij})$，以对角元 $a_{ii}$ 为圆心、同行非对角元绝对值之和 $R_i = \sum_{j \neq i}|a_{ij}|$ 为半径作闭圆盘 $D_i = \{z \in \mathbb{C} \mid |z - a_{ii}| \le R_i\}$，则全部特征值落在 $\bigcup_{i=1}^n D_i$ 内。证明只需三行。取特征对 $(\lambda, v)$ 及绝对值最大分量下标 $i$（$|v_i| = \max_j |v_j| > 0$），写开 $(\lambda - a_{ii})v_i = \sum_{j \neq i} a_{ij} v_j$，两边同除 $v_i$ 取绝对值并用 $|v_j/v_i| \le 1$ 即得 $|\lambda - a_{ii}| \le R_i$。套在 $G$ 上，两行圆盘与实轴交集均为 $[1, 3]$，紧包特征值 $1$ 和 $3$，并一步确认 $G$ 正定。

## Rayleigh 商与 Courant-Fischer 极值刻画

给定实对称阵 $A$ 和非零向量 $x$，定义 Rayleigh 商

$$
R_A(x) = \frac{x^\top A x}{x^\top x}.
$$

将 $x$ 沿标准正交特征基展开为 $x = \sum_{i=1}^n \alpha_i v_i$，并记权重 $w_i = \alpha_i^2 / \sum_{j=1}^n \alpha_j^2$，则 $w_i \ge 0$ 且 $\sum_{i=1}^n w_i = 1$，Rayleigh 商写成

$$
R_A(x) = \sum_{i=1}^n w_i \lambda_i.
$$

它是全部特征值的加权平均。若将实对称阵的特征值按升序排为 $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$，则对一切非零向量都有 $\lambda_1 \le R_A(x) \le \lambda_n$，最小与最大特征值分别在 $v_1$ 与 $v_n$ 处取到。此外，给定单位近似特征向量 $x$ 时，使残差范数 $\|Ax - \mu x\|_2$ 最小的标量恰好是 $\mu = R_A(x)$，并且实对称性保证了可验证的残差误差界

$$
\min_{1 \le j \le n} |\lambda_j - \mu| \le \|Ax - \mu x\|_2.
$$

因为 $\|Ax - \mu x\|_2^2 = \sum_{i=1}^n \alpha_i^2 (\lambda_i - \mu)^2 \ge \min_j |\lambda_j - \mu|^2 \sum_{i=1}^n \alpha_i^2$ 即可立证。这一界依赖矩阵对称或正规。反例是 $M = \begin{bmatrix} 0 & 100 \\ 0 & 0 \end{bmatrix}$，其唯一特征值为 $0$，取单位向量 $x = (1, 0.01)^\top / \sqrt{1.0001}$，算得 $\mu \approx 0.9999$ 且残差 $\|Mx - \mu x\|_2 \approx 0.01$，但 $\mu$ 离真特征值 $0$ 相差近 $1$。

在下面的交互实验室里操作验证。在“L7 P17 正定阵”下向右拖动非对角耦合滑块 $\varepsilon$，观察三个圆盘在复平面扩张，越过 $\mathrm{Re}=0$ 虚线后圆盘便无法单靠对角占优断定正定性。

<M4GershgorinRayleighLab />

再切到“不定对称阵”并拖动试探方向角 $\theta$，可以看到右侧曲线 $R_A(x(\theta))$ 始终夹在最小与最大特征值水平虚线之间，且每处绿色竖直残差带都跨过至少一条特征值虚线。

回到极值问题。把权重全压在最小方向得到 $\lambda_1$，若强制要求向量正交于 $v_1$，最小可达值就是第二小特征值 $\lambda_2$。为了摆脱对未知前序特征向量的依赖，Courant-Fischer 极小极大定理用子空间维数刻画任意第 $k$ 小特征值

$$
\lambda_k = \min_{\dim U = k} \max_{x \in U \setminus \{0\}} R_A(x) = \max_{\dim W = n - k + 1} \min_{x \in W \setminus \{0\}} R_A(x).
$$

证明第一条等式只用到维数交集。任取一个 $k$ 维子空间 $U$，考察由后 $n - k + 1$ 个特征向量张成的子空间 $V_{\ge k} = \mathrm{span}\{v_k, \dots, v_n\}$。因为 $\dim U + \dim V_{\ge k} = n + 1 > n$，两者必存在非零交向量 $x \in U \cap V_{\ge k}$。这个 $x$ 只含 $v_k, \dots, v_n$ 分量，故 $R_A(x) \ge \lambda_k$，于是每个 $k$ 维子空间内的最大值都至少是 $\lambda_k$。反过来取 $U^* = \mathrm{span}\{v_1, \dots, v_k\}$ 时最大值恰为 $\lambda_k$，等式得证。第二条等式把 $V_{\ge k}$ 换作 $\mathrm{span}\{v_1, \dots, v_k\}$ 完全对称。

## 矩阵多项式、Cayley-Hamilton 与逆的多项式表示

把矩阵反复作用推广到任意多项式 $p(t) = c_0 + c_1 t + \dots + c_m t^m$，定义 $p(A) = c_0 I + c_1 A + \dots + c_m A^m$。只要 $Av = \lambda v$，立刻有 $p(A)v = p(\lambda)v$。对实对称矩阵而言，这给出

$$
p(A) = V p(D) V^\top = \sum_{i=1}^n p(\lambda_i) v_i v_i^\top.
$$

多项式保持对称矩阵的特征方向不变，只把每个特征值改写成 $p(\lambda_i)$。需留意若不同特征值被映到同一个数值，对应的特征空间会合并扩大，例如 $A = \mathrm{diag}(1, -1)$ 与 $p(t) = t^2$ 会算出 $p(A) = I$，此时任意非零向量都成了特征向量。

特别取 $A$ 的 $n$ 次特征多项式 $q_A(t) = \det(A - tI) = c_0 + c_1 t + \dots + c_n t^n$，Cayley-Hamilton 定理断言矩阵满足自身的特征方程，即 $q_A(A) = 0$。当 $A$ 可对角化时证明很直接，因为每个特征向量都满足 $q_A(A)v_i = q_A(\lambda_i)v_i = 0$，而特征向量构成全空间的基，故 $q_A(A)$ 必为零矩阵。一般不可对角化矩阵可借 Jordan 标准形或可对角化矩阵的稠密性极限同样得证。

当 $A$ 可逆时，常数项 $c_0 = q_A(0) = \det(A) \neq 0$。把等式 $c_0 I + c_1 A + \dots + c_n A^n = 0$ 两边同乘 $A^{-1}$ 并移项，立刻把逆矩阵写成次数不超过 $n - 1$ 的矩阵多项式

$$
A^{-1} = -\frac{1}{\det(A)}\bigl(c_1 I + c_2 A + \dots + c_n A^{n-1}\bigr).
$$

用 $G = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ 检验。特征多项式 $q_G(t) = t^2 - 4t + 3$，直接验算 $G^2 - 4G + 3I = 0$，移项得 $G^{-1} = \frac{1}{3}(4I - G) = \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$。直接算特征多项式代价过高，但这条性质说明 $A^{-1}b$ 总落在 $\{b, Ab, \dots, A^{n-1}b\}$ 张成的空间里，第 8 章的大规模迭代正是靠低次多项式逼近它。

## 幂法、移位逆迭代与 Rayleigh 商迭代

数值软件不靠展开 $\det(tI - A) = 0$ 求根，因为高次多项式的根对系数微扰极敏感（如 Wilkinson 多项式），每算一次行列式耗费 $O(n^3)$，且极小行列式也不代表靠近特征值。实用算法从归一化幂法出发

$$
w^{(k+1)} = A x^{(k)}, \qquad x^{(k+1)} = \frac{w^{(k+1)}}{\|w^{(k+1)}\|_2}.
$$

每步归一化既防上溢下溢，也无需预知特征值。本节按模长降序记 $|\lambda_1| \ge |\lambda_2| \ge \dots \ge |\lambda_n|$。当 $|\lambda_1| > |\lambda_2|$ 且初值 $x^{(0)} = \sum_{i=1}^n \alpha_i v_i$ 满足 $\alpha_1 \neq 0$ 时，展开得

$$
A^k x^{(0)} = \lambda_1^k \left(\alpha_1 v_1 + \sum_{i=2}^n \alpha_i \left(\frac{\lambda_i}{\lambda_1}\right)^k v_i\right).
$$

非主导分量以 $|\lambda_2/\lambda_1|^k$ 指数衰减，存在常数 $C$ 使 $\min_{\pm}\|x^{(k)} - (\pm v_1)\|_2 \le C|\lambda_2/\lambda_1|^k$。拿 $G$ 从 $x^{(0)} = (1, 0)^\top$ 算两步，先得 $x^{(1)} = \frac{1}{\sqrt{5}}(2, -1)^\top$、$R_G(x^{(1)}) = \frac{14}{5} = 2.8$，再得 $x^{(2)} = \frac{1}{\sqrt{41}}(5, -4)^\top$、$R_G(x^{(2)}) = \frac{122}{41} \approx 2.976$，迅速逼近 $\lambda_{\max} = 3$。

<Fig src="/img/m4/l07-p33-power-rate.jpg" cap="图中对比了两组对角阵的次大与最大特征值绝对值之比，比值为 0.50 时每步误差减半，比值为 0.975 时收敛极其缓慢" p="L7 P33" />

若最大模特征值不唯一，幂法会分两种情形。当 $\lambda_1 = \lambda_2$ 且矩阵可对角化时，只要初值在主特征平面上有非零投影，序列收敛到 $\alpha_1 v_1 + \alpha_2 v_2$ 的单位方向，它仍是 $\lambda_1$ 的特征向量，只是方向取决于初值。若 $\lambda_1 = -\lambda_2 > 0$（如 $\mathrm{diag}(3, -3)$ 与初值 $\frac{1}{\sqrt{2}}(1, 1)^\top$），奇偶步分别趋向 $\alpha_1 v_1 \pm \alpha_2 v_2$，序列永久震荡，须对平移阵 $A + \sigma I$（$\sigma > 0$）做幂法破局。

如果想求指定位置 $q$ 附近的特征值 $\lambda_j$ 而非模最大特征值，对 $(A - qI)^{-1}$ 做幂法即得移位逆迭代

$$
(A - qI) y^{(k+1)} = x^{(k)}, \qquad x^{(k+1)} = \frac{y^{(k+1)}}{\|y^{(k+1)}\|_2}.
$$

新特征值为 $1/(\lambda_i - q)$，离 $q$ 最近的 $\lambda_j$ 成为绝对主峰，衰减比为 $\max_{i\neq j}\frac{|\lambda_j - q|}{|\lambda_i - q|}$。对 $G$ 取 $q = 1.2$ 锁定特征值 $1$，衰减比从 $1/3$ 缩到 $1/9$。固定 $q$ 时只需做一次 $A - qI$ 的带选主元 $LU$ 分解，每步 $O(n^2)$ 回代。若每步把位移换成当前 Rayleigh 商 $\mu_k = R_A(x^{(k)})$，即 Rayleigh 商迭代（RQI）。因对称阵的 Rayleigh 商误差为方向夹角 $\theta$ 的平方 $O(\theta^2)$，送入逆迭代后误差一步缩成 $O(\theta^3)$，实现局部三次收敛。

在下面的交互实验室里操作验证。先停在“$\lambda_1 = -\lambda_2$”标签连点“迭代 1 步”，看左侧投影轨迹在两对称点间来回跳动且对数误差曲线横平不降。

<M4PowerIterationLab />

接着切到“位移逆迭代 / RQI”，把位移 $q$ 调到 $2.8$ 附近并勾选启用 RQI，连点三四次迭代即可看到右侧误差曲线骤降至 $10^{-14}$ 底部。

## 全谱求解与 QR 迭代

想要一口气求出实对称矩阵的全部 $n$ 个特征值，主力算法是基本 QR 迭代。令 $A_0 = A$，每一步做一次 QR 分解，再把两个因子颠倒顺序相乘

$$
A_k = Q_k R_k, \qquad A_{k+1} = R_k Q_k.
$$

因为 $R_k = Q_k^\top A_k$，所以 $A_{k+1} = Q_k^\top A_k Q_k$。这是一次正交相似变换，矩阵的对称性与全部特征值丝毫不变，只是换到了越来越接近特征向量基的坐标系中，使非对角元素逐渐萎缩。

拿 $G = A_0 = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$ 手算第一步。第一列长度为 $\sqrt{5}$，得标准正交阵 $Q_0 = \frac{1}{\sqrt{5}}\begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}$ 与上三角阵 $R_0 = Q_0^\top A_0 = \frac{1}{\sqrt{5}}\begin{bmatrix} 5 & -4 \\ 0 & 3 \end{bmatrix}$。颠倒相乘算出

$$
A_1 = R_0 Q_0 = \frac{1}{5}\begin{bmatrix} 14 & -3 \\ -3 & 6 \end{bmatrix} = \begin{bmatrix} 2.8 & -0.6 \\ -0.6 & 1.2 \end{bmatrix}.
$$

核对迹 $2.8 + 1.2 = 4$ 与行列式 $2.8 \times 1.2 - 0.36 = 3$，两者纹丝不动，而非对角元从 $-1$ 跌至 $-0.6$，对角元已明显靠向特征值 $3$ 和 $1$。记累积正交阵 $Z_k = Q_0 Q_1 \cdots Q_{k-1}$，则 $A Z_k = Z_k A_k = Z_{k+1} R_k$，说明 QR 迭代在暗中同步完成了全空间的正交同时迭代，把幂迭代从单个方向推广到了全部 $n$ 个正交方向。

<Fig src="/img/m4/l09f-p26-qr-decay.jpg" cap="图中折线展示了二阶对称阵的非对角元在基本 QR 迭代下的指数衰减过程，右侧附注提示正交相似本身并不保证所有矩阵都对角收敛" p="L9(Fall) P26" />

基本 QR 迭代也存在失效反例。对于对称置换阵 $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$，它正交且特征值为 $+1$ 与 $-1$，取 $Q_0 = A, R_0 = I$ 后反乘得到 $A_1 = A$，无论算多少步都停在原地。实际计算中，一方面先用 Householder 正交相似变换把实对称阵化为三对角阵，将每步 QR 分解的复杂度从 $O(n^3)$ 压降到 $O(n)$，另一方面改用带位移 QR 迭代 $A_k - \mu_k I = Q_k R_k$ 与 $A_{k+1} = R_k Q_k + \mu_k I$，既保持正交相似又打破等模僵局并获得超线性加速。

::: qa 自测 已知三阶实对称阵的特征值为 $1, 4, 9$，想用固定位移逆迭代求对应于 $\lambda = 4$ 的特征向量，位移 $q$ 的允许取值范围是什么，为何 $q$ 越靠近 $4$ 收敛越快但不能恰好等于 $4$
移位逆迭代把特征值映成 $\frac{1}{1-q}$、$\frac{1}{4-q}$ 与 $\frac{1}{9-q}$。要让 $\frac{1}{4-q}$ 成为唯一模最大特征值，必须同时满足 $|4 - q| < |1 - q|$ 且 $|4 - q| < |9 - q|$，并避开奇异点 $q = 4$。解这两个不等式得到 $q > 2.5$ 且 $q < 6.5$，因此允许区间为 $(2.5, 6.5) \setminus \{4\}$。当 $q$ 贴近 $4$ 时，衰减比 $\max\left\{\frac{|4-q|}{|1-q|}, \frac{|4-q|}{|9-q|}\right\}$ 趋近于 $0$，只需极少步数即可达到极高精度，若恰好取 $q = 4$ 则 $A - 4I$ 奇异不可解，实现中需监控残差 $\|Ax - qx\|_2$ 及时停机。
:::

至此，实对称方阵 $G = B^\top B$ 已经靠正交特征基完全解耦。然而最初的三点路径关联矩阵 $B \in \mathbb{R}^{3\times 2}$ 连方阵都算不上，输入在二维、输出在三维，没法直接谈特征向量。怎样把对称谱分解这套武器推广到任意形状的矩阵，下一章就从输出向量的长度出发构造奇异值分解。

参考依据包括 L7 P4–36、L9 P2–7、L9(Fall) P5–37，以及 Sauer《数值分析（原书第 2 版）》12.1–12.2 节（P465–477）。
