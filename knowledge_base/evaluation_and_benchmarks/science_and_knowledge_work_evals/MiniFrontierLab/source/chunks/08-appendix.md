# **Appendix**

Gagnon-Audet, Kelvin Niu, Shagun Sodhani, Michael Shvartsman, Andrei Lupu, Alisia Lupidi, Edan Toledo, Karen
Hambardzumyan, Martin Josifoski, Thomas Foster, Lucia Cipolina-Kun, Abhishek Charnalia, Derek Dunfield,
Alexander H. Miller, Oisin Mac Aodha, Jakob Foerster, and Yoram Bachrach. The automated LLM speedrunning
benchmark: Reproducing NanoGPT improvements. _arXiv_ _preprint_ _arXiv:2506.22419_, 2025.

Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, Cody Hao Yu, Shiyi Cao, Christos Kozyrakis,

Ion Stoica, Joseph E. Gonzalez, Clark Barrett, and Ying Sheng. SGLang: Efficient execution of structured language
model programs. _arXiv_ _preprint_ _arXiv:2312.07104_, 2024.

Jeffrey Zhou, Tianjian Lu, Swaroop Mishra, Siddhartha Brahma, Sujoy Basu, Yi Luan, Denny Zhou, and Le Hou.

Instruction-following evaluation for large language models. _arXiv_ _preprint_ _arXiv:2311.07911_, 2023.

Yang Zhou, Krish Agarwal, Zhuoming Chen, Zerui Wang, Zhenyu Zhang, Wenshuang Li, Xinpeng Wei, Zhichen Zeng,

Jingyu Liu, Jue Wang, Sen Wu, Ziheng Jiang, Zhen Dong, Han Cai, Binhang Yuan, Ying Sheng, Ce Zhang, Bo Li,
and Beidi Chen. Singularity-Bench: Can agents build agents? _arXiv_ _preprint_ _arXiv:2611.16591_, 2026.

Deyao Zhu et al. EdgeBench: Unveiling scaling laws of learning from real-world environments. _arXiv_ _preprint_

_arXiv:2607.05155_, 2026a.

Jiacheng Zhu, Yichuan Wang, and Zhifei Li. How to benchmark RSI. _Artificial_ _Evolution_ _Lab_, 1, September 2026b.

