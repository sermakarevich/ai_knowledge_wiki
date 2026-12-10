> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Dhaani: A Data-Flow-Driven Tool for Greenfield Construction and Brownfield Modernisation

Dhaani's thesis is that repository-scale code generation fails at the contract boundary, not the token boundary —
and that a persistent, typed data-flow diagram with per-process specs and pre/post-conditions is the cheapest fix.
The reported evidence supports the completeness half of that thesis strongly,
while the correctness and generality halves remain only partially supported.

## Claims vs. evidence

**Claim 1: Greenfield ADFD workflow beats matched low/no-code baselines on scientific synthesis.**
Evidence is striking but narrow: a 97.6% accurate antimicrobial-peptide classifier where
matched low/no-code baselines were non-functional, and 5–12x lower error on astrophysical
regression over 76,455 galaxies versus the functional low-code baselines. Strength: the same model
and matched interaction budget rule out "just more prompting."
Weakness: n=2 systems, built by one engineer, both procedural science pipelines.
Grade: **promising, not general.**

**Claim 2: Migrate improves Fortran-to-Python modernisation via completeness, not per-routine accuracy.**
This is the paper's best-supported claim and its most honest one.
On 50 open-source Fortran repositories over 1,000 lines with no public Python port,
and 382 pre-fixed source-oracle probes executing pinned Fortran directly or via f2py:
Dhaani made every planned target runnable and passed 327 probes (85.6%),
with 40 of 50 repositories passing all their probes.
Two direct-translation baselines each passed only 83 probes (21.7%) from 99 and 98 runnable targets.
Conditional accuracy when runnable is nearly identical (85.6% vs. 83.8% vs. 84.7%),
so the delta is runnable coverage — exactly as the authors interpret it.
Grade: **strong within scope.**

**Claim 3: The ADFD representation — not just iteration — causes the gain.**
Two no-ADFD ablations passed only 11.0% and 3.7% of the same denominator,
a large gap pointing at the representation-and-workflow mechanism. That is the right control direction,
but the summary/wiki do not say what the ablations preserve:
same budget, same dependency grouping, same refinement passes?
Without that decomposition, the effect size may conflate the diagram itself with the scaffolding around it.
Grade: **mechanism plausible, decomposition incomplete.**

**Claim 4: IPARC 600-task success generalises the approach beyond two case studies.**
The structured approach applied to IPARC's 600 tasks across sequence, selection, and iteration
categories is reported as the first success across all categories.
That would broaden the greenfield story well beyond data-science pipelines,
but no per-category scores, baselines, or failure analysis are given in the available material.
Grade: **asserted, under-evidenced here.**

**Claim 5: Local-first deployment with model choice and cost provenance makes this production-usable.**
Dhaani v1.0.2 (installers 10 October 2026, macOS/Windows/Linux) keeps projects, code, diagrams,
and interaction logs on the local machine as standalone directories,
traces per-stage time, model calls, tokens, and provider cost,
offers single-pass (fewer calls) vs. two-pass (more detail) inference,
and supports cloud providers or a local Ollama server via an isolating provider adapter.
Completed Migrate runs are archived on Zenodo and seeded Star Formation / Iris / SwissProt
projects ship with the distribution for inspection.
Counterpoint: cloud mode still transmits spec/code context, credentials live in a local config file,
and no latency, dollar-cost, or local-model quality numbers are reported. Grade: **architecturally credible, operationally unquantified.**

## Genuinely new vs. repackaged

Genuinely new is the elevation of the annotated DFD from documentation to execution plan:
typed flows plus per-process specs and pre/post-conditions that persist on disk,
gate which work is eligible, inject ratified upstream interfaces into bounded prompts,
order generation topologically with strongly connected processes kept together in bounded groups,
and then serve as the diff target in a source-ADFD vs. re-inferred-target-ADFD round trip.
The four-state ratification log (ratify / revise / refute / reject) is a small but real contribution:
acceptance decisions carry their reasons instead of dissolving into a chat transcript.
The results workspace separation — operational dashboard scores vs. independent behavioural probes —
is a methodological stance more tools should copy.

Repackaged or adjacent: dependency-ordered generation is standard practice in AlphaTrans-style
reverse-call-order translation and CodePlan-style dependency/change-impact planning, both duly cited.
Static profiling plus LLM inference over Fortran, bounded refinement groups, SVG export, auto-layout,
and dashboard telemetry (tokens, cost, error taxonomy) are good engineering, not novel science. The f2py/direct-execution oracle harness is sound evaluation practice,
not a tool innovation. Bindings (f2py), rule/compiler paths (FABLE, LFortran), GUI decomposition
(GUIDE), and pivot-language routing (InterTrans) are correctly positioned as non-competitors
with different guarantees.

