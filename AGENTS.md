# AGENTS.md

Instructions for AI coding agents working in this repository. People start with
[`README.md`](README.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md).

## The repository

- A teaching lab of deliberately vulnerable demos, `demos/<topic>-demo/`, each shipping the
  attack twice: a vulnerable variant and a fixed one. Keep it that way — the vulnerable
  code is the point, not a bug to fix.
- Everything binds to `127.0.0.1`. Never publish a port on `0.0.0.0`, never add real
  credentials or customer data, never add anything useful only for attacking third parties.
- Everything written into the repository is in English.
- A new demo starts with `python scripts/new_demo.py <topic> --title "<Attack name>"`,
  plus `--script` for a network or protocol attack (`verify: script`);
  what is left for the author is marked `TODO(attack)`, and `check_repo.py` fails until
  every marker is gone. `python scripts/remove_demo.py <topic>` undoes the generator.

## Before you finish

- `python scripts/lab.py check --title "<title>"`: the repository rules
  (`scripts/check_repo.py`), ruff in `scripts/`, `docs/` and every demo the branch
  changes, and the pull request title. The title follows Conventional Commits, with the
  types and scopes in `CONTRIBUTING.md`.
- The demo's verification passes. How a demo is verified is set in its `compose.yaml` with
  `x-mithridates.verify`: `bruno` (the default) is a Bruno collection of HTTP requests, run
  against `docker compose up` by `.github/workflows/bruno.yml` in CI; `script` is a `verify.sh`
  at the demo root, for a network or protocol attack an HTTP collection cannot express, run
  locally before a pull request (not in CI, where ARP spoofing on a shared runner is
  unreliable). Either way it proves the attack works on the vulnerable stack and fails on the
  fixed one. Where a result is not deterministic, assert on the control, never on a model's
  wording.

## Figures

- Every demo's README shows the four C4 levels in `## How it works`. That is the only rule
  for figures; how they are drawn is up to the demo.
- `sqli-demo` and `promptinj-demo` draw theirs with `docs/diagrams.py` in the house style.
  Never edit their SVGs by hand: change `diagrams.py` and run it, or the next run quietly
  undoes the edit.
- The house style — its design, tools and checks — is the skill in
  [`.claude/skills/house-style-figures/`](.claude/skills/house-style-figures/SKILL.md). Read its `SKILL.md` before changing
  those figures or drawing new ones in the same look.
- The terminal screenshots in `docs/assets/terminal/` are drawn from what the scripts really
  print. After changing the output of a script in `scripts/`, draw them again:
  `uv run --no-project --with pyyaml python docs/assets/terminal.py`.
