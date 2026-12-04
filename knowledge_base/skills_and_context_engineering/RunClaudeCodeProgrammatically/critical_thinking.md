> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Run Claude Code programmatically - Claude Code Docs

This is vendor documentation, not research. It makes few claims that need proof. The useful question is how much of the behaviour it describes you can rely on, and what it leaves out.

## Claims vs. evidence

- **"Same tools, agent loop, and context management that power Claude Code."** This is a statement about architecture. The page offers no benchmark, no comparison to the interactive mode, and no list of what differs. It is true by construction (same binary), but "same quality" is not shown.
- **`--bare` gives "the same results on every machine."** This is overstated. Bare mode removes local config (hooks, MCP, CLAUDE.md, memory). It does not remove model non-determinism, version drift, or API-side changes. It makes the *context* reproducible, not the *output*.
- **`--bare` "will become the default for -p in a future release."** This is a promise with no date. It also means scripts that rely on today's behaviour (auto-loaded CLAUDE.md, skills) will break silently later. The docs themselves say bare mode changed in v2.1.286, so the contract is still moving.
- **`--json-schema` returns "validated" output.** The page says `format` keywords are accepted but not enforced. So "validated" means structural validation only. An email-format field can still hold garbage.
- **Cost fields (`total_cost_usd`).** The docs admit these are client-side estimates that "can differ from the actual bill". Fine as a guardrail; not usable for chargeback.
- **Evidence type.** All claims are assertions plus command snippets. There are no measured latencies, failure rates, or retry statistics. The many "before v2.1.xxx" notes are the strongest evidence that the behaviours are real, because they are fixed bugs.

## Genuinely new vs. repackaged

**Repackaged**
- `-p`, `--output-format json`, `jq` piping and exit codes are standard Unix CLI practice. Piping a diff into a "typo linter" is a one-line shell idiom.
- `--continue` / `--resume` is session chaining, which every chat API already has through message history.
- Streaming JSON-lines events are the normal pattern for any LLM client.

**Genuinely useful or new**
- Operational detail that is rarely documented: SIGTERM gives exit code 143 and leaves the turn unrecorded; background tasks die about 5 seconds after the result; a 10 MB stdin cap; a 10-minute background wait ceiling.
- Failure signals built for CI: `plugin_errors` and `mcp_server_errors` in `system/init`, `api_retry` events, and `permission_denials` in the result. A broken MCP server otherwise lets the run "exit cleanly" while doing less than you asked.
- `--permission-prompts none` and `dontAsk` as explicit "no human here" modes.
- Resuming from a `.jsonl` transcript path, which lets you move or archive conversations as files.
- The `capabilities` array for feature detection instead of version comparison.

## Weaknesses and blind spots

- **Security default is weak.** Without `--bare`, `-p` runs hooks from `.claude/settings.json` and connects `.mcp.json` servers in a folder you never trusted, with no trust dialog. Running it on a cloned untrusted repo is a code-execution path. The docs state this plainly but only as a side note, not as a warning.
- **Permission model is hard to reason about.** Behaviour depends on the starting mode ("can be auto"), whether Bash is "dropped as a broad allow rule", and rule syntax where a space before `*` changes meaning (`git diff *` vs `git diff*`). This is a footgun for unattended runs.
- **Version fragmentation.** Features are gated at v2.1.205, .211, .219, .223, .259, .261, .275, .283, .286. A CI image with an older CLI gets "unknown option" errors or old, silent behaviour (e.g. invalid schema ignored before v2.1.205). There is no stability or deprecation policy on the page.
- **No guidance on the hard problems:** cost caps per run (no `--max-budget` discussed), timeouts for the model itself, rate-limit strategy across parallel jobs, retries of a whole failed run, idempotency, and prompt-injection risk when piping untrusted text (build logs, PR diffs) into an agent with Edit/Bash rights.
- **Auth is awkward.** Bare mode ignores OAuth and keychain, so subscription users must switch to API keys. This hides a cost and billing change.
- **Observability stops at events.** No tracing, no standard log format, no OpenTelemetry mention on this page.
- **Session storage is local.** `--resume` works "on this machine". Stateless CI runners or containers lose sessions unless you persist transcripts yourself.
- **Scope.** Only the CLI is covered; the SDK (the actually programmatic option) is deferred to other pages.

## Applicability

The page is practical for anyone who wants an agent as a command in a pipeline. It is less useful as a design guide: it says how to call the tool, not when an agent loop is the right tool.

**Relevance to my work**
- **AI/ML engineering**
  - `--json-schema` plus `structured_output` is a cheap way to get typed extraction or labelling from a coding agent. For pure classification, `jev` is still cheaper and gives calibrated probabilities; use Claude Code only when file/tool access is needed.
  - `total_cost_usd` per run is a handy signal for tracking experiment cost, with the caveat that it is an estimate.
- **Agentic systems**
  - This is the interface that `af` jobs and distill workers (like this one) already depend on. The relevant details are exit code 143 on SIGTERM, the 10-minute background wait ceiling, and `--continue`/`--resume` for multi-step jobs.
  - Gating on `plugin_errors` / `mcp_server_errors` would catch jobs that run without the `elisity-kb` or other MCP tools and fail quietly.
  - Use `--bare` plus explicit `--mcp-config` and `--settings` so worker behaviour does not depend on the host's `~/.claude`.
  - Use `--permission-prompts none` for unattended beads tasks so nothing blocks waiting for a human.
- **Elisity data platform**
  - Possible uses: scheduled agents that run `athena` queries and return schema-checked summaries; a CI "linter" over SQL or pipeline diffs; log triage over piped error files.
  - Constraints: allow-list narrowly (`Bash(athena *)`-style prefixes, no broad `Bash`); treat customer or network data piped in as untrusted input; keep credentials out of the prompt; confirm any internal-data policy before sending data to an external API.

## What this changes

- Treat `claude -p --bare` as the default recipe for any scripted or worker call, now, rather than waiting for it to become the default. Pin the CLI version in images.
- Add a standard wrapper that: checks `system/init` for `*_errors`, reads `permission_denials`, records `total_cost_usd` and `session_id`, and maps exit codes (0, non-zero, 143).
- Stop relying on ambient `CLAUDE.md`, skills and memory inside automated jobs. Pass them explicitly, which also makes jobs testable.
- Do not change how we choose between agent and classifier: keep cheap judges for labelling and use the agent only where tools are needed.
- Add a note to the knowledge base on the unattended-run security risk (unbare `-p` runs repo hooks without a trust prompt).

## Verdict

A solid, honest operations reference with real value in its failure-mode details, but it is thin on cost control, security guidance and stability guarantees, and it fast-moves with version gates. Worth adopting selectively in existing agent pipelines, with a wrapper that enforces the checks the docs leave to the reader.

**trial**
