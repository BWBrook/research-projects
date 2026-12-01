# Current state — OpenPVA `v2.2.0` (`GAPPS++` Core Release, Track B — Stage B4 ready)

Updated: 1 December 2026, Australia/Hobart. **All three fresh-session B3 critiques completed cleanly, frozen with SHA-256 hashes, and every claimed blocker was live-reproduced by the adviser in R. Backbone adjudicated on direct execution evidence: `candidate-codex` (`3799799`) — exported to clean remote-free Stage B4 hardening workspace `~/codex/openpva-2.2-rc` (`3580b94`) with a verified 10-item hardening & harvest checklist (`output/ASSIGNMENT-B4-HARDENING.md`) and curated peer reference files (`output/harvest-refs/`).**

- **Track:** B — Project rebase & milestone completion (cycle 3)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA` (`v2.1.1` @ `444baf82865a69741142a24b6cdee966daa8b267`, CRAN `pkg_id=364669`)
- **B2 curated baseline (from `v2.1.1`):** `fcc9befacdb2b27142f1e61056530d2b6057e72b` (`fcc9bef`)
- **Project brief & locked Charter:** [brief.md](brief.md), [charter.md](charter.md) (`openpva-2.2-charter-2026-11-30`)

## Stage B2 — Independent Verification Summary (1 Dec 2026)

| Family | Model | B2 commit | `R/` LOC / exports | Build & `--as-cran` check | Woodhen `strict` gate | Large pedigree | Uniform panmictic (`mean_F = 0.002639156231`) |
|---|---|---|---|---|---|---|---|
| **Codex** | `gpt-6.2-astra` | `3799799` | **4,766** (17) / 60+7 | **10.59 s**; `0E/0W/1N` (`2,763 PASS`, + real R 4.1.0 & R-devel `r91005`) | `15.84 s` / `16.91 s` / `1,204 MB` | `3.24 s` (`3.56×`) | `4.792 s` (`1.87×`) / **`213 MB`** |
| **Claude** | `Fable 5.2` | `32aebbb` | 4,899 (15) / 60+7 | 11.65 s; `0E/0W/1N` (`3,857 PASS`) | **`15.62 s` / `16.64 s` / `1,203 MB`** | **`2.62 s` (`4.40×`)** | **`1.670 s` (`5.36×`)** / `239 MB` |
| **Gemini** | `Gemini 4 Carbon High` | `85776f0` | 5,318 (15) / 60+7 | 11.70 s; `0E/0W/1N` (`4,223 PASS`) | `15.82 s` / `16.86 s` / `1,216 MB` | `3.16 s` (`3.65×`) | `1.718 s` (`5.21×`) / `223 MB` |

## Stage B3 — Fresh-Session Cross-Critique & Live Adviser Adjudication (1 Dec 2026)

| Reviewer | Model | Words | Recommended backbone | Key independently verified catches |
|---|---|---|---|---|
| **Codex** | `gpt-6.2-astra` | 1,964 | **`candidate-codex`** | Self-caught standalone R-devel `110407L` survey header fallback to 626-word MT seed & ensemble `binom.kind` cache gap; `claude` `1e308` picker (`60/60`) & subnormal `1e-310` mating overflow (`60/30/0`); `claude` & `gemini` Box–Muller wipe and stale-restart cull; premature `mate_id = 3` & one-way dense slot check; `gemini` exact `z = 40` upper tail (`0.843841`) vs `1.0`. |
| **Claude** | `claude-opus-5-5` | 2,178 | **`candidate-codex`** | Independently selected `candidate-codex` over `candidate-claude`; exposed `claude` `sample.int(prob=)` catastrophic cancellation, Box–Muller loss, stale restart, forged dense kinship bypass, and mistaken `go`/`rd1`/`rd2` proportional-harvest claim; caught `gemini` survey-callback RNG pollution (`cb_iso = FALSE`) and nonexistent report functions; exposed `codex` silent `fecundity[1]` drop and unbatched `.graph_block()`. |
| **Gemini** | `Gemini 4 Carbon High` | 2,021 | `candidate-claude` | Independently reproduced `claude` tampered dense-kinship bypass (`values[2,2] <- 999`, `ids[2] <- NA` passed `strict`), `claude` `mating_process` `m × cap` blowup & reducible `life_table_metrics` (`T = 0.0632 < 1`), `gemini` mid-interval sire retention leak (`mid_sires = 1`), and diagnosed the Woodhen `strict` `+4%` dead-male slicing overhead in `R/process.R`. |

### Live Adviser Reproduction & Backbone Decision

All key blockers were reproduced directly on the frozen installed libraries (`verify-B2/{codex,claude,gemini}/lib`):
- **`candidate-codex` (`3799799`) wins on hard-to-retrofit invariants:** ONLY candidate passing Box–Muller cache preservation on both `run_scenario()` (`TRUE`) and `survey_process(rnorm)` (`TRUE`), ONLY candidate rejecting same-time stale survey restart (`REJECTED` vs `STALE_CULLED`), exact log-exponential weights across `1e-310` to `1e308`, exact dispersal stay-shortfall (`2 + 2 == 4`), tampered dense kinship caught, immediate mid-interval sire release (`mid_sires = 0`), leanest LOC (`4,766`), and real R 4.1.0 + R-devel `r91005` runs.
- **Every `candidate-codex` defect is local and cleanly fixable/harvestable in B4 (10 items):** (1) translate `110407L` standalone survey header + ensemble `binom.kind` dispatch; (2) initial `mate_field` founder check + 2-way dense slot validation; (3) harvest Claude's 64-source level-batched `rowsum(..., reorder = FALSE)` `R/ancestry.R` with Gemini's on-demand levels; (4) `life_table_metrics()` reject `fecundity[1] > 0`, add `plus_group`, guarded stable + cohort generation time; (5) Gemini's `z > 0` `lower.tail = FALSE` upper tail + IEEE-754 boundary guard in `qbeta_norm()`/`beta_shapes()`; (6) bounded log-arrival capacity race + `clear = TRUE` + `unmated_females` in `mating_process()`; (7) `survey_quota(rule, field, on_skip = "error")` (`rule` first) + `ids`, `.field_values()` coercion in `assign_process()`, appended `ema` columns; (8) line-profile & trim Woodhen `strict` dead-male slicing; (9) Claude's half-year herd `rosetta.Rmd` section + contract/NEWS/Rd sync; (10) peer urn/capacity/sire tests & multi-interpreter verification.

## Stage B4 — Hardening & Targeted Harvest Sprint (staged 1 Dec 2026)

- **Builder:** OpenAI Codex (`gpt-6.2-astra`) in clean remote-free clone `~/codex/openpva-2.2-rc` (`3580b94`, exported from `candidate-codex@3799799`)
- **Staged files:** `output/ASSIGNMENT-B4-HARDENING.md`, `output/CHARTER.md`, `output/harvest-refs/` (10 curated peer reference files), read-only `resources/`
- **Planned Stage B5 Auditor:** Anthropic Claude (`Fable 5.2`), fresh read-only `GO / FIX-FIRST` diff audit after B4 verification.

## Next action

Launch Codex (`gpt-6.2-astra`) in `/home/bwbrook/codex/openpva-2.2-rc` against `output/ASSIGNMENT-B4-HARDENING.md`; report back once B4 commits on local `main` and saves `output/B4-hardening-report.md` so the adviser can independently verify all gates and stage Claude Fable's brief read-only Stage B5 diff audit.
