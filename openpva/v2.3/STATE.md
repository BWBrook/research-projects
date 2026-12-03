# Current state — OpenPVA `v2.3.0` (In-House Presentation, Visual Inspection & Site Tranche — COMPLETE)

Updated: 3 December 2026, Australia/Hobart. **OpenPVA `v2.3.0` is complete, audited independently by Astra (`gpt-6.2-astra`), verified 5/5 green on live GitHub Actions CI, merged via PR #6 onto `BWBrook/OpenPVA` `main` (`84a0740` / `93903a4`), deployed live to GitHub Pages (`https://bwbrook.github.io/OpenPVA/`), tagged `v2.3.0`, released on GitHub, and archived on Zenodo (`10.5281/zenodo.24765302`). CRAN upload remains intentionally held until `OpenPVA 2.1.1` (`pkg_id=364669`) clears incoming human review.**

- **Execution mode:** In-house iterative cycle (Barry W. Brook + Google Gemini 4 Neon) with a focused read-only cross-lab challenge audit by OpenAI Codex (`gpt-6.2-astra`) via `codex-delegate` — chosen instead of a 3-clone Track B round because the `2.2.0` simulation, RNG, pedigree, and marker core stayed strictly frozen.
- **Source repository:** `BWBrook/OpenPVA`
- **Starting tag:** `v2.2.0` (`00209f42111b3716779f00110020988f7f9597fb`)

## Released artefacts (3 Dec 2026)

- **Pull request:** `BWBrook/OpenPVA#6` (`54df8e5` → merge commit `84a0740`, 32 files, `+2,850 / -142`)
- **Live CI (Run `46820643980`):** **5/5 green** (`ubuntu-24.04 / R release` strict 1-NOTE gate `4m 52s`, `R devel` `4m 13s`, `R 4.1.0` PSOCK floor `5m 24s`, `macos-latest` `3m 03s`, `windows-latest` `3m 03s`)
- **Live documentation site:** https://bwbrook.github.io/OpenPVA/ (`HTTP/2 200`, `Run 47004475879`, built in `1m 11s` with `litedown::pkg_site()` — zero new package dependencies and zero extra bytes in the CRAN tarball)
- **Release tag & metadata commit:** `v2.3.0` @ `93903a4ade32afc1b5889c37a694ce4808d9998a`
- **GitHub Release:** https://github.com/BWBrook/OpenPVA/releases/tag/v2.3.0 (`OpenPVA_2.3.0.tar.gz`, `639,528 B`, SHA-256 `bdbac34e00bb185ccceaa933e6147fb9b1b25e250cc94ee1dc7bfd46fd2e7a4e`)
- **Zenodo archive (published):** https://zenodo.org/record/24765302
  - Version DOI: `10.5281/zenodo.24765302` (`OpenPVA-v2.3.0.zip` `477,528 B`, MD5 `5f58b858fc01ec219fbe11574accb795`; `OpenPVA_2.3.0.tar.gz` `639,528 B`, MD5 `ff1e8b4daacb6d6efb40cfed86406535`)
  - Concept DOI (all versions): `10.5281/zenodo.24521838`
- **CRAN status:** Held intentionally pending human review of `OpenPVA 2.1.1` (`pkg_id=364669`).

## Four Iterative Layers Delivered

