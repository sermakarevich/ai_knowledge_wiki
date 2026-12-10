> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reference-Guided Construction of MAOB, Its Metrics, and Results

**In one sentence:** The Multi-Agent Orchestration Benchmark (MAOB) is built by fixing a reference graph first and generating the request from it (six stages plus quality control, 140 tasks), is scored with four separate domain-level graph metrics, and shows Raven beating Claude Code and Hermes Agent on all four metrics with both backbones, before the chapter moves on to harness self-evolution and Raven-Research.

## Key points
- MAOB fixes the reference DAG before generating the request, giving an explicit construction target. The graph is authored with Claude Opus 5, and the request text is generated backward from it with GLM-5.2. Opus 5 is from a different model family than the systems and backbones under test, to reduce shared-family labeling effects.
- A leakage filter rejects and regenerates any request that enumerates steps ("first… then… finally") or names a domain outright ("research", "write code", "make a deck"). The chunk admits that lexical filtering cannot rule out paraphrased planning cues.
- The released benchmark has 140 tasks from 137 occupations and 140 templates. Reference graphs average 2.72 nodes and 1.84 edges, with 257 edges in total. 98 tasks are serial and 42 allow parallel execution.
- Four metrics (Node F1, Edge F1, Partial Order Accuracy, Exact Match) are computed on domain-level graphs and are never combined into one score.
- Raven beats both baselines on all four metrics with both backbones. On Qwen3.8-27B its Node F1 is 0.923 against 0.776 for the best baseline (14.7 points), and its Exact Match is 0.711 against 0.607. On DeepSeek-V4-Flash-0731 its Node F1 is 0.963 and its Exact Match is 0.867 against 0.762.
- Edge F1 is lower than Node F1 for every system under both backbones, so dependency prediction is the harder part of the benchmark. Raven's Edge F1 gain over the strongest baseline is +0.068 (Qwen) and +0.084 (DeepSeek).
- Planning is measured in isolation. Each system submits its graph through a tool call and workers are never dispatched. All three systems get identical request text and the same delegation instruction.
- The chapter then starts §7.2 (HarnessBank self-evolution gains on 7 benchmarks with a frozen Qwen3.6-27B) and §7.3 (Raven-Research setup).

---

## Reference-Guided Construction (§7.1.1)

MAOB specifies the reference graph before generating the request. This "provides an explicit construction target and reduces reliance on a model's post hoc interpretation of a request". Graph-first generation still requires review: the resulting request must justify the selected specialists and dependencies.

Six stages:

| # | Stage | What happens |
|---|---|---|
| 1 | Pattern extraction | Survey GDPval and JobBench [50, 36]. Extract the triple ⟨occupation, deliverable, reference-material type⟩. No task text is reused. |
| 2 | Template library | Each pattern becomes a template (occupation, scenario, deliverable, compatible graphs). One template may support several graphs. |
| 3 | Reference graph first | Fix the reference DAG (node set and partial order) before generating the request. Authored with Claude Opus 5, from a different family than the systems and backbones under test. |
| 4 | Backward generation | GLM-5.2 generates request text, task metadata and corpus support files from the graph. It is told to make dependencies inferable without stating the graph. |
| 5 | Leakage filtering | Automatic filter rejects and regenerates requests that enumerate steps or name a domain outright. The filter shares vocabulary with the generation prompt. |
| 6 | Review and admission | Samples are reviewed against the reference graph. The review records node-set agreement, ordering ambiguity, and attribution of request elements to graph nodes. |

Step 5 limits explicit planning cues that would let a system reproduce a listed sequence without inferring dependencies. A chain such as research → coding → content is admissible only when the request motivates each specialist and the information passed between them. Omitting an explicit sequence is necessary but "does not by itself establish the validity or uniqueness of the reference graph."

**Table 3: Coverage of domain combinations.** Every subset of at least two domains from the four-domain roster is represented.

| Domains per task | Subsets covered | Tasks |
|---|---|---|
| 2 | 6/6 | 66 |
| 3 | 4/4 | 47 |
| 4 | 1/1 | 27 |
| Total | 11/11 | 140 |

