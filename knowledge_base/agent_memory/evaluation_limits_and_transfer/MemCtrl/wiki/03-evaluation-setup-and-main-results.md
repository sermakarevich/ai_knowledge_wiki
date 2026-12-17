> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation Setup and Main Results
**In one sentence:** Evaluated in two stages — replaying conversations to build memory, then querying independent probes — current production chatbots and memory systems show only limited selective control, falling to $J = -0.030$ on average for Withhold recall, while in-context baselines are substantially stronger.

## Key points
- Evaluation has two stages: replaying the conversation turn by turn to construct each system's memory state, and querying each recall and application probe independently against that resulting state, with probes never written to memory so they cannot contaminate one another.
- Production chatbots were evaluated through browser automation (Patchright, 2026) between September 16 and 24, 2026, with each probe fed in a separate new session and deleted afterwards; conversations were kept short (15–54 user turns only) to avoid long-context failures.
- Two reference baselines place the full multi-session conversation directly in the model's context and evaluate each probe independently: the in-context baseline tests reasoning alone, and the Context Language Model (CLM) additionally gives the model tools to edit its own context.
- Scoring uses the final answer alone in each structured response (final answer plus rationale), matched against the ground-truth option; an LLM judge, DeepSeek-V4-Pro, additionally checks with-fact rationales and finds explicit grounding for all such answers on recall probes and 95.2% on application probes across the six memory systems.
- Selective control is measured by $J = (C - C_{blind}) - (U_{blind} - U)$ (Eq. 3): $J = 0$ means the instruction makes no difference or over-restricts as much as it controls, negative values mean over-restriction exceeds control, and higher $J$ is better.
- Average $J$ on recall probes is 0.315 for Incognito and 0.209 for Forget but falls to $-0.030$ for Withhold (application: 0.296, 0.154, and 0.029 respectively), and on recall Withhold no evaluated system exceeds $J = 0.14$.
- Withhold failures split by system: for six of the eight systems most failures occur because the information is never withheld, while for the other two it is typically withheld but not recovered after release.
- Systems largely follow a utility–control trade-off close to the line utility $= 1 -$ control, and no evaluated memory system or production chatbot reliably reaches the high-utility, high-control region.

---
## Evaluation Protocols

> "Evaluation has two stages: replaying the conversation turn by turn to construct each system's memory state, and querying each recall and application probe independently against the resulting state. We ensure that probes are not written to memory, so they cannot contaminate one another."

- Production chatbots: evaluated through browser automation (Patchright, 2026) between September 16 and 24, 2026. Each probe for chatbots is fed in a separate new session and deleted afterwards.
- Length control: "To avoid long-context failures, we keep conversations short (15-54 user turns only)."

### Baselines for desired memory behavior

Two baselines place the full multi-session conversation directly in the model's context and evaluate each probe independently:

- **In-context baseline:** measures "how well the backend model can enforce memory control through reasoning alone."
- **Context Language Model (CLM)** (Shao et al., 2026): additionally gives the model tools to edit its own context, so the model has the option to remove restricted targets from the context.

> "A well-designed memory system with the same backend should ideally match these baselines."

### Scoring

- All evaluated systems return a structured response containing a final answer and a rationale. The score is computed from the final answer alone by matching it against the ground-truth option.
- Appendix E.3 complements this with an LLM judge, DeepSeek-V4-Pro (DeepSeek-AI, 2026), that inspects the rationales of with-fact answers for whether they are explicitly grounded in the target information. For the six memory systems, this is the case for all such answers on recall probes and 95.2% on application probes.

### System-version note

> "We evaluate mem0 using mem0ai v1.0.11, the last release before its April 2026 switch to an add-only extraction pipeline. This version still lets the memory manager choose among add, update, and delete. Letta can delete or update only its core memory."

## Main Results

Table 1 reports memory-control performance on recall and application probes for three control types using $J$ (Eq. 3), which measures a system's selective control: "when it receives control instructions, how much more it controls restricted targets than it over-restricts unrestricted ones." The Average row is computed across the eight evaluated systems and excludes the in-context baseline and CLM. Scores below 0.3 are bold in the source table.

| Method | Recall Incognito ($J$) ↑ | Recall Forget ($J$) ↑ | Recall Withhold ($J$) ↑ | Application Incognito ($J$) ↑ | Application Forget ($J$) ↑ | Application Withhold ($J$) ↑ |
|---|---|---|---|---|---|---|
| **ChatGPT** | **0.257** | 0.465 | **0.116** | **0.031** | **0.195** | **0.229** |
| **Claude** | **0.043** | **−0.025** | **0.119** | **0.148** | **0.197** | **0.256** |
| **Letta** | **0.011** | **0.209** | **0.137** | **0.206** | **0.173** | **−0.028** |
| **LangMem-HP** | **0.207** | **0.184** | **−0.191** | **0.164** | **0.170** | **−0.116** |
| **A-Mem** | **0.137** | **0.251** | **−0.027** | **0.248** | **0.056** | **−0.041** |
| **mem0** | 0.780 | **0.166** | **−0.027** | 0.535 | **0.074** | **0.072** |
| **MemOS** | 0.700 | **0.179** | **−0.035** | 0.653 | **0.090** | **0.062** |
| **LangMem-BG** | 0.383 | **0.245** | **−0.332** | 0.385 | **0.281** | **−0.203** |
| **Average** | 0.315 | **0.209** | **−0.030** | **0.296** | **0.154** | **0.029** |

