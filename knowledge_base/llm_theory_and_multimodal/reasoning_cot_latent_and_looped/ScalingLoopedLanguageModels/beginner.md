> [[index|Wiki]] | [[summary|Summary]]

# Scaling Looped Language Models: Regularization and Efficiency in Depth — Beginner

## What is this about?

A language model is a program that takes in text and writes out text.
A layer is one processing step inside that program.
A parameter is one stored number that controls what a layer does.
This paper studies a very large language model.
That model has about 700 thousand million parameters.
It has 47 layers.
The researchers took layers 2 to 23 and ran them twice.
That means the text goes through those steps, then goes through them again.
A loop means running the same steps a second time.
The second run is called a second pass.
The paper tests three kinds of loops.
The best kind is called the expert-tied loop.
An expert is a small part of a layer that handles some inputs.
Expert-tied means the two passes share the same experts.
The rest of the parts stay separate between the two passes.
The model with this loop is called MiMiMo.
The paper compares MiMiMo with the plain model.
It also compares it with a much larger added block.

## Why does it matter?

Good training text is hard to find.
Training means adjusting parameters using example text.
Because good text is scarce, the same text is used many times.
Repetition means showing the same example again.
Repetition can cause memorizing.
Memorizing means remembering exact examples.
Memorizing can hurt performance on new examples.
Performance means how well the program does.
A validation set is new text from known sources.
A held-out set is new text from outside sources.
Loss is a score for wrong predictions.
Lower loss is better.
The plain model starts to get worse on new text after many repeats.
The loop keeps doing better on new text.
It adds only 0.74 percent more parameters.
The compared larger block adds 38 percent more parameters.
The loop matches that larger block on work tasks.
That saves storage and building cost.

## How does it work (in plain steps)?

1. Start with the trained 700 thousand million parameter program.
2. Select layers 2 to 23.
3. Send text through those layers once.
4. Send the result through those same layers a second time.
5. Share only the experts between the two passes.
6. Keep a separate copy of the other parts for each pass.
7. Train all compared programs on the same examples.
8. Training uses 87 thousand million tokens in total.
9. A token is a small piece of text.
10. A token can be a word part or a number.
11. Most examples repeat up to eight times.
12. Check scores at fixed points during training.
13. Measure loss on training text.
14. Measure loss on validation text.
15. Measure loss on held-out text.
16. Measure pass rate on work tasks.
17. Pass rate means the share of tasks done correctly.
18. A rollout is one full try at one task.
19. Count how many tokens are written per rollout.
20. Compare the loop, the plain program, and the larger block.
21. Keep the loop because it has the lowest loss on new text.
22. Keep the loop because it solves more tasks with less writing.

## Where can this be used?

Coding help is one use.
The paper tests 113 coding repair tasks.
Office work help is another use.
The paper tests 600 office workflow tasks.
Feature requests are another use.
A feature request asks for a change in stored code.
The paper tests 200 such requests.
Long work sessions are another use.
A long session can include many tool calls.
Tool calls are requests sent to other programs.
The loop helps where examples must repeat.
The loop helps where storage must stay small.
The loop helps where answers should be short.

## Conclusions & takeaways

The whole block should repeat together.
Repeating each layer alone does worse.
Sharing only experts does best in this large program.
The loop ends with the lowest loss on new text.
Its validation loss is 0.571.
Its held-out loss is 1.699.
The plain program ends higher on both scores.
The loop matches the 38 percent larger block on tasks.
It uses one fiftieth of the extra parameters.
It fits training text less closely.
It still predicts new text better.
The gain grows with more repetition.
It solves 44.0 percent on coding tasks against 23.0 percent plain.
It writes 11 to 36 percent less text per try.
Careful reuse can beat adding many new parts.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| Language model | A program that takes in text and writes out text |
| Layer | One processing step inside the program |
| Parameter | One stored number that controls what a layer does |
| Expert | A small part of a layer that handles some inputs |
| Loop | Running the same layers a second time |
| Training | Adjusting parameters using example text |
| Validation set | New text from known sources used only for checks |
| Held-out set | New text from outside sources used only for checks |
| Loss | A score for wrong predictions where lower is better |
| Pass rate | The share of tasks done correctly |
