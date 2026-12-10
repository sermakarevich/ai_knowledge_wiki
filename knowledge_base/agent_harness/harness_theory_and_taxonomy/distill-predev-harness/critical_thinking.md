> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Frontier Labs Won't Build Good Harnesses

## Claims vs. evidence

- **Claim: a good harness = fewest tokens per task.** Clear definition and useful. The 5x benchmark is a thought experiment, not a measured test — no paired runs are shown.
- **Claim: harness matters more than model for cost and feel.** Plausible and matches daily experience (same Sonnet feels different in Claude Code, Cursor, Cline). Evidence here is observational, not a controlled comparison.
- **Claim: labs must burn tokens to fill $50B (Anthropic/Fluidstack), $400B+ (Stargate), ~$700B capex.** Numbers are stated without sources or dates. Direction is correct — labs bought a lot of compute — but the link from "bought GPUs" to "deliberately waste tokens" is inferred, not shown.
- **Claim: waste is a P2 at labs, a ship-tonight fix for independents.** Strong framing, but only one side is documented (pre.dev's own fixes). No lab roadmap, ticket data, or interviews back the P2 part.
- **Claim: 1.25M-token-per-session overhead from compounded small bends.** Specific and memorable, but no method is given: which session, which harness, baseline vs. fixed version? Treat as an anecdote, not a rate.
- **Claim: flat-rate plans ($20/$100/$200) hide waste; margins 30–40%.** The hiding mechanism is real — users never see per-run cost. Margin figures are "reportedly" with no source.
- **Claim: March 2026 Max windows shrinking from 5 hours to 90 minutes (~4x regression).** User reports only, no sample size. Consistent with subsidy pressure, but could also be demand spikes, abuse controls, or model mix changes.
- **Claim: GLM/Qwen in a good harness beats Opus in Claude Code on price-performance.** No table of tasks, success rates, or costs. The logic holds if quality is equal, but quality is exactly what is not shown.

## Genuinely new vs. repackaged

- **New: harness-builder and data-center-payer cannot be the same party.** Sharp split of roles. Most commentary blames models; this blames who gets paid for tokens.
- **New: "P2 vs. ship tonight" as the unit of incentive analysis.** Turns a vague "misaligned incentives" claim into a concrete sprint-priority story anyone who worked in a big org recognizes.
- **New: subsidy runs two directions.** Flat rate hides waste from users and pushes labs toward more waste to use bought capacity. Second half is the less obvious point.
- **Repackaged: principal-agent problem and "nobody gets fired for bloat".** Classic org-economics idea with fresh AI numbers.
- **Repackaged: engine vs. car ("model is the engine, harness is the car").** Good line, but the systems-around-the-model point is Fowler-style harness engineering and standard MLOps practice.
- **Repackaged: per-task pricing will reveal true costs.** This is usage-based billing 101; the new part is applying it to coding agents by task instead of by seat.

## Weaknesses and blind spots

- **Seller's position.** Pre.dev sells its own native harness after Claude Code SDK failed them. The argument proves their product roadmap. That does not make it false, but every example points one way.
- **No fair benchmark.** No side-by-side of two harnesses on the same tasks with tokens, success rate, latency, and cost. Without quality held constant, "fewer tokens" can just mean "does less".
- **Tokens are not the only cost.** Extra tool calls can raise success rates enough to lower cost per finished task. The piece counts tokens spent, not rework avoided.
- **Labs do have efficiency motives too.** Inference cost, margin pressure, enterprise deals, and competition push the other way. The piece mentions 30–40% margins but does not follow through: thin margins should make labs care about waste.
- **Utilization ≠ waste.** Full GPUs need useful work, not padding. A lab can fill capacity with more users and lower prices instead of bloating each session. The capex-to-bloat link skips this middle step.
- **Independents waste too.** Cursor, Cline, and no-name CLIs also inject context fifty times and load everything at startup. The piece compares best independent practice against average lab practice.
- **Missing counter-moves.** Caching, compaction, smaller/fast models for subtasks, spec-based context, and Frontier teams like Lopopolo's one-minute-loop work get one line, then are dismissed as one team vs. the company.
- **What would change the verdict is not stated.** No falsifiable bar such as "if lab harness X cuts tokens/task by Y% while holding success rate, the thesis weakens".

## Applicability

- Holds best for long-running coding-agent sessions where context accumulates: file reads, repeated injections, always-on skills, verbose loops.
- Holds less for short single-shot tasks, latency-bound interactive use, or cases where a bigger context actually prevents an expensive failure.
- The per-task pricing lens transfers well to any agent rollout: measure cost per finished unit of work, not per seat or per month.

**Relevance to my work**

- **AI/ML engineering:** track tokens per task, success rate, and cost per finished task for every agent change; reject "same quality, more tokens" diffs the way we reject regressions.
- **Agentic systems:** copy the cheap wins listed — preprocess files before context, shorthand for repeated entities, load skills on demand, dedupe injections, put constraints inside the loop.
- **Elisity data platform:** agent access over data lakes needs the same discipline — small, filtered scans instead of full dumps into context; per-task cost accounting per dataset and per pipeline so waste has an owner.

## What this changes

- **Measure first.** Add tokens/task and dollars/finished-task dashboards before arguing about models. Without them, flat-rate bills hide every regression.
- **Buy harnesses, rent models.** Evaluate the loop (context handling, tool design, retry policy) separately from the weights. A weaker model in a tight harness can win.
- **Price pilots by task.** Run the next agent pilot on per-task cost with a quality bar, not seats. That is the test the article predicts independents win.
- **Keep a lab-harness exit option.** Prefer SDKs and harnesses we can swap or self-host, so a throttling or pricing change does not trap a pipeline.
- **Demand per-run transparency.** Ask vendors for tokens per session and per tool call; what gets logged gets fixed.
- **Treat context as a budget.** Cap what each step may add, log the top token offenders per run, and fix the repeat injections first — the fifty-times-a-session kind.

## Verdict

Useful mental model, thin proof. The incentive story explains real bloat and gives a practical checklist, but the big numbers are unsourced and the key price-performance claim is untested. Take the measurement habits, keep the vendor thesis at arm's length. Revisit if a fair benchmark or a lab efficiency turnaround appears.
**trial**
