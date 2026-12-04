[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Vendor
**In one sentence:** `vendor/` is a checked-in copy of every Go module dependency (9938 files) pinned by `vendor/modules.txt`, provided for reference only rather than as first-party code.
## Key points
- `vendor/` holds 9938 vendored source files and is reference-only: no Inngest logic lives here, only third-party code (`14-vendor.md:5`).
- `vendor/modules.txt:1546338` (1865 lines in source) pins each explicit dependency with version and Go directive, e.g. `# cel.dev/expr v0.25.1` / `## explicit; go 1.23.0` (`14-vendor.md:1546341-1546343`).
- The largest groups by header count are `vendor/github.com` (5878 files), `vendor/modernc.org` (1270), `vendor/golang.org` (788), `vendor/go.opentelemetry.io` (573), and `vendor/google.golang.org` (411), counted from `## vendor/` headers (`14-vendor.md:1-1546658`).
- `vendor/cel.dev/expr` vendors the CEL expression protobufs (`checked.pb.go:691`, `eval.pb.go:1191`, `syntax.pb.go`, `value.pb.go`, `explain.pb.go`) plus Bazel build metadata (`BUILD.bazel:27`, `MODULE.bazel:404`, `WORKSPACE`, `cloudbuild.yaml:1177`).
- Cloud/RPC/config dependencies are vendored whole: `vendor/cloud.google.com/go/auth/auth.go:3242` (606 lines), `vendor/connectrpc.com/connect/README.md:15876`, `vendor/cuelang.org/go/cue/ast/ast.go:21928`.
- The runtime/observability substrate is vendored: `vendor/golang.org/x/sync/errgroup/errgroup.go:1087686`, `vendor/google.golang.org/grpc/server.go:1321693`, `vendor/go.opentelemetry.io/otel/trace/trace.go:1036894`.
- Pure-Go embedded SQLite comes from `vendor/modernc.org/sqlite/sqlite.go:1544581` (893 lines) with `memory`, `mathutil`, and per-OS `libc` tables; 1972 sections in the chunk carry `... (truncated, N more characters)` markers, so large generated files were cut instead of guessed (grep count on `14-vendor.md`).
---
## Inventory and pinning (`vendor/modules.txt`)
`vendor/modules.txt:1546338` is the 1865-line Go vendor manifest; the chunk body cuts off after the AWS SNS/SQS entries (`14-vendor.md:1546651-1546658`):

```
# cel.dev/expr v0.25.1
## explicit; go 1.23.0
cel.dev/expr
# cloud.google.com/go/auth v0.8.1
## explicit; go 1.20
cloud.google.com/go/auth
cloud.google.com/go/auth/credentials
...
# github.com/aws/aws-sdk-go-v2/service/sns v1.31.3
## explicit; go 1.20
github.com/aws/aws-sdk-go-v2/service/sns
# github.com/aws/aws-sdk-go-v2/service/sqs v1.34.3
## explicit; go 1.20
github.com/aws/aws-sdk-go-v2/service/sqs
# git
... (truncated, 57271 more characters)
```

Pinned explicit modules visible before the cut include `cel.dev/expr v0.25.1`, `cloud.google.com/go/auth v0.8.1`, `cloud.google.com/go/auth/oauth2adapt v0.2.4`, `cloud.google.com/go/compute/metadata v0.9.0`, `cloud.google.com/go/iam v1.1.13`, `cloud.google.com/go/pubsub v1.41.0`, `connectrpc.com/connect v1.16.1`, `cuelang.org/go v0.4.2`, `dario.cat/mergo v1.0.2`, `github.com/99designs/gqlgen v0.17.27`, `github.com/aws/aws-sdk-go v1.55.5` / `aws-sdk-go-v2 v1.30.3` plus `config/credentials/sns/sqs` submodules (`14-vendor.md:1546341-1546651`).

## CEL expression protos (`vendor/cel.dev/expr`)
`README.md:465-536` defines the vendored package: "The Common Expression Language (CEL) implements common semantics for expression evaluation, enabling different applications to more easily interoperate" (`14-vendor.md:470-471`), with required components text, AST, compiler library, typed-variable context, and evaluator library (`14-vendor.md:499-510`):

```
The required components of a system that supports CEL are:

*   The textual representation of an expression as written by a developer. It is
    of similar syntax to expressions in C/C++/Java/JavaScript
*   A representation of the program's abstract syntax tree (AST).
```

`BUILD.bazel:27-62` exposes one `go_library` over the five generated files (`14-vendor.md:36-56`):

```
go_library(
    name = "expr",
    srcs = [
        "checked.pb.go",
        "eval.pb.go",
        "explain.pb.go",
        "syntax.pb.go",
        "value.pb.go",
    ],
    importpath = "cel.dev/expr",
```

`checked.pb.go:691` (1232 lines, section truncated with 24822 more characters at `14-vendor.md:1174`) defines `Type_PrimitiveType` (`14-vendor.md:719-729`):

```
const (
	Type_PRIMITIVE_TYPE_UNSPECIFIED Type_PrimitiveType = 0
	Type_BOOL                       Type_PrimitiveType = 1
	Type_INT64                      Type_PrimitiveType = 2
	Type_UINT64                     Type_PrimitiveType = 3
	Type_DOUBLE                     Type_PrimitiveType = 4
	Type_STRING                     Type_PrimitiveType = 5
	Type_BYTES                      Type_PrimitiveType = 6
)
```

and `CheckedExpr` with reference/type maps (`14-vendor.md:832-841`):

```
type CheckedExpr struct {
	state         protoimpl.MessageState `protogen:"open.v1"`
	ReferenceMap  map[int64]*Reference   `protobuf:"bytes,2,rep,name=reference_map,json=referenceMap,proto3" json:"reference_map,omitempty" protobuf_key:"varint,1,opt,name=key" protobuf_val:"bytes,2,opt,name=value"`
	TypeMap       map[int64]*Type        `protobuf:"bytes,3,rep,name=type_map,json=typeMap,proto3" json:"type_map,omitempty" protobuf_key:"varint,1,opt,name=key" protobuf_val:"bytes,2,opt,name=value"`
	SourceInfo    *SourceInfo            `protobuf:"bytes,5,opt,name=source_info,json=sourceInfo,proto3" json:"source_info,omitempty"`
	ExprVersion   string                 `protobuf:"bytes,6,opt,name=expr_version,json=exprVersion,proto3" json:"expr_version,omitempty"`
	Expr          *Expr                  `protobuf:"bytes,4,opt,name=expr,proto3" json:"expr,omitempty"`
```

`eval.pb.go:1191` (469 lines, section truncated at `14-vendor.md:1615`) defines evaluation state and value/error/unknown results (`14-vendor.md:1218-1224`, `14-vendor.md:1270-1280`, `14-vendor.md:1412-1419`):

```
type EvalState struct {
	state         protoimpl.MessageState `protogen:"open.v1"`
	Values        []*ExprValue           `protobuf:"bytes,1,rep,name=values,proto3" json:"values,omitempty"`
	Results       []*EvalState_Result    `protobuf:"bytes,3,rep,name=results,proto3" json:"results,omitempty"`
```

```
//	*ExprValue_Value
//	*ExprValue_Error
//	*ExprValue_Unknown
Kind          isExprValue_Kind `protobuf_oneof:"kind"`
```

```
type Status struct {
	state         protoimpl.MessageState `protogen:"open.v1"`
	Code          int32                  `protobuf:"varint,1,opt,name=code,proto3" json:"code,omitempty"`
	Message       string                 `protobuf:"bytes,2,opt,name=message,proto3" json:"message,omitempty"`
	Details       []*anypb.Any           `protobuf:"bytes,3,rep,name=details,proto3" json:"details,omitempty"`
```

## Bazel and toolchain metadata (`vendor/cel.dev/expr`)
Bazel pin (`14-vendor.md:9`):

```
7.3.2
```

`cloudbuild.yaml:1177-1189` builds everything with that Bazel (`14-vendor.md:1180-1188`):

```
steps:
- name: 'gcr.io/cloud-builders/bazel:7.3.2'
  entrypoint: bazel
  args: ['build', '...']
```

`MODULE.bazel:404-463` declares `module(name = "cel-spec")` with `bazel_dep` pins (`protobuf 27.1`, `rules_go 0.53.0`, `rules_proto 7.0.2`) and `go_sdk.download(version = "1.23.0")` (`14-vendor.md:407-455`).

## Cloud, RPC, and config (`vendor/cloud.google.com`, `vendor/connectrpc.com`, `vendor/cuelang.org`)
- `vendor/cloud.google.com/go` (73 files): `auth/auth.go:3242` (606 lines, truncated), `auth/CHANGES.md` (228 lines, truncated), `compute/metadata/metadata.go` (938 lines), `iam`, `pubsub/apiv1` clients (`publisher_client.go` 1760 lines, `subscriber_client.go` 2494 lines) — headers at `14-vendor.md:3242` and following.
- `vendor/connectrpc.com/connect` (33 files): `README.md:15876` (186 lines), `Makefile` (118 lines), `.golangci.yml` (135 lines).
- `vendor/cuelang.org/go` (269 files): full CUE language (`cue/ast`, `cue/parser`, `cue/load`, `internal/core/*`, `pkg/*`) starting at `vendor/cuelang.org/go/cue/ast/ast.go:21928` (1058 lines).

## Observability and wire (`vendor/go.opentelemetry.io`, `vendor/google.golang.org`, `vendor/golang.org`)
- `vendor/go.opentelemetry.io` (573 files: `otel` 438 + `collector` 79): trace API at `vendor/go.opentelemetry.io/otel/trace/trace.go:1036894` (390 lines).
- `vendor/google.golang.org` (411 files): `grpc/server.go:1321693` (2262 lines), `protobuf` (166 files) backing the generated `*.pb.go` files.
- `vendor/golang.org/x` (788 files): extended stdlib (`sync/errgroup` at `14-vendor.md:1087686` (152 lines), `net`, `text`, crypto, sys).
- `vendor/gonum.org/v1` (407 files) and `vendor/go.opencensus.io` (83 files) round out numerics and legacy tracing.

## Application libraries (`vendor/github.com`, `vendor/gopkg.in`, `vendor/go.uber.org`, others)
`vendor/github.com` (5878 files) includes `aws` (723: `aws-sdk-go`, `aws-sdk-go-v2` SNS/SQS), `cockroachdb` (468), `moby` (326), `google` (224), `jackc` (179, postgres), `prometheus` (155), `99designs/gqlgen` (122, GraphQL codegen), `spf13` (103, cobra/viper), `inngest` (102, Inngest-namespaced deps), `redis`, `nats-io`, `testcontainers`, `hashicorp`. Smaller roots: `vendor/gopkg.in` (51 files, yaml), `vendor/go.uber.org` (23, zap/atomic), `vendor/dario.cat/mergo`, `vendor/lukechampine.com`, `vendor/go.yaml.in` (16), `vendor/gocloud.dev` (26).

## Embedded SQLite toolchain (`vendor/modernc.org`)
`vendor/modernc.org` (1270 files): `sqlite/sqlite.go:1544581` (893 lines), `sqlite/conn.go` (1102 lines), `sqlite/vtab.go` (902 lines), `memory/memory.go` (470 lines), `mathutil/mathutil.go` (1607 lines), plus the large per-GOOS/GOARCH `libc` tables (1193 files, e.g. `wctype_*`, the tail headers at `14-vendor.md:1544581-1546336`).

## Truncation note
The chunk truncates large generated/dependency bodies instead of omitting them: `checked.pb.go` (24822 chars cut, `14-vendor.md:1174`), `eval.pb.go` (`14-vendor.md:1615`), `syntax.pb.go` (30823 chars), `value.pb.go` (5161 chars), `cloud.google.com/go/auth/auth.go`, `auth/CHANGES.md`, and `vendor/modules.txt` itself (57271 chars cut after `# git`, `14-vendor.md:1546658`). Claims above use only text present before each `... (truncated ...)` marker.

**Covers:** `vendor/` (9938 files: `cel.dev/expr`, `cloud.google.com/go`, `connectrpc.com/connect`, `cuelang.org/go`, `dario.cat/mergo`, `github.com/*`, `go.opencensus.io`, `go.opentelemetry.io/*`, `go.uber.org/*`, `go.yaml.in/*`, `gocloud.dev/*`, `golang.org/x/*`, `gonum.org/v1`, `google.golang.org/*`, `gopkg.in/*`, `lukechampine.com/*`, `modernc.org/*`, `vendor/modules.txt`)
