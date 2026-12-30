<div class="lec-kicker">NUMERICAL METHODS · FALL 2026</div>

# 历次作业母题与考点反查总表（A1–A7）

<p class="lead">六次计分作业共 30 道大题和 1 道附加题，第七次另有 2 道不计分练习。点击讲义链接可直接查看原题、思路、推导与变式。</p>

<Chips :items="['A1–A7 共 33 项', 'M1–M7 七个模块', '第七次为选做练习']" />

[跳到第七次作业 · 等效电阻与线性规划](#a7)

## Homework #1（全 4 题 · 归属 M1） {#a1-a2}

| 题号 | 核心考题 | 对应讲义直达 | 对应原课件 |
|---|---|---|---|
| **A1 Q1** | 扩充复平面莫比乌斯变换 $f(z)=\frac{az+b}{cz+d}$ 不动点分类与 $f(z)=\frac{5z+1}{z+5}$ 全实轴收敛分析 | [M1 · H1 Q1 莫比乌斯不动点与迭代](/modules/m1-root-finding#hw1-q1) | `计算方法1-2026Fall.pdf` P25–32 |
| **A1 Q2** | 扰动方程根导数 $\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right\|_{\varepsilon=0}=-\frac{p(x^*)}{f'(x^*)}$ 与 Wilkinson 多项式 $x^*=1$ vs $x^*=20$ 稳定性 | [M1 · H1 Q2 根敏感度与 Wilkinson](/modules/m1-root-finding#hw1-q2) | `计算方法1-2026Fall.pdf` P13–16, P33–34 |
| **A1 Q3** | 双压缩映射 $f_0(x)=\frac{1}{2+x}$、$f_1(x)=\frac{1}{3+x}$ 任意二进制串混合迭代的一致指数收缩 | [M1 · H1 Q3 双压缩映射混合迭代](/modules/m1-root-finding#hw1-q3) | `计算方法1-2026Fall.pdf` P27–32 |
| **A1 Q4** | $g'(r)=0$ 且 $\|g''(r)\|<2$ 时不动点迭代局部二次收敛的完整严谨证明 | [M1 · H1 Q4 不动点局部二次收敛](/modules/m1-root-finding#hw1-q4) | `计算方法1-2026Fall.pdf` P30–32, P37 |

## Homework #2（4 题 + 1 Bonus · 跨越 M1 / M2 / M3） {#a2}

| 题号 | 核心考题 | 对应讲义直达 | 对应原课件 |
|---|---|---|---|
| **A2 Q1** | IEEE-754 硬件除法（Newton-Raphson 求 $1/a$）：无除法公式、$\varepsilon_{k+1}=-\varepsilon_k^2$、精度轮数与收敛域 | [M1 · H2 Q1 硬件除法与二次收敛](/modules/m1-root-finding#hw2-q1) | `计算方法1-2026Fall.pdf` P35–38 |
| **A2 Q2** | 多项式导数零点与实根个数（Rolle 定理）及逐阶求导实根隔离与偶重根捕获算法 | [M1 · H2 Q2 多项式实根隔离算法](/modules/m1-root-finding#hw2-q2) | `计算方法1-2026Fall.pdf` P21–24 |
| **A2 Q3** | Chebyshev 多项式 $T_n$ 的换基矩阵 $A\mathbf{x}=\mathbf{t}$、线性张成等价与带权内积正交基证明 | [M2 · H2 Q3 Chebyshev 换基与正交基](/modules/m2-interpolation-approx#hw2-q3) | `计算方法3-2026Fall.pdf` P8–13, P37 |
| **A2 Q4** | 内积 $\langle f,g\rangle=\int_{-1}^1 f(x)g(x)\,dx$ 下 $\{1,x,x^2,x^3\}$ 的 Gram–Schmidt 正交化（勒让德基） | [M3 · H2 Q4 多项式 Gram–Schmidt](/modules/m3-linear-systems#hw2-q4) | `计算方法4-2026Fall.pdf` P17–18, P26–30 |
| **A2 Bonus** | 有限域 $\mathrm{GF}(p)$ 上至多 $k$ 处符号错误的检错码方案构造与最优冗余下界（Singleton 界） | [M2 · H2 Bonus 有限域检错码](/modules/m2-interpolation-approx#hw2-bonus) | `计算方法2-2026Fall.pdf` P22–28 |

## Homework #3（全 4 题 · 跨越 M2 / M3） {#a3-a4}

| 题号 | 核心考题 | 对应讲义直达 | 对应原课件 |
|---|---|---|---|
| **A3 Q1** | Chebyshev 多项式基底参数拟合翻译为标准最小二乘问题 $\arg\min\|A\mathbf{x}-\mathbf{b}\|_2$ | [M3 · H3 Q1 Chebyshev 最小二乘建模](/modules/m3-linear-systems#hw3-q1) | `计算方法3` P28–31；`计算方法4` P3–7 |
| **A3 Q2** | 行满秩矩阵 $AA^\top$ 可逆与右伪逆 $A^\dagger$、最小 2-范数解、$\|x\|_p\to\|x\|_\infty$ 与范数等价 | [M3 · H3 Q2 右伪逆与向量范数等价](/modules/m3-linear-systems#hw3-q2) | `计算方法4-2026Fall.pdf` P22–23, P37–38 |
| **A3 Q3** | 有限域 $\bmod 5$ 意义下的快速傅里叶变换（$\omega=3$ 求值、逆变换还原与多项式乘法） | [M3 · H3 Q3 模 5 FFT 与多项式乘法](/modules/m3-linear-systems#hw3-q3) | `计算方法5-2026Fall.pdf` P6–28 |
| **A3 Q4** | Chebyshev 加权内积下最小化 $\|T_d - (a_0 T_0 + \dots + a_{d-1} T_{d-1})\|$ 的正交投影证明 | [M2 · H3 Q4 Chebyshev 加权最佳逼近](/modules/m2-interpolation-approx#hw3-q4) | `计算方法3-2026Fall.pdf` P23–27 |

## Homework #4（全 10 题 · 跨越 M2 / M3 / M4 / M5） {#a4}

| 题号 | 核心考题 | 对应讲义直达 | 对应原课件 |
|---|---|---|---|
| **A4 Q1** | $\|x\|$ 在 $[-1,1]$ 上无穷范数最优线性逼近 $P_1^*(x)=\frac{1}{2}$，以及严格证明 $\|T_n'\|_\infty = n^2$ | [M2 · H4 Q1 $\|x\|$ 最优逼近与 $\|T_n'\|_\infty=n^2$](/modules/m2-interpolation-approx#hw4-q1) | `计算方法3-2026Fall.pdf` P9–18 |
| **A4 Q2** | 多项式纠错码（Reed–Solomon 思想）唯一恢复 $d$ 次多项式的充要条件 $n \ge d + 2k + 1$ | [M2 · H4 Q2 多项式纠错码下界](/modules/m2-interpolation-approx#hw4-q2) | `计算方法2-2026Fall.pdf` P22–31 |
| **A4 Q3** | 实对称矩阵幂法收敛速率界 $\min_{\pm}\|x_k-(\pm v_1)\|_2 \le C\|\lambda_2/\lambda_1\|^k$ 与带位移反幂法求 $v_2$ | [M4 · H4 Q3 幂法界与位移反幂法](/modules/m4-eigen-svd#hw4-q3) | `计算方法7` P26–33；`计算方法9(Fall)` P5–9 |
| **A4 Q4** | 总体最小二乘法（TLS）转化为秩 $\le n$ 矩阵逼近，用 SVD 与 Eckart–Young–Mirsky 导出闭式解 $x_{\mathrm{TLS}}$ | [M4 · H4 Q4 总体最小二乘 TLS](/modules/m4-eigen-svd#hw4-q4) | `计算方法8-2026Fall.pdf` P22–26 |
| **A4 Q5** | 矩阵范数不等式链：$\|A\|_2\le\|A\|_F\le\sqrt{\mathrm{rank}(A)}\|A\|_2$、$\mathrm{cond}_2(A)\ge 1$、$\|AB\|_F$ 双上界 | [M3 · H4 Q5 矩阵范数核心不等式](/modules/m3-linear-systems#hw4-q5) | `计算方法6-2026Fall.pdf` P9–13 |
| **A4 Q6** | $A^\top A=LL^\top$ Cholesky 分解与 QR 关系，以及修改 Gram–Schmidt 构造 $A = RQ$ 分解 | [M3 · H4 Q6 Cholesky-QR 与 $RQ$ 分解](/modules/m3-linear-systems#hw4-q6) | `计算方法4` P17–21；`计算方法7` P7–8 |
| **A4 Q7** | $L_1$ 范数软阈值算子与非平方 $L_2$ 范数正则化 $\min\frac{1}{2}\|x-v\|_2^2+\lambda\|x\|_2$ 闭式解 | [M5 · H4 Q7 $L_1$/$L_2$ 正则化闭式解](/modules/m5-opt-ad-cg#hw4-q7) | `计算方法10(Fall)` P40；`计算方法9` P11–16 |
| **A4 Q8** | 排序的稳定性（Stability of Sorting）：证明 $\|\mathrm{sort}(X)-\mathrm{sort}(Y)\|_2\le\|X-Y\|_2$ 与 $L_1$ 版本 | [M2 · H4 Q8 排序在 $L_2$/$L_1$ 下稳定性](/modules/m2-interpolation-approx#hw4-q8) | `计算方法3-2026Fall.pdf` P26–27 |
| **A4 Q9** | Stable Rank $\frac{\|A\|_F^2}{\|A\|_2^2}$ 的秩-1、正交列、区间 $[1,n]$ 与 $\le \mathrm{rank}(A)$ 四项证明 | [M4 · H4 Q9 Stable Rank 性质与上界](/modules/m4-eigen-svd#hw4-q9) | `计算方法8-2026Fall.pdf` P18–23 |
| **A4 Q10** | Schulz 矩阵求逆迭代 $X_{k+1}=X_k(2I-AX_k)$ 残差二次递推 $R_{k+1}=R_k^2$、收敛性与计算优势 | [M5 · H4 Q10 Schulz 矩阵求逆迭代](/modules/m5-opt-ad-cg#hw4-q10) | `计算方法1` P35；`计算方法9` P2–8 |

<a id="a3-a5"></a><a id="a5-a6"></a>

## Homework #5（全 4 题 · 跨越 M3 / M4 / M5） {#a5}

| 题号 | 核心考题 | 对应讲义直达 | 对应原课件 |
|---|---|---|---|
| **A5 Q1** | 实对称矩阵的奇异值与特征值关系（$\sigma_i=\|\lambda_i\|$），以及一般矩阵不成立的反例证伪 | [M4 · H5 Q1 奇异值与特征值关系](/modules/m4-eigen-svd#hw5-q1) | `计算方法7` P11；`计算方法8` P5–14 |
| **A5 Q2** | 共轭梯度法第一步：$A$-范数下 $x_1\in\mathrm{span}\{b\}$ 闭式解，与 $2$-范数不可计算性的对比 | [M5 · H5 Q2 共轭梯度第一步范数对比](/modules/m5-opt-ad-cg#hw5-q2) | `计算方法9-2026.pdf` P24–26 |
| **A5 Q3** | 辨析“$\det(A)\approx 0$（非零）$\implies$ 条件数一定非常大”的真伪（反例 $\varepsilon I_2$ 与逆命题警示） | [M3 · H5 Q3 行列式与条件数辨析](/modules/m3-linear-systems#hw5-q3) | `计算方法6-2026Fall.pdf` P10–13 |
| **A5 Q4** | 双最大模特征值（$\lambda_1=\lambda_2$ vs $\lambda_1=-\lambda_2$）时幂迭代的收敛与周期震荡行为 | [M4 · H5 Q4 双主特征值幂迭代行为](/modules/m4-eigen-svd#hw5-q4) | `计算方法7-2026Fall.pdf` P26–28 |

## Homework #6（全 4 题 · 归属 M6） {#a6}

| 题号 | 核心考题 | 对应讲义直达 | 对应原课件 |
|---|---|---|---|
| **A6 Q1** | 归一化拉普拉斯 $\mathcal{L} = I - D^{-1/2}AD^{-1/2}$ 的 1D/2D 谱图嵌入与加权瑞利商 | [M6 · H6 Q1 谱图嵌入与加权瑞利商](/modules/m6-spectral-graph#hw6-q1) | `计算方法11-2026.pdf` P10–14, P19–21；`L7` P18–20 |
| **A6 Q2** | 邻接矩阵最大特征值 $\alpha_1 \ge d_{\text{avg}}$ 证明与独立数下界 $\mathrm{ind}(G) \ge \frac{\|V\|}{\lfloor \alpha_1\rfloor + 1}$ 算法 | [M6 · H6 Q2 邻接谱下界与独立数](/modules/m6-spectral-graph#hw6-q2) | `计算方法11-2026.pdf` P6；`L7` P18–19 |
| **A6 Q3** | 环图 $C_n$ 上 Lazy Random Walk 特征值、稳态分布、$\lambda_2 = 1-\Theta(1/n^2)$ 与混合时间上界 | [M6 · H6 Q3 环图混合时间分析](/modules/m6-spectral-graph#hw6-q3) | `计算方法11-2026.pdf` P22–28；`L10` P5–23；`L5` P7–10 |
| **A6 Q4** | 拉普拉斯 $L=D-A$ 的多项式伪逆 $p(L)$ 证明与由 $\ker(L)$ 任意基求所有连通分量 | [M6 · H6 Q4 拉普拉斯伪逆与连通分量](/modules/m6-spectral-graph#hw6-q4) | `计算方法11-2026.pdf` P10–14；`L7` P11–13, P23–24；`L9` P2–7 |

## Homework #7（2 道练习 · 不计分，无需提交） {#a7}

| 题号 | 核心考题 | 对应讲义直达 | 对应原课件 |
|---|---|---|---|
| **A7 Q1** | 用单位电流叠加和电势最大值原理证明等效电阻满足三角不等式 | [M7 · H7 Q1 等效电阻](/modules/m7-resistance-lp#hw7-q1) | `计算方法12-2026.pdf` P5–10、P16 |
| **A7 Q2** | 引入辅助变量，将直线拟合的绝对误差之和最小化写成线性规划 | [M7 · H7 Q2 绝对误差拟合](/modules/m7-resistance-lp#hw7-q2) | `计算方法13-2026Fall.pdf` P5–6 |
