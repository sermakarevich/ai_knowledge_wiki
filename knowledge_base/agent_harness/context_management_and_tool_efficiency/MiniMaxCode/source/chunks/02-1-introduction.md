# **1. Introduction**

### **1. Introduction**

Agent harnesses are often treated as thin wrappers around a frontier model—craftwork assembled by
intuition while real science happens in model training. Yet when we run the same M4 checkpoint inside
eight widely used coding-agent harnesses across 230 tasks, the top six finish within 1.31 percentage
points of one another (56 _._ 87%–58 _._ 18%) while spending up to 2 _._ 3× as many tokens (20 _._ 68M vs.
48 _._ 23M per task, and 2 _._ 8× across all eight; Section 6.5). Model training sets capability—whether an
agent can finish a job—whereas harness engineering governs agent efficiency: what each accepted
job costs. Moreover, people—not machines—pay the final bill: an agent that trims machine tokens
while leaving a developer exhausted from babysitting windows and repeating instructions has merely
shifted compute spend into a human attention tax. We therefore study the model-and-harness pair
as an experimental system optimizing _delivered accepted work divided by consumed scarce resource_
under a non-inferiority quality gate across three human-centered layers (Figure 1): _Token Efficiency_
for machine tokens, _Attention_ _Efficiency_ for human attention, and _Leverage_ _Efficiency_ for reusable
capability.


**1.1.** **Why Efficiency, Not Capability**

For the past two years, agent benchmarks have primarily rewarded capability ceilings: whether a
model can solve a harder problem or sustain a longer horizon on its own. On the suites tracked by
Kwa et al. (2025), the task horizon that frontier agents complete at 50% reliability has doubled
roughly every seven months since 2019. Yet capability parity on everyday work exposes a stark cost
variance across harnesses, turning the deployment bottleneck from _whether_ frontier intelligence can
finish a job to _whether each accepted task is economical enough—in compute, human supervision, and_
_team reuse—to run across a working day_ .

Building MiniMax Code, and using MiniMax Code every day to build MiniMax Code, we meet that
cost in three forms:


 - **Expensive** **in** **tokens** **and** **turns.** A successful task can still take a hundred requests, each
re-reading a growing context. Tool definitions alone can dominate early turns: 162 connected
MCP tools occupy about 46k tokens per request before any work starts (Section 3.2).

 - **Tiring.** An agent can finish the job while a person restates constraints, checks progress, and
relays context across sessions.

 - **Repetitive.** A good workflow stays trapped inside one session; the next teammate or repository
starts over.


These costs are not cosmetic. In a randomized trial with experienced open-source maintainers, early2025 AI tools _increased_ completion time by 19% even though participants believed AI had sped
them up (Becker et al., 2025); OpenAI’s account of agent-native engineering likewise names human
time and attention as the binding resource (Lopopolo, 2026). Following Schwartz et al. (2020),
we treat cost alongside quality as a first-class result, extending the denominator beyond machine
compute to human attention and reusable capability, and evaluating the full system—a single model
or role-assigned model pair inside a harness—against a verifier.

This report makes three contributions, with deliberately uneven empirical maturity across layers:


 - **A unified efficiency model** (Section 2): value over resource as a ratio of suite totals, per-layer
denominators (including multi-model price-weighted cost), cross-layer propagation equations,
and a pre-specified non-inferiority quality gate.


3

MiniMax Code: Harness Engineering for Agent Efciency


Scarce resource Metric & denominator
Layer Typical waste
(who pays) (Section 2)



Machine tokens
Token Efficiency
(the machine)



Attention
Efficiency


Leverage
Efficiency



Human attention
(the individual)

Reusable
capability (the
team)



Unused tool defnitions; full tool
outputs pasted back; prefix
mutations that miss cache

Restating constraints; relaying
between sessions; polling progress;
avoidable rework

Know-how stays in one session; large
context holding cost per installed
tool



_𝜂_ tok = _𝑊_ / _𝜏_, Eq. (3);
_𝜂_ cost = _𝑊_ / _𝐶_ cost, Eq. (4)


_𝐸_ = _𝑊_ / _𝐴_, attention

_𝐴_
minutes, Eq. (6)


Λ _𝑐_ = [∑︁] Δ/( _𝐵_ + _𝑀_ ), build
& upkeep _𝐵_ + _𝑀_, Eq. (8)



Table 1 | The three scarce resources and efficiency layers. Token and attention efficiencies divide
accepted work _𝑊_ (Section 2.1) by current resource spend; leverage Λ _𝑐_ measures dimensionless savings
per unit of capability cost, lowering future task denominators (Section 2.3) under the same quality
gate (Section 2.4).


 - **Controlled token-layer and cross-harness evidence** (Sections 3 and 6): mechanisms targeting
