# Project brief — `palaeo-agent` (Track B: Project Rebase & Completion)

- **Track:** B — Project rebase & completion (Cycle 1)
- **Lead scientist:** Barry W. Brook (University of Tasmania)
- **Continuing adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Source repository:** `BWBrook/palaeo-agent` (public GitHub, MIT code / CC BY-SA 4.0 docs)
- **Common source baseline:** `e0fbbbeb449b4e01ca06924c2d2fa987ebac9338` (`e0fbbbe`, rationalised `main`; legacy Sprint 1–15 archive preserved at tag `archive-sprint15-pre-rebase` / `e4092e0`)
- **Curated single-commit baseline:** `0dae926ddf0433bb4ab61a19b51f27e57a52e8c5` (`0dae926`, `551` manifest files + Track B isolation docs + `INPUT.md`)
- **Primary product:** Installable, PyPI-ready native Python ecology & palaeontology toolkit for agent-driven and programmatic scientific work. Tool-first (not paper-shaped).

## Starting state

Earlier turn-by-turn development across 15 sprints (`v0.2.0.dev0`) built a well-tested but narrow native Python core (`18` modules, `6,288` LOC, `733` passing core tests, `numpy`/`scipy`/`pydantic`/`matplotlib` + optional `mcp`) covering seven analytical operations (`rma`, `rma_paired`, `community` + `compare`, `permanova`, `rarefaction`, `count_homogeneity`, `coniss`), declarative `study` bundles, `neotoma_extract`, CLI, MCP server, and a 252-line enforcement `primer.md`. Ahead of Track B, the adviser tagged the full Sprint 1–15 state (`archive-sprint15-pre-rebase` @ `e4092e0`) and retired the closed `evaluation/` harness (`3,527` files, `28.2 MB`), `13` eval/pilot tests, `references/independent/`, ~68 historical sprint reviews/proposals, paused Application 6 intake, and `~167 MB` of local run dumps, reducing `main` to `563` tracked files with `733/733` tests passing.

## North Star and rebase ambition

- **North Star (unchanged):** A native Python toolkit for agent-driven and programmatic ecology and palaeontology (no R runtime or dedicated GUI) providing explicit scientific semantics, honest diagnostics/assumptions, and inspectable reproducible outputs—complementing PAST without treating PAST as a dependency or a ceiling.
- **Three core rebase drivers:**
  1. **Break out of incrementalism:** Replace narrow 1-method-per-sprint accretion with an ambitious, unified architecture that stands up broad PAST-class analytical coverage in working form rapidly, hardens it into an iron-clad verified core, and positions the library to move **well beyond PAST** in later cycles.
  2. **Solve agent adoption friction:** Diagnose honestly why fresh agents defaulted to bespoke `numpy`/`scipy` scripts over the inherited API/primer ceremony, and redesign ergonomics so frontier agents and human scientists choose the toolkit naturally.
  3. **Tool-first, no backwards compatibility:** `v0.2.0.dev0` is pre-release. Scientists are explicitly free to challenge the provisional name (`palaeo-agent`), JSON-spec-first vs. Pythonic API design, `primer`/`study`/`runs`/MCP/CLI architecture, plotting/diagnostics, dependencies, and scalable verification oracles.

## Curated isolation & shared references

- **Isolated remote-free clones:** `~/{codex,claude,gemini}/palaeo-agent` at single-commit baseline `0dae926` (`docs/correspondence/`, `git log`, `origin`, and original `AGENTS.md`/`CLAUDE.md` stripped).
- **Shared read-only PAST pool (`resources/`, hardlinked via `--resources-dir`):** Full 321-page **PAST 5.4 Reference Manual** (`past5manual.pdf`), all **17** legacy 2001 PAST datasets (`legacy-data/`), and archived **14** legacy 2001 PAST vignettes (`vignettes/`). Third-party material; read-only and gitignored.
- **Scientist trio (Desktop-app launch):** Codex (`gpt-6.2-astra`), Claude (`fable` / Fable 5.2), Gemini (`gemini-4-carbon-high`).
