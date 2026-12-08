# research-projects

> **Status:** developed in the open as a working record. This is work in progress: contents may change, and nothing here is peer-reviewed unless stated.

Public adviser control hub for Barry W. Brook's active and archived multi-model projects run under the [`BWBrook/research-advisor`](https://github.com/BWBrook/research-advisor) framework. Each project has one top-level `<slug>/` folder (with multi-cycle projects nesting versioned cycles underneath, e.g. `openpva/v2.0/`, `openpva/v2.1/`, `openpva/v2.2/`). Portable adviser records (`STATE.md`, `brief.md`, `charter.md`) are tracked here while machine-specific `local.json` and staging `work/` directories are gitignored at every nesting depth.

Keeping project logs here rather than inside `research-advisor` leaves the framework repository clean for external users while letting adviser sessions across machines sync project state cleanly without Git submodules or framework duplication.

## Projects

<!-- PROJECTS-TABLE:START -->
| Project | Track | Upstream repo | Updated | Status |
|---|---|---|---|---|
| [`lantern/`](lantern/STATE.md) | Track D (D-Rebase pilot) | [`BWBrook/lantern`](https://github.com/BWBrook/lantern) | 2026-11-27 | Stage D2 complete and independently verified across all three frozen builds; ready for Founder hands-on playtest… |
| [`openpva/`](openpva/STATE.md) | Track B (v2.0–v2.4 cycles) | [`BWBrook/OpenPVA`](https://github.com/BWBrook/OpenPVA) | 2026-12-04 | Released — v2.4.0 on GitHub, Pages & Zenodo (24822173); v2.5 Maugean skate next; CRAN 2.1.1 in review |
| [`palaeo-agent/`](palaeo-agent/STATE.md) | Track B (Project rebase) | [`BWBrook/palaeokit`](https://github.com/BWBrook/palaeokit) | 2026-12-07 | Cycle 2 (v1.1.0 Core Analytical Parity) Stage B4.1 remediation (Codex bb7d0f7) independently verified clean R-free… |
| [`rc-dates/`](rc-dates/STATE.md) | Track A (Manuscript rescue) | [`BWBrook/rc-dates`](https://github.com/BWBrook/rc-dates) | 2026-12-08 | Active — A3 — Fresh Gemini 4 Neon primary writer + independent `sci-edit` pass; open in `scrivmark` for Barry's review |
<!-- PROJECTS-TABLE:END -->

The table above is maintained deterministically by [`scripts/update-readme.py`](scripts/update-readme.py) and refreshed automatically by GitHub Actions whenever any `STATE.md` changes on `main`. Each top-level `<slug>/STATE.md` may include an optional `<!-- project-meta ... -->` comment (`track`, `repo`, `status`, `updated`) to control its table row explicitly; otherwise the script reads the standard `STATE.md` header.

## Mounting inside `research-advisor`

Because `/projects/` is gitignored in `BWBrook/research-advisor`, this repository mounts directly at `projects/` inside your local `research-advisor` checkout so every adviser session keeps a single workspace root and all `projects/<slug>/...` paths stay unchanged.

### Fresh machine (no local `projects/` directory yet)

Run from the root of `research-advisor`:

```bash
git clone git@github.com:BWBrook/research-projects.git projects
```

### Existing checkout with local `projects/*/local.json` or `projects/*/work/`

Run from the root of `research-advisor` after pulling the latest `main`:

```bash
git -C projects init -b main
git -C projects remote add origin git@github.com:BWBrook/research-projects.git
git -C projects fetch origin
git -C projects checkout -B main --track origin/main
```

This attaches `origin/main` directly around existing untracked `local.json` and `work/` directories without touching or moving local staging data.

### Day-to-day adviser commits

- Commit framework changes (`AGENTS.md`, `docs/`, `workflows/`, `prompts/`, `scripts/`, `examples/`) from `research-advisor` root with `git`.
- Commit project-state updates (`projects/<slug>/{STATE,brief,charter}.md` or `projects/<slug>/<cycle>/...`) inside this nested repo with `git -C projects`. Run `python3 projects/scripts/update-readme.py` before committing, or let the `Refresh README project table` workflow update `README.md` automatically on push.

## How this work is done

Maintained by Barry W. Brook with continuing-adviser sessions (Google Gemini 4 Neon in Antigravity) supervising independent frontier-model sessions across OpenAI Codex, Anthropic Claude, and Google Gemini. See each project's `STATE.md` for exact models, commits, and verification records.

## Citation

See [`CITATION.cff`](CITATION.cff).

## Licence

Code is released under the [MIT Licence](LICENSE). Text, figures and data created for this project are released under [CC BY-SA 4.0](LICENSE-CONTENT). Third-party material keeps its own terms where stated.
