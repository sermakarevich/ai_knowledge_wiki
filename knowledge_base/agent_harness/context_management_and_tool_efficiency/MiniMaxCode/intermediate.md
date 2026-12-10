> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# MiniMax Code: Harness Engineering for Agent Efficiency — Intermediate

## The problem

Agent harnesses are often treated as thin wrappers around a frontier model, while real progress is assumed to come from model training
alone. MiniMax Code starts from the opposite observation, which is that once a capable model can finish everyday engineering work, the
harness governs what each finished job costs. The paper holds the model fixed and varies only the harness, running the same checkpoint
across many mainstream harnesses and a large curated task set. Quality converges tightly at the top, while machine cost spreads widely from
harness to harness. That spread is the central problem, because capability decides whether a job can be finished while the harness decides
whether each accepted job is economical enough to run all day.

The cost appears in three places that motivate the three-layer framing. First, machine tokens and turns accumulate because every request
re-reads growing context, including large tool definitions and verbose intermediate outputs that are paid for again on every later turn.
Second, human attention is consumed when people restate constraints, check progress across windows, relay context between sessions, and
recover from interruptions. An agent that saves machine tokens while exhausting its user has merely shifted compute spend into a human
attention tax. Third, reusable know-how stays trapped inside single sessions, so the next teammate or repository starts over instead of
compounding proven workflows. The paper therefore defines whole-system efficiency as delivered accepted work divided by scarce resource
consumed, evaluated separately for machine tokens, human attention, and reusable capability, and always under an explicit quality gate that
prevents failing cheaply from looking efficient.

## Main ideas

1. **Unified efficiency with a non-inferiority gate:** the system under test is a single model
or role-assigned model pair inside a harness, judged on a task suite by normalized scores, binary acceptance, and task weights, where
delivered value is the sum of accepted weights. Efficiency is a ratio of suite totals rather than a mean of per-task ratios, so rejected
runs add work value of nothing while contributing their full cost to the denominator. Single-model comparisons use weighted tokens with
uncached input normalized alongside raw, cached, output, and request counts, while multi-model workflows use price-weighted cost whose
reciprocal is cost per accepted task. Harness gains and cross-model interactions are expressed as gain ratios across model generations,
cross-layer equations share the accepted-work numerator to link token efficiency to attention efficiency and to funding of reusable
capabilities, and every claim is gated by requiring quality to stay within a small pre-fixed margin before execution and testing that margin
with the lower bound of a paired task-bootstrap interval.

2. **Tool Search with catalog and compaction-window freezing:** extension tools are deferred
together once schemas or tool counts exceed fixed budgets, while core file, search, and shell tools stay inline because they are used on
nearly every turn. Deferred schemas are discovered through client-side ranked search plus validated execution under the same hooks and
permission gates, supported by a small server-grouped catalog on every request and lossless argument coercion for missing inline schemas.
Inline declarations and the skill catalog are frozen byte-identical across each compaction window, with mid-window changes delivered as
trailing notices, which preserves prefix-cache hits that would otherwise be lost after the first differing byte and turns repeated tool-list
re-billing from a large repeated weighted cost into a single small notice.

3. **Programmatic tool calling and bounded execution:** instead of paying one request and one
history increment per tool call, the model writes asynchronous code invoking namespaced tools inside a sandboxed worker, so parallel reads
and in-program filtering collapse dozens of single-step reads into a few program requests and only return values enter history. The same
batching idea drives browser programs that resolve locators live inside the worker without inspecting first and computer-use batches that
execute sequences of interface actions with semantic diffs, truncation notices, and zoomed crops rather than full state dumps, jointly
cutting request count and per-step history growth.

4. **Prefix-stable compaction and retrieval-bounded memory:** long sessions are split so a
persistent coordinator never ingests raw tool outputs while workers execute bounded tasks and return structured reports, and coordinator
context is compacted asynchronously with on-demand transcript retrieval, bounded header budgets, persistent constraint ledgers, and shared
workspace conventions. Bounding history only works when older detail remains recoverable, so lowering the compaction trigger with retrieval
keeps score while cutting main-request cost, whereas retrieval turned off collapses score.

5. **Bunny coordination for attention efficiency:** one persistent main conversation sits between
one person and many isolated task sessions, owning task lifecycle, constraint ledgers with a capped size, selective interruption only on
decisions only the person can make, rate-limited turn-boundary report merging, crash-safe delivery watermarks, and pre-delivery self-check
with closure authority. Attention is measured by converting boundary text to minutes at parameterized reading, composing, and resumption
rates with first-exposure reading plus a deduplicated file quota, and every comparison is checked across many combinations of reading,
writing, and switch costs with savings claimed only when the candidate stays below control everywhere.

