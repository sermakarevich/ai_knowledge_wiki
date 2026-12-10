[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Navigation
**In one sentence:** This chunk is Red Hat Developer site navigation boilerplate plus the article's header, which frames eval-driven development as needed because agentic variability breaks deterministic tests, and outlines the 8-stage evaluations journey and the it-self-service-agent quickstart series.
## Key points
- The article is "Eval-driven development: Build and evaluate reliable AI agents" by Michael Dawson, dated March 23, 2026.
- The core claim: existing deterministic test frameworks don't work well for agentic systems because any turn has many correct phrasings (e.g. eligibility can be communicated "in any number of different ways").
- Because of that variability, a comprehensive test suite — called evaluations in AI systems — is even more important to meet business goals.
- The evaluations framework was developed while building the `rh-ai-quickstart/it-self-service-agent` AI quickstart, and let the team "iterate rapidly and make progress."
- AI quickstarts are described as a catalog of ready-to-run, industry-specific use cases for Red Hat AI environments, "simple to deploy, explore, and extend."
- This article is Part 5 of a 9-part series on the it-self-service-agent quickstart (Parts 1–9 listed, from IT automation intro through CI/CD).
- The team describes a typical 8-stage evaluations journey: (1) manual testing with a few predefined conversations through (8) continuous monitoring, and states they are currently at stage 6 with cost instrumentation.
- The rest of the chunk is site navigation boilerplate (AI, Learn, Build, Community menus; search, login, account) with no eval methodology content.
---
## Article header
| Field | Value (verbatim) |
|---|---|
| Title | Eval-driven development: Build and evaluate reliable AI agents |
| Author | Michael Dawson |
| Date | March 23, 2026 |
| Topics | Artificial intelligence, Automation, Data science, Python |
| Products | Red Hat AI, Red Hat Enterprise Linux AI, Red Hat OpenShift AI |

> "This posts cover the evaluations framework and approach my team used to develop the rh-ai-quickstart/it-self-service-agent AI quickstart and the key insights we learned along the way. This framework allowed us to iterate rapidly and make progress."

> "We all know that testing is a vital part of building applications. However, existing test frameworks and approaches don't work well for agentic systems because of inherent variability. It's not as simple as checking that the agent said exactly, "Yes, you are eligible"—the agent might communicate that in any number of different ways."

> "This means that for any turn in a conversation, there are many correct responses, which makes it difficult to test with frameworks that expect deterministic output. If anything, that variability makes it even more important to have a comprehensive test suite (often called evaluations in the context of an AI system) to ensure the project meets its business goals."

## About AI quickstarts and series context
> "AI quickstarts are a catalog of ready-to-run, industry-specific use cases for your Red Hat AI environment. Each AI quickstart is simple to deploy, explore, and extend. They give teams a fast, hands-on way to see how AI can power solutions on open source infrastructure."

Series for the it-self-service-agent quickstart (this article is Part 5):

| Part | Title (verbatim) |
|---|---|
| 1 | AI quickstart: Self-service agent for IT process automation |
| 2 | AI meets you where you are: Slack, email & ServiceNow |
| 3 | Prompt engineering: Big vs. small prompts for AI agents |
| 4 | Automate AI agents with the Responses API in Llama Stack |
| 5 | Eval-driven development: Build and evaluate reliable AI agents |
| 6 | Distributed tracing for agentic workflows with OpenTelemetry |
| 7 | 3 lessons for building reliable ServiceNow AI integrations |
| 8 | Guardrails: Enterprise safety shields with Llama Stack |
| 9 | Deploy with confidence: Continuous integration and continuous delivery for agentic AI |

## Our evaluations journey (stages listed in chunk)
> "During the development of this AI quickstart, we followed the evaluation journey described below. This process is typical for those developing agentic applications:"

| Stage | Label (verbatim) |
|---|---|
| 1 | Manual testing with a few predefined conversations |
| 2 | Automated evaluation with basic metrics |
| 3 | Use-case-specific metrics with context |
| 4 | Multi-type coverage (predefined + generated + known bad) |
| 5 | Continuous integration/continuous deployment integration |
| 6 | Cost-awareness |
| 7 | Additional context from OpenTelemetry (OTEL) integration and user feedback |
| 8 | Continuous monitoring |

> "We are currently at stage 6, with instrumentation that lets us assess the cost of running our evaluations."

## Site navigation boilerplate (no eval content)
Menus present in the chunk: Explore Red Hat (AI get-started, featured resources, AI Factory with NVIDIA); Learn (self-guided, hands-on, browse by topic, training & certifications); Build (get started, download products, featured, references); Community (get involved, follow along, get help, Developer program); plus Search, "Recommended" panel, login/account panel, Console/Docs/Support links.

**Covers:** chunk 01-navigation (site nav boilerplate + article header, series list, and evaluations-journey stage list; no DeepEval methodology or results)
