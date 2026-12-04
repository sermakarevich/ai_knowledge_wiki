> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component defines all GitHub-side automation for microsoft/autogen — issue/PR templates, Copilot agent instructions, and CI/CD workflows for Python checks, .NET build/test/release, docs deploy, security scanning, and packaging.
## Key points
- Issue intake is form-based with `blank_issues_enabled: false`, forcing Bug Report, Doc Issue, or Maintainer Only templates and routing questions to Discussions (`.github/ISSUE_TEMPLATE/config.yml:1`, `.github/ISSUE_TEMPLATE/1-bug_report.yml:43-50`).
- The bug-report form requires package, library-version, model/provider, Python/`.NET`, and OS fields, with package options spanning `autogen-core`, `autogen-agentchat`, `autogen-ext`, `.NET Core`, Studio, Bench, Magentic One CLI, and V0.2 (`.github/ISSUE_TEMPLATE/1-bug_report.yml:71-84`).
- Pull requests must answer `Why are these changes needed?`, link `Related issue number`, and tick doc/test/auto-check boxes pointing at `CONTRIBUTING.md` (`.github/PULL_REQUEST_TEMPLATE.md:6-17`).
- `copilot-instructions.md` is the authoritative agent playbook: `uv`-only Python setup, dual .NET 8.0/9.0 runtimes, `poe`/`dotnet` validation commands, and explicit NEVER CANCEL timeouts (`.github/copilot-instructions.md:11-15`, `.github/copilot-instructions.md:143-164`).
- `checks.yml` gates `main`/`staging` pushes and PRs on format, lint, per-package `mypy`/`pyright`, per-package `test` plus gRPC and Windows `autogen-ext` tests, Codecov upload, docs/samples/markdown checks, and proto-drift detection (`.github/workflows/checks.yml:1-12`, `.github/workflows/checks.yml:50-76`, `.github/workflows/checks.yml:335-358`).
- `dotnet-build.yml` runs only when `dotnet/**`, `protos/**`, or workflow files change (via `dorny/paths-filter`), then does format-verify, Release build with `/p:SignAssembly=true`, `Category=UnitV1/UnitV2/GRPC` tests, coverage merge, plus integration, AOT-compatibility, OpenAI-gated, pack, and multi-feed publish jobs (`.github/workflows/dotnet-build.yml:24-42`, `.github/workflows/dotnet-build.yml:85-97`, `.github/workflows/dotnet-build.yml:191-208`).
- Docs, security, and release are separate workflows: `docs.yml` builds a per-tag version matrix (`dev`, `stable`, `0.4.x`–`0.7.x`) plus redirects, component schema, 0.2 site, and .NET `docfx`; `codeql.yml` scans `csharp`, `javascript-typescript`, and `python`; tagged/manual workflows publish `0.2.*` wheels and single Python packages to PyPI (`.github/workflows/docs.yml:21-46`, `.github/workflows/codeql.yml:8-15`, `.github/workflows/single-python-package.yml:1-15`).
---
## Issue templates
Bug, doc, maintainer-only, and routing config in `.github/ISSUE_TEMPLATE/`:

| File | `name` / purpose | Key fields |
|---|---|---|
| `1-bug_report.yml` | `🐛 Bug Report`, `type: "bug"`, `labels: [needs-triage]` | `What happened?` (required textarea), `Which packages was the bug in?` (multi), `AutoGen library version.`, `Model used`, `Model provider`, `Python version`, `.NET version`, `Operating system` |
| `2-doc_issue.yml` | `📘 Doc Issue`, `labels: [needs-triage, documentation]` | `What is the doc issue?` (required), `Link to the doc page, if applicable` (`id: doc-link`, required) |
| `3-maintainer_only.yml` | `🔒 Maintainer Only` | `Confirmation` checkbox (`I confirm that I am a maintainer...`, `required: true`), `Issue body` (`id: body`, required) |
| `config.yml` | disables blank issues | `blank_issues_enabled: false`; two `contact_links`: Questions → `/discussions`, Feature suggestions → `/discussions/categories/feature-suggestions` |

Verbatim excerpts (`.github/ISSUE_TEMPLATE/1-bug_report.yml:51-53`, `.github/ISSUE_TEMPLATE/config.yml:1-8`):
```yaml
- type: textarea
  attributes:
    label: What happened?
```
```yaml
blank_issues_enabled: false
contact_links:
  - name: 💬 Questions or general help
    url: https://github.com/microsoft/autogen/discussions
    about: Please ask and answer questions here.
```

Package dropdown values, verbatim (`.github/ISSUE_TEMPLATE/1-bug_report.yml:71-84`):
```yaml
options:
  - Python Core (autogen-core)
  - Python AgentChat (autogen-agentchat>=0.4.0)
  - Python Extensions (autogen-ext)
  - .NET Core (Microsoft.AutoGen.Core)
  - AutoGen Studio (autogensudio)
  - AutoGen Bench (agbench)
  - Magentic One CLI (magentic-one-cli)
  - V0.2 (autogen-agetnchat==0.2.*)
```

