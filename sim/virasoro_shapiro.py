"""Virasoro-Shapiro amplitude (massless / supersymmetric form with s+t+u=0)."""

from __future__ import annotations

import numpy as np
from scipy.special import loggamma

ALPHA_PRIME = 1.0


def virasoro_shapiro(s, t):
    """A_VS(s,t,u) = -Gamma(-s/4) Gamma(-t/4) Gamma(-u/4) /
                     [Gamma(1+s/4) Gamma(1+t/4) Gamma(1+u/4)]
    in units alpha' = 1, with s + t + u = 0.
    """
    u = -np.asarray(s) - np.asarray(t)
    a, b, c = -np.asarray(s) / 4.0, -np.asarray(t) / 4.0, -u / 4.0
    lg = (
        loggamma(a + 0j) + loggamma(b + 0j) + loggamma(c + 0j)
        - loggamma(1 - a + 0j) - loggamma(1 - b + 0j) - loggamma(1 - c + 0j)
    )
    return -np.exp(lg).real


if __name__ == "__main__":
    s = np.linspace(0.1, 12.0, 500)
    t = -0.5
    vals = virasoro_shapiro(s, t)
    print("VS sample at s=1, t=-0.5:", float(virasoro_shapiro(1.0, -0.5)))
    print("VS samples finite:", np.isfinite(vals).sum(), "/", vals.size)
