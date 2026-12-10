> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The Causal Attribution Matrix as Diagnostic Lens
**In one sentence:** The causal attribution matrix reveals that over 90% of skills help on some tasks and hurt on others, so the curation bottleneck is matching skills to tasks at inference time rather than removing globally bad skills.
## Key points
- On the GPT-5.1 attribution (15 development tasks, 103 curated skills), over 90% of skills have a per-task causal range exceeding τsplit = 0.40.
- Only ~9% of skills have global scores near zero, and skills with uniformly positive or uniformly negative effects are effectively absent; the pattern holds qualitatively across all seven models (library sizes 71 to 126).
- Per-task masking dominates offline restructuring (+7.5 vs. +2.0 pp), because most skills are conditionally good or bad depending on the task.
- Masking is selective and causal: 96% of dropped skills are selective with mean pairwise Jaccard similarity of only 0.30, and dropped skills score worse than kept skills by a gap of 0.147 (Mann-Whitney p < 10−98).
- Direction matters: suppressing the most positively-scoring skills instead of the most negatively-scoring ones degrades performance by 4.7 pp, and 7 of 13 splits produce daughter variants with ≥ 0.05 systematic score divergence.
- Across 417 test_challenge tasks (GPT-5.1), masking suppresses a mean of 5.5 skills per task (5.3% of the library, SD 2.8) on 329 active tasks, with fallback to the full library on the remaining 88 tasks (21.1%).
- Figure 4 (40 most heterogeneous skills × 7 most informative development tasks) shows nearly every row contains both green (help) and red (harm) difference-in-means cells C[j, i], with skills with near-zero global C̄(j) but wide per-task ranges described as "the most dangerous."
---
## The matrix as diagnostic lens
**Covers:** §2.1 / §A.1, 15 development tasks × 103 curated skills (GPT-5.1)

> "The causal attribution matrix, introduced in §2.1 as a computational tool, doubles as a diagnostic lens, and what it reveals is, to our knowledge, a finding that no prior work on agent skill libraries has reported."

- Over 90% of skills have per-task causal range exceeding `τsplit = 0.40`, meaning "nearly every skill in the library helps on some tasks and hurts on others."
- The remaining ~9% of skills have global scores near zero; "skills with uniformly positive or uniformly negative effects are effectively absent."
- "The pattern is qualitatively similar across all seven models (library sizes range from 71 to 126)."
- "Figure 4 visualises this structure directly: nearly every row of the attribution matrix contains both green and red cells."
- Reframing claim:

> "The conventional assumption, implicit in all prior work, is that skills are either good or bad, and the curator's job is to separate the two. Our attribution reveals a different landscape: most skills are conditionally good or bad depending on the task, and the real challenge is determining when each skill should be active."

- Consequence: "This is why per-task masking dominates offline restructuring in the ablation (+7.5 vs. +2.0 pp): the bottleneck is not removing bad skills from the library, but matching skills to tasks at inference time."
- "Concrete examples of sign-reversing skills are provided in Appendix D."

## Six lines of outcome-level validation
**Covers:** §A.1, six tests; Appendix K Table 9

Per-cell permutation tests "lack adequate power at M = 12, which is precisely why outcome-level validation provides a more rigorous foundation":

| # | Test | Result in chunk |
|---|---|---|
| 1 | Masking diversity | 96% of dropped skills are selective (not universally dropped), mean pairwise Jaccard similarity 0.30, "ruling out a fixed pruning artefact" |
| 2 | Attribution alignment | Dropped skills score worse than kept skills on per-task attribution (gap = 0.147, Mann-Whitney p < 10−98) |
| 3 | Sign-reversing cases | e.g., vc-00109a: C̄ = +0.007 vs. Ĉ = −0.107, "the hallmark of causal heterogeneity" |
| 4 | Split separation | 7 of 13 splits produce daughter variants with ≥ 0.05 systematic score divergence |
| 5 | Reverse masking | Suppressing most positively-scoring instead of most negatively-scoring degrades performance by 4.7 pp, "confirming that the direction of the attribution, not mere context reduction, drives the gain" |
| 6 | Bootstrap sign stability | 71%/70% for positive/negative cells among top-26 heterogeneous skills, "well above the 50% chance baseline" |