### Quality Control
Every generated sample must pass automatic admission checks. A failed check stops the construction pipeline. Besides the leakage filter, the checks reject three defect classes:
- **Inconsistent specification:** contradictory quantities or requirements make a request unsatisfiable.
- **Role-boundary violation:** a graph assigns work outside a specialist's remit, for example asking the content agent to retrieve or compute.
- **Field inconsistency:** task metadata disagrees with the reference graph, which can exclude a sample from its intended metric group.

A further pass removes reference nodes the request does not justify. It is applied during dataset construction, because masking a node only at scoring time could penalize a prediction made under the original specification. After removal, edges are rebuilt from the transitive closure to preserve dependencies among remaining nodes. Samples then get expert review of node set, partial order and attribution, and structured review records preserve the basis for each admission.

### Dataset Statistics
- 140 tasks, 137 distinct occupations, 140 templates (one per task).
- Reference graphs: 2.72 nodes and 1.84 edges on average; 257 edges in total.
- Requests are self-contained text without attachments, so no file handling is needed.
- 98 tasks purely serial, 42 admit parallel execution (independent successors of a shared predecessor, and independent entry nodes feeding a common deliverable).
- Domain frequency: content 106, research 103, coding 102, oncall 70 (tasks requiring sustained execution or monitoring).
- By subset size: 66 tasks span two domains, 47 three, 27 all four (Figure 12).

## Metrics (§7.1.2)

Let Ĝ_raw and G⋆,raw be the submitted and reference graphs. A domain map assigns each invocation to its specialist label. The projection **Fold** merges nodes with the same label, removes edges within a domain, and deduplicates the remaining directed edges. All metrics use these domain-level graphs, so invocation names and subdivisions within a domain do not affect scores. Projection conflicts, cycles, admissible reference variants and aggregation are in Appendix C.1.

Set agreement: F1(X1, X2) = 1 if both are empty, otherwise 2|X1 ∩ X2| / (|X1| + |X2|).

| Metric | Definition | Notes |
|---|---|---|
| Node F1 | F1(V̂, V⋆) | Penalizes omitted reference domains and extra predicted ones. Every reference has at least two domains, so the denominator is positive even for an empty prediction. |
| Edge F1 | max over allowed reduced reference edge sets E′ of F1(Ê_red, E′), using transitive reductions | A redundant transitive edge is not penalized. Without alternative annotations the family holds only TR(G⋆). Two empty edge sets give 1. |
| Partial Order Accuracy (POA) | Over shared-node pairs (ordered by the fixed roster order research, coding, content, oncall), the share whose predicted relation (before / after / unordered) is among the accepted ones | One shared node gives 1. No shared node gives 0. Read it together with Node F1. |
| Exact Match | 1 when V̂ = V⋆ and every shared pair's relation is accepted | Without alternatives this means equal node sets and equal reachability (equal transitive reductions). Raw edge lists need not match, since an alternative valid plan can differ from the reference. |

The four metrics are reported separately because they distinguish specialist selection, reduced dependencies, accepted precedence, and whole-plan agreement. They are not combined into a single score.

## Experimental Setup (§7.1.3)
- **Systems:** Raven, Claude Code and Hermes Agent, each planning through its native agent loop on identical inputs.
- **Backbones:** Qwen3.8-27B and DeepSeek-V4-Flash-0731. A result is reported only when all three systems ran on the same backbone, over the same 140 tasks, in the same protocol.
- **Protocol:** Planning is measured in isolation. Each system gets the request text and submits its graph via a tool call to its native orchestration interface. The graph is captured and scored without dispatching workers, so cost covers planning alone.
- **Elicitation parity:** identical request text and the same delegation instruction, taken verbatim from a shared constant. Domain descriptions appear only in each system's orchestration-tool schema, with no extra system-level preamble.

## Results (§7.1.4)

Figure 13 values (order: Claude Code, Hermes Agent, Raven):

| Metric | Qwen3.8-27B | DeepSeek-V4-Flash-0731 |
|---|---|---|
| Node F1 | 0.524 / 0.776 / 0.923 | 0.835 / 0.854 / 0.963 |
| Edge F1 | 0.507 / 0.744 / 0.812 | 0.813 / 0.776 / 0.897 |
| Partial Order Accuracy | 0.518 / 0.780 / 0.950 | 0.844 / 0.803 / 0.918 |
| Exact Match | 0.464 / 0.607 / 0.711 | 0.762 / 0.748 / 0.867 |

