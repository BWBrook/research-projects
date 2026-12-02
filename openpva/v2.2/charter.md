# Compact Project Charter — OpenPVA `v2.2.0` (`GAPPS++` Core Release)

- **Charter ID:** `openpva-2.2-charter-2026-11-30`
- **Track:** B — Project rebase & milestone completion (Cycle 3, Stage B2)
- **Baseline:** `OpenPVA v2.1.1` (`BWBrook/OpenPVA@444baf8`, pure base/recommended R, `NeedsCompilation: no`, `Depends: R (>= 4.1.0)`, `2,451` passing assertions, 5/5 CI green including `r-devel`)
- **Product type:** Reusable, CRAN-clean scientific R package (`OpenPVA 2.2.0`). Not paper-shaped.

---

## 1. North Star & architectural invariants

Complete `OpenPVA v2.2.0` as the pure-R **`GAPPS++`** release: close every verified GAPPS II 1.3 demographic/management parity gap and the sole strictly unrealisable engine limit (cross-interval paternity with genetics enabled), deliver substream-isolated survey-triggered adaptive management (closed-loop MSE), and fold in high-leverage statistical, pedigree-performance, and documentation fixes—without sacrificing the lean, composable, zero-compiler architecture of `OpenPVA 2.1.1`.

### Hard invariants (non-negotiable)
1. **Single unified pure-R engine:** `NeedsCompilation: no`, `Depends: R (>= 4.1.0)` (no post-4.1 R syntax such as `|>` placeholder `_`), `Imports` strictly limited to base and recommended R packages (`codetools, graphics, grDevices, parallel, stats, tools, utils`), `Suggests: litedown, testthat (>= 3.0.0)`, `VignetteBuilder: litedown`.
2. **Existing contracts & determinism preserved:** All `2.1.1` public workflows remain clean; replicate L'Ecuyer-CMRG streams produce **bit-identical** outputs across serial, fork, and PSOCK backends; R 4.1.0 through R-devel (`4.7.0+` `binom.kind` `.Random.seed` headers) all pass cleanly; strict validation reconciles every entry, loss, and declared write.
3. **Zero demographic RNG pollution:** Neither neutral markers (substreams 2–4) nor surveys (substream 5, with feedback disabled) may perturb demographic trajectories, events, pedigrees, or caller `.Random.seed` / Box–Muller cached normal state.
4. **Proportional API discipline:** Target a lean, cohesive public surface (~7–9 new exports/extensions; avoid redundant single-purpose wrapper sprawl). Every exported function must be documented via `scripts/rd_topics.R` + regenerated `man/*.Rd` via `scripts/build_rd.R` and listed in `NAMESPACE` and `docs/reference/public_api.md`.

---

## 2. Essential deliverables (Pillars 1–3)

### Pillar 1 — Targeted management, unified state assignment, polygynous mating & cross-interval sire retention
1. **Weighted without-replacement count selection with shortfall accounting:**
   - Extend `removal_process()`, `ceiling_process()`, and `dispersal_process()` (count-targeted translocation, conserving $N$ and emitting exact `patch_transition` flows) with an optional per-individual non-negative susceptibility `weights` callback (default `NULL` preserves bit-identical `2.1.1` draws).
   - Selection uses sequential weighted sampling without replacement up to available positive-weight eligible individuals; zero-weight rows are never selected; negative or non-finite weights fail fast; all-zero weights with `count > 0` yield zero selections and full `*_shortfall`; `taken + shortfall == requested` holds identically. Document clearly that successive weighted sampling is not strict PPS ($\pi_i \not\propto w_i$).
2. **Unified individual state/treatment assignment (`assign_process()`):**
   - One reusable ordered process updating a typed population field (e.g., contraception expiry/flag, origin/cohort tags, social group ID, stochastic weaning/dependency status) for eligible individuals chosen by `count` (with optional `weights` and `*_shortfall` event), `probability`, or `select`, emitting structured count events without inflating `alive` accounting.
3. **Standalone polygynous / weighted mating event (`mating_process()`):**
   - Records chosen sires into a mate field independently of `reproduction_process()`, supporting `male_capacity` (including `Inf` for unconstrained polygyny), optional per-male selection weights (e.g., dominance or `inbreeding_multiplier()`), and optional `by = "patch_id"` grouping, so seasonal mating can precede mortality cleanly without hand-written processes. Refactor `inst/examples/grizzly/model.R` to use `mating_process()` (preserving model biology and clean verification). Keep `pairing_process()` for 1:1 monogamy and exact kinship assignment.
4. **Engine-owned cross-interval sire retention:**
   - Enable `pva_state()` (e.g. via `mate_field = ` or equivalent declarative state option) to retain kinship slots (both dense and traced stores), neutral-locus genotypes, and sire attributes for departed males still referenced by at least one living female's mate field across interval boundaries.
   - Automatically release retained sire slots/genotypes as soon as no living female references them; never let retained slots exceed currently referenced departed sires.
   - Ensure `newborn_fields` receives retained/departed sire attributes (rather than `NA` father rows) whenever a recorded sire died before birth (both within an interval and across intervals).
   - *Explicit stopping guard:* If cross-interval retention leaks past `.check_parents()`, the kinship/marker release paths, and sire attribute lookup into unrelated engine modules, document the exact boundary and contain it strictly to those seams.

