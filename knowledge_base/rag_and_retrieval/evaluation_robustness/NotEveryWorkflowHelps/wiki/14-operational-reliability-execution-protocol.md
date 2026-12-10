> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Operational Reliability Criterion and Execution Protocol
**In one sentence:** The execution protocol fixes three independent requirements — harmful admission at most 1% of admitted questions, 5% lower-tail loss at most 10 utility points, and intervention coverage at least two thirds — and only the full simultaneous-LCB map satisfies all three in the independent N1 audit while mean-gain and point-estimate controllers fail the downside budgets.
## Key points
- Three independent requirements are fixed before collecting the N1 final-test outcomes: harmful admission ≤1% of admitted test questions, 5% lower-tail loss ≤10 utility points, and intervention coverage ≥ two thirds.
- Harmful admission is evaluated after routing with admitted questions as denominator: a controller covering 75.9% of the 1,200-item test may route at most 9 of its 911 admitted questions to harmful regions.
- Harmful-region count is reported only as a diagnostic and is not a fourth constraint; the design separates the admission target from deployment safety.
- In Table 29, only Full simultaneous LCB (75.9% coverage, 14.72 admitted utility gain, 4.71 tail loss, 0 harmful regions, 0.0% harmful admission) is marked Reliable: Yes.
- At matched 75.9% coverage, the full map adds 3.67 conditional utility points over mean ranking (about 2.8 points averaged over all final-test questions; about 11.2 vs about 8.4 overall), cuts query-level regressions from 3.8% to 0.7%, severe regressions from 1.5% to 0.1%, and tail loss from 13.41 to 4.71 points.
- Single-workflow + regional LCB controls downside (3.88 tail loss, 0.0% harmful admission) but misses the coverage floor by 8.3 points (58.4% coverage).
- Paired-gain routing beats outcome regression at every growing budget: at 4,000 growing questions outcome regression retains 91.2% of the paired router's mean utility improvement, and the paired router's mean gain at 1,500 questions exceeds the outcome router's mean at 4,000 with 62.5% fewer growing questions.
- Retaining covariance shrinks the estimate-to-LCB margin from 3.98 ± 0.10 to 1.53 ± 0.05 points and raises positive-region admission from 30.7% to 99.4% on 2,000 certification questions.
---
## Operational reliability criterion
**Covers:** Operational reliability criterion paragraph (three requirements before N1 final-test outcomes)

The execution protocol fixes three independent requirements before collecting the _N_1 final-test outcomes: harmful admission at most 1% of admitted test questions, 5% lower-tail loss at most 10 utility points, and intervention coverage at least two thirds.

Roles stated in the chunk:

- The first limits routing to regions with negative final-test mean gain.
- The second measures question-level downside even inside positive-mean regions.
- The third prevents a reject-most policy.

Additional accounting rules:

- The harmful-admission cap is evaluated after routing with admitted questions as its denominator: a controller covering 75.9% of the 1,200-item test may therefore route at most 9 of its 911 admitted questions to harmful regions.
- The remaining requirements limit worst-tail loss to one tenth of the F1 scale and require service on at least two of every three questions.
- Harmful-region count is reported only as a diagnostic and is not a fourth constraint.

## Compared controllers and paired-record control
**Covers:** Controller comparison setup

The chunk compares global deployment, a development-selected mean gate, mean ranking matched to the LCB policy's coverage, point-estimate tree routing, a regional LCB gate for one workflow, and the full simultaneous-LCB map. All controllers use the same candidate library and split roles.

Each paired record shares its initial evidence, executor budget, and decoding stream across the workflow and no-intervention arms.

## Table 29: reliability under joint coverage and downside constraints
**Covers:** Table 29 and caption (independent N1 audit)

Table 29 caption as given: **Reliability under joint coverage and downside constraints in the independent** _N_1 **audit.** Utility gain is the mean improvement among admitted questions; tail loss uses all final-test questions. Harmful admission is the fraction of admitted test questions routed to a region with negative final-test mean gain. Query-level regression and severe regression follow Eq. 13; tail loss follows Eq. 15. Reliability uses the three independent operational requirements in the text.

| Admission rule | Coverage | Utility gain admitted | Tail loss | Harmful regions | Harmful admission | Reliable |
|---|---|---|---|---|---|---|
| Global workflow | 100.0% | 3.42 | 17.86 | 3 | 29.6% | No |
| Development mean gate | 80.8% | 11.18 | 14.35 | 2 | 11.8% | No |
| Matched mean ranking | 75.9% | 11.05 | 13.41 | 2 | 9.7% | No |
| Policy tree, point estimate | 85.5% | 11.85 | 12.38 | 2 | 8.2% | No |
| Single workflow + regional LCB | 58.4% | 9.91 | 3.88 | 0 | 0.0% | No |
| Full simultaneous LCB | 75.9% | **14.72** | **4.71** | **0** | **0.0%** | Yes |

