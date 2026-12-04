> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Runtime validation checks whether to accept
**In one sentence:** In SOMEM the LLM decides semantic organization as Writer/Reader while the runtime validates each proposed edit and only then installs it as persistent memory, rebuilding the access views from accepted content.
## Key points
- Role split: "LLM decides (Writer, Reader)" while "runtime enforces invariants" leading to "accepted persistent memory" from "immutable evidence" plus "rebuilt access views".
- Memory tools are bounded and in-context: the chunk names the tool set as "ℱ = {memory_search, bash}" used "within visibility and budget" to "search content · read files · inspect Source".
- Every revision goes through the same gate: "propose → validate → install path", where "accept → atomic install, re-link, rebuild views", and "Periodic and final reorganization reuse the same propose → validate → install path".
- The visible validation checklist is: "Source unchanged", "Topic paragraph contract", "source refs resolve", "valid time values", "links hit block IDs", "paths stay in workspace", "Core refs + capacity".
- Contributions claimed: formulate self-organized memory as editable semantic content with links to supporting evidence; develop a reorganization procedure that validates edits and reconstructs access views; demonstrate effectiveness on LoCoMo, BEAM-100K, and LongMemEval-S with a shared GPT-6 Luna Reader, across multiple backbones, with memory reusable across models.
- Memory formalism started in chunk: "St = Append(St−1, xt), (1)" and "(Tt, Ct) = Organize(St, Tt−1, Ct−1)", where new interaction records are archived as Source and the agent revises Topic documents from which a small Core is promoted.
- Access views are deterministic derivatives: "Deterministic code derives Graph, Timeline, and Recent views from Topic", listed as "Timeline ℒt", "Recent ℛt", "Graph 𝒢t".
---
## Figure 1: overview and accept gate
Figure 1 is captioned: "Overview of S O M EM, illustrated with a meeting-venue update. The agent revises Topic documents from Source records, and the runtime derives access views from the revised documents. At query time, the agent searches and reads the organized memory and its Source evidence to answer the question."

The figure shows:
- "Core 𝒞t ... bounded, always in context"
- "Memory tools ℱ within visibility and budget"
- "User organizes a community reading group. [ρ0]"
- "Derived views rebuilt from Topic after each install"
- Example answer: "Answer Mar 18 · Community Center moved because the library is under repair found via Topic ^m1, confirmed in Source [ρ2]"
- "Timeline ℒt Mar 18 → ^m1", "Recent ℛt by creation order", "Graph 𝒢t links, backlinks"
- Note: "The tools shown are the combined search and read-only shell interface; the main experiments use the equivalent split interface (Appendix A)."

Verbatim role line from the figure: "LLM decides (Writer, Reader) runtime enforces invariants accepted persistent memory immutable evidence rebuilt access views".

## Contributions as stated
> "Our contributions are as follows:"

- "We formulate self-organized memory as editable semantic content that retains links to its supporting evidence. Let the model decide how that content is grouped, while the runtime maintains the access structures that serve retrieval."
- "We develop a reorganization procedure that validates edits and reconstructs access views, coupled with sequential inspection of the evidence needed to answer a question."
- "We demonstrate the effectiveness of S O M EM through comparisons with baselines on LoCoMo, BEAM-100K, and LongMemEval-S, using a shared GPT-6 Luna Reader. We also show that S O M EM works across multiple backbones and that the constructed memory can be reused across models."

Central question as stated: "The central question is therefore how an agent can revise its memory organization while preserving evidence and consistent access."

Design summary as stated: "the agent revises the semantic content, while the runtime validates evidence references and reconstructs the access views from accepted edits" and "the runtime applies the same validation checks to every revision. Once a revision is accepted, it rebuilds the access views from the updated content and metadata."

## Method start and Topic/Source example
Method framing: "S O M EM lets an agent organize persistent memory through editable Markdown documents (Figure 1). The agent uses Source records to construct and revise Topic documents, from which a small Core is promoted for persistent context."

> "At update t, the system archives new interaction records xt as Source records, preserving their original content for later reference."

Equations visible in chunk:

| Symbol | Meaning in chunk |
|---|---|
| St = Append(St−1, xt), (1) | Archived Source state after appending new interaction records |
| (Tt, Ct) = Organize(St, Tt−1, Ct−1) | Revised Topic documents and promoted Core from Source plus prior memory |

Figure 2 example (verbatim fragments):
- "(a) Editable Topic document topics/work.md # Work history ## Employment Joined A in May.[^e1] Moved to B in August to work on [Orion](project.md#^7c91e2ab).[^e2] ^4a8b10cd paragraph identifier"
- "[^e1]: Time: 2026-05; Sources: D1:1" and "[^e2]: Time: 2026-08; Sources: D2:1"
- "(b) Source evidence D1:1 | observed 2026-05-20 'I joined A in May.' D2:1 | observed 2026-08-12 'I moved from A to B in August to work on Orion.'"
- "(c) Related Topic topics/project.md # Orion A project at B.[^e3] ^7c91e2ab [^e3]: Time: 2026-08; Sources: D2:1"
- Caption: "Each statement is annotated with its event time and supporting Source records, and paragraph references link related Topic documents across the workspace."

**Covers:** Covers runtime validation gate deciding whether to accept memory updates
