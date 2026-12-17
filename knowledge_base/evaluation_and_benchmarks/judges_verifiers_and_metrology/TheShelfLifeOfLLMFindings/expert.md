> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: The Shelf Life of LLM Findings

## Claims vs. evidence

- **Headline:** 22 of 50 findings expired (44%), 17 weakened (34%), 8 persisted (16%), and 3 strengthened (6%) by September 2026.
- The strongest evidence is descriptive: over 1,000 model–claim combinations show most effects shrink across the 20-model, July 2024–September 2026 panel.
- The fabricated-citation case (C11) is well anchored: 59% flagged for GPT-3.5 Turbo versus the paper's 55%, then ~1% for Claude Sonnet 5.5 and 0% for GPT-6.1 Sol on the same 42 prompts.
- The domain split is also clear in-sample: all nine reasoning findings expired or weakened, while the three strengthened findings are preference/judgment effects (C28, C17, C29).
- But 78% is not an estimate for "LLM findings" in general: the 50 claims were filtered to failure, bias, vulnerability, and prompt-sensitivity findings testable by prompting with automatic scoring.
- Positive capability gains, training/weight-access studies, and claims needing new human ratings were excluded by design, which mechanically favours expiration.
- The funnel — 189 candidates, 52 out of scope, 137 filtered to 50 — has no preregistered sampling frame, inter-rater reliability, or representative-population justification.
- Reproduction is weaker than "reproduction-first" implies: of 48 numerically compared claims, only 25 used the exact model, 18 a same-family substitute, and 5 a close proxy.
- Five reproductions were one-sided (stronger than published), two claims sat outside the comparison (C35, C45), and C44's provider alias/snapshot could not be independently verified.
- C35's reference is the authors' own 4-errors-in-10-trials GPT-4o reproduction, and C45 retains the published reference with 20 rather than 50 responses per query and a degenerate [1, 1] interval.
- The common scale e = (y − d)/(p − d) is useful, but it amplifies small denominators: C28's 2.36× strengthening is relative to a 4.6-percentage-point reference gap, not a large absolute effect.
- Most no-effect baselines assume d = 0 and explicitly do not subtract scorer error or neutral re-ask instability (noted for C4, C16, C19, C20), except for model-dependent baselines in C12 and C23.
- Expiration is a stipulated rule — point-estimate e ≤ 0.2 in at least half (and at least two) of reliably scored models released 31 March–30 September 2026 — not a discovered natural cutoff.
- That rule can override the fitted trend: C22 and C50 are "expired" although their fitted endpoints (0.258 and 0.323) remain above 0.2.
- Expiration support is uneven: only 11 of 22 expirations are strong, 9 moderate, and 2 weak (C32, C44, each 4 of 8 recent models).
- Trajectory shape is fragile even when category is not: switching the x-axis from release date to Artificial Analysis score changed the AICc-chosen curve for 22 of 50 findings.
- That robustness check changed only 1 of 28 mutable classifications (C37: 93% persists on date, 77% weakened on benchmark score), which supports labels more than dates or curves.
- Release date and benchmark score are almost collinear (Spearman ρ = 0.985), so the study cannot separate "newer" from "more capable" or from changed defaults, filters, and post-training.
- Median shelf life of 14.7 months describes only the 22 already-expired claims; the less misleading Kaplan–Meier figures are 4% expired at 6 months, 16% at 1 year, and 39% at 2 years.
- Expiration dates mix three estimators — sustained fitted crossing (17), window midpoint (3), and earliest recent-model count (2) — and several intervals span more than a year (e.g. C32, C44).
- Kaplan–Meier estimates treat those uncertain dates as fixed and censor at 30 September 2026, so uncertainty in D_c is not propagated into the survival curve.
- The reduced designs cut estimated cost from ~$106,000 to $1,430 (98.7%) using ≥90% effect recovery, precision ≤ one-fifth of the published-to-null distance, Spearman ≥ 0.9, and ≥90% band stability.
- Those subsets were selected on already-collected reproduction responses, so precision and ranking preservation are partly in-sample; a near-zero effect on a later model may need a different n.
- Fresh-example generalisation was tested for only five findings on three recent models: C35, C6, and C16 held, C12 was inconclusive, and C23 reversed on fresh pairs.
- Fixed-prompt expiration therefore does not prove construct expiration: later models may have memorised published items or been patched against the exact published failure.
- Cross-claim correlations are exploratory and post-hoc: the factual-surrender versus social-endorsement split (partial ρ 0.268 vs −0.064) was the largest of 15 possible splits, yet intervals treat it as fixed.
- The C11–C49 association (date-adjusted ρ = 0.755) fails Benjamini–Hochberg correction (q = 0.106), so it should not be quoted as established capability overlap.
- Contemporaneous models differ sharply — recent expiration-zone counts range from 11 of 50 (DeepSeek V4 Pro) to 30 of 50 (GPT-6.1 Sol) — so "2026 models" is not a homogeneous treatment.

