<script setup>
import { withBase } from 'vitepress'
</script>

<div class="lec-kicker">附录 B　 /　阅读材料</div>

# 课件、教材与视频

## 本站直接下载

<div class="downloads">
  <a :href="withBase('/files/homework.pdf')" download="计算方法2026Fall_全部作业标准答案汇总.pdf">下载：七次作业解析 PDF（75 页）</a>
  <a :href="withBase('/files/final-2024.pdf')" download="计算方法2024期末回忆卷.pdf">下载：2024 年期末回忆卷（1 页）</a>
</div>

## 教材与讲义

- **Timothy Sauer，《数值分析》原书第 2 版**。课程主要参考书。第 1–4 章对应方程求根、线性系统、插值和最小二乘，第 12 章讨论特征值与奇异值。
- [Driscoll 与 Braun，Fundamentals of Numerical Computation](https://fncbook.com/)（在线开放全书）。各节用可复算的例子解释误差、插值与矩阵分解。下方按章节列出具体小节。
- [Justin Solomon，Numerical Algorithms（PDF）](https://people.csail.mit.edu/jsolomon/share/book/numerical_book.pdf)。第 5–7 章从列空间、特征向量讲到奇异值，第 11 章讨论迭代求解。
- [Levin 与 Peres，Markov Chains and Mixing Times，第二版（PDF）](https://pages.uoregon.edu/dlevin/MARKOV/mcmt2e.pdf)。第 4 章给出混合时间的定义，第 9–10 章连接随机游走和电路网络。
- [Boyd 与 Vandenberghe，Convex Optimization](https://stanford.edu/~boyd/cvxbook/)（[全书 PDF](https://stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf)）。第 4–6 章讨论凸优化问题、对偶、逼近与拟合。作者主页附英文教材与课件。

课程组原始课件由南京大学课程主页托管。点击下方课件 PDF 后，可在浏览器或阅读器中保存。书籍、文章和视频保留作者提供的入口。

## 南京大学课程课件 PDF

刘景铖《计算方法》2026 年秋季学期。[课程主页](https://tcs.nju.edu.cn/wiki/index.php?title=%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%95_Numerical_method_%28Fall_2026%29)提供原始 PDF。同一编号有两个版本时，按文件名与授课主题区分。图注里的页码从 PDF 首页算起。

[老师的课程回顾 · 第 13 讲第 24–28 页](https://tcs.nju.edu.cn/wiki/images/6/6e/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%9513-2026Fall.pdf#page=24)

- [01　课程简介，函数求根，牛顿法](https://tcs.nju.edu.cn/wiki/images/f/f4/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%951-2026Fall.pdf.pdf)
- [01 扩写　AI扩写版](https://tcs.nju.edu.cn/wiki/images/3/31/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%951-2026Fall-AI.pdf)
- [02　插值，秘密分享，自纠错码](https://tcs.nju.edu.cn/wiki/images/4/4e/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%952-2026Fall.pdf)
- [03　Chebyshev插值与Chebyshev多项式，范数](https://tcs.nju.edu.cn/wiki/images/4/44/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%953-2026Fall.pdf)
- [04　最小二乘法，Gram-Schmidt正交化与QR分解](https://tcs.nju.edu.cn/wiki/images/8/89/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%954-2026Fall.pdf)
- [05　FFT，高斯消元与LU分解](https://tcs.nju.edu.cn/wiki/images/4/47/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%955-2026Fall.pdf)
- [06　算子范数，条件数和迭代法](https://tcs.nju.edu.cn/wiki/images/7/72/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%956-2026.pdf)
- [07　特征值与幂迭代](https://tcs.nju.edu.cn/wiki/images/1/11/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%957-2026Fall.pdf)
- [08　SVD](https://tcs.nju.edu.cn/wiki/images/4/42/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%958-2026Fall.pdf)
- [09 Fall　特征值与同时迭代](https://tcs.nju.edu.cn/wiki/images/a/ab/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%959-2026Fall.pdf)
- [10 Fall　多元微分与自动微分](https://tcs.nju.edu.cn/wiki/images/f/fd/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%9510-2026Fall.pdf)
- [09　迭代法解线性方程组：梯度下降方法与共轭梯度](https://tcs.nju.edu.cn/wiki/images/d/d1/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%959-2026.pdf)
- [10　幂迭代的特例：随机游走与马尔可夫链](https://tcs.nju.edu.cn/wiki/images/e/ec/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%9510-2026.pdf)
- [11　谱图论](https://tcs.nju.edu.cn/wiki/images/0/0a/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%9511-2026.pdf)
- [12　电阻电路网络，碰撞时间和遍历时间](https://tcs.nju.edu.cn/wiki/images/4/48/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%9512-2026.pdf)
- [13　线性规划入门](https://tcs.nju.edu.cn/wiki/images/6/6e/%E8%AE%A1%E7%AE%97%E6%96%B9%E6%B3%9513-2026Fall.pdf)


## 分章阅读与视频 {#reading}

下面列出正文参考的教材章节、大学课程讲义和作者文章，以及可配合阅读的演示与公开视频。视频链接打开原发布页，部分平台可能需要登录。

<BookSources />
