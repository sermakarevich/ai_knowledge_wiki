> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons? — Intermediate

For a working engineer, the practical question is narrow: when an agent writes a note after one task and reads it back many
tasks later, can that note be trusted, and what happens when it cannot? The paper's qualified answer is that agents do reuse
experience and do save repeated exploration, but reuse through memory is currently unreliable. Savings are real; dependable
improvement is not guaranteed. That distinction — cheaper because it reuses, yet sometimes worse because it reuses the wrong
lesson — is why DejaVuBench reads best as a design warning, not as a leaderboard.

## The problem

Most earlier memory evaluations never test that trust decision. Conversational benchmarks measure recall of facts from
finished histories, replay benchmarks ask questions about pre-collected trajectories, and interactive benchmarks use horizons
short enough to fit inside a single session, so none of them forces an agent to carry a lesson beyond its context window
while it is still acting, separate a reusable procedure from a one-off observation, revise knowledge after the environment
changes, or learn from its own failed attempts. Real persistent memory layers must do all of those things at once, which is
the gap this benchmark closes. The design was motivated by a survey of 102 experienced users at a single organisation, which
the authors caution is motivation rather than a representative sample comparable to wider practice. Within that sample,
coding at 87% of the 102 respondents dwarfed chatting at 44% and personal tasks at 43%, so the reported pain is mainly
working-agent pain. Coded from free text, compaction and degradation after compaction led the failures at 30 mentions
compared with imprecise or missed retrieval at 20 mentions, ahead of stale memory with weak supersession at 12 mentions, tied
with ignoring rules and repeating mistakes at 12 mentions and fragmentation across tools at 12 mentions, all ahead of
contamination, bloat, and over-confidence at 10 mentions.

The paper organises a good memory system around four desiderata that must hold together. Token efficiency means reuse should
cut redundant exploration compared with rediscovering the environment every task, without cutting success compared with a
memory-free run. Memory reliability means outcomes should stay robust across runs, with the caveat that consistency alone is
worthless compared with correctness, since a system can reliably apply the same wrong lesson. Memory hygiene means memory
must never make the agent worse than no memory, tested when policies change and when scoped exceptions must not be
generalised. Iterative improvement means retained experience should let later attempts build on progress and avoid earlier
mistakes, compared with independent retries. Any single number — a token saving, a mean pass rate, a consistency score — can
satisfy one desideratum while violating another, so token efficiency, success, and run-to-run variation must be reported
together.

## Main ideas

1. **Ultra-long cross-task streams.** Related but different tasks arrive as one ordered stream totalling 6–35 million tokens
   per run, compared with a 1 million-token context window the stream exceeds many times over. Tasks share an environment or
   recurring skills so exploration can be amortised, while differing details prevent rote replay from being rewarded the way
   exact repetition would. Mid-stream policy changes and unrelated or temporary noise tasks test whether procedures survive
   while outdated rules are discarded and one-off exceptions stay in scope.

2. **Cross-attempt learning from failure.** The same hard task repeats for up to 10 attempts, compared with independent
   best-of-10 retries and with a first attempt alone, stopping when a verifier records success. Suitable tasks have multiple
   plausible approaches compared with single-approach tasks, meaningful difficulty compared with tasks solved immediately, a
   verifiable outcome, and diagnosable failure, because lacking any property reduces memory to blind retries or trivial
   repetition rather than learning.

3. **Two new synthetic suites alongside curated ones.** Cross-task transfer pairs existing DABStep with new PolicyDesk and
   APIArch suites, while cross-attempt transfer pairs SWE-Bench-Verified-Hard, EdgeBench-Lite, and SWE-Marathon. The
   synthetic suites are valuable because lessons, skills, policy-change points, and scoped exceptions are constructed
   deliberately, compared with curated suites whose realistic tasks must be taken as found; holding both kinds prevents
   tuning a memory design to one family's quirks.

4. **A minimal harness isolating four arms.** One custom harness offers only bash, file reading and writing, and finish,
   compared with richer native toolsets, under enforced turn, token, and time budgets. Its four arms differ only in memory: a
   fresh-session control, in-context learning with compaction, an agent-managed file store, and Mem0 as a harness-driven
   add-only store. Holding tools constant compared with varying them lets outcome differences be attributed to memory, which
   is the comparison a production team actually needs.

