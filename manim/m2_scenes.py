import numpy as np
from manim import *

config.background_color = "#14161a"


class ChebyshevCircleProjection(Scene):
    """~11s micro-animation: Uniform rotation on unit circle projecting to T_5(cos theta) = cos(5 theta)."""

    def construct(self):
        n = 5

        # Top title
        title = Text(
            "Chebyshev 多项式：圆周匀速旋转压出等幅交错波",
            font="Microsoft YaHei",
            font_size=26,
            color="#ece9e2",
        )
        title.to_edge(UP, buff=0.28)

        # Tracker for theta in [0, PI]
        theta_t = ValueTracker(0.0)

        # Live telemetry bar cleanly below title
        readout = always_redraw(lambda: VGroup(
            Text(
                f"θ = {np.degrees(theta_t.get_value()):5.1f}°",
                font="Consolas",
                font_size=20,
                color="#7fa8d8",
            ),
            Text("|", font="Consolas", font_size=20, color="#52607a"),
            Text(
                f"x = cos θ = {np.cos(theta_t.get_value()):+6.3f}",
                font="Consolas",
                font_size=20,
                color="#5cc2a6",
            ),
            Text("|", font="Consolas", font_size=20, color="#52607a"),
            Text(
                f"T₅(x) = cos(5θ) = {np.cos(n * theta_t.get_value()):+6.3f}",
                font="Consolas",
                font_size=20,
                color="#f5c96b",
            ),
        ).arrange(RIGHT, buff=0.22).next_to(title, DOWN, buff=0.20))

        # ================= LEFT: Unit Circle Projection =================
        c_center = np.array([-4.15, -0.35, 0.0])
        R = 1.72

        full_circle = DashedVMobject(
            Circle(radius=R, color="#404a5e", stroke_width=1.8).move_to(c_center),
            num_dashes=48,
        )
        upper_arc = Arc(
            radius=R,
            start_angle=0,
            angle=PI,
            color="#7fa8d8",
            stroke_width=3.0,
        ).move_arc_center_to(c_center)

        diam_line = Line(
            c_center + LEFT * (R + 0.28),
            c_center + RIGHT * (R + 0.28),
            color="#6e7a94",
            stroke_width=2.2,
        )
        v_axis = Line(
            c_center + DOWN * (R + 0.12),
            c_center + UP * (R + 0.24),
            color="#404a5e",
            stroke_width=1.6,
        )

        left_lbl = Text("单位圆等角旋转  P(θ)", font="Microsoft YaHei", font_size=18, color="#a8b3cf")
        left_lbl.next_to(c_center + DOWN * (R + 0.22), DOWN, buff=0.14)

        lbl_m1 = Text("-1", font="Consolas", font_size=16, color="#a8b3cf").move_to(c_center + LEFT * (R + 0.16) + DOWN * 0.24)
        lbl_p1 = Text("+1", font="Consolas", font_size=16, color="#a8b3cf").move_to(c_center + RIGHT * (R + 0.18) + DOWN * 0.24)

        # Static Chebyshev roots on upper semicircle + projections on diameter
        root_thetas = [(2 * k - 1) * PI / (2 * n) for k in range(1, n + 1)]
        cheb_marks = VGroup()
        for rt in root_thetas:
            p_arc = c_center + np.array([R * np.cos(rt), R * np.sin(rt), 0.0])
            p_x = c_center + np.array([R * np.cos(rt), 0.0, 0.0])
            cheb_marks.add(
                DashedLine(p_arc, p_x, dash_length=0.07, color="#3b4d63", stroke_width=1.4),
                Dot(p_arc, radius=0.055, color="#7fa8d8", fill_opacity=0.85),
                Dot(p_x, radius=0.065, color="#5cc2a6", fill_opacity=0.9),
            )

        # Moving angle radius + projection drop on circle
        circle_dynamic = always_redraw(lambda: VGroup(
            Line(
                c_center,
                c_center + np.array([R * np.cos(theta_t.get_value()), R * np.sin(theta_t.get_value()), 0.0]),
                color="#e08a65",
                stroke_width=3.2,
            ),
            DashedLine(
                c_center + np.array([R * np.cos(theta_t.get_value()), R * np.sin(theta_t.get_value()), 0.0]),
                c_center + np.array([R * np.cos(theta_t.get_value()), 0.0, 0.0]),
                dash_length=0.08,
                color="#5cc2a6",
                stroke_width=2.4,
            ),
            Dot(
                c_center + np.array([R * np.cos(theta_t.get_value()), R * np.sin(theta_t.get_value()), 0.0]),
                radius=0.10,
                color="#e08a65",
            ),
            Dot(
                c_center + np.array([R * np.cos(theta_t.get_value()), 0.0, 0.0]),
                radius=0.095,
                color="#5cc2a6",
            ),
        ))

        # ================= RIGHT: T_5(x) = cos(5 arccos x) Plot =================
        g_origin = np.array([2.45, -0.35, 0.0])
        gx_scale = 2.75   # x in [-1, 1] -> width 5.5
        gy_scale = 1.55   # y in [-1, 1] -> height 3.1

        def g_pt(x_val, y_val):
            return g_origin + np.array([x_val * gx_scale, y_val * gy_scale, 0.0])

        gx_axis = Line(g_pt(-1.12, 0), g_pt(1.12, 0), color="#6e7a94", stroke_width=2.2)
        gy_axis = Line(g_pt(0, -1.22), g_pt(0, 1.24), color="#6e7a94", stroke_width=2.0)

        env_top = DashedLine(g_pt(-1.04, 1.0), g_pt(1.04, 1.0), dash_length=0.12, color="#f5c96b", stroke_width=1.8, stroke_opacity=0.65)
        env_bot = DashedLine(g_pt(-1.04, -1.0), g_pt(1.04, -1.0), dash_length=0.12, color="#f5c96b", stroke_width=1.8, stroke_opacity=0.65)

        g_ticks = VGroup(
            Text("+1", font="Consolas", font_size=16, color="#f5c96b").move_to(g_pt(-1.18, 1.0)),
            Text("-1", font="Consolas", font_size=16, color="#f5c96b").move_to(g_pt(-1.18, -1.0)),
            Text("-1", font="Consolas", font_size=16, color="#a8b3cf").move_to(g_pt(-1.11, 0.19)),
            Text("+1", font="Consolas", font_size=16, color="#a8b3cf").move_to(g_pt(1.09, -0.22)),
            Text("x", font="Consolas", font_size=18, color="#a8b3cf").move_to(g_pt(1.18, 0.0)),
            Text("T₅(x)", font="Consolas", font_size=18, color="#e08a65").move_to(g_pt(0.32, 1.24)),
        )

        right_lbl = Text("实轴投影曲线  y = T₅(cos θ) = cos(5θ)", font="Microsoft YaHei", font_size=18, color="#a8b3cf")
        right_lbl.move_to([g_origin[0], left_lbl.get_y(), 0.0])

        # Faint background ghost curve of T_5(x)
        ts_full = np.linspace(0, PI, 240)
        ghost_pts = [g_pt(np.cos(t), np.cos(n * t)) for t in ts_full]
        ghost_curve = VMobject(color="#3a4358", stroke_width=2.0, stroke_opacity=0.55)
        ghost_curve.set_points_as_corners(ghost_pts)

        # Roots on right x-axis
        right_roots = VGroup(*[
            Dot(g_pt(np.cos(rt), 0.0), radius=0.055, color="#5cc2a6", fill_opacity=0.85)
            for rt in root_thetas
        ])

        # Dynamic traced curve + moving point + revealed extrema dots
        extrema_thetas = [k * PI / n for k in range(n + 1)]

        def build_right_dynamic():
            th = theta_t.get_value()
            grp = VGroup()
            # Traced curve from 0 to th
            if th > 1e-3:
                num_s = max(4, int(th / PI * 220))
                ts = np.linspace(0, th, num_s)
                pts = [g_pt(np.cos(t), np.cos(n * t)) for t in ts]
                traced = VMobject(color="#e08a65", stroke_width=4.0)
                traced.set_points_as_corners(pts)
                grp.add(traced)

            # Extrema points reached so far
            for k, et in enumerate(extrema_thetas):
                if th >= et - 1e-3:
                    ex_x = np.cos(et)
                    ex_y = np.cos(n * et)
                    grp.add(
                        Dot(g_pt(ex_x, ex_y), radius=0.088, color="#f5c96b", stroke_color="#14161a", stroke_width=1.5)
                    )

            # Current point + vertical guide to x-axis
            cx = np.cos(th)
            cy = np.cos(n * th)
            grp.add(
                DashedLine(g_pt(cx, 0.0), g_pt(cx, cy), dash_length=0.07, color="#f5c96b", stroke_width=1.8, stroke_opacity=0.8),
                Dot(g_pt(cx, 0.0), radius=0.075, color="#5cc2a6"),
                Dot(g_pt(cx, cy), radius=0.105, color="#fdfcf9", stroke_color="#e08a65", stroke_width=3.0),
            )
            return grp

        right_dynamic = always_redraw(build_right_dynamic)

        # Footer note
        footer = Text(
            "n = 5：5 个圆周等角零点（边界更密）  +  6 个交替达到 ±1 的等幅极值",
            font="Microsoft YaHei",
            font_size=19,
            color="#c2bdb2",
        )
        footer.to_edge(DOWN, buff=0.25)

        # Entrance (~1.4s)
        self.play(
            FadeIn(title),
            FadeIn(readout),
            FadeIn(full_circle),
            FadeIn(upper_arc),
            FadeIn(diam_line),
            FadeIn(v_axis),
            FadeIn(lbl_m1),
            FadeIn(lbl_p1),
            FadeIn(left_lbl),
            FadeIn(cheb_marks),
            FadeIn(gx_axis),
            FadeIn(gy_axis),
            FadeIn(env_top),
            FadeIn(env_bot),
            FadeIn(g_ticks),
            FadeIn(right_lbl),
            FadeIn(ghost_curve),
            FadeIn(right_roots),
            run_time=1.0,
        )
        self.play(FadeIn(circle_dynamic), FadeIn(right_dynamic), FadeIn(footer), run_time=0.5)
        self.wait(0.4)

        # Main smooth sweep: theta from 0 to PI (~7.2s)
        self.play(
            theta_t.animate.set_value(PI),
            run_time=7.2,
            rate_func=linear,
        )

        # Highlight final equioscillation state (~1.9s)
        self.wait(1.9)
