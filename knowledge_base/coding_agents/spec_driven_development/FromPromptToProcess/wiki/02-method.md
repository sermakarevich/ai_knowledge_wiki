> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Method — Directed Comparative Study
**In one sentence:** The study uses a directed, non-exhaustive qualitative search of formal plus grey literature to select six process-support frameworks for AI development agents, filtering by a four-condition functional criterion and a traction floor (≥1,000 stars, push in last six months), then characterizing each from official documentation along six taxonomy dimensions.
## Key points
- The study is explicitly **not a systematic review**: it follows Garousi et al. [9] on grey literature and Kitchenham et al. [17] on criteria transparency, but claims neither exhaustive coverage nor a complete systematic protocol.
- The unit of analysis is fixed before selection: an artifact counts only if it (1) supports the AI development cycle beyond pointwise code generation, (2) is used by a developer who already operates an agent, (3) is not itself the agent/IDE/closed platform, and (4) is not a general agent-building SDK.
- By category exclusion, agents/runtimes (Claude Code, Codex, Gemini CLI), closed IDEs/platforms (including Google Antigravity and Kiro), and agent-building SDKs (CrewAI, Agno, Google ADK, LangChain, LangGraph, AutoGen) are out of scope.
- Traction was measured via the GitHub API on May 26–28, 2026 (snapshot in `notes/traction_snapshot.csv`): included frameworks range from 110,000-scale stars (Spec Kit: 106,786) down to threshold cases (Spec Kitty: 1,273; Reversa: 1,100), while a 3,748-star candidate was excluded for no push since 2025-09.
- The final set is six object-frameworks: GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec Kitty, and Reversa; Spec-Flow (85 stars) and Tessl (38, commercial) were excluded, with Tessl kept only as an ecosystem reference.
- Each framework is characterized from official documentation and repository along the six dimensions from Section 4 (specification, context, roles, execution, validation, portability), with comparative qualitative synthesis in Section 6 and productivity claims treated as limitations when unevaluated.
- Confidence and limitations are made explicit: most frameworks lack independent academic evaluation, confidence levels are authors' judgement rather than measurement, dimensional scoring in Section 6 used a single rater with no inter-rater reliability, and Reversa is declared as an author conflict of interest receiving the same critical treatment.
---
## Study design
**Covers:** Section 2 Method

A comparative study of frameworks supporting AI software development, grounded in a directed and qualitative search of primary sources rather than an exhaustive systematic review. It combines:

- **Formal literature** (articles and preprints) — grounds the state of the art and discussion of risks.
- **Grey literature** (official documentation, repositories, public comparisons) — the primary source about the object-frameworks, which generally lack independent academic evaluation.

The object is not the whole field of agents in software engineering but a delimited set of support frameworks, so selection follows a directed and purposeful search, not a string sweep of bibliographic databases. Selection is non-exhaustive: it prioritizes depth of characterization over ecosystem coverage.

## Functional inclusion criterion
**Covers:** Section 2, inclusion criterion

An artifact enters as an object-framework only when it satisfies all four conditions at once:

1. **Process-support function.** Supports the AI software development cycle through specification, planning, context organization, roles, workflows or validation — not only pointwise code generation.
2. **Centered on the user of an agent.** Used by a developer who already operates a development agent (e.g., Claude Code, OpenAI Codex CLI, Gemini CLI); the agent is the environment and the framework is the support tool running over it.
3. **Not the agent, IDE or closed platform itself.** Excludes agents/runtimes and proprietary IDEs/platforms that embed the agent, since they are not reusable support layers over an external agent.
4. **Not an agent-building SDK.** Excludes general-purpose agent-system libraries/SDKs, which serve agent engineering rather than direct support of software development by agent users.

Excluded by category under this rule: agents/runtimes (Claude Code, Codex, Gemini CLI); closed IDEs and platforms (among them Google Antigravity and Kiro); agent-building SDKs (CrewAI, Agno, Google ADK, LangChain, LangGraph and AutoGen).

## Sources of the directed search
**Covers:** Section 2, directed search sources

The directed search covered:

- documentation and official repository of each candidate;
- community-curated lists (including _awesome_ collections on specification-driven development and on extensions for development agents);
- public comparisons of Spec-Driven Development tools [7, 22, 2, 1].

