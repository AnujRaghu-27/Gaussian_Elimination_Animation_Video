"""
Gaussian Elimination — Step-by-Step Classroom Teaching Animation (Manim CE)

Renders a ~5-minute (300s), 1920x1080 (16:9) educational video teaching
Gaussian Elimination continuously from original equations through augmented
matrix conversion, pivot selection, element-by-element row operations,
upper triangular form, back substitution, and verification.

Render command:
    manim -qh -o GaussianElimination.mp4 GaussianEliminationScene.py GaussianEliminationAnimation
"""

from manim import *

# ---------------------------------------------------------------------------
# Visual Design Constants
# ---------------------------------------------------------------------------
BG_DARK = "#0B0F17"
SURFACE_BG = "#131B29"
BORDER_SLATE = "#2D3A4F"

WHITE_TEXT = "#F8FAFC"
SOFT_TEXT = "#CBD5E1"
MUTED_TEXT = "#94A3B8"

PIVOT_CYAN = "#22D3EE"
ACTIVE_ORANGE = "#FB923C"
RESULT_GREEN = "#4ADE80"

config.background_color = BG_DARK

MAX_CONTENT_WIDTH = 12.4


# ---------------------------------------------------------------------------
# Reusable Helpers
# ---------------------------------------------------------------------------
def clamp_width(mob: Mobject, max_w: float = MAX_CONTENT_WIDTH) -> Mobject:
    """Scale down only if mob exceeds max_w so nothing overflows the 16:9 frame."""
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


def make_topic_header(heading_text: str) -> VGroup:
    """Clean classroom-style heading without any scene/phase/step labels."""
    title_mob = Text(heading_text, font_size=34, weight=BOLD, color=WHITE_TEXT)
    title_mob.move_to(UP * 3.38)
    clamp_width(title_mob, MAX_CONTENT_WIDTH)
    rule = Line(LEFT * 6.2, RIGHT * 6.2, color=BORDER_SLATE, stroke_width=1.6)
    rule.move_to(UP * 2.92)
    return VGroup(title_mob, rule)


def build_panel(
    width: float,
    height: float,
    stroke: str = BORDER_SLATE,
    fill: str = SURFACE_BG,
    opacity: float = 0.88,
) -> RoundedRectangle:
    """Minimal dark surface container."""
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.14,
        stroke_color=stroke,
        stroke_width=1.6,
        fill_color=fill,
        fill_opacity=opacity,
    )


def vector_check(color: str = RESULT_GREEN, size: float = 1.0) -> VMobject:
    """Crisp vector checkmark."""
    chk = VMobject(color=color, stroke_width=4.5 * size)
    chk.set_points_as_corners([
        LEFT * 0.15 * size + UP * 0.02 * size,
        LEFT * 0.03 * size + DOWN * 0.11 * size,
        RIGHT * 0.19 * size + UP * 0.15 * size,
    ])
    return chk


