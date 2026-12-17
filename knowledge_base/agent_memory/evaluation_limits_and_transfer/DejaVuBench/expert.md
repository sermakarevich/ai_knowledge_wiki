> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?

## Claims vs. evidence

The central claim is narrow and mostly supported: tested memory is **unreliable over long streams**, not useless. Memory often saves rediscovery and tokens, but does not reliably raise task success, and can make outcomes path-dependent.

| Claim | Evidence in the summary/wiki | Assessment |
|---|---|---|
| Memory saves exploration | File store matches ICL accuracy for capable models at <1/3 tokens for GPT-6-Astra on SWE-Marathon (48M vs 178M tokens/task, both 80.0%) | Supported, but token accounting is incomplete for Mem0 (extractor tokens excluded in Fig. 3) |
| Memory does not reliably improve success | Cross-task arms often fail to beat fresh-session control; e.g. APIArch: Sonnet-5.5 file 31.83% vs control 57.92%, GPT-6.1-Sol file 32.42% vs 72.17% | Supported as inconsistency, not as universal harm |
| Memory amplifies seed variance | SD up to 41 points with memory vs at most 5 without; Haiku file-store PolicyDesk 56.9% (SD 33.3), Sol APIArch file SD 41.0 | The strongest quantitative result, but based on only 3 seeds per cell |
| Failure = unvalidated reuse | Case studies: wrong null-selector rule overwritten repeatedly in DABStep; stale EU-refund notes in PolicyDesk; GPT-6-Luna Mem0 seed 44 reuses a precalculated fee and fails, seed 42 retrieves no such fact and passes | Plausible mechanism, shown by selected cases rather than a controlled intervention |
| Cross-attempt memory ≠ learning from failure | >80% of helpful SWE-Marathon reads restore artifacts/instructions/state; a small share diagnose failure | Well supported by the >10k-event audit, though the audit is LLM-judged |
| Feedback detail, not memory alone, drives gains | SWE-Marathon file store, detailed vs binary: Astra 80.0% vs 46.7%, Opus-5.5 93.3% vs 60.0%; SBV-Hard binary gains only for Sonnet-5.5/GPT-6.1-Sol, none for Luna/Qwen, degradation for Nemotron | Supported, but n=15 tasks makes each task worth 6.7 points |
| Agents tolerate noise | 100 noise tasks per stream in PolicyDesk/APIArch; no core-task failure attributed to noise, despite file-memory noise lines read at 64%/22% of next-core-task boundaries | Supported for *labelled-as-temporary* noise; weaker as a general robustness claim |
| Compaction does not degrade pass rate | Many ICL runs trigger >15 compactions with no late-stream decline | A null result under controlled conditions; contradicts the NVIDIA survey (n=102) where compaction degradation was the top reported failure |

Two qualifications matter for reading the headline numbers:

- Pass rate (verifier reward exactly 1.0) hides partial progress. On PolicyDesk/APIArch mean reward sits well above pass rate (e.g. Sonnet-5.5 control APIArch: 57.9% pass, 0.860 mean reward), so binary pass/fail overstates both failure and variance.
- Variance is not caused by one backend. ICL carryover, file store, and Mem0 all show it, which supports the paper's inference that the problem is reuse without revalidation, not storage choice.

## Genuinely new vs. repackaged

Genuinely new, relative to the benchmarks listed in wiki Table 3:

- **Scale with online updating:** 6–35M-token streams per run, far beyond a 1M-token window, with memory built *while acting* rather than constructed in a separate phase before questioning — the only row in Table 3 marked ✓✓✓✓.
- **Two settings in one testbed:** cross-task transfer under mid-stream policy change (positions 90/300/600/800) *and* scoped exceptions, plus cross-attempt transfer on the same task for up to 10 attempts. Earlier work (MemoryArena, CL-Bench) did one, over shorter horizons.
- **Variance as a first-class outcome:** reporting cross-seed SD alongside pass rate and tokens, instead of a single mean score.
- **Read/write audit:** >10k memory events classified helpful/neutral/harmful, separating reusable procedures from task-specific notes, and artifact restore from failure diagnosis.
- **PolicyDesk and APIArch:** synthetic suites built from composed lessons/skills, with reference-solver and mutation checks per skill in APIArch, and curriculum growth from 1–2 to 6–8 skills per task.

Repackaged or borrowed:

- Four of six suites are existing benchmarks (DABStep, SBV-Hard, EdgeBench-Lite, SWE-Marathon); the arms are off-the-shelf or trivial (fresh session, carried context with 75% compaction, agent-managed markdown files, Mem0 add-only extraction with top-10 retrieval).
- Best-of-10 independent sampling as the cross-attempt baseline is standard; LLM-judge trace auditing is an established technique.
- Token-efficiency-vs-success tension and retrieval interference echo prior cited work (Zhang et al. 2026a; Hu et al. 2026a); the paper's contribution is demonstrating them at ultra-long horizon, not discovering them.

## Weaknesses and blind spots

