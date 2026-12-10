---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought

### Q1. What central question does the paper ask, and what is the headline result for RAW-RAG across benchmark–model settings?

> [!tip]- Answer
> The paper asks whether complex agentic-memory operations — mutation, structural organization, or learned retrieval strategies — are always necessary for long-term conversation understanding. RAW-RAG is a naive baseline using only dense retrieval plus cross-encoder reranking over raw history to supply evidence to a reader LLM. It ranks first among compared memory systems in six of seven benchmark–model settings, beating the strongest agentic system by 0.13–5.53 points. See [[wiki/01-is-complex-agentic-memory-always-needed|Is Complex Agentic Memory Always Needed?]].

### Q2. How rare are Mem0 UPDATE and DELETE decisions, and what happens when mutation is disabled on LoCoMo?

> [!tip]- Answer
> On LoCoMo (n=33,902) UPDATE+DELETE are 4.39% of write decisions and on LongMemEval (n=428,858) they are 2.46%, with effective persisted mutations only 1.90% and 1.34% respectively. Replacing UPDATE with append-only ADD and DELETE with NONE raises LoCoMo accuracy from 67.36% to 69.42% without reducing any category score (Category 5 excluded). Phase-visible MEME readers also resolve cascades and invalidation from sufficient raw evidence. See [[wiki/02-write-decision-composition-update-delete|Write-decision composition: UPDATE+DELETE are rare and disabling mutation does not hurt]].

### Q3. How does the RAW-RAG pipeline differ from MEMORA and EverMemOS, and what are its exact indexing and retrieval settings?

> [!tip]- Answer
> Figure 3 contrasts MEMORA and EverMemOS agentic pipelines with RAW-RAG, which indexes raw serialized history with timestamps and image captions and uses no LLM extraction, summarization, graph construction, or mutation. RAW-RAG splits history into 256-token windows with 32-token overlap in a flat index. At query time it embeds the question, retrieves the top 128 windows by cosine similarity, reranks to the top 15 with a cross-encoder, and leaves temporal ordering to the reader. See [[wiki/03-memora-evermemos-systems|MEMORA, EverMemOS and Naive RAG Pipelines (RAW-RAG)]].

### Q4. Which four benchmarks and which baselines are compared, and under what alignment?

> [!tip]- Answer
> The four benchmarks are LoCoMo (10 conversations; 1,540 non-adversarial questions), LongMemEval (500 examples), MEME (100 episodes; 1,188 phase-specific questions), and MemoryAgentBench (2,071 questions from 14 sources). Twelve memory-system baselines — EverMemOS, MemOS, EMem, SimpleMem, MemU, MemMachine, Mem0, Memora, Nemori, MemoryOS, A-MEM, and RecMem — plus Full-context are compared. LoCoMo and LongMemEval use settings fully aligned with the corresponding prior settings, while MEME and MemoryAgentBench follow a shared test procedure. See [[wiki/04-benchmarks-and-baselines|Benchmarks and Baselines]].

### Q5. Why does RAW-RAG win despite lower conditional utilization?

> [!tip]- Answer
> RAW-RAG achieves the highest coverage on both MemoryAgentBench (45.29%) and MEME (76.35%), which offsets its less-than-best conditional utilization. It also preserves answer values plus the temporal and dependency paths needed to use them, with the highest conditional path coverage of 62.34% on MEME tracking and cascade after-state questions. Complete-store oracles show source-preserving RAW-RAG recovers closest to the raw-evidence ceiling, so ingestion loss rather than reader cleverness explains the gap. See [[wiki/05-execution-conditions-workloads|Why RAW-RAG Is Enough: Coverage, Path Preservation, and Ingestion]].

### Q6. What do the two bibliography-only chunks spanning refs 6 to 59 contain, and what cannot be claimed from them?

