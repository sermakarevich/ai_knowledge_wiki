> [[index|Wiki]] | [[summary|Summary]]

# Interpretable weight-space programming builds transparent transformers and brain encoding models — Digest

## 1. [[wiki/01-iwsp-overview|Interpretable weight-space programming builds transparent transformers]]

**In one sentence:** Interpretable weight-space programming (iWSP) has an LLM agent iteratively hand-write model weights and features directly in code without backpropagation, guided by a fixed evaluator's performance metric, to produce compact interpretable transformers and brain encoding models that are audited by an LLM judge and a rebuild-from-description test.

- iWSP disallows any gradient-based training: the agent must draw on prior knowledge and reason over previous trials to hypothesize, "hand-craft", and refine human-interpretable computations, mirroring a human scientist's workflow.
- The loop is: LLM agent reads a task prompt and writes a model whose weights are set directly in code, then a fixed evaluator compares output with target y and returns a performance metric that guides the next revision.
- Each weight change is generally guided by prior knowledge and accompanied by a written explanation plus the resulting change in performance; LLM audits confirm the interpretability of the hand-crafted models.
- The paper validates iWSP first on canonical benchmarks such as arithmetic and sentiment classification, finding agents can craft compact, accurate networks directly.
- Applied to neural encoding across vision, language, and audition: in visual cortex iWSP outpredicts existing interpretable baselines, uncovers distinct computations across early/higher visual areas, and generalizes to unseen data.
- In language fMRI iWSP surfaces a confound in the data, and in auditory ECoG it systematically discovers interpretable acoustic features that predict neural activity.
- Interpretability audit has two parts: an LLM judge audits every saved model for training, rule violations, and uninterpretable edits; and a bottleneck test where an agent describes the best model in at most 200 words and a fresh agent session rebuilds it from that text alone.
- For algorithmic/NLP tasks original and rebuilt models achieve very similar performance (2 rebuilds per task, Fig. 1c); the joint claim is that iWSP aligns high predictive performance with human-interpretable scientific discovery.

## 2. [[wiki/02-benchmark-evaluation|Benchmark evaluation: iWSP on algorithmic, NLP, and brain-encoding setups]]

**In one sentence:** iWSP is evaluated by having frontier agents hand-write transformer weights without training — solving 13 algorithmic tasks and 3 of 4 NLP tasks — and by having agents write brain-encoding feature maps scored with fixed ridge regression, with interpretability enforced by audits and rebuild tests.

- iWSP solves 13 algorithmic tasks (e.g. multiplication, sorting, edit distance, date normalization) and reaches respectable performance on 3 of 4 NLP tasks (TREC, SST-2, MRPC, SNLI), failing on paraphrase (MRPC).
- All 26 Opus runs on algorithmic tasks reach 100% accuracy on both the visible set (200 examples) and the hidden set (2,000 new examples / official test split for NLP).
- Algorithmic runs compress from ~3,400 to ~200 parameters after hitting ~99% visible accuracy within the first tenth of iterations; the smallest 100%-accurate model has median 166 parameters, 29× smaller than the first 100%-accurate model.
- Larger agents compress better at equal accuracy: smallest 100%-accurate algorithmic model median is 166 parameters for Opus 5.5, 41,600 for Sonnet 5.5, 100,000 for Haiku 5.5.
- Training is forbidden (no gradient descent, optimizer, fitting loop, or backprop; no pretrained weights); the agent writes weights directly in closed form over 30–50 iterations in a 3-layer width-64 GPT-style transformer starting from one Python file plus instructions.
- Interpretability is enforced by a separate auditing agent per saved model plus a rerun check (weight-writing code must leave weights unchanged on altered task data) and a rebuild test (fresh session rebuilds from a ≤200-word Opus 5.5 description).
- Brain-encoding setup: the agent writes features f(x); a fixed evaluator fits ridge regression W to predict responses y, scoring Pearson correlation of ŷ = Wf(x) on a visible set, with <10,000 features required and no reading of brain responses.
- Total paper experiment cost is about $17,500 at API list prices including estimated exploratory runs.

## 3. [[wiki/03-accuracy-results|Accuracy Results: Visible Accuracy, Parity, and Algorithmic vs NLP Models]]

**In one sentence:** iWSP-written models reach 100% hidden accuracy on algorithmic tasks (translating known algorithms into weights) but only crude, weaker approximations on NLP tasks, with all claims verified by a 200-word-description rebuild check.

