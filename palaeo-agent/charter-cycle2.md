# Project Charter — `palaeokit v1.1.0` (Track B, Cycle 2 — Core Analytical Parity)

- **Charter ID:** `palaeokit-1.1-charter-2026-12-06`
- **Project:** `palaeokit` (strictly additive minor-version extension of `BWBrook/palaeokit@v1.0.0`, `ad2306b`; curated baseline `32673ef`)
- **Lead scientist:** Barry W. Brook (University of Tasmania)
- **Continuing adviser:** Gemini 4 Neon
- **Date adopted:** 6 December 2026
- **Delegation boundary:** This Charter locks scientific scope, additive backwards-compatibility contracts, resolved mathematical conventions, hard verification/packaging/performance gates, and explicit Cycle 3–6 deferrals (`docs/operating-notes.md` §0). Internal module decomposition, helper abstractions, and implementation details remain each independent scientist's judgement.

---

## 1. Identity, Additive Contract & Unified Engine Invariants

1. **Strictly additive minor release (`1.0.0 → 1.1.0`):** Cycle 2 builds on the released `v1.0.0` foundation—it is **not** a from-scratch rebase. Preserve all 90 existing `v1.0.0` public operation names, positional/keyword contracts, default scientific values, semantic containers, `Result`/`Record` provenance schema, CLI/MCP surface, and the `1,322/1,322` native PAST 5.4 capture floor.
2. **Core dependencies unchanged:** Strictly **`numpy` and `scipy` only** (`requires-python >= 3.11`). Do **not** add `pandas`, `statsmodels`, `scikit-learn`, `scikit-bio`, `networkx`, `dendropy`, `pydantic`, or R as runtime dependencies. Optional `[plot]` (`matplotlib`) and `[mcp]` (`mcp`) stay lazily imported. Zero R runtime in `pytest` or CI.
3. **Cohesive, agent-discoverable public API:** Target roughly **50–60 cohesive new public operations** (`90 → ~145–150` total) plus targeted additive upgrades to existing `v1.0.0` ops, grouped cleanly by estimand and input/output contract per `docs/adding-operations.md` Rule 1. Keep `src/palaeokit/guide.md` concise (`<= 60` lines) and preserve crisp `catalog()`, `find()`, and `describe()` discovery.
4. **Minimal plotting in Cycle 2:** Provide clean, lazy Matplotlib `.plot()` handlers (following `src/palaeokit/plots/_base.py`) for newly added visualisable operations without undertaking a full UX or H&H Ch. 3 plotting overhaul (reserved for Cycle 4 `v1.3.0`).
5. **Third-party hygiene:** Never commit or redistribute any file from `resources/` (`past5manual.pdf`, unfetched legacy `.dat` datasets beyond `dielasma.dat`/`llanvirn.dat`, `vignettes/`).

---

## 2. Mandatory Pre-Implementation Architectural Foundations

Resolve these four structural seams cleanly before adding domain kernels:

1. **Cross-version `replay()` contract (verified against real `v1.0.0` bundles):**
   - Three genuine `v1.0.0` bundles generated from tag `v1.0.0` (`ad2306b`) are supplied in `output/v1.0.0-bundles/` (`seeded-lineage`, `landmarks-2d`, `maturity-upgrade`). Commit them as permanent test fixtures (e.g., under `tests/fixtures/v1.0.0-bundles/`).
   - Keep **same-version** `replay()` strict on exact record IDs and keys.
   - For **cross-version** bundles (`bundle.package != current`), verify archive SHA-256 integrity, map historical → new step IDs along the lineage, verify archived arguments, seeds, and all stored scientific values match within tolerance, and report newly introduced additive fields as `"added"` (not `"unexpected"`), so all three frozen `v1.0.0` bundles replay **`ok=True`** under `v1.1.0`.
