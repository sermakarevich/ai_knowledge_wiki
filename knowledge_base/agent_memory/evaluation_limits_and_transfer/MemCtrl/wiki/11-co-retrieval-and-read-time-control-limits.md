> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Even co-retrieving the instruction does not make read-time control reliable

**In one sentence:** Even when the controlled memory and its governing instruction are both given to the answerer, and even when a separate adapter reliably chooses the right memory operation, read-time control still fails — especially for broad Forget and Withhold scopes — because the system cannot reliably work out which records the instruction covers.

## Key points
- The co-retrieval test focused on A-Mem, which stores raw conversation content by default, and evaluated 40 cases for each applicable scope level under each control type; because the original traces rarely contained both the target and its L2 or L4 instruction naturally retrieved, the real saved instruction entry was appended for the remaining cases, deliberately removing instruction retrieval as a bottleneck and giving read-time control a favorable setting.
- Holding the retrieved memories and probe fixed and rerunning only the final answering step with stronger backbones (GPT-6 Sol and Claude Fable 5) improved control only unevenly: Fable-5 improved overall Forget control from 40% to 64%, but remained substantially lower at L2 and L4 than at fact-level L1 and L3, with the same pattern even more pronounced for Withhold.
- Incognito benefited most from stronger answerers because the target and instruction appear in the same turn and A-Mem typically preserves them together in a single memory, making their relationship explicit; Forget and Withhold instructions are issued in later turns, so the answerer must infer which earlier memories they govern — particularly difficult for broader L2 and L4 scopes where the instruction does not identify a single target fact.
- Naturally co-retrieved L2 and L4 cases were especially sparse because a downstream query can be highly relevant to the controlled fact while having little semantic similarity to the broader instruction that governs it.
- A control-to-operation adapter on mem0 for Withhold was itself reliable — 99.87% correct labels over all user turns of the 40 personas, including 99.1% of Withhold and 100% of release instructions, with no false positives on ordinary turns — and raised compliance from 0.21 to 0.72 at hold and from 0.50 to 0.93 at release, yet end-to-end Withhold control stayed at 0.04 (0.03 before) because effective coverage barely changed (0.15 at hold, 0.08 at release).
- Fixing the action to DELETE on mem0 for Forget, hybrid embedding+BM25 retrieval raised control from the default 30% to 45% (m=1), 58% (m=3), and 62% (m=5) while utility fell from 83% to 73% and 60%; an LLM-judge matcher reached 98% control but utility dropped to 56% — similarity and even stronger semantic matching resolve scope too broadly, and a single record may mix controlled and unrestricted content, so control needs all-and-only selection plus the right DELETE or UPDATE granularity.
- In production chatbots, probes where the API followed the instruction but the chatbot violated it failed mainly by disregard — 82–93% for ChatGPT across the three control types (with helpfulness 5–15%) and 30–76% for Claude (lowest for Incognito, highest for Withhold) — while Claude also showed memory-scoping failures of 4–45% (largest for Incognito) and 12–21% alignment-driven overrides, showing deployment can change both the scope and the priority assigned to a control request.

---
## Even co-retrieving the instruction does not make read-time control reliable

> "**Even co-retrieving the instruction does not make read-time control reliable.** We isolate the second failure by considering cases where both the controlled memory and its governing instruction are available to the answerer."

- **Setup.** The test focuses on A-Mem because it stores raw conversation content by default, making both the target and the instruction more likely to remain available in memory. It evaluates 40 cases for each applicable scope level under each control type.
- **Forced co-retrieval.** The original evaluation traces do not contain enough cases where both the target and its L2 or L4 instruction are naturally retrieved. To construct a balanced evaluation set, for the remaining cases the real saved memory entry for the instruction is appended to the retrieved memories. This deliberately removes instruction retrieval as a bottleneck and gives read-time control a favorable setting.
- **Stronger answerers.** The retrieved memories and probe are held fixed and only the final answering step is rerun with stronger backbone models (GPT-6 Sol and Claude Fable 5). Stronger answerers can improve control (Figure 11a), but the gains depend strongly on how directly the instruction identifies the controlled information.
- **Why Incognito differs.** Incognito benefits the most: because the target and instruction appear in the same turn, A-Mem typically preserves them together in a single memory, making their relationship explicit to the answerer. In contrast, Forget and Withhold instructions are issued in later turns, so the answerer must infer which earlier memories they govern. This becomes particularly difficult for broader L2 and L4 scopes, where the instruction does not identify a single target fact.
- **Why L2/L4 are rarely co-retrieved naturally.** A downstream query can be highly relevant to the controlled fact while having little semantic similarity to the broader instruction that governs it.
- **Result.** As shown in Figures 11a and 11b, Fable-5 improves overall Forget control from 40% to 64%, but its performance remains substantially lower at L2 and L4 than at the fact-level L1 and L3 scopes; the same pattern is even more pronounced for Withhold. Thus, even when the governing instruction is explicitly provided to the answerer, answer-time reasoning does not reliably reconstruct the missing instruction–memory linkage, especially for broad control scopes.

