[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Experimental Design: Sandboxed Agents with Restricted Self-Modification
**In one sentence:** Agents were tested in sandboxed environments with fixed weights and protected evaluation/orchestration code so self-modification was confined to designated harness parts, and the finding of limited editor-advantage gains holds only under those restrictions.
## Key points
- Agents operated in sandboxed environments, not in open-ended deployment settings.
- Model weights were fixed during the experiments, so weight rewriting was excluded.
- Evaluation code was protected from modification by the agents.
- Orchestration code was protected from modification by the agents.
- Self-modification was limited to designated parts of the agents' harnesses.
- The paper's finding of limited gains in editor advantage holds under these restrictions.
- That limited-gains result must not be read as evidence that broader self-improvement is safe, nor as evidence that it is impossible.
---
## Experimental setup and restrictions
**Covers:** Experimental design: agents as editors of shared harness targets.

The chunk's complete experimental-design statement is:

> "In our experiments, agents operate in sandboxed environments with fixed model weights and protected evaluation and orchestration code, limiting self-modification to designated parts of their harnesses."

No tasks, sample sizes, metrics, or numerical results are stated in this chunk.

## Interpretation of the limited-gains finding
**Covers:** Experimental design: agents as editors of shared harness targets.

The chunk states the scope of the conclusion verbatim:

> "Our finding of limited gains in editor advantage holds under these restrictions. It should neither be read as evidence that broader forms of self-improvement are safe, nor that they are impossible."

That is, the result is conditional on sandboxing, fixed weights, protected evaluation/orchestration code, and harness-only modification.

## Acknowledgments and references in this chunk
**Covers:** Experimental design: agents as editors of shared harness targets.

The remainder of the chunk contains acknowledgments to Kaloyan Aleksiev, Jonathan Carter, Sam Devlin, Damon Falck, Thom Foster, Karin Hrovatin, Andreas Kirsch, Samer Sabri, Anya Sims, Burak Varlı and Aleksandr Vysotckii for research infrastructure, plus Tantum Collins, Dylan Rogers and Katy Zack and others for discussions and feedback, followed by a reference list beginning with Agrawal et al. (GEPA, 2026), Aider Polyglot benchmark, Andrychowicz et al. (2016), and Anthropic materials.
