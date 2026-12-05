<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeo-agent
status: Active — Cycle 1 Charter locked (palaeokit 1.0.0); Round B2 staged across Codex, Claude & Gemini on mini
updated: 2026-12-05
-->

# Current state — `palaeokit` (Track B, rebased from `palaeo-agent`)

Updated: 5 December 2026, Australia/Hobart. **B1 adjudication complete, Cycle 1 Charter locked (`palaeokit-1.0-charter-2026-12-05`, package renamed to `palaeokit 1.0.0`), upstream rationalisation CI green (`47476461075`), and Round B2 (`output/CHARTER.md` + `output/ASSIGNMENT-B2.md`) staged across Codex, Claude, and Gemini on `mini`.**

- **Track:** B — Project rebase & completion (Cycle 1)
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Source repository:** `BWBrook/palaeo-agent` (public GitHub, MIT code / CC BY-SA 4.0 docs)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788` (`4,260` tracked files, `45.15 MB`)
- **Common source baseline:** `e0fbbbeb449b4e01ca06924c2d2fa987ebac9338` (`e0fbbbe`, `563` tracked files, `733/733` tests passing; live CI Run `47476461075` `success`)
- **Curated single-commit baseline:** `0dae926ddf0433bb4ab61a19b51f27e57a52e8c5` (`0dae926`, `551` manifest files; remote-free clones at `~/{codex,claude,gemini}/palaeo-agent`)
- **Shared read-only resources (`resources/`, `9.3 MB`, hardlinked `chmod a-w`):** PAST 5.4 Reference Manual (`past5manual.pdf`, 321 pp.), all 17 legacy 2001 PAST datasets (`legacy-data/`), and 14 archived 2001 PAST vignettes (`vignettes/`).
- **Brief & Active Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)

## Scientists — Round B1–B2 Status (Desktop-app trio on `mini`)

| Family | Model | Workspace (`mini`) | B1 Conception | B2 Execution |
|---|---|---|---|---|
| **OpenAI (Codex)** | `gpt-6.2-astra` | `~/codex/palaeo-agent` | Verified & frozen (`1,522` w) | Staged (`output/ASSIGNMENT-B2.md`) — ready to launch |
| **Anthropic (Claude)** | `fable` / Fable 5.2 | `~/claude/palaeo-agent` | Verified & frozen (`1,807` w) | Staged (`output/ASSIGNMENT-B2.md`) — ready to launch |
| **Google (Gemini)** | `gemini-4-carbon-high` | `~/gemini/palaeo-agent` | Verified & frozen (`1,922` w) | Staged (`output/ASSIGNMENT-B2.md`) — ready to launch |

## Completed: Round B1 Synthesis & Charter Lock (5 Dec 2026)

All three scientists obeyed every read-only and isolation boundary (`sha=0dae926`, `commits=1`, `remotes=0`, `dirty=0`, `venv=absent`) and converged independently on the exact same root diagnosis and architectural pivot:

- **Verified workspace catches (all independently confirmed on disk):**
  1. `analyses/coed-duon-llanvirn/analysis.py` and `analyses/dielasma/analysis.py` never import `palaeo_agent` at all (pure `numpy`/`scipy`).
  2. `analyses/lake-selina-zonation/plot-study.json` ran a dummy 3-axis Bray–Curtis PCoA `community` bundle solely to extract relative abundances for plotting, forcing `REPORT.md` to explain away 31 irrelevant negative eigenvalues.
  3. `analyse_rarefaction` and `coniss.zonation` exist as array functions inside `src/` but were left unexported in `__init__.py`.
  4. `scikit-bio 0.7.4` is microbiome-centric with heavy dependencies (`pandas`, `h5py`, `biom-format`, `statsmodels`, `patsy`, `requests`) and lacks blocked PERMANOVA, CONISS, DCA, WA-PLS, SQS, morphometrics, biostratigraphy, and turnover rates.
- **Unanimous 3-for-3 pivot:** Keep the 7 verified numerical kernels, PAST/Neotoma readers, hygiene checks, and committed R/PAST/blind oracles; rip out `study.py` DSL, mandatory disk bundles (`runs.py`/`methods.py` if-chains), and the coercive 252-line `primer.md`; rebuild as a native, function-first, zero-disk-by-default Python library (`numpy` + `scipy` core only, optional `[plot]` and `[mcp]`, duck-typed `pandas`/`polars`) with immutable semantic data containers, automatic `.record` provenance + opt-in `capture()`/`replay()`, declarative multi-tier oracles + Conventions Ledger, thin CLI, auto-generated MCP, and a `<= 60`-line Agent Guide.
- **Locked decisions (Barry + adviser, 5 Dec 2026):**
  1. **Package name:** **`palaeokit`** (`v1.0.0`, PyPI HTTP 404 verified; drops `-agent` to remove adoption friction and keep scope open beyond pure statistics).
  2. **Cycle 1 scope (~55–65 operations, 12/14 legacy PAST cases + all 7 repo studies):** Claude's pragmatic breadth + visible maturity ladder (`experimental` → `cross-checked` → `verified`, zero `experimental` exports in `v1.0.0`, all 7 ported kernels `verified`) + Gemini's 4-tier oracle harness & Conventions Ledger + Foote/Alroy rates, multi-group Warton SMA, and WA/WA-PLS. Deferred cleanly to Cycle 2+ (Beyond PAST): age-model ensemble propagation, h-block CV & random-TF tests, general restricted/serial permutations, coverage extrapolation, PBDB/Neotoma v2 live clients, DCA, Unitary Associations, cladistics/phylogenetics, and ¹⁴C calibration.
  3. **Standing trio & compute:** Desktop-app trio (`gpt-6.2-astra`, `Fable 5.2`, `Gemini 4 Carbon High`) on `mini` by default (explicitly declared before any future substitution); `nectar` available when Linux/Ubuntu checks are needed.

## Decision log

- **2026-12-05:** Tagged legacy Sprint 1–15 tip `archive-sprint15-pre-rebase` (`e4092e0`), rationalised `BWBrook/palaeo-agent` `main` (`e0fbbbe`, `4,260 → 563` tracked files, `~167 MB` local clutter cleared, `733/733` PASS, CI Run `47476461075` green), staged read-only PAST 5.4 manual/datasets/vignettes in `~/shared/palaeo-agent`, built single-commit remote-free clones (`0dae926`), and ran Round B1.
- **2026-12-05:** Audited & froze all three B1 conceptions, confirmed workspace catches on disk, adopted `palaeokit-1.0-charter-2026-12-05` (`palaeokit 1.0.0`), ran `mini` host-runtime pre-flight (`Python 3.12.13–3.15.2`, `uv 0.13.12`, `R 4.6.2` with `jsonlite`/`vegan`/`cluster`/`MASS`/`nlme`), and staged `output/CHARTER.md` + `output/ASSIGNMENT-B2.md` across all three clones.

## Next action

1. Launch Round B2 across the three Desktop apps on `mini` (`~/codex/palaeo-agent`, `~/claude/palaeo-agent`, `~/gemini/palaeo-agent`), each building `palaeokit 1.0.0` independently on local `main` and saving `output/B2-report.md`.
2. Independently verify all three frozen `git archive HEAD` builds on disk (minimal wheel import/isolation, full `pytest`, 2,000 × 200 scaling + summed process-tree RSS, oracle/regression spot-checks), then stage fresh-session read-only **B3 cross-critique** (`output/b3-packet/`).
