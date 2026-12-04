> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component is the repo's CI/CD automation layer — four GitHub Actions workflows that build, analyze, test, and release the backend, UI, and Maven artifacts.
## Key points
- Defines 4 workflow files under `.github/workflows/` and nothing else (no issue templates or other automation in this chunk) (`.github/workflows/build.yml:1`, `.github/workflows/release.yml:1`).
- `build.yml` ("SonarCloud") runs `Build and analyze` on `ubuntu-latest` for `push: branches: [main]` and `pull_request: types: [opened, synchronize, reopened]` (`.github/workflows/build.yml:1-8`).
- `build.yml` sets up JDK 17 (`temurin`), disables shallow clones (`fetch-depth: 0`), and caches `~/.sonar/cache` and `~/.m2` keyed on `runner.os` and `hashFiles('**/pom.xml')` (`.github/workflows/build.yml:13-28`).
- `build.yml` branches on `SONAR_TOKEN`: plain `mvn -B clean javadoc:javadoc clean verify -P coverage` when empty, versus `mvn -B clean javadoc:javadoc verify org.sonarsource.scanner.maven:sonar-maven-plugin:sonar -P coverage -Dsonar.projectKey=weibocom_rill-flow` with `GITHUB_TOKEN` + `SONAR_TOKEN` when set, then uploads coverage via `codecov/codecov-action@v3` (`.github/workflows/build.yml:33-48`).
- `deploy-run-test.yml` ("Docker Deploy and Test") runs internal `mvn test`, installs `docker-compose`, brings up `cd docker; docker-compose up -d`, then runs `mvn verify -pl rill-flow-test -DskipITs=false -Dapi.url=http://localhost:8080` (`.github/workflows/deploy-run-test.yml:23-37`).
- `release.yml` and `release-ui.yml` trigger on `push: branches: [main]` with `paths-ignore: ['*.md', 'docs/**', 'executors/**']` plus `workflow_dispatch` inputs `releaseVersion` / `developmentVersion`, compute `auto_release` from those inputs, and multi-arch (`linux/amd64,linux/arm64`) build-push versioned `latest` / `latest,<version>` Docker tags (`.github/workflows/release.yml:1-10`, `.github/workflows/release-ui.yml:1-10`, `.github/workflows/release.yml:44-53`).
- `release.yml` publishes Java artifacts with `mvn -P release` either as plain `clean deploy` (default) or `release:prepare release:perform -DreleaseVersion=... -DdevelopmentVersion=... -DscmCommentPrefix="[skip ci]"` when `auto_release == 'true'`, using Maven Central `central` server credentials and GPG signing (`.github/workflows/release.yml:29-56`).
---
## Build and analysis (`build.yml`)
Triggers and runner:

| Setting | Value |
|---|---|
| `name` | `SonarCloud` |
| `on.push.branches` | `main` |
| `on.pull_request.types` | `opened, synchronize, reopened` |
| `jobs.build.runs-on` | `ubuntu-latest` |

Verbatim setup steps:
```yaml
- uses: actions/checkout@v3
  with:
    fetch-depth: 0  # Shallow clones should be disabled for a better relevancy of analysis
- name: Set up JDK 17
  uses: actions/setup-java@v3
  with:
    java-version: 17
    distribution: 'temurin' # Alternative distribution options are available.
- name: Cache SonarCloud packages
  uses: actions/cache@v3
  with:
    path: ~/.sonar/cache
    key: ${{ runner.os }}-sonar
    restore-keys: ${{ runner.os }}-sonar
- name: Cache Maven packages
  uses: actions/cache@v3
  with:
    path: ~/.m2
    key: ${{ runner.os }}-m2-${{ hashFiles('**/pom.xml') }}
    restore-keys: ${{ runner.os }}-m2
```
Conditional analysis steps (`.github/workflows/build.yml:33-44`):
```yaml
- name: Build and analyze
  env:
    SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
  run: mvn -B clean javadoc:javadoc clean verify  -P coverage
  if: env.SONAR_TOKEN == ''
- name: Build and analyze with sonar
  env:
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
    SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
  run: mvn -B clean javadoc:javadoc verify org.sonarsource.scanner.maven:sonar-maven-plugin:sonar -P coverage  -Dsonar.projectKey=weibocom_rill-flow
  if: env.SONAR_TOKEN != ''
- name: Upload coverage reports to Codecov
  uses: codecov/codecov-action@v3
  env:
    CODECOV_TOKEN: ${{ secrets.CODECOV_TOKEN }}
```