The honest framing: Dhaani is a synthesis paper. Its novelty is the closed loop — recover contract,
generate against contract, re-infer contract, repair the structural diff — with a human editing the contract at both ends.

## Weaknesses and blind spots

- **Probe coverage is not program equivalence.** Source-oracle probes execute pinned routines
  with exact or numerical comparison; they do not verify whole-program behaviour,
  performance parity, numerical-stability edge cases, or build-system equivalence.
  An 85.6% probe pass can coexist with a subtly wrong migration.
- **Fortran-to-Python only, procedural science only.** Residual failures are named in exactly
  the hard places: state-heavy, macro-rich, dependency-intensive repositories.
  No evidence covers COBOL/Java/C++ estates, event-driven or OO systems, concurrency,
  or frontend code. .NET 8/C# generation and database integration are explicitly
  early-stage and unevaluated.
- **Human-in-the-loop cost is unmeasured.** ADFD editing, per-process ratification, and the
  optional pre-generation checkpoint are the core mechanism — yet there are no usability metrics:
  time-to-ratify, edit counts, expertise required, or review effort versus checking a direct
  translation. One-engineer greenfield studies compound this concern.
- **Baseline strength is unclear.** Matched-budget low/no-code and direct-translation controls are
  fair but weak opponents. There is no head-to-head against a strong agent harness
  (multi-file planning plus execution repair) or against AlphaTrans/InterTrans on the same 50 repos.
- **Model and configuration sensitivity is disclaimed, not characterised.**
  Outputs are stated to vary with model and configuration, but no model × pass-mode ×
  cost/quality matrix is given, and local-Ollama viability is asserted without scores.
- **Durability questions are unanswered.** No data on ADFD drift after manual code edits, on
  merge/conflict handling, on re-migration after upstream Fortran changes, or on
  licence and correctness risk in generated ports.

## Applicability

Use Dhaani-shaped thinking where interfaces matter more than snippets: multi-module scientific
pipelines, legacy numerical estates, and any migration where "every file translates but the system does not run" is the failure mode.
Do not extrapolate to interactive apps, polyglot microservices, or strict numerical-identity
migrations without a dedicated pilot plus stronger oracles — property tests, differential fuzzing,
and performance-regression gates.

**Relevance to my work**

- **AI/ML engineering:** adopt the ADFD-first pattern for pipeline builds
  (ingest → validate → featurise → train → evaluate → report), with typed schemas and
  pre/post-conditions per stage catching shape, unit, and leakage errors before training burns
  compute; reuse the bounded per-module generate-execute-ratify loop for notebook-to-pipeline hardening.
- **Agentic systems:** reuse the SCC-aware topological work ordering plus ratified-interface injection
  as a template for multi-agent codegen — planner owns the contract graph, workers own one process
  with frozen upstream types, a critic diffs re-inferred vs. intended graphs; the
  ratify/revise/refute/reject log is a better agent memory than raw chat transcripts.
- **Elisity data platform:** the highest-leverage pilot is brownfield — recover a data-flow contract
  from a legacy ETL or numerical estate, generate modular Python against it, and scope human review
  to missing/additional stores and flows from the source-target graph diff; require per-stage
  token/cost telemetry and source-oracle probes as acceptance gates before any production cutover,
  and treat .NET/DB paths as experimental until evaluated.

## What this changes

If the Migrate numbers hold, the bottleneck in legacy modernisation shifts from "LLMs cannot write
the code" to "LLMs cannot see the system" — and the fix is an explicit, editable contract artifact
rather than a bigger model or more retries.
The source → target → re-inferred-target round trip deserves imitation: structural diffing over
missing/additional processes, stores, and flows focuses expensive human attention far better than
line-level review or aggregate pass rates.
For greenfield work the change is methodological: checkpoint decomposition and interface types before
accepting any module, and log why each module was accepted so later revisions inherit the rationale.
It does not change the need for behavioural oracles, language-specific analysers, or human domain review —
the paper's own failure modes (state, macros, dense dependencies) say the ADFD is necessary but not sufficient.

## Verdict

Strong, well-scoped evidence that an editable contract graph fixes repository completeness — the dominant failure mode in file-at-a-time translation — with credible but narrow greenfield wins and
a genuinely usable local-first surface (installers, artifact archive, seeded projects, cost provenance).
Held back by probe-level rather than system-level verification, Fortran/Python/procedural confinement,
unmeasured human cost, and missing head-to-heads against strong agentic baselines.
Worth piloting where a legacy numerical or pipeline estate exists and contract-review effort can be
staffed; not yet a default platform bet.
For those conditions: **trial**
