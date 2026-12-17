> [[index|Wiki]] | [[summary|Summary]]
# AnchorOpt: Structured Runtime Optimization in Agent Harnesses — Beginner

## What is this about?
An agent is a program that uses a language model. A language model reads and writes text.
An agent can also request tool calls.
A tool call is a request for an outside program to do something.
Examples are searching stored information or reading a record.
A harness is the software around the agent.
The harness controls the step order, tool calls, and stored information.
Stored information is data kept for later steps.
AnchorOpt changes the harness. It does not replace the language model.
It does not replace the whole harness.
It adds small rules at set points during a run.
A rule checks a condition. The rule then takes one set action.
The aim is for the agent to finish more tasks.
The authors tested this on memory tasks and program-use tasks.

## Why does it matter?
An early mistake can cause a later failure.
A bad stored item can cause a later search to fail.
A later fix may not repair the earlier mistake.
The place where a failure appears is not always the best place to act.
Changing many parts of a harness at once is hard to test.
The number of possible changes is very large.
Some proposed changes cannot be done at a given point.
For example, a rule cannot see a tool result before the tool has run.
AnchorOpt asks for rules that can be done at their point.
Each rule is kept only after a test shows a benefit.
The benefit is measured on the full task set, not on one case.
This makes changes easier to check. Each kept rule can be read and removed later.

## How does it work (in plain steps)?
Step 1: Run the agent without new rules.
Step 2: Collect the tasks that still fail.
Step 3: Look back from each failure to the earlier decision that caused it.
Tracing a failure back to an earlier decision is called backward localization.
Step 4: Pick a fixed point during a run for a new rule.
That fixed point is called a boundary.
The first boundary is before the model writes a reply.
The second boundary is after a reply is written but before a tool call runs.
The third boundary is after a tool call has run.
At each boundary, only some information exists. Only some actions can be done.
Step 5: Pick a checkable fact from the information at that boundary.
That fact is called a signal.
Examples are a rejected write or a missing tool call.
Step 6: Define one action for that signal.
NoOp means do nothing new.
Reprompt means ask the model to write again.
Suppress means stop a pending tool call.
Substitute means replace a pending tool call.
Transform means change information passed to later steps.
A rule with a boundary, a signal, and an action is an anchor.
AnchorOpt adds anchors one at a time. It reruns the tasks after each addition.
It then looks for the failures that remain.
A proposed anchor is kept only under two conditions.
First, task success must rise on practice tasks.
Practice tasks are used to build rules.
Second, task success must not fall on separate check tasks.
Check tasks test whether a rule harms other cases.
Final test tasks are not used to pick rules.
They are used only after all rules are fixed.
If no action helps with the current signals, AnchorOpt adds more signals.
It then tries again at the same boundary.
Runtime means the software running the task. The runtime checks each signal during normal use.
The runtime then takes the action. The model needs no extra instructions for most actions.

## Where can this be used?
This method can be used where an agent uses tools.
It can be used where an agent stores and retrieves information.
It can be used where errors appear many steps after their cause.
It can act before a tool call runs. A bad call can then be stopped or replaced.
It can also act after a tool call runs. A weak result can then be changed for later steps.
In memory tasks, rules helped with missing tool calls.
Rules also helped with rejected writes.
Rules also helped when a search returned too little information.
In program-use tasks, rules checked proposed calls before they ran.
This caught calls with incomplete data or calls to services that do not exist.
A prompt is the instruction text given to the model.
GEPA is a method that improves that instruction text for all cases.
AnchorOpt rules act only when their signal is present.
The two methods can help together in some cases. They can also fix the same failures.
Rules learned on one model sometimes helped another model without new learning.
That reuse worked when the second model made similar mistakes.
It gave no net gain on one model that already made tool calls in almost every case.

## Conclusions & takeaways
AnchorOpt improved task completion on several test setups.
A percentage point is the difference between two percentages.
On a memory test, one model gained 4.0 percentage points.
On a program-use test, one model rose from 55.2% to 60.6%.
Another model rose from 26.7% to 30.0% on the same test type.
A competing method that could change any part of the program often kept the original harness.
That method made no usable change for four of six memory models.
Combining AnchorOpt rules with a GEPA prompt helped for two models.
On one model, the combined score was 36 of 84 tasks, versus 30 for GEPA alone and 29 for AnchorOpt alone.
On another model, the combined score was 38 of 84, versus 25 and 27 alone.
These gains were not the same for every model.
Repeated runs became more reliable in one airline test.
In that test, success in all four runs rose from zero to seven of twenty tasks.
A breach means a stated limit was broken.
One rule reduced breaches by 8.8% on final test tasks.
That rule did not raise the task solve rate.
Acting on every possible turn reduced breaches more.
It also added many repeated identical tool calls. So more action is not always better.
A token is a small unit of text processed by a model. Learning the rules used many tokens.
Learning therefore cost a large amount of computation.
A microsecond is one millionth of a second.
Checking a rule during use took about 4 microseconds per decision.
Total text processed still rose by 18% to 43% for three models.
This happened when rules triggered extra searches or checks.
AnchorOpt does not redesign memory systems or how the agent repeats its steps.
It works only with signals and actions the harness exposes.
A line is one line of program code.
Building that connection code took about 3,300 lines for one test and 1,900 for the other.
Passing the tests does not prove a rule is safe or will work on new tasks.
Final tasks must stay unused during rule selection.

## Jargon decoder
| Term | Plain definition |
| --- | --- |
| Agent | A program that uses a language model and can request tool calls |
| Harness | Software around the agent controlling steps, tools, and stored information |
| Tool call | A request for an outside program to carry out a task |
| Boundary | A fixed point during a run where a rule can check information and act |
| Anchor | One rule made of a boundary, a signal, and an action |
| Signal | A checkable fact from information available at a boundary |
| Runtime | The software running the agent while a task is being done |
| Prompt | The instruction text given to the language model |
| Token | A small unit of text processed by a language model |
| Host model | The language model whose agent behaviour is being improved |
| Optimization model | A model used offline to propose rules, not needed during normal use |
| Adapter | Code that exposes boundaries, signals, and actions for one specific harness |
