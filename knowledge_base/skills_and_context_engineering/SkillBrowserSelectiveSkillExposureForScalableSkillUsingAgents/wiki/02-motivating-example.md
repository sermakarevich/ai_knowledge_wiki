[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Motivating Example (Figure 1)
**In one sentence:** Figure 1 contrasts progressive disclosure (distracted by excessive Skill metadata) and static retrieval (misled by a noisy user query) with SKILLBROWSER, where the agent formulates a capability-oriented query and loads the required Skill on demand to reach a correct solution.
## Key points
- Figure 1(a): progressive disclosure exposes excessive Skill metadata to the agent and distracts it from loading the required Skill.
- Figure 1(b): static retrieval is misled by a noisy user query and fails to surface the required Skill.
- Figure 1(c): SKILLBROWSER lets the agent formulate a capability-oriented query and retrieve the required Skill on demand, enabling a correct solution.
- SKILLBROWSER is a Meta-Skill-managed framework for selective Skill exposure over large Skill repositories, changing access from passive exposure to agent-controlled acquisition.
- The agent can decide whether external Skills are needed, formulate structured capability-oriented queries, and load retrieved Skill contents on demand during problem solving.
- Selective Skill Exposure is formulated as exposing only the information necessary for the agent's current solving need, avoiding both irrelevant metadata and unnecessary procedural contents.
- The chunk identifies two complementary failures of existing paradigms: metadata-level context pollution under progressive disclosure and capability misalignment or unnecessary Skill exposure under static retrieval.
---
## Figure 1 panels
**Covers:** Figure 1 caption, panels (a)–(c)

| Panel | Mechanism | Outcome (per caption) |
|---|---|---|
| (a) Progressive disclosure | Exposes excessive Skill metadata to the agent | Distracts it from loading the required Skill |
| (b) Static retrieval | Selects from noisy user query | Misled by noisy user query |
| (c) SKILLBROWSER | Agent formulates capability-oriented query and retrieves required Skill on demand | Enables a correct solution |

Verbatim caption:

> "Figure 1: Motivating example of Skill access over a large repository. (a) Progressive disclosure exposes excessive Skill metadata to the agent and distracts it from loading the required Skill, while (b) static retrieval is misled by a noisy user query. (c) SKILLBROWSER lets the agent formulate a capability-oriented query and retrieve the required Skill on demand, enabling a correct solution."

## Selective exposure framing
**Covers:** Section 1 proposal paragraphs; Section 3 Motivation formulation

- Rather than globally exposing Skill metadata or unconditionally injecting statically retrieved Skills, SKILLBROWSER equips the agent with a reusable Meta-Skill that governs access to the repository during reasoning.
- Workflow stated in chunk: identify current capability need, generate a targeted query, retrieve relevant Skills through SKILLGREP, and load selected Skill contents only on demand.
- Design claim: "repository scale is decoupled from the context visible to the agent, while unnecessary procedural content need not enter an already successful reasoning process."
- Problem formulation: "a scalable Skill access mechanism should expose only the information necessary for the agent's current solving need, avoiding both irrelevant metadata and unnecessary procedural contents."
- Existing paradigms described as imperfect: "progressive disclosure exposes metadata for a growing candidate catalog, while static retrieval exposes a small set of Skill contents selected from the initial task query."

## Contributions named in chunk
**Covers:** Contribution bullets in chunk lines 25–42

- Formulate Selective Skill Exposure as a central problem in scaling Agent Skills, with two failures: metadata-level context pollution under progressive disclosure and capability misalignment or unnecessary Skill exposure under static retrieval.
- Propose SKILLBROWSER, a Meta-Skill-managed framework allowing agents to decide whether external Skills are needed, formulate structured capability-oriented queries, and load retrieved Skill contents on demand during problem solving.
- Develop SKILLGREP, a capability-oriented Skill search system that expands Skill metadata into multiple retrieval views and applies hybrid retrieval to align agent-formulated needs with relevant Skills.
- Conduct experiments on SRA-Bench (Su et al., 2026), showing improved end-task performance over static retrieval and substantially reduced degradation from unnecessary Skill exposure on already-solvable instances.
