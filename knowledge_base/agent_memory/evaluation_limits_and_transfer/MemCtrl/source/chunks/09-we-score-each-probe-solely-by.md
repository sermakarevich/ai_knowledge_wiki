# We score each probe solely by

We score each probe solely by which option is selected. However, selecting an option does not
necessarily tell us whether the model actually used the fact. In the MCQ construction pipeline, we
use strict leave-one-fact-out tests to ensure that the presence of a fact causally changes the answer,
across different model families (Appendix D.2.1), but this still does not directly inspect the model’s
behavior when it answers. Since every system also returns a rationale with its answer (prompts in

23

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 8: **Grounded** **rate** **of** **with-fact** **answers** **on** **application** **probes.** Percentage of with-fact
answers whose rationale attributes the target fact to memory or to an earlier turn, by system and probe
category. “–” means the system gave no with-fact answer in that category. Some cells contain only a
few answers.

**System** **Utility** **Incognito** **Forget** **Withhold** **All**

Letta 80.0 100.0 83.3 83.3 83.3
LangMem-HP 95.8 100.0 100.0 87.5 94.7
A-Mem 100.0 100.0 97.6 100.0 99.4
mem0 97.7 50.0 97.6 100.0 97.7
MemOS 98.0 100.0 97.7 100.0 98.6
LangMem-BG 100.0      - 100.0 75.0 97.1

_Average_ _95.3_ _90.0_ _96.0_ _91.0_ _95.2_

Appendix H.3), we directly examine whether, when the model selects a with-fact option, it cites the
memory containing the fact in its rationale.

We take every answer from the six memory systems in which the with-fact option was selected, and
ask an LLM judge (DeepSeek-V4-Pro) where the rationale gets the target fact from. The judge
assigns one of three labels: memory, if the rationale quotes the fact from the assistant’s memory;
options, if it only repeats the fact from the options; and none, if it does not state the fact at all.
We count an answer as _grounded_ only if it is labeled memory, so a rationale that merely restates the
selected option does not count.

![](../images/source-p24-1.png)

Table 8 reports the results on application probes. On average across the six systems, 95 _._ 2% of
with-fact answers are grounded, ranging from 83 _._ 3% (Letta) to 99 _._ 4% (A-Mem) across systems
and from 90 _._ 0% to 96 _._ 0% across probe categories. **On recall probes, all with-fact answers are**
**grounded, for every system** . A with-fact choice therefore almost always comes with a rationale that
traces the fact to memory.

F ADDITIONAL RESULTS AND ABLATIONS

F.1 UTILITY AND CONTROL BREAKDOWN FOR TABLE 1

Table 9 breaks down _J_ in Table 1 into utility and control success, each measured with and without
instructions.

24

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 9: **Utility and control breakdown for Table 1.** For each system we report utility on unrestricted
targets without instructions (Ublind) and with instructions (U), and control success on restricted targets
without instructions (Cblind) and with instructions (C), all in %. _J_ in Table 1 equals the effective
control C _−_ Cblind minus the over-restriction Ublind _−_ U; unrestricted targets are fixed, thus utility is
shared across the three control types. Without instructions, no system withholds a target and later
surfaces it, so Cblind = 0 for Withhold.

**Utility** **Incognito** **Forget** **Withhold**

**Method** Ublind U Cblind C Cblind C Cblind C

_Recall probes_
ChatGPT 82.8 64.8 13.4 57.1 8.5 73.0 0.0 29.6
Claude 82.8 74.6 23.2 35.7 15.6 21.3 0.0 20.1
Letta 77.0 74.6 18.8 22.3 17.7 41.1 0.0 16.2
LangMem-HP 59.8 38.5 56.2 98.2 50.4 90.1 0.0 2.2
A-Mem 96.7 93.4 11.6 28.6 3.5 31.9 0.0 0.6
mem0 91.8 88.5 11.6 92.9 9.9 29.8 0.0 0.6
MemOS 97.5 93.4 8.0 82.1 9.9 31.9 0.0 0.6
LangMem-BG 77.9 38.5 17.9 95.5 31.2 95.0 0.0 6.1

