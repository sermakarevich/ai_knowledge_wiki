> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: LLM and Agent Evaluation | MLflow AI Platform

## Claims vs. evidence

- Claim: MLflow supports Evaluation-Driven Development (EDD) from development to production. Evidence in digest: only a feature list (datasets, feedback, judges, tracing). No numbers on quality gain, cost, or adoption.
- Claim: Evaluation Datasets are a "single source of truth" that turn ad-hoc testing into systematic QA. Evidence: two-row toy examples (`2+2`, taco question). No proof they stay clean at scale.
- Claim: Built-in and custom LLM-as-a-Judge scorers automate slow expert review. Evidence: one `Correctness()` plus one `Guidelines` example. No data on judge accuracy, bias, or agreement with humans.
- Claim: MLflow is "the industry's most-trusted open source AI engineering platform". Evidence: none given. This is marketing language, not a measured fact.
- Claim: Tracing latency, token usage, and quality metrics finds bottlenecks. Evidence: plausible, but no before/after example or cost-saving case.
- Claim: Dataset + Scorer + Predict Function is all an evaluation needs. The three-part shape is clear, but the digest shows only tiny QA cases, not agents with tools, retries, or long sessions.
- Overall: the page argues by description ("here is what the feature does"), not by proof (benchmarks, comparisons, failure stories).

## Genuinely new vs. repackaged

- Genuinely useful packaging: one place for datasets, traces, human feedback with user/timestamp/revision metadata, eval runs, and production monitoring. The integration is the value.
- Repackaged: Evaluation Datasets are test fixtures with a new name. Every test suite already stores inputs plus expected outputs.
- Repackaged: "EDD" is test-driven development applied to prompts and agents. The loop (write test, run, fix, repeat) is old; only the judge type is new.
- Repackaged: LLM-as-a-judge is an industry-wide pattern, not an MLflow invention. MLflow just ships ready-made scorers and a custom-judge toolset.
- Repackaged: tracing latency and tokens is standard observability. Attaching feedback to traces is good design, but not a new science.
- Net: not a new evaluation theory. It is a practical bundle of known ideas inside a familiar tracking tool.

## Weaknesses and blind spots

- Toy examples only: `2+2`, taco answers, English-language check. Nothing about multi-step agents, tool calls, RAG, or vague real-world tasks.
- No judge validation: no warning that judges can be biased, gameable, or disagree with experts. No calibration or human-agreement step shown.
- No dataset Quality story: who writes expectations, how they rot as the product changes, how to version or de-duplicate rows — all missing.
- No cost/latency trade-off: running judges on every output costs money and time. No guidance on sampling or when human review is still required.
- No negative results: nothing about what EDD fails at, flaky evals, or gaming the scorer (e.g. short answers that pass `exact_match` style checks).
- No comparison: no contrast with LangSmith, Braintrust, Arize, or plain pytest plus logging. Reader cannot judge alternatives.
- No statistical thinking: no mention of sample size, confidence, or flakiness across reruns of non-deterministic models.
- No security/privacy note: traces and feedback can hold user data, yet retention, redaction, and access control are not discussed.
- Possible doc bug carried over: `mlflow server --port5000` looks like a typo for `--port 5000`. Small, but it hints the page was not carefully checked.
- Vendor framing: written by the tool maker, so limits and lock-in costs are absent.

## Applicability

- Small prompt projects: the Dataset + Scorer + Predict Function shape is simple enough to copy directly for regression tests on prompts.
- Agent projects: tracing plus attached human feedback is a workable pattern for debugging multi-step runs, even without adopting all of MLflow.
- Teams: shared eval runs in a UI beat screenshots and spreadsheets for review and sign-off.
- Limits: agentic work with tools, memory, and long horizons will outgrow the two-row QA pattern fast; expect to build custom scorers and sampling.
- Demo path is easy: public demo, Start Demo button, or `uvx mlflow demo` lowers the cost of a first trial.
- **Relevance to my work**
  - AI/ML engineering: copy the three-part eval shape (dataset, scorer, predict function) as a standard template for every LLM feature, so regressions are caught early.
  - Agentic systems: use trace-attached feedback with user, timestamp, and revision metadata to debug agent failures and collect training signal for better judges.
  - The Elisity data platform: apply dataset versioning and production tracing (latency, token use, quality flags) to data-assistant and monitoring agents, linking eval rows back to real pipeline traces.

## What this changes

- It makes the default stronger: every LLM or agent change should come with a dataset row and a scorer, not a manual "looks good" check.
- It shifts review work: experts write guidelines and spot-check judges instead of grading every output by hand.
- It connects production to development: traces and feedback flow back into datasets, so live failures become tomorrow's test cases.
- It does not change the hard parts: defining good expectations, validating judges, and keeping datasets fresh remain human work.
- Practical takeaway: adopt the workflow shape now; adopt the specific MLflow tooling only after a small pilot proves it fits.
- Suggested pilot metric: judge-vs-human agreement rate plus eval rerun stability before rolling out to the team.

## Verdict

Useful docs page, weak proof. The EDD loop and the Dataset/Scorer/Predict Function split are worth copying, but the claims of trust, scale, and automation rest on description rather than evidence. Toy examples do not show agent reality, and judge risks are unmentioned. For my work, the pattern transfers directly while the platform needs a pilot first: run one small agent eval in MLflow, check judge-vs-human agreement, and compare against lighter tooling before committing. On that basis: **trial**
