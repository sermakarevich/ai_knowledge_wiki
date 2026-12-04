[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# First: There Are at Least Three Kinds of "Skill"
**In one sentence:** By autumn 2026 "skill" has split into document skills (SKILL.md folders loaded on demand), code skills (Python procedures), and parameter skills (weights/LoRAs), and the survey follows document skills through a write→install→select→execute→learn→accept→govern lifecycle where progressive disclosure solves fit, paired with/without testing solves worth, and runtime control solves execution drift.
## Key points
- "Skill" covers three layers that convert into each other: document skills (SKILL.md + scripts/, references/, assets/), code skills (Python procedures issuing NetHack actions), and parameter skills (one LoRA per task in READ; document skills turned into training environments in SkillGym).
- The agentskills.io format is deliberately thin: only name (1–64 chars, must match parent directory) and description (1–1024 chars) are required, startup loads ~100 tokens per skill, full SKILL.md loads on activation (recommended under 5000 tokens / 500 lines), and execution reliability is left to the model.
- SkillSpector found 26.1% of 31,132 analyzed skills contain vulnerabilities and 5.2% show likely malicious intent across 71 patterns in 17 categories, with a risk score above 51 meaning "do not install."
- NVIDIA's Trust Pipeline requires five evidences: SkillSpector report + schema/license/PII/Unicode checks (safe?), semantic overlap check (duplicate?), sandboxed with/without runs recorded in BENCHMARK.md (useful?), skill card (what/who?), and detached signature skill.oms.sig (untampered?).
- Progressive disclosure (frontmatter first, load_skill on demand) prevents the crash that eager full-text loading hits on every rollout at library size 100, and saves 81.7% of tokens with Qwen3-14B at size 50 at the cost of more calls and slightly higher latency.
- SkillDelta shows descriptions plus self-selection are not enough — agents self-enable on over 91% of tasks in 14 of 15 panels — while paired with/without history beats random activation in all 15 settings by 4.3 points on average (3.72 from allocation across task groups, 0.61 from within-group selection).
- HEXIS compiles document skills into extended finite state machines run by a runtime, beating Skill + ReAct by 16.2 points on average in 15 of 16 settings and cutting execution tokens 38.4%–88.9% with Qwen3.8-27B; rendering the same machine as text loses 16.8 success and 28.0 compliance points, proving the gain is runtime control.
- CodeHack's 78 Python NetHack skills nearly triple zero-shot progression over 14 models while cutting inference cost 86% and tokens 74% (5.1× fewer model calls), but mixed primitive+skill control keeps 95% of progression at 2.3× cost and degrades less when a skill family is removed.
---
## Three kinds of "skill"
| Kind | Definition in chunk | Examples / scope |
|---|---|---|
| Document skills | Agentskills.io kind — a directory with a SKILL.md, optionally scripts/, references/, assets/ | Progressive Disclosure, SkillDelta, HEXIS, SkillOpt, SAGE, SkillSpector deal with these; SkillEvoReg's definition is broader, covering instructions, procedures, code, and structured resources |
| Code skills | In the Abstraction Ladder paper, a skill is a Python procedure issuing sequences of low-level NetHack actions | "Remark 2.1 notes this is related to, but different from, skills as 'agentic markdown files'" |
| Parameter skills | Capability in weights | READ trains one LoRA adapter per task and combines them in one model; SkillGym turns human-written document skills into training environments, so capability lands in the weights |

They convert into each other: "documents can be compiled into state machines (HEXIS), turned into training data (SkillGym), or rebuilt with the policy (RLHarness)." The survey mostly follows document skills.

Numbers come from the papers or official pages; most papers are late-September 2026 preprints with different benchmarks and protocols, so numbers across papers are not directly comparable. Paragraphs marked "Analysis" are the author's judgment.

## The map: write → govern
| Stage | Question it answers |
|---|---|
| Write | format, body length, when to split files |
| Install | is it safe, non-duplicate, useful, untampered |
| Select | which skill to load, and whether loading it adds value |
| Execute | let the model "follow the instructions," or let a runtime own the procedure |
| Learn | can skills be optimized, trained into models, evolved with the policy |
| Accept | on what basis an automatic edit gets merged |
| Govern | distribution, migration, retirement |

## Write: a minimal format
Two frontmatter fields are required: `name` (1–64 characters, lowercase letters, digits, hyphens; must match the parent directory) and `description` (1–1024 characters, saying what the skill does and when to use it, with keywords that help agents spot relevant tasks). Optional: `license`, `compatibility` (up to 500 characters on environment needs), `metadata`, and the experimental `allowed-tools` (pre-approved tools; support varies by implementation).

Progressive disclosure staging:

- Startup: only each skill's name and description load, about 100 tokens.
- Activation: the full SKILL.md loads, recommended under 5000 tokens and 500 lines.
- As needed: files in scripts/, references/, assets/ load only when needed, with references one level deep.

The overview page frames this as discovery, activation, execution, and says the format was developed by Anthropic and released as an open standard. `skills-ref validate` checks frontmatter and naming.

> "The format is deliberately thin: it specifies how a skill is discovered and almost nothing about how it is executed; the body has no format restrictions." — Analysis

Community example: addyosmani/agent-skills organizes 25 skills into a define–plan–build–verify–review–ship flow with 9 slash commands (such as /spec, /plan, /build, /ship); skills also activate based on the work at hand — designing an API triggers api-and-interface-design. Roughly, a skill is "the part of AGENTS.md loaded only when needed."

## Install: scan, deduplicate, evaluate, sign
A skill can hold scripts and ask the agent to run commands, read files, call tools, or fetch remote content; NVIDIA's docs call skills a new supply-chain surface.

SkillSpector (NVIDIA's open-source scanner): in a 31,132-skill analyzed subset, 26.1% contain vulnerabilities and 5.2% show likely malicious intent. It covers 71 patterns in 17 categories, including prompt injection, data exfiltration, privilege escalation, supply chain, memory poisoning, and MCP tool poisoning. It runs fast static analysis plus optional LLM semantic evaluation, and outputs terminal, JSON, Markdown, or SARIF for CI. A risk score above 51 means "do not install." As an MCP tool, scan_skill reports whether an LLM was used, so a static-only low score is not mistaken for a full verdict.

NVIDIA Trust Pipeline — five questions, each with one piece of evidence:

| Question | Evidence |
|---|---|
| Safe to run? | The SkillSpector report, part of SkillEvaluator's first tier, which also checks schema, license, PII, and Unicode safety |
| Already in the catalog? | Tier two, semantic overlap against existing skills, so one capability is not published under two names |
| Does it improve output? | Tier three: real agents run the same tasks in a sandbox with and without the skill; the per-dimension difference is its measured contribution, recorded in BENCHMARK.md |
| What does it do, who owns it? | The skill card |
| Is what shipped what was reviewed? | A detached signature over the directory, skill.oms.sig |

> "A skill can pass every security check and still make an agent worse; a skill that does not improve performance should not ship, whatever its security score."

Pitfall: the addyosmani README warns that `npx skills add` for a single skill copies only skills/<name>/, not the repo-level references/; the skill works, but shared-checklist paths break. Analysis: inter-skill dependencies are mostly implicit; "installed" is not "installed completely."

## Select: load on demand, then ask whether to inject
Workday report (eager full disclosure vs. progressive disclosure with frontmatter first and load_skill on demand) on a controlled skill-retrieval task:

- At library size 100, eager loading crashes on every rollout (crash meaning context overflow or malformed output).
- With Qwen3-14B at size 50, progressive disclosure saves 81.7% of tokens.
- Cost: more model calls and slightly higher latency; average retrieval quality improves.
- Open questions: how many skills a task needs, which supporting files to load, which skills are safe to include.

SkillDelta (does it help, not just does it fit): skills often bring no benefit, can lower success, and cost tokens. Method: paired runs of the same agent with and without a skill to estimate the success gain, then transfer historical gains to new tasks with a local predictor, without retraining. Across five benchmarks and three agents (15 settings), paired history ranks gains better than skill-assisted outcomes alone in 12; at matched skill-use rates SkillDelta beats random activation in all 15, by 4.3 points on average — 3.72 from allocation across task groups, only 0.61 from selection within groups.

> "Asked to judge for itself, the agent enables the skill on over 91% of tasks in 14 of 15 panels — nearly 'always on'." Analysis: "A good description plus self-selection solves 'findable,' not 'worth it'; the latter needs with/without data, the same idea as NVIDIA's tier three."

## Execute: from following the manual to a runtime that owns the procedure
Default Skill + ReAct: at each step the model infers the next action from the skill and history. HEXIS argues this couples applying knowledge with controlling the procedure; each step can deviate, and over many steps cumulative deviation compounds multiplicatively.

HEXIS: compiles a skill into an extended finite state machine. Knowledge stays in each state's local instructions, where the model reasons and generates; ordering, branching, repetition, and termination become explicit guarded transitions run by the runtime. The compiler drafts a machine from the skill and tool interfaces, then uses development traces to add missing operations and dependencies; each update must pass static checks and replay of the current and all previously accepted traces.

Results: across four benchmarks and four executors, HEXIS beats Skill + ReAct by 16.2 points on average, in 15 of 16 settings; with Qwen3.8-27B it cuts execution tokens by 38.4%–88.9%.

| Comparison | Numbers |
|---|---|
| Same machine rendered as text prompt vs. runtime execution | Lowers success and full compliance by 16.8 and 28.0 points on average — the gain comes from runtime control, not rewritten text |
| SpreadsheetBench: SkillOpt-optimized skill run by HEXIS vs. run natively | 84.2% at 69k tokens per task vs. 59.6% at 257k |
| Limits | Branches absent from both document and traces are missing; replay validates only recorded paths |

Code skills (CodeHack, 78 Python skills for NetHack; primitives-only vs. skills-only vs. mixed):

- Over 14 models zero-shot, skills nearly triple progression and cut inference cost per episode by 86% and tokens by 74%, because CPU-side code takes many environment steps, cutting model calls by an average factor of 5.1.
- Mixed control keeps 95% of skills-only progression at 2.3× the inference cost, and suffers less when a skill family is removed.
- In RL at equal budget, dungeon-level gains for skills-only and mixed are 7.2× and 8.6× those of primitives-only.

Analysis: both say recurring local control decisions should not be re-derived by the model each time; HEXIS keeps the document as source while CodeHack needs code first, plus a path back to primitives.

**Covers:** three layers of "skill" and the write→install→select→execute→learn→accept→govern lifecycle map (chunk 01: intro split, three kinds, map, Write, Install, Select, Execute sections).
