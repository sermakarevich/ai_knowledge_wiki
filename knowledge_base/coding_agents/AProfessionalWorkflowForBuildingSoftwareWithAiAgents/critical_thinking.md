> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Source: https://medium.com/@ribrewguy/a-professional-workflow-for-building-software-with-ai-agents-4d9697dba66f
## Claims vs. evidence
- Claim: non-trivial agent failures are process collapse, not model weakness.
- Evidence offered: requirements mutate mid-implementation while agents keep coding.
- Evidence offered: architecture gets "simplified" for speed, violating forbiddens.
- Evidence offered: learning stays siloed in one agent; context evaporates between sessions.
- Evidence offered: humans lose decision rationale; "the code usually worked. That was the problem."
- Assessment: vivid practitioner anecdotes (including merges to main without UAT), but n=1.
- Gap: no baseline, no controlled comparison, no defect or rework-rate measurement.
- Claim: only mandatory, authoritative process shapes agent behavior; suggestions are ignored.
- Evidence offered: asserted from repeated practice, not from an ablation or prompt-order test.
- Assessment: directionally consistent with instruction-following experience, but overstated as a law.
- Claim: encounter order of intent, constraints, and execution instructions affects reasoning.
- Assessment: plausible and worth testing, yet presented without examples or experimental support.
- Claim: the five-layer hierarchy plus stop-and-escalate prevents quiet goal reinterpretation.
- Evidence offered: design rationale and Beads/CASS mechanics, not outcome data.
- Claim: alignment tax up front beats rework tax later; hands-on training beats tool access.
- Evidence offered: metaphor plus a McKinsey citation on enablement, without reproduced numbers.
- Assessment: strong as operating hypotheses for multi-session work; weak as proven tradeoffs.
## Genuinely new vs. repackaged
- New emphasis: AGENTS.md as law, not guidance, with kickoff declarations and pre-flight checks.
- New emphasis: execution gates plus escalation and self-correction requirements.
- New rule: process violation invalidates work even when output is technically correct.
- Useful distinction: organizational intent (Jira/Linear/Asana) vs. executable intent (Beads).
- Useful rule: PM tasks inform PRDs and priority but do not map 1:1 to beads, by design.
- Useful mechanism: bead as execution contract linking PRDs, constraints, design, acceptance.
- Useful gate: no DESIGN on non-trivial beads means incomplete, even if code runs.
- Repackaged: /specs/prd, /specs/architecture, /specs/features as immutable guardrails.
- Repackaged: /policies for commit, MCP/tool, and stack rules keeping AGENTS.md tight.
- Repackaged: CASS as durable procedural memory — 1-3 concise rules, helpful/harmful tags.
- Repackaged: project-scoped memory by default, global memory as the exception.
- Synthesis is the contribution: intent defined, constraints enforced, execution tracked, learning retained.
## Weaknesses and blind spots
- Single-author, single-stack evidence: Nuxt starter repo and author Jira history.
- Missing validation for Java services, data pipelines, multi-team, or regulated settings.
- No cost accounting for DESIGN requirements, gates, CASS I/O, and human review latency.
- No triage rule for when lightweight tasks may use a thinner path without reviving ambiguity.
- Governance under-specified: approvers, blast-radius review, and cross-layer conflict resolution.
- Escalation stated without SLA, queueing, on-call load, or deadlock handling.
- Tooling tension: "no exact stack needed" versus Beads-CLI and CASS-CLI specific mechanics.
- Minimum-viable emulation is sketched, not demonstrated outside the reference repo.
- Security gaps: secrets, data access, PII, sandboxing, and untrusted-spec injection lack depth.
- Memory risks: immutable specs plus durable rules can fossilize wrong constraints.
- Missing: pruning, expiry, contradiction-resolution, and quality bar for CASS entries.
- Rollout advice says "never piecemeal," which fits a pilot repo but not enterprise adoption.
## Applicability
- Fits multi-session, multi-agent, architecture-sensitive, hard-to-review work.
- Fits platform and service evolution where silent simplification causes lasting damage.
- Fits less for single-shot, throwaway, or exploratory spikes where ceremony dominates.
- Needs translation for Java and data contexts: schema, migration, and backfill gates.
- Needs deterministic verification gates beyond human-legible design and acceptance text.
- Staged adoption needs explicit glue ownership if teams cannot swallow the whole system at once.
- Training model transfers well: workshops, live agent sessions, real-failure walkthroughs.
- **Relevance to my work**
  - AI/ML engineering: make authority-before-autonomy and escalation-over-improvisation harness defaults.
  - AI/ML engineering: require acceptance signals and stop-when-intent-unclear before expensive runs.
  - Agentic systems: use execution contracts binding intent, constraints, design, and acceptance.
  - Agentic systems: keep orchestrator instructions short, pointing to versioned policy files.
  - Agentic systems: scope procedural memory per project; promote to global only with review.
  - Elisity data platform: separate executable intent from Jira/Linear organizational intent.
  - Elisity data platform: encode pipeline, schema, and deployment forbiddens in architecture specs.
  - Elisity data platform: add data-quality, migration-safety, and rollback gates to each contract.
## What this changes
- Treats AGENTS.md as reviewable product: short, versioned, with checks and gates.
- Makes design a blocking artifact rather than optional documentation.
- Shifts memory from transcripts to a few durable procedural rules per task.
- Adds inline helpful/harmful signals so future agents inherit sharp edges.
- Reframes adoption as systems-plus-training, not tool installation.
- Encourages joint review of beads, specs, policies, and memory entries.
- Replaces "how powerful is the agent" with "what happens when it is wrong."
- Moves leverage from impressive demos to dependable engineering discipline.
## Verdict
- Diagnosis is strong and the system coheres; measurement and edge cases are thin.
- Borrow the ladder, contracts, gates, and scoped memory without forking the Nuxt stack blindly.
- Run a bounded pilot in one repo, then measure rework, escalation quality, and cycle time.
- If the pilot cannot show less silent drift and faster recovery, do not scale it.
- Call: **trial**
