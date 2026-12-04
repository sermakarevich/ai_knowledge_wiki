> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Are AI Companies Deliberately Teaching Us to Spend More Tokens? - DEV CommunityNavigation menuSearchSearchCloseMore...Copy link

*Process: worked only from digest.md plus wiki/01-the-number-that-started-this.md, no source or web; tested each number and quote for support, then judged novelty, gaps, and fit for applied AI/ML work.*

## Claims vs. evidence

- Claim: a routine business question costs ~27,000 tokens agentically vs ~700 structured — a 38x gap, 2.6% of cost.
- Evidence in digest: a single worked comparison, itemised by component (system prompt, schemas, resent history, tool rounds, thinking tokens).
- Supported: the overhead taxonomy itself — stateless APIs resend history, unused schemas consume context, per-turn thinking pads cost.
- Supported: the billing point — invoices do not distinguish signal from coordination noise.
- Unsupported: "same answer, same correctness" is asserted, not measured — no accuracy side-by-side, no latency or failure-rate data.
- Unsupported: generality — one routine-query example (credit check, compliance flag, order status) is stretched to "typical agentic setup" with no distribution, vendor, or model variation.
- Unproven: intent — the title asks if labs "deliberately" teach waste, but the digest offers mechanism plus incentive, not documents, pricing analysis, or counterfactuals.

## Genuinely new vs. repackaged

- Genuinely sharp: the 27,000 vs 700 frame makes abstract context-bloat concrete and auditable per component.
- Genuinely useful: "shuffling papers" — uncalled schemas, unused history, routing reasoning a directory could answer — names waste engineers can delete.
- Repackaged: stateless-API history resend, oversized tool schemas, and retrieval-before-reasoning are well-known cost-optimisation lore.
- Repackaged: the packed-bar / cocktail-party analogy restates the known signal-to-noise and lost-in-the-middle context findings in vivid language.
- The provocation — noise-is-revenue as business model — is the only ostensibly new move, and it is rhetoric, not a new result: it reframes a known inefficiency as incentive without new data.
- Bottom line on novelty: memorable packaging of settled optimisation advice plus one unproven accusation.

## Weaknesses and blind spots

- N=1 arithmetic: no confidence interval, no sensitivity to model, harness, caching, or compaction; 27k and 700 read as illustrative, not benchmarked.
- No correctness control: deterministic-query parity assumes clean schemas and fresh data, ignoring versioning, auth, and edge cases agents sometimes absorb.
- Missing mitigations: no mention of prompt caching, context compaction, minimal-schema routing, or small-model triage that already cut the cited overhead.
- One-sided ledger: counts tokens burned by coordination but not tokens saved when one agent replaces glue code, retries, or human triage.
- Motive leap: conflates "vendors profit from waste" with "vendors deliberately teach waste" — ignores that larger contexts also sell capability and lock-in.
- No decision rule: never says when to go agentic vs structured, so a reader cannot tell which of their own queries are the 700-token kind.

## Applicability

- Directly applicable as a cost-review checklist: log per-turn tokens by category (system, schemas, history, thinking) before scaling any agent.
- Applicable as a design default: route routine lookups (status, flags, checks) to deterministic APIs first; reserve agents for ambiguous multi-step cases.
- Applicable as an evaluation habit: require answer-parity plus token-parity reporting for every "agentify this query" proposal.
- Not applicable as a vendor strategy guide: the deliberate-training charge gives no testable action beyond generic scepticism.
- **Relevance to my work**
  - AI/ML engineering: adopt the component-wise token budget (schemas, history, thinking) as a standard trace field in agent evals and cost dashboards.
  - Agentic systems: enforce minimal-schema loading, history pruning, and deterministic-router-first patterns before adding tools or reasoning steps.
  - Elisity data platform: push routine policy, identity, and compliance lookups to precise structured queries against the owning service (~700-token class) instead of broad agentic scans; keep agents for cross-system triage only.

## What this changes

- Changes the default question from "can an agent answer this?" to "why is this not a 700-token query?" — burden of proof shifts to the agent.
- Changes instrumentation priority: token attribution by overhead source becomes a first-class metric alongside accuracy and latency.
- Changes design reviews: uncalled schemas and full-history resends become defects to justify, not harmless defaults.
- Does not change model selection or vendor choice: without comparative data, it offers no reason to switch labs or stacks.
- Does not change research direction: it reinforces existing efficient-context work rather than opening a new line.

## Verdict

- Useful as engineering folklore with a memorable number, weak as evidence of deliberate manipulation.
- Keep the 27k-vs-700 audit and the router-first rule; discard the conspiracy framing until receipts appear.
- Next step: reproduce the comparison on one own routine query with caching on, then publish the real ratio internally.
- Risk if ignored: routine queries silently scale to the 27k class as default agent templates spread.
- Call: **trial**
