> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# B Task Construction Pipeline
**In one sentence:** Search-Engine Bench is built through a three-stage pipeline — candidate sourcing and specification design, expert screening and deduplication, then packaging, verifier validation and pilot trials — that keeps each task's user prompt, workspace, resource limits and isolated verifier strictly aligned.
## Key points
- The benchmark totals **47 tasks**: 23 single-domain, 6 multi-domain, and 18 general-domain tasks.
- Candidates come from two tracks: **15 experience-driven tasks** abstracted from production search bottlenecks and **32 research-inspired tasks** adapted from recent information-retrieval research at venues such as SIGIR, ACL, ICML, and WWW (Table 4).
- Every draft follows a unified specification protocol that is outcome-driven and method-agnostic, separates public inputs from isolated held-out queries and labels, defaults to CPU with at most a single GPU when training or neural inference requires it, and sizes each workload to be solvable within **1–6 hours**.
- Every drafted specification is screened independently by **three domain reviewers** among the authors, and a candidate is accepted only if it satisfies all **five** screening criteria.
- Screening rejects contrived or near-duplicate tasks: candidates are deduplicated by underlying technical bottleneck rather than surface domain, and only the single most representative formulation is retained when proposals differ only in corpus topic or file format.
- Each task is packaged in the **Harbor framework** with separate development and verification Docker containers on shared CPU or GPU base images, with corpora, checkpoints and dependencies pinned to immutable revisions and verified via SHA-256 checksums.
- Before release, every package passes contract checks, reference-submission tests, defective-submission tests, and **two rounds** of agent-in-the-loop auditing; any substantive revision to prompt, environment or verifier triggers full re-execution of validation and pilot trials.
---
## B Task Construction Pipeline

Constructing Search-Engine Bench requires:

> "turning open-ended search problems into self-contained, reproducible engineering tasks whose user prompt, workspace, resource limits, and isolated verifier remain strictly aligned."

Following the three-stage pipeline in Section 2.1, the appendix details candidate sourcing and specification design (Section B.1) and expert screening and deduplication (Section B.2), then covers task implementation, packaging, and verifier validation alongside pilot trials and iterative refinement (Section B.3).

## B.1 Candidate Sourcing and Specification Design

Tasks originate from two complementary tracks (Table 4):

| Track | Count | Source |
|---|---:|---|
| Experience-driven | 15 | Recurring bottlenecks in production search systems — such as building a multi-threaded BM25 engine from scratch, serving dense vectors under tight memory limits, pruning sparse indexes, and adapting retrievers or rerankers on a single GPU |
| Research-inspired | 32 | Recent information-retrieval research across top-tier venues such as SIGIR, ACL, ICML, and WWW |

Many source papers evaluate static runs or reference implementations offline rather than framing an interactive, resource-bounded system-building task. Task authors draft experience-driven candidates directly from production bottlenecks, whereas for research-inspired candidates they use frontier AI agents to extract core search requirements from published papers and frame them as open-ended engineering tasks **without prescribing each paper's method**.

Every draft follows a unified specification protocol:

| Protocol element | Requirement |
|---|---|
| Outcome-driven, method-agnostic scope | Each specification defines a concrete search need, target CLI or artifact interface, and measurable evaluation objective, while leaving architectural, algorithmic, and training choices open rather than prescribing a specific method. |
| Strict asset and visibility boundaries | Every candidate explicitly separates public inputs (corpus, validation examples, optional working baseline, and pinned local models) from isolated held-out queries and labels, with verified data provenance and licensing. |
| Single-host resource budgets | Compute defaults to CPU and allocates at most a single GPU only when model training or neural inference requires it. Concrete bounds on RAM, storage, build time, and query latency or scoring calls rule out brute-force shortcuts while keeping tasks solvable within 1–6 hours without hardware-specific optimization. |
| Consistent structural contracts | New specifications align their interface, isolation, and verification patterns with established benchmark tasks, while sizing datasets and setting resource limits and baseline thresholds independently for each workload. |

## B.2 Expert Screening and Deduplication Criteria

Every drafted specification undergoes independent screening by three domain reviewers among the authors before implementation. Rather than maximizing raw task count, candidates are filtered so that each retained problem tests a distinct, practical engineering capability. A candidate is accepted only if it satisfies all five criteria:

