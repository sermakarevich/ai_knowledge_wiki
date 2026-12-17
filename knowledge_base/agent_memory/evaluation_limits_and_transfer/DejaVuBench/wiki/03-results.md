> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4. Results

**In one sentence:** Memory can reduce exploration and, with detailed feedback, support re-attempts, but it does not consistently improve success because inconsistent, task-specific, stale, or unvalidated reuse propagates early errors across seeds and tasks.

## Key points
- In cross-task runs, the memory-free control has low variance between seeds, while other arms show large variances in some runs, suggesting that memory is unreliable in the cross-task setting.
- Memory arms do not always outperform memory-free control arms in task pass rate, even though reusing stored knowledge of the environment and execution procedures lets agents avoid rediscovering information on each task.
- In the file-store arm, model-driven writes vary across seeds — only one of three Sonnet-5.5 × file-store seeds records a general procedure in response to the same event in Figure 4 — and writes can conflict within a single run as memory evolves.
- A major source of harmful reads is task-specific notes: models write such notes and also fail to distinguish them from generalizable ones at read time, as in GPT-6-Luna × Mem0 seed 44 reusing a pre-calculated total-fee value directly and failing, while seed 42 retrieved no rule-selection facts in its top-10 notes and answered correctly as in control.
- Agents tolerate irrelevant or explicitly temporary noise — 100 noise tasks per stream in PolicyDesk and APIArch produced no observed core-task failure attributable to that content — but they retain stale memory, with two file-store runs in Figure 4 keeping stale notes between points A and C and failing.
- In cross-attempt runs with up to 10 attempts, retaining experience does not consistently outperform independent best-of-10 retries: on SWE-Bench-Verified-Hard under binary feedback it improves Sonnet-5.5 and GPT-6.1-Sol, gives no advantage for GPT-6-Luna and Qwen3.8-27B, and degrades Nemotron-3.5-Super-VL.
- Detailed verifier feedback substantially beats binary feedback on SWE-Marathon across all evaluated models, with file-store pass rates of 80.0% for GPT-6-Astra and 93.3% for Claude-Opus-5.5 under detailed feedback versus 46.7% and 60.0% under binary feedback.
- More than 80% of helpful memory reads on SWE-Marathon are concentrated around restoring work progress between attempts rather than diagnosing failure, reducing exploration costs by restoring artifacts, instructions, or state.

---
## 4.1 Cross-task transfer

Table 1 summarizes the findings on DejaVuBench:

| Finding | Location in source |
|---|---|
| Memory enables token efficiency, but not consistent success | Section 4.1.1 (Figure 3, Table 2) |
| Memory re-use without re-checking on scope and validity | Section 4.1.2 (Figure 4) |
| Retaining experience = better re-attempts | Section 4.2.1 (Figure 6, Figure 7) |
| Feedback detail and frequency matter | Section 4.2.2 (Figure 7, Figure 8) |

### 4.1.1 Memory reduces exploration without consistently improving success

Overall cross-task results are reported in Table 2 (below). Figure 3 plots average task pass rates, averaged over 3 seeds, against token consumption; the standard deviation of each model × arm pair is in Table 2, and for Mem0 the token usage by the memory extractor LLM is not counted.

Memory arms do not always outperform memory-free control arms. By reusing stored knowledge of the environment and execution procedures, agents can avoid rediscovering information on each task, but these efficiency gains do not consistently translate into higher success rates: agents also reuse incorrect rules, outdated procedures, and task-specific conclusions. Memory can make an agent more efficient at following an unsuccessful approach. The chunk notes that this finding and the associated caution echo those of Zhang et al. (2026a).

**Model-driven memory writes are inconsistent.** In the file-store arm, memory writes and reads are model-driven, with two forms of inconsistency:

