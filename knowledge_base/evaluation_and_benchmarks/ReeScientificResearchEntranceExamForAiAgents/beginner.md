> [[index|Wiki]] | [[summary|Summary]]

# REE: A Scientific Research Entrance Exam for AI Agents — Beginner

## What is this about?

REE is a set of 100 test tasks for computer programs that do research work. Each task is a real research problem from science.

The problems cover five broad groups: Mathematics and computing with 20 tasks, Physical sciences and engineering with 25 tasks, Life and health sciences with 19 tasks, Earth and environmental sciences with 12 tasks, and Language, society and culture with 24 tasks.

Together these groups include 23 smaller topics and 91 still smaller topics. Examples are materials science, acoustics, chemistry, molecular biology, clinical medicine, linguistics, and operations research.

For each task, the program under test gets 12 hours on the clock to improve a starting solution. The work happens with no internet access, so it cannot look up a ready answer.

During the 12 hours the program can write code, run code, check results, save versions, and stop when it chooses.

At the end, its final version is scored on new test data it has never seen. The same new test data is also used to score the starting solution and a solution made by human experts.

All scores are placed on one scale from 0 to 100. On this scale, 0 means the same result as the starting solution and 100 means the best possible result for the measure used in that problem.

The paper tested four programs: Claude Opus 5.5, GPT-6.1 Sol, GLM-5.3, and Grok 4.7.

Scores in the paper are averages over all 100 tasks.

Each task keeps the goal and the measure used by its own field.

## Why does it matter?

Before REE, most science tests for such programs checked single answers. They asked for one correct answer or for passing a fixed check. They did not measure work over many hours with repeated tries. They also did not cover many sciences in one test.

REE measures repeated improvement over 12 hours across many sciences. It also compares each program with a human expert solution under the same conditions.

The results show a clear difference between programs. Claude Opus 5.5 scored 39.6 on average and GPT-6.1 Sol scored 38.2 on average, while human expert solutions scored 24.4 on average.

Claude Opus 5.5 scored higher than the expert solution on 86 of 100 tasks. GPT-6.1 Sol scored higher than the expert solution on 81 of 100 tasks. Both scored higher than experts in each of the five broad groups.

Both scored above the expert average within the first two hours. By four hours they had reached 87 percent of their final score.

Yet 39.6 is still less than halfway to 100, so scores can still rise much higher toward 100. The other two programs scored near the expert level, 28.6 and 25.3. This shows REE can show clear differences in scores between programs.

The checks at 1, 2, 4, and 8 hours also show that early gains do not show everything, since scores can still change in later hours.

## How does it work (in plain steps)?

Step 1: The program receives the task. It gets a written statement that defines what goes in, what must come out, and how results are measured. It gets a working starting program built with a short and simple method. It gets data for building and checking its method. It works in a closed computer space with fixed computing power and a checking tool.

Step 2: The program works for up to 12 hours. It writes and runs code. It uses the checking tool to score each change on the data it was given. It saves versions of its work with the time of each save. It decides when to stop.

Step 3: The final version is tested on new data. This new data was hidden during the 12 hours. Some of this new data comes from new sources, for example brain recordings from new patients. One scoring tool scores three versions on the same new data: the starting version, the program version, and the human expert version. If a version fails, runs out of time, or writes wrong output, it gets a fixed low value.

Step 4: Each result is placed on the 0 to 100 scale. The scale is 100 times the gain above the starting result, divided by the distance from the starting result to the best possible result. Scores below the start are set to 0. Scores above the best possible result are set to 100.

The expert result on the same scale is called E and the program result is called B. The difference B minus E is called the margin. A margin above zero means the program scored higher than the expert on that task.

Step 5: Progress over time is also scored. The version saved at 1, 2, 4, and 8 hours is scored on the same hidden data after the run ends. This shows how fast the score rises and whether late work still helps.

## Where could this be used?

A research group could use REE to choose between programs for research support. If one program scores higher across many topics, the group can select it.

A builder of such programs could use REE to find groups with low scores. If scores are low in one group of topics, the builder can direct more work there.

A funding group could use REE to measure change over time. If average scores move from 39 toward higher numbers, that shows measured progress.

A science team could use the task setup to test its own methods. The team could take a starting method, allow 12 hours of repeated tries, and test on hidden data.

A teacher could use REE tasks to show the steps of research work: start with a simple method, test changes, keep what helps, and check on separate data.

## Key terms

| Term | Plain definition |
| --- | --- |
| AI agent | A computer program that takes steps on its own to complete a task, such as writing and running code |
| Research problem | A question from active science that has no single known answer and is judged by measured results |
| Starter solution | A complete and working simple program given at the start, which the agent may change or replace |
| Development data | Data given to the agent for building its method and checking progress during the run |
| Held-out test data | New data kept hidden during the run and used only for final scoring |
| Metric | The rule that turns output into a number, such as counting errors or correct labels |
| Upper bound | The best value the metric can take, used as the top of the scale |
| Score B | A number from 0 to 100 showing how far a result moved from the starter toward the upper bound |
| Expert solution | A solution made earlier by people through published work, contest entries, tools, or standard methods |
| Expert baseline E | The score of the expert solution when run on the same hidden data with the same limits |
| Margin M | The program score minus the expert score; above zero means the program scored higher |
| Checker | A tool that runs the current version on development data and reports the metric during the run |
