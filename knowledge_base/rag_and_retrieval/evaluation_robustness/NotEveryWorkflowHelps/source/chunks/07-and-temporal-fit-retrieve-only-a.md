# and temporal fit; retrieve only a

and temporal fit; retrieve only a missing discriminator; answer one
adjudicated claim without merging incompatible claims, or abstain
if the material conflict remains.
W05 Lightweight con- _R_ 8 retrieve,verify,answer,abstain. Issue at most one narfirmation row lookup for the weak answer-critical fact; verify it against direct

_R_ 8 retrieve,verify,answer,abstain. Issue at most one narrow lookup for the weak answer-critical fact; verify it against direct
evidence; answer immediately on confirmation, otherwise abstain
after the failed lookup.

Table 6: **Paths induced by the policy tree.** Thresholds are learned on the tree-growing split and
frozen before independent certification. The coordinates follow Eq. 5. Test shares are reported
separately from the certifcation-fold pair counts in Table 11.

Region Evidence-state condition Test share Final action

_R_ 1 Cov0 _> t_ 0 _,_ Con0 _≤_ _t_ 4 _,_ Conf 0 _> t_ 5 16.1% No intervention
_R_ 2 Cov0 _≤_ _t_ 0 _,_ SNR0 _≤_ _t_ 1 _,_ Con0 _> t_ 2 7.6% Contradiction resolution
_R_ 3 Cov0 _≤_ _t_ 0 _,_ SNR0 _≤_ _t_ 1 _,_ Con0 _≤_ _t_ 2 12.4% Query repair
_R_ 4 Cov0 _≤_ _t_ 0 _,_ SNR0 _> t_ 1 _,_ Conf 0 _> t_ 3 8.2% No intervention
_R_ 5 Cov0 _≤_ _t_ 0 _,_ SNR0 _> t_ 1 _,_ Conf 0 _≤_ _t_ 3 18.9% Multi-hop completion
_R_ 6 Cov0 _> t_ 0 _,_ Con0 _> t_ 4 _,_ SNR0 _≤_ _t_ 6 15.8% Evidence denoising
_R_ 7 Cov0 _> t_ 0 _,_ Con0 _> t_ 4 _,_ SNR0 _> t_ 6 11.7% Contradiction resolution
_R_ 8 Cov0 _> t_ 0 _,_ Con0 _≤_ _t_ 4 _,_ Conf 0 _≤_ _t_ 5 9.3% Lightweight
confirmation

B EXPERIMENTAL DETAILS

B.1 DATASETS, BASELINES, AND EXECUTION ENVIRONMENT

**Data allocation and evaluation.** Question-level partitions are fixed before execution; no questions
or answer labels are generated. Table 7 specifies the releases and evaluation sets shared by all
methods. OTT-QA uses 500 uniformly sampled official development questions; MedHop uses all 342
development questions, without training examples. Neither set is filtered by difficulty, answer type, or
hop count. Shared aliases and scoring code produce normalized EM and token-level F1. Macro scores
average the five general-domain benchmarks equally; transfer scores are separate. We use the primary
run for main-table F1 and EM. Appendix C.1 reports three-seed variability and paired-bootstrap tests.

**Deterministic** **subset** **selection.** Within each pinned source split in Table 7, we apply a fixed
pseudorandom permutation chosen before execution and independent of question text, answer labels,
workflow outcomes, and model scores. We take 1,000 questions per general-domain dataset and 500

21

Under review as a conference paper at ICLR 2027

for OTT-QA, and retain all 342 MedHop questions. These lists remain fixed across methods and
executions. Allocate evaluation first and exclude its IDs and exact normalized-question duplicates
from later construction and development pools; normalization is Unicode NFKC, case folding, and
whitespace collapse. No answer labels enter selection. Three-benchmark evaluations reuse the
selected NQ, HotpotQA, and 2WikiMultiHopQA lists.

Table 7: **Evaluation collections.** Dataset confguration, source split, and evaluation size.

Dataset Release/configuration Source split Evaluation _n_

