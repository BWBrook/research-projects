# State: `rc-dates` (Workflow A pilot)

Updated: 8 December 2026, Australia/Hobart. **Adviser:** Gemini 4 Neon.

## Baseline and scientists

- **Source commit:** `rc-dates@890a570dc6ef96fd94bbb3eb012d17d7f86eca29` (`main`, clean)
- **Curated baseline commit:** `0bf856f46ffa0ada99be65a56a4502b49c5cae35` (44 manifest files + 5 PNG previews of PDF figures, single commit, remote-free clones; local paths in gitignored `local.json`)
- **Scientists (desktop-app primary surface):**
  - **OpenAI:** `gpt-6.2-astra` (Codex) — **A1 complete** (`output/A1-assessment.md` read & verified)
  - **Anthropic:** `fable` / Fable 5.2 (Claude Code) — **A1 complete** (`output/A1-assessment.md` read & verified)
  - **Google:** `gemini-4-carbon-high` (Antigravity, isolated from Neon adviser) — **A1 complete** (`output/A1-assessment.md` read & verified)

## Completed: Stage A1 (Independent editorial conception)

All three scientists respected every isolation boundary, found **no material scientific contradiction**, and converged independently on four diagnoses:
1. **Broken Methods–Results order:** `main.md` hooks on AustArch (§1), starts Methods with AustArch (§2.1–2.2), then flips Results to Simulations first (§3.1–3.2) and pushes AustArch to §3.3 / Fig. 6.
2. **Stage-stitching and repetition:** Stage 2 (10-fold) and Stage 6 (1.5–5-fold) are narrated chronologically rather than as one unified dose-response design; findings are retold up to 6×; Methods + captions consume nearly 2,000 words while Results get ~870; superseded `v1`/`v2` noise checks are rehearsed at length ahead of Stage 7.
3. **`estimands.md` mixes sound scientific bounds with style over-policing:** All three endorsed the core scientific bounds and independently flagged literal sentence-grain subject policing, verbatim required phrases (`"cannot, by itself"`), and over-broad phrasing bans.
4. **Distinct independent catches worth carrying into A2:**
   - *Codex:* `main.md` §3.1 says "mean absolute contrast" (`mean(|c|)`), whereas `C15` and Fig. 4 report magnitudes of **signed means** (`|mean(c)|`).
   - *Claude:* Missing all-date weak-trend comparator—verified directly in `stage6_selection_rates.csv` as **98.2–99.6%** (`r_all`, ratio 1.5); unbound §3.3 empirical bracketed numbers (`C08`).
   - *Gemini:* Frozen Fig. 2/3 label mismatch (*"truth-consistent state"* vs. *"correct direction"*) and unexplained 116- vs. 68-site shell/bone filter asymmetry.

