> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: How Spec-Driven Development Changes AI-Assisted Development

## Claims vs. evidence

The article's central claim is that prompt-driven coding fails at maintenance because intent is buried
in implementation, while spec-driven development (SDD) preserves intent in a readable spec and makes maintenance a small spec edit plus regeneration.

This causal story is plausible and matches well-known failure modes of LLM codegen — context loss
across sessions, undocumented assumptions, and brittle patches — but the article offers it as vendor experience, not controlled evidence. There are no before/after defect rates,
no lead-time or MTTR numbers, and no comparison of spec-maintained versus code-maintained
integrations under the same breakage load.

The quantitative anchor — around 5% of integrations break each month from external change — quantifies
maintenance pressure, not SDD efficacy. It motivates the approach without proving that SDD reduces the repair burden in practice. Similarly, the "very small spec edit, then
regenerate" maintenance claim is asserted as the normal case. The wiki material gives no
distribution: how often the fix really is small, how often the spec itself must be
re-researched, or how often regeneration introduces unrelated diffs that need re-validation.

The division-of-labor claim — engineers are poor at writing precise specs, agents are good at it,
engineers will review thoroughly — rests on 2.5 years of Codeplain practice. That is meaningful operational experience, but it is a single-vendor sample with selection effects:
teams that adopt a spec platform are already inclined to review specs. There is no data on
review depth, review fatigue at scale, or what happens when specs grow to hundreds of units.

The validation claim is the strongest technically and the weakest evidentially. Black-box tests "written
entirely from the specifications and executed against the code" close the loop without trusting the generator. Yet both generator and test author consume the same
spec, so a wrong or incomplete spec produces conformant-but-wrong code plus passing tests.
The article acknowledges residual manual testing and optional scenario inspection, but gives
no escape-rate data, no mutation or coverage analysis, and no account of how spec-derived
tests detect spec omissions rather than merely implementation drift.

Finally, the scope claim — integrations, scrapers, and ETLs are fully validatable without a human in the
loop, while UI is not — is honest scoping, but "fully validatable" is doing heavy lifting. The article does not define completeness criteria for API behavior, pagination,
auth edge cases, rate limits, idempotency, or third-party documentation staleness.

## Genuinely new vs. repackaged

Much of SDD is a repackaging of older ideas with a new execution engine. Contract-first APIs,
model-driven architecture, BDD/Gherkin, literate specifications, and "tests as specification"
"tests as specification" all previously placed an artifact above code as the source of
truth. The good-spec criteria — complete, precise, unambiguous, conflict-free, chunked into
reasonable units — are classical requirements-engineering virtues, not an LLM-era invention.
Structuring specs into checkable units repeats the modularity lesson from every
specification language since Z and TLA+.

What is genuinely new is the economics, not the concept. Three shifts change viability:

1. Natural language becomes semi-executable because the generator and the test author both
   read it. Previously, executable specs required formal notation that most teams rejected.
2. Agent-drafted specs invert the adoption blocker. Developers historically refused to write
   specs; an agent that drafts incrementally while the human critiques makes spec-first
   cheaper than it has ever been.
3. Research-plus-generation closes the third-party knowledge gap. LLMs pre-trained on public
   APIs plus agents that check current docs reduce the "become an expert in someone else's
   system" tax that made integration specs expensive to author by hand.

The ***plain language plus agentic spec skills is thus best read as tooling for an old idea
whose cost curve finally bent, rather than a paradigm with no antecedents. The article
underplays this lineage, which matters because the old failure modes — spec drift, ambiguous
natural language, versioning, and the politics of who owns the spec — return unchanged.

## Weaknesses and blind spots

First, natural-language precision is asserted more than demonstrated. The article leans on a proprietary ***plain language to make intent precise while retaining readability, but the
material never shows its semantics, its escape hatches, or its lock-in cost. A controlled
natural language that only one vendor's generator interprets correctly is a platform
dependency dressed as a standard.

Second, there is a circular-validation problem. When tests are derived from the same spec as
the code, conformance testing cannot catch spec errors — only implementation errors. The
article places almost all quality weight on "engineers thoroughly review the specs," which
reintroduces the human bottleneck SDD claims to remove. Without independent oracles —
recorded traffic, property models, differential testing against prior versions — passing
spec-derived tests can certify the wrong behavior.

