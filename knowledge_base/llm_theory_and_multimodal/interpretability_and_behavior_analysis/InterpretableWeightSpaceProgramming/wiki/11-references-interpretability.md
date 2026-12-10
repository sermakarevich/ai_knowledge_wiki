> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Interpretability references and appendix task tables
**In one sentence:** This chunk lists references [117]–[133] on circuit explainers, brain regions, reward hacking, superposition, interactive ML and vision models, then gives Appendix A.1 with the 17-task definitions, the audit/hidden-accuracy table, and the NLP accuracy figure.
## Key points
- Reference [117] is Khan et al. 2026, "Can language model agents be helpful circuit explainers in mechanistic interpretability?"
- References [122]–[123] cover reward hacking: Skalse et al. 2022 defining and characterizing reward hacking, and Bergen et al. 2026 on monitoring reward hacking with internal representations during LLM evaluations.
- References [124]–[125] cover toy models: Elhage et al. 2022 "Toy models of superposition" and Chughtai et al. 2023 on reverse-engineering how networks learn group operations.
- Table A1 defines 17 tasks (7 easier algorithmic, 7 harder algorithmic, 4 NLP) with exact input-output formats, e.g. addition-five-digits `12345+67890= → 080235` and multiplication-five-digits `12345*67890= → 0838102050`.
- Table A2 audits 1,334 Opus, 1,341 Sonnet and 1,338 Haiku iterations over 34 runs: weights independent of task data are 1,303 Opus, 1,042 Sonnet, 1,311 Haiku; weights depend on labels 0/50/0; inputs-only 0/34/0; could not be checked 31/215/27.
- At 100% visible accuracy, 26 of 26 Opus, 26 of 26 Sonnet and 25 of 26 algorithmic runs succeed; at 100% hidden accuracy, 26 of 26 Opus, 25 of 26 Sonnet and 25 of 26 Haiku succeed.
- Median smallest model at 100% visible accuracy is 166 parameters (Opus), 41,600 (Sonnet), 100,000 (Haiku); TREC hidden accuracy is 87.3% Opus, 86.6% Sonnet, 71.1% Haiku.
---
## References [117]–[133]
**Covers:** reference list [117]–[133]

- [117] Ayan Antik Khan, Harsh Kohli, Yuekun Yao, Huan Sun, and Ziyu Yao. Can language model agents be helpful circuit explainers in mechanistic interpretability?, 2026. URL https://arxiv.org/abs/2606.24026.
- [118] Nancy Kanwisher and Galit Yovel. The fusiform face area: a cortical region specialized for the perception of faces. Philosophical Transactions of the Royal Society B: Biological Sciences, 361(1476):2109–2128, 2006.
- [119] Frederik S Kamps, Joshua B Julian, Jonas Kubilius, Nancy Kanwisher, and Daniel D Dilks. The occipital place area represents the local elements of scenes. Neuroimage, 132:417–424, 2016.
- [120] Samira Abnar, Lisa Beinborn, Rochelle Choenni, and Willem H. Zuidema. Blackbox meets blackbox: Representational similarity and stability analysis of neural language models and brains. CoRR, abs/1906.01539, 2019. URL http://arxiv.org/abs/1906.01539.
- [121] Rich Caruana, Yin Lou, Johannes Gehrke, Paul Koch, Marc Sturm, and Noemie Elhadad. Intelligible models for healthcare: Predicting pneumonia risk and hospital 30-day readmission. In Proceedings of the 21th ACM SIGKDD international conference on knowledge discovery and data mining, pages 1721–1730, 2015.
- [122] Joar Skalse, Nikolaus H. R. Howe, Dmitrii Krasheninnikov, and David Krueger. Defining and characterizing reward hacking, 2022. URL https://arxiv.org/abs/2209.13085.
- [123] Leon Bergen et al. Monitoring and discovering reward hacking with internal representations during llm evaluations, 2026. URL https://arxiv.org/abs/2609.19101.
- [124] Nelson Elhage et al. Toy models of superposition, 2022. URL https://arxiv.org/abs/2209.10652.
- [125] Bilal Chughtai, Lawrence Chan, and Neel Nanda. A toy model of universality: Reverse engineering how networks learn group operations, 2023. URL https://arxiv.org/abs/2302.03025.
- [126] Saleema Amershi et al. Power to the people: The role of humans in interactive machine learning. AI Magazine, 35(4):105–120, 2014.
- [127] Andreas Holzinger. Interactive machine learning for health informatics: when do we need the human-in-the-loop? Brain Informatics, 3(2):119–131, 2016.
- [128] Andrew Slavin Ross, Michael C Hughes, and Finale Doshi-Velez. Right for the right reasons: Training differentiable models by constraining their explanations. arXiv preprint arXiv:1703.03717, 2017.
- [129] Stefano Teso and Kristian Kersting. Explanatory interactive machine learning. In Proceedings of the 2019 AAAI/ACM Conference on AI, Ethics, and Society, AIES '19, page 239–245. ACM, 2019.
- [130] Patrick Schramowski et al. Making deep neural networks right for the right scientific reasons by interacting with their explanations. Nature Machine Intelligence, 2(8):476–486, 2020.
- [131] Edward H Adelson and James R Bergen. Spatiotemporal energy models for the perception of motion. Journal of the Optical Society of America A, 2(2):284–299, 1985.
- [132] Maximilian Riesenhuber and Tomaso Poggio. Hierarchical models of object recognition in cortex. Nature Neuroscience, 2:1019–1025, 1999.
- [133] Joan Bruna and Stéphane Mallat. Invariant scattering convolution networks. IEEE transactions on pattern analysis and machine intelligence, 35(8):1872–1886, 2013.