NQ natural questions/default Official validation 1,000
HotpotQA hotpot ~~q~~ a/fullwiki Official validation 1,000
2WikiMultiHopQA 2WikiMultihopQA/default Official validation 1,000
TriviaQA trivia ~~q~~ a/rc.wikipedia Official validation 1,000
MuSiQue MuSiQue/default Official validation 1,000
OTT-QA OTT-QA Official development 500
MedHop qangaroo Official development 342

Within REMEDY-RAG, discovery, tree growing, certification, development, GRPO, and testing use
question-disjoint sets. For comparisons with Search-R1, HiPRAG, and CW-GRPO, we use a shared
pool of 25,600 NQ/HotpotQA training questions, with 12,800 from each dataset. Discovery uses 2,000
questions, equally divided between the datasets, with two bare-protocol trajectories per question; the
candidate library size is fixed at five before verification. Verification uses 6,000 additional questions,
split into 4,000 for tree growing and 2,000 for initial certification, preserving equal dataset proportions.
The remaining 17,600 questions are used for REMEDY-RAG’s GRPO updates. Search-R1, HiPRAG,
and CW-GRPO instead use all 25,600 questions for executor training, including those allocated to
construction and certification in REMEDY-RAG. A separate 1,000-question development set, with
500 questions from each dataset, supports our selection of _λ_ and the shared checkpoint-selection
protocol. This development set and all evaluation questions are disjoint from the 25,600-question
pool. All counts refer to unique questions rather than trajectories or rollout repetitions. Construction
and certification are therefore included in the shared question budget. DeepRAG-RLon follows
the separate NQ/HotpotQA training recipe in Table 8 and uses the same two source datasets with
method-specific sample allocations. Offline adaptation costs, including construction and certification,
are reported in Table 10.

**Training** **and** **construction** **partitions.** Use the pinned official NQ/HotpotQA training splits.
Exclude evaluation IDs and normalized-question duplicates; deduplicate remaining questions globally,
retaining the smallest (dataset _,_ ID) pair lexicographically. The fixed answer-independent ordering
selects 500 development questions and 12,800 construction/training questions per dataset. These
pools remain fixed across runs.

Independent fixed permutations define _P_ 1 _/P_ 2 _/P_ 3. One-based ranks 1–1,000 form discovery, 1,001–
3,000 growing, 3,001–4,000 certification, and 4,001–12,800 GRPO. All traces and targets inherit
their question’s role. Execution seeds do not alter partitions. Each pipeline fits its extractor on its
own discovery set and freezes the library, extractor, tree, and actions before accessing certification
outcomes; repetitions do not exchange outcomes or fitted components.

DeepRAG uses the pinned NQ/HotpotQA training splits after the same exclusions and deduplication,
assigning 4,000 questions per dataset to imitation and 1,000 to online calibration. Additional ContextTree/Context-MLP certification selects 1,000 NQ and 1,000 HotpotQA questions after excluding the
primary pool, DeepRAG allocations, development, evaluation, and their normalized duplicates. Fix
all IDs before generating trajectories.

**Native transfer collections.** OTT-QA uses its official Wikipedia tables and linked passages (Chen
et al., 2021). Table blocks are linearized as title, section, header, and row cells; linked passages
remain text units. Frozen E5 embeddings place both unit types in one index, retaining source-type
tags. MedHop uses only its instance-provided documents (Welbl et al., 2018), segmented into
paragraphs and indexed per instance; retrieval receives neither external Wikipedia evidence nor
answer annotations. Both interfaces retain top-3 retrieval and the shared interaction limits. The
discovery CDF and distilled heads remain frozen in these transfers. Downstream gains do not establish
target-domain feature calibration or extend source certification to shifted distributions. Larger shifts
may require extractor recalibration and renewed certification.

22

Under review as a conference paper at ICLR 2027

