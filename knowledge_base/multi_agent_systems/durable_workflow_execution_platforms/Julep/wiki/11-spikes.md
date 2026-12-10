[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Spikes
**In one sentence:** Throwaway spikes that exercise proposed authoring, distribution, and execution surfaces without becoming product code.
## Key points
- `spikes/` is explicitly a throwaway authoring-surface exerciser, not product code (`spikes/__init__.py:1`).
- `spikes/cas_bundle/` proves a content-addressed bundle round trip: canonical-JSON manifest in CAS, `artifactHash` verification, and a fresh-subprocess worker that never imports the authoring flow (`spikes/cas_bundle/LEARNINGS.md:30`, `spikes/cas_bundle/worker_main.py:61`).
- `spikes/cas_bundle/bundle.py` defines the manifest join contract: `make_bundle_manifest(artifact_hash, artifact_components_digest, flow_digest, pures)` and `join_pure_runtime_refs(components, refs)` which is identity when refs are absent/empty (`spikes/cas_bundle/bundle.py:30`, `spikes/cas_bundle/bundle.py:63`).
- `spikes/cas_bundle/cas.py` implements a write-once local-directory SHA-256 blob store `LocalDirCas.put/get` with `CasIntegrityError` on mismatch and `digest[:2]/digest[2:4]/digest` layout (`spikes/cas_bundle/cas.py:15`, `spikes/cas_bundle/cas.py:22`).
- `spikes/flow_spike/` prototypes a define-by-construction `@flow` frontend with `Handle`, `Graph`, `FlowDef`, `BoundFlow`, and `each()` closure conversion plus env-threading `assign/pluck/merge` glue pures (`spikes/flow_spike/core.py:1634`, `spikes/flow_spike/core.py:1674`, `spikes/flow_spike/core.py:1732`).
- `spikes/wasm_pure/` proves a fresh-instance-per-call CPython-on-WASI pure executor meets the `<=10ms` p95 budget and that `--stub-wasi` trapping stubs deny clock/filesystem/network syscalls without host policy (`spikes/wasm_pure/LEARNINGS.md:199`, `spikes/wasm_pure/LEARNINGS.md:209`).
- `spikes/langfuse_otlp/spike.py` de-risks Langfuse OTLP ingestion with stable derived IDs `trace=hash(run_id)` / `span=hash(cid)` and a 45s verify loop over `GET /api/public/traces/{trace_hex}` (`spikes/langfuse_otlp/spike.py:1`, `spikes/langfuse_otlp/spike.py:1820`).
---
## Top-level
`spikes/__init__.py` (2 lines):

```
"""Throwaway spikes that exercise proposed authoring surfaces."""
```

**Covers:** `spikes/__init__.py`

## cas_bundle — CAS bundle round trip
Reproduce (from `spikes/cas_bundle/LEARNINGS.md:3`):

```bash
uv run python spikes/cas_bundle/runner.py
```

Artifacts go under `spikes/cas_bundle/.cas/` (gitignored with `.venv/`, `__pycache__/`, `*.wasm`, `*.cwasm`, `runner-output.json`).

Final manifest shape (real run digest `fbffa1ffee6c05e840aaed8febe06beaca6593d4e1cb51c5bcbec3a2505d5d64`):

```json
{
  "artifactComponents": "8d90700c10d82627f8139e7d7b514cc0a9f1e5bc3616fdebd8332fdbd86e860e",
  "artifactHash": "sha256:8d90700c10d82627f8139e7d7b514cc0a9f1e5bc3616fdebd8332fdbd86e860e",
  "flow": "8a8d04b6cda2a83595d164b0369d40e3902b836cb6b3317d919f6bfbbd103261",
  "pures": [
    {
      "abi": "python-source/json-v1",
      "name": "cas.normalize_input.v1",
      "source": "aaeedfb2aff9aaef2900a7ad1024b5451fe2dbd5dd368318fe6f05e6eec96935",
      "sourceHash": "pure:aaeedfb2aff9aaef"
    }
  ],
  "signature": null
}
```

Lookup fields added in P1 (`spikes/cas_bundle/LEARNINGS.md:73`): `flow` (full CAS digest of canonical `flowJson`), `artifactComponents` (full CAS digest of canonical artifact envelope). Fixed fields: `artifactHash`, per-pure `name`/`sourceHash`/`source`/`abi`, `signature: null`; `envHash` absent.

Hash namespaces (`spikes/cas_bundle/LEARNINGS.md:82`):

| namespace | rule |
|---|---|
| CAS address | full sha256 hex over blob bytes |
| registry pin | `pure:` + first 16 hex chars of sha256 over exact source text |
| `abi = "python-source/json-v1"` | source blob is Python source for a decorated pure; call boundary is JSON in/out |

`pureRuntimeRefs` envelope (`spikes/cas_bundle/LEARNINGS.md:90`):

```json
{
  "cas.normalize_input.v1": {
    "abi": "python-source/json-v1",
    "bundleHash": "fbffa1ffee6c05e840aaed8febe06beaca6593d4e1cb51c5bcbec3a2505d5d64",
    "executorTier": "wasm",
    "sourceHash": "pure:aaeedfb2aff9aaef"
  }
}
```

Byte-identity join (`spikes/cas_bundle/bundle.py:63`):

```python
def join_pure_runtime_refs(
    components: dict[str, Any],
    refs: dict[str, dict[str, str]] | None,
) -> dict[str, Any]:
    joined = dict(components)
    if refs:
        joined["pureRuntimeRefs"] = refs
    return joined
```

Proof transcript (`spikes/cas_bundle/LEARNINGS.md:138`):

```text
deployment.artifact_hash = sha256:8d90700c10d82627f8139e7d7b514cc0a9f1e5bc3616fdebd8332fdbd86e860e
refs absent            = sha256:8d90700c10d82627f8139e7d7b514cc0a9f1e5bc3616fdebd8332fdbd86e860e
refs empty             = sha256:8d90700c10d82627f8139e7d7b514cc0a9f1e5bc3616fdebd8332fdbd86e860e
refs present           = sha256:ef4e28d348fa69ecfeba181de4b83f046ef439a03f29b5304cb2f38aea3352cc
```

Helpers (`spikes/cas_bundle/bundle.py:13`, `spikes/cas_bundle/bundle.py:25`, `spikes/cas_bundle/bundle.py:46`):

```python
ABI_PYTHON_SOURCE_JSON_V1 = "python-source/json-v1"

def canonical_bytes(value: Any) -> bytes:
    return canonical_json(value).encode("utf-8")

def full_sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def registry_text_hash(source: str) -> str:
    return f"pure:{hashlib.sha256(source.encode('utf-8')).hexdigest()[:16]}"

def artifact_hash_for_components(components: dict[str, Any]) -> str:
    digest = full_sha256(canonical_bytes(components))
    return f"sha256:{digest}"
```

```python
def make_bundle_manifest(
    *,
    artifact_hash: str,
    artifact_components_digest: str,
    flow_digest: str,
    pures: list[dict[str, str]],
) -> dict[str, Any]:
```

```python
def make_pure_runtime_refs(
    manifest: dict[str, Any],
    *,
    bundle_hash: str,
    executor_tier: str = "wasm",
) -> dict[str, dict[str, str]]:
```

CAS store (`spikes/cas_bundle/cas.py:15`):

```python
class LocalDirCas:
    """Write-once sha256-addressed blob store over a local directory."""

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def put(self, data: bytes) -> str:
        digest = hashlib.sha256(data).hexdigest()
```

Authoring flow (`spikes/cas_bundle/authoring_flow.py:1`):

```python
"""Authoring-side flow for the CAS bundle round-trip spike."""
PURE_NAMES = ("cas.normalize_input.v1", "cas.render_summary.v1")
AUTHORING_INPUT = {
    "name": "Ada",
    "scores": [3, 5, 8],
    "tags": ["spike", "cas"],
}
FLOW = seq(arr("cas.normalize_input.v1"), arr("cas.render_summary.v1"))
```

Runner pipeline (`spikes/cas_bundle/runner.py:46`, `spikes/cas_bundle/runner.py:60`): `publish_bundle(deployment, cas)` puts `artifact_components` and `flow_json` digests plus per-pure source blobs, then `make_bundle_manifest(...)`; `prove_pure_runtime_refs_join(deployment, refs)` asserts absent/empty hash equals `deployment.artifact_hash` and present hash differs; `run_worker(cas_dir, manifest_digest)` spawns `worker_main.py` via `sys.executable` and asserts `worker["output"] == baked_output`.

Worker checks (`spikes/cas_bundle/worker_main.py:61`): verifies `manifest_digest == full_sha256(canonical_bytes(manifest))`, `artifactHash` matches CAS `artifactComponents` blob, per-pure `source` digest, `sourceHash`, artifact `pureSourceHashes` pin, and registry readback; asserts `assert_authoring_flow_not_loaded()` before registration and after `interpret(flow, input_value, env)`.

Registration shim (`spikes/cas_bundle/source_registration.py:29`):

```python
def register_pure_source_linecache(name: str, source: str) -> str:
    """Exec shipped decorated source so inspect.getsource hashes the shipped text."""
```

Recommended P2 API (`spikes/cas_bundle/LEARNINGS.md:173`):

```python
Registry.register_pure_from_source(name: str, source: str) -> PureEntry
```

**Covers:** `spikes/cas_bundle/.gitignore`, `spikes/cas_bundle/LEARNINGS.md`, `spikes/cas_bundle/__init__.py`, `spikes/cas_bundle/authoring_flow.py`, `spikes/cas_bundle/bundle.py`, `spikes/cas_bundle/cas.py`, `spikes/cas_bundle/runner.py`, `spikes/cas_bundle/source_registration.py`, `spikes/cas_bundle/worker_main.py`

## flow_spike — define-by-construction frontend
Target sketch confirmed (`spikes/flow_spike/LEARNINGS.md:4`):

```python
@flow
def happy_path(source):
    summary = think(SUMMARIZER, source)
    merged = source | summary
    liner = think(ONE_LINER, merged)
    return write_summary_surfaces(merged | liner)
```

Fan-out with closure conversion (`spikes/flow_spike/LEARNINGS.md:17`):

```python
@flow
def label_one(store_context, cluster):
    label_source = store_context | cluster
    label = think(LABEL_REASONER, label_source)
    keywords = think(KEYWORDS_REASONER, label_source)
    _ = label  # Consumed by spike.merge_label_source_keywords via the env.
    write_payload = label_source | keywords
    return write_cluster_label(write_payload)

BATCH = each(label_one(STORE_CONTEXT), max_parallel=3, reducer=tally_cluster_statuses)
```

Core lowering for partial `@flow` (`spikes/flow_spike/LEARNINGS.md:58`):

```python
def to_ir(self) -> Node:
    pack_name = self._pack_pure_name()
    _require_registered_pure(pack_name, f"partial flow {self.flow.name!r}")
    return dsl.seq(dsl.arr(pack_name), self.flow.to_ir())
```

Env-preservation shim (`spikes/flow_spike/LEARNINGS.md:32`):

```python
if step.kind in {"tool", "think", "pure"}:
    nodes.append(dsl.par(dsl.ident(), _step_flow(step)))
    nodes.append(dsl.arr(_assign_name(step.output.label)))
```

Define-time errors (`spikes/flow_spike/LEARNINGS.md:61`):

```python
if len(remaining) != 1:
    raise ValueError(
        f"closure-converted each body {self.flow.name!r} must leave "
        f"exactly one unbound item parameter; remaining={remaining!r}"
    )
```

```python
if isinstance(result, BoundFlow):
    raise TypeError(
        "unsaturated @flow application cannot be returned or stored as "
        "runtime data; pass it directly to each(...) as a "
        "closure-converted body"
    )
```

Static-arg glue families (`spikes/flow_spike/NOTES.md:3`): `spike.assign_*` stands in for `std.assign(key)`, `spike.pluck_*` for `std.pluck(key)`, `spike.merge_source_summary` / `spike.merge_merged_liner` for parameterized merge/pack, plus generic `spike.merge`. Frontend rejects labels unless both `spike.assign_<label>` and `spike.pluck_<label>` are registered.

Representative glue (`spikes/flow_spike/cluster_slice.py:1266`, `spikes/flow_spike/cluster_slice.py:1284`):

```python
@pure("spike.pack_label_one_store_context_cluster")
def spike_pack_label_one_store_context_cluster(cluster: dict[str, Any]) -> dict[str, Any]:
    return {"store_context": dict(STORE_CONTEXT), "cluster": dict(cluster)}
```

```python
@pure("spike.merge_label_source_keywords")
def spike_merge_label_source_keywords(env: dict[str, Any]) -> dict[str, Any]:
    return {**env["label_source"], **env["label"], **env["keywords"]}
```

`Handle` ops (`spikes/flow_spike/core.py:1634`): `Handle.__or__` appends a `merge` step via `_merge_name`, `Handle.__getitem__` appends a `pluck` step, `__bool__`/`__iter__` raise directing to `cond(...)` / `each(...)`. `FlowDef.__call__` returns `BoundFlow.from_supplied` when unsaturated and rejects multi-argument saturated subflow calls; `Graph.append` requires label glue except for `cond`/`switch`.

Episode slice (`spikes/flow_spike/episode_slice.py:1`): reuses `examples.episode_summary_flow` reasoners/tools (`SUMMARIZER`, `ONE_LINER`, `read_episode`, `write_summary_surfaces`) with `BATCH = each(summarize_one, max_parallel=2, reducer=tally_summary_statuses)`.

Reschedule sketch (no mock demo; written lowering is the deliverable per `spikes/flow_spike/LEARNINGS.md:57`):

```python
return reschedule(
    after=delay(seconds=300),
    state=rollup_input,
    status={"status": "awaiting_children"},
    mark_dirty=reschedule_rollup_dirty,
)
```

Truncated source: `spikes/flow_spike/core.py` (617 lines) was cut in the chunk after `BoundFlow.from_supplied` (`for name, value in supplied.items(): if isinstan...`); contents beyond that point are not claimed here.

**Covers:** `spikes/flow_spike/LEARNINGS.md`, `spikes/flow_spike/NOTES.md`, `spikes/flow_spike/__init__.py`, `spikes/flow_spike/cluster_slice.py`, `spikes/flow_spike/core.py`, `spikes/flow_spike/episode_slice.py`

## langfuse_otlp — OTLP ingestion probe
Purpose and env (`spikes/langfuse_otlp/spike.py:1`): push one synthetic run to real Langfuse via OTLP, verify nested span tree, generation tokens/cost, and stable derived IDs. Env: `LANGFUSE_HOST`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`. Run: `python spikes/langfuse_otlp/spike.py`.

Stable IDs (`spikes/langfuse_otlp/spike.py:40`):

```python
def _trace_id(run_id: str) -> int:
    h = hashlib.sha256(("trace:" + run_id).encode()).digest()
    return int.from_bytes(h[:16], "big") or 1

def _span_id(cid: str) -> int:
    h = hashlib.sha256(("span:" + cid).encode()).digest()
    return int.from_bytes(h[:8], "big") or 1
```

Exporter endpoint is `{HOST}/api/public/otel/v1/traces` with `Basic {AUTH}` and `x-langfuse-ingestion-version: 4`; observation attributes include `langfuse.trace.name`, `langfuse.session.id`, `langfuse.observation.type = "generation"`, `gen_ai.request.model`, `gen_ai.usage.input_tokens/output_tokens` (`spikes/langfuse_otlp/spike.py:70`, `spikes/langfuse_otlp/spike.py:80`). Verify loop polls `GET {HOST}/api/public/traces/{trace_hex}` for 45s until a `GENERATION` observation appears.

**Covers:** `spikes/langfuse_otlp/spike.py`

## wasm_pure — CPython-on-WASM pure executor
Run from directory (`spikes/wasm_pure/LEARNINGS.md:5`):

```bash
uv sync
uv run python runner.py
```

Toolchain (`spikes/wasm_pure/LEARNINGS.md:17`):

| item | value |
|---|---|
| componentize-py | `0.23.0` |
| wasmtime-py host | `45.0.0` |
| host Python | `3.13.5` |
| component Python | `3.14.0`, `sys.platform == "wasi"` |
| component cache | `wasmtime.component.Component.serialize/deserialize_file` |
| host path proven | in-process host, `Linker.add_wasip2()`, fresh `Store`/instance per call, dynamic export lookup for `run` |

Payload model (`spikes/wasm_pure/LEARNINGS.md:31`): pure source passed as JSON string at runtime, `exec()`ed into fresh namespace, called as `func(value, **static_args)`; sample pure not baked into component. Build uses `--stub-wasi`; cached artifact is serialized compiled component, not memory snapshot.

Numbers — 120 calls/variant after 5 warmups (`spikes/wasm_pure/LEARNINGS.md:43`):

| metric | value |
|---|---:|
| base component size MB | 19.406 |
| compiled artifact size MB | 42.238 |
| one-time componentize build s | 1.811 |
| one-time compile+serialize s | 0.902 |
| Variant A median (deserialize + fresh store/instance + execute) | 3.718 |
| Variant A p95 | 4.180 |
| Variant B median (warm component + fresh store/instance + execute) | 1.555 |
| Variant B p95 | 1.872 |

Budget: both fresh-per-call variants under `<=10ms` p95. Recommendation is GO for P1(a) fresh-per-call; instance reuse with reset not proven.

Sandbox probes (`spikes/wasm_pure/LEARNINGS.md:45`): state-leak via exec namespace and via `json._spike_counter` both return `value: 1` on repeat calls (pass); no-host-WASI bare `Linker` run returns `{"doubled": 42}`; `import time` succeeds but `time.time()`/`monotonic()` trap; filesystem and socket/`urllib` paths trap via `filesystem_preopens_get_directories` / import stubs. Posture: denial comes from stub-built component, not host policy; keep stub-built default or exclude `wasi:clocks`, `wasi:filesystem`, `wasi:sockets` if non-stub.

WIT (`spikes/wasm_pure/wit/executor.wit:1`):

```
package spike:executor;

world executor {
  export run: func(request: string) -> string;
}
```

Component handler (`spikes/wasm_pure/src/executor_component.py:1`):

```python
class WitWorld(wit_world.WitWorld):
    def run(self, request: str) -> str:
        try:
            payload = json.loads(request)
            source = payload["source"]
            func_name = payload["func"]
            value = payload.get("value")
            static_args = payload.get("static_args") or {}
```

Build entry (`spikes/wasm_pure/build.py:28`): `build_component(force)` runs `componentize-py bindings` then `componentize --stub-wasi`; `compile_component(force)` does `Component.from_file(engine(), str(COMPONENT))` + `COMPILED.write_bytes(component.serialize())`. Standalone uv project pins `componentize-py==0.23.0`, `wasmtime==45.0.0`, `requires-python = ">=3.12"` (`spikes/wasm_pure/pyproject.toml:1`).

Truncated source: `spikes/wasm_pure/runner.py` (403 lines) was cut in the chunk near the results assembly (`"compi...`); contents beyond that point are not claimed here.

**Covers:** `spikes/wasm_pure/.gitignore`, `spikes/wasm_pure/LEARNINGS.md`, `spikes/wasm_pure/build.py`, `spikes/wasm_pure/pyproject.toml`, `spikes/wasm_pure/runner.py`, `spikes/wasm_pure/src/executor_component.py`, `spikes/wasm_pure/wit/executor.wit`

**Covers:** `spikes/__init__.py`, `spikes/cas_bundle/`, `spikes/flow_spike/`, `spikes/langfuse_otlp/spike.py`, `spikes/wasm_pure/`
