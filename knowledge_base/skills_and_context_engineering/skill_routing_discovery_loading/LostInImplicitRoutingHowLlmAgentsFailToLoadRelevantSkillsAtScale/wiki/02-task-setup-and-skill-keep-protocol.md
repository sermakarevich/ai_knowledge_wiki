> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task Setup and Skill-Keep Protocol: Controlled Test for Skill Routing
**In one sentence:** Keeping golden skills fixed per task while varying only the number of added irrelevant skills from 0 to 1,000 reveals skill routing collapse under implicit routing — loaded-skill recall falls from 73.6% to 27.4% and zero-load rate rises from 9.3% to 51.6% — even though the same models retain 73.9% selected-skill recall when choosing skills without execution.
## Key points
- For each task the golden skills are kept fixed and only the number of added irrelevant skills is varied, so the installed library is Ss = G ∪ Ds with Ds sampled independently of the task.
- As irrelevant skills grow from 0 to 1,000 under implicit routing, loaded-skill recall drops from 73.6% to 27.4% and the zero-load rate rises from 9.3% to 51.6%, with agents loading fewer skills or none at all.
- Agents occasionally load non-golden alternatives, but too rarely to explain the collapse, which is substitution failure rather than loading fewer or no skills.
- The same models retain 73.9% selected-skill recall when asked only to choose skills from the full library, so relevant skills remain recognizable but are lost when routing becomes a subtask of execution.
- End-to-end Pass@3 falls less sharply, from 51.6% to 38.6%, because strong agents can sometimes solve around missing skills, so task success alone can make a failing skill system look healthy.
- Explicit routing adds a preselection step where a preselector receives the task and metadata and exposes only a compact subset to the executor, which still follows progressive disclosure and must open a skill before using it.
- Diagnosis-only explicit routing tests whether needed skills are recognizable without execution via selected-skill recall, while preselection-plus-execution also narrows the executor's library and is measured by loaded-skill recall and task success.
---
## Skill routing collapse finding
The chunk reports that with golden skills installed but irrelevant skills added, agents increasingly load fewer skills or none at all. Exact numbers given:
- Loaded-skill recall under implicit routing: 73.6% (0 distractors) to 27.4% (1,000 distractors).
- Zero-load rate: 9.3% to 51.6%.
- Selected-skill recall when asked only to choose: 73.9%.
- End-to-end Pass@3: 51.6% to 38.6%.

Three contributions claimed in the chunk:
- Identify and measure skill routing collapse: growing libraries make agents load fewer or no skills, rather than substitute other skills for golden ones.
- Compare LLM, retrieval, and hybrid preselection on libraries of up to 10,000 added skills, and derive scale-dependent recommendations together with token, coverage, and latency costs.
- Show that irrelevant descriptions suppress skill loading and that selecting skills while solving the task makes selection less reliable, revealing semantic and instruction interference beyond context growth alone.

## 2 A Controlled Test for Skill Routing
**Covers:** Section 2 header.

## 2.1 Task setup
Each task is represented as τ = (I, F, V, G): instruction I, workspace F, executable verifier V, and the set G of relevant (golden) SkillsBench skills. A run succeeds only if V passes after the agent finishes; no LLM judge is used. With s added irrelevant skills, the installed library is Ss = G ∪ Ds, where Ds is sampled independently of the task. Varying only s tests whether an agent can still find and load the needed skills as the metadata list grows (Figure 2).

## 2.2 Routing strategies
Under implicit routing, the executor sees the metadata of all skills in Ss and decides during execution whether to open any skill. Explicit routing adds a preselection step: a preselector receives the task and the metadata and exposes only a compact subset to the executor, which still follows progressive disclosure and must open a skill before using it. Three preselectors are compared:
- LLM preselection chooses directly from the full metadata list.
- RAG preselection retrieves skills by embedding similarity.
- Hybrid preselection retrieves candidates and lets an LLM make the final choice (pseudocode in Appendix K).

A no-skill baseline is also included.

Diagnosis versus mitigation:
- In routing-only diagnosis, the selector sees the task and the full library, including the same distractors as the executor, but only selects skills; selected-skill recall thus tests whether the needed skills are recognizable without task execution.
- In preselection-plus-execution, the executor then sees only the selected subset; loaded-skill recall and task success measure the practical benefit.
- The diagnosis changes only the objective, whereas the mitigation also narrows the executor's library.

## 2.3 Metrics
- Pass@3 is task success, computed with the standard unbiased estimator over repeated runs.
- Loaded-skill recall is |G ∩ L|/|G|, where L is the set of skills opened during execution.
- Zero-load rate is the percentage of runs with |L| = 0.
- Average skills loaded is the mean of |L|.
- For explicit routing, selected-skill recall is |G ∩ P|/|G|, where P is the preselected set.
- Appendix F reports precision, and Appendix I analyzes the loading of non-golden skills.

## 3 Main Findings — 3.1 Experimental setup
- SkillsBench tasks: SkillsBench (Li et al., 2026) provides task instructions, workspace files, executable verifiers, and task-specific golden skills; five tasks with infrastructure or environment problems are excluded and the remaining 82 are used (Appendices A and B).
- Run cost: under implicit routing, one run averages 15.3 minutes and 485k input tokens without irrelevant skills, rising to 17.0 minutes and 1.95M input tokens with 1,000.
- Skill libraries: more than 20,000 skills downloaded from a skill market in leaderboard order (sentence truncated in chunk).
- Figure fragment present in chunk describes Needle-in-a-Haystack Skill Scaling with Task Instruction held same across all scales, Golden Skills, Distractor Skills, Skill Inventory Size growing, Baseline Naive Exposure (no preselection) where agent sees ALL metadata (0 to 10k distractor skills) and loads wrong or no skills so loaded-skill recall and task pass rate drop, versus Single-Route Preselection (LLM preselection works well at 100/1k but fails at 10k context limit; RAG preselection works well at 100/1k, noisy retrieval and misses combos at 10k; Hybrid preselection).

**Covers:** Sections 2–3.1 plus introductory collapse numbers and Figure 2 / scaling-figure fragment as present in chunk 02-1-for-each-task-we-keep.md
