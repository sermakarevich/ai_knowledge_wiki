[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Multi-Stage Evaluation Pipeline (Stages 1–3)
**In one sentence:** SWE-Skills-Bench narrows 84,192 public skills to 49 testable SWE skills, pairs each with a fixed-commit GitHub project and templated requirement document to form (R, E, P, S) task instances, and converts every acceptance criterion into deterministic pytest verifiers for paired with/without-skill evaluation.
## Key points
- The pipeline starts from 84,192 public skills (from mcpmarket.com and awesome-agent-skills, created in 136 days) and yields 49 SWE skills via category selection, semantic filtering, and feasibility screening.
- Six of nine mcpmarket categories are retained as SWE-aligned and unit-testable: Developer Tools, Security & Testing, API Development, Data Science & ML, Deployment & DevOps, and Analytics & Monitoring.
- Semantic filtering keeps only concrete SWE actions such as "fix, build, and develop" and excludes generative or subjective skills; feasibility screening excludes repositories that are prohibitively large or costly to set up.
- The 49 skills split as Deployment & DevOps (13), Analytics & Monitoring (12), API Development (10), Data Science & ML (9), Security & Testing (4), and Developer Tools (1).
- Each skill produces approximately 10 task instances (Figure 3 caption states 565 instances; diagram states 550 (R, E, P, S) tuples), each pinning an authentic open-source GitHub project at a fixed commit with a Docker container.
- Every requirement document P follows a standardized template — Background, Requirement, File Operations, Acceptance Criteria — and never references the skill S; skill activation is purely physical injection (S copied into `~/.claude` only in the with-skill condition, after removing `.claude/skills`).
- Requirement-driven verification converts every acceptance criterion into deterministic pytest tests via a fixed "professional test engineer" prompt that enumerates testable behaviors, instantiates representative and edge-case scenarios, and verifies concrete outputs/structures rather than keyword heuristics.
---
## Pipeline overview (Figure 3)
**Covers:** Figure 3 and four-stage summary (Stage 1–Stage 4 framing)

> "We begin with 84,192 public skills and narrow them down through three filtering stages: category selection, semantic filtering, and feasibility screening. This process yields 49 SWE skills (Stage 1). Next, for each skill, we identify a matching GitHub project and generate 565 task instances of the form (R, E, P, S) (Stage 2). For each criterion in the requirements document P, we build deterministic verifiers using pytest unit tests (Stage 3). Finally, we run a paired evaluation that compares agent performance with and without the SKILL.md file, allowing us to measure the effectiveness of the skill (Stage 4)."

The chunk's four-stage summary:

| Stage | Name | Input → Output |
|---|---|---|
| 1 | Skill Curation | 84,192 public skills → 49 SWE skills |
| 2 | Task Instance Generation | Per skill: match GitHub project R, pin fixed commit, environment E, generate requirement doc P, multiple instances per skill (550–565 (R, E, P, S) tuples per Figure 3) |
| 3 | Requirement-driven Verifiers | For each requirement doc: understand requirement, extract accept criteria, pytest unit tests |
| 4 | Paired Evaluation | Agent + SKILL.md vs. agent only; requirement + unit tests; metrics measurement |

> "Our pipeline proceeds in four stages (Figure 3): (1) curating a representative set of SWE skills from large public repositories, (2) generating task instances by pairing each skill with a fixed-commit GitHub project and a requirement document, (3) designing deterministic verifiers that are traceable to the acceptance criteria in each requirement document."

## 3.1 Skill Curation (Stage 1)
**Covers:** Section 3.1

> "The skill ecosystem is vast (84,192 skills created in 136 days [9]) but highly heterogeneous in quality, scope, and evaluability. We curate a deterministic, unit-testable subset through a three-stage filtering pipeline."

| Filter step | Rule stated in chunk |
|---|---|
| Category selection | Scan the mcpmarket category leaderboard and select six of the nine core categories that "best align with software-engineering workflows and are amenable to unit-test evaluation": Developer Tools, Security & Testing, API Development, Data Science & ML, Deployment & DevOps, Analytics & Monitoring |
| Semantic filtering | Exclude generative or subjective skills, retaining only those that "target concrete SWE actions such as fix, build, and develop" |
| Feasibility screening | Exclude candidates whose associated repositories are "prohibitively large or incur high environment and setup costs" |

Resulting distribution (Figure 2(a) per chunk):

| Category | Count |
|---|---|
| Deployment & DevOps | 13 |
| Analytics & Monitoring | 12 |
| API Development | 10 |
| Data Science & ML | 9 |
| Security & Testing | 4 |
| Developer Tools | 1 |
| Total | 49 |

## 3.2 Task Instance Generation (Stage 2, Figure 4)
**Covers:** Section 3.2 and Figure 4 (Project Matching / Requirement Authoring / Skill Placement)

> "As shown in Figure 4, for each curated skill s, we construct approximately 10 task instances following a three-step procedure."

| Step | Mechanism stated in chunk |
|---|---|
| Project matching | "Identify an authentic open-source GitHub project" whose technology stack aligns with the skill's domain; "pinned at a fixed commit" for reproducibility; "we also create a docker container for running each project" |
| Requirement authoring | "Generate a natural-language requirement document" that is "specific to its target repository and skill-triggering conditions" and "Independent of skill content"; every P adheres to a standardized template: "(i) Background, providing the necessary task context; (ii) Requirement, defining the core objective; (iii) File Operations, specifying the files to be modified or created; and (iv) Acceptance Criteria, offering deterministic success metrics" |
| Skill placement | "Place the skill definition document in the project root" (diagram) / file-level injection: "the system removes the .claude/skills directory from the repository to eliminate interference from pre-existing skills"; "the skill document S is copied into the ~/.claude directory only when the experimental condition requires its use; otherwise, it is omitted"; "The agent automatically detects and integrates any skills present in this environment" |

> "Importantly, the requirement document P never references S, ensuring that the agent's behavior is governed strictly by the physical presence of the skill configuration."

> "Totally, for each skill, we generate around 10 instances where detailed distributions in Figure 2(b)."

## 3.3 Requirement-driven Verification (Stage 3)
**Covers:** Section 3.3

> "The core principle of SWE-Skills-Bench is requirement-driven verification. Rather than relying on subjective judgments, we convert every acceptance criterion in the requirement document P into objective, deterministic tests, ensuring that each test outcome is directly traceable to a specific requirement."

Test-generation procedure stated in chunk:

- Provide P "(together with repository metadata such as repo path, language, and available test commands) to a fixed 'professional test engineer' prompt template", which instructs the model to "(i) enumerate testable behaviors from each acceptance criterion, (ii) instantiate representative and edge-case scenarios, and (iii) encode them into a deterministic pytest test file with strong discriminative power (i.e., tests must run the produced code and verify concrete outputs/structures rather than keyword-level heuristics)."
- "The prompt also enforces structural constraints such as a minimum number of test cases and per-test docstrings. The prompt template is shown in Figure 6."
- "Concretely, for each instance we create a container from a base image, clone the target repository into the container workspace, and complete environment setup. We then pass the task document (i.e., the requirement document P) through the above prompt template to drive test generation, and use the task document as the prompt to Claude Code for implementation."

## 3.4 Task Formulation
**Covers:** Section 3.4

> "Each task instance is a tuple (R, E, P, S): a GitHub repository R pinned at a fixed commit and the corresponding containerized running environment, a natural-language requirement document P that specifies tasks, and optionally a skill document S."

> "The agent (claude code specifically) must produce code changes, configuration files, or execution artifacts that satisfy the requirements in P given the code repository R and environment E."

**Covers:** Sections 3.1–3.4 and Figures 3–4 (Stage 1 Skill Curation → Stage 2 Task Instance Generation → Stage 3 Requirement-driven Verification, plus task tuple (R, E, P, S) formulation)
