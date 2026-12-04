> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Write-decision composition: UPDATE+DELETE are rare and disabling mutation does not hurt
**In one sentence:** Mem0 proposes UPDATE+DELETE in only 4.39% of LoCoMo and 2.46% of LongMemEval write decisions (1.90% and 1.34% effective), replacing UPDATE with ADD and DELETE with NONE raises LoCoMo accuracy from 67.36% to 69.42%, and phase-visible MEME readers resolve cascades and invalidation from raw evidence — motivating RAW-RAG as a diagnostic baseline.
## Key points
- On LoCoMo (n=33,902 write decisions), UPDATE+DELETE is 4.39% (UPDATE 3.39%, 1,148; DELETE 1.01%, 341), versus ADD 17.13% (5,806) and NONE 78.48% (26,607).
- On LongMemEval (n=428,858 write decisions), UPDATE+DELETE is 2.46% (UPDATE 2.30%, 9,864; DELETE 0.16%, 665), versus ADD 24.51% (105,093) and NONE 73.04% (313,236).
- Many proposed updates are duplicates or malformed; effective mutations, defined as persisted text-changing updates or deletions, are only 1.90% (LoCoMo) and 1.34% (LongMemEval) of all decisions.
- Per-conversation proposed mutation rates have median 4.32% range [3.21, 5.82] on LoCoMo and median 2.41% range [0.59, 4.42] on LongMemEval (n=500); dashed means are decision-weighted and rates are relative to all emitted decisions.
- Replacing UPDATE with append-only ADD and DELETE with NONE raises LoCoMo accuracy from 67.36% to 69.42% overall (+2.06), without reducing any category score (Category 5 adversarial excluded).
- On MEME with phase-visible chronological evidence eliminating retrieval errors, DeepSeek-V4-Flash reaches 82.32% on cascades and 91.54% on invalidation, showing difficult transitions can be resolved from sufficient raw evidence.
- RAW-RAG is defined as naive RAG over raw history using only dense retrieval and cross-encoder reranking, and it ranks first among the compared memory systems in six of seven benchmark–model settings across four benchmarks.
---
## Figure 2: Mem0 proposes few mutations, and fewer take effect
**Covers:** Figure 2 caption and write-action distributions

Top — write-action distributions:

| Dataset | n | UPDATE+DELETE | UPDATE | DELETE | ADD | NONE |
|---|---|---|---|---|---|---|
| LoCoMo | 33,902 | 4.39% | 3.39% (1,148) | 1.01% (341) | 17.13% (5,806) | 78.48% (26,607) |
| LongMemEval | 428,858 | 2.46% | 2.30% (9,864) | 0.16% (665) | 24.51% (105,093) | 73.04% (313,236) |

Bottom — per-conversation proposed and effective mutation rates on LoCoMo (left) and LongMemEval (right):

- LoCoMo: proposed median 4.32%, range [3.21, 5.82].
- LongMemEval (n=500, conversation rank by proposed rate): proposed median 2.41%, range [0.59, 4.42].
- Verbatim caption: "Figure 2 | Mem0 proposes few mutations, and fewer take effect. Top: write-action distributions. Bottom: per-conversation proposed and effective mutation rates on LoCoMo (left) and LongMemEval (right)."
- Verbatim method note: "Dashed lines: decision-weighted means. Rates are relative to all emitted decisions."

## Audit: how often memory tasks involve dynamic changes
**Covers:** Introduction diagnostics — Mem0 audit and effective mutations

- Verbatim: "We first audit Mem0 on all LoCoMo conversations and all 500 LongMemEval examples. UPDATE and DELETE together account for only 4.39% of the 33,902 write decisions on LoCoMo and 2.46% of the 428,858 write decisions on LongMemEval (Figure 2); many proposed updates are duplicates or malformed."
- Verbatim definition and result: "Effective mutations, defined as persisted text-changing updates or deletions, account for only 1.90% and 1.34% of all decisions."

## Table 1: ADD/NONE-only policy improves LoCoMo accuracy
**Covers:** Table 1 — Mem0 full mutation policy vs ADD/NONE-only policy

