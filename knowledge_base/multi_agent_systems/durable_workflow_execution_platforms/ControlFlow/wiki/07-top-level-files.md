[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** Root-level configuration files define ignored paths, pinned interpreter version, packaging includes, and lint/type-check hooks for the ControlFlow repo.
## Key points
- `.gitignore` excludes Python build/packaging outputs (`__pycache__/`, `*.py[cod]`, `build/`, `dist/`, `*.egg-info/`) (`.gitignore:1-28`).
- `.gitignore` excludes environments, caches, and tooling dirs including `.venv`, `venv/`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/**/*`, and `.vscode/` (`.gitignore:124-169`).
- `.gitignore` has a ControlFlow-specific block ignoring generated `src/controlflow/_version.py` plus `all_code.md`, `all_docs.md`, and `llm_guides.md` (`.gitignore:172-176`).
- `.gitignore` keeps `/sandbox/*` ignored except `!/sandbox/pyproject.toml` (`.gitignore:45-46`).
- `.pre-commit-config.yaml` pins `astral-sh/ruff-pre-commit` at `rev: v0.6.2` with hooks `ruff` (`args: [--fix]`) and `ruff-format` (`.pre-commit-config.yaml:2-10`).
- `.pre-commit-config.yaml` pins `pre-commit/mirrors-mypy` at `rev: v1.11.2`, scoped by `files: ^(src/controlflow/utilities/types.py)$` with six `additional_dependencies` (`pydantic`, `prefect`, four `langchain_*` packages) (`.pre-commit-config.yaml:12-23`).
- `.python-version` pins the interpreter to `3.12.2` (`.python-version:1`); `MANIFEST.in` adds `recursive-include controlflow/orchestration/prompt_templates *` to the sdist (`MANIFEST.in:1`); `mypy.ini` sets `follow_imports=skip` and `files=src/controlflow/utilities/types.py` (`mypy.ini:1-3`).
---
## .gitignore
Standard Python `.gitignore` plus ControlFlow additions (`.gitignore:1-176`).

Verbatim excerpts:
```gitignore
__pycache__/
*.py[cod]
*$py.class
```
```gitignore
/sandbox/*
!/sandbox/pyproject.toml
```
```gitignore
# ruff
.ruff_cache/**/*
```
```gitignore
# ControlFlow
src/controlflow/_version.py
all_code.md 
all_docs.md
llm_guides.md
```

| Category | Ignored pattern | File:line |
|---|---|---|
| Byte-compiled | `__pycache__/`, `*.py[cod]`, `*$py.class` | `.gitignore:1-4` |
| Packaging | `build/`, `dist/`, `*.egg-info/`, `*.egg` | `.gitignore:9-28` |
| Sandbox | `/sandbox/*` except `!/sandbox/pyproject.toml` | `.gitignore:45-46` |
| Test/coverage | `htmlcov/`, `.coverage`, `.pytest_cache/` | `.gitignore:48-62` |
| Environments | `.env`, `.venv`, `env/`, `venv/` | `.gitignore:124-131` |
| Caches/IDEs | `.mypy_cache/`, `.ruff_cache/**/*`, `.vscode/`, `.DS_Store` | `.gitignore:143-169` |
| ControlFlow generated | `src/controlflow/_version.py`, `all_code.md`, `all_docs.md`, `llm_guides.md` | `.gitignore:172-176` |

## .pre-commit-config.yaml
Two pre-commit repos: Ruff and mypy (`.pre-commit-config.yaml:1-23`).

Verbatim excerpt:
```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    # Ruff version.
    rev: v0.6.2
    hooks:
      # Run the linter.
      - id: ruff
        args: [--fix]
      # Run the formatter.
      - id: ruff-format

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.11.2
    hooks:
      - id: mypy
        additional_dependencies:
          - pydantic>=2,<3.0.0
          - prefect>=3.0
          - langchain_core
          - langchain_anthropic
          - langchain_openai
          - langchain_google_genai
        files: ^(src/controlflow/utilities/types.py)$
```

| Parameter | Value | File:line |
|---|---|---|
| `repo` (ruff) | `https://github.com/astral-sh/ruff-pre-commit` | `.pre-commit-config.yaml:2` |
| `rev` (ruff) | `v0.6.2` | `.pre-commit-config.yaml:4` |
| `id` + `args` | `ruff`, `args: [--fix]` | `.pre-commit-config.yaml:7-8` |
| `id` | `ruff-format` | `.pre-commit-config.yaml:10` |
| `repo` (mypy) | `https://github.com/pre-commit/mirrors-mypy` | `.pre-commit-config.yaml:12` |
| `rev` (mypy) | `v1.11.2` | `.pre-commit-config.yaml:13` |
| `additional_dependencies` | `pydantic>=2,<3.0.0`, `prefect>=3.0`, `langchain_core`, `langchain_anthropic`, `langchain_openai`, `langchain_google_genai` | `.pre-commit-config.yaml:16-22` |
| `files` | `^(src/controlflow/utilities/types.py)$` | `.pre-commit-config.yaml:23` |

## .python-version
Pins the interpreter version (`.python-version:1`):

```
3.12.2
```

| Parameter | Value | File:line |
|---|---|---|
| interpreter version | `3.12.2` | `.python-version:1` |

## MANIFEST.in
Single packaging directive (`MANIFEST.in:1`):

```
recursive-include controlflow/orchestration/prompt_templates *
```

| Parameter | Value | File:line |
|---|---|---|
| `recursive-include` | `controlflow/orchestration/prompt_templates *` | `MANIFEST.in:1` |

## mypy.ini
Minimal mypy config scoped to one file (`.pre-commit-config.yaml:23` mirrors the same path; config here at `mypy.ini:1-3`):

```ini
[mypy]
follow_imports=skip
files=src/controlflow/utilities/types.py
```

| Parameter | Value | File:line |
|---|---|---|
| `follow_imports` | `skip` | `mypy.ini:2` |
| `files` | `src/controlflow/utilities/types.py` | `mypy.ini:3` |

**Covers:** `.gitignore`, `.pre-commit-config.yaml`, `.python-version`, `MANIFEST.in`, `mypy.ini`
