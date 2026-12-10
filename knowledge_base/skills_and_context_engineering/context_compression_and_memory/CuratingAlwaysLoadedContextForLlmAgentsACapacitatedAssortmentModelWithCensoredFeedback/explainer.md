> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback — In Plain Language
## What is this about?
This paper asks a simple housekeeping question: what should live in the file your agent loads at the
start of every session, such as `AGENTS.md`?
Today that file usually only grows. After each session a summarizer proposes new instructions, they
get appended, and old ones are almost never removed.
Across 1,867 repositories, these files more than doubled over their lifetime.
The problem: every token in that file is re-charged in every later round of the session, and the
more instructions you pack in, the less reliably the agent follows any single one.
The paper turns curation into a shopping problem: from a huge pool of candidate instructions, pick a
small subset (an "assortment") that fits a token budget and maximizes value per session.
The twist is censored feedback. You only see what the loaded file did. You see when a loaded
instruction was followed and whether that helped or hurt.
You learn about a missing instruction only when its absence visibly causes harm.
## Why does it matter?
Three costs collide:
1. **Money and time.** Loaded tokens cost again every turn through prompt caching. Cited studies report cost rising by a fifth or more without matching gains in success rate.
2. **Distraction.** At high instruction density, compliance falls. With a pool of 3,200 items, gross value peaks at about 200 loaded instructions (5 followed for Haiku, 23.8 for Sonnet) then collapses to near zero for the whole pool.
3. **Blind growth.** Just keeping everything with "positive value on its own" (called accretion) loses value linearly as the pool grows. From pool 800 to 3,200, accretion loss grew by a factor of 4.2 for both models tested.
The fix is not "bigger context window." Even with infinite budget, the best file stays small because
attention itself is bounded.
At a fixed token price, the measured optimum was 5–10 instructions for Haiku and 20–40 for Sonnet,
and it did not grow when the pool grew from 200 to 3,200.
Naive cleanup also backfires. Deleting whatever the agent ignores sounds sensible, but that rule is
value-blind: it confidently deletes a rarely-followed but highly valuable instruction while keeping
a mostly-followed but harmful one.
## How does it work?
The model scores each candidate file `S` by expected gain minus setup cost:
- Each instruction has a chance of being relevant (`p`), an expected payoff if followed (`r`), and a token cost (`c`).
- In a file `S`, the agent follows a relevant instruction with probability `q(S)`, which depends on the whole file.
- File value is `R(S) = sum of p * r * q(S)` minus `token-price * total-tokens`.
Two assumptions do most of the work:
- **Monotone dilution:** adding instructions never raises compliance of the ones already there.
- **Shared dilution:** each instruction has an intrinsic follow-rate and an attention load, with one common discount curve applied to total load. Total compliance is then capped at some `Q-bar`: the agent follows at most `Q-bar` instructions per session on average, no matter how many you give it.
From that cap comes the headline bound: any file worth keeping costs at most a fixed number of
tokens and holds at most a fixed number of instructions, independent of pool size or budget.
Accretion, by contrast, pays for every item while gross value stays capped, hence unbounded linear
loss.
Learning is hard because transcripts are censored:
- Compliance data alone reveal nothing about value. Two worlds with opposite optimal files can produce identical follow-rates.
- Testing one instruction alone measures its solo compliance, not its load on others. Separating load from appeal needs two different file sizes.
- Harm flags help only in the clean "typed" case where an instruction is always helpful or always harmful. Without measured gain sizes, every policy suffers linear regret on some instance.
The proposed learner is **ETC-m (explore-then-commit under an edit cap)**. A reviewer allows at most
`m` edits per epoch of `L` sessions, so the agent cannot try everything at once. ETC-m:
1. Splits the pool into small batches that each fit the edit cap and budget.
2. Swaps one batch in per epoch, plays it for a while, records compliance and realized gains.
3. Estimates each instruction's load and value, then commits to the best predicted feasible file and moves there removals-first.
Regret splits in two: an unavoidable edit-cap term of order `(N/m) * L` (you cannot try `N`
candidates faster than `m` edits per epoch), matched above and below up to a constant, plus a
learning term of order `T^(2/3)` from estimation.
Simulations confirm the `(N/m)L` scaling with log-log slope about 1.06, and re-analysis of 5,993
published runs across 24 setups confirms dilution: compliance at 10 instructions is 0.92–1.00, but
average compliance at 500 is only 0.07–0.69 and never proportional.
## Where can this be used?
- **Coding-agent repos:** curating `AGENTS.md`, `CLAUDE.md`, or skill files where rules like "run pytest" and "never commit to main" compete for attention.
- **Persistent memory systems:** deciding which memories stay always-loaded versus retrieved on demand or dropped.
- **Review workflows:** setting a principled edit budget for humans or auto-curators, and batching candidate rules for trial instead of appending one by one.
- **Admission rules:** requiring repeated sightings before adding a rule (the paper analyzes a two-sighting rule) to limit false inclusions without long delays.
- **Retail-style assortment tools:** any menu-selection problem with per-item costs, capacity limits, and partial feedback can reuse the same math.
What it does not cover: order effects inside large files (early items were followed about twice as
often as later ones), interactions where one rule changes another's meaning, and settings without
measured task gains.
## Conclusions & takeaways
- Always-loaded context should be curated like a small menu, not grown like a log. The pool grows with every session; the file should not.
- Attention is the binding constraint. Optimal files are small and their size bound does not depend on how many candidates exist.
- Appending everything that looks good alone can become arbitrarily worse than selecting carefully.
- Watching follow-rates is not enough. Compliance without value magnitudes cannot identify what to keep; harm flags help only in clean cases.
- Under a realistic edit cap, learning cost is dominated by how fast you are allowed to swap candidates (`N/m` times epoch length), not just by statistical estimation.
- Empirically, best files stay at tens of instructions while pools reach thousands, gross value collapses at scale, and per-item compliance falls monotonically.
## Jargon decoder
| Term | Plain definition |
|---|---|
| Always-loaded context | Instructions loaded at the start of every session, e.g. `AGENTS.md`. |
| Accretion | Keeping every instruction that looks good tested alone; the append-everything habit. |
| Monotone dilution | Adding more instructions never makes existing ones more likely to be followed. |
| Shared-dilution curve | One common discount applied to total attention load; more load means less compliance for all. |
| Attention capacity (`Q-bar`) | Max average number of instructions the agent effectively follows per session. |
| Setup cost | Token price paid every session just for having an instruction loaded, even if irrelevant. |
| Censored feedback | You see outcomes for loaded instructions, but missing ones only show up when absence causes harm. |
| Break-even compliance | Minimum solo follow-rate needed for an instruction to pay for its own tokens. |
| Typed harm case | Clean world where each instruction is always helpful or always harmful, so a harm flag reveals its sign. |
| ETC-m | Test candidates in small edit-capped batches, estimate value, then commit to the best file. |
| Edit-cap regret | Extra loss from only being allowed `m` file edits per review period; scales with pool size over edit rate. |
