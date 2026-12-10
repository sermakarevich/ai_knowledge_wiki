> [[index|Wiki]] | [[summary|Summary]]
# Eval-driven development: Build and evaluate reliable AI agents | Red Hat DeveloperRed Hat — Digest

## 1. [[wiki/01-navigation|Navigation]]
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

## 2. [[wiki/02-an-example-conversation|An example conversation]]
**In one sentence:** The chunk walks through a 9-turn laptop-refresh conversation (routing → eligibility check → RAG option list → ServiceNow ticket REQ3520696) to show the agent's moving parts, then shows how the team bootstrapped testing with a CLI plus predefined JSON conversation scripts before automating evaluation.
## Key points
- The example agent helps users submit laptop refresh requests, starting with a routing agent that directs the user to a specialist agent (laptop refresh or email address updates).
- In turn 2 the agent pulls the user's laptop record from ServiceNow by identity: ThinkPad T14, purchased 2019-11-18, age 6 years 1 month (73 months), warranty expired 2022-11-18, eligible because the refresh policy is every 3 years.
- In turn 4 the laptop options come from a retrieval-augmented generation (RAG) knowledge base keyed on the user's region — e.g. EMEA option 1: MacBook Air M2 (apple_mac_book_air_m_2), €1,299, macOS, 13.6-inch 2560 x 1664, Apple M2 / 8 GB / 256 GB SSD, 2.7 lbs.
- In turn 8 the agent creates a ServiceNow ticket and returns the request ID to the user — ticket REQ3520696, processed by the IT Hardware Team with email updates.
- Conversation flow varies with user questions/answers, inherent model-response variability, and prompting approach (the chunk points to "Big prompt vs. small prompt" for more).
- First integration was a command-line interface (not Slack/email) so testing and evaluation could start immediately: `oc exec -it deploy/self-service-agent-request-manager -n $NAMESPACE -- python test/chat-responses-request-mgr.py --user-id alice.johnson@company.com`, with `--user-id` standing in for validated Slack/email credentials.
- Manual conversation flows bootstrapped development and the solution skeleton, but overfit the team: a single "big" prompt with a smaller model like Llama-4-Scout-17B-16E only appeared to work until automated evaluations exposed the overfitting.
- Predictable conversations were automated by storing user-turn sequences in JSON files (metadata with `authoritative_user_id` and `description`, plus a `conversation` list of user contents) under `it-self-service-agent/evaluations/conversations_config/conversations`, driven via `oc exec` by `evaluations/helpers/openshift_chat_client.py` and orchestrated by `evaluations/run_conversations.py`.

## 3. [[wiki/03-evaluating-conversations-with-deepeval|Evaluating conversations with DeepEval]]
**In one sentence:** The team evaluated non-deterministic multi-turn agent conversations with DeepEval's LLM-as-judge, using predefined metrics in stage 2 and 15 custom ConversationalGEval metrics in stage 3 plus generated conversations and a known-bad set to validate the metrics.
## Key points
- Generated conversations vary on every run even with identical user responses, so one conversation is not enough to validate and manual review misses subtle changes.
- Promptfoo was suggested in internal Slack channels but rejected as a poor fit for multi-turn testing at the time; DeepEval (open source, Apache 2, actively maintained) was chosen because it supports multi-turn conversations.
- DeepEval uses an LLM judge to score multi-step conversations against metrics: predefined metrics in stage 2, then 15 custom metrics targeting specific business requirements (eligibility verification, confirmation before ticket creation, complete laptop options).
- Each custom metric is a ConversationalGEval with a detailed rubric in `evaluation_steps` and a threshold (1.0 requires a perfect score; 0.7 allows flexibility), evaluated on `TurnParams.CONTENT` and `TurnParams.ROLE`.
- Every evaluation returns a 0–1 score plus a reason and pass/fail against the threshold; `deep_eval.py` evaluates all conversations in a directory into a pass/fail summary.
- Diverse scenarios come from DeepEval's ConversationSimulator driving the agent via `openshift_chat_client.py` (`ConversationSimulator` + `ConversationalGolden` with scenario/expected_outcome/user_description), with parallel generation partitioned by user because conversation state is per-user.
- Metrics themselves are tested against 11 known-bad conversations (e.g. `wrong_eligibility.json`, `did-not-confirm-service-now-creation.json`, `no-ticket-number.json`); the judge model must be at least as capable as the agent model (Llama-4-Scout-17B-16E missed 4–5 known-bad cases; llama-3-3-70b-instruct-w8a8 caught all but showed intermittent false positives on one metric).

## 4. [[wiki/04-the-complete-flow|The complete flow]]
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

## The argument in five moves
1. Deterministic tests fail for agents because any turn has many correct phrasings, so comprehensive evaluations are even more important to meet business goals.
2. A concrete laptop-refresh flow (routing → ServiceNow eligibility check → RAG options → REQ3520696 ticket) grounds what must be evaluated, starting with CLI manual testing that bootstraps but overfits.
3. Predictable flows are automated as JSON conversation scripts, but run-to-run variability demands LLM-as-judge scoring, so DeepEval with predefined then 15 custom ConversationalGEval metrics is adopted.
4. Coverage is widened with simulator-generated conversations and metric quality is validated against known-bad cases, requiring a judge model at least as capable as the agent model.
5. Predefined plus generated runs are unified in `evaluate.py`, run in CI nightly at increasing scale to catch intermittent failures, cost-instrumented and hosted to control spend, and distilled into ten practices reusable for other IT processes.