| Criterion | Test applied |
|---|---|
| Practical realism | The search scenario, deliverable interface, and operational constraints must reflect genuine search-system development needs. Contrived puzzles or artificial formatting constraints that rarely arise in real retrieval workflows are rejected. |
| Optimizability and headroom | Within the 1–6 hour development window and single-host compute budget, off-the-shelf or trivial baselines must either fall short of quality or efficiency gates or leave clear headroom for improvement, whereas targeted system- and model-level co-design yields measurable, continuous gains. |
| Bottleneck deduplication | Candidates are deduplicated by underlying technical bottleneck rather than surface domain. When multiple proposals target the same core challenge — such as standard dense-retriever fine-tuning, generic two-stage reranking, or identical metadata filtering logic — and differ only in corpus topic or file format, only the single most representative formulation is retained and the rest discarded. |
| Objective, reproducible verifiability | Held-out effectiveness and efficiency must be measurable deterministically or through a rubric-guided equivalence judge for open-ended answers with low run-to-run variance. Candidates relying on unstable external services, unpinned corpora, or noisy timing conditions that cannot be controlled via container quotas or paired baselines are excluded. |
| Shortcut resistance and isolation | A task must admit clean separation between public development assets and private held-out evaluation. Settings where answers can be recovered from public web corpora, leaked metadata, or memorizing small label sets without building a generalizable search system are filtered out. |

## B.3 Task Implementation, Verifier Validation, and Pilot Trials

Accepted specifications proceed through natural-request rewriting, containerized packaging and verifier validation, and agent-in-the-loop pilot trials before release.

### Natural-Request Rewriting and Equivalence Audit

Authors rewrite each structured specification into a coherent, natural-language user request grounded in a concrete search scenario and intended use, to mirror realistic developer workflows rather than synthetic checklist prompts.

During this rewrite they perform a bidirectional equivalence audit across the structured source, user-facing prompt, workspace documentation, and verifier: every interface contract, input–output schema, resource limit, permitted API, and public quality threshold must be preserved verbatim in meaning, without introducing unstated hidden requirements, artificial personas, or implementation hints. The structured authoring source and maintainer notes are excluded from the agent's container environment.

### Task Packaging and Verifier Validation

Each task is packaged in the Harbor framework with separate development and verification Docker containers built on shared CPU or GPU base images. All corpora, pretrained checkpoints, and software dependencies are pinned to immutable revisions and verified via SHA-256 checksums, while held-out queries, relevance labels, and grading scripts reside exclusively inside the isolated verifier image.

Before pilot trials, authors validate every package:

- **Contract checks** ensure CPU or GPU allocation, memory and storage limits, and network gateway rules match the specification.
- **Reference submissions** test that the verifier builds or loads deliverables and computes expected scores within runtime limits.
- **Defective and rule-violating submissions** — including malformed outputs, timeouts, hard-coded predictions, modified frozen weights, unauthorized external calls, and verifier tampering — must be rejected with zero score by both deterministic checks and the trajectory compliance judge, while separating submission violations from platform errors.

### Pilot Trials and Iterative Refinement

Every validated package undergoes two rounds of agent-in-the-loop auditing before release:

1. **First round:** A coding agent inspects the solver-visible prompt and workspace against the verifier to catch contract mismatches, such as undocumented edge-case formats or ambiguous tie-breaking rules.
2. **Second round:** End-to-end development and verification pilot trials are run with coding agents. Domain experts review the resulting held-out scores, execution trajectories, validation experiments, and compliance-judge logs to verify task soundness, solvability, appropriate difficulty and optimization headroom, and shortcut resistance.

This review distinguishes genuine agent capability bottlenecks from task defects, such as ambiguous wording, missing runtime packages, scoring errors, or overly tight timeouts. Identified task defects are repaired without lowering the intended algorithmic or systems difficulty, and any substantive revision to the prompt, environment, or verifier triggers a full re-execution of verifier validation and pilot trials so that all audit evidence reflects the final released task.

**Covers:** Appendix B Task Construction Pipeline — Section B introduction and Sections B.1–B.3 (candidate sourcing and specification design; expert screening and deduplication; task implementation, verifier validation, and pilot trials). The chunk also opens with a task-name listing and the total of 47 tasks (23 single-domain, 6 multi-domain, 18 general-domain).
