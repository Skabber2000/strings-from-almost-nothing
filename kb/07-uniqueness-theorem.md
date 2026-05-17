# 07 — Why the four assumptions uniquely give Veneziano + Virasoro–Shapiro

A reader-friendly sketch of the [CHR24] / *Strings From Almost Nothing* (2026)
uniqueness argument. For the full proof, see arXiv:2406.02665.

## Setup

We want the most general meromorphic function $A(s,t)$ in two complex variables
that is:

1. **Crossing-symmetric** in $(s,t)$ (or fully in $s,t,u$).
2. Has only **simple poles** in $s$ at locations $s = s_n$ with $s_n \to \infty$.
3. Has **polynomial residues** in $t$ at every $s$-pole, with non-negative
   Legendre coefficients (**unitarity**).
4. Falls off **faster than any power** of $s$ at fixed scattering angle
   (**ultra-soft UV**).
5. Residues have the **minimum number of zeros in $t$** consistent with 1–4.

## Step 1 — Pole locations are equally spaced

Crossing symmetry forces the pole locations $\{s_n\}$ in $s$ to coincide with
the pole locations $\{t_n\}$ in $t$. Ultra-soft UV behaviour requires the
density of poles to grow, but not too fast. The combined constraints force

$$
s_n \;=\; \alpha_0 + n\,/\alpha', \qquad n = 0, 1, 2, \dots,
$$

i.e. an arithmetic progression. The "slope" $\alpha'$ is a free parameter; the
intercept $\alpha_0$ is fixed by demanding the amplitude be real-analytic on
the physical sheet.

## Step 2 — Residue polynomials have lowest possible degree

At the $n$-th pole, the residue is a polynomial in $t$ of degree at most $n$
(higher degree contradicts the UV bound, because polynomials of growing degree
spoil exponential decay at fixed angle). The minimality assumption pins the
degree at *exactly* $n$, with leading coefficient fixed by unitarity sign
conventions.

## Step 3 — Zeros of the residue are forced to be integer-spaced

The residue $R_n(t)$ is a polynomial of degree $n$. Its zeros in $t$ correspond
to scattering angles where exchange of higher-spin states cancels. The minimal-
zeros condition + unitarity + crossing forces these zeros onto the *same
arithmetic lattice* as the poles:

$$
R_n(t) \;\propto\; (\alpha(t) + 1)\,(\alpha(t) + 2)\,\cdots\,(\alpha(t) + n)
\;=\; (\alpha(t) + 1)_n.
$$

This is the Pochhammer symbol. Up to overall normalisation it is the **unique**
degree-$n$ polynomial with integer-lattice zeros consistent with positivity
and ultra-soft fall-off.

## Step 4 — Sum over poles is a Beta function

Putting the pieces together, the amplitude is forced to have the form

$$
A(s,t) \;=\; \sum_{n = 0}^{\infty}
   \frac{(\alpha(t) + 1)_n / n!}{\alpha(s) - n}.
$$

A classical identity for the Beta function says this sum equals exactly

$$
A(s,t) \;=\; -\,\frac{\Gamma(-\alpha(s))\,\Gamma(-\alpha(t))}
                     {\Gamma(-\alpha(s) - \alpha(t))}
\;=\; V(s,t).
$$

The Veneziano amplitude has been *derived*, not assumed.

## Step 5 — Fully symmetric case → Virasoro–Shapiro

Repeat the argument with full $s$-$t$-$u$ symmetry (closed-string case). The
same logic produces a triple product of Gamma functions and the unique
solution is the Virasoro–Shapiro amplitude.

## Step 6 — No other solutions

The crucial technical part of [CHR24] is showing that *nothing else* can
satisfy assumptions 1–5. Famous near-misses include:

* **Coon amplitude** — a one-parameter $q$-deformation of Veneziano. Satisfies
  1, 2, 4, 5 but fails strict ultra-soft UV unless $q = 1$ (Veneziano limit).
* **Hypergeometric amplitudes** — three-parameter family found by
  Cheung–Remmen (2023), satisfy 1, 2, partial 3, fail unitarity in part of
  parameter space.

The 2026 follow-up sharpens the proof so that even these near-misses are ruled
out, leaving Veneziano and Virasoro–Shapiro as the only two consistent options.

## Interpretation

What you have "really" derived is that *any* relativistic, unitary, crossing-
symmetric scattering amplitude with an infinite tower of higher-spin exchanges
and parametrically-soft UV behaviour must be the tree-level amplitude of an
oscillating string. Strings are not assumed — they are the unique inhabitants
of this small island in the space of possible quantum theories.
