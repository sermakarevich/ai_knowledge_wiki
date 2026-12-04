> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: SkillBrowser: Selective Skill Exposure for Scalable Skill-Using Agents

## Claims vs. evidence

- Claim: progressive disclosure fails at scale because metadata grows with the repository. Evidence is strong: Gold Load falls from 76.1 (K=4) to 48.7 (K=32) on MEDICALBENCH and from 71.2 to 7.1 (K=512) on THEOREM QA under fixed task and model.
- Claim: static retrieval misaligns with emergent capability needs. Evidence is solid: SkillGrep from the initial query reaches only ~31.7 Recall@5 on LOGIC BENCH and ~32.1 on CHAMP, while agent-side selection from the same candidates is near-perfect — the query, not the matcher, is the bottleneck.
- The Figure 1 contrast makes the mechanism legible: excessive metadata distracts progressive disclosure, while a noisy user query misleads one-shot retrieval — both failures precede any reasoning about what the solver actually lacks.
- Claim: SkillBrowser beats static retrieval and LLM selection. Evidence is statistically strong in aggregate: 78.59% vs 74.64% over static SkillGrep (N=11,736, p=1.46e-28) and 75.93% vs 72.82% over LLM Selection (p=4.41e-10); 23/30 wins over static SkillGrep, 26/30 over BM25.
- Claim: selective exposure protects already-solvable instances. Evidence is the paper's best result: micro-averaged UER 100.0% → 70.9% with accuracy 93.2% → 97.9%, wins in 18/20 unnecessary-exposure pairs.
- Claim: Meta-Skill + SkillGrep is the strongest configuration. Component evidence supports it: +1.76 points over static SkillGrep on average, concentrated on THEOREM QA (+3.88) and MEDCALC BENCH (+4.46), though with small drops on LOGIC BENCH and CHAMP (−2.60).
- Claim: SkillGrep is a better retriever. Ablation evidence is clean: GoldHit@5 drops 0.623 → 0.463 without dense retrieval and → 0.462 without capability/type signals, leading BGE/TF-IDF/BM25/Contriever on all six retrieval metrics.
- Caveat: the beneficial-exposure story is weaker than the headline. On beneficial instances GPT-5.4-mini and Gemini Flash-Lite show near-zero exposure and catastrophic drops (e.g. Gemini LOGIC BENCH 2.8% vs 66.2%, CHAMP 0.0% vs 83.3%); pooled accuracy still trails Gold Exposure 78.59% vs 80.52%.

## Genuinely new vs. repackaged

- Genuinely new: the Selective Skill Exposure (SSE) framing with a state-dependent ideal (`zi*`, `Ei*`) that neither progressive disclosure nor static retrieval can express, plus BER/UER diagnostics conditioned per model–benchmark pair.
- Genuinely new: the Meta-Skill control loop — no separate retrieve-or-not classifier, just a standing instruction letting the agent invoke SkillGrep mid-reasoning with a structured capability query (`qi`), changing both timing and query content.
- The structured intent schema (`qitext`, context, required/desired capabilities, I/O types, positive/negative preferences) is itself a contribution: it forces the agent to state the gap instead of restating the task.
- Repackaged: SkillGrep itself is competent engineering (BM25 + TF-IDF multi-view + bge-base dense + RRF + compatibility penalties) but standard hybrid retrieval; ablations show dense and capability signals matter while the compatibility penalty has negligible effect.
- Repackaged: the "Gold Exposure is not an upper bound" observation (beaten in 13/30 settings) restates the known result that extra context can derail otherwise-correct trajectories — the same mechanism behind the UER finding.
- Repackaged but useful: the ToolQA multi-step result (SkillBrowser 43–61% vs static 17–39%) confirms mid-trajectory retrieval matters for tool use, but echoes prior work on interleaved reason-and-retrieve agents rather than inventing it.

## Weaknesses and blind spots

