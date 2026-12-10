> [[index|Wiki]] | [[summary|Summary]]

# SkillReducer: Optimizing LLM Agent Skills for Token Efficiency — Digest

## 1. [[wiki/01-skillreducer-overview|SkillReducer Overview: Token-Efficiency Problem for LLM Agent Skills]]

**In one sentence:** LLM coding-agent skills inflate context-window cost and dilute attention, so the authors motivate SkillReducer by quantifying that injection cost.

## Key points

- LLM-based coding agents rely on skills, described as pre-packaged instruction sets that extend agent capabilities.
- Every token of skill content injected into the context window incurs both monetary cost and attention dilution.
- Skill content is injected into context upon invocation, making the cost recurring per use.
- Because context tokens are expensive, this injection incurs significant costs.
- At current API pricing, a 10,000-token skill costs $0.03 to $0.15 per invocation.
- Teams with frequent agent usage can spend hundreds of dollars (sentence truncated in chunk).
- The authors state they conduct a large-scale study to understand the severity of this problem (study details truncated in chunk).

## 2. [[wiki/02-empirical-study-setup|Empirical Study Setup (arXiv:2603.29919v2 empirical)]]

**In one sentence:** An empirical study of 55,315 public skills finds systemic bloat — 26.4% missing routing descriptions, over 60% non-actionable body content, and reference files injecting tens of thousands of tokens — motivating the two-stage SkillReducer framework that achieves 48% description and 39% body compression with 2.8% quality gain.

## Key points

- The study analyzes 55,315 publicly available skills and finds 26.4% lack routing descriptions entirely, forcing blind body evaluation during routing.
- Over 60% of skill body content is non-actionable background or examples, and reference-heavy skills can inject tens of thousands of tokens per invocation.
- SkillReducer Stage 1 optimizes the routing layer by compressing verbose descriptions and generating missing ones via adversarial delta debugging.
- SkillReducer Stage 2 restructures bodies via taxonomy-driven classification and progressive disclosure, separating actionable core rules from supplementary on-demand content, validated by faithfulness checks and a self-correcting feedback loop.
- Evaluated on 600 skills plus SkillsBench, SkillReducer achieves 48% mean description compression and 39% mean body token reduction while improving functional quality by 2.8%.
- Benefits transfer across five models from four families with mean retention 0.965 and generalize to an independent agent framework.
- At equivalent token budgets, SkillReducer outperforms LLMLingua, direct LLM compression, truncation, and random removal in a controlled baseline comparison.

## 3. [[wiki/03-numeric-figure-fragment|Numeric figure fragment (Fig. 1 token-length distributions)]]

**In one sentence:** This chunk preserves only a garbled numeric fragment of Fig. 1 on token-length distributions of descriptions and skill bodies across three sources, plus the opening clause of a bimodal-quality-problem claim.

## Key points

- The chunk preserves the caption verbatim: "Fig. 1. Token-length distributions of descriptions and skill bodies across three sources."
- Panel (a) is labeled "Description Length (tokens)" with visible axis ticks at 0, 50, 100, 150, and 200.
- Panel (b) is labeled "Body Length (tokens, log scale)" with repeated visible tick labels of "10".
- The fragment lists the category labels "Example", "Template", "Core Rule", "Background", and "Redundant" without preserved values linking them to the distributions.
- The fragment contains the isolated numeric row "0 0 2 3 4 5" whose meaning is not recoverable from the chunk alone.
- The only prose claim is the truncated fragment "Our analysis reveals a bimodal quality problem. On one", which is cut off before any mechanism or evidence is stated.
- Because the chunk is garbled and truncated, no complete quantitative comparison or causal claim can be extracted beyond the caption, axis labels, and category names above.

## 4. [[wiki/04-umap-embedding-analysis|UMAP Embedding Analysis and Poorly Calibrated Skill Descriptions]]

