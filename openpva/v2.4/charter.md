# Compact Project Charter — OpenPVA `v2.4.0` (Ergonomic Authoring Front-End & Model-Building Cookbook)

- **Charter ID:** `openpva-2.4-charter-2026-12-03`
- **Track:** B — Project rebase & milestone completion (Cycle 4, Stage B2)
- **Baseline:** `OpenPVA v2.3.0` (`BWBrook/OpenPVA@93903a4`, curated B1/B2 commit `60756cb`, pure base/recommended R, `NeedsCompilation: no`, `Depends: R (>= 4.1.0)`, `62` exports, `12` S3 methods, 5/5 live CI green, live `litedown` Pages site)
- **Product type:** Reusable, CRAN-clean scientific R package (`OpenPVA 2.4.0`) + runnable non-programmer cookbook vignette + synced `litedown` docs site. Not paper-shaped.

---

## 1. North Star & Hard Invariants

Deliver `OpenPVA v2.4.0` as the **Ergonomic Authoring & Model-Building Cookbook** release: give practicing conservation ecologists a clear, transparent way to separate model inputs (parameter-evidence tables, vital-rate tables, initial cohort tables, scenario grids) from an ordered, readable, pipeable lifecycle blueprint (`pva_model() |> step_*()`) using statically compiled pure one-sided `~` formulas—compiling cleanly down to standard `OpenPVA` `pva_process()` and `scenario_spec()` objects with full visual/parameter auditability, zero hidden global state, and zero engine fork.

### Hard invariants (non-negotiable)
1. **Single unified pure-R engine:** `NeedsCompilation: no`, `Depends: R (>= 4.1.0)` (no post-4.1 R syntax anywhere in `R/`, `tests/`, or `vignettes/` — in particular, `|>` without `_` is valid in R 4.1.0, whereas the R 4.2+ pipe placeholder `_` is forbidden). `Imports` stays strictly base and recommended R (`codetools, graphics, grDevices, parallel, stats, tools, utils`); `Suggests: litedown, testthat (>= 3.0.0)`; `VignetteBuilder: litedown`.
2. **Zero hidden global mutable state & zero engine fork:** Every `pva_model` is a pure copy-on-modify S3 value object. Compilation produces standard `pva_process()` and `scenario_spec()` objects executed by the exact existing engine, preserving all `62` `v2.3.0` exports, `12` S3 methods, strict cohort accounting, L'Ecuyer-CMRG serial/fork/PSOCK bit-parity, and substream isolation (markers substreams `2`–`4`, surveys substream `5`).
3. **Static compile-time `~` formula compilation (no runtime `eval()` / `list2env()`, no `.GlobalEnv` capture):** One-sided `~` formulas MUST be statically resolved and rewritten at compile time (using base R + `codetools`) into plain closures bound to a clean namespace/minimal environment with zero `.GlobalEnv` capture, automatically populating exact `requires` and parameter-usage metadata, and running at native closure speed across serial, fork, and `--vanilla` PSOCK workers.
4. **Proportional API & documentation discipline:** Keep the new public surface lean, consistent, and discoverable (~15–20 new exports organized into 3–4 Rd topics via `scripts/rd_topics.R` + `scripts/build_rd.R`), fully synced with `NAMESPACE`, `docs/reference/public_api.md`, `site/_litedown.yml`, `README.md`, `docs/for-agents.md`, and `docs/vision_and_scope.md`.

---

## 2. Essential Deliverables (Pillars 1–4)

### Pillar 1 — Separated Inputs, Blueprint Container & Piped Lifecycle Steps
1. **Inputs, cohort tables & rate tables:**
   - `pva_model()` pure value container holding:
     - `params`: a named R list **or** a parameter-evidence `data.frame` (e.g. from `read.csv()`, with parameter name, value, and optional preserved provenance columns such as `unit`, `source`, `notes`, with clean type handling);
     - `rates`: vital-rate `data.frame` (or named list of tables if warranted) for tabular age/sex/stratum lookups;
     - `init`: initial population supplied as a cohort-count table (supporting common ecologist layouts such as `(age, sex, n)` and `(age, females, males)` plus optional extra columns like `patch_id`), individual founder ledger, `pva_population`, or `init_fun`;
     - `fields`: centralised custom individual column defaults (e.g., `list(mate_id = NA_integer_)`), automatically propagated to initial population, `reproduction_process(newborn_fields, newborn_field_names)`, and `introduction_process(fields, creates)` unless overridden on a step;
     - run/state settings (`name`, `horizon`/`n_steps`, `dt`, `pedigree`, `n_loci`, `mate_field`, `initial_census`).
   - Standalone deterministic cohort-table builder (`cohort_population()` or equivalent clear name) expanding cohort counts into `pva_population()` without manual `rep()` boilerplate.
   - Backwards-compatible enhancement to `age_sex_rate()` (`R/rates.R`) supporting concise age-band shorthand (`"0"`, `"1"`, `"2+"` alongside `age_min`/`age_max`), `sex = "All"`, and optional stratification `by` (e.g. `patch_id` or `stage`), while keeping strict overlap/contiguity validation.
