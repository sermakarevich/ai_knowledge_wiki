[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .zap
**In one sentence:** The `.zap` component runs OWASP ZAP dynamic application security testing against the staging deployment via a ZAP Automation Framework plan.
## Key points
- Scans the running staging deployment (`https://stg.activepieces.com`) for runtime vulnerabilities including injection, XSS, header/TLS misconfiguration, exposed surfaces, and auth gaps (`.zap/README.md:11`).
- Complements the static container scan performed by Grype in `.github/actions/sbom/` (`.zap/README.md:13`).
- Authenticates with a dedicated throwaway staging account to obtain a USER JWT, injected as `Authorization: Bearer <jwt>` on every request through a global `replacer` rule (`.zap/README.md:20`, `.zap/README.md:22`).
- Imports the public OpenAPI spec at `/api/v1/docs`, then runs traditional plus AJAX spiders followed by a full active injection scan (`.zap/README.md:23`, `.zap/dast-plan.yaml:96`).
- Emits a SARIF report to GitHub Security → Code scanning plus an HTML report kept as a 30-day workflow artifact (`.zap/README.md:26`).
- Runs nightly at 03:00 UTC inside the staging deploy freeze window and on demand via `workflow_dispatch`, and is currently non-blocking so findings never fail the build (`.zap/README.md:29`, `.zap/README.md:31`).
- Contains blast radius with a USER-scoped JWT plus an `excludePaths` safety denylist for endpoints whose side effects reach other people or external services (`.zap/README.md:37`, `.zap/README.md:39`).
---
## README — purpose and workflow
**Covers:** `.zap/README.md`

What it does, in order (`.zap/README.md:20`):

1. Signs in to `https://stg.activepieces.com` with a dedicated throwaway account and obtains a USER JWT.
2. Runs ZAP via the official `ghcr.io/zaproxy/zaproxy:stable` image, injecting `Authorization: Bearer <jwt>` on every request through a global `replacer` rule.
3. The Automation Framework plan imports the public OpenAPI spec (`/api/v1/docs`), spiders the SPA + API (traditional + AJAX), then runs a **full active** injection scan.
4. Emits a SARIF report → GitHub **Security → Code scanning**, and an HTML report kept as a 30-day workflow artifact.

Schedule and enforcement:

| Setting | Value (`.zap/README.md:29`) |
|---|---|
| Nightly run | `03:00 UTC` (inside staging deploy freeze window) |
| On-demand run | `workflow_dispatch` |
| Blocking | Non-blocking — findings surfaced, build never failed |

Related files cited by the README:

| Role | Path (`.zap/README.md:15`) |
|---|---|
| Workflow | `.github/workflows/dast.yml` |
| Scan plan | `dast-plan.yaml` (ZAP Automation Framework) |

## dast-plan.yaml — context and safety denylist
**Covers:** `.zap/dast-plan.yaml`

Environment defines context `activepieces-staging` with `urls: ["https://stg.activepieces.com"]`, `includePaths: ["https://stg.activepieces.com.*"]`, and global parameters `failOnError: true`, `failOnWarning: false`, `progressToStdout: true` (`.zap/dast-plan.yaml:73`, `.zap/dast-plan.yaml:87`).

Safety denylist (`excludePaths`): even under full-active scan these endpoints never receive attack traffic because their side effects reach other people or external services (`.zap/dast-plan.yaml:70`):

| Excluded path pattern (`.zap/dast-plan.yaml:80`) | Reason (`.zap/README.md:41`) |
|---|---|
| `https://stg.activepieces.com/api/v1/otp.*` | Password-reset / verification emails |
| `https://stg.activepieces.com/api/v1/authn/local.*` | Password-reset / verification emails |
| `https://stg.activepieces.com/api/v1/user-invitations.*` | Invitation emails |
| `https://stg.activepieces.com/api/v1/stripe-billing.*` | Payment provider webhook |
| `https://stg.activepieces.com/ingest.*` | PostHog reverse-proxy (open passthrough) |
| `https://stg.activepieces.com/api/v1/admin.*` | Platform-admin surface (separate admin secret; unreachable with USER JWT) |

Verbatim scope note (`.zap/dast-plan.yaml:70`):

```
# Scope note: excludePaths below are a deliberate SAFETY denylist. Even though we run a
# FULL ACTIVE scan, these endpoints have side effects that reach *other people or external
# services* (emails, payment webhooks, an open proxy) and must never receive attack traffic.
```

## dast-plan.yaml — discovery and scan jobs
**Covers:** `.zap/dast-plan.yaml`

| Job `type` | Key `parameters` |
|---|---|
| `openapi` (`.zap/dast-plan.yaml:96`) | `apiUrl: https://stg.activepieces.com/api/v1/docs`, `targetUrl: https://stg.activepieces.com`, `context: activepieces-staging` |
| `spider` (`.zap/dast-plan.yaml:103`) | `context: activepieces-staging`, `url: https://stg.activepieces.com`, `maxDuration: 5` |
| `spiderAjax` (`.zap/dast-plan.yaml:109`) | `context: activepieces-staging`, `url: https://stg.activepieces.com`, `maxDuration: 5`, `maxCrawlDepth: 10` |
| `passiveScan-wait` (`.zap/dast-plan.yaml:117`) | `maxDuration: 5` |
| `activeScan` (`.zap/dast-plan.yaml:126`) | `context: activepieces-staging`, `maxScanDurationInMins: 120`, `maxRuleDurationInMins: 20` |

Notes preserved verbatim in meaning: `openapi` import covers tagged endpoints while untagged internal routes are reached via spiders; `spiderAjax` crawls the React SPA and needs the headless Firefox bundled in the stable image; `activeScan` is full active injection (SQLi, XSS, path traversal) with time caps so the run always emits a report (`.zap/dast-plan.yaml:93`, `.zap/dast-plan.yaml:109`, `.zap/dast-plan.yaml:121`).

## dast-plan.yaml — alert filters and reports
**Covers:** `.zap/dast-plan.yaml`

False-positive tuning uses job type `alertFilter` with `deleteGlobalAlerts: false` (`.zap/dast-plan.yaml:135`):

| `ruleId` | `newRisk` | Scope (`.zap/dast-plan.yaml:138`) | Reason |
|---|---|---|---|
| `10096` | `False Positive` | `context: activepieces-staging` | Informational timestamp disclosure — noise for a JSON API |
| `30002` | `False Positive` | `context: activepieces-staging` | Format String Error heuristic for a C/Microsoft crash class not present in Node/Fastify |
| `10024` | `False Positive` | `context: activepieces-staging` | Sensitive-info-in-URL fires on query parameter names (e.g. `externalUserId`), not values |
| `90022` | `False Positive` | `url: "https://stg\\.activepieces\\.com/locales/.*"` | App-error disclosure matches UI strings containing "error" in the static i18n bundle, not a real leak |
| `10023` | `False Positive` | `url: "https://stg\\.activepieces\\.com/locales/.*"` | Same `/locales` scoping so genuine API-route hits still report |

Report jobs (`.zap/dast-plan.yaml:164`, `.zap/dast-plan.yaml:172`):

| `template` | `reportDir` | `reportFile` | `reportTitle` | Purpose |
|---|---|---|---|---|
| `sarif-json` | `/zap/wrk/reports` | `zap-dast` | `Activepieces DAST (ZAP)` | GitHub Security tab (Security → Code scanning) |
| `traditional-html` | `/zap/wrk/reports` | `zap-dast` | `Activepieces DAST (ZAP)` | Human-readable HTML kept as workflow artifact |

## Setup and tuning
**Covers:** `.zap/README.md`

One-time setup (`.zap/README.md:49`):

1. Create a throwaway account on staging (its own platform/project → natural containment).
2. Add repository secrets `DAST_STG_EMAIL` and `DAST_STG_PASSWORD` for that account.
3. Trigger the workflow via **Actions → DAST (ZAP) — Staging → Run workflow** to validate before relying on the nightly schedule.

Tuning: add `alertFilter` entries in `dast-plan.yaml` by ZAP `ruleId` to downgrade or hide known non-issues as the findings baseline is triaged (`.zap/README.md:58`).

**Covers:** `.zap/README.md`, `.zap/dast-plan.yaml`
