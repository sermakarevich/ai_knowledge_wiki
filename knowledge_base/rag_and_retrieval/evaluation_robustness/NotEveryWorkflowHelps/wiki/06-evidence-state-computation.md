[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Coordinate Computation Aggregation Evidence Executor SNR0
**In one sentence:** This appendix chunk fixes cost/leakage accounting, the canonical action registry and its execution/parsing/budget rules, the frozen-executor state-teacher and recommendation prompts plus clustering/synthesis protocol, and the frozen policy-tree thresholds and evaluated workflows.
## Key points
- State-extraction overhead for Qwen3-8B adds no retrieval calls or generated tokens to Eq. 10, using about 1,360 encoder tokens, 6.1 ms encoder time, and 3.6 ms closed-book pass time.
- The 9.7 ms overhead equals 1.18 decoded-token equivalents at 8.2 ms/token (about 0.12% of the generation budget); charging it to _C_ gives frozen/RL costs of 0.587/0.647 and savings against CW-GRPO of 31.3%/24.3%.
- Encoder distillation costs 0.2 GPU-hours within the 27.8 GPU-hour offline total; for GPT-5.4 the diagnostic request and its generated token enter API resource totals in Appendix C.8.1.
- The canonical registry fixes RETRIEVE, REWRITE, RERANK, COMPRESS, DECOMPOSE, VERIFY, ABSTAIN, and ANSWER with fixed inputs, returns, and termination flags; unregistered, malformed, or masked-out calls return a structured error without changing evidence or workflow state but are still charged.
- The five nonterminal operators use the frozen executor at temperature 0 and top-_p_ = 1 with maximum outputs of 64, 64, 256, 128, and 128 tokens for REWRITE, RERANK, COMPRESS, DECOMPOSE, and VERIFY respectively; ABSTAIN accounts for 0.8% of terminal decisions macro-averaged over NQ, HotpotQA, and 2WikiMultiHopQA and 3.1% on MedHop.
- Execution charges each executor response as one interaction toward 1,024 generated tokens, counts backend-invoking retrievals including empty/failed searches, allows one immediate corrected call after an error, and scores only the answer string of a valid ANSWER while a second consecutive error, budget exhaustion without valid terminal call, or ABSTAIN yields empty prediction and zero EM/F1.
- State-teacher scores use first-position Yes/No logits renormalized without decoding, with swapping pair order changing the score by less than 0.01 on the held-out calibration slice; discovery uses the frozen Qwen3-8B checkpoint at temperature 0 with 512-token recommendation and 1,024-token synthesis maxima, frozen-E5 embedding of only the recommendation string, and spherical _k_-means with _k_-means++ initialization, 20 restarts, and default _|W|_ = 5.
- Frozen policy-tree thresholds are (_t_0, _t_1, _t_2, _t_3) = (0.5867, 0.4218, 0.2386, 0.6179) and (_t_4, _t_5, _t_6) = (0.1937, 0.5463, 0.5629), with regions _R_1 and _R_4 having no certified assignment and covering 24.3% of three-benchmark test queries.
---
## Cost and leakage controls
**Covers:** Appendix cost/leakage paragraph, p. 17

- Verbatim accounting claim: "For Qwen3-8B, state extraction adds neither retrieval calls nor generated tokens to Eq. 10."
- Configuration: "about 1,360 encoder tokens, 6.1 ms for the encoder, and 3.6 ms for the closed-book pass."
- "Executor input counts include the complete confidence prompt; compact-encoder tokens are reported separately."
- "The 9.7 ms overhead corresponds to 1.18 decoded-token equivalents at 8.2 ms/token, or about 0.12% of the generation budget."
- "Charging this overhead to _C_ gives frozen/RL costs of 0.587/0.647 and savings against CW-GRPO of 31.3%/24.3%."
- "These timing coefficients apply to Qwen3-8B. For GPT-5.4, the diagnostic request and its generated token enter the API resource totals in Appendix C.8.1."
- "Encoder distillation costs 0.2 GPU-hours, included in the 27.8 GPU-hour offline total."
- Leakage controls, verbatim: "Prompts, passage ordering, encoder weights, and score transformations are fixed before paired verification. Tree thresholds use only the growing fold; the extractor is fitted on neither certification nor test examples."
- "Every method ablation receives and is charged for the same diagnostic probe, including ablations whose routers cannot observe _e_0; other baselines do not run this additional diagnostic."

The chunk opens with the following garbled state/score lines, reproduced verbatim without interpretation:

> SNR0 Retriever scores Relevance percentile Yes No
> Cov0 Distilled encoder Coverage head Yes No
> Con0 Distilled encoder Relevance-weighted max Yes No
> Conf 0 Executor, closed book Yes probability No Yes

## Action registry and Discover protocol
**Covers:** Appendix A.2, action contracts and execution, p. 17

- "Discover converts complete bare-protocol traces into de-instantiated workflow advice, clusters only that advice, and synthesizes candidates from a fixed action registry."
- "Question provenance, outcomes, and evidence states are excluded from clustering and routing keys."
- "Canonical names, inputs, returned fields, and termination flags are fixed before trace collection (Table 4)."
- "Assembly copies selected definitions verbatim and retains the generated guidance."
- "An unregistered, malformed, or masked-out call returns a structured error without changing the evidence or workflow state; its interaction and generated tokens are still charged."
- "RETRIEVE performs deterministic top-3 E5/FAISS search and deduplicates passage identifiers."

Table 4: **Canonical action registry used by all methods** (as given in chunk):

| Action | Required input | Environment return | Terminal |
|---|---|---|---|
| RETRIEVE | Search query | Ranked passages and retrieval scores | No |
| REWRITE | Current question and evidence | Rewritten search query | No |
| RERANK | Question and candidate passages | Reordered passage identifiers | No |
| COMPRESS | Selected passages | Evidence-preserving compressed text | No |
| DECOMPOSE | Question and resolved relations | Ordered subquestions | No |
| VERIFY | Candidate claim and evidence | Supported/unsupported judgment with cited passages | No |
| ABSTAIN | Current evidence and reason | Unanswerable decision with reason | Yes |
| ANSWER | Final answer and supporting evidence | Submitted answer | Yes |

- "The other five nonterminal operators use the current frozen executor at temperature 0 and top-_p_ = 1, with maximum outputs of 64, 64, 256, 128, and 128 tokens for REWRITE, RERANK, COMPRESS, DECOMPOSE, and VERIFY, respectively."
- "These outputs enter _N_gen_."
- "ABSTAIN terminates when evidence is insufficient and no remaining operation has positive estimated value. It accounts for 0.8% of terminal decisions across NQ, HotpotQA, and 2WikiMultiHopQA (macro-average), and 3.1% on MedHop."

## Operator instructions and outputs
**Covers:** Appendix A.2, operator prompts, pp. 17–18

- "RETRIEVE executes the deterministic search contract; ANSWER and ABSTAIN use the terminal fields of the main executor prompt and make no auxiliary model call."
- "Each of the other five operators receives the following common prefix, its action-specific instruction below, and its input JSON with passage IDs resolved to numbered text:"

![Operator common prefix](images/source-p18-1.png)

Action-specific instructions (verbatim):

| Action | Action-specific instruction |
|---|---|
| REWRITE | Return string query: target the missing relation, preserve resolved entities; retain the question if no gap is identifiable. |
| RERANK | Return array passage ids: rank every input ID once by direct, temporally compatible support; preserve input order for ties. |
| COMPRESS | Return string text with inline source IDs and array passage ids. Keep relevant claims, qualifiers, and conflicts; do not merge incompatible claims or add facts. |
| DECOMPOSE | Return string array subquestions: at most three ordered unresolved relations, without invented bridge answers; use an empty array when none remain. |
| VERIFY | Return Boolean supported and array passage ids citing the judgment's evidence. Require direct support for every claim qualifier; missing evidence or unresolved conflict means false. |

## Parsing, retries, and budget accounting
**Covers:** Appendix A.2, parsing/budget rules, pp. 18–19

- "Parse one JSON object after trimming whitespace. Reject duplicate keys, extra text, missing/extra fields, incorrect types, unknown passage IDs, and unavailable actions; validate operator outputs likewise, including rerank permutations and the three-subquestion limit."
- "Errors leave evidence unchanged."
- "Each executor response consumes one interaction; its tokens and any auxiliary operator output count toward 1,024 generated tokens."
- "Operator output limits are clipped to the remaining budget."
- "Retrieval counts when the backend is invoked, including empty/failed searches; the initial probe counts one retrieval and no executor interaction."
- "Errors return error, message, and retry allowed."
- "Allow one immediate corrected call within remaining budgets, charging another interaction and its tokens; use no hidden repairs or backend retries."
- "A second consecutive error, budget exhaustion without a valid terminal call, or ABSTAIN yields an empty prediction and zero EM/F1."
- "For a valid ANSWER, score only its answer string using the existing normalization and aliases."
- "Environment error messages count as subsequent input tokens, not _N_gen_."

## State-teacher prompts
**Covers:** Appendix A.2, state-teacher prompts, p. 19

- "The frozen executor receives the question and numbered passages for coverage, or the question and one passage pair for contradiction:"

![Coverage state-teacher prompt](images/source-p19-1.png)

![Contradiction state-teacher prompt](images/source-p19-2.png)

- "Both prompts use first-position Yes/No logits renormalized without decoding."
- "Coverage passages follow retrieval rank; contradiction pairs follow increasing rank."
- "Swapping pair order changes the score by less than 0.01 on the held-out calibration slice."

## Recommendations, clustering, and synthesis
**Covers:** Appendix A.2, recommendations and clustering/synthesis, pp. 19–20

- "The frozen Qwen3-8B checkpoint used by the executor also produces discovery recommendations and synthesizes workflows."
- "It receives each complete trace, reference answer, and evaluation feedback under the following instruction."
- "Decoding uses temperature 0, with maxima of 512 tokens for recommendations and 1,024 for cluster synthesis."
- "Verify uses this same frozen 8B checkpoint."

![Discovery recommendation instruction](images/source-p19-3.png)

![Trajectory-recommendation continuation](images/source-p20-1.png)

- "The trajectory-recommendation JSON schema is a JSON object with exactly two required fields: recommendation, a nonempty string, and mentioned actions, a nonempty array of unique canonical action-name strings."
- "Each action must belong to retrieve, rewrite, rerank, compress, decompose, verify, answer, or abstain."
- "Null values, additional fields, and duplicate keys are rejected; only recommendation enters the embedding model."
- "We embed only the recommendation string using frozen E5, _ℓ_2-normalize it, and run spherical _k_-means with _k_-means++ initialization and 20 restarts."
- "The default _|W|_ = 5 is fixed before verification."
- "Inputs exclude the question, outcome, dataset and trace identifiers, reference answer, mentioned-action field, and evidence state."
- "The strategy JSON schema is a JSON object with required fields actions and strategy."
- "actions is a nonempty array of objects, each containing exactly name, when-to-use, and how-to-apply, all nonempty strings."
- "Names must be unique canonical registry actions and include both answer and abstain."
- "strategy is a nonempty workflow-level guidance string."
- "All fields are required, nulls are invalid, and additional properties are disallowed at both object levels."
- "Workflow IDs are assigned externally and are not generated fields; the deterministic formatter reads actions[*].name for registry selection, actions[*].when-to-use and actions[*].how-to-apply for local guidance, and strategy for the <strategy> block."
- "Selected operations retain canonical registry order; their original signatures and descriptions precede the two guidance fields."
- "The workflow-level block follows the registry. The formatter escapes delimiter characters, preserves guidance text, and introduces neither demonstrations nor routing-state values."
- "Table 5 records the evaluated candidates. Each workflow exposes only its selected registry entries; its guidance does not impose a mandatory action sequence."
- "Their post-hoc labels describe targeted deficiencies and observed operations, and are neither discovery inputs nor router classes."

## Policy-tree regions and evaluated workflows
**Covers:** Appendix A.3, Tables 5–6, p. 20

- "Table 6 gives all eight paths. At each node, _≤_ takes the left branch and _>_ the right."
- Reported frozen thresholds: "(_t_0, _t_1, _t_2, _t_3) = (0.5867, 0.4218, 0.2386, 0.6179), (_t_4, _t_5, _t_6) = (0.1937, 0.5463, 0.5629)."
- "Regions _R_1 and _R_4 have no certified assignment and cover 24.3% of the three-benchmark test queries."
- "These test shares differ from certification-fold pair counts."

![Policy-tree region definitions](images/source-p20-2.png)

Table 5: **Five evaluated workflows** (as given in the readable portion of the chunk):

| ID | Post-hoc label | Region(s) | Selected actions; deployed guidance and strategy |
|---|---|---|---|
| W01 | Query repair | _R_3 | rewrite, retrieve, verify, answer, abstain. Rewrite only for a missing or obscured relation while preserving resolved entities; retrieve the revised gap; verify direct support; answer when all relations are supported, otherwise abstain. Repair one mismatch between the query and evidence and stop at support or an unrecoverable gap. |
| W02 | Multi-hop composition | _R_5 | decompose, retrieve, verify, answer, abstain. Decompose at most three unresolved hops; retrieve each missing relation conditioned on its verified bridge entity; propagate only verified hops; answer from the completed chain or abstain at the first unrecoverable hop. |
| W03 | Evidence denoising | _R_6 | rerank, compress, verify, answer, abstain. Prefer direct relational support to topical overlap; retain only answer-bearing claims, qualifiers, and source IDs; verify the retained claim; answer without reintroducing discarded content, or abstain if filtering removes sufficient support. |
| W04 | Contradiction resolution | _R_2, _R_7 | verify, rerank, retrieve, answer, abstain. Localize the disputed proposition; rank evidence by directness, authority [chunk truncates here]. |

