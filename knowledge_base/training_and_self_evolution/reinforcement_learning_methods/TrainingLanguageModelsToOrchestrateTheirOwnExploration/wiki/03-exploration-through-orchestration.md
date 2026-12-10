[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Exploration through Orchestration
**In one sentence:** Chain-of-thought reasoning progressively stops exploring new directions and concentrates on continuation and verification, standard reasoning harnesses do not fix this contraction, and the proposed orchestrator–executor `LOrE` harness separates direction selection from direction execution but pretrained open-weight models still orchestrate it poorly.
## Key points
- The study uses **TCSBench**: 120 research-level theoretical computer science problems drawn from 60 papers published in 2026 at major TCS conferences, converted into self-contained proof-writing and proof-strategy problems with reference solutions and grading rubrics.
- A direction is a distinct, high-level, single line of work toward solving the problem or a substantial subproblem; GPT-6.1-Sol labels each direction in incorrect Qwen3.5-9B trajectories (scoring < 5 / 7) as **New Directions**, **Continuation**, or **Verification**, measured across eight equal-token segments (token octiles).
- The share of reasoning devoted to new directions falls from **58% in the first octile to less than 5% in the last**, while continuation and verification become dominant — termed _exploration contraction_ — even though the trajectories ultimately fail.
- Later CoT predictions become more predictable and local: full-context next-token entropy averaged in non-overlapping 1,024-token windows decreases with token position; removing the 4 immediately preceding 4,096-token blocks incurs a larger entropy penalty than removing the 4 earliest blocks, and both penalties shrink with depth.
- Two representative harnesses — Reasoning Cache (RC), which extends sequential reasoning through compaction, and Recursive Self-Aggregation (RSA), which combines parallel sampling with iterative aggregation — do not eliminate contraction: the fraction of new directions still declines sharply with additional sequential turns.
- The **`LOrE`** harness separates developing approaches from deciding what to explore: an orchestrator _π_ proposes _Kₜ_ explicit directions per turn, independent executors _μ_ investigate them in parallel and return compact summaries, and the summaries accumulate in context _Cₜ_ for up to _T_ turns until the orchestrator stops and writes the final answer.
- _Finding 1:_ tested open-weight models (Qwen3.5 9B to 122B, DeepSeek-V4-Flash-0731, Inkling-2-Small, with _K_ = 5 directions per turn and _T_ = 8 turns) gain only modestly over direct CoT under `LOrE` despite much more test-time compute, and RC and RSA match or outperform `LOrE` for every model on TCSBench and ArxivMath-0626.
- _Finding 2:_ GPT-5.6-Sol analysis finds persistent orchestration pathologies — significant problem-solving inside the orchestrator, back-generation of already-explored directions, redundant directions (nearly 50% redundant for Qwen3.5-9B), and premature termination (Inkling terminates early nearly 90% of the time on trajectories that ultimately fail).
---
## 3.1 Exploration within CoTs Tends to Contract
**Covers:** Section 3–3.1 (TCSBench setup; direction-level and token-level contraction evidence)

Much of the success of modern reasoning models comes from scaling chain-of-thought (CoT) reasoning, which lets LLMs explore possible solutions by proposing approaches, developing them, backtracking, and verifying — but the chunk asks whether this process sustains effective exploration as test-time compute increases.

**Dataset.** To study exploration on challenging, previously unseen problems, the authors construct **TCSBench**: research-level theoretical computer science problems derived from recent research papers, extracting proofs from 2026 papers at major TCS conferences and converting them into self-contained proof-writing and proof-strategy problems, each with a reference solution and grading rubric — 120 problems from 60 papers.

**Direction definition and annotation.** A direction is "a distinct, high-level, single line of work toward solving the problem or (more typically) a substantial subproblem" that may start from scratch or build on previous directions. The analysis samples Qwen3.5-9B reasoning trajectories on TCSBench, keeps only incorrect trajectories (scoring _< 5 / 7_), divides each into eight equal-token segments (_token octiles_), and prompts GPT-6.1-Sol to identify high-level directions per segment and label each as:

- (a) _New Directions_ — a qualitatively different approach to the problem or a major subproblem;
- (b) _Continuation_ — further developing and refining an established direction without changing the high-level approach;
- (c) _Verification_ — checking and then correcting previous work.

**Direction-level result.** As illustrated in Figure 2(a), "the proportion of reasoning spent exploring new directions falls from 58% in the first octile to less than 5% in the last, while continuation and verification become increasingly dominant." The authors call this _exploration contraction_. It is notable because the model fails on these problems: "even when its current approach is unsuccessful, it increasingly devotes computation to developing and verifying established directions rather than exploring alternatives."

![Figure 2: exploration contraction — new-direction share, entropy, and context-omission results](images/source-p5-1.png)

> **Figure 2:** "_Understanding exploration contraction._ (a) The share of reasoning devoted to new directions by incorrect CoT traces on TCSBench declines, while continuation and verification increase. (b) Next-token entropy, measured in 1,024-token windows, generally decreases with token position. (c) Removing either four recent or four earliest 4,096-token blocks incurs a diminishing entropy penalty with reasoning depth. Recent blocks remain more predictive than equally sized distant context."

**Token-level result.** For Figure 2(b), predictive entropy is averaged in non-overlapping 1,024-token windows. For the context-omission experiment in Figure 2(c), each CoT is partitioned into non-overlapping 4,096-token blocks; for each target block, observed tokens are teacher-forced and average next-token entropy is measured under full preceding context, then recomputed after removing either the _g_ = 4 immediately preceding blocks or the earliest _g_ preceding blocks, denoted Δ_H[recent](g) and Δ_H[early](g); the original problem **x** is always retained.

Three findings: full-context entropy decreases with reasoning depth (later tokens more predictable); removing recent context incurs a consistently larger entropy penalty than removing equally sized earliest context (later predictions depend more on recent reasoning); and both penalties decrease with depth, so "deleting a fixed amount of preceding reasoning becomes less consequential later in the trajectory, even when the deleted blocks immediately precede the target." Similar trends hold with token NLL instead of entropy. Together with the direction analysis, "as reasoning progresses, models concentrate on established approaches, with subsequent reasoning becoming locally dependent on recent context."

**Why contraction happens (proposed mental model).** A CoT is viewed as sequential search over regions of the solution space (Figure 1, left), each region a different high-level approach. Once computation develops one approach, a "jump" to a different region becomes hard to generate as a natural continuation. Pretraining and midtraining data may contain few long trajectories that repeatedly abandon established approaches; outcome-reward RL may further reinforce exploitation because a newly initiated approach has progressively less remaining token budget to yield a solution.

## 3.2 Do Harnesses Fix CoT Contraction?
**Covers:** Section 3.2 (RC / RSA harness checks)

The question is whether reasoning harnesses that extend computation via parallel sampling, aggregation, and sequential refinement can sustain exploration. The direction-level analysis is repeated with two representative harnesses: Reasoning Cache (RC), which extends sequential reasoning through compaction, and Recursive Self-Aggregation (RSA), which combines parallel sampling with iterative aggregation.

![Figure 3: new-direction share across harnesses on TCSBench](images/source-p6-1.png)

> **Figure 3:** "_Analysis of new directions on TCSBench._ The fraction of new directions declines with reasoning depth (measured via the number of sequential turns) across all three harnesses."

RSA spends less compute on new directions because of substantial overlap in directions between its parallel samples, while RC spends significant computation exploring new directions early on — but "neither harness eliminates contraction: the proportion of reasoning devoted to new directions declines sharply as additional test-time compute is allocated." The suggested explanation is that both harnesses still rely on individual CoTs to produce new directions, and those CoTs concentrate on established approaches even when they fail. This motivates explicit _exploration orchestration_ rather than only organizing additional model calls architecturally.

## 3.3 Orchestrating Exploration with the `LOrE` Harness
**Covers:** Section 3.3 (`LOrE` definition; open-weight orchestrator results and pathologies)

Rather than preventing concentration altogether — since developing an approach in depth before answering is necessary for hard problems — the proposal separates developing individual approaches from deciding which approaches to explore, so exploration proceeds through explicit "jumps" between directions across model calls instead of requiring jumps to emerge spontaneously within one CoT.

![Figure 4: the `LOrE` orchestrator–executor harness](images/source-p7-1.png)

> **Figure 4:** "_The `LOrE` harness._ The orchestrator proposes directions and delegates them to executors running in parallel. The executor outputs summaries of its reasoning, which are added to an accumulated context. This process repeats until the orchestrator decides to stop or the turn limit is reached. The orchestrator then writes a final answer from the accumulated findings."

**The `LOrE` harness.** A multi-agent harness with orchestrator _π_ and executor _μ_ (same or different LLMs). Given problem **x**, it runs up to _T_ exploration turns with accumulated exploration context _Cₜ_, initialized _C_1 = ∅. Each turn _t_:

_Dₜ_ = {_dₜ,ₖ_} _Kₜ_ _ₖ_=1 ∼ _π_(· | **x**, _Cₜ_, _ℐπ_)  (1)

_sₜ,ₖ_ ∼ _μ_(· | **x**, _Cₜ_, _dₜ,ₖ_, _ℐμ_), _k_ = 1, …, _Kₜ_  (2)

_Cₜ₊₁_ = _Cₜ_ ⊕ {(_dₜ,ₖ_, _sₜ,ₖ_)} _Kₜ_ _ₖ_=1  (3)

where _ℐπ_ and _ℐμ_ are orchestrator and executor instruction prompts and ⊕ is concatenation. The orchestrator reasons over the problem plus accumulated findings and proposes _Kₜ_ explicit exploration directions _Dₜ_ via a serial CoT (not independent parallel samples); each direction is dispatched to an executor that returns a compact summary _sₜ,ₖ_; directions plus summaries append to the context for the next turn, so the orchestrator can develop promising directions, revisit earlier ones, or try entirely new ones. On termination — chosen by the orchestrator or forced at a depth / maximum _T_ — the exploration instruction _ℐπ_ is replaced with an answer instruction _ℐA_ and the orchestrator produces _y_ ∼ _π_(· | _x_, _Cₜ_, _ℐA_). Scaling exploration means increasing the number of directions considered at orchestration level, while each executor retains pressure to contract toward a solution within its direction.

**Open-weight LLMs are poor orchestrators.** Using the same LLM as orchestrator and executor with up to _K_ = 5 directions per turn and _T_ = 8 exploration turns, models are evaluated on TCSBench and **ArxivMath-0626** (research-level mathematics with final-answer evaluation), sampling three trajectories per problem, against standard CoT plus RC and RSA (both with _T_ = 8 sequential turns).

> _Finding 1: The LLMs we study do not benefit from the `LOrE` harness._ "Both Qwen3.5 models and Inkling-2-Small obtain only modest improvements over direct CoT reasoning when using our harness, despite expending substantially more test-time compute. Moreover, scaling within the Qwen3.5 family from 9B to 122B does not qualitatively improve the relative effectiveness of orchestration."

DeepSeek-V4-Flash-0731 and Inkling-2-Small obtain larger `LOrE` gains, but both RC and RSA outperform `LOrE` for these models, suggesting gains reflect benefit from additional sequential compute rather than effective orchestration. A footnote adds that RSA consumes significantly more test-time compute than the other harnesses, but performs similarly to RC when controlling for compute.

> _Finding 2: LLMs exhibit poor orchestration behaviors._ Using GPT-5.6-Sol to analyze orchestration CoTs, three recurring pathologies persist despite extensive prompt engineering: _significant problem-solving_ (the orchestrator does substantive reasoning that should be delegated), _back-generation_ (delegating directions it already substantially explored itself), and _redundant directions_ (repeating previous or concurrent work, often via superficial rewording). Table 1 reports _Solve_, _Back-Gen_, _Red_ (redundant directions), and _Term_ (early termination on incorrect trajectories).

Failure modes differ: Qwen3.5 orchestrators frequently propose redundant directions — nearly 50% redundant for Qwen3.5-9B — while DeepSeek-V4-Flash and Inkling-2-Small show less redundancy but often perform extensive problem-solving in the orchestration CoT before delegating directions that reproduce it. All models show frequent _premature termination_: among trajectories that fail, all tend to stop before exhausting budget, "with Inkling terminating early nearly 90% of the time." The chunk concludes the poor `LOrE` results stem from poor orchestration behavior with no trend that larger scale improves orchestration, so "effective exploration orchestration requires capabilities beyond what can be elicited through a prompted, pretrained model within a multi-agent harness."
