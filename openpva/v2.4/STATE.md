# Current state — OpenPVA `v2.4.0` (Ergonomic Authoring Front-End & Cookbook — Stage B5 Staged)

Updated: 4 December 2026, Australia/Hobart. **Stage B4 hardening & peer harvest complete and independently verified (`bee818d`: 14/14 checklist items, 21/21 live B3 reproducers resolved, 11/11 native `v2.3.0` byte-parity, `3,604` passing assertions, `0E/0W/1N` CRAN check, `17.81 s` vignettes, live `R 4.1.0` verified); fresh Stage B5 `GO / FIX-FIRST` read-only diff audit staged for Claude (`Fable 5.2`).**

- **Track:** B — Project rebase & milestone completion (Cycle 4)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA`
- **Starting tag / curated baseline:** `v2.3.0` (`93903a4ade32afc1b5889c37a694ce4808d9998a`, 5/5 live CI green, Pages live) → curated single-commit baseline `60756cb06504ff8ac3f3021d3c0720cf1b191abf`
- **Project brief & locked Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`openpva-2.4-charter-2026-12-03`)

## Stage B2–B3 Summary (4 Dec 2026)

- All three B2 builds (`codex@999d0ff`, `claude@a5681ed`, `gemini@2662bc0`) converged on the exact 20 new exports (`82` total) and passed `0E/0W/1N` on `R 4.6.2`.
- Stage B3 cross-critique unanimously selected **`candidate-claude@a5681ed`** (`3-0`) as the B4 backbone while exposing 21 concrete defects (all 21 live-reproduced on disk with zero false positives), folded into a 14-item B4 hardening & peer-harvest checklist.

## Stage B4 Independent Verification (`bee818d`, 4 Dec 2026)

- **Builder:** OpenAI Codex (`gpt-6.2-astra`) across 3 clean commits (`18c6c38`, `2008dd4`, `bee818d`) atop `a216ecf` (`candidate-claude@a5681ed`): `32` files, `+1,178 / -425` (net `+297` R LOC → `7,941` total R LOC). Distillation skipped cleanly.
- **API & baseline integrity:** `82` exports, `18` S3 methods (`+S3method(print, pva_parameters)`). `woodhen/model.R`, `grizzly/model.R`, and all `23` original `v2.3.0` test files untouched byte-for-byte.
- **Live B3 reproducers:** **21/21 PASS** on frozen `git archive HEAD` (`bee818d`), including `scenario` param precedence, `litter_poisson(1)` stale-override rejection, Box–Muller cached normal parity (`0.7926958`), disabled factory `0` calls, all 4 field-plan/schedule/survey/initial-census compile errors, scheduled catastrophe flag reset, stratified & finite-band rate checks, scalar dispersal destination recycling, all-female `read.csv()` `"F" -> FALSE`, `ifelse()` logical probabilities, `env_trend(~slope * time)` & anomaly check, `N0 = 0` audit print, positional `patch_counts`, `shift_logit(deviation = 0, probability = rate("s"))` domain check, `evidence.*` disambiguation, distinct literal audits, `init_fun` field defaults, CSV `type = "character"` preservation, and `validation = "fast"` default propagation.
- **Native `v2.3.0` parity:** **11/11 BYTE-IDENTICAL** (grizzly + minimal lifecycle tables, diagrams, census, events).
- **Tests, floor, site, vignettes & CRAN:**
  - `scripts/run_tests.R`: **`3,604` passed, `0` failed/warnings/skips** (`87.8 s`).
  - `scripts/build_rd.R`: **ZERO DIFF**.
  - `scripts/check_r_floor.R`: **PASS** on `R 4.6.2` (and verified by Codex on live `R 4.1.0 (2021-05-18)`).
  - `scripts/build_site.R`: **PASS** (`8` HTML pages including `doc/cookbook.html`).
  - Uniform `litedown::fuse`: `cookbook 4.86 s + rosetta 5.32 s + workflow 7.63 s = 17.81 s`.
  - `_R_CHECK_SYSTEM_CLOCK_=0 R CMD check --as-cran --no-manual`: **`0 errors, 0 warnings, 1 NOTE`** (`New submission` only, `151.03 s`).
- **Counterbalanced 4-arm cold Woodhen `strict` gate (`base, b4, b4, base`, 8 fork workers):**
  - Baseline `v2.3.0`: wall `17.23 / 17.06 s`, summed tree RSS `1,204 / 1,211 MB`, biology `119.4 [108.0–123.6]`, `reconciled = TRUE`.
  - B4 (`bee818d`): wall `17.20 / 18.76 s`, summed tree RSS `1,278 / 1,270 MB` (`+66 MB / +5.5%`, down `~25 MB` from `candidate-claude`'s `1,296–1,299 MB`), biology `119.4 [108.0–123.6]`, `reconciled = TRUE`.

## Stage B5 Diff Audit & B4.1 Surgical Fix (4 Dec 2026)

- **Auditor:** Anthropic Claude (`Fable 5.2`) audited `a216ecf..bee818d` read-only and returned **`Verdict: FIX-FIRST`**:
  - **Blocker `B1` (verified directly in `R/model.R:604-612, 846-847`):** `.resolve()` dropped `used$opaque` and `.compile_step()` passed `user_params[meta$uses]`, silently stripping indirectly read parameters (`cfg <- params; cfg$harsh` ran at survival `1` instead of `0`, yielding `20, 20, 20` vs `20, 0, 0`).
  - **Recommended `P1` (`R/ensemble.R:297, 338-347`, `R/scenario.R:191-205`):** PSOCK authored ensembles packed all compiled member scenarios into shared `payload`, causing `O(N^2)` per-task resending and scanning all expanded members instead of `models`.
  - **Non-blocking stage-stratum refinement (`R/rates.R:170-207`):** Stage-stratified tables (`juvenile 0–1`, `adult 2+`) were falsely rejected by the per-stratum newborn & open-terminal rules even when `step_assign()` transitions stages.
  - **All other seams cleared `GO`:** matching schedules, helper tagging, scheduled catastrophe reset, survey identity, compact `R/rates.R` lookup, cache fingerprint, ensemble precedence, `validation`, and docs.
- **Stage B4.1 staged:** Surgical 3-item fix prompt (`output/ASSIGNMENT-B4-FIX.md`, `SHA-256: 40636e4a...`) placed in Codex's B4 workspace atop `bee818d`.
- **Standing CRAN hold:** `OpenPVA 2.1.1` (`pkg_id=364669`) remains awaiting CRAN human review; `v2.2.0` and `v2.3.0` remain held off CRAN.

## Next action

Run the short Stage B4.1 surgical fix in Codex Desktop (`B1` + `P1` + stage-stratum rate refinement), verify the tiny diff independently (plus quick Fable sign-off), then land PR #7 onto `BWBrook/OpenPVA` (5/5 live CI + Pages redeploy + `v2.4.0` tag + GitHub Release + Zenodo archive + pilot archive cleanup).
