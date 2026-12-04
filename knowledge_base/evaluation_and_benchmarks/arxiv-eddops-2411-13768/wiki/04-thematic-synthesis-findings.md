> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Thematic Synthesis Findings
**In one sentence:** The authors translate the MLR synthesis (134 academic + 27 grey sources) into actionable design drivers that shape an evaluation-centric process model and reference architecture, revealing fragmented lifecycle coverage, over-reliance on aggregated end-to-end metrics, and a model-level vs system-level evaluation gap.
## Key points
- The MLR sample comprises 134 academic and 27 grey sources, analyzed separately with descriptive (not inferential) contrasts given the smaller grey sample.
- Each recurring challenge was abstracted into a short actionable design driver in plain language (e.g., "meaningful human oversight") that clusters coded excerpts.
- Drivers imposing procedural responsibilities shaped the process model (lifecycle activities with inputs, outputs, and steps referencing evaluation results); drivers needing persistent structures shaped the reference architecture (e.g., evaluators/judges, trace/observability paths).
- Academic sources skew 93.28% (125/134) to pre-deployment, with only 2.24% (3/134) post-deployment and 4.48% (6/134) continuous, while grey sources are more balanced: 44.44% (12/27) pre-deployment, 14.81% (4/27) post-deployment, 40.74% (11/27) continuous.
- Academic sources rely 92.54% (124/134) on end-to-end-only metrics vs 3.73% intermediate-only and 2.99% mixed, while grey sources prefer mixed metrics at 81.48% (22/27), with 11.11% end-to-end-only and 0% intermediate-only.
- Academic sources focus 66.42% (89/134) at model level vs 21.64% system level and 11.94% integrated, while grey sources focus 55.56% (15/27) integrated vs 29.63% system level and 14.81% model-only.
- The stated goal of the translation is pragmatic: to keep the process model and reference architecture visibly tied to empirical MLR evidence rather than a separate purely theoretical framework.
---
## From synthesis to design drivers and artifacts
For each recurring challenge and design driver from the thematic synthesis, the authors "examined how existing systems attempted to address or failed to address it, and we abstracted the corresponding procedural responsibilities and structural supports that an evaluation-centric lifecycle and agent stack would need in order to respond to it."

- Process model shaping: "grouping drivers that impose procedural responsibilities into lifecycle activities and sketching the inputs, outputs, and key steps that explicitly reference evaluation results."
- Reference architecture shaping: "grouping drivers that require persistent structures or interfaces into architectural elements and interactions (for example, evaluators or judges, trace or observability paths)."
- "Candidate lifecycle activities and architectural elements were refined through constant comparison with the coded MLR data. Elements were retained or adjusted so that they accounted for multiple observed patterns across sources."
- "In this sense, the process model and the reference architecture emerge as analytical generalizations of the MLR findings, and the design drivers serve as concise labels for clusters of empirical observations."
- "Consistent with principles for empirically grounded reference architectures by Galster and Angelov [52], we treat the MLR as the empirical basis for both the process model and the reference architecture."
- "Representative mappings from challenges to design drivers and their realization in the process model and the reference architecture are reported in Section 4."

## RQ1: MLR results and takeaways
"To address RQ1, the MLR, comprising 134 academic and 27 grey sources, reveals several critical challenges in current evaluation practices. Percentages are reported with counts; values may not sum to 100 due to rounding. Academic and grey samples are analyzed separately; contrasts are descriptive given the smaller grey sample."

## Fragmented lifecycle coverage
Stages: pre-deployment (offline (re)development), post-deployment (online production or shadow deployment), and continuous (spanning both offline and online).

| Stage | Academic (n=134) | Grey (n=27) |
|---|---|---|
| Pre-deployment | 93.28% (125/134) | 44.44% (12/27) |
| Post-deployment | 2.24% (3/134) | 14.81% (4/27) |
| Continuous | 4.48% (6/134) | 40.74% (11/27) |

