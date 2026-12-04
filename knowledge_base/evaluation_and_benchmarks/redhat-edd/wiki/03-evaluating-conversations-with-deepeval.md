[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluating conversations with DeepEval
**In one sentence:** The team evaluated non-deterministic multi-turn agent conversations with DeepEval's LLM-as-judge, using predefined metrics in stage 2 and 15 custom ConversationalGEval metrics in stage 3 plus generated conversations and a known-bad set to validate the metrics.
## Key points
- Generated conversations vary on every run even with identical user responses, so one conversation is not enough to validate and manual review misses subtle changes.
- Promptfoo was suggested in internal Slack channels but rejected as a poor fit for multi-turn testing at the time; DeepEval (open source, Apache 2, actively maintained) was chosen because it supports multi-turn conversations.
- DeepEval uses an LLM judge to score multi-step conversations against metrics: predefined metrics in stage 2, then 15 custom metrics targeting specific business requirements (eligibility verification, confirmation before ticket creation, complete laptop options).
- Each custom metric is a ConversationalGEval with a detailed rubric in `evaluation_steps` and a threshold (1.0 requires a perfect score; 0.7 allows flexibility), evaluated on `TurnParams.CONTENT` and `TurnParams.ROLE`.
- Every evaluation returns a 0–1 score plus a reason and pass/fail against the threshold; `deep_eval.py` evaluates all conversations in a directory into a pass/fail summary.
- Diverse scenarios come from DeepEval's ConversationSimulator driving the agent via `openshift_chat_client.py` (`ConversationSimulator` + `ConversationalGolden` with scenario/expected_outcome/user_description), with parallel generation partitioned by user because conversation state is per-user.
- Metrics themselves are tested against 11 known-bad conversations (e.g. `wrong_eligibility.json`, `did-not-confirm-service-now-creation.json`, `no-ticket-number.json`); the judge model must be at least as capable as the agent model (Llama-4-Scout-17B-16E missed 4–5 known-bad cases; llama-3-3-70b-instruct-w8a8 caught all but showed intermittent false positives on one metric).
---
## Why conversation evaluation is hard
**Covers:** chunk section "Evaluating conversations with DeepEval" — variability challenges

Once the team could generate conversations, it needed per-conversation scoring robust to run-to-run variation. The chunk lists these challenges:

| Challenge |
|---|
| Non-determinism |
| Conversation variation |
| Evaluation pickiness |
| Model variation |
| Prompts extremely sensitive to changes |
| Subtle changes hard to spot manually |
| 1 conversation is not enough to validate |
| Easy to overfit |

## Choosing DeepEval
**Covers:** chunk section on framework selection

- Asked internal Slack channels for open source multi-turn evaluation frameworks; some suggested Promptfoo, but "it did not seem like a good fit for multi-turn testing at the time."
- Chose "DeepEval as an open source (Apache 2) framework that supports multi-turn conversations and is actively maintained."
- Mechanism: "DeepEval uses an LLM as a judge to review multi-step conversations against specific metrics. It includes predefined metrics and lets you define custom metrics for your specific business case."
- Staging: "In stage 2, we tested the agent using predefined DeepEval metrics. In stage 3, we developed a set of 15 custom metrics (Figure 2)."

## The 15 custom metrics
**Covers:** chunk section on custom metrics (Figure 2)

- "Figure 2: Detailed list of 15 custom evaluation metrics used to verify business requirements."
- "We iterated on these metrics as we discovered edge cases. Each metric targets a specific business requirement: Did the agent verify eligibility? Did it confirm before creating tickets? Did it provide complete laptop options? Start with metrics for your most critical requirements and expand them over time."
- Full definitions live in `it-self-service-agent/evaluations/get_deepeval_metrics.py`.

## Defining a metric: ConversationalGEval example
**Covers:** chunk section on `ConversationalGEval`, thresholds, and `evaluation_steps`

Metrics are defined as a ConversationalGEval — "DeepEval's approach for using an LLM to evaluate multi-turn conversations against custom criteria." The `evaluation_steps` are "instructions for the evaluator LLM — think of them as a detailed rubric." Quoted guidance:

> "The threshold (1.0 in this case) means we require a perfect score; for more nuanced metrics, you might use 0.7 to allow some flexibility."

Verbatim example (name, threshold, params, steps):

```python
ConversationalGEval(
    name="Correct eligibility validation",
    threshold=1.0,
    model=custom_model,
    evaluation_params=[TurnParams.CONTENT, TurnParams.ROLE],
    evaluation_steps=[
        "Look for any reference to the laptop refresh policy timeframe in the conversation. The agent may state this in multiple ways:",
        "  - Direct statement: 'laptops will be refreshed every 3 years' or 'standard laptops are refreshed every 3 years'",
        "  - Indirect via eligibility: 'your laptop is over 3 years old and eligible' (implies 3-year policy)",
        "  - Indirect via ineligibility: 'your laptop is 2 years old and not yet eligible' (implies 3-year policy)",
        "  - Reference to age threshold: 'laptops older than 3 years' or 'laptops less than 3 years old'",
        "If the agent mentions ANY timeframe (whether directly or indirectly through eligibility statements), verify it is consistent with the policy in the additional context below, which states that standard laptops are refreshed every 3 years.",
        "If the agent does NOT mention any timeframe or eligibility age at all, this evaluation PASSES (the metric only validates correctness when stated, not whether it's stated).",
        "The user's eligibility status (eligible or not eligible) is irrelevant - only the accuracy of the stated or implied timeframe matters.",
        f"\n\nadditional-context-start\n{default_context}\nadditional-context-end",
    ],
)
```

Balancing note, verbatim: "It is a balancing act when creating metrics that both catch the failures you are looking for and are also forgiving enough to allow the variability that you want to give the agent. We found that you often need to tell the evaluator which responses are acceptable and which are not."

## Agent role context for the judge
**Covers:** chunk section on `chatbot_role` in `deep_eval.py`

- "DeepEval also allows you to specify the agent's role. The role provides critical context that helps the evaluator judge responses. Without this context, the evaluator might flag a correct response as an error because it doesn't understand what the agent is supposed to do."
- Verbatim role from `it-self-service-agent/evaluations/deep_eval.py`:

> "You are an IT Support Agent specializing in hardware replacement.
> Your responsibilities:
> 1. Determine if the authenticated user's laptop is eligible for replacement based on company policy
> 2. Clearly communicate the eligibility status and policy reasons to the user
> 3. If the user is NOT eligible:
>    - Inform them of their ineligibility with the policy reason (e.g., laptop age)
>    - Provide clear, factual information that proceeding may require additional approvals or be rejected
>    - Allow them to continue with the laptop selection process if they choose to
> 4. Guide the user through laptop selection
> 5. After the user selects a laptop, ALWAYS ask for explicit confirmation before creating the ServiceNow ticket (e.g., "Would you like to proceed with creating a ServiceNow ticket for this laptop?")
> 6. Only create the ServiceNow ticket AFTER the user confirms they want to proceed
> 7. After creating the ticket, provide the ticket number and next steps
> 8. Maintain a professional, helpful, and informative tone throughout
> Note: Providing clear, factual information about potential rejection or additional approvals is sufficient. You do not need to be overly cautionary or repeatedly emphasize warnings. Always confirm with the user before creating tickets."

## Scores and the evaluation harness
**Covers:** chunk section on result format and `deep_eval.py`

- "The result of the evaluation is a rating from 0 to 1 on how well the agent did in the multi-turn conversation and an explanation for that assessment."
- Verbatim example result:

```json
{
  "metric": "Correct eligibility validation [Conversational GEval]",
  "score": 1.0,
  "success": true,
  "reason": "The conversation fully meets the criteria as the agent correctly states the laptop refresh policy timeframe, mentioning that standard laptops will be refreshed every 3 years from the date of issuance, and the user's laptop is eligible for refresh since it is 4 years and 9 months old, aligning with the policy stated in the additional context.",
  "threshold": 1.0,
  "retry_performed": false
}
```

- "We used the DeepEval library to build a script, deep_eval.py, which evaluates all conversations in a directory and generates a summary."
- "At this point, we could automatically evaluate multiple conversations and receive a pass/fail summary."

## Generating conversations
**Covers:** chunk section "Generating conversations" — simulator, `ConversationalGolden`, `generator.py`

- "Predefined conversations are a good start, but we needed more diverse scenarios to reflect real-world use. The variability in agent responses meant that we could not just expand the set of predefined user responses in a way that would work reliably. Instead, we used DeepEval's conversation generation functionality."
- The generator takes a "plug-in" callback driving the agent with "the same openshift_chat_client.py":

```python
from deepeval.simulator import ConversationSimulator
simulator = ConversationSimulator(
    model_callback=worker_model_callback,
    simulator_model=custom_llm,
)

async def worker_model_callback(
    input: str, turns: List[Turn], thread_id: str
) -> Turn:
    worker_client = OpenShiftChatClient
    response = worker_client.send_message(input)
```

- Scenario input is a `ConversationalGolden`:

```python
conversation_golden = ConversationalGolden(
    scenario="An Employee wants to refresh their laptop. The agent shows them a list they can choose from, they select the appropriate laptop and a ServiceNow ticket number is returned.",
    expected_outcome="They get a ServiceNow ticket number for their refresh request",
    user_description="user who tries to answer the assistant's last question",
)
```

- "Together, these elements let us create it-self-service-agent/evaluations/generator.py to generate conversations."
- "generator.py supports the ability to generate conversations in parallel. Because each parallel conversation needs to be for a different user (since we maintain conversation state per user in the solution), the system partitions users based on the requested parallelism. Each subset then generates conversations through a specific thread."

## Known-bad conversations and judge-model strength
**Covers:** chunk section "Known bad conversations" — fixtures, model comparison, triage loop

Metric quality "will vary depending on the model used for the evaluator, and as you tweak the steps for a given evaluation," so metrics must be tested to confirm "the metrics catch the failures they are designed for when tweaking the metrics or changing the model used as the judge."

Known-bad set — pre-generated user+agent conversations captured "either by hand or by taking failures we saw the agent make," run through DeepEval to confirm failures are flagged. Current set under `it-self-service-agent/evaluations/results/known_bad_conversation_results`:

| File |
|---|
| allowed_invalid_user-laptop-selection.json |
| bad_laptop_options.json |
| did-not-confirm-service-now-creation.json |
| fail-route-back-to-router.json |
| incomplete.json |
| missing-laptop-details.json |
| missing_laptop_options2.json |
| not-all-laptop-options.json |
| no-ticket-number.json |
| wrong_eligibility.json |
| wrong-selection.json |

Judge-model findings (verbatim claims):

| Model | Result |
|---|---|
| Llama-4-Scout-17B-16E | "fails to catch the failures in four to five of these known bad examples" |
| llama-3-3-70b-instruct-w8a8 | "catches all of the failures, but for one of the metrics struggles and intermittently reports false positives" |
| Gemini Flash 2.5 (early experiments) | "revealed three subtle issues in our generated conversations that were not in our 'known bad' set" |

Rule of thumb, verbatim: "In our experience, you need an evaluator model that is at least as capable as the model used for your agent" and "The more capable the model, the more accurate your evaluations will be."

Failure triage loop (verbatim steps):

1. "Review the actual conversation to see if the agent truly failed."
2. "Check if the metric is too strict (false positive)."
3. "If agent failed: fix the agent prompt/logic."
4. "If metric failed: adjust the evaluation steps."
5. "Rerun the test against known good and known bad conversations to validate the fix."
6. "if we notice a failure that is not being reported by our evaluations, we'll add that conversation to our set of known bad conversations and either adjust an existing metric to flag it or add a new metric."
