> [[index|Wiki]] | [[summary|Summary]]

# Terminal-Bench-Science: A Task-Level Analysis — Beginner

## What is this about?

This paper studies a fixed set of tests.
A fixed set of tests is called a benchmark.
The benchmark is named Terminal-Bench-Science.
It contains 70 jobs.
A job is called a task.
Each task is a science job done on a computer.
A cell is a tiny living unit.
Each task uses real files and real tools.
An AI agent is a program that does computer steps on its own.
Each task asks an AI agent to finish a long science job.
Long means more than one hundred steps in some cases.
The paper explains how each of the 70 tasks was built.
It explains what facts were given to the AI agent.
It explains what facts were hidden from the AI agent.
It explains what skill each task really checks.
It compares human answers with AI agent answers.
A human answer is called an expert reference solution.
An expert is a human specialist in one science area.

## Why does it matter?

AI agents may help with science work in the future.
We need clear tests before we trust them.
This benchmark gives such clear tests.
It includes five areas of science.
It uses files and tools from real research.
A check is done by a grading script.
A grading script is a program that marks answers right or wrong.
Without this paper, the test results are hard to read.
AI agents already know many science words.
So good word use does not prove good science work.
This paper finds where AI agents truly fail.
It finds which failures come from fake data.
It finds which failures come from changed data.
It finds which failures come from hard math steps.
It finds which failures come from special file types.
It finds which failures come from special tools.

## How does it work (in plain steps)?

Step 1. Pick a real science job.
Step 2. Turn it into a computer task.
Step 3. Give the AI agent public files.
Step 4. Keep the correct answer hidden.
Step 5. Let the AI agent work step by step.
Step 6. Check the final files with a grading script.
The paper groups all tasks by how they were built.
Group A uses fake measurements made by a computer.
Fake measurements made by a computer are called synthetic data.
One example cleans fake cell counts.
Fake cell counts are fake numbers from cell tests.
Noise is unwanted extra counts.
The AI agent must remove added noise.
Rare cells are cells with very few cases.
The AI agent must keep rare cells.
Group B uses real data with small changes.
Real data are measurements from actual experiments or scans.
One example uses real brain wave records.
Brain wave records are measurements of brain activity.
Small timing faults were added to the records.
The AI agent must fix the faults.
Tissue is body material.
Another example uses real tissue images.
One image was bent and cut.
The AI agent must line the images up again.
Group C uses real data with no changes.
One example uses an old scanned book.
The scan has 376 pages.
The text reading program makes many errors.
The AI agent must read the scan by itself.
Another example uses a hospital ankle scan.
The AI agent must find the main injury.
Another example uses a cell movie with 800 frames.
The AI agent must track each cell split.
Group D checks law finding.
A law is a rule that explains measurements.
The AI agent must find the hidden rule.
Group E checks special tools.
One task blocks easy tool commands.
The AI agent must write the missing steps.
Group F checks strict rules.
Strict rules limit time, cost, or tries.
The AI agent must plan with care.
The paper then tests four AI systems on 27 tasks.
It records which tasks each system passes.
It studies why the best system passes some tasks.
It studies why the same system fails other tasks.

## Where can this be used?

Teachers can use it to explain AI tests.
Students can use it to learn how benchmarks work.
Researchers can use it to pick better tests.
Builders of AI agents can use it to find failing steps.
Science teams can use it to check helper programs.
Test makers can use it to build new tasks.
New tasks can change the data.
New tasks can change the hidden rule.
New tasks can change the cost limit.
New tasks can change the number of tries.
The paper shows this with math tasks.
It starts with 17 math tasks.
It makes six ordered lists from them.
An ordered list starts broad and adds one rule at a time.
It ends with 350 small task records.
303 of them are ready for new tests.

## Conclusions & takeaways

Many tasks use fake data or changed real data.
Some hard tasks test math and computer work.
Some hard tasks do not test detailed science facts.
Special files and tools matter as much as facts.
The best tested system is named Opus 5.5.
Opus 5.5 is one AI system tested in the paper.
Opus 5.5 does well on fake data.
Opus 5.5 makes its own checks and improves.
Opus 5.5 still fails on real hospital scans.
Opus 5.5 still fails on real cell movies.
All tested systems fail on unclear real scans and images.
Better checks of real evidence are still needed.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Benchmark | A fixed set of tests used to compare systems |
| AI agent | A program that does computer steps on its own |
| Task | One job to finish on the computer |
| Synthetic data | Fake measurements made by a computer program |
| Real data | Measurements from actual experiments or scans |
| Expert reference solution | An answer written by a human specialist |
| Grading script | A program that marks an answer right or wrong |
| Law | A rule that explains measurements |
| Budget | A fixed limit on cost, time, or tries |
| Pass rate | The share of tasks marked correct |
