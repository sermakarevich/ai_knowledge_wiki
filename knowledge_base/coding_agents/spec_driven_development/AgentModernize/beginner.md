> [[index|Wiki]] | [[summary|Summary]]

# AgentModernize: Preserving Business Logic in Legacy Modernization with Multi-Agent LLMs and Behavioral Specification Graphs — Beginner

## What is this about?

Old banks and phone companies still use old programs each day.
Code means written instructions for a computer.
A legacy system is an old program that is still in daily use.
Many legacy systems are tens of years old.
They hold important work decisions.
A business rule is one decision the program must follow.
An example is who may receive a refund.
Many business rules were never written down.
They live only inside the old code.
Rewriting old code can lose those rules.
The new program may run without errors.
It may still make wrong decisions.
This paper presents a system called AgentModernize.
Its goal is to keep old decisions working in new programs.
It writes down all old rules in a clear list first.
Then it builds the new program from that list.
Then it tests the new program against that list.
The tests used made-up phone company and bank cases.
The careful method kept more old behavior than one-step rewriting.

## Why does it matter?

Old programs are costly to keep running.
Skilled staff who understand them are retiring.
New staff must change code they did not write.
Hidden rules make change risky.
A direct rewrite can drop a rule by accident.
An example is a past exemption for suspended accounts.
That exemption stayed in use for fifteen years.
A simple rewrite dropped it.
The new program compiled and ran.
It still treated those accounts in a wrong way.
Errors of this kind affect bills and services.
They affect customer accounts.
They can break legal duties.
A clear rule list helps reviewers see what matters.
It shows each decision before new code is written.
It lowers the chance of silent change.
It helps teams in regulated work.

## How does it work (in plain steps)?

An agent here means a computer helper that does one fixed job.
A large language model is a computer tool trained to read and write text and code.
AgentModernize uses four helpers in order.
Each helper uses a large language model.
Each helper reads the result of the prior helper.

Step one reads the old material.
The material is old code and settings files.
It also includes stored data shapes.
It may include notes when notes exist.
The first helper lists work decisions.
It lists clear decisions stated in the code.
It also lists hidden decisions found in checks and error paths.
It records where each decision was found.
It records high or medium or low certainty.

Step two turns the list into a clear map.
A map node is one work step.
An example is check an order.
Each node lists what must be true before the step.
Each node lists what must be true after the step.
The map also lists links between steps.
A link says what runs next.
It says whether the next step depends on a check.
It says whether steps can run at the same time.
It says whether the next step follows an error.
The full map is checked by people before coding starts.

Step three writes the new program from the map.
Each map step becomes one function or web endpoint.
An endpoint is one named action in the new program.
Checks from the map become input checks in code.
Expected results become output checks in code.
Error paths from the map become error handling in code.
Stored data shapes become typed data models.
The result is a new service plus notes linking code to map steps.

Step four tests the new program against the map.
It creates checks for each map step.
It creates checks for edge values.
Edge values are smallest and largest allowed values.
Edge values also include empty and missing inputs.
It runs full work flows from start to end.
It marks each step as pass or fail or partial.
A report lists failed cases and causes.
Failed cases go back to step three for repair.
Repair is tried up to three times.
The final output is new code plus a fidelity report.
A fidelity report states how much old behavior was kept.

## Where can this be used?

Phone company order and billing work can use it.
Account setup and migration work can use it.
Inventory and fault handling work can use it.
Contract renewal and discount work can use it.
Bank payment and transfer work can use it.
Any team with old undocumented programs can use it.
Teams with strict review needs gain most.
Banks and health services need clear records.
They need proof that old decisions were kept.
The method fits small reviewable tasks first.
Real full systems are much larger.
Large systems will need smaller maps joined in stages.

## Conclusions & takeaways

Behavior matters more than wording.
A rewrite can look correct and act wrong.
Writing rules down first reduces that risk.
Four small jobs beat one large request.
Each job can be checked on its own.
The map caught most test rules in the study.
The map caught about nine in ten rules.
New code kept far fewer rules.
New code kept about two in ten checks.
So writing code remains the weak part.
Repeat repair helps some tasks.
Repeat repair harms other tasks.
No single method won on all test cases.
Clear lists and reports still aid review.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Legacy system | An old program that is still used for daily work |
| Business rule | One work decision the program must follow |
| Implicit rule | A decision hidden in code checks and error paths |
| Agent | A computer helper that does one fixed job |
| Large language model | A computer tool trained to read and write text and code |
| Specification map | A clear step-by-step list of decisions and links |
| Precondition | What must be true before a step runs |
| Postcondition | What must be true after a step ends |
| Invariant | A rule that must stay true through all steps |
| Equivalence check | A test that old and new programs make the same decision |
