<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeokit
status: Cycle 3 (palaeokit v1.2.0 Specialist Engines Parity) SHIPPED & ARCHIVED (tag v1.2.0 @ 8b28640, PR #3 merged 4b83b96, 8/8 CI green Run 49174353129, GitHub Release v1.2.0, Zenodo DOI 10.5281/zenodo.25168313, 199 ops [122 verified / 77 cross-checked / 0 exp], 14/14 PAST 2001 cases, 8/8 two-gen replays, 504 KB wheel, 5 Cycle 3 pilot clones deduplicated 1.30 GiB -> 1.3 MB zip & deleted); ready for Cycle 4 (v1.3.0 UX & Visualization) on Barry's go-ahead
updated: 2026-12-14
-->

# Current state — `palaeokit` (Track B, Cycle 3 `v1.2.0` Released & Archived)

Updated: 14 December 2026, Australia/Hobart. **Cycle 3 (`palaeokit v1.2.0` — Specialist Engines Parity) is shipped, tagged, published on GitHub and Zenodo, and archived.** PR #3 (`cycle3/palaeokit-1.2`, CI Run [`49105704846`](https://github.com/BWBrook/palaeokit/actions/runs/49105704846) `8/8` `success`) merged cleanly into `main` (`4b83b96`), Zenodo version DOI [`10.5281/zenodo.25168313`](https://doi.org/10.5281/zenodo.25168313) was stamped into `CITATION.cff` and `README.md` (`8b28640`, annotated tag `v1.2.0`), `main` CI Run [`49174353129`](https://github.com/BWBrook/palaeokit/actions/runs/49174353129) passed **`8 / 8`**, GitHub Release [`v1.2.0`](https://github.com/BWBrook/palaeokit/releases/tag/v1.2.0) and Zenodo record [`25168313`](https://zenodo.org/records/25168313) are live, all 5 Cycle 3 temporary pilot clones (`1.30 GiB`) were deduplicated and verified into `work/palaeokit-cycle3-pilot-archive.zip` (`1.3 MB`) and deleted, and `work/cycle3/` staging was pruned (`1.07 GiB → 1.1 MB`). **Ready for Cycle 4 (`v1.3.0` — UX & Visualization Upgrade) whenever Barry is ready to share his UX brief.**

- **Track:** B — Strictly additive minor-version extensions on locked `v1.0.0`–`v1.2.0` foundation (3 of 6 cycles shipped; see [roadmap.md](roadmap.md))
- **Active stage:** **Between cycles — Cycle 3 (`v1.2.0`) complete; ready for Cycle 4 (`v1.3.0` UX & Visualization)**
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Repository:** [`BWBrook/palaeokit`](https://github.com/BWBrook/palaeokit) (public GitHub, MIT code / CC BY-SA 4.0 docs)
- **Latest shipped release:** **`v1.2.0`** @ `8b2864085d4e18b8dc8567e69ecff1e04b77a2fb` (`8b28640`, `main` CI Run [`49174353129`](https://github.com/BWBrook/palaeokit/actions/runs/49174353129) `8/8` `success`; PR #3 merge `4b83b96`, PR CI Run [`49105704846`](https://github.com/BWBrook/palaeokit/actions/runs/49105704846) `8/8` `success`)
- **GitHub Release:** [`v1.2.0`](https://github.com/BWBrook/palaeokit/releases/tag/v1.2.0) (`palaeokit-1.2.0-py3-none-any.whl` [`503,807 B`] + `palaeokit-1.2.0.tar.gz` [`525,156 B`] attached)
- **Zenodo archive (`v1.2.0`):** [`https://zenodo.org/records/25168313`](https://zenodo.org/records/25168313) — Version DOI [`10.5281/zenodo.25168313`](https://doi.org/10.5281/zenodo.25168313) · Concept DOI [`10.5281/zenodo.24880731`](https://doi.org/10.5281/zenodo.24880731) (previous releases: `v1.1.0` [`10.5281/zenodo.25121136`](https://doi.org/10.5281/zenodo.25121136), `v1.0.0` [`10.5281/zenodo.24880732`](https://doi.org/10.5281/zenodo.24880732))
- **PyPI status:** Held until Cycle 6 (`v1.5.0`) completes (`palaeokit` name confirmed available on 6 Dec 2026)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788` (preserved intact along with Sprint 1–15 `docs/correspondence/`)
- **Pilot archives (`work/` totals `7.7 MB` across all three cycles; read-only PAST 5.4 reference pool retained at `~/shared/palaeo-agent`, `9.3 MB`):**
  - Cycle 3: `work/palaeokit-cycle3-pilot-archive.zip` (`1.3 MB`, deduplicated via `scripts/archive-pilot-clones.sh --base-repo ~/work/palaeokit --delete-sources`: `510` unique Git objects packed, `1,256` upstream objects subtracted from `1,766` pilot objects, verified via `unzip -tq` and isolated `git fsck --full --strict`; all 5 live Cycle 3 clones [`1.30 GiB`] deleted and `work/cycle3/` pruned `1.07 GiB → 1.1 MB`)
  - Cycle 2: `work/palaeokit-cycle2-pilot-archive.zip` (`3.0 MB`, `1,745` unique objects packed, `1,143` subtracted, `git fsck` clean; all 6 live Cycle 2 clones [`2.14 GiB`] deleted and `work/cycle2/` pruned `195 MB → 632 KB`)
  - Cycle 1: `work/palaeokit-cycle1-pilot-archive.zip` (`1.3 MB`, `620` unique objects packed, `952` subtracted, `git fsck` clean; all 5 Cycle 1 clones [`1.14 GiB`] deleted)
- **Charters & Roadmap:** [charter.md](charter.md) (`v1.0.0`) · [charter-cycle2.md](charter-cycle2.md) (`v1.1.0`) · [charter-cycle3.md](charter-cycle3.md) (`v1.2.0`) · [roadmap.md](roadmap.md) (`v1.0.0 → v1.5.0` & PyPI)

## Cycle 3 Delivered Product (`palaeokit 1.2.0`)

- **Scope & footprint:** **199 operations across 9 domains** (**+43 new specialist ops** on two new standalone immutable containers, `Characters` and `Sections`, completing **14 / 14** Hammer, Harper & Ryan 2001 PAST case studies with `case06_cladistics.py` and `case14_alveolinids.py`). Adds full cladistics & parsimony (`parsimony`, `ancestral_states`, `consensus`, `character_bootstrap`, `bremer_support`, `stratigraphic_congruence`), multi-section quantitative biostratigraphy (`unitary_associations` Guex steps 1–9, `rasc`, `casc`, `conop`, `graphic_correlation`, `appearance_event_ordination`, `sequence_slotting` plus BioGraph/RASC/CONOP I/O & converters), advanced time-series/signal engines (`arma`, `arma_intervention`, transdimensional MCMC `changepoints`, `wwz`, `walsh_spectrum`, `laplace_trend`, `prahl_test`, `event_spectrum`, `sinusoidal_regression`, `matching_pursuit`, `autoassociation`, `mantel_correlogram`), factor/transfer-function ordination (`cabfac`, `imbrie_kipp`, `factor_analysis`, `two_block_pls`), and specialist morphometrics/sedimentology (`hangle`, `eigenshapes`, `polar_fourier`, `slide_semilandmarks`, `fit_spiral`, `grain_size`, `species_packing`, `read_nts`, plus `read_tps` `CURVES=` and `disparity(Characters)`). **122 verified / 77 cross-checked / 0 experimental**, **0 uncovered valid tuples**, **0 new ops over 15 variants**, `guide.md` `60` lines shipped in wheel, strictly `numpy` + `scipy` core, clean-room MIT, zero R runtime, zero GUI.
- **Verification gates:**
  - `scripts/build_index.py --check`: exit `0`; `strap 1.6-1`, `geoscale 2.0.1`, `pbapply 1.7-5` added cleanly to `references/r/renv.lock`; `tests/test_oracle_sources.py` AST-enforces deterministic stdlib-only exact generators.
  - Offline local R-free `pytest` (all 17 legacy datasets): **4,195 passed, 1 skipped [pandas], 0 failed** (`47.5 s`); `-W error::palaeokit._errors.MaturityWarning` doctests + all 21 recipes (**14 / 14** PAST + 7 worked analyses): **227 passed, 0 warnings**; `compare_past_captures.py`: **1,059 / 1,059** matched; **`8 / 8` two-generation (`v1.0.0` + `v1.1.0`) replay bundles** intact across macOS, Linux, and Windows; **`12 / 12` exact adviser discovery queries** ranked #1; `13 / 13` scaling workloads `< 500 MiB` tree RSS (`271.97 MiB` max).
  - Final tagged wheel **`503,807 B`** / sdist **`525,156 B`** / source archive **`8,643,711 B`**; isolated minimal venv strictly `['numpy', 'palaeokit', 'scipy']`; cold import `8.98 ms` max.
  - GitHub Actions CI (`49105704846` PR #3, `49174353129` `main` @ `v1.2.0`): **`8 / 8` passed** (`ubuntu`/`macos`/`windows` × Python `3.11`/`3.12`, `Minimal wheel isolation`, `Full 17-dataset suite`); `gitleaks` clean (`0` leaks).

## Cycle 3 Post-Pilot Reflection

- **Three-family independence + live cross-OS CI caught real bugs at every layer:** B3 unanimously selected Codex (`gpt-6.3-astra`) `8fcab23` while isolating 5 real blockers (`B1–B5`) and 6 high-value harvests (`H1–H6`). B4 closed every mathematical/runtime blocker cleanly in `+277/-136` `src/` lines. B5 read-only audit (`Fable 5.2`) independently verified 3,300 Sankoff parsimony searches, 18/18 exact CONOP cases, and 8 exact changepoint posteriors with zero numerical blockers, while catching an inherited Cycle 1 GPL-port phrasing line in `_circular.py:474`. Finally, live PR #3 cross-OS CI exposed a genuine cross-BLAS rank-cutoff bug in `shape_regression` (`singular[4] ≈ 1.60e-16` leaking as a phantom 5th RSC axis on OpenBLAS) plus cross-architecture Brent $\sqrt{\varepsilon}$ sensitivity in `v1.1.0` replay tests — proving again that local macOS verification alone never substitutes for live Linux/Windows CI.
- **Process discipline held:** Zero scope creep across 43 specialist ops, wheel stayed well under the `625 KB` cap (`504 KB`), peak RSS stayed nearly flat (`267 → 272 MiB` despite parsimony, CONOP, MCMC changepoints, and WWZ), and deduplicated archiving compressed `2.37 GiB` of live clones + staging down to `1.3 MB` + `1.1 MB`.

## Cycle 2 Delivered Product (`palaeokit 1.1.0`)

- **Scope & footprint:** **156 operations across 9 domains** (**+66 new ops** incl. new `phylogenetics` domain with immutable `Tree`, `read_newick`, `pic`, `pgls`, `phylo_rma`, plus `neighbor_joining`, clean-room MIT `dca` & `kmedoids`, `glm`, `mixture`, `survival`, `manova`/`hotelling`/`box_m`/`mv_normality`, `redfit`/`fourier_spectrum`/`time_frequency`, `tps`/`shape_regression`/`disparity`, `spherical_summary`/`moran_correlogram`/`cla`, compositional transforms & diversity extensions). **101 verified / 55 cross-checked / 0 experimental**, **0 uncovered valid tuples**, **0 new ops over 15 variants** (4 pre-existing `v1.0.0` ops grandfathered by formal Charter amendment), `guide.md` `60` lines shipped in wheel, strictly `numpy` + `scipy` core, zero R runtime, zero GUI.
- **Verification gates:**
  - `scripts/build_index.py --check`: exit `0`; `47` CRAN R packages verified against `references/r/renv.lock`; `tests/test_oracle_sources.py` AST-enforces deterministic stdlib-only exact generators.
  - Offline local R-free `pytest` (all 17 legacy datasets): **3,533 passed, 1 skipped [pandas], 0 failed** (`30.15 s`); `-W error::palaeokit._errors.MaturityWarning` doctests + all 19 recipes: **182 passed, 0 warnings** (`20.01 s`); `compare_past_captures.py`: **1,059 / 1,059** matched; **`4 / 4` untouched `v1.0.0` replay bundles** intact; **`8 / 8` original discovery queries** in top 3 (`7/8` ranked #1); `6 / 6` scaling workloads `< 500 MiB` tree RSS (`267.05 MiB` max).
  - Final tagged wheel **`392,428 B`** / sdist **`409,084 B`** (with `CITATION.cff` included); isolated minimal venv strictly `['numpy', 'palaeokit', 'scipy']`; cold import `8.31 ms` max.
  - GitHub Actions CI (`48777966396` PR #2, `48964575851` `main` @ `v1.1.0`): **`8 / 8` passed** (`ubuntu`/`macos`/`windows` × Python `3.11`/`3.12`, `Minimal wheel isolation`, `Full 17-dataset suite`); `gitleaks` clean (`0` leaks).

## Cycle 2 Post-Pilot Reflection

- **Cross-family independence paid off twice:** In B3, fresh-session red-teaming unanimously selected Codex's lean backbone (`c21e900`) while exposing 6 real mathematical/oracle blockers, GPL-2 `decorana.f` contamination in Claude's candidate, and an `sqs` replay regression in Gemini's candidate. Then in B5, Claude's read-only adversarial audit caught a genuine scientific blocker (`B5-1`: `mixture` variance-floor spikes silently winning AICc in ~29–36% of unimodal normal samples) plus 9 sharp numerical/packaging minors (`M1–M9`), all closed cleanly in B4.1 (`bb7d0f7`) and confirmed `Verdict: GO` in B5.1.
- **Live cross-OS CI proved indispensable:** Even after passing local macOS M4 verification and B5.1 `GO`, PR #2 CI caught three genuine portability issues (`cp1252` `read_text`/`write_text` on Windows, x86_64 binomial zero-deviance rounding, and LAPACK-arbitrary PCoA eigenvector sign flips in `replay()`), all fixed cleanly before tagging.
- **Process proportionality:** Keeping Cycle 2 strictly additive on the locked `v1.0.0` spine avoided rework; skipping distillation kept convergence fast (`+325` net lines in `src/` during B4 hardening); deduplicated archiving shrank `2.14 GiB` of temporary clones into `3.0 MB`.

## Locked 6-Cycle Roadmap (Adopted 6 December 2026)

Full durable roadmap and Cycle 3–6 backlog are tracked in **[roadmap.md](roadmap.md)**. Summary:

| Cycle | Target Version | Status | Scope |
|---|---|---|---|
| **1** | `v1.0.0` | **Released** (`ad2306b`, [`24880732`](https://doi.org/10.5281/zenodo.24880732)) | Core 90-op PAST-class spine, semantic containers, guardrails, provenance/replay |
| **2** | **`v1.1.0`** | **Released** (`57c1404`, [`25121136`](https://doi.org/10.5281/zenodo.25121136)) | Core Analytical Parity (`156` ops across `9` domains) + lightweight `Tree`/Newick/PCMs + close 35 uncovered `v1.0.0` variant tuples |
| **3** | **`v1.2.0`** | **Released** (`8b28640`, [`25168313`](https://doi.org/10.5281/zenodo.25168313)) | Specialist Engines Parity (`199` ops across `9` domains, **14/14 PAST 2001 cases**): Cladistics/Parsimony + stratigraphic congruence; Multi-section biostratigraphy (UA, RASC/CASC, CONOP, Graphic Correlation, AEO, Sequence Slotting); ARMA/intervention, MCMC changepoints, WWZ, Walsh, point-events, sinusoidal/MP, Mantel correlogram, CABFAC/IK, FA, 2B-PLS, outlines/sliders, GRADISTAT, spirals, species packing |
| **4** | `v1.3.0` | Planned — UX & Visualization | Dedicated UX revision + H&H Ch. 3 visualization expansions (violin, Q–Q/PPCC, ternary + 2D KDE, ordination hulls/ellipses/MST overlays, relay & lithology panels) |
| **5** | `v1.4.0` | Planned — Beyond PAST | Radiocarbon calibration (`IntCal20`/`SHCal20`/`Marine20` + $\Delta R$ + HPD), Bayesian & MC age–depth models + ensemble propagation, $h$-block CV & random-TF tests, restricted/serial/cyclic permutations beyond `strata`, iNEXT/$4H$ extrapolation, live/cached PBDB & Neotoma v2 API clients |
| **6** | `v1.5.0` | Planned — ML, Manifolds, Geostats & PyPI | KNN, Naïve Bayes, CART, Random Forest; ISOMAP, Spectral embedding, UMAP, DBSCAN; Variograms, IDW/RBF/Ordinary Kriging, 2D KDE, point alignments; **PyPI publication** |

*(Permanently out of scope: micro-CT/mesh/FEA/CFD [H&H Ch. 8], deep NNs/CNNs [§6.20], MrBayes/BEAST [§14.8], GUI chrome, geodesy, Laskar ephemeris.)*

## Archive — Track B Cycle 3 Round History (`v1.2.0`)

| Stage | Lead / Model | Outcome | Record |
|---|---|---|---|
| **Pre-B1 Staging** | Adviser (`Gemini 4 Neon`) | Curated baseline `8ba2fb3` (`961` files from `v1.1.0@57c1404`), 3 remote-free clones (`~/{codex,claude,gemini}/palaeokit-1.2`), byte-identical `INPUT.md` & `ASSIGNMENT-B1.md` | `work/cycle3/INPUT.md` · `work/cycle3/ASSIGNMENT-B1.md` |
| **B1 Conception** | Codex (`gpt-6.3-astra`) / Claude (`Fable 5.2`) / Gemini (`gemini-4-carbon-high`) | 3 independent briefs frozen (`0` dirty files); unanimous `3–0` zero §3.G creep & standalone immutable `Characters`/`Sections`; Charter locked (`palaeokit-1.2-charter-2026-12-13`) + 4 genuine `v1.1.0` replay bundles minted | `work/cycle3/frozen-B1/` · `charter-cycle3.md` |
| **B2 Execution** | Codex (`8fcab23`) / Claude (`83f540b`) / Gemini (`9b4762c`) | All 3 independently verified 100% green R-free on clean `git archive HEAD` exports (`14/14` PAST recipes, `8/8` two-generation replays, `< 625 KB` wheel, `< 500 MiB` RSS) | `work/cycle3/VERIFIED-METRICS.md` |
| **B3 Cross-Critique** | Codex (`gpt-6.3-astra`) / Claude (`Fable 5.2`) / Gemini (`gemini-4-carbon-high`) | Unanimous `3–0` `codex@8fcab23` backbone; 5 blockers (`B1–B5`) & 5 discrepancies live-reproduced and reconciled | `work/cycle3/frozen-B3/` |
| **B4 Hardening** | Codex (`gpt-6.3-astra`, `ce4d249`) | All `B1–B5` & `H1–H6` independently verified (`+277/-136` `src/`, `12/12` exact adviser discovery #1, `199` ops [`122` verified / `77` cross-checked / `0` exp], `503 KB` wheel, `271.9 MiB` RSS) | `work/cycle3/frozen-B4/B4-VERIFIED-METRICS.md` |
| **B5 Diff Audit** | Claude (`Fable 5.2`) | **`Verdict: FIX-FIRST`** solely on inherited Cycle 1 `_circular.py:474` provenance phrasing; `0` numerical/Cycle 3 blockers (21 probe scripts incl. 3,300 Sankoff & 18/18 CONOP exact); certified GO once closed | `work/cycle3/frozen-B5/B5-audit.md` |
| **PR #3, Release & Archive** | Adviser (`Gemini 4 Neon`) | Closed B5 Blocker 1 & Minors 1/2/4/9/10 (`5ccb0af`); fixed cross-BLAS `shape_regression` rank cutoff & cross-arch `v1.1.0` replay tolerances (`3f1f8a2`); `8/8` PR CI green (`49105704846`); merged (`4b83b96`); tagged `v1.2.0` (`8b28640`, `main` CI `49174353129` `8/8` green); published GitHub Release & Zenodo DOI `10.5281/zenodo.25168313`; 5 pilot clones deduplicated (`1.30 GiB → 1.3 MB` lossless zip) & `work/cycle3/` pruned (`1.07 GiB → 1.1 MB`) | `work/palaeokit-cycle3-pilot-archive.zip` |

## Archive — Track B Cycle 2 Round History (`v1.1.0`)

| Stage | Lead / Model | Outcome | Record |
|---|---|---|---|
| **Gap Audit & Roadmap** | Adviser (`Gemini 4 Neon`) | Audited `v1.0.0` vs. PAST 5.4 (Oct 2026) & H&H (2024); locked 6-cycle roadmap (`roadmap.md`) | `work/cycle2/INPUT.md` |
| **B1 Conception** | Codex / Claude / Gemini | 3 independent additive designs; Charter locked (`palaeokit-1.1-charter-2026-12-06`) + 4 genuine `v1.0.0` replay bundles | `work/cycle2/frozen-B1/` |
| **B2 Implementation** | Codex (`c21e900`) / Claude (`6f51e02`) / Gemini (`ae27668`) | Independently verified R-free on clean `git archive` exports | `work/cycle2/VERIFIED-METRICS.md` |
| **B3 Cross-Critique** | Codex / Claude / Gemini | Unanimous `3–0` Codex backbone (`c21e900`); 6 blockers + 11 harvests live-reproduced; GPL-2 `_dca.py`/`pam.c` excluded | `work/cycle2/frozen-B3/` |
| **B4 Hardening** | Codex (`gpt-6.2-astra`, `1bd6282`) | All 6 blockers + 11 harvests closed; clean-room MIT `_dca.py` (`171` LOC) & `_cluster_extensions.py` (`205` LOC); `47` CRAN R pkgs locked | `work/cycle2/frozen-B4/B4-VERIFIED-METRICS.md` |
| **B5 Diff Audit** | Claude (`Fable 5.2`) | **`Verdict: FIX-FIRST`** on `B5-1` (`mixture` variance-floor AICc collapse) + `M1–M9`; all else passed | `work/cycle2/frozen-B5/B5-audit.md` |
| **B4.1 Remediation** | Codex (`gpt-6.2-astra`, `bb7d0f7`) | Closed `B5-1` (unwarned floor wins `29 → 0/100`) and all `M1–M9` (`+262/-57` lines) | `work/cycle2/frozen-B4.1/B4.1-VERIFIED-METRICS.md` |
| **B5.1 Delta Audit** | Claude (`Fable 5.2`) | **`Verdict: GO`** (`0` blockers, `0` dirty files) | `work/cycle2/frozen-B5.1/B5.1-audit.md` |
| **PR #2, Release & Archive** | Adviser (`Gemini 4 Neon`) | Fixed 3 cross-OS CI portability catches (`7e215bf`, `88b8bc0`); `8/8` CI green (`48777966396`); merged (`2bda013`); tagged `v1.1.0` (`57c1404`, `main` CI `48964575851` `8/8` green); published GitHub Release & Zenodo DOI `10.5281/zenodo.25121136`; 6 pilot clones deduplicated (`2.14 GiB → 3.0 MB` lossless zip) & `work/cycle2/` pruned (`195 MB → 632 KB`) | `work/palaeokit-cycle2-pilot-archive.zip` |

## Archive — Track B Cycle 1 Round History (`v1.0.0`)

| Stage | Lead / Model | Outcome | Record |
|---|---|---|---|
| **Pre-B1 Clean-up** | Adviser (`Gemini 4 Neon`) | Tagged `archive-sprint15-pre-rebase`, pruned `4,260 → 563` files, CI green (`47476461075`) | `e0fbbbe` |
| **B1 Conception** | Codex / Claude / Gemini | 3 independent designs; Charter locked (`palaeokit-1.0-charter-2026-12-05`) | `work/frozen-B1/` |
| **B2 Implementation** | Codex (`2bf9fe3`) / Claude (`fe8e090`) / Gemini (`48fa17b`) | Independently verified on clean `git archive` exports | `work/frozen-B2/` · `work/VERIFIED-METRICS.md` |
| **B3 Cross-Critique** | Codex / Claude / Gemini | Unanimous `3–0` Claude backbone (`fe8e090`); 7 blockers live-reproduced | `work/frozen-B3/` |
| **B4 Hardening** | Codex (`gpt-6.2-astra`, `53aecaa`) | All 7 blockers + 9 harvests passed; `-4,884` net lines; `264.6 MiB` tree RSS | `work/frozen-B4/` · `B4-VERIFIED-METRICS.md` |
| **B5 Diff Audit** | Claude (`Fable 5.2`) | **`Verdict: GO`**; 2 non-kernel conditions (I1, I2) closed in PR #1 | `work/frozen-B5/` |
| **PR #1, Rename & Release** | Adviser (`Gemini 4 Neon`) | `8/8` cross-OS CI green; merged (`8d43ca6`); renamed `BWBrook/palaeokit`; tagged `v1.0.0` (`ad2306b`, CI `47588644295` green); published Zenodo DOI `10.5281/zenodo.24880732`; pilot clones deduplicated (`1.14 GiB → 1.3 MB` lossless zip) & staging pruned (`195 MB → 1.7 MB`) | `work/palaeokit-cycle1-pilot-archive.zip` |
