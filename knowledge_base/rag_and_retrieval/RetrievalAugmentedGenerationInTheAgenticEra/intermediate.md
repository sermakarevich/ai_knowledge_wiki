> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Retrieval-Augmented Generation in the Agentic Era: Tradition, Present, and Prospect — Intermediate

## The problem
Language models freeze what they know when training ends, so they go stale on anything created afterwards such as client files, product catalogues, or yesterday's news.
This staleness is not just missing facts: a model can sound confident while inventing an answer, it cannot point to the passage that supports a correct answer, and it
often fails to use a long context well. Fine-tuning looks like a fix but is frequently unavailable or undesirable, because black-box models expose no weights to update,
and even with weights the retraining run scales with data while degrading abilities the model already had. Retrieval-augmented generation answers this by coupling a
frozen generator with an external store that can be updated without retraining. For each query a retriever fetches relevant evidence and generation is conditioned on both
the query and that evidence, which grounds the output in text that can be inspected and refreshed. The term itself comes from Lewis and colleagues, who paired a dense
retriever that matches by meaning with a sequence-to-sequence generator that writes the answer for knowledge-intensive tasks, and the idea has since spread to nearly
every setting where a model answers from outside text. The survey exists because the literature around that idea has split in two. One group maps the traditional pipeline
stage by stage, while a separate group treats agentic retrieval-augmented generation, where the model itself decides when to search, in isolation by agent technique or
architecture. As a result a 2020 retriever and a 2026 search-using agent are rarely compared at the same decision points. The paper therefore reframes every query as
passing the same five choices — what is stored offline, how the query is prepared, how evidence is matched, what evidence reaches the model and in what form, and in what
order those steps run — with the cross-cutting question of who decides the order. Its scope is textual retrieval only, leaving out images, audio, tables-as-databases, and
production system design.

## Main ideas
1. **Lifecycle axis with first-class indexing and orchestration.** The review defines the lifecycle as offline indexing, pre-retrieval query preparation, retrieval
matching, post-retrieval filtering and generation, plus orchestration that controls those stages. It then walks those five components in order, adds a separate section
for agentic methods, and follows with evaluation, applications, and open questions. The point of that order is practical: indexing and orchestration become first-class
decisions alongside retrieval and generation, so an old chunking trick and a new agent can be compared at the same stage instead of in different vocabularies.
2. **Pipeline versus agent as who decides control flow.** The distinction the paper insists on is not which stage changed but who decides whether, what, and how often to
retrieve. In a pipeline the designer fixes the order in advance, and that includes loops such as retrieve-then-retry or iterate-and-reread, because the path is still
scheduled ahead of time. In an agent none of the stages is scheduled ahead of time: the model chooses at run time to search, to stop, or to search again. That framing is
why linear, branching, iterative, and recursive orchestration are discussed as designer-fixed patterns, while model-driven search is treated as its own paradigm even
though it could technically be called orchestration.
3. **Positioning against prior reviews on one table.** The survey places itself against representative earlier reviews, from Li and colleagues on pre-large-model
generation through Fan, Gao, Sharma, Cheng, and Wu on language-model-era pipelines, Peng and Zhang on graph methods, Singh and Mishra on agents, and Yu, Ni, Mei, and Zhao
on evaluation, trustworthiness, and multimodality. Its claim, shown in a comparison table, is that only the present work covers both traditional and agentic methods on a
single lifecycle axis. The organization is inspired by Huang and Huang but adds indexing and orchestration as first-class parts and adds the recent agentic stream, treats
graph methods as one indexing option rather than a separate paradigm, and keeps agentic methods separate because their decision-making paradigm is significantly
different.
4. **Indexing as offline bets with burden of proof.** Chunking, document augmentation, and structure-building are presented as ways to spend time before any query arrives
in order to change what a fixed online budget can buy. Chunking decides where evidence is allowed to sit, augmentation decides what wording will lead to it, and structure
decides what paths retrieval is allowed to follow, and only the first commitment is unavoidable because text must be cut somehow. The review therefore puts the burden of
proof on the other two: augmentation pays when the corpus is stable and query forms are predictable, and structure pays only when the task reasoning must follow typed or
multi-entity paths that stronger embeddings cannot already recover. That bar matters because it rises with every new embedding model that captures more similarity without
any graph.
5. **Evaluation as four choices plus a causal attribution rule.** Measurement is systematized as sources of questions and evidence, annotations and reference materials,
separate-component versus end-to-end procedure, and metrics from exact match and F1 through ROUGE and nDCG to model-judge and human-verified faithfulness and citation
quality. The sharpest rule is causal: attributing a gain to retrieval requires showing both that the model could not have answered correctly without the evidence and that
the supplied evidence actually changed its answer. That is operationalized through closed-book versus retrieved-context versus gold-evidence comparisons as in FRAMES, a
unified evaluation study, and through counterfactual removal or contradiction as in CounterMem, a study of non-parametric memory use, because citation accuracy alone
cannot prove the passage caused the response.

