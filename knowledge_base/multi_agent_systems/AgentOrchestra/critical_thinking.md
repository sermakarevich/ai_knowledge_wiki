> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: AgentOrchestra: Orchestrating Multi-Agent Intelligence with the Tool-Environment-Agent(TEA) Protocol

## Claims vs. evidence
- Claim: TEA fixes three protocol gaps (fragmented lifecycle/context, no self-evolution, non-first-class environments) vs A2A/MCP. Evidence: moderate — Table 1/6 feature matrix is definitional (✓/▲/×), not a measured interop test.
- Claim: 89.04% GAIA Test avg (L2 85.53%, L3 81.63%) and 93.33% GAIA Validation (96.23/93.02/88.46). Evidence: strong within-chunk — exact tables beat Vanilla 89.70% and agent-2030/Alita 87.27%, with hardest-level gains.
- Claim: self-evolution helps (+4.05% GAIA Val, +7.97% HLE to 59.6, consistent GPQA/AIME gains across 5 backbones). Evidence: moderate — Vanilla-vs-Evolved deltas are reported, but single pass@1 numbers with no variance, seeds, or significance tests.
- Claim: staged sub-agents compose monotonically (36.54 → 57.14 → 72.76 → 79.07 → 89.04; Tool Generator +12.61%, L3 61.22 → 81.63). Evidence: strong as ablation, but cumulative order is fixed; no leave-one-out or order-swap.
- Claim: O(log n) TEA routing vs O(n²) A2A vs O(n) MCP. Evidence: weak — analytic assertion from tree indexing, no latency-vs-n measurement.
- Claim: 50+ generated tools at 30% reuse amortize evolution cost. Evidence: weak — reuse is counted, not costed; absolute cost is high (30s/5k simple, 3min/25k medium, 10min/100k complex).
- Claim: HLE leadership among open systems (59.6 vs Kimi K2.6 54.0, GPT-5.4 Pro 58.7). Evidence: moderate — tabled, but Claude Mythos Preview leads at 64.7, so the claim is scoped, not general SOTA.
- Claim: traces prove cross-modal coordination (quicksort inference → 47, turtle-soup → Soups and Stews, EPISODE SELECT → 4). Evidence: weak — hand-picked Level 1–3 vignettes with early-termination narration, no failure traces or sampling method.
- Note: Test avg (89.04%) trails Validation avg (93.33%), and Validation L1 hits 96.23–98.92% in places — consistent with benchmark maturity/contamination risk rather than proof of it.

## Genuinely new vs. repackaged
- Genuinely new: TEA as a single versioned lifecycle over tools, environments, and agents (TCP/ECP/ACP + managers, tracer, semantic versioning with rollback) formalized as `TEA = ⟨TCP, ECP, ACP, M, PTEA⟩`.
- Genuinely new: six typed role transformations (A2T/T2A/E2T/T2E/A2E/E2A) as a design vocabulary; E2T (browser actions → toolkit) and A2T (researcher → search tool) are exercised, the rest are taxonomy.
- Genuinely new: protocol-level coupling of textgrad/self-reflection evolution to version lineage, so prompts, code, and solutions are evolvable assets rather than external edits.
- Repackaged: hierarchical planner + five specialists (researcher, browser-use, analyzer, tool generator, reporter) with ReAct thinking-then-action, session memory, and per-call isolation is standard orchestrator practice.
- Repackaged: multi-engine search (Baidu/Bing/Brave/DDG/Firecrawl/Google), `browser_use` + ChatOpenAI DOM/pixel control, FAISS semantic tool retrieval, and Reporter dedup/citation pipeline reuse known components.
- Repackaged: internalizable-vs-non-internalizable tool essay (VLA, CFG function calling, memory-as-transitional) is framing, not a tested hypothesis.
- Genuinely new (narrow): tree-structured tool delegation (category → toolkit → primitive) with embedding retrieval plus hierarchical routing to bound planner context.
- Repackaged: session-based memory with summarization/insight extraction and JSON-persisted tracing mirror existing agent-memory and observability practice.
- Repackaged: plan-then-execute with replanning on error and early delivery on success is standard adaptive orchestration, not TEA-specific.

