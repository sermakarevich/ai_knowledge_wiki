> [[index|Wiki]] | [[summary|Summary]]

# MiniMax Code: Harness Engineering for Agent Efficiency — Beginner

## What is this about?

This paper studies helper software for automatic coding help.
An agent is software that does computer jobs step by step.
A model is software that reads text and writes text.
A harness is helper software around a model.
The harness gives tools to the model.
The harness keeps past text for the model.
The harness shows results to a person.
A token is a small piece of text.
The model pays cost for each token it reads.
A job is one task given by a person.
Efficiency means more finished jobs for less cost.
The paper asks a simple question.
Can better helper software lower cost per finished job.
The answer is yes in the tests.
The same model was used in eight helper setups.
The number of finished jobs stayed almost the same.
The text cost changed a lot between setups.
One setup used less than half the text of another setup.
The new setup is called MiniMax Code.
It tries to cut three kinds of cost.
Machine cost is tokens read by the model.
Person cost is minutes spent by a person.
Team cost is lost know how between jobs.

## Why does it matter?

Cost decides if a tool can be used each day.
Quality alone does not show full cost.
Two setups can finish the same jobs.
One setup can still cost twice as much.
Person time is also a real cost.
A cheap machine run can still tire a person.
A person may repeat rules in many chats.
A person may check many screens for progress.
Saved know how also matters for a team.
A good workflow can be used again.
Without saving it each person starts over.
The paper measures all three costs together.
A saving only counts if quality stays close.

## How does it work (in plain steps)?

Step 1 hides tools that are not needed now.
Many extra tools sit in the text on each step.
The system lists them in a short list.
The model searches the list only when needed.
This cuts text read on each step.
Step 2 groups many small reads into one program.
A request is one call from harness to model.
The old way used one request per tool use.
The new way writes one small program.
One program can do many tool uses at once.
Only the final result stays in past text.
This cuts the number of requests.
Step 3 keeps the start of the text unchanged.
A cache is saved past work the computer can reuse.
If the start changes the saved work is lost.
The system freezes the start for a fixed period.
Changes go to a short note at the end.
This keeps reuse of saved work high.
Step 4 shortens long past text.
A coordinator is an organizer program.
A worker is a program that does one bounded job.
The organizer never reads full raw tool output.
The worker sends back a short report.
Old detail stays saved and is fetched only if needed.
Step 5 uses one organizer for many jobs.
The person talks only to the organizer.
The organizer starts jobs and tracks jobs.
The organizer joins many reports into one report.
The organizer asks the person only for hard choices.
This cuts minutes spent by the person.
Step 6 splits work by skill of model.
A strong model plans and checks.
A cheaper model does routine reading and doing.
Routine work is most of the tokens.
Planning work is a small share of tokens.
This cuts money cost while keeping checks strong.
Step 7 saves good workflows for reuse.
A skill is a saved set of steps for one kind of job.
A plugin is a saved pack of skills and tools.
A Mini App is a saved tool with a screen and a saved pack.
The team can install the pack again later.

## Where can this be used?

It can be used in writing code.
It can be used in fixing code errors.
It can be used in running test commands.
It can be used in writing documents.
It can be used in editing sheets.
It can be used in web search and web forms.
It can be used in clicking buttons on a screen.
It can be used in teams that share workflows.
It can be used when many jobs run at the same time.

## Conclusions & takeaways

Helper software governs cost after jobs can be done.
The model decides if a job can be finished.
The helper software decides what each finished job costs.
Small text rules can cut cost a lot.
One organizer can cut person minutes a lot.
Saved packs can cut future cost a lot.
A quality gate is a fixed rule for fair checks.
The rule says quality must stay close to the old level.
Only then does lower cost count as better.
In one 230 job test quality stayed close.
Text cost fell by more than half against one setup.
No other setup gave higher quality with less text.
Some gains need more study with real person timing.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Agent | Software that does computer jobs step by step |
| Model | Software that reads text and writes text |
| Harness | Helper software around a model |
| Token | A small piece of text read or written by a model |
| Request | One call from harness to model |
| Cache | Saved past work the computer can reuse |
| Coordinator | An organizer program that plans and checks jobs |
| Worker | A program that does one bounded job |
| Skill | A saved set of steps for one kind of job |
| Plugin | A saved pack of skills and tools |
| Mini App | A saved tool with a screen and a saved pack |
| Quality gate | A fixed rule that quality must stay close |