> [!tip]- Answer
> The first chunk holds only reference entries [6]–[38] on prior memory, RAG, and retrieval methods, and the second holds entries [39]–[59] plus the Appendix Table of Contents (Sections A–D, pp. 16–46), with no findings prose, tables, or result numbers. Cited works include Graph RAG, HippoRAG, MemGPT, RAPTOR, MemMachine, LongMemEval, and A-MEM, plus venue details and DOIs. Because neither chunk reports experiments, no mechanisms, comparisons, or numeric results about naive RAG versus complex memory can be extracted from them. See [[wiki/06-findings-association|Findings — Association Reference Segment]] and [[wiki/07-references-sarthi-abdullah|References Segment Sarthi et al. plus Appendix Table of Contents]].

### Q7. What does the Appendix E / Appendix A chunk actually report about matched LoCoMo and LongMemEval-S settings?

> [!tip]- Answer
> The chunk titles Appendix E (Review of Prior RAG) but its body is Appendix A matched-setting comparisons where RAW-RAG is re-measured under each prior study's exact retrieval, reader, and scoring settings against retained published baselines. LoCoMo uses 1,540 questions with 256-token windows, 32-token overlap, 128 dense candidates expanded to complete turns, and 15 reranked chunks. Under text-embedding-3-small RAW-RAG reaches 89.07% (GPT-4o-mini) and 93.70% (GPT-4.1-mini), and under Qwen3-Embedding-4B plus reranker it reaches 89.13% and 94.55%. See [[wiki/08-review-of-prior-rag-evaluations|Review of Prior RAG (Appendix E) — Matched Settings and Complete Results]].

### Q8. What are the headline Table 12 short-answer LoCoMo scores for RAW-RAG (minimal)?

> [!tip]- Answer
> With GPT-4o-mini RAW-RAG (minimal, source L) scores judge accuracy 85.78, F1 52.58, and BLEU-1 44.50, exceeding next-best Nemori at 74.40/49.50/38.50. With GPT-4.1-mini it scores 90.87/49.57/41.35, exceeding Full-context at 80.60/53.30/45.00 and Nemori at 79.40/53.40/45.60 on judge accuracy. Plain coarse RAG is weak in the Nemori configuration (30.20 and 32.90 judge accuracy), confirming granularity and depth matter. See [[wiki/09-table-overall-locomo|Overall LoCoMo Scores (Table 12)]].

### Q9. What are the Table 16 LongMemEval-S LLM-judge results for RAW-RAG versus EverMemOS and MemOS?

> [!tip]- Answer
> On all 500 LongMemEval-S questions with GPT-4.1-mini plus Qwen3 embedding and reranker, RAW-RAG reaches 89.93% overall and leads every category. It scores 100.00% single-session user, 96.43% single-session assistant, 95.56% single-session preference, 79.20% multi-session, 92.31% knowledge update, and 89.97% temporal reasoning. EverMemOS is second at 83.00% overall and MemOS at 77.80%, while Zep, Mem0, and MemU trail at 63.80%, 66.40%, and 38.40%. See [[wiki/10-table-longmemeval-llm-judge-accuracy|Table 16 | LongMemEval-S LLM-judge accuracy]].

### Q10. How does the 5,000-token evidence cap affect each system, and who still leads?

> [!tip]- Answer
> RAW-RAG stays below the 5,000-token ceiling on every question so its mean of 3,915.8 tokens and 48.32% MemoryAgentBench Overall are unchanged. EMem and Mem0 have long upper tails clipped on about 500 questions each, while EverMemOS and MemMachine means fall from 15,394.8 and 26,296.9 to 4,160.6 and 4,479.2 tokens. Under the cap RAW-RAG still leads on MemoryAgentBench, LoCoMo (89.42%), LongMemEval (89.20%), and MEME (38.21%), beating the strongest non-RAG baseline by 1.15–1.80 points. See [[wiki/11-table-distribution-summary|Evidence-length distribution and 5,000-token cap controls (Tables 21–24)]].

