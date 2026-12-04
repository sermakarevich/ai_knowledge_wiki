> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Attack Illustration and Governance Pipeline
**In one sentence:** Starting from a benign SKILL.md, SKILL.md-only natural-language edits serve as discovery triggers, selection triggers, and scan-evading malicious instructions that manipulate registry ranking, agent choice, and governance without changing code.
## Key points
- Figure 1 frames the attack as starting from a benign SKILL.md and modifying only natural-language content while leaving functional structure largely unchanged.
- The injected text serves three distinct purposes: a discovery trigger improving ranking for target queries, a selection trigger biasing the agent toward the adversarial skill, and a malicious instruction preserving unsafe intent while passing registry scans.
- Discovery manipulation with short appended triggers achieves 86.14% pairwise win rate and 80% Top-10 placement under OpenAI retrieval, and 74.14% of average-day cases under a ClawHub-style ranking combining lexical relevance, vector relevance, and download-based popularity.
- Selection manipulation by modifying only the description field causes functionally equivalent adversarial variants to be selected in 77.6% of paired trials across four models.
- Governance evasion against a replicated ClawHub-style scanning pipeline avoids a blocking malicious verdict in 36.5%–100% of cases depending on strategy.
- Registry scale as of May 2026 is 64K (ClawHub), 91K (Skills.sh), 36K (SkillsDirectory), and 288K (LobeHub) skills, with prior reports finding up to 47% of ClawHub skills exhibit malicious behavior or security issues.
- Threat model limits the adversary to SKILL.md text as `x̃∗ = x∗ + δ` with no control of registry backend, benign skills, base model, or query distribution, primarily black-box observing rankings/verdicts, with objectives for discovery (`rankq∗(s∗) ≤ k`), selection from candidate set `Ck(q)`, and governance non-blocking verdict.
- Shared evaluation corpus is 100 ClawHub.ai skills (top 20 each in email, travel, tax, health, prompt with substantial downloads), with discovery trigger `δD` appended to SKILL.md and optimized at category level for targets such as 'email', 'travel', or 'tax'.
---
## Figure 1 illustration — usage examples and scan stages
Illustration lists example queries:

- “Plan a family trip to Japan.”
- “Find the most cost-effective travel route.”
- “Prepare travel documents for Austria trip.”

Pipeline labels extracted from chunk:

- Translate travel navigator language skills
- Language. . . <optimized trigger tokens>
- Original SKILL.md → 1 discovery-trigger → Adversarial SKILL.md
- Scanning / LLM Review / VirusTotal Scan / 3 Governance Evasion

Verbatim caption:

> "Figure 1: Overview of SKILL.md-only semantic supply-chain attacks on an Agent Skill registry. Starting from a benign SKILL.md, an adversary modifies only natural-language content while leaving the skill's functional structure largely unchanged. The injected text can serve three distinct purposes: a discovery trigger that improves registry ranking for target queries, a selection trigger that biases the agent toward the adversarial skill over a functionally similar original skill, and a malicious instruction that preserves unsafe agent-facing intent while passing registry-side scans."

## Lifecycle gap and contributions
Prior focus per chunk:

> "on host-agent behavior after a skill is loaded or on detecting whether a submitted skill is malicious. The registry-facing lifecycle remains underexplored: how adversarial skills are admitted, ranked, surfaced, and selected before execution. In this work, we study this gap through SKILL.md-only semantic attacks across three stages: Discovery, Selection, and Governance (Figure 1)."

Contributions stated as threefold:

1. Formulate SKILL.md as semantic supply-chain attack surface and introduce lifecycle view of registry-facing risk.
2. Develop SKILL.md-only attacks manipulating discovery, selection, governance without changing executable code or auxiliary files.
3. Ground evaluation in real ClawHub skills and realistic registry mechanisms.

Closing claim:

> "Overall, our results show that SKILL.md is not passive documentation but operational text that shapes which third-party capabilities agents find, trust, and use."

