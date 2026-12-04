> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Effectiveness Results: Per-Skill Pass Rates, Deltas, and Costs
**In one sentence:** Across 49 skills (565 tasks), skill injection raises the average pass rate by only +1.2% (from 89.8% to 91.0%) while increasing average token consumption by 10.5%, with highly heterogeneous per-skill behavior dominated by zero-delta cases.
## Key points
- Aggregate result over 49 skills / 565 tasks: Pass+ 91.0% vs Pass− 89.8%, for ∆P +1.2%, with average token cost C+ 335K vs C− 303K, overhead ρ +10.5%.
- 39 of 49 skills (roughly 80%) produce ∆P = 0, meaning skill injection neither helps nor hurts task-level success rate.
- Among zero-delta skills, 24 achieve Pass+ = Pass− = 100%, indicating the base model already solves every task instance without skill guidance.
- The remaining 15 zero-delta skills share identical but imperfect pass rates (e.g., xlsx at 36.4%, turborepo at 50.0%), suggesting bottlenecks in multi-step reasoning, unfamiliar API surfaces, or brittle harnesses rather than missing domain knowledge.
- Only a few skills show positive ∆P: risk-metrics-calculation +30.0% (100.0% vs 70.0%), gitlab-ci-patterns +14.3% (78.6% vs 64.3%), prompt-engineering-patterns +10.0%, similarity-search-patterns +10.0%, distributed-tracing +7.7%, tdd-workflow +7.1%, and istio-traffic-management +7.1%.
- Three skills show negative ∆P (interference): springboot-tdd −10.0% (70.0% vs 80.0%), linkerd-patterns −9.1% (90.9% vs 100.0%), and django-patterns −9.1% (81.8% vs 90.9%).
- Token overhead is large even when ∆P = 0 (e.g., service-mesh-observability ρ +450.8%, python-background-jobs ρ +236.8%, fix ρ +153.0%), and cost efficiency CE(s) = ∆P(s)/ρ(s) quantifies gain per unit relative cost, with negative CE indicating degraded performance or disproportionate overhead.
---
## Per-skill results table
Table 2 presents the full evaluation results across all 49 skills, with columns Skills, #Tasks, Pass+, Pass−, ∆P, C+, C−, ρ, CE:

