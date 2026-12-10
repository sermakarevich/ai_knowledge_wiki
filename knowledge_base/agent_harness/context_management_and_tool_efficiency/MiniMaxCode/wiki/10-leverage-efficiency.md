> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5. Leverage Efficiency
**In one sentence:** A packaged capability (skill, plugin, or Mini App) is paid for once and compounds savings across every later task it serves, but only if users/agents can discover it and its idle context holding cost is bounded so the prefix tax does not exceed its per-use savings.

## Key points
- A capability costs once (_B_c_ + _M_c_) and yields savings Δ_{c,i} across every subsequent task it serves (Eq. 8); two forces defeat compounding — undiscoverable capabilities are never reused (_n_c_ ≈ 0) and verbose installed schemas tax every request they never serve.
- A Mini App is a versioned plugin with an interactive web view plus a separate-process Node backend that can bundle skills, subagent definitions, and MCP server tools; authoring via `/miniapp-creator`, local publishing starts the runtime immediately, while public community repository and official marketplaces separate prototyping from team/public distribution.
- A plugin is the atomic distribution unit bundling skills, MCP servers, hosted-application connectors, lifecycle hooks, subagents, and a Mini App, published from official China and overseas catalogs without waiting for a client binary release; one declarative contract plus deterministic validator, intake pipeline (schema/hygiene checks, automated pre-review, human merge-request review), and creator skills lower _B_c_, while one catalog merge updates every holder at next sync to share _M_c_.
- Every installed capability carries a context holding cost: cumulative token-layer upkeep is _M_c_ = _M_c_[upkeep] + _α_c_ _h_c_ _N_P_ (Eq. 15), billed at cached-input weight _α_c_ while the prefix remains cached, where _h_c_ tokens sit in the request prefix across _N_P_ holder requests including turns that never invoke _c_.
- MiniMax Code bounds _h_c_ via Section 3 mechanisms: Tool Search shrinks average MCP tool footprint in the 162-tool suite from 285 tokens/request (46,168 inline) to roughly 12 tokens (~2.0k total, independent of server count); skill budgeting caps total skill descriptions so extra skills cost only their name; compaction-window freezing gives zero prefix-cache misses on mid-session install.
- Net positive token leverage (Λ_c_ > 1) requires _n_c_ Δ̄_c_ > _B_c_ + _M_c_[upkeep] + _α_c_ _h_c_ _N_P_ (Eq. 16); at sustained reuse rate _r_c_ = _n_c_/_N_P_ this demands _r_c_ > _r*_c_ = _α_c_ _h_c_ / Δ̄_c_ (Eq. 17), so shrinking _h_c_ by factor _k_ lowers the required reuse frequency _k_-fold — here ~285→~12 tokens cuts _r*_c_ roughly 23-fold (at _α_c_ = 0.2, a tool saving a hypothetical 1,000 weighted tokens/use must run in ~1 of 18 requests inline vs ~1 of 400 deferred).
- No empirical Λ_c_ is reported because Δ̄_c_ is counterfactual (confounded by task selection, expertise, concurrent updates; needs paired fixed-margin with/without evaluations), telemetry records installations and raw invocations not completed independent task reuses _n_c_, and human authoring minutes (_B_c_ on the attention ledger) are not instrumented per package.

---
## 5.1 Mini Apps: Dual-Surface Packaging for Humans and Agents
**Covers:** Section 5 intro + Section 5.1

A Mini App packages "a working domain solution into an installable application inside MiniMax Code."

- Manifest declares an interactive web view rendered by the host alongside a Node backend managed in a separate process; can bundle skills, subagent definitions, and MCP server tools in the same unit.
- Authored conversationally via `/miniapp-creator` from a task description or concrete workflow; local publishing installs and starts runtime immediately; sharing through the public community repository and official marketplaces separates local prototyping from team-wide/public distribution.
- Once installed, the host registers the Mini App's skills in `<available_skills>` and its MCP tools in the agent's tool list, gating backend calls into host/agent capabilities behind user-revocable permissions.
- Consequence: "the reusable artifact is no longer a one-off chat transcript or static export, but an installed dual-surface package that humans operate visually and agents invoke programmatically across later sessions."
- Cost mapping: authoring, runtime maintenance, and marketplace review enter _B_c_ + _M_c_[upkeep]; the prompt footprint of registered skills and MCP tools enters per-request holding cost _h_c_ (distinct from OS process memory).
- Measurement boundary: "Installation and tool-call logs capture distribution reach and invocation frequency, not counterfactual per-task savings Δ_{c,i}, so we evaluate Mini App leverage structurally rather than claiming unmeasured Λ_c_ ratios."

