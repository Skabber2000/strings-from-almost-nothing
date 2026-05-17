# 08 — Is this good science? Caveats and what is *not* proven

The result is real and the papers are in a top venue (Physical Review Letters,
2024 and 2026), with follow-ups in Phys. Rev. D and JHEP. The mathematics is
rigorous. But the popular framing ("string theory derived from four
assumptions") deserves several important qualifications. Below is an honest
inventory.

## What is solid

* **Peer-reviewed.** The 2024 paper appeared as *Phys. Rev. Lett.* 133, 251601.
  The 2026 follow-up is accepted at PRL. The supporting work — Cheung–Remmen
  2023, the Virasoro–Shapiro uniqueness paper [arXiv:2408.03362] — is also
  published or in standard preprint form, with multiple independent groups
  building on it (e.g. *Corners and islands in the S-matrix bootstrap of the
  open superstring*, JHEP 09 (2024) 076).
* **Mathematical theorem, not numerical fit.** The uniqueness statement is an
  analytic proof, not a parameter fit. Within its stated assumptions, the
  conclusion is airtight.
* **It vindicates an old guess.** Veneziano (1968) and Virasoro/Shapiro (1969)
  guessed these amplitudes from data and elegance. That the same formulas
  drop out of pure axioms 55 years later is a genuine scientific event.

## What is *not* claimed

The popular framing collapses several non-trivial qualifiers. The actual
theorem is much narrower than "string theory is the only theory of
everything." Specifically:

### 1. Only 4-point, tree-level

The uniqueness statement is about the **4-particle**, **tree-level**
scattering amplitude. Real string theory has:

* $n$-point amplitudes for every $n$ (Koba–Nielsen formula),
* loop corrections (genus-1 and higher worldsheets),
* a vast space of consistent backgrounds (Calabi–Yau compactifications, etc.).

None of that is uniquely fixed by the 4-point theorem. Two theories could
have the same 4-point amplitude and disagree everywhere else.

### 2. Identical, massless scalars only

The proof treats four identical massless scalar particles. Real-world
scattering involves fermions, gauge bosons, gravitons, mixed external states,
and massive particles. Extending the uniqueness argument to those cases is
ongoing work, not done.

### 3. Flat Minkowski space

The bootstrap takes place in flat 4-dimensional Minkowski space (or 10D for
the superstring). The whole interesting cosmological / AdS-CFT terrain — de
Sitter, anti-de Sitter, curved backgrounds — is outside the theorem.

### 4. The assumptions are physically *strong*

In the popular telling the four assumptions sound mild. In practice:

* **Ultra-soft UV** is a very strong demand. No standard QFT satisfies it.
  Cheung et al. assume *faster than power-law fall-off at fixed angle*, which
  is essentially the defining property of a string. So in one reading the
  theorem says "if your theory already behaves UV-wise like a string, then it
  is a string." Critics point out that this is somewhat circular as a
  derivation of "stringiness from nothing".
* **Minimal residue zeros** is similarly load-bearing. Drop it, and the
  three-parameter Coon / hypergeometric family reappears, including amplitudes
  that are *not* the Veneziano amplitude. The 2024 abstract is explicit:
  "Under weaker conditions where the amplitude merely vanishes at high
  energies, the solution is a three-parameter family containing the Veneziano,
  Coon, and hypergeometric amplitudes." Uniqueness lives or dies on this one
  technical assumption.

### 5. Earlier "uniqueness" claims have been violated

The bootstrap literature has seen *prior* uniqueness claims that turned out
to be violated when assumptions were weakened. The Coon amplitude itself is a
counter-example to too-optimistic phrasings of the earlier work. So the
current uniqueness should be read as "uniqueness within these specific
assumptions" — exactly as the abstract says, no more.

### 6. Positivity / unitarity has its own subtleties

A standard caveat in S-matrix positivity arguments is that **below-threshold
states cannot go on shell** and so their residues are not directly
constrained by partial-wave unitarity. The bootstrap papers handle this with
care, but it is a technical point on which mistakes have been made elsewhere.

### 7. This is not a proof that nature *is* a string theory

Even if the 4-point amplitude of nature must be Veneziano-like, we have no
direct experimental access to that amplitude at the string scale. The result
says: *if* nature satisfies the four assumptions, *then* its low-energy
4-point amplitude is forced to be the Veneziano one. It does not say nature
must satisfy the four assumptions.

## How to communicate this honestly

A defensible one-liner for a general audience:

> "Cheung, Hillman, and Remmen proved a beautiful uniqueness theorem: a
> specific kind of scattering formula — fully Lorentz-invariant, unitary,
> with the softest-possible high-energy behaviour and the simplest-possible
> resonance structure — has only one solution, and that solution is the
> Veneziano amplitude that string theory predicts. It's strong evidence that
> string theory sits at a special point in the space of consistent theories.
> It is *not* a proof that nature is a string theory, and it does not
> address loops, higher-point amplitudes, or particles with spin."

## Verdict

* **Quality of mathematics:** very high, peer reviewed in top venues.
* **Novelty:** genuine — this is a new, sharper uniqueness theorem than what
  was previously known.
* **Caveats:** real and important. The most important is that the "ultra-soft
  UV" assumption is so close to "the amplitude looks like a string" that
  critics argue the theorem is more "uniqueness of a known consistent
  structure" than "derivation of strings from minimal principles".
* **Popular reporting:** correct in spirit but oversells the
  generality. Headlines like *"String theory is the only theory of
  everything"* go well past what the paper actually proves.

Use the above when writing the demo voice-over and the README claim line.
Do **not** repeat the unqualified popular slogan.
