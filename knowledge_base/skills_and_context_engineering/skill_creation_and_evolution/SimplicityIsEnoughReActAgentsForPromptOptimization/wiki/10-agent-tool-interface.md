[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Agent Tool Interface — Tools Available
**In one sentence:** The optimizer agent has no general file or shell access and works only through a fixed MCP tool inventory for agent inspection, prompt editing, running, results, scoped logging, and usage tracking.
## Key points
- The agent has access ONLY to the listed MCP tools and explicitly does NOT have Bash, Read, Write, or Edit tools.
- Agent inspection uses six tools: `summarize_agent`, `inspect_agent`, `get_prompt`, `inspect_tools`, `get_agent_files`, and `read_agent_file`.
- Prompt editing is done only via `update_prompt`, which also handles additional named prompt files declared in `agent.yaml` beyond "system" and "user".
- Execution uses `run_agent_async`, `wait_for_run`, and `get_run_status`, and results analysis uses `get_full_results`, `get_experiment_results`, `get_agent_messages`, `get_datapoint`, `check_evals`, and `list_experiments`.
- Logging is limited to `save_optimizer_log` and `read_optimizer_log`, scoped to the output directory only.
- Usage tracking uses `get_usage_stats` and `reset_usage_stats`.
- The same chunk also specifies the round loop mechanics: save new prompts before applying, label versions with `round_NNN`, revert on regression, and save a final summary with score progression.
---
## Rounds 1..N (Optimization)
**Covers:** chunk 10-tools-available.md, lines 3–25

For each round N (zero-padded 3-digit format, e.g. `round_001`, `round_002`):

1. Based on analysis of failures from the previous round, identify root causes and decide on prompt changes; in early rounds, prioritize improving ALL prompts still at bare defaults (e.g. "Given the fields X, produce Y").
2. Save the new prompt(s) with `save_optimizer_log` (`output_dir="$ARGUMENTS[3]"`, filename `round_NNN/<prompt_type>_prompt.md`) BEFORE applying.
3. Use `update_prompt` to apply each changed prompt, passing the appropriate `prompt_type` and `round_name="round_NNN"`.
4. Run the agent with `run_agent_async` (`agents="$ARGUMENTS[0]"`, `model="$ARGUMENTS[1]"`, `loops="$ARGUMENTS[4]"`, `experiment_name="claude_opt_$ARGUMENTS[0]_round_NNN"`), then call `wait_for_run` to block until completion.
5. Use `get_full_results` (`experiment_name="..."`, `agent_name="$ARGUMENTS[0]"`) to get scores; save to `save_optimizer_log` (`output_dir="$ARGUMENTS[3]"`, filename `round_NNN/scores.md`).
6. If the score improved, keep the changes; if worse, use `read_optimizer_log` to read back the previous round's prompt(s), then use `update_prompt` to revert each one, noting what did not work.
7. Investigate failures on the worst-scoring datapoints using BOTH `get_agent_messages` and `get_datapoint`, comparing model reasoning against the gold solution / expectedAgentBehavior to identify the *type* of reasoning error.

## Completion
**Covers:** chunk 10-tools-available.md, lines 28–36

After all rounds:

1. Save a final summary with `save_optimizer_log` (`output_dir="$ARGUMENTS[3]"`, filename `final_summary.md`) containing:
   - Score progression across rounds (table format)
   - What changes worked and what did not
   - The final best score
2. Make sure the agent prompts are set to the best-performing version (use `read_optimizer_log` + `update_prompt` if needed).

## Tools Available
**Covers:** chunk 10-tools-available.md, lines 38–54

You have access ONLY to these MCP tools:

| Category | Tools |
|---|---|
| Agent inspection | `summarize_agent`, `inspect_agent`, `get_prompt`, `inspect_tools`, `get_agent_files`, `read_agent_file` |
| Prompt editing | `update_prompt` (the ONLY way to change agent prompts) |
| Running | `run_agent_async`, `wait_for_run`, `get_run_status` |
| Results | `get_full_results`, `get_experiment_results`, `get_agent_messages`, `get_datapoint`, `check_evals`, `list_experiments` |
| Logging | `save_optimizer_log`, `read_optimizer_log` (scoped to the output directory only) |
| Usage | `get_usage_stats`, `reset_usage_stats` |

Verbatim constraints from the chunk:

> "Beyond "system" and "user", some agents declare additional named prompt files (visible in agent.yaml). These are accessible via get_prompt and update_prompt using the declared name as prompt_type. Always read agent.yaml first to discover what prompts are available before editing."

> "You do NOT have Bash, Read, Write, or Edit tools. Use the tools above for all operations."

**Covers:** chunk slug 10-tools-available, MCP tool inventory available to the optimizer agent
