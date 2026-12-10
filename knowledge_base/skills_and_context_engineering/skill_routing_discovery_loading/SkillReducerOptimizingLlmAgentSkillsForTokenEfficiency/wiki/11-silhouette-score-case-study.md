> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Silhouette Score and marketing-strategy-pmm Case Study
**In one sentence:** The chunk uses GMM model selection at k=5 (silhouette 0.393) to support a five-category taxonomy and walks through the marketing-strategy-pmm skill where SkillReducer cuts description 87→32 tokens, body 2,543→540 tokens, and end-to-end invocation 12,019→540 tokens core-only, with quality gates and theoretical cost/convergence analysis bounding expected savings.
## Key points
- GMM model selection picks k=5 as the first local peak with silhouette 0.393, matching the five-category taxonomy (Fig. 5).
- Stage 1 description compression on marketing-strategy-pmm goes 87 → 32 tokens (63% reduction) by dropping redundant trigger phrases inferable from feature keywords.
- Stage 2 body compression goes 2,543 → 540 tokens (79% reduction), splitting off templates.md (327 tok), examples.md (684 tok), and background.md (602 tok) with routing metadata.
- Original external references go 9,476 → 6,691 tokens (29% reduction) via deduplication against the core plus routing metadata.
- End-to-end invocation drops 12,019 to 540 tokens core-only (96%), or to 7,231 tokens if all references load (40%), with Gate 2 scoreC = 1.0 vs. scoreA = 0.93.
- Quality safeguards (Gate 1 faithfulness, Gate 2 + up-to-two-iteration feedback loop, fallback) yield scoreC ≥ scoreA for 86.0% across 600 skills and 71.1% (27/38) after feedback; failures come from interleaved rules-in-examples and incomplete Gate 2 coverage.
- Theory gives E[Cost′(s)] = |s′.d| + α·ρ·|s.b| + Σ pj·|rj∗| with empirical ρ=0.383, α≈0.63, k≈2.1, p≈0.30 for ~0.426·|s.b| (57.4% body reduction best case, 30.9% conservative), bracketing the measured 26.8%–43.2% across 490 skills.
---
## GMM model selection
**Covers:** Fig. 5 fragment

> "k = 5 is the first local peak (silhouette = 0.393), matching the five-category taxonomy."

- Reported as `Fig. 5. GMM model selection. k = 5 is the first local peak (sil = 0.393)`.

## Case study: marketing-strategy-pmm skill
**Covers:** Stage 1, Stage 2, end-to-end compression

Stage 1 — Description (87 → 32 tokens, 63% reduction):

- Original enumerates features and trigger phrases: "Product marketing, positioning, GTM strategy, competitive intelligence. . . Use when developing positioning, planning product launches, creating messaging, analyzing competitors, entering new markets, enabling sales, or when user mentions product marketing, positioning, GTM, go-to-market. . .".
- Claim: "DDMIN identifies that the trigger-phrase list is redundant because the router can infer triggers from the feature keywords alone."
- 1-minimal result: "Product marketing, positioning, GTM strategy, competitive intelligence. Tools: ICP definition, April Dunford methodology, launch playbooks, battlecards, market entry guides".

Stage 2 — Body (2,543 → 540 tokens, 79% reduction):

- Classifier labels "table-of-contents entries and workflow explanations as background, persona-specific messaging as examples, and HubSpot configuration snippets as templates."
- Remaining core "KPIs, methodology steps, decision criteria" is "compressed into concise bullet points."
- Three body-derived reference modules with routing metadata:

| Module | Tokens | When |
|---|---|---|
| templates.md | 327 tok | "you need to WRITE HubSpot configs" |
| examples.md | 684 tok | "you need to SEE persona messaging" |
| background.md | 602 tok | "you need to understand positioning methodologies" |

Stage 2 — Original References (9,476 → 6,691 tokens, 29% reduction):

- "Four external reference files are deduplicated against the core and annotated with routing metadata."

End-to-end:

- "Invocation cost drops from 12,019 to 540 tokens for core-only tasks (96%), or to 7,231 tokens if all references are loaded (40%)."
- "Gate 2 confirms scoreC = 1.0 vs. scoreA = 0.93."
- Chunk notes "Table IX summarizes the end-to-end compression" (table body not in chunk).

## Dataset statistics (Appendix C)
**Covers:** Table X

> "Table X provides detailed statistics of all datasets used in this work."

| Dataset | N | Body (tok) | Desc (tok) |
|---|---|---|---|
| Wild | 55,315 | 2,796 | 45.9 |
| SkillHub | 100 | 5,922 | 47.78 |
| Community | 620 | 1,400 | 27.21 |
| Evaluation (Official) | 87 | — | — |
| Evaluation (Community) | 464 | — | — |
| SkillsBench | 87 tasks | — | — |

## Quality safeguards (Appendix D)
**Covers:** Gates 1–2, feedback loop, fallback

> "SKILLREDUCER's pipeline is designed to maximize the likelihood that scoreC ≥ scoreA through three mechanisms acting in sequence:"

1. Gate 1 (Faithfulness): "After compression, an LLM verifies that all key operational concepts from the original body are preserved in the compressed core (C(s.b) ⊆ C(b∗)). If any concept is missing, the compression is rolled back to the original for that content type."
2. Gate 2 + Feedback Loop: "If scoreC < scoreA on any task, the system identifies which non-core items caused the failure and promotes them to core. The body is recompressed and retested (up to two iterations). This monotonically increases |b∗| until task performance recovers."
3. Fallback: "If the feedback loop fails to restore scoreC ≥ scoreA after two iterations, the current best compression is kept (i.e., the version with the most promoted items), which represents the closest approximation to the original."

Additional claims:

