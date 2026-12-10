# **Evaluation** **and** **the** **GDPval** **trade-off.** On

**Evaluation** **and** **the** **GDPval** **trade-off.** On an M4 checkpoint at max reasoning effort across our
150-task internal coding benchmark and 63 GDPval tasks (Patwardhan et al., 2026) (three runs per
task; Table 4 and Figure 11), PTC cuts tokens per run by 23% and 44% (0 _._ 77× and 0 _._ 56×) and
model requests by 28% and 36% (0 _._ 72× and 0 _._ 64×), mainly by eliminating repeated reads of cached
context. Coding score rises by +2 _._ 0 pt (49 _._ 1 → 51 _._ 1, 95% CI [−0 _._ 2 _,_ +4 _._ 7], with no pre-registered
margin). On GDPval, mean score shifts by −1 _._ 7 pt (81 _._ 9 → 80 _._ 2, 95% CI [−4 _._ 6 _,_ +0 _._ 7]). Timed-out and
prematurely terminated zero-score runs (four vs. two) account for most of that difference (excluding
affected pairs leaves −0 _._ 7 pt across 184 matched runs), but post-hoc exclusion violates Section 2.4
and no margin was fixed in advance: under Table 2, PTC on GDPval cannot be claimed as a valid
optimization and is reported separately as a cost-saving quality trade-off. An earlier matched-build
M3.1-Flash round on the same suites similarly cut tokens by 13% and 35% and requests by 11% and
31% without significant score change (Appendix B.5, Table 18).

Benchmark Score (0–100) Tokens/run (M) Requests/run

Internal coding benchmark (150 tasks) 49.1 → 51.1 8.08 → 6.24 (−23%) 73.4 → 52.8 (−28%)
GDPval (63 tasks) 81.9 → 80.2 14.92 → 8.36 (−44%) 93.9 → 59.7 (−36%)

Table 4 | PTC off → on with an M4 checkpoint at max effort (three runs per task; scores over all
scheduled runs with failures scored zero; tokens, including cache reads, and requests over completed
runs, 450/450 and 189/188; judge excluded; Appendix B.5).

**3.4.** **Prefix-Cache-Friendly Design**

Serving prefix caches (Gim et al., 2024) match only up to the first differing byte; every subsequent
token pays an extra ( _𝛼_ u − _𝛼_ c) in Eq. (3). MiniMax Code enforces one layout invariant: session-mutable
fields never precede immutable prefix blocks, and unavoidable early catalogs—both the MCP tool list
(Section 3.2) and the system-prompt `<available_skills>` catalog—are frozen per compaction
window, reporting mid-window changes as trailing user-message notices (Appendix D.1).

Replaying request assembly across 61 installed skills (17 built-in, 44 user; 512k window, stub provider;
Appendix B.4) shows that mutating skills without freezing alters the 6.8k system prompt starting at
token 863–4,531 and invalidates the entire conversation history—adding ∼ 120k weighted tokens on
a 150k history at _𝛼_ c = 0 _._ 2—whereas freezing keeps the system prompt byte-identical in every scenario
for a one-turn 140–296-token notice (Table 5). To bound catalog size when users install hundreds of
skills, every enabled skill appears by name while whole descriptions fill a min(2% of window _,_ 5 _,_ 000)token budget ranked by 30-day-decayed usage: from 25 to 2,000 skills, the catalog grows only from
3.1k to 9.6k tokens on a 128k window (3.3k to 12.6k on 1M), capping marginal skill holding cost to
its name (Section 5).

**3.5.** **Compaction and Memory**

For long-horizon sessions, MiniMax Code bounds _𝐻_ _𝑗_ at two levels (building on multi-agent delegation (Wu et al., 2023) and paged context memory (Packer et al., 2023)): splitting execution into
isolated task sessions so the persistent coordinator (Bunny, Section 4.1) never ingests raw tool outputs,

15

MiniMax Code: Harness Engineering for Agent Efciency

Each square is one model request, in call order; color = main action of the request.

Read / search Edit / write Run command

Other Final reply Program combining ≥2 tool calls

**(a) Coding: add “Delete topic” to the topic action sheet (zulip-mobile; hidden tests)**

**PTC off**
134 req.

**PTC on**
64 req.
34 of 63 programs combine ≥2 tool calls

