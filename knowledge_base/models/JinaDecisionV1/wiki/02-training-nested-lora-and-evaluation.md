> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Training, nested LoRA averaging, and evaluation
**In one sentence:** Averaging three nested LoRA arms trained on the *same* mixture — with marker/attention kept at the unweighted mean of three runs, dense MLP at 2/3 of the mean of two runs, and routed experts at 1/3 of a single run — beats every single arm, whereas across *different* mixtures weight averaging does not replace joint co-training, which reaches 69.81 on Decision Index 0.3 and 82.3 on the security index versus 67.00 DI / 82.0 SI for the best sequential-chain security model.

## Key points
- Equation 4, $\bar{\theta} = \theta_0 + \frac{1}{3}(\Delta_A + \Delta_M + \Delta_E)$, combines model-soup averaging (Wortsman et al., 2022) with group-scaled task arithmetic (Ilharco et al., 2023): marker and attention parameters take the unweighted mean of three runs, dense MLP parameters keep 2/3 of the mean of two runs, and routed expert parameters keep 1/3 of a single run.
- Because routing layers remain frozen and only the Experts arm adapts routed expert weights, averaging preserves a shared routing basis and never combines conflicting expert updates; the implicit shrinkage damps drift in the 496M-parameter expert matrices while reducing run-to-run variance on the shared projections.
- Training proceeds in stages: marker alignment (backbone frozen; one run trains only the new parameters), general adaptation of the three nested arms on one shared general mixture, then either a sequential chain of specialties or a joint stage on one mixture for every arm.
- Failure-mode data are kept only when a manual review found a real model error *and* pplx-decider-v1.3 led the authors' earlier model by more than five points on the corresponding public benchmark; no evaluation item is copied into training, and every candidate state's decoded, normalized, hashed form is checked against evaluation items before use.
- Marker augmentation applies to 60% of training rows: choice options may be permuted (keeping the last option fixed) and tagged with a sampled set of markers in inventory order, ordinal rows may use evenly spaced marker IDs, and binary rows may swap the yes and no blocks; the remaining rows use the inference layout.
- Evaluation uses Public Decision Index 0.3 (text suite, *balanced skill* metric, 37 headline benchmarks in five areas, area scores weighted on a 0–100 scale; each archived run completed all 140,620 scored rows) and a self-assembled security benchmark (96 dataset–question-type entries from 30 source repositories, grouped into 69 dataset families and 14 tasks, with 56,670 rows).
- The 1:1:1 linear merge beats every single LoRA arm across all four stages in Table 2 (+0.4 to +1.6) and outperforms a 3-arm output probability ensemble on every Decision Index stage (28.7, 34.3, and 36.3); unshrunk task arithmetic drops General-stage skill by 2.6 points (30.6 to 28.0).
- Post-hoc merging across different mixtures stays inside the convex hull of its parents and dilutes narrow skills, while single-stage joint co-training from start reaches 69.81 DI and 82.3 SI at 5,000 steps with negligible drift across the 30 non-targeted benchmarks.

---
## Equation 4: the nested averaging formula

$$\bar{\theta} = \theta_0 + \frac{1}{3}\left[(\Delta)_A + (\Delta)_M + (\Delta)_E\right] \qquad (4)$$

> "Because the adapted subsets are nested, Equation 4 combines model-soup averaging (Wortsman et al., 2022) with group-scaled task arithmetic (Ilharco et al., 2023): marker and attention parameters take the unweighted mean of three runs, dense MLP parameters keep [2] 3 [of the mean of two runs,] and routed expert parameters keep [1] 3 [of a single run.]"

> "Because routing layers remain frozen and only the Experts arm adapts routed expert weights, averaging preserves a shared routing basis and never combines conflicting expert updates. This implicit shrinkage damps drift in the 496M-parameter expert matrices while reducing run-to-run variance on the shared projections. Section 4 compares the individual arms against their merge."

## 3.3. Stages and data

### Marker alignment

The backbone stays frozen. Each input marker is initialized from the mean pretrained embedding, and the marker head from the mean pretrained output row plus Gaussian noise scaled by the per-coordinate standard deviation. One run trains only these new parameters, and the three nested arms start from this checkpoint.

### General adaptation

Three nested arms start from the aligned checkpoint and train on the same general mixture, which covers language, reasoning, retrieval, tool use, safety, and calibration, among other tasks. Their equal-weight average is the general merge.

### Domain adaptation

Training one specialty after another moves the shared weights toward the latest mixture and gives up skill on the earlier ones. Section 4 compares a chain of such specialties with the joint stage. The joint stage keeps one mixture for every arm: general decision data, filled in with additional security decisions, together with rehearsal of the earlier skills. The joint stage starts from the general-plus-arts checkpoint, a 3:1 average of a continued general merge and a separate arts adaptation (Appendix A), whereas the sequential chain branches from an earlier attention-only arts merge. Appendix A records the mixture shares and that adaptation.