### Q11. What are the coverage versus utilization numbers, and how are pairwise differences tested?

> [!tip]- Answer
> On MemoryAgentBench RAW-RAG coverage is 45.29% (938/2,071) above Mem0 at 40.03% and EMem at 34.72%, while utilization leaders are EMem at 89.71% and MemU at 89.37% versus RAW-RAG at 84.43%. On MEME RAW-RAG coverage is 76.35% (907/1,188) above MemMachine at 70.37% and Mem0 at 63.22%, while utilization leaders are EMem at 86.55% and MemU at 84.20% versus RAW-RAG at 73.76%. Tables 27–28 report every row-minus-column pairwise contrast with paired-bootstrap 95% intervals and Holm-adjusted p-values. See [[wiki/12-coverage-utilization-systems|Coverage vs Utilization Across Systems]].

### Q12. What does the complete-store N/C/R/C diagnostic show, and does removing the 5k cap close the gap?

> [!tip]- Answer
> With GPT-4o-mini and raw control R at 61.60%, every complete-store C improves over native N but every R-minus-C interval excludes zero, e.g. RAW-RAG N 39.30% / C 57.54% / gap +4.06 and EverMemOS N 21.57% / C 51.59% / gap +10.01. Removing the 5,000-token cap changes almost nothing except MemMachine, and every raw-minus-uncapped-store interval stays positive, so the residual gap cannot be attributed solely to packing. Efficiency data show RAW-RAG uses 0 LLM calls and 718.4 s total versus 40,248 calls and 31,673.8 s for atomic-fact ingestion. See [[wiki/13-system-ncrc-metrics|System N/C/R/C Metrics, Cap-Removal Diagnostic, and RAW-RAG Method Details]].

### Q13. What context-length and overflow policies govern RAW-RAG, SimpleMem/Memora, Full-context, and the 5k interventions?

> [!tip]- Answer
> Main RAW-RAG has no evidence-token cap or head–tail clipping after turn expansion, with full inputs retried verbatim on overflow and exhaustion scored as generation failure. SimpleMem and Memora use a 100,000-token prefix-kept cap without a truncation marker, while Full-context budgets 128,000 tokens with 4,096 output tokens plus a 256-token margin and head–tail clipping with a marker. The two 5k interventions budget only formatted evidence display under 5,000 o200k_base tokens using prefix-only versus expansion-aware rules, with coverage defined as mean sufficiency and utilization as sufficient-set accuracy. See [[wiki/14-context-length-policies|Context-Length Policies]].

### Q14. How is the MEME complete-store diagnostic packed from annotated source sessions?

> [!tip]- Answer
> Both raw-control and store conditions use the same 34 annotated source sessions with the same gold fields under a nominal 5,000-token budget plus a value-free Appendix G.12 task policy. A gold-informed selector ranks stored objects by phrase-hit and query-word overlap with no retrieval-similarity term, keeping only provenance-eligible objects with normalized duplicates removed. Packing reserves policy tokens first, keeps ordinary block prefixes with skip-and-continue, treats RAG chunks as indivisible source-ordered units, and reuses byte-identical inputs with GPT-4o-mini for changed inputs. See [[wiki/15-annotated-source-sessions|Annotated Source Sessions and Complete-Store Diagnostic]].

### Q15. What statistical procedures support the coverage, utilization, and complete-store contrasts?

> [!tip]- Answer
> All intervals and tests use paired resampling respecting benchmark structure: source-stratified question resampling for MemoryAgentBench and whole-episode resampling for MEME over 50,000 replicates. Coverage uses Cochran's Q followed by exact paired McNemar tests, while utilization uses centered max-range bootstrap and two-sided bootstrap sign tests due to system-specific denominators. Holm adjustment covers 21 pairwise comparisons per benchmark–metric family, with complete-store contrasts using 20,000 episode replicates without multiplicity correction. See [[wiki/16-statistical-inference-procedures|Statistical Inference Procedures (C.6)]].

