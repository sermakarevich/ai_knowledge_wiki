> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# UCB Scoring, Controller Search, Archive Schema and A/B Tests
**In one sentence:** The chunk defines the UCB-style node score over measured speedup, gives the final-run controller (Alg. C2) and coded-tree baseline (Alg. C3) with A/B settings, quantifies per-candidate tool use, and specifies the append-only archive schema plus the E.1–E.3 A/B test designs and results.
## Key points
- Node score uses `spd(n)` (measured speedup over `tb`), `best` (top speedup among live nodes), `visits(n)` (children count), and `|A|` (archive size), shaped like a UCB but only a priority rule with nothing passed up the tree.
- A/B settings are ω0 = 4, γ = 0.6, ωmin = 1 (widths 4, 2, 1), g = 3, m = 0.15 in speedup units.
- Controller search (Alg. C2) dispatches children via Query/Expand tool calls, enforces deadline T and backstop budget B, waits for slots, re-invokes the policy up to 20 counted times, then reports the best correct node.
- Per scored candidate, a child averages about 3.2 shell commands, 2.0 archive queries, 1.5 compile checks, 1.1 code fetches, 1.0 evaluation, 0.97 tool searches, and profiles on only 1.8% of candidates.
- Coded-tree baseline (Alg. C3) expands in rounds with decaying width, scores live nodes with UCB, picks top max(1, ⌊slots/ω⌋), and prunes non-best nodes with visits ≥ g and spd < max spd − m.
- Archive is an append-only ledger plus one folder per candidate: candidate id hashes the code, files written before the ledger row, database rebuilt from ledgers, agents get read-only per-run views.
- E.1 (38 paired problems, 24 h/arm) adopts the controller: better on 35/38 at equal time with geomean ratio 1.143 (p ≈ 7×10⁻⁸), but at equal count better on only 15, worse on 23 — the lead comes from attempt rate.
- E.2 finds engines within ~3% (round 2) so Claude stays inside the controller; E.3 (233 paired, ~23 h of 48 h) finds mandatory references give ratio 0.981 with p ≈ 0.24, i.e. no measured lift.
---
## UCB score definition
**Covers:** score definition + A/B settings

> "where spd(𝑛) is node 𝑛's measured speedup over 𝑡𝑏 , best is the top speedup among live nodes, visits(𝑛) is the number of children node 𝑛 already has, and |𝐴| is the number of nodes in the archive. The score has the shape of an upper-confidence bound but is a priority rule, not a bandit estimate: each node is one fixed kernel with one measured speedup, and nothing is passed up the tree."

- A/B settings: 𝜔0 = 4, 𝛾 = 0.6, 𝜔min = 1 (widths 4, 2, 1), 𝑔 = 3, 𝑚 = 0.15 in speedup units.
- Agent instructions note: "The controller and the children follow fixed instructions in our code, which we do not publish."

## Algorithm C2 — Controller search for one problem (final run)
**Covers:** Algorithm C2, steps 1–22

