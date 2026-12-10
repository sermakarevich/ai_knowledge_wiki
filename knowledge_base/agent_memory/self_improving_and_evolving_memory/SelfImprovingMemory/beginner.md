> [[index|Wiki]] | [[summary|Summary]]

# Self-Improving Memory: Meta-Optimization and Harness Distillation for Continual Learning Agents | RAM @ Meta AI — Beginner

## What is this about?

This article is about AI programs that do a series of related jobs, one after another.

Each job is called a subtask.
A subtask is one small task in a longer series of tasks.
The AI starts each subtask with an empty working area.
It cannot see what was on the screen during the last subtask.
The only thing it keeps is a set of files in a folder.
That folder is called persistent memory.
Persistent means it stays saved after the subtask ends.

The article studies how the AI uses that folder.
The AI must decide three things:
1. What facts to save in the folder after a subtask ends.
2. How to arrange those facts in files so they are easy to find.
3. What files to open and read when the next subtask starts.

The instructions that tell the AI what to save and what to read are called the harness.
The harness has two parts: LOAD and OFFLOAD.
LOAD tells the AI what to read from the folder.
OFFLOAD tells the AI what to write to the folder.

At the start, people write these instructions by hand.
The article shows a way for the AI to improve these instructions by itself.
Then the AI practices with the improved instructions.
Then the AI is updated so it keeps much of the skill even after the improved instructions are removed.
The update changes the internal settings of the AI.
These internal settings are called weights.
Weights are numbers inside the AI that control how it responds.

## Why does it matter?

AI programs often do worse when they must remember facts across many jobs.

People now write the save and read instructions by hand.
The article tested four hand-written instruction sets:
summary, retrieval, skill-library, and hypothesis-tracking.
No single set was best for all jobs.
One set was best for database jobs.
A different set was best for code jobs.
A different set was best for a third group of jobs.

This means a person would need to write new instructions for each new kind of job.
That takes time and requires checking many versions.

The article shows that the AI can find better instructions by itself.
On three groups of jobs, the instructions found by the AI scored 56.0 on average.
The best hand-written instructions scored 44.6.
The short general instructions scored 36.1.
Higher scores mean more subtasks were completed correctly.

It also shows that the AI can keep part of this skill in its weights.
After the update, the AI scored 43.1 with only general instructions.
Without the update, it scored 36.1.
Training on its normal runs scored 37.6.
So the new training added 5.5 points over normal training.

This matters because it removes manual work.
The AI improves its own method for saving and reading facts.
It then keeps that method for later jobs.

## How does it work (in plain steps)?

The work has three steps: discover, demonstrate, and distill.
The same AI program does all three steps.

Step 1: Discover better instructions.

1. Start with several hand-written LOAD and OFFLOAD instructions.
2. Run the AI on the full series of subtasks several times with each instruction set.
3. Record everything: what the AI wrote, what it read, what score it received, and what files were left at the end.
4. Keep the instruction sets with the highest average scores.
5. Give the records of those runs to the AI in a reviewing role.
6. In that role, the AI lists repeated failures.
7. Examples of failures are: saving too much text, not recording file locations, or not reading the saved facts before starting.
8. The AI writes new LOAD and OFFLOAD instructions that address those failures.
9. Run and score the new instructions.
10. Repeat for a fixed number of rounds.
11. Keep the instruction set with the highest score on held-out checks.
12. Held-out means subtasks the reviewing AI was not allowed to see while writing the instructions.

Step 2: Demonstrate the skill.

1. Take the best instruction set found in Step 1.
2. Run the AI on the training subtasks with those instructions.
3. Record every step: the instruction text, the AI response, the reasoning text, the file actions, and the file results.
4. Replace the improved LOAD and OFFLOAD text in those records with the short general text.
5. The recorded actions still fit the general text.
6. This is because the general text permits many methods, while the improved text required one specific method.
7. The records now show the AI using good methods while receiving only general instructions.

Step 3: Distill the skill into weights.

1. Collect the edited records from Step 2 across all three groups of jobs.
2. Give equal weight to each group so no group dominates.
3. Train the AI on those records.
4. Training means adjusting the weights so the AI is more likely to produce the same responses and file actions.
5. Count only the words written by the AI, including reasoning and file actions.
6. Do not train on the task requests or the file contents returned by the tools.
7. Test the updated AI with only general instructions on later subtasks it has not seen.
8. The updated AI scores higher than before, which shows part of the skill moved from the instructions into the weights.

## Where could this be used?

This method could be used where an AI does many related jobs in order and must reuse facts.

1. Database work: the AI answers a series of questions about tables.
2. It can save table names, column names, column types, units, and time formats.
3. It can save which columns connect tables together.
4. It can then read those facts before answering the next question.

5. Code repair work: the AI fixes problems in a software project, one after another.
6. It can save file locations, test commands, past errors, and fixes that worked.
7. It can keep a short start file with project facts and a list of past fixes.
8. It can then read that list before fixing the next problem.

9. Repeated office or support jobs: the AI handles a series of requests that share facts.
10. It can save decisions, checked facts, and steps that worked.
11. It can read those saved facts at the start of the next request.

In each case, the AI starts each job with an empty working area and only the saved files carry over.

## Key terms

| Term | Plain definition |
| --- | --- |
| AI agent | A program that receives a request, takes actions such as reading and writing files, and returns a result. |
| Subtask | One small job in a longer series of related jobs. |
| Persistent memory | A folder of files that stays saved between subtasks. |
| Harness | The fixed rules and instructions that tell the AI how and when to use the memory folder. |
| LOAD | The instruction that tells the AI what to read from the memory folder. |
| OFFLOAD | The instruction that tells the AI what to write to the memory folder after a subtask. |
| Task agent | The AI when it is doing the subtasks and using the memory folder. |
| Meta agent | The same AI when it is reviewing past runs and writing better LOAD and OFFLOAD instructions. |
| Weights | Numbers inside the AI that control how it responds to a request. |
| Fine-tuning | Additional training that adjusts the weights using recorded examples of good work. |
