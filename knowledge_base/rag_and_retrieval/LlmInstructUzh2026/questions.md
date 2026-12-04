---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate for Paragraph-Level Argument Mining

### Q1. What task does LLM-INSTRUCT solve and what is its central design claim?
> [!tip]- Answer
> > LLM-INSTRUCT tackles paragraph-level argument mining in UN and UNESCO resolutions: preambular vs. operative classification, a subset of 141 thematic tags, and directed relations under a strict JSON schema using only open-weight models up to 8B parameters. Its central claim is that the benchmark is a constrained prediction task, so the system narrows the admissible output space before generation rather than searching the full inventory. The stated lesson is that reducing the decision space before generation improves both accuracy and submission robustness. See [[wiki/01-llm-instruct-overview|Overview]].

### Q2. How is the final leaderboard pipeline organized and how did it rank?
> [!tip]- Answer
> > The final run has three prediction stages — deterministic type heuristic, tag retrieval plus LLM selection, and relation scoring — followed by a submission-safety layer, with only uncertain cases escalated to a three-agent debate branch projected back onto the same admissible set. Organizer metadata is reused in retrieval prototypes and per-dimension caps, and decoding is projected to the retrieved closed set before schema validation. It ranked 1st overall on the official leaderboard (1st in F1, 5th in LLM-as-a-Judge), with development search improving Task 1b Micro-F1 from 35.83% to 40.08%. See [[wiki/01-llm-instruct-overview|Overview]].

### Q3. What is the type-stage decision rule and why keep it rule-based?
> [!tip]- Answer
> > Paragraphs are classified as operative only when they match explicit numbered-clause patterns or operative cue phrases, and otherwise default to preambular. The final configuration keeps this step rule-based because the heuristic was more stable than a pure LLM-based alternative. This reduces variance early and avoids propagating unstable type decisions to tag retrieval and debate. See [[wiki/02-type-stage-triggers|Type-stage triggers]].

### Q4. Which cue patterns predict preambular vs. operative type?
> [!tip]- Answer
> > French preambular openers such as Considérant, Reconnaissant, and Rappelant predict preambular type. French operative openers such as Demande, Souligne, Attire, and Proclame, English compound cues such as Calls upon and Takes note, and leading numbering patterns like 1., 2), or (3) predict operative type. Anything with no cue matched falls back to preambular. See [[wiki/02-type-stage-triggers|Type-stage triggers]].

### Q5. How does metadata-aware dense retrieval and closed-set tag decoding work?
> [!tip]- Answer
> > Each tag prototype is textualized as Dimension ∥ Category ∥ CODE and both prototypes and paragraph text are embedded with intfloat/e5-base-v2 for cosine top-k retrieval (k=40), making retrieval metadata-aware before generation. The Qwen3-8B generator then selects only from the retrieved closed set instead of the full 141-tag inventory, aided by up to three retrieved examples above 0.70 similarity. Final decoding applies a global cap of 5 tags per paragraph and a per-dimension cap of 2 tags to suppress cross-dimension over-prediction. See [[wiki/03-tag-retrieval-decoding|Tag retrieval and decoding]].

### Q6. How does the relation stage control graph density?
> [!tip]- Answer
> > For each source paragraph the system forms sparse candidates from all targets within a locality window of one paragraph plus the top six embedding-similar targets in the same instance, avoiding exhaustive all-pairs scoring. Qwen3-8B scores each pair with only the four official labels — supporting, complemental, modifying, contradictive — or a no-edge option. It keeps pairs with confidence at least 0.40 and at most five outgoing edges per source ranked by confidence. See [[wiki/03-tag-retrieval-decoding|Tag retrieval and decoding]].

### Q7. What does the submission-safety layer enforce and what data and models does the setup use?
> [!tip]- Answer
> > Submission safety normalizes schema variants at ingestion, validates required keys, enforces the official relation label set, checks paragraph-index consistency, and retries malformed-JSON repair up to three times, since format-violating submissions receive no score. The task draws on 2,695 UN resolutions from the UN-RES corpus associated with SpiritRAG plus a held-out UNESCO split, reading organizer-provided English when available and falling back to French. The final system uses Qwen3-8B in 4-bit mode with intfloat/e5-base-v2 embeddings under the ≤8B open-weight constraint. See [[wiki/03-tag-retrieval-decoding|Tag retrieval and decoding]].

### Q8. Why did early recall-oriented runs fail and what fixed them?
> [!tip]- Answer
> > Early recall-oriented configurations raised coarse paragraph-type scores but collapsed Task 1b because loose tag selection created many cross-dimension false positives. The final run fixed this by combining metadata-aware retrieval before generation, retrieved examples in the tag prompt, per-dimension caps during selection, and strict closed-set validation after decoding. Debate is triggered only for uncertain paragraphs — low top-1 tag margin, heuristic-generator type disagreement, or strong cross-dimension candidate overlap — and never expands the admissible set. See [[wiki/04-results-ablations|Results and ablations]].

### Q9. Which components matter most in diagnostics and what remains unsolved?
> [!tip]- Answer
> > On the stratified 12-document subset under fast decoding, replacing Dimension | Category | CODE prototypes with CODE-only text drops Task 1b F1 by 7.74 points, and removing retrieved examples drops recall from 22.76% to 16.68% and F1 by 5.17 points. Closed-set filtering barely changes subset F1 but is retained as a reliability guard after disabling it introduced 8 out-of-candidate official tags and 5 invalid raw tags, while removing per-dimension caps raised full-corpus false positives from 3,529 to 3,575. Sparse-label recognition remains unsolved: F1 is 42.43% for tags with >20 references but only 16.61% for 6–20 references and 2.51% for ≤5 references, with broad dimensions like Policy theme and Teachers dominating false positives. See [[wiki/04-results-ablations|Results and ablations]].

### Q10. (Evaluation) Would you recommend deploying this constraint-first pipeline with its relation stage and English-default path as is?
> [!tip]- Answer
> > Recommend the constraint-first tag pipeline — metadata-aware retrieval, closed-set projection, per-dimension caps, and schema validation — because diagnostics show it curbs over-prediction and protects submissions from zero-score format errors. Do not deploy the relation stage and language path unchanged, since the authors flag the relation stage as less mature and threshold-sensitive and the default path as English-first without French-only analysis. Require threshold recalibration on target data and a French-only check before production use. See [[wiki/05-limitations-references|Limitations and references]].