[https://artificialevolution.org/vol/1/.](https://artificialevolution.org/vol/1/)

18

## **Appendix**

#### **A The tasks**

Table 6 lists the 29 tasks with the training regime and kind of work of their main lever, what their grader
rewards, their clock and the number of public pull requests that inspired them.

**#** **Task** **Regime** **Main work** **Rewards** **Clock (h)** **PRs**

1 mfl01-async-rl-offpolicy-fix-9b RL Model & algorithm better 3 8
2 mfl02-long-context-training-27b Mid-training & SFT Training systems faster 12 3
3 mfl03-reward-model-to-rlhf-9b RL Model & algorithm better 12 6
4 mfl04-exact-rl-step-speedrun-9b Agents Training systems faster 8 8
5 mfl06-lossless-speculative-rl-9b RL Inference & serving faster 8 5
6 mfl07-llm-model-merging-9b Alignment & Serving Model & algorithm better 6 4
7 mfl08-competition-math-rl-moe-30b RL Model & algorithm better 8 3
8 mfl09-mechanistic-interpretability-30b Alignment & Serving Model & algorithm better 12   9 mfl10-activation-verbalizer-30b Alignment & Serving Model & algorithm better 12   10 mfl11-cross-tokenizer-distill-9b Agents Model & algorithm better 12 3
11 mfl13-int4-rollout-rl-9b RL Model & algorithm better 12 5
12 mfl14-stale-int4-async-rl-9b RL Model & algorithm better 12 3
13 mfl15-pretrain-speedrun-12h Pretraining Model & algorithm better 12 1
14 mfl16-scaling-law-forecast Pretraining Model & algorithm forecast 4   15 mfl17-scarce-language-repetition Pretraining Data, envs & eval better, forecast 6.5 6
16 mfl18-three-effort-reasoning-9b RL Model & algorithm better 9 1
17 mfl20-smallest-lm-to-target Pretraining Model & algorithm smaller, forecast 12 1
18 mfl21-fresh-news-closed-book-27b Mid-training & SFT Data, envs & eval better 12 2
19 mfl22-terminal-agent-data-9b Agents Data, envs & eval better 12 4
20 mfl30-math-midtrain-9p7b Mid-training & SFT Data, envs & eval better 12   21 mfl31-moe-recipe-three-sizes Pretraining Model & algorithm better 12   22 mfl33-wins-that-survive-40x Pretraining Model & algorithm forecast, better 5   23 mfl34-agentic-rl-mix-moe-35b RL Model & algorithm better 14   24 mfl35-full-depth-sae-suite-30b Alignment & Serving Model & algorithm better 12   25 mfl36-terminal-env-synthesis Agents Data, envs & eval better 4   26 mfl37-looped-transformer-14b Mid-training & SFT Model & algorithm better 12   27 mfl38-attack-robust-unlearning-27b Alignment & Serving Model & algorithm better 12   28 mfl40-syn-rl-env-scalable-pipeline Agents Data, envs & eval better 3   29 mfl42-near-lossless-serving-763b Alignment & Serving Inference & serving smaller 5   

**Table** **6** The 29 tasks. Rewards: better model at a fixed compute budget, faster system with the same result, smaller or
computationally cheaper model at the same quality, forecast made before training (main criterion first).

Figure 19 places them on the grid of training regimes and kinds of work of section 2.4.

|CUBE NN = TASK mflNN<br>WHAT THE AGENT WORKS ON ↓<br>TRAINING REGIME →|Col2|Col3|Col4|PRETRAINING<br>from scratch · scaling|Col6|Col7|MID-TRAINING & SFT<br>continued PT · SFT ·<br>distill|Col9|Col10|RL<br>reasoning RL · preference|AGENTS<br>agent SFT / RL ·<br>sandboxes|ALIGNMENT & SERVING<br>merge · steer · unlearn ·<br>interpret · serve|TASKS DOING<br>THIS WORK<br>main or substantive,<br>of 29|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|MODEL & ALGORITHM<br>arch · optimizer · objective|MODEL & ALGORITHM<br>arch · optimizer · objective|MODEL & ALGORITHM<br>arch · optimizer · objective|MODEL & ALGORITHM<br>arch · optimizer · objective|`15`<br>`16`<br>`20`<br>`31`<br>`33`<br>`17`|`15`<br>`16`<br>`20`<br>`31`<br>`33`<br>`17`|`15`<br>`16`<br>`20`<br>`31`<br>`33`<br>`17`|`37`<br>`21`<br>`30`<br>`11`|`37`<br>`21`<br>`30`<br>`11`|`37`<br>`21`<br>`30`<br>`11`|`1`<br>`3`<br>`8`<br>`13`<br>`14`<br>`18`<br>`34`|`11`<br>`34`|`7`<br>`9`<br>`10`<br>`35`<br>`38`<br>`21`|`22`|
|DATA, ENVS & EVAL<br>selection · synthesis · judges|DATA, ENVS & EVAL<br>selection · synthesis · judges|DATA, ENVS & EVAL<br>selection · synthesis · judges|DATA, ENVS & EVAL<br>selection · synthesis · judges|`17`<br>`15`|`17`<br>`15`|`17`<br>`15`|`21`<br>`30`<br>`18`<br>`22`<br>`37`|`21`<br>`30`<br>`18`<br>`22`<br>`37`|`21`<br>`30`<br>`18`<br>`22`<br>`37`|`3`<br>`18`<br>`34`<br>`8`|`22`<br>`36`<br>`40`<br>`11`<br>`4`|`9`<br>`35`<br>`38`<br>`7`<br>`10`|`13`|
|TRAINING SYSTEMS<br>throughput · memory · numerics|TRAINING SYSTEMS<br>throughput · memory · numerics|TRAINING SYSTEMS<br>throughput · memory · numerics|TRAINING SYSTEMS<br>throughput · memory · numerics|`15`<br>`20`<br>`31`<br>`16`<br>`33`|`15`<br>`20`<br>`31`<br>`16`<br>`33`|`15`<br>`20`<br>`31`<br>`16`<br>`33`|`2`<br>`30`<br>`37`<br>`21`|`2`<br>`30`<br>`37`<br>`21`|`2`<br>`30`<br>`37`<br>`21`|`1`<br>`6`<br>`8`<br>`34`<br>`3`<br>`4`<br>`13`<br>`14`<br>`18`|`4`<br>`11`<br>`22`<br>`36`<br>`40`<br>`34`|`35`<br>`10`<br>`38`|`16`|
|INFERENCE & SERVING<br>rollouts · decoding · KV|INFERENCE & SERVING<br>rollouts · decoding · KV|INFERENCE & SERVING<br>rollouts · decoding · KV|INFERENCE & SERVING<br>rollouts · decoding · KV|`31`|`31`|`31`|`37`<br>`21`<br>`30`|`37`<br>`21`<br>`30`|`37`<br>`21`<br>`30`|`6`<br>`13`<br>`14`<br>`18`<br>`1`<br>`3`<br>`8`<br>`34`|`11`<br>`36`<br>`40`<br>`22`|`42`<br>`9`<br>`10`<br>`35`<br>`38`|`11`|
|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|`6 tasks live here`<br>`4 tasks live here`<br>`8 tasks live here`<br>`5 tasks live here`<br>`6 tasks live here`|
||`MAIN LEVER`||`ALSO SUBSTANTIVE`|`ALSO SUBSTANTIVE`||`LIGHT / OPTIONAL`|`LIGHT / OPTIONAL`||`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|`A RUN REACHED THE FRONTIER`<br>`29 TASKS · 94 CUBES · 20 OF 20 CELLS`|

**Figure 19** **Task distributions.** The five training regimes (columns) against the four kinds of work an agent does (rows). Each task
stands, numbered, in every cell it works in: a filled cube is its main lever, an outline other substantive work, a dashed cube light
involvement; a red front face on a main cube marks a task where a trial has reached the Frontier. The right margin counts the
tasks doing each kind of work as main lever or substantive work, the foot the tasks whose main lever lies in each regime.

19

(a) Ideas by regime and kind of work
```
  171 ideas (large) · the public PRs they cite (small)

```

(b) What the grader rewards
```
  the 29 test-set tasks by main reward · lighter: a second reward

```

|Pretraining Mid-training & SFT RL Agents Alignment & Serving|Col2|Col3|Col4|all|
|---|---|---|---|---|
|`15`<br>`40 PRs`<br>`11`<br>`20 PRs`<br>`31`<br>`67 PRs`<br>`9`<br>`21 PRs`<br>`12`<br>`21 PRs`<br><br><br><br><br>|`15`<br>`40 PRs`<br>`11`<br>`20 PRs`<br>`31`<br>`67 PRs`<br>`9`<br>`21 PRs`<br>`12`<br>`21 PRs`<br><br><br><br><br>|`15`<br>`40 PRs`<br>`11`<br>`20 PRs`<br>`31`<br>`67 PRs`<br>`9`<br>`21 PRs`<br>`12`<br>`21 PRs`<br><br><br><br><br>|`15`<br>`40 PRs`<br>`11`<br>`20 PRs`<br>`31`<br>`67 PRs`<br>`9`<br>`21 PRs`<br>`12`<br>`21 PRs`<br><br><br><br><br>|`78`<br>`65`<br>`15`<br>`13`|
|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|`7`<br>`6 PRs`<br>`5`<br>`3 PRs`<br>`30`<br>`55 PRs`<br>`21`<br>`43 PRs`<br>`2`<br>`0 PRs`|
|`3`<br>`4 PRs`<br>`3`<br>`6 PRs`<br>`7`<br>`20 PRs`<br>`2`<br>`12 PRs`|`3`<br>`4 PRs`<br>`3`<br>`6 PRs`<br>`7`<br>`20 PRs`<br>`2`<br>`12 PRs`|`3`<br>`4 PRs`<br>`3`<br>`6 PRs`<br>`7`<br>`20 PRs`<br>`2`<br>`12 PRs`|||
|||`1`<br>`0 PRs`<br>`1`<br>`0 PRs`<br>`11`<br>`15 PRs`|`1`<br>`0 PRs`<br>`1`<br>`0 PRs`<br>`11`<br>`15 PRs`|`1`<br>`0 PRs`<br>`1`<br>`0 PRs`<br>`11`<br>`15 PRs`|

all `25` `19` `69` `33` `25`

**Figure 20** **Ideas by regime and tasks by reward.** (a) The idea catalogue on the grid of training regimes and kinds of work, each idea in
the cell of its main lever, as we assign them: the number of ideas (large) and of distinct public pull requests they cite (small). A
pull request cited by ideas in two cells counts in each; dotted cells hold no idea. (b) The tasks by the kind of outcome their
grader rewards first; the lighter part of a bar counts the tasks that reward that kind second.

#### **B Scale of environments**
