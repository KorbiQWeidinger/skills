#!/usr/bin/env python3
"""Check catalog.json and write README.md from it.

    python3 scripts/readme.py          # rewrite README.md
    python3 scripts/readme.py --check  # fail if the catalog is invalid or README.md is stale
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEYS = {"name", "source", "ref", "install", "tags", "agents", "why", "tokens"}

HEADER = """# Skills

Agent skills I use and recommend. **References only**: each entry points at the
skill in its own repo, pinned to a commit. Nothing here is a copy.

`catalog.json` is the source of truth; this table is generated from it
(`python3 scripts/readme.py`). Changes go through pull requests, see
[CONTRIBUTING.md](CONTRIBUTING.md).

## catalog.json

A list of objects:

| Field | Meaning |
|---|---|
| `name` | Skill name, as in its `SKILL.md` |
| `source` | `{ "repo": GitHub URL, "path": folder holding SKILL.md ("." for the root) }` |
| `ref` | Pinned commit (40-char SHA) the entry was checked at |
| `install` | Exact install command |
| `tags` | Categories for filtering, e.g. UI, Design, Animation, Code Quality, Architecture, Testing, Tooling, Writing, Workflow |
| `agents` | Agents it works with: `claude`, `codex` |
| `why` | One line: why it's worth having |
| `tokens` | Approximate size of `SKILL.md` at `ref` (bytes / 4) |

## Skills
"""


def validate(catalog):
    errors = []
    names = set()
    for n, item in enumerate(catalog):
        where = f"entry {n} ({item.get('name', '?')})"
        if set(item) != KEYS:
            errors.append(f"{where}: keys must be exactly {sorted(KEYS)}")
            continue
        if item["name"] in names:
            errors.append(f"{where}: duplicate name")
        names.add(item["name"])
        src = item["source"]
        if not (isinstance(src, dict) and set(src) == {"repo", "path"}
                and re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", src["repo"])):
            errors.append(f"{where}: source must be {{repo: https://github.com/owner/repo, path}}")
        if not re.fullmatch(r"[0-9a-f]{40}", item["ref"]):
            errors.append(f"{where}: ref must be a full commit SHA")
        if not (isinstance(item["tags"], list) and item["tags"]):
            errors.append(f"{where}: tags must be a non-empty list")
        if not set(item["agents"]) <= {"claude", "codex"} or not item["agents"]:
            errors.append(f"{where}: agents must be claude and/or codex")
        if not isinstance(item["tokens"], int) or item["tokens"] <= 0:
            errors.append(f"{where}: tokens must be a positive integer")
        if "\n" in item["why"] or not item["why"].strip():
            errors.append(f"{where}: why must be one line")
    return errors


def cell(text):
    return text.replace("|", "\\|")


def render(catalog):
    rows = ["| Skill | Tags | Why | Tokens |", "|---|---|---|---:|"]
    for item in sorted(catalog, key=lambda i: i["name"]):
        src = item["source"]
        url = f"{src['repo']}/tree/{item['ref']}" + ("" if src["path"] == "." else f"/{src['path']}")
        rows.append(f"| [{item['name']}]({url}) | {', '.join(item['tags'])} | {cell(item['why'])} | {item['tokens']} |")
    return HEADER + "\n" + "\n".join(rows) + "\n"


def main():
    catalog = json.loads((ROOT / "catalog.json").read_text())
    errors = validate(catalog)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    readme = render(catalog)
    path = ROOT / "README.md"
    if "--check" in sys.argv:
        if not path.exists() or path.read_text() != readme:
            print("README.md is out of date: run python3 scripts/readme.py", file=sys.stderr)
            sys.exit(1)
        print(f"ok: {len(catalog)} skills")
    else:
        path.write_text(readme)


if __name__ == "__main__":
    main()