2. **Pipeable step builders (`step_*()`) + seamless escape hatch (`step_process()`):**
   - Ordered, copy-on-modify step builders covering the core lifecycle: `step_environment()`, `step_catastrophe()`, `step_survival()` (covering standard and staged survival cleanly), `step_age()`, `step_pairing()`, `step_mating()`, `step_reproduction()`, `step_dispersal()`, `step_survey()`, `step_remove()`, `step_ceiling()`, `step_introduce()`, `step_assign()`, and `step_census()`. *(You have freedom over exact argument ergonomics and internal factoring provided the surface stays cohesive, consistent, and intuitive.)*
   - **GAPPS-style step modifiers:** Support `when` (interval schedule) and `enabled` (compile-time logical flag or `~param_flag` cleanly including or omitting the step at compilation).
   - **Seamless escape hatch (`step_process()`):** Insert any native `OpenPVA` constructor output, custom `pva_process()`, or `function(params) pva_process(...)` factory at any exact position in the pipeline, honouring `enabled` cleanly.
   - **Pure `~` expressions & `rate()` lookup:** Step arguments accept constants, pure one-sided `~` formulas, or native R callbacks. Inside `~`, symbols resolve cleanly against a strictly disjoint vocabulary: declared `params`, `population` columns (`age`, `sex`, `id`, `mother_id`, `father_id`, `mate_id`, `pedigree_F`, `patch_id`, custom `fields`), upstream `globals`, reserved context scalars (`time`, `dt`, `n_steps`, `N`), `rate("<col>")` vital-rate lookups, and an explicit pure-function allowlist (`OpenPVA` helpers + base math/logic/summary functions). Constructor-time parameters (e.g. `env_ar1(sd = ~env_sd, phi = ~env_phi)`, `litter_poisson(~rate("fecund"))`, `step_pairing(capacity = ~K_pairs)`, `survey_quota(...)`) MUST resolve against compiled/overridden `params`.
   - **Transparent compilation (`compile_scenario()`):** Compiles a `pva_model` (plus optional `overrides`, `n_runs`, `seed`, `name`, `validation`) into a standard `pva_scenario` (`scenario_spec()`) passing `validate_processes()`, preserving native survey (`substream 5`), inbreeding-proxy, and cross-interval sire-retention engine checks intact.

### Pillar 2 — Closure-Free Ensembles, Structural Comparisons & Fail-Fast Diagnostics
1. **Direct model & structural-list support in `run_pva_ensemble()`:**
   - Accept `build = <pva_model>` directly (mapping design columns to parameter overrides and step toggles without writing a custom builder closure).
   - Support **structural model comparison** via `build = list(model_a = m1, model_b = m2, ...)` selected by exact `design$model` column alongside parameter overrides.
   - Add `seed_by = TRUE` to pair all design rows on a single shared replicate seed block (eliminating the dummy `pair = 1L` column) while preserving existing `seed_by = NULL` and `seed_by = "<col>"` semantics.
   - Preflight-validate all design rows before seed allocation, cache lookups, or worker dispatch. Ensure `cache_dir` cache keys reflect bound parameters, rate tables, and compiled model structure so modifying any bound input invalidates stale cached members cleanly.
