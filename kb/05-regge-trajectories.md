# 05 — Regge trajectories

## Definition

A **Regge trajectory** is a curve in the (mass², spin) plane along which a
family of particles lies. Plot $J$ (spin) on the vertical axis and $m^2$ on
the horizontal axis: hadrons fall on straight lines

$$
J \;=\; \alpha_0 \;+\; \alpha'\,m^2,
$$

with **universal slope** $\alpha' \approx 0.9\ \text{GeV}^{-2}$ across the
$\rho$, $f$, $\Delta$, and other meson and baryon trajectories — an
experimental fact from the 1960s that nobody had a microscopic explanation
for at the time.

## What it means physically

Linear, universal Regge slope is exactly what you get from a relativistic
rotating object with a *constant linear energy density* — a string with
tension $T$. The mass of the spinning string is

$$
m \;=\; T \cdot L, \qquad J \;=\; \tfrac{1}{2 \pi}\,T L^2,
\qquad \Rightarrow \qquad J \;=\; \tfrac{1}{2\pi T}\,m^2 \;=\; \alpha'\,m^2,
$$

so the slope $\alpha' = 1/(2\pi T)$ is set by the string tension and is the
*same* for every spinning mode. No QFT of point particles can naturally
produce this universality.

## In the Veneziano amplitude

The Veneziano formula has poles at $\alpha(s) = n$, i.e. $s = (n - \alpha_0)/\alpha'$.
At each pole the maximum spin exchanged is $J = n$. Plotting $J$ vs. $s$ gives
a straight line of slope $\alpha'$ — Veneziano *is* a linear Regge trajectory,
exact and built in.

## High-energy limit (Regge regime)

Fix $t < 0$ (so we are exchanging a momentum, not creating energy) and let
$s \to \infty$. Using Stirling for the Gamma functions in $V(s,t)$,

$$
V(s,t) \;\sim\; \Gamma(-\alpha(t))\,(-\alpha' s)^{\alpha(t)},
$$

i.e. the amplitude grows like $s^{\alpha(t)}$. This *is* the famous Regge
behaviour. The trajectory $\alpha(t)$ now plays the role of an "effective spin"
of a continuous exchange. Reggeon/Pomeron phenomenology in the strong
interactions was originally extracted by fitting this $s^{\alpha(t)}$ form to
data and reading off $\alpha(t)$.

## Why "minimal zeros" matters

The Pochhammer residue $(\alpha(t)+1)_n/n!$ has its $n$ zeros at
$\alpha(t) = -1, -2, \dots, -n$. These are *exactly* the values of $t$ at
which the partner trajectory has integer spin: the residue has the
**fewest possible zeros** consistent with positivity. Any extra zero would
necessarily drag a residue coefficient negative somewhere, violating
unitarity, or would force in a heavier higher-spin state, violating
"minimality". This is the heart of the uniqueness theorem.

## A useful picture

A particle of mass $m$ and spin $J$ on the leading trajectory is the
*ground state* of a string vibrating in the $J$-th rotational mode. Excited
modes at the same mass have lower spins — these are the subleading
trajectories, also straight lines, parallel to the leading one and shifted
down by integer amounts (the "daughter trajectories"). The fact that all of
these are spaced by exactly 1 unit of spin per unit of $\alpha' m^2$ is what
gives the open bosonic string spectrum its rigid lattice structure.
