> [[index|Wiki]] | [[summary|Summary]]
# LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate for Paragraph-Level Argument Mining — Digest
## 1. [[wiki/01-llm-instruct-overview|LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate]]
**In one sentence:** LLM-INSTRUCT won the UZH Shared Task at ArgMining 2026 on paragraph-level argument mining in UN and UNESCO resolutions by framing the task as constrained structured prediction — narrowing the 141-tag space with metadata-aware dense retrieval, constrained decoding with per-dimension caps, selective three-agent debate, and schema validation — using only open-weight models up to 8B parameters.
## Key points
- System frames paragraph-level argument mining (preambular vs. operative classification, subset of 141 tags, directed relations) as constrained structured prediction under a strict JSON schema using only open-weight models up to 8B parameters.
- Pipeline narrows the candidate tag space with metadata-aware dense retrieval, reuses organizer-provided metadata in retrieval and per-dimension caps, projects decoding back to the retrieved set, and validates the submission schema.
- Final leaderboard run has three prediction stages (type, tag, relation) followed by a submission-safety layer; only uncertain cases escalate to a three-agent debate branch whose output is projected back onto the same admissible label set.
- Ranked 1st overall on the official leaderboard, with 1st in F1 and 5th in LLM-as-a-Judge.
- Development configuration search improved Task 1b Micro-F1 from 35.83% to 40.08% while keeping the internal Task 2 score at 4.421.
- Main lesson stated verbatim: "reducing the decision space before generation improves both accuracy and submission robustness."
- Main failure mode of early runs identified as cross-dimension over-prediction.
## 2. [[wiki/02-type-stage-triggers|Type-Stage Heuristic Triggers (Table 1)]]
**In one sentence:** A rule-based type heuristic classifies paragraphs as operative only when they match explicit numbered-clause patterns or operative cue phrases and otherwise defaults to preambular, reducing early variance before tag retrieval and debate.
## Key points
- The final configuration keeps a rule-based type step because the heuristic "was more stable than a pure LLM-based alternative".
- Paragraphs are classified as operative when they match explicit numbered clause patterns or operative cue phrases, and otherwise default to preambular.
- French preambular cues such as "Considérant ...", "Reconnaissant ...", "Rappelant ..." predict preambular type.
- French operative cues such as "Demande ...", "Souligne ...", "Attire ...", "Proclame ..." predict operative type.
- English compound cues such as "Calls upon ...", "Takes note ..." predict operative type.
- Numbering patterns such as "1.", "2)", "(3)" at paragraph start predict operative type.
- The fallback rule is "no cue matched" → preambular, which "reduces variance early in the pipeline and avoids propagating unstable type decisions to later stages".
## 3. [[wiki/03-tag-retrieval-decoding|Tag Retrieval, Closed-Set Decoding, Relations, and Experimental Setup]]
**In one sentence:** The system retrieves a closed set of tag candidates with metadata-aware dense retrieval and capped decoding, generates sparse relation candidates filtered by confidence, guards validity with schema/JSON safety, and evaluates this constraint-aware pipeline on UN/UNESCO data with open-weight ≤8B models to reach rank 1.
## Key points
- Prototype text `pt` and paragraph text are both embedded with `intfloat/e5-base-v2` and matched by cosine similarity for dense top-k tag retrieval.
- Retrieval is metadata-aware because dimension and category information is placed inside the prototype text before final tag generation, and the LLM selects only from the retrieved closed set instead of the full 141-tag inventory.
- Final tag decoding applies a global cap of 5 tags per paragraph and a per-dimension cap of 2 tags to limit redundancy and suppress cross-dimension over-prediction.
- Relation prediction avoids exhaustive all-pairs scoring by forming, for each source paragraph, all targets within a locality window of one paragraph plus the top six embedding-similar targets in the same prediction instance.
- Qwen3-8B scores each relation candidate with only the four official labels or a no-edge option, keeping pairs with confidence at least 0.40 and at most five outgoing edges per source ranked by confidence.
- Submission safety normalizes schema variants at ingestion, validates required keys before export, enforces the official relation label set, checks paragraph-index consistency, and retries malformed-JSON repair up to three times because format-violating submissions receive no official score.
- The task uses 2,695 UN resolutions from the UN-RES corpus associated with SpiritRAG plus a held-out UNESCO evaluation split, with French texts plus organizer-provided English translations, reading English whenever available and falling back to French.
- Official ranking averages an automated F1 metric and an LLM-as-a-Judge score, but because exact official scores were not released the paper reports rank positions, with LLM-INSTRUCT ranked 1st overall.
## 4. [[wiki/04-results-ablations|Results: Leaderboard, Development Trajectory, and Component Diagnostics]]
**In one sentence:** Early recall-oriented runs raised coarse paragraph-type scores but collapsed Task 1b through over-prediction, and the final run fixed this with metadata-aware retrieval, retrieved examples, per-dimension caps, and closed-set validation — with metadata-aware prototypes (−7.74 F1 without them) and retrieved examples (−5.17 F1 without them) as the strongest components.
## Key points
- LLM-INSTRUCT-2 was the first submission and corresponds to the earlier Phase2-style run (Table 5 context).
- Early recall-oriented configurations raised coarse paragraph-type scores but harmed Task 1b badly via over-prediction from loose tag selection creating many cross-dimension false positives.
- The final run corrected over-prediction by combining metadata-aware retrieval before generation, retrieved examples in the tag prompt, per-dimension caps during selection, and strict closed-set validation after decoding.
- Subset ablations use the same stratified 12-document subset and fast decoding setting and must be read as relative component evidence, not absolute final-system scores (Table 6).
- Replacing Dimension | Category | CODE prototypes with CODE-only text reduces subset Task 1b F1 by 7.74 points — the strongest component effect.
- Removing retrieved examples lowers recall from 22.76% to 16.68% and F1 by 5.17 points, showing they supply paragraph-level usage context.
- Closed-set filtering has little effect on subset F1 but is retained for schema safety: disabling it introduced 8 official tags outside the retrieved candidate set and 5 invalid raw tags; per-dimension caps are a smaller regularizer (full-corpus F1 40.26% → 39.84%, FPs 3,529 → 3,575 when removed).
- Sparse-label recognition remains unsolved: tags with >20 references reach 42.43% F1 (57.22% precision, 33.71% recall), but 6–20 references drop to 16.61% F1 and ≤5 references to only 2.51% F1, with broad dimensions (Policy theme 623 FP, Teachers 547 FP) dominating false positives.
## 5. [[wiki/05-limitations-references|Limitations and References]]
**In one sentence:** The authors acknowledge three main limitations — an immature threshold-sensitive relation stage, non-factorial subset-based diagnostics, and an English-translation-defaulted path — followed by the paper's reference list.
## Key points
- The work states three main limitations in Section 5.2.
- The relation stage is described as less mature than the tag stage.
- The relation stage remains sensitive to candidate generation and confidence thresholds.
- Component diagnostics are not a full factorial ablation.
- Several toggles were evaluated on a stratified subset under a faster decoding setting.
- Diagnostics should therefore be interpreted as relative component evidence rather than absolute final-system scores.
- The default path prioritizes English translations when available, so future French-only cross-lingual analysis would be valuable.
## The argument in five moves
1. Frame paragraph-level argument mining in UN/UNESCO resolutions as constrained structured prediction under a strict JSON schema with open-weight ≤8B models.
2. Stabilize the pipeline entry with a rule-based preambular-vs-operative heuristic that defaults to preambular absent operative cues.
3. Narrow the 141-tag decision space before generation via metadata-aware dense retrieval, closed-set LLM selection, global and per-dimension caps, and selective debate projected back to the admissible set.
4. Control relation-graph density with sparse locality-plus-similarity candidates, confidence filtering, and a schema/JSON submission-safety layer.
5. Show early recall-oriented runs fail via cross-dimension over-prediction, diagnostics confirm metadata-aware prototypes and retrieved examples drive gains, sparse labels remain unsolved, and relation-stage maturity, subset diagnostics, and English-default path bound the claims.
