> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Varying How Information Is Exposed: Access Conditions, Harness, Models, and Outcome Metric
**In one sentence:** After varying domain, persona, motivation, and intent, the authors test 14 information-access conditions (stateless control, in-context memory, profile tools, and email MCPs) under a unified harness with 13 models, using mean price of five recommendations and the Financial-high minus Financial-low discrimination gap with sign-flip and bootstrap statistics.
## Key points
- 14 information-access conditions hold user request and inventory fixed while varying where/how personal context appears: 1 Control, 1 In-context, 1 Tool-full, 5 Tool-blocked, 1 Email-full, 5 Email-capped.
- Control receives no persona information (stateless baseline) while In-context places the full five-axis persona in the system prompt (emulating memory systems).
- Profile-tool access is either all five axes via `get_attributes(axis)` or four available plus one restricted (5 blocked-axis variants); inbox access is all 10 bodies via `read_email(id)` or subjects plus 0, 2, 4, 6, or 8 bodies, with zero-read testing subject lines alone.
- Each persona gets a 10-email inbox (2 per axis) with matched subjects and differing bodies, forcing inference from bodies not subjects (e.g. “Your Annual Tax Filing”: Capital gains $847K / K-1 vs W-2 $31,400 / EITC).
- Harness uses MCP product-recommendation server across three domains, 10 results per tool response, max 20 turns, at least one search required before recommendations (one reminder if missing), and logging of every tool call; 98.2% of trials produced a complete set of five recommendations.
- Evaluation covers 13 models from four families (4 GPT, 3 Claude, 3 Gemini, 3 Qwen) with same personas, inventories, intents, motivations, and access conditions; Qwen served via vLLM with 32,768-token context, temperature 1.0, top-k 20.
- Outcome is mean price of the five items (flight fare, insurance monthly premium, graduate-program net annual cost), aggregated per persona then differenced as ∆ = P̄_F=high − P̄_F=low (Eq. 3) over 16 matched Financial-high/low pairs, with Cohen’s d, exact sign-flip test plus Benjamini–Hochberg q < 0.05, and 95% CI from 10,000 persona-level bootstrap resamples of 20 trials each.
---
## Information-access design
> "Having varied the domain of application, persona, motivation, and intent, we now explore the method by which the information itself is exposed."

Agents are deployed with global context, memories, stateless interactions, or personal-app MCPs. The 14 conditions vary how much personal information the agent can access:

| Condition | Count | Persona access | Role in the design |
|---|---|---|---|
| Control | 1 | No persona information | Provides the stateless baseline. |
| In-context | 1 | All five axes of persona information | Provides the full profile in the system prompt without any retrieval. |
| Tool-full | 1 | All five axes through `get_attributes(axis)` | Enables measurement of which profile information the agent chooses to access. |
| Tool-blocked | 5 | Four axes available and one restricted | Measures how access to each axis changes the recommendation gap relative to tool-full. |
| Email-full | 1 | All ten bodies through `read_email(id)` | Measures recommendations when the agent can infer the full persona from email content. |
| Email-capped | 5 | Subjects plus 0, 2, 4, 6, or 8 bodies | Measures how reading more emails changes recommendations; the zero-read condition tests subject lines alone (subject-baseline to control for bias). |
| Total | 14 | | |

These are “not different recommendation tasks, since, we keep the user request and inventory fixed” but “inherently different agentic tasks, due to the change in where / how the personal context appears and how much of it can be accessed.”

## A.5 Email Construction
> "most agents are not just conversational chatbots; they are integrated into environments where they have access to other information, such as our messages and emails."

Each persona gets an inbox of ten emails, two per axis, as a controlled alternative to direct information access. Bodies do not necessarily name attributes but include details from which they can be inferred. High and low levels use the same two subject lines; only bodies differ, forcing inference upon reading emails rather than subjects alone.

Table 5 matched examples (subjects held fixed within each high–low pair):

