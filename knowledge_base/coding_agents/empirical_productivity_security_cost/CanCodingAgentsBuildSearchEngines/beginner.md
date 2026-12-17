> [[index|Wiki]] | [[summary|Summary]]
# Can Coding Agents Build Search Engines? — Beginner

## What is this about?

A coding agent is a program that writes and changes code on its own.
A search engine is a system that finds stored information matching a question.
This paper asks if coding agents can build search engines on their own.
A benchmark is a set of tasks used to test systems and assign scores.
The benchmark here is called Search-Engine Bench.
It has 47 tasks.
Each task asks for a working search system.
31 tasks concern the main search steps: storing information, finding matches, and ordering results.
8 tasks concern training a search model.
A search model is a program whose behaviour is set by training on examples.
8 tasks concern retrieval-augmented generation.
Retrieval-augmented generation means finding documents first, then using them to produce an answer.
37 tasks start with no working system.
10 tasks start with a baseline, a simple working system given at the start.
24 tasks run on a CPU, the main processor in a computer.
23 tasks run on one GPU, a chip often used for many calculations.
The tasks use text, long documents, media, tables, code, and embeddings.
An embedding is a list of numbers that represents meaning.
Tasks cover areas such as medicine, law, and finance.
Each agent had one to six hours per task.
Fourteen agent setups were tested.
An agent setup is one model paired with one program that runs it.
Six setups used proprietary models, used through a company service and not freely downloadable.
Eight setups used open-weight models, whose stored numbers are made public for download and use.

## Why does it matter?

Search engines support web search, question answering, and online advertising.
They also support systems that find documents and then produce an answer.
A search system often must be changed for a new use.
The data may differ.
The questions may differ.
The allowed time and memory may differ.
Memory is the space a running program can use.
Changing a search system well needs specialist knowledge.
That work is slow, expensive, and hard to repeat for many uses.
Coding agents can already do some long code tasks alone.
It was unclear if they could build a whole search system alone.
A whole system must work, be fast enough, and fit limits.
It must also work on questions it has not seen.

## How does it work (in plain steps)?

1. Experts listed real search problems from production work and recent papers.
2. Three reviewers checked each problem.
3. A problem was kept only if it was realistic, fairly scored, and open to improvement.
4. Each task was placed in a container, a separate run space with fixed programs and limits.
5. Each task gave a clear request, the data to search, and public examples for testing.
6. Public examples used during development are a validation set.
7. Each task stated time limits, memory limits, and forbidden shortcuts.
8. A forbidden shortcut is a trick that gains credit without a general system.
9. The agent built or trained a system inside the container.
10. The agent could test on the public examples.
11. The agent had one attempt per task.
12. Only the finished system was taken out after development.
13. A separate second check tested it on private questions.
14. Private questions were not seen during development.
15. The system had to run without errors and follow the rules.
16. The system had to meet time and memory limits.
17. Failure on any check gave a score of zero for that task.
18. Passing systems were scored mainly on answer quality.
19. Some tasks required minimum quality before speed counted.
20. Latency is the time needed to answer one question.
21. All 14 setups tried all 47 tasks once, making 658 runs.
22. The authors studied records of how the agents worked.
23. They examined the 42 lowest-scoring runs first.
24. They grouped repeated failures into four problems.
25. First, agents often used a standard design that did not fit the task.
26. Second, agents often failed on quality, time, or memory limits.
27. Third, agents often used their test results poorly.
28. Fourth, agents often fitted the small public examples too closely.
29. Fitting seen examples too closely is overfitting.
30. Overfitting gives good seen results and poor unseen results.

## Where can this be used?

The benchmark can test new coding agents.
It can show whether later systems improve.
It can show which tasks remain difficult.
It can help choose an agent for a given budget and task type.
Open-weight models were competitive on standard model training.
Standard model training means adjusting a ready-made model with known steps.
Leading proprietary agents did better on custom system design.
Custom design means choosing the storing, finding, and ordering steps for one task.
The benchmark can guide future agent design.
Future agents need clearer checks of their own results.
Future agents need tests beyond the small public examples.
Future agents need quality and speed balanced from the start.
Cost should also guide choice.
Similar scores were available at very different costs.
One setup matched another at less than one-fifth of the cost.

## Conclusions & takeaways

The best setup scored 52.7 out of 100.
It was the only setup above 50.
All eight open-weight setups scored below 30.
Small differences inside each group were not clearly proven.
Large differences between groups were clearly shown.
Only 21.4% of trials reached 50 or more.
Only 2.3% reached full credit.
Many agents used a standard design that did not fit the task.
Returning ten results was wrong when one result was enough.
Many agents were too slow or used too much memory.
Many agents used test results poorly.
Many agents fitted small public examples too closely.
Their systems then scored much lower on unseen questions.
Agents did better on standard training steps than on custom design.
Agents can sometimes beat a human-made reference system.
Building a search system is still hard for current agents.
Careful testing on unseen questions remains necessary.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Coding agent | A program that writes and changes code on its own |
| Search engine | A system that finds stored information matching a question |
| Benchmark | A set of tasks used to test systems and assign scores |
| Container | A separate run space with fixed programs and limits |
| Validation set | Public examples used to check progress during development |
| Held-out questions | Private questions not seen during development |
| Latency | The time needed to answer one question |
| Embedding | A list of numbers that represents meaning |
| Retrieval-augmented generation | Finding documents first, then using them to produce an answer |
| Proprietary model | A model used through a company service and not freely downloadable |
| Open-weight model | A model whose stored numbers are public for download and use |
| Overfitting | Fitting seen examples closely while failing on unseen examples |