## Docker deploy and test (`deploy-run-test.yml`)
Sequence on `ubuntu-latest` with full checkout (`fetch-depth: 0`) and JDK 17 `temurin` (`.github/workflows/deploy-run-test.yml:1-21`):

| Step | `run` |
|---|---|
| Run Internal Test | `mvn test && echo "Maven Run Internal Test succeeded" \|\| { echo "Run Internal Test failed."; exit 1; }` |
| Install Docker Compose | `curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose` + `chmod +x` |
| Deploy with Docker Compose | `cd docker; docker-compose up -d` |
| Run API Test | `mvn verify -pl rill-flow-test -DskipITs=false -Dapi.url=http://localhost:8080` |

## UI release (`release-ui.yml`)
Trigger block (`.github/workflows/release-ui.yml:1-20`):
```yaml
name: Release Rill Flow UI
on:
  push:
    branches:
      - main
    paths-ignore:
      - '*.md'
      - 'docs/**'
      - 'executors/**'
  workflow_dispatch:
    inputs:
      releaseVersion:
        description: "Define the release version"
        required: true
        default: ""
      developmentVersion:
        description: "Define the snapshot version"
        required: true
        default: ""
```
Behavior: checks out with `token: ${{secrets.RELEASE_TOKEN}}`, configures `actions@github.com` git user, sets `auto_release=true` only when both `releaseVersion` and `developmentVersion` inputs are non-empty, then QEMU + Buildx setup, Docker Hub login (`DOCKERHUB_USERNAME` / `DOCKERHUB_TOKEN`), and `docker/build-push-action@v5` with `context: .`, `file: ./rill-flow-ui/Dockerfile`, `platforms: linux/amd64,linux/arm64`, `push: true` (`.github/workflows/release-ui.yml:27-60`):
```yaml
tags: ${{ github.event.inputs.releaseVersion != '' && format('weibocom/rill-flow-ui:latest,weibocom/rill-flow-ui:{0}',github.event.inputs.releaseVersion) || 'weibocom/rill-flow-ui:latest' }}
```

## Backend and Maven Central release (`release.yml`)
Same push/`workflow_dispatch` trigger shape as the UI workflow, ignoring `*.md`, `docs/**`, `executors/**` (`.github/workflows/release.yml:1-19`). Java setup uses `actions/setup-java@v4` with `distribution: 'temurin'`, `java-version: 17`, `server-id: central`, `cache: 'maven'`, `server-username: MAVEN_USERNAME`, `server-password: MAVEN_CENTRAL_TOKEN`, `gpg-passphrase: MAVEN_GPG_PASSPHRASE`, `gpg-private-key: ${{ secrets.MAVEN_GPG_PRIVATE_KEY }}` (`.github/workflows/release.yml:29-39`).
Two mutually exclusive Maven paths gated on `auto_release` (`.github/workflows/release.yml:53-76`):

| `if` | Command |
|---|---|
| `env.auto_release != 'true'` | `mvn -P release -B clean deploy -Dgpg.passphrase=${{ secrets.MAVEN_GPG_PASSPHRASE }}` (env: `MAVEN_USERNAME`, `MAVEN_CENTRAL_TOKEN`, `MAVEN_GPG_PASSPHRASE`) |
| `env.auto_release == 'true'` | `mvn -P release -B clean release:prepare release:perform -Dgpg.passphrase=... -DreleaseVersion=${{ github.event.inputs.releaseVersion }} -DdevelopmentVersion=${{ github.event.inputs.developmentVersion }} -DscmCommentPrefix="[skip ci]"` (env adds `AUTO_RELEASE_AFTER_CLOSE: true`) |

Backend image push mirrors the UI flow with `file: ./docker/Dockerfile` (`.github/workflows/release.yml:77-94`):
```yaml
tags: ${{ github.event.inputs.releaseVersion != '' && format('weibocom/rill-flow:latest,weibocom/rill-flow:{0}',github.event.inputs.releaseVersion) || 'weibocom/rill-flow:latest' }}
```

**Covers:** `.github/workflows/build.yml`, `.github/workflows/deploy-run-test.yml`, `.github/workflows/release-ui.yml`, `.github/workflows/release.yml`
