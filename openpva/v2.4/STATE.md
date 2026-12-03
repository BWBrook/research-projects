# Current state — OpenPVA `v2.4.0` (Declarative / GAPPS-Style Authoring Layer & Cookbook — Stage B1 Staged)

Updated: 3 December 2026, Australia/Hobart. **Stage B1 (independent three-family architectural conception) is staged and ready to launch across Codex, Claude, and Gemini.**

- **Track:** B — Project rebase & milestone completion (Cycle 4)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA`
- **Starting tag / B1 baseline:** `v2.3.0` (`93903a4ade32afc1b5889c37a694ce4808d9998a`, 5/5 live CI green, Pages live) → curated single-commit baseline `60756cb06504ff8ac3f3021d3c0720cf1b191abf` (`111` manifest files)
- **Project brief:** [brief.md](brief.md)

## Stage B1 status (3 Dec 2026)

- **Curated isolation:** Built remote-free, history-free single-commit clones for Codex, Claude, and Gemini (`60756cb`), each hardlinked to the 24 read-only GAPPS II 1.3 historical reference files in gitignored `resources/` and carrying the byte-identical `output/ASSIGNMENT-B1.md` prompt (`SHA-256: 9dff500d...`).
- **Scope of B1:** Independent first-principles architectural proposals for separating model inputs/rate tables from ordered lifecycle sequences in pure base R (`NeedsCompilation: no`, `R >= 4.1.0`, zero hidden global mutable state, transparent compilation to standard `pva_process()` / `scenario_spec()` objects, visual audit integration, and the non-programmer model-building cookbook vignette).
- **Standing CRAN hold:** `OpenPVA 2.1.1` (`pkg_id=364669`) remains awaiting CRAN incoming review; `v2.2.0` and `v2.3.0` remain intentionally held off CRAN.

## Next action

Launch Stage B1 across all three independent scientist families (Codex `gpt-6.2-astra`, Claude `fable`, Gemini `gemini-4-carbon-high`), collect `output/B1-conception.md` from each, compare side by side, and lock the `v2.4.0` B2 Charter before any implementation begins.
