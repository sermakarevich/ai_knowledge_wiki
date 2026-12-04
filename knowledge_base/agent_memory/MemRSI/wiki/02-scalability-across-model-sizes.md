[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scalability of MemRSI Across 4B, 9B, and 27B Managers
**In one sentence:** MemRSI improves memory managers at 4B, 9B, and 27B scales by an average of 8.6 judge points over the strongest baseline, with recursive evolution further improving the 9B/27B managers and the evolved 9B policy transferring to seven extra settings and diverse answer models.
## Key points
- MemRSI is evaluated across 4B, 9B, and 27B memory managers with an average gain of 8.6 judge points over the strongest baseline on three main multimodal long-term conversational memory benchmarks.
- Recursive evolution further improves the outcome-trained 9B and 27B managers beyond initial policy learning.
- The evolved 9B policy generalizes to seven additional evaluation settings without adaptation.
- The resulting memories also benefit diverse answer models, including proprietary LLMs such as GPT and Claude.
- The Memory Environment links current state, historical changes, and atomic multimodal evidence to the operations that produced them, making downstream failures traceable to memory decisions and original sources.
- The harness H governs how the manager interacts with memory, what feedback it receives, and how feedback updates the policy; policy learning produces the initial pair (θ0, H0), and evolution revises θ and H together.
- The Memory Bank is defined as Mt = (St, Ht, Rt), separating currently valid State, dated-event History chain, and atomic Records linked to their source session.

---
## Scalability claim and contributions
**Covers:** chunk 02-2-ity-of-memrsi-across-4b, intro tail / contributions list

> "ity of MemRSI across 4B, 9B, and 27B memory managers, with an average gain of 8.6 judge points over the strongest baseline on the three main multimodal long-term conversational memory benchmarks."

- Recursive evolution further improves the outcome-trained 9B and 27B managers.
- "The evolved 9B policy generalizes to seven additional evaluation settings without adaptation."
- "The resulting memories also benefit diverse answer models, including proprietary LLMs such as GPT and Claude."

Main contributions as stated in chunk:

| Contribution | What the chunk says it provides |
|---|---|
| Stateful Multimodal Memory Environment | Integrates structured Memory Bank, validated memory interactions, original-evidence access, and controlled outcome feedback; foundation for policy learning and diagnosis of the agent's changing needs |
| Recursive Policy–Harness Evolution | Agent-driven revisions grounded in the current manager's memory experience, retaining the revised policy–harness pair only when further learning improves memory utility and inheriting useful changes into subsequent rounds |
| Extensive Empirical Validation | Consistent improvements across 4B to 27B, strong transfer to seven additional settings without adaptation, generalization across diverse answer models including GPT and Claude |

## Related work context in this chunk
**Covers:** chunk 02-2-ity-of-memrsi-across-4b, §2 Related Work

- Memory for multimodal agents: progressed from preserving long histories to organizing and learning reusable knowledge; includes hierarchical/summarization systems, editable linked entries (Mem0, A-Mem, Zep), multimodal organization with original-evidence recovery, audiovisual-stream learning, and memory benchmarks for temporal reasoning, updates, visual grounding, and evidence recovery.
- Learned managers optimize memory decisions from downstream feedback; long-horizon optimization and memory-specific methods improve feedback and credit assignment, while CMI-Mem adds a query-independent information signal; MemSkill and EvolveMem adapt construction/reading skills or retrieval configuration.
- Chunk's diagnosis of the gap:

> "These advances largely focus on memory organization, retrieval, or valuation under a harness designed in advance."

> "Stored content and aggregate answer scores alone cannot reveal which operation introduced a failure or which source observation it misrepresented."

> "MemRSI links current state, historical changes, and atomic multimodal evidence to the operations that produced them, making downstream failures traceable to memory decisions and their original sources."

- Self-improving agents: from accumulating reflections/insights/strategies with fixed weights, to searching prompts/designs/code and harnesses, to updating weights (SkillRL, Self-Improving Memory, Terminal-RSI) and jointly adapting training procedure and policy (population-based training, AutoRL, Eureka, Self-HPO, HarnessRL, Continual Harness).
- Chunk's distinction for MemRSI:

> "MemRSI defines a memory-specific recursive framework in which the current manager uses environment states, operation histories, and source evidence to revise its harness, which can cover how memory is built and read, what feedback is measured, and how that feedback updates the policy; the revised policy–harness pair is retained only when further learning improves utility under a fixed read protocol."

## Methodology overview and memory environment
**Covers:** chunk 02-2-ity-of-memrsi-across-4b, §3 intro and §3.1 start

> "A memory policy trained under a fixed harness eventually stops improving: the feedback that helped it early on no longer matches the mistakes it still makes."

- MemRSI lets the policy revise that harness itself.
- Three parts: Memory Environment records how each memory decision changes the bank and affects later answers (§3.1); Memory Policy Learning trains a capable manager under the initial harness (§3.2); Recursive Policy–Harness Evolution has the manager diagnose remaining failures, propose a harness revision, and keep it only if learning under it improves memory quality (§3.3).
- Notation: H denotes the agent harness; θ denotes policy parameters; Memory Policy Learning produces the initial pair (θ0, H0); Recursive Policy–Harness Evolution revises θ and H together.

In the Memory Environment:

> "the manager reads each session and writes changes into a persistent Memory Bank; later, a fixed reader answers questions from that bank, and answer quality is the feedback"

- A deterministic executor applies validated changes.
- Every entry keeps links to its source evidence and to the operations that produced it, so outcomes can be traced back to decisions.

Memory Bank definition (Eq. 1 in chunk):

```text
Mt = (St, Ht, Rt),  (1)
```

| Component | Role per chunk |
|---|---|
| State St | Currently valid knowledge about each entity; keeps only the new value when a later observation supersedes an entry |
| History Ht | What happened to the user as a chain of dated events across sessions, preserving an order that a single state entry cannot show |
| Records Rt | Individual facts, instructions, and visual observations as atomic entries, each linked to the session it came from |

- Chunk's stated rationale: a raw transcript keeps every observation but leaves current state implicit; a rolling summary keeps current state but loses what it replaced; the bank therefore separates what is true now, how it came to be, and what was actually observed.
