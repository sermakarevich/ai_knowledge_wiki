> [[index|Wiki]] | [[summary|Summary]]
# PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090 — Beginner
## What is this about?
PocketRL is a set of computer programs for training a language model.
A language model is defined in the Key terms table below.
The paper shows how to train a 7B model using one RTX 5090.
RTX 5090 and 7B are defined in the Key terms table below.
Training means changing the model step by step so it gives more correct answers.
The training uses mathematics problems.
The model reads a mathematics problem and writes an answer.
A separate checking program reads the answer and says if it is correct.
The model is then changed so correct answers become more common.
The full training took 7.3 hours and cost 4.71 dollars.
The trained model scored 79.9 percent on a test called MATH-500.
MATH-500 is defined in the Key terms table below.
That score is close to models that cost much more to train.
Other groups used eight or sixteen large cards in a data center.
This work used one card that a person can buy for a home computer.
The main result is lower memory use.
Memory is defined in the Key terms table below.
Regular training needed 113 units of memory.
PocketRL needed 18 units of memory.
The unit used here is called GiB.
GiB is defined in the Key terms table below.
So the new method used 84 percent less memory.
It did this without lowering the test scores.
## Why does it matter?
Training with checked answers is a normal step for current models.
But it usually needs many costly computers.
Many small teams and single researchers cannot pay for that.
PocketRL lowers the cost of one training step by 47 to 88 percent.
The numbers come from rented computer prices on 25 November 2026.
At the 7B size, 100 training steps cost 1.40 dollars.
The next cheapest public program cost 6.42 dollars for the same work.
At the 27B size, 100 training steps cost 23.59 dollars on four RTX 5090 cards.
The next cheapest public program cost 102.82 dollars for the same work.
Lower cost means more people can do this research.
Students can train and test ideas without a large budget.
Small companies can build models for mathematics work.
Researchers can repeat results from other groups.
Repeating results is important for checking that claims are true.
It also lowers power use and waiting time.
The 7B run finished in less than 8 hours.
A single person can therefore finish a run in one working day.
## How does it work (in plain steps)?
Step 1. Start with a ready-made model that can already read mathematics.
Step 2. Give the model 16 mathematics problems.
Step 3. For each problem, let the model write 8 different answers.
Step 4. Use a checking program to mark each answer as correct or not correct.
Step 5. Change the model weights a small amount toward the correct answers.
Weights are defined in the Key terms table below.
Step 6. Repeat steps 2 to 5 for 500 rounds at the 7B size.
Step 7. Save memory in the first way.
Normal training stores full details for every planned weight change.
PocketRL stores only a short summary of the planned changes.
The summary keeps the parts of the change that matter most.
The paper reports that the summary keeps 45.5 percent of the change.
A random summary keeps only 7.3 percent of the change.
So the fitted summary keeps much more useful detail.
Step 8. Update the short summary with care.
The program stores one average change and one size number per row.
A row is one line of numbers in a weight table.
This needs 0.61 units of memory instead of 56.74 units.
Step 9. Refresh the summary every 8 rounds.
The program looks at recent model inputs and picks new summary parts.
Old averages are moved to the new parts so past work is not lost.
Step 10. Save memory in the second way.
Normal training keeps weights in 32-bit numbers.
32-bit and 16-bit are defined in the Key terms table below.
32-bit numbers need more memory but keep very small changes.
PocketRL keeps weights in 16-bit numbers.
It adds a small extra 4-bit number for each weight.
That extra number stores the small leftover change.
Small updates are then added over many rounds instead of being lost.
This needs 3.04 units of memory instead of 28.37 units.
Step 11. Use the same 16-bit weights for writing answers and for training.
Older programs kept two separate copies.
Sharing one copy saves 14.19 units of memory.
Step 12. Test the model.
The paper tests on 1,547 mathematics questions.
It reports the share of correct answers across 8 tries per question.
The trained 7B model reaches 43.0 percent across six test sets.
The starting model reached 13.4 percent.
So training raised the score by a large amount.
## Where could this be used?
It could be used to train mathematics helpers at low cost.
A school could train a model to solve and explain school mathematics.
A small team could train a model for engineering sums.
A research group could test new training ideas without renting many cards.
It could be used to study how models learn from correct and not correct answers.
It could be used in places with limited computers.
One RTX 5090 is enough for the 7B size.
Four RTX 5090 cards are enough for the 27B size.
27B means 27 thousand million weights.
It could be used to repeat and check published results.
The code is public.
Low cost makes checks by other groups more common.
The paper only shows results for mathematics and one model family.
More work is needed for other subjects and larger models.
## Key terms
| Term | What it means in plain words |
| Language model | A computer program that reads text and writes text in reply |
| Training | Changing the program step by step so its answers become more correct |
| 7B | 7 thousand million weights in the model; 27B means 27 thousand million weights; more weights means a larger model |
| Reinforcement learning with verifiable rewards | Training where a checking program marks answers as correct or not correct, and the model is changed to give more correct answers |
| Weight | One stored number in the model that affects what the model writes |
| Gradient | The planned change for each weight after seeing correct and not correct answers |
| Optimizer state | Stored numbers that track past planned changes and help set the size of the next change |
| Memory and GiB | Space on the card used to store numbers during training; GiB is the unit for counting that space |
| Graphics card (RTX 5090) | A part of a computer that does many sums at the same time; RTX 5090 is one model that a person can buy |
| 16-bit and 32-bit numbers | Two ways to store a number; 16-bit uses less space, 32-bit keeps finer detail |
| Rounding remainder | The small extra number that stores leftover small changes so they are not lost |
| Accuracy and MATH-500 | Accuracy is the share of correct answers; MATH-500 is a test of 500 mathematics problems |
