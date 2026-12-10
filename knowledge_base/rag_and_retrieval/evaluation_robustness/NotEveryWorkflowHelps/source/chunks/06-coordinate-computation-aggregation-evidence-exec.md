# Coordinate Computation Aggregation Evidence Executor SNR0

Coordinate Computation Aggregation Evidence Executor

SNR0 Retriever scores Relevance percentile Yes No
Cov0 Distilled encoder Coverage head Yes No
Con0 Distilled encoder Relevance-weighted max Yes No
Conf 0 Executor, closed book Yes probability No Yes

**Cost and leakage controls.** For Qwen3-8B, state extraction adds neither retrieval calls nor generated tokens to Eq. 10. The accounting configuration uses about 1,360 encoder tokens, 6.1 ms for the
encoder, and 3.6 ms for the closed-book pass. Executor input counts include the complete confidence
prompt; compact-encoder tokens are reported separately. The 9.7 ms overhead corresponds to 1.18
decoded-token equivalents at 8.2 ms/token, or about 0.12% of the generation budget. Charging this
overhead to _C_ gives frozen/RL costs of 0.587/0.647 and savings against CW-GRPO of 31.3%/24.3%.
These timing coefficients apply to Qwen3-8B. For GPT-5.4, the diagnostic request and its generated
token enter the API resource totals in Appendix C.8.1. Encoder distillation costs 0.2 GPU-hours,
included in the 27.8 GPU-hour offline total.

17

Under review as a conference paper at ICLR 2027

Prompts, passage ordering, encoder weights, and score transformations are fixed before paired
verification. Tree thresholds use only the growing fold; the extractor is fitted on neither certification
nor test examples. Every method ablation receives and is charged for the same diagnostic probe,
including ablations whose routers cannot observe _e_ 0; other baselines do not run this additional
diagnostic.

A.2 ACTION REGISTRY AND DISCOVER PROTOCOL

Discover converts complete bare-protocol traces into de-instantiated workflow advice, clusters only
that advice, and synthesizes candidates from a fixed action registry. Question provenance, outcomes,
and evidence states are excluded from clustering and routing keys.

**Action contracts and execution.** Canonical names, inputs, returned fields, and termination flags
are fixed before trace collection (Table 4). Assembly copies selected definitions verbatim and retains
the generated guidance. An unregistered, malformed, or masked-out call returns a structured error
without changing the evidence or workflow state; its interaction and generated tokens are still charged.

RETRIEVE performs deterministic top-3 E5/FAISS search and deduplicates passage identifiers. The

Table 4: **Canonical action registry used by all methods.** Strategies select entries and add soft usage
guidance; they do not rewrite the interfaces.

Action Required input Environment return Terminal

RETRIEVE Search query Ranked passages and retrieval scores No
REWRITE Current question Rewritten search query No
and evidence

RERANK Question and
candidate passages

Reordered passage identifiers No

COMPRESS Selected passages Evidence-preserving compressed text No
DECOMPOSE Question and Ordered subquestions No
resolved relations

VERIFY Candidate claim
and evidence

ABSTAIN Current evidence
and reason

ANSWER Final answer and
supporting
evidence

Supported/unsupported judgment with cited passages No

Unanswerable decision with reason Yes

Submitted answer Yes

other five nonterminal operators use the current frozen executor at temperature 0 and top- _p_ = 1,
with maximum outputs of 64, 64, 256, 128, and 128 tokens for REWRITE, RERANK, COMPRESS,

DECOMPOSE, and VERIFY, respectively. These outputs enter _N_ gen. ABSTAIN terminates when
evidence is insufficient and no remaining operation has positive estimated value. It accounts for 0.8%
of terminal decisions across NQ, HotpotQA, and 2WikiMultiHopQA (macro-average), and 3.1% on
MedHop.

**Operator instructions and outputs.** RETRIEVE executes the deterministic search contract; ANSWER and ABSTAIN use the terminal fields of the main executor prompt and make no auxiliary
model call. Each of the other five operators receives the following common prefix, its action-specific
instruction below, and its input JSON with passage IDs resolved to numbered text:

18

![](../images/source-p18-1.png)

Under review as a conference paper at ICLR 2027

Action Action-specific instruction

REWRITE Return string query: target the missing relation, preserve resolved entities; retain
the question if no gap is identifiable.
RERANK Return array passage ~~i~~ ds: rank every input ID once by direct, temporally compatible support; preserve input order for ties.
COMPRESS Return string text with inline source IDs and array passage ~~i~~ ds. Keep relevant
claims, qualifiers, and conflicts; do not merge incompatible claims or add facts.
DECOMPOSE Return string array subquestions: at most three ordered unresolved relations,
without invented bridge answers; use an empty array when none remain.
VERIFY Return Boolean supported and array passage ~~i~~ ds citing the judgment’s evidence. Require direct support for every claim qualifier; missing evidence or unresolved conflict means false.

**Parsing, retries, and budget accounting.** Parse one JSON object after trimming whitespace. Reject
duplicate keys, extra text, missing/extra fields, incorrect types, unknown passage IDs, and unavailable
actions; validate operator outputs likewise, including rerank permutations and the three-subquestion
limit. Errors leave evidence unchanged. Each executor response consumes one interaction; its
tokens and any auxiliary operator output count toward 1,024 generated tokens. Operator output
limits are clipped to the remaining budget. Retrieval counts when the backend is invoked, including
empty/failed searches; the initial probe counts one retrieval and no executor interaction.

Errors return error, message, and retry ~~a~~ llowed. Allow one immediate corrected call within
remaining budgets, charging another interaction and its tokens; use no hidden repairs or backend
retries. A second consecutive error, budget exhaustion without a valid terminal call, or ABSTAIN
yields an empty prediction and zero EM/F1. For a valid ANSWER, score only its answer string
using the existing normalization and aliases. Environment error messages count as subsequent input
tokens, not _N_ gen.