- "Offline evaluations help validate performance under controlled conditions, but they can miss emergent behaviors, operational degradation, and real-world interactions that arise after deployment."
- Grey distribution "suggests that industry-driven practices recognize the need for ongoing monitoring, though post-deployment evaluation remains underrepresented even in grey sources, indicating that real-world observability mechanisms are still insufficiently integrated."
- Interpretive takeaways (framed as mirroring "technical debt in software engineering [53]"):
  - Operational Blind Spots: "A pre-deployment emphasis leaves production-only issues (e.g., emergent failures, drift, latency/cost/availability SLO breaches) to go undetected until after deployment, increasing user-visible regressions and shifting mitigation to incident response rather than prevention."
  - Broken Feedback: "Siloed stages hinder linking production failures to design changes, slowing targeted remediation."
  - Eroding Assurance Over Time: "Sparse post-deployment evidence weakens auditability and the maintenance of safety claims as operating conditions evolve."
- "Addressing this fragmentation requires evaluation frameworks that span the entire lifecycle, aligning with AgentOps principles [54, 55] to support ongoing monitoring, adaptation, and refinement."

## Over-reliance on aggregated metrics
Four mutually exclusive primary-metric categories: "end-to-end metrics (single overall scores with no slice- or step-level reporting, e.g., accuracy, task success rate, pass/fail), intermediate metrics (measures on specific pipeline stages or artifacts, e.g., planning, tool selection, RAG quality), mixed metrics (both end-to-end and intermediate reported as primary results), and none/not reported (no explicit metrics, e.g., observability-only reports)."

| Metric type | Academic (n=134) | Grey (n=27) |
|---|---|---|
| End-to-end only | 92.54% (124/134) | 11.11% (3/27) |
| Intermediate only | 3.73% (5/134) | 0% (0/27) |
| Mixed | 2.99% (4/134) | 81.48% (22/27) |
| None / not reported | 0.75% (1/134) | 7.41% (2/27) |

- "Many of the tool-oriented grey sources explicitly support configurable metric sets, so end-to-end and intermediate measures can be reported together; none of the tools expose intermediate-only metrics without at least one overall score, which is consistent with their role in operational dashboards."
- Interpretive takeaways:
  - "Aggregated-only views limit diagnosis. When evaluation centers on end-to-end outcomes, the process by which agents reason, plan, and use tools remains largely hidden, which makes root causes harder to localize and increases the likelihood that issues surface late in deployment rather than during routine evaluation."
  - "Intermediate assessments have trade-offs. As also reported in [36], step-level checks face recurring issues: setting meaningful thresholds for narrow capabilities, rolling many fine-grained signals into a coherent system-level view, and higher cost or manual effort for detailed review."
  - "Mixed metrics balance detail and usability. The strong preference for mixed metrics in grey sources suggests a pragmatic pattern: pairing targeted intermediate checks with end-to-end outcomes keeps results interpretable and comparable while retaining enough detail for diagnosis."
- "Taken together, these takeaways motivate treating metric choice as a design decision: end-to-end outcomes provide comparability, but pairing them with selected intermediate checks yields diagnostics that are more actionable for LLM agents."

## Gaps between model-level and system-level evaluations
Three mutually exclusive focus categories: "model level (prompt and response quality or model benchmarks), system level (interactions with tools, workflows, or environment), and integrated (both levels jointly)."

| Focus | Academic (n=134) | Grey (n=27) |
|---|---|---|
| Model level | 66.42% (89/134) | 14.81% (4/27) |
| System level | 21.64% (29/134) | 29.63% (8/27) |
| Integrated | 11.94% (16/134) | 55.56% (15/27) |

- "This distribution shows that model level is the most common primary focus in the academic sample and integrated evaluation is the least common."
- "This distribution shows that integrated is the most common primary focus in the grey sample and model level is the least common."
- "The distributions indicate that where evaluation is focused shapes which failures are visible and which improvements carry over to operation." (Chunk ends mid-section; further interpretations are cut off here.)

**Covers:** Method translation + §4–§4.1.3 (RQ1 MLR results; lifecycle coverage Fig. 2; metrics Fig. 3; model- vs system-level Fig. 4, truncated)
