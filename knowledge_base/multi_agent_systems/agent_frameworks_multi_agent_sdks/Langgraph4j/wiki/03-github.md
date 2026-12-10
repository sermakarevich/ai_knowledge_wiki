> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component defines funding metadata and all GitHub Actions automation for secret scanning, lint/build/test, documentation publishing, GitHub Pages deployment, and Maven snapshot/release publishing.
## Key points
- The component consists of exactly 6 source files: `.github/FUNDING.yml` plus 5 workflows under `.github/workflows/` (`03-github.md:5`).
- `.github/FUNDING.yml` sets `github: bsorrentino` and leaves `patreon`, `open_collective`, `ko_fi`, `tidelift`, `community_bridge`, `liberapay`, `issuehunt`, and `otechie` commented/empty (`.github/FUNDING.yml:3-10`).
- `.github/workflows/baseline-ci.yml` triggers only on `workflow_dispatch` with `permissions: contents: read`, and defines two jobs `secret-scan` and `quality` (`.github/workflows/baseline-ci.yml:6-12`).
- The `secret-scan` job runs `gitleaks/gitleaks-action@v2` with `GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}` after `actions/checkout@v4` with `fetch-depth: 0` (`.github/workflows/baseline-ci.yml:13-25`).
- The `quality` job conditionally sets up Node 20, Python 3.11, Java 17 (`temurin`), and Go 1.22 via `hashFiles(...)` guards, then runs Lint, Build, and Test shell steps that auto-detect `package.json`, `requirements.txt`/`pyproject.toml`, `go.mod`, and `pom.xml` (`.github/workflows/baseline-ci.yml:33-160`).
- `.github/workflows/deploy-docs.yml` (manual trigger, `contents: write`) builds a Maven site, stages MkDocs content, and uses `mike deploy` with tag-derived `major.minor`, `dev`, or branch-name versions plus a custom root `index.html` overwrite (`.github/workflows/deploy-docs.yml:10-96`).
- `.github/workflows/deploy-snapshot.yaml` (push to `develop` on `**/pom.xml` plus manual dispatch) and `.github/workflows/deploy.yaml` (manual dispatch plus `release: types: [created]`) both publish Maven artifacts via `central-publishing:publish`, with a second `deploy-javelit` job on JDK 22 for the `-pl javelit` module (`.github/workflows/deploy-snapshot.yaml:1-76`, `.github/workflows/deploy.yaml:1-72`).
---
## FUNDING.yml
Funding platform mapping (`.github/FUNDING.yml:1-12`):

```
github: bsorrentino
patreon: # Replace with a single Patreon username
open_collective: # Replace with a single Open Collective username
ko_fi: # Replace with a single Ko-fi username
tidelift: # Replace with a single Tidelift platform-name/package-name e.g., npm/babel
community_bridge: # Replace with a single Community Bridge project-name e.g., cloud-foundry
liberapay: # Replace with a single Liberapay username
issuehunt: # Replace with a single IssueHunt username
otechie: # Replace with a single Otechie username
```

| Key | Value | Meaning |
|---|---|---|
| `github` | `bsorrentino` | Only populated funding target (`.github/FUNDING.yml:3`) |
| `patreon` | *(empty)* | Unconfigured (`.github/FUNDING.yml:4`) |
| `open_collective` | *(empty)* | Unconfigured (`.github/FUNDING.yml:5`) |
| `ko_fi` | *(empty)* | Unconfigured (`.github/FUNDING.yml:6`) |
| `tidelift` | *(empty)* | Unconfigured (`.github/FUNDING.yml:7`) |
| `community_bridge` | *(empty)* | Unconfigured (`.github/FUNDING.yml:8`) |
| `liberapay` | *(empty)* | Unconfigured (`.github/FUNDING.yml:9`) |
| `issuehunt` | *(empty)* | Unconfigured (`.github/FUNDING.yml:10`) |
| `otechie` | *(empty)* | Unconfigured (`.github/FUNDING.yml:11`) |

## workflows/baseline-ci.yml
Trigger and permissions — push/pull_request are commented out so only manual dispatch fires (`.github/workflows/baseline-ci.yml:3-9`):

```
on:
  # push:
  # pull_request:
  workflow_dispatch:
permissions:
  contents: read
jobs:
  secret-scan:
    name: Secret Scan
    runs-on: ubuntu-latest
```

Secret-scan steps (`.github/workflows/baseline-ci.yml:15-25`):

