> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Agensh: Scaling Organizational Intelligence to 1,024 Agents — Intermediate

## The problem
Single-agent coding systems do their work through one context window, one stream of actions, and one
stream of memory, so complex rebuilds have to proceed step by step through a single helper. That
sequential structure keeps latency high when the task is to reconstruct the behavior of a large
reference program from scratch under a fixed time budget shared by all compared runs, especially
when internet access is disabled and only the reference binary plus local documentation can be
observed. Multi-agent harnesses were introduced to escape that bottleneck, and the dominant pattern
has been orchestrator plus workers, where a central lead plans the work, decomposes it into pieces,
assigns those pieces to concurrent helpers, and integrates what comes back. Examples of that pattern
include sub-agent and team features around familiar coding assistants, where delegated parallel
workers report back to a parent session, and swarms where a trained orchestrator decomposes and
schedules work for lower latency. The paper argues that this pattern only moves the bottleneck
rather than removing it, because overall throughput stays bounded by how much task allocation,
dependency coordination, and contribution integration one orchestrator can manage, and effective
decomposition itself usually demands a capable orchestrator. The practical consequence is that
adding more workers behind a single orchestrator eventually stops helping, while using only one
agent leaves most of the time budget underused and leaves large reconstructions unfinished. Agensh
is motivated by that gap, asking whether a persistent organization of equal workers can both finish
faster under hard latency constraints and build more complete software by discovering work,
coordinating dependencies, and integrating results without central scheduling.

## Main ideas
1. **Self-organized cooperation loop:** every worker runs the same recurring gather, claim, act, verify, and merge cycle concurrently and
   asynchronously, reading the shared goal and peer progress, announcing a self-proposed subtask, doing
   the work locally while publishing reusable findings, checking the result against acceptance criteria
   with revision until it passes, and merging the verified change into shared work before looping
   again, so discovery, allocation, and integration of subtasks emerge from peer behavior rather than
   from assignments handed down by a boss.
2. **Lightweight organization infrastructure:** three shared coordination surfaces make that loop possible across many concurrent workers, namely a
   shared workspace that holds proposed and integrated work with concurrent writes, asynchronous reads,
   version history, and visible merge conflicts, a message interface that carries organization-wide
   announcements on a shared channel plus urgent one-to-one direct messages with retained history for
   settling overlaps and dependencies, and shared context that retains concise reusable findings and
   work intentions in an append-only store with recent memory plus search over longer history, so
   accumulated code, conversations, and knowledge stay visible throughout the organization.
3. **Organization layer above single-agent harnesses:** Agensh does not replace the local agent loop that maintains conversational state, invokes the model,
   executes tools, and produces the next response, but wraps it with identity, cooperation protocols,
   event routing, dispatch, workspace access, messaging, shared context, and recovery, with the
   cooperation behavior expressed as identical workflow instructions for every worker apart from worker
   identity and connected through small adapters, so the same organization logic can sit above
   different underlying harnesses without changing the shared services or the local loop.
4. **Event-driven runtime with a concrete rebuild cycle:** each worker is paired with a router that listens for repository and message activity, deduplicates
   and orders queued events, and combines them into the next prompt for a persistent session with
   retry, restore, idle-continuation, and publish reminders, while shared context arrives both at the
   start of a new turn and inside the turn alongside infrastructure tool results, supporting a
   practical claim, build, check, and merge cycle in which workers observe the reference binary,
   announce what they are taking, rebuild from current shared code, compare reference against build on
   the same inputs, push and merge with conflict resolution, and publish a summary before repeating.

