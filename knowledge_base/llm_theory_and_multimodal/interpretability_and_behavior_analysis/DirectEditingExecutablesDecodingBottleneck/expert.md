> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck

## Claims vs. evidence

- Central claim — "a model can edit the bytes directly" — holds, but narrowly.
- Evidence: Claude Opus 5.5 solves 491/500 bits-only and 498/500 with listing.
- DeepSeek-V4.1-Flash solves 238/500 bits-only and 490/500 with listing.
- Scope is 100 tasks on ~1,526-byte stripped AArch64 executables, one tool-free attempt each.
- Decoding-bottleneck claim is a strong measured difference but a less clean mechanism.
- Paired McNemar tests are significant after Holm correction (p < 0.001) for five of six models.
- Task-level gains are large: DeepSeek 85 tasks up vs 1 down, MiniMax-M3 56 up vs 6 down.
- But the listing changes representation and decoding at once, as the paper admits.
- Only Claude at levels A/B got a hex-dump control: 194/200 hex vs 191/200 bits vs 200/200 listing.
- So for the other five models the "decoding gain" includes "bits are hard to read" effects.
- Second-bottleneck claim is strong: with instructions given, four models peak at 38%.
- Exact ceiling with listing: gpt-oss-120b 190/500, Qwen3 112/500, Nemotron-3 90/500, MiniMax-M3 142/500.
- Most of their unsolved runs fail before hidden tests via cut, no-edit, or not-applicable outcomes.
- Failure-step shift from locating to writing is credible and quantified.
- gpt-oss-120b bits-only has 90/103 test failures as wrong-place; with listing wrong-change dominates.
- Broke-the-rest alone is rare: only 37/6,000 runs, so preserving is seldom the sole failure.
- Source-information null is correctly hedged, not overstated.
- Cochran Q is significant only bits-only for DeepSeek (Q 27.9, p < 0.001) and Claude (Q 19.2, p = 0.009).
- Elsewhere the paper claims no detectable effect at 100 tasks/level, not proof of no effect.
- Cost evidence is concrete: DeepSeek uses ~83% fewer output tokens with listing.
- About half its bits-only runs hit the 60k limit vs none with listing; cost falls $0.11 to $0.012 per solved run.
- Claude is the exception ($0.055 bits-only vs $0.064 with listing) because outputs stay short either way.
- Ceiling-model forensics are the most careful part: all 11 Claude failures are encoding details.
- Ten are one-bit errors (eight I5 signed-gt vs unsigned-hi, two D5_02 register field) plus one 12-vs-13 NOP repeat.
- Hex-input and 5-repeat controls confirm the I5 pattern is about decoding, not digits or luck.

## Genuinely new vs. repackaged

- Genuinely new: the direct-editing evaluation design itself.
- One change request on one executable as bits, fixed-length search-and-replace edits.
- Five source levels × two listing states, four ordered scoring checks, region-based step attribution.
- Genuinely new: operationalising "decoding bottleneck" as paired listing gain plus token price.
- Worked D2_04 trace makes it vivid: 49,516 vs 3,730 tokens, target found 82% into bits-only output.
- Genuinely new: taxonomy of solved edits vs compiler bytes.
- DeepSeek changes fewer bytes than the compiler in 171/416 listing solves; Claude in ~half.
- Through-the-data solutions are documented: 20/26 gpt-oss-120b bits-only instruction solves touch no instruction.
- Family D7 is the canonical case: swap two printed texts instead of changing one `csel` byte.
- Repackaged but well-quantified: "run objdump first" is standard binary-analysis practice.
- The contribution is per-model measurement of how much it matters, not the tool idea.
- Byte-order slips formalise a known little-endian pitfall: listing prints MSB-first, file stores LSB-first.
- Counts: 47/106/23/52 slips with listing for the four weaker models, zero for the top two.
- Reversing slips would solve only 65 stored runs, so it diagnoses format failure without closing the capability gap.
- Prior-work positioning is honest: bGPT, Large Byte Model, LLM Compiler, SuperCoder, E9Patch/Scribe covered.
- No prior work found has an LLM read and write executable bytes itself; Figure 2 makes read/write explicit.

## Weaknesses and blind spots

