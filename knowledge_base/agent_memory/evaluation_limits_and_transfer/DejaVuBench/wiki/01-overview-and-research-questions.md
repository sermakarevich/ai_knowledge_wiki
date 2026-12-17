> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?

**In one sentence:** DejaVuBench evaluates nine models across six ultra-long-horizon suites and finds that the tested memory mechanisms are unreliable over long task streams — external memory can reduce exploration cost without consistently improving success, and memory-based self-improvement does not consistently beat independent sampling.

## Key points
- DejaVuBench comprises six ultra-long-horizon task suites spanning data science, financial and API workflows, operational ticketing, algorithmic optimization, and software engineering, combining tasks adapted from existing benchmarks with two new suites, PolicyDesk and APIArch.
- Its cross-task setting streams related tasks totalling 6–35M new tokens per run — far exceeding a 1M-token context window — with mid-stream policy changes and irrelevant interruptions, while its cross-attempt setting repeats the same task with persistent memory notes and verifier feedback.
- Nine frontier and open-weight models were compared under in-context learning, an agent-managed file store, and Mem0, supplemented by an audit of over 10k memory read and write events classified by an LLM judge as helpful, neutral, or harmful.
- The paper states verbatim that “The memory mechanisms that we evaluated are unreliable for long-running task streams”: pass rates vary across seeds with standard deviations of up to 41 points with memory, versus at most 5 points without memory.
- External memory reduces repeated exploration cost, but its effect on task success is inconsistent across models, tasks, and seeds, so efficiency does not imply success.
- Agents store task-specific or incorrect conclusions and reapply them without checking whether they still hold, and in-context carryover shows the same failure, so reliable reuse requires more than a different storage backend.
- Cross-attempt self-improvement is conditional rather than guaranteed: retaining experience does not consistently outperform independent sampling, and gains depend on model capability and on the detail and frequency of verifier feedback.

---
## 1. Introduction

Dongyang Fan (NVIDIA and EPFL), Alex Gronskiy, JP Vasseur, and Besmira Nushi (NVIDIA) present DejaVuBench (December 2026; work marked † was done during an internship at NVIDIA). Agentic memory is defined as “a persistent information layer that lets AI agents store, retrieve, and reason over information across sessions and interactions” (Xu et al., 2026). It serves two purposes: supporting long-horizon execution when accumulated experience exceeds the context window, and enabling experience to be reused across separate sessions. Meeting these purposes requires more than retaining information — agents must select relevant lessons, transfer them to new problems, revise outdated knowledge, and use past failures to guide later attempts, which ties memory closely to continual learning (Hu et al., 2026a).

### The gap in existing benchmarks

Existing benchmarks do not test these capabilities in realistic workflows. Conversational-memory benchmarks mainly measure recall of facts from long dialogue histories (Maharana et al., 2024; Wu et al., 2024), while interactive benchmarks operate over horizons short enough to fit within a single session (He et al., 2026; Asawa et al., 2026). Neither asks an agent to carry lessons beyond the context limit in an interactive setting, to maintain memory hygiene against interruptions, or to learn from its own failures.

The design is informed by a survey of 102 experienced users of AI agents at NVIDIA on agentic memory usage (answers recorded between July and August 2026). The paper cautions that the survey comes from a single organization, so it should be treated “as motivation rather than as a representative sample.” Its reported failures motivate three major design choices: task streams long enough to exceed the context window by a wide margin, environment changes that make memories stale, and learning from one’s own past failures.

| Where agentic memory is used (multiple choice, share of 102 respondents) | Share |
|---|---:|
| Coding | 87% |
| Chatting (no agent actions) | 44% |
| Personal tasks | 43% |
| Other: research, legal, ops, robotics | 25% |

| Most frequently reported failures (coded from free text) | Mentions |
|---|---:|
| Context compaction / degradation after compaction | 30 |
| Imprecise or missed retrieval | 20 |
| Stale memory, weak supersession | 12 |
| Ignoring rules, repeating mistakes | 12 |
| Fragmentation across tools & hosts | 12 |
| Contamination, bloat, over-confidence | 10 |

### Evaluation settings and desiderata

DejaVuBench evaluates memory in two settings:

| Setting | How it works | What it tests |
|---|---|---|
| **Cross-task** | Agents receive a sequence of related tasks with persistent memory across sessions and are instructed to record reusable experience; task environment policy changes and noise tasks are introduced | Experience reuse across different tasks, plus memory hygiene under policy changes and interruptions; external memory is compared against an in-context baseline relying on the agent’s own context and compaction |
| **Cross-attempt** | Agents keep attempting the same task over and over again, with memory notes persistent between attempts, guided by verifier feedback | Whether agents can distill lessons from their own failures and improve over successive attempts |

![Figure 1 — DejaVuBench’s two evaluation settings](images/source-p1-1.png)

*Figure 1 | An illustration of DejaVuBench’s two evaluation settings. Cross-task transfer evaluates experience reuse through memory across a stream of different tasks. Cross-attempt transfer evaluates experience reuse across repeated attempts at the same task, with verifier feedback guiding subsequent attempts.*

The paper organizes its characterization of a good memory system around four desiderata:

