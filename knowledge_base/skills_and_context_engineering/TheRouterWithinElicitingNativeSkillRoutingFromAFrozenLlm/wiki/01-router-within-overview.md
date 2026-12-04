> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The Router Within: Overview and Gavel Framing
**In one sentence:** The frozen agent LLM already carries the skill-routing signal in its own forward passes, so Gavel (Glance And Verdict from a frozen LLM) routes with only two trained linear maps and no skill text in context, outperforming progressive-disclosure and 1.2B–16B-parameter retrieve-and-rerank pipelines by up to 13.4 points on written tasks and up to 21.9 points mid-rollout on Qwen3-32B.
## Key points
- Skill choice is load-bearing: a well-chosen skill improves task performance while an ill-suited one leaves it worse off than no skill at all, and the choice hardens as public libraries reach tens of thousands of entries.
- Progressive disclosure (Claude Code, Codex) preloads every skill's name and description into the system prompt, so metadata crowds the context in proportion to the library; Codex caps skill metadata at 2% of the context window and routing accuracy still decays logarithmically with the number of skills.
- Retrieve-and-rerank (embedding model + reranker) keeps the context clean but moves selection outside the agent's capability, judging what a task needs less reliably than the agent LLM itself, especially amid noisy mid-rollout context, and it does not improve as the agent does.
- Gavel's glance scores the full library by matching the task's mid-layer states against a compact bank built by one forward pass per skill at installation, with the query map and key map as the only trained parameters (7.9M in total on Qwen3-32B).
- The verdict resumes each shortlisted skill's installation forward pass with the task appended and reads the model's own likelihood (how strongly the skill primes the task) plus its yes/no log-odds judgment, fusing glance + likelihood + judgment as a product of experts because all three read as the same log posterior of skill given task.
- Trained once on synthetic SkillRet query–skill pairs, Gavel transfers zero-shot to three public benchmarks plus the new 372-trajectory SkillTraj benchmark, leading the strongest 1.2B–16B pipeline by 13.4 points on SRA-Bench and 8.6–21.9 points across SkillTraj's four noisy multi-turn scenarios.
- In a bash-agent harness on Skill-Use, Gavel lets the 32B Qwen3-32B trigger the right skill more often than models of up to 1.6T parameters in Codex, and routing accuracy improves as the backbone does.
---
## Paper header
**Covers:** arXiv preprint header, pp. 1–2 (Abstract + §1 Introduction + Fig. 1)

| Field | Value (verbatim) |
|---|---|
| Title | The Router Within: Eliciting Native Skill Routing from a Frozen LLM |
| Authors | Ruishuo Chen, Xun Wang, Yu Chen, Zhuoran Li, and Longbo Huang |
| Affiliation | Institute for Interdisciplinary Information Sciences, Tsinghua University |
| Correspondence | longbohuang@tsinghua.edu.cn |
| Identifier | arXiv:2609.15982v2 [cs.LG] 28 Sep 2026 |

> "Skills extend an LLM agent beyond its parametric knowledge, and the gain they promise rests on picking the right one."
> "We show that the frozen agent LLM already carries the routing signal in its own forward passes, and that two linear maps suffice to read it out with no skill text in the context."

## The routing problem
A skill packages instructions, scripts, and reference files in a `SKILL.md` document that the agent loads into its context when a task calls for it. Selecting the right skill from a large library is described as the central problem because libraries reach tens of thousands of entries and a wrong skill is worse than none.

## Three designs (Figure 1)

| Design | Where selection happens | Context cost | Selector |
|---|---|---|---|
| (a) Progressive disclosure | Inside context: preloads every skill's name + description, agent LLM picks one to read in full | Metadata crowds the context; agent attention spreads over every skill | The agent itself; no extra model |
| (b) Retrieve-and-rerank | Outside context and outside agent: embedder + reranker select, only chosen skill injected | Context stays clean | Extra serving models beside the agent |
| (c) Gavel (ours) | Outside context but with agent capability: glance over whole library via one mid-layer state + two linear maps, then verdict on shortlist in full | Context stays clean; no skill text until a skill is chosen | Frozen agent LLM itself; only two linear projections |

> "Selection inside the context thus taxes the agent, yet an external model does not understand tasks and skills as well as the agent does. Can a router, then, select with the agent's capability but outside its context?"

Context-tax evidence given in chunk: metadata crowds the context in proportion to the library, degrading task work; Codex caps skill metadata at 2% of the context window and trims the rest; routing accuracy still decays logarithmically with the number of skills; judging each skill by a summary omits much of what selection depends on.

## Gavel: glance and verdict
Gavel draws every routing signal from the frozen agent LLM's own forward passes with only two linear projections:

- **Glance (factorized, whole library):** grafts a new attention head onto the model. A query map reads each task token's state at a mid layer; a key map reads each skill token's state there at installation. Both are trained contrastively so a task token's strongest match lands on a skill that serves it. Each task token votes for the skills it matches best, so its few decisive tokens are not averaged away. Cost for a new skill: one forward pass and no training.
- **Verdict (full attention, shortlist only):** full attention over skill + task captures subtler inferences the factorized head misses, but costs one forward pass per candidate, so it is spent on the glance's shortlist alone. For each candidate it resumes the installation pass with the task appended and reads both priming likelihood and log-odds serve/don't-serve judgment. The three signals fuse as a product of experts (Hinton, 2002): glance contrastively, likelihood generatively, judgment discriminatively, each as the same log posterior of skill given task.

Background claim in chunk: as the LLM decodes, intermediate layers compress input semantics but entangle them with next-token prediction, so no native read-out ranks skills (Appendix A) — hence the trained maps.

## Instantiation and evaluation setup
- Backbone: Qwen3-32B; two projections total 7.9M parameters, trained once on synthetic query–skill pairs of SkillRet (Kang et al., 2026).
- Evaluation: three public skill-selection benchmarks (differ in query author, document genre, library scale; all hand the router a written task) plus SkillTraj, a new benchmark of 372 simulated agent trajectories scoring each router at the mid-rollout moment under four noisy multi-turn scenarios.
- Headline results stated in this chunk: outperforms progressive disclosure given a well-chosen shortlist of twenty skills and retrieve-and-rerank pipelines adding 1.2B to 16B external parameters; leads strongest pipeline by 13.4 points on SRA-Bench and 8.6–21.9 points across SkillTraj; ablating any design choice costs accuracy; routing improves as backbone does; on Skill-Use (Han et al., 2026) in a bash-agent harness, Qwen3-32B + Gavel triggers the correct skill more often than frontier models up to 1.6T parameters in Codex. Contributions list begins at end of chunk (cut off).

**Covers:** arXiv:2609.15982v2 header, Abstract, §1 Introduction (pp. 1–2) and Figure 1 caption; instantiation/evaluation preview lines 107–119.
