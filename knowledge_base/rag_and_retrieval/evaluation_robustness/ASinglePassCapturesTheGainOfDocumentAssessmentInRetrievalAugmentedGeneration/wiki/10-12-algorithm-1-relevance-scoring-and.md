[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Algorithm 1 Relevance Scoring and Fixed-Budget Selection
**In one sentence:** Algorithm 1 scores every candidate document for relevance, ranks them by score (ties by input order), keeps the top-k, and answers from only that set, with the chunk's appendices detailing the exact model calls, budget results, sampling/voting controls, role-score formula, and single-pass ranker baselines.
## Key points
- Algorithm 1 takes question q, ordered documents D, and budget k; it computes si for each di, ranks by decreasing si breaking ties by input order, sets D' to the first min(k,|D|), and returns ANSWER(q, D').
- Only score fields enter selection; assessment outputs are JSON objects, and the relevance evidence field serves as the claim summary of the role recipe without a separate extraction call.
- Each Mistral call supplies a system instruction and a user message through the checkpoint's chat template stating the question, the passage(s), and ending with a one-line request for the output.
- Document budget (Table 8): on RAMDocs with Mistral-7B the gain is largest at three documents, and no ten-document RAMDocs condition is reported because 238 pools exceed five documents but only seven exceed ten.
- Averaged over runs, three sampled judgments differ from one judgment of the same instruction by −1.1 to +0.6 points in every setting; answer voting stays 0.3 to 0.7 points below NF on average.
- Role score is 0.5ri + 0.3ui + 0.2ci where ci = clip((ri+ui)/2 + ai, 0, 5), with adjustments converted to integers, clipped to [−2, 2], and zero for candidates without an adjustment.
- With Qwen3-8B on CONFLICTS at three documents, every recipe that reassesses documents improves on NF by 11.8 to 13.5 points with paired intervals above zero.
---
## Algorithm 1: relevance scoring and fixed-budget selection
**Covers:** Algorithm 1 block (lines 4–16 of chunk)

Verbatim procedure:

