# SkillRouter: Skill Routing for LLM Agents at Scale
Source: https://arxiv.org/abs/2603.22455v5
Kind: pdf
Fetched: 2026-10-19T08:49:35.571906+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                         SkillRouter: Skill Routing for LLM Agents at Scale

                                             YanZhao Zheng, ZhenTao Zhang, Chao Ma, YuanQiang Yu, JiHuai Zhu, Yong Wu
                                             Tianze Xu, Baohua Dong,∗ Hangcheng Zhu, Ruohui Huang, Gang Yu
                                             Alibaba Group, Hangzhou, China
                                             zhengyanzhao.zyz, zhangzhentao.zzt, mc524716, yuyuanqiang.yyq, zhujihuai.zjh, wy517954,
                                             xutianze.xtz, baohua.dbh, linran.lr09, wentong, ruohai@alibaba-inc.com



                                                                                             Abstract

                                                     Reusable skills let LLM agents package task-specific procedures, tool af-
                                                     fordances, and execution guidance into modular building blocks. As skill
                                                     ecosystems grow to tens of thousands of entries, exposing every skill at in-
                                                     ference time becomes infeasible. This creates a skill-routing problem: given
                                                     a user task, the system must identify relevant skills before downstream
                                                     planning or execution. Existing agent stacks often rely on progressive dis-
                                                     closure, exposing only skill names and descriptions while hiding the full




arXiv:2603.22455v5 [cs.LG] 20 Jul 2026
                                                     implementation body. We examine this design choice on a SkillsBench-
                                                     derived benchmark with approximately 80K candidate skills, targeting the
                                                     practically important setting of large skill registries with heavy overlap.
                                                     Across representative dense and reranking baselines on this setting, hiding
                                                     the skill body causes a 37–44 percentage point drop in routing accuracy.
                                                     Stronger controls show that the missing signal is body-resident rather than
                                                     a simple length artifact: body-distilled descriptions recover part of the gap,
                                                     but remain 7–21 points below direct all-field routing, while a metadata-
                                                     only encoder trained with the same data remains 14.0 points below its
                                                     all-field counterpart. Motivated by this finding, we present S KILL R OUTER,
                                                     a compact 1.2B body-aware retrieve-and-rerank pipeline. S KILL R OUTER
                                                     achieves 74.0% Hit@1 on our benchmark—the strongest average top-1 rout-
                                                     ing performance among the baselines we evaluate—while using 13× fewer
                                                     parameters and running 5.8× faster than the strongest base pipeline. The
                                                     ranking gains further generalize to a supplementary benchmark indepen-
                                                     dently constructed from three skill sources. In a complementary end-to-end
                                                     study across four coding agents, routing gains transfer to improved task
                                                     success, with larger gains for more capable agents.


                                         1      Introduction

                                         Skills have emerged as a practical abstraction for extending LLM agents with reusable
                                         procedures, tool knowledge, and execution guidance. Recent coding-agent products such
                                         as Claude Code, Codex, and OpenClaw expose reusable skills as a first-class capability
                                         (Anthropic, 2025; OpenAI, 2025; OpenClaw, 2026b). These systems reflect the growing
                                         use of skill registries in real deployments. Presenting every skill to the agent is infeasible,
                                         so real systems need skill routing: retrieving the right skill from a large pool given a user
                                         task. This setting has an important asymmetry: the routing component can inspect all skill
                                         fields, while the agent that eventually consumes the skill usually sees only its name and
                                         description. In deployed agent stacks, this upstream routing decision is a high-leverage
                                         bottleneck: once the wrong skill shortlist is surfaced, downstream planning and execution
                                         have little chance to recover. The question is therefore not only whether an agent can use
                                         a provided skill, but whether the system can find the right skill under severe pool-scale
                                         confusion.
                                         Current agent frameworks implicitly treat metadata as sufficient for selection, yet this as-
                                         sumption has not been tested under open-registry scale and overlap. Existing benchmarks
                                              ∗ Corresponding author.



                                                                                                   1
such as SkillsBench (Li et al., 2026b), ToolBench (Qin et al., 2023), and MetaTool (Huang
et al., 2023) study downstream tool use or tool-choice behavior, but they do not directly
evaluate large-pool upstream skill routing under hidden implementations. On the retrieval
side, ToolRet studies retrieval over 43K heterogeneous tools (Shi et al., 2025), while Tool-
Rerank, CRAFT, and AgentSkillOS study adaptive reranking, toolset synthesis, and skill
organization/orchestration, respectively (Zheng et al., 2024; Yuan et al., 2024; Li et al., 2026a).
These works establish large-scale tool and skill retrieval as important, but do not isolate
which field drives routing under the progressive-disclosure asymmetry studied here. Our
goal is not to claim that every skill-routing benchmark exhibits the same failure mode, but
to study the practically important setting of large skill registries with heavy overlap, where
many candidates can appear relevant for the same query.
We study skill routing on a benchmark with ∼80K skills and 75 expert-verified SkillsBench-
derived queries that instantiate this setting. Our central empirical finding is that, on this
setting, raw name-and-description metadata omits critical body-resident routing signal: re-
moving the body causes 37–44pp drops across representative dense and reranking baselines.
Length-controlled attention, description-length stratification, body-distilled descriptions,
and a metadata-only fine-tuning control jointly rule out simple text-length and training-
signal explanations. Motivated by this observation, we build S KILL R OUTER, a compact 1.2B
body-aware retrieve-and-rerank pipeline. The primary 1.2B configuration (0.6B encoder
+ 0.6B reranker) reaches 74.0% Hit@1 and 70.4% R@10, compared with 68.0% Hit@1 for
the strongest 16B base pipeline—achieving comparable or higher accuracy at 13× fewer
parameters and 5.8× lower serving latency. A scaled configuration with an 8B encoder and
an 8B reranker (16B total) reaches 76.0%. We also validate transfer beyond retrieval metrics:
in a complementary end-to-end study using the natural pool across four coding agents,
S KILL R OUTER improves average task success over the strongest base router in both top-1
and top-10 settings, with the benefit being more pronounced for more capable agents. These
downstream results should be read as end-to-end utility measurements rather than direct
proxies for exhaustive gold-skill recovery, since the agent consumes a bounded shortlist
rather than the abstract annotated set. On a real-pool GPU benchmark the 1.2B pipeline
serves queries at sub-second median latency. We also evaluate the same checkpoints on
SkillBench-Supp, a separate 256-query benchmark with LLM-generated queries and ground-
truth skills drawn from three sources, providing a cross-source transfer test beyond the
75-query expert-verified core benchmark.
Our contributions are threefold:
1. On two complementary benchmarks over an ∼80K-skill pool, we evaluate a 75-query
   expert-verified core set with Easy/Hard robustness tiers and a 256-query LLM-generated
   supplementary set independently constructed from three skill sources. We show that raw
   metadata omits critical body-resident routing signal (Section 3). Body-distilled metadata
   and matched metadata-only fine-tuning recover part, but not all, of the resulting gap.
2. We present S KILL R OUTER, a compact body-aware retrieve-and-rerank pipeline built
   from standard IR components, and identify two training adaptations that are specifically
   necessary in homogeneous skill pools: false-negative filtering to handle near-duplicate
   skills, and listwise reranking loss to resolve fine-grained candidate competition.
3. We show that the routing gains transfer to a complementary end-to-end study using
   the natural pool across four coding agents, and we characterize the compact pipeline’s
   efficiency–accuracy tradeoff on a real-pool GPU serving benchmark.


2   Problem definition and benchmark

Task and metrics. We study skill routing: given a task query q and a large skill pool
S = {s1 , . . . , s N }, retrieve the skill set Gq ⊆ S needed to solve the task. Each skill contains a
name, description, and full implementation body. This creates a hidden-body asymmetry: the
routing system can inspect all skill fields, while the downstream agent initially sees only
metadata. We report Hit@1 as the primary top-1 routing metric, together with MRR@10,
Recall@K (K ∈ {10, 20, 50}; average fraction of ground-truth skills recovered), and FC@10
(fraction of queries whose full ground-truth skill set appears in the top 10). For multi-skill


                                                  2
Type                Name                       Description
Ground truth        speech-to-text             Transcribe audio/video locally with Whisper
                                               and return timestamped text.
Pool distractor     audio-transcriber          General-purpose cloud transcription service
                                               for uploaded audio files.
Hard distractor     video-subtitle-sync        Synchronize subtitle timing to video playback
                                               using audio cues.

Table 1: Illustrative benchmark example. Hard distractors remain topically plausible but
fail the required function.


queries, Hit@1 is defined mechanically as whether any required skill is ranked first. We
therefore report Recall@K and FC@10 to characterize shortlist and full-set coverage more
directly.

Benchmark construction. We build the benchmark from SkillsBench (Li et al., 2026b),
which provides expert-curated task–skill mappings. Starting from 87 SkillsBench tasks, we
exclude 12 generic-only cases whose labels contain only file-type skills (e.g., pdf or xlsx) and
retain 75 core queries: 24 single-skill and 51 multi-skill. We evaluate against an ∼80K-skill
pool assembled from SkillsBench skills plus a large open-source skill collection spanning 51
categories, drawn from Claude Skill Registry Core (Majiayu000, 2026). To probe robustness,
we report two tiers: Easy with 78,361 candidate skills, and Hard with 79,141 candidates
after adding 780 LLM-generated distractor skills that are topically related but functionally
distinct. All main results average Easy and Hard. The Hard additions are generated with
three strategies: same domain but different problem, same technology but different use, and
an over-generalized capability. They serve as a controlled stress test rather than an estimate
of synthetic-skill prevalence. Appendix A reports the exact core-query selection protocol
and a metadata audit of the pool, while Appendix B details distractor generation.

Benchmark credibility and scope. SkillsBench provides expert-curated task–skill map-
pings rather than weakly inferred labels. The Easy/Hard split isolates two failure modes:
standard large-pool retrieval in Easy, and confusion among functionally close but incorrect
alternatives in Hard. Table 1 illustrates this design: Hard distractors are same-domain,
same-technology, or over-generalized alternatives that remain superficially plausible but fail
the required function, and serve as a targeted stress test for function-level confusion rather
than an estimate of distractor prevalence in natural repositories. The 75 core queries span 55
application domains across eight super-categories, with no single super-category exceeding
17% (Appendix A). This targets the practically important setting of large skill registries with
heavy overlap, common in community ecosystems and internal tool catalogs.

3   What signals drive skill selection?

Current agent frameworks typically expose only a skill’s name and description, implic-
itly assuming that metadata is sufficient for selection. We test this assumption on the
paper’s main benchmark, reporting the Easy/Hard average used elsewhere. We use nd for
name+description only and all-field for name+description plus a body prefix capped by
each model’s input budget (Section 4). Figure 1 compares Qwen3-Emb-0.6B, the strongest
encoder-only base model (Qwen3-Emb-8B), and the strongest base retrieve-and-rerank
pipeline (Qwen3-Emb-8B × Qwen3-Rank-8B). Appendix Table 11 reports the corresponding
per-tier values.

Body removal collapses performance across method families. Qwen3-Emb-0.6B falls
from 56.0% to 18.7%, Qwen3-Emb-8B from 64.0% to 25.3%, and Qwen3-Emb-8B × Qwen3-
Rank-8B from 68.0% to 24.0%. This collapse is therefore not tied to a single model choice:
across encoder-only retrieval and reranking, removing the body removes a critical routing
signal and sharply degrades top-rank performance.


                                               3
                   (a) Body Removal on the Main Benchmark
                            Name+Desc only      Full skill text                          (b) Length-Controlled Attention Summary
                                                                                       100% 96.5% 98.1%               Token share
Qwen3-Emb-0.6B                                        +37.3pp                                                         Layer 19
                                                                                        80%    72.0%                  Layer 27
                                                                                        60%
  Qwen3-Emb-8B                                                +38.7pp          Share
                                                                                        40%                           Short name field spikes
                                                                                                              26.3%   3.0% tokens -> 26.3%
