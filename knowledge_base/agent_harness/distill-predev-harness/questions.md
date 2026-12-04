---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Frontier Labs Won't Build Good Harnesses

### Q1. What defines a good harness in this digest?
> [!tip]- Answer
> A good harness uses the fewest tokens possible to complete a task. If two harnesses do the same job and one uses 5x fewer tokens, the efficient one is better. Token efficiency is the benchmark, not feature count. See [[wiki/01-incentives-against-efficiency|Why Frontier Labs Won't Build Token-Efficient Harnesses]].

### Q2. Why does the digest say the harness matters more than the model?
> [!tip]- Answer
> The same Sonnet underneath Claude Code, Cursor, Cline, and a dozen no-name CLIs feels like completely different products. Token burn, success rates, and cost per task all change with the harness around the model. The model is the engine while the harness is the entire car. See [[wiki/01-incentives-against-efficiency|Why Frontier Labs Won't Build Token-Efficient Harnesses]].

### Q3. Which capital commitments force labs to keep token flow high?
> [!tip]- Answer
> Anthropic's $50B data-center commitment with Fluidstack, OpenAI's Stargate past $400B committed, and roughly $700B in total hyperscaler AI capex this year all need tokens flowing through already-bought GPUs. Every GPU must be fed, so the business depends on burning tokens. A token-efficient harness works against that need. See [[wiki/01-incentives-against-efficiency|Why Frontier Labs Won't Build Token-Efficient Harnesses]].

### Q4. How do incentives bend bug prioritization at labs versus independent harness-makers?
> [!tip]- Answer
> When an independent harness-maker finds token waste, they ship the fix that night because efficiency is their competitive position. When a frontier lab finds the same waste, it is a P2 that loses every sprint to features driving more API calls. Small bends like this compound into roughly 1.25M-token-per-session overhead nobody senior has a reason to care about. See [[wiki/01-incentives-against-efficiency|Why Frontier Labs Won't Build Token-Efficient Harnesses]].

### Q5. How does flat-rate pricing hide harness inefficiency, and when did the subsidy fail to hide it?
> [!tip]- Answer
> Flat pricing of Pro $20/month and Max $100 or $200/month means users pay flat, get throttled, and never see the per-run backend cost, while labs absorb the bloat at reportedly 30–40% adjusted gross margins. The subsidy hides waste from customers and pressures the lab's P&L toward more inefficiency to fill bought data centers. In March 2026, $200/month Max subscribers saw 5-hour usage windows vanish in 90 minutes, a ~4x regression the margin could not hide. See [[wiki/01-incentives-against-efficiency|Why Frontier Labs Won't Build Token-Efficient Harnesses]].

### Q6. Which concrete techniques did pre.dev use in its own harness to cut tokens?
> [!tip]- Answer
> Pre.dev built its own native harness after the Claude Code SDK failed on long-running tasks. It pre-processes files before they hit context, uses shorthand for recurring entities, loads skills on demand instead of at session start, puts constraints inside the loop, and dedupes context injections the default tooling fires off fifty times a session. The digest calls this not hard engineering, just work you only do when incentives line up. See [[wiki/01-incentives-against-efficiency|Why Frontier Labs Won't Build Token-Efficient Harnesses]].

### Q7. Your enterprise must pick between Opus inside Claude Code and GLM or Qwen inside a well-built independent harness for coding work. What do you recommend and why?
> [!tip]- Answer
> Recommend pricing the choice per task and picking whichever wins on cost per unit of real work, which the digest expects to be the efficient independent harness. Stripped of the flat-rate subsidy, GLM or Qwen inside a well-built harness beats Opus inside Claude Code on price-performance. The deciding rule is that the party building the harness and the party paying for the data center cannot be the same party. See [[wiki/01-incentives-against-efficiency|Why Frontier Labs Won't Build Token-Efficient Harnesses]].
