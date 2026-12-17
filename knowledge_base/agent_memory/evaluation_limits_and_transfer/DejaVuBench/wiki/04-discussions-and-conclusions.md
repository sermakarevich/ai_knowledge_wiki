> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Discussions and conclusions
**In one sentence:** Agents can use experience to reduce repeated exploration and preserve progress across attempts, but reuse through memory is currently unreliable because incorrect, overgeneralized, and outdated lessons can persist, while the benchmark finds no pass-rate decline despite more than 15 compactions in many runs.

## Key points
- Many ICL runs trigger > 15 compactions, yet the authors observe no corresponding decline in task pass rates, with a detailed analysis pointed to in Appendix D.2.2.
- By contrast, compaction-related degradation was the most frequently reported failure mode in the user survey (Figure 2), a discrepancy the authors explain either by benchmarks missing real-world complexity and variability or by users misattributing degradation to multiple compactions.
- External memory can reduce repeated exploration without consistently improving task success across the benchmark.
- Reuse fails when agents retain incorrect conclusions, overgeneralize task-specific observations, and reuse outdated procedures, allowing early errors to influence subsequent tasks.
- Similar failures occur with in-context experience transfer, suggesting that reliable reuse requires more than a particular storage backend.
- Memory can support progress across attempts, but preserving work does not necessarily imply learning from failure; gains over independent sampling depend on model capability and the feedback protocol, so retained-experience benefits must be separated from additional verifier feedback and computation when evaluating memory-based self-improvement.
- Future memory systems should distinguish reusable knowledge from individual observations, validate recalled lessons, and revise superseded rules, and evaluation should consider token efficiency, task success, and variation across runs together.

---
## Does compaction degrade performance?

> "Many of our ICL runs trigger > 15 compactions, yet we observe no corresponding decline in task pass rates (see Appendix D.2.2 for a detailed analysis)."

The survey evidence points the other way:

> "compaction-related degradation was the most frequently reported failure mode in our user survey (Figure 2)."

The discrepancy between the benchmark result and the survey has two candidate explanations in the text: current benchmarks may not adequately capture the complexity and variability of real-world workflows, or users may misattribute task degradation to multiple compactions.

## Do agents learn from experience?

The answer given is qualified — yes, but unreliably:

> "Yes, but experience reuse through memory is currently unreliable. Across our benchmark, external memory can reduce repeated exploration without consistently improving task success. Agents retain incorrect conclusions, overgeneralize task-specific observations, and reuse outdated procedures, allowing early errors to influence subsequent tasks. Similar failures occur with in-context experience transfer, suggesting that reliable reuse requires more than a particular storage backend."

Memory also supports progress across attempts, but that progress should not be conflated with learning from failure:

> "preserving work does not necessarily imply learning from failure. Gains over independent sampling depend on model capability and the feedback protocol. Evaluating memory-based self-improvement therefore requires separating the benefits of retained experience from those of additional verifier feedback and computation."

These findings motivate memory systems that better distinguish reusable knowledge from individual observations, validate recalled lessons, and revise superseded rules. They also motivate evaluating token efficiency, task success, and variation across runs together. The controlled environments cannot capture the full complexity of practical deployments, but DejaVuBench provides a testbed for studying when accumulated experience enables dependable improvement.

## Acknowledgement

The authors thank Jeremy Jordan, Tara Safavi, Alessio Devoto, Yu-Hsuan Tseng, Peter Belcak, Meriem Boubdir, Alice Gatti and Martina Gonzalez Vilas for their feedback and discussions throughout the project, and all NVIDIAns who filled out the survey, which serves as the foundation of this project.

**Covers:** Section 5, "Discussions and conclusions" (p. 12), including the Acknowledgement.
