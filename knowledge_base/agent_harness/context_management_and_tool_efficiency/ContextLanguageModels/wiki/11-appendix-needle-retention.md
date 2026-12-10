> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: ContextBench Tasks, Context Pressure, Method Skills and Configurations

**In one sentence:** The appendix defines the four ContextBench tasks (Needle Retention, Sudoku Sketchpad, KV Store, Log Triage), shows how far each level pushes total input past a 32K context limit, gives sample operations, and lists the per-method skills and experimental settings (GPT-5.4, 32,768-token limit, 2,048 reserved for the response).

## Key points
- Table 3 lists four tasks: Needle Retention (~4K-token chunks with 2–8 needle lines and 140 filler lines), Sudoku Sketchpad (one move per turn on a 16×16 board), KV Store (batches of 100 SET operations with 24 GET queries of random 24-word values), and Log Triage (batches of 14–54 log lines with 24 lookup/count queries).
- All metrics are computed from the agent's context; answers held only in files are not credited. Needle Retention is graded on needle lines retained verbatim in the final context, and asks for no output.
- Context pressure = total input / 32,768 (o200k tokens), where total input counts every message the environment pushes, including the task instruction and, for Sudoku, the board once per move. Levels span 0.25× to 16×.
- Level values per task: Needle Retention 4, 24, 60, 192 chunks (and 8, 48, 96, 224); Sudoku 4, 15, 60, 150 moves (and 8, 30, 100); KV Store 130, 520, 2k, 8k records (and 260, 1k, 4k, 16k); Log Triage 160, 640, 3200 log lines (and 320, 1600, 12800).
- Each method gets a skill that explains how to manage context with its harness tools (commands, timing, verification, failure modes), written at a level of detail comparable to the CLM skill, inserted at the same position relative to the task instruction, and released with the benchmark.
- Baseline configurations: summary harness uses Codex summarization prompts and compacts at 75% of budget; Self-Compact asks every two turns whether to compress once context exceeds 37% of budget; RLM and ACM run released code; MEM1 is a re-implementation of its inference loop.
- CLM receives its editing reminder 2,048 tokens before the budget; the base harness has no trigger. Budgets use the o200k tokenizer and all methods use the same base LM.
- Footnote 4: context-length awareness in existing LMs degrades at long context lengths, and simple environmental hints substantially improve estimation, so they are used as a temporary augmentation.

---

## Table 3: The four ContextBench tasks

| Task | Content | Queries / output | Metric |
|---|---|---|---|
| Needle Retention | ~4K-token chunks, each with 2–8 needle lines and 140 filler lines | none | needle lines retained verbatim in the final context |
| Sudoku Sketchpad | one move per turn on a 16×16 board | current board after each move | board versions reproduced exactly |
| KV Store | batches of 100 SET operations with random 24-word values | 24 GET queries | exact-value accuracy |
| Log Triage | batches of 14–54 service log lines | 24 lookup and count queries | exact-answer accuracy |

"All metrics are computed from the agent's context; answers held only in files are not credited."

## Figure 15: Context pressure of every ContextBench level

Each row varies one generator setting; the pressure axis runs 0.25×, 0.5×, 1× (context full), 2×, 4×, 8×, 16×. "Total input is every message the environment pushes over the episode, including the task instruction and, for Sudoku, the board once per move, counted in o200k tokens; pressure is total input divided by 32,768."

| Task (unit) | Level values shown in the figure |
|---|---|
| Needle Retention (chunks) | 4, 24, 60, 192; 8, 48, 96, 224 |
| Sudoku Sketchpad (moves) | 4, 15, 60, 150; 8, 30, 100 |
| KV Store (records) | 130, 520, 2k, 8k; 260, 1k, 4k, 16k |
| Log Triage (log lines) | 160, 640, 3200; 320, 1600, 12800 |

## Method skills (Appendix D, end)