Require: problem P, run r, child slots, deadline T, backstop budget B, LLM controller π; archive A of run r (after a warm restart it already holds this run's work). Ensure: every child that started runs to its end; the best node is reported.

| Step | Action |
|---|---|
| 1–2 | used ← 0; π.start(definition of P) |
| 3–4 | While π issues tool calls (policy is π's, not coded): Query(q) returns rows of SQL query q over A |
| 5–13 | Expand(p, D): if now ≥ T or used ≥ B return "stop"; for each d ∈ D, if slot free and used < B, used += 1 and start Child(P, r, p, d, N) in background, else mark d not started (not charged) |
| 14–15 | Wait until a slot frees (up to 15 min if D empty and a slot free); return finished/running children, free slots, new candidates with notes, minutes left, flags on bests that failed a check |
| 17–19 | If π ends turn with > 10 min and budget left, re-invoke π with real clock (up to 20 counted times; API errors retried, not counted) |
| 21–22 | Wait for all running children; return the correct node in A with highest reward |

## Tool calls per scored candidate (Figure 12)
**Covers:** Figure 12 ratios

> "Per scored candidate: about 3 shell commands and 2 archive queries"

| Tool | Calls per scored candidate |
|---|---|
| shell command | 3.2 |
| archive query | 2.0 |
| compile check | 1.5 |
| code fetch | 1.1 |
| evaluation | 1.0 |
| tool search | 0.97 |
| everything else (11 tools) | 0.07, incl. profile on 1.8% of candidates |

Figure caption (verbatim): "Figure 12. Per scored candidate, a child runs about 3 shell commands, 2 archive queries and 1.5 compile checks, and profiles on under 2% of candidates. Ratios to the one evaluation per scored candidate."

## Algorithm C3 — Tree arm with UCB-style score (A/B baseline)
**Covers:** Algorithm C3, steps 1–19

Require: problem P, run r, start width ω0, decay γ, minimum width ωmin, child slots, margin m, grace g, c = 0.7, backstop B, deadline T, archive A.

| Step | Action |
|---|---|
| 1–2 | If A empty, try up to 3 cold roots Child(P, r, ⊥, ⊥, 1) |
| 3–4 | i ← 0; pruned ← ∅; e ← 0; while e < B and now < T |
| 5 | ω ← max(ωmin, round(ω0 · γ^i)) — this round's width |
| 6–8 | best ← highest spd over live nodes; visits(n) ← nodes whose parent is n; score every live node with UCB(n); picks ← top max(1, ⌊slots/ω⌋) live nodes by UCB |
| 9–11 | For each pick n: start ω children Child(P, r, n, ⊥, 1) with no direction; e ← e + ω |
| 12 | Wait for the whole batch |
| 13–16 | For each n ∉ pruned that is not best: if visits(n) ≥ g and spd(n) < max spd − m then prune n |
| 17–19 | i ← i+1; return node with highest spd |

## Appendix D — Archive schema
**Covers:** Appendix D (design choices, views, folders, Table D1)

> "The archive is the search's memory: every scored kernel, every workload time, every profile, every robustness check and every agent step. Each run of each problem writes an append-only ledger plus one folder per candidate on shared storage. A candidate's files are written first and its ledger row last, so a row always points to complete files. The candidate id is a hash of the code, so a replay after a crash adds no duplicate. The database is a copy rebuilt from the ledgers, never written by agents."

Design choices:
1. A copy, not a store: ledgers are the only write location; database rebuilt from them (§3.1).
2. Agents only read: read-only connection plus a SQL authorizer refusing writes ("we added the authorizer after a review found a write statement that slipped past an older check").
3. Each agent sees its own run: query answered from a small database built from its own run's ledger.
4. Big files stay outside: code and profiles on shared storage; database points to each.
5. One schema for people and agents: same tables exported for analytics, so the same SQL runs on both.

Views: one row per run and problem, each run's best correct candidate, and best correct candidate per problem across runs (people use this one; agents never did in the final run). Controller's archive tool also gives each node's descendant statistics.

Candidate folder: the kernel exactly as sent to the GPU tools, its evaluation result and metadata; agent sessions stored as one transcript per session.

Table D1 (tables; most rows hang off a candidate):

| Table | One row is | Relations |
|---|---|---|
| candidates | one scored kernel in one run (a tree node) | points to parent candidate in same run (tree edge; none for root) |
| evaluation | one candidate on one workload | belongs to a candidate; joins published workload times |
| official_anchors | one workload of one problem, as published by benchmark | holds published baseline and SOL times |
| problem_meta | one problem | describes the problem behind every run |
| profiles | one profiled candidate | belongs to a candidate |
| robustness | one robustness-check result | belongs to a candidate |
| trace | one step of one agent session | may name the candidate the step produced |

## Appendix E — A/B tests in full (Table E1, E.1–E.3)
**Covers:** Table E1 + §§E.1–E.3

| Test | Problems (n) | Horizon | Result | Verdict |
|---|---|---|---|---|
| E.1 Controller vs coded tree | 38 paired | 24 h per arm | controller better on 35 of 38 at equal time; at equal count, better on 15, worse on 23 | Controller adopted |
| E.2 Which engine | 4; then 38 pairs | 600 min; E.1 | engines within ∼3% | Claude inside controller |
| E.3 Mandatory references | 233 paired | ∼23 h of 48 h | ratio 0.981; p-value ≈ 0.24 | No measured lift |
| E.4 Structural steering | 4 stuck runs | 210 min | −0.30% to +0.05% | Screening null; not shipped |
| E.5 Share sibling designs (FI) | 24 paired | about a day | sharing better on 9 of 24 | No gain; left off |
| E.6 Design-switch mode (FI) | 4 vs 4 | short window | 77.8% vs 3.6% switched | Kept on FI |

E.1 question: "Does LLM node selection beat a coded UCB-style tree (Algorithm C3) with the same Claude child agents and the same archive design?" Setup: Phase 1 harness; 40 problems stratified over all four boards (L1 16, L2 14, Quantization 6, FlashInfer-Bench 4), 38 correct in both arms; one run per arm with 24 h budget (§6.1); median run span 20.5–21.5 h in both arms. Result: best official-baseline speedup per problem, paired; at equal wall-clock time geomean ratio 1.143 (sign test p ≈ 7×10⁻⁸). Why it wins: "The lead comes from the attempt rate (§6.1). The arms differ in batch width, directions and pruning: the tree narrows its width quickly (4, 2, 1), leaving slots idle, while the controller keeps dispatching full batches." Round 2 (4 problems, 600 min per config): tree and controller tied 2–2, margins 1–3% on three of four.

E.2 question: "Which model should the children run?" Rounds 1–2 on 4 problems (one per board), then 38 pairs of E.1. Round 2 (600 min each): three engines' best speedups within ~3%; round 1 Codex made 4–7× more candidates and did not win. In E.1, inside controller Claude beat the mix 28–10 and Codex 31–7; inside tree, mix beat Claude 25–13. Confounds: engine and steering interact; round 1 budgets unequal. Kept Claude inside controller.

E.3 question: "Does making the optional references mandatory raise final speedups?" Phase 2 harness as in §6.2; 233 problems paired; stopped after ~23 h of planned 48 h. Ratio of best speedups, gated over control: geomean 3.87 vs 3.94; sign test p ≈ 0.24. Arms crossed: on 36 problems gated led early and control passed later, reverse on 34. Confounds: gated arm lost host time for ~half the test to a watchdog bug and was throttled harder (12.3% vs 8.2% of children ended by throttling); both cut against it, so small benefit not ruled out. References stayed optional.