5. **An audit of stored and retrieved memory.** More than 10,000 memory read and write events were classified by an LLM judge
   as helpful, neutral, or harmful, compared with judging runs by pass rate alone. The audit distinguishes reusable
   procedures from task-specific observations at write time, blames wrongly deduced rules and stale notes for harmful reads,
   and separates cross-attempt reads that restore prior work from reads that diagnose failure — distinctions pass rates
   cannot make.

## How it works

The harness defines what each arm may do. All arms share the same minimal tools and budgets, compaction triggers when context
reaches 75% of the window before the window overflows, and a summariser identical to the solver model then replaces prior
context, compared with leaving compaction to each model's native harness. The control solves every task fresh, so it prices
single-task work compared with any reuse. In-context learning carries history forward and compacts when the window fills, so
its memory is its context compared with any external store. The file store keeps fresh sessions but persists agent-written
markdown notes between them, overwritable and model-driven compared with harness-imposed. Mem0 instead extracts facts after
each session into an append-only store that can never overwrite old notes, then injects only the 10 most relevant retrieved
notes into later prompts compared with the whole history an in-context arm carries; its extractor token usage is not counted
in the reported token figures, a caveat when comparing token costs.

Cross-task suites apply three kinds of pressure. DABStep asks analytical questions over shared files, using 447 tasks per
seed out of an original 450 tasks, the excluded 3 being dropped because empty expected answers would reward non-attempts
compared with genuine answers. PolicyDesk simulates support operations through a Python SDK, with 900 scored operational
tickets compared with 100 unrelated interruptions that change no policy and forbid writes, composed from only 22 lessons spanning
refunds, identification, invoices, attribution, subscriptions, and closure. Its policy changes land at stream positions 90,
300, 600, and 800 out of the 1,000-task stream: the approval threshold falls from $500 to $100 at position 90 compared with
the earlier $500 rule, then from $100 to $25 at position 300 compared with the $100 rule; EU customers revert to credit notes
at position 600 compared with direct refunds allowed since position 90; and approval expiry shortens from 24 hours to 6 hours
at position 800 compared with the earlier 24-hour rule. APIArch simulates financial operations over an HTTP API, with 400
core tasks compared with 100 interleaved distractions in a 500-task stream. Its curriculum escalates from 60 discovery tasks
at 1–2 skills per task through 100 composition tasks at 2–4 skills and 140 workflow tasks at 4–6 skills to 100 capstone tasks
at 6–8 skills, so later tasks demand more composition than early ones. Tasks combine subsets of 18 reusable skills with 10
business formulas, and each independently seeded environment holds 240 accounts carrying 1,920 ledger records — eight records
per account compared with a shared environment whose state would leak between tasks and fake transfer. The 100 distractions
split into 35 label operations, 25 input-error investigations, 25 one-off instructions, and 15 temporary overrides, all
scoped to single runs compared with reusable core procedures.

Cross-attempt suites instead make the agent fail, receive verifier feedback, and retry. SWE-Bench-Verified-Hard supplies 45
tasks each requiring at least an hour, from 12 popular Python repositories, compared with shorter tasks in the full verified
set. SWE-Marathon supplies the 15 CPU-only tasks kept out of an original 20 tasks, compared with the excluded 5.
EdgeBench-Lite samples 10 tasks from a pool of 51 tasks, nine optimisation problems compared with one interactive game in
that sample. The first and third score completion as binary pass or fail compared with each other, whereas EdgeBench-Lite is
continuously optimisable, so its binary-feedback label instead always reports failure and tells the agent to continue. Every
attempt starts fresh with a reset workspace, so only notes or carried context link attempts compared with keeping the
previous attempt's files. Feedback is either binary — pass or fail only — or detailed-oracle feedback explaining what went
wrong, and that contrast proves load-bearing. Finally, the study audits and hardens leakage that would void the comparison:
APIArch rule comments were read in 103 of 120 control tasks compared with tasks whose rules stayed hidden, rewards appeared
in context in 45 of 54 file-memory runs compared with runs whose rewards stayed masked, and hypothetical probing of hidden
rules appeared in 80% of DeepSeek-V4.1-Flash control tasks within an audit of 93,869 rollouts compared with rollouts limited
to real operations. Rules moved to host daemons answering only real actions, reward-bearing git history was masked, and
verifier residue was scrubbed before retries.

