import numpy as np
from manim import *

config.background_color = "#14161a"


class WilkinsonExplosion(Scene):
    """~10s micro-animation: Perturbing x^19 coeff of Wilkinson polynomial by tiny epsilon
    causes right-hand roots to explode into complex plane while root x=1 barely moves."""

    def construct(self):
        # Compute Wilkinson polynomial coefficients (degree 20)
        # w(x) = prod_{k=1}^{20} (x - k)
        base_coeffs = np.poly(np.arange(1, 21, dtype=np.float64))  # length 21, base_coeffs[1] is x^19 coeff

        # Precompute root clouds for 160 smooth steps of eps from 0 to 2^-23
        eps_max = 2.0 ** (-23)
        n_steps = 160
        # Use ease-in logarithmic-like schedule so early gentle drift + dramatic explosion both look clear
        t_grid = np.linspace(0.0, 1.0, n_steps)
        eps_grid = eps_max * (t_grid ** 3.2)

        root_frames = []
        for eps in eps_grid:
            c = base_coeffs.copy()
            c[1] -= eps
            r = np.roots(c)
            # Sort deterministically by real then imag for clean rendering
            order = np.lexsort((r.imag, r.real))
            root_frames.append(r[order])

        title = Text("Wilkinson 多项式微扰：系数动 2⁻²³，复平面根群炸裂", font="Microsoft YaHei", font_size=25, color="#ece9e2")
        title.to_edge(UP, buff=0.28)

        # Complex plane axes: Re in [0, 22], Im in [-3.8, 3.8]
        axes = Axes(
            x_range=[0, 22, 2],
            y_range=[-3.6, 3.6, 1.2],
            x_length=10.8,
            y_length=4.7,
            axis_config={"color": "#58657a", "stroke_width": 2, "include_tip": True},
        ).shift(DOWN * 0.25)

        x_lbl = Text("Re(z)", font="Consolas", font_size=18, color="#8f9bb3").next_to(axes.x_axis.get_end(), DOWN, buff=0.14)
        y_lbl = Text("Im(z)", font="Consolas", font_size=18, color="#8f9bb3").next_to(axes.y_axis.get_end(), RIGHT, buff=0.14)

        # Highlight reference ticks at x=1 and x=15..20
        tick_1 = Text("1", font="Consolas", font_size=16, color="#5cc2a6").next_to(axes.c2p(1, 0), DOWN, buff=0.22)
        tick_10 = Text("10", font="Consolas", font_size=16, color="#8f9bb3").next_to(axes.c2p(10, 0), DOWN, buff=0.22)
        tick_15 = Text("15", font="Consolas", font_size=16, color="#e08a65").next_to(axes.c2p(15, 0), DOWN, buff=0.22)
        tick_20 = Text("20", font="Consolas", font_size=16, color="#f07b93").next_to(axes.c2p(20, 0), DOWN, buff=0.22)

        # Subtle reference rings at original integer roots 1..20
        ghost_dots = VGroup(*[
            Circle(radius=0.075, stroke_color="#485366", stroke_width=1.4, fill_opacity=0).move_to(axes.c2p(k, 0))
            for k in range(1, 21)
        ])

        idx_tracker = ValueTracker(0.0)

        def get_roots():
            idx = int(min(n_steps - 1, max(0, round(idx_tracker.get_value()))))
            return root_frames[idx], eps_grid[idx]

        dots = always_redraw(lambda: VGroup(*[
            Dot(
                point=axes.c2p(float(np.clip(z.real, 0.2, 21.8)), float(np.clip(z.imag, -3.5, 3.5))),
                radius=0.095 if abs(z.imag) > 0.05 else 0.085,
                color="#f07b93" if abs(z.imag) > 0.05 else ("#5cc2a6" if z.real < 6.5 else "#e08a65"),
            )
            for z in get_roots()[0]
        ]))

        readout = always_redraw(lambda: VGroup(
            Text(f"扰动 ε = {get_roots()[1]:.2e}", font="Microsoft YaHei", font_size=20, color="#f5c96b"),
            Text(
                f"复根数：{int(np.sum(np.abs(get_roots()[0].imag) > 1e-3))} / 20",
                font="Microsoft YaHei",
                font_size=19,
                color="#f07b93" if np.sum(np.abs(get_roots()[0].imag) > 1e-3) > 0 else "#5cc2a6",
            ),
        ).arrange(DOWN, aligned_edge=RIGHT, buff=0.1).to_corner(UR, buff=0.40).shift(DOWN * 0.62))

        call_1 = Text("x*=1 纹丝不动", font="Microsoft YaHei", font_size=18, color="#5cc2a6").move_to(axes.c2p(2.6, 1.35))
        arr_1 = Arrow(call_1.get_bottom(), axes.c2p(1, 0.16), color="#5cc2a6", buff=0.06, stroke_width=2.5, max_tip_length_to_length_ratio=0.18)

        call_bad = Text("高敏感根（10~20）剧烈弹出实轴！", font="Microsoft YaHei", font_size=18, color="#f07b93").move_to(axes.c2p(11.5, 3.45))

        footer = Text("A1 Q2 核心直觉：根敏感度 |dx*/dε| = |p(x*)/f'(x*)|，x*=15~20 处放大 10⁷ 倍以上", font="Microsoft YaHei", font_size=18, color="#c2bdb2")
        footer.to_edge(DOWN, buff=0.22)

        self.play(FadeIn(title), Create(axes), FadeIn(x_lbl, y_lbl, tick_1, tick_10, tick_15, tick_20), run_time=0.8)
        self.play(FadeIn(ghost_dots, dots, readout, footer), run_time=0.7)
        self.wait(0.7)

        self.play(idx_tracker.animate.set_value(n_steps - 1), run_time=5.4, rate_func=linear)
        self.play(FadeIn(call_1, arr_1, call_bad), run_time=0.8)
        self.wait(2.2)
