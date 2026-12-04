[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dominance criterion at equal-or-higher performance
**In one sentence:** The paired priority guarantees that any regressed criterion outranks any non-regressed criterion at equal or higher obedience, pins exactly the incumbent-passed unhurt criteria to zero, and trades off partial regressions against static gaps by a fixed rule.
## Key points
- (i) Dominance: if oc' >= oc, then Priority_t(c) − Priority_t(c') >= δc > 0, so even one additional failing rollout makes a regressed criterion outrank a non-regressed one.
- (ii) Exact trade-off: Priority_t(c) > Priority_t(c') if and only if oc − oc' < δc, fixing when a regression still wins against a static gap.
- In the single-rollout binary case (Kgr = 1), a fresh regression (1 → 0, priority 2) outranks every non-regressed criterion (priority at most 1).
- (iii) Exact pinning: Priority_t(c) = 0 holds if and only if obey(c; W_{t-1}) = 1 and Δhurt,t(c) = 0, so no regressed criterion and no criterion failed by incumbent W_{t-1} is ever pinned.
- Frequency ranking 1 − obey(c; W_{t-1}) satisfies (iii) but fails (i); signed difference obey(c; W_{t-2}) − obey(c; W_{t-1}) satisfies (i) but fails (iii); paired priority satisfies both parameter-free.
- For Kgr >= 3 rollouts (or |Tc| >= 3 tasks), a partial regression (1 → 2/3, priority 2/3) scores below a 0 → 0 gap (1), with tying only at Kgr = 2 (1 → 0.5, priority 1) or post-rejection when obey(c; W_{t-1}) = 1.
- The trade-off is intended: a criterion the incumbent always fails outranks one that regressed on a minority of rollouts, while the Regressed list still surfaces every regression to the proposer (§4.2).
---
## (i) Dominance at equal or higher obedience
**Covers:** chunk lines 3–7

> "(i) Dominance at equal or higher obedience: if oc' ≥ oc, then Priority_t(c) − Priority_t(c') ≥ δc > 0, however small the regression (for example, one additional failing rollout)."

## (ii) Exact trade-off and Kgr = 1 case
**Covers:** chunk lines 8–15

> "(ii) Exact trade-off: Priority_t(c) > Priority_t(c') if and only if oc − oc' < δc. In the single-rollout binary case (Kgr = 1), a fresh regression (1 → 0, priority 2) therefore outranks every non-regressed criterion (priority at most 1)."

## (iii) Exact incumbent pinning set
**Covers:** chunk lines 16–22

> "(iii) Exact incumbent pinning set: under (4) in any round (promoted or rejected), Priority_t(c) = 0 holds if and only if obey(c; W_{t-1}) = 1 and Δhurt,t(c) = 0; in particular, no regressed criterion and no criterion failed by incumbent W_{t-1} is ever pinned."

## Why simpler rankings fail, paired priority succeeds
**Covers:** chunk lines 24–31

- Frequency ranking `1 − obey(c; W_{t-1})` satisfies (iii) but fails (i), tying newly broken criteria with static gaps of equal obedience.
- Signed difference `obey(c; W_{t-2}) − obey(c; W_{t-1})` satisfies (i) but fails (iii), assigning 0 to unchanged failures (0 → 0) alongside mastered invariants (1 → 1).
- Paired priority satisfies both parameter-free.

## Partial-regression trade-offs (Kgr >= 2)
**Covers:** chunk lines 31–40

- For Kgr ≥ 3 rollouts (or |Tc| ≥ 3 tasks), a partial regression (1 → 2/3, priority 2/3) scores below a 0 → 0 gap (1) by (ii).
- Tying occurs at Kgr = 2 (1 → 0.5, priority 1) or post-rejection when obey(c; W_{t-1}) = 1 (Δhurt,t = 1, Δgap,t = 0).
- "This trade-off is intended: a criterion that the incumbent always fails outranks one that regressed on a minority of rollouts, while the Regressed list still surfaces every regression to the proposer (§4.2)."

**Covers:** (i) Dominance at equal or higher — chunk 08-i-dominance-at-equal-or-higher (properties (i)–(iii), baseline comparisons, Kgr partial-regression cases)
