"""Generate the canonical figures for the demo (light theme)."""

from __future__ import annotations

import os
import sys

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from veneziano import veneziano, residue_pochhammer  # noqa: E402
from virasoro_shapiro import virasoro_shapiro  # noqa: E402

plt.rcParams.update(
    {
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": "#222",
        "axes.labelcolor": "#222",
        "xtick.color": "#222",
        "ytick.color": "#222",
        "text.color": "#222",
        "font.size": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)

OUT = os.path.join(os.path.dirname(__file__), "figures")
os.makedirs(OUT, exist_ok=True)


def fig_veneziano_poles():
    s = np.linspace(-2.4, 4.4, 4001)
    v = veneziano(s, t=-0.7)
    v = np.clip(v, -10, 10)
    fig, ax = plt.subplots(figsize=(7, 3.6), dpi=140)
    ax.axhline(0, color="#bbb", lw=0.7)
    for n in range(-1, 5):
        ax.axvline(n, color="#E8611A", lw=0.6, ls=":", alpha=0.7)
    ax.plot(s, v, color="#1a1a2e", lw=1.4)
    ax.set_xlabel(r"$s$  (units $1/\alpha'$, with $\alpha_0=\alpha'=1$)")
    ax.set_ylabel(r"$V(s,\,t=-0.7)$  (clipped)")
    ax.set_title("Veneziano amplitude — poles on the integer lattice")
    ax.set_ylim(-10, 10)
    fig.tight_layout()
    path = os.path.join(OUT, "01_veneziano_poles.png")
    fig.savefig(path)
    plt.close(fig)
    return path


def fig_regge_trajectory():
    n = np.arange(0, 8)
    m2 = n - 1.0   # m_n^2 = n - 1 for alpha_0 = 1
    J = n.astype(float)
    fig, ax = plt.subplots(figsize=(6, 4), dpi=140)
    ax.plot(m2, J, "o-", color="#1a1a2e", lw=1.6, ms=7,
            mfc="#E8611A", mec="#1a1a2e")
    for nn, mm, JJ in zip(n, m2, J):
        ax.annotate(f"n={nn}", (mm, JJ), textcoords="offset points",
                    xytext=(6, -3), fontsize=9, color="#444")
    ax.set_xlabel(r"$m^2$  (units $1/\alpha'$)")
    ax.set_ylabel(r"$J_{\max}$")
    ax.set_title("Leading Regge trajectory:  $J = \\alpha_0 + \\alpha'\\,m^2$")
    ax.grid(True, color="#eee", lw=0.5)
    fig.tight_layout()
    path = os.path.join(OUT, "02_regge_trajectory.png")
    fig.savefig(path)
    plt.close(fig)
    return path


def fig_residue_zeros():
    fig, ax = plt.subplots(figsize=(7, 4), dpi=140)
    t_vals = np.linspace(-6.5, 1.5, 1200)
    colors = ["#1a1a2e", "#E8611A", "#0a8754", "#7a5dc7"]
    for n, c in zip([1, 2, 3, 4], colors):
        r = residue_pochhammer(n, t_vals)
        # normalize for visibility
        r = r / np.max(np.abs(r))
        ax.plot(t_vals, r, color=c, lw=1.4, label=f"residue at $s = {n - 1}$ (n={n})")
        # mark integer zeros
        zeros = -np.arange(1, n + 1)
        ax.scatter(zeros, np.zeros_like(zeros), color=c, s=24, zorder=4)
    ax.axhline(0, color="#bbb", lw=0.6)
    ax.set_xlabel("$t$  (units $1/\\alpha'$)")
    ax.set_ylabel("normalized residue")
    ax.set_title("Minimal-zeros structure: residue at level n has zeros at $t=-1,\\dots,-n$")
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    ax.grid(True, color="#eee", lw=0.5)
    fig.tight_layout()
    path = os.path.join(OUT, "03_residue_zeros.png")
    fig.savefig(path)
    plt.close(fig)
    return path


def fig_uv_softness():
    s = np.linspace(1.5, 60.0, 800)
    # avoid landing on a pole exactly
    s = s[np.abs(s - np.round(s)) > 0.05]
    v = np.abs(veneziano(s, t=-0.7))
    fig, ax = plt.subplots(figsize=(6.8, 4.0), dpi=140)
    ax.semilogy(s, v, color="#1a1a2e", lw=1.4, label=r"$|V(s,\,t=-0.7)|$ (Veneziano)")
    # Reference: power-law 1/s^2 (typical QFT)
    pow_ref = 1.0 / s ** 2
    ax.semilogy(s, pow_ref / pow_ref[0] * v[0], color="#E8611A", lw=1.2, ls="--",
                label=r"power-law $\sim 1/s^2$  (QFT-like)")
    ax.set_xlabel("$s$  (units $1/\\alpha'$)")
    ax.set_ylabel("amplitude magnitude (log scale)")
    ax.set_title("Ultra-soft UV: Veneziano dies faster than any power")
    ax.legend(frameon=False, fontsize=9)
    ax.grid(True, color="#eee", which="both", lw=0.4)
    fig.tight_layout()
    path = os.path.join(OUT, "04_uv_softness.png")
    fig.savefig(path)
    plt.close(fig)
    return path


def fig_vs_vs_veneziano():
    s = np.linspace(0.05, 11.9, 4000)
    s = s[np.abs(s - 4 * np.round(s / 4)) > 0.05]  # avoid VS poles at s=4k
    v_open = np.abs(veneziano(s, t=-0.7))
    v_closed = np.abs(virasoro_shapiro(s, t=-0.7))
    fig, ax = plt.subplots(figsize=(7, 4), dpi=140)
    ax.semilogy(s, v_open, color="#1a1a2e", lw=1.4, label="Veneziano (open string)")
    ax.semilogy(s, v_closed, color="#E8611A", lw=1.4, label="Virasoro–Shapiro (closed)")
    ax.set_xlabel("$s$")
    ax.set_ylabel("|amplitude|")
    ax.set_title("The only two solutions: Veneziano and Virasoro–Shapiro")
    ax.legend(frameon=False, fontsize=9)
    ax.grid(True, color="#eee", which="both", lw=0.4)
    fig.tight_layout()
    path = os.path.join(OUT, "05_two_solutions.png")
    fig.savefig(path)
    plt.close(fig)
    return path


if __name__ == "__main__":
    for fn in (fig_veneziano_poles, fig_regge_trajectory, fig_residue_zeros,
               fig_uv_softness, fig_vs_vs_veneziano):
        print("wrote", fn())
