[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Looping Is Self-Regularizing
**In one sentence:** On repeated data a loop acts as a structural regularizer — fitting training data less closely than the vanilla model but generalizing better, increasingly so with repetition, because the regularization comes from shared weights rather than added depth.
## Key points
- After 87B SFT tokens the loop's training loss is 0.014 higher than vanilla's, yet its validation loss is 0.072 (11%) lower and its held-out loss is 0.057 (3.2%) lower.
- From its minimum at 27B tokens, vanilla validation loss rises by 0.082 versus only 0.042 for the loop, and the loop's training loss crosses above vanilla's at about 46B tokens as repeated samples take over batches.
- Both effects grow with repetition: on sources trained eight times the validation gain grows from 0.036 to 0.105 between 27B and 87B tokens, versus only 0.023 to 0.030 on sources trained once.
- On sources trained eight times, the loop's loss is 0.029 higher than vanilla's on seen samples and 0.089 lower on unseen samples.
- The expert-tied loop generalizes best of the three loops, with held-out loss 0.057 below vanilla versus 0.046 for the model loop, and 0.105 below on 8×-trained validation sources versus 0.090.
- In continued pretraining, upcycling's training loss falls to 0.092 below the loop's but its validation loss ends 0.020 above vanilla while the loop's ends 0.060 below.
- From scratch, the 18-layer model reaches 0.729 training loss versus 0.851 for the loop but ends 0.106 above vanilla on repeated-source validation while the three loops end 0.020–0.053 below.
- Overfitting tracks weight distance between the two passes: upcycling expert copies end 5.2% apart after SFT but 79% apart after continued pretraining, supporting the tie-as-regularizer hypothesis.
---
## 4.1 In fine-tuning on repeated data, the loop fits less but generalizes better
**Covers:** Section 4.1, Figures 1b and 6

> "On repeated data a loop acts as a structural regularizer: in the SFT run the loop fits the training data less closely than the vanilla model but generalizes better, increasingly so as the data repeat."

Repetition matters because scarce high-quality data are trained on for several epochs, and repeated samples are easy to memorize: after a few repetitions the training loss keeps falling while the loss on unseen data tends to turn upward.

**Higher training loss, lower validation loss.** After 87B tokens:

| Metric | Loop minus vanilla |
|---|---|
| Training loss | +0.014 (higher) |
| Validation loss | −0.072 (11% lower) |
| Held-out loss | −0.057 (3.2% lower) |

From its minimum at 27B tokens, the vanilla model's validation loss rises by 0.082, and the loop's by only 0.042.

**Both effects grow with repetition:**

- While many samples are still new, the loop's training loss is the lower one; as repeated samples take over the batches, it crosses above the vanilla model's at about 46B tokens.
- In a separate SFT run in which no sample repeats, the model loop's training loss stays below the vanilla model's to the end.
- Between 27B and 87B tokens the validation gain grows from 0.036 to 0.105 on sources trained eight times, and only from 0.023 to 0.030 on sources trained once.
- On the sources trained eight times, the loop's loss is 0.029 higher than the vanilla model's on seen samples and 0.089 lower on unseen ones.

**In the SFT run the expert-tied loop generalizes best of the three loops.** After 87B tokens its held-out loss is 0.057 below the vanilla model's, against 0.046 for the model loop, and its validation loss on sources trained eight times is 0.105 below, against 0.090. The other two loops regularize as well: each ends with a higher training loss than the vanilla model and a lower validation loss.

## 4.2 Under heavier training, the loop overtakes depth upcycling
**Covers:** Section 4.2, Figures 7 and 8

> "What regularizes is the sharing, not the depth: under the heavier training of the 12-layer model, depth without shared weights overfits, and the loop overtakes upcycling."

The test separates added depth from shared weights using a model of the same depth without shared weights: upcycling (or, from scratch, the 18-layer model). In the SFT run upcycling still generalizes nearly as well as the loop. Under the heavier training of the 12-layer model, depth without shared weights overfits, while the loop keeps its gain.

**In continued pretraining the loop leaves upcycling behind:**

- Upcycling fits the training data more and more closely: with every reading of the repeated data its training loss falls further below the loop's, to 0.092 below at the end.
- Its validation loss on the sources of the repeated data tracks the loop's for the first three readings, then climbs and ends 0.020 above the vanilla model's, while the loop's ends 0.060 below.

**From scratch, the same depth without shared weights overfits.** The 18-layer model reaches by far the lowest training loss, 0.729 against 0.851 for the loop. But its validation loss on the sources of the repeated data ends 0.106 above the vanilla model's, while the three loops end 0.020–0.053 below.

**Overfitting tracks how far apart the weights of the two passes are:**

| Run | Distance between upcycling expert copies | Outcome |
|---|---|---|
| After SFT | 5.2% apart | Upcycling ends just above the loop in validation loss |
| After continued pretraining | 79% apart | Upcycling ends above the vanilla model |
| From scratch (independent init / 18-layer) | Furthest apart | Ends furthest above the vanilla model |

> "We hypothesize that a second pass regularizes through the tie between its weights and those of the first pass, which the loop keeps by construction."