```
- name: Checkout
  uses: actions/checkout@v4
  with:
    fetch-depth: 0
- name: Gitleaks
  uses: gitleaks/gitleaks-action@v2
  env:
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

Quality toolchain setup with conditional guards (`.github/workflows/baseline-ci.yml:33-56`):

```
- name: Setup Node
  if: ${{ hashFiles('**/package.json') != '' }}
  uses: actions/setup-node@v4
  with:
    node-version: '20'
- name: Setup Python
  if: ${{ hashFiles('**/requirements.txt', '**/pyproject.toml') != '' }}
  uses: actions/setup-python@v5
  with:
    python-version: '3.11'
- name: Setup Java
  if: ${{ hashFiles('**/pom.xml', '**/build.gradle', '**/build.gradle.kts') != '' }}
  uses: actions/setup-java@v4
  with:
    distribution: temurin
    java-version: '17'
- name: Setup Go
  if: ${{ hashFiles('**/go.mod') != '' }}
  uses: actions/setup-go@v5
  with:
    go-version: '1.22'
```

| Step | Detector file(s) | Command |
|---|---|---|
| Lint | `package.json` | `npm ci \|\| npm install`, `npm run lint --if-present` (`.github/workflows/baseline-ci.yml:64-67`) |
| Lint | `requirements.txt` / `pyproject.toml` | `pip install ruff`, `ruff check . \|\| true` (`.github/workflows/baseline-ci.yml:70-77`) |
| Lint | `go.mod` | `gofmt -l .`, fail if output non-empty (`.github/workflows/baseline-ci.yml:79-85`) |
| Lint | `pom.xml` | `./mvnw -B -ntp -DskipTests validate` or `mvn -B -ntp -DskipTests validate` (`.github/workflows/baseline-ci.yml:88-91`) |
| Build | `package.json` | `npm run build --if-present` (`.github/workflows/baseline-ci.yml:104-107`) |
| Build | `requirements.txt` / `pyproject.toml` | `python -m compileall -q .` (`.github/workflows/baseline-ci.yml:109-112`) |
| Build | `go.mod` | `go build ./...` (`.github/workflows/baseline-ci.yml:114-117`) |
| Build | `pom.xml` | `./mvnw -B -ntp -DskipTests package` or `mvn -B -ntp -DskipTests package` (`.github/workflows/baseline-ci.yml:119-122`) |
| Test | `package.json` | `npm test --if-present` (`.github/workflows/baseline-ci.yml:133-136`) |
| Test | `requirements.txt` / `pyproject.toml` | `pytest -q` if `tests/` or `test/` exists, else `python -m unittest discover -v` (`.github/workflows/baseline-ci.yml:138-146`) |
| Test | `go.mod` | `go test ./...` (`.github/workflows/baseline-ci.yml:148-151`) |
| Test | `pom.xml` | `./mvnw -B -ntp test` or `mvn -B -ntp test` (`.github/workflows/baseline-ci.yml:153-156`) |

Each of Lint, Build, and Test tracks `ran=0/1` and echoes `No <phase> target detected, skip.` when nothing matched (`.github/workflows/baseline-ci.yml:93-95`, `.github/workflows/baseline-ci.yml:124-126`, `.github/workflows/baseline-ci.yml:158-160`).

## workflows/deploy-docs.yml
Manual-only multi-version docs deploy (`.github/workflows/deploy-docs.yml:1-17`):

```
name: Deploy Documentation
on:
#  push:
#     branches:
#       - develop
#     tags:
#       - 'v*'
  workflow_dispatch:
permissions:
  contents: write
jobs:
  deploy:
    name: Deploy Multi-Version Docs
    runs-on: ubuntu-latest
```

Build and content staging (`.github/workflows/deploy-docs.yml:20-42`):

```
- name: Checkout Code
  uses: actions/checkout@v5
  with:
    fetch-depth: 0 # Required by mike to access the gh-pages history
- name: Set up Java
  uses: actions/setup-java@v5
  with:
    java-version: '17'
    distribution: 'temurin'
    cache: maven
- name: Build Maven Site
  run: |
    mvn site:site site:stage -T1
- name: Prepare MkDocs content
  run: |
    cp -r src/site/mkdocs target/mkdocs
    cp how-tos/*.ipynb target/mkdocs/how-tos
    cp -r target/staging/apidocs target/mkdocs/apidocs
    rsync -avm --include='*/' --include='README.md' --exclude='*' spring-ai/ target/mkdocs/integrations/spring-ai/
```

Python/docs toolchain and `gh-pages` handling (`.github/workflows/deploy-docs.yml:44-64`):

```
- name: Set up Python
  uses: actions/setup-python@v6
  with:
    python-version: '3.x'
