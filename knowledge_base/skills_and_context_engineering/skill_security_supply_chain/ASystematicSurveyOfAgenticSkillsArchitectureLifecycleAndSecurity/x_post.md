> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# A Systematic Survey of Agentic Skills: Architecture, Lifecycle, and Security — X post

## Post
Interesting read on agent skills from Badhe et al., survey authors, saying curation beats size.
Methods saved as files, loaded on demand.
My take: small private beats big open.
80% of 49,943 OpenClaw skills deviate from docs.
Still install random skills?
https://arxiv.org/abs/2608.29596v2

## Long version
Interesting read on agent skills from Badhe et al., survey authors, saying curation beats size.
Methods saved as files outside the model, loaded only when needed, no retraining.
My take: small private beats big open. I would trial a gated library first.
Oracle helps, open fails.
SkillsBench, 87 tasks in 8 domains, lifts when force-loaded, but open-pool retrieval fails on noise.
Metadata-only indexing drops routing 31-44% at 80K skills, full text matters.
80% of 49,943 OpenClaw skills deviate from docs.
Why add more skills before fixing retrieval and vetting?
https://arxiv.org/abs/2608.29596v2

## Reply
Badhe et al., arXiv Sep 2026

## Media
Table 8 — eleven defenses across pre-admission static audit, runtime guardrails, and marketplace governance

## Why this angle
The survey's core idea is that skills externalize know-how as load-on-demand files across a nine-stage lifecycle, carried by the post's line "saying curation beats size".
Chose "small private beats big open" with the 80% OpenClaw deviate number because the verdict says trial one curated library and quarantine open registries, and that number carries the take for non-experts.
Skipped routing math, DAG repair, and co-evolution details because they serve the take less directly than retrieval quality and vetting.
