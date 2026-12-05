<!-- project-meta
track: Track B (Project rebase)
repo: BWBrook/palaeo-agent
status: Active — Pre-B1 rationalisation complete (e0fbbbe, 733/733 PASS); Round B1 staged across trio
updated: 2026-12-05
-->

# Current state — `palaeo-agent` (Track B)

Updated: 5 December 2026, Australia/Hobart. **Pre-B1 repository rationalisation is complete (`BWBrook/palaeo-agent@e0fbbbe`, `733/733` tests passing; legacy tip preserved at tag `archive-sprint15-pre-rebase`), curated single-commit isolated clones are built (`0dae926`), and Round B1 prompts are staged across Codex, Claude, and Gemini.**

- **Track:** B — Project rebase & completion (Cycle 1)
- **Lead scientist:** Barry W. Brook
- **Adviser:** Gemini 4 Neon (separate from the three independent scientist sessions)
- **Source repository:** `BWBrook/palaeo-agent` (public GitHub, MIT code / CC BY-SA 4.0 docs)
- **Pre-rationalisation legacy archive tag:** `archive-sprint15-pre-rebase` @ `e4092e02f329d3c4e33a04285d7ad77af0aaa788` (`4,260` tracked files, `45.15 MB`)
- **Common source baseline:** `e0fbbbeb449b4e01ca06924c2d2fa987ebac9338` (`e0fbbbe`, `563` tracked files, `733/733` tests passing in `79.27 s`)
- **Curated single-commit baseline:** `0dae926ddf0433bb4ab61a19b51f27e57a52e8c5` (`0dae926`, `551` manifest files; `docs/correspondence/`, `git log`, `origin`, and original `AGENTS.md`/`CLAUDE.md` stripped; remote-free clones at `~/{codex,claude,gemini}/palaeo-agent`)
- **Shared read-only resources (`resources/`, `9.3 MB`, hardlinked `chmod a-w`):** PAST 5.4 Reference Manual (`past5manual.pdf`, 321 pp.), all 17 legacy 2001 PAST datasets (`legacy-data/`), and 14 archived 2001 PAST vignettes (`vignettes/`).
- **Brief:** [brief.md](brief.md)

## Scientists — Round B1 Status (Desktop-app launch)

| Family | Model | Workspace (`mini`) | Assignment | Status |
|---|---|---|---|---|
| **OpenAI (Codex)** | `gpt-6.2-astra` | `~/codex/palaeo-agent` | `output/ASSIGNMENT-B1.md` | Staged — ready to launch |
| **Anthropic (Claude)** | `fable` / Fable 5.2 | `~/claude/palaeo-agent` | `output/ASSIGNMENT-B1.md` | Staged — ready to launch |
| **Google (Gemini)** | `gemini-4-carbon-high` | `~/gemini/palaeo-agent` | `output/ASSIGNMENT-B1.md` | Staged — ready to launch |

## Completed: Pre-B1 rationalisation & isolation setup (5 Dec 2026)

1. **Preserved full legacy record:** Tagged `e4092e0` as `archive-sprint15-pre-rebase` and pushed to `origin` before deleting anything from `HEAD`.
2. **Rationalised `BWBrook/palaeo-agent` `main` (`e0fbbbe`):**
   - Retired `evaluation/` (`3,527` files, `28.2 MB`), its `13` eval/pilot test files, `references/independent/` (`52` files), `~68` obsolete sprint plans/reviews/recalibration logs/proposals (including unimplemented Sprint 15 / Application 6 docs), `analyses/lake-selina-analogues/`, `analyses/cross-check/`, and old review memos.
   - Cleared `~167 MB` of local gitignored run dumps (`runs/`, `analyses/*/runs*/`, `analyses/*/extraction/`) on `mini`.
   - Retained `src/palaeo_agent/` untouched (`18` files, `6,288` LOC), all `26` core/reference/blind-fixture test suites + `3` helpers (`733/733` passed in `79.27 s`, zero `--ignore` flags), `benchmarks/past/`, `references/{r,past,blind}/`, `16` active design/method contract docs, `7` completed worked analyses, and upstream `docs/correspondence/`.
   - Updated `README.md`, `analyses/README.md` (all local links verified), and `.gitignore`; verified `0` gitleaks findings and pushed `main` + tag.
3. **Built isolated Track B clones (`0dae926`) & staged B1:**
   - Exported `551` manifest files (excluding `docs/correspondence/` and legacy `AGENTS.md`/`CLAUDE.md`/`.gitignore`) into single-commit baseline `0dae926` with Track B isolation instructions and neutral `INPUT.md`.
   - Hardlinked read-only PAST 5.4 reference pool (`~/shared/palaeo-agent`) into `resources/` across all three remote-free clones (`commits=1`, `remotes=0`, `dirty=0`, `correspondence=absent`, `links=4`).
   - Staged identical Round B1 prompts at `output/ASSIGNMENT-B1.md` across all three clones.

## Next action

1. Launch Round B1 across the three desktop apps (`ChatGPT/Codex` → `~/codex/palaeo-agent`, `Claude.app` → `~/claude/palaeo-agent`, `Antigravity` → `~/gemini/palaeo-agent`), each producing `output/B1-conception.md`.
2. Read, verify isolation, and synthesise all three independent B1 conceptions with Barry; draft the Cycle 1 Charter + 1-minute plain-English gut-check before staging B2.
