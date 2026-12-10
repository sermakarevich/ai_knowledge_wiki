# **4. Attention Efficiency**

### **4. Attention Efficiency**

Attention efficiency is about the human’s scarce attention, not the model’s attention mechanism.
Section 2.2 fixes the denominator: of the _𝐴_ minutes a person spends on a goal, _𝐴_ read _,𝑖_ and _𝐴_ write _,𝑖_

_𝑖_ _𝐴_
go to reading for and writing to task, while recap goes to between-task overhead—re-orienting,
polling, scheduling, and relaying—that a better harness can absorb, giving _𝐸_ = _𝑊_ / _𝐴_ = _𝛾𝑌_ . Whereas
single-session coding agents scale one task at a time and leave multi-task switching on the person, this

_𝐴_
chapter presents four parts of our response: how Bunny’s coordinator runtime acts on each term of
(Section 4.1), how run transcripts are converted into attention minutes across a parameterized rate

grid (Section 4.2), what an eight-group benchmark across _𝐾_ ∈{3 _,_ 5} (384 task runs) shows under
that protocol (Section 4.3), and how pairing an M4 coordinator with Flash-tier workers eliminates
the monetary token premium of multi-session coordination (Section 4.4).

**4.1.** **Coordinator Architecture and Attention Mechanisms**

Bunny sits between one person and many isolated agent sessions. Rather than manually juggling

_𝐾_
separate chat tabs and remembering what each session knows, the person interacts with a single
persistent main conversation while Bunny decomposes requests into bounded tasks, dispatches each
task to an isolated project session, tracks execution, reviews deliverables, and reports consolidated
outcomes. Four runtime mechanisms map directly onto the terms of Eqs. (6) and (10).

**Chief role, assignment authority, and persistent constraint ledger.** Bunny’s ownership boundary
is enforced in tool availability and state routing rather than left to convention. Only Bunny holds
the task-lifecycle tools—create, send, cancel, stop, summarize—and only Bunny can conclude a task,
sending follow-up instructions exclusively to tasks it dispatched itself. In the main conversation, the
person sees only what Bunny emits through `send_to_user`, which validates payloads rather than

22

MiniMax Code: Harness Engineering for Agent Efciency

silently dropping malformed fields; conversely, browser, phone, and computer-use tools are removed
from the coordinator’s tool surface so environment interaction always executes inside delegated task
sessions under the host permission gate. To carry the working state that a person would otherwise
hold in memory, each task space maintains a shared context file ( `AGENTS.md` ) alongside a compactionpersistent ledger of user corrections, active constraints, and open questions—each recorded with
expiry conditions, supersession links, and closing reasons. Active global constraints from the ledger,
capped at 500 tokens, are injected automatically into every task Bunny dispatches. In Eq. (6), paying
workspace and rule setup once per space shortens _𝐴_ write _,𝑖_ and raises on-task return _𝑌_, while conversing

_𝐾_ _𝐴_
with one coordinator thread instead of separate sessions removes cross-session switching recap
and raises _𝛾_ . This indirection has an explicit floor cost: when only a single task is active ( _𝐾_ = 1), the
coordinator is pure token and turn overhead (Table 9).

**Selective interruption and high-stakes escalation.** A coordinator saves attention only if it does
not turn every background event into a fresh interruption. Bunny interrupts the person only when
progress is blocked on a decision that only the person can make; everything else waits for the next
natural reporting point. At the start of each Bunny turn, an ordered state block surfaces tasks waiting
for approval or an answer, failed, stopped, or failing review ahead of running tasks, so a child task’s
question reaches the person inside Bunny’s next consolidated report rather than as an asynchronous
alert of its own. Stalls—repeated identical errors, lack of progress, or hung commands—are flagged
on the task record for inspection in the next state block without waking either Bunny or the person;
incoming task reports never preempt an in-flight coordinator turn and are rate-limited across rolling
60-second windows; dispatching a child task requires no separate approval click; and turns initiated
directly by the user inside a child session are not re-queued for Bunny approval. For delegated browser
and computer-use tasks, human escalation is restricted to three high-stakes boundaries: _login_ (where
the user enters credentials privately and the agent never asks for passwords or verification codes),
_payment_, and _submission_ (any irreversible or externally visible commit such as publishing, sending,
purchasing, or deleting), while navigation, reading, and reversible form filling proceed within granted

