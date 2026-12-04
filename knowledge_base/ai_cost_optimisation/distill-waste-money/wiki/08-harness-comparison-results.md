[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Harness comparison results
**In one sentence:** Different harnesses waste tokens in different ways — Hermes mostly via detours and Mini-SWE mostly via strict waste — with much avoidable waste traced to harness-environment connection bugs, while detailed action mix is task-dependent and repetition/runaway behavior is more stable across tasks.
## Key points
- Detailed action mix (Figure 17) is highly task-dependent, whereas broader properties such as repetition and runaway behavior appear more stable across tasks.
- On MCP-Atlas, roughly 10% of OpenHands trajectories account for 73% of all OpenHands turns, while on SWE-bench Verified long trajectories account for about 40% of its turns.
- On SWE-bench Verified, Hermes has the highest overall waste ratio but much of it comes from detours, while Mini-SWE has a lower overall waste ratio but one of the highest strict-waste ratios.
- OpenCode, Kimi Code CLI, and OpenClaw launch the shell in the incorrect Python environment on SWE-bench Verified, causing import failures and repeated retries across many trajectories.
- Kimi Code CLI exposes a timeout value that its own runtime rejects (schema allows up to 86400 s, runtime refuses >300 s), forcing the model to repeat the call with a shorter timeout.
- Harnesses that expose more tools are not necessarily more wasteful: OpenClaw exposes many more tools than the other harnesses yet exhibits only moderate waste.
- A recurring Kimi-K3 detour of writing out what it believes to be the project's original fix and later abandoning it appears at nearly the same rate across harnesses on SWE-bench Verified but is almost absent on MCP-Atlas, so it is a model-task effect rather than a harness effect.
---
## Action distribution and stable trajectory properties
**Covers:** Figure 17 and surrounding text

Figure 17 shows "Distribution of action categories across agent harnesses, shown separately for chain-of-thought (top) and visible responses and tool calls (bottom)."

| Claim | Exact wording from chunk |
|---|---|
| Concentration on MCP-Atlas | "on MCP-Atlas, roughly 10% of OpenHands trajectories account for 73% of all OpenHands turns" |
| Concentration on SWE-bench Verified | "on SWE-bench Verified, long trajectories account for about 40% of its turns" |
| Stability verdict | "the detailed action mix is highly task-dependent, whereas broader properties such as repetition and runaway behavior appear more stable across tasks" |
| Cross-benchmark tendency | "harnesses that produce more repetitive or unusually long trajectories tend to show similar tendencies across the two benchmarks" |

## Where harness-induced waste comes from
**Covers:** Section 7.2, Figure 18

Figure 18 shows "Token-waste ratio across agent harnesses, decomposed into strict waste and detours on SWE-bench Verified and MCP-Atlas."

| Claim | Exact wording from chunk |
|---|---|
| Hermes pattern | "Hermes has the highest overall waste ratio, but much of this waste comes from detours" |
| Mini-SWE pattern | "Mini-SWE has a lower overall waste ratio, but it has one of the highest strict-waste ratios" |
| Warning | "looking only at total waste can obscure why a harness is wasteful" |

## Two exemplar sources of harness-induced waste
**Covers:** Figure 19

Figure 19 highlights "Two exemplar sources of harness-induced waste."

| Source | Harness setting | Failure | Agent recovery |
|---|---|---|---|
| Wrong Python environment | "the shell starts with the base Python, not the repository's" | "the first check cannot even import the dependencies" / "ModuleNotFoundError: numpy" | "finds the testbed Python and reruns the check" / "switch to testbed Python" |
| Timeout mismatch | "the Shell tool's schema allows timeouts to 86400 s" | "the runtime refuses >300 s; the turn is lost" / "timeout=600 → rejected" | "reissues the command with a shorter timeout" / "timeout=300 · retry" |

Verbatim summary from chunk:

> "One clear source is that OpenCode, Kimi Code CLI, and OpenClaw launch the shell in an incorrect Python environment on SWE-bench Verified, causing import failures and repeated retries across many trajectories. Kimi Code CLI exposes a timeout value that its own runtime rejects, forcing the model to repeat the call."

> "These examples show that harness-induced waste often comes from how the harness connects the model to the environment and structures the interaction, rather than from the model selecting the wrong type of work."

## What does not explain waste
**Covers:** Figure 20a–20b and surrounding text

Figure 20 shows "Diagnostics of harness-related token waste across complementary aspects of harness design and agent execution": "(a) Tool count versus overall waste ratio" and "(b) Recurring original-fix detour across harnesses and tasks."

| Claim | Exact wording from chunk |
|---|---|
| Tool count | "harnesses that expose more tools are not necessarily more wasteful. OpenClaw exposes many more tools than the other harnesses, yet exhibits only moderate waste." |
| Model-task detour | "on SWE-bench Verified, there is a recurring detour in which Kimi-K3 writes out what it believes to be the project's original fix and later abandons it. This pattern appears at nearly the same rate across harnesses, but is almost absent on MCP-Atlas." |
| Interpretation | "Since this pattern persists when the harness changes but largely disappears when the task changes, it is better characterized as a model-task effect than as a harness effect. Such waste may be difficult to eliminate through harness design alone." |

Note: numeric axis labels inside the Figure 20 rendering in this chunk are garbled in extraction, so no per-harness tool-count or detour-percentage numbers are quoted here.
