> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** The repository root holds environment templates, build launchers, docs-site configuration, and release/utility scripts that frame the whole build.
## Key points
- `.env.sample` declares exactly two empty keys, `OPENAI_API_KEY=` and `TAVILY_API_KEY=`, as the template for local secrets (`.env.sample:1-2`).
- `.gitignore` excludes Maven `target/`, IDE state (`.idea/`, `*.iml`, `.classpath`, `.settings`), `.vscode/`, `.DS_Store`, `.env`, and notebook/tooling caches (`.gitignore:2`, `.gitignore:24`, `.gitignore:30`, `.gitignore:49`, `.gitignore:52`, `.gitignore:55`, `.gitignore:59-60`).
- `AGENT.md` maps the repo layout (`langgraph4j-core/`, `langgraph4j-*/`, `langchain4j/` + `spring-ai/`, `samples/`, `how-tos/`, `studio/`, `src/site/`) and mandates Java 17+, additive API-stable changes, and minimal dependencies (`AGENT.md:7-11`, `AGENT.md:23-27`).
- `AGENT.md` standardizes the build loop as `./mvnw -q -DskipTests install`, `./mvnw -q test`, and `./mvnw -q -pl <module> -am test` (`AGENT.md:17-19`).
- `changelog.mustache` renders the changelog per tag with `{{name}}`, `{{tagDate .}}`, and grouped sections for `feat`, `fix`, `refactor`, `test`, `docs`, `build`, and `ci` (`changelog.mustache:10`, `changelog.mustache:12-13`, `changelog.mustache:28-30`).
- `extract-pr-files.sh` copies PR-changed files by `branch`, `target-dir`, and `base-ref` (default `main`), skipping `D*` deletions and resolving `R*|C*` renames via `extra_path` (`extract-pr-files.sh:6`, `extract-pr-files.sh:22-24`, `extract-pr-files.sh:64-72`).
- `mvnw` / `mvnw.cmd` are the Apache Maven Wrapper 3.3.2 launchers that resolve `distributionUrl` from `.mvn/wrapper/maven-wrapper.properties` and bootstrap `MAVEN_HOME` under `~/.m2/wrapper/dists/` (`mvnw:3`, `mvnw:112-114`, `mvnw:142`, `mvnw.cmd:22`, `mvnw.cmd:17`).
- `mkdocs.yml` plus `site-run.sh` and `root-index.html` define the docs site: `site_name: LangGraph4j`, `docs_dir: target/mkdocs`, material theme, `mkdocs-jupyter`/`search`/`tags` plugins, staged saver/integration copies, and a `versions.json` redirect to the `main` version (`mkdocs.yml:1-3`, `mkdocs.yml:36-39`, `site-run.sh:11-21`, `root-index.html:43-60`).
---
## Environment template and ignore rules
`.env.sample` is the complete secrets template (`.env.sample:1-2`):

```
OPENAI_API_KEY=
TAVILY_API_KEY=
```

`.gitignore` combines Maven, IDE, OS, and tooling exclusions (`.gitignore:1-52`):

| Pattern | Purpose |
|---|---|
| `target/` | Maven build output (`.gitignore:2`) |
| `!.mvn/wrapper/maven-wrapper.jar` | Keep wrapper jar exception (`.gitignore:3`) |
| `.idea/`, `*.iws`, `*.iml`, `*.ipr` | IntelliJ IDEA state (`.gitignore:8-11`) |
| `.apt_generated`, `.classpath`, `.factorypath`, `.project`, `.settings`, `.springBeans`, `.sts4-cache` | Eclipse state (`.gitignore:14-20`) |
| `/nbproject/private/`, `/nbbuild/`, `/dist/`, `/nbdist/`, `/.nb-gradle/`, `build/` | NetBeans/Gradle outputs (`.gitignore:23-29`) |
| `.vscode/` | VS Code state (`.gitignore:33`) |
| `.DS_Store`, `.java-version` | macOS/JDK selector (`.gitignore:36-37`) |
| `.env` | Local secrets (`.gitignore:39`) |
| `.cache/`, `.venv/`, `.docsenv/`, `how-tos/log.*` | Jupyter/docs caches (`.gitignore:43-46`) |
| `*.session.sql` | Postgres VSCode plugin sessions (`.gitignore:49`) |

