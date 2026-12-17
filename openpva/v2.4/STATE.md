# Current state — OpenPVA `v2.4.1` (Ergonomic Authoring Front-End, Cookbook & Sub-Annual Reporting Patch — COMPLETE)

Updated: 17 December 2026, Australia/Hobart. **OpenPVA `v2.4.1` (patch release built in-house from Maugean skate PVA feedback `BWBrook/maugean-skate-pva@244d14b` and independently challenge-audited by `gpt-6.3-astra`) is complete, verified 5/5 green on live GitHub Actions CI (`Run 49941219636`), merged via PR #8 (`7ca544b` → `b10cd60` / `f636102`), deployed live to GitHub Pages (`https://bwbrook.github.io/OpenPVA/`), tagged `v2.4.1`, released on GitHub, and archived on Zenodo (`10.5281/zenodo.25310813`). CRAN upload remains intentionally held until `OpenPVA 2.1.1` (`pkg_id=364669`) completes human review.**

## `v2.4.1` patch release artefacts (17 Dec 2026)

- **Scope:** Resolved `V25-07` (sub-annual `dt` elapsed-time columns in `summarise_trajectory()` / `summarise_pva()`, `plot.pva_run(time_axis = )`, plus `run_pva_ensemble()` design/summary column disambiguation), `V25-05` (`role` override on `assign_process()` / `step_assign()`, two-line width-aware node wrapping, `.format_dt()` `t + 1/12` loop label, and 2D pill-label deconfliction in `plot.pva_lifecycle()`), `V25-08` (structured-population density calibration docs & delayed/iteroparous/sub-annual tests for `beverton_holt_multiplier()` and `ricker_multiplier()`), and `V25-06` (runtime-varying movement matrix docs & accounted two-patch test). Deferred `V25-01`, `V25-02`, and `V25-04` to `v2.5.0`; closed `V25-03` (safeguard retained).
- **Independent challenge audit:** Read-only **`gpt-6.3-astra`** (`xhigh`, `codex-delegate`) caught three concrete defects before merge—(1) duplicate `dt` column collision in `run_pva_ensemble()`, (2) over-broad sub-annual/iteroparous density-calibration wording in `?density_multipliers`, and (3) identical `P0`/`P1` matrices in the `V25-06` test—plus two Rd wording refinements. All fixed and regression-tested prior to PR #8.
- **Pull request:** `BWBrook/OpenPVA#8` (`7ca544b` → merge commit `b10cd60`, `23` files, `+868 / -94`, `82` exports unchanged, `3,928` passing assertions, `0E / 0W / 1N` local `--as-cran`)
- **Live CI (`Run 49941219636`, HEAD `7ca544b`):** **5/5 green** (`ubuntu-24.04` R release, R devel, R 4.1.0, `macos-latest`, `windows-latest`)
- **Live documentation site:** https://bwbrook.github.io/OpenPVA/ (`HTTP/2 200`, `v2.4.1`, `Run 49942262408` / `49942444385`)
- **Release tag & `CITATION.cff` commit:** `v2.4.1` @ `f63610275738d64e7d08b33d2f4a19344a471c97`
- **GitHub Release:** https://github.com/BWBrook/OpenPVA/releases/tag/v2.4.1 (`OpenPVA_2.4.1.tar.gz`, `813,481 B`, SHA-256 `1bb0766f91501c5109d8fd90c844b9f303b215686dd5c02a01413090ad5205a8`)
- **Zenodo archive (published):** https://zenodo.org/record/25310813
  - Version DOI: `10.5281/zenodo.25310813` (`OpenPVA-v2.4.1.zip` `583,510 B`, MD5 `906905371f7b6b21bac21b2ed4c4bc4a`; `OpenPVA_2.4.1.tar.gz` `813,481 B`, MD5 `82de4a4035fa4fcccd01f90890887cc1`)
  - Concept DOI (all versions): `10.5281/zenodo.24521838`

---

