# Current state — OpenPVA `v2.2.0` (`GAPPS++` Audit, Track B — B1 complete, awaiting Charter call)

Updated: 30 November 2026, Australia/Hobart. **All three independent B1 `GAPPS++` audits (Codex `gpt-6.2-astra`, Claude `claude-opus-5-5`, Gemini `Gemini 4 Carbon High`) completed cleanly, frozen with SHA-256 hashes, and verified against `OpenPVA 2.1.1` source code. Ready for Barry's `v2.2.0` scope decision before locking the Charter and rebasing B2 workspaces onto `v2.1.1` (`444baf8`) when Fable quota resets.**

- **Track:** B — Project rebase & milestone completion (cycle 3)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA` (`v2.1.0` @ `3752425` used for B1; **`v2.1.1` @ `444baf8`** with `r-devel` fix & 5/5 CI submitted to CRAN `pkg_id=364669` — B2 baseline will export from `v2.1.1` or post-CRAN `main`)
- **B1 curated baseline:** `023dcf335afa8ce15a74a01aa290955fca99d4d2` (`023dcf3`, 83 manifest files, 1 commit, remote-free)
- **Project brief:** [brief.md](brief.md)

## Stage B1 — Independent `GAPPS++` Audits (complete & frozen 30 Nov 2026)

| Family | Model | Words | Git hygiene | Recommended `v2.2.0` focus | Key unique catches (adviser-verified) |
|---|---|---|---|---|---|
| **OpenAI (Codex)** | `gpt-6.2-astra` | 2,465 | Clean (`0` dirty, `1` commit) | **Survey-triggered adaptive management (MSE)** (`survey_process` on substream 5 + `survey_quota`) | Contract drift in `R/process.R:425` (fast mode skips `.validate_transition` count checks despite contract promise) and `lifecycle_process_contract.md:157-160` (substream 3 vs code substream 4); `G_r1_rd2.in` ages before `BIRTH`; `G_r1_rd1.in` has 33 survival symbols; crisp openMSE-style closed-loop survey design with exact binomial-mixture & zero-perturbation oracles. |
| **Anthropic (Claude)** | `claude-opus-5-5` (max reasoning; Fable quota returns for B2+) | 2,464 | Clean (`0` dirty, `1` commit) | **Targeted management, polygynous mating & cross-interval sire retention** (`weights` selector, `assign_process`, `mating_process`, `pva_state(mate_field = )`) | `steps` archived from CRAN (15 Jan 2026) and SLiM 5.2 broke seed reproducibility; Brook 2000 `SL` clamped-normal EV porting trap (`G_r1_rd2.in` `m15surv` exits `[0,1]` in 26% of years); `G_R1_CH.IN` activates `DEPRESS` with `INBREED()` commented out; `newborn_fields` gets `NA` father rows for departed sires; `R/ancestry.R:74-80` unbatched per-dam loop + `G_R1_SW.IN` sits at `max_dense_kinship = 2000`; EMA in `summarise_pva()`. |
| **Google (Gemini)** | `Gemini 4 Carbon High` | 2,441 | Clean (`0` dirty, `1` commit) | **Structured life histories, weighted quotas & rate/matrix foundations** (`state_rate`, `transition/wean/fertility_control`, weighted removals, `mating_process`, `qbeta_norm`, `life_table_metrics`, `.ancestry_pairs` fix) | `shift_logit()` mean bias ($\mathbb{E}[\text{plogis}(\text{qlogis}(0.90) + 0.8 Z)] = 0.865 \neq 0.90$) solved by mean-preserving Gaussian-copula Beta `qbeta_norm()`; `grizzly/model.R:69` misclassifies `mother_id = NA` juveniles as orphans; Woodhen Scenario 3 captive releases forced to unrelated founders; `R/ancestry.R:74-80` bypassing `.graph_block()` (L97); analytical `life_table_metrics()` ($\lambda_1, R_0, T$, stable age) feeding `inbreeding_proxy_process()`. |

### Adviser cross-verification & adjudication (30 Nov 2026)

Directly verified in `OpenPVA 2.1.1` source (`R/ancestry.R:58-120`, `R/processes_management.R:12-105`, `R/process.R:411-506`, `R/scenario.R:285`, `docs/design/lifecycle_process_contract.md:157-160`):
- **All three independently converge on the same core structural picture:**
  1. GAPPS II 1.3 demographic parity is ~90–95% complete; permanently reject DOS/DBF/parser relics, YAML DSL, GUI, and unbenchmarked compiled code.
  2. **Three real technical gaps remain:** (a) unweighted `.pick_rows()` / missing weighted without-replacement count selector + generic individual treatment/state assignment; (b) cross-interval paternity with genetics on (the sole strictly unrealisable pattern under `R/process.R:498-503`) + standalone polygynous `mating_process()`; (c) in-run stochastic surveys polluting demographic RNG (needs isolated L'Ecuyer substream 5).
  3. **Verified maintenance/ergonomic wins:** `.ancestry_pairs()` → `.graph_block()` batching (`R/ancestry.R:74-80`), callable `offspring_sex_bernoulli()` / `litter_categorical()`, `qbeta_norm()`, `life_table_metrics()`, EMA in `summarise_pva()`, contract doc sync (substream 4 & fast-mode wording), and updating `docs/gapps_heritage.md` + `vignettes/rosetta.Rmd` with verified GAPPS II 1.3 fossil facts.
- **Recommended `v2.2.0` Charter direction (pending Barry's call):** Focused two-pillar release (~450–550 net LOC, ~7–8 exports, zero external deps) pairing **Pillar 1 (Claude's lean GAPPS parity + contract completion:** weighted selector, unified `assign_process()`, polygynous `mating_process()`, cross-interval sire retention) + **Pillar 2 (Codex's `GAPPS++` flagship:** substream-5 `survey_process()` + `survey_quota()` closed-loop MSE) + **Pillar 3 (surgical polish:** callable litter/sex helpers, `qbeta_norm()`, `life_table_metrics()`, EMA, `.ancestry_pairs()` batching, doc/fossil corrections) — while deferring purging/empirical alleles, ABC/Sobol calibration, and `terra`/`sf` spatial bridges cleanly to `v2.3+` / companions.

## Next action

Await Barry's gut-check on the `v2.2.0` Charter scope (focused combined Pillars 1–3 vs. a single narrower slice) and CRAN `2.1.1` outcome, then lock `projects/openpva-2.2/charter.md` and rebase the B2 workspaces onto `v2.1.1` (`444baf8`) once Claude Fable quota returns.
