# Current state — OpenPVA `v2.2.0` (`GAPPS++` Core Release, Track B — COMPLETE)

Updated: 2 December 2026, Australia/Hobart. **OpenPVA `v2.2.0` (`GAPPS++` Core Release) is complete, verified 5/5 green on live GitHub Actions CI, merged onto `BWBrook/OpenPVA` `main` (`6483f4a` / `00209f4`), tagged `v2.2.0`, released on GitHub, and archived on Zenodo (`10.5281/zenodo.24735141`). CRAN upload is intentionally held until `OpenPVA 2.1.1` (`pkg_id=364669`) clears CRAN human review. All 5 temporary pilot workspaces have been archived into a single verified 4.5 MB zip and deleted.**

- **Track:** B — Project rebase & milestone completion (cycle 3)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA`
- **Starting tag / B2 baseline:** `v2.1.1` (`444baf82865a69741142a24b6cdee966daa8b267`, CRAN `pkg_id=364669`) → curated B2 baseline `fcc9bef`
- **Project brief & locked Charter:** [brief.md](brief.md), [charter.md](charter.md) (`openpva-2.2-charter-2026-11-30`)

## Released artefacts (2 Dec 2026)

- **Pull request:** `BWBrook/OpenPVA#5` (`9d7a5f5` → merge commit `6483f4a`, 50 files, `+2,752 / -416`)
- **Live CI (Run `46787279253`):** **5/5 green**
  - `ubuntu-24.04 / R release` (PDF manual + HTML Tidy + V8 + Pandoc + strict 1-NOTE gate): `5m 30s` — `success`
  - `ubuntu-24.04 / R devel`: `14m 54s` — `success`
  - `ubuntu-24.04 / R 4.1.0` (`--vanilla` PSOCK floor check): `4m 32s` — `success`
  - `macos-latest / R release`: `3m 07s` — `success`
  - `windows-latest / R release`: `2m 43s` — `success`
- **Release tag & `CITATION.cff` commit:** `v2.2.0` @ `00209f42111b3716779f00110020988f7f9597fb`
- **GitHub Release:** https://github.com/BWBrook/OpenPVA/releases/tag/v2.2.0 (`OpenPVA_2.2.0.tar.gz`, `256,916 B`, SHA-256 `fdfade8161df0f41b558ddb6eb7440bbb15acca9d5d550237c67eb0ff859ba40`)
- **Zenodo archive (published):** https://zenodo.org/record/24735141
  - Version DOI: `10.5281/zenodo.24735141` (`OpenPVA-v2.2.0.zip` `251,230 B`, MD5 `5f7c57463d476aaa81fe30145bda4cad`; `OpenPVA_2.2.0.tar.gz` `256,916 B`, MD5 `084ffefae0998682be3154d24a5ec7fe`)
  - Concept DOI (all versions): `10.5281/zenodo.24521838`
- **CRAN status:** Held intentionally per Barry's direction until `OpenPVA 2.1.1` (`pkg_id=364669`) completes human review.
- **Pilot archive (local gitignored):** `projects/openpva-2.2/work/openpva-2.2-pilot-archive-2026-12-02.zip` (`4.5 MB`, `4,622,071 B`, SHA-256 `2b4d095359a121f5c4983086b66915ba0c913d4311b938002ec224ba008e28f5`, `unzip -tq` clean). All 5 temporary workspaces removed; read-only GAPPS II 1.3 fossil extraction retained in shared resources for future `2.x` work.

## Stage B1–B5 record

- **Fossil archive synthesis (30 Nov 2026):** Mined recovered GAPPS II 1.3 archive (Dec 1993 binary strings, GAPPS II 1.2 syntax spec, 20 Brook et al. 2000 *Nature* `.IN` scripts and 234 `.DBF` schemas) into a read-only factual packet shared identically across all three scientists.
- **B1–B3 (30 Nov – 1 Dec 2026):** Independent B1 audits (Codex `gpt-6.2-astra`, Claude `claude-opus-5-5`, Gemini 4 Carbon High) informed the locked 3-pillar Charter. All three B2 builds (`codex@3799799`, `claude@32aebbb`, `gemini@85776f0`) passed `0E/0W/1N` with the same 6 new exports. Fresh-session B3 critiques (2-to-1 for `candidate-codex`) plus live adviser reproduction selected `candidate-codex` as B4 backbone with a 10-item hardening and peer-harvest checklist.
- **B4 hardening & harvest (`c7f6f67`, 1 Dec 2026):** OpenAI Codex (`gpt-6.2-astra`) closed all 10 items (`+117` net LOC → `4,883` LOC across 17 `R/` files, `60` exports + `7` S3 methods), verified across real R 4.1.0, R 4.6.2, and R-devel `r91005` (both BTPE modes), Woodhen (`15.20 s` R / `1,194 MB` RSS, byte-identical), large pedigree (`2.10 s`, `5.50×`), uniform 12-gen panmictic pedigree (`1.124 s`, `7.97×`), Grizzly (`0.075` / `0.675`), and 10/10 live B3 reproducers. Distillation gate skipped (`+117` LOC).
- **B5 final diff audit (2 Dec 2026):** Anthropic Claude Fable 5.2 returned **`Verdict: GO`** (zero blockers, 999 words) after live-testing traced pedigree recursion (`<= 3.6e-15`), late sire designation (all 8 strict/fast × dense/traced × retention modes), survey/RNG isolation (`110407L` + Box–Muller), bounded mating race laws (`p = 0.087` at `N = 600,000`), and statistical/Rd checks.
- **Pre-landing B5 micro-polishes folded into PR #5 (`9d7a5f5`):**
  1. `pva_population()` and `add_individuals()` now strip vector `names` via `unname()` and reject other attributes at construction (preventing strict-mode crashes and fast-mode retained-sire re-entry rejections on named user columns), plus `.validate_sires()` error precedence and a regression test in `tests/testthat/test-state.R` (`2,916` total assertions PASS).
  2. Added a one-sentence Rd note in `scripts/rd_topics.R` / `man/survey_processes.Rd` documenting deterministic identical detections on repeated standalone `execute_processes()` calls from the same initial state and caller RNG position.

## Cycle 3 retrospective & deferred follow-ups for `v2.3+`

- **What worked especially well:** Mining the primary fossil GAPPS II 1.3 scripts grounded B1 in exact historical evidence (15 `HUNT` ceilings, 33 survival symbols, half-year herd scheduling) rather than secondary memory. Independent multi-model builds again paid off directly: `candidate-codex` provided the cleanest RNG/contract/R-devel backbone, while harvesting Claude's level-batched `R/ancestry.R` delivered a `5.5–8.0×` pedigree speedup and Gemini's `qbeta_norm()` upper-tail guard + `mate_field` founder check caught genuine boundary hazards. Fable's read-only B5 audit caught a real re-entry defect on named user columns in <1,000 words.
- **Non-blocking items deferred to `v2.3+` (from B5):**
  - Mating fallback above `65,536` potential arrivals is `O(males)` per draw (~2.4 min at 33k males × 40k dams).
  - Late custom mate-ID writes verify allocation only (sex checked at reproduction).
  - `qbeta_norm(±2, 0.5, 1e-9)` hits base `stats::qbeta()`'s underflow limit (`3e-9` works).

## Next action

Wait for Barry's `v2.3.0` / `2.x` scope direction (and hold CRAN updates until `OpenPVA 2.1.1` `pkg_id=364669` completes CRAN human review).
