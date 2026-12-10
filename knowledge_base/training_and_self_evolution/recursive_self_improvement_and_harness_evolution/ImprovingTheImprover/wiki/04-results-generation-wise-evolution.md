[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5 Results
**In one sentence:** Evolved creators can beat the initial creator but do not steadily improve across generations or benchmarks, while co-evolution still yields more precise executors that retrieve more evidence with fewer searches, mainly from early creator evolution.
## Key points
- On BrowseComp-Plus every evolved creator outperforms C0 and C8 attains the largest search-call reduction and highest evidence recall, yet C1 already reaches C8's accuracy so gains do not accumulate.
- On DeepSearchQA the adaptation-split `all answers correct` rate never declines, but on the test split no later creator surpasses C0's F1 capability.
- On WideSearch test Item-F1 and Row-F1 fluctuate without an upward trend and success-rate capability declines in later generations, though C8 still scores higher than C0 on both F1 metrics.
- Cross-benchmark transfer is narrow and source-dependent: BrowseComp-Plus → DeepSearchQA transfers only as answer precision, WideSearch → BrowseComp-Plus only as search efficiency, and DeepSearchQA → BrowseComp-Plus yields no consistent benefit.
- On BrowseComp-Plus all optimization settings cut search calls by 67% (Fixed Creator), 77% (Partial Co-Evolution) and 75% (Full Co-Evolution) versus the static executor, but only co-evolution raises evidence recall from 83.8% to 92.2% (Partial) and 92.0% (Full) while Fixed Creator recall falls to 82.3%.
- Executor improvement does not accelerate under co-evolution and benefits mainly from early creator evolution: Partial Co-Evolution (creator frozen after generation 4) reaches 97.5% accuracy and 92.2% recall, beating Full Co-Evolution's 92.5% accuracy and 92.0% recall.
- Effective creator harnesses are compact and measurement-centred — epistemic constraints, diagnostic tools separating retrieval from synthesis failures, lightweight diagnose-edit-verify workflow, and ledgers with kill rules — while weaker ones grow middleware and unenforced lessons.
---
## 5.1 Existence of Recursive Harness Improvement (RQ1)
**Covers:** Section 5.1 (5.1.1–5.1.3)

> Recursive harness improvement requires the creator itself to become increasingly capable of producing effective harness modifications. To examine whether this capability emerges, we evaluate successive creator generations C0, ..., C8 under identical conditions, measuring their harness-improvement capability on meta-evaluation tasks held out from co-evolution.

Capability is reported as `Q_x(C_t; k)`, defined in the chunk as:

> the mean change in metric k relative to the reference executor after one creator edit on meta-evaluation split x. Differences are computed as updated minus reference; positive values indicate improvement for metrics marked ↑, while negative values indicate improvement for metrics marked ↓. The primary metric is listed first for each benchmark.

### 5.1.1 Creator Capability Across Benchmarks
**Covers:** Section 5.1.1 + Table 1

> **Evolved creators can outperform the initial creator, but their gains do not accumulate across generations.**

- **BrowseComp-Plus is the most favorable case:** every evolved creator outperforms C0, and C8 attains the largest search-call reduction and the highest evidence recall.
- Even there, accuracy does not accumulate: C1 already reaches the accuracy capability of C8, and several intermediate creators fall back below it.
- **DeepSearchQA:** the adaptation-split gain in the `all answers correct` rate never declines across generations, but this progression does not appear on the test split, where no later creator surpasses the F1 capability of C0.
- **WideSearch:** test-split Item-F1 and Row-F1 fluctuate without a clear upward trend, and success-rate capability declines in later generations.
- Notably, C8 still scores higher than C0 on both F1 metrics, so:

> a first-versus-last comparison alone would suggest successful recursive improvement.

Table 1 (generation-wise creator capability across benchmarks and base models under in-domain meta-evaluation, C0–C8, Adapt and Test splits for DeepSeek Flash V4.1 on BrowseComp-Plus / WideSearch / DeepSearchQA, plus GPT-6 Luna and Claude Haiku 5.5 on BrowseComp-Plus) shows this non-monotonic pattern; the extracted table body is garbled in the source chunk and is not reproduced cell-by-cell here.

> **Adaptation-split gains transfer to held-out tasks on BrowseComp-Plus, but not on DeepSearchQA or WideSearch.**
- For BrowseComp-Plus, C8 achieves identical accuracy capability on both splits, with evidence recall and search-call reductions slightly larger on the test split.
- For DeepSearchQA and WideSearch, gains on the adaptation split do not carry over consistently: test-split gains are much smaller and do not follow the adaptation-split trajectory.
- Therefore: improvement on the tasks a creator adapts to is not a reliable indicator of improvement on unseen tasks.

### 5.1.2 Creator Capability Across Base Models
**Covers:** Section 5.1.2

> **Base models shape distinct patterns of capability growth and harness modification.**

Comparing creators of three base models on BrowseComp-Plus (Table 1):

- DeepSeek Flash V4.1's evolved creators consistently outperform its initial creator on the test split.
- Claude Haiku 5.5 fluctuates without surpassing its initial test accuracy.
- GPT-6 Luna shows stronger adaptation gains in later generations.
- Editing traces reveal distinct modification patterns for inefficient search: DeepSeek Flash V4.1 combines changes to tools, skills, and prompts, including retrieval-interface redesign, whereas GPT-6 Luna and Claude Haiku 5.5 mainly refine search guidance through prompts.
- Thus the base model shapes not only how creator capability grows, but also how creators modify the harness.

### 5.1.3 Cross-Benchmark Generalization of Creator Capability
**Covers:** Section 5.1.3 + Table 2

> **Cross-benchmark transfer is limited and depends on the evolution benchmark.**

Table 2 (cross-benchmark generalization, Adapt and Test splits):

- **BrowseComp-Plus → DeepSearchQA** transfers mainly as answer precision: all nine creators improve precision on the test split, consistent with the single-answer optimization pressure of BrowseComp-Plus, though this transfer does not strengthen consistently across generations.
- **WideSearch → BrowseComp-Plus** transfers only as search efficiency: all nine creator generations reduce search calls on both splits, but accuracy mostly falls below that of the reference executor.
- **DeepSearchQA → BrowseComp-Plus** yields no consistent benefit, with accuracy mostly falling below that of the reference executor on both splits.
- Creators thus appear to carry over benchmark-specific strategies rather than a general capability to improve harnesses.

> **More evolved creators do not necessarily generalize better across benchmarks.**
- Further evolution on the source benchmark does not consistently strengthen transferred advantages.
- Example given: on BrowseComp-Plus, C8 achieves the largest test search-call reduction and evidence recall gain, yet after transfer to DeepSearchQA its test F1 capability (0.002) falls below that of C1 (0.032).
- Differences in search environments, answer requirements, and evaluation formats require creators to adapt such experience, so further evolution on the source benchmark does not reliably translate into stronger improvement on a new benchmark.

## 5.2 Benefits of Creator–Executor Co-Evolution (RQ2)
**Covers:** Section 5.2 + Table 3 + Figure 2

Four settings are compared: static execution, fixed-creator optimization, full co-evolution, and partial co-evolution, in which:

> the creator co-evolves with the executor for the first half of the rounds and is then frozen for the remainder.

> **Co-evolved executors exhibit stronger information acquisition.**

Table 3 — Held-out test performance of the final executor E8 under different optimization settings using DeepSeek Flash V4.1 (each setting evolved and evaluated on the same benchmark for K = 8 rounds; scores on held-out test tasks excluded from evolution feedback):

**BrowseComp-Plus — Acc. (%) ↑, Rec. (%) ↑, Search ↓**

| Strategy | Acc. | Rec. | Search |
|---|---|---|---|
| Static Executor | 90.0 | 83.8 | 65.1 |
| Fixed Creator | 95.0 | 82.3 | 21.4 |
| Partial Co-Evolution | 97.5 | 92.2 | 14.8 |
| Full Co-Evolution | 92.5 | 92.0 | 16.4 |

**WideSearch — Item-F1 ↑, Row-F1 ↑, SR ↑**

| Strategy | Item-F1 | Row-F1 | SR |
|---|---|---|---|
| Static Executor | 0.663 | 0.426 | 0.050 |
| Fixed Creator | 0.646 | 0.477 | 0.075 |
| Partial Co-Evolution | 0.685 | 0.498 | 0.050 |
| Full Co-Evolution | 0.726 | 0.509 | 0.050 |

- On BrowseComp-Plus all three optimization settings substantially reduce search cost versus the static executor, cutting average search calls by 67% (Fixed Creator), 77% (Partial Co-Evolution), and 75% (Full Co-Evolution).
- Only co-evolution turns efficiency into stronger acquisition: under Fixed Creator fewer searches lead to reduced coverage, recall declining from 83.8% to 82.3%, while both co-evolution settings use even fewer calls and raise recall to 92.2% and 92.0%.
- The co-evolved executors therefore do not simply search less; they retrieve the supporting evidence more precisely with fewer queries.
- On WideSearch both co-evolution settings achieve higher Row-F1 than Fixed Creator, and Item-F1 increases with the extent of creator evolution, reaching 0.726 under Full Co-Evolution.

> **Executor performance improves steadily but does not accelerate under co-evolution.**

Figure 2 (generation-wise executor performance on BrowseComp-Plus using DeepSeek Flash V4.1 under different optimization settings, on (a) the evolution set and (b) the held-out test set; for Partial Co-Evolution creator evolution stops at generation t★ = 4 while executor optimization continues) is referenced but no embeddable image file is referenced in the chunk, so no figure is embedded.

- Executor performance does not increase monotonically under any setting; since evolution is not performance-gated, regressions are retained and may only be repaired later.
- The acceleration computed from these curves alternates in sign across generations, indicating co-evolution does not speed up improvement.
- Instead co-evolution sustains a favorable test-split trend: under Full Co-Evolution recall and accuracy trend upward while search calls trend downward, although accuracy gains are small (within three of the 40 test tasks).
- Recall improves at every generation from E0 to E6 (83.8% to 89.6%) and reaches 92.0% at E8 after a brief dip at E7; under Fixed Creator recall peaks at 87.5% at E3 then falls back to 82.3% by E8, below its initial level.

> **Executor performance benefits primarily from early-stage creator evolution.**
- Continued creator evolution provides no additional benefit over Partial Co-Evolution.
- After freezing, Partial Co-Evolution steadily improves test recall from 86.8% to 92.2% and accuracy from 92.5% to 97.5% over the last two generations, yielding the strongest final executor on both splits.
- In the same rounds Full Co-Evolution fluctuates more strongly, with test accuracy dropping from 97.5% to 90.0% before partially recovering.
- The main role of creator evolution is to build a strong optimizer early on, whereas further creator evolution mainly introduces additional variance rather than consistent gains.

## 5.3 Evolutionary Patterns of Creator–Executor Co-Evolution (RQ3)
**Covers:** Sections 5.3–5.3.2

### 5.3.1 What makes a good harness improver and a good executor?
**Covers:** Section 5.3.1

Top three and bottom three creators from each preceding co-evolution experiment were selected by meta-evaluation performance, forming high- and low-performing groups.

**Creator harness characteristics** (four components compared for harnesses creators build for themselves):

- **Context:** effective creators encode epistemic constraints (e.g., requiring failures to be counted across all training cases before being named) rather than domain-specific mandates.
- **Interface:** effective creators build diagnostic tools that answer the question deciding the next edit, such as separating retrieval failures from synthesis failures, rather than exposing raw execution traces.
- **Orchestration:** effective creators fix a lightweight workflow (diagnose, commit to few levers, estimate reach, edit, verify) with code limited to boundary guards, whereas weaker creators embed the workflow in growing middleware that tends to exhaust the step budget.
- **State management:** effective creators maintain a measured ledger with per-round attribution and explicit kill rules, whereas weaker creators record lessons without enforcing them across rounds.
- Overall, harness effectiveness depends not on the number of rules or system complexity; effective creator harnesses are compact and centred on measurement, while weaker ones grow by adding surfaces.

**Web-search-specific harness design patterns:**

- Retrieval strategies diverge along a single axis: whether the creator can control the retrieval tool itself.
- In fixed-corpus tasks (BrowseComp-Plus) the retriever is immutable, so creators focus on query formulation; the most widely shared strategy, appearing across all seven run configurations, decomposes a question into ranked clues and selects the retrieval method (lexical, dense, or hybrid) based on clue type, while programmatically rejecting duplicate queries.
- In open-web tasks the base harness already configures search parameters, so creators focus on source selection instead.
- Set-valued questions (DeepSearchQA) drive harnesses toward source-level precision, treating snippets as pointers to authoritative documents rather than sufficient evidence.
- Table-completion tasks (WideSearch) drive harnesses toward coverage, collecting records across pages and capping effort on individual missing entries.
- Harness strategies emerging through co-evolution in web-search settings are shaped by task characteristics and evidence structure.

### 5.3.2 Learning from Failure in Autonomous Co-Evolution
**Covers:** Section 5.3.2

> **Failure recognition goes beyond score monitoring.**

- Agents track performance scores and analyze execution traces to identify ineffective or harmful modifications.
- Ineffective modifications are introduced into the harness but never take effect during task execution, making them difficult to detect through scores alone; for example, in DeepSearchQA co-evolution the creator found two newly added subagents were never invoked and removed them in the next round.
- Harmful modifications often manifest as performance drops, but drops do not necessarily result from the latest modification because task sampling and execution randomness also affect outcomes, so creators perform attribution analysis using execution evidence.
- Example: on WideSearch the creator attributed a 0.148 performance drop to an injected per-column hint, which increased the proportion of vocabulary-mismatched cells from 28% to 58%.
- **Limitation:** although execution trace analysis supports self-correction, current failure recognition largely relies on locally observable associations between mechanism activations and performance changes, limiting its ability to detect global or cumulative side effects.
