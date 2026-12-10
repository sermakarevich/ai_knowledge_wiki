---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: How to Evaluate Multi-Agent Systems with Promptfoo

### Q1. Why is the final response alone not enough to judge a multi-agent system, and what is the "agentic episode"?
> [!tip]- Answer
> A coordinator may follow a specialist's wrong advice, a specialist may reason well from incomplete evidence, or agents may repeat work, miss a handoff, or declare success too early. The evaluation unit is therefore the agentic episode: a task unfolding through decisions, tool calls, returned evidence and a final answer or state change. See [[wiki/01-evaluating-multi-agent-systems|Evaluating Multi-Agent Systems]].

### Q2. What are the three test scopes, and why is each needed?
> [!tip]- Answer
> The scopes are the individual agent, the handoff, and the complete workflow. Competing configurations get the same input (for example a frozen set of specialist reports for the coordinator). Passing component tests do not prove the whole workflow works. See [[wiki/01-evaluating-multi-agent-systems|Evaluating Multi-Agent Systems]].

### Q3. What does Step 1, the success contract, contain?
> [!tip]- Answer
> Success criteria at two levels (per-agent contribution and whole-system outcome), plus constraints such as permissions, deadlines, tool budgets and required evidence. It also includes at least one plausible response that should fail. The product owner reviews it before it becomes a grader. See [[wiki/01-evaluating-multi-agent-systems|Evaluating Multi-Agent Systems]].

### Q4. What three parts does every reviewed case have, and why can't a recorded answer simply serve as the "golden" reference?
> [!tip]- Answer
> Input, Expected behavior, and Provenance. A recorded answer can be wrong, so expectations must be grounded in business rules, authoritative sources, checked calculations or expert decisions. A stronger model can draft references, but its confidence does not certify labels. See [[wiki/02-record-interactions-and-reviewed-cases|Record Interactions and Reviewed Cases]].

### Q5. What did the jump from 43 to 99 complete passes out of 135 show?
> [!tip]- Answer
> The saved outputs were unchanged and only the grading was corrected. So the jump reflected a changed measurement, not better model capability. A related lesson: a provider cache reused 27 earlier judgments, so you should record whether each answer and judgment was generated, retrieved locally, or served by provider-side caching. See [[wiki/02-record-interactions-and-reviewed-cases|Record Interactions and Reviewed Cases]].

### Q6. How did the authors select a configuration for each role, and why is the result only provisional?
> [!tip]- Answer
> The policy was complete passes first, then median episode time on ties, then lower reasoning effort; all five selections met an exploratory gate of at least 8/9 complete passes. With only nine cases per role (Mission Director: 7/9 at low, 8/9 at medium and high), it supports provisional choices, not statistical superiority. See [[wiki/03-problems-and-lessons-for-new-projects|Problems and Lessons]].

### Q7. A reader says their pass rate looks great. Based on the article, what two things should you check before trusting it, and which reader comment supports this?
> [!tip]- Answer
> Check whether outcome and execution behavior (tool-use and authorization rules) are graded separately, and whether the evals include deliberately failing runs. A pass rate can hide an expensive or non-compliant path, as netproxy notes, and seeing how an eval breaks is the fastest way to trust it. See [[wiki/04-comments|Comments]] and [[wiki/03-problems-and-lessons-for-new-projects|Problems and Lessons]].

### Q8. Evaluation: A team has a ticket-creating agent and plans to count "ticket created" as success, judged by an LLM with no calibration. Which advice from the article would you prioritise, and why?
> [!tip]- Answer
> First assert the required final state, because creating a ticket or proposing an action is not completion. Then calibrate the judge against reviewed examples, version the rubric and keep original grades, since regrading unchanged answers changed the leaderboard. Also record the exact tool results so the judge knows which facts were available. See [[wiki/03-problems-and-lessons-for-new-projects|Problems and Lessons]].
