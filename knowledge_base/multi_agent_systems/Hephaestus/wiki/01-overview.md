> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Hephaestus is a semi-structured agentic framework where agents dynamically create Kanban-ticketed tasks in any phase so workflows branch themselves from discoveries instead of predefined instructions.
## Key points
- Hephaestus defines logical phase types (e.g. "Plan → Implement → Test") and lets agents create tasks in ANY phase based on what they discover, rather than requiring predefined instructions for every branch (README.md:70, README.md:81).
- A validation agent that finds an optimization creates a Phase 1 investigation task while continuing its own work, and another agent picks it up, so the workflow branches without predicted branching logic (README.md:83, README.md:89).
- The canonical phase model is Phase 1 Analysis (understanding, planning, investigation), Phase 2 Implementation (building, fixing, optimizing), and Phase 3 Validation (testing, verification, quality checks) (README.md:77, README.md:79).
- The PRD-to-build example fans out from 1 analysis task into 5 parallel Phase 2 component builds, then Phase 3 testing spawns new branches for optimizations and bug fixes with fix → retest loops (README.md:101, README.md:169).
- Coordination runs through Kanban tickets with blocking relationships plus Guardian monitoring that validates alignment with phase goals and tracks coherence (README.md:170, README.md:214).
- Hephaestus is positioned as "semi-structured": phase definitions, done definitions, Guardian validation, and ticket dependencies give structure, while agents write task descriptions on the fly (README.md:210, README.md:220).
- Hephaestus Dev ships 5 production-ready development workflows (PRD to Software Builder, Bug Fix, Index Repository, Feature Development, Documentation Generation) run via `run_hephaestus_dev.py` (README.md:42, README.md:53).
- Runtime prerequisites are Python 3.10+, tmux, Git, Docker (Qdrant), Node.js/npm, a CLI agent runner (Claude Code / OpenCode / Droid / Codex), and LLM API keys, validated by `check_setup_macos.py` (README.md:232, README.md:247).
---
## Vision and problem
Hephaestus asks: "What if AI workflows could write their own instructions as agents discover what needs to be done?" (README.md:16). The motivating problem is complex software tasks such as "Build me an authentication system with OAuth, JWT, rate limiting, and comprehensive tests" (README.md:64), where traditional frameworks require that "every branch needs predefined instructions" written upfront for every anticipated scenario (README.md:66).

The proposed alternative is to "Define logical phase types that are needed to solve problems - like "Plan → Implement → Test" - and let agents create tasks in ANY phase based on what they discover" (README.md:70).

## Self-branching phase model
Phase types (README.md:76, README.md:79):

| Phase | Work type |
|---|---|
| Phase 1 (Analysis) | Understanding, planning, investigation |
| Phase 2 (Implementation) | Building, fixing, optimizing |
| Phase 3 (Validation) | Testing, verification, quality checks |

Core rule: "Agents can spawn tasks in any phase they want" (README.md:81). The chunk's example sequence is verbatim (README.md:85, README.md:89):

1. **Creates a Phase 1 investigation task**: "Analyze auth caching pattern - could apply to 12 other API routes for 40% speedup"
2. **Keeps working** on their validation task
3. Another agent picks up the investigation task and explores it

This produces "a **branching tree of tasks** that grows based on actual discoveries, not anticipated scenarios" (README.md:91).

## PRD example: workflow that builds itself
Input: "Build a web application with authentication, REST API, and a React frontend" (README.md:99). The Phase 1 agent identifies 5 components — Authentication system, REST API layer, React frontend, Database schema, Background workers — and spawns **5 Phase 2 tasks** for parallel building (README.md:101, README.md:108).

Discovery branches (README.md:110, README.md:120, README.md:133):

- Phase 2 REST API build spawns Phase 3 "Test the REST API endpoints"; the tester observes "The auth endpoints use a caching pattern that reduces database queries by 60%" and spawns Phase 1 "Analyze auth caching pattern — could apply to other API routes for major performance gain", which leads to Phase 2 "Apply caching pattern to all API routes" and re-validation.
- A separate Phase 3 auth test fails and spawns Phase 2 "Fix auth token expiry validation — current implementation allows expired tokens", followed by Phase 3 "Validate auth fixes".

Resulting structure, verbatim mermaid from chunk (README.md:143, README.md:163):