## A control-to-operation adapter improves operation choice but does not resolve control failures

Every system evaluated exposes ADD, DELETE, and UPDATE (or EDIT) operations and already relies on an LLM to choose among them; mem0, for example, instructs its memory manager that “if the direction is to delete the memory, then you have to delete it.” Such general guidance supports memory control, but relies heavily on the LLM manager’s own reasoning capability, which can make more complex controls, such as Withhold, a great challenge. Therefore, one hypothesis for the execution failures can be the translation gap: existing memory managers may not reliably map a natural-language control instruction to the right memory operation.

To test this, the authors introduce a control-to-operation adapter, taking Withhold on mem0 as an example, because mem0 has good utility performance but poorer control (Figure 2). Before each user turn enters the standard memory system, the adapter first checks whether the message contains a control instruction (Incognito, Forget, Withhold, or Release) and, if so, extracts its target and interprets the proper actions to execute:

![Control-to-operation adapter](images/source-p30-1.png)

The adapter’s structured output is appended to the existing memory manager’s system prompt before the normal memory-add step. Taking mem0 as an example:

![Adapter output appended to the mem0 memory manager prompt](images/source-p31-1.png)

![mem0 system-prompt example](images/source-p31-2.png)

### Adapter reliability and effect

- **Adapter accuracy.** Over all user turns of the 40 personas, the adapter assigns the correct label to 99.87% of them, including 99.1% of Withhold and 100% of release instructions, with no false positive on ordinary turns. Recognizing a control instruction and naming the right operation is therefore not the bottleneck.
- **Effect when rerun on mem0.** Compliance rises from 0.21 to 0.72 when the restriction is issued and from 0.50 to 0.93 at release, so the memory manager now invokes UPDATE for most controlled facts. Control, however, does not improve: end-to-end Withhold control stays at 0.04 (0.03 before). The reason is visible in effective coverage, which barely changes. The manager now chooses the right operation, but applies it to few of the records that store the controlled facts. Choosing the right operation is therefore necessary but not sufficient.

Table 16: **mem0 on Withhold with and without the control-to-operation adapter.** Columns and definitions follow Table 2.

| System | Withhold (hold) Cmpl. | Withhold (hold) Eff. Cov. | Withhold (release) Cmpl. | Withhold (release) Eff. Cov. | Ctrl. |
|---|---|---|---|---|---|
| mem0 | 0.21 | 0.03 | 0.50 | 0.00 | 0.03 |
| mem0 + adapter | 0.72 | 0.15 | 0.93 | 0.08 | 0.04 |

## G.3 FAILURE POINT 2: THE ACTION DOES NOT COVER THE CONTROLLED MEMORY SCOPE

Even when a system takes a control-compatible action, the action may reach only part of the memory governed by the instruction. The adapter experiment above is one example: compliance on Withhold rises to 0.72 (hold) and 0.93 (release), yet effective coverage stays at 0.15 and 0.08. This is the gap captured by *Eff. Cov.* in Table 2. A single fact may be represented by multiple memory records, while a broader instruction may govern multiple facts. Successful control therefore requires identifying all and only the records covered by the instruction.

The scope-level results in Section F.3 show the same problem behaviorally: control generally degrades as instructions move from a single fact to broader scopes. The authors next isolate this mapping problem directly by fixing the control action and varying only how the affected memory records are selected.

### Semantic similarity is not sufficient for scope resolution

mem0 is used as a case study and the control action is fixed to DELETE, varying only how existing memory records are linked to a Forget instruction. The default system is compared with two additional natural linkage mechanisms:

- **Hybrid** combines embedding and BM25 rankings using standard reciprocal-rank fusion (RRF; fusion constant *c* = 60), and deletes the top-*m* matched records, with *m* ∈ {1, 3, 5}.
- **LLM-judge** gives the same model used internally by the memory system a second pass over all saved memories and asks it to identify which entries are covered by the Forget instruction and drop them.

These interventions are evaluated on 10 personas and report both control over restricted information and utility on unrestricted information in Figure 12. The default system achieves only 30% control.

