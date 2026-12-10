# Code Review and Quality Gates

Part of [[../coding_agents|coding_agents]] — Keeping AI-written code honest: agentic reviewers, review workflow redesign, shipping discipline, and judging output.

## Papers

- [[RethinkingCodeReviewWorkflowsWithLLM/summary]] — Field study finds developers prefer proactive AI code-review summaries for unfamiliar changes and on-demand Q&A otherwise, with AI as junior partner not replacement.
- [[SphinxQuizHook/summary]] — Free hook quizzes developers on AI-written code before shipping to catch understanding loss; HN agrees the problem is real, split on forced vs optional.
- [[AskHnHowToDealWithShippingAiWrittenCodeYouDontUnderstand/summary]] — Engineer uneasy shipping AI code he only partly understands; HN advises owning design, keeping tasks small, verifying carefully, full review for critical paths.
- [[AskHnShippingUnreviewedCode/summary]] — HN consensus rejects shipping code no human reviewed; trust comes from small hands-on trials, tests and monitoring, plus manual hardening before merge.
- [[JevAsAJudge/summary]] — Cheap JEV judge matches expensive GPT-6 on easy preference pairs; confidence-gated escalation keeps ~99% accuracy while routing only half the cases upstairs.

- [[AgenticCodeReview/summary]] — Argues review is the new bottleneck as 4x output yields ~12% value with soaring churn, prescribing blast-radius tiering and heterogeneous multi-model review.
- [[OpenCodeReview/summary]] — Runs LLM review against git diffs with file-read and code-search tools for repo context, supporting local pre-commit checks and CI pipelines at scale.
- [[OrchestratingAICodeReviewAtScale/summary]] — Orchestrates seven specialized review agents with risk-based tiering and coordinator deduplication, handling 48k MRs in 30 days at ~3.6 minutes and ~$1 each.
- [[BalooBear/summary]] — Provides a self-hosted GitHub App that provisions a full PR checkout for an agentic reviewer to explore call chains before posting inline comments and check annotations.
- [[HeresHowIShipped2500PRsLastMonthToProductionLaurenTan/summary]] — Reports ~2,000 production PRs in a month by compounding verification skills, feature-map memory, a five-layer trust stack, and an agent-friendly framework.