- name: Install Dependencies
  run: |
    python -m pip install --upgrade pip
    pip install mkdocs-material mkdocs-jupyter mike
- name: Configure Git Credentials
  run: |
    git config --global user.name "github-actions[bot]"
    git config --global user.email "github-actions[bot]@users.noreply.github.com"
- name: Fetch gh-pages branch
  run: |
    git fetch origin gh-pages --depth=1 || true
```

Version selection via `mike` (`.github/workflows/deploy-docs.yml:66-80`):

```
if [[ "${{ github.ref_type }}" == "tag" ]]; then
  TAG_NAME="${{ github.ref_name }}"
  VERSION_FULL="${TAG_NAME#v}"
  VERSION_NAME=$(echo "$VERSION_FULL" | cut -d. -f1,2)
  mike deploy --push --update-aliases "$VERSION_NAME" latest
  mike set-default --push latest
elif [[ "${{ github.ref_name }}" == "develop" ]]; then
  mike deploy --push dev
else
  mike deploy --push "${{ github.ref_name }}"
fi
```

| Ref condition | `mike` command | Effect |
|---|---|---|
| tag (e.g. `v1.0.5`) | `mike deploy --push --update-aliases "$VERSION_NAME" latest` then `mike set-default --push latest` | Deploys `major.minor` (e.g. `1.0`) and refreshes `latest` alias as default (`.github/workflows/deploy-docs.yml:67-74`) |
| `develop` branch | `mike deploy --push dev` | Deploys development version `dev` (`.github/workflows/deploy-docs.yml:75-77`) |
| other / manual dispatch | `mike deploy --push "${{ github.ref_name }}"` | Deploys branch-name version (`.github/workflows/deploy-docs.yml:78-80`) |

Root landing-page overwrite clones `gh-pages`, copies `root-index.html` to `index.html`, commits with `Deploy custom root version selector landing page [skip ci]`, and pushes (`.github/workflows/deploy-docs.yml:82-96`).

## workflows/deploy-site.yml
Single-version GitHub Pages deploy, manual trigger only (`.github/workflows/deploy-site.yml:1-12`):

```
name: Deploy Site to GitHub Pages
on:
#  push:
#    branches: [ main ]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
```

Build job stages MkDocs plus per-saver and integration READMEs (`.github/workflows/deploy-site.yml:33-52`):

```
- name: Build Maven Site
  run: |
    mvn site:site site:stage -T1
- name: Prepare MkDocs content
  run: |
    cp -r src/site/mkdocs target/mkdocs
    cp how-tos/*.ipynb target/mkdocs/how-tos
    cp -r target/staging/apidocs target/mkdocs/apidocs
    rsync -avm --include='*/' --include='README.md' --include='SAVER*.md' --exclude='*' langgraph4j-mysql-saver/ target/mkdocs/core/mysql-saver/
    rsync -avm --include='*/' --include='README.md' --include='SAVER*.md' --exclude='*' langgraph4j-postgres-saver/ target/mkdocs/core/postgres-saver/
    rsync -avm --include='*/' --include='README.md' --include='SAVER*.md' --exclude='*' langgraph4j-sqlite-saver/ target/mkdocs/core/sqlite-saver/
    rsync -avm --include='*/' --include='README.md' --include='SAVER*.md' --exclude='*' langgraph4j-oracle-saver/ target/mkdocs/core/oracle-saver/
    rsync -avm --include='*/' --include='README.md' --exclude='*' spring-ai/ target/mkdocs/integrations/spring-ai/
    rsync -avm --include='*/' --include='README.md' --exclude='*' langchain4j/ target/mkdocs/integrations/langchain4j/
    rsync -avm --include='*/' --include='README.md' --exclude='*' ag-ui/ target/mkdocs/ag-ui/