### Failure-mode data

Public scores and a manual review identified three recurring errors: confusion between similar labels, action without adequate evidence, and misleading evidence. A category was kept only when that review found a real model error and pplx-decider-v1.3 led the authors' earlier model by more than five points on the corresponding public benchmark (Perplexity Research, 2026). The added rows are new examples of the selected error, and no evaluation item is copied into training. They come from a source training split, from the same program that builds the evaluation items run on new inputs, or from model-generated candidates that must parse and be unique. For example, home-appliance states use that program with new household and device identifiers. Before a row enters the mixture, its state is decoded, normalized, and hashed, and any state that matches an evaluation item is removed. The written subsets are checked again the same way (Appendix B).

### Marker augmentation

On 60% of training rows, choice options may be permuted (keeping the last option fixed) and tagged with a sampled set of markers in inventory order. Ordinal rows can use evenly spaced marker IDs without changing level order; binary rows can swap the yes and no blocks without changing their meaning. The remaining rows use the inference layout. Fixing the last choice preserves references such as "none of the above."

## 4. Evaluation

### 4.1. Protocol

**Public Decision Index 0.3.** The text suite and its *balanced skill* metric (Decision Index Contributors, 2026) are used; the Full leaderboard score additionally includes private tests and is not used here. The index combines 37 headline benchmarks in five areas. Its scorer accounts for unanswered and unsupported requests, corrects for chance or normalizes against the reference loss of each benchmark, and weights the area scores on a 0–100 scale (Appendix C). Choice uses the predicted label; binary decisions use a 0.5 threshold where the benchmark requires a hard label. The archived runs use matching suite manifests and each completed all 140,620 scored rows. Each system renders the requests with its own inference adapter.

**Security benchmark.** The tasks and scoring are organized into a security benchmark covering agent guardrails, policy and refusal, and security reasoning and triage. Version 1 uses only open-licence sources with official evaluation splits: 96 dataset–question-type entries from 30 source repositories, grouped into 69 dataset families and 14 tasks, with 56,670 rows that may share states. The reliable view of this version, evaluated with the calibrated serving temperatures, is reported. SI in Table 1 is the equal-weight mean of the 14 tasks: entries are averaged within dataset families, families within tasks, and tasks with equal weight. In the side-accuracy view, which gives SI, hard-label binary entries use side accuracy at 0.5; other entries use a type-specific chance-corrected competence (Appendix C). The competence view reports competence for every entry.

**Temperature fitting.** For the calibrated runs, one scalar temperature per question type is fit on a separate dataset disjoint from every benchmark, and that same fit is applied to every benchmark. The external runs use their own scoring implementations without this additional fit. The reported security scores use this fit; they are not a held-out estimate of probability calibration.

### 4.2. Results

#### Training stages

Table 1 lists the models along one training lineage and its two branches. The general merge scores 62.58, with arts its weakest area at 0.46; the arts adaptation lifts the index to 66.00 and that area to 0.58. From that shared start, the sequential chain trains one specialty after another; its best security model reaches SI 82.0 at a DI of 67.00, 0.52 below the best DI model of the chain. The joint run trains on one mixture for 5,000 steps from the same start and leads both columns: 69.81 on the index and 82.3 on SI, 0.3 above the security specialist.

*Table 1. Results of jina-decision-v1, its training stages, and external models. DI is the public text Decision Index 0.3. SI is the 14-task score on the security benchmark we assemble. Higher is better in both columns. Bold marks the best value per column; underline marks the best external system. The shaded row is jina-decision-v1. A dash means that model was not scored on that benchmark.*

| System | DI | SI |
|---|---|---|
| **Ours (calibrated)** | | |
| General merge | 62.58 | |
| General-plus-arts | 66.00 | 74.0 |
| Sequential (best DI) | 67.52 | |
| Sequential (best security) | 67.00 | 82.0 |
| **Open models** | | |
| pplx-decider-v1.3 (27B) | 69.70 | 74.4 |
| Clef (27B) | 60.80 | 70.2 |
| Strands Decider v2 (26B-A4B) | 69.00 | 72.4 |
| **Proprietary models** | | |
| Jev 1.14 | 60.69 | 70.1 |
| Microsoft-Decision-1.1 | 60.79 | 70.6 |
| Gemini Decision 1 [a] | 58.54 | 72.3 |
| GPT-6 Luna [a] | 47.33 | 67.6 |

[a] Security Index scored on answered rows only: Gemini declined 0.2% of rows and GPT-6 Luna 0.4%; declined rows are excluded from the score.

Blank cells above are blank in the chunk transcription. The joint run's scores (69.81 DI, 82.3 SI) are given in the prose quoted in the first paragraph of this subsection.

#### Nested LoRA ablation