- **Consistent gains.** Raven wins all four metrics with both backbones. With Qwen3.8-27B: Node F1 0.923 vs 0.776 (14.7 points) and POA 0.950. With DeepSeek: Node F1 0.963 and Edge F1 0.897 vs 0.854 and 0.813 for the strongest baseline.
- **Exact graph agreement.** Exact Match is 0.711 vs 0.607 on Qwen (+10.4 points) and 0.867 vs 0.762 on DeepSeek (+10.5 points).
- **Matched backbones.** Baseline ranking shifts: Hermes Agent leads Claude Code on all four metrics with Qwen3.8-27B but trails it on POA with DeepSeek-V4-Flash-0731. Raven stays ahead throughout.
- **Dependency prediction.** Raven's Edge F1 gain is +0.068 (Qwen) and +0.084 (DeepSeek). Edge F1 stays below Node F1 for every system under both backbones, which shows dependency prediction is harder.

Figure 12 (MAOB composition): domains per task 66 / 47 / 27 (2 / 3 / 4); graph shape 98 serial, 42 parallel; domain frequency content 106, research 103, coding 102, oncall 70.

## Harness Self-Evolution (§7.2, start)
Self-evolution improves an agent by adapting the execution policy around a frozen backbone. The HarnessBank experiments [39] evaluate diagnosis, search and screening on tasks withheld from evolution.
- **Setup:** seven benchmarks: Terminal-Bench-2, five EvoAgentBench domains (LiveCodeBench, Omni-MATH, BrowseComp+, GDPval, SWE-bench Verified) and AppWorld. Frozen Qwen3.6-27B backbone, held-out Pass@1 averaged over three attempts. The harness is selected on the training split and assessed on the test split.
- **Results (Figure 14, initial → evolved Pass@1 %):**

| Benchmark | Initial | Evolved |
|---|---|---|
| AppWorld | 41.3 | 56.7 |
| BrowseComp+ | 16.9 | 30.8 |
| LiveCodeBench | 58.1 | 71.8 |
| Omni-MATH | 54.3 | 66.0 |
| Terminal-Bench-2 | 36.1 | 45.4 |
| GDPval | 43.7 | 52.9 |
| SWE-bench Verified | 47.4 | 52.6 |

- Largest gains: +15.4 AppWorld, +13.9 BrowseComp+, +13.7 LiveCodeBench. Six comparisons pass the source's paired-gain criterion. SWE-bench Verified also improves, but its 26-task test split does not pass it.
- **Mechanism:** interventions target diagnosed failures such as reasoning-budget overruns and premature finalization, linked to observable trace events. Screening combines evidence that an intervention executed with a paired comparison of task outcomes.

## Raven-Research (§7.3, start)
Raven-Research answers questions from live-web evidence. Its single plugin, research-flow, replaces the built-in search, fetch and clarification tools, targeting four failures: repeated searches without reading pages, late restarts, turns ending without an answer, and unsupported claims.
- Search caches repeated queries and stops when consecutive queries surface nothing new.
- Fetch extracts passages answering an explicit information request and falls back to alternative addresses for low-content pages.
- Phase checks require page reads after long search sequences, prevent late restarts, and recover answerless turns.
- Before delivery, an independent reviewer (a separate model call without the agent's context) checks decisive claims against evidence.
- Three session modes use different stopping rules under the same budget. Every number, date and quotation carries a full URL, and a research trail flags any citation whose page was never opened.
- **Setup:** DeepResearch Mixed (BrowseComp, FRAMES, text-only exact-match Humanity's Last Exam, xBench-DeepSearch), graded by an LLM judge for semantic equivalence, accuracy pooled. Compared with MiroFlow and DeepSeek-Harness on Qwen3.6-35B-A3B, Qwen3.5-397B-A17B and DeepSeek-V4-Flash, with the same search and retrieval tools, plus three commercial deep research services. Runs took place August 10–18, one answer per question per system. Details in Appendix C.3.

**Covers:** §7.1.1 Reference-Guided Construction through §7.1.4 Results, §7.2 Harness Self-Evolution, and the opening of §7.3 Raven-Research (paper pp. 41–46).
