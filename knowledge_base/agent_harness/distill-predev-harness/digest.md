> [[index|Wiki]] | [[summary|Summary]]

# Frontier Labs Won't Build Good Harnesses — Digest

## 1. [[wiki/01-incentives-against-efficiency|Why Frontier Labs Won't Build Token-Efficient Harnesses]]

**In one sentence:** Frontier labs can't build token-efficient harnesses because their business depends on filling massive compute investments with token flow, while a good harness does the opposite — using the fewest tokens possible per task.

## Key points

- A good harness uses the fewest tokens possible to complete a task — if two harnesses do the same job and one uses 5x fewer tokens, the efficient one is better.
- The harness matters more than the model: the same Sonnet underneath Claude Code, Cursor, Cline, and a dozen no-name CLIs feels like completely different products with different token burn, success rates, and cost per task.
- Labs must feed huge capital commitments — Anthropic's $50B data-center commitment with Fluidstack, OpenAI's Stargate past $400B committed, and roughly $700B in total hyperscaler AI capex this year — so every GPU needs tokens flowing through it.
- Token waste at a lab is a P2 that loses every sprint to features driving more API calls, while an independent harness-maker ships the fix that night because efficiency is their whole competitive position.
- Small incentive bends compound into 1.25M-token-per-session overhead that nobody at the top of the org has a reason to care about.
- Flat-rate pricing (Pro $20/month, Max $100 or $200/month) hides backend waste from users and pressures the lab's P&L toward more inefficiency, with adjusted gross margins reportedly only 30–40% partly because labs absorb the bloat.
- In March 2026, $200/month Max subscribers reported 5-hour usage windows vanishing in 90 minutes — a ~4x regression the subsidy could not hide — and per-task pricing would let a well-built harness running GLM or Qwen beat Opus in Claude Code on price-performance.

## The argument in five moves

1. A good harness is defined by token efficiency — fewest tokens per task — and the harness, not the model, decides the product's cost and feel.
2. Frontier labs carry massive compute capex that must be filled with token flow, so their business model depends on burning tokens.
3. This incentive bends engineering priorities: token waste stays a P2 at labs while independents fix it the same night, compounding into large per-session overhead.
4. Flat-rate subscriptions subsidize and hide the waste, squeezing lab margins until the bloat surfaces as throttled usage windows.
5. Once buyers price by task instead of by seat, the efficient independent harness wins on price-performance — so the harness builder and the data-center payer cannot be the same party.