6. **Role-asymmetric model pairing and leverage packaging:** delegated work is split into a large
worker share for bounded exploration and execution and a small coordinator share for constraint recognition, decomposition, verification,
and reporting, so the strongest model stays on coordination while lighter models handle routine volume and the strongest solo model is kept
for tightly coupled single-thread work. Reusable capability is priced as dimensionless leverage of cumulative per-reuse savings over build
plus upkeep plus per-request holding cost billed at cached weight across all holder requests, which yields a minimum sustained reuse rate
for net positive return and explains why deferring schemas, capping skill descriptions, and freezing windows lower the required reuse
frequency by an order of magnitude.

## How it works

The token layer bounds each term of the repeated context bill. Tool Search shrinks the declaration term by keeping only core tools inline
and fetching extension tools on demand through search and a compact catalog. Programmatic calling and action batching cut request count and
history growth by moving loops, parallel reads, filtering, navigation, and interface sequences inside workers and programs.
Prefix-cache-friendly freezing keeps immutable blocks before mutable fields and freezes tool lists and skill catalogs within each compaction
window, so mid-session changes arrive after the cached prefix rather than mutating it. Coordinator-worker compaction bounds accumulated
history by isolating raw traces in task sessions and compacting only the coordinator with retrieval, while compact browser and computer-use
perception emits one line per actionable element and returns semantic changes rather than full dumps.

The attention layer routes multi-task supervision through one coordinator thread. The coordinator decomposes requests into bounded tasks,
dispatches each to an isolated project session, tracks execution, reviews deliverables against itemized criteria, and reports consolidated
outcomes. It interrupts only when blocked on a decision only the person can make, surfaces blocked and failed work first in an ordered state
block, rate-limits incoming reports across rolling windows, never preempts an in-flight coordinator turn, releases slots while awaiting
human input, merges mid-turn child completions into a single delivery at turn end, records delivery watermarks for restart recovery, and
closes a task only when the receiving coordinator turn explicitly concludes it. Boundary text plus inspected files become reading time,
follow-up messages become writing time, and session returns become recap time, evaluated across a wide sensitivity grid so brevity cannot
disguise incomplete work.

The leverage layer packages proven workflows so later tasks inherit them. Mini Apps combine an interactive view with a backend that can
bundle skills, subagent definitions, and server tools, authored conversationally and shared through local install or marketplace
distribution. Plugins bundle skills, hosted connectors, lifecycle hooks, subagents, and Mini Apps under one declarative contract with
validation and intake review, where one catalog merge updates every holder at next sync. Holding cost is controlled by the same token
mechanisms, because deferred schemas, budgeted skill descriptions, and frozen windows keep the per-request prefix tax small while
marketplace search and inline setup cards support discovery and reuse.

## Evidence

The harness comparison holds the model fixed across eight harnesses and two hundred thirty tasks, where the top six scores span only about
one point from roughly fifty seven percent compared with roughly fifty eight percent for the leader, while per-task candidate tokens vary
nearly threefold from about seventeen million per task compared with about forty eight million per task for the most expensive harness.
MiniMax Code scores about fifty seven point six percent compared with about fifty eight point two percent for Claude Code, a gap of less
than one point compared with the paired bootstrap interval spanning zero, while using about fifty seven percent fewer raw tokens than Claude
Code measured as about four point eight billion compared with about eleven point one billion total. Weighted cost shows the same pattern at
about five million per task compared with about eleven million per task for Claude Code, a cut of about fifty five percent compared with
Claude Code, with smaller but consistent cuts of about nineteen percent compared with OpenCode, about fourteen percent compared with
DeepSeek Harness, and about thirteen percent compared with oh-my-pi, and with no harness scoring higher on fewer raw or weighted tokens than
MiniMax Code.

Tool Search on the full extension-tool setup halves input tokens from about one thousand sixteen thousand per session compared with about
five hundred forty five thousand per session with deferral, and cuts estimated weighted cost by about forty four percent compared with the
all-inline baseline, at a pass rate moving from about eighty eight point five percent compared with about ninety three percent with
deferral, a gain of about four and a half points compared with a pre-specified five-point non-inferiority margin. The saving comes largely
from removing about forty three thousand tool tokens from the first request compared with the inline baseline, saved again on every cached
re-read, while the small catalog itself cuts input by about eleven percent compared with search without a catalog by moving the first valid
tool call earlier. Window freezing moves post-change byte-identical prefixes from zero percent compared with one hundred percent with
freezing, and cuts uncached input by about ninety six percent compared with the mutating baseline. The overhead appears in process metrics
rather than quality, with about three and a half extra requests per session compared with about thirteen requests per session inline, and
call errors roughly doubling from a low base of about zero point one per session compared with about zero point three per session with
deferral.

Programmatic calling cuts tokens per run by about twenty three percent compared with direct calls on a large internal coding suite, measured
as about eight million compared with about six million per run, with requests falling by about twenty eight percent compared with direct
calls and score rising by about two points compared with direct calls. On a smaller general-work procedure suite the same mechanism cuts
tokens per run by about forty four percent compared with direct calls, measured as about fifteen million compared with about eight million
per run, with requests falling by about thirty six percent compared with direct calls, while mean score shifts by about minus two points
compared with direct calls and therefore fails the validity gate and is reported as a cost-saving quality trade-off rather than a valid
optimization. Illustrative median runs fall from about one hundred thirty four requests compared with about sixty four requests with
programs on a coding task, and from about ninety six requests compared with about forty four requests with programs on a procedure task,
with tokens falling from about eleven million compared with about seven million and from about eleven million compared with about five
million respectively versus direct calls.

