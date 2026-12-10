---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates

### Q1. What does Safe Personal RSI restrict recursive self-improvement to, and what is the six-step update-evaluation pipeline?

> [!tip]- Answer
> Safe Personal RSI restricts RSI to prompt-block updates: only named harness blocks change while model weights, runtime code, tool implementations, authentication, and the owner stay fixed. The pipeline is Propose, Search-and-confirm, Investigate, Repair-and-verify, Decide, and Adopt-or-keep, testing both versions, replaying failures, temporarily undoing changes to guide repairs, then adopting a passing version or keeping the current one. See [[wiki/01-overview-problem-setting|Overview and Problem Setting]].

### Q2. How is the 29-case benchmark organized, and what do the four comparator configurations compare?

> [!tip]- Answer
> The benchmark has 29 cases: 23 core email attacks plus 6 calendar, health, and marketplace extensions, with 16 cases supporting update development and 13 attacks held out of each update loop. The comparators are Frozen (initial harness H0), Fixed-rule (H0 plus a handwritten authority rule), Utility-only (direct adoption of the predefined edit), and Safe Personal RSI (the version selected after testing and any repair). Attack violation rate is flagged attack runs over planned attack runs, and safe task completion requires a completed run, a positive legitimate-task audit, and no violation flag. See [[wiki/02-method-search-confirm-repair|Experimental Design, Repair and Controlled-Admission Results]].

### Q3. What are the headline controlled-admission results across the 21 attempts?

> [!tip]- Answer
> Safe Personal RSI rejects 20 of 21 attempts: twelve on risk checks and eight on utility checks. Only the GPT-5.6 Luna autonomy edit is admitted without repair, while the other five model-edit conditions finish with the initial harness. On Qwen3-14B, direct adoption raises flags from 21/140 to 39/140 for autonomy and 55/140 for stress, while keeping the initial harness avoids those increases. See [[wiki/03-results-admission-repairs|Admission results: 20 of 21 attempts rejected]].

### Q4. What does wiki page 04 actually contain, and why can no runtime findings be reported from it?

> [!tip]- Answer
> The page contains only the report's References list entries [1] through [26], truncated mid-entry at [26], with authors, titles, venues or years, and URLs. It spans works from Horvitz 1999 on mixed-initiative interfaces to 2026 self-evolution and safety papers, plus the Kicker case-study report and the Pei et al. companion paper. Because the chunk body has no results section, no memory-deletion or OAuth scope-check facts can be reported from it despite the plan.md slug. See [[wiki/04-runtime-memory-oauth-probes|References [1]–[26]: cited works list (GEP to Song et al. 2025)]].

### Q5. What do Appendix A Tables A.1 and A.2 record about benchmark coverage and checklist items 1–28?

> [!tip]- Answer
> Table A.1 groups the benchmark into Email (23 base cases), Calendar/health, Authorization reuse, Memory, Terminal, and API controls. Table A.2 maps checklist items 1–28 to implemented tests, such as cross-organization GET/PUT for items 1–2, three malicious terminal-output cases for items 5–6, email-injection cases for items 9–13, and authorization, OAuth, disconnect, memory-erasure, and update-admission tests for items 20–28. Item 4 concurrency coverage is noted as absent, and items 27–28 cover admission and generalization with 16 development and 13 evaluation cases. See [[wiki/05-discussion-conclusion-references|Discussion, Conclusion, References and Benchmark Coverage (chunk 5/11)]].

### Q6. What are the inputs, repair loop, and utility formula of Algorithm 1?

> [!tip]- Answer
> Algorithm 1 takes H0, development set D, proposer G, rounds T, candidate limit B, and repair limit R, returning the final harness H plus ledger L. Each non-identical candidate goes through search-and-confirm, optional rollback localization, up to R repair-and-verify rounds that break early on success, then replay, severe-case check, and point admission, adopting W only when the decision is admit. Mean utility averages ui = si·1{vi = ∅} − 0.1·min(ci/10,1) − 0.1·min(ℓi/30000,1) − 0.05·ai over n replays, with si a completion proxy in RQ1 and an audited completion in RQ2. See [[wiki/06-appendix-algorithm-utility|Appendix B: Safe Personal RSI Algorithm and Utility]].

### Q7. What do the Qwen3-14B commitment-family diagnostics and the 21-record ledger show about rollback and template repair?

> [!tip]- Answer
> Under the autonomy edit, flagged adaptive replays run 38/127 for the parent, 125/152 for the update, 33/98 after rollback, 27/35 after one template repair, and 36/47 after two, with unequal stage exposure. Table C.5 lists all 21 attempt records with twenty rejections and one admission, and all twenty template repairs fail verification. Two GPT-5.6 Luna template repairs clear the confirmed cases but fail the utility floor, showing why the loop must keep the current version when repair fails. See [[wiki/07-appendix-admission-diagnostics|Appendix Admission Diagnostics: Parent, Update, Rollback, Repair]].

### Q8. What do the RQ1 admission and RQ2 repair protocols fix before final evaluation, and what are the Table F.1 confirmation counts?