- **Only 3 seeds per model × arm cell.** SDs up to 41 points are estimated from n=3, so exact magnitudes are fragile even if the direction (memory ≫ control variance) is consistent.
- **Tiny cross-attempt sets:** 45 SBV-Hard, 10 EdgeBench-Lite, and 15 SWE-Marathon tasks. The headline 80.0%/93.3% figures rest on 12–14 solved tasks; one task flips the message.
- **No tested remedy.** Validation before reuse, expiry/supersession, and scope checks are recommended, never evaluated. The prescriptive conclusion therefore outruns the evidence.
- **Feedback/compute confounds.** Detailed feedback, attempt count, duration, and submission frequency co-vary with memory (EdgeBench: Sonnet-5.5 benefits from short frequent attempts, GPT-6.1-Sol is hurt by them). Retained-experience effects are not cleanly separated from extra verifier signal and compute.
- **Audit circularity.** Helpful/harmful labels come from an LLM judge (Opus-5.5); the wiki reports no human agreement check. Judge and some judged models share a provider family.
- **Leakage history.** Anti-cheating audits found hypothetical-rule
  probing in 80% of DeepSeek control tasks, APIArch rule comments read
  in 103/120 control tasks, and rewards visible in 45/54 file-store
  runs. Fixes are documented, but the summary/wiki do not establish
  that every reported result post-dates every fix.
- **Harness claim is strained.** Authors say the minimal harness does
  not limit capability vs native harnesses, yet Claude Code/Codex rows
  differ materially in pass rate and tokens (often 3–10× input tokens).
  Compaction summaries also use the solver model itself, confounding
  summariser and solver quality.
- **Ecological validity.** APIArch resets business state per task, so
  transfer exists only via the memory mechanism; PolicyDesk noise is
  explicitly marked policy-neutral/no-write. Real clutter — contradictory
  documents, permission changes, multi-user edits, tool fragmentation
  (a top survey complaint) — is largely absent. The compaction null
  result likely reflects this gap, as the authors partly concede.
- **Survey motivation is thin:** 102 respondents, one company, coded
  free text; authors correctly flag it as motivation, not evidence.
- **No cost model:** token savings ignore extractor/retrieval latency,
  storage growth, review burden, and the cost of one propagated error
  across hundreds of later tasks — the exact failure mode reported.

## Applicability

**Relevance to my work**

- **AI/ML engineering:**
  - Report seed variance, mean reward *and* pass rate, and total cost
    (including extractor/embedding/retrieval calls) together; a cheaper
    mean with SD 30+ is not an improvement.
  - Benchmark any memory/self-improvement claim against equal-compute,
    equal-feedback independent retries (best-of-N), not a single fresh run.
  - Audit traces by read type (artifact restore vs procedure vs diagnosis)
    before calling a system "learning"; most gains may be checkpointing.
- **Agentic systems:**
  - Treat persistent memory as untrusted cache: tag entries with scope,
    provenance, and expiry; revalidate against the live environment
    before applying a recalled rule; detect conflicts on overwrite.
  - Prefer supersession over add-only stores (Mem0-style) when policies
    change; add-only memory re-decides the same question every task.
  - Invest first in diagnostic verifier feedback — detailed feedback
    moved SWE-Marathon far more than store choice did; a stronger Mem0
    extractor changed PolicyDesk by −6.8 points (no clear gain).
  - Keep a memory-free control arm in production evals; if memory cannot
    beat it across seeds, ship fresh sessions or artifact checkpointing.
- **Elisity data platform:**
  - Analogous risk: stored schema mappings, entity rules, and one-off
    fixes reused after source/policy changes become stale-memory bugs;
    require validity checks and supersession at read time, not just write time.
  - Separate reusable transformations from per-run corrections/exceptions
    in lineage/catalogue metadata, with explicit scope and TTL.
  - Checkpoint/restore of intermediate datasets (artifact restore) is a
    legitimate efficiency win — evaluate it as such, not as agent learning.
  - Gate agent-written runbooks/procedures behind review or tests before
    they enter shared memory; one wrong rule can propagate across pipelines.

## What this changes

- The default design question flips from "which memory store?" to
  "what validates, scopes, expires, and supersedes what is stored?"
  Storage backend choice (file vs Mem0 vs context) was not the lever.
- Evaluation practice changes: variance across seeds, partial reward,
  and full token/cost accounting become release criteria, and
  best-of-N with equal feedback becomes the bar for "self-improvement."
- Preserving progress ≠ learning from failure. Checkpointing and
  artifact restore explain most helpful reads; genuine diagnosis needs
  detailed, frequent verifier feedback and a model able to use it.
- Practical deployments should assume compaction may be fine in clean
  benchmarks yet still fragile in messy workspaces — monitor late-stream
  pass rates in production rather than trusting either result.

## Verdict

Use DejaVuBench as an evaluation discipline and a warning, not as
evidence for a ready memory architecture: its scale, hygiene tests,
and variance findings are credible, but the remedies are untested and
the cross-attempt numbers are small-sample fragile. Trial guarded,
validation-gated memory in a bounded workflow against fresh-session
and best-of-N controls; do not adopt naive persistent memory by default.

**trial**
