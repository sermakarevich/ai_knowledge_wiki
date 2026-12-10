# **5. Leverage Efficiency**

### **5. Leverage Efficiency**

The machine tokens and human minutes saved by the first two layers are spent once, on the current
task. A packaged capability—a skill, a plugin, or a Mini App that encodes an effective workflow—
is paid for once ( _𝐵𝑐_ + _𝑀𝑐_ ) and yields savings Δ _𝑐,𝑖_ across every subsequent task it serves, Eq. (8).
Two structural forces work against this compounding in practice: a capability that users or agents
cannot discover is never reused ( _𝑛𝑐_ ≈ 0), and an installed capability that injects verbose schemas
or instructions into every request taxes the many turns it never serves. This chapter examines the
packaging vehicles in MiniMax Code (Sections 5.1–5.2), derives how bounding context holding cost
lowers the break-even reuse threshold 23-fold while stating why counterfactual Λ _𝑐_ ratios remain open
(Section 5.3), and traces two shipped team and product workflows against Eq. (8) (Section 5.4).


**5.1.** **Mini Apps: Dual-Surface Packaging for Humans and Agents**

A Mini App packages a working domain solution into an installable application inside MiniMax Code.
Each Mini App is a versioned plugin whose manifest declares an interactive web view rendered by
the host alongside a Node backend managed in a separate process, and can bundle skills, subagent
definitions, and MCP server tools within the same unit. Users can author a Mini App conversationally
via `/miniapp-creator` from a task description or concrete workflow: local publishing installs the
package and starts its runtime immediately, while sharing through the public community repository
and official marketplaces separates local prototyping from team-wide or public distribution.

Once installed, the host registers the Mini App’s skills in `<available_skills>` and its MCP tools
in the agent’s tool list, while gating calls from the app backend into host or agent capabilities behind
user-revocable permissions. Consequently, the reusable artifact is no longer a one-off chat transcript
or static export, but an installed dual-surface package that humans operate visually and agents invoke
programmatically across later sessions. In Eq. (8), authoring, runtime maintenance, and marketplace
review contribute to _𝐵𝑐_ + _𝑀𝑐_ [upkeep], whereas the prompt footprint of registered skills and MCP tools

enters per-request holding cost _ℎ𝑐_ below (distinct from OS process memory). Installation and tool-call
logs capture distribution reach and invocation frequency, not counterfactual per-task savings Δ _𝑐,𝑖_, so
we evaluate Mini App leverage structurally rather than claiming unmeasured Λ _𝑐_ ratios.


**5.2.** **Plugins, Marketplaces, and Context Holding Cost**

A plugin is MiniMax Code’s atomic distribution unit: a single versioned package can bundle skills,
MCP servers, hosted-application connectors, lifecycle hooks, subagents, and a Mini App, published
from official China and overseas catalog repositories without waiting for a client binary release. Each
term of Eq. (8) maps to concrete harness machinery.

**Lowering build cost** _𝐵𝑐_ **and sharing upkeep** _𝑀𝑐_ [upkeep] **.** Authors write against one declarative package

contract checked by a deterministic validator before review; merging into the catalog branch distributes
the package to every client at its next sync. External contributions traverse the same contract through
an intake pipeline—deterministic schema and hygiene checks, automated pre-review, and human
merge-request review—while built-in creator skills let the agent scaffold plugins and Mini Apps
itself, shifting part of _𝐵𝑐_ from human attention to machine tokens. Similarly, publishing a bug fix or
workflow refinement once updates every holder automatically: for example, when internal reviewers
found conclusions hard to extract from two product-instrumentation analyses produced with our
data-analytics plugin, updating the plugin’s reporting skill once to place headline findings ahead of
appendix queries and tables propagated that structure to all subsequent analyses without per-user
retraining.


30

MiniMax Code: Harness Engineering for Agent Efciency



**Bounding context holding cost and raising discovery.** On the token ledger of Eq. (8)—keeping
human authoring and revision minutes in their separate attention-layer ledger so units never mix—
every installed capability carries an implicit _context holding cost_ alongside any machine tokens spent
scaffolding or updating it ( _𝐵𝑐_ + _𝑀𝑐_ [upkeep] ). If capability _𝑐_ adds _ℎ𝑐_ tokens to the request prefix across _𝑁𝑃_



scaffolding or updating it ( _𝐵𝑐_ + _𝑀𝑐_ [upkeep] ). If capability _𝑐_ adds _ℎ𝑐_ tokens to the request prefix across _𝑁𝑃_


_𝑐_
total requests from its holders—including the vast majority of turns that never invoke —cumulative
token-layer upkeep becomes



_𝑀𝑐_ = _𝑀𝑐_ [upkeep]



_𝑐_ [upkeep] + _𝛼_ c _ℎ𝑐_ _𝑁𝑃,_ (15)