## Weaknesses and blind spots
- No protocol ablation: ablations add agents, never disable TCP/ECP/ACP, versioning, tracer, or transformations, so TEA's marginal value over plain orchestration is unisolated.
- Central-planner fragility unaddressed: single orchestrator with m=50 steps, sequential sub-agent calls, and admitted latency/switching overhead; no bottleneck, failure-cascade, or retry-storm analysis.
- Inconsistent evolution signal: Validation L3 is flat (88.46 → 88.46, +0.00) while Test L3 jumps with the Tool Generator; largest gains concentrate on weaker backbones (gpt-4.1 +71% AIME24, gpt-4o doubling AIME25), suggesting scaffolding compensates for weak models.
- Vision and grounding limits persist: authors admit weakness on fine-grained visual localization; traces show gpt-4.1 browser miscounting E's in "EPISODE SELECT" (6 vs 4) and C++ reasoning by structural inference without a runtime.
- Reproducibility risk: results hinge on closed/future-dated backbones (gemini-3-flash-preview, gpt-4.1, computer-use-preview) and large step budgets; no seeds, confidence intervals, cost-controlled baselines, or rollback-frequency data.
- Governance gap: versioning/tracing/audit are claimed for safety, but there is no adversarial, permission-escalation, or cross-environment contamination evaluation despite pixel-level control and auto-generated code.
- Transformation coverage gap: only A2T/E2T/T2A appear in real trajectories; T2E/A2E/E2A rest on toy mappings (dev toolkit, market agent, dungeon opponent) with no compositionality or closure test of PTEA.
- Comparison asymmetry: Table 6 scores A2A/MCP as × on lifecycle/versioning/tracing by definition of their specs, ignoring that real deployments add these outside the protocol — the same layer TEA formalizes.
- Missing error budget: no breakdown of where the remaining ~11% GAIA Test / ~40% HLE failures come from (retrieval miss vs browser slip vs reasoning error vs tool-generation miss).
- Prompt opacity: specialized-agent and self-evolution prompts are deferred to supplementary code, so the ReAct template shown cannot be audited for how much of the gain is promptcraft.
- Concurrency claims untested: coroutine parallelism and file-locked JSON persistence are asserted, yet browser isolation and multi-agent race behavior have no stress numbers.

## Applicability
- Directly reusable: five-stage tool lifecycle (analyze → retrieve → create → evaluate → register), Tool base-class contract checks, Reporter citation dedup, per-call-id isolation for browser/computer use, and tracer record schema.
- Conditionally reusable: hierarchical delegation with localized tool ownership for long-horizon tasks; ECP-style state preservation across browser↔local transitions; analyzer early-exit via file-summary check.
- Not directly transferable: full TEA stack, six-transformation generality (A2E/E2A market/dungeon cases are illustrative), and O(log n) routing without an n-scaled benchmark.
- **Relevance to my work**
  - AI/ML engineering: adopt versioned prompt/tool registries, contract generation, and TextGrad-plus-self-reflection loops on the analyzer path; track reuse rate and rollback rate as KPIs.
  - Agentic systems: pilot planner-plus-specialists with bounded step budgets and early termination; add tool-generator only after retrieval+interaction+analysis baselines exist, per the ablation ordering.
  - Elisity data platform: map E2T/T2E to governed connectors (SQL, file, browser, code exec) with typed pre/postconditions and audit traces; treat agent-as-tool wrapping for expensive research flows behind cost/latency gates.
  - Elisity guardrails: require every generated tool to pass contract checks plus a sandboxed eval before registration; log version lineage so a bad evolution can be rolled back per dataset.
- Do not copy: dual-mode pixel-level browser control and GIF-trace debugging without a red-team pass; open-ended code synthesis without execution sandboxing.

## What this changes
- Shifts the unit of agent engineering from prompts and glue code to versioned, traceable components with lineage and rollback — a practical step toward auditable long-horizon systems.
- Reframes environment handling as first-class context management rather than ad-hoc sandboxes, which explains the reported cross-environment robustness on GAIA/HLE.
- Makes on-demand tool synthesis a late-stage multiplier, not a starting point: biggest gains arrive after planning, retrieval, interaction, and analysis are solid.
- Does not change the cost equation: 25–100k tokens and multi-minute runs for hard tasks mean this pattern fits high-value deep tasks, not interactive or high-throughput serving without distillation.
- Elevates the Reporter/error-correction pattern: analyzer-over-browser verification (the 6 → 4 correction) shows a cheap second-pass verifier is worth more than a stronger single browser step.
- Narrows the protocol debate: the honest contribution is lifecycle + versioning + tracing as infrastructure, not the six-transformation ontology, which remains mostly illustrative.

## Verdict
- Strong system result, overstated protocol result: AgentOrchestra's GAIA/HLE numbers and ordered ablations are credible directionally, but TEA's generality, scalability, and safety claims lack isolating experiments.
- The durable takeaways are the lifecycle/version/tracer pattern and the tool-generator-after-baselines sequencing, both portable without adopting TEA wholesale.
- For our stack, the next step is a scoped pilot with cost and rollback instrumentation, not a rewrite around ACP/ECP/TCP.
- Pilot exit criteria: reproduced Vanilla→Evolved delta on our tasks, measured reuse rate above 30%, rollback events handled cleanly, and p95 cost within budget.
- Call: **trial**
