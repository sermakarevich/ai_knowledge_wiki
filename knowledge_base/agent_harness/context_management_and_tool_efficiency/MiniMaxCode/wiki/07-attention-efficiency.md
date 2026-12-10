[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4. Attention Efficiency
**In one sentence:** Attention efficiency treats the person's minutes as the scarce resource and shows how Bunny's coordinator runtime — chief-role task ownership with a persistent constraint ledger, selective interruption, non-blocking execution with turn-boundary batching, and pre-delivery self-check — absorbs between-task recap so converted attention stays nearly flat as concurrency rises, measured by converting boundary text to minutes on a 45-point rate grid.
## Key points
- Attention efficiency is about "the human's scarce attention, not the model's attention mechanism," with total attention `A` split into per-task `A_read,i` and `A_write,i` plus between-task `A_recap` (re-orienting, polling, scheduling, relaying), and efficiency `E = W / A = γY`.
- Bunny places one persistent main conversation between one person and many isolated agent sessions, decomposing requests into bounded tasks, dispatching each to an isolated project session, tracking execution, reviewing deliverables, and reporting consolidated outcomes.
- Chief-role enforcement is by tool availability and state routing: only Bunny holds task-lifecycle tools (create, send, cancel, stop, summarize) and only Bunny can conclude a task it dispatched; the person sees only what Bunny emits through `send_to_user`, while browser, phone, and computer-use tools are removed from the coordinator surface.
- Each task space keeps a shared context file (`AGENTS.md`) plus a compaction-persistent ledger of user corrections, active constraints, and open questions with expiry conditions, supersession links, and closing reasons; active global constraints capped at 500 tokens are injected into every dispatched task — with the explicit floor cost that at `K = 1` the coordinator is "pure token and turn overhead."
- Selective interruption means Bunny interrupts only when progress is blocked on a decision only the person can make, surfaces blocked/failed/review-failing tasks first in an ordered state block, rate-limits incoming reports across rolling 60-second windows, never preempts an in-flight coordinator turn, and restricts delegated browser/computer-use escalation to login, payment, and submission.
- Non-blocking execution provides up to twenty concurrent tasks per user across spaces with FIFO dequeue, releases concurrency slots while awaiting human input, merges mid-turn child completions into a single delivery at turn end, records delivery watermarks for restart recovery, and uses non-overlapping hand-over (stop/close superseded task before replacement starts).
- Pre-delivery self-check receives every completion in a fixed schema (task identity, initiator, status, goal, item-by-item completion criteria, final reply, delivered artifact paths), truncates replies over 4,000 tokens to first and last 800 tokens plus a full-transcript pointer, copies goal/criteria/reply/artifacts from stored state for independent review, and closes a task only when the receiving coordinator turn explicitly concludes it.
- Boundary text is converted to minutes at parameterized rates (Example A: `νr = 300` tok/min reading, `νw = 30` tok/min composing, resumption lag `r̄ = 5 s = 1/12 min`, `λ = φ = 1`) with first-exposure reading plus a per-task 4-file inspection quota with cross-submission hash deduplication, and every comparison is checked across all 45 combinations of `νr ∈ {200, 300, 500}` × `νw ∈ {20, 30, 60}` × `r̄ ∈ {0, 5, 15, 30, 60}` s, calling a saving directionally robust only if `A_cand / A_ctrl < 1` at all 45 points.
---
## 4.0 Framing
**Covers:** Section 4 intro (four-part response: 4.1–4.4)

> "Attention efficiency is about the human's scarce attention, not the model's attention mechanism."

- Section 2.2 fixes the denominator: of the `A` minutes a person spends on a goal, `A_read,i` and `A_write,i` go to reading for and writing to task `i`, while recap goes to between-task overhead — "re-orienting, polling, scheduling, and relaying — that a better harness can absorb," giving `E = W / A = γY`.
- Whereas "single-session coding agents scale one task at a time and leave multi-task switching on the person," this chapter presents four parts: how Bunny's coordinator runtime acts on each term (Section 4.1), how run transcripts are converted into attention minutes across a parameterized rate grid (Section 4.2), what an eight-group benchmark across `K ∈ {3, 5}` (384 task runs) shows under that protocol (Section 4.3), and how pairing an M4 coordinator with Flash-tier workers eliminates the monetary token premium of multi-session coordination (Section 4.4).
- Note: this chunk's body contains the intro framing plus Sections 4.1 and 4.2; the benchmark results (4.3) and cost analysis (4.4) are announced in the intro but their tables and findings are not in the chunk text.

## 4.1 Coordinator Architecture and Attention Mechanisms
**Covers:** Section 4.1

> "Bunny sits between one person and many isolated agent sessions."

- Rather than "manually juggling `K` separate chat tabs and remembering what each session knows, the person interacts with a single persistent main conversation while Bunny decomposes requests into bounded tasks, dispatches each task to an isolated project session, tracks execution, reviews deliverables, and reports consolidated outcomes."
- The text states: "Four runtime mechanisms map directly onto the terms of Eqs. (6) and (10)."

### Chief role, assignment authority, and persistent constraint ledger
- Bunny's ownership boundary "is enforced in tool availability and state routing rather than left to convention."
- Only Bunny holds the task-lifecycle tools — create, send, cancel, stop, summarize — and "only Bunny can conclude a task, sending follow-up instructions exclusively to tasks it dispatched itself."
- In the main conversation, "the person sees only what Bunny emits through `send_to_user`, which validates payloads rather than silently dropping malformed fields"; conversely, "browser, phone, and computer-use tools are removed from the coordinator's tool surface so environment interaction always executes inside delegated task sessions under the host permission gate."
- Working state the person would otherwise hold in memory is carried in "a shared context file (`AGENTS.md`) alongside a compaction-persistent ledger of user corrections, active constraints, and open questions — each recorded with expiry conditions, supersession links, and closing reasons."
- "Active global constraints from the ledger, capped at 500 tokens, are injected automatically into every task Bunny dispatches."
- Mapping to Eq. (6): "paying workspace and rule setup once per space shortens `A_write,i` and raises on-task return `Y`, while conversing with one coordinator thread instead of `K` separate sessions removes cross-session switching `A_recap` and raises `γ`."
- Explicit floor cost: "when only a single task is active (`K = 1`), the coordinator is pure token and turn overhead (Table 9)."

### Selective interruption and high-stakes escalation
- "A coordinator saves attention only if it does not turn every background event into a fresh interruption. Bunny interrupts the person only when progress is blocked on a decision that only the person can make; everything else waits for the next natural reporting point."
- "At the start of each Bunny turn, an ordered state block surfaces tasks waiting for approval or an answer, failed, stopped, or failing review ahead of running tasks, so a child task's question reaches the person inside Bunny's next consolidated report rather than as an asynchronous alert of its own."
- Stalls — "repeated identical errors, lack of progress, or hung commands — are flagged on the task record for inspection in the next state block without waking either Bunny or the person."
- "Incoming task reports never preempt an in-flight coordinator turn and are rate-limited across rolling 60-second windows; dispatching a child task requires no separate approval click; and turns initiated directly by the user inside a child session are not re-queued for Bunny approval."
- For delegated browser and computer-use tasks, "human escalation is restricted to three high-stakes boundaries: _login_ (where the user enters credentials privately and the agent never asks for passwords or verification codes), _payment_, and _submission_ (any irreversible or externally visible commit such as publishing, sending, purchasing, or deleting), while navigation, reading, and reversible form filling proceed within granted permissions."
- Mapping to Eq. (10): "Each avoided interruption spares at least one writing interval `w̄`," and "folding unavoidable questions into a report the user is already reading spares a context-resumption lag `r̄`."

### Non-blocking execution, turn-boundary batching, and crash recovery
- "In an ordinary single-session agent, the user either waits on blocking tool loops or mentally tracks when to check back on background work," via four runtime guarantees:
- (1) Admission and automatic queueing: "run up to twenty concurrent tasks per user across spaces and dequeue waiting tasks in FIFO order as slots free, while tasks awaiting human input release their concurrency slot so new work never stalls behind a pending question (at the trade-off that human decision backlogs can accumulate)."
- (2) Turn-boundary report merging: "holds child completions that arrive mid-turn and merges all reports of the same window into a single delivery once Bunny's turn finishes."
- (3) Persisted restart recovery: "records delivery watermarks on disk so an unreported completion before a restart is delivered once afterwards, an interrupted round is reported once as failed without silent re-execution, and queued tasks resume cleanly."
- (4) Non-overlapping hand-over: "stops and closes a superseded task before its replacement starts."
- Mapping to Eq. (10): "these mechanisms act directly on `A_recap` even if reading fraction `φ` approaches zero, predicting that Bunny's converted attention remains nearly flat as concurrency rises from 3 to 5 (tested in Section 4.3)."

### Pre-delivery self-check and closure authority
- "Before a deliverable reaches the person, every task completion arrives at Bunny in a fixed schema — task identity, initiator, status, goal, item-by-item completion criteria, final reply, and delivered artifact paths — with replies exceeding 4,000 tokens truncated to their first and last 800 tokens alongside a pointer to the full transcript so Bunny can inspect details on demand without flooding its window."
- "When Bunny dispatches an independent review, the runtime copies the goal, criteria, reply, and artifact references directly from the checked round's stored state rather than relying on coordinator retyping, ensuring reviewers never evaluate stale or paraphrased outputs; where foreground helper checks are active, closure waits until checking finishes."
- "Closure authority rests exclusively with Bunny: a task closes only when the coordinator turn receiving its report explicitly concludes it."
- "Bounding user-facing delivery text lowers `A_read,i`, while catching missing files or unmet criteria before user delivery reduces corrective interventions `n_int`; Table 9 always pairs converted attention with verifier quality so brevity never disguises incomplete work."

## 4.2 Converting Boundary Text into Attention Minutes
**Covers:** Section 4.2 (Figure 18, Table 8; Eq. 14; 45-point sensitivity grid)

- "Rather than timing human subjects directly, this report converts the text crossing the human–system boundary and simulated-user session returns into minutes at parameterized human-factors rates (Figure 18, Table 8)."
- Conversion equations, Eq. (14) as given in the chunk:

| Quantity | Formula in chunk |
|---|---|
| Writing | `A_write,i = [λμ]_νw_[i]` (tokens of follow-up messages × rate term) |
| Recap | `A_recap = φ [λO]_νr_ [rec] + n_sw r̄` |
| Reading | `A_read,i = φ λO [vis]_i / νr` |
| Per-task and total | `a_i = A_read,i + A_write,i`, `A = Σ_i a_i + A_recap` |

- "All text counts are tokenized from run records with `tiktoken` `0.12.0` (`o200k_base`)."

| Symbol | Meaning (verbatim from Table 8 in chunk) |
|---|---|
| `a_i` | On-task attention of task `i`, `A_read,i + A_write,i`, in minutes, Eq. (14) |
| `O_i[vis]` | Tokens of text about task `i` shown to the person at first exposure (`o200k_base`), including a per-task 4-file inspection quota with cross-submission hash deduplication |
| `O[rec]` | Tokens of shown text covering several tasks at once (e.g., status summaries), booked to `A_recap` |
| `μ_i` | Tokens of follow-up messages the simulated user sends after the shared initial task prompt |
| `λ, φ` | Words per token (`λ = 1` in Example A token-rate units) and read fraction (`φ ∈ [0, 1]`; `φ = 1` in main analysis) |
| `νr, νw, r̄` | Reading and composing rates (tok/min) and per-switch resumption time in minutes (Example A: 300 and 30 tok/min; `r̄ = 5 s = 1/12 min`) |
| `A, E_hr` | Total converted attention (minutes over all 24 tasks) and hourly attention efficiency `E_hr = 60E = W / (A/60)` (binary tasks/h; Eq. (6) rescaled by 60) |
| `τ_raw` | Raw solver tokens (Eq. 3: cache writes, cache reads, and output with unit weights), summing uncached input |
| `G_att` | Percentage change in (`E_cand / E_ctrl − 1`) × 100% of a candidate arm over its control arm (equivalently `E_hr` ratio) |

- Table note in chunk: "Symbols used in attention conversion; `A_read,i`, `A_write,i`, `A_recap`, `γ`, `Y`, `E`, `G_att`, `K`, `n_sw`, `W`, `Q`, `n_int`, `w̄`, and `r̄` follow Section 2."

### Counting rules and 45-point sensitivity grid
- "First-exposure reading `O_i[vis]` sums public assistant messages displayed in the user-facing conversation (Bunny's main thread, the shared batch session, or each individual task session) plus inspected deliverable files up to a fixed four-file quota per task, deduplicated by content hash across submissions so unchanged files are never billed twice."
- "Because initial task prompts are identical across all arms, `μ_i` counts only follow-up user messages sent after initial dispatch."
- "In Bunny and batch arms, all main-thread messages are booked to `O[vis]` (`O[rec] = 0`), and remaining inside one user-facing thread yields `n_sw = 0` under session-return counting."
- GDPval / suite accounting: "GDPval tasks are scored continuously on [0, 1] without a binary pass threshold whereas shared coordinator and batch threads span the whole suite, `W` counts accepted tasks among the 16 binary tasks while `A` and `τ_raw` sum across all 24 tasks (making `E_hr` a conservative suite-wide binary throughput rather than a 16-task-only rate); pairwise ratios `G_att` compare arms over the identical 24-task mix and are read alongside GDPval mean score `Q` in every row."
- Primary proxy (Example A): "`νr` = 300 tokens/min, `νw` = 30 tokens/min, and `r̄` = 5 s (1/12 min) per session return (`λ` = `φ` = 1, literature bounds in Appendix F.1)."
- Robustness grid: "every pairwise comparison is evaluated across all 45 combinations of `νr ∈ {200, 300, 500}` tokens/min × `νw ∈ {20, 30, 60}` tokens/min × `r̄ ∈ {0, 5, 15, 30, 60}` s (0–1 min in Eq. (14); Table 26), and a saving is called directionally robust only if `A_cand / A_ctrl < 1` across all 45 points."

![Attention accounting diagram, part 1](images/source-p25-1.png)

![Attention accounting diagram, part 2](images/source-p25-2.png)

- Relay-accounting caption text preserved from the chunk: "Relay between tasks: finding, reading and copying in source task 1 is recap; composing and sending the message in target task 2 is `A_write,2`."
- Recap-accounting caption text preserved from the chunk: "`A_recap`: booked once for the run — rebuilding context after switching back – polling who is done or stuck – deciding which task to look at next – the source-task side of a relay."