## Agent guidance
`AGENT.md` is the task-focused guide for coding agents working in the repo (`AGENT.md:3`):

```
- `langgraph4j-core/` core runtime + public APIs.
- `langgraph4j-*/` optional modules (savers, integrations, observability, etc.).
- `langchain4j/` + `spring-ai/` adapters and compatibility layers.
- `samples/` runnable examples.
- `how-tos/` Jupyter notebooks (Java kernels via [rapaio-jupyter-kernel](https://github.com/padreati/rapaio-jupyter-kernel)).
- `studio/` UI and related tooling.
- `src/site/` documentation/website assets and site generation glue.
```

Build and test commands are fixed verbatim (`AGENT.md:17-19`):

```
- Build all modules (skip tests): `./mvnw -q -DskipTests install`
- Run unit tests: `./mvnw -q test`
- Run a single module: `./mvnw -q -pl <module> -am test`
```

Conventions require Java 17+ only, additive changes for public API stability, module-local patterns, structured minimal logs, minimized third-party dependencies, and no new non-ASCII content (`AGENT.md:23-27`). Before changing code, agents must scan nearby modules, use `rg`, avoid unrelated files in a dirty worktree, and check BOM/adapter impact for public API edits (`AGENT.md:31-34`). After changing code, they must report tests run, update module README plus `how-tos/` docs for public API changes, and ensure `how-tos/` covers new module-level features (`AGENT.md:38-41`).

## Changelog template and release helpers
`changelog.mustache` generates `# Changelog` with one section per tag (`changelog.mustache:1`, `changelog.mustache:3`):

```
## [{{name}}](https://github.com/bsorrentino/langgraph4j/releases/tag/{{name}}) ({{tagDate .}})
```

Type sections and their guards (verbatim, `changelog.mustache:12-93`):

| Section heading | Guard |
|---|---|
| `### Features` | `{{#ifContainsType commits type='feat'}}` |
| `### Bug Fixes` | `{{#ifContainsType commits type='fix'}}` |
| `### Refactor` | `{{#ifContainsType commits type='refactor'}}` |
| `### Test` | `{{#ifContainsType commits type='test'}}` |
| `### Documentation` | `{{#ifContainsType commits type='docs'}}` |
| `### ALM` | `{{#ifContainsType commits type='build'}}` |
| `### Continuous Integration` | `{{#ifContainsType commits type='ci'}}` |

Each entry renders scope, description, short/long hashes, and body items, e.g. for features (`changelog.mustache:15-17`):

```
* {{#eachCommitScope .}} **{{.}}** {{/eachCommitScope}} {{{commitDescription .}}} ([{{hash}}](https://github.com/bsorrentino/langgraph4j/commit/{{hashFull}}))
```

`hotfix-changelog.sh` regenerates `CHANGELOG.md` through a `git flow hotfix` cycle (`hotfix-changelog.sh:4-11`):

```bash
git flow hotfix start changelog
git-changelog-command-line -of CHANGELOG.md
git commit -m'docs: update changelog' -a
git flow hotfix finish changelog -n -m"changelog hotfix merge"
```

`set-version.sh` takes the new version as `$1` (or prompts via `read -p "Please enter an argument: "`) into `ver`, runs `mvn versions:set -DnewVersion=$ver`, then commits on `Y`/empty or reverts (`set-version.sh:5-10`, `set-version.sh:13`, `set-version.sh:18-24`).

`gpg-setup.sh` imports a base64-encoded key for signing: it decodes `$GPG_KEY_BASE64` to `gpg.asc` and imports with `${GPG_PASSPHRASE}` via `--passphrase-fd 0`, then lists keys with `gpg -k` (`gpg-setup.sh:7-9`):