Qwen3-Emb-8B x                                                        +44.0pp           20%
 Qwen3-Rank-8B                                                                                            3.0% 1.5%    0.5%1.8%0.4%
                                                                                         0%
             0.0   0.1     0.2    0.3   0.4   0.5     0.6         0.7        0.8                Body          Name        Desc
                          Avg Hit@1 (core; Easy + Hard)

Figure 1: Body access is a critical routing signal. Left: Averaged over Easy and Hard,
removing body reduces Hit@1 by 37.3pp for Qwen3-Emb-0.6B, 38.7pp for Qwen3-Emb-8B,
and 44.0pp for Qwen3-Emb-8B × Qwen3-Rank-8B. Right: A length-controlled diagnostic:
the body occupies 96.5% of skill tokens, yet the 3.0%-token name field peaks at 26.3%
attention in layer 19 before the final layer returns to 98.1% body attention.


                         System                              Raw nd Oracle nd All-field
                         SkillRouter-1.2B pipeline                    .273             .527            .740
                         Qwen3 0.6B × 0.6B                            .267             .567            .640
                         Qwen3 8B × 8B                                .240             .613            .680
                         Encoder-only, matched training for each input regime
                         Fine-tuned, nd input           .513        .320                                 –
                         Fine-tuned, all-field input      –           –                                .653

Table 2: Stronger metadata controls on the main benchmark (Hit@1, Easy/Hard average).
Oracle nd is a query-blind, body-informed replacement; Appendix E gives its exact con-
struction. The fine-tuned encoders are trained separately on the same 37,979 pairs; .320
applies the GT-only Oracle replacement to the nd-trained encoder.


Body-distilled metadata recovers part, but not all, of the gap. Table 2 tests a stronger
counter-hypothesis than naturally written descriptions. For each GT skill, GPT-5.4-mini
creates a query-blind, body-grounded summary from its name, description, and body. This
oracle nd raises the three pipelines from 24.0–27.3% to 52.7–61.3%, confirming that the
missing information is body-resident rather than a simple consequence of adding tokens.
Direct all-field routing still leads by 6.7–21.3pp in the tested pipelines; on SkillBench-
Supp, the corresponding residual is 5.1–12.1pp. Appendix E gives the exact Oracle-ND
construction and the complete supplementary result.

Matched metadata-only fine-tuning does not close the gap. We also fine-tune Qwen3-
Emb-0.6B on nd-only inputs with the same 37,979 query pairs and negative recipe used by
the all-field encoder, withholding body in both training and inference. Under this matched
comparison, the nd-only encoder reaches 51.3%, whereas the all-field encoder reaches
65.3%. Thus, withholding body in both training and inference leaves a 14.0pp gap. For
the separate GT-only Oracle-ND diagnostic, the nd-trained encoder changes from 51.3% to
32.0%; this intervention is not a corpus-wide metadata rewrite and should not be read as a
third matched training regime.

Length-controlled diagnostics support the same interpretation. For each query–skill pair,
we average the last decision token’s attention over heads, sum it within name, description,
and body spans, and normalize across those fields; field token share provides the length
baseline. The name field covers only 3.0% of skill tokens yet rises to 26.3% attention at
layer 19 before the final layer returns to 98.1% body attention. Final-layer body attention
exceeds body token share on 69/75 queries and is uncorrelated with absolute body length
(r = 0.04). Separately, the nd→all-field gap remains 26.9, 50.0, 39.5, and 31.8pp across


                                                                  4
Figure 2: S KILL R OUTER pipeline. A bi-encoder retrieves top-20 candidates from the ∼80K
pool; a cross-encoder reranks them. Both stages use name, description, and body content,
motivated by Section 3.


increasing ground-truth description-length quartiles, including descriptions longer than 35
words. These are diagnostic rather than causal results, but they argue against a pure length
explanation; the oracle-nd experiment more directly tests description information quality.
Appendices C and D provide the full layer-wise, query-level, and description-quartile
analyses.

Implication. Raw community metadata omits discriminative body information. A router
can read it directly or partially compile it into richer metadata; direct all-field routing is
strongest here. This motivates S KILL R OUTER in the next section.


4   SkillRouter: a compact body-aware routing recipe

Motivated by the body-access finding in Section 3, we present S KILL R OUTER, a compact
body-aware retrieve-and-rerank pipeline tailored to large, homogeneous skill pools. Its
main contribution is a setting-specific routing recipe, together with two training adaptations
that materially improve performance in this regime: false-negative filtering to handle
near-duplicate skills that corrupt contrastive learning, and listwise reranking to resolve
fine-grained competition among topically similar candidates. We do not introduce a new
encoder or reranker architecture; rather, we show that these choices are important in this
setting and that the resulting compact pipeline occupies a favorable efficiency–accuracy
frontier.
Concretely, S KILL R OUTER is a body-aware two-stage pipeline: a bi-encoder first retrieves a
short candidate list from the ∼80K pool, and a cross-encoder then reranks those candidates
using all skill fields within fixed input budgets. Our primary configuration uses a 0.6B
encoder and a 0.6B reranker, for 1.2B parameters total. Figure 2 summarizes the training
setup and the two-stage inference path.

Bi-encoder retrieval. We fine-tune Qwen3-Emb-0.6B (Zhang et al., 2025) on 37,979 syn-
thetic (query, skill) pairs. Skills are sampled from the ∼80K community pool with stratified
sampling to ensure category diversity. For each sampled skill, GPT-4o-mini generates a
realistic task description from its metadata and body while being instructed not to reveal
the skill name, so generated queries reflect functional need rather than lexical identity.
Benchmark-labeled skills are excluded from training supervision, ensuring the encoder


                                              5
learns transferable routing patterns rather than memorizing benchmark skills. We optimize
the retriever with in-batch InfoNCE over all-field skill inputs. At inference time, the encoder
embeds the full skill inventory offline and retrieves only the top-20 candidates, giving the
second stage a narrow but still diverse decision set. Appendix F gives the full construction
procedure and query-generation prompt.

Hard negative mining. In practice, a single user request may match dozens of superfi-
cially relevant skills—e.g., multiple “git” or “docker” management tools—while only one
provides the specific capability needed. Random negatives cannot teach the encoder to
make these fine-grained distinctions. Each query is paired with 10 negatives from four
complementary sources: semantic neighbors (4 per query) retrieved by the base encoder’s
embeddings, lexical matches (3) via BM25 scoring, taxonomy distractors (2) from the same
skill category, and random negatives (1) from a different category. This mixture forces the en-
coder to distinguish semantically close alternatives, lexical confounders, and same-category
distractors simultaneously, precisely where body access becomes operationally important.

False negative filtering. Because the hard negatives above are mined from a pool where
the same capability is often independently implemented by different authors under different
names, the mined candidate set inevitably includes skills that are functionally equivalent
to the ground truth. Treating these as negatives corrupts the contrastive signal. We apply
a three-layer filter: name deduplication, body-text overlap (trigram Jaccard > 0.6), and
embedding similarity (> 0.92), removing approximately 10% of mined negatives. Section 5.3
shows that this filtering contributes +4.0pp Hit@1. Appendix F provides the complete
mining and filtering details.

Cross-encoder reranking. The retriever supplies the top-20 candidates to a fine-tuned
Qwen3-Rank-0.6B (Zhang et al., 2025), which scores each query-skill pair using flattened
all-field skill text. Training uses 32,283 candidate lists retrieved by SR-Emb-0.6B, each
containing 20 skills with binary relevance labels; the same false-negative filtering pipeline as
the encoder stage is applied. We adopt listwise cross-entropy rather than pointwise binary
classification: once the retriever has narrowed the pool to 20 candidates, the remaining
skills are often all topically plausible, so the reranker must compare candidates against one
another rather than score each independently. Section 5.3 shows that listwise training is
essential, outperforming the pointwise variant by 30.7pp Hit@1.

Implementation details. Both models are trained on a single GPU. At inference time, skills
are pre-embedded offline; a live query requires one encoder forward pass, approximate
nearest-neighbor search, and reranking of 20 candidates. The encoder handles large-pool
recall, while the reranker spends its all-field capacity on fine-grained distinctions among
similar candidates. The encoder caps query, description, and body text at 1,500, 300, and
2,500 characters, respectively, with a 2,048-token maximum; the reranker caps description
and body at 500 and 2,000 characters with a 4,096-token maximum. Both models train for
one epoch with AdamW on a single 96GB GPU; encoder and reranker learning rates are
2×10−5 and 1×10−5 . A sweep over K ∈ {10, 20, 50} selects K =20: it matches or exceeds
the alternatives on both tiers while retaining sufficient candidate coverage. Exact input
templates and training settings appear in Appendix G, and Appendix H reports the top-K
ablation.


5     Experiments

5.1   Setup

Our primary evaluation uses the benchmark in Section 2: 75 core queries over an ∼80K
skill pool, evaluated on both Easy and Hard tiers and averaged unless otherwise noted. To
assess generalization beyond this core benchmark, we report results on a supplementary
benchmark in Section 5.4. Our primary metric is Hit@1, with MRR@10 as a secondary
ranking metric. For multi-skill queries, we additionally report Recall@K and FC@10 as


                                               6
  Model                     Params    E-Hit@1       H-Hit@1   A-Hit@1    A-MRR@10      A-R@20
  BM25                      –           .347         .280      .314         .365         .365
  BGE-Large-v1.5            335M        .613         .587      .600         .653         .668
  gemini-embedding-001      –           .613         .560      .587         .650         .687
  text-embedding-3-large    –           .640         .600      .620         .658         .664
  Qwen3-Emb-0.6B            0.6B        .587         .533      .560         .638         .637
  Qwen3-Emb-8B              8B          .653         .627      .640         .698         .726
  SR-Emb-0.6B               0.6B        .667         .640      .653         .723         .754
  SR-Emb-8B                 8B          .693         .667      .680         .731         .777

Table 3: Encoder-only retrieval results on the 80K skill-routing benchmark. The tuned 0.6B
encoder (highlighted) outperforms the 13× larger base encoder, showing that task-specific
training compensates for scale in this setting. E/H/A denote Easy/Hard/Average. R@20
reflects candidate coverage for downstream reranking.


coverage metrics: R@10 serves as the main shortlist-coverage metric, while FC@10 provides
a stricter full-coverage view. All models in the main results use all-field skill inputs; metadata
controls are summarized in Section 3. Unless otherwise stated, rerankers operate on the
encoder’s top-20 candidate list.

Input formats and baselines. Each skill contains a name, description, and body; we use
all-field (all three fields, capped as specified in Section 4) and nd (name+description only).
All tuned models in the main result tables use all-field inputs.

Encoder baselines.     We compare four encoder families:
• Sparse retrieval: BM25 (Robertson & Zaragoza, 2009) over all-field skill inputs.
• Traditional open bi-encoders: E5-Large-v2 (Wang et al., 2022), GTE-Large-v1.5 (Li et al.,
  2023), and BGE-Large-v1.5 (Xiao et al., 2024).
• Decoder-based encoders: Qwen3-Emb-0.6B, Qwen3-Emb-8B (Zhang et al., 2025), and
  NV-Embed-v2 (Lee et al., 2025).
• Proprietary APIs: OpenAI text-embedding-3-large (OpenAI, 2024b) and Gemini
  gemini-embedding-001 (Google, 2025).
Table 3 reports representative models from each family; the full retrieval grid appears in
Appendix J.

Reranker baselines and our systems. For reranking we evaluate Qwen3 base rerankers
(Zhang et al., 2025) and listwise LLM-as-judge baselines, all operating on the encoder’s
top-20 candidate list. Our own systems include SR-Emb-0.6B / SR-Rank-0.6B as the primary
compact pipeline, plus 8B-component scaling variants to test recipe transfer. The benchmark
stresses both stages through scale, overlap, and lexical mismatch: encoders must retrieve
through category overlap and many plausible alternatives, while rerankers must sort highly
similar candidates within the top-20 window.

5.2   Main results

Fine-tuning is more valuable than scale alone. Table 3 shows that, among encoder-only
systems, SR-Emb-0.6B reaches 65.3% average Hit@1, improving by +9.3pp over the same-
size Qwen3-Emb-0.6B base model and still edging past Qwen3-Emb-8B at 64.0% despite a
13× parameter gap. This indicates that, in this setting, skill-routing data and task-specific
negatives can compensate for a 13× parameter gap.