```mermaid
graph TB
    P1[Phase 1: Analyze PRD<br/>Creates 5 tickets] --> P2A[Phase 2: Build Auth]
    P1 --> P2B[Phase 2: Build API]
    P1 --> P2C[Phase 2: Build Frontend]

    P2B --> P3B[Phase 3: Test API]
    P3B -->|discovers optimization| P1New[Phase 1: Investigate Caching<br/>NEW BRANCH]
    P3B -->|testing continues| P3Done[API Validated]

    P1New --> P2New[Phase 2: Implement Caching]
    P2New --> P3New[Phase 3: Validate Optimization]

    P2A --> P3A[Phase 3: Test Auth]
    P3A -->|tests fail| P2Fix[Phase 2: Fix Auth Bug]
    P2Fix --> P3Retest[Phase 3: Retest Auth]

    style P3B fill:#fff3e0
    style P1New fill:#e1f5fe
    style P2Fix fill:#ffebee
```

Summarized as: "Started with 1 analysis task; Branched into 5 parallel implementation tasks; One testing phase discovered optimization → spawned 3-phase investigation branch; Another testing phase found bugs → spawned fix → retest loop; All coordinated through Kanban tickets with blocking relationships" (README.md:166, README.md:170).

## Semi-structured sweet spot
Contrast drawn in chunk (README.md:186, README.md:190):

| Approach | Property |
|---|---|
| Traditional workflows | Predict every scenario upfront → rigid plan → breaks when reality diverges |
| Hephaestus approach | Define work types → agents discover → workflow adapts in real-time |

Why "semi-structured" (README.md:194, README.md:209):

- Fully structured: require predefined prompts, fixed-instruction branches/loops, must anticipate discoveries upfront (README.md:198, README.md:201).
- Fully unstructured: no coordination, duplicate work, contradictory changes, no success criteria (README.md:203, README.md:207).
- Hephaestus: phase definitions, dynamically written task descriptions, Kanban tickets with blocking relationships, Guardian monitoring, real-time adaptation (README.md:209, README.md:214).

Structure where it matters is listed as phase types, done definitions, Guardian alignment validation, and ticket dependency tracking; flexibility is agents creating task descriptions on the fly, no predefined branches, discovery-driven expansion (README.md:216, README.md:222).

## Hephaestus Dev workflows
Pre-configured development setup with 5 workflows (README.md:42, README.md:50):

| Workflow | What it does |
|----------|--------------|
| **PRD to Software Builder** | Build complete software from a Product Requirements Document |
| **Bug Fix** | Analyze, fix, and verify bugs systematically |
| **Index Repository** | Scan and index a codebase to build knowledge in memory |
| **Feature Development** | Add features to existing codebases following patterns |
| **Documentation Generation** | Generate comprehensive docs for existing codebases |

Run verbatim (README.md:52, README.md:54):

```bash
python run_hephaestus_dev.py --path /path/to/project
```

## Prerequisites and setup validation
Prerequisites (README.md:230, README.md:238):

| Requirement | Notes |
|---|---|
| Python 3.10+ | Runtime |
| tmux | Terminal multiplexer for agent isolation |
| Git | Project must be a git repository |
| Docker | For running Qdrant vector store |
| Node.js & npm | For the frontend UI |
| Claude Code, OpenCode, Droid, or Codex | CLI AI tool that agents run inside |
| API keys | OpenAI, OpenRouter, Anthropic (also Azure OpenAI, Google AI Studio) |

Setup check on macOS, verbatim (README.md:242, README.md:248):

```bash
python check_setup_macos.py
```

It checks CLI tools (tmux, git, docker, node, npm, Claude Code), `.env` API keys, MCP servers, config files/working directory, running services (Docker, Qdrant), and Python/frontend dependencies, emitting a color-coded report (README.md:250, README.md:258). Project status is Alpha, license AGPL-3.0 (README.md:310).

**Covers:** repo overview (`README.md` vision, phase/ticket/Guardian model, PRD branching example, Hephaestus Dev, prerequisites/setup); macro-component inventory (`.claude/`, `.github/`, `.venv-mcp/`, `config/`, `design_docs/`, `example_workflows/`, `examples/`, `frontend/`, `scripts/`, `src/`, `tests/`, `website/`, top-level files)