class AugmentedMatrixBox(VGroup):
    """
    3x4 augmented matrix [A | b] with deterministic cell coordinates,
    vector square brackets, vertical bar, and row labels.
    """

    def __init__(
        self,
        values,
        col_gap: float = 0.94,
        row_gap: float = 0.88,
        font_size: int = 42,
        show_labels: bool = True,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.rows_count = len(values)
        self.cols_count = len(values[0])
        self.col_gap = col_gap
        self.row_gap = row_gap
        self.font_size = font_size

        divider_extra = 0.48
        col_xs = [
            -1.5 * col_gap - 0.16,
            -0.5 * col_gap - 0.16,
            0.5 * col_gap - 0.16,
            1.5 * col_gap + divider_extra - 0.16,
        ]
        row_ys = [
            (self.rows_count - 1) / 2.0 * row_gap - r * row_gap
            for r in range(self.rows_count)
        ]

        self.grid = []
        self.entries = VGroup()
        for r in range(self.rows_count):
            row_cells = []
            for c in range(self.cols_count):
                cell_tex = MathTex(str(values[r][c]), font_size=font_size, color=WHITE_TEXT)
                cell_tex.move_to([col_xs[c], row_ys[r], 0])
                row_cells.append(cell_tex)
                self.entries.add(cell_tex)
            self.grid.append(row_cells)

        bar_x = (col_xs[2] + col_xs[3]) / 2.0
        half_h = (self.rows_count - 1) / 2.0 * row_gap + 0.46
        self.bar = Line(
            [bar_x, half_h, 0],
            [bar_x, -half_h, 0],
            color=MUTED_TEXT,
            stroke_width=2.2,
        )

        left_x = col_xs[0] - 0.56
        right_x = col_xs[-1] + 0.56
        cap = 0.18
        self.left_bracket = VMobject(color=WHITE_TEXT, stroke_width=3.2)
        self.left_bracket.set_points_as_corners([
            [left_x + cap, half_h + 0.04, 0],
            [left_x, half_h + 0.04, 0],
            [left_x, -half_h - 0.04, 0],
            [left_x + cap, -half_h - 0.04, 0],
        ])
        self.right_bracket = VMobject(color=WHITE_TEXT, stroke_width=3.2)
        self.right_bracket.set_points_as_corners([
            [right_x - cap, half_h + 0.04, 0],
            [right_x, half_h + 0.04, 0],
            [right_x, -half_h - 0.04, 0],
            [right_x - cap, -half_h - 0.04, 0],
        ])
        self.brackets = VGroup(self.left_bracket, self.right_bracket)
        self.add(self.brackets, self.bar, self.entries)

        self.row_labels = VGroup()
        if show_labels:
            for r in range(self.rows_count):
                lbl = MathTex(f"R_{r + 1}", font_size=26, color=MUTED_TEXT)
                lbl.next_to([left_x, row_ys[r], 0], LEFT, buff=0.28)
                self.row_labels.add(lbl)
            self.add(self.row_labels)

    def cell(self, r: int, c: int) -> MathTex:
        return self.grid[r][c]

    def row(self, r: int) -> VGroup:
        return VGroup(*self.grid[r])

    def col(self, c: int) -> VGroup:
        return VGroup(*[self.grid[r][c] for r in range(self.rows_count)])

    def highlight_row(self, r: int, color: str = ACTIVE_ORANGE) -> RoundedRectangle:
        row_mob = self.row(r)
        left_x = self.left_bracket.get_right()[0] + 0.06
        right_x = self.right_bracket.get_left()[0] - 0.06
        box = RoundedRectangle(
            width=right_x - left_x,
            height=max(row_mob.height, 0.42) + 0.28,
            corner_radius=0.10,
            stroke_color=color,
            stroke_width=2.6,
            fill_color=color,
            fill_opacity=0.12,
        )
        box.move_to([(left_x + right_x) / 2.0, row_mob.get_center()[1], 0])
        return box

    def highlight_cell(self, r: int, c: int, color: str = PIVOT_CYAN) -> RoundedRectangle:
        target = self.cell(r, c)
        box = RoundedRectangle(
            width=max(target.width + 0.30, 0.58),
            height=max(target.height + 0.24, 0.54),
            corner_radius=0.10,
            stroke_color=color,
            stroke_width=3.2,
            fill_color=color,
            fill_opacity=0.16,
        )
        box.move_to(target.get_center())
        box.set_z_index(5)
        return box

    def highlight_col_segment(self, c: int, r_start: int, r_end: int, color: str = RESULT_GREEN) -> RoundedRectangle:
        grp = VGroup(*[self.cell(r, c) for r in range(r_start, r_end + 1)])
        return SurroundingRectangle(grp, color=color, buff=0.16, corner_radius=0.10, stroke_width=2.6)

    def update_cell_anim(self, r: int, c: int, new_val, color: str = ACTIVE_ORANGE) -> Transform:
        old = self.grid[r][c]
        new = MathTex(str(new_val), font_size=self.font_size, color=color)
        new.move_to(old.get_center())
        return Transform(old, new)


# ---------------------------------------------------------------------------
# Main Classroom Teaching Animation
# ---------------------------------------------------------------------------
class GaussianEliminationAnimation(Scene):
    def construct(self):
        self._mark("START")
        self.opening_title_screen()
        self._mark("EQUATIONS_AND_MATRIX")
        mat, header = self.equations_to_augmented_matrix()
        self._mark("FIRST_PIVOT_INTRO")
        p1_box, p1_lbl = self.explain_first_pivot(mat, header)
        self._mark("ELIM_R2_FROM_P1")
        self.eliminate_row2_below_pivot1(mat, header, p1_box, p1_lbl)
        self._mark("ELIM_R3_FROM_P1")
        self.eliminate_row3_below_pivot1(mat, header, p1_box, p1_lbl)
        self._mark("SECOND_PIVOT_AND_ELIM_R3")
        p2_box, p2_lbl = self.second_pivot_and_eliminate_row3(mat, header, p1_box, p1_lbl)
        self._mark("UPPER_TRIANGULAR")
        self.show_upper_triangular_matrix(mat, header, p1_box, p2_box, p2_lbl)
        self._mark("BACK_SUBSTITUTION")
        self.back_substitution(mat, header)
        self._mark("VERIFICATION_AND_CONCLUSION")
        self.verification_and_conclusion()
        self._mark("END")

    def _mark(self, label: str):
        print(f"[TIMING] {label}: {self.time:.2f}s")

    def _swap_header(self, old_header: VGroup, new_title: str) -> VGroup:
        new_header = make_topic_header(new_title)
        self.play(Transform(old_header[0], new_header[0]), run_time=0.8)
        return old_header

    # -----------------------------------------------------------------------
    # Opening Title Screen (~10.0s)
    # -----------------------------------------------------------------------
    def opening_title_screen(self):
        topic = Text(
            "GAUSSIAN ELIMINATION",
            font_size=62,
            weight=BOLD,
            color=WHITE_TEXT,
        )
        topic.move_to(UP * 1.80)
        clamp_width(topic, 11.8)

        line_name = Text("Name: Anuj Raghuwanshi", font_size=33, weight=MEDIUM, color=WHITE_TEXT)
        line_urn = Text("URN: E25B070809", font_size=29, color=SOFT_TEXT)
        line_batch = Text("Batch: Hopper (Debugger)", font_size=29, color=SOFT_TEXT)

        details = VGroup(line_name, line_urn, line_batch).arrange(DOWN, buff=0.36)
        details.move_to(DOWN * 0.35)

        self.play(FadeIn(topic, shift=DOWN * 0.14), run_time=1.5)
        self.wait(0.5)
        self.play(FadeIn(details, shift=UP * 0.10, lag_ratio=0.18), run_time=1.5)
        self.wait(5.5)
        self.play(FadeOut(VGroup(topic, details)), run_time=1.0)

    # -----------------------------------------------------------------------
    # Original Equations -> Augmented Matrix (~42s)
    # -----------------------------------------------------------------------
    def equations_to_augmented_matrix(self):
        header = make_topic_header("Solving a System of Linear Equations")
        self.play(FadeIn(header), run_time=0.9)

        # Present original equations centered first, with clear goal statement
        eqs = VGroup(
            MathTex(r"x + y + z = 6", font_size=42, color=WHITE_TEXT),
            MathTex(r"2x + y + 3z = 13", font_size=42, color=WHITE_TEXT),
            MathTex(r"x + 2y + z = 8", font_size=42, color=WHITE_TEXT),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        eqs.move_to(UP * 0.45)

        goal_box = build_panel(10.8, 1.35, stroke=PIVOT_CYAN)
        goal_box.move_to(DOWN * 2.05)
        goal_txt = Text(
            "Goal: Solve for x, y, and z systematically using Gaussian Elimination.",
            font_size=23,
            weight=BOLD,
            color=PIVOT_CYAN,
        )
        sub_txt = Text(
            "We organize the system into an augmented matrix and simplify it with row operations.",
            font_size=19,
            color=SOFT_TEXT,
        )
        goal_grp = VGroup(goal_txt, sub_txt).arrange(DOWN, buff=0.16)
        clamp_width(goal_grp, 10.3)
        goal_grp.move_to(goal_box.get_center())

        self.play(LaggedStart(*[Write(e) for e in eqs], lag_ratio=0.35), run_time=2.8)
        self.play(FadeIn(goal_box), FadeIn(goal_grp), run_time=1.2)
        self.wait(3.8)

        # Slide equations to the left and convert into Augmented Matrix
        self.play(FadeOut(goal_box), FadeOut(goal_grp), run_time=0.8)
        header = self._swap_header(header, "Converting Equations into an Augmented Matrix")

        eqs_explicit = VGroup(
            MathTex(r"1x + 1y + 1z = 6", font_size=36, color=WHITE_TEXT),
            MathTex(r"2x + 1y + 3z = 13", font_size=36, color=WHITE_TEXT),
            MathTex(r"1x + 2y + 1z = 8", font_size=36, color=WHITE_TEXT),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        eqs_explicit.move_to(LEFT * 3.75 + DOWN * 0.15)

        self.play(
            eqs.animate.scale(0.86).move_to(LEFT * 3.75 + DOWN * 0.15),
            run_time=1.2,
        )
        coeff_hint = Text("Make implicit coefficients of 1 visible", font_size=19, color=PIVOT_CYAN)
        coeff_hint.next_to(eqs_explicit, DOWN, buff=0.45)
        self.play(FadeIn(coeff_hint), run_time=0.7)
        self.play(*[Transform(eqs[i], eqs_explicit[i]) for i in range(3)], run_time=1.6)
        self.wait(2.0)

        mat = AugmentedMatrixBox(
            [
                [1, 1, 1, 6],
                [2, 1, 3, 13],
                [1, 2, 1, 8],
            ],
            col_gap=0.95,
            row_gap=0.88,
            font_size=42,
            show_labels=True,
        )
        mat.move_to(RIGHT * 2.75 + DOWN * 0.15)

        map_arrow = Arrow(
            eqs.get_right() + RIGHT * 0.22,
            mat.get_left() + LEFT * 0.25,
            color=PIVOT_CYAN,
            stroke_width=3.5,
        )
        map_lbl = Text("Augmented\nMatrix", font_size=19, color=PIVOT_CYAN).next_to(map_arrow, UP, buff=0.14)

        self.play(GrowArrow(map_arrow), FadeIn(map_lbl), run_time=1.1)
        self.play(FadeIn(mat.brackets), FadeIn(mat.bar), run_time=0.9)

        for r in range(3):
            row_hl = SurroundingRectangle(eqs[r], color=ACTIVE_ORANGE, buff=0.12)
            self.play(Create(row_hl), run_time=0.45)
            self.play(
                FadeIn(mat.row(r), shift=RIGHT * 0.3),
                FadeIn(mat.row_labels[r]),
                run_time=1.1,
            )
            self.play(FadeOut(row_hl), run_time=0.35)
        self.wait(1.6)

        # Label columns briefly so layout is crystal clear
        top_y = mat.get_top()[1] + 0.34
        col_hdrs = VGroup(
            MathTex("x", font_size=30, color=PIVOT_CYAN).move_to([mat.cell(0, 0).get_x(), top_y, 0]),
            MathTex("y", font_size=30, color=PIVOT_CYAN).move_to([mat.cell(0, 1).get_x(), top_y, 0]),
            MathTex("z", font_size=30, color=PIVOT_CYAN).move_to([mat.cell(0, 2).get_x(), top_y, 0]),
            Text("const", font_size=21, color=RESULT_GREEN).move_to([mat.cell(0, 3).get_x(), top_y, 0]),
        )
        coeff_box = SurroundingRectangle(
            VGroup(*[mat.cell(r, c) for r in range(3) for c in range(3)]),
            color=PIVOT_CYAN,
            buff=0.15,
        )
        coeff_lbl = Text("Coefficients", font_size=20, color=PIVOT_CYAN).next_to(coeff_box, DOWN, buff=0.28)
        const_box = SurroundingRectangle(
            VGroup(*[mat.cell(r, 3) for r in range(3)]),
            color=RESULT_GREEN,
            buff=0.15,
        )
        const_lbl = Text("Constants", font_size=20, color=RESULT_GREEN).next_to(const_box, DOWN, buff=0.28)

        self.play(FadeIn(col_hdrs, shift=DOWN * 0.1), run_time=1.0)
        self.play(Create(coeff_box), FadeIn(coeff_lbl), run_time=1.1)
        self.play(Create(const_box), FadeIn(const_lbl), run_time=1.1)
        self.wait(5.0)

        # Briefly note the three legal row operations preserve the solution
        ops_note = Text(
            "Valid Row Operations:  Swap rows  •  Scale by k ≠ 0  •  Add a multiple of another row",
            font_size=20,
            color=SOFT_TEXT,
        )
        ops_note.move_to(DOWN * 3.25)
        clamp_width(ops_note, 11.8)
        self.play(FadeIn(ops_note), run_time=1.0)
        self.wait(6.8)

        # Cleanly transition the matrix to the left workspace for elimination
        self.play(
            FadeOut(eqs),
            FadeOut(coeff_hint),
            FadeOut(map_arrow),
            FadeOut(map_lbl),
            FadeOut(col_hdrs),
            FadeOut(coeff_box),
            FadeOut(coeff_lbl),
            FadeOut(const_box),
            FadeOut(const_lbl),
            FadeOut(ops_note),
            mat.animate.move_to(LEFT * 3.20 + DOWN * 0.15),
            run_time=1.4,
        )
        return mat, header

    # -----------------------------------------------------------------------
    # Explain the First Pivot (~22s)
    # -----------------------------------------------------------------------
    def explain_first_pivot(self, mat: AugmentedMatrixBox, header: VGroup):
        header = self._swap_header(header, "Identifying the First Pivot")

        info_panel = build_panel(5.9, 4.75, stroke=BORDER_SLATE)
        info_panel.move_to(RIGHT * 3.25 + DOWN * 0.15)
        self.play(FadeIn(info_panel), run_time=0.8)

        p1_box = mat.highlight_cell(0, 0, color=PIVOT_CYAN)
        p1_lbl = Text("First Pivot", font_size=20, weight=BOLD, color=PIVOT_CYAN)
        p1_lbl.next_to(mat, UP, buff=0.35)

        t_p1 = Text("First Pivot: (Row 1, Col 1)", font_size=24, weight=BOLD, color=PIVOT_CYAN)
        b_p1 = Text(
            "The first pivot is the leading non-zero\nelement in Row 1, Column 1.\nHere, our first pivot is 1.",
            font_size=21,
            color=WHITE_TEXT,
            line_spacing=1.25,
        )
        g_p1 = VGroup(t_p1, b_p1).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        clamp_width(g_p1, 5.2)
        g_p1.move_to(info_panel.get_center() + UP * 1.05)

        self.play(
            Create(p1_box),
            mat.cell(0, 0).animate.set_color(PIVOT_CYAN),
            FadeIn(p1_lbl),
            FadeIn(g_p1),
            run_time=1.6,
        )
        self.wait(7.0)

        # Now explain objective: make entries below this pivot zero
        t_obj = Text("Objective:", font_size=24, weight=BOLD, color=ACTIVE_ORANGE)
        b_obj = Text(
            "Make all entries below this pivot zero:\n• Entry 2 in Row 2\n• Entry 1 in Row 3",
            font_size=21,
            color=WHITE_TEXT,
            line_spacing=1.25,
        )
        g_obj = VGroup(t_obj, b_obj).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        clamp_width(g_obj, 5.2)
        g_obj.move_to(info_panel.get_center() + DOWN * 1.15)

        b_20 = mat.highlight_cell(1, 0, color=ACTIVE_ORANGE)
        b_30 = mat.highlight_cell(2, 0, color=ACTIVE_ORANGE)

        self.play(
            Create(b_20),
            Create(b_30),
            mat.cell(1, 0).animate.set_color(ACTIVE_ORANGE),
            mat.cell(2, 0).animate.set_color(ACTIVE_ORANGE),
            FadeIn(g_obj),
            run_time=1.6,
        )
        self.wait(9.0)

        # Clean up explanation card while keeping First Pivot highlighted
        self.play(
            FadeOut(g_p1),
            FadeOut(g_obj),
            FadeOut(b_20),
            FadeOut(b_30),
            FadeOut(info_panel),
            mat.cell(1, 0).animate.set_color(WHITE_TEXT),
            mat.cell(2, 0).animate.set_color(WHITE_TEXT),
            run_time=0.9,
        )
        return p1_box, p1_lbl

    # -----------------------------------------------------------------------
    # Eliminate Row 2 Below First Pivot: R2 -> R2 - 2R1 (~42s)
    # -----------------------------------------------------------------------
    def eliminate_row2_below_pivot1(
        self,
        mat: AugmentedMatrixBox,
        header: VGroup,
        p1_box: RoundedRectangle,
        p1_lbl: Text,
    ):
        header = self._swap_header(header, "Eliminating the Entry in Row 2")

        work_panel = build_panel(5.9, 4.75, stroke=BORDER_SLATE)
        work_panel.move_to(RIGHT * 3.25 + DOWN * 0.15)
        self.play(FadeIn(work_panel), run_time=0.7)

        r2_box = mat.highlight_row(1, color=ACTIVE_ORANGE)
        arrow_1_2 = CurvedArrow(
            mat.row_labels[0].get_left() + LEFT * 0.10,
            mat.row_labels[1].get_left() + LEFT * 0.10,
            angle=0.80,
            color=ACTIVE_ORANGE,
            stroke_width=3.2,
        )

        op_tex = MathTex(r"R_2 \rightarrow R_2 - 2R_1", font_size=38, color=ACTIVE_ORANGE)
        sub_lbl = Text("Eliminate the 2 below the first pivot", font_size=19, color=SOFT_TEXT)
        sep = Line(LEFT * 2.4, RIGHT * 2.4, color=BORDER_SLATE, stroke_width=1.5)

        arith_1 = MathTex(r"[2,\, 1,\, 3,\, 13] - 2[1,\, 1,\, 1,\, 6]", font_size=30, color=WHITE_TEXT)
        arith_2 = MathTex(r"= [2,\, 1,\, 3,\, 13] - [2,\, 2,\, 2,\, 12]", font_size=30, color=SOFT_TEXT)
        arith_3 = MathTex(r"= [0,\, -1,\, 1,\, 1]", font_size=34, color=RESULT_GREEN)

        panel_grp = VGroup(sub_lbl, op_tex, sep, arith_1, arith_2, arith_3).arrange(DOWN, buff=0.30)
        clamp_width(panel_grp, 5.3)
        panel_grp.move_to(work_panel.get_center())

        self.play(Create(r2_box), Create(arrow_1_2), FadeIn(sub_lbl), Write(op_tex), FadeIn(sep), run_time=1.8)
        self.wait(2.2)

        self.play(Write(arith_1), run_time=1.8)
        self.wait(3.5)
        self.play(Write(arith_2), run_time=1.8)
        self.wait(3.5)
        self.play(Write(arith_3), run_time=1.6)
        self.wait(3.5)

        # Animate Row 2 changing ONE ELEMENT AT A TIME
        new_r2 = [0, -1, 1, 1]
        for c, val in enumerate(new_r2):
            c_box = mat.highlight_cell(1, c, color=RESULT_GREEN if c == 0 else ACTIVE_ORANGE)
            col_color = RESULT_GREEN if c == 0 else ACTIVE_ORANGE
            self.play(Create(c_box), run_time=0.45)
            self.play(mat.update_cell_anim(1, c, val, color=col_color), run_time=0.95)
            self.wait(0.65)
            self.play(FadeOut(c_box), run_time=0.35)

        # Emphasize that (2,1) is now 0
        zero_20_box = mat.highlight_cell(1, 0, color=RESULT_GREEN)
        zero_note = Text("2 has become 0!", font_size=22, weight=BOLD, color=RESULT_GREEN)
        zero_note.next_to(mat, DOWN, buff=0.40)

        self.play(
            Create(zero_20_box),
            FadeIn(zero_note),
            mat.cell(1, 1).animate.set_color(WHITE_TEXT),
            mat.cell(1, 2).animate.set_color(WHITE_TEXT),
            mat.cell(1, 3).animate.set_color(WHITE_TEXT),
            run_time=1.2,
        )
        self.wait(6.7)

        self.play(
            FadeOut(panel_grp),
            FadeOut(work_panel),
            FadeOut(r2_box),
            FadeOut(arrow_1_2),
            FadeOut(zero_20_box),
            FadeOut(zero_note),
            mat.cell(1, 0).animate.set_color(WHITE_TEXT),
            run_time=0.9,
        )

    # -----------------------------------------------------------------------
    # Eliminate Row 3 Below First Pivot: R3 -> R3 - R1 (~42s)
    # -----------------------------------------------------------------------
    def eliminate_row3_below_pivot1(
        self,
        mat: AugmentedMatrixBox,
        header: VGroup,
        p1_box: RoundedRectangle,
        p1_lbl: Text,
    ):
        header = self._swap_header(header, "Eliminating the Entry in Row 3")

        work_panel = build_panel(5.9, 4.75, stroke=BORDER_SLATE)
        work_panel.move_to(RIGHT * 3.25 + DOWN * 0.15)
        self.play(FadeIn(work_panel), run_time=0.7)

        r3_box = mat.highlight_row(2, color=ACTIVE_ORANGE)
        arrow_1_3 = CurvedArrow(
            mat.row_labels[0].get_left() + LEFT * 0.10,
            mat.row_labels[2].get_left() + LEFT * 0.10,
            angle=0.80,
            color=ACTIVE_ORANGE,
            stroke_width=3.2,
        )

        msg = Text(
            "One non-zero entry remains below\nour first pivot — eliminate this 1.",
            font_size=19,
            color=SOFT_TEXT,
            line_spacing=1.2,
        )
        op_tex = MathTex(r"R_3 \rightarrow R_3 - R_1", font_size=38, color=ACTIVE_ORANGE)
        sep = Line(LEFT * 2.4, RIGHT * 2.4, color=BORDER_SLATE, stroke_width=1.5)
        arith_1 = MathTex(r"[1,\, 2,\, 1,\, 8] - [1,\, 1,\, 1,\, 6]", font_size=31, color=WHITE_TEXT)
        arith_2 = MathTex(r"= [0,\, 1,\, 0,\, 2]", font_size=35, color=RESULT_GREEN)

        panel_grp = VGroup(msg, op_tex, sep, arith_1, arith_2).arrange(DOWN, buff=0.34)
        clamp_width(panel_grp, 5.3)
        panel_grp.move_to(work_panel.get_center())

        self.play(
            Create(r3_box),
            Create(arrow_1_3),
            mat.cell(2, 0).animate.set_color(ACTIVE_ORANGE),
            FadeIn(msg),
            Write(op_tex),
            FadeIn(sep),
            run_time=1.8,
        )
        self.wait(2.5)
        self.play(Write(arith_1), run_time=1.8)
        self.wait(4.3)
        self.play(Write(arith_2), run_time=1.6)
        self.wait(4.0)

        # Animate Row 3 changing ONE ELEMENT AT A TIME
        new_r3 = [0, 1, 0, 2]
        for c, val in enumerate(new_r3):
            c_box = mat.highlight_cell(2, c, color=RESULT_GREEN if c == 0 else ACTIVE_ORANGE)
            col_color = RESULT_GREEN if c == 0 else ACTIVE_ORANGE
            self.play(Create(c_box), run_time=0.45)
            self.play(mat.update_cell_anim(2, c, val, color=col_color), run_time=0.95)
            self.wait(0.65)
            self.play(FadeOut(c_box), run_time=0.35)

        # Highlight the cleared entries below Pivot 1 while keeping Pivot 1 highlighted in cyan
        col1_box = mat.highlight_col_segment(0, 1, 2, color=RESULT_GREEN)
        col1_note = Text("Both entries below Pivot 1 are now 0!", font_size=21, weight=BOLD, color=RESULT_GREEN)
        col1_note.next_to(mat, DOWN, buff=0.40)

        self.play(
            FadeOut(r3_box),
            FadeOut(arrow_1_3),
            mat.row(2).animate.set_color(WHITE_TEXT),
            mat.cell(1, 0).animate.set_color(RESULT_GREEN),
            mat.cell(2, 0).animate.set_color(RESULT_GREEN),
            Create(col1_box),
            FadeIn(col1_note),
            run_time=1.4,
        )
        self.wait(7.5)

        self.play(
            FadeOut(panel_grp),
            FadeOut(work_panel),
            FadeOut(col1_box),
            FadeOut(col1_note),
            run_time=0.9,
        )

    # -----------------------------------------------------------------------
    # Second Pivot (-1) and Eliminate Row 3: R3 -> R3 + R2 (~44s)
    # -----------------------------------------------------------------------
    def second_pivot_and_eliminate_row3(
        self,
        mat: AugmentedMatrixBox,
        header: VGroup,
        p1_box: RoundedRectangle,
        p1_lbl: Text,
    ):
        header = self._swap_header(header, "Moving to the Second Pivot")

        work_panel = build_panel(5.9, 4.75, stroke=BORDER_SLATE)
        work_panel.move_to(RIGHT * 3.25 + DOWN * 0.15)
        self.play(FadeIn(work_panel), run_time=0.7)

        # Identify Pivot 2 at (2, 2) = -1 while keeping Pivot 1 highlighted
        p2_box = mat.highlight_cell(1, 1, color=PIVOT_CYAN)
        p2_lbl = Text("Second Pivot", font_size=20, weight=BOLD, color=PIVOT_CYAN)
        p2_lbl.next_to(mat, UP, buff=0.35)

        t_p2 = Text("Second Pivot: (Row 2, Col 2) = -1", font_size=22, weight=BOLD, color=PIVOT_CYAN)
        b_p2 = Text(
            "Now that entries below Pivot 1 are zero,\nwe move to the second pivot: -1.",
            font_size=20,
            color=WHITE_TEXT,
            line_spacing=1.22,
        )
        t_obj2 = Text(
            "Objective: Make the 1 below it zero.",
            font_size=20,
            weight=BOLD,
            color=ACTIVE_ORANGE,
        )
        intro2_grp = VGroup(t_p2, b_p2, t_obj2).arrange(DOWN, buff=0.30, aligned_edge=LEFT)
        clamp_width(intro2_grp, 5.3)
        intro2_grp.move_to(work_panel.get_center())

        b_31 = mat.highlight_cell(2, 1, color=ACTIVE_ORANGE)

        self.play(
            FadeOut(p1_lbl),
            Create(p2_box),
            mat.cell(1, 1).animate.set_color(PIVOT_CYAN),
            FadeIn(p2_lbl),
            FadeIn(t_p2),
            FadeIn(b_p2),
            run_time=1.6,
        )
        self.wait(5.0)
        self.play(
            Create(b_31),
            mat.cell(2, 1).animate.set_color(ACTIVE_ORANGE),
            FadeIn(t_obj2),
            run_time=1.4,
        )
        self.wait(5.0)
        self.play(FadeOut(intro2_grp), FadeOut(b_31), mat.cell(2, 1).animate.set_color(WHITE_TEXT), run_time=0.8)

        # Operation: R3 -> R3 + R2
        header = self._swap_header(header, "Eliminating Below the Second Pivot")
        r3_box = mat.highlight_row(2, color=ACTIVE_ORANGE)
        arrow_2_3 = CurvedArrow(
            mat.row_labels[1].get_left() + LEFT * 0.10,
            mat.row_labels[2].get_left() + LEFT * 0.10,
            angle=0.80,
            color=ACTIVE_ORANGE,
            stroke_width=3.2,
        )

        op_tex = MathTex(r"R_3 \rightarrow R_3 + R_2", font_size=38, color=ACTIVE_ORANGE)
        sub_lbl = Text("Add Row 2 to Row 3 to cancel +1 with -1", font_size=19, color=SOFT_TEXT)
        sep = Line(LEFT * 2.4, RIGHT * 2.4, color=BORDER_SLATE, stroke_width=1.5)
        arith_1 = MathTex(r"[0,\, 1,\, 0,\, 2] + [0,\, -1,\, 1,\, 1]", font_size=30, color=WHITE_TEXT)
        arith_2 = MathTex(r"= [0,\, 0,\, 1,\, 3]", font_size=35, color=RESULT_GREEN)

        op2_grp = VGroup(sub_lbl, op_tex, sep, arith_1, arith_2).arrange(DOWN, buff=0.34)
        clamp_width(op2_grp, 5.3)
        op2_grp.move_to(work_panel.get_center())

        self.play(Create(r3_box), Create(arrow_2_3), FadeIn(sub_lbl), Write(op_tex), FadeIn(sep), run_time=1.6)
        self.wait(2.2)
        self.play(Write(arith_1), run_time=1.8)
        self.wait(4.0)
        self.play(Write(arith_2), run_time=1.6)
        self.wait(3.6)

        # Animate Row 3 changing ELEMENT BY ELEMENT
        new_r3 = [0, 0, 1, 3]
        for c, val in enumerate(new_r3):
            c_box = mat.highlight_cell(2, c, color=RESULT_GREEN if c == 1 else ACTIVE_ORANGE)
            col_color = RESULT_GREEN if c <= 1 else ACTIVE_ORANGE
            self.play(Create(c_box), run_time=0.45)
            self.play(mat.update_cell_anim(2, c, val, color=col_color), run_time=0.95)
            self.wait(0.65)
            self.play(FadeOut(c_box), run_time=0.35)

        # Highlight second pivot and the zero below it
        zero_31_box = mat.highlight_cell(2, 1, color=RESULT_GREEN)
        done_note = Text("Entry below Pivot 2 is now 0!", font_size=21, weight=BOLD, color=RESULT_GREEN)
        done_note.next_to(mat, DOWN, buff=0.40)

        self.play(
            FadeOut(r3_box),
            FadeOut(arrow_2_3),
            mat.cell(2, 2).animate.set_color(WHITE_TEXT),
            mat.cell(2, 3).animate.set_color(WHITE_TEXT),
            Create(zero_31_box),
            FadeIn(done_note),
            run_time=1.3,
        )
        self.wait(6.2)

        self.play(
            FadeOut(op2_grp),
            FadeOut(work_panel),
            FadeOut(zero_31_box),
            FadeOut(done_note),
            run_time=0.9,
        )
        return p2_box, p2_lbl

    # -----------------------------------------------------------------------
    # Show the Upper Triangular Matrix (~24s)
    # -----------------------------------------------------------------------
    def show_upper_triangular_matrix(
        self,
        mat: AugmentedMatrixBox,
        header: VGroup,
        p1_box: RoundedRectangle,
        p2_box: RoundedRectangle,
        p2_lbl: Text,
    ):
        header = self._swap_header(header, "Upper Triangular Matrix Obtained")

        info_panel = build_panel(5.9, 4.75, stroke=PIVOT_CYAN)
        info_panel.move_to(RIGHT * 3.25 + DOWN * 0.15)

        # Highlight third pivot (1) while keeping Pivot 1 and Pivot 2 highlighted
        p3_box = mat.highlight_cell(2, 2, PIVOT_CYAN)
        p_boxes = VGroup(p1_box, p2_box, p3_box)

        # Staircase directly under main diagonal pivots in world coordinates
        x0 = (mat.cell(0, 0).get_x() + mat.cell(0, 1).get_x()) / 2.0
        x1 = (mat.cell(0, 1).get_x() + mat.cell(0, 2).get_x()) / 2.0
        x2 = mat.bar.get_x() - 0.14
        y01 = (mat.cell(0, 0).get_y() + mat.cell(1, 0).get_y()) / 2.0
        y12 = (mat.cell(1, 0).get_y() + mat.cell(2, 0).get_y()) / 2.0
        y23 = mat.cell(2, 0).get_y() - mat.row_gap / 2.0

        staircase = VMobject(color=PIVOT_CYAN, stroke_width=3.0)
        staircase.set_points_as_corners([
            [mat.left_bracket.get_right()[0] + 0.08, y01, 0],
            [x0, y01, 0],
            [x0, y12, 0],
            [x1, y12, 0],
            [x1, y23, 0],
            [x2, y23, 0],
        ])

        ut_title = Text("Upper Triangular Matrix", font_size=26, weight=BOLD, color=PIVOT_CYAN)
        ut_points = VGroup(
            Text("• Main diagonal pivots: 1, -1, 1", font_size=21, color=WHITE_TEXT),
            Text("• All entries below the diagonal are 0", font_size=21, color=RESULT_GREEN),
            Text("• Bottom row gives z directly", font_size=21, color=WHITE_TEXT),
            Text("• Ready for Back Substitution", font_size=21, color=PIVOT_CYAN),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        ut_grp = VGroup(ut_title, ut_points).arrange(DOWN, buff=0.40)
        clamp_width(ut_grp, 5.3)
        ut_grp.move_to(info_panel.get_center())

        self.play(
            FadeOut(p2_lbl),
            FadeIn(info_panel),
            mat.cell(2, 2).animate.set_color(PIVOT_CYAN),
            Create(p3_box),
            Create(staircase),
            run_time=1.8,
        )
        self.play(
            mat.cell(1, 0).animate.set_color(RESULT_GREEN),
            mat.cell(2, 0).animate.set_color(RESULT_GREEN),
            mat.cell(2, 1).animate.set_color(RESULT_GREEN),
            FadeIn(ut_grp),
            run_time=1.6,
        )
        self.wait(16.0)

        # Transition smoothly into Back Substitution layout
        self.play(
            FadeOut(info_panel),
            FadeOut(ut_grp),
            FadeOut(p_boxes),
            FadeOut(staircase),
            run_time=0.9,
        )

    # -----------------------------------------------------------------------
    # Back Substitution (~46s)
    # -----------------------------------------------------------------------
    def back_substitution(self, mat: AugmentedMatrixBox, header: VGroup):
        header = self._swap_header(header, "Back Substitution")

        # Move matrix to upper-left and show Found Values card below it
        sol_panel = build_panel(4.9, 1.95, stroke=RESULT_GREEN)
        sol_panel.move_to(LEFT * 3.55 + DOWN * 2.02)
        sol_lbl = Text("Solved Unknowns", font_size=22, weight=BOLD, color=RESULT_GREEN)
        sol_lbl.next_to(sol_panel.get_top(), DOWN, buff=0.20)

        work_panel = build_panel(6.2, 4.95, stroke=BORDER_SLATE)
        work_panel.move_to(RIGHT * 3.05 + DOWN * 0.22)

        self.play(
            mat.animate.scale(0.86).move_to(LEFT * 3.55 + UP * 0.78),
            FadeIn(sol_panel),
            FadeIn(sol_lbl),
            FadeIn(work_panel),
            run_time=1.4,
        )

        def place_found(tex_str: str, idx: int) -> MathTex:
            m = MathTex(tex_str, font_size=34, color=RESULT_GREEN)
            y_pos = sol_lbl.get_bottom()[1] - 0.34 - idx * 0.42
            m.move_to([sol_panel.get_center()[0], y_pos, 0])
            return m

        # From Row 3: z = 3
        r3_hl = mat.highlight_row(2, ACTIVE_ORANGE)
        t3 = Text("From the Third Row (Row 3)", font_size=22, weight=BOLD, color=ACTIVE_ORANGE)
        e3a = MathTex(r"0x + 0y + 1z = 3", font_size=36, color=WHITE_TEXT)
        e3b = MathTex(r"z = 3", font_size=44, color=RESULT_GREEN)
        b3 = SurroundingRectangle(e3b, color=RESULT_GREEN, buff=0.18)
        g3 = VGroup(t3, e3a, e3b).arrange(DOWN, buff=0.45).move_to(work_panel.get_center() + UP * 0.2)
        b3.move_to(e3b.get_center())

        self.play(Create(r3_hl), FadeIn(t3), run_time=1.0)
        self.play(Write(e3a), run_time=1.4)
        self.wait(1.6)
        self.play(Write(e3b), Create(b3), run_time=1.4)
        z_mob = place_found(r"z = 3", 0)
        self.play(FadeIn(z_mob, shift=LEFT * 0.3), run_time=1.1)
        self.wait(2.8)
        self.play(FadeOut(r3_hl), FadeOut(g3), FadeOut(b3), run_time=0.8)

        # From Row 2: -y + z = 1 => -y + 3 = 1 => y = 2
        r2_hl = mat.highlight_row(1, ACTIVE_ORANGE)
        t2 = Text("From the Second Row (Row 2), substitute z = 3", font_size=20, weight=BOLD, color=ACTIVE_ORANGE)
        e2a = MathTex(r"-y + z = 1", font_size=38, color=WHITE_TEXT)
        e2b = MathTex(r"-y + 3 = 1", font_size=38, color=PIVOT_CYAN)
        e2c = MathTex(r"-y = 1 - 3 = -2", font_size=36, color=WHITE_TEXT)
        e2d = MathTex(r"y = 2", font_size=44, color=RESULT_GREEN)
        g2 = VGroup(t2, e2a, e2b, e2c, e2d).arrange(DOWN, buff=0.33).move_to(work_panel.get_center())
        clamp_width(g2, 5.7)
        b2 = SurroundingRectangle(e2d, color=RESULT_GREEN, buff=0.16)

        self.play(Create(r2_hl), FadeIn(t2), run_time=1.0)
        self.play(Write(e2a), run_time=1.4)
        self.wait(1.4)
        self.play(FadeIn(e2b, shift=DOWN * 0.1), run_time=1.4)
        self.wait(1.6)
        self.play(FadeIn(e2c, shift=DOWN * 0.1), run_time=1.4)
        self.wait(1.4)
        self.play(Write(e2d), Create(b2), run_time=1.4)
        y_mob = place_found(r"y = 2", 1)
        self.play(FadeIn(y_mob, shift=LEFT * 0.3), run_time=1.1)
        self.wait(4.0)
        self.play(FadeOut(r2_hl), FadeOut(g2), FadeOut(b2), run_time=0.8)

        # From Row 1: x + y + z = 6 => x + 2 + 3 = 6 => x = 1
        r1_hl = mat.highlight_row(0, ACTIVE_ORANGE)
        t1 = Text("From the First Row (Row 1), substitute y = 2, z = 3", font_size=19, weight=BOLD, color=ACTIVE_ORANGE)
        e1a = MathTex(r"x + y + z = 6", font_size=38, color=WHITE_TEXT)
        e1b = MathTex(r"x + 2 + 3 = 6", font_size=38, color=PIVOT_CYAN)
        e1c = MathTex(r"x + 5 = 6", font_size=38, color=WHITE_TEXT)
        e1d = MathTex(r"x = 1", font_size=44, color=RESULT_GREEN)
        g1 = VGroup(t1, e1a, e1b, e1c, e1d).arrange(DOWN, buff=0.33).move_to(work_panel.get_center())
        clamp_width(g1, 5.7)
        b1 = SurroundingRectangle(e1d, color=RESULT_GREEN, buff=0.16)

        self.play(Create(r1_hl), FadeIn(t1), run_time=1.0)
        self.play(Write(e1a), run_time=1.4)
        self.wait(1.4)
        self.play(FadeIn(e1b, shift=DOWN * 0.1), run_time=1.4)
        self.wait(1.6)
        self.play(FadeIn(e1c, shift=DOWN * 0.1), run_time=1.4)
        self.wait(1.4)
        self.play(Write(e1d), Create(b1), run_time=1.4)
        x_mob = place_found(r"x = 1", 2)
        self.play(FadeIn(x_mob, shift=LEFT * 0.3), run_time=1.1)
        self.wait(4.2)
        self.play(FadeOut(r1_hl), FadeOut(g1), FadeOut(b1), run_time=0.8)

        # Fade out workspace into verification
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.9)

    # -----------------------------------------------------------------------
    # Final Solution, Verification & Conclusion (~30s)
    # -----------------------------------------------------------------------
    def verification_and_conclusion(self):
        header = make_topic_header("Final Solution and Verification")
        self.play(FadeIn(header), run_time=0.8)

        final_ans = MathTex(r"\boxed{x = 1,\quad y = 2,\quad z = 3}", font_size=46, color=RESULT_GREEN)
        final_ans.move_to(UP * 2.08)
        self.play(Write(final_ans), run_time=1.5)
        self.wait(1.0)

        ver_hdr = Text("Verify in all three original equations:", font_size=23, weight=BOLD, color=SOFT_TEXT)
        ver_hdr.move_to(UP * 1.18)
        self.play(FadeIn(ver_hdr), run_time=0.8)

        checks = [
            (r"x + y + z = 6", r"\longrightarrow\quad 1 + 2 + 3 = 6", r"6 = 6"),
            (r"2x + y + 3z = 13", r"\longrightarrow\quad 2(1) + 2 + 3(3) = 13", r"13 = 13"),
            (r"x + 2y + z = 8", r"\longrightarrow\quad 1 + 2(2) + 3 = 8", r"8 = 8"),
        ]
        ver_rows = VGroup()
        for orig, sub, ok in checks:
            m1 = MathTex(orig, font_size=32, color=WHITE_TEXT)
            m2 = MathTex(sub, font_size=32, color=PIVOT_CYAN)
            m3 = MathTex(ok, font_size=32, color=RESULT_GREEN)
            chk = vector_check(RESULT_GREEN, size=1.0)
            ver_rows.add(VGroup(m1, m2, m3, chk).arrange(RIGHT, buff=0.35))

        ver_rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        clamp_width(ver_rows, 11.8)
        ver_rows.move_to(DOWN * 0.25)

        for row in ver_rows:
            m1, m2, m3, chk = row
            self.play(FadeIn(m1), run_time=0.8)
            self.play(FadeIn(m2, shift=RIGHT * 0.15), run_time=1.2)
            self.play(FadeIn(m3), Create(chk), run_time=1.0)
            self.wait(1.1)

        self.wait(2.2)
        self.play(FadeOut(ver_hdr), FadeOut(ver_rows), run_time=0.8)

        sum_panel = build_panel(11.2, 3.35, stroke=PIVOT_CYAN)
        sum_panel.move_to(DOWN * 0.65)
        sum_hdr = Text("Gaussian Elimination Summary", font_size=28, weight=BOLD, color=PIVOT_CYAN)
        sum_list = VGroup(
            Text("1.  Convert the linear system into an augmented matrix.", font_size=22, color=WHITE_TEXT),
            Text("2.  Use pivots and elementary row operations to zero out entries below the diagonal.", font_size=21, color=WHITE_TEXT),
            Text("3.  Solve the resulting upper triangular system via back substitution and verify.", font_size=21, color=WHITE_TEXT),
        ).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        sum_grp = VGroup(sum_hdr, sum_list).arrange(DOWN, buff=0.42)
        clamp_width(sum_grp, 10.6)
        sum_grp.move_to(sum_panel.get_center())

        self.play(FadeIn(sum_panel), FadeIn(sum_hdr), run_time=1.0)
        self.play(FadeIn(sum_list, lag_ratio=0.3), run_time=2.6)
        self.wait(6.5)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.2)
