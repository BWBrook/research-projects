# Project brief — OpenPVA `v2.2.0` (`GAPPS++` Capability Audit & Next-Tranche Conception)

- **Track:** B — Project rebase & milestone completion (cycle 3, starting clean from released `OpenPVA v2.1.0`)
- **Lead scientist:** Barry W. Brook (University of Tasmania)
- **Source repository:** `BWBrook/OpenPVA` (public GitHub, MIT license; `v2.1.0` tagged at `3752425`, Zenodo DOI `10.5281/zenodo.24667167`, submitted to CRAN on 30 Nov 2026)
- **Primary product:** Reusable, CRAN-clean, pure-R individual-based PVA package (`OpenPVA`). Not paper-shaped until Barry explicitly triggers a manuscript.

## Objective

Step back after locking `OpenPVA v2.1.0` and conduct an independent, evidence-backed three-family audit cross-mapping:

1. **Original GAPPS II 1.3 (1993) + Brook et al. (2000, *Nature*) fossil evidence** against **`OpenPVA v2.1.0`** — identifying which modelling components are missing, awkward/verbose, already native, or historically obsolete.
2. **Realisability & structural boundaries** — identifying whether any original GAPPS II capability or real-world idiom is unrealisable (or severely strained) under `OpenPVA v2.1.0`'s engine and state contracts.
3. **`GAPPS++` modern modular R IBM-PVA wishlist** — benchmarking against modern conservation PVA practice and designing a ruthlessly prioritised `v2.2.0` core tranche (plus clear boundaries for companion packages and permanent non-goals).

## Standing invariants

- Respect `docs/vision_and_scope.md`: pure base/recommended runtime `Imports`, `NeedsCompilation: no` (unless overwhelming evidence justifies reconsidering), `Depends: R (>= 4.1.0)`, explicit ordered process composition, zero premature platform/DSL/GUI bloat.
- Keep `OpenPVA` `main` quiet until CRAN completes incoming review of `v2.1.0`; Stage B1 is strictly read-only analysis and architectural design.
- Keep proprietary GAPPS II executables and raw third-party binaries out of public Git repositories; stage only clean extracted text scripts and factual technical syntheses in read-only local `resources/`.
