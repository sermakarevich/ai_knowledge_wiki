[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Roles and Shared Memory: Orchestrator, Perceptors, Proposers
**In one sentence:** The Orchestrator manages launch, stopping, resumption and rollback and coordinates approved interventions, while four Perceptors supply continuous diagnosis and three Proposers develop ranked candidates through evidence-based deliberation, all linked by persistent shared records.
## Key points
- The Orchestrator schedules observations and deliberation, evaluates recommendations against current training state, coordinates approved interventions, verifies their actual activation, and records intervention and recovery history.
- Four Perceptors examine complementary signals: Train (gradients, losses, numerical stability), Rollout (training rewards, sample quality, generated behavior), Eval (performance and failure modes under the fixed evaluation protocol), and Efficiency (progress, throughput, runtime failures).
- Three Proposers independently examine the same evidence: the Tuner develops local adjustments to existing mechanisms, the Innovator explores alternative mechanisms within the task, and the Reviewer traces implementation defects and counterexamples.
- A synchronous observation barrier gathers Perceptor reports and freezes their signals and initial evidence into a common discussion batch; an ordinary observation cycle without a signal leaves training to continue.
- Deliberation runs at most five rounds (proposal generation, critique, revision, ranking, voting), aggregates rankings with Borda scoring, advances at most two candidates, and publishes a 3:0 or 2:1 recommendation with dissenting views retained.
- Interventions take three forms — `ak ∈ NONE, HOT(δk), COLD(δk, bk)` — where HOT retains parameters and runtime state and COLD restores them from a compatible complete checkpoint `bk` with the modified configuration.
- Follow-up compares post-intervention evidence against a pre-intervention reference under the unchanged evaluation protocol; persistent failure or regression prompts rollback or renewed deliberation.
---
## Orchestrator: coordination and execution control
> "The Orchestrator manages launch, stopping, resumption, and rollback, schedules observations and deliberation, and evaluates recommendations against the current training state. It coordinates approved interventions, verifies their actual activation, and records the resulting intervention and recovery history."

- Reviews recommendation evidence and approves, defers, rejects, or requests further investigation.
- Before approving, checks that the expected effect can be assessed against a pre-intervention reference and identifies the evidence needed for the next review.
- Can request a targeted observation from the appropriate role when a decision depends on a missing fact.
- Interventions can change rewards, losses, advantage computation, or data selection, and can repair implementation defects; the task configuration defines the permitted scope, while the evaluation protocol remains fixed.
- For COLD: coordinates checkpointing and shutdown, authorizes the patch and regression checks, and resumes from a compatible checkpoint; when the run has already failed, recovery uses an existing complete checkpoint.

## Perceptors: continuous perception and diagnosis
- Four roles with RL-specific tools and procedures, each linking issue signals to the relevant run, step, and evidence window.
- Each Perceptor follows a predefined workflow for collecting fresh evidence, using tools to compute rolling statistics and trends; the LLM interprets evidence and chooses focused follow-up queries (e.g., checks a gradient spike against losses and clipping, or falling entropy in context of training progress to distinguish collapse from ordinary convergence).
- Explicit rules cover clear triggers, including verified NaN/Inf values and a configured streak of evaluations without a new best score.
- Before issuing a signal, a Perceptor links observed behavior to its run, step, measurement window, and source artifacts.

## Proposers: improvement research and candidate review
- Each candidate specifies the target problem, a mechanism hypothesis, a concrete modification, the expected observable effects, and unresolved questions.
- During development and revision, Proposers inspect code, metrics, and historical evidence; they can perform applicable CPU-only tests or replay stored training trajectories in isolated working directories (e.g., a reward-rule change checked against past misjudgments and previously correct cases; a filtering change checked for sample-group integrity and replenishment behavior).
- Cross-examination, code inspection, and applicable CPU-only checks refine candidates into a recommendation with a concrete modification, expected effects, and supporting evidence.
- Progression formalized as (Eq. 2):

| Symbol | Meaning per chunk |
|---|---|
| `Ek0` | frozen initial evidence |
| `Gj` | proposal procedure of Proposer j |
| `Ck0` | collected initial candidates (`Ck0 = Σj Gj(Ek0, Hk)` per chunk notation) |
| `ak = Debate(Ck0, Ek, Hk)` | deliberation output; Orchestrator reviews `ak` and its evidence to determine applied action |

## Persistent memory and shared records
- Local histories retain role-specific observations and experience; shared records connect runs, evidence, candidates, checks, and interventions.
- Retrieving these records allows agents to reuse prior analysis and check its relevance to the current state.
- Checkpoint lineage distinguishes the trajectory inherited by the current run from other attempts retained as research experience.
- Runtime receipts confirm activation; Perceptors use intervention records to interpret fresh observations; interventions and observed effects enter shared history for subsequent decisions.

## Evidence-based deliberation protocol
- Deliberation proceeds through proposal generation, critique, revision, ranking, and voting, for at most five rounds; it can end earlier when all three Proposers explicitly endorse the same eligible candidate in a completed round.
- Each Proposer ranks candidates by expected benefit under the fixed evaluation protocol and strength of supporting evidence, considering whether intervention is needed, plus risk, reversibility, cost of interrupting training, and overlap with other candidates.
- Borda aggregation: with m surviving candidates, each ranking awards m points to the first choice, decreasing by one to a single point for the last; scores summed across the three Proposers; at most two candidates advance, ties resolved by candidate identifier.
- Each Proposer then casts one vote with a rationale, producing a 3:0 or 2:1 recommendation; a sole finalist still requires three confirmation votes.
- Failed checks or unresolved blockers prevent publication; the recommendation retains dissenting views and unresolved questions.

## Process-level intervention (NONE / HOT / COLD)
- Action set (Eq. 3): `ak ∈ NONE, HOT(δk), COLD(δk, bk)`, where `δk` is a control update, code patch, or data modification, and `bk` is a compatible, complete checkpoint.
- NONE leaves the training configuration unchanged.
- HOT applies controls supported by the running backend at an allowed training-step boundary; a Proposer selects HOT only when the complete modification fits the documented online-control interface and is permitted by the task configuration; the Orchestrator verifies the running backend actually consumes the proposed controls.
- COLD handles code, configuration, or data changes requiring stopping the run (e.g., replacing a supported policy-loss object can be HOT, whereas changing the data loader or editing training code requires COLD); the readiness check rejects HOT patches that modify files outside the online-control file.
- State update (Eq. 4) with `x−k = (θk, zk, ck)` (model parameters, training runtime state, effective configuration) immediately before execution:

| Action | Resulting state |
|---|---|
| NONE | `x−k` (unchanged) |
| HOT(δk) | `(θk, zk, ck ⊕ δk)` — retains current parameters and runtime state |
| COLD(δk, bk) | `(θbk, zbk, ck ⊕ δk)` — restores parameters and runtime state from `bk`, continues with modified configuration |

- `z` groups optimizer, trainer, rollout, and data-consumption states; `⊕` applies the modification and reconciles which effective controls carry forward.
- The Orchestrator records the actual change, its effective position (r, s), intended effects, and recovery information.
- Assessment examples: for a numerical repair, checks for finite updates and resumed progress; for a reward adjustment, examines behavior of affected training examples; model performance assessed through the unchanged evaluation protocol.
- Verified fixes and beneficial changes are retained; when samples or evaluations are still pending, the Orchestrator specifies the next observation and continues monitoring.

**Covers:** Specialized roles (Perceptors, Proposers, Orchestrator) and shared records/memory (chunk 03-orchestrator-coordination-and-execution-control)
