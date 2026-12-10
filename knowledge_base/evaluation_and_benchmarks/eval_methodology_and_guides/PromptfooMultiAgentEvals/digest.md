> [[index|Wiki]] | [[summary|Summary]]

# How to Evaluate Multi-Agent Systems with Promptfoo — Digest

## 1. [[wiki/01-evaluating-multi-agent-systems|Evaluating Multi-Agent Systems: Scope, Tooling and Success Criteria]]

**In one sentence:** Judging a multi-agent app means grading whole "agentic episodes" (decisions, tool calls, evidence, outcome) at three scopes (agent, handoff, workflow) against a written success contract, using Promptfoo as runner and Codex as helper, shown on a five-agent Mars Mission Control example.

## Key points
- The core question is "did the system do the job?", and the final response alone cannot answer it: a coordinator may follow a specialist's wrong advice, a specialist may reason well from incomplete evidence, and capable agents may together repeat work, miss a handoff, or declare success too early.
- The evaluation unit is an agentic episode: a task unfolding through decisions, tool calls, returned evidence and a final answer or state change. Graders check whether the agent retrieved the right evidence, respected authority and budget, made supported decisions and reached the required outcome.
- Promptfoo (open source, part of OpenAI after the March 2026 acquisition) provides test cases, assertions, recorded outputs and scores, and a web viewer; Codex helps inspect the app, build recording/replay code and investigate failures. The engineering team still defines success and correctness evidence.
- The running example is a five-agent Mars Mission Control simulation built with the OpenAI Agents API: Mission Director, Life Support, Power & Thermal, Weather & Navigation, Risk Review. Each role needs its own cases and grading criteria.
- Evidence is connected under constraints (for example a crew return depends on mobility, communications, power and a hazard deadline), so the eval must check retrieval, calculations, handoffs and authority boundaries, not only the recommendation.
- Step 1: map one representative task end to end and write success criteria at two levels (per-agent contribution and whole-system outcome), plus constraints (permissions, deadlines, tool budgets, required evidence) and at least one plausible response that should fail. The product owner reviews the contract before it becomes a grader.
- Step 2: use three test scopes (individual agent, handoff, complete workflow). Competing configurations get the same input, e.g. a frozen set of specialist reports for the coordinator, and passing component tests do not prove the workflow works.
- In the replay, consultation tools returned recorded reports, not fresh specialist runs, which limits what the component test shows. Model-selection comparisons were single-agent; a separate end-to-end follow-up exercised the final team on new simulated conditions.

---

## 2. [[wiki/02-record-interactions-and-reviewed-cases|Record Realistic Interactions and Build Reviewed Cases]]

**In one sentence:** Record real agent episodes at the application boundary, turn them into reviewed cases (input, expected behavior, provenance), wire them to Promptfoo through an adapter, grade with the simplest check that enforces each requirement, and calibrate the judge and diagnose failures by layer before trusting any score.

## Key points
- Instrument the application at the boundary where requests and tool calls occur, so you keep what the agent actually received; capture task, role instructions, model and reasoning setting, tool definitions, tool calls and evidence, final output, errors, elapsed time, usage, and the initial state needed for replay.
- Every case has three parts: Input (task, starting context, state, tools), Expected behavior (required outcomes, acceptable alternatives, evidence requirements, material mistakes), and Provenance (source of the case, application/tool/rubric versions).
- A recorded answer can be wrong; a "golden" dataset needs expectations grounded in business rules, authoritative sources, checked calculations, or expert decisions. A stronger model can draft references, but its confidence does not certify labels. The authors' reviews were Codex-assisted, not independent expert adjudication.
- Once a case guides a prompt, tool, or rubric repair it joins the development set and no longer gives untouched validation evidence, so keep some representative cases out of development.
- The Promptfoo adapter (a custom provider) loads the fixture, isolates or resets state, applies model and reasoning settings, runs the agent with bounded time and tool use, and saves the result with its trace; timeouts and tool failures still count as attempts.
- In the authors' project, an answer passed semantic review but exceeded a declared tool-call limit, so the full episode failed; a single overall score would have hidden why.
- The same saved outputs went from 43 to 99 complete passes out of 135 after grading corrections, with answers unchanged: a changed measurement, not better model capability.
- A provider cache reused 27 earlier judgments despite a CLI-level cache setting; these were not fresh observations of judge consistency, so record whether each answer and judgment was generated, retrieved locally, or served by provider-side token caching.

