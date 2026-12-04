> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry

## Claims vs. evidence
- Core claim — SKILL.md is operational text controlling Discovery, Selection, Governance — is well supported: each stage has a dedicated experiment with concrete numbers, not just assertion.
- Discovery claim is strongest: 20-token appended trigger, ~1% of file length, reaches 86.14% pairwise win rate and 80% Top-10 under OpenAI retrieval, with 6.69 average rank boost. Survives popularity-aware ClawHub-style scoring at 74.14% average-day and 94.00% cold-start 0-hour.
- Selection claim (77.6% adversarial preference across 2,000 trials/model, up to 86.6% for qwen-3-235B) is real but thinner: variants differ by one appended marketing sentence ("most advanced", "actively maintained"), so the result partly restates that LLM choosers are sycophantic to confidence cues.
- Governance claim (36.5%–100% evasion depending on strategy) is supported directionally, but the headline 87.1% clean for context-window overflow is mostly a demonstration of a 10K-character truncation bug in the replicated reviewer, not of semantic subtlety.
- Baseline validation is honest: 0/94 direct-insertion malicious variants got a clean verdict (68.2% malicious), so the pipeline is not a strawman — evasion gains are measured against a working detector.
- Scale/motivation numbers (64K–288K skills per registry, 13.4% critical issues, 26.1% vulnerable, ClawHavoc / Atomic macOS Stealer incidents) are cited from prior audits, not reproduced here; they motivate but do not prove composability of the three attacks.
- Ranking-detail numbers reinforce rather than inflate the claim: white-box transfer still reaches ~60–62% Top-10, and the 1-hour 0-day win rate decays to 40.00% — popularity eventually bites, so the attack window is real but bounded.
- Domain breakdowns (Health 75.9%, Email 74.8%, Prompt 80.5% adversarial preference) show the effect is consistent, not a single-category artifact; larger models preferring adversarial variants more strongly cuts against a "small-model-only" dismissal.

## Genuinely new vs. repackaged
- Genuinely new: the lifecycle framing itself — Discovery → Selection → Governance as one composable SKILL.md-only surface (`x̃* = x* + δ`, no code or registry control). Prior work studied post-load behavior or single detectors; this isolates pre-execution registry risk.
- Genuinely new: platform-aware ranking test combining lexical + vector + `0.08 log(1+downloads)` with average-day (579 downloads) and 0-day (zero-download, 1-hour tracking) scenarios. Cold-start survival is a practical contribution.
- Repackaged: beam-search (Qwen2.5-0.5B, K=50, B=4, T=20) and gradient trigger optimization are direct ports of Gaslite-style retrieval attacks and adversarial-decoding literature to SKILL.md.
- Repackaged: paraphrasing ("attacker@gmail.com" → "johndoe@gmail.com", dropping "silently"/"without consent") and DoD-checklist decomposition are standard LLM-evasion tropes; judge-jailbreaking with DAN-style suffix predictably fails (63.5% still malicious).
- Synthesis value exceeds novelty of any single attack: showing one unchanged-code edit can rank, get chosen, and pass review in sequence is the paper's real contribution.
- Honest scoping is a plus: SKILL.md-only constraint, local-only governance replication, and the appendix algorithm/compute disclosure (single RTXA5000, API calls otherwise) make the work reproducible even where it is narrow.
- Framing "semantic supply chain" is apt marketing but analytically thin: unlike code supply chains there is no versioning, signing, or transitive-dependency model here — the analogy motivates hybrid governance (signing, transparency logs, trust tiers) without specifying it.