**Key editorial divergence:** Codex and Claude recommend **Archive-First** (open with the 68-site, 5,500-year Australian shift; Codex's 2-paragraph prose specimen stood out strongly for voice); Gemini recommends **Mechanism → Unified Simulation → Archive** (preserves Figure 1–6 numbering). Claude also proposed demoting Fig. 4 to SI and adding a compact empirical table; Codex and Gemini keep all 6 figures.

## Completed: Stage A2 (Three independent full manuscript rewrites)

All three scientists delivered `output/A2-main.md`, `output/A2-figures.md`, and `output/A2-coverage.md` (verified directly on disk: zero `{.Cxx}` spans, zero invalid citation keys, zero double-anonymity leaks, 0.8–3.3% 8-gram overlap with baseline `main.md`).

- **Apples-to-apples Pandoc-rendered whitespace counts** (baseline = `5,044` [DOCX `4,987`], Abstract `250`, 45 citations):
  - **Codex (`gpt-6.2-astra`):** **4,472** total (Abstract **202**, captions **585**), **27** citations (dropped 18 baseline refs, including co-authors Ulm 1996 and Williams 2015/2016), **0.8%** overlap. Best pure prose voice and tightest length; used a 5-section narrative arc (non-standard IMRaD) with Archive-First; nailed `1,872,000 = 720,000 + 1,152,000` combined row count.
  - **Claude (`claude-fable-5-2`):** **4,746** total (Abstract **230**, captions **507**), **45/45** baseline citations intact, **3.3%** overlap. Strongest standard JAS IMRaD + Archive-First structure, claim-driven Results subheadings, cleanest fidelity (verified 50% constant directionality and flagged `stage6_summary.txt`'s `"selected-state agreement"` phrasing); ~100 words above target band (well under 5,000 cap).
  - **Gemini (`gemini-4-carbon-high`):** **4,581** total (Abstract **229**, captions **574**), **47** citations (45 baseline + 2 valid `refs.yaml` Contreras papers), **2.4%** overlap. Strongest archaeological "three safeguards" framing, complete 10-row empirical Table 1 (verified exact against CSVs), preserved Fig. 1–6 numbering, and exact linear-vs-exponential breakdown of 75% ten-fold uniform rates (`78.8–81.9%` linear, `100%` exponential); one verified factual error in §2.1 attributing the combined `1,872,000` rows to Stage 6 alone (`1,152,000`), and densest/most code-styled prose (inline backticks and nested parentheticals).

## Active stage: A3 — Fresh Gemini 4 Neon primary writer + independent `sci-edit` pass; open in `scrivmark` for Barry's review

Completed 24 November – 8 December 2026:
- **Initial draft & `audit-ai-writing` pass** (24 November, fresh Gemini 4 Neon primary writer; verified on disk at `~/writer/rc-dates/output/FINAL-{main,figures,coverage}.md`):
  - Standard JAS IMRaD + Archive-First (`2 + 2 + 2` strictly sequential figures `1 → 2 → 3 → 4 → 5 → 6`: `fig_2.png`, `retention_mechanism.pdf`, `fig_3.pdf`, `fig_effect_size.pdf`, `fig_5.pdf`, `fig_4.pdf`), compact 5-row full-site Table 1, title kept as *Which dates a site contributes can create or reverse regional radiocarbon trends*.
- **Independent editorial `sci-edit` (`line-edit`) pass** (8 December, continuing adviser Gemini 4 Neon, separate from the drafting session):
  - **Claim-strength & precision catches (Gotcha #1):** fixed over-exclusive `"never reveals"` (§1 → `"A listed age alone does not reveal..."`, matching `estimands.md`), `"Thinning only cost weak-trend power"` (§3.4 → `"Its primary cost was weak-trend power"`), `"outside our monotonic candidates"` (§3.5 → `"outside our candidate set"`), `"every detected linear trajectory"` (§4.1 → `"every linear trajectory detected as changing"`), unconditional present-tense finite-lifespan claim (§4.3 → conditional `"retaining extremes would shift..."`), Abstract `"drove decline/growth"` → `"imposed decline/growth"` + `"Ten-fold headline results"`, and restored `"alone"` / `"cannot, by itself,"` representativeness qualifiers in Abstract and §4.1.
  - **Terminology & clarity:** eliminated `assay`/`assayed` synonym drift across the manuscript (`0` residual `assay*`), replaced internal jargon (`smoke rerun` → `verification rerun`, `near-boundary linear flags` → `near-boundary linear fits`), fixed the §2.3 dangling participial modifier (`restricting and renormalising`), split overloaded 40–50 word sentences across §§2.2–2.4 and §§3.4–3.6, trimmed remaining paired em dashes (`5 → 0`), and removed duplicate `"Pre-calibration"` in Fig. 2 caption.
  - **Verified post-edit metrics:** `diff_invariants.py` reported **zero invariant differences** on both `FINAL-main.md` (`+8` raw words) and `FINAL-figures.md` (`−1` word); Abstract **228 words** (target $\le 230$, ceiling `250`); combined **4,647** offline Pandoc words (**~4,590** built DOCX equivalent; target `4,300–4,600`, cap `< 5,000`); **45/45** valid citations (`100%` co-author works preserved); `0` `{.Cxx}` spans; `0` code backticks; `0` anonymity leaks; sequential figure order `[1, 2, 3, 4, 5, 6]`.
- **`scrivmark` review round wired and verified** (8 December):
  - Staged `FINAL-main.md` → `manuscript/text/main.md` and `FINAL-figures.md` → `manuscript/text/figures.md` on branch `draft/fresh-rc-dates` (`63fc603`; `main` untouched at `3ba730a`) inside `~/writer/rc-dates`.
  - Configured `scrivmark.toml` (`files = ["manuscript/text/main.md", "manuscript/text/figures.md"]`, `bibliography = ["references/refs.yaml"]`, `csl = "manuscript/csl/journal-of-archaeological-science.csl"`) and started round `review/2026-12-08-bb` (`scrivmark doctor` all green; rendered verification confirmed 45 bibliography entries and all 6 figures including PDF→PNG rasterisation with zero warnings).
- **Next actions:**
  1. **Barry:** review and line-edit/comment on `review/2026-12-08-bb` in `scrivmark` and return the round.
  2. **Adviser / writer:** address Barry's `scrivmark` edits and threads, merge the closed round onto `draft/fresh-rc-dates`, and sync `output/FINAL-{main,figures,coverage}.md`.
  3. **Stage A4:** freeze signed-off manuscript and stage final scientific-fidelity audit across Astra, Fable, and Carbon (numbers, estimands, coverage, caption-to-graphic fidelity).
  4. **Integration:** integrate into `~/papers/rc-dates` (update `claims.csv`/`estimands.md`, restore `{.Cxx}` spans, build/verify with **`makedoc`**), then assign scientists to sync `for-agents.md` and `supplement.md` cross-references (and check `brief.md` alignment).

## Decision log

- **2026-11-23:** Locked baseline to `rc-dates@890a570`; scoped reconstruction to `main.md` + abstract + `figures.md` captions for JAS (~5,000 words / 250 abstract), deferring `brief.md`, `for-agents.md` and `supplement.md` until `main.md` is done. Built curated single-commit baseline (`0bf856f`) and isolated remote-free clones. Completed and compared all three A1 assessments.
- **2026-11-23:** Commissioned A2 (three independent full rewrites, each executing its own A1 arc under one shared accuracy/length contract, all 6 figures retained, style-policing lifted). Settled downstream final-prose model: a fresh Gemini 4 Neon primary writer + Barry will compose the final narrative in one voice using the three drafts as grist, with Astra, Fable and Carbon acting as fidelity critics.
- **2026-11-24:** All three A2 manuscripts audited independently against primary CSVs, `refs.yaml`, and baseline `main.md` (all verified genuinely fresh, clean, and ready for fresh primary-writer synthesis).
- **2026-11-24:** Skipped pre-writer scientist cross-critique; commissioned fresh Gemini 4 Neon primary writer in isolated `~/writer/rc-dates` on the IMRaD + Archive-First spine (leaving title, Table 1 design, and non-core citation curation to Neon + Barry), reserving Astra, Fable, and Carbon for the A4 final scientific-fidelity audit.
- **2026-11-24:** Neon primary writer completed `FINAL-main.md`, `FINAL-figures.md`, and `FINAL-coverage.md` plus a targeted `audit-ai-writing` pass (all independently verified on disk). Encoded `audit-ai-writing`, `scrivmark`, `makedoc`, and `living-paper` division of labour (fresh writer for human prose, scientists for `for-agents.md`/ledger/SI sync) into Workflow A (`c4ae438`). Ready for Barry's `scrivmark` round.
- **2026-12-08:** Applied independent `sci-edit` (`line-edit`) pass as separate adviser editor (`diff_invariants.py` clean; 4,647 offline Pandoc / ~4,590 DOCX; 228-word Abstract; 45/45 valid citations). Committed edited draft onto `draft/fresh-rc-dates` (`63fc603`) in `~/writer/rc-dates` and opened `scrivmark` review round `review/2026-12-08-bb` for Barry.