```bash
printf "$GPG_KEY_BASE64" | base64 --decode > gpg.asc
echo ${GPG_PASSPHRASE} | gpg --batch --yes --passphrase-fd 0 --import gpg.asc
gpg -k
```

## PR file extraction
`extract-pr-files.sh` copies files changed by a PR branch into another folder while preserving source paths (`extract-pr-files.sh:8`). Its CLI contract (`extract-pr-files.sh:6`, `extract-pr-files.sh:10-24`):

```
Usage:
  ./extract-pr-files.sh [branch] [target-dir] [base-ref]
```

| Parameter | Meaning |
|---|---|
| `branch` (`${1}`) | Branch containing the PR changes (`extract-pr-files.sh:12`, `extract-pr-files.sh:22`) |
| `target-dir` (`${2}`) | Destination root folder (`extract-pr-files.sh:13`, `extract-pr-files.sh:23`) |
| `base-ref` (`${3:-main}`) | Base branch/ref for the PR diff, default `main` (`extract-pr-files.sh:14`, `extract-pr-files.sh:24`) |

Behavior: requires a git work tree, verifies both `branch` and `base_ref` with `git rev-parse --verify --quiet "$ref^{commit}"`, resolves `repo_root` via `git rev-parse --show-toplevel` and `merge_base` via `git merge-base`, then iterates `git diff --name-status "$merge_base..$branch"` (`extract-pr-files.sh:31-47`). Status handling skips `D*` deletions, uses `extra_path` as `src_path` for `R*|C*` renames/copies, and materializes each file with `git show "$branch:$src_path" > "$dest_path"`, ending with `Done. Copied $copied file(s), skipped $skipped deleted file(s).` (`extract-pr-files.sh:59-90`).

## Maven wrapper launchers
`mvnw` (sh, 260 lines) and `mvnw.cmd` (batch+PowerShell, 150 lines) are the Apache Maven Wrapper startup scripts, version 3.3.2 (`mvnw:22`, `mvnw.cmd:22`).

`mvnw` optional environment variables (`mvnw:26-30`):

| Variable | Meaning |
|---|---|
| `JAVA_HOME` | JDK home dir, required when downloading Maven via java source |
| `MVNW_REPOURL` | Repo URL base for downloading the Maven distribution |
| `MVNW_USERNAME` / `MVNW_PASSWORD` | User and password for downloading Maven |
| `MVNW_VERBOSE` | `true` enables verbose log; `debug` traces the `mvnw` script |

`mvnw.cmd` documents `MVNW_REPOURL`, `MVNW_USERNAME`/`MVNW_PASSWORD`, and `MVNW_VERBOSE` with the same download-auth/verbosity roles (`mvnw.cmd:25-27`). `mvnw` parses `distributionUrl` and optional `distributionSha256Sum` from `${0%/*}/.mvn/wrapper/maven-wrapper.properties`, rewrites `maven-mvnd-*` URLs per platform (`windows-amd64`, `darwin-amd64`, `darwin-aarch64`, `linux-amd64`), computes `MAVEN_HOME` under `${HOME}/.m2` (or `$MAVEN_USER_HOME`) at `wrapper/dists/<name>/<hash>`, downloads with `wget`/`curl`/Java fallback, validates SHA-256 when configured, unzips, and `exec`s `$MAVEN_HOME/bin/$MVN_CMD` (`mvnw:108-144`, `mvnw:186-255`). `mvnw.cmd` mirrors this on Windows via PowerShell: reads `distributionUrl` from `.mvn/wrapper/maven-wrapper.properties`, maps `maven-mvnd-*` to `mvnd.cmd` + `-windows-amd64.zip`, hashes the URL with MD5 for `MAVEN_HOME`, downloads with `System.Net.WebClient` over TLS 1.2, validates `distributionSha256Sum` with `Get-FileHash`, and expands with `Expand-Archive` (`mvnw.cmd:53-86`).

