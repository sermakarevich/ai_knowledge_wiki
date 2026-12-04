---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: A Reality Check on Context Utilisation for Retrieval-Augmented Generation

### Q1. What problem does DRUID address and why is claim verification its testbed?
> [!tip]- Answer
> Prior context-utilisation work relied on synthetic text while real retrieved information varies in complexity, so the authors introduce DRUID with real-world queries and stance-annotated contexts. Claim verification is prototypical because it crucially requires automated retrieval of real-world evidence. See [[wiki/01-a-reality-check-on-context-utilisation|A Reality Check on Context Utilisation]].

### Q2. How do CounterFact and ConflictQA differ from DRUID, and what is the headline finding about synthetic data?
> [!tip]- Answer
> CounterFact is template-based and artificial while ConflictQA mixes generated and retrieved contexts, neither reflecting real retriever diversity. Synthetic sets aggregate rare characteristics such as knowledge conflicts, inflating utilisation as measured by ACU. DRUID counters this with 5,490 samples (1,329 claims) plus 48,517-sample DRUID+ from top-20 Google/Bing results reranked by Cohere. See [[wiki/02-synthetic-vs-real-context-gap|How Synthetic Datasets Misrepresent Real Retrieved Context]].

### Q3. How are relevance, stance, and context characteristics established for DRUID versus the synthetic sets?
> [!tip]- Answer
> Each DRUID evidence piece is double-annotated via Prolific and Potato for relevance and six-way stance (supports through refutes plus four insufficient variants). Characteristics are detected by rule-based methods and zero-shot Cohere Command R+ prompting after human annotation was abandoned for disagreement. For CounterFact and ConflictQA stance is inferred (claim-repeated versus correct-object-restored; parametric-aligned versus counter-aligned). See [[wiki/03-druid-relevance-stance-annotation|DRUID Relevance, Stance Annotation and Context-Characteristic Detection]].

### Q4. How is Accumulated Context Usage (ACU) computed and what does negative ACU mean?
> [!tip]- Answer
> Per-token change is rescaled as (P(t|C,E)−P(t|C))/(1−P(t|C)) when probability rises and divided by P(t|C) otherwise, then averaged as ACU = 1/|T| Σ D(t,S_E) ΔP over T={True,None,False} with desirability weights ±1 (e.g. D(False,refutes)=1), bounding ACU to [−1,1]. Negative ACU denotes context-repulsion, probability moving away from the annotated stance. Models are Pythia 6.9B and Llama 3.1 8B prompted True/False/None with and without evidence. See [[wiki/04-context-utilisation-acu-method|Context Utilisation: ACU Method and Synthetic vs DRUID Results]].

### Q5. What does the bibliography fragment with Atanasova, Augenstein, Du, and Dufour entries establish about context utilisation?
> [!tip]- Answer
> It establishes nothing about mechanisms, metrics, or findings because it contains only four reference entries (fact checking with insufficient evidence, MultiFC, context versus prior knowledge, Ammeba). Its heading fragment naming Atanasova, Simonsen, and Lioma is truncated text, not a contribution statement. The absence of numbers or claims means no RAG finding can be cited from it. See [[wiki/05-authors-contributions|Authors and Contributions (Bibliography Fragment)]].

### Q6. Which strands of related work are cited for RAG evaluation, robustness, and interpretability?
> [!tip]- Answer
> Retrieval and robustness cites include Dense X retrieval granularity, Cho et al. typos/genetic attacks, the Gao et al. RAG survey, and Li et al. on RAG versus long context. Context-use and fact-checking cites include CUB, Ravaut et al. on summarisation, Glockner et al. on missing counter-evidence and AmbiFC, plus the Pythia suite and Llama 3 herd as model resources. Knowledge-conflict cites include Jin, Kortukov, Longpre, and Ortu et al. See [[wiki/06-references-related-work|References — Related Work on RAG Evaluation and Interpretability]].

