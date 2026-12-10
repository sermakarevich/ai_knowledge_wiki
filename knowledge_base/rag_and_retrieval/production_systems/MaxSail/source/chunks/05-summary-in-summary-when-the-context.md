# **Summary.** In `summary`, when the context

**Summary.** In `summary`, when the context budget is reached, the entire history is handed to an

auxiliary model that compresses it into a structured account of the investigation: findings confirmed

so far with their sources, approaches already tried and how they ended, questions still open, and the

intended next steps. Search then resumes in a fresh context from the original question augmented

with this account, and may do so a bounded number of times before forced finalization applies.

**Discard-all.** In `discard-all`, reaching the context limit drops the history entirely and search
resumes from the bare question. This setting isolates the value of the carried state in `summary` : any

gap between the two measures what the compressed account contributes beyond a fresh start.

**VeriMax.** In `verimax`, each episode runs under its configured within-episode context policy. After a

candidate is produced, a confidence scorer determines whether it meets the acceptance threshold.

If it does not, trajectory auditing supplies a compact search state for the next episode or directs a

fresh start. This state carries preserved findings, open issues, and the next objective; it is feedback

grounded in the audit, rather than a summary triggered by a full context window.

Table 1 groups context management and verification-based scaling into three families. The mechanisms

describe shared principles; representative systems may combine families or use different settings

across tasks.

14

**VeriMax**
Verification-guided agentic search harness

![](../images/source-p15-1.png)

![](../images/source-p15-2.png)

![](../images/source-p15-3.png)

At the budget limit, return the highest-scored candidate.

**Figure 8** **|** VeriMax: verification-guided agentic search in the MaxSail harness. Search produces a candidate

answer and an evidence-bearing trajectory. A confidence scorer checks the answer against the question and

gathered evidence; the acceptance gate returns it when _𝑐_ ≥ _𝜏_ . Otherwise, a trajectory auditor assesses

evidence gaps and search direction. A compact search state — preserved findings, open issues, and the next

objective — guides the next episode, which may instead start afresh. At the overall budget limit, the

highest-scored candidate is returned.

_**3.3.4.**_ _**VeriMax:**_ _**verification-guided agentic search**_

VeriMax is an inference-time control loop that uses verification to guide further investigation, following

recent verification-based search systems (Lu et al., 2026; MiroMind Team et al., 2026; Zhao et al.,

2026). Each episode starts from the original question, optionally augmented with an audited search

state, and returns a candidate answer with its evidence-bearing trajectory. An auxiliary _confidence_
_scorer_ evaluates the question, candidate, and collected evidence, assigning a score _𝑐_ ∈[0 _,_ 100]. The
harness returns the answer when _𝑐_ ≥ _𝜏_, where _𝜏_ is a fixed acceptance threshold.

If _𝑐<_ _𝜏_ and budget remains, an auxiliary _trajectory auditor_ checks unresolved constraints and evidence
gaps. For a productive trajectory, it creates a compact state containing _preserved findings_ with sources,
_open_ _issues_, and the _next_ _objective_ . This state augments the original question for the next episode

(Figure 8). Unproductive trajectories trigger a fresh start, as do repeated answers detected by a stall

guard.

Each sample has an operation budget, with one operation defined as a complete search episode

producing a candidate, and a shared wall-clock budget across episodes. If either budget is exhausted

before acceptance, the harness returns the highest-scored candidate so far, which may remain below

the threshold. The scorer and auditor operate outside the search policy, leaving its weights unchanged.

The loop applies to any policy that can complete an episode, and its effect is evaluated in Section 4.

15

_**3.3.5.**_ _**Multi-agent search**_

VeriMax scales inference along the depth of one investigation: each further operation revisits the

question with feedback from the previous audit. Hard questions also reward breadth — independent

investigations that enter the problem through different clues, and whose evidence is compared before

