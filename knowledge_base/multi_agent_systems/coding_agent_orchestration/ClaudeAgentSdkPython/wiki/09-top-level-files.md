[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level files
**In one sentence:** The root-level files define the repo's contributor workflow, packaging hygiene, containerized test setup, and release process.
## Key points
- `.dockerignore` excludes Git metadata, Python build artifacts, virtual environments, IDE files, and test/coverage caches from the Docker build context (`.dockerignore:1`, `.dockerignore:6`, `.dockerignore:28`, `.dockerignore:35`, `.dockerignore:42`).
- `.gitignore` mirrors the Docker exclusions for version control and additionally ignores `MANIFEST`, `uv.lock`, local `.env.*` credential files, and type-checker caches (`.gitignore:22`, `.gitignore:29`, `.gitignore:31`, `.gitignore:52`).
- `CLAUDE.md` prescribes the lint/style, typecheck, and test commands contributors must run (`CLAUDE.md:4`, `CLAUDE.md:10`, `CLAUDE.md:12`).
- `CLAUDE.md` documents the codebase layout, mapping `src/claude_agent_sdk/` to `client.py`, `query.py`, `types.py`, and `_internal/` transport/parsing modules (`CLAUDE.md:19`, `CLAUDE.md:23`).
- `CLAUDE.md` mandates three GitHub Actions protections for jobs that call Claude: the egress-firewall runner, the network allow list with `mode: enforce`, and auto permission mode (`CLAUDE.md:29`, `CLAUDE.md:33`, `CLAUDE.md:39`).
- `Dockerfile.test` builds a `python:3.12-slim` container that installs the Claude Code CLI, installs the SDK with dev extras, verifies the CLI, and trusts the workspace before running tests (`Dockerfile.test:4`, `Dockerfile.test:30`, `Dockerfile.test:40`, `Dockerfile.test:52`).
- `RELEASING.md` defines automatic (CLI-bump) and manual (Actions UI) releases that both call reusable `build-and-publish.yml` to build 5 platform wheels, publish to PyPI, bump versions, generate a changelog, and tag (`RELEASING.md:3`, `RELEASING.md:5`).
---
## .dockerignore
Excludes files from the Docker build context so image builds stay small and hermetic (`.dockerignore:1`).

Verbatim excerpt:
```
# Git
.git
.gitignore

# Python
__pycache__
*.py[cod]
*$py.class
*.so
build/
dist/
*.egg-info/
*.egg

# Virtual environments
.env
.venv
env/
venv/
ENV/

# IDE
.idea/
.vscode/
*.swp
*.swo

# Testing/Coverage
.coverage
.pytest_cache/
htmlcov/
.tox/
.nox/

# Misc
*.log
.DS_Store
```

Key groups and their original line anchors: `# Git` (`.dockerignore:1`), `# Python` (`.dockerignore:6`), `# Virtual environments` (`.dockerignore:28`), `# IDE` (`.dockerignore:35`), `# Testing/Coverage` (`.dockerignore:42`), `# Misc` (`.dockerignore:48`).

## .gitignore
Excludes the same build/venv/IDE/test artifacts from version control, plus repo-local extras (`.gitignore:1`).

Verbatim excerpt:
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
build/
dist/
*.egg-info/
*.egg
MANIFEST

# Virtual environments
venv/
ENV/
env/
.venv
uv.lock

# Local env files (live-backend test credentials etc.)
.env
.env.*

# IDEs
.vscode/
.idea/
*.swp
*.swo

# Testing
.tox/
.coverage
.pytest_cache/
htmlcov/

# Type checking
.mypy_cache/
.dmypy.json
.claude/worktrees/
```

Notable differences from `.dockerignore`: tracks `MANIFEST` (`.gitignore:22`), `uv.lock` (`.gitignore:29`), live-backend credential patterns `.env` / `.env.*` (`.gitignore:31`), and type-checker caches `.mypy_cache/` / `.dmypy.json` / `.pyre/` (`.gitignore:52`).

## CLAUDE.md
Contributor workflow and safety policy for this repo (`CLAUDE.md:1`).

Workflow commands (verbatim, `CLAUDE.md:4`):
```bash
# Lint and style
# Check for issues and fix automatically
python -m ruff check src/ tests/ scripts/ --fix
python -m ruff format src/ tests/ scripts/

# Typecheck
python -m mypy src/ scripts/

# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_client.py
```

Codebase structure map (verbatim, `CLAUDE.md:19`):
- `src/claude_agent_sdk/` - Main package
  - `client.py` - ClaudeSDKClient for interactive sessions
  - `query.py` - One-shot query function
  - `types.py` - Type definitions
  - `_internal/` - Internal implementation details
    - `transport/subprocess_cli.py` - CLI subprocess management
    - `message_parser.py` - Message parsing logic

Security hardening for GitHub Actions — three protections kept on every job that calls Claude (`CLAUDE.md:29`):
1. **Egress-firewall runner** — job has `runs-on: ubuntu-24.04-firewall` (`CLAUDE.md:33`).
2. **Network allow list** — `.github/egress-firewall.yaml` lists reachable hosts; keep `mode: enforce` (`CLAUDE.md:36`).
3. **Auto permission mode** — every Claude Code action step passes `--permission-mode auto` in `claude_args`, allowing only needed tools and keeping `--disallowedTools` lists, on `claude-opus-4-6` or newer (`CLAUDE.md:39`).

Further rules (`CLAUDE.md:50`): `claude.yml` answers `@claude` mentions (action default `--permission-mode acceptEdits` is overridden by the workflow's `--permission-mode auto`); `build-and-publish.yml` isolates publishing credentials from changelog generation; `test.yml`'s `test-e2e` matrix is the documented exemption (firewall runner on Linux, OS-firewall wrapper scripts on macOS/Windows); `workflow-hardening.yml` enforces protections 1 and 3 plus a non-empty strict allow list; each workflow keeps minimal `permissions:` and never prints tokens.

## Dockerfile.test
Containerized test environment used to catch Docker-specific issues (`Dockerfile.test:1`).

Verbatim key lines:
```dockerfile
FROM python:3.12-slim
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ENV PIP_CERT=/etc/ssl/certs/ca-certificates.crt \
    NODE_EXTRA_CA_CERTS=/etc/ssl/certs/ca-certificates.crt
RUN curl -fsSL https://claude.ai/install.sh | bash
ENV PATH="/root/.local/bin:$PATH"
WORKDIR /app
COPY . .
RUN pip install -e ".[dev]"
RUN claude -v
RUN python scripts/trust_workspace.py
CMD ["python", "-m", "pytest", "tests/", "-v"]
```

Behavior notes with anchors: `pipefail` shell avoids masking a failed `curl` (`Dockerfile.test:9`); an `extra_ca` build secret is trusted for the CI egress firewall without breaking local builds (`Dockerfile.test:13`); `apt-get` installs `curl` and `git` (`Dockerfile.test:23`); workspace trust via `scripts/trust_workspace.py` must run after `claude -v` and only covers `/app` because `.dockerignore` omits `.git` (`Dockerfile.test:45`); the default command runs the unit tests (`Dockerfile.test:54`).

## RELEASING.md
Release process for the SDK (`RELEASING.md:1`).

Two release paths, both calling reusable `build-and-publish.yml` (`RELEASING.md:3`): **automatic** on a CLI version bump and **manual** via the Actions UI. The shared workflow builds platform wheels, publishes to PyPI, updates version files, generates a changelog with Claude, pushes to `main`, and creates a git tag plus GitHub Release (`RELEASING.md:5`).

Wheel targets (`RELEASING.md:7`):

| Runner | Platform tag |
|---|---|
| `ubuntu-latest` | `manylinux_2_17_x86_64` |
| `ubuntu-24.04-arm` | `manylinux_2_17_aarch64` |
| `macos-latest` | `macosx_11_0_arm64` |
| `macos-15-intel` | `macosx_11_0_x86_64` |
| `windows-latest` | `win_amd64` |

Build/size policy (`RELEASING.md:17`): PRs touching build scripts, `pyproject.toml`, or the publish workflow trigger `build-wheel-check.yml`, which dry-runs the matrix and verifies each wheel bundles the CLI. PyPI per-file limit is 250 MiB; an oversize wheel is left out with a warning and that platform falls back to the sdist (no bundled CLI), while the release fails only if the sdist or every wheel is oversize (`RELEASING.md:19`).

Versioning (`RELEASING.md:21`): SDK version in `pyproject.toml` and `src/claude_agent_sdk/_version.py`; bundled CLI version in `src/claude_agent_sdk/_cli_version.py`; both semver, tags `vX.Y.Z` (`RELEASING.md:23`).

Automatic flow (`RELEASING.md:30`): a `chore: bump bundled CLI version to X.Y.Z` commit updating `_cli_version.py` lands on `main`, `Test` runs, then `auto-release.yml` verifies the message and file change, bumps the SDK patch (e.g. `0.1.24` → `0.1.25`), and calls `build-and-publish.yml` (`RELEASING.md:32`).

Manual flow (`RELEASING.md:49`): run **Actions → Publish to PyPI**, enter the version (e.g. `0.2.0`); the workflow runs the full suite (Python 3.10–3.13) plus lint, then calls `build-and-publish.yml` (`RELEASING.md:53`).

Scripts (`RELEASING.md:60`):

| Script | Purpose |
|---|---|
| `update_version.py` | Updates SDK version in `pyproject.toml` and `_version.py` |
| `update_cli_version.py` | Updates CLI version in `_cli_version.py` |
| `build_wheel.py` | Downloads the CLI binary, builds the wheel, retags with platform-specific tags |
| `download_cli.py` | Downloads the Claude Code CLI binary for the current platform |

Required secrets (`RELEASING.md:69`):

| Secret | Used For |
|---|---|
| `PYPI_API_TOKEN` | Publishing to PyPI |
| `ANTHROPIC_API_KEY` | Changelog generation and e2e tests |
| `DEPLOY_KEY` | SSH key for direct pushes to `main` |

**Covers:** `.dockerignore`, `.gitignore`, `CLAUDE.md`, `Dockerfile.test`, `RELEASING.md`
