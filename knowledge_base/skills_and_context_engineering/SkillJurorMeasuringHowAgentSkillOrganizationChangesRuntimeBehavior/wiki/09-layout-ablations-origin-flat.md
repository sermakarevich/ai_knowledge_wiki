> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Origin-flat Is a Flattening Ablation of the Original SkillsBench Layout
**In one sentence:** Origin-flat flattens the original SkillsBench layout and, whether viewed on the directly observed 56 multi-Skill tasks or the 82-task imputed accounting, ties Baseline on strict passes while using more tokens and cost per pass, so flattening alone does not explain the Progressive Disclosure strict-pass gain.
## Key points
- Origin-flat is a flattening ablation of the original SkillsBench layout, directly observed on the 56 tasks whose source layout contains multiple Skills.
- For the remaining 26 single-Skill tasks, flattening removes no source-layout distinction: the single source Skill collapses to the same accounting role as Baseline.
- Table 17 reports two views: the observed 56-task view is the direct ablation, while the 82-task imputed view combines observed Origin-flat rows with Baseline rows on the 26 single-Skill tasks.
- On the observed 56-task subset under strict reward, Origin-flat ties the comparable Baseline in strict passes (112/280 each) but uses more displayed tokens (0.37M vs 0.25M) and estimated cost per strict pass ($1.92 vs $1.52), with runtime 235/280 vs 219/280 and Min/pass 20.1 vs 21.7.
- In the 82-task accounting, Origin-flat again ties Baseline in strict pass count (172/410 each), with runtime 329/410 vs 313/410, Min/pass 19.1 vs 20.1, Tokens/pass 0.30M vs 0.22M, and Cost/pass $1.54 vs $1.28.
- The selected RQ4 translation patterns are supported by high-signal strata where outcome, efficiency, and process metrics move together: code/security tests (n=13), numeric tolerance (n=14), media processing (n=8), and optimization/control (n=12).
- Low-n domains, mixed data/document/finance groups, and all two-dimensional combinations are not foregrounded as main claims because they are useful diagnostics but less stable or would overstate precision.
---
## Origin-flat accounting views
**Covers:** origin / origin-flat layout ablation checks (Table 17, strict reward)

Table 17: Origin-flat accounting views under strict reward. Tokens/pass and Cost/pass use the same cache-adjusted protocol as Table 3.

| Condition | Accounting set | Strict pass | Runtime | Min/pass | Tokens/pass | Cost/pass | Role |
|---|---|---|---|---|---|---|---|
| Baseline | 56 observed | 112/280 | 219/280 | 21.7 | 0.25M | $1.52 | Comparable anchor for the multi-Skill subset. |
| Origin-flat | 56 observed | 112/280 | 235/280 | 20.1 | 0.37M | $1.92 | Direct flattening ablation used in Table 3. |
| Baseline | 82 primary | 172/410 | 313/410 | 20.1 | 0.22M | $1.28 | Main Baseline. |
| Origin-flat | 82 imputed | 172/410 | 329/410 | 19.1 | 0.30M | $1.54 | Observed 56-task Origin-flat rows plus Baseline values for the 26 single-Skill tasks. |

Verbatim findings:

- "The 82-task imputed view instead combines the observed Origin-flat rows with Baseline rows on the 26 single-Skill tasks."
- "This imputed view is an audit of layout accounting, not a new primary condition."
- "On the observed 56-task subset, Origin-flat ties the comparable Baseline in strict passes but uses more displayed tokens and estimated cost per strict pass."
- "In the 82-task accounting, Origin-flat again ties Baseline in strict pass count (172/410)."
- "Flattening the source layout alone does not explain the strict-pass gain attributed to Progressive Disclosure in the main RQ2 comparison."

**Covers:** origin / origin-flat layout ablation checks (Table 17)

## RQ4 support and exploratory strata
**Covers:** origin / origin-flat layout ablation checks (Tables 18–19)

Table 18: Selected RQ4 support strata used to motivate the four main translation patterns.

| Support stratum | n | Why selected |
|---|---|---|
| Code/security tests | 13 | Pass +20.0%, runtime +15.4%, minutes/pass -11.8, with process and outcome metrics moving in the same direction. |
| Numeric tolerance | 14 | Pass -11.4% despite higher uptake evidence, separating local uptake from final numeric alignment. |
| Media processing | 8 | Pass -12.5% and minutes/pass +129 with large fanout/helper increases. |
| Optimization/control | 12 | Runtime +25.0% and higher uptake evidence with remaining pass/runtime alignment risk. |

Table 19: Exploratory strata not foregrounded in the RQ4 main text.

| Not foregrounded | Reason |
|---|---|
| Data/document/office and finance | Often show conditional gains and high uptake, but runtime and cost are mixed; better treated as process/outcome trade-off evidence. |
| Small-n domains | Useful for audit completeness but too small for headline moderator claims. |
| All two-dimensional combinations | The cross-product of domain, workflow, validation, artifact, and cost variables is exploratory and would overstate precision. |

Verbatim framing:

- "The selected RQ4 translation patterns are supported by high-signal strata where outcome, efficiency, and process metrics move together."
- "Low-n domains and mixed data/document/finance groups are not used as main claims because their effects are useful diagnostics but less stable as population summaries."

**Covers:** origin / origin-flat layout ablation checks (Tables 18–19)
