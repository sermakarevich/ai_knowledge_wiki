[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Freehand: The Bitter Lesson Comes to Agent Harnesses
**In one sentence:** For frontier models, harness presets fixed in advance — task strategy, execution tools/timeouts, and memory/compaction — cost more than they save, so Freehand hands those decisions back to the model via a self-timed shell, memory-as-an-editable-file, and a usage meter, and thereby scores higher at lower cost and less time across all 11 tested settings.
## Key points
- Across 5 domains and 3 frontier model families (11 settings), Freehand outscores each model's first-party harness in every setting, by 5.1 points on average at 45% lower cost per task, and runs fastest on average.
- In a controlled side-by-side rerun on the same machines, API endpoints, and time window, each other harness takes 17–62% longer than Freehand (Appendix H.2).
- A fixed 30-second command timeout turns one Terminal-Bench 4 wait into 334 polling calls at more than 10× the cost of an agent that sets its own timeout (Section 5.4) — same budget, different decider.
- Freehand exposes only a ∼200-word runtime description, a single `bash` interface, and runtime context self-management where the model prunes its own history via bash.
- One general mechanism replaces file tools, image viewers, compactors, memory interfaces, and GUI toolkits, and the same harness runs terminal, scientific, knowledge-work, GUI, and workflow tasks with no domain-specific tool.
- Fewer tools alone do not explain the gain: mini-swe-agent, which also offers only bash but still fixes workflow, timeouts, and history, trails Freehand at higher cost.
- With lower-tier models from the same families the order reverses and first-party harnesses win — consistent with a preset that is a crutch for weaker models and a cage for frontier models.
- Ablations trace accuracy gains to removing prescribed workflows and tools, and further cost savings to self-managed memory; trajectories show the model writing task-specific scripts, waiting instead of polling, and pruning context at subtask boundaries.
---
## Paper header
**Covers:** pp. 1–3, title/authors/front-matter

Title: **Freehand: The Bitter Lesson Comes to Agent Harnesses**, December 2026.

Authors: Zezi Zeng, Yuke Zhao, Muzhao Tian, Yifan Yang, Qi Dai, Bei Liu, Kai Qiu, Zhaoxin Luo, Ji Li, Rao Fu, Carlos Castro, Shengyu Fu, Bohan Zhuang, Jihua Zhu, Chong Luo.

Affiliations: 1 Xi'an Jiaotong University, 2 Zhejiang University, 3 Fudan University, 4 Microsoft, 5 State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Xi'an Jiaotong University.

## Figure 1 — Performance and cost vs. mainstream harnesses
**Covers:** p. 1, Figure 1

Five-benchmark mean score vs. per-task cost (log scale, $3–$6 range in one panel and $3–$20 range in the other), with panels labelled **GPT-6-astra** and **Claude Opus 5.5**.

Verbatim caption claim:

> "Performance and cost of mainstream harnesses and **Freehand**. Five-benchmark mean score vs. per-task cost (log scale). All baselines lie in the shaded region bounded by dashed lines from Freehand (costlier and lower-scoring); Freehand achieves the highest score and lowest cost in all 11 settings (Table 2)."

Legible plotted values in the chunk body include Freehand at 63.6% · $3.00 versus DeepSeek Harness at 59.9% · $5.25, Pi/Code at 58.5% · $4.14, and OpenCode/Codex-region entries at 58.8% · $4.96 / 54.x% · $3.68 in one panel; and Freehand at 62.8% · $3.81 versus Pi/DeepSeek-Harness-region entries at 60.1% · $5.05 / 55.0% · $21.36 and OpenCode/Codex-region entries at 58.9% · $6.45 / 57.9% · $8.00 in the other (chunk OCR is garbled, so exact baseline-to-point mapping is not recoverable from this chunk alone).

![Figure 1: five-benchmark mean score vs. per-task cost](images/source-p1-1.png)

## Figure 2 — Architecture: mainstream harnesses vs. Freehand
**Covers:** p. 2, Figure 2

Mainstream harnesses wrap the model in:

- **A1 strategy:** detailed instructions — rules · workflows
- **A2 execution:** preset tool suites (chunk lists Codex · Claude Code · Gemini CLI · DeepSeek Harness · OpenCode · Pi in this context)
- **A3 memory:** threshold auto-compaction plus runtime reminders

Freehand exposes instead:

- **A1 strategy:** only a ∼200-word runtime description, prescribing no workflow
- **A2 execution:** a single `bash` interface, with timeout under the model's control
- **Memory:** runtime context self-management — "the model prunes its own history, via bash"

Verbatim caption claim:

> "Architecture comparison between mainstream harnesses and **Freehand**. Mainstream harnesses wrap the model in behavioral rules, runtime reminders, preset tool suites, and threshold auto-compaction, whereas Freehand exposes only a ∼ 200-word runtime description, a single `bash` interface, and runtime context self-management."

![Architecture comparison, part 1](images/source-p2-1.png)

![Architecture comparison, part 2](images/source-p2-2.png)

## 1 Introduction — heavy harnesses and the fixed-timeout example
**Covers:** pp. 2–3, §1 Introduction (agent loop; mainstream-harness overhead)

- Each agent pairs a model with a harness: "the loop that sends context to the model, executes its actions, and returns what it observes."
- Around this loop, mainstream harnesses "have grown heavy": "Codex pairs a multi-thousand-word behavioral specification with over twenty callable entry points [1]; Claude Code bundles over twenty tools with recurring runtime reminders [2]; and Gemini CLI mandates a research–strategy–execution lifecycle [3]."
- "Minimalist precursors like Pi [4] trade heavy prompts for shell tooling yet still keep file tools and threshold compaction."
- "Every such preset is a decision made for the model before it has seen the task."
- Fixed-timeout illustration: "Take a fixed command timeout. It rescues an agent stuck at an interactive prompt, but on a long optimization task it cuts off a computation the model expected to run for minutes: under a 30-second cutoff, one Terminal-Bench 4 run turns a single wait into 334 polling calls, at more than ten times the cost of an agent that sets its own timeout (Section 5.4)."
- "The budget is the same in both cases; what differs is who decides how long this command deserves."

## 1 Introduction — crutch vs. cage and the hypothesis
**Covers:** pp. 2–3, §1 Introduction (Bitter Lesson framing; three decisions)

- "These presets are not mistakes. They encode hard-won lessons about models that could not yet plan over long horizons, build their own tools, or keep their context in order, and for such models they help."
- "A preset pays off as long as the errors it prevents outweigh the correct adjustments it blocks."
- "But a preset is fixed before the task begins, whereas the model decides with the evidence the task produces along the way — an error message, a test result, an estimate of how long a job will run."
- "As models get better at using that evidence, the balance flips: the same workflow, tool set, or compaction rule stops catching mistakes and starts overriding better decisions, while still charging its overhead in tokens and turns at every step."
- "What served weaker models as a crutch becomes, for frontier models, a cage."
- "The pattern echoes the Bitter Lesson [5]: built-in human knowledge helps at first and is later outgrown by general methods — here, by the model's own judgment at run time."

Verbatim hypothesis:

> "_For frontier models, the decisions a harness fixes in advance — how to approach a task, how to act, and what to remember — cost more than they save; leaving these decisions to the model improves both performance and cost._"

Why these three decisions:

> Each turn of an agent loop resolves three questions: "what to do next (_strategy_), how to act on the environment and how long to wait (_execution_), and which evidence to carry into the next turn (_memory_). Mainstream harnesses answer all three in advance — with prescribed workflows and reminders, with fixed tool suites and timeouts, and with compaction triggered at a fixed context threshold (Section 2). These are the decisions we return to the model."

What stays with the host:

> "What stays with the host are the boundaries around them: permissions, sandboxing, and total budgets limit what an agent may do, not how it should solve the task."

## 1 Introduction — Freehand's design: shell, memory, meter
**Covers:** pp. 2–3, §1 Introduction (Freehand principle and mechanisms)

Verbatim principle:

> "_give the model a shell, its own memory, and a meter — and let it decide everything else._"

The chunk stresses: "Deleting presets is not enough. A model given nothing but a shell, yet still held to a fixed command timeout and a history that only grows, with no view of what it has spent, still cannot decide how long a command may run, what to forget, or when progress is worth its cost. Handing back a decision works only if the model also receives the lever for it."

- "_A shell, with time under the model's control:_ instead of a vocabulary of wrapped tools, the model gets a general execution primitive in a language it already speaks fluently, and sets the timeout of every command itself, so it can build the abstraction a task needs and wait for a long computation instead of polling it."
- "_Memory as a file:_ the conversation history lives in the environment as an editable file in the provider's native message format, so managing memory becomes one more action performed with the same shell — pruning a stale log, condensing a finished subtask, checkpointing results to disk; because the format is native, the model can even insert a screenshot into its own context to look at it, gaining vision without a vision tool."
- "_A meter instead of rules:_ after every turn the harness reports context size, tokens, cost, and elapsed time, telling the model where it stands but never what to do about it."
- "The prompt, in turn, describes how this runtime works and prescribes no workflow."
- "One general mechanism thus replaces many special-purpose ones — file tools, image viewers, compactors, memory interfaces, GUI toolkits — and the same harness runs across terminal, scientific, knowledge-work, GUI, and workflow tasks without any domain-specific tool."
- "Freehand thus adds no new component to the agent loop [6]; what it changes is who makes the decisions inside it — and it gives the model the means to make them."

## 1 Introduction — payoff and contributions
**Covers:** pp. 2–3, §1 Introduction (results summary; contributions list)

- "On frontier models, it pays off on every axis at once: better, cheaper, and faster."
- "Across five domains and three frontier model families (11 settings), Freehand outscores each model's first-party harness in every setting, by 5.1 points on average at 45% lower cost per task, and runs fastest on average; in a controlled side-by-side rerun on the same machines, API endpoints, and time window, each of the other harnesses takes 17–62% longer (Appendix H.2)."
- "It also outperforms OpenCode [7], Pi [4], and DeepSeek Harness [8] (Figure 1; Table 2)."
- "Fewer tools alone do not explain the gain: a harness that also offers only bash but still fixes the workflow, the timeouts, and the history (mini-swe-agent [9]) trails Freehand at higher cost."
- "With lower-tier models from the same families the order reverses and first-party harnesses win, consistent with a crutch that turns into a cage as models improve."
- "Controlled ablations trace the accuracy gains to removing prescribed workflows and tools, and further cost savings to self-managed memory; trajectories show what changes when the model decides: it writes task-specific scripts instead of chaining tool calls, waits instead of polling, and prunes its context at subtask boundaries."

Verbatim contributions:

- "Why presets turn from crutch to cage. We frame harness components as decisions fixed before the task, and argue that they pay off only while the errors they prevent outweigh the adjustments they block — a balance that flips as models learn to use in-task evidence."
- "**Freehand**: handing back control together with the levers to use it. A self-timed shell, memory as an editable file in the model's native format, and a meter in place of rules. One general mechanism replaces many special-purpose ones and runs across five domains without domain-specific tools."
- "Evidence across domains and model scales. Across five domains and three frontier model families, Freehand outperforms first-party and third-party harnesses at about half the cost and in less time; the advantage reverses on lower-tier models, and ablations and trajectory analyses show where it comes from."
