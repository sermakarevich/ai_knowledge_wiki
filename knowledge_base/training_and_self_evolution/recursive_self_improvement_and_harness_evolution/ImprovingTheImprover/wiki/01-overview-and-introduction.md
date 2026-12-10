> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Overview and Introduction
**In one sentence:** The paper asks whether autonomous creator–executor co-evolution of web search agents produces Recursive Harness Improvement — each creator generation becoming a better harness improver than its predecessor — and finds it does not do so reliably, because evolved creators can beat the initial creator but gains fluctuate and do not accumulate.
## Key points
- The paper defines **Recursive Harness Improvement (RHI)** as the phenomenon in which, across successive generations, each generation becomes better at improving harnesses than its predecessor.
- It studies RHI in web search agents because harness design matters for query planning, iterative retrieval, cross-source evidence synthesis, and source verification.
- It distinguishes **Iterative Harness Improvement** (fixed-harness creator refines executor skills/tools) from **Meta-Level Harness Improvement** / **Creator–Executor Co-Evolution** (creator improves the executor's harness while evolving its own harness).
- Its setup is an autonomous creator–executor co-evolution framework in which both roles share a fixed base model and the creator evolves both harnesses without human intervention or predefined performance-based rules.
- Its generation-wise evaluation protocol tests each creator's harness-improving capability under identical conditions, at creator level and at executor downstream-search-performance level, across BrowseComp-Plus, WideSearch, DeepSearchQA and three base models.
- Headline result 1: RHI does not emerge — evolved creators can outperform the initial creator on held-out tasks, but gains are often reversed in later generations, the most evolved creator is frequently not the strongest, and executor gains show no sustained acceleration.
- Headline result 2: co-evolved executors retrieve evidence more precisely than fixed-creator optimization (BrowseComp-Plus recall rises from 82.3% to over 92% with fewer searches), but whether continued creator evolution helps is task-dependent — freezing midway is best on BrowseComp-Plus while evolving to the end is best on WideSearch.
- Headline result 3: effective creators build compact, measurement-centred harnesses that attribute each edit to its effect, whereas weaker ones keep adding rules and middleware, but attribution stays local to individual rounds, which may explain why gains fail to compound.
---
## Abstract and framing
**Covers:** Title, authors, Abstract

Paper: *Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?* by Yi Lu, Jinglan Yang, Yuyi Ao (equal contribution), Carnegie Mellon University (`{yilu4, jinglany, yuyia}@cs.cmu.edu`).

The Abstract states the problem as:

> "whether autonomous evolution can achieve **Recursive Harness Improvement (RHI)**, where each generation becomes a better harness improver than its predecessor, remains unclear."

Method summary in the Abstract:

- An autonomous creator–executor co-evolution framework in which both roles share a fixed base model.
- A generation-wise evaluation protocol that measures each creator's harness-improving capability under identical conditions.
- Experiments across three web search benchmarks and three base models.

Abstract's conclusions:

- Evolved creators can surpass the initial creator, but gains fluctuate across generations rather than accumulating, a difference that first-versus-last comparisons overlook.
- Co-evolution yields executors that retrieve evidence more precisely than fixed-creator optimization, yet whether continued creator evolution helps is task-dependent, and executor gains do not accelerate.
- Effective creators build compact, measurement-centred harnesses but attribute edits only within individual rounds.
- Overall: autonomous evolution of web search agents remains far from reliably achieving RHI.

## 1 Introduction: from iterative improvement to RHI
**Covers:** §1 Introduction

Agent performance depends not only on the base model but also on the harness governing agent behavior, including tool orchestration, execution workflows, memory, and verification mechanisms. For web search agents this includes complex query planning, iterative information retrieval, cross-source evidence synthesis, and source verification.

![Overview of recursive harness improvement in web search agents, part 1](images/source-p1-1.png)

![Overview of recursive harness improvement in web search agents, part 2](images/source-p1-2.png)

**Figure 1:** Overview of recursive harness improvement (RHI) in web search agents. Labels visible in the chunk: **Creator**, **Executor** (*search agent*), **Measured** *generation*.

The paper conceptualizes automatic harness optimization in a creator–executor framework:

- The **executor** performs downstream tasks and generates execution feedback.
- The **creator** uses this feedback to propose modifications to the executor's harness.

Existing web-search work is characterized as **Iterative Harness Improvement**: a creator with a fixed harness repeatedly refines executor-side components such as skills and tools. Its limit is the creator's own ability to generate effective modifications.

**Meta-Level Harness Improvement** extends optimization to the creator itself, enabling **Creator–Executor Co-Evolution**, where the creator iteratively improves the executor's harness while evolving its own harness from optimization feedback. The chunk cites promising coding-domain results but says co-evolution remains largely unexplored for web search.

The key caveat:

> "modifying the creator's harness during co-evolution does not by itself imply that the creator becomes better at improving harnesses. Existing studies have primarily compared the initial and final creators, leaving it unclear how the creator's harness-improvement capability evolves across generations."

RHI definition, inspired by Good's concept of an "ultraintelligent machine":

> "a recursive loop in which an agentic system improves its own harness to produce its next-generation successor. We define RHI as the phenomenon in which, across successive generations, each generation becomes better at improving harnesses than its predecessor (Figure 1)."

Why generation-wise evolution matters: each additional generation needs costly search-based rollouts, so if capability saturates quickly, extra generations add little over fixed-creator iterative improvement, whereas if it keeps growing, generation count may become a new scaling axis for web-search harness optimization.

The paper's stated contributions are the autonomous co-evolution framework with shared fixed base model and no human intervention or predefined performance-based rules, plus a two-sided generation-wise protocol: creator level (do successive creators become more capable of improving harnesses?) and executor level (does continued creator evolution add downstream search gains?). Experiments use BrowseComp-Plus, WideSearch, and DeepSearchQA.

The three main findings stated in §1:

1. "**RHI** **does** **not** **emerge** **under** **autonomous** **co-evolution.** Evolved creators can outperform the initial creator on held-out tasks, but these gains do not accumulate: they are often reversed in later generations, the most evolved creator is frequently not the strongest, and executor gains show no sustained acceleration. Judged only by first-versus-last comparisons, several of these runs would appear to be successful self-improvement."
2. "**Creator evolution helps, but more is not reliably better.** Co-evolved executors retrieve evidence more precisely than those from fixed-creator optimization (e.g., BrowseComp-Plus recall rises from 82.3% to over 92% with fewer searches). Whether continued evolution helps, however, depends on the task: freezing the creator midway is best on BrowseComp-Plus, while evolving it to the end is best on WideSearch. When to stop thus becomes a design decision in its own right."
3. "**Good improvers measure rather than accumulate.** Effective creators keep compact, measurement centred harnesses that attribute each edit to its effect, whereas weaker ones keep adding rules and middleware. This attribution, however, remains local to individual rounds, which may explain why gains fail to compound. Emerging search strategies, in turn, follow task and evidence structure, e.g., query formulation over a fixed corpus versus source selection on the open web."

## 2 Related Work
**Covers:** §2 Related Work (§2.1 Automatic Harness Optimization, §2.2 Self-Improving Web Search Agents)

### 2.1 Automatic Harness Optimization

Automatic harness optimization modifies scaffolding around a base model: prompts, tools, memory, and execution workflows.

- **Iterative Harness Improvement** seeks effective harnesses through repeated optimization, via external optimization (separate creator, predefined search strategies, or human guidance; e.g. Meta-Harness) or self-directed optimization (agents modify their own operating harnesses from execution feedback). Both focus on improving the resulting harnesses rather than the improvement process itself.
- **Meta-Level Harness Improvement** extends the target from harness configurations to the mechanisms that generate improvements; examples given are HSI, which introduces a meta-evolver that modifies the harness evolver's strategy, and Hyperagents, which integrates task-solving and self-modification into a self-referential system.

The paper's distinction:

> "However, making an improvement mechanism modifiable does not necessarily imply that its ability to generate future improvements increases over time. **Recursive Harness Improvement** requires this stronger property: successive generations of harness creators should become increasingly capable of improving previously unseen harnesses, with these gains accumulating across generations."

It states that whether such capability can systematically increase across creator generations remains insufficiently established.

### 2.2 Self-Improving Web Search Agents

Web search and deep research require adaptive querying, evidence synthesis, and multi-step reasoning.

- One line of work improves search through model training — fine-tuning, reinforcement learning, self-distillation — updating parameters rather than optimizing the harness around a fixed model.
- Another line improves search agents through harness optimization: SkillHone and Web2BigTable on specific components such as skills and memory, EvoFSM and AgentDisCo on broader spaces involving workflows and agent configurations. These focus on task performance.

By contrast, the paper states:

> "our work investigates whether successive generations of harness creators can become increasingly capable of diagnosing and improving web-search harnesses through co-evolution."
