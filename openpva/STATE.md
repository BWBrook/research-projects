<!-- project-meta
track: Track B (v2.0–v2.4 cycles)
repo: BWBrook/OpenPVA
status: Released — v2.4.1 on GitHub, Pages & Zenodo (25310813); v2.5 Maugean skate active; CRAN 2.1.1 in review
updated: 2026-12-17
-->

# OpenPVA — Project Index

Updated: 17 December 2026, Australia/Hobart. **Latest release is `v2.4.1` (Sub-annual `dt` reporting & plots, `assign_process()`/`step_assign()` lifecycle roles, `plot.pva_lifecycle()` layout polish, and structured density & dynamic movement docs — live at https://bwbrook.github.io/OpenPVA/, Zenodo DOI `10.5281/zenodo.25310813`, 5/5 live CI green across `R 4.1.0`, `R release`, `R devel`, macOS & Windows, `3,928` passing assertions, `82` exports). CRAN submission remains intentionally held until `OpenPVA 2.1.1` (`pkg_id=364669`) clears incoming human review.**

- **Track:** B — Project rebase & milestone completion (plus in-house `v2.3` presentation cycle)
- **Source repository:** `BWBrook/OpenPVA` (MIT licence)
- **Documentation site:** https://bwbrook.github.io/OpenPVA/
- **Zenodo Concept DOI (all versions):** `10.5281/zenodo.24521838`
- **Adviser:** Gemini 4 Neon

## Release cycles

| Cycle | Focus | Status | Release / DOI | Details |
|---|---|---|---|---|
| [`v2.4/`](v2.4/STATE.md) | Piped `pva_model() \|> step_*()` + static pure `~` formula compiler, closure-free & structural ensembles, parameter-provenance audit, and non-programmer cookbook *(3-scientist Track B)*; plus **`v2.4.1`** patch *(in-house + GPT-6.3 Astra audit)* for sub-annual `dt` reporting/plots, `assign` role override, lifecycle layout polish, and density/movement docs | Closed (`v2.4.0` 4 Dec, `v2.4.1` 17 Dec 2026; CRAN held) | [`v2.4.1`](https://github.com/BWBrook/OpenPVA/releases/tag/v2.4.1) / [`10.5281/zenodo.25310813`](https://doi.org/10.5281/zenodo.25310813) · [`v2.4.0`](https://github.com/BWBrook/OpenPVA/releases/tag/v2.4.0) / [`10.5281/zenodo.24822173`](https://doi.org/10.5281/zenodo.24822173) · [Docs](https://bwbrook.github.io/OpenPVA/) | [STATE.md](v2.4/STATE.md) · [charter.md](v2.4/charter.md) · [brief.md](v2.4/brief.md) |
| [`v2.3/`](v2.3/STATE.md) | Presentation, visual lifecycle translation (`describe_lifecycle()`, `plot.pva_scenario()`, Mermaid/DOT), `litedown` GitHub Pages site, hex logo & hero graphic, `workflow.Rmd`, `docs/for-agents.md`, UX fixes *(in-house + Astra challenge)* | Closed (3 Dec 2026; CRAN held) | [`v2.3.0`](https://github.com/BWBrook/OpenPVA/releases/tag/v2.3.0) / [`10.5281/zenodo.24765302`](https://doi.org/10.5281/zenodo.24765302) · [Docs](https://bwbrook.github.io/OpenPVA/) | [STATE.md](v2.3/STATE.md) |
| [`v2.2/`](v2.2/STATE.md) | `GAPPS++` core release (targeted management, `mating_process()`, sire retention, substream-5 surveys, life tables, EMA, level-batched traced pedigree) | Closed (2 Dec 2026; CRAN held) | [`v2.2.0`](https://github.com/BWBrook/OpenPVA/releases/tag/v2.2.0) / [`10.5281/zenodo.24735141`](https://doi.org/10.5281/zenodo.24735141) | [STATE.md](v2.2/STATE.md) · [charter.md](v2.2/charter.md) |
| [`v2.1/`](v2.1/STATE.md) | Kinship-aware mating, neutral-locus gene drop, correlated environments, base plots, Rosetta vignette (`+ v2.1.1` R-devel CRAN fix) | Closed (30 Nov 2026; `2.1.1` in CRAN review) | [`v2.1.0`](https://github.com/BWBrook/OpenPVA/releases/tag/v2.1.0) / [`10.5281/zenodo.24667167`](https://doi.org/10.5281/zenodo.24667167) · [`v2.1.1`](https://github.com/BWBrook/OpenPVA/releases/tag/v2.1.1) | [STATE.md](v2.1/STATE.md) · [charter.md](v2.1/charter.md) |
| [`v2.0/`](v2.0/STATE.md) | Engine rebase (pure-base-R columnar living state, exact pedigree inbreeding, serial/fork/PSOCK CMRG parity) | Closed (25 Nov 2026) | [`v2.0.0`](https://github.com/BWBrook/OpenPVA/releases/tag/v2.0.0) / [`10.5281/zenodo.24521839`](https://doi.org/10.5281/zenodo.24521839) | [STATE.md](v2.0/STATE.md) · [charter.md](v2.0/charter.md) |

## Upcoming horizon

- **`v2.5/` (real-world policy stress test — driven by [`BWBrook/maugean-skate-pva`](https://github.com/BWBrook/maugean-skate-pva)):** Public-data Tasmanian Maugean skate (*Zearaja maugeana*) conservation PVA scaffolded on 7 Dec 2026 in its own dedicated repository (`archive/` gitignored). First interim feedback (`244d14b`, 16 Dec 2026) resolved `V25-05`, `V25-06`, `V25-07`, and `V25-08` immediately in **`OpenPVA v2.4.1`** (17 Dec 2026), closed `V25-03` (retain strict disabled-step override safeguard), and deferred `V25-01` (pending full-scale pedigree profiling), `V25-02` (`life_table_metrics(dt)`), and `V25-04` (`dt = ~param`) to `v2.5.0`.
