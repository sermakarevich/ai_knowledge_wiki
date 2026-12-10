[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Applications: Where RAG Is Widely Used
**In one sentence:** RAG is applied across general and domain-specific QA, summarization and synthesis, creation and ideation, fact verification and revision, and repository-level code completion, with retrieval supplying evidence, context, or a starting point matched to each task.
## Key points
- In general QA, retrieval supplies evidence for the answer, e.g. ChatQA [170] pairs a conversational dense retriever with an instruction-tuned generator.
- In personalized assistance, user-specific context interprets the request or justifies the response: LaMP-QA [171] baselines use past questions and descriptions to infer preferences for long-form answers, and G-Refer [172] draws on paths and textual attributes in a user–item graph to explain recommendations.
- Domain QA fails when relevant knowledge is missing from the generator's training, so MedRAG [173] compares corpus, retriever, and generator choices in medical QA while FinGEAR [174] uses financial terminology and filing hierarchies to locate passages.
- Once passages are in context, the problem shifts to evidence use: the JustifIT-QA [175] pipeline uses judge feedback plus the same retrieved provisions to revise a legal answer, and RAFT [176] trains the generator to identify supporting passages among distractors.
- Long-form synthesis needs evidence for several parts of the output, organized two ways: GoR [177] links document chunks to earlier model responses in a graph, while STORM [178] collects sources from several perspectives before outlining.
- Retrieval during writing targets specific gaps: OpenScholar [179] uses feedback on a cited draft to decide whether to revise or seek more evidence, and WebThinker [180] interleaves web search with drafting.
- Verification and revision both retrieve evidence for claims in existing text: FIRE [183] checks whether evidence is sufficient for a verdict and searches again if needed, while RARR [184] turns a passage into search questions and edits unsupported claims — evidence gives verification a stopping rule and helps revision preserve supported text.
- Repository-level code completion must find files a short prefix does not name: RepoCoder [185] uses an initial completion to expand the query for the next retrieval pass, and AIRCoder [186] preserves code structure during chunking with a retriever weighting textual, dependency, and structural signals per query.
---
## General question answering and personalized assistance
**Covers:** Section 10, general QA and personalized assistance

| System | What retrieval supplies | Mechanism |
|--------|-------------------------|-----------|
| ChatQA [170] | Evidence for the answer | Conversational dense retriever + instruction-tuned generator |
| LaMP-QA baselines [171] | User preference signal | Past questions and their descriptions to infer preferences for long-form answers |
| G-Refer [172] | Recommendation explanation | Paths and textual attributes in a user–item graph |

## Domain-specific question answering
**Covers:** Section 10, domain-specific QA

| System | Domain problem | Mechanism |
|--------|----------------|-----------|
| MedRAG toolkit [173] | Relevant knowledge missing from LM training (medical) | Compares choices of corpus, retriever, and generator |
| FinGEAR [174] | Locating financial passages | Uses financial terminology and filing hierarchies |
| JustifIT-QA pipeline [175] | Evidence use after retrieval (legal) | Judge feedback + same retrieved provisions to revise the legal answer |
| RAFT [176] | Evidence use at training time | Teaches the generator to identify supporting passages among distractors |

> "Domain QA can fail when the relevant knowledge is missing in the generator LM's training." — on why domain QA needs retrieval, and "Once passages are in context, the problem shifts to evidence use."

## Summarization and research synthesis
**Covers:** Section 10, summarization and synthesis

| System | Design choice | Mechanism |
|--------|---------------|-----------|
| GoR [177] | How to organize evidence | Links document chunks to earlier model responses in a graph for summarization |
| STORM [178] | When to collect evidence | Collects sources from several perspectives before outlining to cover the topic broadly |
| OpenScholar [179] | Retrieval during writing | Uses feedback on a cited draft to decide whether to revise it or seek more evidence |
| WebThinker [180] | Retrieval during writing | Interleaves web search with drafting |

## Content creation and scientific ideation
**Covers:** Section 10, creation and ideation

- RACo [181] "uses commonsense text to connect a given set of concepts in a plausible sentence" — retrieval gives open-ended generation a starting point.
- SciMON [182] draws on the literature to propose ideas and "revises proposals that resemble earlier work too closely" — prior work screens the output.

## Fact verification and text revision
**Covers:** Section 10, verification and revision

| System | Mechanism |
|--------|-----------|
| FIRE [183] | Checks whether the evidence is sufficient for a verdict and searches again if needed |
| RARR [184] | Turns a passage into search questions and uses the results to edit unsupported claims |

> "Evidence thus gives verification a stopping rule and helps revision preserve supported text."

## Repository-level code completion
**Covers:** Section 10, repository-level code completion

- Problem: "A code prefix may omit identifiers that point to relevant files elsewhere in the repository."
- RepoCoder [185]: "uses an initial completion to expand the query for the next retrieval pass."
- AIRCoder [186]: "preserves code structure during chunking" and "weights textual, dependency, and structural signals for each query" — structure helps "when token overlap is weak."
**Covers:** Section 10 (Applications) — general QA through repository-level code completion; excludes Sections 11–12 material present in the chunk file
