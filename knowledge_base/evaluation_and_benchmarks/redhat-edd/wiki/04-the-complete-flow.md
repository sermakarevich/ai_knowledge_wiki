[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The complete flow
**In one sentence:** A single `evaluate.py` script runs predefined plus generated conversations and summarizes results, wired into GitHub CI with nightly runs and cost controls, yielding ten evaluation practices and a quickstart path.
## Key points
- The `it-self-service-agent/evaluations/evaluate.py` script generates a set of conversations, runs the predefined conversations, evaluates all results, and produces a summary where DeepEval explains any failure.
- The team uses the framework in GitHub CI for PR reviews and nightly runs, currently running 20 conversations each night across different models and prompting approaches, and scales to 100 or more conversations for riskier changes.
- Larger, longer-running samples catch subtle intermittent failures: runs of 100 or 200 with no failures were later followed by nightly runs surfacing intermittent issues when the model was under different load and stress.
- A sample run of predefined plus 20 generated conversations used 1,600,000 input tokens and 64,000 output tokens, costing $0.48 + $0.16 = $0.64 at the quoted frontier-model rates.
- Cost is managed by running at least four runs per night plus ad hoc larger runs, so the team uses a `llama-3-3-70b-instruct-w8a8` model hosted on Red Hat OpenShift AI for both agent and evaluation to avoid unexpected cloud costs.
- The top-10 practices are: embrace non-determinism; agree on "good enough" early; build in evaluation hooks early; plan use-case-specific metrics; plan a capable evaluator model; augment with key data; test your tests; automate in CI/CD from the start; establish baselines and track regression; track token costs.
- The quickstart takes 60–90 minutes (working system in under 90 minutes), starting in testing mode and switching to production mode with Knative Eventing and Kafka to scale.
- The same framework generalizes beyond the laptop-refresh example to Privacy Impact Assessments, RFP generation, access requests, software licensing, or custom IT processes by swapping the specialist agent, MCP servers, knowledge base, and metrics.
---
## The complete flow
**Covers:** The complete flow

To make predefined plus N generated conversations easy to run, the team created `it-self-service-agent/evaluations/evaluate.py`, which generates conversations, runs predefined ones, evaluates all results, and generates a summary (Figure 3 shows a 20-conversation run with no failures; DeepEval explains failures when they occur).

CI usage stated verbatim:

> "We use this in our GitHub CI for PR reviews and nightly runs."

> "We currently run 20 conversations using different models and different prompting approaches every night."

> "We have found that you need to do a larger number of runs, over a larger time period to catch subtle and intermittent failures."

> "The team agreed: Evaluation and CI/CD are critical for maintaining development velocity."

> "We use our evaluation framework along with CI/CD to avoid major regressions, identify intermittent issues and drive incremental improvement."

Scale details:

| Run type | Volume |
|---|---|
| Nightly CI | 20 conversations, different models and prompting approaches |
| Higher-risk changes | 100 or more generated conversations |
| Soak / intermittent detection | Runs of 100 or 200 without failure still followed by nightly runs surfacing intermittent issues under different model load and stress |

## Cost
**Covers:** Cost

Both the generator and the CLI are instrumented to count tokens; Figure 4 shows token usage and cost estimation for predefined plus 20 generated conversations.

| Item | Calculation | Amount |
|---|---|---|
| Input tokens | 1,600,000 tokens × $0.30 per million | $0.48 |
| Output tokens | 64,000 tokens × $2.50 per million | $0.16 |
| Total Cost | $0.48 + $0.16 | $0.64 |

Quoted verbatim: "Using standard rates for one of the frontier models" for the above estimate.

Cost-control facts:

- At least four runs each night, plus many ad hoc runs with even more conversations.
- Agent and evaluation both use a `llama-3-3-70b-instruct-w8a8` model hosted on Red Hat OpenShift AI "to avoid any unexpected cloud costs at the end of the month."

## Wrapping up
**Covers:** Wrapping up — top 10 practices

The post demonstrates evaluations in the `rh-ai-quickstart/it-self-service-agent` AI quickstart. The closing top-10 list, verbatim:

1. "Embrace non-determinism."
2. "Agree on "good enough" early. Agents make mistakes, so don't expect perfection."
3. "Build in evaluation hooks early."
4. "Plan for use-case specific metrics."
5. "Plan for a capable evaluator model."
6. "Augment evaluations with key data."
7. "Test your tests (known bad cases)."
8. "Automate in continuous integration/continuous deployment from the start."
9. "Establish baselines and track regression."
10. "Track and manage token usage costs."

## Next steps
**Covers:** Next steps

| Point | Chunk claim |
|---|---|
| Try it | "Run the AI quickstart (60-90 minutes) to deploy a working multi-agent system." |
| Save time | Working system in under 90 minutes instead of weeks building orchestration and evaluation from scratch; start in testing mode, then switch to production mode using Knative Eventing and Kafka when ready to scale |
| What you'll learn | Production patterns transferable beyond IT automation: testing non-deterministic systems, distributed tracing for async AI workflows, integrating LLMs with enterprise systems safely, designing for scale |
| Customization path | Laptop refresh agent is one example; same framework supports Privacy Impact Assessments, RFP generation, access requests, software licensing, or custom IT processes via swapping specialist agent, MCP servers, knowledge base, and evaluation metrics |

## To learn more
**Covers:** To learn more (resources and page footer)

Resources named in the chunk: AI quickstarts catalog (fraud detection, document processing, customer service automation); GitHub repository issues; Llama Stack documentation; MCP Protocol specification; DeepEval; Red Hat OpenShift AI documentation. Page footer notes "Last updated: May 18, 2026".