## Table A1: The 17 tasks
**Covers:** Appendix A.1, Table A1

Verbatim caption: "Table A1. The 17 tasks. Models read the prompt on the left and generate the answer on the right one token at a time. For NLP tasks we show the input format, and we shorten the padding in date normalization."

| Task | Definition | Example or format |
|---|---|---|
| addition-five-digits | Add two 5-digit non-negative integers. | 12345+67890= → 080235 |
| multiplication-five-digits | Multiply two 5-digit non-negative integers. | 12345*67890= → 0838102050 |
| sort-five-digits | Sort a string of 5 digits in ascending order. | 31415= → 11345 |
| digit-counting-10 | Count occurrences of a query digit in a string of 10 digits. | 31415926533= → 02 |
| parity-upto10-bits | Compute parity (XOR) of a variable-length bit string, length 1-10. | _...1011010= → 0 |
| boolean-circuit-5-bits | Evaluate a boolean expression of 5 bits joined by 4 binary operators. | 1&0\|1^1&0= → 0 |
| linear-interpolation-two-points | Linear interpolation given two integer (x, y) pairs and a query x. | 1,05;4,11;7= → 17 |
| word-reversal-3x3 | Reverse the order of 3 fixed-length words separated by underscores. | cat_dog_pig= → pig_dog_cat |
| gcd-three-digits | Greatest common divisor of two 3-digit non-negative integers. | 084,036= → 012 |
| decimal-to-binary-8bit | Convert a decimal integer in [0, 255] to its 8-bit binary representation. | 042= → 00101010 |
| edit-distance-8 | Levenshtein edit distance between two 8-letter strings over {a, b, c, d}. | abcdabcd,abddabca= → 2 |
| smallest-prime-factor | Smallest prime factor of an integer below 100000 (a prime is its own smallest factor). | 03127= → 00053 |
| date-normalization | Rewrite a date written in one of nine common formats as YYYY-MM-DD. | march 3rd 2021_...= → 2021-03-03 |
| trec-coarse | Six-way question classification on a small subset of TREC (coarse labels). | <question padded to 80 chars>= → L |
| sentiment-sst2 | Binary sentiment classification on a small subset of SST-2. | <sentence padded to 80 chars>= → L |
| paraphrase-mrpc | Binary paraphrase detection on a small subset of GLUE/MRPC. | <s1 padded>\|<s2 padded>= → L |
| nli-snli | Three-way natural language inference on a small subset of SNLI. | <premise padded>\|<hypothesis padded>= → L |

## Table A2: Audit results and hidden accuracy
**Covers:** Appendix A.1, Table A2

Verbatim caption: "Table A2. Audit results and hidden accuracy for each LLM across the 17 tasks. We classify each iteration by rerunning its weight-writing code on altered task data, and count an iteration as not checked if its code could not be rerun or was not deterministic. Hidden accuracy is measured on the first model to reach each run's best visible accuracy. The size row only includes checked models; including all iterations gives medians of 166, 35,850 and 100,000. We added two sentences to the Sonnet and Haiku prompts on how to learn the task format, since their first sessions stopped early."

| Measure | Opus | Sonnet | Haiku |
|---|---|---|---|
| Iterations over 34 runs | 1,334 | 1,341 | 1,338 |
| Weights independent of task data | 1,303 | 1,042 | 1,311 |
| Weights depend on labels | 0 | 50 | 0 |
| Weights depend on inputs only | 0 | 34 | 0 |
| Could not be checked | 31 | 215 | 27 |
| Algorithmic runs at 100% visible accuracy | 26 of 26 | 26 of 26 | 25 of 26 |
| Algorithmic runs at 100% hidden accuracy | 26 of 26 | 25 of 26 | 25 of 26 |
| Median smallest model at 100% visible accuracy (parameters) | 166 | 41,600 | 100,000 |
| TREC hidden accuracy | 87.3% | 86.6% | 71.1% |

## Figure A1: NLP tasks across Claude models
**Covers:** Appendix A.1, Figure A1

Verbatim caption: "Figure A1. NLP tasks across Claude models. We show the best visible accuracy of each run, counting only models whose weights do not depend on task data. The open square marks the Sonnet run that fit its models to labels, which we exclude."

- Y-axis is "Best visible accuracy (%)" with marks at 50, 75, 100; series are Opus, Sonnet, Haiku.
- X-axis groups are TREC, Sentiment, Paraphrase, Inference.
- One Sonnet point is an open square labeled "Fitted to labels, excluded".