- Need recognition is the single point of failure and is unsolved: models under-invoke on logic-like tasks that "look solvable," and the paper's own fix list (training, preference optimization, uncertainty modeling) is future work.
- The failure is model-dependent, not uniform: Qwen3/GLM families invoke usefully on MEDCALC/THEOREM QA while GPT-mini/Gemini-Lite collapse on LOGIC/CHAMP beneficial slices — so "does the agent ask for help?" is a property of the backbone, not the framework.
- Partitions are outcome-conditioned diagnostics, not intrinsic necessity labels; they drop two outcome groups (wrong–wrong, harmed-by-gold) and vary across runs, so BER/UER flatter a noisy construct.
- Static 26,262-skill corpus with no test of addition, removal, versioning, invalidation, or cross-session reuse — the "scalable repository" claim is really a fixed-corpus retrieval claim.
- Cost accounting is asymmetric: LLM Selection latency excludes its BM25 precompute while SkillBrowser includes the full online path (latency higher on all six benchmarks), and token savings hold on only 3/6 benchmarks for GLM-5.1.
- Hyperparameters (view weights, fusion weights, abstention threshold) are grid-searched on the dev set over the same corpus; generalization to a new skill distribution is untested, and ToolQA's 0.766 calls/trajectory with 5 loaded skills each is not obviously cheap.
- BER measures exposure to any retrieved skill, not gold-skill retrieval, so a high BER can mask wrong-skill loading; the 72.6% gold-in-call ToolQA rate is the more honest retrieval number.
- No failure analysis of what the agent does with five loaded candidates: selection among them, contradiction between them, and prompt-order effects are all unexamined yet load-bearing in production.

## Applicability

- Directly applicable wherever an agent holds tens to thousands of skills/tools: replace "inject top-k at turn zero" with "let the agent pull on recognized need," and measure both BER-like recall and UER-like disruption.
- The UER result generalizes beyond skills: any injected context (retrieved docs, tool schemas, memory) can harm solvable instances, so a default of selective pull beats unconditional push.
- For multi-step tool use the ToolQA gap (static ~20–30% vs SkillBrowser ~43–61%) is the number to quote when arguing for mid-trajectory retrieval over upfront shortlists.
- SkillGrep's indexing recipe (capability description, usage conditions, representative queries, schema views, contraindications) is a reusable template for making heterogeneous internal capabilities retrievable.
- The abstention mechanism (return nothing when hard constraints fail) deserves copying: a retriever that says "no valid skill" beats one that always fills top-k with distractors.

- **Relevance to my work**
  - AI/ML engineering: adopt the BER/UER split as a standard eval for RAG and tool-routing changes — report accuracy on helped vs. already-solvable slices, not just the mean.
  - Agentic systems: prototype a Meta-Skill-style pull loop (agent-emitted structured intent → hybrid retrieval → top-k load → abstain) instead of stuffing all tool/skill metadata into the system prompt.
  - Elisity data platform: index connectors, calculators, and query templates as SkillGrep-style skill cards (capability + usage conditions + positive/negative examples + I/O schema) so agents retrieve the right pipeline step mid-run rather than preloading every schema.

## What this changes

- Design default flips from push to pull: expose zero skill content until the agent articulates a capability gap; treat every unconditional injection as guilty until proven harmless.
- Retrieval queries should be written mid-trajectory from solver state, not copied from the user request — invest in query-rewriting/intent-construction more than in a stronger matcher over a bad query.
- Evaluation must include the "do-no-harm" slice: a method that gains +2 on hard cases but loses −5 on easy ones is a regression, and this paper gives the template for showing it.
- Expect a need-recognition gap on reasoning-heavy tasks and budget for it: confidence thresholds, explicit "could a tool help?" prompts, or fine-tuning — the retriever alone will not save you.
- Budget latency explicitly: online query generation + retrieval + loading cost more than precomputed shortlists on every benchmark, so selective access is an accuracy play, not a cost play, until invocation gets cheaper.

## Verdict

Strongest on what not to do (unconditional injection), weakest on reliable need recognition and live-repository scaling; the Meta-Skill + structured-index pattern is worth borrowing even where the full stack is not.
The open question is training agents to ask for help well — retrieval is ready, recognition is not. **trial**
