> [[index|Wiki]] | [[summary|Summary]]

# Training Language Models to Orchestrate Their Own Exploration — Beginner

## What is this about?

A language model is a program that writes text.
It can answer hard science and math questions.
Training means showing the program many examples so it learns.
This work studies what happens when the program writes very long answers.
At first the program tries new ideas.
Later it repeats the same ideas.
It keeps fixing the same ideas even when they fail.
This work tries to fix that problem.
It uses one program to decide what to try.
It uses other programs to try each idea.
Then the first program reads the results and decides what to try next.
The first program is trained to keep trying new ideas for longer.

## Why does it matter?

Hard questions have many possible ideas.
The correct idea is often not clear at the start.
A program must try many ideas.
It must drop ideas that fail.
It must use what it learns to pick the next idea.
Simply giving the program more time does not help.
It still repeats the same ideas.
Running many copies at the same time also does not help.
Each copy still repeats the same ideas.
Without new ideas the program cannot solve very hard questions.
Better planning of ideas can help science and math.

## How does it work (in plain steps)?

Step 1: Start with one hard question.
Step 2: A planning program lists up to five different ideas.
Step 3: Each idea is given to a separate doing program.
Step 4: Each doing program works only on its own idea.
Step 5: Each doing program returns a short note about what it found.
Step 6: All short notes are saved in one shared list.
Step 7: The planning program reads the question and the shared list.
Step 8: The planning program picks new ideas or repeats good old ideas.
Step 9: Steps 3 to 8 are repeated for up to twelve rounds.
Step 10: The planning program stops when the notes are enough.
Step 11: The planning program writes the final answer from the notes.
Step 12: The planning program is trained in two stages.
Step 13: First it learns from good examples of planning.
Step 14: Bad repeats are removed from those examples.
Step 15: Then it learns from rewards for correct final answers.
Step 16: Early in this second stage it gets extra points for new and useful ideas.
Step 17: Later it gets points only for correct final answers.

## Where can this be used?

It can be used for hard computer science proofs.
It can be used for hard math proofs.
It can be used for hard math questions with a final number answer.
It can be used for hard physics questions.
It can be used for hard chemistry questions.
It can be used for hard biology questions.
It can be used where many ideas must be tried before answering.

## Conclusions & takeaways

Long answers alone do not create new ideas.
Separate planning from doing helps try more ideas.
Training the planning program is needed.
Simple prompts to a normal program do not work.
Training has two useful parts.
Good examples teach planning.
Rewards teach better use of results.
The trained system keeps improving with more work.
It works even on science topics it did not train on.
It still slows down after very long work.
It can keep old bad ideas for too long.
Learning to drop bad ideas is future work.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Language model | A program that writes text answers |
| Training | Showing many examples so the program learns |
| Direction | One clear idea for solving a question |
| Exploration | Trying different ideas to see what works |
| Orchestrator | The program that decides which ideas to try |
| Executor | The program that tries one idea and reports back |
| Redundant | Same as an idea that was already tried |
| Benchmark | A fixed set of hard questions used for testing |
