> [[index|Wiki]] | [[summary|Summary]]

# MaxSail: Navigating the Sea of Web Information with Agentic Search — Beginner

## What is this about?
MaxSail is a computer program for answering hard web questions.
An agent is a computer program that can search the web on its own.
MaxSail is an agent.
Evidence is text from web pages that supports an answer.
MaxSail collects evidence before it answers.
A query is words sent to a search tool.
MaxSail sends many queries for one question.
Training is practice that changes how the program acts.
MaxSail uses staged training.
Staged training means practice in steps from easy to hard.
A model is a computer program that writes text and makes choices.
MaxSail builds models in three sizes.
Verification is checking a proposed answer against collected evidence.
MaxSail checks each answer against its evidence.
A benchmark is a fixed set of test questions with scores.
MaxSail is scored on several public benchmarks.

## Why does it matter?
Many hard questions need facts from several pages.
One search result is often not enough.
Facts must be joined across sources.
Some clues depend on other clues.
A wrong early choice can waste many later steps.
Good practice material is costly to collect.
Scores on final answers give weak guidance for single steps.
Only keeping perfect runs throws away useful steps.
Copying full flawed runs teaches wasteful steps.
MaxSail keeps useful steps from flawed runs.
It also creates hard practice questions with known answers.
It checks answers against evidence at answer time.
Tests show more correct answers with fewer search steps.

## How does it work (in plain steps)?
Step 1: Teach single search choices.
Step 2: Teach when a web search is needed.
Step 3: Teach how to plan subgoals for a question.
Step 4: Teach how to rewrite a failed query.
Step 5: Teach how to join facts into a supported answer.
Step 6: Teach how to find needed passages in pages.
Step 7: Show one improved step with short past history.
Step 8: Repeat with much longer past history.
Step 9: Keep only checked steps from full runs.
An evidence graph is a linked set of facts tied to one answer.
Step 10: Pick a known answer first.
Step 11: Build an evidence graph around that answer.
Step 12: Require only one full answer to fit the facts.
Step 13: Remove extra clues that allow easy shortcuts.
Step 14: Check that the question is fair and solvable.
Supervised fine-tuning is practice where the program copies good runs.
Step 15: Use supervised fine-tuning to teach tool use.
Reinforcement learning is practice where the program earns scores for results.
Step 16: Use reinforcement learning to improve scores and cut steps.
VeriMax is the checking method used when answering.
Step 17: Run one search and propose one answer.
Step 18: Score that answer against the collected evidence.
Step 19: Return the answer only if the score is high enough.
Step 20: If the score is low, list what is still open.
Step 21: Start a new search with that list.
Step 22: At the time limit, return the highest scored answer.
Multi-agent search means several copies search parts in parallel.
Step 23: Split clues among helper copies when more angles help.
Step 24: Recheck open clues for each proposed answer.

## Where can this be used?
Hard fact questions need this kind of search.
Obscure people and places need joined evidence.
Film and book facts need checks across pages.
Science questions need support from sources.
News checks need passage level support.
Long clue chains need open point tracking.
School projects need cited answers.
Help desks need answers with sources.
Any task with short verifiable answers can use it.
Any task with long clue chains can use it.

## Conclusions & takeaways
MaxSail joins staged practice with checks at answer time.
Early practice teaches single choices.
Later practice teaches full searches.
Created questions give verifiable practice.
Copying good runs teaches tool use.
Scored practice cuts search steps.
Checking answers against evidence guides more search.
Parallel helpers add more candidate answers.
Tests show higher scores on hard sets.
Tests show fewer rounds after scored practice.
Long practice runs do not force long live searches.

## Jargon decoder
The table below defines main terms in plain words.

| Term | Plain definition |
|---|---|
| agent | a computer program that can search the web on its own |
| evidence | text from web pages that supports an answer |
| query | words sent to a search tool |
| training | practice that changes how the program acts |
| supervised fine-tuning | practice where the program copies good runs |
| reinforcement learning | practice where the program earns scores for results |
| evidence graph | a linked set of facts tied to one answer |
| VeriMax | the checking method used when answering |
| multi-agent search | several copies search parts in parallel |
| benchmark | a fixed set of test questions with scores |
