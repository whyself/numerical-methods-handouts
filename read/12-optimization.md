# 微分、自动微分与凸优化

回到三点路径图 $P_3$（$1\text{—}2\text{—}3$）与传感器读数 $v = (1, 4, 3)^\top$。如果怀疑中间读数混入了噪声，想估计一组既贴近观测又沿边平缓的新读数 $x \in \mathbb{R}^3$，可以把第 9 章的拉普拉斯能量直接写进目标函数

$$\min_{x \in \mathbb{R}^3} \frac{1}{2}\|x - v\|_2^2 + \frac{\lambda}{2} x^\top L x \qquad (\lambda > 0).$$

令梯度为零得 $(I + \lambda L)x = v$。按 $L$ 的特征值 $0, 1, 3$ 分解，各特征方向分量被乘上 $\frac{1}{1 + \lambda \lambda_k}$，常数方向原样保留，高频震荡衰减最多。取 $\lambda = 1$，解得 $x^* = (2, 3, 3)^\top$，既守住平均高度又压平了尖峰。

无论是这里的去噪、前面的谱嵌入，还是后面的直线拟合，本质上都在确定变量、可行约束与目标函数。本章解决连续优化的三个基础问题，即如何高效求多变量导数、如何用凸性判定全局最优，以及目标含不可微范数时怎样精确求解。

## 多元微分、Jacobian 与局部线性化

对映射 $f:\, \mathbb{R}^n \to \mathbb{R}^m$，若在 $x \in \mathbb{R}^n$ 处存在矩阵 $J_f(x) \in \mathbb{R}^{m \times n}$，使任意微小扰动 $h \in \mathbb{R}^n$ 满足

$$f(x + h) = f(x) + J_f(x)h + o(\|h\|_2),$$

则称 $f$ 在 $x$ 处可微，矩阵 $J_f(x)$ 称为 Jacobian 矩阵，其第 $(i, j)$ 元为 $\frac{\partial f_i}{\partial x_j}(x)$。当输出为标量（$m = 1$）时，写作 $F(x + h) = F(x) + \langle \nabla F(x), h\rangle + o(\|h\|_2)$。注意维度差别，$J_F(x)$ 是 $1 \times n$ 行矩阵，梯度 $\nabla F(x) = J_F(x)^\top$ 是 $n$ 维列向量。

对复合映射 $F = f \circ g$（$g:\, \mathbb{R}^n \to \mathbb{R}^p$，$f:\, \mathbb{R}^p \to \mathbb{R}^m$），两次局部线性化给出多元链式法则

$$J_F(x) = J_f(g(x))\, J_g(x).$$

输入扰动先经过内层 $J_g$ 再经过外层 $J_f$，乘法顺序不可交换。

所有方向导数都存在，并不保证函数可微。看二元反例 $f(x, y) = \frac{x^3}{x^2 + y^2}$（在原点取 $0$），沿任意非零方向 $(a, b)$ 在原点的方向导数都存在且等于 $\frac{a^3}{a^2 + b^2}$，但它关于 $(a, b)$ 非线性，无法写成同一个线性映射 $c_1 a + c_2 b$，因此在原点不可微。

## 计算图与前向、反向自动微分

当标量目标 $F:\, \mathbb{R}^n \to \mathbb{R}$ 由成千上万步程序运算组成时，逐坐标有限差分 $\frac{F(x + h e_i) - F(x)}{h}$ 既需跑 $n + 1$ 遍程序，又受步长截断误差 $O(h)$ 与相近数相减舍入误差 $O(u/h)$（其中 $u$ 为机器精度）双重夹击，双精度下最佳步长也会折损近一半有效数字。符号求导直接展开又容易出现表达式膨胀。

自动微分把程序拆成由加、乘、单变量函数与矩阵乘法构成的有向无环图（DAG），即计算图，共享公共子表达式并沿图传递局部导数。

<Fig src="/img/m5/l10f-p09-comp-graph.jpg" cap="图中把复合表达式拆成乘法、加法和平方三个基本结点，箭头标出按拓扑顺序依次求值的数据依赖" p="L10(Fall) P9" />

