[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Introduction: Token Cost vs Token Waste
**In one sentence:** The paper argues token consumption and token waste are different quantities, and introduces a unified trace–identify–verify framework that finds 41–46% of agent reasoning removable without breaking task performance.
## Key points
- Token cost (the overall bill) and token waste (tokens useless and removable in the trajectory) are distinct: a long trajectory can be necessary while a short one can still waste tokens on repetition or redundant tool calls.
- Prior work on agent economics mostly reports aggregates — token usage, latency, overall monetary cost — which show how much computation was used but not how much was necessary.
- Cutting total tokens is risky: it can remove reasoning and interaction the task needs while leaving removable content in place.
- The framework has three stages — tracing, identifying, verifying — and connects heterogeneous benchmarks/harnesses with only a few lines of code, normalizing trajectories into a common representation.
- Identification uses an LLM-as-a-Judge (LLMaJ): it records and normalizes complete trajectories, identifies removable spans, and maps spans back to the original trajectory for token-level measurement.
- Verification is interventional: marked spans are removed, execution resumes, and changes in task outcomes and subsequent actions are measured.
- Online pruning experiments remove 41–46% of the model's reasoning while largely preserving task performance across two distinct agent benchmarks.
- System-level findings previewed here: waste varies more across tasks and agent settings than across models; reasoning and visible execution show different waste patterns; different harnesses introduce distinct inefficiency sources under the same model and task.
---
## Abstract and paper claim
The abstract states agents "may consume massive tokens across a wide range of tasks, but how many of those tokens are really necessary?" and notes prior work showed "unexpectedly high token costs" but lacked "a systematic way to identify and measure token waste".

The paper's stated contribution: "our framework transforms token waste into an actionable optimization signal, enabling researchers and practitioners to train more efficient models, design better reasoning strategies, and optimize agent harnesses toward reducing unnecessary computation rather than merely reducing token usage."

**Covers:** Abstract (arXiv:2611.07238v1 [cs.CL] 4 Nov 2026)
## From single-turn QA to multi-turn agents
Recent agents shifted LLM use "from single-turn QA-style interaction to multi-turn interaction with tools, environments, and the user". This is driven by the agent harness, "which wraps the LLM and orchestrates and standardizes what the model sees, what information is retained in memory, which actions it can take, and how observations are returned to the model".

A single trajectory "may involve many rounds of reasoning, responses, tool calls, and observations, consuming substantially more tokens than a conventional LLM query."

**Covers:** Introduction, multi-turn pattern and harness role
## Cost vs waste distinction
Verbatim footnote definition: "token cost refers to the overall bill, while token waste refers to the tokens that are useless and removable in the agent's trajectory."

Example given in the chunk: "a long trajectory may be expensive because the task genuinely requires extensive reasoning and multiple turns of interaction, whereas a shorter trajectory may still spend many tokens on repeating information or redundant tool calls."

On aggregates: existing studies "largely characterize agent efficiency with aggregated quantities such as token usage, latency, or overall monetary cost", which "quantify how much computation an agent uses, although they leave open how much of that computation was actually necessary."

**Covers:** Introduction, cost-vs-waste distinction
## Why measuring waste is hard
The chunk lists three challenges behind the question "how can we identify which parts of an agent trajectory are unnecessary and removable?":

1. Length alone is insufficient: "text that appears verbose may still contribute to a later agent turn, while a seemingly reasonable exploratory step may turn out to be unnecessary in hindsight."
2. Trajectories are heterogeneous: "different models and harnesses expose reasoning, responses, tool calls, and token accounting in different formats, which makes consistent measurement across systems difficult."
3. Appearance is not evidence: "identifying apparently unnecessary text is insufficient on its own, given that a meaningful notion of waste should be supported by evidence that removing the identified content does not significantly disrupt subsequent agent execution or task outcomes."

**Covers:** Introduction, measurement challenges
## Framework overview (Figure 1)
"As shown in Figure 1, the framework consists of three stages, namely tracing, identifying, and verifying. First, heterogeneous benchmarks and harnesses can be connected to the framework with only a few lines of code changes, and the resulting agent trajectories are normalized into a common representation across models, benchmarks, and harnesses. Second, token waste is defined as content that can be removed without eliminating useful work from the trajectory, and based on this definition, an LLM-as-a-Judge (LLMaJ) identifies" [chunk ends mid-sentence here].

Figure 1 caption (verbatim): "Overview of the proposed framework. The framework minimally instruments agent benchmarks, routes model interactions through a unified proxy for trajectory tracing, and uses LLM-based judges to annotate agent actions and identify token waste, followed by span-level verification and token measurement."

Figure 1 panels visible in the chunk: (a) benchmark patching with minimal patch (`tracer.install`, `tracer.trace`); (b) proxy-based tracking with normalize-and-forward and token accounting (uncached input, cache read, cache write, output); (c) LLM-as-a-Judge with utility/efficiency judges and waste-token verification ("Waste tokens = original − cleaned"); (d) intervention check — remove strict waste, resume execution, compare task success and next actions.

**Covers:** Introduction and framework overview (Fig. 1)
