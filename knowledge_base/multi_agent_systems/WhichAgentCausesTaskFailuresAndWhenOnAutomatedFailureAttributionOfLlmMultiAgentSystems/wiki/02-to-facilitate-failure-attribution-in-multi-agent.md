[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# To Facilitate Failure Attribution in Multi-Agent Systems
**In one sentence:** The authors argue that benchmarks alone leave failure attribution manual, so they propose automated failure attribution in LLM multi-agent systems and introduce the Who&When benchmark of failure logs from 127 systems with agent/step/reason annotations plus a formal decisive-error formulation.
## Key points
- Fine-grained benchmarks (e.g., DevAI (Zhuge et al., 2024) vs SWE-Bench (Jimenez et al., 2023)) add metrics but failure attribution from benchmark results "remains a manual process" without addressing underlying challenges.
- The unanswered question is "which components of the agentic system require improvement?", motivating tight integration of evaluation and failure attribution.
- Inspired by the LLM-as-a-judge paradigm (Gu et al., 2024; Zheng et al., 2023), the paper proposes automated failure attribution: automatically identifying failure-responsible components without human intervention.
- The Who&When benchmark comprises failure logs from 127 LLMs-powered multi-agent systems, mixing algorithmically generated and hand-crafted systems over realistic scenarios.
- Each failure log is annotated with the failure-responsible agent, the exact failure step, and plain-language reasons; the task is to predict the agent and the decisive error step.
- Automated attribution methods evaluated on Who&When vary by model, historical context length, and presence/absence of query labels; the best method reached "only 8.77% accuracy in identifying decisive error steps within the hand-crafted agentic system."
- The formalism adopts a turn-based protocol (Hong et al., 2023; Li et al., 2023a; Wu et al., 2023) with system `M = N, S, A, P, phi` and trajectory `tau = s0, a0, s1, a1, ..., sT`.
---
## Limits of benchmarks for attribution
**Covers:** fine-grained benchmarks through manual-attribution gap

Benchmarks are becoming more fine-grained "with the hope that more metrics will enable quicker failure attribution (Zhuge et al., 2024)." Example given:

| Benchmark | Property stated in chunk |
|---|---|
| DevAI (Zhuge et al., 2024) | Coding benchmark incorporating diverse delivery requirements, offering more nuanced evaluation |
| SWE-Bench (Jimenez et al., 2023) | Focuses exclusively on final resolution rates |

> "Despite these advancements, the process of failure attribution based on benchmark results remains a manual process, merely providing more metrics as reference points without fundamentally addressing the underlying challenges."

## Proposed shift: automated failure attribution
**Covers:** evaluation-attribution integration and problem proposal

> "We argue that evaluation and failure attribution should be tightly integrated, adhering to the principle that 'evaluation is not an end in itself, but a means to improvement.' (Scriven, 1991)"

Claims in chunk:

- More research should bridge the gap between evaluation results and failure attribution, which currently relies heavily on manual labor.
- Drawing on LLM-as-a-judge (Gu et al., 2024; Zheng et al., 2023), the authors propose harnessing LLMs' judgment to bridge evaluation and failure attribution.
- New problem: "automated failure attributions in LLM multi-agent systems" — when failures occur under specific scenarios during evaluation, automatically identify responsible components without human intervention.
- Stated purpose: substitute for manual failure attribution so human resources focus on improving functionality rather than time-intensive diagnostics (Figure 1 referenced).

## Who&When benchmark setup
**Covers:** benchmark composition, instance entries, and evaluation metrics

- Who&When comprises "extensive failure logs annotated with fine-grained failure details for addressing real-world tasks," collected from 127 LLMs-powered multi-agent systems.
- Includes both algorithmically generated and hand-crafted multi-agent systems covering realistic scenarios.
- Primary task: pinpointing the agent most accountable and the exact step where the error occurred; agent prediction is the fundamental requirement, step prediction imposes a higher, more fine-grained requirement (e.g., uncovering specific reasons behind failures to facilitate targeted refinements).
- Stated role: "Who&When can serve as a foundational resource for driving progress in automated failure attribution research."

Each instance includes:

| # | Entry | Content per chunk |
|---|---|---|
| 1 | Query | A real-world question from GAIA (Mialon et al., 2023) or AssistantBench (Yoran et al., 2024) |
| 2 | Failure log | Full conversation log of a specific system failing the query |
| 3 | Agentic system information | For algorithm-generated systems: system prompts, tools, and agent names tailored to the query |
| 4 | Annotations | Failure-responsible agent, failure step, and plain-language explanation of why failure took place |

Three metrics:

| Metric | Definition in chunk |
|---|---|
| Agent-Level Accuracy | Percentage of correctly predicted failure-responsible agents |
| Step-Level Accuracy | Percentage of correctly identified decisive error steps; higher requirement than agent-level |
| Step-Level Accuracy with Tolerance | Correct if predicted step falls within tolerance range of actual mistake step |

Agentic system construction note: "Who&When includes two types of agentic systems: algorithm-generated agentic systems and one meticulously hand-crafted agentic systems, totaling 127 agentic systems equipped with diverse tools for evaluation."

## Problem formulation: decisive errors
**Covers:** Section 2 — turn-based protocol, decisive-error definition, objective

Background formalism:

- System with N agents `N = {1, 2, ..N}` operating at discrete time steps under a turn-based protocol where exactly one agent acts per step.
- System described as `M = N, S, A, P, phi` (Eq. 1), where `S` is states, `A` global actions with per-agent subsets `Ai`, `phi(t)` indicates the active agent, and `P(s_{t+1} | s_t, a_t, phi(t))` is the transition probability.
- Full trajectory `tau = s0, a0, s1, a1, ..., sT`, where `T` is terminal time/step or terminating state.

Decisive error and objective:

- A tuple `(i, t)` denotes a mistake: agent `i` active at time `t` with action `a_t` deemed a mistake (e.g., wrong reasoning).
- A trajectory may contain multiple mistakes, but not all cause overall failure; `Z(tau) = 1` if the system ultimately fails, `0` otherwise (Eq. 2).
- Counterfactual test: replace `a_t` with a "correct" action `a~_t`, keep steps before `t` unchanged, adjust steps after `t` for correctness, generating `tau^{(i,t)} = I_{(i,t)}(tau)` (Eq. 3).
- If `Z(tau^{(i,t)}) = 0` (success) while `Z(tau) = 1`, then `(i, t)` is a decisive error; indicator `Delta_{i,t}(tau) = 1` if `Z(tau) = 1` and `Z(tau^{(i,t)}) = 0`, else `0` (Eq. 4).
- In words: "`Delta_{i,t}(tau) = 1` iff fixing agent `i`'s mistake at time `t` changes `Z(tau)` from 1 (fail) to 0 (success)."
- Decisive errors are agent-time pairs `(i*, t*)` with `Delta_{i*,t*}(tau) = 1`, called failure-responsible agent and decisive error step.
- Multiple decisive errors: handled by taking the earliest error in time as the principal cause; objective `C(tau) = {(i, t) | Delta_{i,t}(tau) = 1}` (Eq. 5, truncated in chunk).

**Covers:** benchmark-motivation passage through Section 2 formulation into Section 3/3.1 instance and metric setup (127 systems; GAIA/AssistantBench queries; agent/step/tolerance metrics)
