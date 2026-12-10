[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Per-task Pass@3: paper-anonymizer, pedestrian-traffic-counting and more (Figures 7–8)
**In one sentence:** Per-task Pass@3 heatmaps (red=fail, blue=success) show explicit LLM preselection keeps many tasks blue/stable as irrelevant skills grow while the full metadata list still fits, whereas embedding RAG stays feasible at 10,000 skills but yields mixed outcomes and hybrid preselection reduces variance via a more diverse candidate pool.
## Key points
- Pass@3 is encoded as red=fail and blue=success in per-task heatmaps over added irrelevant skills.
- Compared with Naive exposure, many rows in Figure 7 (LLM preselection) remain blue or light blue as the skill library grows.
- Explicit routing stabilizes task success when the full metadata list still fits in context.
- At scale, rows often turn light red or red as irrelevant skills are added (the Naive/implicit contrast to Figure 7).
- Embedding RAG (Figure 8) is feasible at the 10k scale but shows mixed colors across tasks.
- Mixed RAG colors mean semantic retrieval alone misses some task-specific skill combinations.
- Figures 8 and 9 focus on the scalable retrieval-based setting, distinct from the full-metadata-list preselection setting.
- Hybrid preselection reduces some RAG variance by constructing a more diverse candidate pool before final selection.
---
## Figure 7: Per-task Pass@3 for LLM preselection
**Covers:** Figure 7 heatmap (tasks incl. paper-anonymizer, pedestrian-traffic-counting, econ-detrending-correlation; x-axis Added irrelevant skills 0 / 10 / 100 / 1k / 10k)

| Element | Value from chunk |
|---|---|
| Metric | Pass@3 (red=fail, blue=success) |
| Example row labels | paper-anonymizer, pedestrian-traffic-counting, econ-detrending-correlation, pg-essay-to-audiobook, quantum-numerical-simulation, r2r-mpc-control, react-performance-debugging, reserves-at-risk-calc, scheduling-email-assistant, sec-financial-report, setup-fuzzing-py, shock-analysis-demand, shock-analysis-supply, suricata-custom-exfil, syzkaller-ppdev-syzlang, taxonomy-tree-merge, threejs-to-obj, travel-planning, trend-anomaly-causal-inference, video-silence-remover, virtualhome-agent-planning, xlsx-recover-data, exoplanet-detection-period, invoice-fraud-detection, video-filler-word-remover, earthquake-phase-association, fix-erlang-ssh-cve, flink-query, seismic-phase-picking, court-form-filling, enterprise-information-search, exceltable-in-ppt, financial-modeling-qa, find-topk-similiar-chemicals, fix-build-agentops, fix-build-google-auto, fix-druid-loophole-cve, gh-repo-analytics, glm-lake-mendota, jax-computing-basics, jpg-ocr-stat, lab-unit-harmonization, latex-formula-extraction, manufacturing-equipment-maintenance, mars-clouds-clustering, organize-messy-files |
| X-axis | Added irrelevant skills: 0, 10, 100, 1k, 10k |
| Color scale markings | 0, 20, 40, 60 |

Verbatim quotes:

> "Figure 7: Per-task Pass@3 for LLM preselection."

> "Compared with Naive exposure, many rows remain blue or light blue as the skill library grows, showing that explicit routing stabilizes task success when the full metadata list still fits in context."

> "Figure 7 shows the complementary result from the main text: when the full metadata list still fits, explicit LLM preselection keeps many of those rows more stable."

## Figure 8: Per-task Pass@3 for embedding RAG and scalable retrieval context
**Covers:** Figure 8 heatmap plus text pointing to Figures 8 and 9 (scalable retrieval-based setting; 10,000-skill scale)

Verbatim quotes:

> "Figure 8: Per-task Pass@3 for embedding RAG. RAG is feasible at the 10k scale, but the mixed colors show that semantic retrieval alone misses some task-specific skill combinations."

> "Figures 8 and 9 focus on the scalable retrieval-based setting. RAG remains feasible at 10,000 skills but produces more mixed task-level outcomes; hybrid preselection reduces some of this variance by constructing a more diverse candidate pool before final selection."

> "scale often turn light red or red as irrelevant skills are added."