Browser programs on a hard web subset raise pass rate from about eighty one percent compared with about eighty three percent with programs
on, while cutting tokens per run by about forty percent compared with programs off and requests by about forty five percent compared with
programs off, with tokens per pass falling by about forty one percent compared with programs off. Optimized computer-use interfaces raise
mean score from about sixty three points compared with about sixty nine points with optimization, while cutting tokens per run by about
fifty one percent compared with original interfaces and requests by about forty five percent compared with original interfaces, with tokens
per full-credit run falling by about forty nine percent compared with original interfaces. Compact observations alone cut total tokens to
about seventy three percent compared with full observations at unchanged request count of about one hundred percent compared with full
observations, while browser programs cut request counts despite tokens per request rising by about ten percent compared with single steps,
and computer-use batches cut request counts at nearly unchanged request size within about three percent compared with single actions.

Compaction with retrieval on a long-context memory subset cuts main-request cost from about one hundred three percent compared with about
seventy four percent with earlier compaction, a cut of about twenty eight percent compared with default compaction, at unchanged score
moving by about plus zero point zero three compared with default compaction, whereas retrieval turned off drops score from about zero point
sixty five compared with about zero point four seven without retrieval. Attention coordination cuts converted attention to about zero point
three five times compared with single-task controls at concurrency three, and to about zero point three two times compared with controls at
concurrency five, with the middle pairing falling to about zero point eight times compared with controls at concurrency three and to about
zero point six seven times compared with controls at concurrency five, and every comparison holding below control across all forty five rate
settings compared with controls showing zero sign reversals. Cross-concurrency scaling stays nearly flat under coordination at about one
point three times and below one times when moving from three to five tasks compared with single-task controls climbing to about one point
four times and about two point four times over the same step, while shared-session batching swings from worse at about two times compared
with controls at concurrency three to better at about zero point three six times compared with controls at concurrency five as summaries
compress.

Role-asymmetric pairing cuts price-weighted cost to about zero point two three to zero point two eight times compared with the all-frontier
reference when using external Flash workers, and to about zero point three seven to zero point four five times compared with the same
all-frontier reference when using first-party Flash workers, a saving of about fifty five to seventy seven percent compared with
all-frontier delegation, while retaining coordinator rubric scores near seventy three points compared with about seventy three points for
all-frontier delegation. Reversing roles raises cost to about one point zero eight times compared with the all-frontier reference while
dropping benchmark quality to about zero point six five compared with about zero point seven zero for the reference, confirming that the
strong model belongs on coordination rather than bulk execution. Context-bounding gains persist across model families with deferral gains
near twofold on each line compared with inline baselines, argument repair is absorbed from a sevenfold cut on older Flash compared with a
flat floor near half a percent on newer models, and window freezing is model-independent. On public suites the same checkpoint ranges from
about ninety two points on terminal work compared with about eighty eight points on general professional work down to about thirty six
points on harder central-unit tasks compared with about fifteen points on science workflows, showing where harness efficiency matters most
once capability is already sufficient.

## How to apply it

Treat the harness as the first efficiency lever once the model can solve the work. Freeze quality first by fixing an acceptance check and a
small non-inferiority margin before running, then optimize cost only when the paired interval stays above that floor. Measure efficiency as
accepted work over total cost including failures, so failing cheaply never looks efficient, and report raw, cached, output, and request
counts alongside weighted cost so others can re-weight.

Defer what is rarely used. Keep a small core of file, search, and shell tools inline, move extension schemas behind search with a compact
catalog, freeze declarations and skill lists within each compaction window, and deliver mid-window changes as trailing notices. Batch what
is naturally parallel by writing programs that read, filter, navigate, and act inside workers, returning only summaries, diffs, and failure
points to history. Compact aggressively but keep retrieval, because bounding the coordinator without on-demand access to older detail
preserves tokens while losing answers. Use compact observations for browser and desktop work, resolving against live pages, emitting one
line per element, and returning semantic changes rather than full dumps.

Coordinate people through one thread when concurrency grows. Give the coordinator sole ownership of task lifecycle and a small persistent
constraint ledger, interrupt only for decisions only the person can make, batch reports at turn boundaries, persist delivery state for
restarts, and verify deliverables against stored criteria before delivery. Pair models by role by keeping the strongest model on
coordination and verification while routing bounded execution to cheaper workers, keeping solo frontier execution for tightly coupled work.
Package what repeats into skills, plugins, and Mini Apps with small holding footprints, because deferred schemas and budgeted descriptions
lower the reuse frequency needed to break even from roughly one in fewer than twenty requests compared with roughly one in several hundred
requests when deferred.
