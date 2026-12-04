> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: How to Evaluate Multi-Agent Systems with Promptfoo

Sources used: the digest and the four wiki pages only. Nothing here was checked against the original post or the web.

## Claims vs. evidence

- **Claim: the final answer alone cannot tell you if a multi-agent system did its job.** The evidence is a Mars Mission Control example (five agents) and two reader comments. One reader says a coordinator following a specialist's wrong advice is their most common failure. This is plausible and matches wide experience. But the comments are anecdotes, not measurements.
- **Claim: grading changes can move results more than model changes.** This is the best-supported point. The same saved outputs went from 43 to 99 complete passes out of 135 after grading corrections, with the answers unchanged. It is concrete, and it is a warning against trusting any single score.
- **Claim: three test scopes (agent, handoff, workflow) are needed.** The post argues this, but the replay used recorded specialist reports rather than fresh specialist runs. The model comparisons were single-agent. So the handoff and workflow scopes are described more than they are demonstrated.
- **Claim: configurations can be selected with a fixed policy.** The policy is: most complete passes, then median time, then lower reasoning effort. It was applied on nine cases per role. Mission Director scored 7/9, 8/9 and 8/9 at low, medium and high reasoning. One case is the whole difference, so these are provisional choices, not proof. The post says so itself, which is to its credit.
- **Claim: the references can be trusted.** The authors' reviews were Codex-assisted, not independent expert checks. The post admits this, but it weakens the "golden dataset" idea it teaches.
- **Claim: the judge was calibrated.** Not shown. A reader asked how many reviewed cases were needed, and no answer is given. Also, 27 judgments came from a provider cache, so they were not fresh observations of judge consistency.

## Genuinely new vs. repackaged

**Repackaged (well known):**
- Evaluate at several levels (unit, integration, end to end). The three scopes are this idea applied to agents.
- Write success criteria first, include cases that should fail, and use the simplest grader that works.
- Keep a held-out set separate from the development set.
- LLM judges need calibration against human labels.

**Genuinely useful framing:**
- The "agentic episode" as the unit: decisions, tool calls, evidence and final state, not just the text.
- A written success contract with per-agent and whole-system parts, reviewed by the product owner.
- Case provenance (versions of the app, tools and rubric) stored with each case.
- Separating outcome grading from execution behavior. A run can give a good answer and still break a tool-call limit, and a single score hides that.
- Recording whether each answer or judgment was generated, read from a local cache, or served by provider caching.
- Treating "I created a ticket" as not completion. Assert the final state.

Most of the value is in carefully applied discipline and in the war stories (43 to 99, the stale judge cache), not in new methods.

## Weaknesses and blind spots

- **Tiny samples.** Nine cases per role cannot separate configurations. No confidence intervals, no repeat runs shown.
- **Non-determinism is under-treated.** Agents vary between runs. The digest shows no repeated trials per case, so a pass may be luck.
- **Simulated domain.** Mars Mission Control is a clean, well-bounded toy. Real systems have messy tools, stale data and ambiguous goals.
- **Replay limits.** Recorded specialist reports freeze the part of the system where handoff errors come from. That tests the coordinator, not the interaction.
- **Circular review.** Codex helped build the system, the cases and the reviews. Errors that the same model family makes are likely to be shared.
- **Vendor context.** Promptfoo is now part of OpenAI, the example uses the OpenAI Agents API, and Codex is the helper. The advice may fit that stack better than others. This is my inference, not something the post claims.
- **Cost and latency.** Median time is a tiebreaker, but there is no token or money accounting for the evals themselves.
- **Security and safety.** Nothing about adversarial inputs, prompt injection through tool results, or red teaming.
- **Calibration answer missing.** The post teaches calibration but gives no numbers for how much is enough.

## Applicability

Good fit for any system where one agent hands work to another and the answer depends on evidence from tools. The method is tool-agnostic: only the adapter and the fixture format depend on Promptfoo.

**Relevance to my work**
- **AI/ML engineering:**
  - Reuse the case format (input, expected behavior, provenance) for any LLM eval, even single-agent.
  - Version the rubric and keep original grades, so regrading never silently rewrites history.
  - Keep a held-out set that never guides a fix.
  - Use `jev` for cheap, calibrated judgments where a judge is needed, and check it against reviewed labels first.
- **Agentic systems:**
  - Directly applies to `af` workflows on Temporal: grade the whole run (tool calls, handoffs, final state), not only the last message.
  - Assert end state, such as a file written in the right folder or a job submitted and finished, not the agent's claim.
  - Record at the boundary where jobs and tool calls happen, so runs can be replayed.
  - Separate "output correct" from "followed the recipe".
- **Elisity data platform:**
  - Agents that query the data lake with `athena` need cases where the tool returns partial, filtered or stale data. The judge must be told which facts the tool actually returned.
  - Check that numbers in answers come from real query results, with checked calculations in the reference.
  - Check permission and scope boundaries, for example tenant or asset access, as explicit assertions.
  - Reference answers need review by someone who knows the network and security data, not only a model.

## What this changes

- I would stop reading a single pass rate as a quality signal. I would ask what the grader was, which version, and whether answers were regraded.
- I would write the success contract before building any eval, including one response that should fail.
- I would add a "completed state" assertion to every workflow eval that creates or submits something.
- I would log per-run cache status (generated, local cache, provider cache) so judge consistency is not overstated.
- I would run several trials per case before trusting a difference between configurations. This goes beyond what the post does.
- I would keep a small untouched validation set, and review references with a human expert.

## Verdict

A practical, honest field report. Its main strength is the careful list of measurement traps. Its weakness is thin evidence: small samples, a toy domain, replayed handoffs, and Codex-assisted review. The ideas are mostly known good practice, packaged around the agentic episode and the success contract. Take the checklist and the lessons, but do not copy its conclusions about configurations. Promptfoo itself is replaceable; the method is what matters.

**trial**
