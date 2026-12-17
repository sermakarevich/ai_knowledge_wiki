> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Can Coding Agents Build Search Engines?

## Claims vs. evidence

The central claim is narrow and well supported: coding agents can produce working search systems, but cannot yet autonomously engineer effective *and* efficient ones to a production standard. Evidence below is from the summary and wiki (47 tasks, 14 configurations, 658 single-attempt runs).

- **Absolute level is low, and not a scoring artefact.** Claude Fable 5.2 with Claude Code leads at 52.7 Score@1, the only configuration above 50; all eight open-weight models stay below 30 (best: DeepSeek V4.1 Flash 1017, 27.6). On 18 tasks scored by unrescaled raw metrics Fable 5.2 still averages only 53.8 and open-weight models 24.0, and five alternative aggregations reproduce the leaderboard (Spearman ρ 0.96–0.99).
- **Mostly works, rarely works well.** Of 658 trials, 82.2% produced a valid positive score, but only 21.4% reached 50 points and 2.3% earned full credit. Open-weight models scored zero 25.8% of the time versus 7.1% for proprietary models. Among 117 zero-score runs, 38 missed a quality threshold and 27 exceeded time/memory limits, against only 30 interface/execution failures — supporting the claim that most lost credit comes from design, tuning, and validation, not coding.
- **Tiers are robust, exact ranks are not.** Paired tests: the top five proprietary configurations beat every open-weight model and GPT-6 Luna at p < 0.001 on all 45 pairs, while 1–4 point within-tier margins (e.g. GPT-6.1 Sol 46.4 vs GPT-6 Astra 45.9, p = 0.855) are indistinguishable. Read tiers, not ordering inside them.
- **The proprietary lead is in systems design, not model recipes.** Leading proprietary agents beat open-weight models by roughly 20 points on Core Search Pipeline and RAG and by 29.0 points on embedding-vector tasks, but on Model Training the gap collapses: Kimi K3 scores 41.9, ahead of Fable 5.2 (39.0), near stage leader Claude Opus 5.5 (43.0). The Code gap is only +3.0 points; structured data is hardest for everyone (14-model mean 22.3).
- **Joint quality–efficiency optimisation separates agents most sharply.** On the five quality-gated efficiency tasks, Opus 5.5 (91.9) and Fable 5.2 (90.5) clear both gates, GPT-6.1 Sol drops to 52.7, and open-weight models peak at 31.2, because missing either gate earns zero. Examples are concrete: a filtered-ANN system returning all ten correct neighbours on every held-out query yet exceeding 15 ms on all of them; an 18.7× speedup scoring zero because nDCG@10 of 0.8876 missed a 0.89 floor.
- **Bottlenecks B1–B4 are evidenced qualitatively, quantified thinly.** B1 contract mismatch (returning ten pages where one suffices cut evidence-set F1 to 0.243; rescoring the identical ranking top-1 gave 0.578), B2 gate misses, B3 misused validation, B4 overfitting tiny public sets (40.4%–66.0% of runs for representative configurations). The case evidence convinces; the frequencies rest on LLM-judge voting over four configurations (see Weaknesses).
- **Agents can beat human references and can destroy good work.** Opus 5.5 beat the human-designed FollowIR-7B reference (harmonic p-MRR 0.1202 vs 0.1065) with a novel contrastive-pair design, and the top five proprietary agents exceed embedded reference anchors on 88.5%–100% of 26 anchored tasks. Conversely GLM 5.3 logged 0.9283 nDCG@10 in-sample after retraining on its dev queries, then fell to 0.8674 held-out, below the authors' 0.8863 reference policy. Both directions are real: validation discipline, not coding per se, is the deciding variable.
- **Cost varies far more than score.** GPT-6.1 Sol matches GPT-6 Astra at under one-fifth the cost ($250.79 vs $1,339.08 for 47 tasks); MiMo-V2.6-Flash costs $6.00 total for 15.3 points; Fable 5.2 costs $1,154.29. Score-only procurement conclusions are unsafe.