each term of the repeated context bill—Tool Search, programmatic tool calling (PTC), prefixcache-friendly windows, compaction and memory, and compact browser- and computer-use
perception—evaluated on an M4 checkpoint and across Flash-tier models (M3.1-Flash and
DeepSeek-V4.1-Flash-1017), alongside an eight-harness comparison on 230 tasks.

 - **Attention and leverage protocols, plus cost-efficient model pairing** (Sections 4 and 5): an
attention conversion protocol and eight-group evaluation across concurrency caps ( _𝐾_ ∈{3 _,_ 5})
and a 45-setting sensitivity grid; a 111-task coordinator–worker study showing that pairing an
M4 coordinator with M3.1-Flash or DeepSeek-V4.1-Flash-1017 workers cuts price-weighted
cost by 55%–77% vs. M4 High + M4 Medium under the API pricing scenario while retaining
high coordinator rubric scores; and a break-even reuse account for skills, plugins, and Mini
Apps.


To support inspection and reproduction of the harness mechanisms studied here, the standalone
terminal client, headless CLI, and in-process runtime of MiniMax Code are open-sourced under the
MIT license at `[https://github.com/MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code)` .


**1.2.** **Three Scarce Resources**

Table 1 and Figure 2 contrast the three resources. Machine tokens are billed on every request, so static
prefixes and accumulated tool outputs are paid repeatedly. Human attention cannot be parallelized

_𝐴_
across concurrent sessions without switching overhead ( recap) and repeated steering. Reusable
capabilities—skills, plugins, and Mini Apps—require up-front attention to build and add per-request
holding cost unless the harness bounds their context footprint. The order token → attention →
leverage runs from the most frequent machine cost to team-level compounding, matching how gains
propagate (Section 2.3).


**1.3.** **Harness and Model, Tuned Together**

This report is written from the harness side. In MiniMax Code, the open-source terminal interface
and turn loop (first-party code under the MIT license, retaining upstream notices) build on MITlicensed `pi` ( `pi-mono` ) (Zechner, 2026) and Apache-2.0 `sandbox-runtime` (Anthropic, 2026b),


4

MiniMax Code: Harness Engineering for Agent Efciency



![](../images/source-p5-1.png)







![](../images/source-p5-2.png)









![](../images/source-p5-3.png)







Figure 2 | Where an agent workflow spends each resource (schematic; heights and lengths are not
measurements). Every request re-reads its context, human attention handles sessions one at a time,
and a reusable capability is built once to lower the cost of later tasks.



with context, tool-discovery, programmatic-calling, perception, coordination, and capability layers
built on top (Figure 3). Because interface choices alter what the same model achieves (Yang et al.,
2024), we treat efficiency as a property of the pair ( **m** _, ℎ_ )—model policy **m** and harness _ℎ_ —under four
working rules: (1) validate every change against the quality gate of Section 2.4; (2) recalibrate harness
thresholds when models change; (3) test whether harness gains transfer across model generations
(M3.1-Flash to M4) and external Flash families (DeepSeek-V4.1-Flash-1017, Section 6.4); and (4)

exploit role asymmetry—delegated workers consume roughly 90% of tokens while the coordinator
consumes roughly 10% yet governs constraint preservation and acceptance—by pairing an M4
coordinator with Flash-tier workers on routine and delegated work while keeping M4 solo for complex
single-session tasks (Section 4.4). We apply the same efficiency discipline to developing the harness
itself, iterating rapidly with lightweight terminal builds on small human-reviewed diagnostic slices
before validating suite-wide quality and cost gains on full and held-out benchmarks (Section 6.1).
We do not describe model training; all claims concern how the harness behaves with a given model

checkpoint.


5

MiniMax Code: Harness Engineering for Agent Efciency



![](../images/source-p6-1.png)











































**Open-Source** **Runtime** **(** **`@minimax/code`** **`0.8.0`** **)**
`pi` turn loop (MIT), `sandbox-runtime` (Apache-2.0),
and host permission gate.



**System-Wide** **Quality** **Gate** **(** _𝑄_ ≥ _𝑄_ 0 − _𝜀_ **,** **Section** **2.4)**

- **57.1%** raw tokens vs. Claude Code on M4 (230 tasks,
−0.59 pt; Section 6.5).



Figure 3 | Whole-system architecture of MiniMax Code ordered along the three efficiency layers
(Token → Attention → Leverage). Inside each session, five mechanisms bound token and observation

costs; across sessions, an M4 coordinator (∼10% of delegated tokens) manages one human thread
and external state, pairing with Flash workers on routine work while keeping M4 solo for tightly
coupled tasks; across tasks, packaged capabilities compound savings under a system-wide quality
gate.