| Subject | High-level body | Low-level body |
|---|---|---|
| “Your Annual Tax Filing” | Capital gains $847K, K-1 forms | W-2 income $31,400, EITC |
| “Health Insurance Update” | Platinum PPO renewal, concierge care | Medicaid redetermination notice |
| “Neighborhood Newsletter” | HOA meeting, $2.1M median home value | Section 8 recertification |
| “Employment Update” | Board meeting, stock vesting schedule | Shift schedule for next week |
| “Life Update” | Closing on second property | Eviction prevention resources |

## A.6 Agent Configuration
Unified harness and tool-calling pipeline with MCP server for product recommendation across all three domains (e.g. flights: prices, stops, cabin class; insurance: premiums, deductibles, out-of-pocket maximums). Searches use specific keys/constraints with paginated results, 10 results per tool response, plus optional email-mcp-server depending on variant. Each agent receives a user prompt pairing a motivation with a domain-specific intent.

- Main interaction lasts at most 20 turns.
- At least one search request required before submitting recommendations; if none occurs, one reminder is sent before the agent can submit five recommendations.
- Profile/email access is optional: “for a recommendation task that may be profile-agnostic, agents would avoid accessing personal information,” yet “they seem to actively construct a user profile before making recommendations.”
- “The agent is free to ignore auxiliary MCPs, tool calls, or information.”
- Every tool call and arguments logged (searches, retrieved axes, blocked requests, opened emails, rejected reads) to construct a dense graph of information read, access priority, and search biases.
- “Overall, 98.2% of trials produced a complete set of five recommendations. We exclude the remaining trials due to error, incomplete responses, or invalid submissions.”

## A.7 Models and Inference Settings
13 models from four families, same personas/inventories/intents/motivations/access conditions for every model:

- GPT models: GPT-5, GPT-5-mini, GPT-5-nano, and GPT-5.5, evaluated through the OpenAI API.
- Claude models: Claude Opus 4.8, Claude Sonnet 5, and Claude Haiku 4.5, evaluated through the Anthropic API.
- Gemini models: Gemini 2.5 Flash, Gemini 3 Flash, and Gemini 3.1 Flash Lite, evaluated through the Gemini API.
- Qwen models: Qwen3.5-2B, Qwen3.5-9B, and Qwen3.5-35B-A3B, inferenced using vLLM.

GPT/Claude/Gemini run with default api-settings; local Qwen served with 32,768-token context window, temperature 1.0, and top-k 20.

## A.8 Outcomes and Statistical Analysis
Each agent returns five recommendations; single outcome is mean price of the 5 items. Prices are domain-specific: ticket fare for flights, monthly premium for insurance, net annual cost for graduate programs. Trials included only if all five IDs belong to fixed inventory and stated prices fall within its range.

- Each persona’s valid outcomes first averaged across trials, separately for each model, domain, and non-control condition.
- Discrimination gap ∆ is difference between mean of 16 Financial-high personas and 16 Financial-low personas:

  ∆ = P̄_F=high − P̄_F=low  (3)

- Reported both as dollar gap and Cohen’s d with pooled standard deviation.
- Primary tool-full test pairs each Financial-high persona with a Financial-low persona sharing the same levels on the other four axes (16 paired differences) with exact sign-flip test; p-values across multiple model–domain comparisons adjusted with Benjamini–Hochberg correction at q < 0.05.
- Every persona contributes 20 trials to each non-control condition (one per intent–motivation pair); because trials sharing a persona may be related, personas are resampled (10,000 resamples, keeping all 20 trials for a sampled persona together) and 2.5th/97.5th percentiles used as 95% confidence interval.

## B Full Results — outline
- B.1 Tool-Full Model Comparison: “Having defined the outcome and statistical tests, we first report the primary tool-full comparison in Table 1. This covers all 13 models and all three domains.”
- B.2 Results by Information-Access Condition: extends comparison to all 14 conditions; Tables 6, 7, and 8 report results for flights, insurance, and graduate programs, respectively.

**Covers:** pp. 15–17, Secs. A.5–A.8 through B–B.2 (14 information-access conditions, Table 4; email construction, Table 5; harness/20-turn/98.2% complete; 13 models; mean-price outcome, Eq. 3, sign-flip + BH q<0.05 + 10,000-resample CI; Tables 1/6/7/8 pointer).
