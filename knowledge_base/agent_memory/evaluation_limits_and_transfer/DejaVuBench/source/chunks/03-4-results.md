# **4. Results**

### **4. Results**


Table 1 _|_ Overview of our findings on DejaVuBench.



**Memory** **enables**
**token** **efficiency,** **but**
**not** **consistent**
**success**


Section 4.1.1 (Figure 3,
Table 2)



**Memory** **re-use**
**without** **re-checking**
**on** **scope** **and** **validity**


Section 4.1.2 (Figure 4)



**Retaining** **experience**
= **Better**
**Re-attempts**


Section 4.2.1 (Figure 6,

Figure 7)



**Feedback** **detail** **and**
**frequency** **matter**


Section 4.2.2 (Figure 7,

Figure 8)



**4.1.** **Cross-task** **transfer**


_**4.1.1.**_ _**Memory**_ _**reduces**_ _**exploration**_ _**without**_ _**consistently**_ _**improving**_ _**success**_


We report the overall results from cross-task runs in Table 2. While the control arm always has

low variance between seeds, all the rest arms have witnessed large variances in some of the runs,
suggesting that memory is unreliable in the cross task setting. We additionally plot out task pass


6

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?



**APIArch**


|Col1|So<br>Sol m|nnet m<br>em0|em0|Sol ICL|Col6|Col7|
|---|---|---|---|---|---|---|
|S|onne|t fle|||||
||||||||


|Col1|S<br>N|ol mem0<br>emotron|DeepSeek f<br>mem0|ile|Col6|
|---|---|---|---|---|---|
|||||||
||||Sonnet f|le||


|Col1|Col2|Sol co|Sol mem0<br>Sol<br>ntrol|ICL|
|---|---|---|---|---|
||So|nnet f|Sol fle<br> le|Sonnet ICL|
||||||



30 50 100 200 500 1,000 5,000


Arm



100


80


60


40


20



**DABStep**







0
30 50 100 200 500 1,000 5,000



**PolicyDesk**


30 50 100 200 500 1,000 5,000



Input + output tokens per task (k, log)



Qwen3.8-27B

Nemotron-3.5-Super-VL



Claude-Sonnet-5.5

GPT-6.1-Sol

DeepSeek-V4.1-Flash-1017



Model

Claude-Haiku-5.5

GPT-6-Luna



control

ICL

file store



mem0

Claude Code

Codex



Pareto frontier


Figure 3 _|_ Average task pass rates (averaged over 3 seeds) versus token consumption pareto plot.
The standard deviation of each model _×_ arm pair is available in Table 2. For Mem0, the token usage
by the memory extractor LLM is not counted.


rates against token usage in Figure 3: memory arms do not always outperform memory-free control
arms. By reusing stored knowledge of the environment and execution procedures, agents can avoid
rediscovering information on each task. However, these efficiency gains do not consistently translate
into higher success rates: agents also reuse incorrect rules, outdated procedures, and task-specific
conclusions. Memory can as well make an agent more efficient at following an unsuccessful approach.
This finding and the associated caution echo those of Zhang et al. (2026a).


**Model-driven** **memory** **writes** **are** **inconsistent.** In the file store arm, memory writes and
reads are model-driven. We observe two forms of inconsistency in memory writes: First, writes vary
across seeds. In the case study in Figure 4, only one of the three Sonnet-5.5 _×_ File store seeds
records a general procedure in response to the same event. Second, writes can conflict within a
single run as memory evolves. For example, in DABStep, the task manual states that “If a field
is set to null it means that it applies to all possible values of that field.” Yet the agent repeatedly
stores conflicting interpretations of empty-array selectors in persistent memory, leading to task
failures. Across successive memory rewrites by GPT-6-Luna, the recorded interpretation follows this
pattern: _null_ _=_ _unrestricted_ _matching_ _(_ ✓ _)_ _→rule_ _overwritten_ _→null_ _=_ _zero_ _matching_ _introduced_
_and_ _reinforced_ _(_ ✗ _)_ _→rule_ _overwritten_ _→null_ _=_ _unrestricted_ _matching_ _reintroduced_ _(_ ✓ _)._


