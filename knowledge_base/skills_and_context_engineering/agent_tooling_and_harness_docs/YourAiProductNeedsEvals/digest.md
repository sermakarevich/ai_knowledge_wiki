> [[index|Wiki]] | [[summary|Summary]]

# Your AI Product Needs Evals – Hamel’s Blog — Digest

## 1. [[wiki/01-motivation|Motivation]]

**In one sentence:** Unsuccessful LLM products almost always lack robust evaluation systems, so success depends on iterating fast through evaluating, debugging and changing the system, and the author shows this through the Rechat/Lucy case study, starting with Level 1 unit tests (cheap assertions run on every code change).

- Hamel (who led the team behind CodeSearchNet, a precursor to GitHub CoPilot) says unsuccessful LLM products "almost always share a common root cause: a failure to create robust evaluation systems."
- Vibe checks are useful but not enough; product evals tailored to users' tasks measure something different from general model benchmarks.
- Success hinges on iteration speed across three activities: evaluating quality (tests), debugging issues (logging and inspecting data), and changing behavior (prompt engineering, fine-tuning, code). Many people focus only on the third, which keeps their products at demo level.
- Lucy, Rechat's real estate AI assistant, plateaued after early prompt-engineering gains: fixing one failure caused others (whack-a-mole), visibility beyond vibe checks was limited, and prompts grew long and unwieldy.
- There are three evaluation levels: Level 1 unit tests, Level 2 model and human eval (including debugging), Level 3 A/B testing. Cost rises Level 1 < Level 2 < Level 3, which sets cadence: Level 1 on every code change, Level 2 on a set cadence, Level 3 only after significant product changes.
- Level 1 tests are assertions (like pytest) that must run fast and cheaply. They are organized by feature and scenario (e.g. Listing Finder: `len(listing_array)` equal to 1, greater than 1, equal to 0) plus generic ones (e.g. a regex asserting no UUID is exposed in the output).
- Test inputs can be generated synthetically with an LLM (Rechat prompt: "Write 50 different instructions…"), without waiting for production data. A good sign is the model struggling to pass them.
- Unlike traditional unit tests, a 100% pass rate is not required; the pass rate is a product decision. Rechat has hundreds of such tests, runs them in CI, and tracks results over time in Metabase.

## 2. [[wiki/02-logging-traces|Logging Traces]]

**In one sentence:** Log your LLM traces, remove all friction from reading and labeling them (ideally with a small custom viewer), align an LLM judge with human labels, and then reuse the same eval infrastructure for A/B tests, fine-tuning data and debugging.

- A trace is a logical grouping of logs (a user session or a request flow); for LLMs it usually means a conversation: user message, AI response, next user message.
- Rechat used LangSmith (fed automatically by LangChain) to log and read traces; whatever tool you pick must do searching, filtering and reading traces well, and some tools get these basics wrong.
- Remove all friction from looking at data: build a domain-specific viewer (Gradio, Streamlit, Panel or Shiny, under a day) that puts tool/scenario, synthetic-vs-real origin, filters and CRM/trace links on one screen.
- Label examples as good/bad (binary) first; scores and granular ratings are more onerous to manage. Start by reading traces from ALL test cases plus user traces, and sample less over time ("no free lunch").
- LLM-based evaluation must be aligned with a human: track model-human correlation, collect critiques, and iterate on the judge mainly by prompt engineering. Use the most powerful model you can afford, and keep a mini-eval system for the judge.
- Raw agreement is only OK on balanced data (about 50% failures in the example); in general measure precision and recall separately.
- Level 3 is A/B testing, suitable for mature products. Evaluating RAG sub-components is out of scope (see Jason Liu).
- An eval system gives fine-tuning data and debugging for free: filter synthetic data with Level 1/2 tests and the critique model, and reuse the trace database, assertions and log search to find root causes.

## The argument in five moves

1. Failing LLM products usually lack robust evaluation, so success depends on how fast you can evaluate, debug and change the system.
2. The Lucy case study shows prompt engineering alone plateaus into whack-a-mole, which calls for a systematic evaluation approach.
3. Start with Level 1 unit tests: cheap scoped assertions on synthetic inputs, run in CI and tracked over time, where the pass rate is a product decision.
4. Move to Level 2 by logging traces, removing all friction from reading and labeling them, and aligning an LLM judge with human labels.
5. Level 3 A/B testing comes later for mature products, once the product is ready for real users.
6. The same eval infrastructure then yields fine-tuning data and debugging for free, creating a flywheel for fast iteration.
