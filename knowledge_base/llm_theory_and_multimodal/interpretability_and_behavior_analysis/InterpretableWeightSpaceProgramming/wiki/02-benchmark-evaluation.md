[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark evaluation: iWSP on algorithmic, NLP, and brain-encoding setups
**In one sentence:** iWSP is evaluated by having frontier agents hand-write transformer weights without training — solving 13 algorithmic tasks and 3 of 4 NLP tasks — and by having agents write brain-encoding feature maps scored with fixed ridge regression, with interpretability enforced by audits and rebuild tests.
## Key points
- iWSP solves 13 algorithmic tasks (e.g. multiplication, sorting, edit distance, date normalization) and reaches respectable performance on 3 of 4 NLP tasks (TREC, SST-2, MRPC, SNLI), failing on paraphrase (MRPC).
- All 26 Opus runs on algorithmic tasks reach 100% accuracy on both the visible set (200 examples) and the hidden set (2,000 new examples / official test split for NLP).
- Algorithmic runs compress from ~3,400 to ~200 parameters after hitting ~99% visible accuracy within the first tenth of iterations; the smallest 100%-accurate model has median 166 parameters, 29× smaller than the first 100%-accurate model.
- Larger agents compress better at equal accuracy: smallest 100%-accurate algorithmic model median is 166 parameters for Opus 5.5, 41,600 for Sonnet 5.5, 100,000 for Haiku 5.5.
- Training is forbidden (no gradient descent, optimizer, fitting loop, or backprop; no pretrained weights); the agent writes weights directly in closed form over 30–50 iterations in a 3-layer width-64 GPT-style transformer starting from one Python file plus instructions.
- Interpretability is enforced by a separate auditing agent per saved model plus a rerun check (weight-writing code must leave weights unchanged on altered task data) and a rebuild test (fresh session rebuilds from a ≤200-word Opus 5.5 description).
- Brain-encoding setup: the agent writes features f(x); a fixed evaluator fits ridge regression W to predict responses y, scoring Pearson correlation of ŷ = Wf(x) on a visible set, with <10,000 features required and no reading of brain responses.
- Total paper experiment cost is about $17,500 at API list prices including estimated exploratory runs.
---
## Overview of results claimed in this chunk
**Covers:** paper intro summary (pp. 2–3) and Sec. 3 setup/results (p. 4)

| Setting | Claim in chunk |
|---|---|
| Algorithmic/NLP | "iWSP writes transformers from scratch that effectively solve 13 different algorithmic tasks, and achieve respectable performance on 3 out of 4 standard NLP tasks like sentiment classification (Sec. 3)" |
| Visual cortex fMRI | An iWSP model written on one fMRI dataset predicts responses in another better than interpretable baselines, and its computations separate early and higher visual areas (Sec. 4.1) |
| Language fMRI | Interpretability helps debugging by identifying a dataset confound (Sec. 4.2) |
| Audio ECoG | iWSP finds accurate interpretable models that can improve predictive performance of black-box models (Sec. 4.3) |

> "results suggest that frontier agents can help close the gap between highly accurate neural networks, and ones that we can usefully understand."

## Method: interpretable weight-space programming
**Covers:** Sec. 2 (pp. 2–3)

- Follows weight-space programming: prompt an agent to directly read and edit network weights; iWSP adds the requirement that edits be interpretable and iteratively updates weights to optimize performance.
- Interpretability is suggested in the prompt, then enforced by an auditing agent judging whether model changes at each iteration are human-interpretable.
- Each run: frontier coding agent gets a task prompt plus a harness (starting file + non-editable evaluation script); prompt and harness forbid training, optimizers, fitting loops, and downloading pretrained weights.
- Agent may use known interpretable operations (e.g. Gabor filters) but must implement them with only given basic packages such as pytorch; it writes a model, evaluates on a "visible set," and revises for a fixed number of iterations, prompted toward human-understandable solutions.
- Verbatim harness rules quoted in chunk:

> "The model is NEVER trained. The agent must write the weights directly into interpretable_transformer.py. [. . . ] What you CANNOT do: Run any kind of training, gradient descent, optimizer step, fitting loop, or backprop. The model parameters must be set in closed form. [. . . ] The goal is simple: maximize accuracy [. . . ] All else being equal, more interpretable is better. A small improvement that adds ugly complexity is not worth it. Number of model parameters can help serve as a proxy for interpretability, but the real criterion is human-understandable structure in the weights."

- Agent may change architecture and hard-code constants, including hand-built attention circuits and lookup tables; it may not compute the answer with anything outside the network (e.g. a Python function).
- Algorithmic/NLP sandbox: each run has its own folder; restricted Claude Code session with six file and shell tools, no web access, file reads confined to that folder; only shell command besides read-only listings runs the model file.
- Agent learns task format by printing examples from inside its code; after each iteration it sees visible accuracy on a fixed visible set of 200 examples, where the answer is generated token by token and must match exactly.
- iWSP agents here: Claude Code running Opus 5.5, Sonnet 5.5 or Haiku 5.5; constraint-following audits done by Opus 5.5.

## Interpretability audits and hidden-set protocol
**Covers:** Sec. 2 audit paragraph

- Each saved model and its logs are audited by a separate agent for interpretability of edits and constraint violations.
- Data-independence check (algorithmic and NLP tasks): rerunning each model's weight-writing code on altered task data must leave its weights unchanged.
- After the run, models are reevaluated on a "hidden set" never seen in the loop.
- Rebuild test: Opus 5.5 describes the best model per task in at most 200 words; only that description plus the task is given to a fresh session, which rebuilds the model; the rebuilt model is evaluated for how well it reflects the original (e.g. similar predictive performance).

## Algorithmic/NLP experimental setup
**Covers:** Sec. 3 setup (p. 4)

- 17 tasks: 13 algorithmic (multiplication, sorting, edit distance, date normalization, inspired by AdderBoard addition task) + 4 NLP: 6-class question classification on TREC, binary sentiment on SST-2, binary paraphrase on MRPC, 3-way NLI on SNLI.
- Starting point: one Python file defining a small GPT-style transformer with three layers of width 64 by default, a `write_weights(model, task)` function to fill in, and fixed evaluation code; plus one instruction document; prompt tells agent to run 30–50 iterations depending on task.
- Runs: each task run twice with each of Opus 5.5, Sonnet 5.5, Haiku 5.5; about 1,340 iterations per LLM (about 39 per run).
- Hidden set: 2,000 new examples for algorithmic tasks; official test split for NLP tasks. Post-run audit excludes the few non-passing models from results.

## Algorithmic/NLP results
**Covers:** Sec. 3 results (p. 4)

- Opus runs: all 26 algorithmic runs reach 100% visible and hidden accuracy, often by implementing a known algorithm in the weights.
- NLP harder with no known full solution; still 3 of 4 datasets well above naive majority baseline; fails on relatively difficult paraphrase task.
- Accuracy-then-compress pattern: both task types improve accuracy then compress parameters; algorithmic runs reach 99% visible accuracy within first tenth of iterations then compress from ~3,400 to ~200 parameters; NLP runs plateau after ~75% of iterations near 190,000 parameters.
- Smallest model reaching 100% visible accuracy (algorithmic): median 166 parameters; in median run 29× smaller than first model to reach 100%.
- Model comparison: Opus, Sonnet, Haiku all ~100% on algorithmic; Opus and Sonnet outperform Haiku on NLP; better LLMs compress better (smallest 100%-visible-accuracy median: Opus 166, Sonnet 41,600, Haiku 100,000 parameters).

## Brain-encoding evaluation setup
**Covers:** Sec. 2 brain-encoding paragraph (pp. 3–4)

- Agent writes model f mapping stimulus x to features f(x); fixed evaluator fits ridge regression W from f(x) to linearly predict recorded responses y on training stimuli, predicts ŷ = Wf(x) on visible set, returns Pearson correlation between ŷ and y.
- Agent receives only this metric; every candidate within a dataset uses same stimulus split, ridge procedure, and metric.
- Constraints: model may not read brain responses; evaluation rejects candidates with 10,000+ features.
- Default agent Claude Code with Opus 5.5; visual cortex search uses Gemini 4 Carbon. Visual cortex search runs sandboxed with no network and no access to datasets, run directories, or repository; agents see only their workspace and get metrics via restricted interface. Story-listening fMRI and ECoG searches are not sandboxed and rely on prompt plus post-hoc audit.
