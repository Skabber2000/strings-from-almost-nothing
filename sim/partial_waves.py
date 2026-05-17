"""Partial-wave decomposition of residues — visualising unitarity.

At each pole s = n (level n), the residue R_n(t) is a polynomial in t of
degree ≤ n. Substitute t = (s/2)(cos θ - 1) (massless kinematics, fixed
s = n) and expand in Legendre polynomials P_J(cos θ):

    R_n(θ) = Σ_J c_{n,J} P_J(cos θ),   J = 0, 1, ..., n.

Unitarity requires c_{n,J} ≥ 0 for all n, J. We compute c_{n,J} numerically
for Veneziano's Pochhammer residue and for a deliberately perturbed residue,
showing the latter goes negative.
"""

from __future__ import annotations

import math
import os

import numpy as np
import matplotlib.pyplot as plt
from numpy.polynomial.legendre import legfit

from veneziano import residue_pochhammer

ALPHA_0 = 1.0
ALPHA_PRIME = 1.0


def project_legendre(residue_fn, n: int, n_samples: int = 200) -> np.ndarray:
    """Return [c_{n,0}, c_{n,1}, ..., c_{n,n}] for residue at level n."""
    s_n = (n - ALPHA_0) / ALPHA_PRIME      # = n - 1 in our units
    cos_theta = np.linspace(-0.999, 0.999, n_samples)
    # massless 2→2 kinematics: t = (s/2)(cos θ - 1)
    t = (s_n / 2.0) * (cos_theta - 1.0)
    y = residue_fn(n, t)
    coeffs = legfit(cos_theta, y, deg=n)
    return coeffs


def veneziano_residue(n, t):
    return residue_pochhammer(n, t)


def perturbed_residue(n, t):
    """Veneziano residue + a small admixture of a (t+0.5)^2 'bump'.

    This is a deliberate violation of minimal-zeros — it adds a non-integer
    zero. It will show up as negative Legendre coefficients.
    """
    base = residue_pochhammer(n, t)
    bump = 0.4 * (np.asarray(t) + 0.5) ** 2 * (-1.0) ** n
    return base + bump


def fig_partial_waves(out_dir: str) -> str:
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), dpi=140, sharey=True)

    levels = [1, 2, 3, 4, 5]
    bar_w = 0.16

    for ax, residue_fn, title in zip(
        axes,
        [veneziano_residue, perturbed_residue],
        ["Veneziano residue — all $c_{n,J} \\geq 0$",
         "Perturbed residue — unitarity broken"],
    ):
        for k, n in enumerate(levels):
            c = project_legendre(residue_fn, n)
            c = c / (np.max(np.abs(c)) + 1e-12)   # per-level normalisation
            J = np.arange(len(c))
            ax.bar(J + (k - 2) * bar_w, c, width=bar_w,
                   label=f"n = {n}", alpha=0.85)
        ax.axhline(0, color="#222", lw=0.6)
        ax.set_xlabel("partial wave $J$")
        ax.set_title(title)
        ax.grid(True, axis="y", color="#eee", lw=0.4)

    axes[0].set_ylabel("normalised $c_{n,J}$")
    axes[0].legend(frameon=False, fontsize=8, ncol=5, loc="upper right")
    for ax in axes:
        ax.set_facecolor("white")
    fig.patch.set_facecolor("white")
    fig.suptitle("Partial-wave projection of residues (unitarity ⇔ all bars ≥ 0)",
                 y=1.02, fontsize=11)
    fig.tight_layout()
    path = os.path.join(out_dir, "07_partial_waves.png")
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "figures")
    os.makedirs(out, exist_ok=True)
    # Smoke: report negativity counts
    for n in [1, 2, 3, 4, 5]:
        c_v = project_legendre(veneziano_residue, n)
        c_p = project_legendre(perturbed_residue, n)
        print(f"n={n}: Veneziano min(c)={c_v.min():+.3f}  Perturbed min(c)={c_p.min():+.3f}")
    print("wrote", fig_partial_waves(out))
