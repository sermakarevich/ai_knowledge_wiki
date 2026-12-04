[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Execution and Evaluation
**In one sentence:** Skill execution enacts a skill's policy π in the agent action loop with representation-dependent mechanisms (context injection, sandboxed code, learned parameters), and evaluation should use deterministic environment-verified harnesses such as SkillsBench rather than human grading.
## Key points
- Execution is defined as the stage where a skill's policy π is enacted within the agent's action loop.
- The execution model varies by skill representation: natural-language skills are injected into the context window, code skills are executed in sandboxed environments, and policy skills operate through learned parameters.
- CodeAct [42] represents agent actions as executable Python code rather than tool-calling JSON, improving expressiveness and verifiability of skill execution.
- Evaluation assesses whether a skill achieves its intended outcome reliably.
- Deterministic evaluation harnesses, where the environment itself provides ground-truth verification, are preferable to human grading for scalability.
- SkillsBench [32] operationalizes deterministic evaluation by pairing each of its 86 tasks with a deterministic verifier that checks environment state against expected outcomes.
- SkillsBench enables reproducible evaluation across 7,308 agent trajectories.
- Full evaluation treatment is deferred to §8.
---
## Execution
**Covers:** §4.4, Execution

Execution is the stage where "a skill's policy π is enacted within the agent's action loop."

Execution model by representation:

| Representation | Mechanism |
|---|---|
| Natural-language skills | Injected into the context window |
| Code skills | Executed in sandboxed environments |
| Policy skills | Operate through learned parameters |

CodeAct [42] "demonstrates that representing agent actions as executable Python code, rather than as tool-calling JSON, improves both the expressiveness and the verifiability of skill execution."

## Evaluation
**Covers:** §4.4, Evaluation

"Evaluation assesses whether a skill achieves its intended outcome reliably."

"Deterministic evaluation harnesses, where the environment itself provides ground-truth verification, are preferable to human grading for scalability."

SkillsBench [32] "operationalizes this principle by pairing each of its 86 tasks with a deterministic verifier that checks environment state against expected outcomes, enabling reproducible evaluation across 7,308 agent trajectories."

"We discuss evaluation in depth in §8."

**Covers:** §4.4 Execution and Evaluation
