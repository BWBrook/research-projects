# Current state — OpenPVA `v2.4.0` (Ergonomic Authoring Front-End & Cookbook — Stage B4 Staged)

Updated: 4 December 2026, Australia/Hobart. **Stage B3 cross-critique complete (unanimous 3-0 backbone selection of `candidate-claude@a5681ed` + 21/21 claimed defects live-reproduced on disk); fresh Stage B4 hardening & peer-harvest workspace staged for Codex (`gpt-6.2-astra`) with a verified 14-item checklist.**

- **Track:** B — Project rebase & milestone completion (Cycle 4)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA`
- **Starting tag / curated baseline:** `v2.3.0` (`93903a4ade32afc1b5889c37a694ce4808d9998a`, 5/5 live CI green, Pages live) → curated single-commit baseline `60756cb06504ff8ac3f3021d3c0720cf1b191abf` (`111` manifest files)
- **Project brief & locked Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`openpva-2.4-charter-2026-12-03`)

## Stage B2 Independent Verification Summary (4 Dec 2026, `R 4.6.2`)

All three frozen builds converged on the identical 20 new exports (`82` total), left `woodhen/model.R`, `grizzly/model.R`, and all 23 baseline test files untouched, and passed `build_rd.R` (zero diff), static `R 4.1.0`/ASCII scans, `check_r_floor.R`, 8-page `litedown` site builds, and `R CMD check --as-cran --no-manual` (`0E / 0W / 1N` — `New submission` only):

| Metric | Baseline `v2.3.0` (`60756cb`) | `candidate-codex` (`999d0ff`) | `candidate-claude` (`a5681ed`) | `candidate-gemini` (`2662bc0`) |
|---|---:|---:|---:|---:|
| Total `R/*.R` LOC | `4,883` | `7,007` | `7,644` | `9,300` |
| Assertions (`run_tests.R`) | `2,973` | `3,177` | **`3,422`** | `3,129` |
| Uniform 3-vignette fuse | `25.5 s` *(2 vig)* | `11.48 s` | `16.61 s` | `16.42 s` |
| Counterbalanced Woodhen wall / tree RSS | `13.1–16.1 s` / `1,201–1,202 MB` | `16.3–16.5 s` / `1,224–1,226 MB` | `16.2–16.3 s` / `1,296–1,299 MB` | `16.1–16.3 s` / `1,300–1,310 MB` |
| Native `v2.3.0` parity (11 checks) | — | `7/11` | **`11/11` byte-identical** | `6/11` |

## Stage B3 Cross-Critique & Live Adviser Reproduction (4 Dec 2026)

All three critiques (`1,619` Codex, `1,819` Claude, `1,632` Gemini — zero clone modifications) **unanimously selected `candidate-claude@a5681ed`** as the B4 backbone while each family uniquely exposed real release blockers that the others missed. **All 21 claimed defects reproduced live on disk (zero false positives):**

- **Unique to Codex (`gpt-6.2-astra`):** (1) Silent treatment-contrast erasure when a model declares a parameter named `scenario` (`n_end = 20, 20` for `scenario = c(0, 1)`); (2) Box–Muller cached normal consumption on stochastic `init_fun` (`1.7376` vs `0.7927`), double/disabled factory execution, and stochastic factory RNG leakage; (3) 4 field-plan schedule/survey/initial-census validation holes; (4) `shift_logit(deviation = 0, probability = rate("s"))` bypassing `[0, 1]` check, identical `describe_model()` for literal survival `0` vs `1`, `init_fun` dropping `fields` defaults, CSV `type = "character"` `"001" -> 1`, and shared structural-list cache invalidation.
- **Unique to Claude (`Fable 5.2`, self-audit transparently disclosed):** Silent wrong-result bug on scheduled catastrophes (`step_catastrophe(..., when = ~time == 0L)` leaving `storm = TRUE` permanently: `1000 -> 535 -> 258 -> 132`).
- **Unique to Gemini (`Gemini 4 Carbon High`):** (1) Scalar `step_dispersal(destination = ~"south")` crashing mid-run when `> 1` animal moves; (2) stratified (`by`) and finite-band rate-table validation bypass; (3) `env_trend(level = ~slope * time)` rejection and missing `globals.<anomaly>` check; (4) `N0 = 0` `print.pva_model_audit()` crash; (5) positional `patch_counts(patches, "zone")` and `obs$count` in `survey_quota()`.
- **Multi-family catches:** Built-in helpers with constant args (`litter_poisson(1)`) poisoning `opaque = TRUE` and disabling stale-override checks model-wide (Codex + Gemini); all-female `read.csv()` `"F" -> FALSE` failure, logical `ifelse()` probability coercion, duplicate evidence column names, `compile_scenario(validation = c("strict", "fast"))`, `step_process(..., when, uses)`, `R/rates.R` unstratified fast path, and `workflow.Rmd` uncertainty prose (all 3 families).

## Stage B4 status (4 Dec 2026)

- **Integration workspace staged:** Fresh remote-free single-commit clone exported from frozen `candidate-claude@a5681ed` (`a216ecf`), assigned to **OpenAI Codex (`gpt-6.2-astra`)** with the verified 14-item hardening & peer-harvest checklist (`output/ASSIGNMENT-B4.md`, `SHA-256: d06d3552...`) plus read-only `output/baseline-2.3.0/` for cold counterbalanced Woodhen and 11/11 native parity checks.
- **Standing CRAN hold:** `OpenPVA 2.1.1` (`pkg_id=364669`) remains awaiting CRAN human review; `v2.2.0` and `v2.3.0` remain held off CRAN.

## Next action

Launch Stage B4 in Codex Desktop on the fresh B4 integration workspace, verify the completed build on disk (including real cold Woodhen RSS and 11/11 native parity), then run the short read-only `GO / FIX-FIRST` Stage B5 diff audit with Claude (`Fable 5.2`) before landing PR #7 onto `BWBrook/OpenPVA`.