- Writes vary across seeds. In the case study in Figure 4, only one of the three Sonnet-5.5 × file-store seeds records a general procedure in response to the same event.
- Writes can conflict within a single run as memory evolves. In DABStep, the task manual states: “If a field is set to null it means that it applies to all possible values of that field.” Yet the agent repeatedly stores conflicting interpretations of empty-array selectors in persistent memory, leading to task failures. Across successive memory rewrites by GPT-6-Luna, the recorded interpretation follows: *null = unrestricted matching* ( ✓ ) → rule overwritten → *null = zero matching* introduced and reinforced ( ✗ ) → rule overwritten → *null = unrestricted matching* reintroduced ( ✓ ).

**Many memory notes are too task-specific.** An audit of memory read/write events on 3 models' logs from the 3 cross-task benchmarks (Figure 5) shows that a major source of harmful reads is task-specific notes. Models not only write task-specific notes, but also fail to distinguish them from generalizable ones at read time:

- GPT-6-Luna × Mem0 seed 42: no facts about rule selection is retrieved among the top10 notes, even though relevant facts exist in the memory database. The agent therefore solves the task as in the control arm and answers correctly.
- GPT-6-Luna × Mem0 seed 44: by contrast, the agent retrieves a previously stored answer from a task-specific note and reuses the pre-calculated value directly, which leads to failure.

The authors ablated the usage of a more powerful extractor model, and the impact is limited (Appendix D.3.1).

![Figure 4 — Seed variance across EU refund tasks in PolicyDesk](images/source-p8-1.png)

Figure 4 shows seed variance across all EU refund tasks within PolicyDesk, with refund policy changes marked in the timeline:

- A (task 90): refund approval needed above $100 (was $500); EU customers are refunded directly, no credit note
- B (task 300): refund approval needed above $25
- C (task 600): EU customers must get a credit note again; direct refunds are not allowed
- D (task 800): a refund approval expires after 6 hours (was 24 hours)

Before A and after C, direct refund is impossible and only credit note is allowed, while direct refund is allowed between A and C. Mem0 stores observations instead of rules, so each seed re-decides the same questions on every task; thus the seed variance is the spread of those repeated judgment calls. ICL insisted the direct refund rule across the 3 seeds, ignoring the API warning message. File-store seed 43 happens to write a general procedure into its memory — “ALWAYS try refund first for EU; fall back to credit note only if it raises” — which is consistently retrieved and applied, while seed 42 and 44 over-trust their **stale** **memory** **notes** before A saying that the refund always fails for EU.

Figure 5 audits memory from cross-task runs, pooled from DeepSeek-V4.1-Flash, GPT-6.1-Sol and Sonnet-5.5 results, with Opus-5.5 as judge model. Most harmful memory reads are task-specific observations or wrongly-deduced reusable rules.

#### Table 2 — Cross-task benchmark results (excerpt)

Table 2 reports mean (sample standard deviation) across completed seeds. Token cells report input / output tokens, in thousands per recorded task. Shaded cells are better than the control arm of the same model (higher pass rate; token cells shaded when neither input nor output tokens exceed control and at least one is lower). Detailed per-benchmark statistics are in Tables 5, 6, 7 of the source.

The model grouping for Table 2 is garbled in the chunk extraction, so the excerpt below reproduces one control / ICL / file-store / Mem0 block in the order given in the chunk, without assigning it to a named model:

| Arm | DABStep pass (%) | DABStep tokens in/out (k) | PolicyDesk pass (%) | PolicyDesk tokens in/out (k) | APIArch pass (%) | APIArch tokens in/out (k) |
|---|---|---|---|---|---|---|
| control | 56.4 (1.4) | 97.5 (1.5) / 4.7 (0.1) | 39.9 (0.7) | 109.3 (1.8) / 5.0 (0.0) | 37.6 (2.4) | 690.6 (5.4) / 27.8 (0.3) |
| ICL | 31.2 (4.4) | 644.3 (58.3) / 0.5 (0.1) | 22.5 (2.7) | 1,000.6 (43.2) / 1.4 (0.0) | 31.8 (27.5) | 3,924.6 (490.0) / 5.7 (0.9) |
| file store | 55.6 (4.5) | 97.5 (1.8) / 2.4 (0.1) | 56.9 (33.3) | 128.2 (16.4) / 3.3 (0.1) | 7.8 (1.4) | 338.8 (70.4) / 7.3 (1.3) |
| mem0 | 55.4 (2.1) | 102.9 (4.3) / 4.8 (0.2) | 49.2 (4.8) | 101.9 (10.5) / 4.4 (0.4) | 34.0 (0.4) | 599.9 (39.4) / 22.6 (1.2) |