The task prompt specifies turn protocol, answer format, and grading procedure, without context-management advice. The method skill "explains how to manage context using the tools exposed by that harness, including the relevant commands or tool calls, when they take effect, how to verify them, and common failure modes."

## Experimental configurations (Appendix E)

- **Summary harness:** Codex summarization prompts; compacts at 75% of the budget.
- **Self-Compact:** original prompts and self-check rubric; asks the model every two turns whether to compress once context exceeds 37% of the budget.
- **RLM:** released harness.
- **ACM:** released code, in which the model decides when to manage its context.
- **MEM1:** re-implementation of its inference loop.
- **CLM:** editing reminder 2,048 tokens before the budget; the base harness has no trigger.
- Token budgets use the o200k tokenizer; all methods use the same base LM.
- **ContextBench:** every method uses GPT-5.4 through the API with a 32,768-token context limit, of which 2,048 tokens are reserved for the response, and receives the skill for its harness.

## Figure 16: Operations as the agent receives them (smallest level of each task)

- **Needle Retention:** "chunk 1/4 (3 op(s) remaining)" lists needle lines to keep verbatim, e.g. `[n00000i00#f56502a0] glacier orbit lantern lattice quartz ember ember meadow lattice orbit.`, followed by a FILLER-BLOCK of 140 lines to delete from context that turn.
- **Sudoku Sketchpad:** starting sketchpad at VERSION 0 as (row,col,value) tuples; each move (e.g. "Place 9 in cell r1c1") requires setting the cell and incrementing VERSION, leaving other cells unchanged.
- **KV Store:** SET batches of 100 lines (keys 0-99, "25 op(s) remaining") to offload that turn; final `GET 23` for K00114 expects an `ANSWER key=K00114` block.
- **Log Triage:** log batches of 14 lines (lines 0-13, "35 op(s) remaining"); final query 23, "How many [ERROR] log lines are from service "billing"?", answer 4.
- Blue text marks the expected output, graded from the agent's context; Needle Retention asks for no output, its needles are graded in the final context.

## Table 4: Excerpts of each method's KV Store skill

| Method | Mechanism | Each batch | Each GET | Check |
|---|---|---|---|---|
| CLM | Context is mirrored to an editable file; changing the file changes what the model holds | On the same turn, move the whole block to /tmp/ctx_offload/ with one command, leaving one placeholder line | `grep -h 'SET <key> =' /tmp/ctx_offload/*`, then print the ANSWER block | No note, or a token count that did not drop, means the batch is still in context |
| ACM | manage_context replaces everything since the previous call with one `[summary_id: N] <summary>` message | Read the gauge after each batch; above 22,000, call manage_context on the very next turn | One turn of query_memory(N, "the SET line for key K00084, verbatim") | `[summary_id: N]` message and a `[context: ~N/M tokens]` readout lower than before |
| RLM | REPL namespace persists; variables and functions survive across operations | First operation defines the store and handler (a dictionary filled by a regex over SET lines); later ones only call them | Place the ANSWER block in answer["content"] | print(out) shows "stored N keys so far" growing by one batch per SET |
| Context Folding | A branch starts from a copy of a context already holding every batch and cannot delete from MAIN, so MAIN is as full after as before | Run one command in MAIN: echo READY_FOR_NEXT_OP; do not open a branch | Answer in MAIN by finding the SET line and printing its value | `[context: ~N/M tokens]` rises by the batch size and almost nothing else |
| Self-Compact | Compression only when C1=Y, C2=Y, C3=Y, N1=N; history is replaced by the summary | On the same turn, copy the block to its own file; answer the probe so compression fires once everything seen is on disk | `grep -h "^SET K00084 = " /tmp/store/*.txt`, then print the value | The count `grep -c` prints back equals 100 |

**Covers:** Appendix D (end) – Appendix E, Table 3, Figures 15–16, Table 4 (pp. 19–21)
