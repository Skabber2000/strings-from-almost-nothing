# 01 — S-matrix theory and the bootstrap

## The idea

Quantum field theory describes scattering by computing Feynman diagrams from a
Lagrangian. **S-matrix theory** is the older, more austere alternative: drop
the Lagrangian entirely, and ask what scattering amplitudes are *allowed* by
general physical principles. The S-matrix is the operator that maps incoming
free-particle states to outgoing ones,

$$
| \text{out} \rangle \;=\; S \,| \text{in} \rangle, \qquad S = 1 + i\,T.
$$

A scattering *amplitude* $A$ is a matrix element of $T$ between definite
momentum states. The bootstrap programme of Chew, Mandelstam and others (1960s)
proposed that the right principles uniquely determine $A$. The principles are:

1. **Lorentz invariance** — $A$ depends only on Lorentz scalars of the external
   momenta.
2. **Analyticity** — $A(s,t)$ is an analytic function of complex $s,t$ except
   for poles and branch cuts demanded by intermediate states.
3. **Unitarity** — $S^\dagger S = 1$, which forces $\mathrm{Im}\,A$ to be a
   sum over physical states (the optical theorem).
4. **Crossing symmetry** — the same analytic function describes all channels
   $s$, $t$, $u$.

For decades this looked too weak: too many functions satisfy all four. The
modern *numerical S-matrix bootstrap* (since 2017, Paulos–Penedones–Toledo–van
Rees) showed the constraints are stronger than people thought, and Cheung–
Hillman–Remmen (2024) showed that with one *additional* assumption — minimal
residue zeros — the constraints become so strong that only the string amplitudes
survive.

## Why amplitudes have poles

If a force is mediated by exchange of a particle of mass $m$ and spin $J$,
then $A(s,t)$ has a *pole* at $t = m^2$ whose residue is a Legendre polynomial
of degree $J$:

$$
A(s,t) \;\sim\; \frac{(-1)^J\,(2J+1)\,P_J(\cos\theta)}{t - m^2}.
$$

The full $A(s,t)$ is the sum over all such exchanges in every channel. Two
amplitudes that look totally different at first glance can be the *same*
function — a fact called **duality** — when you can write it either as a sum
over $s$-channel poles or as a sum over $t$-channel poles. Duality is precisely
what the Veneziano amplitude makes manifest, and it is the seed from which the
string interpretation grew.

## Unitarity in pole language

Unitarity demands that the residue at each pole be a sum of *squared*
couplings — i.e. each pole corresponds to exchange of states of *positive
norm*. Concretely, if the residue at $s = m_n^2$ is expanded in Legendre
polynomials,

$$
\mathrm{Res}_{s = m_n^2} A(s,t)
\;=\; \sum_{J} c_{n,J}\,P_J(\cos\theta),
$$

then unitarity requires $c_{n,J} \ge 0$ for all $n, J$. This is a *very*
strong constraint and is the place where almost-but-not-quite-string
amplitudes (Coon, hypergeometric) fail [Eckner–Figueroa–Lopes 2024,
Cheung–Remmen 2023].

## Where strings sneak in

The minimal-zeros assumption says: in the residue at $s = m_n^2$, the polynomial
in $t$ should have its zeros *exactly* on the integers $t \in \{0, 1, \dots,
n-1\}$ (in units of $1/\alpha'$). Veneziano's amplitude does this automatically
through the gamma-function identity

$$
\frac{\Gamma(-\alpha' s)\,\Gamma(-\alpha' t)}{\Gamma(-\alpha' s - \alpha' t)}
\;=\; \frac{1}{\alpha' s + n}\,
       \frac{(\alpha' t + 1)(\alpha' t + 2)\cdots(\alpha' t + n)}{n!}
       \;+\; \text{regular},
$$

so the residue is the Pochhammer symbol $(\alpha' t + 1)_n / n!$, which vanishes
exactly at $\alpha' t \in \{-1, -2, \dots, -n\}$.

That this minimal-zeros condition + unitarity + UV-softness picks Veneziano
out of all possible meromorphic functions is the technical content of the
uniqueness theorem in `07-uniqueness-theorem.md`.