## How it works
Offline indexing starts with the unavoidable cut. Fixed-window chunking, which slices text every n tokens with overlap, is fast and predictable but can sever an idea
mid-thought so the embedding reflects a fragment rather than a coherent claim. Late chunking, a contextual-embedding method, inverts the order by embedding the whole long
document with a long-context encoder and then pooling token embeddings into chunk vectors, at the cost of one long-context forward pass per document. Adaptive methods add
semantic judgment at the price of typically an extra model pass over the corpus: LumberChunker, a narrative segmenter, asks a language model where the next split should
fall; Meta-Chunking, a logical-perception segmenter, cuts where uncertainty or perplexity signals a boundary without a model call per decision; and MoC, a mixture of
chunking learners, first classifies the right granularity and then routes to a matching rule. Document augmentation then changes the wording that leads to a chunk.
Doc2query, a classic document-expansion method, generates hypothetical queries for each document and appends them before indexing so a real query is more likely to match.
An enterprise variant splits a document into atomic units, generates several questions per unit, retrieves against those questions, and maps hits back to the owning unit.
Tree structures add multi-granularity access by summarizing upward: RAPTOR, a recursive tree-retrieval method, clusters chunks, summarizes each cluster, then recursively
clusters and summarizes the summaries for top-down search; MemWalker, an interactive-reading method, builds a summary tree that a model walks by expanding subtrees on
demand; TreeRAG, a hierarchical-storage method, reuses the document section hierarchy; SproutRAG, an attention-guided search method, adds progressive embeddings; while
DiscoRAG and DISRetrieval, discourse-aware methods, use discourse relations as retrieval paths. Graph, hypergraph, and ontology indexes capture relationships trees
cannot, but only earn their keep in narrow conditions. GraphRAG, the widely used Microsoft approach, extracts entities and relations, detects communities, summarizes
them, and answers from both community summaries and entity paths, while HippoRAG, a neuro-inspired memory method, extracts triples, links the query to graph nodes, and
retrieves by Personalized PageRank so activating one memory activates its neighbours. LightRAG, a simpler and faster builder, uses low-level and high-level keys;
AutoGraph-R1, a reinforcement-learning constructor, trains graph building from downstream accuracy; and cheaper variants argue simplicity is enough, including SubgraphRAG
for simple subgraph retrieval, MiniRAG for extreme simplicity, LinearRAG as a relation-free passage-sentence graph linked by co-occurring entities, TIGRAG over cheap
token co-occurrence graphs, and T-Retriever as a tree built over a textual graph. Hypergraphs handle n-ary facts that binary edges cannot: HyperGraphRAG, a
hypergraph-knowledge method, stores facts such as a clinical definition binding three entities as hyperedges kept as nodes for graph-database compatibility, and PropRAG,
a proposition-path method, builds a hypergraph over propositions and retrieves by beam search over proposition paths. Ontology-guided methods such as OG-RAG, an
ontology-grounded builder, and MultiCube-RAG, an ontology-cube method for multi-hop questions, fit documents into hand-authored typed dimensions for reliable enterprise
use, at the cost of authoring and maintaining the ontology as the domain evolves. Online, pre-retrieval prepares the query, retrieval matches it, and post-retrieval
decides what the model actually sees. Routing methods such as SKR, Rowen, Adaptive-RAG, RAGRouter, and UAR choose whether or how to retrieve by self-knowledge, question
complexity, or cost, while augmentation methods rewrite or expand the query, including DSP for composing search and prediction, HyDE for generating a hypothetical answer
to search with, Query2Doc for large-model query expansion, query rewriting, and RQ-RAG and UniRAG for refining and unifying query understanding. Retrieval itself
contrasts BM25, the classic sparse keyword scorer using term frequency, with dense methods such as DPR, a bi-encoder passage retriever for open-domain questions, and
ColBERT, a late-interaction contextualized search method, plus adapted retrievers such as AAR and Multi-Head RAG for multi-aspect problems. The robust default the survey
recommends is hybrid sparse-dense fusion, which runs both retrievers and fuses rankings by weighted scores or reciprocal rank fusion, because dense covers paraphrase,
sparse covers exact matches, and the two fail in different places, at the price of two indexes plus a fusion step whose weights are tuned on validation. Post-retrieval
then compresses and orders the candidates. Rerankers such as Re2G, which adds a reranker between retrieval and generation, RankGPT and pairwise prompting for
language-model reranking, RankRAG for unifying ranking with generation, ChunkRAG for chunk filtering, and DynamicRAG for output-feedback reranking reorder passages after
first retrieval. Refinement methods shrink or repair context, including FilCo for learning to filter, RECOMP for compression with selective augmentation, Provence for
efficient pruning, Corrective RAG for correcting bad retrieval, StructRAG for inference-time structurization, and RAS for retrieval-and-structuring generation. Fusion at
generation time changes how evidence enters the weights or the prompt, from FiD, a generative fusion method that encodes passages separately and decodes jointly, and
FiD-Light, its efficient variant, through In-Context RALM for prepending passages, RA-DIT for dual instruction tuning for retrieval use, RETRO for retrieving from
trillions of tokens during pretraining, kNN-LM for nearest-neighbour token memory, RePlug for wrapping black-box models with retrieval, and extreme compressors such as
xRAG toward one token and COCOM-style context embeddings. Orchestration decides how those stages repeat. The linear retrieve-then-read pattern runs each stage once in
fixed order and remains the cheapest predictable default when queries are simple and the corpus is well indexed, with Re2G adding a rerank step and MedRGAG, a medical
unifier of external and parametric knowledge, chaining multi-corpus retrieval to gap-filling generation to final evidence selection. Branching tries alternatives in
parallel through methods such as GRG, BlendFilter, and RePlug; iterative loops retrieval and reasoning through IRCoT for interleaving chain-of-thought with search,
Iter-RetGen for retrieval-generation synergy, FLARE for active forward-looking retrieval, Self-Memory for self-augmented generation, ReflectiveRAG, RAS, and Q-RAG; and
recursive methods decompose the problem through ToC for trees of clarifications, RA-ISF for iterative self-feedback, and TreeRare for syntax-tree guidance. Agentic
orchestration hands the loop to the model: Self-RAG learns to retrieve, generate, and critique through self-reflection; Search-R1, Search-O1, and Search-R2 train or
prompt reasoning models to call search engines with reinforcement learning or actor-refiner collaboration; DeepRAG retrieves step by step; Graph-R1 applies agentic
reinforcement learning over graphs; and multi-agent or efficiency variants such as MA-RAG, MMOA-RAG, HiPRAG, JADE, A-RAG, DocNavRAG, VecTree-RAG, CoRAG, LogicRAG, TeaRAG,
and IGPO explore collaboration, hierarchies, and token-efficient search.

