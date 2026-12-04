[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-level-files
**In one sentence:** The root-level files define build exclusion, license/security scanning, versioning/release automation, and AI-indexing rules for the Solace Agent Mesh repo.
## Key points
- `.dockerignore` (69 lines) excludes Python bytecode, env files, dev files, dependencies, IDE, VCS, logs, build artifacts, tests/coverage, and CI files from the Docker build context (`.dockerignore:1-69`).
- `.fossa.yml` declares FOSSA project `SolaceLabs_solace-agent-mesh` with `version: 3`, `CLILicenseScan`, and `.github` exclusions plus full telemetry (`.fossa.yml:2-27`).
- `.gitignore` (184 lines) ignores bytecode, packaging output, logs, coverage, env/venv, Node modules, generated `ui-version.json`, `requirements.txt`, `data/artifacts/`, and Superpowers plans/specs (`.gitignore:1-184`).
- Release versioning is pinned by `.release-please-manifest.json` (`".": "1.28.8"`) and shaped by `.versionrc.json` commit-type sections plus a `UI Changes` custom section and by `release-please-config.json` (`release-type: python`) (`.release-please-manifest.json:2`, `.versionrc.json:2-24`, `release-please-config.json:3-10`).
- `context7.json` identifies the project as `Solace Agent Mesh` on branch `main`, lists excluded folders/files for indexing, and encodes mandatory `sam` CLI workflow rules (`context7.json:3-6`, `context7.json:8-43`, `context7.json:55-82`).
- `RELEASE_PROCESS.md` (410 lines, truncated in chunk) documents the multi-stage pipeline — PR/CI, manual release workflow, FOSSA release gate, Prisma/SonarQube/WhiteSource checks, checklist, emergency-release bypass, and troubleshooting (`RELEASE_PROCESS.md:19-29`, `RELEASE_PROCESS.md:71-84`, `RELEASE_PROCESS.md:113-152`).
- `wss-unified-agent.config` configures WhiteSource scanning with `python.resolveDependencies=true`, `includes=**/*.whl`, and broad `excludes` for `.git`/configs/`node_modules` (`wss-unified-agent.config:28-42`).
---
## Docker build exclusions (`.dockerignore`)
Covers repo-root Docker context filtering:
```ignore
*.pyc
*.pyo
*.pyd
__pycache__
.env*
docker-compose-local.yaml
Makefile
CODE_OF_CONDUCT.md
node_modules
venv
.vscode
.git
*.log
dist
build
tests/
.coverage
client/webui/frontend/cypress/
.github/actions
.github/workflows
wss-unified-agent.config
```
Full exclusion groups (`.dockerignore:1-69`):
| Group | Entries |
|---|---|
| Python compiled | `*.pyc`, `*.pyo`, `*.pyd`, `__pycache__`, `.pytest_cache` |
| Environment | `.env*`, `.env`, `.env_template` |
| Development | `docker-compose-local.yaml`, `Makefile`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md` |
| Dependencies | `node_modules`, `venv`, `.venv`, `.venv*` |
| IDE/editor | `.vscode`, `.idea`, `*.swp`, `*.swo`, `*~` |
| VCS | `.git`, `.gitignore` |
| OS | `.DS_Store`, `Thumbs.db` |
| Logs/temp | `*.log`, `*.out`, `*.txt`, `project_notes.txt`, `*.trace`, `trace_*` |
| Build artifacts | `dist`, `build`, `tmp`, `var`, `*.egg-info` |
| Tests/coverage | `tests/`, `.coverage`, `.tox`, `coverage.xml`, `htmlcov/`, `client/webui/frontend/cypress/` |
| CI/CD | `.github/actions`, `.github/workflows`, `wss-unified-agent.config` |

## License-scan identity (`.fossa.yml`)
Verbatim identity block (`.fossa.yml:2-12`):
```yaml
version: 3
project:
  locator: SolaceLabs_solace-agent-mesh
  id: SolaceLabs_solace-agent-mesh
  name: solace-agent-mesh
  labels:
    - solaceai
    - solacelabs
    - community
    - repository
```
Scan behavior (`.fossa.yml:15-27`):
```yaml
vendoredDependencies:
  forceRescans: false
  scanMethod: CLILicenseScan
  licenseScanPathFilters:
    exclude:
      - "./.github"
paths:
  exclude:
    - ./.github
telemetry:
  scope: full
```

## Git exclusions (`.gitignore`)
Selected verbatim entries:
```ignore
__pycache__/
*.py[cod]
sam.log.*
htmlcov/
.env*
venv/
node_modules/
client/webui/frontend/static/ui-version.json
requirements.txt
data/artifacts/
docs/superpowers/plans/
docs/superpowers/specs/
```
Notable rules (`.gitignore:113-184`): bytecode (`__pycache__/`, `*.py[cod]`, `*.so`), packaging (`build/`, `dist/`, `*.egg-info/`, `SolaceLabs-solace-agent-mesh-ui-*`), logs (`sam.log.*`, `*.log`), coverage (`.tox/`, `.coverage`, `htmlcov/`), envs (`.env*`, `.venv*`, `venv/`), generated UI metadata (`client/webui/frontend/static/ui-version.json`), CI workaround (`requirements.txt`), artifacts (`data/artifacts/`), and Superpowers output (`docs/superpowers/plans/`, `docs/superpowers/specs/`).

## Release versioning (`release-please` + `versionrc`)
Pinned version (`.release-please-manifest.json:1-3`):
```json
{
  ".": "1.28.8"
}
```
Commit-type sections (`.versionrc.json:2-22`):
| `type` | `section` |
|---|---|
| `feat` | `Features` |
| `fix` | `Bug Fixes` |
| `ci` | `Continuous Integration` |
| `deps` | `Dependencies` |
| `chore` | `Chores` |
| `build` | `Build` |
| `docs` | `Documentation` |
| `style` | `Style` |
| `refactor` | `Refactoring` |
| `perf` | `Performance` |
| `test` | `Tests` |
Custom section (`.versionrc.json:23-29`):
```json
"UI Changes": {
  "enabled": true,
  "tagPrefix": "ui-v",
  "pathPatterns": ["client/webui/frontend/**"],
  "bumpCommitPattern": ".*bump version to ui-v.*\\[skip ci\\]"
}
```
Top-level release config (exact parameters, `release-please-config.json:3-10`):
| Parameter | Value |
|---|---|
| `release-type` | `python` |
| `include-component-in-tag` | `false` |
| `include-v-in-tag` | `false` |
| `separate-pull-requests` | `false` |
| `bump-minor-pre-major` | `true` |
| `bump-patch-for-minor-pre-major` | `true` |
| `extra-label` | `skip_jira_status_check` |
| `group-pull-request-title-pattern` | `chore: release ${version}` |
| `pull-request-header` | `:robot: I have created a release *beep* *boop*` |
Package target (`release-please-config.json:43-48`):
```json
"packages": {
  ".": {
    "changelog-path": "CHANGELOG.md",
    "extra-files": ["cli/__init__.py"]
  }
}
```
Changelog sections map `feat`/`fix`/`perf`/`deps`/`revert`/`docs` to visible sections and hide `style`/`chore`/`refactor`/`test`/`build`/`ci` (`release-please-config.json:11-42`).

## AI-indexing rules (`context7.json`)
Identity (verbatim, `context7.json:3-6`):
```json
"projectTitle": "Solace Agent Mesh",
"description": "An open-source framework for building event-driven multi-agent AI systems that leverage the Solace Platform for scalable and reliable communication between specialized AI agents.",
"branch": "main",
```
Indexing exclusions (`context7.json:8-43`): folders `archive`, `archived`, `old`, `docs/old`, `deprecated`, `legacy`, `previous`, `outdated`, `superseded`, `i18n/zh*` through `i18n/pl*`/`sv*`/`vi*`/`th*`, `zh-cn`/`zh-tw`/`zh-hk`/`zh-mo`/`zh-sg`, `.vscode`, `.github`, `.hatch`, `.hooks`; files `CHANGELOG.md`, `LICENSE.md`, `CODE_OF_CONDUCT.md`, `.gitignore` (and case variants).
Workflow rules (verbatim selection, `context7.json:55-82`): `use python version that is supported by SAM`, `use 'python -m venv .venv'`, `use pip install solace-agent-mesh`, `use sam init --gui`, `use sam add agent <agent-name> --skip`, `use sam plugin create <plugin-name> --type agent --skip`, `use sam plugin build`, `use sam plugin install <plugin-name-or-path>`, `use sam add gateway <gateway-name> --skip`, `use sam run`, `use sam tools list --json`, plus `Do not use Union typing at all`, and web gateway on `FASTAPI_PORT` (`8000` by default).

## Release pipeline doc (`RELEASE_PROCESS.md`)
Five-stage overview (`RELEASE_PROCESS.md:19-29`): `Development` merge to `main`, `RC Verification`, `Security Scanning` (FOSSA + Prisma, SonarQube, WhiteSource), `Release` (PyPI + DockerHub), `Deployment`.
PR/CI workflow `.github/workflows/ci.yaml` (`RELEASE_PROCESS.md:31-57`): triggers on PRs/pushes to `main`; parallel jobs `fossa_scan` (BLOCK on license, REPORT on vulns), `ci` (Python `3.10, 3.11, 3.13`, SonarQube, WhiteSource, Node frontend), `build-platform`/`merge-manifest` (linux/amd64+arm64 to ECR, DynamoDB manifest, RC trigger).
Manual release workflow `.github/workflows/release.yml` inputs (`RELEASE_PROCESS.md:73-84`):
| Input | Default |
|---|---|
| `ref` | `main` |
| `version_bump_type` | `patch` / `minor` / `major` |
| `version` | overrides bump type |
| `skip_docker_push` | `false` |
| `tag_as_latest` | `true` |
| `skip_security_checks` | `false`, emergency only |
| `skip_rc_check` | `false`, emergency only |
FOSSA release-gate semantics (`RELEASE_PROCESS.md:113-124`): scans commit SHA (tag not yet created), BLOCKS on `policy_conflict`/`unlicensed_dependency`, REPORT-only on `critical`/`high` vulns; post-release `fossa_scan_version_upload` re-scans the version tag for traceability only (`RELEASE_PROCESS.md:141-145`).
Emergency path (`RELEASE_PROCESS.md:786-808`): admin-only `skip_security_checks: true` + `skip_rc_check: true`, required `emergency-release` issue and post-release security review; `fossa_scan_version_upload` still runs.
Note: the chunk truncates `RELEASE_PROCESS.md` at the Troubleshooting section (`Release Fails: FOSSA License Violation`), marking `... (truncated, 2419 more characters)` — remaining troubleshooting content was not available, so it is not covered here.

## Dependency-scan agent (`wss-unified-agent.config`)
Verbatim core (exact parameter names, `wss-unified-agent.config:1-42`):
```ini
apiKey=WS_APIKEY
projectName=__PROJECT_NAME__
productName=__PROJECT_NAME__
wss.url=https://saas.whitesourcesoftware.com/agent
checkPolicies=false
forceCheckAllDependencies=false
offline=false
resolveAllDependencies=false
npm.resolveDependencies=false
python.resolveDependencies=true
python.ignoreSourceFiles=true
python.ignorePipInstallErrors=true
python.installVirtualenv=true
python.requirementsFileIncludes=requirements.txt
includes=**/*.whl
excludes= **/.git/** **/.git **/*.config **/node_modules/** **/node_modules
case.sensitive.glob=false
followSymbolicLinks=true
```
**Covers:** `.dockerignore`, `.fossa.yml`, `.gitignore`, `.release-please-manifest.json`, `.versionrc.json`, `context7.json`, `release-please-config.json`, `RELEASE_PROCESS.md` (truncated), `wss-unified-agent.config`