## Docs site build
`mkdocs.yml` sets `site_name: LangGraph4j`, `docs_dir: target/mkdocs`, `site_dir: target/sitedocs`, and `repo_url: https://github.com/bsorrentino/langgraph4j` (`mkdocs.yml:1-4`). The `material` theme toggles light (`default`, `primary: indigo`, `accent: indigo`) vs. dark (`slate`) palettes with `logo: images/langgraph4j-icon.png` and features `navigation.tabs`, `navigation.sections`, `navigation.top`, `toc.integrate`, `search.suggest`, and `search.highlight` (`mkdocs.yml:5-33`). Plugins are `mkdocs-jupyter`, `search`, and `tags`, with `version.provider: mike`; Markdown extensions are `attr_list`, `admonition`, and `pymdownx.superfences` with a custom `mermaid` fence of class `mermaid` (`mkdocs.yml:34-46`). The `nav` maps Home (Overview, What's new in 1.9, Getting Started, AI Integrations, AG UI, Studio, how-to notebooks, release notes), Tutorial (core library, hooks, parallel branch, streaming, subgraphs, cancellation, per-database checkpoint savers), Features, Examples, a second how-to list, References, and JavaDoc (`mkdocs.yml:48-118`).

`site-run.sh` stages and serves the site (`site-run.sh:3`, `site-run.sh:61-65`):

```bash
mvn site:site site:stage -T1 -o
cp -r src/site/mkdocs target/mkdocs
cp how-tos/*.ipynb target/mkdocs/how-tos
cp -r target/staging/apidocs target/mkdocs/apidocs
source .docsenv/bin/activate
mkdocs build
mkdocs serve
```

It `rsync`s only `README.md`/`SAVER*.md` for the Postgres, SQLite, MySQL, and Oracle savers into `target/mkdocs/core/<db>-saver/`, plus Spring AI, LangChain4j, and AG-UI READMEs into their `target/mkdocs/integrations|ag-ui/` slots (`site-run.sh:12-59`).

`root-index.html` renders a centered `LangGraph4j` splash with light/dark `--bg-color`/`--text-color` and, on `DOMContentLoaded`, fetches `./versions.json`, finds the entry where `v.version === "main"` or `v.aliases` includes `main`, and redirects with `window.location.replace(`./${mainVersion.version}/`)` (`root-index.html:1-13`, `root-index.html:37-60`).

## Security and publish settings
`SECURITY.md` supports `1.8.x` with `:white_check_mark:` and marks `< 1.8` as `:x:` unsupported (`SECURITY.md:9-11`):

| Version | Supported |
|---|---|
| `1.8.x` | :white_check_mark: |
| `< 1.8` | :x: |

Vulnerabilities are reported by creating a repository issue, or for critical issues via the GitHub Security Advisory feature or direct email to the project owner, with a 48-hour review/update target (`SECURITY.md:15-19`).

`settings-template.xml` defines a `dev` profile (active by default) with `release.repo.id: central-portal` at `https://central.sonatype.com/`, `snapshot.repo.id: central-portal-snapshots` at `https://central.sonatype.com/repository/maven-snapshots/`, and repositories `central-portal`, `spring-snapshots` (`https://repo.spring.io/snapshot`), and `central-portal-snapshots` (`settings-template.xml:22-43`). Servers use `sonatype-central` with username `R4ncrpkA` plus `${env.OSS_SONATYPE_TOKEN}`, and `github` with username `bsorrentino` plus `${env.GITHUB_TOKEN}` (`settings-template.xml:4-16`).

**Covers:** `.env.sample`, `.gitignore`, `AGENT.md`, `changelog.mustache`, `extract-pr-files.sh`, `gpg-setup.sh`, `hotfix-changelog.sh`, `mkdocs.yml`, `mvnw`, `mvnw.cmd`, `root-index.html`, `SECURITY.md`, `set-version.sh`, `settings-template.xml`, `site-run.sh`
