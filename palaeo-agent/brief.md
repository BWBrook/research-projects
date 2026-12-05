# Project brief — `palaeokit` (Track B: Project Rebase & Completion from `palaeo-agent`)

- **Track:** B — Project rebase & completion (Cycle 1)
- **Lead scientist:** Barry W. Brook (University of Tasmania)
- **Continuing adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Source repository:** `BWBrook/palaeo-agent` (public GitHub, MIT code / CC BY-SA 4.0 docs)
- **Target package identity:** **`palaeokit 1.0.0`** (`import palaeokit`, CLI `palaeokit`, optional MCP `palaeokit-mcp`)
- **Common source baseline:** `e0fbbbeb449b4e01ca06924c2d2fa987ebac9338` (`e0fbbbe`, rationalised `main`; legacy Sprint 1–15 archive preserved at tag `archive-sprint15-pre-rebase` / `e4092e0`)
- **Curated single-commit baseline:** `0dae926ddf0433bb4ab61a19b51f27e57a52e8c5` (`0dae926`, `551` manifest files + Track B isolation docs + `INPUT.md`)
- **Active Charter:** [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)
- **Primary product:** Installable, PyPI-ready native Python ecology & palaeontology toolkit (`numpy` + `scipy` core, optional `[plot]` and `[mcp]`) for agent-driven and programmatic scientific work. Tool-first (not paper-shaped).

## Starting state

Earlier turn-by-turn development across 15 sprints (`palaeo-agent v0.2.0.dev0`) built a well-tested but narrow native Python core (`18` modules, `6,288` LOC, `733` passing core tests) covering seven analytical operations (`rma`, `rma_paired`, `community` + `compare`, `permanova`, `rarefaction`, `count_homogeneity`, `coniss`), declarative `study` bundles, `neotoma_extract`, CLI, MCP server, and a 252-line enforcement `primer.md`. Ahead of Track B, the adviser tagged the full Sprint 1–15 state (`archive-sprint15-pre-rebase` @ `e4092e0`) and retired the closed `evaluation/` harness (`3,527` files, `28.2 MB`), `13` eval/pilot tests, `references/independent/`, ~68 historical sprint reviews/proposals, paused Application 6 intake, and `~167 MB` of local run dumps, reducing `main` to `563` tracked files with `733/733` tests passing and live CI green (`47476461075`).

## North Star and Cycle 1 rebase scope

- **North Star (unchanged):** A native Python toolkit for agent-driven and programmatic ecology and palaeontology (no R runtime or dedicated GUI) providing explicit scientific semantics, honest diagnostics/assumptions, and inspectable reproducible outputs—complementing PAST without treating PAST as a dependency or a ceiling.
- **Cycle 1 (`palaeokit 1.0.0`, locked 5 Dec 2026):**
  1. **Native function-first rebuild:** Retire the coercive `primer.md`, `study.py` JSON DSL, and mandatory disk-staging; move guardrails into lightweight immutable semantic containers (`Counts`, `Abundance`, `Occurrences`, `Measurements` + stratigraphic `positions`), fine-grained composable functions, automatic `.record` provenance + opt-in `capture()`/`replay()`, thin CLI, auto-generated `[mcp]`, and a `<= 60`-line Agent Guide.
  2. **Broad iron-clad PAST-class core (~55–65 ops, 12/14 legacy PAST cases + 7 repo analyses):** Port all 7 verified baseline kernels with zero regressions (`verified`) and expand across transforms/dissimilarities, diversity/rarefaction/SQS, ordination/clustering, multivariate tests/indicators, univariate/allometry (incl. Warton multi-group SMA), stratigraphy/ranges/Foote–Alroy rates/time series, morphometrics/spatial/circular, MAT/WA/WA-PLS calibration, and publication `.plot()` figures—with zero `experimental` exports in `v1.0.0`.
  3. **Cycle 2+ (Beyond PAST, explicitly deferred):** Age-model ensemble propagation, h-block CV & random-TF tests, restricted/serial permutations, coverage extrapolation, live/cached PBDB & Neotoma v2 clients, DCA, Unitary Associations, cladistics/phylogenetics, and ¹⁴C calibration.

## Curated isolation & standing trio

- **Isolated remote-free clones:** `~/{codex,claude,gemini}/palaeo-agent` at single-commit baseline `0dae926` (`docs/correspondence/`, `git log`, `origin`, and original `AGENTS.md`/`CLAUDE.md` stripped), plus hardlinked read-only PAST 5.4 manual, 17 legacy datasets, and 14 vignettes under gitignored `resources/`.
- **Default scientist trio (Desktop-app launch on `mini`):** Codex (`gpt-6.2-astra`), Claude (`fable` / Fable 5.2), Gemini (`gemini-4-carbon-high`), with `nectar` available when Linux/Ubuntu checks are needed.