| Skills | #Tasks | Pass+ | Pass− | ∆P | C+ | C− | ρ | CE |
|---|---|---|---|---|---|---|---|---|
| add-uint-support | 12 | 100.0% | 100.0% | 0.0% | 880K | 414K | +112.6% | — |
| analytics-events | 10 | 100.0% | 100.0% | 0.0% | 321K | 157K | +104.6% | — |
| analyze-ci | 11 | 100.0% | 100.0% | 0.0% | 66K | 74K | -10.6% | — |
| dbt-transformation-patterns | 10 | 100.0% | 100.0% | 0.0% | 422K | 208K | +103.2% | — |
| gitops-workflow | 13 | 100.0% | 100.0% | 0.0% | 130K | 57K | +127.1% | — |
| grafana-dashboards | 12 | 100.0% | 100.0% | 0.0% | 150K | 116K | +29.3% | — |
| implementing-agent-modes | 10 | 100.0% | 100.0% | 0.0% | 342K | 655K | -47.8% | — |
| k8s-manifest-generator | 14 | 100.0% | 100.0% | 0.0% | 98K | 51K | +91.2% | — |
| langsmith-fetch | 12 | 100.0% | 100.0% | 0.0% | 102K | 97K | +5.9% | — |
| llm-evaluation | 12 | 100.0% | 100.0% | 0.0% | 238K | 203K | +17.6% | — |
| mcp-builder | 10 | 100.0% | 100.0% | 0.0% | 273K | 200K | +36.1% | — |
| nx-workspace-patterns | 10 | 100.0% | 100.0% | 0.0% | 417K | 365K | +14.5% | — |
| prometheus-configuration | 12 | 100.0% | 100.0% | 0.0% | 225K | 312K | -27.8% | — |
| python-anti-patterns | 10 | 100.0% | 100.0% | 0.0% | 274K | 490K | -44.1% | — |
| python-background-jobs | 13 | 100.0% | 100.0% | 0.0% | 839K | 249K | +236.8% | — |
| python-observability | 11 | 100.0% | 100.0% | 0.0% | 271K | 105K | +157.5% | — |
| python-packaging | 11 | 100.0% | 100.0% | 0.0% | 167K | 74K | +123.9% | — |
| python-performance-optimization | 11 | 100.0% | 100.0% | 0.0% | 91K | 96K | -5.1% | — |
| python-resilience | 12 | 100.0% | 100.0% | 0.0% | 119K | 529K | -77.6% | — |
| rag-implementation | 11 | 100.0% | 100.0% | 0.0% | 258K | 179K | +44.5% | — |
| service-mesh-observability | 12 | 100.0% | 100.0% | 0.0% | 733K | 133K | +450.8% | — |
| slo-implementation | 14 | 100.0% | 100.0% | 0.0% | 144K | 241K | -40.2% | — |
| spark-optimization | 10 | 100.0% | 100.0% | 0.0% | 223K | 180K | +23.9% | — |
| v3-performance-optimization | 10 | 100.0% | 100.0% | 0.0% | 237K | 544K | -56.4% | — |
| add-admin-api-endpoint | 25 | 84.0% | 84.0% | 0.0% | 243K | 232K | +4.4% | — |
| add-malli-schemas | 10 | 90.0% | 90.0% | 0.0% | 646K | 433K | +49.2% | — |
| bash-defensive-patterns | 11 | 90.9% | 90.9% | 0.0% | 565K | 231K | +144.3% | — |
| bazel-build-optimization | 10 | 90.0% | 90.0% | 0.0% | 316K | 790K | -60.0% | — |
| changelog-automation | 10 | 70.0% | 70.0% | 0.0% | 128K | 274K | -53.3% | — |
| clojure-write | 11 | 81.8% | 81.8% | 0.0% | 579K | 869K | -33.4% | — |
| creating-financial-models | 10 | 90.0% | 90.0% | 0.0% | 197K | 195K | +0.7% | — |
| fix | 12 | 91.7% | 91.7% | 0.0% | 202K | 80K | +153.0% | — |
| github-actions-templates | 10 | 70.0% | 70.0% | 0.0% | 85K | 61K | +39.1% | — |
| implementing-jsc-classes-zig | 10 | 90.0% | 90.0% | 0.0% | 1.1M | 940K | +22.0% | — |
| python-configuration | 12 | 91.7% | 91.7% | 0.0% | 199K | 154K | +29.7% | — |
| security-review | 13 | 92.3% | 92.3% | 0.0% | 301K | 299K | +0.9% | — |
| turborepo | 10 | 50.0% | 50.0% | 0.0% | 753K | 262K | +187.9% | — |
| vector-index-tuning | 10 | 90.0% | 90.0% | 0.0% | 475K | 400K | +18.8% | — |
| xlsx | 11 | 36.4% | 36.4% | 0.0% | 1.5M | 1.8M | -18.1% | — |
| risk-metrics-calculation | 10 | 100.0% | 70.0% | +30.0% | 507K | 778K | -34.8% | -0.86 |
| gitlab-ci-patterns | 14 | 78.6% | 64.3% | +14.3% | 326K | 205K | +58.6% | 0.24 |
| prompt-engineering-patterns | 10 | 100.0% | 90.0% | +10.0% | 218K | 149K | +46.4% | 0.22 |
| similarity-search-patterns | 10 | 100.0% | 90.0% | +10.0% | 144K | 213K | -32.4% | -0.31 |
| distributed-tracing | 13 | 100.0% | 92.3% | +7.7% | 115K | 165K | -30.4% | -0.25 |
| tdd-workflow | 14 | 28.6% | 21.4% | +7.1% | 148K | 83K | +78.6% | 0.09 |
| istio-traffic-management | 14 | 100.0% | 92.9% | +7.1% | 95K | 121K | -22.0% | -0.32 |
| springboot-tdd | 10 | 70.0% | 80.0% | -10.0% | 236K | 374K | -36.8% | 0.27 |
| linkerd-patterns | 11 | 90.9% | 100.0% | -9.1% | 248K | 165K | +50.3% | -0.18 |
| django-patterns | 11 | 81.8% | 90.9% | -9.1% | 482K | 462K | +4.2% | -2.16 |
| Average | 565 | 91.0% | 89.8% | +1.2% | 335K | 303K | +10.5% | — |