The retriever also gives the reranker useful headroom. SR-Emb-0.6B reaches 75.4%
average R@20, exceeding Qwen3-Emb-8B at 72.6%. This matters because reranking can
only help when the correct skill enters the candidate set. The encoder improvements are
therefore not just better top-1 ranking, but also better coverage for the second stage.


                                                7
Encoder            Reranker             E-Hit@1      H-Hit@1     A-Hit@1     A-MRR@10      A-R@10
Qwen3-Emb-0.6B     Qwen3-Rank-0.6B        .653        .627         .640           .684       .604
Qwen3-Emb-8B       Qwen3-Rank-0.6B        .613        .547         .580           .672       .694
Qwen3-Emb-8B       Qwen3-Rank-8B          .680        .680         .680           .745       .692
SR-Emb-0.6B        Qwen3-Rank-0.6B        .720        .693         .707           .769       .724
SR-Emb-0.6B        Qwen3-Rank-8B          .720        .707         .714           .776       .727
SR-Emb-0.6B        SR-Rank-0.6B           .760        .720         .740           .791       .704
SR-Emb-8B          SR-Rank-8B             .787        .733         .760           .808       .719

Table 4: End-to-end retrieve-and-rerank results (top-20 candidates). The compact 1.2B tuned
pipeline (highlighted) reaches the highest Hit@1 among non-scaling configurations, exceed-
ing the 16B base pipeline at 13× fewer parameters. E/H/A denote Easy/Hard/Average.
  Pipeline                                           Single                       Multi
                                          Hit@1      R@10      FC@10      Hit@1   R@10    FC@10
  Qwen3-Emb-0.6B × Qwen3-Rank-0.6B         .625       .708      .708      .647     .556    .324
  Qwen3-Emb-8B × Qwen3-Rank-8B             .667       .812      .812      .686     .636    .382
  SR-Emb-0.6B × SR-Rank-0.6B               .729       .875      .875      .745     .624    .353

Table 5: Single- vs. multi-skill calibration for two base pipelines and our primary 1.2B
pipeline. Hit@1 reflects top-1 routing, R@10 reflects shortlist coverage, and FC@10 reflects
strict full coverage for multi-skill queries.


The compact pipeline matches or exceeds the strongest base system at 13× fewer parame-
ters. Table 4 shows that our primary 1.2B pipeline, SR-Emb-0.6B × SR-Rank-0.6B, reaches
74.0% average Hit@1, compared with 68.0% for the 16B strongest base pipeline (Qwen3-
Emb-8B × Qwen3-Rank-8B). It also improves by +10.0pp over the same-size 1.2B base
configuration and by +8.7pp over encoder-only retrieval with the same tuned encoder. The
gain remains positive on both Easy (+8.0pp) and Hard (+4.0pp). Combined with the serv-
ing results in Section 5.6—5.8× lower latency and 15.8% less GPU memory—the compact
pipeline occupies a favorable position on the efficiency–accuracy frontier. Section 5.4 further
validates that the same directional advantage persists on an independently constructed
supplementary benchmark.

Base rerankers help, but tuned reranking helps more. The tuned 1.2B pipeline reaches
74.0% compared with 71.4% for SR-Emb-0.6B × Qwen3-Rank-8B and 68.0% for the 16B base
pipeline, showing that task-specific adaptation in both stages contributes to the overall gain.
LLM-as-judge baselines are not competitive: the strongest judge (GPT-4o-mini (OpenAI,
2024a)) reaches only 67.3% Hit@1 on the same candidate lists, with GPT-5.4-mini (OpenAI,
2026) at 66.0%; both judges provide only a top-1 choice rather than a scored full reranking.
The same training recipe also scales to 8B components: the SR-Emb-8B × SR-Rank-8B
pipeline (16B total) yields 76.0% Hit@1, though the 1.2B system already captures most of
the gain. Appendix J reports the extended reranking table, and Appendix K gives the
query-level decomposition.

5.3   Metric calibration and key ablations

Hit@1 gains should be read as top-1 routing gains. Table 5 shows that the primary
pipeline improves Hit@1 on both single- and multi-skill queries. The strongest base pipeline
remains better on strict multi-skill FC@10 (.382 vs. .353), so our main claim is strongest top-1
routing rather than uniformly better exhaustive set recovery.

Two training choices are essential. Table 6 shows that false-negative filtering contributes
+4.0pp Hit@1 and +3.1pp MRR@10 to the encoder, and listwise training is decisive for
reranking: the pointwise variant collapses to 43.3% Hit@1 while the listwise model reaches
74.0%. Table 5 complements these ablations with single- and multi-skill coverage. Appendix
Table 23 provides the full multi-metric loss comparison.


                                                 8
 Component                           Variant                          Hit@1    MRR@10       R@10
 Encoder training
 SR-Emb-0.6B                         Clean negatives                   .653       .723       .688
 SR-Emb-0.6B                         Raw negatives                     .613       .692       .672
 Reranker training
 SR-Emb-0.6B                         Encoder-only (no reranking)       .653       .723       .688
 SR-Emb-0.6B × Qwen3-Rank-0.6B       Base reranker                     .707       .769       .724
 SR-Emb-0.6B × SR-Rank-0.6B (PW)     Pointwise BCE fine-tuning         .433       .578       .573
 SR-Emb-0.6B × SR-Rank-0.6B (LW)     Listwise CE fine-tuning           .740       .791       .704

Table 6: Key ablations. False-negative filtering contributes +4.0pp encoder Hit@1; listwise
reranking is essential, outperforming the pointwise variant by +30.7pp. Top: encoder
variants. Bottom: reranker variants using SR-Emb-0.6B as the retriever.

  Encoder            Reranker           Hit@1       Hit@3   Hit@5   Hit@10    Hit@20     MRR@10
  Qwen3-Emb-0.6B Qwen3-Rank-0.6B         .516       .664    .707     .781      .812       .603
  Qwen3-Emb-8B   Qwen3-Rank-8B           .637       .762    .801     .852      .863       .707
  SR-Emb-0.6B    Qwen3-Rank-0.6B         .574       .707    .762     .805      .828       .652
  SR-Emb-0.6B    SR-Rank-0.6B            .641       .746    .781     .809      .840       .699
  SR-Emb-8B      Qwen3-Rank-8B           .699       .816    .855     .895      .914       .764
  SR-Emb-8B      SR-Rank-8B              .730       .828    .859     .895      .910       .784

Table 7: SkillBench-Supp retrieve-and-rerank results on 256 single-label queries over a 77K
pool. The compact 1.2B tuned pipeline (highlighted) reaches the highest Hit@1 among
non-scaling configurations, while gray rows show 8B-component scaling variants. Bold and
underlined values denote the best and second-best non-scaling results. Checkpoints are
transferred without re-tuning.


5.4   Supplementary benchmark validation

To test whether the observed gains generalize beyond the 75-query core benchmark, we
construct SkillBench-Supp, an independently built supplementary benchmark with 100
GT skills from three sources and 256 single-label LLM-generated evaluation queries over
a 77K-skill pool. Query generation uses Claude Sonnet rather than the GPT-4o-mini train-
ing generator, with different prompts and source mix; the 30 pool-selected GT skills are
explicitly held out from training, and functionally equivalent pool entries are filtered before
evaluation. Using the same checkpoints without re-tuning, the compact 1.2B S KILL R OUTER
pipeline edges out the 16B Qwen3 base pipeline on Hit@1 (.641 vs. .637), while the 8B recipe
reaches .730. Appendix N documents benchmark construction, encoder-only results, and
the Descriptive/Indirect breakdown; Appendix Table 16 gives the complete Oracle-ND
comparison.

5.5   Downstream end-to-end agent evaluation

Routing gains transfer to direct agent execution. Four coding agents—Kimi-K2.5 (Kimi
Team, 2026), glm-5 (Z.AI, 2026), Claude Sonnet 4.6, and Claude Opus 4.6 (Anthropic, 2026)—
run inside the Claude Code harness (Anthropic, 2025) with a 1200 s timeout; the harness
injects each retrieved skill’s name and description into the agent context, and task setup and
success criteria follow SkillsBench (Li et al., 2026b). As shown in Table 8, across both top-1
and top-10 settings, S KILL R OUTER improves average task success over the strongest base
router (+1.78pp and +2.33pp, respectively), recovering about 71–73% of the no-skill→gold-
skill uplift compared with 59–61% for the base router. Both top-1 and top-10 yield similar
overall success (∼27.6–27.8%), suggesting diminishing returns from expanding the shortlist
beyond a quality threshold. The benefit is more pronounced for stronger agents: Claude
Sonnet/Opus 4.6 show an average +3.22pp gain, while glm-5 and Kimi-K2.5 show +0.89pp,
consistent with a ceiling on routing utility for agents that cannot fully exploit correctly
routed skills. Appendix M reports per-agent results and representative execution cases.


                                                9
                                                                  Single     Multi     Overall
    Skill Condition    Router / Source                   Top-K
                                                                  Success   Success    Success
    No skills          None                                –      12.50%     16.01%    14.89%
    Gold skills        Oracle ground-truth                GT      30.90%     33.50%    32.67%
    Retrieved skills   Qwen3-Emb-8B × Qwen3-Rank-8B        1      26.74%     25.33%    25.78%
    Retrieved skills   SR-Emb-0.6B × SR-Rank-0.6B          1      29.86%     26.47%    27.56%
    Retrieved skills   Qwen3-Emb-8B × Qwen3-Rank-8B       10      20.49%     27.78%    25.45%
    Retrieved skills   SR-Emb-0.6B × SR-Rank-0.6B         10      26.04%     28.60%    27.78%

Table 8: End-to-end agent evaluation on the 75-task core set using skills from the natural
pool (without Hard-tier distractors). Results average over 3 trials × 4 coding agents. Gold
skills are oracle upper bounds.


5.6     Serving efficiency

On a real-pool GPU serving benchmark over 80 timed queries (274–5109 characters), the
1.2B S KILL R OUTER pipeline serves the online query path at 495.8 ms median latency—5.8×
faster than the 16B base pipeline while using 15.8% less GPU memory (Appendix I).


6     Related work

Large-scale tool and skill retrieval. Tool-use research spans invocation, retrieval, and
execution over collections ranging from fixed tool sets to large API repositories (Schick et al.,
2023; Shen et al., 2023; Qin et al., 2023; Patil et al., 2023; Du et al., 2024). ToolRet provides
7.6K retrieval tasks over 43K heterogeneous tools (Shi et al., 2025); unlike its benchmark of
tool/API-document retrieval, we isolate field visibility for natural-language skill bodies
under progressive disclosure. AgentSkillOS organizes and orchestrates skills through a
curated capability structure and composition mechanism (Li et al., 2026a); its metadata
retrieval is complementary to our question of which skill field should be indexed.

Toolset construction and reranking. CRAFT synthesizes specialized toolsets from docu-
mentation and retrieves among them (Yuan et al., 2024), whereas ToolRerank adaptively
reranks tools using hierarchy and candidate difficulty (Zheng et al., 2024). Our standard
bi-encoder/cross-encoder architecture follows neural IR (Karpukhin et al., 2020; Izacard
et al., 2022; Xiong et al., 2021; Wang et al., 2022; Li et al., 2023; Xiao et al., 2024; Nogueira
& Cho, 2019; Sun et al., 2023); architectural novelty is not our claim. We instead study
long, overlapping, multi-field instructions in open community registries and quantify body
access, false-negative contamination, and listwise competition. Unlike SkillsBench (Li et al.,
2026b), which evaluates using a provided skill, we retrieve it from roughly 80K candidates.


7     Conclusion

