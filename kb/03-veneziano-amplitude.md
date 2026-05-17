# 03 — The Veneziano amplitude

In 1968 Gabriele Veneziano was trying to fit hadronic scattering data and
guessed an amplitude built from Euler's Beta function:

$$
\boxed{\;
V(s,t) \;=\; -\,B\!\left(-\alpha(s),\,-\alpha(t)\right)
        \;=\; -\,\frac{\Gamma(-\alpha(s))\,\Gamma(-\alpha(t))}{\Gamma(-\alpha(s)-\alpha(t))},
\;}
$$

with **linear Regge trajectory** $\alpha(s) = \alpha_0 + \alpha' s$. From here
on we set $\alpha_0 = 1$ (open bosonic string) and use $\alpha' = 1$ for
brevity, so $\alpha(s) = 1 + s$.

## Integral representation

$$
V(s,t) \;=\; \int_0^1 x^{-\alpha(s)-1}\,(1-x)^{-\alpha(t)-1}\,dx
      \quad\text{for}\ \mathrm{Re}\,\alpha(s),\,\mathrm{Re}\,\alpha(t) < 0,
$$

analytically continued elsewhere. The integral is exactly the Euler Beta
function.

## Pole structure

$\Gamma(-\alpha(s))$ has simple poles at $\alpha(s) = 0, 1, 2, \dots$, i.e. at

$$
s \;=\; n - 1 \qquad (n = 0, 1, 2, \dots).
$$

These are interpreted as exchange of a tower of particles with masses
$m_n^2 = n - 1$. The $n = 0$ pole at $s = -1$ is the tachyon of the open
bosonic string. The residue at $s = n - 1$ is

$$
\mathrm{Res}_{\alpha(s) = n}\,V(s,t)
\;=\; \frac{(\alpha(t) + 1)(\alpha(t) + 2)\cdots(\alpha(t) + n)}{n!}
\;=\; \frac{(\alpha(t) + 1)_n}{n!},
$$

a polynomial of degree $n$ in $t$. Expand it in Legendre polynomials of
$\cos\theta = 1 + 2t/s$:

$$
\frac{(\alpha(t) + 1)_n}{n!} \;=\; \sum_{J = 0}^{n} c_{n,J}\,P_J(\cos\theta).
$$

A theorem (Gross–Mende, refined by many) shows $c_{n,J} \ge 0$ for *all*
$n, J$: every pole exchanges only positive-norm states. **Unitarity holds.**

## Spectrum

The pole at level $n$ exchanges states of all spins $J = 0, 1, 2, \dots, n$.
The maximum spin grows linearly with mass squared,

$$
J_\max(n) \;=\; n \;=\; \alpha(m_n^2),
$$

which is exactly the **linear Regge trajectory** $J = \alpha_0 + \alpha' m^2$.
Universal slope $\alpha'$ across all hadrons was an experimental fact of 1960s
hadronic physics. Veneziano's formula built it in.

## Ultra-soft UV behaviour

For fixed scattering angle (i.e. fixed $t/s$) and $|s| \to \infty$, the
Stirling expansion of the Beta function gives

$$
|V(s,t)| \;\sim\; \exp\!\left[-\alpha'(s + t)\,f(\theta)\right],
$$

with $f(\theta) > 0$. That is **exponential** fall-off, not power-law. This is
the "ultra-soft high-energy behaviour" that figures as one of the bootstrap
assumptions. No quantum field theory amplitude built from a finite number of
fields can be this soft — it requires an infinite tower of higher-spin
exchanges with conspiring residues, which is what a *string* of finite tension
provides automatically.

## Why $\alpha'$ is the *only* free parameter

The full 4-point amplitude of the open bosonic string (after stripping
Chan–Paton factors and the coupling constant) is

$$
A_4(s,t,u) \;=\; V(s,t) + V(t,u) + V(u,s),
$$

with $\alpha'$ the only dimensional parameter. Once you fix $\alpha'$ you have
fixed the entire spectrum, all coupling ratios, and all higher-point tree
amplitudes (the $n$-point Koba–Nielsen formula). This is in striking contrast
to QFT, where the Lagrangian needs an independent coupling for every
interaction.
