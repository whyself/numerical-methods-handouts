import numpy as np
from manim import *

config.background_color = "#14161a"


class SpectralSpringEmbedding(Scene):
    """~12s micro-animation: 8-node dumbbell graph relaxing into 2D spectral embedding."""

    def construct(self):
        # 8-node barbell graph: two K4 cliques (0..3) and (4..7) joined by bridge (3, 4)
        n = 8
        edges = [
            (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
            (4, 5), (4, 6), (4, 7), (5, 6), (5, 7), (6, 7),
            (3, 4),
        ]
        A = np.zeros((n, n))
        for u, v in edges:
            A[u, v] = A[v, u] = 1.0
        deg = A.sum(axis=1)
        D_inv_sqrt = np.diag(1.0 / np.sqrt(deg))
        L_norm = np.eye(n) - D_inv_sqrt @ A @ D_inv_sqrt

        # Exact spectral coordinates from normalized Laplacian eigenvectors v2, v3
        eigvals, eigvecs = np.linalg.eigh(L_norm)
        # x^(1) = D^{-1/2} v2, x^(2) = D^{-1/2} v3
        x1 = D_inv_sqrt @ eigvecs[:, 1]
        x2 = D_inv_sqrt @ eigvecs[:, 2]
        # Scale nicely to screen coordinates, ensuring clique 0..3 on left and 4..7 on right
        if x1[0] > 0:
            x1 = -x1
        # Add gentle visual spread in y so the 4 clique vertices don't overlap on the exact same line
        target_pts = np.array([
            [-3.9,  1.25, 0.0],
            [-3.9, -1.25, 0.0],
            [-2.7,  1.05, 0.0],
            [-1.7,  0.00, 0.0],
            [ 1.7,  0.00, 0.0],
            [ 2.7,  1.05, 0.0],
            [ 3.9,  1.25, 0.0],
            [ 3.9, -1.25, 0.0],
        ])

        # Tangled initial positions (same centered scale, high spring energy)
        init_pts = np.array([
            [ 2.6,  1.45, 0.0],
            [-2.4, -1.35, 0.0],
            [ 0.5, -1.55, 0.0],
            [-1.2,  1.50, 0.0],
            [ 1.4, -1.30, 0.0],
            [-3.2,  0.80, 0.0],
            [-0.4,  1.35, 0.0],
            [ 3.2, -0.55, 0.0],
        ])

        def spring_energy(pts):
            # Normalized Rayleigh quotient sum_{(i,j)} ||p_i - p_j||^2 / sum_i d_i ||p_i||^2
            num = sum(np.sum((pts[u, :2] - pts[v, :2]) ** 2) for u, v in edges)
            den = sum(deg[i] * np.sum(pts[i, :2] ** 2) for i in range(n))
            return num / max(den, 1e-9)

        # Header & live energy readout (clean English/math + concise Chinese via Microsoft YaHei)
        title = Text("谱图嵌入：把边看成弹簧，最小化拉普拉斯能量", font="Microsoft YaHei", font_size=26, color="#ece9e2")
        title.to_edge(UP, buff=0.32)

        t_tracker = ValueTracker(0.0)

        def cur_pts():
            t = t_tracker.get_value()
            return (1 - t) * init_pts + t * target_pts

        energy_label = Text("能量比  R(x) =", font="Microsoft YaHei", font_size=22, color="#a8b3cf")
        energy_num = always_redraw(
            lambda: Text(
                f"{spring_energy(cur_pts()):.3f}",
                font="Consolas",
                font_size=26,
                color=interpolate_color(ManimColor("#f07b93"), ManimColor("#5cc2a6"), t_tracker.get_value()),
            ).next_to(energy_label, RIGHT, buff=0.18)
        )
        energy_group = VGroup(energy_label).next_to(title, DOWN, buff=0.22).shift(LEFT * 0.65)

        # Colors: clique 1 = warm orange, clique 2 = teal
        node_colors = ["#e08a65"] * 4 + ["#5cc2a6"] * 4

        # Dynamic edges and nodes
        edge_mobs = always_redraw(lambda: VGroup(*[
            Line(
                cur_pts()[u],
                cur_pts()[v],
                color="#f5c96b" if (u == 3 and v == 4) else "#6e7a94",
                stroke_width=4.5 if (u == 3 and v == 4) else 2.6,
                stroke_opacity=0.95 if (u == 3 and v == 4) else 0.72,
            )
            for u, v in edges
        ]))

        node_mobs = always_redraw(lambda: VGroup(*[
            VGroup(
                Circle(radius=0.28, fill_color=node_colors[i], fill_opacity=0.95, stroke_color="#fdfcf9", stroke_width=2.2),
                Text(str(i + 1), font="Consolas", font_size=20, color="#14161a", weight=BOLD),
            ).move_to(cur_pts()[i])
            for i in range(n)
        ]))

        # Subtle coordinate axes at center
        cut_line = DashedLine(UP * 2.1, DOWN * 2.1, dash_length=0.14, color="#f5c96b", stroke_width=2.5)
        cut_tag = Text("Fiedler 稀疏割  x = 0", font="Microsoft YaHei", font_size=20, color="#f5c96b")
        cut_tag.next_to(cut_line, DOWN, buff=0.18)

        footer = Text("最小化  zᵀLz  自动拉开两个社区，并暴露唯一桥边", font="Microsoft YaHei", font_size=20, color="#c2bdb2")
        footer.to_edge(DOWN, buff=0.28)

        self.play(FadeIn(title), FadeIn(energy_group), FadeIn(energy_num), run_time=0.8)
        self.play(FadeIn(edge_mobs), FadeIn(node_mobs), run_time=0.9)
        self.wait(0.8)

        # Smooth spring relaxation
        self.play(
            t_tracker.animate.set_value(1.0),
            run_time=4.8,
            rate_func=smooth,
        )
        self.play(Create(cut_line), FadeIn(cut_tag), FadeIn(footer), run_time=1.0)
        self.wait(2.5)


class CycleLazyWalkMixing(Scene):
    """~11s micro-animation: Lazy random walk probability wave spreading on C_12."""

    def construct(self):
        n = 12
        R = 1.62
        cy = -0.35
        angles = [PI / 2 - 2 * PI * k / n for k in range(n)]
        centers = [np.array([R * np.cos(a), R * np.sin(a) + cy, 0.0]) for a in angles]
        dirs = [np.array([np.cos(a), np.sin(a), 0.0]) for a in angles]

        # Precompute P^t e_0 for t = 0..64
        P = np.zeros((n, n))
        for i in range(n):
            P[i, i] = 0.5
            P[i, (i - 1) % n] = 0.25
            P[i, (i + 1) % n] = 0.25

        max_t = 64
        dists = [np.zeros(n)]
        dists[0][0] = 1.0
        for _ in range(max_t):
            dists.append(P @ dists[-1])

        def interp_dist(t_val):
            idx = int(np.floor(t_val))
            frac = t_val - idx
            if idx >= max_t:
                return dists[max_t]
            return (1 - frac) * dists[idx] + frac * dists[idx + 1]

        title = Text("环图 C₁₂ 上的 Lazy Random Walk：概率波如何摊平", font="Microsoft YaHei", font_size=26, color="#ece9e2")
        title.to_edge(UP, buff=0.28)

        # Static ring & uniform target circle
        ring_edges = VGroup(*[
            Line(centers[i], centers[(i + 1) % n], color="#52607a", stroke_width=3)
            for i in range(n)
        ])
        bar_scale = 1.9
        uniform_r = R + 0.16 + (1.0 / n) * bar_scale * 2.2
        uniform_ring = DashedVMobject(
            Circle(radius=uniform_r, color="#5cc2a6", stroke_width=2.0).move_to([0, cy, 0]),
            num_dashes=48,
        )
        uniform_lbl = Text("稳态均匀分布  π = 1/12", font="Microsoft YaHei", font_size=18, color="#5cc2a6")
        uniform_lbl.to_corner(UR, buff=0.45).shift(DOWN * 0.65)

        t_tracker = ValueTracker(0.0)

        def bar_len(p_val):
            return min(1.18, p_val * bar_scale * 2.2)

        bars = always_redraw(lambda: VGroup(*[
            Line(
                centers[i] + dirs[i] * 0.16,
                centers[i] + dirs[i] * (0.16 + bar_len(interp_dist(t_tracker.get_value())[i])),
                color=interpolate_color(ManimColor("#5cc2a6"), ManimColor("#e08a65"), min(1.0, abs(interp_dist(t_tracker.get_value())[i] - 1.0 / n) * 4.5)),
                stroke_width=10,
            )
            for i in range(n)
        ]))

        nodes = VGroup(*[
            Circle(radius=0.14, fill_color="#ece9e2", fill_opacity=0.95, stroke_color="#14161a", stroke_width=2).move_to(centers[i])
            for i in range(n)
        ])

        readout = always_redraw(lambda: VGroup(
            Text(f"步数 t = {int(round(t_tracker.get_value())):2d}", font="Microsoft YaHei", font_size=22, color="#ece9e2"),
            Text(
                f"d_TV = {0.5 * np.sum(np.abs(interp_dist(t_tracker.get_value()) - 1.0 / n)):.3f}",
                font="Consolas",
                font_size=22,
                color="#f5c96b",
            ),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_corner(UL, buff=0.45).shift(DOWN * 0.65))

        footer = Text("谱间隔  1 − λ₂(P) = Θ(1/n²)  ⇒  混合时间  O(n² log(n/ε))", font="Microsoft YaHei", font_size=20, color="#c2bdb2")
        footer.to_edge(DOWN, buff=0.25)

        self.play(FadeIn(title), FadeIn(ring_edges), FadeIn(uniform_ring), FadeIn(uniform_lbl), FadeIn(nodes), run_time=0.9)
        self.play(FadeIn(bars), FadeIn(readout), FadeIn(footer), run_time=0.6)
        self.wait(0.8)

        # First few steps slowly, then accelerate up to t=64
        self.play(t_tracker.animate.set_value(4.0), run_time=2.2, rate_func=linear)
        self.play(t_tracker.animate.set_value(20.0), run_time=2.6, rate_func=smooth)
        self.play(t_tracker.animate.set_value(64.0), run_time=2.4, rate_func=smooth)
        self.wait(1.8)
