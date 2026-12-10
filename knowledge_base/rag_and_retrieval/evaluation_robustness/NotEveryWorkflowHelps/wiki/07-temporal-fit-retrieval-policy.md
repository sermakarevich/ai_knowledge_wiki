[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Temporal Fit, Lightweight Confirmation, and Experimental Setup
**In one sentence:** This chunk specifies the lightweight-confirmation path R8, the full eight-region policy-tree table with test shares, and Appendix B.1 experimental details covering evaluation collections, question-disjoint partitions, transfer collections, shared retrieval, and trained-baseline recipes.
## Key points
- Region R8 (Cov0 > t0, Con0 ≤ t4, Conf0 ≤ t5, 9.3% test share) triggers lightweight confirmation: issue at most one narrow lookup for the weak answer-critical fact, verify it against direct evidence, and answer immediately on confirmation or abstain after the failed lookup.
- The chunk preserves a temporal-fit fragment requiring direct, temporally compatible support, retrieving only a missing discriminator and answering one adjudicated claim without merging incompatible claims, or abstaining if the material conflict remains.
- Table 6 defines all eight policy-tree paths with test shares 16.1%, 7.6%, 12.4%, 8.2%, 18.9%, 15.8%, 11.7%, and 9.3% mapping to no intervention, contradiction resolution, query repair, multi-hop completion, evidence denoising, and lightweight confirmation; thresholds are learned on the tree-growing split and frozen before independent certification.
- Evaluation uses fixed question-level partitions with 1,000 questions per general-domain dataset (NQ, HotpotQA, 2WikiMultiHopQA, TriviaQA, MuSiQue), 500 uniformly sampled OTT-QA official development questions, and all 342 MedHop development questions, scored with shared aliases and normalized EM and token-level F1.
- A shared pool of 25,600 NQ/HotpotQA training questions (12,800 each) is split into 2,000 for discovery (two bare-protocol trajectories per question, candidate library fixed at five), 4,000 for tree growing, 2,000 for initial certification, and 17,600 for REMEDY-RAG GRPO, plus a separate 1,000-question development set for λ and checkpoint selection.
- Transfer collections keep native interfaces frozen: OTT-QA uses official Wikipedia tables linearized as title, section, header, and row cells plus linked passages in one frozen-E5 index with source-type tags, while MedHop uses only instance-provided documents segmented into per-instance paragraph indexes with no external Wikipedia evidence.
- All main-table agentic systems share the DPR 2018 Wikipedia snapshot, frozen intfloat/e5-base-v2 retriever, FAISS index, Qwen3-8B executor, top-3 initial evidence, the same eight-operation registry, evaluator, decoding, and budgets, with trained baselines selecting among steps {100, 150, 200} by maximizing development F1 − 0.1 C.
---
## Policy-tree paths and lightweight confirmation
**Covers:** Table 6 caption and region definitions, p. 21

- Verbatim caption: "Table 6: **Paths induced by the policy tree.** Thresholds are learned on the tree-growing split and frozen before independent certification. The coordinates follow Eq. 5. Test shares are reported separately from the certifcation-fold pair counts in Table 11."
- At-most-one-lookup rule, verbatim: "_R_ 8 retrieve,verify,answer,abstain. Issue at most one narrow lookup for the weak answer-critical fact; verify it against direct evidence; answer immediately on confirmation, otherwise abstain after the failed lookup."
- Temporal-fit fragment, verbatim: "and temporal fit; retrieve only a missing discriminator; answer one adjudicated claim without merging incompatible claims, or abstain if the material conflict remains."

Table 6: **Paths induced by the policy tree** (as given in chunk):

| Region | Evidence-state condition | Test share | Final action |
|---|---|---|---|
| R1 | Cov0 > t0, Con0 ≤ t4, Conf0 > t5 | 16.1% | No intervention |
| R2 | Cov0 ≤ t0, SNR0 ≤ t1, Con0 > t2 | 7.6% | Contradiction resolution |
| R3 | Cov0 ≤ t0, SNR0 ≤ t1, Con0 ≤ t2 | 12.4% | Query repair |
| R4 | Cov0 ≤ t0, SNR0 > t1, Conf0 > t3 | 8.2% | No intervention |
| R5 | Cov0 ≤ t0, SNR0 > t1, Conf0 ≤ t3 | 18.9% | Multi-hop completion |
| R6 | Cov0 > t0, Con0 > t4, SNR0 ≤ t6 | 15.8% | Evidence denoising |
| R7 | Cov0 > t0, Con0 > t4, SNR0 > t6 | 11.7% | Contradiction resolution |
| R8 | Cov0 > t0, Con0 ≤ t4, Conf0 ≤ t5 | 9.3% | Lightweight confirmation |

## Data allocation and evaluation
**Covers:** Appendix B.1, Data allocation and evaluation; Deterministic subset selection, p. 21

- "Question-level partitions are fixed before execution; no questions or answer labels are generated."
- "OTT-QA uses 500 uniformly sampled official development questions; MedHop uses all 342 development questions, without training examples."
- "Neither set is filtered by difficulty, answer type, or hop count."
- "Shared aliases and scoring code produce normalized EM and token-level F1. Macro scores average the five general-domain benchmarks equally; transfer scores are separate."
- "We use the primary run for main-table F1 and EM. Appendix C.1 reports three-seed variability and paired-bootstrap tests."
- "Within each pinned source split in Table 7, we apply a fixed pseudorandom permutation chosen before execution and independent of question text, answer labels, workflow outcomes, and model scores."
- "We take 1,000 questions per general-domain dataset and 500 for OTT-QA, and retain all 342 MedHop questions. These lists remain fixed across methods and executions."
- "Allocate evaluation first and exclude its IDs and exact normalized-question duplicates from later construction and development pools; normalization is Unicode NFKC, case folding, and whitespace collapse."
- "No answer labels enter selection. Three-benchmark evaluations reuse the selected NQ, HotpotQA, and 2WikiMultiHopQA lists."

Table 7: **Evaluation collections** (as given in chunk):

| Dataset | Release/configuration | Source split | Evaluation n |
|---|---|---|---|
| NQ | natural questions/default | Official validation | 1,000 |
| HotpotQA | hotpot qa/fullwiki | Official validation | 1,000 |
| 2WikiMultiHopQA | 2WikiMultihopQA/default | Official validation | 1,000 |
| TriviaQA | trivia qa/rc.wikipedia | Official validation | 1,000 |
| MuSiQue | MuSiQue/default | Official validation | 1,000 |
| OTT-QA | OTT-QA | Official development | 500 |
| MedHop | qangaroo | Official development | 342 |

## Training and construction partitions
**Covers:** Appendix B.1, discovery/certification/GRPO allocation; training and construction partitions, pp. 21–22

- "Within REMEDY-RAG, discovery, tree growing, certification, development, GRPO, and testing use question-disjoint sets."
- "For comparisons with Search-R1, HiPRAG, and CW-GRPO, we use a shared pool of 25,600 NQ/HotpotQA training questions, with 12,800 from each dataset."
- "Discovery uses 2,000 questions, equally divided between the datasets, with two bare-protocol trajectories per question; the candidate library size is fixed at five before verification."
- "Verification uses 6,000 additional questions, split into 4,000 for tree growing and 2,000 for initial certification, preserving equal dataset proportions."
- "The remaining 17,600 questions are used for REMEDY-RAG's GRPO updates. Search-R1, HiPRAG, and CW-GRPO instead use all 25,600 questions for executor training, including those allocated to construction and certification in REMEDY-RAG."
- "A separate 1,000-question development set, with 500 questions from each dataset, supports our selection of _λ_ and the shared checkpoint-selection protocol."
- "This development set and all evaluation questions are disjoint from the 25,600-question pool. All counts refer to unique questions rather than trajectories or rollout repetitions."
- "Use the pinned official NQ/HotpotQA training splits. Exclude evaluation IDs and normalized-question duplicates; deduplicate remaining questions globally, retaining the smallest (dataset, ID) pair lexicographically."
- "Independent fixed permutations define _P_1/_P_2/_P_3. One-based ranks 1–1,000 form discovery, 1,001–3,000 growing, 3,001–4,000 certification, and 4,001–12,800 GRPO."
- "Each pipeline fits its extractor on its own discovery set and freezes the library, extractor, tree, and actions before accessing certification outcomes; repetitions do not exchange outcomes or fitted components."
- "DeepRAG uses the pinned NQ/HotpotQA training splits after the same exclusions and deduplication, assigning 4,000 questions per dataset to imitation and 1,000 to online calibration."
- "Additional ContextTree/Context-MLP certification selects 1,000 NQ and 1,000 HotpotQA questions after excluding the primary pool, DeepRAG allocations, development, evaluation, and their normalized duplicates."

## Native transfer collections
**Covers:** Appendix B.1, Native transfer collections, p. 22

- "OTT-QA uses its official Wikipedia tables and linked passages (Chen et al., 2021). Table blocks are linearized as title, section, header, and row cells; linked passages remain text units."
- "Frozen E5 embeddings place both unit types in one index, retaining source-type tags."
- "MedHop uses only its instance-provided documents (Welbl et al., 2018), segmented into paragraphs and indexed per instance; retrieval receives neither external Wikipedia evidence nor answer annotations."
- "Both interfaces retain top-3 retrieval and the shared interaction limits."
- "The discovery CDF and distilled heads remain frozen in these transfers. Downstream gains do not establish target-domain feature calibration or extend source certification to shifted distributions. Larger shifts may require extractor recalibration and renewed certification."

## Shared retrieval and baseline controls
**Covers:** Appendix B.1, Shared retrieval and baselines; Baseline implementation and optimization, p. 22

- "Following Search-R1 (Jin et al., 2025), general-domain runs share the DPR 2018 Wikipedia snapshot (Karpukhin et al., 2020), frozen intfloat/e5-base-v2 retriever (Wang et al., 2022), and FAISS index (Johnson et al., 2021)."
- "Main-table agentic systems share Qwen3-8B, top-3 initial evidence, question formatting, the same eight-operation base registry and implementations, evaluator, decoding configuration, and budgets."
- "Bare exposes all eight operations; a method's published controller may select or mask a subset."
- "Trained baselines select among steps _{_100, 150, 200_}_ on the same 1,000-question development pool by maximizing F1 − 0.1 _C_; ties within 0.001 favor lower cost."
- "Test scores do not enter checkpoint selection."
- "For prompt-based baselines, we select between native and JSON-adapted interfaces using development-set F1 − 0.1 _C_ before test evaluation."
- "Adapters translate a baseline's native calls only into the shared JSON action schema; native interfaces retain the original prompt and tool-call syntax. Both use the same underlying operations and neither adds evidence nor alters action outputs."
- "All hyperparameters and checkpoint choices are fixed from the cited recipe or the development-only grid in Table 8; test outcomes are never used to repair prompts, tune rewards, or select checkpoints or interfaces."
- "All systems start from Qwen/Qwen3-8B; fixed and prompted methods freeze its weights."
- "Initialization/shuffle seeds are 42 for the primary run and 123/456 for repeats, with fixed partitions."

Table 8: **Trained baseline recipes** (as given in chunk; all use Qwen3-8B and development-only checkpoint selection):

| Method | Training data | Training objective | Checkpoint selection |
|---|---|---|---|
| Search-R1 | NQ+HotpotQA (n = 25,600) | GRPO with 0.9 F1 + 0.1 r_fmt; retrieved and environment tokens are masked | Maximize development F1 − 0.1 C over steps {100, 150, 200}; step 200 |
| DeepRAG-RLon | NQ+HotpotQA: 8,000 tree/imitation examples plus 2,000 disjoint online-calibration questions | One epoch of masked SFT followed by GRPO with format reward 0.1 and online calibration (α = 0.1, T = 5) | Same development rule over steps {100, 150, 200}; step 200 |
| HiPRAG | NQ+HotpotQA (n = 25,600) | GRPO with hierarchical process and outcome rewards (λf = 0.2, λp = 0.4) | Same development rule over steps {100, 150, 200}; step 150 |
| CW-GRPO | NQ+HotpotQA (n = 25,600) | GRPO with judge-based utility and correctness contribution (γ = 100) | Same development rule over steps {100, 150, 200}; step 200 |
