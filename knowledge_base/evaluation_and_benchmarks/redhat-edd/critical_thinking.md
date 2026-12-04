> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Eval-driven development: Build and evaluate reliable AI agents | Red Hat DeveloperRed Hat

Scope: written only from the digest and wiki notes (never the source article or the web).
Method: compared each claim against the evidence quoted in the notes, then asked what is new, what is missing, and what transfers to my work.

## Claims vs. evidence

- Claim: deterministic tests fail for agents because one turn has many correct phrasings. Evidence: strong. The eligibility example ("in any number of different ways") is concrete and matches the observed run-to-run variation in generated conversations.
- Claim: the framework let the team "iterate rapidly and make progress." Evidence: moderate. The notes show a real pipeline (JSON scripts, `evaluate.py`, nightly CI), but speed is asserted, not measured against a baseline.
- Claim: a smaller model with one "big" prompt only appeared to work until automated evals exposed overfitting. Evidence: strong as a cautionary tale, though it rests on a single reported case (Llama-4-Scout-17B-16E).
- Claim: the judge must be at least as capable as the agent model. Evidence: moderate-strong. Llama-4-Scout missed 4-5 of 11 known-bad cases while llama-3-3-70b-instruct-w8a8 caught all, but the stronger judge still showed intermittent false positives on one metric.
- Claim: larger/longer runs catch intermittent failures (100-200 clean runs, then nightly failures under load). Evidence: moderate. Plausible and honestly reported, but no failure-rate numbers or statistics are given.
- Claim: the sample run cost $0.64 (1.6M input + 64K output tokens at frontier rates). Evidence: weak as a general guide. It is one arithmetic example, while the team actually runs self-hosted models to avoid cloud bills — so the quoted figure does not describe their real spend.
- Claim: the team is at stage 6 of 8 with cost instrumentation. Evidence: moderate. Stages 1-8 are listed and stage-6 tooling (token counting) is described, but stages 7-8 (OTEL context, monitoring) are future work, not demonstrated.

## Genuinely new vs. repackaged

- Genuinely useful: the 8-stage journey (manual → basic metrics → custom metrics → multi-type coverage → CI → cost → OTEL context → monitoring) gives teams a realistic adoption ladder instead of "just write evals."
- Genuinely useful: "test your tests" with 11 known-bad fixtures (wrong eligibility, missing confirmation, no ticket number). Treating metrics as code that needs its own test suite is the strongest idea here.
- Genuinely useful: the explicit failure-triage loop (check conversation → check metric strictness → fix agent or metric → re-run good and bad sets → add new bad cases). Simple, but rarely written down.
- Repackaged: LLM-as-judge scoring (ConversationalGEval, 0-1 scores, thresholds 1.0/0.7) is standard DeepEval practice, not invented by this team.
- Repackaged: simulator-generated conversations (ConversationSimulator + ConversationalGolden) and CI/nightly runs are standard software habits applied to agents.
- Repackaged: most of the top-10 list (embrace non-determinism, agree on "good enough," automate early, track costs) is good engineering advice restated for agents rather than new research.

## Weaknesses and blind spots

- No numbers that matter: pass rates over time, false-positive/false-negative rates per metric, and regression examples are absent. We get "catches all" and "intermittent" but not counts.
- The judge's own unreliability is admitted (one metric's intermittent false positives) but not solved — a flaky judge inside CI can erode trust or waste triage time.
- Threshold choice (1.0 vs 0.7) looks hand-tuned per metric with no calibration method described. Readers cannot reproduce how "good enough" was set.
- Coverage is thin: 15 custom metrics and ~20 nightly conversations for a 9-turn multi-path flow is a start, not proof of comprehensiveness. Edge cases (ineligible users proceeding, routing failures) get one fixture each.
- Human agreement is missing: no check that judge scores match human or business-owner judgment, so systematic judge bias could go unnoticed.
- Cost analysis is shallow: one frontier-rate example plus "we self-host" tells readers little about budgeting their own nightly evals.
- Single-vendor framing: Promptfoo was dismissed in one line, other frameworks are unmentioned, and the whole stack (OpenShift AI, Llama Stack, Knative/Kafka) assumes Red Hat infrastructure.
- Safety and privacy are deferred: guardrails and tracing belong to later parts of the series, so this article's "reliable" claim covers functional correctness only.

## Applicability

- Works best for: multi-turn task agents with clear business rules (eligibility checks, confirmations before side effects, ticket/ID returned), where scripted plus simulated conversations can cover the main paths.
- Transfers as-is: JSON conversation fixtures, known-bad sets, `evaluate.py`-style unified runner, nightly plus scaled-up pre-release runs, per-run token accounting.
- Needs adaptation: metric rubrics, thresholds, and judge-model choice must be re-derived per domain; the laptop-refresh specifics (ServiceNow fields, RAG options) do not transfer.
- Do not copy: the exact 20-conversation nightly volume or the frontier-rate cost math — scale to your own failure-rate data and your own hosted vs. API costs.

**Relevance to my work**

- AI/ML engineering: adopt the known-bad fixture habit — every bug found in review becomes a regression case, and every metric change must re-pass the good and bad sets before merge.
- Agentic systems: copy the pre-side-effect confirmation metric pattern (explicit user confirmation before ticket creation / writes), since our agents also take real actions, not just chat.
- Elisity data platform: the staged journey fits us — start with scripted conversation fixtures against our data-access agents, add use-case metrics (correct policy cited, no data leaked across tenants), then wire nightly runs with token-cost tracking per dataset and model.

## What this changes

- It moves evals from "run a few chats by hand" to "metrics are code: versioned, tested against known-bad cases, and run in CI" — that is the practical shift worth copying.
- It reframes overfitting: a prompt that passes five manual chats proves nothing. Automated varied conversations are the minimum bar before claiming a prompt or model change works.
- It makes cost a first-class eval concern (instrument tokens from day one), which matters as soon as nightly runs multiply across models and prompts.
- It does not change the deeper problems: judge reliability, threshold calibration, and human alignment still need separate solutions.

## Verdict

The article is a solid practitioner report, not research: one team's honest pipeline with reusable habits (known-bad sets, triage loop, staged adoption) but thin quantification and a vendor-stack framing. Its best ideas are cheap to trial and independent of Red Hat tooling. For my agent work and the Elisity platform, the fixture-plus-judge-plus-nightly pattern is worth piloting on one real workflow before committing further: **trial**.
