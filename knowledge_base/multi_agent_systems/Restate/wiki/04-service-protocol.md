[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Service-protocol
**In one sentence:** The `service-protocol/` component is the versioned SDK contract defining the Restate invocation protocol (protobuf frames) and the endpoint discovery manifest (JSON schema).
## Key points
- Defines the runtime↔SDK invocation protocol in `dev/restate/service/protocol.proto`, with `ServiceProtocolVersion` V1–V7 and yanked V3/V4 (`service-protocol/dev/restate/service/protocol.proto:92`).
- Opens every invocation with `StartMessage` carrying invocation `id`, `debug_id`, `known_entries`, `state_map`/`partial_state`, key, retry counters, `random_seed`, and V7 `scope`/`limit_key`/`idempotency_key` (`service-protocol/dev/restate/service/protocol.proto:129`).
- Models suspension as a `Future` combinator tree (`FIRST_COMPLETED`, `ALL_COMPLETED`, `FIRST_SUCCEEDED_OR_ALL_FAILED`, `ALL_SUCCEEDED_OR_FIRST_FAILED`) sent via `SuspensionMessage.awaiting_on` and `AwaitingOnMessage` (`service-protocol/dev/restate/service/protocol.proto:184`).
- Controls failure handling with `ErrorMessage` (HTTP `code`, `message`, `stacktrace`, `related_command_*`, `next_retry_delay`) plus `ErrorBehavior` `RETRY=0`/`PAUSE=1`/`FAIL=2` (`service-protocol/dev/restate/service/protocol.proto:233`).
- Journals work as commands vs notifications (`NotificationTemplate` with `completion_id`/`signal_id`/`signal_name` and `void`/`value`/`failure`/`invocation_id`/`state_keys`), including `InputCommandMessage`/`OutputCommandMessage` and `GetLazyStateCommandMessage`/`SetStateCommandMessage` (`service-protocol/dev/restate/service/protocol.proto:352`).
- Versions service discovery separately via `ServiceDiscoveryProtocolVersion` V1–V5 in `dev/restate/service/discovery.proto`, and preserves the superseded V6 suspension shape in `dev/restate/service/legacy.proto` (`service-protocol/dev/restate/service/discovery.proto:26`).
- Describes deployable endpoints in `endpoint_manifest_schema.json` ("Restate endpoint manifest v5") with `protocolMode`, `min/maxProtocolVersion`, `lambdaCompression`, service/handler types, payload schemas, timeouts, retention, lazy-state, privacy, retry policy, and metadata (`service-protocol/endpoint_manifest_schema.json:443`).
---
## Discovery protocol versions
`service-protocol/dev/restate/service/discovery.proto`:

```proto
syntax = "proto3";
package dev.restate.service.discovery;
option java_package = "dev.restate.generated.service.discovery";
option go_package = "restate.dev/sdk-go/pb/service/discovery";
enum ServiceDiscoveryProtocolVersion {
  SERVICE_DISCOVERY_PROTOCOL_VERSION_UNSPECIFIED = 0;
  // initial service discovery protocol version using endpoint_manifest_schema.json
  V1 = 1;
  // add custom metadata and documentation for services/handlers
  V2 = 2;
  // add options for private service, journal retention, idempotency retention, workflow completion retention, inactivity timeout, abort timeout, enable lazy state
  V3 = 3;
  // add lambda compression
  V4 = 4;
  // add alwaysEagerStateKeys (eager-preload whitelist when lazy state is enabled)
  V5 = 5;
}
```

## Legacy suspension message
`service-protocol/dev/restate/service/legacy.proto`:

```proto
package dev.restate.service.legacy;
// Type: 0x0000 + 1
//
// SuspensionMessage for V6 service protocol
// this message type has been replaced by the new
// SuspensionMessage introduced in V7
message SuspensionMessageV6 {
  repeated uint32 waiting_completions = 1;
  repeated uint32 waiting_signals = 2;
  repeated string waiting_named_signals = 3;
}
```

## Invocation protocol versions
`service-protocol/dev/restate/service/protocol.proto`:

```proto
enum ServiceProtocolVersion {
  SERVICE_PROTOCOL_VERSION_UNSPECIFIED = 0;
  // initial service protocol version
  V1 = 1;
  // Added
  // * Entry retry mechanism: ErrorMessage.next_retry_delay, StartMessage.retry_count_since_last_stored_entry and StartMessage.duration_since_last_stored_entry
  V2 = 2;
  // **Yanked**
  V3 = 3;
  // **Yanked**
  V4 = 4;
  // Immutable journal. Added:
  // * New command to cancel invocations
  // * Both Call and Send commands now return an additional notification to return the invocation id
  // * New field to set idempotency key for Call/Send commands
  // * New command to attach to existing invocation
  // * New command to get output of existing invocation
  V5 = 5;
  // Added:
  // * StartMessage.random_seed
  // * Failure.metadata
  V6 = 6;
  // Added:
  // * Future & AwaitingOnMessage + Changed the SuspensionMessage
  // * CallCommandMessage.scope and CallCommandMessage.limit_key
  // * OneWayCallCommandMessage.scope and OneWayCallCommandMessage.limit_key
  // * WorkflowTarget.scope
  // * IdempotentRequestTarget.scope
  // * StartMessage.scope, StartMessage.limit_key and StartMessage.idempotency_key
  // * Semantic changes to Run proposal response, introduced ProposeRunCompletionAckMessage
  // * ErrorMessage.behavior to customize retry behavior
  V7 = 7;
}
```

## Core frames: start, suspend, error, end, run proposal
`StartMessage` (Type `0x0000 + 0`):

```proto
message StartMessage {
  message StateEntry {
    bytes key = 1;
    // If value is an empty byte array,
    // then it means the value is empty and not "missing" (e.g. empty string).
    bytes value = 2;
  }
  bytes id = 1;
  string debug_id = 2;
  // This is the sum of known commands + notifications
  uint32 known_entries = 3;
  repeated StateEntry state_map = 4;
  bool partial_state = 5;
  string key = 6;
  uint32 retry_count_since_last_stored_entry = 7;
  uint64 duration_since_last_stored_entry = 8;
  uint64 random_seed = 9;
  // Since V7
  optional string scope = 10;
  // Since V7
  optional string limit_key = 11;
  // Since V7
  optional string idempotency_key = 12;
}
```

Suspension uses a recursive await-point tree (`service-protocol/dev/restate/service/protocol.proto:215`):

```proto
message Future {
  repeated uint32 waiting_completions = 1;
  repeated uint32 waiting_signals = 2;
  repeated string waiting_named_signals = 3;
  repeated Future nested_futures = 4;
  CombinatorType combinator_type = 5;
}
// Type: 0x0000 + 1
// Implementations MUST send this message when suspending an invocation.
message SuspensionMessage {
  reserved 1, 2, 3;
  Future awaiting_on = 4;
}
```

| `CombinatorType` (`protocol.proto:184`) | Meaning |
|---|---|
| `COMBINATOR_TYPE_UNKNOWN = 0` | Treated as `FIRST_COMPLETED` |
| `FIRST_COMPLETED = 1` | `Promise.race`: first completion or failure wins |
| `ALL_COMPLETED = 2` | `Promise.allSettled`: wait for every child regardless of outcome |
| `FIRST_SUCCEEDED_OR_ALL_FAILED = 3` | `Promise.any`: first success wins, fail only if all fail |
| `ALL_SUCCEEDED_OR_FIRST_FAILED = 4` | `Promise.all`: all must succeed, short-circuit on first failure |

Error/end/ack/run-proposal frames:

```proto
// Type: 0x0000 + 2
message ErrorMessage {
  uint32 code = 1;
  string message = 2;
  string stacktrace = 3;
  optional uint32 related_command_index = 4;
  optional string related_command_name = 5;
  optional uint32 related_command_type = 6;
  optional uint64 next_retry_delay = 8;
  ErrorBehavior behavior = 9;
}
enum ErrorBehavior {
  RETRY = 0;
  PAUSE = 1;
  FAIL = 2;
}
// Type: 0x0000 + 3
message EndMessage {
}
// Type: 0x0000 + 4
message CommandAckMessage {
  uint32 command_index = 1;
}
// Type: 0x0000 + 5
message ProposeRunCompletionMessage {
  uint32 result_completion_id = 1;
  oneof result {
    bytes value = 14;
    Failure failure = 15;
  };
}
// Type: 0x0000 + 6
message AwaitingOnMessage {
  Future awaiting_on = 1;
  bool executing_side_effects = 2;
}
// Type: 0x0000 + 7
message ProposeRunCompletionAckMessage {
  uint32 completion_id = 1;
}
```

`code` is any HTTP status code plus SDK codes `JOURNAL_MISMATCH = 570` and `PROTOCOL_VIOLATION = 571` (`service-protocol/dev/restate/service/protocol.proto:234`); unset `behavior` reads as `RETRY` (`service-protocol/dev/restate/service/protocol.proto:268`); `ProposeRunCompletionAckMessage` is `PROCESSING`-phase only, never during `REPLAY`, and orders relative to notifications (`service-protocol/dev/restate/service/protocol.proto:317`).

## Commands and notifications (journal model)
The journal is commands (operations executed) plus notifications (command completions, unnamed signals, named signals); one command can produce 0+ completions (`service-protocol/dev/restate/service/protocol.proto:342`):

```proto
message NotificationTemplate {
  reserved 12;
  oneof id {
    uint32 completion_id = 1;
    uint32 signal_id = 2;
    string signal_name = 3;
  }
  oneof result {
    Void void = 4;
    Value value = 5;
    Failure failure = 6;
    string invocation_id = 16;
    StateKeys state_keys = 17;
  };
}
```

Visible (non-truncated) entries:

```proto
// Completable: No, Fallible: No, Type: 0x0400 + 0
message InputCommandMessage {
  repeated Header headers = 1;
  Value value = 14;
  string name = 12;
}
// Completable: No, Fallible: No, Type: 0x0400 + 1
message OutputCommandMessage {
  oneof result {
    Value value = 14;
    Failure failure = 15;
  };
  string name = 12;
}
// Completable: Yes, Fallible: No, Type: 0x0400 + 2
message GetLazyStateCommandMessage {
  bytes key = 1;
  uint32 result_completion_id = 11;
  string name = 12;
}
// Notification for GetLazyStateCommandMessage, Type: 0x8000 + 2
message GetLazyStateCompletionNotificationMessage {
  reserved 2, 3, 6, 7, 8, 12;
  uint32 completion_id = 1;
  oneof result {
    Void void = 4;
    Value value = 5;
  };
}
// Completable: No, Fallible: No, Type: 0x0400 + 3
message SetStateCommandMessage {
  bytes key = 1;
  Value value = 3;
  string name = 12;
}
```

Truncated in chunk: `service-protocol/dev/restate/service/protocol.proto` was cut at `SetStateCommandMessage` ("Completabl", 9912 more characters), so remaining command/notification messages, `Header`/`Value`/`Failure`/`Void`/`StateKeys` definitions, and target types are not covered here.

## Endpoint manifest schema
`service-protocol/endpoint_manifest_schema.json` (`$id: https://restate.dev/endpoint.manifest.json`, title `Endpoint`, description `Restate endpoint manifest v5`):

| Top-level field | Type / constraint |
|---|---|
| `protocolMode` | enum `BIDI_STREAM`, `REQUEST_RESPONSE` |
| `minProtocolVersion` | integer ≥ 1 |
| `maxProtocolVersion` | integer ≥ 1 |
| `lambdaCompression` | enum `zstd`; Lambda-only, unsupported on regular HTTP endpoints |
| `services` | array of `Service` |

| `Service.ty` (`ServiceType`) | `Handler.ty` (`HandlerType`) |
|---|---|
| `VIRTUAL_OBJECT`, `SERVICE`, `WORKFLOW` | `WORKFLOW`, `EXCLUSIVE`, `SHARED` (defaults to `EXCLUSIVE` for Virtual Object or `WORKFLOW` for Workflows; unset for Services) |

Handler/service options (all durations in milliseconds):

| Option | Type | Notes |
|---|---|---|
| `documentation` | string (Markdown assumed) | Service and handler level |
| `metadata` | `object<string,string>` | Handler level; shown on Admin API |
| `input.required` / `input.contentType` / `input.jsonSchema` | boolean / string (Accept-style wildcards) / schema | Unset `contentType` implies empty body expected; default `{contentType: */*, required: false}` |
| `output.contentType` / `output.setContentTypeIfEmpty` / `output.jsonSchema` | string / boolean / schema | Default `{contentType: application/json, setContentTypeIfEmpty: false}` |
| `inactivityTimeout` | integer ≥ 0 | Service and handler level |
| `abortTimeout` | integer ≥ 0 | Service and handler level |
| `journalRetention` | integer ≥ 0 | Service and handler level |
| `idempotencyRetention` | integer ≥ 0 | Invalid when `HandlerType == WORKFLOW`; on `WORKFLOW` services applies only to shared handlers |
| `workflowCompletionRetention` | integer ≥ 0 | Valid only when `HandlerType == WORKFLOW` |
| `enableLazyState` | boolean | With `eagerStateKeysWhitelist` preload list |
| `eagerStateKeysWhitelist` | `string[]` | Best-effort, bounded by server eager-state size limit; ignored when `enableLazyState` is false |
| `ingressPrivate` | boolean | If true, no HTTP nor Kafka ingress invocation |
| `retryPolicyInitialInterval` | integer ≥ 0 | Service and handler level |
| `retryPolicyMaxInterval` | integer ≥ 0 | Service and handler level |
| `retryPolicyMaxAttempts` | integer ≥ 0 | Service and handler level |
| `retryPolicyExponentiationFactor` | number | Service and handler level |
| `retryPolicyOnMaxAttempts` | enum `PAUSE`, `KILL` | Retry behavior on max attempts |

Truncated in chunk: `service-protocol/endpoint_manifest_schema.json` was cut at `retryPolicyOnMaxAttempts` title line (758 more characters), so trailing service-level fields and closing schema stanza are not covered here.

**Covers:** `service-protocol/dev/restate/service/discovery.proto`, `service-protocol/dev/restate/service/legacy.proto`, `service-protocol/dev/restate/service/protocol.proto` (truncated), `service-protocol/endpoint_manifest_schema.json` (truncated)