- Visible accuracy on NLP tasks is partial: TREC 87, Sentiment 72, Paraphrase 66, Inference 58 (per Figure 2a axis labels).
- Hidden accuracy reaches 100% on algorithmic tasks (Addition, Sorting, Boolean circuit, Digit counting, Decimal to binary, Multiplication, GCD, Linear interpolation, Edit distance, Date normalization, Smallest prime factor) but not on NLP tasks, where paraphrase stays below its baseline.
- Search improves over iterations: algorithmic runs reach 100% visible accuracy early and then find more compact models, while NLP runs taper off; thin lines track each run's best-so-far, thick lines average each group.
- Model-finding ability depends on the LLM: Claude Opus 5.5 finds far smaller models reaching 100% visible accuracy than Sonnet 5.5 or Haiku 5.5 (markers are geometric means over 2 runs, dashed lines are medians).
- GCD is implemented as the subtractive Euclidean algorithm: replacing (A, B) with (|A−B|, min(A,B)) preserves the GCD until (g, 0), built as one block of three ReLU units repeated 1,000 times.
- The best sentiment model has three stages: a shift register of attention heads feeding one neuron per each of 1,515 hand-written word patterns, a second attention layer that flips positive evidence after a negator within 15 characters, and a final summation layer.
- Vetting via the text bottleneck check: all 13 rebuilt models (2 seeds each) reach 100% hidden accuracy on algorithmic tasks, while rebuilt NLP models lose about 1.4 points of hidden accuracy on average.

## 4. [[wiki/04-vision-encoding-v1|Vision encoding from classical V1 filtering (iWSP)]]

**In one sentence:** Over 600 search iterations on LAION-fMRI, iWSP recovers a classical V1 front end (multi-scale oriented Gabors plus divisive normalization) and builds it into an 865-line, 14-computation program yielding 9,996 features that generalizes to NSD and held-out subjects.

- Across 600 search iterations on LAION-fMRI, performance steadily increases (Fig. 3b), with most gain in the first nine iterations as agents recover multi-scale oriented Gabor filters and divisive normalization on luminance and color-opponent channels.
- The final program is 865 lines producing 9,996 features from 14 explicit computations (Sec. A.2), five shown in Fig. 3d: (1) Gabor energy, (2) color contrast, (3) surface geometry, (4) contour curvature, (5) channel correlations.
- Fresh sessions given only a 185-word summary rebuild models reaching 0.451 pooled correlation (versus 0.488), matching the original's predictions more closely than AlexNet conv2; rebuilds across eight search checkpoints retain 96% of original performance on average (Fig. A5; Sec. A.2).
- On unseen NSD data, iWSP beats all 7 interpretable baselines in all four subjects: early 0.443 versus 0.400 for the best baseline, ventral 0.317 versus 0.256, and beats a single ridge fit jointly to all seven baselines (0.283 in ventral).
- Compared with pretrained AlexNet, iWSP matches black-box accuracy in early visual cortex while trailing in ventral visual cortex (0.391).
- Search repeated on three LAION-fMRI subjects replicates every comparison on the two held-out subjects and hidden images: early 0.518 versus 0.472, ventral 0.409 versus 0.309, with identical accuracy on hidden and visible images in the visible subjects (Sec. A.2).
- Attribution is exact: because ridge regression sums over features, each computation's covariance with the measured response gives its exact percentage share of a voxel's test correlation, summing to 100% in every area (Sec. A.2); shares shift systematically across the hierarchy although search optimizes a single pooled score without anatomical labels.

## 5. [[wiki/05-visual-cortex-analysis|Visual cortex feature profiles and story-listening scan confound]]

**In one sentence:** Early visual areas rely on Gabor energy while category-selective areas shift toward contour curvature, channel correlations and surface geometry, and a separate story-listening fMRI run shows iWSP exposing a scan-edge timing confound that position features alone can predict.

- A feature labeled "7" falls from 38% in V1 to 15% in PPA, while local-mean Gabor energy drops from about 10% in V1–V3 to under 3% in FFA and PPA.
- The final V1 ridge regression relies more on later-added surface geometry than on the initial Gabor stage, per the chunk text.
- Contour curvature rises from 5% or less in V1–hV4 to 15% in FFA, and channel correlations rise from about 3% in V1–hV4 to about 10% in FFA and PPA.
- Color contrast peaks in hV4 and FFA, while correlated computations share 88% to 96% of the model's squared correlation.
- Leave-one-computation-out refits (Table A4, all five subjects): local-mean Gabor energy uniquely explains 1.4% to 2.0% in V1–V3 and none in FFA/PPA; surface geometry uniquely explains 0.7% to 1.5% in every area; channel correlations uniquely explain 4.9% in FFA and 1.2% in PPA versus none in V1–V3.
- In story-listening fMRI (subject UTS03, 84 scans, 157–521 volumes at 1 volume per 2 s, 95,556 voxels), iWSP performance jumps from 0.067 to 0.104 in one step by adding word-position rather than semantic features.
- Position features alone reach about 0.090, above the GPT-2 XL baseline of 0.079, and track the scan-edge timing signal at 0.97 correlation when fit on half the scans and tested on the other half.

