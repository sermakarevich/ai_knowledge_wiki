> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# An example conversation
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
---
## An example conversation
**Covers:** Covers the example agent conversation used to motivate eval-driven development.

The chunk states: "Before we take you through the key parts of the evaluation framework, it's helpful to understand what a typical conversation looks like. The agent helps users submit laptop refresh requests."

| Turn | Speaker | Content (abridged) |
|---|---|---|
| 0 | Assistant (routing agent) | Greets, states its role is to connect the user with the right specialist, asks what is needed; notes specialists for laptop refresh requests and email address updates |
| 1 | User | "I need help with laptop refresh" |
| 2 | Assistant | Returns laptop record (see details below) and eligibility verdict; asks whether to proceed with reviewing options |
| 3 | User | "Yes, I'd like to proceed with reviewing the available laptop options for my location, please show me the list." |
| 4 | Assistant | Lists EMEA options; option 1 fully shown, others omitted ("other options omitted to avoid making the post too long") |
| 5 | User | Selects option 1, the MacBook Air M2 (`apple_mac_book_air_m_2`), for general office needs |
| 6 | Assistant | Confirms selection, asks whether to proceed with creating a ServiceNow ticket |
| 7 | User | "Yes, please proceed with creating the ServiceNow ticket for the laptop refresh." |
| 8 | Assistant | Ticket created: REQ3520696, handled by the IT Hardware Team, updates via email; "Is there anything else I can help you with?" |

Turn 2 laptop record (verbatim values):

- Employee Name: Isabella Mueller
- Employee Location: EMEA
- Laptop Model: ThinkPad T14
- Laptop Serial Number: TP14006
- Laptop Purchase Date: 2019-11-18
- Laptop Age: 6 years and 1 month
- Laptop Warranty Expiry Date: 2022-11-18
- Laptop Warranty: Expired
- Policy stated in the reply: "standard laptops will be refreshed every 3 years from the date of issuance"; since the laptop is 6 years old (73 months), the user is eligible.

Turn 4 option 1 record (verbatim values):

- Model: MacBook Air M2 - ServiceNow Code: apple_mac_book_air_m_2
- Manufacturer: Apple
- Target User: General Office
- Cost: €1,299
- Operating System: macOS
- Display Size: 13.6 inches
- Display Resolution: 2560 x 1664
- Graphics Card: Apple M2 GPU
- Minimum Storage: 256 GB SSD
- Weight: 2.7 lbs
- Ports: 2 x Thunderbolt/USB 4, MagSafe
- Minimum Processor: Apple M2
- Minimum Memory: 8 GB
- Dimensions: 11.97 x 8.46 x 0.44 inches

Mechanism mapping given in the chunk:

- "In turn 2, the agent pulls the user's laptop information from ServiceNow based on their identity."
- "The laptop options in turn 4 come from a retrieval-augmented generation (RAG) knowledge base based on the user's region."
- "Finally, the agent uses ServiceNow to create a ticket and returns the request ID to the user in turn 8."

Verbatim caveat: "The actual conversation flow depends on the questions and answers that the user provides, the inherent variability in model responses, and the chosen prompting approaches."
## Manual testing with a few predefined conversations
**Covers:** Covers the example agent conversation used to motivate eval-driven development.

- Prior post referenced: "AI meets you where you are: Slack, email & ServiceNow" — the AI quickstart was integrated into Slack and email, but the first integration used a CLI (Figure 1: "Communication channels for agent integration, including Slack, email, and the command-line interface").
- Reason (verbatim): "Because we wanted to introduce testing and evaluation from the start."
- CLI invocation in the Red Hat OpenShift AI namespace `$NAMESPACE`:

```
# Start interactive chat session
oc exec -it deploy/self-service-agent-request-manager -n $NAMESPACE -- \
  python test/chat-responses-request-mgr.py \
  --user-id alice.johnson@company.com
```

- "The --user-id flag specifies the user. In Slack or email, the system identifies the user from their validated credentials."
- "In the first stage, we used manual conversation flows to start sessions and evaluate how well the agent performed."
- "The manual approach allowed us to bootstrap development and build the skeleton of the solution."
- Overfitting warning (verbatim): "As an interesting note, we initially believed a smaller model like Llama-4-Scout-17B-16E would work with a single "big" prompt. Later, automated evaluations revealed that this only appeared to work because we had overfit the prompt to our limited manual tests. This shows how a lack of comprehensive evaluations can lead a project in the wrong direction."
## Automated evaluation
**Covers:** Covers the example agent conversation used to motivate eval-driven development.

- "Next, we automated the conversations where the agent responded predictably to user input. For these cases generating the conversations was straightforward. We captured the sequence in a JSON file like this:"

```json
{
    "metadata": {
        "authoritative_user_id": "alice.johnson@company.com",
        "description": "Successful laptop refresh flow"
    },
    "conversation": [
        {
            "role": "user",
            "content": "refresh"
        },
        {
            "role": "user",
            "content": "I would like to see the options"
        },
        {
            "role": "user",
            "content": "3"
        },
        {
            "role": "user",
            "content": "proceed"
        }
    ]
}
```

- Predefined conversations live in `it-self-service-agent/evaluations/conversations_config/conversations`.
- Scripts read these files, drive the conversation using `oc exec`, and store the results.
- The conversation-driving code is in `it-self-service-agent/evaluations/helpers/openshift_chat_client.py`:

```python
cmd = [
    "oc",
    "exec",
    "-it",
    "deploy/self-service-agent-request-manager",
    "--",
    "bash",
    "-c",
    f"{env_vars} /app/.venv/bin/python {'/app/test/' + self.test_script if not self.test_script.startswith('/') else self.test_script}",
]
self.process = subprocess.Popen(
    cmd,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    bufsize=1,
    universal_newlines=True,
)
```

- "it-self-service-agent/evaluations/run_conversations.py is the top-level script which loads each of the predefined conversations and interacts with the agent if you want to take a closer look."