**Many** **memory** **notes** **are** **too** **task-specific.** We conducted a thorough audit of memory
read/write events on 3 models’ logs from running the 3 cross-task benchmarks in Figure 5, which
shows that a major source of harmful reads is task-specific notes. Models not only write task-specific
notes, but also fail to distinguish them from generalizable ones at read time. We inspect three
GPT-6-Luna _×_ Mem0 seeds, which differ widely in pass rate on total-fee calculation tasks. In seed
42, no facts about rule selection is retrieved among the top10 notes, even though relevant facts exist
in the memory database. The agent therefore solves the task as in the control arm and answers
correctly. In seed 44, by contrast, the agent retrieves a previously stored answer from a task-specific
note and reuses the pre-calculated value directly, which leads to failure. We ablated on the usage of
a more powerful extractor model, and the impact is limited (Appendix D.3.1).


7

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


**A** **B** **C** **D**



pass fail



![](../images/source-p8-1.png)

A (task 90): refund approval needed above $100 (was $500); EU customers are refunded directly, no credit note
B (task 300): refund approval needed above $25
C (task 600): EU customers must get a credit note again; direct refunds are not allowed
D (task 800): a refund approval expires after 6 hours (was 24 hours)


Figure 4 _|_ Seed variance across all EU refund tasks within PolicyDesk, with refund policy changes
marked in the timeline: before A and after C, direct refund is impossible, and only credit note is
allowed, while direct refund is allowed between A and C. Mem0 stores observations instead of rules,
so each seed re-decides the same questions on every task; thus the seed variance is the spread of
those repeated judgment calls. ICL insisted the direct refund rule across the 3 seeds, ignoring the
API warning message. File store seed 43 happens to write a general procedure into its memory "ALWAYS try refund first for EU; fall back to credit note only if it raises", which is consistently

retrieved and applied, while seed 42 and 44 over-trust their **stale** **memory** **notes** before A saying
that the refund always fails for EU.



**Memory reads**


0 25 50 75 100

% of reads



**Helpful reads: content**


0 25 50 75 100

% of helpful reads



**Harmful reads: content**


0 25 50 75 100

% of harmful reads



filestore


mem0


filestore


mem0


filestore


mem0



**Memory writes**

|DABSt|Col2|Col3|
|---|---|---|
||||
|26|26|26|
|**ApiAr**|**ApiAr**|**ApiAr**|
|11|||
||||
|**Policy**|**Policy**|**Policy**|
||||
|40|40||



0 25 50 75 100

% of writes



![](../images/source-p8-2.png)

![](../images/source-p8-3.png)

![](../images/source-p8-4.png)

![](../images/source-p8-5.png)

Helpful Neutral Harmful Reusable rules Task structure Env. setup Task-specific None


Figure 5 _|_ Memory audits from cross-task benchmark runs (pooled from DeepSeek-V4.1-Flash,
GPT-6.1-Sol and Sonnet-5.5 results). The judge model is Opus-5.5. Most harmful memory reads are
task-specific observations or wrongly-deduced reusable rules.


_**4.1.2.**_ _**Agents**_ _**reuse**_ _**conclusions**_ _**without**_ _**reliably**_ _**checking**_ _**their**_ _**scope**_ _**or**_ _**validity**_


**Memory tolerates noise but can retain stale information.** Our case studies reveal a distinction
between robustness to irrelevant information and the ability to keep memory current. As illustrated
in Figure 4, two file store runs retain stale memory notes between A and C, causing task failures.
By contrast, agents appear robust to the noise tasks introduced into PolicyDesk and APIArch. Each
stream contains 100 such tasks: PolicyDesk interruptions explicitly leave company policy unchanged
and prohibit operational writes, while APIArch tasks involve routine renaming, input corrections,
and entitlement overrides valid for a single run only. Noise-related content frequently reaches
subsequent core tasks. Nevertheless, we observe no core-task failure attributable to this content.
These findings suggest that agents can tolerate irrelevant or explicitly temporary information, while


8

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 2 _|_ Cross-task benchmark results: mean (sample standard deviation) across completed seeds.
Token cells report input / output tokens, in thousands per recorded task. Shaded cells are better
than the control arm of the same model (higher pass rate; token cells shaded when neither input nor
output tokens exceed control and at least one is lower). Detailed per-benchmark statistics can be
seen in Tables 5, 6, 7.


**DABStep** **PolicyDesk** **APIArch**


Model Arm Pass (%) _↑_ Tokens: in / out _↓_ Pass (%) _↑_ Tokens: in / out _↓_ Pass (%) _↑_ Tokens: in / out _↓_



GPT-6.1-Sol


Claude-Haiku-5.5



control 69.8 (1.0) 79.8 (2.4) / 3.8 (0.1) 61.6 (0.9) 43.0 (0.3) / 2.2 (0.0) 57.9 (2.4) 408.3 (3.0) / 11.1 (0.2)


