> [[index|Wiki]] | [[summary|Summary]]

# Freehand: The Bitter Lesson Comes to Agent Harnesses — Beginner

## What is this about?

This paper is about software that lets an artificial intelligence model do computer work.

A model is a computer program that reads text and produces text in reply. It can answer questions and write computer commands.

A harness is the extra software placed around the model when the model is given a task. The harness sends the task to the model, runs the commands the model asks for, and sends the results back to the model.

Many current harnesses give the model a large set of fixed rules before the work starts. The rules say how the model should plan, which ready-made commands it should use, and how old information should be stored.

Freehand is a harness described in this paper. It gives the model very little fixed instruction. It gives the model one way to run computer commands, a record of its own past work that it can change, and a short report of time and cost after each step. The model then makes the remaining choices itself.

The paper tests Freehand on five kinds of computer work. It reports that Freehand completes more tasks correctly than other harnesses, while using less money and less time on average.

The title refers to an observation from earlier work. That observation says that fixed human-written rules help early systems, but later become less useful as models become stronger. The paper says this same change has now happened for harnesses.

## Why does it matter?

People who build harnesses want models to finish tasks correctly, at low cost, and in short time.

Cost here means the money paid to use the model. Models charge based on how much text they read and write. More text means higher cost.

Time here means how many minutes the work takes from start to finish.

Current harnesses add long starting instructions. Some starting instructions are thousands of words long. They also offer many ready-made commands for reading files, editing files, searching text, and viewing the screen. They also store all past steps and shorten them only when a fixed limit is reached.

For smaller and less capable models, these fixed instructions and ready-made commands help. They tell the model what to do next.

For the strongest current models, the paper finds that the same fixed instructions lower the share of tasks completed correctly. They also increase the amount of text the model must read, which increases cost and time.

Examples from the paper:

- A long instruction can cause the model to refuse a safe task.
- A file-reading command can place a whole 78-page file into the record, even when only a few lines are needed.
- A fixed short time limit for a command can force the model to check progress hundreds of times instead of waiting once.

Freehand matters because it removes many of these fixed choices. In the reported tests, the strongest models completed more tasks correctly and used about half as much money per task on average.

It also matters because the effect depends on model strength. With smaller models, the fixed instructions still gave better results. So builders need to match the amount of fixed instruction to the strength of the model.

## How does it work (in plain steps)?

Freehand uses a short written description, one computer command, and a record the model can edit. The work proceeds in repeated steps.

Step 1: The harness shows the task to the model.

The task is a written request, for example to fix a program or to find data in files.

Step 2: The model reads a short description of how the system works.

The description is about 200 words. It says there is one command for running computer instructions, that the model can change its own record, and that it will receive time and cost numbers after each step. It says nothing else is fixed for the model.

Step 3: The model writes a computer command to be run.

There is only one command available, called bash. Bash is a standard way to tell a computer to run programs, list files, read files, write files, and install software. The model can also set how long the computer may work before stopping, from 1 second up to 86,400 seconds, which is 24 hours. If the model gives no waiting time, the wait is 120 seconds.

Step 4: The computer runs the command and returns the result.

The result includes the text the command produced and a number that says whether the command succeeded or failed. The work happens in the folder assigned for the task.

Step 5: The harness adds a one-line report.

The report lists the step number, the current size of the record, the total text read and written so far, the total cost so far, and the total minutes so far. The model sees this report on the next step.

Step 6: The model can shorten or reorder its own record.

The record is a file named transcript.json. It holds the past messages in the form the model provider uses. The provider is the company or service that supplies the model. After each step, the harness writes the record to this file. The model can use the bash command to delete old parts, shorten long outputs, or remove old images. If the changed file has an error, the harness reports the error and keeps the old record.

Step 7: Steps 3 to 6 repeat.

The model sends another command, sees the result, sees the new time and cost report, and may change the record again.

Step 8: The model finishes by replying without a command.

When the model sends a reply with no bash command, the loop stops. That reply should say what was produced and where it is stored. A separate checker then tests whether the task is complete.

## Where could this be used?

This approach could be used wherever a model is asked to do multi-step computer work and cost and time matter.

- Writing and fixing computer programs. The model can run tests, read error messages, change files, and run tests again.
- Science computing tasks. The model can run long calculations, wait for the result in one step, and check the output files.
- Operating a computer screen. The model can run scripts that press buttons, type text, take pictures of the screen, and delete old pictures from the record.
- Office and data tasks. The model can convert files to plain text, search for needed lines, and keep only those lines in the record.
- Research questions that need many sources. The model can open files and web pages, keep useful parts, and remove the rest to keep cost low.

It is most useful when the model is strong enough to plan on its own, when tasks take many steps, and when long outputs would otherwise fill the record and raise cost.

For smaller models, the paper reports that more fixed instruction still gives better results. So this minimal setup is not the best choice for every model.

## Key terms

| Term | Plain definition |
|---|---|
| Model | A computer program that reads text and writes text in reply. |
| Harness | The extra software around the model that sends tasks, runs requested commands, and returns results. |
| Prompt | The starting written instruction given to the model before the work begins. |
| Tool | A defined action the model can ask the harness to run, such as running a command or reading a file. |
| Bash | A standard computer command runner that can start programs and work with files. |
| Transcript | The stored list of past messages and results for the current task. |
| Context | The past messages and results that the model can still see at the current step. |
| Benchmark | A fixed set of tasks used to test and compare harnesses. |
| Score | The share of benchmark tasks completed correctly, stated as a number from 0 to 100. |
| Cost | The money paid for model use, based on the amount of text read and written. |
| Runtime | The amount of time used to finish a task, stated in minutes. |
| Timeout | The maximum time allowed for one command before the computer stops it. |
