> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Makefiles
**In one sentence:** The `makefiles/` tree provides config-driven multi-language build, check, test, clean, git-hook, and English-comment enforcement automation for Go, Java, Python, and TypeScript projects.
## Key points
- `smart_*` workflows in `core/workflows.mk` dispatch `check`, `test`, `build`, `clean`, `setup`, `push`, and `ci` per detected `ACTIVE_PROJECTS` (`makefiles/core/workflows.mk:10`, `makefiles/core/workflows.mk:41`, `makefiles/core/workflows.mk:69`, `makefiles/core/workflows.mk:88`, `makefiles/core/workflows.mk:109`, `makefiles/core/workflows.mk:122`, `makefiles/core/workflows.mk:137`).
- Project/language detection in `core/detection.mk` resolves `LOCALCI_CONFIG`, `ACTIVE_PROJECTS`, `PROJECT_COUNT`, and `IS_MULTI_PROJECT` from `.localci.toml` or `demo-apps/` marker files (`makefiles/core/detection.mk:52`, `makefiles/core/detection.mk:54`, `makefiles/core/detection.mk:83`, `makefiles/core/detection.mk:92`).
- `localci.toml` enables 1 Java app (`console/backend`), 1 TypeScript app (`console/frontend`), 1 Go app (`core/tenant`), and 8 Python apps under `core/` (`makefiles/localci.toml:4`, `makefiles/localci.toml:9`, `makefiles/localci.toml:14`, `makefiles/localci.toml:19`).
- `parse_localci.sh` exposes exactly three modes — `enabled <lang> <config>` prints `name|dir`, `langs <config>` prints space-separated langs, `all <config>` prints `lang|name|dir|enabled` (`makefiles/parse_localci.sh:12`, `makefiles/parse_localci.sh:15`, `makefiles/parse_localci.sh:17`).
- English-comment enforcement spans `check-comments.sh` plus `check-comments`, `check-comments-go`, `check-comments-java`, `check-comments-python`, `check-comments-typescript` targets (`makefiles/check-comments.sh:1`, `makefiles/comment-check.mk:12`, `makefiles/comment-check.mk:36`, `makefiles/comment-check.mk:67`, `makefiles/comment-check.mk:98`, `makefiles/comment-check.mk:129`).
- Per-language modules define parallel `install-tools-*`, `check-tools-*`, `check-*`, `test-*`, `build-*`, `clean-*` targets, with Java adding `fmt-java` via `spotless:apply` (`makefiles/go.mk:36`, `makefiles/java.mk:38`, `makefiles/python.mk:35`, `makefiles/typescript.mk:33`, `makefiles/java.mk:123`).
- `git.mk` installs check-only `pre-commit` (`make check`), Conventional Commits `commit-msg`, and branch-name `pre-push` hooks, plus `create-branch-helpers` script generation (`makefiles/git.mk:11`, `makefiles/git.mk:30`, `makefiles/git.mk:51`, `makefiles/git.mk:123`).
- `common.mk` aggregates `install-tools`, `check-tools`, `check-all`, `project-status`, and `dev-setup` (`install-tools hooks-install branch-setup`) across languages (`makefiles/common.mk:25`, `makefiles/common.mk:35`, `makefiles/common.mk:43`, `makefiles/common.mk:18`, `makefiles/common.mk:52`).
---
## Detection core (`core/detection.mk`)
Color detection priority is environment override, then terminal capability, then fallback (`makefiles/core/detection.mk:5`):

```make
TPUT_COLORS := $(shell tput colors 2>/dev/null || echo 0)
ifdef FORCE_COLOR
SUPPORTS_COLOR := true
else ifdef NO_COLOR
SUPPORTS_COLOR := false
```

| Variable | Meaning | Defined at |
|---|---|---|
| `FORCE_COLOR` / `NO_COLOR` | explicit color override | `makefiles/core/detection.mk:9` |
| `SUPPORTS_COLOR` | auto-detected `true`/`false` from `TERM`/`tput colors` | `makefiles/core/detection.mk:15` |
| `RED/GREEN/YELLOW/BLUE/RESET` | ANSI codes or empty when unsupported | `makefiles/core/detection.mk:36` |
| `LOCALCI_CONFIG` | `.localci.toml`, else `makefiles/localci.toml`, else empty | `makefiles/core/detection.mk:52` |
| `ACTIVE_PROJECTS` | from `parse_localci.sh langs` or `demo-apps/` marker scan | `makefiles/core/detection.mk:83` |
| `PROJECT_COUNT` | word count or `grep -c "true"` over `parse_localci.sh all` | `makefiles/core/detection.mk:84` |
| `IS_MULTI_PROJECT` | `true` when `PROJECT_COUNT > 1` | `makefiles/core/detection.mk:92` |

