# `palaeokit` 6-Cycle Development Roadmap (`v1.0.0` → `v1.5.0` & PyPI)

- **Adopted:** 6 December 2026 (following the three-way capability audit of `palaeokit v1.0.0` against **PAST 5.4 [Oct 2026]** and **Hammer & Harper 2024, *Paleontological Data Analysis*, 2nd Ed.**)
- **Repository:** [`BWBrook/palaeokit`](https://github.com/BWBrook/palaeokit) (MIT code / CC BY-SA 4.0 docs)
- **Lead scientist:** Barry W. Brook (University of Tasmania)
- **Operating principle:** Cycle 1 (`v1.0.0`) was the sole from-scratch Track B rebase. **Cycles 2–6 are strictly additive minor-version extensions** on top of the locked `v1.0.0` architecture (`numpy` + `scipy` core, lazy `[plot]`/`[mcp]`, semantic containers, automatic provenance/replay, zero R runtime in `pytest`/CI, zero `experimental` public defaults, cross-version `replay()` compatibility).

---

## Cycle Overview

| Cycle | Target Version | Status | Focus | Release & Archive Milestone |
|---|---|---|---|---|
| **1** | **`v1.0.0`** | **Shipped** (`ad2306b`) | Core 90-op PAST-class spine, semantic containers, guardrails, provenance/replay, 12/14 PAST 2001 cases | GitHub Release + Zenodo DOI [`10.5281/zenodo.24880732`](https://doi.org/10.5281/zenodo.24880732) (`1.3 MB` deduplicated pilot archive) |
| **2** | **`v1.1.0`** | **Shipped** (`57c1404`) | **Core Analytical Parity** — single-table / single-section PAST 5.4 + H&H (2024) parity across all 8 domains + lightweight `Tree`/Newick/PCMs + 35 `v1.0.0` variant closures | PR #2 + `8/8` CI green + GitHub Release + Zenodo DOI [`10.5281/zenodo.25121136`](https://doi.org/10.5281/zenodo.25121136) (`3.0 MB` deduplicated pilot archive) |
| **3** | **`v1.2.0`** | **Shipped** (`8b28640`) | **Specialist Engines Parity** — Cladistics/Parsimony (PAST Case 6) + stratigraphic congruence; Multi-section Biostratigraphy (UA [Case 14], RASC/CASC, CONOP, Graphic Correlation, AEO, Sequence Slotting); Advanced time-series, outlines & domain models | PR #3 + `8/8` CI green + GitHub Release + Zenodo DOI [`10.5281/zenodo.25168313`](https://doi.org/10.5281/zenodo.25168313) (**14/14 PAST 2001 cases**, `1.3 MB` deduplicated pilot archive) |
| **4** | **`v1.3.0`** | Planned | **UX & Visualization Upgrade** — Lead scientist's upcoming UX revision + H&H (2024) Ch. 3 visualization expansions | PR + CI green + GitHub Release + Zenodo DOI |
| **5** | **`v1.4.0`** | Planned | **Beyond PAST (Frontier)** — Radiocarbon calibration + Bayesian/MC age–depth models & ensemble propagation, $h$-block CV & random-TF tests, restricted/serial/cyclic permutations, iNEXT/$4H$ extrapolation, live/cached PBDB & Neotoma v2 clients | PR + CI green + GitHub Release + Zenodo DOI |
| **6** | **`v1.5.0`** | Planned (optional pre-PyPI) | **ML, Manifolds, Geostatistics & PyPI Launch** — Native `numpy`/`scipy` classifiers, manifold ordination, Ordinary Kriging/variograms/gridding, 2D KDE & alignments + **PyPI publication (`palaeokit`)** | GitHub Release + Zenodo DOI + **PyPI publish** |

---

## Detailed Cycle-by-Cycle Scope & Deferred Backlog

### Cycle 1 — `v1.0.0` (Shipped, 6 Dec 2026)
- **Charter:** [charter.md](charter.md) (`palaeokit-1.0-charter-2026-12-05`)
- **Delivered:** 90 operations across 8 domains (48 `verified`, 42 `cross-checked`, 0 `experimental`), `2,441` offline `pytest` passes, `1,322/1,322` native PAST 5.4 capture matches, `8/8` cross-OS CI green, wheel `262 KB`, cold import `5.44 ms`.

### Cycle 2 — `v1.1.0` Core Analytical Parity (Shipped, 12 Dec 2026)
- **Charter:** [charter-cycle2.md](charter-cycle2.md) (`palaeokit-1.1-charter-2026-12-06`, with formal 4-op legacy variant-cap amendment)
- **Delivered (`BWBrook/palaeokit@57c1404`, PR #2 merged `2bda013`, Zenodo DOI [`10.5281/zenodo.25121136`](https://doi.org/10.5281/zenodo.25121136)):** **156 operations across 9 domains** (**66 new ops**; **101 `verified`**, **55 `cross-checked`**, **0 `experimental`**, **0 uncovered valid tuples**, **0 new ops over 15 variants**), `47` CRAN R packages pinned in `references/r/renv.lock`, `3,533` offline R-free `pytest` passes (`182/182` strict doctests+recipes, `1,059/1,059` PAST 5.4 captures, `4/4` `v1.0.0` replay bundles intact), clean-room MIT `dca` & `kmedoids`, `8/8` cross-OS CI green, wheel `392 KB`, sdist `409 KB`, process-tree RSS `< 268 MiB` across all 6 scaling workloads, `3.0 MB` deduplicated pilot archive.
- **Key domain additions:**
  - `data`: `log10`, `detrend`, `box_cox`, `alr`, `ilr`, `replace_zeros` (simplex-exact Martín–Fernández), `interpolate_series` (incl. sinc-Hamming), `read_tps`, +8 `distance` metrics (`simpson`, `ochiai`, `mahalanobis`, `correlation`, `spearman`, `morisita`, `horn`, `similarity_ratio`).
  - `univariate`: `summary_stats` (+BCa boot), `one_sample_test`, `paired_test`, `normality_test`, `outlier_test`, `variance_test` (+Fligner–Killeen CV), `distribution_test` (+Brunner–Munzel), `anova_two_way`, `anova_rm`, `friedman`, `ancova`, `correlation` (+Jeffreys $BF_{10}$, partial, Lovell $\varphi$), `contingency` (+$G$-test, Escarguel count-ratio CI), `linear_model` (multiple/MV/poly), `ar1_regression` (Prais–Winsten), `glm` (design-matrix IRLS), `nonlinear_fit` (10 PAST models + AIC), `mixture` (1D EM 4 families), `survival` (KM + Log-rank/Wilcoxon/Tarone–Ware); upgrades to `t_test`/`anova`/`ols`/`rma`/`major_axis` (Cohen's $d$, $\omega^2$, Welch ANOVA, Model II ICC, JZS $BF_{10}$, bands, DW/BP).
  - `diversity`: `incidence_richness` (Chao2, Jack1/2, Boot), `taxonomic_distinctness` ($\Delta, \Delta^*, \Delta^+, \Lambda^+$), `she`, `diversity_test` (Hutcheson/Brower/perm), `sad_fit` (4 SAD models); upgrades to `diversity` (+Squares, iChao1, Margalef, Menhinick, Pielou, Buzas–Gibson, Brillouin, unbiased Simpson, Chao–Shen, CIs), `rarefy` (+unconditional var & Hill $q=1,2$), `sqs`, `hill`, `beta_diversity`.
  - `ordination` & `multivariate`: `dca`, `kmedoids`, `neighbor_joining` (→ `Tree`), `manova` (4/7 Procrustes df), `hotelling`, `box_m`, `mv_normality`, `two_way_permanova`, `two_way_anosim`, `network_stats` (8 graph stats); upgrades to `pca`, `pcoa`, `ca` (CTR/COR/supp/relay), `cca`/`rda` (passive rows), `lda` (`predict`/priors), `hclust` (constrained arbitrary metric/silhouette), `kmeans` (silhouette), pairwise post-hoc on `permanova`/`anosim`/`permdisp`, two-sided `mantel`, `simper`.
  - `morphometrics`: 3D `landmarks`/`procrustes`, `bookstein`, `remove_size` (Burnaby/Elliott), `multivariate_allometry`, `tps` (2D warps/strains/Jacobian), `shape_regression` (+CAC/RSC), `disparity` (+rarefaction), `mardia_watson_wheeler`, `circular_correlation`, `spherical_summary` (3D Bingham/Jupp $S^*$, Kamb), `quadrat_dispersion` (Morisita), `moran_correlogram`, `cla`.
  - `stratigraphy`: `redfit`, `fourier_spectrum` (DFT + MTM), `time_frequency` (STFT + CWT w/ AR(1) $\chi^2$ + COI + bandpass), `runs_test`, `smoothing_spline`, `fir_filter`, `smooth_series` (Savitzky–Golay/Gaussian/EMA/NLM/Hampel), `markov_chain`; upgrades to `range_ci` (+Solow) & `range_through_diversity` (+Foote endpoint-adjusted).
  - `phylogenetics`: `read_newick`, `pic`, `pgls` (exact tip IDs, Pagel $\lambda$ ML profile, Smaers–Rohlf SEs), `phylo_rma`.

### Cycle 3 — `v1.2.0` Specialist Engines Parity (Shipped, 14 Dec 2026)
- **Charter:** [charter-cycle3.md](charter-cycle3.md) (`palaeokit-1.2-charter-2026-12-13`; full §3.A–F specialist engines, `14/14` PAST 2001 cases, zero §3.G trims, `625 KB` wheel / `750 KB` sdist caps, clean-room MIT, offline CRAN R comparators authorized in `renv.lock`)
- **Delivered (`BWBrook/palaeokit@8b28640`, PR #3 merged `4b83b96`, Zenodo DOI [`10.5281/zenodo.25168313`](https://doi.org/10.5281/zenodo.25168313)):** **199 operations across 9 domains** (**43 new specialist ops** on immutable `Characters` & `Sections`; **122 `verified`**, **77 `cross-checked`**, **0 `experimental`**, **0 uncovered valid tuples**, **0 new ops over 15 variants**), `strap 1.6-1` + `geoscale 2.0.1` + `pbapply 1.7-5` pinned in `references/r/renv.lock`, `4,195` offline R-free `pytest` passes (`227` strict doctests+recipes completing **14/14 PAST 2001 cases**, `1,059/1,059` PAST 5.4 captures, `8/8` two-generation `v1.0.0`+`v1.1.0` replay bundles intact across all 3 OSes), `8/8` cross-OS CI green (`49174353129`), wheel `503,807 B`, sdist `525,156 B`, cold import `8.98 ms`, peak RSS `271.97 MiB` across all 13 workloads, `1.3 MB` deduplicated pilot archive.
- **Key domain additions:**
  - **Cladistics & Phylogenetics (PAST Case 6, H&H Ch. 14):** `characters`, `read_characters` (NEXUS/TNT), `parsimony` (Exhaustive, Branch-and-Bound, heuristic `NNI`/`SPR`/`TBR`, Fitch & Wagner, CI/RI), `ancestral_states` (ACCTRAN/DELTRAN), `consensus` (strict & majority-rule), `character_bootstrap`, `bremer_support`, `stratigraphic_congruence` (`SCI`, `GER`, `MIG`, `MSM*`).
  - **Multi-Section Quantitative Biostratigraphy (PAST Case 14, H&H Ch. 13):** `sections`, `read_sections` (BioGraph/RASC/CONOP), `convert_sections`, `exclude_horizons`, `unitary_associations` (full Guex steps 1–9), `rasc`, `casc`, `conop` (simulated annealing), `graphic_correlation`, `appearance_event_ordination`, `sequence_slotting`.
  - **Advanced Time-Series, Outlines & Domain Models:** `arma`, `arma_intervention`, transdimensional MCMC `changepoints`, `wwz`, `walsh_spectrum`, `laplace_trend`, `prahl_test`, `event_spectrum`, `sinusoidal_regression`, `matching_pursuit`, `autoassociation`, `mantel_correlogram`, `cabfac`, `imbrie_kipp`, `factor_analysis`, `two_block_pls`, `hangle`, `eigenshapes`, `polar_fourier`, `slide_semilandmarks`, `fit_spiral`, `grain_size`, `species_packing`, `read_nts`, plus `read_tps` `CURVES=` and `disparity(Characters)` seams. *(Note: optional §3.G Cycle 2 trims such as `FastLTS`, `polyserial`/`tetrachoric`, partial `cca`/`rda`, `mst_spatial`, `CMH`/`Epps-Singleton` were unanimously kept out of Cycle 3 to preserve leanness and remain available if wanted later.)*

### Cycle 4 — `v1.3.0` UX & Visualization Upgrade (Planned)
- Lead scientist's dedicated UX design proposal (to be elaborated at Cycle 4 entry).
- Hammer & Harper (2024) Ch. 3 & PAST Plot expansions (`[plot]`): violin plots, normal Q–Q / PPCC plots, ternary plots + 2D KDE, 95% concentration ellipses / convex hulls / MST overlays on ordination & scatter, CA relay plots, mosaic & proportional Venn diagrams, multi-panel stratigraphic charts with ICS chronostratigraphic colours and lithology patterns.

### Cycle 5 — `v1.4.0` Beyond PAST: Chronology, Uncertainty & Inference Frontier (Planned)
- **Radiocarbon calibration** (`IntCal20`, `SHCal20`, `Marine20` + $\Delta R$ + percentile & HPD level-set CIs) paired directly with **classical Monte Carlo (`clam`-style) and Bayesian MCMC (`Bacon`/`Bchron`-style) age–depth models** (H&H §13.4) and **age-model ensemble propagation** across CONISS, fluxes, spectra, ranges, and turnover.
- **Spatially/temporally blocked (`h`-block) cross-validation** & **random-TF significance tests** for MAT / WA / WA-PLS calibration.
- **General restricted permutation schemes** beyond `strata` blocks (cyclic shifts, serial time-series, split-plot, toroidal/spatial nulls).
- **Coverage-based & size-based rarefaction extrapolation** (iNEXT / Chao et al. 2014 & Colwell $4H$ extrapolation beyond observed $N$).
- **Live & cached database clients** for Paleobiology Database (PBDB) and Neotoma v2 APIs.

### Cycle 6 — `v1.5.0` ML, Manifolds, Geostatistics & PyPI Launch (Planned)
- **Supervised ML classifiers (native `numpy`/`scipy`, H&H §6.20, §11.4):** `knn_classify`, `naive_bayes` (Gaussian/Multinomial/Bernoulli), `decision_tree` (CART Gini + cost-complexity pruning), `random_forest` (bagging + feature subsampling).
- **Nonlinear manifold learning & density clustering (H&H §10.11):** `isomap`, `spectral_embedding` (Laplacian eigenmaps), `umap`, `dbscan` (+ $k$-distance elbow).
- **Geostatistics & spatial interpolation (PAST pp. 260–267):** Semivariogram estimation & fitting (Spherical, Exponential, Gaussian, Cubic), `grid_interpolate` (IDW, TPS RBF, Multiquadric RBF, Ordinary Kriging w/ trend detrending, LOO CV & SE map), `kde2d`, `point_alignments` (Hammer 2009).
- **PyPI release:** Publish `palaeokit` to PyPI (`palaeokit` name confirmed available 6 Dec 2026) alongside Zenodo DOI and optional unprimed cross-lab agent-adoption benchmark.

---

## Permanently Out of Scope (All Cycles)

- Tomographic / micro-CT voxel & mesh processing, segmentation, FEA, and CFD (Hammer & Harper 2024 Ch. 8) — belongs in specialized 3D mesh/FEM/CFD tools.
- Deep neural networks and CNN image classification (Hammer & Harper 2024 §6.20.4–6.20.5) — requires PyTorch/JAX & GPUs.
- Full ML / Bayesian molecular phylogenetic inference (`MrBayes`, `BEAST`, `IQ-TREE`, H&H §14.8) — specialized C++ engines.
- Desktop GUI chrome, spreadsheet expression evaluators (Python is the host language), geodetic datum converters (`pyproj`, incl. Vincenty WGS84 distance), OpenStreetMap (removed in PAST 5.4), and Laskar (2004) orbital insolation (requires external 250 MB ephemeris table).
