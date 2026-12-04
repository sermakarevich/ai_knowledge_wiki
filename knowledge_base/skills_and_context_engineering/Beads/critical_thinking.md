> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: steveyegge/beads

Scope note: this analysis rests only on the digest and wiki pages, which were built from the repository itself (README, code, docs, tests). No outside benchmarks, user reports or issue threads were consulted, so claims about real-world agent performance cannot be checked here.

## Claims vs. evidence

- **Claim: Beads gives agents "persistent, structured memory" so they handle long-horizon tasks without losing context** (README.md:15). Evidence in the repo is about *mechanism*, not *outcome*. There is a graph, a ready queue, atomic claim and `bd prime` injection. There is no measurement that agents using Beads finish longer tasks or lose less context than agents using a plain markdown plan. The claim is plausible, but it is not demonstrated.
- **Claim: the CLI + hooks route costs about 1-2k tokens against 10-50k for MCP schemas** (beads-mcp README). This is a useful number, but it is the project's own figure with no method shown in the pages I read. It is also a comparison against its own MCP wrapper, not against other trackers.
- **Claim: hash-based IDs and Dolt cell-level merge give "zero conflict"** (README.md:70-77). IDs not colliding is solid. "Zero conflict" is too strong: the repo ships a runbook for resolving Dolt conflicts (`dolt_conflicts_resolve --ours/--theirs`) and a merge rule that auto-resolves only `kv.memory.` keys. So conflicts exist and are handled by hand.
- **Claim: "Compaction" / semantic memory decay saves context.** It is listed as a feature, but nothing in the digest shows how summaries are made, how often they lose needed detail, or how this is tested.
- **Quality claims for the code itself are well supported.** Differential tests against a pinned v0.49.6, against the previous build (Oracle A), a conformance suite, a migration-hygiene script, and release gates that refuse to count a SKIP as a PASS. These are strong evidence of engineering care, though they prove "the CLI did not change", not "agents work better".

## Genuinely new vs. repackaged

**Genuinely new or unusually well done**
- Using Dolt (a SQL database with git-style branching and merge) as the issue store. Cell-level merge plus push/pull to a git remote is a real answer to "many agents on many machines edit the same task list".
- The agent-shaped surface: `--json` everywhere, `bd ready` as "work with no open blockers", atomic `--claim` (compare-and-set of assignee + status, idempotent for the same actor).
- `bd prime` as the single source of truth, with hooks at `SessionStart` and `PreCompact` (and Codex `PostCompact`). Cutting `SKILL.md` from 3,306 to ~500 words is a concrete, sensible context-engineering move.
- A mutation journal with typed truncation errors, so consumers must choose between resuming and rebuilding rather than silently missing events.

**Repackaged**
- Dependency-aware issue tracking, epics and sub-tasks, labels, comments, tracker adapters for Linear/Jira/GitHub: all standard issue-tracker ideas.
- "Memory" via `bd remember` is a keyed note store held in a config table. Useful, but it is a key-value file with sync, not a new memory architecture.
- The formula/molecule/wisp workflow templates are a TOML workflow engine, similar in spirit to CI pipelines.
- Plugin packaging (one skill tree, three manifests) follows the common skills pattern.

## Weaknesses and blind spots

- **Size and surface area.** 108 top-level commands, about 1,371 source files in `cmd/bd`, Bazel plus Go builds, three storage-contract packages. For a tool whose pitch is "simple memory for agents", this is a lot to understand and to trust.
- **Dolt dependency and operational weight.** Embedded mode is single writer; multi-writer needs an external `dolt sql-server`. A schema skew guard exists because a stale binary can fail with "cryptic SQL errors". Upgrades on remote-backed databases need exactly one designated clone to migrate. That is real ops burden for what agents see as a to-do list.
- **Fragile points are admitted in the code.** `ParseClaimConflict` is a "string-coupled shim"; the `backend`, `schema` and `beadserrors` packages are all EXPERIMENTAL and outside the compatibility promise; the SQLite extension example is a "legacy pattern". The project has already changed storage backends once, which is a risk signal for anyone building on it.
- **Test gaps are stated openly.** Oracle A's green result covers only `IN_SCOPE_CMDS`; tie-break ordering and minted IDs are ungated. Conformance covers 51 of 98 core methods in the portable half. A leak of 101 Dolt containers over six days shows test infrastructure is itself a source of bugs.
- **No evidence on agent behaviour.** Agents must be told by `AGENTS.md` not to use markdown TODOs. Nothing here shows how often they obey, how they cope with a stale `bd ready`, or what happens with many agents racing to claim.
- **Security surface.** An HTTP API (`bd serve`) with a DNS-rebinding Host allowlist, hooks that run scripts from `.beads/hooks/`, and a curl-pipe-bash installer. The project handles these with care, but it is more attack surface than a markdown file.
- **Bus factor and governance.** Repo owner moved between `steveyegge` and `gastownhall`; winget has two package ids (current and legacy). Tied to the "gt" ecosystem (formats exist so `gt` can render issues).

## Applicability

Beads fits best where several coding agents work on one codebase for days, and humans want an auditable task graph. It fits less where a single agent runs one short session; there a markdown checklist is cheaper.

**Relevance to my work**

- **AI/ML engineering**
  - Good test bed for "plan as data, not prose": a typed graph lets me measure plan quality (blocked tasks, discovered-from links, closure rate) instead of reading text.
  - The `bd ready --json` / claim / close loop is a clean pattern for a ralph-style one-task-per-loop harness, with the claim giving natural idempotence.
  - Its differential testing (new build vs. reference build, scoped honestly) is a method worth copying for evaluating changes to ML pipelines.
- **Agentic systems**
  - Compare directly with how `af` (agentic_factory on Temporal) and the beads queue in `ai show af/add_task` track work. Beads' advantage is dependency edges and `ready`; Temporal's is durable execution and retries. They solve different halves.
  - `bd prime` plus `SessionStart`/`PreCompact` hooks is a ready-made answer to context loss on compaction; the idea can be reused without the tool.
  - Lazy tool discovery and result compaction in `beads-mcp` match known context-engineering guidance and are worth borrowing for my own MCP servers.
- **Elisity data platform**
  - Not a data-platform component. Possible use is internal: tracking multi-step agent work on pipelines (athena queries, data-quality fixes) with dependencies between steps.
  - Stealth mode keeps tasks out of company repos, which matters for any customer or network-data work. Check whether a Dolt remote or its data would need security review before use.
  - The journal replay pattern (seq-ordered, typed "truncated" error, rebuild vs. resume) is a good design reference for event consumers on a data lake.

## What this changes

- It raises the bar for what "agent memory" should mean in a coding harness: not a chat summary, but a queryable, mergeable, dependency-aware store with atomic claims.
- It confirms a direction: put the stable instructions in one generated source (`bd prime`), keep skills thin, and reload at session start and before compaction.
- It lowers my confidence in the "just use markdown plans" default for multi-agent work, though not for single-agent work.
- It does not change how I would evaluate agent memory: I would still want a measured before/after on task completion, which this repo does not give.

## Verdict

Beads is a carefully engineered, unusually well-tested tool built around a good idea (git-like merge for a shared agent task graph), but it is heavy, still changing under the surface, and unproven by outcome data. The right step is a small bounded experiment, not a rollout: one repo, two or more agents, compare against a markdown plan on task completion and rework. Borrow the `bd prime` hook pattern and typed-journal design regardless of the result.

**trial**