_𝛼_
billed at the cached-input weight c of Eq. (3) while the prefix remains cached. Without harness
bounds, a rich ecosystem defeats itself: a capability with large _ℎ𝑐_ can burn more weighted tokens idling
in prefixes than it saves on the occasions it runs. MiniMax Code bounds _ℎ𝑐_ through the token-layer
mechanisms of Section 3: Tool Search shrinks average MCP tool footprint in our 162-tool suite from
285 tokens per request (46,168 inline) to roughly 12 tokens (∼ 2 _._ 0k total, independent of server
count); skill budgeting caps total skill descriptions so additional skills cost only their name; and
compaction-window freezing ensures mid-session plugin installation causes zero prefix-cache misses.
On the numerator side ( _𝑛𝑐_ ), capabilities are discovered both in the marketplace UI and inline inside
active conversations, where the agent searches the official catalog when a task needs an uninstalled
integration and offers a non-blocking setup card.



**5.3.** **Break-even Reuse and Measurement Boundaries**

Combining Eqs. (8) and (15) on the token ledger (with _𝐵𝑐_, _𝑀𝑐_ [upkeep], and Δ [¯] _𝑐_ all in weighted tokens _𝜏_ ),

a capability achieves net positive token leverage (Λ _𝑐_ _>_ 1) when

_𝑛𝑐_ Δ [¯] _𝑐_ _>_ _𝐵𝑐_ + _𝑀𝑐_ [upkeep] + _𝛼_ c _ℎ𝑐_ _𝑁𝑃._ (16)



At sustained per-request _reuse_ _rate_ _𝑟𝑐_ = _𝑛𝑐_ / _𝑁𝑃_ (so _𝑁𝑃_ = _𝑛𝑐_ / _𝑟𝑐_ grows with _𝑛𝑐_ ), each reuse absorbs
_𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ in background holding tax, shifting the amortized task-cost asymptote of Eq. (8) from _𝑐_ 0 − Δ [¯] _𝑐_
to _𝑐_ 0 −(Δ [¯] _𝑐_ - _𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ ) and finite break-even to _𝑛_ [∗] _𝑐_ [=] [(] _[𝐵][𝑐]_ [+] _[ 𝑀]_ _𝑐_ [upkeep] )/(Δ [¯] _𝑐_ - _𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ ). Because _𝐵𝑐_ is paid




[∗] _𝑐_ [=] [(] _[𝐵][𝑐]_ [+] _[ 𝑀]_ _𝑐_ [upkeep]



to _𝑐_ 0 −(Δ [¯] _𝑐_ - _𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ ) and finite break-even to _𝑛_ [∗] _𝑐_ [=] [(] _[𝐵][𝑐]_ [+] _[ 𝑀]_ _𝑐_ [upkeep] )/(Δ [¯] _𝑐_ - _𝛼_ c _ℎ𝑐_ / _𝑟𝑐_ ). Because _𝐵𝑐_ is paid

once and _𝑀𝑐_ [upkeep] once per revision whereas _𝛼_ c _ℎ𝑐_ _𝑁𝑃_ grows with every request, breaking even at all



once and _𝑀𝑐_ [upkeep] once per revision whereas _𝛼_ c _ℎ𝑐_ _𝑁𝑃_ grows with every request, breaking even at all

requires exceeding the asymptotic reuse-rate threshold:



_𝑐_ [∗] [=] _[𝛼]_ [c] _[ ℎ][𝑐]_



_._
(17)



_𝑟𝑐_ _>_ _𝑟_ [∗]



Δ ~~¯~~ _𝑐_



Because _𝑟𝑐_ [∗] [scales] [linearly] [with] _[ℎ][𝑐]_ [,] [shrinking] _[ℎ][𝑐]_ [by] [a] [factor] _[𝑘]_ [(at] [unchanged] [Δ][¯] _[𝑐]_ [)] [lowers] [the] [reuse]

frequency a capability needs to pay for itself _𝑘_ -fold. For MCP tools, deferring schemas from ∼ 285 to
∼ 12 tokens cuts _𝑟𝑐_ [∗] [roughly] **[ 23-fold]** [: at] _[𝛼]_ [c] [=][ 0] _[.]_ [2, a tool saving a hypothetical 1] _[,]_ [000 weighted tokens]



Because _𝑟𝑐_ [∗]



∼ 12 tokens cuts _𝑟𝑐_ [∗] [roughly] **[ 23-fold]** [: at] _[𝛼]_ [c] [=][ 0] _[.]_ [2, a tool saving a hypothetical 1] _[,]_ [000 weighted tokens]

per use must be invoked in roughly 1 of 18 requests when declared inline, versus roughly 1 of 400
requests when deferred (modulo one search round trip in Δ [¯] _𝑐_, Section 3.2). Table 11 summarizes what
the harness changes on each term and what remains unmeasured.

We refrain from reporting empirical Λ _𝑐_ values for three methodological reasons. First, Δ [¯] _𝑐_ is counterfac
tual: naive before-and-after comparisons on users who install a plugin confound capability value with
task selection, user expertise, and concurrent model or harness updates, so valid estimates require

_𝑐_
paired fixed-margin evaluations with and without (Sections 2.4 and 4.2). Second, telemetry records
installations (coverage) and raw tool invocations rather than completed independent task reuses _𝑛𝑐_ .
Third, human authoring minutes ( _𝐵𝑐_ on the attention ledger) are not instrumented per package.



We refrain from reporting empirical Λ _𝑐_ values for three methodological reasons. First, Δ [¯] _𝑐_ is counterfac


**5.4.** **Team and Product Case Studies**

Two shipped artifacts illustrate how packaging acts on Eq. (8) across engineering habits and multimodal editing without claiming measured Λ _𝑐_ .


31

MiniMax Code: Harness Engineering for Agent Efciency


Term What the harness changes Evidence in this report Open measurement



Multi-version plugin updates
shared across all installations



_𝐵𝑐_



Official China and overseas
catalogs populated without
client releases



_𝑐_ [upkeep] Single catalog merge updates
all holders at next sync



∼ 285 → 12 tok/MCP tool (23×
lower _𝑟𝑐_ [∗][); marginal skill costs]



_𝑀_ [upkeep]



Declarative contract, validator,
client-decoupled catalog
publish, intake pipeline,
creator skills



Authoring effort per
capability

Maintenance effort
per revision

Active request volume
_𝑁𝑃_ per capability



_𝛼_ _ℎ𝑐_ _𝑁𝑃_
c



Tool Search deferral; skill
description budget;
compaction-window freeze



lower _𝑟𝑐_ [∗][); marginal skill costs]