## Experimental setup
- Verbatim: "In our evaluation methodology, every acceptance criterion in the requirement document P is mapped to deterministic verifier, establishing full traceability from requirements to test verdicts."
- Verbatim: "All experiments run in Docker containers (Ubuntu 24.04, CPU-only) with per-task resource limits specified in the task configuration."
- Agent is Claude Code [16] with the Claude Haiku 4.5; each task is evaluated under use-skill or no-skill conditions.
- Verbatim: "In the use-skill condition, SKILL.md is placed in the project root directory. The agent discovers and applies it autonomously without explicit instruction."

## Evaluation metrics
- Let Ts = {t1, ..., tN} denote the set of N task instances associated with skill s; for each instance ti, vi+ and vi− in {0,1} are binary pass/fail verdicts under with-skill and without-skill conditions, and ci+ and ci− are corresponding token costs (total input and output tokens).
- Pass Rate (Eq. 1): Pass+(s) = (1/N) sum vi+, Pass−(s) = (1/N) sum vi−.
- Skill Utility Delta (Eq. 2): ∆P(s) = Pass+(s) − Pass−(s). Verbatim: "Positive ∆ indicates the skill helps, zero indicates irrelevance, and negative ∆ indicates interference."
- Token Cost (Eq. 3): C+(s) = (1/N) sum ci+, C−(s) = (1/N) sum ci−; overhead ratio (Eq. 4): ρ(s) = (C+(s) − C−(s)) / C−(s). Verbatim: "A positive ρ indicates that the skill increases token consumption; comparing ρ with ∆ reveals whether skill-induced gains justify their inference cost."
- Cost Efficiency (Eq. 5): CE(s) = ∆P(s) / ρ(s). Verbatim: "Intuitively, CE(s) quantifies the success-rate improvement obtained per unit of relative token increase. Larger positive values indicate greater performance gains per token cost, whereas negative values indicate that the skill either degrades performance or incurs disproportionate overhead."

## Aggregate results and Finding 1
- Verbatim: "Table 2 presents the full evaluation results across all 49 skills. At the aggregate level, skill injection raises the average pass rate by a modest +1.2% (from 89.8% to 91.0%) while increasing average token consumption by 10.5%."
- Verbatim: "Beneath these averages, however, the per-skill behavior is highly heterogeneous."
- Finding 1 verbatim title: "Finding 1: Skill injection yields limited marginal gains on pass rate."
- Verbatim: "For the 49 evaluated skills, 39 (roughly 80%) produce ∆P = 0, meaning that skill injection neither helps nor hurts the agent's task-level success rate."
- Verbatim: "Among these, 24 skills achieve Pass+ = Pass− = 100%, indicating that the base model already possesses sufficient capability to solve every task instance without any skill guidance."
- Verbatim: "The remaining 15 skills share identical but imperfect pass rates across conditions (e.g., xlsx at 36.4%, turborepo at 50.0%)."
- Verbatim: "This suggests that the bottleneck lies not in the absence of domain knowledge, which the skill ostensibly provides, but in deeper capability gaps such as complex multi-step reasoning, unfamiliar API surfaces, or brittle evaluation harnesses."

**Covers:** per-skill task results with pass/pass-delta metrics