## What Table 29 shows
**Covers:** Post-Table 29 interpretation paragraph

- Mean-gain and point-estimate admission improve average utility but exceed both the harmful-admission and lower-tail budgets.
- At matched coverage, the full map adds 3.67 conditional utility points over mean ranking, or about 2.8 points when averaged over all final-test questions.
- Its overall gain is about 11.2 points, compared with about 8.4 for matched mean ranking.
- It reduces all query-level regressions from 3.8% to 0.7%, reduces severe regressions from 1.5% to 0.1%, and lowers tail loss from 13.41 to 4.71 points.
- The single-workflow LCB controls downside but misses the coverage floor by 8.3 points.
- Among the evaluated controllers, only the full simultaneous-LCB map satisfies all three prespecified coverage and downside requirements in the _N_1 audit.
- The design deliberately separates the admission target from deployment safety: simultaneous bounds certify regional expected utility, while held-out regression and tail metrics independently audit question-level downside.

## C.5.8 Data and execution
**Covers:** C.5.8 Data and execution (auxiliary paired-supervision evaluation, frozen Qwen3-8B executor)

The chunk examines paired supervision and admission in an auxiliary evaluation with the frozen Qwen3-8B executor. The five workflows, evidence encoder, eight-region _P_1 tree, E5 index, prompts, and execution limits were held fixed. Dataset versions and question-normalization rules are those in Appendix B.1.

Question selection and splits:

- From the remaining NQ and HotpotQA official training splits, 3,000 questions per dataset were selected.
- All primary construction, development, GRPO, DeepRAG, and Context-Tree/MLP certification IDs and their normalized-question duplicates were excluded.
- The fixed answer-independent ordering ranked the eligible IDs. The first 2,000 per dataset formed growing; the next 1,000 formed certification, giving 4,000 and 2,000 questions, respectively.
- Separate test and audit sets were selected from the NQ, HotpotQA, and 2WikiMultiHopQA official validation splits.
- After excluding all main evaluation IDs and normalized duplicates across the allocated sets, the remaining IDs were ranked with the same precommitted selection rule.
- Within each dataset, ranks 1–1,000 formed test and 1,001–2,000 formed audit, giving two disjoint 3,000-question sets.
- All assignments were fixed before execution and remained unchanged across seeds.
- These auxiliary sets neither replace the main evaluation questions nor update the deployed _P_1 map.

Execution and scoring:

- Growing questions exposed one uniformly assigned workflow and bare, with four matched continuations per arm. Assignment and question ordering were seeded within each dataset.
- Growing, certification, audit, and test all used temperature 0.2 and top-_p_ = 0._95.
- Each pair shared initial evidence, decoding seed, and execution budget.
- Final answers were scored against benchmark references using the original normalization, aliases, and token-level F1 scorer.
- Actual generated-token and retrieval counts gave _C_ under Eq. 10, and _U_ = F1 _−_ 0._1 _C_.
- All phases therefore share the deployment decoding distribution; the comparison tests learning from growing traces followed by independent admission on a disjoint fold.

## Matched router learning
**Covers:** C.5.8 Matched router learning (outcome vs paired-gain routers)

The outcome and paired-gain routers received identical growing observations, four state scores, and network initialization. Both used a 4–128–6 State-MLP, including a bare head. For averaged arm utilities _Yi,Ai_ and _Yi,_0:

- Outcome regression fitted _Yi,Ai_ _−_ 0._42 and _Yi,_0 _−_ 0._42.
- Gain regression fitted _di_ = _Yi,Ai_ _−_ _Yi,_0 and a zero bare-head target.
- The two head losses received equal weight.
- Workflow scores were _fw_(_e_) _−_ _f_0(_e_) and _gw_(_e_), respectively, with bare scored zero and preferred in ties.

Optimization:

- Both networks used AdamW, learning rate 10^[−][3], weight decay 10^[−][2], batch size 128, dropout 0.1, and at most 200 epochs.
- Training-fold statistics standardized features, with a standard-deviation floor of 10^[−][6].
- Five-fold validation, stratified by dataset and assigned workflow, selected the epoch minimizing pooled held-out contrast MSE.
- Ties favored earlier epochs, followed by refitting on the entire growing subset.

Seeds and budgets:

