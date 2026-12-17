# **Appendix Table of Contents**

_of_ _the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, volume 306 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_,

pages 141739–141766. PMLR, 06–11 Jul 2026a. [https://proceedings.mlr.press/v306/xu26au.html.](https://proceedings.mlr.press/v306/xu26au.html)

Jinyu Xu, Yi Sun, Jiangling Zhang, Qing Xie, Daomin Ji, Zhifeng Bao, Jiachen Li, Yanchun Ma, and Yongjian

Liu. A sketch+text composed image retrieval dataset for Thangka. In _Proceedings_ _of_ _the_ _49th_ _International_ _ACM_
_SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_ _Information_ _Retrieval_, SIGIR ’26, pages 3498–3505, New York,
NY, USA, 2026b. Association for Computing Machinery. ISBN 9798400725999. doi: 10.1145/3805712.3808581.
[https://doi.org/10.1145/3805712.3808581.](https://doi.org/10.1145/3805712.3808581)

Zhe Xu, Kun Wei, Xu Yang, and Cheng Deng. Exploiting intrinsic multilateral logical rules for weakly supervised

natural language video localization. In _Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_
_Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 4511–4521, 2024.

John Yang, Akshara Prabhakar, Karthik Narasimhan, and Shunyu Yao. InterCode: Standardizing and benchmarking

interactive coding with execution feedback. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 36:23826–23854,
2023.

John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press.

SWE-agent: Agent-computer interfaces enable automated software engineering. _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, 37:50528–50652, 2024a.

Xiao Yang, Kai Sun, Hao Xin, Yushi Sun, Nikita Bhalla, Xiangsen Chen, Sajal Choudhary, Rongze Daniel Gui,

Ziran Will Jiang, Ziyu Jiang, Lingkun Kong, Brian Moran, Jiaqi Wang, Yifan Ethan Xu, An Yan, Chenyu Yang,
Eting Yuan, Hanwen Zha, Nan Tang, Lei Chen, Nicolas Scheffer, Yue Liu, Nirav Shah, Rakesh Wanga, Anuj Kumar,
Wen tau Yih, and Xin Luna Dong. CRAG  - comprehensive RAG benchmark. _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, 37:10470–10490, 2024b.

Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William Cohen, Ruslan Salakhutdinov, and Christopher D

Manning. HotpotQA: A dataset for diverse, explainable multi-hop question answering. In _Proceedings_ _of_ _the_ _2018_
_Conference_ _on_ _Empirical_ _Methods_ _in_ _Natural_ _Language_ _Processing_, pages 2369–2380, 2018.

Zhongyu Yang, Wei Pang, and Yingfang Yuan. XR: Cross-modal agents for composed image retrieval. In _Proceedings_

_of_ _the_ _ACM_ _Web_ _Conference_ _2026_, pages 2071–2082, 2026.

Z.ai. GLM-5.3 and GLM-5.3-Flash release notes, 2026. [https://docs.z.ai/release-notes/new-released.](https://docs.z.ai/release-notes/new-released)

17

Shaoqiu Zhang, Yuhang Wang, Jialiang Liang, Yuling Shi, Wenhao Zeng, Maoquan Wang, Shilin He, Ningyuan Xu,

Siyu Ye, Kai Cai, and Xiaodong Gu. SWE-Explore: Benchmarking how coding agents explore repositories. _arXiv_
_preprint_ _arXiv:2606.07297_, 2026.

Xinyu Zhang, Nandan Thakur, Odunayo Ogundepo, Ehsan Kamalloo, David Alfonso-Hermelo, Xiaoguang Li, Qun Liu,

Mehdi Rezagholizadeh, and Jimmy Lin. MIRACL: A multilingual retrieval dataset covering 18 diverse languages.
_Transactions_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_, 11:1114–1131, 2023.

Wenting Zhao, Nan Jiang, Celine Lee, Justin Chiu, Claire Cardie, Matthias Gallé, and Alexander Rush. Commit0:

Library generation from scratch. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025.

Dawei Zhu, Rui Meng, Jiefeng Chen, Sujian Li, Tomas Pfister, and Jinsung Yoon. DocLens: A tool-augmented

multi-agent framework for long visual document understanding. In _Proceedings_ _of_ _the_ _64th_ _Annual_ _Meeting_ _of_ _the_
_Association_ _for_ _Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 26804–26829, 2026.

18

### **Appendix Table of Contents**

**A** **Overview** **and** **Provenance** **of** **Search-Engine** **Bench** **Tasks** **20**


A.1 Task Overview and Provenance . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20


A.2 Domain Coverage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23


**B** **Task** **Construction** **Pipeline** **24**


B.1 Candidate Sourcing and Specification Design . . . . . . . . . . . . . . . . . . . . . . . . . . . 24


B.2 Expert Screening and Deduplication Criteria . . . . . . . . . . . . . . . . . . . . . . . . . . . 24


B.3 Task Implementation, Verifier Validation, and Pilot Trials . . . . . . . . . . . . . . . . . . . . 25


**C** **Environment** **Configurations,** **Resource** **Budgets,** **and** **Scoring** **Specifications** **25**


C.1 Shared Container Stack and Network Isolation . . . . . . . . . . . . . . . . . . . . . . . . . . 28


C.2 Designated Submission API Models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29


C.3 Stage 2 Verifier Judges . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29


C.4 Scoring Heterogeneity and Aggregation Robustness . . . . . . . . . . . . . . . . . . . . . . . . 31


C.5 Statistical Uncertainty and Paired Significance Testing . . . . . . . . . . . . . . . . . . . . . . 32


C.6 Category-Level Breakdowns . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33


**D** **Model** **and** **Harness** **Configurations** **35**


**E** **Examples** **of** **Trajectory** **Bottlenecks** **36**


E.1 Matching the Search Output to the Task . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 36


E.2 Optimizing End-to-End Performance under Constraints . . . . . . . . . . . . . . . . . . . . . 37


E.3 Learning from Experimental Feedback . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38


E.4 Generalization beyond Public Validation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39


**F** **Task-Level** **Scores** **40**


**G** **Prompts** **for** **Trajectory** **Bottleneck** **Analysis** **41**


G.1 Stage 1: Single-Trajectory Diagnosis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41


G.2 Stage 2: Cross-Report Bottleneck Synthesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42


G.3 Stage 3: Multi-Judge Trajectory Scoring . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 42


19
