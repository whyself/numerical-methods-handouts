import numpy as np
from manim import *

config.background_color = "#14161a"


class SvdGeometryMicro(Scene):
    """~10.5s single-shot micro-animation: unit circle + right singular vectors under V^T -> Sigma -> U."""

    def construct(self):
        # Parameters: clean asymmetric 2x2 SVD A = U Sigma V^T
        theta_v = np.deg2rad(38.0)   # right singular basis angle
        theta_u = np.deg2rad(28.0)   # left singular basis angle
        sigma1 = 2.10
        sigma2 = 0.70

        origin = np.array([0.0, -0.32, 0.0])
        scale = 1.02

        def rot2(ang):
            c, s = np.cos(ang), np.sin(ang)
            return np.array([[c, -s], [s, c]])

        def current_matrix(stage_val: float) -> np.ndarray:
            """Return cumulative 2x2 linear transform applied to original vectors at stage s in [0, 3]."""
            t1 = np.clip(stage_val, 0.0, 1.0)
            t2 = np.clip(stage_val - 1.0, 0.0, 1.0)
            t3 = np.clip(stage_val - 2.0, 0.0, 1.0)
            # 1) V^T rotates by -theta_v
            R_vt = rot2(-theta_v * t1)
            # 2) Sigma scales x by sigma1, y by sigma2
            S = np.diag([1.0 + (sigma1 - 1.0) * t2, 1.0 + (sigma2 - 1.0) * t2])
            # 3) U rotates by +theta_u
            R_u = rot2(theta_u * t3)
            return R_u @ S @ R_vt

        def to_scene(vec2: np.ndarray) -> np.ndarray:
            return origin + np.array([vec2[0] * scale, vec2[1] * scale, 0.0])

        # Original right singular vectors v1, v2
        v1_0 = np.array([np.cos(theta_v), np.sin(theta_v)])
        v2_0 = np.array([-np.sin(theta_v), np.cos(theta_v)])

        # Background subtle axes & reference unit circle
        x_axis = Line(origin + LEFT * 3.1, origin + RIGHT * 3.1, color="#333947", stroke_width=2.0)
        y_axis = Line(origin + DOWN * 2.15, origin + UP * 2.15, color="#333947", stroke_width=2.0)
        ref_circle = DashedVMobject(
            Circle(radius=scale, color="#52607a", stroke_width=1.8).move_to(origin),
            num_dashes=40,
        )

        # Title
        title = Text("SVD 的几何本质：A = U Σ Vᵀ", font="Microsoft YaHei", font_size=28, color="#ece9e2")
        title.to_edge(UP, buff=0.26)

        stage = ValueTracker(0.0)

        # Stage indicator bar (3 pills cleanly spaced, no overlap)
        def make_stage_bar():
            s = stage.get_value()
            active = 0 if s < 1.02 else (1 if s < 2.02 else 2)
            specs = [
                ("① Vᵀ 旋转对齐", "#f5c96b"),
                ("② Σ 沿主轴伸缩", "#e08a65"),
                ("③ U 旋转输出", "#5cc2a6"),
            ]
            items = []
            for idx, (label, col) in enumerate(specs):
                is_on = (idx == active)
                txt = Text(
                    label,
                    font="Microsoft YaHei",
                    font_size=18,
                    color=col if is_on else "#687285",
                    weight=BOLD if is_on else NORMAL,
                )
                box = RoundedRectangle(
                    corner_radius=0.14,
                    width=txt.width + 0.36,
                    height=0.42,
                    stroke_color=col if is_on else "#333947",
                    stroke_width=2.0 if is_on else 1.2,
                    fill_color=col if is_on else "#1c2029",
                    fill_opacity=0.18 if is_on else 0.6,
                )
                grp = VGroup(box, txt.move_to(box.get_center()))
                items.append(grp)
            bar = VGroup(*items).arrange(RIGHT, buff=0.35)
            bar.next_to(title, DOWN, buff=0.18)
            return bar

        stage_bar = always_redraw(make_stage_bar)

        # Sample points on unit circle for smooth transformed ellipse
        n_pts = 96
        angles = np.linspace(0, 2 * np.pi, n_pts, endpoint=False)
        circle_pts = np.stack([np.cos(angles), np.sin(angles)], axis=1)  # (N, 2)

        def make_ellipse():
            M = current_matrix(stage.get_value())
            pts_2d = (M @ circle_pts.T).T
            pts_3d = [to_scene(p) for p in pts_2d]
            poly = Polygon(
                *pts_3d,
                color="#7fa8d8",
                stroke_width=3.6,
                fill_color="#7fa8d8",
                fill_opacity=0.12,
            )
            return poly

        ellipse_mob = always_redraw(make_ellipse)

        # Live transformed vectors v1, v2 and right-angle elbow
        def make_vectors_and_labels():
            s = stage.get_value()
            M = current_matrix(s)
            p1 = M @ v1_0
            p2 = M @ v2_0
            end1 = to_scene(p1)
            end2 = to_scene(p2)

            arr1 = Arrow(origin, end1, buff=0, color="#e08a65", stroke_width=5.2, max_tip_length_to_length_ratio=0.18)
            arr2 = Arrow(origin, end2, buff=0, color="#5cc2a6", stroke_width=5.2, max_tip_length_to_length_ratio=0.22)

            # Right-angle marker (orthogonal throughout all 3 stages!)
            u1_dir = p1 / np.linalg.norm(p1)
            u2_dir = p2 / np.linalg.norm(p2)
            sq = 0.22
            elbow = VMobject(color="#c2bdb2", stroke_width=2.0)
            elbow.set_points_as_corners([
                to_scene(u1_dir * sq),
                to_scene((u1_dir + u2_dir) * sq),
                to_scene(u2_dir * sq),
            ])

            # Dynamic labels outside arrow tips so they never collide with lines
            if s < 0.85:
                lbl1_str, lbl2_str = "v₁", "v₂"
            elif s < 1.15:
                lbl1_str, lbl2_str = "Vᵀv₁ = e₁", "Vᵀv₂ = e₂"
            elif s < 2.15:
                cur_s1 = np.linalg.norm(p1)
                cur_s2 = np.linalg.norm(p2)
                lbl1_str = f"σ₁ = {cur_s1:.2f}"
                lbl2_str = f"σ₂ = {cur_s2:.2f}"
            else:
                lbl1_str, lbl2_str = "σ₁u₁", "σ₂u₂"

            lbl1 = Text(lbl1_str, font="Consolas", font_size=21, color="#e08a65", weight=BOLD)
            lbl2 = Text(lbl2_str, font="Consolas", font_size=21, color="#5cc2a6", weight=BOLD)

            # Push labels neatly outward beyond arrow tips using half-width/height so text never touches circle or tip
            dir1_3d = np.array([u1_dir[0], u1_dir[1], 0.0])
            dir2_3d = np.array([u2_dir[0], u2_dir[1], 0.0])
            pad1 = 0.22 + 0.5 * (abs(u1_dir[0]) * lbl1.width + abs(u1_dir[1]) * lbl1.height)
            pad2 = 0.22 + 0.5 * (abs(u2_dir[0]) * lbl2.width + abs(u2_dir[1]) * lbl2.height)
            lbl1.move_to(end1 + dir1_3d * pad1)
            lbl2.move_to(end2 + dir2_3d * pad2)

            return VGroup(elbow, arr1, arr2, lbl1, lbl2)

        vec_group = always_redraw(make_vectors_and_labels)

        # Compact bottom note
        footer = Text(
            "Vᵀ、U 保持长度与直角；唯有 Σ 沿主轴伸缩（σ₁ = 2.10, σ₂ = 0.70）",
            font="Microsoft YaHei",
            font_size=19,
            color="#c2bdb2",
        )
        footer.to_edge(DOWN, buff=0.25)

        # Choreography (~10.5s total)
        self.play(
            FadeIn(title),
            FadeIn(stage_bar),
            FadeIn(x_axis),
            FadeIn(y_axis),
            FadeIn(ref_circle),
            FadeIn(footer),
            run_time=0.7,
        )
        self.play(FadeIn(ellipse_mob), FadeIn(vec_group), run_time=0.6)
        self.wait(0.6)

        # Stage 1: V^T rotation
        self.play(stage.animate.set_value(1.0), run_time=2.3, rate_func=smooth)
        self.wait(0.5)

        # Stage 2: Sigma stretch
        self.play(stage.animate.set_value(2.0), run_time=2.4, rate_func=smooth)
        self.wait(0.5)

        # Stage 3: U rotation
        self.play(stage.animate.set_value(3.0), run_time=2.2, rate_func=smooth)
        self.wait(1.0)
