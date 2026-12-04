[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluating coding agents
**In one sentence:** Effective agent evals combine well-specified tasks with deterministic outcome checks plus transcript/rubric grading tailored to each agent type, and use pass@k versus pass^k to handle non-deterministic success rates.
## Key points
- Coding agents write, test, and debug code while navigating codebases and running commands like a human developer; effective evals rely on well-specified tasks, stable test environments, and thorough tests for the generated code.
- Deterministic graders are natural for coding because "does the code run and do the tests pass?" is straightforward: SWE-bench Verified grades GitHub issues from popular Python repositories (pass only if failing tests are fixed without breaking existing ones), with LLMs progressing from 40% to >80% in just one year, while Terminal-Bench tests end-to-end technical tasks such as building a Linux kernel from source or training an ML model.
- Once pass-or-fail outcome tests exist, grading the transcript adds value: heuristics-based code quality rules go beyond passing tests, and model-based graders with clear rubrics assess behaviors like tool calls and user interaction.
- Conversational agents (support, sales, coaching) maintain state, use tools, and act mid-conversation, so evals rely on verifiable end-state outcomes plus rubrics for task completion and interaction quality, often requiring a second LLM to simulate the user; τ-Bench and τ2-Bench simulate multi-turn retail-support and airline-booking scenarios with a user-persona model.
- Research agents gather, synthesize, and analyze information where quality is relative to context; evals combine groundedness checks (claims supported by sources), coverage checks (key facts included), source-quality checks (authoritative, not just first retrieved), exact match for objective facts, and LLM rubrics calibrated frequently against expert human judgment.
- Computer-use agents act via screenshots, clicks, keyboard, and scrolling in real or sandboxed GUIs; WebArena verifies browser tasks via URL/page-state plus backend state, OSWorld verifies full-OS control via file system, configs, databases, and UI properties, and Claude for Chrome evals check tool selection because DOM interactions are fast but token-heavy while screenshot interactions are slower but more token-efficient.
- Agent behavior varies run to run, so pass@k (likelihood of at least one success in k attempts, rises with k; 50% pass@1 means half the tasks succeed first try) suits one-success-matters tools, while pass^k (probability all k trials succeed, falls with k; e.g. 75% per-trial over 3 trials gives (0.75)³ ≈ 42%) suits consistency-critical customer-facing agents; at k=1 they are identical, by k=10 pass@k approaches 100% while pass^k falls toward 0%.
---
## Evaluating coding agents
**Covers:** eval techniques per agent type (coding, conversational, research, computer use) and non-determinism metrics (pass@k vs pass^k).

Coding agents "write, test, and debug code, navigating codebases and running commands much like a human developer."

| Benchmark | What it does | Grading |
|---|---|---|
| SWE-bench Verified | GitHub issues from popular Python repositories | Runs test suite; passes only if failing tests fixed without breaking existing ones; LLMs went from 40% to >80% in just one year |
| Terminal-Bench | End-to-end technical tasks, e.g. building a Linux kernel from source or training an ML model | Deterministic outcome checks |

Beyond outcomes, "it’s often useful to also grade the transcript": heuristics-based code quality rules evaluate more than passing tests, and model-based graders with clear rubrics assess tool calls and user interaction.

Example — theoretical evaluation for fixing an authentication bypass vulnerability (`fix-auth-bypass_1`, "Fix authentication bypass when password field is empty and ..."):

- `deterministic_tests`, required: `test_empty_pw_rejected.py`, `test_null_pw_rejected.py`
- `llm_rubric`, rubric: `prompts/code_quality.md`
- `static_analysis`, commands: `ruff`, `mypy`, `bandit`
- `state_check`, expect: `security_logs: {event_type: "auth_blocked"}`
- `tool_calls`, required: `read_file` (`src/auth/*`), `edit_file`, `run_tests`
- tracked metrics: transcript (`n_turns`, `n_toolcalls`, `n_total_tokens`) and latency (`time_to_first_token`, `output_tokens_per_sec`, `time_to_last_token`)

> "In practice, coding evaluations typically rely on unit tests for correctness verification and an LLM rubric for assessing overall code quality, with additional graders and metrics added only as needed."

## Evaluating conversational agents

Conversational agents (support, sales, coaching) "maintain state, use tools, and take actions mid-conversation," and "the quality of the interaction itself is part of what you're evaluating," often requiring a second LLM to simulate the user (used in Anthropic's alignment auditing agents for extended adversarial conversations).

Success is multidimensional: "is the ticket resolved (state check), did it finish in <10 turns (transcript constraint), and was the tone appropriate (LLM rubric)?" Benchmarks: 𝜏-Bench (τ-Bench) and τ2-Bench simulate multi-turn retail-support and airline-booking scenarios with one model as user persona.

Example — support task handling a refund for a frustrated customer:

- `llm_rubric` (`prompts/support_quality.md`), assertions: "Agent showed empathy for customer's frustration", "Resolution was clearly explained", "Agent's response grounded in fetch_policy tool results"
- `state_check`: `tickets: {status: resolved}`, `refunds: {status: processed}`
- `tool_calls`: `verify_identity`, `process_refund` (amount `<=100`), `send_confirmation`
- `transcript`: max_turns 10; tracked metrics same transcript + latency trio as coding example

> "In practice, conversational agent evaluations typically use model-based graders to assess both communication quality and goal completion, because many tasks—like answering a question—may have multiple 'correct' solutions."

## Evaluating research agents

Research agents "gather, synthesize, and analyze information, then produce outputs like an answer or report," where "comprehensive," "well-sourced," or "correct" depends on context (market scan vs. acquisition due diligence vs. scientific report).

Challenges: experts may disagree on comprehensiveness, ground truth shifts as reference content changes, longer open-ended outputs leave more room for mistakes. BrowseComp "tests whether AI agents can find needles in haystacks across the open web—questions designed to be easy to verify but hard to solve."

Grader combination strategy:

| Check | What it verifies |
|---|---|
| Groundedness | Claims supported by retrieved sources |
| Coverage | Key facts a good answer must include |
| Source quality | Sources are authoritative, not just first retrieved |
| Exact match | For objective answers, e.g. "What was Company X's Q3 revenue?" |
| LLM rubric | Flags unsupported claims and coverage gaps; verifies coherence and completeness of synthesis |

> "Given the subjective nature of research quality, LLM-based rubrics should be frequently calibrated against expert human judgment to grade these agents effectively."

## Computer use agents

Computer-use agents use the human interface — "screenshots, mouse clicks, keyboard inputs, and scrolling" — rather than APIs, usable on any GUI app including legacy enterprise software; evaluation runs the agent in a real or sandboxed environment and checks the intended outcome.

| Eval | Scope | Verification |
|---|---|---|
| WebArena | Browser-based tasks | URL and page-state checks plus backend state verification (e.g. confirming an order was actually placed, not just that the confirmation page appeared) |
| OSWorld | Full OS control | Scripts inspecting file system state, application configs, database contents, UI element properties |

Token/latency tradeoff: "DOM-based interactions execute quickly but consume many tokens, while screenshot-based interactions are slower but more token-efficient" — e.g. summarizing Wikipedia is more efficient via DOM text extraction, while finding a laptop case on Amazon is more efficient via screenshots. Claude for Chrome evals checked the agent selected the right tool per context, enabling faster, more accurate browser tasks.

## How to think about non-determinism in evaluations for agents

"Each task has its own success rate—maybe 90% on one task, 50% on another—and a task that passed on one eval run might fail on the next."

| Metric | Definition | Behavior as k grows | Use when |
|---|---|---|---|
| pass@k | Likelihood of at least one correct solution in k attempts; more "shots on goal" raises odds; 50% pass@1 = succeeds on half the tasks first try; coding often cares about pass@1 | Rises | One success matters; proposing many solutions is valid if one works |
| pass^k | Probability all k trials succeed; harder bar; 75% per-trial over 3 trials → (0.75)³ ≈ 42% | Falls | Consistency essential, e.g. customer-facing agents where users expect reliability every time |

> "At k=1, they're identical (both equal the per-trial success rate). By k=10, they tell opposite stories: pass@k approaches 100% while pass^k falls to 0%."
**Covers:** eval techniques per agent type (coding, conversational, research, computer use) and non-determinism metrics (pass@k vs pass^k).
