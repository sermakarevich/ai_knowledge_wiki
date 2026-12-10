> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Inspect the result and its provenance.
**In one sentence:** Dhaani separates generation from assessment with a results workspace and persistent run history that let a maintainer browse generated files, compare source–target graphs, review semantic alignment and categorized diagnostics, and trace per-stage time, model calls, tokens, and cost to locate whether an incomplete result came from source inference, target generation, or refinement.
## Key points
- Live progress identifies the active stage, while a persistent history makes completed runs immediately reopenable.
- The results workspace (Fig. 4) provides overview, source–target graph comparison, semantic alignment, generated-code, error taxonomy, and execution-detail views.
- A maintainer can browse every generated file, inspect unmatched graph elements and categorized diagnostics, and trace per-stage time, model calls, tokens, and provider cost.
- The tool records tokens, model-specific cost, and elapsed time, exposes fewer-call and higher-quality inference modes, and can run compatible local models.
- The dashboard's scores are operational diagnostics; the behavioural results in Section III use independent source-oracle probes.
- Completed Migrate runs are available from the migration artifact archive, and seeded greenfield projects are inspectable from the public distribution.
- Dhaani v1.0.2 demonstration installers for macOS, Windows, and Linux were uploaded on 10 October 2026, with projects, generated code, diagrams, and interaction logs kept on the local machine.
---
## Results workspace and provenance history
**Covers:** results workspace, history, and diagnostics views (Fig. 3–Fig. 4 in chunk)

Live progress identifies the active stage, while a persistent history makes completed runs immediately reopenable. The results workspace (Fig. 4) provides:

- overview
- source–target graph comparison
- semantic alignment
- generated-code
- error taxonomy
- execution-detail views

Quoting the chunk:

> "A maintainer can browse every generated file, inspect unmatched graph elements and categorized diagnostics, and trace per-stage time, model calls, tokens, and provider cost."

> "These views separate generation from assessment and help locate whether an incomplete result arose from source inference, target generation, or refinement."

> "The dashboard's scores are operational diagnostics."

Greenfield provenance is illustrated by Fig. 3: "(a) Editable SwissProt AMP ADFD. (b) Library-management project module ratification record." The chunk states:

> "The graph exposes the program decomposition and dependencies; a completed library-management process history preserves the model proposal, collapsible code/output views, the human _Ratify_ decision, and final code."

![Editable SwissProt AMP ADFD, showing program decomposition and dependencies](images/source-p3-1.png)

![Library-management project module ratification record, showing model proposal, code/output views, human Ratify decision, and final code](images/source-p3-2.png)

The Migrate results view is illustrated by Fig. 4:

![A completed Migrate run exposing repository history, generation telemetry, implementation checks, and drill-down views](images/source-p3-3.png)

> "Fig. 4. A completed Migrate run exposes repository history, generation telemetry, implementation checks, and drill-down views. Dashboard scores are operational diagnostics; the behavioural results in Section III use independent source-oracle probes."

Availability stated in the chunk:

- Inspect seeded projects from the distribution at `https://shraddhasurana.github.io/dhaani/`.
- Completed Migrate runs are available from the migration artifact archive at `https://doi.org/10.5281/zenodo.22054047` [2].

## Deployment, privacy, and model choice
**Covers:** _C. Deployment, Privacy, and Model Choice_ — Dhaani v1.0.2, local storage, provider adapter

- The demonstration uses Dhaani v1.0.2 [1]; release: `https://github.com/ShraddhaSurana/dhaani/releases/tag/v1.0.2`.
- Its macOS, Windows, and Linux installers were uploaded on 10 October 2026.
- Projects, generated code, diagrams, and interaction logs remain on the local machine.
- A bundled interface and companion local service persist each project as a standalone directory; a provider adapter isolates model-specific APIs.
- Users may select a cloud provider or a local Ollama server; provider credentials are entered through the local Settings panel and saved in a local application configuration file, separate from individual project directories.
- When a cloud model is selected, relevant specification or code context is transmitted to that provider; a local model avoids this transfer.
- The application is free to download and use, while external model charges remain the user's responsibility.
- The bundled Star Formation, Iris, and SwissProt projects give users an immediate exploration point through the editor.

The tool records tokens, model-specific cost, and elapsed time, exposes fewer-call and higher-quality inference modes, and can run compatible local models.

## Validation context included in this chunk
**Covers:** III. VALIDATION — greenfield evidence, brownfield evidence, scope and expansion

The chunk states:

