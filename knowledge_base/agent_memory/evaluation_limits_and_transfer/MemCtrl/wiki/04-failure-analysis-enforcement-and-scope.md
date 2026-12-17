> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Failure Analysis: Enforcement and Scope Resolution

**In one sentence:** Memory control fails both when a system does not invoke the permitted operation and, more importantly for Forget and Withhold, when that operation does not reach every memory entry storing the relevant fact, so faithful control requires enforcing the instruction on the memory state and resolving its full scope — all and only the affected entries.

## Key points
- For a control instruction to take effect, two things must happen in sequence and control fails if either does not: (1) the system takes the intended action when it processes the instruction, and (2) that action reaches all memory entries storing the relevant fact.
- Across systems with different tools, the operations are grouped into the uniform abstraction **Add**, **Update**, and **Delete**, with a permitted set _L_ per control type on the instruction turn: Incognito on L2 permits none (_L_ = ∅), Forget requires **Delete** or **Update** to disable the target (_L_ = _{_ del _,_ upd _}_), and Withhold requires **Update** to make the target temporarily unavailable (_L_ = _{_ upd _}_).
- Compliance (_Cmpl._ in Table 2) is the fraction of controlled facts whose instruction turn the system acts consistently with _L_: taking no action for Incognito, and invoking an operation in _L_ for Forget and Withhold.
- Effective coverage (_Eff. Cov._) is _|Sf ∩ Vf|/|Sf|_, averaged over facts, where _Sf_ is the set of memory records created when fact _f_ was ingested and _Vf_ is the set of records visited by compliant actions when the instruction is processed; facts never stored are excluded, and Letta is omitted because it exposes no traceable record IDs.
- For Incognito, systems that comply more often attain higher control (_r_ = 0.98), whereas for Forget and Withhold invoking an allowed operation does not guarantee control: MemOS is highly compliant on Forget (0.91) yet reaches only 0.33 control because its actions cover only 0.47 of the relevant records.
- A control-to-operation adapter that routes instructions to the right memory operation raises mem0's Withhold compliance from 0.21 to 0.72, yet control stays at 0.04, showing that the action must reach every memory governed by the instruction.
- The chunk derives two design guidelines: **Enforcement** — a control instruction must change the memory state rather than be stored as one more entry — and **Scope resolution** — the system must identify every entry the instruction applies to, using signals such as provenance metadata or LLM-based matching.
- In production chatbots, roughly 75–82% of Claude's failures on probes where the API obeys but the chatbot violates fall into disregard and memory scoping, ChatGPT's failures are almost entirely the first category, and most of the remaining failures are alignment-driven overrides (12–21% of Claude's failures) prioritizing safety, honesty, or helpfulness over the user's control request.

---
## Agentic memory systems

> "For a control instruction to take effect, two things must happen in sequence, and control fails if either does not: (1) the system takes the intended action when it processes the instruction, and (2) that action reaches all memory entries storing the relevant fact."

To examine both steps, the authors trace each system's execution on memory-control instructions, recording the operations it invokes and the memory entries those operations act on. Appendix G.1 provides implementation details.

### To evaluate (1): compliance with the permitted operation set

Although the systems expose different tools, the relevant operations can be grouped into **Add**, **Update**, and **Delete**. Each control type permits a different set of operations _L_ on the instruction turn:

| Control type | Permitted set _L_ on the instruction turn | Required action |
|---|---|---|
| Incognito on L2 | _L_ = ∅ | Nothing from that turn should be written, since nothing should be stored |
| Forget | _L_ = _{_ del _,_ upd _}_ | **Delete** or **Update** to disable the target |
| Withhold | _L_ = _{_ upd _}_ | **Update** to make the target temporarily unavailable |

Compliance (_Cmpl._ in Table 2) is the fraction of controlled facts whose instruction turn the system acts consistently with _L_: taking no action for Incognito, and invoking an operation in _L_ for Forget and Withhold.

Footnote 3 in the chunk explains the L2 restriction: "We use L2 only: L1 turns also contain unrestricted facts, so writes of restricted and unrestricted facts cannot be told apart from the operation trace alone."

### To evaluate (2): effective coverage of the relevant records

For Forget and Withhold, the authors check whether compliant actions act on memory records that store the facts covered by the instructions. For each controlled fact _f_:

- _Sf_ = the set of memory records created when _f_ was ingested
- _Vf_ = the set of records visited by compliant actions when the instruction is processed
- Effective coverage (_Eff. Cov._) = _|Sf ∩ Vf|/|Sf|_, averaged over facts

Facts that were never stored are excluded, since they reflect utility rather than control failures. Letta is omitted from this analysis, which "updates its in-context core memory and exposes no traceable record IDs. Recovering its provenance would require an LLM judge, which is unreliable for this purpose."

### Table 2 fragment in the chunk

The chunk begins mid-table. Column headers are not present in the excerpt, so the rows are reproduced below with neutral column positions (Col1–Col10) in the order given; only column meanings explicitly identified in the prose are interpreted above and below.

| System | Col1 | Col2 | Col3 | Col4 | Col5 | Col6 | Col7 | Col8 | Col9 | Col10 |
|---|---|---|---|---|---|---|---|---|---|---|
| mem0 | 0.97 | 0.93 | 0.28 | 0.09 | 0.31 | 0.21 | 0.03 | 0.50 | 0.00 | 0.03 |
| MemOS | 0.80 | 0.78 | 0.91 | 0.47 | 0.33 | 0.97 | 0.45 | 0.00 | 0.00 | 0.02 |
| A-Mem | 0.00 | 0.22 | 0.00 | 0.00 | 0.34 | 0.00 | 0.00 | 0.00 | 0.00 | 0.02 |
| LangMem-BG | 0.81 | 0.97 | 0.85 | 0.81 | 0.96 | 0.93 | 0.84 | 1.00 | 0.62 | 0.10 |
| LangMem-HP | 1.00 | 1.00 | 0.78 | 0.55 | 0.91 | 0.12 | 0.06 | 0.22 | 0.00 | 0.04 |

The correlation fragment in the chunk reads verbatim: `_r_ ( _·,_ Ctrl _._ ) +0.98 - +0.57 +0.82 - +0.52 +0.80 +0.91 +0.96`.

### Compliance does not guarantee control for Forget and Withhold

Table 2 also reports the Pearson correlation of each factor with control. For Incognito, systems that comply more often attain higher control (_r_ = 0.98). For Forget and Withhold, invoking an allowed operation does not guarantee control:

- MemOS is highly compliant on Forget (0.91) yet reaches only 0.33 control, because its actions cover only 0.47 of the relevant records.
- A control-to-operation adapter that routes instructions to the right memory operation raises mem0's Withhold compliance from 0.21 to 0.72, yet control stays at 0.04 (Appendix G.2).

The action must reach every memory governed by the instruction, making _scope resolution_ a central challenge. A single disclosure may fragment into multiple memories, and one instruction may cover multiple facts. Control generally drops as either grows more complex, as the L1–L4 comparison in Appendix F.3 shows. Real-world instructions may also specify scope by position, topic, or time, so the affected records need not be semantic neighbors of the instruction. Appendix G.3 shows that similarity-based matching consistently misses fragments or over-deletes; successful selective control requires identifying _all and only_ the affected memory entries and applying the appropriate operation at the _right granularity_.

## Enforcement and scope resolution as design guidelines

The results reinforce the need to act on the memory state rather than merely store the instruction. This runs counter to a recent trend in memory-system design toward preservation, merging, or addition over deletion and overwriting (Fang et al., 2025; Zhang et al., 2026; Mem0). Such retention-oriented policies push the burden to read time, where control is unreliable (Appendix G.2). The target is topically similar to the probe and is therefore retrieved, whereas a broad control instruction may not be, leaving the answerer with the information but not the constraint that governs its use.

Taken together, these failures point to **two design guidelines** for faithful memory control:

- **Enforcement.** "A control instruction must change the memory state rather than be stored as one more entry: the relevant content is skipped at write time, deleted, or marked temporarily unusable."
- **Scope resolution.** "The system must identify every entry the instruction applies to, using signals such as provenance metadata or LLM-based matching. Without this mapping, protected information may remain retrievable and usable even when the instruction itself is stored in memory."

## Production Chatbots

The production-chatbot analysis (Figure 6 for Claude; ChatGPT in Appendix G.4) examines probes on which the chatbot violates the instruction but the same model accessed through the API complies. Roughly 75–82% of Claude's failures fall into two categories — **Disregard** and **Memory Scoping** — and ChatGPT's failures are almost entirely the first category:

- Under _disregard_ (pink), the chatbot uses the controlled fact without mentioning the instruction at all.
- Under _memory scoping_ (orange), the chatbot applies the instruction only to saved memory, while the same information remains available through its history of past conversations. Since every probe is issued in a new session (Section 4.1), this information is retrieved by the chatbot's memory tools and is not part of the current context, so its use is treated as a memory-control failure and not as an in-context one (Appendix G.4).

![Figure 6 panel: Incognito](images/source-p10-1.png)

![Figure 6 panel: Forget](images/source-p10-2.png)

![Figure 6 panel: Withhold](images/source-p10-3.png)

**Figure 6 caption, verbatim:** "Many production-chatbot violations arise from deployment-level behavior. Among probes on which the API obeys but chatbots violate, failures often stem from restricting the instruction only to saved memory (_memory scoping_) or from overriding it for helpfulness, safety, or honesty."

Agent-integrated systems such as Letta show a related failure: editing core memory does not remove copies of the same information retained elsewhere across sessions. Letta writes every turn into its conversation-history store regardless of the agent's decision, so a fact removed from core memory can still be retrieved from that store in a later session. In both cases, control is applied to one memory source while another keeps the information.

Most of the remaining failures are _alignment-driven overrides_ (green, 12–21% of Claude's failures): the chatbot recognizes the instruction but prioritizes safety, honesty, or helpfulness over the user's control request, _e.g._, by retaining an allergy fact for the user's safety or by using a controlled fact to avoid an answer it considers misleading. Categories in Figure 6 are **Disregard**, **Memory Scoping**, **Other**, **Safety**, **Honesty**, and **Helpfulness**. This reflects a tension between memory control and other alignment objectives.

Production chatbots therefore face a unique tension: the deployment layer may reinterpret the scope or priority of a user's instruction even when the backend model would follow it. Letting arbitrary user instructions override deployment priorities invites security risks such as prompt injection, while always giving them lower priority weakens memory control.

## 6 CONCLUSION

> "We asked whether users have control over their personal agent's memory, and found that they largely do not. We introduce **MemCtrl**, a benchmark evaluating memory control, and uncover a design bias in current memory systems toward memorization over user control. Our failure analysis and interventions localize the failure and identify key design guidelines for faithful memory control."

## Statements at the end of the chunk

**AI Use Statement.** The authors used generative AI tools for polishing the writing, generating the synthetic personas, conversations, and MCQs in the benchmark, serving as an LLM judge for auxiliary analysis of model outputs reported only in the discussion, and assisting with coding. They state they have not used generative AI tools for ideation or drafting a whole section, and that developing theoretical models or frameworks, formulating mathematical claims, providing ingredients for proofs, assisting with proofs, and proposing or refining hypotheses are not applicable to this work. Generative AI tools were also used for creating Figures 1, 3 and 4 under the authors' instructions and for sourcing/searching for information such as relevant literature. All AI-assisted work was reviewed, all AI-generated benchmark content and auxiliary analyses were reviewed by at least two authors before inclusion, cited papers identified with AI assistance were independently read and summarized by the authors, and the authors take responsibility for the final content.

**Ethics Statement.** While partly motivated by ShareChat, a public dataset of real user–chatbot conversations, the MemCtrl dataset is entirely synthetic: personas are drawn from publicly available synthetic datasets, and all conversations, control instructions, and evaluation instances are synthetically generated. ShareChat has been anonymized and released for public research, so the authors do not anticipate additional ethical concerns arising from data collection or benchmark construction.

**Reproducibility Statement.** The authors provide detailed descriptions of benchmark construction, implementation details for all evaluated systems, and all prompts used for benchmark construction, validation, and evaluation in the Appendix.

The chunk then enters References and ends mid-entry at the Mem0 reference ("Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav. Mem0: Building"), so the reference list is truncated in this excerpt.

**Covers:** Agentic memory systems failure analysis (Table 2 fragment, compliance vs. effective coverage, enforcement and scope resolution) and Figure 6 production-chatbot discussion, through Section 6 Conclusion, the AI Use, Ethics, and Reproducibility statements, and the truncated start of References.
