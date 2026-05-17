"""Coon amplitude — the one-parameter near-miss to Veneziano.

A_q(s,t) is a q-deformation that satisfies unitarity, crossing, and analyticity
for 0 < q ≤ 1. At q = 1 it reduces to Veneziano. For q < 1 the high-energy
fall-off degrades from exponential to power-law — i.e. it FAILS the ultra-soft
UV assumption — and the pole locations accumulate at a finite mass²
(σ = log q⁻¹ / (1 - q)), spoiling the linear Regge trajectory.

This module evaluates A_q numerically (truncated infinite product) and
generates a side-by-side comparison demonstrating *why* the ultra-soft UV
assumption is load-bearing. Drop it → Coon (and an entire 3-parameter family)
walks back in.
"""

from __future__ import annotations

import math
import os

import numpy as np
import matplotlib.pyplot as plt

from veneziano import veneziano

ALPHA_PRIME = 1.0


def _coon_log_amplitude(s: float, t: float, q: float, nmax: int = 400) -> complex:
    """Return log A_q(s,t) via truncated product representation.

    The Coon amplitude can be written (Coon 1969, Romans 1989) as

        A_q(s,t) = (q - 1)^{1 - a(s) - a(t)} *
                   prod_{n=0}^∞ [1 - q^{n + 1 - a(s) - a(t)}] /
                                ([1 - q^{n + 1 - a(s)}][1 - q^{n + 1 - a(t)}])

    with a(s) = 1 + s. At q→1 it limits to -B(-a(s), -a(t)) = Veneziano.
    """
    a_s = 1.0 + s
    a_t = 1.0 + t

    if q >= 1.0 - 1e-12:
        # Defer to Veneziano in the q→1 limit
        return complex(np.log(np.abs(veneziano(s, t))) + 0j)

    log_pref = (1.0 - a_s - a_t) * math.log(abs(1.0 - q) + 1e-30)
    n = np.arange(nmax)
    num = 1.0 - q ** (n + 1.0 - a_s - a_t)
    den_s = 1.0 - q ** (n + 1.0 - a_s)
    den_t = 1.0 - q ** (n + 1.0 - a_t)
    # avoid log(0) near poles
    eps = 1e-30
    return complex(
        log_pref
        + np.sum(np.log(np.abs(num) + eps))
        - np.sum(np.log(np.abs(den_s) + eps))
        - np.sum(np.log(np.abs(den_t) + eps))
    )


def coon_amplitude(s_arr, t: float, q: float) -> np.ndarray:
    s_arr = np.atleast_1d(np.asarray(s_arr, dtype=float))
    out = np.empty_like(s_arr)
    for i, s in enumerate(s_arr):
        out[i] = np.exp(_coon_log_amplitude(float(s), t, q).real)
    return out


def fig_coon_vs_veneziano(out_dir: str) -> str:
    """High-energy fall-off comparison: Veneziano vs Coon at several q."""
    s = np.linspace(2.3, 30.0, 600)
    s = s[np.abs(s - np.round(s)) > 0.06]  # skip near poles
    t = -0.7

    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=140)

    v_ven = np.abs(veneziano(s, t=t))
    ax.semilogy(s, v_ven, color="#1a1a2e", lw=1.8,
                label="Veneziano  (q = 1, exponential)")

    for q, color in zip([0.95, 0.7, 0.4], ["#E8611A", "#0a8754", "#7a5dc7"]):
        v_q = coon_amplitude(s, t=t, q=q)
        # normalise at s=3 for visual comparison
        norm = v_ven[np.argmin(np.abs(s - 3.0))] / v_q[np.argmin(np.abs(s - 3.0))]
        ax.semilogy(s, v_q * norm, color=color, lw=1.3, ls="--",
                    label=f"Coon  q = {q}  (power-law UV)")

    ax.set_xlabel("$s$  (units $1/\\alpha'$)")
    ax.set_ylabel("|amplitude|  (log scale, normalised at $s=3$)")
    ax.set_title("Why minimal-zeros / ultra-soft UV matters: drop it → Coon family walks in")
    ax.legend(frameon=False, fontsize=9, loc="lower left")
    ax.grid(True, color="#eee", which="both", lw=0.4)
    ax.set_facecolor("white")
    fig.patch.set_facecolor("white")
    fig.tight_layout()
    path = os.path.join(out_dir, "06_coon_vs_veneziano.png")
    fig.savefig(path)
    plt.close(fig)
    return path


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "figures")
    os.makedirs(out, exist_ok=True)
    print("Smoke test:")
    print("  A_q(s=3.5, t=-0.7, q=0.95) =", float(coon_amplitude(3.5, -0.7, 0.95)[0]))
    print("  A_q(s=3.5, t=-0.7, q=0.40) =", float(coon_amplitude(3.5, -0.7, 0.40)[0]))
    print("wrote", fig_coon_vs_veneziano(out))
