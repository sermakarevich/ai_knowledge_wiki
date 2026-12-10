> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Uniform Workflow Assignment Evaluation
**In one sentence:** For five uniformly assigned workflows, region–workflow gains are estimated with an assignment-weighted (weight 5) growing objective and verified by independent paired certification with simultaneous Šidák bounds, deploying six of eight provisional leaf assignments while R1 and R4 revert to no intervention.
## Key points
- For five uniformly assigned workflows the contribution weight is 5 with denominator total leaf size Nℓ (including questions assigned to other workflows), and all tree variants sharing this objective use these weights.
- Certification uses the direct mean of the four-repetition paired differences over only its own questions routed to the leaf's frozen candidate, with denominator equal to that certification question count and no assignment weight applied.
- Only the observed assigned-workflow contrast enters the weighted sum — no counterfactual answer, reward, or continuation is imputed; a candidate with nℓw = 0 is excluded from leaf-level maximization, and if no supported candidate has positive estimated gain the leaf returns ∅.
- The depth-3 tree admits splits only when every resulting leaf contains at least 120 growing questions (constraint applies to Nℓ), certification independently requires 120 paired questions for the frozen candidate, and fewer than 120 question-level pairs forces fallback to ∅.
- Simultaneous certification uses the one-sided Šidák critical value Φ⁻¹(0.95¹ᐟ⁸) ≈ 2.49 (rendered in chunk as "Sid [ˇ] ak ... Φ _[−]_ [1] (0 _._ 95 [1] _/_ [8] ) _≈_ 2 _._ 49") for approximate simultaneous 95% bounds across eight provisional assignments, and only positive lower bounds permit deployment.
- Table 11 certifies eight provisional strategies: R1 Lightweight confirmation (+0.010 ± 0.015, LCB −0.027, rejected), R2 Contradiction resolution (+0.139 ± 0.025, LCB 0.077), R3 Query repair (+0.161 ± 0.020, LCB 0.111), R4 Query repair (+0.045 ± 0.027, LCB −0.022, rejected), R5 Multi-hop completion (+0.205 ± 0.017, LCB 0.163), R6 Evidence denoising (+0.176 ± 0.020, LCB 0.126), R7 Contradiction resolution (+0.191 ± 0.021, LCB 0.139), R8 Lightweight confirmation (+0.153 ± 0.026, LCB 0.088).
- Point-estimate routing covers 100.0% with audit gain 0.114 versus simultaneous-LCB routing covering 75.7% with gain 0.153; R1 and R4 together cover 24.3% of three-benchmark evaluation questions, and ported baselines trail state routing (success ranking 0.008 F1 below similarity ranking; executor selection declines 18.6% and trails by 0.032 F1).
---
## Assignment-weighted growing objective and certification
**Covers:** chunk 09, growing/certification weighting and observation rule

For five uniformly assigned workflows, the contribution weight is 5. The denominator is the total leaf size Nℓ, including questions assigned to other workflows. All tree variants sharing this objective use these weights.

Certification uses the direct mean of the four-repetition paired differences over its own questions routed to the leaf's frozen candidate; its denominator is that certification question count, and no assignment weight is applied.

A question is observed only for its assigned workflow and matched control; unobserved question–workflow outcomes are handled by using only the observed assigned-workflow contrast in the weighted sum; no counterfactual answer, reward, or continuation is imputed.

Writing nℓw as a count of questions in region Rℓ assigned to workflow w (formula garbled in chunk source), a candidate with nℓw = 0 is excluded from leaf-level maximization. If no supported candidate has a positive estimated gain, the leaf returns ∅. The 120-observation growing constraint applies to Nℓ; certification independently requires 120 paired questions for the frozen candidate.

Verbatim:

> "The growing fold selects both regions and provisional actions; certification tests those fixed choices on independent questions. No certification outcome changes the selected tree or candidate before its bound is evaluated."

> "The selected candidate in each leaf is the largest positive growing-fold estimate under the inverse-probability-weighted objective."

## Tree fitting and simultaneous bounds
**Covers:** chunk 09, depth-3 fitting rule and Šidák bound

The depth-3 tree admits splits only when every resulting leaf contains at least 120 growing questions. Tree fitting uses the assignment-weighted objective above and assigns each leaf its largest positive estimated-gain candidate, otherwise ∅.

On the independent certification fold, fewer than 120 question-level pairs forces fallback to ∅. For supported leaves, the one-sided Šidák critical value Φ⁻¹(0.95¹ᐟ⁸) ≈ 2.49 yields approximate simultaneous 95% bounds under independent, normally approximated leaf estimates. Only positive lower bounds permit deployment.

Candidate cells use different uniformly assigned question subsets. The chunk states Figures 7 and 8 show the regional contrasts and selected estimates and standard errors appear in Table 20 (neither figure nor Table 20 is contained in this chunk; no `../images/*.png` link is present in this chunk, so no figure is embedded).

