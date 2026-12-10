[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation and the GDPval Trade-off
**In one sentence:** On an M4 checkpoint at max effort PTC cuts tokens by 23% (coding) and 44% (GDPval) and requests by 28% and 36% with a +2.0 pt coding gain but a −1.7 pt GDPval shift that fails the pre-registered validity gate, so it is reported as a cost-saving quality trade-off rather than a valid optimization, supported by prefix-cache-friendly freezing and coordinator–worker compaction designs.
## Key points
- PTC on internal coding benchmark (150 tasks, 3 runs/task): score 49.1 → 51.1 (+2.0 pt, 95% CI [−0.2, +4.7], no pre-registered margin), tokens/run 8.08M → 6.24M (−23%, 0.77×), requests/run 73.4 → 52.8 (−28%, 0.72×).
- PTC on GDPval (63 tasks, 3 runs/task): mean score 81.9 → 80.2 (−1.7 pt, 95% CI [−4.6, +0.7]); tokens/run 14.92M → 8.36M (−44%, 0.56×); requests/run 93.9 → 59.7 (−36%, 0.64×).
- GDPval dip is driven by timed-out and prematurely terminated zero-score runs (four vs. two); excluding affected pairs leaves −0.7 pt across 184 matched runs, but post-hoc exclusion violates Section 2.4 and no margin was fixed in advance, so under Table 2 PTC on GDPval cannot be claimed as valid.
- Illustrative medians (Figure 11): Zulip Mobile coding task 134 → 64 requests, 11.34M → 7.18M tokens, 17.6 → 19.5 min agent time with hidden tests passed in all 6 runs; GDPval SOP task 96 → 44 requests, 10.75M → 4.93M tokens, 21.0 → 13.9 min.
- Prefix-cache invariant: session-mutable fields never precede immutable prefix blocks; MCP tool list and `<available_skills>` catalog are frozen per compaction window, with mid-window changes reported as trailing user-message notices.
- Freezing vs. mutating (61 installed skills: 17 built-in, 44 user; 512k window): mutating alters the 6.8k system prompt starting at token 863–4,531 and adds ~120k weighted tokens on a 150k history at α_c = 0.2, while freezing keeps it byte-identical for a 140–296-token notice.
- Compaction with retrieval (BEAM 1M-tier subset, 8 conversations / 144 questions, M3.1-Flash): lowering trigger from 0.95 L_max to 0.6 L_max cuts main-request cost 1.03× → 0.74× (−28%, −26% vs. default) at unchanged score (+0.033, 95% CI [−0.03, +0.09]), while retrieval-off drops score 0.65 → 0.47.
---
## PTC evaluation: coding gain vs. GDPval trade-off
**Covers:** Table 4 and Figure 11 (M4 checkpoint, max reasoning effort, three runs per task)

Benchmark | Score (0–100) | Tokens/run (M) | Requests/run
---|---|---|---
Internal coding benchmark (150 tasks) | 49.1 → 51.1 | 8.08 → 6.24 (−23%) | 73.4 → 52.8 (−28%)
GDPval (63 tasks) | 81.9 → 80.2 | 14.92 → 8.36 (−44%) | 93.9 → 59.7 (−36%)

Table 4 | PTC off → on with an M4 checkpoint at max effort (three runs per task; scores over all scheduled runs with failures scored zero; tokens, including cache reads, and requests over completed runs, 450/450 and 189/188; judge excluded; Appendix B.5).

Verbatim findings from the chunk:

> "PTC cuts tokens per run by 23% and 44% (0.77× and 0.56×) and model requests by 28% and 36% (0.72× and 0.64×), mainly by eliminating repeated reads of cached context."

> "Coding score rises by +2.0 pt (49.1 → 51.1, 95% CI [−0.2, +4.7], with no pre-registered margin)."

> "On GDPval, mean score shifts by −1.7 pt (81.9 → 80.2, 95% CI [−4.6, +0.7])."

> "Timed-out and prematurely terminated zero-score runs (four vs. two) account for most of that difference (excluding affected pairs leaves −0.7 pt across 184 matched runs), but post-hoc exclusion violates Section 2.4 and no margin was fixed in advance: under Table 2, PTC on GDPval cannot be claimed as a valid optimization and is reported separately as a cost-saving quality trade-off."

Earlier matched-build control:

> "An earlier matched-build M3.1-Flash round on the same suites similarly cut tokens by 13% and 35% and requests by 11% and 31% without significant score change (Appendix B.5, Table 18)."

Figure 11 — illustrative request timelines (median-request runs, M4 checkpoint):

- (a) Coding: add "Delete topic" to the topic action sheet (zulip-mobile; hidden tests). PTC off 134 req.; PTC on 64 req.; 34 of 63 programs combine ≥2 tool calls. Median of 3 runs per mode: 134 → 64 requests, 11.34M → 7.18M tokens, 17.6 → 19.5 min of agent time; hidden tests passed in all 6 runs. Requests per run: off 141/134/109; on 64/94/64.
- (b) Office document: write a change-control SOP (GDPval; DOCX, rubric-scored). PTC off 96 req.; PTC on 44 req.; 25 of 42 programs combine ≥2 tool calls. Median of 3 runs per mode: 96 → 44 requests, 10.75M → 4.93M tokens, 21.0 → 13.9 min of agent time; scores 0.92/0.84/0.87 → 0.82/0.85/0.87. Requests per run: off 115/84/96; on 51/43/44.

> "Figure 11 | Illustrative request timelines on the median-request runs of two coding and GDPval tasks on an M4 checkpoint: median requests fell from 134 to 64 on a Zulip Mobile coding task (6/6 passed) and from 96 to 44 on a GDPval procedure task (three-run mean score 0.875 → 0.845; plotted median-request runs 0.87 → 0.87)."

## Prefix-cache-friendly design
**Covers:** Section 3.4, Table 5

Serving prefix caches match only up to the first differing byte; every subsequent token pays an extra (α_u − α_c) in Eq. (3). MiniMax Code enforces one layout invariant:

> "session-mutable fields never precede immutable prefix blocks, and unavoidable early catalogs—both the MCP tool list (Section 3.2) and the system-prompt `<available_skills>` catalog—are frozen per compaction window, reporting mid-window changes as trailing user-message notices (Appendix D.1)."

Replay result (61 installed skills — 17 built-in, 44 user; 512k window; stub provider; Appendix B.4):

> "mutating skills without freezing alters the 6.8k system prompt starting at token 863–4,531 and invalidates the entire conversation history—adding ∼120k weighted tokens on a 150k history at α_c = 0.2—whereas freezing keeps the system prompt byte-identical in every scenario for a one-turn 140–296-token notice (Table 5)."

Catalog-size bound when users install hundreds of skills: every enabled skill appears by name while whole descriptions fill a min(2% of window, 5,000)-token budget ranked by 30-day-decayed usage:

> "from 25 to 2,000 skills, the catalog grows only from 3.1k to 9.6k tokens on a 128k window (3.3k to 12.6k on 1M), capping marginal skill holding cost to its name (Section 5)."

| Change between two turns | Freeze off: first differing token | Freeze off: system prompt after it | Freeze on: identical | Freeze on: notice |
|---|---|---|---|---|
| Add one skill | 1,068 | 5,737 | yes | 142 |
| Remove one skill | 4,352 | 2,404 | yes | 140 |
| Edit one description | 4,531 | 2,257 | yes | 296 |
| Install a plugin with five skills | 863 | 5,934 | yes | 245 |
| No change | - | 0 | yes | 0 |

Table 5 | Request-assembly replay after a skill change (61 skills, 512k window, estimated tokens). Freezing keeps the system prompt byte-identical and appends a single notice after the cached prefix.

## Compaction and memory: coordinator–worker hand-offs
**Covers:** Section 3.5 (Figure 12, Table 6)

For long-horizon sessions, MiniMax Code bounds H_j at two levels by splitting execution into isolated task sessions so the persistent coordinator (Bunny, Section 4.1) never ingests raw tool outputs, and by compacting the coordinator asynchronously with on-demand transcript retrieval (Figure 12).

Coordinator–worker hand-offs and two-model routing: the coordinator interprets requests, dispatches project-scoped task sessions (runtime-capped at depth one), and reviews structured completion reports (goal, criteria, status, and head/tail excerpts), passing the user's verbatim words and ≤500-token active ledger constraints downward as non-persisted reminders while shared workspace conventions live in `AGENTS.md`. Because coordinator and worker contexts are disjoint, they bind models independently:

> "keeping M4 on coordination (∼10% of tokens) while routing bounded worker execution (∼90% of tokens) to M3.1-Flash or DeepSeek-V4.1-Flash-1017 shifts τ_C optimization from single-model to multi-model cost, Eq. (4) (evaluated in Section 4.4), trading a per-worker static-prefix start cost against bounded coordinator history (Section 8.1)."

![Coordinator context, one segment](images/source-p17-1.png)

Figure 12 (in-chunk caption): Coordinator and task sessions in MiniMax Code. Task sessions never inherit coordinator history; the coordinator receives structured reports rather than intermediate tool traces. In-chunk formula notes: L_max = window − min(max output, window/4); header budget: min(0.2 L_soft, 25k) tokens; older detail is retrieved from the log on demand.

Asynchronous compaction, retrieval, and long-term memory: when coordinator input crosses L_soft = 0.6 L_max, the runtime summarizes covered turns in the background (≤ min(0.2 L_soft, 25k) tokens) and swaps the header before the next turn without rewriting the constraint ledger, while older details remain searchable on demand and cross-session notes are extracted during idle/archive windows.

BEAM result (audited 8-conversation, 144-question subset of BEAM's 1M tier, M3.1-Flash, Appendix B.4; Table 6):

> "lowering the compaction trigger from 0.95 L_max to 0.6 L_max with retrieval cuts main-request cost by 28% (1.03× → 0.74×, −26% vs. default compaction) at unchanged score (+0.033, 95% CI [−0.03, +0.09]), whereas turning retrieval off drops score from 0.65 back to 0.47."

Compactor-cost note: main-request cost excludes background compaction calls; lowering the trigger from 0.95 L_max to 0.6 L_max raises compactions per conversation from 4.25 (default) to 7.9, each summarizing a proportionally shorter segment (1.55M–1.62M vs. 1.40M cumulative compactor input tokens), keeping uncached upper-bound compactor spend flat across all four thresholds ($0.23–$0.27 per conversation, or 11%–12% of main-request cost at 0.6 L_max) for a combined replay-plus-compaction cost of 0.77× (−23% vs. default compaction).

| Configuration | Compaction line | On-demand retrieval | Main-request cost | Per-turn context | Mean score (95% CI) |
|---|---|---|---|---|---|
| Default compaction | 0.95 L_max | None | 1.00× | 185k | 0.47 (0.41–0.52) |
| Coordinator | 0.95 L_max | On | 1.03× | 181k | 0.62 (0.53–0.69) |
| Coordinator | 0.8 L_max | On | 0.92× | 164k | 0.66 (0.59–0.71) |
| Coordinator | 0.7 L_max | On | 0.83× | 148k | 0.65 (0.58–0.72) |
| Coordinator | 0.6 L_max | On | **0.74**× | 130k | **0.65** (0.59–0.71) |
| Coordinator | 0.6 L_max | Off | 0.74× [†] | 130k [†] | 0.47 (0.43–0.52) |

Table 6 | **Not comparable to public BEAM leaderboards.** Compaction-line sweep on adapted BEAM (M3.1-Flash; scores and per-turn context over 8 conversations, shadow-billed main-request costs over 3 excluding background compaction and idle memory extraction; Appendix B.4). [†] Shares the 0.6 L_max replay trajectory with Retrieval On; retrieval is toggled only during post-replay probing.