## 6. [[wiki/06-auditory-language-features|Auditory encoding features: modulation, scattering, and Whisper-complementary variance]]

**In one sentence:** Hand-built interpretable acoustic features (compression/adaptation, spectro-temporal modulation filters, slow context, wavelet scattering) slightly underperform Whisper alone on ECoG prediction but capture unique brain-response variance that significantly improves a combined model.

- Search ran 902 iterations (plateauing after ~500), switching partway to optimize the 125 surface-grid electrodes while still evaluating all 166 electrodes on the hidden set.
- On the hidden set (grid electrodes), iWSP rises from 0.039 with a plain gammatone cochleagram to 0.074, below Whisper at 0.082; over all 166 electrodes it reaches 0.065 versus 0.070 for Whisper and leads on 77 electrodes.
- The final model holds 3,852 features built from interpretable kernels: compression and adaptation, spectro-temporal modulation filters, slow context over previous seconds, and wavelet scattering.
- Concrete kernels include smoothing over the past 2 s, past 5 s and next 2 s, Gabors at 2, 4, 6 and 10 Hz, and a 2-D time-by-channel Gabor.
- Variance decomposition (mean signed squared correlation over 166 electrodes): 6% only iWSP, 69% shared, 25% only Whisper.
- Combining iWSP and Whisper in one ridge regression raises hidden-set correlation from 0.070 to 0.075 (gain 0.0052, 95% bootstrap interval 0.0039 to 0.0064); 126 of 166 electrodes improve and 40 get worse.
- Feature attribution is highly overlapping: on the visible set 87% of explained variance cannot be assigned to one family; cochleagram with slow context plus modulation filters carry the most unique variance, and spectral flatness alone reaches 29% of the full model.

## 7. [[wiki/07-discussion|Discussion: main advance, limitations, and future work]]

**In one sentence:** iWSP's advance is building models that are simultaneously predictive and interpretable by having an agent hand-write and revise weights from measured performance, but current agents only recombine known shallow motifs, searches are slow and observational, and future work points to explaining black boxes, expert-in-the-loop adaptation, and dataset auditing.

- The core advance is replacing train-then-explain with an agent that writes a model by hand and revises it based on measured performance.
- Applied across domains, iWSP produces readable transformers for algorithmic tasks and fairly accurate encoding models of brain responses to different modalities.
- iWSP materializes explicit hypotheses as readable, testable, revisable model weights, aligning scientific explanation with data-driven predictive power.
- In neuroscience it enables a grounded, prior-based search for stimulus features driving brain activity, versus manual multi-experiment search or opaque large data-driven searches.
- An ancillary benefit is exposing dataset confounds for future discovery, e.g. the start/end-of-scan signal in the language dataset (Sec. 4.2), likened to the pneumonia-risk GAM where asthma predicted lower mortality due to more aggressive care (ref. 121).
- Limitation: agents do not invent new computational principles; they combine known motifs (textbook algorithms in Sec. 3; Gabor filters, divisive normalization, modulation filters in Secs. 4.1 and 4.3).
- Limitation: models use shallow motifs (parallel banks of one- or two-stage computations into a linear readout; few rule-based transformer stages), so iWSP matches pretrained nets in early visual cortex but trails in ventral visual cortex, harder language tasks, and speech ECoG; programming deep hierarchies without backprop remains open.
- Limitations at method level: reliance on faithful agent explanations of weight edits (supported by audits and text-bottleneck rebuilds in Secs. 3, 4.1–4.3 but needing continued vetting), slow costly search (hundreds of candidates, large token budget), and observational neuroscience (few subjects, within-population generalization, no causal interventions — e.g. area attributions from one 865-line visual-cortex model).

## 8. [[wiki/08-references-language-neuro|References: language-neuroscience literature (Huth lineage)]]

**In one sentence:** This chunk is a references block listing entries [20]–[44], spanning language-neuroscience mapping, concept-bottleneck interpretability, LLM-driven discovery, and compiled-transformer methods.