### Pillar 2 — `GAPPS++` flagship: Substream-isolated survey & adaptive management (MSE)
1. **`survey_process()` (L'Ecuyer substream 5):**
   - Draws imperfect individual detections (independent Bernoulli detection probability per eligible living individual, with explicit visit schedule `when`), writes a timestamped observation record into `state$globals.<field>`, and emits visit/detection/skip events through the existing event channel.
   - Uses dedicated replicate **substream 5** (recorded in `provenance` and restored cleanly on return or error), ensuring that attaching `survey_process()` without feedback leaves all seeded demographic histories, pedigrees, and neutral-locus genotypes **bit-identical** across serial, fork, and PSOCK backends.
   - On skipped intervals, emits a skip event and overwrites the observation count with `NA` so stale counts can never silently leak forward.
2. **`survey_quota()` (closed-loop adaptive management adapter):**
   - Returns a count callback consumable by `removal_process()`, `introduction_process()`, or `assign_process()`, reading only the current interval's `state$globals.<field>` observation (failing fast on stale or missing records) and applying a user decision rule `rule(obs, state, context, params)` or explicit `on_skip` policy on non-survey intervals.

### Pillar 3 — Statistical, pedigree-performance & documentation polish
1. **Callable reproduction helpers:** Extend `offspring_sex_bernoulli()` and `litter_categorical()` to accept rate callbacks (vectorised per mother/interval, e.g. stochastic annual sex ratios and age-specific litter distributions as in Brook et al. 2000) while preserving exact backward behaviour for constant inputs.
2. **Mean-preserving correlated Beta draws (`qbeta_norm()`):** Transform standard normal deviates (e.g. from `env_ar1()`) to exact $\text{Beta}(\mu, \sigma)$ rates via `qbeta(pnorm(z), ...)` using `beta_shapes()`, failing fast when $\sigma^2 \ge \mu(1 - \mu)$ (never silently clamping).
3. **Analytical life-table metrics (`life_table_metrics()`):** Compute deterministic Leslie matrix, dominant growth rate $\lambda_1$, $r = \log \lambda_1$, net reproductive rate $R_0$, generation time $T$, stable age distribution, and reproductive values in pure base R for both `post_breeding` and `pre_breeding` timing (directly usable for `inbreeding_proxy_process()` and expected-value validation).
4. **Expected minimum abundance (`ema`):** Add expected minimum abundance (mean across replicates of per-replicate minimum abundance over the evaluated census schedule, with MCSE) to `summarise_pva()`.
5. **Traced-pedigree batching (`R/ancestry.R`):** Batch `.ancestry_pairs()` through `.graph_block()` instead of per-dam scalar R loops (preserving kinship/F agreement to $\le 10^{-13}$), and add a timed panmictic pedigree benchmark (`scripts/benchmark_panmictic_pedigree.R`, e.g. $N = 2{,}000$ crossing `max_dense_kinship` over 10+ generations) measuring wall time and peak tree RSS before vs. after batching.
6. **Contract, heritage & vignette sync:**
   - Fix the two verified contract drifts in `docs/design/lifecycle_process_contract.md` (document substreams `0..5` accurately and align `fast` vs. `strict` validation wording with `R/process.R`).
   - Update `docs/gapps_heritage.md`, `docs/literature/gapps_evidence_review.md`, and `vignettes/rosetta.Rmd` with the verified GAPPS II 1.3 fossil facts (from `resources/GAPPS-II-1.3-FOSSIL-SYNTHESIS.md`: spatial v1.3 edition by Randall Downer / Applied Biomathematics, 16-bit MS-DOS Borland C++, 27 commands, `BEGIN(RUN/YEAR)`, single-locus `ALLELES`, `G_r1_rd1.in` 33 survival symbols, `G_r1_rd2.in` pre-birth ageing) and add a concise runnable `v2.2.0` section in `vignettes/rosetta.Rmd` (keeping total vignette build `< 15 s`).
   - Bump package version to `2.2.0` in `DESCRIPTION` and `NEWS.md`, update `docs/reference/public_api.md`, and regenerate all `man/*.Rd` cleanly via `scripts/build_rd.R`.

---

## 3. Falsifiable verification oracles & hard gates (ALL mandatory)

Every candidate MUST implement automated `testthat` tests and verify all seven gates on the final local commit:

1. **Weighted without-replacement selection oracle:**
   - For small finite urns ($n \le 6, k \le 3$) with heterogeneous weights $(0, w_1, w_2)$, empirical subset/inclusion frequencies over $\ge 20{,}000$ draws match the exact sequential-urn dynamic-programming distribution ($\chi^2$ / within $3\,\text{MCSE}$); zero-weight rows receive zero picks; equal weights match `stats::dhyper()`; `taken + shortfall == requested`; `weights = NULL` is bit-identical to `2.1.1`.
2. **Treatment & translocation oracles:**
   - Sterilising fraction $c$ of breeding females via `assign_process()` yields $\mathbb{E}[\text{births}] = (1 - c) \times$ deterministic matrix expectation within $3\,\text{MCSE}$; count-targeted `dispersal_process()` conserves total $N$ identically and reconciles every `patch_transition` flow.
3. **Polygynous mating & cross-interval posthumous paternity oracle:**
   - With `male_capacity = Inf`, male siring counts match $\text{Multinomial}(n, w/\sum w)$ ($\chi^2$); with finite capacity $c$, no male exceeds $c$ and mated females equal $\min(n_f, c \cdot n_m)$.
   - For a non-inbred full-sibling sire mating in interval $t$, dying in interval $t$, and siring births in interval $t + 1$ (tested with both `dt = 1` and sub-annual `dt = 0.25`): offspring `pedigree_F == 0.25` and pairwise kinships match exact tabular recursion to $< 10^{-13}$ in **both** dense and traced kinship stores; paternal alleles at every locus come exclusively from his two copies; `newborn_fields` receives his non-NA attributes; retained sire slots never exceed referenced departed sires and drop to `0` once no living female references them.
4. **Substream-5 survey & closed-loop MSE oracle:**
   - For two animals with detection probabilities $(1/4, 3/4)$, empirical count frequencies at $(0, 1, 2)$ match $(3/16, 10/16, 3/16)$ within $3\,\text{MCSE}$, and a `survey_quota()` rule introducing 1 animal on a surveyed zero yields exact expected final abundance $2 + 3/16$ within $3\,\text{MCSE}$ (with zero other events).
   - Skipped visits obey `on_skip` and overwrite the observation count with `NA`; stale observations from an earlier interval fail fast.
   - With feedback disabled, attaching `survey_process()` leaves seeded demographic histories, events, pedigrees, and marker genotypes **bit-identical** across serial, fork, and PSOCK backends (and preserves caller `.Random.seed` / Box–Muller state).
5. **Beta-copula, life-table & EMA exact oracles:**
   - `stats::integrate()` verifies marginal $(\mu, \sigma)$ of `qbeta_norm()` to $< 10^{-10}$ across $\mu \in \{0.05, 0.5, 0.95\}$; bivariate `env_ar1(cor = R)` draws match theoretical Spearman $\rho_S = \frac{6}{\pi}\arcsin(\rho/2)$ within MCSE; $\sigma^2 \ge \mu(1 - \mu)$ errors cleanly.
   - `life_table_metrics()` satisfies Euler–Lotka $\sum_x \lambda^{-(x+1)} \ell_x m_x = 1$ to $< 10^{-12}$, $R_0 = 1 \iff \lambda_1 = 1$, and matches stochastic `run_scenario()` means within $3\,\text{MCSE}$ for both `post_breeding` and `pre_breeding` orders.
   - `ema` in `summarise_pva()` matches exact pathwise minimum means on deterministic and stochastic fixtures (including zero-abundance absorbing runs).
6. **R-devel, CRAN & existing-oracle preservation:**
   - All existing `2.1.1` tests (including the 6,000-rep extinction oracle, matrix oracle, R-devel `1010407L` marker header, and PSOCK/fork parity) pass with zero regressions.
   - `R CMD build .` (building `inst/doc/rosetta.html` in `< 15 s`) and `_R_CHECK_SYSTEM_CLOCK_=0 R CMD check --as-cran --no-manual OpenPVA_2.2.0.tar.gz` pass with **`0 errors, 0 warnings, 1 NOTE` (`New submission` only)**.
7. **Baseline-vs-final performance & memory gates (process-tree RSS):**
   - Measure unmodified `v2.1.1` baseline FIRST (`scripts/benchmark_gate.sh` Woodhen `strict`, `K = 30`, `1,000` runs × `40` yr, `8` fork workers; `scripts/benchmark_large_pedigree.R`; and a panmictic crossing-2,000 pedigree timing).
   - On the final `2.2.0` commit: Woodhen `strict` gate shows **no material wall-time or summed process-tree RSS regression** vs. baseline (and identical seeded outputs with new features disabled); `.ancestry_pairs()` batching shows a **material, measured speedup** on panmictic traced pedigrees while preserving `<= 1e-13` oracle accuracy.

---

## 4. Explicit non-goals (do NOT build in `v2.2.0`)

- No compiled C/C++/Fortran code (`NeedsCompilation: no`).
- No non-base/recommended runtime `Imports`.
- No recessive-lethal purging, mutation, linkage, or empirical allele-frequency initialisers (deferred to a dedicated genetics tranche if needed).
- No ABC/Bayesian calibration, Sobol sensitivity suite, `terra`/`sf` raster bridges, YAML lifecycle DSL, or Shiny GUI.
- No separate redundant wrapper sprawl (`fertility_control_process()`, `wean_process()`, `state_rate()`, `schedule_process()` — keep `assign_process()` and ordinary R callbacks lean).
