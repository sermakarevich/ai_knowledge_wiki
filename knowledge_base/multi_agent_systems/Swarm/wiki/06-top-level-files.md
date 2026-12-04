> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The top-level files provide repository hygiene and contribution policy — Python git exclusions, an autopep8 pre-commit hook, and a security disclosure pointer — not framework code.
## Key points
- The component contains exactly 3 source files: `.gitignore` (125 lines), `.pre-commit-config.yaml` (9 lines), and `SECURITY.md` (6 lines) (06-top-level-files.md:5-6).
- `.gitignore` excludes editor and IDE state (`.vscode/`, `.idea/`) plus Vagrant and OS artifacts (`.vagrant/`, `.DS_Store`, `Thumbs.db`) (`.gitignore:9-20`).
- `.gitignore` applies the standard Python exclusion set for bytecode (`__pycache__/`, `*.py[cod]`, `*$py.class`), C extensions (`*.so`), and distribution/packaging outputs (`build/`, `dist/`, `*.egg-info/`, `*.egg`, `MANIFEST`) (`.gitignore:22-48`).
- `.gitignore` excludes test/coverage outputs (`htmlcov/`, `.tox/`, `.nox/`, `.coverage*`, `nosetests.xml`, `coverage.xml`, `.hypothesis/`, `.pytest_cache/`) and framework/docs artifacts (`*.log`, `db.sqlite3`, `instance/`, `.scrapy`, `docs/_build/`, `target/`) (`.gitignore:60-93`).
- `.gitignore` excludes environments and secrets (`.env`, `.venv`, `env/`, `venv/`, `ENV/`, `env.bak/`, `venv.bak/`) plus tool caches and project settings (`.ipynb_checkpoints`, `.python-version`, `celerybeat-schedule`, `.spyderproject`, `.ropeproject`, `/site`, `.mypy_cache/`, `.dmypy.json`) (`.gitignore:95-133`).
- `.pre-commit-config.yaml` declares a single hook repo `https://github.com/hhatto/autopep8` pinned at rev `0fa37c25a2a48abfbd18cdfac91985e21bdbf249` (commented `# v2.1.0`) with hook `id: autopep8` and args `--in-place --aggressive` (`.pre-commit-config.yaml:1-9`).
- `SECURITY.md` contains no reporting workflow and only points outward to OpenAI's Coordinated Vulnerability Disclosure Policy and a hosted PGP key at `https://cdn.openai.com/security.txt` (`SECURITY.md:1-6`).
---
## .gitignore
Python-focused root ignore file (125 lines) covering editors, OS files, bytecode, packaging, test coverage, environments, and tool caches (06-top-level-files.md:6).

Verbatim excerpts:

```
# Editors
.vscode/
.idea/

# Vagrant
.vagrant/

# Mac/OSX
.DS_Store

# Windows
Thumbs.db
```

```
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so
```

```
# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST
```

| Category | Ignored patterns |
|---|---|
| Test / coverage (`.gitignore:60-71`) | `htmlcov/`, `.tox/`, `.nox/`, `.coverage`, `.coverage.*`, `.cache`, `nosetests.xml`, `coverage.xml`, `*.cover`, `.hypothesis/`, `.pytest_cache/` |
| Django / Flask / Scrapy / Sphinx / PyBuilder (`.gitignore:77-93`) | `*.log`, `local_settings.py`, `db.sqlite3`, `instance/`, `.webassets-cache`, `.scrapy`, `docs/_build/`, `target/` |
| Notebook / IPython / pyenv / celery (`.gitignore:95-106`) | `.ipynb_checkpoints`, `profile_default/`, `ipython_config.py`, `.python-version`, `celerybeat-schedule` |
| Environments (`.gitignore:111-118`) | `.env`, `.venv`, `env/`, `venv/`, `ENV/`, `env.bak/`, `venv.bak/` |
| Spyder / Rope / mkdocs / mypy (`.gitignore:120-133`) | `.spyderproject`, `.spyproject`, `.ropeproject`, `/site`, `.mypy_cache/`, `.dmypy.json`, `dmypy.json` |

## .pre-commit-config.yaml
Single-repo pre-commit configuration (9 lines) enforcing autopep8 formatting (06-top-level-files.md:136).

Verbatim excerpt:

```yaml
repos:
  - repo: https://github.com/hhatto/autopep8
    rev: 0fa37c25a2a48abfbd18cdfac91985e21bdbf249  # v2.1.0
    hooks:
      - id: autopep8
        args:
          - --in-place
          - --aggressive
```

| Field | Value |
|---|---|
| `repo` (`.pre-commit-config.yaml:2`) | `https://github.com/hhatto/autopep8` |
| `rev` (`.pre-commit-config.yaml:3`) | `0fa37c25a2a48abfbd18cdfac91985e21bdbf249` (`# v2.1.0`) |
| `hooks[0].id` (`.pre-commit-config.yaml:5`) | `autopep8` |
| `hooks[0].args` (`.pre-commit-config.yaml:6-8`) | `--in-place`, `--aggressive` |

## SECURITY.md
Security pointer file (6 lines) with no in-repo reporting process (06-top-level-files.md:149).

Verbatim excerpt:

```md
# Security Policy

For a more in-depth look at our security policy, please check out our [Coordinated Vulnerability Disclosure Policy](https://openai.com/security/disclosure/#:~:text=Disclosure%20Policy,-Security%20is%20essential&text=OpenAI%27s%20coordinated%20vulnerability%20disclosure%20policy,expect%20from%20us%20in%20return.).

Our PGP key can located [at this address.](https://cdn.openai.com/security.txt)
```

| Item | Target |
|---|---|
| Disclosure policy (`SECURITY.md:4`) | `https://openai.com/security/disclosure/` (Coordinated Vulnerability Disclosure Policy) |
| PGP key (`SECURITY.md:6`) | `https://cdn.openai.com/security.txt` |

**Covers:** `.gitignore`, `.pre-commit-config.yaml`, `SECURITY.md`
