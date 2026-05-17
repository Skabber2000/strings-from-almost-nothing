# Strings From Almost Nothing
### A fully agentic news-to-documentary pipeline

This repository is the **complete production pipeline** for an 8-minute,
1080p, multilingual Discovery-channel-style documentary explainer about the
2024–2026 result by Cheung, Hillman, and Remmen
([arXiv:2406.02665](https://arxiv.org/abs/2406.02665), Phys. Rev. Lett.) that
shows how **string theory emerges uniquely from four physical assumptions**,
with no strings put in by hand.

Everything in this repo — the math knowledge base, the numerical simulations,
the storyboard, the narration, the B-roll, the Manim math-foundations
animations, the subtitles in nine languages, the title scene, the music
ducking, the loudness mastering, the assembly orchestration — was produced
**autonomously by an AI agent** in a single working session, starting from
*one input: a URL to a popular-science news article*.

Use it as:
- a complete reference implementation of an **AI-driven content production
  pipeline** that you can fork to cover any other recent paper or news story;
- a worked example of integrating **Grok Imagine** (video), **F5-TTS**
  (narration), **Claude** (subtitles), **Manim** (math animation), **PIL**
  (overlays), and **ffmpeg** (assembly) into one reproducible build;
- a worked example of an **agentic workflow** end-to-end (planning, parallel
  generation, quality auditing, iterative re-rolls, mastering).

---

## What the agent achieved autonomously

The single human input was a URL to a Russian-language popular-science
article that mentioned the underlying paper. From that one URL the agent
produced **everything below** without further direction (other than user
review and a few targeted refinement instructions):

### 1. Research and source verification
- Pulled the Russian article and identified the underlying paper:
  *Bootstrap Principle for the Spectrum and Scattering of Strings* by
  Cheung, Hillman, and Remmen, **arXiv:2406.02665**, Phys. Rev. Lett.
  (2024), with a 2026 follow-up *Strings From Almost Nothing*.
- Cross-referenced press materials at Caltech, NYU, and IFAE Barcelona
  for accuracy.
- Wrote an **honest caveats document** (`kb/08`) listing what the result
  does *and does not* prove, distinguishing the headline-level slogan
  from the actual theorem.

### 2. Mathematical knowledge base (`kb/`)
Nine standalone markdown chapters, suitable as a self-contained primer:
- S-matrix bootstrap (history + logic)
- Mandelstam variables and crossing symmetry
- Veneziano amplitude (derivation, pole structure, Pochhammer residues)
- Virasoro–Shapiro amplitude (closed-string analogue + KLT)
- Regge trajectories
- The four assumptions stated precisely
- Sketch of the uniqueness theorem
- **Science-quality assessment** with explicit caveats
- BibTeX with the eight primary references

### 3. Numerical simulations (`sim/`)
Working Python (numpy + scipy) that:
- Evaluates the Veneziano amplitude with `loggamma` for numerical stability
- Computes residues as Pochhammer polynomials
- Evaluates the Virasoro–Shapiro amplitude
- **Coon amplitude** — the q-deformed near-miss that walks back in if you
  drop the ultra-soft UV assumption (concrete demo of why that assumption
  is load-bearing)
- **Partial-wave projection** — numerically expands residues in Legendre
  polynomials, showing Veneziano gives all c_{n,J} ≥ 0 while a perturbed
  residue immediately produces negative coefficients (unitarity violation)
- Renders 7 light-theme matplotlib figures and a 240-frame string-mode
  animation

### 4. Storyboard and narration (`demo/`)
- 15-beat storyboard organised in three acts
- 720-word narration script with Discovery-channel cadence
- Bullet plans and section headers for each beat
- 15-beat `script.json` keyed by beat, beat duration, narration lines,
  optional bullet overlays with sub-second timing, optional big-text
  section headers

### 5. Cinematic B-roll (`demo/gen_broll.py`)
- 15 base cinematic prompts + 11 variants in `broll_prompts.json`
- Generates real motion clips via the Grok Imagine video API
  (`grok-imagine-video`, 720p 16:9)
- Falls back to image generation + ffmpeg Ken-Burns if the video endpoint
  is unavailable
- Self-rate-limits, polls for completion, downloads on success

### 6. Local narration (`demo/synthesize.py`)
- F5-TTS narration on local hardware (CUDA / MPS / CPU)
- Pre-processes text with **`text_normalize.py`** to expand decimals,
  powers, and scientific notation into spoken form so the TTS doesn't
  pause awkwardly after every period (`0.21 → "zero point two one"`,
  `10^-43 → "ten to the minus forty-third"`, `1.4e19 → "one point four
  times ten to the nineteenth"`)
- Adjustable speech rate via `SFN_SPEED` env var (default 0.92 = ≈9%
  slower than F5-TTS stock to land in documentary cadence)

### 7. Manim math-foundations animations
Three scenes in `demo/scenes/math_foundations.py` spliced into beats 06/07/08:
- **FourAssumptions** — animated reveal of the four conditions, each with
  its formula and a one-line gloss
- **FunnelToVeneziano** — the bootstrap funnel narrowing to the Veneziano
  amplitude formula
- **ReggeAndStrings** — animated build of the Regge ladder with vibrating
  string modes appearing at each pole

Scenes use Unicode math symbols (Γ, α′, ≥, etc.) so they render with plain
Manim — no LaTeX + dvisvgm install required.

### 8. Subtitles in 9 languages
- `demo/build_srt.py` builds the English SRT from narration durations
- `demo/translate_srt.py` translates to **uk_UA, pt_PT, es_ES, fr_FR,
  zh_CN, ja_JP, ko_KR, he_IL** via the Anthropic Claude API
- Enforces locale-specific style notes (e.g. Ukrainian year naming as
  "дві тисячі ..." rather than "двадцять ...")
- Filenames follow the Facebook convention `<basename>.<locale>.srt`
  for automatic subtitle pickup on upload

### 9. Cinematic mastering (`demo/scripts/`)
- **`gen_overlays.py`** — Pillow renders title-scene PNGs and per-beat
  lower-third bullet PNGs (works on any ffmpeg build, freetype optional)
- **`assemble.sh`** — orchestrates the final build:
  - prepends a silent 9-second title scene with three-line credit
  - encodes each beat: variant B-roll concat at native speed (**no
    looping, no slowdown**); cosmic-starfield padding tail with crossfade
    if visual is shorter than narration
  - splices the Manim scenes for math-heavy beats
  - overlays section headers and lower-third bullets
  - fade transitions between beats
  - mixes narration on track A; sidechain-ducked music bed on track B
  - masters to **−16 LUFS / −1.5 dBTP** (Facebook spec)
  - copies all SRTs alongside with matching basenames
- **`download_music.sh`** — fetches a CC-BY 3.0 music bed from
  incompetech.com, loudness-normalises it
- **`reroll.sh`** — surgical re-render of specific narration beats or
  B-roll clips (used for iterative refinement)

### 10. Iterative refinement (what the agent did when output wasn't right)
- Spot-checked extracted frames from every B-roll clip
- Identified clips where the visual didn't read clearly (e.g. early
  "Standard Model" frame looked like game pieces on a black disc)
- Re-prompted with sharper language (got a recognisable CMS-style
  collision burst instead)
- Promoted stronger variant clips to primary, demoted weak ones
- Re-rendered narration beats that ran too fast or hit MPS instabilities
- Added section headers to abstract beats so they read as documentary
  segments
- Removed all video stretching after slow-motion on cosmic shots
  looked off; switched to placeholder-padding instead

### 11. Compliance and secrets handling
- All API keys are read from environment variables — none are stored
  in source or committed
- A leaked SSH password pasted into the chat surface during setup was
  flagged immediately, the workflow refused to consume it, and the
  agent walked through the proper setup (`ssh-copy-id` + key-based
  auth + rotation) instead
- This public build excludes all machine-specific paths, host names,
  usernames, and developer-environment-specific venv locations

---

## What you need

### System

| Tool          | Why                                | Notes                                  |
| ------------- | ---------------------------------- | -------------------------------------- |
| Python ≥ 3.10 | Pipeline language                  | Tested on 3.12 and 3.14                |
| ffmpeg        | Concat, mix, master                | freetype not required (PNG overlays)   |
| jq            | JSON wrangling in `assemble.sh`    | `brew install jq` / `apt install jq`   |
| unzip         | Used by helper scripts             | Standard everywhere                    |

### Python dependencies

Install once:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

What's in `requirements.txt`:

- `numpy`, `scipy`, `matplotlib` — math + plotting
- `requests` — Grok Imagine HTTP client
- `anthropic` — Claude SDK for translations
- `manim` — math-foundations animations
- `Pillow` — overlay PNG rendering
- `f5-tts` — local narration

### API keys

Two paid APIs are used. Put both into your shell environment **before**
running any pipeline step. **Never** commit a key to source or paste it
into any chat surface.

```bash
export XAI_API_KEY=sk-…           # xAI Grok Imagine (video b-roll)
export ANTHROPIC_API_KEY=sk-…     # Anthropic Claude (subtitle translations)
```

Quick sanity check:

```bash
python -c "import os; assert all([os.environ['XAI_API_KEY'], os.environ['ANTHROPIC_API_KEY']]); print('ok')"
```

### Optional knobs

| Env var          | Effect                                                            |
| ---------------- | ----------------------------------------------------------------- |
| `SFN_TITLE`      | Override the title-scene headline (default: "STRINGS FROM…")      |
| `SFN_SUBTITLE`   | Override the subtitle line                                        |
| `SFN_BYLINE`     | Set the third-line byline (default: empty)                        |
| `SFN_SPEED`      | F5-TTS speech rate (default 0.92, lower = slower)                 |
| `BROLL_MODE`     | `video` (default) or `image` (force still+ken-burns)              |
| `FORCE_BROLL`    | Re-render even if cached file exists                              |
| `SFN_REDO`       | Comma-separated beat keys to re-render in `synthesize.py`         |

---

## Quick start — produce the full video end-to-end

```bash
git clone https://github.com/Skabber2000/strings-from-almost-nothing.git
cd strings-from-almost-nothing
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export XAI_API_KEY=sk-…
export ANTHROPIC_API_KEY=sk-…
export SFN_BYLINE="Prepared by Your Name"   # optional

# 1. Cinematic B-roll   (≈ 15 min, Grok Imagine × 26 prompts)
python demo/gen_broll.py

# 2. Narration          (≈ 10–15 min on Apple Silicon MPS)
python demo/synthesize.py

# 3. Math animations    (≈ 5 min)
python -m manim -qh --disable_caching \
    demo/scenes/math_foundations.py \
    FourAssumptions FunnelToVeneziano ReggeAndStrings

# 4. Subtitles          (≈ 5 min, 8 Claude calls)
python demo/build_srt.py
python demo/translate_srt.py

# 5. Music bed          (~ instant, CC-BY 3.0)
bash demo/scripts/download_music.sh

# 6. Final assembly     (≈ 5 min)
bash demo/scripts/assemble.sh

# → demo/build/strings_from_almost_nothing.mp4
# → demo/build/strings_from_almost_nothing.{en_US,uk_UA,pt_PT,es_ES,fr_FR,zh_CN,ja_JP,ko_KR,he_IL}.srt
```

Each step is independently re-runnable and caches its outputs.

---

## Repo layout

```
strings-from-almost-nothing/
├── README.md                ← this file
├── CREDITS.md               ← source paper + music + voice + translations
├── LICENSE                  ← MIT
├── requirements.txt
├── kb/                      ← Math foundations knowledge base
│   ├── 00-overview.md
│   ├── 01-smatrix-bootstrap.md
│   ├── 02-mandelstam-and-crossing.md
│   ├── 03-veneziano-amplitude.md
│   ├── 04-virasoro-shapiro.md
│   ├── 05-regge-trajectories.md
│   ├── 06-the-four-assumptions.md
│   ├── 07-uniqueness-theorem.md
│   ├── 08-science-quality-and-caveats.md
│   └── 99-references.bib
├── sim/                     ← Numerical simulations + figures
│   ├── veneziano.py
│   ├── virasoro_shapiro.py
│   ├── coon.py
│   ├── partial_waves.py
│   ├── string_modes.py
│   └── figures.py
└── demo/                    ← The production pipeline
    ├── storyboard.md        ← 15-beat plan, 3-act structure
    ├── script.md            ← Narration text + per-beat notes
    ├── script.json          ← Machine-readable beat structure
    ├── broll_prompts.json   ← All 26 Grok prompts
    ├── synthesize.py        ← F5-TTS narration
    ├── text_normalize.py    ← Numerics → spoken form
    ├── gen_broll.py         ← Grok Imagine client
    ├── build_srt.py         ← English SRT
    ├── translate_srt.py     ← Claude translations × 8
    ├── scenes/              ← Manim
    │   ├── math_foundations.py
    │   └── strings_demo.py
    └── scripts/
        ├── assemble.sh           ← Final master orchestration
        ├── gen_overlays.py       ← Pillow text overlay PNGs
        ├── download_music.sh     ← incompetech CC-BY fetch
        └── reroll.sh             ← Surgical re-render helper
```

---

## How to adapt the pipeline to a different paper / topic

The pipeline is parametrised by content files, not code. To cover a
different result:

1. **Rewrite `script.json`** — change beat keys, narration lines,
   per-beat bullet lists, optional section headers, and the `broll`
   key references.
2. **Rewrite `broll_prompts.json`** — describe the cinematic shots you
   want for each scene.
3. **Update `demo/scenes/math_foundations.py`** — swap in the Manim
   scenes for whatever math your topic requires.
4. **Set title overlays** — `SFN_TITLE`, `SFN_SUBTITLE`, `SFN_BYLINE`.
5. Run the pipeline as above.

That's the entire authoring surface. Everything else — encoding,
mastering, subtitle generation, fades, ducking, loudness — comes for free.

---

## Design notes worth knowing

- **No video looping.** Where narration outruns B-roll, the visual
  crossfades to a cosmic-starfield placeholder (re-using the title
  b-roll) and continues at native speed. No `setpts` stretching, no
  loop reset visible to the viewer.
- **No freetype required.** All on-screen text comes from PIL-rendered
  transparent PNGs composited via ffmpeg's standard `overlay` filter,
  so the default Homebrew ffmpeg build (which ships without libfreetype
  since 8.x) works out of the box.
- **No TeX required for Manim.** The math-foundations scenes use
  `Text()` with Unicode (Γ, α′, ≥, →, ⇒, ·) rather than `MathTex`.
  Skips the dvisvgm + texmf install dance entirely.
- **F5-TTS reads decimals oddly.** `text_normalize.py` rewrites
  numerics into spoken form before the model sees them so you don't
  get a half-second pause after every period.
- **Translation safety.** `translate_srt.py` preserves cue numbers and
  timing exactly; only the spoken text is translated. The Claude
  system prompt explicitly forbids merging or splitting cues.

---

## Output specs

The default assembly produces:

| Property              | Value                                              |
| --------------------- | -------------------------------------------------- |
| Duration              | ≈ 8:17 (depends on F5-TTS pacing)                  |
| Resolution            | 1920 × 1080                                        |
| Video codec           | H.264, CRF 18                                      |
| Frame rate            | 30 fps                                             |
| Audio codec           | AAC, 192 kbps, 48 kHz                              |
| Integrated loudness   | −16 LUFS                                           |
| True-peak ceiling     | −1.5 dBTP                                          |
| Container             | mp4 with `+faststart`                              |
| Subtitle format       | SRT × 9 locales, side-cars                         |

These are Facebook-recommended values for native-uploaded video.

---

## License and credits

- **Code & docs** — MIT (see `LICENSE`).
- **Source paper** — Cheung, Hillman, Remmen, *Bootstrap Principle for
  the Spectrum and Scattering of Strings*, **Phys. Rev. Lett.** 133,
  251601 (2024). arXiv:2406.02665. Cited and discussed in `kb/` and
  `CREDITS.md`.
- **Music** — "Hidden Past" by Kevin MacLeod (incompetech.com),
  **CC-BY 3.0**. Attribution required when publishing the video — see
  `CREDITS.md`.
- **Visuals** — Grok Imagine generations, per xAI terms of service.
- **Narration** — F5-TTS open-source TTS.
- **Translations** — Anthropic Claude API.

When you publish a video produced by this pipeline, please retain the
end-card line referencing the source paper, and include the music
attribution per CC-BY 3.0.
