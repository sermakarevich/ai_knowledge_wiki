> [[index|Wiki]] | [[summary|Summary]]

# Simplicity is Enough: ReAct Agents for Prompt Optimization — Beginner

## What is this about?

This paper is about how to give better written instructions to an AI system. An AI system here means a computer program that uses a large language model.

A large language model means a program trained on much text that can read and write. A prompt means the written instructions given to that program before it starts a task.

A good prompt tells the program what to do, what steps to follow, and what form the answer must take. A bad prompt is unclear, and the program makes more mistakes.

The paper presents a method named ReAPO. ReAPO means ReAct Agents for Prompt Optimization.

Prompt optimization means the work of finding better written instructions. ReAct means a repeated cycle in which the program writes down what it will do next and then uses a tool.

In this paper, a tool means a fixed computer action, such as running a test or reading results. The main question in the paper is whether a simple cycle of testing and fixing is enough.

The answer reported in the paper is yes. The simple method worked as well as, or better than, more complex methods.

It was tested on six public tests and five business tasks. A public test means a set of questions and correct answers shared openly for checking programs.

A business task means work done inside a company, such as answering product questions.

## Why does it matter?

Good instructions improve results without changing the main program itself. Changing the main program itself can be costly and slow.

Changing only the written instructions is cheaper and faster. Many recent methods use complex search rules.

Complex search rules need many test runs. A test run means asking the AI system to answer one full set of practice questions.

Many test runs cost money, time, and computer use. The paper reports that ReAPO needed 2 to 7 times fewer test runs.

It also reports lower total cost and shorter total time. The reported totals were 17.4 dollars for ReAPO and 64.5 dollars for the main other method.

The reported total time was 5.3 hours for ReAPO and 20.5 hours for the main other method. Lower cost and shorter time make it easier for more teams to improve their AI systems.

The results also held when the improved instructions were moved to a different AI model. This matters because teams often change models and do not want to start again.

## How does it work (in plain steps)?

The method keeps one set of instructions and improves it in rounds. A round means one full pass of testing and revising. There are usually five or six rounds.

Each round has the same clear steps.

Step 1: Test the current instructions.

The system answers a practice set.

A practice set means questions where the correct answers are known. The practice set is called the training set.

Step 2: Collect the scores.

A score means how many answers were correct. The paper also records details for each question.

Details include the input, the program answer, the correct answer, and the recorded steps.

Step 3: Study the worst answers.

The improving program looks at the questions with the lowest scores. It groups mistakes by type of error.

A type of error means a repeated reason for failure, such as missing a name or using a wrong date.

Step 4: Decide which part of the instructions caused the failure.

Some systems have more than one instruction part. Each part controls one stage of the work. A stage means one step in a system that has several steps done in order.

The improving program checks how information moves between stages. It then changes the part most responsible for the failure.

Step 5: Write revised instructions.

The revised instructions add clear rules for the error types found in Step 3. The rules must be general.

General means they apply to new questions, not only to the practice questions. The rules must not copy practice questions and answers word for word.

Step 6: Save the old version before using the new version.

Then run the practice set again with the new instructions.

Step 7: Keep the new version if the score improved.

Go back to the old version if the score became worse.

At the end, select the version with the best practice score.

That version is then checked once on new questions that were not used during improvement.

New questions are called the test set.

## Where could this be used?

This method could be used wherever an AI system follows written instructions.

One use is question answering over documents.

The system reads several documents, finds facts, and writes an answer.

Better instructions can reduce missed facts and wrong answers.

One use is math problem solving.

Better instructions can require checks of middle steps and final form.

One use is checking whether a statement is supported by given passages.

Better instructions can require listing what is known and what is still missing.

One use is following strict form rules.

Better instructions can require exact counts, exact endings, and exact required wrappers.

A wrapper means required marks placed around the answer.

One use is privacy protection when asking an outside program for help.

Better instructions can require replacing names, addresses, and account numbers with placeholders.

A placeholder means a neutral label that hides the private detail.

One use is company support work.

Examples in the paper include product questions, meeting planning, database questions, and claim history advice.

In these tasks, better instructions reduced wrong tool use and improved final answers.

## Key terms

| Term | Plain definition |
| --- | --- |
| Prompt | The written instructions given to an AI program before it starts a task |
| Prompt optimization | The work of testing prompts and revising them to reduce mistakes |
| Large language model | A program trained on much text that can read questions and write answers |
| ReAPO | The simple improvement method in this paper that tests, studies failures, and revises one prompt version |
| ReAct | A repeated cycle in which a program writes down its plan and then uses a tool to carry out the next action |
| Training set | Practice questions with known correct answers, used during improvement |
| Test set | Separate new questions, used only at the end to check the final prompt |
| Score | A count of how many answers were correct, often shown as a percent |
| Error type | A repeated reason for failure shared by several wrong answers |
| Test run | One full check in which the AI system answers a set of questions so results can be scored |
| Transfer | Use of instructions improved for one AI model with a different AI model without further change |
| Privacy protection | Removal of private details from a request before sending it to an outside program |