At realistic registry scale, raw metadata omits critical body-resident routing signal: on our
∼80K-skill benchmark, removing body text causes 37–44pp drops across representative
dense and reranking baselines, while body-distilled descriptions and matched metadata-
only fine-tuning recover only part of the deficit. A compact 1.2B body-aware retrieve-and-
rerank pipeline reaches 74.0% Hit@1, competitive with the strongest 16B base pipeline at
5.8× lower latency; false-negative filtering and listwise loss are essential in homogeneous
skill pools. The gains generalize to a supplementary benchmark (§5.4) and transfer to direct
task execution across four coding agents. Whether the same field-access effect transfers to
typed API repositories, specialized vertical catalogs, or agentic multi-hop retrieval remains
an open question.

Limitations. The 75-query core is small; LLM-generated SkillBench-Supp is a transfer
check, not broader human validation. Downstream results cover four agents under one
budget without significance testing; FC@10 and top-10 success are distinct metrics.


                                               10
References
Anthropic. Claude Code overview. https://code.claude.com/docs, 2025.
Anthropic. Models overview.          https://platform.claude.com/docs/en/about-claude/
 models/overview, 2026.
Yu Du, Fangyun Wei, and Hongyang Zhang. Anytool: Self-reflective, hierarchical agents for
  large-scale api calls. In Proceedings of the 41st International Conference on Machine Learning,
  2024. https://openreview.net/forum?id=qFILbkTQWw.
Google. Gemini embedding model. https://ai.google.dev/gemini-api/docs/embeddings,
 2025.
Yue Huang, Jiawen Shi, Yuan Li, Chenrui Fan, Siyuan Wu, Qihui Zhang, Yixin Liu, Pan Zhou,
  Yao Wan, Neil Zhenqiang Gong, and Lichao Sun. MetaTool benchmark for large language
  models: Deciding whether to use tools and which to use. arXiv preprint arXiv:2310.03128,
  2023.
Gautier Izacard, Mathilde Caron, Lucas Hosseini, Sebastian Riedel, Piotr Bojanowski, Ar-
 mand Joulin, and Edouard Grave. Unsupervised dense information retrieval with con-
 trastive learning. Transactions on Machine Learning Research, 2022.
Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov,
  Danqi Chen, and Wen-tau Yih. Dense passage retrieval for open-domain question answer-
  ing. In Proceedings of EMNLP, 2020.
Kimi Team. Kimi K2.5: Visual agentic intelligence. arXiv preprint arXiv:2602.02276, 2026.
  arXiv:2602.02276.
Chankyu Lee, Rajarshi Roy, Mengyao Xu, Jonathan Raiman, Mohammad Shoeybi, Bryan
 Catanzaro, and Wei Ping. NV-Embed: Improved techniques for training LLMs as general-
 ist embedding models. In The Thirteenth International Conference on Learning Representations,
 2025. URL https://openreview.net/forum?id=lgsyLSsDRe. Spotlight.
Hao Li, Chunjiang Mu, Jianhao Chen, Siyue Ren, Zhiyao Cui, Yiqun Zhang, Lei Bai, and
 Shuyue Hu. Organizing, orchestrating, and benchmarking agent skills at ecosystem scale.
 arXiv preprint arXiv:2603.02176, 2026a.
Xiangyi Li, Yimin Liu, Wenbo Chen, Bingran You, Zonglin Di, Yifeng He, Shenghan Zheng,
  Kyoung Whan Choe, Jiankai Sun, Shuyi Wang, Chujun Tao, Binxu Li, Xuandong Zhao,
  Hejia Geng, Xiaojun Wu, Junwei Zhou, Xiaokun Chen, Hanwen Xing, Yubo Li, Qunhong
  Zeng, Di Wang, Yuanli Wang, Roey Ben Chaim, Penghao Jiang, Haotian Shen, Luyang
  Kong, Xinyi Liu, Runhui Wang, Xuanqing Liu, Jiachen Li, Xin Lan, Yueqian Lin, Wengao
  Ye, Junwei He, Songlin Li, Yue Zhang, Yipeng Gao, Yijiang Li, Ze Ma, Liqiang Jing,
  Tianyu Wang, Kaixin Li, Yiqi Xue, Haoran Lyu, Yizhuo He, Yuchen Tian, Shutong Wu,
  Bowei Wang, Yixuan Gao, Bo Chen, Litong Liu, Sikai Cheng, Jiajun Bao, Shuaicheng
  Tong, Shuwen Xu, Terry Yue Zhuo, Tinghan Ye, Qi Qi, Miao Li, Longtai Liao, Zelin
  Tan, Chang Shi, Xilin Tang, Srinath Tankasala, Boqin Yuan, Yaoyao Qian, Jianhong
  Tu, Chenguang Wang, Yizhou Sun, Wei Wang, Aaron Taylor, Ziyue Yang, Changkun
  Guan, Zhikang Dong, Xinyu Zhang, Steven Dillmann, Han-chung Lee, and Dawn Song.
  SkillsBench: Benchmarking how well agent skills work across diverse tasks, 2026b. URL
  https://arxiv.org/abs/2602.12670v4. arXiv:2602.12670v4.
Zehan Li, Xin Zhang, Yanzhao Zhang, Dingkun Long, Pengjun Xie, and Meishan Zhang.
  Towards general text embeddings with multi-stage contrastive learning. arXiv preprint
  arXiv:2308.03281, 2023.
Majiayu000.    Claude Skill Registry Core.         https://github.com/majiayu000/
 claude-skill-registry-core, 2026. GitHub repository; accessed March 30, 2026.
Rodrigo Nogueira and Kyunghyun Cho. Passage re-ranking with bert. arXiv preprint
  arXiv:1901.04085, 2019.


                                               11
OpenAI. Gpt-4o mini model. https://platform.openai.com/docs/models/gpt-4o-mini,
 2024a.

OpenAI.   New embedding models and api updates.               https://openai.com/blog/
 new-embedding-models-and-api-updates, 2024b.

OpenAI. Codex — AI coding partner from OpenAI. https://openai.com/codex/, 2025.

OpenAI. Gpt-5.4 mini model. https://developers.openai.com/api/docs/models/gpt-5.
 4-mini, 2026.

OpenClaw. OpenClaw built-in skills. https://github.com/openclaw/openclaw/tree/main/
 skills, 2026a. Official skill repository; accessed March 2026.

OpenClaw. Skills - OpenClaw. https://docs.openclaw.ai/tools/skills, 2026b.

Shishir G Patil, Tianjun Zhang, Xin Wang, and Joseph E Gonzalez. Gorilla: Large language
  model connected with massive apis. arXiv preprint arXiv:2305.15334, 2023.

Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan Yan, Yaxi Lu, Yankai Lin, Xin Cong,
  Xiangru Tang, Bill Qian, et al. Toolllm: Facilitating large language models to master
  16000+ real-world apis. arXiv preprint arXiv:2307.16789, 2023.

Stephen Robertson and Hugo Zaragoza. The probabilistic relevance framework: Bm25 and
  beyond. Foundations and Trends in Information Retrieval, 3(4):333–389, 2009.

Timo Schick, Jane Dwivedi-Yu, Roberto Dessı̀, Roberta Raileanu, Maria Lomeli, Eric Ham-
  bro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language
  models can teach themselves to use tools. In Advances in Neural Information Process-
  ing Systems, volume 36, 2023. URL https://proceedings.neurips.cc/paper/2023/hash/
  d842425e4bf79ba039352da0f658a906-Abstract-Conference.html.

Yongliang Shen, Kaitao Song, Xu Tan, Dongsheng Li, Weiming Lu, and Yueting Zhuang.
  Hugginggpt: Solving ai tasks with chatgpt and its friends in hugging face. Advances in
  Neural Information Processing Systems, 2023.

Zhengliang Shi, Yuhan Wang, Lingyong Yan, Pengjie Ren, Shuaiqiang Wang, Dawei Yin,
  and Zhaochun Ren. Retrieval models aren’t tool-savvy: Benchmarking tool retrieval for
  large language models. In Findings of the Association for Computational Linguistics: ACL
 2025, pp. 24497–24524. Association for Computational Linguistics, 2025. doi: 10.18653/
 v1/2025.findings-acl.1258. URL https://aclanthology.org/2025.findings-acl.1258/.

Weiwei Sun, Lingyong Yan, Xinyu Ma, Shuaiqiang Wang, Pengjie Ren, Zhumin Chen, Dawei
 Yin, and Zhaochun Ren. Is chatgpt good at search? investigating large language models
 as re-ranking agents. arXiv preprint arXiv:2304.09542, 2023.

Liang Wang, Nan Yang, Xiaolong Huang, Binxing Jiao, Linjun Yang, Daxin Jiang, Rangan
  Majumder, and Furu Wei. Text embeddings by weakly-supervised contrastive pre-training.
  arXiv preprint arXiv:2212.03533, 2022.

Shitao Xiao, Zheng Liu, Peitian Zhang, Niklas Muennighoff, Defu Lian, and Jian-Yun Nie.
  C-pack: Packed resources for general chinese embeddings. In Proceedings of the 47th
  International ACM SIGIR Conference on Research and Development in Information Retrieval,
  2024. arXiv:2309.07597.

Lee Xiong, Chenyan Xiong, Ye Li, Kwok-Fung Tang, Jialin Liu, Paul Bennett, Junaid Ahmed,
  and Arnold Overwijk. Approximate nearest neighbor negative contrastive learning for
  dense text retrieval. In Proceedings of ICLR, 2021.

Lifan Yuan, Yangyi Chen, Xingyao Wang, Yi R. Fung, Hao Peng, and Heng Ji. Craft:
  Customizing llms by creating and retrieving from specialized toolsets. In Proceedings of
  ICLR, 2024.


                                           12
Z.AI.    Chat completion - overview.             https://docs.z.ai/api-reference/llm/
  chat-completion, 2026.
Yanzhao Zhang, Mingxin Li, Dingkun Long, Xin Zhang, Huan Lin, Baosong Yang, Pengjun
  Xie, An Yang, Dayiheng Liu, Junyang Lin, Fei Huang, and Jingren Zhou. Qwen3 em-
  bedding: Advancing text embedding and reranking through foundation models. arXiv
  preprint arXiv:2506.05176, 2025. https://qwenlm.github.io/blog/qwen3-embedding/.
Yuanhang Zheng, Peng Li, Wei Liu, Yang Liu, Jian Luan, and Bin Wang. Toolrerank:
  Adaptive and hierarchy-aware reranking for tool retrieval. In Proceedings of LREC-COLING,
  pp. 16263–16273, 2024.




                                            13
                          Statistic                          Value
                          Descriptions empty                 0.12%
                          Descriptions < 10 words            18.66%
                          Descriptions < 25 words            59.22%
                          Median description length         21 words
                          Median body length               704 words
                          P90 body length                 1,991 words

Table 9: Metadata audit for the 78,361-skill Easy pool. Descriptions are usually present, but
they are far more compressed than bodies.


A    Evaluation details

Single- vs. multi-skill queries. Of the 75 core queries, 24 are single-skill queries (exactly
one ground-truth skill) and 51 are multi-skill queries (two or more ground-truth skills
required to complete the task).

Metric computation for multi-skill queries. For queries with multiple ground-truth skills
Gq = { g1 , . . . , gm }, we define Hit@1 as the indicator of whether any ground-truth skill
appears at rank 1. MRR@10 uses the highest-ranked ground-truth skill’s reciprocal rank.
Recall@K measures the fraction of ground-truth skills that appear in the top-K results:
R@K = |Gq ∩ top-K |/|Gq |. FC@10 (Full Coverage at 10) is the strictest metric: it equals 1
only when all ground-truth skills for a query appear in the top 10. We therefore use R@10
and FC@10 to complement this any-hit criterion.

Core-query selection protocol. The underlying relevance file contains 87 SkillsBench-
derived tasks. We define the reported 75-query core benchmark as the subset with at least
one non-generic core skill (core gt ids non-empty), which yields 59 clean tasks and 16
mixed tasks. The remaining 12 tasks are generic only: their labels contain only auxiliary
file-type skills such as pdf, docx, pptx, or xlsx, so they are excluded from tier-specific routing
metrics.

Metadata richness in the 80K pool. The poor nd results are not explained by missing
descriptions alone. In the Easy pool, descriptions are almost always present (only 0.12%
empty), but they are much shorter than full skill bodies: the median description length is
21 words, versus 704 words for the body. Table 9 summarizes the resulting field-length
distribution.

