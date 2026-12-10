> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Retrieval-Augmented Generation in the Agentic Era: Tradition, Present, and Prospect

This is a survey, not a methods paper. Judge it as a map plus decision rules,
not as proof that one RAG design beats another.

## Claims vs. evidence

- **Claim: one lifecycle axis unifies traditional and agentic RAG.** Five stages — indexing,
  pre-retrieval, retrieval, post-retrieval including generation, plus orchestration — organize
  Sections 3–7, with Section 8 for agentic RAG, Section 9 for evaluation, Section 10 for applications
  (summary; wiki `01`). Table 1 is the evidence that only this review covers both on that axis (wiki `02`).
- **Claim: pipeline vs. agent is who decides control flow.** A pipeline fixes order in advance,
  loops included; an agent leaves nothing scheduled ahead of time and the model chooses whether,
  what, and how often to retrieve (summary; wiki `01`). The linear / branching / iterative /
  recursive / agentic taxonomy split is the structural evidence (wiki `02`).
- **Claim: hybrid sparse–dense retrieval is a robust default.** Dense covers paraphrase, sparse covers
  exact matches, and the two fail in different places. Hybrids sit at or near the top on large-scale
  benchmarks, and one design-choices study makes BM25-plus-dense its default at low latency (wiki `04`).
  Admitted cost: two indexes plus fusion (weighted-score or RRF), weights tuned on validation.
- **Claim: linear retrieve-then-read stays the default for simple queries.** RAG (dense retriever to
  seq2seq generator), Re2G (adds reranker), and MedRGAG (multi-corpus retrieval, gap-filling generation,
  then selection) are strictly sequential instances (wiki `05`). Sharp limit: one retrieval cannot recover
  from a bad first query; one generation pass cannot request more evidence.
- **Claim: indexing is an offline bet with a burden of proof.** Chunking fixes where evidence may sit,
  augmentation fixes reachable wording, structure fixes retrieval paths — only the first is unavoidable.
  Augmentation pays for stable corpora with predictable queries; graphs, hypergraphs, or ontologies pay
  only when task reasoning follows typed or n-ary paths embeddings cannot recover, a bar rising with
  every new embedding model (summary; wiki `03`). SubgraphRAG / MiniRAG / LinearRAG / TIGRAG and
  OG-RAG / MultiCube-RAG mark cost-vs-reliability points on that trade-off.
- **Claim: standard evaluation conflates two failure modes.** Final-answer-only scoring on short
  Wikipedia QA (Natural Questions, TriviaQA, HotpotQA, 2WikiMultiHopQA, MuSiQue, EM/F1) conflates
  evidence retrieved-but-ignored with evidence never retrieved, and leaves context length, domain, and
  freshness variation outside test conditions (summary; wiki `06`). Long-document (NarrativeQA, LongBench,
  RAGEval), controlled (RGB, CRAG), and diagnostic (RAGChecker, ARES, RAGAs, ALCE) resources exist
  but stay marginal in routine reporting.
- **Claim: causal attribution needs a two-condition test.** A retrieval gain requires showing the model
  could not answer correctly without the evidence and that supplied evidence changed its answer;
  citation accuracy alone cannot establish causation. Operationalized via closed-book vs. retrieved vs.
  gold comparisons (FRAMES) and counterfactual removal or contradiction (CounterMem), with RETRO filtering
  for train-test overlap (summary; wiki `06`).
- **Claim: agentic evaluation lags agentic methods.** Agentic RAG inherits non-agentic benchmarks with
  end-to-end metrics plus token cost and latency, leaving search frequency, stopping, and step necessity
  unobserved except via ablations. AgenticRAGTracer (hop annotations), BrowseComp-Plus (fixed-corpus
  retriever-vs-policy split), and DeepResearch Bench (expert tasks, RACE/FACT) are fixes appearing
  mainly in evaluation research so far (wiki `06`).

## Genuinely new vs. repackaged

- **Genuinely new: the joint lifecycle map.** Prior reviews split into pre-agent pipeline maps vs.
  agentic-RAG-in-isolation treatments. Joining a 2020 retriever and a 2026 agent at the same five
  sequence points, with indexing and orchestration first-class, is the organizing contribution
  (summary; wiki `01`, `02`).
- **Genuinely new: the burden-of-proof rule for indexing.** Treating augmentation and structure as
  hypotheses to be justified — and urging teams to move guessing from index time to retrieval time
  where possible — is a decision rule, not a catalog (summary; wiki `03`). On the surveyed evidence,
  very little moves because the corpus is fixed before the first query.
- **Genuinely new: the causal evaluation protocol.** Closed-book / retrieved / gold comparison plus
  removal-or-contradiction, with mandatory records of evidence available, answer dependence on it, and
  retrieval cost, goes beyond listing metrics and toolkits (EM, F1, ROUGE, nDCG, model-judge faithfulness;
  BERGEN, FlashRAG) (wiki `06`; summary).
- **Repackaged: the method catalog.** Chunking (Late Chunking, LumberChunker, Meta-Chunking, MoC),
  augmentation (Doc2query, atomic-unit QBR), trees (RAPTOR, MemWalker, TreeRAG, SproutRAG, DiscoRAG),
  graphs (GraphRAG, HippoRAG, LightRAG, AutoGraph-R1), hypergraphs (HyperGraphRAG, PropRAG), ontologies
  (OG-RAG, MultiCube-RAG), hybrids (weighted fusion, RRF), and orchestration lists (IRCoT, FLARE, Self-RAG,
  Search-R1/O1/R2, DeepRAG, Graph-R1, MA-RAG and others) are consolidated, not invented or re-benchmarked
  (summary; wiki `02`–`05`).