Tree growing and certification both use temperature 0.2 and top-p = 0.95; the question folds are disjoint.

## Table 11: Independent leaf certification under deployment decoding
**Covers:** chunk 09, Table 11 with eight regions R1–R8

Table caption verbatim:

> "Table 11: Independent leaf certification under deployment decoding. The provisional strategy in each row is the largest positive growing-fold estimate in its leaf (Figure 8). Tree growing and certification both use temperature 0.2 and top-p = 0.95; the question folds are disjoint. LCBs are approximate one-sided simultaneous 95% bounds across eight provisional assignments, using the normal-approximation Šidák critical value 2.49; estimates and standard errors are shown to three decimals. Certification uses NQ and HotpotQA; subsequent held-out audits span all five general-domain benchmarks, including three unseen during construction."

| Region | Provisional strategy | Pairs | Point est. | S.E. | LCB | Deployed action / audit gain of provisional strategy |
|---|---|---:|---:|---:|---:|---|
| R1 | Lightweight confirmation | 324 | 0.010 | 0.015 | −0.027 | No intervention / +0.004 |
| R2 | Contradiction resolution | 151 | 0.139 | 0.025 | 0.077 | Contradiction resolution / 0.109 |
| R3 | Query repair | 228 | 0.161 | 0.020 | 0.111 | Query repair / 0.151 |
| R4 | Query repair | 169 | 0.045 | 0.027 | −0.022 | No intervention / −0.079 |
| R5 | Multi-hop completion | 381 | 0.205 | 0.017 | 0.163 | Multi-hop completion / 0.176 |
| R6 | Evidence denoising | 307 | 0.176 | 0.020 | 0.126 | Evidence denoising / 0.148 |
| R7 | Contradiction resolution | 254 | 0.191 | 0.021 | 0.139 | Contradiction resolution / 0.174 |
| R8 | Lightweight confirmation | 186 | 0.153 | 0.026 | 0.088 | Lightweight confirmation / 0.121 |

Notes from chunk: R1 and R4 return no intervention after certification. Audit gains refer to the provisional strategy in the second column, including rejected candidates. Bounds use the displayed leaf estimates and question-level standard errors.

## Held-out audit aggregation
**Covers:** chunk 09, five-benchmark audit protocol

The audit-gain columns in Tables 11 and 12 use the 5,000 general-domain evaluation positions and four matched continuations per question, with four fixed matched decoding streams. Average utility differences are computed within questions first and then pooled over the questions selected by each router.

These audit continuations are separate from the primary-run, three-benchmark transfer records in Table 36. F1, cost, and routing columns retain their primary-run evaluation scope.

The five-benchmark audit has R1–R8 supports (658, 338, 603, 405, 859, 886, 751, 500); router Gain weights the leaf audit gains in Table 11 over admitted audit questions.

## Reliability and post-hoc interpretation
**Covers:** chunk 09, Tables 12–13 and R1/R4 diagnosis

Tables 12 and 13 report held-out coverage and gain; one-shot and discovered libraries use the same growing/certification protocol.

Routing variants disagree on R1 and R4, together covering 24.3% of three-benchmark evaluation questions. Lightweight confirmation in R1 has point estimate +0.010, simultaneous LCB −0.027, and held-out advantage +0.004. Query repair in R4 has point estimate +0.045, simultaneous LCB −0.022, and held-out advantage −0.079.

Both regions have higher executor confidence, with different evidence coverage. Their simultaneous lower bounds fall below zero, so certification returns no intervention in both regions. Contradiction resolution in R2 targets conflicting evidence and retains a positive bound.

Fallback improves combined-subset F1 by 6.6 points and aggregate F1 by 1.6. A separate per-leaf 95% normal bound would be approximately +0.001 and admit R4. The simultaneous procedure adjusts for all eight provisional assignments. All six retained leaves have positive audit gains, 0.010–0.032 below certification estimates.

The growing, certification, and audit estimates are all produced at temperature 0.2, so their differences cannot be attributed to decoding temperature. The remaining shift in R4 occurs between disjoint samples and an audit expanded from the two construction domains to all five general-domain benchmarks; its certification estimate already has S.E. 0.027 and a negative simultaneous LCB. Temperature 0.7 is confined to subsequent GRPO training and cannot affect the frozen map. The one-shot library gains 3.6 F1 from certification.

Table 12 caption verbatim:

> "Table 12: Point-estimate and certified routing reliability. Coverage is the fraction receiving a strategy in the reported three-benchmark run. Gain is conditional workflow-minus-control utility from the separate five-benchmark, four-continuation audit defined above. The final columns pool the 729 questions in R1 and R4 from the same primary-run, 3,000-question paired evaluation used in Table 2. Each question has equal weight; these are pooled subset means."