> Require: Question q, ordered documents D, budget k
> 1: for each di in D do
> 2:   si ← RELEVANCE SCORE(q, di)
> 3: end for
> 4: Rank documents by decreasing si, breaking ties by input order
> 5: D' ← the first min(k, |D|) ranked documents
> 6: a ← ANSWER(q, D')
> 7: return a

## Model calls and instructions (Table 7)
**Covers:** Instructions; Table 7

| Call | Input and output | Instruction content |
|---|---|---|
| Answer | Question and selected passages; a short answer | Answer from the provided documents only, with a name, number, date, or short phrase and no explanation. Two short lists illustrate acceptable and unacceptable answer forms. |
| Relevance | Question and one passage; score, evidence, rationale | Judge whether the passage offers evidence that can directly help answer the question, considering the question's entities and relations and separating real evidence from shared keywords. Levels run from 5, direct support, through strong/partial/indirect support, keyword overlap only, tangential relation, to 0 for irrelevant. |
| Quality | Question and one passage; score and rationale | Judge how useful the passage is for answering the question on the same six levels as the relevance instruction. |
| Consistency | Question, one passage, and evidence of the other passages; score and two assessments | Judge whether the passage is internally coherent, agrees with most other passages, and makes specific claims, from 5 for full consistency to 0 for contradiction. |
| Conflict | Question and the evidence of all passages with relevance scores; conflict flag, conflicting pairs, majority position, adjustments | Identify contradictory answers and outdated information, and assign every passage an adjustment from −2 to +2 that rewards support from the majority and recent information. |
| Listwise ranking | Question and all numbered passages; a ranking | The single-window instruction of RankGPT (Sun et al., 2023), which asks for passage identifiers in descending relevance. |

Table 7 caption in chunk: "Model calls used by the assessment recipes, with their inputs, outputs, and instruction content."

## Document budget (Table 8)
**Covers:** Appendix C, Document budget

| Benchmark | Model | k | NF | RelScore | Δ |
|---|---|---|---|---|---|
| CONFLICTS | Mistral-7B | 3 | 56.1 | 63.7 | +7.6 |
|  |  | 5 | 65.8 | 63.7 | −2.1 |
|  |  | 10 | 69.2 | 70.5 | +1.3 |
|  | Llama-3.1-70B | 3 | 59.9 | 71.3 | +11.4 |
|  |  | 5 | 69.6 | 76.4 | +6.8 |
|  |  | 10 | 74.7 | 76.8 | +2.1 |
|  | Qwen3-8B | 3 | 58.6 | 72.2 | +13.5 |
|  |  | 5 | 70.0 | 73.8 | +3.8 |
| RAMDocs | Mistral-7B | 3 | 16.4 | 19.2 | +2.8 |
|  |  | 5 | 18.2 | 20.6 | +2.4 |
|  | Llama-3.1-70B | 3 | 20.2 | 21.4 | +1.2 |
|  |  | 5 | 21.6 | 22.8 | +1.2 |

Table 8 caption in chunk: "Answer-match accuracy (%) of relevance scoring and NF for every measured document budget k, with differences in points."

Chrome note in chunk: "On RAMDocs, the gain with Mistral-7B is also largest at three documents."

## Repeated runs, voting, and controls
**Covers:** Appendix C, Repeated runs; Answer context and voting; Controls with Qwen3-8B

- Tables 9 and 10 summarize the three runs of every sampled Mistral-7B recipe beside the single runs of the greedy recipes.
- Mistral-7B comparisons and controls with Qwen3-8B and with all five models: conditions that send the same documents in the same order share one generated answer.
- RelOnce and QualityOnce keep the first of the three sampled judgments of RepeatRel and RepeatScore respectively, whereas on MuSiQue and AmbigQA QualityOnce draws its own sampled judgment.
- RepeatAnswer samples three answers at temperature 0.7 from the first three or five candidates in their initial order, matching the document budget; voting selects the most frequent normalized answer, ties follow generation order, and the returned answer is the earliest original string in the winning class.
- For CONFLICTS and RAMDocs, the answer context joins selected passages with two newlines and prefixes each with `[Document j]` for its position in the selected list; CONFLICTS adds the supplied date after the marker; NQ Open contexts of Mistral-7B and Llama-3.1-70B also include document titles; no context includes assessor scores or explanations.
- On NQ Open, one quality judgment is more accurate than RelScore in every run, and Table 12 shows the two selections reach the same accuracy in their initial order.
- With Llama-3.1-70B on NQ Open, QualityOnce reaches 42.7 and RepeatScore 42.9, and the paired interval of their difference includes zero in either order.
- Table 11 reports every recipe with Qwen3-8B on CONFLICTS with one run of each sampled recipe drawn independently of the run in Table 1; at both budgets the paired intervals of RepeatRel against RelOnce, RepeatScore against QualityOnce, RoleScore against RelScore, and RepeatAnswer against NF include zero.

## Role scores and selection/order notes
**Covers:** Role scores; Selection and order; Role-score combinations

- RoleScore lists the other candidates as `Doc j: evidence` in the consistency input and all candidates as `Doc j (relevance=r/5): evidence` in the joint conflict input, using zero-based identifiers; missing evidence is a placeholder.
- The parser accepts adjustments that carry a plus sign or name their document as `Doc j`, keeps the adjustment object even when other fields are malformed, converts adjustments to integers and clips to [−2, 2].
- Formula (5) in chunk: role score is `0.5ri + 0.3ui + 0.2ci`, where `ci = clip((ri+ui)/2 + ai, 0, 5)`.
- Table 13 recombines the RAMDocs relevance, consistency, and conflict scores at budget five without regenerating answers; precision is the relevant share of the selected set and recall is the retained share of relevant candidates averaged across questions; recall omits the three questions without a relevant candidate; every combination selects evidence of nearly the same precision and recall as relevance alone.
- Table 12 gives the accuracies behind the order comparison.

## Single-pass rankers
**Covers:** Single-pass rankers paragraph; Appendix D pilot start

- All rankers select five documents for the primary Mistral-7B answer interface.
- Cross-encoders ms-marco-MiniLM-L-12-v2 (33M parameters) and BGE-reranker-v2-m3 (568M) read the same passage text as the relevance assessor truncated to 512 tokens and send their five highest-scoring passages in score order.
- RankGPT uses Mistral-7B with greedy decoding and a 200-token output limit; its single window contains every candidate in initial order using the first 500 characters of each passage plus the date when supplied; its first five ranked passages are sent in rank order; the parser keeps the first occurrence of each valid identifier and appends omitted candidates in initial order.
- Paired effects of all rankers are listed in Table 23.
- Appendix D Score-Entropy Pilot begins: the pilot computes the six-bin relevance-score entropy within each question's candidate pool and averages it over the pilot questions; "Let A indicate entity or evidence ambiguity known from the can-" (chunk truncates here).

**Covers:** Algorithm 1 block plus Appendix C (Additional Analyses: budget, repeated runs, Qwen3-8B controls, Table 7, Table 8, role-score/selection/ranker notes) and start of Appendix D as present in chunk 10/13.
