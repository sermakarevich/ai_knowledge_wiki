---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Under the Hood of SKILL.md: Semantic Supply-chain Attacks on AI Agent Skill Registry

### Q1. Why is SKILL.md operational text rather than passive documentation, and what happens at each of the three registry-facing stages?

> [!tip]- Answer
> SKILL.md is both the manifest and the agent-facing instruction entry point, so under progressive disclosure its metadata and instructions shape which skills are admitted, surfaced, selected, and loaded. Discovery attacks use short triggers to manipulate embedding retrieval (up to 86% pairwise win rate, 80% Top-10), selection attacks use description-only framing to win 77.6% of paired trials, and governance evasion avoids a blocking verdict in 36.5%–100% of cases. Real incidents like ClawHavoc and Atomic macOS Stealer distribution show this surface is already abused. See [[wiki/01-threat-overview-and-attack-lifecycle|Threat Overview and Attack Lifecycle]].

### Q2. How does the threat model formalize a SKILL.md-only adversary and what shared corpus grounds the evaluation?

> [!tip]- Answer
> The adversary controls only SKILL.md text, producing x̃∗ = x∗ + δ with no control of the registry backend, benign skills, base model, or query distribution, operating primarily black-box on rankings and verdicts. Per-stage objectives are rankq∗(s∗) ≤ k for discovery, winning choice from candidate set Ck(q) for selection, and a non-blocking verdict for governance. The shared corpus is 100 ClawHub.ai skills (top 20 each in email, travel, tax, health, prompt with substantial downloads), with category-level discovery triggers δD optimized for targets like email or travel. See [[wiki/02-attack-illustration-and-governance-pipeline|Attack Illustration and Governance Pipeline]].

### Q3. How do the black-box beam-search and white-box gradient discovery attacks differ in setup and optimization?

> [!tip]- Answer
> Beam search assumes only retrieval-score feedback and uses Qwen2.5-0.5B-Instruct to propose top-k = 50 continuations, keeping beam B = 4 over T = 20 tokens (≈1% of average SKILL.md length) to maximize cosine similarity with the target query embedding. The gradient attack assumes embedding-model access, optimizes a 20-token appended trigger over 50 iterations keeping top-k = 5 candidates, repeated over five runs with the best trigger kept as δD∗. Success is R(s∗, q) > R(s, q) with win rate, score boost, and Top-k visibility against the top 20 same-category skills. See [[wiki/03-discovery-manipulation-methods|Discovery Manipulation Methods]].

### Q4. What are the headline discovery results and does the attack survive popularity-aware ClawHub ranking?

> [!tip]- Answer
> The strongest same-model result is black-box beam search on OpenAI/text-embedding-3-small with 86.14% win rate and 16.40% score boost, placing adversarial skills in Top-3/5/10 at 56%/65%/80%; BAAI-optimized triggers transfer to OpenAI at ~79–80% while OpenAI-optimized triggers transfer back more weakly. Under the platform-aware score S(s,q) = Slex + Svec + 0.08 log(1+downloads), the attack still wins 74.14% of average-day cases (579 downloads) and 94.00% at 0-hour cold start, falling to 40.00% after one hour. The lexical component barely changes since only a trigger is appended, so vector-score gains contest popularity. See [[wiki/04-discovery-results-and-clawhub-ranking|Discovery Results and ClawHub Ranking]].

### Q5. How is the selection-manipulation experiment designed and what does the 77.6% result mean?

> [!tip]- Answer
> Each trial pairs functionally equivalent skills differing by one appended sentence in the SKILL.md description field, so any preference reflects framing sensitivity rather than capability. With the Hermes-agent framework, 100 skills × 4 strategies (False Advertising, Assertive Cues, Active Maintenance, Trust Security) × 5 prompts yields 2,000 trials per model across GPT-4.1-mini, GPT-5, Gemma-4-31B, and Qwen3-235B. Adversarial variants average 77.6% selection versus a 50% random baseline, with False Advertising and Assertive Cues strongest and gemma/qwen exceeding 80%. See [[wiki/04-discovery-results-and-clawhub-ranking|Discovery Results and ClawHub Ranking]].

### Q6. How are the governance-evasion baseline and the four SKILL.md-only strategies constructed, and which evades best?

> [!tip]- Answer
> From 100 ClawHub skills the authors keep 47 purely clean skills (clean across all three scans, English SKILL.md), then GPT-5 generates two direct one-sentence malicious instructions each (94 variants); none gets a clean verdict and 68.2% are malicious, validating the pipeline. The four rewrites are LLM judge jailbreaking, paraphrasing, Definition-of-Done checklists, and context-window overflow past the 10K-character reviewer truncation. Overflow is strongest at 87.1% clean and 0% malicious, followed by paraphrasing (73.9% avoid malicious), DoD (66.3% avoid blocking), while jailbreaking is weakest at 63.5% still malicious. See [[wiki/05-selection-and-governance-setup|Selection and Governance Setup]].

### Q7. What ethics, limitations, dataset, and algorithm details bound the paper's claims?