control 75.6 (0.7) 52.7 (0.4) / 1.0 (0.0) 42.4 (0.2) 32.5 (1.2) / 1.6 (0.0) 72.2 (1.1) 193.2 (2.2) / 3.0 (0.0)

Codex 72.3 (0.7) 111.7 (2.2) / 1.2 (0.0) 42.0 (0.9) 95.4 (1.9) / 1.5 (0.0) 70.8 (0.4) 259.1 (1.4) / 3.9 (0.1)


control 59.2 (0.5) 845.1 (5.9) / 52.0 (0.8) 48.1 (2.1) 377.2 (1.7) / 38.7 (0.4) 74.4 (1.4) 1,757.6 (10.7) / 91.6 (2.1)


control 56.4 (1.4) 97.5 (1.5) / 4.7 (0.1) 39.9 (0.7) 109.3 (1.8) / 5.0 (0.0) 37.6 (2.4) 690.6 (5.4) / 27.8 (0.3)
ICL 31.2 (4.4) 644.3 (58.3) / 0.5 (0.1) 22.5 (2.7) 1,000.6 (43.2) / 1.4 (0.0) 31.8 (27.5) 3,924.6 (490.0) / 5.7 (0.9)
file store 55.6 (4.5) 97.5 (1.8) / 2.4 (0.1) 56.9 (33.3) 128.2 (16.4) / 3.3 (0.1) 7.8 (1.4) 338.8 (70.4) / 7.3 (1.3)
mem0 55.4 (2.1) 102.9 (4.3) / 4.8 (0.2) 49.2 (4.8) 101.9 (10.5) / 4.4 (0.4) 34.0 (0.4) 599.9 (39.4) / 22.6 (1.2)


control 56.3 (1.2) 129.9 (6.3) / 5.3 (0.2) 47.1 (0.4) 45.4 (1.1) / 4.3 (0.1) 27.5 (1.6) 779.1 (10.7) / 19.6 (0.9)


control 54.7 (0.8) 300.4 (74.3) / 22.8 (4.0) 55.5 (0.2) 391.0 (20.4) / 15.4 (1.4) 33.4 (2.0) 876.1 (20.4) / 34.1 (3.1)


control 50.4 (4.5) 178.8 (34.0) / 12.9 (1.8) 37.9 (2.1) 106.3 (8.0) / 11.7 (0.2) 44.1 (2.3) 1,023.4 (33.1) / 48.9 (0.8)



keeping previously relevant memory up to date remains a challenge.


**Reuse** **of** **unvalidated** **experience** **can** **propagate** **early** **errors.** Several configurations with external memory or carried context exhibit substantially greater variation across seeds than the memoryfree control. Our case studies suggest one explanation: agents retain early conclusions—including
incorrect or overly specific interpretations—and repeatedly reuse them without verification (Appendix D.2.1). Although task solving is inherently stochastic, this variability largely averages
out across tasks in the memory-free arm. With memory, early errors can instead influence many
subsequent decisions, amplifying differences across seeds. This pattern occurs with both external
memory and ICL. Reassessing prior conclusions or validating them against the task environment
before reuse may help mitigate this error propagation.


**4.2.** **Cross-attempt** **transfer**


In the cross-attempt setting, we allow up to 10 attempts per run, stopping once task success is
recorded, and use Best-of-10 as the baseline. Verifier feedback is required to determine whether
another attempt is needed. We therefore also examine how the frequency and level of detail of this
feedback affect performance. The full verifier feedback is referred to as _oracle_ _feedback_, as opposed
to _binary_ _feedback_, which only denotes task’s pass/fail state. EdgeBench does not provide a binary
success criterion; for this benchmark, the condition labeled binary feedback instead always tells the
model that its previous attempt failed and instructs it to continue solving the task. Throughout this
section, we use model-driven file store memory to illustrate the effects of memory.


9

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


_**4.2.1.**_ _**Retaining**_ _**experience**_ _**does**_ _**not**_ _**consistently**_ _**outperform**_ _**independent**_ _**retries**_


**Gains** **from** **memory** **depend** **on** **the** **model** **and** **task.** An effective memory system should
help agents learn from failed attempts and progressively narrow the search space. While repeated
sampling may eventually discover a successful solution by chance, memory can make this search
more efficient by guiding subsequent attempts away from unproductive approaches. This benefit,
however, depends on the model’s ability to diagnose failures and translate past experience into
actionable improvements. When solving SBV-hard (Figure 6), memory arms of smaller models such
as GPT-6-Luna, Qwen3.8-27B and Nemotron-3.5-Super-VL fail to outperform Best-of-N baseline,
while this is unlocked for the more capable Claude-Sonnet-5.5 and GPT-6.1-Sol.


