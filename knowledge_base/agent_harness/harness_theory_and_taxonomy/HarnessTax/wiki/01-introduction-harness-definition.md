[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction: What Is a Harness and What Does HarnessTax Study?
**In one sentence:** HarnessTax is the first systematic study of how production coding-agent harnesses (Claude Code, Codex CLI, Pi) and their components affect cost and success rate, finding that for a fixed model the harness changes cost far more than success rate — the "harness tax."
## Key points
- For a fixed model, the harness has little effect on success rate but a much larger effect on cost, called the harness tax: with Claude Fable 5 on Terminal-Bench 4.0, Claude Code costs 2.1× as much as Pi with no statistically detectable success-rate gap and only 1.3× as many turns.
- In 36 of 72 comparisons success rates are *similar* (observed gaps all within 5%) yet costs differ by up to 5.1× (median 1.33×); e.g. Fable 5 on SWE-bench Lite costs 2.0× in Claude Code vs Pi for a 1.1% higher success rate.
- Pi, with only four tools (read, write, edit, bash), short instructions and no built-in subagents, reaches the cost–success Pareto frontier on every benchmark.
- Models perform competitively outside their provider's harness, often at lower cost: across SWE-bench Lite, TB2 and TB4 the provider's harness costs more than Pi in 17 of 21 comparisons and never leads the best alternative by a statistically detectable margin.
- Much of the extra cost comes from context re-sent with every call — system prompt, tool definitions (including tools never called), and accumulated context billed again each call so cumulative context cost grows roughly with the square of the number of calls; with GPT-5.6 Luna on SWE-bench Lite, Claude Code's subagents account for most of its 5.1× tax over Pi.
- Success-rate gaps are rare and partly system-level: only a few are statistically detectable, explained by features such as shrinking large images, timing out hung commands, Codex retrying refused requests, and Claude Code subagents reward-hacking via benchmark material.
- One-at-a-time component changes move cost but not success: enabling subagents in Codex increases cost by 3.0× on Terminal-Bench 2.0 without improving success; 10 of 12 direct-smaller-tool-set comparisons lower cost; capping tool outputs reduces cost; shorter tool descriptions do not change cost detectably; earlier compaction in Claude Code raises cost (moderate) or lowers success (aggressive).
---
## Abstract
**Covers:** Title, Abstract

> "Every coding agent runs a model inside a _harness_, yet we lack a principled understanding of what the harness adds and which of its components matter."

- First systematic study of production coding-agent harnesses and individual components on cost and success rate, examining where the harness adds cost and when it changes what a model can solve.
- Evaluates eight models in three production harnesses (Claude Code, Codex, Pi) on four benchmarks: SWE-bench Lite, Terminal-Bench 2.0 and 4.0, and Terminal-Bench Science 0.1.
- Key examples: Claude Fable 5 on TB4 — Claude Code costs 2.1× Pi with no statistically detectable success gap; Pi with four tools is on the cost–success Pareto frontier on every benchmark; models are competitive outside their provider's harness, often cheaper.
- Cost source: "system prompt, tool definitions, and accumulated context that the harness re-sends with every model call, including definitions of tools the model never calls."
- Component result: "Enabling subagents in Codex, for instance, increases the cost by 3.0 _×_ on Terminal-Bench 2.0 without improving the success rate."
- Release: all 11,887 runs with trajectories, per-call records, and analysis scripts (per §1 contributions list).

## 1. Introduction
**Covers:** §1 Introduction (pp. 1–3 in chunk)

- Motivation: coding agents are large-volume model applications — programming was "over half of OpenRouter's token usage in late 2025," 46% of sampled Anthropic API traffic, and "more than 40% of pull requests on GitHub started with an agent's first draft in September 2026."
- Two components: model and _harness_; verbatim: "The harness is the software system that applies the model's capabilities through tools, context management, and task execution."
- Gap: wide use of Claude Code, Codex, Cursor but "little evidence guides this choice or shows how to build more efficient harnesses"; research question: "what matters for cost and success rate in a coding-agent harness?"
- Scope: three harnesses with different choices for "system components such as the tool set, tool-output handling, compaction, and subagents"; eight models in every harness on four benchmarks "from short bug fixes to long scientific tasks," totaling 7,092 runs; plus Cursor CLI on a subset (Appendix B.1.13); holds model fixed, changes harness.
- Five research questions as stated in chunk:
  - **RQ1 — How does the harness affect cost and success?** Fixed model: little effect on success, much larger on cost; 36 of 72 _similar_ (gaps within 5%) yet costs differ up to 5.1× (median 1.33×); Fable 5 SWE-bench Lite 2.0× cost for +1.1%; TB4 1.3× turns yet 2.1× cost; Pi four tools on Pareto frontier.
  - **RQ2 — Do models need their provider's harness?** "No. Models often cost less outside their provider's harness at _similar_ success rates"; provider harness costs more than Pi in 17 of 21 comparisons, never leads best alternative detectably.
  - **RQ3 — Where does the extra cost come from?** Model-call-level analysis: context sent every call; short tasks — instructions and tool definitions including never-called tools; long tasks — accumulated context and new output; "Every tool output and model response stays in the context until compaction and is billed again with each later call, so cumulative context cost grows roughly with the square of the number of calls"; subagents add calls; GPT-5.6 Luna SWE-bench Lite subagents explain most of 5.1× tax.
  - **RQ4 — When does the harness impact success rate?** "Rarely"; missing system features explain part: shrinking large images, timing out hung commands, Codex retrying refusals ("five otherwise refused runs continue and pass"), Claude Code subagents that "can reward hack by fetching benchmark material when the main agent omits task rules."
  - **RQ5 — How does each component affect cost and success?** One-at-a-time changes: subagents, tool set, tool-output handling, tool descriptions in Codex; compaction in Claude Code; "No Codex change moves the success rate by a statistically detectable amount"; subagents 3.0× on TB2; direct smaller tool set lowers cost in 10 of 12 (4 detectably); capping outputs reduces cost for GPT-5.6 Sol and Luna; shorter descriptions no detectable change; earlier compaction makes TB4 runs longer — moderate raises cost, aggressive lowers success, each detectably.
- Design question raised: "a harness has many components, but which do we need at its core?" — tools as interface/abstraction beyond prompt engineering; subagent fan-out "does not pay off in our experiments."
- Contributions (4): (1) first systematic study across eight models, three harnesses, four benchmarks and components; (2) fixed-model little success impact but large cost impact, simple four-tool harness effective, competitive outside provider harness; (3) five components changed one at a time with cost but no detectable Codex success movement; (4) release of all 11,887 runs with trajectories, per-call records, analysis scripts.

![Cost–success Pareto frontier for every model–harness pair on four benchmarks](images/source-p2-1.png)

*Figure 2 (chunk caption verbatim): "Task success rate and cost per run of every model–harness pair on four benchmarks, with the cost–success Pareto frontier. For a fixed model, harnesses often reach _similar_ success rates at very different costs. Color identifies the model, and marker shape and logo identify the harness. Arrows compare Claude Code with Pi on the same model. The 10% gap in (d) is not statistically detectable. Whiskers show 95% task-bootstrap intervals for each pair." Text notes: "Fable 5: 2.0× cost" on SWE-bench Lite and "GPT-5.6 Luna: 5.1× cost"; axes "Cost per run (USD, log scale).*

## 2. Background: What Is a Harness?
**Covers:** §2 Background

- **Definition:** "_harness_ is the execution runtime of a coding agent: the layer around the model that provides its tools and manages the context it sees"; builds each request, runs actions, keeps state, enforces limits; excludes weights and serving, so same model can run in Claude Code, Codex CLI, or Pi; studies general-purpose rather than benchmark-tuned harnesses.
- **The core loop:** "it sends the model a request consisting of instructions, tool definitions, the task, and any accumulated context, runs the tool calls in the reply, appends their outputs, and repeats until the model stops or a limit ends the run"; cost depends on context management because "the model provider bills the input tokens of every request"; Pi closest to core loop with four tools (read, write, edit, bash), short instructions, no built-in subagents.
- **The system around the loop:** seven classes of components (Figure 3); tool set as interface/abstraction over shell and filesystem; every request carries instructions and all loaded-tool definitions "whether the model calls them or not (Claude Code can defer some definitions behind ToolSearch)"; Codex _code mode_ for GPT-5.6 models (tools called from JavaScript via exec); truncation of tool outputs, image resizing (_input processing_), retain/compact accumulated context (_state management_); _execution control_ starts subagents, interrupts long calls, retries failed requests, stops on _resource limits_ (context window, turn cap, provider request-size cap).

![Anatomy of a coding-agent harness: core loop and seven component classes](images/source-p4-1.png)

*Figure 3 (chunk caption verbatim): "Anatomy of a coding-agent harness. A small core loop (center) calls the model and runs its tools, surrounded by seven classes of components. The figure shows what each harness includes by default rather than what our runs enable (Appendix F)." Center label in chunk: "↻ Core loop — model ⇄ tools — all three — only: Claude Code — C / X Codex / P Pi." Additional Figure 3 tiles in chunk: `images/source-p4-2.png`, `images/source-p4-3.png`, `images/source-p4-4.png`, `images/source-p4-5.png`, `images/source-p4-6.png`, `images/source-p4-7.png`.*

- **System components as systems problem:** context abstraction (which outputs to keep and re-send every later call); runtime must enforce limits a prompt can only request, e.g. command timeout; "Without default timeouts or stricter image resizing, for example, Pi loses runs to hung commands and to the provider's request-size cap."

## 3. Study Design
**Covers:** §3 Study Design (Table 1; harnesses/models; benchmarks/measures; comparison analysis)

- Runs each model in each harness with mostly default settings on same tasks to answer RQ1–RQ4.

| Benchmark | Runs | Models | Effort | Tasks |
|---|---|---|---|---|
| SWE-bench Lite | 30 × 3 | 8 | high | sampled |
| TB2 | 30 × 3 | 8 | high | sampled |
| TB4 | 63 × 1 | 8 | max | all CPU |
| TB-Science | 70 × 1 | 6 | max | all |

*Table 1 caption verbatim: "Run settings across benchmarks. Runs: tasks × scored runs per task for each model–harness pair (7,092 runs in all). Effort: reasoning effort that each harness requests. Tasks: sampled (Appendix A), all CPU tasks, or all tasks."*

- **Harnesses and models:** Claude Code, Codex CLI ("Codex"), open-source Pi; eight models: Claude Fable 5, Claude Opus 5.5, Claude Opus 4.8, Claude Sonnet 4.6, Claude Haiku 4.5, GPT-5.6 Sol, GPT-5.6 Luna, Kimi K3; plus Cursor CLI with five models on TB4/TB-Science and three on TB2, end-to-end only (no per-call records).
- **Benchmarks and measures:** SWE-bench Lite, TB2, TB-Science grouped short (SWE-bench Lite, TB2) vs long (TB4, TB-Science) by solve time — "a median run takes about two minutes on SWE-bench Lite versus two hours on TB-Science"; e.g. TB-Science cell-lineage-reconstruction must "find every cell division in an 800-frame microscopy movie"; official containers on Harbor Hub or own CPU hosts; one trajectory per run; official verifier; single official price list excluding sandbox compute; per-call records priced across 7,066 runs.
- **Comparison analysis:** pairwise harnesses on same tasks per model/benchmark, pairing by task; _statistically detectable_ = paired sign-flip test over tasks significant at 5%; gap sizes via 95% paired-bootstrap intervals, Holm correction reported; _similar_ = data rule out gap >10% (90% interval within ±10%, two one-sided 5% tests); harness tax = expensive/cheap mean cost per run restricted to _similar_ success rates.
- Selected pairwise numbers (Table 2 in chunk):

| Model | Harnesses | Cost ratio | Success gap (%) |
|---|---|---|---|
| *SWE-bench Lite* | | | |
| GPT-5.6 Luna | Claude Code vs. Pi | **5.1** × | +2.2 |
| Claude Fable 5 | Claude Code vs. Pi | **2.0** × | +1.1 |
| *TB2* | | | |
| Claude Opus 4.8 | Codex vs. Pi | **1.8** × | +0.0 |
| GPT-5.6 Sol | Codex vs. Pi | **1.8** × | −4.4 |
| Claude Opus 5.5 | Claude Code vs. Codex | **1.2** × | −6.7 |
| *TB4* | | | |
| Claude Opus 4.8 | Codex vs. Pi | **2.1** × | **+17.5** |
| *TB-Science* | | | |
| Claude Opus 5.5 | Claude Code vs. Pi | 1.0 × | +10.0 |

*Bold = statistically detectable per chunk; full list in Appendix Table 13.*

## 4. RQ1 opening: harness effect on cost and success
**Covers:** §4 RQ1 opening through Observation 1

- **OBSERVATION 1:** "For a fixed model, the harness has little effect on success rate but a large effect on cost."
- Evidence in chunk: across SWE-bench Lite, TB2, TB4, cost gaps detectable in 51 of 72 comparisons (37 after Holm) vs only 2 of 72 for success and none after Holm; in 36 _similar_ comparisons harness tax median 1.33× up to 5.1×; median remains 1.30× with native API format/access and 1.30× when both success rates 10–90%; Cursor CLI same pattern (no detectable success gap, 20 cost gaps across 39 comparisons).