### Q16. What data, task, and workflow define the PersonaMem-v2 supplementary test?

> [!tip]- Answer
> PersonaMem-v2 uses 5,000 multiple-choice questions over 32k chat histories across nine scenarios including consultation, email, translation, writing, knowledge query, social media, and chat. The task is to select which response fits the user's preferences and circumstances from past interactions, with system-role personas excluded and option order fixed across runs. Each experiment separates ingesting history, retrieving evidence, generating an answer, and scoring, with question-date filtering where supported and accuracy as exact letter agreement. See [[wiki/17-personamem-v2-data-tasks|PersonaMem-v2 Data and Tasks]].

### Q17. How do MemMachine, Mem0, Memora, and Full-context retrieve and read out evidence, and how is scoring weighted?

> [!tip]- Answer
> MemMachine 0.3.4 keeps episodes, summaries, and semantic features in separate top-20 sections with date-filtered episodic but unfiltered undated semantic evidence. Classic Mem0 extracts facts with per-identity top-20 search under an ADD/NONE-only policy, while Memora uses a prompted-policy retriever with at most five steps, BM25 hybrid search, and top-20 output under a 100,000-token cap. Scoring averages over 1,540 LoCoMo questions, 500 LongMemEval examples, six-task macro-average for MEME, and question-weighted accuracy for PersonaMem-v2. See [[wiki/18-retrieval-and-readout|Retrieval and Readout]].

### Q18. What retrieval misconfigurations made prior RAG baselines look weak?

> [!tip]- Answer
> Mem0 searched 128–8,192-token chunks but always used top-k of 1–2 with embedding similarity only, retrieving at most two locations. Nemori's RAG-4096 bundled too much dialogue per chunk while Memobase used 500-token chunks with k=1, and RecMem, Memora, and BEAM/LIGHT used k of 2–5 or five pairs, limiting dispersed-evidence coverage. The distinct remaining control is therefore cross-encoder reranking over a larger candidate pool under matched budgets and joint chunk-size and depth controls. See [[wiki/19-work-locator-rag-configuration|Work and Locator Reported RAG Configuration]].

### Q19. What do the atomic-fact, summary, graph-link, and minimal-answer prompt templates specify?

> [!tip]- Answer
> Atomic-fact extraction allows at most 6 facts under 28 words each with quotes under 12 words and at most 5 entity names, preserving names, dates, order, and serial numbers exactly. Raw-summary extraction outputs summary, key events, entities, time order, and conflicts, while graph links are allowed only for multi-hop-useful relations and the LoCoMo judge grades CORRECT/WRONG with three judgments per answer. The minimal-answer condition preserves the seven-step CoT and extraction but replaces the final-answer rule with shortest-span-only output plus three small wording changes. See [[wiki/20-extract-explicit-atomic-facts|Extract Explicit Atomic Facts from the Source Memory Chunk]] and [[wiki/21-minimal-answer-cot-variant|Minimal-answer CoT Variant — The Minimal-answer Condition]].

### Q20. Evaluation: A team building a long-term dialogue assistant must choose between naive RAW-RAG and a complex mutating memory store — what should you recommend they verify first about dependency and deletion handling?

> [!tip]- Answer
> Recommend starting from RAW-RAG as the mandatory baseline and requiring any complex store to beat it under matched embeddings, depth, reranking, and budget before justifying mutation or graph overhead. First verify cascade, invalidation, deletion, and tracking behavior using the MEME sufficiency rules: history values plus order for tracking, explicit deletion events for deletion, and fully linked causal chains of new value plus dependency rule plus upstream state for cascades. Only adopt the complex store if complete-store and cap-removal diagnostics prove it preserves those paths closer to the raw-evidence ceiling within offline-conversation scope. See [[wiki/22-task-schema-target-entities|Task Schema, Sufficiency Rules and Complete-Store Policy]].
