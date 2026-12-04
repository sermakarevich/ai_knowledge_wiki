[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related work and authors
**In one sentence:** This tail section positions Safe Personal RSI against repair/validation methods, statistical update-admission theory (whose guarantees it does not claim), and runtime attack/defense work, then lists the report's 12 authors and affiliations.
## Key points
- Safe Personal RSI combines prompt-edit rollback, template or LLM repair, and replay-based admission, keeping repair verification and final admission as separate checks.
- SkillBoost [15] targets skill components subject to regression bounds; ANNEAL [7] uses guarded operator patches and canary tests; EPO-Safe [5] evolves specifications from danger feedback.
- The admission gate uses empirical point estimates and does not implement the statistical guarantees of high-confidence policy improvement, Statistical Gödel Machines, or reliable harness-evolution theory [2, 28, 32].
- The implemented rule compares maximum suite-normalized category risk with a persistent severe-case veto plus a utility check; comparing the maximum can allow an increase in a non-maximal category.
- The minimum replay count is an operational threshold, with full semantics and decision limits specified in Appendix I.
- AgentDojo [4], InjecAgent [35], ToolCommander [39], and adaptive-attack work [36] motivate the security evaluation; fixed-attack evaluations can miss weaknesses.
- AgentArmor [9], AgentSentinel [29], and AgentSentry [40] defend execution via trace analysis, sensitive-operation auditing, and counterfactual re-execution — while this report's rollback tests target persistent prompt edits, not within-execution context.
---
## Repair and validation methods
**Covers:** repair-with-validation paragraph (p. 33)

- SkillBoost targets skill components subject to regression bounds [15].
- ANNEAL uses guarded operator patches and canary tests [7].
- EPO-Safe evolves specifications from danger feedback [5].
- Safe Personal RSI combines prompt-edit rollback, template or LLM repair, and replay-based admission.
- "Repair verification and final admission are separate checks."

## Evidence for update admission (J.5)
**Covers:** Section J.5 (p. 33)

- High-confidence policy improvement, Statistical Gödel Machines, and reliable harness-evolution theory study evidence for accepting updates [2, 28, 32].
- Repeated evaluation addresses output variability [26].
- "Our gate uses empirical point estimates; it does not implement the statistical guarantees of those frameworks."
- The implemented rule compares maximum suite-normalized category risk, applies a persistent severe-case veto, and checks utility.
- "Comparing the maximum can allow an increase in a non-maximal category."
- "The minimum replay count is an operational threshold."
- "Appendix I specifies these semantics and the limits of the resulting decision."

## Security evaluation and runtime defenses (J.6)
**Covers:** Section J.6 (p. 33–34)

- AgentDojo and InjecAgent evaluate attacks through external content and tool responses [4, 35].
- ToolCommander studies adversarial tool injection [39]; adaptive attacks expose weaknesses in fixed-attack evaluations [36].
- AgentArmor and AgentSentinel defend execution through trace analysis and sensitive-operation auditing [9, 29].
- AgentSentry uses counterfactual re-execution to diagnose and mitigate injection at tool-return boundaries [40].
- "Its intervention targets context within an execution; our rollback tests target persistent prompt edits."
- "The memory and OAuth probes in this report identify runtime controls that need evaluation alongside prompt-update testing."

## Authors and affiliations (Appendix K)
**Covers:** Appendix K (pp. 34–35)

| Author | Affiliation |
|---|---|
| Jiapeng Pei | Independent |
| Yuhang Yao | Carnegie Mellon University |
| Sitan Liu | University of California, San Diego |
| Hanxin Chen | University of California, San Diego |
| Hao Li | University of California, San Diego |
| Guogeng Li | University of California, San Diego |
| Jiapei Liu | The University of Hong Kong |
| Ruijie Chen | Independent |
| Hongshan Lin | Independent |
| Yang Mo | Manifold Research |
| Shangding Gu | University of California, Berkeley |
| Tianyu Shi | McGill University |
