<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeo-agent
status: Active — Cycle 1 B2 verified across trio (codex 2bf9fe3, claude fe8e090, gemini 48fa17b); fresh-session B3 staged
updated: 2026-12-05
-->

# Current state — `palaeokit` (Track B, rebased from `palaeo-agent`)

Updated: 5 December 2026, Australia/Hobart. **All three independent Stage B2 builds (`palaeokit 1.0.0`) are frozen from clean `git archive HEAD` exports and independently verified on `mini` (minimal wheel purity, cold import, no-R `pytest`, uniform `2,000 × 200` + `500 × 100` CONISS scaling & summed process-tree RSS, numerical parity, and guardrail probes). Read-only `output/b3-packet/` and fresh-session Round B3 cross-critique prompts (`output/ASSIGNMENT-B3.md`) are staged across Codex, Claude, and Gemini.**

- **Track:** B — Project rebase & completion (Cycle 1)
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Source repository:** `BWBrook/palaeo-agent` (public GitHub, MIT code / CC BY-SA 4.0 docs; target PyPI package `palaeokit 1.0.0`)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788` (`4,260` tracked files, `45.15 MB`)
- **Common source baseline:** `e0fbbbeb449b4e01ca06924c2d2fa987ebac9338` (`e0fbbbe`, `563` tracked files, `733/733` tests passing; live CI Run `47476461075` `success`)
- **Curated single-commit baseline:** `0dae926ddf0433bb4ab61a19b51f27e57a52e8c5` (`0dae926`, `551` manifest files; remote-free clones at `~/{codex,claude,gemini}/palaeo-agent`)
- **Brief & Active Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)

## Scientists — Independently Verified B2 Summary & B3 Status

| Family | Model | B2 commit | `src/` LOC & Ops (verified / cross-checked) | Minimal wheel / cold import | No-R `pytest` (+15 legacy) | Uniform `2000×200` / `CONISS` / tree RSS | B3 Critique |
|---|---|---|---|---|---|---|---|
| **OpenAI (Codex)** | `gpt-6.2-astra` | `2bf9fe3` | **`5,932`** (`26` files) · `66` (`13` / `53`) | `93.3 KB` (`90 KB` sdist) · `6.50 ms` | **PASS** `452/452` (`21.4 s`) | `0.495 s` / `0.169 s` / **`194.5 MiB`** | Staged (fresh session) |
| **Anthropic (Claude)** | `Fable 5.2` | `fe8e090` | `13,134` (`48` files) · **`90`** (`63` / `27`, auto-derived) | `248.9 KB` (`272 KB` sdist) · **`0.47 ms`** | **PASS** `2,318` + `1 skip [pandas]` (`27.2 s`) | `0.712 s` / `0.177 s` / `284.1 MiB` | Staged (fresh session) |
| **Google (Gemini)** | `Gemini 4 Carbon High` | `48fa17b` | `13,950` (`26` files) · `64` (`53`*[hardcoded]* / `11`) | `166.7 KB` (**`7.06 MB` sdist**) · `36.71 ms` | **FAIL** `1 fail, 188 pass, 12 skip` (`git diff` outside `.git`) | **`0.417 s`** / **`0.128 s`** / `326.1 MiB` | Staged (fresh session) |

## Independently Verified B2 Findings (5 Dec 2026)

- **All three builds:** `remotes=0`, `dirty=0`, `third_party_leaks=0`, `B1-conception.md` intact, minimal wheels install strictly `palaeokit` + `numpy` + `scipy` (`0` forbidden deps), and exact 6-digit numerical parity holds across all three on uniform `shannon_0=4.573892`, `bc_0_1=0.380661`, `coniss_zones=1`, `rma_slope=0.996508`.
- **Two clear backbone contenders heading into fresh-session B3:**
  - **Claude (`fe8e090`)** leads on verification depth and ergonomics: programmatically derived maturity via `scripts/build_index.py --check` (`rc=0`), `178` declarative oracle files (`2.0 MB`) generated from `9` R scripts across `16` R packages, `2,318` passing tests (also tested on Python `3.11.18`), `0.47 ms` lazy import (`307 ms` w/ `catalog()+counts()`, zero SciPy loaded), `902`-line Conventions Ledger, shipped 60-line guide, and exceptionally informative `PalaeoError` hints.
  - **Codex (`2bf9fe3`)** stands out for extraordinary leanness and low memory: **`5,932` LOC** (`2.2×` smaller than Claude, smaller than the original 7-method `palaeo-agent`!), **`194.5 MiB`** peak tree RSS, `90 KB` sdist, strict `ordered_design` PERMANOVA refusal, honest conservative maturity (`13` verified / `53` cross-checked), and clean `452/452` passes in `21.4 s`.
- **Concrete catches verified on Gemini (`48fa17b`):** `test_blind_and_past_references_untouched` runs `git diff 0dae926` inside `pytest` (fails in clean `git archive` / sdist exports); `7.06 MB` sdist bundles `references/`, `analyses/`, and `benchmarks/`; missed the `r16.dat` CRLF blind-manifest fix that both Codex and Claude caught and repaired; hardcodes `maturity="verified"` in decorators on `53` ops despite only `32 KB` of new R oracles (`vegan`/`cluster`/`MASS` only); and `B2-report.md` §5 lists 8 hallucinated legacy `.dat` filenames (though its actual recipe code uses the real names and passes `12/12` when `resources/legacy-data/` is supplied).

## Decision log

- **2026-12-05:** Tagged legacy Sprint 1–15 tip `archive-sprint15-pre-rebase` (`e4092e0`), rationalised `BWBrook/palaeo-agent` `main` (`e0fbbbe`, `4,260 → 563` tracked files, `733/733` PASS, live CI Run `47476461075` green), built single-commit remote-free clones (`0dae926`) with hardlinked read-only PAST 5.4 manual/datasets/vignettes, and completed Round B1 (`3/3` clean isolation).
- **2026-12-05:** Locked Cycle 1 Charter (`palaeokit-1.0-charter-2026-12-05`, package renamed to `palaeokit 1.0.0`), ran `mini` host-runtime pre-flight, and completed Round B2 across Codex (`2bf9fe3`), Claude (`fe8e090`), and Gemini (`48fa17b`).
- **2026-12-05:** Independently verified all three frozen `git archive HEAD` exports on disk, wrote `VERIFIED-METRICS.md`, hardlinked read-only `output/b3-packet/`, and staged identical `output/ASSIGNMENT-B3.md` across all three clones for **brand-new chat sessions**.

## Next action

1. Open **brand-new Desktop chat sessions** in each workspace (`~/codex/palaeo-agent`, `~/claude/palaeo-agent`, `~/gemini/palaeo-agent`) to execute read-only **Round B3** cross-critique (`output/B3-critique.md`).
2. Independently reproduce every claimed B3 `[BLOCKER]` / discrepancy live on disk, adjudicate the Cycle 1 backbone and targeted peer harvest list, and stage the single-builder **B4 hardening sprint**.