Fallback marker detection without config (`makefiles/core/detection.mk:60`):

```sh
[ -f "demo-apps/backends/go/go.mod" ] && [ -d "demo-apps/backends/go/cmd" ] && PROJECTS="$$PROJECTS go";
[ -f "demo-apps/backends/java/pom.xml" ] && [ -d "demo-apps/backends/java/user-web" ] && PROJECTS="$$PROJECTS java";
[ -f "demo-apps/backends/python/main.py" ] && [ -f "demo-apps/backends/python/requirements.txt" ] && PROJECTS="$$PROJECTS python";
[ -f "demo-apps/frontends/ts/package.json" ] && [ -f "demo-apps/frontends/ts/tsconfig.json" ] && PROJECTS="$$PROJECTS typescript";
```

Context detection uses marker files or directory basename `go`/`java`/`python`/`ts`, else `all` (`makefiles/core/detection.mk:71`):

```sh
if [ -f "./go.mod" ] || [ "$$CURRENT_DIR" = "go" ]; then echo "go";
elif [ -f "./pom.xml" ] || [ "$$CURRENT_DIR" = "java" ]; then echo "java";
```

Status helper `show_project_status` reports per-language `GO_DIRS`/`TS_DIRS`/`JAVA_DIRS`/`PYTHON_DIRS`, `CURRENT_CONTEXT`, and `ACTIVE_PROJECTS` (`makefiles/core/detection.mk:94`).

## Smart workflows (`core/workflows.mk`)
Includes detection (`makefiles/core/workflows.mk:6`):

```make
include makefiles/core/detection.mk
```

| Target | Job | Defined at |
|---|---|---|
| `smart_setup` | `smart_install_tools` + `hooks-install` + `branch-setup` | `makefiles/core/workflows.mk:10` |
| `smart_install_tools` | loop `ACTIVE_PROJECTS` → `install-tools-go/java/python/typescript` | `makefiles/core/workflows.mk:27` |
| `smart_check` | per-project `check-*` plus per-lang `check-comments-*` | `makefiles/core/workflows.mk:41` |
| `smart_test` | per-project `test-go/java/python/typescript` | `makefiles/core/workflows.mk:69` |
| `smart_build` | per-project `build-*`; Python only prints interpreted-execution note | `makefiles/core/workflows.mk:88` |
| `smart_push` | `check-branch` + `smart_check` + `safe-push` | `makefiles/core/workflows.mk:109` |
| `smart_clean` | per-project `clean-go/java/python/typescript` | `makefiles/core/workflows.mk:122` |
| `smart_ci` | `smart_check` + `smart_test` + `smart_build` | `makefiles/core/workflows.mk:137` |
| `smart_status` | `show_project_status` + LocalCI enabled/all app listing + counts | `makefiles/core/workflows.mk:147` |
| `smart_info` | `smart_status` plus per-project `check-tools-*` | `makefiles/core/workflows.mk:170` |

Python build exemption verbatim (`makefiles/core/workflows.mk:98`):

```make
python) echo "  - Python doesn't need building (interpreted execution)" ;;
```

`smart_check` fails when no projects are detected (`makefiles/core/workflows.mk:42`):

```make
@if [ -z "$(ACTIVE_PROJECTS)" ]; then \
	echo "$(RED)❌ No active projects detected$(RESET)"; \
```

## LocalCI config (`localci.toml`) and parser (`parse_localci.sh`)
Enabled app table (all `enabled = true`) (`makefiles/localci.toml:1`):

| Lang | `name` | `dir` |
|---|---|---|
| java | `console-backend` | `console/backend` |
| typescript | `console-frontend` | `console/frontend` |
| go | `core-tenant` | `core/tenant` |
| python | `core-memory` | `core/memory/database` |
| python | `core-rpa` | `core/plugin/rpa` |
| python | `core-link` | `core/plugin/link` |
| python | `core-aitools` | `core/plugin/aitools` |
| python | `core-agent` | `core/agent` |
| python | `core-knowledge` | `core/knowledge` |
| python | `core-workflow` | `core/workflow` |
| python | `core-common` | `core/common` |

Parser contract (`makefiles/parse_localci.sh:12`):

```bash
#   makefiles/parse_localci.sh enabled <lang> <config_path>
#   makefiles/parse_localci.sh langs <config_path>
#   makefiles/parse_localci.sh all <config_path>
```

