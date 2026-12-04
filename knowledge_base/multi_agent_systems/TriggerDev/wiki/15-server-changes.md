[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .server-changes
**In one sentence:** The `.server-changes/` directory tracks user-facing changes to server-only components as one-line release-note entries that changesets would otherwise miss.
## Key points
- Tracks changes to server-only components (`webapp`, `supervisor`, etc.) not captured by changesets, which only track published npm packages (`.server-changes/README.md:11`).
- Entries are user-facing release notes gated by "would a user or customer care about this change?", not a catalog of every server change (`.server-changes/README.md:15`).
- Server-only PRs touching `apps/webapp/`, `apps/supervisor/` or other server components (and nothing in `packages/`) add a `.server-changes/` file only when user-facing (`.server-changes/README.md:17`).
- Mixed PRs are covered by the changeset alone; a `.server-changes/` file is added only when the package change needs no changeset but the server change is user-facing (`.server-changes/README.md:19`).
- Package-only PRs use a changeset as usual when user-facing, with no `.server-changes/` file (`.server-changes/README.md:21`).
- Each entry is a markdown file with `area` + `type` frontmatter and a one-line body that ships verbatim in release notes (`.server-changes/README.md:35-49`).
- Files accumulate on `main`, are summarized in the changeset release PR, and are cleaned up by CI after the release merges (`.server-changes/README.md:67-70`).
- The current tree holds five `area: webapp` entries covering log search, login/magic-link behavior, token revocation, and run-page status (`.server-changes/incremental-log-search.md:1-7`, `.server-changes/run-page-trace-status.md:1-7`).
---
## Purpose and scope
User-facing release notes for server apps, complementary to changesets:

> "This directory tracks changes to server-only components (webapp, supervisor, etc.) that are not captured by changesets. Changesets only track published npm packages — server changes would otherwise go undocumented." (`.server-changes/README.md:11`)

Internal-only or admin-only changes, refactors, test-only changes, chores, and performance tuning with no user-visible effect are skipped; anyone wanting exact history reads the commits, and authors ask a maintainer when in doubt (`.server-changes/README.md:15`).

## When to add a file
| PR shape | Rule (`.server-changes/README.md:17-21`) |
|---|---|
| Server-only (`apps/webapp/`, `apps/supervisor/`, other server components; nothing in `packages/`) + user-facing | Add a `.server-changes/` file |
| Mixed (both `packages/` and server) | Changeset covers it; no `.server-changes/` file needed, unless the package change needs no changeset but the server change is user-facing |
| Package-only + user-facing | Changeset as usual |

File name is descriptive markdown under the directory (`.server-changes/README.md:27`):

```
.server-changes/fix-batch-queue-stalls.md
```

## File format
Required frontmatter plus one-line body (`.server-changes/README.md:33-40`):

```markdown
---
area: webapp
type: fix
---

Speed up batch queue processing by removing stalls and fixing retry race
```

| Field | Required | Allowed values (`.server-changes/README.md:44-45`) |
|---|---|---|
| `area` | yes | `webapp` \| `supervisor` |
| `type` | yes | `feature` \| `fix` \| `improvement` \| `breaking` |

The body text below the frontmatter is a one-line description kept concise because it appears in release notes (`.server-changes/README.md:49`).

Writing guidance — entries ship verbatim, so (`.server-changes/README.md:55-58`):

- Write for the user, not the reviewer; lead with what the user notices or has to do.
- One sentence is usually enough; a paragraph likely describes implementation rather than the change.
- Describe behavior, not implementation; skip internal scopes, middleware names, library specifics, framework internals.
- Never name internal tools or infra (observability stacks, internal services, infra components, monitoring backends, CI surfaces, AWS specifics).

Example rewrite from the README (`.server-changes/README.md:62-63`):

- ❌ _"The image verification step now parses the manifest's layer media types and returns a new result the finalizer rejects."_
- ✅ _"Deploying with an outdated CLI could produce an image that fails to start on every run. These deploys are now stopped before going live, with a message asking you to upgrade the CLI and re-deploy."_

Documented examples (`.server-changes/README.md:76-104`):

```markdown
---
area: webapp
type: feature
---

TRQL query language and the Query page
```

```markdown
---
area: webapp
type: fix
---

Fix schedule limit counting for orgs with custom limits
```

```markdown
---
area: webapp
type: improvement
---

Use the replica for API auth queries to reduce primary load
```

## Lifecycle
1. Engineer adds a `.server-changes/` file in their PR (`.server-changes/README.md:67`).
2. Files accumulate on `main` as PRs merge (`.server-changes/README.md:68`).
3. The changeset release PR includes these in its summary (`.server-changes/README.md:69`).
4. After the release merges, CI cleans up the consumed files (`.server-changes/README.md:70`).

## Current entries
All five checked-in entries use `area: webapp` with a one-line body:

```markdown
---
area: webapp
type: improvement
---

Log search uses whole-word matching for ASCII alphabetic terms, keeps substring matching for other terms, and incrementally searches older logs without blocking the page.
```
(`.server-changes/incremental-log-search.md:1-7`)

```markdown
---
area: webapp
type: fix
---

Errors on the login page, such as an expired or invalid magic link, no longer disappear a moment after the page loads in a new browser.
```
(`.server-changes/login-error-stays-visible.md:1-7`)

```markdown
---
area: webapp
type: improvement
---

Magic links now only sign you in from the browser that requested them, so a link opened elsewhere (including by an email security scanner) no longer logs anyone in. Self-hosted instances can turn this off with `MAGIC_LINK_SAME_BROWSER_REQUIRED=false`.
```
(`.server-changes/magic-link-same-browser.md:1-7`)

```markdown
---
area: webapp
type: fix
---

Revoking a personal access token is now permanent. Logging in with the CLI again issues a new token instead of reinstating the revoked one, so you can rotate a leaked CLI token by revoking it and running `trigger logout` then `trigger login`.
```
(`.server-changes/permanent-personal-access-token-revocation.md:1-7`)

```markdown
---
area: webapp
type: improvement
---

The run page shows one clear trace status next to Cancel and Replay: whether the run is live, still loading, only partially shown, or failed to load (with a retry). Search, filters and the run actions now share a single full-width toolbar.
```
(`.server-changes/run-page-trace-status.md:1-7`)

No truncated files were noted in the chunk; all 6 source files were present in full.

**Covers:** `.server-changes/README.md`, `.server-changes/incremental-log-search.md`, `.server-changes/login-error-stays-visible.md`, `.server-changes/magic-link-same-browser.md`, `.server-changes/permanent-personal-access-token-revocation.md`, `.server-changes/run-page-trace-status.md`
