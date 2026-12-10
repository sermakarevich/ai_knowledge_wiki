[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Assemble Stores Verified Assignments in Map
**In one sentence:** Assemble stores only independently certified region–workflow assignments in map M — returning the assigned workflow for leaves with sufficient certification support and LCB ℓ > 0 and ∅ otherwise — which is then frozen at deployment and optionally used as the fixed routing for GRPO training.
## Key points
- Assemble stores verified assignments in map `M`, returning the assigned workflow for leaves with sufficient certification support and `LCB ℓ > 0`, and `∅` otherwise; at deployment the system retrieves once, computes `e0`, and keeps `M(e0)` fixed until execution ends.
- Offline certification applies to this frozen-map policy under the audited executor and task distribution, while cross-executor reuse evaluates the frozen map directly and source bounds do not certify target-executor gains.
- Optionally `πθ` is trained with group relative policy optimization (GRPO) under the fixed map `M`, where all rollouts for a question share its initial evidence and assigned workflow and `U(τ)` is normalized using the group mean and standard deviation; paired gains used to construct `M` are not training rewards.
- With the executor frozen, REMEDY-RAG reaches 50.8 macro F1 and 46.3 macro EM across 5 general-domain benchmarks, exceeding CW-GRPO at 49.7 macro F1 and gaining 10.9 F1 points over the bare protocol at 0.399 macro F1.
- The frozen pipeline uses 8,000 labeled construction questions (2,000 discovery + 4,000 tree growing + 2,000 certification), 68.8% fewer than the 25,600 training questions used by Search-R1/HiPRAG/CW-GRPO, with 27.8 GPU-hour adaptation total, 80.1% below CW-GRPO's 139.8 GPU-hours.
- Three independently constructed pipelines reach 50.8, 51.5, and 51.0 five-benchmark macro F1 (mean ± std, 51.1 ± 0.4) with costs 27.8, 29.4, and 26.9 GPU-hours, and routing agreement of 0.82 and 0.74 with the primary map.
- For RQ2, REMEDY-RAG+RL gains 3.6 macro F1 over CW-GRPO while reducing normalized generation-and-retrieval cost by 24.4% and offline adaptation cost by 27.8%, assigning no intervention to 24.3% of queries; transfer gains are +5.3 F1 on OTT-QA, +4.1 on MedHop, and +6.2 / +5.3 F1 for Qwen3-32B / GPT-5.4 over their bare protocols.
- Ablations show gating a globally selected workflow raises F1 from 0.470 to 0.503 and regional selection reaches 0.528, with certification retaining six of eight leaves (LCBs 0.077–0.163) and rejecting R1 and R4 (bounds −0.027 and −0.022) to raise F1 from 0.512 under point-estimate routing to 0.528, versus 0.478 similarity reuse, 0.470 success-ranked reuse, and 0.496 executor selection.
---
## Assemble: frozen certified map
**Covers:** Assemble stage through deployment and optional GRPO

> "Assemble stores verified assignments in map _M_, returning the assigned workflow for leaves with sufficient certification support and LCB _ℓ_ _>_ 0, and ∅ otherwise. At deployment, the system retrieves once, computes _e_ 0, and keeps _M_ ( _e_ 0) fixed until execution ends. Offline certification applies to this policy under the audited executor and task distribution. Cross-executor experiments evaluate reuse of the frozen map; source bounds do not certify target-executor gains."

> "Optionally, we train _πθ_ with group relative policy optimization (GRPO) under the fixed map _M_ . All rollouts for a question share its initial evidence and assigned workflow. GRPO normalizes _U_ ( _τ_ ) using the group mean and standard deviation; paired gains used to construct _M_ are not training rewards."

## Running example: Red 2 director's father
**Covers:** Three-stage pipeline running example

> "Consider the question, "Who is the father of the director of _Red 2 (Film)_ ?" The initial retrieval identifies Dean Parisot as the director but misses the father relation, leaving the evidence incomplete. Discover extracts an entity-conditioned missing-hop workflow from historical traces. Verify compares this workflow with the bare protocol on matched questions, and independent certification retains the region–workflow assignment when its lower confidence bound is positive. At deployment, the initial evidence selects this certified workflow, which rewrites the query to "Who is Dean Parisot's father?" and retrieves support for Aldo Parisot."

The chunk notes: "This question illustrates the pipeline. Certification uses disjoint questions."

## Experiments: four questions
**Covers:** §5 Experiments overview

> "We organize the empirical evaluation around four questions. **RQ1** asks whether REMEDY-RAG improves answer quality without updating the executor. **RQ2** asks whether the resulting workflow map reduces cost and transfers beyond its construction setting. **RQ3** asks whether evidence-conditioned verification is central to reliable workflow reuse. **RQ4** asks whether training under verified workflows further improves the executor."

## Experimental setup
**Covers:** §5.1 Experimental setup

Datasets and metrics from the chunk:

> "We evaluate on five general-domain QA benchmarks: NQ (Kwiatkowski et al., 2019), TriviaQA (Joshi et al., 2017), HotpotQA (Yang et al., 2018), 2WikiMultiHopQA (Ho et al., 2020), and MuSiQue (Trivedi et al., 2022). We also evaluate 2 transfer settings, OTT-QA (Chen et al., 2021) and MedHop (Welbl et al., 2018). Only NQ and HotpotQA training data support construction and RL."

> "We report token-level F1, normalized exact match (EM), and balanced utility, _U_ [�] F1 = F1 _−_ _λC_ ."

Baselines and shared evaluation:

> "We compare fixed RAG (Lewis et al., 2020), prompted agentic RAG (Trivedi et al., 2023; Jeong et al., 2024; Yan et al., 2024; Yao et al., 2025), and trained agentic RAG (Jin et al., 2025; Guan et al., 2026; Wu et al., 2026; Wang et al., 2026). Agentic baselines retain their own control methods while sharing the Qwen3-8B backbone (Yang et al., 2025), action space, interfaces, base protocol, retriever, top-3 evidence, decoding, and budgets."

Construction, training, and budgets:

> "Within REMEDY-RAG, construction, certification, development, GRPO, and testing use question-disjoint sets. Construction and certification questions are excluded from our GRPO split, whereas Search-R1, HiPRAG, and CW-GRPO use the full shared training pool. The frozen pipeline uses 8,000 labeled construction questions: 2,000 for discovery, 4,000 for tree growing, and 2,000 for certification. This is 68.8% fewer than the 25,600 training questions used by these baselines. Both counts exclude the shared 1,000-question development set."

Repetition protocol:

> "We distinguish fixed-map execution variability from full pipeline reconstruction. Three fixed-map runs share the library, region map, partitions, and evaluation questions, while independent constructions redraw discovery trajectories, regenerate recommendations and clusters, and redraw growing and certification splits. Each reconstructed map is frozen before evaluation; its exact workflow objects are evaluated separately (Appendices C.1 and B.3)."

## Main results (RQ1)
**Covers:** §5.2 Main results

> "**Answer to RQ1.** Table 1 compares methods under the shared evaluation environment. With the executor frozen, REMEDY-RAG reaches 50.8 macro F1 and 46.3 macro EM. It outperforms every fixed and prompt-based pipeline on all 5 general-domain benchmarks and exceeds the strongest trained baseline, CW-GRPO, at 49.7 macro F1. Relative to the bare protocol, which reaches 0.399 macro F1 across the five Wikipedia QA benchmarks, the frozen map gains 10.9 F1 points under the same executor and evaluation suite."

> "In this setting, REMEDY-RAG exceeds SkillGen-RAG by 3.3 macro-F1 points across five benchmarks (Appendix Table 39). The 27.8 GPU-hour adaptation total includes Qwen3-8B discovery, recommendation generation, workflow synthesis, state-head fitting, and verification. This is 80.1% below CW-GRPO's 139.8 GPU-hours (Appendix Table 10). For the first constructed map, the seed-averaged gain over CW-GRPO is statistically significant (+1 _._ 56 F1 points; 95% CI [0 _._ 73 _,_ 2 _._ 41]; Holm-adjusted _p <_ 0 _._ 001; Appendix Table 16)."

Independent pipeline reconstruction:

> "Three independently constructed pipelines achieve fivebenchmark macro F1 of 50.8, 51.5, and 51.0 (mean _±_ standard deviation, 51 _._ 1 _±_ 0 _._ 4), with construction costs of 27.8, 29.4, and 26.9 GPU-hours, respectively. All three exceed CW-GRPO's 49.7 macro F1. The two reconstructed maps have routing agreement of 0.82 and 0.74 with the primary map, supporting repeatable performance despite differences in the learned assignments."

Frozen-executor takeaway (verbatim):

> "**Frozen-executor takeaway.** REMEDY-RAG improves answer quality with a frozen executor and surpasses the strongest trained RAG baseline in macro F1 without policy training. The fixed-workflow ablation further shows that evidence-conditioned admission adds value even after global gain verification."

## Low-cost adaptation through verified workflow reuse (RQ2)
**Covers:** §5.3 Low-cost adaptation through verified workflow reuse

> "**Answer to RQ2.** To determine whether a verified workflow map reduces the cost of adapting RAG to new settings, we evaluate its cost and its reuse across unseen datasets and executors. Figure 4 compares macro F1 with per-query generation-and-retrieval cost and one-time adaptation cost. Both REMEDY-RAG variants lie on the high-accuracy non-dominated frontier. Relative to CW-GRPO, REMEDY-RAG+RL gains 3.6 macro F1 while reducing normalized generation-and-retrieval cost by 24.4% and offline adaptation cost by 27.8%. The map assigns no intervention to 24.3% of queries in the three-benchmark routing evaluation, avoiding unnecessary workflow intervention."

> "REMEDY-RAG admits workflows when paired certification supports incremental utility and retains no intervention otherwise."

Figure 4 from the chunk — joint accuracy and cost trade-offs:

![Macro F1 versus normalized inference cost](images/source-p9-2.png)

![Macro F1 versus one-time adaptation cost](images/source-p9-1.png)

> "Figure 4: **Joint** **accuracy** **and** **cost** **trade-offs.** Macro F1 versus **a**, normalized generation-andretrieval cost and **b**, one-time adaptation cost under Qwen3-8B. Red annotations compare REMEDYRAG+RL with the CW-GRPO point, reporting relative cost reductions and the absolute macro-F1 gain. Blue segments connect successive non-dominated operating points as a visual guide."

Transfer beyond construction:

> "OTT-QA and MedHop are excluded from construction and training; REMEDY-RAG+RL exceeds CW-GRPO by 5.3 and 4.1 F1, respectively. The map discovered and verified with Qwen3-8B improves Qwen3-32B and GPT-5.4 over their bare protocols by 6.2 and 5.3 F1. These reuse results require no target-side construction or tuning (Appendix Table 35)."

> "With the source library, tree, and candidate assignments fixed, recertifying admission on 2,000 independent target questions raises GPT-5.4 macro F1 from 60.1 with direct transfer to 61.2. Full target reconstruction reaches 61.8 using 8,000 target questions."

> "We further evaluate direct map transfer on BrowseComp-Plus with Qwen3-8B. The transferred map improves both short- and long-horizon search accuracy and evidence recall without target-side workflow construction. In long-horizon tasks, reselecting the workflow after each retrieval provides a further modest gain, but increases search cost. The accuracy intervals include zero, so these results indicate transfer potential with uncertainty."

## Ablation studies (RQ3)
**Covers:** §5.4 Ablation studies, Table 2

> "**Answer to RQ3.** Table 2 tests discovery, evidence-state gating, regional selection, and independent certification. Gating a globally selected workflow raises F1 from 0.470 to 0.503; regional selection reaches 0.528. Certification retains six of eight leaves, with lower confidence bounds of 0.077–0.163. The rejected leaves, _R_ 1 and _R_ 4, have bounds _−_ 0 _._ 027 and _−_ 0 _._ 022 and return no intervention. This raises F1 from 0.512 under point-estimate routing to 0.528. Similarity-based reuse, success-ranked reuse, and executor selection reach 0.478, 0.470, and 0.496. Appendix Table 11 reports individual leaf results; Appendices C.5.1 and C.5.6 give further component and routing controls. Certification lowers regression rates at matched coverage (Appendices C.5.7 and C.5.11)."

Table 2 caption from the chunk:

> "Table 2: **Component and routing ablations.** Mean F1, normalized cost, and balanced utility on NQ, HotpotQA, and 2WikiMultiHopQA. Disc., State, Sel., and LCB denote discovery, evidence-state routing, regional selection, and simultaneous lower-confidence-bound certification. The Global strategy row uses a single global LCB test. Similarity reuse, success-ranked reuse, and executor selection share the same candidate library, executor, and evidence; only selection and admission rules vary (Appendix B.3)."

| Variant | Disc. | State | Sel. | LCB | F1 ↑ | C ↓ | U F1 ↑ |
|---|---|---|---|---|---|---|---|
| Bare protocol | ✗ | ✗ | ✗ | ✗ | 0.448 | 0.774 | 0.371 |
| Format-only control | ✗ | ✗ | ✗ | ✗ | 0.458 | 0.768 | 0.381 |
| One-shot library (LCB) | ✗ | ✓ | ✓ | ✓ | 0.489 | 0.688 | 0.420 |
| Global strategy | ✓ | ✗ | ✗ | ✓ | 0.470 | 0.650 | 0.405 |
| Global strategy + RL | ✓ | ✗ | ✗ | ✗ | 0.492 | 0.680 | 0.424 |
| Similarity reuse | ✓ | ✗ | ✓ | ✗ | 0.478 | 0.658 | 0.412 |
| Success-ranked reuse | ✓ | ✗ | ✓ | ✗ | 0.470 | 0.671 | 0.403 |
| Executor selection | ✓ | ✗ | ✓ | ✗ | 0.496 | 0.646 | 0.431 |
| Region-gated single | ✓ | ✓ | ✗ | ✓ | 0.503 | 0.601 | 0.443 |
| Query-only router | ✓ | ✗ | ✓ | ✓ | 0.491 | 0.632 | 0.428 |
| Policy tree (point est.) | ✓ | ✓ | ✓ | ✗ | 0.512 | 0.559 | 0.456 |
| Full REMEDY-RAG | ✓ | ✓ | ✓ | ✓ | 0.528 | 0.589 | 0.469 |
