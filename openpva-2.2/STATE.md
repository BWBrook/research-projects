# Current state — OpenPVA `v2.2.0` (`GAPPS++` Audit, Track B — Round B1 ready)

Updated: 30 November 2026, Australia/Hobart. **Curated baseline (`023dcf3`) exported from released `OpenPVA v2.1.0` (`3752425`), primary GAPPS II 1.3 fossil evidence mined and staged read-only across all three isolated scientist workspaces, and Stage B1 (`GAPPS → OpenPVA 2.1.0 → GAPPS++` audit) ready for parallel Codex, Claude, and Gemini launch while CRAN reviews `v2.1.0`.**

- **Track:** B — Project rebase & milestone completion (cycle 3, starting clean from released `OpenPVA v2.1.0`)
- **Adviser:** Gemini 4 Neon (separate from the three independent scientists)
- **Source repository:** `BWBrook/OpenPVA` (`v2.1.0` @ `3752425ae9f678d8978ca428514046a8b3e18cc9`, Zenodo `10.5281/zenodo.24667167`, CRAN `pkg_id=364660` uploaded & awaiting maintainer email confirmation)
- **Curated single-commit baseline:** `023dcf335afa8ce15a74a01aa290955fca99d4d2` (`023dcf3`, 83 manifest files, 1 commit, remote-free)
- **Project brief:** [brief.md](brief.md)

## Fossil GAPPS II 1.3 Primary Evidence Mined (30 Nov 2026)

Extracted directly from Barry W. Brook's local 1986–2000 GAPPS archive (`gappsii.exe` Dec 1993, GAPPS II 1.2 language syntax file, standalone `.DBF` templates, and `Gapps.zip` holding 20 `.IN` scripts and 234 `.DBF` tables from Brook et al. 2000, *Nature*). Proprietary `.exe` binaries were **not** copied into workspaces or Git repos; only the factual synthesis (`GAPPS-II-1.3-FOSSIL-SYNTHESIS.md`), clean LF `.IN` scripts, and programmatic DBF schema JSON were hardlinked read-only into each workspace's gitignored `resources/`.

### Key new primary discoveries (superseding conservative placeholders in `docs/gapps_heritage.md`)
- **Exact identity:** `G.A.P.P.S. II : Generalized Animal Spatial Population Projection System`, Version 1.3 (Dec 1993), 16-bit MS-DOS Borland C++ executable (`148,674` bytes); conceived by Dr. Lee Metzgar & Richard Harris (Univ. of Montana), original code by Collin D. Bevins, spatial modelling modifications by **Randall Downer, Applied Biomathematics** (Setauket, NY).
- **Complete 27-command dispatch table:** `AGE`, `ALLELES`, `BEGIN`, `BIRTH`, `BREED`, `CENSUS`, `CONTRACEPT`, `DUMP`, `END`, `GENETICS`, `GROUP`, `HUNT`, `IMMIGRATE`, `INBREED`, `LITTER`, `MATE`, `MOVE`, `PACK`, `PURGE`, `READ`, `RESEED`, `SET`, `SETUP`, `SUMMARY`, `SURVIVE`, `WEAN`, `WRITE`.
- **34-column `POPUL` individual schema & 4 DBF table families:** Explicit `STATUS` state machine (`AVAIL`/`BRED`/`MATED`/`LITTER`/`MOTHER`), `PARENTS` + `OFFSPRING` + `CHILD01..CHILD12` mother–offspring links, `POSA` (`PARENTS × OFFSPRING × SEX × AGE`) rate conditioning on `SURVIVE` and `HUNT`, persistent tags (`TAG1`, `TAG2` + mate cache `MTAG1`, `MTAG2`), single diploid locus (`ALLELE1`, `ALLELE2` + `MALLELE1`, `MALLELE2`) with decoupled genetic RNG (`BIRTH(SEED)`), `DEPRESS` supported on `BREED`, `MATE`, and `SURVIVE`, spatial/social fields (`XPOS`, `YPOS`, `GROUP`, `GRIDMAP`), universal `START`/`STEP`/`STOP`/`SWITCH` scheduling, weighted-CDF count targets (`HUNT`, `CONTRACEPT`, `GROUP`, `MOVE`), and per-individual `CASES`/`AGESEX` diagnostics.
- **20 Brook et al. (2000) `.IN` scripts:** Document real-world use of cohort-specific theta-logistic/linear density dependence (`CENSUS(AGES(...) SEXES(FEMALES))`), stochastic `K` and stochastic sex ratios, shared environmental deviates across up to 32 age×sex survival classes, proportional `HUNT`-based ceiling truncation, branchless `URAND`/`CEIL`/`MAX` catastrophe synthesis (necessitated by no `IF()`), and the fixed 16-bit animal-slot ceiling (`All %6d animal slots are full !!`) behind the brook-trout omission.

## Stage B1 — Independent `GAPPS++` Capability Audit & `v2.2.0` Conception (staged 30 Nov 2026)

| Family | Workspace | Baseline | Assignment | Target output | Status |
|---|---|---|---|---|---|
| **OpenAI (Codex)** | `~/codex/openpva-2.2` | `023dcf3` | `output/ASSIGNMENT-B1.md` (`662` w) | `output/B1-gapps-audit.md` (`<= 2,500` w) | **Ready to launch** |
| **Anthropic (Claude)** | `~/claude/openpva-2.2` | `023dcf3` | `output/ASSIGNMENT-B1.md` (`662` w) | `output/B1-gapps-audit.md` (`<= 2,500` w) | **Ready to launch** |
| **Google (Gemini)** | `~/gemini/openpva-2.2` | `023dcf3` | `output/ASSIGNMENT-B1.md` (`662` w) | `output/B1-gapps-audit.md` (`<= 2,500` w) | **Ready to launch** |

## Next action

1. Barry confirms the CRAN `v2.1.0` email sent to `barry.brook@utas.edu.au` (`pkg_id=364660`).
2. Launch independent read-only B1 sessions for Codex, Claude, and Gemini in their isolated `openpva-2.2` workspaces; report back when all three have written `output/B1-gapps-audit.md` so the adviser can synthesise and propose the `v2.2.0` Charter.
