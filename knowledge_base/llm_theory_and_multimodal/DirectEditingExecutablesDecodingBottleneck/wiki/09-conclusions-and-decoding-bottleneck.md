[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# On These Small AArch64 Executables, a Model Can Edit the Bytes Directly
**In one sentence:** On small AArch64 executables a model can edit bytes directly, with results split between a decoding bottleneck (turning bits into instructions, eased by the listing) and an editing bottleneck (producing a complete, applicable, correct edit once instructions are known).
## Key points
- On small AArch64 executables, a model can edit the bytes directly rather than needing the compiler.
- For RQ1, the listing raises the runs solved for five of six models; DeepSeek-V4.1-Flash solves nearly all its runs with it, while the sixth, Claude Opus 5.5, solves nearly all its runs with the bits only.
- Source information changes the runs solved for these two models (DeepSeek-V4.1-Flash and Claude Opus 5.5), in both cases with the bits only.
- For RQ2, the runs solved depend on the kind of change: with bits only, five models solve data tasks far more often than instruction tasks; with the listing, four models rarely solve tasks that insert new logic.
- For RQ3, most unsolved runs fail before the hidden tests; among runs reaching the tests, the two models with the most such runs fail mostly at locating with bits only, and four models fail mostly at writing with the listing.
- The first bottleneck is the decoding bottleneck — turning bits into instructions: the listing reduces it for five models and nearly closes it for DeepSeek-V4.1-Flash.
- The second bottleneck is producing a complete, applicable and correct edit once instructions are given: with the listing, four models leave most runs unsolved; Claude Opus 5.5's failures sit in single bits of an encoding and point to tasks that may stay hard (listed in Section 5.2).
- The paper proposes four elements of a direct-editing method (Section 5.1): the listing first, a byte-order check, edits measured against the compiler's bytes, and an output limit set high enough — derived from observing every task, so the next step is testing on unseen tasks, larger executables, and the may-stay-hard tasks.
---
## Conclusions: two bottlenecks
**Covers:** chunk 09, conclusion section (p. 21)

The chunk states the split explicitly:

> "The results separate two bottlenecks. The first, the decoding bottleneck, is turning the bits into instructions: the listing reduces it for five models and nearly closes it for DeepSeek-V4.1-Flash. The second is producing a complete, applicable and correct edit once the instructions are given: with the listing, four models leave most runs unsolved."

Additional verbatim findings:

> "On these small AArch64 executables, a model can edit the bytes directly."

> "The failures of Claude Opus 5.5 sit in single bits of an encoding and point to the tasks that may stay hard, listed in Section 5.2."

## A four-element method and next steps
**Covers:** chunk 09, Section 5.1 pointer and future work (p. 21)

> "The results also suggest four elements of a method for direct editing, which Section 5.1 states: the listing first, a byte-order check, edits measured against the compiler's bytes and an output limit set high enough."

> "The elements come from observing every task of the study, so the next step is to test the method on tasks that the observation did not use, on larger executables and on the tasks that may stay hard."

## Back matter (statements, data, AI use)
**Covers:** chunk 09, back matter (pp. 21–22)

- CRediT: Camilo Chacón Sartori — Conceptualization, Methodology, Software, Investigation, Formal analysis, Writing – original draft, Writing – review & editing.
- Competing interests: none declared. Funding: no specific grant from public, commercial, or not-for-profit sectors.
- Data availability: tasks with hidden tests, executables and listings, 6,000 stored runs, 250 control runs of Section 4.5, and all scripts are in a public archive (anonymised for review) at `https://doi.org/10.5281/zenodo.24449739`; code under MIT, data under CC BY 4.0. Supplementary Figure S3 maps each table/figure to its file and script; one command regenerates every result table and figure offline with no API key, byte-identical — with Python 3 alone for all except Figure 12 and Supplementary Tables S2–S7 (those need four pinned Python packages plus an AArch64-capable disassembler; `--stats` regenerates them too).
- Generative-AI declaration: the author used Claude (Anthropic) to write the experiment/analysis/figure code and to polish prose, then reviewed and edited and takes full responsibility.
- No figures (`![](images/...)`) appear in this chunk, so there is nothing to embed.