- Entry [20] cites Huth, De Heer, Griffiths, Theunissen, and Gallant (2016) on natural speech revealing semantic maps tiling human cerebral cortex, Nature 532(7600):453–458.
- Entry [21] cites Liu, Min, Zettlemoyer, Choi, and Hajishirzi (2024) on Infini-gram scaling unbounded n-gram language models to a trillion tokens, arXiv:2401.17377.
- Entry [22] cites Singh, Askari, Caruana, and Gao (2023) on augmenting interpretable models with large language models during training, Nature Communications 14(1):7913.
- Entry [23] cites Koh, Nguyen, Tang, Mussmann, Pierson, Kim, and Liang (2020) on concept bottleneck models, ICML pages 5338–5348 (PMLR).
- Entries [24]–[26] cite interpretable-LM works: Kim et al. (2024) on the generalized induction head (arXiv:2411.00066), Sun et al. (2024) on concept bottleneck LLMs (arXiv:2412.07992), and Guide Labs Team et al. (2026) on scaling inherently interpretable language models (arXiv:2608.07594).
- Entry [27] cites Benara, Singh, Morris, Antonello, Stoica, Huth, and Gao (2024) on crafting interpretable embeddings by asking LLMs questions, arXiv:2405.16714.
- Entries [31]–[41] cite LLM/automated-discovery works, including FunSearch-type program search (2023), AlphaEvolve (2025), agentic interpretability tools (2026), AI-discovered cognitive models (2026), AI Scientist, AI co-scientist, virtual lab nanobody design, and autonomous LLM-driven research papers.
- Entries [42]–[44] cite transformer-analysis and weight-construction methods: "Thinking like transformers" (2021), Tracr compiled transformers (NeurIPS 2023, pages 37876–37899), and Hypernetworks (2016, arXiv:1609.09106).

## 9. [[wiki/09-references-ml-theory|References on ML theory and optimization ([45]–[67])]]

**In one sentence:** This chunk lists references [45]–[67] covering hypernetworks and weight-space learning, transformer circuits and model editing, small arithmetic and NLP benchmarks, and brain-encoding background.

- References [45]–[51] cover hypernetworks and weight-space learning, including Chauhan et al. 2024 review, Stanley et al. 2009 hypercube encoding, and Han et al. 2026 survey of weight space learning.
- References [47]–[49] cover generative models of weights: Schürholt et al. 2022 sampling unseen weights (NeurIPS 2022, pp. 27906–27920), Peebles et al. 2022 learning from checkpoints, and Knyazev et al. 2021 parameter prediction for unseen architectures.
- Reference [51] is a November 2026 blog post by Takehi et al., "Sparks of Weight-Space Programming: LLMs can natively read & write neural network weights."
- References [52]–[56] cover transformer circuits and steering/editing: Elhage et al. 2021 mathematical framework, Wang et al. 2022 indirect-object circuit in GPT-2 small, Turner et al. 2023 activation engineering, Li et al. 2023 inference-time intervention, and Meng et al. 2022 locating/editing factual knowledge.
- Reference [57] is the AdderBoard community challenge for building the smallest transformers that perform integer addition.
- References [58]–[61] list classic NLP benchmark sources: Li and Roth 2002 question classifiers, Socher et al. 2013 sentiment treebank (EMNLP, pp. 1631–1642), Dolan et al. 2004 paraphrase corpora (COLING, p. 350), and Bowman et al. 2015 natural language inference corpus (EMNLP, pp. 632–642).
- References [63]–[67] cover brain-encoding background: Khaligh-Razavi and Kriegeskorte 2014 on supervised models explaining IT cortex, Schrimpf et al. 2018 Brain-Score, Chen and Bonner 2025 universal dimensions, Kay et al. 2008 natural-image identification from brain activity (Nature 452(7185):352–355), and Heeger 1992 normalization in cat striate cortex.

## 10. [[wiki/10-references-vision|References — Vision and Scene Literature (Oliva lineage)]]

**In one sentence:** This chunk is the paper's references [68]–[116] on pages 15–16, listing the vision/scene, texture, fMRI dataset, deep-vision, language-brain, audio, interpretability, and mechanistic-interpretability sources cited by the paper.

- Reference [68] is Oliva and Torralba (2001), "Modeling the shape of the scene: A holistic representation of the spatial envelope," International Journal of Computer Vision, 42(3):145–175.
- Reference [69] is Portilla and Simoncelli (2000), "A parametric texture model based on joint statistics of complex wavelet coefficients," International Journal of Computer Vision, 40(1):49–70.
- Reference [70] is Zerbe, Roth, Mell, Herholz, Knapen, and Hebart, "LAION-fMRI: A densely sampled 7T-fMRI dataset providing broad coverage of natural image diversity," Talk 25.11, Scene Perception Talk Session, Vision Sciences Society Annual Meeting, May 2026 (VSS abstract).
- Reference [71] is Krizhevsky, Sutskever, and Hinton (2012), "Imagenet classification with deep convolutional neural networks," Advances in Neural Information Processing Systems, volume 25.
- References [72]–[86] list language-neuroscience and speech/audio sources cited alongside the vision block, including Schrimpf et al. (2021, PNAS 118(45):e2105646118), Mitchell et al. (2008, Science 320(5880):1191–1195), Tang et al. (2023, Nature Neuroscience 26(5):858–866), Chi et al. (2005, JASA 118(2):887–906), and Andén and Mallat (2013) on the deep scattering spectrum.
- References [87]–[116] list interpretability and mechanistic-interpretability sources, including Ribeiro et al. (2016, KDD), Lundberg and Lee (2017, NeurIPS pp. 4768–4777), Selvaraju et al. (2017, Grad-CAM), Geva et al. (2021, EMNLP pp. 5484–5495), Olsson et al. (2022, induction heads), and Singh et al. (2023, arXiv:2305.09863).
- No methods, results, numbers, or claims beyond bibliographic details appear in this chunk; it is purely a reference list spanning pages 15–16.

