[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References Part 1 — [1] to [59]
**In one sentence:** This chunk is the first half of the bibliography, listing references [1] through [59] on looped/recurrent transformers, efficient attention and KV-cache methods, and language-model datasets and benchmarks.
## Key points
- Lists 59 numbered references from [1] GQA (EMNLP 2023) through [59] RecurTrace (arXiv:2609.03379, 2026), spanning pages 21–22 of the paper.
- Groups looped/recurrent-transformer work including Universal Transformers (ICLR 2019), Deep Equilibrium Models (NeurIPS 2019), Mixture-of-Recursions (NeurIPS 2025), LoopFormer (ICLR 2026), and DeepLoop (arXiv:2607.13491, 2026).
- Groups KV-cache and decoding-efficiency work including cross-layer attention (NeurIPS 2024), YOCO/Universal YOCO, and DeepSeek-V4.1-Flash on KV cache compression (arXiv:2609.19969, 2026).
- Groups 2026 looped-model studies such as training-free looped transformers (arXiv:2605.23872), scaling laws for looped MoE (arXiv:2609.40316), memory-efficient looped transformer (arXiv:2605.07721), and KV-sharing/BeNice (arXiv:2610.31633).
- Lists evaluation datasets and benchmarks cited as MMLU (ICLR 2021), BoolQ (NAACL 2019), ARC (arXiv:1803.05457), PIQA (AAAI 2020), WinoGrande (AAAI 2020), and COPA/Choice of Plausible Alternatives (AAAI Spring Symposium, 2011).
- Lists pretraining corpora cited as The Pile 800GB (arXiv:2101.00027), S2ORC (ACL 2020), M2D2 (EMNLP 2022), FineWeb (NeurIPS 2024), and Dolma three-trillion-token corpus (ACL 2024).
---
## References [1]–[11]
**Covers:** references [1]–[11], page 21

| # | Verbatim citation |
|---|---|
| [1] | Joshua Ainslie, James Lee-Thorp, Michiel de Jong, Yury Zemlyanskiy, Federico Lebrón, and Sumit Sanghai. GQA: Training generalized multi-query transformer models from multi-head checkpoints. In EMNLP, 2023. |
| [2] | Sangmin Bae, Yujin Kim, Reza Bayat, Sungnyun Kim, Jiyoun Ha, Tal Schuster, Adam Fisch, Hrayr Harutyunyan, Ziwei Ji, Aaron Courville, and Se-Young Yun. Mixture-of-Recursions: Learning dynamic recursive depths for adaptive token-level computation. In NeurIPS, 2025. |
| [3] | Shaojie Bai, J. Zico Kolter, and Vladlen Koltun. Deep equilibrium models. In NeurIPS, 2019. |
| [4] | Yonatan Bisk, Rowan Zellers, Ronan Le Bras, Jianfeng Gao, and Yejin Choi. PIQA: Reasoning about physical commonsense in natural language. In AAAI, 2020. |
| [5] | William Brandon, Mayank Mishra, Aniruddha Nrusimha, Rameswar Panda, and Jonathan Ragan-Kelley. Reducing transformer key-value cache size with cross-layer attention. In NeurIPS, 2024. |
| [6] | Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Language models are few-shot learners. In NeurIPS, 2020. |
| [7] | Ziyang Cai, Xingyu Zhu, Yihe Dong, Yinghui He, and Sanjeev Arora. T2 MLR: Transformer with temporal middle-layer recurrence. In ICLR Workshop, 2026. |
| [8] | Lizhang Chen, Jonathan Li, Chen Liang, Ni Lao, and Qiang Liu. Training-free looped transformers. arXiv:2605.23872, 2026. |
| [9] | Yanbei Chen, Anirudh Goyal, and Raghuraman Krishnamoorthi. Scaling laws for looped mixture of experts. arXiv:2609.40316, 2026. |
| [10] | Christopher Clark, Kenton Lee, Ming-Wei Chang, Tom Kwiatkowski, Michael Collins, and Kristina Toutanova. BoolQ: Exploring the surprising difficulty of natural yes/no questions. In NAACL, 2019. |
| [11] | Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa Schoenick, and Oyvind Tafjord. Think you have solved question answering? Try ARC, the AI2 reasoning challenge. arXiv:1803.05457, 2018. |

## References [12]–[26]
**Covers:** references [12]–[26], pages 21–22

| # | Verbatim citation |
|---|---|
| [12] | Victor Conchello Vendrell, Arnau Padrés Masdemont, Niccolò Grillo, Jordi Ros-Giralt, Arash Behboodi, and Fabio Valerio Massoli. Memory-efficient looped transformer: Decoupling compute from memory in looped language models. arXiv:2605.07721, 2026. |
| [13] | Zihang Dai, Zhilin Yang, Yiming Yang, Jaime Carbonell, Quoc V. Le, and Ruslan Salakhutdinov. Transformer-XL: Attentive language models beyond a fixed-length context. In ACL, 2019. |
| [14] | DeepSeek-AI. DeepSeek-V4.1-Flash: Pushing the limits of KV cache compression. arXiv:2609.19969, 2026. |
| [15] | Mostafa Dehghani, Stephan Gouws, Oriol Vinyals, Jakob Uszkoreit, and Łukasz Kaiser. Universal transformers. In ICLR, 2019. |
| [16] | Shivam Duggal, Zongze Wu, William T. Freeman, Antonio Torralba, Richard Zhang, and Eli Shechtman. Latent lattice language models. arXiv:2611.21608, 2026. |
| [17] | Angela Fan, Thibaut Lavril, Edouard Grave, Armand Joulin, and Sainbayar Sukhbaatar. Addressing some limitations of transformers with feedback memory. arXiv:2002.09402, 2020. |
| [18] | Leo Gao, Stella Biderman, Sid Black, Laurence Golding, Travis Hoppe, Charles Foster, Jason Phang, Horace He, Anish Thite, Noa Nabeshima, Shawn Presser, and Connor Leahy. The Pile: An 800GB dataset of diverse text for language modeling. arXiv:2101.00027, 2020. |
| [19] | Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer, Siddharth Singh, Brian R. Bartoldson, Bhavya Kailkhura, Abhinav Bhatele, and Tom Goldstein. Scaling up test-time compute with latent reasoning: A recurrent depth approach. In NeurIPS, 2025. |
| [20] | Sidney Greenbaum and Gerald Nelson. The international corpus of English (ICE) project. World Englishes, 1996. |
| [21] | Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob Steinhardt. Measuring massive multitask language understanding. In ICLR, 2021. |
| [22] | Alex Henry, Prudhvi Raj Dachapally, Shubham Shantaram Pawar, and Yuxuan Chen. Query-key normalization for transformers. In Findings of EMNLP, 2020. |
| [23] | Zeyi Huang, Xuehai He, LiLiang Ren, Yiping Wang, Baolin Peng, Hao Cheng, Shuohang Wang, Pengcheng He, Jianfeng Gao, Yong Jae Lee, and Yelong Shen. Latent recurrent transformer: Architecture exploration, training strategies, and scaling behavior. In Findings of EMNLP, 2026. |
| [24] | Ahmadreza Jeddi, Marco Ciccone, and Babak Taati. LoopFormer: Elastic-depth looped transformers for latent reasoning via shortcut modulation. In ICLR, 2026. |
| [25] | Da Ju, Stephen Roller, Sainbayar Sukhbaatar, and Jason Weston. Staircase attention for recurrent processing of sequences. In NeurIPS, 2022. |
| [26] | Ferdinand Kapl, Emmanouil Angelis, Kaitlin Maile, Johannes von Oswald, and Stefan Bauer. From growing to looping: A unified view of iterative computation in LLMs. In ICML, 2026. |

## References [27]–[43]
**Covers:** references [27]–[43], page 22

| # | Verbatim citation |
|---|---|
| [27] | Kimi Team. Attention residuals. arXiv:2603.15031, 2026. |
| [28] | Kimi Team. Kimi K3: Open frontier intelligence. arXiv:2607.24653, 2026. |
| [29] | Jonas Knupp, Jan Hendrik Metzen, Jeremias Bohn, Georg Groh, and Kristian Kersting. Depth-recurrent attention mixture (Dreamer): Giving latent reasoning the attention it deserves. In NeurIPS, 2026. |
| [30] | Zhenzhong Lan, Mingda Chen, Sebastian Goodman, Kevin Gimpel, Piyush Sharma, and Radu Soricut. ALBERT: A lite BERT for self-supervised learning of language representations. In ICLR, 2020. |
| [31] | Jiaqi Leng, Minshen Zhang, Zhaofeng Sun, Yu-Yang Qian, Peng Zhao, and Hao Zhang. Looping deeper without growing the KV cache: Recurrent depth for causal encoder-decoders. arXiv:2611.13378, 2026. |
| [32] | Shuzhen Li, Yifan Zhang, Jiacheng Guo, Quanquan Gu, and Mengdi Wang. DeepLoop: Depth scaling for looped transformers. arXiv:2607.13491, 2026. |
| [33] | Lucia Licakova, Niklas Schmidinger, Lukas Hauzenberger, Sebastian Böck, and Sepp Hochreiter. Architectures and KV replay for depth-recurrent language models. In NeurIPS Workshop, 2026. |
| [34] | Kyle Lo, Lucy Lu Wang, Mark Neumann, Rodney Kinney, and Daniel Weld. S2ORC: The Semantic Scholar open research corpus. In ACL, 2020. |
| [35] | Andrei Marchenko, Viacheslav Bezrukov, Oleg Kashurin, Inessa Fedorova, Dmitry Bocharov, Yuliana Shakhvalieva, Maria Tikhonova, and Valerii Ternovskii. Closing the loop: Practical training recipes for looped language models. arXiv:2610.00673, 2026. |
| [36] | Stephen Merity, Caiming Xiong, James Bradbury, and Richard Socher. Pointer sentinel mixture models. In ICLR, 2017. |
| [37] | Todor Mihaylov, Peter Clark, Tushar Khot, and Ashish Sabharwal. Can a suit of armor conduct electricity? A new dataset for open book question answering. In EMNLP, 2018. |
| [38] | Amirkeivan Mohtashami, Matteo Pagliardini, and Martin Jaggi. CoTFormer: A chain of thought driven architecture with budget-adaptive computation cost at inference. In ICLR, 2025. |
| [39] | Giovanni Monea, Keshav Ramji, Yousef El-Kurdi, Luis A. Lastras, Yoav Artzi, Nathan Godey, and Ramón Fernandez Astudillo. The surprising effectiveness of shared memory in looped transformers. arXiv:2610.02383, 2026. |
| [40] | Olmo Team. Olmo 3. arXiv:2512.13961, 2025. |
| [41] | Costin-Andrei Oncescu, Depen Morwani, Samy Jelassi, Alexandru Meterez, Mujin Kwun, and Sham Kakade. The recurrent transformer: Greater effective depth and efficient decoding. arXiv:2604.21215, 2026. |
| [42] | Matteo Pagliardini, Amirkeivan Mohtashami, Francois Fleuret, and Martin Jaggi. DenseFormer: Enhancing information flow in transformers via depth weighted averaging. In NeurIPS, 2024. |
| [43] | Guilherme Penedo, Hynek Kydlíček, Loubna Ben Allal, Anton Lozhkov, Margaret Mitchell, Colin Raffel, Leandro von Werra, and Thomas Wolf. The FineWeb datasets: Decanting the web for the finest text data at scale. In NeurIPS, 2024. |

## References [44]–[59]
**Covers:** references [44]–[59], page 22

| # | Verbatim citation |
|---|---|
| [44] | Hayden Prairie, Zachary Novack, Taylor Berg-Kirkpatrick, and Daniel Y. Fu. Parcae: Scaling laws for stable looped language models. In COLM, 2026. |
| [45] | Hayden Prairie, Jacob M. Ryan, Taylor Berg-Kirkpatrick, and Daniel Y. Fu. BeNice! Closing looping's inference-memory gap via KV-sharing. arXiv:2610.31633, 2026. |
| [46] | Qwen Team. Qwen3.5: Towards native multimodal agents. Technical Blog, https://qwen.ai/blog?id=qwen3.5, 2026. |
| [47] | Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, and Ilya Sutskever. Language models are unsupervised multitask learners. OpenAI blog, 2019. |
| [48] | Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, and Peter J. Liu. Exploring the limits of transfer learning with a unified text-to-text transformer. JMLR, 2020. |
| [49] | Machel Reid, Victor Zhong, Suchin Gururangan, and Luke Zettlemoyer. M2D2: A massively multi-domain language modeling dataset. In EMNLP, 2022. |
| [50] | Melissa Roemmele, Cosmin Adrian Bejan, and Andrew S. Gordon. Choice of plausible alternatives: An evaluation of commonsense causal reasoning. In AAAI Spring Symposium, 2011. |
| [51] | Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin Choi. WinoGrande: An adversarial Winograd schema challenge at scale. In AAAI, 2020. |
| [52] | Luca Soldaini, Rodney Kinney, Akshita Bhagia, Dustin Schwenk, David Atkinson, Russell Authur, Ben Bogin, Khyathi Chandu, Jennifer Dumas, Yanai Elazar, Valentin Hofmann, Ananya Jha, Sachin Kumar, Li Lucy, Xinxi Lyu, Nathan Lambert, Ian Magnusson, Jacob Morrison, Niklas Muennighoff, Aakanksha Naik, Crystal Nam, Matthew Peters, Abhilasha Ravichander, Kyle Richardson, Zejiang Shen, Emma Strubell, Nishant Subramani, Oyvind Tafjord, Evan Walsh, Luke Zettlemoyer, Noah Smith, Hannaneh Hajishirzi, Iz Beltagy, Dirk Groeneveld, Jesse Dodge, and Kyle Lo. Dolma: An open corpus of three trillion tokens for language model pretraining research. In ACL, 2024. |
| [53] | Feichen Song, Boyi Zeng, Yiqin Hao, Shixiang Song, He Li, Yizhou Yang, Zitong Wang, Yifan Liu, Ziwei He, and Zhouhan Lin. LoopFold: Parallelizing recurrent depth in looped transformers. arXiv:2610.35556, 2026. |
| [54] | Jianlin Su, Murtadha Ahmed, Yu Lu, Shengfeng Pan, Wen Bo, and Yunfeng Liu. RoFormer: Enhanced transformer with rotary position embedding. Neurocomputing, 2024. |
| [55] | Yutao Sun, Li Dong, Yi Zhu, Shaohan Huang, Wenhui Wang, Shuming Ma, Quanlu Zhang, Jianyong Wang, and Furu Wei. You only cache once: Decoder-decoder architectures for language models. In NeurIPS, 2024. |
| [56] | Yutao Sun, Li Dong, Tianzhu Ye, Shaohan Huang, Jianyong Wang, and Furu Wei. Universal YOCO for efficient depth scaling. arXiv:2604.01220, 2026. |
| [57] | Shaowen Wang, Ge Zhang, Kairong Luo, Yuhao Wu, Shaofan Liu, Jiaheng Liu, Wenhao Huang, Shen Yan, and Jian Li. SMELT: Scaling laws for compute-matched MoE looped transformers. arXiv:2609.01343, 2026. |
| [58] | Xi Wang, Ziyang Cai, Zheng Zhan, Harry Dong, Ying Fan, Gustavo de Rosa, Tim Pearce, and John Langford. Full-bandwidth transformer. arXiv:2608.08888, 2026. |
| [59] | Yuxiang Wang, Kunyu Feng, Yingda Shen, Haoning Xu, Junyu Wang, and Zhizheng Wu. RecurTrace: Adaptive latent reasoning with loop-time memory. arXiv:2609.03379, 2026. |