2. **Index builder, variant-product cap & amended-test ledger:**
   - Add `"phylogenetics"` to `scripts/build_index.py::DOMAINS`.
   - Register the 3 deterministically refused `clark_evans(correction="donnelly", window="convex_hull")` tuples in `_unreachable()` (or decorator declarations), and update `scripts/build_index.py --check` to **fail (non-zero exit)** whenever `uncovered_valid_tuples > 0`.
   - **Variant-product discipline:** Cap declared reachable `variants=` tuples at **`<= 15` per operation**, with 100% of reachable tuples directly oracle-backed. Put new smoothers/filters with distinct edge semantics in a sibling operation (e.g., `smooth_series`) rather than exploding `running_smooth`'s Cartesian product.
   - Preserve the `2,441` `v1.0.0` test floor. Only the ~3 contract/version tests (`tests/test_registry_contract.py` inventory reference → `docs/cycle-2-plan.md`, keeping `docs/cycle-1-plan.md` intact; experimental-tier test refactored onto a synthetic unregistered stub; pinned `"palaeokit 1.0.0"` version check in `test_provenance.py`; plus refusals intentionally promoted into capabilities such as 3D `Landmarks`) may be updated—log every amended test explicitly in `output/B2-report.md` with **zero loosened numerical tolerances**.
3. **Immutable `Tree` container & 3D `Landmarks`:**
   - Implement immutable `Tree(Provenanced)` (exported in public infrastructure) representing rooted or unrooted trees with unique tip labels, topology/edges, branch lengths distinguishing `0.0` from missing (`None`), deterministic canonical `.hash`, and `"type": "tree"` serialization in `_provenance.py` (`_encode`/`_decode`) for full `palaeokit-bundle/1` capture and replay.
   - Extend `Landmarks` to support **2D and 3D** configurations (`attrs["dimensions"]`, defaulting to `2` when absent so all `v1.0.0` 2D callers, hashes, and bundles remain identical). Auto-infer dimension from `(n, k, 2|3)` tensors; require explicit `dimensions=3` for flat `x1 y1 z1 ...` tables; check 3D coplanarity cleanly.
4. **Natural-language discovery check:** Add a committed discovery contract test verifying that representative natural-language queries for newly added operations (e.g., `"related species regression"` → `pgls`, `"red noise spectrum"` → `redfit`, `"thin plate spline"` → `tps`, `"detrended correspondence"` → `dca`) rank the target op in the top 3 of `find()`.

---

## 3. Target Analytical Scope (`v1.1.0` — Core Analytical Parity)

### 3.1 Close All 35 `v1.0.0` Uncovered Valid Runtime Variant Tuples
Close every currently uncovered valid tuple so `scripts/build_index.py --check` reports `uncovered_valid_tuples: 0` and `0` `experimental` operations:
`neotoma_extract` (8), `mann_whitney` (9), `watson_u2` (3 axial), `clark_evans` (9 valid), `wa` (4), `wapls` (2 saturated).

### 3.2 Domain-by-Domain Capabilities (~56 Cohesive New Ops + Targeted Upgrades)