- "This means the only case where scoreC < scoreA can occur in practice is when the LLM-generated evaluation tasks in Gate 2 do not cover the failure mode that manifests at deployment time, a limitation of any finite test suite, analogous to the incompleteness of software testing."
- "In our experiments, across 600 skills, 86.0% achieve scoreC ≥ scoreA."
- "The 14.0% with regression are typically skills with deeply interleaved content where examples serve as implicit rules; the classifier moves them to reference modules, but they are needed in the always-loaded core."
- "This represents a fundamental limitation of taxonomy-based classification: when authors intentionally embed rules within examples, automated separation can lose implicit dependencies."

## Theoretical analysis (Appendix E)
**Covers:** Propositions 1–2 and empirical instantiation

Intro claim: "We formalize two properties of SKILLREDUCER: the convergence guarantee of the feedback loop, and the expected token cost under progressive disclosure."

### Feedback Loop Convergence
Proposition 1 (Monotone Convergence of Gate 2 Feedback):

- Setup: "Let I = {x1, . . . , xn} be the set of all items in a skill body, and let Icore⁽⁰⁾ ⊆ I be the initial core set produced by the classifier."
- Promotion: "At each feedback iteration i, the promotion operator P adds items from I\Icore⁽ⁱ⁾ to form Icore⁽ⁱ⁺¹⁾ = Icore⁽ⁱ⁾ ∪ P⁽ⁱ⁾, where P⁽ⁱ⁾ ≠ ∅ whenever Gate 2 fails."
- (i) "The core set is monotonically non-decreasing: Icore⁽⁰⁾ ⊆ Icore⁽¹⁾ ⊆ · · ·"
- (ii) "The loop terminates in at most |I| − |Icore⁽⁰⁾| iterations." Chunk adds: "In practice, we cap at K = 2 iterations."
- (iii) "If Gate 2 is monotone in coverage (adding items never decreases scoreC), then scoreC⁽ⁱ⁺¹⁾ ≥ scoreC⁽ⁱ⁾."
- Proof sketch in chunk: "(i) By construction, P⁽ⁱ⁾ ⊆ I \ Icore⁽ⁱ⁾, so Icore⁽ⁱ⁺¹⁾ ⊇ Icore⁽ⁱ⁾. (ii) Since |Icore⁽ⁱ⁺¹⁾| > |Icore⁽ⁱ⁾| when P⁽ⁱ⁾ ≠ ∅, and |Icore⁽ⁱ⁾| ≤ |I|," plus "(iii) The monotonicity assumption states that providing more skill content to an agent cannot decrease task performance, i.e., I ⊆ I′ ⟹ scoreC(I′) ≥ scoreC(I). Under this assumption, since Icore⁽ⁱ⁾ ⊆ Icore⁽ⁱ⁺¹⁾, we have scoreC⁽ⁱ⁺¹⁾ ≥ scoreC⁽ⁱ⁾."
- Caveat: "Note that the monotonicity assumption in (iii) does not always hold in practice: adding content can distract the agent (our less-is-more finding). However, the promoted items P⁽ⁱ⁾ are specifically selected to address failed rubric criteria, making distraction unlikely for these targeted additions."
- Empirical: "the loop improves retention for the majority of triggered skills: 71.1% (27/38) achieve scoreC ≥ scoreA after at most two iterations. The remaining 28.9% are cases where (iii)'s monotonicity assumption is violated; the promoted items introduce distraction that offsets their informational benefit."

### Expected Cost Under Progressive Disclosure
Proposition 2 (Expected Invocation Cost):

> "Let a skill s have body s.b with |I| items, of which a fraction ρ are classified as core. After compression, the core module has ρ · |s.b| tokens (before core-internal compression) and k reference modules R∗ = {r1∗, . . . , rk∗}. If each reference is loaded independently with probability pj, the expected invocation cost is:"

```text
E[Cost′(s)] = |s′.d| + α · ρ · |s.b| + Σⱼ₌₁ᵏ pj · |rj∗|   (5)
```

where "α ∈ (0, 1] is the core-internal compression factor (merging and tightening of core rules)."

Proof in chunk: "The description s′.d and compressed core α · ρ · |s.b| are always loaded. Each reference rj∗ is loaded only when the agent issues a read_file call, which occurs with probability pj. By linearity of expectation, the total expected cost follows."

Instantiation with empirical values:

- "ρ = 0.383, α ≈ 0.63 (core-internal compression from Gate 1 data), k ≈ 2.1 reference modules per skill (mean), and p ≈ 0.30 (mean reference loading rate from Gate 2 tool-call logs)."
- "Assuming uniform pj = p and mean reference size |rj∗| ≈ 0.617 · |s.b|/k (the non-core content, evenly split):"
- "E[Cost′(s)] ≈ |s′.d| + (0.63 × 0.383 + 0.30 × 0.617) · |s.b| = |s′.d| + (0.241 + 0.185) · |s.b| = |s′.d| + 0.426 · |s.b|   (6)"
- "This yields a 57.4% expected body cost reduction in the best case (description cost is negligible: mean 45.9 tokens vs. body mean 2,796 tokens)."
- "In a conservative scenario (α = 1.0, no core-internal compression; p = 0.5, high reference usage), the reduction drops to 1 − (0.383 + 0.5 × 0.617) = 30.9%."
- "Our empirical measurement of 26.8%–43.2% falls within this range, with the variance driven by heterogeneous skill lengths, compression ratios, and reference loading patterns across the 490 analyzed skills."
**Covers:** silhouette-score analysis and marketing-strategy skill case (chunk 11-silhouette-score-marketing-strategy-pmm-skill-pr; Fig. 5, case-study stages, Table X, Appendices D–E)
