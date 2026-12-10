[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SIM Method and Agentic Loop
**In one sentence:** The proposer and selector both read the full Self-Improvement Memory record to propose and screen harness edits, and only the selected edit with its measured outcome is appended to memory each round, with four transfer conditions comparing how much of that memory carries into a new benchmark or model.
## Key points
- The outer loop improves a harness on evolve-set tasks: the proposer reads code plus history and proposes k edits, and the selector screens candidates, verifies, and selects, starting from (Hs, Ms).
- Each memory entry is `mi = ci, [(aij, oij, pij)]j` (Eq. 2), where j indexes attempts in order and Mt = {mi} is the current memory.
- Each attempt stores the modification and rationale aij, predicted and observed task outcomes oij, and provenance pij (domain, benchmark, policy, and round).
- Predictions of which tasks an edit will fix are recorded before evaluation and checked afterward, and even regressing or failed selected edits are recorded with measured outcomes.
- Both proposer and selector read all SIM entries without retrieval or truncation: `Ct = P(Ht, Ft, Dt; Mt)` and `Ht+1 = S(Ht, Ft, Ct, FtC; Mt)` (Eq. 3), and each proposal cites an existing root cause or names a new one.
- Memory update is `Mt+1 = U(Mt, et)`, appending only the chosen candidate record to the cited problem or creating a new entry; entries with identical root-cause text are merged without dropping histories, and if no edit is accepted, et = ∅ and U(Mt, ∅) = Mt.
- Continual RSI compares four conditions from the same source harness and matched budgets: Cold Start (H0, ∅), Harness Transfer (Hs, ∅), Problem-Only Memory (Hs, McS) with root causes only, and Full SIM (Hs, Ms).
- Main comparisons use N = 10 rounds with k = 5 candidate proposals per round, five rollouts per task, frozen policy weights, and 0–100 scores to two decimals; held-out evaluation stays outside the loop.
---
## SIM in the agentic outer loop (Figure 2)
**Covers:** Figure 2 caption and diagram flow

Starting from (Hs, Ms), the proposer and selector consult SIM (dashed arrows) to improve the harness on evolve-set tasks. After selection, SIM records the chosen edit and its measured outcome (teal arrow).

Loop flow from the diagram:

| Step | What happens |
|---|---|
| Run | Run M in Ht on evolve-set tasks, record history Dt |
| Propose | Read code + history, read SIM, propose k edits: Ht(1), …, Ht(k) |
| Select | Screen candidates, verify + select, read SIM |
| Record | Write SIM: root cause, selected edit, rationale; predicted / observed outcomes; model, benchmark, round; selected edit + outcome |
| Next round | Retained harness Ht+1; keep Ht if no edit is selected |

Verbatim caption: "Figure 2 | SIM in the agentic outer loop. Starting from ( HS , MS ), the proposer and selector consult SIM (dashed arrows) to improve the harness on evolve-set tasks. After selection, SIM records the chosen edit and its measured outcome (teal arrow). Held-out evaluation stays outside the loop."

## Memory entry record (Eq. 2)
**Covers:** §3.2 tail, Eq. 2

Entry form:

> "mi = ci , [( aij , oij , pij )] j , (2) where j indexes attempts in order and Mt = {mi } is the current memory."

- Each attempt stores the modification and its rationale aij, predicted and observed task outcomes oij, and provenance pij (domain, benchmark, policy, and round).
- Predictions of which tasks an edit will fix are recorded before evaluation and checked afterward.
- Appendix D.1 gives the entry-matching details.

## Proposer–selector loop with memory (Eq. 3)
**Covers:** §3.2–§3.3, Eq. 3

- At each round, the proposer receives the complete SIM in its system prompt, and the selector reads the same record when assessing candidates.
- Both read all entries without retrieval or truncation.
- The loop in Equation 1 becomes:

> "Ct = P( Ht , Ft , Dt ; Mt ), (3) Ht+1 = S( Ht , Ft , Ct , FtC ; Mt )."

- Each proposal cites an existing root cause or names a new one.
- After selection, only the chosen candidate is recorded in et, including its measured outcomes even when the edit regresses or fails to fix a predicted task.
- The update `Mt+1 = U (Mt , et )` appends this record to the cited problem or creates a new entry, preserving earlier attempts.
- If no edit is accepted, et = ∅ and U (Mt , ∅) = Mt.
- Entries with identical root-cause text are merged without dropping their histories.

## Continual RSI via SIM and transfer conditions
**Covers:** §3.3

- Source RSI starts with an empty SIM and produces (Hs, Ms).
- Full SIM carries both into target optimization (Figure 2).
- The proposer and selector use each edit's rationale, outcome, and evaluation context to judge whether it still applies to the current failures.
- They can retain, revise, replace, or remove harness modifications while keeping the earlier memory records.
- Appendix D.2 gives the prompt instructions for using this history.
- Transfer conditions compared:

| Condition | Starts from | Memory |
|---|---|---|
| Cold Start | seed harness H0 | ∅ |
| Harness Transfer | same Hs | ∅ |
| Problem-Only Memory | same Hs | McS, root causes only |
| Full SIM | same Hs | Ms, complete record |

- The three transfer conditions start from the same Hs, and all four use the same target policy, tasks, and round and candidate budgets.
- Each keeps its assigned memory condition throughout target RSI, while retaining the ordinary target-run history Dt (Appendix C.3).
- Source history enters through SIM; new target records follow the same memory condition.

## Experiments: questions and setup
**Covers:** §4–§4.1

Questions addressed:

- Does SIM improve continued RSI after a benchmark or policy-model change? (§4.2–4.3)
- Does the full SIM record help beyond retaining only root causes? (§4.2 and §4.3.1)
- How does SIM guide the reuse and revision of inherited harness edits? (§4.4; Appendix F.5)
- Is SIM's benefit consistent across independently evolved source harnesses? (§4.4)

Setup facts present in this chunk:

| Item | Value |
|---|---|
| Domains | Four domains where a source-evolved harness remains executable on the target (Appendix B, Table 4) |
| Coding | Terminal-Bench 2.1 (TB2.1) to Terminal-Bench 4 (TB4), containerized shell tasks scored by their own tests |
| Text classification | Meta-Harness online classification, three-dataset source suite to eight-dataset target suite absent from source RSI |
| Workspace | Harvey LAB to equal-weight mean of JobBench, GDPval, and APEX-Agents, scoring interfaces adapted from RRSI, Gemini 3.8 Flash as judge |
| Engineering | EngDesign to Frontier-Eng, scored by frozen verifiers |
| Split | Tasks split uniformly at random, without stratification, into evolve and held-out sets of approximately equal size; exact counts in Appendix B |
| Visibility | Only evolve-set scores and trajectories reach the proposer, selector, and SIM |
| Cross-dataset policy | Gemini 3.8 Flash in both stages; policy weights remain frozen; also serves as proposer and selector in main comparisons |
| Cross-model comparison | Source RSI uses Claude Opus 5.5, then Gemini 3.8 Flash continues on the same benchmark and split |
| Rounds and candidates | Every source and target run uses N = 10 rounds with k = 5 candidate proposals per round |
| Rollouts | Main comparisons use five rollouts per task, with every rollout included in the score; proposals rejected before execution receive no evaluation score; the five rollouts per task specify the separate evaluation allocation |
| Seeds | Minimal AHE seed and Terminus-2 for coding, NoMemory and FewShotAll for text classification, ReAct agent over an MCP tool gateway for workspace and engineering |
| Metrics scale | Scores on a 0–100 scale to two decimals: pass@1 for coding, accuracy pooled over examples for text classification, benchmark-specific rubric, win-rate, and pass@1 for workspace, pass rate or medal score for engineering |
