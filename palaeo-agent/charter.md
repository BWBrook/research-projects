# Project Charter — `palaeokit 1.0.0` (Track B, Cycle 1)

- **Charter ID:** `palaeokit-1.0-charter-2026-12-05`
- **Project:** `palaeokit` (rebased from `BWBrook/palaeo-agent@e0fbbbe`, curated baseline `0dae926`)
- **Lead scientist:** Barry W. Brook (University of Tasmania)
- **Continuing adviser:** Gemini 4 Neon
- **Date adopted:** 5 December 2026
- **Delegation boundary:** This charter fixes scientific objectives, package identity, hard epistemic/engineering invariants, capability scope, maturity standards, and verification gates (`docs/operating-notes.md` §0). Internal module layout, helper abstractions, class hierarchies, and implementation decomposition are left to each independent scientist.

---

## 1. Identity, North Star & Product Shape

- **Package identity:** Rename cleanly from working name `palaeo-agent` (`v0.2.0.dev0`) to **`palaeokit`** (`v1.0.0`): PyPI distribution `palaeokit`, Python import `import palaeokit`, CLI `palaeokit`, optional MCP server `palaeokit-mcp`. **No backwards compatibility** with `palaeo-agent` `v0.2.0.dev0` is required.
- **North Star (tool-first, not paper-shaped):** Deliver an installable, PyPI-ready, zero-R, zero-GUI native Python toolkit for ecology and palaeontology that frontier AI agents *and* human scientists choose voluntarily because it is clearer, faster, safer, and more capable than writing bespoke `numpy`/`scipy` scripts. Do **not** draft manuscript prose.
- **Unified native Python engine invariant:**
  - Core runtime dependencies are **`numpy` and `scipy` only** (`requires-python >= 3.11`; use stdlib frozen dataclasses or lightweight native structures—drop `pydantic` from core).
  - **Do not wrap** `scikit-bio`, `statsmodels`, `scikit-learn`, `pyleoclim`, `pandas`, or `pydantic` as core dependencies.
  - Optional extras: `[plot]` (`matplotlib`, lazy-imported only when plotting is called), `[mcp]` (`mcp`, thin root-confined stdio server generated from the same method registry), `[dev]` (`pytest`, etc.).
  - Support duck-typed `pandas` / `polars` DataFrames, NumPy arrays, and plain Python sequences/dicts at the boundary without requiring `pandas` or `polars` to be installed.

---

## 2. Core Epistemic & Ergonomic Invariants ("Agent Magnetism Without Losing Rigour")

1. **Retire coercive ceremony:** Remove the 252-line `primer.md`, the `study.py` JSON DSL, mandatory disk-staging on analytical calls, and monolithic fused specs (such as `community` requiring a distance and PCoA just to obtain diversity or relative abundances).
2. **Guardrails live in semantic data types:** Provide lightweight, immutable, intake-validated semantic data containers distinguishing at minimum:
   - exact integer specimen **counts**
   - fractional **abundances** (proportions, percentages, or weights with explicit denominator semantics)
   - binary **occurrences** / incidence
   - continuous **measurements** (plus landmarks/outlines/taxon ranges where needed)
   - optional ordered stratigraphic/temporal **positions** (depth/age/sequence index, strictly validated where order matters)
   - Never silently coerce data to pass a check (e.g., passing proportions to rarefaction or count-homogeneity must raise a coded, actionable error stating why and what alternative applies). Preserve table-hygiene diagnostics (including repeated-record/duplicate-block detection such as `dielasma.dat` rows 64–70) and warn or require explicit declaration when ordered stratigraphic data are passed to free-exchangeability tests.
3. **Composable, fine-grained functions & zero mandatory disk I/O:** Split operations wherever assumptions, failure conditions, or computational costs differ (e.g., Shannon diversity works on a single sample; transforms and dissimilarities compose directly into ordination, clustering, or hypothesis tests), while keeping multiplicity-adjusted families together (e.g., `count_homogeneity`). Every call executes in memory and returns an immutable, labelled `Result` exposing structured tables/arrays, `.summary()`, `.warnings` / `.diagnostics`, optional `.plot()`, and **automatic lightweight `.record` provenance** (resolved arguments and named statistical conventions, input content hashes, RNG algorithm/seed, package version, maturity tier, and parent lineage).
4. **Opt-in durable provenance & replay:** Provide an opt-in capture/save mechanism (single result or multi-step context block) that writes a compact self-contained bundle with content manifest and supports offline integrity inspection and numerical `replay()`—without ever requiring spec files or disk paths for ordinary exploratory or scripted use.
5. **Discoverable agent & CLI surface:** Provide programmatic discovery (`catalog()` / `find()` or equivalent), a thin `palaeokit` CLI, an optional auto-generated `[mcp]` stdio server (root-confined, zero hand-maintained duplicate schemas), and a crisp, non-coercive **Agent Guide (`<= 60` lines)** describing conventions, key refusals, and idiomatic usage.

---

## 3. Cycle 1 (`v1.0.0`) Capability Scope — Broad PAST-Class Core

