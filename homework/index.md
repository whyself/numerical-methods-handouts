<script setup>
import { withBase } from 'vitepress'
</script>

<div class="lec-kicker">附录 A　 /　练习</div>

# 作业与往年卷

七次作业的原卷和解析按题号排列。解析 PDF 共 75 页，表中标注的是 PDF 阅读器里的页码，包含封面和目录。第 2 次有一道附加题，第 7 次是课后练习。

<div class="downloads">
  <a :href="withBase('/files/homework.pdf')" download="计算方法2026Fall_全部作业标准答案汇总.pdf">下载：七次作业解析 PDF（75 页）</a>
  <a :href="withBase('/files/final-2024.pdf')" download="计算方法2024期末回忆卷.pdf">下载：2024 年期末回忆卷（1 页）</a>
</div>

## 2024 年期末卷（回忆版） {#exam}

[查看回忆卷原件 · 1 页](/files/final-2024.pdf)

这份回忆稿记录了矩阵内积、QR 与 RQ、范数建模、独立集松弛和拉普拉斯矩阵的第二小特征值。分值和题设可能有遗漏。

::: warn [题设辨析] 最大独立集的整数松弛
回忆稿要求证明整数规划和松弛后的最优值相等。对一般图，这句话缺少条件。三角形上每个点都取 $1/2$，满足每条边两端之和不超过 1，目标值为 $3/2$，但最多只能选一个点。复习时请先检查图的类型和约束，再看[线性规划与对偶](/read/13-lp)。
:::

## 第 1 次　求根与误差 {#a1}

