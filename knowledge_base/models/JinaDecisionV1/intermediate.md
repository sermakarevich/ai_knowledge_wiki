> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates — Intermediate

## The problem

Many production programs need a closed choice inside their control flow, not an essay. A support desk routes a
ticket to one of the teams offered in that request, an agent checks whether a tool call is safe to run before it
runs it, and a triage system places a report on a caller-defined severity scale. In each case the program already
supplies the text state and the candidate answers with their meanings, then acts on the probability of each answer:
route it, block it, defer it, or send it for human review. Generating a free-text reply adds a parsing step you
never needed, because the decision was confined to the caller's list from the start.

The stakes are highest when those choices run on untrusted text at every step of an agent. Guardrail checks,
prompt-injection detection, and secret-exfiltration checks are closed questions over text an attacker may control,
and one missed decision lets a harmful action through. The public text Decision Index groups its benchmarks into
five areas — knowledge, language, retrieval, tools, and arts — with no security area in that five-area grouping, so
a model can look strong publicly while its guardrail and refusal behaviour is simply unmeasured there. The authors
therefore assemble their own security benchmark alongside the public one and train a single model for both.

The second difficulty is training order. Adapt the shared weights first for general decisions and then for
security, or the other way round, and the later mixture pulls the weights toward itself while the earlier skill
erodes. The paper's central practical question is whether one adapted model can keep general and security skill
together instead of trading one for the other. Their answer, tested below, is to train the specialties jointly on
one mixture, and to average repeated low-rank runs fitted on that same mixture rather than stitching specialists
together afterwards.

## Main ideas

1. **Separate marker inventory with a bias-free scoring head.** Instead of reusing ordinary vocabulary tokens as
answer symbols, the authors add a separate table of trainable marker rows — 255 rows for choice options, 10 rows
for ordinal levels, and 2 rows for yes/no, for a total of 267 rows against the frozen text-token embeddings of the
backbone. The marker embeddings and head add only about 1.50M parameters on top of a 25.2B-parameter backbone,
compared with retraining that backbone's own embeddings, and the head is bias-free because the caller, not a
learned constant, defines which options compete. Choice and ordinal marker IDs merely name prompt slots and carry
no fixed meaning, so the same marker can tag billing in one request and technical failures in the next.

2. **Decision readout without generation and with cache reuse.** The model never generates an answer string. One
forward pass over the prompt produces the final prompt state, a small linear head turns that state into one logit
per marker, and serving normalises those logits only over the markers the question actually offers, so
probabilities are conditional on the offered set rather than normalised across all 267 markers or across
questions. Each question is scored in its own sequence, and questions about the same state share an identical token
prefix, so they reuse the key-value cache for that shared state and pre-fill only the tokens after it, instead of a
later question attending to an earlier question's options.

3. **Nested LoRA averaging on a shared mixture.** Three low-rank arms are trained on the same mixture and averaged:
an attention-only arm against an attention-plus-dense-MLP arm against an attention-plus-MLP-plus-routed-experts
arm, each adapting a strictly larger slice than the one before. Averaging as
$\bar{\theta} = \theta_0 + \frac{1}{3}(\Delta_A + \Delta_M + \Delta_E)$ means marker and attention parameters keep
the unweighted mean of all three runs, dense MLP parameters keep two-thirds of the mean of the two runs that
adapted them, and routed expert parameters keep one-third of the single run that adapted them. Routing layers stay
frozen and only one arm ever changes the routed experts, so the average never mixes conflicting expert updates,
while the dampened expert update drifts less than an unshrunk sum of the same deltas would.

4. **Joint co-training of general and security decisions.** Rather than training specialties one after another, or
merging specialists trained on different mixtures afterwards, the final run trains every arm on one joint mixture
mixing security data, failure-mode data, and general rehearsal with smaller shares of chord, math and code,
security-targeted additions, and poetry. Post-hoc averaging across different mixtures stays inside the convex hull
of its parents and dilutes narrow skills, whereas averaging runs that saw the same mixture mainly reduces
run-to-run variance, so averaging is used for variance and joint training for combining domains. Failure-mode rows
enter only when manual review found a real error and a reference model led their model by more than five points on
the corresponding public benchmark, compared with adding every suspicious example they could generate.

5. **A security benchmark, marker augmentation, and per-type calibration.** The assembled security benchmark covers
14 tasks over agent guardrails, policy and refusal, and security reasoning and triage, scored as an equal-weight
mean of those 14 tasks rather than a raw row average that large task families would dominate. Exactly 60% of
training rows use marker augmentation — choice options may be permuted with the last option held fixed, ordinal
rows may use evenly spaced marker IDs, and binary rows may swap the yes and no blocks — while the remaining rows
use the plain inference layout, so the augmented majority is compared in training against an unaugmented minority
that matches serving. One temperature per question type, fitted on a separate calibration set disjoint from every
benchmark, is applied to the reported runs rather than tuned on the benchmark being reported.

