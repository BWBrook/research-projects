<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeokit
status: Cycle 1 complete — v1.0.0 released on BWBrook/palaeokit (Zenodo DOI 10.5281/zenodo.24880732, 8/8 CI green, pilot clones archived & cleaned); PyPI held for post-Cycle-2
updated: 2026-12-06
-->

# Current state — `palaeokit` (Track B, Cycle 1 Complete — `v1.0.0` Released)

Updated: 6 December 2026, Australia/Hobart. **Cycle 1 (`palaeokit 1.0.0`) is complete, released, and archived. PR #1 merged cleanly onto `main` (`8d43ca6`, `8/8` cross-OS CI green), the GitHub repository was renamed to [`BWBrook/palaeokit`](https://github.com/BWBrook/palaeokit), `v1.0.0` (`ad2306b`, CI Run `47588644295` `success`) is tagged with a GitHub Release and published Zenodo DOI ([`10.5281/zenodo.24880732`](https://doi.org/10.5281/zenodo.24880732)), the local checkout is renamed to `~/work/palaeokit`, and all five temporary pilot workspaces (`1.14 GiB` live) have been deduplicated against `BWBrook/palaeokit` into a `1.3 MB` lossless archive (total `work/` pruned from `195 MB` to `1.7 MB`) and removed. PyPI publication is intentionally held until Cycle 2+ beyond-PAST cycles are finished.**

