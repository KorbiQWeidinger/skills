# Contributing

All changes go through a pull request; `main` is protected (no direct pushes,
no force pushes).

To add or change a skill:

1. Edit `catalog.json`. Link to the skill in its own repo, pinned to a commit:
   never copy skill files into this repo.
2. Run `python3 scripts/readme.py` to regenerate `README.md`.
3. Open a pull request. CI runs `python3 scripts/readme.py --check`, which fails
   if the catalog is invalid or the README is out of date.