Two qualifying patterns are worth keeping in view. First, every model
scores lower on the 10 baseline-improvement tasks than on the 37
from-scratch tasks (proprietary mean 35.3 vs 43.2; open-weight 15.9
vs 22.3), while the proprietary–open-weight margin stays at roughly
+19 to +22 points across starting point, compute, network policy, and
provenance. Improving an existing system under a fixed reference is
harder — and more representative of production work — than building
greenfield, and the benchmark's greenfield skew flatters absolute
scores. Second, the reference-anchor comparison should be read with
its denominator in mind: matching each of the 26 embedded anchors
averages only 11.7 points, because normalized-gain tasks award zero
at the reference. Beating the anchor is therefore necessary evidence
of usefulness, not evidence of approaching expert quality; the raw-
metric tasks (53.8 for the leader) are the sterner test, and the
leader still only reaches about half of available credit there.

## Genuinely new vs. repackaged

**Genuinely new.** Search-Engine Bench is the first benchmark in this material requiring an agent to build and optimise a *complete* search system — indexing, retrieval, ranking, model adaptation, or multi-step RAG — rather than pass binary tests (SWE-bench lineage), tune an isolated component or kernel, or score a static precomputed run (BEIR/MTEB lineage). The novelty is in the design moves: outcome-driven tasks that fix held-out evaluation and resource gates while leaving architecture open; two-stage isolated execution (iterate in a restricted dev container, then rebuild and grade the exported deliverable in a fresh verifier on private queries, with artifact and trajectory compliance audits); and gated continuous scoring, Score@1_i = I[valid]·I[compliant]·g_i, including quality-gated efficiency regimes. Construction is also above standard: 47 tasks (31 pipeline, 8 model training, 8 RAG; six data types; 15 from production, 32 from recent papers), three-reviewer screening, deduplication by bottleneck, reference/defective/violating verifier tests, and two pilot rounds. Trajectory diagnosis — 42 lowest-scoring runs consolidated into B1–B4, then quantified — moves the paper from leaderboard to capability gaps.

**Repackaged.** The container machinery is Harbor/Terminal-Bench; metrics are standard IR (nDCG, recall, evidence-set F1); most research-inspired tasks reframe published benchmarks (STaRK, BRIGHT, FollowIR, Bi-metric, PAG) with the original method withheld. The gating formula and milestone/normalized-gain rescalings are conventional. B1–B4 are not search-specific discoveries: mismatched output contracts, ignored latency/memory budgets, leaky or stale validation, and overfitting a 3–8-example public set are generic ML-engineering failure modes. The contribution is demonstrating them, with receipts, in autonomous agents — valuable, but not new knowledge about methodology itself.

## Weaknesses and blind spots

- **Single-run protocol, no replication.** One attempt per task (Score@1) because a pass costs up to $1,339. Bootstrap CIs over 47 tasks capture task sampling, not agent run-to-run variance, and are wide (Fable 5.2: [46.0, 59.4]). Within-tier orderings and single-task anecdotes are noise-prone.
- **Model–harness confound.** GPT models ran under Codex CLI; Claude models and *all eight* open-weight models ran under Claude Code, subagents pinned to the same model. This compares model+harness+provider packages, not models; open-weight scores may partly reflect an ill-fitting harness. GPT-6 Luna (13.1) is a proprietary outlier dragging group means.
- **Bottleneck frequencies are circular and thin.** B1–B4 derive from the three lowest-scoring runs per configuration — a biased tail — then were scored for only four configurations by three low-reasoning LLM judges (GPT-6 Luna, Claude Haiku 5.5, Kimi K3; two are study competitors) under majority vote, with no human gold standard or inter-rater agreement reported here. Treat percentages as indicative, not measured rates, and draw no causal conclusions.
- **Heterogeneous rubric averaging.** The unweighted mean mixes raw, milestone, normalized-gain, and gated scores of deliberately different strictness; the authors concede averages reflect rubric strictness as well as difficulty. Rank-robustness checks rescue the ordering, but "52.7%" is normalised utility, not a completion rate, and the reference-anchor mean is only 11.7 points — so beating anchors on 88.5%–100% of anchored tasks is weaker evidence than it sounds.
- **Composition skews headline gaps.** Five efficiency tasks and three code tasks cannot support sweeping conclusions about those categories. Baseline-improvement tasks (10) are systematically harder than from-scratch tasks (37) for every model, yet are averaged together.
- **Contamination/circularity under-examined.** 32 tasks derive from recent papers, extracted with frontier agents; those problems and data plausibly appear in evaluated models' training corpora. Held-out queries reduce leakage but not prior familiarity.
- **Artefacts scored as failures.** Safety-refusal fallbacks (constrained-molecular-search) and endpoint HTTP 400s (GLM 5.3 on five image tasks) counted as zeros. Disclosed, but policy/infrastructure is conflated with engineering ability.
- **No human or scaffolded baseline.** No expert-with-1–6-hours comparison calibrates difficulty, and no ablation shows fixing B1–B4 (enforced contract check, mandatory stress set, end-to-end latency gate) recovers the lost points. The cheapest wins (top-1 rescoring doubling F1) suggest scaffolding may matter more than raw capability — exactly what this design cannot separate.
- **Partial production realism.** Single-A100, single-host, single-shot, 1–6 hour tasks omit distributed indexing, updates, query logs, relevance feedback, and supervised multi-day iteration. As a December 2026 snapshot of fast-moving named models, conclusions will stale quickly.

