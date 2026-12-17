> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Unlocking the Embedding Potential of MLLMs through Causal Reasoning — Intermediate

## The problem

Modern multimodal search asks a model to turn an instruction, an image, a video, or a document page into one
shared vector, then rank candidates by similarity to that vector. Early dual-encoder systems such as CLIP and
BLIP handled plain image-text matching, but they were weak on instruction- conditioned composite inputs,
documents whose meaning depends on layout, and videos whose meaning depends on time. Newer multimodal large
language models, or MLLMs, use one instruction-following backbone for queries and candidates, as in VLM2Vec and
GME, which makes these harder inputs more tractable but turns the backbone into a much more expensive encoder.

Some newer methods go further and write chain-of-thought reasoning before extracting the final embedding, as in
UME-R1. The intended benefit is clear: decompose the input, name the relevant evidence, and only then build the
representation used for ranking. The risk is equally clear. The embedding token can attend mainly to the
original input and barely to the reasoning, so the system can produce fluent steps that look like the cause of a
good match without actually changing the match. A correct retrieval result then proves neither that the
reasoning was needed nor that every step helped.

The training signal makes this hard to detect. Contrastive losses and retrieval rewards usually score the whole
trajectory at the end: the final embedding either ranks the correct target above negatives or it does not.
Useful deductions, repeated restatements, and harmful digressions therefore receive the same credit. On a simple
input, forced reasoning can even hurt, by adding interference that the direct path did not need. The paper's
question is therefore practical rather than philosophical: which reasoning steps measurably change the final
embedding's alignment with the correct target, and can a model keep those steps while dropping the rest?

For a working engineer, the diagnosis matters because the usual fixes are unreliable. Asking a model to reason
more carefully does not show that the extra text moved the embedding. Shortening reasoning by a fixed amount
also does not show which content was redundant. What is needed is an intervention test: hold the input, prefix,
and scoring fixed, remove or perturb one part, and observe whether target alignment changes. Causal-R1 applies
that test twice, first to whole reasoning steps and then to individual tokens.

## Main ideas

1. **Causal-Driven CoT Compression.** Score every reasoning step by masking attention to it while leaving the
   rest of the sequence intact, prioritise steps whose removal barely changes or improves positive alignment,
   delete or minimally repair those steps in that order, and accept an edit only when the fully re-encoded
   shorter chain stays within a bounded loss of alignment against the original chain. The mask score proposes
   edits; it does not by itself approve them.

2. **Causal-Credit GRPO.** After supervised training on the shortened traces, perturb the final generative
   embedding, trace the alignment change back to generated tokens by gradient-times-input attribution, normalise
   those absolute sensitivities to mean-one weights, and multiply them by the ordinary sequence advantage.
   Tokens that the final embedding depends on most strongly are then reinforced or suppressed more than other
   tokens, while the overall direction and average magnitude of the update stay as the sequence reward set them.

3. **Joint Quality and Efficiency Optimization.** Treat data refinement and policy optimisation as one
   intervention-guided pipeline. First prune reasoning that does not contribute to the representation, then
   train on the pruned traces, and finally assign token-level update strength by measured representation
   sensitivity. The aim is better retrieval with shorter reasoning, rather than buying quality with longer
   traces or buying speed by cutting reasoning blindly.

A useful way to read these ideas is as answers to two different credit problems. Compression asks whether a
supervised step deserves to remain in the training data at all. Causal-credit GRPO asks, once the model
generates its own reasoning, which generated tokens deserve a larger share of the reward or penalty. Both
questions replace a plausibility judgement about the reasoning text with a measured judgement about the
embedding that the text produced.

## How it works

Compression begins with the backbone frozen, so the measurement does not drift while edits are being tested. For
a query and its annotated positive target, the method computes the positive embedding once and reuses it across
all proposals. For each reasoning step, it blocks attention from later positions to that step across every
language-model layer and head, keeping the input sequence and the remaining text unchanged. The difference
between unaltered utility and masked utility is the step's masking score: a step whose suppression improves
alignment scores negatively in that convention, a step with little effect scores near the middle of the range,
and a step that supports alignment is the kind whose removal the later verification is expected to reject.