**State-teacher** **prompts.** The frozen executor receives the question and numbered passages for
coverage, or the question and one passage pair for contradiction:

![](../images/source-p19-1.png)

![](../images/source-p19-2.png)

Both prompts use first-position Yes/No logits renormalized without decoding. Coverage passages
follow retrieval rank; contradiction pairs follow increasing rank. Swapping pair order changes the
score by less than 0.01 on the held-out calibration slice.

**Recommendations.** The frozen Qwen3-8B checkpoint used by the executor also produces discovery
recommendations and synthesizes workflows. It receives each complete trace, reference answer, and
evaluation feedback under the following instruction. Decoding uses temperature 0, with maxima of
512 tokens for recommendations and 1,024 for cluster synthesis. Verify uses this same frozen 8B
checkpoint.

![](../images/source-p19-3.png)

19

Under review as a conference paper at ICLR 2027

![](../images/source-p20-1.png)

The trajectory-recommendation JSON schema is a JSON object with exactly two required fields:
recommendation, a nonempty string, and mentioned ~~a~~ ctions, a nonempty array of unique
canonical action-name strings. Each action must belong to retrieve, rewrite, rerank,
compress, decompose, verify, answer, or abstain. Null values, additional fields, and
duplicate keys are rejected; only recommendation enters the embedding model. The schema
includes the recommendation string used below.

**Clustering and synthesis.** We embed only the recommendation string using frozen E5, _ℓ_ 2normalize it, and run spherical _k_ -means with _k_ -means++ initialization and 20 restarts. The default
_|W|_ = 5 is fixed before verification. Inputs exclude the question, outcome, dataset and trace identifiers, reference answer, mentioned-action field, and evidence state. Each cluster’s recommendations
and the fixed registry are then supplied to:

The strategy JSON schema is a JSON object with required fields actions and strategy.
actions is a nonempty array of objects, each containing exactly name, when ~~t~~ - ~~u~~ se, and
how ~~t~~ - ~~a~~ pply, all nonempty strings. Names must be unique canonical registry actions and include both answer and abstain. strategy is a nonempty workflow-level guidance string.
All fields are required, nulls are invalid, and additional properties are disallowed at both object
levels. Workflow IDs are assigned externally and are not generated fields; the deterministic
formatter reads actions[*].name for registry selection, actions[*].when ~~t~~ - ~~u~~ se and
actions[*].how ~~t~~ - ~~a~~ pply for local guidance, and strategy for the <strategy> block.
Selected operations retain canonical registry order; their original signatures and descriptions precede
the two guidance fields. The workflow-level block follows the registry. The formatter escapes
delimiter characters, preserves guidance text, and introduces neither demonstrations nor routing-state
values. Table 5 records the evaluated candidates. Each workflow exposes only its selected registry
entries; its guidance does not impose a mandatory action sequence. Their post-hoc labels describe
targeted deficiencies and observed operations, and are neither discovery inputs nor router classes.

A.3 POLICY-TREE REGION DEFINITIONS

Table 6 gives all eight paths. At each node, _≤_ takes the left branch and _>_ the right. The reported
thresholds, frozen before certification, are

( _t_ 0 _, t_ 1 _, t_ 2 _, t_ 3) = (0 _._ 5867 _,_ 0 _._ 4218 _,_ 0 _._ 2386 _,_ 0 _._ 6179) _,_

( _t_ 4 _, t_ 5 _, t_ 6) = (0 _._ 1937 _,_ 0 _._ 5463 _,_ 0 _._ 5629) _._

Regions _R_ 1 and _R_ 4 have no certified assignment and cover 24.3% of the three-benchmark test queries.
These test shares differ from certification-fold pair counts.

20

![](../images/source-p20-2.png)

Under review as a conference paper at ICLR 2027

Table 5: **Five evaluated workflows.** Each row reports the selected action set and compact deployed
guidance.

ID Post-hoc label Region(s) Selected actions; deployed guidance and strategy

W01 Query repair _R_ 3 rewrite,retrieve,verify,answer,abstain. Rewrite
only for a missing or obscured relation while preserving resolved
entities; retrieve the revised gap; verify direct support; answer when
all relations are supported, otherwise abstain. Repair one mismatch
between the query and evidence and stop at support or an unrecoverable gap.
W02 Multi-hop com- _R_ 5 decompose,retrieve,verify,answer,abstain. Depletion compose at most three unresolved hops; retrieve each missing rela

W02 Multi-hop com- _R_ 5 decompose,retrieve,verify,answer,abstain. Depletion compose at most three unresolved hops; retrieve each missing rela
tion conditioned on its verified bridge entity; propagate only verified
hops; answer from the completed chain or abstain at the first unrecoverable hop.
W03 Evidence denois- _R_ 6 rerank,compress,verify,answer,abstain. Prefer diing rect relational support to topical overlap; retain only answer-bearing

W03 Evidence denois- _R_ 6 rerank,compress,verify,answer,abstain. Prefer diing rect relational support to topical overlap; retain only answer-bearing

claims, qualifiers, and source IDs; verify the retained claim; answer
without reintroducing discarded content, or abstain if filtering removes sufficient support.
W04 Contradiction res- _R_ 2 _, R_ 7 verify,rerank,retrieve,answer,abstain. Localize
olution the disputed proposition; rank evidence by directness, authority,

W04 Contradiction res- _R_ 2 _, R_ 7 verify,rerank,retrieve,answer,abstain. Localize
olution the disputed proposition; rank evidence by directness, authority,