- **Verifier and hardware limits.** Stage 2 grading relies on pinned
  LLM judges for compliance audits (43 of 47 tasks) and open-ended
  answers, with three-judgment averaging and median-of-five timing to
  damp variance — sensible controls, but judge error itself is not
  quantified in this material, and a judge drawn from the same model
  families as the contestants invites correlated blind spots. All GPU
  results come from one A100-40GB configuration; latency-gated tasks
  (15 ms ANN, 0.8 s batches) may rank differently on other hardware,
  so efficiency conclusions are hardware-conditional.
- **Reasoning-effort and budget regime.** Every configuration ran at
  maximum reasoning effort within a 1–6 hour single attempt. That is a
  capability ceiling probe, not a deployment configuration: it neither
  measures cheaper/lower-effort routing nor the human-supervised,
  multi-attempt, multi-day iteration in which production search work
  actually happens. Extrapolating "agents cannot build search engines"
  to supervised team workflows overstates the finding; extrapolating
  the 52.7% to unattended production understates the risk.

## Applicability

**Relevance to my work**

- *AI/ML engineering:* Treat tiny public validation sets as format checks only. Evaluate on clean out-of-sample splits with the task's own metric, select checkpoints on a separate split, re-measure after every change (stale artifacts and warm caches misled real runs), and never trust in-sample scores after retraining on dev data (0.9283 → 0.8674). Build stress tests with novel query combinations before believing a perfect public score.
- *AI/ML engineering:* Derive the output contract from the scorer before optimising anything — evidence-set size, correct joins, complete spans, exact code lines — instead of defaulting to top-k; that one check was worth ~0.24 → ~0.58 F1 in one case. Co-design quality with latency and memory from the start, measured end-to-end under verifier-like conditions (cold paths, median latency, hard gates), not component-wise.
- *AI/ML engineering:* Delegate standardised work first. Model-training tasks (fine-tuning and contrastive recipes on a fixed backbone) are where open-weight agents already match frontier ones (Kimi K3 41.9 vs Fable 5.2 39.0); bespoke pipeline/vector infrastructure (quantisation, cache-aware layouts, pruning under gates) is where they trail by ~29 points. Sequence adoption accordingly.
- *Agentic systems:* Do not rely on agent self-validation — even the best configuration shipped unresolved validation defects in 53.2% of its runs (B3). Put discipline in the scaffold: enforced evaluation harness, regression gates, stale-output checks, and a held-out stress set owned by the infrastructure, not the prompt. The two-stage pattern (dev container → fresh verifier, exported deliverable only, trajectory audit) transfers directly to internal agent evaluation.
- *Agentic systems:* Route by task type and cost, not headline score. Near-equal scores existed at one-fifth the cost, six configurations form a $6–$1,154 Pareto frontier, and different models led on model training, efficiency, and individual data types. Budget for multiple attempts selected on an internal held-out set, since single-attempt variance is unmeasured here.
- *Elisity data platform:* Apply the two-stage pattern to retrieval features: public dev split for the agent, private held-out queries/corpora for grading, with latency, memory, and index-size gates enforced in CI — the same gates that zeroed otherwise-correct systems here (correct neighbours, 26 ms vs a 15 ms limit).
- *Elisity data platform:* Expect structured-data retrieval to be the weak point and staff it accordingly. Structured tasks were hardest overall (mean 22.3), and agents repeatedly retrieved the right tables/documents but produced wrong joins, incomplete evidence spans, or missing code lines. Verification must check the delivered artefact (join plan, complete evidence), not retrieval recall alone.
- *Elisity data platform:* For vector search under tight memory/latency budgets, plan specialist review: the widest tier gap (+29.0) was on embedding-vector tasks requiring low-level quantisation and cache-aware layouts rather than library wrappers. The RAG/memory tasks (agentic search, evolving personal memory, meeting-memory compression) likewise warn against template-fitting parsers that pass public examples and fail novel query combinations (8/8 public → 0/20 held-out in one case).

