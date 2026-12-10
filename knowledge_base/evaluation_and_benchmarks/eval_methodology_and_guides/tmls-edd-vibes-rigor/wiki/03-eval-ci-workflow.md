> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The Eval-Driven CI Workflow
**In one sentence:** Evals earn their value by gating releases like unit tests in CI — cheap code evals on every commit, model-graded evals on pull requests against a pinned baseline with a paired significance test, with full suites, dashboards, and production-monitoring feedback on main.
## Key points
- Code-based evals are cheap and deterministic, so they run on every commit as a fast gate like a normal test suite; model-graded evals cost tokens and take longer, so they run on every pull request or before a release, often on a representative subset for speed with the full suite on the main branch [4].
- The gate compares the candidate's scores to the current baseline and fails the build only on a statistically significant regression, not on a single noisy run — "the CI gate is a significance test, not a threshold on one number."
- The comparison is paired: store the current production system's scores as a pinned baseline and re-run both candidate and baseline on the same cases.
- A dashboard plots each metric with its confidence interval over time, turning slow quality drift that no single PR triggers into something visible before users notice [19].
- The tooling split is purpose-based: OpenAI Evals [1] and Promptfoo [4] for continuous/CI-native evals, Inspect (UK AI Security Institute) with 200+ prebuilt evals plus bootstrap and pass@k for rigorous reproducible evals [5][6], and LangSmith [18] / Braintrust [19] as commercial platforms for managed dashboards, datasets, and production-monitoring loops — most teams use an open framework in CI and a platform for monitoring.
- Online evaluation closes the post-release gap with two speeds: cheap code checks (format validity, schema compliance, citation presence) on every production response as real-time guardrails, plus sampled model-grader scoring of live traffic for a continuous drift signal; low-scoring live cases are mined back into the offline eval set, with inputs/outputs/trajectories captured via OpenTelemetry generative-AI conventions [22].
- The reference architecture versions the eval set and baseline scores alongside code, runs a multi-trial runner, scores with code/model/human graders (recording agent trajectories to a transcript store), applies a statistics layer (intervals + paired tests vs pinned baseline), gates release, and loops production monitoring traces and new failures back into the set.
- Five habits undermine eval programs — testing by vibes, point-estimate comparison (e.g. declaring a two-point gap a win with no interval), unvalidated judges, overfit eval sets with no held-out split, and path-prescriptive agent evals — and the open frontiers are judge reliability [10], standardized statistics with formal guarantees [11][12], holistic/agent eval [14], benchmark contamination pushing teams to private corpus-specific evals [16], and the cost of rigor via adaptive sampling [12].
---
## The eval-driven CI workflow
**Covers:** chunk section "The eval-driven CI workflow" (CI gating, paired baseline, trend dashboards; Figures 9)

Evals earn their value when they gate, wired into continuous integration the way unit tests are, with adjustments for cost and noise. Code-based evals run on every commit as a fast gate; model-graded evals typically run on every pull request or before a release, often on a representative subset with the full suite on main [4].

Two operational details make this work:

1. Pin the baseline: store the current production system's scores, compare against them, and re-run both candidate and baseline on the same cases so the comparison is paired.
2. Make regressions visible as trends: a dashboard plotting each metric with its confidence interval over time catches slow drift before users do [19].

Pipeline (Figure 9):

```mermaid
flowchart LR
  Commit["Commit"] --> CE["Code evals<br/>(fast gate)"]
  CE --> PR["Pull request"]
  PR --> ME["Model-graded evals<br/>vs pinned baseline"]
  ME --> Sig{"Significant<br/>regression?"}
  Sig -->|"yes"| Fail["Fail build"]
  Sig -->|"no"| Merge["Merge"]
  Merge --> Main["Main: full suite + dashboard"]
  Main -.->|"traces"| Mon["Production monitoring"]
  Mon -->|"new failures"| Set[("Eval set")]
```

