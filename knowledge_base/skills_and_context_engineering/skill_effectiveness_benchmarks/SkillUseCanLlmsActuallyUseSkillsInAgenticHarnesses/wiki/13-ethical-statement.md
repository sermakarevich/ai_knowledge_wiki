[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ethical Statement and Closing Matter
**In one sentence:** SKILL-USE is built only from public GitHub skills and open-source datasets under redistribution-permitting licences with no personally identifying information, uses informed and above-minimum-wage crowd annotators, runs in isolated containers with released rubrics and prompts for reproducibility, and is a measure of skill use rather than a safety or deployment-readiness certification — followed by frozen guideline and prompt figures (Figures 12–20, pp. 23–29).
## Key points
- SKILL-USE is built entirely from public GitHub skills and open-source datasets under licences that permit redistribution.
- The benchmark contains no personally identifying information.
- Human audits use crowd annotators who are informed of the research purpose and compensated above the local minimum wage.
- All runs execute in isolated containers.
- The authors release the rubrics and prompts so external reviewers can reproduce and audit the results.
- The benchmark measures skill use in an agentic harness and is explicitly not a certification of safety or deployment readiness.
- The closing pages list frozen guideline and prompt figures: skill-selection (Figure 12, p. 23), task-construction (Figure 13, p. 24), rubric-design (Figure 14, p. 25), skill attacker (Figure 15, p. 26), task reviewer and aggregator (Figures 16–17, pp. 26–27), and rubric reviewer, aggregator, and LLM-judge prompts (Figures 18–20, pp. 28–29).
---
## Ethical statement
**Covers:** Section G Ethical Statement

> "SKILL-USE is built entirely from public GitHub skills and open-source datasets under licences that permit redistribution, and contains no personally identifying information. Human audits use crowd annotators who are informed of the research purpose and compensated above the local minimum wage. All runs execute in isolated containers, and we release the rubrics and prompts so that external reviewers can reproduce and audit our results. The benchmark measures skill use in an agentic harness and is not a certification of safety or deployment readiness."

## Closing figures (Figures 12–20)
**Covers:** pp. 23–29, figure captions only

| Figure | Page | Caption as given in chunk |
|---|---|---|
| Figure 12 | 23 | Skill-selection guideline. Frozen rules governing which GitHub skill documents are admitted into the benchmark, including admission criteria, verification methods, and tier thresholds. |
| Figure 13 | 24 | Task-construction guideline. Frozen rules governing how each task must depend on its skill, forbidden leakage patterns in prompts, and requirements on assets and path resolution inside the sandbox. |
| Figure 14 | 25 | Rubric-design guideline. Frozen rules governing rubric item classification, verifier placement across the deterministic and semantic tiers, and safety constraints for automated verifiers. |
| Figure 15 | 26 | Skill attacker prompt. Per-constraint attack protocol used during the skill-selection filter to decide whether each proposed constraint is truly skill-specific, verifiable, triggerable, non-redundant, and gradable, together with the global scoring rubric and the accept/revise/reject verdict. |
| Figure 16 | 26–27 | Task reviewer prompt at initial debate round. |
| Figure 17 | 27 | Task aggregator prompt. |
| Figure 18 | 28 | Rubric reviewer prompt at initial debate round. |
| Figure 19 | 28 | Rubric aggregator prompt. |
| Figure 20 | 29 | The LLM-judge prompt. |

**Covers:** Section G Ethical Statement and Figures 12–20 (pp. 23–29); no other claims are present in the chunk.