## Pull request template
`.github/PULL_REQUEST_TEMPLATE.md:1-17` requires three sections plus a checklist, verbatim:
```markdown
## Why are these changes needed?
## Related issue number
## Checks
- [ ] I've included any doc changes needed for <https://microsoft.github.io/autogen/>. See <https://github.com/microsoft/autogen/blob/main/CONTRIBUTING.md> to build and test documentation locally.
- [ ] I've added tests (if relevant) corresponding to the changes introduced in this PR.
- [ ] I've made sure all auto checks have passed.
```

## Copilot instructions
`.github/copilot-instructions.md:1-6` declares the repo a multi-language agent framework and orders agents to trust this file before searching or probing:
```markdown
# AutoGen Multi-Agent AI Framework
AutoGen is a multi-language framework for creating AI agents that can act autonomously or work alongside humans.
Always reference these instructions first and fallback to search or bash commands only when you encounter unexpected information...
```

Environment and validation commands, verbatim (`.github/copilot-instructions.md:11-24`, `.github/copilot-instructions.md:85-97`):
```bash
python3 -m pip install uv
wget https://dot.net/v1/dotnet-install.sh && chmod +x dotnet-install.sh && ./dotnet-install.sh --channel 9.0
./dotnet-install.sh --channel 8.0 --runtime dotnet && ./dotnet-install.sh --channel 8.0 --runtime aspnetcore
export PATH="$HOME/.dotnet:$PATH"
```
```bash
cd /home/runner/work/autogen/autogen/python
uv sync --all-extras  # NEVER CANCEL: Takes 2 minutes. Set timeout to 300+ seconds.
source .venv/bin/activate
```
```bash
poe format  # Code formatting
poe lint    # Linting with ruff
poe mypy     # Takes 6 minutes. Set timeout to 600+ seconds.
poe pyright  # Takes 41 seconds. Set timeout to 120+ seconds.
```

Timing reference table, verbatim (`.github/copilot-instructions.md:143-153`):

| Command | Expected Time | Timeout | Notes |
|---------|---------------|---------|-------|
| `uv sync --all-extras` | 2 minutes | 300+ seconds | NEVER CANCEL |
| `poe mypy` | 6 minutes | 600+ seconds | NEVER CANCEL |
| `poe pyright` | 41 seconds | 120+ seconds | NEVER CANCEL |
| `poe docs-build` | 1 min 16 sec | 300+ seconds | NEVER CANCEL |
| `poe format` | <1 second | 30 seconds | Quick |
| `poe lint` | <1 second | 30 seconds | Quick |
| Individual package test | 10 seconds | 60+ seconds | May have network failures |

## Python CI — `checks.yml`
`.github/workflows/checks.yml:1-12` triggers on `push`/`pull_request` to `main` and `staging`. Every Python job uses `astral-sh/setup-uv@v5` + `actions/setup-python@v5` (`python-version: "3.11"`) and `uv sync --locked --all-extras` in `./python`.

| Job | Matrix / runner | Command (`poe ...`) |
|---|---|---|
| `format` | `ubuntu-latest` | `poe fmt --check` |
| `lint` | `ubuntu-latest` | `poe lint` |
| `mypy` | `autogen-core`, `agbench`, `autogen-ext`, `autogen-agentchat`, `magentic-one-cli` | `poe --directory ${{ matrix.package }} mypy` |
| `docs-mypy` | single | `poe docs-mypy` |
| `pyright` | same 5 packages | `poe --directory ${{ matrix.package }} pyright` |
| `test` | `autogen-core`, `autogen-ext`, `autogen-agentchat` | `poe --directory ${{ matrix.package }} test`, then `mv .../coverage.xml coverage_<PKG>.xml` + `upload-artifact@v4` |
| `test-grpc` | single | `poe --directory ./packages/autogen-ext test-grpc` |
| `test-autogen-ext-pwsh` | `windows-latest`, `shell: pwsh` | `poe --directory ./packages/autogen-ext test-windows` |
| `codecov` (`needs: [test, test-grpc]`) | `autogen-core`, `autogen-ext`, `autogen-agentchat`, `autogen-ext-grpc` | `codecov/codecov-action@v5` with `flags: unittests`, `fail_ci_if_error: true`, `token: ${{ secrets.CODECOV_TOKEN }}` |
| `docs` / `docs-example-check` / `samples-code-check` / `markdown-code-lint` | single | `poe docs-check`, `poe docs-check-examples`, `poe samples-code-check`, `poe markdown-code-lint` |
| `check-proto-changes-python` | single | `poe gen-proto` + `poe gen-test-proto`, then `UnicornGlobal/has-changes-action@v1.0.11`; fails with `echo "There are changes in the proto files. Please commit them."` if `steps.changes.outputs.changed == 1` |

