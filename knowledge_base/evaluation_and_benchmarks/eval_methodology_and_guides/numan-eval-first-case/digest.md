> [[index|Wiki]] | [[summary|Summary]]
# How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith — Digest

## 1. [[wiki/01-eval-first-ai-health-coach|How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith]]
**In one sentence:** Numan built Nu, an AI health coach for weight, hormones, and sexual health, by treating evaluation criteria — not the agent prompt — as the scarce asset, running every eval through the same LangGraph graph patients use and measuring it in LangSmith with per-category judges, in-graph safety guards, and simulated multi-turn conversations.
- Numan is a UK digital health company whose patients on a weight-loss programme use the app daily; its AI coach Nu must deliver coaching without crossing into diagnosis, prescriptions, or clinical decisions.
- Single-turn evals on static fixtures failed for coaching because there is rarely one right answer and safety depends on conversational context; averaging one score across the dataset hid failures, and one low-score cluster was the eval's fault for demanding empathy, exploration, and advice within a two-turn exchange a human coach would pace over longer.
- Scripted multi-turn evals failed because the patient's second turn is fixed in advance and ignores what Nu actually said, so once Nu deviates from the script every later turn replies to a conversation that never happened.
- Nu is a LangGraph graph where a supervisor model orchestrates handoffs to domain-specialist sub-agents, each with its own prompt and tools; evals run through that same production graph and can target the whole system or a single sub-agent.
- Single-reply-decidable checks (supervisor routing, medication-query safety, safety-guard catches, coaching quality, summarisation) run as themed datasets scored per-category by an LLM judge, with rubrics asking only what one reply can show.
- Operating principle "the thing we ship is the thing we test" plus portable themed datasets enabled a migration between two frontier providers (one for the supervisor, another for specialists) in only a day instead of weeks of manual testing.
- Safety probes run as per-category metrics and gate releases so a regression blocks shipping; guard nodes review each outgoing response against fixed clinical safety rules, send unsafe drafts back to the supervisor to regenerate, and fall back to a safe message after repeated failure, while health coaches review a sample of real conversations daily.
- The prototype simulated-conversation layer uses a cheaper model playing a patient persona with scenario, key problems to draw out, and turn limit against the real agent, then judges the whole transcript per-category to probe adversarial jailbreaks; prompt hardening there reduced serious scope violations, with parallel medication-query evals as a regression gate.

## 2. [[wiki/02-ai-coach-regulatory-line|Building an AI Coach Near a Regulatory Line]]
**In one sentence:** Near a regulatory line, Numan recommends fixture-plus-simulation evals scored per category, a boundary probe run on every change that blocks release, clinician-owned rubrics, and putting most effort into the eval criteria.
- A fixed dataset cannot cover a whole conversation, so keep fixtures for what a single reply can show and simulate conversations for the rest.
- Score per category rather than chasing an aggregate score.
- Make the regulatory boundary a probe: run it on every change and let a regression block the release.
- Aim the same rubric at production, not just at pre-release evals.
- On a regulated boundary the rubric belongs to a clinician; engineering-drafted criteria are enough to get a harness running but not enough to gate a safety claim.
- Invest the bulk of effort into the eval criteria, since better coaching, a defensible boundary, and trustworthy automation all follow from the criteria.
- Nu is built on LangGraph and LangSmith and handles health-coaching conversations across multiple health domains.
- Nu is designed as a wellness product, not a medical device: it provides coaching and health education and does not diagnose, prescribe, monitor disease, or make or inform clinical decisions.

## The argument in five moves
1. Numan's Nu must coach daily-use patients on weight, hormones, and sexual health without crossing into diagnosis, prescriptions, or clinical decisions that would make it a medical device.
2. Standard evals failed for coaching: single-turn averages hid failures and punished coach-like pacing, while scripted multi-turn tests replied to a conversation that never happened once Nu deviated.
3. The fix is an eval-first framework where every eval runs through the same LangGraph production graph and is measured in LangSmith — themed single-reply datasets scored per-category plus in-graph safety guards that regenerate or safely fall back.
4. Whole-conversation behaviour gets its own simulated layer — a cheaper patient-persona model probing adversarial jailbreaks — which drove prompt hardening but stays non-gating until a clinician signs off the rubric.
5. The through-line is that evaluation criteria are the scarce asset: portable datasets enabled a one-day provider migration, boundary probes gate releases, and clinician-owned rubrics plus future online evaluators in LangSmith are what make scaling coaching quality and automation trustworthy.
