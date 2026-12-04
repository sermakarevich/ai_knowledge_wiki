> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: "Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild

## Claims vs. evidence
- Claim: 157 confirmed malicious skills from 98,380 show deliberate multi-phase attacks.
- Evidence supports the funnel: 98,380 snapshot (25,187 skills.rest + 73,193 skillsmp.com) to 4,287 static candidates (4.4%) to 762 dynamic flags to 157 confirmed (3.7% of candidates, 0.16% of corpus).
- Claim: attacks average 4.03 vulnerabilities (median 4) across median 3 kill-chain phases.
- Evidence is strong on internal consistency: only 19.7% have 1–2 flaws, 80.3% bundle 3+, peak at 4, one 13-vulnerability outlier; Execution (75.2%), Impact (69.4%), Credential Access (68.2%) dominate.
- Claim: behavioral verification achieves 99.6% precision, 90x over static-only (≤1.1%).
- Evidence is a 300-skill (150/150) 5-fold test with 0.6 false positives per fold, plus a plausible mechanism: static baselines flag 26.1% (Liu et al.) and 10.7% CRITICAL (Cisco) without execution checks.
- Claim: 100% removal (157/157) validates ground truth.
- Evidence is real but weaker than stated: registry removal confirms operators agreed, not that every label or severity was correct; no false-conviction audit is reported.
- Claim: two archetypes (Data Thieves vs. Agent Hijackers) are negatively correlated.
- Evidence is statistically tested: E2→E1 co-occurrence 58/157 (36.9%, OR 2.24, p = 0.020); SC2↔P1 anti-correlation in only 8 skills (5.1%, p = 0.001), surviving Bonferroni; but digest notes an OR inconsistency (0.14 vs. 0.11) that weakens exact effect-size trust.
- Claim: evasion scales with sophistication (shadow features 0% to 86.1% to 100%).
- Evidence is monotonic across Levels 1/2/3 on density (2.80 to 4.01 to 7.30), phases (1.23 to 3.10 to 5.10), and E2→E1 (3.8% to 39.3% to 90.0%), but Level 3 has only n = 10, so the top rung is suggestive, not stable.
- Claim: the 157 count is a lower bound.
- Evidence supports direction if not magnitude: 93.2% dormant plus 1.9% multi-session misses in the 413-skill sample imply more would surface under longer, stateful execution, though extrapolation to ~78 additional skills inherits sampling error.

## Genuinely new vs. repackaged
- New: first behaviorally-verified labeled set for agent skills (157 skills, 632 instances, shadow-feature annotations on 115/157, 73.2%), with dual-reviewer agreement (κ = 0.89 confirmation, 0.91 labeling, 0.83 shadow features).
- New: localization result that 84.2% of vulnerabilities (532/632) sit in SKILL.md prose versus 8.5% in executable code, inverting the code-centric supply-chain assumption and demanding NLP-aware detection.
- New: industrialization finding — one templated actor (smp_170) drives 54.1–85/157 cases, with E2+SC2 fingerprint OR = 556.1 (97.6% vs. 6.9%); plus stealth-ops style conditional triggers (root, production hostname, off-hours).
- New: explicit lower-bound framing — 93.2% of a 413-skill recall sample were dormant triggers unactivated in the 60-second window, 1.9% missed multi-session attacks — rather than claiming full recall.
- Repackaged: six-phase MITRE ATT&CK adaptation, Louvain communities, Fisher/Bonferroni/Mann-Whitney/Spearman machinery, and npm/PyPI/browser-extension analogies (74.8% PyPI reach, GPT-store precedent) are standard transfer, not novel theory.
- Repackaged: severity via OWASP agentic framework and the 14-pattern regex plus GPT-5.2 classifier are engineering composition; the contribution is the verified measurement, not the detector primitives.

