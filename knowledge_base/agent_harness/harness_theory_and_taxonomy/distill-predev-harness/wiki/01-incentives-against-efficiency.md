> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Why Frontier Labs Won't Build Token-Efficient Harnesses

**In one sentence:** Frontier labs can't build token-efficient harnesses because their business depends on filling massive compute investments with token flow, while a good harness does the opposite — using the fewest tokens possible per task.

## Key points

- A good harness uses the fewest tokens possible to complete a task — if two harnesses do the same job and one uses 5x fewer tokens, the efficient one is better.
- The harness matters more than the model: the same Sonnet underneath Claude Code, Cursor, Cline, and a dozen no-name CLIs feels like completely different products with different token burn, success rates, and cost per task.
- Labs must feed huge capital commitments — Anthropic's $50B data-center commitment with Fluidstack, OpenAI's Stargate past $400B committed, and roughly $700B in total hyperscaler AI capex this year — so every GPU needs tokens flowing through it.
- Token waste at a lab is a P2 that loses every sprint to features driving more API calls, while an independent harness-maker ships the fix that night because efficiency is their whole competitive position.
- Small incentive bends compound into 1.25M-token-per-session overhead that nobody at the top of the org has a reason to care about.
- Flat-rate pricing (Pro $20/month, Max $100 or $200/month) hides backend waste from users and pressures the lab's P&L toward more inefficiency, with adjusted gross margins reportedly only 30–40% partly because labs absorb the bloat.
- In March 2026, $200/month Max subscribers reported 5-hour usage windows vanishing in 90 minutes — a ~4x regression the subsidy could not hide — and per-task pricing would let a well-built harness running GLM or Qwen beat Opus in Claude Code on price-performance.

---

## A good harness means fewer tokens; labs need more tokens

**Covers:** Intro — capex commitments through "the math gets ugly for the labs"

| Claim | Number / detail |
|---|---|
| Anthropic data-center commitment | $50B with Fluidstack |
| OpenAI Stargate committed investment | past $400B and climbing |
| Total hyperscaler AI capex pace | roughly $700B this year |
| Definition of a good harness | "uses the fewest tokens possible to complete a task" |
| Efficiency benchmark | 5x fewer tokens for the same job = better harness |
| Same model, different products | Sonnet underneath Claude Code, Cursor, Cline, and a dozen no-name CLIs |

> "you can't build a token-efficient harness when your entire business model depends on burning tokens."

> "Dario literally said there's 'no hedge on earth' against overbuying compute."

> "The model is the engine. The harness is the entire car."

## This isn't bad engineering

**Covers:** "This isn't bad engineering" section

Anthropic's engineers are described as excellent — the issue is which bugs get prioritized. When an independent harness-maker finds token waste, they ship the fix that night; when a frontier lab finds it, it is a P2 that loses every sprint to a feature driving more API calls. The author states no bad faith, only that incentives bend engineering decisions until they compound into 1.25M-token-per-session overhead nobody senior has a reason to care about.

> "A pure harness-maker wakes up every morning trying to cut token usage. A frontier lab wakes up every morning trying to fill a gigawatt of Blackwell. These are opposite jobs."

## The subsidy is the trick

**Covers:** "The subsidy is the trick" section

| Claim | Number / detail |
|---|---|
| Flat pricing | Pro $20/month; Max $100 or $200/month; pay flat, get throttled, never see per-run backend cost |
| Adjusted gross margins at both labs | reportedly 30–40%, partly because labs absorb token waste |
| Subsidy runs two directions | hides inefficiency from customers; pressures P&L to make inefficiency worse to fill already-bought data centers |
| March 2026 symptom | $200/month Max subscribers reporting 5-hour usage windows vanishing in 90 minutes |
| Implied regression | ~4x ("The margin can't hide a 4x regression") |

The claim is that once enterprises price coding agents by task instead of by seat, the token-efficient harness wins by default on cost per unit of real work — and stripped of subsidy, GLM or Qwen inside a well-built harness beats Opus inside Claude Code on price-performance.

> "They think they're paying for a seat. They're actually paying for a lossy abstraction over compute that nobody upstream is motivated to make efficient."

## We built our own for a reason

**Covers:** "We built our own for a reason" section through end of argument

Pre.dev built its own native harness after Claude Code SDK failed on long-running tasks, finding large waste once token maximization stopped: pre-processing files before they hit context, shorthand for recurring entities, skills loading on demand instead of at session start, constraints inside the loop, and deduping context injections the default tooling fires off fifty times a session. The chunk calls this not hard engineering — work you only do when incentives line up.

On the labs' counterargument ("we understand the models best"), the chunk answers that harness engineering is a different discipline — systems work, constraint design, saying no to every extra token — and notes Ryan Lopopolo at OpenAI Frontier talks about token-efficient tools and one-minute inner loops, but Frontier is one team inside a company whose revenue rises when that one-minute loop becomes a ten-minute loop. Labs are racing into harness-building because harnesses are eating the value chain, citing Martin Fowler's "harness engineering" and Aakash Gupta's "2025 was agents, 2026 is agent harnesses" — but every good harness decision hurts their unit economics.

> "You don't have to pick a winner yet. You just have to notice that the guy building the harness and the guy paying for the data center can't be the same guy."
