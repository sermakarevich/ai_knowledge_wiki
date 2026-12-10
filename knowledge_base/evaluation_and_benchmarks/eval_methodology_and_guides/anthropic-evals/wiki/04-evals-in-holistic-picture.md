[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# An overview of approaches for understanding AI agent performance
**In one sentence:** No single method catches every agent failure, so effective teams layer automated evals, production monitoring, A/B testing, user feedback, transcript review, and human studies — like the Swiss Cheese Model — to cover each other's gaps.
## Key points
- Automated evals run programmatically without real users on every commit, giving fast, reproducible, zero-user-impact iteration, but need up-front build cost plus ongoing maintenance to avoid drift and can create false confidence if they do not match real usage.
- Production monitoring tracks live metrics and errors to reveal real user behavior at scale and catch issues synthetic evals miss, but it is reactive (users are hit first), has noisy signals, needs instrumentation investment, and lacks grading ground truth.
- A/B testing compares variants on real traffic to measure actual outcomes (retention, task completion) while controlling for confounds, but takes days or weeks to reach significance, needs sufficient traffic, only tests deployed changes, and gives little "why" without transcript review.
- User feedback (thumbs-down, bug reports) surfaces unanticipated problems with real examples correlated with product goals, but is sparse, self-selected, skewed to severe issues, rarely explains why, is not automated, and shifts issue-catching cost onto users.
- Manual transcript review builds intuition for failure modes and calibrates what "good" looks like, catching subtle quality issues automated checks miss, but is time-intensive, does not scale, has inconsistent coverage, suffers reviewer fatigue/disagreement, and is usually qualitative rather than quantitative.
- Systematic human studies with trained raters are the gold standard for subjective or ambiguous tasks and calibrate model-based graders, but are expensive, slow, hard to run frequently, need reconciliation of inter-rater disagreement, and need domain experts for complex fields (legal, finance, healthcare).
- The recommended combination is: automated evals pre-launch and in CI/CD as first line of defense, production monitoring post-launch for drift and real-world failures, A/B testing for significant changes once traffic suffices, ongoing user-feedback triage plus weekly transcript sampling, and human studies reserved for calibrating LLM graders or subjective outputs.

---
## Comparison of six approaches
**Covers:** An overview of approaches for understanding AI agent performance

| Method | Pros | Cons |
|---|---|---|
| Automated evals — running tests programmatically without real users | Faster iteration; fully reproducible; no user impact; can run on every commit; tests scenarios at scale without requiring a prod deployment | Requires more up-front investment to build; requires ongoing maintenance as product and model evolves to avoid drift; can create false confidence if it doesn't match real usage patterns |
| Production monitoring — tracking metrics and errors in live systems | Reveals real user behavior at scale; catches issues that synthetic evals miss; provides ground truth on how agents actually perform | Reactive; problems reach users before you know about them; signals can be noisy; requires investment in instrumentation; lacks ground truth for grading |
| A/B testing — comparing variants with real user traffic | Measures actual user outcomes (retention, task completion); controls for confounds; scalable and systematic | Slow; days or weeks to reach significance and requires sufficient traffic; only tests changes you deploy; less signal on the underlying "why" for changes in metrics without being able to thoroughly review the transcripts |
| User feedback — explicit signals like thumbs-down or bug reports | Surfaces problems you didn't anticipate; comes with real examples from actual human users; the feedback often correlates with product goals | Sparse and self-selected; skews toward severe issues; users rarely explain why something failed; not automated; relying primarily on users to catch issues can have negative user impact |
| Manual transcript review — humans reading through agent conversations | Builds intuition for failure modes; catches subtle quality issues automated checks miss; helps calibrate what "good" looks like and grasp details | Time-intensive; doesn't scale; coverage is inconsistent; reviewer fatigue or different reviewers can affect the signal quality; typically only gives qualitative signal rather than clear quantitative grading |
| Systematic human studies — structured grading of agent outputs by trained raters | Gold-standard quality judgements from multiple human raters; handles subjective or ambiguous tasks; provides signal for improving model-based graders | Relatively expensive and slow turnaround; hard to run frequently; inter-rater disagreement requires reconciliation; complex domains (legal, finance, healthcare) require human experts to conduct studies |

Staging guidance from the source: "Automated evals are especially useful pre-launch and in CI/CD, running on each agent change and model upgrade as the first line of defense against quality problems. Production monitoring kicks in post-launch to detect distribution drift and unanticipated real-world failures. A/B testing validates significant changes once you have sufficient traffic. User feedback and transcript review are ongoing practices to fill the gaps: triage feedback constantly, sample transcripts to read weekly, and dig deeper as needed. Reserve systematic human studies for calibrating LLM graders or evaluating subjective outputs where human consensus serves as the reference standard."

Layering principle: "Like the Swiss Cheese Model from safety engineering, no single evaluation layer catches every issue. With multiple methods combined, failures that slip through one layer are caught by another."

Summary line: "The most effective teams combine these methods: automated evals for fast iteration, production monitoring for ground truth, and periodic human review for calibration."

## Conclusion
**Covers:** Conclusion

- "Teams without evals get bogged down in reactive loops—fixing one failure, creating another, unable to distinguish real regressions from noise."
- The compounding loop: "development accelerates as failures become test cases, test cases prevent regressions, and metrics replace guesswork."
- "Evals give the whole team a clear hill to climb, turning 'the agent feels worse' into something actionable."
- "The value compounds, but only if you treat evals as a core component, not an afterthought."
- Cross-cutting fundamentals: "Start early and don't wait for the perfect suite. Source realistic tasks from the failures you see. Define unambiguous, robust success criteria. Design graders thoughtfully and combine multiple types. Make sure the problems are hard enough for the model. Iterate on the evaluations to improve their signal-to-noise ratio. Read the transcripts!"
- Forward note: "AI agent evaluation is still a nascent, fast-evolving field. As agents take on longer tasks, collaborate in multi-agent systems, and handle increasingly subjective work, we will need to adapt our techniques."

## Appendix: Eval frameworks
**Covers:** Appendix: Eval frameworks

- Selection criterion: "The right choice depends on your agent type, existing stack, and whether you need offline evaluation, production observability, or both."
- Harbor: "designed for running agents in containerized environments, with infrastructure for running trials at scale across cloud providers and a standardized format for defining tasks and graders"; "Popular benchmarks like Terminal-Bench 2.0 ship through the Harbor registry."
- Braintrust: "combines offline evaluation with production observability and experiment tracking"; "Its `autoevals` library includes pre-built scorers for factuality, relevance, and other common dimensions."
- LangSmith: "tracing, offline and online evaluations, and dataset management with tight integration into the LangChain ecosystem"; Langfuse: "similar capabilities as a self-hosted open-source alternative for teams with data residency requirements."
- Arize: "Phoenix, an open-source platform for LLM tracing, debugging, and offline or online evaluations, and AX, a SaaS offering that extends Phoenix for scale, optimization and monitoring."
- Framework caveat: "Many teams combine multiple tools, roll their own eval framework, or just use simple evaluation scripts as a starting point. We find that while frameworks can be a valuable way to accelerate progress and standardize, they're only as good as the eval tasks you run through them. It's often best to quickly pick a framework that fits your workflow, then invest your energy in the evals themselves by iterating on high-quality test cases and graders."
