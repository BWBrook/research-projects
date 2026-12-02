#!/usr/bin/env python3
"""Refresh the projects table in README.md from each top-level <slug>/STATE.md.

Each top-level project directory containing STATE.md gets one row. If STATE.md
includes an optional HTML comment block:

    <!-- project-meta
    track: Track B (Project rebase)
    repo: BWBrook/OpenPVA
    status: Released — v2.2.0 on GitHub & Zenodo
    updated: 2026-12-02
    -->

those values are used directly; otherwise the script extracts Track, Source
repository, Updated date, and active status from the standard STATE.md header.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START_MARKER = "<!-- PROJECTS-TABLE:START -->"
END_MARKER = "<!-- PROJECTS-TABLE:END -->"

META_RE = re.compile(r"<!--\s*project-meta\s*\n(.*?)\n\s*-->", re.DOTALL)
DATE_RE = re.compile(r"\b(\d{1,2}\s+[A-Z][a-z]+\s+\d{4})\b")


def parse_date(raw: str) -> str:
    raw = raw.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        return raw
    m = DATE_RE.search(raw)
    if not m:
        return raw
    try:
        return datetime.strptime(m.group(1), "%d %B %Y").strftime("%Y-%m-%d")
    except ValueError:
        return m.group(1)


def clean_cell(text: str, max_len: int = 120) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace("|", "\\|")
    if len(text) > max_len:
        cut = text[: max_len - 1]
        if " " in cut:
            cut = cut.rsplit(" ", 1)[0]
        if cut.count("`") % 2 == 1:
            cut = cut.rsplit("`", 1)[0]
        if cut.count("(") > cut.count(")"):
            cut = cut.rsplit("(", 1)[0]
        text = cut.rstrip(" ,;:-") + "…"
    return text


def parse_state(slug: str, path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}

    if m := META_RE.search(text):
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()

    if "track" not in meta:
        if m := re.search(r"^- \*\*Track:\*\*\s*(.+)$", text, re.MULTILINE):
            val = m.group(1).strip()
            short = re.match(r"^([A-D])\s*[—-]\s*([^(]+?)(?:\s*\(([^)]+)\))?$", val)
            if short:
                code, label, paren = short.group(1), short.group(2).strip(), short.group(3)
                meta["track"] = f"Track {code} ({paren or label})"
            else:
                meta["track"] = val
        elif m := re.search(r"Workflow\s+([A-D])\b", text):
            labels = {
                "A": "Manuscript rescue",
                "B": "Project rebase",
                "C": "Tabula rasa",
                "D": "Game dev",
            }
            code = m.group(1)
            meta["track"] = f"Track {code} ({labels.get(code, 'pilot')})"
        else:
            meta["track"] = "—"

    if "repo" not in meta:
        if m := re.search(r"^- \*\*Source repository:\*\*\s*`([^`]+)`", text, re.MULTILINE):
            meta["repo"] = m.group(1).strip()
        elif m := re.search(r"^- \*\*Source commit:\*\*\s*`([^@`]+)@", text, re.MULTILINE):
            meta["repo"] = f"BWBrook/{m.group(1).strip()}"
        else:
            meta["repo"] = "—"

    if "updated" not in meta:
        dates = [parse_date(d) for d in DATE_RE.findall(text)]
        iso_dates = re.findall(r"\b(20\d{2}-\d{2}-\d{2})\b", text)
        all_dates = [d for d in dates + iso_dates if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d)]
        meta["updated"] = max(all_dates) if all_dates else "—"
    else:
        meta["updated"] = parse_date(meta["updated"])

    if "status" not in meta:
        if m := re.search(r"^##\s+Active stage:\s*(.+)$", text, re.MULTILINE):
            meta["status"] = f"Active — {m.group(1).strip()}"
        elif m := re.search(r"^Updated:[^\n]*?\*\*(.+?)\*\*", text, re.MULTILINE):
            meta["status"] = m.group(1).strip().rstrip(".")
        else:
            meta["status"] = "See STATE.md"

    return {
        "slug": slug,
        "track": clean_cell(meta["track"], 48),
        "repo": meta["repo"],
        "updated": meta["updated"],
        "status": clean_cell(meta["status"], 120),
    }


def render_table(rows: list[dict[str, str]]) -> str:
    lines = [
        "| Project | Track | Upstream repo | Updated | Status |",
        "|---|---|---|---|---|",
    ]
    for r in rows:
        repo_cell = (
            f"[`{r['repo']}`](https://github.com/{r['repo']})"
            if "/" in r["repo"]
            else f"`{r['repo']}`"
            if r["repo"] != "—"
            else "—"
        )
        lines.append(
            f"| [`{r['slug']}/`]({r['slug']}/STATE.md) | {r['track']} | {repo_cell} | {r['updated']} | {r['status']} |"
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Refresh README.md project table.")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if README.md is out of date.")
    args = parser.parse_args()

    rows = []
    for entry in sorted(ROOT.iterdir(), key=lambda p: p.name.lower()):
        if not entry.is_dir() or entry.name.startswith(".") or entry.name == "scripts":
            continue
        state_file = entry / "STATE.md"
        if state_file.is_file():
            rows.append(parse_state(entry.name, state_file))

    readme_text = README.read_text(encoding="utf-8")
    if START_MARKER not in readme_text or END_MARKER not in readme_text:
        print(f"Missing markers {START_MARKER} / {END_MARKER} in {README}", file=sys.stderr)
        return 1

    table = render_table(rows)
    replacement = f"{START_MARKER}\n{table}\n{END_MARKER}"
    updated_text = re.sub(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        replacement,
        readme_text,
        count=1,
        flags=re.DOTALL,
    )

    if updated_text == readme_text:
        print(f"README.md already up to date ({len(rows)} projects).")
        return 0

    if args.check:
        print("README.md project table is out of date. Run: python3 scripts/update-readme.py", file=sys.stderr)
        return 1

    README.write_text(updated_text, encoding="utf-8")
    print(f"Updated README.md ({len(rows)} projects).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
