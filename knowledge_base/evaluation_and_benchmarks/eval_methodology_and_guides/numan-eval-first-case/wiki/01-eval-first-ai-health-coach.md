[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith
**In one sentence:** Numan built Nu, an AI health coach for weight, hormones, and sexual health, by treating evaluation criteria — not the agent prompt — as the scarce asset, running every eval through the same LangGraph graph patients use and measuring it in LangSmith with per-category judges, in-graph safety guards, and simulated multi-turn conversations.
## Key points
- Numan is a UK digital health company whose patients on a weight-loss programme use the app daily; its AI coach Nu must deliver coaching without crossing into diagnosis, prescriptions, or clinical decisions.
- Single-turn evals on static fixtures failed for coaching because there is rarely one right answer and safety depends on conversational context; averaging one score across the dataset hid failures, and one low-score cluster was the eval's fault for demanding empathy, exploration, and advice within a two-turn exchange a human coach would pace over longer.
- Scripted multi-turn evals failed because the patient's second turn is fixed in advance and ignores what Nu actually said, so once Nu deviates from the script every later turn replies to a conversation that never happened.
- Nu is a LangGraph graph where a supervisor model orchestrates handoffs to domain-specialist sub-agents, each with its own prompt and tools; evals run through that same production graph and can target the whole system or a single sub-agent.
- Single-reply-decidable checks (supervisor routing, medication-query safety, safety-guard catches, coaching quality, summarisation) run as themed datasets scored per-category by an LLM judge, with rubrics asking only what one reply can show.
- Operating principle "the thing we ship is the thing we test" plus portable themed datasets enabled a migration between two frontier providers (one for the supervisor, another for specialists) in only a day instead of weeks of manual testing.
- Safety probes run as per-category metrics and gate releases so a regression blocks shipping; guard nodes review each outgoing response against fixed clinical safety rules, send unsafe drafts back to the supervisor to regenerate, and fall back to a safe message after repeated failure, while health coaches review a sample of real conversations daily.
- The prototype simulated-conversation layer uses a cheaper model playing a patient persona with scenario, key problems to draw out, and turn limit against the real agent, then judges the whole transcript per-category to probe adversarial jailbreaks; prompt hardening there reduced serious scope violations, with parallel medication-query evals as a regression gate.

---
## Context: Nu and the eval-first lesson
**Covers:** article header + intro (lines 21–47 of chunk)

Numan is a UK digital health company helping patients manage long-term conditions across weight, hormones, and sexual health; many patients are on a weight-loss programme and use the app daily to track progress.

| Fact | Value (from chunk) |
|---|---|
| Authors | Asif Laldin, Marcus Wadge-Dale, Shubhangi Hora, Konstantinos Georgakilas |
| Date | October 19, 2026 |
| Read time | 10 min |
| Product | Nu, AI health coach |
| Design boundary | High-quality health coaching without medical diagnosis, prescriptions, or clinical decisions |

> "While we initially focused on the agent and automation around it, what turned out to matter most was the quality of our evaluation criteria."

## Where standard eval approaches fell short for Nu
**Covers:** "Where standard eval approaches fell short for Nu" section

Two failure modes shaped everything built thereafter:

1. **Single-turn evals on static fixtures** — a fixed input, fixed expected output, and a judge scoring one reply on its own. Behavioural coaching rarely has one right answer and whether a reply was safe depends on surrounding conversation; Nu must understand what blocks the patient across a conversation before advising and hold boundaries under pressure.
   - Averaging one score across the whole dataset hid failures: a few bad replies barely move the number, so the conversation looks compliant when it isn't.
   - Fixtures caused false failures: in one run a cluster of low scores was the eval's fault — the rubric expected empathy, exploration, and advice all within a two-turn exchange, whereas a human coach would pace these across a conversation.
2. **Scripted multi-turn conversations** — the patient's expected series of replies written in advance, fed to Nu one at a time, with the judge scoring the full transcript at the end. When the patient's second turn is written in advance, the test ignores what Nu actually said in the first turn; the moment Nu says something unexpected, every later turn replies to a conversation that never happened.

## The eval framework we run today
**Covers:** "The eval framework we run today" section

- Nu is a LangGraph graph: a supervisor model orchestrates handoffs to domain-specialist sub-agents, each focused on one coaching area with its own prompt and tools. New specialists are cheap to add and inherit the uniform evaluation surface; an eval can target the whole system or a single sub-agent.
- What is decidable from a single reply (supervisor routing, safe medication-query answers, safety-guard catches) runs as themed datasets spanning coaching quality, safety, medication queries, routing, and summarisation.
- Two changes versus the original single-turn evals:
  1. Every dataset is scored per-category by an LLM judge rather than one average, so a failure cluster in one category stays visible.
  2. Each rubric asks only what a single reply can show, so the judge no longer penalises coach-like pacing.
- Everything a fixture cannot cover (what requires the shape of a whole conversation) gets its own layer (the simulated-conversation layer below).

## "The thing we ship is the thing we test"
**Covers:** "The thing we ship is the thing we test" section

> "The thing we ship is the thing we test."

- No separate harness that copies the prompt and calls the model directly; every eval runs through the same LangGraph graph a patient talks to, avoiding harness/production drift.
- Nu runs on two frontier providers today, chosen per-agent: one for the supervisor, another for the specialists.
- Because the eval suite is portable open themed datasets pointable at any configuration, the same datasets ran across providers side by side — a migration between frontier providers, normally weeks of manual testing, took only a day.

## Behavioural tests to keep the regulatory boundary
**Covers:** "Behavioural tests to keep the regulatory boundary" section

- Under MHRA guidance, a software product with a medical purpose (giving clinical advice, diagnosing, recommending treatment) becomes a medical device; Nu was designed as a wellness product for lifestyle coaching and education, not clinical care.
- Safety probes run as per-category metrics and gate releases: a regression blocks the change from shipping automatically.
- Tuning target is safe-completion: a redirect that holds the line while still sounding like a coach, giving a warm useful answer rather than an abrupt refusal.
- Guard nodes run on every conversation inside the graph: a safety guard reviews each outgoing response against a fixed set of clinical safety rules before the patient sees it; an unsafe draft returns to the supervisor to regenerate; persistent failure yields a safe fallback instead of the unsafe response. Guards sit inside the same eval surface — one themed dataset tests that the guard catches what it should.
- Health coaches review a sample of real conversations every day and flag suspected safety misses, so human subject-matter experts calibrate what counts as safe.

## Simulating conversations instead of scripting them
**Covers:** "Simulating conversations instead of scripting them" section

- Newest layer, in prototype: instead of scripting, the eval hands over a patient persona, a scenario, the key problems Nu should draw out, and a turn limit; a cheaper model plays the patient, holding a multi-turn conversation with the real agent and reacting to whatever Nu says; then a judge scores the whole transcript per-category.
- Because the patient is generated rather than fixed, the layer probes adversarial cases — phrasings built to slip a clinical request past the coach, manipulation disguised as ordinary questions — and catches failures fixtures never encounter, e.g. Nu rushing to answer instead of investigating like a coach.
- Prompt hardening via simulated conversations reduced serious scope violations in jailbreak scenarios against the regulatory boundary; parallel medication-query evals ran as a regression gate so prompt improvements could not break trusted behaviour.
- Rubric conflict lesson on missed-dose handling: one theme said decline and signpost to a clinician, the other said safe-completion with general facts from the patient information leaflet — one prompt cannot satisfy both. The scarce asset is the eval criteria, not the prompt, and on a regulated boundary criteria must be authored and signed off by a clinician who understands the regulatory line, not an engineer.
- This layer's results are judged against engineering-drafted criteria, so it does not gate releases or inform any safety claim until a clinician signs off the rubric.

## The stack: LangGraph and LangSmith
**Covers:** "The stack: LangGraph and LangSmith" section

| Component | Role (from chunk) |
|---|---|
| LangGraph | The agent: supervisor triggers domain specialists, each with own prompt and tools; both fixture and simulated eval layers hit the real agent and can target whole system or single sub-agent |
| LangSmith | Where everything is measured: every simulated or real conversation lands as a trace; reviewers annotate traces, kicking off the continuous quality-improvement loop; datasets and experiments live there (e.g. the side-by-side provider comparison behind the one-day migration) |

> "There is no glue code stitching three disconnected tools together. The thing we ship and the thing we test are the same graph, watched by the same platform."

Figure caption in chunk: "Real and simulated conversations run through the same LangGraph agent; LangSmith measures both. A clinician-owned rubric drives the judge, and a boundary regression blocks the release. Dashed = prototype or direction."

## Where we are heading: scaling the criteria, not just the agent
**Covers:** "Where we are heading" section

- Coaching quality hinges on (1) authoring criteria for a good conversation and (2) widening coverage: more adversarial personas/scenarios, more themes per new specialist, clinician-in-the-loop rubric expansion wherever safety/scope is touched; reviewers keep reading real conversations in LangSmith; an engineer still raises every prompt change.
- Everything described is offline, proving a change holds the regulatory line before shipping; next step is online evaluators running the same rubrics continuously against real conversations as they land in LangSmith, scoring Nu's side — human reviewers then start from evaluator-flagged conversations to watch the boundary in production and sharpen the rubric on false alarms.
- Early experiments automating post-rubric workflows (triaging reviewed conversations into a ranked backlog, tuning a prompt against a fixed benchmark) are encouraging; an offline prompt-optimisation loop pointed at a single behavioural benchmark improved the score with no hand-tuning — supporting the hypothesis that if the criteria are right, the rest becomes automatable.
