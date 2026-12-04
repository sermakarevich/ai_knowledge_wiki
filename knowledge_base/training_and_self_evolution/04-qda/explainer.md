> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# QDA: Closed-Loop LLM Quantization Design with Agents — In Plain Language

## What is this about?

QDA is a system that lets an AI agent design the recipe for shrinking a large language model.

Shrinking here means quantization: storing the model's weights in fewer bits so it is cheaper to serve. A "recipe" is the list of steps used to do that shrinking — which methods to combine, with which settings, and on which example texts.

The problem is that no single recipe works everywhere. The best recipe changes with each model and each precision level.

So instead of a human expert hand-tuning every new model, QDA puts an agent in a loop: it builds a candidate, scores it in minutes, learns from the score, and tries again — dozens of times within a fixed computer budget.

## Why does it matter?

Serving modern reasoning models is very expensive.

These models "think" for thousands of tokens before answering. That long thinking costs a lot of memory and computer time. Quantization cuts both: smaller weights fit on fewer graphics chips, and lower-precision math can run faster.

But picking the recipe by hand does not scale. More than 90 large open models appeared in one recent year, each needing several recipes. Vendors keep hand-written recipes per model, which is slow and often leaves accuracy on the table.

Searching automatically was also blocked by two costs:

- Testing one shrunk reasoning model the normal way takes tens of GPU-hours, because you must generate about ten thousand long answers to get a stable score.
- Building a candidate on a new model shape is slow, because most published methods ship as research code that does not run on new architectures out of the box.

QDA removes both blocks. That is why it gains 0.9 to 2.2 points on average over the best public recipe, and recovers 98.3% of full accuracy on a 320-billion-parameter model.

## How does it work?

Think of QDA as a careful taste-tester working in a safe kitchen. It repeats four steps:

1. Build a candidate from a shared toolbox.

The toolbox holds 21 public methods that all work together and on new model shapes. The agent picks steps such as rotation, smart rounding, scale tuning, and its own example texts, then builds the checkpoint with one `qda` command.

2. Give it a fast similarity score.

Instead of grading long answers, QDA asks: does the small model predict the next word almost like the original model? This difference is called KL divergence. It is measured on fixed example traces the agent never sees, covering math, science, code, and writing. A score takes minutes, not hours, and is 350 to 990 times cheaper than full testing.

3. Spot-check long answers.

Averages can hide late failures such as looping or stopping early. So for promising candidates, the agent asks the model to write full long answers to hard problems it chose itself, and counts wrong, looping, or cut-off answers.

4. Decide what to change next.

The agent weighs both signals. In one real run, example texts from the model itself cut the score gap by 30%, but 12 of 191 answers were cut off. The agent noticed the cut-offs, generated hundreds of hard prompts, added extra tuning on long answers, and beat the best public recipe by 1.3 points.

Three pieces make this safe and fast:

- A composable library builds candidates quickly — one heavy build drops from about 16 GPU-hours to 0.42.
- An evaluator inside the serving engine scores candidates on the same setup they will run on, including kernel quirks.
- A harness keeps the agent in a sandbox with no direct access to test data, checks every tool call, and schedules short scores ahead of long builds so the computers stay busy 72% of the time.

## Where can this be used?

Anywhere a large model must run cheaply without losing its reasoning skill:

- Chat and assistant serving: fit models on fewer chips and answer faster with no extra work at run time.
- Code, math, and science helpers: keep long chains of thought correct, where small errors snowball into wrong answers.
- New model releases: generate a strong low-bit version in hours instead of weeks of expert porting — one 320B search took about 6.5 hours on 16 chips.
- Edge and limited hardware: use 4-bit or 3-bit weights, or new 4-bit float formats, while staying close to full-model quality.
- Model providers and open-source teams: ship smaller downloads — QDA's 320B checkpoint was the smallest at 183.6 GB — that still run on standard fast kernels.

Because the output keeps standard formats, teams do not need custom run-time code. It decodes 1.3 to 1.75 times faster than alternatives that need special kernels.

## Conclusions & takeaways

- No single trick wins everywhere. Rotation helped most in five searches, tuning in four, self-made data in two, and scale search in one.
- Each fix targets one kind of error, so it only helps where that error dominates. Combining overlapping fixes without testing can even waste effort.
- The agent's own data and code matter: every winning recipe used self-chosen example texts, most trained on the small model's own long answers, and several kept agent-written training code.
- Infrastructure matters as much as brains: the same agent with public tools fell 0.5 to 1.3 points behind QDA and wrote three times more code.
- A fixed "best average" recipe does not transfer. It matched the best public recipe at one precision but trailed QDA by 2 to 5 points at harder precisions.
- The lesson: for each new model and precision, run a short closed-loop search with a fast honest score, not a one-size-fits-all recipe.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| Quantization | Storing model numbers in fewer bits so the model is smaller and cheaper to run. |
| PTQ (post-training quantization) | Shrinking an already trained model using only a few example texts, without retraining it. |
| Recipe | The full plan: which shrinking steps to stack, with which settings and example texts. |
| W4A16 / W4A8 / W3A16 / NVFP4 | Shorthand for how many bits weights (W) and activations (A) use, e.g. 4-bit weights with full-precision activations. |
| Calibration data | The small set of example texts used to tune the shrinking; its choice alone changes quality. |
| KL divergence | A number for how differently the small model predicts the next word compared with the original; lower is closer. |
| Long-generation check | Asking the model to write full long answers to catch loops, rambling, or early cut-offs. |
| Rotation (e.g. Hadamard) | Mixing channels together so no single large value causes a big rounding error. |
| GPTQ / AWQ | Two popular rounding tricks: one fixes rounding errors column by column, the other protects important channels by rescaling. |
| Serving kernel | The fast low-level code that actually runs the shrunk math on the chip; each precision needs a matching one. |
