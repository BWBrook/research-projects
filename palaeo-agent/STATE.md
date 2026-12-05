<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeo-agent
status: Active — B3 adjudicated (unanimous 3-0 Claude backbone, 7 blockers live-reproduced); B4 hardening staged for Codex
updated: 2026-12-06
-->

# Current state — `palaeokit` (Track B, rebased from `palaeo-agent`)

Updated: 6 December 2026, Australia/Hobart. **Fresh-session Round B3 cross-critique is complete (`3/3` clean isolation) and adjudicated on live-reproduced evidence: unanimous `3-0` adoption of `candidate-claude` (`fe8e090`) as the Cycle 1 backbone, with `7` release blockers and `9` targeted peer harvests/fixes verified directly on disk. Single-builder Stage B4 hardening workspace (`~/codex/palaeokit-1.0`) and `output/ASSIGNMENT-B4.md` are staged for Codex (`gpt-6.2-astra`).**

- **Track:** B — Project rebase & completion (Cycle 1)
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Source repository:** `BWBrook/palaeo-agent` (public GitHub, MIT code / CC BY-SA 4.0 docs; target PyPI package `palaeokit 1.0.0`)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788`
- **Common source baseline:** `e0fbbbeb449b4e01ca06924c2d2fa987ebac9338` (`e0fbbbe`, CI Run `47476461075` `success`)
- **Curated single-commit baseline:** `0dae926ddf0433bb4ab61a19b51f27e57a52e8c5` (`0dae926`, `551` manifest files)
- **Brief & Active Charter:** [brief.md](brief.md) · [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)

## Scientists — Verified B2–B3 Summary

| Family | Model | B2 commit | `src/` LOC & Ops | No-R `pytest` (+15 legacy) | Uniform `2000×200` / `CONISS` / tree RSS | B3 Critique (`frozen-B3/`) |
|---|---|---|---|---|---|---|
| **OpenAI (Codex)** | `gpt-6.2-astra` | `2bf9fe3` | **`5,932`** (`26` files) · `66` (`13`/`53`) | **PASS** `452/452` (`21.4 s`) | `0.495 s` / `0.169 s` / **`194.5 MiB`** | Complete (`1,763` w) — votes **Claude**; caught 6 unique blockers |
| **Anthropic (Claude)** | `Fable 5.2` | `fe8e090` | `13,134` (`48` files) · **`90`** (`63`/`27`, auto) | **PASS** `2,318` + `1 skip` (`27.2 s`) | `0.712 s` / `0.177 s` / `284.1 MiB` | Complete (`1,703` w) — votes **Claude**; audited own maturity loopholes |
| **Google (Gemini)** | `Gemini 4 Carbon High` | `48fa17b` | `13,950` (`26` files) · `64` (`53`*/`11`) | **FAIL** `1 fail, 188 pass, 12 skip` | **`0.417 s`** / **`0.128 s`** / `326.1 MiB` | Complete (`1,572` w) — votes **Claude**; caught `raup_crick`, `.plot()`, `morphometrics.exact` |

## Stage B3 Adjudication (all blockers independently live-reproduced on disk, 6 Dec 2026)

### 1. Backbone verdict (unanimous 3-0)
Adopt **`candidate-claude` (`fe8e090`)** as the sole Stage B4 backbone (programmatic oracle-driven maturity across `178` files / `16` R packages, `2,318` tests, `0.47 ms` lazy import, `902`-line Conventions Ledger, wheel-shipped 60-line guide, clean Cycle 2 permutation/calibration seams). **Codex (`2bf9fe3`)** is unanimous #2 (lean `5,932` LOC, lowest `194.5 MiB` RSS) but fails real-world WA/WA-PLS when held-out sites carry any site-unique rare taxon and lacks `strata` outside PERMANOVA. **Gemini (`48fa17b`)** is disqualified by live wrong-result bugs in `permdisp` (adds fitted means back into null, `p ≈ 0.5–0.9`), exact `anosim` (`p = 1.0`), `turnover_rates` (row-0 oldest assumption + wrong gap-filler), and `mat` (re-closes unmatched fossil taxa to 0 distance).

### 2. Seven live-reproduced `[BLOCKER]` defects in `candidate-claude` fixed in B4
1. **MCP `--root` bypass (`3/3` caught):** Plain string `"source": "/outside/file.csv"` bypasses `_pipeline.py`'s `{"$file": ...}` confinement and reads arbitrary host files; replay trusts record paths before digest checks.
2. **Intake silent data corruption (`Codex` caught):** Nested measurement dict missing key silently becomes `0.0`; `np.ma.MaskedArray` masked `999` becomes count `999`; `2,048 × 2^52` overflows int64 to `-9223372036854775808`; direct `pk.Counts([[2.9, 3.1]], ...)` bypasses validation and rarefies as `total=5`.
3. **Provenance/replay & JSON bugs (`Codex` caught):** Reversed dict column order (`{"a":..,"b":..}` vs `{"b":..,"a":..}`) yields identical `record.id`; `_compare([10^12], [10^12+1])` reports zero diffs via float cast; missing measurements emit invalid JSON `NaN`; deterministic calls draw random seeds (`record.id` drift).
4. **Constrained ordination & CA (`Codex` + `Gemini` caught):** Exact `rda` returns `p = 0.0` (`0/24`); `3 × 2` exact-fit `cca` crashes with `ZeroDivisionError`; `ca` on proportional rows attributes `100%` explained variance to `4.33e-32` floating-point dust.
5. **Warton `rma_groups` opposite-sign slopes (`Codex` + `Gemini` caught):** Slopes `[+1, -1]` silently yield `common_slope=+1.0, LR=0.0, p=1.0` (`warnings=[]`), while `method="major_axis"` triggers `0/0` `RuntimeWarning` and spins to `no_convergence`.
6. **Calibration silent errors (`Codex` caught):** `wa` silently reverses gradient when labelled `env` has reversed sample order (`a` gets `30.0` instead of `10.0`); `wapls(..., components=2)` alters component-1 LOO RMSEP (`1.8384 → 1.5939`) when fold 2 is rank-deficient; `mat` LOO on `3 × 3` identity predicts all 3 held-out sites with zero shared taxa instead of abstaining.
7. **Maturity-index loopholes (`3/3` caught):** `build_index.py` pools classes across options (`17/63` verified ops have single-class options), `morphometrics.exact.json` double-counts the R generator script, and `permdisp.r.json` uses custom base-R code instead of `vegan::permutest` while `conventions.md` still labels `permdisp` `cross-checked`.

### 3. Targeted peer harvests & convention resolutions for B4
- **From Codex:** Anderson (2006) / `vegan::permutest` within-group residual permutation default for `permdisp` (`(b+1)/(M+1)`); strict `ordered_design` refusal (`exchangeable=True` strict `bool` or `strata=`) across all free-permutation tests; Alroy sampling-corrected three-timer (`adjacent` `divDyn` default + `focal` PAST option) + bin `durations` scaling on all turnover rates; Marshall (1994) gap-quantile `range_ci(..., method="marshall")`; circular/$E_1=0$ EFA guards; Ripley's $K$ unsupported-radius refusal (`inf` fix) & Lomb–Scargle $n=4$ non-crash fix; unified CV loop in `_calibration.py`; `pdist` Bray–Curtis vectorisation to reduce RSS.
- **From Gemini:** `raup_crick` observed pool $P_{\text{obs}}$ (fixes `0.833 → 0.073` empty-column collapse); EFA tracing-direction canonicalisation (preserving chirality while eliminating `d1` `+0.587 / -0.587` flip); opt-in `duplicate_ids="disambiguate"` on readers (`jurass.dat` Case 10); wiring `plot(kind="shepard"|"scree")` and multi-axis `coniss.plot(ax=...)`.
- **Also included:** `small_sample: bool = True` option on `chao1` (PAST default, `False` matching `vegan`), calibration plot gap handling across withheld depths, `ContextVar` for `_SINKS`, and removal of dead `0.2` run bundles.

## Active stage: B4 Hardening Sprint (staged for Codex `gpt-6.2-astra`)

- **Integration workspace:** `~/codex/palaeokit-1.0` (fresh remote-free export of `candidate-claude@fe8e090` + hardlinked read-only `resources/` + `output/CHARTER.md` + `output/ASSIGNMENT-B4.md`)
- **Next after B4:** Independent adviser verification of Codex's B4 commit → short read-only **B5 (`GO / FIX-FIRST`) diff audit** by Claude (`Fable 5.2`) in fresh `~/claude/palaeokit-audit` → history-preserving PR onto `BWBrook/palaeo-agent` (`v1.0.0`, CI green, Zenodo DOI, pilot archive cleanup).
