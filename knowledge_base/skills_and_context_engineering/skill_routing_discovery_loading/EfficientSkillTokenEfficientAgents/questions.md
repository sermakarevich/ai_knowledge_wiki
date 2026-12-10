---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: EfficientSkill: Learning Skills for Token-Efficient Multi-Turn Agents

### Q1. Why do accuracy-only reflective skill optimizers fail in multi-turn deployments?

> [!tip]- Answer
> They create two compounding problems: output and reasoning tokens cost up to 5x input rates while stateless APIs re-send growing history each turn, so cumulative input tokens grow quadratically; and repeatedly patching instructions for edge cases over-fits prompts, trapping agents in hesitant re-inspection loops, unproductive deliberation turns, and cascading execution errors. Post-hoc compressors like SkillReducer miss the point because they trim static instructions (−27% input) without shortening runtime reasoning or actions (+1.7% output). EfficientSkill therefore splits optimization into unconstrained failure-repair first, then accuracy-guarded pruning under a ≥ 0.90 A* gate. See [[wiki/01-problem-and-motivation|Problem and Motivation: Token-Inefficient Skill Optimizers]].

### Q2. How does Algorithm 1 learn the token-efficient skill S* = (I*, T*)?

> [!tip]- Answer
> A skill pairs prompt instructions I with workspace utilities T whose function bodies cost zero prompt tokens, leaving only compact call signatures in I. Phase 1 (REPAIR) starts from seed S0 and fixes failed rollouts with no token penalty, committing only when validation pass rate A(S') exceeds the anchor A*; Phase 2 (PRUNE) warm-starts from that anchor, tightens prose, bounds turns, and adds compilation-checked utilities, committing only if accuracy stays above αA* with output tokens dropping by ≥ δ (plus Pareto or accuracy-gain commits). Penalizing tokens from S0 is avoided because it suppresses the exploratory instructions an agent needs to learn an unfamiliar task first. See [[wiki/02-algorithm-and-method|Algorithm 1: EfficientSkill Sequential Optimization]].

### Q3. What are the headline test results across the 12 model–benchmark pairs?

> [!tip]- Answer
> EfficientSkill cuts output tokens on 11 of 12 configurations (38–80% on 9 of 12) while raising four-model mean test accuracy on every benchmark: MATH-500 81.1% → 82.8%, ALFWorld 87.9% → 89.0%, and SpreadsheetBench 62.9% → 70.4%. The largest gains are on SpreadsheetBench, where Gemini 3.8 Flash rises +14.3 points (58.2% → 72.5%) and Grok 4.1 Fast +17.5 points (57.5% → 75.0%) by curbing timeouts and premature exits. Shorter SKILL.md files, populated tools.py helpers, and fewer turns also cut billed input tokens 8–66% and lower serving cost on all 12 pairs. See [[wiki/03-main-results|Main Results: Test Pass Rate]].

### Q4. How much does SKILL.md shrink, and what are the four practical takeaways?

> [!tip]- Answer
> SKILL.md word counts fall well below EvoSkill levels on every pair, e.g. ALFWorld 1,175 → 500 (Opus) and SpreadsheetBench 1,271 → 521 (Gemini), with input-token cuts up to 65.6% and serving-cost cuts up to 67.3%. The paper's four rules are: get the skill working before compressing (unconstrained repair to A*, then prune under ≥ 0.90 A*); move repeated code into helper scripts; cap output tokens to curb multi-turn drift; and re-optimize per target model since skills adapt to each model's verbosity and error profile. Guarded pruning gates on pricing-agnostic output tokens, not provider-specific dollar cost, which is the stated limitation. See [[wiki/04-skill-size-analysis|SKILL.md Size Analysis: EvoSkill Words vs EfficientSkill]].

### Q5. What prior work does the paper build on, and how is evaluation frozen?

> [!tip]- Answer
> The bibliography contrasts reflective skill optimizers (DSPy, Reflexion, Voyager, SWE-agent), token/compression work (LLMLingua-2, Chain of Draft, CodeAgents, CROP), skill-memory work (SkillsBench, GRASP, SkillOpt, Agent Workflow Memory, TroVE), and multi-turn reliability context (Laban et al. on getting lost in multi-turn conversation, MINT, ALFWorld, harness token-economics). Appendix Table 3 freezes 1,198 unique tasks with 20%/10%/70% train/val/test splits (seed 42): 400-task SpreadsheetBench-Verified, first 80/40/280 of shuffled MATH-500, and 398 ALFWorld games balanced across all 6 task types. Verifiers are deterministic and binary: SymPy match with 3 s timeout, per-step simulator goal checks, and cell-by-cell cached-value match (|va − vg| < 10−4 for floats). See [[wiki/05-related-work-and-references|Related Work and References (with Evaluation Setup Appendix)]].

### Q6. How does the stateless evaluation loop and optimization schedule work?

> [!tip]- Answer
> All four models run in the same stateless multi-turn loop rather than vendor CLI agents, with turn caps of 10, 25, and 20 on MATH-500, ALFWorld, and SpreadsheetBench; SKILL.md is the system prompt while tools.py sits on disk, and each turn re-sends action–observation history with exact token logging. Training uses mini-batches of B = 8 for up to 10 epochs with four validation checkpoints per epoch, patience of 6 checkpoints, and a Claude Opus 5.5 meta-optimizer (5,000-token cap) proposing a JSON skill edit after every batch, with invalid tools.py drafts discarded by bytecode compilation check. Phase 2 commits only on token reduction or accuracy gain above the discrete floor Afloor (e.g. 15/40 = 37.5% for Gemma on SpreadsheetBench), while pruning directly from seed S0 stalls and reverts to S0. See [[wiki/06-evaluation-environments|Stateless Evaluation Environment]].

### Q7. What do the N=40 validation ablations show about where savings come from?

> [!tip]- Answer
> From a 20-word seed, unconstrained EvoSkill grows SKILL.md to 908–1,521 words with empty tools.py, while EfficientSkill holds the same validation pass rate with 521–785 words plus 241–554 lines of tools.py and lower validation output tokens. Writing per-episode output as Eout = Tbar · n (mean turns times tokens per turn) shows savings come mostly from shorter turns with fewer turns on top, e.g. Opus on MATH-500 keeps 1.00 turn but cuts 426 → 102 tokens/turn (−76.0%). The one exception is Gemma on ALFWorld, where output grows +4.4% because tokens/turn rise even as turns fall — yet shorter instructions still cut billed input tokens 36.9% and serving cost 36.7%. See [[wiki/07-validation-ablations|Validation Ablations (N=40)]].

### Q8. What do the cross-model cost tables and break-even analysis say?

> [!tip]- Answer
> On ALFWorld, EfficientSkill cuts standard per-episode cost 64.6% on Opus ($0.57438 → $0.20337) and 67.3% on Gemini, but only 15.2% on Grok and 36.7% on Gemma; on SpreadsheetBench it lowers cost on all four models, up to −64.2% on Gemma. Savings persist under prefix caching (31–75% on 10 of 12 pairs) because pricier output tokens and newly appended observations stay uncached. Table 9 converts Phase 2 spend into payback: break-even needs 257–2,063 standard episodes on 10 of 12 pairs (734–2,860 under provider caching), with Phase 1 discovery cost shared identically with EvoSkill. See [[wiki/08-alfworld-cross-model-results|ALFWorld Cross-Model Results]].

### Q9. What are the 5 mandatory execution rules in the learned Gemini SpreadsheetBench skill?

> [!tip]- Answer
> The EfficientSkill package shrinks SKILL.md 1,271 → 521 words (59% smaller) and adds a 241-word tools.py where EvoSkill left it empty, lifting accuracy 58.2% → 72.5% with 37.5% fewer output tokens. Its five rules are: every turn must contain a single executable Python block; target 1–2 turn completion (inspect-compute-save-verify, then SUBMIT: DONE); apply macro/VBA instructions directly in Python; write computed static values, not formulas, since openpyxl-written formulas read back as None; and never open workbooks with data_only=True when saving edits. EvoSkill's tools.py stays empty partly because bloated SKILL.md drafts crowd out the trailing tools_py JSON field under the shared 5,000-token meta-optimizer cap. See [[wiki/09-learned-skill-mandatory-rules|Learned Skill: Mandatory Execution Rules]].

### Q10. What core execution patterns and package structure does the learned spreadsheet skill use?

> [!tip]- Answer
> The skill encodes four reusable patterns: header/lookup matching via norm() in Python dicts instead of un-evaluated Excel formulas; min/max filtering with safe float parsing and delimiter-joined matches; reverse-order row iteration (range(ws.max_row, 0, −1)) to avoid index shifting; and group aggregation with rank computation written directly to cells. The Opus package pairs a 785-word SKILL.md with a 554-word tools.py in a strict 3-turn loop (dump → single compute/write/verify script with check_examples → SUBMIT: DONE), finishing 93.2% of test tasks in 3 turns at 88.6% accuracy with −48.1% output tokens. See [[wiki/10-learned-skill-core-patterns|Learned Skill: Core Execution Patterns]].

### Q11. How does the ALFWorld efficient skill achieve a 79.7% output-token cut?

> [!tip]- Answer
> Because ALFWorld agents issue short text commands rather than Python code, the skill keeps tools.py empty (0 words) and compresses SKILL.md to 656 words of search order and object aliases, cutting output 5,704 → 1,155 tokens at 93.6% test accuracy. The minimal-turn policy outputs exactly one valid action per turn with at most one line of thought: Turn 1 goes to countertop 1, state changes (heat/cool/clean) happen in place right after take, then go to the destination and put immediately. Efficiency rules forbid exploratory turns, demand short prints, and allow nothing after the save except SUBMIT: DONE. See [[wiki/11-efficiency-analysis|Efficiency]].

### Q12. Which failure modes does EfficientSkill fix, and what do the paired trajectories show?

> [!tip]- Answer
> The skill adds narrow rules — lamp tasks go straight to diningtable, two-object goals fetch a second only if needed, "you can't see any X" means it does not exist, and failed puts follow a one-pass ladder with a ~12-turn budget — that eliminate wandering and retry loops. On SpreadsheetBench it cuts Gemini unexecuted turns 26.1% → 14.1% with 60% fewer 20-turn timeouts, and Grok unsaved exits 51/280 → 9/280; on the spoon-on-table task, alias matching plus start-at-countertop-1 finishes in 5 turns vs 21 (−96.3% output); on MATH-500 it shifts models from code retries to direct Turn-1 symbolic derivation. Paired trajectories (e.g. Task 15380: 20-turn fail vs 6-turn pass) show mandatory-code rules catching bugs early instead of stalling in prose-only turns. See [[wiki/12-learned-skill-special-patterns|Learned Skill: Special Patterns and Edge Cases]].

### Q13. Evaluation: Your team runs a multi-turn document-editing agent with rising serving bills — should you adopt EfficientSkill's two-phase recipe, and what should you verify first?

> [!tip]- Answer
> Recommend adopting it, because guarded pruning cut output tokens on 11 of 12 pairs (up to 80%) while raising mean accuracy on all three benchmarks — efficiency acted as regularization, not a trade-off — and Phase 2 spend pays back within roughly hundreds to a few thousand deployment episodes. Insist on the order: run unconstrained repair to an accuracy anchor first, since pruning directly from the seed stalls and reverts, then prune under a validation gate, re-optimizing per model because skills adapt to each model's verbosity and error profile. First verify your setting has the same cost structure (expensive output tokens plus replayed history) and that your verifiers are deterministic, since the gates and break-even math depend on them. See [[wiki/04-skill-size-analysis|SKILL.md Size Analysis: EvoSkill Words vs EfficientSkill]].
