> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Noah Shinn, Federico Cassano, Edward Berman — References Tail, Per-Task Results and Reproduction Details
**In one sentence:** This tail chunk lists six references (Reflexion, Voyager, Experimentation in Software Engineering, SWE-agent, ReAct, RepoCoder) and gives Appendix B per-task pass-rates with full-suite invocation counts plus Appendix C reproduction artifacts and repository link.
## Key points
- The chunk cites Shinn et al. 2023 Reflexion (NeurIPS, ArXiv:2303.11366) as verbal reinforcement learning for language agents.
- The chunk cites Wang et al. 2023 Voyager (TMLR, ArXiv:2305.16291) as an open-ended embodied agent with large language models.
- The chunk cites Wohlin et al. 2012 Experimentation in Software Engineering (Springer) and Yang et al. 2024 SWE-agent (NeurIPS, ArXiv:2405.15793).
- The chunk cites Yao et al. 2023 ReAct (ICLR, ArXiv:2210.03629) and Zhang et al. 2023 RepoCoder (EMNLP, ArXiv:2303.12570).
- Figure 2 plots per-task pass-rates for both agents, with complete per-task pass/fail counts in supplementary `results summary.csv` alongside `experiment full.db`.
- Opshin full-suite test runs report blind full-suite pytest counts (NONE / mean-context): task 595 2.50/0.75, task 605 1.20/1.25, task 610 2.50/0.67, task 616 9.33/6.25.
- Three of four tasks run fewer full-suite invocations under context while task 605 runs counter to the trend.
- The authors release the harness, context-injection strategies (NONE/ALWAYS ON/SELECTIVE), safety layer, task specs, analysis code, 291-run ablation dataset (288 evaluated cells), 36-cell probe (`experiment full.db`, `probe codex.db`, `probe claude.db`), and `results summary.csv` at `https://github.com/codeprakhar25/context-files-coding-agents`, with raw transcripts available on request.
---
## References cited
| Citation in chunk | Venue / identifier as stated |
|---|---|
| Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. 2023. Reflexion: Language agents with verbal reinforcement learning. | In Advances in Neural Information Processing Systems (NeurIPS). ArXiv:2303.11366. |
| Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima Anandkumar. 2023. Voyager: An open-ended embodied agent with large language models. | Transactions on Machine Learning Research (TMLR); ArXiv:2305.16291. |
| Claes Wohlin, Per Runeson, Martin Höst, Magnus C. Ohlsson, Björn Regnell, and Anders Wesslén. 2012. Experimentation in Software Engineering. | Springer. |
| John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press. 2024. SWE-agent: Agent-computer interfaces enable automated software engineering. | In Advances in Neural Information Processing Systems (NeurIPS). ArXiv:2405.15793. |
| Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. ReAct: Synergizing reasoning and acting in language models. | In International Conference on Learning Representations (ICLR). ArXiv:2210.03629. |
| Fengji Zhang, Bei Chen, Yue Zhang, Jacky Keung, Jin Liu, Daoguang Zan, Yi Mao, Jian-Guang Lou, and Weizhu Chen. 2023. RepoCoder: Repository-level code completion through iterative retrieval and generation. | In Conference on Empirical Methods in Natural Language Processing (EMNLP). ArXiv:2303.12570. |

## B Per-Task Results
**Covers:** Appendix B Per-Task Results

> "Figure 2 plots per-task pass-rates for both agents. The complete per-task pass/fail counts are available in the supplementary material (results summary.csv) alongside the experiment full.db SQLite database."

| Task | Blind full-suite pytest counts (NONE / mean-context) |
|---|---|
| 595 | 2.50 / 0.75 |
| 605 | 1.20 / 1.25 |
| 610 | 2.50 / 0.67 |
| 616 | 9.33 / 6.25 |

> "Three of four tasks run fewer full-suite invocations under context; task 605 runs counter to the trend."

## C Reproduction and Data Availability
**Covers:** Appendix C Reproduction and Data Availability

> "We release the full experimental harness, the context-injection strategy implementations (NONE/ALWAYS ON/SELECTIVE), the defense-in-depth safety layer, the task specifications, the statistical analysis code, the 291-run ablation dataset (288 evaluated cells) and 36-cell probe (experiment full.db, probe codex.db, probe claude.db), and an aggregated per-cell results table (results summary.csv)."

> "Raw agent transcripts are available from the authors on request."

Repository as stated:

`https://github.com/codeprakhar25/context-files-coding-agents`

Commands as stated:

```
# Requires: experiment_full.db
python3 power_analysis.py experiment_full.db codex
python3 power_analysis.py experiment_full.db claude_code
python3 efficiency_stats_correct.py
```

**Covers:** References tail (Shinn et al. through Zhang et al.) + Appendix B Per-Task Results + Appendix C Reproduction and Data Availability
