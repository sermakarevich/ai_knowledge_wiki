[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Formal
**In one sentence:** The `formal` component is a bounded TLA+ safety model of Prefect's deployment-concurrency lease protocol that checks a proposed durable-SQL claim authority plus seven intentionally unsafe split-path configurations with TLC.
## Key points
- `formal/tla/AGENTS.md:9-12` restricts adding a model to bounded concurrency questions that can change a design or preserve a regression cheaper tests cannot establish.
- `formal/tla/deployment-concurrency/DeploymentConcurrency.tla:282-292` models deployment-concurrency leases where `ClaimAuthoritySpec` uses `claim`, `leaseOwner`, `leaseState`, and `epoch` as proposed durable SQL claim authority, while split-path counterexamples treat `claim`/`leaseOwner` as ghost attribution and `leaseState` as the external record.
- `formal/tla/deployment-concurrency/DeploymentConcurrency.cfg:254-265` defines the target `ClaimAuthoritySpec` with `RecheckExpiryAtRevoke = TRUE`, `FallbackDecrementsAggregate = FALSE`, `RequireClaimForDecrement = TRUE` over `Runs = {r1, r2}`, `LeaseIds = {l1, l2}`, `Limit = 1`, `MaxEpoch = 2`.
- `formal/tla/deployment-concurrency/README.md:687-693` records seven unsafe `Counterexample*.cfg` configurations, each expected to exit 12 on a named invariant (`NoForeignRelease` or `RenewWinsAgainstStaleScan`) at depths 10–26, while the target passes with 55,915 states at depth 19.
- `formal/tla/deployment-concurrency/DeploymentConcurrency.tla:586-643` encodes the stale-reap and foreign-decrement hazards via `ReapObservationIsCurrent`, `ReapRevoke`/`CancelStaleReap`, and `CommitReap` with `badStaleReap`/`badForeignDecrement` flags gated by `RecheckExpiryAtRevoke`, `FallbackDecrementsAggregate`, and `RequireClaimForDecrement`.
- `formal/tla/deployment-concurrency/README.md:765-775` states `ClaimAcquire`, `ClaimReacquire`, `ClaimExpiryRelease`, `DiscardStaleExpiry`, `ClaimTerminalRelease`, and `ClaimTerminalNoop` are an unimplemented claim-module contract, not aliases for today's split paths, with `CancelStaleReap` and `SkipFallbackRelease` as proposed safe branches.
- `formal/tla/deployment-concurrency/README.md:810-819` reports only the stale expiry-scan regression passes today while the remaining six boundary regressions are strict `xfail` tests until claim authority is implemented, and index synchronization does not combine external lease storage with SQL accounting.
---
## TLA+ model contract
From `formal/tla/AGENTS.md:16-34`:

```
- Label each configuration as current, target, or intentionally unsafe. Model
  or isolate current failure behavior before a repair; a target remains a
  proposal until mapped production tests pass.
- Keep independently durable stores, queues, transactions, and clocks distinct
  unless production makes them atomic. State fairness and availability
  assumptions; never infer liveness from a safety-only run.
- For each design-critical safety claim, include an unsafe configuration that
  violates the exact named invariant, with bounds that admit the contested
  trace and make critical actions reachable.
```

Each model README records its question, owner, bounds, assumptions and exclusions, configuration status, invariants, commands and expected results, action/state-to-production mapping, and review triggers (`formal/tla/AGENTS.md:26-29`). Every production writer of modeled state must map to an action or be explicitly out of scope (`formal/tla/AGENTS.md:29-30`).

Counterexamples must be translated into deterministic behavior tests using explicit barriers, not sleeps; a target is implemented only when mapped contract tests pass, with database locking checked against PostgreSQL, keeping model and oracle independent of production code (`formal/tla/AGENTS.md:31-34`).

CI and lifecycle (`formal/tla/AGENTS.md:38-45`):

```
- Fix the JDK distribution and major version in CI and document the matching
  local major. Pin and checksum the TLA+ tool release. Run targets as
  expected-green and verify each unsafe configuration's exact exit and named
  invariant. Do not commit tool JARs or TLC metadata.
- Keep a new check advisory until its owner accepts the scope, invariants,
  runtime, and diagnostics.
- Remove an unowned, unmappable, or obsolete model and its dedicated CI;
  preserve useful production regressions.
```

## DeploymentConcurrency model
`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:282-283` declares `MODULE DeploymentConcurrency` extending `Naturals, FiniteSets, TLC`, described as "A bounded safety model of Prefect's deployment-concurrency lease protocol" (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:286-287`).

Constants (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:294-303`):

```
CONSTANTS
    Runs,
    LeaseIds,
    Limit,
    MaxEpoch,
    NoRun,
    NoLease,
    RecheckExpiryAtRevoke,
    FallbackDecrementsAggregate,
    RequireClaimForDecrement
```

Assumptions (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:305-313`): `Runs` and `LeaseIds` non-empty, `Limit` and `MaxEpoch` in `Nat \ {0}`, `NoRun \notin Runs`, `NoLease \notin LeaseIds`, and the three behavior flags in `BOOLEAN`.

State enumerations (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:317-330`):

| Set | Members |
|---|---|
| `RunStates` | `{"Scheduled", "Pending", "Running", "Cancelled", "Terminal"}` |
| `LeaseStates` | `{"Unused", "Live", "Expired", "Absent"}` |
| `ReapPhases` | `{"Idle", "Queued", "Read", "Active"}` |
| `ReapJobs` | `{"ReapJob1", "ReapJob2"}` |
| `ReleasePhases` | `{"Idle", "ReadPresent", "ReadMissing"}` |
| `TxnKinds` | `{"None", "Acquire", "Reap", "ReapRevoked", "ReleasePresent", "ReleaseRevoked", "ReleaseMissing"}` |

`"Running"` abstracts the in-process execution phase, including `AwaitingRetry` states whose flow-state writes refine to stuttering (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:315-316`).

Variables (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:332-365`): `runState`, `stateLease`, `leaseState`, `leaseOwner`, `epoch`, `claim`, `dbSlots`, `reapPhase`, `scanEpoch`, `releasePhase`, `txnKind`, `txnRun`, `txnLease`, `badForeignDecrement`, `badStaleReap`, bundled as `vars`.

Key actions visible in the chunk (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:388-643`): `BeginAcquire`/`CreateLease`/`CommitAcquire`, `CommitRunning`, orphan-acquire handling via `UnclaimedLiveLeases`/`BeginAcquireAroundOrphan`/`AbortAcquireAfterCreateLease`, PENDING reacquire via `BeginPendingReacquire`/`CommitNullifiedPendingReacquire`, `Renew`/`Expire`/`ScanExpired`/`ReapRead`/`BeginReap`, guarded revoke `ReapRevoke` vs `CancelStaleReap`, and decrement `CommitReap`:

```
ReapObservationIsCurrent(l, j) ==
    /\ leaseState[l] = "Expired"
    /\ epoch[l] = scanEpoch[l][j]
```

```
dbSlots' =
    IF claim[l]
    THEN Decrement(dbSlots)
    ELSE IF RequireClaimForDecrement
         THEN dbSlots
         ELSE Decrement(dbSlots)
```

`ReapRevoke` sets `badStaleReap` when revoking on a non-current observation, and `CommitReap` sets `badForeignDecrement` on `(~claim[l] /\ ~RequireClaimForDecrement /\ OtherClaim(l))` (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:595-635`).

This page is grounded in the first ~375 lines of `DeploymentConcurrency.tla` shown in the chunk; the file was truncated at `CancelAfterNullifiedReacquire(` with 12,951 more characters cut (`formal/tla/deployment-concurrency/DeploymentConcurrency.tla:657-658`), so commit/release, delete, invariant, and `ClaimAuthoritySpec`/`Next` definitions past that point are not covered here.

## Target and counterexample configurations
All eight `.cfg` files share `Runs = {r1, r2}`, `Limit = 1`, `MaxEpoch = 2`, `NoRun = NoRun`, `NoLease = NoLease`, `CHECK_DEADLOCK FALSE`, and the seven-invariant list `TypeOK`, `CounterBounds`, `ClaimCapacitySafety`, `OwnershipConsistent`, `NoForeignRelease`, `AccountingConsistent`, `RenewWinsAgainstStaleScan` (`formal/tla/deployment-concurrency/DeploymentConcurrency.cfg:256-276`, `formal/tla/deployment-concurrency/CounterexampleStaleReap.cfg:228-248`).

| File | Spec | Deltas from target | Expected violation |
|---|---|---|---|
| `DeploymentConcurrency.cfg:254-265` | `ClaimAuthoritySpec` | `Recheck=TRUE`, `Fallback=FALSE`, `RequireClaim=TRUE` | passes |
| `CounterexampleStaleReap.cfg:227-237` | `StaleReapSpec` | `Recheck=FALSE`, `RequireClaim=TRUE` | `RenewWinsAgainstStaleScan` |
| `CounterexampleFallbackRelease.cfg:109-121` | `FallbackSpec` | `Recheck=TRUE`, `Fallback=TRUE`, `RequireClaim=FALSE` | `NoForeignRelease` |
| `CounterexampleReadPresentRelease.cfg:197-208` | `ReadPresentSpec` | split release order, `RequireClaim=FALSE` | `NoForeignRelease` |
| `CounterexampleFlowRunDeletion.cfg:139-150` | `DeletionSpec` | deletion leaves lease live | `NoForeignRelease` |
| `CounterexampleDuplicateReap.cfg:81-92` | `DuplicateReapSpec` | duplicate reapers, `Recheck=FALSE` | `NoForeignRelease` |
| `CounterexampleAcquireAbort.cfg:52-63` | `AcquireAbortSpec` | orphan lease after abort | `NoForeignRelease` |
| `CounterexampleReacquireNullification.cfg:169-179` | `ReacquireNullificationSpec` | `LeaseIds={l1,l2,l3}`, `Fallback=TRUE` | `NoForeignRelease` |

Header comments name each hazard, e.g. "Expected to violate NoForeignRelease after an acquisition leaves an orphan lease" (`formal/tla/deployment-concurrency/CounterexampleAcquireAbort.cfg:51`), "when duplicate reapers decrement once each" (`formal/tla/deployment-concurrency/CounterexampleDuplicateReap.cfg:80`), "after deletion leaves its lease live" (`formal/tla/deployment-concurrency/CounterexampleFlowRunDeletion.cfg:138`), and "Expected to violate RenewWinsAgainstStaleScan with the deadline guard off" (`formal/tla/deployment-concurrency/CounterexampleStaleReap.cfg:225`).

Baseline results (`formal/tla/deployment-concurrency/README.md:684-693`):

| Configuration | Status | Expected TLC result |
|---|---|---|
| `DeploymentConcurrency.cfg` | target claim protocol | passes; 55,915 states, depth 19 |
| `CounterexampleStaleReap.cfg` | unsafe: no deadline recheck | exit 12; `RenewWinsAgainstStaleScan`, depth 10 |
| `CounterexampleFallbackRelease.cfg` | unsafe: no live-claim guard | exit 12; `NoForeignRelease`, depth 17 |
| `CounterexampleReadPresentRelease.cfg` | unsafe: stale read-present release | exit 12; `NoForeignRelease`, depth 17 |
| `CounterexampleFlowRunDeletion.cfg` | unsafe: deletion leaves its lease live | exit 12; `NoForeignRelease`, depth 14 |
| `CounterexampleDuplicateReap.cfg` | unsafe: duplicate reaper decrement | exit 12; `NoForeignRelease`, depth 18 |
| `CounterexampleAcquireAbort.cfg` | unsafe: external lease survives acquisition abort | exit 12; `NoForeignRelease`, depth 13 |
| `CounterexampleReacquireNullification.cfg` | unsafe: nullification detaches replacement lease | exit 12; `NoForeignRelease`, depth 26 |

Tools baseline is TLA+ tools v1.7.4; CI verifies each expected exit and invariant (`formal/tla/deployment-concurrency/README.md:695-696`).

## Model scope, run, and production mapping
Question and owner (`formal/tla/deployment-concurrency/README.md:666-673`): asks whether cleanup can revoke a renewed lease or decrement another run's capacity; unimplemented target makes durable SQL claim the sole decrement authority, updates claim and accounting atomically, and rechecks the current deadline before expiry release; owner is Prefect server orchestration maintainers.

Bounds (`formal/tla/deployment-concurrency/README.md:677-682`): two runs, up to three lease IDs, two reaper work items per lease, capacity one, bounded revisions, nondeterministic expiry, PENDING reacquisition/nullification, acquisition abort, terminal release, flow-run deletion, queued expiry release; exhaustive only within bounds; no configuration models the whole current protocol.

Properties (`formal/tla/deployment-concurrency/README.md:698-701`): `TypeOK`, `CounterBounds`, `ClaimCapacitySafety`, `OwnershipConsistent`, `AccountingConsistent` constrain state/accounting; `NoForeignRelease` prevents cross-lease decrement; `RenewWinsAgainstStaleScan` fences stale work after renewal.

Exclusions (`formal/tla/deployment-concurrency/README.md:703-713`): liveness, rate limits, legacy clients/stores, lease-ID reuse, holder indexing, SQL outages, arbitrary cardinalities, more than two reaper jobs per lease, physical overlap during lease-loss reaction, response replay, request identity; target has no external lease store so projections, migration, and reclamation need separate models; split-path model has one failure boundary (external lease creation succeeds but enclosing SQL acquisition does not commit).

Limit isolation (`formal/tla/deployment-concurrency/README.md:715-727`): `Limit` maps to `ConcurrencyLimitV2.limit`, fixed for one behavior; target assumes a dedicated unshared limit whose slots all have modeled claims, excluding limit-definition changes, `global_concurrency_limit_id` reassignment, and public v2 writes to `active_slots`; production does not enforce this, so implementation must route every slot writer through the claim authority or isolate deployment from shared global-limit accounting.

Run locally (`formal/tla/deployment-concurrency/README.md:731-741`): use JDK 21 locally (CI uses Temurin 21), download the TLA+ tools release and SHA-256 pinned in `.github/workflows/tla-plus.yaml` to `.planning/tla-tools/tla2tools.jar`, then from repo root:

```bash
java -XX:+UseParallelGC -jar .planning/tla-tools/tla2tools.jar \
  -workers 1 \
  -metadir .planning/tlc/deployment-concurrency/target \
  -config formal/tla/deployment-concurrency/DeploymentConcurrency.cfg \
  formal/tla/deployment-concurrency/DeploymentConcurrency.tla
```

Use a distinct `-metadir` per configuration; CI wraps unsafe configurations as expected failures (`formal/tla/deployment-concurrency/README.md:744-746`).

Split-path to production mapping, paths relative to `src/prefect/server/` (`formal/tla/deployment-concurrency/README.md:750-760`):

| Split-path counterexample actions | Production boundary |
|---|---|
| `BeginAcquire`, `CreateLease`, `CommitAcquire` | `core_policy.py::SecureFlowConcurrencySlots`; `models/concurrency_limits_v2.py::bulk_increment_active_slots`; lease storage `create_lease` |
| `AbortAcquireAfterCreateLease` | `api/flow_runs.py::set_flow_run_state` rollback after `SecureFlowConcurrencySlots` creates external lease |
| `BeginPendingReacquire`, `CommitNullifiedPendingReacquire`, `CancelAfterNullifiedReacquire` | `core_policy.py::{ValidateDeploymentConcurrencyAtRunning, WaitForScheduledTime, ReleaseFlowConcurrencySlots}` |
| `Renew`, `Expire`, `ScanExpired`, `ReapRead`, `BeginReap`, `ReapRevoke`, `CommitReap` | `api/concurrency_limits_v2.py::renew_concurrency_lease`; `core_policy.py::ValidateDeploymentConcurrencyAtRunning`; `services/repossessor.py::{monitor_expired_leases, revoke_expired_lease}`; `models/concurrency_limits_v2.py::bulk_decrement_active_slots` |
| `CancelAfterLostLease`, `TerminalRead*`, `Begin*Release`, `ReleaseRevoke`, `Commit*Release` | `core_policy.py::{ValidateDeploymentConcurrencyAtRunning, _release_concurrency_lease, ReleaseFlowConcurrencySlots}`; lease storage `read_lease`/`revoke_lease` |
| `DeleteFlowRun` | `models/flow_runs.py::{cleanup_flow_run_concurrency_slots, delete_flow_run, delete_flow_runs}` |

Each counterexample maps to a boundary regression test (`formal/tla/deployment-concurrency/README.md:800-808`), e.g. stale scan to `tests/server/services/test_repossessor.py::TestRevokeExpiredLease::test_does_not_revoke_lease_renewed_after_expiry_scan`, and PENDING nullification to `test_full_policy_wait_after_reacquisition_releases_capacity`. Review the model when deployment/global concurrency changes admission, renewal, expiry scanning, terminal release, deletion, persistence, failure handling, queue delivery, reacquisition, nullification, or accounting (`formal/tla/deployment-concurrency/README.md:821-824`).

**Covers:** `formal/tla/AGENTS.md`, `formal/tla/deployment-concurrency/DeploymentConcurrency.tla` (partly truncated, see above), `formal/tla/deployment-concurrency/DeploymentConcurrency.cfg`, `formal/tla/deployment-concurrency/CounterexampleAcquireAbort.cfg`, `formal/tla/deployment-concurrency/CounterexampleDuplicateReap.cfg`, `formal/tla/deployment-concurrency/CounterexampleFallbackRelease.cfg`, `formal/tla/deployment-concurrency/CounterexampleFlowRunDeletion.cfg`, `formal/tla/deployment-concurrency/CounterexampleReacquireNullification.cfg`, `formal/tla/deployment-concurrency/CounterexampleReadPresentRelease.cfg`, `formal/tla/deployment-concurrency/CounterexampleStaleReap.cfg`, `formal/tla/deployment-concurrency/README.md`
