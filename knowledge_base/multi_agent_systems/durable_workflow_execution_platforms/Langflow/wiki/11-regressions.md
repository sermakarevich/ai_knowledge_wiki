> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# regressions
**In one sentence:** The `regressions/` directory is a per-release YAML log that records behaviors that worked in a previous version and broke in a subsequent one, providing a single source of truth for known breaks before and after release.
## Key points
- Defines a regression as behavior that worked in a previous version and broke in a subsequent one, discoverable via manual QA, automated testing, support tickets, or code review (`regressions/README.md:4-5`).
- Declares the YAML log's purpose as the single source of truth for known breaks before and after release (`regressions/README.md:7`).
- Requires adding an entry to `regressions/<version>.yaml` for the version where the break was discovered (creating the file if missing), under `entries:`, opening a PR targeting the active RC branch (`regressions/README.md:11-17`).
- Tracks 6 filed regressions across 4 release files: three in `regressions/1.9.x.yaml:6-34`, one each in `regressions/1.10.x.yaml:6-13`, `regressions/1.11.x.yaml:6-14`, and `regressions/1.12.x.yaml:5-12`.
- Uses `status: triage` as the default when severity and workaround are unconfirmed, `ship_with_note` for shipping as-is with docs workaround, `resolved` with `resolved_in_version`, and `blocking` as a release blocker requiring maintainer sign-off (`regressions/README.md:38-45`).
- Treats `resolved_in_version` and `fix_pr` as optional at filing time, to be added when the fix lands (`regressions/README.md:35-36`).
- Assigns release-time duties: support engineers keep entries current through RC, docs team folds `ship_with_note` workarounds into release notes, release captain confirms no unresolved `blocking` entries (`regressions/README.md:66-73`).
---
## Regression-log workflow
Filing procedure from `regressions/README.md:11-17`:

> 1. Open `regressions/<version>.yaml` for the version where the regression was discovered.
> For example, open `1.9.x.yaml` if it first broke in 1.9.0.
> Create the file if it doesn't exist.
> 2. Add a new entry under `entries:` following the schema below.
> 3. Set `status: triage` if the severity and workaround are not yet confirmed.
> 4. Open a pull request targeting the active RC branch.
> The fix PR and the YAML entry may target different branches.

Definition and purpose (`regressions/README.md:3-7`):

> This directory contains one YAML file per release cycle documenting known regressions.
> Regressions are behaviors that worked in a previous version and broke in a subsequent one.
> Regressions can be found through manual QA, automated testing, a support ticket, or code review.
> The purpose of this YAML is to provide a single source of truth for known breaks before and after release.

## Entry schema
Canonical schema (`regressions/README.md:21-33`):

```json
{
  "id": "GH-12345",
  "title": "Short plain-language description",
  "status": "triage",
  "area": "flow_editor",
  "first_bad_version": "1.10.0",
  "last_known_good_version": "1.9.0",
  "resolved_in_version": "1.10.1",
  "fix_pr": "https://github.com/langflow-ai/langflow/pull/12345",
  "workaround": "none"
}
```

Exact parameter names: `id`, `title`, `status`, `area`, `first_bad_version`, `last_known_good_version`, `resolved_in_version`, `fix_pr`, `workaround`. `resolved_in_version` and `fix_pr` are optional at filing time (`regressions/README.md:35-36`):

> `resolved_in_version` and `fix_pr` are optional.
> You can omit them when first filing and add them when the fix lands.

When marking `resolved`, record the fixing version (`regressions/README.md:47-50`):

```yaml
  resolved_in_version: 1.10.1
```

## Status options
Table from `regressions/README.md:38-45`:

| Status | Meaning |
|---|---|
| `triage` | Found, not yet fully assessed. Default when first filing. |
| `ship_with_note` | Shipping as-is. Docs must communicate the workaround. |
| `resolved` | Fixed; add `resolved_in_version` to record which version contains the fix. |
| `blocking` | Release blocker; requires explicit sign-off before shipping. |

## Area options
Table from `regressions/README.md:52-64`:

| Area | Covers |
|---|---|
| `flow_editor` | The visual builder UI. |
| `components` | Core components. |
| `mcp` | MCP server registration, MCP tools, MCP sidebar. |
| `api` | REST API endpoints. |
| `lfx` | The `lfx` CLI executor. |
| `auth` | Login, API keys, user management. |
| `database` | Migrations, storage, flow persistence. |
| `integrations` | Third-party components. |
| `starter_projects` | Bundled example flows. |