把复合程序写为 $F = f_k \circ \dots \circ f_1$，总 Jacobian 是乘积 $J_k \cdots J_2 J_1$。矩阵乘法满足结合律，两种加括号顺序生出两种模式。

前向模式从右向左结合，选定输入方向 $p \in \mathbb{R}^n$，沿拓扑序同步计算函数值与切向量 $\dot y = J_k(\cdots(J_1 p)\cdots) = J_F(x)p$，称为 Jacobian–向量积（JVP）。在 $F(a, b, c) = (ab + c)^2$（$u = ab,\, v = u + c,\, F = v^2$）的 $(2, 3, 1)$ 处取种子 $(\dot a, \dot b, \dot c) = (1, 0, 0)$，依次算出 $(u, \dot u) = (6, 3)$，$(v, \dot v) = (7, 3)$，$(F, \dot F) = (49, 42)$，得 $\frac{\partial F}{\partial a} = 42$。若图含 $T$ 个操作，求全梯度需换 $n$ 个基方向跑 $n$ 遍，耗时 $O(nT)$，适合输入少、输出多的问题。

反向模式从左向右结合，面向标量输出 $L$。为每个中间变量 $z$ 定义伴随量 $\bar z = \nabla_z L$。对单步 $z = f(x)$，由 $\mathrm{d}L = \langle \bar z, J_f(x)\mathrm{d}x\rangle = \langle J_f(x)^\top \bar z, \mathrm{d}x\rangle$ 得反向法则 $\bar x = J_f(x)^\top \bar z$，称为向量–Jacobian 积（VJP）。先按拓扑序前向求值并缓存中间结果，再设 $\bar F = 1$ 按逆拓扑序回传。在同一例子的 $(2, 3, 1)$ 处，缓存 $u = 6, v = 7$ 后反向依次算得 $\bar v = 2v = 14$，$\bar u = 14$，$\bar c = 14$，$\bar a = b\bar u = 42$，$\bar b = a\bar u = 28$，单次反向以 $O(T)$ 时间拿到全部偏导 $(42, 28, 14)^\top$，代价是缓存中间量需 $O(T)$ 空间。

计算图分叉时，同一结点同时影响多条后继路径，反向传播必须把各路贡献用加法累加进伴随量，切忌覆盖。对线性层 $y = Ax$，反向传递 $\bar x = A^\top \bar y$，对矩阵参数的梯度为秩至多 $1$ 的外积 $\nabla_A L = \bar y x^\top$。

<Fig src="/img/m5/l10f-p20-dag-branch.jpg" cap="图中演示计算图分叉时的反向传播，变量沿平方与直接加法两条路径通往输出，反向回传的两项贡献必须相加" p="L10(Fall) P20" />

自动微分仍运行在浮点数上，不能替代数值稳定性分析。例如 $s(x) = \log(1 + e^x)$ 在 $x = 1000$ 处直接求值会使 $e^x$ 上溢，反向算 $e^x/(1 + e^x)$ 得到无效数。改写为等价的 $x + \log(1 + e^{-x})$（$x > 0$）后，前向与导数才稳定可算。

在下面步进实验中，先留在「例 1」，切换「前向模式」与「反向模式」并点「下一步」，对比反向一次扫完如何同时得出 $(\bar a, \bar b, \bar c)$。再切到「例 2」的分叉图 $\sin(xy) + x^2$ 并选「反向模式」，点到第 5 步，观察节点 $x$ 如何把路径 1 与路径 2 的贡献累加在一起。

<M5AutoDiffGraphLab />

## 极值条件、凸性与最速下降方向

对光滑函数 $f:\, \mathbb{R}^n \to \mathbb{R}$，一阶展开 $f(x_0 + \alpha\nabla f(x_0)) \approx f(x_0) + \alpha\|\nabla f(x_0)\|_2^2$ 说明只要 $\nabla f(x_0) \neq 0$，沿负梯度迈小步就必下降，故局部极小点必满足 $\nabla f(x_0) = 0$（驻点）。进一步看二阶近似

$$f(x) \approx f(x_0) + \nabla f(x_0)^\top(x - x_0) + \frac{1}{2}(x - x_0)^\top H_f(x_0)(x - x_0),$$

