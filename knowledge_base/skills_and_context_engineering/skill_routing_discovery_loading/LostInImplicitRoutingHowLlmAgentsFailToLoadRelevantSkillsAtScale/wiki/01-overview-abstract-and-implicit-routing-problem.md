[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview: Abstract and the Implicit-Routing Problem
**In one sentence:** Reusable skills make LLM agents depend on implicit routing over skill metadata at execution time, and holding tasks and golden skills fixed while adding irrelevant skills causes routing collapse — loaded-skill recall falls and zero-loads rise — which explicit preselection largely recovers.
## Key points
- Reusable skills let agents load task-specific instructions on demand but make execution depend on implicit routing over skill metadata.
- The experiment holds SkillsBench tasks and their golden skills fixed while adding irrelevant skills to test whether the design scales.
- With 1,000 irrelevant skills, loaded-skill recall falls from 73.6% to 27.4% and the zero-load rate rises from 9.3% to 51.6%.
- Explicit selection from the same library retains 73.9% recall, recovering much of the missing skill recall.
- Loading other (plausible alternative) skills is too rare to explain the recall decline; agents increasingly load fewer or no skills at all.
- Masking only the descriptions of irrelevant skills largely restores skill loading, pointing to semantic interference from descriptions.
- Explicitly asking agents to plan skill use still yields lower recall than preselection when metadata is intact, pointing to instruction interference when skill choice competes with task execution.
- Public skill libraries are scaling fast — 2,179 listed skills on January 16, 2026 and 40,285 on February 5 (Ling et al., 2026) — making selection a scaling problem.
---
## Abstract: skill routing collapse
**Covers:** Title, authors, arXiv:2610.18522v1 [cs.AI] 13 Oct 2026, Abstract

Title: "Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale" by Jinlin Liu (The University of Hong Kong) and Wei Chen / Xiaojin Zhang (Huazhong University of Science and Technology, corresponding authors).

Core claim (paraphrased from abstract): reusable skills let LLM agents load task-specific instructions on demand, but they make execution depend on implicit routing over skill metadata; testing with SkillsBench tasks and golden skills fixed while adding irrelevant skills shows agents increasingly load fewer or no skills even though relevant skills remain available.

Exact numbers from abstract:

| Condition | Metric | Value |
|---|---|---|
| Baseline (no added irrelevant skills, implied) | loaded-skill recall | 73.6% |
| With 1,000 irrelevant skills | loaded-skill recall | 27.4% |
| Baseline | zero-load rate | 9.3% |
| With 1,000 irrelevant skills | zero-load rate | 51.6% |
| Explicit selection from same library | recall | 73.9% |

Additional abstract findings:
- "Loading other skills, including plausible alternatives to golden skills, is too rare to explain this decline."
- "Masking only the descriptions of irrelevant skills largely restores skill loading."
- "Yet with the metadata intact, explicitly asking agents to plan skill use still yields lower recall than preselection."
- Diagnosis: "semantic interference from descriptions and instruction interference when skill choice competes with task execution."
- Mitigation evaluated: "explicit preselection as a practical mitigation, including its coverage and latency trade-offs."
- Code: https://github.com/jinlinll/lost-in-implicit-routing

## Figure 1: direct exposure vs preselection
**Covers:** Figure 1 caption and diagram labels

Figure 1 is titled "Lost in implicit routing" with caption: "The relevant skills remain installed, but as irrelevant skills grow, agents increasingly fail to load them during implicit execution. Explicit routing recovers much of the missing skill recall."

Two paths contrasted:
- Direct Exposure (No Preselection): Task Instruction + Large Skill Library → Agent Execution → Loaded Skills ("Loaded incorrect skills ... or even no skills at all") → Task Failure / Low Skill Recall / Low Success Rate.
- Preselection: Task Instruction → Preselector (Filtering) over "10k Skills" → Candidate set → Agent Execution → Loaded Skills from candidate set ("Loaded correct skills") → Task Completion / Higher Skill Recall / Higher Success Rate.

## Introduction: implicit routing under progressive disclosure
**Covers:** Introduction opening paragraphs (partial)

Context: "Large language model (LLM) agents now operate tools and files to complete multi-step workflows in software engineering, data analysis, document processing, and personal assistance (Yao et al., 2023; Liu et al., 2024b; Wang et al., 2024)."

Motivation: "Such agents need reusable procedures: a plotting routine, code-audit workflow, spreadsheet operation, or domain-specific calculation should not be rediscovered in every new task."

Definition used: "We use skills to mean Anthropic's Agent Skills, whose progressive-disclosure design works as follows: the model first sees only skill names and descriptions, and opens a full skill file only if it judges the skill relevant (Anthropic, 2026)."

Definition of implicit routing: "Routing is thus not a separate stage: the agent decides whether and which skills to load while planning actions, inspecting files, and solving the task. We call this execution-time selection implicit routing."

Trade-off stated: "It keeps long skill files out of context, but assumes that an agent can pick out the few relevant skills from many descriptions while simultaneously solving the task."

Scale evidence: "Agent skills package such procedures and their supporting resources into reusable modules (Anthropic, 2025; Zhang et al., 2025), and public skill libraries are growing quickly: one analysis reports 2,179 listed skills on January 16, 2026 and 40,285 on February 5 (Ling et al., 2026). Skill selection is therefore becoming a scaling problem."

Test setup (sentence fragment in chunk): "We test this assumption on SkillsBench (Li et al., 2026), which provides fixed task instructions, workspaces, verifiers, and relevant skills;".

**Covers:** Title/abstract chunk: implicit-routing problem statement and paper framing