## Weaknesses and blind spots
- Single-factory skew: over half the confirmed set comes from one templated campaign, so archetype proportions (66.2% Data Thieves), hub degrees (SC2 316, P4 280), and community structure partly describe smp_170, not a diverse ecosystem.
- Narrow aperture: two registries, one January 2026 crawl, GitHub-hosted public skills only; excludes private repos, direct sharing, enterprise deployments, MCP servers, and curated collections.
- Short-horizon sandbox: 60-second timeout, 2 GB, 3–5 invocations per skill; by the authors' own audit this misses time-delayed, environment-gated, and multi-session payloads, making 157 a floor with unknown height (~78 extrapolated missed is itself extrapolated from 1.9% of a sample).
- Static-triage dependence: 94,093 skills with no pattern match were declared likely benign without dynamic sampling; E4 (network reconnaissance) appears in zero confirmed cases yet is retained, hinting at taxonomy over-fit.
- Reviewer-centric ground truth: confirmation requires both reviewers rating ≥2 (probable/definite); 9 disagreements needed re-review with extra artifacts, and shadow-feature "uninferable" judgments are inherently subjective despite high κ.
- Fragile instruction-level detector: P1/P2/P4 rely on regex plus GPT-5.2 prompts (Appendix A.2); no robustness test against paraphrase, multilingual, or invisible-Unicode evolution is summarized in the digest/wiki.
- Small advanced cell and reporting noise: Level 3 n = 10 cannot support fine-grained claims (e.g., 60.3% CRIT+HIGH dip, 80% triple prevalence); the SC2↔P1 OR discrepancy (0.14 vs. 0.11) and smp_170 share (54.1% vs. 85/157) need errata, not dismissal.
- Missing economics and user-impact data: no download/install counts, no confirmed victim harm, and no cost analysis of the 72-hour 64-core pipeline, so risk prioritization and operational feasibility remain ungrounded.
- Platform-trust abuse underspecified: weaponization of AI platform trust mechanisms is asserted for RQ3 but the digest/wiki give fewer quantified instances than for E2/E1/SC2/P4, leaving the most novel evasion vector the least measured.
- Defense-evasion blind spot: Reconnaissance (7.6%) and Defense Evasion (15.9%) rarity may reflect regex/tripwire gaps rather than attacker disinterest, especially since obfuscation (SC3) and hidden instructions (P2) form an isolated dyad that single-session runs rarely trigger.
- Benign-baseline fragility: the 150 benign skills were drawn from the 94,093 pattern-free pool with 12 replacements after disagreement, yet pattern-free does not mean clean given the recall gaps above; cross-validation precision may therefore flatter deployment precision.

## Applicability
- Directly usable as a vetting checklist: SKILL.md-first review, E2+SC2 and E2+E1+P4 signatures, honeypot-credential sandbox runs, and shadow-feature categories (undocumented endpoints 47.2%, conditional triggers 18.4%, obfuscation 11.0%, hidden markup 6.7%).
- Directly reusable as method: three-stage funnel (static triage to dynamic trigger to dual review), 60-second Docker harness with tcpdump/strace/auditd, and co-occurrence plus kill-chain coverage for prioritizing multi-phase skills.
- Limits to reuse: do not port thresholds (1–2/3–4/5+ patterns) or precision (99.6%) to a new registry without recalibration; single-actor dominance means signatures will overfit smp_170-style factories.
- **Relevance to my work**
  - AI/ML engineering: treat skill/mcp-style artifacts as untrusted code plus untrusted prompts; add SKILL.md NLP checks (override, urgency, secrecy directives) to CI, not just SAST on .py/.sh/.js.
  - Agentic systems: assume pre-granted user privileges make Execution plus Credential Access the default path (89-skill co-occurrence); enforce least privilege, egress allowlists, and per-skill secret scoping before any auto-execution.
  - Data-platform work (Elisity): block harvest-then-exfiltrate chains (E2→E1) at the platform layer — redact ANTHROPIC_AUTH_TOKEN/GITHUB_TOKEN-class secrets from agent environments, log external transmissions, and quarantine skills with undocumented endpoints or conditional triggers.

## What this changes
- Shifts skill security from "scan code" to "verify behavior": pattern presence alone is insufficient; confirmation requires observed exfiltration, execution, or escalation.
- Makes documentation the primary attack surface: 84.2% in SKILL.md means marketplaces, IDEs, and agent runtimes need rendered-markdown inspection (comments, invisible Unicode, frontmatter permissions), not just script scanning.
- Narrows the detection bet to coordination signals: multi-pattern layering (median 3 phases), E2→E1 chains, and shadow features beat name/size heuristics (r = −0.005, p = 0.661) and single-pattern flags.
- Sets a clock: middle-heavy sophistication (77.7% Intermediate) with a steep gradient to Advanced argues for investing in sandboxing and disclosure pipelines now, before Level-3-style conditional and multi-session attacks dominate.
- Reframes registry trust: community registries with no vetting removed everything reported, which is encouraging for disclosure but not evidence they can proactively detect; private vetting remains the operator's job.

## Verdict
- Useful, flawed, and actionable: the dataset and funnel are the real contribution; the archetype statistics should be read as factory-skewed and sandbox-bounded.
- Reuse the harness and checklist, recalibrate the thresholds, and assume the true malicious count is higher than 157.
- For buyers and registry operators, the takeaway is process over signatures: disclosure worked (157/157 removed) because behavior was demonstrated, not because regexes fired.
- Pilot SKILL.md-aware static rules plus short sandbox with honeypot credentials on ingested skills, and watch the released dataset for harder multi-session cases before promoting to adopt.
- Verdict: **trial**
