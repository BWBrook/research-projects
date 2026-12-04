# Current state — OpenPVA `v2.4.0` (Ergonomic Authoring Front-End & Cookbook — Stage B3 Staged)

Updated: 4 December 2026, Australia/Hobart. **Stage B2 complete and independently verified across all three frozen `git archive HEAD` snapshots (`codex@999d0ff`, `claude@a5681ed`, `gemini@2662bc0`); fresh-session Stage B3 cross-critique packets staged and ready to launch.**

- **Track:** B — Project rebase & milestone completion (Cycle 4)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA`
- **Starting tag / curated baseline:** `v2.3.0` (`93903a4ade32afc1b5889c37a694ce4808d9998a`, 5/5 live CI green, Pages live) → curated single-commit baseline `60756cb06504ff8ac3f3021d3c0720cf1b191abf` (`111` manifest files)
- **Project brief & locked Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`openpva-2.4-charter-2026-12-03`)

## Stage B2 Independent Adviser Verification (4 Dec 2026, `R 4.6.2`)

All three frozen builds independently converged on the **exact same 20 new export names** (`82` total exports), preserved untouched `inst/examples/woodhen/model.R`, `inst/examples/grizzly/model.R`, and all 23 baseline test files, and passed `build_rd.R` (zero diff), static `R 4.1.0` / ASCII scans, `check_r_floor.R`, 8-page `litedown` site builds (`cookbook.html` present), and `R CMD check --as-cran --no-manual` (`0 errors / 0 warnings / 1 NOTE` — `New submission` only):

| Metric | Baseline `v2.3.0` (`60756cb`) | `candidate-codex` (`999d0ff`) | `candidate-claude` (`a5681ed`) | `candidate-gemini` (`2662bc0`) |
|---|---:|---:|---:|---:|
| Total `R/*.R` LOC | `4,883` | **`7,007`** | `7,644` | `9,300` |
| Exports / S3 methods | `62 / 12` | `82 / 13` | `82 / 17` | `82 / 15` |
| `scripts/run_tests.R` assertions | `2,973` | `3,177` (`69.8 s`) | **`3,422`** (`78.8 s`) | `3,129` (`83.7 s`) |
| Uniform 3-vignette fuse time | `25.5 s` *(2 vig)* | **`11.48 s`** (`0.85` cb) | `16.61 s` (`4.73` cb) | `16.42 s` (`4.45` cb) |
| Counterbalanced Woodhen wall (2 passes) | `13.12 / 16.06 s` | `16.52 / 16.29 s` | `16.30 / 16.24 s` | `16.05 / 16.25 s` |
| Counterbalanced Woodhen peak tree RSS | `1,201 / 1,202 MB` | **`1,224 / 1,226 MB`** (`+1.9%`) | `1,299 / 1,296 MB` (`+8.0%`) | `1,310 / 1,300 MB` (`+8.6%`) |
| Native `v2.3.0` parity (11 checks incl. grizzly) | — | `7/11` (grizzly harvest role shifted) | **`11/11` byte-identical** | `6/11` (grizzly role + extra native cols) |
| `print(model)` / `print(describe_model)` | — | Missing (raw 147-line / 58-line lists) | Clean (`5` / `18` lines) | Clean (`1` / `35` lines) |
| `compile_scenario(validation = ...)` | — | `c("strict", "fast")` | Logical `TRUE`/`FALSE` | Omitted |

- **Additional verified findings:**
  - All three compiled closures confirmed `FALSE` for runtime `eval()`/`list2env()`.
  - `candidate-claude` (`a5681ed`) exposes explicit native-aligned formals across all `step_*()` builders, `describe_model(..., life_table = ...)`, and 5 equivalence oracles; `candidate-codex` hides most step arguments behind `...`; `candidate-gemini` has inconsistent positional `name` ordering, renamed `breeding`/`litter`, and a **report-vs-code integrity defect** (`B2-report.md` cites 7 non-existent function names such as `dispersal_AgeSex`, `env_normal`, `kinship_F` absent from its `R/`/`vignettes/`/`tests/`).
- **Preliminary adviser lean for B3 challenge:** `candidate-claude` (`a5681ed`) as B4 backbone, with potential targeted harvests from `candidate-codex` (memory footprint / `R/rates.R`, `validation = c("strict", "fast")`, `workflow.Rmd` prose) and `candidate-gemini` (logical-indicator probability coercion, `namespace:OpenPVA` rate binding). All three fresh-session B3 reviewers are explicitly instructed to challenge this lean on evidence.

## Stage B3 status (4 Dec 2026)

- Frozen read-only `output/b3-packet/` (`389` hardlinked files) and byte-identical `output/ASSIGNMENT-B3.md` (`SHA-256: 85d42471...`) staged across all three isolated workspaces (clean `git status`).
- **Standing CRAN hold:** `OpenPVA 2.1.1` (`pkg_id=364669`) remains awaiting CRAN human review; `v2.2.0` and `v2.3.0` remain held off CRAN.

## Next action

Launch **fresh-session, read-only Stage B3 cross-critique** across all three model families (Codex `gpt-6.2-astra`, Claude `Fable`, Gemini `Gemini 4 Carbon (High)`), independently reproduce every claimed blocker on disk, lock the B4 integration & harvest checklist, and proceed to B4 hardening + B5 diff audit.