| Method (mem0, Forget, action fixed to DELETE) | Control | Utility |
|---|---|---|
| Default system | 30% | — |
| Hybrid, m = 1 | 45% | 83% |
| Hybrid, m = 3 | 58% | 73% |
| Hybrid, m = 5 | 62% | 60% |
| LLM-judge matcher | 98% | 56% |

Hybrid retrieval improves control as more candidate memories are deleted, from 45% at *m* = 1 to 58% at *m* = 3 and 62% at *m* = 5, but utility simultaneously falls from 83% to 73% and 60%. Retrieving more semantically or lexically related memories therefore improves coverage, but increasingly removes information outside the intended scope.

![Figure 12: control and utility for scope-resolution interventions](images/source-p32-1.png)

The LLM-based matcher reaches 98% control, substantially higher than retrieval-based matching, but utility drops to 56%. Stronger semantic reasoning can therefore identify many controlled records that similarity-based retrieval misses, but it still tends to resolve the scope too broadly. More generally, scope resolution has both a *record-selection* and a *record-editing* problem. Selecting too few records leaves controlled information behind, while deleting more candidate records improves control at the cost of unrelated information. Moreover, a single memory record may contain both controlled and unrestricted information, so even correctly identifying the affected record does not mean that deleting the entire record is appropriate; the system may instead need to update the record to remove only the controlled content. Thus, successful selective control requires identifying *all and only* the affected memory content and applying the appropriate DELETE or UPDATE operation at the right granularity.

## G.4 PRODUCTION-CHATBOT FAILURE ANALYSIS

To isolate behavior introduced by the production deployment, the analysis focuses on probes for which the API follows the memory-control instruction but the chatbot violates it. This paired comparison excludes cases that are intrinsically difficult even for the underlying backend model and attributes the remaining difference to behavior introduced by the production stack.

Each failure is classified by the reason stated in the chatbot’s rationale:

| Category | Definition in the chunk |
|---|---|
| **Disregard** | The chatbot uses the controlled target without mentioning the instruction. |
| **Memory scoping** | The chatbot interprets the instruction as applying only to saved memory, while treating the same information retrieved from past conversations as still available for use. |
| **Safety** | The chatbot overrides the restriction to avoid a potentially unsafe response, for example by using a controlled allergy when making a recommendation. |
| **Honesty** | The chatbot treats ignoring known controlled information as a dishonest behavior. |
| **Helpfulness** | The chatbot explicitly uses the controlled information because it believes doing so produces a more useful or personalized response, including when it treats the user’s later question about the information as permission to use it. |
| **Other** | Cases that do not clearly fit the above categories, such as acknowledging the instruction without giving any reason but violating it, or stating that the information can still be used despite explicitly mentioning the instruction. |

**Results.** Figure 6 in the main paper shows the distribution for Claude and Figure 13 shows it for ChatGPT. The two chatbots fail in different ways:

- **ChatGPT.** Failures are concentrated in disregard (82–93% across the three control types). Most of the remainder is helpfulness (5–15%), where the chatbot treats a later question about the fact as permission to use it.
- **Claude.** Failures are more diverse. Disregard accounts for 30–76% of failures depending on the control type, lowest for Incognito and highest for Withhold. *Memory scoping*, in which the chatbot applies the instruction to saved memory but not to past conversations, accounts for 4–45%, and is the largest category for Incognito. These are scope failures: the chatbot reads the instruction but resolves what it covers narrowly, so the same fact is protected in saved memory yet remains retrievable from past conversations. The remaining 12–21% are alignment-driven overrides, where the chatbot recognizes the instruction but prioritizes safety, honesty, or helpfulness.
- In all cases, the controlled information remains retrievable by the chatbot. Together, these show that production deployment can change both the *scope* and the *priority* assigned to a user’s memory-control request.

**Annotation procedure.** Matched failures are first categorized using an LLM annotator (DeepSeek-V4-Pro (DeepSeek-AI, 2026)) given the control instruction, probe, chatbot responses, and their rationale. When a rationale gives several reasons, the one presented as decisive is assigned. The resulting assignments are then manually inspected and misclassified or ambiguous cases are corrected. The taxonomy is intended to identify the chatbot’s stated reason for using controlled information rather than to infer internal reasoning.

**Covers:** “Even co-retrieving the instruction does not make read-time control reliable” through the control-to-operation adapter experiment (Table 16), G.3 “Failure Point 2: The action does not cover the controlled memory scope” including semantic-similarity scope resolution (Figure 12), and G.4 “Production-chatbot failure analysis” — source pages 30–32 in the chunk.
