[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 10 reports the per-bucket trajectory
**In one sentence:** Table 10 shows Haiku and Sonnet fail differently as the skill library grows — Haiku abandons skill use while Sonnet increasingly invokes the wrong skills — a contrast that underlies the decomposition pattern in Table 1.
## Key points
- Table 10 reports per-bucket trajectory shares as the skill library grows.
- On Haiku, "oracle only" (event o) collapses with library expansion.
- On Haiku, the displaced mass from event o goes almost entirely into "no skill invoked" (event n).
- On Haiku, the two mixed buckets stay small at every library size.
- Haiku's failure mode under expansion is therefore abandonment: it picks no skill rather than the wrong skill.
- On Sonnet, event o declines more gently and event n stays small.
- On Sonnet, the displaced mass goes into the two "mixed" sub-cases of event m, so its failure mode is wrong selection: it keeps invoking skills but increasingly the wrong ones.
- This per-model contrast underlies the decomposition pattern in Table 1.
---
## Per-bucket trajectory shares (Table 10)
**Covers:** Table 10: per-bucket trajectory breakdown

Table 10 reports the per-bucket trajectory shares. The two models exhibit qualitatively different transitions as the library grows.

On Haiku, "oracle only" (event o) collapses and the displaced mass goes almost entirely into "no skill invoked" (event n); the two mixed buckets stay small at every size.

> "Haiku's failure mode under expansion is therefore abandonment: rather than picking the wrong skill, the agent picks no skill."

On Sonnet, event o declines more gently, event n stays small, and the displaced mass goes into the two "mixed" sub-cases of event m.

> "Sonnet's failure mode is wrong selection: the agent keeps invoking skills, but increasingly the wrong ones."

This per-model contrast underlies the decomposition pattern in Table 1.