## `v2.4.0` baseline release (4 Dec 2026)

OpenPVA `v2.4.0` was verified 5/5 green on live GitHub Actions CI (`R 4.1.0`, `R release`, `R devel`, macOS, Windows), merged via PR #7 onto `BWBrook/OpenPVA` `main` (`18a19de` / `4ae7f58`), deployed live to GitHub Pages, tagged `v2.4.0`, released on GitHub, and archived on Zenodo (`10.5281/zenodo.24822173`). All 5 temporary pilot workspaces were archived into one verified `7.4 MB` zip and deleted.

- **Track:** B — Project rebase & milestone completion (Cycle 4)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA`
- **Starting tag / curated baseline:** `v2.3.0` (`93903a4ade32afc1b5889c37a694ce4808d9998a`) → curated single-commit baseline `60756cb06504ff8ac3f3021d3c0720cf1b191abf`
- **Project brief & locked Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`openpva-2.4-charter-2026-12-03`)

## Released artefacts (4 Dec 2026)

- **Pull request:** `BWBrook/OpenPVA#7` (`a301523` → merge commit `18a19de`, `55` files, `+5,899 / -224`, `8,000` R LOC, `82` exports, `18` S3 methods, `3,640` passing assertions)
- **Live CI (Run `47301993917`, HEAD `a301523`):** **5/5 green**
  - `ubuntu-24.04 / R release` (PDF manual + HTML Tidy + V8 + Pandoc + strict 1-NOTE gate): `5m 00s` — `success`
  - `ubuntu-24.04 / R devel`: `4m 26s` — `success`
  - `ubuntu-24.04 / R 4.1.0` (`--vanilla` PSOCK floor check): `4m 55s` — `success`
  - `macos-latest / R release`: `4m 09s` — `success`
  - `windows-latest / R release`: `2m 26s` — `success`
- **Live documentation site:** https://bwbrook.github.io/OpenPVA/ (`Run 47302874176`, built `1m 17s` + deployed `9s`, `HTTP/2 200` on `/` and `/doc/cookbook.html`, displaying `v2.4.0`, `82 exports`, and `devtools::install_github` instructions)
- **Release tag & `CITATION.cff` commit:** `v2.4.0` @ `4ae7f5826da440ee93c8c9100be5cf17fef25bf2`
- **GitHub Release:** https://github.com/BWBrook/OpenPVA/releases/tag/v2.4.0 (`OpenPVA_2.4.0.tar.gz`, `797,168 B`, SHA-256 `c2713350f9fbbb3e72d7af9c162e0a80000c450f8527ca08a26785740b594fef`)
- **Zenodo archive (published):** https://zenodo.org/record/24822173
  - Version DOI: `10.5281/zenodo.24822173` (`OpenPVA-v2.4.0.zip` `571,605 B`, MD5 `f7a9bd02d744513a0388a2d534d0189c`; `OpenPVA_2.4.0.tar.gz` `797,168 B`, MD5 `b54829d834f1eb0db83621532586881f`)
  - Concept DOI (all versions): `10.5281/zenodo.24521838`
- **CRAN status:** Held intentionally pending human review of `OpenPVA 2.1.1` (`pkg_id=364669`).
- **Pilot archive (local gitignored):** `projects/openpva/v2.4/work/openpva-2.4-pilot-archive-2026-12-04.zip` (`7.4 MB`, `7,696,921 B`, SHA-256 `55af13147274b11baa2b90169effec28111c255b096f441b98a0e76e48805a18`, `unzip -tq` clean). All 5 temporary workspaces removed; read-only GAPPS II 1.3 fossil reference retained intact.

## Stage B1–B5 Record