> "Figure 9. Evals in CI. Code evals gate every commit; model-graded evals gate pull requests against a pinned baseline with a paired significance test; the full suite and dashboards run on the main branch, and production traces feed new cases back into the set."

## The tooling landscape
**Covers:** chunk section "The tooling landscape" (tool comparison; Figure 10)

The ecosystem has consolidated into options that differ in purpose more than capability; choice follows from what is evaluated and who reads the results.

| Tool | Type | Best for |
|---|---|---|
| OpenAI Evals | Library + API | Continuous eval in an OpenAI stack [1] |
| Promptfoo | Open source | Developer-first CI on every commit [4] |
| Inspect (UK AISI) | Open source | Rigorous, reproducible, sandboxed evals [5] |
| LangSmith | Commercial platform | LangChain/LangGraph agent eval + tracing [18] |
| Braintrust | Commercial platform | Managed quality workflow, dashboards [19] |

Details from the chunk:

- OpenAI Evals supports code and model graders with continuous evaluation on every change, natural where the stack is OpenAI [1].
- Promptfoo is developer-first open-source with native CI integration running evals on every commit, now part of OpenAI [4].
- Inspect, from the UK AI Security Institute, is built for rigorous, reproducible frontier evaluations with sandboxed execution, more than 200 prebuilt evals, built-in bootstrap and pass@k statistics, and use by several major labs [5][6].
- Commercial platforms (LangSmith, Braintrust, and others) add managed dashboards, dataset management, and tighter production-monitoring loops for teams wanting evaluation as a hosted quality-management workflow [18][19].

> "Figure 10. Eval tooling by purpose. Open libraries for reproducible, CI-native evaluation; commercial platforms for managed dashboards and production loops. Most teams use an open framework in CI and a platform for monitoring."

## Online evals and production monitoring
**Covers:** chunk section "Online evals and production monitoring" (guardrails, sampled grading, eval-set feedback)

Pre-release evals gate what ships but do not show what real users do with inputs the eval set never imagined. Online evaluation scores a sample of live traffic continuously:

- Cheapest form: code-based checks on every production response — format validity, schema compliance, presence of a citation — as guardrails that can block or flag bad output in real time.
- Richer form: sample a fraction of live interactions and run the same model graders used offline, producing a continuous quality signal that surfaces slow-degradation drift before users complain [19].

The loop back: production cases that score poorly are the highest-signal additions to the eval set, so a monitoring pipeline mining low-scoring live traffic into new eval cases keeps the suite representative of actual use [1]. Scoring live traffic requires capturing inputs, outputs, and for agents trajectories, which the OpenTelemetry generative-AI conventions make a structured, queryable stream [22]. Practical arrangement is two-speed: a fast guardrail layer on every request plus a slower sampled-grading layer producing trends, both routing worst findings back into the offline set gating the next release.

## A reference architecture
**Covers:** chunk section "A reference architecture" (components and loop; Figure 11)

Figure 11 assembles the pieces: the eval set and baseline scores are versioned alongside code; a runner executes the system under test against the set with multiple trials per case; graders score outputs and, for agents, record trajectories; a statistics layer computes intervals and paired tests against the pinned baseline; the gate decides; production monitoring mines new failures into the set. The principle is that eval infrastructure is first-class — versioned and owned, not a hand-run notebook before release.

```mermaid
flowchart TB
  Set[("Versioned eval set")] --> Runner["Multi-trial runner"]
  SUT["System under test"] --> Runner
  Runner --> Graders["Graders: code / model / human"]
  Graders --> Stats["Statistics layer<br/>intervals + paired tests"]
  Base[("Pinned baseline scores")] --> Stats
  Stats --> Gate{"Gate"}
  Gate -->|"pass"| Release["Release"]
  Gate -->|"fail"| Block["Block"]
  Release --> Mon["Production monitoring"]
  Mon -.->|"traces, new failures"| Set
  Graders -.->|"trajectories"| Store[("Transcript store")]
```

