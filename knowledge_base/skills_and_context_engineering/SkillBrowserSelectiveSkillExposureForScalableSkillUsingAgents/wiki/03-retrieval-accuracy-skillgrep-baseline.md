> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retrieval Accuracy and SkillGrep R@5 Baseline
**In one sentence:** Progressive disclosure degrades as more skill descriptions are exposed and static query-based retrieval recalls the gold skill poorly, so the paper argues for Selective Skill Exposure driven by the agent's current capability need.
## Key points
- Increasing the number of exposed skill descriptions (K) consistently reduces the agent's ability to load the required skill, measured by downstream accuracy and gold-skill loading rate (Gold Load).
- On MEDICALBENCH, Qwen3-8B's Gold Load decreases from 76.1 at K = 4 to 48.7 at K = 32, with accuracy dropping from 68.6 to 58.6 when only K changes.
- On THEOREM QA, Qwen3.6-Plus's Gold Load drops from 71.2 at K = 4 to 7.1 at K = 512.
- The degradation under fixed task instances, backbone model, and target skill reveals metadata-level context pollution: progressive disclosure reduces full-content exposure but does not provide scalable selective access.
- Under a fixed library size of K = 16 / N = 16, agent-side identification from candidate descriptions achieves near-perfect reliability, while SkillGrep static retrieval reaches only 31.7 Recall@5 on LOGIC BENCH and 32.1 on CHAMP.
- The gap shows stronger matching alone is insufficient because the original query may describe task context or final objectives rather than the intermediate capability needed during solving.
- Selective Skill Exposure is therefore formulated as: skill contents should be introduced according to the agent's current capability need, rather than through global metadata exposure or one-shot query-based retrieval.
---
## 3.1 Progressive Disclosure Does Not Eliminate Context Pollution
**Covers:** Section 3.1 and Figure 2

Figure 2 reports "Effect of scaling the number of exposed skill descriptions under progressive disclosure" for downstream accuracy and Gold Load versus # Skills (K) at 4, 16, 32, 64, and up to 512.

| Setting | K = 4 | K = 32 / 512 | Change |
|---|---|---|---|
| MEDICALBENCH, Qwen3-8B Gold Load | 76.1 | 48.7 at K = 32 | -27.4 |
| MEDICALBENCH, Qwen3-8B accuracy | 68.6 | 58.6 at K = 32 | -10.0 |
| THEOREM QA, Qwen3.6-Plus Gold Load | 71.2 | 7.1 at K = 512 | -64.1 |

> "Since only the number of exposed descriptions changes, this degradation reveals metadata-level context pollution: progressive disclosure reduces full-content exposure, but does not provide scalable selective access to large Skill repositories."

## 3.2 Static Retrieval May Misalign with Agent Needs
**Covers:** Section 3.2 and Table 1

Static retrieval uses "the original task query to identify relevant Skills before solving," tested against whether "this query adequately represents the procedural capability required by the agent."

Table 1 is described as "Comparison between agent-side gold-skill identification and static retrieval from the original task query under a skill library of size N = 16. GL denotes the gold-skill loading rate, and R@5 denotes Recall@5."

| Comparison at N = 16 / K = 16 | Result stated in chunk |
|---|---|
| Agent-side identification when models directly observe candidate Skill descriptions | "both models identify the gold Skill with near-perfect reliability" |
| SkillGrep Recall@5 on LOGIC BENCH | 31.7 |
| SkillGrep Recall@5 on CHAMP | 32.1 |

> "This gap indicates that stronger matching alone is insufficient: the original query may describe task context or final objectives rather than the intermediate capability needed during solving."
> "Thus, static retrieval bounds exposure size, but may expose Skills misaligned with the agent's current procedural need."

## 3.3 Design Implication: Selective Skill Exposure
**Covers:** Section 3.3 and Figure 3

> "Together, these observations show that scalable Skill access requires controlling how Skill contents enter the agent's context."
> "Progressive disclosure forces the agent to select Skills from an increasingly polluted metadata context, while static retrieval may preselect Skills from an initial query that does not reflect the capability need emerging during solving."
> "Furthermore, retrieved Skill contents should not be injected unconditionally when external support is unnecessary."
> "We therefore formulate Selective Skill Exposure: Skill contents should be introduced according to the agent's current capability need, rather than through global metadata exposure or one-shot query-based retrieval."
> "We instantiate this principle with SKILLBROWSER in the next section."

Figure 3 is captioned "Overview of SKILLBROWSER. A reusable Meta-Skill enables the agent to decide whether external procedural support is needed and, when necessary, formulate a retrieval intent for SKILLGREP. Only selected Skills are introduced into the agent–environment interaction loop."

**Covers:** Sections 3.1–3.3, Figure 2–Figure 3, Table 1 (retrieval accuracy results and SkillGrep R@5 baseline)
