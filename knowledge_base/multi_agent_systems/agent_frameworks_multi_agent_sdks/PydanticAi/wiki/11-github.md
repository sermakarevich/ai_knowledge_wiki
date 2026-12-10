[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** `.github` is the repo-automation layer — issue/PR templates, CI and agentic `gh-aw` workflows, and the Python/shell scripts that gate, route, and monitor them.
## Key points
- Issue intake is forced into three structured forms — bug (`bug.yaml`), feature (`feature-request.yaml`), question (`question.yaml`) — with blank issues disabled and a Slack contact link (`.github/ISSUE_TEMPLATE/bug.yaml:6`, `.github/ISSUE_TEMPLATE/config.yml:83`, `.github/ISSUE_TEMPLATE/feature-request.yaml:93`, `.github/ISSUE_TEMPLATE/question.yaml:127`).
- A single composite action `fetch-dynamic-prompt` resolves each agentic-workflow prompt from a Logfire OFREP managed variable with fallback to a committed default file, passing secrets via `env` for injection safety (`.github/actions/fetch-dynamic-prompt/action.yml:169`).
- `ci.yml` (1804 lines) runs on `push` to `main`/tags and on `pull_request`, starting with a `classify` job that emits `content_only`, `docs_changed`, `clai2_only`, `clai2_changed`, `pyright_changed` to skip unrelated jobs (`.github/workflows/ci.yml:10730`).
- The `pydantic-ai-*` agentic workflows are human-editable `<name>.md` sources (frontmatter + prompt) compiled to generated `<name>.lock.yml` files that Actions actually runs; locks must never be hand-edited (`.github/workflows/AGENTS.md:9326`).
- The `pydantic_ai_gh_aw_shim` package makes the agent engine speak the Claude Code CLI contract (`--print --allowed-tools --permission-mode --output-format stream-json --mcp-config --prompt-file`) against the gh-aw Anthropic-compatible proxy, exposing Claude-named tools `Bash/Read/Write/Edit/MultiEdit/Grep/Glob/LS/TodoWrite/ExitPlanMode` plus `Task` and `WebFetch` (`.github/scripts/pydantic_ai_gh_aw_shim/cli.py:3375`, `.github/scripts/pydantic_ai_gh_aw_shim/__init__.py:3053`).
- Triage automation (`issue_pr_attention_monitor.py`, `semantic_owner_router.py`, `community_demand.py`, `feature_digest.py`, `triage_models.py`) deterministically snapshots candidates, lets the agent only classify/rank, then revalidates and applies labels/owners itself (`.github/scripts/community_demand.py:1918`, `.github/scripts/feature_digest.py:2125`, `.github/scripts/semantic_owner_router.py:4318`, `.github/scripts/triage_models.py:8976`).
- Operational guardrails run as CI policy and scheduled monitors: `agentic_workflow_guard.py` static checks, `check_api_compatibility.py` (griffe + waiver allowlist), `check_http_dependencies.py` (httpx/httpx2 split), `agent_provider_health.py` quota gating, `agent_spend_report.py` weekly Slack waste report, and `ci_duration.py` PR duration reports (`.github/scripts/agentic_workflow_guard.py:1064`, `.github/scripts/check_api_compatibility.py:1343`, `.github/scripts/check_http_dependencies.py:1504`, `.github/scripts/agent_provider_health.py:415`, `.github/scripts/agent_spend_report.py:773`, `.github/scripts/ci_duration.py:1598`).
- Security/supply-chain posture is declared in `zizmor.yml` ignores, `protect-github-dir.yml` (trusted-author-only `.github/` edits), `dependabot.yml` (monthly `uv` + `github-actions` groups), and `aw/actions-lock.json` SHA-pinned actions (`.github/zizmor.yml:19170`, `.github/dependabot.yml:321`, `.github/aw/actions-lock.json:267`).
---
## Issue/PR/release templates
`.github/ISSUE_TEMPLATE/bug.yaml:6` (73 lines):

```
name: 🐛 Pydantic AI Bug
description: Report a bug or unexpected behavior in Pydantic AI
labels: ["bug"]
```

Required checkboxes (`.github/ISSUE_TEMPLATE/bug.yaml:21`):

```
- label: I'm using the [latest version](https://github.com/pydantic/pydantic-ai/releases/latest) of Pydantic AI
    required: true
- label: I've searched for my issue in [the issue tracker](https://github.com/pydantic/pydantic-ai/issues) before opening this issue
    required: true
```

Required fields are `description` and `version` (`validations: required: true`), with optional `example` (rendered as `Python`) and `logfire_trace` (`.github/ISSUE_TEMPLATE/bug.yaml:32`):

```
- type: textarea
  id: example
  attributes:
    label: Minimal, Reproducible Example
    render: Python
- type: input
  id: logfire_trace
  attributes:
    label: Logfire Trace
```

`.github/ISSUE_TEMPLATE/feature-request.yaml:93` sets `labels: ["feature"]` with required `description` textarea plus `references`; `.github/ISSUE_TEMPLATE/question.yaml:127` sets `labels: ["question"]` with required `question` textarea plus `context`. `.github/ISSUE_TEMPLATE/config.yml:83` disables free-form issues:

```
blank_issues_enabled: false
contact_links:
  - name: 💬 Join Slack
    url: 'https://logfire.pydantic.dev/docs/join-slack/'
```

`.github/pull_request_template.md:360` requires `Closes #<issue>`, a version-policy/breaking-change checklist, a `compatibility impact` warning block for permitted impacts, and a changelog-fit title; it notes most new capabilities belong in Pydantic AI Harness. `.github/release.yml:392` builds the changelog from labels:

| Category | Label |
|---|---|
| ⚠️ Compatibility Notes | `compatibility impact` |
| 🚀 Features | `feature` |
| 🐛 Bug Fixes | `bug` |
| 📦 Dependencies | `dependency` |

Excluded labels: `docs`, `chore` (`.github/release.yml:392`).

## Dependency and compatibility allowlists
`.github/api-compatibility-allowlist.json:259`:

```
{
  "allowed_breakages": []
}
```

`.github/dependabot.yml:321` defines two monthly groups, each with a 7-day cooldown:

| Directory | Ecosystem | Group | Labels |
|---|---|---|---|
| `/` | `uv` | `python-packages` (`*`) | `dependencies`, `python:uv`, `pkg:core` |
| `/` | `github-actions` | `github-actions` (`*`) | `dependencies`, `github_actions`, `pkg:core` |

It ignores `github/gh-aw-actions/**` (managed by `gh aw compile`, version-locked to the compiler).

`.github/aw/actions-lock.json:267` pins each action to version + SHA, e.g. `actions/checkout@v6.0.2` → `de0fac2e4500dabe0009e67214ff5f5447ce83dd`, `astral-sh/setup-uv@v8.1.0`, `github/gh-aw-actions/setup@v0.86.2`.

## Composite action: fetch-dynamic-prompt
`.github/actions/fetch-dynamic-prompt/action.yml:169` (86 lines). Inputs/outputs:

| Input | Required | Default |
|---|---|---|
| `logfire-variable-key` | true | — |
| `default-prompt-file` | true | — |
| `logfire-read-key` | false | `""` (empty disables Logfire lookup) |
| `logfire-base-url` | false | `https://logfire-api.pydantic.dev` |

| Output | Value |
|---|---|
| `dynamic_prompt` | `${{ steps.resolve.outputs.dynamic_prompt }}` |

Behavior, verbatim (`.github/actions/fetch-dynamic-prompt/action.yml:169`):

```
# Inputs are passed via env (never interpolated into the script body) so
# the resolver is injection-safe.
env:
  LOGFIRE_READ_KEY: ${{ inputs.logfire-read-key }}
  LOGFIRE_BASE_URL: ${{ inputs.logfire-base-url }}
  LOGFIRE_VARIABLE_KEY: ${{ inputs.logfire-variable-key }}
  DEFAULT_PROMPT_FILE: ${{ inputs.default-prompt-file }}
  TARGETING_KEY: gh-aw-${{ github.repository }}
```

Resolution order: empty key → committed default; OFREP `POST ${LOGFIRE_BASE_URL%/}/v1/ofrep/v1/evaluate/flags/${LOGFIRE_VARIABLE_KEY}` with `{"context":{"targetingKey":"${TARGETING_KEY}"}}` (20 s timeout); empty `.value` → default with `reason`. Emission uses a heredoc delimiter `__GH_AW_DYNAMIC_PROMPT_EOF__`.

## CI policy and check scripts
### agentic_workflow_guard.py
`.github/scripts/agentic_workflow_guard.py:1064` (1315 lines). Static policy for `pydantic-ai-*.md` in `.github/workflows/` (`WORKFLOWS_DIR`, `AGENTIC_GLOB = 'pydantic-ai-*.md'`). Each check encodes a defect that reached `main` (see `#6766` refs in the docstring):

| Check | Defect it encodes |
|---|---|
| `dangling_needs` | `activation` gated on `needs.detect.outputs.touched` without `detect` in `needs` → month-long silent skip |
| `safe_output_job_max` | default `max: 1` dropped 9/10 classifications |
| `prompt_paths` | prompt told agent to read `/tmp/gh-aw/.review-context/` outside the `Read` root (~15 wasted calls) |
| `timeout_declared` / `job_timeout_env` | sweep without wall-clock bound; `PYDANTIC_AI_JOB_TIMEOUT_MINUTES` must equal `timeout-minutes` (default 30, headroom 2) |
| `compiler_versions` / `compiler_version_compatibility` / `lock_regenerated` | mixed-compiler locks, blocked compiler versions, `*.md` edited without recompiled `*.lock.yml` |
| `compiled_runner_contract` / `awf_binary_version` / `ai_credits_accounting` | runner-shim CLI contract, hand-pinned AWF installer drift, `apiProxy.providers` pricing 403s |

Key constants (`.github/scripts/agentic_workflow_guard.py:1064`):

```
WORKFLOWS_DIR = Path('.github/workflows')
AGENTIC_GLOB = 'pydantic-ai-*.md'
SANDBOX_PREFIX = '/tmp/gh-aw/'
DEFAULT_JOB_TIMEOUT_MINS = 30
JOB_TIMEOUT_HEADROOM_MINS = 2
```

Run as `python .github/scripts/agentic_workflow_guard.py check`, or via `test_agentic_workflow_guard.py`.

### check_api_compatibility.py
`.github/scripts/check_api_compatibility.py:1343` (157 lines). Compares the public API against a released tag with `griffecli check <package> --search <path> --against <tag> --format oneline`:

```
PACKAGES = {
    'pydantic_ai': 'pydantic_ai_slim',
    'pydantic_graph': 'pydantic_graph',
    'pydantic_evals': 'pydantic_evals',
    'clai': 'clai',
}
```

CLI: `--against <tag>` (required), `--allowlist` (default `.github/api-compatibility-allowlist.json`). Each `Waiver` needs `against`, sha256 `fingerprint`, `reason`, and `pull_request` matching `^https://github\.com/pydantic/pydantic-ai/pull/\d+$`; unwaived findings emit `::error`, waived ones `::warning`, unused waivers fail the run.

### check_http_dependencies.py
`.github/scripts/check_http_dependencies.py:1504` (90 lines). Asserts the httpx→httpx2 migration on built wheels: `httpx` appears exactly once in slim and only under `extra == "retries"`; absent from `pydantic_graph` and root wheels; `httpx2` present unconditionally; `openai` entries only under the eight extras (`openai`, `openrouter`, `bedrock-mantle`, `zai`, `snowflake`, `crusoe`, `cerebras`, `openai-realtime`, `xai-realtime`) with no extras of their own; same per-extra pattern for `google-genai` (`google`, `google-realtime`); `fastmcp-slim` pinned with `{client}` extra so `pydantic_ai.mcp` keeps its transitive legacy-httpx import working.

### ci_duration.py
`.github/scripts/ci_duration.py:1598` (913 lines). Two subcommands: `collect` (fetch one `ci.yml` run + jobs, write `ci-duration-record.json`, emit to Logfire) and `report` (post/update PR comment). Constants (`.github/scripts/ci_duration.py:1598`):

```
SCHEMA_VERSION = 2
CI_WORKFLOW_FILE = 'ci.yml'
REPORT_MARKER = '<!-- ci-duration-report -->'
BASELINE_MAIN_RUN_LIMIT = 30
BASELINE_PR_RUN_LIMIT = 60
REPORT_ROW_LIMIT = 60
SLOW_THRESHOLD_MULTIPLIER = 1.25
FAST_THRESHOLD_MULTIPLIER = 0.75
```

Baselines come from recent successful `main` + PR `ci.yml` runs (minimum 10 samples per job signature); rows classify as `normal/fast/slow/very_slow/no_baseline/not_completed`.

### Triage automation: attention monitor, router, demand, digest
- `.github/scripts/triage_models.py:8976` (135 lines) is the typed boundary: strict validation for agent-written snapshot/output files (`AgentItem.item_number` must be a positive decimal string; duplicates/over-limit fail), lenient reads for GitHub payloads. Helpers: `parse_time`, `item_labels`, `agent_items(path, model, tag, limit)`, `snapshot_candidates`.
- `.github/scripts/community_demand.py:1918` (203 lines): `snapshot` builds a bounded candidate file (unassigned issues older than 14 days, `interactions > 3`, max 8 candidates, 20 comments × 700 chars, body 2000 chars, 120 kB snapshot cap); `apply` revalidates and adds `community-backed` only for `genuine` + `high` confidence verdicts. Excluded labels include `community-backed`, `p:1/p:2`, `unplanned`, `duplicate`.
- `.github/scripts/feature_digest.py:2125` (372 lines): weekly digest of up to 5 unconsidered feature requests (`pydanty:feature` or `feature`, open, no assignee/milestone, never `digest:considered`). Snapshot cap 25 candidates / 120 kB; agent only ranks via `record_feature_pick`; `digest:considered` is applied in `finalize_picks` only after the Slack post succeeds. Model-request count covers the trailing 7 days.
- `.github/scripts/semantic_owner_router.py:4318` (656 lines): routes only triaged issues carrying `p:1-highest`/`p:2-high`; `community-backed` alone does not open the gate; PRs on gated repos are never auto-triaged.
- `.github/scripts/issue_pr_attention_monitor.py:2474` (2221 lines): classifies stale issues/PRs with a bounded reminder policy (`_SLA` 3 days, p:1 reminder 3 days, p:2 reminder 5 days, candidate limit 10, reconcile limit 25); labels `needs-maintainer-action`, `attention-pinged`, `attention-escalated`, `attention-delivered`.

### Provider health and spend monitors
- `.github/scripts/agent_provider_health.py:415` (975 lines): gates agent inference on Z.AI quota (`ZAI_QUOTA_URL`), writes a versioned `provider-health.json` (`Health` + `Quota` with `healthy/exhausted/unknown`), reconciles incidents via versioned issue-body markers (`<!-- pydantic-ai-provider-health:v1 {...} -->`), required labels `('agentic-workflows', 'pydanty:meta')`, assignee `dsfaccini`.
- `.github/scripts/agent_spend_report.py:773` (591 lines): weekly Slack waste report from each run's `agent` artifact (`agent_usage.json`, `agent_output.json` with `{"items": []}` = delivered nothing, `agent-stdio.log` with `will retry with` = whole-run retry). Caps: `JSON_READ_LIMIT` 1 MiB, `LOG_READ_LIMIT` 32 MiB, `ARCHIVE_DOWNLOAD_LIMIT` 512 MiB; alerts when zero-output rate ≥ 0.5 over ≥ 5 runs; only `schedule`-triggered runs alert on never-started agents.
- Sandbox helpers: `.github/scripts/install-sandbox-tools.sh:2428` installs `ripgrep`/`uv` into `/opt/hostedtoolcache/gh-aw-tools/current/x64/bin` + `$GITHUB_PATH`; `.github/scripts/prefetch-github-context.sh:2770`, `.github/scripts/prefetch-open-issues.sh:2845`, `.github/scripts/prewarm-pydantic-ai-runner.sh:2914` stage agent context before the firewalled container starts.

## gh-aw runner shim (`pydantic_ai_gh_aw_shim`)
`.github/scripts/pydantic_ai_gh_aw_shim/__init__.py:3053` (134 lines) registers the Claude surface:

```
_BASE_TOOLS = (
    ('Bash', bash, 'Run a shell command in the repository workspace.'),
    ('Read', read_file, 'Read a UTF-8 text file (optional line offset/limit).'),
    ('Write', write_file, 'Create or overwrite a workspace text file.'),
    ...
    ('ExitPlanMode', exit_plan_mode, 'Signal the end of planning and proceed.'),
)
MUTATING_TOOLS = frozenset({'Bash', 'Write', 'Edit', 'MultiEdit'})
READ_ONLY_SUBAGENT_TOOLS = frozenset({'Read', 'Grep', 'Glob', 'LS', 'TodoWrite', 'ExitPlanMode'})
```

`WebFetch` is a `NativeTool` (`WebFetchTool`) and `Task` is registered by the main shim via `build_claude_code_toolset(task=...)`; sub-agents get `task=None` so they cannot spawn recursively. `.github/scripts/pydantic_ai_gh_aw_shim/_backends.py:3210` delegates file/shell work to harness `ShellToolset`/`FileSystemToolset` on `$GITHUB_WORKSPACE`, with `BASH_DEFAULT_TIMEOUT = 120`, `BASH_MAX_TIMEOUT = 600`. `.github/scripts/pydantic_ai_gh_aw_shim/cli.py:3375` (1268 lines) parses the Claude CLI argv, builds the `pydantic_ai` agent on the gh-aw Anthropic proxy (placeholder bearer; real key excluded from the container), enforces `--allowed-tools`, and emits Claude `stream-json`. Single-file tools: `bash.py:3332`, `read.py:3972`, `write.py:4261`, `edit.py:3661`, `multi_edit.py:3924`, `glob.py:3740`, `grep.py:3799`, `list_dir.py:3888`, `todo_write.py:4208`, `exit_plan_mode.py:3721`, `shared.py:4074` (`MAX_TOOL_OUTPUT`, `clip_tail`, `workspace`). Entry points: `__main__.py:3191` (3-line stub calling `cli.main()`), `pydantic-ai-runner:2914` + `pydantic-ai-runner-launch.sh:2950` launcher scripts.

## Workflows
### ci.yml and quality gates
`.github/workflows/ci.yml:10730` (1804 lines): triggers `push` (`main`, tags `**` except `clai2-bleeding`) and `pull_request`; `permissions: contents: read`; PR concurrency group cancels superseded runs. The `classify` job (inline shell, no PR-authored files executed) outputs `content_only/docs_changed/clai2_only/clai2_changed/pyright_changed`; `quality` runs the `.github/scripts/test_*.py` policy suite plus the shim smoke test and the `uv lock --script .github/scripts/pydantic-ai-runner --check` freshness guard.

### Agentic (`gh-aw`) workflows
Per `.github/workflows/AGENTS.md:9326`: sources are `<name>.md` (frontmatter + prompt + `imports: shared/*.md`), locks are `<name>.lock.yml` (generated; never hand-edit; recompile with `gh aw compile` and commit both in one change). Runtime-resolved prompts under `shared/prompts/` need no recompile (fetched via `fetch-dynamic-prompt`/Logfire). Key rules restated there: `CI Review` (Z.AI, `workflow_run` after CI success, same-repo only via `eligibility` on `head_repository` + `isCrossRepository`, not `roles:`) vs `douwebot` (`bots.yml:10401` label-triggered, fork-capable `pull_request_target`, Claude Opus 5.5); any custom job named in top-level `if:` must also appear in the prompt body or `activation.needs` drops it (the `#6766` false-green); `bots.yml`/`protect-github-dir.yml` run from the base branch so self-fixes take effect only after merge; trust signal is resolved `.permission`, never head repo or `author_association`.

Active sources/locks in the chunk (each `.md` + `.lock.yml` pair):

| Workflow | Source lines |
|---|---|
| attention-triage | `.md:12519` (176), `.lock.yml:12312` (1742) |
| bug-hunter | `.md:12871` (89), `.lock.yml:12699` (1871) |
| community-demand | `.md:13159` (175), `.lock.yml:12964` (1637) |
| docs-drift | `.md:13509` (89), `.lock.yml:13338` (1869) |
| feature-digest | `.md:13795` (176), `.lock.yml:13602` (1642) |
| pr-review (`CI Review`) | `.md:14310` (451), `.lock.yml:14134` (2159) |
| provider-mapping-sweep | `.md:14727` (90), `.lock.yml:14555` (1871) |
| provider-parity-explore | `.md:14993` (90), `.lock.yml:14821` (1871) |
| regression-detector | `.md:15259` (90), `.lock.yml:15087` (1871) |
| roundtrip-sweep | `.md:15525` (97), `.lock.yml:15353` (1871) |
| stale-issues-finder | `.md:15983` (189), `.lock.yml:15626` (1804) |
| streaming-resilience-sweep | `.md:16249` (90), `.lock.yml:16155` (1871) |
| ui-security-review | `.md:16420` (207), `.lock.yml:16249` (2041) |

Maintenance/scheduling: `agentics-maintenance.yml:9775` (634, generated dispatch surface), `agent-provider-health.yml:9555` (121, `workflow_run` over all 13 agent workflows + 6 h schedule + `recover_issue` dispatch), `agent-spend-report.yml:9680` (91, Mondays 09:00 UTC to Slack), `ci-duration-report.yml:10670` (56), `after-ci.yml:9503` (48, collects `ci_duration.py` telemetry after CI), `pydantic-ai-owner-routing.yml:13975` (155), `issue-pr-attention-monitor.yml:11307` (181), `weekly-maintainer-digest.yml:19088` (78).

### Review/bot/utility workflows
`bots.yml:10401` (485), `at-claude.yml:10053` (212), `pr-guard.yml:11917` (470), `protect-github-dir.yml:12152` (156, fails `.github/` edits by untrusted authors), `package-label.yml:11852` (61), `benchmark.yml:10269` (128), `latest-versions-canary.yml:11492` (288), `clai2-bleeding.yml:11086` (83), `docs-navigation.yml:11086` (146), `link-check.yml:11728` (35) + `lychee.toml:11767` (46), `manually-deploy-docs.yml:11817` (31), `stale.yml:19055` (29), `sandbox-live.yml:16818` (106) + `sandbox-live-nightly.yml:16708` (73), `gateway-model-health.yml:11307` (67). Docs-preview helpers: `set_docs_main_preview_url.py:9187` (58), `set_docs_pr_preview_url.py:9249` (73).

### Shared prompt fragments
`shared/` supplies compiled-in fragments (`checkout.md:16882`, `engine-zai.md:16893`, `pre-steps.md:17178`, `pre-agent-steps.md:17131`, `provider-health.md:18811`, `repo-context.md:18861`, `review-context.md:18877`, `rigor.md:18930`, `security-findings.md:18960`, `tool-hints.md:19009`, `adversarial-review.md:16818`, `issue-filing-context.md:16963`, `network-vendor-domains.md:16977`, `otel-logfire.md:17100`) and runtime prompts (`shared/prompts/pydantic-ai-{bug-hunter,docs-drift,pr-review,provider-mapping-sweep,provider-parity-explore,regression-detector,roundtrip-sweep,stale-issues-finder,streaming-resilience-sweep,ui-security-review}.md:17197`–`18565`), each with Objective/verify/dedup/quality-gate sections. Truncated in-chunk: full bodies of most `*.lock.yml`, `ci.yml` past the `classify`/`quality` head, and the long monitor/guard/shim scripts — see note below.

## Security config
`.github/zizmor.yml:19170` (87 lines) ignores `cache-poisoning` on 4 workflows, `secrets-outside-env` on deployment/bot/triage workflows plus all 13 `*.lock.yml` (gh-aw injects secrets as job-level env held by the AWF proxy sidecar), and `template-injection` on `agentics-maintenance.yml` plus the same locks (expansions limited to repo visibility + repo variables).

**Covers:** `.github/ISSUE_TEMPLATE/`, `.github/actions/fetch-dynamic-prompt/`, `.github/api-compatibility-allowlist.json`, `.github/aw/actions-lock.json`, `.github/dependabot.yml`, `.github/pull_request_template.md`, `.github/release.yml`, `.github/scripts/`, `.github/workflows/`, `.github/zizmor.yml`, `.github/set_docs_*_preview_url.py`

*Truncation note: the chunk states 139 source files and truncates long bodies — among others `agent_provider_health.py` (975 lines cut at chunk line 770), `agent_spend_report.py` (591 lines cut at 1061), `agentic_workflow_guard.py` (1315 lines cut at 1340), `ci_duration.py` (913 lines cut at 1915), `issue_pr_attention_monitor.py` (2221 lines cut at 2607), the `*.lock.yml` files (~1600–2100 lines each), and `ci.yml` (1804 lines) past its head. Claims above use only the visible heads/excerpts; cut tails are not described.*