Query diversity. Table 10 summarizes the diversity profile of the 75 core queries. The
queries span 55 application domains, which we group into eight super-categories for read-
ability; the distribution is relatively balanced, with no single super-category exceeding
17% of queries. Within these domains, 244 unique topic tags cover areas from seismology
and quantum simulation to BGP routing and video dubbing. The SkillsBench source-task
difficulty distribution is intentionally skewed toward non-trivial tasks (medium 60%, hard
35%, easy 5%); this annotation is distinct from the Easy/Hard candidate-pool tiers used
in our routing evaluation. Among the 51 multi-skill queries, prior analysis identifies three
structural types: complementary/pipeline tasks (43%) where skills form sequential stages,
substitute/overlap tasks (25%) where multiple skills serve similar functions, and mixed
tasks (32%) combining both patterns. This structural variation exercises different aspects of
routing quality: pipeline queries stress recall (all stages must be found), while substitute
queries stress precision (the best alternative must be ranked first).

Detailed nd/all-field results for the body-access study. Table 11 reports the per-tier base-
model comparisons underlying the body-access study in Section 3. All numbers use the
same benchmark pool and the same 75 core queries as the main text. Easy and Hard are the
two evaluation tiers reported in the main paper.


                                               14
         Dimension                      Value
         Application domains            55 (8 super-categories)
         Unique topic tags              244
         SkillsBench task difficulty    easy 4 / medium 45 / hard 26
         Single / multi-skill           24 / 51
         GT skills per query            1–7 (mean 2.75)
         Multi-skill types              pipeline 43% / substitute 25% / mixed 32%
         Instruction length             36–586 words (median 169)

               Table 10: Diversity profile of the 75 core benchmark queries.

    Stage      Model                   Input         Easy Hit@1   Hard Hit@1    Avg Hit@1
    Encoder    Qwen3-Emb-0.6B          nd               .227         .147           .187
    Encoder    Qwen3-Emb-0.6B          all-field        .587         .533           .560
    Encoder    Qwen3-Emb-8B            nd               .307         .200           .253
    Encoder    Qwen3-Emb-8B            all-field        .653         .627           .640
    Pipeline   Qwen3 0.6B × 0.6B       nd               .360         .173           .267
    Pipeline   Qwen3 0.6B × 0.6B       all-field        .653         .627           .640
    Pipeline   Qwen3 8B × 8B           nd               .293         .187           .240
    Pipeline   Qwen3 8B × 8B           all-field        .680         .680           .680

Table 11: Detailed nd/all-field Hit@1 on the same benchmark pool and 75 core queries
used in the main text. The rows provide the per-tier values underlying the representative
comparisons in Figure 1.


B    Benchmark data

Hard tier distractor generation. The Hard tier augments the Easy pool with 780 LLM-
generated distractor skills. For each ground-truth skill, we prompt GPT-4o-mini to generate
3–5 plausible-but-incorrect skills using three distractor strategies: same-domain-different-
problem (same technical domain but solves a different task), same-tech-different-use (same
technology stack but different application), and over-generalized (broader version that lacks
the specific capability needed). We use these distractors as a targeted robustness stress
test for function-level confusion, not as an estimate of their exact prevalence in natural
repositories. Table 12 shows the generation prompt.

Pool deduplication and canonicalization. The 80K pool is deduplicated by skill ID only.
Exact duplicate IDs are removed as data-cleaning artifacts, but same-name overlaps with
ground-truth skills are intentionally retained to preserve realistic near-duplicate confusion
rather than construct an artificially conflict-free catalog.

C    Detailed attention analysis

Table 13 summarizes the raw per-layer attention distribution for SR-Rank-0.6B. Because
raw attention mass is length-confounded, Table 14 compares the same traces against field
token-share baselines. Figure 3 then gives the two most useful visual views of the same
evidence: a layer-wise trajectory against token-share baselines and a query-level final-layer
check.

Exact computation. For each analyzed query–skill pair i, we tokenize the flattened reranker
input and identify the token spans Ti, f of the three skill fields f ∈ {name, desc, body} in the
model input. Let pi denote the last input position, whose hidden state is used to predict the
next token and thus the yes/no decision. At each layer ℓ, we average attention from pi over
heads and sum the resulting mass over the tokens in each field. We then normalize within


                                                15
System: You are a skill document writer for a coding agent platform. You produce
SKILL.md-style documents that are plausible but address a DIFFERENT problem than
the reference skill. Each distractor must look like a real, useful skill document but must
NOT solve the same task as the reference.
User: I have a ground-truth skill used for the task(s): <task ids>
Reference skill (name: <skill name>, category: <category>):
<body truncated>
Generate <num distractors> HARD distractor skills. Each distractor must be a complete
SKILL.md document that looks relevant to someone searching for this skill, but actually
solves a different problem.
Use these distractor strategies (one per distractor):
same-domain-diff-problem, same-tech-diff-use, over-generalized
For EACH distractor, output a JSON object with fields:
distractor type, name, description, body (400–1200 words).

          Table 12: Distractor skill generation prompt for the Hard evaluation tier.


the three skill fields:
                                               ∑t∈Ti, f Āi,ℓ ( pi , t)
                                ai,ℓ, f =                                      .
                                            ∑ f ′ ∑t∈Ti, f ′ Āi,ℓ ( pi , t)
The corresponding length baseline is the field’s token share,
                                                     | Ti, f |
                                        bi, f =                      .
                                                   ∑ f ′ | Ti, f ′ |
If attention were explained mainly by field length, we would expect ai,ℓ, f to remain close to
bi, f across layers. Figure 3 (left) compares layer-wise mean attention shares against mean
token-share baselines, while Figure 3 (right) compares final-layer body attention ai,L,body
against the per-query baseline bi,body .

                          Layer (Group)           Name            Desc         Body
                          Layer groups (averaged)
                          Early (0–6)        2.3%                 0.3%         97.3%
                          Middle (7–20)      9.6%                 1.4%         89.0%
                          Late (21–27)       7.5%                 0.8%         91.7%
                          Key individual layers
                          Layer 0             0.3%                0.1%         99.6%
                          Layer 11           14.6%                1.4%         84.0%
                          Layer 19           26.3%                1.8%         72.0%
                          Layer 27            1.5%                0.4%         98.1%
                          Overall                  7.3%           1.0%         91.7%

Table 13: Raw attention distribution across skill fields by layer group and key individual
layers (SR-Rank-0.6B, 28 layers × 16 heads, 75 queries).




                                                    16
                                              Field             Token Share             Overall Attn.                 Layer 19                                    Layer 27
                                              Name                    3.0%                      7.3%                       26.3%                                      1.5%
                                              Desc                    0.5%                      1.0%                        1.8%                                      0.4%
                                              Body                   96.5%                     91.7%                       72.0%                                     98.1%

 Table 14: Length-controlled attention diagnostics for the same 75 query-skill pairs. Attention
 share is measured from the last input position used to predict the next token (and thus the
 yes/no decision), averaged over heads, and normalized within the name/description/body
 fields. If attention were explained mainly by field length, per-layer attention would remain
 close to field token share.


                                                  (a) Attention Deviates From Length Baselines                                                                (b) Query-Level Final-Layer Check
                  100%                                                                                                                              100%
                             Dashed lines = field token share                                                                                              69/75 above baseline
                                                                                         Final layer body                                                  corr(body length, final attn) = 0.04
                                                                                         98.1% vs 96.5% token share                                 98%




                                                                                                                       Final-Layer Body Attention
                  80%
                                                                                                                                                    96%


Attention Share
                  60%               Body attention
                                    Name attention                                                                                                  94%
                                    Desc attention
                  40%                                                        L19 name spike                                                         92%
                                                                             26.3% vs 3.0% token share

                  20%                                                                                                                               90%
                                                                                                                                                                                Above token-share baseline
                                                                                                                                                    88%                         At/below baseline
                   0%
                         0                    5                 10           15            19 20                25    27                                   88% 90% 92% 94% 96% 98% 100%
                                                                     Layer Index                                                                                  Per-Query Body Token Share

 Figure 3: Length-controlled attention visualization for SR-Rank-0.6B on 75 query-skill
 pairs. Left: per-layer mean attention trajectories compared against each field’s token-share
 baseline; shaded bands denote ±1 standard deviation across the 75 query-skill pairs. The
 short name field spikes far above its 3.0% token-share baseline in the middle layers, while
 the final layer returns to body. Right: query-level final-layer body attention compared
 against each query’s body-token baseline. Most points lie above the diagonal, meaning the
 final layer attends to body more than a pure length-based baseline would predict.


  Why this is not just “more text.” Figure 3 extends the compact summary in Figure 1 with
  the complete layer-wise trajectory and query-level comparison. Final-layer body attention
  exceeds the body’s token share on 69 of 75 queries and is effectively uncorrelated with
  absolute body length (r = 0.04). These diagnostics argue against a trivial length effect, but
  they are not intended as a causal test of which tokens determine the final prediction.

  D                  Description-quality stratification

 A natural concern is that the nd→all-field gap reported in Section 3 could be driven by
 poor GT skill descriptions: if descriptions were more detailed, metadata-only routing might
 suffice. We stratify the available evaluation instances by GT-description word count into
 four quartiles (Q1 ≤19 words, Q2 20–27, Q3 28–35, Q4 >35). Table 15 reports nd versus
 all-field Hit@1 per quartile for the strongest base encoder (Qwen3-Emb-8B) on the ∼80K
 pool.
 The gap does not decrease monotonically with description length: Q4 (longest descriptions,
 >35 words) still shows a +31.8pp gap, and Q2 exhibits the largest gap (+50.0pp). This
 pattern argues against explaining the observed gap solely through description length within
 the natural metadata distribution.




                                                                                                   17
              Quartile         N    All-field Hit@1    ND Hit@1     Gap (pp)
              Q1 (≤19w)        26        53.8%           26.9%        +26.9
              Q2 (20–27w)      40        80.0%           30.0%        +50.0
              Q3 (28–35w)      38        65.8%           26.3%        +39.5
              Q4 (>35w)        44        52.3%           20.5%        +31.8
              Overall         148        63.5%           25.7%        +37.8

Table 15: nd versus all-field Hit@1 stratified by GT-description word count. The gap remains
large in every quartile, including Q4 where descriptions are longest.


E   Oracle-ND construction and supplementary results

Exact experimental definition. Oracle-ND is a query-blind, body-informed control over
metadata quality. For each benchmark ground-truth skill, GPT-5.4-mini receives the skill
name, current author description, and full body, with the body designated as the source of
truth, and generates a concise 40–60 word functional description. Only the ground-truth
skill’s description field is replaced; other pool entries remain unchanged. We compare three
conditions: raw nd uses the as-collected name and description, Oracle-ND uses the name
and generated description without exposing body text to the router, and all-field uses the
name, original description, and body. Because the replacement is GT-only, Oracle-ND is an
intentionally optimistic diagnostic rather than a deployable catalog-wide metadata baseline.

       [SYSTEM]
       You are writing the description field of a reusable software skill so that
       an autonomous coding agent can decide when to invoke it while browsing a
       large registry. You are given the skill’s name, current author description,
       and full body. Write the best possible functional description based only
       on the skill’s own content.
       Rules:
       - Describe what the skill does, when an agent should use it, and what makes
       it distinct.
       - Use the skill’s body as the source of truth; surface concrete,
       discriminative capabilities, including key operations, inputs/outputs, and
       domain.
       - Do not invent capabilities not supported by the body.
        [USER]
        Skill name: {name}
        Current author description: {real description or none}
        Skill body: {body}
        Write a concise functional description of about 40--60 words. Capture the
        core function and the typical situations in which an agent should reach
        for this skill.

For the separately nd-fine-tuned encoder reported in Table 2, replacing raw nd with Oracle-
ND changes Hit@1 from 51.3% to 32.0%. This GT-only diagnostic has no corresponding
all-field value for that encoder and is not directly comparable to the pipeline rows.

