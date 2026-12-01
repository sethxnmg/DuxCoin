# Configuration

Each configuration file and its effect. Full field-level detail is in the [full reference](../reference.md#configuration).

## `pyproject.toml`
- `[build-system]` — `requires = ["setuptools>=68"]`, `build-backend = "setuptools.build_meta"`. Defines how the project is built.
- `[project]` — `name = "deltacoin-prototype"`, `version = "0.1.0"`, description, `requires-python = ">=3.10"`, `dependencies = []` (no third-party packages needed).
- `[project.scripts]` — `deltacoin = "deltacoin.cli:main"`. Installs the `deltacoin` command.
- `[tool.setuptools]` + `[tool.setuptools.package-dir]` — `packages = ["deltacoin"]` with `deltacoin = "."`. Maps the package to the repo root so the flat layout (`core.py`, `cli.py`, ... at root) is importable as `deltacoin.*`.

## `.gitignore`
Ignores generated/local artifacts: `__pycache__/`, `*.py[cod]`, `*.sqlite3` (the local DB), `.venv/`, `venv/`, `build/`, `dist/`, `*.egg-info/`, `.coverage`.

## `w3rk-demo-v1.json`
The scoring rubric (kept in sync with `WEIGHTS` in `core.py`).
- `rubric_version` = `w3rk-demo-1`; `purpose` = demonstration-only disclaimer.
- `criteria` — six criteria with `weight` and `description`.
- `rating_scale` = 0–100 inclusive; `formula` = weighted arithmetic mean of the six ratings.
- `demo_reward` — `score_threshold` 70, `credits_per_score_point` 0.1, `maximum_credits_per_review` 20, plus a notice that credits are local accounting entries (not tokens or money).

## `SKILL.md`
Deep-research skill notes with YAML frontmatter (`name: deep-research`, `description`). A repository artifact only; it does not affect the Deltacoin runtime or build.