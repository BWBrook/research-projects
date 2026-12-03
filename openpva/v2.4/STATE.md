# Current state — OpenPVA `v2.4.0` (Ergonomic Authoring Front-End & Cookbook — Stage B2 Staged)

Updated: 3 December 2026, Australia/Hobart. **Stage B1 complete across all three independent model families; Charter locked (`openpva-2.4-charter-2026-12-03`) per Barry's selection; Stage B2 staged and ready to launch.**

- **Track:** B — Project rebase & milestone completion (Cycle 4)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA`
- **Starting tag / curated baseline:** `v2.3.0` (`93903a4ade32afc1b5889c37a694ce4808d9998a`, 5/5 live CI green, Pages live) → curated single-commit baseline `60756cb06504ff8ac3f3021d3c0720cf1b191abf` (`111` manifest files)
- **Project brief & locked Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`openpva-2.4-charter-2026-12-03`)

## Stage B1 summary (3 Dec 2026)

All three scientists delivered strictly isolated, read-only B1 briefs (`60756cb`, zero repo edits) proposing three genuinely distinct authoring paradigms:

- **Codex (`gpt-6.2-astra`, `1,786` words):** Minimal 4-export recipe compiler (`pva_model()`, `pva_step()`, `pva_ref()`, `compile_scenario()`). Strongest on tiny footprint, strict override provenance, and structural model switching (`build = list(...)` via `design$model`); narrow expressiveness ceiling on combined modifiers.
- **Claude (`Fable 5.2`, `1,794` words):** 12-export self-describing `pva_term` algebra plugged directly into native `*_process()` constructors (`pva_inputs()`, `param()`, `field()`, `global()`, `rate()`, `count()`, `during()`, `term()`, `pva_model()`, `as_scenario()`, `describe_parameters()`). Zero duplicate step verbs and zero AST rewriting; noisier Lisp-like syntax (`term(shift_logit, ...)`) for non-programmers.
- **Gemini (`Gemini 4 Carbon High`, `1,864` words):** 18-export piped blueprint compiler (`pva_model() |> step_*() |> compile_scenario()`) with static compile-time pure `~` formula rewriting (`codetools`) into `asNamespace("OpenPVA")`-bound closures, centralised custom `fields` defaults, GAPPS `when`/`enabled` modifiers, and `run_pva_ensemble(..., build = model, seed_by = TRUE)`. Closest to the GAPPS + STELLA vision and highest ecological readability, with zero runtime `eval()` overhead or `.GlobalEnv` PSOCK leaks.

**Decision (Barry, 3 Dec 2026):** Locked **Gemini's piped `pva_model() |> step_*()` + static pure-expression `~` formula compiler** as the Charter backbone, strengthened with **Codex's** structural model switching (`design$model`) + base-vs-overridden provenance and **Claude's** `describe_parameters()` evidence table + plain-list `fields`/`newborn_fields` + explicit `role` tags + verified `v2.3.0` doc/example fixes.

## Stage B2 status (3 Dec 2026)

- **Staged identically across all three clones (`60756cb`, clean `git status`):**
  - `output/CHARTER.md` (`SHA-256: 6f05c395...`)
  - `output/ASSIGNMENT-B2.md` (`SHA-256: da4e5816...`, including verified host pre-flight: `R 4.6.2`, `codetools 0.2.20`, `litedown 1.0`, `testthat 3.3.2`, `--vanilla` note for `~/.Rprofile`, and `^resources$` `.Rbuildignore` note)
- **Standing CRAN hold:** `OpenPVA 2.1.1` (`pkg_id=364669`) remains awaiting CRAN incoming review; `v2.2.0` and `v2.3.0` remain intentionally held off CRAN.

## Next action

Launch Stage B2 across all three independent scientist workspaces (Codex `gpt-6.2-astra`, Claude `Fable`, Gemini `Gemini 4 Carbon (High)`), collect the three frozen builds and `output/B2-report.md` reports, run independent adviser verification (O1–O5 + real R 4.1.0/R-devel checks), and stage fresh-session B3 cross-critique.
