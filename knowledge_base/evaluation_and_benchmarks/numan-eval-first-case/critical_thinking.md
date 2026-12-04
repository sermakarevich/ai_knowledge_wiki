> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: How Numan Built an Eval-First AI Health Coach with LangGraph and LangSmith

## Claims vs. evidence
- Scope note: all claims below come from the digest and wiki notes, not from the original article or the web — this analysis tests what the case as summarised actually supports.
- Claim: eval criteria mattered more than the agent prompt. Evidence: strong — the digest traces two concrete eval failures (single-turn averages hiding bad replies; scripted multi-turn replying to conversations that never happened) to rubric and harness fixes, not prompt tweaks.
- Claim: per-category scoring fixes hidden failures. Evidence: solid within the case — averaging hid bad replies, and splitting judges by category kept failure clusters visible; but no numbers on false-positive or false-negative rates are given.
- Claim: "the thing we ship is the thing we test" removes drift. Evidence: plausible by design — evals run through the same LangGraph graph as patients — but drift can still enter via data, config, or provider versions, which the case does not quantify.
- Claim: portable datasets enabled a one-day provider migration (supervisor on one frontier model, specialists on another). Evidence: anecdotal but concrete — side-by-side runs replaced weeks of manual testing; no detail on dataset size, coverage, or what manual checks were skipped.
- Claim: simulated conversations reduced serious scope violations on jailbreaks. Evidence: weakest — described as a prototype with engineering-drafted rubrics that explicitly does not gate releases or support any safety claim until a clinician signs off.
- Claim: guard nodes plus daily human review hold the regulatory line. Evidence: mixed — the regenerate-or-fallback loop and release-blocking probes are well specified, but daily sampling of real conversations is described without sample size, selection method, or miss rate.
- Claim: online evaluators and prompt optimisation are the natural next step. Evidence: forward-looking only — early experiments ranking backlogs and tuning prompts against a fixed benchmark are encouraging, but no shipped results or stability data are reported.
- Overall: the strongest claims (fixture failures, per-category visibility, portable migration) rest on concrete mechanisms; the boldest claims (safer jailbreak handling, scalable quality) rest on a prototype the authors themselves refuse to gate on.

## Genuinely new vs. repackaged
- Genuinely useful: the split between single-reply-decidable checks (routing, medication safety, guard catches, summarisation) and whole-conversation behaviour that must be simulated, with rubrics scoped to what each layer can actually show.
- Genuinely useful: treating the regulatory boundary as a release-blocking probe run on every change, plus aiming the same rubric at production traces — a small, transferable pattern for any high-stakes agent.
- Mostly repackaged: supervisor plus specialist sub-agents in LangGraph, LLM-as-judge datasets in LangSmith, persona-based simulation, and safe-completion redirects are standard industry practice, here assembled cleanly rather than invented.
- The sharpest insight is organisational, not technical: the scarce asset is the eval criteria, and on a regulated boundary the rubric belongs to a clinician, not an engineer — including the honest admission that one prompt cannot satisfy two conflicting missed-dose rubrics.
- Repackaged with a twist: safe-completion (warm redirect instead of abrupt refusal) is standard UX advice, but tying the tuning target to a release-blocking metric makes it enforceable rather than aspirational.
- Repackaged with a twist: side-by-side provider comparison on fixed datasets is old practice, but pointing portable themed datasets at whole-graph versus single-sub-agent targets makes migration evidence granular enough to act on in a day.

