> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: MiniMax Code: Harness Engineering for Agent Efficiency
## Claims vs. evidence
- Central harness-governs-cost claim: same M4 checkpoint across 8 harnesses on 230 tasks,
  top-six scores span only 1.31 pts (56.87–58.18%) while per-task candidate tokens vary ~3x (17.35M–48.23M).
  MiniMax Code at 57.59% stands on the Pareto frontier with 57.1% fewer raw tokens
  and 55.1% lower weighted cost than Claude Code.
  Evidence is strong: frozen verifiers, shared M4 gateway accounting,
  and 10k paired task-cluster bootstraps spanning zero against every top-tier peer.
- Tool Search claim: G_tok 1.87 on M4 with 162 tools, input 1,016k→545k per session
  and −43.8% estimated cost at +4.5 pts (88.5%→93.0%).
  Evidence is strong: pre-specified −5 pt margin, five epochs, 2,439 sessions,
  plus catalog ablation (G_tok 1.14) and threshold-suite replication (G_tok 1.70).
- Window-freezing claim: 0%→100% byte-identical prefixes after tool changes,
  −95.9% uncached input.
  Evidence is strong: 54 paired replay sessions, model-independent,
  replicated on M3.1-Flash (−94.7%) and DeepSeek-V4.1-Flash-1017 (−95.9%).
- PTC claim: −23% coding / −44% GDPval tokens per run, −28%/−36% requests.
  Evidence is mixed: coding +2.0 pts has no pre-registered margin;
  GDPval −1.7 pts [−4.6,+0.7] explicitly fails the Table 2 gate,
  honestly reported as a cost-saving quality trade-off rather than a valid optimization.
- Browser/computer perception claim: WebArena hard 81.0%→82.9% at −40% tokens and −45% requests;
  OSWorld 2.1 62.8→69.2 at −51% tokens and −45% requests.
  Evidence is strong end-to-end plus frozen-build 2x2 ablations isolating request-count
  versus per-request-size levers, with held-out template splits retaining savings.
- Bunny attention claim: 0.35x/0.80x/0.60x at K=3 and 0.32x/0.67x/0.51x at K=5,
  zero sign reversals across all 45 reading/writing/switch rate settings.
  Evidence is moderate: directionally robust but single run per condition on 24 tasks,
  converted-text proxy instead of human timing, no pre-registered margin.
- M4+Flash pairing claim: 0.23x–0.28x (DeepSeek workers) and 0.37x–0.45x (M3.1-Flash workers)
  of all-M4 API cost at coordinator rubric ~73 with Q 0.676–0.689 vs. 0.700.
  Evidence is moderate: 111 tasks x4 rounds with explicit rate cards and CNY totals,
  but quality gaps are point estimates without equivalence, and DeepSeek+DeepSeek Q is non-harmonized.
- Leverage 23-fold claim: deferral 285→12 tokens/tool cuts break-even reuse rate ~23x
  (from ~1/18 to ~1/400 requests at 1,000-token saving).
  Evidence is structural, not empirical: derived from Eq. 17 plus offline assembly counts;
  no Lambda_c is claimed, for stated reasons (counterfactual savings, coverage-only telemetry).
## Genuinely new vs. repackaged
- New: unified ratio-of-totals formalism (W/C where failing cheaply never wins)
  with a pre-specified non-inferiority gate shared across token, attention, and leverage ledgers.
- New: cross-layer propagation equations (E = gamma eta_tok rho_task; freed minutes fund B_c+M_c),
  making token, attention, and reuse gains commensurable under one quality gate.
- New: compaction-window freezing as a prefix-cache invariant —
  mutable fields never precede immutable prefix blocks, mid-window changes as trailing notices —
  with quantified miss cost (~120k weighted tokens on 150k history) and zero-miss replay.
- New: holding-cost pricing of installed capabilities (M_c = M_upkeep + alpha_c h_c N_P,
  Eqs. 15–17), proving a rich ecosystem taxes itself unless h_c is bounded.
- Repackaged with better measurement: Tool Search is BM25-over-schemas plus Anthropic-style deferred tools;
  PTC is Cloudflare Code Mode / executable-code-actions batching with standard validation gates.
- Repackaged memory: coordinator-worker compaction with on-demand retrieval restates MemGPT/paged memory;
  compact browser/computer observations extend AgentOccam-style compact action spaces.
- Repackaged system move: Bunny parallels DeepSeek Harness Super-agent (persistent router + isolated workers);
  the contribution is attention decomposition (E = gamma Y), the 45-point sensitivity protocol,
  and role-asymmetry costing (90% worker volume vs. 10% coordinator judgment).
- Repackaged distribution: Mini Apps, plugins, and marketplaces restate Cordis composability
  and skill-accumulation literature; novelty is structural (declarative contract, validator,
  catalog-merge upkeep sharing, creator skills), not a measured reuse effect.
