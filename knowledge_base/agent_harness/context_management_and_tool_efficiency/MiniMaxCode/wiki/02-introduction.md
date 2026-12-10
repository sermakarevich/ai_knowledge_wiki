> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction
**In one sentence:** The chunk argues harnesses should be judged on efficiency rather than capability, because the same M4 checkpoint scores within 1.31 points across harnesses while token cost varies up to 2.8×, so MiniMax Code optimizes accepted work per scarce resource under a quality gate across token, attention, and leverage layers.
## Key points
- Same M4 checkpoint in eight harnesses over 230 tasks: top six finish within 1.31 percentage points (56.87%–58.18%) while spending up to 2.3× as many tokens (20.68M vs. 48.23M per task; 2.8× across all eight; Section 6.5).
- Thesis stated verbatim: “Model training sets capability—whether an agent can finish a job—whereas harness engineering governs agent efficiency: what each accepted job costs.”
- Efficiency is defined as delivered accepted work divided by consumed scarce resource under a non-inferiority quality gate, split into Token Efficiency (machine tokens), Attention Efficiency (human attention), and Leverage Efficiency (reusable capability).
- Token/turn cost is concrete: a successful task can take a hundred requests re-reading growing context, and 162 connected MCP tools occupy about 46k tokens per request before any work starts (Sections 3.2).
- Human attention is the binding resource: Becker et al. (2025) found early-2025 AI tools increased completion time by 19% even though participants believed AI had sped them up; OpenAI’s Lopopolo (2026) likewise names human time and attention as binding.
- Role asymmetry motivates model pairing: delegated workers consume roughly 90% of tokens while the coordinator consumes roughly 10% yet governs constraint preservation and acceptance, so M4 coordinator + M3.1-Flash or DeepSeek-V4.1-Flash-1017 workers is tested against M4-only setups.
- System-wide gate cited on Figure 3: 57.1% raw tokens vs. Claude Code on M4 (230 tasks, −0.59 pt; Section 6.5); terminal client, headless CLI, and in-process runtime are open-sourced under MIT at `https://github.com/MiniMax-AI/minimax-code`.
---
## Harness-efficiency thesis
**Covers:** Section 1, opening (p. 3)

Agent harnesses are “often treated as thin wrappers around a frontier model—craftwork assembled by intuition while real science happens in model training.” The chunk rejects this, citing the eight-harness / 230-task run on the same M4 checkpoint: near-identical quality among the top six (56.87%–58.18%) with up to 2.3× token spend per task (20.68M vs. 48.23M) and 2.8× across all eight.

> “Moreover, people—not machines—pay the final bill: an agent that trims machine tokens while leaving a developer exhausted from babysitting windows and repeating instructions has merely shifted compute spend into a human attention tax.”

The studied system is therefore the model-and-harness pair optimizing “_delivered accepted work divided by consumed scarce resource_ under a non-inferiority quality gate across three human-centered layers (Figure 1): _Token Efficiency_ for machine tokens, _Attention Efficiency_ for human attention, and _Leverage Efficiency_ for reusable capability.”

## 1.1 Why efficiency, not capability
**Covers:** Section 1.1 (pp. 3–4)

For the past two years benchmarks “primarily rewarded capability ceilings,” and on suites tracked by Kwa et al. (2025) “the task horizon that frontier agents complete at 50% reliability has doubled roughly every seven months since 2019.” The chunk argues capability parity on everyday work exposes cost variance, moving the bottleneck from “_whether_ frontier intelligence can finish a job to _whether each accepted task is economical enough—in compute, human supervision, and team reuse—to run across a working day_.”

Building and daily-using MiniMax Code surfaces cost in three forms:

- **Expensive in tokens and turns:** “A successful task can still take a hundred requests, each re-reading a growing context. Tool definitions alone can dominate early turns: 162 connected MCP tools occupy about 46k tokens per request before any work starts (Section 3.2).”
- **Tiring:** “An agent can finish the job while a person restates constraints, checks progress, and relays context across sessions.”
- **Repetitive:** “A good workflow stays trapped inside one session; the next teammate or repository starts over.”

Following Schwartz et al. (2020), cost is treated “alongside quality as a first-class result, extending the denominator beyond machine compute to human attention and reusable capability, and evaluating the full system—a single model or role-assigned model pair inside a harness—against a verifier.”

## Three contributions
**Covers:** Section 1, contributions list (p. 4)

The report makes three contributions, “with deliberately uneven empirical maturity across layers”:

| # | Contribution | Sections |
|---|---|---|
| 1 | **A unified efficiency model (Section 2):** value over resource as a ratio of suite totals, per-layer denominators (including multi-model price-weighted cost), cross-layer propagation equations, and a pre-specified non-inferiority quality gate | Section 2 |
| 2 | **Controlled token-layer and cross-harness evidence (Sections 3 and 6):** mechanisms targeting each term of the repeated context bill—Tool Search, programmatic tool calling (PTC), prefix-cache-friendly windows, compaction and memory, and compact browser- and computer-use perception—evaluated on an M4 checkpoint and across Flash-tier models (M3.1-Flash and DeepSeek-V4.1-Flash-1017), alongside an eight-harness comparison on 230 tasks | Sections 3, 6 |
| 3 | **Attention and leverage protocols, plus cost-efficient model pairing (Sections 4 and 5):** an attention conversion protocol and eight-group evaluation across concurrency caps (_K_ ∈ {3, 5}) and a 45-setting sensitivity grid; a 111-task coordinator–worker study showing that pairing an M4 coordinator with M3.1-Flash or DeepSeek-V4.1-Flash-1017 workers cuts price-weighted cost by 55%–77% vs. M4 High + M4 Medium under the API pricing scenario while retaining high coordinator rubric scores; and a break-even reuse account for skills, plugins, and Mini Apps | Sections 4, 5 |