- **B1 three-way architectural divergence (3 Dec 2026):** Codex (`gpt-6.2-astra`, minimal 4-export recipe compiler), Claude (`Fable 5.2`, 12-export self-describing `pva_term` algebra on native constructors), and Gemini (`Gemini 4 Carbon High`, 18-export piped `pva_model() |> step_*()` + static `codetools` `~` formula compiler). Barry selected Gemini's piped blueprint + static `~` formula backbone strengthened with Codex's structural ensembles/override provenance and Claude's parameter-evidence audits (`openpva-2.4-charter-2026-12-03`).
- **B2 independent builds & adviser verification (4 Dec 2026):** All three builds (`codex@999d0ff`, `claude@a5681ed`, `gemini@2662bc0`) converged on the exact same 20 new exports (`82` total) and passed `0E/0W/1N` on `R 4.6.2`. Independent adviser probes verified 11/11 native `v2.3.0` parity on `candidate-claude` alone (Codex & Gemini shifted grizzly `autumn_harvest` from `management` to `demography`, and Gemini also cited 7 non-existent helper names in its prose report).
- **B3 cross-critique & 21/21 live reproductions (4 Dec 2026):** Unanimous `3-0` selection of `candidate-claude@a5681ed` as B4 backbone, with every family uniquely catching real release blockers (Codex: silent `scenario` param erasure, Box–Muller cached normal consumption, 4 field-plan/schedule holes, `shift_logit` rate domain; Claude: silent permanent-`TRUE` scheduled catastrophe flag; Gemini: scalar dispersal destination crash, stratified/finite-band rate bypass, `env_trend` formulas, `N0 = 0` print crash, positional `patch_counts`; multi-family: built-in helper `opaque = TRUE` poisoning, all-female CSV `"F" -> FALSE`, logical `ifelse()` probabilities). All 21 defects reproduced live on disk.
- **B4 hardening (`bee818d`) + B5 `FIX-FIRST` (`B1` + `P1`) + B4.1 (`6df596f`, 4 Dec 2026):** Codex (`gpt-6.2-astra`) resolved all 14 checklist items (`21/21` reproducers verified, `11/11` native parity, cold Woodhen RSS trimmed `~25 MB` via compact unstratified `R/rates.R`, live `R 4.1.0` passed). Claude (`Fable 5.2`)'s read-only B5 diff audit cleared all major seams as `GO` while catching one real silent wrong-result blocker (`B1`: indirect `params` callbacks receiving stripped lists), one `O(N^2)` PSOCK ensemble payload resend (`P1`), and a stage-stratified rate-table rejection (`juvenile 0–1`, `adult 2+`). Codex resolved all three in `6df596f` (`10.5×` PSOCK payload drop, `3,640` passing assertions).
- **Pre-merge CI catch (`a301523`):** Live `R 4.1.0` CI caught one genuine `R 4.1.0`-only quirk (`unique()` on a 0-column `data.frame(row.names = 1L)` drops to 0 rows in R 4.1.0 before R 4.2), fixed in `R/rates.R` before 5/5 green CI and merge.

## Cycle 4 Retrospective

- **Highest-value process lesson:** Having **three distinct labs** inspect the same frozen B2 builds in B3 plus a **cross-family B5 diff audit** by the original backbone author caught **four separate silent wrong-result bugs** (`scenario` contrast erasure, permanent scheduled catastrophe flag, built-in helper `opaque` poisoning disabling stale-override checks, and indirect `params` stripping) that unit tests and single-family self-review missed, and live `R 4.1.0` CI caught an R-version-specific `unique()` edge case on 0-column data frames. Every single stage paid for itself directly in scientific correctness.

## Next horizon

- **`v2.5.0` (real-world policy stress test — "learning & building by doing"):** Tasmanian **Maugean skate (*Zearaja maugeana*)** conservation PVA (Macquarie Harbour spatial zones, coastal dispersal/translocation route to Bathurst Harbour, environmental/hypoxia regimes, mortality, headstarting, genetics, and monitoring) using the full `v2.4.0` toolkit.
- **CRAN update:** Submit latest `OpenPVA` to CRAN only once `OpenPVA 2.1.1` (`pkg_id=364669`) clears incoming human review.