2. **Pinpointed compile-time fail-fast diagnostics:**
   - Reject at compile time (naming the step, design row where applicable, offending symbol/value, and helpful near-match suggestions where useful) with zero mutation of `.Random.seed`:
     - misspelled or unbound symbols in `~` formulas;
     - name collisions across `params`, `population`, `globals`, and reserved context scalars;
     - unknown, misspelled, or **stale/dead** explicit overrides (including overriding a parameter used *only* by a disabled step, or disabling a step whose written field/global is required downstream);
     - malformed vital-rate tables (age gaps, overlaps, missing modelled sex without explicit policy, direct out-of-`[0, 1]` probability);
     - invalid cohort counts or incomplete custom-field types;
     - imperative/side-effect/non-pure calls inside `~` (`<-`, `<<-`, `=`, `function`, `set.seed`, etc.);
     - `survey_quota` appearing before its corresponding `step_survey` writer.
   - Distinguish declared-but-unused base `model$params` (flagged visibly in model audit, since an `enabled = FALSE` step may legitimately leave a parameter inactive) from unknown/stale *explicit overrides* (always a hard compile-time error).

### Pillar 3 — Visual, Tabular & Parameter-Provenance Auditability
1. **Explicit process roles & lifecycle inspection integration:**
   - Add explicit `role` metadata on built-in `OpenPVA` constructors (extending `pva_process()` backwards-compatibly) so `.lifecycle_role()` prefers declared roles ahead of regex fallbacks (`R/lifecycle.R`).
   - Allow `describe_lifecycle()`, `format_lifecycle()`, and `plot()` to accept `pva_model` directly (without advancing `.Random.seed`), expose compiled equations/formulas and parameter bindings on authored steps, and preserve default `format_lifecycle()` / `plot()` output on native `v2.3.0` models cleanly.
2. **Model & parameter provenance audit (`describe_model()` / `describe_parameters()`):**
   - Provide an inspectable audit returning initial cohort summary, custom fields, compiled step equations, and a structured parameter table showing each parameter's **base value**, **effective overridden value** (when overrides are applied), **consuming steps**, **preserved evidence columns** (`unit`, `source`, etc.), and any unused base parameters—plus optional deterministic `life_table_metrics()` cross-check support where appropriate.

### Pillar 4 — Baseline Polish, Non-Programmer Model-Building Cookbook & Docs Sync
1. **Backwards-compatible `v2.3.0` polish & docs sync:**
   - Where clean and non-breaking, allow plain named lists for `fields` / `newborn_fields` (and condition lists for `census_process(metrics = ...)`) so native constructors benefit alongside `pva_model()`.
   - Fix the 4 missing `requires` in `vignettes/rosetta.Rmd` (`L336–375`).
   - Correct `README.md`'s grizzly example blurb (grizzly harvest and winter birth occur in one interval; `rosetta.Rmd` holds the cross-interval sire retention example) and refresh `README.md`'s Quickstart to showcase the clean `pva_model()` path alongside the native `pva_process()` escape hatch.
   - Keep `inst/examples/woodhen/model.R` and `inst/examples/grizzly/model.R` untouched as native reference oracles.
   - Update `docs/vision_and_scope.md` (aligning the audience statement while preserving the no-YAML-DSL / no-hidden-global-state commitments), `docs/for-agents.md`, `docs/reference/public_api.md`, `NEWS.md`, `DESCRIPTION` (`2.4.0`), `site/_litedown.yml`, and regenerate all `man/*.Rd` via `Rscript --vanilla scripts/build_rd.R`.
2. **Non-programmer Model-Building Cookbook (`vignettes/cookbook.Rmd`, `litedown::vignette`):**
   - Clear, runnable, ecologist-facing guide covering:
     1. Separating CSV/tabular vital rates, parameter-evidence tables, and cohort counts → compiling, visually auditing (`plot()`, `describe_model()` / `describe_parameters()`), and verifying against `life_table_metrics()`.
     2. Environmental stochasticity (`env_ar1`), catastrophes, smooth/filtered-census nonlinear density (including a Brook 2000 `G_R1_SS.IN`-style female-density curve alongside ceilings), and pedigree inbreeding depression.
     3. Seasonal life histories, maternal dependency (closure-free `grizzly`), and two-patch spatial dispersal.
     4. Imperfect surveys (`step_survey` + `survey_quota`) and closure-free paired ensembles (`run_pva_ensemble(..., seed_by = TRUE)`, including structural model comparison and an explicit note that `seed_by` aligns starting replicate streams while `environment_process()` shares substream 0 with demography).
     5. Escape hatch: dropping a custom `pva_process()` cleanly into the middle of an authored pipeline.
   - Keep combined build time of all three vignettes (`rosetta.Rmd`, `workflow.Rmd`, `cookbook.Rmd`) fast for CRAN (`<= 30 s` total, ideally `< 20 s`).

---

## 3. Falsifiable Verification Oracles & Hard Gates (ALL mandatory)

