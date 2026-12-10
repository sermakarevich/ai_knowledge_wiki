---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Interpretable weight-space programming builds transparent transformers and brain encoding models

### Q1. What is interpretable weight-space programming (iWSP) in one sentence, and what are the two parts of its interpretability audit?

> [!tip]- Answer
> iWSP has an LLM agent iteratively hand-write model weights and features directly in code without backpropagation, guided by a fixed evaluator's performance metric, to produce compact interpretable transformers and brain-encoding models. The audit has two parts: an LLM judge checks every saved model for training, rule violations, and uninterpretable edits, and a bottleneck test has a fresh agent session rebuild the best model from a ≤200-word description alone. See [[wiki/01-iwsp-overview|Interpretable weight-space programming builds transparent transformers]].

### Q2. What does the iWSP harness forbid, and how does the brain-encoding setup score an agent-written feature map?

> [!tip]- Answer
> The harness forbids any training: no gradient descent, optimizer steps, fitting loops, or backprop, and no pretrained weights — the agent must set weights directly in closed form over 30–50 iterations in a 3-layer width-64 GPT-style transformer. In brain encoding the agent writes features f(x) while a fixed evaluator fits ridge regression W to predict responses y, scoring Pearson correlation of ŷ = Wf(x) on a visible set with fewer than 10,000 features required. See [[wiki/02-benchmark-evaluation|Benchmark evaluation: iWSP on algorithmic, NLP, and brain-encoding setups]].

### Q3. How do iWSP results differ between algorithmic and NLP tasks, and what do the GCD and sentiment models concretely look like?

> [!tip]- Answer
> iWSP-written models reach 100% hidden accuracy on all 13 algorithmic tasks but only partial visible accuracy on NLP tasks (TREC 87, sentiment 72, paraphrase 66, inference 58), with paraphrase staying below baseline. GCD is implemented as the subtractive Euclidean algorithm in one block of three ReLU units repeated 1,000 times, while the best sentiment model uses a shift register of attention heads feeding 1,515 hand-written word-pattern neurons, a negation-flipping attention layer, and a final summation layer. See [[wiki/03-accuracy-results|Accuracy Results: Visible Accuracy, Parity, and Algorithmic vs NLP Models]].

### Q4. What did the 600-iteration LAION-fMRI vision search recover, and how well did the final program generalize?

> [!tip]- Answer
> Over 600 search iterations the agent recovered a classical V1 front end of multi-scale oriented Gabors plus divisive normalization, building it into an 865-line program of 14 explicit computations yielding 9,996 features. Fresh sessions rebuilt from a 185-word summary reached 0.451 pooled correlation versus 0.488 original, and on unseen NSD data iWSP beat all 7 interpretable baselines in all four subjects (early 0.443 vs 0.400, ventral 0.317 vs 0.256). See [[wiki/04-vision-encoding-v1|Vision encoding from classical V1 filtering (iWSP)]].

### Q5. How do feature attributions shift from V1 to category-selective areas, and what confound did iWSP expose in story-listening fMRI?

> [!tip]- Answer
> Gabor energy falls from about 38% in V1 to 15% in PPA while contour curvature rises from ≤5% in V1–hV4 to 15% in FFA and channel correlations rise from ~3% to ~10%, with surface geometry uniquely explaining variance in every area. In story-listening fMRI (subject UTS03) performance jumped from 0.067 to 0.104 by adding word-position features that track a scan-edge timing signal at 0.97 correlation, beating the GPT-2 XL baseline of 0.079 with position alone. See [[wiki/05-visual-cortex-analysis|Visual cortex feature profiles and story-listening scan confound]].

### Q6. What interpretable acoustic features did iWSP discover for auditory ECoG, and how do they relate to Whisper?

> [!tip]- Answer
> The final 3,852-feature model combines compression and adaptation, spectro-temporal modulation filters, slow context over previous seconds, and wavelet scattering, rising from 0.039 to 0.074 hidden correlation versus 0.082 for Whisper alone. Variance decomposition shows 6% only-iWSP, 69% shared, and 25% only-Whisper, and combining both in one ridge regression raises hidden correlation from 0.070 to 0.075 with 126 of 166 electrodes improving. See [[wiki/06-auditory-language-features|Auditory encoding features: modulation, scattering, and Whisper-complementary variance]].

