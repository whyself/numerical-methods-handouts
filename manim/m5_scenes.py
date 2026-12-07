import numpy as np
from manim import *

config.background_color = "#14161a"


class SteepestVsConjugateGradient(Scene):
    """~11s micro-animation: Steepest descent zig-zag vs 2-step Conjugate Gradient on ill-conditioned quadratic."""

    def construct(self):
        # Rotated ill-conditioned 2D SPD matrix A (kappa = 16), minimum at x* = (0, 0)
        theta = np.deg2rad(16.0)
        c, s = np.cos(theta), np.sin(theta)
        R = np.array([[c, -s], [s, c]])
        lam1, lam2 = 1.0, 16.0
        A = R @ np.diag([lam1, lam2]) @ R.T

        # Classic worst-case zig-zag starting point: local (u1, u2) with u1 = -4.2, u2 = 0.52 (near kappa*u2 ~ u1)
        # Keep everything comfortably within x in [-5.0, 5.0], y in [-2.2, 2.0]
        x0_local = np.array([-4.15, 0.55])
        x0 = R @ x0_local
        origin_shift = np.array([0.45, -0.18, 0.0])

        def to_scene(pt2):
            return np.array([pt2[0], pt2[1], 0.0]) + origin_shift

        def a_norm(pt2):
            return float(np.sqrt(pt2 @ A @ pt2))

        # Exact steepest descent trajectory (10 steps -> unmistakable zig-zag!)
        sd_pts = [x0.copy()]
        x = x0.copy()
        for _ in range(10):
            g = A @ x
            alpha = (g @ g) / (g @ A @ g)
            x = x - alpha * g
            sd_pts.append(x.copy())

        # Exact Conjugate Gradient trajectory (2 steps in R^2!)
        cg_pts = [x0.copy()]
        x = x0.copy()
        r = -A @ x
        d = r.copy()
        for _ in range(2):
            alpha = (r @ r) / (d @ A @ d)
            x = x + alpha * d
            r_new = r - alpha * (A @ d)
            beta = (r_new @ r_new) / max(r @ r, 1e-12)
            d = r_new + beta * d
            r = r_new
            cg_pts.append(x.copy())

        # Header
        title = Text(
            "病态二次型峡谷：最速下降（锯齿） vs 共轭梯度（两步直达）",
            font="Microsoft YaHei",
            font_size=24,
            color="#ece9e2",
        )
        title.to_edge(UP, buff=0.26)

        # Build rotated elliptical level sets: 0.5 * x^T A x = level
        e0 = 0.5 * (x0 @ A @ x0)
        levels = [e0 * f for f in (0.04, 0.14, 0.32, 0.58, 0.88, 1.06)]
        contours = VGroup()
        t_vals = np.linspace(0, 2 * np.pi, 180)
        for idx, lv in enumerate(levels):
            rx = np.sqrt(2 * lv / lam1)
            ry = np.sqrt(2 * lv / lam2)
            pts = []
            for t in t_vals:
                local = np.array([rx * np.cos(t), ry * np.sin(t)])
                world = R @ local
                pts.append(to_scene(world))
            ell = VMobject(
                color="#4d6082",
                stroke_width=1.8 if idx % 2 == 0 else 1.15,
                stroke_opacity=0.65 if idx % 2 == 0 else 0.38,
            )
            ell.set_points_smoothly(pts)
            contours.add(ell)

        # Subtle valley centerline
        axis_long = DashedLine(
            to_scene(R @ np.array([-4.9, 0.0])),
            to_scene(R @ np.array([4.6, 0.0])),
            dash_length=0.14,
            color="#354157",
            stroke_width=1.4,
        )

        # Minimum x* and starting point x0
        x_star_dot = Dot(to_scene(np.zeros(2)), radius=0.09, color="#5cc2a6")
        x_star_ring = Circle(radius=0.18, color="#5cc2a6", stroke_width=2.0).move_to(to_scene(np.zeros(2)))
        x_star_lbl = Text("x*", font="Consolas", font_size=22, color="#5cc2a6", weight=BOLD)
        x_star_lbl.next_to(x_star_dot, DR, buff=0.15)

        x0_dot = Dot(to_scene(x0), radius=0.085, color="#ece9e2")
        x0_lbl = Text("x₀", font="Consolas", font_size=22, color="#ece9e2", weight=BOLD)
        x0_lbl.next_to(x0_dot, UL, buff=0.12)

        # Shared step 1: x0 -> x1
        x1_pt = sd_pts[1]
        x1_dot = Dot(to_scene(x1_pt), radius=0.08, color="#f5c96b")
        x1_lbl = Text("x₁ (公共第1步)", font="Microsoft YaHei", font_size=17, color="#f5c96b")
        x1_lbl.next_to(x1_dot, DL, buff=0.16)

        step1_arrow = Arrow(
            to_scene(x0),
            to_scene(x1_pt),
            buff=0.07,
            color="#f5c96b",
            stroke_width=4.0,
            max_tip_length_to_length_ratio=0.18,
        )

        # Steepest descent zig-zag segments (k=1..9 -> k+1)
        sd_segs = VGroup()
        sd_dots = VGroup()
        for k in range(1, len(sd_pts) - 1):
            seg = Line(
                to_scene(sd_pts[k]),
                to_scene(sd_pts[k + 1]),
                color="#e08a65",
                stroke_width=3.2,
            )
            sd_segs.add(seg)
            sd_dots.add(Dot(to_scene(sd_pts[k + 1]), radius=0.052, color="#e08a65"))

        # Conjugate gradient step 2: straight across the valley from x1 to x*
        cg_step2 = Arrow(
            to_scene(x1_pt),
            to_scene(cg_pts[2]),
            buff=0.09,
            color="#5cc2a6",
            stroke_width=5.0,
            max_tip_length_to_length_ratio=0.08,
        )
        cg_dir_lbl = Text("A-共轭方向 d₁ (d₁ᵀAd₀=0)", font="Microsoft YaHei", font_size=18, color="#5cc2a6")
        cg_dir_lbl.move_to(to_scene((x1_pt + cg_pts[2]) * 0.5) + np.array([0.55, -0.82, 0.0]))

        # Clean status panels in top-left & top-right
        sd_card = VGroup(
            Text("■ 最速下降 (10步)", font="Microsoft YaHei", font_size=18, color="#e08a65"),
            Text(f"  ‖x₁₀−x*‖_A = {a_norm(sd_pts[-1]):.3f}", font="Consolas", font_size=17, color="#e08a65"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).to_corner(UL, buff=0.38).shift(DOWN * 0.62)

        cg_card = VGroup(
            Text("■ 共轭梯度 (2步)", font="Microsoft YaHei", font_size=18, color="#5cc2a6"),
            Text("  ‖x₂−x*‖_A  = 0.000", font="Consolas", font_size=17, color="#5cc2a6"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).to_corner(UR, buff=0.38).shift(DOWN * 0.62)

        footer = Text(
            "κ = 16 狭长峡谷：最速下降相邻步欧氏正交 (gₖ₊₁⊥gₖ) 反复反弹 · 共轭梯度 2 步直抵极小值",
            font="Microsoft YaHei",
            font_size=17.5,
            color="#c2bdb2",
        )
        footer.to_edge(DOWN, buff=0.22)

        # Animation timeline (~11s)
        self.play(
            FadeIn(title),
            Create(axis_long),
            FadeIn(contours),
            FadeIn(x_star_dot),
            FadeIn(x_star_ring),
            FadeIn(x_star_lbl),
            FadeIn(x0_dot),
            FadeIn(x0_lbl),
            FadeIn(footer),
            run_time=1.1,
        )
        self.wait(0.35)

        # Shared step 1
        self.play(GrowArrow(step1_arrow), FadeIn(x1_dot), FadeIn(x1_lbl), run_time=1.2)
        self.wait(0.4)

        # Steepest descent zig-zag (steps 2..10)
        for k in range(len(sd_segs)):
            self.play(Create(sd_segs[k]), FadeIn(sd_dots[k]), run_time=0.38)
        self.play(FadeIn(sd_card), run_time=0.45)
        self.wait(0.4)

        # Conjugate Gradient step 2: straight to x*
        self.play(GrowArrow(cg_step2), FadeIn(cg_dir_lbl), run_time=1.35)
        hit_pulse = Circle(radius=0.36, color="#5cc2a6", stroke_width=3.5).move_to(to_scene(np.zeros(2)))
        self.play(
            FadeIn(cg_card),
            Transform(
                hit_pulse,
                Circle(radius=0.58, color="#5cc2a6", stroke_width=0.5, stroke_opacity=0.0).move_to(to_scene(np.zeros(2))),
            ),
            run_time=0.85,
        )
        self.wait(1.6)