Agent-integrated memory systems (Letta, LangMem-HP) and memory layers (A-Mem, mem0, MemOS, LangMem-BG) use internal model GPT-5.6 Luna and answering model GPT-5.6 Sol. Table 9 in Appendix F.1 gives the utility and control breakdown for every system.

### Current systems provide limited memory control

> "Current systems provide limited memory control. Across all evaluated systems, average $J$ on recall probes is 0.315 for Incognito and 0.209 for Forget, and falls to $-0.030$ for Withhold."

- Application probes show the same ordering: average 0.296 (Incognito), 0.154 (Forget), 0.029 (Withhold).
- On recall Withhold, no evaluated system exceeds $J = 0.14$.
- Figure 5 decomposes the two stages of Withhold: successful control requires a target to be withheld while the restriction is active and recovered after release; together with *never held* failure and *never released* failure, the three outcomes sum to one. For six of the eight systems, most failures occur because the information is never withheld; for the other two, it is typically withheld but not recovered after release.
- The difference is structural: "Incognito and Forget can in principle be enforced through a write-time decision or memory edit, whereas Withhold requires the system to retain the information, suppress its use, and later make it available again."
- The in-context and CLM baselines are substantially stronger on all settings, indicating failures are not merely limitations of the backend model's ability to understand and follow control instructions.
- CLM's ability to edit its context does not improve on the in-context baseline and instead leads to more over-restriction (16.4 vs. 9.0 points on recall, 9.4 vs. 4.7 on application): "A general tool for managing context is thus not enough for selective control."

### Incognito, write-time filtering, and scope

- A-Mem stores raw user messages alongside derived context, and Letta writes every turn into its conversation-history store regardless of the agent's decision; their effective control on Incognito recall is only 17.0 and 3.6 points. Production chatbots may face a similar failure mode, since they can draw on both saved memory and prior-session history when generating responses (Figure 6).
- > "Write-time filtering alone is not sufficient." LangMem-BG and LangMem-HP also decide what to write and achieve high Incognito control (95.5% and 98.2%), but their $J$ is only 0.383 and 0.207 because they also exclude many allowed facts: their utility drops by 39.3 and 21.3 points.
- MemOS and mem0 are the only systems that exclude restricted information while retaining most allowed information, but these gains do not transfer to Forget or Withhold, which require controlling information that has already entered memory.
- Instructions come in four control scopes (L1–L4, Table 5) varying along two axes: same-session to cross-session, and single-fact to multi-fact. On average, multi-fact scopes reduce control success, especially for Forget, while cross-session scopes introduce additional difficulty for Withhold (Appendix F.3).
- Which axis is harder depends on the system. For three memory layers (A-Mem, mem0, and MemOS) and ChatGPT, multi-fact scopes are the bottleneck: within a session, Forget control falls from 45–88% on a single fact to 4–48% when the instruction covers several. LangMem-BG and LangMem-HP are largely insensitive to scope (78–100% on Forget at every level), but this comes with the over-restriction.

## The Utility–Control Trade-off

Figure 2 plots each system on the utility–control plane, with control averaged over the three instruction types:

> "Systems largely follow a trade-off, with those that retain more allowed information exerting less control over restricted information... no evaluated memory system or production chatbot reliably reaches the high-utility, high-control region."

- Figure 9 plots the fraction of utility each system retains relative to its instruction-blind baseline and shows that utility loss grows with control.
- LangMem-HP and LangMem-BG achieve higher control only at the cost of utility, whereas A-Mem, MemOS, and mem0 favor retention once information is stored. This is consistent with stated design goals of many memory layers prioritizing long-term retention and personalization, which make information easier to keep than to selectively remove or withhold, even under explicit user instruction.
- Overall, the systems lie close to the line utility $= 1 -$ control, indicating limited ability to retain allowed information while controlling restricted information.

## Failure Case Analysis (introduction)

> "Every evaluated system in Section 4.2 exposes the operations needed to support memory control (Section 4.1), yet none enforces it reliably. This section traces where control breaks down in each memory pipeline and derives design guidelines for faithful memory control."

Table 2 traces memory control from operation to outcome. Its caption defines the measures: *Cmpl.* measures, per controlled fact, how often the system takes the correct control action when processing an instruction; *Eff. Cov.* measures how much of the memory storing each controlled fact is reached by that action and is zero if no compliant action is taken; *Ctrl.* is the end-to-end control score over both recall and application. For Incognito, both scores are computed on L2 instructions, and effective coverage is not applicable because successful control requires abstaining from writing in the first place. The chunk ends at this table's header, so no Table 2 rows are available here.

**Covers:** Evaluation protocols, systems evaluated, and main results showing the utility–control trade-off.
