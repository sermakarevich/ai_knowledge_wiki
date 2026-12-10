[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Harbor: A Framework for Evaluating Agents in Container Environments
**In one sentence:** This chunk provides only the bibliographic entry for Harbor — "a framework for evaluating and optimizing agents and models in container environments" — followed by unrelated reference entries and Appendix A on the SkillsBench skill-ecosystem snapshot, with no description of Harbor's mechanisms or benchmark results.
## Key points
- The chunk's only factual claim about Harbor is the citation: "Harbor Framework Team. Harbor: A framework for evaluating and optimizing agents and models in container environments. https://github.com/harbor-framework/harbor, 2026."
- The chunk does not describe how Harbor runs evaluations, what container setup it uses, or how SkillsBench uses it; no Harbor methods, numbers, or findings appear in this chunk.
- The ecosystem snapshot reports "234,896 direct GitHub/source Skills, 1,773,213 marketplace Skills, and 5,891 partner Skills, yielding 2,014,000 source-partitioned Skills (deduplicated within each source, then summed across partitions)."
- That 2,014,000 total is described as "a renewal of an earlier 37k-Skill snapshot taken in January 2026" with growth "by more than an order of magnitude in the intervening months."
- For structural statistics, the authors "further cloned 767,430 Skill bundles whose source repositories were still reachable," with the remainder uncloned due to "deleted/private repositories, partner/marketplace records without cloneable source, or repositories that failed to fetch within retry limits."
- Figure 6 temporal dynamics state daily additions "peaking at 33,692 Skills on 2026-04-07" with the "First ≥ 100-Skill day (2025-10-16)," and 153 pre-2025-10-16 timestamped Skills treated as artifacts of `pushed_at` rather than real creation activity.
---
## Bibliographic entry for Harbor
> "Harbor Framework Team. Harbor: A framework for evaluating and optimizing agents and models in container environments. https://github.com/harbor-framework/harbor, 2026."

No further Harbor details (architecture, container environment, optimization procedure) are present in this chunk.

## Appendix A — Skill Ecosystem Analysis (as appearing in this chunk)
> "To contextualize SKILLSBENCH within the broader landscape of agent augmentation, we analyze the same construction snapshot reported in Figure 2: 234,896 direct GitHub/source Skills, 1,773,213 marketplace Skills, and 5,891 partner Skills, yielding 2,014,000 source-partitioned Skills (deduplicated within each source, then summed across partitions). When an analysis requires repository-level timestamps or cloned files, we report the reachable sample size explicitly while keeping 2,014,000 as the ecosystem-wide count."

### A.1 Data Collection (verbatim claims)
> "We aggregate Skills from direct GitHub/source discovery, marketplace records, and partner inventories. Each entry records name, description, author, url, source partition, and, when available, the upstream repository pushed_at timestamp."

> "Summed across these source partitions (after deduplicating within each), the construction snapshot contains 2,014,000 source-partitioned Skills. This is a renewal of an earlier 37k-Skill snapshot taken in January 2026; the corpus has grown by more than an order of magnitude in the intervening months."

> "For per-Skill structural statistics (size, file count, extension mix), we further cloned 767,430 Skill bundles whose source repositories were still reachable; the remaining entries either point to deleted/private repositories, partner/marketplace records without cloneable source, or repositories that failed to fetch within retry limits."

| Partition | Count (source-partitioned) |
|---|---|
| Direct GitHub/source Skills | 234,896 |
| Marketplace Skills | 1,773,213 |
| Partner Skills | 5,891 |
| Total (summed across partitions) | 2,014,000 |
| Cloned bundles (reachable repos) | 767,430 |
| Earlier snapshot (January 2026) | 37,000 |

### Figure 6 — Temporal dynamics (verbatim claims)
> "Figure 6: Temporal dynamics of Skill creation in the timestamped portion of the 2,014,000-Skill construction snapshot. The window starts at 2025-09-03 to provide a pre-launch baseline. Daily additions (bars, left axis) climb through late 2025 and surge through Q1 2026, peaking at 33,692 Skills on 2026-04-07. The first day with ≥100 new Skills is 2025-10-16; the 153 Skills with timestamps before that date are likely artifacts of pushed_at reflecting the upstream repo's last push (which can be backdated or simply inherited from a stale repo that later received a SKILL.md) rather than the Skill's actual creation time, so the pre-launch tail should not be read as evidence of real activity before the launch."

| Figure 6 datum | Exact value from chunk |
|---|---|
| Window start | 2025-09-03 |
| First day with ≥100 new Skills | 2025-10-16 |
| Peak day | 2026-04-07 with 33,692 Skills |
| Pre-launch timestamped Skills | 153 Skills with timestamps before 2025-10-16 |

**Covers:** Chunk 06-harbor-framework-team-harbor-a-framework (reference-list pages 10–12 and Appendix A / A.1 with Figure 6); no Harbor framework mechanics beyond the one-sentence citation are present in this chunk.
