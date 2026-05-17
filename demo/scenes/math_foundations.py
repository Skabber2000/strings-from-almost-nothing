"""Three focused Manim scenes for the math-heavy beats.

Tuned to match narration durations (no stretching downstream):
    FourAssumptions      ≈ 49 s   ← beat 06_four_assumptions narration
    FunnelToVeneziano    ≈ 34 s   ← beat 07_funnel
    ReggeAndStrings      ≈ 45 s   ← beat 08_strings_emerge

Light theme (white bg, dark ink). Uses Text() with Unicode math symbols —
brew dvisvgm can't find MacTeX's texmf, so MathTex is out, and Unicode also
renders much faster.

Render at 1080p:
    python -m manim -qh --disable_caching demo/scenes/math_foundations.py \\
        FourAssumptions FunnelToVeneziano ReggeAndStrings
"""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN, LEFT, ORIGIN, RIGHT, UP, WHITE,
    Create, Dot, FadeIn, FadeOut,
    Line, Polygon, Rectangle,
    Scene, Text, VGroup, Write,
    config,
)

config.background_color = WHITE
config.frame_rate = 30

INK     = "#1a1a2e"
ACCENT  = "#E8611A"
GREEN   = "#0a8754"
PURPLE  = "#7a5dc7"
MUTED   = "#888888"

GAMMA   = "Γ"
ALPHA   = "α"
PRIME   = "′"
GE      = "≥"
RARROW  = "→"
DARROW  = "⇒"
MIDDOT  = "·"


def heading(s: str, size: int = 38) -> Text:
    return Text(s, color=INK, font_size=size, font="Helvetica", weight="BOLD")


def caption(s: str, size: int = 22) -> Text:
    return Text(s, color=INK, font_size=size, font="Helvetica")


def formula(s: str, size: int = 30, color: str = INK) -> Text:
    return Text(s, color=color, font_size=size, font="Helvetica", slant="ITALIC")


# =========================================================================
# Beat 06_four_assumptions — ≈49 s. Reveal the 4 conditions, each gets a
# dwell beat where the narration lingers on its content.
# =========================================================================
class FourAssumptions(Scene):
    def construct(self):
        title = heading("Four Assumptions")
        title.to_edge(UP, buff=0.55)
        self.play(Write(title), run_time=1.2)
        self.wait(0.5)

        rows = [
            ("1  ·  Unitarity",
             f"S†S = 1     {DARROW}     c(n, J)  {GE}  0",
             "Probabilities sum to one",
             INK),
            ("2  ·  Lorentz invariance",
             f"A = A(s, t),     A(s, t) = A(t, s)",
             "Same physics in every frame",
             INK),
            ("3  ·  Ultra-soft UV",
             f"|A(s,t)|  <  exp(-c|s|ᵖ),    c, p > 0",
             "Faster than any power at high energy",
             GREEN),
            ("4  ·  Minimal residue zeros",
             f"Res(s=n) A  ∝  ({ALPHA}(t)+1)·...·({ALPHA}(t)+n)",
             "Simplest polynomial — no ornament",
             ACCENT),
        ]

        elements = VGroup()
        y_top = 2.5
        # Per-row: tag fade-in 0.9s, formula write 1.2s, sub fade 0.5s, dwell 7.5s
        # Total per row ~10.1s × 4 = 40.4s + opening title (1.7) + closing 3s = 45s
        for i, (label, eq_str, sub_str, color) in enumerate(rows):
            tag = caption(label, size=26)
            tag.set_color(color)
            tag.to_edge(LEFT, buff=1.0).shift(UP * (y_top - i * 1.4))

            eq = formula(eq_str, size=28)
            eq.next_to(tag, RIGHT, buff=0.55)

            sub = caption(sub_str, size=18).set_color(MUTED)
            sub.next_to(tag, DOWN, buff=0.10).align_to(tag, LEFT)

            rule = Line(
                start=tag.get_left() + LEFT * 0.2,
                end=[6.5, tag.get_y() - 0.65, 0],
                color="#dddddd", stroke_width=1,
            )

            elements.add(VGroup(tag, eq, sub, rule))
            self.play(FadeIn(tag, shift=RIGHT * 0.2),
                      Write(eq), run_time=1.3)
            self.play(FadeIn(sub), Create(rule), run_time=0.7)
            self.wait(8.5)   # dwell so narration can catch up

        self.wait(4.5)
        self.play(FadeOut(elements), FadeOut(title), run_time=1.5)


