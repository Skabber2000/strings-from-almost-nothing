# 02 — Mandelstam variables and crossing

Consider $2 \to 2$ scattering of four particles with momenta $p_1, p_2$
(incoming) and $p_3, p_4$ (outgoing), all massless: $p_i^2 = 0$. Define

$$
s = (p_1 + p_2)^2, \qquad
t = (p_1 - p_3)^2, \qquad
u = (p_1 - p_4)^2.
$$

Then momentum conservation forces

$$
s + t + u \;=\; \sum_i m_i^2 \;=\; 0.
$$

So only two of $\{s,t,u\}$ are independent. We use $(s,t)$ as our coordinates.

## Physical regions

* $s$-channel: $s > 0$, $t,u < 0$. $s$ is the centre-of-mass energy squared.
* $t$-channel: $t > 0$, $s,u < 0$. $t$ is momentum transfer squared.
* $u$-channel: $u > 0$, $s,t < 0$.

The scattering angle in the $s$-channel CoM frame satisfies
$\cos\theta = 1 + 2t/s$.

## Crossing symmetry

The *same* analytic function $A(s,t)$ describes scattering in all three
channels — you just analytically continue $(s,t)$ to the appropriate region.
For identical scalars this means $A$ must be symmetric:

$$
A(s,t) \;=\; A(t,s) \;=\; A(u,t) \;=\; A(s,u),
$$

i.e. symmetric in the three variables. For the Veneziano amplitude, the
fully symmetric combination is

$$
A_4(s,t,u) \;=\; V(s,t) + V(t,u) + V(u,s),
\qquad V(s,t) = -\frac{\Gamma(-\alpha' s)\Gamma(-\alpha' t)}{\Gamma(-\alpha'(s+t))}.
$$

For Virasoro–Shapiro, full $s$-$t$-$u$ symmetry is *built in* to the single
expression because closed-string amplitudes do not have an analogue of the
Chan–Paton ordering that distinguishes the three channels of open strings.

## Why crossing is non-trivial

Naively, $s$-channel and $t$-channel exchanges look like different physics:

$$
\frac{1}{s - m^2} \quad \text{vs.} \quad \frac{1}{t - m^2}.
$$

You cannot get one from the other by re-arranging poles. But the Veneziano
amplitude has the magical **duality** property:

$$
\sum_{n=0}^{\infty} \frac{R_n(t)}{s - n}
\;=\;
\sum_{n=0}^{\infty} \frac{R_n(s)}{t - n}
\;=\;
V(s,t),
$$

i.e. the *same* function arises by summing $s$-channel poles or $t$-channel
poles, never both at once. Each side gives the full answer. This is what made
Veneziano's 1968 formula a sensation and what eventually led Susskind, Nambu
and Nielsen to interpret it as the dual property of a relativistic *string*.