## Weaknesses and blind spots
- Attention is simulated, not timed: minutes are converted boundary text
  at assumed 200–500 tok/min reading, 20–60 tok/min composing, 0–60 s resumption.
  No human-subject validation exists, and no paired test shows shorter reports are equally complete.
- Small-N attention benchmark: 16 conditions x 24 tasks with a single run per condition
  and a simulated user; the G6 GDPval dip to 0.7804 at K=3 is waved away as small-sample variance
  without paired intervals — leniency the paper denies PTC on GDPval.
- Vendor-model lock-in: all headline numbers use an internal M4 checkpoint nobody else can run.
  Transfer is shown only to M3.1-Flash and one external Flash family,
  and argument-repair absorption (7x fix on old Flash, floor ~0.4% on new models)
  suggests some gains are scaffolding for weak models.
- Cost-metric fragility: 94.5–97.7% of candidate tokens are cache reads,
  so headline ratios hinge on alpha_c = 0.2 and list-price schedules without MPlan discounts.
  Absolute costs stay extreme: OSWorld 31.45M tokens/run optimized,
  79-task suite 23.72M raw/run with spreadsheets driving 71.6% of weighted cost.
- Leverage gap: no Lambda_c measured, no per-package authoring minutes instrumented,
  installations conflated with independent reuses; Mini App/Video cases are schematics,
  not timed multi-task savings at matched output quality.
- Comparison snapshot risk: pinned versions (Claude Code 2.1.280, Codex 0.153.4, omp 18.2.7) will drift;
  pi uses 16% fewer tokens but trails 3.4 pts, so the claim is narrow —
  no harness scores higher on fewer tokens — not dominance.
  Role-routed totals omit non-M4 calls, leaving cross-harness accounting incompletely harmonized.
## Applicability
- Portable token patterns: defer extension schemas behind BM25 search past count/token thresholds;
  freeze declarations and skill catalogs per compaction window;
  batch reads/writes into sandboxed programs; emit one-line observations and semantic diffs.
- Portable process patterns: two-speed evaluation (cheap TUI diagnostic slice, then frozen-verifier
  full plus held-out suites); report ratio-of-totals with paired bootstrap CIs and pre-registered epsilon;
  calibrate verifiers by archive replay (their 1,687-trajectory replay changed two verdicts).
- Conditionally portable coordination: a single-threaded coordinator with constraint ledger,
  selective interruption, and turn-boundary batching pays off at K>=3 and scales nearly flat to K=5;
  at K=1 it is pure overhead — do not add a coordinator to single-task flows.
- **Relevance to my work**
  - AI/ML engineering: adopt the efficiency-gate discipline for every prompt/tooling change
    (delta-Q CI, delta-tau CI, retries, tokens per accepted task); replicate WA60-style frozen-build
    factorials before changing observation formats.
  - Agentic systems: implement Tool Search plus window freezing plus PTC batching first
    (largest and most transferable G_tok); use strong-coordinator plus cheap-worker fan-out only
    for delegable work, and keep tightly-coupled single-thread work on one strong model.
  - Elisity data platform: treat connector/tool sprawl as holding tax — every always-inline schema
    bills every unrelated request; package repeated data-QA, review, and doc-generation flows
    as versioned skills, and instrument true independent reuses plus authoring minutes,
    not installs or raw invocations.
## What this changes
- Moves the optimization target from model capability to harness cost once tasks are solvable:
  the 2–3x harness spread dwarfs typical prompt tweaks, so Eq. 5 anatomy (D_j, N, g, kappa)
  becomes the profiling tool.
- Makes "cheaper" falsifiable: without a pre-registered margin and a lower CI bound above Q0 − epsilon,
  savings are trade-offs, not optimizations — the PTC-on-GDPval ruling is the template to copy.
- Reframes multi-agent economics as role asymmetry: optimize the 90% worker volume for price
  and the 10% coordinator for judgment; reversing the roles (+8% cost, Q 0.654) is the anti-pattern.
- Reframes reuse economics as holding-cost management: capabilities must earn their prefix residence
  every few hundred requests; deferral plus budgeting is what lets a plugin ecosystem compound
  instead of taxing itself.
## Verdict
- Token-layer mechanisms are the strongest vendor-neutral result in recent harness literature:
  pre-registered, replicated across three model lines, ablated to mechanism, and open-sourced (MIT).
- Attention and leverage layers are valuable protocols and cost models, not yet validated savings:
  treat Bunny ratios as directional and Lambda_c as a design inequality
  until human-timed, paired-margin studies exist.
- For teams running multi-tool, multi-session agents today, piloting deferral plus freezing
  plus program batching plus observation compaction has positive expected value,
  while full Bunny adoption should wait for a local replication.
- **trial**