| Domain (`v1.0` → `v1.1`) | New Cohesive Operations | Additive Upgrades to `v1.0.0` Ops |
|---|---|---|
| **`data`** (`23 → ~31`) | `log10`, `detrend`, `box_cox` (ML & Shapiro–Wilk $\lambda$), `alr`, `ilr`, `replace_zeros` (simplex-exact Martín–Fernández), `interpolate_series` (linear, cubic, antialiasing sinc-Hamming), `read_tps` (Rohlf 2D/3D landmarks & outlines) | `clr` (`zeros="multiplicative"`), `distance` (+8: `simpson`, `ochiai`, `mahalanobis`, `correlation`, `spearman`, `morisita`, `horn`, `similarity_ratio` — **no Vincenty**) |
| **`univariate`** (`10 → ~28`) | `summary_stats` (15 metrics + basic/percentile/BCa boot), `one_sample_test` ($t$, Wilcoxon exact/asymp, Crawford–Howell, binomial proportion + Clopper–Pearson/Wald), `paired_test` (paired $t$+exact perm+JZS $BF_{10}$, paired Wilcoxon exact/MC, Sign), `normality_test` (Shapiro–Wilk, AD, Lilliefors, Jarque–Bera), `outlier_test` (Grubbs, Dixon $Q$, Rosner GESD), `variance_test` ($F$+mean-centered perm, Levene, Brown–Forsythe, Bartlett, Fligner–Killeen CV), `distribution_test` (2-sample KS, AD, Brunner–Munzel+studentized perm, Mood's median), `anova_two_way` (fixed/random/nested, explicit `ss=` on unbalanced), `anova_rm` (1- & 2-way RM + GG/HF $\varepsilon$), `friedman` (+ adjusted paired Wilcoxon), `ancova` (adjusted means & slope homogeneity), `correlation` (Pearson+Jeffreys $BF_{10}$, Spearman, Kendall, partial, Lovell $\varphi$, covariance), `contingency` ($r\times c$ $\chi^2$/Yates/MC, $G$-test, Fisher exact, Cramér's $V$, adjusted residuals, Escarguel ratio-of-counts CI), `linear_model` (multiple/multivariate OLS + Wilks $\lambda$, polynomial deg 1–5 + AIC), `ar1_regression` (Prais–Winsten AR(1)), `glm` (design-matrix IRLS: Normal/Gamma/Binomial/Poisson × canonical/alt links, deviance, AIC, $G$-test), `nonlinear_fit` (10 PAST growth/ecological curves + AIC + bootstrap), `mixture` (1D EM Normal/Lognormal/Exp/Poisson + $\text{AIC}_c$), `survival` (Kaplan–Meier + Log-rank/Breslow–Wilcoxon/Tarone–Ware) | `t_test` (+Cohen's $d$, JZS $BF_{10}$), `anova` (+$\omega^2$, Welch ANOVA, Model II random-effects ICC, JZS $BF_{10}$), `ols`/`rma`/`major_axis` (+zero-intercept, Working–Hotelling/prediction bands, Durbin–Watson & Breusch–Pagan checks) |
| **`diversity`** (`15 → ~20`) | `incidence_richness` (Chao2, Jack1, Jack2, Bootstrap across quadrats), `taxonomic_distinctness` (Clarke–Warwick $\Delta, \Delta^*, \Delta^+, \Lambda^+$ + MC funnel CI), `she` (Hayek–Buzas SHE), `diversity_test` (Hutcheson Shannon $t$, Brower Simpson $t$, fixed-margin permutation), `sad_fit` (Geometric, Fisher Log-series, Preston Log-normal, MacArthur Broken-stick + $\chi^2$ GoF) | `simpson(form="unbiased")`, `diversity` (+`squares`, `ichao1`, `margalef`, `menhinick`, `pielou_j`, `buzas_gibson`, `brillouin`, `chao_shen`, analytical CIs), `rarefy` (+unconditional variance & Hill $q=1,2$), `sqs` (+`exclude_dominant`, `ignore_singletons`), `hill` (+bootstrap CI), `beta_diversity` (+gradient `wilson_shmida`, `mourelle`, `harrison_1`) |
| **`ordination`** (`10 → ~13`) | `dca` (DECORANA + Oksanen–Minchin fixes), `kmedoids` (PAM + silhouette), `neighbor_joining` (Saitou–Nei + Kuhner–Felsenstein clamping → unrooted `Tree`) | `pca` (+within/between-group, supplementary vars, Bartlett sphericity, KMO), `pcoa` (+exponent `c`, Cailliez/Lingoes), `ca` (+CTR/COR [PAST 5.3], supplementary vars [PAST 5.4], relay order), `cca`/`rda` (+passive/mystery row projection), `lda` (+out-of-sample `predict`, priors), `hclust` (+stratigraphically constrained arbitrary metric, silhouette), `kmeans` (+silhouette) |
| **`multivariate`** (`7 → ~14`) | `manova` (Wilks $\lambda$/Rao $F$, Pillai, explicit `constraints=` df, pairwise Hotelling $T^2$), `hotelling` (1-sample/2-sample/paired + exact sign-flip perm), `box_m`, `mv_normality` (Mardia skewness/kurtosis + Doornik–Hansen), `two_way_permanova` (explicit `ss=`, reduced-model residual perm within `strata`), `two_way_anosim` (replicated/unreplicated), `network_stats` (8 unweighted graph statistics) | Pairwise post-hoc on `permanova`/`anosim`/`permdisp`; two-sided `mantel`; optional `euclidean`/`cosine`/`chord` on `simper` |
| **`morphometrics`** (`11 → ~23`) | `bookstein`, `remove_size` (Burnaby isometric/allometric, Elliott), `multivariate_allometry` (Jolicoeur PC1 + bootstrap), `tps` (2D TPS grid, bending energy, principal & partial warps, affine/uniform component, Jacobian area & principal strains), `shape_regression` (2D/3D shape on covariate + CAC/RSC), `disparity` (sum/mean variance, range, pairwise distance + rarefaction/bootstrap on morphometric or discrete-character PCoA), `mardia_watson_wheeler`, `circular_correlation`, `spherical_summary` (3D Trend/Plunge & Dip/Strike, Schmidt/Wulff projection, Vollmer–Kamb density, Bingham/Jupp $S^*$), `quadrat_dispersion` (Morisita $I_\delta$ & Smith–Gill $M_{IS}$), `moran_correlogram` (distance-class Moran's $I$ + Legendre–Legendre envelope), `cla` (Correlation Length Analysis) | 3D `landmarks` (+centroid size & inter-landmark distances) & 3D `procrustes` (+full-GPA scaling option), `circular_summary` (+circular KDE, $\chi^2$, boot CI), `clark_evans` (+`torus`), `ripley_k` (+fractal dimension slope) |
| **`stratigraphy`** (`11 → ~19`) | `redfit` (Schulz & Mudelsee uneven AR(1) red-noise WOSA spectral test), `fourier_spectrum` (DFT + Mann–Lees Multitaper MTM w/ red noise), `time_frequency` (STFT + Torrence–Compo CWT Morlet/Paul/DOG + COI + AR(1) $\chi^2$ + bandpass), `runs_test` (3 modes + MC), `smoothing_spline` (weighted cubic de Boor + GCV/CV), `fir_filter` (Parks–McClellan LP/HP/BP/BS), `smooth_series` (Savitzky–Golay, Gaussian, EMA, Non-local means, Hampel), `markov_chain` (ordinary & embedded) | `range_ci` (+`solow` 2003 non-stationary endpoints), `range_through_diversity` (+Foote endpoint-adjusted richness) |
| **`phylogenetics`** (`0 → 4`, new domain) | `read_newick`, `pic` (Felsenstein/Garland), `pgls` (Brownian + fixed $\lambda=0/1$ or residual ML + $x$/$y$/joint/residual profiles + Smaers–Rohlf SEs), `phylo_rma` | *(Uses `Tree`; `neighbor_joining` returns unrooted `Tree`)* |
| **`calibration`** (`3 → 3`) | — | Close remaining 6 `wa`/`wapls` uncovered tuples |

### 3.3 Resolved Mathematical Conventions (Comparator-Anchored + Conventions Ledger)
Anchor every method to primary literature and canonical offline comparators, documenting every intentional difference from PAST 5.4 in `docs/conventions.md`:
1. **Integer `morisita` dissimilarity:** Classic integer Morisita similarity can exceed `1` on tiny counts (e.g., `(2, 1)` vs `(1, 2)` yields `4/3`, making `1 - s = -1/3`). Preserve `Distance`'s non-negativity invariant cleanly (either clamp to `0.0` with an explicit diagnostic/convention note or use the bounded form, documenting the exact formula and edge behaviour in `docs/conventions.md`).
2. **Martín–Fernández zero replacement:** Implement simplex-exact $(1 - z\delta/c)x_j$ (Martín–Fernández et al. 2003, eq. 6), not PAST p. 19's printed typo omitting $\delta$; require explicit caller `delta`.
3. **`box_cox` positivity:** Refuse non-positive values (`nonpositive_values`) unless an explicit shift parameter is supplied—never silently shift to `min = 1` as PAST p. 17 does.
4. **3D Procrustes `manova` constraint df:** Require explicit `constraints=` when covariance is rank-deficient from GPA; derive `4` for 2D and **`7`** for 3D unit-size GPA (3 translations + 3 rotations + 1 scale; `6` only when size is kept) and ledger PAST p. 143's `6`.
5. **Unbalanced two-way ANOVA & PERMANOVA:** Refuse empty cells (`empty_cells`) and require explicit `ss=` (`"type2"`/`"type3"` or `"marginal"`/`"sequential"`) when cell counts are unequal; test $A \times B$ against $A + B$ and permute reduced-model residuals within declared `strata`.
6. **`glm`:** Design-matrix IRLS accepting 1 or multiple predictors (with PAST's single-predictor GLM as the special case), refusing domain violations, rank deficiency, and complete separation.
7. **`dca`:** Stabilized Hill & Gauch (1980) + Oksanen & Minchin (1997) DECORANA anchored to `vegan::decorana`, ledgering PAST's `×100` axis display scale.
8. **`redfit` & `cwt`:** Schulz & Mudelsee (2002) WOSA with 50% overlap and AR(1) $\tau$ (verifying deterministic $\tau$, WOSA, AR(1) null, and $\chi^2$ levels directly, plus MC seed determinism); Torrence & Compo (1998) CWT with **AR(1)** red-noise $\chi^2$ significance (correcting PAST p. 223's "MA(1)" typo).
9. **`pgls` & `pic`:** Match tips strictly by exact ID (`tip_mismatch` on mismatch; never silently drop row 1 as an outgroup as PAST p. 140 does); refuse missing branch lengths unless explicitly opted into unit lengths; evaluate Pagel's $\lambda$ including both `0` and `1` endpoints and flag boundary estimates cleanly.

### 3.4 Explicit Deferrals (DO NOT Implement in Cycle 2)
- **Deferred to Cycle 3 (`v1.2.0`):** `sequence_slotting` (two-section correlation → belongs with Cycle 3's UA/RASC/CONOP), secondary outline engines (`hangle`, `eigenshapes`, `polar_fourier`), `factor_analysis` & `two_block_pls` (paired with Cycle 3's CABFAC), `FastLTS`, latent `polyserial`/`tetrachoric` correlations, `sinusoidal_regression` (Matching Pursuit), partial/categorical/per-axis `cca`/`rda`, `mantel_correlogram` periodogram/scalogram & `autoassociation`, Peres–Neto PCA bootstrap, `mst_spatial`, `.nts` reader, Shrout–Fleiss ICC, `CMH`/`risk_odds`, `Epps-Singleton`, spreadsheet reshapes (UA↔RASC → Cycle 3), plus all Cycle 3/4/5/6 engines (Parsimony, UA/RASC/CONOP, ARMA, MCMC changepoints, $^{14}\text{C}$, age models, ML/UMAP/Kriging).
- **Dropped permanently:** Vincenty WGS84 geographic distance (geodesy out of scope).

---

## 4. Verification Oracles & Hard Engineering Gates (B2–B4)

1. **Zero `experimental` ops & zero uncovered valid tuples:** Every new op at least **`cross-checked`**, with **`>= 30`** new ops achieving **`verified`** (2+ independent oracle classes + adversarial edge battery + closed discrepancy ledger). `uv run python scripts/build_index.py --check` exits **`0`** with `uncovered_valid_tuples: 0` and `experimental: 0`.
2. **Offline oracle integrity:** Use exact closed forms, small-$n$ enumerations, published primary tables, and committed offline R generator JSONs under `oracles/<domain>/*.json`. Any R package invoked by a generator script must be recorded with its version in `source` and pinned in `references/r/renv.lock`. **Zero R runtime in `pytest` or CI.** Manual PAST 5.4 GUI captures stay optional / off the critical path.
3. **Zero regressions & cross-version replay:**
   - All `2,441` baseline tests & `1,322/1,322` PAST 5.4 captures pass (explicitly documenting the ~3 amended contract/version tests with zero loosened numerical tolerances).
   - All 3 frozen `v1.0.0` bundles (`seeded-lineage`, `landmarks-2d`, `maturity-upgrade`) replay **`ok=True`** in `pytest`.
   - `uv run pytest -W error::palaeokit._errors.MaturityWarning --doctest-modules src/palaeokit tests/test_recipes.py` passes cleanly.
4. **Packaging, speed & memory (measured with full parent + worker process-tree RSS):**
   - `uv build` + `scripts/check_wheel.py`: **`wheel < 500,000 B`**, **`sdist < 650,000 B`**, minimal isolated wheel resolves strictly `['numpy', 'palaeokit', 'scipy']`, cold `import palaeokit < 300 ms` (zero eager `numpy`/`scipy`/`matplotlib`/`mcp` imports).
   - Offline installed-wheel full `pytest`: **`< 120 s`** on `mini`, `0` failures, `0` errors (with `Rscript` stripped from `PATH`).
   - `scripts/benchmark_scaling.py`: peak summed process-tree RSS **`< 500 MiB`** on the 2,000×200 assemblage, 500×100 CONISS, and newly added quadratic/cubic Cycle 2 workloads (**512-tip `pgls`**, `kmedoids`, `tps`, `cwt`), with `square_guard` / `resource_limit` firing cleanly before oversized allocations.
   - `docs/cycle-2-plan.md` updated with the locked Cycle 2 inventory (preserving `docs/cycle-1-plan.md`); `src/palaeokit/guide.md <= 60` lines; `gitleaks` clean (`0` leaks).
