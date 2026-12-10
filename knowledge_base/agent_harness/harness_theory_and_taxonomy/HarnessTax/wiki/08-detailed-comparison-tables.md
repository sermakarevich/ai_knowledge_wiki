> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Detailed Comparison Tables
**In one sentence:** This chunk fragment preserves Figure 13 / Table 24 / Figure 14 captions with Claude Code subagent counts on TB4, never-called-tool cost shares, and deferred tool loading on TB2, while the surrounding large parsed results tables are garbled in extraction and cannot be reliably read.
## Key points
- Figure 13 reports main-agent turns, model calls by role, and mean cost per run across all eight models on SWE-bench Lite and TB2 by harness, with each pair covering 90 runs.
- Table 24 defines subagents per run as counting every started subagent that makes at least one model call, including those launched by other subagents.
- On TB4 with Claude Code, GPT-5.6 Sol used subagents in 63/63 runs with 9.49 subagents per run and 62.4% subagent share of cost, while Kimi K3 used subagents in only 1/63 runs with 0.05 per run and 0.4% share.
- The 18 never-called tools take 24.4K of the 33.5K tokens of each first request, and the definition of Workflow alone accounts for 10.2% of cost, with smaller shares on TB4 because longer runs spend more on accumulated context and output.
- Codex never-called tools, mostly for subagents in namespace multi_agent_v1, collaboration with Sol, goals, and user questions, make up 1–11% of cost on SWE-bench Lite and 0.2–4% on TB4.
- TB2 is omitted from Table 26 because most TB2 session logs record which tools a run calls, not which tools each request declares, and Claude Code defers the same 16 tool definitions in all 360 TB2 runs.
- With the four Claude models other than Opus 5.5, Claude Code's first TB2 request contains 18.4–23.0K tokens compared with 32.2–33.6K on SWE-bench Lite.
---
## Figure 13 — Turns, calls, and cost by harness
**Covers:** Figure 13 caption and axis labels

> "_Figure 13._ Main-agent turns (a), model calls by role (b), and mean cost per run (c) across all eight models on SWE-bench Lite (left) and TB2 (right), by harness, formatted as in Figure 12. Each pair covers 90 runs."

Readable axis labels preserved in the chunk:

- Model calls per run: 0 25 50 75
- Turns per run: 0 25 50
- Model calls per run: 0 15 30 45
- USD per run: $0 $1
- Turns per run: 0 15 30
- Named series include Kimi K3, Claude Code, Codex, Claude Code, and Pi

## Table 24 — Claude Code subagents on TB4 by model
**Covers:** Table 24 caption, header, and all eight model rows

> "_Table 24._ Claude Code's subagents on TB4, by model. Subagents per run counts every started subagent that makes at least one model call, including those launched by other subagents."

| Model | Runs | Runs with subagents | Subagents per run | Calls per subagent (median) | Subagent calls per run | Subagent share of cost (%) | Main-agent turns per run |
|---|---|---|---|---|---|---|---|
| Fable 5 | 63 | 2 | 0.08 | 11 | 1.6 | 3.3 | 52.1 |
| Opus 5.5 | 63 | 2 | 0.10 | 24 | 2.5 | 1.8 | 115.7 |
| Opus 4.8 | 63 | 7 | 0.43 | 11 | 4.8 | 3.6 | 105.6 |
| Sonnet 4.6 | 62 | 7 | 0.19 | 9.5 | 2.3 | 1.2 | 66.7 |
| Haiku 4.5 | 63 | 2 | 0.03 | 10.5 | 0.3 | 0.3 | 63.5 |
| GPT-5.6 Sol | 63 | 63 | 9.49 | 21 | 291.3 | 62.4 | 162.1 |
| GPT-5.6 Luna | 63 | 60 | 4.27 | 38 | 247.3 | 58.3 | 143.7 |
| Kimi K3 | 63 | 1 | 0.05 | 5 | 0.2 | 0.4 | 100.3 |

## Figure 14 — Where TB4 run cost comes from
**Covers:** Figure 14 caption and axis labels

> "_Figure 14._ Where TB4 run cost comes from across all eight models (extending Figure 6, with the runs of Figure 12). Token counts are comparable within a model, not across tokenizers."

- "(a) Input tokens of the first call": 0 10K 20K 30K
- "(b) Token cost per run (USD)": $0 $10 $20
- "(c) Share of token cost per run (mean cost at right)": 0% 25% 50% 75% 100%

![TB4 run cost composition](images/source-p35-1.png)

## Never-called tools and rare declared tools
**Covers:** Never-called-tool cost paragraph

Verbatim claims:

> "TaskStop. The 18 tools it never calls take 24.4K of the 33.5K tokens of each first request, and the definition of Workflow alone accounts for 10.2% of cost."

> "The shares are smaller on TB4, because longer runs spend more on accumulated context and output (Appendix B.2.6)."

> "Codex's never-called tools are mostly for subagents (in the namespace multi_agent_v1, or collaboration with Sol), goals, and questions to the user, and their definitions make up 1–11% of its cost on SWE-bench Lite and 0.2–4% on TB4."

> "A few TB4 runs also declare tools that the table does not list, each at 0.0% of cost: 22 browser tools in one Claude Code run with Opus 5.5, 25 MCP tools (22 of them for a browser) in one Codex run with Haiku 4.5, and four MCP tools in one Codex run each with Sonnet 4.6 and Opus 5.5."

## Deferred tool loading on TB2
**Covers:** Deferred tool loading paragraph, truncated in extraction

Verbatim claims:

> "**Deferred tool loading on TB2.** TB2 is omitted from Table 26 because the session logs of most TB2 runs record which tools a run calls, not which tools each request declares."

> "Claude Code's TB2 tool set also differs from its SWE-bench Lite set under the same release."

> "With the four Claude models other than Opus 5.5, its first TB2 request contains 18.4–23.0K tokens, compared with 32.2–33.6K on SWE-bench Lite."

> "In all 360 runs, Claude Code defers the same 16 tool definitions (such as those for scheduled jobs, git worktrees, task tracking, and web access)."

The sentence after "It sends" is cut off in the chunk extraction and is not reproduced here.

## Garbled large results tables
**Covers:** Remainder of chunk body

Much of this chunk extraction consists of garbled table fragments with repeated model names Fable 5, Opus 5.5, Opus 4.8, Sonnet 4.6, Haiku 4.5, GPT-5.6 Sol, GPT-5.6 Luna, Kimi K3 and repeated numeric tokens such as 15, 14, 10, 22, 32, 51, 63, 92, 8.7¢, $1.33, 50%, 43.4K, 77%, and 11.3, plus labels "(a) Calls and cost per call", "(b) Cost shares", "(c) Main-agent input", "(d) Times sent", "Instructions and tool definitions", "Task", "Tool outputs", "Model's earlier responses", and "Generated tokens, incl. reasoning". Column order and cell alignment cannot be recovered from the extraction, so no per-pair cost or success numbers from those tables are reported on this page beyond the legible captions and passages above.
