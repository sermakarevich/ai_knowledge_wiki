[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Optimization Rounds Loop (Rounds 1..N)
**In one sentence:** Each optimization round follows a fixed six-step loop — diagnose failures, save new prompts before applying, apply them with `update_prompt`, re-run the agent and wait, log scores, and keep improvements or revert regressions.
## Key points
- Each round uses a zero-padded 3-digit name such as `round_001` or `round_002`, passed as `round_name` when applying prompts.
- Every round starts from failure analysis: find root causes from the previous round and decide which prompt changes to make.
- In early rounds, first fix all prompts still at bare defaults (for example `"Given the fields X, produce Y"`), because they almost always gain from task-specific instructions.
- New prompts must be saved with `save_optimizer_log` to `round_NNN/<prompt_type>_prompt.md` BEFORE they are applied with `update_prompt`.
- Each round re-runs the agent with `run_agent_async` plus `wait_for_run`, then saves results to `round_NNN/scores.md`.
- The accept-or-revert rule is simple: keep changes when the score improved, and revert to the previous round's prompts (read back with `read_optimizer_log`) when the score got worse, noting what did not work.
- After all rounds, save `final_summary.md` with a score-progression table, what worked and what did not, and the final best score, and reset agent prompts to the best-performing version.
---
## Rounds 1..N (Optimization)
**Covers:** chunk section "Rounds 1..N (Optimization)", steps 1–6

For each round N, the loop is:

1. "Based on your analysis of failures from the previous round, identify root causes and decide on prompt changes."
2. "In early rounds, prioritize improving ALL prompts that are still at their bare defaults (e.g., "Given the fields X, produce Y") - these are unoptimized and almost always benefit from task-specific instructions."
3. Save the new prompt(s) with `save_optimizer_log` (`output_dir="$ARGUMENTS[3]"`, `filename="round_NNN/<prompt_type>_prompt.md"`) BEFORE applying.
4. Apply each changed prompt with `update_prompt`, passing the right `prompt_type` and `round_name="round_NNN"`.
5. Run the agent with `run_agent_async` (`agents="$ARGUMENTS[0]"`, `model="$ARGUMENTS[1]"`, `loops="$ARGUMENTS[4]"`, `experiment_name="claude_opt_$ARGUMENTS[0]_round_NNN"`), then call `wait_for_run` to block until completion.
6. Save scores with `save_optimizer_log` (`output_dir="$ARGUMENTS[3]"`, `filename="round_NNN/scores.md"`).
7. "If the score improved, keep the changes. If the score got worse, use `read_optimizer_log` to read back the previous round's prompt(s), then use `update_prompt` to revert each one. Note what did not work."

## Completion
**Covers:** chunk section "Completion", steps 1–2

After all rounds:

1. Save a final summary with `save_optimizer_log` (`output_dir="$ARGUMENTS[3]"`, `filename="final_summary.md"`) containing:
   - "Score progression across rounds (table format)"
   - "What changes worked and what did not"
   - "The final best score"
2. "Make sure the agent prompts are set to the best-performing version (use `read_optimizer_log` + `update_prompt` if needed)."

## Tools Available (as listed in this chunk)
**Covers:** chunk section "Tools Available"

The chunk lists ONLY these MCP tools:

| Group | Tools |
|---|---|
| Agent inspection | `summarize_agent`, `inspect_agent`, `get_prompt`, `inspect_tools`, `get_agent_files`, `read_agent_file` |
| Prompt editing | `update_prompt` (the ONLY way to change agent prompts) |
| Running | `run_agent_async`, `wait_for_run`, `get_run_status` |
| Logging | `save_optimizer_log`, `read_optimizer_log` (scoped to the output directory only) |
| Usage | `get_usage_stats`, `reset_usage_stats` |

Constraint quotes from the chunk:

- "Beyond "system" and "user", some agents declare additional named prompt files (visible in `agent.yaml`). These are accessible via `get_prompt` and `update_prompt` using the declared name as `prompt_type`. Always read `agent.yaml` first to discover what prompts are available before editing."
- "You do NOT have Bash, Read, Write, or Edit tools. Use the tools above for all operations."