Third, regeneration semantics are underspecified. Real maintenance involves state, migrations,
credentials, partial rollouts, and downstream consumers pinned to old behavior. "Regenerate
the code" sounds atomic; in production it is a deployment, compatibility, and data problem.
The article says nothing about diff stability, pinned outputs, migration generation, or how
a one-line spec change is prevented from churning unrelated files.

Fourth, spec evolution and ownership are missing. Who versions the spec, how specs compose
across teams, how conflicts between units are detected mechanically rather than by careful
reading, and how stale assumptions about third-party APIs are invalidated — none of this is
addressed beyond "structuring into units makes it checkable."

Fifth, the human-factors evidence cuts both ways. If engineers are bad at writing specs but
good at reviewing them, the system depends on sustained, high-attention review. Review
fatigue, rubber-stamping generated specs, and diffusion of responsibility ("the agent wrote
it, the tests passed") are predictable failure modes at exactly the scale — dozens or
hundreds of integrations — where SDD is supposed to pay off.

Sixth, security, compliance, and auditability get no treatment. Generated integrations handle
tokens, PII, and tenant boundaries; spec-derived black-box tests rarely cover abuse cases,
secret handling, or data-retention obligations unless the spec explicitly demands them — and
agents drafting specs from public docs are unlikely to infer tenant-specific controls.

## Applicability

SDD as described applies where three conditions hold jointly: behavior is specifiable without appeal to taste, conformance is machine-checkable end to end, and regeneration is cheap and
safe to deploy. Integrations, scrapers, and ETLs often satisfy all three; interactive UI,
exploratory data science, and novel distributed protocols usually do not.

Adopt it as the default for glue code with stable oracles, trial it for pipeline-adjacent
logic with recorded fixtures, and keep human-owned code for anything where correctness is
contested, aesthetic, or stateful in ways the spec cannot cheaply pin.

- **Relevance to my work**
  - AI/ML engineering: strongest fit is evaluation and data plumbing around models —
    ingestion connectors, feature ETLs, eval harnesses, and black-box conformance suites
    derived from written behavior contracts. Weakest fit is model behavior itself, where
    "correct" is statistical and spec-derived pass/fail tests overstate determinism.
    Use SDD for the scaffolding, not the science.
  - Agentic systems: agent skills that draft and validate specs are directly reusable as
    patterns for tool-use agents — research API docs, propose a structured plan, generate
    code plus independent checks, and surface only the spec diff for review. But avoid the
    article's circularity: give checker agents an independent oracle (golden traces,
    recorded API fixtures, property tests) rather than the same spec the builder used.
  - Elisity data platform: integrations and ETLs are the natural beachhead — connector
    specs versioned alongside pipeline definitions, regenerated clients on third-party
    change, and spec-derived contract tests in CI. The caution is production reality:
    credential scoping, tenant isolation, backfill semantics, and schema migration must be
    first-class spec units with explicit compatibility policy, or regeneration will trade
    code patches for data incidents.

## What this changes

If taken seriously, SDD changes what gets reviewed, versioned, and tested. Code review yields to spec review as the gating activity; diffs worth reading are spec diffs, with code
diffs treated as build artifacts. Repositories center versioned spec units with traceability
to generated code and generated tests, not hand-edited implementation. Testing shifts toward
contract and conformance suites generated from specs and run against every regeneration,
plus a smaller, sharper set of human-owned tests that encode the independent oracle the
generator never saw.

It also changes team skills: specification decomposition, oracle design, fixture curation,
and review discipline matter more than line-level implementation speed. The leverage is real
for integration-heavy roadmaps — less undifferentiated API expertise, faster repair cycles —
but only if teams invest in the unglamorous parts the article skims: spec versioning,
compatibility gates, deployment safety, and adversarial review of agent-drafted specs.

## Verdict

The diagnosis is correct — intent loss is the real cost of prompt-driven codegen — and the prescription is directionally right for machine-checkable glue code. But the evidence is
single-vendor, the validation loop is circular without independent oracles, and the hard
parts of production maintenance are assumed away. Treat the platform claims as marketing
until reproduced with escape-rate and regeneration-stability data.

For integration-, scraper-, and ETL-heavy work with full automated validation: **trial**.
