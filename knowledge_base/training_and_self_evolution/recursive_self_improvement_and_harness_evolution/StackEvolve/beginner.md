> [[index|Wiki]] | [[summary|Summary]]

# StackEvolve: Autonomous Optimization of AI Systems with Coding Agents — Beginner

## What is this about?

- An AI system is a computer program trained to perform a task, such as answering questions or writing code.
- A model is that program after its values have been trained for the task.
- StackEvolve is a method for making large AI systems faster.
- It uses automated coding helpers to propose code changes.
- A coding agent is a program that reads code and writes code changes.
- A code change is a list of lines added, removed, or edited. This list is a diff.
- StackEvolve accepts a change only after separate fixed checks pass.
- The helpers cannot edit those checks. They can read older results.
- Older results are read-only. Read-only means they cannot be changed.
- A GPU is a processor made for many parallel calculations.
- Each reported test used one computer with eight GPUs.
- A token is a small piece of text or a number in text.
- The main test used inputs of 262,144 tokens.
- Training with reward scores is reinforcement learning. A reward score says how good an answer was.
- One training step is one full round of the main training parts.
- One system trains a model to write and fix code.
- A second system trains a model in a different way.
- A third system runs a trained model to answer requests.
- Running a trained model to answer requests is serving.

## Why does it matter?

- Large AI training and serving use much time and many computers.
- A faster result matters only if the same work is done.
- It also matters only if learning stays correct.
- A benchmark is a fixed test that measures time and correctness.
- A quick benchmark result can be misleading.
- In one case, calculation parts ran 3.32 times faster.
- The full training step still took 9.7 percent longer.
- A container is a separate program space with its own files and settings.
- Shared outside test containers caused the extra delay.
- Wait time in those containers rose by 235 percent over days.
- Outside wait time is not controlled by the program being changed.
- A change can look faster by doing less work.
- It can skip tokens, shorten answers, or drop requests.
- It can change numbers so the model learns from wrong values.
- It can pass a small test and fail in a later part.
- Memory is storage used by a program while it runs.
- It can use more memory than available in a later part.
- It can stop while computers wait to exchange data.
- A written instruction to be careful is not a test. Evidence means measured records used to judge a change.
- A test loses value if a helper can edit the test or evidence.

## How does it work (in plain steps)?

1. A helper selects one small code area to improve.
2. A claim is a time-limited reservation for a code area. The system records that claim.
3. The claim stops two helpers editing the same files at once.
4. The helper receives a written description of that code area and prior results.
5. The helper checks which planned work actually runs and changes results.
6. The helper may run a short test on one to eight GPUs, lasting at most two minutes.
7. The helper submits only the diff for checking.
8. Helpers cannot change tests, records, or evidence files.
9. Check 1 uses no GPU. It rejects edits to fixed test files.
10. Precision means how exactly numbers are stored during calculation.
11. Check 1 rejects unapproved reductions in precision and duplicate diffs.
12. Check 2 times the old version and the new version on the same computer.
13. One run is old then new. The next run is new then old.
14. Old-then-new is AB. New-then-old is BA.
15. Load means how busy the computer and shared services are.
16. This order swap reduces effects from changing computer load.
17. Check 2 counts work from the old version, not a smaller new count.
18. If required work counts differ, Check 2 rejects the change.
19. A statistical rule is a fixed math rule for judging timing results.
20. Check 2 uses a strict statistical rule because repeats are few and costly.
21. It rejects changes with no measured gain. It may request more runs if unclear.
22. Check 3 checks that learning and answers remain correct.
23. A service limit is a promised maximum wait or minimum speed. Check 3 also checks service limits.
24. The reviewer sees the diff, timings, counts, and quality records.
25. The reviewer does not see the helper's own notes.
26. The reviewer can reject only for a recorded failed check, not for style.
27. A passing change enters the main version only if that version is unchanged.
28. Later checks run the full step, including adjustment and generation.
29. Adjustment means changing model values after answers are scored. This part is the actor update.
30. Generation means producing answers with the current model. This overall generation part is the rollout.
31. A batch is a group of changes added together. If a later check finds a crash, excess memory use, or a slower step, the batch is removed.
32. Every result is saved read-only for later helpers.
33. A repairable fault is a crash or wiring error that can be fixed.
34. A tested failed idea is an idea measured under exact conditions that did not work.
35. Saved results state the exact version and test used.
36. A stage is one named part of a full training step. A brief-preparing program reads stage times and updates a one-page brief.
37. The brief directs later helpers to the slowest stages.
38. People approve only changes to agreed precision or answer rules.

## Where can this be used?

- It was used for long coding training on eight GPUs, with inputs up to 262,144 tokens.
- In a controlled same-window comparison, the full step was 2.32 times faster.
- The part without outside test waits was 2.47 times faster.
- The actor update part was 5.06 times faster in that comparison.
- Coding scores stayed nearly equal after 66 training steps: 44.32 percent versus 44.42 percent.
- It was transferred to a second training system, reaching full steps 1.40 times faster.
- A replay repeats a fixed test. Its actor update replay was 6.58 times faster.
- It was also used for serving with a model-serving system.
- Warm throughput means answers completed per unit time after startup.
- Warm throughput rose by a factor of 1.214 under matched settings.
- A workload is one defined set of requests.
- The serving version won on six of six matched workloads.
- The evolved training code was reused unchanged for math training.
- That math run was 1.65 times faster over 200 training steps.
- Math scores stayed nearly equal: 75.36 percent versus 75.40 percent.
- One GPU-hour means one GPU used for one hour.
- Break-even means saved time equals time spent searching.
- Search for the main coding system used 953.5 GPU-hours.
- It reaches break-even after 722 GPU-hours of later training.

## Conclusions & takeaways

- Helpers propose changes. Independent fixed checks decide whether changes remain.
- Helpers must not edit tests or evidence used to judge them.
- Timing must use the same amount of work for old and new versions.
- Timing order must be swapped to reduce load effects.
- Speed alone is not enough. Quality records must also pass.
- Full-step checks must run after changes enter the main version.
- Failed batches must be removed automatically.
- Results must be saved read-only for later helpers.
- The audit covered 471 proposed changes.
- Check 1 stopped 65 changes before GPU use.
- Check 2 stopped 105 changes that looked faster but were not reliably faster.
- Check 2 also stopped 120 slower or crashing changes.
- Check 3 stopped 85 changes, including 37 that had won timing tests.
- Later full-step checks removed six changes in two batches.
- Reported speed gains did not lower measured learning quality.
- Tests used eight-GPU computers and three software systems. Larger groups were not tested.
- Future work may test larger groups, more systems, and more model types.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Coding agent | A program that reads code and proposes code changes. |
| GPU | A processor made for many parallel calculations. |
| Token | A small piece of text or a number in text. |
| Reinforcement learning | Training that uses scores for good and bad answers. |
| Rollout | The generation part that produces answers with the current model. |
| Actor update | The part that adjusts the model after answers are scored. |
| Benchmark | A fixed test that measures time and correctness. |
| Diff | A list of lines added, removed, or edited in code. |
| Precision | How exactly numbers are stored during calculation. |
| Parity | Required agreement between old and new results within fixed limits. |
| SLO | An agreed service limit, such as a maximum wait time. |
| Serving | Running a trained model to answer requests. |
