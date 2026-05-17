# 04 — The Virasoro–Shapiro amplitude

The Virasoro–Shapiro amplitude is the closed-bosonic-string analogue of
Veneziano. Independently written down by Miguel Virasoro and Joel Shapiro in
1969–70, it is

$$
\boxed{\;
A_\text{VS}(s,t,u) \;=\;
-\,\frac{\Gamma(-\tfrac{\alpha'}{4} s)\,\Gamma(-\tfrac{\alpha'}{4} t)\,\Gamma(-\tfrac{\alpha'}{4} u)}
       {\Gamma(1 + \tfrac{\alpha'}{4} s)\,\Gamma(1 + \tfrac{\alpha'}{4} t)\,\Gamma(1 + \tfrac{\alpha'}{4} u)},
\quad s + t + u = -\tfrac{16}{\alpha'}.
\;}
$$

(The shift $-16/\alpha'$ is the closed-string tachyon mass and disappears for
the massless gravitons in the superstring; for a clean massless setup people
usually write the supersymmetric VS amplitude with $s+t+u=0$.)

## Symmetry

VS is *manifestly* symmetric in $s, t, u$ — no need to sum over channel
orderings the way Veneziano does. This is because closed-string worldsheets
have no boundary and therefore no Chan–Paton-style ordering of external legs.

## Pole structure

Each $\Gamma(-\tfrac{\alpha'}{4}s)$ contributes simple poles at
$s = 0, 4/\alpha', 8/\alpha', \dots$. So the closed-string spectrum has masses
$m_n^2 = 4n/\alpha'$, with the slope of the closed-string Regge trajectory
**half** that of the open string, $\alpha'_\text{closed} = \alpha'/2$. This
factor-of-two relationship is what allows the **KLT relations** (Kawai, Lewellen,
Tye, 1986):

$$
A_\text{closed}(s,t,u)
\;\sim\;
\sin(\pi\alpha' t / 4)\;A_\text{open}(s,t)\,A_\text{open}(t,u),
$$

i.e. closed-string amplitudes factorise into squares of open-string ones, up
to a kinematic sine. Loosely: *gravitons are gluons squared*.

## Massless content

The pole at $s = 0$ exchanges a *symmetric, traceless, rank-2* tensor — the
**graviton** $g_{\mu\nu}$ — together with the antisymmetric Kalb–Ramond field
$B_{\mu\nu}$ and the dilaton $\phi$. This is the famous "string theory contains
gravity automatically" statement: gravitons drop out of the Virasoro–Shapiro
amplitude as the massless states of a unitary spectrum.

## Why both Veneziano and Virasoro–Shapiro?

The CHR uniqueness theorem allows *both* solutions because the bootstrap
constraints come in two flavours:

* **One independent variable** (open-string-like, single ordering):
  $\;\Rightarrow\;$ Veneziano.
* **Fully symmetric in all three Mandelstam variables**
  (closed-string-like): $\;\Rightarrow\;$ Virasoro–Shapiro.

There are no other solutions. Hence "string theory" — both varieties —
emerges as a uniquely-determined output of the assumptions.