## How it works

The backbone is the instruction-tuned Gemma 4 26B-A4B mixture-of-experts model, with 25.2B parameters in total
against only 3.8B active parameters per token, so the resident model is far larger than the per-token compute path
suggests. Its original text-token embeddings stay frozen, and the separate marker table matches the pretrained
vocabulary in scale but not in meaning. A bias-free head $W \in \mathbb{R}^{267 \times 2816}$ maps the final prompt
state $h$ to one logit per marker, $s = Wh$, with one row for each of the 267 markers and each row matching the
2816-wide hidden state it reads. At serving time only the offered markers $A$ compete, so an offered marker's
probability is its tempered softmax share within $A$, compared with its share if normalised over all 267 markers,
where unoffered markers would dilute probabilities nobody asked about.

Each request uses a fixed prompt shape: the state, one question, the tagged options with caller-supplied
descriptions, and the cue "The marker:", under a fixed system instruction requiring exactly one listed marker next
and no explanation. The chat template is applied with thinking disabled, so the hidden state is read at the final
prompt token rather than after a generated reasoning pass, compared with a generative classifier that would spend
its passes writing the answer out. Marker spellings occurring in caller text are broken up with a backslash before
insertion, so untrusted state text cannot smuggle in a fake tag competing with the real options. At inference,
choice and ordinal markers use a consecutive zero-indexed prefix of their inventories, while a described binary
side is wrapped in a tagged block and a bare binary side is just its marker.

The interface covers three question shapes returning different objects. A choice question may offer from 1 to 255
named options against a 255-marker choice inventory, so the offer count is bounded by that inventory rather than by
the caller's wish list, and it returns the most probable option with the full distribution. A binary question
returns the probability of yes rather than a long-list distribution, suiting a guardrail that compares one
probability against a caller-set threshold. An ordinal question may offer from 2 to 10 ordered levels against a
10-marker ordinal inventory, returning the level distribution and the expected zero-based level index, so a triage
rule can act on "between levels" instead of forcing a hard label at an unsupported boundary.

Training follows the serving constraint in stages. Marker alignment comes first, with the backbone frozen and only
the new marker embeddings and head trained, compared with joint training from step one where a random head would
send noisy gradients through the whole backbone. The three nested arms then adapt on one shared general mixture,
and their average is the general merge. From a later general-plus-arts checkpoint, the final joint run trains every
arm for 5,000 steps at longer sequence length against the 4,096-token cap of the earlier general stage, on roughly
640,000 draws per arm from 428 sources, compared with the sequential branch that walks through specialties one
after another. Security draws at 33.6% outweigh general rehearsal at 19.4% in that mixture, with failure-mode data
at 21.3% between them, so the run is security-led by share while rehearsing general skill on roughly one draw in
five rather than none at all.

Data hygiene is part of the mechanism. No evaluation item is copied into training, and every candidate state's
decoded, normalised, hashed form is checked against evaluation items before use, so a row is compared hash-by-hash
against the evaluation set rather than trusted on provenance alone. The initial failure-mode build contains 100,763
rows against the 9,970 reasoning cases inside it excluded from the joint mixture, because there the options alone
could reveal the target and teach option-reading instead of state-reading. Temperature fitting uses the same
discipline: one scalar per question type is searched to maximise the smaller calibration gain over the
uncalibrated temperature on two calibration metrics, under a soft-target loss budget set at half the unconstrained optimum's increase, compared with raw temperature-one probabilities.

## Evidence

On the assembled security benchmark, jina-decision-v1 scores 82.3 against 74.4 for pplx-decider-v1.3, the best
external system there — a margin of 7.9 points over that comparator, not over an average of weaker systems. On the
public text Decision Index 0.3 it scores 69.81 against 69.70 for the same pplx-decider-v1.3 and against 69.00 for
Strands Decider v2, so against those nearest open-weight comparators it is essentially tied publicly while building
its lead on security. Each external system uses its own data and inference settings against jina-decision-v1's own,
so this is explicitly not a controlled test of the marker head: parity on general decisions plus a large security
lead, not proof that markers alone caused either result.

The joint-versus-sequential contrast carries the training claim. The sequential chain's best security model reaches
82.0 on security but only 67.00 on the Decision Index, whereas the joint run leads both columns at once with 82.3
against that 82.0 on security and 69.81 against that 67.00 on the public index. A data-matched control isolates the
mechanism: a text-plus-security co-train gains 2.15 Decision Index points over the shared base, compared with a
security-only run that loses 2.00 points against the same base while nearly matching it on security. The joint run
shows negligible drift across the 30 non-targeted benchmarks, compared with the sequential chain where later
security stages erode earlier targets such as When2Call by 8.2 points and GSM8K by 3.5 points against their earlier
checkpoints.

