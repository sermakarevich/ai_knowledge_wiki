[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Config
**In one sentence:** The config component centralizes all runtime tuning for Hephaestus in a single YAML file that defines CLI tool launch/health patterns, agent defaults, task-complexity scaling, memory scoring, and monitoring/intervention thresholds.
## Key points
- Defines two CLI tool profiles (`claude` via `claudex -c` with health pattern `Assistant:`, `codex` via `codex --interactive` with health pattern `>`), each with its own `stuck_patterns` list for failure detection (config/agent_config.yaml:1-29).
- Sets agent defaults of `default_cli_tool: "claude"`, `max_retries: 3`, `health_check_interval: 300` seconds, and `startup_timeout: 30` seconds (config/agent_config.yaml:31-36).
- Scales execution by task complexity (`simple` range 1–3, `medium` 4–6, `complex` 7–10) with `timeout_multiplier` values 1.0/2.0/3.0 and `memory_context_limit` values 10/15/20 (config/agent_config.yaml:38-53).
- Configures memory retrieval with `max_context_memories: 20`, `similarity_threshold: 0.7`, `deduplication_threshold: 0.95`, and weights `recency: 0.2`, `relevance: 0.5`, `similarity: 0.3` (config/agent_config.yaml:55-63).
- Sets a 60-second monitoring `health_check_interval` plus stuck-detection thresholds of 5 minutes with no output, 3 repeated errors, and 3 idle-prompt minutes (config/agent_config.yaml:65-71).
- Specifies a three-stage intervention ladder — `nudge` (2 attempts, 120s apart), `restart` (1 attempt, `preserve_context: true`), and `recreate` (`enhanced_prompt: true`, `include_failure_context: true`) (config/agent_config.yaml:73-84).
---
## CLI tool configurations
Excerpt (`config/agent_config.yaml:1-29`):
```yaml
cli_tools:
  claude:
    command: "claudex"
    flags: "-c"
    health_pattern: "Assistant:"
    stuck_patterns:
      - "rate limit exceeded"
      - "waiting for user input"
      - "API error"
      - "connection timeout"
  codex:
    command: "codex"
    flags: "--interactive"
    health_pattern: ">"
    stuck_patterns:
      - "error:"
      - "connection failed"
      - "timeout"
      - "invalid response"
```
| Tool | `command` | `flags` | `health_pattern` | `stuck_patterns` |
|---|---|---|---|---|
| `claude` | `claudex` | `-c` | `Assistant:` | `rate limit exceeded`, `waiting for user input`, `API error`, `connection timeout` |
| `codex` | `codex` | `--interactive` | `>` | `error:`, `connection failed`, `timeout`, `invalid response` |
## Agent defaults
Excerpt (`config/agent_config.yaml:31-36`):
```yaml
agent_defaults:
  default_cli_tool: "claude"
  max_retries: 3
  health_check_interval: 300  # seconds
  startup_timeout: 30  # seconds to wait for agent to start
```
| Parameter | Value |
|---|---|
| `default_cli_tool` | `claude` |
| `max_retries` | `3` |
| `health_check_interval` | `300` seconds |
| `startup_timeout` | `30` seconds |
## Task complexity levels
Excerpt (`config/agent_config.yaml:38-53`):
```yaml
task_complexity:
  simple:
    range: [1, 3]
    timeout_multiplier: 1.0
    memory_context_limit: 10
  medium:
    range: [4, 6]
    timeout_multiplier: 2.0
    memory_context_limit: 15
  complex:
    range: [7, 10]
    timeout_multiplier: 3.0
    memory_context_limit: 20
```
| Level | `range` | `timeout_multiplier` | `memory_context_limit` |
|---|---|---|---|
| `simple` | `[1, 3]` | `1.0` | `10` |
| `medium` | `[4, 6]` | `2.0` | `15` |
| `complex` | `[7, 10]` | `3.0` | `20` |
## Memory settings
Excerpt (`config/agent_config.yaml:55-63`):
```yaml
memory_settings:
  max_context_memories: 20
  similarity_threshold: 0.7
  deduplication_threshold: 0.95
  weights:
    recency: 0.2
    relevance: 0.5
    similarity: 0.3
```
| Parameter | Value |
|---|---|
| `max_context_memories` | `20` |
| `similarity_threshold` | `0.7` |
| `deduplication_threshold` | `0.95` |
| `weights.recency` | `0.2` |
| `weights.relevance` | `0.5` |
| `weights.similarity` | `0.3` |
## Monitoring thresholds
Excerpt (`config/agent_config.yaml:65-84`):
```yaml
monitoring:
  health_check_interval: 60  # seconds
  stuck_detection:
    no_output_minutes: 5
    repeated_error_count: 3
    idle_prompt_minutes: 3
  intervention_strategies:
    nudge:
      max_attempts: 2
      wait_between_attempts: 120  # seconds
    restart:
      max_attempts: 1
      preserve_context: true
    recreate:
      enhanced_prompt: true
      include_failure_context: true
```
| Parameter | Value |
|---|---|
| `health_check_interval` | `60` seconds |
| `stuck_detection.no_output_minutes` | `5` |
| `stuck_detection.repeated_error_count` | `3` |
| `stuck_detection.idle_prompt_minutes` | `3` |
| `intervention_strategies.nudge.max_attempts` | `2` |
| `intervention_strategies.nudge.wait_between_attempts` | `120` seconds |
| `intervention_strategies.restart.max_attempts` | `1` |
| `intervention_strategies.restart.preserve_context` | `true` |
| `intervention_strategies.recreate.enhanced_prompt` | `true` |
| `intervention_strategies.recreate.include_failure_context` | `true` |
**Covers:** `config/agent_config.yaml`