## 11. [[wiki/11-references-interpretability|Interpretability references and appendix task tables]]

**In one sentence:** This chunk lists references [117]–[133] on circuit explainers, brain regions, reward hacking, superposition, interactive ML and vision models, then gives Appendix A.1 with the 17-task definitions, the audit/hidden-accuracy table, and the NLP accuracy figure.

- Reference [117] is Khan et al. 2026, "Can language model agents be helpful circuit explainers in mechanistic interpretability?"
- References [122]–[123] cover reward hacking: Skalse et al. 2022 defining and characterizing reward hacking, and Bergen et al. 2026 on monitoring reward hacking with internal representations during LLM evaluations.
- References [124]–[125] cover toy models: Elhage et al. 2022 "Toy models of superposition" and Chughtai et al. 2023 on reverse-engineering how networks learn group operations.
- Table A1 defines 17 tasks (7 easier algorithmic, 7 harder algorithmic, 4 NLP) with exact input-output formats, e.g. addition-five-digits `12345+67890= → 080235` and multiplication-five-digits `12345*67890= → 0838102050`.
- Table A2 audits 1,334 Opus, 1,341 Sonnet and 1,338 Haiku iterations over 34 runs: weights independent of task data are 1,303 Opus, 1,042 Sonnet, 1,311 Haiku; weights depend on labels 0/50/0; inputs-only 0/34/0; could not be checked 31/215/27.
- At 100% visible accuracy, 26 of 26 Opus, 26 of 26 Sonnet and 25 of 26 algorithmic runs succeed; at 100% hidden accuracy, 26 of 26 Opus, 25 of 26 Sonnet and 25 of 26 Haiku succeed.
- Median smallest model at 100% visible accuracy is 166 parameters (Opus), 41,600 (Sonnet), 100,000 (Haiku); TREC hidden accuracy is 87.3% Opus, 86.6% Sonnet, 71.1% Haiku.

## 12. [[wiki/12-robustness-paraphrase|Rebuilt models from 200-word descriptions (robustness check)]]

**In one sentence:** Rebuilding each of 17 best Opus 5.5 models twice from a ≤200-word description reproduces hidden accuracy exactly on algorithmic tasks and closely reproduces per-example behavior on NLP tasks with far fewer parameters than an unconstrained control.

- For each of the 17 tasks, the best Opus 5.5 model is described in at most 200 words and rebuilt twice from that description (algorithmic and NLP rebuilds), plus a control rebuild with no description.
- All 13 algorithmic originals, rebuilds, and controls reach 100% hidden accuracy.
- Rebuilt algorithmic models have 1.74× the original's parameters (geometric mean), versus 2,043× for the control, which often writes far larger models such as hand-written rule lists with 207 million parameters for TREC.
- On NLP hidden sets, algorithmic tasks are excluded from error-correlation comparison because original, rebuilt, and control models are all exact, so they make no errors to correlate and outputs are always identical.
- Averaged over NLP tasks, the rebuilds' error correlation with the original exceeds the control's by 0.22 (95% bootstrap interval over examples, 0.18 to 0.26).
- TREC has the weakest evidence because its hidden set has only 500 examples.
- Six of the 17 rebuilding descriptions are reproduced word for word (word counts in parentheses), written by Claude Opus 5.5 from the model's code; all 17 are on GitHub.

## 13. [[wiki/13-model-cascade|The iWSP Model Cascades a V1-like Frontend into Five Mid-Level Modules]]

**In one sentence:** The iWSP vision model is an 865-line Python program with no learned weights that cascades a shared V1-like filter bank into five explicit mid-level modules and foveated pooling to yield 9,996 features, whose per-area predictions are attributed to 14 computations via correlation shares and unique-variance refits.

