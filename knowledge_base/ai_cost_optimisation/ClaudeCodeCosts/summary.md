# Manage costs effectively - Claude Code Docs

**Article:** [Manage costs effectively - Claude Code Docs](https://code.claude.com/docs/en/costs) — Anthropic (Claude Code Docs), 2026-10-06

## Human Readable TL;DR

Claude Code charges by the amount of text (tokens) it reads and writes, which comes to about $13 per developer per active day on average. The more text sits in a conversation, the more every new message costs, because the whole conversation is sent again each time. The page explains how to watch your spending with built-in commands and dashboards, and how to set limits for a team or company. It also lists simple habits that cut the bill: clear the conversation between unrelated tasks, use a cheaper model when the job is easy, keep instruction files short, and ask specific questions.

## TL;DR

Claude Code bills by API token consumption: about $13 per developer per active day, $150-250 per developer per month, and under $30 per active day for 90% of users. Tracking uses `/usage` (a local estimate at list price; the Console is authoritative), prompt-cache statistics (v2.1.251+), `/insights`, OpenTelemetry and admin dashboards. Spend caps depend on the setup: seat allowances and usage-credit limits on Teams/Enterprise, workspace limits on the Console, cloud budgets on Bedrock, Google Cloud's Agent Platform and Foundry. Costs scale with context size, so the biggest levers are clearing between tasks, matching the model to the job (Sonnet over Opus), trimming MCP tools and CLAUDE.md, lowering extended thinking, delegating verbose work to subagents, and writing specific prompts.

---

## Problem & Motivation

Claude Code is billed per token, and per-developer cost varies with model choice, codebase size and habits such as running several instances or automation. Teams need a way to see where spend goes, cap it, and teach developers why a long session can burn through limits far faster than their activity suggests. The page serves three audiences: individual developers watching their own usage, administrators setting budgets and rate limits for an organization, and anyone trying to cut token use. It also gives support-style guidance for the common question "why did I hit my limit?" and notes that unexpectedly high spend usually traces to long sessions that were never cleared or to Opus left as the default model.

## Main Original Ideas

1. **Context size drives cost.** Token costs scale with how much context Claude processes. The full conversation is sent with every request, and each tool use sends another request carrying the batch of tool results. Cached history is cheaper to re-read, but a one-line question in an all-day session still draws usage for the entire conversation. Prompt caching and auto-compaction help automatically; the manual habits matter most.

2. **Cost visibility in layers.** `/usage` shows a locally computed dollar estimate (relevant mainly to API users), plus attribution to skills, subagents, plugins and MCP servers, behavior flags for anything over 10% of recent usage, and a Loops table for heavy scheduled tasks. A prompt-cache line reports hit share, misses, expected rebuilds and warm/cold state. `/insights` analyzes up to 200 sessions into an HTML report. For organizations, OpenTelemetry is the one option that streams per-user token and cost metrics near real time on every setup.

3. **Spend control matches the billing setup.** Teams and Enterprise draw from a per-seat allowance (rolling five-hour and weekly windows), with optional usage credits and limits at organization, group or member level. The Console uses workspace spend limits and a Claude Code Analytics API. Cloud providers use their own billing and budgets, with OpenTelemetry, a Claude apps gateway or an LLM gateway such as LiteLLM for per-user attribution. A `modelPricing` managed setting lets reports reflect contracted rates, though it changes only what Claude Code reports, not what Anthropic charges.

4. **A catalogue of context-trimming habits.** Clear between unrelated tasks (using `/rename` and `/resume` to return), compact with custom instructions, and pick Sonnet for most work with Haiku for simple subagents. Prefer CLI tools such as `gh` or `aws` over MCP servers, disable unused servers, and move specialized instructions from CLAUDE.md into on-demand skills, keeping CLAUDE.md under 200 lines. Use hooks to filter output before Claude sees it, for example turning a 10,000-line log into the matching lines, which cuts context from tens of thousands of tokens to hundreds. Install code intelligence plugins so one "go to definition" replaces grep plus several file reads.

5. **Thinking and agents multiply tokens.** Extended thinking is billed as output tokens and can run to tens of thousands per request. It can be lowered with `/effort`, `/model` or `/config`, or `MAX_THINKING_TOKENS=8000` on fixed-budget models, but cannot be turned off on Opus 5.5, Sonnet 5.5 or Fable models. Agent teams use roughly 7x more tokens than standard sessions in plan mode, because every teammate has its own context window.

6. **An explanation of long-session cost growth.** The page lists eight causes: long context, cache misses after a break longer than the cache lifetime, scheduled tasks, cross-session messages, goal check-ins, subagents and workflows, active teammates, and compaction itself. Idle triggers each resend the full context.

## Key Findings

Average cost is about $13 per developer per active day, with $150-250 per month and under $30 per active day for 90% of users, so a small pilot is the recommended way to set a baseline. Recommended per-user rate limits shrink as teams grow, from 200k-300k tokens per minute and 5-7 requests per minute for 1-5 users down to 10k-15k TPM and 0.25-0.35 RPM for 500+ users, because fewer people use the tool at once in large organizations.

Cache lifetime is one hour on a subscription, five minutes once drawing on usage credits, and five minutes by default on an API key or cloud provider, so a break past that window means the next message reprocesses the full context. `/compact` is itself a large request when context is big, while `/clear` costs nothing. Background usage is small, typically under $0.04 per session, from conversation summarization and status-check requests. Agent team usage is roughly proportional to team size, so the docs advise Sonnet for teammates, small teams, focused spawn prompts, and shutting teammates down when finished.

Hitting a "session limit" or "weekly limit" is a seat-based window shared across all models, so switching models does not help; a model-specific "Opus limit" message can be avoided by switching families. A context or auto-compact warning is not a usage limit. Specific prompts ("add input validation to the login function in auth.ts") beat vague ones ("improve this codebase"), and plan mode, early course-correction with Escape or `/rewind`, verification targets and incremental testing prevent expensive rework.

## Suggestions & Future Directions

The page is operational guidance rather than research, so it names no future work. Its practical recommendations are to start with a pilot, check `/usage` or a status line regularly, and clear context at every task boundary. It suggests setting workspace rate limits on the auto-created "Claude Code" workspace to protect other production workloads, using `modelPricing` so reports match contracts, and adding OpenTelemetry for per-user numbers. It also advises budgeting more for a coding seat than a chat seat, since one debugging session can consume more than a day of chat. The docs warn that updates may change cost reporting, so check `claude --version`, and they point billing questions to Anthropic support through the in-product messenger.

## Authors & Institutions

Published by Anthropic as part of the official Claude Code documentation at code.claude.com. No individual authors are named. The page is continuously updated and references specific Claude Code versions (for example v2.1.211 through v2.1.271) for when features were added.
