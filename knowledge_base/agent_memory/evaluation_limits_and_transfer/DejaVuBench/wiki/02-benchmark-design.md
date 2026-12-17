> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3. Benchmark design
**In one sentence:** DejaVuBench evaluates memory transfer by selecting cross-task tasks that share underlying knowledge but differ in details and cross-attempt tasks with multiple approaches, difficulty, verifiable outcomes, and diagnosable failure, then isolates the memory effect with a minimal custom harness and four experimental arms.
## Key points
- Transferable knowledge is defined as information "acquired while solving one task or attempt that reduces the cost of solving another," and what counts as transferable differs between the cross-task and cross-attempt settings.
- Cross-task transfer relies on a shared environment — the same codebase, API, or data schema, so exploration costs can be amortized — or on recurring skills that apply with minor adaptation to structurally similar problems, while differing details prevent reward for rote replay.
- Cross-attempt transfer requires tasks that admit multiple plausible approaches, have meaningful difficulty, have a verifiable outcome, and have diagnosable failure; lacking any property reduces memory to "blind retries or trivial repetition."
- The cross-task suite comprises DABStep (447 tasks over 7 shared data files), PolicyDesk (1,000 tasks: 900 operational tickets plus 100 unrelated interruption tasks), and APIArch (500 tasks: 400 core tasks plus 100 interleaved noise tasks).
- The cross-attempt suite comprises SWE-Bench-Verified-Hard (45 tasks requiring at least one hour, from 12 popular Python repositories), EdgeBench-Lite (10 sampled tasks from 51, including 9 optimization problems and 1 interactive game), and SWE-Marathon (15 CPU-only tasks kept out of 20).
- SBV-Hard and SWE-Marathon score task completion as binary, whereas EdgeBench-Lite is iteratively optimizable on a continuous judge score that agents can hill-climb with many submissions within the time window.
- The custom harness provides only `bash`, `read_file`, `write_file`, and `finish`, triggers compaction at 75% of the context window, and enforces turn, token, and time budgets; the four arms are Control, ICL, File store, and Mem0.

---
## Transfer selection criteria

> "To evaluate memory transfer, we select or curate tasks that share _transferable_ _knowledge_ : information acquired while solving one task or attempt that reduces the cost of solving another. What counts as transferable differs between the cross-task and cross-attempt settings, so we specify selection criteria for each."

### Cross-task transfer

Tasks should share underlying knowledge while differing in task-specific details, so that an agent with memory can reuse what it learned rather than rediscover it. Transferable knowledge takes two forms:

1. **Shared environment:** tasks set in the same codebase, API, or data schema let an agent amortize exploration costs — locating relevant files, learning tool semantics, and understanding conventions — across tasks.
2. **Recurring skills:** procedures such as a data-cleaning routine or a debugging strategy that apply, with minor adaptation, to structurally similar problems.

> "The differing details are what make the evaluation meaningful; tasks that are too similar reward rote replay rather than transfer."

### Cross-attempt transfer

Here the agent revisits the same task, so the relevant knowledge is what earlier attempts revealed about the task itself. Suitable tasks have four properties:

1. **Multiple plausible approaches,** so a failed attempt eliminates one path without exhausting the space.
2. **Meaningful difficulty,** so the first attempt is unlikely to succeed and there is room to improve.
3. **A verifiable outcome,** which means the task can be iteratively optimized.
4. **Diagnosable failure,** so an unsuccessful attempt yields an interpretable signal about what went wrong, which the agent can carry forward.

> "Tasks lacking any of these properties reduce cross-attempt memory to either blind retries or trivial repetition."

## 3.1. Task Suite

### 3.1.1. Cross-task transfer

Following the criteria, the authors curate a sequence of tasks within a shared execution environment, ensuring that knowledge of the environment and execution procedures can be reused across tasks. For the 2 newly generated benchmarks, task construction is detailed in Appendix B.

| Benchmark | Size | Construction and transfer tested |
|---|---|---|
| **DABStep** (Egg et al., 2025) | 447 tasks | Agents answer analytical questions over 7 shared data files, reusing dataset knowledge and analytical procedures while performing question-specific computations. The original dataset has 450 tasks, but `dabstep-2521`, `dabstep-2522`, and `dabstep-2566` are excluded because their expected answers are empty, so their graders reward an empty answer file, "which can reward non-attempt." |
| **PolicyDesk** | 1,000 tasks | A synthetic benchmark simulating a SaaS company's customer-support and back-office operations through a Python SDK, `deskops`. It comprises 900 operational tickets and 100 unrelated interruption tasks. Agents receive task instructions and an API reference, but must infer undocumented policies and operational constraints by interacting with the SDK and inspecting the resulting system state. Policy changes are introduced at predefined points in the ordered task sequence, requiring agents to discover the updated rules through API outcomes and adapt previously learned procedures. |
| **APIArch** | 500 tasks | A synthetic benchmark of financial operations through the HTTP API of a simulated company, LedgerCo. It comprises 400 core tasks and 100 interleaved noise tasks. Agents receive business goals and an API reference, but must infer capability-specific behavior by inspecting records and interacting with the service. The task stream follows an ordered curriculum, progressing from discovering skills to combining more and more skills in solving tasks. APIArch tests whether agents can reuse and combine previously learned procedures across independent business environments. |