- Scale validity is the binding constraint.
- Files are 1,480–1,592 bytes at 9 prompt characters per byte; code is 42–45% of file.
- Single fixed-length AArch64 ISA means replacement never shifts successors; x86-64 variable length untested.
- Insert-logic success depends on artificial NOP padding from `-falign-functions=64`.
- In 34/35 insert tasks new code goes into that padding; code caves, new sections, trampolines are outside the design.
- Edit size and change kind are confounded: insert families also change the most bytes (up to 49 for I1).
- Decision families change as little as 1 byte (D2/D3/D6/D7), so "insert is hard" partly means "longer is hard".
- Within-value check (V1/V4 2–7 bytes vs V2/V6 up to 29 bytes) helps but does not fully separate them.
- Single-attempt, default-sampling, split-provider design limits inference.
- Claude ran 22 Nov vs others 19 Nov, with different effort settings; Nemotron-3 capped at 32,768 vs 60,000 tokens.
- Repeat variation measured only for Claude on I5: 17/60 solved across 6 calls, 8/10 task-levels mixed.
- Statistics are transparent but imperfect: McNemar treats 500 pairs as independent though five share each task.
- Logistic-regression check cannot fit Claude due to ceiling effects; small level spreads lack power at n=100.
- Construct risks disclosed yet unresolved: 5–8 hidden tests cannot certify semantic equivalence.
- Region choice moves runs between wrong-place and wrong-change; V3/D1 quote texts searchable verbatim.
- Family V5 needs integer encoding but four models still solve most bits-only runs there, complicating the story.
- Method status overreaches: four-element pipeline derived from all 100 tasks with no held-out test.
- It is a post-hoc summary awaiting validation, not yet a transferable method.

## Applicability

- Direct transfer only to tiny, fixed-length, padded binaries with short diffs; do not extrapolate to firmware or x86-64.
- Listing-first prompting transfers immediately to any LLM-over-binary workflow.
- Budget input tokens for objdump output; do not rely on raw-bit decoding except with Claude-class models.
- Byte-order check transfers as a cheap deterministic validator before any retry or execution.
- Rule: `old` absent as written but present once after per-word 4-byte reversal implies a slip.
- Output budgeting is load-bearing: DeepSeek bits-only goes 102→238 solved from 20k→60k tokens.
- MiniMax-M3 also rises 20k→60k with listing; Nemotron-3 hits its 32,768 cap in nearly every insert run.
- Judge patches by tests plus byte-diff, not tests alone, whenever footprint or auditability matters.
- Supplementary cost and token tables should be read before any production estimate.

**Relevance to my work**

- AI/ML engineering: treat raw-bytes-in-prompt as an anti-pattern for cost and reliability.
- Bit strings inflate input ~9× per byte with model-specific tokenisation; prefer hex plus disassembly.
- Set output limits ≥32k for multi-byte edits and log per-model input/output tokens separately.
- Agentic systems: build the tool-first loop the paper implies but never tests end to end.
- Disassembler, then region/function selection, then model proposes `old`/`new` runs, then deterministic checks.
- Checks needed: exact-once match, length match, overlap, byte-order-slip test, sandboxed execution.
- Treat single-attempt scores as a lower bound and budget retries explicitly, given I5 17/60 variation.
- Elisity data platform: narrow near-term fit only for offline triage of small helpers or agents.
- Relevant when source or reproducible build is missing and the binary is kilobytes, not megabytes.
- No tested path to large services, signed images, or in-place production patching with rollback.

## What this changes

- Retires the blanket claim that LLMs "cannot work below source" on this distribution.
- At least two current models can; one is near ceiling with no tool at all.
- Reframes binary-LLM failure as two questions: decode the bytes, then emit a complete applicable encoding.
- Makes raw-bit prompting economically hard to justify: listing adds input yet cuts cost ~10× per solve.
- Does not change production build-vs-patch guidance: compiler and rewriting toolchain stay in the loop.
- The model at best drafts candidate byte edits for sandboxed validation against hidden-style tests.
- Sets a concrete bar for next evaluation: held-out tasks, no-padding inserts, larger files, x86-64.
- The "may stay hard" list is the most actionable output: implicit 1–2-bit properties, multi-field instructions.
- Plus long repeated-byte runs that break exact-copy search-and-replace.

## Verdict

- Strengths: clean paired design, full artefact release, honest validity section, careful ceiling forensics.
- Artefact includes 100 tasks, 6,000 runs, 250 controls, scripts, one-command byte-identical regeneration.
- Limits: single author, single ISA, single size regime, padded inserts, confounded gain, unvalidated method.
- Good small-science paper: narrow, reproducible, explicit about what it did not show.
- For engineering, adopt nothing wholesale; borrow listing-first, byte checks, generous budgets.
- Overall: **watch**