Each candidate was confronted against the functional inclusion criterion. Reversa, besides being a formally published object of study [19] and already part of the formal-literature corpus, meets the traction threshold below; because it is authored by the author of this study, the conflict of interest is declared (see Limitations).

## Traction filter and triage
**Covers:** Section 2, traction measurement; Table 1; Figure 1

A second filter prevents selection from reflecting only editorial visibility: traction requires adoption above an explicit floor plus recent activity — at least 1,000 GitHub stars AND at least one push in the last six months. Below-threshold or inactive candidates were dropped. Measured via the GitHub API between May 26 and 28, 2026, recording stars and last-activity date per repository; snapshot in `notes/traction_snapshot.csv`.

| Candidate (repository) | Stars | Activity | Decision |
| --- | --- | --- | --- |
| GitHub Spec Kit (`github/spec-kit`) | 106786 | active | included |
| Get Shit Done, GSD (`gsd-build/get-shit-done`) | 63754 | active | included |
| OpenSpec (`Fission-AI/OpenSpec`) | 51404 | active | included |
| BMAD Method (`bmad-code-org/BMAD-METHOD`) | 48209 | active | included |
| Spec Kitty (`Priivacy-ai/spec-kitty`) | 1273 | active | included (at the threshold) |
| Reversa (article + framework) | 1100 | active | included (at the threshold) |
| claude-code-spec-workflow | 3748 | no push since 2025-09 | excluded for inactivity |
| Spec-Flow (`marcusgoll/Spec-Flow`) | 85 | active | excluded for low traction |
| Tessl (tile SDD) | 38 | commercial | excluded; kept as an ecosystem reference |

Table 1: Traction triage of the candidates (GitHub, May 2026).

The final set has six object-frameworks: GitHub Spec Kit, OpenSpec, BMAD Method, Get Shit Done (GSD), Spec Kitty and Reversa. Below-threshold or inactive candidates were recorded as excluded with justification.

Figure 1 summarizes the funnel from surveyed candidates through the functional-inclusion filter and traction filter to the final n = 6 set:

![Funnel of the directed search, part 1](images/source-p5-1.png)

![Funnel of the directed search, part 2](images/source-p5-2.png)

Figure 1: Funnel of the directed search: candidates raised in primary and secondary sources, functional inclusion filter, traction filter and final set of six object-frameworks.

## Extraction, synthesis and source confidence
**Covers:** Section 2, extraction/synthesis and confidence

- **Extraction and synthesis:** each final-set framework was characterized from its official documentation and repository according to the six taxonomy dimensions proposed in Section 4 (specification, context, roles, execution, validation and portability). Synthesis is comparative and qualitative; Section 6 confronts the six frameworks dimension by dimension, identifies recurring patterns, and maps risks. Productivity claims from primary sources are treated qualitatively — when they lack independent evaluation they become a limitation, never a number of the authors' own.
- **Source confidence:** because most object-frameworks lack independent academic evaluation, Table 2 records per framework the primary-source type, whether independent academic evaluation exists, maturity (traction), and a confidence level. That level is the authors' judgement, not a measurement, and only weights each source in the synthesis. Lower-confidence sources (e.g., product documentation without external evaluation, low-traction frameworks) enter as evidence to confront with the formal literature, not as conclusive proof.

## Limitations of the method
**Covers:** Section 2, limitations

- Directed search prioritizes depth over exhaustiveness; low-traction or very recent frameworks may have been left out.
- Traction by stars plus activity is an imperfect indicator of adoption and quality and unstable over time: Table 1 values are a May 2026 snapshot and tend to change.
- Part of the primary sources is grey literature with possible promotional bias, mitigated by confronting claims with the formal literature and reporting uncertainties explicitly.
- Dimensional scoring in Section 6 was done by a single rater without a second independent coder; no inter-rater reliability is reported, which threatens rubric objectivity and remains future work.
- Conflict of interest declared: the Reversa framework [19] is authored by the author of this study. It meets the traction threshold like the others but, to mitigate the conflict, receives the same critical analysis and risk record without preferential treatment. Dimensional scores in Section 6 express the authors' judgement from official documentation — a comparative instrument replicable from explicit criteria, not a third-party-validated empirical measurement.