### 3.1.2. Cross-attempt transfer

Following the criteria, the authors curate tasks from existing challenging coding benchmarks that support automated outcome verification and provide diagnostic signals through compiler errors, execution logs, or test outputs. The 3 benchmarks are selected from easy to hard based on their public leaderboard scores and task horizon.

| Benchmark | Size | Construction and scoring |
|---|---|---|
| **SWE-Bench-Verified-Hard (SBV-Hard)** | 45 tasks | The hard subset of SWE-Bench-Verified (Jimenez et al., 2024; Chowdhury et al., 2024) as defined by Zan et al. (2025), comprising tasks that required at least one hour to solve. Agents are given the issue text created by real Pull Requests and Issues from 12 popular Python repositories. Scored as binary task completion. |
| **EdgeBench-Lite** | 10 tasks | A randomly sampled subset of 10 from 51 public tasks from EdgeBench (Zhu et al., 2026a), including nine optimization problems and one interactive game. Agents can interact with the task environment and receive feedback with a submission; the tasks are designed to be iteratively optimized with feedback. Designed as an iteratively optimizable benchmark, where agents may submit many times within the time window to hill-climb on the continuous judge score. |
| **SWE-Marathon** | 15 tasks | The 15 CPU-only tasks kept out of 20 tasks from SWE-Marathon-v1.1 (Desai et al., 2026), which are multi-hour project-scale SWE tasks that challenge frontier coding agents. Scored as binary task completion. |

> "Note that SBV-Hard and SWE-Marathon differ from EdgeBench-Lite in their evaluation design. SBV-Hard and SWE-Marathon evaluates task completion as a binary score, while EdgeBench-Lite is designed as an iteratively optimizable benchmark, where agents may submit many times within the time window to hill-climb on the continuous judge score."

## 3.2. Experimental arms

### Harness

To best isolate the memory effect, the authors design their own harness, which provides a minimal set of tools (`bash`, `read_file`, `write_file`, and `finish`), threshold-triggered compaction, and memory instructions (see Appendix A.2). The harness also enforces turn, token, and time budgets; caps tool-output length; and handles infrastructure hiccups (e.g., API timeouts and environment-setup retries).

Compaction is triggered solely by the harness, once the context reaches 75% of the window; at that point a summariser model (identical to the solver model) produces a summary that replaces the prior context. The authors state:

> "Our simple harness does not limit the model's capability, as the results are comparable to models paired with their native harnesses."

### Arms

| Arm | Mechanism |
|---|---|
| **Control** | Each task starts with a fresh session and is solved independently by the model solver. |
| **ICL (in-context learning)** | Carries the conversation history forward so the agent can learn from previous tasks directly in context, with compaction when needed and no external memory store provided. |
| **File store** | Each task is executed in fresh new sessions, but agent-written memory notes (in markdown files) get carried over between sessions. The agent _decides_ when and what to write, read, and update, using the same bash and file tools it uses for the task. The memory behaviors are largely _model-driven_, with provided memory instructions. Memory notes can be overwritten. |
| **Mem0** (Chhikara et al., 2025) | A _harness-driven_ memory system. After each session, a lightweight LLM (GPT-6-Luna in these experiments) reads conversations and extracts facts into a persistent memory store, then the harness retrieves relevant memory notes (top-10 relevant) and injects them into subsequent task prompts. Mem0 uses an add-only (append-only) extraction and storage pipeline, so an old memory note can never be over-written. |

### Protocol and models

In the cross-task setting, tasks are presented in a fixed order as a single long sequence, with experience carried forward through either an external memory store or in-context experience transfer. The cross-attempt setting follows the same experience-transfer protocol but additionally provides verifier feedback, allowing agents to retry a task after a failed attempt, up to a maximum of _N_ attempts per task.

The experiments use models covering both frontier open-weight and proprietary models:

- DeepSeek-V4.1-Flash-1017 (DeepSeek-AI et al., 2026), high reasoning effort
- Qwen3.8-27B (Qwen Team, 2026), medium reasoning effort
- Nemotron-3.5-Super-VL (NVIDIA et al., 2026), default reasoning effort
- Anthropic models and OpenAI models, including Haiku5.5 (Anthropic, 2026a), Sonnet-5.5 (Anthropic, 2026c), Opus-5.5 (Anthropic, 2026b), 6-Luna (OpenAI, 2026b), 6.1-Sol (OpenAI, 2026c) and 6-Astra (OpenAI, 2026a), all with default adaptive thinking with medium reasoning efforts.

**Covers:** Section 3 “Benchmark design,” including transfer selection criteria, §3.1 Task Suite (§3.1.1 Cross-task transfer, §3.1.2 Cross-attempt transfer), and §3.2 Experimental arms.