> "Figure 11. Reference architecture for eval-driven development. The versioned eval set and pinned baseline drive a multi-trial runner; code, model, and human graders score outputs and trajectories; a statistics layer gates on paired significance; production monitoring feeds new cases back."

## Anti-patterns and a point of view
**Covers:** chunk section "Anti-patterns and a point of view" (five failures; confidence-interval stance)

Five habits undermine eval programs:

1. Testing by vibes: shipping on a few hand-checked outputs, learning regressions from users.
2. Point-estimate comparison: declaring one system better on a two-point gap with no interval.
3. The unvalidated judge: trusting an LLM grader never checked against humans, inheriting its biases as truth.
4. The overfit eval set: iterating a prompt against the same cases until it memorizes them, with no held-out split.
5. Path-prescriptive agent evals: grading the trajectory so strictly that a valid but unanticipated approach fails, making the eval brittle.

Stance: the absence of a confidence interval is a category error making the comparison meaningless, not a minor omission. Verbatim:

> "A score of 82 percent is not a fact; it is a sample from a distribution, and without its interval you cannot know whether it differs from 80 percent or from 78 percent."

Teams that do this well treat every eval number like a careful scientist treats a measurement — error bar attached, significance test before any claim — and treat the judge as an instrument that must be calibrated. Rigor here is the difference between shipping improvements and shipping noise.

## Roadmap and open problems
**Covers:** chunk section "Roadmap and open problems" (judge reliability, statistics, holistic eval, contamination, cost)

Eval-driven development is maturing with open problems:

- Judge reliability is most active: biases documented and partially mitigated, but no general validated cross-domain trustworthy-judge recipe exists; bias-mitigation pipelines are a step, not a settlement [10].
- Statistical methodology is still standardizing, with recent papers arguing uncertainty is routinely under-reported and proposing efficient procedures with formal guarantees [11][12].
- Holistic evaluation across many axes (HELM framing) stays relevant; agent evaluation extends it to multi-step behavior [14].
- Benchmark contamination and ecosystem-level overfitting: public benchmarks leaking into training data decay their signal, pushing serious teams toward private, corpus-specific evals — the same conclusion the RAG and harness papers reach [16].
- Cost of rigor: properly powered, multi-trial, paired evaluation costs tokens and time; the frontier is efficiency via adaptive sampling that spends budget where it changes a decision [12].

Practical thesis restated: none of this is a reason to wait — a small eval set from real failures, a validated judge, and a confidence interval on every comparison are available today and pay immediately.

## What is eval-driven development?
**Covers:** chunk FAQ "What is eval-driven development?" (definition; OpenAI practice)

Eval-driven development treats evaluations as the unit tests of an LLM system: a growing suite of scored test cases running on every change and gating what ships. Instead of judging a change by eyeballing outputs, run it against a held-out set with defined success criteria and compare statistically. OpenAI frames it as evaluating early and often, writing scoped tests at each stage, running continuous evaluation on every change, and growing the set as new failure modes appear. The shift is from vibes — a subjective sense output looks good — to a measured, repeatable signal surviving model swaps, prompt edits, or refactors.

## Why can't I just use ordinary unit tests for an LLM system?
**Covers:** chunk FAQ "Why can't I just use ordinary unit tests for an LLM system?" (non-determinism; scored criteria over samples)

Because an LLM system has no single correct output to assert against and does not run the same way twice. A unit test checks an exact value; an LLM can phrase the right answer countless valid ways, succeed on one sampling and fail on the next, and be partially correct rather than binary. Evals adapt testing: programmatic checks where an exact rule exists, model-based grading where judgment is needed, distributions over many trials rather than single pass/fail. Evals are still tests — suite, CI gate, regression tracking — but the assertion is a scored criterion over samples, not an equality check on one run.
