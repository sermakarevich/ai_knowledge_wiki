> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Interpretable weight-space programming builds transparent transformers and brain encoding models — In Plain Language

## What is this about?

Most AI models are black boxes: they predict well, but nobody can
explain in plain words how they reach their answers.

This paper introduces a method called interpretable weight-space
programming (iWSP) that builds models the opposite way — by writing
every connection by hand, in readable code, with no training step.

Think of a trained network as a grown plant — it works, but its
insides grew on their own. An iWSP model is like a clock: every
gear was placed on purpose and can be pointed at and explained.

An AI agent plays clockmaker: it writes weights directly in code
(e.g. setting one connection to +2.5), gets a score back, and
revises its design — over 30 to 600 rounds depending on the task.

Training with backpropagation is strictly forbidden: the agent must
reason like a human scientist — hypothesize, test, improve.

The paper tests this idea in two worlds: schoolbook-style tasks
(adding numbers, sorting lists, detecting sentiment in reviews) and
real brain science (predicting brain activity while people look at
images, listen to stories, or hear sounds).
## Why does it matter?

In science, a prediction without an explanation is not enough.
A brain researcher does not just want to know *that* a brain area
lit up — they want to know *which* feature of the image caused it.

Today's powerful brain-prediction models have exactly this problem:
they predict activity well but cannot say which stimulus features
drive the prediction.

iWSP matters because it tries to give both at once: models that
predict well *and* can be read and checked by a human.

Three results show why that combination is valuable:

- On vision brain data, the hand-written model beats all seven
  standard interpretable baselines and matches a famous black-box
  network in early visual cortex.
- On story-listening brain data, the method caught a hidden flaw in
  the dataset itself — a timing signal at the start and end of each
  scan that looked like language understanding but was not.
- On hearing brain data, the hand-built sound features capture
  something a powerful speech AI (Whisper) misses: combining the two
  predicts brain responses better than either alone.

Trust matters too: regulated fields such as medicine need models
an auditor can actually read — and hand-placed parts are auditable.

## How does it work?

The loop has three characters: the builder, the grader, and the auditor.

1. **The builder (an AI agent).** It reads the task and writes a
   model in plain Python code, setting weights directly — no
   gradient descent, no optimizer, no pretrained weights.
2. **The grader (a fixed evaluator).** It scores the model and
   returns one number. For math and language tasks, the score is
   accuracy (did the answer match?). For brain data, the agent
   writes stimulus features, a simple standard fit (ridge
   regression) maps them to brain responses, and the score is the
   correlation between predicted and real responses.
3. **The auditor (an AI judge plus a rebuild test).** A separate
   agent checks every saved model for cheating (hidden training)
   and for unreadable edits. Then comes the strictest test: one
   agent describes the best model in at most 200 words, and a fresh
   agent — who never saw the code — must rebuild it from that short
   description alone.

If a model can be rebuilt from a 200-word note and still score
nearly the same, it is genuinely understandable, not just
well-commented. On math tasks, rebuilds reach 100% accuracy just
like the originals. On the vision model, rebuilds keep about 96%
of performance; on language brain models, about 87%.

Over iterations the models also get smaller. On math tasks, the
agent first finds *any* working solution (around 3,400 settings),
then keeps trimming until the smallest perfect model has a median
of just 166 settings — small enough for a person to inspect.

The brain models are bigger but still explicit: the final vision
model is an 865-line program with 14 named computations (edge
detectors, color contrast, surface shape, curves), producing about
10,000 features. Each computation's share of the prediction can be
counted exactly, area by area.

## Where can this be used?

- **Brain research.** Searching for which image, sound, or word
  features drive each brain area — with a readable record of every
  hypothesis tried.
- **Dataset auditing.** Catching hidden confounds before they
  pollute results, as happened with the scan-timing signal in the
  story-listening data.
- **Combining with black-box AI.** Adding hand-built features to a
  big pretrained model when each captures something the other
  misses, as with the hearing data and Whisper.
- **Teaching and trust.** Showing students tiny transformers that
  add, sort, or judge sentiment with every step visible — and giving
  regulated domains models an auditor can actually read.
- **Explaining black boxes.** A stated future goal: approximating an
  opaque model with a readable one that behaves the same way.
- **Expert-in-the-loop science.** Because every step is written in
  words and code, a neuroscientist or doctor could suggest the next
  revision, not just accept an output.

Honest limits apply. The agents remix known ideas (textbook
algorithms, classic vision filters) rather than inventing new ones.
The models are shallow, so they trail big pretrained networks on
harder tasks. And searches are slow and costly — about $17,500 in
compute for the whole paper.
## Conclusions & takeaways

- Write models by hand, revise against a fixed score, forbid
  training — and you can still get compact, accurate networks.
- Readability can be tested, not just claimed: audit every model
  and require a fresh rebuild from a 200-word description.
- On vision brain data this approach beats standard interpretable
  baselines and reveals a shift across brain areas, from simple
  edge energy early on to curves and shape patterns later.
- Interpretability pays off twice: it catches dataset flaws and it
  finds signal that black-box models miss.
- The ceiling is real: no new principles invented, shallow designs,
  slow searches. The promise is models that scientists can read,
  test, revise — and trust.

## Jargon decoder

| Term | What it means in plain words |
|------|------------------------------|
| Weight | One connection strength inside a model; a number saying how strongly one part influences the next. |
| Backpropagation | The usual automatic training trick, banned here; it tunes millions of weights by trial-and-error math. |
| Transformer | A popular AI design that reads sequences (words, digits) by weighing which parts to pay attention to. |
| Ridge regression | A simple, standard fitting step: drawing the best straight-line map from features to brain responses. |
| Pearson correlation | A score from −1 to 1 saying how closely predicted and real responses move together; higher is better. |
| Gabor filter | A small pattern detector modeled on early vision: stripes at some angle and size, like an edge finder. |
| Divisive normalization | A brain-like dampening step: a strong response gets toned down when its neighbors are also active. |
| Encoding model | A model that predicts brain activity from the stimulus (image, story, sound) a person experienced. |
| fMRI / ECoG | Two ways of recording brain activity: fMRI scans the whole brain slowly; ECoG reads electrical signals from electrodes on the brain surface. |
| Rebuild (bottleneck) test | The readability check: describe the model in ≤200 words, have a fresh agent rebuild it, and compare scores. |
| Confound | A hidden factor that looks like a real finding but is not — e.g. scan timing mistaken for language understanding. |