## How it works
A worker begins an iteration by gathering the shared goal, the current state of the shared codebase,
recent peer progress and messages, and accumulated findings, while also probing the reference binary
and the environment to decide what useful piece remains undone. When it sees such a piece, it
proposes the subtask itself and announces its scope as a claim in shared context, which lets peers
pick a different angle instead of duplicating effort, and when two claims overlap the involved
workers settle the collision directly through messages rather than waiting for a central decision.
The worker then implements the claimed piece locally from the current shared codebase without
needing continuous synchronization, publishes intermediate findings that peers could reuse, and
treats peer findings arriving mid-turn as guidance for its own work, stopping work that a peer has
already falsified, reusing confirmed behavior descriptions and observations, and negotiating only
when another claim targets the same area it is building. Verification is the responsibility of the
worker doing the change, which differentially checks its build against the reference on the same
inputs, revises until the acceptance criteria are met, synchronizes with the latest shared code
before merging, and resolves conflicts by incorporating peer progress and rechecking rather than
overwriting it. Merging turns individual progress into collective progress, because the worker
integrates its branch into the shared main line, describes what changed along with the underlying
idea and verification evidence, and thereby gives the next iteration of every peer a stronger
starting point to build upon. Communication follows a priority scheme that matches urgency to
interruption cost, so organization-wide announcements arrive at the start of a loop iteration while
urgent direct messages and fresh shared-context entries can arrive inside an active turn alongside
infrastructure tool results, without interrupting arbitrary running processes, and retained
conversation history supports overlap resolution, dependency negotiation, and help requests while
peers keep working. The runtime keeps this asynchronous organization alive at scale through durable
per-worker event queues, unique event identifiers for deduplication, combined delivery of pending
events into the next prompt, progressively longer waits before retrying failed deliveries,
restoration of prior sessions after router restarts, prompts that nudge idle workers back to
unexplored reference behavior, reminders to publish findings when a turn produced none, and
staggered activation plus explicit merge reminders near the end of the fixed budget window shared by
all compared runs, so hundreds of workers can join gradually, stay busy, and land their work in
time. The concrete rebuild discipline used in the reported experiments makes the abstract loop
tangible, because workers repeatedly observe unexplored areas of the reference binary, announce the
taken area, reproduce the observed behavior under constrained local resources, check reference
against build, push and merge through pull requests with rebase and recheck on refusal, commit
everything the fresh-clone build needs, and publish a compact summary before returning to
observation, all under autonomy and offline constraints that forbid waiting for instructions or
fetching original source code from the network.

## Evidence
The headline scaling result comes from the hardest software-reproduction tasks in the reported
benchmark, where the mean final test-pass rate rises to a level of twenty-eight point seven eight
percent with an organization of one hundred twenty-eight agents compared against a level of nineteen
point three one percent with a single agent under the same model, harness, and fixed budget shared
by all compared runs. That change is a gain of nine point four seven percentage points with one
hundred twenty-eight agents compared against the single-agent baseline, or roughly forty-nine
percent in relative terms with one hundred twenty-eight agents compared against the single agent,
showing that agent count expands what the organization can complete rather than merely dividing the
same work. The intermediate organization sizes trace a generally rising curve rather than a single
jump, with a mean final rate of twenty point six eight percent with eight agents compared against
nineteen point three one percent with one agent, then twenty-six point five two percent with thirty-
two agents compared against twenty point six eight percent with eight agents, and finally twenty-
eight point seven eight percent with one hundred twenty-eight agents compared against twenty-six
point five two percent with thirty-two agents, all under the same model, harness, and fixed budget
shared by all compared runs. The extension to very large organizations uses document-conversion
reproduction as the demanding case, where the final test-pass rate rises to fifty-five point zero
six percent with one thousand twenty-four agents compared against thirty-three point eight nine
percent with a single agent under the same fixed budget shared by both compared runs. That same
document-conversion comparison shows fifty point nine four percent with one hundred twenty-eight
agents compared against thirty-three point eight nine percent with a single agent, plus fifty-five
point zero six percent with one thousand twenty-four agents compared against fifty point nine four
percent with one hundred twenty-eight agents, a further gain of four point one two percentage points
at the largest scale compared against the already large organization, and a total gain of twenty-one
point one seven percentage points with one thousand twenty-four agents compared against the single
agent. Scale also shortens the time needed to reach a given quality level, not only the final score,
because on the same document-conversion task an organization of one hundred twenty-eight agents
exceeds thirty percent already at the thirty-minute checkpoint compared against sixty minutes needed
by thirty-two agents to pass the same thirty-percent threshold, while eight agents need ninety
minutes to pass that same thirty-percent threshold and the single agent remains below that same
thirty-percent threshold through the first two hours of the fixed budget window shared by all
compared runs. The paper pairs those performance curves with trajectory evidence that cooperation
itself broadens as organizations grow, even though every worker receives the same prompt apart from
identity and no orchestrator assigns tasks. With eight agents compared against uncoordinated solo
work, workers agree on concrete technical interfaces, implement conforming components independently,
discover overlapping claims, and change scope to complementary work after peer discussion. With
thirty-two agents compared against the smaller eight-agent pattern, integration becomes multi-worker
work in which peers review a contribution, withdraw approval after a concrete counterexample, wait
for the author to fix the issue, re-review, and merge, showing broader peer participation in quality
control. With one hundred twenty-eight agents compared against the thirty-two-agent pattern, workers
develop specialization and reusable workflows, such as choosing reviewers by relevant prior
experience, reusing successful review relationships, handing integration responsibility to a peer
who resolves conflicts and validates combined work, and converging on a standardized author-updates-
and-tests plus peer-validates-and-merges protocol that is later revised so the peer performs the
full update, test, check, and merge cycle after failures. With one thousand twenty-four agents
compared against the one-hundred-twenty-eight-agent pattern, specialization reaches organization
scale through redundant roles and same-area expertise, illustrated by multiple integrators letting a
worker contact several candidates, select the first valid responder, cancel the remaining requests,
hand over code only after selection, and rely on same-area specialists to recover and take over
after a failed attempt without depending on any single individual. Taken together, the quality gains
with one hundred twenty-eight agents compared against the single agent, the further gains with one
thousand twenty-four agents compared against one hundred twenty-eight agents, the earlier threshold
crossings with larger organizations compared against smaller ones under the same elapsed-time
checkpoints, and the progression from peer coordination with small teams compared against solo
effort toward role specialization with the largest team compared against smaller teams support the
claim that agent count is a distinct scaling dimension alongside model, harness, and budget.

