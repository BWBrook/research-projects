# Current state — OpenPVA `v2.2.0` (`GAPPS++` Core Release, Track B — Stage B2 ready)

Updated: 30 November 2026, Australia/Hobart. **Barry approved the Focused Combined `v2.2.0` Charter (Pillars 1–3). Charter locked (`charter.md`), curated B2 baseline rebased cleanly onto `OpenPVA v2.1.1` (`444baf8` -> `fcc9bef`), and all three isolated B2 workspaces (`codex`, `claude`, `gemini`) verified clean and ready for autonomous execution (with Claude returning to Fable once quota resets tomorrow).**

- **Track:** B — Project rebase & milestone completion (cycle 3)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA` (`v2.1.1` @ `444baf82865a69741142a24b6cdee966daa8b267`, CRAN `pkg_id=364669`)
- **B1 curated baseline (from `v2.1.0`):** `023dcf335afa8ce15a74a01aa290955fca99d4d2` (`023dcf3`)
- **B2 curated baseline (rebased onto `v2.1.1`):** `fcc9befacdb2b27142f1e61056530d2b6057e72b` (`fcc9bef`, 83 manifest files, 1 commit, remote-free)
- **Project brief & locked Charter:** [brief.md](brief.md), [charter.md](charter.md) (`openpva-2.2-charter-2026-11-30`)

## Stage B1 — Independent `GAPPS++` Audits (complete & frozen 30 Nov 2026)

| Family | Model | Words | Git hygiene | Recommended `v2.2.0` focus | Key unique catches (adviser-verified) |
|---|---|---|---|---|---|
| **OpenAI (Codex)** | `gpt-6.2-astra` | 2,465 | Clean (`0` dirty, `1` commit) | **Survey-triggered adaptive management (MSE)** (`survey_process` on substream 5 + `survey_quota`) | Contract drift in `R/process.R:425` (fast mode skips `.validate_transition` count checks) and `lifecycle_process_contract.md:157-160` (substream 3 vs 4); `G_r1_rd2.in` pre-birth ageing; `G_r1_rd1.in` 33 survival symbols; crisp openMSE-style survey design & exact binomial-mixture / zero-perturbation oracles. |
| **Anthropic (Claude)** | `claude-opus-5-5` (max reasoning; Fable for B2+) | 2,464 | Clean (`0` dirty, `1` commit) | **Targeted management, polygynous mating & cross-interval sire retention** | `steps` archived from CRAN (15 Jan 2026); SLiM 5.2 seed break; Brook 2000 `SL` clamped-normal EV porting trap; `G_R1_CH.IN` `DEPRESS` with `INBREED()` commented; `newborn_fields` `NA` father rows for departed sires; `R/ancestry.R:74-80` unbatched per-dam loop; EMA in `summarise_pva()`. |
| **Google (Gemini)** | `Gemini 4 Carbon High` | 2,441 | Clean (`0` dirty, `1` commit) | **Structured life histories, weighted quotas & rate/matrix foundations** | `shift_logit()` mean bias near 0/1 solved by `qbeta_norm()`; `grizzly/model.R:69` orphan bug on `mother_id = NA`; Woodhen Scenario 3 captive founder assumption; `R/ancestry.R:74-80` bypassing `.graph_block()`; analytical `life_table_metrics()` ($\lambda_1, R_0, T$, stable age). |

## Locked `v2.2.0` Charter Scope (`openpva-2.2-charter-2026-11-30`)

- **Pillar 1 (GAPPS parity + contract completion):** Shared weighted without-replacement count selector (`weights` on `removal_process()`, `ceiling_process()`, `dispersal_process()`, preserving `*_shortfall`), unified `assign_process()`, standalone polygynous `mating_process()` (exercised in `inst/examples/grizzly/model.R`), and engine-owned cross-interval sire retention (`pva_state(mate_field = )` retaining kinship, marker genotypes, and `newborn_fields` attributes).
- **Pillar 2 (`GAPPS++` flagship):** Substream-5 `survey_process()` + `survey_quota()` closed-loop adaptive management (zero demographic RNG perturbation with feedback disabled).
- **Pillar 3 (statistical, pedigree & doc polish):** Callable `offspring_sex_bernoulli()` / `litter_categorical()`, mean-preserving `qbeta_norm()`, analytical `life_table_metrics()`, expected minimum abundance (`ema`) in `summarise_pva()`, `.ancestry_pairs()` → `.graph_block()` batching + panmictic pedigree benchmark, contract doc sync, and updated GAPPS II 1.3 heritage docs + `vignettes/rosetta.Rmd`.
- **Hard gates:** `NeedsCompilation: no`, `Depends: R (>= 4.1.0)`, pure base/recommended `Imports`, `R CMD check --as-cran --no-manual` (`0E/0W/1N` = `New submission`, vignette `< 15 s`), all 7 verification oracles, zero Woodhen `strict` regression (wall time & summed process-tree RSS), and measured panmictic traced-pedigree speedup.

## Stage B2 — Independent Autonomous Execution (staged 30 Nov 2026)

| Family | Workspace | B2 baseline | Staged files in `output/` | Target output | Status |
|---|---|---|---|---|---|
| **OpenAI (Codex)** | `~/codex/openpva-2.2` | `fcc9bef` (`v2.1.1`) | `CHARTER.md`, `ASSIGNMENT-B2.md`, own `B1-gapps-audit.md` | Local `main` commit + `output/B2-report.md` | **Ready to launch** |
| **Anthropic (Claude)** | `~/claude/openpva-2.2` | `fcc9bef` (`v2.1.1`) | `CHARTER.md`, `ASSIGNMENT-B2.md`, own `B1-gapps-audit.md` | Local `main` commit + `output/B2-report.md` | **Ready to launch (Fable tomorrow)** |
| **Google (Gemini)** | `~/gemini/openpva-2.2` | `fcc9bef` (`v2.1.1`) | `CHARTER.md`, `ASSIGNMENT-B2.md`, own `B1-gapps-audit.md` | Local `main` commit + `output/B2-report.md` | **Ready to launch** |

## Next action

Launch independent Stage B2 sessions for Codex (`gpt-6.2-astra`), Gemini (`Gemini 4 Carbon High`), and Claude (`Fable 5.2`, once quota resets tomorrow); report back when all three have committed locally and saved `output/B2-report.md` so the adviser can independently verify all three snapshots and stage fresh-session Stage B3 cross-critique.