# =========================================================================
# Beat 07_funnel — ≈34 s. Funnel narrows + Veneziano reveal + dwell.
# =========================================================================
class FunnelToVeneziano(Scene):
    def construct(self):
        title = heading("The Solution Space Collapses")
        title.to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=1.4)
        self.wait(0.6)

        filters_grp = VGroup()
        labels = [(INK, "Unitarity"), (INK, "Lorentz"),
                  (GREEN, "UV soft"), (ACCENT, "Minimal zeros")]
        for i, (c, lbl) in enumerate(labels):
            w = 5.5 - i * 0.95
            rect = Rectangle(width=w, height=0.55,
                             stroke_color=c, fill_color=c, fill_opacity=0.15,
                             stroke_width=2)
            rect.shift(DOWN * (i * 0.7 - 0.3))
            t = caption(lbl, size=20).set_color(c).move_to(rect.get_center())
            filters_grp.add(VGroup(rect, t))
        filters_grp.move_to(ORIGIN).shift(UP * 0.3)

        rng = np.random.default_rng(7)
        particles = VGroup()
        for _ in range(60):
            x = rng.uniform(-3.5, 3.5)
            d = Dot(point=[x, 3.3, 0], color="#aaaaaa", radius=0.05)
            particles.add(d)

        self.play(FadeIn(particles), run_time=0.8)
        for f in filters_grp:
            self.play(FadeIn(f), run_time=0.75)
        self.wait(0.6)

        # Drain animation — slower
        survivor = Dot(point=[0, 3.3, 0], color=ACCENT, radius=0.10)
        self.add(survivor)
        self.play(particles.animate.shift(DOWN * 7).set_opacity(0.0),
                  survivor.animate.shift(DOWN * 5.5),
                  run_time=4.0)
        self.wait(1.0)

        formula1 = formula(
            f"V(s, t)  =  -  {GAMMA}(-{ALPHA}(s)) {MIDDOT} {GAMMA}(-{ALPHA}(t))  /  {GAMMA}(-{ALPHA}(s) - {ALPHA}(t))",
            size=26,
        )
        formula1.to_edge(DOWN, buff=1.6)
        sub = caption("Veneziano, 1968 — the only solution that fits", size=22)
        sub.set_color(MUTED).next_to(formula1, DOWN, buff=0.3)

        self.play(Write(formula1), run_time=2.5)
        self.play(FadeIn(sub), run_time=0.8)
        self.wait(17.5)   # long dwell — let the narrator unpack the formula

        self.play(*[FadeOut(m) for m in [title, filters_grp, survivor,
                                          formula1, sub]], run_time=1.5)


# =========================================================================
# Beat 08_strings_emerge — ≈45 s. Regge ladder builds + string modes appear.
# =========================================================================
class ReggeAndStrings(Scene):
    def construct(self):
        title = heading("Each Pole is a String Mode")
        title.to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=1.4)
        self.wait(0.5)

        x_left, x_right = -4.8, 4.8
        y_low, y_high = -2.2, 2.2
        axes = VGroup(
            Line([x_left, y_low, 0], [x_right, y_low, 0], color=INK, stroke_width=2),
            Line([x_left, y_low, 0], [x_left, y_high, 0], color=INK, stroke_width=2),
        )
        x_label = caption(f"m²  {RARROW}", size=22).next_to(axes[0], RIGHT, buff=0.15)
        y_label = caption("J", size=28).rotate(np.pi / 2).next_to(axes[1], LEFT, buff=0.15)
        x_label.shift(UP * 0.1)
        self.play(Create(axes), FadeIn(x_label), FadeIn(y_label), run_time=1.4)
        self.wait(0.5)

        slope = 0.55
        pts = []
        for n in range(7):
            x = x_left + 1.0 + n * 0.95
            y = y_low + 0.5 + n * slope
            pt = Dot([x, y, 0], color=ACCENT, radius=0.11)
            lbl = caption(f"n={n}", size=18).set_color(MUTED).next_to(pt, UP, buff=0.05)
            pts.append((pt, lbl))
            self.play(FadeIn(pt), FadeIn(lbl), run_time=0.45)

        self.wait(0.6)
        first_pt = pts[0][0].get_center()
        last_pt = pts[-1][0].get_center()
        line = Line(first_pt + LEFT * 0.4 + DOWN * 0.22,
                    last_pt + RIGHT * 0.4 + UP * 0.22,
                    color=INK, stroke_width=2.5)
        self.play(Create(line), run_time=2.5)
        self.wait(1.5)

        eq = formula(f"J  =  {ALPHA}₀  +  {ALPHA}{PRIME}{MIDDOT} m²", size=30)
        eq.to_edge(DOWN, buff=1.4)
        cap = caption("Straight Regge line — the signature of a rotating string",
                      size=22).set_color(MUTED).next_to(eq, DOWN, buff=0.25)
        self.play(Write(eq), run_time=1.6)
        self.play(FadeIn(cap), run_time=0.7)
        self.wait(2.5)

        # Strings appearing one by one — slow
        strings_grp = VGroup()
        for i in range(5):
            pt, _ = pts[i]
            n_mode = i + 1
            x0 = pt.get_x()
            y0 = pt.get_y()
            seg = []
            for k in range(40):
                u = k / 39.0
                xs = x0 - 0.25 + 0.5 * u
                ys = y0 + 0.35 + 0.07 * np.sin(n_mode * np.pi * u)
                seg.append([xs, ys, 0])
            poly = Polygon(*seg, color=ACCENT, stroke_width=2, fill_opacity=0)
            strings_grp.add(poly)
            self.play(FadeIn(poly), run_time=1.0)

        self.wait(20.0)

        outs = [title, axes, x_label, y_label, line, eq, cap, strings_grp]
        outs += [m for (a, b) in pts for m in (a, b)]
        self.play(*[FadeOut(m) for m in outs], run_time=1.5)
