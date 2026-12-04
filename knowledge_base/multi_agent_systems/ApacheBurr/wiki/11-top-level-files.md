> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** Root-level governance, licensing, ignore, redirect, formatting, and contribution files define the repo's ASF identity, build hygiene, and contributor workflow rather than runtime behavior.
## Key points
- `.asf.yaml` declares the GitHub project identity, homepage, topics, branch protection, and ASF notification routing (`.asf.yaml:20-22`, `.asf.yaml:60-76`).
- `.gitignore` (208 lines) excludes Python artifacts, virtualenvs, coverage, IDE state, build output, and deployment/UI-generated paths (`.gitignore:19-22`, `.gitignore:146-152`, `.gitignore:186-196`).
- `.htaccess` 301-redirects legacy Sphinx root paths and static indexes under `/docs/` after the landing-page migration (`.htaccess:19-21`, `.htaccess:24-30`).
- `.pre-commit-config.yaml` pins black/isort/flake8 plus frontend lint and ASF-header checks, with explicit `burr/examples` symlink exclusions (`.pre-commit-config.yaml:5-9`, `.pre-commit-config.yaml:17-25`).
- `.rat-excludes` lists RAT 0.17+ glob excludes for generated, binary, third-party, and non-commentable files, including wheel metadata and tracking-UI bundles (`.rat-excludes:1-9`, `.rat-excludes:80-96`).
- `.style.yapf` pins Google-based formatting with `COLUMN_LIMIT = 100` and bracket/dict/argument splitting rules (`.style.yapf:19-22`, `.style.yapf:24-41`).
- `CONTRIBUTING.rst`, `DISCLAIMER`, `LICENSE-sdist`/`LICENSE-wheel`, and `NOTICE` carry the contribution workflow, incubator status, Apache-2.0 terms with MIT attribution, and copyright notice (`CONTRIBUTING.rst:47-55`, `DISCLAIMER:1-11`, `NOTICE:1-6`).
---
## ASF project metadata (`.asf.yaml`)
Verbatim identity block (`.asf.yaml:20-22`):
```yaml
github:
  description: "Build applications that make decisions (chatbots, agents, simulations, etc...). Monitor, trace, persist, and execute on your own infrastructure."
  homepage: https://burr.apache.org/
```
Feature and merge-button flags (`.asf.yaml:45-59`):
| Setting | Value |
|---|---|
| `wiki` / `issues` / `projects` / `discussions` | `true` |
| `enabled_merge_buttons.squash` | `true` |
| `enabled_merge_buttons.merge` | `false` |
| `enabled_merge_buttons.rebase` | `true` |
| `protected_tags` | `v*.*.*` |
| `dependabot_alerts` / `dependabot_updates` | `true` |
Required check and review policy (`.asf.yaml:60-76`):
```yaml
protected_branches:
  main:
    required_status_checks:
      strict: false
      contexts:
        - "Release Validation / summary"
    required_pull_request_reviews:
      dismiss_stale_reviews: false
      require_code_owner_reviews: false
      required_approving_review_count: 1
```
Collaborator and notifications (`.asf.yaml:77-86`):
```yaml
collaborators:
  - andreahlert
notifications:
  commits:              commits@burr.apache.org
  issues:               notifications@burr.apache.org
  pullrequests:         notifications@burr.apache.org
  discussions:          notifications@burr.apache.org
  jobs:                 notifications@burr.apache.org
staging:
  profile: ~
  whoami: asf-staging
publish:
  whoami: asf-site
```
## Ignore rules (`.gitignore`)
Byte-compiled, packaging, test, and env excludes (`.gitignore:19-22`, `.gitignore:32-46`, `.gitignore:60-73`, `.gitignore:146-152`):
```gitignore
__pycache__/
*.py[cod]
*$py.class
build/
dist/
*.egg-info/
.env
.venv
env/
venv/
```
Burr-specific and tooling excludes (`.gitignore:186-208`):
```gitignore
_build
burr/tracking/server/build
.idea
.DS_Store
examples/*/statemachine
examples/*/*/statemachine
.vscode
**/.terraform.lock.hcl
examples/deployment/aws/terraform/.terraform/
examples/deployment/aws/terraform/*.tfstate
examples/deployment/aws/terraform/*.tfplan
.claude/
```
## Docs redirects (`.htaccess`)
Comment states Sphinx docs moved from `/` to `/docs/` when the Next.js landing page was introduced (`.htaccess:19-21`). Rules (`.htaccess:24-30`):
```apache
RewriteEngine On
RewriteRule ^concepts/(.*)$       /docs/concepts/$1       [R=301,L]
RewriteRule ^getting_started/(.*)$ /docs/getting_started/$1 [R=301,L]
RewriteRule ^reference/(.*)$      /docs/reference/$1      [R=301,L]
RewriteRule ^examples/(.*)$       /docs/examples/$1       [R=301,L]
RewriteRule ^contributing/(.*)$   /docs/contributing/$1   [R=301,L]
RewriteRule ^asf/(.*)$            /docs/asf/$1            [R=301,L]
RewriteRule ^_static/(.*)$        /docs/_static/$1        [R=301,L]
RewriteRule ^_sources/(.*)$       /docs/_sources/$1       [R=301,L]
RewriteRule ^genindex/?$          /docs/genindex/         [R=301,L]
RewriteRule ^search/?$            /docs/search/           [R=301,L]
```
## Pre-commit (`.pre-commit-config.yaml`)
Global exclude and pinned hooks (`.pre-commit-config.yaml:5-11`):
```yaml
exclude: '^telemetry/ui|^burr/tracking/server/demo_data(/|$)'
repos:
  - repo: https://github.com/ambv/black
    rev: 23.11.0
    hooks:
      - id: black
        args: [--line-length=100]
```
Symlink guard for `burr/examples` (`.pre-commit-config.yaml:14-25`): `trailing-whitespace` and `end-of-file-fixer` both carry `exclude: '^burr/examples$'` so the `../examples` symlink target is not mangled; the file cites PR #748 and Apache RAT/tarball breakage.
Remaining hooks (`.pre-commit-config.yaml:28-70`):
| Repo `rev` | Hook `id` | Notes |
|---|---|---|
| `pre-commit-hooks v4.5.0` | `requirements-txt-fixer`, `check-ast` | sorts requirements, validates Python |
| `isort 5.12.0` | `isort` | `--profile black --line-length=100 --known-local-folder examples,tests -p burr` |
| `flake8 6.1.0` | `flake8` | python lint |
| `local` | `frontend-lint-staged` | `entry: npx --prefix telemetry/ui lint-staged`, `pass_filenames: false`, `always_run: true` |
| `local` | `check-asf-headers` | `entry: python scripts/check_asf_headers.py`, `types_or: [python, yaml, shell]`, exclusions from `.rat-excludes` |
## RAT excludes (`.rat-excludes`)
Header mandates RAT 0.17+ exclude-expression globs with `**/` for any-depth matching (`.rat-excludes:1-9`). Excerpted patterns:
```text
**/py.typed
**/*.jsonl
**/.gitignore
**/*.ipynb
**/*.csv
**/*.txt
**/robots.txt
**/*.json
**/labeler.yml
```
Third-party/mit, tutorial, media, and release-artifact excludes (`.rat-excludes:44-96`):
```text
**/prompts.py
**/deep_researcher_utils.py
**/animated-beam.tsx
**/button.tsx
**/tutorial.md
**/*.svg
**/*.png
burr-redirect/**
**/METADATA
**/WHEEL
**/RECORD
burr/tracking/server/build/**
```
The file documents the `button.tsx` collision (own ASF `telemetry/ui/src/components/common/button.tsx` shares the basename) and the `burr-redirect/**` and wheel-bundled UI-asset rationales (`.rat-excludes:45-50`, `.rat-excludes:77-96`).
## Formatter style (`.style.yapf`)
Full body (`.style.yapf:19-41`):
```ini
[style]
based_on_style = google
COLUMN_LIMIT = 100
DEDENT_CLOSING_BRACKETS = true
EACH_DICT_ENTRY_ON_SEPARATE_LINE = true
JOIN_MULTIPLE_LINES = true
BLANK_LINE_BEFORE_NESTED_CLASS_OR_DEF = true
SPLIT_ARGUMENTS_WHEN_COMMA_TERMINATED = true
SPLIT_BEFORE_FIRST_ARGUMENT = true
```
## Contributing (`CONTRIBUTING.rst`)
Flow: read the code of conduct, fork, ensure tests pass, open a PR to main, ping maintainers via Slack (`CONTRIBUTING.rst:22-28`). Keep commits modular, add tests and docs, link issues (`CONTRIBUTING.rst:34-40`). Issue-assignment SLA: only self-assign when starting, triager pings after 14 days idle, unassign + `help wanted` after 21 days, `lifecycle/frozen` umbrellas exempt (`CONTRIBUTING.rst:47-55`). Dev commands (`CONTRIBUTING.rst:68-98`):
```bash
burr --dev-mode --no-open # will run the server on port 7241
burr-admin-publish --prod
burr-admin-generate-demo-data
cd telemetry/ui
npm run start
```
Package-data note: `examples` symlinked from `burr/examples` and `build/` symlinked from `burr/tracking/server` for UI assets; the latter is not committed and requires the CLI (`CONTRIBUTING.rst:100-106`).
## Legal and notice files
`DISCLAIMER` (11 lines, `DISCLAIMER:1-11`): states Apache Burr (incubating) is under ASF Incubator sponsorship and incubation status is not an endorsement or completeness claim.
`NOTICE` (6 lines, `NOTICE:1-6`):
```text
Apache Burr (Incubating)
Copyright 2025-2026 The Apache Software Foundation
This product includes software developed at
The Apache Software Foundation (http://www.apache.org/).
```
`LICENSE-sdist` (229 lines) and `LICENSE-wheel` (1020 lines): both contain the Apache License 2.0 terms plus the `examples/deep-researcher prompts.py and deep_researcher_utils.py` MIT attribution to `langchain-ai/local-deep-researcher` (Lance Martin, 2024). Chunk notes truncation: `LICENSE-sdist` cut after `... (truncated, 636 more characters)` (`LICENSE-sdist:218-219`) and `LICENSE-wheel` cut after `... (truncated, 38329 more characters)` (`LICENSE-wheel:217-218`); contents beyond those points are not claimed here.
**Covers:** `.asf.yaml`, `.gitignore`, `.htaccess`, `.pre-commit-config.yaml`, `.rat-excludes`, `.style.yapf`, `CONTRIBUTING.rst`, `DISCLAIMER`, `LICENSE-sdist`, `LICENSE-wheel`, `NOTICE`
