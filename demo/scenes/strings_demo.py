"""Manim scene: Strings From Almost Nothing — 10-beat explainer.

Render preview:
    manim -ql demo/scenes/strings_demo.py StringsDemo
Final 1080p:
    manim -qh demo/scenes/strings_demo.py StringsDemo

Light theme (white background, dark ink) per project default.
Each beat is split into its own internal section so the assembly script
can splice narration of the right length into each.
"""

from __future__ import annotations

import os
from pathlib import Path

import numpy as np
from manim import (
    BLACK,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
    WHITE,
    Arrow,
    Axes,
    Circle,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    ImageMobject,
    Line,
    MathTex,
    ParametricFunction,
    Rectangle,
    Scene,
    Text,
    Transform,
    VGroup,
    Write,
    config,
    rate_functions,
)

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = PROJECT_ROOT / "sim" / "figures"

# Brand-ish palette (matches sim/figures.py)
INK = "#1a1a2e"
ACCENT = "#E8611A"
GREEN = "#0a8754"
PURPLE = "#7a5dc7"
MUTED = "#888888"

# Light theme — set globally for this scene file
config.background_color = WHITE


def labeled_text(s: str, color: str = INK, size: int = 32) -> Text:
    return Text(s, color=color, font_size=size, font="Helvetica")


def beat_caption(text: str) -> Text:
    """Bottom-of-frame caption."""
    cap = labeled_text(text, color=INK, size=22)
    cap.to_edge(DOWN, buff=0.35)
    return cap