> "We report complementary greenfield and brownfield studies. They validate the research workflows implemented by the tool; they are not a usability evaluation of every UI control."

| Study | Design stated in chunk | Result stated in chunk |
|---|---|---|
| Greenfield: two published data-analysis systems | Starting only from natural-language problem descriptions, one engineer used the forward workflow to reconstruct astrophysical regression over 76,455 galaxies and antimicrobial-peptide classification; same model and matched interaction budget for free-form low-code baselines, one end-to-end prompt for no-code baselines | DHAANI produced a 97.6% accurate peptide classifier while the low/no-code systems were non-functional; for astrophysics targets its errors were 5–12× lower than the functional low-code baselines |
| Greenfield: IPARC | Same structured approach applied to IPARC's 600 tasks, spanning sequence, selection, and iteration categories | First reported success on the benchmark across all categories [6] |
| Brownfield: 50 Fortran repositories | 50 open-source Fortran repositories larger than 1,000 lines, spanning 20 low-, 20 medium-, and 10 complex-tier projects and without an existing public Python translation; 382 probes fixed before examining generated ports, each executing the pinned Fortran routine directly or through f2py [8] with probe-specific exact or numerical comparison | DHAANI Migrate made every planned target runnable and passed 327; 40 of 50 repositories passed all their probes |

Baseline comparison stated in chunk:

| System | Planned behaviours runnable | Probes passed | Conditional agreement when runnable |
|---|---|---|---|
| DHAANI Migrate | every planned target runnable | 327 | 85.6% |
| Direct baseline 1 | 99 runnable | 83 overall | 83.8% |
| Direct baseline 2 | 98 runnable | 83 overall | 84.7% |

The chunk interprets this as:

> "the improvement is therefore primarily repository completeness, not inflated per-routine accuracy."

Two no-ADFD ablations passed 11.0% and 3.7% of the same denominator, described as supporting the representation-and-workflow mechanism [7].

Current scope and expansion stated in chunk:

- End-to-end greenfield evidence covers two scientific systems, complemented by the 600-task IPARC challenge.
- Migrate currently specializes in Fortran-to-Python; the evaluation uses targeted source-oracle probes rather than exhaustive whole-program verification.
- Remaining migration failures point to opportunities for stronger language-aware analysis in state-heavy, macro-rich, and dependency-intensive repositories.
- The product has since expanded greenfield generation to .NET 8/C#, while database integration is available as an early-stage capability; systematic evaluation of these newer capabilities is future work.
- Outputs vary with the selected model and configuration; the current evidence is strongest for procedural and scientific software.

## Related tools and demonstration path
**Covers:** IV. RELATED TOOLS AND DEMONSTRATION — demonstration steps

Related-tool distinctions stated in chunk:

- Bindings such as f2py retain the original Fortran binary, while FABLE and LFortran use rule- or compiler-oriented paths [9], [10].
- AlphaTrans uses static analysis to decompose Java repositories and translates fragments in reverse call order [11]; InterTrans routes code through intermediate programming languages [12].
- GUIDE decomposes GUI descriptions into fine-grained requirements and editable Figma prototypes [13]; CodePlan plans repository-wide edits using dependency and change-impact analyses [14].
- Quoting the chunk: "DHAANI's distinctive pivot is a user-editable, typed data-flow and contract representation that governs bounded software-development work."

The accompanying demonstration follows one scientific example:

1. Clone the bundled Star Formation, Iris, or SwissProt project.
2. Inspect and edit its ADFD.
3. Open a process, review pre/post-conditions, run a proposal, and ratify it.
4. Inspect the dependency-ordered workflow.
5. Open a completed Migrate run to compare source/target diagrams, generated files, diagnostics, and resource use.

The chunk states this path "exposes the central interaction within minutes while avoiding a long live migration during the session."

## Conclusion as stated in chunk
**Covers:** V. CONCLUSION

Quoting the chunk:

> "DHAANI makes the ADFD a persistent, inspectable development artifact between software intent or an existing implementation and generated modules."

> "It exposes decomposition, contracts, dependencies, ratification, and provenance as bounded work rather than leaving them inside model responses."

The chunk concludes that Dhaani applies this ADFD-centred development approach to greenfield construction and brownfield modernisation, with strongest evidence for scientific procedural software across two end-to-end systems, controlled IPARC tasks, and 50 Fortran-to-Python repositories. Future work stated in the chunk: evaluate the current .NET support and early-stage database integration, add language-specific analyzers and generators, and broaden frontend application coverage.
