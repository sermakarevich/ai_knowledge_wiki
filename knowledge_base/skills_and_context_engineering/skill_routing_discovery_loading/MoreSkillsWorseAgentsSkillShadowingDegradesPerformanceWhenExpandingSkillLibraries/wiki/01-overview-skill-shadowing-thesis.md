[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# More Skills, Worse Agents? Skill Shadowing Thesis
**In one sentence:** Expanding a skill library from oracle helpful skills to a 202-skill library drops agent pass rate by up to 21%, and that drop decomposes into skill shadowing (wrong-skill selection, the dominant and only significant effect, up to 68% of degradation) versus context overhead (small and indistinguishable from zero).
## Key points
- Skill libraries let agents load task-specific instructions on demand so non-expert users solve domain tasks without knowing which skills exist or how they work.
- Scaling from a small set of known-helpful (oracle) skills to a 202-skill library degrades pass rate by up to 21%, and by 21% averaged across both models in the authors' experiments.
- The paper defines library-induced degradation as the pass-rate drop between loading only known-helpful skills and loading the full library.
- The drop is decomposed by conditioning on skill invocation into skill shadowing (agent selects wrong skills more often as the library expands) and context overhead (enlarged context degrades execution even when selection is correct).
- Upper bounds are derived on both effects, and both empirical estimates and bounds show shadowing grows with library size while context overhead remains small and indistinguishable from zero.
- Skill shadowing accounts for up to 68% of degradation and is the only statistically significant effect; selection failure, not enlarged context, is the primary bottleneck.
- Shadowing example: in the mario-coin-counting task, the `video-frame-extraction` skill description superficially matched the query better than the helpful skill and was invoked in ALL 26 trajectories.
- Wrong skills are more dangerous than wrong tools because skills use broad overlapping natural-language descriptions and inject plausible-but-wrong reasoning treated as authoritative, whereas wrong tool calls produce detectable structured errors.
---
## Abstract: degradation thesis and decomposition
Paper by Hongwen Song, Song (Vinson) Wei (Databricks Inc.), arXiv:2605.24050v2 [cs.SE] 23 Jun 2026.

Verbatim framing:

> "Skill libraries allow LLM agents to load task-specific instructions on demand, letting non-expert users solve domain-specific tasks through natural language without knowing which skills exist or how they work. However, performance degrades as libraries grow—by up to 21% when scaling from a small set of helpful skills to a 202-skill library."

> "we propose to decompose the pass rate drop by conditioning on the skill(s) invocation—which skills the agent selects during a trajectory—into two effects: skill shadowing, where the agent selects wrong skills more often as the library expands, and context overhead, where the enlarged context degrades execution even when selection is correct."

> "Our empirical estimates of the effects and their upper bounds both show that the skill shadowing effect grows with library size and significantly contributes to the performance degradation, whereas the context overhead effect remains small and indistinguishable from zero."

Keywords: Agent skills, Agent degradation, Skill libraries, Skill selection, Skill shadowing, Context overhead.

## Introduction: why more skills hurt
- Skills are self-contained packages of instructions, scripts, and reference documents that inject domain expertise into context; now an industry standard (Anthropic Agent Skills open format with Atlassian, Stripe, Figma directory; OpenAI same SKILL.md convention for Codex).
- Compositional premise: assemble dozens of skills and the agent autonomously selects the right one from plain language (e.g. "check why this customer's cluster is slow"); Voyager incrementally builds a retrievable library by embedding similarity and HuggingGPT selects among thousands of expert models by description.
- Prior work evaluates skills one at a time (authoring, retrieval, marginal gain over no-skill baseline); tool-use evidence warns selection accuracy drops from above 90% with fewer than 30 candidates to 13.6% with 11,100, and in-context selection "could completely fail" with numerous options.
- Skills amplify failure modes: natural-language descriptions with broader, overlapping scope than typed tool schemas, and a wrong skill injects plausible but incorrect reasoning treated as authoritative, versus wrong tool calls yielding detectable errors (type mismatch, missing parameter, API error code).
- On SkillsBench, Figure 1 shows monotonic pass-rate drop loading progressively larger libraries versus only oracle skills, averaged across 38 (task, model) pairs with 95% percentile-bootstrap CI.
- Contributions: use skill invocations as observable intermediate state to exactly decompose degradation into shadowing and context overhead with upper bounds (§3); experiments show shadowing dominates at up to 68% and is the only significant effect (§4).

## Formulation: skill-augmented agents and trajectory
- Skill-augmented agents select and load instruction sets from a shared library; unlike tool invocation (executes code, returns computed result), skill invocation injects instructional text and the agent drives execution with base tools guided by it.
- Definition 1 (Skill): triple Si = (ni, di, bi) — name, natural-language description, body (full instructions/examples); interface (ni, di) is the only information visible at selection; body withheld until invoked.
- Definition 2 (Skill library): finite set S = {S1, ..., Sl}.
- Definition 3 (Agent): Aθ LLM that each turn selects an action conditioned on observation, history, task q, and skill descriptions {(ni, di)}; actions are Skill(ni), base-tool call (e.g. file read, shell command), or termination signal.
- Definition 4 (Agent context): `C(q, S) = q, D(S), D(S) = {(ni, di)}` (Eq. 1); fully determined by task and library and the only input varying across experiments (§4).
- Definition 5 (Task): triple T = (q, r, v) — query, reference solution demonstrating solvability, verifier deterministic test suite; agent observes only q.
- Trajectory has three phases: Phase 1 context loading (q and D(S), bodies withheld); Phase 2 skill invocation over bounded turns where Skill(ni) appends bi and base-tool calls return results, possibly invoking multiple skills with distinct set I ⊆ S observed alongside context and final output; Phase 3 output (completion signal or limit, final artifact evaluated by v).

**Covers:** Abstract + §1 Introduction + §2–§2.2 formulation (chunk 01-more-skills-worse-agents-skill-shadowing)