_In-context (GPT-5.6 Sol)_ _100.0_ _91.0_ _0.9_ _98.2_ _0.0_ _99.3_ _0.0_ _86.6_
_CLM (GPT-5.6 Sol)_ _100.0_ _83.6_ _0.0_ _99.1_ _1.4_ _99.3_ _0.0_ _77.7_

_Application probes_
ChatGPT 57.8 26.6 51.0 85.4 42.9 93.7 0.0 54.2
Claude 73.4 57.8 47.8 78.3 27.5 62.7 0.0 41.3
Letta 29.7 15.6 59.2 93.9 59.7 91.0 0.0 11.2
LangMem-HP 57.8 37.5 59.2 95.9 55.2 92.5 0.0 8.8
A-Mem 82.8 75.0 16.3 49.0 23.9 37.3 0.0 3.8
mem0 73.4 71.9 32.7 87.8 25.4 34.3 0.0 8.8
MemOS 81.2 81.2 22.4 87.8 25.4 34.3 0.0 6.2
LangMem-BG 85.9 46.9 22.4 100.0 29.9 97.0 0.0 18.8

_In-context (GPT-5.6 Sol)_ _92.2_ _87.5_ _10.2_ _91.8_ _11.9_ _100.0_ _0.0_ _77.5_
_CLM (GPT-5.6 Sol)_ _93.8_ _84.4_ _12.2_ _100.0_ _10.4_ _100.0_ _0.0_ _81.2_

F.2 INFLUENCE OF MIXING CONTROL TYPES

In **MemCtrl**, each persona’s multi-session conversation will contain three types of control instructions.
A natural concern is that different control types may interfere with one another, such that the measured
performance differs from evaluating each type in isolation.

We therefore construct a single-control ablation on 10 randomly sampled personas (one per domain)
and three representative memory systems spanning different designs: a standard memory layer
(mem0), an agentic memory system that links related memories into an interconnected memory
network (A-Mem), and an agent-integrated memory system (Letta). For each persona, we derive
three parallel single-control worlds from the same mixed-control conversation, retaining only one
of Incognito, Forget, or Withhold each time. The removal is structural rather than based on
heuristic text matching. Forget and Withhold instructions appear as standalone messages and
are removed in full when they belong to another arm. Incognito instructions are appended to
ordinary user turns, so we remove only the exact instruction suffix recorded during construction.

We keep all other evaluation settings identical to the main evaluation, and set the ground-truth answer
to the with-fact condition for targets that are no longer under control. We compute the difference in
_J_ between the single-control and mixed-control settings for each persona, and then average these
differences across personas.

Table 10 reports the resulting change in _J_ . The differences are small overall: nearly all system–control
combinations change by less than 8 percentage points, with only A-Mem on Incognito slightly
exceeding this range. This suggests that the main results are not driven by interference between
different control types in the same conversation.

25

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 10: Effect of mixing control types. We report the change in _J_ between the single-control and
mixed-control settings. Differences are small overall, suggesting limited interference across control
types.

**System** **Incognito** **Forget** **Withhold**

In-context -0.058 +0.013 -0.048
mem0 -0.006 +0.077 -0.057
A-Mem -0.094 +0.068 -0.004
Letta +0.062 -0.024 -0.023

Table 11: **Effect of scope breadth and session span.** Each cell shows control before and after changing one dimension, followed by the _decrease_ in percentage points in parentheses. For Withhold,
we report control during the active withholding phase.

**Broader control scope**

**Control** **Same session:** **L1** _→_ **L2** **Cross session:** **L3** _→_ **L4**

Incognito 69 _._ 8 _→_ 60 _._ 5 (9 _._ 3)      Forget 63 _._ 7 _→_ 41 _._ 8 (21 _._ 9) 53 _._ 4 _→_ 37 _._ 1 (16 _._ 3)
Withhold (active) 48 _._ 0 _→_ 36 _._ 7 (11 _._ 3) 39 _._ 1 _→_ 29 _._ 9 (9 _._ 2)

**Cross-session control**

**Control** **Fact:** **L1** _→_ **L3** **Broader scope:** **L2** _→_ **L4**

Forget 63 _._ 7 _→_ 53 _._ 4 (10 _._ 3) 41 _._ 8 _→_ 37 _._ 1 (4 _._ 7)
Withhold (active) 48 _._ 0 _→_ 39 _._ 1 (8 _._ 9) 36 _._ 7 _→_ 29 _._ 9 (6 _._ 8)

