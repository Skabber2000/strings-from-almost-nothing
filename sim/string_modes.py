"""Vibrating-string modes for the demo (mp4 / gif).

A relativistic open string of length L vibrating in mode n has

    y_n(x, t) = A_n * sin(n π x / L) * cos(ω_n t),

with ω_n ∝ n. In the static-gauge picture the mode-n excitation carries spin
J = n and mass² ∝ n, so n=1 is the photon-like state, n=2 the spin-2 state
(graviton-like in the closed string), and so on — together they trace out the
Regge trajectory J = α' m².

This script renders modes n = 1..5 side-by-side as an mp4 used in scene 9.
Falls back to per-frame PNG sequence if ffmpeg is not available.
"""

from __future__ import annotations

import os
import shutil

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, FFMpegWriter, PillowWriter

L = 1.0
NMODES = 5
COLORS = ["#1a1a2e", "#E8611A", "#0a8754", "#7a5dc7", "#b3331f"]


def setup_axes(ax, n: int):
    ax.set_xlim(0, L)
    ax.set_ylim(-0.55, 0.55)
    ax.set_facecolor("white")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#888")
    ax.spines["bottom"].set_color("#888")
    ax.set_title(f"mode n = {n}    (J = {n}, $m^2 = {n - 1}$)",
                 fontsize=10, color="#222")


def make_animation(out_path: str, n_frames: int = 240, fps: int = 30) -> str:
    fig, axes = plt.subplots(1, NMODES, figsize=(13, 2.6), dpi=130)
    fig.patch.set_facecolor("white")
    x = np.linspace(0, L, 400)

    lines = []
    pivots = []
    for k, ax in enumerate(axes):
        n = k + 1
        setup_axes(ax, n)
        (ln,) = ax.plot([], [], color=COLORS[k], lw=2.2)
        (pv,) = ax.plot([0, L], [0, 0], "o", color="#222", ms=5)
        lines.append(ln)
        pivots.append(pv)

    fig.suptitle("Open-string vibrational modes — each mode is one state on the Regge trajectory",
                 fontsize=11, color="#222", y=1.04)

    def init():
        for ln in lines:
            ln.set_data([], [])
        return lines + pivots

    def update(frame):
        t = 2 * np.pi * frame / n_frames
        for k, ln in enumerate(lines):
            n = k + 1
            amplitude = 0.4 / n            # higher modes drawn slightly smaller
            y = amplitude * np.sin(n * np.pi * x / L) * np.cos(n * t)
            ln.set_data(x, y)
        return lines + pivots

    anim = FuncAnimation(fig, update, frames=n_frames, init_func=init,
                         blit=True, interval=1000 / fps)

    if shutil.which("ffmpeg"):
        writer = FFMpegWriter(fps=fps, bitrate=2400, codec="libx264",
                              extra_args=["-pix_fmt", "yuv420p"])
        anim.save(out_path, writer=writer)
        plt.close(fig)
        return out_path
    # fallback: animated gif
    gif_path = out_path.rsplit(".", 1)[0] + ".gif"
    anim.save(gif_path, writer=PillowWriter(fps=fps))
    plt.close(fig)
    return gif_path


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "figures", "string_modes.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    written = make_animation(out)
    print("wrote", written)