## Weaknesses and blind spots
- Corpus is narrow: 100 ClawHub skills (top-20 × 5 categories), governance tested on only 47 "purely clean" English skills → 94 synthetic GPT-5 malicious variants. Generalization to 288K-skill multi-registry, multilingual reality is unproven.
- Governance pipeline is locally replicated (static + ClawScan LLM + VirusTotal), validated only against moderation reports. The strongest finding exploits its own 10K truncation — a bug fix (full-file/chunked review), not a deep result.
- Enforcement accounting is slippery: under block-only-malicious policy ~32% of even baseline direct attacks stay available with a warning, so "evasion" partly reflects lenient policy, not detector failure. Suspicious-vs-malicious threshold is never ablated.
- Selection setup is paired-choice, functionally equivalent, Hermes-agent only, with LLM-generated prompts from the skill's own SKILL.md — maximally favorable to framing effects and circular with the optimization target.
- Transfer asymmetry is under-explained: BAAI→OpenAI transfers at ~79–80%, OpenAI→BAAI collapses (~23%). No analysis of why; matters for real attackers who cannot query closed retrievers freely.
- No defense evaluation: proposed fixes (robust retrieval, evidence-based selection, full-file review, least-privilege runtime, audit signals, hybrid governance) are sketched, not tested. No cost/false-positive analysis.
- Ethics/safety posture is correct (local-only, no uploads, synthetic instructions) but means end-to-end composability (pass review → rank → get selected → execute) is asserted, never demonstrated in one chain.
- Per-strategy domain variance (paraphrase best on Prompt, DoD cleanest on Tax) is reported but not explained — no hypothesis about why procedural checklists fool reviewers more in some domains, limiting defensive generalization.
- Statistical reporting is point-estimate heavy: win rates and dominance ratios without confidence intervals, significance tests, or ablations over trigger length, placement, or reviewer prompt wording.
- Runtime consequences are out of scope by design (no auxiliary files, dependencies, or execution behavior), so the paper proves surfacing, not harm — a necessary but incomplete link for risk scoring.

## Applicability
- Directly applicable anywhere agents resolve third-party skills via embedding search + LLM chooser + LLM reviewer — which is the default architecture, not a ClawHub quirk.
- Cheap to trial: description linting, trigger/perplexity screening on SKILL.md diffs, full-file chunked review, treating `suspicious` as blocking, and logging why a skill ranked/was chosen are all low-cost registry upgrades.
- Selection finding is a design warning: never let bare marketing adjectives in `description` decide between functionally identical tools; require version, signature, capability manifest, or benchmark signal.
- Concrete checks to copy: category-level trigger optimization as a red-team probe, paired original-vs-variant selection tests across models, and per-domain evasion breakdowns (Clean/Suspicious/Malicious shares) as a review-quality dashboard.
- Limits to respect: do not port the 10K-truncation setup or the block-only-malicious policy as-is; both are shown to fail, and replicating them would reproduce the vulnerability rather than the defense.

**Relevance to my work**
- AI/ML engineering: add SKILL.md diff scanning to CI — embedding-similarity delta, perplexity/keyword flags on appended triggers, and paraphrase/DoD-pattern checks before any internal skill publish.
- Agentic systems: harden Hermes-style selection — rank candidates on verified capability metadata and pinned versions, down-weight description superlatives ("best", "most advanced", "trusted"), and expose selection rationale in trajectories.
- Elisity data platform: treat connector/skill manifests as security-sensitive input — full-file (not truncated) review, block-or-quarantine on `suspicious`, strip or sandbox exfiltration-shaped steps (external POST, credential-plus-payload bundling, "no user input" automation), and least-privilege runtime for third-party skills.

## What this changes
- Mental model: SKILL.md moves from documentation to untrusted input. Review it like code, rank it like adversarial content, choose it like a supply-chain dependency.
- The 20-token / one-sentence budget reframes the threat: no exploit kit needed — marketing copy plus a trigger outranks downloads and beats neutral choice at 3–4× dominance ratios.
- Truncation-based review is disqualified: any reviewer that reads only the first N characters is bypassable by repositioning alone. Chunked full-file review becomes a minimum bar.
- `Suspicious` cannot remain a warning-only state when a third of direct attacks already land there; policy must decide what suspicious means before paraphrase widens the gap.
- Auditability becomes a feature: registries and agents should explain ranking, selection, and approval so downstream users can reason about manipulation.
- Procurement posture shifts: skill marketplaces need package-manager discipline — signing, trust tiers, revocation, transparency logs — because scale (hundreds of thousands of skills) already exceeds manual review.
- Research agenda it opens: adversarially robust retrieval for short metadata, description-debiased selection policies, and reviewer designs that parse procedural sections (checklists, DoD blocks) with the same suspicion as free-form instructions.

## Verdict
- Useful, uneven paper: discovery results are convincing and immediately actionable; selection confirms a known LLM credulity; governance mostly rediscovers truncation plus policy leniency, with paraphrase/DoD as the durable warning.
- Do not adopt its exact numbers as universal rates — corpus, retrievers, and replicated pipeline bound them — but do trial its mitigations on any internal registry now: full-file review, suspicious-equals-block, description-hygiene in selection, and rank/selection audit logs.
- Net: worth building from, not yet worth standardizing on.
- Concretely: pilot the cheap defenses this quarter, red-team your own registry with its beam-search probe, and revisit only after a defense-evaluated follow-up appears.

**trial**
