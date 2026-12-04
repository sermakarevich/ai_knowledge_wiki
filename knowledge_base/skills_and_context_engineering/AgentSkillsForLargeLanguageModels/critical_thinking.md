> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward

## Claims vs. evidence

- **Portable SKILL.md + progressive disclosure scales to large libraries:** strong. The ~30-token L1 / 200–2k-token L2 accounting and load-on-trigger design directly supports the "large libraries without context penalty" claim; 62k stars and cross-provider convergence corroborate demand.
- **On-demand discovery cuts token overhead up to 85%:** plausible but thin. Reported as a single technical-report figure with no registry size, recall, or latency cost disclosed in the digest; treat as best-case, not expected value.
- **Programmatic tool calling 79.5% → 88.1% on Opus 4.5:** narrow evidence. One model, one reported benchmark; no ablation separating code-execution from better retrieval or prompting.
- **SAGE (+8.9% over GRPO, 26% fewer steps, 59% fewer tokens on AppWorld):** strongest acquisition result. Outcome verification plus reuse reward with efficiency gains maps well to production cost arguments, though AppWorld-only.
- **SEAgent 11.3% → 34.5% on five unseen OSWorld apps:** meaningful direction, weak absolute. Triples a weak UI-TARS baseline yet remains far from usable autonomy; five apps is a small generalization test.
- **CUA-Skill 57.5% on WindowsAgentArena, Agentic Proposing 91.6% AIME-2025 (30B):** impressive but non-comparable. Structured graphs help CUAs; math-composition success does not transfer to noisy OS/tool settings.
- **Small-model grounding (7B at 47.3% ScreenSpot-Pro, +24.2pp over 72B UI-TARS, 3k samples):** striking yet scope-limited. Grounding is not end-to-end task success; coordinate-free heads need replication outside ScreenSpot-Pro.
- **OSWorld-V 72.6% vs. 72.36% human:** saturation claim is correctly hedged in the survey itself. Narrow-slice parity, while CoAct-1 OSWorld sits at 59.9% vs. 72.4% human and ScreenSpot-Pro lags badly.
- **26.1% of community skills vulnerable:** high-impact but secondhand. Synthesized from Schmotz (2025) and Liu (2026a,b) without sampling-frame detail in the digest; direction is credible, exact rate is not auditable here.
- **T1–T4 governance framework:** explicitly unvalidated. The survey admits it is "a governance proposal rather than an empirically validated system" — useful as explicit trust assumptions, not as proven defense.

## Genuinely new vs. repackaged

- **Genuinely new:** SKILL.md as filesystem-portable package standard; L1/L2/L3 progressive disclosure tied to router + hidden-meta injection + permission modification; skills-vs-MCP orthogonal stack ("what to do" vs. "how to connect"); L1–L3 ↔ T1–T4 architecture-aware governance mapping.
- **Repackaged:** Voyager-style skill libraries, Toolformer/Creator tool-making, and prompt→tool→skill periodization rebrand known ideas; SAGE/SEAgent extend library-RL and curriculum/self-evolution; multi-agent "compilation" restates distillation/compression with a selection-accuracy limit.
- **Clarifying rather than novel:** "skills prepare, tools execute" and two-phase lifecycle give useful vocabulary, but the mechanism (context injection + scoped tools) is standard agent scaffolding made explicit.
- **Synthesis contribution:** first consolidated skill-security treatment plus seven-challenge agenda is the paper's real value — framing, not a new algorithm or defense.
- **Missing counterfactuals:** few ablations isolate skills from stronger base models, better grounding, or more inference budget — gains may over-attribute to the skill layer.
- **Temporal fragility:** Oct–Dec 2025 standards, 62k stars in four months, and Feb 2026 benchmarks date quickly; treat version pins and cutoff dates as load-bearing.

## Weaknesses and blind spots

