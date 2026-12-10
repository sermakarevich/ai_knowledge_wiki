# **5 Conclusion**

### **5 Conclusion**


**Summary and discussion.** In this work we introduced (some) of the critical components for developing science
of autonomous research and discovery. We quantitatively defined and measured (i) continual learning, (ii)
idea diversity and (iii) multiagent time-compute tradeoff in long autoresearch runs. In this first installment,
we focused on two complementary thrusts: toy model that can be analyzed numerically and analytically
and real LLMs hill-climbing real tasks controlled by Metropolis harness - a simple harness with a single
temperature hyperparameter that controls exploration/exploitation tradeoff. Our main observation and advice
for practitioners running multiagent autoresearch are presented in Section 1.


We highlight two observations that we believe warrant further careful investigation by the community. First,

a single agent working on a research task sequentially seems to be very compute efficient. In the toy model it
dominates every other strategy we tried once Metropolis temperature ( _i.e._ exploration/exploitation tradeoff)
is optimized. In actual autoresearch tasks it is often more compute efficient than a cohort, except a few
cases where the agent anchors to the current idea very heavily and does not explore enough. We were able
to reproduce this scenario in our model. Second, performance of MARS with a fixed harness depends quite


35

substantially on the nature of the task and tools that an agent has available. This implies that harness almost
certainly has to be learnt during the task.


The sequel will focus on the complementary direction: science of MARS scaling on difficult tasks with more
standard evaluation harnesses modified for multiagency and for iterative nature of research tasks.


**Open questions.** This work represents a first step towards developing a general scientific framework for scaling
multiagent autonomous research systems. Many important questions remain unanswered, and in the following
we list a few that we aim to address in future work:


  - _What_ _is_ _the_ _best_ _way_ _of_ _characterizing_ _the_ _roughness_ _of_ _the_ _reward_ _landscape?_ The roughness of the
reward landscape determines the extent to which autoresearch problems can be accelerated by multiagent
teams, and fixes how compute should be proportioned among agents to make optimal progress on
autoresearch tasks (see Figure 1). It is therefore important to develop compute-efficient tools for
experimentally characterizing the roughness of autoresearch reward landscapes. The methods introduced
in this work (computing reward correlations using various samplers and distance measures) are a start,
but are subject to the limitations discussed in Section 3.2.2, and how exactly to use or refine them to
optimally allocate resources between members of multiagent teams remains to be seen. We expect that
eventually a team of agents will use these ideas to decide how to allocate its own computational budget.


  - _What_ _general_ _principles_ _exist_ _for_ _designing_ _multiagent_ _communication_ _protocols?_ There are many works
in the literature concerned with the design of inter-agent communication protocols that efficiently
navigate the exploration/exploitation tradeoff (see e.g. Park et al. (2026); Du et al. (2023); Zhang
et al. (2025)). Since hard-coding such protocols inevitably introduces some form of inductive bias, it is
natural to instead learn the optimal protocol from scratch, and indeed just such a study was recently
performed in Jha et al. (2026). However, it is perhaps unclear whether _any_ structured strategy can
substantially beat unstructured sampling in the regime we care about most, where hill-climbing has
become slow and improvements have become sparse. There, the sparseness of reward signals means that
any strategy-selection mechanism acts essentially on noise, while still paying its overhead in compute and
its risk of aging. Weakly structured approaches, such as IID queries or the Metropolis harness introduced
here, may become asymptotically optimal, consistent with related observations in the literature (Gupta
et al., 2026; Dong and Shigida, 2026). In the future, it will be important to definitively resolve this
question. One may argue that eventually MARS will learn to decide how to allocate its own resources
efficiently. While we believe that this is going to happen in the near future, it is still important to have
concrete baselines to judge how effective MARS self-governance is.


  - _Which_ _problems_ _are_ _suitable_ _benchmarks_ _for_ _multiagent_ _autoresearch?_ Autoresearch does not yet have a