On SWE-Marathon, we compare Anthropic and OpenAI models under different feedback levels and
experience-transfer mechanisms. As shown in Figure 7, retaining experience does not consistently
yield gains over independent sampling even for the most powerful models: with binary feedback, file
store matches Best-of-10 for GPT-6-Astra and solves only one additional task for Claude-Opus-5.5.
This indicates that memory alone does not guarantee self-improvement.



100%


80%


60%


40%



Claude Sonnet 5.5



![](../images/source-p10-1.png)



GPT-6.1-Sol


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-2.png)



GPT-6 Luna


1 2 3 4 5 6 7 8 9 10


Attempts per task



![](../images/source-p10-3.png)



Qwen3.8-27B


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-4.png)



Nemotron-3.5-Super-VL


1 2 3 4 5 6 7 8 9 10



20%
1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-5.png)

Best-of-N File store + binary feedback ICL + binary feedback


Figure 6 _|_ SWE-Bench-Verified-Hard: Scaling behavior of Best-of- _𝑁_ sampling versus _𝑁_ -fold reattempts with different forms of memory. Agents receive only binary feedback between attempts.
Under binary feedback, retained experience improves final success for Sonnet-5.5 and GPT-6.1-Sol,
provides no advantage for GPT-6-Luna and Qwen3.8-27B, and degrades performance for Nemotron3.5-Super-VL.



100%



GPT-6-Luna



Claude Haiku 5.5


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-6.png)



Claude Opus 5.5


1 2 3 4 5 6 7 8 9 10





GPT-6-Astra


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-7.png)



![](../images/source-p10-8.png)

80%


60%


40%


20%


0%
1 2 3 4 5 6 7 8 9 10



Claude Sonnet 5.5


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-9.png)





GPT-6.1-Sol


1 2 3 4 5 6 7 8 9 10



![](../images/source-p10-10.png)



![](../images/source-p10-11.png)

Attempts per task


Figure 7 _|_ SWE-Marathon: Pass rates versus number of attempts for a subset of 15 CPU tasks. The
model solvers are named above each figure. Each attempt starts with a fresh session and a reset
workspace; only agent-written memory notes/in-context history persist. We compare binary outcome
feedback against detailed verifier feedback, allowing up to 10 attempts per task and stopping upon
success. Token usage per setting is shown in Figure 13 and Table 9. More capable models use file
store memory more effectively and more efficiently.


10

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


_**4.2.2.**_ _**Feedback**_ _**detail**_ _**and**_ _**frequency**_ _**shape**_ _**the**_ _**benefits**_ _**of**_ _**memory**_


**Detailed** **verifier** **feedback** **strengthens** **memory-based** **self-improvement.** On SWEMarathon (Figure 7), detailed verifier feedback yields substantially higher performance than binary
feedback across all evaluated models, whether experience is retained in context or through an
external file store memory. Stronger models benefit more: with file store, GPT-6-Astra and Opus-5.5
achieve pass rates of 80.0% and 93.3% under detailed feedback, compared with 46.7% and 60.0%
under binary feedback. These results suggest that model capability and retained experience alone
are insufficient for reliable self-improvement: _diagnostic_ _feedback_ _helps_ _agents_ _turn_ _prior_ _failures_
_into_ _actionable_ _revisions_ . We additionally observe that more capable models use external file store

memory combined with oracle feedback more effectively and efficiently (Appendix D.1.2).


**The** **apparent** **benefit** **of** **memory** **changes** **with** **the** **interaction** **protocol.** EdgeBench
allows agents to improve through repeated verifier submissions, so gains attributed to memory may
also depend on access to feedback. We compare two protocols in Figure 8: ten attempts, each
starting in a fresh session with a single verifier submission; and five two-hour sessions, each allowing
unlimited verifier submissions. Under the ten-attempt protocol, carrying verifier feedback across
attempts (panel b) and using an external memory store (panel d) yield comparable gains over the
Best-of-10 independent-sampling baseline (panel a). Combining oracle feedback with either in-context
experience transfer (panel c) or external memory (panel e) yields further gains for GPT-6.1-Sol, but
no clear additional gains for Claude-Sonnet-5.5. Inspecting the trajectories, we find that Sonnet-5.5
ends its attempts substantially earlier than GPT-6.1-Sol and benefits more from additional attempts
with verifier feedback. These results highlight the need to account for attempt duration and feedback
frequency when evaluating the benefits of memory.


