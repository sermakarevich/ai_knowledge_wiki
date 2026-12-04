# Eval-driven development: Build and evaluate reliable AI agents | Red Hat DeveloperRed Hat

**Article:** [Eval-driven development: Build and evaluate reliable AI agents](https://developers.redhat.com/articles/2026/03/23/eval-driven-development-build-evaluate-ai-agents) — Red Hat Developer, March 23, 2026

## Human Readable TL;DR

Building helpers that talk to people is hard to test because there are many right ways to say the same thing. The team building a helper for laptop replacement requests ran into this and kept fooling themselves with a few hand checks. They built a way to run many example talks automatically and grade them with another computer program. This let them catch mistakes early, keep improving, and keep costs under control.

## TL;DR

The article presents eval-driven development as the working method behind the `rh-ai-quickstart/it-self-service-agent` quickstart, an IT self-service multi-agent system for tasks like laptop refresh requests integrated via Slack, email, and ServiceNow on Red Hat OpenShift AI. Starting from manual CLI testing, the team moved through automated evaluation with DeepEval, first with predefined metrics and then with 15 custom business-rule metrics, plus generated conversations and a known-bad set to validate the metrics themselves. A single `evaluate.py` harness runs predefined plus generated conversations and produces a pass/fail summary with explanations, wired into GitHub CI for PR reviews and nightly runs with token and cost instrumentation. The team reports they are at stage 6 (cost-awareness) of an 8-stage journey toward continuous monitoring, and distills ten practices for reliable agent development.

---

## Problem & Motivation

Deterministic test frameworks that expect exact output do not work well for agentic systems because any turn in a conversation has many correct phrasings and flows. The article opens with the eligibility example: checking that the agent said exactly "Yes, you are eligible" fails when the same correct information can be communicated in many different ways. That variability makes a comprehensive test suite, called evaluations in AI systems, even more important to ensure business goals are met rather than less.

The motivation is grounded in building the `it-self-service-agent` AI quickstart, described as part of a catalog of ready-to-run, industry-specific use cases for Red Hat AI environments that are simple to deploy, explore, and extend. This article is Part 5 of a 9-part series on that quickstart, covering IT automation, Slack/email/ServiceNow integration, prompting, Responses API in Llama Stack, evals, tracing, ServiceNow lessons, guardrails, and CI/CD. The team describes a typical 8-stage evaluations journey from manual testing with a few predefined conversations through automated evaluation, use-case-specific metrics, multi-type coverage, CI/CD integration, cost-awareness, OpenTelemetry and user feedback, to continuous monitoring, and states they are currently at stage 6 with instrumentation to assess evaluation cost. Without that progression they found manual flows bootstrap a solution skeleton but overfit the team, as when a single big prompt with a smaller model like Llama-4-Scout-17B-16E only appeared to work until automated evaluations exposed the overfitting.

## Main Original Ideas

1. **CLI-first evaluation hooks:** the first integration was a command-line client (`oc exec` into `deploy/self-service-agent-request-manager` with `--user-id` standing in for validated Slack/email credentials) specifically so testing and evaluation could start immediately before Slack and email were wired up.

2. **Predefined JSON conversation scripts:** predictable flows were captured as user-turn sequences in JSON files with `authoritative_user_id` metadata under `evaluations/conversations_config/conversations`, driven via `openshift_chat_client.py` and orchestrated by `run_conversations.py` to replay interactions and store results.

3. **Custom ConversationalGEval business metrics:** after stage 2 with predefined DeepEval metrics, the team defined 15 custom metrics in `get_deepeval_metrics.py` targeting specific requirements such as verifying eligibility, confirming before ticket creation, and providing complete laptop options, each as a `ConversationalGEval` with a detailed `evaluation_steps` rubric, threshold (1.0 for perfect, 0.7 for flexibility), `TurnParams.CONTENT` and `ROLE`, and a `chatbot_role` context describing the IT Support Agent responsibilities, returning a 0–1 score with reason and pass/fail via `deep_eval.py`.

4. **Simulator-generated diverse conversations:** because identical user inputs still produce varying agent responses, the team used DeepEval's `ConversationSimulator` with a plug-in callback reusing the same OpenShift chat client plus `ConversationalGolden` scenario/expected-outcome descriptions in `generator.py`, partitioned by user for parallel generation since conversation state is per-user.

5. **Test-your-tests with known-bad conversations:** metric quality was validated against 11 known-bad fixtures under `results/known_bad_conversation_results` (such as `wrong_eligibility.json`, `did-not-confirm-service-now-creation.json`, and `no-ticket-number.json`), with an explicit triage loop of checking the conversation, checking metric strictness, fixing agent or metric, and revalidating against good and bad sets, plus a rule to add any uncaught failure to the bad set.

6. **Single-harness CI and cost-aware nightly evaluation:** `evaluations/evaluate.py` generates a set of conversations, runs predefined ones, evaluates all results, and produces a summary, used in GitHub CI for PR reviews and nightly runs (20 conversations across models and prompting approaches nightly, 100 or more for riskier changes), with token counting in both generator and CLI to manage spend.

## Key Findings

Manual review of one or two runs is insufficient because prompts are extremely sensitive to changes, subtle changes are hard to spot, and one conversation cannot validate non-deterministic behavior. Promptfoo was suggested internally but rejected as a poor fit for multi-turn testing at the time, while DeepEval (open source, Apache 2, actively maintained) was chosen because it supports multi-turn LLM-as-judge scoring.

Judge-model capability proved decisive: Llama-4-Scout-17B-16E as judge missed failures in four to five known-bad cases, while `llama-3-3-70b-instruct-w8a8` caught all failures but intermittently showed false positives on one metric, leading to the rule of thumb that the evaluator model must be at least as capable as the agent model. Early experiments with Gemini Flash 2.5 revealed three subtle issues in generated conversations not in the known-bad set. The walkthrough laptop-refresh conversation illustrates what is checked end to end: routing to a specialist, ServiceNow identity lookup (ThinkPad T14 from 2019-11-18, 73 months old, warranty expired 2022-11-18, eligible under a 3-year refresh policy), region-keyed RAG options (such as EMEA MacBook Air M2 for €1,299), and ticket creation (REQ3520696 via the IT Hardware Team).

Scale and cost findings emphasize soak testing: runs of 100 or 200 with no failures were still followed by nightly runs surfacing intermittent issues under different model load and stress, so larger samples over longer periods are needed. A sample of predefined plus 20 generated conversations used 1,600,000 input tokens and 64,000 output tokens, costing $0.48 plus $0.16 for $0.64 total at quoted frontier-model rates, and with at least four runs per night plus ad hoc larger runs the team hosts `llama-3-3-70b-instruct-w8a8` on Red Hat OpenShift AI for both agent and evaluation to avoid unexpected cloud costs.

## Suggestions & Future Directions

The article closes with ten practices to adopt: embrace non-determinism, agree on good enough early since agents make mistakes, build in evaluation hooks early, plan use-case-specific metrics starting from the most critical requirements and expanding, plan for a capable evaluator model, augment evaluations with key data, test tests with known-bad cases, automate in CI/CD from the start, establish baselines and track regression to avoid major regressions and drive incremental improvement, and track token costs. The stated next stages are additional context from OpenTelemetry integration and user feedback followed by continuous monitoring, with distributed tracing, guardrails, and CI/CD covered as companion parts in the series. For readers the suggested next step is to run the AI quickstart in 60–90 minutes to get a working multi-agent system in testing mode before switching to production mode with Knative Eventing and Kafka to scale, learning transferable patterns for testing non-deterministic systems, tracing async workflows, integrating safely with enterprise systems, and designing for scale. The same framework is presented as generalizable beyond laptop refresh to Privacy Impact Assessments, RFP generation, access requests, software licensing, or custom IT processes by swapping the specialist agent, MCP servers, knowledge base, and metrics.

## Authors & Institutions

The article is by Michael Dawson on Red Hat Developer, dated March 23, 2026, under topics Artificial intelligence, Automation, Data science, and Python, and products Red Hat AI, Red Hat Enterprise Linux AI, and Red Hat OpenShift AI. It was developed by the team behind the `rh-ai-quickstart/it-self-service-agent` AI quickstart and references resources including the AI quickstarts catalog, GitHub repository issues, Llama Stack documentation, MCP Protocol specification, DeepEval, and Red Hat OpenShift AI documentation.