| Mode | Output | Behavior |
|---|---|---|
| `enabled` | `name\|dir` | only `enabled=true`; missing `enabled` defaults to `true` |
| `langs` | space-separated langs with ≥1 enabled app | accumulated in `langs[current_lang]` |
| `all` | `lang\|name\|dir\|enabled` | lowercases `enabled`, defaults empty to `true` |

Implementation is `set -euo pipefail` plus `awk`: strips `#` comments, skips blanks, matches `[[<lang>.apps]]` sections, parses `name = "..."`, `dir = "..."`, `enabled = ...` (`makefiles/parse_localci.sh:2`, `makefiles/parse_localci.sh:38`). Exits silently `0` when `cfg` is missing (`makefiles/parse_localci.sh:34`). Language modules consume it as `makefiles/parse_localci.sh enabled go|java|python|typescript $(LOCALCI_CONFIG) | cut -d'|' -f2` (`makefiles/go.mk:15`, `makefiles/java.mk:7`, `makefiles/python.mk:15`, `makefiles/typescript.mk:13`).

## Comment enforcement (`check-comments.sh`, `comment-check.mk`)
`COMMENT_CHECK_SCRIPT := makefiles/check-comments.sh` (`makefiles/comment-check.mk:6`). Top-level `check-comments` uses config-dispatched per-lang checks when `LOCALCI_CONFIG` is set, else executes `./makefiles/check-comments.sh` directly (`makefiles/comment-check.mk:12`).

`check-comments.sh` scans hardcoded trees: `core/tenant` (Go), `console/backend` (Java), seven `core/...` Python dirs, `console/frontend` TS/JS (first 20 files) (`makefiles/check-comments.sh:284`, `makefiles/check-comments.sh:293`, `makefiles/check-comments.sh:302`, `makefiles/check-comments.sh:311`). It exits `0` with `✅ All comments are in English!` or `1` with `❌ Found N non-English comments` (`makefiles/check-comments.sh:343`).

`extract_comments(file)` dispatches on extension (`makefiles/check-comments.sh:40`):

| `ext` | Extraction | Extra string check |
|---|---|---|
| `go` | leading `//`, `/*`, continuation `*` | none |
| `java` | leading `//`, `/*`/`/**`, continuation `*` | `message = "..."` annotation values |
| `py` | leading `#`, inline `"""..."""`, via `ast`-adjacent regex | `description="..."` Pydantic fields |
| `ts\|tsx\|js\|jsx` | leading `//`, `/*`, continuation `*` | none |

`contains_chinese(text)` tries Python `[\u4e00-\u9fff]`, then `grep -qP`, then non-ASCII fallback excluding European accents (`makefiles/check-comments.sh:208`). `check_file_comments` skips punctuation/whitespace-only comments and counts violations per file (`makefiles/check-comments.sh:233`). Supported types listed in `--help`: `.go, .java, .py, .ts, .tsx, .js, .jsx` (`makefiles/check-comments.sh:353`).

Per-language `comment-check.mk` targets use `GO_DIRS`/`JAVA_DIRS`/`PYTHON_DIRS`/`TS_DIRS` with `grep -l` file discovery and Darwin (`grep -qE '[一-龯]'`) vs Linux (`grep -qP '[\x{4e00}-\x{9fff}]'`) branches (`makefiles/comment-check.mk:36`, `makefiles/comment-check.mk:67`, `makefiles/comment-check.mk:98`, `makefiles/comment-check.mk:129`). Composition targets: `smart_check_with_comments: smart_check check-comments` and `smart_ci_with_comments: smart_check check-comments smart_test smart_build` (`makefiles/comment-check.mk:165`, `makefiles/comment-check.mk:168`); `info-comment-check` reports script presence and the `Go, Java, Python, TypeScript` list (`makefiles/comment-check.mk:174`).

## Common aggregates (`common.mk`)
Colors default to empty unless set by `detection.mk` via `ifndef RED/GREEN/YELLOW/BLUE/RESET` guards (`makefiles/common.mk:7`).

| Target | Runs | Defined at |
|---|---|---|
| `project-status` | checks `backend-go/`, `frontend-ts/`, `backend-java/`, `backend-python/` dirs | `makefiles/common.mk:18` |
| `install-tools` | `install-tools-go` + `-typescript` + `-java` + `-python` | `makefiles/common.mk:25` |
| `check-tools` | `check-tools-go` + `-typescript` + `-java` + `-python` | `makefiles/common.mk:35` |
| `check-all` | `check-go` + `check-typescript` + `check-console-backend` + `check-python` | `makefiles/common.mk:43` |
| `dev-setup` | `install-tools hooks-install branch-setup` | `makefiles/common.mk:52` |