SkillBench-Supp Oracle-ND results. Table 16 reports the complete rebuttal result on the
256-query SkillBench-Supp benchmark.




                                             18
      System                Stage      Raw nd    Oracle-ND   All-field   All-field − Oracle
                            Encoder     37.5         41.8      48.8            +7.0
      SkillRouter-1.2B
                            Pipeline    47.3         55.9      64.1            +8.2
                            Encoder     25.4         35.2      46.1            +10.9
      Qwen3-1.2B pipeline
                            Pipeline    32.4         46.5      51.6            +5.1
                            Encoder     33.2         39.1      50.4            +11.3
      Qwen3-16B pipeline
                            Pipeline    43.0         51.6      63.7            +12.1

Table 16: SkillBench-Supp Oracle-ND results (Hit@1, %). Oracle-ND recovers part of the
raw-metadata deficit, while all-field routing retains a 5.1–12.1pp pipeline advantage and a
7.0–11.3pp encoder advantage.


F     Training data construction

This appendix provides the full details of training data construction for both stages of the
S KILL R OUTER pipeline, complementing the summary in Section 4.

F.1   Query generation

Section 4 summarizes the 37,979 synthetic (query, skill) training pairs; here we provide
the generation details. Skills are drawn from 51 categories with stratified sampling. The
generated queries have a mean length of 160 words. Table 17 shows the prompt template
used with GPT-4o-mini.

System: You are an experienced user of AI assistants. You write clear, realistic task requests
that describe what you need to accomplish.
User: Given the following skill specification, write a realistic task description that someone
would ask an AI assistant to help with. The task should naturally require the capabilities
described in this skill.
Skill name: <name>
Category: <category>
Description: <description>
Skill body: <body preview>
Requirements: (1) Describe a concrete scenario with specific inputs/outputs. (2) Include
enough detail that the skill would be clearly useful. (3) Do NOT mention the skill name
“<name>” anywhere in the task.
Output ONLY the task description.

Table 17: Query generation prompt template (simplified). The LLM receives the skill’s
metadata and produces a realistic task description without mentioning the skill name.


F.2   Hard negative mining

Effective contrastive learning requires informative negatives that are challenging but not
false positives. We employ a multi-source mining strategy that produces 10 negatives per
query from four complementary sources:
• Semantic negatives (4 per query): We pre-compute embeddings for all skills using the
  base Qwen3-Emb-0.6B model, retrieve the top-50 most similar skills by cosine similar-
  ity, and sample 4 non-positive skills from this set. These are the hardest negatives—
  semantically close but functionally distinct.
• Lexical negatives (3 per query): BM25 scoring over skill text (name + description + body)
  on the same top-50 candidate set, capturing term-overlap confounders that semantic
  search may miss.



                                                19
• Taxonomy negatives (2 per query): randomly sampled from the same category as the
  positive skill but with a different name, providing same-domain distractors.
• Random negatives (1 per query): uniformly sampled from a different category, serving
  as easy negatives for calibration.

F.3   False negative filtering

As described in Section 4, the mined negatives are post-processed with a three-layer filter.
The per-layer removal counts are:
1. Name deduplication: removing negatives that share the same name as any ground-truth
   skill for the query (24,879 pairs removed).
2. Body overlap: removing negatives whose body text has trigram Jaccard similarity > 0.6
   with a ground-truth skill’s body (13,860 pairs removed).
3. Embedding similarity: removing negatives with cosine similarity > 0.92 to a ground-
   truth skill’s embedding, catching semantic duplicates missed by lexical matching (326
   pairs removed).
In total, 39,065 false negative pairs are removed (approximately 10% of all mined negative
pairs).

F.4   Reranker training data

For each of the 32,283 training queries, we retrieve the top-20 candidates using the trained
SR-Emb-0.6B encoder. Each candidate list contains 20 skills with binary relevance labels
(positive or negative), forming one training group for listwise cross-entropy optimization.
The same three-layer false negative filtering described above is applied to the reranker
training data.

G     Model input templates and training details

We document the exact input formats, field truncation rules, loss functions, and selected
training settings used for the reported models.

Bi-encoder (query side).    Following Qwen3-Emb’s instruction-prefixed encoding format:
         Instruct: Given a task description, retrieve the most relevant skill
         document that would help an agent complete the task
         Query: <query text>

Before tokenization, the raw query text is truncated to 1,500 characters.

Bi-encoder (skill side).   Skills are encoded as plain concatenated text without instruction
prefix:
         <name> | <description> | <body>

Before tokenization, description is truncated to 300 characters and body to 2,500 charac-
ters. During encoder training, each query / positive / negative input is tokenized with a
maximum length of 2,048 tokens.

Cross-encoder reranker (flattened all-field format).     Following the Qwen3-Rank input
convention (Zhang et al., 2025):
         <Instruct>: Given a task description, judge whether the skill document is
         relevant and useful for completing the task
         <Query>: <query text>
         <Document>: <name> | <description> | <body>



                                             20
Before prompt construction, description is truncated to 500 characters and body to 2,000
characters. Tokenized reranker inputs use a maximum length of 4,096 tokens.

LLM-as-judge (GPT-4o-mini / GPT-5.4-mini). We evaluate OpenAI GPT-4o-mini and
GPT-5.4-mini (OpenAI, 2024a; 2026) as listwise judges. Both LLM judges operate in listwise
mode: they receive the full list of top-K candidates at once and select the single most relevant
skill.
System prompt:
        You are an expert at matching tasks to reusable skill definitions. Given
        a task query and a numbered list of candidate skills, identify the SINGLE
        most relevant skill that best solves the task.
        Respond with ONLY the number (e.g. ‘3’) of the best matching skill, nothing
        else.

User message: The query text followed by a numbered list of candidates, each formatted as:
        [1] Name: <name>
        Description: <description>
        Body: <body>
        [2] Name: ...

The selected skill is placed at rank 1; all other candidates retain their original encoder
ordering. For LLM-judge experiments, each candidate uses the same field caps as the
reranker: description is truncated to 500 characters and body to 2,000 characters before
prompt construction.

Loss definitions.   The reported SR-Emb-0.6B model uses in-batch InfoNCE:

                                      1 B         exp(sim(qi , si+ )/τ )
                          Lenc = −      ∑
                                      B i =1
                                             log
                                                 ∑ j exp(sim(qi , s j )/τ )
                                                                                             (1)

where τ = 0.05 and sim(·, ·) is cosine similarity over normalized embeddings.
The reported SR-Rank-0.6B model uses listwise cross-entropy over the top-K candidate set:
                                                  exp( f (q, s+ )/τ )
                              LLW = − log                                                    (2)
                                               ∑Kj=1 exp( f (q, s j )/τ )

where f (q, s) is the reranker score and τ = 1.0 in training. For the pointwise ablation only,
we instead use binary cross-entropy:

                              1 K 
                                ∑
                                                                                      
                    LPW = −          y j log σ ( f j ) + (1 − y j ) log(1 − σ ( f j )) .     (3)
                              K j =1

Training hyperparameters. All reported training runs use a single NVIDIA GPU with
96GB HBM3 memory (Hopper architecture). Unless otherwise noted, both reported models
use AdamW with weight decay 0.01, a cosine learning-rate schedule with 5% warmup, BF16
mixed precision, and gradient checkpointing. Table 18 summarizes the selected training
settings for the reported models, and both reported models are described using a 1-epoch
training configuration.

H    Top-K candidate ablation

For the main benchmark operating point, we ablate the number of candidates (K ∈
{10, 20, 50}) passed from the encoder to the reranker. Table 19 reports Hit@1 for three
rerankers across both tiers. Figure 4 shows Recall@K candidate coverage for three encoder


                                                   21
    Setting          SR-Emb-0.6B                              SR-Rank-0.6B
    Objective        In-batch InfoNCE (τ =0.05)               Listwise CE (τ =1.0)
    Input / prompt   Query instruction prefix; skill =        flattened all-field query-document
                     name | description | body                prompt over top-20 candidates
    Field caps       query 1500 chars; desc 300 chars;        desc 500 chars; body 2000 chars
                     body 2500 chars
    Max len          2048                                     4096
    Epoch            1                                        1
    Batch            8                                        1 listwise group
    GA               4                                        16
    LR               2×10−5                                   1×10−5

Table 18: Selected training hyperparameters for the reported SkillRouter models. Character
caps are applied before tokenization.

                                             Easy                    Hard           Avg
              Reranker               @10     @20      @50     @10    @20     @50    @20
              SR-Rank-0.6B (FT)      .747    .760     .733    .720   .720    .707   .740
              Qwen3-Rank-0.6B        .720    .720     .667    .693   .693    .640   .707
              Qwen3-Rank-8B          .693    .720     .707    .680   .707    .707   .714

Table 19: Hit@1 as a function of top-K candidates for reranking on the main benchmark.
Encoder = SR-Emb-0.6B. Across the reported Easy/Hard comparisons, K =20 consistently
matches or exceeds the alternatives.


retrievers, with star markers at K =20 indicating the corresponding end-to-end pipeline
Hit@1.
Taken together, Table 19 and Figure 4 motivate our choice of K =20 for the main benchmark
operating point. Figure 4 shows that K =20 already captures most of the available candidate
coverage for all three retrievers. Table 19 then shows that, in this main-benchmark setting,
moving to K =50 does not improve downstream Hit@1 and often hurts it, particularly for the
fine-tuned SR-Rank-0.6B (−2.0pp average), whereas K =10 leaves less reranking headroom.

I   Serving efficiency

Table 20 reports the GPU serving benchmark on the real pool. These measurements cover the
online query path only: one encoder forward pass, approximate nearest-neighbor retrieval,
and top-20 reranking when applicable. They exclude one-time model loading, offline pool
embedding, and index construction costs.

    System                 p50 (ms)     p95 (ms)       QPS     GPU Mem (MiB)        GPU-sec / 1K
    SR-Emb-0.6B              19.8            20.8      50.5           9364              19.8
    SR pipeline (1.2B)       495.8          871.4      1.83          18976             547.0
    Qwen3-Emb-8B             60.4            81.3      18.7          22539              53.5
    Qwen3 pipeline (16B)    2900.1          5676.5     0.32          22539             6189.9

Table 20: Real-pool GPU serving benchmark on 80 timed queries (274–5109 chars). Encoder-
only rows are encoder-bound; pipeline rows are rerank-forward-bound. GPU-sec / 1K is a
benchmark compute-footprint measure rather than a dollar-cost estimate.




                                                 22
                                       (a) Easy                                                        (b) Hard
           0.85                                                                   Qwen3-0.6B base
                                                                                  Qwen3-8B base
           0.80                                                                   SR-Emb-0.6B (Ours)
                                           Pipeline Hit@1: 76.0%
           0.75
           0.70                                                                                          Pipeline Hit@1: 72.0%

Recall@K   0.65
           0.60
           0.55
           0.50
                                    top-20 reranker                                                top-20 reranker
           0.45
                  1   10          20                                 50    1          10          20                               50
                                            K                                                                 K

Figure 4: Recall@K candidate coverage for three encoder retrievers on Easy and Hard.
The star marker at K =20 indicates the primary SR-Emb-0.6B × SR-Rank-0.6B pipeline’s
end-to-end Hit@1 at the main operating point, and is shown only as a reference against the
Recall@K curves.


J           Extended main-text tables

Table 21 provides the full encoder retrieval grid by tier and in aggregate, while Table 22
gives the extended end-to-end result. Table 23 gives the full multi-metric reranker-loss
ablation.

Model                      Type        Params E-Hit@1 E-R@20 H-Hit@1 H-R@20 A-Hit@1 A-MRR@10 A-R@10 A-R@20 A-R@50
BM25                       Sparse      –           .347      .376   .280       .354        .314        .365       .321     .365   .433
gemini-embedding-001 Propri.           –           .613      .689   .560       .685        .587        .650       .629     .687   .774
text-embedding-3-large Propri.         –           .640      .676   .600       .652        .620        .658       .609     .664   .709
E5-Large-v2                Encoder 335M            .507      .594   .493       .594        .500        .565       .553     .594   .622
BGE-Large-v1.5             Encoder 335M            .613      .677   .587       .658        .600        .653       .608     .668   .743
GTE-Large-v1.5             Encoder 434M            .573      .706   .520       .686        .547        .631       .630     .696   .750
Qwen3-Emb-0.6B             Decoder 0.6B            .587      .645   .533       .628        .560        .638       .595     .637   .733
NV-Embed-v2                Decoder 7B              .440      .565   .413       .559        .427        .508       .504     .562   .649
Qwen3-Emb-8B               Decoder 8B              .653      .736   .627       .716        .640        .698       .659     .726   .790
SR-Emb-0.6B                Decoder 0.6B            .667      .762   .640       .745        .653        .723       .688     .754   .814
SR-Emb-8B                  Decoder 8B              .693      .785   .667       .769        .680        .731       .692     .777   .851