## 5.2 Plugins, Marketplaces, and Context Holding Cost
**Covers:** Section 5.2

Each term of Eq. (8) maps to concrete harness machinery:

**Lowering build cost _B_c_ and sharing upkeep _M_c_[upkeep].**
Authors write against one declarative package contract checked by a deterministic validator before review; merging into the catalog branch distributes to every client at next sync. External contributions traverse the same contract through an intake pipeline — deterministic schema and hygiene checks, automated pre-review, and human merge-request review — while built-in creator skills let the agent scaffold plugins and Mini Apps itself, shifting part of _B_c_ from human attention to machine tokens. Example: when internal reviewers found conclusions hard to extract from two product-instrumentation analyses produced with the data-analytics plugin, updating the plugin's reporting skill once to place headline findings ahead of appendix queries and tables propagated that structure to all subsequent analyses without per-user retraining.

**Bounding context holding cost and raising discovery.**
On the token ledger of Eq. (8) — "keeping human authoring and revision minutes in their separate attention-layer ledger so units never mix" — cumulative token-layer upkeep is:

> _M_c_ = _M_c_[upkeep] + _α_c_ _h_c_ _N_P_ (15)

"If capability _c_ adds _h_c_ tokens to the request prefix across _N_P_ total requests from its holders — including the vast majority of turns that never invoke _c_" — billed at cached-input weight _α_c_ of Eq. (3) while cached. Warning: "Without harness bounds, a rich ecosystem defeats itself: a capability with large _h_c_ can burn more weighted tokens idling in prefixes than it saves on the occasions it runs."

Bounds (from Section 3): Tool Search (~285→~12 tokens/tool), skill budgeting (additional skills cost only their name), compaction-window freezing (mid-session install causes zero prefix-cache misses). Discovery (_n_c_ numerator): marketplace UI plus inline conversation search — the agent searches the official catalog when a task needs an uninstalled integration and offers a non-blocking setup card.

## 5.3 Break-even Reuse and Measurement Boundaries
**Covers:** Section 5.3 + Table 11

Combining Eqs. (8) and (15) on the token ledger (with _B_c_, _M_c_[upkeep], and Δ̄_c_ all in weighted tokens _τ_), net positive token leverage (Λ_c_ > 1) requires:

> _n_c_ Δ̄_c_ > _B_c_ + _M_c_[upkeep] + _α_c_ _h_c_ _N_P_ (16)

At sustained per-request reuse rate _r_c_ = _n_c_/_N_P_, each reuse absorbs _α_c_ _h_c_/_r_c_ in background holding tax, shifting the amortized task-cost asymptote of Eq. (8) from _c_0 − Δ̄_c_ to _c_0 − (Δ̄_c_ − _α_c_ _h_c_/_r_c_) and finite break-even to _n*_c_ = (_B_c_ + _M_c_[upkeep]) / (Δ̄_c_ − _α_c_ _h_c_/_r_c_). Because _B_c_ is paid once and _M_c_[upkeep] once per revision whereas _α_c_ _h_c_ _N_P_ grows with every request, breaking even at all requires:

> _r_c_ > _r*_c_ = _α_c_ _h_c_ / Δ̄_c_ (17)

Since _r*_c_ scales linearly with _h_c_, shrinking _h_c_ by factor _k_ (at unchanged Δ̄_c_) lowers the needed reuse frequency _k_-fold. Worked case: deferring MCP tool schemas from ~285 to ~12 tokens cuts _r*_c_ roughly **23-fold**: at _α_c_ = 0.2, a tool saving a hypothetical 1,000 weighted tokens per use "must be invoked in roughly 1 of 18 requests when declared inline, versus roughly 1 of 400 requests when deferred (modulo one search round trip in Δ̄_c_, Section 3.2)."

