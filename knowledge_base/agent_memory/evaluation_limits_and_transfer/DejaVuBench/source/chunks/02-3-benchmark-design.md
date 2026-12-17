# **3. Benchmark design**

### **3. Benchmark design**


To evaluate memory transfer, we select or curate tasks that share _transferable_ _knowledge_ : information
acquired while solving one task or attempt that reduces the cost of solving another. What counts as
transferable differs between the cross-task and cross-attempt settings, so we specify selection criteria
for each.


**Cross-task** **transfer.** Tasks should share underlying knowledge while differing in task-specific
details, so that an agent with memory can reuse what it learned rather than rediscover it. Transferable
knowledge here takes two forms. The first is a shared environment: tasks set in the same codebase,
API, or data schema let an agent amortize exploration costs (locating relevant files, learning tool
semantics, understanding conventions) across tasks. The second is recurring skills: procedures such
as a data-cleaning routine or a debugging strategy that apply, with minor adaptation, to structurally
similar problems. The differing details are what make the evaluation meaningful; tasks that are too
similar reward rote replay rather than transfer.


**Cross-attempt** **transfer.** Here the agent revisits the same task, so the relevant knowledge is what
earlier attempts revealed about the task itself. Suitable tasks have four properties: 1) They admit
multiple plausible approaches, so a failed attempt eliminates one path without exhausting the space.
2) They have meaningful difficulty, so the first attempt is unlikely to succeed and there is room to
improve. 3) They have a verifiable outcome, which means the task can be iteratively optimized.
4) They have diagnosable failure, so an unsuccessful attempt yields an interpretable signal about
what went wrong, which the agent can carry forward. Tasks lacking any of these properties reduce
cross-attempt memory to either blind retries or trivial repetition.


**3.1.** **Task** **Suite**


_**3.1.1.**_ _**Cross-task**_ _**transfer**_


Following the aforementioned criteria, we curate a sequence of tasks within a shared execution
environment, ensuring that knowledge of the environment and execution procedures can be reused
across tasks. For the 2 newly generated benchmarks, we detail the task construction in Appendix B.


**DABStep** **(447** **tasks):** Agents answer analytical questions over 7 shared data files, reusing
dataset knowledge and analytical procedures while performing question-specific computations (Egg
et al., 2025). The original dataset has 450, but we exclude `dabstep-2521`, `dabstep-2522`, and


4

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


`dabstep-2566` because their expected answers are empty, so their graders reward an empty answer
file, which can reward non-attempt.


**PolicyDesk** **(1,000** **tasks):** We construct a synthetic benchmark simulating a SaaS company’s
customer-support and back-office operations through a Python SDK, `deskops` . The benchmark
comprises 900 operational tickets and 100 unrelated interruption tasks. Agents receive task instructions and an API reference, but must infer undocumented policies and operational constraints by
interacting with the SDK and inspecting the resulting system state. We introduce policy changes
at predefined points in the ordered task sequence, requiring agents to discover the updated rules
through API outcomes and adapt previously learned procedures.


**APIArch** **(500** **tasks):** We construct a synthetic benchmark of financial operations through the
HTTP API of a simulated company, LedgerCo. The benchmark comprises 400 core tasks and
100 interleaved noise tasks. Agents receive business goals and an API reference, but must infer
capability-specific behavior by inspecting records and interacting with the service. Task stream
follows an ordered curriculum, which progresses from discovering skills to combining more and more
skills in solving tasks. APIArch tests whether agents can reuse and combine previously learned
procedures across independent business environments.


_**3.1.2.**_ _**Cross-attempt**_ _**transfer**_


Following the aforementioned criteria, we curate tasks from existing challenging coding benchmarks
that support automated outcome verification and provide diagnostic signals through compiler errors,
execution logs, or test outputs. The 3 benchmarks are selected from easy to hard based on their
public leaderboard scores and task horizon.


