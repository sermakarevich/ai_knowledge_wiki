[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Two-Tier Skill Metadata Block
**In one sentence:** The SkillsBench task standard uses a two-tier metadata block — a closed vocabulary tier for benchmark-wide classification plus an open tier for authoring flexibility — enforced at review time rather than parse time.
## Key points
- The closed tier contains six fields: category, task_type, modality, interface, skill_type, and difficulty, drawn from controlled vocabularies.
- Two closed-tier fields — category and difficulty — correspond to the benchmark taxonomy in Appendix M.9.
- The open tier consists of tags and free-form Skill names, preserving authoring flexibility alongside the controlled classification.
- Metadata is parsed as a free-form mapping with no load-time enumeration check, keeping authoring lightweight.
- Off-taxonomy values are surfaced during review rather than rejected by the parser.
- The resulting benchmark-wide classification is what the per-domain breakdowns are computed over.
---
## Closed tier
**Covers:** Two-tier skill metadata block format (chunk 09, metadata-block paragraph)

The chunk states, verbatim:

> "The metadata block is two-tier. A closed tier—category, task_type, modality, interface, skill_type, and difficulty—draws from controlled vocabularies, of which category and difficulty correspond to the benchmark taxonomy of Appendix M.9; an open tier (tags and free-form Skill names) preserves authoring flexibility."

Enforcement mechanism:

> "The closed tier is enforced at review time rather than at parse time: metadata is parsed as a free-form mapping with no load-time enumeration check, so off-taxonomy values are surfaced during review rather than rejected by the parser."

Stated purpose: "keeps authoring lightweight while still yielding the benchmark-wide classification over which the per-domain breakdowns are computed."

## Co-extracted context in this chunk: explicit network policy (C.3)
**Covers:** C.3 Explicit Network Policy

Because uncontrolled network egress confounds deterministic verification, egress is declared with one enumerated field:

- `network_mode ∈ {no-network, public, allowlist}`, rather than a coarse on/off boolean.
- `allowlist` mode requires a non-empty `allowed_hosts` list — a parse-time error otherwise — so an allowlist declaration is never left under-specified.
- A task with data baked into the container image declares `no-network`; a task needing a fixed external service declares `allowlist` with the specific hosts.

## Co-extracted context in this chunk: verifier strategies (C.4)
**Covers:** C.4 Verifier Strategies, Table 4

A verifier strategy is selected by a `type` field, either in the verifier block of `task.md` or in an optional `verifier/verifier.md` manifest, where the same strategy is spelled `script` rather than `test-script` (Table 4). Absent a manifest, the configuration's `verifier.type` selects the default `test-script` path, which runs `verifier/test.sh` and reads pass/fail from `reward.txt` (or structured `reward.json`).

Table 4 as given in the chunk (SKILLSBENCH uses test-script exclusively):

| Strategy | Reward source | In SKILLSBENCH |
|---|---|---|
| test-script | test.sh → reward.txt/json | all 87 tasks |
| llm-judge | rubric-scored deliverables | not used |
| reward-kit | external reward entrypoint | not used |
| agent-judge | judged transcript | not used |
| ors-episode | episode evidence → reward | not used |

Additional claims in chunk: `test-script` is the only strategy the 87 tasks use, keeping measurement free of LLM-as-a-judge variance (§3); the remaining strategies exist for task classes a deterministic script cannot decide and are part of the standard but not of this benchmark; unscored, stale, or rate-limited rows are treated as incomplete coverage, while timeout rows enter only when healthy replacements are unavailable and are scored as failures.

## Co-extracted context in this chunk: experimental setup (D.1–D.6)
**Covers:** D Experimental Setup Details (D.1 overview, D.2–D.6)

- Latest aggregate targets a fixed 9,396-slot frame (18 configurations × 87 tasks × 2 conditions × 3 trials), with 9,396 selected public result files currently available; all runs use temperature 0.
- Primary metric is task-macro pass rate following Terminal-Bench: verifier-scored pass/fail outcomes averaged over repeated trials within each task, then averaged across the fixed 87 tasks.
- Reported effects: absolute Skills improvement and normalized gain `g = (passskill − passvanilla)/(1 − passvanilla)`; `g` is interpreted alongside absolute deltas to avoid ceiling-effect artifacts.
- Four harnesses evaluated: OpenHands (open-source terminal agent harness), Claude Code, Gemini CLI, and Codex CLI; Table 5 lists 18 model–harness configurations each with 261/261 selected no-Skills / curated-Skills result files out of 261 possible per condition.
- Skill structure: each Skill is a directory with required `SKILL.md` (YAML frontmatter + instructions) and optional `scripts/` and `references/`; frontmatter specifies name and one-line description used for discovery.
- Self-generated condition detail present in this extraction (creator + solver sessions, Table 6 deltas) is covered by page `10-self-generated-skills.md`; representative numbers co-present here include Claude Code Opus 4.7 (No Sk. 43.0, Self-Gen 34.9, ΔG −8.1, Curated 61.2, ΔS +18.2), Codex GPT-5.5 (46.8, 35.5, −11.3, 66.5, +19.7), Gemini CLI Gemini 3.1 Pro (36.0, 24.5, −11.5, 60.8, +24.8).
