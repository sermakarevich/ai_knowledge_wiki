> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview and the CLM Idea

**In one sentence:** Context Language Models (CLMs) let a language model manage its own context by treating the context as an editable file, which beats hand-built context-management harnesses on accuracy and compute across long-horizon tasks and also enables in-context and reinforcement learning of context-management strategies.

## Key points
- A CLM treats context as a file the model can freely edit (append, or edit with Bash); every edit is synced immediately to the model's live context for the next turn.
- Formally, a standard LM only appends: c_{t+1} = c_t ⊕ f_θ^LM(c_t). A CLM makes context an artifact of the model: c_{t+1} = f_θ^CLM(c_t), where f can be an arbitrary function the CLM controls.
- Zero-shot CLMs (e.g. Qwen3.6-27B, GPT5.6-Sol) get 11.4% higher accuracy with 21.5% fewer prefix-reuse FLOPs than the strongest baseline on BrowseComp-Plus.
- On 12-hour EdgeBench (10-task subset) CLM scores 5% higher with 59% fewer prefix-reuse FLOPs; on a 24-hour six-repository agent-swarm task it gets 65% greater end-to-end speedup at the same compute.
- Skill documents evolved through a standard optimization loop improve held-out ContextBench accuracy by up to 35.9 points at lower compute; online RL (success-gated efficiency advantage in stepwise GRPO) lifts Qwen3.5-9B on BrowseComp-Plus from 28.8% to 42.5% (+47.6%) with 12% fewer FLOPs.
- Arbitrary mid-context edits break prefix caching, so the paper introduces prefix-reuse FLOPs for accounting and Suffix Cache Reuse (SCR), which cuts server-side compute by 35% versus standard SGLang at matched performance.
- ContextBench is introduced as a diagnostic benchmark that separates context management from reasoning and knowledge.
- Emergent behaviors include trackers for multi-agent orchestration, a new chat role for internal notes, and reusable context-management functions.

---

## Abstract
CLMs are "language models that natively manage their own context", implemented by "treating the context as a file and allowing the model to make unrestricted updates to this file". The model learns what to keep in context, and the design extends to multi-agent systems where several agent contexts coexist as files.

| Result | Number |
|---|---|
| BrowseComp-Plus accuracy | +11.4% with 21.5% fewer FLOPs |
| 12-hour EdgeBench | +5% score, 59% fewer FLOPs |
| 24-hour multi-repo agent swarm | 65% greater improvement, same compute |
| ContextBench held-out accuracy (skill evolution) | up to +35.9 points, less compute |
| Qwen3.5-9B online RL on BrowseComp-Plus | +47.6%, 12% fewer FLOPs |
| Suffix Cache Reuse vs standard SGLang | 35% less server-side compute, matched performance |

Code: https://github.com/facebookresearch/context-language-models (Correspondence: Rulin Shao; date September 30, 2026; arXiv 2609.37725v1, cs.AI). Authors are from University of Washington, Meta Superintelligence Labs, MIT and Trillium Labs.

## 1 Introduction

### Motivation
Context management is "not traditionally a native LM capability". Prior work relies on harnesses that are hand-engineered or optimized offline by agents, or adds a constrained set of tools with fixed strategies (compaction, offloading, retrieval) to the action space. The authors show that "giving LMs unrestricted access to manage their own context outperforms human-designed baselines", echoing The Bitter Lesson (Sutton, 2019): let LMs search for and learn strategies beyond human priors.

### Implementation
The context is mirrored into a storage space with LM write access. The LM can append newly generated tokens or use Bash to edit the file freely; each change is synchronized to the live context. Multiple context files can coexist for agent-swarm or subagent workloads.

### Serving challenge
Serving systems normally reuse cached states only for matching prefixes, so in-the-middle edits force re-prefilling. Responses:
- **Prefix-reuse FLOPs:** capture trajectory-wide costs of decoding, prefilling and re-prefilling under standard serving; CLMs stay more compute-efficient under it.
- **Suffix Cache Reuse (SCR):** reuses cached states beyond the matching prefix, reducing re-prefilling while empirically preserving task performance.
- **ContextBench:** diagnostic benchmark decoupling context management from reasoning and knowledge, revealing limits of existing methods.

### Headline results
Applied zero-shot to Qwen3.6-27B and GPT5.6-Sol, CLMs beat baselines and task-specific harnesses on tasks from hundreds to thousands of turns and up to 24 hours.
- BrowseComp-Plus (deep research): +11.4% accuracy, 21.5% fewer prefix-reuse FLOPs than the strongest baseline.
- TerminalBench 2.1: matches the strongest baseline's accuracy with 29.5% fewer FLOPs.
- Mathematical optimization: beats specialized evolutionary harnesses such as OpenEvolve by up to 16.8% (Heilbronn) and 3.0% (circle packing).
- Software optimization: beats Codex-style summarization; 12-hour EdgeBench +5% with 59% fewer FLOPs; 24-hour six-repo swarm 65% greater end-to-end speedup at same compute.
- SCR: 35% lower server-side compute than standard SGLang, matched performance.

### Learning context management
- **Steering:** users can steer strategy simply by telling the agent the desired approach.
- **In-context skill evolution:** a skill document of useful procedures is evolved for reuse; held-out ContextBench accuracy up by as much as 35.9 points at lower compute.
- **Training:** a success-gated efficiency advantage in stepwise GRPO rewards efficient trajectories among successful ones. Qwen3.5-9B goes from 28.8% to 42.5% on BrowseComp-Plus, beating a Codex-style summary harness trained with the same recipe by 0.4 points with 38.8% fewer FLOPs.

### Figure 1 (caption summary)
(a) qualitative creative context-management behaviors; (b) out-of-the-box gains at lower cost on BrowseComp-Plus and Software World (agent swarm optimizing six interdependent repositories); (c) following textual instructions and evolving strategies via skill evolution on ContextBench; (d) online RL with success-gated efficiency advantage for stepwise GRPO improves accuracy and efficiency together.

**Covers:** Title, abstract and Section 1 Introduction (pages 1-3)