Verbatim header: "Table 1 | LoCoMo accuracy for Mem0 [4] under the full mutation policy and an ADD/NONE-only policy. Category 5 adversarial questions are excluded. ∆: ADD/NONE minus full."

| Category | Full policy | ADD/NONE only | ∆ |
|---|---|---|---|
| Multi-hop | 63.24 | 64.66 | +1.42 |
| Temporal | 49.74 | 53.06 | +3.32 |
| Open-domain | 53.47 | 60.42 | +6.94 |
| Single-hop | 77.05 | 78.28 | +1.23 |
| Overall | 67.36 | 69.42 | +2.06 |

- Verbatim finding: "Replacing UPDATE with append-only ADD and DELETE with NONE raises LoCoMo accuracy from 67.36% to 69.42%, without reducing any category score (Table 1)."
- Verbatim conclusion: "Explicit mutation provides no accuracy gain in this configuration."

## Table 2: MEME phase-visible oracle accuracy
**Covers:** Table 2 — MEME exact recall, aggregation, tracking, deletion, cascade, invalidation tasks

Verbatim header: "Table 2 | MEME phase-visible oracle accuracy (%). Overall is the six-task macro-average."

| Task | GPT-4o-mini | DeepSeek-V4-Flash | Qwen3.5-35B-A3B |
|---|---|---|---|
| ER | 98.00 | 99.00 | 97.00 |
| Agg | 47.00 | 63.00 | 56.00 |
| Tr | 81.00 | 92.00 | 89.00 |
| Del | 39.00 | 86.00 | 46.00 |
| Cas | 1.83 | 82.32 | 39.63 |
| Abs | 36.15 | 91.54 | 93.85 |
| Overall | 50.50 | 85.48 | 70.25 |

- Verbatim setup: "Readers receive the evidence available at the queried phase in chronological order, eliminating retrieval errors but still requiring them to resolve state changes."
- Verbatim context: "MEME, which includes exact recall, aggregation, tracking, deletion, cascade, and invalidation tasks."
- Verbatim result: "DeepSeek-V4-Flash reaches 82.32% on cascades and 91.54% on invalidation (Table 2)."
- Verbatim qualification: "Performance varies substantially across readers, but these results show that difficult transitions can be resolved from sufficient raw evidence."
- Verbatim synthesis: "Together, these diagnostics suggest that capable readers can often resolve changing states directly from raw evidence."

## Contributions and RAW-RAG framing in this chunk
**Covers:** Introduction — RAG objections, prior-baseline review, contributions

- Verbatim motivation: "RAG is often considered insufficient for long-term memory [33, 41, 57]. Two common objections to raw-history retrieval motivate our investigation."
- Verbatim conceptual objection: "RAG is commonly associated with static corpora, whereas long-term interactions involve superseded facts, deletions, and dependent state changes. Can retrieving history suffice without explicitly maintaining current state?"
- Verbatim empirical concern: "prior evaluations report RAG trailing agentic memory systems [4, 5, 53]."
- Verbatim baseline review: "To examine the empirical concern, we review 14 prior works and identify coarse retrieval units, restricted retrieval depth, or absent reranking in several evaluated baselines (Appendix E)."
- Verbatim baseline definition: "We introduce RAW-RAG as a diagnostic baseline: naive RAG over raw history, using only dense retrieval and cross-encoder reranking to select evidence for a reader [19, 32]."
- Verbatim ranking claim: "Across four benchmarks, this simple baseline ranks first among the compared memory systems in six of seven benchmark–model settings."
- Verbatim contributions:
  - "We challenge the presumed necessity of explicit memory mutation: capable readers can resolve dynamic states from sufficient raw history, and disabling mutation improves accuracy in the tested configuration."
  - "We establish RAW-RAG as a strong reference baseline, ranking first in six of seven settings across four benchmarks, showing that naive RAG matches or exceeds the compared agentic memory systems in most settings."
  - "We identify evidence access and relational completeness as key bottlenecks: retrieving answer values does not ensure sufficient supporting paths, and complete-store access does not close the gap to raw evidence."

**Covers:** Figure 2 write-decision composition + Introduction diagnostics (Mem0 audit, Table 1 ADD/NONE policy, Table 2 MEME oracle) + RAW-RAG diagnostic baseline framing