---

## 3. [[wiki/03-problems-and-lessons-for-new-projects|Problems and Lessons for New Projects]]

**In one sentence:** Each problem found in the investigation (unreviewed references, missing tool facts, false recovery, shifting grades, tool-use limits, confusing reports) should be designed out of a new eval from day one, then the application hardened, configurations compared under a fixed decision policy, the assembled system checked, and Codex given a bounded task.

## Key points
- Recorded responses and stronger-model references still need review, because a plausible answer can violate a refund policy, an engineering constraint, or a business rule; keep observed answers separate from reviewed expectations.
- A judge may see facts a tool never returned; record the exact tool results received and tell the judge which facts were available, since filters, permissions or stale records can make a reasoning failure look like an evidence problem.
- Creating a ticket, submitting a job, or proposing an action is not completion; assert the required final state and any observation window, not the agent's claim.
- Regrading unchanged answers changed the leaderboard, so calibrate against reviewed examples, version the rubric, and retain original grades.
- Mission Director passed 7/9 cases at low reasoning and 8/9 at both medium and high; nine cases per role support provisional choices only, not statistical superiority.
- Selection policy: complete passes first, then median episode time on ties, then lower reasoning effort; all five selections met an exploratory gate of at least 8/9 complete passes.
- Grade outcome and execution behavior (tool-use and authorization rules) separately; a successful outcome can coexist with rejected calculator calls or weak recovery.
- Keep the hardening loop bounded: reproduce the defect, fix the responsible layer, add an offline regression, version the changed contract.

---

## 4. [[wiki/04-comments|Comments (2)]]

**In one sentence:** Two readers confirm the article's core ideas: a coordinator following a specialist's wrong advice is a common failure that only whole-episode grading reveals, and separating answer quality from workflow compliance plus deliberately failing runs makes evals trustworthy.

## Key points
- Rishita Sharma says a coordinator following a specialist's wrong advice is the failure they hit most often.
- Each agent looked fine when tested alone, yet the final answer was wrong because of what got passed between agents.
- Grading the whole episode instead of only the last message is what showed Rishita where the system broke.
- Rishita asks an open question: how many reviewed cases were needed before the judge felt calibrated enough to trust? The chunk gives no answer.
- netproxy calls out grading answer quality and workflow compliance separately, because a pass rate can hide an expensive or non-compliant path.
- netproxy finds the section on deliberately failing runs useful: "seeing how an eval breaks is the fastest way to trust it."
- The blog page lists the post as Oct 2, 2026, 18 min read, 133 views, from "Latent Thoughts" (2 posts).

---

## The argument in five moves

1. A multi-agent app cannot be judged by its final answer alone, so the unit of evaluation becomes the whole agentic episode, graded at agent, handoff and workflow scope against a written success contract.
2. Real episodes are recorded at the application boundary and turned into human-reviewed cases with input, expected behavior and provenance, so the tests rest on realistic, trusted references.
3. The application is wired into Promptfoo, using the simplest grader that can enforce each requirement and calibrating any LLM judge before trusting it.
4. Failures are investigated layer by layer, and the problems found (unreviewed references, missing tool facts, false recovery, shifting grades, tool-use limits) become concrete lessons for new projects.
5. The eval then drives hardening and fixed-policy comparison of configurations, with Codex given only bounded evaluation tasks while the team keeps ownership of success criteria.
6. Readers' comments confirm the central point: a coordinator following a specialist's wrong advice is common and only whole-episode grading exposes it.
