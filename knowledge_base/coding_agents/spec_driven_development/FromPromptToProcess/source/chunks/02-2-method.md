# **2 Method**

### **2 Method**


We conduct a comparative study of frameworks supporting AI software development, grounded

in a directed and qualitative search of primary sources rather than in an exhaustive systematic
review. The study combines formal literature and grey literature under explicit criteria. We
follow the guidance of Garousi et al. [9] on grey literature in software engineering and the
criteria-transparency principles of Kitchenham et al. [17], but we do not claim the coverage
nor the complete protocol of a systematic review. The formal literature (articles and preprints)
grounds the state of the art and the discussion of risks. The grey literature (official documentation,
repositories and public comparisons) is the primary source about the object-frameworks, which
in general still lack independent academic evaluation. Our object is not the entire field of agents
in software engineering, but a delimited set of support frameworks. That is why the selection
follows a directed and purposeful search of primary sources, described below, rather than a sweep
by strings in bibliographic databases. The selection is non-exhaustive: it prioritizes depth of
characterization over coverage of the ecosystem.
**Functional** **inclusion** **criterion.** We fixed the unit of analysis before the selection, to avoid an
arbitrary list of products. An artifact enters as an object-framework when it satisfies, at the
same time, the four conditions below:


1. **Process-support function.** The artifact supports the AI software development cycle through
specification, planning, context organization, roles, workflows or validation, and not only the
pointwise generation of code.


2. **Centered** **on** **the** **user** **of** **an** **agent.** The artifact is used by a developer who already
operates a development agent (for example, Claude Code, OpenAI Codex CLI or Gemini
CLI); the agent is the environment, and the framework is the support tool that runs over it.


3. **Not** **the** **agent,** **IDE** **or** **closed** **platform** **itself.** Excluded are the agents or runtimes
themselves and the proprietary IDEs or platforms that embed the agent, since they are not
reusable support layers over an external agent.


4. **Not** **an** **agent-building** **SDK.** Excluded are general-purpose libraries and SDKs for building
agent systems, since they serve agent engineering and not the direct support of software
development by those who use an agent.


By the criterion, we excluded by category: the agents or runtimes (Claude Code, Codex,
Gemini CLI), which are the environment; the closed IDEs and platforms (among them Google
Antigravity and Kiro); and the agent-building SDKs (CrewAI, Agno, Google ADK, LangChain,
LangGraph and AutoGen).
**Sources** **of** **the** **directed** **search.** The directed search went through primary and secondary
sources of the current ecosystem of support frameworks: the documentation and the official repository of each candidate; community-curated lists (including _awesome_ collections on
specification-driven development and on extensions for development agents); and public comparisons of Spec-Driven Development tools [7, 22, 2, 1]. We confronted each candidate raised
against the functional inclusion criterion. Reversa, besides being a formally published object of
study [19] and already part of this study’s formal-literature corpus, meets the traction threshold


3

described below; because it is authored by the author of this study, the corresponding conflict of
interest is declared at the end of the section.
**Traction** **measurement.** A second filter keeps the selection from reflecting only editorial
visibility: traction, which requires adoption above an explicit floor and recent activity. We
included the candidate with at least one thousand GitHub stars and at least one push in the
last six months; whoever fell below the star threshold or had no activity in the period was
dropped. We measured traction via the GitHub API between May 26 and 28, 2026, recording
the number of stars and the date of the last activity of each repository. The snapshot is in
`notes/traction_snapshot.csv`, for reproducibility. Table 1 summarizes the decision for each
candidate.


Table 1: Traction triage of the candidates (GitHub, May 2026).


**Candidate** **(repository)** **Stars** **Activity** **Decision**



GitHub Spec Kit
( `github/spec-kit` )

Get Shit Done, GSD
( `gsd-build/get-shit-done` )

OpenSpec
( `Fission-AI/OpenSpec` )



106786 active included


63754 active included


51404 active included



BMAD Method 48209 active included
( `bmad-code-org/BMAD-METHOD` )



Spec Kitty
( `Priivacy-ai/spec-kitty` )

Reversa (article + framework)



1273 active included (at the threshold)


1100 active included (at the threshold)



claude-code-spec-workflow 3748 no push since excluded for inactivity
2025-09



Spec-Flow
( `marcusgoll/Spec-Flow` )



85 active excluded for low traction



Tessl (tile SDD) 38 commercial excluded; kept as an ecosystem
reference


The final set has six object-frameworks: GitHub Spec Kit, OpenSpec, BMAD Method, Get
Shit Done (GSD), Spec Kitty and Reversa. The candidates below the threshold or inactive were
recorded as excluded, with the respective justification. Figure 1 summarizes the funnel of the
directed sweep, from the survey of candidates to the final set.
**Extraction** **and** **synthesis.** We characterized each framework of the final set from its official
documentation and repository, according to the six dimensions of the taxonomy proposed in
Section 4 (specification, context, roles, execution, validation and portability). The synthesis is
comparative and qualitative. Section 6 confronts the six frameworks dimension by dimension,
points out recurring patterns and maps risks. We treat the productivity claims from the primary
sources qualitatively; when they lack independent evaluation, they become a limitation, never a
number of our own.
**Source** **confidence.** Most object-frameworks have not gone through independent academic
evaluation. So we classify the evidence base of each one, to make the bias risk of each characterization explicit. Table 2 records, per framework, the type of primary source, whether independent
academic evaluation exists, the maturity (traction) and a confidence level. That level is the
authors’ judgement, not a measurement: it only weights each source in the synthesis. Lowerconfidence sources, such as product documentation without external evaluation or low-traction
frameworks, enter as evidence to confront with the formal literature, not as conclusive proof.


4

![](../images/source-p5-1.png)



agents and runtimes;
closed IDEs and platforms;



Functional inclusion filter



(excluded by category):





agent-building SDKs



3 excluded:
1 inactive (no push);
1 with low traction;
1 kept as an
ecosystem reference



![](../images/source-p5-2.png)

Final set of object-frameworks

n = 6


Spec Kit, OpenSpec, BMAD Method,
Get Shit Done (GSD), Spec Kitty and Reversa


Figure 1: Funnel of the directed search: candidates raised in primary and secondary sources,
functional inclusion filter, traction filter and final set of six object-frameworks.


**Limitations** **of** **the** **method.** The directed search prioritizes depth of characterization over
exhaustiveness of the ecosystem; low-traction or very recent frameworks may have been left out.
Measuring traction by stars and activity is an imperfect indicator of adoption and of quality,
and unstable over time: the values in Table 1 are a May 2026 snapshot and tend to change.
Part of the primary sources is grey literature with possible promotional bias, which we mitigate
by confronting the claims with the formal literature and by reporting uncertainties explicitly.
The dimensional scoring in Section 6 was done by a single rater, without a second independent
coder; we do not report inter-rater reliability, which is a threat to the objectivity of the rubric
and remains future work. We also declare a conflict of interest: the Reversa framework [19] is
authored by the author of this study. It meets the traction threshold like the other included
frameworks, but, to mitigate the conflict, it receives the same critical analysis and the same record
of risks, without preferential treatment. The dimensional scores reported in Section 6 express
the authors’ judgement from official documentation: they serve as a comparative instrument
replicable from explicit criteria, not as a third-party-validated empirical measurement.
