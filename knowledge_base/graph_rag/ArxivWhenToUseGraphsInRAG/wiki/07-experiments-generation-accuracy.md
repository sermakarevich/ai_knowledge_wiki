> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experiments — Generation Accuracy (Section 4 / 4.1)
**In one sentence:** Despite its "4 Experiment / 4.1 Generation Accuracy" label, this chunk contains no generation-accuracy measurements and instead contains the paper's table of contents (pp. 15–16) plus Appendix FAQs A.1–A.7 and the Table 8 complexity statistics.
## Key points
- The chunk provides zero generation-accuracy claims: no accuracy scores, model comparisons, or Q1 results appear anywhere in its 169 lines.
- The opening lines list only section titles and page numbers: Section 4 Experiment with 4.1 Generation Accuracy (p. 7), 4.2 Retrieval Performance (p. 8), 4.3 Graph Complexity (p. 8), 4.4 Efficiency (p. 9), and Section 5 Conclusion (p. 9).
- The appendix table of contents enumerates A Frequently Asked Questions (p. 17) with A.1–A.7, B Takeaway Findings (p. 19), C Benchmark Construction (pp. 20–23), D through L, and H Implementation Details (pp. 28–29).
- Table 8 reports Problem Complexity Statistics by Knowledge Breadth and Reasoning Depth: e.g., Novel Creative Generation 7.11 breadth / 7.81 depth and Medical Creative Generation 10.14 breadth / 8.27 depth, versus Novel Fact Retrieval 1.40 / 1.69.
- The code-and-leaderboard FAQ gives the reproduction repository as `https://github.com/GraphRAG-Bench/GraphRAG-Benchmark` and states Figure 6 ranks the leaderboard by average generation performance (ACC).
- Complexity control is defined mechanistically as Knowledge Breadth (count of triples required) and Reasoning Depth (number of inference hops between triples), built from logic chains over a corpus-derived knowledge graph.
- Stage-specific evaluation is justified as diagnosing whether failures stem from graph construction, retrieval, or reasoning, rather than treating the pipeline as a "black box" judged only by answer accuracy.
---
## Chunk label vs. actual body
**Covers:** Chunk header "4 Experiment 7 4.1 Generation Accuracy" through p. 16 venue/pagination boilerplate; no Section 4.1 body text is present.

- Header lines 1–7 read `4 Experiment 7`, `4.1 Generation Accuracy (Q1) . . . p. 7`, `4.2 Retrieval Performance (Q2) . . . p. 8`, `4.3 Graph Complexity (Q3) . . . p. 8`, `4.4 Efficiency (Q4) . . . p. 9`.
- Verbatim: `"Published as a conference paper at ICLR 2026"` appears on pp. 15–16 boilerplate lines.
- No experimental setup, dataset split, metric definition, or accuracy table for Q1 appears in this chunk.

## Table-of-contents fragment (pp. 15–16)
**Covers:** TOC entries for Sections 4–5 and Appendices A–L.

- Section 5 Conclusion, p. 9; Appendix A FAQs p. 17 with A.1 Code and Leaderboard p. 17 through A.7 Comparison with existing benchmarks p. 19; Appendix B Takeaway Findings p. 19; Appendix C Benchmark Construction pp. 20–23 with C.1–C.6; D Extending GraphRAG-Bench to New Domains p. 23; E Dataset Statistics p. 24; F Evaluation Metrics p. 25; G Additional Experiments p. 26 with G.1–G.5; H Implementation Details p. 28; I Related Work p. 31 with I.1–I.3; J Limitation p. 33; K Broader Impact p. 34; L The Use of Large Language Models p. 34.

## A.1 Code and Leaderboard
**Covers:** Appendix A.1, p. 17.

- Verbatim claim: `"To promote transparency and reproducibility, we have uploaded our code to GitHub at https://github.com/GraphRAG-Bench/GraphRAG-Benchmark."`
- Verbatim: `"Figure 6: Overview of the leaderboard, ranked by average generation performance (ACC)."`
- States the repository includes source code and scripts for evaluation and will be maintained/updated, with related resources linked to the leaderboard.