## Evidence & results
Routine reporting is still dominated by short-answer open-domain and multi-hop question answering over Wikipedia, because string matching, fixed corpora, and public
baselines make results easy to compare. Open-domain sets include Natural Questions built from real search queries, TriviaQA from trivia questions, PopQA for
entity-centric long-tail questions, WebQuestions from Freebase fact questions, and SQuAD with Wikipedia answer spans, scored by exact match, F1, and accuracy. Multi-hop
sets include HotpotQA with human supporting-fact annotations, 2WikiMultiHopQA with composed two-hop questions, MuSiQue built by composing single-hop questions, Bamboogle,
and StrategyQA with yes-no questions needing implicit reasoning, scored by answer exact match and F1 plus evidence and joint scores. Ranking resources add another lens:
BEIR, a heterogeneous zero-shot retrieval collection, and MS MARCO, a large web passage collection from real queries, scored by nDCG, mean reciprocal rank, and recall,
while KILT, a knowledge-intensive benchmark aligned to one Wikipedia snapshot, scores task and provenance together. The paper finds this setup convenient but limited:
final-answer correctness alone conflates evidence that was retrieved but ignored with evidence that was never retrieved, leaves context length, domain, and freshness
variation outside test conditions, and admits two explanations for any score because the model may already have known the answer, with possible training-test overlap as
shown when RETRO-style filtering removes overlapping material. The gap-fillers the survey catalogues remain less used in routine reporting and coexist as distinct
practices. Long-document and domain benchmarks vary how evidence is distributed, including NarrativeQA over books and scripts, QASPER over research papers, QuALITY over
long inputs, LongBench over bilingual long-context tasks, and RAGEval over generated finance, law, and medicine scenarios, scored by BLEU, ROUGE-L, answer and evidence
F1, accuracy, completeness, and hallucination rate. Controlled resources fix the question and vary the supplied evidence to expose noise sensitivity, abstention, and
cross-document reasoning, notably RGB with controlled contexts and CRAG, a comprehensive benchmark with web and structured resources and abstention-aware scoring.
Calibration and diagnostic frameworks change the granularity of assessment: RAGChecker, a fine-grained diagnostic framework, decomposes answers to diagnose retrieval
versus generation errors with claim precision, recall, F1, and context utilization; ARES, an automated evaluation framework, trains judges with human calibration and
confidence intervals; RAGAs, an automated scoring toolkit needing no gold answer, scores faithfulness and answer relevance with model or embedding judges; and ALCE, a
citation-generation benchmark with ASQA long-form answers, scores correctness, coverage, and citation precision and recall with human checks. Reproducibility toolkits
standardize the apparatus: BERGEN, a benchmarking library, and FlashRAG, a modular research toolkit, run reproducible baselines and component combinations, though
diagnostic scores remain hard to align with established baselines. Agentic evaluation still inherits non-agentic benchmarks and adds cost. Open-domain and multi-hop
question answering remain central, with mostly end-to-end metrics plus occasional token-cost and latency reports, so how often the system searched, when it stopped, and
which steps were necessary stay unobserved except through ablations. Three newer designs make the missing pieces explicit: AgenticRAGTracer, a hop-aware diagnostic
benchmark, uses hop-level annotations and logical decompositions to diagnose individual steps while allowing multiple valid action sequences; BrowseComp-Plus, a fair
disentangled deep-search benchmark, fixes the corpus and supporting documents to compare retriever capability and agent policy separately; and DeepResearch Bench, a
comprehensive deep-research benchmark, uses expert-authored tasks with RACE and FACT criteria to judge final reports. The survey stresses that even same-dataset numbers
can vary with the task subset, corpus snapshot, passage boundaries, scoring procedure, and search budget, and it states the recording rule directly: comparing gains from
external knowledge requires recording which evidence was available, whether the answer depended on it, and what retrieval cost.

