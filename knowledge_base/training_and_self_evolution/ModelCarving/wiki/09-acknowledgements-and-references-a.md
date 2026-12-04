[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References G–M: Scaling, Sparsity and Architecture Lineage
**In one sentence:** This page covers the G–M slice of the paper's bibliography (pages 19–20) and shows which scaling-law, sparsity/pruning, and architecture works Model Carving builds on.
## Key points
- This slice is bibliography entries G through M (pages 19–20), from Geiping et al. (2025) on latent reasoning to Madaan et al. (2024) on evaluation variance.
- Cited topics include test-time compute with recurrent depth (Geiping et al., NeurIPS 2025, arXiv:2502.05171).
- Cited topics include resource-constrained structure learning (MorphNet, CVPR 2018) and adaptive computation time (Graves, arXiv:1603.08983).
- Cited topics include scaling laws: Henighan et al. (arXiv:2010.14701), Kaplan et al. (arXiv:2001.08361), Hoffmann et al. Chinchilla (NeurIPS 2022), and Hägele et al. (NeurIPS 2024).
- Cited topics include sparsity and pruning lineage: Han et al. (NeurIPS 2015), LeCun et al. Optimal Brain Damage (1989), Lee et al. SNIP (ICLR 2019), Liu et al. network slimming (ICCV 2017) and rethinking pruning (ICLR 2019), Louizos et al. L0 regularization (ICLR 2018).
- Cited topics include Transformer analysis and architecture: Gromov et al. on deeper-layer ineffectiveness (ICLR 2025), He et al. on attention necessity (arXiv:2406.15786), Huang et al. DenseNet (CVPR 2017), Liu et al. on automata shortcuts (ICLR 2023), Liu et al. DARTS (ICLR 2019), Lieber et al. Jamba hybrid Transformer-Mamba (arXiv:2403.19887).
---
## Why this slice matters for Model Carving
- Scaling-law entries (Henighan, Kaplan, Hoffmann/Chinchilla, Hägele) are the baseline the paper's compute multipliers (up to 1.7×) and compute-optimal fits are measured against.
- Sparsity/pruning entries (Han, LeCun/Optimal Brain Damage, SNIP, network slimming, L0 regularization) are the lineage for the logarithmic gate penalty and the prune-plus-retrain baselines carving is compared with.
- Architecture entries (DARTS, DenseNet, Jamba, attention-necessity and deeper-layer analyses) motivate the gated overparameterized Transformer with learned inter-layer connections and the finding that early-segment sublayers are the removable ones.
---
## Bibliographic entries G–M (pages 19–20)
**Covers:** pages 19–20, references from Geiping et al. through Madaan et al.

The chunk lists the following works verbatim (authors, venue, year, URL where given):

- Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer, Siddharth Singh, Brian R. Bartoldson, Bhavya Kailkhura, Abhinav Bhatele, and Tom Goldstein. Scaling up test-time compute with latent reasoning: A recurrent depth approach. In Advances in Neural Information Processing Systems, 2025. URL https://arxiv.org/abs/2502.05171.
- Gemma Team. Gemma 3 technical report. arXiv preprint arXiv:2503.19786, 2025. URL https://arxiv.org/abs/2503.19786.
- Ariel Gordon, Elad Eban, Ofir Nachum, Bo Chen, Hao Wu, Tien-Ju Yang, and Edward Choi. MorphNet: Fast & simple resource-constrained structure learning of deep networks. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, pp. 1586–1595, 2018.
- Alex Graves. Adaptive computation time for recurrent neural networks. arXiv preprint arXiv:1603.08983, 2016. URL https://arxiv.org/abs/1603.08983.
- Andrey Gromov, Kushal Tirumala, Hassan Shapourian, Paolo Glorioso, and Daniel A. Roberts. The unreasonable ineffectiveness of the deeper layers. In International Conference on Learning Representations, 2025. URL https://arxiv.org/abs/2403.17887.
- Alexander Hägele, Elie Bakouch, Atli Kosson, Loubna Ben Allal, Leandro von Werra, and Martin Jaggi. Scaling laws and compute-optimal training beyond fixed training durations. In Advances in Neural Information Processing Systems, 2024. URL https://arxiv.org/abs/2405.18392.
- Song Han, Jeff Pool, John Tran, and William J. Dally. Learning both weights and connections for efficient neural networks. In Advances in Neural Information Processing Systems, 2015.
- Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, pp. 770–778, 2016.
- Shwai He, Guoheng Sun, Zheyu Shen, and Ang Li. What matters in transformers? not all attention is needed. arXiv preprint arXiv:2406.15786, 2024. URL https://arxiv.org/abs/2406.15786.
- David Heineman, Valentin Hofmann, Ian Magnusson, Yuling Gu, Noah A. Smith, Hannaneh Hajishirzi, Kyle Lo, and Jesse Dodge. Signal and noise: A framework for reducing uncertainty in language model evaluation. In Advances in Neural Information Processing Systems, 2025. arXiv:2508.13144.
- Will Held and Marin Community. Scaling laws that extrapolate 300× past the fit, 2026. URL https://openathena.ai/blog/delphi/.
- Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul Arora, Steven Basart, Eric Tang, Dawn Song, and Jacob Steinhardt. Measuring mathematical problem solving with the MATH dataset. In Proceedings of the Neural Information Processing Systems Track on Datasets and Benchmarks, 2021. URL https://arxiv.org/abs/2103.03874.
- Tom Henighan et al. Scaling laws for autoregressive generative modeling. arXiv preprint arXiv:2010.14701, 2020.
- Geoffrey Hinton, Oriol Vinyals, and Jeff Dean. Distilling the knowledge in a neural network. arXiv preprint arXiv:1503.02531, 2015. URL https://arxiv.org/abs/1503.02531.
- Jordan Hoffmann et al. Training compute-optimal large language models. In Advances in Neural Information Processing Systems, 2022. URL https://arxiv.org/abs/2203.15556.
- Gao Huang, Zhuang Liu, Laurens van der Maaten, and Kilian Q. Weinberger. Densely connected convolutional networks. In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, 2017. URL https://arxiv.org/abs/1608.06993.
- Peter R. Huttenlocher. Synaptic density in human frontal cortex—developmental changes and effects of aging. Brain Research, 163(2):195–205, 1979.
- Hamish Ivison et al. Camels in a changing climate: Enhancing LM adaptation with Tülu 2. arXiv preprint arXiv:2311.10702, 2023. URL https://arxiv.org/abs/2311.10702.
- Keller Jordan et al. Muon: An optimizer for hidden layers in neural networks, 2024. URL https://kellerjordan.github.io/posts/muon/.
- Mandar Joshi, Eunsol Choi, Daniel S. Weld, and Luke Zettlemoyer. TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension. In Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 2017.
- Jared Kaplan et al. Scaling laws for neural language models. arXiv preprint arXiv:2001.08361, 2020. URL https://arxiv.org/abs/2001.08361.
- Andrej Karpathy. nanochat: The best ChatGPT that $100 can buy, 2025. URL https://github.com/karpathy/nanochat.
- Yann LeCun, John S. Denker, and Sara A. Solla. Optimal brain damage. In Advances in Neural Information Processing Systems 2, pp. 598–605, 1989.
- Namhoon Lee, Thalaiyasingam Ajanthan, and Philip H. S. Torr. SNIP: Single-shot network pruning based on connection sensitivity. In International Conference on Learning Representations, 2019. URL https://arxiv.org/abs/1810.02340.
- Jeffrey Li et al. DataComp-LM: In search of the next generation of training sets for language models. In Advances in Neural Information Processing Systems, 2024. URL https://arxiv.org/abs/2406.11794.
- Opher Lieber et al. Jamba: A hybrid transformer-Mamba language model. arXiv preprint arXiv:2403.19887, 2024. URL https://arxiv.org/abs/2403.19887.
- Hunter Lightman et al. Let's verify step by step. In International Conference on Learning Representations, 2024. URL https://arxiv.org/abs/2305.20050.
- Bingbin Liu, Jordan T. Ash, Surbhi Goel, Akshay Krishnamurthy, and Cyril Zhang. Transformers learn shortcuts to automata. In International Conference on Learning Representations, 2023. URL https://arxiv.org/abs/2210.10749.
- Hanxiao Liu, Karen Simonyan, and Yiming Yang. DARTS: Differentiable architecture search. In International Conference on Learning Representations, 2019a. URL https://arxiv.org/abs/1806.09055.
- Zhuang Liu et al. Learning efficient convolutional networks through network slimming. In Proceedings of the IEEE International Conference on Computer Vision, pp. 2755–2763, 2017.
- Zhuang Liu et al. Rethinking the value of network pruning. In International Conference on Learning Representations, 2019b. URL https://arxiv.org/abs/1810.05270.
- Ilya Loshchilov and Frank Hutter. Decoupled weight decay regularization. In International Conference on Learning Representations, 2019. URL https://arxiv.org/abs/1711.05101.
- Christos Louizos, Max Welling, and Diederik P. Kingma. Learning sparse neural networks through L0 regularization. In International Conference on Learning Representations, 2018. URL https://arxiv.org/abs/1712.01312.
- Kairong Luo et al. A multi-power law for loss curve prediction across learning rate schedules. In International Conference on Learning Representations, 2025. URL https://arxiv.org/abs/2503.12811.
- Lovish Madaan et al. Quantifying variance in evaluation benchmarks. arXiv preprint arXiv:2406.10229, 2024.

Note: No claims, numbers, or mechanisms beyond these citations appear in the chunk. Page markers "19" and "20" appear mid-chunk.
