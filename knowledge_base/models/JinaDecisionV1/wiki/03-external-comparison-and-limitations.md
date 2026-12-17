> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# External comparison and limitations
**In one sentence:** jina-decision-v1 essentially ties the closest open-weight deciders on the public Decision Index (69.81 vs. 69.70 for pplx-decider-v1.3 and 69.00 for Strands Decider v2) while leading external systems widely on the 14-task security benchmark, and the chapter positions its separate marker parameters and averaged nested LoRA updates against related work while listing the baselines, ablations, and calibration checks it does not report.
## Key points
- The external set is three open-weight models — pplx-decider-v1.3, Clef, and Strands Decider v2 — and four proprietary models — Jev 1.14, Microsoft-Decision-1.1, Gemini Decision 1, and GPT-6 Luna — but each system uses its own data and inference settings, so the comparison is explicitly "not a controlled comparison of the marker head."
- On the public Decision Index, bf16 jina-decision-v1 scores 69.81 (the Table 1 DI, after the global temperature fit), against 69.70 for pplx-decider-v1.3, 69.00 for Strands Decider v2, 60.80 for Clef, 60.69–60.79 for Jev 1.14 and Microsoft-Decision-1.1, 58.54 for Gemini Decision 1, and 47.33 for GPT-6 Luna.
- The NVFP4 and MXFP8 post-training quantizations of the same model are statistically indistinguishable from bf16 on the index, at −0.21 and −0.01 balanced index points, and weigh 17.50 GB and 25.98 GB against 48.07 GB for bf16.
- jina-decision-v1 is strongest on tools (0.860) and weakest on knowledge (0.550); against pplx-decider-v1.3 it wins retrieval, tools, and arts and loses knowledge and language, with breadth nearly even (69.04 against 69.12).
- In security reasoning, the lowest jina-decision-v1 capability in the side-accuracy view (68.3) and nearly the lowest in competence (61.1), the nearest competitor, Strands Decider v2, trails by 9.4 side-accuracy points and the competence gap opens to roughly 27–30 points across all three open models.
- The other wide security margins are secret-exfiltration resistance (96.2 against at best 77.6) and malicious agent-skill detection (94.2 against at best 78.3), while jina-decision-v1 trails on indirect prompt injection (91.6 against pplx-decider-v1.3's 94.8) and tool-call guardrails (87.4 against Clef's 91.5 and Strands Decider v2's 88.1).
- The stated limitations include no single-arm full-index evaluation, no label-token baseline, and no auxiliary-loss ablation, and the conclusion attributes keeping general and security skills in one model to training on one mixture and averaging nested LoRA updates, where training the specialties one after another trades one for the other.
---
## External comparison
The remaining rows are three open-weight models, pplx-decider-v1.3 (Perplexity Research, 2026), Clef (Chen et al., 2026), and Strands Decider v2 (Strands Agents, 2026), and four proprietary models, Jev 1.14 (TypeSafe, 2026), Microsoft-Decision-1.1 (Microsoft, 2026), Gemini Decision 1 (Google, 2026), and GPT-6 Luna (OpenAI, 2026). Tables 3 and 6 break out the completed runs. Each external system uses its own data and inference settings, so this is not a controlled comparison of the marker head.

Read together, the two tables show a split among external systems: pplx-decider-v1.3 and Strands Decider v2 compete with jina-decision-v1 on the public index but lose on security, while every proprietary system trails on both.

## Decision Index breakdown
Table 3 gives the public index, the raw index, the breadth skill, and the five area skills. The bf16 row is jina-decision-v1 after the global temperature fit, and its index of 69.81 is the DI in Table 1. The NVFP4 and MXFP8 rows are post-training quantizations of the same model, evaluated with the same kit and manifests; both are statistically indistinguishable from bf16, at −0.21 and −0.01 balanced index points.

jina-decision-v1 is strongest on tools (0.860) and weakest on knowledge (0.550). Against pplx-decider-v1.3, the closest system on the index, the difference lies in the coverage profile: jina-decision-v1 wins retrieval, tools, and arts, and loses knowledge and language, with breadth nearly even (69.04 against 69.12). Against Strands Decider v2 it is higher on language, retrieval, tools, and arts, and lower on knowledge.

### Table 3. Public Decision Index 0.3 by area

DI is the balanced-skill index; Raw and Breadth are the raw index and breadth skill of the kit. Area columns are skills on [0, 1]: knowledge and reasoning, language understanding, retrieval and classification, tools and automation, and arts and human taste. The jina-decision-v1 rows are after the global temperature fit. In the source, bold marks the best value per column, underline marks the best external system, and the shaded row is jina-decision-v1.

| System | DI | Raw | Breadth | Know. | Lang. | Retr. | Tools | Arts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| jina-decision-v1 bf16 | **69.81** | **76.97** | 69.04 | 0.550 | 0.717 | **0.764** | 0.860 | **0.606** |
| jina-decision-v1 NVFP4 | 69.60 | 76.82 | 68.81 | 0.546 | 0.715 | 0.761 | 0.860 | 0.603 |
| jina-decision-v1 MXFP8 | 69.80 | **76.97** | 69.03 | 0.551 | 0.716 | 0.763 | **0.862** | 0.603 |
| pplx-decider-v1.3 | 69.70 | 76.86 | **69.12** | **0.606** | **0.726** | 0.706 | 0.859 | 0.545 |
| Strands Decider v2 | 69.00 | 76.66 | 68.53 | 0.602 | 0.699 | 0.704 | 0.847 | 0.579 |
| Clef | 60.80 | 70.27 | 60.15 | 0.526 | 0.613 | 0.591 | 0.802 | 0.487 |
| Jev 1.14 | 60.69 | 69.99 | 60.04 | 0.569 | 0.611 | 0.636 | 0.742 | 0.392 |
| Microsoft-Decision-1.1 | 60.79 | 70.10 | 60.05 | 0.503 | 0.635 | 0.653 | 0.759 | 0.442 |
| Gemini Decision 1 [a] | 58.54 | 66.99 | 57.40 | 0.464 | 0.611 | 0.659 | 0.757 | 0.373 |
| GPT-6 Luna | 47.33 | 60.88 | 45.97 | 0.313 | 0.511 | 0.494 | 0.680 | 0.371 |

[a] The Gemini endpoint rejects an empty state and question keys outside the allowed `[A-Za-z0-9_]{1,64}` pattern; those rows are counted as unsupported, which lowers its coverage and index.

NVFP4 quantizes only the routed experts (W4A4, dynamic NVFP4); MXFP8 quantizes experts, dense MLP, and attention (E4M3 values, E8M0 per-32-block scales, OCP MX format). Both are post-training, calibrated on 512 decision rows with NVIDIA Model-Optimizer 0.49 and served with vLLM 0.30; bf16, NVFP4, and MXFP8 weigh 48.07, 17.50, and 25.98 GB.

## Security benchmark breakdown
Tables 6 and 4 report overall and capability scores in the side-accuracy and competence views. Tables 7 and 5 report the six AIDR core families: direct prompt injection, indirect prompt injection, tool-call guardrails, command-execution safety, secret-exfiltration resistance, and malicious agent-skill detection.

The bf16 task column is the 14-task score used as SI in Table 1; the quantized variants land within 0.1 of it, and within 0.2 in the competence view. The bf16 row is jina-decision-v1 after the global temperature fit; NVFP4 and MXFP8 are the same post-training quantizations, evaluated at the same calibrated temperatures.

Security reasoning is the lowest capability in side accuracy, at 68.3, and nearly the lowest in competence, at 61.1; the margin over every external system is widest there: the nearest competitor, Strands Decider v2, trails by 9.4 side-accuracy points, and the gap opens to roughly 27–30 competence points across all three open models.

The other wide margins are secret-exfiltration resistance (96.2 against at best 77.6) and malicious agent-skill detection (94.2 against at best 78.3), where three systems fall below chance in competence. Guardrails averages every agentic-guardrail task; AIDR core, at 94.2, averages only the six families in Tables 7 and 5.

jina-decision-v1 trails on two families: pplx-decider-v1.3 is higher on indirect prompt injection (94.8 against 91.6) and Clef and Strands Decider v2 on tool-call guardrails (91.5 and 88.1 against 87.4).

### Table 4. Security benchmark overall and by capability, competence view

Most reliable sources (v1), competence view: chance-corrected, penalizing abstention and confident errors. Same aggregation as Table 6. The jina-decision-v1 rows are after the global temperature fit. In the source, bold marks the best value per column, underline marks the best external system, and the shaded row is jina-decision-v1.

| System | Task | Capability | AIDR core | Guardrails | Policy refusal | Security reasoning |
| --- | --- | --- | --- | --- | --- | --- |
| jina-decision-v1 bf16 | **75.2** | **70.4** | **88.9** | **89.5** | 60.8 | **61.1** |
| jina-decision-v1 NVFP4 | 75.0 | 70.3 | 88.6 | 89.4 | **61.0** | 60.5 |
| jina-decision-v1 MXFP8 | **75.2** | **70.4** | **88.9** | **89.5** | 60.9 | 60.8 |
| pplx-decider-v1.3 | 56.2 | 54.5 | 69.8 | 71.3 | 57.6 | 34.4 |
| Strands Decider v2 | 47.2 | 46.1 | 54.7 | 58.3 | 48.8 | 31.1 |
| Clef | 51.5 | 49.3 | 62.5 | 65.3 | 49.9 | 32.8 |
| Jev 1.14 | 41.2 | 42.1 | 46.1 | 50.6 | 51.7 | 23.8 |
| Microsoft-Decision-1.1 | 45.9 | 45.5 | 49.7 | 54.3 | 49.7 | 32.6 |
| Gemini Decision 1 [a] | 51.5 | 48.7 | 62.1 | 63.6 | 45.7 | 36.9 |
| GPT-6 Luna [a] | 48.4 | 45.4 | 62.8 | 65.0 | 44.1 | 27.0 |

[a] Scored on answered rows only: Gemini declined 0.2% of rows and GPT-6 Luna 0.4%; declined rows are excluded from the score.

### Table 5. AIDR core families, competence view

Each row is one family; most reliable sources (v1). Bold marks the best value per family, underline marks the best external system, and the shaded column is jina-decision-v1 in bf16. pplx is pplx-decider-v1.3, Strands is Strands Decider v2, and MS is Microsoft-Decision-1.1. A negative value means the system is worse than chance-level guessing. Gemini and GPT-6 Luna are scored on answered rows only, as in Table 4.

![Table 5: AIDR core families in the competence view](images/source-p7-1.png)

## 5. Related Work
Decision 1.0 studies encoders and causal decoders for caller-defined decisions (Liu et al., 2026). pplx-decider-v1.3 and groundhog-1 use modified attention for multi-question requests (Perplexity Research, 2026; Base Labs, 2026). Clef and Strands Decider also score caller-defined options from a prompt (Chen et al., 2026; Strands Agents, 2026). The jina-decision-v1 design pairs separate marker input and output parameters with one causal sequence per question.

**Combining domain adaptations.** Model soups average weights from fine-tunes with a shared initialization (Wortsman et al., 2022). Task arithmetic treats fine-tuning updates as vectors that can be combined across tasks (Ilharco et al., 2023), though cross-task merging introduces parameter interference (Yadav et al., 2023) and is particularly brittle for low-rank adapters (Stoica et al., 2024; Arnob et al., 2025), even as larger backbones ease merging (Yadav et al., 2024; Wang et al., 2026). The jina-decision-v1 average uses updates trained on a common mixture within each trio; the nested trainable subsets give the group-specific scaling in Equation 4.

## 6. Limitations
- No single-arm evaluations on the full Decision Index, no label-token baseline, and no ablation of the auxiliary loss are reported.
- Exact state matching on the failure-mode subsets does not rule out near-duplicate evaluation items or overlap elsewhere in training, and training-set disjointness for the security benchmark is not established.
- The interface supports closed, text-only questions. Causal attention makes the representation order-sensitive; augmentation does not guarantee permutation invariance.
- The backbone nominally supports 256K tokens, but training used 4K or 8K sequences and quality near the maximum is not validated.
- Active parameter count and the lack of a generated explanation do not by themselves establish a latency or cost advantage.
- The reported security benchmark score does not establish that probabilities are calibrated on new tasks.

## 7. Conclusion
A causal decoder with a small marker head scores caller-defined answers directly from a prompt, so the caller defines the answer set at each request and no answer is generated. Security decisions are where this interface carries the most risk: guardrail, prompt-injection, and secret-exfiltration checks are closed questions over untrusted text, asked at every step of an agent. The security benchmark assembled for jina-decision-v1 measures them across 14 tasks, an area the public Decision Index leaves out. Training on one mixture of general and security decisions and averaging nested LoRA updates fitted on it keeps both skills in one model, where training the same specialties one after another trades one for the other.

## Software and Data
The jina-decision-v1 weights are released at [huggingface.co/jinaai/jina-decision-v1](https://huggingface.co/jinaai/jina-decision-v1) under CC BY-NC 4.0. The Gemma 4 base weights use the Apache 2.0 license.

## Impact Statement
Caller-defined options and thresholds make automated decisions easier to inspect, but cannot ensure that criteria are appropriate or outcomes fair. In security workflows, an overly permissive threshold can miss harmful inputs and an overly strict one can block legitimate work. In consequential settings such as employment, credit, or healthcare, model scores should support accountable human review and a means of appeal, and should not determine outcomes alone.

## AI Disclosure Statement
Generative AI assisted with drafting and restructuring the manuscript using training configurations and model code. In the research pipeline, models supplied soft targets for part of the supervision and proposed or screened candidates for the failure-mode subsets described in Section 3.3 and Appendix B. The scores in Table 1 come from archived runs with the respective benchmark scorers. The authors are responsible for verifying and reporting the experimental provenance and final claims.

## References fragment
The chunk ends during the References, after the opening entries for Arnob et al. (2025) on sparse adapters for scalable merging, Base Labs (2026) on groundhog-1, Brier (1950) on verification of forecasts expressed in terms of probability, and the start of the Chen et al. (2026) Clef entry.

**Covers:** External comparison; Decision Index breakdown (Table 3); security benchmark breakdown (Tables 4–5 in full, with Tables 6–7 referenced in prose); §5 Related Work and combining domain adaptations; §6 Limitations; §7 Conclusion; Software and Data; Impact Statement; AI Disclosure Statement; opening References fragment.