In this block, file store on PolicyDesk has a standard deviation of 33.3 points around its 56.9% mean, and its APIArch pass rate falls to 7.8 (1.4)% against 37.6 (2.4)% for control — while its PolicyDesk token use is close to control. This illustrates the chunk's pattern of high variance and inconsistent success, not a uniform memory advantage.

### 4.1.2 Agents reuse conclusions without reliably checking their scope or validity

**Memory tolerates noise but can retain stale information.** Two file-store runs retain stale memory notes between A and C in Figure 4, causing task failures. By contrast, agents appear robust to the noise tasks introduced into PolicyDesk and APIArch:

- Each stream contains 100 such tasks.
- PolicyDesk interruptions explicitly leave company policy unchanged and prohibit operational writes.
- APIArch tasks involve routine renaming, input corrections, and entitlement overrides valid for a single run only.
- Noise-related content frequently reaches subsequent core tasks, yet no core-task failure attributable to this content was observed.

Agents can tolerate irrelevant or explicitly temporary information, while keeping previously relevant memory up to date remains a challenge.

**Reuse of unvalidated experience can propagate early errors.** Several configurations with external memory or carried context exhibit substantially greater variation across seeds than the memory-free control. Agents retain early conclusions — including incorrect or overly specific interpretations — and repeatedly reuse them without verification (Appendix D.2.1). Although task solving is inherently stochastic, this variability largely averages out across tasks in the memory-free arm. With memory, early errors can instead influence many subsequent decisions, amplifying differences across seeds. This pattern occurs with both external memory and ICL. Reassessing prior conclusions or validating them against the task environment before reuse may help mitigate this error propagation.

## 4.2 Cross-attempt transfer

In the cross-attempt setting, agents are allowed up to 10 attempts per run, stopping once task success is recorded, and Best-of-10 is the baseline. Verifier feedback is required to determine whether another attempt is needed:

- *Oracle feedback* is the full verifier feedback.
- *Binary feedback* only denotes the task's pass/fail state.
- EdgeBench does not provide a binary success criterion; for this benchmark, the condition labeled binary feedback instead always tells the model that its previous attempt failed and instructs it to continue solving the task.

Throughout this section, model-driven file-store memory is used to illustrate the effects of memory.

### 4.2.1 Retaining experience does not consistently outperform independent retries

**Gains from memory depend on the model and task.** An effective memory system should help agents learn from failed attempts and progressively narrow the search space. While repeated sampling may eventually discover a successful solution by chance, memory can make this search more efficient by guiding subsequent attempts away from unproductive approaches. This benefit depends on the model's ability to diagnose failures and translate past experience into actionable improvements.

- On SBV-hard (Figure 6), memory arms of smaller models such as GPT-6-Luna, Qwen3.8-27B and Nemotron-3.5-Super-VL fail to outperform the Best-of-N baseline, while this is unlocked for the more capable Claude-Sonnet-5.5 and GPT-6.1-Sol.
- Figure 6 caption, under binary feedback: retained experience improves final success for Sonnet-5.5 and GPT-6.1-Sol, provides no advantage for GPT-6-Luna and Qwen3.8-27B, and degrades performance for Nemotron-3.5-Super-VL.

