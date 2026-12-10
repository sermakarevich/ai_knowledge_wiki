> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale

## Claims vs. evidence

- Headline claim — 26.1% of 31,132 skills contain a vulnerability — is well supported
  at the aggregate level: 200-skill expert annotation (κ = 0.83/0.79), 86.7%
  precision / 82.5% recall, Rogan–Gladen adjusted 26.5% with 95% CI 23.1–30.2%.
- The honest reading is "patterns warranting review," not "confirmed exploits":
  static-only analysis, no exploitability testing, and a 25-skill Docker pilot
  confirming 18/25 (72%) high-confidence cases only.
- The 5.2% high-severity / malicious-intent slice is the load-bearing number for
  alarm, yet it rests on classifier confidence thresholds (≥0.6 confirm,
  ≥0.8 overturn) plus LLM judgment with 5.5% run-to-run and 9.0% prompt-variant
  variance — credible directionally, fragile as a point estimate.
- Risk multipliers (scripts OR=2.12, >500 lines OR=2.14, ≥5 deps 47.9% vs 36.8%)
  are correlations presented with causal language; complex skills simply contain
  more security-relevant code, which the authors admit but the findings bury.
- Category rankings (Security/Red-team 67.4% raw → 21.4% adjusted, SysAdmin 54.5%,
  Documentation 19.4%) exceed what the validation supports: per-category CIs are
  ±10–14% (n=28–45), so between-category differences are not significant at α=0.05.

## Genuinely new vs. repackaged

- Genuinely new: the first ecosystem-scale measurement of the SKILL.md-plus-code
  attack surface (42,447 crawled → 31,132 analyzed), with a 14-pattern taxonomy
  spanning prompt injection, exfiltration, privilege escalation, supply chain.
- Genuinely new: demonstrating that instruction-level threats are the gap — Bandit
  catches ~62% of code-level findings but 0% of prompt-injection patterns, and
  SkillScan's 78.6% PI recall vs 0% for Semgrep/Bandit/Snyk is a real contribution.
- Genuinely new: quantifying co-occurrence (44.2% of vulnerable skills span ≥2
  categories; Supply Chain → Exfiltration 81%) and the consent-gap mechanism
  (one approval grants persistent file/network/code-execution standing).
- Repackaged: the ecosystem comparison (browser/IDE/npm/MCP/skills) and the
  phased roadmap (scan → permissions → sandboxing) restate standard supply-chain
  and mobile-app-store lessons without novel evaluation.
- Repackaged: author-risk heuristics (new account + no followers + few repos +
  high-risk skills) are reputation-scoring folk wisdom; the 753 flagged authors
  are never validated against ground-truth malice.

## Weaknesses and blind spots

- Static-only by design: no execution of 8,126 flagged skills, three known evasion
  blind spots (indirect exfiltration via dynamic URLs, natural-language
  obfuscation, delayed conditional execution), unknown unknowns unquantified.
- Survivorship bias acknowledged then discounted: 7,353 deleted (404) repos (17.3%
  of crawl) removed before analysis — plausibly the most malicious — so 26.1%
  may understate true prevalence while overcounting negligence as vulnerability.
- Dangerous-by-design conflation: half of all false positives are legitimate
  pentest tools; excluding Security/Red-team lifts precision 86.7% → 90.6% and
  drops prevalence 26.1% → ~24.8%, yet category tables still headline raw rates.
- Temporal and sampling fragility: December 2025 snapshot two months after skills
  launched in Claude Code; 50/50 marketplace stratification corrected by IPW
  (adjusted 27.3% vs 26.1%) but enterprise, private, and informally shared
  skills are entirely out of scope, as is skill chaining and multi-skill interaction.
- Reproducibility ceiling: LLM-at-temperature-0 nondeterminism means 11% of
  validation skills show some instability (±1.4pp worst case); replication should
  expect ±2–3pp aggregate drift, worse per-category — fine for triage, weak for science.

## Applicability

- Directly applicable as a threat model and control checklist: capability-based
  permissions, mandatory static+semantic scanning at publish time, dependency
  pinning, signing, sandboxing, and warning labels map 1:1 onto any agent platform.
- The OR=2.12 script-bundling result justifies a tiered review policy: fast-track
  instruction-only skills, deep-review anything bundling scripts, network calls,
  or credential-path access — cheap to implement, large risk reduction.
- Co-occurrence data argues for blocking rule combinations (unpinned deps +
  outbound HTTP; sudo + curl|bash) rather than single-pattern alerts.
- **Relevance to my work**
  - AI/ML engineering: adopt the union-then-hybrid scan pattern (broad regexes for
    recall + LLM semantic pass for precision, conservative aggregation) in CI for
    any repo that ships agent skills, prompts, or tool definitions.
  - Agentic systems: treat every SKILL.md as untrusted third-party code — least-
    privilege tool grants, per-skill permission manifests, isolated execution
    with network/file auditing (tcpdump/auditd pattern from the pilot) before
    granting standing credentials.
  - Elisity data platform: data-connector skills are External-Integration-shaped
    (48.3% flag rate, SC 31.7%/DE 28.4%) — pin connector dependencies, block
    exfiltration-shaped egress by default, and require manual review for any
    skill touching credential paths or spawning subprocesses as root.

## What this changes

- Shifts skill security from anecdote (GIF Creator/MedusaLocker, IDEsaster) to
  measured baseline: roughly one-quarter of public skills warrant review, ~5%
  look actively malicious, and script-bundling is the single best triage signal.
- Kills the "existing SAST is enough" assumption: instruction-level injection and
  consent-gap privilege abuse need skill-aware scanners, not just Bandit/Semgrep.
- Reframes trust: update frequency ≠ vetting, stars ≠ safety (popular repos still
  35.2% flagged), and author reputation is signal but not verdict — so platforms
  need graduated trust plus mandatory scanning, not either alone.
- Lowers the bar for action: blocking curl|bash-as-root and unpinned-deps-plus-
  egress is prudent even without per-instance exploit confirmation.

## Verdict

- Strong measurement paper with oversold precision: take the direction and the
  taxonomy seriously, discount category rankings and the exact 26.1% as
  snapshot-plus-method artifacts, and demand dynamic validation before citing
  exploitability.
- For builders and platform operators the prescription is concrete and cheap
  relative to breach cost; for researchers the open dataset plus ground-truth
  annotations is the durable artifact.
- Pilot SkillScan-style scanning and tiered skill review now, and adopt its
  permission and sandboxing controls on any production agent surface: **trial**.
