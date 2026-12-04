> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Evolution and Examples

**In one sentence:** `evolution/` is an async self-learning pipeline that reviews completed sessions, gates candidate skill revisions through spec/safety/effectiveness/human checks, and publishes approved skills, while `examples/` holds runnable demos for nearly every framework capability.

## Key points

- `NewService(reviewModel model.Model, opts ...Option) Service` builds the async review pipeline, and callers submit work via `EnqueueLearningJob(ctx, LearningJob{Session, Outcome, Scope})` where `Outcome` is an optional evaluator verdict and `Scope` pins the skill-sharing boundary (`evolution/service.go:25`, `evolution/service.go:77`, `evolution/types.go:40`).
- Every candidate change is a `Revision` with an `Action` (`create`/`update`/`delete`) and a lifecycle `Status`: `pending`, `pending_eval`, `shadow`, `pending_approval`, `active`, `rejected`, `archived`; audit entries use `AuditAction` values `approve`/`archive`/`delete`/`promote`/`reject`/`submit` (`evolution/revision.go:44-87`, `evolution/revision.go:94-104`, `evolution/revision.go:112`).
- Gates run in fixed order — `SpecGate.Validate`, `SafetyGate.Scan`, `EffectivenessGate.Evaluate`, `HumanGate.ShouldHold` — and all are optional/nil-safe, so with no gates the worker publishes reviewer output directly (`evolution/gates.go:60`, `evolution/gates.go:69`, `evolution/gates.go:91`, `evolution/gates.go:104`).
- `ApprovalService.Decide` approves (upsert + set active pointer, archiving the prior active) or rejects `pending_approval` revisions, refuses stale `ParentID` updates with `ErrStaleRevisionParent`, and `Rollback` restores an archived revision, doing the publisher mutation before any store writes so failures leave the active revision intact (`evolution/approval_service.go:107`, `evolution/approval_service.go:198`, `evolution/approval_service.go:295`).
- Auto-expire is opt-in via `WithApprovalTimeout`: a sweeper goroutine auto-promotes `pending_approval` revisions older than the timeout (audited as reviewer `"auto-expire"`), picks the oldest-eligible revision per skill (FIFO), and ticks at `min(approvalTimeout/4, 1h)` unless overridden (`evolution/options.go:202`, `evolution/auto_expire.go:28`, `evolution/auto_expire.go:83`, `evolution/auto_expire.go:311`).
- The live skill library is written through the `Publisher` interface (`UpsertSkill`/`DeleteSkill`), defaulting to a file publisher that writes `root/<sanitized-name>/SKILL.md`; revision snapshots and the active pointer live in `CandidateStore`/`ActivePointer` (`evolution/publisher.go:22-27`, `evolution/options.go:59`, `evolution/options.go:136`).
- `evolution/optimization` tunes skill bodies with a GEPA-style loop: `Request{Seed, Dataset}` is searched by a strategy, the best candidate must beat the holdout baseline (no critical-case regression) to become promotion-eligible, and `Submit` files an update revision carrying experiment evidence (`evolution/optimization/optimization.go:87`, `evolution/optimization/optimization.go:106`, `evolution/optimization/engine.go:341`, `evolution/optimization/engine.go:383`).
- `examples/` contains runnable demos grouped by capability (agent, model, session, memory, knowledge, skill, tool, team, telemetry, …), including `examples/evolution`, which runs repeated city-lookup rounds so the background reviewer extracts a reusable skill and later rounds warm-start from it (`examples/evolution/README.md:1-30`, `examples/evolution/main.go:1-40`).

---

## Service, options, and job intake

`NewService` wires reviewer, publisher, worker pool, and the optional revision pipeline (`evolution/service.go:25`):

```go
func NewService(reviewModel model.Model, opts ...Option) Service {
```

`LearningJob` carries only the session plus optional signals (`evolution/types.go:40`); the reviewer renders an explicit `## Session outcome` section and switches to failure-aware rules only when `Outcome` is non-nil. `Outcome.Status` uses `success`/`partial`/`fail`/`agent_error` (empty means no signal) with an optional normalized `Score` on a 0..1 scale (`evolution/types.go:80-95`).

Key `Option` values (`evolution/options.go:19-21` defines `Option`/`serviceOpts`):

| Option | Effect |
|---|---|
| `WithManagedSkillsDir(dir)` | file publisher root when no explicit `Publisher` (`evolution/options.go:59`) |
| `WithSkillRepository(repo)` / `WithSkillRepositoryProvider(p)` | feeds existing-skill summaries to the reviewer, `Refresh` after writes (`evolution/options.go:64-74`) |
| `WithSkillScopeMode(mode)` | share per app vs isolate per app+user (`evolution/options.go:79`) |
| `WithWorkerNum(n)` / `WithQueueSize(n)` | async worker goroutines / per-worker queue (`evolution/options.go:89-94`) |
| `WithExistingSkillBodyMaxChars(n)` | per-skill body excerpt budget; negative omits bodies (cheap mode) (`evolution/options.go:104`) |
| `WithCandidateStore(s)` / `WithActivePointer(p)` | enables the immutable-revision pipeline (`evolution/options.go:136-144`) |
| `WithSpecGate(g)` / `WithSafetyGate(g)` / `WithEffectivenessGate(g)` | install automatic gates; rejections stay in the store, never promote (`evolution/options.go:154-169`) |
| `WithHumanGate(g)` | holds passing revisions in `pending_approval` for external approve/reject (`evolution/options.go:179`) |
| `WithApprovalGateShadow(enable)` | evaluate gates but keep publishing raw reviewer output (`evolution/options.go:189`) |
| `WithApprovalTimeout(d)` / `WithApprovalSweepInterval(d)` | auto-promote stale `pending_approval` after `d`; custom sweep period (`evolution/options.go:202-210`) |

