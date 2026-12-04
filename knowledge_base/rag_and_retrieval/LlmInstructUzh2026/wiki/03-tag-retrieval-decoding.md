[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tag Retrieval, Closed-Set Decoding, Relations, and Experimental Setup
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
---
## Tag decoding tail
Where `∥` denotes string concatenation, both `pt` and the paragraph text are embedded with `intfloat/e5-base-v2` and cosine similarity is used for dense top-k retrieval. This design makes retrieval metadata-aware: dimension and category information is present inside the prototype text before final tag generation. The LLM never predicts over the full 141-tag inventory and instead selects from the retrieved closed set. In the final run, the system applies a global cap of 5 tags per paragraph and a per-dimension cap of 2 tags to limit redundancy within a single semantic region and suppress cross-dimension over-prediction.

## Relation stage
Relation prediction starts from sparse candidate generation rather than exhaustive all-pairs scoring. For each source paragraph, the candidate target set takes all targets within a locality window of one paragraph and adds the top six embedding-similar targets in the same prediction instance. The Qwen3-8B generator then scores each candidate pair using only the four official labels in Table 2 or a no-edge option, keeping pairs whose confidence is at least 0.40 and capping each source paragraph at five outgoing edges ranked by confidence. These filters control the density of the relation graph and prevent relation prediction from becoming an unbounded all-pairs generation problem. Because the held-out test release does not expose gold relation labels, the paper reports relation-output statistics rather than gold precision or recall for this stage.

| Label | Informal meaning |
| --- | --- |
| supporting | strengthens or justifies another paragraph |
| complemental | adds compatible information without conflict |
| modifying | narrows, qualifies, or conditions another paragraph |
| contradictive | conflicts with or contradicts another paragraph |

Table 2: Official relation labels in Subtask 2.

## Submission safety
The final stage focuses on submission validity: it normalizes schema variants at ingestion, validates required keys before export, enforces the official relation label set, checks paragraph-index consistency, and attempts to repair malformed JSON up to three times when necessary. Quoting the chunk: "This component is essential because submissions that violate the required format do not receive an official score."

## Experiments: data and official setting
The shared task contains two subtasks: Subtask 1 predicts paragraph type (preambular or operative) and a multi-label subset of 141 official tags, while Subtask 2 predicts paragraph-to-paragraph links and labels each directed relation as contradictive, supporting, complemental, or modifying. Official ranking averages an automated F1 metric and an LLM-as-a-Judge score. The organizers release a large unlabelled training set drawn from 2,695 UN resolutions from the UN-RES corpus associated with the SpiritRAG resource (Gao et al., 2025), together with a held-out UNESCO evaluation split. The method uses the task release as provided and does not introduce additional training labels. Texts are provided in French with English translations provided by the task organizers; the final configuration reads the English field whenever available and otherwise falls back to the original French paragraph, prioritizing English because the translations simplified "prompt design, qualitative inspection, and debugging for a non-French-speaking team." The task page also releases `evaluation_dimensions_updated.csv`, containing the official tag inventory together with dimension and category metadata, which the method uses directly in both retrieval and decoding.

## Models, evaluation protocol, and key settings
The final system complies with the task policy of using only open-weight models with at most 8B parameters: the main generator is Qwen3-8B in 4-bit inference mode, and dense retrieval uses `intfloat/e5-base-v2`. Performance is reported in two views: official leaderboard results on the test set as rank positions rather than absolute scores because exact official scores were not released, and the internal development trajectory using Task 1 scores together with a Task 2 score derived from judge-based relation assessment.

| Component | Setting |
| --- | --- |
| Generator | Qwen3-8B (4-bit) |
| Reasoning budget | 256 |
| Embeddings | intfloat/e5-base-v2 |
| Language path | English if available, else French |
| Type mode | heuristic |
| Tag retrieval | cosine top-k, k = 40 |
| Tag textualization | Dimensions \| Categories \| CODE |
| Tag decoding | threshold 0.33; max 5 tags |
| Per-dimension cap | max 2 tags per dimension |
| Relation candidates | window = 1, k = 6 |
| Relation filtering | threshold 0.40; max 5 edges/source |
| RAG examples | k = 3, minimum cosine score 0.70 |
| Debate | enabled for hard cases |
| JSON repair | max 3 retries |

Table 3: Key settings of the strongest internal configuration and the final leaderboard submission.

## Results: final rank
Table 5 gives the official leaderboard ranks, with the main empirical outcome stated as: "LLM-INSTRUCT ranked 1st overall." The table also shows the strongest competing teams and the earlier submission, LLM-Instruct-2, which corresponds to the earlier Phase2-style configuration. The paper states: "The gains appear strongest when the benchmark rewards valid structured output," and that the rank-1 outcome "supports our central claim that schema-aware control layers are useful for paragraph-level argument mining under hard output constraints."

**Covers:** Chunk 03, from tag-decoding tail ("where ∥ denotes string concatenation") through §3.4 Relation stage, §3.5 Submission safety, §4–§4.2 experiments/setup, and §4.3.1 final leaderboard rank (Tables 2–3).