### Q7. What is iWSP's core advance, and which three limitations qualify it?

> [!tip]- Answer
> The core advance is replacing train-then-explain with an agent that hand-writes and revises model weights from measured performance, producing models that are simultaneously predictive and interpretable. Limitations: agents only recombine known shallow motifs rather than inventing new principles, searches are slow and costly over hundreds of candidates, and the neuroscience evidence is observational with few subjects and no causal interventions. See [[wiki/07-discussion|Discussion: main advance, limitations, and future work]].

### Q8. Which language-neuroscience and interpretability references anchor entries [20]–[27] of the paper?

> [!tip]- Answer
> Entry [20] is Huth et al. (2016) on natural speech revealing semantic maps tiling human cortex, and entry [21] is Infini-gram scaling unbounded n-gram models to a trillion tokens. Entries [23]–[26] cover concept-bottleneck models and interpretable-LM works including the generalized induction head and concept-bottleneck LLMs, while entry [27] cites crafting interpretable embeddings by asking LLMs questions. See [[wiki/08-references-language-neuro|References: language-neuroscience literature (Huth lineage)]].

### Q9. What do references [45]–[67] cover across weight-space learning, circuits, benchmarks, and brain encoding?

> [!tip]- Answer
> References [45]–[51] cover hypernetworks and weight-space learning including the Chauhan review, HyperNEAT-style hypercube encoding, and a November 2026 weight-space programming blog post. References [52]–[56] cover transformer circuits and steering (Elhage framework, indirect-object circuit, activation engineering, ROME editing), [57]–[61] list small arithmetic and classic NLP benchmark sources, and [63]–[67] cover brain-encoding background from Kay 2008 to Heeger 1992 normalization. See [[wiki/09-references-ml-theory|References on ML theory and optimization ([45]–[67])]].

### Q10. What literature do references [68]–[116] span, and which three entries anchor the vision side?

> [!tip]- Answer
> References [68]–[116] on pages 15–16 list vision/scene, fMRI dataset, deep-vision, language-brain, audio, and mechanistic-interpretability sources with no methods or results of their own. The vision anchors are Oliva and Torralba (2001) on the spatial envelope, Portilla and Simoncelli (2000) on parametric texture models, and the LAION-fMRI densely sampled 7T dataset abstract from VSS 2026. See [[wiki/10-references-vision|References — Vision and Scene Literature (Oliva lineage)]].

### Q11. What do references [117]–[133] cover, and what do Tables A1–A2 report about tasks and audits?

> [!tip]- Answer
> References [117]–[133] cover circuit explainers, brain regions, reward hacking, toy superposition models, and vision models, followed by Appendix A.1 with 17 task definitions and the audit/hidden-accuracy table. Table A1 defines exact formats such as five-digit addition `12345+67890= → 080235`, and Table A2 audits ~1,340 iterations per model family with median smallest 100%-visible-accuracy models of 166 parameters for Opus versus 41,600 for Sonnet and 100,000 for Haiku. See [[wiki/11-references-interpretability|Interpretability references and appendix task tables]].

### Q12. What does the ≤200-word rebuild test show for the 17 best Opus 5.5 models?

> [!tip]- Answer
> Each of the 17 best models is described in at most 200 words and rebuilt twice from that description plus a no-description control, with all 13 algorithmic originals, rebuilds, and controls reaching 100% hidden accuracy. Rebuilt algorithmic models carry 1.74× the original's parameters versus 2,043× for the control, and on NLP tasks rebuilds' error correlation with the original exceeds the control's by 0.22. See [[wiki/12-robustness-paraphrase|Rebuilt models from 200-word descriptions (robustness check)]].

### Q13. How is the 865-line iWSP vision model organized, and how is per-area attribution computed exactly?

> [!tip]- Answer
> The program has no learned weights and cascades a shared V1-like frontend (power-law compression, luminance plus two color-opponent channels, multi-scale Gabors, quadrature energy, divisive normalization) into five mid-level modules and foveated-grid pooling yielding 9,996 features. Attribution fits ridge once on all features and splits each voxel's prediction correlation exactly as corr(ŷ,y) = Σ_c cov(ŷ_c,y)/(σ_ŷσ_y), normalized to 100% shares per area, with unique variance measured by refitting without one computation. See [[wiki/13-model-cascade|The iWSP Model Cascades a V1-like Frontend into Five Mid-Level Modules]].

