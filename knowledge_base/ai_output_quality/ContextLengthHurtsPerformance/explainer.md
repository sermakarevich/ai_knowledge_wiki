> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Context Length Alone Hurts LLM Performance Despite Perfect Retrieval — In Plain Language

## What is this about?

Modern chatbots advertise huge "context windows": Llama-3.1-8B says it can read 128,000 tokens at once. The usual story is that when a model does badly on a long input, it is because it **could not find** the important facts in the pile of text.

This paper asks a simple question: what if the model *can* find the facts, and still does worse?

The authors set up a test where finding the facts is guaranteed. They then make the input longer and longer and watch what happens.

- Each input has three parts: the **evidence** (what you need to solve the problem), **filler text**, and the **question**.
- Before solving, the model is asked to repeat the evidence and the question word for word. A single wrong character scores zero.
- The model repeated the evidence correctly almost every time. Llama-3.1-8B did it perfectly on 970 of 1,000 MMLU problems stretched to 30,000 tokens.
- Even so, its accuracy on those problems was **24.2% lower** than on the short version.

So the model "sees" everything and still gets worse answers. The paper's claim is that **length by itself hurts**, even when retrieval is perfect.

## Why does it matter?

- **It challenges a common assumption.** Many tests ("needle in a haystack", "passkey") only check whether a model can find a fact. A good score there is read as "this model handles long inputs well". This paper shows that is not enough.
- **The losses are large.** Across 5 models and tasks in math, question answering and coding, accuracy fell by 13.9% to 85%. The inputs were still well inside the length the models claim to support.
- **It is not about distraction.** You might guess the filler text confuses the model. But the drop also happens when the filler is blank spaces. It even happens when the filler is hidden from the model entirely.
- **It affects real products.** Anyone who pastes long documents, chat histories or tool outputs into a prompt is paying for length that may make answers worse.

## How does it work?

### The test setup

Every input has the shape `[Evidence] [Filler] [Question]`. The evidence is placed at the start, which earlier work found to be the easiest spot for a model. The question is at the end.

Four tasks were used:

| Task | What it is |
|---|---|
| VarSum | Made-up puzzle: 50 integer variables, add up 3 of them |
| GSM8K | School math word problems |
| MMLU | Multiple-choice general knowledge |
| HumanEval | Writing code |

Three kinds of filler were used, from most to least distracting: essays by Paul Graham, plain whitespace, and "masked" tokens that the model is not allowed to attend to.

Retrieval is checked separately from solving. In the retrieval run the model only repeats the evidence. In the solving run it just answers.

### What they found

1. **Retrieval stays high, accuracy falls.** Retrieval slipped by single digits at most up to about 30K tokens. Accuracy dropped much more, and a big part of the drop happened by 7K tokens.
   - Llama-3 on VarSum lost 59 points of accuracy at 7,500 tokens (85 at 30,000) while retrieval fell only 8 to 17 points.
   - Mistral on HumanEval actually retrieved *better* with longer inputs, yet its accuracy kept falling.
2. **Blank filler still hurts.** With whitespace only, the two open models dropped on every task. Examples: Llama on VarSum fell 48 points at 30K, and Mistral on GSM8K fell 30.
3. **Closeness does not save it.** Moving the evidence to sit right before the question still left drops of up to 17% for Mistral and 20% for Llama.
4. **Hiding the filler does not save it either.** With all filler masked, so the model can only attend to evidence and question, Llama-3 and Mistral still dropped at least 7.9%. Llama-3 on HumanEval fell 50%.
5. **Closed models fare better, not perfectly.** GPT-4o and Gemini scored perfectly on VarSum at every length. Still, most models and tasks showed clear losses, for example Claude on MMLU (-41.7 at 7,500 tokens, -67.6 at 30,000).

### The fix: "retrieve, then solve"

1. Ask the model to **repeat the relevant evidence** from the long input.
2. Start a **fresh, short prompt** that holds only that evidence and the question, like opening a new chat.

Results:

- Mistral-v0.3-7B on synthetic GSM8K went from 35.5 to 66.7 at 26,250 tokens, a gain of up to 31.2%.
- GPT-4o on the RULER benchmark improved by up to 4% on a strong baseline (QA1 reached 92.2% at 4K, against 90.4%).

## Where can this be used?

- **Prompt design.** Keep prompts short. If you have a long document, first extract the few passages that matter, then ask your question using only those.
- **Agents and chat tools.** Long conversations and long tool logs can quietly lower quality. Summarising or restarting with a clean, short context can help.
- **Retrieval-augmented systems (RAG).** Feeding in less but better-chosen material may beat feeding in more.
- **Model evaluation.** Test the *use* of retrieved facts, not just whether they can be found. A model can pass retrieval tests and still fail at reasoning over long input.
- **Model comparison.** The gap between open and closed models suggests training choices matter for this problem. The paper does not explain why.

## Conclusions & takeaways

- A long input is a cost on its own. Retrieval ability and reasoning-over-long-input ability are different skills.
- The effect shows up with essay filler, with whitespace, with evidence next to the question, and with masked filler. This points to input length itself, not distraction.
- Splitting "long-context ability" into "find, then solve" is **not enough**. A model can be good at both parts and still fail.
- Reciting the evidence and solving in a short fresh prompt is a cheap fix that recovered much of the loss in the tests.
- Limits to keep in mind:
  - Only two open models, three closed models and four tasks were tested.
  - The fix needs near-perfect retrieval, which is hard in real work.
  - Each experiment was run once. The compute was about 20,000 GPU hours on GH200 chips.
  - The paper shows *that* length hurts but does not explain *why*.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Context length / window | How much text (in tokens) a model can take in at one time |
| Token | A small piece of text, roughly a word or part of a word |
| Retrieval | Finding the right facts in a long input |
| Perfect retrieval | The model can repeat the needed facts exactly, word for word |
| Distraction / filler tokens | Extra text added around the evidence to make the input longer |
| Masking | Hiding tokens so the model is not allowed to look at them |
| Exact match | A strict score where any difference from the original text counts as wrong |
| Needle in a haystack | A test that hides one fact in a long text and asks the model to find it |
| RULER | A benchmark that tests long-context abilities such as multi-document question answering |
| Retrieve then solve | Repeat the evidence first, then answer in a new short prompt |
| Open-source / closed-source model | Weights you can download (Llama, Mistral) versus models used through a company's service (GPT-4o, Claude, Gemini) |