## Evidence

The headline cross-task finding is that memory trades rediscovery for variance. Pass rates with memory vary across seeds with
standard deviations of up to 41 points, compared with standard deviations of at most 5 points without memory, because an
early retained conclusion can steer many later decisions while memory-free errors largely average out. Both external memory
and in-context carryover show the pattern, compared with each other, so changing storage backend does not fix it. On APIArch,
GPT-6.1-Sol with the file store averaged 32.4% pass with a 41.0-point standard deviation across its 3 seeds, compared with
72.2% pass and a 1.1-point standard deviation without memory and with 79.9% pass under in-context learning. Token savings do
not rescue the claim: Claude-Haiku-5.5 with the file store on APIArch used 338.8k input tokens per task compared with 690.6k
for its control, yet passed 7.8% compared with the control's 37.6%, making it cheaper and much worse. Memory, the authors
conclude, can make an agent more efficient at following an unsuccessful approach compared with rediscovering and
course-correcting.

The mechanism is unvalidated reuse, visible in the audit. Most harmful reads come from task-specific notes or wrongly deduced
reusable rules, because agents store conclusions at the wrong generality and cannot tell generalisable knowledge from one-off
notes at read time compared with scoped, validated procedures. Seed 44 under Mem0 retrieved a precalculated total-fee value
among its top-10 notes and reused it into failure, compared with seed 42, which retrieved no rule-selection facts among its
top-10 notes and solved the task as its control did. In DABStep, some file-store seeds checked only merchant conditions and
returned 47 fee IDs compared with the 10 IDs actually triggered, then saved that partial check as the method for later tasks;
other agents repeatedly overwrote conflicting empty-array interpretations despite a manual stating null applies to all
values, compared with the correct unrestricted reading. Stale memory fails similarly: on PolicyDesk EU-refund tasks, the 2 of
3 file-store seeds keeping outdated always-fails notes failed, compared with the 1 of 3 seeds that recorded a general
try-refund-first procedure and applied it consistently. Noise shows the opposite asymmetry — agents ignore irrelevant
material while failing to supersede relevant material. Each stream interleaves 100 noise tasks compared with its scored core,
and noise reaches later context often — the exact noise line was read at the next core task on 64% of PolicyDesk boundaries
compared with 22% of APIArch boundaries under file memory, and retrieved on 2% of PolicyDesk core prompts compared with 7% of
APIArch core prompts under Mem0 — yet no core-task failure was observed attributable to noise in either suite, compared with
the stale-memory failures in the same streams.

Cross-attempt memory helps only conditionally, and feedback detail dominates. On SWE-Bench-Verified-Hard under binary
feedback, retained experience improved Sonnet-5.5 and GPT-6.1-Sol compared with independent best-of-10 retries, gave
GPT-6-Luna and Qwen3.8-27B no advantage compared with that baseline, and degraded Nemotron-3.5-Super-VL compared with it, so
the sign of the memory effect flips across models held against one comparator. On SWE-Marathon under binary feedback, the
file store matched best-of-10 for GPT-6-Astra at 46.7% pass for both arms compared with each other, and beat best-of-10 by
one task for Claude-Opus-5.5, at 60.0% compared with 53.3% out of the same 15 tasks. Detailed feedback lifts every evaluated
model: GPT-6-Astra reached 80.0% under detailed feedback compared with 46.7% under binary feedback on those 15 tasks, and
Claude-Opus-5.5 reached 93.3% compared with 60.0%, because diagnostics convert failure into a specific revision compared with
a blind retry. Even then, more than 80% of helpful reads restore artifacts, instructions, or state compared with the
diagnosis remainder, so most apparent learning is progress preservation. For capable models that preservation is efficient:
GPT-6-Astra reached 80.0% pass by attempt 10 under oracle feedback with 48 million mean cumulative tokens per task under the
file store compared with 178 million under in-context learning at the same 80.0% pass, under one-third the tokens, while less
capable models fall short with the file store compared with their in-context arms.

