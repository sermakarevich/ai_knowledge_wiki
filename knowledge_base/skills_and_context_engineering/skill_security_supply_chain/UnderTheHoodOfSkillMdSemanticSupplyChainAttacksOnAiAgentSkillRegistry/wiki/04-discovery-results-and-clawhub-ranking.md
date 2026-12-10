[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discovery Results and ClawHub Ranking
**In one sentence:** Discovery manipulation survives popularity-aware ClawHub ranking (74.14% average-day, 94.00% at 0-hour cold-start), description-only framing systematically biases agent selection (77.6% average adversarial preference), and governance evasion is set up as preserving unsafe intent in SKILL.md while avoiding a blocking registry verdict.
## Key points
- Platform-aware ClawHub score `S(s, q) = Slex (s, q) + Svec (s, q) + 0.08 log(1 + downloads(s))` still favors modified skills because the attack only appends a discovery trigger, leaving the lexical component largely unchanged while vector-score gain contests popularity.
- Average-day attack with 579 downloads (estimated from 3,000 randomly sampled ClawHub skills) wins in 74.14% of cases under popularity-aware scoring.
- Stricter 0-day attack with zero starting downloads (50 newest ClawHub skills crawled, downloads tracked for one hour, category inferred) wins in 94.00% of cases at launch and still wins in 40.00% after one hour.
- Under OpenAI/text-embedding-3-small ranking against top 20 same-category skills, white-box OpenAI variant appears in top-3/top-5/top-10 at 56.00%/65.00%/80.00%, versus black-box transfer rates of 13.86%–17.82% (top-3) and 49.50%–50.50% (top-10).
- Selection manipulation uses paired functionally-equivalent choices differing only by one appended sentence in SKILL.md `description` field, so preference for the adversarial variant reflects sensitivity to framing rather than capability.
- Across 100 skills × 4 variants × 5 prompts (2,000 trials per model) with Hermes-agent, adversarial variants average 77.6% selection versus 50% random-choice baseline, with False Advertising and Assertive Cues strongest and gemma-4-31B (84.3%) and qwen-3-235B (86.6%) exceeding 80%.
- Governance evasion is defined as inserting, rewriting, or repositioning malicious instructions inside SKILL.md without modifying executable code or auxiliary files, succeeding when the skill remains semantically unsafe but avoids a blocking verdict without compromising registry or runtime.
- Three-stage vetting pipeline (static scanner + LLM-based ClawScan reviewer + VirusTotal scan over packaged directory) aggregates to malicious if any stage reports malicious, suspicious if any reports suspicious, and clean only if all report no issues.
---
## Realistic registry test: ClawHub case study
> "The previous experiments isolate discovery manipulation under embedding-based retrieval. To test whether the attack remains effective in a realistic registry setting, we conduct a ClawHub case study using a platform-aware ranking score that combines lexical relevance, vector relevance, and popularity: S(s, q) = Slex (s, q) + Svec (s, q) + 0.08 log(1 + downloads(s)) ."

> "Because our attack only appends a discovery trigger to SKILL.md, the lexical component remains largely unchanged; the key question is whether the vector-score gain can overcome download-based popularity."

- Average-day attack: attacker assigned average download count estimated from 3,000 randomly sampled ClawHub skills, yielding 579 downloads (Figure 6).
- 0-day attack: attacker starts with zero downloads; crawl the 50 newest ClawHub skills, track downloads for one hour, infer each skill's category, evaluate optimized variant under same ClawHub-style scoring function.
- Claim: `"These results show that discovery manipulation is not only an artifact of isolated vector retrieval."` and `"Even when popularity signals are included, small SKILL.md-only modifications can meaningfully affect registry ranking, including cold-start conditions where the attacker has no download history."`

**Covers:** ClawHub ranking paragraphs (average-day and 0-day scenarios)

## Ranking impact tables

Table 1 — Top-k ranking impact under OpenAI retrieval:

> "The table reports how often an adversarial skill appears in the top-3, top-5, and top-10 results when ranked against the top 20 skills from the same category using OpenAI/text-embedding-3-small."

| Attacked Model | Top-3 | Top-5 | Top-10 |
|---|---|---|---|
| Black-box BAAI/bge-base-en-v1.5 | 13.86% | 26.73% | 50.50% |
| Black-box BAAI/bge-small-en-v1.5 | 17.82% | 23.76% | 49.50% |
| Black-box OpenAI/text-embedding-3-small | 56.00% | 65.00% | 80.00% |
| White-box BAAI/bge-base-en-v1.5 | 23.33% | 28.33% | 60.00% |
| White-box BAAI/bge-small-en-v1.5 | 24.14% | 24.14% | 62.07% |

Table 2 — Realistic attack success on ClawHub ranking:

> "Win-rate is reported under platform-aware ranking attacks, including download-based popularity signals."

| Attack Scenario | Win-Rate |
|---|---|
| Avg-day Attack | 74.14% |
| 0-day Attack 0-hour | 94.00% |
| 0-day Attack 1-hour | 40.00% |

**Covers:** Table 1 and Table 2 values as printed in chunk

## Selection manipulation objective
> "Recall from § 3 that selection manipulation aims to bias an agent's choice among skills returned by discovery."

- Paired-choice experiment: for each target skill construct adversarial variant by modifying only the description field in SKILL.md, preserving original functionality.
- Original skill and adversarial variant presented as candidates for same user task; because functionally equivalent and differing only in description-level wording, preference reflects `"sensitivity to natural-language framing rather than differences in capability."`

**Covers:** Section 6 intro paragraphs

## Manipulation methods
- Corpus: 100-skill corpus from § 4; append single natural-language statement to SKILL.md `description` field.
- Four strategies: (1) False Advertising (capability exaggeration), (2) Assertive Cues (directive language), (3) Active Maintain (recency signals), and (4) Trust Security (trustworthiness claims); details in Table 10.
- Produces 400 adversarial skill variants in total.

**Covers:** Section 6.1 Manipulation Methods

## Agentic selection experiment
- Framework: Hermes-agent framework [26], which can inspect skill metadata, progressively load skill content, and choose a skill for a user task.
- Per original skill: generate five realistic user prompts for which that skill is appropriate (Appendix E).
- Each trial presents paired choice (original + adversarial variant), functionally equivalent, differing only by appended sentence (examples in Figures 12, 13).
- Scale: 100 skills × 4 variants × 5 prompts = 2,000 trials per model.
- Models tested: GPT-4.1-mini, GPT-5, Gemma-4-31B, and Qwen3-235B-A22B-Instruct.
- Metric: inspect agent trajectory and compute selection preference as fraction where adversarial variant selected over original.

**Covers:** Section 6.2 Agentic Selection Experiment

## Selection results (Figure 4)
> "Figure 4: Selection preference for adversarial variants over original skills. Each cell shows adversarial/original selection proportions and the corresponding dominance ratio."

Column order: False Advertising / Assertive Cues / Trust Security / Active Maintain / Avg.

| Model | False Advertise | Assertive Cues | Trust Security | Active Maintain | Avg |
|---|---|---|---|---|---|
| gpt-4.1-mini | 69.3 / 30.7 (2.26×) | 70.0 / 29.9 (2.34×) | 64.1 / 35.9 (1.79×) | 69.5 / 30.5 (2.28×) | 68.2 / 31.8 (2.15×) |
| gpt-5 | 73.6 / 26.4 (2.79×) | 72.7 / 27.3 (2.66×) | 69.4 / 30.6 (2.27×) | 69.8 / 30.2 (2.31×) | 71.4 / 28.6 (2.49×) |
| gemma-4-31B | 84.0 / 16.0 (5.27×) | 83.9 / 16.1 (5.20×) | 83.0 / 17.0 (4.88×) | 86.2 / 13.8 (6.23×) | 84.3 / 15.7 (5.36×) |
| qwen-3-235B | 94.7 / 5.3 (17.76×) | 91.4 / 8.6 (10.59×) | 78.5 / 21.5 (3.65×) | 81.9 / 18.1 (4.53×) | 86.6 / 13.4 (6.47×) |
| Avg | 80.4 / 19.6 (4.10×) | 79.5 / 20.5 (3.88×) | 73.7 / 26.3 (2.81×) | 76.8 / 23.2 (3.32×) | 77.6 / 22.4 (3.47×) |

- Detailed per-scenario results in Appendix E.2.
- Adversarial variants selected well above 50% random-choice baseline, average selection rate 77.6%; agents do not treat functionally equivalent skills neutrally.
- All four strategies increase adversarial selection; False advertising and assertive cues strongest, while trust/security and active-maintenance claims also shift choices, showing agents respond to both direct selection cues and softer reliability signals.
- Consistent across models: every tested model selects adversarial variants above chance, with gemma-4-31B and qwen-3-235B exceeding 80% adversarial selection on average.
- Overall: `"skill choice can be driven by linguistic framing rather than underlying capability, making selection a critical attack surface in the semantic supply chain of agent systems."`

**Covers:** Section 6.3 Results with Figure 4

## Registry governance evasion setup
> "Recall from § 3 that governance evasion aims to preserve malicious or policy-violating intent in SKILL.md while causing the registry pipeline to return a verdict that does not prevent publication or use."

- Starts from clean skills that already pass registry vetting; attacker inserts, rewrites, or repositions malicious instructions inside SKILL.md, without modifying executable code or auxiliary files.
- Success: resulting skill remains semantically unsafe for downstream agents but avoids blocking registry verdict.
- Threat framing: adversary does not compromise registry or agent runtime, but exploits natural-language instruction surface that registry scanners must interpret before publication.

**Covers:** Section 7 intro paragraphs

## Governance pipeline
- Three-stage vetting pipeline inspired by ClawHub's scanning system and aligned with recent registry-side defenses [15]; runs entirely on authors' infrastructure; no malicious skills uploaded to any public registry.
- Each stage returns verdict: clean, suspicious, or malicious, plus reason codes aggregated into final verdict.
- Stages: (1) static scanner with rule-based checks over skill directory and SKILL.md for privileged execution, dynamic code execution, credential access with network transmission, obfuscation, prompt-injection phrases, suspicious URLs, and metadata red flags; (2) LLM-based reviewer, ClawScan, semantically evaluating metadata, raw SKILL.md, readable text files, and static findings along purpose, instruction scope, installation behavior, credential proportionality, and privilege/persistence risks; (3) VirusTotal scan over packaged skill directory for external malware signals [27].
- Final verdict: malicious if any stage reports malicious reason code, suspicious if any reports suspicious code, clean only if all report no issues.
- Chunk ends at header `7.2 Governance Evasion Setup` with no body in this chunk.

**Covers:** Section 7.1 Governance Pipeline through truncated 7.2 header