## Go module (`go.mk`)
Tool pins (`makefiles/go.mk:6`): `GOIMPORTS := goimports`, `GOFUMPT := gofumpt`, `GOLINES := golines`, `GOCYCLO := gocyclo`, `STATICCHECK := staticcheck`, `GOLANGCI_LINT := golangci-lint`. Default `GO_DIRS` fallback is `demo-apps/backends/go` (`makefiles/go.mk:15`); `GO_PRIMARY_DIR`/`GO_DIR` take the first word (`makefiles/go.mk:22`).

| Target | Key commands | Defined at |
|---|---|---|
| `install-tools-go` | `go install goimports@latest`, `gocyclo@latest`, `staticcheck@2025.1.1`, `golangci-lint v2.5.0` install script | `makefiles/go.mk:36` |
| `check-tools-go` | `command -v` for `go/goimports/gocyclo/staticcheck/golangci-lint`; prints module, file count, `go version` | `makefiles/go.mk:48` |
| `check-go` | `goimports -l .`, `go vet ./...`, `gocyclo -over 10 .`, `staticcheck $PKGS`, `golangci-lint run ./... --timeout=5m` | `makefiles/go.mk:62` |
| `test-go` | `GOCACHE=$(pwd)/.gocache go test ./... -v` per dir | `makefiles/go.mk:104` |
| `build-go` | `mkdir -p bin && GOCACHE=... go build -o bin/server ./cmd/server` | `makefiles/go.mk:121` |
| `clean-go` | `go clean`, `rm -rf bin/ .gocache/ .golangci-cache/ coverage/` | `makefiles/go.mk:141` |

## Java module (`java.mk`)
`MVN := mvn`, fallback `JAVA_DIRS` is `demo-apps/backends/java` (`makefiles/java.mk:6`, `makefiles/java.mk:7`); `MAVEN_OPTS := -Dmaven.test.failure.ignore=false`, `MAVEN_SKIP_TESTS := -DskipTests` (`makefiles/java.mk:24`).

| Target | Key commands | Defined at |
|---|---|---|
| `install-tools-java` | informational only: Spotless, Checkstyle, SpotBugs, PMD via Maven plugins | `makefiles/java.mk:38` |
| `check-tools-java` | `command -v java/mvn`; prints `java -version`, `mvn --version`, file count | `makefiles/java.mk:50` |
| `check-java` | `mvn clean compile`, `spotless:check`, `checkstyle:check`, `clean compile spotbugs:check`, `clean compile pmd:check` | `makefiles/java.mk:61` |
| `test-java` | `mvn test` per dir | `makefiles/java.mk:88` |
| `build-java` | `mvn clean package -DskipTests` | `makefiles/java.mk:105` |
| `fmt-java` | `mvn spotless:apply` | `makefiles/java.mk:123` |
| `clean-java` | `mvn clean` per dir | `makefiles/java.mk:142` |

## Python module (`python.mk`)
Toolchain (`makefiles/python.mk:6`):

```make
PYTHON := $(shell which python3 || which python)
BLACK := black
ISORT := isort --profile black
FLAKE8 := flake8 --max-line-length 88 --ignore=E203,W503,E501 --max-complexity 10
MYPY := mypy --disallow-untyped-defs --disallow-incomplete-defs --check-untyped-defs --no-implicit-optional --ignore-missing-imports --explicit-package-bases
PYLINT := pylint --disable=import-error --max-line-length=88 --max-args=7 --max-locals=15 --max-returns=6 --max-branches=12 --max-statements=50 --fail-under=8.0
```

Fallback `PYTHON_DIRS` is `demo-apps/backends/python` (`makefiles/python.mk:15`). Pinned installs: `black==24.4.2 isort==5.13.2 flake8==7.0.0 mypy==1.18.2 pylint==3.1.0 types-requests>=2.32.4.20250913` (`makefiles/python.mk:35`).

| Target | Key commands | Defined at |
|---|---|---|
| `install-tools-python` | `pip install` pinned set above | `makefiles/python.mk:35` |
| `check-tools-python` | `python -c "import black/isort/flake8/mypy/pylint"`; prints file count and versions | `makefiles/python.mk:50` |
| `check-python` | `flake8 .`, `isort --check-only --profile black .`, `black --check .`, `mypy .`, `find . -name "*.py" \| xargs pylint`; accumulates `FAILED_PROJECTS` | `makefiles/python.mk:65` |
| `test-python` | `uv sync && uv run python -m pytest tests/ -v` when `uv.lock` exists, else `pytest tests/ -v`; skips dirs without `tests/` | `makefiles/python.mk:106` |
| `build-python` | `uv sync` when `uv.lock` exists, else `pip install -r requirements.txt` | `makefiles/python.mk:134` |
| `clean-python` | removes `__pycache__`, `*.egg-info`, `*.pyc/pyo`, `.pytest_cache/ .mypy_cache/ coverage_html/ .coverage` | `makefiles/python.mk:162` |