Every candidate MUST implement automated `testthat` tests and verify all five gates on the final local commit:

1. **O1 — Bit-identical compilation-equivalence oracle:**
   - Independent native `v2.3.0` vs. authored `pva_model()` implementations of at least **4 non-trivial models** — (a) README minimal model, (b) `workflow.Rmd` adaptive genetic island (AR(1) + cyclone + density + inbreeding + pedigree + markers + survey/quota), (c) seasonal `grizzly` lifecycle (mating + harvest + orphan mortality + maternal care), and (d) two-patch spatial dispersal + paired multi-scenario / structural ensemble — MUST pass `identical()` on `$census`, `$events`, `$accounting`, `$states` (including kinship & neutral alleles), `$ledgers`, and ensemble summaries.
   - Step-order reversal oracle: with survival `0`, releasing two animals after mortality yields `0` introduced deaths and `2` survivors; reversing the steps yields `2` introduced deaths and `0` survivors.
2. **O2 — Parallel `--vanilla` PSOCK / fork parity & RNG hygiene oracle:**
   - Authored scenarios and ensembles compiled inside isolated local function scopes (zero `.GlobalEnv` bindings) MUST match serial execution bit-for-bit across fork (where supported) and fresh `--vanilla` PSOCK workers (`scripts/check_r_floor.R` extended to include an authored model).
   - `pva_model()`, `compile_scenario()`, `describe_model()`, `describe_parameters()`, `describe_lifecycle()`, and `plot()` MUST preserve caller `.Random.seed` (including absent seed and pending Box–Muller normal state). Passive surveys (substream 5) and neutral markers (substreams 2–4) MUST keep demographic histories bit-identical.
3. **O3 — Fail-fast diagnostics & cache-invalidation oracle:**
   - Automated negative tests confirming crisp compile-time errors (naming step/symbol/value, leaving `.Random.seed` untouched) for every failure class listed in Pillar 2.2 (misspelled formula symbol, namespace collision, unknown override, stale override on disabled step, disabling a step needed downstream, bad vital-rate table/gaps/overlaps/missing sex/probability > 1, bad cohort counts, non-pure `<-`/`<<-`/`function`/`set.seed` in `~`, `survey_quota` before `step_survey`).
   - Verify `run_pva_ensemble(cache_dir = ...)` produces a cache hit on unchanged re-runs and a cache miss after editing a bound parameter or rate table cell.
4. **O4 — Baseline preservation & zero-overhead compilation gate:**
   - Measure unmodified `v2.3.0` baseline FIRST (`scripts/run_tests.R`, `scripts/benchmark_gate.sh` Woodhen `strict` wall time + summed process-tree RSS, and baseline vignette build time).
   - On the final `2.4.0` commit: all existing `v2.3.0` tests pass unmodified; Woodhen `strict` gate shows no material wall-time or summed process-tree RSS regression; and a direct timed benchmark comparing an authored-compiled multi-process model against its bit-identical hand-written native equivalent confirms negligible runtime overhead (verifying static AST compilation, not per-interval `eval()`).
5. **O5 — CRAN, R-floor & site-build gate:**
   - Zero post-R-4.1 syntax (verify via static scan and `--vanilla` check).
   - `Rscript --vanilla scripts/build_rd.R` produces zero git diff afterwards; `Rscript --vanilla scripts/build_site.R` builds `_site/` cleanly including `cookbook.html`.
   - `R CMD build .` and `_R_CHECK_SYSTEM_CLOCK_=0 R CMD check --as-cran --no-manual OpenPVA_2.4.0.tar.gz` pass with **`0 errors, 0 warnings, 1 NOTE` (`New submission` only)**; record individual and combined vignette build times.

---

## 4. Explicit Non-Goals (do NOT build in `v2.4.0`)

- No `v2.5.0` species assessment (Maugean skate) or hardcoded taxon presets.
- No YAML/JSON/TOML/DCF lifecycle DSL, string `parse(text = ...)` mini-language, or GAPPS `.IN`/`.DBF` importer.
- No external runtime `Imports` (`yaml`, `jsonlite`, `rlang`, `dplyr`, `R6`, `shiny`, etc.) and no compiled code (`NeedsCompilation: no`).
- No hidden global mutable state or package-level state machines.
- No GUI / Shiny builder, no ABC/Bayesian calibration, no Sobol sensitivity suite, and no separate environment RNG substream (preserve `v2.3.0`'s documented substreams `0`–`5`).
