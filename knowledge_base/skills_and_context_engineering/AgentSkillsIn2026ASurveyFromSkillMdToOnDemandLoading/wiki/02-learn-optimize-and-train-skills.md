> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Learn: skills become things you optimize and train
**In one sentence:** Skills stop being hand-written static documents and become things you optimize and train — via document optimization (SkillOpt), harness–policy co-evolution (RLHarness), document-to-weight distillation (SkillGym), and weight-level composition (READ) — with evolution regularized and merges statistically gated (SkillEvoReg, SAGE) as platforms productize skills (Gems → skills).
## Key points
- SkillOpt treats a compact skill document as the trainable state of a frozen agent, budgeting edit size as a "textual learning rate" and keeping a candidate only if held-out validation improves; it is best or tied-best across 7 target models, 6 benchmarks and Codex/Claude Code harnesses, with GPT-5.5 in direct chat gaining 23.5 points on average [11].
- RLHarness packs skills, selection and execution protocols, few-shot demonstrations and task contracts into one versioned harness alternating with policy learning, rebuilding after a first SFT + DAPO block and running a second DAPO block; MetroMap rises from 16.25% to 62.00% and TravelMap from 27.50% to 50.00%, with all four tasks peaking only after reconstruction plus the second block [12].
- SkillGym converts a whole-workflow skill into a training environment from an online registry (12 categories, 63 subcategories), releasing 2,756 environments and 8,364 successful trajectories averaging 49 tool calls; under Claude Code, SFT lifts Qwen3.5-35B-A3B by 199 Elo on GDPval-AA v2 and 19.10 points on Terminal-Bench 2.1, and by 28.13 with skills / 12.38 without on SkillsBench v1.1 [13].
- READ adds a new LoRA skill without breaking old ones by rewriting each adapter into a balanced canonical form where a new skill can read old skills' input subspaces but cannot write into their output subspaces, training only the new coupling row and folding the composed update into base weights with no inference overhead; it beats the strongest same-adapter baselines by more than 20 points on SuperGLUE and more than 7 on the domain suite, with 72 of 92 sequential appends passing a preregistered reliability rule [14].
- SkillEvoReg treats automatic editing as overfitting ("skill-evolution overfitting") and borrows skill dropout, complexity-aware local regularization and causal counterexample validation (CCV); across five ContinualSkillBench domains skill count, tokens and complexity all fall — Finance 28 skills to 17, Mathematics tokens 21,952 to 16,368 — with held-out gains in four domains and Office dipping 82.49 to 81.05 [15].
- SAGE replaces the "accept if the aggregate validation score rises" gate with item-by-item comparison on identical validation items, asymmetric regression penalties and a one-sided paired test; across 5 benchmarks × 4 backbones (20 settings) regression rates fall in 19 and match in 1 — e.g. with DeepSeek-V4, LiveMath 36.5% to 0% and OfficeQA 42.8% to 0% — with the highest final score in all 20, e.g. LiveMath 34.15 to 48.78 [16].
- On September 28, 2026 (PDT), TechCrunch reported Google is shutting down Gemini's Gems (launched 2024) with automatic migration to skills from November 17, 2026, after which users type "/" in a task thread to pick a skill; the report does not say whether Gemini skills use the agentskills.io format [4].
---
## Learn: skills become things you optimize and train
### SkillOpt
- Frozen-agent setup: target model runs tasks with the current skill and records scored trajectories; an optimizer model analyzes success and failure minibatches separately and proposes add, delete, and replace edits [11].
- Edit size is budgeted — a "textual learning rate"; a candidate is kept only if held-out validation improves [11].
- Coverage: 7 target models, 6 benchmarks, and Codex and Claude Code harnesses, with SkillOpt best or tied-best in every setting; GPT-5.5 in direct chat gains 23.5 points on average [11].
- Export is a single `best_skill.md`, the only thing the target model reads at deployment; a SpreadsheetBench skill trained in Codex gains 31.8 in Claude Code [11].
- Ablation: removing the learning rate, rejected-edit buffer, or slow update lowers scores [11].
### RLHarness
- Question: "once RL changes the policy, does the old skill set still fit" [12].
- Method: build an initial harness and export version-aligned verified traces for SFT and a first DAPO block; then rebuild skills, protocols, and demonstrations from the new policy's successes and failures, and run a second DAPO block on the rebuilt program [12].
- Harness packs skills, selection and execution protocols, few-shot demonstrations, and task contracts into one versioned harness [12].
- Results: MetroMap and TravelMap accuracy rise from 16.25% and 27.50% to 62.00% and 50.00%; all four tasks peak only after reconstruction plus the second block [12].
- Limits: only two update cycles, and the MetroMap 62.00 comes from an earlier reconstructed branch; post-RL rewritten prompts transfer poorly across tasks with different rules [12].
### SkillGym
- Method: takes an online registry of human-written skills, organizes it into 12 categories and 63 subcategories, instantiates tasks from templates, verifies outcomes with code checkers, and keeps tasks that contrastive with/without runs show actually depend on the skill [13].
- Release: 2,756 environments and 8,364 successful trajectories averaging 49 tool calls [13].
- Results under Claude Code: SFT lifts Qwen3.5-35B-A3B by 199 Elo on GDPval-AA v2 and 19.10 points on Terminal-Bench 2.1; on SkillsBench v1.1 it gains 28.13 with skills and 12.38 without [13].
- Note: without skills, the trained model beats the skill-assisted base under both harnesses; RL training is listed as future work [13].
### READ
- Question: how to add a new LoRA skill without breaking old ones [14].
- Mechanism: each adapter is rewritten into a balanced canonical form that preserves its update exactly, and coupling grows one way only: a new skill can read old skills' input subspaces but cannot write into their output subspaces; each append trains only the new skill's coupling row [14].
- The composed update folds into base weights with no inference overhead [14].
- Results: beats the strongest published baselines built from the same adapters by more than 20 points on SuperGLUE and more than 7 on the domain suite; 72 of 92 sequential appends pass a preregistered reliability rule [14].
- Weak spot is BBH, where all eight terminal losses occur, which the authors attribute to the new skill learning too little rather than old skills being damaged [14].
### Analysis: where a skill lives has forked
- "SkillOpt keeps it in a document; RLHarness keeps it in both document and weights, evolving together; SkillGym converts documents into weights; READ composes directly in weights."
- "The choice depends on whether you need skills to be readable, auditable, and reversible — documents give all three, weights none."
## Accept: regularize evolution, gate merges statistically
### SkillEvoReg
- Problem: "skill-evolution overfitting: locally useful edits pile up into redundant or task-specific instructions, and new edits break behavior that worked" [15].
- Tools borrowed from neural-network training: skill dropout (perturbing update generation), complexity-aware local regularization (limiting needless structural growth), and causal counterexample validation, CCV (targeted tests for regressions a candidate may introduce), keeping each system's native updater and evaluator [15].
- Results across five ContinualSkillBench domains: skill count, tokens, and complexity all fall — Finance from 28 skills to 17, Mathematics skill tokens from 21,952 to 16,368 [15].
- Held-out performance improves in four domains; Office dips from 82.49 to 81.05 [15].
### SAGE
- Problem with current gate: self-evolving loops like SkillOpt have carefully engineered optimizers, yet the gate still says "accept if the aggregate validation score rises" [16].
- Two problems: "the aggregate can rise while already-solved items break, causing permanent regressions; and the best observed score on a finite, noisy validation set is biased upward — the Optimizer's Curse" [16].
- Fix: compares current and edited versions item by item on identical validation items, penalizes regressions asymmetrically, and applies a one-sided paired test, committing only when wins are statistically reliable against losses [16].
- Results under equal budgets across five benchmarks and four backbones (20 settings): regression rates fall in 19 and match the baseline in 1 — with DeepSeek-V4, LiveMath from 36.5% to 0% and OfficeQA from 42.8% to 0%; SAGE also has the highest final score in all 20, lifting LiveMath from 34.15 to 48.78 [16].
- "The site's RSI survey also asks what gets modified and who signs off."
### Analysis
- "HEXIS's replay of all accepted traces, SkillOpt's held-out validation, SkillEvoReg's CCV, and SAGE's paired test are four strengths of one thing: regression testing, applied to artifacts written in natural language."
## Govern: platforms fold skills into products
- "On September 28, 2026 (PDT), TechCrunch reported that Google is shutting down Gemini's Gems — launched in 2024 for building custom task assistants — and that from November 17, 2026, Gems migrate automatically to skills usable across different AI tasks; users need do nothing, and Gems work until then" [4].
- "Afterward, users type / in a task thread to pick a skill; TechCrunch says engineers, not regular users, tend to prefer that interface" [4].
- "The report does not say whether Gemini skills use the agentskills.io format; I won't guess."
- Analysis: "This shows direction: 'instructions customized for a task' is moving from a standalone product feature to a reusable capability unit that, like a dependency package, needs versions, owners, and retirement."
- "NVIDIA's skill card — owner, license, use case, deployment geography, output shape, risks [6] — is what that management layer looks like."
## Comparison table
| Stage | Work | Problem solved | Key evidence | Limits |
|---|---|---|---|---|
| Write | agentskills.io spec [1][2] | Common directory and frontmatter; progressive disclosure | Spec; skills-ref validate | Discovery, not execution |
| Install | SkillSpector + Trust Pipeline [5][6] | Risk scan, dedup, measured gain, signing | 26.1% of 31,132 sampled skills vulnerable, 5.2% likely malicious | Clean scan ≠ safe; semantic scan optional |
| Select | Progressive Disclosure [7] | Library no longer fits | Eager crashes on all rollouts at N=100; up to 81.7% tokens saved | One skill per task; slightly higher latency |
| Select | SkillDelta [8] | Relevant ≠ helpful | Beats random activation in 15/15, +4.3 points | Needs paired history; gain mostly between groups |
| Execute | HEXIS [9] | Deviation from re-deriving the procedure | +16.2 points, 15 of 16 settings | Uncovered branches missing |
| Execute | CodeHack [10] | Primitive actions too costly | ~3× progression, −86% cost | Hand-written code library; abstractions leak |
| Learn | SkillOpt [11] | Hand-written skills not good enough | Best or tied-best, 7 models × 6 benchmarks | Only as good as the held-out gate |
| Learn | RLHarness [12] | Fixed skill bank lags evolving policy | All four tasks peak after reconstruction | Two update cycles |
| Learn | SkillGym [13] | Skills read at inference never become capability | +19.10 points on Terminal-Bench 2.1 after SFT | SFT only; RL future work |
| Learn | READ [14] | Interference when combining LoRA skills | 20+ points over best baseline on SuperGLUE | Parameter skills; fails on BBH |
| Accept | SkillEvoReg [15] | Evolution overfitting, bloat | Count, tokens, complexity down in all five domains | Small drop in one domain |
| Accept | SAGE [16] | "Merge if aggregate rises" admits regressions | Regression rate lower in 19 of 20 | Commits a subset of baseline edits |
| Govern | Gems → skills [4] | Custom assistants become reusable capabilities | Auto-migration from Nov 17 | Format not reported |
## Cross-cutting observations (Analysis)
- "Knowledge and control are separating. HEXIS gives control flow to a runtime, CodeHack gives local decisions to code, RLHarness versions selection and execution protocols. 'What to know' and 'in what order to act' are increasingly stored apart."
- "Findable, relevant, and useful are different. Progressive disclosure solves findable; SkillDelta shows relevant is not helpful; NVIDIA says a skill can pass security and still hurt. Useful is what counts."
- "With-versus-without is the common yardstick. SkillGym filters tasks with it, SkillDelta predicts gains with it, NVIDIA's tier three decides shipping with it. Without such data, 'this skill works great' is just the author's claim."
- "Skills look like software artifacts. Versions (RLHarness), regression tests (HEXIS, SAGE), complexity budgets (SkillEvoReg), dependency declarations, signatures (NVIDIA) — the supply-chain toolkit is moving over."
- "The evidence is early. Most papers are unreviewed preprints; HEXIS machines are compiled by a strong model, and SkillOpt says a stronger optimizer gives the largest gains [9][11]. Reproduce comparisons on your own tasks before quoting improvements."
## Checklist for teams maintaining a skill library
- Write: description says what and when, with task keywords; name matches the directory; run skills-ref validate before committing [1].
- Keep SKILL.md under 500 lines; move long references to references/, one level deep [1].
- Declare shared files explicitly; check a skill is complete when installed alone [3].
- Install: statically scan third-party skills before install, and record whether a semantic scan ran [5].
- Every skill has an owner, license, and risk statement — a skill card [6].
- Sign releases; have CI verify signatures before install [6].
- Check for overlap with existing skills before admitting one [6].
- Select: default to progressive disclosure, not full loading [7].
- Keep paired with/without evaluations for frequent skills; don't look only at success with the skill [8].
- Don't treat "the model wants to use it" as evidence it helps [8].
- Execute: for skills with hard ordering rules (validate before submitting), consider moving control flow into a runtime or script [9].
- For code skills, keep a path down to low-level operations [10].
- Learn and accept: bound edit size in automatic optimization; keep rejected edits [11].
- Before merging, compare versions item by item on the same validation set and track regressions separately, not just the aggregate [16].
- Keep historical trajectories for regression replay [9].
- Set count and token budgets for the library; merge redundant skills periodically [15].
- Analysis: "After a base-model upgrade, rerun comparisons to confirm skills still help — RLHarness suggests skills and their model go stale together [12]."
- Govern: version skills and review changes; announce migrations and retirements with a transition period — Gemini announced first and migrates on a set date [4].
## What this post does not cover
- "Only material whose primary source I read. The SkillsBench figure (curated skills lifting average pass rate from 33.9% to 50.5% on 87 tasks) is cited via HEXIS [9]; I did not read the original and treat it as background. Skills versus MCP, real client support for allowed-tools, and skill-marketplace economics are not covered."
**Covers:** Learn (SkillOpt, RLHarness, SkillGym, READ) + Accept (SkillEvoReg, SAGE) + Govern (Gems → skills) + Comparison table + Cross-cutting observations + Checklist + What this post does not cover
