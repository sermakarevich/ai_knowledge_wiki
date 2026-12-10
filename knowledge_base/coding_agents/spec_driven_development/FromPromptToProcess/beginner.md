> [[index|Wiki]] | [[summary|Summary]]

# From Prompt to Process: a Process Taxonomy and Comparative Assessment of Frameworks Supporting AI Software Development Agents — Beginner

## What is this about?

- This paper is about computer programs that help write software.
- An agent is a computer program that can plan work on its own.
- An agent can change files on its own.
- An agent can run tests on its own.
- A prompt is a single short request typed by a person.
- A process is a set of clear steps done in order.
- A framework is a set of written steps and forms that guide work.
- A tool is a computer program used for a task.
- Code means written orders that a computer follows.
- The paper says one short request is not enough to guide an agent.
- Work needs written plans.
- Work needs saved decisions.
- Work needs checks by people.
- The paper defines six areas to look at.
- A specification is a written plan that says what to build.
- Context is the facts the agent needs before it acts.
- A role is a job with clear duties.
- Execution means the agent changes files and runs commands.
- Validation means checking the work before it is accepted.
- Portability means the steps still work with a different tool.
- The paper uses these six areas to compare six frameworks.
- The six frameworks are GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done, Spec Kitty, and Reversa.
- It also tests the six areas on one more framework called Spec-Flow.

## Why does it matter?

- Agents can now do many steps without stopping.
- Without a written plan, facts get lost.
- Without saved decisions, no one knows why a change was made.
- Without checks, bad changes can enter the project.
- Review means a person reads and approves the work.
- Teams need a way to keep control of changes.
- Counting stars on a website does not show which steps are strong.
- Stars are public marks of approval on GitHub.
- GitHub is a website where code is stored and shared.
- Counting commands does not show which steps are strong.
- Counting agents does not show which steps are strong.
- A clear comparison helps people choose a good set of steps.
- A clear comparison helps people see missing steps.
- This paper gives a clear list of six areas for that comparison.
- It gives clear signs to look for in each area.
- It gives scores of 0 for weak, 1 for partly done, and 2 for strong.

## How does it work (in plain steps)?

- Step 1: Pick frameworks that guide a person who already uses an agent.
- Step 2: Leave out the agents themselves.
- Step 3: Leave out closed tools that force the use of one company.
- Step 4: Leave out general kits for building agents.
- Step 5: Keep only frameworks with at least 1,000 stars on GitHub.
- Step 6: Keep only frameworks with recent updates in the last six months.
- Step 7: Read the official guides for each kept framework.
- Step 8: Write down how each framework handles the written plan.
- Step 9: Write down how each framework picks the facts the agent reads.
- Step 10: Write down how each framework splits jobs between agents.
- Step 11: Write down how each framework changes files and runs tests.
- Step 12: Write down how each framework checks the work.
- Step 13: Write down if the steps work with other tools.
- Step 14: Give a score of 0, 1, or 2 for each of the six areas.
- Step 15: Add the six scores to get a total out of 12.
- Step 16: BMAD Method got 10.
- Step 17: Spec Kitty got 9.
- Step 18: Spec Kit got 8.
- Step 19: OpenSpec got 6.
- Step 20: Reversa got 6.
- Step 21: Get Shit Done got 4.
- Step 22: No framework got strong scores in all six areas.
- Step 23: Spec-Flow was tested later and got 11.
- Step 24: Spec-Flow had only about 85 stars.
- Step 25: So many stars does not mean strong steps in all areas.

## Where can this be used?

- It can be used when starting new software from an idea.
- The written plan says what to build.
- The plan is split into small tasks.
- Each task is done and checked.
- It can be used when old software has no clear written plan.
- Old software means code written long ago with missing notes.
- Reversa reads old code and writes a plan from it.
- The new plan says what the old code does.
- It can be used when many agents share the work.
- Each agent gets one clear job.
- One agent plans.
- One agent writes code.
- One agent checks the code.
- It can be used when safe changes matter.
- Work is done in a separate copy of the files.
- A separate copy is called a worktree.
- A person reviews the copy before it is joined to the main files.
- It can be used when a team wants to change tools later.
- Portable steps keep working after the change.

## Conclusions & takeaways

- Short requests alone do not keep control of agent work.
- Written plans make agent work easier to check.
- Saved facts make agent work more correct.
- Clear jobs make agent work less unclear.
- Checks before acceptance catch many errors.
- Steps that work with many tools are easier to keep.
- No studied framework is strong in all six areas.
- Detailed steps often work with fewer tools.
- Simple steps often work with many tools.
- Common risks are plans that no longer match the code.
- Common risks are trust in wrong output that looks right.
- Common risks are add-ons from others that break or cause harm.
- Common risks are dependence on one single tool.
- Common risks are tests that check only the final result.
- Future work should test the full set of steps.
- Future work should check if the agent used the right facts.
- Future work should set rules for what the agent may change.
- Future work should keep plans matched to code over time.
- Future work should study real teams for weeks or months.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Agent | A computer program that plans, changes files, and runs tests on its own |
| Framework | A set of written steps and forms that guide work |
| Specification | A written plan that says what to build and how to check it |
| Context | The facts and files the agent needs to read before it acts |
| Role | One clear job with clear duties, such as planner or checker |
| Execution | The act of changing files and running commands and tests |
| Validation | Checking the work before it is accepted |
| Portability | The ability to use the same steps with a different tool |
| Worktree | A separate copy of the files where work is done safely |
| Traceability | A clear link from a plan to the code made from it |