```

| Step | Tool / action | Detail |
|---|---|---|
| Set up Python | `actions/setup-python@v5`, `python-version: '3.x'` | Python for MkDocs (`.github/workflows/deploy-site.yml:21-24`) |
| Set up Java | `actions/setup-java@v4`, `java-version: '17'`, `distribution: 'temurin'`, `cache: maven` | Java for Maven site (`.github/workflows/deploy-site.yml:26-31`) |
| Install Python deps | `pip install mkdocs mkdocs-jupyter mkdocs-material` | Docs renderer stack (`.github/workflows/deploy-site.yml:33-38`) |
| Build MkDocs site | `mkdocs build` | Static site build (`.github/workflows/deploy-site.yml:65-66`) |
| Setup Pages | `actions/configure-pages@v4` | Pages environment prep (`.github/workflows/deploy-site.yml:68-69`) |
| Upload artifact | `actions/upload-pages-artifact@v3`, `path: 'target/sitedocs'` | Publishes MkDocs output dir (`.github/workflows/deploy-site.yml:71-75`) |

The `deploy` job runs on `ubuntu-latest`, `needs: build`, uses environment `github-pages` with `url: ${{ steps.deployment.outputs.page_url }}`, and runs `actions/deploy-pages@v4` as step `deployment` (`.github/workflows/deploy-site.yml:77-86`).

## workflows/deploy-snapshot.yaml and deploy.yaml
Snapshot trigger — manual plus `develop` pushes touching `pom.xml` (`.github/workflows/deploy-snapshot.yaml:3-9`):

```
on:
  workflow_dispatch:
  push:
    branches:
      - develop
    paths:
      - '**/pom.xml'
```

Release trigger — manual plus created releases (`.github/workflows/deploy.yaml:3-6`):

```
on:
  workflow_dispatch:
  release:
    types: [created]
```

| Workflow | Checkout ref | JDK | GPG | Publish command |
|---|---|---|---|---|
| `deploy-snapshot.yaml` `deploy` | `actions/checkout@v6`, `ref: develop` (`.github/workflows/deploy-snapshot.yaml:15-17`) | JDK 17, `liberica` (`.github/workflows/deploy-snapshot.yaml:18-23`) | none | `mvn -B clean source:jar javadoc:jar install central-publishing:publish --file pom.xml -s settings-template.xml`, gated on `steps.check-snapshot.outputs.is_snapshot == 'true'`, env `GITHUB_TOKEN` + `OSS_SONATYPE_TOKEN` (`.github/workflows/deploy-snapshot.yaml:24-38`) |
| `deploy-snapshot.yaml` `deploy-javelit` (`needs: deploy`) | `ref: develop` (`.github/workflows/deploy-snapshot.yaml:51-53`) | JDK 22, `liberica` (`.github/workflows/deploy-snapshot.yaml:54-59`) | none | Same publish with `-pl javelit` (`.github/workflows/deploy-snapshot.yaml:68-73`) |
| `deploy.yaml` `deploy` | `ref: main` (`.github/workflows/deploy.yaml:11-13`) | JDK 17, `liberica` (`.github/workflows/deploy.yaml:19-24`) | `./gpg-setup.sh` with `GPG_KEY_BASE64` + `GPG_PASSPHRASE` (`.github/workflows/deploy.yaml:14-18`) | `mvn -B -Prelease source:jar javadoc:jar install central-publishing:publish --file pom.xml -s settings-template.xml -Dgpg.passphrase=${{ secrets.GPG_PASSPHRASE }}` (`.github/workflows/deploy.yaml:25-29`) |
| `deploy.yaml` `deploy-javelit` (`needs: deploy`) | `ref: main` (`.github/workflows/deploy.yaml:43-45`) | JDK 22, `liberica` (`.github/workflows/deploy.yaml:51-55`) | Same `./gpg-setup.sh` (`.github/workflows/deploy.yaml:46-50`) | Same release publish with `-pl javelit` (`.github/workflows/deploy.yaml:56-61`) |

Snapshot gating in both `deploy-snapshot.yaml` jobs evaluates `project.version` and writes `is_snapshot=true/false` to `$GITHUB_OUTPUT` (`.github/workflows/deploy-snapshot.yaml:24-32`, `.github/workflows/deploy-snapshot.yaml:60-67`):

```
VERSION=$(mvn help:evaluate -Dexpression=project.version -q -DforceStdout)
if [[ $VERSION == *"-SNAPSHOT" ]]; then
  echo "is_snapshot=true" >> $GITHUB_OUTPUT
else
  echo "is_snapshot=false" >> $GITHUB_OUTPUT
fi
```

Both workflows upload `**/target/**` via `actions/upload-artifact@v7` with `if: always()` — snapshot as `all-targets`, release as `deploy-targets` / `deploy-javelit-targets` with `if-no-files-found: warn` and `retention-days: 1` on release (`.github/workflows/deploy-snapshot.yaml:39-44`, `.github/workflows/deploy.yaml:30-37`, `.github/workflows/deploy.yaml:62-69`).

**Covers:** `.github/FUNDING.yml`, `.github/workflows/baseline-ci.yml`, `.github/workflows/deploy-docs.yml`, `.github/workflows/deploy-site.yml`, `.github/workflows/deploy-snapshot.yaml`, `.github/workflows/deploy.yaml`