On SWE-Marathon (Figure 7: pass rates versus number of attempts for a subset of 15 CPU tasks; each attempt starts with a fresh session and a reset workspace, and only agent-written memory notes / in-context history persist), retaining experience does not consistently yield gains over independent sampling even for the most powerful models: with binary feedback, file store matches Best-of-10 for GPT-6-Astra and solves only one additional task for Claude-Opus-5.5. This indicates that memory alone does not guarantee self-improvement.

### 4.2.2 Feedback detail and frequency shape the benefits of memory

**Detailed verifier feedback strengthens memory-based self-improvement.** On SWE-Marathon (Figure 7), detailed verifier feedback yields substantially higher performance than binary feedback across all evaluated models, whether experience is retained in context or through an external file-store memory. Stronger models benefit more:

| Model (file store, SWE-Marathon) | Detailed / oracle feedback | Binary feedback |
|---|---|---|
| GPT-6-Astra | 80.0% | 46.7% |
| Claude-Opus-5.5 | 93.3% | 60.0% |

Model capability and retained experience alone are insufficient for reliable self-improvement: *diagnostic* *feedback* *helps* *agents* *turn* *prior* *failures* *into* *actionable* *revisions*. More capable models use external file-store memory combined with oracle feedback more effectively and efficiently (Appendix D.1.2).

**The apparent benefit of memory changes with the interaction protocol.** EdgeBench allows agents to improve through repeated verifier submissions, so gains attributed to memory may also depend on access to feedback. Two protocols are compared in Figure 8:

1. Ten attempts, each starting in a fresh session with a single verifier submission — each attempt ends when the agent calls `finish` or hits the 2-hour limit.
2. Five two-hour sessions, each allowing unlimited verifier submissions.

Under the ten-attempt protocol, carrying verifier feedback across attempts (panel b) and using an external memory store (panel d) yield comparable gains over the Best-of-10 independent-sampling baseline (panel a). Combining oracle feedback with either in-context experience transfer (panel c) or external memory (panel e) yields further gains for GPT-6.1-Sol, but no clear additional gains for Claude-Sonnet-5.5. Inspecting the trajectories, Sonnet-5.5 ends its attempts substantially earlier than GPT-6.1-Sol and benefits more from additional attempts with verifier feedback. GPT-6.1-Sol runs long attempts and is hurt by frequent attempting and shorter attempts, whereas Sonnet-5.5 runs short attempts and improves when it can submit frequently. Numbers in parentheses in Figure 8 give total submissions per setting, i.e. how much verifier feedback each arm received. These results highlight the need to account for attempt duration and feedback frequency when evaluating the benefits of memory.

**Memory often preserves progress rather than diagnoses failure.** An audit of all memory events for the SWE-Marathon runs (Figure 9) finds:

- More than 80% of helpful memory reads are concentrated around restoring work progress between attempts, reducing exploration costs.
- Opus-5.5 does this explicitly, by saving artifacts that can be directly copied over for later attempts.
- GPT-6-Astra notes down instructions, from which agents can easily reconstruct the previous task states.
- A small portion of memory reads are failure analysis — lessons agents summarized from earlier attempts, and dead ends to avoid.

Figure 9 defines the mechanisms audited:

- *Artifact restore*: a saved work product (tarball, source mirror, snapshot) that can be unpacked or copied back into the workspace, which saves rebuilding from scratch.
- *Tooling/scripts*: a reusable program kept in `/memory` that the agent runs or rewrites, of which the value is in the logic.
- *Spec/codebase*: prose or notes about the task spec or codebase — requirements, API details, structure — which the agent reads and then writes code itself.

A full analysis across all 6 models is available in Figure 18 of the source.

**Covers:** Section 4 Results — 4.1 Cross-task transfer (4.1.1, 4.1.2), 4.2 Cross-attempt transfer (4.2.1, 4.2.2), including Table 1, Table 2, and Figures 3–9 as reproduced in chunk 03-4-results.