| Router | Cov. ↑ | Gain ↑ | F1 dis ↑ | U dis ↑ |
|---|---:|---:|---:|---:|
| Point estimate | 100.0% | 0.114 | 0.541 | 0.478 |
| Simultaneous LCB | 75.7% | 0.153 | 0.607 | 0.532 |

The corresponding disagreement-subset costs are 0.627 for point-estimate routing and 0.750 for LCB routing. Outside this subset, both policies reuse identical trajectories. With 1,000 questions per benchmark, the full-set macro-average equals the pooled mean. The chunk gives the cost-difference identity with garbled layout: C_point − C_LCB equals the disagreement-subset cost difference scaled by 729/3000, equal to −0.030.

The subset utility uses the same λ = 0.1. For the same R1 ∪ R4 questions, global multi-hop deployment has mean F1 0.471 and cost 0.952, compared with F1 0.607 and cost 0.750 under ∅. This subset accounts for the cost difference between global and region-gated deployment of the same workflow.

Table 13 caption verbatim:

> "Table 13: Certification with strong and weak libraries. Within each library, simultaneous-LCB assignments are a subset of point-estimate assignments."

| Library | Router | F1 ↑ | U F1 ↑ | Cov. ↑ |
|---|---|---:|---:|---:|
| Discovered | Point estimate | 0.512 | 0.456 | 100.0% |
| Discovered | Simultaneous LCB | 0.528 | 0.469 | 75.7% |
| One-shot | Point estimate | 0.453 | 0.379 | 79.6% |
| One-shot | Simultaneous LCB | 0.489 | 0.420 | 61.2% |

For interpretation only, two annotators apply a multilabel scheme to the same 800 traces as Appendix C.2.1 (Cohen's κ = 0.71). Noise, contradiction, or low confidence characterize 73–84% of the respective R6, R7, R8 traces; 82% of R1 has sufficient evidence and 68% of R5 an unresolved hop. These labels never enter routing. R2 is both low-coverage and high-contradiction. Across the low-coverage diagnostic subset (R2–R5), the re-entry probability is p = 0.312, giving 0.44 expected wasted visits (Eq. 12).

## B.3 Ported reuse controllers and pipeline repetition
**Covers:** chunk 09, Section B.3 rollout reuse, ported controllers, independent pipelines

Rollout reuse controls: The reported P1 pipeline executes its five exact workflows and control on all 5,000 general-domain evaluation questions under fixed per-question seeds. Ports compare routers over this same intervention set. Each independently constructed pipeline freezes its library and certification decisions before evaluation. A previously computed continuation is reused only when the question, complete serialized workflow prompt, executor, decoding configuration, budget, and seed are identical. A change to any of these settings requires a new execution, and functional labels never determine reuse.

Ported controllers: Ports share candidates, executor, retriever, top-3 evidence, registry, decoding, budgets, and questions. Similarity reuse selects the recommendation-cluster centroid nearest the frozen E5 question embedding, without admission testing or abstention. Success-ranked reuse retains candidates whose discovery-trajectory success fraction exceeds the pooled base rate, then selects the highest. Executor selection presents all five descriptions, selected actions, use conditions, question, and passages; the executor chooses or declines. In Table 2, the query-keyed ports intervene on every question, with success ranking 0.008 F1 below similarity ranking. Executor selection declines 18.6% and trails state routing by 0.032 F1. The success-ranked port operationalizes the credit mismatch in §3.3; its lower F1 agrees with the weak success–gain rank correlation. Executor selection is the system-level counterpart of §3.1, testing whether the executor can choose from explicit workflow descriptions after observing the evidence.

Independent pipeline construction: Unlike the fixed-harness runs in Appendix C.1, three pipelines redraw discovery trajectories, regenerate recommendations and clusters, redraw growing/certification splits, and re-estimate gains and bounds. Corpus, retriever, pool sizes, |W| = 5, d_max = 3, support thresholds, one-sided 95% level, λ = 0.1, and evaluation questions remain fixed. Each pipeline evaluates its own workflow objects under the rollout reuse controls above; P1 supplies the main results. Construction costs 27.8, 29.4, and 26.9 GPU-hours for P1, P2, P3. Across their 5,000-question evaluations, 80,000 new traces and 10,000 reused bare-control continuations cost 16.1 GPU-hours, bringing the robustness audit to 100.2. Table 10 separately reports one-pipeline adaptation, excluding test evaluation and robustness-only repetitions for all methods.

Table 14 caption verbatim (table body truncated in chunk):

> "Table 14: Exact continuation-reuse ledger. Each pipeline evaluates six arms over 5,000 fixed questions. Reuse requires an identical question, complete serialized prompt, executor, decoding stream, and budget. Independent reconstructions reuse only the shared bare-control arm."

Chunk ends mid-table at header row "Evaluation block | New | Reused | Reuse source"; no further Table 14 rows are present in this chunk.
