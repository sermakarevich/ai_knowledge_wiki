[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# MemRSI: Learning Self-Improving Memory Agents via Recursive Policy–Harness Evolution
**In one sentence:** MemRSI learns self-improving personal memory agents by combining a multimodal Memory Environment, SFT plus State-Conditioned GRPO policy learning, and recursive evolution where the manager diagnoses failures, revises its own learning harness, and keeps revisions only when further learning improves memory utility.
## Key points
- Fixed-harness RL limits improvement: as the memory policy improves its failure modes change, but a fixed harness keeps organizing interaction, feedback, and optimization by its original design.
- MemRSI builds a multimodal Memory Environment with a structured Memory Bank, validated operations, source evidence, and outcome feedback.
- Memory Policy Learning initializes the manager through SFT and State-Conditioned GRPO (SC-GRPO).
- Recursive Policy–Harness Evolution lets the manager diagnose its own failures, revise the harness, and keep a revision only when further learning improves memory utility.
- On three main multimodal long-term conversational memory benchmarks, MemRSI raises the average judge score by 8.6 points over the strongest controlled baseline.
- A policy trained only on Mem-Gallery improves over its untrained manager in all seven unseen evaluation settings without adaptation, by up to 11.3 points.
- Benefits hold across 4B, 9B, and 27B memory managers and extend to diverse answer models, including proprietary LLMs such as GPT and Claude.
---
## Paper header and abstract
**Covers:** Title block through abstract (chunk lines 1–35)

MemRSI: Learning Self-Improving Memory Agents via Recursive Policy–Harness Evolution. Authors listed as Litong Liu* (Georgia Institute of Technology), Tianxin Wei*† (Meta AI, project lead), plus co-authors from UIUC, Stanford, National University of Singapore, and Meta AI; equal-contribution note; correspondence Litong Liu and Tianxin Wei; date November 26, 2026; `arXiv:2611.36706v1 [cs.CL] 26 Nov 2026`.

Verbatim problem statement from abstract:

> "However, memory policy learning typically relies on a harness designed in advance. As the policy improves, its remaining failure modes and learning needs change, while a fixed harness continues to organize interaction, feedback, and optimization according to its original design, which can limit further improvement."

Verbatim framework summary from abstract:

> "MemRSI builds a multimodal Memory Environment with a structured Memory Bank, validated operations, source evidence, and outcome feedback; initializes the manager through Memory Policy Learning with SFT and State-Conditioned GRPO (SC-GRPO); and applies Recursive Policy–Harness Evolution, in which the manager diagnoses its own failures, revises the harness, and keeps a revision only when further learning improves memory utility."

Reported results (abstract):

| Setting | Claim |
|---|---|
| Three main multimodal long-term conversational memory benchmarks | Average judge score +8.6 points over strongest controlled baseline |
| Policy trained only on Mem-Gallery, seven unseen evaluation settings, no adaptation | Improves over untrained manager in all seven, by up to 11.3 points |
| Manager scales | 4B, 9B, and 27B memory managers |
| Answer models | Diverse answer models including proprietary LLMs such as GPT and Claude |

## Figure 1: Fixed-harness RL versus MemRSI
**Covers:** Figure 1 caption and panel text

Left panel — Fixed-Harness RL: policy learning with a fixed learning harness H; hand-written rules once set; fixed schema/memory fields fixed; fixed credit and rewards/reward rules fixed; trajectory rollout unit fixed; H stays unchanged (only π updates); limited feedback leads to learning plateaus; persistent failures remain.

Right panel — MemRSI: Recursive Policy–Harness Evolution: the policy improves and in turn revises its learning harness, recursively; loop is Reflect on successes and failures → Propose a revision to its harness → Evolve/continue learning under new H′; sequence (πt, Ht) → (πt+1, Ht+1) → (πK, HK); policy and harness co-evolve recursively; fails → reflects → revises harness → learns missed cases.

Verbatim caption:

> "Figure 1 Fixed-harness RL versus MemRSI. Left: the harness stays fixed while the policy improves. Right: MemRSI uses the manager's successes and failures to revise the harness, continues learning, and keeps the revised policy–harness pair when validation improves."

## 1 Introduction
**Covers:** Section 1 introduction text

- LLM agents are increasingly deployed in long-horizon settings such as software engineering, web navigation, and personal assistance, with interactions extending across many sessions.
- Memory need is pronounced in personal assistance: information shared in early sessions may be needed long afterward; example given is a user sharing a photograph of a plant, later correcting its name, and describing a change in condition weeks afterward.
- Relying on entire conversation history is insufficient: models become less reliable over long inputs and raw history leaves the current state implicit.
- Agents need memory selecting and storing information across sessions. Earlier systems use hand-designed rules; following RL post-training success, recent methods train a memory manager using later answer accuracy as reward, with subsequent work adding intermediate and decision-level signals.
- Central challenge quoted verbatim:

> "However, continued memory-policy improvement faces a central challenge: the learning and testing loop is usually organized by a harness designed in advance, while the policy's needs evolve."

- The harness determines how the manager interacts with memory, receives feedback, and turns experience into policy updates. As the policy improves, remaining failure modes change, but a fixed harness cannot adjust guidance. For memory agents, persistent state and interdependent operations make needs behavior-dependent: a failed answer may reflect an earlier write, a later update, retrieval, or answering.
- Connecting outcomes to memory interactions and supporting evidence makes it possible to identify where the harness should adapt.
- Prior-routes summary in chunk: Mem0 and A-Mem use designed prompts to extract, link, and revise entries; MemGPT, MIRIX, and M2A organize interaction through hierarchies or specialized components; Memory-R1 and Mem-α train memory decisions from downstream outcomes; MemBuilder, Fine-Mem, and Memory-R2 improve feedback for learning decisions. These improve content or policy within a chosen design, while the procedure for further improving the manager is generally prescribed.
- Less explored: how the manager's own memory experience can guide revisions to that design as limitations change. Recursive self-improvement (RSI) is cited as the general route: the current manager identifies emerging weaknesses from memory construction and use, proposes a harness revision, and learns from the revised process.
- MemRSI design, following Memory-R1: assigns memory construction and question answering to two models — a trainable memory manager writes a persistent Memory Bank, and a frozen answer agent reads the bank to answer questions.
- The Memory Environment integrates multimodal observations, Memory Bank, validated state transitions, source-evidence access, and outcome feedback. The Memory Bank organizes current states, historical episodes, and atomic evidence; execution and feedback records make the manager's behavior available for diagnosis.
- Within this environment, Memory Policy Learning initializes the manager through SFT and RL. Recursive Policy–Harness Evolution then adapts the harness: the manager diagnoses its experience, proposes a revision, and learns under the revised harness.
- Each revision is judged by the memory utility obtained after further learning under a fixed read protocol; successful policy–harness pairs guide subsequent rounds.
- Chunk ends mid-sentence: "Extensive experiments on eight evaluation settings against eleven memory baselines demonstrate the scalabil-" (remainder not in this chunk).
**Covers:** Title/abstract through Section 1 up to chunk line 117 (truncated mid-sentence)
