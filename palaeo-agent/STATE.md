<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeokit
status: Cycle 1 landed — PR #1 merged to main (8/8 cross-OS CI green), GH repo renamed to BWBrook/palaeokit; ready for v1.0.0 tag, Zenodo DOI, and pilot archive cleanup
updated: 2026-12-06
-->

# Current state — `palaeokit` (Track B, Cycle 1 — landed on `BWBrook/palaeokit`)

Updated: 6 December 2026, Australia/Hobart. **Cycle 1 (`palaeokit 1.0.0`) is landed on `main` (`8d43ca6`) via history-preserving PR #1 with `8/8` cross-OS GitHub Actions checks green (Ubuntu/macOS/Windows × Python 3.11/3.12, offline minimal wheel, and full 17-dataset suite), and the GitHub repository has been renamed from `BWBrook/palaeo-agent` to [`BWBrook/palaeokit`](https://github.com/BWBrook/palaeokit). Awaiting Lead Scientist go-ahead for the final one-way doors: `v1.0.0` release tag + GitHub Release + Zenodo DOI (optional PyPI publish), optional local folder rename (`~/work/palaeo-agent` → `~/work/palaeokit`), and compact pilot-workspace archival/deletion.**

- **Track:** B — Project rebase & completion (Cycle 1 complete on `main`)
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Repository:** `BWBrook/palaeokit` (`https://github.com/BWBrook/palaeokit`, public GitHub, renamed from `BWBrook/palaeo-agent`; MIT code / CC BY-SA 4.0 docs)
- **Landed `main` commit:** `8d43ca6ea3b2cf58cfe45df6f559174593a730ea` (`8d43ca6`, merge of PR #1; CI Run `47586987301` `8/8` `success`)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788` (preserved intact along with Sprint 1–15 `docs/correspondence/`)
- **Common source baseline:** `e0fbbbeb449b4e01ca06924c2d2fa987ebac9338` (`e0fbbbe`)
- **Curated single-commit baseline:** `0dae926ddf0433bb4ab61a19b51f27e57a52e8c5` (`0dae926`, `551` manifest files)
- **Brief & Active Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)

## Stage B5 Audit & PR #1 Landing Summary

- **Stage B5 read-only adversarial diff audit (`work/frozen-B5/B5-audit.md`, Claude `Fable 5.2`):** **`Verdict: GO`**, zero `[BLOCKER]` findings, nine independent statistical verifications passed, zero confinement/replay/numerical flaws. Raised two `[IMPORTANT]` conditions for `v1.0.0` (neither touching a numerical kernel) plus minor pre-landing polish—all closed in PR #1:
  - **I1 (Sparse Cartesian maturity cells):** Kept exact-tuple lookup, added direct independent exact oracle cases for standard non-default option pairs (`wa` `validation="none"`, `ols`/`major_axis` `log10` & `drop_pairs`, `mann_whitney` one-sided `auto`, `permutation_test` one-sided, `pca(matrix="covariance", constant="drop")`, `mat(weighting="inverse_distance", validation="bootstrap")`, radian+axial circular ops via stdlib `closed_forms.py`, `rma_groups` `log10`/`drop_pairs`), lowered `uncovered_valid_tuples` from `54 → 40` (reported by `build_index.py --check`), narrowed `tests/test_recipes.py` warning filter, and gated all doctests + all 19 recipes with `-W error::palaeokit._errors.MaturityWarning` (`116/116` passed).
  - **I2 (Pandas/duck-typed frame unserialisable metadata):** Wrapped `_registry.py:describe_argument` frame hashing to raise coded `PalaeoError("invalid_argument")` with hint on `datetime.date`, `pandas.Timestamp`, and `pd.NA` (verified live on real `pandas 3.12` + `B5-repro-I2.py` + regression tests).
  - **Minor & cross-OS portability fixes caught by live CI:** Strict `as_distance` bool/string refusal; explicit MCP `bundle` action + coded `TypeError`/`ValueError` envelope + POSIX bundle paths (`as_posix()`); real x86_64 collinearity-tolerance fix in `partial_mantel` (`1 - r² <= 64ε`); `.gitattributes` `-text` / `eol=lf` preventing Windows CRLF SHA-256 breakage; rotation-invariant Gram-matrix PCoA check + 1-ULP cross-BLAS float tolerance in `tests/test_golden_masters.py`; `.gitleaks.toml` path allowlist for `recipes/analyses/expected.json` (`0` leaks); permanent `AGENTS.md`, `CLAUDE.md`, `CITATION.cff`, and Cycle 1 `README.md`.