Steps are then considered in ascending masking-score order, meaning the least useful steps are proposed for
deletion first. Deleting a step can break a pronoun, a transition, or a reference to an earlier claim, so the
frozen backbone may make a minimal local repair around the deletion. A repair is rejected if it adds new facts,
restores the deleted content, or requires rebuilding the argument. This locality rule is important in practice:
it prevents the editor from quietly writing a new explanation and then crediting the old step's score for the
new text's quality.

Each proposed chain is re-encoded in full before any decision. An edit is accepted only if the reasoning token
count strictly falls compared with the currently accepted chain and the positive-alignment loss compared with
the original chain remains within a tolerance of 0.005, with at most eight accepted deletions per trace compared
with the unpruned trace that starts with no deletions accepted. The tolerance is against the fixed original
utility, not restarted after each edit, so several small losses cannot each spend a fresh allowance and
accumulate silently. Steps are scanned once in the original score order, without recomputing scores after edits,
which keeps the procedure cheap but also means interacting steps are judged by verification rather than by their
initial individual scores.

The shortened traces are then used in joint supervised fine-tuning. A shared backbone produces a direct
embedding before reasoning and a generative embedding after reasoning, both normalised so candidates can be
ranked by dot product. Three losses update the same parameters: a contrastive loss for the direct embedding
against positives and in-batch negatives, a matching contrastive loss for the generative embedding, and next-
token imitation of the reasoning trace. Each of the three loss weights is set to 1.0, equal to the other two
weights rather than favouring imitation over discrimination or the reverse. The direct branch anchors the model
when reasoning is bypassed, while the generative branch judges whether the retained reasoning actually improves
the representation. The retained training set contains 1,403,865 pairs in total, made up of 548,164 image-based
pairs compared with 684,200 video-based pairs and 171,501 document-based pairs, so the mixture is weighted
toward video rather than toward documents.

In the reinforcement stage, the model samples a group of candidate responses for each input, where the group
contains eight sampled responses per input rather than a single response judged in isolation. Rewards combine
format validity, separation between positive and negative targets, and a bonus when the reasoning-conditioned
embedding separates them better than the direct embedding does. Those rewards are normalised within the group
into a sequence advantage, which keeps sole responsibility for the sign of the update: a token in a good
trajectory is pushed up and a token in a bad trajectory is pushed down, regardless of its attribution weight.

Credit is then redistributed inside each trajectory. Gaussian noise with a scale of 0.05 is added to the final
generative embedding compared with the unperturbed case at a noise scale of 0.00, which recovers ordinary
uniform-credit GRPO because every token receives the same weight. The change in alignment caused by the noise is
traced back by gradient-times- input attribution to each valid generated token before the final embedding token.
Absolute attribution values are normalised to mean one across those tokens and detached before optimisation, so
they scale update strength without flipping its direction or changing its average. The same procedure runs in
the query direction and in the target direction, with the opposite side held fixed, and the two losses are
averaged.

## Evidence

The headline comparison is on MMEB-V2, where small models are grouped across the two-to-three-billion-parameter
range compared with medium models across the four-to-seven-billion-parameter range. Causal-R1 with the smaller
backbone reaches 64.4 overall compared with 64.1 for RIME at the same scale, a gain of 0.3 points against that
named baseline. Causal-R1 with the larger backbone reaches 68.1 overall compared with 67.6 for PILOT at the same
scale, a gain of 0.5 points against that named baseline. Both figures are the highest aggregate scores reported
within their respective size groups compared with the other same-group entries, but the margins over the nearest
named rivals remain below one point in both cases.

The task-level picture is uneven, which is the most useful caveat for deployment. The larger Causal-R1 model
trails PILOT on aggregate video performance, scoring 48.9 compared with 49.4 for PILOT, and it trails GME on
visual-document averages, scoring 75.1 compared with 75.2 for GME. Against that, the smaller variant is reported
strongest in its group on image grounding at 88.9 compared with the other small-group entries on that subtask,
and the larger variant leads its group on image classification at 70.3 compared with the other medium-group
entries on that subtask. Aggregate leadership therefore coexists with specific modalities where a named rival
remains ahead.

On the reasoning-intensive MRMR benchmark, the larger Causal-R1 model scores 50.4 overall compared with 50.2 for
RIME, a gain of 0.2 points against that named baseline. The gains are concentrated in knowledge and theorem
retrieval compared with the mixed changes reported on contradiction tasks, so the small aggregate gain should
not be read as a uniform improvement across every reasoning category. For an engineer, this argues for per-
category evaluation on MRMR-like data instead of trusting the single aggregate number.

