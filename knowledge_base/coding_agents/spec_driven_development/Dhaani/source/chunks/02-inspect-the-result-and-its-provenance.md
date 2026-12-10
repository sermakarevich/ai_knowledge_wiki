# **Inspect the result and its provenance.**

**Inspect the result and its provenance.** Live progress identifies the active stage, while a persistent history makes completed runs immediately reopenable. The results workspace
(Fig. 4) provides overview, source–target graph comparison, semantic alignment, generated-code, error taxonomy, and
execution-detail views. A maintainer can browse every generated file, inspect unmatched graph elements and categorized
diagnostics, and trace per-stage time, model calls, tokens,
and provider cost. These views separate generation from
assessment and help locate whether an incomplete result arose

![](../images/source-p3-1.png)

![](../images/source-p3-2.png)

(a) Editable SwissProt AMP ADFD. (b) Library-management project module ratification record.

Fig. 3. Greenfield interfaces. The graph exposes the program decomposition and dependencies; a completed library-management process history preserves
the model proposal, collapsible code/output views, the human _Ratify_ decision, and final code.

distribution from [https://shraddhasurana.github.io/dhaani/](https://shraddhasurana.github.io/dhaani/) and
inspect seeded projects. Completed Migrate runs are available
from the migration [artifact](https://doi.org/10.5281/zenodo.22054047) archive [2] .

The tool records tokens, model-specific cost, and elapsed
time, exposes fewer-call and higher-quality inference modes,
and can run compatible local models.

III. VALIDATION

We report complementary greenfield and brownfield studies.
They validate the research workflows implemented by the tool;
they are not a usability evaluation of every UI control.

![](../images/source-p3-3.png)

Fig. 4. A completed Migrate run exposes repository history, generation
telemetry, implementation checks, and drill-down views. Dashboard scores are
operational diagnostics; the behavioural results in Section III use independent
source-oracle probes.

from source inference, target generation, or refinement. The
dashboard’s scores are operational diagnostics.

_C._ _Deployment,_ _Privacy,_ _and_ _Model_ _Choice_

The demonstration uses Dhaani v1.0.2 [1] . Its macOS, Windows, and Linux installers were uploaded on 10 October 2026.
Projects, generated code, diagrams, and interaction logs remain
on the local machine. A bundled interface and companion
local service persist each project as a standalone directory;
a provider adapter isolates model-specific APIs. Users may
select a cloud provider or a local Ollama server; provider
credentials are entered through the local Settings panel and
saved in a local application configuration file, separate from
individual project directories. When a cloud model is selected,
relevant specification or code context is transmitted to that
provider; a local model avoids this transfer. The application
is free to download and use, while external model charges
remain the user’s responsibility. The bundled Star Formation,
Iris, and SwissProt projects give users an immediate exploration point through the editor. Users can install the public

1Release: [https://github.com/ShraddhaSurana/dhaani/releases/tag/v1.0.2](https://github.com/ShraddhaSurana/dhaani/releases/tag/v1.0.2)

**Greenfield** **evidence.** Starting only from natural-language
problem descriptions, one engineer used the forward workflow
to reconstruct two published data-analysis systems: astrophysical regression over 76,455 galaxies and antimicrobial-peptide
classification. The same model and a matched interaction
budget were used for free-form low-code baselines, while
no-code baselines received one end-to-end prompt. DHAANI
produced a 97.6% accurate peptide classifier while the low/nocode systems were non-functional; for the astrophysics targets
its errors were 5–12 _×_ lower than the functional low-code
baselines. A separate controlled study used the same structured
approach to IPARC’s 600 tasks, spanning sequence, selection,
and iteration categories. This was the first reported success
on the benchmark across all categories [6]. Full scientific
protocols and manual comparisons appear in the method
study [5].

**Brownfield** **evidence.** We selected 50 open-source Fortran
repositories larger than 1,000 lines, spanning 20 low-, 20
medium-, and 10 complex-tier projects and without an existing
public Python translation. Before examining generated ports,
we fixed 382 probes from source behaviour. Each probe executed the pinned Fortran routine (directly or through f2py [8])
and the generated Python on identical inputs with probespecific exact or numerical comparison. DHAANI Migrate
made every planned target runnable and passed 327; 40 of 50
repositories passed all their probes. Each direct baseline passed
83 overall, largely because only 99 and 98 planned behaviours

2Migration artifact: [https://doi.org/10.5281/zenodo.22054047](https://doi.org/10.5281/zenodo.22054047)

were runnable. When a baseline target did run, its conditional
agreement (83.8% and 84.7%) was close to DHAANI Migrate’s
85.6%; the improvement is therefore primarily repository completeness, not inflated per-routine accuracy. Two no-ADFD
ablations passed 11.0% and 3.7% of the same denominator,
supporting the representation-and-workflow mechanism [7].

The bundled scientific projects provide runnable representative workflows. Supporting materials for the prior IPARC and
[migration evaluations are available in the IPARC package](https://github.com/ShraddhaSurana/iProg/tree/main/ijclr_iparc) [3] and
migration [artifact](https://doi.org/10.5281/zenodo.22054047) archive, respectively.

**Current** **scope** **and** **expansion.** The end-to-end greenfield
evidence covers two scientific systems and is complemented
by the 600-task IPARC challenge, which broadens coverage
across control structures. Migrate currently specializes in
Fortran-to-Python; the evaluation uses targeted source-oracle
probes rather than exhaustive whole-program verification. The
remaining migration failures point to clear opportunities for
stronger language-aware analysis in state-heavy, macro-rich,
and dependency-intensive repositories. The product has since
expanded greenfield generation to .NET 8/C#, while database
integration is available as an early-stage capability; systematic
evaluation of these newer capabilities is future work. As with
other model-assisted tools, outputs vary with the selected
model and configuration. The current evidence is therefore
strongest for procedural and scientific software, with product
and evaluation coverage expanding to additional languages and
application classes.

IV. RELATED TOOLS AND DEMONSTRATION

Bindings such as f2py retain the original Fortran binary,
while FABLE and LFortran use rule- or compiler-oriented
paths [9], [10]. Repository-level LLM systems instead use
program analysis or intermediate translations: AlphaTrans uses
static analysis to decompose Java repositories and translates
fragments in reverse call order [11], while InterTrans routes
code through intermediate programming languages [12]. For
greenfield work, GUIDE decomposes GUI descriptions into
fine-grained requirements and editable Figma prototypes [13];
CodePlan plans repository-wide edits using dependency and
change-impact analyses [14]. DHAANI’s distinctive pivot is
a user-editable, typed data-flow and contract representation
that governs bounded software-development work. The current
tool applies this model to modular greenfield generation and
brownfield modernisation.

The accompanying demonstration follows one scientific example: (1) clone the bundled Star Formation, Iris, or SwissProt
project; (2) inspect and edit its ADFD; (3) open a process,
review pre/post-conditions, run a proposal, and ratify it; (4)
inspect the dependency-ordered workflow; and (5) open a
completed Migrate run to compare source/target diagrams,
generated files, diagnostics, and resource use. This path exposes the central interaction within minutes while avoiding a
long live migration during the session.

3IPARC package: [https://github.com/ShraddhaSurana/iProg/tree/main/ijclr](https://github.com/ShraddhaSurana/iProg/tree/main/ijclr_iparc)
[iparc](https://github.com/ShraddhaSurana/iProg/tree/main/ijclr_iparc)

V. CONCLUSION

DHAANI makes the ADFD a persistent, inspectable development artifact between software intent or an existing
implementation and generated modules. It exposes decomposition, contracts, dependencies, ratification, and provenance
as bounded work rather than leaving them inside model
responses. Dhaani applies this ADFD-centred development
approach to greenfield construction and brownfield modernisation; its strongest evidence is for scientific procedural software
across two end-to-end systems, controlled IPARC tasks, and
50 Fortran-to-Python repositories. Future work will evaluate
the current .NET support and early-stage database integration,
add language-specific analyzers and generators, and broaden
frontend application coverage.

REFERENCES

[1] S. Peng, E. Kalliamvakou, P. Cihon, and M. Demirer, “The impact

of AI on developer productivity: Evidence from GitHub Copilot,”
arXiv:2302.06590, 2023.

[2] S. Barke, M. B. James, and N. Polikarpova, “Grounded Copilot: How

programmers interact with code-generating models,” _Proceedings_ _of_ _the_
_ACM_ _on_ _Programming_ _Languages_, vol. 7, no. OOPSLA1, pp. 85–111,
2023.

[3] R. Pan, A. R. Ibrahimzada, R. Krishna _et_ _al._, “Lost in translation: A

study of bugs introduced by large language models while translating
code,” in _Proceedings_ _of_ _the_ _IEEE/ACM_ _46th_ _International_ _Conference_
_on_ _Software_ _Engineering_, 2024, pp. 995–1007.

[4] T. DeMarco, _Structured_ _Analysis_ _and_ _System_ _Specification_ . Yourdon
Press, 1979.

[5] S. Surana, A. Srinivasan, and M. Bain, “Engineering systems for data

analysis using interactive structured inductive programming,” in _Ad-_
_vanced Information Systems Engineering_ . Springer Nature Switzerland,
2026, pp. 249–266.

[6] S. Surana, A. Srinivasan, and M. Bain, “Structured program synthe
sis using LLMs: Results and insights from the IPARC challenge,”
arXiv:2506.13820, 2025.

[7] S. Surana, A. Srinivasan, and M. Bain, “Identifying latent declar
ative representations of code for assisting repository migration,”
arXiv:2608.23619, 2026.

[8] P. Peterson, “F2PY: A tool for connecting Fortran and Python programs,”

_International Journal of Computational Science and Engineering_, vol. 4,
no. 4, pp. 296–305, 2009.

[9] R. W. Grosse-Kunstleve, T. C. Terwilliger, N. K. Sauter, and P. D.

Adams, “Automatic Fortran to C++ conversion with FABLE,” _Source_
_Code_ _for_ _Biology_ _and_ _Medicine_, vol. 7, p. 5, 2012.

[10] LFortran Contributors, “LFortran: Modern interactive Fortran compiler,”

[https://lfortran.org,](https://lfortran.org) 2026, accessed: 8 October 2026.

[11] A. R. Ibrahimzada _et al._, “AlphaTrans: A neuro-symbolic compositional

approach for repository-level code translation and validation,” _Proceed-_
_ings_ _of_ _the_ _ACM_ _on_ _Software_ _Engineering_, vol. 2, no. FSE, pp. 2454–
2476, 2025.

[12] M. Macedo, Y. Tian, P. Nie, F. R. Cogo, and B. Adams, “InterTrans:

Leveraging transitive intermediate translations to enhance LLM-based
code translation,” in _Proceedings_ _of_ _the_ _IEEE/ACM_ _47th_ _International_
_Conference_ _on_ _Software_ _Engineering_, 2025, pp. 1153–1164.

[13] K. Kolthoff, F. Kretzer, C. Bartelt, A. Maedche, and S. P. Ponzetto,

“GUIDE: LLM-driven GUI generation decomposition for automated
prototyping,” in _Proceedings_ _of_ _the_ _IEEE/ACM_ _47th_ _International_ _Con-_
_ference_ _on_ _Software_ _Engineering:_ _Companion_ _Proceedings_, 2025, pp.
1–4.

[14] R. Bairi _et_ _al._, “CodePlan: Repository-level coding using LLMs and

planning,” _Proceedings_ _of_ _the_ _ACM_ _on_ _Software_ _Engineering_, vol. 1,
no. FSE, pp. 675–698, 2024.