## How to apply it
Treat organization size as a controllable scaling lever when a rebuild or long-horizon engineering
task faces a hard deadline, because adding concurrent self-organized workers under the same fixed
budget can both raise final completeness and reach acceptable quality earlier than a smaller team or
a lone agent given the same model and harness. Design the work so equal workers can discover and
claim it rather than waiting for a central plan, meaning keep the shared goal concrete and
observable, make the current state of the shared codebase easy to read, require explicit claims
before substantial work, and expect workers to select the next useful piece themselves after each
merge. Provide the three shared surfaces before adding workers, starting with version-controlled
shared code that supports concurrent branches, asynchronous reads, history, pull requests, and
visible conflicts, then a two-level messaging pattern with a shared announcements channel for low-
urgency coordination and interruptive direct messages reserved for imminent collisions, then an
append-only board of short typed findings covering observations, confirmed facts, falsified
approaches, active claims, and change summaries with search over full history. Make verification and
integration local responsibilities rather than centralized gates by asking each author to compare
behavior against a reference on identical inputs, revise until acceptance criteria pass, synchronize
with the latest shared code before merging, resolve conflicts through incorporation and rechecking,
and publish what changed with the idea and the evidence so peers can reuse or challenge it. Protect
shared knowledge as carefully as shared code by encouraging immediate publication of falsified
approaches so peers do not spend the same budget twice, reuse of confirmed findings instead of re-
derivation, and compact summaries that record which files changed, what the idea was, and what
verification was observed. Operate the runtime for liveness and late convergence by activating
workers gradually rather than all at once, keeping per-worker event queues with deduplication and
ordered delivery, retrying failed deliveries with lengthening waits, restoring sessions after
restarts, nudging idle workers back toward unexplored behavior, reminding silent turns to publish
findings, distributing load across machines for the largest runs, and issuing explicit stop-new-
features and merge-ready-work reminders as the fixed deadline approaches. Grow coordination norms
deliberately as headcount rises by watching for the transition from informal peer agreements to
repeated reviewer relationships, then to named integration handoffs and standardized author-plus-
validator protocols, and finally to redundant specialist and integrator roles with first-responder
selection and takeover after failure, because those patterns let larger organizations absorb overlap
and integration load without reintroducing a central orchestrator. Use this approach where tasks
decompose into many observable pieces with checkable behavior and mergeable code, such as
reproducing tool behavior, rebuilding utilities, or parallel feature and fix work, and avoid
applying it where success depends on a single sequential insight, where merges cannot be tested
independently, or where messaging and context costs would outweigh the gains from concurrency.