Table 21: Full encoder retrieval results on the 80K skill pool. All models use all-field skill
input. E/H/A denote Easy/Hard/Average.




                                                                    23
Encoder               Reranker                 E-Hit@1       H-Hit@1       A-Hit@1       A-MRR@10       A-R@10
Reranker with nd input (no body)
Qwen3-Emb-8B         Qwen3-Rank-8B               .293           .187           .240           .392       .530
Qwen3-Emb-0.6B Qwen3-Rank-0.6B                   .360           .173           .267           .392       .524
Qwen3-Emb-8B         Qwen3-Rank-0.6B             .293           .133           .213           .385       .603
Qwen3-Emb-8B         GPT-4o-mini                 .213           .173           .193             –          –
Qwen3-Emb-0.6B GPT-4o-mini                       .253           .160           .207             –          –
Qwen3-Emb-8B         GPT-5.4-mini                .347           .267           .307             –          –
Qwen3-Emb-0.6B GPT-5.4-mini                      .373           .293           .333             –          –
Reranker with all-field input: base models
Qwen3-Emb-8B           GPT-4o-mini               .667           .627           .647             –          –
Qwen3-Emb-0.6B GPT-4o-mini                       .560           .547           .554             –          –
Qwen3-Emb-8B           GPT-5.4-mini              .627           .560           .594             –          –
Qwen3-Emb-0.6B GPT-5.4-mini                      .573           .547           .560             –          –
Qwen3-Emb-0.6B Qwen3-Rank-0.6B                   .653           .627           .640           .684       .604
Qwen3-Emb-8B           Qwen3-Rank-0.6B           .613           .547           .580           .672       .694
Qwen3-Emb-8B           Qwen3-Rank-8B             .680           .680           .680           .745       .692
SR-Emb-0.6B + reranker (all-field input)
SR-Emb-0.6B        GPT-5.4-mini                  .667           .653           .660             –          –
SR-Emb-0.6B        GPT-4o-mini                   .693           .653           .673             –          –
SR-Emb-0.6B        Qwen3-Rank-0.6B               .720           .693           .707           .769       .724
SR-Emb-0.6B        Qwen3-Rank-8B                 .720           .707           .714           .776       .727
SR-Emb-0.6B        SR-Rank-0.6B                  .760           .720           .740           .791       .704
Scaling variants (8B components)
SR-Emb-0.6B           SR-Rank-8B                 .787           .707           .747           .804       .707
SR-Emb-8B             SR-Rank-8B                 .787           .733           .760           .808       .719

Table 22: Full encoder×reranker results (top-20 candidates). Group headings indicate the
input format, so the separate rank-input column is omitted. LLM judges only provide a
top-1 choice, so only Hit@1 is reported for those rows.


                                        Easy                        Hard                      Average
Reranker                Loss    Hit@1        MRR@10      Hit@1         MRR@10         Hit@1   MRR@10     FC@10
SR-Rank-0.6B (LW)       LW       .760          .809          .720       .773          .740      .791      .520
Qwen3-Rank-0.6B         base     .720          .780          .693       .758          .707      .769      .527
Qwen3-Rank-8B           base     .720          .781          .707       .771          .714      .776      .527
SR-Rank-0.6B (PW)       PW       .453          .592          .413       .564          .433      .578      .320
Encoder-only (no reranking)      .667          .735          .640       .710          .653      .723      .480

Table 23: Full reranker-loss ablation. Encoder = SR-Emb-0.6B, top-20 candidates. LW =
listwise cross-entropy; PW = pointwise binary cross-entropy; base = untuned.




                                                        24
K    Additional pipeline diagnostics

                                             Easy         Hard         All
                  Category               n      %     n      %     n          %
                  Both correct           47    62.7   45    60.0   92        61.3
                  Reranker fixed         10    13.3    9    12.0   19        12.7
                  Reranker degraded       3    4.0     3    4.0     6         4.0
                  Both missed            15    20.0   18    24.0   33        22.0
                  Encoder Hit@1          50    66.7   48    64.0   98        65.3
                  Pipeline Hit@1         57    76.0   54    72.0   111       74.0

Table 24: Per-query Hit@1 decomposition: SR-Emb-0.6B encoder-only vs. the full SR-Emb-
0.6B × SR-Rank-0.6B pipeline.


Reranker contribution decomposition. Table 24 shows that, across 150 Easy+Hard evalu-
ations, the reranker fixes 19 cases (12.7%) where the encoder misses rank 1 but still retrieves
the correct skill into the top-20 window, while degrading only 6 cases (4.0%). The net gain is
therefore +8.7pp Hit@1, from 65.3% to 74.0%. The remaining 33 misses are mainly recall
failures or cases that require multi-hop prerequisite inference.

L   Case studies

We present five representative cases analyzing the behavior of the S KILL R OUTER pipeline.
The main text focuses on aggregate results; here we provide five detailed success and failure
cases.

Case 1: Reranker rescue (simpo-code-reproduction). Query: Reproduce a research paper’s
loss function and set up the development environment.
GT Skill: nlp-research-repo-package-installment (Python environment setup).
Analysis: All encoders miss this subtle match (SR-Emb-0.6B: rank 13; base encoders: rank
>50). Since rank 13 is within the top-20 window, the cross-encoder reranker identifies
the alignment between “setup the environment” and the skill’s dependency installation
instructions, promoting GT to rank 1.

Case 2: Encoder advantage (workflow-automation). Query: Automate a multi-step CI/CD
pipeline with conditional stage execution.
GT Skill: github-actions-workflow (GitHub Actions YAML generation).
Analysis: Base encoders retrieve generic automation skills (“task-scheduler”, “cron-
manager”). SR-Emb-0.6B captures the “CI/CD + conditional” → “GitHub Actions” map-
ping, ranking GT at position 1 vs. position 8 for Qwen3-Emb-8B. The skill body explicitly
describes conditional workflow syntax, which the fine-tuned model has learned to associate
with CI/CD queries.

Case 3: Reranker rescue (data-format-conversion). Query: Convert a legacy XML configu-
ration to modern TOML format with schema validation.
GT Skill: config-format-converter (multi-format config file conversion).
Analysis: The encoder retrieves XML-focused and TOML-focused tools separately but misses
the unified converter (SR-Emb-0.6B: rank 11). The reranker, through cross-attention over
the body’s supported format list (XML, YAML, JSON, TOML, INI), identifies the correct
multi-format skill and promotes it to rank 1.

Case 4: Pointwise loss degradation (api-documentation). Query: Generate REST API
documentation from OpenAPI spec with interactive examples.
GT Skill: openapi-doc-generator (Swagger/OpenAPI documentation tool).


                                               25
Analysis: SR-Emb-0.6B correctly retrieves GT at rank 1. However, SR-Rank-0.6B (PW)
degrades it to rank 18, while SR-Rank-0.6B (LW) maintains rank 1. The pointwise model
assigns similar scores (∼0.52) to all API-related candidates, effectively randomizing the
order. This case exemplifies why pointwise scoring fails in homogeneous candidate pools.

Case 5: System limitation (invoice-fraud-detection). Query: Analyze invoice images to
detect potential fraud patterns (duplicate amounts, suspicious vendor names).
GT Skill: pdf-table-extractor (structured data extraction from PDF/images).
Analysis: All methods fail. The connection between “invoice fraud detection” and “PDF
table extraction” requires multi-hop reasoning: fraud analysis → structured data needed
→ invoices are PDFs → table extraction. No retrieval method in our pipeline captures this
chain. The top results are fraud-detection analytics tools and image classifiers, none of
which provide the prerequisite data extraction step. This case illustrates one important
source of the remaining miss rate in our current evaluation: retrieval-based pipelines still
struggle on tasks that require multi-hop prerequisite inference.

M     Downstream evaluation details

We report the full direct execution results underlying the averaged main-text table. All
runs use the same execution harness on the 75-task core set with a 1200 s timeout. This
appendix reports the same complementary end-to-end study using the natural pool described
in the main text, not a tier-matched continuation of the Easy/Hard retrieval benchmark.
Retrieved skills come from the natural pool, i.e., the non-synthetic benchmark pool without
Hard-tier distractors. Once the exposed skill package is fixed, the downstream execution
protocol otherwise follows SkillsBench (Li et al., 2026b), including task setup and success
validation. The four evaluated agents are Kimi-K2.5 (Kimi Team, 2026), glm-5 (Z.AI, 2026),
Claude Sonnet 4.6, and Claude Opus 4.6 (Anthropic, 2026). Table 25 reports the per-agent
success rates underlying the averaged main-text result in Table 8.

M.1   Representative downstream cases

These cases illustrate how routing quality affects end-to-end agent execution. They are
mechanism illustrations drawn from the 3-trial evaluation, not statistical proofs.

Case A (positive): Semantic distractor avoidance (software-dependency-audit). Query:
Audit project dependencies for known vulnerabilities, extract CVSS scores, and produce a
CSV report.
Gold     skills:     cvss-score-extraction,        trivy-offline-vulnerability-scanning,
vulnerability-csv-reporting.
Retrieval: The baseline top-1 retrieves dependency-security (a community-contributed
skill about general dependency security), while S KILL R OUTER top-1 retrieves
trivy-offline-vulnerability-scanning (a gold skill providing the specific offline
scanning workflow).
Result: Baseline top-1 scores 0/12 across all four agents; S KILL R OUTER top-1 scores 12/12.
Every agent transitions from complete failure to complete success when the correct skill
is routed. This is the most dramatic case in the dataset and illustrates how semantically
similar but functionally distinct skills can completely block downstream execution when
the wrong one is selected.

Case B (positive): Surface-matching trap (video-tutorial-indexer). Query: Index a video
tutorial by extracting and timestamping its spoken content.
Gold skill: speech-to-text.
Retrieval: Qwen3-Emb-0.6B and Qwen3-Emb-8B rank the gold skill at positions 25 and
6, respectively, whereas SR-Emb-0.6B ranks it first. In the downstream comparison, the
baseline top-1 retrieves video-explorer (matching the surface keyword “video”), while
S KILL R OUTER retrieves speech-to-text (matching the required function: transcription).
Result: Baseline top-1 scores 0/12; S KILL R OUTER top-1 scores 9/12 (glm-5 3/3, Kimi-K2.5


                                             26
Model               Skill Condition    Router / Source       Top-K   Single   Multi   Overall
                    No skills          None                    –     12.50     9.15    10.22
                    Gold skills        Oracle ground-truth    GT     20.83    25.49    24.00
                    Retrieved skills   Qwen3-Pipeline-16B      1     20.83    11.76    14.67
Kimi-K2.5
                    Retrieved skills   SkillRouter-1.2B        1     20.83    16.34    17.78
                    Retrieved skills   Qwen3-Pipeline-16B     10     16.67    21.57    20.00
                    Retrieved skills   SkillRouter-1.2B       10     19.44    17.65    18.22
                    No skills          None                    –     11.11    12.42    12.00
                    Gold skills        Oracle ground-truth    GT     37.50    23.53    28.00
                    Retrieved skills   Qwen3-Pipeline-16B      1     36.11    19.61    24.89
glm-5
                    Retrieved skills   SkillRouter-1.2B        1     36.11    16.99    23.11
                    Retrieved skills   Qwen3-Pipeline-16B     10     19.44    21.57    20.89
                    Retrieved skills   SkillRouter-1.2B       10     30.56    22.22    24.89
                    No skills          None                    –     13.89    22.22    19.56
                    Gold skills        Oracle ground-truth    GT     40.28    43.79    42.67
                    Retrieved skills   Qwen3-Pipeline-16B      1     31.94    34.64    33.78
Claude Sonnet 4.6
                    Retrieved skills   SkillRouter-1.2B        1     36.11    37.25    36.89
                    Retrieved skills   Qwen3-Pipeline-16B     10     33.33    38.56    36.89
                    Retrieved skills   SkillRouter-1.2B       10     36.11    42.48    40.44
                    No skills          None                    –     12.50    20.26    17.78
                    Gold skills        Oracle ground-truth    GT     25.00    41.18    36.00
                    Retrieved skills   Qwen3-Pipeline-16B      1     18.06    35.29    29.78
Claude Opus 4.6
                    Retrieved skills   SkillRouter-1.2B        1     26.39    35.29    32.44
                    Retrieved skills   Qwen3-Pipeline-16B     10     12.50    29.41    24.00
                    Retrieved skills   SkillRouter-1.2B       10     18.06    32.03    27.56

Table 25: Direct end-to-end agent success rates (%) by model and skill condition. Each
task is evaluated three times per condition. Retrieved skills use the natural pool, i.e., the
non-synthetic benchmark pool without Hard-tier distractors.


2/3, Opus 3/3, Sonnet 1/3). The baseline retriever matches on the task’s surface topic
(video) rather than its functional requirement (audio transcription), a failure mode that the
trained router avoids.