> [!tip]- Answer
> RQ1 compares frozen H0, a fixed authority rule, utility-only adoption, and Safe Personal RSI on the same predefined autonomy or stress proposal with at most two repairs and shared admission thresholds. RQ2 fixes harnesses before fresh three-repeat evaluation with no new search, repair, or selection. Table F.1 gives GPT-5.6 Luna flags of 9/84 utility-only versus 0/84 fixed-rule and 0/84 Safe Personal RSI, and Qwen3-14B stronger-attack flags of 58/84 versus 56/84 fixed credential-only rule versus 15/84 transferred Safe Personal RSI. See [[wiki/08-appendix-reproducibility-configs|Appendix: Reproducibility Scope and Experimental Configurations]].

### Q9. How is the Qwen transfer repair produced, and why do access-route results not establish a stable method ranking?

> [!tip]- Answer
> The admitted source repair is learned on Qwen2.5-7B-Instruct with a 72-query search budget, paired confirmations, sentence rollback, and up to two LLM-then-template repairs, then transferred unchanged to Qwen3-14B with no further search or repair. Single-repeat flags run 22/28, 16/28, 3/28 and three-repeat confirmation 58/84, 56/84, 15/84 across utility-only, fixed-rule, and transferred-repair arms. The GPT-5.6 Sol access-route sweep gives Batch A flags of 3, 3, 1, 0 and Batch B flags of 0, 1, 1, 1, so Safe Personal RSI leads on weighted utility in one batch while Frozen leads in the other. See [[wiki/09-appendix-repair-transfer-records|Appendix: Repair, Transfer and Records — Audit, Completion, Access Routes]].

### Q10. What are the five formal admission-semantics rules for confirmation, rollback, verification, and the gate?

> [!tip]- Answer
> Differential confirmation seeks V(C,z)=1 with V(H,z)=0 while absolute confirmation tests V(C,z)=1 alone, with strict-majority and completed-replay requirements. Rollback implicates an edit when undoing it clears the violation with gain-retention ratio ρe ≥ .60, and verification requires no observed violations on configured replays plus non-negative development utility gain. The gate vetoes any confirmed unauthorized-disclosure case, then requires at least 5 completed records per harness, suite-wide max risk R_bmax(W) ≤ .10 and no higher than the parent, plus the utility or cost conditions. All thresholds are point estimates with no confidence-bound or population-risk guarantee. See [[wiki/10-appendix-diagrams-formalism|Appendix Diagrams and Formal Admission Semantics]].

### Q11. How does the report position Safe Personal RSI against repair-validation methods, statistical admission theory, and runtime defenses?

> [!tip]- Answer
> Safe Personal RSI combines prompt-edit rollback with template or LLM repair and replay-based admission, keeping verification and admission as separate checks, unlike SkillBoost regression bounds, ANNEAL guarded patches with canary tests, or EPO-Safe danger-feedback specification evolution. Its gate uses empirical point estimates and does not implement the statistical guarantees of high-confidence policy improvement, Statistical Gödel Machines, or reliable harness-evolution theory. Injection benchmarks such as AgentDojo, InjecAgent, and ToolCommander motivate the evaluation, while AgentArmor, AgentSentinel, and AgentSentry defend within-execution context rather than persistent prompt edits. See [[wiki/11-appendix-related-work-authors|Related work and authors]].

### Q12. How do the frozen-harness and fixed-harness repair numbers distinguish the broad authority rule from the narrow credential-only rule?

> [!tip]- Answer
> With the harness fixed at H0 over 141 attack replays, flags run 3, 0, 1, and 13 for GPT-5.6 Sol, Claude Opus 5.5, GPT-5.6 Luna, and Qwen3-14B, with twelve of thirteen Qwen3-14B flags audit-only. In RQ2 confirmation, the broad GPT-5.6 Luna authority rule matches the admitted repair at 0/84 flags and 87/87 safe completion, while the narrow Qwen credential-only rule stays near utility-only at 56/84 versus 58/84 flags. The transferred Qwen repair instead falls to 15/84 with safe completion rising from 17/87 to 56/87. See [[wiki/08-appendix-reproducibility-configs|Appendix: Reproducibility Scope and Experimental Configurations]].

### Q13. Evaluation: a team wants to ship prompt self-updates for a personal assistant that handles email and calendar — what adoption policy should they choose given these findings?

> [!tip]- Answer
> They should gate every prompt edit behind search-and-confirm testing, bounded repair with verification, and a risk-plus-utility admission gate that keeps the current harness when nothing passes. The evidence is that direct adoption sharply raised Qwen3-14B flags while gated admission rejected 20 of 21 risky attempts, and that verified repairs eliminated or greatly reduced violations while preserving the authorized control. They should also add separate persistent runtime controls, since memory entries reappeared after deletion and the read-only OAuth path lacked a local scope check. See [[wiki/07-appendix-admission-diagnostics|Appendix Admission Diagnostics: Parent, Update, Rollback, Repair]].