_𝑤_
permissions. Each avoided interruption spares at least one writing interval ¯ in Eq. (10), and folding

_𝑟_
unavoidable questions into a report the user is already reading spares a context-resumption lag ¯.

**Non-blocking** **execution,** **turn-boundary** **batching,** **and** **crash** **recovery.** In an ordinary singlesession agent, the user either waits on blocking tool loops or mentally tracks when to check back on
background work. Non-blocking execution removes both burdens through four runtime guarantees:
(1) _admission and automatic queueing_ run up to twenty concurrent tasks per user across spaces and

dequeue waiting tasks in FIFO order as slots free, while tasks awaiting human input release their
concurrency slot so new work never stalls behind a pending question (at the trade-off that human
decision backlogs can accumulate); (2) _turn-boundary report merging_ holds child completions that
arrive mid-turn and merges all reports of the same window into a single delivery once Bunny’s turn
finishes; (3) _persisted restart recovery_ records delivery watermarks on disk so an unreported completion
before a restart is delivered once afterwards, an interrupted round is reported once as failed without
silent re-execution, and queued tasks resume cleanly; and (4) _non-overlapping hand-over_ stops and
closes a superseded task before its replacement starts. In Eq. (10), these mechanisms act directly on

_𝐴_ _𝜙_
recap even if reading fraction approaches zero, predicting that Bunny’s converted attention remains

_𝐾_
nearly flat as concurrency rises from 3 to 5 (tested in Section 4.3).

**Pre-delivery self-check and closure authority.** Before a deliverable reaches the person, every task
completion arrives at Bunny in a fixed schema—task identity, initiator, status, goal, item-by-item
completion criteria, final reply, and delivered artifact paths—with replies exceeding 4,000 tokens
truncated to their first and last 800 tokens alongside a pointer to the full transcript so Bunny can
inspect details on demand without flooding its window. When Bunny dispatches an independent
review, the runtime copies the goal, criteria, reply, and artifact references directly from the checked

23

MiniMax Code: Harness Engineering for Agent Efciency

round’s stored state rather than relying on coordinator retyping, ensuring reviewers never evaluate
stale or paraphrased outputs; where foreground helper checks are active, closure waits until checking
finishes. Closure authority rests exclusively with Bunny: a task closes only when the coordinator turn
receiving its report explicitly concludes it. Bounding user-facing delivery text lowers _𝐴_ read _,𝑖_, while

_𝑛_
catching missing files or unmet criteria before user delivery reduces corrective interventions int;
Table 9 always pairs converted attention with verifier quality so brevity never disguises incomplete
work.

**4.2.** **Converting Boundary Text into Attention Minutes**

Rather than timing human subjects directly, this report converts the text crossing the human–system
boundary and simulated-user session returns into minutes at parameterized human-factors rates
(Figure 18, Table 8):

_,_ _𝐴_ write _,𝑖_ = _[𝜆𝜇]_ _𝜈𝑤_ _[𝑖]_

(14)

_,_ _𝐴_ recap = _𝜙_ _[𝜆𝑂]_ _𝜈𝑟_ [rec]

+ _𝑛_ sw ¯ _𝑟,_

_𝐴_ _,𝑖_ = _𝜙_
read

_𝜆𝑂_ [vis]

_𝑖_

_𝜈𝑟_

_𝑎𝑖_ = _𝐴_ _,𝑖_ + _𝐴_ _,𝑖,_ _𝐴_ =
read write

∑︁

_𝑖_

_𝑎𝑖_ + _𝐴_ _._
recap

All text counts are tokenized from run records with `tiktoken` `0.12.0` ( `o200k_base` ).

Symbol Meaning

_𝑎𝑖_ On-task attention of task _𝑖_, _𝐴_ read _,𝑖_ + _𝐴_ write _,𝑖_, in minutes, Eq. (14)

_𝑂_ [vis]

_𝑖_

_𝑖_
Tokens of text about task shown to the person at first exposure
( `o200k_base` ), including a per-task 4-file inspection quota with

cross-submission hash deduplication

_𝑂_ [rec] Tokens of shown text covering several tasks at once (e.g., status
_𝐴_
summaries), booked to recap

