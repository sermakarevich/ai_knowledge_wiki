[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** The repository root defines ignore rules, formatting/lint hooks, agent operating policy, a LiteLLM pricing-data build hook, and a TypeScript build config for one CLI utility.
## Key points
- `.gitignore` (197 lines) excludes Python, Node, IDE, test/coverage, and local agent-state artifacts plus Agency Swarm outputs such as `agency_*.html` and `debug_agency_data.json` (`.gitignore:9-16`, `.gitignore:158-199`).
- `.pre-commit-config.yaml` (23 lines) runs `trailing-whitespace`, `end-of-file-fixer`, `check-yaml`, `check-toml`, `debug-statements`, plus `ruff` and `ruff-format` hooks (`.pre-commit-config.yaml:1-22`).
- `.prettierrc` (12 lines) sets `tabWidth: 4` with a 2-space override for `*.yml`, while `.prettierignore` excludes `*.mdx` and `*.md` (`.prettierrc:1-12`, `.prettierignore:1-3`).
- `AGENTS.md` and `CLAUDE.md` (71 lines each) contain the identical repository addendum stating Agency Swarm must remain a focused orchestration layer over the OpenAI Agents SDK (`AGENTS.md:1-3`, `CLAUDE.md:1-3`).
- `AGENTS.md` requires `CLAUDE.md` to remain a symlink to `AGENTS.md`, forbids AI attribution in commits/PRs, and requires maintainer approval of exact text before any public GitHub action (`AGENTS.md:7-14`).
- `hatch_build.py` provides `CustomBuildHook` that downloads LiteLLM pricing data, applies price overrides/insertions, and validates or refreshes `src/agency_swarm/data/model_prices_and_context_window.json` depending on build type and branch (`hatch_build.py:410-446`, `hatch_build.py:670-688`).
- `tsconfig.json` (26 lines) compiles only `src/agency_swarm/cli/utils/generate-agent-from-settings.ts` to `./dist` as CommonJS/ES2020 with strict mode and declarations (`tsconfig.json:695-719`).
- `hatch_build.py` was truncated in the source chunk (722 additional characters after the branch-check log line), so its tail beyond the `initialize` branch gate is not covered here (`hatch_build.py:688-689`).
---
## .gitignore
Python bytecode, packaging, test, and environment outputs are ignored:

```gitignore
__pycache__/
**/__pycache__/
*.py[cod]
*$py.class
```

```gitignore
build/
dist/
*.egg-info/
.venv
venv/
.pytest_cache/
```

Agency Swarm–specific ignores (`.gitignore:181-204`):

| Pattern | Meaning |
|---|---|
| `/scripts/` | Custom-ignored top-level directory |
| `/references/` | Custom-ignored top-level directory |
| `*_vs_*/` | Vector store directories holding environment-specific OpenAI IDs |
| `file_search_*/` | Temporary file_search directories |
| `agency_*.html` | Agency Swarm visualization outputs |
| `agency_*.png` | Agency Swarm visualization outputs |
| `agency_*.json` | Agency Swarm visualization outputs |
| `*_visualization.html` | Visualization outputs |
| `debug_agency_data.json` | Visualization debug dump |
| `.taskmaster/` | Local task state |
| `.agency_swarm/` | Local agent state |
| `.claude/worktrees/` | Local worktrees |
| `**/data/oauth-tokens/` | Local OAuth tokens that may contain client secrets |

Other local-state ignores include `.codex/requirements-ledger/` (`.gitignore:121-122`), `.env` (`.gitignore:111`), `logs` and `dev-debug.log` (`.gitignore:158-163`), and editor directories `.idea` and `.vscode` (`.gitignore:147-170`).

## .pre-commit-config.yaml
Full hook list (`.pre-commit-config.yaml:210-231`):

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v6.0.0
    hooks:
      - id: trailing-whitespace
        exclude: ^(docs|tests/data)/
      - id: end-of-file-fixer
        exclude: ^(docs|tests/data)/
      - id: check-yaml
      - id: check-toml
      - id: debug-statements
        language_version: python3

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.16.3
    hooks:
      - id: ruff
        args: [--fix, --select=I]
        exclude: ^docs/
      - id: ruff-format
        types_or: [python, pyi, jupyter, markdown]
        exclude: ^docs/
```

## .prettierrc and .prettierignore
`.prettierrc` (`.prettierrc:243-254`):

```json
{
    "tabWidth": 4,
    "overrides": [
        {
            "files": "*.yml",
            "options": {
                "tabWidth": 2
            }
        }
    ]
}
```

`.prettierignore` (`.prettierignore:236-239`):

```text
*.mdx
*.md
```

## AGENTS.md and CLAUDE.md
Both files carry identical 71-line text under the heading `# Agency Swarm Repository Addendum` (`AGENTS.md:260`, `CLAUDE.md:335`). Core principle, verbatim (`AGENTS.md:262`, `CLAUDE.md:337`):

> "Agency Swarm should remain a focused orchestration layer over the OpenAI Agents SDK, not grow into a duplicate agent runtime. Whenever possible, use the OpenAI Agents SDK instead of reimplementing its behavior."

Repository baseline rules (`AGENTS.md:268-276`, `CLAUDE.md:343-351`):

| Rule | Content |
|---|---|
| 1.1 | Canonical remote-tracking default branch is `origin/main` |
| 1.2 | `CLAUDE.md` must remain a symlink to `AGENTS.md` |
| 1.3 | Shared policy from `VRSEN/agentswarm-cli` appears only as strict subset or necessary Python/Agency adaptation |
| 1.4 | Active PR duplicating an open Dependabot update → propose closing the Dependabot PR |
| 1.5 | No AI attribution: no AI `Co-Authored-By` trailers, no "Generated with" footers in commits/PRs |
| 1.6 | If functionality now exists upstream, remove the custom implementation unless there is a concrete reason to keep it |
| 1.7 | Third-party/vendor integrations live outside the repo; decline vendor-pitch issues/PRs with pointer to extension seam, ship at most a docs recipe |
| 1.8 | Keep backward compatibility; breaking change only when necessary, only in a new major version, always with a breaking-changes note |
| 1.9 | Any public GitHub action needs maintainer approval of exact text/action first; agents prepare drafts |

Commands and review artifacts (`AGENTS.md:280-287`, `CLAUDE.md:355-362`):

| Rule | Content |
|---|---|
| 2.1 | Use `make prime` when repository-structure discovery adds value |
| 2.2 | Run `make format` before a commit when touched files are covered by formatting |
| 2.3 | Run `make check` before staging/committing runtime, interface, or integration changes |
| 2.4 | Run `make ci` before a release, broad/risky merge-readiness claim, repository-wide health claim, or when focused proof cannot bound risk |
| 2.5 | Use project virtual environments and repository task runners, not global interpreters or absolute paths |
| 2.6 | Every change gets independent review against `origin/main` by a different model than the writer |
| 2.7 | Repository-policy edits and release commits get deepest review available; pre-release review runs against exact release commit |
| 2.8 | Save pre-release review output with release evidence, never in `/tmp` |

Documentation, Python/types/file discipline, tests, and release rules follow in sections 3–6 (`AGENTS.md:289-329`, `CLAUDE.md:364-404`), including Python ≥3.12 with 3.13-centered development (`AGENTS.md:297`), no file over 500 lines without maintainer approval (`AGENTS.md:301`), ≥90% test-coverage target (`AGENTS.md:305`), canonical unit tests under `tests/test_*_modules/` and integration tests under `tests/integration/` (`AGENTS.md:313`), and no skipped tests in the final pre-release suite (`AGENTS.md:327`).

## hatch_build.py
Custom hatch build hook refreshing LiteLLM pricing data before package builds (`hatch_build.py:410-422`). Key constants (`hatch_build.py:444-449`):

```python
PRICING_FILE_URL = "https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json"
PRICING_FILE_RELATIVE_PATH = Path("src/agency_swarm/data/model_prices_and_context_window.json")
DOWNLOAD_TIMEOUT_SECONDS = 30
```

Behavior documented in the module docstring (`hatch_build.py:415-421`): downloaded on `main` and detached release checkouts before each wheel/sdist build; editable installs (`uv sync`, `make sync`) keep the committed copy; corrected with repository-owned overrides and supplemented with repository-owned entries when LiteLLM is stale; included in package artifacts via `pyproject.toml`; committed so tests run without network access.

Functions present in the chunk:

| Function | Job |
|---|---|
| `_get_git_branch(root: str) -> str \| None` | Runs `git rev-parse --abbrev-ref HEAD` in `root`, returns `None` on any exception (`hatch_build.py:555-567`) |
| `_load_pricing_data(raw: bytes, source: str) -> PricingData` | Parses JSON, requires non-empty dict with dict `sample_spec` and all-dict model entries, else raises `RuntimeError` and stops the build (`hatch_build.py:570-582`) |
| `_validate_existing_pricing_file(pricing_file_path: Path) -> None` | Raises when the file is missing, otherwise validates it via `_load_pricing_data` (`hatch_build.py:585-588`) |
| `_download_pricing_data() -> bytes` | Fetches `PRICING_FILE_URL` with `urllib.request.urlopen` and `DOWNLOAD_TIMEOUT_SECONDS`; `OSError` becomes `RuntimeError` rather than bundling unverified pricing (`hatch_build.py:591-600`) |
| `_apply_price_overrides(pricing_data: PricingData) -> None` | For each `PRICE_OVERRIDES` entry checks the upstream value is the known stale or corrected value and replaces stale with corrected, else stops the build (`hatch_build.py:603-635`) |
| `_apply_model_insertions(pricing_data: PricingData) -> None` | Inserts each `MODEL_ENTRY_INSERTIONS` entry missing from upstream; logs redundancy when LiteLLM already lists it (`hatch_build.py:638-650`) |
| `_serialize_pricing_data(pricing_data: PricingData) -> bytes` | `json.dumps(pricing_data, indent=4) + "\n"` encoded to bytes (`hatch_build.py:653-654`) |
| `_write_atomically(pricing_file_path: Path, content: bytes) -> None` | Writes via `tempfile.NamedTemporaryFile`, `chmod 0o644`, `replace`, with cleanup (`hatch_build.py:657-667`) |
| `CustomBuildHook.initialize(version: str, build_data: dict[str, object]) -> None` | For `version == "editable"` validates the committed file and skips download; otherwise gates download on branch `main`/`HEAD` (`hatch_build.py:670-688`) |

Pricing tables carried in the hook:

- `PRICE_OVERRIDES` maps `gpt-5.6-luna` and `gpt-5.6-terra` each to stale→corrected cost pairs sourced from `https://developers.openai.com/api/docs/pricing` effective 2026-07-30 (`hatch_build.py:451-494`).
- `MODEL_ENTRY_INSERTIONS` carries a full `gpt-6-luna` entry sourced from `https://developers.openai.com/api/docs/models/gpt-6-luna` effective 2026-09-22 (`hatch_build.py:496-552`).

Truncation note: the chunk ends mid-`initialize` at the branch-gate log line `Build fr` with 722 more characters noted as truncated (`hatch_build.py:688-689`); content past that point is not described here.

## tsconfig.json
Compiles a single TypeScript input (`tsconfig.json:695-719`):

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "lib": ["ES2020"],
    "types": ["node"],
    "outDir": "./dist",
    "rootDir": "./",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": [
    "src/agency_swarm/cli/utils/generate-agent-from-settings.ts"
  ],
  "exclude": [
    "node_modules",
    "dist"
  ]
}
```

**Covers:** `.gitignore`, `.pre-commit-config.yaml`, `.prettierignore`, `.prettierrc`, `AGENTS.md`, `CLAUDE.md`, `hatch_build.py` (truncated at branch-gate log line), `tsconfig.json`