### Q14. How was the combined baseline built, and what did area-mean readouts and gradient-synthesized images show?

> [!tip]- Answer
> The combined baseline concatenates seven baselines' features (18,386 total), each centered and rescaled to equal RMS norm before one shared ridge fit, and iWSP still exceeds the strongest single baseline per NSD subject by up to 0.054 early and 0.064 ventrally. Area-mean readouts predict held-out shared-image responses at 0.82 in hV4, 0.53 in FFA, and 0.70 in PPA, while gradient-synthesized images reach 6.5–10.3 standard deviations above natural-image predictions, making them extrapolations rather than tested responses. See [[wiki/14-datasets-laion-nsd|LAION-fMRI and NSD baselines, area readouts, and text rebuild]].

### Q15. How faithful are text-bottleneck rebuilds across vision-search checkpoints, and how do they compare with AlexNet baselines?

> [!tip]- Answer
> Across eight checkpoints (iterations 1–600), two rebuilds per model from ≤200-word descriptions keep 96% of original performance on average and no rebuild reaches its original, though every rebuild beats normalized Gabor features. Each original agrees with its own rebuilds at 0.895 versus 0.753 off-diagonal and 0.679 for baselines, with every rebuilt checkpoint agreeing more with all seven search originals than with any baseline including AlexNet conv2. See [[wiki/15-baseline-comparisons|Baseline comparisons against AlexNet conv-layer features]].

### Q16. What does Table A6 show about the iteration-239 performance jump in story-listening fMRI?

> [!tip]- Answer
> The visible-set jump at iteration 239 (0.067 to 0.104) persists on hidden stories but shrinks when the 30 edge TRs of each scan are removed, with the final model 242 falling from 0.048 to 0.026 hidden correlation, showing the gain comes largely from scan-timing edge signal rather than language content. Earlier models such as GPT-2 XL show almost no edge effect (0.046 vs 0.047), and Figure A8 confirms the timing signal across all three subjects with first-five-TR curves correlating at 0.98 or higher. See [[wiki/16-ablation-performance|Ablation: performance jump due to scan-timing features]].

### Q17. How well do language-fMRI models rebuild from text, and how redundant are the audio ECoG feature families?

> [!tip]- Answer
> Eight language models (iterations 1–242) rebuild at 87% of hidden performance on average from ≤200-word descriptions, hardest at iteration 192 (75%) where long hand-made word lists cannot fit in the description, with diagonal original–rebuild prediction correlation 0.78 versus 0.55 off-diagonal. Audio ECoG features are highly redundant: after pruning 3,852 to 3,392 features the full model explains 1.58% variance with family shares summing to 13%, so 87% of explained variance is shared across families. See [[wiki/17-iteration-progress|Iteration progress: models 76–242 and rebuild test (Fig. A9–A10)]].

### Q18. Do ECoG features designed on one patient transfer to others, and how faithfully does a 197-word description rebuild them?

> [!tip]- Answer
> Early-design features transfer across all five additional patients (tracking the design patient at 0.80–0.94 correlation) but refinements after iteration 170 overfit, adding 0.004 on the design patient versus −0.002 to 0.001 elsewhere, while modulation filters hold positive unique variance on every patient. Five fresh-session rebuilds from a 197-word description stay within 0.003 of the original's hidden-session performance across six patients and correlate with the original at 0.63 versus 0.50 for no-description controls. See [[wiki/18-generalization-patients|Generalization to Five More Patients and Rebuild from Description]].

### Q19. Evaluation: A lab considering replicating iWSP asks whether the ~$17,500 price tag is justified — what should you recommend and what must they verify first?

> [!tip]- Answer
> Recommend a staged pilot rather than a full replication: most of the $17,500 went to exploratory and brain-encoding searches (about $4,500 visual exploratory, $3,000 story-listening plus $6,000 exploratory, $1,540 ECoG) while core algorithmic/NLP runs cost only $449/$102/$71 per 34-run set. First verify they can afford hundreds of iterations per search, have access to frontier agents that compress well (Opus medians of 166 parameters versus 100,000 for Haiku), and truly need hand-readable weights rather than cheaper post-hoc explanations. See [[wiki/19-experiment-cost|Experiment Cost at API List Price]].