1. **Layer 1 — Identity & GitHub front door (`a9f2390`):** Pure-SVG geometric hex logo (`man/figures/logo.png`, `scripts/logo.svg`), reproducible 3-panel paired-CRN README hero figure (`scripts/make_readme_hero.R` → `man/figures/readme-hero.png`), refreshed `README.md` with fixed-height badges, Zenodo Concept DOI in `inst/CITATION`, and updated `docs/vision_and_scope.md`.
2. **Layer 2 — Self-contained `litedown` documentation site (`4a2da57`):** Configured `site/` (`_litedown.yml`, `index.Rmd`, `manual.Rmd`, `articles.Rmd`, `custom.css`), `scripts/build_site.R`, and `.github/workflows/site.yaml` grouping all 62 exports into 7 ecological reference sections with full `Author` + `Agents` credit in the sidebar.
3. **Layer 4 (executed before Layer 3) — Visual lifecycle translation & UX fixes (`519e733`):** Implemented `describe_lifecycle()`, `format_lifecycle()` (`text` / `mermaid` / `dot`), `plot.pva_scenario()`, `plot.pva_lifecycle()`, `print.pva_lifecycle()`, and `[.pva_lifecycle` in `R/lifecycle.R` (pure base R, single-row for `<= 5` steps, 2-row clockwise loop for `>= 6` steps, zero RNG perturbation), plus ergonomic fixes for `shift_logit()` empty `ifelse()`, `[.pva_ensemble` provenance preservation, and `plot.pva_ensemble(col = ...)`.
4. **Layer 3 — Agent guide & lean visual workflow vignette (`7af183b`):** Added `docs/for-agents.md` (exact signatures, common parameter traps, 5-step verification protocol, templates) and `vignettes/workflow.Rmd` (`litedown::vignette`, both vignettes rebuilding cleanly in `28 s`). Held the comprehensive non-programmer model-building cookbook for `v2.4.0`.

## Independent Cross-Lab Challenge Audit (`gpt-6.2-astra`, `93fe8af` / `54df8e5`)

A fast read-only challenge pass via `codex-delegate -m astra` caught 9 concrete defects—all fixed with regression tests before merge:
- `plot.pva_ensemble()` left default `col` scalar before row masking, hiding confidence intervals after member 1 (`R/plot.R`).
- `make_readme_hero.R`, `vignettes/workflow.Rmd`, and `docs/for-agents.md` labelled `seed_by = NULL` ensembles as paired when `seed_by = NULL` assigns independent seeds; switched hero and vignette to explicit `pair = 1L`, `seed_by = "pair"` (verified `length(unique(ens$member_seed)) == 1L`) and regenerated `readme-hero.png`.
- `scripts/build_site.R` lacked a path guard against deleting `site/` or `.` if passed as `out_dir`.
- `plot.pva_ensemble()` failed default `by` when subsetted ensembles dropped one design column; now defaults to `intersect(provenance$design, names(x))`.
- `R/lifecycle.R`: fixed `N_end` vs `N0` label on `pva_run` final states, added `[.pva_lifecycle` stripping lifecycle class on table slices, guarded positive box widths for large `n` (tested up to `n = 39`) and `n = 1` U-loop return arrows, classified `inbreeding_proxy_process()` as `"demography"`, and switched Mermaid double-quote escaping to `#quot;`.
- `docs/for-agents.md`: wrapped population initialisers in `pva_state()`, fixed `beverton_holt_multiplier` (`growth >= 1`), and fixed `mean_inbreeding` column name.

## Retrospective

- **In-house iterative mode + single focused cross-lab challenge worked brilliantly:** Tight visual loops (inspecting actual PNGs and headless Chromium renders) solved design/UX taste far faster than blind 3-clone rounds, while spending 4 minutes on an independent Astra challenge before merge caught two genuine blockers (`plot(ens)` default `col` and `seed_by = NULL` pairing claim) that self-review missed.

## Next horizon

- **`v2.4.0` (return to 3-scientist Track B):** Declarative / GAPPS-style authoring front-end (parameter tables + simplified high-level lifecycle builders compiling cleanly down to standard `OpenPVA` processes without hidden global mutable state) + non-programmer model-building cookbook.
- **`v2.5.0` (real-world policy stress test):** Tasmanian Maugean skate (*Zearaja maugeana*) conservation PVA (Macquarie Harbour spatial zones, coastal dispersal/translocation route to Bathurst Harbour, hypoxia/environmental dynamics, mortality, headstarting, genetics, and monitoring) to stress-test OpenPVA on live policy work.