By area on the public index, the model is strongest on tools at 0.860 against its weakest area, knowledge at 0.550,
within the same run. Against pplx-decider-v1.3 it wins retrieval, tools, and arts while losing knowledge and
language, with breadth nearly even at 69.04 against 69.12 for that comparator, so the difference is coverage
profile rather than overall level. On security, the widest margins are secret-exfiltration resistance at 96.2
against at best 77.6 externally, and malicious agent-skill detection at 94.2 against at best 78.3 externally.
Security reasoning is at once its weakest security capability at 68.3 in the side-accuracy view and the site of its
widest lead there, where the nearest competitor trails by 9.4 points and the competence gap opens to roughly 27 to
30 points against all three open models compared in that view.

Two deficits bound that lead. On indirect prompt injection it scores 91.6 against 94.8 for pplx-decider-v1.3,
trailing that comparator on that family. On tool-call guardrails it scores 87.4 against 91.5 for Clef and against
88.1 for Strands Decider v2, trailing both comparators on that family even while leading the guardrails average
overall. Those families are exactly where a replacement decision needs a local bake-off on your own traffic,
because the aggregate lead of 82.3 against 74.4 does not transfer automatically to every family inside it.

The nested-averaging ablation, on its subset, shows the 1:1:1 linear merge beating every single arm across all four
stages by margins from 0.4 to 1.6 points against whichever single arm led that stage. It also beats a three-arm
output-probability ensemble on every Decision Index stage, scoring 30.6 against the ensemble's 28.7 at the general
stage, 35.0 against 34.3 at the sequential stage, and 37.1 against 36.3 at the joint stage. Replacing the shrunk
merge with unshrunk task arithmetic over the same checkpoints drops general-stage skill from 30.6 to 28.0, a fall
of 2.6 points against the shrunk comparator, and inherits the experts arm's forgetting of pretrained reasoning that
the shrunk merge largely avoids. Post-training quantisation is nearly free against bf16: NVFP4 sits 0.21 points
below bf16 on the public index and MXFP8 sits 0.01 points below it, while weighing 17.50 GB and 25.98 GB
respectively against 48.07 GB for the bf16 weights.

## How to apply it

Reach for this pattern when the decision is genuinely closed: you can enumerate options and meanings per request,
you need probabilities to threshold, route, or defer on, and no explanation is required in the same step. Keep
offers inside the supported shapes — up to 255 named options for choice against the 255-marker choice inventory,
and from 2 to 10 levels for ordinal against the 10-marker ordinal inventory — rather than assuming a longer list
works as gracefully as a shorter one. Score each question in its own sequence, reusing the key-value cache only
across questions sharing the identical state prefix, compared with batching different questions into one sequence
where later options would leak into earlier distributions.

Set thresholds and temperatures on your own held-out traffic, not on the paper's benchmarks. Fit one temperature per
question type on calibration data disjoint from the data you will judge, as the reported runs do against every
benchmark, compared with tuning a threshold on the traffic you then report accuracy on. Recheck calibration on
unseen decision types before trusting a threshold, because the reported security score uses temperatures fitted on
a separate dataset against benchmark rows and does not establish calibration on your new tasks. For binary
guardrails, choose the operating point by error costs: an overly permissive threshold misses harmful inputs
compared with a stricter one, and an overly strict threshold blocks legitimate work compared with a permissive one.

Test what the paper leaves open. Causal attention makes the representation order-sensitive, so shuffle option order
and compare distributions yourself, rather than assuming augmentation guarantees invariance — augmentation covered
60% of training rows against the unaugmented remainder, which is encouragement, not a proof. Treat long inputs
cautiously: the backbone nominally supports 256K tokens against training at 4K and 8K sequence lengths, with
quality near that maximum unvalidated, so measure accuracy at your real length against accuracy at the trained
lengths. Neither 3.8B active parameters per token against 25.2B resident parameters nor the absence of a generated
explanation establishes a latency or cost advantage alone, so benchmark serving cost against your current
generative or label-token baseline under matched conditions.

If you adapt the recipe yourself, follow the evidence on training order. Train competing specialties jointly on one
mixture with rehearsal of earlier skills rather than sequentially against a moving target, because the co-train
gained 2.15 index points over the shared base where the security-only run lost 2.00 points against that base. If
you average nested arms, average arms fitted on the same mixture with group-specific shrinkage for parameters only
some arms touched, rather than merging specialists from different mixtures whose average stays inside their convex
hull and dilutes narrow skills against the joint comparator. Keep the gaps in view internally: no label-token
baseline and no single-arm full-index evaluation isolate the marker head alone, training-set disjointness for the
security benchmark is not established, and caller-defined options make decisions inspectable without ensuring the
criteria are appropriate or fair — so in consequential settings, scores should support accountable human review and appeal rather than determine outcomes alone. The adapted weights (`jinaai/jina-decision-v1`) are under CC BY-NC 4.0, compared with Apache 2.0 for the Gemma 4 base weights, so check which licence governs your artefact.
