> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discussion, Limitations, Transferability, and Prompt Reference
**In one sentence:** VMAO's orchestration-level verification improves completeness (3.1 to 4.2) and source quality (2.6 to 4.1) on 25 market-research queries but is limited by completeness-not-accuracy verification, error propagation from poor decomposition, 8.5× token cost, and single-family (Claude) evaluation, with domain-agnostic components and fully specified prompt/config appendices pointing to future work.
## Key points
- LLM-based verification evaluates completeness rather than accuracy and "cannot independently establish its truth," so it may miss subtle factual errors or hallucinations even when a claim is present and sourced.
- Poor query decomposition propagates downstream: if the planner misframes a sub-question, the verifier may accept a well-sourced but irrelevant answer.
- The system costs 8.5× tokens relative to a single agent (850K vs. 100K tokens), which may be prohibitive for latency-sensitive or cost-constrained settings.
- All experiments use a single model family (Claude), so effectiveness with other LLM families remains untested.
- Core components — DAG decomposition, verification, and replanning — are domain-agnostic and should transfer to legal discovery or scientific literature review with appropriate agent and tool configuration.
- Future work lists learning-based stop conditions trained on execution traces, component-level ablations, diverse model-family evaluation, and human-in-the-loop verification for high-stakes queries.
- Conclusion reports that on 25 market-research queries the largest gains are on open-ended queries requiring multi-dimensional synthesis, and open questions remain around component contributions, cross-family/domain generalization, and scalable evaluation methodology.
---
## Limitations
**Covers:** Limitations section (beyond Sec. 5.3 evaluation caveats)

- LLM-based verification may miss subtle factual errors or hallucinations, as it evaluates completeness rather than accuracy.
- Verbatim: "the verifier can confirm that a claim is present and sourced, but cannot independently establish its truth."
- Poor query decomposition can propagate errors downstream: "if the planner misframes a sub-question, the verifier may accept a well-sourced but irrelevant answer."
- Cost: 8.5× token cost relative to a single agent (850K vs. 100K tokens); stated as potentially prohibitive for latency-sensitive or cost-constrained settings.
- Generality: all experiments use a single model family (Claude); effectiveness with other LLM families remains untested.

## Transferability and Future Work
**Covers:** Transferability and Future Work section

- Core components — DAG decomposition, verification, and replanning — are domain-agnostic.
- Should transfer to domains like legal discovery or scientific literature review with appropriate agent and tool configuration.
- Future directions stated in chunk:
  1. Learning-based stop conditions trained on execution traces.
  2. Component-level ablation studies to isolate the contribution of each framework element.
  3. Evaluation with diverse model families.
  4. Human-in-the-loop verification for high-stakes queries.

## Conclusion (Sec. 7)
**Covers:** Section 7 CONCLUSION

- Presented VMAO, coordinating specialized LLM agents through a Plan-Execute-Verify-Replan loop.
- On 25 market research queries, improves answer completeness from 3.1 to 4.2 and source quality from 2.6 to 4.1 (1–5 scale) compared to single-agent baselines.
- Largest gains on open-ended queries that require multi-dimensional synthesis.
- Interpretation: "orchestration-level verification—where an independent model evaluates whether collective agent results satisfy the original query—is an effective coordination mechanism for multi-agent systems."
- Key open questions remain around component-level contributions, generalization across model families and domains, and scalable evaluation methodology.
- Implementation will be released upon publication.

## Appendix A — Prompt Templates
**Covers:** Appendix A PROMPT TEMPLATES (simplified core prompts with input specs, decision rules, JSON schemas)

- Stated as simplified versions of the core prompts, each with structured format (input specifications, decision rules, JSON output schemas).

| Prompt | Input | Rules / Criteria | Output JSON |
|---|---|---|---|
| Planning: "You are a query planner. Decompose complex queries into sub-questions for specialized agents." | Original query, conversation context, available agents | RAG First (always search internal knowledge base first or in parallel); Maximize Parallelism (independent questions simultaneously); Minimize Dependencies (only when results feed into other questions); Be Specific (clear, answerable scope) | `sub questions` array + explanation; sub-question fields: id, question, agent type, dependencies, priority, context from deps, verification criteria |
| Verification: "Verify if the sub-question has been adequately answered with proper metadata." | Sub-question, verification criteria, result, dependency results | Completeness (all aspects addressed?); Evidence Quality (multiple sources? cross-referenced?); Metadata (source attribution filename/URL/date present?); Specificity (concrete facts/numbers vs vague claims?); Contradictions (conflicts between sources?) | verification status (complete / partial / incomplete), completeness score (0–1), missing aspects, confidence, recommendation (accept / retry / escalate) |
| Replanning: "Determine next actions based on verification results." | Original query, execution plan, completed/incomplete results, iteration count | Critical Rule: "MUST include ALL incomplete sub-question IDs in retry list."; completeness > 0.8 → synthesis (done); incomplete results exist → add ALL to retry sub questions; completeness 0.5–0.8 → add new sub questions to fill gaps; contradictions → add queries targeting different sources; iterations ≥ max → empty lists (done) | retry sub questions, new sub questions, explanation |
| Synthesis: "Synthesize results from multiple agents into a concise, well-cited answer." | Original query, sub-question results, verification summary | Required structure: 1. Executive Summary (2–3 sentences with key metrics); 2. Key Findings (5–8 bullets with source citations); 3. Analysis (2–3 paragraphs connecting insights); 4. Conclusions (confidence level and limitations); Citation Format: `[source - section/URL, metadata]` | answer, key findings, confidence, sources, gaps |

## Appendix B — Configuration Parameters
**Covers:** Appendix B CONFIGURATION PARAMETERS, Table 5

- Default parameters used in experiments; stated as tunable for different quality-latency tradeoffs.

| Parameter | Default | Description |
|---|---|---|
| max iterations | 3 | Maximum replanning iterations |
| token budget | 1M | Maximum tokens before stopping |
| ready threshold | 0.8 | Completeness ratio for synthesis |
| high confidence | 0.75 | Confidence threshold for early stop |
| diminishing returns | 0.05 | Minimum improvement to continue |
| max concurrent | 3 | Parallel agent executions |
| agent timeout | 600s | Per-agent timeout |