## Security scanning — `codeql.yml`
`.github/workflows/codeql.yml:12-19` runs on `push` to `main`, `pull_request` to `main`, and weekly (`cron: '25 17 * * 3'`) as `CodeQL Advanced` with `security-events: write` permission. Matrix, verbatim (`.github/workflows/codeql.yml:45-55`):
```yaml
matrix:
  include:
  - language: csharp
    build-mode: manual
  - language: javascript-typescript
    build-mode: none
  - language: python
    build-mode: none
```
C# uses manual build (`.github/workflows/codeql.yml:103-119`): `setup-dotnet@v4` for `8.0.x` and `9.0.x`, then `dotnet workload install aspire`, `dotnet restore -bl`, `dotnet build --no-restore --configuration Release -bl /p:SignAssembly=true`; analysis via `github/codeql-action/analyze@v3`.

## Docs deploy — `docs.yml` (truncated in source)
`.github/workflows/docs.yml:1-24` (`name: Docs`) runs on `push`/`pull_request` to `main` plus `workflow_dispatch`, with `contents: read, pages: write, id-token: write` and per-PR concurrency cancel. Jobs observed before truncation:
- `build-04`: matrix over ~27 `{ref, dest-dir, uv-version, poe-dir}` rows mapping tags (`${{github.ref}}`→`dev`, `python-v0.7.5`→`stable`, `v0.4.0.post1`→`0.4.0`, …, `python-v0.7.5`→`0.7.5`); each checks out `ref` with `lfs: "true"`, runs `uv venv`, `uv sync --locked`, `poe --directory <poe-dir> docs-build` with `PY_DOCS_DIR`, `PY_SWITCHER_VERSION`, `SPHINX_RELEASE_OVERRIDE`, and uploads `<dest-dir>-docs` (`.github/workflows/docs.yml:28-46`, `.github/workflows/docs.yml:237-253`).
- `gen-redirects`: runs `python python/docs/redirects/redirects.py python/docs-staging`, uploads `redirects`.
- `gen-component-schema`: runs `gen-component-schema > docs-staging/schemas/component-schema-latest.json`, uploads `component-schema`.
- `build-02`: checks out `ref: "0.2"`, `setup-node@v4` (`18.x`), `pydoc-markdown`, Quarto `1.5.23`, `process_notebooks.py render`, `yarn/npm build`, uploads `02-docs`.
- `build-04-dotnet`: `setup-dotnet@v4` with `global-json-file: dotnet/global.json`, `docfx docs/dotnet/docfx.json`, injects a Clarity snippet (`lnxpe6skj1`) into every `*.html`.
- Chunk notes `... (truncated, 1441 more characters)` at `.github/workflows/docs.yml:392`, so deploy/merge steps after the Clarity loop were cut and are not described here.

## .NET CI and release
`dotnet-build.yml` (`name: dotnet-ci`, `.github/workflows/dotnet-build.yml:4-14`) triggers on `workflow_dispatch`, `pull_request`/`push` to `main`/`staging`, and `merge_group`; `dotnet-release.yml` (`name: dotnet-release`) triggers only on `workflow_dispatch` and `push` to `release/dotnet/**` (`.github/workflows/dotnet-release.yml:6-12`).

| Job (file) | Filter / env | Steps |
|---|---|---|
| `paths-filter` (`dotnet-build.yml`) | `dorny/paths-filter@v2`: `dotnet/**`, `protos/**`, `.github/workflows/**`; output `hasChanges` | gates `build` via `if: needs.paths-filter.outputs.hasChanges == 'true'` |
| `build` (`dotnet-build.yml`) | `ubuntu-latest` + `macos-latest`, `timeout-minutes: 30`, `working-directory: dotnet` | `dotnet restore -bl`; `dotnet format --verify-no-changes`; `dotnet build --no-restore --configuration Release -bl /p:SignAssembly=true`; `Category=UnitV1`, `Category=UnitV2` + `Category=GRPC` (Ubuntu only) tests with `XPlat Code Coverage`; `reportgenerator` merge; Codecov (`flags: unittests`) |
| `integration-test` | `needs: build`, `net8.0` | temp `global.json` pinning SDK `9.0`, `dotnet workload install aspire`, `dotnet dev-certs https --trust`, `dotnet test --filter "Category=Integration"` |
| `aot-test` | `needs: build` | `./.tools/test-aot-compatibility.ps1 ${{ matrix.version }}` via `shell: pwsh` (asserts AutoGen.Core AOT compatibility) |
| `openai-test` | `environment: dotnet`, only on `main` (`if: success() && (github.ref == 'refs/heads/main')`), `needs: aot-test` | `dotnet test --filter type!=integration` with `AZURE_OPENAI_API_KEY/ENDPOINT/MODEL_ID` + `OPENAI_API_KEY` secrets; `dotnet pack` to `output/nightly` (`-p:VersionSuffix=nightly-${{github.run_id}}`) and `output/release` |
| `publish` | `environment: dotnet-internal-feed`, `needs: openai-test` | `dotnet nuget push` of nightly `*.nupkg` to Azure DevOps (`DevDiv/.../AutoGen`), GitHub Packages (`nuget.pkg.github.com/microsoft`), and MyGet (`myget.org/F/agentchat`), each `continue-on-error: true` |
| `build` (`dotnet-release.yml`) | `environment: dotnet` | restore, Release + `/p:SignAssembly=true` build, full `dotnet test`, `dotnet pack` to `output/release`, `rm ./output/release/AutoGen.SourceGenerator.*.snupkg`, `dotnet nuget push` to `api.nuget.org` with `AUTOGEN_NUGET_API_KEY` |