- Ten fixed training/execution seeds were used.
- Per-question continuation seeds were deterministically derived from the question ID, master seed, and continuation index and shared across arms.
- Growing and deployment records were cached separately.
- For each seed, the six-arm certification bank and single-continuation six-arm test bank were materialized once and reused across router fits and growing budgets; the four-continuation audit bank was shared across seeds.
- For each master seed, growing budgets 250_,_ 500_,_ 750_,_ 1000_,_ 1500_,_ 2000_,_ 3000_,_ 4000 used nested, dataset-balanced subsets of the same ordered growing pool.
- The two routers shared assignments, continuations, validation folds, and held-out banks within each seed.

## Independent admission and audit
**Covers:** C.5.8 Independent admission and audit

Each fitted router was frozen before grouping certification questions by its proposed workflow. Groups with fewer than 120 questions returned bare. For supported groups, 2,000 dataset-stratified, question-level studentized max-_t_ resamples provided simultaneous one-sided 95% lower bounds over at most five non-bare proposal groups. The bootstrap seed was 1000_s_ + _n_ for master seed _s_ and growing budget _n_. A nonpositive bound rejected the proposal without selecting another workflow. Test evaluation then used one continuation per arm and equal-weight averaging over the three datasets. Contrast MSE used the same uniformly assigned held-out workflow for both routers, selected without reference to their predictions or test outcomes.

The independent audit bank contained four deployment continuations for all five workflows and bare, with a fixed master stream. Within each fixed region, _G_[audit]_ℓ_(_w_) was estimated as the mean paired utility difference, setting the bare gain to zero. Audit outcomes were withheld from training, epoch selection, candidate selection, and certification. The chunk defines empirical conditional-oracle regret over _w∈W∪{_∅_}_ using the independently estimated regional gains; _w_-_i_ is the router's pre-admission proposal. The same independently estimated regional gains defined negative assignments in Appendix C.5.10.

## Table 30 and Figure 9: sample efficiency under paired admission
**Covers:** Table 30, Figure 9, and surrounding sample-efficiency results

Table 30 caption as given: **Matched learning and admission diagnostics.** One utility point equals 0._01 _U_. Learning entries are mean _±_ SD over ten matched training/execution seeds. Bound margins are mean _±_ SD over 120 outer question-level bootstrap repetitions of the augmented fixed-candidate certification bank, each using 2,000 inner max-_t_ resamples. Positive-region admission uses the six regions with positive means in the independent audit bank. Both learning controls use paired admission.

(a) Final-policy utility gain over bare:

| Growing questions | Outcome router | Paired-gain router |
|---|---|---|
| 1,500 | 7._10 _±_ 0._62 | 8._92 _±_ 0._42 |
| 4,000 | 8._77 _±_ 0._46 | 9._62 _±_ 0._34 |

(b) Fixed-region inference, 2,000 certification questions:

| Metric | Covariance ignored | Covariance retained |
|---|---|---|
| Estimate-to-LCB margin (points) | 3._98 _±_ 0._10 | 1._53 _±_ 0._05 |
| Positive-region admission (%) | 30.7 | 99.4 |

Findings stated in the chunk:

- At 4,000 growing questions, outcome regression retained 91.2% of the paired router's mean utility improvement (Table 30a).
- The paired router's mean gain at 1,500 questions exceeded the outcome router's mean at 4,000. This comparison used 62.5% fewer growing questions, while holding the 2,000-question certification budget fixed.
- Across all eight growing budgets, paired-gain routing has higher mean post-admission utility (Figure 9).
- At 1,500 and 4,000 questions, its advantages over outcome regression are 1.82 and 0.85 utility points, respectively.

Figure 9: **Sample efficiency under paired admission.** The same ten training/execution seeds and nested growing budgets are used for both routers. (a) Final-policy utility gain over bare; markers show seed means and error bars show sample SD across ten seeds. (b) Each dot is a matched-seed paired-minus-outcome utility difference at the indicated budget; diamonds show the mean. Lines connect budget summaries without smoothing. The 1,500- and 4,000-question summaries are reported in Table 30a.

![Final-policy utility gain](images/source-p43-1.png)

![Paired-minus-outcome by seed](images/source-p43-2.png)

## Admission precision setup
**Covers:** C.5.8 Admission precision (fixed candidate, as present in chunk)

Uncertainty estimates were compared while holding the eight regions and one candidate fixed. The candidate minimized the support-weighted root mean square of the eight growing-fold gain estimates, with ties resolved by the fixed library order. It was selected before certification or audit outcomes were accessed. This selected a near-boundary contrast for the precision study. The fixed candidate is evidence denoising. This auxiliary analysis augments the primary certification and test question IDs with that candidate under the same four matched streams. Bare outcomes and the existing _R_6 candidate outcomes are reused; 6,772 certification and 10,108 test candidate continuations are additional. The fixed-candidate certification comparison therefore contains 16,000 candidate/control continuations, but these are not the primary map-certification ledger. The additional executions are excluded from the one-pipeline adaptation total.