*Table 2. Start checkpoint, single LoRA arms, and merges (1:1:1 unless noted) at $T = 1$. DI subset: mean skill over 41 datasets (6,486 rows); Security: mean competence over 18 public lanes (both chance-corrected). Best single arm is italicized; overall best is bold. Stratified paired bootstrap ($p < 0.05$): [†] above best single arm; [‡] below 1:1:1 merge.*

| Stage | Metric | Start | Attn | MLP | Exp. | Merge |
|---|---|---|---|---|---|---|
| General | DI subset | 20.3 | *29.0* | 28.5 | 27.7 | **30.6** [†] |
| | 2-way merge (MLP + Exp.) | | | | | 30.3 |
| | Unshrunk task arithmetic | | | | | 28.0 [‡] |
| | Security 18-lane comp. | 51.1 | 59.9 | 59.5 | *60.0* | **61.0** [†] |
| Sequential | DI subset | 32.7 | 33.6 | 34.2 | *34.6* | **35.0** |
| Joint | DI subset | 34.2 | 35.9 | 35.6 | *36.7* | **37.1** |

Table 2 compares single LoRA arms against their 1:1:1 linear merge at $T = 1$ on a 6,486-row Decision Index subset and 18 public security lanes. The best single arm shifts by stage: Attention leads the long General stage (29.0 vs. 27.7 for Experts), whereas Experts leads the shorter domain stages. The linear merge beats every single arm across all four stages (+0.4 to +1.6) and also outperforms a 3-arm output probability ensemble on every Decision Index stage (28.7, 34.3, and 36.3).

Two General-stage controls isolate the mechanism. Replacing the linear merge with unshrunk task arithmetic over the same three checkpoints, which keeps the 1/3 attention mean but leaves MLP and expert deltas unscaled, drops skill by 2.6 points (30.6 to 28.0). A 2-way merge of only the two weaker arms (MLP and Experts) already reaches 30.3, showing that shrinking the 496M-parameter expert update drives most of the gain. Per-dataset scores reflect this plasticity–stability trade-off: Experts gains sharply on hard new tasks (CLadder 52.0 vs. 0.0 for Attention) while forgetting pretrained reasoning (GPQA 4.0 vs. 23.6; CRUXEval 0.0 vs. 19.7). Unshrunk task arithmetic inherits that forgetting (GPQA 0.4, CRUXEval 0.0), whereas the linear merge retains pretrained reasoning (GPQA 20.9, CRUXEval 17.7) with partial CLadder gains (22.7). The merge also cuts worst-case single-dataset regressions from −16.0/−22.7 to −5.3 in General (and −6.7/−10.7 to −4.7 in Sequential).

#### Combining domain adaptations

Section 3.2 averages nested LoRA adapters trained on the *same* mixture. Across *different* mixtures, weight averaging does not replace co-training, as the model-merging literature reports for LoRA specialists (Yadav et al., 2023; Stoica et al., 2024; Arnob et al., 2025) (Figure 2). Along the sequential chain (seq 1 to seq 3), broad capabilities hold up with 25% general rehearsal, but later security stages erode earlier specialist targets such as When2Call (−8.2 points) and GSM8K (−3.5 points), trading 0.52 DI points for security. Post-hoc linear merging (linear 50/50 and linear 40/40/20) stays inside the convex hull of its parents, diluting narrow skills such as music chord recognition and home-appliance routing while trailing seq 2 on both axes. Unscaled additive task arithmetic to graft arts onto seq 2 shows the same trade-off, recovering chord accuracy at the expense of reasoning benchmarks (GSM8K, CRUXEval, and GPQA).

*Figure 2. Combining domain adaptations. Sequential chain: failure-mode (seq 1), security (seq 2), and security-gap (seq 3) stages. Dashed lines link linear merges to their parents; joint co-training (red) fits one mixture from start.* The figure plots the 74–82 score range against Decision Index 0.3 (x-axis ticks 65 to 70), with the joint co-training points (5k steps) above the sequential chain and the post-hoc linear merges.

Single-stage joint co-training from start avoids both failure modes, reaching 69.81 DI and 82.3 SI at 5k steps with negligible drift across the 30 non-targeted benchmarks. The stronger three-arm start checkpoint and newly cleaned math and code data contribute +0.46 DI of this margin. A data-matched control isolates co-training: a text-plus-security co-train (text+sec) nearly matches a security-only run on SI and gains +2.15 DI over their shared base, where the security-only run loses 2.00.

> "We therefore use weight averaging to reduce variance across same-mixture LoRA scopes and fold new domains into one joint mixture."

**Covers:** Equation 4 and Section 3.3 (Stages and data: marker alignment, general adaptation, domain adaptation, failure-mode data, marker augmentation), through Section 4.2 (Evaluation results: Tables 1–2, nested LoRA ablation, Figure 2 and combining domain adaptations).