## TypeScript module (`typescript.mk`)
`NPM := npm`, `PRETTIER := prettier`, `ESLINT := eslint`, `TSC := typescript`; fallback `TS_DIRS` is `console/frontend` (`makefiles/typescript.mk:6`, `makefiles/typescript.mk:13`).

| Target | Key commands | Defined at |
|---|---|---|
| `install-tools-typescript` | `npm install -g typescript@latest prettier@latest eslint@latest @typescript-eslint/parser @typescript-eslint/eslint-plugin eslint-config-prettier eslint-plugin-import eslint-plugin-prettier` | `makefiles/typescript.mk:37` |
| `check-tools-typescript` | `command -v node/npm/tsc/prettier/eslint`; prints `node/npm/tsc/prettier/eslint --version` | `makefiles/typescript.mk:51` |
| `check-typescript` | `npm ci --legacy-peer-deps`, `prettier --list-different "**/*.{ts,tsx,js,jsx,json,md}"`, `tsc --noEmit --pretty` (non-fatal), `eslint "**/*.{ts,tsx}" --quiet` | `makefiles/typescript.mk:66` |
| `test-typescript` | `npm run test:unit` only when `package.json` contains `"test:unit"` | `makefiles/typescript.mk:97` |
| `build-typescript` | `npm ci --prefer-offline` then `npm run build` when `package.json` has `"build"` | `makefiles/typescript.mk:117` |
| `clean-typescript` | `rm -rf dist/ build/ .next/ out/ coverage/ node_modules/.cache/ .eslintcache .tsbuildinfo` | `makefiles/typescript.mk:145` |

## Git hooks and branches (`git.mk`)
Partially visible: the chunk truncates `makefiles/git.mk` after the generated `branch_help` text (truncation noted, remaining ~4243 characters not analyzed).

| Target | Behavior | Defined at |
|---|---|---|
| `hooks-check-all` | writes `.git/hooks/pre-commit` running `make check`, check-only with no auto-format | `makefiles/git.mk:11` |
| `hooks-commit-msg` | writes `.git/hooks/commit-msg` enforcing `^(build\|chore\|ci\|docs\|feat\|fix\|perf\|refactor\|revert\|style\|test)(\(.+\))?: .{1,50}` | `makefiles/git.mk:30` |
| `hooks-pre-push` | writes `.git/hooks/pre-push` allowing `main`, `develop`, `feature/*`, `bugfix/*`, `hotfix/*`, `design/*`, `doc/*`, `refactor/*`, `test/*` | `makefiles/git.mk:51` |
| `hooks-uninstall` / `hooks-uninstall-pre` / `hooks-uninstall-msg` | remove `pre-commit` / `commit-msg` / `pre-push` files if present | `makefiles/git.mk:74` |
| `hooks-install` | depends on `hooks-check-all hooks-commit-msg hooks-pre-push` | `makefiles/git.mk:115` |
| `create-branch-helpers` | generates `.git/git-branch-helpers.sh` with `new_branch`, `new_feature`, `new_bugfix`, `new_hotfix`, `new_design`, `list_remote_branches`, `branch_help` | `makefiles/git.mk:123` |

Commit regex verbatim (`makefiles/git.mk:36`):

```sh
commit_regex="^(build|chore|ci|docs|feat|fix|perf|refactor|revert|style|test)(\(.+\))?: .{1,50}"
```

Pre-push branch regex verbatim (`makefiles/git.mk:59`):

```sh
if echo "$$current_branch" | grep -qE "^(main|develop|feature/.*|bugfix/.*|hotfix/.*|design/.*|doc/.*|refactor/.*|test/.*)$$"; then
```

**Covers:** `makefiles/check-comments.sh`, `makefiles/comment-check.mk`, `makefiles/common.mk`, `makefiles/core/detection.mk`, `makefiles/core/workflows.mk`, `makefiles/git.mk` (truncated in chunk, tail not covered), `makefiles/go.mk`, `makefiles/java.mk`, `makefiles/localci.toml`, `makefiles/parse_localci.sh`, `makefiles/python.mk`, `makefiles/typescript.mk`