| Term | What the harness changes | Evidence in this report | Open measurement |
|---|---|---|---|
| _B_c_ | Declarative contract, validator, client-decoupled catalog publish, intake pipeline, creator skills | Official China and overseas catalogs populated without client releases | Authoring effort per capability |
| _M_c_[upkeep] | Single catalog merge updates all holders at next sync; multi-version plugin updates shared across all installations | Reporting-skill fix propagated to all subsequent analyses | Maintenance effort per revision |
| _α_c_ _h_c_ _N_P_ | Tool Search deferral; skill description budget; compaction-window freeze | ~285 → 12 tok/MCP tool (23× lower _r*_c_); marginal skill costs its name; zero miss on install; holding costs measured offline from request assembly | Active request volume _N_P_ per capability |
| _n_c_ | Marketplace search and inline conversation setup cards | Installation coverage records | Completed task-level reuse counts |
| Δ̄_c_ | — | — | Paired counterfactual token and attention savings |

Table 11 | How MiniMax Code acts on each term of Eq. (8). Holding costs are measured offline from request assembly; no capability's Λ_c_ is claimed.

Three reasons for refraining from empirical Λ_c_: (1) Δ̄_c_ is counterfactual — before/after comparisons on installers confound capability value with task selection, expertise, and concurrent model/harness updates, requiring paired fixed-margin with/without evaluations (Sections 2.4 and 4.2); (2) telemetry records installations (coverage) and raw invocations, not completed independent task reuses _n_c_; (3) human authoring minutes (_B_c_ on the attention ledger) are not instrumented per package.

## 5.4 Team and Product Case Studies
**Covers:** Section 5.4

"Two shipped artifacts illustrate how packaging acts on Eq. (8) across engineering habits and multimodal editing without claiming measured Λ_c_."

**MiniMax Code Stack: turning engineering habits into portable skills.** The MiniMax Code Stack packages team workflows — when to delegate to a subagent, how long to wait on background commands, when to compact context, how to audit agent-authored diffs — into contributor stacks with `SKILL.md` skills, plain-text checklists, and day-to-day `WORKFLOW.md` guides. Four stacks ship in the repository, including a 19-skill daily engineering stack, an evidence-backed merge-request review stack whose pass/fail verdict is enforced by a deterministic script tuned weekly on team MRs (in one MR it caught a batched update path that truncated a tool's input preview and prompted a regression test), a requirement-management stack, and an architecture-walkthrough slide skill; several skills operationalize Section 3 mechanisms (context-bill audits, prefix-cache inspection, compaction selection) alongside engineering-notes articles. Templates and CI runs of the official plugin validator bound _B_c_; version-gated marketplace updates share _M_c_ while costing one catalog line per skill until loaded; strict hygiene checks forbidding internal hostnames, codenames, metrics, or secrets let _n_c_ expand from one author to the team, external developers, and other `SKILL.md`-compatible agents.

**MiniMax Video: co-editing a persistent project surface.** MiniMax Video illustrates how a Mini App changes human–agent rework by preserving an editable multi-track timeline across turns:

![Shared work surface in MiniMax Video](images/source-p33-1.png)

Figure 23 | Shared work surface in MiniMax Video: the graphical editor and the agent's tools operate on the same persistent timeline, and both inspect previews before export.

Unlike an exported MP4 where lettering is baked into pixels, motion-graphic title cards retain wording, typography, and color as object-level properties the person can tweak directly during playback (with undo) and the agent can read, batch-update via `edit_item`, and preview frame by frame before approval.

Figure 24 contrasts revising a six-title sequence in chat-only export mode versus the shared project surface:

![Chat-only export review](images/source-p33-2.png)

(a) Review an export in chat — even a minor wording and pacing tweak on the opening card must be translated into natural-language coordinates, executed by the agent on a fresh turn, and re-inspected in a re-exported file before style propagation is verified.

![Shared-project co-editing](images/source-p33-3.png)

(b) Edit the shared project — the person adjusts the opening card directly during playback without an agent round trip, then asks the agent to propagate matching typography and color across the remaining five cards in one reviewable draft (schematic; block widths are not measured durations).

Cost mapping: "the packaged Video editor is the capability _c_ and the saved timeline is the task artifact: reopening yesterday's timeline to finish the same assignment counts as a single task, whereas producing a new cut for a separate assignment increments _n_c_ by one even when starting from an existing template." Packaging and maintaining the editor enter _B_c_ + _M_c_, "while quantifying net token and attention savings Δ̄_c_ requires paired multi-task timing at matched output quality."