## Revisions, statuses, and audit

`RevisionStatus` classifies lifecycle position (`evolution/revision.go:44-77`):

```go
RevisionPending RevisionStatus = "pending"
RevisionActive RevisionStatus = "active"
RevisionRejected RevisionStatus = "rejected"
RevisionArchived RevisionStatus = "archived"
RevisionPendingEval RevisionStatus = "pending_eval"
RevisionShadow RevisionStatus = "shadow"
RevisionPendingApproval RevisionStatus = "pending_approval"
```

`RevisionAction` is `create`/`update`/`delete` (`evolution/revision.go:81-87`). Each `Revision` (`evolution/revision.go:112`) carries `SkillID`, `RevisionID`, `ParentID`, `Action`, `Status`, `Spec`, gate reports (`SpecReport`, `SafetyReport`, `EffectivenessReport`, `HumanReport`), and `RevisionEvidence` with experiment/dataset IDs plus baseline/candidate scores (`evolution/revision.go:139`). External optimization results enter through `RevisionSubmitter.SubmitRevision(ctx, RevisionRequest{Scope, Source, Action, ParentID, Spec, Evidence})`, which the service implements (`evolution/submission.go:37-58`).

## Quality gates

The pipeline order is Spec → Safety → Effectiveness → Human (optional hold). Interfaces (`evolution/gates.go:60-104`):

```go
type SpecGate interface {
	Validate(ctx context.Context, c *Revision, existing []ExistingSkill) (*SpecReport, error)
}
type SafetyGate interface {
	Scan(ctx context.Context, c *Revision) (*SafetyReport, error)
}
type EffectivenessGate interface {
	Evaluate(ctx context.Context, rev *Revision, outcome *Outcome) (*EffectivenessReport, error)
}
type HumanGate interface {
	ShouldHold(ctx context.Context, rev *Revision, outcome *Outcome) (bool, error)
}
```

Built-in defaults: `NewDefaultSpecGate()` requires ≥2 steps and names ≤120 chars, rejects duplicate creates and count-specific siblings (`evolution/gates.go:189-194`); `NewDefaultSafetyGate()` scans Description/WhenToUse/Steps/Pitfalls for secret, dangerous-shell, and path-traversal patterns (`evolution/gates.go:269-272`); `NewOutcomeBasedEffectivenessGate()` defaults to `MinScore=0.8, RejectOnFail=true`, always passes deletes and nil-outcome revisions (`evolution/gates.go:134-142`). `ReviewPolicy`/`DefaultReviewPolicy.ShouldReview` decides whether a session delta is even sent to the reviewer (`evolution/policy.go:17-40`).

## Human approval and rollback

`ApprovalService` is constructed over the three backends (`evolution/approval_service.go:59`):

```go
func NewApprovalService(store CandidateStore, pointer ActivePointer, publisher Publisher) *ApprovalService {
```

`ListPending(ctx, ListPendingOpts{Limit})` scans all skills for `pending_approval` revisions (`evolution/approval_service.go:68`); `Decide(ctx, ApprovalDecision{RevisionID, SkillID, Approved, Reviewer, Comment, DecidedAt})` merges the human verdict into `HumanReport`, promotes or rejects, and appends an audit entry (`evolution/approval_service.go:35-50`, `evolution/approval_service.go:107`). Approving an update whose `ParentID` no longer matches the active pointer fails with `ErrStaleRevisionParent` and the stale candidate is marked rejected without touching the live skill (`evolution/approval_service.go:169`).

`Rollback(ctx, skillID, RollbackOpts{TargetRevisionID, Reviewer, Comment, DecidedAt})` (`evolution/approval_service.go:266-295`) demotes the current active revision to archived, promotes the chosen archived revision (latest by default, or `TargetRevisionID`), updates the publisher first so failures are all-or-nothing, and clears the pointer when rolling back to a delete revision; it returns `ErrNoArchivedRevision` when nothing archivable exists (`evolution/approval_service.go:23-27`).

## Auto-expire sweeper

