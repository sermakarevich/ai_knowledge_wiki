> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** The repository root carries a single top-level file in this chunk — a Python-oriented `.gitignore` that keeps build outputs, virtual environments, secrets, and tool caches out of version control.
## Key points
- The chunk grounds this component in exactly one source file, `.gitignore` with 164 lines (`.gitignore:1-164`).
- It excludes Python bytecode and distribution artifacts such as `__pycache__/`, `*.py[cod]`, `*$py.class`, `build/`, `dist/`, and `*.egg-info/` (`.gitignore:4-6,15-26`).
- It excludes C-extension, installer, and packaging byproducts such as `*.so`, `*.manifest`, `*.spec`, `pip-log.txt`, and `MANIFEST` (`.gitignore:9,32-39`).
- It excludes test, coverage, and translation artifacts such as `htmlcov/`, `.coverage`, `.pytest_cache/`, `*.cover`, `*.mo`, and `*.pot` (`.gitignore:42-58`).
- It excludes local runtime data and secrets such as `*.log`, `db.sqlite3`, `instance/`, `.scrapy`, `.env`, and `.venv` (`.gitignore:61-64,67-74,127-134`).
- It excludes editor, type-checker, and docs caches such as `/site`, `.mypy_cache/`, `.pyre/`, `.pytype/`, and `cython_debug/` (`.gitignore:143-157`).
---
## .gitignore — Python artifacts and packaging
Excludes interpreter outputs and packaging directories so only source is committed (`.gitignore:4-30`):
```gitignore
__pycache__/
*.py[cod]
*$py.class
*.so
build/
dist/
*.egg-info/
*.egg
MANIFEST
```
Full packaging block also covers `develop-eggs/`, `downloads/`, `eggs/`, `.eggs/`, `lib/`, `lib64/`, `parts/`, `sdist/`, `var/`, `wheels/`, and `share/python-wheels/` (`.gitignore:17-26`).
## .gitignore — environments and local secrets
Excludes local environments and secret-bearing files (`.gitignore:127-134`):
```gitignore
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/
```
Related local-only entries are `*.log`, `local_settings.py`, `db.sqlite3`, `db.sqlite3-journal`, `instance/`, `.webassets-cache`, and `.scrapy` (`.gitignore:61-72`).
## .gitignore — tests, tooling, and docs caches
Excludes test/coverage outputs, notebook/checker caches, and built docs (`.gitignore:42-58,81-86,143-157`):
```gitignore
htmlcov/
.coverage
.pytest_cache/
.hypothesis/
docs/_build/
/site
.mypy_cache/
.pyre/
.pytype/
cython_debug/
```
Dependency-lock guidance is commented out rather than enforced: `#Pipfile.lock`, `#poetry.lock`, and `#pdm.lock` remain tracked by default, while `.pdm.toml`, `.pdm-python`, `.pdm-build/`, and `__pypackages__/` are ignored (`.gitignore:93-117`).
| Group | Representative patterns |
|---|---|
| OS / IDE | `.DS_Store`, `.spyderproject`, `.ropeproject` (`.gitignore:1,136-140`) |
| Python / C | `__pycache__/`, `*.py[cod]`, `*.so`, `*.sage.py` (`.gitignore:4-9,124-125`) |
| Packaging | `build/`, `dist/`, `wheels/`, `*.egg-info/` (`.gitignore:15-26`) |
| Tests / coverage | `htmlcov/`, `.coverage`, `.pytest_cache/` (`.gitignore:42-54`) |
| Runtime / secrets | `.env`, `.venv`, `db.sqlite3`, `instance/` (`.gitignore:61-72,127-134`) |
| Tool caches / docs | `.mypy_cache/`, `.pyre/`, `.pytype/`, `/site`, `docs/_build/` (`.gitignore:74-86,143-157`) |

**Covers:** `.gitignore` (root)