Three comparisons bound the interpretation. Protocol confounds memory: on EdgeBench-Lite, binary feedback carried across 10
fresh attempts and an external store over the same 10 attempts gained comparably over best-of-10 sampling compared with each
other, while frequent-short-attempt Sonnet-5.5 benefited from many submissions and long-attempt GPT-6.1-Sol was hurt by
frequent shortening, compared with treating attempt length as neutral. A stronger Mem0 extractor did not help: over 900
PolicyDesk core tasks with Sonnet-5.5 as agent, GPT-6.1-Sol extraction averaged 56.4% pass compared with 63.3% for GPT-6-Luna
extraction, a −6.8-point difference against per-seed swings from +1.8 points to −17.0 points, so seed variation swamped
extractor capability compared with any extractor main effect. And many in-context runs triggered more than 15 compactions
with no decline in pass rate toward stream end compared with earlier positions, against the survey's 30-mention ranking of
compaction degradation ahead of retrieval at 20 mentions — either controlled benchmarks miss real-world clutter compared with
real workspaces, or users misattribute degradation to compaction.

## How to apply it

Treat persistent memory as an untrusted cache. Validate recalled lessons for scope and current validity before reuse, because
harmful reads were task-specific values and wrongly generalised rules reused unchecked compared with procedures probed
directly against the environment. Separate reusable procedures from single-task observations at write time, and make
supersession explicit — expiry, revision, or replacement when a policy change invalidates a rule — rather than appending
alongside it, since both overwritable file stores and append-only stores preserved stale rules compared with the seed that
recorded one general procedure and survived. Audit reads and writes as helpful, neutral, or harmful, since harmful reads are
visible in traces before they cluster into failures compared with pass-rate-only monitoring.

Evaluate memory the way the benchmark forces you to. Report success, token cost compared with a memory-free control, and seed
variation compared with that control together: 7.8% pass at 338.8k input tokens compared with 37.6% at 690.6k is a
regression, not an efficiency win, and a mean of 32.4% with a 41.0-point standard deviation compared with 72.2% with a
1.1-point standard deviation is a lottery, not a measurement. Use enough seeds to see seed-42-versus-seed-44 divergence
compared with a single anecdote, recalling that only 1 of 3 seeds recorded the general procedure after the same PolicyDesk
event compared with the other 2. For self-improvement claims, compare retained experience with independent best-of-N retries
at the same attempt budget — 10 retained attempts compared with 10 independent attempts — vary feedback detail separately
because detailed feedback moved GPT-6-Astra from 46.7% under binary to 80.0% under detailed on the same 15 tasks compared
across grades, and control attempt duration and submission frequency compared with the 10-fresh-attempt versus 5-session
EdgeBench-Lite protocols. Count tokens to first pass compared with the full budget, and label artifact restore as restore
compared with diagnosis, given the more-than-80% restore share of helpful reads.

Build in the evidence's order of value. First buy diagnostic verifier feedback and explicit progress preservation —
snapshots, saved artifacts, reconstructable state notes — because those carried the gains, with file-store-plus-oracle
matching in-context accuracy for GPT-6-Astra at 48 million tokens compared with 178 million. Second, add validation gating,
scope labels, and supersession, because restore without validation propagated errors such as the 47-versus-10-ID partial
check compared with single-task containment. Third, choose a store by update semantics and failure mode: overwritable file
stores can be corrected but also overwritten into conflict, append-only stores preserve provenance but cannot retract, and
in-context carryover avoids a separate store at rising token cost compared with fresh sessions, so pick the mode your traces
can detect. Finally, harden the harness before trusting any memory comparison: keep rules and rewards off agent-visible
mounts, mask reward-bearing history, scrub verifier residue between attempts, and close hypothetical-query leaks, because 103
of 120 control tasks reading a leaked comment and 45 of 54 runs seeing rewards in context show leakage compared with
isolation is common enough to void results silently.
