[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Milestone I: Refining Output (chunk note — body contains taxonomy and formal setup, not Self-Refine methods)
**In one sentence:** The chunk titled "5 Milestone I: Refining Self-Refine [235]" does not actually contain Self-Refine method content, and instead contains the overall taxonomy figures, the formal agent abstraction A(k) = (M(k), H(k); E(k)), the improvement equation X(k+1) = I(k)(X(k); Φ(k)), and the two-view framing (What Improves / Who Drives Improve).
## Key points
- The chunk provides no claims about Self-Refine [235], CRITIC [102], Self-Debugging [39], CoVe [68], RCI [161], or other Milestone I output-refinement methods beyond listing their names in the Figure 2 taxonomy row.
- The agent at system version k is abstracted as "A(k) = (M(k), H(k); E(k))", with Foundation Model M(k), Agent Harness H(k), and Environment E(k) as core components.
- Agent improvement is abstracted as "X(k+1) = I(k)(X(k); Φ(k))", where X(k) is the evolution target, Φ(k) is feedback, and I(k) is the Improver that proposes, evaluates, selects, and applies modifications.
- The Model and Harness are defined as the internal agent system, while the Environment is the external interaction setting whose interactions generate task outcomes, execution experience, and feedback.
- "What Improves" covers improvement objects and scope from temporal (task-local output) refinement through model, harness, environment, and improver, while "Who Drives Improve" covers feedback sources: human-steered, environment-grounded, AI-facilitated, and evolving feedback.
- The roadmap in Figure 3 organizes seven interrelated milestones from task-local refinement to persistent system evolution and recursive improvement, with Figure 2 organizing representative studies and Figure 4 summarizing enabling techniques.
---
## Overall taxonomy (Figure 2)
**Covers:** chunk lines 5–96

Figure caption in chunk: "Figure 2 A Taxonomy of Representative Studies Across Seven Milestones."

Milestone I row lists only method names and citation numbers, with no mechanism description:

| Taxonomy row | Entries as listed in chunk |
|---|---|
| Milestone I: Refining Output | Self-Refine [235], CRITIC [102], Self-Debugging [39], CoVe [68], RCI [161], SelfEvolve [142], SWE-agent [407], LDB [479], RubSE [396] |

No performance numbers, mechanisms, or findings about any of these methods appear in the chunk body.

## Formal agent abstraction (Equation 1)
**Covers:** chunk lines 98–109

Verbatim equation:

> "A(k) = (M (k) , H (k) ; E (k) ), (1)"

Verbatim component definitions:

> "Foundation Model M (k) : The cognitive core of the agent, providing reasoning, planning, generation, and decision-making capabilities."
> "Agent Harness H (k) : The execution structure that organizes model invocations and external resources, including workflows, memory, skills, tools, and runtime control mechanisms."
> "Environment E (k) : The task and interaction setting in which the agent operates, encompassing task instances and distributions, learning curricula, environmental states, interaction rules, operational conditions, and environment models."

## Roadmap figure (Figure 3)
**Covers:** chunk lines 111–143

Figure caption in chunk: "Figure 3 Roadmap Toward Recursive Self-Improvement. Seven interrelated milestones trace the expansion of improvement capabilities from task-local refinement to persistent system evolution and recursive improvement, highlighting the capabilities established by different research directions and their interrelationships."

Verbatim system/feedback statement:

> "The Model and Harness constitute the internal agent system, whereas the Environment represents its external interaction setting. Agent-environment interactions generate task outcomes, execution experience, and feedback that inform subsequent improvement."

## Improvement abstraction (Equation 2)
**Covers:** chunk lines 144–163

Verbatim equation:

> "X (k+1) = I (k) (X (k) ; Φ(k) ), (2)"

Verbatim roles:

> "Evolution Target X (k) : The object being modified at system version k, including task-local Outputs and persistent system components: the Foundation Model, Agent Harness, Environment, and Improver."
> "Feedback Φ(k) : The information used to evaluate outcomes, identify deficiencies, and guide subsequent modifications, obtained through human guidance, direct environmental signals, AI-facilitated judgments, or evolving feedback."
> "Improver I (k) : The mechanism that uses experience and feedback to propose, evaluate, select, and apply candidate modifications."
> "Updated Target X (k+1) : The resulting target after modification, which may affect the current execution for task-local output refinement or be retained across executions for persistent system improvement."

## Two complementary views (Section 2.2)
**Covers:** chunk lines 164–233

Verbatim framing:

> "we examine agent improvement through two complementary views: What Improves and Who Drives Improve."
> "Who Drives Improve and What Improves represent orthogonal dimensions: the former specifies the source and adaptation of improvement signals, whereas the latter identifies the objects being modified."

No Self-Refine-specific claims, numbers, tables, or quotes about output refinement appear in this section of the chunk.

**Covers:** chunk file chunks/02-5-milestone-i-refining-self-refine-235.md (title plus taxonomy/formalism content only; no Milestone I method body present)
