# 计算方法可视化讲义（南京大学 · Fall 2026）

围绕《计算方法》7 次作业与练习（A1–A7 共 33 项）及对应课件 构建的直观可视化在线交互讲义。

## 启动预览

```bash
cd site
npm run dev
```

浏览器打开终端输出的地址（固定为 `http://127.0.0.1:5175`）即可浏览。

## 生产构建

```bash
cd site
npm run build
npm run preview
```

## 全站已上线内容（M1–M7 全线贯通，按知识点特性按需配置组件）
- **M1 求根与迭代收敛**（`modules/m1-root-finding.md`）：覆盖 L1 / L1-AI 与 A1 Q1–Q4、A2 Q1–Q2（6 题），配 1 支 Wilkinson 根群炸裂 Manim 动画、3 个 Vue 交互实验室、10 张精剪原图与延伸视频。
- **M2 插值、编码与最优逼近**（`modules/m2-interpolation-approx.md`）：覆盖 L2–L3 与 A2 Q3/Bonus、A3 Q4、A4 Q1/Q2/Q8（6 题），配 1 支 Manim 动画、4 个 Vue 交互实验室、15 张精剪原图与延伸视频。
- **M3 线性系统、投影与正交分解**（`modules/m3-linear-systems.md`）：覆盖 L4–L6 与 A2 Q4、A3 Q1–Q3、A4 Q5–Q6、A5 Q3（7 题），配 2 支 Manim 动画（正交投影 + Householder 镜面反射）、3 个 Vue 交互实验室、16 张精剪原图与延伸视频。
- **M4 特征值、SVD 与矩阵分解**（`modules/m4-eigen-svd.md`）：覆盖 L7–L9(Fall) 与 A4 Q3/Q4/Q9、A5 Q1/Q4（5 题），配 1 支 Manim 动画、4 个 Vue 交互实验室、10 张精剪原图与延伸视频。
- **M5 自动微分与共轭梯度**（`modules/m5-opt-ad-cg.md`）：覆盖 L10(Fall) + L9(2026) 与 A4 Q7/Q10、A5 Q2（3 题），配 1 支 Manim 动画、4 个 Vue 交互实验室、13 张精剪原图与延伸视频。
- **M6 随机游走与谱图论**（`modules/m6-spectral-graph.md`）：覆盖 L10–L11 与 A6 Q1–Q4（4 题），配 2 支 Manim 动画、4 个 Vue 交互实验室、14 张精剪原图与延伸视频。
- **M7 等效电阻与线性规划**（`modules/m7-resistance-lp.md`）：选读 L12、L13，覆盖 A7 Q1–Q2 两道不计分练习，配两个 Vue 交互实验和四张课件图。
- **历次作业母题反查总表**（`homework/index.md`）：A1–A7 全 33 项作业精准直达 `#hwX-qY` 锚点索引。
