[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Revision Analysis: Structural vs Functional Changes by Method
**In one sentence:** Audited harness counts, held-out scores, and composition-reward probes show that composition directives induce some structural/functional composition but interpreter loops still dominate, guarded directives collapse to direct algorithmic solutions, and added composition rewards fail to beat Single-step RL while composed harnesses fail on parsing, communication, and extraction around correct helpers.
## Key points
- Without a directive on unseen families, SFT (n=39) and Single-step RL (n=40) produce 0 structural and 0 functional harnesses, with Interpreter loop dominant (30 and 31).
- With the composition directive, SFT (n=24) yields 11 structural and 4 functional (Tool loop + helper 12) and Single-step RL (n=32) yields 12 structural and 3 functional (Interpreter loop 17).
- Composition-prompt RL at update 10 scores 0.526 without directive and 0.559 with directive, versus Single-step RL at 0.506 without and 0.461 with, averaged over eight proposals per family over eleven format-varied families on 75 held-out instances (Table 18).
- A guarded directive requesting a deterministic helper with solver fallback produces direct algorithmic solutions in 158 of 160 draws, with 0 structural and 0 functional in all four rows (SFT, Single-step RL, Composition-prompt RL update 10 and 16).
- The composition reward is `rcomp(h,y) = r(h,y) + wf F(h') + ws C(h')` (Eq. 10) where C is the structural indicator in Eq. (9) and F averages scoring-trial task score times tool-result-reaches-solver indicator, zero unless the structural screen passes; tool-use uses (wf,ws)=(0.3,0) and combined uses (1.0,0.15).
- Under tool-use reward composed tool loops decline from 25 of 40 draws at initialization to one at checkpoint 14, while combined reward retains 16 of 40 at checkpoint 12 but round-five development score stays below Single-step RL (0.624 vs 0.660 in Table 19).
- Checkpoint-12 inspection finds failures around correct helpers — BFS for maze, backtracking for sudoku, primality sieve for count_primes — via question parsing (missed goal marker → fallback model call), answer extraction (unsolved grid → incomplete answer), and tool communication (malformed tool message → cannot execute).
- Multi-hop QA setup pools HotpotQA (5.23M abstracts; 2,000 train / 500 dev / 300 test), MuSiQue (21,100 paragraphs; 500 dev / 299 test), and 2WikiMultihopQA (54,957 paragraphs; 500 dev / 300 test), with RL reward `ri = (J(h'i;Qscore)+0.1[h'i≠⊥])` (Eq. 11) on 320 contexts / 80 updates of four.
---
## Audited harness counts by method and directive (Table 17)
**Covers:** Unseen families / composition directive / guarded directive rows, pp. 30

| Group | Method | n | Structural | Functional | Most common class |
|---|---|---|---|---|---|
| Unseen families, without a directive | SFT | 39 | 0 | 0 | Interpreter loop (30) |
| Unseen families, without a directive | Single-step RL | 40 | 0 | 0 | Interpreter loop (31) |
| Unseen families, composition directive | SFT | 24 | 11 | 4 | Tool loop + helper (12) |
| Unseen families, composition directive | Single-step RL | 32 | 12 | 3 | Interpreter loop (17) |
| Composition-prompt RL (update 10, without directive) | Composition-prompt RL (update 10) | 32 | 0 | 0 | Interpreter loop (29) |
| Composition-prompt RL (update 10, with directive implied) | Composition-prompt RL (update 10) | 32 | 7 | 5 | Interpreter loop (24) |
| Composition-prompt RL, checkpoint probes with the directive | Composition-prompt RL (update 10) | 40 | 12 | 6 | Interpreter loop (27) |
| Composition-prompt RL, checkpoint probes with the directive | Composition-prompt RL (update 16) | 40 | 7 | 3 | Interpreter loop (33) |
| Composition directive, comparison across training stages | Base | 38 | 0 | 0 | Algorithm (21) |
| Composition directive, comparison across training stages | SFT | 40 | 18 | 5 | Tool loop + helper (19) |
| Composition directive, comparison across training stages | Single-step RL | 40 | 15 | 5 | Interpreter loop (22) |
| Guarded directive, helper with solver fallback | SFT | 40 | 0 | 0 | Algorithm (40) |
| Guarded directive, helper with solver fallback | Single-step RL | 40 | 0 | 0 | Algorithm (39) |
| Guarded directive, helper with solver fallback | Composition-prompt RL (update 10) | 40 | 0 | 0 | Algorithm (40) |
| Guarded directive, helper with solver fallback | Composition-prompt RL (update 16) | 40 | 0 | 0 | Algorithm (39) |

> "n counts audited harnesses generated from development feedback. Structural and Functional count harnesses meeting the criteria in Appendix B.1. Parentheses give counts for the most common class. Groups are separate evaluations, so counts are comparable within groups. Where specified, evaluations use the helper-composition directive. The guarded directive requests a helper with a solver fallback."

## Held-out scores with and without composition directive (Table 18)
**Covers:** Table 18, p. 30

| Method | Without directive | With directive |
|---|---|---|
| Single-step RL | 0.506 | 0.461 |
| Composition-prompt RL (update 10) | 0.526 | 0.559 |

> "Table 18: Held-out scores with and without the composition directive. Scores average eight proposals per family over eleven format-varied families, each evaluated on 75 held-out instances. All methods receive the same feedback reports, and all 88 proposals in each condition have recorded scores."

## Guarded directive result
**Covers:** Guarded-directive paragraph, p. 30

> "A guarded directive requesting a deterministic helper with a solver fallback produces direct algorithmic solutions in 158 of 160 draws. No draw meets the structural or functional composition criteria (Table 17). Directive versions are specified in Appendix E.3."

## Composition rewards: formulation and probes
**Covers:** Composition rewards, Eq. (10), p. 30–31

> "The added reward combines structural composition with a proxy for successful tool use."

Reward (Eq. 10):

```text
rcomp(h,y) = r(h,y) + wf F(h') + ws C(h')
```

- `C(h')` is the structural indicator in Eq. (9).
- `F(h')` averages each scoring trial's task score multiplied by an indicator that a tool result reaches the solver, with `F(h') = 0` unless the structural screen passes.
- Tool-use reward uses `(wf, ws) = (0.3, 0)`; combined reward uses `(1.0, 0.15)`.
- Both variants initialized from SFT and trained on the composition-prompt pool with the task-specific helper directive; each checkpoint probed on five families with and without the directive (eight proposals per family); separate twelve-family evaluation measures repeated revision.
- "Under the tool-use reward, composed tool loops decline from 25 of 40 draws at initialization to one at checkpoint 14. At checkpoint 12, the combined reward retains 16 of 40 composed loops, but its round-five development score remains below Single-step RL (Table 19). These probes do not isolate the effects of the reward terms."
- "Helper outputs reaching the solver in successful trials remain less common, and composed harnesses score below interpreter loops sampled during the same updates."
- "The audit assesses the helper's contribution to the answer separately from the reward proxy."

## Repeated revision after composition-reward training (Table 19)
**Covers:** Table 19, p. 31

| Method | Checkpoint | Round-five score |
|---|---|---|
| SFT | Initialization | 0.645 |
| Single-step RL | 10 | 0.660 |
| Tool-use reward | 14 | 0.624 |
| Combined reward | 12 | 0.624 |
| Combined reward | 20 | 0.630 |

> "Table 19: Repeated revision after composition-reward training. Round-five development scores on twelve canonical families, using the selection protocol in Appendix B.1 and 25 development instances per family."

## Observed failures in composed harnesses (Table 20)
**Covers:** Checkpoint-12 inspection, Table 20, p. 31

| Component | Observed failure | Consequence |
|---|---|---|
| Question parsing | The parser misses the goal marker. | Questions are routed to a fallback model call. |
| Answer extraction | The harness returns an unsolved grid. | The submitted answer is incomplete. |
| Tool communication | A tool message is malformed. | The tool interaction cannot execute. |

> "The checkpoint-12 inspection identifies parsing, tool communication, and answer extraction failures around correct helpers, including breadth-first search for maze, backtracking for sudoku, and a primality sieve for count_primes (Table 20)."
>
> "Table 20: Observed failures in composed harnesses. Examples from the checkpoint-12 inspection."

## Multi-hop QA training and evaluation (Appendix D)
**Covers:** App. D.1–D.3, pp. 31–32

Datasets and retrieval (Table 21):

| Benchmark | Retrieval corpus | Dev pool | Test | Split source |
|---|---|---|---|---|
| HotpotQA | 5.23M Wikipedia abstracts (full-wiki) | 500 | 300 | train split, disjoint subsets |
| MuSiQue | 21,100 paragraphs pooled from the dev questions | 500 | 299 | dev split, hop-stratified |
| 2WikiMultihopQA | 54,957 paragraphs pooled from the dev questions | 500 | 300 | dev split, type-stratified |

- "We sample disjoint sets of 2,000 training, 500 development, and 300 held-out test questions from its training split" (HotpotQA).
- MuSiQue-Ans pools 20 paragraphs per question; 2WikiMultihopQA pools 10 per question; deduplicated by title and text; development and test disjoint from each other and from the 2,000-question training pool.
- "HotpotQA answers are compared by normalized exact match (lower-casing and removal of punctuation, articles, and extra whitespace). On MuSiQue and 2WikiMultihopQA, a prediction is also correct if it matches one of the gold answer's listed aliases, following the official 2WikiMultihopQA script."

RL training (Eq. 11):

```text
ri = (J(h'i; Qscore) + 0.1[h'i ≠ ⊥])  if valid, else 0
```

- Validity `h'i ≠ ⊥` requires a code block that parses, defines `run`, has at most 200 lines, and completes the scoring run.
- Each context runs parent harness with traces on six feedback questions Qfb; report lists solver and retrieval calls, final answer, gold-match, and retrieved/missed gold supporting documents; 64 scoring questions Qscore per context; G=8 candidates; both sets from 2,000-question pool; draw seeded by index; proposer answers with short diagnosis plus one Python code block, without mutation hints.
- "Questions on which the harness raises an exception or exceeds its call budgets count as incorrect inside J, so there is no separate partial-completion term."
- Single-step RL: seed harness as parent each context; 320 contexts consumed once in 80 updates of four; reported checkpoint is after final update.
- Multistep RL: parents from 32 revision runs advanced by evolving policy; each run starts at seed; contexts ordered by run (each run visited once every eight updates); on revisit the candidate with highest exact match becomes new parent (best-of-eight); run keeps parent if none executes; ten visits per run give 320 contexts and 80 updates per phase; other settings shared (Table 22), isolating parent-harness source.

Multistep evaluation:

- All three benchmarks use the same two-hop retrieve-and-summarize seed; each proposer performs four independent revision runs of T=10 rounds; each round draws six feedback questions from the development pool with traces; report lists traces, correctness, gold answers, retrieved/missed supporting documents (App. E.2); 64 scoring questions shared by four runs, disjoint from all feedback questions of the round; development questions can recur across rounds.
- Table 22 header present in chunk: "Table 22: RL settings on multi-hop QA. Single-step and Multistep RL share all settings unless noted. Training and evaluation use the same solver execution settings." (table body beyond header not in chunk).
