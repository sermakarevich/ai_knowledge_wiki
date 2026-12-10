> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Not Every Workflow Helps: Discover, Verify, and Assemble Workflows for Agentic RAG

## Claims vs. evidence

- **Claim 1: workflow utility reverses with post-retrieval evidence.** The paper defines Workflow Reversal as sign change in `G(w|e)` across evidence states, plus Success Mismatch and a Noise Amplification Loop.
- **Evidence: strong for the diagnostic.** In a 601-question annotated audit, targeted retrieval helps D-hop (+0.186) but harms D-noise (−0.147), while denoising shows the mirror pattern. The class contrasts are 0.390 and 0.318 against opposite repairs.
- Executor-derived signals reach only 0.601 deficiency AUC versus 0.861
for evidence coordinates, and 28.1% five-way workflow-choice accuracy
versus 47.2% for evidence state, supporting the need for state gating.
- **Claim 2: paired, evidence-gated verification fixes reuse.** REMEDY-RAG reports 50.8 macro F1 and 46.3 EM across five QA benchmarks with frozen Qwen3-8B, +10.9 over the 0.399 bare protocol and above CW-GRPO at 49.7.
- **Evidence: strong within its harness.** Gating one global workflow raises F1 0.470 to 0.503; regional selection reaches 0.528. Simultaneous certification retains six of eight leaves with LCBs 0.077–0.163 and rejects R1 and R4 at −0.027 and −0.022, lifting F1 from 0.512 to 0.528.
- Paired-bootstrap gain over CW-GRPO is +1.56 points, 95% CI [0.73, 2.41],
Holm-adjusted p < 0.001; three reconstructions reach 50.8, 51.5, and 51.0
with routing agreement 0.82 and 0.74.
- **Claim 3: cheaper adaptation.** The frozen pipeline uses 8,000 construction questions versus 25,600 for trained baselines, and 27.8 versus 139.8 GPU-hours, an 80.1% reduction.
- REMEDY-RAG+RL reaches 53.3 F1 at 101.0 GPU-hours, 27.8% below CW-GRPO, with 24.4% lower per-query generation-and-retrieval cost and 24.3% of queries assigned no intervention.
- **Evidence accounting caveat.**
The boundary excludes shared indexing and test evaluation, which is fair,
but robustness, diagnostic, and context-control workloads sit outside the headline total.
- **Claim 4: transfer without retuning.** The 8B-built map gains +5.3 on OTT-QA and +4.1 on MedHop over CW-GRPO, and +6.2 on Qwen3-32B and +5.3 on GPT-5.4 over their bare protocols.
- Recertification lifts GPT-5.4 from 60.1 to 61.2 versus 61.8 for full reconstruction, recovering most of the target-discovered gain without target rollouts.
- **Transfer caveat.**
Cross-executor rows recompute Conf on the target, so transfer is not purely zero-touch;
BrowseComp-Plus long-horizon gains have intervals including zero and are hedged as potential only.

## Genuinely new vs. repackaged

- **Genuinely new: incremental-gain deployment criterion.** Utility `U = Acc − λC` with `λ = 0.1` and conditional gain `G(w|e)` against a matched no-guidance full-registry control makes "better than doing nothing here" the admission test, not success rate, similarity, or executor confidence.
- **Genuinely new: independent simultaneous certification.** A depth-three policy tree maximizing sample-weighted positive gain is frozen before a disjoint certification fold with Šidák LCB `G_cert − 2.49·s` over eight assignments and a 120-pair support floor.
- This is stricter than point-estimate routing, dev-threshold gates, and mean-gain ranking,
which the N1 and cross-map audits show fail harmful-admission and tail-loss budgets.
- **Genuinely new: certified-map reliability framing.** The N1 audit fixes 1% harmful-admission, 10-point tail-loss, and two-thirds coverage before test outcomes are opened; only simultaneous-LCB passes all three.
- At matched 75.9% coverage it adds 3.67 conditional utility points over mean ranking and cuts regressions 3.8% to 0.7%, severe regressions 1.5% to 0.1%, tail loss 13.41 to 4.71.
- **Repackaged with a twist: Discover.** De-instantiated recommendations embedded with frozen E5 and clustered by spherical k-means into five workflows extends ExpeL, AWM, SkillRL, ProcMEM, and SkillGen.
- The twist is pairing discovery with region-conditioned admission rather than global ranking;
one-shot libraries reach only 0.489 F1 versus 0.528 with Discover under the same verification budget.
- **Repackaged: executor post-training.** GRPO under the frozen map is standard policy optimization; the contribution is showing the verified harness improves learning, with adherence 91.4% to 96.8% and test F1 0.528 to 0.551 on three benchmarks.
- **Consolidation, not invention: harness controls.** Fixed DPR-2018 snapshot, E5 retriever, eight-operation registry, matched seeds, and temperature 0.2 deployment decoding are careful experimental hygiene rather than theory.

## Weaknesses and blind spots

