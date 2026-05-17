"""Veneziano amplitude.

V(s,t) = -B(-alpha(s), -alpha(t)) = -Gamma(-as) Gamma(-at) / Gamma(-as-at)
with alpha(s) = alpha_0 + alpha_prime * s.

We work in units where alpha_prime = 1 and alpha_0 = 1 (open bosonic string),
so alpha(s) = 1 + s and poles sit at s = -1, 0, 1, 2, ... — i.e. the level-n
state has m_n^2 = n - 1 (the n=0 state is the tachyon).
"""

from __future__ import annotations

import math

import numpy as np
from scipy.special import gamma, loggamma

ALPHA_0 = 1.0
ALPHA_PRIME = 1.0


def regge(s: np.ndarray | float) -> np.ndarray | float:
    return ALPHA_0 + ALPHA_PRIME * np.asarray(s)


def veneziano(s, t, *, log: bool = False):
    """Veneziano single-channel amplitude V(s,t).

    Uses log-Gamma to stay numerically stable away from the poles. Near the
    poles returns ``np.inf`` with the correct sign — that's fine for plotting.
    """
    a_s = regge(s)
    a_t = regge(t)
    # -B(-a_s, -a_t) = -Gamma(-a_s) Gamma(-a_t) / Gamma(-a_s - a_t)
    sign = -1.0
    lg = (
        loggamma(-a_s + 0j)
        + loggamma(-a_t + 0j)
        - loggamma(-a_s - a_t + 0j)
    )
    val = sign * np.exp(lg)
    return val.real if not log else lg


def residue_pochhammer(n: int, t: np.ndarray | float) -> np.ndarray | float:
    """Residue at the n-th s-pole as a Pochhammer polynomial in t.

    Res_{a(s)=n} V(s,t) = (a(t)+1)_n / n!
    """
    a_t = np.asarray(regge(t), dtype=float)
    out = np.ones_like(a_t)
    for k in range(1, n + 1):
        out *= a_t + k
    return out / math.factorial(n)


def regge_high_energy(s: np.ndarray | float, t: float) -> np.ndarray | float:
    """High-energy fixed-t Regge behaviour: V ~ Gamma(-a(t)) * (-a' s)^{a(t)}."""
    a_t = regge(t)
    return gamma(-a_t) * (-ALPHA_PRIME * np.asarray(s) + 0j) ** a_t


if __name__ == "__main__":
    # Smoke test: confirm the poles in s at integer alpha(s).
    s_vals = np.linspace(-2.4, 4.4, 1001)
    v = veneziano(s_vals, t=-0.7)
    print("V(s,t=-0.7) finite samples:", np.isfinite(v).sum(), "/", v.size)

    # Residue at n=2, evaluated at t=-3 (where a(t)=-2, expect zero in (a_t+1)(a_t+2)/2)
    r = residue_pochhammer(2, t=-3.0)
    print("Residue n=2 at t=-3 (expect 0):", float(r))

    # Regge limit ratio at fixed t, large s
    s_big = np.array([20.0, 50.0, 100.0])
    ratio = veneziano(s_big, t=-0.7) / regge_high_energy(s_big, t=-0.7).real
    print("Regge-limit V/asymptote at s=20,50,100:", ratio)