widely adopted benchmark set, partly because the quantity of interest is quite non-trivial [12] . Standard
agent benchmarks (Chan et al., 2025; Wijk et al., 2024; Imajuku et al., 2025; ByteDance Seed, 2026;
Lyu et al., 2026) summarize performance by a single number, such as a pass rate or the best reward
within a fixed computational budget. In some cases (OpenAI, 2024, 2025) the performance is plotted
as a function of compute and/or latency. In autoresearch what matters is how _quickly_ performance
_improves_ when the agent receives feedback from the task/evaluator: the full reward-vs-compute curve

_R_ ˆ( _C_ ), compared with IID agents and with _n_ independent agents at matched compute (as a score taken
at one computational budget can rank harnesses differently from a score taken at another (Gupta et al.,
2026; Oved et al., 2026)).


  - _Computational_ _cost_ _model._ In this work we focused on the regime where each evaluation is basically free
and very fast, with all of computational cost coming from inference tokens. In the opposite limit we can
consider a case where verification cost is the dominant scale and inference is relatively cheap. In a general
scientific application it is likely that both types of computational costs will compete with each other and
with external time pressure. Thus MARS performance has to be resolved by constraints coming from
(i) inference cost, (ii) verification/evaluation cost and (iii) wall-clock time. The strategy that MARS

adopts (even when the task/model/harness are all fixed!) has to depend on these computational and
time budgets. Careful design of a benchmark that places these computational costs at the center is


12In fact, the main motivation for the present work was the confusion about what to measure and how to A/B test autoresearch
systems.


36

critically important to measure progress.


Science of multiagent autonomous research systems is in its very early stages and will become increasingly
critical once long-horizon tasks’ computational costs start to approach (and, inevitably, exceed) the computational cost scales of pre-training. Future parts of this series will aim to tackle these open questions and
further advance the science of multiagent autonomous research systems.





### **References**

