> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Snowflake Cortex Analyst: Behind the Scenes

## Claims vs. evidence
- **Claim: 90%+ SQL accuracy on real-world use cases.** Evidence is weak: no dataset size, question distribution, accuracy definition, or error bars given in digest/wiki.
- **Claim: ~2x more accurate than single-shot GPT-4o.** Comparison is asymmetric: a full agentic stack with semantic model and retrieval vs. a single-shot baseline without that context.
- **Claim: ~14% higher than another market text-to-SQL solution.** Evidence is missing: unnamed competitor, undisclosed suite, no reproducibility path; blog promises details in a future post.
- **Claim: guardrails at every step prevent hallucinations.** Mechanism is plausible (classification gating, compiler checks, correction loop), but no hallucination rate before/after is reported.
- **Claim: multiple LLMs beat one because strengths differ (time concepts vs. multi-level aggregation).** Intuitive, but no ablation showing which model wins which slice or whether a single best model + better prompting would close the gap.
- **Claim: semantic models bridge business vocabulary to ETL schemas.** Strongest supported claim: concrete mechanisms listed (synonyms, descriptions, metrics, filters, literal mapping USA example) directly address known text-to-SQL failure modes.
- **Claim: logical-schema then post-processing boosts accuracy.** Plausible abstraction tactic, but no isolated lift number; complexity-hiding benefit is asserted, not measured.
- **Net:** architecture is well-specified, evaluation is vendor-internal and marketing-framed; treat accuracy multiples as directional, not portable.
- **Missing control:** no result without semantic model vs. with it, so the headline 90%+ cannot be attributed to any single stage.
- **Temporal caveat:** author/date listed as Aug 14, 2024 with Llama/Mistral-era models; single-shot GPT-4o baseline is already dated relative to current reasoning models.

## Genuinely new vs. repackaged
- **Genuinely useful synthesis:** semantic model as enforced contract (exposed columns, canonical metrics, filters, synonyms, usage instructions) rather than raw-schema prompting.
- **Genuinely pragmatic:** verified queries from human analysts retrieved at query time — brings human-in-the-loop curation into generation, not just into training data.
- **Genuinely pragmatic:** literal retrieval via semantic search for value mapping (e.g., USA vs. United States of America), naming a common production failure most demos ignore.
- **Smart composition, not novel science:** ensemble of diverse SQL generators + synthesizer/fuser agent mirrors standard ensemble + rerank/fuse practice.
- **Repackaged:** classification, feature extraction, and tailoring prompts by question type is feature-routing — good engineering, long predates agents.
- **Repackaged:** compiler-based syntax/semantic check + LLM fix loop is execute-and-repair, standard in code agents and SQL agents alike.
- **Repackaged:** two-step logical-to-physical SQL generation is view/semantic-layer abstraction applied to prompting.
- **Label note:** calling staged pipeline stages agents is generous; most stages are single-pass classifiers/retrievers/generators, with only correction + synthesizer behaving agentically.

## Weaknesses and blind spots
- **No benchmark transparency:** internal BI-style suite is undescribed; no public Spider/BIRD-style anchor, no train/test leakage discussion, no confidence intervals.
- **No cost/latency accounting:** multi-LLM generation + retrieval + compiler loop + synthesizer implies high token and time cost; no p50/p95, no caching or early-exit strategy.
- **Semantic-model authoring cost ignored:** defining synonyms, metrics, verified queries, and filters is expert labor; no guidance on cold start, maintenance, or drift when schemas change.
- **Ambiguity handling is refusal-heavy:** rejecting ambiguous/non-SQL questions and suggesting alternatives is safe but risks low coverage; no data on false-refusal rate or user acceptance.
- **Governance gaps:** no discussion of access control, row-level security, PII masking, audit of generated SQL, or how verified queries avoid privilege leakage.
- **Evaluation gaps:** no breakdown by joins, time intelligence, period-over-period, ranking, nested aggregation; no failure taxonomy beyond invented entities/functions.
- **Model opacity:** Llama/Mistral versions, sizes, hosting, fine-tuning vs. prompting, and fallback policy are unspecified; reproducibility is impossible.
- **Footer chunk is noise:** second wiki page confirms part of the source scrape is pure marketing boilerplate, a reminder to discount surrounding page copy.
- **No multi-turn story:** classification and synthesis assume single questions; no handling of follow-ups, corrections, or dialogue state is described.
- **No human-factors evidence:** suggested-alternative questions and trust claims lack usability data or adoption metrics from business users.

## Applicability
- **Core transferable pattern:** do not prompt on raw warehouse schemas; ship a curated semantic layer with synonyms, canonical metrics, and allowed filters first.
- **Retrieval before generation:** seed generation with verified exemplar queries and resolved literals; this targets the two most embarrassing enterprise failures: wrong metric definition and wrong string literal.
- **Route then generate:** lightweight feature extraction (time-series, period-over-period, rank) to select tighter prompts beats one giant instruction block that models forget.
- **Generate-diverse then fuse:** sample from heterogeneous models/prompts, repair with compiler, then synthesize one final query rather than trusting first draft.
- **Gate aggressively:** explicit ambiguous/non-answerable classifier with suggested-answerable alternatives is better UX than confident wrong SQL.
- **Relevance to my work**
  - **AI/ML engineering:** adopt verified-query retrieval + literal resolution + compiler repair loop as standard text-to-SQL harness; add ablation logging per stage to measure lift, cost, and latency.
  - **Agentic systems:** copy the narrow-pipeline-over-autonomous-agent lesson — deterministic routing, tailored prompts, and a fuser beat open-ended tool loops for precision tasks; reserve true iteration for repair only.
  - **Elisity data platform:** highest leverage is a versioned semantic model for identity/device/policy entities (canonical metrics, synonyms for SOC vocabulary, safe filters); pair with admin-curated verified queries and strict refusal paths where wrong SQL means wrong access decision.

## What this changes
- **Shifts text-to-SQL from model to system problem:** accuracy comes from context engineering, retrieval, and verification, not from swapping in a larger LLM.
- **Makes semantic layer mandatory:** self-service analytics without governed metric definitions and literal maps should be treated as unsafe by default.
- **Normalizes refusal as feature:** declining ambiguous questions is positioned as trust-building, not coverage failure — important precedent for high-stakes domains.
- **Does not change:** need for independent evaluation; vendor-internal 2x/14% claims without artifacts should not move build-vs-buy decisions alone.
- **Practical change:** any serious SQL copilot roadmap now needs exemplar store, literal resolver, SQL compiler sandbox, and per-feature prompt variants in addition to the LLM.
- **Does not justify model choice alone:** Llama/Mistral mention reads as platform positioning; the reliability argument would hold with other capable models given the same scaffolding.
- **Raises the bar for demos:** future text-to-SQL claims should be expected to report gated-vs-answered rate alongside accuracy, not accuracy alone.

## Verdict
- **Useful as architecture blueprint, weak as proof:** mechanisms are concrete and portable, numbers are not independently verifiable.
- **Biggest risk if copied naively:** underestimating curation and latency costs — semantic models rot, verified queries go stale, and multi-candidate synthesis is expensive at scale.
- **Biggest win if copied well:** fewer wrong-metric and wrong-literal incidents, which are the trust-killers in business-facing analytics and security-adjacent platforms.
- **Action:** prototype the semantic-model + verified-query + literal-retrieval + repair-and-fuse loop on one Elisity domain, benchmark against single-shot baseline with cost/latency tracked, before committing.
- Call: **trial**