- **Narrow task envelope.**
English text QA only, top-3 retrieval, fixed eight-operation registry, five-workflow library.
- Multilingual, multimodal, conversational, and different tool interfaces are explicitly unverified
and would require new workflow representations and evidence features.
- **Evidence-state fragility.**
SNR is a discovery-pool CDF percentile; Cov and Con are distilled DeBERTa heads
trained on 1,600 Qwen3-8B teacher states with Spearman 0.87 and 0.83.
- Larger shifts require recalibration, and target transfer keeps SNR/Cov/Con frozen
while only Conf is recomputed, so source bounds do not certify target gains.
- **Partition budget ceiling.**
Depth three is the largest reliably supported partition at this budget:
depth two loses 2.1 F1 by merging R3/R4/R5, depth four loses 0.4 F1
with three leaves below the 120-pair floor despite positive point estimates.
- Eight candidates add only 0.3 F1 with two pruned for occupying no certified region;
coverage stays near 75.7% rather than growing with library size.
- **Cost metric is narrow.**
Primary `C` counts generated tokens plus `κ = 5` retrievals, not full serving cost.
- State-extraction overhead is about 9.7 ms or 0.12% of budget, but input-token inflation
lives outside `C` and appears only in separate ledgers and GPT-5.4 API accounting.
- **High-confidence regions remain unresolved.**
R1 and R4 cover 24.3% of three-benchmark queries with higher Conf and revert to ∅.
- Fallback improves their subset F1 by 6.6 points, which validates caution
but leaves a quarter of traffic unguided and latency-utility variants unchanged.
- **Reproducibility nuance.**
Reconstructions agree on performance (50.8, 51.5, 51.0, mean 51.1 ± 0.4)
with routing agreement 0.82 and 0.74, yet exact-specification agreement is 0/5.
- The paper correctly claims performance repeatability, not rule identity,
but operators should expect different learned guidance across rebuilds.
- **Weaknesses consolidated.**
No amortization of offline adaptation over query volume, no primary latency-billed admission,
and Pareto-safe admission trades −1.27 accuracy points for small API and latency savings
without a clear recommendation for when that trade is acceptable.

## Applicability

- The method fits settings where retrieval quality varies across queries,
executor calls are expensive, regressions are costly, and historical traces exist.
- Examples include enterprise QA, support copilots, and grounded agents
over heterogeneous corpora with conflicting or incomplete evidence.
- It fits less well where evidence is uniformly good or uniformly absent,
tool sets change frequently, latency dominates token cost,
or non-English and multimodal evidence dominate.
- Adoption cost is moderate: one probe plus lookup at test time,
but offline paired rollouts (32k growing plus 16k certification continuations)
and a frozen encoder pipeline must be maintained and recertified on change.
- **Relevance to my work**
  - **AI/ML engineering:** adopt the paired-gain plus simultaneous-LCB pattern as a template for gating any prompt, skill, or router change.
  - **AI/ML engineering:** ship only region-conditioned improvements with positive lower bounds, not higher mean scores or higher success rates.
  - **Agentic systems:** reuse the four-coordinate evidence-state probe (relevance, coverage, contradiction, closed-book confidence) as cheap pre-routing triage.
  - **Agentic systems:** default to no intervention in high-confidence sufficient-evidence states and reserve retrieval for missing-hop states.
  - **Elisity data platform:** apply certified workflow maps to network-policy and device-posture QA over noisy inventory and docs, where contradiction and coverage vary by site.
  - **Elisity data platform:** retain the workflow library across model upgrades but recertify admission per deployment, exactly the paper's modular rule.

## What this changes

- Trajectory success can no longer justify skill deployment.
Success–gain Spearman is 0.02 on discovered cells and 0.08 on hand-designed cells,
while success tracks base success at 0.67–0.75, so credit must come from paired ablations.
- Executor self-selection is insufficient.
Executor-chosen routing trails state routing by 3.2 F1 points,
and query-only routers trail by 2.0–3.7 points even with larger capacity.
- Routing therefore needs post-retrieval features, not pre-retrieval query embeddings
or self-reported confidence alone.
- Paired supervision is more sample-efficient than outcome regression.
At 1,500 growing questions paired routing beats outcome routing at 4,000
while using 62.5% fewer questions.
- Retaining paired covariance cuts the estimate-to-LCB margin from 3.98 to 1.53 points
and raises positive-region admission from 30.7% to 99.4%.
- The practical rule is transfer structure but rebind certificates:
keep workflows and trees across executors and domains, recompute confidence,
and recertify admission rather than rediscovering procedures.

## Verdict

- Strengths are real: exacting paired controls, disjoint certification,
prespecified reliability budgets, honest null calibration with 4.7% false admission at 95%,
and cross-map checks showing LCB beats mean ranking on all three reconstructions.
- Limits are binding: English QA, frozen retriever and registry, narrow cost model,
and a quarter of queries falling back to no intervention.
- Headline numbers therefore do not generalize by assertion,
but the certification machinery generalizes as a process.
- For production RAG and agent teams, copy the verification protocol
before copying the five specific workflows.
- **trial**
