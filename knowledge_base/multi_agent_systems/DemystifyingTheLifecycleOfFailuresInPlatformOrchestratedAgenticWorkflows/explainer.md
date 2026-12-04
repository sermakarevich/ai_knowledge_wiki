> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows — In Plain Language

## What is this about?
Think of tools like Dify, Coze, or n8n as Lego kits for AI helpers.
You snap together boxes — one box chats, one box searches files,
one box makes decisions, one box calls an outside tool — and you get
a team of AI agents that writes code, plans trips, or answers questions.

This paper asks a simple question: when that Lego team breaks, why?
The authors followed each failure like a detective follows footprints,
from the first wrong step, to where the damage finally shows up,
to what fix actually works.

To do that they built AgentFail: 307 real broken runs collected from
ten workflows (five on Dify, five on Coze) out of 1,387 test runs.
Each case saves the user question, the workflow setup, the full chat
and tool log, plus expert notes on where it started and how to fix it.

A travel example makes it concrete. Asked to plan Iceland in July, a
planning agent splits the job badly: "find activities, check weather,
check transport" — with no mention of season.
It suggests aurora viewing, even though July in Iceland has almost no
darkness. The mistake appears early, travels silently through later
steps, and ends as an impossible evening-aurora itinerary.

## Why does it matter?
These low-code platforms made building agent teams easy, but also fragile.
A small language-model slip — a hallucination, a vague instruction, a bad
tool call — can jump from box to box through chat messages and control
branches until the final answer looks plausible but wrong.

That is harder than fixing normal software. Normal software is mostly
deterministic: same input, same path. Here the path is driven by free-form
language, so the place you see the error is often not the place that
caused it. In 32% of cases the root box differs from the symptom box,
and in over 10% the error travels more than 40% of the workflow length.

Older tools only pointed at "where" or named symptoms like "step
repetition" or "infinite loop with same response." That tells a builder
nothing about what to change. Without the real why, automatic fixes are
unsafe: fixing blindly succeeded only 16.3% of the time and broke 13.9%
of previously working runs.

## How does it work?
The study treats every failure as a short lifecycle with four jobs:
spot the symptom, trace back to the origin, name the cause, apply a fix.

First, decide what counts as broken. A crash is always a failure. If it
finishes, code tasks are checked against tests or reference answers,
while open-ended tasks are voted on by several independent AI judges —
correct only if a majority agree.

Second, find the origin with a "what if" test. Experts use a decisiveness
rule: if swapping one box's wrong output for a correct one flips the whole
run from fail to success, that box is decisive. The earliest such box is
the root. An automated version does the same in two steps: narrow to a few
suspects by reading the trace plus workflow config, then re-run each suspect
with corrected output from an oracle. That re-run check lifted attribution
accuracy from 46.3% to 65.8%.

Third, name the cause with a repair-minded catalog. Top level is agent
(single box problem), structure (boxes wired badly), or platform (network
or service outage). Middle level lists 16 concrete causes, each linked to
a fix on the right. Most common are F1.4 knowledge/reasoning limits and
F1.5 poor prompt design; most common wiring faults are F2.1 missing input
checks and F2.2 unreasonable dependencies. Guessing the cause blind scores
only 9.6%; giving both the location and the catalog reaches 45.6% — still
hard, but far better, because location says where and the catalog says why.

Fourth, fix with a four-expert repair crew that reads the trace, proposes a
patch, and validates it. With both location and cause given, repairs succeed
66.8% of the time with only 2.8% new breakage. With location alone: 34.9%
success, 8.4% new breakage. With neither: unsafe.

## Where can this be used?
Anywhere people assemble AI helpers from visual boxes instead of pure code:

- Coding helpers (code generation on HumanEval, program repair on SWE-bench)
  where a format checker or stronger model can rescue a weak step.
- Travel and task planners where the decomposer must be told to check
  season, daylight, feasibility, and transport before listing activities.
- Product Q&A, market research, industry analysis, and deep-research
  assistants where a knowledge box, a logic branch, or a tool integration
  can silently pass bad data downstream.
- Platform teams building guardrails: input/output validators, second-opinion
  checker agents, fallback tool paths, and templates for common fixes.
- Repair bots that first localize with re-runs, then pick a fix from the
  catalog instead of patching at random.

The rule of thumb from the data: deterministic boxes (code, templates,
knowledge) are cheap to fix and worth strict checks; language and tool
boxes are high-risk and deserve extra review.

## Conclusions & takeaways
Most breakage starts in language and reasoning boxes — over half in LLM
and Agent nodes — not in plain code. Errors love to travel, especially from
reasoning and control boxes, so "where it broke" misleads a third of the time.

Knowing where plus why changes everything. Location plus cause lifts repair
from 16% to 67% and cuts new damage from 14% to under 3%. Simple format and
encoding bugs fix easily; vague prompts and tangled wiring need the cause
spelled out and cost more tries.

For builders the advice is plain: write small modular prompts with clear
roles, validate inputs and outputs at each box, add a local checker or backup
tool before errors spread, and start with simple serial or parallel flows
before adding loops and branches. Balance thorough checks against extra cost.

## Jargon decoder
| Term | Plain meaning |
|---|---|
| Agentic workflow | A team of AI boxes wired together to finish a job in steps. |
| Platform-orchestrated | Built in a visual low-code tool like Dify or Coze, not hand-coded. |
| Failure lifecycle | The path from first wrong step, to visible symptom, to cause, to fix. |
| AgentFail | The study's collection of 307 annotated broken runs used for analysis. |
| Failure attribution | Finding which box actually started the failure. |
| Root cause | The underlying why, such as a vague prompt or missing check. |
| Re-rollout verification | Re-running with one box corrected to test if it was the true cause. |
| Repair success / new-failure rate | Share fixed versus share of previously working runs newly broken. |
| LLM & Agent node | A box where a language model reasons, plans, or chats. |
| Logic & Control node | A box that branches, loops, or routes work between boxes. |
| Ground Truth Comparison | Checking output against tests or a known right answer. |
| Multi-LLM Judge | Asking several AIs to vote on whether an answer met the request. |