class StringsDemo(Scene):
    def construct(self):
        self.camera.background_color = WHITE
        self.beat_1_cold_open()
        self.beat_2_setup()
        self.beat_3_unitarity()
        self.beat_4_lorentz()
        self.beat_5_uv_softness()
        self.beat_6_minimal_zeros()
        self.beat_7_funnel()
        self.beat_8_veneziano()
        self.beat_9_strings_emerge()
        self.beat_10_close()

    # ------------------------------------------------------------------ 1
    def beat_1_cold_open(self):
        title = labeled_text("STRINGS FROM ALMOST NOTHING", color=INK, size=48)
        subtitle = labeled_text(
            "Cheung · Hillman · Remmen   ·   2024 – 2026",
            color=MUTED, size=22,
        )
        subtitle.next_to(title, DOWN, buff=0.35)
        # vibrating string loop
        loop = ParametricFunction(
            lambda u: np.array([np.cos(u), 0.35 * np.sin(2 * u), 0.0]),
            t_range=[0, 2 * np.pi],
            color=ACCENT,
            stroke_width=4,
        ).scale(1.2).to_edge(UP, buff=1.6)
        self.play(Create(loop), run_time=1.4)
        self.play(FadeIn(title), FadeIn(subtitle), run_time=1.2)
        self.wait(1.6)
        self.play(FadeOut(loop), FadeOut(title), FadeOut(subtitle))

    # ------------------------------------------------------------------ 2
    def beat_2_setup(self):
        # 2-into-2 schematic
        left_in = VGroup(
            Arrow(start=[-5, 1.2, 0], end=[-1, 0.5, 0], color=INK, buff=0),
            Arrow(start=[-5, -1.2, 0], end=[-1, -0.5, 0], color=INK, buff=0),
        )
        right_out = VGroup(
            Arrow(start=[1, 0.5, 0], end=[5, 1.2, 0], color=INK, buff=0),
            Arrow(start=[1, -0.5, 0], end=[5, -1.2, 0], color=INK, buff=0),
        )
        blob = Circle(radius=0.6, color=ACCENT, fill_opacity=0.18,
                      stroke_color=ACCENT)
        title = labeled_text("Two in, two out", size=30).to_edge(UP, buff=0.6)

        st = MathTex("A(s, t)", color=INK).scale(1.1).next_to(blob, DOWN, buff=0.8)

        self.play(FadeIn(title))
        self.play(Create(left_in), Create(blob), Create(right_out), run_time=1.8)
        self.play(Write(st), run_time=0.9)
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in [title, left_in, right_out, blob, st]])

    # ------------------------------------------------------------------ 3
    def beat_3_unitarity(self):
        title = labeled_text("Assumption 1 — Unitarity", color=INK, size=34)
        title.to_edge(UP, buff=0.8)
        eq = MathTex(r"\sum_{\text{outcomes}}\ \mathbb{P} \;=\; 1",
                     color=INK).scale(1.3)
        eq2 = MathTex(r"c_{n,J}\ \geq\ 0", color=ACCENT).scale(1.3)
        eq2.next_to(eq, DOWN, buff=0.7)
        cap = beat_caption("Probabilities sum to one.  Partial-wave residues are non-negative.")
        self.play(FadeIn(title))
        self.play(Write(eq), run_time=1.3)
        self.play(Write(eq2), run_time=1.1)
        self.play(FadeIn(cap))
        self.wait(1.6)
        self.play(*[FadeOut(m) for m in [title, eq, eq2, cap]])

    # ------------------------------------------------------------------ 4
    def beat_4_lorentz(self):
        title = labeled_text("Assumption 2 — Lorentz invariance", color=INK, size=34)
        title.to_edge(UP, buff=0.8)
        eq = MathTex(r"A(s, t)\ \text{depends only on Lorentz scalars}",
                     color=INK).scale(0.95)
        cap = beat_caption("Same answer in every inertial frame.")
        self.play(FadeIn(title))
        self.play(Write(eq))
        self.play(FadeIn(cap))
        self.wait(1.6)
        self.play(*[FadeOut(m) for m in [title, eq, cap]])

    # ------------------------------------------------------------------ 5
    def beat_5_uv_softness(self):
        title = labeled_text("Assumption 3 — ultra-soft UV", color=INK, size=34)
        title.to_edge(UP, buff=0.5)
        img = ImageMobject(str(FIG_DIR / "04_uv_softness.png")).scale(0.95)
        img.next_to(title, DOWN, buff=0.3)
        cap = beat_caption("Faster than any power of energy.")
        self.play(FadeIn(title))
        self.play(FadeIn(img), run_time=1.2)
        self.play(FadeIn(cap))
        self.wait(2.0)
        self.play(*[FadeOut(m) for m in [title, img, cap]])

    # ------------------------------------------------------------------ 6
    def beat_6_minimal_zeros(self):
        title = labeled_text("Assumption 4 — minimal zeros", color=INK, size=34)
        title.to_edge(UP, buff=0.5)
        img = ImageMobject(str(FIG_DIR / "03_residue_zeros.png")).scale(0.95)
        img.next_to(title, DOWN, buff=0.3)
        cap = beat_caption("Residue at level n vanishes at exactly n integer points — no more.")
        self.play(FadeIn(title))
        self.play(FadeIn(img), run_time=1.2)
        self.play(FadeIn(cap))
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in [title, img, cap]])

    # ------------------------------------------------------------------ 7
    def beat_7_funnel(self):
        title = labeled_text("Four filters", color=INK, size=34).to_edge(UP, buff=0.6)
        filters = VGroup()
        labels_text = ["Unitarity", "Lorentz", "UV softness", "Minimal zeros"]
        labels_colors = [INK, INK, GREEN, ACCENT]
        for i, (lbl, c) in enumerate(zip(labels_text, labels_colors)):
            r = Rectangle(width=5.0 - i * 0.9, height=0.55,
                          color=c, fill_opacity=0.18, stroke_color=c)
            r.shift(DOWN * (i * 0.7))
            t = labeled_text(lbl, color=c, size=22).move_to(r.get_center())
            filters.add(VGroup(r, t))
        filters.move_to(ORIGIN).shift(DOWN * 0.2)
        result = labeled_text("→  Veneziano  +  Virasoro–Shapiro", color=ACCENT, size=28)
        result.next_to(filters, DOWN, buff=0.5)

        self.play(FadeIn(title))
        for f in filters:
            self.play(FadeIn(f), run_time=0.45)
        self.play(Write(result), run_time=1.2)
        self.wait(1.8)
        self.play(*[FadeOut(m) for m in [title, filters, result]])

    # ------------------------------------------------------------------ 8
    def beat_8_veneziano(self):
        title = labeled_text("The unique answer", color=INK, size=34).to_edge(UP, buff=0.5)
        eq = MathTex(
            r"V(s, t) \;=\; -\,\frac{\Gamma(-\alpha(s))\,\Gamma(-\alpha(t))}"
            r"{\Gamma(-\alpha(s) - \alpha(t))}",
            color=INK,
        ).scale(1.0)
        eq.next_to(title, DOWN, buff=0.5)
        img = ImageMobject(str(FIG_DIR / "01_veneziano_poles.png")).scale(0.78)
        img.next_to(eq, DOWN, buff=0.35)
        cap = beat_caption("Veneziano 1968 — written for hadrons, rediscovered for nature.")
        self.play(FadeIn(title))
        self.play(Write(eq), run_time=1.6)
        self.play(FadeIn(img), run_time=1.0)
        self.play(FadeIn(cap))
        self.wait(2.0)
        self.play(*[FadeOut(m) for m in [title, eq, img, cap]])

    # ------------------------------------------------------------------ 9
    def beat_9_strings_emerge(self):
        title = labeled_text("Each pole is a string mode", color=INK, size=32)
        title.to_edge(UP, buff=0.5)
        img = ImageMobject(str(FIG_DIR / "02_regge_trajectory.png")).scale(1.0)
        img.next_to(title, DOWN, buff=0.3)
        cap = beat_caption("Spin J grows linearly with mass² — the signature of a rotating string.")
        self.play(FadeIn(title))
        self.play(FadeIn(img), run_time=1.2)
        self.play(FadeIn(cap))
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in [title, img, cap]])

    # ------------------------------------------------------------------ 10
    def beat_10_close(self):
        title = labeled_text("STRINGS FROM ALMOST NOTHING",
                             color=INK, size=42)
        line1 = labeled_text("Cheung · Hillman · Remmen", color=MUTED, size=22)
        line2 = labeled_text("Phys. Rev. Lett. (2024, 2026)   ·   arXiv:2406.02665",
                             color=MUTED, size=18)
        line3 = labeled_text("github.com/Skabber2000/strings-from-almost-nothing",
                             color=ACCENT, size=20)
        block = VGroup(title, line1, line2, line3).arrange(DOWN, buff=0.35)
        block.move_to(ORIGIN)
        self.play(FadeIn(block), run_time=1.2)
        self.wait(2.5)
        self.play(FadeOut(block))