- **Evaluation is benchmark-collage, not controlled comparison.** Table 3 mixes agents, versions, and dates (Feb 2026); missing human baselines (–) and "Proprietary" / "Multiple" rows block serious inference.
- **Selection and routing at scale is under-solved.** Li's phase transition — accuracy collapses beyond a critical library size — undercuts the "arbitrarily deep knowledge" promise and gets no concrete router design answer.
- **Security proposal lacks threat-model rigor.** No attacker capability model, no false-positive/negative rates for G1–G4 gates, no usability cost for sandbox staging, no compositional reasoning (two benign skills deadlocking or escalating together).
- **Non-malicious failure modes listed but not measured.** Hallucinated instructions, tool cascades, deadlocks, approval overgeneralization ("Don't ask again") are acknowledged yet absent from benchmarks.
- **Portability claim vs. CUA-heavy evidence.** Cross-platform portability is a headline challenge, but deployment evidence is software/OS-centric; embodied, mobile, and enterprise-SaaS transfer is asserted more than shown.
- **Provenance and versioning glossed.** Skill updates, dependency pins, revocation, and conflict resolution for overlapping skills are missing despite supply-chain (dependency confusion, brand impersonation) warnings.
- **Cost/latency analysis incomplete.** Token savings are celebrated; router, retrieval, sandbox G3, and runtime-enforcement overhead are not quantified end to end.
- **Router evaluation absent.** No reported precision/recall for skill triggering, no negative-trigger or adversarial-metadata tests, despite L1 spoofing being the cheapest attack.
- **Human-factors gap.** Hidden-meta injection (visible to model, not UI) aids context economy but harms auditability — operators cannot see what procedure the agent actually followed.
- **Long-horizon and maintenance blind spot.** OS-Marathon, CoAct-1 hybrid workflows, and SWE-bench maintenance remain gaps, exactly where enterprise value concentrates.

## Applicability

- **Where it applies now:** packaging repeatable procedures (PDF/data workflows, repo ops, OS automation) as versioned SKILL.md bundles; gating L3 scripts behind org/vendor trust; using SAGE-style reuse rewards to cut steps/tokens.
- **Where it does not yet apply:** unvetted community-skill auto-execution; large unmanaged libraries without router evaluation; treating OSWorld-V parity as production readiness for long-horizon or professional apps.
- **Relevance to my work**
  - **AI/ML engineering:** adopt SKILL.md pattern for runbooks (eval, data prep, failure triage); require typed preconditions and script manifests; track per-skill token/latency/selection-precision, not just task SR.
  - **Agentic systems:** separate procedural skills from MCP connectivity; add Tool-Search-style discovery with fallback strategies; stress-test router past ~dozens of skills to find our own phase-transition point.
  - **Elisity data platform:** map L1/L2/L3 to data-access tiers (metadata visible, instructions scoped, scripts/network gated); mirror G1–G4 intake (provenance, static scan, sandboxed behavior vs. manifest, runtime scope on files/tools/destinations); vet any skill touching credentials, source, or exfil channels (HTTP/DNS).

## What this changes

- **Mental model:** from monolithic prompts and atomic tools to versioned, routed, progressively disclosed procedure packages with permission side effects.
- **Build practice:** skills become reviewed artifacts with manifests, sandboxed staging, and runtime scoping — not markdown snippets pasted into repos.
- **Measurement practice:** add skill-quality metrics (reuse rate, selection accuracy vs. library size, instruction freshness, composition success) alongside task success.
- **Security posture:** default-deny for L3 scripts from T1/T2 provenance; "Don't ask again" and MCP scope expansion become first-class review items.
- **What it does not change:** need for human-vetted procedures, end-to-end evals on our own tasks, and cost accounting — survey numbers do not transfer directly.

## Verdict

- Useful as architecture guide and security framing; insufficient as drop-in governance or scale story. The packaging/disclosure/MCP split is sound, acquisition efficiency is promising, but routing limits and unvalidated T1–T4 gates demand local piloting before commitment.
- **trial**