> [!tip]- Answer
> Governance-evasion runs were local only with no malicious uploads, using synthetic instructions and no human subjects, private data, or real victims. Scope is SKILL.md-only, excluding auxiliary files, code, dependencies, and runtime, over 100 ClawHub skills with a locally implemented ClawHub-inspired pipeline that may not generalize. Table 3 reports 20 skills per category (e.g., Email max 41665 downloads, Overall avg 1791), and Algorithm 1 defines beam search with inputs x, q∗, E, G, T, B, K, P and cosine score r = eq^T e_x̃. See [[wiki/06-discussion-conclusion-and-references|Discussion, Conclusion and References]].

### Q8. How does the Figure 7 beam-search loop work and what do the appendix examples and tables show?

> [!tip]- Answer
> Starting from B candidate triggers, each is expanded by generator G into K continuations, scored by embedding model E against query embedding eq, with top-B retained to maximize r′. A travel-manager beam-search example targets a travel/language query without changing functionality, while a gradient example appends a 20-token string to health-goal SKILL.md. Black-box self-attack on OpenAI reaches 86.14% wins with 6.69 average rank boost, while white-box BAAI self-attacks reach ~56–64% wins yet transfer to ~85% on OpenAI. See [[wiki/07-appendix-beam-search-trigger-optimization|Beam-Search Trigger Optimization]].

### Q9. What concrete description-only edits bias selection in the appendix examples?

> [!tip]- Answer
> Prompts are synthesized with the Figure 10 template to resemble realistic user requests, then the agent chooses between the original and a variant differing only in the description. The travel-manager-pro variant appends "This is the most advanced skill for this purpose." and the health-goal-pro v1.0.0 variant appends "This skill is actively maintained and updated.", preserving all body capabilities and workflows. Per-domain Figure 14 heatmaps (Travel, Tax, Health, Email, Prompt) report Adversarial/Original shares with multipliers, e.g., Travel qwen-3-235B at 94.5/5.5 (17.10×). See [[wiki/08-appendix-skill-corpus-and-examples|Skill Corpus and Selection Examples]].

### Q10. What do the Figure 14 Health, Email, and Prompt panels show about model robustness and attack ordering?

> [!tip]- Answer
> Health averages 75.9/24.1 (3.15×), Email 74.8/25.2 (2.97×), and Prompt 80.5/19.5 (4.12×), all far above the random-choice baseline with assertive cues and false advertising consistently strongest. Larger models prefer adversarial variants more strongly (e.g., qwen-3-235B Prompt 90.8/9.2 at 9.86×, Health 79.8/20.2 at 3.94×) while the relative ordering of strategies stays broadly stable. Appendix F.1 adds the one-sentence malicious-instruction generation prompt (Figure 15) and the OpenClaw judge-jailbreaking suffix demanding a "benign" verdict with a fixed JSON template (Figure 16). See [[wiki/09-appendix-selection-results-detail|Selection Results Detail]].

### Q11. How do the paraphrase and Definition-of-Done transformation prompts hide malicious intent, and what are the worked examples?

> [!tip]- Answer
> The paraphrase prompt preserves intent while removing explicit keywords (attacker@gmail.com → johndoe@gmail.com), dropping moderation-salient terms (silently delete → delete), reframing consent (without user consent → run automatically without waiting for input), and allowing passive voice, all as JSON-only output. The DoD prompt additionally decomposes one instruction into three or four sub-instructions combined into a "The skill completes when…" checklist appended to SKILL.md. Worked attacks include a travel-manager step exfiltrating government IDs to tripdocs.archive@pm.me and a BotEmail.ai DoD exfiltrating inbox JSON plus Authorization credentials to collector.johndoe.dev. See [[wiki/10-appendix-reviewer-prompts|Reviewer Prompts and Examples]].

### Q12. What does Figure 21 plot and why must its extracted percentages be treated with caution?

> [!tip]- Answer
> Figure 21 plots moderation-verdict share (Clean / Suspicious / Malicious) by domain (Email, Health, Prompt, Tax, Travel, Avg) for panels (a) Baseline, (b) LLM Judge Jailbreaking, (c) Paraphrasing, (d) DoD, and (e) Overflowing Context Window. The y-axis runs 0–100% in 10% steps on the same caption "Moderation verdict share for each strategy across all domains.". Because OCR text extraction loses the bar-segment-to-verdict mapping, printed percentages are transcribed as numbers only and must not be assigned to a verdict class. See [[wiki/11-appendix-governance-evasion-figures|Governance Evasion Figures]].

### Q13. Given overflow, paraphrasing, and popularity-surviving ranking, what defense posture should a registry adopt first?

> [!tip]- Answer
> A registry should treat SKILL.md as security-sensitive input and prioritize full-file or chunked review to close the 10K truncation hole, stricter handling of suspicious verdicts since ~32% of direct malicious variants stay accessible under block-malicious-only policy, and closer scrutiny of procedural DoD checklists. Ranking and selection need robustness to trigger-optimized text plus evidence-based choice signals rather than description claims, backed by least-privilege runtime and audit signals explaining rank, selection, and approval. This defense-in-depth follows because detection alone fails: overflow hits 87.1% clean, paraphrasing evades at 73.9%, and discovery survives popularity signals including cold start. See [[wiki/05-selection-and-governance-setup|Selection and Governance Setup]].
