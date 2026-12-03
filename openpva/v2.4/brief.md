# Project brief — OpenPVA `v2.4.0` (Declarative / GAPPS-Style Authoring Layer & Model-Building Cookbook)

- **Track:** B — Project rebase & milestone completion (Cycle 4, starting clean from released `OpenPVA v2.3.0`)
- **Lead scientist:** Barry W. Brook (University of Tasmania)
- **Source repository:** `BWBrook/OpenPVA` (public GitHub, MIT licence; `v2.3.0` tagged at `93903a4`, live docs at https://bwbrook.github.io/OpenPVA/, Zenodo DOI `10.5281/zenodo.24765302`)
- **Primary product:** Reusable, CRAN-clean, pure-R individual-based PVA package (`OpenPVA 2.4.0`), plus its runnable non-programmer model-building cookbook and synced `litedown` documentation site. Not paper-shaped.

## Objective

Design and deliver a high-signal, transparent **ergonomic authoring front-end** on top of `OpenPVA`'s existing `v2.3.0` pure-R execution engine—bridging the gap between programmatic R closures (ideal for AI agents and package authors) and the clear separation of **parameter inputs / rate tables** from **ordered lifecycle sequences** that made classic tools like **GAPPS** and visual model builders like **STELLA** approachable for conservation ecologists who are not programmers.

Specifically, `v2.4.0` aims to:

1. **Separate model inputs from lifecycle structure** (supporting structured R inputs and/or simple tabular/file-backed parameter tables and scenario overrides) without hidden global mutable state or new runtime dependencies.
2. **Compile transparently into standard `OpenPVA` objects** (`pva_process()`, `scenario_spec()`), allowing seamless mixing with native constructors and custom `pva_process()` escape hatches, full visual inspection via `describe_lifecycle()` / `plot()` / `format_lifecycle()`, and bit-identical execution through `run_scenario()` and `run_pva_ensemble()`.
3. **Make realistic multi-scenario conservation PVAs effortless to author, audit, and vary** (tested against `woodhen`, `grizzly`, and classic Brook et al. 2000 GAPPS idioms so the toolkit is battle-ready ahead of a real-world policy PVA case study planned for `v2.5.0`).
4. **Deliver the non-programmer model-building cookbook** (`litedown::vignette`, intentionally deferred from `v2.3.0`) alongside full Rd/site/agent-guide alignment.

## Standing invariants

- **Single unified pure-R engine:** `NeedsCompilation: no`, `Depends: R (>= 4.1.0)`, `Imports` strictly limited to base and recommended R packages (`codetools, graphics, grDevices, parallel, stats, tools, utils`), `Suggests: litedown, testthat (>= 3.0.0)`, `VignetteBuilder: litedown`.
- **No hidden global mutable state and no engine fork:** Everything authored at the high-level surface compiles to standard `OpenPVA` processes/scenarios and inherits strict cohort accounting, L'Ecuyer-CMRG parallel determinism, and zero demographic RNG pollution.
- **CRAN hold respected:** `OpenPVA 2.1.1` (`pkg_id=364669`) remains in CRAN human review; Stage B1 is strictly read-only architectural conception on isolated clones.
- **No proprietary files in public Git:** Read-only extracted GAPPS II 1.3 text scripts and DBF schemas are attached via local gitignored `resources/` solely as primary historical reference.