Median of 3 runs per mode: 134 →64 requests, 11.34M →7.18M tokens, 17.6 →19.5 min of agent time; hidden tests
passed in all 6 runs.
Requests per run: off 141/134/109; on 64/94/64. Rows show the run with the median request count in each mode.

**(b) Office document: write a change-control SOP (GDPval; DOCX, rubric-scored)**

**PTC off**
96 req.

**PTC on**
44 req.
25 of 42 programs combine ≥2 tool calls

Median of 3 runs per mode: 96 →44 requests, 10.75M →4.93M tokens, 21.0 →13.9 min of agent time; scores
0.92/0.84/0.87 →0.82/0.85/0.87.
Requests per run: off 115/84/96; on 51/43/44. Rows show the run with the median request count in each mode.

Figure 11 | Illustrative request timelines on the median-request runs of two coding and GDPval
tasks on an M4 checkpoint: median requests fell from 134 to 64 on a Zulip Mobile coding task (6/6
passed) and from 96 to 44 on a GDPval procedure task (three-run mean score 0 _._ 875 → 0 _._ 845; plotted
median-request runs 0 _._ 87 → 0 _._ 87).

Freeze of Freeze on

Change between two turns Identical First difering token System prompt after it Identical Notice

Add one skill no 1,068 5,737 yes 142
Remove one skill no 4,352 2,404 yes 140
Edit one description no 4,531 2,257 yes 296
Install a plugin with five skills no 863 5,934 yes 245
No change yes - 0 yes 0

Table 5 | Request-assembly replay after a skill change (61 skills, 512k window, estimated tokens).
Freezing keeps the system prompt byte-identical and appends a single notice after the cached prefix.

16

MiniMax Code: Harness Engineering for Agent Efciency

and compacting the coordinator asynchronously with on-demand transcript retrieval (Figure 12).

**Coordinator–worker** **hand-offs** **and** **two-model** **routing.** The coordinator interprets requests,
dispatches project-scoped task sessions (runtime-capped at depth one), and reviews structured
completion reports (goal, criteria, status, and head/tail excerpts), passing the user’s verbatim words
and ≤ 500-token active ledger constraints downward as non-persisted reminders while shared
workspace conventions live in `AGENTS.md` . Because coordinator and worker contexts are disjoint,
they bind models independently: keeping M4 on coordination (∼10% of tokens) while routing
bounded worker execution (∼90% of tokens) to M3.1-Flash or DeepSeek-V4.1-Flash-1017 shifts

_𝜏_ _𝐶_
optimization from single-model to multi-model cost, Eq. (4) (evaluated in Section 4.4), trading a
per-worker static-prefix start cost against bounded coordinator history (Section 8.1).

**(a) Message fow**

|Col1|: goal,<br>assignment_create<br>,<br>done_when user_words<br>(verbatim user request)|Task session<br>(one per assignment)<br>ordinary agent sessions<br>in a project or space;<br>load project rules; routed<br>worker model (e.g.,<br>Flash High); depth-1 cap|Col4|
|---|---|---|---|
||`assignment_create`: goal,<br>`done_when`, `user_words`<br>(verbatim user request)<br>|**Task session**<br>**(one per assignment)**<br>ordinary agent sessions<br>in a project or space;<br>load project rules; routed<br>worker model (e.g.,<br>Flash High); depth-1 cap||
|**State held outside any context window**<br>**Task graph**<br>who dispatched,<br>goal, rounds, closure<br>**Working-state ledger**<br>corrections, constraints,<br>open questions<br>**Space context**<br>goal and conventions<br>of a workspace<br>**Conversation log**<br>full transcript,<br>searchable|**State held outside any context window**<br>**Task graph**<br>who dispatched,<br>goal, rounds, closure<br>**Working-state ledger**<br>corrections, constraints,<br>open questions<br>**Space context**<br>goal and conventions<br>of a workspace<br>**Conversation log**<br>full transcript,<br>searchable|**State held outside any context window**<br>**Task graph**<br>who dispatched,<br>goal, rounds, closure<br>**Working-state ledger**<br>corrections, constraints,<br>open questions<br>**Space context**<br>goal and conventions<br>of a workspace<br>**Conversation log**<br>full transcript,<br>searchable|**State held outside any context window**<br>**Task graph**<br>who dispatched,<br>goal, rounds, closure<br>**Working-state ledger**<br>corrections, constraints,<br>open questions<br>**Space context**<br>goal and conventions<br>of a workspace<br>**Conversation log**<br>full transcript,<br>searchable|