### Q7. What do the Marjanovic-through-Wang cited works cover, and what do they not provide?
> [!tip]- Answer
> They cover DYNAMICQA on internal knowledge conflicts, Meng et al. on locating/editing factual associations, Schuster et al. on debiasing fact verification, AVeriTeC on real-world web-evidence verification, Shi et al. on distraction by irrelevant context, and Tan et al. plus DAPR/REAR on merging and retrieving contexts. They provide only venues and page numbers, with no author affiliations, mechanisms, or numeric utilisation results. The chunk title is a truncated DYNAMICQA author list, not author details. See [[wiki/07-authors-extended|Authors Extended (Bibliography Fragment: Marjanovic through Wang)]].

### Q8. What do DRUID/DRUID+ statistics, inter-context conflicts, the 12-dataset table, and compute details state?
> [!tip]- Answer
> DRUID+ has 2,005 claims and 48,517 samples while DRUID inter-context conflicts affect 451 of 1,329 claims (at least one Supports and one Refutes piece). Table 4 marks only AVeriTeC as Real with sufficient, unleaked, retrieved evidence and DRUID as Real with mixed sufficiency/leak plus retrieval, while FEVER, VitaminC, and SciFact are synthetic. Evaluation used no fine-tuning on one A40 GPU per run for about 100 GPU hours, with only template-code and rephrasing AI assistance. See [[wiki/08-references-claim-verification|References: Claim-Verification Datasets and DRUID Appendix]].

### Q9. How are claims sampled, labelled, retrieved, and recast for DRUID/DRUID+?
> [!tip]- Answer
> Claims are sampled to balance 7 sources, True/False/Half-true verdicts mapped per Table 5, and pre/post-2023 timing, dropping photo/video claims and unmapped verdicts. Retrieval fetches top-20 Google/Bing results (October 2024 APIs), chunks pages into under-200-word paragraphs, filters RougeL>0.8 claim repeats, reranks with Cohere rerank-english-v3.0, and aggregates top-3 chunks capped at 300 words, keeping four pages for DRUID with at least two pre-claim (unleaked) pieces. CounterFact (10,000 Pythia-split triplets, e.g. Hinton-BBC) and ConflictQA (Llama 2 7B memory answers, e.g. George Rankin lawyer) are recast to the same claim-evidence format. See [[wiki/09-annotation-guidelines-labels|Annotation Guidelines and Label Mappings for DRUID/DRUID+]].

### Q10. What does attention-head pruning show, and what key statistics and tuning details accompany it?
> [!tip]- Answer
> Pruning Pythia attention heads has largely the same effect on the claim-verification recasting as on the original Ortu et al. sentence-completion task, showing interpretability transfers. Claim-evidence similarity is Jaccard J(C,E)=|W(C)∩W(E)|/|W(C)∪W(E)| over lowercased word sets, and Table 10 shows CounterFact has short evidence, high Jaccard (0.89) and perplexity while DRUID has long claims/evidence (~89/745 chars) with more hedging. Prompts were tuned on 390 DRUID samples over ~21 0/2/3-shot variants with balanced MAE, selecting 3-shot True/False/None prompts. See [[wiki/10-attention-manipulation-results|Attention Manipulation Results on |W|]].

### Q11. Which prompt wins per dataset-model pair in averaged ACU, and what are the extremes?
> [!tip]- Answer
> Table 11 averages ACU across stances and favours 3-shot everywhere except Pythia on CounterFact (−0.05 3-shot versus 0.32 0-shot), the only 0-shot win and only negative average. Llama on DRUID is highest at 0.84 3-shot versus 0.34 0-shot, the largest gap (0.50), while Pythia on DRUID scores 0.25 versus 0.15. Llama also leads on CounterFact (0.74 vs 0.57) and ConflictQA (0.71 vs 0.56). Tables 12–13 give the corresponding True/False/None claim-only and claim-plus-evidence templates. See [[wiki/11-acu-per-dataset-model-prompt|ACU per Dataset, Model, and Prompt]].

### Q12. What do the cherry- and lemon-picked CounterFact and ConflictQA ACU samples illustrate?
> [!tip]- Answer
> High-ACU cases show large desirable shifts, e.g. Danish Outdoor Council refutes (ACU Llama 1.51, P(False) 0.69→0.84) and Highway screenwriter supports (ACU 1.94, P(True) 0.55→0.90). Low or negative cases show repulsion or stagnation, e.g. Honda SFX refutes (−0.73 both models) and Domašov supports (ACU Llama −0.53). Table 14 itself contributes only its caption about claim-plus-evidence prompts with Claimant lines omitted for synthetic sets, not verbatim wording. See [[wiki/12-evaluation-prompts|Evaluation Prompts and ACU Sample Tables (Tables 14–17)]].

