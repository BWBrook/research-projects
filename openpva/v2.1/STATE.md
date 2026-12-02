# Current state — OpenPVA `v2.1.0` (Track B — COMPLETE & RELEASED)

Updated: 30 November 2026, Australia/Hobart. **Track B cycle 2 is complete. `OpenPVA v2.1.0` passed 4/4 live GitHub Actions CI (including strict 1-NOTE Linux release check with PDF manual, HTML/Tidy/V8, and Pandoc Markdown validation, plus real R 4.1.0 + PSOCK floor), merged via PR #3 onto `BWBrook/OpenPVA` `main`, tagged and published on GitHub Release `v2.1.0` and Zenodo (`10.5281/zenodo.24667167`), and staged with a verified CRAN tarball and `cran-comments.md` ready for Barry's CRAN web-form submission. All five temporary pilot clones have been archived into a single 3.5 MB zip and deleted.**

- **Track:** B — Project rebase & milestone completion (second cycle, starting clean from `OpenPVA 2.0.1`)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA` (public GitHub, MIT license)
- **Locked `v2.0.1` source baseline:** commit `55b40df2a5d68a4dfdd6e9708027c82d5430d2de` (`55b40df`, [PR #2](https://github.com/BWBrook/OpenPVA/pull/2), CI [Run 45745322414](https://github.com/BWBrook/OpenPVA/actions/runs/45745322414) 4/4 PASS)
- **Curated single-commit baseline:** commit `802592803c065226073d969e420adcc0190e3413` (`8025928`, 71 manifest files)
- **Project scope & charter:** [brief.md](brief.md), [charter.md](charter.md)

## Release `v2.1.0` Record (30 Nov 2026)

- **Pull Request:** [BWBrook/OpenPVA#3](https://github.com/BWBrook/OpenPVA/pull/3) merged as `3bf1880`; `CITATION.cff` updated & tagged as **`v2.1.0`** at **`3752425ae9f678d8978ca428514046a8b3e18cc9`** (`3752425`).
- **GitHub Release:** https://github.com/BWBrook/OpenPVA/releases/tag/v2.1.0 (`OpenPVA_2.1.0.tar.gz` attached, `226,769` bytes, SHA-256 `bffab4d0d7091120ea17a726f33b7b7a6ef36d68092f8d889976dd9f2a20a7aa`).
- **Zenodo Archive (new version of OpenPVA):**
  - **Version `2.1.0` DOI:** `10.5281/zenodo.24667167` (https://zenodo.org/records/24667167, Deposit `24667167`, `state: done`, published `2026-11-30`)
  - **Concept DOI (all versions):** `10.5281/zenodo.24521838`
  - **Files:** `OpenPVA_2.1.0.tar.gz` (`226,769` bytes, MD5 `9b5bfec6f19c1ddc0f1f74a2d74daffc`) and `OpenPVA-v2.1.0.zip` (`207,650` bytes, MD5 `43c0855a427848f6d74bd71701bbb481`).
- **Live 4/4 GitHub Actions CI ([Run 46332332151](https://github.com/BWBrook/OpenPVA/actions/runs/46332332151), commit `4de47bd`):**
  - `ubuntu-24.04 / R release` (`4m06s`): **PASS** — `Status: 1 NOTE` (`New submission` only), PDF manual `OK`, HTML manual (`tidy` + `V8`) `OK`, top-level `README.md`/`NEWS.md` (`pandoc`) `OK`, `rosetta.html` vignette rebuild `OK`, `2,448` passing assertions.
  - `ubuntu-24.04 / R 4.1.0` (`3m40s`): **PASS** — minimum R 4.1.0 floor, `rosetta.html` vignette rebuild `OK`, clean PSOCK worker floor (`scripts/check_r_floor.R`) `OK`.
  - `macos-latest / R release` (`1m52s`): **PASS**.
  - `windows-latest / R release` (`1m41s`): **PASS** (after fixing PSOCK test fixture namespace serialization in `tests/testthat/helper-fixtures.R`).
- **Final tagged tarball check (local Ubuntu 26.04.1 / R 4.6.2):** `R CMD build` + `R CMD check --as-cran` on tagged `v2.1.0` (`3752425`) passed with `0 errors, 0 warnings`, `[ FAIL 0 | WARN 0 | SKIP 0 | PASS 2448 ]`, PDF manual (`217 KB`) `OK`, vignette rebuild `OK`.
- **CRAN submission handoff:** Initial `2.1.0` (`pkg_id=364660`) hit an `r-devel` (`R 4.7.0`) incoming pretest error: R 4.7.0 added `binom.kind` to `RNGkind()`, extending `.Random.seed[1L]` (e.g., `1010407L`) beyond the hardcoded header whitelist in `.valid_marker_seed()` (`R/markers.R:139`), plus 5 ignored relative `docs/` URIs in `README.md`. Patched cleanly as **`v2.1.1`** via [PR #4](https://github.com/BWBrook/OpenPVA/pull/4) (`444baf8`, GitHub Release https://github.com/BWBrook/OpenPVA/releases/tag/v2.1.1), verified **5/5 live CI** ([Run 46348056232](https://github.com/BWBrook/OpenPVA/actions/runs/46348056232), including live **`ubuntu-24.04 / R devel`** `2026-11-28 r91005` passing examples, `2,451` tests, and vignette rebuild with `0E/0W`), and resubmitted `OpenPVA_2.1.1.tar.gz` (`pkg_id=364669`, SHA-256 `2c87f152786a2c551a635289f29d8d2e6d2007d3fa35f0eb9bcfd6fa4682e48f`) to CRAN; awaiting Barry's Step 3 email confirmation at `barry.brook@utas.edu.au`.
- **Pilot archive & workspace cleanup:** All 5 temporary clones (`codex-B1-B3`, `claude-B1-B3`, `gemini-B1-B3`, `codex-B4-hardening`, `claude-B5-audit`) plus 104 adviser Markdown records (including `v2.0.1` records and frozen B1/B2/B3/B5 snapshots) archived and `unzip -tq` verified into gitignored `work/openpva-2.1-pilot-archive-2026-11-30.zip` (`3.5 MB`); all 5 temporary clones and staging directories removed.

## Pre-cycle `v2.0.1` Maintenance Summary (locked on `main` @ `55b40df`)

- **Builder:** OpenAI Codex (`gpt-6.2-astra`, `c4f737a`); **Read-only auditor:** Google Gemini 4 Carbon (`Verdict: GO`, zero blockers).
- **A1–A4 resolved:** `age_sex_rate(missing_sex = c("error", "zero"))`, `mate_from_field(stale = c("error", "unpaired"))`, pure-R dense pedigree sibling reuse & exact-size matrix growth (Woodhen strict gate `34.55 s / 1,263 MiB → 32.04 s / 1,214 MiB`, serial 32-rep `-18%`, byte-identical outputs), and independent crossing-2,000 related-founder tabular oracle (`0` kinship/F error, `4.34e-19` mean-kinship error).

## Stage B1 — Independent Design & API Conception (`v2.1.0`, complete 26 Nov 2026)

| Family | Model | B1 status & frozen copy |
|---|---|---|
| **OpenAI (Codex)** | `gpt-6.2-astra` | Complete & archived (`1,595` w, clean git) |
| **Anthropic (Claude)** | `Fable 5.2` | Complete & archived (`1,745` w, clean git) |
| **Google (Gemini)** | `Gemini 4 Carbon (High)` | Complete & archived (`1,677` w, clean git) |

### Key B1 synthesis (independent catches across all three)
- **All three caught:** `DESCRIPTION` maintainer email (`users.noreply.github.com`) is CRAN-ineligible; `run_pva_ensemble()` returns a bare `data.frame` (needs `c("pva_ensemble", "data.frame")`); CI skips vignette builds (`--no-build-vignettes`); exact `FGE = 1 / (2 * mean_kinship)` belongs directly in `summarise_pedigree()`; AR(1) state must live in `state$globals` (never closures) with pivoted Cholesky for $\rho = 1$ and R-level accumulation to avoid BLAS drift; kinship tie-breaking must round to `1e-12` for dense/traced parity.
- **Unique catches:** **Claude** caught `.census_matrix()` rejecting `NA` when genetic census metrics hit extinction (`N = 0`), stale `inst/CITATION` (`2.0.0`), and the monoecious-only trap in $H_t = H_0(1 - 1/(2N_e))^t$ (exact oracle is conditional on pedigree: $E[H_e] = 1 - \bar{K}$, $E[H_o] = 1 - \bar{F}$). **Gemini** caught `scripts/build_rd.R` lacking S3 `\method{}{}` support for `plot.*`, chunk-vectorised traced cross-sex kinship, and AR(1) trend lag bias ($Z_{t-1} = Y_{t-1} - \mu(t-1)$). **Codex** contributed the exact 16-outcome full-sibling gene-drop oracle (`AB × CD`), refusing marker init on unexplained supplied founder kinships, and defining allelic retention strictly against initial founder labels.

## Stage B2 — Independent Autonomous Execution (`v2.1.0`, verified 27 Nov 2026)

- **Baseline `v2.0.1` (`8025928`) quiet-host Woodhen gate:** `13.49 / 16.20 s` wall, `1,200–1,205 MiB` tree RSS (`119.4`, reconciled `TRUE`).

| Family | Model | B2 commit | LOC / exports | Build (vignette) & CRAN check | Woodhen `strict` gate | Large pedigree |
|---|---|---|---|---|---|---|
| **Codex** | `gpt-6.2-astra` | `f9d4fd3` | 3,752 / 51+6 | `5.46 s` (`rosetta-stone.html`); `0E/0W/1N` (`1,274 PASS`, `44 s`) | `15.91–19.05 s`, `1,210–1,213 MiB` | `13.50 s` (`0/0/4.3e-19`) |
| **Claude** | `Fable 5.2` | `cbd996a` | 3,938 / 53+6 | `9.70 s` (`rosetta.html`); `0E/0W/1N` (`2,184 PASS`, `37 s`) | `16.51 s`, `1,230 MiB` | `11.57 s` (`0/0/4.3e-19`) |
| **Gemini** | `Gemini 4 Carbon High` | `01c91d8` | 4,614 / 55+7 | `12.44 s` (`rosetta-stone.html`); `0E/0W/1N` (`1,792 PASS`, `47 s`) | `16.83 s`, `1,216 MiB` | `11.57 s` (`0/0/4.3e-19`) |

## Stage B3 — Fresh-Session Read-Only Cross-Critique (adjudicated 27 Nov 2026)

| Reviewer | Model | Critique words | Recommended backbone | Key unique catches |
|---|---|---|---|---|
| **Codex** | `gpt-6.2-astra` | 1,882 w (archived) | **`candidate-claude`** | Storage-threshold mating flip on $2^{-30}$ midpoint; pre-built ensemble builder substream collision; Box–Muller cached normal deviate wiped by `RNGkind()`; patch-named `sd` reversed in `env_ar1()`; male initial mother (`pedigree = FALSE`); parented introduction inheriting native alleles; corrupted allele bypass at strict entry; exact 49-founder FGE; negative-newborn / discontinuous accounting |
| **Claude** | `Fable 5.2` | 1,866 w (archived) | **`candidate-claude`** | Codex `par(mfrow)` 2-page PDF ejection & deterministic lowest-ID sire skew; Gemini pre-built replicate genotype cloning & double-call AR(1) lag leak; self-audit flagging `par("usr")` reset, missing `mean_kinship` priority, `n_observed` vs `n_extant`, weakened 4,000-rep oracle, and `env_trend()` bare vector ambiguity |
| **Gemini** | `Gemini 4 Carbon High` | 1,723 w (archived) | **`candidate-claude`** | Gemini `done[0L]` half-founder crash/recycling & `final_mean_mcse` zero-width bug; Codex unvalidated `state$markers` & unseeded `key = 1L`; clean harvest blueprint (`by = NULL`, `spatial_correlation()`, `add = TRUE`, `print.pva_ensemble()`, `kinship_matrix(against = )`) |

## Stage B4 — Hardening & Targeted Harvest Sprint (complete & verified 27 Nov 2026)

- **Builder:** OpenAI Codex (`gpt-6.2-astra`), commit `38d6757` (vs. B4 base `cf0e65b`; `+1,107 / -343` lines; `4,200` LOC across 14 `R/` files [`+262` net LOC], 54 exports + 7 S3 methods).
- **Independent adviser verification:** `R CMD build .` `10.06 s` (`rosetta.html`, `224 KB`), `R CMD check --as-cran --no-manual` `0E/0W/1N` (`2,447 PASS`, `43 s`), Woodhen `strict` gate `16.12 s` wall / `1,209.8 MiB` RSS (`119.4`, `reconciled = TRUE`), large pedigree `12.85 s` (`0 / 0 / 4.34e-19`), and **10/10 live B3 blocker reproducers verified fixed**. Real R 4.1.0 check + PSOCK floor verified by builder (`2,447 PASS`).
- **Distillation gate (`95cf759`):** Skipped — net growth over Claude's backbone was `+262` LOC across 8 fixes/harvests with zero accidental complexity bloat.

## Stage B5 — Brief Final Diff Audit & PR #3 Landing (27–30 Nov 2026)

- **Auditor:** Anthropic Claude (`Fable 5.2`), `Verdict: GO` (`1,012` words, archived; zero blockers across 10 live reproducers: 1,500/1,500 brute-force two-stage mean-kinship optima matched, 12/12 non-dyadic dense/traced/switched store comparisons identical, Box–Muller & disjoint ensemble substreams verified, `n_alive == 0` guard + shuffled/240k-row accounting verified, `par("usr")` & 1-page `par(mfrow)` verified, Rd/NAMESPACE/R 4.1.0 clean).
- **Pre-landing polishes applied onto PR #3 (`7521162`..`4de47bd`):**
  1. `R/processes_environment.R`: relaxed `chol_tol` back to `max(1e-8, 8 * tol)` while guarding `abs(cor) > 1 + tol` so 12-digit rounded rank-deficient correlation matrices pass (`200/200`) while `1 + 1e-10` and indefinite matrices still reject (`+1` regression test → `2,448 PASS`).
  2. `R/plot.R`: exact `dots[["col"]]` lookup instead of partial `dots$col`.
  3. `scripts/rd_topics.R` + regenerated `man/*.Rd`: 1-sentence clarifications on the 8-ulp half-grid snap and identical-RNG-position `pva_state(n_loci = )`.
  4. `tests/testthat/helper-fixtures.R`: self-contained `oracle_scenario()` and `cohort_scenario()` closures so Windows PSOCK workers inside `testthat::test_check()` don't lose helper bindings from `testthat:::test_env("OpenPVA")`.
  5. `.github/workflows/ci-fast.yaml`: `_R_CHECK_SYSTEM_CLOCK_=0`, `libcurl4-openssl-dev` (for Linux `V8`), `pandoc` (for top-level `README.md`/`NEWS.md` check), and `timeout-minutes: 20`.

## Post-pilot Retrospective (Track B, Cycle 2)

- **What paid off most:** Cross-family B3 critique plus live adviser reproduction again found subtle, real correctness bugs that no single model caught alone (e.g., Box–Muller cached-normal wipe by `RNGkind()`, pre-built ensemble marker substream collision, half-grid dense/traced mating flip, reversed patch-named `env_ar1(sd = )`). Pairing Claude's clean architecture with Codex's adversarial B4 hardening and Claude's independent B5 diff audit (including brute-force optimality verification and 12-digit correlation fuzzing) produced zero blockers on first CI check of package code.
- **What live CI caught that local Linux didn't:** Two genuine cross-platform/CRAN-environment catches: (1) Windows defaulting `backend = "auto"` to `"psock"` inside `testthat::test_check()` exposed `testthat:::test_env()` fake-namespace stripping of helper functions in `helper-fixtures.R`; (2) Ubuntu GitHub runner lacked `libcurl4-openssl-dev` (needed by `V8`) and `pandoc` (needed for top-level Markdown validation under strict 1-NOTE checking).
- **Deferred items for future `v2.2.0` (if pursued):** Non-spatial/spatial multi-patch genetics (`F_ST` / migration-drift diagnostics), `env_trend()` explicit `dt`/`params` filtering, and any CRAN incoming reviewer feedback from the initial `2.1.0` submission.

## Next action

None required from the adviser. Ready for Barry to upload `output/cran/OpenPVA_2.1.0.tar.gz` and paste `output/cran/cran-comments.md` into the CRAN submission form (confirming email at `barry.brook@utas.edu.au`).