an answer is chosen. Multi-agent search realizes breadth inside one episode: a _lead_, the _researchers_ it
delegates to, and per-candidate _checkers_ all run the same search policy with the same Search and
Visit tools. Let a question carry clues C = {1 _, . . ., 𝑚_ }.

**Planning and delegation.** After an initial look at the question, the lead lists its clues and writes a
research plan _𝑃_ = {( _𝛼𝑘, 𝑤𝑘_ )} _𝑘_ _[𝐾]_ =1 [that delegates the investigation dynamically to] _[𝐾]_ [researchers, one]

research angle _𝛼𝑘_ per researcher. The harness parses the plan and starts researcher _𝑘_ in a fresh context
with the _work order_ _𝑤𝑘_ : the full question, the angle _𝛼𝑘_, the clues C _𝑘_ ⊆C it should attack, the sources

and search strategies to use, and what to report back — candidate answers with the evidence and

sources that support or rule them out.

**Independent research.** Researchers investigate independently and each returns a report _𝑟𝑘_ . The

lead may continue its own investigation, but the harness holds the research phase open until all _𝐾_
reports have arrived, so the phase ends with the lead’s summary _𝑠_ and the full set { _𝑟𝑘_ } _𝑘_ _[𝐾]_ =1 [.]

**Candidate-by-clue** **matrix.** An auxiliary model compiles _𝑠_ and { _𝑟𝑘_ } into a candidate set A and a
matrix _𝑀_ ∈{v _,_ x _,_ o} [|A|×] _[𝑚]_, where _𝑀𝑎,𝑗_ records whether clue _𝑗_ is verified, contradicted, or still open for
candidate _𝑎_ . The _open set_ of a candidate is _𝑂_ ( _𝑎_ ) = { _𝑗_ : _𝑀𝑎,𝑗_ = o }.

**Candidate verification.** For every candidate with _𝑂_ ( _𝑎_ ) ≠ ∅, the harness starts a fresh checker whose
only task is to close _𝑂_ ( _𝑎_ ): for each open clue, find a source that verifies or contradicts it, given the

question, the candidate, and what the reports already say. The harness waits for every checker; their
findings update _𝑀_ to _𝑀_ [′] before the lead decides.

**Decision.** The lead decides under fixed rules. A candidate with an established contradiction, _𝑀𝑎,𝑗_ [′] [=][ x]

for some _𝑗_, is disqualified unless another source shows the contradiction itself to be wrong. For a

question asking for one answer, a candidate with an open cell cannot be chosen while a rival has the

same cell open, and between candidates that fit equally the plain, well-documented one is preferred.

For a question asking for a set of answers, the answer is every candidate whose clues are all verified.

Each phase runs under its own wall-clock budget; when the decision phase exhausts it, the harness

applies forced finalization as in a single episode.

_**3.3.6.**_ _**Large-scale tool-result caching**_

Agentic search rollout at scale is bounded less by model throughput than by the web: thousands of

concurrent trajectories issue overlapping search queries and page fetches, and live endpoints answer

slowly, rate-limit aggressively, and change under repeated measurement. MaxSail therefore serves

search and visit observations through a purpose-built, large-scale caching layer. Each compute node

hosts a local cache service seeded from a shared snapshot of all previously fetched results, so the

bulk of tool calls are answered at local-disk latency; only genuinely new requests reach the live

web, and their outbound traffic is spread across a fleet of relay endpoints so that no single egress

point becomes a concurrency bottleneck. Results fetched during a run are merged back into the

shared snapshot afterward, so cache coverage compounds across runs. Cache keys are derived from

the request alone, never from the model issuing it, which means every model under comparison

reads identical observations for identical requests. Together these properties let the harness sustain

hundreds of concurrent trajectories per node while keeping evaluations repeatable and insulating

model comparisons from drift in live web content.

16

**4.** **Experiments**

We evaluate MaxSail across three model sizes to assess search performance and tool-use efficiency.

