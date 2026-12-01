# Current state — OpenPVA `v2.2.0` (`GAPPS++` Core Release, Track B — Stage B5 ready)

Updated: 1 December 2026, Australia/Hobart. **Stage B4 hardening by OpenAI Codex (`gpt-6.2-astra`) committed cleanly at `c7f6f67` (`4,883` LOC across 17 `R/` files [+117 net LOC over B2], `0` dirty, `0` remotes, `0` leaks) and passed 100% of independent adviser verification (`R CMD build` `10.57 s`, `R CMD check --as-cran --no-manual` `0E/0W/1N` = `New submission`, `2,904 PASS`, Woodhen `15.20 s` R / `1,194 MB` RSS, large pedigree `2.10 s` [`5.50×`], uniform 12-gen panmictic pedigree `1.124 s` [`7.97×`], Grizzly exact `0.075`/`0.675`, and 10/10 live B3 blocker reproducers verified fixed). Fresh read-only Stage B5 diff audit workspace staged for Claude Fable 5.2 at `~/claude/openpva-2.2-audit`.**

- **Track:** B — Project rebase & milestone completion (cycle 3)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA` (`v2.1.1` @ `444baf82865a69741142a24b6cdee966daa8b267`, CRAN `pkg_id=364669`)
- **B2 curated baseline (from `v2.1.1`):** `fcc9befacdb2b27142f1e61056530d2b6057e72b` (`fcc9bef`)
- **Project brief & locked Charter:** [brief.md](brief.md), [charter.md](charter.md) (`openpva-2.2-charter-2026-11-30`)

## Stage B2–B3 Summary (1 Dec 2026)

- **B2 builds (independently verified):** `codex@3799799` (`4,766` LOC, `2,763 PASS`, `1.87×` panmictic), `claude@32aebbb` (`4,899` LOC, `3,857 PASS`, `5.36×` panmictic), `gemini@85776f0` (`5,318` LOC, `4,223 PASS`, `5.21×` panmictic). All three passed `0E/0W/1N` with identical 6 new exports.
- **B3 fresh-session critiques & live reproduction:** Codex (`1,964` w) and Claude (`2,178` w) recommended `candidate-codex`; Gemini (`2,021` w) recommended `candidate-claude`. Direct live reproduction confirmed `candidate-codex` was the sole candidate passing Box–Muller preservation (`TRUE/TRUE`), stale-restart rejection, extreme-weight stability (`1e-310` to `1e308`), exact dispersal stay-shortfall, tampered dense kinship checks, and real R 4.1.0 + R-devel `r91005` verification — adjudicated as B4 backbone with a 10-item surgical hardening & peer-harvest checklist.

## Stage B4 — Hardening & Targeted Harvest Sprint (complete & verified 1 Dec 2026)

- **Builder & commit:** OpenAI Codex (`gpt-6.2-astra`), workspace `~/codex/openpva-2.2-rc`, commit **`c7f6f67`** (diff vs. B4 base `3580b94`: 37 files, `+921 / -299` lines; `4,883` LOC across 17 `R/` files [`+117` net LOC over B2], `60` exports + `7` S3 methods, `NeedsCompilation: no`, `0` post-4.1 syntax, `0` leaks, `0` remotes, `0` dirty).
- **Independently verified by adviser (clean `git archive c7f6f67`):**
  - `R CMD build .` (`inst/doc/rosetta.html`, `162 KB`): **`10.57 s`**
  - `_R_CHECK_SYSTEM_CLOCK_=0 R CMD check --as-cran --no-manual`: **`0 errors, 0 warnings, 1 NOTE` (`New submission` only)**, **`2,904 PASS / 0 FAIL / 0 WARN / 0 SKIP`** (`107.0 s` wall), vignette rebuild `OK`.
  - **Woodhen `strict` gate** (`K = 30`, 1,000 × 40 yr, 8 fork): **`15.20 s` R / `16.45 s` wall / `1,194 MB` tree RSS**, `119.4` (`108.0–123.6`), `reconciled = TRUE` (lower RSS than `v2.1.1`'s `1,211 MB`; builder's 12 interleaved ABAB/BABA pairs: `-0.6%` median wall, `+1.0%` RSS, byte-identical census/events/accounting!).
  - **`scripts/benchmark_large_pedigree.R`:** **`2.10 s`** (**`5.50×`** speedup vs. `v2.1.1`'s `11.54 s`; `kinship_error = 0`, `F_error = 0`, `mean_kinship_error = 4.34e-19`).
  - **Uniform 12-gen panmictic traced pedigree (`N = 2,000`):** **`1.124 s` R / `1.47 s` wall / `221 MB` tree RSS**, `mean_F_gen12 = 0.002639156231` exact match (**`7.97×`** speedup vs. `v2.1.1`'s `8.958 s`).
  - **`inst/examples/grizzly/run.R`:** exact **`0.075`** and **`0.675`**.
  - **10/10 live B3 blocker reproducers re-run against `c7f6f67`:** **10/10 PASS** (`110407L` standalone survey `len=7, hdr=110407, warns=0`; premature `mate_id` & 2-way dense slot validation; `qbeta_norm(40, 0.5, 0.01) = 0.8438410024` & `sqrt(0.95*0.05)` rejected; `life_table_metrics` `fec[1]` rejected & reducible `T = NA`, `T = 2.8939 / cohort_T = 3.8829`; `survey_quota` `rule` first + `on_skip = "error"` + `ids` + stale restart rejected; Box–Muller `TRUE/TRUE`; `mating_process(clear = FALSE)` + `unmated_females`; `assign_process` integer coercion; `ema`/`ema_mcse` appended at end; dispersal `2 + 2 = 4` & genuine 6-field `v2.1.1` state compatibility).
  - **Real multi-interpreter suites run by builder:** R 4.1.0 (`2,844 PASS`), R 4.6.2 (`2,904 PASS`), R-devel `4.7.0 r91005` BTPE (`2,852 PASS`), R-devel `4.7.0 r91005` Buggy BTPE (`2,852 PASS`) — plus caught & fixed a source-retaining PSOCK serialization bug on saved survey callbacks.
- **Distillation gate (`95cf759`):** Skipped — net growth is only `+117` LOC over `candidate-codex` across all 10 hardening/harvest items with zero accidental complexity bloat.

## Stage B5 — Brief Final Diff Audit (staged 1 Dec 2026)

- **Auditor:** Anthropic Claude (`Fable 5.2`) in clean remote-free workspace `~/claude/openpva-2.2-audit` (`c7f6f67`, `0` remotes, `0` dirty)
- **Staged files:** `output/B4-diff-3580b94-c7f6f67.patch` (`2,234` lines), `output/B4-hardening-report.md`, `output/CHARTER.md`, `output/ASSIGNMENT-B5-AUDIT.md`
- **Target output:** `output/B5-audit.md` (`<= 1,000` words, **`GO`** or **`FIX-FIRST`**)

## Next action

Launch a fresh read-only Stage B5 session for Claude (`Fable 5.2`) in `/home/bwbrook/claude/openpva-2.2-audit` against `output/ASSIGNMENT-B5-AUDIT.md`; report back once `output/B5-audit.md` lands so we can confirm `GO` (or fold any micro-polish) and decide timing for PR #5 + `v2.2.0` release once CRAN `2.1.1` finishes incoming review.