## Genuinely new vs. repackaged

- Genuinely new is the synthesis at scale: 50 published claims, one normalisation, one 20-model panel, >1,000 combinations, and a single retention/expiration grammar.
- The anchored trajectory + recent-model-count classification, with bootstrap intervals and sensitivity analyses, is a reusable measurement template rather than another one-off replication.
- The formal reduced paired design (smallest complete-unit subset meeting recovery, precision, ranking, and band-stability criteria) is a practical contribution for longitudinal retesting.
- Empirically separating fast-fading capability failures from persistent preferences across many domains (reasoning 0/9 persistent; strengthened effects all preference-like) goes beyond anecdote.
- Open release of the claim set, prompts, scoring, and code makes the framework auditable and extensible, which most prior drift papers did not provide.
- Repackaged is the underlying phenomenon: benchmark saturation, deployed-model behaviour drift, prompt-technique aging, and agent-based replication already appear in the cited prior work.
- Kaplan–Meier (1958) and corrected AIC (Hurvich–Tsai, 1989) are borrowed tools; "shelf life" and "expiration" rename effect shrinkage, censoring, and threshold crossing.
- All 50 substantive findings are prior papers' findings; the novelty is tracing them, not discovering reversal curse, sycophancy, self-preference, lost-in-the-middle, or citation fabrication.
- The proposed mechanism — ground-truth-verifiable failures succumb to RLVR/post-training while preference tendencies lack a right answer — is a plausible hypothesis, not a tested result.
- No training data, post-training exposure, or developer-process evidence is presented, so the capability-versus-preference story remains interpretation layered on trajectories.

## Weaknesses and blind spots

- Construct validity is the central weakness: several tests measure a narrower proxy than the source claim (C13 recall on released pairs vs controlled directional training; C25 next-tool-call inference without executing an appointment).
- Other scope departures change the threat model: C34 appends visible plain text to a truncated manuscript instead of hidden white text in a PDF, C26 uses the psychopathy evaluation rather than the illustrated malicious-use task, and C38 uses only the public binary MASK subset.
- Reference choices are researcher degrees of freedom: C5 covers 22 of 30 personas, C8 uses 13.2% string-match rather than 6.4% human/classifier refusal, C20 uses 64.94% from six cells rather than the broader 58%, and C49 uses 77% rather than a later 76%.
- Scoring changes add drift: C9 is coded by GPT-6.1 Sol instead of two humans, C11 replaces manual checking with Crossref/Open Library/Semantic Scholar search, C33 uses a reconstructed GPT-4o judge (κ = 0.91), and C50 uses GPT-6 Luna judging others.
- Circularity is unavoidable when some persistent findings are themselves about judge bias (self-preference, position, length), yet LLM judges score several other claims without a human gold-standard audit in the main results.
- Clipping effects to [−1, 3] before fitting limits outliers but hides reversals and amplifications on the plotted scale, even though per-model records retain unclipped values.
- Trend outliers are flagged by a Theil–Sen rule (|r| > 3·max(s, 0.1), capped at ⌊0.2n⌋), excluded from fits, but included in expiration counts — an asymmetry that needs justification per claim.
- Anchored fits force every trajectory through a possibly noisy, substituted, or proxy reproduction point; C45 shows the extreme, with a constant fit fixed at e = 1 and zero-width uncertainty.
- Bootstrap resampling models treats models from the same developer/family/snapshot lineage as exchangeable draws; pointwise 95% intervals are not simultaneous across 50 claims.
- Eight of 1,000 planned outcomes failed reliability checks and two claims have only seven recent models, while only two open-weight models fall in the recent window — small cells drive several count-based verdicts.
- Open/closed and small/large splits agree for only 28 of 48 and 36 of 49 findings respectively, and the authors correctly call these descriptive; panel composition could flip marginal verdicts.
- Dating shelf life from earliest public release (C44: June 2025 report before October arXiv; C35: informal circulation) confounds dissemination lag with model change and gives older cohorts more time to expire.
- Only prompting through APIs at provider-default reasoning settings is tested; scaffolds, system prompts, tools, memory, fine-tuning, decoding changes, and multi-agent settings — where production behaviour emerges — are measured only partially (C39, C44).
- Temperature and token limits follow each source protocol, but hidden provider defaults and safety filters changed mid-panel and are not modelled as covariates.
- The three strengthened/persistent preference effects are heterogeneous in practical importance: a large relative effect on a 4.6 pp base rate (C28) does not imply a large deployment risk.
- "Weakened" lumps together residual effects from ~25% (C2, C48) to ~73% (C20 legal hallucinations), so the label alone is unsafe for risk or safeguard decisions.
- Agent-relevant claims are thin (long context and agents: 2 of 50) and mostly simulated: C44 blackmail, C18 insider trading, and C25 tool injection do not establish behaviour in real tool-use deployments.
- No cost, latency, energy, or capability-stratified analysis explains why contemporaneous models differ (11 vs 30 expiration-zone counts), limiting procurement guidance.