- The model is 865 lines of Python with no learned weights, mirroring hierarchical biological vision: shared V1-like frontend → five parallel mid-level modules → pooling over a foveated spatial grid.
- The frontend applies power-law compression, splits into 1 luminance + 2 color-opponent channels (red–green, blue–yellow), and convolves each at 3 spatial scales with center–surround and oriented Gabor filters spanning 8 orientations.
- Cortical nonlinearities used are quadrature Gabor pairs combined into phase-invariant complex-cell energy (square root of summed squared responses), half-wave rectification of center–surround into ON/OFF channels, plus local divisive normalization and logarithmic compression.
- Five mid-level feature kinds are computed: (i) texture boundaries via filter–rectify–filter, (ii) contour curvature from orientation-field derivatives, (iii) edge phase from rectified even/odd Gabor signs, (iv) feature co-occurrences via pairwise channel multiplication and spatial averaging, (v) surface geometry classifying brightness into 5 shading primitives (pits, valleys, saddles, ridges, bumps) plus corner strength and isophote curvature.
- Every feature map is summarized by mean and spatial standard deviation over a foveated grid (finer near center of gaze) and normalized per block, yielding 9,996 explicit features; nearly every nonlinearity reduces to five canonical operations: power/log compression, half-wave rectification, quadrature energy, divisive normalization, pairwise channel multiplication.
- Attribution groups the 9,996 features into 14 computations by program stage (mean vs. variability summaries split), fits ridge once with all features, and splits voxel prediction correlation exactly as `corr(ŷ, y) = Σ_c cov(ŷ_c, y) / (σ_ŷ σ_y)`, averaged over area voxels, normalized to 100% shares, then averaged over 5 LAION-fMRI subjects.
- Unique variance is measured by refitting ridge without one computation and reporting drop in squared correlation as % of full-model squared correlation (Table A4); Fig. A3 shares describe what fitted ridge uses, not what it needs, since correlated computations split credit and blocks are scaled differently.

## 14. [[wiki/14-datasets-laion-nsd|LAION-fMRI and NSD baselines, area readouts, and text rebuild]]

**In one sentence:** The chunk reports the combined-baseline construction and per-subject iWSP gains on NSD and held-out LAION-fMRI subjects, area-mean readouts and gradient-synthesized images for hV4/FFA/PPA, and a test of rebuilding the visual-cortex model from a 185-word text description.

- The combined baseline concatenates the features of seven baselines (18,386 features total) and fits the same ridge regression with one penalty per voxel.
- Before concatenation each baseline's features are centered and divided by their root mean squared norm over training images so the seven baselines enter with equal weight; without rescaling the combined baseline scores lower in ventral visual cortex on both datasets.
- Across individual NSD subjects the iWSP model exceeds the strongest single baseline by 0.035 to 0.054 in early visual cortex and by 0.057 to 0.064 in ventral visual cortex.
- On two held-out LAION-fMRI subjects the best model of the three-subject ablation search reaches 0.466 pooled correlation: 0.518 vs 0.472 for Gabor filters with divisive normalization in early visual cortex (+0.044 to +0.047 per subject) and 0.409 vs 0.309 in ventral visual cortex (+0.096 to +0.105 per subject).
- On the three search subjects the model scores identically on held-out and visible shared images (0.536 vs 0.536 pooled correlation), so lower absolute correlation on held-out subjects reflects subject differences also affecting baselines (Gabor with divisive normalization falls from 0.451 to 0.395).
- Area-mean readouts (ridge per voxel, averaged within area then over five LAION-fMRI subjects, shared images held out) predict measured area-mean response to shared images at 0.82 in hV4, 0.53 in FFA, and 0.70 in PPA; top-20 images per area evoke measured responses 1.3 to 1.7 standard deviations above the area mean.
- Synthesized images from gradient ascent reach predicted responses 6.5 (hV4), 9.6 (FFA), and 10.3 (PPA) standard deviations above the mean prediction for shared images, vs ~2.5 for the highest natural image, so they are extrapolations showing favored statistics, not tested responses.
- Four independent rebuilds from only a 185-word Claude Opus 5.5 description score 0.451 mean pooled correlation vs 0.488 original and 0.430 normalized Gabor, recovering 37% of the gain; their predictions correlate with the original at 0.86–0.88 (0.64–0.69 after regressing out normalized Gabor) vs 0.81 (0.50) for AlexNet conv2.

## 15. [[wiki/15-baseline-comparisons|Baseline comparisons against AlexNet conv-layer features]]

**In one sentence:** Rebuilds of search models from ≤200-word text descriptions keep 96% of performance on average and agree with their own originals (0.895) more than with AlexNet conv2/conv3/fc6 and other baselines (0.679), while AlexNet conv2 scores .78/.83/.76/.76 among the listed baselines.

