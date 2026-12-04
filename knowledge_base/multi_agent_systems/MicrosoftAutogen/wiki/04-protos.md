[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Protos
**In one sentence:** The `protos` component defines the cross-language Protobuf contracts — agent RPC messages plus CloudEvent envelopes — and the `AgentRpc` gRPC service used by workers and hosts.
## Key points
- Declares `package agents` with `option csharp_namespace = "Microsoft.AutoGen.Protobuf"` and imports `cloudevent.proto` and `google/protobuf/any.proto` (protos/agent_worker.proto:11-16).
- Models agent identity as `AgentId { string type = 1; string key = 2; }` and generic bytes as `Payload { data_type = 1; data_content_type = 2; data = 3; }` (protos/agent_worker.proto:19-28).
- Models RPC as `RpcRequest { request_id, source, target, method, payload, metadata }` and `RpcResponse { request_id, payload, error, metadata }` (protos/agent_worker.proto:30-44).
- Models pub/sub routing as `TypeSubscription { topic_type, agent_type }`, `TypePrefixSubscription { topic_type_prefix, agent_type }`, and `Subscription { id, oneof { typeSubscription, typePrefixSubscription } }` with `Add/Remove/GetSubscriptions` messages (protos/agent_worker.proto:53-88).
- Multiplexes the data plane in `message Message { oneof { RpcRequest request = 1; RpcResponse response = 2; CloudEvent cloudEvent = 3; } }` (protos/agent_worker.proto:90-96).
- Models state control as `SaveStateRequest/Response { agentId; state; error }`, `LoadStateRequest/Response { agentId; state; error }`, and `ControlMessage { rpc_id, destination, respond_to, google.protobuf.Any rpcMessage }` (protos/agent_worker.proto:98-133).
- Exposes `service AgentRpc` with bidirectional-streaming `OpenChannel` / `OpenControlChannel` plus unary `RegisterAgent`, `AddSubscription`, `RemoveSubscription`, `GetSubscriptions` (protos/agent_worker.proto:135-142).
- Defines `package io.cloudevents.v1` `CloudEvent { id, source, spec_version, type, attributes map, oneof { binary_data, text_data, proto_data } }` with seven-variant `CloudEventAttributeValue` (protos/cloudevent.proto:168-204).
---
## Agent worker contract (`protos/agent_worker.proto`)
Package, options, and imports (verbatim):

```proto
syntax = "proto3";

package agents;

option csharp_namespace = "Microsoft.AutoGen.Protobuf";

import "cloudevent.proto";
import "google/protobuf/any.proto";
```
(protos/agent_worker.proto:9-16)

Identity and payload:

```proto
message AgentId {
    string type = 1;
    string key = 2;
}

message Payload {
    string data_type = 1;
    string data_content_type = 2;
    bytes data = 3;
}
```
(protos/agent_worker.proto:19-28)

RPC envelopes:

```proto
message RpcRequest {
    string request_id = 1;
    optional AgentId source = 2;
    AgentId target = 3;
    string method = 4;
    Payload payload = 5;
    map<string, string> metadata = 6;
}

message RpcResponse {
    string request_id = 1;
    Payload payload = 2;
    string error = 3;
    map<string, string> metadata = 4;
}
```
(protos/agent_worker.proto:30-44)

| Message | Field | Number | Notes |
|---|---|---:|---|
| `RpcRequest` | `request_id` | 1 | correlates request/response (protos/agent_worker.proto:31) |
| `RpcRequest` | `source` | 2 | `optional AgentId` (protos/agent_worker.proto:32) |
| `RpcRequest` | `target` | 3 | required `AgentId` (protos/agent_worker.proto:33) |
| `RpcRequest` | `method` | 4 | RPC method name (protos/agent_worker.proto:34) |
| `RpcRequest` | `payload` | 5 | `Payload` bytes (protos/agent_worker.proto:35) |
| `RpcRequest` | `metadata` | 6 | `map<string, string>` (protos/agent_worker.proto:36) |
| `RpcResponse` | `request_id` | 1 | correlates to request (protos/agent_worker.proto:40) |
| `RpcResponse` | `payload` | 2 | result payload (protos/agent_worker.proto:41) |
| `RpcResponse` | `error` | 3 | error string (protos/agent_worker.proto:42) |
| `RpcResponse` | `metadata` | 4 | `map<string, string>` (protos/agent_worker.proto:43) |

Registration and subscriptions:

```proto
message RegisterAgentTypeRequest {
    string type = 1;
}

message RegisterAgentTypeResponse {
}

message TypeSubscription {
    string topic_type = 1;
    string agent_type = 2;
}

message TypePrefixSubscription {
    string topic_type_prefix = 1;
    string agent_type = 2;
}

message Subscription {
    string id = 1;
    oneof subscription {
        TypeSubscription typeSubscription = 2;
        TypePrefixSubscription typePrefixSubscription = 3;
    }
}
```
(protos/agent_worker.proto:46-69)

```proto
message AddSubscriptionRequest {
    Subscription subscription = 1;
}

message AddSubscriptionResponse {
}

message RemoveSubscriptionRequest {
    string id = 1;
}

message RemoveSubscriptionResponse {
}

message GetSubscriptionsRequest {}
message GetSubscriptionsResponse {
    repeated Subscription subscriptions = 1;
}
```
(protos/agent_worker.proto:71-88)

Data-plane union and state control:

```proto
message Message {
    oneof message {
        RpcRequest request = 1;
        RpcResponse response = 2;
        io.cloudevents.v1.CloudEvent cloudEvent = 3;
    }
}
```
(protos/agent_worker.proto:90-96)

```proto
message SaveStateRequest {
    AgentId agentId = 1;
}

message SaveStateResponse {
    string state = 1;
    optional string error = 2;
}

message LoadStateRequest {
    AgentId agentId = 1;
    string state = 2;
}
message LoadStateResponse {
    optional string error = 1;
}
```
(protos/agent_worker.proto:98-113)

```proto
message ControlMessage {
    // A response message should have the same id as the request message
    string rpc_id = 1;
    // This is either:
    // agentid=AGENT_ID
    // clientid=CLIENT_ID
    string destination = 2;
    // This is either:
    // agentid=AGENT_ID
    // clientid=CLIENT_ID
    // Empty string means the message is a response
    optional string respond_to = 3;
    // One of:
    //     SaveStateRequest saveStateRequest = 2;
    //     SaveStateResponse saveStateResponse = 3;
    //     LoadStateRequest loadStateRequest = 4;
    //     LoadStateResponse loadStateResponse = 5;
    google.protobuf.Any rpcMessage = 4;
}
```
(protos/agent_worker.proto:115-133)

Service surface (verbatim):

```proto
service AgentRpc {
    rpc OpenChannel (stream Message) returns (stream Message);
    rpc OpenControlChannel (stream ControlMessage) returns (stream ControlMessage);
    rpc RegisterAgent(RegisterAgentTypeRequest) returns (RegisterAgentTypeResponse);
    rpc AddSubscription(AddSubscriptionRequest) returns (AddSubscriptionResponse);
    rpc RemoveSubscription(RemoveSubscriptionRequest) returns (RemoveSubscriptionResponse);
    rpc GetSubscriptions(GetSubscriptionsRequest) returns (GetSubscriptionsResponse);
}
```
(protos/agent_worker.proto:135-142)

## CloudEvent envelope (`protos/cloudevent.proto`)
Header, package, and imports (verbatim):

```proto
syntax = "proto3";

package io.cloudevents.v1;

import "google/protobuf/any.proto";
import "google/protobuf/timestamp.proto";

option csharp_namespace = "Microsoft.AutoGen.Contracts";
```
(protos/cloudevent.proto:158-165)

Envelope and attribute value union (verbatim):

```proto
message CloudEvent {

  // -- CloudEvent Context Attributes

  // Required Attributes
  string id = 1;
  string source = 2; // URI-reference
  string spec_version = 3;
  string type = 4;

  // Optional & Extension Attributes
  map<string, CloudEventAttributeValue> attributes = 5;

  // -- CloudEvent Data (Bytes, Text, or Proto)
  oneof  data {
    bytes binary_data = 6;
    string text_data = 7;
    google.protobuf.Any proto_data = 8;
  }
```
(protos/cloudevent.proto:168-186)

```proto
  message CloudEventAttributeValue {

    oneof attr {
      bool ce_boolean = 1;
      int32 ce_integer = 2;
      string ce_string = 3;
      bytes ce_bytes = 4;
      string ce_uri = 5;
      string ce_uri_ref = 6;
      google.protobuf.Timestamp ce_timestamp = 7;
    }
  }
```
(protos/cloudevent.proto:193-204)

| Field | Number | Type |
|---|---|---|
| `id` | 1 | `string` (protos/cloudevent.proto:173) |
| `source` | 2 | `string`, URI-reference (protos/cloudevent.proto:174) |
| `spec_version` | 3 | `string` (protos/cloudevent.proto:175) |
| `type` | 4 | `string` (protos/cloudevent.proto:176) |
| `attributes` | 5 | `map<string, CloudEventAttributeValue>` (protos/cloudevent.proto:179) |
| `binary_data` | 6 | `bytes` in `oneof data` (protos/cloudevent.proto:183) |
| `text_data` | 7 | `string` in `oneof data` (protos/cloudevent.proto:184) |
| `proto_data` | 8 | `google.protobuf.Any` in `oneof data` (protos/cloudevent.proto:185) |

**Covers:** protos/agent_worker.proto, protos/cloudevent.proto