**In one sentence:** Skill descriptions are poorly calibrated (26.4% missing, many overly verbose), only 38.5% of body content is actionable core rules, and UMAP+GMM clustering (k=5, silhouette 0.393) confirms the content taxonomy, motivating SkillReducer's three-stage debloating framework.

## Key points

- 26.4% of 55,315 Wild skills have no description at all, and 44.1% are either missing or under 20 tokens, yet these descriptions are loaded into the router's candidate pool on every invocation so the tokens are wasted on every call.
- SkillHub descriptions average 47.78 tokens but manual inspection reveals substantial non-routing content such as exhaustive feature lists, redundant trigger phrase enumerations, and usage examples that do not help the router distinguish the skill from competitors.
- From a stratified sample of 90 skills (30 per source, exceeding the 12–30 saturation threshold) yielding n=15,107 paragraph-level items, only 38.5% are core rules while 40.7% are background and 12.9% are examples.
- UMAP projection with GMM clustering (k=5, selected by silhouette score) yields five well-separated clusters aligning with LLM-assigned categories, with silhouette = 0.393 indicating moderate separation and structural grounding rather than pure classifier artifact.
- Among 55,315 Wild skills, 67.5% consist of a single SKILL.md, but 14.8% include reference files and 8.3% include scripts; for SkillHub skills with references, 100 skills contain 505 files totaling 1.67M tokens injectable regardless of task relevance.
- The three findings share a common root cause — absence of separation of concerns, mixing specification (core rules), documentation (background and examples), and data (templates and references) into monolithic files with no layered architecture.
- SkillReducer formalizes total invocation cost as Cost(s) = |s.d| + |s.b| + sum_{r in s.R} |r| (Eq. 1) and requires Cost(s') << Cost(s) subject to (1) routing equivalence and (2) functional retention, addressed by three targeted stages (description minimization, taxonomy-driven compression, cross-file dedup plus reference annotation).
- Stage 1 Phase 1 uses a simulated routing oracle O(d, Q, C) → {0,1} over test queries Q and candidate pool C (target + four TF-IDF cosine-similarity distractors + one LLM-generated adversarial shadow skill s_adv, order randomized per query), with DDMIN over semantic clauses requiring O(n log n) oracle calls to reach a 1-minimal set, followed by per-unit paraphrase and polish, plus Phase 2 real-environment validation.

## 5. [[wiki/05-missing-descriptions-symptom|F1 Symptom: 26.4% of Descriptions Missing]]

**In one sentence:** SkillReducer finds that 26.4% of skill descriptions are missing or too short (so the router never selects the skill while its tokens are still paid on every call), while other descriptions carry verbose non-routing content, requiring minimally sufficient descriptions via generating missing ones and compressing verbose ones to routing-essential content in Stage 1.

## Key points

- 26.4% of skill descriptions are missing or too short, paired with other descriptions containing verbose non-routing content.
- Too-short descriptions mean the router never selects the skill, yet tokens are wasted on every call.
- Too-long descriptions waste tokens on non-routing filler.
- The stated requirement is minimally sufficient descriptions: generate missing ones and compress verbose ones to only routing-essential content.
- F1 maps to Stage 1 of the pipeline (Routing Layer Optimization).
- For context, symptom F2 states only 38.5% of body content is actionable core rules, with 60%+ as background, examples, or templates, deferred via Stage 2 progressive disclosure.
- For context, symptom F3 states reference files load in full regardless of task relevance (up to 1.67M tokens across 100 skills), addressed by task-dependent loading with body–reference deduplication and routing metadata.

## 6. [[wiki/06-qval-trigger-mechanism|Qval Trigger Mechanism and Selective Restore]]

**In one sentence:** Stage 1 validates compressed descriptions with a real-agent Qval trigger check and restores up to three deleted units (falling back to the original on failure), generates descriptions for the 26.4% of skills with missing/short descriptions, and Stage 2 restructures monolithic bodies into an always-loaded core plus on-demand references.

## Key points

- `REALTRIGGER(q, d)` returns 1 iff deploying description `d` as a skill and issuing query `q` through the Claude Code CLI causes the agent to invoke the skill, detected via stream event parsing.
- Phase 2 builds `Qval = {q in Q | REALTRIGGER(q, s.d) = 1}` and accepts `dfast` only if every `q` in Qval also triggers under `dfast`; otherwise selective restore runs a maximum of three steps, and if restore fails the original description is used as fallback.
- Each restore step adds `u+ = arg max TRIGGER RATE(U* union {u}, Qval)` from deleted units `D = U \ U*` and returns `JOIN(U*)` as soon as all Qval trigger.
- Section V-C evaluates the two-phase design on 600 skills, where the selective restore mechanism achieves 100% routing preservation across all non-obsolete skills.
- For the 26.4% of skills with missing or short descriptions (≤40 tokens), the LLM extracts three routing signals from the body — (1) primary capability, (2) trigger condition, (3) unique identifiers — each in 20–40 tokens, validated through Phase 1's simulated oracle with Phase 2 real-trigger validation on a sampled subset.
- Stage 2 restructures each skill from a monolithic document into a core module `b*` (always loaded) and on-demand reference modules `R* = {r1*, ..., rn*}`, motivated by the taxonomy finding that only 38.5% of body content is actionable.
- The optimized cost is `Cost'(s) = |s'.d| + |b*| + sum_{r in Rused} |r|`, where `Rused ⊆ R*` are only the references the agent actually loads for a given task.
- Content classification segments the body into paragraph-level items in five categories — core rule, background, example, template, redundant — keeping only core rules always loaded, separating the rest into `examples.md`, `templates.md`, `background.md`, and discarding redundant items; if the LLM fails to produce a valid classification after three retries, the item defaults to core rule.

## 7. [[wiki/07-trigger-condition-clause|Trigger-Condition Clause]]

**In one sentence:** Gate 2 validates a compressed skill by running five diverse tasks under no-skill, original-skill, and compressed-skill conditions with hybrid deterministic/LLM-judge scoring and a retention metric, repairing failures through a bounded promote-to-core feedback loop, as illustrated by the marketing-strategy-pmm example.

## Key points

- Gate 2 generates five diverse evaluation tasks per skill, mixing "core-only" tasks answerable from the compressed core alone and "needs-reference" tasks requiring at least one reference module.
- Each task runs under three conditions: Condition D (no skill content, lower bound), Condition A (original body plus all references, baseline), and Condition C (compressed core with references accessible via read_file).
- Under Condition C the agent autonomously decides which references to load from when/topics annotations using a natively supported read_file tool, up to six tool calls per task.
- Scoring is hybrid: 52.3% of evaluations are code-execution tasks verified by assertion-based test scripts, and 47.7% are rubric tasks scored by an LLM judge against criteria derived from the original body.
- Compression uses DeepSeek-V3 while evaluation uses Qwen3.5, and the LLM judge is validated against the deterministic verifier on 1,646 overlapping tasks with Cohen's κ=0.939.
- A skill passes Gate 2 only if Retention(t) = 1.0 for all tasks, where Retention defaults to 1.0 when the original skill already fails and 19.8% of skills are excluded "ceiling" cases with D=A=C=1.0.
- The feedback loop promotes failed non-core items to core_rule in original uncompressed form, re-runs Gate 1 structural check without re-running it after promotion and re-runs Gate 2 on the expanded core, capped at two iterations but formally guaranteed to terminate in at most |I| − |Icore| steps.

## 8. [[wiki/08-token-reduction-results|Token Reduction Results (Mean Body −39.0%)]]

**In one sentence:** SkillReducer achieves 48.0% mean description-token reduction and 39.0% mean body-token reduction with 26.8% mean end-to-end input savings, scaling to 77.5% core reduction on wild skills at a one-time cost of ~$14–18 for 600 skills.

## Key points

- Stage 1 description compression achieves 48.0% mean token reduction (median 59.0%, 95% CI: [45.2%, 50.8%]) over N=600 skills.
- Directly compressed descriptions (N=171) achieve 56.5% mean reduction, while generated-then-compressed descriptions (N=429 with missing or short ≤40-token descriptions) achieve 44.6% reduction measured relative to the generated description.
- Stage 2 body compression achieves 39.0% mean token reduction (median 43.0%, 95% CI: [36.2%, 41.8%]), saving an average of ~1,000 tokens per skill.
- On SkillsBench (84 of 87 tasks successfully compressed), body tokens drop from 359K to 84K, a 75.0% mean per-task reduction, because curated skills have longer, more compressible bodies.
- On a stratified sample of 200 wild skills from 55,315 (198 successful), mean core reduction is 77.5% (median 81.5%), rising with length: 58.8% tiny (<500 tokens), 79.1% medium (1–3K), 89.1% large (>3K), and 95.8% extra-large (>10K tokens).
- Expected body cost using empirical core ratio ρ=0.383 and reference loading rate p=0.3 is (ρ + p(1−ρ)) · |s.b| = 0.568 · |s.b|, a 43.2% reduction before core compression, with confirmed mean end-to-end input savings of 26.8% and no output inflation (+1.7% mean, −0.3% median).
- Compression costs ~20–40 LLM calls per skill, or ~$14–18 for 600 skills at ~$0.3/M input tokens, a one-time expense amortized within a few hundred invocations per skill.

## 9. [[wiki/09-ablation-tables|Ablation Tables (Tables IV and VI)]]

**In one sentence:** At the same token budget SkillReducer (score 0.909, retention 0.949) significantly outperforms four baselines (p ≤ 0.003), and ablation shows taxonomy-driven classification is the key component while reference deduplication alone retains 1.000 and even beats the original.

## Key points

- Table IV baseline comparison (N=50, same token budget, one-sided sign tests on non-tied pairs): A (Original) score 0.921; C (SkillReducer) score 0.909, retention 0.949.
- Four baselines trail C: P (LLMLingua) 0.767 / 0.820 with W/T/L 28/16/6 and p <0.001; L (LLM direct) 0.866 / 0.918 with 19/26/5 and p = 0.003; T (Truncation) 0.791 / 0.845 with 27/17/6 and p <0.001; R (Random sent.) 0.694 / 0.750 with 38/10/2 and p <0.001.
- LLMLingua's low retention (0.820) reflects a mismatch where perplexity-based pruning discards operationally critical tokens while the taxonomy preserves all core rules.
- Table VI ablation (50 skills × 5 tasks): D (no skill) 0.559 / 0.596 / ∆A −0.380; A (Original) 0.939 / 1.000; C (Full pipeline) 0.926 / 0.987 / −0.012.
- Without taxonomy-driven classification (C4, compress all with no classify) retention drops to 0.919 (score 0.863, ∆A −0.076), a 6.8pp gap versus the full pipeline; C2 (body compress, no classify) is 0.882 / 0.940 / −0.056.
- Reference deduplication only (C3) is the safest component at 0.944 / 1.000 / +0.005, outperforming the original (0.944 > 0.939) because it keeps the full body untouched; description-only compression (C1) is 0.925 / 0.985 / −0.014 with negligible task effect.
- The Gate 2 feedback loop contributes: 38 of 600 skills (6.3%) triggered at least one feedback iteration, with 22 recovering in the first round and 9 of the remaining 16 in the second (31/38 = 81.6% total recovery).

## 10. [[wiki/10-diminishing-returns-finding|Diminishing Returns Beyond the First Iteration]]

**In one sentence:** Additional optimization iterations show diminishing returns because feedback-triggering skills are systematically harder, retention stays stable across compression levels, and compressed skills transfer across models and to OpenCode while 10.7% of skills are already obsolete.

## Key points

- Feedback-triggering skills are systematically harder, with longer bodies (2,990 vs. 1,673 tokens) and lower core-rule proportion (43.2% vs. 51.1%), suggesting diminishing returns beyond the first iteration.
- Retention stays in the range 0.910–0.956 from light (<20%) to aggressive (>80%) compression, with pass rates consistently above 80%, confirming aggressive compression does not systematically increase risk.
- Taxonomy classification is the key RQ3 component with a 6.8pp gap without it, and the feedback loop recovers 82% of failing skills.
- Cross-model evaluation on 30 skills across five models from four families shows retention from 0.939 (Qwen2.5-7B) to 0.986 (GLM-5), with a mean of 0.965.
- Cross-compressor validation keeps retention stable at 0.897 (Qwen3-max) and 0.874 (Qwen2.5-7B) vs. 0.896 (DeepSeek-V3), indicating structure-aware design rather than compressor capability drives quality.
- Cross-framework validation on 30 skills on OpenCode (v1.2.27) shows mean retention 0.944, consistent with 0.949 in the main baseline comparison, with compressed skills scoring 0.764 vs. originals at 0.751.
- Skill obsolescence affects 10.7% of skills in Stage 1 that did not trigger even with original descriptions, while condition D achieves 98.9% on SkillsBench and smaller models benefit most, motivating adaptive skill lifecycle management via Gate 2.

## 11. [[wiki/11-silhouette-score-case-study|Silhouette Score and marketing-strategy-pmm Case Study]]

**In one sentence:** The chunk uses GMM model selection at k=5 (silhouette 0.393) to support a five-category taxonomy and walks through the marketing-strategy-pmm skill where SkillReducer cuts description 87→32 tokens, body 2,543→540 tokens, and end-to-end invocation 12,019→540 tokens core-only, with quality gates and theoretical cost/convergence analysis bounding expected savings.

## Key points

- GMM model selection picks k=5 as the first local peak with silhouette 0.393, matching the five-category taxonomy (Fig. 5).
- Stage 1 description compression on marketing-strategy-pmm goes 87 → 32 tokens (63% reduction) by dropping redundant trigger phrases inferable from feature keywords.
- Stage 2 body compression goes 2,543 → 540 tokens (79% reduction), splitting off templates.md (327 tok), examples.md (684 tok), and background.md (602 tok) with routing metadata.
- Original external references go 9,476 → 6,691 tokens (29% reduction) via deduplication against the core plus routing metadata.
- End-to-end invocation drops 12,019 to 540 tokens core-only (96%), or to 7,231 tokens if all references load (40%), with Gate 2 scoreC = 1.0 vs. scoreA = 0.93.
- Quality safeguards (Gate 1 faithfulness, Gate 2 + up-to-two-iteration feedback loop, fallback) yield scoreC ≥ scoreA for 86.0% across 600 skills and 71.1% (27/38) after feedback; failures come from interleaved rules-in-examples and incomplete Gate 2 coverage.
- Theory gives E[Cost′(s)] = |s′.d| + α·ρ·|s.b| + Σ pj·|rj∗| with empirical ρ=0.383, α≈0.63, k≈2.1, p≈0.30 for ~0.426·|s.b| (57.4% body reduction best case, 30.9% conservative), bracketing the measured 26.8%–43.2% across 490 skills.

## The argument in five moves

1. Agent skills inflate per-invocation context cost, motivating a large-scale study of 55,315 public skills.
2. The study diagnoses systemic bloat — missing/verbose descriptions, only 38.5% actionable body content, and massive reference injection validated by UMAP+GMM taxonomy.
3. SkillReducer answers with two layers: Stage 1 delta-debugging description minimization with Qval real-trigger validation and selective restore, plus generated descriptions for missing cases.
4. Stage 2 restructures monolithic bodies into an always-loaded compressed core with on-demand references, guarded by Gate 1 faithfulness and Gate 2 task-based retention with promote-to-core feedback.
5. Evaluation shows 48% description and 39% body reduction with preserved or improved quality, beating token-matched baselines, transferring across models and to OpenCode, and scaling to wild skills — with diminishing returns beyond first iteration and 10.7% obsolescence motivating lifecycle management.