- AlexNet conv2 row in the chunk table reads .78, .83, .76, .76, .78, .74, .75 across the seven reported columns.
- The chunk's comparison table also lists AlexNet conv3 (.75/.79/.75/.74/.77/.72/.73), Gabor (.69/.76/.70/.69/.72/.69/.66), Scattering (.67/.77/.70/.68/.72/.68/.65), GIST (.67/.74/.69/.68/.71/.67/.63), Curvature (.63/.70/.64/.64/.68/.62/.59), AlexNet fc6 (.62/.66/.62/.61/.65/.59/.62), Texture statistics (.60/.67/.63/.60/.65/.61/.60), and HMAX (.52/.54/.52/.52/.53/.50/.50).
- The final visual-cortex model is described in 185 words (Claude Opus 5.5, reproduced word for word), covering gamma (offset 0.04, power 0.45), orthonormal luminance/red-green/blue-yellow channels, foveal warp (0.58u + 0.42u³), three-octave 7×7 quadrature Gabors (8 orientations, 2 frequencies) plus two DoGs, divisive normalization (local 3×3 plus half global mean) with log1p, cortical/retinal pooling grids, and ~10,000 output dimensions.
- Across eight evenly spaced iterations (1, 87, 172, 258, 343, 429, 514, 600), two independent rebuilds per model from ≤200-word descriptions (188–200 words used) keep 96% of original performance on average, 92% (iteration 514) to 98% (iteration 87) for the seven later models, with iteration-1 random-pixel-projection model and both rebuilds at 0.148.
- No rebuild reaches its original: originals improve from 0.467 at iteration 87 to 0.488 at iteration 600 while rebuilds stay between 0.445 and 0.470, and every rebuild beats normalized Gabor features (0.430); program grows from 373 to 865 lines over the same iterations.
- Each original correlates with its own rebuilds at 0.895 on average versus 0.753 across all 112 off-diagonal pairs (p = 4.7 × 10−7 over 98,017,920 pairings); baselines average 0.679 with rebuilds, from 0.520 (HMAX) to 0.773 (normalized Gabor and AlexNet conv2), and every rebuilt checkpoint agrees more with all seven search originals than with any baseline.
- Within the seven search checkpoints alone, off-diagonal agreement is 0.877 (p = 0.009 over 5,040 pairings); from iteration 258 onward originals agree almost equally with each rebuild set, and an original agrees most with its own rebuilds for 3 of 7 models.

## 16. [[wiki/16-ablation-performance|Ablation: performance jump due to scan-timing features]]

**In one sentence:** Table A6 shows the visible-set performance jump at iteration 239 persists on hidden stories but shrinks when the 30 edge TRs of each scan are removed, showing it comes largely from scan-timing (edge) signal rather than language content.

- Ridge regression is always fit on the search's 8 stories; visible is search-logged performance and hidden is mean voxel correlation on 10 other randomly drawn stories.
- Hidden performance is lower than visible for every model including GPT-2 XL (0.079 visible vs 0.046 hidden), because visible responses are averaged over repeated presentations while each hidden story was presented once.
- Pre-jump model 238 (WordNetMorphLingMultiTau) scores 0.067 visible / 0.032 hidden / 0.030 hidden-edges-removed; post-jump model 239 (WordNetMorphLingStoryArc) scores 0.104 / 0.043 / 0.023.
- Final model 242 (WordNetMorphLingNovelty) scores 0.114 visible / 0.048 hidden / 0.026 hidden-edges-removed, so removing edges cuts its hidden score nearly in half.
- Earlier models show almost no edge effect (e.g. GPT-2 XL 0.046 vs 0.047; iteration 192 DenseSemXX-N20 0.026 vs 0.027), unlike the post-jump models.
- Figure A7's example "mental"/"speech" feature upweights rare words (x36 for "thought", x12 for "talked"), averages tags over a 10-word window (shares 0.08 mental, 0.10 speech), and passes them through one ReLU neuron (weights +1, bias -0.05, output 0.13 here).
- Figure A8 shows the scan-timing signal in all three subjects: first five TRs above zero in at least 83 scans and last five below zero in at least 83 scans per subject, with average curves correlating at 0.98 or higher between subjects.

## 17. [[wiki/17-iteration-progress|Iteration progress: models 76–242 and rebuild test (Fig. A9–A10)]]

**In one sentence:** A 200-word text description is enough to rebuild the iWSP language fMRI models at 87% of hidden performance on average, with iteration 192 the hardest to rebuild, while audio ECoG features are highly redundant across families.