## A.2 Why include tasks with varying complexity?
**Covers:** Appendix A.2, pp. 17–18.

- Verbatim rationale: tasks range `"from factual retrieval to creative generation"` to expose `"whether they truly leverage graph structures to reason like humans: inferring causality, resolving conflicting contexts, and extrapolating insights beyond explicit data."`
- Claims real-world challenges require `"integrating hierarchical domain expertise with ambiguous, context-dependent narratives"` and that without complexity-aware assessment, evaluations risk overestimating utility.

## A.3 How to control the complexity of each task?
**Covers:** Appendix A.3, p. 18, including Table 8.

- Mechanism: build ontologies/knowledge graphs from corpora, form logic chains from relevant triples, then adjust number of triples and information span; complexity = Knowledge Breadth (count of triples) + Reasoning Depth (inference hops between triples).
- Table 8 Problem Complexity Statistics of GraphRAG-Bench (exact numbers):

| Problem Complexity | Fact Retrieval | Complex Reasoning | Contextual Summarize | Creative Generation |
|---|---|---|---|---|
| **Novel Dataset** | | | | |
| Knowledge Breadth | 1.40 | 2.60 | 3.51 | 7.11 |
| Reasoning Depth | 1.69 | 6.25 | 4.64 | 7.81 |
| **Medical Dataset** | | | | |
| Knowledge Breadth | 1.25 | 3.45 | 5.1 | 10.14 |
| Reasoning Depth | 1.82 | 5.23 | 4.27 | 8.27 |

## A.4 Why two datasets: novels and medical corpus?
**Covers:** Appendix A.4, p. 18.

- Medical corpora provide `"explicit, hierarchical relationships"` testing navigation of rigid domain logic and standardized protocols; novel corpora introduce `"implicit, context-dependent dependencies, like socio-historical factors shaping character decisions"` requiring inference of latent connections without predefined rules.
- Claims the pairing assesses both precision on formal hierarchies and adaptability on ambiguous, open-ended contexts.

## A.5 Why not use other formats for question construction?
**Covers:** Appendix A.5, p. 18.

- Verbatim thesis: `"we care more about the retrieval and reasoning complexity of task, instead of the task type or question format."`
- Example given: `"What famous universities are in San Diego?"` posed as open QA vs. multiple-choice (`"Is UCSD in San Diego? A) Yes B) No"`) vs. fact-checking (`"Check this: UCSD has a campus in San Diego"`) does not change the core need to find San Diego information and reason; format does not change (1) reasoning difficulty / reasoning steps or (2) retrieval difficulty / locating scattered information.

## A.6 Advantage of stage-specific evaluation metrics
**Covers:** Appendix A.6, pp. 18–19, including Figure 7.

- Verbatim: traditional benchmarks treat the process as a `"black box"`, obscuring whether failures stem from flawed graph construction, suboptimal retrieval, or weak reasoning.
- Stage-specific metrics isolate component weaknesses, e.g., graph completeness during logic mining, retrieval relevance in evidence collection, contextual coherence in question generation.
- Figure 7 caption (verbatim): `"An overview of building an effective GraphRAG system. It consists of two key parts: (i) the crucial principles for system design (left), and (ii) the most suitable application scenarios (right)."`

## A.7 Comparison with existing benchmarks + B header
**Covers:** Appendix A.7, p. 19, through Appendix B Takeaway Findings header (truncated).

- Verbatim: `"Existing studies (Han et al., 2025; Zhou et al., 2025) focus on architectural comparisons using homogeneous datasets, missing how models synthesize hierarchical expertise and unstructured narratives."`
- Claims GraphRAG-Bench features hybrid corpora (medical guidelines + novels) with increasing-complexity tasks and stage-specific metrics to expose whether failures occur in graph construction, knowledge retrieval, or contextual synthesis, and to investigate when GraphRAG surpasses traditional RAG.
- Chunk ends at header `B TAKEAWAY FINDINGS` with no findings body present.