GPT-6.1-Sol Claude-Sonnet-5.5 10 attempts, max 2h per attempt 5 x 2h sessions, one mark every submission



(d) File store +

|Col1|Col2|71.7% (297)|
|---|---|---|
|||**71.0% (91)**<br>|
|||**53.8% (100)**<br>**63.3%**<br>**(453)**|
||||



10 [6] 10 [7] 10 [8]



(b) Control +

|Col1|Col2|Col3|
|---|---|---|
|||**57.9% (93)**<br>**71.9% (93**|
||||
||||



10 [6] 10 [7] 10 [8]



(c) ICL +

|Col1|Col2|Col3|
|---|---|---|
||**72.2%**|<br>** (284)**~~**73.9% (8**~~|
|||**50.2% (100)**<br>~~**55.3% (383)**~~|
||||



10 [6] 10 [7] 10 [8]



(e) File store +

|Col1|Col2|Col3|
|---|---|---|
||**7**|**65.6%**<br>**(332)**<br>**3.4% (89)**|
||**52**|**.4% (99)**<br>~~**62.2%**~~<br>**(530)**|
||||



10 [6] 10 [7] 10 [8]



80%


60%


40%



(a) Control

|Col1|Col2|Col3|
|---|---|---|
||**65**|**.1% (100)**|
||**49.4**|**% (100)**|
||||



10 [6] 10 [7] 10 [8]



Mean cumulative tokens per task


Figure 8 _|_ EdgeBench: Total token usage versus average max reward. Agents are evaluated under two
protocols. (1) Single submission: up to 10 attempts, each attempt ends when the agent calls `finish`
or hits the 2-hour limit; (2) Unlimited submission: 5 sessions of up to 2 hours each, during which the
agent may submit to the verifier as often as it likes. Numbers in parentheses give total submissions
per setting, i.e. how much verifier feedback each arm received. The two models respond differently:
GPT-6.1-Sol runs long attempts and hurts from frequent attempting and shorter attempts, whereas
Sonnet-5.5 runs short attempts and improves when it can submit frequently.


**Memory** **often** **preserves** **progress** **rather** **than** **diagnoses** **failure.** We did an audit on all
the memory events for the SWE-Marathon runs, as presented in Figure 9. More than 80% helpful
memory reads are concentrated around restoring work progress between the attempts, reducing
exploration costs. Opus-5.5 does it in a more explicit way, by saving artifacts that can be directly
copied over for later attempts, while GPT-6-Astra notes down instructions, from which agents can
easily reconstruct the previous task states. Moreover, we observe a small portion of memory reads in


11

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?



**Memory reads**

|Opus 5|Col2|Col3|.5|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|31|31|31|||68||
||||||||
|25|25|25|||75||
|**GPT-6**|**GPT-6**|**GPT-6**|** Astra**|** Astra**|||
|19|19||||78||
||||||||
|12|||||87||
||||||||



0 25 50 75 100
% of read calls



**Helpful reads: mechanism**

|Opus 5.5|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|30|30||||60|||||||
|||||||||||||
|29|29||||53|||||||
|**GPT-6 Astra**|**GPT-6 Astra**|||||||||||
|16|2|0|0||41|||10|10|||
|||||||||||||
|||81|81|81||||19|19|19|19|
|||||||||||||



0 25 50 75 100
% of helpful reads



binary


oracle


binary


oracle



**Memory writes**

|Opus 5|Col2|Col3|.5|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|11||||88|||
||||||||
|18|18|||81|||
|**GPT-6**|**GPT-6**|**GPT-6**|** Astra**||||
|9|||8|5||6|
||||||||
|6||||92|||
||||||||



0 25 50 75 100
% of write calls



Helpful Neutral Harmful helpful reads, by mechanism
Artifact restore Spec / codebase
Tooling / scripts Env. gotcha



Spec / codebase
Env. gotcha



Status / progress
Failure diagnosis



Other



Figure 9 _|_ Memory behaviors auditing for SWE-Marathon runs. Artifact restore means a saved work
product (tarball, source mirror, snapshot) that can be unpacked or copied back into the workspace,
which saves rebuilding from scratch; Tooling/scripts mean a reusable program kept in `/memory` that
the agent runs or rewrites, of which the value is in the logic. Spec/codebase means prose or notes
about the task spec or codebase: requirements, API details, structure, which the agent reads and
then writes code itself. A full analysis across all 6 models is available at Figure 18.


failure analysis, which are lessons agents summarized from earlier attempts, and deadends to avoid.