To support inspection and reproduction, “the standalone terminal client, headless CLI, and in-process runtime of MiniMax Code are open-sourced under the MIT license at `https://github.com/MiniMax-AI/minimax-code`.”

## Table 1 — Three scarce resources
**Covers:** Section 1, Table 1 (p. 4)

| Layer | Scarce resource (who pays) | Typical waste | Metric & denominator (Section 2) |
|---|---|---|---|
| Token Efficiency | Machine tokens (the machine) | Unused tool definitions; full tool outputs pasted back; prefix mutations that miss cache | _η_tok_ = _W_ / _τ_, Eq. (3); _η_cost_ = _W_ / _C_cost_, Eq. (4) |
| Attention Efficiency | Human attention (the individual) | Restating constraints; relaying between sessions; polling progress; avoidable rework | _E_ = _W_ / _A_, attention _A_ minutes, Eq. (6) |
| Leverage Efficiency | Reusable capability (the team) | Know-how stays in one session; large context holding cost per installed tool | Λ_c = Σ Δ / (_B_ + _M_), build & upkeep _B_ + _M_, Eq. (8) |

Table caption as given: “The three scarce resources and efficiency layers. Token and attention efficiencies divide accepted work _W_ (Section 2.1) by current resource spend; leverage Λ_c measures dimensionless savings per unit of capability cost, lowering future task denominators (Section 2.3) under the same quality gate (Section 2.4).”

## 1.2 Three scarce resources
**Covers:** Section 1.2 (p. 5)

“Table 1 and Figure 2 contrast the three resources. Machine tokens are billed on every request, so static prefixes and accumulated tool outputs are paid repeatedly. Human attention cannot be parallelized across concurrent sessions without switching overhead (recap) and repeated steering. Reusable capabilities—skills, plugins, and Mini Apps—require up-front attention to build and add per-request holding cost unless the harness bounds their context footprint. The order token → attention → leverage runs from the most frequent machine cost to team-level compounding, matching how gains propagate (Section 2.3).”

![Where an agent workflow spends each resource — schematic, not measured](images/source-p5-1.png)

Figure 2 caption as given: “Where an agent workflow spends each resource (schematic; heights and lengths are not measurements). Every request re-reads its context, human attention handles sessions one at a time, and a reusable capability is built once to lower the cost of later tasks.” Only the first Figure 2 panel file referenced by the chunk is embedded; the remaining Figure 2 panel files carry no additional caption information in the chunk text.

## 1.3 Harness and model, tuned together
**Covers:** Section 1.3 (pp. 5–6)

“This report is written from the harness side. In MiniMax Code, the open-source terminal interface and turn loop (first-party code under the MIT license, retaining upstream notices) build on MIT-licensed `pi` (`pi-mono`) (Zechner, 2026) and Apache-2.0 `sandbox-runtime` (Anthropic, 2026b), with context, tool-discovery, programmatic-calling, perception, coordination, and capability layers built on top (Figure 3).”

Efficiency is treated “as a property of the pair (**m**, _h_)—model policy **m** and harness _h_—under four working rules: (1) validate every change against the quality gate of Section 2.4; (2) recalibrate harness thresholds when models change; (3) test whether harness gains transfer across model generations (M3.1-Flash to M4) and external Flash families (DeepSeek-V4.1-Flash-1017, Section 6.4); and (4) exploit role asymmetry—delegated workers consume roughly 90% of tokens while the coordinator consumes roughly 10% yet governs constraint preservation and acceptance—by pairing an M4 coordinator with Flash-tier workers on routine and delegated work while keeping M4 solo for complex single-session tasks (Section 4.4).” Interface choices alter what the same model achieves (Yang et al., 2024).

The same discipline is applied to harness development: “iterating rapidly with lightweight terminal builds on small human-reviewed diagnostic slices before validating suite-wide quality and cost gains on full and held-out benchmarks (Section 6.1).” Closing scope note: “We do not describe model training; all claims concern how the harness behaves with a given model checkpoint.”

![Whole-system architecture of MiniMax Code ordered along the three efficiency layers](images/source-p6-1.png)

Figure 3 caption as given: “Whole-system architecture of MiniMax Code ordered along the three efficiency layers (Token → Attention → Leverage). Inside each session, five mechanisms bound token and observation costs; across sessions, an M4 coordinator (∼10% of delegated tokens) manages one human thread and external state, pairing with Flash workers on routine work while keeping M4 solo for tightly coupled tasks; across tasks, packaged capabilities compound savings under a system-wide quality gate.” Figure labels transcribed from the chunk: **Open-Source Runtime (`@minimax/code` 0.8.0)** — “`pi` turn loop (MIT), `sandbox-runtime` (Apache-2.0), and host permission gate”; **System-Wide Quality Gate (_Q_ ≥ _Q_0 − _ε_, Section 2.4)** — “**57.1%** raw tokens vs. Claude Code on M4 (230 tasks, −0.59 pt; Section 6.5).”