its name; zero miss on install



_𝑛𝑐_ Marketplace search and inline Installation coverage records Completed task-level
conversation setup cards reuse counts



Δ¯ _𝑐_ - 


Paired counterfactual
token and attention
savings



Table 11 | How MiniMax Code acts on each term of Eq. (8). Holding costs are measured offline from
request assembly; no capability’s Λ _𝑐_ is claimed.


**MiniMax Code Stack: turning engineering habits into portable skills.** The MiniMax Code Stack [2]

packages the workflows our team uses to build MiniMax Code—when to delegate to a subagent,
how long to wait on background commands, when to compact context, and how to audit agentauthored diffs—into contributor _stacks_ containing `SKILL.md` skills, plain-text checklists, and day-today `WORKFLOW.md` guides. Four stacks ship in the repository, including a 19-skill daily engineering
stack, an evidence-backed merge-request review stack whose pass/fail verdict is enforced by a
deterministic script tuned weekly on team MRs (which, in one merge request, caught a batched
update path that truncated a tool’s input preview and prompted a regression test), a requirementmanagement stack, and an architecture-walkthrough slide skill; several skills directly operationalize
mechanisms from Section 3 (context-bill audits, prefix-cache inspection, and compaction selection)
alongside engineering-notes articles. Templates and CI runs of the official plugin validator bound _𝐵𝑐_ ;
version-gated marketplace updates share _𝑀𝑐_ while costing one catalog line per skill until loaded; and
strict hygiene checks forbidding internal hostnames, codenames, metrics, or secrets let _𝑛𝑐_ expand
from one author to the team, external developers, and other `SKILL.md` -compatible agents.

**MiniMax Video: co-editing a persistent project surface.** MiniMax Video [3] illustrates how a Mini
App changes rework between human and agent by preserving an editable multi-track timeline across
turns (Figure 23). Unlike an exported MP4 where lettering is baked into pixels, motion-graphic title
cards retain wording, typography, and color as object-level properties that the person can tweak
directly during playback (with undo) and the agent can read, batch-update via `edit_item`, and
preview frame by frame before the user approves a proposal.

Figure 24 contrasts revising a six-title sequence in chat-only export mode versus the shared project
surface. In chat-only review, even a minor wording and pacing tweak on the opening card must be
translated into natural-language coordinates, executed by the agent on a fresh turn, and re-inspected
in a re-exported file before style propagation is verified. With the shared project open, the person
adjusts the opening card directly during playback without an agent round trip, then asks the agent
to propagate matching typography and color across the remaining five cards in one reviewable

_𝑐_
draft. In Eq. (8), the packaged Video editor is the capability and the saved timeline is the task
artifact: reopening yesterday’s timeline to finish the same assignment counts as a single task, whereas

2 `[https://github.com/MiniMax-AI/mcode-stack](https://github.com/MiniMax-AI/mcode-stack)`, released under the MIT license.
3MiniMax Video 1.1.6, `plugins/minimax-video` in the official China marketplace catalog.


32

MiniMax Code: Harness Engineering for Agent Efciency



![](../images/source-p33-1.png)





















Figure 23 | Shared work surface in MiniMax Video: the graphical editor and the agent’s tools operate
on the same persistent timeline, and both inspect previews before export.

**(a) Review an export in chat**



![](../images/source-p33-2.png)















**(b) Edit the shared project**



![](../images/source-p33-3.png)













Figure 24 | Revising one opening title and propagating its style across five later cards: (a) chat-only
export review requires describing the local tweak in prose; (b) shared-project co-editing lets the
person adjust the opening card directly during playback and delegate batch style propagation to the
agent (schematic; block widths are not measured durations).


producing a new cut for a separate assignment increments _𝑛𝑐_ by one even when starting from an
existing template. Packaging and maintaining the editor enter _𝐵𝑐_ + _𝑀𝑐_, while quantifying net token
and attention savings Δ [¯] _𝑐_ requires paired multi-task timing at matched output quality.