Data ablations further examine the effectiveness of post-training data.

**4.1.** **Evaluation Setup**
**Models.** MaxSail-35B-A3B is initialized from Qwen3.6-35B-A3B and receives post-training without

additional mid-training. MaxSail-4B and MaxSail-9B start from Qwen3.5-4B-Base and Qwen3.5-9B
Base, respectively, and undergo mid-training followed by supervised fine-tuning and reinforcement

learning.

**Benchmarks.** We use five primary benchmarks covering targeted search, multi-step information

gathering, and reasoning with tools. BrowseComp (Wei et al., 2025) tests the ability to identify

obscure facts and entities from interdependent clues. xBench-DeepSearch-2510 (xBench Team, 2025)

evaluates deep information seeking on challenging web-search questions, using the fixed 2510 release.

DeepSearchQA (Gupta et al., 2025) requires complete and accurate answer sets assembled through

multi-step search. Humanity’s Last Exam (HLE) (Phan et al., 2025) tests expert-level knowledge and

reasoning across disciplines. We use its 2,158-question text-only subset with tool access. WideSearch

(Wong et al., 2025) evaluates structured information collection through 200 tasks, evenly divided

between English and Chinese, that require gathering entities and their attributes into tables.

**Evaluation** **protocol.** We report MaxSail benchmark scores as AVG@8, using task accuracy for

BrowseComp, xBench-DeepSearch-2510, and HLE, answer-level F1 for DeepSearchQA, and item-level

F1 for WideSearch. The post-training data ablation also reports Pass@8 (Table 5). During evaluation,

access to Hugging Face is blocked to reduce the risk of benchmark-answer leakage.

**4.2.** **Main Results**
_**4.2.1.**_ _**Search-Agent Benchmark Results**_

Table 2 presents our evaluations alongside published search-agent results from technical reports

and official model cards (Xie et al., 2026a; Geng et al., 2026; Bai et al., 2026; Lu et al., 2026; XYZ

Agentic Team, 2026; Apodex Team, 2026b,c; Deng et al., 2026; Mei et al., 2026; Liu et al., 2026; Kimi

Team, 2026; Nex AGI, 2026; The BigBang Team, 2026). For each reference model and benchmark,

we select the highest reported score among the inference strategies documented in these sources,

supplemented by the original Tongyi, MiroThinker, and Marco reports (Tongyi DeepResearch Team,

2025; MiroMind Team et al., 2025; Zhu et al., 2026) and official Qwen and Marco model cards

(Qwen Team, 2026a,b; ATH-MaaS, 2026). This comparison is not a controlled leaderboard: retrieval

backends, web snapshots, context policies, inference budgets, and judges differ across systems.

Scores from different checkpoints, benchmark versions, or oracle pass@ _𝑘_ evaluations are not merged.

QUEST-4B/9B report BrowseComp and HLE subsets, while Kimi-K3 reports full HLE. HLE splits and

WideSearch protocols vary across sources.

Models are grouped by total rather than activated parameter count. The three MaxSail rows report

our evaluation results. The Apodex-mini XBench score is from the BigBang team’s evaluation (The

BigBang Team, 2026).

17

**Table 2** **|** Search-agent benchmark performance (%, higher is better). MaxSail scores are shown as without

VeriMax / with VeriMax. Bold and underlined values mark the highest and second-highest scores per

benchmark within the Small and Tiny groups, using VeriMax scores for MaxSail. Ties share a rank. A dash

denotes an unreported result. Reference evaluation protocols vary, as described in the text.

**HLE**
**w/ Tools** **WideSearch**

**XBench-DS**

**Scale** **Model** **Parameters** **BrowseComp**

**DeepSearchQA**
**2510** **(F1)**

**(F1)**

**Large**

scale

**Small**

scale

**Tiny**

scale

AREX-Base 122B-10B 82.5 71.0 89.9 52.4 82.0