## How to apply it
Start from the cheapest default and add complexity only with evidence. For simple well-indexed questions, use a linear retrieve-then-read chain with hybrid sparse-dense
retrieval, which pairs BM25 exact matching with a dense retriever for paraphrase and fuses by weighted scores or reciprocal rank fusion, plus a reranker such as
Re2G-style retrieve-rerank-generate when the first list is noisy. Weights between sparse and dense signals should be tuned on a held-out validation set, and passage
boundaries, corpus snapshot, and scoring should be fixed before comparing variants, because all of them move same-dataset scores. Add pre-retrieval only when you see the
failure it fixes: route or skip retrieval by question complexity with Adaptive-RAG-style or self-knowledge methods when many queries need no search, and rewrite or expand
queries with HyDE, Query2Doc, or RQ-RAG-style refinement when the first query wording misses but a generated hypothetical answer or expansion would match. Treat heavier
indexing as a hypothesis to justify, not a default. Keep fixed-window chunking unless you observe mid-thought cuts hurting recall; move to late chunking when
document-level context clearly helps chunk vectors and one long-context pass per document is affordable, or to adaptive splitters such as LumberChunker or Meta-Chunking
when semantic boundaries matter and an extra model pass over the corpus is acceptable. Use document augmentation such as Doc2query-style hypothetical queries when the
corpus is stable and query forms are predictable enough that generated queries will resemble real ones. Adopt trees such as RAPTOR-style recursive summaries when answers
need multiple granularities, and adopt graphs, hypergraphs, or ontologies only when reasoning must follow typed or n-ary paths that stronger embeddings cannot recover:
GraphRAG-style community summaries plus entity paths or HippoRAG-style PageRank activation for relation-heavy questions, HyperGraphRAG or PropRAG-style proposition paths
for facts binding three or more entities at once, and OG-RAG or MultiCube-RAG-style typed ontologies for enterprise domains where reliability outweighs hand-authoring
cost. Record construction cost against online quality or cost savings for each choice. Match orchestration and post-retrieval to question difficulty and task shape. Stay
linear when one good retrieval suffices; move to iterative methods such as IRCoT-style interleaved reasoning, Iter-RetGen synergy, or FLARE-style active retrieval when
the first query is often bad or generation uncovers new gaps mid-draft, and to branching or recursive decomposition such as trees of clarifications or syntax-tree
guidance when questions are ambiguous or compositional. Hand control to an agent such as Self-RAG for self-critique, Search-R1 or Search-O1 for search-engine reasoning,
or DeepRAG for step-by-step retrieval when the number of searches and stopping point cannot be fixed in advance, but budget for extra token cost and latency and log
search frequency and trajectories. For domain work, follow the surveyed patterns: compare corpus, retriever, and generator with a MedRAG-style toolkit for medicine, use
terminology and filing hierarchies as in FinGEAR for finance, revise with judge feedback as in JustifIT-QA for law or train against distractors as in RAFT when retrieved
passages are present but misused. For long-form writing, collect from several perspectives before outlining as in STORM or link chunks to earlier responses as in GoR,
retrieve during drafting with cited-draft feedback as in OpenScholar or interleaved web search as in WebThinker, verify with sufficiency checking and re-search as in FIRE
and edit unsupported claims as in RARR, and for repository code use completion-expanded retrieval as in RepoCoder or structure-preserving multi-signal weighting as in
AIRCoder when token overlap is weak.