- **Track:** B — Project rebase & completion (Cycle 1 complete; Cycle 2+ ready when triggered)
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Repository:** [`BWBrook/palaeokit`](https://github.com/BWBrook/palaeokit) (public GitHub, renamed from `BWBrook/palaeo-agent`; MIT code / CC BY-SA 4.0 docs)
- **Release tag & commit:** **`v1.0.0`** @ `ad2306b58dd40454bffc4353030285a0f2415b40` (`ad2306b`, following PR #1 merge `8d43ca6` with CI Run `47586987301` & `main` Run `47587364865` `8/8` `success`)
- **GitHub Release:** [`v1.0.0`](https://github.com/BWBrook/palaeokit/releases/tag/v1.0.0) (wheel `palaeokit-1.0.0-py3-none-any.whl` + sdist `palaeokit-1.0.0.tar.gz` attached)
- **Zenodo archive:** [`https://zenodo.org/record/24880732`](https://zenodo.org/record/24880732) — Version DOI [`10.5281/zenodo.24880732`](https://doi.org/10.5281/zenodo.24880732) · Concept DOI [`10.5281/zenodo.24880731`](https://doi.org/10.5281/zenodo.24880731) (recorded in `CITATION.cff` and `README.md`)
- **PyPI status:** Held until Cycle 2+ cycles finish (`palaeokit` name confirmed available on 6 Dec 2026)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788` (preserved intact along with Sprint 1–15 `docs/correspondence/`)
- **Pilot workspace archive:** `work/palaeokit-cycle1-pilot-archive.zip` (`1.3 MB`, deduplicated via `scripts/archive-pilot-clones.sh --base-repo ~/work/palaeokit`: `620` unique Git objects packed, `952` upstream objects subtracted, plus `RESTORE.sh`, `29` scientist `output/` reports, and `30` adviser records; verified via `unzip -tq` and round-trip `git fsck --full --strict` across all `6,228` restored objects; all 5 temporary clones and `113 MB` of regenerable `work/` staging trees deleted so `work/` totals `1.7 MB`; read-only PAST 5.4 reference pool retained at `~/shared/palaeo-agent` (`9.3 MB`, mostly `past5manual.pdf`) for Cycle 2)
- **Brief & Active Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)

## Cycle 1 Delivered Product (`palaeokit 1.0.0`)

- **Scope & footprint:** **90 operations across 8 domains** (**48 verified / 42 cross-checked / 0 experimental**, all 7 ported 0.2 baseline kernels `verified`, `guide.md` `60` lines shipped in wheel), strictly `numpy` + `scipy` core, optional `[plot]` and `[mcp]`, zero R runtime, zero GUI.
- **Verification gates:**
  - `scripts/build_index.py --check`: exit `0`, `uncovered_valid_tuples: 40` (all day-one standard non-default option pairs covered).
  - Offline local `pytest` (no R on `PATH`, all 17 legacy datasets): **2,441 passed, 1 skipped [pandas], 0 failed** (`27.59 s`); `-W error::palaeokit._errors.MaturityWarning` doctests + all 19 recipes: **116 passed** (`19.81 s`); `compare_past_captures.py`: **1,059 / 1,059** matched; live `pandas 3.1.2` metadata refusal check passed.
  - Wheel **`262,183 B`** / sdist **`278,075 B`** (`< 500 KB`); isolated minimal venv resolves strictly `['numpy', 'palaeokit', 'scipy']`; cold import `5.44 ms`.
  - GitHub Actions CI (`47586987301`, `47587364865`): **`8 / 8` passed** (`ubuntu`/`macos`/`windows` × Python `3.11`/`3.12`, `Minimal wheel isolation`, `Full 17-dataset suite`); `gitleaks` clean (`0` leaks).

## Cycle 2+ Seams (Next When Triggered)

Explicitly deferred beyond Cycle 1 (`v1.0.0`) and ready for a Cycle 2 Track B/C Charter when Barry decides to move beyond PAST parity:
- Age-model ensemble propagation (uncertain depth–age arrays propagated through ranges, turnover, time series, and reconstructions)
- Spatially/temporally blocked (`h`-block) transfer-function cross-validation & random-TF significance tests (`MAT`/`WA`/`WA-PLS`)
- General restricted/serial/cyclic permutation schemes beyond `strata` blocks (leveraging `_permute.py`)
- Coverage-based extrapolation & iNEXT-class curves; cached/live PBDB & Neotoma v2 data clients; selected specialist methods if demanded (e.g. DCA, radiocarbon calibration)
- Optional unprimed agent-adoption check (fresh session solving a palaeontology problem using `palaeokit 1.0.0`) and PyPI publish once planned cycles conclude.

## Archive — Track B Cycle 1 Round History

| Stage | Lead / Model | Outcome | Record |
|---|---|---|---|
| **Pre-B1 Clean-up** | Adviser (`Gemini 4 Neon`) | Tagged `archive-sprint15-pre-rebase`, pruned `4,260 → 563` files, CI green (`47476461075`) | `e0fbbbe` |
| **B1 Conception** | Codex / Claude / Gemini | 3 independent designs; Charter locked (`palaeokit-1.0-charter-2026-12-05`) | `work/frozen-B1/` |
| **B2 Implementation** | Codex (`2bf9fe3`) / Claude (`fe8e090`) / Gemini (`48fa17b`) | Independently verified on clean `git archive` exports | `work/frozen-B2/` · `work/VERIFIED-METRICS.md` |
| **B3 Cross-Critique** | Codex / Claude / Gemini | Unanimous `3–0` Claude backbone (`fe8e090`); 7 blockers live-reproduced | `work/frozen-B3/` |
| **B4 Hardening** | Codex (`gpt-6.2-astra`, `53aecaa`) | All 7 blockers + 9 harvests passed; `-4,884` net lines; `264.6 MiB` tree RSS | `work/frozen-B4/` · `B4-VERIFIED-METRICS.md` |
| **B5 Diff Audit** | Claude (`Fable 5.2`) | **`Verdict: GO`**; 2 non-kernel conditions (I1, I2) closed in PR #1 | `work/frozen-B5/` |
| **PR #1, Rename & Release** | Adviser (`Gemini 4 Neon`) | `8/8` cross-OS CI green; merged (`8d43ca6`); renamed `BWBrook/palaeokit`; tagged `v1.0.0` (`ad2306b`, CI `47588644295` green); published Zenodo DOI `10.5281/zenodo.24880732`; pilot clones deduplicated (`1.14 GiB → 1.3 MB` lossless zip) & staging pruned (`195 MB → 1.7 MB`) | `work/palaeokit-cycle1-pilot-archive.zip` |
