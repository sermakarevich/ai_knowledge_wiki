[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Eval Driven Development: What It Is and How To Do It Right
**In one sentence:** Eval driven development is the top-down practice of building LLM apps around evals first — curate ~100 goldens, define 3–5 metrics correlated with real performance, and iterate until all metrics pass — done with small high-quality datasets rather than TDD-style volume because evals are expensive, slow, and subjective.
## Key points
- EDD is a 3-step loop: curate ~100 goldens (ideally with expected outputs), define ~3–5 correlated metrics, and iterate until all metrics pass on the test cases.
- EDD is the top-down alternative to default bottom-up building (wire up the agent first, check quality later): define the standards separating a good AI app from a great one, then build toward them.
- Treating EDD exactly like TDD causes bottlenecks, high API costs, and frustration, because evals are expensive LLM calls, slow (generation + evaluation), and subjective (LLM-as-a-judge, fuzzy matching) versus free, instantaneous, objective tests.
- Dataset rule from enterprise experience: start with 100 goldens and scale to 500 at most; auto-generating masses of cases turns the dataset into meaningless AI slop.
- Small curated sets beat volume: the LIMA paper shows just 1,000 carefully curated examples can align a 65B model to perform on par with GPT-4, and the same less-is-more principle applies to evals.
- Nobody outside your team can hand you the metric list — success ("good") is product-specific and a source of moat — though TaskCompletionMetric works almost everywhere and custom G-Eval criteria must come from your understanding of users.
- For bounded explicit questions about "good," JevEval is a custom-metric path where Jev answers each question with calibrated probabilities and DeepEval computes the score with fixed math.
- Harness choice has two dimensions: concern type (Security — prompt injection, toxicity, PII leakage, jailbreaks — is non-negotiable; Functionality — task completion, tool-calling accuracy, factual correctness/hallucination) and harness type (component unit tests vs. end-to-end regression tests on goldens).
---
## What is Eval Driven Development?
**Covers:** top-down vs bottom-up building; EDD 3-step process; TDD comparison teaser

There are two ways to build an AI app: "The bottom-up approach is the default: start building, wire up the agent, and figure out whether it's any good later. The top-down approach flips the order — you first define the standards that separate a good AI app from a great one, then build toward them."

"Eval driven development is the top-down approach, and the standards are your evals."

"It borrows the spirit of test-driven development, but if you treat it exactly like TDD you'll burn your API budget and learn the wrong lessons."

"Eval driven development (EDD) is the process of using evals to iterate on LLM apps and AI agents. It is a 3-step process as follows:"

1. "Curate a dataset with a reasonable number of goldens (~100), ideally including expected outputs."
2. "Define around 3-5 metrics that correlate well to how your AI agent performs."
3. "Iterate until all metrics pass on your test cases."

For agents, "these metrics might also expand into evaluating sub-agents — something we call component-level evaluation."

"While the core philosophy is similar, treating EDD exactly like TDD—and trying to map their concepts 1:1—will quickly lead to bottlenecks, high API costs, and frustration."

## How to do eval driven development right
**Covers:** EDD vs TDD table; 100→500 golden rule; LIMA evidence

"The biggest mistake developers make when adopting EDD is treating it exactly like TDD."

| Feature | Eval-Driven Development (EDD) | Test-Driven Development (TDD) |
|---|---|---|
| Quantity vs Quality | High quality, low quantity (~100 goldens) | As many tests as possible |
| Cost | Expensive, LLM API calls | Essentially free |
| Speed | Takes time (LLM generation and evaluation) | Instantaneous |
| Nature | Subjective (LLM-as-a-judge, fuzzy matching) | Objective (pass/fail) |

"EDD forces you to focus on things that actually matter, rather than optimizing for vanity metrics or 100% test coverage."

Dataset rule: "start with 100 goldens, and scale to 500 at most. The worst mistake you can make is auto-generating so many test cases that your dataset devolves into meaningless AI slop."

Supporting evidence: "research like the LIMA: Less Is More for Alignment paper shows that just 1,000 carefully curated examples can align a 65B parameter model to perform on par with GPT-4. The same principle applies to evals: a small, high-quality dataset of ~100 goldens is far more effective than thousands of low-quality, auto-generated test cases."

## Evals that matter in eval driven development
**Covers:** why you can't test everything; the unanswerable "which metrics" questions; moats

"When you're paying for every test run and waiting for LLMs to evaluate other LLMs, you simply can't afford to test everything."

"So the real question becomes: what does 'success' look like for your AI app?"

Common questions the author gets: "Can you please tell me what metrics other companies in my industry use?" and "I'm building an agent for [insert use case here], which metrics should I pick?"

"No one outside your team can hand you that list — and that's not a limitation, it's actually good news. Why? Because that's where moats come from, insights into your product that someone can't easily copy."

### Finding what matters
**Covers:** TaskCompletionMetric default; custom G-Eval; JevEval path; human-in-the-loop alignment

"The reason I can't pick your metrics for customers is that I don't know what success looks like for their AI app, and more often than not, I usually haven't ever seen their customers interacting with their AI."

"What I do know however, is the TaskCompletionMetric works almost everywhere — while the custom G-Eval criteria that truly move the needle have to come from your understanding of what 'good' looks like for your users."

"When that definition of 'good' can be written as explicit bounded questions, JevEval gives you another custom-metric path: Jev answers each question with calibrated probabilities, and DeepEval calculates the score with fixed math."

Human-in-the-loop method: "divide the work across your team, annotate how 100 or so of your AI's outputs actually perform, and then figure out which combination of metrics has the highest alignment rate to those human judgments."

## Types of harnesses for eval driven development
**Covers:** concern dimension (security vs functionality); harness dimension (unit vs regression tests)

"There's really two dimensions to decide on the tests to setup for EDD. The first dimension is about the nature of the concern:"

- "Security: Prompt injection, toxicity, PII leakage, and jailbreaks. These are non-negotiable—if your agent is insecure, nothing else matters."
- "Functionality: Does the agent actually do what it's supposed to do? This covers task completion, tool calling accuracy, and factual correctness (hallucination)."

"While the second, is the type of eval harness to setup around your eval driven development workflow:"

- "Unit tests: These evaluate specific components of your agent. For example, if your agent has a retrieval step, you should evaluate context precision and recall independently of the final generation. If it uses a tool, evaluate the tool selection accuracy."
- "Regression tests: These are end-to-end evaluations run on your curated dataset of goldens. You run these every time you change the prompt, swap the model, or tweak the agent architecture to ensure you haven't degraded overall performance."

"Both work, and they're not mutually exclusive."
