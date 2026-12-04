---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Agent Skills in 2026: A Survey from SKILL.md to On-Demand Loading,

### Q1. What are the three kinds of "skill" in the survey, and how do they convert into each other?
> [!tip]- Answer
> Document skills are SKILL.md directories with optional scripts/, references/, and assets/; code skills are Python procedures issuing low-level actions as in CodeHack for NetHack; parameter skills are capabilities in weights such as one LoRA adapter per task in READ.
> They interconvert: documents compile into state machines in HEXIS, become training environments and trajectories in SkillGym, or get rebuilt alongside the policy in RLHarness, while the survey mostly follows document skills through a write→install→select→execute→learn→accept→govern lifecycle. See [[wiki/01-first-three-kinds-of-skill|Three kinds of skill]].

### Q2. What does the agentskills.io SKILL.md format require, and how is loading staged?
> [!tip]- Answer
> Only name (1–64 characters, lowercase letters, digits, hyphens, matching the parent directory) and description (1–1024 characters stating what the skill does and when to use it) are required, with optional license, compatibility, metadata, and experimental allowed-tools.
> Startup loads only name plus description at about 100 tokens per skill, activation loads the full SKILL.md recommended under 5000 tokens and 500 lines, and scripts/, references/, and assets/ load only as needed with references one level deep. See [[wiki/01-first-three-kinds-of-skill|Three kinds of skill]].

### Q3. What did SkillSpector find in the wild, and what five evidences does NVIDIA's Trust Pipeline require?
> [!tip]- Answer
> SkillSpector's scan of a 31,132-skill subset found 26.1% with vulnerabilities and 5.2% with likely malicious intent across 71 patterns in 17 categories including prompt injection, exfiltration, and MCP tool poisoning, with a risk score above 51 meaning "do not install."
> The Trust Pipeline demands one evidence per question: SkillSpector report plus schema, license, PII, and Unicode checks for safety; semantic overlap for duplicates; sandboxed with/without runs recorded in BENCHMARK.md for usefulness; a skill card for what and who; and a detached signature skill.oms.sig proving what shipped is what was reviewed. See [[wiki/01-first-three-kinds-of-skill|Three kinds of skill]].

### Q4. How does progressive disclosure compare with eager loading, and why does SkillDelta say self-selection is not enough?
> [!tip]- Answer
> On a controlled retrieval task, eager full-text loading crashes on every rollout at library size 100, while progressive disclosure with frontmatter first and load_skill on demand saves 81.7% of tokens with Qwen3-14B at size 50 at the cost of more calls and slightly higher latency.
> SkillDelta shows descriptions plus self-selection solve findability but not worth: agents self-enable on over 91% of tasks in 14 of 15 panels, whereas paired with/without history beats random activation in all 15 settings by 4.3 points on average, 3.72 from allocation across task groups and only 0.61 from within-group selection. See [[wiki/01-first-three-kinds-of-skill|Three kinds of skill]].

### Q5. How do HEXIS and CodeHack take procedure out of per-step model inference, and what are the headline numbers?
> [!tip]- Answer
> HEXIS compiles a document skill into an extended finite state machine where knowledge stays in state-local instructions and ordering, branching, repetition, and termination become guarded transitions run by a runtime, beating Skill + ReAct by 16.2 points on average in 15 of 16 settings and cutting execution tokens 38.4%–88.9% with Qwen3.8-27B; rendering the same machine as text loses 16.8 success and 28.0 compliance points.
> CodeHack's 78 hand-written Python NetHack skills nearly triple zero-shot progression over 14 models while cutting inference cost 86% and tokens 74% through 5.1× fewer model calls, with mixed primitive-plus-skill control keeping 95% of progression at 2.3× cost and degrading less when a skill family is removed. See [[wiki/01-first-three-kinds-of-skill|Three kinds of skill]].

### Q6. How do SkillOpt, RLHarness, SkillGym, and READ make skills optimizable and trainable, and how do SkillEvoReg and SAGE gate acceptance?
> [!tip]- Answer
> SkillOpt treats a compact skill document as the trainable state of a frozen agent with edit size budgeted as a textual learning rate and candidates kept only on held-out gain, ranking best or tied-best across 7 models, 6 benchmarks, and Codex/Claude Code harnesses; RLHarness packs skills, protocols, demonstrations, and contracts into one versioned harness, rebuilding it after a first SFT + DAPO block so MetroMap rises 16.25% to 62.00% and TravelMap 27.50% to 50.00%.
> SkillGym converts registry document skills into 2,756 environments and 8,364 successful trajectories averaging 49 tool calls, with SFT lifting Qwen3.5-35B-A3B by 199 Elo and 19.10 points on Terminal-Bench 2.1; READ appends each new LoRA skill so it can read old skills' input subspaces but not write their output subspaces, folding the update into base weights with no inference overhead and beating same-adapter baselines by 20-plus points on SuperGLUE.
> SkillEvoReg regularizes automatic editing against skill-evolution overfitting with skill dropout, complexity-aware local regularization, and causal counterexample validation, shrinking count, tokens, and complexity in all five ContinualSkillBench domains; SAGE replaces the accept-if-aggregate-rises gate with item-by-item comparison, asymmetric regression penalties, and a one-sided paired test, cutting regression rates in 19 of 20 settings and holding the top final score in all 20. See [[wiki/02-learn-optimize-and-train-skills|Learn, accept, govern]].

### Q7. What 16 references ground the survey's claims?
> [!tip]- Answer
> The list holds 2 agentskills.io specification pages, 1 addyosmani/agent-skills community README, 1 TechCrunch press report by Sarah Perez on Gems migrating to skills dated 2026-09-28, 2 NVIDIA trust pages for SkillSpector and the Trust Pipeline, and 9 standalone arXiv papers plus 1 Microsoft SkillOpt project page tied to arXiv:2605.23904.
> The nine arXiv papers run from SkillGym at arXiv:2609.27717 to SAGE at arXiv:2609.36043, with seven carrying September-2026 2609.* identifiers whose titles and links the chunk records verbatim. See [[wiki/03-references|References]].

### Q8. Should a team maintaining an internal skill library adopt progressive disclosure, with/without gating, runtime control, and statistical acceptance gates?
> [!tip]- Answer
> Yes: default to progressive disclosure instead of full loading, require sandboxed with/without BENCHMARK.md evidence and paired history before admitting or auto-enabling a skill, move hard-ordering procedures into a runtime or script with regression-trace replay, and gate automatic edits with item-by-item paired tests plus count, token, and complexity budgets under versioning, ownership, and signatures.
> The caveats are that most supporting papers are late-September 2026 unreviewed preprints with incomparable benchmarks, compiled machines and optimized skills depend on strong models, and a clean security scan does not prove usefulness, so reproduce gains on the team's own tasks and rerun comparisons after each base-model upgrade. See [[wiki/02-learn-optimize-and-train-skills|Learn, accept, govern]].
