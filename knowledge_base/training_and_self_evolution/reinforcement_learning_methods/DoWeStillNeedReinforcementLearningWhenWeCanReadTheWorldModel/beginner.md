> [[index|Wiki]] | [[summary|Summary]]
# Do We Still Need Reinforcement Learning When We Can Read the World Model? — Beginner
## What is this about?
This paper asks a simple question about how computers learn to act.
Right now, a common way for computers to learn to act is to try many times.
The computer tries an action, sees what happens, and slowly gets better.
The paper asks if there is a different way when we can read the rules of the task.
Many tasks used in research are computer programs.
That program text says what happens after each action and when points are given.
The researchers let a computer program that writes code read that program text.
The code-writing program then writes a new program that decides what to do.
That new program lists plain rules for each situation.
For example, it says when to move, when to wait, and which target to choose.
The researchers tested this idea on many tasks.
Some tasks had teams of players working together.
Some tasks had one player moving through rooms or landing a craft.
Some tasks used only saved records of past play, with no new tries allowed.
In most tests, the written rules worked as well as or better than learning by trying.
The written rules often needed far fewer tests to get right.
In some tasks, no tries were needed at all.
In other tasks, a small number of tries helped fix mistakes in the rules.
## Why does it matter?
Learning by trying many times can take a long time.
It can use a large number of tests.
Each test takes time and computer power.
It can also be unsafe if tests happen on real machines.
If we can read the rules of the task, we may not need so many tries.
Reading the rules gives direct facts about what leads to what.
That can save time and lower cost.
The written rules are also easy to read and check.
A person can read the program and see each rule.
That makes it easier to find mistakes.
It also makes it easier to see why the computer chose an action.
This is helpful when people must trust the computer.
It is also helpful when people must fix or approve the behavior.
The paper shows that this approach keeps working in hard cases.
It keeps working when points are only given at the end.
It keeps working when the computer can only see a small part of the task.
It keeps working when the task layout changes a little.
There are still limits.
Very exact body movement is still hard.
Large changes in the task still need more work.
But the result gives a new choice.
We do not always have to start with many tries.
We can sometimes start by reading the rules and writing plain instructions.
## How does it work (in plain steps)?
1. Get the program text for the task.
2. Give that text to a code-writing program.
3. The code-writing program reads how actions change the state.
4. The code-writing program reads how points are given.
5. The code-writing program writes a first set of rules for what to do.
6. Those rules are saved as a computer program that can act on its own.
7. Test that acting program in the task or on saved records.
8. Look at where it made poor choices.
9. Change the rules to fix those poor choices.
10. Repeat the test and fix steps a small number of times.
11. Pick the version with the best test result.
12. Test that final version on new cases that were not used during fixing.
13. During final use, the program only sees what a normal player would see.
14. It does not get extra facts during final use.
15. It does not call the code-writing program during final use.
## Where could this be used?
This approach fits places where the task rules are stored as readable program text.
One place is training programs that copy real tasks.
Another place is software-run systems where each step is controlled by code.
Another place is copies of machines kept as computer models for testing.
In these places, people could get working behavior with fewer tests.
People could read and check the behavior before use.
People could fix the behavior by changing plain rules.
It could help teams of moving players that must work together.
It could help single players that must move through rooms and doors.
It could help landing or walking control when the rules are known.
It could help when only saved records are available.
It could help when points are rare.
It could help when the computer can only see a small area.
The final written rules could also be a safe first version.
People could then improve that version further with more testing if needed.
## Key terms
| Term | What it means |
| --- | --- |
| Reinforcement learning | A way for a computer to learn what to do by trying actions many times and keeping what gives more points |
| World model | The set of rules that says how actions change the state of the task and how points are given |
| Source code | The readable text of a computer program that lists the rules step by step |
| Policy | A set of rules that says which action to take in each situation |
| Control program | A saved computer program that follows a policy and picks actions during the task |
| Environment | The task the computer works in, with its own states, actions, and points |
| Observation | What the computer can see about the task at one time |
| Action | One choice the computer can make, such as move, wait, or pick a target |
| Reward | Points given by the task to show good or bad results |
| Interaction | One test where the computer tries actions in the task and records what happens |
