> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation — In Plain Language

## What is this about?

This paper asks a practical question: how can we get a large language model (LLM)
to correctly label the columns of a table?

That task is called column type annotation. Given a column full of values,
pick one term from a fixed vocabulary — for example, RecipeName, Photograph,
Mass, or URL.

The twist is that the setting is deliberately hard: very little training data,
and no helpful headers or captions. Column names are hidden and replaced
with "Column 1", "Column 2", and so on.

The authors test several ways of helping the model on three datasets
(Limaye, WikiTURL, SOTAB V2) and four models
(Llama-8B, Llama-70B, gpt-mini, gpt-4o).

Instead of just showing examples, they have the model write short definitions
for each label, then improve those definitions using its own mistakes,
then test self-correction and fine-tuning.

Every method is judged on two things: accuracy (F1 score)
and cost (tokens used and dollars per column).

## Why does it matter?

Companies sit on huge "data lakes" full of tables with inconsistent
or missing schema information.

If you cannot tell what a column means, you cannot search, join,
or reuse that data. Automatic column labeling is the first step
toward making those lakes searchable.

Labeled data is expensive and metadata is often missing, so methods
that work with little data and no headers are the ones that matter
in practice.

The paper also matters because it compares the full trade-off:
a method that gains 2% accuracy but triples the bill may not be worth it.
Its cost tables make that choice explicit.

## How does it work?

Think of the pipeline as "annotate, then optionally review and fix."

Step 1 — Baselines. The model sees a table serialized as markdown
(first five rows, cells cut at 20 words) and must return its answer as JSON.
Zero-shot gives only instructions and the label list. Few-shot adds five
similar training tables found by embedding search. Self-consistency runs
the model three times and takes a majority vote.

Step 2 — Write definitions. Instead of pasting raw examples into every prompt,
the model writes a one-or-more-sentence definition for each label.
There are three flavors: initial (from background knowledge only),
demonstration-based (from three random training examples per label),
and comparative (tips for telling two confused labels apart).

Step 3 — Self-refine from errors. The model labels a validation set,
its false positives and false negatives are collected per label,
and it is asked to rewrite the definition to avoid those mistakes.
For example, a refined "Review" definition learns to mention books
and products and to distinguish itself from RecipeDescription.

Step 4 — Self-correction. A second reviewer model sees the first answer
plus the table and is asked to correct it, either plain or with
demonstration or comparative definitions attached.

Step 5 — Fine-tuning. The model is additionally trained on the task:
plain training, training with definitions as explanations, or multi-task
training (label columns plus write definitions). Fine-tuned models are
then tested with plain or definition-augmented prompts.

## Where can this be used?

Anywhere tables need automatic meaning attached before search or integration:

- Data-lake search and cataloging: label thousands of headerless columns
  so analysts can find "price", "identifier", or "duration" columns.
- E-commerce and product feeds: normalize seller tables from many sites
  into one vocabulary (the SOTAB web-tables case).
- Wikipedia and open-data tables: annotate WikiTables-style columns
  for knowledge-base lookup and question answering.
- Small-budget projects: use refined definitions in the prompt when you
  only have a few thousand columns and cannot afford fine-tuning.
- Large-scale pipelines: fine-tune once with zero-shot prompts when you
  have tens of thousands of columns, where the per-column price wins.

The Photograph-versus-URL story is a warning for all of these:
retrieved examples can teach the wrong distinction, so definitions
grounded in your own data are safer than blind few-shot examples.

## Conclusions & takeaways

There is no single winner — the best method depends on the model
and dataset combination.

Definitions grounded in your data beat generic dictionary definitions.
Background-only definitions hurt all models; demonstration definitions
gain about 2.4% F1 in 11 of 12 setups, and error-based refinement
adds about 3.9% more in 10 of 12 setups.

Fine-tuning gives the biggest single jump (+6% to +32% F1), and the
absolute best score is fine-tuned gpt-4o plus refined definitions:
91.8% F1 on SOTAB V2, up 4% over fine-tuned zero-shot.

Self-correction mostly fails except on the largest model: only gpt-4o
paired with demonstration definitions gains at least 1.7% on two datasets.

Cost decides the deployment: refined-definition prompting is cheaper in total
for small workloads, while fine-tuned zero-shot costs only $0.002 per column
and becomes cheaper beyond roughly 94,000 columns.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Column type annotation (CTA) | Picking the right vocabulary label for a table column based on its values |
| Label definition | A short written explanation of what a label means in this dataset |
| Demonstration definition | A definition written after looking at three real training examples |
| Refined definition | A definition rewritten by the model after seeing its own validation mistakes |
| Comparative definition | Short tips for telling two easily confused labels apart |
| Self-correction | A second pass where a reviewer model checks and fixes the first answer |
| Fine-tuning | Extra training on the task so the model learns the vocabulary directly |
| Multi-task fine-tuning | Training the model to both label columns and write label definitions |
| Zero-shot / few-shot | Answering with no examples versus with a handful of examples in the prompt |
| Self-consistency | Running the model three times and taking the majority answer |
| Micro-F1 | An accuracy score that balances missed labels and wrong labels |
| Cost per column | The average inference price to annotate one column |