- **Repackaged: applications.** ChatQA, LaMP-QA, G-Refer, MedRAG, FinGEAR, JustifIT-QA, RAFT, GoR, STORM,
  OpenScholar, WebThinker, RACo, SciMON, FIRE, RARR, RepoCoder, AIRCoder are organized by what retrieval
  supplies per task — missing knowledge, preference signal, gap evidence, stopping rule, preservation
  constraint, query expansion — with no new application results (wiki `07`; summary).

## Weaknesses and blind spots

- **No new experiments.** Performance statements (hybrid near the top, subgraph-plus-LM competitive,
  adaptivity at an extra model pass) are inherited. The paper itself warns same-dataset results vary
  with subset, corpus, passage boundaries, scoring, and search budgets (wiki `06`).
- **Explicit scope exclusions.** Textual RAG only; multimodal retrieval and production system design are
  out of scope, and graph methods are demoted to one indexing option rather than a paradigm (wiki `02`).
- **Uneven depth on fusion.** In-Context RALM, RA-DIT, FiD/FiD-Light, COCOM, xRAG, REFRAG, RETRO, kNN-LM
  and kin are taxonomy-listed with no mechanism or usage guidance here, unlike chunking, graphs, hybrid
  retrieval, and linear orchestration which get mechanisms and trade-offs (wiki `02` vs. `03`–`05`).
- **Agentic guidance thinnest where it matters.** Hop structure, evidence supply, and output criteria are
  named as required, but the designs supplying them are not widely applied — so the agentic section leans
  on method names plus end-to-end scores and cost/latency (wiki `02`, `06`).
- **Diagnostics vs. routine reporting unresolved.** Claim/span/citation diagnostics with calibrated judges
  are hard to align with baselines, so routine reporting and diagnostic evaluation coexist as distinct
  practices rather than one replacing the other (wiki `06`).
- **Costs qualitative, not a frontier.** Late chunking costs one long-context pass per document; adaptivity
  an extra model pass; hybrid two indexes plus fusion; ontologies hand-authoring plus maintenance — but no
  reusable cost-vs-quality curve, only the injunction to record build cost vs. online savings (wiki `02`–`04`).

## Applicability

- Use the lifecycle as a design checklist: for each path decide what is stored offline, how the query is
  prepared, how evidence is matched, what reaches the model in what form, and who controls repetition —
  designer or model (wiki `01`).
- Default to linear retrieve-then-read with hybrid BM25-plus-dense plus reranker for simple queries on a
  well-indexed corpus; escalate to branching, iterative, or recursive orchestration only for observed
  failures, and to agentic control only when the retrieval policy must vary per query (wiki `04`, `05`).
- Treat every graph / hypergraph / ontology proposal as guilty until proven innocent: demand proof that
  task reasoning follows the structure with information similarity alone cannot supply, and log build cost
  vs. online quality or latency (wiki `03`).
- Adopt the causal habit now: report closed-book, retrieved-context, and gold-evidence scores; run
  removal-or-contradiction spot checks; record evidence supplied, dependence, and cost; distrust citation
  precision as proof of use (wiki `06`).
- For domain QA expect two problems in sequence — missing knowledge, then evidence misuse — and plan for
  the second (judge-feedback revision as in JustifIT-QA, distractor training as in RAFT) (wiki `07`).
- For code and verification copy the narrow patterns: completion-expanded retrieval when prefixes omit
  identifiers (RepoCoder), structure-preserving chunking with per-query weighting when token overlap is weak
  (AIRCoder), sufficiency-checked re-search with a stopping rule (FIRE), claim-to-question editing that
  preserves supported text (RARR) (wiki `07`).

- **Relevance to my work**
  - **AI/ML engineering:** adopt the hybrid default, the linear-first ladder, and the closed-book /
    retrieved / gold plus counterfactual template as team review standards; lowest-regret takeaways
    (wiki `04`–`06`).
  - **Agentic systems:** use the pipeline-vs-agent control-flow test for when an agent is warranted, and
    instrument search frequency, stopping, and step necessity (AgenticRAGTracer / BrowseComp-Plus style)
    instead of final-answer scores plus latency alone (wiki `01`, `06`).
  - **Elisity data platform:** apply the burden-of-proof directly — stable device/policy corpora with
    predictable queries justify augmentation; typed topology or policy-hierarchy reasoning is the only case
    justifying ontology/graph indexes given authoring cost; otherwise embeddings plus hybrid win
    (wiki `03`, `04`; summary).

## What this changes

- Downgrades index-time cleverness from default to suspect: augmentation and structure need written
  justification tied to corpus stability, query predictability, or structure-following reasoning (wiki `03`).
- Upgrades orchestration and evaluation to first-class surfaces: order, control-flow ownership, and
  evidence-supply / dependence / cost records become required parts of any RAG claim (wiki `01`, `06`).
- Reframes citation as presentation, not proof: a cited passage may merely source an answer the model
  already knew, so faithfulness work must show dependence, not just support (wiki `06`).
- Changes no pick of retriever, chunker, or agent — no head-to-head numbers here — but changes what a team
  must log to defend the pick: evidence available, dependence, cost, corpus / boundary / scoring / budget
  conditions (wiki `06`).

## Verdict

Strong map, strong rules, no new measurements. Useful as a design and review checklist — especially the
burden-of-proof indexing test and the causal evaluation protocol — but limited by textual-only scope, thin
fusion coverage, and agentic-evaluation methods not yet standard. For RAG on technical corpora, the
actionable subset (hybrid default, linear-first ladder, structure skepticism, closed-book / gold /
counterfactual reporting) is worth trialing immediately.

**trial**