[作业原卷](https://tcs.nju.edu.cn/wiki/images/b/b7/Computational_Method_Fall_2026_Assignments_1.pdf)　·　[本次解析](/files/homework.pdf#page=4)

| 题号 | 内容 | 回看正文 |
|---|---|---|
| Q1 | [莫比乌斯变换不动点与迭代收敛 · p.4](/files/homework.pdf#page=4) | [第 1 章](/read/01-roots) |
| Q2 | [根的扰动敏感度与 Wilkinson 多项式 · p.6](/files/homework.pdf#page=6) | [第 1 章](/read/01-roots) |
| Q3 | [双压缩映射任意混合迭代的一致指数收缩 · p.8](/files/homework.pdf#page=8) | [第 1 章](/read/01-roots) |
| Q4 | [g'(r)=0 时的不动点局部二次收敛 · p.10](/files/homework.pdf#page=10) | [第 1 章](/read/01-roots) |

## 第 2 次　牛顿法、插值与正交化 {#a2}

[作业原卷](https://tcs.nju.edu.cn/wiki/images/3/34/Computational_Method_Fall_2026_Assignments_2.pdf)　·　[本次解析](/files/homework.pdf#page=12)

| 题号 | 内容 | 回看正文 |
|---|---|---|
| Q1 | [IEEE-754 Newton-Raphson 无除法求 1/a · p.12](/files/homework.pdf#page=12) | [第 1 章](/read/01-roots) |
| Q2 | [多项式导数零点与实根隔离算法 · p.14](/files/homework.pdf#page=14) | [第 1 章](/read/01-roots) |
| Q3 | [Chebyshev 多项式换基矩阵、线性张成与带权正交基 · p.16](/files/homework.pdf#page=16) | [第 2 章](/read/02-interpolation) |
| Q4 | [[-1,1] 积分内积下 {1,x,x²,x³} 的 Gram–Schmidt 正交化 · p.19](/files/homework.pdf#page=19) | [第 3 章](/read/03-approximation) |
| 附加题 | [有限域 GF(p) 上至多 k 处错误的检错码与最优下界 · p.20](/files/homework.pdf#page=20) | [第 2 章](/read/02-interpolation) |

## 第 3 次　从拟合到傅里叶变换 {#a3}

[作业原卷](https://tcs.nju.edu.cn/wiki/images/2/28/Computational_Method_Fall_2026_Assignments_3.pdf)　·　[本次解析](/files/homework.pdf#page=23)

| 题号 | 内容 | 回看正文 |
|---|---|---|
| Q1 | [切比雪夫多项式参数拟合与最小二乘建模 · p.23](/files/homework.pdf#page=23) | [第 3 章](/read/03-approximation) |
| Q2 | [行满秩右伪逆、最小 2-范数解与向量范数等价性 · p.25](/files/homework.pdf#page=25) | [第 7 章](/read/07-svd) |
| Q3 | [模 5 有限域上的快速傅里叶变换（FFT）与多项式乘法 · p.27](/files/homework.pdf#page=27) | [第 4 章](/read/04-fourier) |
| Q4 | [Chebyshev 加权内积下的最佳低次逼近 · p.30](/files/homework.pdf#page=30) | [第 3 章](/read/03-approximation) |

## 第 4 次　逼近、矩阵与优化 {#a4}

[作业原卷](https://tcs.nju.edu.cn/wiki/images/1/11/Computational_Method_Fall_2026_Assignments_4_v3.pdf)　·　[本次解析](/files/homework.pdf#page=32)

| 题号 | 内容 | 回看正文 |
|---|---|---|
| Q1 | [&#124;x&#124; 最优线性一致逼近与 ‖Tₙ'‖∞ = n² 严格证明 · p.32](/files/homework.pdf#page=32) | [第 3 章](/read/03-approximation) |
| Q2 | [多项式纠错码唯一解码充要条件 n ≥ d + 2k + 1 · p.34](/files/homework.pdf#page=34) | [第 2 章](/read/02-interpolation) |
| Q3 | [幂法收敛速率界与带位移反幂法求次主特征向量 v₂ · p.37](/files/homework.pdf#page=37) | [第 6 章](/read/06-spectrum) |
| Q4 | [总体最小二乘（Total Least Squares）与 SVD 闭式解 · p.39](/files/homework.pdf#page=39) | [第 7 章](/read/07-svd) |
| Q5 | [Frobenius 范数与算子 2-范数核心不等式链 · p.42](/files/homework.pdf#page=42) | [第 7 章](/read/07-svd) |
| Q6 | [Cholesky 分解与 QR 的联系及 A = RQ 分解构造 · p.44](/files/homework.pdf#page=44) | [第 5 章](/read/05-systems) |
| Q7 | [L₁ 软阈值与非平方 L₂ 正则化的精确闭式解 · p.47](/files/homework.pdf#page=47) | [第 12 章](/read/12-optimization) |
| Q8 | [排序的稳定性（Stability of Sorting） · p.50](/files/homework.pdf#page=50) | [第 3 章](/read/03-approximation) |
| Q9 | [Stable Rank 的四个基本性质与秩上界 · p.52](/files/homework.pdf#page=52) | [第 7 章](/read/07-svd) |
| Q10 | [Schulz 矩阵求逆迭代法：残差递推、收敛性与优势 · p.54](/files/homework.pdf#page=54) | [第 8 章](/read/08-iteration) |

## 第 5 次　奇异值与迭代法 {#a5}

[作业原卷](https://tcs.nju.edu.cn/wiki/images/f/ff/Computational_Method_Fall_2026_Assignments_5_v2.pdf)　·　[本次解析](/files/homework.pdf#page=57)

| 题号 | 内容 | 回看正文 |
|---|---|---|
| Q1 | [实对称矩阵奇异值与特征值的关系及一般矩阵反例 · p.57](/files/homework.pdf#page=57) | [第 7 章](/read/07-svd) |
| Q2 | [共轭梯度法第一步：A-范数 vs 2-范数最优解与可计算性 · p.58](/files/homework.pdf#page=58) | [第 8 章](/read/08-iteration) |
| Q3 | [行列式接近 0 是否意味着条件数一定很大？ · p.60](/files/homework.pdf#page=60) | [第 7 章](/read/07-svd) |
| Q4 | [双最大模特征值（λ₁ = λ₂ 与 λ₁ = −λ₂）下的幂迭代行为 · p.61](/files/homework.pdf#page=61) | [第 6 章](/read/06-spectrum) |

## 第 6 次　谱图论与随机游走 {#a6}

[作业原卷](https://tcs.nju.edu.cn/wiki/images/f/f7/Computational_Method_Fall_2026_Assignments_6.pdf)　·　[本次解析](/files/homework.pdf#page=65)

| 题号 | 内容 | 回看正文 |
|---|---|---|
| Q1 | [归一化拉普拉斯与 1D / 2D 谱图嵌入 · p.65](/files/homework.pdf#page=65) | [第 9 章](/read/09-graph) |
| Q2 | [邻接矩阵最大特征值下界与独立数构造算法 · p.67](/files/homework.pdf#page=67) | [第 9 章](/read/09-graph) |
| Q3 | [环图 Cₙ 上的 Lazy Random Walk 与混合时间 · p.68](/files/homework.pdf#page=68) | [第 10 章](/read/10-walk) |
| Q4 | [拉普拉斯多项式伪逆 p(L) 与由 ker(L) 基求连通分量 · p.71](/files/homework.pdf#page=71) | [第 9 章](/read/09-graph) |

## 第 7 次　电路与线性规划 {#a7}

[作业原卷](https://tcs.nju.edu.cn/wiki/images/f/fd/Computational_Method_Fall_2026_Assignments_7.pdf)　·　[本次解析](/files/homework.pdf#page=74)

| 题号 | 内容 | 回看正文 |
|---|---|---|
| Q1 | [等效电阻的三角不等式与电势最大值原理 · p.74](/files/homework.pdf#page=74) | [第 11 章](/read/11-circuit) |
| Q2 | [绝对误差最小的直线拟合与线性规划 · p.75](/files/homework.pdf#page=75) | [第 13 章](/read/13-lp) |