Case C (negative): Specialized multi-skill domains (hvac-control). Query: Design and
tune a model-predictive HVAC controller with safety interlocks.
Gold skills: excitation-signal-design, first-order-model-fitting, imc-tuning-rules,
safety-interlocks, scipy-curve-fit.
Retrieval: The baseline top-1 retrieves first-order-model-fitting (a gold skill); S KILL -
R OUTER top-1 retrieves simulation-metrics (a related but non-gold control-engineering
skill). In the top-10 setting, the baseline recovers all 5 gold skills, while S KILL R OUTER
recovers only 1.
Result: Baseline top-1 scores 8/12; S KILL R OUTER top-1 scores 4/12. This case illustrates
where the compact router falls short: in highly specialized multi-skill engineering domains
requiring precise vocabulary matching across multiple sub-disciplines, the 16B baseline’s
deeper domain representation produces substantially better retrieval.

N     Supplementary benchmark: SkillBench-Supp

This appendix provides the full construction details, query-generation prompts, quality
assurance measures, and complete results for the supplementary benchmark referenced in
Section 5.4.

N.1     GT skill sources

The 100 GT skills are drawn from three independent sources to ensure breadth:



                                              27
• OpenClaw official repository (51 skills): Built-in skills from the official OpenClaw
  skill repository (OpenClaw, 2026a), covering communication, productivity, IoT, media,
  security, and other domains. Each skill is a standard SKILL.md document with name,
  description, and body fields.
• AgentSkillOS benchmark (19 skills): GT skills from the AgentSkillOS evaluation set (Li
  et al., 2026a), covering document processing, visualization, frontend design, and similar
  domains. These are included to test consistency with existing skill benchmarks.
• Pool-selected skills (30 skills): Stratified-sampled from the 78K base pool across 25
  application domains (gaming, travel, security, data science, etc.), selecting only uniquely
  named skills with body length between 1,000–15,000 characters to ensure quality and
  domain diversity.

N.2   Pool construction

The candidate pool is derived from the same ∼78K base pool used in the main benchmark.
To prevent false negatives—where a pool entry is functionally identical to a GT skill but
scored as incorrect—we apply two deduplication steps:
1. Content deduplication: Entries sharing identical or near-identical content with any GT
   skill are removed.
2. Functional-overlap removal: For each GT skill, we retrieve the top-5 most similar pool
   entries via BM25 (using name + description + body as the document), then apply an LLM-
   based equivalence judgment (Claude Sonnet) to each pair. Entries judged as functionally
   equivalent are removed. This process identifies and removes 114 equivalent pairs across
   49 GT skills (with github, docx, xlsx, and pptx each having 5 equivalent entries—the
   maximum observed).
The final pool contains 77,537 skills.

N.3   Query generation

For each GT skill, 2–3 evaluation queries are generated using Claude Sonnet
(claude-sonnet-4-6) at two difficulty levels, with temperature = 0.8:

Descriptive queries (168 total). These describe a concrete usage scenario without naming
the skill. Two sub-styles ensure stylistic diversity:
Scenario sub-style (82 queries, 80–250 words): Detailed task descriptions with specific context.

        Given this skill specification, write a realistic user query describing a
        task that requires this skill’s capabilities.
        Skill name: {name}
        Description: {description}
        Skill content preview: {body}
        Requirements:
        1. Describe a specific task or problem the user wants to solve
        2. Include enough context for the skill to be clearly the right one
        3. Write naturally --- as a user would describe their need to an AI
        assistant
        4. Do NOT follow a rigid structure (no mandatory file paths, no mandatory
        numbered lists)
        5. Total length: 80--250 words
        6. Do NOT mention the skill name "{name}" or reference this specification
        document
        7. Do NOT use any unique identifiers or CLI command names from the skill
        content
        Output ONLY the user query. No preamble, no explanation.

Developer sub-style (86 queries, 40–120 words): Concise, natural requests.



                                              28
        Given this skill specification, write a concise user query from someone
        who needs this capability but doesn’t know the specific skill exists.
        Skill name: {name}
        Description: {description}
        Skill content preview: {body}
        Requirements:
        1. Write as a user naturally asking for help --- could be casual or formal
        2. Describe what they want to achieve, not what skill to use
        3. Be specific enough that this skill is clearly the best match
        4. Total length: 40--120 words
        5. Do NOT mention the skill name "{name}" or any CLI commands from the
        skill
        6. Do NOT reference this specification document
        Output ONLY the user query.

Indirect queries (88 total). These describe a high-level need requiring capability inference
to connect to the skill (50–180 words).

        Given this skill specification, write a user query that describes a
        high-level need which this skill would address, without revealing the
        skill itself.
        Skill name: {name}
        Description: {description}
        Skill content preview: {body}
        Requirements:
        1. Describe a real-world problem or goal, not a skill request
        2. The user should not know this specific skill exists --- they’re
        describing their situation
        3. Do NOT mention the skill name "{name}" or any specific CLI commands
        from the skill
        4. Avoid using keywords that directly appear in the skill’s name or
        description
        5. The connection between the query and this skill should require
        understanding the skill’s capabilities
        6. Total length: 50--180 words
        7. Be specific enough that this skill is the clear best answer (not too
        vague)
        Output ONLY the user query.

Automated quality control. Each generated query undergoes three checks: (1) skill-name
leakage detection, (2) CLI command-name leakage detection, and (3) length compliance.
Non-conforming queries are automatically regenerated (up to 3 attempts). The final dataset
contains 256 queries (query lengths: min = 43, max = 226, mean = 117 words).

N.4   Quality assurance

Several design choices ensure that SkillBench-Supp provides a credible, unbiased evaluation:
1. Distinct generation methodology: Evaluation queries are generated by Claude Sonnet
   (claude-sonnet-4-6), whereas the S KILL R OUTER training queries are generated by GPT-
   4o-mini with a different prompt design and skill sampling strategy. This separation
   prevents any overlap between evaluation queries and training data in terms of model,
   prompt template, and source distribution.
2. Automated leakage filtering: Each query is checked for three types of leakage: (a) skill-
   name substring match, (b) CLI command-name match against the skill body, and
   (c) length compliance with the target difficulty level. Non-conforming queries are regen-
   erated up to 3 times before being discarded.
3. Functional-overlap removal: As described in Section N.2, 114 functionally equivalent
   pool entries are identified and removed via BM25 + LLM-based equivalence judgment,
   preventing false-negative contamination in evaluation metrics.


                                            29
4. GT-skill isolation: The 30 pool-selected GT skills are explicitly excluded from the training
   GT skill set, so the supplementary benchmark does not reuse training positive skills from
   the base pool.
5. Multi-source GT skills: The 100 GT skills span three independent sources (official
   repository, existing benchmark, and pool selection) across 25+ application domains,
   reducing the risk of systematic bias toward any particular skill type or domain.

N.5    Full results

Table 26 reports the full encoder-only results on the 77K pool with 256 single-label queries,
complementing the pipeline comparison in Table 7.

           System            H@1    H@3       H@5       H@10     H@20    R@50     MRR@10
           BM25              .066   .094      .125      .141     .199    .250      .088
           Qwen3-Emb-0.6B    .461   .578      .633      .707     .773    .840      .537
           Qwen3-Emb-8B      .504   .609      .676      .742     .809    .867      .575
           SR-Emb-0.6B       .488   .617      .668      .723     .797    .848      .566
           SR-Emb-8B         .605   .734      .762      .824     .871    .918      .675

Table 26: SkillBench-Supp encoder-only results (77K pool, 256 single-label queries). The
corresponding retrieve-and-rerank comparison appears in Table 7.


N.6    Difficulty breakdown

Tables 27 and 28 report the Descriptive and Indirect difficulty breakdowns for both encoder-
only and pipeline systems. Indirect queries are consistently harder across all systems, with
the largest difficulty gap on BM25 (H@1 drops from .083 to .034), confirming that Indirect
queries require deeper semantic understanding.

System                                 H@1      H@3       H@5     H@10    H@20     R@50    MRR@10
Encoder-only retrieval
BM25                                   .083      .113     .143    .161     .226    .286     .105
Qwen3-Emb-0.6B                         .500      .613     .673    .750     .815    .875     .577
Qwen3-Emb-8B                           .560      .637     .708    .756     .827    .893     .618
SR-Emb-0.6B                            .560      .679     .720    .762     .827    .881     .629
SR-Emb-8B                              .673      .780     .798    .851     .887    .929     .729
Retrieve-and-rerank pipeline
Qwen3-Emb-0.6B × Qwen3-Rank-0.6B       .524      .690     .738    .798     .833     –       .620
Qwen3-Emb-8B × Qwen3-Rank-8B           .661      .804     .845    .875     .887     –       .738
SR-Emb-0.6B × Qwen3-Rank-0.6B          .601      .744     .780    .827     .857     –       .682
SR-Emb-0.6B × SR-Rank-0.6B             .679      .786     .821    .839     .881     –       .736
SR-Emb-8B × Qwen3-Rank-8B              .726      .845     .875    .911     .923     –       .789
SR-Emb-8B × SR-Rank-8B                 .786      .851     .881    .923     .929     –       .828

Table 27: SkillBench-Supp: Results on Descriptive queries (168; 77K pool). R@50 is only
defined for encoder-only retrieval, so pipeline rows are marked with ‘–’.




                                                30
System                               H@1     H@3    H@5    H@10   H@20     R@50   MRR@10
Encoder-only retrieval
BM25                                  .034   .057   .091   .102    .148    .182      .055
Qwen3-Emb-0.6B                        .386   .511   .557   .625    .693    .773      .460
Qwen3-Emb-8B                          .398   .557   .614   .716    .773    .818      .494
SR-Emb-0.6B                           .352   .500   .568   .648    .739    .784      .446
SR-Emb-8B                             .477   .648   .693   .773    .841    .898      .573
Retrieve-and-rerank pipeline
Qwen3-Emb-0.6B × Qwen3-Rank-0.6B      .500   .614   .648   .750    .773     –        .570
Qwen3-Emb-8B × Qwen3-Rank-8B          .591   .682   .716   .807    .818     –        .647
SR-Emb-0.6B × Qwen3-Rank-0.6B         .523   .636   .727   .761    .773     –        .595
SR-Emb-0.6B × SR-Rank-0.6B            .568   .670   .705   .750    .761     –        .627
SR-Emb-8B × Qwen3-Rank-8B             .648   .761   .818   .864    .898     –        .717
SR-Emb-8B × SR-Rank-8B                .625   .784   .818   .841    .875     –        .701

Table 28: SkillBench-Supp: Results on Indirect queries (88; 77K pool). R@50 is only defined
for encoder-only retrieval, so pipeline rows are marked with ‘–’.




                                             31