- The chunk tabulates model (iteration) scores rising from 76 (.53/.68/.63) to 152 (.61/.73/.69/.74), 192 (.51/.58/.54/.59/.60), 238 (.53/.63/.60/.64/.65/.88), 239 (.37/.41/.41/.44/.44/.56/.91), and 242 (.38/.42/.41/.44/.45/.61/.85/.85).
- Figure A9 tests eight models (iterations 1, 40, 76, 152, 192, 238, 239, 242) by having a fresh Claude Opus 5.5 session describe each in at most 200 words, then two further fresh sessions rebuild each from the description alone.
- Rebuilds keep 87% of the original's hidden performance on average, ranging from 75% for iteration 192 to 98% for iteration 1, and both rebuilds of iteration 239 recreate its story-position features.
- Middle-search models lose the most because they rely on long hand-made word lists and hashed word identities that a description can name but not list.
- Rebuilds of iterations 1–192 have 2 to 26 times fewer parameters than originals, while models from iteration 238 on, built from word lists, store at most 13 numbers (word lists not counted).
- Original–rebuild predicted hidden-response correlation averages 0.78 on the diagonal versus 0.55 off-diagonal (p < 0.001, exact permutation test over all 40,320 pairings), largest in its row for 4 of 8 models.
- Figure A10 ECoG audio result: after pruning redundant columns (3,852 to 3,392 features, performance 0.0808 to 0.0805), the full model explains 1.58% variance, with family shares summing to 13% so 87% is shared across families.

## 18. [[wiki/18-generalization-patients|Generalization to Five More Patients and Rebuild from Description]]

**In one sentence:** ECoG features designed on one patient transfer early gains to five more patients but late refinements overfit, Whisper still leads yet iWSP adds unique variance, and a 197-word description alone lets fresh sessions rebuild the 3,852-dim model within 0.003 of the original.

- Written features designed on patient 1 were rescored on five more patients from the same dataset, fitting ridge regression on 500 segments (~16 hours) and evaluating on grid electrodes of one hidden session (107 to 416 segments, 3 to 13 hours).
- Early design transfers across all patients: model performance tracks the design patient at correlation 0.80 to 0.94, with most gain within about the first 60 iterations building cochleagram, compression/adaptation, and modulation filters.
- Late refinements do not transfer: after iteration 170 they add 0.004 on the design patient but −0.002 to 0.001 on the others, suggesting feature-selection overfitting in the limit.
- Whisper outperforms the iWSP model on every patient by 0.001 to 0.013, yet iWSP explains variance Whisper misses in four of six patients (95% interval above zero), up to 17% of the combined model's variance.
- Modulation filters are the only family with positive unique variance on every patient (2% to 7% of the full model).
- A fresh Claude Opus 5.5 session described the final model in 197 words (code comments and run history removed); five fresh sessions rebuilt from description plus task alone, five controls got task with no description, each run once in an isolated sandbox with no performance feedback.
- Rebuilds stay within 0.003 of the original's hidden-session performance across six patients (exceeding it on patient 2), beat controls on five of six and tie on the sixth; rebuild predictions correlate with the original at 0.63 average vs 0.50 for controls, keeping 3,769–3,852 of 3,852 dims vs 382–1,478 for controls.

## 19. [[wiki/19-experiment-cost|Experiment Cost at API List Price]]

**In one sentence:** All reported experiments cost about $17,500 at API list prices, dominated by exploratory runs and brain-encoding searches rather than the core algorithmic/NLP runs.

- Total experiment cost at API list price was about $17,500 across all reported runs.
- Algorithmic/NLP tasks each ran 34 times: Claude Opus 5.5 cost $449, Claude Sonnet 5.5 cost $102, and Claude Haiku 5.5 cost $71.
- Exploratory runs for algorithmic/NLP tasks added about $1,240 (estimate), exceeding the combined $622 of the three counted 34-run sets.
- Rebuilding models from descriptions with Claude Opus 5.5 cost $60 for algorithmic/NLP models and $10 for language fMRI models.
- Visual cortex search with Gemini 4 Carbon cost $539, while visual cortex exploratory runs cost about $4,500.
- Story-listening fMRI searches with Claude Opus 4.7 cost about $3,000 (estimate), plus about $6,000 (estimate) for exploratory runs.
- ECoG searches with Claude Opus 4.7 cost about $1,540.

## The argument in five moves

1. iWSP replaces backpropagation with an LLM agent that hand-writes interpretable model weights in code, revising them iteratively against a fixed performance evaluator with audits and rebuild-from-description checks.
2. On 13 algorithmic and 4 NLP tasks the agent writes compact exact transformers (100% hidden accuracy on algorithmic, partial on NLP), compressing from thousands to a median 166 parameters and rebuilding exactly from ≤200-word descriptions.
3. On vision fMRI the search builds a classical V1 front end into 14 explicit computations (865 lines, 9,996 features) that beats interpretable baselines on LAION-fMRI and unseen NSD data, with shares shifting from Gabor/surface geometry in early areas to curvature/correlations in FFA/PPA.
4. Interpretability pays off as debugging and discovery: story-listening gains trace to a scan-edge timing confound exposed by position features, while auditory ECoG hand-built modulation/scattering features capture unique variance that improves a combined model with Whisper.
5. Readability is verified by text bottlenecks (87–96% performance retained on rebuilds, closer to originals than to AlexNet or controls) and qualified by limits: agents recombine known shallow motifs, searches are slow and observational, and costs total about $17,500.
