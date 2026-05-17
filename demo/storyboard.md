# Storyboard — "Strings From Almost Nothing" (≈7–8 min, general audience)

Format: narrated explainer, Manim + still figures from `sim/figures/`.
Aspect 16:9, 1080p, **light theme**.

## Three-act structure

* **Act I — what we already know.** Forces, particles, the limits of the
  Standard Model + General Relativity. Sets the stage and answers
  *"why do we need anything beyond what we have?"*
* **Act II — why strings are special.** The 2024–2026 bootstrap result.
  Four assumptions → Veneziano amplitude → strings emerge uniquely.
* **Act III — what we know, don't know, and may never know.** A four-quadrant
  epistemic map closing the film.

---

## Scene-by-scene

| #  | Time      | Title bar                                | Visual                                                                            | Narration beat                                                                                                  |
| -- | --------- | ---------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| 1  | 0:00–0:25 | *Cold open*                              | Vibrating string loop fades up under the title.                                  | "For 50 years string theory has been the most elegant guess in physics. New work says: it might not be a guess." |
| 2  | 0:25–1:15 | **Act I** · The four forces              | Four panels: gravity (apple/Moon), EM (compass), weak (β-decay), strong (nucleus). | "Four fundamental forces. Every experiment ever done fits one of these four."                                   |
| 3  | 1:15–2:00 | The Standard Model + GR                  | Particle-content grid (quarks, leptons, bosons) next to a curved-spacetime sheet. | "We have *two* descriptions: quantum field theory for the first three; general relativity for the fourth."      |
| 4  | 2:00–2:45 | Where the two collide                    | Animation: zoom into a black hole / Planck-scale region; both descriptions glow red. | "Push either theory hard enough — small enough distances, strong enough gravity — and the math breaks."         |
| 5  | 2:45–3:15 | Why people picked strings                | Single string vibrates; spin-2 (graviton) and spin-1 (photon-like) modes labelled. | "Strings naturally produce a spin-2 particle — a *graviton*. They knit gravity into a quantum framework for free." |
| 6  | 3:15–3:35 | **Act II** · The setup                   | Two particles in, two out; $A(s,t)$ blob.                                          | "But strings were always an *assumption*. Until now."                                                            |
| 7  | 3:35–4:15 | Four assumptions, fly-through            | Four stacked filter cards: Unitarity, Lorentz, UV-softness, Minimal zeros.        | "Demand four things from any scattering formula …"                                                              |
| 8  | 4:15–4:50 | The funnel                               | Cloud of theories pours in; one stream out the bottom.                            | "… and the entire space of possibilities collapses to one solution."                                            |
| 9  | 4:50–5:20 | Veneziano emerges                        | Gamma-function formula appears, poles light up on integer lattice.                | "The Veneziano amplitude. Written in 1968 for protons. The only thing that fits."                              |
| 10 | 5:20–5:50 | Strings as the unique answer             | Regge-trajectory figure; vibrating-string animation overlay.                       | "Every pole is a particle. Every particle is a string mode. Strings *emerged*."                                 |
| 11 | 5:50–7:30 | **Act III** · Four-quadrant epistemic map | Grid of 4 panels appears in turn.                                                  | (see below)                                                                                                     |
| 12 | 7:30–7:50 | End card                                 | Title + authors + arXiv + repo URL.                                                | "Strings from almost nothing — Cheung, Hillman, Remmen."                                                        |

### Scene 11 — the four quadrants of knowledge

| Quadrant                          | What goes in                                                                                                            |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| **(I) What we know experimentally** | Standard Model to 1 part in 10⁹; GR confirmed via LIGO + Mercury + GPS; 4 forces; 17 particles; universe age 13.8 Gyr. |
| **(II) What we know theoretically** | Veneziano uniqueness; KLT (gravity = gluons²); AdS/CFT holography; black-hole entropy = ¼·area; anomaly cancellation in D=10. |
| **(III) What we don't know yet**   | Dark matter mechanism; dark energy origin; quantum gravity *in our universe*; matter–antimatter asymmetry; mass of neutrinos. |
| **(IV) What we may never know**    | Whether anything exists "outside" our universe; full landscape of string vacua; physics at the singularity; testable Planck-scale experiments. |

## Asset list

* `sim/figures/01_veneziano_poles.png` — scene 9
* `sim/figures/02_regge_trajectory.png` — scene 10
* `sim/figures/03_residue_zeros.png` — scene 7 (assumption 4)
* `sim/figures/04_uv_softness.png` — scene 7 (assumption 3)
* `sim/figures/06_coon_vs_veneziano.png` — optional cutaway in scene 7
* `sim/figures/07_partial_waves.png` — optional cutaway in scene 7 (assumption 1)
* `sim/figures/string_modes.mp4` — scene 5 and scene 10 overlay

## Narration spec

* Voice: F5-TTS, same preset as `einstein-stargate` (EN).
* WPM ≈ 145, calm-explainer tone.
* Captions burned-in, 36 px sans-serif, dark on light.

## Tech stack

* Manim Community ≥ 0.20 (uses Unicode text — no TeX/dvisvgm required).
* Pillow for overlay PNGs (no freetype-ffmpeg required).
* ffmpeg for assembly.