其中对称矩阵 $H_f(x_0) = \nabla^2 f(x_0)$ 是 Hessian 矩阵。在驻点处，$H_f \succ 0$ 给出严格局部极小，$H_f \prec 0$ 给出严格局部极大，正负特征值并存则是鞍点。

一旦目标是凸函数，任何驻点都自动是全局极小。凸函数有三条等价刻画。零阶为 Jensen 不等式，对任意 $x, y$ 与 $t \in [0, 1]$ 有 $f(tx + (1-t)y) \le tf(x) + (1-t)f(y)$（割线在曲线上方）。可微时等价于一阶切平面托底条件

$$f(x) \ge f(y) + \nabla f(y)^\top(x - y), \qquad \forall x, y \in \mathbb{R}^n.$$

只要 $\nabla f(y) = 0$，立得 $f(x) \ge f(y)$ 对全空间成立。二阶可微时等价于 $H_f(x) \succeq 0$ 处处成立。开头去噪目标的 Hessian 为 $I + \lambda L \succ 0$，严格凸，驻点 $(2, 3, 3)^\top$ 是唯一全局解。

<Fig src="/img/m5/l09-p15-convexity.jpg" cap="图中对比凸函数与非凸函数，左图抛物线上两点连线始终高于曲线，右图三次曲线则穿过割线" p="L9 P15" />

迭代求极小时，在 $x_0$ 处挑单位方向 $y$ 使一阶变化 $\langle \nabla f(x_0), y\rangle$ 最小，由柯西不等式立得最速下降方向为负梯度 $-\nabla f(x_0) / \|\nabla f(x_0)\|_2$。但局部最速未必全局高效。对细长椭球 $F(x) = \frac{1}{2}(x_1^2 + \varepsilon^2 x_2^2)$（$0 < \varepsilon \ll 1$），梯度 $(x_1, \varepsilon^2 x_2)^\top$ 在 $(1, 1)^\top$ 处几乎直撞陡壁，导致梯度下降锯齿震荡，步数随条件数 $1/\varepsilon^2$ 恶化。

## 不可微点的精确优化与 $L_1$、$L_2$ 正则化

信号降噪与回归中常给观测向量 $v \in \mathbb{R}^n$（$v \neq 0$）加上强度 $\lambda > 0$ 的 $L_1$ 或非平方 $L_2$ 惩罚。两者在原点都有尖角、经典导数不存在，但因目标严格凸，仍能求出唯一闭式解。

先解 $L_1$ 正则化 $\min_{x \in \mathbb{R}^n} \frac{1}{2}\|x - v\|_2^2 + \lambda\|x\|_1$。目标按坐标彻底拆分为 $n$ 个独立一元问题 $\min_t g_i(t) = \frac{1}{2}(t - v_i)^2 + \lambda|t|$。在 $t > 0$ 处 $g_i'(t) = t - (v_i - \lambda)$，在 $t < 0$ 处 $g_i'(t) = t - (v_i + \lambda)$。分类检查单调性，$v_i > \lambda$ 时在正半轴取驻点 $v_i - \lambda$，$v_i < -\lambda$ 时在负半轴取驻点 $v_i + \lambda$，$|v_i| \le \lambda$ 时左减右增而卡在不可微尖点 $0$。合为逐坐标软阈值算子

$$x_i^* = \begin{cases} v_i - \lambda, & v_i > \lambda, \\ 0, & |v_i| \le \lambda, \\ v_i + \lambda, & v_i < -\lambda. \end{cases}$$

再解非平方 $L_2$ 正则化 $\min_{x \in \mathbb{R}^n} J(x) = \frac{1}{2}\|x - v\|_2^2 + \lambda\|x\|_2$。这里各坐标被 $\|x\|_2$ 耦合在一起，改用极坐标分解 $x = r u$（模长 $r = \|x\|_2 \ge 0$，单位方向 $\|u\|_2 = 1$）代入展开

$$J(ru) = \frac{1}{2}r^2 - r\langle u, v\rangle + \frac{1}{2}\|v\|_2^2 + \lambda r.$$