### Q13. What do the DRUID cherry- and lemon-picked samples and Figure 6 show about model differences?
> [!tip]- Answer
> The Vandana Tiwari refutes sample gives ACU Llama 2.04 (P(False) 0.42→0.78) but ACU Pythia −0.12, while the toothpaste refutes sample gives ACU Llama 1.16 versus Pythia −0.75 and the CO2 supports sample is negative for both (−1.09/−0.86). Figure 6 plots Equation-2 ACU (range 3 to −3) for sufficient evidence (6a/6b) and DRUID insufficient evidence (6c/6d), with values under the red line marking repulsion. The co-present prediction table shows large synthetic shifts (e.g. CounterFact Llama True +7,184) versus smaller DRUID shifts. See [[wiki/13-acu-sample-examples|Lemon-picked ACU Sample Examples (Table 18)]].

### Q14. How do prediction shifts and memory conflict differ by stance in Table 21?
> [!tip]- Answer
> Table 21 reports ΔPM per label with arrows for desirable direction, ΔND desirable-minus-undesirable switches, and memory-conflict share excluding None. ConflictQA supports shows the largest ACUs (Llama 1.65, Pythia 1.75) versus refutes (−0.22/−0.66), while CounterFact Llama gives 0.40 refutes and 1.10 supports. DRUID Llama refutes gives ACU 1.28 (ΔPM False +0.35) but DRUID Pythia refutes only 0.03, with insufficient stances generally lower. See [[wiki/14-model-predictions-memory-conflict|Model Predictions for Claim Verification by Evidence Stance (Table 21)]].

### Q15. What correlation values appear in the 3-shot versus 0-shot heatmap panels?
> [!tip]- Answer
> The panels list rows such as Fact-check source (3-shot 0.5,−0.4,−0.3,−0.3; 0-shot 0.5,0.2,−0.0,−0.1), Jaccard (3-shot 0.2,−0.3,−0.2,−0.1; 0-shot 0.2,0.2,0.1,0.1), and Claim/Evidence length with sign flips between prompts. P(False|C), P(None|C), and P(True|C) rows also shift between 3-shot and 0-shot, with colour ticks at 0.6–0.0. Axes and legends are garbled OCR with no prose conclusion, and panels (c)/(d) data are absent. See [[wiki/15-shot-setup-similarity-appendix|(a) 3-shot (b) 0-shot Claim-evidence similarity]].

### Q16. What does Figure 7 report for Llama and what limits its interpretation?
> [!tip]- Answer
> Figure 7 reports Spearman correlations between ACU and sample features for Llama under tuned 3-shot versus 0-shot, including DRUID insufficient evidence, with p<0.05 values bolded. Panels (a)/(b) use refutes/supports columns across CounterFact/ConflictQA/DRUID while (c)/(d) split insufficient/sufficient evidence with garbled headers. Feature groups span similarity, readability/length/perplexity, entity overlap, external-source, hedging, source/timing, posteriors, and memory conflict, but exact column-to-value alignment is unrecoverable from extraction. See [[wiki/16-correlations-acu-part1|Figure 7: Spearman Correlations Between ACU and Sample Features (Part 1)]].

### Q17. Given that the Pythia correlation figure is garbled and yields no usable coefficients, should RAG evaluators replace singleton-characteristic checks with source-aware, DRUID-style evaluation?
> [!tip]- Answer
> Yes: with no recoverable Pythia coefficients and only captions plus annotation-interface fragments remaining, singleton properties cannot be trusted to predict failure. Evaluators should prioritise real retrieved DRUID-style tests and source aggregates such as fact-check/gold origin that raised faithfulness to refuting evidence. This avoids overgeneralising from synthetic repulsion and perplexity artefacts. See [[wiki/17-correlations-acu-part2|Figure 8: Spearman Correlations Between ACU and Sample Features (Part 2)]].
