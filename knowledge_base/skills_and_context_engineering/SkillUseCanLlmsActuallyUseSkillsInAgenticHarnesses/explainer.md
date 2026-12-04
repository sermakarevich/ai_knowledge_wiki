> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Skill-Use: Can LLMs Actually Use Skills in Agentic Harnesses? — In Plain Language

## What is this about?
Imagine you hire a smart assistant and hand it a folder of recipe cards.
Each card says when to use it, which steps to follow, and what never to do.
The big question here is simple: will the assistant pick the right card, read it, and follow it?
In tools like Claude Code, Cursor, and Codex, these cards are called skills.
A skill is a short document for one kind of job,
such as merging PDFs, migrating a database, or writing release notes.
The catch is the agent does not see the whole card up front.
It sees only the title and a one-line description.
It must decide on its own that the card is relevant,
then open the file to read the full instructions.
The authors call this progressive disclosure:
show a little first, reveal the rest only on request.
They built a test called SKILL-USE to check whether agents handle this well.
It holds 79 real skills from public collections
and 177 hands-on tasks across nine areas,
from software and infrastructure to data science, documents, security, and business work.
Each task runs in an isolated computer sandbox with real files and tools,
and every step the agent takes is recorded.
The headline finding: even the best model-plus-harness combination
scores only 0.613 out of 1.0.
In other words, reliable skill use is still out of reach.

## Why does it matter?
It is tempting to think more skills automatically mean a better agent.
Just install the right skill and the job gets done.
This work shows that assumption is wrong.
Using a skill is itself a skill, with several failure points.
An agent might never open the right card though it is available.
Or it might open it but skip steps, use the wrong tool, or break a rule.
Or it might open a card when it should have left it alone.
Older tests missed this because they looked only at the final result.
Others pasted the whole skill into the prompt,
so the agent never had to find it on its own.
That is like testing cooking by handing someone an open cookbook
and judging only the finished plate.
It says little about choosing the right recipe alone in a real kitchen.
This matters for anyone building agent systems.
Adding 10 or 30 skills does not just add knowledge.
It adds decisions: should I use a skill, which one, and how closely should I follow it?
A half-followed skill can be worse than no skill at all,
because the agent commits to a special tool or format and then abandons it halfway.
Understanding these failure points helps teams design better harnesses,
write clearer skills, and know when a skill library will help or hurt.

## How does it work?
The paper breaks skill use into three plain questions.
First, Trigger: did the agent recognize the situation and open the right skill file?
This is scored yes or no by checking the recorded steps.
Second, Compliance: once it opened the skill,
how much of the required procedure did it actually carry out?
Third, Boundary: did it avoid the forbidden shortcuts the skill explicitly bans?
Compliance and Boundary are scored with a hidden checklist called a rubric.
Each task has its own rubric with about seven items on average.
Each item points to one rule that only the skill could have taught,
such as a specific tool, order, format, or ban.
The final Skill-Use score, called SU, combines the three parts.
If the agent never triggers the skill, it gets zero, no matter what else it does.
If it does trigger, SU is 70 percent Compliance plus 30 percent Boundary.
Doing the steps matters most; respecting bans is the guardrail.
Building the benchmark took three stages.
First, the team narrowed over 100,000 public skill candidates down to 79,
keeping only skills specific enough to test and observable enough to score.
They used cheap filters first and costly checks later.
Second, they wrote realistic tasks that hide the procedure,
so a strong model cannot solve them from general knowledge alone.
They screened tasks with masked-skill checks and adversarial review across model families.
Third, they wrote and validated a scoring rubric for every task.
They tested each skill-task-rubric triple end to end for executability,
consistency, and scoring reliability,
discarding anything that did not run cleanly.
They then ran eight leading models under both Claude Code and Codex
and compared what happened.

## Where can this be used?
This Trigger-Compliance-Boundary lens fits anywhere agents get reusable instructions.
A software team can audit its own skills before rollout.
Low Trigger points to vague titles and descriptions that need clearer names.
Low Compliance points to procedures that are too vague, too long, or too open-ended.
Low Boundary points to prohibitions that need to be more visible,
or to tempting shortcuts that should be removed from the environment.
The results also guide harness choice.
One harness in the study made picking a skill easier but following it harder,
while the other did the opposite.
So the same model could rank first or lower depending on the harness around it.
Teams should therefore test the full model-plus-harness combination,
not the model alone.
Library size gets a practical rule too.
Going from one skill to ten caused the main drop in correct selection.
Most failures were agents using no skill at all,
rather than picking the wrong one.
Beyond ten, more distractors changed little.
So invest in recognition: clear names, descriptions, and scope signals matter most.
Finally, the out-of-scope tasks are a template for restraint testing.
They look topically related to a skill but do not actually need it,
like a document request that merely mentions a familiar topic.
Strong followers were often poor restrainers,
so test both directions: does the agent use the skill when it should,
and does it hold back when it should not?

## Conclusions & takeaways
The central message is that skill use is a process, not just a final answer.
Recognizing, retrieving, and faithfully following a progressively disclosed skill
are separate abilities, and current agents are shaky at each step.
Concrete tool-bound skills such as file processing, databases, and data science
were followed most reliably, because they name an exact tool or format.
Open-ended planning skills such as business analysis and software architecture
scored lower.
Avoiding bans was usually easier than completing all required steps,
except in security skills, where agents did the safety steps
but still invoked the skill when restraint was needed.
Preloading the full skill into the prompt mostly fixed recognition,
especially for vaguely named skills,
but did little to improve execution once the skill was open.
A skill only helped overall task success once SU passed about 0.5.
Below that line, partial following hurt versus no skill,
producing something neither what the skill demanded
nor what the model would have made alone.
In short, a skill library is not free help.
It pays off only when the model can execute the recipe
and when the skill gives an operational procedure rather than vague style advice.
Until Trigger and Compliance both improve,
treat skill use as unsolved and test it as a whole system.

## Jargon decoder
| Term | What it means in plain language |
|---|---|
| Skill | A reusable instruction card: when it applies, what steps to take, and what is forbidden. |
| Progressive disclosure | Showing only name plus short description first; full steps load only if the agent opens the file. |
| Trigger | Whether the agent noticed the skill was relevant and opened it; scored yes or no. |
| Compliance | How much of the skill's required steps the agent actually completed. |
| Boundary | Whether the agent avoided the actions the skill explicitly forbids. |
| SU score | Combined skill-use grade: zero if never triggered, else mostly Compliance plus some Boundary. |
| Harness | The surrounding agent software managing tools, context, and steps, e.g. Claude Code or Codex. |
| Trajectory | The step-by-step record: files read, tools run, edits made, plus final artifacts. |
| Rubric | The hidden per-task checklist tying each scored item to one skill-specific rule. |
| Skill-exclusive requirement | A rule learnable only from the skill, not from the prompt or common sense. |
