[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation Framework for RAG (Sec 9.1–9.3)
**In one sentence:** RAG evaluation is shaped by four choices — question/evidence sources, annotations, procedure, and metrics — where widely used short-answer Wikipedia QA with final-answer scoring is easy to compare but conflates retrieval and generation errors, so the paper surveys long-document, controlled, calibration/diagnostic, and toolkit resources plus new agentic-evaluation designs and a causal-attribution discussion.
## Key points
- Four evaluation choices shape what can be established: sources of questions/evidence, annotations/reference materials, procedure (separate vs end-to-end scoring), and metrics.
- Answer-only labels support correctness judgments, while evidence/claim annotations (e.g., supporting facts in HotpotQA [140], citations in ALCE [144]) enable checks of whether answers are supported.
- Common metrics in the chunk: EM and F1 for short answers [138], ROUGE for long answers [142], nDCG for retrieval [145]; faithfulness and citation quality call for model judgments or human verification [144, 146].
- The most widely used settings are short-answer open-domain and multi-hop QA with Wikipedia as retrieval corpus [138–141, 147], aided by string matching, fixed corpora, and public baselines.
- Final-answer-correctness-only evaluation conflates evidence retrieved-but-ignored with evidence never retrieved [136], and standard setups leave context length, domain, and freshness variation outside test conditions [143, 148, 149].
- Less-used gap-fillers: long-document/domain benchmarks varying evidence distribution [142, 143, 150, 151]; controlled resources varying supplied evidence to expose noise sensitivity, abstention, cross-document reasoning [149, 152]; calibration/diagnostic frameworks changing assessment granularity [136, 153]; toolkits standardizing reproducibility [154, 155].
- Attributing a correctness gain to retrieval requires showing the model could not answer correctly without the evidence and that supplied evidence changed its answer; citation accuracy alone cannot establish causation [144, 169], tested directly by CounterMem [169] via removing or contradicting evidence.
---
## 9.1 A framework for evaluation
**Covers:** Sec 9.1, Table 2 (pp. 16–17)

Four choices distinguished in the chunk:

1. Sources of questions and evidence: open-domain QA [138, 139], multi-hop QA [140, 141], long-document QA [142, 143].
2. Annotations and reference materials: answer-only labels support correctness judgments; evidence/claim annotations enable support checks, "as illustrated by the supporting facts in HotpotQA [140] and the citations in ALCE [144]."
3. Evaluation procedure: "may measure retrieval and generation separately [145] or score the system end to end [140]."
4. Metrics: "exact match (EM) and F1 for short answers [138], ROUGE for long answers [142], and nDCG for retrieval [145]. Faithfulness and citation quality call for model judgments or human verification [144, 146]."

Widely used practice vs limits:

- "In practice, the most widely used settings are short-answer open-domain and multi-hop QA with Wikipedia as a retrieval corpus [138–141, 147]. String matching, fixed corpora within a shared experimental setting, and public baselines make results easy to compare."
- "When evaluation uses final-answer correctness alone, it conflates evidence that was retrieved but ignored with evidence that was never retrieved [136]."
- "Standard setups of this kind also leave variation in context length, domain, and information freshness outside the test conditions [143, 148, 149]."

Other resources (per chunk):

- "Long-document and domain benchmarks vary how evidence is distributed [142, 143, 150, 151]."
- "Controlled resources vary the evidence supplied to expose sensitivity to noise, abstention behavior, and reasoning across documents [149, 152]."
- "Calibration and diagnostic frameworks change the granularity of assessment to help locate errors in retrieval or generation [136, 153]."
- "Toolkits standardize the implementation to make experiments reproducible [154, 155]."
- "These resources remain less common in routine reporting. Diagnostic frameworks score claims, spans, or citations [136, 144], automatic metrics can rely on model judges [146], and calibrated judgments can incorporate human labels [153]. The resulting scores are difficult to align with established baselines, so routine benchmark reporting and diagnostic evaluation coexist as distinct practices."

Table 2 (chunk caption): "Data sources and measurement procedures used in RAG evaluation. Task answers, provenance, and claim- or span-level annotations make different parts of the retrieval–generation process observable."

| Resource | Data | Annotations and references | Procedure | Metrics |
|---|---|---|---|---|
| Natural Questions [138], TriviaQA [139], PopQA [156], WebQuestions [157], SQuAD [158] | Search queries with Wikipedia; trivia questions; entity-centric long-tail questions; Freebase fact questions; Wikipedia passages with answer spans | Human short-answer annotations, with evidence documents varying by resource; PopQA questions template-generated; SQuAD annotates answer spans | Retrieve, then answer, in open-domain or open-book setting | EM, F1, accuracy |
| HotpotQA [140], 2WikiMultiHopQA [141], MuSiQue [147], Bamboogle [159], StrategyQA [160] | Wikipedia passages with linked/composed multi-hop questions; human-written two-hop questions; yes/no questions requiring implicit reasoning | Human supporting facts in HotpotQA; structured construction or manual decomposition in the others | Score final answers and, where annotated, supporting evidence | Answer EM/F1; evidence and joint scores |
| NarrativeQA [142], QASPER [150], QuALITY [151], LongBench [143], RAGEval [148] | Books and scripts; research papers; long articles; English/Chinese long-context tasks; generated finance, law and medicine scenarios | Human questions with free-form answers; evidence spans; options and validation; task labels; LLM generation with human quality checks | Evaluate summary vs full-story reading, paper QA, long-passage choice, task performance | BLEU/ROUGE-L; answer and evidence F1; accuracy; completeness and hallucination |
| BEIR [145], MS MARCO [161] | Heterogeneous query-corpus collections; real queries with web passages | Dataset-specific document relevance judgments; query logs and human relevance judgments | Document ranking and large-scale passage retrieval | nDCG@10, MRR@10, recall |
| KILT [162] | Knowledge-intensive tasks aligned to one Wikipedia snapshot | Task answers and provenance mapped to shared corpus | Evaluate task performance and evidence provenance together | Task scores, provenance retrieval, KILT score |
| RGB [152], CRAG [149] | English/Chinese QA with controlled context; factual questions with web and structured resources | LLM-generated QA with manual verification and controlled evidence edits; expert review | Fix question and vary evidence; controlled resource access with abstention | Accuracy and rejection by condition; abstention-aware score |
| FEVER [163] | Claims rewritten from Wikipedia sentences | Human veracity labels with supporting evidence | Verify claims against Wikipedia | Label accuracy, evidence retrieval |
| RAGAs [146] | User-supplied questions, retrieved contexts and answers | Basic metrics need no gold answer | LLM or embedding-based scoring | Faithfulness, answer relevance, correctness |
| ARES [153], RAGChecker [136] | Target-domain passages with synthetic samples; adapted public QA or RAG traces | Synthetic labels with human calibration; reference answers, claims and entailment checks | Train judges and correct aggregate estimates; decompose answers to diagnose retrieval and generation errors | Relevance, faithfulness, confidence intervals; claim P/R/F1 and context utilization |
| ALCE [144] (with ASQA [164]) | ASQA, QAMPARI and ELI5 with retrieval corpora | References and generated citations, with human checks for meta-evaluation | Score answer quality and whether cited passages support claims | Correctness, coverage, citation precision and recall |
| BERGEN [154], FlashRAG [155] | Configurable corpora, task data and system components | Use selected task's labels | Run reproducible baselines and component combinations | Task metrics set by experimental configuration |

## 9.2 Evaluating agentic retrieval
**Covers:** Sec 9.2 (pp. 17–18)

- "Agentic RAG still primarily uses benchmarks inherited from non-agentic systems. Open-domain and multi-hop QA remain central [138–141, 147]. Evaluation mainly uses end-to-end metrics; some studies also report token cost and latency [165]."
- "Final-answer scores leave the search process unobserved, including how often the system searched, when it stopped, and which steps were necessary. Under such evaluation, ablations can provide indirect evidence about search trajectories."
- Three designs addressing the gap:
  - "AgenticRAGTracer [166] uses questions with hop-level annotations and logical decompositions to diagnose individual steps while allowing multiple valid action sequences."
  - "BrowseComp-Plus [137] fixes the corpus and supporting documents, enabling separate comparisons of retriever capability and agent policy."
  - "DeepResearch Bench [167] uses expert-authored tasks and RACE and FACT to assess final reports."
- "The designs specify, respectively, the question structure, the evidence supply, and the criteria for judging the output. However, these approaches have not yet been widely applied and appear mainly in evaluation research."

## 9.3 Discussion
**Covers:** Sec 9.3 (p. 18)

- "A RAG score admits two explanations: the model already possessed the relevant knowledge, or its answer depended on the supplied evidence."
- "Public test material may overlap with training data, and the RETRO analysis [86] shows how filtering out overlapping material changes the interpretation of scores."
- "Comparing closed-book answering, answering with retrieved context, and answering with gold evidence helps distinguish the two explanations, as in FRAMES [168]."
- "A correct answer given gold evidence can still draw on prior knowledge. A citation may simply supply a source for an answer the model already knew, so citation accuracy alone cannot establish that the cited passage caused the response [144, 169]."
- "CounterMem [169] holds the system configuration fixed and removes retrieved evidence or supplies contradictory evidence to observe directly whether the answer changes."
- Verbatim rule: "Attributing a gain in answer correctness to retrieval on a given question therefore requires showing that the model could not answer correctly without the evidence and that the supplied evidence changed its answer. Without either condition, the same score remains open to a different explanation."
- Comparability caveats: "even on the same dataset, results can vary with the task subset, corpus, passage boundaries, or scoring procedure [143, 145, 162]. Agentic evaluations also differ in the search paths and resource budgets available [137, 165, 166]."
- Verbatim requirement: "Comparing gains from external knowledge thus requires recording which evidence was available to the system, whether its answer depended on that evidence, and the cost of retrieving it [137, 168, 169]."
