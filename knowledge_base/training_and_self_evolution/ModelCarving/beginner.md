> [[index|Wiki]] | [[summary|Summary]]

# Model Carving: Training Transformers That Optimize Their Own Topology — Beginner

## What is this about?

This paper is about a way to train a text prediction program.

A text prediction program is a computer program that reads text and predicts the next word or part of a word.

The most common design for such a program is called a Transformer.

A Transformer is made of many small processing steps placed one after another.

Each step reads a list of numbers, changes the numbers, and passes them on.

There are two kinds of steps used here.

One kind lets each word position collect information from other word positions.

The other kind changes the numbers at each word position on its own, without looking at other positions.

The usual way to build a Transformer is to fix the number, kind, and order of steps before training starts.

Training is the process in which the program reads a large amount of text and slowly changes its internal numbers to make better predictions.

Those internal numbers are called weights.

In the usual way, training only changes the weights.

The number and order of steps stays the same from start to finish.

This paper starts with more steps than needed.

During training, it turns off steps that do not improve predictions enough.

A turned off step is then removed from the program.

The final program has fewer steps and a different list of steps than the starting program.

The decision about which steps to keep is made during training, in the same process that changes the weights.

## Why does it matter?

Training a large program takes a large amount of computer time and electricity.

Running a large program to answer questions also takes computer time for every word it writes.

A smaller program needs less time and less memory to write each word.

Memory here means the short term storage the computer uses while it works.

So a smaller program can answer faster and can run on weaker computers.

This paper reports that programs trained with this method give better predictions for the same total training time.

It also reports that the final programs need 8 to 34 percent less computer work per word.

It reports answers that arrive up to about 1.6 times faster in their speed tests.

It also reports that these smaller programs do as well or better on school style tests of knowledge, math, and reading.

That means less training time is spent on steps that give little improvement in predictions.

## How does it work (in plain steps)?

1. Start with a large Transformer that has extra steps.

2. Give each step its own control number.

3. This control number sets how much the step can affect the numbers passed to the next step.

4. A control number of zero means the step has no effect.

5. Start all control numbers at a small positive value, so all steps are active at first.

6. Train the weights and the control numbers together on the same text.

7. For each step, keep a removal limit.

8. A removal limit is a number that is computed from how much computer work the step uses and how much the program is still improving from reading more text.

9. After each small amount of training, compare the step and its limit.

10. To compare, estimate how much worse the predictions would become if the step were removed.

11. If that worsening is smaller than the removal limit, lower the control number for that step.

12. If the control number reaches zero, mark that step for removal.

13. Every few hundred training updates, build a new version of the program without the marked steps.

14. Continue training the smaller program on more text with the computer time that was saved.

15. Repeat the checks until training ends.

16. Keep the final smaller program with its trained weights.

17. The final program runs with normal software and needs no special support.

## Where could this be used?

This method could be used where a text prediction program must run fast or with limited memory.

One place is a mobile phone that answers questions without sending data to a large data center.

Another place is a laptop that writes summaries or checks grammar while disconnected from the network.

Another place is a customer help chat that must answer many users at the same time with limited computers.

Another place is a school or small company that can only pay for a limited amount of training time but still wants good predictions.

Another place is research on which steps are really needed for tasks such as adding numbers, sorting lists, or combining symbols.

In all these places, the goal is the same: keep prediction quality while using less computer work for each word.

## Key terms

| Term | Plain definition |
| --- | --- |
| Transformer | The common design for a text prediction program, made of processing steps placed one after another |
| Training | The process of reading a large amount of text and changing internal numbers to improve predictions |
| Weight | One internal number that training changes in order to improve predictions |
| Token | A piece of a word that the program reads or writes at one time |
| Step | One processing action in the program, either collecting information across positions or changing numbers at one position |
| Control number | A number for each step that sets how much that step affects the result, where zero means no effect |
| Removal limit | A computed number for each step that is used to decide if the step should be kept or removed |
| Prediction error | A number that says how far the predictions of the program are from the correct next token, where lower is better |
| Validation text | A separate set of text that was not used for training, used only to check prediction quality |
| Training work | The total amount of basic number operations used during training |
| Running work | The amount of basic number operations needed to write one token when the program is in use |
