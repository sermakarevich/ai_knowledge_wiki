> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Ask HN: How do you get comfortable with shipping code you haven't reviewed? | Hacker News

## Claims vs. evidence
- Claim: agent pipelines can ship 10–30k+ lines per day, or engineer-years of work in under a month, without human verification.
- Evidence offered in thread: none verifiable — no repos, diffs, defect rates, or production histories are cited to back the velocity claims.
- Counter-evidence: dominant response is flat denial — "You don't" — with the gloss that whoever tells such stories "has a very long nose."
- Claim: a second team of agents doing review and testing can substitute for human verification, even in languages the operator does not know.
- Evidence offered: zero cases of sustained agent-only review catching semantic, requirements, or data-shape errors; only an aspiration.
- Claim: test coverage plus Facebook-style A/B tests and alarms make unreviewed shipping safe.
- Evidence offered: analogical only — Facebook monitors everything and rolls back on serious regressions — not a demonstration that a small team can replicate that harness.
- Claim: MVP-then-harden works — AI builds demo MVPs off master, humans review, refactor or rewrite before rebasing to master.
- Evidence offered: single concrete field report from a 4-person Bangkok startup, with specific checks: data shape, hot-path tests, domain separation.
- Claim: confidence comes from doing — vibe-code small projects and experiment with instruction structures.
- Evidence offered: one worked example (piano webapp with prompt write-up) plus a pointer to an Anthropic short course; pedagogically plausible but not production evidence.

## Genuinely new vs. repackaged
- Genuinely new: the explicit question of calibrating trust in a two-stage agent pipeline (writer agents plus reviewer/tester agents) with no human in the loop.
- Genuinely new: operating in languages the shipper does not know — a genuinely novel failure mode that traditional review never had to price in.
- Repackaged: "move fast, break things" with monitoring and alarms — explicitly framed by a commenter as not new, just Facebook-style guardrails rebranded for agents.
- Repackaged: the outsourcing analogy — unreviewed outsourced code ships buggy or needs heavy hand-holding — maps almost one-to-one onto agent output.
- Repackaged: MVP-then-harden (demo off master, clean-master discipline, DDD containment, rebase only when acceptable) is classic branch hygiene and technical-debt management.
- Repackaged: "trust a peer after alignment on requirements and direction" restates standard team-formation theory, here used to explain why AI-as-tool does not earn peer trust.
- Repackaged: the historical note that much software already shipped without much review before AI punctures novelty claims around unreviewed code itself.

## Weaknesses and blind spots
- Survivorship and selection bias: 12 comments cannot represent production practice; skeptics are loudest while alleged high-velocity shippers never show up to defend with data.
- No definition of "reviewed": agent review, automated tests, A/B alarms, and human skim are conflated, so the thread never settles what would count as verification.
- No risk stratification: low-risk SaaS demo versus payments, health, or network-policy code are treated as one case, except for one aside about low-risk products.
- Missing security and compliance lens: no discussion of secrets, supply-chain provenance, license contamination, or audit trails for agent-authored code.
- Missing economics: no accounting of rework cost — the startup admits to refactor-or-rewrite, which undercuts the headline velocity claim but is never quantified.
- Language-unknown gap unaddressed: nobody explains how an operator who cannot read the language would debug a production incident or evaluate an agent reviewer's verdict.
- Instruction-quality question unanswered: the follow-up asking for public examples of "good instruction" gets only one toy example and a paid-course pointer, not a medium-project playbook.
- Monitoring overconfidence: alarms catch regressions in measured metrics, not silent correctness, data-shape, or domain-boundary violations the startup itself worries about.

## Applicability
- Directly applicable as a cautionary reference whenever agent-velocity claims are used to justify removing human review gates.
- Applicable as a pattern catalog: practice-to-calibrate, monitor-and-alarm, and MVP-then-harden are three separable strategies, not one pipeline.
- Not applicable as a license to ship unreviewed code in regulated or stateful systems: the thread's own consensus rejects that extrapolation.
- Most transferable artifact is the startup's checklist: clean master, demo branch, data-shape check, hot-path tests, DDD containment, rebase-on-acceptable.
- **Relevance to my work**
  - AI/ML engineering: do not accept agent-generated training, eval, or feature code without data-shape assertions and hot-path tests; treat eval regressions as the analogue of Facebook alarms.
  - Agentic systems: do not let writer agents and reviewer agents share prompts, models, or success criteria — correlated reviewers reproduce the blind spots the thread warns about; require independent reproduction (fresh run, held-out test).
  - Elisity data platform: apply MVP-then-harden to connectors and policy paths — prototype fast off master, but gate master on domain separation so shitty generated code stays contained, plus explicit data-contract checks before rebase.

## What this changes
- Changes the default answer to "can we ship without review?" from "maybe with better prompts" to "no — pick which human gate you keep."
- Changes where to invest: less in prompt lore, more in fast rollback, metric alarms, data-shape tests, and branch discipline that make review cheaper.
- Changes hiring and roles in the startup's image: engineers become product-facing task decomposers who dictate small AI tasks, rather than line-by-line authors.
- Does not change the need for a human who can read the shipped language when on call — unknown-language shipping remains unjustified by anything in the thread.
- Reframes confidence as earned through small supervised reps plus measured guardrails, not as a property of agent-to-agent review topology.

## Verdict
- The thread is valuable as skepticism plus one concrete compromise, not as a playbook for human-out-of-the-loop shipping.
- Adopt the MVP-then-harden checklist and the tool-not-peer trust framing; reject blind agent-review pipelines until someone ships evidence, not anecdotes.
- Strength of signal is low (12 comments, one field report) but direction is consistent: no participant defends sustained unreviewed shipping with data.
- Biggest residual risk named by the thread is correlated failure — writer and reviewer agents sharing blind spots plus an operator who cannot arbitrate.
- Next step worth running: instrument one agent-built demo branch with data-shape checks, hot-path tests, and rollback alarms, then measure refactor-or-rewrite cost honestly.
- Watch the instruction-quality gap: until public medium-project examples beat the single toy webapp, velocity claims stay unproven.
- **trial**
