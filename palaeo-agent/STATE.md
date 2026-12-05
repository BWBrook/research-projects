<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeo-agent
status: Active — Stage B4 verified (Codex 53aecaa passed all gates & 15/15 live probes); Stage B5 read-only diff audit staged for Claude
updated: 2026-12-06
-->

# Current state — `palaeokit` (Track B, rebased from `palaeo-agent`)

Updated: 6 December 2026, Australia/Hobart. **Stage B4 hardening (`53aecaa` by Codex `gpt-6.2-astra`) is complete and independently verified on a clean `git archive` export with `Rscript` absent from `PATH`: all `7/7` `[BLOCKER]` fixes, all `9/9` `[IMPORTANT]` harvests, and every Charter release gate passed. Read-only Stage B5 (`GO / FIX-FIRST`) diff audit workspace (`~/claude/palaeokit-audit`) and `output/ASSIGNMENT-B5.md` are staged for Claude (`Fable 5.2`).**

- **Track:** B — Project rebase & completion (Cycle 1)
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Source repository:** `BWBrook/palaeo-agent` (public GitHub, MIT code / CC BY-SA 4.0 docs; target PyPI package `palaeokit 1.0.0`)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788`
- **Common source baseline:** `e0fbbbeb449b4e01ca06924c2d2fa987ebac9338` (`e0fbbbe`, CI Run `47476461075` `success`)
- **Curated single-commit baseline:** `0dae926ddf0433bb4ab61a19b51f27e57a52e8c5` (`0dae926`, `551` manifest files)
- **Brief & Active Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)

## Stage B4 Independent Verification (`53aecaa` vs `fe8e090` backbone)

Verified directly on clean `git archive 53aecaa` (`work/frozen-B4/B4-VERIFIED-METRICS.md`):
- **Diff & footprint:** `142` files (`+3,978 / -8,862`, net **-4,884** lines; dead `0.2` run bundles pruned); `src/palaeokit/` = `13,736` LOC (`+602` vs `fe8e090`); `tests/` = `7,239` LOC; `guide.md` = **`60`** lines.
- **Oracle index & honesty (`B7`):** `scripts/build_index.py --check` exits `0`; `90` ops (**48 verified / 42 cross-checked / 0 experimental**); `uncovered_variants: {}`; all 7 ported baseline kernels `verified`; `0` `docs/conventions.md` tier contradictions; pure stdlib `oracles/morphometrics/closed_forms.py` and live `vegan::permutest` in `permdisp.r.json` (`4,897 / 5,040` verified live against host `R 4.6.2 / vegan 2.7.6`, plus `chao1` vs `vegan::estimateR`).
- **Offline `pytest` (no R on `PATH`, Python `3.12.13`, NumPy `2.5.5`, SciPy `1.18.1`):**
  - Exported offline (`dielasma.dat` + `llanvirn.dat`, no pandas): **2,405 passed, 17 skipped, 0 failed** in **`30.33 s`**.
  - Supplied all 17 legacy PAST files (`.dat` + `.nex`, no pandas): **2,421 passed, 1 skipped [pandas], 0 failed** (`test_readers.py` 57/57; Codex confirmed 2,422/2,422 with pandas in `30.23 s`).
- **Wheel, sdist & Python 3.11 isolation:** Minimal wheel **`260,355 B`** (`54` files, `guide.md` shipped), sdist **`276,074 B`** (`58` files, `0` forbidden leaks). Isolated minimal venv installs strictly 3 packages (`palaeokit 1.0.0`, `numpy 2.5.5`, `scipy 1.18.1`); cold `import palaeokit` **`0.65–0.69 ms`**; `p.plot()` raises `matplotlib_missing`; Python **`3.11.18`** wheel install & smoke passed.
- **Scaling & summed tree RSS:** `2,000 × 200` assemblage **`0.534 s`** (`bray_curtis` `0.224 s`, down from B2 `0.378 s`), max summed process-tree RSS **`264.6 MiB`** (worker `245.8 MiB`, down from B2 `284.1 MiB`); `500 × 100` CONISS **`0.241 s`** / **`62.6 MiB`** (`< 500 MiB` gate).
- **PAST 5.4 & blind archive:** `compare_past_captures.py` matched **`1,059 / 1,059`** across 13 cases; `r16.dat` exact `46 B` intact.
- **Live checklist probes (`15 / 15` passed):** Every live B1–B7 blocker reproducer and I1–I8 harvest probe passed independently (`path_outside_root` on bare/symlink/outlines, embedded replay after deleting source file, `matrix_alignment`/`count_range`/`invalid_count` intake guards, distinct column-order `record.id`, exact `10^12` int diff & `allow_nan=False`, deterministic `rng=None`, thread-safe `ContextVar`, `rda` `2/24`, `cca` `+inf` `2/6`, `ca` `no_variation`, `rma_groups` `discordant_slope_signs`, `wa` ID alignment, `wapls` comp-1 stability, `mat` `3×3` identity LOO abstention, `permdisp` residual permutation, all 7 free-perm tests refusing ordered data with `ordered_design` on `False`/`"yes"`/`1`, `raup_crick` 50-empty-column `0.0` invariance, `ripley_k` `unsupported_radius`, `lomb_scargle` `n=4` diagnostic, EFA chirality-preserving canonicalisation + `unidentified_phase`, Alroy corrected 3T + `durations` + Marshall `range_ci`, `duplicate_ids="disambiguate"`, `chao1(small_sample=False)`, `nmds.plot(kind="shepard")`, `pca.plot(kind="scree")`, `coniss.plot(ax=axes)`).
- **Non-blocker items surfaced for Stage B5 / pre-landing PR #1:**
  1. Sparse Cartesian variant cells (notably `pk.wa(..., validation="none")`, used in `wa`'s own doctest, plus several other valid non-default pairs) return `record.maturity == "experimental"` + `MaturityWarning` under `maturity_of()`'s exact-tuple lookup. Surfaced explicitly to Claude in Stage B5 for a call on whether to close key standard cells before tagging `v1.0.0`.
  2. `recipes/analyses/expected.json` trips 6 false-positive `gitleaks` hits (`"key": "deduplicated_..."`); resolve before pushing PR #1.
  3. Expand `.github/workflows/tests.yml` to cross-OS/Python matrix + offline minimal wheel check in PR #1, and replace sprint-scoped `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` with permanent `palaeokit 1.0.0` docs.

## Active stage: B5 Read-Only Diff Audit (staged for Claude `Fable 5.2`)

- **Audit workspace:** `~/claude/palaeokit-audit` (remote-free 2-commit clone: `HEAD~1` = `candidate-claude@fe8e090`, `HEAD` = B4 `53aecaa` with exact B4 diff + `output/ASSIGNMENT-B5.md`, `output/B4-VERIFIED-METRICS.md`, `output/B4-report.md`, `output/b4-diff.patch`, `output/CHARTER.md`, hardlinked read-only `resources/`).
- **Deliverable:** `~/claude/palaeokit-audit/output/B5-audit.md` (`GO` or `FIX-FIRST`, `~800–1,200` words, strictly read-only).
- **Next after B5:** If `GO` (or after any tiny surgical fix from `FIX-FIRST`), land onto `BWBrook/palaeo-agent` via history-preserving PR #1 with green cross-OS CI, gitleaks clean, permanent docs, `v1.0.0` tag + GitHub Release + Zenodo DOI, optional unprimed agent-adoption check, and compact cleanup of temporary workspaces via `scripts/archive-pilot-clones.sh --delete-sources`.

## Archive — B2–B3 Independent Comparison (`work/frozen-B2`, `work/frozen-B3`)

| Family | Model | B2 commit | `src/` LOC & Ops | No-R `pytest` (+15 legacy) | Uniform `2000×200` / `CONISS` / tree RSS | B3 Critique (`frozen-B3/`) |
|---|---|---|---|---|---|---|
| **OpenAI (Codex)** | `gpt-6.2-astra` | `2bf9fe3` | **`5,932`** (`26` files) · `66` (`13`/`53`) | **PASS** `452/452` (`21.4 s`) | `0.495 s` / `0.169 s` / **`194.5 MiB`** | Complete (`1,763` w) — votes **Claude**; caught 6 unique blockers |
| **Anthropic (Claude)** | `Fable 5.2` | `fe8e090` | `13,134` (`48` files) · **`90`** (`63`/`27`, auto) | **PASS** `2,318` + `1 skip` (`27.2 s`) | `0.712 s` / `0.177 s` / `284.1 MiB` | Complete (`1,703` w) — votes **Claude**; audited own maturity loopholes |
| **Google (Gemini)** | `Gemini 4 Carbon High` | `48fa17b` | `13,950` (`26` files) · `64` (`53`*/`11`) | **FAIL** `1 fail, 188 pass, 12 skip` | **`0.417 s`** / **`0.128 s`** / `326.1 MiB` | Complete (`1,572` w) — votes **Claude**; caught `raup_crick`, `.plot()`, `morphometrics.exact` |