- **Token efficiency.** Memory should reduce redundant exploration, lowering token cost without reducing task success.
- **Memory reliability.** A reliable memory system should support robust task performance across runs, even when the wording or organization of stored notes differs. The paper examines variation in task outcomes alongside the consistency and validity of retained lessons, because consistency alone is insufficient: a system may repeatedly store and apply the same incorrect lesson.
- **Memory hygiene.** Memory should not make an agent worse than having no memory. Agents must revise or discard memories invalidated by environment changes and must not generalize one-off exceptions; this is tested with mid-stream policy changes and interleaved scoped exceptions.
- **Iterative improvement.** Memory should preserve useful experience across attempts, enabling the agent to build on prior progress and reflect on unsuccessful approaches, refine its strategy, and avoid repeating earlier mistakes.

### Contributions

The paper summarizes its contributions in three folds:

1. **Benchmark.** DejaVuBench: 6 task suites that evaluate online memory — built and revised as the agent works — at a scale where in-context learning alone cannot hold the history.
2. **Memory audit.** Over 10k memory read and write events from agent traces audited with an LLM judge, each classified as helpful, neutral, or harmful, characterizing what agents store, what they retrieve, and which memories cause failures.
3. **Evaluation.** Nine frontier and open-weight models evaluated with in-context carryover, an agent-managed file store, and Mem0, revealing a tension between efficient experience reuse and reliable task execution:
   - *Memory makes outcomes path-dependent.* Pass rates vary across seeds with standard deviations of up to 41 points, versus at most 5 without memory.
   - *Efficiency does not imply success.* External memory can reduce repeated exploration, but its effects on task success are inconsistent: task pass rates vary substantially across models, tasks, and seeds.
   - *Memory reuse is unvalidated.* Agents store task-specific or incorrect conclusions and reapply them without checking whether they still hold; in-context carryover shows the same failure, so reliable reuse requires more than a different storage backend.
   - *Self-improvement is conditional.* Cross-attempt experience reuse improves performance selectively, with gains depending on model capability and feedback granularity.

## 2. Related Work

### Memory Benchmarks

Early memory benchmarks (Maharana et al., 2024; Wu et al., 2024; Tavakoli et al., 2026) are built on conversational dialogue and primarily test whether a system can recall facts from long histories; as semantic retrieval has improved, these benchmarks have begun to saturate. A second line extends memory evaluation to agentic settings (Wu et al., 2026a; Hu et al., 2026b): pre-collected agent trajectories are replayed as sessions, and question–answer pairs probe whether the memory system extracted the relevant experience — but evaluation remains recall-based, since the agent never acts on what it has remembered. More recently, production-oriented benchmarks (Liu & Yadav, 2026; Rathi et al., 2026; Letta Research, 2026) add an explicit agent phase in which memory must guide actions, but they separate memory generation from memory use, departing from real deployments where memory is curated and revised continuously as the agent works. MemoryArena (He et al., 2026) and Continual Learning Bench (CL-Bench, Asawa et al., 2026) do evaluate memory generation and retrieval online, but MemoryArena’s task descriptions are underspecified, CL-Bench evaluates memory alongside informative feedback, and both use relatively short task sequences — making it difficult to isolate the benefits of persistent memory and limiting assessment of sustained experience reuse over longer horizons. A summarization table comparing all benchmarks is available at Table 3 of the paper.

### Test-time continual learning

Continual learning is the ability to keep learning from new experience during deployment, without forgetting what one already knew and without retraining from scratch. Equipping an agent with external memory at test time sidesteps the catastrophic forgetting caused by weight updates, while expanding the solver’s knowledge base to support long-range continual learning (Jia et al., 2025). Existing methods reuse executable skills (Wang et al., 2023), insights and demonstrations (Zhao et al., 2024), workflows (Wang et al., 2025), and evolving strategy memories (Suzgun et al., 2026; Zhang et al., 2026b; Ouyang et al., 2026). Recent studies expose retrieval-induced interference (Hu et al., 2026a), sensitivity to cross-task reuse opportunities (Shu et al., 2026), and limited advantages over full-context in-context learning (Asawa et al., 2026). Motivated by these findings, DejaVuBench evaluates whether agents benefit from accumulated experience in long-horizon workflows while avoiding interference across tasks.

### Test-time self-improvement

Besides weight updates, better scaffolding and memory is another path to recursive self improvement (RSI) (Chen et al., 2026; Yu et al., 2026a). Memento (Zhou et al., 2025) accumulates a case bank of past trajectories and learns a retrieval policy over it; RSIAgent (Zhu et al., 2026c) populates memory through active broad-then-deep exploration of new environments; Recuris (Yu et al., 2026b) adds validation-gated, component-level patches to a skill memory for long-horizon tasks; and AutoMem (Wu et al., 2026b) searches over the memory architecture itself via text-gradient optimization. However, each of these methods demonstrates self-improvement on its own selected tasks without characterizing the limits of memory-based RSI. The paper frames its research questions verbatim: “Under what conditions does memory enable self-improvement, and how far can such improvement go?”

**Covers:** Title page and opening summary, Section 1 (Introduction, including survey motivation, evaluation settings and desiderata, and contributions), and Section 2 (Related Work: memory benchmarks, test-time continual learning, and test-time self-improvement).