固定任意 $r > 0$，只有 $-r\langle u, v\rangle$ 依赖 $u$。由柯西不等式 $\langle u, v\rangle \le \|u\|_2 \|v\|_2 = \|v\|_2$，因 $v \neq 0$，取等且同向当且仅当方向锁定为 $u^* = \frac{v}{\|v\|_2}$。代回后（$r = 0$ 时亦吻合）化为一元二次函数

$$f(r) = \frac{1}{2}r^2 + \bigl(\lambda - \|v\|_2\bigr)r + \frac{1}{2}\|v\|_2^2, \qquad r \in [0, +\infty).$$

其对称轴为 $r_0 = \|v\|_2 - \lambda$。当 $\|v\|_2 \le \lambda$ 时，$f$ 在 $[0, +\infty)$ 严格递增，得唯一极小点 $r^* = 0$。当 $\|v\|_2 > \lambda$ 时，对称轴在正半轴内，得 $r^* = \|v\|_2 - \lambda$。拼回 $x^* = r^* u^*$，得到最终分段表达式

$$x^* = \begin{cases} \mathbf{0}, & \|v\|_2 \le \lambda, \\ \left(1 - \dfrac{\lambda}{\|v\|_2}\right)v, & \|v\|_2 > \lambda. \end{cases}$$

代入开篇读数 $v = (1, 4, 3)^\top$ 并取 $\lambda = 2$ 对比三种惩罚。$L_1$ 软阈值把 $v_1 = 1 \le 2$ 压为零，得稀疏解 $(0, 2, 1)^\top$。非平方 $L_2$ 先算 $\|v\|_2 = \sqrt{26} \approx 5.10 > 2$，整体沿原方向缩短为 $(1 - \frac{2}{\sqrt{26}})(1, 4, 3)^\top \approx (0.61, 2.43, 1.82)^\top$，只有 $\lambda \ge \sqrt{26}$ 时整根向量才一齐归零。若换成平方惩罚 $\frac{\lambda}{2}\|x\|_2^2$，求导得 $\frac{1}{1+\lambda}v = (\frac{1}{3}, \frac{4}{3}, 1)^\top$，对任何有限正数 $\lambda$ 均不产生精确的零分量。

在下面实验中拖动「正则强度 $\lambda$」与 $(v_1, v_2)$。左图可见 $L_1$ 在死区 $[-\lambda, \lambda]$ 内压平为零。在右图二维平面取 $v = (2.1, 0.8), \lambda = 1.2$，橙色 $L_1$ 点因 $|v_2| < \lambda$ 落到横轴上，绿色非平方 $L_2$ 点沿虚线向原点缩进，继续增大 $\lambda$ 至绿圆盖住 $v$ 时绿色点才跳回原点。

<M5ProximalShrinkLab />

::: qa 若把非平方 $L_2$ 正则化改为 $\min_x \frac{1}{2}\|Ax - b\|_2^2 + \lambda\|x\|_2$（$A$ 为一般矩阵），还能靠 $x = ru$ 直接得出与 $A^\top b$ 同向的闭式解吗？
一般不能。展开 $\frac{1}{2}\|A(ru) - b\|_2^2$ 后二次项是 $\frac{1}{2}r^2 (u^\top A^\top A u)$，它本身随方向 $u$ 剧烈变化。除非 $A^\top A$ 是单位矩阵的常数倍，否则固定 $r$ 时最小化不再等价于最大化 $\langle u, A^\top b\rangle$，最优方向需要在误差曲率与 $A^\top b$ 间折中，需借助迭代方法求解。
:::

当目标里出现绝对值，变量又被线性关系耦合、无法按坐标拆开时，该怎么办？下一章回到三个传感器点 $(0, 1), (1, 4), (2, 3)$ 的绝对误差直线拟合，引出线性规划与对偶理论。

*参考依据*　刘景铖《计算方法》第 9 讲 PDF 第 10–18 页与第 10 讲（Fall 2026）PDF 第 3–42 页，作业 4 第 7 题，Stephen Boyd 与 Lieven Vandenberghe《Convex Optimization》凸函数与最优化条件相关章节。
