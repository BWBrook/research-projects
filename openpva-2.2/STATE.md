# Current state — OpenPVA `v2.2.0` (`GAPPS++` Core Release, Track B — Stage B3 ready)

Updated: 1 December 2026, Australia/Hobart. **All three B2 builds (`codex@3799799`, `claude@32aebbb`, `gemini@85776f0`) completed cleanly, passed independent adviser build/`--as-cran` checks (`0E/0W/1N` = `New submission`, exact same 6 new exports, `NeedsCompilation: no`, zero post-4.1 syntax), matched Grizzly & 12-gen panmictic pedigree `mean_F` identically, and delivered 1.87×–5.36× panmictic traced-pedigree speedups. Fresh-session read-only B3 cross-critique packets (`output/b3-packet/` + `output/ASSIGNMENT-B3.md`) are staged across all three workspaces.**

- **Track:** B — Project rebase & milestone completion (cycle 3)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA` (`v2.1.1` @ `444baf82865a69741142a24b6cdee966daa8b267`, CRAN `pkg_id=364669`)
- **B2 curated baseline (from `v2.1.1`):** `fcc9befacdb2b27142f1e61056530d2b6057e72b` (`fcc9bef`, 83 manifest files, 1 commit, remote-free)
- **Project brief & locked Charter:** [brief.md](brief.md), [charter.md](charter.md) (`openpva-2.2-charter-2026-11-30`)

## Stage B1 — Independent `GAPPS++` Audits (complete & frozen 30 Nov 2026)

- **Codex (`gpt-6.2-astra`):** `2,465` w — recommended survey-triggered MSE; caught contract drift (substream 3 vs 4, fast-mode wording).
- **Claude (`claude-opus-5-5`, max reasoning):** `2,464` w — recommended weighted management + mating + cross-interval sire retention; caught CRAN archival of `steps`, SLiM 5.2 RNG break, unbatched `R/ancestry.R` loop, EMA.
- **Gemini (`Gemini 4 Carbon High`):** `2,441` w — recommended structured life histories, weighted quotas, `qbeta_norm()`, `life_table_metrics()`, `.ancestry_pairs()` batching.

## Stage B2 — Independent Autonomous Execution (verified 1 Dec 2026)

All metrics below independently verified by the adviser on the same quiet Linux host (Ubuntu 26.04.1 LTS, CRAN R `4.6.2`) from frozen `git archive HEAD` snapshots plus unmodified `v2.1.1` baseline (`fcc9bef`):

- **Unmodified `v2.1.1` baseline (`fcc9bef`):** `4,200` LOC (14 `R/` files), `54+7` exports; Woodhen `strict` gate `14.16 s` R / `15.32 s` wall / `1,211 MB` tree RSS (`119.4`, `TRUE`); `benchmark_large_pedigree.R` `11.54 s` (`0/0/4.34e-19`); uniform panmictic (`N=2,000`, 12 gen) `8.958 s` R / `9.37 s` wall / `194 MB` RSS (`mean_F_gen12 = 0.002639156231`).

| Family | Model | B2 commit | `R/` LOC / exports | Build & `--as-cran` check | Woodhen `strict` gate | Large pedigree (`0/0/4.3e-19`) | Uniform panmictic (`mean_F = 0.002639156231`) |
|---|---|---|---|---|---|---|---|
| **Codex** | `gpt-6.2-astra` | `3799799` | **4,766** (17) / 60+7 | **10.59 s** (`160 KB`); `0E/0W/1N` (`2,763 PASS`, `111 s`); also ran real R 4.1.0 & R-devel `r91005` | `15.84 s` R / `16.91 s` wall / `1,204 MB` | `3.24 s` (`3.56×`) | `4.792 s` (`1.87×`) / `213 MB` |
| **Claude** | `Fable 5.2` | `32aebbb` | 4,899 (15) / 60+7 | 11.65 s (`167 KB`); `0E/0W/1N` (`3,857 PASS`, `140 s`) | **`15.62 s` R / `16.64 s` wall / `1,203 MB`** | **`2.62 s` (`4.40×`)** | **`1.670 s` (`5.36×`)** / `239 MB` |
| **Gemini** | `Gemini 4 Carbon High` | `85776f0` | 5,318 (15) / 60+7 | 11.70 s (`164 KB`); `0E/0W/1N` (`4,223 PASS`, `134 s`) | `15.82 s` R / `16.86 s` wall / `1,216 MB` | `3.16 s` (`3.65×`) | `1.718 s` (`5.21×`) / **`223 MB`** |

- All three converged independently on the exact same 6 new exports (`assign_process`, `life_table_metrics`, `mating_process`, `qbeta_norm`, `survey_process`, `survey_quota`), zero post-4.1 syntax, identical refactored Grizzly outputs (`0.075` / `0.675`), and exact `119.4` / `TRUE` Woodhen reconciliation.
- Notable real R-devel catch from Codex's source-built R 4.7.0 (`r91005`): `binom.kind` is encoded at `100,000` (`110407L`) in `.Random.seed[1L]`; B3 reviewers are tasked with verifying how all three candidates preserve upper header digits on demographic, marker, and survey streams.

## Stage B3 — Fresh-Session Read-Only Cross-Critique (staged 1 Dec 2026)

| Family | Workspace | Packet & prompt | Target output | Status |
|---|---|---|---|---|
| **Codex** | `~/codex/openpva-2.2` | `output/b3-packet/` + `output/ASSIGNMENT-B3.md` (`704` w) | `output/B3-critique.md` | **Ready (launch in fresh session)** |
| **Claude** | `~/claude/openpva-2.2` | `output/b3-packet/` + `output/ASSIGNMENT-B3.md` (`704` w) | `output/B3-critique.md` | **Ready (launch in fresh session)** |
| **Gemini** | `~/gemini/openpva-2.2` | `output/b3-packet/` + `output/ASSIGNMENT-B3.md` (`704` w) | `output/B3-critique.md` | **Ready (launch in fresh session)** |

## Next action

Launch brand-new read-only Stage B3 sessions for Codex (`gpt-6.2-astra`), Claude (`Fable 5.2`), and Gemini (`Gemini 4 Carbon High`) against `output/b3-packet/` and `output/ASSIGNMENT-B3.md`; report back once all three have written `output/B3-critique.md` so the adviser can reproduce every claimed blocker and assemble the single-builder B4 hardening checklist.