_𝜇𝑖_ Tokens of follow-up messages the simulated user sends after the shared
initial task prompt

_𝜆,_ _𝜙_ Words per token ( _𝜆_ = 1 in Example A token-rate units) and read fraction
( _𝜙_ ∈[0 _,_ 1]; _𝜙_ = 1 in main analysis)

_𝜈𝑟,_ _𝜈𝑤,_ ¯ _𝑟_ Reading and composing rates (tok/min) and per-switch resumption timein minutes (Example A: 300 and 30 tok/min; ¯ _𝑟_ = 5 s = 1/12 min)

_𝐴,_ _𝐸_ hr Total converted attention (minutes over all 24 tasks) and hourly attentionefficiency _𝐸_ hr = 60 _𝐸_ = _𝑊_ /( _𝐴_ /60) (binary tasks/h; Eq. (6) rescaled by 60)

_𝜏_ raw Raw solver tokens (Eq. (cache writes, cache reads, and output3) with unit weights), summing uncached input,

_𝐸_ _𝐸_
_𝐺_ att − 1 control arm,Percentage change in( _𝐸_ cand/ _𝐸_ ctrl −(equivalently1) × 100% hr) of a candidate arm over its

Table 8 | Symbols used in attention conversion; _𝐴_ read _,𝑖_, _𝐴_ write _,𝑖_, _𝐴_ recap, _𝛾_, _𝑌_, _𝐸_, _𝐺_ att, _𝐾_, _𝑛_ sw, _𝑊_, _𝑄_, _𝑛_ int,

_𝑤_ _𝑟_
¯, and ¯ follow Section 2.

_𝑂_ [vis]
**Counting** **rules** **and** **45-point** **sensitivity** **grid.** First-exposure reading _𝑖_ sums public assistant

messages displayed in the user-facing conversation (Bunny’s main thread, the shared batch session,
or each individual task session) plus inspected deliverable files up to a fixed four-file quota per
task, deduplicated by content hash across submissions so unchanged files are never billed twice.
Because initial task prompts are identical across all arms, _𝜇𝑖_ counts only follow-up user messages
sent after initial dispatch. In Bunny and batch arms, all main-thread messages are booked to _𝑂_ [vis]

( _𝑂_ [rec] = 0), and remaining inside one user-facing thread yields _𝑛_ sw = 0 under session-return counting
(even though product UIs allow optional side-panel inspection; Section 8.2). Because GDPval tasks

24

MiniMax Code: Harness Engineering for Agent Efciency

are scored continuously on [0 _,_ 1] without a binary pass threshold whereas shared coordinator and

_𝑊_ _𝐴_
batch threads span the whole suite, counts accepted tasks among the 16 binary tasks while and

_𝜏_ _𝐸_
raw sum across all 24 tasks (making hr a conservative suite-wide binary throughput rather than

_𝐺_
a 16-task-only rate); pairwise ratios att compare arms over the identical 24-task mix and are read
alongside GDPval mean score _𝑄_ in every row. Our primary proxy ( _Example A_ ) sets _𝜈𝑟_ = 300 tokens/min,
_𝜈𝑤_ = 30 tokens/min, and ¯ _𝑟_ = 5 s (1/12 min) per session return ( _𝜆_ = _𝜙_ = 1, literature bounds in
Appendix F.1). To ensure conclusions do not rest on one rate choice, every pairwise comparison
is evaluated across all 45 combinations of _𝜈𝑟_ ∈{200 _,_ 300 _,_ 500} tokens/min × _𝜈𝑤_ ∈{20 _,_ 30 _,_ 60}
tokens/min × ¯ _𝑟_ ∈{0 _,_ 5 _,_ 15 _,_ 30 _,_ 60} s (0–1 min in Eq. (14); Table 26), and a saving is called directionally
robust only if _𝐴_ cand/ _𝐴_ ctrl _<_ 1 across all 45 points.

![](../images/source-p25-1.png)

- · ·

![](../images/source-p25-2.png)

_𝐴_
Relay between tasks: finding, reading and copying in source task 1 is recap; composing and sending the
message in target task 2 is _𝐴_ write _,_ 2.

_𝐴_
recap **:** **booked** **once** **for** **the** **run**
rebuilding context after switching back - polling who is done or stuck

deciding which task to look at next - the source-task side of a relay
