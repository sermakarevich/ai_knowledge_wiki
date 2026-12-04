[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Glance Scoring, Compression, Verdict, and Ruling
**In one sentence:** Compression with an ε-cover lowers each glance score by at most ε and inflates none, the verdict reads two native signals (mean log-likelihood L and yes/no log-odds V) from one frozen-model forward pass over skill plus task, and the ruling sums them as a product of experts S = g + αL + γV before experiments on Qwen3-32B show Gavel leading retrieval and full-pipeline routing on three benchmarks.
## Key points
- Compression lowers each glance score by at most ε and inflates none, and the vote of Eq. (3) inherits the bound for every skill clear of the top-k cuts (Appendix D).
- The cover is built by farthest-first traversal of a skill's keys (Gonzalez, 1985), retaining the key farthest from those already retained until every remaining key lies within ε of them.
- The retained set is also ε-separated, so its size is pinned between the covering and packing numbers of D_s at scale ε (Proposition 2, Appendix D), sizing a skill's bank by ε-distinguishable directions rather than length.
- Since compression coarsens the geometry the query map was trained against, W_q takes one short fine-tune against the training library's compressed banks under the same loss, with W_s and the keys frozen.
- The verdict appends the task to the installed render r(s) and reads L(s|x) (Eq. 4, mean task log-likelihood) and V(s|x) (Eq. 5, yes-over-no log-odds after fixed question u) from one forward pass, leaving the installation pass a reusable prefix.
- The ruling S(s|x) = g(s|x) + αL(s|x) + γV(s|x) (Eq. 6, Hinton 2002 product of experts) treats all three scores as estimates of the same log posterior log p(s|x) up to per-task shifts, with α and γ as exchange rates and tempering exponents fitted on validation data.
- Setup on frozen Qwen3-32B (read-out after block 45 of 64; W_q and W_s 7.9M parameters trained once at τ = 40 on 51,104 SkillRet training queries over 9,084 skills; ε = 0.83 shrinks banks ~8.5× at ≤1.6 points cost; (α,γ) = (1.0,0.025), Δ = 0.133, ~9 verdict candidates on average) is zero-shot on every other library.
- Gavel leads all three benchmarks at both stages by adjudicated Hit@1 (GPT-5.6 Sol (high) comparing committed skill vs. every gold in both orders): +3.8 points on SkillRet, +13.4 on SRA-Bench, +1.3 to 2.7 on Eval-Core over the strongest baseline, with the glance alone strongest at retrieval on SRA-Bench and Eval-Core and within a point of the best embedder on SkillRet.
---
## Compression bound and cover construction
**Covers:** end of §3 (compression tail) — p. 6 top

> "Compression thus lowers each score by at most ε and inflates none, and the vote of Eq. (3) inherits the bound for every skill clear of the top-k cuts (Appendix D)."

| Item | Claim in chunk |
|---|---|
| Bound | Each score lowered by at most ε, none inflated; Eq. (3) vote inherits it for every skill clear of top-k cuts |
| Construction | Farthest-first traversal of a skill's keys (Gonzalez, 1985): repeatedly retain the key farthest from those already retained until every remaining key lies within ε of them |
| Size | Retained set is ε-separated, so size pinned between covering and packing numbers of D_s at scale ε (Proposition 2, Appendix D) |
| Interpretation | "A skill's bank is thus sized by the number of ε-distinguishable directions its tokens span rather than by its length." |
| Repair step | "Since compression coarsens the geometry the query map was trained against, we let W_q take one short fine-tune against the training library's compressed banks under the same loss, with W_s and the keys frozen." |

## The verdict: native signals under the model's full attention
**Covers:** §3.4 — p. 6

> "The single factorized head that makes the glance cheap also denies it the subtler semantic inferences on which a routing decision can turn."

- Once the library is cut to a shortlist, the verdict affords the frozen model's full attention over skill and task together.
- The verdict appends the task to the render r(s) encoded at installation and reads signals from the predictive distribution p_M of one forward pass over this continuation; this follows classical query-likelihood scoring (Ponte & Croft, 1998) and leaves the installation pass a reusable prefix.
- Read-out 1 — likelihood L (Eq. 4):

```text
L(s|x) = (1/|x|) Σ_{i=1}^{|x|} log p_M(x_i | r(s), x_{<i})
```

  - "measures how well the skill anticipates the task (Sachan et al., 2022)."
- Read-out 2 — judgment V (Eq. 5): close the continuation with fixed question u asking whether this skill provides what the task needs (Appendix G), take log-odds of yes over no at the final position:

```text
V(s|x) = log Σ_{t∈Y} p_M(t | r(s), x, u) − log Σ_{t∈N} p_M(t | r(s), x, u)
```

  - Y and N collect spellings of yes and no (Nogueira et al., 2020).
- "Since u follows the task, the causal mask leaves every task position untouched, so one pass yields both read-outs."

## The ruling: a product of experts
**Covers:** §3.5 — p. 6

- Contrast with retrieve-and-rerank: there an embedding similarity screens and a reranker score reorders survivors, superseding similarity — different in kind and role. Gavel's three scores instead estimate the same log posterior log p(s|x) on scales of their own, with uniform prior over the library.
- Glance g reads it contrastively: the span mean training minimizes the multi-positive InfoNCE loss of §3.2, whose optimum is the log ratio of the posterior to the negative-sampling distribution up to a shift shared by every skill under a task (van den Oord et al., 2018); the Eq. (3) vote re-weights tokens and holds that scale.
- Likelihood L reads it generatively: summing Eq. (4) over positions gives log p_M(x | r(s)); under uniform prior Bayes' rule turns this into the log posterior up to another such shift; division by |x| tempers this expert by task length "so a long task cannot outweigh the other two."
- Judgment V is "the model's own posterior on the skill's relevance when asked, a discriminative reading stated rather than derived."
- Ruling (Eq. 6, Hinton 2002):

```text
S(s|x) = g(s|x) + α L(s|x) + γ V(s|x)
```

  - "so that e^S multiplies the three experts, and any one of them can veto a candidate the other two merely tolerate."
  - "The coefficients, fitted on validation data, are both exchange rates that convert the verdict's nats onto the glance's scale and tempering exponents that discount an overconfident expert."
- "Gavel loads the skill whose S is highest among those the glance shortlisted."

## Experiments: setup
**Covers:** §4–§4.1 — pp. 6–7

| Setting | Value in chunk |
|---|---|
| Backbone | Qwen3-32B (Yang et al., 2025), frozen agent backbone |
| Read-out | Matrix-entropy criterion of §3.2 places read-out after block 45 of 64 (Appendix B) |
| Projections | W_q and W_s, 7.9M parameters total, trained once at temperature τ = 40 on 51,104 of SkillRet's training queries (Kang et al., 2026), written by Qwen3.5 over 9,084 skills from public repositories |
| Cover radius | ε = 0.83 fixed on same split; shrinks banks ~8.5× at cost of at most 1.6 points on any benchmark below |
| Exchange rates / margin | (α, γ) = (1.0, 0.025), pruning margin Δ = 0.133, calibrated on SkillRet validation split |
| Verdict shortlist | Only candidates whose glance score lies within Δ of the best, roughly nine on average |
| Generalization | With projections and four scalars held fixed, every number on every other library is zero-shot; Appendix E rebuilds on Gemma backbone; Appendix F ablations |

## Experiments: routing from written tasks and current-practice comparison
**Covers:** §4.2–§4.2.1 — p. 7 (Figure 3 in chunk is garbled/partially numeric)

| Benchmark | Task / library in chunk |
|---|---|
| SkillRet test (v1) | 4,997 Claude-written queries with library of 6,660 held-out skills |
| SRA-Bench (Su et al., 2026) | Tasks from six reasoning and coding benchmarks; 26,262 skills, most from web; no test split, so stratified sample of 861 tasks |
| Eval-Core (SkillRouter's own, adapted from SkillsBench, Li et al., 2026) | 75 real task.md queries against 78K documents in two pools (Zheng et al., 2026) |

- Metric: Hit@1 over full library — whether the single committed skill serves the task.
- Adjudication (gold labels miss adequate skills): GPT-5.6 Sol (high) (OpenAI, 2026c) compares committed skill with every gold in both orders given only task and both documents; credited when it wins at least as often as it loses across all golds; Appendix H has under-annotated examples, unadjudicated scores, human check.
- Baselines: progressive disclosure given a retrieval front end (Qwen3-Embedding-8B, Zhang et al., 2025, top open embedding model on MTEB, shortlists 20); retrieve-and-rerank as SkillRouter ships (0.6B embedder + 0.6B reranker, Zheng et al., 2026) and scaled-up Qwen3-Embedding-8B + Qwen3-Reranker-8B; BM25 lexical anchor; SKILLRET-Emb-0.6B (Kang et al., 2026).
- Headline (Figure 3, "Gavel leads all three benchmarks at both stages"): full pipeline beats strongest baseline by 3.8 points on SkillRet, 13.4 on SRA-Bench, 1.3 to 2.7 on Eval-Core.
- Retrieval stage: glance alone is strongest on SRA-Bench and Eval-Core, within a point of best embedder on SkillRet (candidate-pool recall similar, Appendix H.3).
- Failure mode of trained embedders: SKILLRET-Emb-0.6B and SkillRouter's match the glance on SkillRet but lag once queries shift to Eval-Core task.md project files, and fall below even BM25 once skills shift to SRA-Bench procedural web pages — "the out-of-domain failure dense retrievers are known for (Thakur et al., 2021)."