**Shared retrieval and baselines.** Following Search-R1 (Jin et al., 2025), general-domain runs share
the DPR 2018 Wikipedia snapshot (Karpukhin et al., 2020), frozen intfloat/e5-base-v2
retriever (Wang et al., 2022), and FAISS index (Johnson et al., 2021). Main-table agentic systems share
Qwen3-8B, top-3 initial evidence, question formatting, the same eight-operation base registry and
implementations, evaluator, decoding configuration, and budgets. Bare exposes all eight operations;
a method’s published controller may select or mask a subset. Each begins from the bare protocol
and adds its published control logic; Direct Inference and Standard RAG remain fixed pipelines
rather than bare-protocol adapters. Appendix C.8 changes the executor to Qwen3-32B or GPT-5.4.
Search-R1, HiPRAG, and CW-GRPO share 25,600 training questions (12,800 per NQ/HotpotQA).
Trained baselines select among steps _{_ 100 _,_ 150 _,_ 200 _}_ on the same 1,000-question development
pool by maximizing F1 _−_ 0 _._ 1 _C_ ; ties within 0.001 favor lower cost. Table 8 records objectives,
method-specific sample allocations, and selected checkpoints. Test scores do not enter checkpoint
selection.

**Baseline implementation and optimization.** For prompt-based baselines, we select between native
and JSON-adapted interfaces using development-set F1 _−_ 0 _._ 1 _C_ before test evaluation. Each maintable baseline is implemented as a method-specific module inside the same execution harness. The
environment layer—executor checkpoint, corpus, retriever and index, initial top-3 evidence, action
semantics, evaluator, stopping conditions, and hard interaction limits—is identical across methods.
The method layer retains the cited controller or prompt policy, reward terms, supervision stages,
and method-specific data allocation. Adapters translate a baseline’s native calls only into the shared
JSON action schema; native interfaces retain the original prompt and tool-call syntax. Both use the
same underlying operations and neither adds evidence nor alters action outputs. Schema validity,
stopping, and budget conformance are checked automatically before a run is admitted to evaluation.
All hyperparameters and checkpoint choices are fixed from the cited recipe or the development-only
grid in Table 8; test outcomes are never used to repair prompts, tune rewards, or select checkpoints or
interfaces.

All systems start from Qwen/Qwen3-8B; fixed and prompted methods freeze its weights. The
four trained baselines use the same full-parameter GRPO software and hardware stack below, while
retaining the reward and supervision differences required by their methods. Shared settings include
TRL, AdamW, batch/group sizes, clipping, KL handling, masking, decoding, warm-up, scheduler, and
hardware unless Table 8 states otherwise. Initialization/shuffle seeds are 42 for the primary run and
123/456 for repeats, with fixed partitions. Table 8 specifies reward and sample-allocation differences
and checkpoint selection. DeepRAG’s preceding masked SFT uses one epoch, learning rate 10 _[−]_ [5],
batch 64, and the same optimizer and scheduler proportions; its GRPO uses the online-calibration
pool. The other three trained baselines use all 25,600 questions.

Table 8: **Trained baseline recipes.** All systems use Qwen3-8B and development-only checkpoint
selection.

Method Training data Training objective Checkpoint selection

Search-R1 NQ+HotpotQA ( _n_ = 25 _,_ 600) GRPO with 0 _._ 9F1 + 0 _._ 1 _r_ fmt; retrieved and environment tokens are
masked

DeepRAG-RLon NQ+HotpotQA: 8,000 tree/imitation
examples plus 2,000 disjoint onlinecalibration questions

One epoch of masked SFT followed by
GRPO with format reward 0.1 and online calibration ( _α_ = 0 _._ 1, _T_ = 5)

Maximize development F1 _−_ 0 _._ 1 _C_
over steps _{_ 100 _,_ 150 _,_ 200 _}_ ; step 200

Same development rule over steps
_{_ 100 _,_ 150 _,_ 200 _}_ ; step 200

Same development rule over steps
_{_ 100 _,_ 150 _,_ 200 _}_ ; step 150

Same development rule over steps
_{_ 100 _,_ 150 _,_ 200 _}_ ; step 200

HiPRAG NQ+HotpotQA ( _n_ = 25 _,_ 600) GRPO with hierarchical process and
outcome rewards ( _λf_ = 0 _._ 2, _λp_ =
0 _._ 4)

CW-GRPO NQ+HotpotQA ( _n_ = 25 _,_ 600) GRPO with judge-based utility and correctness contribution ( _γ_ = 100)
