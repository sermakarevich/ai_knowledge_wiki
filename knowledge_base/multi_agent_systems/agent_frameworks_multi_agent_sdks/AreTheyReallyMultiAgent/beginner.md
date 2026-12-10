> [[index|Wiki]] | [[summary|Summary]]

# Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems — Beginner

## What is this about?

This paper studies shared computer programs.
The programs were built with LangGraph.
LangGraph is a kit for building programs that use a text program.
A text program is software that reads and writes text.
Many shared programs say they are teams of helpers.
A helper is a part that uses the text program to do a job.
The researchers checked 443 shared programs.
They read the description of each program.
A description is text that says what the program does.
They read the code of each program.
Code is the instructions the computer runs.
They compared the description with the code.
They also checked how each program is packed for use.

## Why does it matter?

People choose programs by reading descriptions.
Wrong descriptions lead to wrong choices.
Researchers choose programs to study by reading descriptions.
Wrong descriptions lead to wrong study results.
Many tools read only the top view of a program.
The top view is the list of main steps the kit shows.
Hidden steps are missed by these tools.
Many programs are run in packs.
A pack is a closed box that holds the program and what it needs.
Safe running needs to know what is inside the pack.
Clear labels help safe running.

## How does it work (in plain steps)?

Step 1: Collect programs to study.
The team searched a sharing site.
They kept programs built with the kit.
They kept programs with a pack file.
A pack file tells how to build the pack.
They kept 443 programs.

Step 2: Write a plain rule for helper.
A helper is a part where the text program picks the next step.
A fixed step is different.
A fixed step is a step where set rules pick the next step.
Set rules are rules written by the developer.
A developer is the person who wrote the program.
Counting text calls is not enough.
Counting named roles is not enough.

Step 3: Sort each program by the rule.
No helper means fixed steps only.
One helper means one picking part.
Two or more helpers means a team.
Some programs build helpers while they run.
These are placed in their own group.

Step 4: Look twice at each program.
First look at the top view.
Second look at all steps that can run.
All steps include hidden parts.
Hidden parts sit inside main steps.
Hidden parts sit inside tools.
A tool is a small extra function the program can call.
Record when the two looks give different answers.

Step 5: Read the description without seeing the code result.
Write down what team size is claimed.
Keep only claims about the program itself.
Compare the claimed size with the measured size.
Count cases with too many helpers claimed.
Count cases with too few helpers claimed.

Step 6: Check the pack.
Write down how many packs hold the program.
Check if each helper has its own pack.
Check who the pack runs as.
Check limits on memory and computer power.
Check if the program runs new instructions written by the text program.

Step 7: Add up the numbers.
Report shares for each group.
Report shares for wrong claims.
Report shares for hidden helpers.
Report shares for packs and risks.

## Where can this be used?

A person can check a description before use.
A person can ask what picks the next step.
A person can ask where hidden steps sit.
A builder of tests can test hidden steps too.
A builder of tools can read all steps, not only the top view.
A builder of packs can put risky steps apart.
A team can set packs to run with fewer rights.
A team can set limits on memory and computer power.

## Conclusions & takeaways

Most programs use fixed steps or one helper.
Only about one in five uses a fixed team.
About one in ten builds helpers while it runs.
About two in five claims state too many helpers.
A team claim is right only about half the time.
Two thirds of fixed teams hide helpers from the top view.
Almost nine in ten programs run all steps in one pack.
Only three programs give a helper its own pack.
Teams run new instructions from the text program more often.
This running often lacks strong separation.
Separation is keeping risky work away from the main program.
Check the code before you trust the label.
Check all steps before you test or pack.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| LangGraph | A kit for building programs that use a text program |
| Agent | A part where the text program picks the next step |
| Workflow | A program where only set rules pick the next step |
| Single-agent system | A program with one part that picks the next step |
| Multi-agent system | A program with two or more parts that pick next steps |
| Outer graph | The top view of main steps shown by the kit |
| Execution closure | All steps that can run, including hidden steps |
| Claim | What the description says about the program |
| Container | A closed pack that holds the program for use |
| Model-generated code | New instructions written by the text program while it runs |
| Isolation | Keeping risky work separate from the main program |
| README | The main description file stored with shared code |
