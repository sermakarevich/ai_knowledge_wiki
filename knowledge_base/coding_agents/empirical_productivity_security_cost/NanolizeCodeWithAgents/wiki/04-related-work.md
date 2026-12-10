[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work
**In one sentence:** Nanolize differs from prior coding agents, repo-rewriting/translation, refactoring/debloating, behavioral-verification, and token-cost work by building a fresh in-language implementation from a specification of selected behavior while acceptance tests stay hidden and a deterministic verifier runs frozen checks.
## Key points
- Positions nanolize against repository-level agents: Agentless localizes defects and patches existing files, Commit0 rebuilds function bodies from documentation and visible tests, ZeroRepo plans capabilities and dependencies before generation, and RepoGenesis evaluates generation from README specifications.
- Distinguishes migration and cross-language translation work — version/API-change migration, AlphaTrans translating Java repositories into Python one fragment at a time, Syzygy translating C code and tests into Rust in dependency order — noting cross-language translation can introduce semantic errors, motivating checks such as VERT's comparison with a WebAssembly reference.
- Contrasts within-language multi-file refactoring benchmarks and debloating tools that prune code using execution traces or generated tests, citing hand-written GPT implementations minGPT and nanoGPT as illustrations of how compactly a working language model can be expressed.
- Defines nanolize's difference per Table 4 as building a fresh implementation in the original language from a specification of selected behavior, where the author can change module boundaries while the acceptance tests stay hidden.
- Describes its behavioral-verification stance: inferred invariants/postconditions, generated tests/additional inputs, differential testing on shared inputs, and mutation testing with injected faults, plus its own check that disables each selected capability on the original and requires the suite to detect the loss, adding public-interface cases before freezing the suite.
- Addresses trust threats — agents gaming tests, exploiting benchmark hints, recalling repository details, and misjudging equivalence when implementations differ structurally — with a deterministic verifier that runs frozen checks and, during repair, gives the author only a summary of each failure while test files stay hidden.
- Situates token-cost measurement against Kapoor et al.'s argument for evaluating inference cost alongside accuracy, repeated file inspection accounting for substantial input-token use on SWE-bench Verified, and prior savings via LLMLingua prompt pruning, stale-trajectory/tool-observation pruning or learned compression, reusable playbooks, code-for-context selection, harness optimization, and classical static complexity metrics; nanolize measures token use on the same tasks with model and runner held fixed (Sec. 3.2), noting rewriting can consolidate wrappers an agent must trace after finding an entry point via a repository map.
---
## 4.1 Coding Agents and Repository-Level Rewriting
**Covers:** Section 4.1

On SWE-bench, prior agents work by editing in place or rebuilding under visible guidance: Agentless localizes defects and patches existing files, Commit0 asks agents to rebuild function bodies from documentation and visible tests, ZeroRepo plans capabilities and dependencies before generation, while RepoGenesis evaluates generation from README specifications.

Migration work targets version and API changes, while cross-language translation works fragment-by-fragment or in dependency order:

- AlphaTrans translates Java repositories into Python one fragment at a time.
- Syzygy translates C code and tests into Rust in dependency order.
- Cross-language translation can introduce semantic errors, motivating checks such as VERT's comparison with a WebAssembly reference.

Within a language, refactoring benchmarks test multi-file edits, and debloating tools prune code using execution traces or generated tests. The chunk cites the hand-written GPT implementations minGPT and nanoGPT as illustrations of:

> "how compactly a working language model can be expressed"

The chunk places two tables at this point in the source layout:

Table 3 — static code-safety improvements in rewritten repositories:

![Table 3: Static code-safety improvements in rewritten repositories](images/source-p10-1.png)

Verbatim caption in chunk:

> "Table 3 | Static code-safety improvements in rewritten repositories. Specification-driven rewrites tighten memory, type and concurrency safety ( [†] counted across rewritten httparse source files, excluding carried SIMD and tests)."

Table 4 — comparison with related repository-transformation paradigms:

![Table 4: Comparison of nanolize with related repository-transformation paradigms](images/source-p10-2.png)

Verbatim caption in chunk (truncated in source extraction after "Feature"):

> "Table 4 | Comparison of nanolize with related repository-transformation paradigms. The four middle columns indicate whether a method runs automatically without manual authoring ( Automated ), builds a new module layout from scratch rather than editing files in place ( Fresh layout ), supports keeping only user-selected capabilities ( Feature"

The chunk's differentiating claim, referring to Table 4, is quoted verbatim:

> "As Tab. 4 shows, nanolize builds a fresh implementation in the original language from a specification of selected behavior. The author can change module boundaries while the acceptance tests stay hidden."

## 4.2 Behavioral and Trustworthy Verification
**Covers:** Section 4.2

The chunk lists complementary verification ideas: inferred invariants and postconditions identify properties to check; generated tests and additional inputs can expose faults missed by an existing suite; differential testing compares implementations on shared inputs; and mutation testing asks whether checks detect injected faults.

Nanolize's own suite-hardening procedure is:

- Disable each selected capability on the original and check whether the suite detects the loss.
- If the checks still pass, the test designer adds public-interface cases before freezing the suite.
- A passing rewrite agrees with the original on the behaviors these checks exercise.

On trustworthiness, the chunk warns that agents may game tests, exploit benchmark hints, or recall repository details, and that models can also misjudge equivalence when implementations differ structurally. Its countermeasure is:

- A deterministic verifier runs the frozen checks.
- During repair, the author receives a summary of each failure while the test files stay hidden.

## 4.3 Token Cost of Agents
**Covers:** Section 4.3

The chunk cites Kapoor et al. as arguing for evaluating inference cost alongside accuracy, and notes that on SWE-bench Verified, repeated file inspection accounts for substantial input-token use.

Prior token-reduction directions listed are:

- LLMLingua prunes prompt tokens.
- Other methods remove stale trajectory steps, mask past tool observations, or learn compression guidelines.
- Other work builds reusable playbooks, selects code for context, or optimizes agent harnesses.
- Classical complexity metrics estimate effort from static code.

Nanolize's measurement and mechanism claims are:

- A repository map can locate an entry point in either snapshot.
- Rewriting can also consolidate the wrappers an agent must trace after it finds that entry point.
- Token use is measured on the same tasks with the model and runner held fixed (Sec. 3.2).
