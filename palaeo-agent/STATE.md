<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeokit
status: Cycle 2 (v1.1.0 Core Analytical Parity) Stage B4.1 remediation (Codex bb7d0f7) independently verified clean R-free (B5-1 unwarned floor wins 29 -> 0/100, M1-M9 live-verified, 3,533 pytest, 182 strict doctests+recipes, 4/4 v1.0.0 replays, CITATION.cff in sdist, 0 gitleaks); short Stage B5.1 read-only delta audit staged for Claude (Fable 5.2) in ~/claude/palaeokit-1.1-audit-b51
updated: 2026-12-07
-->

# Current state — `palaeokit` (Track B, Cycle 2 `v1.1.0` — Stage B4.1 Verified, Stage B5.1 Delta Audit Staged)

Updated: 7 December 2026, Australia/Hobart. **Cycle 1 (`palaeokit v1.0.0`) is released and archived (`BWBrook/palaeokit@ad2306b`, Zenodo DOI [`10.5281/zenodo.24880732`](https://doi.org/10.5281/zenodo.24880732)). Cycle 2 (`v1.1.0` — Core Analytical Parity) Stage B4.1 remediation by Codex (`gpt-6.2-astra`, `1bd6282 → bb7d0f7`, `21` files, `+262/-57` lines) closing B5-1 and M1–M9 is frozen and independently verified clean R-free: `156` ops (`101` verified / `55` cross-checked / `0` experimental, `0` uncovered valid tuples, `0` new ops over 15), `3,517` pristine / `3,533` full-17 R-free pytest, `182/182` strict doctests+recipes (`0` warnings), `4/4` untouched `v1.0.0` replays (`rtol=atol=0`), wheel `391,771 B` / sdist `408,085 B` (verified `CITATION.cff` included with `"156 operations"`), `0` gitleaks, unwarned `mixture` floor wins cut `29 → 0/100` (seed `12345`), and bit-exact `0.0` offset invariance on `glm` (`+1e8`) and `tps` (`+1e7`). Short Stage B5.1 read-only delta verification is now staged for Claude (`Fable 5.2`) in `~/claude/palaeokit-1.1-audit-b51` (snapshot `a3b51e1`, `0` dirty, `0` remotes).**

- **Track:** B — Strictly additive minor-version extension on locked `v1.0.0` foundation (Cycle 2 of 6; see [roadmap.md](roadmap.md))
- **Active stage:** **Cycle 2 (`v1.1.0`), Round B4.1 Verified (`bb7d0f7`) → Round B5.1 Delta Audit Staged (Claude `Fable 5.2`)**
- **B3 Adjudication (`3–0` unanimous):** **`candidate-codex` (`c21e900`)** backbone + targeted harvests from `claude@6f51e02` (CRAN R-package oracles, `@operation(unreachable=..., text=...)`, `Tree` API, `test_oracle_sources.py`, `test_discovery.py`, scaling workloads) and `gemini@ae27668` (clean-room `downweight`, 10-tuple `dplR::redfit` oracle); explicitly excluding Claude's GPL-2 `_dca.py` / `pam.c` tie-breaker and Gemini's monolith modules / broken `sqs` & `dca`.
- **Cycle 2 B4 + B4.1 integration (verified `bb7d0f7`):** `~/codex/palaeokit-1.1-integration` (`a4ae9a2 → 1bd6282 → bb7d0f7e139d4cc726d779967e73351760372bf5`, `0` dirty, `0` remotes) · Frozen: `work/cycle2/frozen-B4/` & `work/cycle2/frozen-B4.1/{export/,B4.1-report.md,B4.1-VERIFIED-METRICS.md,adviser-b4.1-verification.json,adviser-b4.1-live-probes.json,b4.1-delta.patch}`
- **Cycle 2 B5 + B5.1 audit:** B5 (`~/claude/palaeokit-1.1-audit`, `5dcc087`, `0` dirty) returned `Verdict: FIX-FIRST` on `B5-1` (`mixture`) + `M1–M9` (`work/cycle2/frozen-B5/B5-audit.md`) · **B5.1 delta audit (staged):** `~/claude/palaeokit-1.1-audit-b51` (snapshot `a3b51e1` exported from `bb7d0f7`, `1` commit, `0` dirty, `0` remotes, pre-synced `.venv/`, read-only `output/b51-packet/` with 761-line `b4.1-delta.patch`) · Brief: `work/cycle2/ASSIGNMENT-B5.1.md` & `output/ASSIGNMENT-B5.1.md` (`sha256: d5c17c19...`) · Deliverable: `output/B5.1-audit.md` (`Verdict: GO` or `Verdict: FIX-FIRST`)
- **Cycle 2 frozen B3 & reproducers:** `work/cycle2/frozen-B3/{codex,claude,gemini}-B3-critique.md` · `work/cycle2/frozen-B3/adviser-reproducers.json`
- **Cycle 2 Charter & Roadmap:** [charter-cycle2.md](charter-cycle2.md) (`palaeokit-1.1-charter-2026-12-06`) · [roadmap.md](roadmap.md) (durable 6-cycle roadmap `v1.0.0 → v1.5.0` & PyPI)
- **Cycle 2 curated baseline:** `32673ef67c6e8bc1f6beed628fe882b2b261aabb` (`32673ef`, `763` manifest files exported from `BWBrook/palaeokit@ad2306b`)
- **Cycle 2 B2 frozen candidates & verified metrics:**
  - **Codex (`c21e900`):** `156` ops (`114 verified / 42 cross-checked / 0 exp`), `66/66` new ops, `3,218` no-R pytest (`30.94 s`), `182/182` strict full-17 doctests+recipes, **`4/4`** `v1.0.0` replays `ok=True` (incl. `stochastic-mc`), wheel `384,821 B` / sdist `398,776 B`, cold import `7.76 ms`, peak RSS `265.5 MiB`, `8/8` discovery, **clean-room MIT `_dca.py`** (`139` LOC).
  - **Claude (`6f51e02`):** `155` ops (`119 verified / 36 cross-checked / 0 exp`), `65/66` (omits `cla`, `solow`, +13 sub-options), **`4,815`** no-R pytest (`36.69 s`, `2,768` oracle cases / `67` R pkgs), `181/181` strict full-17 doctests+recipes, **`4/4`** `v1.0.0` replays `ok=True`, wheel `453,138 B` / sdist `516,234 B`, cold import `8.48 ms`, peak RSS `262.0 MiB`, `7/8` discovery (missed `survival`), **GPL-2 port `_dca.py` flagged**.
  - **Gemini (`ae27668`):** `156` ops (`102 verified / 54 cross-checked / 0 exp`), `66/66` new ops, `3,239` no-R pytest (`32.25 s`), `182` strict full-17 (+3 warnings), **`3/4`** `v1.0.0` replays (**failed `stochastic-mc` `sqs` by `0.30`**), wheel `441,776 B` / sdist `453,353 B`, cold import `9.15 ms`, peak RSS `300.5 MiB` (**26× slower `diversity()`**), `8/8` discovery, clean-room MIT DCA.
- **Cycle 2 B3 staged artifacts:** `work/cycle2/VERIFIED-METRICS.md` (`sha256: debb2a11...`) · `work/cycle2/ASSIGNMENT-B3.md` (`sha256: a4c709a8...`) · `work/cycle2/b3-packet/`
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Repository:** [`BWBrook/palaeokit`](https://github.com/BWBrook/palaeokit) (public GitHub, renamed from `BWBrook/palaeo-agent`; MIT code / CC BY-SA 4.0 docs)
- **Latest shipped release:** **`v1.0.0`** @ `ad2306b58dd40454bffc4353030285a0f2415b40` (`ad2306b`, CI Run `47588644295` `success`; PR #1 merge `8d43ca6`, CI `47586987301` & `47587364865` `8/8` `success`)
- **GitHub Release:** [`v1.0.0`](https://github.com/BWBrook/palaeokit/releases/tag/v1.0.0) (wheel `palaeokit-1.0.0-py3-none-any.whl` + sdist `palaeokit-1.0.0.tar.gz` attached)
- **Zenodo archive:** [`https://zenodo.org/record/24880732`](https://zenodo.org/record/24880732) — Version DOI [`10.5281/zenodo.24880732`](https://doi.org/10.5281/zenodo.24880732) · Concept DOI [`10.5281/zenodo.24880731`](https://doi.org/10.5281/zenodo.24880731)
- **PyPI status:** Held until Cycle 6 (`v1.5.0`) completes (`palaeokit` name confirmed available on 6 Dec 2026)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788` (preserved intact along with Sprint 1–15 `docs/correspondence/`)
- **Cycle 1 pilot archive:** `work/palaeokit-cycle1-pilot-archive.zip` (`1.3 MB`, deduplicated via `scripts/archive-pilot-clones.sh --base-repo ~/work/palaeokit`: `620` unique Git objects packed, `952` upstream objects subtracted, verified via `unzip -tq` and round-trip `git fsck --full --strict` across `6,228` objects; all 5 Cycle 1 clones and `113 MB` of staging pruned so Cycle 1 `work/` records total `1.7 MB`; read-only PAST 5.4 reference pool retained at `~/shared/palaeo-agent`, `9.3 MB`)
- **Cycle 1 Brief & Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)

## Cycle 1 Delivered Product (`palaeokit 1.0.0`)

- **Scope & footprint:** **90 operations across 8 domains** (**48 verified / 42 cross-checked / 0 experimental**, all 7 ported 0.2 baseline kernels `verified`, `guide.md` `60` lines shipped in wheel), strictly `numpy` + `scipy` core, optional `[plot]` and `[mcp]`, zero R runtime, zero GUI.
- **Verification gates:**
  - `scripts/build_index.py --check`: exit `0`, `uncovered_valid_tuples: 40` (all day-one standard non-default option pairs covered).
  - Offline local `pytest` (no R on `PATH`, all 17 legacy datasets): **2,441 passed, 1 skipped [pandas], 0 failed** (`27.59 s`); `-W error::palaeokit._errors.MaturityWarning` doctests + all 19 recipes: **116 passed** (`19.81 s`); `compare_past_captures.py`: **1,059 / 1,059** matched; live `pandas 3.1.2` metadata refusal check passed.
  - Wheel **`262,183 B`** / sdist **`278,075 B`** (`< 500 KB`); isolated minimal venv resolves strictly `['numpy', 'palaeokit', 'scipy']`; cold import `5.44 ms`.
  - GitHub Actions CI (`47586987301`, `47587364865`): **`8 / 8` passed** (`ubuntu`/`macos`/`windows` × Python `3.11`/`3.12`, `Minimal wheel isolation`, `Full 17-dataset suite`); `gitleaks` clean (`0` leaks).

## Locked 6-Cycle Roadmap (Adopted 6 December 2026)

Full durable roadmap and Cycle 3–6 backlog are tracked in **[roadmap.md](roadmap.md)**. Summary:

| Cycle | Target Version | Focus | Scope |
|---|---|---|---|
| **1** | `v1.0.0` | **Released** | Core 90-op PAST-class spine, semantic containers, guardrails, provenance/replay |
| **2** | **`v1.1.0`** | **Active — Core Analytical Parity** | Single-table / single-section PAST 5.4 + H&H (2024) parity across all 8 domains + lightweight `Tree`/Newick/PCMs (`pic`, `pgls`, `phylo_rma`, `neighbor_joining`) + close 35 uncovered `v1.0.0` variant tuples |
| **3** | `v1.2.0` | **Specialist Engines Parity** | Cladistics/Parsimony (PAST Case 6) + stratigraphic congruence; Multi-section biostratigraphy (Unitary Associations [Case 14], RASC/CASC, CONOP, Graphic Correlation, AEO); Advanced time-series/models (ARMA + intervention, transdimensional MCMC changepoints, WWZ, Walsh, point-event tests, CABFAC + REGRESS, GRADISTAT, spirals, Gaussian species packing, 2D sliding semilandmarks) |
| **4** | `v1.3.0` | **UX & Visualization** | Dedicated UX revision + H&H Ch. 3 visualization expansions (violin, Q–Q/PPCC, ternary + 2D KDE, ordination hulls/ellipses/MST overlays, relay & lithology panels) |
| **5** | `v1.4.0` | **Beyond PAST** | Radiocarbon calibration (`IntCal20`/`SHCal20`/`Marine20` + $\Delta R$ + HPD), Bayesian & MC age–depth models + ensemble propagation, $h$-block CV & random-TF tests, restricted/serial/cyclic permutations beyond `strata`, iNEXT/$4H$ extrapolation, live/cached PBDB & Neotoma v2 API clients |
| **6** | `v1.5.0` | **ML, Manifolds, Geostats & PyPI** | KNN, Naïve Bayes, CART, Random Forest; ISOMAP, Spectral embedding, UMAP, DBSCAN; Variograms, IDW/RBF/Ordinary Kriging, 2D KDE, point alignments; **PyPI publication** |

*(Permanently out of scope: micro-CT/mesh/FEA/CFD [H&H Ch. 8], deep NNs/CNNs [§6.20], MrBayes/BEAST [§14.8], GUI chrome, geodesy, Laskar ephemeris.)*

## Archive — Track B Cycle 1 Round History

| Stage | Lead / Model | Outcome | Record |
|---|---|---|---|
| **Pre-B1 Clean-up** | Adviser (`Gemini 4 Neon`) | Tagged `archive-sprint15-pre-rebase`, pruned `4,260 → 563` files, CI green (`47476461075`) | `e0fbbbe` |
| **B1 Conception** | Codex / Claude / Gemini | 3 independent designs; Charter locked (`palaeokit-1.0-charter-2026-12-05`) | `work/frozen-B1/` |
| **B2 Implementation** | Codex (`2bf9fe3`) / Claude (`fe8e090`) / Gemini (`48fa17b`) | Independently verified on clean `git archive` exports | `work/frozen-B2/` · `work/VERIFIED-METRICS.md` |
| **B3 Cross-Critique** | Codex / Claude / Gemini | Unanimous `3–0` Claude backbone (`fe8e090`); 7 blockers live-reproduced | `work/frozen-B3/` |
| **B4 Hardening** | Codex (`gpt-6.2-astra`, `53aecaa`) | All 7 blockers + 9 harvests passed; `-4,884` net lines; `264.6 MiB` tree RSS | `work/frozen-B4/` · `B4-VERIFIED-METRICS.md` |
| **B5 Diff Audit** | Claude (`Fable 5.2`) | **`Verdict: GO`**; 2 non-kernel conditions (I1, I2) closed in PR #1 | `work/frozen-B5/` |
| **PR #1, Rename & Release** | Adviser (`Gemini 4 Neon`) | `8/8` cross-OS CI green; merged (`8d43ca6`); renamed `BWBrook/palaeokit`; tagged `v1.0.0` (`ad2306b`, CI `47588644295` green); published Zenodo DOI `10.5281/zenodo.24880732`; pilot clones deduplicated (`1.14 GiB → 1.3 MB` lossless zip) & staging pruned (`195 MB → 1.7 MB`) | `work/palaeokit-cycle1-pilot-archive.zip` |
