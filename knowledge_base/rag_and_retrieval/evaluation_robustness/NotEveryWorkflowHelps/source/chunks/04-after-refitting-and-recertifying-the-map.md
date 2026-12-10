# After refitting and recertifying the map

After refitting and recertifying the map under the same budget, the full evidence state achieves higher
utility than every leave-one-feature-out variant. Its largest utility advantages are 1.78 and 1.32 points
over variants that omit evidence coverage and retrieval relevance, respectively.

5.5 EXECUTOR POST-TRAINING WITH A SELF-EVOLVED RAG HARNESS

**Answer to RQ4.** To test whether an automatically improved RAG harness also provides a better
environment for policy learning, we freeze the workflow library, tree, and verified assignments, then
train the executor under these assignments. As shown in Table 1, post-training raises macro F1 from
50.8 to 53.3 and macro EM from 46.3 to 48.6 across the 5 general-domain benchmarks. The trained
executor exceeds CW-GRPO by 3.6 macro F1. Appendix C.7 reports the execution diagnostics.

6 CONCLUSION

We presented REMEDY-RAG, which conditions workflow reuse on verified evidence-conditioned
gains over no intervention while preserving executor autonomy. Across five QA benchmarks, it
improves frozen-executor accuracy and efficiency, complements post-training, and transfers to unseen
domains. A Qwen3-8B map benefits Qwen3-32B and GPT-5.4 without adaptation, supporting crossexecutor reuse. Across three end-to-end reconstructions, certification improves matched-coverage
utility, query-level regressions, and lower-tail outcomes. Certification is central to reliable reuse
under joint coverage and downside constraints.

These results motivate a modular deployment rule: transfer workflow structure across settings, but
bind admission certificates to the audited executor–task distribution. Material executor or domain
changes trigger recertification of admission rather than rediscovery of procedural knowledge.

10

Under review as a conference paper at ICLR 2027

AI USE STATEMENT

Generative AI tools (OpenAI Codex) were used to assist with literature search, help interpret and
present experimental results, and generate small icons that improve the visual presentation of figures.
The authors take responsibility for the final content of this work, including all text, claims, code, and
artifacts produced with the aid of generative AI.

REPRODUCIBILITY STATEMENT

