> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# openai/openai-agents-js — X post

## Post

Interesting read on multi-agent apps from OpenAI agents-js, a TypeScript kit, suggesting one Runner covers handoffs, tools, checks, memory.
Call -> handoff, tool, or answer.
My take: trial on TS + OpenAI, not neutral, defaults are OpenAI.
Pilot one?
https://github.com/openai/openai-agents-js

## Long version

Interesting read on multi-agent apps from OpenAI agents-js, a TypeScript kit, suggesting one Runner covers handoffs, tools, checks, memory.
Call -> handoff, tool, or answer.
My take: trial on TS + OpenAI, not neutral, defaults are OpenAI.
Core is swappable, but the facade installs the OpenAI provider and tracing, and hosted tools default there too.
Text Runner is the mature center; voice and sandbox are satellites.
Borrow the patterns even if you reimplement: approval resume, session stores, contract pinning.
Pilot one triage + tools flow, or keep your runner neutral?

## Reply

OpenAI, 2026, openai-agents-js v0.19.0

## Media

none

## Why this angle

Core idea: one TypeScript Runner loop covers handoffs, tools, checks, memory and traces; carried by "suggesting one Runner covers handoffs, tools, checks, memory".
Chose the OpenAI-gravity take over the process/API-contract angle because the verdict calls it a trial on TS + OpenAI, not a neutral standard, and the facade-default evidence (OpenAI provider + tracing installed by default) carries that in one line.