## Integration, memory-service, and packaging workflows
- `integration.yml` (`name: Integration`): manual-only (`workflow_dispatch` input `branch`); checks out `ref: ${{ github.event.inputs.branch }}` with `environment: integration` and runs `poe --directory <package> test` for `autogen-core`/`autogen-ext`/`autogen-agentchat`, uploading per-package coverage (`.github/workflows/integration.yml:4-22`).
- `pytest-mem0.yml` (`name: Mem0 Memory Tests`): on any `push` + PRs to `main`; spins up `neo4j:5.26.6` service (`7474`/`7687`, `NEO4J_AUTH: neo4j/password`, wget health check), `pip install -e .` for core/agentchat then `.[dev,mem0,mem0-local]`, and runs `pytest --cov=autogen_ext.memory.mem0 tests/memory/test_mem0.py -v` (`.github/workflows/pytest-mem0.yml:13-34`, `.github/workflows/pytest-mem0.yml:84-87`).
- `pytest-redis-memory.yml` (`name: Redis Memory Tests`): same triggers; `redis:latest` service on `6379`, installs `.[dev,redisvl]` + `sentence-transformers`, runs `pytest --cov=autogen_ext.memory.redis tests/memory/test_redis_memory.py -v` (`.github/workflows/pytest-redis-memory.yml:11-21`, `.github/workflows/pytest-redis-memory.yml:54-61`).
- `python-package-0.2.yml` (`name: AgentChat 0.2 Pypi Package`): on tags `0.2.*` or manual `tag` input; `python setup.py sdist bdist_wheel` + `pypa/gh-action-pypi-publish@release/v1` (`.github/workflows/python-package-0.2.yml:3-12`).
- `single-python-package.yml` (`name: Deploy single package`): manual choice of `autogen-agentchat`, `autogen-core`, `autogen-ext`, `agbench`, `autogen-studio`, `magentic-one-cli`, `pyautogen` plus a `ref` that must satisfy `git show-ref --verify refs/tags/<ref>`; builds with `uv build --package <package> --out-dir dist/` and publishes `packages-dir: python/dist/` (`.github/workflows/single-python-package.yml:4-21`, `.github/workflows/single-python-package.yml:32-44`).

## Housekeeping automation
- `issue-user-responded.yml` (`name: Remove awaiting-op-response label if op responded`): on `issue_comment: [created]`, runs `gh issue edit "$NUMBER" --remove-label "$LABELS"` only when `github.event.comment.user.login == github.event.issue.user.login` and the issue carries `awaiting-op-response`, with `issues: write, pull-requests: write` (`.github/workflows/issue-user-responded.yml:1-19`).
- `lfs-check.yml` (`name: "Git LFS Check"`): on `pull_request` with empty `permissions: {}`; checks out with `lfs: true` and runs `git lfs fsck` to catch non-pointer files (`.github/workflows/lfs-check.yml:4-18`).

**Covers:** `.github/ISSUE_TEMPLATE/1-bug_report.yml`, `.github/ISSUE_TEMPLATE/2-doc_issue.yml`, `.github/ISSUE_TEMPLATE/3-maintainer_only.yml`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/copilot-instructions.md`, `.github/workflows/checks.yml`, `.github/workflows/codeql.yml`, `.github/workflows/docs.yml` (truncated in chunk — deploy tail cut), `.github/workflows/dotnet-build.yml`, `.github/workflows/dotnet-release.yml`, `.github/workflows/integration.yml`, `.github/workflows/issue-user-responded.yml`, `.github/workflows/lfs-check.yml`, `.github/workflows/pytest-mem0.yml`, `.github/workflows/pytest-redis-memory.yml`, `.github/workflows/python-package-0.2.yml`, `.github/workflows/single-python-package.yml`
