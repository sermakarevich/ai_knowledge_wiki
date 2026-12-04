> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References on ML theory and optimization ([45]–[67])
**In one sentence:** This chunk lists references [45]–[67] covering hypernetworks and weight-space learning, transformer circuits and model editing, small arithmetic and NLP benchmarks, and brain-encoding background.
## Key points
- References [45]–[51] cover hypernetworks and weight-space learning, including Chauhan et al. 2024 review, Stanley et al. 2009 hypercube encoding, and Han et al. 2026 survey of weight space learning.
- References [47]–[49] cover generative models of weights: Schürholt et al. 2022 sampling unseen weights (NeurIPS 2022, pp. 27906–27920), Peebles et al. 2022 learning from checkpoints, and Knyazev et al. 2021 parameter prediction for unseen architectures.
- Reference [51] is a November 2026 blog post by Takehi et al., "Sparks of Weight-Space Programming: LLMs can natively read & write neural network weights."
- References [52]–[56] cover transformer circuits and steering/editing: Elhage et al. 2021 mathematical framework, Wang et al. 2022 indirect-object circuit in GPT-2 small, Turner et al. 2023 activation engineering, Li et al. 2023 inference-time intervention, and Meng et al. 2022 locating/editing factual knowledge.
- Reference [57] is the AdderBoard community challenge for building the smallest transformers that perform integer addition.
- References [58]–[61] list classic NLP benchmark sources: Li and Roth 2002 question classifiers, Socher et al. 2013 sentiment treebank (EMNLP, pp. 1631–1642), Dolan et al. 2004 paraphrase corpora (COLING, p. 350), and Bowman et al. 2015 natural language inference corpus (EMNLP, pp. 632–642).
- References [63]–[67] cover brain-encoding background: Khaligh-Razavi and Kriegeskorte 2014 on supervised models explaining IT cortex, Schrimpf et al. 2018 Brain-Score, Chen and Bonner 2025 universal dimensions, Kay et al. 2008 natural-image identification from brain activity (Nature 452(7185):352–355), and Heeger 1992 normalization in cat striate cortex.
---
## Hypernetworks and weight-space learning ([45]–[51])
**Covers:** references [45]–[51]

| Ref | Work | Detail in chunk |
|---|---|---|
| [45] | Vinod Kumar Chauhan, Jiandong Zhou, Ping Lu, Soheila Molaei, and David A. Clifton. "A brief review of hypernetworks in deep learning." Artificial Intelligence Review, 57(9), 2024. doi: 10.1007/s10462-024-10862-8. | Review of hypernetworks |
| [46] | Kenneth O. Stanley, David B. D'Ambrosio, and Jason Gauci. "A hypercube-based encoding for evolving large-scale neural networks." Artificial Life, 15(2):185–212, 2009. | Hypercube-based encoding for evolving large networks |
| [47] | Konstantin Schürholt, Boris Knyazev, Xavier Giró-I-Nieto, and Damian Borth. "Hyper-representations as generative models: Sampling unseen neural network weights." NeurIPS 35, 2022, pp. 27906–27920. | Sampling unseen weights |
| [48] | William Peebles, Ilija Radosavovic, Tim Brooks, Alexei A. Efros, and Jitendra Malik. "Learning to learn with generative models of neural network checkpoints," 2022. URL https://arxiv.org/abs/2209.12892. | Generative models of checkpoints |
| [49] | Boris Knyazev, Michal Drozdzal, Graham W. Taylor, and Adriana Romero-Soriano. "Parameter prediction for unseen deep architectures," 2021. URL https://arxiv.org/abs/2110.13100. | Parameter prediction for unseen architectures |
| [50] | Xiaolong Han et al. "A survey of weight space learning: Understanding, representation, and generation," 2026. URL https://arxiv.org/abs/2603.10090. | Survey of weight space learning |
| [51] | Rikiya Takehi, Jayden Teoh, Alex Zhang, and Omar Khattab. "Sparks of Weight-Space Programming: LLMs can natively read & write neural network weights." https://rikiyat.github.io/blog/weight-space-programming/, November 2026. Blog post. | Blog post on LLMs reading/writing weights |

## Transformer circuits, steering, and editing ([52]–[56])
**Covers:** references [52]–[56]

| Ref | Work | Detail in chunk |
|---|---|---|
| [52] | Nelson Elhage et al. "A mathematical framework for transformer circuits." Transformer Circuits Thread, 1, 2021. | Framework for circuits |
| [53] | Kevin Wang et al. "Interpretability in the wild: a circuit for indirect object identification in GPT-2 small." arXiv:2211.00593, 2022. | Indirect-object circuit in GPT-2 small |
| [54] | Alexander Matt Turner et al. "Steering language models with activation engineering," 2023. URL https://arxiv.org/abs/2308.10248. | Activation engineering |
| [55] | Kenneth Li et al. "Inference-time intervention: Eliciting truthful answers from a language model," 2023. URL https://arxiv.org/abs/2306.03341. | Eliciting truthful answers |
| [56] | Kevin Meng et al. "Locating and editing factual knowledge in GPT." arXiv:2202.05262, 2022. | Locating/editing factual knowledge |

## Benchmarks, tasks, and methods ([57]–[62])
**Covers:** references [57]–[62]

| Ref | Work | Detail in chunk |
|---|---|---|
| [57] | Dimitris Papailiopoulos. AdderBoard: "A community challenge for tiny arithmetic transformers." https://github.com/anadim/AdderBoard, 2026. | "Open challenge and leaderboard for building the smallest transformers that can perform integer addition." |
| [58] | Xin Li and Dan Roth. "Learning question classifiers." COLING 2002, volume 1, pp. 1–7. | Question classification |
| [59] | Richard Socher et al. "Recursive deep models for semantic compositionality over a sentiment treebank." EMNLP 2013, pp. 1631–1642. | Sentiment treebank |
| [60] | Bill Dolan, Chris Quirk, and Chris Brockett. "Unsupervised construction of large paraphrase corpora." COLING '04, p. 350. | Paraphrase corpora from news sources |
| [61] | Samuel R. Bowman et al. "A large annotated corpus for learning natural language inference." EMNLP 2015, pp. 632–642. | NLI corpus |
| [62] | Andrew C. Yao and Donald E. Knuth. "Analysis of the subtractive algorithm for greatest common divisors." PNAS, 72(12):4720–4722, 1975. | GCD subtractive algorithm analysis |

## Brain-encoding background ([63]–[67])
**Covers:** references [63]–[67]

| Ref | Work | Detail in chunk |
|---|---|---|
| [63] | Seyed-Mahdi Khaligh-Razavi and Nikolaus Kriegeskorte. "Deep supervised, but not unsupervised, models may explain IT cortical representation." PLoS Computational Biology, 10(11):e1003915, 2014. | Supervised vs unsupervised models of IT cortex |
| [64] | Martin Schrimpf et al. "Brain-Score: which artificial neural network for object recognition is most brain-like?" bioRxiv, 2018. doi: 10.1101/407007. | Brain-Score comparison |
| [65] | Zirui Chen and Michael F Bonner. "Universal dimensions of visual representation." Science Advances, 11(27):eadw7697, 2025. | Universal visual dimensions |
| [66] | Kendrick N. Kay et al. "Identifying natural images from human brain activity." Nature, 452(7185):352–355, 2008. | Natural-image identification from brain activity |
| [67] | David J. Heeger. "Normalization of cell responses in cat striate cortex." Visual Neuroscience, 9(2):181–197, 1992. | Normalization in cat striate cortex |