Appendix B.1 details the data splits, implementation settings, and hyperparameters. The certification
procedure is specified in Appendix B.2. Code and evaluation scripts are available at [https:](https://github.com/ZJU-REAL/Remedy-RAG)
[//github.com/ZJU-REAL/Remedy-RAG.](https://github.com/ZJU-REAL/Remedy-RAG)

REFERENCES

Akari Asai, Zeqiu Wu, Yizhong Wang, Avi Sil, and Hannaneh Hajishirzi. Self-RAG: Learning to re
trieve, generate, and critique through self-reflection. In _International Conference on Learning Rep-_
_resentations_, 2024. URL [https://proceedings.iclr.cc/paper_files/paper/](https://proceedings.iclr.cc/paper_files/paper/2024/hash/25f7be9694d7b32d5cc670927b8091e1-Abstract-Conference.html)
[2024/hash/25f7be9694d7b32d5cc670927b8091e1-Abstract-Conference.](https://proceedings.iclr.cc/paper_files/paper/2024/hash/25f7be9694d7b32d5cc670927b8091e1-Abstract-Conference.html)
[html.](https://proceedings.iclr.cc/paper_files/paper/2024/hash/25f7be9694d7b32d5cc670927b8091e1-Abstract-Conference.html)

Wenhu Chen, Ming-Wei Chang, Eva Schlinger, William Yang Wang, and William W. Cohen. Open

question answering over tables and text. In _International Conference on Learning Representations_,
2021. [URL https://iclr.cc/virtual/2021/poster/2617.](https://iclr.cc/virtual/2021/poster/2617)

Yuqin Dai, Guoqing Wang, Yuan Wang, Kairan Dou, Kaichen Zhou, Zhanwei Zhang, Shuo Yang, Fei

Tang, Jun Yin, Pengyu Zeng, Zhenzhe Ying, Can Yi, Changhua Meng, Yuchen Zhou, Yongliang
Shen, and Shuai Lu. EviNote-RAG: Enhancing RAG models via answer-supportive evidence notes.
_arXiv preprint arXiv:2509.00877_, 2025. [URL https://arxiv.org/abs/2509.00877.](https://arxiv.org/abs/2509.00877)

Xinyan Guan, Jiali Zeng, Fandong Meng, Chunlei Xin, Yaojie Lu, Hongyu Lin, Xi
anpei Han, Le Sun, and Jie Zhou. DeepRAG: Thinking to retrieve step by step
for large language models. In _International_ _Conference_ _on_ _Learning_ _Representations_,
2026. URL [https://proceedings.iclr.cc/paper_files/paper/2026/hash/](https://proceedings.iclr.cc/paper_files/paper/2026/hash/bdff657cb9351656c025da8e1dc538a4-Abstract-Conference.html)
[bdff657cb9351656c025da8e1dc538a4-Abstract-Conference.html.](https://proceedings.iclr.cc/paper_files/paper/2026/hash/bdff657cb9351656c025da8e1dc538a4-Abstract-Conference.html)

Xanh Ho, Anh-Khoa Duong Nguyen, Saku Sugawara, and Akiko Aizawa. Constructing a multi
hop QA dataset for comprehensive evaluation of reasoning steps. In _Proceedings_ _of_ _the_ _28th_
_International Conference on Computational Linguistics_, pp. 6609–6625. International Committee
on Computational Linguistics, 2020.

Zafar Hussain and Kristoffer Nielbo. The coverage illusion: From pre-retrieval routing failure to

post-retrieval cascades in a production RAG system. _arXiv preprint arXiv:2605.27220_, 2026. URL
[https://arxiv.org/abs/2605.27220.](https://arxiv.org/abs/2605.27220)

Soyeong Jeong, Jinheon Baek, Sukmin Cho, Sung Ju Hwang, and Jong C. Park. Adaptive-RAG:

Learning to adapt retrieval-augmented large language models through question complexity. In
_Proceedings of the 2024 Conference of the North American Chapter of the Association for Compu-_
_tational Linguistics:_ _Human Language Technologies (Volume 1:_ _Long Papers)_, pp. 7036–7050.
Association for Computational Linguistics, 2024.

Zhengbao Jiang, Frank F. Xu, Luyu Gao, Zhiqing Sun, Qian Liu, Jane Dwivedi-Yu, Yiming Yang,

Jamie Callan, and Graham Neubig. Active retrieval augmented generation. In _Proceedings of_
_the_ _2023_ _Conference_ _on_ _Empirical_ _Methods_ _in_ _Natural_ _Language_ _Processing_, pp. 7969–7992.
Association for Computational Linguistics, 2023.

Bowen Jin, Hansi Zeng, Zhenrui Yue, Jinsung Yoon, Sercan O. Arik, Dong Wang, Hamed Zamani, and

Jiawei Han. Search-R1: Training LLMs to reason and leverage search engines with reinforcement
learning. In _Proceedings of the Second Conference on Language Modeling_, 2025.

11

Under review as a conference paper at ICLR 2027

Jeff Johnson, Matthijs Douze, and Herve J´ egou.´ Billion-scale similarity search with GPUs. _IEEE_

_Transactions on Big Data_, 7(3):535–547, 2021.

Hailey Joren, Jianyi Zhang, Chun-Sung Ferng, Da-Cheng Juan, Ankur Taly, and
Cyrus Rashtchian. Sufficient context: A new lens on retrieval augmented generation systems. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025.
URL [https://proceedings.iclr.cc/paper_files/paper/2025/hash/](https://proceedings.iclr.cc/paper_files/paper/2025/hash/33dffa2e3d2ab74a783d1a8c292f66d9-Abstract-Conference.html)
[33dffa2e3d2ab74a783d1a8c292f66d9-Abstract-Conference.html.](https://proceedings.iclr.cc/paper_files/paper/2025/hash/33dffa2e3d2ab74a783d1a8c292f66d9-Abstract-Conference.html)

Mandar Joshi, Eunsol Choi, Daniel Weld, and Luke Zettlemoyer. TriviaQA: A large scale distantly

supervised challenge dataset for reading comprehension. In _Proceedings_ _of_ _the_ _55th_ _Annual_
_Meeting of the Association for Computational Linguistics (Volume 1:_ _Long Papers)_, pp. 1601–
1611. Association for Computational Linguistics, 2017.

Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi˘

Chen, and Wen-tau Yih. Dense passage retrieval for open-domain question answering. In
_Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing_, pp.
6769–6781. Association for Computational Linguistics, 2020.

Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur Parikh, Chris

Alberti, Danielle Epstein, Illia Polosukhin, Jacob Devlin, Kenton Lee, Kristina Toutanova, Llion
Jones, Matthew Kelcey, Ming-Wei Chang, Andrew M. Dai, Jakob Uszkoreit, Quoc Le, and Slav
Petrov. Natural questions: A benchmark for question answering research. _Transactions of the_
_Association for Computational Linguistics_, 7:452–466, 2019.

Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal,

Heinrich Kuttler,¨ Mike Lewis, Wen-tau Yih, Tim Rocktaschel,¨ Sebastian Riedel, and Douwe
Kiela. Retrieval-augmented generation for knowledge-intensive NLP tasks. In _Advances in Neural_
_Information Processing Systems_, volume 33, pp. 9459–9474, 2020.

Yuchen Ma, Yue Huang, Han Bao, Haomin Zhuang, Swadheen Shukla, Michel Galley, Xiangliang

Zhang, and Stefan Feuerriegel. SkillGen: Verified inference-time agent skill synthesis. _arXiv_
_preprint arXiv:2605.10999_, 2026. [URL https://arxiv.org/abs/2605.10999.](https://arxiv.org/abs/2605.10999)

Qirui Mi, Zhijian Ma, Mengyue Yang, Haoxuan Li, Yisen Wang, Haifeng Zhang, and Jun Wang.

Skill-Pro: Learning reusable skills from experience via non-parametric PPO for LLM agents. In
_Proceedings of the 43rd International Conference on Machine Learning_, 2026.

Qianjun Pan, Yutao Yang, Junsong Li, Jie Zhou, Kai Chen, Xin Li, Qin Chen, and Liang He.

Anything2Skill: Compiling external knowledge into reusable skills for agents. _arXiv preprint_
_arXiv:2606.09316_, 2026. [URL https://arxiv.org/abs/2606.09316.](https://arxiv.org/abs/2606.09316)

Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang,

Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the limits of
mathematical reasoning in open language models. _arXiv preprint arXiv:2402.03300_, 2024. URL
[https://arxiv.org/abs/2402.03300.](https://arxiv.org/abs/2402.03300)

Guangming Sheng, Chi Zhang, Zilingfeng Ye, Xibin Wu, Wang Zhang, Ru Zhang, Yanghua Peng,

Haibin Lin, and Chuan Wu. HybridFlow: A flexible and efficient RLHF framework. In _Proceedings_
_of_ _the_ _Twentieth_ _European_ _Conference_ _on_ _Computer_ _Systems_, pp. 1279–1297. Association for
Computing Machinery, 2025.

Weihang Su, Yichen Tang, Qingyao Ai, Zhijing Wu, and Yiqun Liu. DRAGIN: Dynamic retrieval

augmented generation based on the real-time information needs of large language models. In
_Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume_
_1:_ _Long Papers)_, pp. 12991–13013. Association for Computational Linguistics, 2024.

Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal. MuSiQue: Multihop

questions via single-hop question composition. _Transactions of the Association for Computational_
_Linguistics_, 10:539–554, 2022.

12

Under review as a conference paper at ICLR 2027

Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal. Interleaving retrieval

with chain-of-thought reasoning for knowledge-intensive multi-step questions. In _Proceedings_
_of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1:_ _Long_
_Papers)_, pp. 10014–10037. Association for Computational Linguistics, 2023.

Junzhe Wang, Zhiheng Xi, Yajie Yang, Hao Luo, Shihan Dou, Tao Gui, and Qi Zhang. Enhancing

LLM-based search agents via contribution weighted group relative policy optimization. In _Pro-_
_ceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1:_
_Long Papers)_, pp. 31704–31718. Association for Computational Linguistics, 2026.

Liang Wang, Nan Yang, Xiaolong Huang, Binxing Jiao, Linjun Yang, Daxin Jiang, Rangan Majumder,

and Furu Wei. Text embeddings by weakly-supervised contrastive pre-training. _arXiv preprint_
_arXiv:2212.03533_, 2022. [URL https://arxiv.org/abs/2212.03533.](https://arxiv.org/abs/2212.03533)

Liang Wang, Haonan Chen, Nan Yang, Xiaolong Huang, Zhicheng Dou, and Furu Wei. Chain-of
retrieval augmented generation. In _Advances in Neural Information Processing Systems_, volume 38,
pp. 59888–59915. Curran Associates, Inc., 2025a.

Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig. Agent workflow memory.
