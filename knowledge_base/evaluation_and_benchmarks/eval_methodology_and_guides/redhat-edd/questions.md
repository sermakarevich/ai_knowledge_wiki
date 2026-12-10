---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Eval-driven development: Build and evaluate reliable AI agents | Red Hat DeveloperRed Hat

### Q1. Why do deterministic test frameworks fail for agentic systems, and what is the team's 8-stage evaluations journey and current stage?

> [!tip]- Answer
> Deterministic checks fail because any turn has many correct phrasings, so exact-string matching rejects valid responses like different wordings of eligibility. The team follows an 8-stage journey from manual testing with predefined conversations through basic metrics, use-case-specific metrics, multi-type coverage, CI/CD integration, cost-awareness, OpenTelemetry plus user feedback, to continuous monitoring. They report being at stage 6 with cost instrumentation for running evaluations. See [[wiki/01-navigation|Navigation]].

### Q2. What happens in the example laptop-refresh conversation, and which system provides each key piece of data?

> [!tip]- Answer
> A routing agent directs the user to the laptop-refresh specialist, who looks up the laptop record, lists region-specific options, and creates a ticket after explicit confirmation. Turn 2 pulls identity-linked laptop data from ServiceNow, turn 4 lists options from a region-keyed RAG knowledge base, and turn 8 creates a ServiceNow ticket and returns its ID. The walkthrough ends with ticket REQ3520696 handled by the IT Hardware Team with email updates. See [[wiki/02-an-example-conversation|An example conversation]].

### Q3. Why did the team start with a CLI plus JSON conversation scripts, and what overfitting lesson did manual testing teach?

> [!tip]- Answer
> The first integration was a CLI invoked with `oc exec` and a `--user-id` flag standing in for validated Slack or email identity, chosen so testing and evaluation could start immediately. Predictable flows were then automated as JSON files with metadata and user-turn sequences under `evaluations/conversations_config/conversations`, driven by `openshift_chat_client.py` and `run_conversations.py`. Manual flows bootstrapped the skeleton but overfit the team to a single big prompt on Llama-4-Scout-17B-16E that only looked good until automated evaluations exposed it. See [[wiki/02-an-example-conversation|An example conversation]].

### Q4. How is a custom DeepEval ConversationalGEval metric defined and what does its result look like?

> [!tip]- Answer
> Each of the 15 custom metrics targets one business requirement with a detailed `evaluation_steps` rubric, a threshold such as 1.0 for a perfect score or 0.7 for flexibility, `TurnParams.CONTENT` and `ROLE` params, and a `chatbot_role` describing the IT Support Agent duties including explicit confirmation before ticket creation. DeepEval's LLM judge then returns a 0–1 score with a reason and pass or fail against the threshold, aggregated by `deep_eval.py` over a directory of conversations. Metrics must balance catching real failures while allowing acceptable phrasing variability. See [[wiki/03-evaluating-conversations-with-deepeval|Evaluating conversations with DeepEval]].

### Q5. How do generated conversations and known-bad conversations validate coverage and metric quality, and what judge-model rule resulted?

> [!tip]- Answer
> Diverse scenarios come from DeepEval's ConversationSimulator driving the agent through the same chat client with `ConversationalGolden` scenario and expected-outcome inputs, parallelized by partitioning users since conversation state is per-user. Metric quality is tested against 11 known-bad fixtures such as wrong eligibility, missing confirmation, and missing ticket number, with a triage loop of checking the conversation, checking metric strictness, fixing agent or metric, and revalidating. The resulting rule is that the judge model must be at least as capable as the agent model, since Llama-4-Scout-17B-16E missed several known-bad cases while the larger judge caught them. See [[wiki/03-evaluating-conversations-with-deepeval|Evaluating conversations with DeepEval]].

### Q6. What does the complete `evaluate.py` flow plus CI and cost instrumentation look like, and why are large soak runs needed?

> [!tip]- Answer
> The single `evaluate.py` harness generates conversations, runs predefined ones, evaluates all results, and produces a summary with DeepEval explanations for failures, used in GitHub CI for PR reviews and nightly runs. The team runs 20 conversations nightly across models and prompting approaches and scales to 100 or more for riskier changes, because runs of 100–200 with no failures were still followed by nightly runs finding intermittent issues under different load. A sample of predefined plus 20 generated conversations used 1.6M input and 64K output tokens costing about $0.64 at frontier rates, so both agent and judge use a hosted `llama-3-3-70b-instruct-w8a8` model to control spend. See [[wiki/04-the-complete-flow|The complete flow]].

### Q7. A new team wants to reuse this framework for access requests with limited budget — what evaluation setup would you recommend and why?

> [!tip]- Answer
> I would recommend starting CLI-first with JSON predefined flows, a small set of critical custom metrics with known-bad fixtures, and CI nightly runs on a hosted capable judge model before adding simulator volume. This prioritizes the highest-risk business rules first while validating metric quality and containing token spend, matching the article's good-enough-early and test-your-tests practices. Only after baselines are stable would I expand generated-conversation volume and OpenTelemetry context toward continuous monitoring. See [[wiki/04-the-complete-flow|The complete flow]].