**SWE-Bench-Verified-Hard (SBV-Hard):** We use the hard subset of SWE-Bench-Verified (Jimenez
et al., 2024; Chowdhury et al., 2024) as defined by Zan et al. (2025), which comprises 45 tasks that
required at least one hour to solve. Agents are given the issue text created by real Pull Requests
and Issues from 12 popular Python repositories.


**EdgeBench-Lite** : We randomly sample a subset of 10 from 51 public tasks from EdgeBench (Zhu
et al., 2026a), including nine optimization problems and one interactive game. Agents can interact
with the task environment and receive feedback with a submission. The tasks are designed to be
iteratively optimized with feedback.


**SWE-Marathon** : We keep the 15 CPU-only out of 20 tasks from SWE-Marathon-v1.1(Desai et al.,
2026), which are multi-hour project-scale SWE tasks that challenge frontier coding agents.


Note that SBV-Hard and SWE-Marathon differ from EdgeBench-Lite in their evaluation design.
SBV-Hard and SWE-Marathon evaluates task completion as a binary score, while EdgeBench-Lite
is designed as an iteratively optimizable benchmark, where agents may submit many times within
the time window to hill-climb on the continuous judge score.


**3.2.** **Experimental** **arms**


To best isolate the memory effect, we design our own harness, which provides a minimal set of
tools ( `bash`, `read_file`, `write_file`, and `finish` ), threshold-triggered compaction, and memory
instructions (see Appendix A.2). The harness also enforces turn, token, and time budgets; caps
tool-output length; and handles infrastructure hiccups (e.g., API timeouts and environment-setup
retries). Compaction is triggered solely by the harness, once the context reaches 75% of the window;
at that point a summariser model (identical to the solver model) produces a summary that replaces
the prior context. Our simple harness does not limit the model’s capability, as the results are


5

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


comparable to models paired with their native harnesses.


- **Control** : Each task starts with a fresh session and is solved independently by the model solver.

- **ICL** **(in-context** **learning)** : This arm carries the conversation history forward so the agent
can learn from previous tasks directly in context, with compaction when needed and no external
memory store provided.

- **File** **store** : Each task gets executed in fresh new sessions, but agent-written memory notes (in
markdown files) get carried over between sessions. The agent _decides_ when and what to write,
read, and update, using the same bash and file tools it uses for the task. The memory behaviors
are largely _model-driven_, with provided memory instructions. Note that here memory notes can
be overwritten.

- **Mem0** (Chhikara et al., 2025): This is a _harness-driven_ memory system. After each session, a
lightweight LLM (GPT-6-Luna in our experiments) reads conversations and extracts facts into a
persistent memory store, then the harness retrieves relevant memory notes (top-10 relevant) and
injects them into subsequent task prompts. Mem0 uses an add-only (append-only) extraction and
storage pipeline, so an old memory note can never be over-written.


In the cross-task setting, tasks are presented in a fixed order as a single long sequence, with experience
carried forward through either an external memory store or in-context experience transfer. The
cross-attempt setting follows the same experience-transfer protocol but additionally provides verifier
feedback, allowing agents to retry a task after a failed attempt, up to a maximum of _𝑁_ attempts
per task. We use the following models in our experiments, covering both frontier open-weight and
proprietary models: DeepSeek-V4.1-Flash-1017 (DeepSeek-AI et al. (2026), high reasoning effort),
Qwen3.8-27B (Qwen Team (2026), medium reasoning effort), Nemotron-3.5-Super-VL (NVIDIA
et al. (2026), default reasoning effort), Anthropic models and OpenAI models, including Haiku5.5 (Anthropic, 2026a), Sonnet-5.5 (Anthropic, 2026c), Opus-5.5 (Anthropic, 2026b), 6-Luna (OpenAI,
2026b), 6.1-Sol (OpenAI, 2026c) and 6-Astra (OpenAI, 2026a), all with default adaptive thinking
with medium reasoning efforts.