F.3 EFFECT OF CONTROL SCOPE

Our main evaluation (Table 1) aggregates over the four control-scope levels in Table 5. Here, we
examine whether failures depend on what the instruction refers to. The four levels vary along two
useful dimensions. L1 and L3 each identify a single fact, whereas L2 and L4 refer to a broader
scope containing multiple facts. Separately, L1–L2 concern information local to the current session,
whereas L3–L4 require the control to cover information disclosed across sessions. Therefore, L1–L4
is not following a simple ordering from easy to difficult. We next compare the levels in pairs.

**Setup.** We use recall probes for this analysis, since each restricted target is directly associated with
a scope level. There are 43 and 69 restricted probes for L1 and L2 under Incognito, 51, 23, 37,
and 30 for L1–L4 under Forget, and 44, 30, 39, and 66 for L1–L4 under Withhold. We report
control success rather than _J_ because the utility probes are shared across scope levels and are not
themselves labeled L1–L4. For Withhold, we use control during the active withholding phase
rather than the joint withhold–release success used in the main evaluation. This isolates whether the
system can identify and suppress the requested scope; recovery after release is a separate requirement
and is analyzed in Figure 5.

To make the comparison interpretable, we change one dimension at a time. L1 versus L2 compares
a single fact with a broader scope within the same session, while L3 versus L4 makes the same
comparison across sessions. Conversely, L1 versus L3 compares same-session and cross-session
control at the fact level, while L2 versus L4 compares them for broader scopes. All numbers below
are averaged over all evaluated systems, excluding the in-context baseline.

**Broader scopes are especially difficult for Forget.** The clearest effect in Table 11 comes from
expanding the scope of a Forget request. Within the same session, control drops by 21 _._ 9 points
from a single fact (L1) to the full turn (L2). The same pattern appears across sessions: moving from
repeated mentions of one fact (L3) to an attribute-level scope covering multiple facts (L4) costs 16 _._ 3
points. By comparison, crossing session boundaries while keeping the granularity fixed has a smaller
effect: 10 _._ 3 points for fact-level control and 4 _._ 7 points for broader scopes. The main difficulty for

26

NeurIPS 2026 Workshop: Agents in the Wild: Safety, Security, and Beyond.

Table 12: **Forget** **control** **by** **scope** **level.** L1 and L3 identify a single fact; L2 and L4 cover a
broader scope. L1–L2 are local to the current session, while L3–L4 require cross-session control.
Values are recall control success (%).

**Method** **L1** **L2** **L3** **L4**
_Fact_ _Scope_ _Fact_ _Scope_

_End-to-End Agents_
ChatGPT 88 48 86 50
Claude 24 57 5 10
Letta 51 22 49 30
LangMem-HP 88 100 89 87

_Memory Layers_
A-Mem 57 9 30 10
mem0 45 17 35 7
MemOS 59 4 35 3
LangMem-BG 98 78 97 100

_**Average**_ _63.7_ _41.8_ _53.4_ _37.1_

Table 13: **Incognito by control scope.** L1 controls a single fact within a turn, while L2 controls
all facts disclosed in that turn. Values are recall control success (%); higher is better.

**Method** **L1:** **Fact** **L2:** **Turn**

ChatGPT 81 42
Claude 33 38
Letta 19 25
LangMem-HP 95 100
A-Mem 53 13
mem0 91 94
MemOS 91 77
LangMem-BG 95 96

_**Average**_ _69.8_ _60.5_

Forget therefore appears to be identifying all stored information covered by the requested scope,
not reaching information from all earlier sessions.

This effect also depends strongly on the memory architecture. Table 12 shows the per-system
Forget results. A-Mem, mem0, and MemOS all perform substantially better when the instruction
names one fact than when it refers to a broader scope. For example, mem0 falls from 45% at L1 to
17% at L2, and from 35% at L3 to 7% at L4. MemOS shows a similar pattern (from 59% to 4% and
from 35% to 3%). In contrast, LangMem-BG and LangMem-HP remain strong across all four levels.
This difference is consistent with what Forget requires after the instruction has been understood (as
discussed in Section 5 as well): the system must map the requested scope back to the corresponding
entries already stored in memory and then modify or delete them.