## Masking behaviour (A.2)
**Covers:** §A.2, 417 test_challenge tasks (GPT-5.1)

- Suppresses an average of 5.5 skills per task (5.3% of the library) among the 329 tasks where masking is active, SD 2.8.
- On remaining 88 tasks (21.1%), fallback to the full library activates.
- Sets are highly task-dependent: "only 2 skills are suppressed on more than 80% of non-fallback tasks."
- Suppressed skills "consistently correspond to skills whose predicted causal scores are strongly negative on the nearest development tasks."
- Representative example Task 6474048_2 (coffee grinder from §1): "fails both without skills (incorrect dimension filtering) and with the full library (off-topic Spotify and side-effect-checking rules distract the agent). Per-task masking drops exactly these two irrelevant skills, and the agent succeeds."

## Limitations (A.3)
**Covers:** §A.3, τ-bench boundary and coverage

- "GPT-5.1's null result on τ-bench (62.6%→62.6%) highlights a boundary of context engineering."
- GPT-5.1 achieves 100% on read-only queries without any skill library, yet trails GPT-4.1 by over 10 pp on multi-step actions (exchange, modify); on breakdown: 100% read-only but only 56.7% on exchanges.
- Skill library curated on AppWorld transfers only partially to τ-bench conversational customer-service setting; GPT-5.1 with strongest internal priors is most sensitive to this domain gap.
- Claude Sonnet 4.5 confirms pattern on τ-bench (73.0%→73.0%); base 73.0% comparable to GPT-4.1 augmented result 73.9%.
- Attribution computed on M = 15 development tasks and extrapolated via nearest-neighbour weighting: test_normal mean cosine similarity to top-8 nearest development tasks 0.578 with 21.4% below 0.5; test_challenge 0.469 and 69.1%.
- "Despite limited coverage, the method gains +4.8 pp even in the lowest-coverage quartile of test_normal, supported by the structural fallback which activates on 21.1% of tasks."
- Split step "invokes LLM judgment," reintroducing subjectivity, bounded by limiting candidates and validating through development gate; fully measurement-driven splitting remains open.
- Framework assumes fixed skill library; online continuous addition would require incremental attribution updates.

## Operational templates bedrock (B)
**Covers:** §B, 5 AppWorld + 5 τ-bench templates

- "The five AppWorld templates and five τ-bench retail templates below are appended to every skill library as a protected bedrock layer. They are exempt from all modification and masking operations."
- Each instantiates one of five principles: "complete data collection before acting, verify intermediate state before proceeding, confirm before irreversible actions, resolve ambiguous entities from authoritative sources, and sequence dependent operations correctly."
- AppWorld: [tpl-00001] pagination (`while True` over page_index); [tpl-00002] data validation; [tpl-00003] safe complete_task; [tpl-00004] login + access token; [tpl-00005] cross-app identity resolution from phone contacts, never by name alone.
- τ-bench retail: [tpl-tb-001] item modification checklist; [tpl-tb-002] exchange item resolution (six-step); [tpl-tb-003] multi-order sequencing; [tpl-tb-004] status-gated action (pending for cancel/modify, delivered for return/exchange); [tpl-tb-005] confirmation protocol before destructive action.

## Figure 4 — Causal attribution matrix (C)
**Covers:** §C, Figure 4: top 40 skills by heterogeneity × 7 informative development tasks

> "Figure 4 visualises the causal attribution matrix for GPT-5.1 on AppWorld, restricted to the 40 most heterogeneous skills and the 7 most informative development tasks. Each cell encodes the difference-in-means causal score C[j, i] (Eq. 1): green indicates that including the skill improves task performance, red indicates harm."

- "The pervasive coexistence of green and red within nearly every row" is the visual signature.
- Figure caption details: sorted by heterogeneity H(sj) descending; centre shows H(sj) with dashed orange line at τsplit = 0.40; right shows global causal score C̄(j).
- "Skills with near-zero global scores but wide per-task ranges are the most dangerous, as they are invisible to any curation method that evaluates skills globally."
- Outcome-level validation (§A.1, Appendix K) "confirms this pattern reflects genuine task-dependent effects rather than sampling noise."

**Covers:** causal attribution matrix method introduced for per-skill contribution (§A.1–C, Figure 4; GPT-5.1, 15 tasks × 103 skills)