## Release files
One YAML file per release cycle; all four files declare `schema_version: 1` with `release:` and `entries:` (`regressions/1.9.x.yaml:1-4`, `regressions/1.10.x.yaml:1-4`, `regressions/1.11.x.yaml:1-4`, `regressions/1.12.x.yaml:1-4`).

### 1.9.x — three resolved entries
`regressions/1.9.x.yaml:6-34`:

```yaml
- id: GH-12591
  title: Loop component fails with vector database components inside the loop
  status: resolved
  area: components
  first_bad_version: 1.8.x
  last_known_good_version: 1.7.3
  resolved_in_version: 1.10.0
  fix_pr: https://github.com/langflow-ai/langflow/pull/12877
  workaround: none
- id: GH-12731
  title: Shareable Playground strips spaces from text input
  status: resolved
  area: flow_editor
  first_bad_version: 1.9.0
  last_known_good_version: 1.8.4
  resolved_in_version: 1.9.1
  fix_pr: https://github.com/langflow-ai/langflow/pull/12833
  workaround: none
- id: GH-12732
  title: Deleting a flow fails on PostgreSQL when tracing data exists
  status: resolved
  area: database
  first_bad_version: 1.9.0
  last_known_good_version: unknown
  resolved_in_version: 1.8.2
  fix_pr: https://github.com/langflow-ai/langflow/pull/12242
  workaround: Duplicate of an issue originally fixed in 1.8.2.
```

### 1.10.x — ship_with_note (security fix)
`regressions/1.10.x.yaml:6-13`:

```yaml
- id: GH-13538
  title: Python Code Structured tool disabled then removed (unauthenticated RCE fix)
  status: ship_with_note
  area: components
  first_bad_version: 1.10.0
  last_known_good_version: 1.9.x
  fix_pr: https://github.com/langflow-ai/langflow/pull/13538
  workaround: Rebuild the step with the Python Interpreter (PythonREPLComponent) component.
```

### 1.11.x — resolved startup failure
`regressions/1.11.x.yaml:6-14`:

```yaml
- id: GH-14334
  title: Docker/Kubernetes startup fails with read-only file system under /opt/app-root/src
  status: resolved
  area: database
  first_bad_version: 1.11.0
  last_known_good_version: 1.10.x
  resolved_in_version: 1.11.2
  fix_pr: https://github.com/langflow-ai/langflow/pull/14354
  workaround: Set LANGFLOW_CONFIG_DIR to a writable path such as /app/langflow, or upgrade to 1.11.2.
```

### 1.12.x — resolved SSRF allowlist rejection
`regressions/1.12.x.yaml:5-12`:

```yaml
  - id: GH-15261
    title: CIDR-allowlisted provider IP endpoints rejected over HTTP
    status: resolved
    area: components
    first_bad_version: 1.12.3rc0
    last_known_good_version: 1.12.2
    resolved_in_version: 1.12.3
    workaround: Add the endpoint's exact IP address to LANGFLOW_SSRF_ALLOWED_HOSTS.
```

All three release files except `1.11.x.yaml` also carry the commented filing template pointing at `regressions/README.md` (`regressions/1.10.x.yaml:15-26`, `regressions/1.12.x.yaml:14-26`).

## Pre-release review
Duties from `regressions/README.md:66-73`:

> During QA, support engineers keep entries current throughout RC by moving items out of `triage`, add workarounds, and marked fixed items as `resolved` with `resolved_in_version`.
> Docs team reviews all `ship_with_note` entries before release, and ncludes `workaround` text to update known issues in release notes.
> Release captain confirms no unresolved `blocking` entries exist.
> If `blocking` entries exist, they should be signed off on in the GitHub issue by a maintainer.

Full release process is referenced at `regressions/README.md:75`: `See [RELEASE.md](../RELEASE.md) for the full release process.` No files were noted as truncated in the chunk.

**Covers:** `regressions/README.md`, `regressions/1.9.x.yaml`, `regressions/1.10.x.yaml`, `regressions/1.11.x.yaml`, `regressions/1.12.x.yaml`