The ablations support the pruning stage more directly than they support a sweeping claim about credit
assignment. Causal pruning reaches 62.9 overall compared with 62.8 for standard supervised fine-tuning and 60.8
for random pruning, so it preserves performance against the unpruned baseline while random deletion loses
clearly against both. Among the listed GRPO variants in the ablation table, uniform credit scores 63.5 compared
with 63.0 for entropy-aware weighting and 62.4 for random credit, while the paper text reports intervention-
guided credit as strongest in its setting and the introduction quantifies it as 0.9 points above uniform-credit
GRPO on MMEB-V2 compared with that uniform baseline. Treat the 0.9-point figure as the paper's reported
comparison against uniform credit, and treat the table entries as evidence that badly assigned credit is worse
than even uniform credit.

Two sensitivity results define the safe operating region. Varying the pruning budget shows modest gains when
only a few steps are removed compared with the unpruned baseline, followed by degradation when the budget grows
larger than that small-removal regime. Varying the embedding noise shows near-baseline behaviour at low noise
compared with the no-noise uniform baseline, improvement at moderate noise compared with that same baseline, and
degradation at excessive noise compared with the moderate-noise setting. The pruning criterion comparison points
the same way: positive-similarity drop performs best compared with the other criteria tested, embedding-
similarity drop remains competitive compared with positive-similarity drop, and KL or JS criteria score lower
compared with both similarity-drop criteria while varying more across modalities. The efficiency claim is that
the final model uses 16.1% less encoding time compared with standard supervised fine-tuning, so the speed gain
is measured against the unpruned training recipe rather than against a model that never reasoned at all.

The qualitative cases show both the mechanism and its limits. In one grounding case, deleting the first and
third steps cuts reasoning from 79 tokens to 41 tokens compared with the original trace, a reduction of 38
tokens, while positive-target cosine similarity rises from 0.82550 to 0.83163 compared with the original
alignment value. In one interior-image case, deleting the first and fourth steps cuts reasoning from 87 tokens
to 47 tokens compared with the original trace, a reduction of 40 tokens, while similarity rises from 0.80025 to
0.80405 compared with the original alignment value. Neither case reports candidate rankings, negative-target
similarities, or masking scores compared with the positive-only values shown, so neither case by itself proves a
better retrieval rank. The per-task table is similarly mixed: one rival scores 75.4 on ObjectNet compared with
43.1 for the larger Causal-R1 model on that same dataset, which warns against reading aggregate leadership as
per-task dominance.

## How to apply it

Start by auditing your own reasoning traces with interventions rather than with a plausibility review. Freeze
the scoring backbone, cache positive embeddings, mask one step at a time across all layers, and record the
alignment change for every step. Then compare a causally pruned training set against both the unpruned set and a
randomly pruned set of the same size, because the gap against random pruning is what shows that the ordering
carries information. Keep the pruning budget small at first and increase it only while the score compared with
the unpruned baseline still improves, since the reported pattern is early gains followed by losses at larger
budgets.

Verify every accepted edit by re-encoding the complete chain and checking rank-relevant quantities, not only
similarity to the positive target. The bounded alignment loss used by Causal-R1 explicitly does not guarantee
unchanged retrieval ranks compared with the original ranking, and a step can look unnecessary for one pair
simply because the backbone still sees the original image or instruction. Log negative-target similarities and
candidate ranks for pruned traces, and inspect cases where the text becomes a worse standalone explanation even
though the pair score holds. That check separates genuinely redundant reasoning from reasoning that is merely
redundant given direct visual access.

For credit assignment, reproduce the control experiments before adopting the method. Compare intervention-guided
weights against uniform weights applied to every token equally, against shuffled weights that preserve the same
weight distribution compared with the unshuffled assignment, and against entropy-based weights compared with the
attribution-based ones. Tune the perturbation scale between the no-noise uniform baseline and the excessive-
noise regime where performance degrades compared with moderate noise. Remember that gradient-times-input scores
measure local sensitivity rather than the effect of deleting a token, and validate highlighted tokens against
actual interventions before trusting them in production training.
