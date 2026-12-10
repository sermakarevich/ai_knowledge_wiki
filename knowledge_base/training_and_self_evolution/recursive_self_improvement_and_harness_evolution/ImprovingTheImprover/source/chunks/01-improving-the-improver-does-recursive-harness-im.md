# Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?

## Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?

Yi Lu [∗] Jinglan Yang [∗] Yuyi Ao [∗]


Carnegie Mellon University

```
          {yilu4, jinglany, yuyia}@cs.cmu.edu

```

**Abstract**


Recent advances in automatic harness optimization have enabled agents to improve not only their

task-solving harnesses but also the mechanisms that improve them. However, whether autonomous

evolution can achieve **Recursive Harness Improvement (RHI)**, where each generation becomes a better

harness improver than its predecessor, remains unclear. We investigate this question in web search agents.

We develop an autonomous creator–executor co-evolution framework in which both roles share a fixed base

model, and introduce a generation-wise evaluation protocol that measures each creator’s harness-improving

capability under identical conditions. Experiments across three web search benchmarks and three base

models show that evolved creators can surpass the initial creator, but their gains fluctuate across generations

rather than accumulating, a difference that first-versus-last comparisons overlook. Co-evolution yields

executors that retrieve evidence more precisely than fixed-creator optimization, yet whether continued

creator evolution helps is task-dependent, and executor gains do not accelerate. Trajectory analysis further

shows that effective creators build compact, measurement-centred harnesses but attribute edits only within

individual rounds. These findings suggest that autonomous evolution of web search agents remains far

from reliably achieving RHI.





### **1 Introduction**


Recent advances in large language model (LLM) agents have shown that agent performance depends not only

on the underlying base model but also on the harness that governs agent behavior, including tool orchestration,



![](../images/source-p1-1.png)










 **Creator**

��
**Executor**
_search agent_


 **Measured**


_generation_



![](../images/source-p1-2.png)





















**Figure 1:** Overview of recursive harness improvement (RHI) in web search agents.


∗Equal contribution.


1

execution workflows, memory, and verification mechanisms [21, 23, 32]. Harness design is particularly

important for web search agents, where effective task solving requires complex query planning [10, 26],

iterative information retrieval [33, 39], cross-source evidence synthesis [27, 30], and source verification

[6, 12].


To reduce reliance on manual harness engineering, recent research has increasingly explored automatic

harness optimization. This process can be conceptualized within a creator–executor framework, where an

executor performs downstream tasks and generates execution feedback, while a creator uses this feedback to

propose modifications to the executor’s harness. Within this framework, existing approaches to web search

harness optimization primarily follow an **Iterative Harness Improvement** paradigm, in which a creator with

a fixed harness repeatedly refines executor-side components, such as skills and tools, to improve downstream

search performance [11, 18]. However, iterative harness improvement remains constrained by the creator’s

ability to generate effective harness modifications. To overcome this limitation, recent studies have explored

**Meta-Level Harness Improvement**, extending harness optimization to the creator itself [15, 16, 25, 40].
This enables **Creator–Executor Co-Evolution**, where the creator iteratively improves the executor’s harness

while evolving its own harness based on optimization feedback. While promising results have been reported

in domains such as coding, creator–executor co-evolution remains largely unexplored for web search. More

fundamentally, modifying the creator’s harness during co-evolution does not by itself imply that the creator

becomes better at improving harnesses. Existing studies have primarily compared the initial and final

creators [36], leaving it unclear how the creator’s harness-improvement capability evolves across generations.


We therefore study **Recursive Harness Improvement (RHI)** in web search agents. Inspired by Good’s

concept of an “ultraintelligent machine” [8], we consider a recursive loop in which an agentic system improves

its own harness to produce its next-generation successor. We define RHI as the phenomenon in which,

across successive generations, each generation becomes better at improving harnesses than its predecessor

(Figure 1). Characterizing how this capability evolves across generations is essential for assessing the value

of continued creator–executor co-evolution in web search, where each additional generation requires costly

search-based rollouts: if it saturates quickly, additional generations offer little benefit over fixed-creator

iterative improvement; if it keeps growing, the number of generations may become a new scaling axis for

harness optimization in web search agents.


Specifically, we first develop an autonomous creator–executor harness co-evolution framework for web

