# research-projects

> **Status:** developed in the open as a working record. This is work in progress: contents may change, and nothing here is peer-reviewed unless stated.

Public adviser control hub for Barry W. Brook's active and archived multi-model projects run under the [`BWBrook/research-advisor`](https://github.com/BWBrook/research-advisor) framework. Each `<slug>/` folder tracks portable adviser records (`STATE.md`, `brief.md`, `charter.md`) while gitignoring machine-specific `local.json` and staging `work/` directories.

Keeping project logs here rather than inside `research-advisor` leaves the framework repository clean for external users while letting adviser sessions across machines sync project state cleanly without Git submodules or framework duplication.

## Mounting inside `research-advisor`

Because `/projects/` is gitignored in `BWBrook/research-advisor`, this repository mounts directly at `projects/` inside your local `research-advisor` checkout so every adviser session keeps a single workspace root and all `projects/<slug>/...` paths stay unchanged.

### Fresh machine (no local `projects/` directory yet)

Run from the root of `research-advisor`:

```bash
git clone git@github.com:BWBrook/research-projects.git projects
```

### Existing checkout with local `projects/*/local.json` or `projects/*/work/` (e.g. after `git pull` removes old tracked files)

Run from the root of `research-advisor` after pulling the latest `main`:

```bash
git -C projects init -b main
git -C projects remote add origin git@github.com:BWBrook/research-projects.git
git -C projects fetch origin
git -C projects checkout -B main --track origin/main
```

This attaches `origin/main` directly around existing untracked `*/local.json` and `*/work/` directories without touching or moving local staging data.

### Day-to-day adviser commits

- Commit framework changes (`AGENTS.md`, `docs/`, `workflows/`, `prompts/`, `scripts/`, `examples/`) from `research-advisor` root with `git`.
- Commit project-state updates (`projects/<slug>/{STATE,brief,charter}.md`) inside this nested repo with `git -C projects`.

## Projects

| Project | Track | Upstream repo | Status |
|---|---|---|---|
| [`lantern/`](lantern/STATE.md) | Track D (D-Rebase) | `BWBrook/lantern` | Active — D2 verified across trio; ready for Founder playtest & D3 audit |
| [`openpva-2.1/`](openpva-2.1/STATE.md) | Track B (v2.1.0 cycle) | `BWBrook/OpenPVA` | Active — B4 hardening verified; B5 read-only diff audit staged |
| [`rc-dates/`](rc-dates/STATE.md) | Track A (Manuscript rescue) | `BWBrook/rc-dates` | Active — A3 primary-writer draft verified; ready for `scrivmark` & A4 audit |
| [`openpva/`](openpva/STATE.md) | Track B (v2.0.0 pilot) | `BWBrook/OpenPVA` | Closed — `v2.0.0` released (Zenodo DOI `10.5281/zenodo.24521839`) |

## How this work is done

Maintained by Barry W. Brook with continuing-adviser sessions (Google Gemini 4 Neon in Antigravity) supervising independent frontier-model sessions across OpenAI Codex, Anthropic Claude, and Google Gemini. See each project's `STATE.md` for exact models, commits, and verification records.

## Citation

See [`CITATION.cff`](CITATION.cff).

## Licence

Code is released under the [MIT Licence](LICENSE). Text, figures and data created for this project are released under [CC BY-SA 4.0](LICENSE-CONTENT). Third-party material keeps its own terms where stated.
