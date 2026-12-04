> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What makes transfer work, limitations, and conclusion
**In one sentence:** Paired-history transfer depends on support coverage, neighborhood locality-vs-noise trade-offs, and execution repetitions, and SKILL DELTA uses it to improve success over random activation mainly by allocating skills across task groups, with reuse-dependent deployment costs and representation limits.
## Key points
- Fixed within-family, cosine-weighted k = 6 scores with each target excluded from support underlie the Figure 3 success–token trade-off sweeps, with stars at default (η = 0) and triangles at the highest retrospectively found success.
- Larger within-family support pools generally help ToolQA and MedCalc-Bench by providing closer neighbors and reducing the coverage term Lρw, while LogicBench varies across agents and need not improve monotonically.
- Neighborhood size trades noise against locality: ToolQA favors intermediate neighborhoods, while MedCalc-Bench and LogicBench show agent-dependent minima or gains from broader pooling because larger effective support reduces execution noise but can increase ρw.
- With neighborhoods fixed, increasing execution repetitions r reduces gain MAE in all nine Figure 4 panels with diminishing returns, consistent with the r−1/2 noise term that improves support-gain precision while leaving coverage and representation unchanged.
- Representation limits prediction: TF–IDF yields higher gain-sign AUROC on three of five Qwen-Turbo benchmarks, with BigCodeBench rising from 0.527 to 0.582 under the same paired history, and semantic similarity alone need not preserve skill-benefit similarity.
- Deployment reuses paired evaluation records for repeated execution under stable agent/skill conditions; reported token savings exclude bank construction, target encoding, and retrieval, and agent or skill changes require rechecking the bank.
- Across five benchmarks and three agents, selection improves success over random activation at the same expected skill-use rate, mainly from allocation across task groups with the clearest additional within-group value on ToolQA.
---
## Figure 3: Success–token trade-offs
**Covers:** Figure 3 caption and sweep setup

Success vs tokens saved (%) sweeps use "Fixed within-family, cosine-weighted k = 6 scores with each target excluded from support. Stars mark the default (η = 0); triangles mark the highest success found retrospectively in each sweep."

## Figure 4 and RQ3: What makes transfer work?
**Covers:** Section 4.3.3, Figure 4 (support n, neighbors k, repetitions r; Gain MAE)

Figure 4 plots "Gain MAE (lower is better) against fixed targets while varying support-pool size (top), neighbors (middle), or execution repetitions (bottom)" across "three benchmarks and three models" (ToolQA, MedCalc-Bench, LogicBench × Qwen-Turbo, GLM-5.3-Flash, DeepSeek-V4-Flash), where "The rows probe coverage, aggregation, and execution noise in Equation (5), using held-out gain MAE."

| Factor | Claim in chunk |
|---|---|
| Support size n | "Larger within-family pools generally help ToolQA and MedCalc-Bench; LogicBench varies across agents and need not improve monotonically." "Additional candidates can provide closer neighbors and reduce the coverage term Lρw." Value "depends on whether they improve the selected neighborhood and preserve relevant skill-effect structure." |
| Neighborhood size k | "ToolQA favors intermediate neighborhoods; MedCalc-Bench and LogicBench show agent-dependent minima or gains from broader pooling." Mechanism: "adding neighbors reduces execution noise through larger effective support, but can increase ρw by including tasks with different effects." |
| Repetitions r | "increasing repetitions reduces MAE in all nine panels, with smaller improvements at each step. This is consistent with the r−1/2 noise term: repetition improves support-gain precision while leaving coverage and representation unchanged." |

## Related work
**Covers:** Section 5

- "Skills, retrieval, and adaptive augmentation. Skill research also studies testing and coverage (Wang et al., 2026; Tan et al., 2026). Tool retrieval (Shi et al., 2025) and adaptive augmentation address which external resources to retrieve and when to use them (Schick et al., 2023; Asai et al., 2024; Jeong et al., 2024)."
- "Instance-wise performance and heterogeneous effects. Algorithm selection and meta-learning predict task-specific performance (Rice, 1976; Xu et al., 2008; Mısır & Sebag, 2017; Achille et al., 2019); performance-prediction methods estimate missing model–dataset entries (Zhao et al., 2025; Maia Polo et al., 2024; Wu et al., 2026)."
- "Heterogeneous-effect estimation and policy learning connect incremental outcomes to decisions (Shalit et al., 2017; Nie & Wager, 2021; Athey et al., 2019; Diemert et al., 2021; Zhou et al., 2023). Two-response estimators predict the mean outcome under each condition and take the difference (Künzel et al., 2019); shared local weights recover our signed-gain estimator."
- "Agent tasks can be repeated under both conditions, allowing us to study how precisely these differences can be measured and transferred to new tasks."
- "Transfer and selective decisions. Domain adaptation studies coverage and conditional shift (Peyré & Cuturi, 2019; Courty et al., 2017; Redko et al., 2017; Koc et al., 2025), while selective and conformal prediction formalize uncertainty (El-Yaniv & Wiener, 2010; Lei et al., 2018). We connect the coverage and precision of paired history to skill-use decisions."

## Discussion and limitations
**Covers:** Section 6

- "What limits prediction? Representation matters: TF–IDF yields higher gain-sign AUROC on three of the five Qwen-Turbo benchmarks, with BigCodeBench rising from 0.527 to 0.582 under the same paired history (Table 4)."
- "Semantic similarity alone need not preserve similarity in skill benefit."
- "BigCodeBench's sparse groups and heterogeneous skill bundles may also constrain local evidence (Section C). Its natural-shift panel further shows a success gain over Always-off while task-level ranking weakens (Section D)."
- "Deployment cost. A practical use case is repeated task execution under stable agent and skill conditions, where paired evaluation records can be reused for incoming tasks."
- "Reported token savings cover execution and exclude bank construction, target encoding, and retrieval. Collecting a bank from scratch adds an investment whose value depends on reuse; agent or skill changes require rechecking its evidence. This makes history availability and reuse central to deployment."

## Conclusion
**Covers:** Section 7

- "SKILL DELTA predicts whether a supplied skill improves a fixed agent's chance of success before execution. Our analysis explains when paired history supports this transfer."
- "Across five benchmarks and three agents, the resulting selection improves success over random activation at the same expected skill-use rate."
- "The gains arise mainly from allocation across task groups, with the clearest additional within-group value on ToolQA."
- "Paired history can therefore guide which kinds of tasks receive a skill, even where finer task selection is weak."
