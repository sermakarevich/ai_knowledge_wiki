[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Skill Knowledge Representation: Types and Forms
**In one sentence:** From 83 audit skills the authors derive structural scale statistics and induce 703 raw knowledge items into 15 representation forms grouped into 5 knowledge types, finding skills are lightweight and instruction-centric.
## Key points
- Analysis starts from a curated corpus of 83 skills, deriving structural characteristics via corpus-level statistics and four content-level dimensions via bottom-up open coding of skill contents.
- SKILL.md has mean 1,810 tokens / 189 lines and median 1,281 tokens / 120 lines (min 96 tokens / 8 lines; max 9,854 tokens / 860 lines), aligning with the best practice of keeping core instructions under 500 lines.
- Overall artifact size averages 121 KB across 16 files but medians are only 25.43 KB with 3 files (min 2 KB / 1 file; max 4 MB / 467 files), indicating mostly lightweight packaging units.
- Supporting resources favor documentation over code: references appears in 44 skills, templates in 16, scripts in 9, while agents and assets appear only rarely under the Open Agent Skills Standard.
- From the 83 skills the authors extract 703 raw knowledge items, induce 15 fine-grained representation forms (RFs), then abstract them into 5 higher-level knowledge types (KTs) by audit-oriented function.
- Most common representation forms by skill count are RF02 heuristic / detection rule (68), RF01 checklist (65), RF04 taxonomy / catalog (61), RF03 code example / snippet pair (52), RF05 report / finding template (44), and RF06 reference table / lookup (41).
- Rarest forms are RF12 formula / calculation model (5) and RF07 decision matrix / routing table (6), with mid-range forms including RF11 scoring rubric (36), RF08 workflow / procedure (24), RF09 attack narrative / threat model (21), RF10 test case / PoC template (21), RF14 schema / structured data format (19), RF13 case study / incident corpus (12), and RF15 template / scaffold (11).
---
## Analysis pipeline (Fig. 3)
**Covers:** Fig. 3 pipeline; Anthropic design questions; RQ1.1–RQ1.5 framing; agent-assisted coding method

> Fig. 3: Pipeline for analyzing the design of audit skills.

Guided by Anthropic's skill design guideline [16], which asks developers to consider four questions:

> 1) What does a user want to accomplish? 2) What multi-step workflows does this require? 3) Which tools are needed (built-in or MCP)? 4) What domain knowledge or best practices should be embedded?

These motivate four content-level dimensions:

- knowledge representations (RQ1.2)
- tool dependencies (RQ1.3)
- workflow designs (RQ1.4)
- vulnerability coverage (RQ1.5)

Method stated in chunk:

- Start from the curated corpus of 83 skills.
- Derive structural characteristics through corpus-level statistics.
- Analyze the four content-level dimensions through bottom-up open coding of skill contents.
- Use an agent to incrementally read each skill repository and extract grounded observations, which avoids one-shot classification over large multi-file repositories and reduces context dilution.
- Then perform AI-assisted analysis for each dimension, including taxonomy induction, category assignment, and structural profiling.
- GPT-5.4 serves as the primary analysis model, while Claude Opus 4.6 independently reviews intermediate outputs and requests revisions when needed.
- Cap the review loop at 15 rounds and manually adjudicate any remaining ambiguous cases.

## RQ1.1 Structural characteristics (Table II)
**Covers:** Table II scale statistics; Finding 1

Table II: Scale statistics of audit skills:

| Scale Metric | Mean | Median | Minimum | Maximum |
|---|---|---|---|---|
| SKILL.md Token Count | 1,810 | 1,281 | 96 | 9,854 |
| SKILL.md Line Count | 189 | 120 | 8 | 860 |
| Overall Artifact Size | 121 KB | 25 KB | 2 KB | 4 MB |
| Total File Count | 16 | 3 | 1 | 467 |

Text adds precision that median artifact size is only 25.43 KB with 3 files.

Verbatim finding:

> Finding 1. Audit skills are mostly lightweight and instruction-centric. On average, a skill contains 189 lines in its SKILL.md, spans 16 files, and occupies 121 KB.

Interpretation given in chunk: median SKILL.md of 120 lines and 1,281 tokens indicates most skills remain relatively concise and align with the recommended best practice of keeping core instructions under 500 lines [9].

## Supporting resource organization (Fig. 4)
**Covers:** Open Agent Skills Standard layout; references / templates / scripts counts

- Under the Open Agent Skills Standard [9], SKILL.md serves as the primary executable specification, while additional directories provide optional supporting resources.
- Among these, references is the most common bundled directory category, appearing in 44 skills, followed by templates (16) and scripts (9).
- Categories such as agents and assets appear only rarely.
- Overall, the ecosystem shows a clear preference for augmenting core prompts with reusable audit experience, reference materials, and lightweight workflow scaffolding, rather than with deeply modular codebases or large executable infrastructures.

## RQ1.2 Knowledge representation (KT / RF taxonomy)
**Covers:** 703 items; 15 RFs; 5 KTs; RF #Skills counts

Procedure stated in chunk:

> From the 83 skills, we extract 703 raw knowledge items and induce 15 fine-grained representation forms (RFs) as a grounded taxonomy of knowledge representation. We then assign the raw items to these RFs and summarize their distribution. To capture how audit knowledge is organized for use, we abstract these RFs into five higher-level knowledge types (KTs) according to the audit-oriented function they serve.

Extracted KT / RF / #Skills pairs as laid out in the chunk figure text (layout garbled, counts verbatim):

| Knowledge Type | Representation Form | #Skills |
|---|---|---|
| KT01 Procedural Knowledge | RF01 checklist | 65 |
| KT01 Procedural Knowledge | RF08 workflow / procedure | 24 |
| KT01 Procedural Knowledge | RF10 test case / PoC template | 21 |
| KT01 Procedural Knowledge | RF15 template / scaffold | 11 |
| KT02 Heuristic Knowledge | RF02 heuristic / detection rule | 68 |
| KT02 Heuristic Knowledge | RF07 decision matrix / routing table | 6 |
| KT02 Heuristic Knowledge | RF11 scoring rubric / evaluation rule | 36 |
| KT02 Heuristic Knowledge | RF12 formula / calculation model | 5 |
| KT03 Conceptual Knowledge | RF04 taxonomy / catalog | 61 |
| KT03 Conceptual Knowledge | RF09 attack narrative / threat model | 21 |
| KT04 Exemplified Knowledge | RF03 code example / snippet pair | 52 |
| KT04 Exemplified Knowledge | RF13 case study / incident corpus | 12 |
| KT05 Artifact / Reporting Knowledge | RF05 report / finding template | 44 |
| KT05 Artifact / Reporting Knowledge | RF06 reference table / lookup | 41 |
| KT05 Artifact / Reporting Knowledge | RF14 schema / structured data format | 19 |

Note: chunk layout is OCR-garbled around the KT/RF figure, so KT-to-RF grouping above follows the KT labels adjacent to each RF line; all RF names and #Skills counts are verbatim from the chunk.

**Covers:** Fig. 3; Table II (RQ1.1 structural scale); Fig. 4 resource organization; RQ1.2 KT/RF taxonomy; Finding 1
