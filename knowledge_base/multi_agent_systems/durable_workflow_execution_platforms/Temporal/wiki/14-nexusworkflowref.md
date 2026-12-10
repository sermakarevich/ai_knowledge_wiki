[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# nexusworkflowref
**In one sentence:** Converts a Nexus operation completion token between its HSM and CHASM forms so a completion minted under one framework can be retried against the other after a rebuild.
## Key points
- Package `nexusworkflowref` converts a Nexus operation completion token between HSM and CHASM forms when a rebuild re-creates the operation under the other framework (nexusworkflowref/nexusworkflowref.go:9-13).
- Only workflow-backed operations are convertible: the HSM operation state machine and the CHASM workflow's `Operations` map are two representations of the same thing keyed by scheduled event ID (nexusworkflowref/nexusworkflowref.go:13-15).
- `HSMRefToCHASMRef` converts an HSM-format completion token into the equivalent CHASM-format token (nexusworkflowref/nexusworkflowref.go:44-52).
- `CHASMRefToHSMRef` converts a CHASM-format token into the equivalent HSM-format token and errors when the ref is not a workflow-backed operation (nexusworkflowref/nexusworkflowref.go:54-63).
- Framework-agnostic identity is `namespaceID`, `workflowID`, `runID`, `scheduledEventID`, `requestID`, shared by the HSM and CHASM completion refs (nexusworkflowref/nexusworkflowref.go:34-42).
- The CHASM component path is `["Operations", "<scheduledEventID>"]` and must stay in sync with the `Workflow.Operations` field in `chasm/lib/workflow` (nexusworkflowref/nexusworkflowref.go:29-32).
- Completion identity is re-established by request ID on both directions; the CHASM side carries no versioned transitions while the HSM side uses non-nil zero-value transitions (nexusworkflowref/nexusworkflowref.go:102-104, nexusworkflowref/nexusworkflowref.go:122-127).
---
## Conversion entry points
`HSMRefToCHASMRef` extracts identity via `identityFromHSM` then builds via `chasmCompletion` (nexusworkflowref/nexusworkflowref.go:46-52):
```go
func HSMRefToCHASMRef(completion *tokenspb.NexusOperationCompletion) (*tokenspb.NexusOperationCompletion, error) {
```
`CHASMRefToHSMRef` extracts identity via `identityFromCHASM` then builds via `hsmCompletion`, erroring on non-workflow-backed refs (nexusworkflowref/nexusworkflowref.go:57-63):
```go
func CHASMRefToHSMRef(completion *tokenspb.NexusOperationCompletion) (*tokenspb.NexusOperationCompletion, error) {
```
Round-trip `HSM → CHASM → HSM` preserves `NamespaceId`, `WorkflowId`, `RunId`, `RequestId`, and the scheduled-event-ID path element (nexusworkflowref/nexusworkflowref_test.go:285-298).

## Identity extraction
`operationIdentity` is the framework-agnostic address usable in either framework (nexusworkflowref/nexusworkflowref.go:34-42):
```go
type operationIdentity struct {
	namespaceID      string
	workflowID       string
	runID            string
	scheduledEventID int64
	requestID        string
}
```
`identityFromHSM` reads `NamespaceId`/`WorkflowId`/`RunId`/`RequestId` from the token and the scheduled event ID from `completion.GetRef()` (nexusworkflowref/nexusworkflowref.go:65-77). `identityFromCHASM` unmarshals `completion.GetComponentRef()` into a `persistencespb.ChasmComponentRef`, rejects archetypes other than `chasm.WorkflowArchetypeID`, and maps `NamespaceId`/`BusinessId`/`RunId` to namespace/workflow/run identity (nexusworkflowref/nexusworkflowref.go:79-100):
```go
if ref.GetArchetypeId() != chasm.WorkflowArchetypeID {
	return operationIdentity{}, fmt.Errorf("component ref is not workflow-backed (archetype %d)", ref.GetArchetypeId())
}
```

| Source field | `operationIdentity` field |
|---|---|
| HSM `completion.GetNamespaceId()` / CHASM `ref.GetNamespaceId()` | `namespaceID` |
| HSM `completion.GetWorkflowId()` / CHASM `ref.GetBusinessId()` | `workflowID` |
| HSM `completion.GetRunId()` / CHASM `ref.GetRunId()` | `runID` |
| Parsed scheduled event ID | `scheduledEventID` |
| HSM/CHASM `completion.GetRequestId()` | `requestID` |

## Token builders
`chasmCompletion` builds a `ChasmComponentRef` with `BusinessId: id.workflowID`, `ArchetypeId: chasm.WorkflowArchetypeID`, and `ComponentPath: [operationsFieldName, scheduledEventID]` (nexusworkflowref/nexusworkflowref.go:105-120):
```go
const operationsFieldName = "Operations"
```
```go
ComponentPath: []string{operationsFieldName, strconv.FormatInt(id.scheduledEventID, 10)},
```
The resulting `NexusOperationCompletion` carries `ComponentRef` plus `RequestId` and no versioned transitions, so the resolver re-establishes identity by request ID and selects the run via consistency level (`ComponentCreation` keeps the ref's run, `CurrentRun` the current run) (nexusworkflowref/nexusworkflowref.go:102-104, nexusworkflowref/nexusworkflowref.go:116-119).

`hsmCompletion` builds a `StateMachineRef` with a single path key of type `nexusoperations.OperationMachineType` and ID `scheduledEventID` (nexusworkflowref/nexusworkflowref.go:128-143):
```go
Path: []*persistencespb.StateMachineKey{{
	Type: nexusoperations.OperationMachineType,
	Id:   strconv.FormatInt(id.scheduledEventID, 10),
}},
MachineInitialVersionedTransition:    &persistencespb.VersionedTransition{},
MachineLastUpdateVersionedTransition: &persistencespb.VersionedTransition{},
```
The zero-value non-nil transitions exist because the completion handler's reset fallback zeroes their counts and would nil-panic if unset, and zero `NamespaceFailoverVersion` makes HSM validation skip the failover-version staleness check (nexusworkflowref/nexusworkflowref.go:122-127). Tests assert both transition fields are non-nil and the path has length 1 with the operation machine type (nexusworkflowref/nexusworkflowref_test.go:260-266).

## Scheduled-event-ID parsing
`scheduledEventIDFromHSMRef` scans `ref.GetPath()`, skips keys whose type is not `nexusoperations.OperationMachineType`, parses the matching key's ID as base-10 `int64`, and errors with `"completion token has no operation state machine reference"` when none matches (nexusworkflowref/nexusworkflowref.go:145-157). Missing operation ref surfaces as an error in `HSMRefToCHASMRef` (nexusworkflowref/nexusworkflowref_test.go:241-246).

`scheduledEventIDFromComponentPath` requires a 2-element path whose first segment is `operationsFieldName` and parses the second as base-10 `int64` (nexusworkflowref/nexusworkflowref.go:159-168):
```go
if len(path) != 2 || path[0] != operationsFieldName {
	return 0, fmt.Errorf("unexpected nexus operation component path %v", path)
}
```
Wrong-archetype CHASM refs are rejected with `"not workflow-backed"` and wrong paths with `"unexpected nexus operation component path"` (nexusworkflowref/nexusworkflowref_test.go:269-283). No configuration flags or dynamic-config keys are defined in this component; the only shared constant is `operationsFieldName = "Operations"` (nexusworkflowref/nexusworkflowref.go:32).

**Covers:** `nexusworkflowref/nexusworkflowref.go`, `nexusworkflowref/nexusworkflowref_test.go`
