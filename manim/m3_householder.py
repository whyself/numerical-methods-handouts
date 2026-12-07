import numpy as np
from manim import *

config.background_color = "#14161a"


class HouseholderReflection(Scene):
    """~10s micro-animation: Householder mirror H = I - 2uu^T reflects arbitrary vector x
    cleanly onto ||x|| e1 along the bisector mirror, preserving Euclidean length."""

    def construct(self):
        title = Text("Householder 镜像反射：一拍把任意向量对齐坐标轴", font="Microsoft YaHei", font_size=26, color="#ece9e2")
        title.to_edge(UP, buff=0.28)

        origin = np.array([-0.6, -0.35, 0.0])
        scale = 0.85

        # Vector x = (2.1, 2.8) -> ||x|| = 3.5 -> target y = (3.5, 0)
        x_vec = np.array([2.1, 2.8])
        norm_x = np.linalg.norm(x_vec)  # 3.5
        y_vec = np.array([norm_x, 0.0])
        # Normal vector u = (x - y) / ||x - y||
        u_raw = x_vec - y_vec  # (-1.4, 2.8)
        u_vec = u_raw / np.linalg.norm(u_raw)  # (-1/sqrt(5), 2/sqrt(5))
        # Mirror direction is orthogonal to u: m = (2/sqrt(5), 1/sqrt(5))
        m_dir = np.array([2.0, 1.0]) / np.sqrt(5.0)

        def to_pt(v2):
            return origin + np.array([v2[0] * scale, v2[1] * scale, 0.0])

        # Clean coordinate axes
        x_axis = Arrow(to_pt([-2.2, 0]), to_pt([4.9, 0]), color="#58657a", buff=0, stroke_width=2.2, max_tip_length_to_length_ratio=0.05)
        y_axis = Arrow(to_pt([0, -1.8]), to_pt([0, 3.6]), color="#58657a", buff=0, stroke_width=2.2, max_tip_length_to_length_ratio=0.06)
        e1_lbl = Text("e₁ 轴", font="Microsoft YaHei", font_size=18, color="#8f9bb3").next_to(x_axis.get_end(), UP, buff=0.14)

        # Length-preserving circle of radius ||x||
        arc_circle = DashedVMobject(
            Circle(radius=norm_x * scale, color="#4a5568", stroke_width=1.8).move_to(origin),
            num_dashes=48,
        )

        # Mirror hyperplane line orthogonal to u
        mirror_line = Line(
            to_pt(-2.0 * m_dir),
            to_pt(4.8 * m_dir),
            color="#f5c96b",
            stroke_width=3.2,
        )
        mirror_lbl = Text("镜面 H⊥ (垂直于 u)", font="Microsoft YaHei", font_size=18, color="#f5c96b")
        mirror_lbl.next_to(to_pt(4.8 * m_dir), UP, buff=0.14).shift(RIGHT * 0.25)

        # Initial vector x (warm orange)
        vec_x = Arrow(origin, to_pt(x_vec), color="#e08a65", buff=0, stroke_width=5)
        lbl_x = Text("x", font="Consolas", font_size=24, color="#e08a65", weight=BOLD).next_to(to_pt(x_vec), UP, buff=0.14)

        # Target ghost vector ||x|| e1
        vec_target = Arrow(origin, to_pt(y_vec), color="#5cc2a6", buff=0, stroke_width=5)
        lbl_target = Text("Hx = ‖x‖e₁", font="Consolas", font_size=21, color="#5cc2a6", weight=BOLD).next_to(to_pt(y_vec), DOWN, buff=0.26).shift(LEFT * 0.25)

        # Difference vector x - ||x|| e1 and unit normal u
        diff_line = DashedLine(to_pt(x_vec), to_pt(y_vec), color="#7fa8d8", stroke_width=2.6, dash_length=0.12)
        vec_u = Arrow(origin, to_pt(1.55 * u_vec), color="#7fa8d8", buff=0, stroke_width=4)
        lbl_u = Text("u", font="Consolas", font_size=22, color="#7fa8d8", weight=BOLD).next_to(to_pt(1.55 * u_vec), LEFT, buff=0.12)

        # Animated reflecting vector moving smoothly along x - 2 t (u^T x) u
        t_ref = ValueTracker(0.0)
        u_dot_x = float(np.dot(u_vec, x_vec))

        moving_vec = always_redraw(lambda: Arrow(
            origin,
            to_pt(x_vec - 2.0 * t_ref.get_value() * u_dot_x * u_vec),
            color=interpolate_color(ManimColor("#e08a65"), ManimColor("#5cc2a6"), t_ref.get_value()),
            buff=0,
            stroke_width=5.5,
        ))
        moving_dot = always_redraw(lambda: Dot(
            to_pt(x_vec - 2.0 * t_ref.get_value() * u_dot_x * u_vec),
            radius=0.09,
            color="#fdfcf9",
        ))

        formula_box = VGroup(
            Text("H = I − 2uuᵀ", font="Consolas", font_size=22, color="#ece9e2", weight=BOLD),
            Text("• 保留长度：‖Hx‖₂ = ‖x‖₂", font="Microsoft YaHei", font_size=17, color="#c2bdb2"),
            Text("• 正交对称：Hᵀ = H, H² = I", font="Microsoft YaHei", font_size=17, color="#c2bdb2"),
            Text("• 一拍消零：下方分量全归 0", font="Microsoft YaHei", font_size=17, color="#5cc2a6"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_corner(UL, buff=0.40).shift(DOWN * 0.72)

        footer = Text("L4 QR 分解核心：每列构造一面镜子，数值上比 Gram–Schmidt 更稳定", font="Microsoft YaHei", font_size=18, color="#c2bdb2")
        footer.to_edge(DOWN, buff=0.22)

        self.play(FadeIn(title), Create(x_axis), Create(y_axis), FadeIn(e1_lbl, arc_circle), run_time=0.8)
        self.play(GrowArrow(vec_x), FadeIn(lbl_x, footer), run_time=0.8)
        self.play(Create(mirror_line), FadeIn(mirror_lbl), GrowArrow(vec_u), FadeIn(lbl_u), Create(diff_line), run_time=1.2)
        self.play(FadeIn(formula_box), run_time=0.7)

        # Fade original x slightly as ghost, then smoothly reflect moving_vec across mirror to ||x|| e1
        self.play(vec_x.animate.set_opacity(0.35), FadeIn(moving_vec, moving_dot), run_time=0.4)
        self.play(t_ref.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        self.play(FadeIn(lbl_target), run_time=0.6)
        self.wait(2.2)