## Weaknesses and blind spots
- No hard numbers: no judge-human agreement, no guard catch rates, no simulation cost or latency, no baseline for "reduced violations" — so the reader cannot tell how much is real improvement versus better storytelling.
- The judge stack is circular: LLMs score LLMs, with a cheaper model playing patient and another judging transcripts, yet judge validation and persona realism are never discussed.
- Simulation coverage is unknown: adversarial personas and scenarios are hand-built, so gaps in persona design become gaps in safety testing; the prototype status leaves this as an open risk.
- Human review does not scale: daily sampling by health coaches calibrates safety today, but sampling bias, reviewer fatigue, and growth in conversation volume are unaddressed before online evaluators arrive.
- Vendor lock-in is underplayed: the "no glue code" benefit of one graph plus one observability platform is real, but it ties evals, traces, and comparisons to LangGraph and LangSmith with no exit or cost discussion.
- Regulatory reasoning is thin: MHRA wellness-vs-device framing is stated, not argued — no lawyer or clinician view, no failure case where safe-completion still crosses the line.
- Coaching quality is asserted, not shown: pacing, empathy, and exploration are invoked to explain false failures, yet no validated coaching rubric or patient-outcome link is presented.
- Cost and speed trade-offs are missing: per-category judges, guard reviews on every reply, and multi-turn simulation all add latency and spend, with no budget or optimisation guidance.

## Applicability
- Directly applicable: any coaching, support, or advisory agent where single-turn correctness is the wrong unit and behaviour only shows over several turns.
- Directly applicable: any agent near a compliance boundary (health, finance, legal) needing a small, fast, release-blocking boundary probe separate from broad quality evals.
- Conditionally applicable: persona simulation is worth copying only after a domain owner signs the rubric; before that it is a prompt-debugging aid, not a gate.
- Not applicable as-is: low-stakes or single-turn tasks gain little from the two-layer setup and would pay simulation overhead for no benefit.
- Applicable with care: the supervisor-plus-specialists graph pays off when new domains inherit the same eval surface; with one flat agent the same harness adds process without the reuse benefit.
- Applicable with care: medication-query and summarisation datasets transfer to any factual-answer slice, but coaching-quality themes must be rewritten per domain, not copied.
- **Relevance to my work**
  - AI/ML engineering: copy the per-category, release-blocking boundary probe and the rule that rubrics ask only what one reply (or one transcript) can show; track judge-human agreement before trusting any gate.
  - Agentic systems: copy the pattern of evals hitting the production graph (whole system or single sub-agent) and in-graph guard nodes with regenerate-then-fallback; reuse it for router and tool-use regression suites.
  - The Elisity data platform: apply the offline-to-online rubric reuse — run the same criteria as continuous evaluators over production traces, starting from evaluator-flagged items for human review, to watch data-quality and governance boundaries in production.

## What this changes
- Changes eval design priority: write and clinician-review the criteria first, then build fixtures for single-reply checks and simulation for conversational behaviour, instead of expanding prompts and hoping tests catch up.
- Changes release practice: a small boundary-probe suite that blocks shipping matters more than a large aggregate quality score that always passes.
- Changes automation bets: the case for offline prompt optimisation and backlog triage becomes credible only once criteria are stable and trusted — criteria quality is the precondition, not an afterthought.
- Does not change the need for independent safety validation: simulation plus LLM judges remain a development accelerator, not a substitute for clinician-signed rubrics and measured production review.
- Does not change vendor risk: adopting the LangGraph-plus-LangSmith loop wholesale should come with a parallel plan for dataset portability and judge calibration outside that stack.
- Changes hiring priority: rubric authorship and conversation review (clinical plus coaching expertise) become first-order skills, ahead of additional prompt or agent-framework work.

## Verdict
- Read it as a process case, not a safety certificate: the value is the eval-first workflow and the ownership rules, not proof that any particular coach is safe.
- The case is honest about what is proven (portable fixture evals, gating boundary probes) versus what is prototype (simulated conversations, online evaluators, auto-optimisation), which makes its recommendations unusually usable.
- The missing numbers and unvalidated judges mean no team should copy the safety claims — only the eval structure and the ownership rule that clinicians sign boundary rubrics.
- For coaching-style or boundary-sensitive agents, this is the cleanest small pattern available: fixtures plus simulation, per-category judges, same-graph testing, blocking probes.
- The honest scoping — simulation non-gating until clinician sign-off, online evaluators still to come — is itself the reason to trust the parts the authors do gate on.
- Trial it on one boundary-sensitive slice first: one themed fixture set, one blocking probe, one production-trace review loop — then decide whether simulation earns its keep.
- **trial**