## Limitations & open questions
The deepest limitation is timing: every indexing method decides before a query exists and cannot learn at index time whether the decision was correct, yet the survey
finds very little guessing actually moves to retrieval time because the corpus is fixed before the first query arrives. That leaves open how much chunking, augmentation,
and structuring can be deferred, made query-aware, or learned from use without rebuilding the whole index. Structure faces the sharpest version of this question, since
each new embedding model raises the bar for what similarity alone can recover and narrows the cases where graphs, hypergraphs, or hand-maintained ontologies add
information beyond their construction cost. Measurement has matching gaps. Final-answer scores still dominate routine reporting even though they cannot distinguish
retrieved-but-ignored from never-retrieved evidence or model-already-knew from model-depended-on-evidence, and standard short Wikipedia question answering leaves context
length, domain shift, and freshness outside test conditions. Diagnostic tools such as claim-level checkers, calibrated judges, controlled evidence variation, and
reproducible toolkits exist but remain side practices whose scores do not align cleanly with established baselines. Agentic systems widen the gap because search
frequency, stopping, and step necessity stay unobserved under end-to-end scoring, newer designs such as hop-annotated tracing, fixed-corpus disentangling of retriever and
policy, and expert deep-research tasks appear mainly in evaluation research, and same-dataset results shift with subset, corpus, boundaries, scoring, and search budget.
Until recording which evidence was available, whether it changed the answer, and what it cost becomes routine, both pipeline and agentic gains will remain open to a
different explanation.
