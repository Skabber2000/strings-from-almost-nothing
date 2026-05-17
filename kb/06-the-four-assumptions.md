# 06 — The four assumptions, stated precisely

The popular framing of [CHR24] and the 2026 *Strings From Almost Nothing*
follow-up is "four basic assumptions". In the actual papers the count is
sometimes two or three depending on how you bundle them. Here is the maximal,
audience-friendly decomposition.

We are looking for a function $A(s,t)$ describing tree-level 2→2 elastic
scattering of identical, massless scalars on flat Minkowski space.

---

## Assumption 1 — Unitarity (probabilities sum to 1)

$$
S^\dagger S \;=\; 1,
\qquad\Rightarrow\qquad
c_{n, J} \;\ge\; 0
\;\text{ for all residue Legendre coefficients.}
$$

Operationally: at every simple pole $s = s_n$ of $A(s,t)$, expand the residue
in Legendre polynomials of the scattering angle,

$$
\mathrm{Res}_{s = s_n} A(s,t) \;=\; \sum_{J \ge 0} c_{n,J}\, P_J(\cos\theta).
$$

Unitarity = "$c_{n,J} \ge 0$ for all $n$ and $J$".

---

## Assumption 2 — Lorentz invariance + crossing symmetry

$A(s,t)$ depends on its arguments only through Lorentz scalars, and is
symmetric under the exchange of incoming/outgoing legs:

$$
A(s,t) \;=\; A(t,s), \qquad s + t + u = 0.
$$

(For the closed-string-like case, full $s$-$t$-$u$ symmetry.)

This is what makes the same analytic function describe scattering in all three
channels and allows the duality magic on which the whole construction rests.

---

## Assumption 3 — Ultra-soft UV behaviour

At fixed scattering angle and $|s|\to\infty$,

$$
|A(s,t)| \;<\; \exp\!\left(-c\,|s|^{\,p}\right)
\quad\text{for some}\ c, p > 0.
$$

Strictly faster than any power of $s$. This is the "good behaviour at extremely
high energies" of the popular summary. Equivalently: the asymptotic Regge
trajectory does not curve back; mass grows without bound and the spectrum
extends to infinity in a way that suppresses scattering.

No finite-field-content QFT can satisfy this. It demands an infinite tower of
states whose contributions destructively interfere with parametric
fine-tuning — precisely what a string of finite tension delivers.

---

## Assumption 4 — Minimal number of zeros in the residues

At each pole $s = n$ (in units where $\alpha' = 1$), the residue is a polynomial
in $t$. Among polynomials of degree $n$ consistent with the previous three
assumptions, pick the one whose zero set in $t$ is the smallest possible
(equivalently, the lowest-spin-content residue compatible with unitarity).

For Veneziano this enforces residue $= (\alpha(t)+1)_n / n!$, which has zeros
exactly on $\alpha(t) \in \{-1, \dots, -n\}$ and *nowhere else*. Any extra zero
would either:

* introduce a sign flip somewhere (kills unitarity), or
* require adding a heavier higher-spin exchange (not minimal), or
* spoil the ultra-soft UV behaviour.

---

## Where the popular "four" comes from

| # | Popular name (article)                | Technical name                              |
| - | ------------------------------------- | ------------------------------------------- |
| 1 | "Unitarity"                           | Unitarity                                   |
| 2 | "Lorentz invariance"                  | Lorentz invariance + crossing symmetry      |
| 3 | "Good behaviour at high energies"     | Ultra-soft UV / super-polynomial decay      |
| 4 | "Minimal number of zeros"             | Minimal-residue / lowest-spin-content       |

In the CHR formulation #2 is implicit (built into how the amplitude is defined),
#3 is "faster than power-law fall-off at fixed angle", and #4 is "infinite
sequence of momentum-transfer points where higher-spin exchanges cancel". The
2026 paper tightens #4 to "minimum possible number of zeros".

The theorem is that these four constraints leave a *two-dimensional* solution
space spanned by the Veneziano and Virasoro–Shapiro amplitudes — and nothing
else.