Anthropic. Claude Code. [https://docs.anthropic.com/en/docs/claude-code,](https://docs.anthropic.com/en/docs/claude-code) 2025.

Anthropic. When AI builds itself, 2026a. [https://www.anthropic.com/institute/recursive-self-improvement.](https://www.anthropic.com/institute/recursive-self-improvement)

Anthropic. A 2 _[o]_ [(] _[n]_ [)] time algorithm for 3-SAT, 2026b. [https://hexagonmath.org/2610.00577v1.](https://hexagonmath.org/2610.00577v1) Hexagon preprint

2610.00577v1, October 27, 2026.

Marco Baity-Jesi, Giulio Biroli, and Chiara Cammarota. Activated aging dynamics and effective trap model description

in the random energy model. _Journal_ _of_ _Statistical_ _Mechanics:_ _Theory_ _and_ _Experiment_, 2018:013301, 2018. doi:
10.1088/1742-5468/aa9f43.

Jacob Beck, Philip V. Ogren, and Ari Kobren. Hill sampling for test-time scaling: A simple and better alternative to

repeated sampling, evolution, and training, 2026. [https://arxiv.org/abs/2609.25510.](https://arxiv.org/abs/2609.25510)

Ethan Bernstein, Jesse Shore, and David Lazer. How intermittent breaks in interaction improve collective intelligence.

_Proceedings_ _of_ _the_ _National_ _Academy_ _of_ _Sciences_, 115(35):8734–8739, 2018. doi: 10.1073/pnas.1802407115.

Jean-Philippe Bouchaud. Weak ergodicity breaking and aging in disordered systems. _Journal_ _de_ _Physique_ _I_, 2(9):

1705–1713, 1992. doi: 10.1051/jp1:1992238.

Jean-Philippe Bouchaud, Leticia F. Cugliandolo, Jorge Kurchan, and Marc Mézard. Out of equilibrium dynamics

in spin-glasses and other glassy systems, 1997. [https://arxiv.org/abs/cond-mat/9702070.](https://arxiv.org/abs/cond-mat/9702070) In _Spin_ _Glasses_ _and_
_Random_ _Fields_, A. P. Young (ed.), World Scientific.

Anthony E. Brockwell. Parallel Markov chain Monte Carlo simulation by pre-fetching. _Journal_ _of_ _Computational_ _and_

_Graphical_ _Statistics_, 15(1):246–261, 2006. doi: 10.1198/106186006X100579.

Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré, and Azalia Mirhoseini. Large

language monkeys: Scaling inference compute with repeated sampling, 2024. [https://arxiv.org/abs/2407.21787.](https://arxiv.org/abs/2407.21787)

Sébastien Bubeck, Christian Coester, Ronen Eldan, Timothy Gowers, Yin Tat Lee, Alexandru Lupsasca, Mehtaab

Sawhney, Robert Scherrer, Mark Sellke, Brian K. Spears, Derya Unutmaz, Kevin Weil, Steven Yin, and Nikita
Zhivotovskiy. Early science acceleration experiments with GPT-5, 2025. [https://arxiv.org/abs/2511.16072.](https://arxiv.org/abs/2511.16072)

ByteDance Seed. EdgeBench: Unveiling scaling laws of learning from real-world environments, 2026. [https://arxiv.](https://arxiv.org/abs/2607.05155)

[org/abs/2607.05155.](https://arxiv.org/abs/2607.05155)

Ziyang Cai, Christos Ziakas, Vasilis Kontonis, Tim Pearce, Siddhartha Sen, Akshay Krishnamurthy, Shivam Garg, and

Dimitris Papailiopoulos. Fork-and-flush: Escaping idea basins in autoresearch agents, 2026. [https://arxiv.org/abs/](https://arxiv.org/abs/2610.07447)
[2610.07447.](https://arxiv.org/abs/2610.07447)

Shiyi Cao, Ziming Mao, Joseph E Gonzalez, and Ion Stoica. K-Search: LLM kernel generation via co-evolving intrinsic

world model. _arXiv_ _preprint_ _arXiv:2602.19128_, 2026.

Ignacio Castillo, Frank J. Kampas, and János D. Pintér. Solving Circle Packing Problems by Global Optimization:

Numerical Results and Industrial Applications. _European_ _Journal_ _of_ _Operational_ _Research_, 191(3):786–802, 2008.
doi: 10.1016/j.ejor.2007.01.054.

Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya

Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, and Ion Stoica. Why Do
Multi-Agent LLM Systems Fail?, 2025. [https://arxiv.org/abs/2503.13657.](https://arxiv.org/abs/2503.13657)

Mert Cemri, Shubham Agrawal, Akshat Gupta, Shu Liu, Audrey Cheng, Qiuyang Mang, Ashwin Naren, Lutfi Eren

Erdogan, Koushik Sen, Matei Zaharia, et al. AdaEvolve: Adaptive LLM-driven zeroth-order optimization. _arXiv_
_preprint_ _arXiv:2602.20133_, 2026.

37

Jun Shern Chan, Neil Chowdhury, Oliver Jaffe, James Aung, Dane Sherburn, Evan Mays, Giulio Starace, Kevin

Liu, Leon Maksin, Tejal Patwardhan, Lilian Weng, and Aleksander Mądry. MLE-bench: Evaluating machine
learning agents on machine learning engineering. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025.
[https://arxiv.org/abs/2410.07095.](https://arxiv.org/abs/2410.07095)

Jiefeng Chen, Bhavana Dalvi Mishra, Jaehyun Nam, Rui Meng, Tomas Pfister, and Jinsung Yoon. MARS: Modular

agent with reflective search for automated AI research. In _International_ _Conference_ _on_ _Machine_ _Learning_ _(ICML)_,
2026a. [https://arxiv.org/abs/2602.02660.](https://arxiv.org/abs/2602.02660)

Nuo Chen, Yicheng Tong, Yuzhe Yang, Yufei He, Xueyi Zhang, Qingyun Zou, Qian Wang, and Bingsheng He. Diversity

collapse in multi-agent LLM systems: Structural coupling and collective failure in open-ended idea generation. In
_Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(ACL)_, 2026b.

Hyeong Kyu Choi, Xiaojin Zhu, and Sharon Li. Debate or vote: Which yields better decisions in multi-agent large

language models? In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_ _(NeurIPS)_, 2025. [https://arxiv.org/abs/](https://arxiv.org/abs/2508.17536)
[2508.17536.](https://arxiv.org/abs/2508.17536)

E. G. Coffman, Jr., M. R. Garey, and D. S. Johnson. Approximation Algorithms for Bin Packing: A Survey. In Dorit S.

Hochbaum, editor, _Approximation_ _Algorithms_ _for_ _NP-Hard_ _Problems_, pages 46–93. PWS Publishing, 1996.

Vincent Cohen-Addad et al. Solving an open problem in theoretical physics using AI-assisted discovery, 2026.
[https://arxiv.org/abs/2603.04735.](https://arxiv.org/abs/2603.04735)

Laurens de Haan and Ana Ferreira. _Extreme_ _Value_ _Theory:_ _An_ _Introduction_ . Springer Series in Operations Research

and Financial Engineering. Springer, New York, 2006. doi: 10.1007/0-387-34471-3.

Bernard Derrida. Random-energy model: Limit of a family of disordered models. _Physical_ _Review_ _Letters_, 45(2):79–82,

1980. doi: 10.1103/PhysRevLett.45.79.

Bernard Derrida. Random-energy model: An exactly solvable model of disordered systems. _Physical_ _Review_ _B_, 24(5):

2613–2626, 1981. doi: 10.1103/PhysRevB.24.2613.

Yihe Dong and Boris Shigida. When independent sampling outperforms agentic reasoning, 2026. [https://arxiv.org/](https://arxiv.org/abs/2605.08478)

[abs/2605.08478.](https://arxiv.org/abs/2605.08478)

Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum, and Igor Mordatch. Improving factuality and reasoning

in language models through multiagent debate. _arXiv_ _preprint_ _arXiv:2305.14325_, 2023.

Christina Fang, Jeho Lee, and Melissa A. Schilling. Balancing exploration and exploitation through structural
design: The isolation of subgroups and organizational learning. _Organization_ _Science_, 21(3):625–642, 2010. doi:
10.1287/orsc.1090.0468.

Alhussein Fawzi, Matej Balog, Aja Huang, Thomas Hubert, Bernardino Romera-Paredes, Mohammadamin Barekatain,

Alexander Novikov, Francisco J. R. Ruiz, Julian Schrittwieser, Grzegorz Swirszcz, David Silver, Demis Hassabis,
and Pushmeet Kohli. Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning. _Nature_,
610:47–53, 2022. doi: 10.1038/s41586-022-05172-4.

William Feller. _An_ _Introduction_ _to_ _Probability_ _Theory_ _and_ _Its_ _Applications_, volume II. Wiley, New York, 2nd edition,

1971.

Shengyu Feng, Weiwei Sun, Shanda Li, Ameet Talwalkar, and Yiming Yang. FrontierCO: Real-world and large-scale

evaluation of machine learning solvers for combinatorial optimization, 2025. [https://arxiv.org/abs/2505.16952.](https://arxiv.org/abs/2505.16952)

Walter Fontana, Peter F. Stadler, Erich G. Bornberg-Bauer, Thomas Griesmacher, Ivo L. Hofacker, Manfred Tacker,

Pedro Tarazona, Edward D. Weinberger, and Peter Schuster. RNA folding and combinatory landscapes. _Physical_
_Review_ _E_, 47(3):2083–2099, 1993. doi: 10.1103/PhysRevE.47.2083.

Yonatan Gideoni, Sebastian Risi, and Yarin Gal. Simple baselines are competitive with code evolution. _arXiv_ _preprint_

_arXiv:2602.16805_, 2026.

Akshat Gupta, Jermaine Lei, Alexander Lu, Gopala Anumanchipalli, and Leshem Choshen. Automated discovery has

no universally superior harness, 2026. [https://arxiv.org/abs/2607.18235.](https://arxiv.org/abs/2607.18235)

W. K. Hastings. Monte Carlo Sampling Methods Using Markov Chains and Their Applications. _Biometrika_, 57(1):

97–109, 1970. doi: 10.1093/biomet/57.1.97.

Sirui Hong, Mingchen Zhuge, Jonathan Chen, Xiawu Zheng, Yuheng Cheng, Ceyao Zhang, Jinlin Wang, Zili Wang,

Steven Ka Shing Yau, Zijuan Lin, Liyang Zhou, Chenyu Ran, Lingfeng Xiao, Chenglin Wu, and Jürgen Schmidhuber.

38

MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework. In _The_ _Twelfth_ _International_ _Conference_
_on_ _Learning_ _Representations_, 2024.

Qinglong Hu and Qingfu Zhang. Partition to evolve: Niching-enhanced evolution with LLMs for automated algorithm

discovery. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 38:154771–154817, 2026.

Koji Hukushima and Koji Nemoto. Exchange Monte Carlo method and application to spin glass simulations. _Journal_

_of_ _the_ _Physical_ _Society_ _of_ _Japan_, 65(6):1604–1608, 1996. doi: 10.1143/JPSJ.65.1604.

Yuki Imajuku, Kohki Horie, Yoichi Iwata, Kensho Aoki, Naohiro Takahashi, and Takuya Akiba. ALE-bench: A

benchmark for long-horizon objective-driven algorithm engineering. In _Advances_ _in_ _Neural_ _Information_ _Processing_
_Systems,_ _Datasets_ _and_ _Benchmarks_ _Track_, 2025. [https://arxiv.org/abs/2506.09050.](https://arxiv.org/abs/2506.09050)

Yuichi Inoue, Kou Misaki, Yuki Imajuku, So Kuroki, Taishi Nakamura, and Takuya Akiba. Wider or deeper? Scaling

LLM inference-time compute with adaptive branching tree search. _arXiv_ _preprint_ _arXiv:2503.04412_, 2025.

Kunal Jha, Gonçalo Faria, Shuyue Stella Li, Scott Geng, Faeze Brahman, Noah A. Smith, Yulia Tsvetkov, Max

Kleiman-Weiner, and Natasha Jaques. s [3] : Simple scaling of swarms via cooperative multi-agent RL. _Preprint_, 2026.
[https://scalingswarms.com.](https://scalingswarms.com)

Liwei Jiang, Yuanjun Chai, Margaret Li, Mickel Liu, Raymond Fok, Nouha Dziri, Yulia Tsvetkov, Maarten Sap,

et al. Artificial hivemind: The open-ended homogeneity of language models (and beyond). In _Advances_ _in_ _Neural_
_Information_ _Processing_ _Systems_ _(NeurIPS),_ _Datasets_ _and_ _Benchmarks_ _Track_, 2025a. [https://arxiv.org/abs/2510.](https://arxiv.org/abs/2510.22954)
[22954.](https://arxiv.org/abs/2510.22954)

Zhengyao Jiang, Dominik Schmidt, Dhruv Srikanth, Dixing Xu, Ian Kaplan, Deniss Jacenko, and Yuxiang Wu. AIDE:

AI-driven exploration in the space of code, 2025b. [https://arxiv.org/abs/2502.13138.](https://arxiv.org/abs/2502.13138)

Andrej Karpathy. autoresearch: AI agents running research on single-GPU nanochat training automatically. GitHub

repository, 2026. [https://github.com/karpathy/autoresearch.](https://github.com/karpathy/autoresearch) Accessed 2026-10-27.

Stuart A. Kauffman. _The_ _Origins_ _of_ _Order:_ _Self-Organization_ _and_ _Selection_ _in_ _Evolution_ . Oxford University Press,

1993.

Stuart A. Kauffman and Simon Levin. Towards a general theory of adaptive walks on rugged landscapes. _Journal_ _of_

_Theoretical_ _Biology_, 128(1):11–45, 1987. [https://pubmed.ncbi.nlm.nih.gov/3431131/.](https://pubmed.ncbi.nlm.nih.gov/3431131/)

Stuart A. Kauffman and Edward D. Weinberger. The NK model of rugged fitness landscapes and its application to

maturation of the immune response. _Journal_ _of_ _Theoretical_ _Biology_, 141(2):211–245, 1989. [https://pubmed.ncbi.](https://pubmed.ncbi.nlm.nih.gov/2632988/)
[nlm.nih.gov/2632988/.](https://pubmed.ncbi.nlm.nih.gov/2632988/)
