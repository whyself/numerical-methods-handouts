import numpy as np
from manim import *

config.background_color = "#14161a"


class LeastSquaresProjection(Scene):
    """~11s micro-animation: Geometric essence of least squares Ax ≈ b as orthogonal projection onto Col(A)."""

    def construct(self):
        # Oblique 3D -> 2D projection where Z-axis points straight up for instant visual clarity
        origin_2d = np.array([-3.10, -1.75, 0.0])
        ex = np.array([1.22, 0.16, 0.0])
        ey = np.array([0.62, 0.72, 0.0])
        ez = np.array([0.0, 1.08, 0.0])

        def proj(pt3):
            return origin_2d + pt3[0] * ex + pt3[1] * ey + pt3[2] * ez

        # True 3D vectors
        o3 = np.array([0.0, 0.0, 0.0])
        a1_3 = np.array([1.75, 0.15, 0.0])
        a2_3 = np.array([0.15, 1.55, 0.0])
        b_hat_3 = np.array([2.05, 1.25, 0.0])
        b_3 = np.array([2.05, 1.25, 2.35])  # exact min ||r||^2 = 5.5225

        # Plane corners for V = Col(A)
        c00 = proj(np.array([-0.25, -0.25, 0.0]))
        c10 = proj(np.array([3.65, -0.25, 0.0]))
        c11 = proj(np.array([3.65, 2.55, 0.0]))
        c01 = proj(np.array([-0.25, 2.55, 0.0]))

        plane = Polygon(
            c00, c10, c11, c01,
            fill_color="#3b6ea8",
            fill_opacity=0.20,
            stroke_color="#7fa8d8",
            stroke_width=2.2,
        )

        # Subtle grid lines inside Col(A)
        grid_lines = VGroup()
        for gx in [0.5, 1.5, 2.5]:
            grid_lines.add(Line(
                proj(np.array([gx, -0.25, 0.0])),
                proj(np.array([gx, 2.55, 0.0])),
                color="#7fa8d8", stroke_width=1.0, stroke_opacity=0.25,
            ))
        for gy in [0.5, 1.5]:
            grid_lines.add(Line(
                proj(np.array([-0.25, gy, 0.0])),
                proj(np.array([3.65, gy, 0.0])),
                color="#7fa8d8", stroke_width=1.0, stroke_opacity=0.25,
            ))

        # Place plane label cleanly below the bottom-right edge of the plane
        plane_label = Text("列空间  V = Col(A)", font="Microsoft YaHei", font_size=20, color="#7fa8d8")
        plane_label.move_to(c10 + DOWN * 0.42 + RIGHT * 0.55)

        # Basis vectors a1, a2
        vec_a1 = Arrow(proj(o3), proj(a1_3), buff=0, color="#5cc2a6", stroke_width=4, max_tip_length_to_length_ratio=0.14)
        vec_a2 = Arrow(proj(o3), proj(a2_3), buff=0, color="#5cc2a6", stroke_width=4, max_tip_length_to_length_ratio=0.16)
        lbl_a1 = Text("a₁", font="Microsoft YaHei", font_size=22, color="#5cc2a6").move_to(vec_a1.get_end() + DOWN * 0.36)
        lbl_a2 = Text("a₂", font="Microsoft YaHei", font_size=22, color="#5cc2a6").move_to(vec_a2.get_end() + LEFT * 0.40 + UP * 0.08)

        # Target vector b
        vec_b = Arrow(proj(o3), proj(b_3), buff=0, color="#e08a65", stroke_width=5.5, max_tip_length_to_length_ratio=0.09)
        lbl_b = Text("b", font="Microsoft YaHei", font_size=26, color="#e08a65", weight=BOLD).move_to(
            (proj(o3) + proj(b_3)) * 0.52 + LEFT * 0.55 + UP * 0.35
        )
        tip_b_dot = Dot(proj(b_3), radius=0.07, color="#e08a65")

        # Smooth path inside Col(A): starts far, sweeps across, lands exactly at orthogonal foot b_hat_3
        p0 = np.array([0.45, 2.05, 0.0])
        p1 = np.array([3.30, 0.30, 0.0])

        def cur_ax_3(t):
            if t <= 0.48:
                u = t / 0.48
                return (1 - u) * p0 + u * p1
            else:
                u = (t - 0.48) / 0.52
                return (1 - u) * p1 + u * b_hat_3

        t_tracker = ValueTracker(0.0)

        def cur_err_sq():
            diff = b_3 - cur_ax_3(t_tracker.get_value())
            return float(np.dot(diff, diff))

        min_err_sq = float(np.dot(b_3 - b_hat_3, b_3 - b_hat_3))

        # Header & live readout
        title = Text("最小二乘的几何本质：向列空间 Col(A) 正交投影", font="Microsoft YaHei", font_size=26, color="#ece9e2")
        title.to_edge(UP, buff=0.26)

        err_label = Text("误差平方  ||Ax − b||² =", font="Microsoft YaHei", font_size=21, color="#a8b3cf")
        err_label.next_to(title, DOWN, buff=0.18).shift(LEFT * 1.25)

        def err_color():
            ratio = np.clip((cur_err_sq() - min_err_sq) / 5.0, 0.0, 1.0)
            return interpolate_color(ManimColor("#5cc2a6"), ManimColor("#f07b93"), ratio)

        err_val = always_redraw(lambda: Text(
            f"{cur_err_sq():.2f}",
            font="Consolas",
            font_size=25,
            weight=BOLD,
            color=err_color(),
        ).next_to(err_label, RIGHT, buff=0.18))

        err_min_hint = Text(f"（最小可达 {min_err_sq:.2f}）", font="Microsoft YaHei", font_size=18, color="#8f8a80")
        err_min_hint.next_to(err_label, RIGHT, buff=1.18)

        # Dynamic candidate vector Ax, error vector b - Ax, and foot marker
        cand_vec = always_redraw(lambda: Arrow(
            proj(o3),
            proj(cur_ax_3(t_tracker.get_value())),
            buff=0,
            color="#9bc4f2",
            stroke_width=4.5,
            max_tip_length_to_length_ratio=0.10,
        ))
        cand_dot = always_redraw(lambda: Dot(
            proj(cur_ax_3(t_tracker.get_value())),
            radius=0.075,
            color="#f5c96b" if t_tracker.get_value() > 0.98 else "#9bc4f2",
        ))
        err_vec = always_redraw(lambda: Arrow(
            proj(cur_ax_3(t_tracker.get_value())),
            proj(b_3),
            buff=0.03,
            color=err_color(),
            stroke_width=5.0,
            max_tip_length_to_length_ratio=0.10,
        ))

        cand_lbl = always_redraw(lambda: Text(
            "b̂ = Ax̂" if t_tracker.get_value() > 0.96 else "Ax",
            font="Microsoft YaHei",
            font_size=21,
            color="#f5c96b" if t_tracker.get_value() > 0.96 else "#9bc4f2",
        ).move_to(proj(cur_ax_3(t_tracker.get_value())) + DOWN * 0.42 + RIGHT * 0.12))

        foot_pt = proj(b_hat_3)
        b_pt = proj(b_3)

        # Right-angle markers at the orthogonal foot along ex and ey directions
        ra_s = 0.28
        ux = ex / np.linalg.norm(ex) * ra_s
        uz = ez / np.linalg.norm(ez) * ra_s
        right_angle_1 = VMobject(color="#f5c96b", stroke_width=2.6)
        right_angle_1.set_points_as_corners([
            foot_pt + ux,
            foot_pt + ux + uz,
            foot_pt + uz,
        ])
        uy = ey / np.linalg.norm(ey) * (ra_s * 0.85)
        right_angle_2 = VMobject(color="#f5c96b", stroke_width=2.2, stroke_opacity=0.85)
        right_angle_2.set_points_as_corners([
            foot_pt - uy,
            foot_pt - uy + uz,
            foot_pt + uz,
        ])

        # Residual orthogonal callout — cleanly in upper-right open dark canvas
        res_tag = VGroup(
            Text("r = b − Ax̂", font="Microsoft YaHei", font_size=22, color="#5cc2a6", weight=BOLD),
            Text("r ⊥ Col(A)", font="Microsoft YaHei", font_size=21, color="#f5c96b"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
        res_tag.move_to(np.array([2.55, 1.55, 0.0]))
        res_leader = Line(
            np.array([foot_pt[0] + 0.14, 1.55, 0.0]),
            res_tag.get_left() + LEFT * 0.15,
            color="#5cc2a6", stroke_width=1.8, stroke_opacity=0.75,
        )

        # Pythagorean comparison helper: ghost point cleanly to the right-bottom of foot
        ghost_pt = proj(np.array([3.35, 0.35, 0.0]))
        ghost_dot = Dot(ghost_pt, radius=0.055, color="#f07b93")
        ghost_line = DashedLine(foot_pt, ghost_pt, dash_length=0.10, color="#a8b3cf", stroke_width=2.0)
        ghost_hyp = DashedLine(ghost_pt, b_pt, dash_length=0.10, color="#f07b93", stroke_width=2.2, stroke_opacity=0.80)
        pyth_lbl = Text("勾股：斜边 > 垂线", font="Microsoft YaHei", font_size=18, color="#f07b93")
        pyth_lbl.move_to(np.array([4.15, 0.22, 0.0]))

        footer = Text("最近点 = 正交投影   ⇔   r ⊥ Col(A)   ⇔   法线方程  Aᵀ(Ax̂ − b) = 0", font="Microsoft YaHei", font_size=20, color="#c2bdb2")
        footer.to_edge(DOWN, buff=0.26)

        # Animation timeline (~10.8s total)
        self.play(
            FadeIn(title),
            FadeIn(err_label), FadeIn(err_val), FadeIn(err_min_hint),
            FadeIn(plane), FadeIn(grid_lines), FadeIn(plane_label),
            run_time=0.9,
        )
        self.play(
            GrowArrow(vec_a1), GrowArrow(vec_a2), FadeIn(lbl_a1), FadeIn(lbl_a2),
            GrowArrow(vec_b), FadeIn(lbl_b), FadeIn(tip_b_dot),
            run_time=1.0,
        )
        self.play(FadeIn(cand_vec), FadeIn(cand_dot), FadeIn(err_vec), FadeIn(cand_lbl), run_time=0.7)
        self.wait(0.5)

        self.play(t_tracker.animate.set_value(0.48), run_time=2.2, rate_func=smooth)
        self.play(t_tracker.animate.set_value(1.0), run_time=2.2, rate_func=smooth)

        self.play(
            Create(right_angle_1),
            Create(right_angle_2),
            Create(res_leader),
            FadeIn(res_tag),
            Create(ghost_line),
            Create(ghost_hyp),
            FadeIn(ghost_dot),
            FadeIn(pyth_lbl),
            FadeIn(footer),
            run_time=1.1,
        )
        self.wait(2.2)
