# 00 — Overview: the claim in one page

> *"Given just four basic physics assumptions, string theory is the only
> possible option for a theory of everything."* — paraphrase of Cheung,
> Hillman, Remmen and collaborators.

## What is actually being claimed

Take 2-into-2 elastic scattering of identical scalar particles, with
Mandelstam variables $(s, t, u)$ satisfying $s + t + u = 0$ (massless external
legs). Look for a *tree-level* scattering amplitude $A(s, t)$ that:

1. **Is unitary** — its residues at poles encode exchange of physical particles
   with non-negative norms.
2. **Is Lorentz invariant + crossing symmetric** — $A(s,t)=A(t,s)$ etc. The
   amplitude is a Lorentz scalar of $(s,t)$ alone.
3. **Has ultra-soft UV behaviour** — falls off *faster than any power* of
   energy at fixed angle.
4. **Has a "minimal zeros" residue structure** — at each pole, the residue
   (which is a polynomial in $t$) vanishes on the largest possible set of
   integer points consistent with positivity.

The theorem of [CHR24] is that the space of such amplitudes is exactly
**two-dimensional** and spanned by

$$
A_\text{open}(s,t) \;=\; -\,\frac{\Gamma(-\alpha' s)\,\Gamma(-\alpha' t)}
                                   {\Gamma(-\alpha' s - \alpha' t)}
\quad\text{(Veneziano)}
$$

$$
A_\text{closed}(s,t,u) \;=\;
   -\,\frac{\Gamma(-\tfrac{\alpha'}{4} s)\,\Gamma(-\tfrac{\alpha'}{4} t)\,\Gamma(-\tfrac{\alpha'}{4} u)}
           {\Gamma(1+\tfrac{\alpha'}{4} s)\,\Gamma(1+\tfrac{\alpha'}{4} t)\,\Gamma(1+\tfrac{\alpha'}{4} u)}
\quad\text{(Virasoro–Shapiro).}
$$

These are exactly the open and closed bosonic string tree amplitudes that
Veneziano (1968) and Virasoro/Shapiro (1969–70) wrote down by hand, before
anyone knew what "strings" meant.

## Why this is interesting

The result reverses the usual logic of string theory:

* **Old:** *Assume* the fundamental object is a 1-dimensional string. Quantise
  it. Discover that consistent scattering amplitudes are Veneziano / Virasoro
  –Shapiro.
* **New:** *Assume* nothing about strings. Just impose unitarity, Lorentz,
  UV softness, and minimal zeros. *Derive* that the only consistent amplitudes
  are Veneziano and Virasoro–Shapiro — i.e. *strings emerge as the unique
  output*, not the input.

The 2026 follow-up tightens this: the same conclusion follows from even fewer
assumptions, with the higher-spin cancellation condition replaced by demanding
that residues hit the minimum possible number of integer zeros.

## What this KB covers

| File                            | Contains                                                         |
| ------------------------------- | ---------------------------------------------------------------- |
| `01-smatrix-bootstrap.md`       | History and logic of S-matrix theory                             |
| `02-mandelstam-and-crossing.md` | Variables $(s,t,u)$, channels, crossing symmetry                 |
| `03-veneziano-amplitude.md`     | Derivation, pole structure, residues, Regge behaviour            |
| `04-virasoro-shapiro.md`        | Closed-string analogue, KLT relation to Veneziano                |
| `05-regge-trajectories.md`      | Linear $\alpha(s) = \alpha_0 + \alpha' s$, why slope is universal |
| `06-the-four-assumptions.md`    | Each assumption stated precisely with formula                    |
| `07-uniqueness-theorem.md`      | Sketch of why the assumptions kill everything else               |
| `08-science-quality-and-caveats.md` | What is and is not actually proven; honest framing            |
| `99-references.bib`             | Primary sources                                                  |
