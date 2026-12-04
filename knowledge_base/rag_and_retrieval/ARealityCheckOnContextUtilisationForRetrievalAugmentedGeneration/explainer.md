> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# A Reality Check on Context Utilisation for Retrieval-Augmented Generation — In Plain Language

## What is this about?

This paper asks whether language models really use the documents they are given in Retrieval-Augmented Generation (RAG).
In RAG you first search for helpful pages, then ask the model to answer using what you found.
Most earlier tests of this skill used fake, simplified passages instead of real search output.
To fix that, the authors built DRUID (Dataset of Retrieved Unreliable, Insufficient and Difficult-to-understand contexts).
DRUID has 5,490 real examples from 1,329 fact-checked claims, plus a larger DRUID+ with 48,517 examples from 2,005 claims.
Each example is a claim plus a piece of web evidence plus labels for relevance and stance.
Claims come from 7 fact-checking sites, balanced across True, False, and Half-true and across before/after 2023.
Evidence was collected like a real RAG pipeline: top 20 Google and Bing hits, split into paragraph chunks under 200 words, filtered to remove claim repeats, and kept by Cohere rerank scores.
At least two pieces per claim were posted before the claim to preserve unleaked evidence.
The original fact-check summary is kept as gold-standard evidence alongside noisy, insufficient, and unleaked pages.
For CounterFact and ConflictQA, stance is inferred rather than annotated: aligned passages count as supports, counter passages as refutes.
All of this is compared against two synthetic sets, CounterFact (template-edited WikiData triplets) and ConflictQA (model-written supporting and counter passages), recast into the same claim-evidence format.

## Why does it matter?

RAG only helps if search finds useful pages and the model actually listens to them.
Until now those two halves were studied separately, with context use tested on clean artificial text.
Real search output is messy: long, confusing, off-topic, unreliable, hedged, indirect, or simply not enough to decide.
Synthetic tests hide that mess because they always provide enough context and make conflicts with model memory unusually sharp.
The paper shows this teaches the wrong lessons: models seem to over-follow supporting synthetic evidence and to be repelled by refuting synthetic evidence, but behave differently on real DRUID pages.
If we tune systems on toy data we may fix rare lab problems and miss common real failures.
That matters most for fact-checking, support answers, and health or news questions where following fresh evidence decides truth.
Ignoring evidence there can entrench stale model memory over current facts.
A realistic benchmark is needed so progress on synthetic puzzles actually transfers to deployed RAG.
Without it, leaderboard gains may not survive contact with real search results.

## How does it work?

The study has three steps: build DRUID, define a fair usage score, and compare synthetic versus real behaviour.
First, every DRUID evidence piece was double-annotated by humans for relevance (relevant or not) and six-way stance (supports, refutes, insufficient-supports, insufficient-neutral, insufficient-contradictory, insufficient-refutes).
About half of retrieved pages turned out insufficient or without clear stance, even with strong commercial search plus reranking.
Traits like length, readability, perplexity, word overlap, entity overlap, hedging, external references, unreliability, date, and source type were detected automatically with rules and zero-shot prompts to Cohere Command R+, after human trait labelling was dropped for disagreement.
Second, Pythia 6.9B and Llama 3.1 8B were asked to judge each claim as True, False, or None, first without evidence then with evidence, using tuned 3-shot prompts (0-shot for comparison) and softmaxed token probabilities.
The new Accumulated Context Usage (ACU) score ranges from -1 to 1 and asks how much probabilities moved toward what the evidence says, scaled by how much movement was possible.
Positive ACU means followed the evidence, zero means ignored it, and negative ACU means context-repulsion, moving away from the evidence.
Third, results show synthetic supporting evidence gets inflated ACU while synthetic refuting evidence often goes negative, strongest on ConflictQA, whereas on DRUID repulsion is rare and supporting ACU is lower.
Llama is on average more faithful and less repulsion-prone than Pythia, and 3-shot beats 0-shot (for example Llama on DRUID 0.84 versus 0.34).
No single trait like length or perplexity predicts ACU well on DRUID, while source bundles do: fact-check pages, gold summaries, and pages published after the claim raise faithfulness to refuting evidence.
Long refuting passages slightly lower faithfulness for Llama on DRUID and ConflictQA, but not on CounterFact, showing even length effects do not transfer.
External references and word overlap mattered little on DRUID, unlike on controlled synthetic sets.
In short, aggregates of style and provenance beat any one surface number.

## Where can this be used?

The direct use is evaluating and debugging RAG for claim verification: give the system a disputed claim plus retrieved pages and check whether True/False/None follows the evidence stance.
The same pattern fits customer support, science and health assistants, and news verification where answers must track fresh pages rather than memory.
DRUID+ can support larger-scale tests and training of filters that flag insufficient, unreliable, or leaked evidence before generation.
ACU can be reused as a fairer usage metric wherever direction matters, because it normalises by possible change and rewards only stance-aligned shifts, allowing comparison across models, prompts, and datasets.
The trait checklist (source, timing, similarity, readability, hedging, references) gives teams concrete places to look when a system ignores good evidence.
The finding that attention-head pruning transfers from sentence completion to claim verification means interpretability tools need not be rebuilt for each task format.
That reuse saves effort when auditing why a model followed or ignored a page.
Teams can then port existing probes to verification with more confidence.

## Conclusions & takeaways

Synthetic tests exaggerate both success and failure: they inflate following of supporting passages and inflate repulsion by contradicting passages.
Real retrieval is hard in a different way: half the pages lack enough signal, memory conflicts are rarer than synthetic data suggests (for example 58% supporting DRUID versus 97% supporting CounterFact for Llama), and no single surface clue signals failure.
Source type beats surface clues: knowing a page is a direct, assertive fact-check matters more than its length or word overlap.
Model choice, prompt choice, and dataset construction all leak into results, so DRUID's model-neutral design is valuable and few-shot tuning is worth doing.
Pythia and Llama behave very differently on every dataset, reminding us not to generalise from one model family.
The practical fix is to test on real retrieved pages, measure with a direction-aware score like ACU, and design for insufficiency by allowing None, asking for more evidence, or abstaining rather than forcing True or False.

## Jargon decoder

| Term | Plain definition |
| --- | --- |
| RAG | Search-then-answer: fetch pages first, then have the model answer from them. |
| Parametric knowledge | Facts stored in model weights from training, versus fresh text supplied at test time. |
| Claim verification | Deciding if a world statement is True, False, or undecidable given evidence. |
| DRUID / DRUID+ | Real claim-plus-web-evidence test sets; DRUID is human-labelled, DRUID+ is larger. |
| CounterFact / ConflictQA | Older synthetic sets from edited facts or model-written passages. |
| Stance | Whether a page supports, refutes, or insufficiently addresses the claim. |
| Memory conflict | Model's no-evidence guess disagrees with what the evidence says. |
| Context-repulsion | Negative ACU: the model moves away from the evidence after reading it. |
| ACU | Accumulated Context Usage, a -1 to 1 score for stance-aligned probability shift. |
| Insufficient / leaked evidence | Pages without enough signal to decide, versus fact-check text that reveals the verdict. |