agents, in which both roles share a fixed base model and the creator evolves both its own and the executor’s

harnesses without human intervention or predefined performance-based rules. This provides a controlled

setting for examining whether RHI can emerge through autonomous self-improvement. We then introduce a

generation-wise evaluation protocol that examines RHI from two perspectives: at the creator level, whether

successive creators become more capable of improving harnesses; and at the executor level, whether continued

creator evolution leads to additional downstream search performance gains.


Using this framework and evaluation protocol, we conduct experiments on BrowseComp-Plus, WideSearch,

and DeepSearchQA to study whether RHI exists in co-evolving web search agents, whether it brings practical

value, and what search strategies and behaviors emerge during evolution.


Our experiments yield three main findings:


1. **RHI** **does** **not** **emerge** **under** **autonomous** **co-evolution.** Evolved creators can outperform the

initial creator on held-out tasks, but these gains do not accumulate: they are often reversed in later

generations, the most evolved creator is frequently not the strongest, and executor gains show no

sustained acceleration. Judged only by first-versus-last comparisons, several of these runs would appear

to be successful self-improvement.


2. **Creator evolution helps, but more is not reliably better.** Co-evolved executors retrieve evidence

more precisely than those from fixed-creator optimization (e.g., BrowseComp-Plus recall rises from

82.3% to over 92% with fewer searches). Whether continued evolution helps, however, depends on the


2

task: freezing the creator midway is best on BrowseComp-Plus, while evolving it to the end is best on

WideSearch. When to stop thus becomes a design decision in its own right.


3. **Good improvers measure rather than accumulate.** Effective creators keep compact, measurement
centred harnesses that attribute each edit to its effect, whereas weaker ones keep adding rules and

middleware. This attribution, however, remains local to individual rounds, which may explain why

gains fail to compound. Emerging search strategies, in turn, follow task and evidence structure, e.g.,

query formulation over a fixed corpus versus source selection on the open web.





### **2 Related Work**


**2.1** **Automatic Harness Optimization**


Automatic harness optimization aims to improve LLM agents by modifying the scaffolding surrounding a base

model, including prompts, tools, memory, and execution workflows. **Iterative Harness Improvement** seeks

to produce effective harnesses through repeated optimization. Existing approaches can be broadly categorized

into external and self-directed optimization. External approaches employ a separate creator, predefined

search strategies, or human guidance to refine the target harness, as exemplified by Meta-Harness [16]

and related methods [15, 19, 20, 29]. In contrast, self-directed approaches enable agents to modify their

own operating harnesses based on execution feedback [14, 31, 34]. Both primarily focus on improving

the resulting harnesses rather than the capability of the improvement process itself. **Meta-Level Harness**
**Improvement** extends the optimization target from harness configurations to the mechanisms that generate

harness improvements [5, 25, 37]. HSI [40] introduces a meta-evolver that modifies the harness evolver’s

strategy, while Hyperagents [36] integrates task-solving and self-modification into a self-referential system.


However, making an improvement mechanism modifiable does not necessarily imply that its ability to

generate future improvements increases over time. **Recursive Harness Improvement** requires this stronger

property: successive generations of harness creators should become increasingly capable of improving

previously unseen harnesses, with these gains accumulating across generations. Despite progress in both

iterative and meta-level optimization, whether such capability can systematically increase across creator

generations remains insufficiently established.


**2.2** **Self-Improving Web Search Agents**


Web search and deep research provide a challenging setting for agent self-improvement, requiring adaptive


querying, evidence synthesis, and multi-step reasoning. One line of work improves search capabilities

through model training, including fine-tuning, reinforcement learning, and self-distillation [7, 17, 22, 33].

These approaches primarily update model parameters rather than optimize the harness surrounding a fixed

model. Another line of work improves search agents through harness optimization. SkillHone [18] and

Web2BigTable [11] focus on specific harness components such as skills and memory, while EvoFSM [38] and

AgentDisCo [13] explore broader harness optimization spaces involving workflows and agent configurations.

However, these methods primarily focus on improving search agents’ task performance. In contrast, our

work investigates whether successive generations of harness creators can become increasingly capable of

diagnosing and improving web-search harnesses through co-evolution.


3