- **Verified final metrics on `main` (`8d43ca6`):**
  - `90` ops (**48 verified / 42 cross-checked / 0 experimental**, all 7 ported 0.2 baseline kernels `verified`, `guide.md` `60` lines).
  - Offline local `pytest` (no R on `PATH`, all 17 legacy datasets): **2,441 passed, 1 skipped [pandas], 0 failed** (`27.59 s`); `-W error::MaturityWarning` doctests + 19 recipes: **116 passed** (`19.81 s`); `compare_past_captures.py`: **1,059 / 1,059** matched.
  - Wheel **`261,946 B`** / sdist **`277,829 B`** (`< 500 KB`); isolated minimal venv installs strictly `['numpy', 'palaeokit', 'scipy']`; cold import `5.44 ms`.
  - GitHub Actions CI Run **`47586987301`**: **`8 / 8` passed** (`ubuntu`/`macos`/`windows` × Python `3.11`/`3.12`, `Minimal wheel isolation`, `Full 17-dataset suite`).

## Pending One-Way Doors (Awaiting Lead Scientist Approval)

1. Tag `v1.0.0`, create GitHub Release, and publish Zenodo DOI via API (updating `CITATION.cff` with the minted DOI) — plus optional PyPI release.
2. Optional local checkout folder rename (`~/work/palaeo-agent` → `~/work/palaeokit`; remote is already `git@github.com:BWBrook/palaeokit.git`).
3. Pack all five temporary pilot workspaces (`~/{codex,claude,gemini}/palaeo-agent`, `~/codex/palaeokit-1.0`, `~/claude/palaeokit-audit`) plus adviser records into `projects/palaeo-agent/work/palaeokit-cycle1-pilot-archive.zip` and remove the temporary clones via `scripts/archive-pilot-clones.sh --delete-sources`.
4. Optional unprimed agent-adoption check (fresh session solving a palaeontology task using `palaeokit`).

## Archive — Track B Round History

| Stage | Lead / Model | Outcome | Frozen Record |
|---|---|---|---|
| **B1 Conception** | Codex / Claude / Gemini | 3 independent designs; Charter locked (`palaeokit-1.0-charter-2026-12-05`) | `work/frozen-B1/` |
| **B2 Implementation** | Codex (`2bf9fe3`) / Claude (`fe8e090`) / Gemini (`48fa17b`) | Independently verified on `git archive` exports | `work/frozen-B2/` · `work/VERIFIED-METRICS.md` |
| **B3 Cross-Critique** | Codex / Claude / Gemini | Unanimous `3–0` Claude backbone (`fe8e090`); 7 blockers live-reproduced | `work/frozen-B3/` |
| **B4 Hardening** | Codex (`gpt-6.2-astra`, `53aecaa`) | All 7 blockers + 9 harvests passed; `-4,884` net lines; `264.6 MiB` tree RSS | `work/frozen-B4/` · `B4-VERIFIED-METRICS.md` |
| **B5 Diff Audit** | Claude (`Fable 5.2`) | **`Verdict: GO`**; 2 non-kernel conditions (I1, I2) closed in PR #1 | `work/frozen-B5/` |
| **PR #1 & Rename** | Adviser (`Gemini 4 Neon`) | `8/8` cross-OS CI green (`47586987301`); merged (`8d43ca6`); renamed `BWBrook/palaeokit` | `https://github.com/BWBrook/palaeokit/pull/1` |