**(b) Coordinator context (one segment)**

![](../images/source-p17-1.png)

_𝐿_ max = window − min(max output _,_ window/4).
Header budget: min(0 _._ 2 _𝐿_ soft _,_ 25k) tokens.
Older detail is retrieved from the log on demand.

**(c) Properties**

_𝐿_

|hard line095max|Col2|Col3|
|---|---|---|
|**hard line** ≈0_._95_ 𝐿_max|**hard line** ≈0_._95_ 𝐿_max||
|growth room|growth room||
|**Background compactor**<br>summary + ledger delta<br>   nd,<br>   rn|**Background compactor**<br>summary + ledger delta<br>   nd,<br>   rn||
|**Background compactor**<br>summary + ledger delta<br>   nd,<br>   rn|**Background compactor**<br>summary + ledger delta|**Background compactor**<br>summary + ledger delta|

**Isolation**
A task sees its brief, the user’s

words and shared state,
not the coordinator’s turns.

**Hand-off** **up**
Only the final reply returns;

the full transcript stays in
the task session for review.

**Long** **horizon**
Constraints live in the ledger,
not in summaries, so rebuilding

a segment does not drop them.

Figure 12 | Coordinator and task sessions in MiniMax Code. Task sessions never inherit coordinator
history; the coordinator receives structured reports rather than intermediate tool traces.

17

MiniMax Code: Harness Engineering for Agent Efciency

**Asynchronous compaction, retrieval, and long-term memory.** When coordinator input crosses
_𝐿_ soft = 0 _._ 6 _𝐿_ max, the runtime summarizes covered turns in the background (≤ min(0 _._ 2 _𝐿_ soft _,_ 25k)
tokens) and swaps the header before the next turn without rewriting the constraint ledger, while
older details remain searchable on demand and cross-session notes are extracted during idle/archive
windows. On an audited 8-conversation, 144-question subset of BEAM’s 1M tier (Tavakoli et al.,
2025) with M3.1-Flash (Appendix B.4; Table 6 and Figure 13), lowering the compaction trigger
from 0 _._ 95 _𝐿_ max to 0 _._ 6 _𝐿_ max with retrieval cuts main-request cost by 28% (1 _._ 03× → 0 _._ 74×, −26% vs.
default compaction) at unchanged score (+0 _._ 033, 95% CI [−0 _._ 03 _,_ +0 _._ 09]), whereas turning retrieval

_._ _._
off drops score from 0 65 back to 0 47. Main-request cost excludes background compaction calls:

_._ _𝐿_ _._ _𝐿_
although lowering the trigger from 0 95 max to 0 6 max raises compactions per conversation from

_._ _._ _._ _._ _._
4 25 (default) to 7 9, each call summarizes a proportionally shorter segment (1 55M–1 62M vs. 1 40M
cumulative compactor input tokens), keeping uncached upper-bound compactor spend flat across all

_._ _𝐿_
four thresholds ($0.23–$0.27 per conversation, or 11%–12% of main-request cost at 0 6 max) for a
combined replay-plus-compaction cost of 0 _._ 77× (−23% vs. default compaction).

Confguration Compaction line On-demand retrieval Main-request cost Per-turn context Mean score (95% CI)

Default compaction 0 _._ 95 _𝐿_ max None 1.00× 185k 0.47 (0.41–0.52)
Coordinator 0 _._ 95 _𝐿_ max On 1.03× 181k 0.62 (0.53–0.69)
Coordinator 0 _._ 8 _𝐿_ max On 0.92× 164k 0.66 (0.59–0.71)
Coordinator 0 _._ 7 _𝐿_ max On 0.83× 148k 0.65 (0.58–0.72)
Coordinator 0 _._ 6 _𝐿_ max On **0.74** × 130k **0.65** (0.59–0.71)
Coordinator 0 _._ 6 _𝐿_ max Of 0.74× [†] 130k [†] 0.47 (0.43–0.52)

Table 6 | **Not comparable to public BEAM leaderboards.** Compaction-line sweep on adapted BEAM
(M3.1-Flash; scores and per-turn context over 8 conversations, shadow-billed main-request costs over

_._ _𝐿_
3 excluding background compaction and idle memory extraction; Appendix B.4). [†] Shares the 0 6 max
replay trajectory with Retrieval On; retrieval is toggled only during post-replay probing.

0.75

0.70

0.65

0.60

0.55

0.50

0.45

0.40