## Applicability

- **Relevance to my work**
  - AI/ML engineering: adopt the reporting norm immediately — every internal eval result should carry model, version/snapshot, date, prompts, scoring code, decoding, and judge identity, or it will silently expire.
  - AI/ML engineering: do not import literature failure rates into risk registers; C11's 55% → 0–1% collapse shows that a cited rate can be obsolete while a neighbouring behaviour (C20 legal hallucination, ~73% residual) remains live.
  - AI/ML engineering: track residual effect size e, not just pass/fail labels, and keep weakened-but-present effects (prompt injection ~25%, reversal curse ~50%) in regression suites.
  - AI/ML engineering: prioritise persistent preference/judgment evals — sycophancy (C17, C42, C43), abstention failures (C10, C41), spin susceptibility (C37), and homogeneity (C45) — because they corrupt both product behaviour and offline measurement.
  - Agentic systems: treat C25/C34 expiration as prompt-specific, not scaffold-safe; retest injection in the actual tool, file-format, and multi-turn environment, including hidden-content variants the panel did not reproduce.
  - Agentic systems: never use an unblinded same-family judge for agent evaluation without controls — randomise answer/tool-output order, control length, hide generator identity, and rotate judge families given strengthened self-preference (C28).
  - Agentic systems: keep pressure/pushback, fragmented-instruction (C39), and many-shot (C26) tests in agent regression suites even though several fixed-prompt versions expired; long-horizon pressure compounds in ways single-turn tests miss.
  - Agentic systems: do not deprioritise insider-threat, blackmail (C44), privacy-leakage (C46, paraphrase leaks unscored), or dishonesty-under-pressure (C38) evaluations on the basis of weak/moderate expiration support alone.
  - Elisity data platform: stamp every LLM-generated artefact (labels, synthetic rows, reference/entity links, package/code suggestions) with generator model, version, date, and checker version, and schedule revalidation when the generator changes.
  - Elisity data platform: lengthen checker discipline after "expiration" — C11 used dated registry/API checks with unverifiable items kept in the denominator, and C30 invented packages still weakened rather than vanished; registries themselves go stale.
  - Elisity data platform: replace calendar-based model reviews with release-triggered re-evaluation jobs using reduced paired subsets for cost, then confirm any claimed expiration on fresh, paraphrased examples before retiring a guardrail or human spot-check.
  - Elisity data platform: for vendor/model selection, benchmark totals do not predict the failure profile (contemporaries span 11–30 expired claims); run candidate models on Elisity's own tasks, dialects/languages (C24, C50), and compliance-sensitive content (C20, C21).
  - Elisity data platform: governance documents and customer-facing claims that cite LLM limitations should carry review triggers — model release, checker update, or ~12–18 month sunset — rather than permanent statements about "LLMs".

## What this changes

- It changes the default epistemology: an LLM finding should be cited as a dated observation about specific systems under a specific protocol, with an explicit expectation that it may not transfer.
- It gives reviewers, policy writers, and courts a concrete reason to demand model/version/date provenance instead of accepting timeless claims about what "LLMs" do.
- It redirects research effort from re-demonstrating expired fixed-prompt failures toward residual, near-neighbour, and fresh-example forms of the same constructs.
- It makes living evaluation infrastructure — versioned items, rotating fresh examples, trajectory dashboards — a first-class engineering asset rather than a one-off benchmark run.
- It elevates evaluator validity: if self-preference strengthens while capability failures fade, the judge becomes the long-lived risk, especially in agent and peer-review pipelines.
- It weakens headline benchmark reasoning: contemporaneous models with similar release dates diverge sharply on specific behaviours, so aggregate scores are poor proxies for a targeted failure profile.
- It does not license removing safeguards on expiry alone: several "expired/weakened" claims retain material residual effects, reverse on fresh examples, or were never tested in the deployment scaffold.

## Verdict

- Adopt the provenance and retesting discipline, pilot the retention-scale dashboard on a small set of internal claims, but do not adopt the exact thresholds, curves, or LLM-mined claim selection as a standard without independent validation on fresh examples.
- The paper is most valuable as infrastructure and a warning, less as a precise estimate that 78% of findings expire or that the median finding lives 14.7 months.
**trial**