A concrete internal trial follows directly from the paper's method
and its failures. Pick two or three bounded components — a standard
embedding/reranker fine-tune, one structured table-retrieval task,
one latency-gated vector task — give the agent the output contract
and resource gates in writing, and grade only on a private held-out
set built by us, including novel query combinations absent from any
public examples supplied to the agent. Require the scaffold (not the
agent) to run end-to-end timing on a cold path, checkpoint selection
on a split the agent never trains on, and a regression check against
the incumbent component before acceptance. Run each configuration at
least twice to measure the variance this paper could not, log full
trajectories for a B1–B4-style review, and record cost per accepted
improvement rather than per attempt. Success criteria should be
tier-based and pre-registered — for example, matching the incumbent
on held-out quality under gates at lower cost — not a single-run
percentage. That design converts the paper's qualitative bottlenecks
into local, falsifiable acceptance tests.

## What this changes

- **The question reframed.** "Can agents code search?" is answered: yes, 82.2% of the time to a valid positive score. The production-relevant question is whether an agent can do systems-engineering judgment — contract alignment, constrained co-design, experiment hygiene, generalisation beyond toy validation. On current evidence, mostly no, and that gap is where human/scaffold effort must go.
- **Model selection becomes routing.** Tier-level differences are real (proprietary ≫ open-weight overall), but task-level leadership flips: open-weight models are competitive on model training and code, specific proprietary models lead on efficiency or vectors, and cost differences of 5× buy no score. Select per task class and budget, and re-check as models stale.
- **Benchmark/eval design for our own systems.** Copy the transferable machinery: held-out private evaluation, fresh-verifier rebuild, validity/compliance gates, quality-gated efficiency, trajectory audits, and paired statistics that separate tiers from noise. Avoid copying the weaknesses: replicate runs, separate model from harness, keep a human/effort baseline, and validate any LLM-judge panel against human labels.
- **Research and roadmap priorities.** Progress should be expected first where recipes are standard (model training), last where multi-stage co-design under hard gates is required. Funding agent work on long-horizon iteration, experiment design, and reliable feedback use — including external validation scaffolding — is better supported by this evidence than assuming scale or recipe tweaks close the gap. Cheap contract/validation fixes (top-1 rescoring, checkpoint discipline) should be harvested immediately in supervised workflows.

## Verdict

The paper is a credible, well-constructed benchmark whose headline — best agent 52.7%, open-weight below 30%, failures concentrated in contract alignment, gated quality–efficiency trade-offs, validation discipline, and tiny-set overfitting — survives its own robustness checks. Its weaknesses (single runs, harness confound, judge-based bottleneck frequencies, heterogeneous averaging, no human/scaffold baseline) limit causal and procurement claims, not the overall direction. For our work the actionable stance is supervised, scaffolded use: delegate standard model training and well-specified components behind external held-out gates, keep specialists on structured/vector/efficiency-critical design, and route models by task class and cost. Autonomous end-to-end search-engine building is not adoptable yet; dismissing agents entirely would waste the demonstrated 82% validity and near-frontier performance on standardised tasks.

**trial**