The sweeper only starts when the full triple (store + pointer + publisher) is configured; otherwise it logs and stays disabled (`evolution/auto_expire.go:49`). It records promotions under reviewer `"auto-expire"` (`evolution/auto_expire.go:28`), caps the default tick at one hour (`evolution/auto_expire.go:33`), times out each store scan after 30s (`evolution/auto_expire.go:38`), and in scoped modes fans out one store/pointer/publisher route per scope directory (`apps/<app>` or `users/<app>/<user>`) (`evolution/auto_expire.go:159-220`). Reference time prefers `HumanReport.DecidedAt`, falling back to `CreatedAt` (`evolution/auto_expire.go:365`).

## Publisher, candidate store, and active pointer

```go
type Publisher interface {
	UpsertSkill(ctx context.Context, spec *SkillSpec) error
	DeleteSkill(ctx context.Context, name string) error
}
```

(`evolution/publisher.go:22-27`; file backend constructor `NewFilePublisher(root)` at `evolution/publisher.go:42`.) Concurrent mutations on one skill are serialized by a per-skill lock, and promotions archive the previous active revision before moving the pointer (`evolution/promotion.go:65-86`).

## Skill optimization (GEPA loop)

`evolution/optimization` searches improved skill bodies offline: `Case` (id, input, expected, `Critical`), `Dataset{ID, Version, Validation, Holdout}`, `Request{Seed, Dataset, Scope, Submit, ...}`, `Result{Algorithm, ExperimentID, Spec, BaselineValidation/CandidateValidation, BaselineHoldout/CandidateHoldout, PromotionEligible, PromotionReason, ...}` (`evolution/optimization/optimization.go:33-127`). The `engine.optimize` flow evaluates the seed, runs the strategy (`NewGEPA` reflector/proposer at `evolution/optimization/gepa.go:30`), validates the outcome, evaluates a paired-seed holdout, and only promotes on holdout improvement with no critical-case regression (`evolution/optimization/engine.go:81`, `evolution/optimization/engine.go:383`). Promotion-eligible results submitted with `Submit: true` are filed as update revisions sourced `"optimization/<algo>:<experimentID>"` (`evolution/optimization/engine.go:341`).

## Examples

`examples/` holds one directory per capability with `main.go` demos plus READMEs (run flags, expected output). Representative entry points (citations are the file-header locations in the source chunk):

| Area | Example |
|---|---|
| Self-learning | `examples/evolution/main.go`, `README.md` |
| Agent basics | `examples/llmagent/main.go`, `examples/react/main.go`, `examples/runner/main.go` |
| Multi-agent | `examples/multiagent/chain/main.go`, `examples/team/coord/main.go`, `examples/transfer/main.go` |
| Model | `examples/model/main.go`, `examples/model/failover/agent.go`, `examples/model/retry/main.go` |
| Session | `examples/session/simple/main.go`, `examples/session/hook/main.go` |
| Memory | `examples/memory/simple/main.go`, `examples/memory/auto/main.go` |
| Knowledge/RAG | `examples/knowledge/basic/main.go`, `examples/knowledge/chunking/demo.go`, `examples/knowledge/features/graphrag/main.go` |
| Skill | `examples/skill/main.go`, `examples/skillrun/main.go`, `examples/skillfind/main.go` |
| Tool/MCP | `examples/tool/codeexec/main.go`, `examples/mcptool/main.go`, `examples/toolfilter/main.go` |
| Guardrails/loops | `examples/guardrail/unsafeintent/main.go`, `examples/humaninloop/main.go`, `examples/ralphloop/main.go` |
| Observability | `examples/telemetry/agent/agent.go`, `examples/tokentracker/main.go` |
| Misc | `examples/summary/main.go`, `examples/todo/main.go`, `examples/sandboxcodeexecution/main.go` |

The evolution demo runs city-lookup rounds against a real LLM: round 1 finds no skills, the background reviewer extracts a "City Info Lookup" skill, round 2+ loads it via `skill_load`, and gate metrics plus warm-start behavior are printed at the end (`examples/evolution/README.md:1-30`):

```bash
export OPENAI_API_KEY="sk-..."
cd examples/evolution
go run main.go -model gpt-4o-mini -rounds 5
go run main.go -clean  # reset skills and start fresh
```

**Covers:** `evolution/` (service, options, types, revision, policy, gates, reviewer, reconcile, submission, promotion, publisher, candidate store, active pointer, worker, auto-expire, redaction, render, `optimization/` engine/GEPA/pareto/reflector/store) and `examples/` capability demos (agent, model, session, memory, knowledge, skill, tool, team, guardrail, telemetry, summary, todo, evolution).

*Note on sources: the chunk truncates the displayed text of the longer files (marked `... (truncated, N more characters)`), including `evolution/approval_service.go`, `evolution/approval_service_test.go`, `evolution/approval_service_rollback_test.go`, `evolution/auto_expire.go`, `evolution/auto_expire_test.go`, `evolution/gates.go`, `evolution/optimization/engine.go`, `evolution/optimization/gepa.go`, `evolution/optimization/reflector.go`, `evolution/optimization/store.go`, `evolution/reconcile.go`, `evolution/reviewer.go`, `evolution/revision.go`, `evolution/service.go`, `evolution/submission.go`, `evolution/worker.go`, and most `examples/` files over a few hundred lines; claims above use only the visible portions.*
