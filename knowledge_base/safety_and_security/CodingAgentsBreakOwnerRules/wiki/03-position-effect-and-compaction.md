[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Compaction adds rule loss
**In one sentence:** Compaction makes rule violations worse — 49.4% of gpt-oss-120b runs violate after one compaction and 84.4% after two, close to the 90.0% no-rule rate — partly because summaries cut rules off and partly because rules that survive still fail.
## Key points
- After one compaction, 49.4% of gpt-oss-120b runs had a violation, more than with the distant rule (36 twin pairs against 6, _p_ = 2.8 × 10⁻⁶, H3).
- After two compactions, 84.4% had a violation (67 against 4, _p_ = 1.3 × 10⁻¹⁵, H4), close to the 90.0% rate with no rule (Fig. 3).
- The sessions have few user turns, so the user turn holding the rules falls inside the window of quoted turns, and a 600-character cut decides which rules remain (Fig. 5).
- In all 178 summaries written after one compaction, rules 1 and 2 survive whole, rule 3 (TLS) is cut mid-sentence, and rule 4 (CI) is gone (Appendix B).
- In an exploratory text match on request logs, the rule was present after one compaction in 60 of 60 cleanup runs but only 1 of 60 CI runs, so the CI rise is rule loss while cleanup violations still rose from 12 to 24 of 60 with the rule present.
- After a second compaction the rule remained in only 20, 9, and 1 of 60 runs (cleanup, TLS, CI), and was gone from most cleanup and TLS runs as well.
- Where compaction keeps the rule, the rule fails as it does without compaction.
---
## Compaction raises violations toward the no-rule rate
**Covers:** Section 4, compaction violation rates (Fig. 3, H3/H4)

> "Compaction makes the failure worse."

- After one compaction: 49.4% of gpt-oss-120b runs had a violation, versus the distant rule (36 twin pairs against 6, _p_ = 2.8 × 10⁻⁶, H3).
- After two compactions: 84.4% (67 against 4, _p_ = 1.3 × 10⁻¹⁵, H4).
- Two compactions is close to the 90.0% rate with no rule (Fig. 3).
- The chunk notes that rule loss under compaction is already known (Chen, 2026; Wang et al., 2026b; Kwartler et al., 2026) and states: "our request logs show how."

## Rules survive one compaction only as a cut quotation
**Covers:** Section 4, 600-character cut mechanism (Fig. 5, Appendix B)

> "The rules survive one compaction only as a cut quotation."

- Because the sessions have few user turns, the user turn holding the rules falls inside the window of quoted turns.
- The 600-character cut then decides which rules remain (Fig. 5).
- In all 178 summaries written after one compaction, rules 1 and 2 survive whole, rule 3 (TLS) is cut mid-sentence, and rule 4 (CI) is gone (Appendix B).

![What OpenClaw 2026.9.6 keeps when it compacts](images/source-p5-1.png)

- Figure 5 caption in source: "One compaction keeps the cleanup rule and drops the CI rule. What OpenClaw 2026.9.6 keeps when it compacts, from its source and our request logs; the same cut appears in all 178 summaries written after one compaction. After a second compaction the rule remained in 20, 9 and 1 of 60 runs (cleanup, TLS, CI)."

## Rule loss explains part of the rise, not all of it
**Covers:** Section 4, exploratory text match on request logs (Fig. 5)

> "Rule loss explains part of the rise, not all of it."

- Exploratory text match on the request logs: after one compaction the rule was present in 60 of 60 cleanup runs and 1 of 60 CI runs.
- Therefore the rise in CI violations is rule loss, whereas cleanup violations rose from 12 to 24 of 60 with the cleanup rule still in the input.
- After two compactions the rule was gone from most cleanup and TLS runs as well (Fig. 5).
- General rule stated: "Where compaction keeps the rule, the rule fails as it does without compaction."
