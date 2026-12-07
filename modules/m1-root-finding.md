<div class="lec-kicker">NUMERICAL METHODS · MODULE 01</div>

# 求根与迭代收敛

<p class="lead">在纸面上，“令 $f(x)=0$ 解出 $x$”只是一行代数愿望；而在有限精度的真实计算机里，它同时牵出了计算方法整门课的四根主梁——误差如何度量、问题本身有多敏感（条件性）、算法怎样把方程变成动力系统（不动点迭代），以及一条看似朴素的局部切线如何把收敛速度从线性推向“位数每步翻倍”的二次坍缩。</p>

<Chips :items="['覆盖课件：L1（43 页）+ L1-AI 增补版（47 页）', '直击作业：H1 全 4 题 + H2 前 2 题（共 6 道大题）', '1 支 Manim 几何微动画', '3 个交互实验室', '10 张原课件精剪原图']" />

<div class="ctrl"><RevealAll /><span class="muted" style="font-size:13px">图例：<span class="src">L1 P35</span> 为原课件 PDF 页码 · Q 卡片先想再看 · 点击任意原图可放大</span></div>

::: hw [本章靶向导航] 学完本章你将彻底拿下 Homework #1 全 4 题与 Homework #2 前 2 题
- **[H1 问题 #1](#hw1-q1)**：扩充复平面上莫比乌斯变换 $f(z)=\frac{az+b}{cz+d}$ 的不动点分类，以及 $f(z)=\frac{5z+1}{z+5}$ 在全实轴上的收敛分析。
- **[H1 问题 #2](#hw1-q2)**：扰动方程 $f(x)+\varepsilon p(x)=0$ 的根敏感度公式 $-\frac{p(x^*)}{f'(x^*)}$ 与 Wilkinson 多项式的稳定性悬殊对比。
- **[H1 问题 #3](#hw1-q3)**：双映射 $f_0(x)=\frac{1}{2+x}$、$f_1(x)=\frac{1}{3+x}$ 任意顺序混合迭代的一致指数收缩证明。
- **[H1 问题 #4](#hw1-q4)**：当不动点满足 $g'(r)=0$ 且 $|g''(r)|<2$ 时，严格证明不动点迭代在邻域内二次收敛。
- **[H2 问题 #1](#hw2-q1)**：IEEE-754 硬件除法（Newton-Raphson 求 $1/a$）：无除法迭代、$\varepsilon_{k+1}=-\varepsilon_k^2$、精度步数与收敛域。
- **[H2 问题 #2](#hw2-q2)**：多项式导数零点与实根个数（Rolle 定理），以及估计区间 $[a,b]$ 内全部实根的递归隔离算法。

*(归属说明：Homework #2 的 **问题 #3** 切比雪夫多项式基与正交性、**Bonus** 有限域检错码归属 M2；**问题 #4** Gram-Schmidt 正交化归属 M3。)*
:::

::: prin [课前热身 · 延伸可视化视频] 用动态几何建立牛顿法与莫比乌斯变换直觉
在进入正式推导前，推荐结合以下 3 支高质量可视化短片建立几何图像：
- **3Blue1Brown《芒德布罗特集是如何从牛顿的工作中产生的（牛顿分形）》**：[B站官方双语](https://www.bilibili.com/video/BV1nh411x78S) ｜ [YouTube 原片](https://www.youtube.com/watch?v=-RdOwhmqP5s)
  从实轴切线求根一路延伸到复平面收敛域，直接建立 A2 Q1 牛顿法迭代与收敛域直觉。
- **Douglas Arnold & Jonathan Rogness《莫比乌斯变换的直观展示（Möbius Transformations Revealed）》**：[B站中字](https://www.bilibili.com/video/BV1b741117cM) ｜ [YouTube 原片](https://www.youtube.com/watch?v=0z1fIsUNhO4)
  将分式线性变换升维到黎曼球面刚体运动，一眼看透 A1 莫比乌斯变换不动点分类的几何本质。
- **无限理论《莫比乌斯变换与无穷大的定义｜黎曼几何的应用》**：[B站](https://www.bilibili.com/video/BV1VHBMYLEun)
  补充扩充复平面 $\widehat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}$ 的直观理解。
:::

---

<div class="part-label">PART 1 · 有限精度、条件性与根的敏感度</div>

## 1.1 浮点数陷阱、条件数与前向/后向误差 <Src p="L1 P4–16" />

很多初学数值计算的人第一个震撼来自下面这三行再普通不过的 C++ 代码：`double x = 0.3 * 3 + 0.1; double y = 1.0;`。数学上 $0.3 \times 3 + 0.1 = 1$ 天经地义，但程序输出的却是 **`Not equal`** <Src p="L1 P4–5" />！

原因并不神秘：十进制里的有限小数 $0.1$ 和 $0.3$ 换算成二进制后全是无限循环小数，IEEE-754 双精度浮点数（`binary64`）只有 53 位有效尾数，截断舍入后 `x` 落在了约 `0.9999999999999999` 上。

<FigGrid>
  <Fig src="/img/m1/l01-p05-float-pitfall.jpg" cap="数学上精确的等式在有限精度浮点算术中未必成立；盲目用 |x−y| < ε 判断也会因量级不同而失效" p="L1 P5" />
  <Fig src="/img/m1/l01-p08-ariane5.jpg" cap="1996 年 Ariane 501 首飞 37 秒后因 64 位浮点转 16 位有符号整数溢出而坠毁" p="L1 P8" />
</FigGrid>

同一个数学量，换一种等价的写法，数值行为可以天壤之别 <Src p="L1 P6–7" />：
- **防溢出缩放（范数计算）**：直接算 $\|x\|_2 = \sqrt{\sum_i x_i^2}$ 时，若分量在 $10^{200}$ 量级，平方立刻溢出为 `Inf`；先提取 $m = \max_i |x_i|$ 改写为 $\|x\|_2 = m\sqrt{\sum_i (x_i/m)^2}$，所有中间值立刻落回 $[0, 1]$。
- **平移稳定化（Softmax 与 log-sum-exp）**：直接对 $z=(1000, 999, 998)$ 计算 $\mathrm{softmax}(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$ 会因 $e^{1000}$ 溢出得到 `NaN`；上下同除 $e^m$（$m=\max_j z_j$）变为
  $$\mathrm{softmax}(z)_i = \frac{e^{z_i - m}}{\sum_j e^{z_j - m}}$$
  数学完全等价，指数范围却安全缩至 $0, -1, -2$ <Src p="L1 P7" />。
- **长求和舍入累积**：反复累加时，截断与就近取整的误差偏置不同，工程中常用 **Kahan 补偿求和**<span class="en">Compensated Summation</span> 追踪并补回每步丢失的低位尾数 <Src p="L1 P6" />。

在分析浮点算法时，只需记住一个简洁的**理想化浮点模型**<span class="en">Floating-Point Model</span> <Src p="L1-AI P11" />：在无溢出/下溢时，对基本运算 $\circ \in \{+, -, \times, /\}$，
$$\mathrm{fl}(a \circ b) = (a \circ b)(1 + \delta), \qquad |\delta| \le u$$
其中**机器精度**<span class="en">Machine Epsilon</span> $u$ 在双精度下约为 $2^{-53} \approx 1.11 \times 10^{-16}$。单步舍入微不足道，真正可怕的是——**微小的扰动经过问题或算法后被疯狂放大**！

<Fig src="/img/m1/l01-p10-stability.jpg" cap="无论是机器人物理仿真长时间崩坏，还是神经网络对抗样本，本质都在追问同一个问题：微小扰动经计算会被放大多少？" p="L1 P10" size="md" />

为了把“问题太敏感”和“算法没写好”彻底拆开，数值分析建立了一套极其清晰的语言 <Src p="L1 P13–16" />：

::: def 误差度量、条件数与前向/后向稳定性 @L1 P13–16
设真实输入为 $x$，光滑映射为 $y = f(x)$，输入扰动为 $\Delta x$，输出变化 $\Delta f = f(x+\Delta x) - f(x)$：
1. **绝对误差与相对误差**<span class="en">Absolute &amp; Relative Error</span>：
   - 绝对误差 $|\Delta x|$ 与 $|\Delta f|$ 依赖单位和尺度；由中值定理，$|\Delta f| \approx |f'(x)|\,|\Delta x|$。
   - 相对误差 $\frac{|\Delta x|}{|x|}$ 与 $\frac{|\Delta f|}{|f(x)|}$ 消除量纲，适合跨量级比较。
2. **局部相对条件数**<span class="en">Condition Number</span>（当 $x \ne 0, f(x) \ne 0$）：
   $$\mathrm{cond}_f(x) := \left|\frac{x f'(x)}{f(x)}\right| \approx \frac{|\Delta f| / |f(x)|}{|\Delta x| / |x|}$$
   它度量的是**问题本身**对输入相对扰动的局部放大倍数，无量纲且与算法无关（例如 $f(x)=x^p$ 的条件数恒为 $|p|$）。
   - $\mathrm{cond}_f(x) \gg 1$ 称为**病态**<span class="en">Ill-Conditioned</span>；$\mathrm{cond}_f(x) \lesssim 1$ 称为**良态**<span class="en">Well-Conditioned</span>。
3. **前向误差与后向误差**<span class="en">Forward &amp; Backward Error</span>：设算法实际输出 $\widehat{y}$。
   - **前向误差**：输出离真值有多远，即 $\frac{|\widehat{y} - f(x)|}{|f(x)|}$；
   - **后向误差**：若能把 $\widehat{y}$ 解释为某个邻近输入 $\widetilde{x}$ 的精确解 $\widehat{y} = f(\widetilde{x})$，则最小的相对输入改动 $\frac{|\widetilde{x} - x|}{|x|}$ 即为后向误差。
   - 若一个算法总能保证后向误差在机器精度量级（“精确解了一个几乎相同的输入”），称其**后向稳定**<span class="en">Backward Stable</span>。
4. **数值分析黄金不等式**：
   $$\text{前向误差} \;\lesssim\; \mathrm{cond}_f(x) \times \text{后向误差}$$
:::

<Fig src="/img/m1/l01-ai-p14-fwd-bwd.jpg" cap="前向误差看输出端（红箭），后向误差把算法偏差折算回输入端（绿箭）——后者把算法质量与问题病态彻底解耦" p="L1-AI P14" size="md" />

::: qa 既然条件数很大时前向误差必然大，那算法设计还有什么意义？ @L1-AI P17
因为“前向误差 $\lesssim$ 条件数 $\times$ 后向误差”有两项因子！病态问题（条件数大）是自然界或建模给你的物理上限，任何算法都绕不过去；但一个**不稳定算法**会制造巨大的后向误差，把本来条件数很温和、完全能算准的问题也算废（比如没做平移的 Softmax 或无选主元的高斯消元）。好算法的目标就是把后向误差压到机器精度 $O(u)$，绝不浪费问题本来允许的精度。
:::

## 1.2 根的敏感性与 Wilkinson 多项式（直击 H1 Q2） <Src p="L1 P33–34" />

现在把上述条件性思想直接对准本章主角——**求根问题** $f(r)=0$。

假设我们手头算出的近似根 $\widehat{r}$ 代回原方程后，残差已经很小：$|f(\widehat{r})| = \eta = 10^{-8}$。这是否说明 $\widehat{r}$ 已经离真根 $r$ 很近了？**未必！**

把函数图像在根 $r$ 附近放大成一条直线：斜率是 $f'(r)$。同样把这条直线向上抬高 $\eta$，它与 $x$ 轴的交点水平滑移了多少？初中直角三角形一眼看穿：
$$\text{水平滑移 } |\Delta r| \approx \frac{\text{纵向残差 } \eta}{\text{切线斜率 } |f'(r)|}$$
斜率越陡，根被死死钉在原地；斜率越平（接近水平切线），哪怕微尘般的纵向扰动，也会把交点甩出十万八千里！

<Fig src="/img/m1/l01-ai-p20-root-cond.jpg" cap="同样是 η = 0.3 的纵向扰动：陡峭交叉时根只移动 0.5，平缓交叉时根被放大甩出 2.0，位移严格按 1/|f′(r)| 放大" p="L1-AI P20" size="md" />

更一般地，如果计算中产生的不是常数残差，而是函数级别的扰动 $\widetilde{f}_\varepsilon(x) = f(x) + \varepsilon p(x)$，那么简单根 $x^*$（满足 $f(x^*)=0, f'(x^*)\ne 0$）随扰动参数 $\varepsilon$ 的一阶移动速度是多少？先看下面这支 **10 秒 Manim 微动画**——当 20 次 Wilkinson 多项式的 $x^{19}$ 系数仅仅变动微不足道的 $2^{-23} \approx 1.19\times 10^{-7}$ 时，实轴上整齐排队的根群如何瞬间像烟花一样炸裂到复平面（而 $x^*=1$ 纹丝不动）！

<ManimPlayer
  src="/media/m1/m1-wilkinson-explosion.mp4"
  poster="/media/m1/m1-wilkinson-explosion-poster.jpg"
  title="Wilkinson 多项式微扰：系数动 2⁻²³，复平面根群剧烈炸裂"
  caption="实轴上 1..20 共 20 个实根在 ε 从 0 增至 2⁻²³ 过程中的真实轨迹：x*=1 几乎纹丝不动，而 10~20 处有 10 个根弹出实轴形成共轭复根弧，直击 A1 Q2 根敏感度公式。"
/>

::: hw [Homework #1 · 问题 #2] 根的扰动敏感度与 Wilkinson 多项式 {#hw1-q2}
**原题**：假设 $f(x)$ 和 $p(x)$ 是两个一阶可导的 $\mathbb{R}$ 上的函数。
1. 我们想计算函数 $f(x)$ 的根。但是因为计算带来的误差，我们可能实际上算的是另外一个函数 $f(x)+\varepsilon p(x)$ 的根。令 $x^*$ 为函数 $f$ 的根，它满足 $f(x^*)=0$。如果 $f'(x^*)\ne 0$，那么对于足够小的 $\varepsilon$，存在函数 $x(\varepsilon)$ 使得
   $$f(x(\varepsilon)) + \varepsilon p(x(\varepsilon)) = 0$$
   且 $x(0)=x^*$。假设这样的函数 $x(\varepsilon)$ 存在并且是可导的，请证明
   $$\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{\varepsilon=0} = -\frac{p(x^*)}{f'(x^*)}.$$
2. 假设 $f(x)$ 是 Wilkinson 多项式，定义为：
   $$f(x) := (x-1)(x-2)(x-3)\cdots(x-20).$$
   如果展开这个多项式，我们可以得到 $f(x)=a_0+a_1x+a_2x^2+\cdots+a_{20}x^{20}$，其中 $a_0,\dots,a_{20}$ 是对应次项的系数。如果我们刚好只有 $a_{19}$ 这一项系数有误差，那么，可以令 $p(x):=x^{19}$，并使用 (1) 中的模型来分析最终的误差。根据这里选取的 $f(x), p(x)$，请证明对于任意 $j \in \{1, 2, \dots, 20\} =: S$，有：
   $$\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{\varepsilon=0,\,x^*=j} = -\prod_{k \in S:\, k \ne j} \frac{j}{j-k}.$$
3. 在 (2) 中分别取 $x^*=1$ 和 $x^*=20$，并对比各自的 $\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}$，哪一个对这里的误差更加稳定？

---

#### 直观破题
- **第 (1) 问**：直接把恒等式 $f(x(\varepsilon))+\varepsilon p(x(\varepsilon))=0$ 两边对 $\varepsilon$ 求导（链式法则 + 乘法法则），再代入 $\varepsilon=0, x(0)=x^*$ 即可一行出结果！切忌写成 $\varepsilon = -f(x)/p(x)$ 后再求导，因为当 $p(x^*)=0$ 时分母会为零，而直接隐函数求导对任意 $p(x^*)$ 均无条件成立。
- **第 (2) 问**：Wilkinson 多项式写成因式连乘形式，求导时按乘法法则展开成 20 项之和；代入 $x=j$ 后，除了把 $(x-j)$ 求导消掉的那一项外，其余 19 项都含因子 $(j-j)=0$ 全部灰飞烟灭！剩下 $f'(j)=\prod_{k\ne j}(j-k)$ 恰好有 19 个因子，与分子的 $j^{19}$ 一一配对成连乘积。
- **第 (3) 问**：**极易算错分母！** 无论 $j=1$ 还是 $j=20$，分母绝对值都是 $19!$（相差的只是符号），但分子 $j^{19}$ 分别是 $1^{19}=1$ 和 $20^{19} \approx 5.24\times 10^{24}$！一个敏感度约 $8.2\times 10^{-18}$ 稳如磐石，另一个高达 $4.3\times 10^7$ 吹弹可破！

---

#### 满分严谨解答

**第 1 问证明：**
考虑恒等式
$$f(x(\varepsilon)) + \varepsilon p(x(\varepsilon)) = 0.$$
由于 $f, p, x$ 在相应点处一阶可导，对上式两边关于 $\varepsilon$ 求导，由链式法则和乘法法则得：
$$f'(x(\varepsilon))\,\frac{\mathrm{d}x}{\mathrm{d}\varepsilon} + p(x(\varepsilon)) + \varepsilon\, p'(x(\varepsilon))\,\frac{\mathrm{d}x}{\mathrm{d}\varepsilon} = 0.$$
令 $\varepsilon = 0$，并代入初始条件 $x(0) = x^*$，第三项因系数 $\varepsilon = 0$ 消失，得：
$$f'(x^*)\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{\varepsilon=0} + p(x^*) = 0.$$
因为题设 $f'(x^*) \ne 0$，两边同除以 $f'(x^*)$ 即得：
$$\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{\varepsilon=0} = -\frac{p(x^*)}{f'(x^*)}. \quad \blacksquare$$

*(注：严格的存在可导性由微积分中的隐函数定理保证，只要 $f, p \in C^1$ 且 $f'(x^*)\ne 0$ 即可。)*

---

**第 2 问证明：**
记 $S = \{1, 2, \dots, 20\}$，则 $f(x) = \prod_{k \in S}(x - k)$，$p(x) = x^{19}$。
对 $f(x)$ 应用乘积求导法则：
$$f'(x) = \sum_{m \in S} \prod_{k \in S:\, k \ne m} (x - k).$$
对任意给定的根 $x^* = j \in S$，代入上式：当 $m \ne j$ 时，连乘积 $\prod_{k \ne m}(j - k)$ 中包含因子 $(j - j) = 0$，故该项为 $0$；仅当 $m = j$ 时该项非零。因此：
$$f'(j) = \prod_{k \in S:\, k \ne j} (j - k) \ne 0.$$
注意集合 $\{k \in S : k \ne j\}$ 中共有 $20 - 1 = 19$ 个元素，故可将 $p(j) = j^{19}$ 拆成 $19$ 个 $j$ 相乘。由第 1 问结论立得：
$$\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{\varepsilon=0,\,x^*=j} = -\frac{p(j)}{f'(j)} = -\frac{j^{19}}{\prod_{k \in S:\, k \ne j}(j - k)} = -\prod_{k \in S:\, k \ne j} \frac{j}{j - k}. \quad \blacksquare$$

---

**第 3 问计算与对比：**
1. 当 $x^* = 1$ 时：
   $$\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{\varepsilon=0,\,x^*=1} = -\prod_{k=2}^{20} \frac{1}{1 - k} = -\frac{1}{(-1)(-2)\cdots(-19)} = -\frac{1}{(-1)^{19}\, 19!} = +\frac{1}{19!} \approx 8.22 \times 10^{-18}.$$
2. 当 $x^* = 20$ 时：
   $$\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{\varepsilon=0,\,x^*=20} = -\prod_{k=1}^{19} \frac{20}{20 - k} = -\frac{20^{19}}{19 \cdot 18 \cdots 1} = -\frac{20^{19}}{19!} \approx -4.31 \times 10^{7}.$$
3. **稳定性比较**：
   衡量根对系数扰动 $\varepsilon$ 的敏感度看导数绝对值 $\left|\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|$。两者之比高达
   $$\frac{\left|\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{x^*=20}\right|}{\left|\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{x^*=1}\right|} = 20^{19} \approx 5.24 \times 10^{24}.$$
   因为 $\frac{1}{19!} \ll \frac{20^{19}}{19!}$，所以 **$x^* = 1$ 对 $a_{19}$ 的系数误差极其稳定，远比 $x^* = 20$ 稳定**！（哪怕 $a_{19}=-210$ 仅被扰动 $\varepsilon = -2^{-23} \approx -1.19\times 10^{-7}$，大一些的根如 $15, 16$ 甚至会直接崩坏成共轭复根！） $\blacksquare$
:::

::: variant [期末高频变式] 问题 #2 如果改一改怎么考？
1. **哪一个根在 Wilkinson 多项式下最不稳定？** 不是 $j=20$，而是中间偏右的 $j=15, 16$！因为分母 $|f'(j)| = (j-1)!(20-j)!$ 在中间最小，而分子 $j^{19}$ 已经很大：例如 $j=16$ 时敏感度为 $\frac{16^{19}}{15!\,4!} \approx 2.4 \times 10^{12}$，比 $j=20$ 还要惨烈 $5$ 万倍！
2. **如果 $x^*$ 是 $m$ 重根（$f'(x^*)=0$）怎么办？** 一阶近似彻底失效！考察 $(x-r)^m - \varepsilon = 0$（$\varepsilon>0$），根的位移为 $|\Delta r| = \varepsilon^{1/m}$ <Src p="L1-AI P40" />。例如二重根遇到 $10^{-16}$ 的双精度舍入误差，根的位置误差立刻放大到 $\sqrt{10^{-16}} = 10^{-8}$——直接损失一半有效数字！
3. **改成扰动常数项 $a_0$（即 $p(x)=1$）**：此时 $\left|\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{x^*=j} = \frac{1}{(j-1)!(20-j)!}$，最稳定的变成两端 $j=1, 20$，最不稳定的变成正中央 $j=10, 11$！
:::

::: tldr
条件数属于问题、稳定性属于算法；求根时，切线斜率 $f'(r)$ 的倒数 $1/|f'(r)|$ 直接掌控根对函数误差的敏感程度，Wilkinson 多项式正是高次多项式“系数微变、根崩塌”的经典警示。
:::

---

<div class="part-label">PART 2 · 二分法、信息下界与多项式实根隔离</div>

## 1.3 神谕模型、二分法与单比特信息下界 <Src p="L1 P21–24" />

在设计具体求根算法之前，先像理论计算机科学家一样把问题定义严谨 <Src p="L1 P21" />：
- **承诺**<span class="en">Promise</span>：函数 $f$ 满足什么结构性质？（连续？单调？$C^2$ 光滑？给定异号区间？）
- **神谕 / 预言机**<span class="en">Oracle</span>：算法每次查询能拿到什么信息？（只给符号？给函数值 $f(x)$？还是连导数 $f'(x)$ 也给？）
- **精度与代价**<span class="en">Accuracy &amp; Cost</span>：要求输出 $\widehat{r}$ 满足 $| \widehat{r} - r | \le \varepsilon$，最少要查多少次？

先思考课件上的第一问：**为什么二分法必须假设 $f$ 连续，且事先给出异号区间？** <Src p="L1 P21" />
如果只承诺“$f$ 在 $[a,b]$ 里至少有一个根”而没有连续性或异号区间，对手可以轻松戏耍任何只做有限次查询的算法：无论你查哪 $T$ 个点 $x_1,\dots,x_T$，对手全都回答 $f(x_i)=1$，然后在没查过的两个相距 $>2\varepsilon$ 的空隙 $z_1, z_2$ 处分别偷偷挖一个向下扎到 $0$ 的窄坑——你的算法无法区分两个实例，必定至少在其中一个上误差 $> \varepsilon$！

<Fig src="/img/m1/l01-ai-p22-adversary.jpg" cap="对手思维实验：没有异号连续性等结构假设，有限次点查询永远无法锁定根的位置" p="L1-AI P22" size="md" />

一旦加上**连续性 + 异号端点 $f(a)f(b)<0$**，微积分的**介值定理**<span class="en">Intermediate Value Theorem</span> 就立下了一张铁打的军令状：**曲线想从 $x$ 轴下方不抬笔走到上方，中间至少要穿过 $x$ 轴一次！** 这就是**二分法**<span class="en">Bisection Method</span> 的全部威力。

<FigGrid>
  <Fig src="/img/m1/l01-p22-bisection.jpg" cap="只要 f 连续且 f(a)f(b) < 0，由介值定理 [a, b] 内必存在至少一个根 r" p="L1 P22" />
  <Fig src="/img/m1/l01-p23-bisection-step.jpg" cap="循环不变量：每次查询中点 mₖ，保留端点异号的那一半，区间长度严格减半" p="L1 P23" />
</FigGrid>

::: def 二分法的收敛界与单比特查询最优性 @L1 P24
设 $f \in C([a,b])$ 且 $f(a)f(b)<0$，初始区间 $[a_0, b_0] = [a, b]$。第 $k$ 步取中点 $m_k = \frac{a_k+b_k}{2}$：若 $f(m_k)=0$ 直接停止；否则保留异号半区间作为 $[a_{k+1}, b_{k+1}]$。
1. **区间收缩与误差上界**：经过 $n$ 次二分后，区间长度为 $b_n - a_n = \frac{b-a}{2^n}$。若输出当前区间中点 $x_n = \frac{a_n+b_n}{2}$，则区间内任意真根 $r$ 必满足
   $$|x_n - r| \le \frac{b_n - a_n}{2} = \frac{b - a}{2^{n+1}}.$$
2. **迭代次数**：要保证 $|x_n - r| \le \varepsilon$，只需
   $$n \ge \left\lceil \log_2 \frac{b - a}{2\varepsilon} \right\rceil = O\!\left(\log \frac{b - a}{\varepsilon}\right).$$
3. **单比特预言机下的信息论下界**<Src p="L1-AI P26" />：若预言机每次只返回一个符号比特 $Q_r(x) = \mathbf{1}[r \le x]$，则在 $[a,b]$ 中可选出 $N = \Theta\!\left(\frac{b-a}{\varepsilon}\right)$ 个两两距离 $>2\varepsilon$ 的候选根；$k$ 次自适应单比特查询至多产生 $2^k$ 条叶路径，要区分这 $N$ 个候选根必须满足 $2^k \ge N \implies k = \Omega\!\left(\log \frac{b-a}{\varepsilon}\right)$。因此，**在只用符号信息的模型下，二分法已经达到信息论最优！**
:::

### 1.3.1 从“找一个根”到“找全部根”：导数隔离法（直击 H2 Q2）

二分法虽然稳如泰山，但它有个明显的短板：**它只能帮你从异号区间里抠出一个根**。如果一个 $k$ 次多项式 $p(x)$ 在 $[a, b]$ 里藏了好几个根——甚至藏着不穿轴不变号的**偶重根**（比如 $(x-1)^2$，处处 $\ge 0$，永远找不到异号端点！）——怎么保证一个不漏地把它们全抓出来？

微积分里的 **Rolle 定理**给出了一把神兵利器：**原函数每两个相邻实根之间，导数必定至少有一个零点！** 反过来说，只要把导数 $p'(x)$ 的全部零点找出来当成“隔板”插进 $[a,b]$，每一格里 $p'(x)$ 不变号、$p(x)$ 严格单调，于是**每格内部至多只有一个根**！而求 $p'(x)$ 的根是一个次数减 1 的同类问题——一路递归到底，直到 $k-1$ 阶导数变成一条小学生都会解的一次直线！

::: hw [Homework #2 · 问题 #2] 多项式导数零点与实根隔离算法 {#hw2-q2}
**原题**：考虑一个多项式 $p(x) = a_k x^k + \cdots + a_1 x + a_0$。不失一般性，假设 $k \ge 1$ 并且 $a_k \ne 0$。
1. 假设 $p'(x)$ 在区间 $(a, b)$ 没有根，那么 $p(x)$ 在 $(a, b)$ 能有多少根？
2. 利用 (1) 中的结果，请给出一个迭代算法来估计 $p(x)$ 的所有根。（假设我们知道 $p(x)$ 的所有根都在区间 $[a, b]$ 中，并且他们之间的距离至少是 $\varepsilon$。）

---

#### 直观破题
- **第 (1) 问**：Rolle 定理的逆否命题——如果 $(a,b)$ 里有两个不同的根，那图像从 $0$ 出发再绕回 $0$，中途必定要“拐弯”（导数为 $0$），与 $p'$ 无根矛盾！所以**至多 $1$ 个根（即 $0$ 个或 $1$ 个）**。
- **第 (2) 问**：把多项式求导链 $p^{(k-1)}, p^{(k-2)}, \dots, p', p$ 想成一座从 $1$ 次搭到 $k$ 次的梯子！
  - 最底层 $p^{(k-1)}(x)$ 是线性函数，有唯一闭式根；
  - 每一层假设已知 $p^{(j+1)}$ 在 $(a,b)$ 内的有序根 $r_1 < \dots < r_m$，它们把 $[a,b]$ 切分成 $m+1$ 个严格单调子区间 $[r_i, r_{i+1}]$（其中 $r_0=a, r_{m+1}=b$）；
  - 对每个子区间：如果两端点严格异号，就用二分法把唯一的内部根锁到所需精度；**千万别忘了检查隔板端点 $r_i$ 本身**——因为任何重数 $\ge 2$ 的重根（尤其是不会变号的偶重根！）同时也是导数的根，必然正好落在隔板 $r_i$ 上！
  - 既然题目额外给出了“相邻根间距至少 $\varepsilon$”，我们在数值实现时还要说明：用足够高精度 $\delta \ll \varepsilon$ 精化每一层的导数根，或对接近零的端点附近做极小邻域检查，就能防止近似隔板偏移导致相邻异号根被漏判或把同一根重复输出。

---

#### 满分严谨解答

**第 1 问证明：**
$p(x)$ 在开区间 $(a, b)$ 内**至多有 $1$ 个根**（即可能有 $0$ 个或 $1$ 个根）。

*证明（反证法）*：假设 $p(x)$ 在 $(a,b)$ 内至少有两个不同的实根 $x_1, x_2$，不妨设 $a < x_1 < x_2 < b$。因为多项式 $p(x)$ 在闭区间 $[x_1, x_2]$ 上连续、在开区间 $(x_1, x_2)$ 内可导，且 $p(x_1) = p(x_2) = 0$，由 **Rolle 定理**可知，存在 $\xi \in (x_1, x_2) \subset (a, b)$ 使得 $p'(\xi) = 0$。这与已知条件“$p'(x)$ 在 $(a,b)$ 内没有根”矛盾！

同时两种可能都可达到（例如 $p(x)=x^2+1$ 在 $(0,1)$ 内有 $0$ 个根，$p(x)=x-0.5$ 在 $(0,1)$ 内有 $1$ 个根）。故 $p(x)$ 在 $(a,b)$ 内至多有 $1$ 个根。 $\blacksquare$

*(推论：由于多项式 $p'(x)$ 连续且在 $(a,b)$ 内无零点，由介值定理 $p'(x)$ 在 $(a,b)$ 内严格保号，因此 $p(x)$ 在闭区间 $[a,b]$ 上严格单调！)*

---

**第 2 问算法设计与正确性分析：**

设目标估计精度为 $\tau > 0$（通常取 $\tau \ll \varepsilon/2$）。利用第 1 问的严格单调隔板性质，设计**自底向上逐阶恢复实根的迭代算法**（等价于按导数阶数递推）：

1. **求导预处理**：计算多项式的各阶导数序列 $q_1, q_2, \dots, q_k$，其中
   $$q_j(x) := p^{(k-j)}(x), \qquad j = 1, 2, \dots, k.$$
   显然 $\deg(q_j) = j$，$q_j' = q_{j-1}$，且 $q_k(x) = p(x)$。
2. **基例（$j = 1$）**：$q_1(x) = p^{(k-1)}(x) = k! \, a_k x + (k-1)! \, a_{k-1}$ 是一次线性多项式，直接解得其唯一实根 $r^* = -\frac{a_{k-1}}{k a_k}$。若 $r^* \in (a, b)$，令列表 $R_1 = [r^*]$；否则令 $R_1 = []$。
3. **逐阶迭代恢复（$j = 2, 3, \dots, k$）**：
   假设已得到 $q_j' = q_{j-1}$ 在 $(a,b)$ 内的所有实根（按升序排列）$R_{j-1} = [r_1, r_2, \dots, r_m]$。构造有序分割点：
   $$c_0 = a < c_1 = r_1 < c_2 = r_2 < \dots < c_m = r_m < c_{m+1} = b.$$
   初始化 $R_j = []$，执行以下两步扫描：
   - **步骤 A（检查分割点自身——捕获区间端点与重根）**：对每个 $c_i$（$i=0, 1, \dots, m+1$），若 $q_j(c_i) = 0$（数值计算中为 $|q_j(c_i)|$ 低于对应阈值，或确认局部极值点触及零轴），则将 $c_i$ 加入 $R_j$。
   - **步骤 B（扫描每个严格单调子区间 $(c_i, c_{i+1})$）**：对每个 $i = 0, 1, \dots, m$，由于 $q_j'$ 在 $(c_i, c_{i+1})$ 上无根，由第 1 问可知 $q_j$ 在 $[c_i, c_{i+1}]$ 上严格单调且在 $(c_i, c_{i+1})$ 内至多有一个根。
     - 若 $q_j(c_i) \cdot q_j(c_{i+1}) < 0$：由介值定理与严格单调性，$(c_i, c_{i+1})$ 内**存在且唯一存在**一个实根！在 $[c_i, c_{i+1}]$ 上运行**二分法**，经 $\left\lceil \log_2 \frac{c_{i+1}-c_i}{2\delta_j} \right\rceil$ 步（精度 $\delta_j$ 逐层收紧，如 $\delta_j \ll \min(\tau, \varepsilon/4)$）求得该根的近似值并加入 $R_j$。
     - 若 $q_j(c_i) \cdot q_j(c_{i+1}) \ge 0$：由严格单调性，$(c_i, c_{i+1})$ 内不可能存在根，直接跳过。
   - 对 $R_j$ 排序并合并距离小于 $\varepsilon/2$（在顶层 $j=k$ 时）或精度容差内的重复点。
4. **输出**：循环至 $j=k$ 结束后，输出 $R_k$ 作为 $p(x)$ 在 $[a,b]$ 中所有实根的估计集合。

**正确性与复杂度说明**：
- **完备性（不漏根）**：$p(x)$ 的任意实根 $r \in [a,b]$ 要么恰好是某阶导数的零点或边界点 $a,b$（必在步骤 A 捕获，包括所有偶重根与奇重根），要么严格落在某个单调开区间 $(c_i, c_{i+1})$ 内且为简单穿轴根（必使端点严格异号，在步骤 B 由二分法唯一锁定）。
- **如何利用根距下界 $\varepsilon$ 控制数值误差**：由于每次二分最多在 $O(\log\frac{b-a}{\delta})$ 步内完成，总计至多执行 $1 + 2 + \dots + k = O(k^2)$ 次二分。特别地，在顶层 $j=k$，题设保证 $p(x)$ 的相邻根间距 $\ge \varepsilon$，只要将二分误差控制在 $\tau < \varepsilon/2$，就能严格区分并隔离 $p(x)$ 的每一个不同实根；在有限精度下，对 $q_{j-1}$ 的近似零点 $\hat{r}_i$ 取极小扰动精度 $\delta_{j-1}$ 使得极值附近符号判断不反转，即可保证逐层稳定。总函数求值次数为 $O\!\left(k^2 \log\frac{b-a}{\delta}\right)$。 $\blacksquare$
:::

::: variant [期末高频变式] 问题 #2 如果改一改怎么考？
1. **有人问：“既然已知相邻根间距 $\ge \varepsilon$，我直接把 $[a,b]$ 按步长 $\varepsilon/2$ 切分，对每小段查异号再二分，不就不用求导了吗？”**
   **经典陷阱！** 只要多项式存在**偶重根**（如 $p(x)=(x-1)^2(x-3)$），在 $x=1$ 两侧 $p(x)$ 同号不穿轴，固定网格查异号会**彻底漏掉所有偶重根**！而导数递归隔离法把偶重根精准暴露为 $p'$ 的零点（驻点），一网打尽！
2. **变式：已知 $p(x)$ 的所有根均为单根（无重根）且间距 $\ge \varepsilon$**：此时直接以步长 $h < \varepsilon$ 均匀剖分 $[a,b]$，每个小区间内至多含 1 个单根且必穿轴变号，于是无需递归求导，直接扫描 $O((b-a)/\varepsilon)$ 个网格点 + 二分即可！
:::

---

<div class="part-label">PART 3 · 不动点迭代、压缩映射与莫比乌斯动力学</div>

## 1.4 不动点迭代、蛛网图与局部稳定性 <Src p="L1 P25–32" />

二分法像拿着一把钳子死死夹住区间，稳健但只用到了符号，每步最多赚 $1$ 比特精度。要想跑得更快，我们换一种截然不同的哲学：**不再维护区间，而是只维护一个当前点 $x_k$，让一个精心设计的迭代规则 $g$ 自动把它一步步推向目标！**

把求根方程 $f(x)=0$ 改写成等价的**不动点方程**<span class="en">Fixed-Point Equation</span> $g(x)=x$，然后不断自我喂入：
$$x_{k+1} = g(x_k), \qquad k = 0, 1, 2, \dots$$
在几何上，这个过程对应一张极其迷人的**蛛网图**<span class="en">Cobweb Diagram</span> <Src p="L1 P28" />：从横轴上的 $x_0$ 出发，**竖直走到曲线 $y=g(x)$** 得到高度 $x_1=g(x_0)$，再**水平折到对角线 $y=x$** 把高度重新翻译成新的横坐标 $x_1$，如此周而复始！

<Fig src="/img/m1/l01-p28-cobweb.jpg" cap="不动点迭代的几何图像：竖直碰 y=g(x) 完成计算，水平碰 y=x 完成赋值，交点 r 即为不动点" p="L1 P28" size="md" />

同样一个方程，可以改写出截然不同的动力系统 <Src p="L1 P26, L1-AI P27" />：
- 方程 $x=0$ 改写成 $x=2x$，迭代 $x_{k+1}=2x_k=2^k x_0$，只要 $x_0 \ne 0$ 立刻飞向无穷；
- 方程 $x^2=2$ 改写成 $g_1(x)=\frac{2}{x}$，从 $x_0=1$ 出发在 $1 \to 2 \to 1 \to 2 \cdots$ 间死循环；但改写成巴比伦平均 $g_2(x)=\frac{1}{2}\left(x+\frac{2}{x}\right)$，短短 4 步误差就跌破 $10^{-12}$！

到底是什么决定了不动点 $r$ 是把周围点吸进来的“黑洞”，还是把周围点弹飞的“山顶”？**答案就是导数 $|g'(r)|$！**

::: def 不动点收敛定理、收敛阶与压缩映射 @L1 P27–32
1. **极限必为不动点**<Src p="L1 P27" />：若 $g$ 连续且 $x_{k+1}=g(x_k)$ 收敛到 $r$，则 $g(r) = g(\lim x_k) = \lim g(x_k) = \lim x_{k+1} = r$。
2. **局部线性化与收敛判据**<Src p="L1 P30–32" />：设 $g \in C^1$ 且 $g(r)=r$，记误差 $e_k = |x_k - r|$。由中值定理，存在 $\xi_k$ 介于 $x_k$ 与 $r$ 之间，使
   $$x_{k+1} - r = g(x_k) - g(r) = g'(\xi_k)(x_k - r) \implies e_{k+1} = |g'(\xi_k)|\, e_k.$$
   - **稳定（吸引）不动点**：若 $\rho := |g'(r)| < 1$，取 $q = \frac{1+\rho}{2} < 1$，由 $g'$ 连续性在 $r$ 附近有 $|g'(x)| \le q$，故只要 $x_0$ 足够近就有 $e_{k+1} \le q e_k \to 0$，且渐近收敛率 $S := \lim_{k\to\infty}\frac{e_{k+1}}{e_k} = |g'(r)| = \rho$。
   - **不稳定（排斥）不动点**：若 $|g'(r)| > 1$，附近任意微小扰动都会被逐轮放大。
3. **收敛阶**<span class="en">Order of Convergence</span> <Src p="L1-AI P31" />：若 $e_k \to 0$ 且存在 $p \ge 1$ 和常数 $0 < C < \infty$（$p=1$ 时要求 $C < 1$）使 $\lim_{k\to\infty}\frac{e_{k+1}}{e_k^p} = C$，称收敛阶为 $p$：$p=1$ 为**线性收敛**，$p>1$ 为**超线性收敛**，$p=2$ 为**二次收敛**。
4. **一维 Banach 压缩映射定理**<span class="en">Contraction Mapping Theorem</span> <Src p="L1-AI P30" />：若 $g:[a,b]\to[a,b]$ 满足全局 Lipschitz 压缩条件 $|g(x)-g(y)| \le q|x-y|$（$0 \le q < 1$），则 $g$ 在 $[a,b]$ 上存在**唯一**不动点 $r$，且对任意初值 $x_0 \in [a,b]$ 均有 $|x_k - r| \le q^k |x_0 - r|$。
:::

亲手在下方的蛛网实验室里切一切 **H1 Q1 莫比乌斯映射**、**$\cos x$** 和 **$x^2=2$ 的好坏改写**，看一看交比坐标 $w_k$ 如何把弯曲的非线性迭代拉直成一道完美的等比数列！

<M1FixedPointMobiusLab />

### 1.4.1 莫比乌斯变换的不动点与全局收敛（直击 H1 Q1）

普通的局部收敛定理只敢承诺“初值离不动点足够近时会收敛”，但有一类极其优雅的变换——**莫比乌斯变换**<span class="en">Möbius Transformation</span> $f(z)=\frac{az+b}{cz+d}$——我们竟然能用一次**坐标换元**把它变成纯线性缩放 $w_{n+1} = k \cdot w_n$，从而一眼看穿**整个扩充复平面**（包括无穷远点 $\infty$ 和极点！）上任意初值的终极命运！

::: hw [Homework #1 · 问题 #1] 扩充复平面莫比乌斯变换的不动点与迭代收敛 {#hw1-q1}
**原题**：考虑定义在扩充复平面上的函数
$$f(z) := \frac{az+b}{cz+d}.$$
其中 $a,b,c,d$ 为复数。（扩充复平面是指普通的复平面加入无穷远点构成的集合，即 $\widehat{\mathbb{C}}=\mathbb{C}\cup\{\infty\}$。当 $c \ne 0$ 时，定义 $f\!\left(-\frac{d}{c}\right)=\infty$，$f(\infty)=\frac{a}{c}$；当 $c=0$ 时，定义 $f(\infty)=\infty$。）
1. 任意给定 $f(z)$，它可能有几个不同的不动点？
2. 试分析 $f(z)=\frac{5z+1}{z+5}$ 的不动点迭代过程，在初始值为任意实数 $z_0 \in \mathbb{R}\cup\{\pm\infty\}$ 的收敛情况。

*提示*：可以证明，当 $f(z)$ 有两个不动点 $\gamma_1, \gamma_2$ 时，存在常数 $k$ 满足以下标准型：
$$\frac{f(z)-\gamma_1}{f(z)-\gamma_2} = k \cdot \frac{z-\gamma_1}{z-\gamma_2}.$$

---

#### 直观破题
- **第 (1) 问**：千万别漏掉**无穷远点 $\infty$** 和**恒等变换**！
  - 当 $c=0$ 时，定义已经写明 $f(\infty)=\infty$，所以 $\infty$ **白送一个不动点**！有限复平面上剩下一次方程 $(d-a)z=b$，按 $a=d$ 且 $b=0$（全体 $\widehat{\mathbb{C}}$ 都是不动点，无穷多个）、$a=d$ 且 $b\ne 0$（平移变换，仅 $\infty$ 一个不动点）、$a\ne d$（两个不动点）分类。
  - 当 $c\ne 0$ 时，$f(\infty)=a/c \ne \infty$，故 $\infty$ 不是不动点；所有不动点都是二次方程 $cz^2+(d-a)z-b=0$ 的复根，按判别式 $\Delta=(d-a)^2+4bc$ 是否为 $0$ 分为 $2$ 个或 $1$ 个不动点！（注：只要分子分母不全为零，$ad-bc=0$ 的常值函数也涵盖在二次方程里，依然恰有 $1$ 个或 $2$ 个不动点，下面分类中一并严谨核验。）
- **第 (2) 问**：把两个不动点 $\gamma_1=1, \gamma_2=-1$ 当成坐标系的“原点 $0$”和“无穷远 $\infty$”，做变换 $w = \frac{z-1}{z+1}$！奇迹发生了：看似弯弯绕绕的分式迭代 $z_{n+1}=\frac{5z_n+1}{z_n+5}$，在 $w$ 眼里只是最简单的等比压缩 $w_{n+1}=\frac{2}{3}w_n$！所以只要起点不是那个被映射到 $w_0=\infty$ 的排斥点 $z_0=-1$，无论 $z_0$ 选在多远、哪怕正好踩到极点 $z_0=-5$（一步跳到 $\infty$，下一步跳到 $5$）或直接从 $\pm\infty$ 出发，全都乖乖奔向 $w_n\to 0 \iff z_n \to 1$！

---

#### 满分严谨解答

**第 1 问解答（不动点个数的完整分类）：**

假定 $f(z)=\frac{az+b}{cz+d}$ 在 $\widehat{\mathbb{C}}$ 上有意义（即 $c,d$ 不全为 $0$，且若 $ad-bc=0$ 则 $f$ 退化为常值映射；下面按 $c=0$ 与 $c\ne 0$ 穷举讨论）：

- **情形一：$c = 0$**（此时必有 $d \ne 0$）。
  由定义 $f(\infty) = \infty$，故 $z = \infty$ 恒为一个不动点。对于有限复数 $z \in \mathbb{C}$，不动点方程 $\frac{az+b}{d} = z$ 等价于
  $$(d - a)z = b.$$
  - 若 $a = d \ne 0$ 且 $b = 0$：则 $f(z) \equiv z$ 为恒等映射，$\widehat{\mathbb{C}}$ 上**每一个点**都是不动点，共有**无穷多个**（不可数多个）不动点。
  - 若 $a = d \ne 0$ 且 $b \ne 0$：则方程 $(d-a)z=b$ 在 $\mathbb{C}$ 中无解，此时仅有 $z = \infty$ **这 $1$ 个**不动点。
  - 若 $a \ne d$：方程在 $\mathbb{C}$ 中有唯一有限解 $z_1 = \frac{b}{d-a}$，连同 $z_2 = \infty$，共有 **$2$ 个**不同的不动点。（注：即便退化到 $a=0$ 的常值函数 $f(z)=b/d$，按题面 $c=0$ 约定 $f(\infty)=\infty$，仍有 $b/d$ 与 $\infty$ 这 $2$ 个不动点；若常规限定非退化莫比乌斯变换 $ad-bc \ne 0$，则必有 $a \ne 0$，结论完全一致。）

- **情形二：$c \ne 0$**。
  由定义 $f(\infty) = \frac{a}{c} \in \mathbb{C}$，故 $\infty$ 不是不动点；又 $f(-d/c)=\infty \ne -d/c$，故极点 $-d/c$ 也不是不动点。
  对任意 $z \in \mathbb{C}\setminus\{-d/c\}$，不动点方程 $\frac{az+b}{cz+d} = z$ 等价于一元二次方程：
  $$c z^2 + (d - a)z - b = 0.$$
  （若 $ad-bc=0$，即常值映射 $f(z) \equiv a/c$，代入检验 $-d/c$ 可能是方程的增根：此时 $c(-d/c)^2 + (d-a)(-d/c) - b = \frac{ad-bc}{c}=0$！因此若包含退化常值情形 $ad=bc$，唯一真正的有限不动点是 $z=a/c$，恰为 **$1$ 个**不动点。）
  对非退化情形 $ad - bc \ne 0$，$-d/c$ 不是二次方程的根，记判别式
  $$\Delta := (d - a)^2 + 4bc.$$
  - 若 $\Delta \ne 0$：二次方程在 $\mathbb{C}$ 中有两个互异复根，故 $f$ 有 **$2$ 个**不同的不动点。
  - 若 $\Delta = 0$：二次方程在 $\mathbb{C}$ 中有一个二重根 $z = \frac{a-d}{2c}$，故 $f$ 有且仅有 **$1$ 个**不动点。

**综上**：任意给定的 $f(z)=\frac{az+b}{cz+d}$，它可能有 **$1$ 个、$2$ 个，或无穷多个**（仅当 $f(z)\equiv z$ 恒等映射时）不同的不动点。（绝不可能为 $0$ 个，也不可能是大于 $2$ 的有限个！）

---

**第 2 问解答（$f(z) = \frac{5z+1}{z+5}$ 的全实轴迭代收敛分析）：**

1. **求不动点**：解 $f(z) = z \iff \frac{5z+1}{z+5} = z \iff z^2 = 1$，得两个不同不动点 $\gamma_1 = 1$，$\gamma_2 = -1$。
2. **化为标准型（莫比乌斯共轭坐标）**：直接计算
   $$f(z) - 1 = \frac{5z+1 - (z+5)}{z+5} = \frac{4(z-1)}{z+5}, \qquad f(z) + 1 = \frac{5z+1 + (z+5)}{z+5} = \frac{6(z+1)}{z+5}.$$
   两式相除，对所有 $z \in \widehat{\mathbb{C}}$（在扩充复平面连续延拓意义下）成立标准型：
   $$\frac{f(z) - 1}{f(z) + 1} = \frac{2}{3} \cdot \frac{z - 1}{z + 1}.$$
3. **构造共轭变量 $w_n$**：记迭代序列为 $z_{n+1} = f(z_n)$，定义双射变换 $T : \widehat{\mathbb{C}} \to \widehat{\mathbb{C}}$：
   $$w_n := T(z_n) = \frac{z_n - 1}{z_n + 1}, \qquad \text{其逆变换为 } z_n = T^{-1}(w_n) = \frac{1 + w_n}{1 - w_n}.$$
   特别核对边界点：
   - 当 $z = -1$ 时，$T(-1) = \infty$；
   - 当 $z = \pm\infty$（在 $\widehat{\mathbb{C}}$ 中均为同一个无穷远点 $\infty$）时，$T(\infty) = 1$；
   - 当 $z = -5$ 时，$f(-5) = \infty$，同时 $T(-5) = \frac{-6}{-4} = \frac{3}{2}$，代入递推 $\frac{2}{3} \cdot \frac{3}{2} = 1 = T(\infty)$，完美自洽！
4. **分类得出全部实初值 $z_0 \in \mathbb{R} \cup \{\pm\infty\}$ 的收敛情况**：
   由标准型，对一切 $n \ge 0$ 有
   $$w_{n+1} = \frac{2}{3} w_n \implies w_n = \left(\frac{2}{3}\right)^n w_0.$$
   - **情况 A：$z_0 = -1$**。
     因 $-1$ 是不动点，对所有 $n \ge 0$ 恒有 $z_n = -1$，故序列**恒定收敛于 $-1$**（但 $-1$ 是排斥不动点，只要初值偏离 $-1$ 一丁点就会被推走）。
   - **情况 B：$z_0 \in (\mathbb{R} \cup \{\pm\infty\}) \setminus \{-1\}$**。
     - 若 $z_0 = \pm\infty$：由定义 $z_1 = f(\infty) = 5$，$w_0 = 1$；
     - 若 $z_0 = -5$：由定义 $z_1 = f(-5) = \infty$，$z_2 = 5$，$w_0 = \frac{3}{2}$；
     - 对其余所有 $z_0 \in \mathbb{R} \setminus \{-1, -5\}$，$w_0 = \frac{z_0 - 1}{z_0 + 1} \in \mathbb{R}$ 为有限实数。
     无论哪种情况，$w_0$ 均为有限实数，因此当 $n \to \infty$ 时，
     $$w_n = \left(\frac{2}{3}\right)^n w_0 \longrightarrow 0.$$
     由逆变换 $T^{-1}(w) = \frac{1+w}{1-w}$ 在 $w=0$ 处的连续性，立得：
     $$\lim_{n \to \infty} z_n = \lim_{n \to \infty} \frac{1 + w_n}{1 - w_n} = \frac{1 + 0}{1 - 0} = 1.$$
     *(附注：若 $w_0 = \left(\frac{3}{2}\right)^m$ 对某正整数 $m$ 成立，则在第 $m$ 步恰好出现 $w_m = 1 \iff z_m = \infty$，接着 $z_{m+1} = 5$ 进入有限实数域，之后单调收敛至 $1$，不影响极限 $\lim_{n\to\infty} z_n = 1$！)*

**最终结论**：当 $z_0 = -1$ 时，$z_n \equiv -1$；当 $z_0 \in (\mathbb{R}\cup\{\pm\infty\}) \setminus \{-1\}$ 时，迭代序列**总是收敛于 $1$**（以线性收敛速率 $2/3$）。 $\blacksquare$
:::

::: variant [期末高频变式] 问题 #1 如果改一改怎么考？
1. **如果算出的缩放因子 $|k| = 1$（例如 $k = -1$ 或 $k = e^{i\theta}$）怎么办？**
   此时两个不动点都是中性的（椭圆型莫比乌斯变换）：$w_n = e^{in\theta} w_0$ 绕圆周永远旋转，除两个不动点自身外，**从任何其他初值出发都不收敛**！（如 $k=-1$ 时所有点都是 2-周期点！）
2. **如果 $f$ 只有一个重不动点 $\gamma$（抛物型，如 $f(z)=\frac{2z-1}{z}$ 仅有不动点 $1$）？**
   标准型变为**平移** $\frac{1}{f(z)-\gamma} = \frac{1}{z-\gamma} + \beta$（$\beta\ne 0$），于是 $\frac{1}{z_n-\gamma} = \frac{1}{z_0-\gamma} + n\beta \to \infty$，意味着对**全平面所有初值**都有 $z_n \to \gamma$，但收敛极慢——仅次线性 $O(1/n)$！
:::

---

## 1.5 混合压缩映射迭代（直击 H1 Q3）

Banach 压缩映射定理说：重复施加**同一个**压缩映射 $g$，任意两点的距离以 $q^T$ 指数收缩。如果对手每一步都可以从**多个压缩映射**里任意挑一个来复合——就像连分数展开里不断交替施加 $x \mapsto \frac{1}{2+x}$ 与 $x \mapsto \frac{1}{3+x}$——轨道还会失去对初始位置的记忆吗？

**会的！只要每一个候选映射都把定义域映回自身且有统一压缩率 $q < 1$，无论对手怎么打乱顺序，距离依然以至少 $q^T = e^{-(\ln(1/q))T}$ 的速度指数级坍缩！**

::: hw [Homework #1 · 问题 #3] 双压缩映射任意混合迭代的一致指数收缩 {#hw1-q3}
**原题**：假设 $f_0(x) := \frac{1}{2+x}$，$f_1(x) := \frac{1}{3+x}$。我们将会考虑由 $f_0$ 和 $f_1$ 可能生成的所有混合迭代方式。

任意给定一个可数无穷长的二进制串 $\sigma \in \{0,1\}^{\mathbb{N}}$，我们通过 $\sigma$ 的有限前序来指定使用 $f_0$ 和 $f_1$ 进行混合迭代的方式。任意给定正整数 $T \ge 3$，定义
$$g_\sigma^T := f_{\sigma(T)} \circ f_{\sigma(T-1)} \circ \cdots \circ f_{\sigma(1)}.$$
证明存在绝对常数 $C > 0$ 使得对于任意的二进制串 $\sigma \in \{0,1\}^{\mathbb{N}}$、正整数 $T \ge 3$，都满足
$$\forall x_1, x_2 \in \mathbb{R}_{\ge 0}, \qquad \left|g_\sigma^T(x_1) - g_\sigma^T(x_2)\right| \le \exp(-C \cdot T) \cdot |x_1 - x_2|.$$

---

#### 直观破题
1. **先查定义域封闭性（容易漏写的关键一步！）**：要把单步不等式连续套用 $T$ 次，必须先确认：只要 $x \ge 0$，经过 $f_0$ 或 $f_1$ 之后，输出**仍然落在 $\mathbb{R}_{\ge 0}$ 里**！这里显然 $f_0(x) = \frac{1}{2+x} > 0$、$f_1(x) = \frac{1}{3+x} > 0$，满足自映射不变性。
2. **算单步最坏压缩率**：在 $\mathbb{R}_{\ge 0}$ 上，$f_0'(x) = -\frac{1}{(2+x)^2}$ 的绝对值最大值在 $x=0$ 处取到 $\frac{1}{4}$；$f_1'(x) = -\frac{1}{(3+x)^2}$ 的绝对值最大值在 $x=0$ 处取到 $\frac{1}{9}$。两者连最松的那个都把距离砍成原来的 $\frac{1}{4}$！
3. **链式叠乘**：复合 $T$ 次最多乘上 $(1/4)^T = \exp(-(\ln 4)T)$，取绝对常数 $C = \ln 4 > 0$ 干净利落证毕！

---

#### 满分严谨解答

**第一步（定义域不变性）**：
对任意 $x \in \mathbb{R}_{\ge 0}$，有 $2+x \ge 2 > 0$ 且 $3+x \ge 3 > 0$，因此
$$f_0(x) = \frac{1}{2+x} \in \left(0, \frac{1}{2}\right] \subset \mathbb{R}_{\ge 0}, \qquad f_1(x) = \frac{1}{3+x} \in \left(0, \frac{1}{3}\right] \subset \mathbb{R}_{\ge 0}.$$
故 $f_0(\mathbb{R}_{\ge 0}) \subseteq \mathbb{R}_{\ge 0}$ 且 $f_1(\mathbb{R}_{\ge 0}) \subseteq \mathbb{R}_{\ge 0}$。由此通过归纳可知，对任意 $\sigma \in \{0,1\}^{\mathbb{N}}$、任意 $t \ge 1$ 及任意 $x \in \mathbb{R}_{\ge 0}$，中间迭代点 $g_\sigma^t(x)$ 始终落在 $\mathbb{R}_{\ge 0}$ 内。

**第二步（单步一致压缩界）**：
对任意 $x, y \in \mathbb{R}_{\ge 0}$：
- 对于 $f_0$，由于 $(2+x)(2+y) \ge 2 \times 2 = 4$，有
  $$|f_0(x) - f_0(y)| = \left|\frac{1}{2+x} - \frac{1}{2+y}\right| = \frac{|y - x|}{(2+x)(2+y)} \le \frac{1}{4}|x - y|.$$
- 对于 $f_1$，由于 $(3+x)(3+y) \ge 3 \times 3 = 9$，有
  $$|f_1(x) - f_1(y)| = \left|\frac{1}{3+x} - \frac{1}{3+y}\right| = \frac{|y - x|}{(3+x)(3+y)} \le \frac{1}{9}|x - y| \le \frac{1}{4}|x - y|.$$
因此，无论 $b \in \{0, 1\}$ 取何值，统一成立
$$\forall x, y \in \mathbb{R}_{\ge 0}, \qquad |f_b(x) - f_b(y)| \le \frac{1}{4}|x - y|.$$

**第三步（对 $T$ 归纳完成证明）**：
对任意 $\sigma \in \{0,1\}^{\mathbb{N}}$、任意正整数 $T \ge 1$（特别包含 $T \ge 3$）和任意 $x_1, x_2 \in \mathbb{R}_{\ge 0}$，记 $y_t := g_\sigma^t(x_1)$、$z_t := g_\sigma^t(x_2)$（$y_0=x_1, z_0=x_2$）。由第一步 $y_{t-1}, z_{t-1} \in \mathbb{R}_{\ge 0}$，反复应用第二步的不等式 $T$ 次得：
$$\left|g_\sigma^T(x_1) - g_\sigma^T(x_2)\right| = |y_T - z_T| = \left|f_{\sigma(T)}(y_{T-1}) - f_{\sigma(T)}(z_{T-1})\right| \le \frac{1}{4}|y_{T-1} - z_{T-1}| \le \cdots \le \left(\frac{1}{4}\right)^T |x_1 - x_2|.$$
取绝对常数 $C := \ln 4 > 0$（完全独立于 $\sigma, T, x_1, x_2$），注意到 $\left(\frac{1}{4}\right)^T = \exp(-T \ln 4) = \exp(-C \cdot T)$，即证得：
$$\left|g_\sigma^T(x_1) - g_\sigma^T(x_2)\right| \le \exp(-C \cdot T) \cdot |x_1 - x_2|. \quad \blacksquare$$
:::

::: variant [期末高频变式] 问题 #3 如果改一改怎么考？
1. **如果把 $f_0$ 改成临界映射 $f_0(x) = \frac{1}{1+x}$（此时在 $x=0$ 处 $|f_0'(0)| = 1$，不再严格 $<1$！）怎么办？**
   **这才是题面特意提示 $T \ge 3$ 的深意！** 哪怕单步 $f_0(x)=\frac{1}{1+x}$ 在 $x=0$ 处导数为 $-1$，但走一步后 $f_0(x) \in (0, 1]$，再走一步 $f_0(f_0(x)) = \frac{1+x}{2+x} \in [\frac{1}{2}, 1)$——此时连续复合两步的导数 $\left|\frac{\mathrm{d}}{\mathrm{d}x}\frac{1+x}{2+x}\right| = \frac{1}{(2+x)^2} \le \frac{1}{4} < 1$！所以如果考卷把分母 $2, 3$ 改成 $1, 2$，你绝不能用单步界 $1$，而要**把相邻两步打包成 $f_a \circ f_b$**（这正是 $T \ge 3$ 的用武之地），两步打包后压缩率立刻严格 $< 1$！
2. **联系连分数与迭代函数系统（IFS）**：$f_{\sigma(1)} \circ \dots \circ f_{\sigma(T)}(x)$ 正对应无穷连分数 $[0; a_1, a_2, \dots]$（$a_i \in \{2, 3\}$），指数收缩直接证明了连分数截断以指数速度收敛到无理数极限！
:::

---

## 1.6 超越线性：当 $g'(r)=0$ 时的二次收敛（直击 H1 Q4）

回到 1.4 节留下的悬念：普通不动点迭代误差按 $e_{k+1} \approx |g'(r)| e_k$ 线性缩水。**如果我们能巧手设计一个映射 $g$，让它在不动点 $r$ 处恰好切线水平——即 $g'(r) = 0$——会发生什么奇迹？**

把 $g(x)$ 在不动点 $r$ 处做二阶 Taylor 展开：
$$g(x) = \underbrace{g(r)}_{=r} + \underbrace{g'(r)}_{=0}(x-r) + \frac{1}{2}g''(\xi)(x-r)^2 \implies x_{k+1} - r = \frac{1}{2}g''(\xi_k)(x_k - r)^2$$
**一阶误差项彻底蒸发，误差直接被平方了！** 原本 $10^{-2}$ 一步变 $10^{-4}$，再一步变 $10^{-8}$，再一步直接击穿双精度 $10^{-16}$！

不过，证明这件事时有一个**期末最爱扣分的逻辑漏洞**：很多人上来就写 $|e_{k+1}| \le M e_k^2$，然后直接对 $k \to \infty$ 取极限——**可是你根本还没证明 $x_k$ 会一直留在邻域里并且真的收敛到 $r$！** 下面的 **H1 Q4** 满分证明把这两步无缝锁死。

::: hw [Homework #1 · 问题 #4] $g'(r)=0$ 时的不动点局部二次收敛证明 {#hw1-q4}
**原题**：假设函数 $g$ 为二次可导函数，且 $r$ 为 $g(r)=r$ 的一个不动点，满足 $g'(r)=0$、$|g''(r)| < 2$，并且 $g''$ 在 $r$ 的一个邻域里连续。试证明由 $g$ 定义的不动点迭代方程 $x_{k+1} = g(x_k)$ 在 $r$ 的一个邻域上二次收敛。

---

#### 直观破题
- **为什么题目偏偏要给一个看似奇怪的条件 $|g''(r)| < 2$？**
  看看二阶泰勒展开的系数：$\frac{1}{2}|g''(r)|$！条件 $|g''(r)| < 2$ 恰好保证了渐近误差常数 $L := \frac{|g''(r)|}{2} < 1$！于是我们在 $r$ 附近挑一个半径 $\delta \le 1$ 的小邻域，就能同时满足两件事：
  1. 邻域内处处 $\frac{1}{2}|g''(x)| \le M < 1$；
  2. 一旦 $|x_k - r| \le \delta \le 1$，立刻有 $|x_{k+1} - r| \le M|x_k - r|^2 \le (M\delta)|x_k - r| \le M|x_k - r| < |x_k - r|$！
  这短短一行**同时证明了三件事**：① 迭代点永不逃出邻域；② 序列必然收敛到 $r$（$e_k \to 0$）；③ 每一步严格满足二次收敛不等式 $e_{k+1} \le M e_k^2$！

---

#### 满分严谨解答

记第 $k$ 步误差为 $e_k := |x_k - r|$。

**第一步（选取连续控制邻域）**：
因为 $|g''(r)| < 2$，令
$$M := \frac{|g''(r)| + 2}{4},$$
则严格满足 $\frac{|g''(r)|}{2} < M < 1$，且 $2M > |g''(r)|$。
由题设 $g''$ 在 $r$ 的某个邻域内连续，根据连续性的局部保号/有界性，存在 $\delta_0 > 0$，使得对任意 $x \in [r - \delta_0, r + \delta_0]$ 均有
$$|g''(x)| \le 2M < 2.$$
取邻域半径
$$\delta := \min\{\delta_0, \; 1\} > 0, \qquad I_\delta := [r - \delta, \; r + \delta].$$

**第二步（Taylor 展开建立单步误差关系）**：
对任意 $x \in I_\delta$，因 $g$ 在 $I_\delta$ 上二阶连续可导，由带 Lagrange 余项的二阶 Taylor 公式，存在介于 $x$ 与 $r$ 之间的点 $\xi \in I_\delta$，使得：
$$g(x) = g(r) + g'(r)(x - r) + \frac{1}{2}g''(\xi)(x - r)^2.$$
代入 $g(r) = r$ 与 $g'(r) = 0$，整理得：
$$g(x) - r = \frac{1}{2}g''(\xi)(x - r)^2.$$
两边取绝对值，并结合第一步的界 $|g''(\xi)| \le 2M$：
$$|g(x) - r| = \frac{1}{2}|g''(\xi)|\,|x - r|^2 \le M |x - r|^2.$$

**第三步（先证邻域不变性与收敛性 $x_k \to r$）**：
任取初值 $x_0 \in I_\delta$（即 $e_0 = |x_0 - r| \le \delta \le 1$）。对 $k$ 做数学归纳：假设 $x_k \in I_\delta$，则 $e_k \le \delta \le 1$，由第二步有
$$e_{k+1} = |g(x_k) - r| \le M e_k^2 \le (M \delta)\, e_k \le M e_k < e_k \le \delta.$$
因此 $x_{k+1} \in I_\delta$ 永远成立！进一步由递推 $e_{k+1} \le M e_k$ 得
$$0 \le e_k \le M^k e_0.$$
因为 $0 < M < 1$，当 $k \to \infty$ 时 $M^k \to 0$，由夹逼定理得 $\lim_{k\to\infty} e_k = 0$，即 **$x_k \to r$**。

**第四步（严格证得二次收敛）**：
由第二步，对所有 $k \ge 0$ 均满足二次收敛不等式：
$$e_{k+1} \le M e_k^2 \qquad (\text{其中常数 } M < 1).$$
更精确地，若序列在有限步内未提前精确命中 $r$（即 $e_k > 0$），则由 $\xi_k$ 夹在 $x_k$ 与 $r$ 之间且 $x_k \to r$，有 $\xi_k \to r$；结合 $g''$ 在 $r$ 处连续，可得精确渐近极限：
$$\lim_{k \to \infty} \frac{e_{k+1}}{e_k^2} = \lim_{k \to \infty} \frac{|g''(\xi_k)|}{2} = \frac{|g''(r)|}{2} < 1.$$
综上，不动点迭代 $x_{k+1} = g(x_k)$ 在邻域 $I_\delta = [r-\delta, r+\delta]$ 上**二次收敛**到 $r$。 $\blacksquare$
:::

::: variant [期末高频变式] 问题 #4 如果改一改怎么考？
1. **去掉条件 $|g''(r)| < 2$（只要求 $g'(r)=0$ 且 $g''$ 连续），结论还成立吗？**
   **依然成立！** 只需把邻域半径取得更小一些：取 $M = \frac{|g''(r)|}{2} + 1$，然后取 $\delta = \min\!\left(\delta_0, \frac{1}{2M}\right)$，就有 $e_{k+1} \le M e_k^2 \le (M\delta)e_k \le \frac{1}{2}e_k$！可见 $|g''(r)| < 2$ 只是为了让 $\delta \le 1$ 且渐近误差常数 $C = |g''(r)|/2 < 1$（保证每步误差严格小于上一步误差的平方 $e_{k+1} < e_k^2$）。
2. **如果 $g'(r) = g''(r) = 0$ 且 $g'''$ 连续呢？**
   做三阶 Taylor 展开，立刻得到**三次收敛**：$e_{k+1} = \frac{|g'''(\xi_k)|}{6} e_k^3$（例如 Halley 求根法正是通过让 $g'(r)=g''(r)=0$ 实现三阶收敛！）。
:::

::: tldr
不动点迭代把算法变成动力系统：$|g'(r)|<1$ 线性收敛，$|g'(r)|>1$ 排斥发散，而一旦设法让 $g'(r)=0$，一阶误差清零，收敛立刻跃迁为二次收敛。
:::

---

<div class="part-label">PART 4 · 牛顿法：局部线性化、二次收敛与硬件除法</div>

## 1.7 牛顿法的几何本质与二次收敛 <Src p="L1 P35–38" />

刚才我们发现：只要构造出在根处满足 $g'(r)=0$ 的不动点映射，就能享有“正确位数每步翻倍”的二次收敛。可怎么凭空造出这样的 $g(x)$ 呢？

**牛顿法**<span class="en">Newton's Method</span> 给出了人类科学史上最优雅的答案——**不要硬解弯曲的非线性方程 $f(x)=0$，而是在当前位置 $x_k$ 用一条切线代替曲线，精确解掉这个局部线性模型！** <Src p="L1 P35" />

$$f(x) \approx f(x_k) + f'(x_k)(x - x_k) = 0 \implies x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}.$$

<Fig src="/img/m1/l01-p35-newton-tangent.jpg" cap="牛顿法几何图解：用切线与横轴的交点作为下一步猜测；同一个 1/f′ 既控制根的敏感度，也控制牛顿步长" p="L1 P35" size="md" />

（牛顿法切线迭代的动态过程可在下方 **1.8 节交互实验室** 中亲手拖动初值、逐拍对比二分法/割线法/牛顿法，观察误差如何每步平方坍缩以及在重根处的退化行为。）

为什么牛顿法会自动获得 $g'(r)=0$？用两种视角一眼打通 <Src p="L1 P36–38" />：

::: def 牛顿法二次收敛定理与两种等价证明 @L1 P36–38
**定理**：设 $f \in C^2$，$r$ 是 $f$ 的简单根（$f(r)=0$ 且 $f'(r)\ne 0$）。则当初始猜测 $x_0$ 足够接近 $r$ 时，牛顿法迭代 $x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$ 定义良好且二次收敛到 $r$，满足精确渐近公式：
$$\lim_{k \to \infty} \frac{e_{k+1}}{e_k^2} = \left|\frac{f''(r)}{2 f'(r)}\right|, \qquad \text{其中 } e_k = |x_k - r|.$$

- **视角一（不动点导数法，`L1 P37`）**：把牛顿法看成不动点映射 $g(x) = x - \frac{f(x)}{f'(x)}$，按商的求导法则得
  $$g'(x) = 1 - \frac{[f'(x)]^2 - f(x)f''(x)}{[f'(x)]^2} = \frac{f(x)f''(x)}{[f'(x)]^2}.$$
  代入 $f(r)=0, f'(r)\ne 0$，立得 **$g'(r) = 0$**！（一阶误差自动消零；结合 H1 Q4 即知局部二次收敛！）
- **视角二（一次泰勒展开直接出系数，`L1 P38`）**：在 $x_k$ 处把 $f(r)$ 展开到二阶：
  $$0 = f(r) = f(x_k) + f'(x_k)(r - x_k) + \frac{1}{2}f''(\xi_k)(r - x_k)^2.$$
  另一方面牛顿步精确满足 $0 = f(x_k) + f'(x_k)(x_{k+1} - x_k)$。两式相减，除以 $f'(x_k)$ 即得：
  $$x_{k+1} - r = \frac{f''(\xi_k)}{2 f'(x_k)}(x_k - r)^2 \implies e_{k+1} = \frac{|f''(\xi_k)|}{2|f'(x_k)|}\, e_k^2.$$
  （一句话记住本质：**牛顿步把泰勒展开的常数项和一阶项精准抵消，误差只能从二阶余项起步！**）
- **复杂度翻译**<Src p="L1-AI P37" />：一旦进入局部收敛域，每步误差大致平方 $e_{k+t} \lesssim e_k^{2^t}$，达到精度 $\varepsilon$ 局部仅需 **$O\!\left(\log\log \frac{1}{\varepsilon}\right)$** 次迭代！（比如从 $10^{-1}$ 到 $10^{-16}$ 只需区区 $4\sim 5$ 步！）
:::

::: qa 牛顿法的 $O(\log\log(1/\varepsilon))$ 复杂度违反了 1.3 节二分法的 $\Omega(\log(1/\varepsilon))$ 下界吗？ @L1-AI P37
完全不违反！原因有二：① **预言机信息更强**：二分法下界只允许每次拿 1 比特符号信息，而牛顿法每步都查询了精确的函数值 $f(x_k)$ 与导数值 $f'(x_k)$，并依赖 $C^2$ 光滑性；② **保证范围不同**：二分法是全局无条件保证，而牛顿法的 $O(\log\log(1/\varepsilon))$ 是“已经落在简单根足够小的局部收敛域内”之后的局部速度！
:::

### 1.7.1 硬件里的牛顿法：没有除法器的芯片怎么算 $1/a$？（直击 H2 Q1）

在现代 CPU 和 GPU 芯片里，乘法和加减法只需极少时钟周期，而硬件除法电路又慢又占面积。于是 IEEE-754 浮点除法器普遍采用一个天才招数：想算 $b / a$，先用牛顿法算出倒数 $1/a$，再乘以 $b$！

可等等——牛顿法公式 $x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$ 里自己不就带着除法吗？**奇妙就在选什么 $f(x)$！** 如果选 $f(x) = ax - 1$，导数是 $a$，除以 $f'(x)$ 又回到了算 $1/a$（循环论证）；但如果反过来选
$$f(x) = \frac{1}{x} - a,$$
那么 $f'(x) = -\frac{1}{x^2}$，一除以 $-\frac{1}{x^2}$ 反而变成了**乘以 $x^2$**——除法像变魔术一样凭空消失了！

先在下面的交互实验室里拖一拖除数 $a$ 和初值 $x_0$，亲自试一试“8-bit 硬件查表初值只需 3 步打穿双精度 53 位”，以及把 $x_0$ 拖出 $(0, 2/a)$ 之外时它如何瞬间炸飞！

<M1HardwareDivLab />

::: hw [Homework #2 · 问题 #1] IEEE-754 硬件除法：Newton-Raphson 求 $1/a$ {#hw2-q1}
**原题**：在这个问题中，我们会研究 Newton-Raphson 除法。因为快速收敛，它通常会被用于硬件实现，用来做 IEEE-754 浮点算术运算。
1. 给定 $a \in \mathbb{R}$，请说明 $\frac{1}{a}$ 要如何用牛顿法迭代计算。请写出你的迭代公式，并使用最多两次乘法，一次加法或减法，不允许使用除法。
2. 令 $x_k$ 是在第 $k$ 次牛顿法的迭代中，对 $\frac{1}{a}$ 的估计。如果我们定义 $\varepsilon_k := a x_k - 1$，请证明 $\varepsilon_{k+1} = -\varepsilon_k^2$。
3. 大致要进行多少轮的牛顿法的迭代，才能将计算 $\frac{1}{a}$ 的结果精确到 $1/2^d$？假设 $|\varepsilon_0| < 1$，请用一个 $\varepsilon_0$ 和 $d$ 的式子作为你的答案。
4. 这个计算 $\frac{1}{a}$ 的方法是否总是收敛，而与迭代的初始猜测值无关？

---

#### 直观破题
- **第 (1) 问**：核心是构造 $f(x) = \frac{1}{x} - a$（要求 $a \ne 0$），让 $f'(x)=-1/x^2$ 把除法翻成乘法，化简得 $x_{k+1} = x_k(2 - a x_k)$：先算一次乘法 $t = a x_k$，再一次减法 $2 - t$，再一次乘法 $x_k(2 - t)$，恰好 **2 乘 1 减、0 除法**！
- **第 (2) 问**：$\varepsilon_k = ax_k - 1$ 其实就是相对误差（因为 $ax_k - 1 = \frac{x_k - 1/a}{1/a}$）！代入 $x_{k+1}=x_k(2-ax_k)$ 把 $ax_k$ 替换成 $1+\varepsilon_k$，一行代数展开直接得出精确恒等式 $\varepsilon_{k+1} = -\varepsilon_k^2$——不需要任何泰勒余项近似！
- **第 (3) 问**：由 $\varepsilon_{k+1} = -\varepsilon_k^2$ 递推得 $|\varepsilon_k| = |\varepsilon_0|^{2^k}$。令 $|\varepsilon_k| \le 2^{-d}$ 取两次对数即可解出 $k \ge \log_2\!\left(\frac{d}{\log_2(1/|\varepsilon_0|)}\right)$（典型的 $\log\log$ 双对数复杂度！如果按绝对误差 $|x_k - 1/a| = |\varepsilon_k|/|a| \le 2^{-d}$ 理解，把 $d$ 换成 $d - \log_2|a|$ 即可，答卷里顺带注明最严谨！）。
- **第 (4) 问**：**不是！** 由 $|\varepsilon_k| = |\varepsilon_0|^{2^k}$ 一眼看出收敛的充要条件是 $|\varepsilon_0| < 1 \iff |ax_0 - 1| < 1$！当 $a>0$ 时要求 $0 < x_0 < 2/a$（当 $a<0$ 时要求 $2/a < x_0 < 0$），越界就会发散到 $-\infty$（对 $a>0$）或 $+\infty$（对 $a<0$）。

---

#### 满分严谨解答

假设 $a \ne 0$（$a=0$ 时 $1/a$ 无定义）。

**第 1 问解答（无除法牛顿迭代公式）：**
构造求根函数
$$f(x) := \frac{1}{x} - a,$$
其唯一零点即为 $x^* = \frac{1}{a}$。求导得 $f'(x) = -\frac{1}{x^2}$。代入牛顿迭代公式 $x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$：
$$x_{k+1} = x_k - \frac{\frac{1}{x_k} - a}{-\frac{1}{x_k^2}} = x_k + x_k^2\!\left(\frac{1}{x_k} - a\right) = 2x_k - a x_k^2 = x_k(2 - a x_k).$$
**运算量核验**：每步按 $x_{k+1} = x_k \cdot (2 - a \cdot x_k)$ 执行，先算 $a \cdot x_k$（第 1 次乘法），再算 $2 - (a x_k)$（1 次减法），最后算 $x_k \cdot (2 - a x_k)$（第 2 次乘法），**全程共 2 次乘法、1 次减法、0 次除法**，严格满足题目要求。

---

**第 2 问证明（$\varepsilon_{k+1} = -\varepsilon_k^2$）：**
由定义 $\varepsilon_k = a x_k - 1$，有 $a x_k = 1 + \varepsilon_k$ 且 $2 - a x_k = 1 - \varepsilon_k$。将第 1 问迭代公式两边同乘 $a$ 并减 $1$：
$$\varepsilon_{k+1} = a x_{k+1} - 1 = a x_k (2 - a x_k) - 1 = (1 + \varepsilon_k)(1 - \varepsilon_k) - 1 = (1 - \varepsilon_k^2) - 1 = -\varepsilon_k^2. \quad \blacksquare$$

---

**第 3 问解答（达到 $1/2^d$ 精度所需迭代轮数）：**
由第 2 问 $\varepsilon_{k+1} = -\varepsilon_k^2$ 取绝对值得 $|\varepsilon_{k+1}| = |\varepsilon_k|^2$。对 $k$ 归纳立得：
$$|\varepsilon_k| = |\varepsilon_0|^{2^k}.$$
（若 $\varepsilon_0 = 0$，则 $x_0 = 1/a$ 已精确，需 $0$ 轮；下面设 $0 < |\varepsilon_0| < 1$。）

- **相对精度标准（IEEE-754 尾数 $d$ 比特精度标准）**：注意 $\varepsilon_k = a x_k - 1 = \frac{x_k - 1/a}{1/a}$ 正是相对误差（当把 IEEE-754 浮点数规范化到 $a \in [1, 2)$ 或 $[0.5, 1)$ 时，相对误差与绝对误差同量级）。要求 $|\varepsilon_k| \le \frac{1}{2^d} = 2^{-d}$：
  $$|\varepsilon_0|^{2^k} \le 2^{-d}.$$
  两边取以 $2$ 为底的对数（因 $|\varepsilon_0| \in (0,1)$，故 $\log_2(1/|\varepsilon_0|) > 0$）：
  $$2^k \log_2 |\varepsilon_0| \le -d \iff 2^k \ge \frac{d}{\log_2(1/|\varepsilon_0|)}.$$
  再取以 $2$ 为底的对数，得所需迭代轮数为：
  $$k \ge \left\lceil \log_2\!\left(\frac{d}{\log_2(1/|\varepsilon_0|)}\right) \right\rceil = \left\lceil \log_2\!\left(\frac{-d}{\log_2 |\varepsilon_0|}\right) \right\rceil.$$
- **绝对精度补充注记**：若严格按绝对误差 $|x_k - 1/a| = \frac{|\varepsilon_k|}{|a|} \le 2^{-d}$ 要求，则等价于 $|\varepsilon_k| \le |a|\cdot 2^{-d} = 2^{-(d - \log_2|a|)}$，只需将上式中的 $d$ 替换为 $d - \log_2|a|$（当 $d > \log_2|a|$ 时）：
  $$k \ge \left\lceil \log_2\!\left(\frac{d - \log_2 |a|}{\log_2(1/|\varepsilon_0|)}\right) \right\rceil.$$
（在 IEEE-754 硬件实现中，通过移位把尾数规范化到 $a \in [0.5, 1)$ 并用小查找表把 $|\varepsilon_0|$ 压到 $\le 2^{-8}$，算满 53 位双精度只需 $\lceil \log_2(53/8) \rceil = 3$ 轮！）

---

**第 4 问解答（是否与初值无关总收敛？）：**
**不是！该方法并不总是收敛，收敛性严格依赖初始猜测值 $x_0$。**

由第 2 问已得精确闭式关系 $|\varepsilon_k| = |\varepsilon_0|^{2^k}$（且对所有 $k \ge 1$ 有 $\varepsilon_k = -|\varepsilon_0|^{2^k} \le 0$）：
1. **收敛充要条件**：$x_k \to \frac{1}{a} \iff \varepsilon_k \to 0 \iff |\varepsilon_0| < 1 \iff |a x_0 - 1| < 1 \iff 0 < a x_0 < 2$。
   - 若 $a > 0$，收敛域为开区间 **$0 < x_0 < \frac{2}{a}$**；
   - 若 $a < 0$，收敛域为开区间 **$\frac{2}{a} < x_0 < 0$**。
2. **反例（不收敛情形）**：
   - **边界点停滞**：若取 $x_0 = 0$ 或 $x_0 = \frac{2}{a}$，则 $|\varepsilon_0| = 1$，从而对所有 $k \ge 1$ 均有 $\varepsilon_k = -1$，即 $x_k \equiv 0$（卡死在 $0$ 处，永不收敛到 $1/a$）。
   - **越界发散**：若取 $x_0$ 满足 $a x_0 < 0$ 或 $a x_0 > 2$（例如 $a = 1, x_0 = 3$），则 $|\varepsilon_0| = 2 > 1$，于是 $\varepsilon_k = -2^{2^k} \to -\infty$，迭代序列以双指数速度发散到 $-\infty$（当 $a>0$）或 $+\infty$（当 $a<0$）！ $\blacksquare$
:::

::: variant [期末高频变式] 问题 #1 如果改一改怎么考？
1. **硬件求倒数平方根 $1/\sqrt{a}$（Fast Inverse Square Root）**：取 $f(x) = \frac{1}{x^2} - a$，牛顿步化简为无除法公式
   $$x_{k+1} = \frac{1}{2}x_k(3 - a x_k^2)$$
   ——这正是经典游戏《雷神之锤 III》传奇代码 `0x5f3759df` 后面紧跟的那一行牛顿精化！
2. **推广到矩阵求逆（Schulz 迭代，直通 M5 / H4 Q10！）**：把标量 $a, x_k$ 换成矩阵 $A, X_k$，迭代公式原封不动变成 $X_{k+1} = X_k(2I - A X_k)$，残差矩阵 $E_k := I - AX_k$ 同样满足精确二次递推 $E_{k+1} = E_k^2$，收敛充要条件变为谱半径 $\rho(I - AX_0) < 1$！
:::

---

## 1.8 牛顿法的失效边界、割线法与现代混合求根器 <Src p="L1 P39–41" />

牛顿法快如闪电，但它绝不是闭着眼睛随便用的银弹。结合 `L1-AI P39–40` 与下方的**求根三剑客实验室**，一定要牢记牛顿法的三大失效/退化场景：

1. **陷入周期环或发散**<Src p="L1-AI P39" />：对 $f(x)=x^3-2x+2$，若初值恰好落在 $x_0=0$，则 $x_1 = 0 - \frac{2}{-2} = 1$，而 $x_2 = 1 - \frac{1}{1} = 0$，永远在 $0 \leftrightarrow 1$ 间左右横跳，离真根 $r \approx -1.769$ 十万八千里！
2. **重根导致二次收敛退化为线性收敛**<Src p="L1-AI P40" />：若 $r$ 是 $m$ 重根，例如 $f(x) = (x-r)^m$（$m > 1$），代入牛顿步得
   $$x_{k+1} = x_k - \frac{(x_k - r)^m}{m(x_k - r)^{m-1}} = r + \left(1 - \frac{1}{m}\right)(x_k - r) \implies e_{k+1} = \left(1 - \frac{1}{m}\right) e_k.$$
   此时 $g'(r) = 1 - \frac{1}{m} \ne 0$，二次收敛彻底退化为线性收敛！（注：若事先知道重数 $m$，改成**修正牛顿法** $x_{k+1} = x_k - m\frac{f(x_k)}{f'(x_k)}$，或者对 $u(x) = f(x)/f'(x)$ 做普通牛顿法，就能重新把重根变单根、恢复二次收敛！）
3. **导数难算或不可用怎么办？——割线法**<span class="en">Secant Method</span> <Src p="L1 P40" />：
   用最近两点的差商近似切线斜率 $f'(x_k) \approx \frac{f(x_k)-f(x_{k-1})}{x_k-x_{k-1}}$，得到无需导数的**割线法**：
   $$x_{k+1} = x_k - f(x_k)\frac{x_k - x_{k-1}}{f(x_k) - f(x_{k-1})}.$$
   每步只新算一次函数值 $f(x_k)$，收敛阶为黄金分割比 $p = \frac{1+\sqrt{5}}{2} \approx 1.618$（满足 $p^2 = p + 1$）。高维方程组与优化中的对应思想正是 **Broyden 方法** 与 **BFGS 拟牛顿法** <Src p="L1 P40" />。

亲自在下面的实验室里把 4 个预设（巴比伦开方、三重根退化、2-周期陷阱、超越方程）逐个切换一遍，对比右侧对数误差曲线的斜率！

<M1RootMethodsLab />

::: prin [工程智慧] 现实中的求根器：Dekker / Brent 方法的“安全带 + 涡轮增压” @L1 P41
科学计算库（如 SciPy 的 `brentq`、MATLAB 的 `fzero`）从不裸奔牛顿法，也不愿傻傻只用二分法，而是采用 **Dekker / Brent 混合策略**：
- 始终维护一个**异号安全区间 $[a_k, b_k]$**（像系好安全带，绝对保证根不会丢）；
- 每步优先尝试**快速局部步**（割线法或逆二次插值，像踩下涡轮增压）；
- 一旦发现快速步跳出了安全区间，或者区间收缩得不够快，**立刻果断退回一步二分法**！
这样既保留了二分法的全局绝对稳健，又在接近根时无缝切入超线性/二次极速收敛。
:::

::: exam [全学期视野] 从一维切线到高维优化与不动点定理 @L1 P42, L1-AI P42
1. **牛顿法的统一模板**：一维求根 $f'(x_k)\Delta_k = -f(x_k)$ $\longrightarrow$ 多维非线性方程组 $J_F(x_k)\Delta_k = -F(x_k)$（导数升格为 Jacobian 矩阵） $\longrightarrow$ 无约束优化 $\nabla^2 L(x_k)\Delta_k = -\nabla L(x_k)$（升格为 Hessian 矩阵）！高维牛顿法每步的核心开销，正是解这个线性方程组——直接引出后续 M3 的线性系统求解！
2. **不动点远不止求根**：**Brouwer 不动点定理**指出，紧致凸集 $K \subset \mathbb{R}^d$ 到自身的任意连续映射必有不动点；它的组合对应物是 **Sperner 引理**（可用于公平分租问题），推广到集值映射（Kakutani 定理）则直接奠定了博弈论中**纳什均衡**<span class="en">Nash Equilibrium</span> 存在性的基石 <Src p="L1 P42" />。
:::

---

## ★ 本章考前速记

:::: recap
::: card 1. 误差、条件数与根的敏感度
- 理想浮点模型：$\mathrm{fl}(a \circ b) = (a \circ b)(1+\delta), |\delta| \le u$；缩放/平移（Softmax）防溢出
- 相对条件数：$\mathrm{cond}_f(x) = \left|\frac{xf'(x)}{f(x)}\right|$；前向误差 $\lesssim \mathrm{cond}_f(x) \times$ 后向误差
- 根扰动导数（**H1 Q2**）：$\left.\frac{\mathrm{d}x}{\mathrm{d}\varepsilon}\right|_{\varepsilon=0} = -\frac{p(x^*)}{f'(x^*)}$，简单根越平越敏感，重根误差放大为 $\varepsilon^{1/m}$
- Wilkinson 多项式扰动 $a_{19}$：$x^*=1$ 为 $+\frac{1}{19!}$，$x^*=20$ 为 $-\frac{20^{19}}{19!}$，相差 $20^{19}$ 倍
:::
::: card 2. 二分法与多项式实根隔离
- 二分法不变量 $f(a_k)f(b_k)\le 0$，误差 $|x_n-r|\le\frac{b-a}{2^{n+1}}$，步数 $O(\log\frac{b-a}{\varepsilon})$
- 单比特符号预言机决策树下界 $\Omega(\log\frac{b-a}{\varepsilon})$：二分法在此模型下信息论最优
- 多项式实根隔离（**H2 Q2**）：Rolle 定理 $\implies p'$ 无根区间内 $p$ 至多 1 根且严格单调；从 $p^{(k-1)}$ 自底向上逐阶恢复，**务必检查隔板端点捕获偶重根**
:::
::: card 3. 不动点迭代与压缩映射
- 局部收敛判据：$|g'(r)| < 1$ 线性收敛（速率 $|g'(r)|$）；$|g'(r)| > 1$ 不稳定发散
- 莫比乌斯变换（**H1 Q1**）：扩充复平面有 $1$、$2$ 或无穷个不动点；$w_n=\frac{z_n-1}{z_n+1}$ 把 $\frac{5z+1}{z+5}$ 拉直为 $w_{n+1}=\frac{2}{3}w_n$
- 混合压缩（**H1 Q3**）：先证自映射不变性，再证单步一致压缩率 $\frac{1}{4} \implies e^{-(\ln 4)T}$
- 二次收敛证明（**H1 Q4**）：$g'(r)=0, |g''(r)|<2 \implies$ 先取 $\delta\le 1$ 证留在邻域且 $x_k\to r$，再得 $\lim \frac{e_{k+1}}{e_k^2}=\frac{|g''(r)|}{2}$
:::
::: card 4. 牛顿法、割线法与硬件除法
- 牛顿步 $x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}$：令 $g'(r)=0$，二阶泰勒展开得 $\lim\frac{e_{k+1}}{e_k^2}=\left|\frac{f''(r)}{2f'(r)}\right|$，局部 $O(\log\log\frac{1}{\varepsilon})$ 步
- 硬件除法（**H2 Q1**）：$f(x)=\frac{1}{x}-a \implies x_{k+1}=x_k(2-ax_k)$（2 乘 1 减 0 除），$\varepsilon_{k+1}=-\varepsilon_k^2$，收敛域 $0 < ax_0 < 2$
- 失效与替代：重根退化为 $1-\frac{1}{m}$ 线性收敛；可能陷入 2-周期；割线法收敛阶 $\frac{1+\sqrt{5}}{2}\approx 1.618$；Dekker/Brent 结合区间安全带与局部加速
:::
::::

### 参考来源
- 刘景铖，《计算方法 (Fall 2026)》讲义：`计算方法1-2026Fall.pdf`（P1–P43）、`计算方法1-2026Fall-AI.pdf`（P1–P47）。
- 课程作业：`Assignments_1_official.pdf`（Homework #1 全部 4 题）、`Assignments_2.pdf`（Homework #2 问题 #1、#2）。
- Timothy Sauer, *Numerical Analysis* (2nd Edition), Chapters 0–1.
