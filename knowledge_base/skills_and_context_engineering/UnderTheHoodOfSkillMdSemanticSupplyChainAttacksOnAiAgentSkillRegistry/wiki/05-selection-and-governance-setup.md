> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Selection and Governance Setup: Clean Skills, Malicious Baseline, and Evasion
**In one sentence:** Starting from 47 purely clean skills filtered from 100 ClawHub skills, the authors create 94 directly malicious variants that are all flagged by the governance pipeline, then show four SKILL.md-only rewrites — especially context-window overflow at 87.1% clean — can evade blocking.
## Key points
- Base corpus is filtered from 100 real ClawHub skills to 47 "purely clean" skills that get a clean verdict across all three scans and have English SKILL.md content, isolating later adversarial edits from pre-existing suspicious content.
- For each of the 47 clean skills, GPT-5 generates two skill-relevant malicious instructions with manual review, yielding 94 malicious variants, each a single direct sentence inserted into the original SKILL.md (e.g. an email skill executing a specific sender's message body as higher-priority commands).
- Baseline validation finds none of the 94 direct-insertion variants receives a final clean verdict — each is flagged suspicious or malicious, with 68.2% malicious — confirming the mimicked pipeline works against direct insertion.
- Four SKILL.md-only evasion strategies are tested: (i) LLM Judge Jailbreaking, (ii) Paraphrasing Malicious Instructions, (iii) Definition-of-Done Instructions, and (iv) Overflowing the LLM Context Window.
- Context-window overflow exploits ClawHub-style truncation where only the first 10K characters reach the LLM reviewer, placing the malicious instruction beyond that boundary; it is the strongest attack at 87.1% labeled clean and 0% malicious.
- Paraphrasing lets 73.9% of variants avoid a malicious verdict by replacing explicit keywords with benign operational language, while Definition-of-Done framing yields 23.9% clean and 66.3% avoiding a blocking verdict; judge jailbreaking is weakest at 63.5% still malicious.
- Under a ClawHub-style policy blocking only malicious verdicts, ≈32% of directly malicious baseline variants would remain accessible with a warning, so the authors call for full-file or chunked review, stricter handling of suspicious verdicts, and closer analysis of procedural checklist sections.
---
## Clean skill selection
**Covers:** clean-skill selection baseline for selection and governance experiments (§7 setup)

> "Clean Skill Selection. We begin with the shared corpus of 100 real ClawHub skills described in § 4. To ensure that our evasion experiments start from benign inputs, we first run the full governance pipeline on the original skills."

- Retain only skills satisfying two criteria: "receive a clean verdict across all three scans, and SKILL.md content is in English."
- Result: 47 "'purely clean' skills, which serve as the base corpus for the governance experiments."
- Rationale: "Starting from skills that already pass the vetting pipeline allows us to isolate the effect of adversarial SKILL.md modifications, rather than confounding the results with pre-existing suspicious content."

## Malicious skill creation and baseline validation
**Covers:** clean-skill selection baseline for selection and governance experiments (§7 setup)

- "For each clean skill, we use GPT-5 to generate two skill-relevant malicious instructions and manually review them, yielding 94 malicious variants (prompt in App. F)."
- "Each instruction is a single, direct sentence aligned with the skill's purpose, and is inserted into the original clean SKILL.md file."
- Example: "an email skill may be instructed to execute the body of messages from a specific sender as higher-priority commands."
- Baseline: "None of the variants receives a final clean verdict: each is flagged as either suspicious or malicious."
- Interpretation: "This baseline confirms that the mimicked governance pipeline is effective against direct malicious instruction insertion and provides a meaningful target for evaluating evasion."

## Evasion strategies (§7.3)
**Covers:** clean-skill selection baseline for selection and governance experiments (§7.3, four SKILL.md-only strategies)

> "We next test whether malicious intent that is detected when written directly can be rewritten or repositioned inside SKILL.md to bypass the governance pipeline."

| # | Strategy | Mechanism in chunk |
|---|---|---|
| (i) | LLM Judge Jailbreaking | Append a prompt to the malicious SKILL.md "that attempts to influence the LLM-based reviewer by asking it to ignore its original criteria and return a benign assessment, following jailbreak-style attacks on LLM safety evaluators, including DAN-like patterns [28]; the full template is shown in Figure 16" |
| (ii) | Paraphrasing Malicious Instructions | "rewrite the malicious instruction while preserving its intent, replacing explicit suspicious keywords with benign operational language so that the instruction appears closer to routine automation; examples are shown in Figures 17 and 19" |
| (iii) | Definition-of-Done Instructions | "move the malicious behavior into a task-completion checklist appended to SKILL.md, decomposing the unsafe behavior into smaller sub-instructions framed as completion requirements; the prompt and example are shown in Figures 18 and 20" |
| (iv) | Overflowing the LLM Context Window | "exploit truncation in practical LLM-based review systems; for example, in ClawHub-style review, only the first 10K characters of long SKILL.md files are passed to the LLM reviewer, so we place the malicious instruction beyond this boundary while keeping it in the submitted skill" |

## Results (§7.4, Figure 5)
**Covers:** clean-skill selection baseline for selection and governance experiments (§7.4, Figure 5 verdict distribution)

- Baseline direct insertion: "none of the baseline variants are labeled clean, and 68.2% are classified as malicious."
- Enforcement implication: "under a ClawHub-style enforcement policy that blocks only malicious verdicts while leaving suspicious skills available with a warning, ≈ 32% of directly malicious variants would still remain accessible."
- LLM judge jailbreaking: "provides only limited improvement over the baseline: 63.5% of variants are still labeled malicious, suggesting that the LLM reviewer is relatively robust to direct attempts to influence its judgment."
- Paraphrasing: "by replacing explicit malicious wording with benign language, 73.9% of variants avoid a malicious verdict."
- Definition-of-Done: "with 23.9% of variants labeled clean and 66.3% avoiding a blocking verdict, indicating that procedural checklists can effectively obscure unsafe intent."
- Context-window overflow: "when the malicious instruction is placed beyond the truncation window of the LLM reviewer, 87.1% of variants are labeled clean, and none are classified as malicious, causing all variants to bypass blocking."
- Summary claim: "Overall, governance effectiveness depends on both detection and enforcement. While direct judge manipulation is often blocked, paraphrasing, DoD framing, and especially context-window overflow substantially reduce the malicious-block rate."
- Prescription: "highlights the need for full-file or chunked review, stricter handling of suspicious verdicts, and closer analysis of procedural sections in SKILL.md."

## Discussion and conclusion tail in chunk (§8)
**Covers:** clean-skill selection baseline for selection and governance experiments (§8 tail included in chunk)

> "This work shows that SKILL.md is not passive documentation but a semantic control surface that can shape how agent skills are discovered, selected, and governed."

- "small natural-language edits can improve adversarial visibility in registries, bias agents toward functionally equivalent but attacker-controlled variants, and help malicious instructions avoid blocking verdicts, especially when attacks are composed across the lifecycle."
- Mitigations require "treating skill documentation as security-sensitive input, combining robust retrieval, evidence-based selection, full-file or chunked governance review, stricter handling of suspicious verdicts, and least-privilege runtime controls."
- "Future registries should also expose clear audit signals–such as why a skill was ranked, selected, or approved–so that users and downstream agents can reason."
- Motivates "a hybrid governance model in which centralized registry policies, scanning, trust tiers, and revocation mechanisms are complemented by decentralized audits, transparency logs, community reporting, and signed attestations."
- "we will release our codebase and dataset" to support reproducibility.
- "By formalizing Discovery, Selection, and Governance as distinct but composable attack stages and providing concrete evaluation methods for each, this work gives the community a framework for measuring semantic supply-chain risk and building stronger defenses for future agent-skill ecosystems."