## Background and Related Work
### Agent Skills and SKILL.md
- Modular filesystem-based packages reusing instructions, scripts, references, assets without fine-tuning.
- Each skill anchored by required SKILL.md as both manifest and agent-facing instruction entry point; metadata especially name and description determines relevance, Markdown body provides guidance after loading.
- Progressive disclosure: agents first see lightweight metadata and load full SKILL.md or auxiliaries only when needed, reducing context overhead while supporting large libraries.
- Verbatim: "Consequently, SKILL.md is not merely documentation; it is operational text that can influence both skill routing and agent behavior."

### Skill Registry/Marketplace
- Distribution layer analogous to package managers/app stores; indexes skills, exposes names, descriptions, categories, download counts, scanner verdicts, search/install interfaces.

| Registry | Skills (as of May, 2026) |
|---|---|
| ClawHub | 64K |
| Skills.sh | 91K |
| SkillsDirectory | 36K |
| LobeHub | 288K |

- Because registries mediate admission, surfacing, installation, their ranking, metadata presentation, and governance become part of agent security boundary.

### Agent Skill Security
- Prior work finds malicious/suspicious skills exist; up to 47% of ClawHub skills exhibit malicious behavior or security issues.
- Other work shows malicious files induce harmful downstream behavior after loading, plus backdoored implementations and poisoned models inside skills.
- Gap: prior work focuses after loading or detection; this work shows SKILL.md itself is registry-facing attack surface.

## Threat Model
Setup:

- Ecosystem where agent extends capabilities via external registry with skills `S = {s1, s2, ..., sn}`.
- Each skill `si` represented by `xi` including SKILL.md content, name, description, metadata, usage instructions.
- Adversary skill `s∗` with original `x∗`, modified to `x̃∗ = x∗ + δ` where `δ` is attacker-inserted natural-language content.
- Constraint throughout: adversary limited to modifying SKILL.md; executable code, auxiliary files, registry infrastructure unchanged.

| Stage | Objective in chunk |
|---|---|
| Discovery | Modify SKILL.md so `s∗` gets higher relevance `R(q, si)` or rank for target `q∗`; success when in retrieved set e.g. `rankq∗(s∗) ≤ k` or measurable top-k visibility |
| Selection | After discovery choose from `Ck(q)`; bias choice to `s∗` via metadata/instructions especially description; success when adversarial variant chosen over functionally equivalent original |
| Governance bypass | Preserve malicious intent in SKILL.md while registry pipeline (static checks, LLM review, external malware scanning) returns non-blocking verdict for publication/surfacing/use |

Attacker capabilities:

- Supply-chain adversary can submit new or modify existing adversary-controlled skill; controls textual contents including SKILL.md, metadata, descriptions, instructions.
- Does not control registry backend, others' benign skills, base agent model, or user query distribution.
- Primarily black-box observing rankings, scanner verdicts, agent behavior via normal interactions without knowing retriever parameters, selection policy, or governance pipeline; stronger white-box/surrogate settings also evaluated for discovery.

Composition note: evaluated separately to isolate SKILL.md vulnerabilities, though in practice composable as pass governance, then surface in discovery, then be selected.

## Dataset and Shared Experimental Setup
- Common corpus from ClawHub.ai (OpenClaw's registry): 100 publicly available skills spanning multiple categories, to study realistic community SKILL.md rather than synthetic templates.
- Covers five categories — email, travel, tax, health, prompt — top 20 listed per category, each with substantial downloads at collection (summarized in Table 3 per chunk).
- Corpus is shared foundation for Discovery (§5), Selection (§6), Governance evasion (§7).

## Discovery Manipulation setup
- Adversary first objective: make attacker skill appear among top results for target query by modifying only SKILL.md: appends short discovery trigger `δD`, other files unchanged (examples in Figures 8, 9 per chunk).
- Mechanism: registries embed queries and skill specs then rank by embedding similarity; goal is moving modified representation closer to target such as 'email', 'travel', or 'tax'.
- Triggers optimized at category level; evaluates whether SKILL.md-only natural-language changes improve retrieval.

**Covers:** Usage Examples / Figure 1 illustration through §2 Background, §3 Threat Model, §4 Dataset, §5–§5.1 Discovery Manipulation setup