Preserve all **7 verified baseline numerical kernels** with zero numerical regressions, and expand across **8 cohesive domains** (~55–65 operations total, covering **12 of the 14 legacy 2001 PAST case studies** plus all **7 completed worked analyses**):

| Domain | Required Cycle 1 (`v1.0.0`) capabilities |
| --- | --- |
| **1. Data, I/O, transforms & dissimilarities** | Semantic containers + stratigraphic `positions`; PAST `.dat`, delimited CSV/TSV, duck-typed DataFrame, and saved Neotoma JSON extractor (`neotoma_extract` preserved); explicit preparation helpers (`exclude`, `select`, `map_taxa`, `exclude_taxa`, metadata join with recorded reasons); explicit transforms (`relative`, `hellinger`, `chord`, `sqrt`, `log1p`, `wisconsin`, `clr` with explicit zero policy); **≥ 15 dissimilarities** incl. Bray–Curtis, binary & quantitative Jaccard, Sørensen/Dice, Chord, Hellinger, Euclidean, Manhattan, Cosine, Canberra, Gower (mixed), Morisita–Horn, Raup–Crick, squared-chord. |
| **2. Diversity & assemblages** | Alpha suite (`richness`, `shannon`, `simpson`/`gini-simpson` with named convention, `fisher_alpha`, `berger_parker`, `chao1`, `ace`, Hill profiles $q = 0, 1, 2$ + seeded bootstrap CIs); individual rarefaction + Good–Turing coverage *(existing exact kernel)*; sample-based rarefaction/accumulation; **SQS** (shareholder quorum subsampling); beta diversity (Whittaker / Koleff); `count_homogeneity` *(existing exact fixed-margin Pearson MC + dual Holm families + envelopes)*. |
| **3. Ordination & clustering** | PCA, PCoA *(preserving eigengap identifiability & negative-inertia diagnostics)*, NMDS (multi-start + stress/Shepard diagnostics), CA, CCA, RDA, LDA/CVA; hierarchical clustering (UPGMA/average, Ward, complete, single + optional bootstrap support), k-means, seriation. |
| **4. Multivariate tests & indicators** | PERMANOVA *(1-way + stratified `strata` blocks; preserving exact subset enumeration, seeded MC Clopper–Pearson interval & dispersion)*, ANOSIM, PERMDISP (descriptive + permutation test), Mantel & partial Mantel, SIMPER, IndVal. |
| **5. Univariate, bivariate & allometry** | Assumption-aware labelled univariate comparisons (Welch/Student $t$, permutation test, Mann–Whitney, Kruskal–Wallis + Dunn, one-way ANOVA + Tukey); OLS, Major Axis (MA), Reduced Major Axis (`rma`, *preserving exact Warton magnitude CI/test & direction test*, plus **multi-group Warton slope/elevation tests**), and `rma_paired` *(preserving seeded specimen bootstrap & MC resolution)*. |
| **6. Stratigraphy, ranges & time series** | Exact-rational **CONISS** + broken-stick zone retention *(preserving `Fraction` kernel & exact ties)*; first/last appearances & range-through diversity; classical range CIs (Strauss–Sadler / Marshall); **Foote per-capita & Alroy three-timer/gap-filler turnover rates**; Lomb–Scargle periodogram (explicit detrending & frequency units), ACF/CCF, Mann–Kendall trend, LOESS / running smoothers. |
| **7. Morphometrics, spatial & directional** | Circular & axial statistics (mean angle, resultant length $R$, Rayleigh, Rao's spacing, Watson's $U^2$, Watson–Williams); 2D Procrustes GPA + tangent PCA; Elliptic Fourier Analysis (EFA) for closed outlines; spatial point patterns (Clark–Evans nearest-neighbour, Ripley's $K/L$). |
| **8. Palaeoenvironmental calibration** | Modern Analogue Technique (**MAT**: squared-chord distance, $k$ nearest analogues, declared cutoff + explicit abstention when no analogue qualifies, LOO/bootstrap RMSEP/$R^2$/bias) and Weighted Averaging (**WA** and **WA-PLS** with LOO/bootstrap RMSEP/$R^2$/bias). |
| **9. Publication-quality plotting (`[plot]`)** | Editable Matplotlib `.plot()` methods accepting optional `ax=` and returning `(fig, ax)` (or equivalent figure handles): multi-panel stratigraphic/pollen + CONISS dendrogram diagram, ordination biplot/triplot, rarefaction/SQS curves, Shepard/scree plots, RMA/allometry scaling plot, rose diagram, Procrustes/EFA outline plot, and calibration observed-vs-predicted / residual plot. |

### Explicit Cycle 1 Exclusions (deferred cleanly to Cycle 2+ — Beyond PAST)

Do **not** implement these in Cycle 1 (keep the architecture cleanly extensible for them later):
- Age-model ensemble propagation (Bacon/Bchron posteriors carried through CONISS/fluxes/spectra/turnover)
- Spatially/stratigraphically blocked h-block CV & random-TF significance tests
- General restricted/serial time-series permutation schemes beyond basic `strata` blocks
- Coverage-based extrapolation, live/cached PBDB or live Neotoma API retrieval
- DCA, Unitary Associations (Case 14), cladistics/phylogenetics (Case 6), ¹⁴C calibration curves, kriging/geostatistics, ARMA, generic ML classifiers/UMAP

---

## 4. Maturity Ladder, Verification Oracles & Hard Gates

### 4.1 Visible Maturity Ladder

Every exported operation and every returned `Result` must expose a maturity status:
- **`experimental`** — Tier 1 invariants only (emits a clear warning on use).
- **`cross-checked`** — Tier 1 invariants + at least one independent reference oracle (`R`, `PAST 5.4`, or exact analytical textbook/closed-form truth table).
- **`verified`** — Tier 1 invariants + two independent oracle classes (or exact closed-form/enumeration + independent R/PAST reference) + adversarial edge-case battery + discrepancy ledger closed.

**Cycle 1 release gate:** Zero `experimental` operations in the `v1.0.0` public export surface. Every exported operation must be at least **`cross-checked`**, and all **7 ported baseline kernels** must be **`verified`** with zero regressions against existing committed `references/{r,past,blind}/` and `benchmarks/past/` oracles.

### 4.2 Scalable Verification & Conventions Architecture

- **Data-driven oracle runner:** Replace per-method boilerplate with a parameterised oracle harness combining:
  1. **Exact & metamorphic properties:** Closed-form identities, exact small-$n$ enumeration, row/column relabelling invariance, scale/translation laws, metric/semi-metric axioms, rarefaction endpoint/monotonicity identities, `SeedSequence` determinism, Clopper–Pearson bounds.
  2. **Committed offline R references (`references/r/`):** Retain all existing committed JSON oracles (`vegan`, `rioja`, `smatr`, `permanova`) and add compact JSON references (with reproducible R generator scripts and recorded package versions) for newly added R-comparable methods where R packages are available. **Zero R runtime required in `pytest` or CI.**
  3. **PAST 5.4 captures & Conventions Ledger:** Retain existing PAST 5.4 capture verification (`references/past/`) and maintain a clear **Conventions Ledger** (`docs/conventions.md` or equivalent) recording explicit mathematical conventions (Simpson vs Gini–Simpson, binary vs quantitative Jaccard, PCA/PCoA scaling, Bessel $N$ vs $N-1$, PAST `1 - d` similarity, etc.) and explaining any intentional differences rather than tuning silently to a comparator.
  4. **Adversarial edge cases:** Rank-deficient $n \ll p$ matrices, all-zero rows/columns, single-sample diversity, tied distances/CONISS ties, near-tied PCoA eigenvalues (`C04`), duplicated blocks (`dielasma` L2), `NaN`/`Inf` rejection, negative/fractional count rejection.
- **Worked-recipe proof:** Include concise, runnable worked recipes covering **12 of the 14 legacy 2001 PAST case studies** (excluding Case 6 cladistics and Case 14 unitary associations; using CA for Cases 9–10; skipping gracefully only if the 15 fetched datasets are absent, while running cleanly when fetched or supplied) and concise (`<= 40`-line) `palaeokit` reproductions of the core analytical questions from the **7 existing `analyses/` studies** (confirming `coed-duon-llanvirn` and `dielasma` run cleanly through `palaeokit`, and `lake-selina-zonation` computes proportions + CONISS + plot without any dummy Bray–Curtis PCoA).

### 4.3 Hard Engineering, Packaging & Performance Gates

1. **Packaging & optional-dependency isolation:** `uv build` produces a clean wheel and sdist; installing the minimal wheel (`palaeokit` alone, with only `numpy` and `scipy`) into a fresh isolated venv outside the checkout must import cleanly in **`< 300 ms`** and execute non-plotting methods with **zero** `matplotlib`, `pandas`, `pydantic`, or `mcp` installed. Installing `palaeokit[plot,mcp]` must pass plotting and MCP tests cleanly.
2. **Test suite speed & cleanliness:** Full `pytest` suite passes with **0 failures, 0 errors** in **`< 120 s`** on `mini` (10-core Apple M4, 24 GiB RAM) with zero R runtime required.
3. **Memory & scaling guardrails (measured with full parent + worker process-tree RSS):**
   - Refuse or guard oversized quadratic distance allocations or unbounded permutation schedules cleanly before OOM.
   - Benchmark a **2,000 × 200 count assemblage matrix** (diversity + Hellinger transform + PCA + Bray–Curtis distance + hierarchical clustering, plus a 500 × 100 CONISS timing check), reporting wall time and peak summed process-tree RSS (**target `< 500 MiB`** peak RSS on the 2,000 × 200 workflow).
4. **Strict third-party hygiene:** Never commit `resources/` files (`past5manual.pdf`, the 15 unfetched legacy `.dat` datasets, or `vignettes/`) into Git; preserve `THIRD_PARTY.md` and `scripts/fetch_past.py`.
5. **Voluntary agent-adoption readiness:** Keep the public API, docstrings, `catalog()`/`find()`, error messages, and `<= 60`-line Agent Guide self-explanatory so an unprimed fresh agent can discover and use `palaeokit` directly (formal cross-lab unprimed adoption trial will be run by the adviser during Stage B3/B4 rather than inside B2).
