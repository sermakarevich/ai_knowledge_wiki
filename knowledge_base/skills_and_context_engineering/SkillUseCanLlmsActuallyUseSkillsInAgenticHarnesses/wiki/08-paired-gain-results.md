> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The paired gain turns from negative
**In one sentence:** Paired skill gain switches from negative to positive near an SU score of 0.5, so a partially followed skill hurts task completion while a closely followed operational recipe helps, and the paper's conclusion frames SKILL-USE as a Trigger/Compliance/Boundary benchmark showing skill use remains unsolved and harness-dependent.
## Key points
- Paired gain turns from negative to positive near an SU score of 0.5, marking the threshold between harm and benefit.
- Below 0.5, the model uses the skill partially or incorrectly and task completion drops below the no-skill baseline.
- Above 0.5, the model follows the procedure closely and the skill acts as a scaffold that raises completion.
- A partial procedure is worse than none because the model commits to a prescribed toolchain or format without carrying it through.
- The resulting artifact in the partial-following case is neither what the skill demands nor what the model would produce unaided.
- Adding a skill library is therefore not a free improvement; it pays off only when the model can execute the procedure.
- Payoff additionally requires that the skill supplies an operational recipe rather than a stylistic prescription.
- SKILL-USE pairs 79 real skills with 177 executable tasks across nine domains and evaluates eight frontier LLMs under two agent harnesses, with no configuration achieving reliable performance on all three axes of Trigger, Compliance, and Boundary.
---
## Paired gain threshold at SU 0.5
**Covers:** chunk lines 1–10

The chunk states the threshold and mechanism:

> "The paired gain turns from negative to positive near an SU score of 0.5."

| Condition | Behaviour | Outcome vs no-skill baseline |
|---|---|---|
| SU score below ~0.5 | Model uses the skill partially or incorrectly | Task completion drops below baseline |
| SU score above ~0.5 | Model follows the procedure closely | Skill acts as a scaffold that raises completion |

Verbatim mechanism for why partial use hurts:

> "A partial procedure is worse than none because the model commits to a prescribed toolchain or format without carrying it through, and the resulting artifact is neither what the skill demands nor what the model would produce unaided."

Practical implication stated in the chunk:

> "Adding a skill library is therefore not a free improvement; it pays off only when a model can execute the procedure and when the skill supplies an operational recipe rather than a stylistic prescription."

## Conclusion as given in the chunk
**Covers:** chunk lines 12–21

This paper introduces SKILL-USE, a benchmark for evaluating skill use in LLM agents under progressive disclosure. SKILL-USE decomposes skill use into Trigger, Compliance, and Boundary, and pairs 79 real skills with 177 executable tasks across nine domains. Using this benchmark, eight frontier LLMs are evaluated under two agent harnesses. The results show that skill use remains an open problem: no configuration achieves reliable performance on all three axes, and both scores and rankings depend on the harness rather than on the model alone. The analysis further indicates that the main gap is retrieval under progressive disclosure, and that within-scope skill use does not transfer to restraint on out-of-scope tasks. SKILL-USE is released together with its construction pipeline to support future work on training and evaluating agents that use skills reliably.

**Covers:** 08-the-paired-gain-turns-from-negative, paired-gain threshold and Conclusion section as present in the chunk
